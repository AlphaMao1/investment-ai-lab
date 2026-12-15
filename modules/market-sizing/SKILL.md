---
name: market-sizing
description: "Build formula-first, auditable Excel TAM/SAM/SOM market sizing workbooks with explicit five-axis scope boundaries and QA checks. 建立可调整的 Excel TAM/SAM/SOM 模型，用于完整市场规模测算。"
---

# Market Sizing

这个 skill 的目标不是制造精确幻觉，而是在市场不确定时，基于清楚的市场定义、可复核的数据和自洽的公式链，建立一个可在 Excel 中继续推演的规模量级判断。

## 工作原则

- 先定义市场，再找数据，再建公式。市场边界不清时，不开始计算。
- Excel 是核心交付物，所有 TAM/SAM/SOM 关键数值必须由公式承载；Markdown 只解释公式、来源和判断。
- Excel 第一页必须是 `核心结论` 总览页：用一页展示本次指定期间的逐年 TAM/SAM/SOM、TAM 由哪些市场组成、各市场逐年规模和一句话判断。
- 可以做假设，但不能跳步骤。比例、渗透率、市占率、采用率等必须写出来源、类比、约束或推导逻辑。
- 不使用 Monte Carlo，不输出 HTML/UI。敏感性用 Excel 中的确定性情景和关键驱动测试表达。
- 不给必要但 imperfect 的数据贴无意义的「低可信」标签。重点判断是：这是当前最好可用数据吗？如何被转换进公式？哪些结论最受它影响？
- 交叉验证用于发现口径差异，不用于强行调参让两个结果一致。

## 必读参考

- `references/methodology.md`：第一性原理、公式链和假设纪律。
- `references/data_sources.md`：数据源层级、source card 和常用 API 路线。
- `references/fermi_patterns.md`：人口、机构、替代、价值链、价值基础等分解模式。
- `references/industry_templates.md`：SaaS、Marketplace、Consumer、B2B、Hardware 的常见变量。

## 标准流程

### 1. 锁定市场边界

必须明确：

- 产品/服务：包含什么，排除什么。
- 地理范围：国家、区域、城市或全球口径。
- 客户/使用者：B2B/B2C、细分人群、机构类型、购买主体。
- 时间口径：基准年、预测期、现价/不变价、年化/一次性。
- 单位：金额、销量、用户数、设备数、容量或其他。

如果边界有两种合理解释，先拆成两个口径，不要混在一个数字里。

### 2. 选择计算架构

优先选择能解释市场形成机制的方法：

- Top-down：行业总量 -> 细分口径 -> 可服务范围。
- Bottom-up：客户/用户/设备数 -> 采用率/频率 -> 单价/ARPU。
- Substitution：现有市场 -> 替代率 -> 价格或价值调整。
- Value-chain：终端市场 -> 价值环节占比 -> 可服务部分。
- Value-based：目标对象数 -> 问题频率/损失/收益 -> 愿付比例。

常用做法是主模型 + 一条 side check。side check 可以很粗，但必须能解释结果是否在合理量级。

### 3. 建 source card

每条进入模型的数据都要能追溯到 source card：

| 字段 | 要求 |
|------|------|
| `source_id` | 稳定编号，如 `SRC-001` |
| `provider` | 数据提供方 |
| `dataset_or_title` | 数据集、报告或页面名称 |
| `metric` | 使用的指标 |
| `geography` / `period` / `unit` | 口径 |
| `value_or_path` | 数值或提取路径 |
| `url_or_endpoint` | URL/API endpoint/文件路径 |
| `accessed_at` | 访问日期 |
| `transform_note` | 如何清洗、换算、筛选 |
| `used_in` | 用于哪个假设或公式 |

### 4. 写 assumption ledger

每个假设至少包含：

```python
{
    "key": "pene_rate",
    "name": "目标市场渗透率",
    "numeric_value": 0.20,
    "unit": "%",
    "source_ref": "SRC-003",
    "logic": "甲市场 A/B 渗透率约 60%/40%；乙市场更适合 B 的低部署成本，同时面临 C 替代冲击，且当前教育成本更高，所以基准假设取 20%。",
    "used_in": "TAM"
}
```

禁止「裸比例」：`pene_rate = 5%` 这种没有上下文的假设不能进入最终模型。

### 5. 生成 Excel 模型

使用 `scripts/report_generator.py`：

```python
from examples.formula_first_sample import build_sample
from scripts.report_generator import ReportGenerator

# 用完整的订阅服务练习生成五年模型，再替换为本次研究输入。
data = build_sample(annual_price=1200)
ReportGenerator().generate(data, output_dir="./output", formats=["xlsx", "md"])
```

完整输入见 `examples/formula_first_sample.py`。示例参数、来源卡和公式均在同一文件中，可以按本次真实任务替换。

市场构成项需要跟随输入调整时，提供 `base_formula` 引用 Assumptions 的变量，例如 `={accounts}*{annual_price}/100000000*0.625`；同时保留 `base_value` 作为生成时的独立预期。提供 `growth_key`（如 `cagr`）可让年度构成随该假设增长。未提供公式的构成项仍使用明确给出的 `base_value` 与 `growth_rate`。首页统一引用 `TAM_SAM_SOM` 的构成明细，避免重复计算。


默认工作簿包含：

1. `核心结论`：给用户看的首页，展示逐年 TAM/SAM/SOM、TAM 构成、末年占比和一句话判断。
2. `Market_Definition`：市场边界、地理、客户、时间和单位口径。
3. `Source_Cards`：所有进入模型的数据来源和转换说明。
4. `Assumptions`：所有可调假设及 `logic`。
5. `Calculation_Model`：中间公式链。
6. `TAM_SAM_SOM`：年度 TAM/SAM/SOM 明细，必须是单年口径，不是 5 年合计。
7. `Checks`：公式层级、source、logic、单位和构成合计检查。

### 6. 交付 Markdown 备忘（及可选 16:9 汇报级图表）

Markdown 必须回答：

- 本次指定期间每一年的 TAM/SAM/SOM 是多少，不能只写预测期合计或末年数字。
- TAM 由哪几个市场组成，每个市场逐年多大，末年占比是多少。
- 市场边界是什么。
- 核心公式链是什么。
- 哪些数据来自 source card，哪些是推导，哪些是假设。
- TAM/SAM/SOM 是如何从公式得出的。
- side check 是否支持这个量级。
- 哪些变量最能改变结论，以及 Excel 中对应哪个输入单元。

如用于投委会 PPT 或视频演示，可从同一份序列化模型 JSON 运行可选的 Style A 汇报图导出脚本（与 `technology-mapping` 的 `render_techmap_slide.py` 保持统一视觉语言）：

```powershell
python -X utf8 scripts/render_exhibit.py model_data.json --png output/exhibit_16x9.png --svg output/exhibit_16x9.svg
```

## 质量门

完成前必须检查：

- 没有 Monte Carlo、HTML、Plotly 或展示 UI 作为交付要求。
- 有 `核心结论` 首页，且第一页不堆过程，只放核心读数、年度表、市场构成和一句话判断。
- TAM/SAM/SOM 是逐年单年口径；不得用 5 年累计值冒充年度市场规模。
- 如果 TAM 由多个细分市场组成，组成项合计必须能对回总 TAM；如果对不回，必须解释口径差异并在 Checks 中提示。
- Excel 关键输出单元是公式，不是手填静态值。
- 每个假设、市场组成项和计算线都有明确单位；每条计算线都有 `unit_expression`，任何数量级或币值换算都有 `conversion_note`，禁止生成器猜单位。
- 必须显式提供 `calculation_lines`，静态情景恰好一行声明 `output_key: tam`；年度模式见下方说明；不再使用自动 population/substitution/value-chain 单位模板。
- 所有比例、渗透率、采用率、市占率都有 `logic`。
- 假设中的 `source_ref` 能在 source card 中找到，或明确说明为什么只能用逻辑假设。
- TAM >= SAM >= SOM；如果不成立，必须解释口径，否则修正模型。
- 单位换算可追溯，例如人、亿人、元、亿元不能混用。
- side check 与主模型差异较大时，报告差异来源，而不是为了接近结果改假设。
- Excel 生成后必须由可用的 Microsoft Excel 或 LibreOffice 引擎完成重算，再扫描公式错误、空缓存、Checks 状态并与 Python 预期值做 parity；没有计算引擎时状态是 `blocked`，不能判绿。

## 常见错误

- 直接写「渗透率 5%」但没有类比市场、竞争约束、采用路径或销售产能逻辑。
- 把行业报告里的总市场直接当成自己的 SAM。
- 只标「数据不确定」却没有说明它如何影响公式。
- 为了看起来专业而输出复杂图表，却没有留下可编辑、可追踪的 Excel 模型。
- 使用旧脚本或旧样例中的 HTML/Monte Carlo 输出。


## 年度驱动与静态情景

固定比例/固定增速仅为明确命名的静态情景；不能据此声称验证了销售、认证或份额爬坡。保留已有调用的静态能力。需要年度差异时复用 `calculation_lines`：每个输出行写 `year`、`output_key: tam|sam|som`、对应 `excel_formula`、单位/逻辑/换算，以及来自独立复算的 `expected_value`。每个请求年度必须完整给出TAM/SAM/SOM，公式引用既有Assumptions驱动；不额外要求常量sam_ratio/som_share。顶层tam/sam/som是首年独立预期，用于重算核对。不要把同一Excel结果抄回expected_value冒充独立检查。

中间行可以没有output_key。年度输出保留本项目真实需求、客户导入、供给和价格关系，不为了套模板新造商业假设。假设的现实有效性与Excel可执行性分开报告。
