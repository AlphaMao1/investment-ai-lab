from __future__ import annotations

import argparse
import json
from pathlib import Path


def recalculate(path: Path) -> None:
    import pythoncom
    import win32com.client

    pythoncom.CoInitialize()
    excel = None
    workbook = None
    try:
        excel = win32com.client.DispatchEx("Excel.Application")
        excel.Visible = False
        excel.DisplayAlerts = False
        excel.AskToUpdateLinks = False
        workbook = excel.Workbooks.Open(str(path.resolve()), UpdateLinks=0, ReadOnly=False)
        workbook.ForceFullCalculation = True
        excel.CalculateFullRebuild()
        workbook.Save()
    finally:
        if workbook is not None:
            workbook.Close(SaveChanges=True)
        if excel is not None:
            excel.Quit()
        pythoncom.CoUninitialize()


def main() -> int:
    parser = argparse.ArgumentParser(description="Recalculate an XLSX with a separate Microsoft Excel COM instance.")
    parser.add_argument("workbook", type=Path)
    args = parser.parse_args()
    recalculate(args.workbook)
    print(json.dumps({"status": "recalculated", "workbook": str(args.workbook)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
