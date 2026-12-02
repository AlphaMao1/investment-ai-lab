<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/banner_dark.png">
  <source media="(prefers-color-scheme: light)" srcset="./assets/banner_light.png">
  <img alt="Investment AI Lab" src="./assets/banner_light.png" width="100%">
</picture>

[English](README.md) | **简体中文**

面向基本面投资研究与金融 Agent 工程的作品集与方法论中枢。聚合独立开源系统、可复算轻量研究模块，以及未开源生产系统的脱敏架构说明。

**核心设计原则（Design Guardrails）**
- **人类认知主权**：判断、假设与反证条件归人类所有；AI 通过隔离回合与沙盘 Diff 提出可审计建议，绝不静默覆盖底稿。
- **确定性计算边界**：凡涉及财务运算、公式链、折现求解与单位量纲，全部由确定性代码（38 位 `Decimal` / Python / Excel 公式）执行，模型不口算数字。
- **一手证据锚定**：所有节点、参数与结论必须绑定公开一手出处与时点；缺失数据显式暴露为缺口，不靠模型常识补齐。

---

### 系统版图

```mermaid
flowchart LR
    subgraph D["1. 赛道与项目发现"]
      TM["technology-mapping<br/>硬科技源流图谱"]
      PM["primary-market-sourcing<br/>一级 Mapping & 路由 (Private)"]
    end
    subgraph Q["2. 定量测算与估值"]
      MS["market-sizing<br/>Excel 公式链 TAM/SAM/SOM"]
      RV["reverse-valuation<br/>预期投资反向 DCF"]
    end
    subgraph R["3. 深度研究与持仓跟踪"]
      RS["research-studio<br/>本地优先投研工作台 + MCP"]
      PR["progressive-investment-research<br/>可累积认知模型 Dossier"]
      RR["research-report<br/>证据链深度研报工作法"]
      PTM["position-thesis-monitor<br/>持仓论点与行情统一证据流"]
    end
    subgraph O["4. 买方交付闭环 (Private)"]
      BD["buyside-delivery-pipeline<br/>单一事实源 + OOXML/PPTX"]
    end

    D --> R
    Q --> R
    R --> O
```

---

### 一、独立开源系统（Independent Repositories）

以下项目各自拥有独立代码仓、依赖与测试套件，本仓仅作统一架构索引与样张展示：

| 项目 | 解决的投研 / 工程痛点 | 核心防幻觉与工程机制 | 形态 |
| :--- | :--- | :--- | :--- |
| **research-studio** *（暂留私有 · 即将开源）* | 解决“AI 聊天框侵入底稿、静默篡改判断、混用 ARR 与季度 GAAP 收入及口算出错”的核心痛点 | 纯文本 Git 信念台账（不可变 `supersedes` 演变链 + 反证条件）；38 位 `Decimal` 多期经营模型与量纲校验；Loopback 无状态 MCP（11 工具）+ 沙盘 Model Diff 与一键原子撤销；含 Anthropic IPO (`NASDAQ: ANT`) 与澜起 (`688008.SH`) 离线沙盒 | 全栈应用<br>Python + React 19 + DuckDB |
| **[AlphaMao-technology-mapping](https://github.com/AlphaMao1/AlphaMao-technology-mapping/blob/main/README.zh-CN.md)** | 硬科技赛道研究常停留在零散融资新闻，难以厘清学术师承、大科学装置溢出与商业化派系 | 唯一 Canonical JSON 驱动 Graphviz 全景图 + 16:9 麦肯锡泳道图双模态渲染；`relation_strength` 与 `evidence_confidence` 双轴正交隔离，无 `source_refs` 禁止入图；接入 OpenAlex + Wikidata P184 | 独立开源 Skill<br>60★ · Python + Graphviz |
| **[progressive-investment-research](https://github.com/AlphaMao1/progressive-investment-research/blob/main/README.zh-CN.md)** | AI 生成的研报多为一次性消耗品，多轮研究后判断漂移、上下文丢失 | 维护人类可直接恢复的 `Current Model`、`model-map`、`open-questions` 与 `update-log`；关键信号与假设单一事实源注册表，禁止多口径复制 | 独立开源 Skill<br>10★ · Dossier 协议 |

#### 旗舰工作台与图谱实景

<p>
  <img src="./showcase/exhibit_01_research_studio.png" alt="Research Studio Live Workbench" width="100%">
</p>
<p>
  <a href="https://github.com/AlphaMao1/AlphaMao-technology-mapping/blob/main/README.zh-CN.md"><img src="./showcase/exhibit_02_tech_mapping.png" alt="Magnetic Confinement Fusion Technology Map" width="100%"></a>
</p>

---

### 二、轻量开源投研模块（`modules/`）

以下模块在本仓维护**唯一代码主源**（支持标准 `SKILL.md` Agent 宿主直接加载）：

| 模块 | 解决的投研痛点 | 防幻觉 / 确定性机制 | 目录 |
| :--- | :--- | :--- | :--- |
| **Reverse Valuation** | 传统 DCF 易沦为调参凑目标价；需先看懂当前市值隐含了怎样的经营条件 | 基于 Mauboussin & Rappaport《预期投资》；纯 Python 标准库实现条件化预测期、连续求根与增长等值组合；价格与现金流口径强制对齐 | [`modules/reverse-valuation/`](./modules/reverse-valuation/)<br>[Palantir 在线案例](https://alphamao1.github.io/palantir-reverse-dcf-report/) |
| **Market Sizing** | 市场测算常见硬编码拍脑袋数字与伪精确 Monte Carlo | 五维市场边界锁定后才建模型；Excel 首页强制「核心结论」且全公式承载，`workbook_qa.py` 校验断链与常数；交叉验证用于暴露口径差异而非强行调平 | [`modules/market-sizing/`](./modules/market-sizing/) |
| **Position Thesis Monitor** | 二级持仓跟踪易在公告与行情噪音中忘掉原始买入理由与止损条件 | 将定期报告/新闻与日线行情纳入统一证据流；程序负责采集、水位、分块与极端风险计算，两阶段先判范围再判方向，绝不把跳过编成结论 | [`modules/position-thesis-monitor/`](./modules/position-thesis-monitor/) |
| **Research Report** | AI 研报常堆砌宏观套话、跳步推导，读者无法沿正文复算 | 强制围绕单一可追踪经营对象建立因果与比较；要求每个关键跳转给出取证条件与可复算量级；附公开半导体与 Agent 供应链原创案例（10 张机制图） | [`modules/research-report/`](./modules/research-report/) |

#### 定量估值与测算样张（全部基于公开市场数据）

配套在线反向估值交互案例：**[Palantir 反向 DCF 在线交互报告](https://alphamao1.github.io/palantir-reverse-dcf-report/)**（[源码仓库](https://github.com/AlphaMao1/palantir-reverse-dcf-report)）。

<p>
  <a href="https://alphamao1.github.io/palantir-reverse-dcf-report/"><img src="./showcase/exhibit_03_reverse_dcf.png" alt="Palantir Reverse DCF Showcase" width="100%"></a>
</p>
<p>
  <a href="./modules/market-sizing/"><img src="./showcase/exhibit_04_market_sizing.png" alt="Market Sizing Formula-First Overview" width="100%"></a>
</p>

---

### 三、未开源系统与在研架构（`architecture/`）

出于数据合规、机构交付边界或持续迭代考虑，以下系统暂不公开源码，仅以 **1 页纸架构说明 + 脱敏/合成样张** 展示核心工程设计：

| 系统 | 状态 | 核心机制摘要 | 架构页 |
| :--- | :--- | :--- | :--- |
| **买方单一事实源与原生交付流水线** | `Private · Production` | `project-facts.current.json` 单一事实控制面 + `base_facts_hash` 写保护；写前一手源快检 Gate；原生 OOXML Track Changes（100% 保留人工修改与脚注）；16:9 原生可编辑 PPTX 与真机渲染 QA | [`buyside-delivery-pipeline.zh-CN.md`](./architecture/buyside-delivery-pipeline.zh-CN.md) |
| **一级市场多源行业 Mapping 与 Sourcing 引擎** | `Private · Active Dev` | `<600` 行声明式 YAML 采集引擎（`WindowWatermark` 水位 + `raw_sha256` 哈希存证 + 严守站点门禁）；本地 VCF 与公开投融资图谱三度以内防占位路由；19 列单表一键导出 | [`primary-market-sourcing.zh-CN.md`](./architecture/primary-market-sourcing.zh-CN.md) |
| **公开市场 30 日多源边际变化雷达** | `In Development` | 面向公开上市公司与赛道的跨信源 30 日增量扫描、证据去重与边际变化聚类底座 | [`marginal-change-radar.zh-CN.md`](./architecture/marginal-change-radar.zh-CN.md) |

---

### 快速安装轻量模块（Agent Skills）

通过 `npx skills` 一键安装单个模块，或在支持 `SKILL.md` 的宿主（Claude Code / Codex / Antigravity / Cursor）中引用本仓 `modules/<name>`：

```bash
npx skills add AlphaMao1/investment-ai-lab --skill reverse-valuation
npx skills add AlphaMao1/investment-ai-lab --skill market-sizing
npx skills add AlphaMao1/investment-ai-lab --skill position-thesis-monitor
npx skills add AlphaMao1/investment-ai-lab --skill research-report
```

## 对比与常见问题

| 维度 | 聊天窗式金融 AI 工具 | Investment AI Lab 体系 |
| :--- | :--- | :--- |
| **判断归属权** | AI 对话易静默改写研究底稿 | 人类掌握信念、反证条件与最终采纳权 |
| **财务计算边界** | 模型在文本中口算表格数字 | Python 确定性代码（`Decimal`/标准库求解器）与全公式 Excel + QA 脚本校验 |
| **证据可复核性** | 摘要缺少可追溯出处 | 绑定一手披露与公开学术图谱，缺口显式暴露 |

### 常见问题（FAQ）

- **本仓和独立仓库是什么关系？** `investment-ai-lab` 是金融作品集总索引与轻量模块主源；独立系统（`AlphaMao-technology-mapping`、`progressive-investment-research` 及即将公开的 `research-studio`）在各自独立仓维护；未开源生产系统以脱敏架构页呈现。
- **没有付费金融终端能运行吗？** 可以，反向 DCF 求解器零第三方依赖，市场规模测算校验脚本完全本地运行。

---

*本仓库所有公开案例、数据表与视觉样张均基于公开市场披露、公开学术数据库或标注为合成的虚拟样例，不构成任何投资建议。*

*更多开源系统与 Agent 工作流见 [github.com/AlphaMao1](https://github.com/AlphaMao1) · [AlphaMao_Skills](https://github.com/AlphaMao1/AlphaMao_Skills/blob/main/README.zh-CN.md) · [MIT License](LICENSE)。*
