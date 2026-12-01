# 输入与计算接口

Python 3.10 或更新版本，仅标准库。下面例子为合成数据，全部金额使用“百万元”，股份使用“百万股”，价格为每股元。价格乘股份必须得到与经营现金流相同的金额单位。其他单位也可以，但不能混用。

```json
{
  "version": 1,
  "case": {
    "name": "合成企业，非真实公司", "currency": "CNY", "unit": "百万元",
    "as_of": "2026-09-19", "information_cutoff": "2026-09-19",
    "data_kind": "synthetic", "model_family": "nonfinancial_fcff"
  },
  "market": {
    "price": 20, "shares": 100, "debt": 100, "preferred": 0, "nci": 0,
    "other_claims": 0, "excess_cash": 50, "nonoperating_assets": 0
  },
  "assumptions": {
    "wacc": 0.08, "tax_rate": 0.25, "horizon": 10,
    "terminal": {"method": "value_driver", "growth": 0.02, "roiic": 0.08,
                 "rationale": "合成设定：末期新增投资回报等于资本成本，稳态继续保留再投资。"}
  },
  "model": {
    "kind": "financial", "base_revenue": 1000, "growth": 0.08, "margin": 0.15,
    "fixed_investment_rate": 0.30, "working_investment_rate": 0.10
  },
  "assessment": {
    "business_logic": "合成聚合经营模型，仅验证增长、利润与再投资的连接。",
    "model_depth": "假设资本投入与收入增量成比例，未验证真实公司的产能和融资。",
    "reality_status": "not_assessed", "reality_basis": "无真实公司证据。",
    "limitations": ["所有参数为演示设定。"]
  },
  "sources": [], "evidence": [], "constraints": [],
  "analysis": {
    "solve": {"path": "model.growth", "lower": 0, "upper": 0.3, "steps": 120},
    "horizon_range": [1, 25],
    "contour": {
      "x": {"path": "model.margin", "values": [0.12, 0.15, 0.18]},
      "y": {"path": "model.growth", "lower": 0, "upper": 0.3, "steps": 120}
    },
    "sensitivities": [{"path": "assumptions.wacc", "values": [0.07, 0.08, 0.09]}]
  }
}
```

运行（路径换成实际位置，脚本不自动取数）：

```text
python -B scripts/reverse_valuation.py 案例/input.json --out 案例/run-001
python -B scripts/reverse_valuation.py 案例/input.json --adapter 案例/company_model.py --out 案例/run-002
```

输出目录必须不存在或为空。不要覆盖旧结果。输出为 `input.json`、`result.json`、`研究说明.md`、`年度现金流.csv`，有连续参数解时另有各反解路径明细。JSON 保留输入、公式版本、摘要、路径及诊断；CSV 是数值明细，不是 Excel 公式模型。

运行外部模型时，输出另含原样的 `company_model.py`。适配代码应自包含，或者把它依赖的本地文件一起保存到案例包并说明运行方法；核心只自动保存传入的主适配文件，不声称打包其任意外部依赖。

## 来源、假设与真实案例

`data_kind`：`synthetic` 合成、`historical_reference` 作者历史方法复现、`public_company` 真实公开公司研究。三者必须如实标记，不能为绕过来源检查改成合成。

非合成输入中，`market`、`assumptions`、`model` 下面的每个数值叶字段都需要一条 `evidence`。例如：

```json
{
  "sources": [
    {"id": "report-2025", "title": "某公司年度报告",
     "location": "实际可打开的网址或本地原文路径", "published_at": "2026-03-30"}
  ],
  "evidence": [
    {"path": "market.debt", "kind": "fact", "source_id": "report-2025",
     "note": "附注页码及科目；列明有息债务合计的推导。"},
    {"path": "model.margin", "kind": "assumption", "source_id": "report-2025",
     "note": "根据分部成本和经营费用重述的未来假设，说明采用这个范围的理由。"}
  ]
}
```

`fact` 必须引用有效来源；`assumption` 必须解释依据，必要时也引用来源。价格和股份必须为事实。零债务或零少数股东同样要有依据。以上只是字段示例，不是可运行真实案例。程序检查证据结构与日期，不会替你验证网址内容、单位换算或假设真实性。

来源公开日不得晚于信息截止日；真实时点案例的信息截止日不得晚于估值日。作者旧案例的后见复现可用 `historical_reference` 并明确区分，这不是点时回测。

`assessment` 保留经营逻辑、拆解理由、现实核验依据和局限。`supported` 是研究者依据证据作出的判断，不是程序授予的认证，仍需读实际披露并交叉核对。

## 两类经营模型

`financial`：收入按常数增长；经营利润按利润率；现金税按税率；净固定投资与经营营运资金增加按收入增量计提。固定投资率已经扣除折旧，不能再扣一次。营运资金率可为负，但需说明减速风险。此简化模型不处理收缩变现、亏损税盾或建设时滞。

`external`：`model` 包含 `kind: "external"` 和 `parameters` 对象。用经阅读检查的本地适配程序提供：

对进入反解、等值组合或敏感性的自定义参数，顶层提供中文名称与单位：`"labels": {"model.parameters.demand_growth": {"name": "需求年增长率", "unit": "%"}}`。百分比数值仍输入小数；其他单位填写实际数量单位。程序内置财务参数的中文名称。输入依据表保留程序字段以便审计，主要结论使用中文。

```python
def project(case, years):
    # 根据 case["model"]["parameters"] 重新生成经营路径。
    # 返回恰好 years 行，year 从 1 连续递增。
    return rows
```

每行必需数值：`year`、`revenue`、`ebit`、`cash_tax`、`capex`、`depreciation`、`working_capital_change`、`other_investment`。可选 `kpis` 为数值指标对象，例如 `cash_balance`、`capacity`、`units`。每次反解、期限试算和敏感性都会重跑 `project`，不能固定原始输出后只改终值。

现金税由公司模型处理亏损结转等机制；`assumptions.tax_rate` 在适配模式只是参考参数，必须由适配代码按相应经营事实使用，核心不重复扣税。退税或资产处置若放入其他净投资，要注明符号与原因。末期未转正不能接本程序的持续经营终值。

核心不检查全部会计余额：公司适配程序负责产能投放、资本支出、折旧、库存或债务之间的一致性，并配相称的验证。代码只保留本案例需要的机制，不先造全行业框架。

## 终值和求解设置

- `author_inflation`：`growth` 为官方延续价值中的长期通胀式增长，`rationale` 解释成熟期假设；不读取 `roiic`，不要提供该字段造成误解。
- `value_driver`：另需 `roiic`，连接下一期经营利润与净再投资。第一版只支持正稳态现金流：`0 <= growth < wacc`，且 `roiic > growth`、`roiic > 0`。这是程序支持范围，不是所有企业的普遍经济定律。
- 连续反解允许 `model.growth`、`model.margin`、两项投资率，或适配模式的 `model.parameters.参数名`。一个求解只改变一个标量。不能反解市场价格、股数或债务来“匹配”自身目标。
- 敏感性还可改变资本成本、税率、长期增长、终端回报。改变资本成本是情景比较，不是假装从股价独立识别折现率。
- `horizon_range` 为整数期限范围，不插值出半年的建设路径，不把最近整数年当作精确解。
- `contour` 在不同横轴条件下重新求纵轴根，保留断点和无解点。它不是所有未知参数的联合识别。

扫描采用有限网格、变号区间细化和部分切触根搜索；报告分辨率和局限。狭窄根区间、复杂跳变或离散建设决策，需要公司适配层扩大有依据的场景检查，不声称通用算法保证找全。

## 路径约束

```json
{"label": "公开已建产能", "metric": "kpis.units", "year": "all",
 "max": 120, "severity": "hard", "basis": "实际公告出处及产能口径"}
```

`metric` 为年度结果字段或 `kpis.指标`；`year` 可为 `all`、`last` 或具体预测年；至少提供 `min`/`max` 之一。硬约束用 `hard`，研究者情景边界用 `soft`。模型无法提供约束指标或预测期不覆盖约束年份时，不静默略过。程序分开显示数学匹配与已编码硬约束是否满足；未编码的现实约束不会自动得到证明。
