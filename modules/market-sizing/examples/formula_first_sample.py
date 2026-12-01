from pathlib import Path
import argparse
import sys

SKILL_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SKILL_DIR))
from scripts.report_generator import MarketSizingData, ReportGenerator


def build_sample(annual_price: float = 1200.0) -> MarketSizingData:
    accounts = 100000
    tam = accounts * annual_price / 100000000
    source_id = "EXERCISE-001"
    assumptions = [
        ("accounts", "目标客户数", accounts, "家", "练习输入：100000 家目标客户。", "TAM"),
        ("annual_price", "每客户年费", annual_price, "元/家/年", "练习输入：每客户年费；可调整此输入观察联动。", "TAM"),
        ("sam_ratio", "可服务比例", 0.60, "%", "练习设定：当前服务覆盖目标客户的 60%。", "SAM"),
        ("som_share", "可获取份额", 0.05, "%", "练习设定：获得可服务市场的 5%。", "SOM"),
        ("cagr", "年度增长率", 0.08, "%", "练习设定：目标市场按每年 8% 增长。", "Forecast"),
    ]
    return MarketSizingData(
        market_name="订阅服务测算练习",
        geography="练习区域",
        base_year=2026,
        forecast_years=5,
        tam=tam, sam=tam * 0.60, som=tam * 0.60 * 0.05,
        unit="亿元", cagr=0.08,
        core_insight="客户数乘以年费得到年度市场规模；保持其他输入不变，年费提高 10%，TAM、SAM 和 SOM 同步提高 10%。",
        market_definition={
            "服务": {"in": "年度订阅收入", "out": "硬件与一次性服务收入"},
            "客户": {"in": "练习设定中的目标客户", "out": "练习目标客户以外的对象"},
            "时间": {"in": "2026—2030 年各年的年度收入", "out": "跨年累计收入"},
        },
        source_cards=[{
            "source_id": source_id, "provider": "本示例",
            "dataset_or_title": "订阅服务测算练习参数",
            "metric": "客户数、年费、服务比例、份额及增长率",
            "geography": "练习区域", "period": "2026—2030",
            "unit": "各参数单位见 Assumptions",
            "value_or_path": "examples/formula_first_sample.py::build_sample",
            "url_or_endpoint": "examples/formula_first_sample.py",
            "accessed_at": "2026-11-13",
            "transform_note": "使用明确的练习参数，客户数乘年费后将元换算为亿元。",
            "used_in": ", ".join(x[0] for x in assumptions),
        }],
        assumptions=[dict(key=key, name=name, numeric_value=value, unit=unit,
                          source_ref=source_id, logic=logic, used_in=used_in)
                     for key, name, value, unit, logic, used_in in assumptions],
        calculation_lines=[{
            "label": "年度订阅市场",
            "logic": "目标客户数 × 每客户年费 ÷ 100000000。",
            "excel_formula": "={accounts}*{annual_price}/100000000",
            "unit": "亿元",
            "unit_expression": "家 × 元/家/年 ÷ 100000000 元/亿元 = 亿元/年",
            "conversion_note": "除以 100000000 将元换为亿元。",
            "output_key": "tam",
        }],
        market_segments=[
            dict(name="场景 A", base_value=tam * 0.625, growth_rate=0.08, growth_key="cagr",
                 base_formula="={accounts}*{annual_price}/100000000*0.625",
                 unit="亿元", logic="练习设定：目标客户中 62.5% 属于场景 A，采用相同年费与增长率。"),
            dict(name="场景 B", base_value=tam * 0.375, growth_rate=0.08, growth_key="cagr",
                 base_formula="={accounts}*{annual_price}/100000000*0.375",
                 unit="亿元", logic="练习设定：其余 37.5% 属于场景 B，两类客户共同构成目标市场。"),
        ],
        side_checks=[{
            "method": "按客户数量复算",
            "result": f"100000 家 × {annual_price:g} 元/家/年 = {tam:g} 亿元/年",
            "interpretation": "将 Excel 首年结果与客户数和年费的直接乘积核对。",
        }],
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate the subscription-service sizing exercise.")
    parser.add_argument("--output-dir", type=Path, default=SKILL_DIR / "output")
    parser.add_argument("--annual-price", type=float, default=1200.0)
    args = parser.parse_args()
    if args.annual_price <= 0:
        parser.error("--annual-price must be positive")
    results = ReportGenerator().generate(build_sample(args.annual_price), args.output_dir, formats=["xlsx", "md"])
    for kind, path in results.items():
        print(f"{kind}: {path}")


if __name__ == "__main__":
    main()
