from __future__ import annotations

import copy
import json
import sys
import tempfile
import unittest
from pathlib import Path

from openpyxl import Workbook, load_workbook


SCRIPT_DIR = Path(__file__).resolve().parent
ROOT = SCRIPT_DIR.parent
sys.path.insert(0, str(ROOT))

from scripts.report_generator import MarketSizingData, ReportGenerator
from scripts.workbook_qa import WorkbookQABlocked, WorkbookQAError, validate_recalculated_workbook


def valid_data() -> MarketSizingData:
    return MarketSizingData(
        market_name="Test Market",
        geography="Test",
        base_year=2026,
        forecast_years=2,
        tam=100.0,
        sam=60.0,
        som=6.0,
        unit="亿元",
        cagr=0.10,
        assumptions=[
            {"key": "base_market", "name": "基础市场", "numeric_value": 100.0, "unit": "亿元", "logic": "已归一到输出单位。"},
            {"key": "sam_ratio", "name": "可服务比例", "numeric_value": 0.60, "unit": "%", "logic": "渠道和地域筛选。"},
            {"key": "som_share", "name": "可获取份额", "numeric_value": 0.10, "unit": "%", "logic": "销售产能约束。"},
        ],
        calculation_lines=[
            {
                "label": "TAM",
                "logic": "已归一基础市场直接作为 TAM。",
                "excel_formula": "={base_market}",
                "unit": "亿元",
                "unit_expression": "亿元 = 亿元",
                "output_key": "tam",
            }
        ],
    )


def write_formula_and_value_workbooks(root: Path, value: object = 100.0) -> tuple[Path, Path]:
    formula_path = root / "formula.xlsx"
    values_path = root / "values.xlsx"

    formulas = Workbook()
    formulas.active.title = "TAM_SAM_SOM"
    formulas["TAM_SAM_SOM"]["B4"] = "=50+50"
    checks = formulas.create_sheet("Checks")
    checks["B4"] = '=IF(1=1,"OK","CHECK")'
    formulas.save(formula_path)

    values = Workbook()
    values.active.title = "TAM_SAM_SOM"
    values["TAM_SAM_SOM"]["B4"] = value
    checks = values.create_sheet("Checks")
    checks["B4"] = "OK"
    values.save(values_path)
    return formula_path, values_path


class MarketSizingContractTests(unittest.TestCase):
    def test_explicit_calculation_lines_are_required(self) -> None:
        data = valid_data()
        data.calculation_lines = []

        errors = data.validate()

        self.assertTrue(any("calculation_lines is required" in error for error in errors))

    def test_typed_units_and_conversion_note_are_required(self) -> None:
        data = copy.deepcopy(valid_data())
        data.assumptions[0]["unit"] = ""
        data.calculation_lines[0]["unit_expression"] = ""
        data.calculation_lines[0]["excel_formula"] = "={base_market}/100000000"

        errors = data.validate()

        self.assertTrue(any("typed unit" in error for error in errors))
        self.assertTrue(any("unit_expression" in error for error in errors))
        self.assertTrue(any("conversion_note" in error for error in errors))

    def test_no_calculation_engine_is_blocked_and_writes_qa_evidence(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            output = Path(temp_dir)
            generator = ReportGenerator(calculation_engine=None)

            with self.assertRaises(WorkbookQABlocked):
                generator.generate(valid_data(), output, formats=["xlsx"])

            workbooks = list(output.glob("*.xlsx"))
            qa_files = list(output.glob("*.qa.json"))
            self.assertEqual(len(workbooks), 1)
            self.assertEqual(len(qa_files), 1)
            payload = json.loads(qa_files[0].read_text(encoding="utf-8"))
            self.assertEqual(payload["status"], "blocked")

    def test_segments_do_not_bypass_explicit_tam_formula_chain(self) -> None:
        data = valid_data()
        data.market_segments = [
            {
                "name": "Non-canonical decomposition",
                "base_value": 80.0,
                "growth_rate": 0.25,
                "unit": "亿元",
                "logic": "Deliberately differs from the canonical TAM formula for reconciliation QA.",
            }
        ]
        with tempfile.TemporaryDirectory() as temp_dir:
            output = Path(temp_dir)
            generator = ReportGenerator(calculation_engine=None)
            with self.assertRaises(WorkbookQABlocked):
                generator.generate(data, output, formats=["xlsx"])

            workbook_path = next(output.glob("*.xlsx"))
            workbook = load_workbook(workbook_path, data_only=False)
            self.assertEqual(workbook["TAM_SAM_SOM"]["B4"].value, "=Calculation_Model!$C$4")
            self.assertEqual(workbook["TAM_SAM_SOM"]["B10"].value, "=B4")
            self.assertEqual(workbook["TAM_SAM_SOM"]["B11"].value, "=B10*(1+0.1)")

    def test_recalculated_workbook_passes_error_scan_and_parity(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            formula_path, values_path = write_formula_and_value_workbooks(Path(temp_dir))

            result = validate_recalculated_workbook(
                formula_path,
                values_path,
                {"TAM_SAM_SOM!B4": 100.0},
            )

            self.assertEqual(result["status"], "passed")
            self.assertEqual(result["formula_count"], 2)

    def test_formula_error_or_parity_mismatch_is_not_green(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            formula_path, values_path = write_formula_and_value_workbooks(Path(temp_dir), "#DIV/0!")

            with self.assertRaisesRegex(WorkbookQAError, "#DIV/0"):
                validate_recalculated_workbook(
                    formula_path,
                    values_path,
                    {"TAM_SAM_SOM!B4": 100.0},
                )

    def test_render_exhibit_outputs_png_and_svg(self) -> None:
        try:
            from scripts.render_exhibit import render_exhibit
        except ImportError:
            self.skipTest("matplotlib is optional and not installed")

        payload = {
            "market_name": "Test Market",
            "geography": "China",
            "base_year": 2026,
            "forecast_years": 3,
            "tam": 100.0,
            "sam": 60.0,
            "som": 6.0,
            "unit": "亿元",
            "cagr": 0.20,
            "market_segments": [
                {"name": "Segment A", "base_value": 60.0, "growth_rate": 0.20},
                {"name": "Segment B", "base_value": 40.0, "growth_rate": 0.20},
            ],
            "sensitivity": [
                {"label": "Bear", "tam": 80.0, "sam": 45.0, "som": 4.0},
                {"label": "Base", "tam": 100.0, "sam": 60.0, "som": 6.0},
                {"label": "Bull", "tam": 125.0, "sam": 75.0, "som": 9.0},
            ],
            "source_cards": [{"source_id": "S1"}],
        }
        with tempfile.TemporaryDirectory() as temp_dir:
            out_png = Path(temp_dir) / "exhibit.png"
            out_svg = Path(temp_dir) / "exhibit.svg"
            render_exhibit(payload, out_png, out_svg)
            self.assertTrue(out_png.exists() and out_png.stat().st_size > 1000)
            self.assertTrue(out_svg.exists() and out_svg.stat().st_size > 1000)


if __name__ == "__main__":
    unittest.main()
