from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Protocol

from openpyxl import load_workbook


EXCEL_ERRORS = {
    "#NULL!",
    "#DIV/0!",
    "#VALUE!",
    "#REF!",
    "#NAME?",
    "#NUM!",
    "#N/A",
    "#GETTING_DATA",
    "#SPILL!",
    "#CALC!",
    "#FIELD!",
    "#BLOCKED!",
    "#UNKNOWN!",
    "#CONNECT!",
}


class WorkbookQABlocked(RuntimeError):
    pass


class WorkbookQAError(RuntimeError):
    pass


class CalculationEngine(Protocol):
    name: str

    def recalculate(self, source: Path, output_dir: Path) -> Path: ...


@dataclass
class ExcelComEngine:
    name: str = "microsoft-excel-com"
    timeout_seconds: int = 120

    def recalculate(self, source: Path, output_dir: Path) -> Path:
        output_dir.mkdir(parents=True, exist_ok=True)
        target = output_dir / source.name
        shutil.copy2(source, target)
        worker = Path(__file__).with_name("recalculate_excel_worker.py")
        try:
            result = subprocess.run(
                [sys.executable, str(worker), str(target)],
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                timeout=self.timeout_seconds,
            )
        except subprocess.TimeoutExpired as exc:
            raise WorkbookQABlocked(
                f"Excel recalculation timed out after {self.timeout_seconds}s: {source}"
            ) from exc
        if result.returncode != 0:
            detail = (result.stderr or result.stdout).strip()
            raise WorkbookQABlocked(f"Excel recalculation failed: {detail}")
        if not target.is_file():
            raise WorkbookQABlocked("Excel recalculation did not produce a workbook")
        return target


@dataclass
class LibreOfficeEngine:
    executable: Path
    name: str = "libreoffice-headless"
    timeout_seconds: int = 120

    def recalculate(self, source: Path, output_dir: Path) -> Path:
        output_dir.mkdir(parents=True, exist_ok=True)
        try:
            result = subprocess.run(
                [
                    str(self.executable),
                    "--headless",
                    "--convert-to",
                    "xlsx",
                    "--outdir",
                    str(output_dir),
                    str(source),
                ],
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                timeout=self.timeout_seconds,
            )
        except subprocess.TimeoutExpired as exc:
            raise WorkbookQABlocked(
                f"LibreOffice recalculation timed out after {self.timeout_seconds}s: {source}"
            ) from exc
        target = output_dir / source.name
        if result.returncode != 0 or not target.is_file():
            detail = (result.stderr or result.stdout).strip()
            raise WorkbookQABlocked(f"LibreOffice recalculation failed: {detail}")
        return target


def _has_excel_com() -> bool:
    try:
        import win32com.client  # noqa: F401
    except ImportError:
        return False
    if os.name != "nt":
        return False
    try:
        import winreg

        key_path = r"SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths\excel.exe"
        for hive in (winreg.HKEY_CURRENT_USER, winreg.HKEY_LOCAL_MACHINE):
            try:
                with winreg.OpenKey(hive, key_path):
                    return True
            except OSError:
                continue
    except ImportError:
        return False
    return False


def discover_calculation_engine() -> CalculationEngine | None:
    configured = os.environ.get("MARKET_SIZING_CALC_ENGINE", "").strip()
    if configured:
        path = Path(configured).expanduser()
        if not path.is_file():
            raise WorkbookQABlocked(f"Configured calculation engine does not exist: {path}")
        return LibreOfficeEngine(path.resolve(), name="configured-headless-engine")

    for name in ("soffice", "libreoffice"):
        executable = shutil.which(name)
        if executable:
            return LibreOfficeEngine(Path(executable).resolve())
    for candidate in (
        Path(r"C:\Program Files\LibreOffice\program\soffice.exe"),
        Path(r"C:\Program Files (x86)\LibreOffice\program\soffice.exe"),
    ):
        if candidate.is_file():
            return LibreOfficeEngine(candidate)
    if _has_excel_com():
        return ExcelComEngine()
    return None


def _cell_value(workbook, reference: str) -> Any:
    if "!" not in reference:
        raise WorkbookQAError(f"Invalid expected-cell reference: {reference}")
    sheet_name, coordinate = reference.split("!", 1)
    if sheet_name not in workbook.sheetnames:
        raise WorkbookQAError(f"Missing worksheet for parity check: {sheet_name}")
    return workbook[sheet_name][coordinate].value


def validate_recalculated_workbook(
    formula_workbook_path: Path,
    recalculated_workbook_path: Path,
    expected_cells: dict[str, float],
    *,
    relative_tolerance: float = 1e-6,
) -> dict[str, Any]:
    try:
        formulas = load_workbook(formula_workbook_path, data_only=False)
        values = load_workbook(recalculated_workbook_path, data_only=True)
    except Exception as exc:
        raise WorkbookQAError(f"Workbook reopen failed: {exc}") from exc

    errors: list[str] = []
    formula_count = 0
    for sheet in formulas.worksheets:
        if sheet.title not in values.sheetnames:
            errors.append(f"Recalculated workbook is missing worksheet: {sheet.title}")
            continue
        value_sheet = values[sheet.title]
        for row in sheet.iter_rows():
            for cell in row:
                if isinstance(cell.value, str) and cell.value.startswith("="):
                    formula_count += 1
                    cached = value_sheet[cell.coordinate].value
                    if cached is None:
                        errors.append(f"{sheet.title}!{cell.coordinate}: formula has no recalculated value")
                    elif isinstance(cached, str) and cached.upper() in EXCEL_ERRORS:
                        errors.append(f"{sheet.title}!{cell.coordinate}: {cached}")

    for sheet in values.worksheets:
        for row in sheet.iter_rows():
            for cell in row:
                if isinstance(cell.value, str) and cell.value.upper() in EXCEL_ERRORS:
                    errors.append(f"{sheet.title}!{cell.coordinate}: {cell.value}")

    parity: dict[str, dict[str, float]] = {}
    for reference, expected in expected_cells.items():
        actual = _cell_value(values, reference)
        if not isinstance(actual, (int, float)) or isinstance(actual, bool):
            errors.append(f"{reference}: expected numeric result, got {actual!r}")
            continue
        tolerance = max(1e-8, abs(expected) * relative_tolerance)
        parity[reference] = {"expected": float(expected), "actual": float(actual), "tolerance": tolerance}
        if abs(float(actual) - float(expected)) > tolerance:
            errors.append(f"{reference}: parity mismatch {actual} != {expected}")

    if formula_count == 0:
        errors.append("Workbook contains no formulas")
    if "Checks" in values.sheetnames:
        for row in values["Checks"].iter_rows(min_row=4, min_col=2, max_col=2):
            status = row[0].value
            if status not in (None, "OK"):
                errors.append(f"Checks!{row[0].coordinate}: status is {status!r}")

    if errors:
        raise WorkbookQAError("Workbook QA failed:\n- " + "\n- ".join(sorted(set(errors))))
    return {
        "status": "passed",
        "formula_count": formula_count,
        "error_scan": "passed",
        "parity": parity,
    }


def write_qa_result(path: Path, payload: dict[str, Any]) -> None:
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
