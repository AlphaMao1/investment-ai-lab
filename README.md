<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/banner_dark.png">
  <source media="(prefers-color-scheme: light)" srcset="./assets/banner_light.png">
  <img alt="Investment AI Lab" src="./assets/banner_light.png" width="100%">
</picture>

**简体中文** | [English](README.en.md)

**面向基本面投资者的开源 AI 工具集——把脏活累活交给 AI，把研究逻辑、经营假设与模型控制权留给自己。**

市面上大多数金融 AI 工具偏向技术面指标、量化信号或一次性资讯摘要。**Investment AI Lab** 从一级市场基本面研究的真实习惯出发：每一件工具都在解决同一件事——帮你看清真实团队与技术脉络、把定性研究转化为看得懂且能调整的经营假设，并把人机边界守清楚，不让研究在 AI 手里失控。

---

### 系统全景

```mermaid
flowchart LR
    subgraph D["1. 赛道与团队发现"]
      TM["technology-mapping<br/>硬科技源流图谱"]
      PM["primary-market-sourcing<br/>一级 Mapping & 触达 (Private)"]
    end
    subgraph Q["2. 测算与估值"]
      MS["market-sizing<br/>可调 Excel 市场规模模型"]
      RV["reverse-valuation<br/>预期投资反向 DCF"]
      CA["company-anatomia<br/>交互商业解剖与估值沙盘"]
    end
    subgraph R["3. 深度研究与实战训练"]
      RS["research-studio<br/>基本面投研工作台"]
      PR["progressive-investment-research<br/>渐进式研究档案库"]
      RR["research-report<br/>证据链深度研报"]
      PTM["position-thesis-monitor<br/>持仓逻辑跟踪"]
      PAA["price-action-arena<br/>K线价格行为实战台"]
    end
    subgraph O["4. 买方交付闭环 (Private)"]
      BD["buyside-delivery-pipeline<br/>Word / PPTX 交付流水线"]
    end

    D --> R
    Q --> R
    R --> O
```

---

### 一、独立核心项目与可玩发布

以下项目各自拥有独立仓库与维护节奏：

| 项目 | 解决什么问题 | 立即查看 / 体验 |
| :--- | :--- | :--- |
| **[research-studio](https://github.com/AlphaMao1/research-studio)** | 把持续演进的研究观点和经营假设模型打通同步。AI 在沙箱里提议改动并附带证据，由你逐条审阅决定，项目永远不会失控。 | **[在线沙箱体验 →](https://research-studio-856206696998.us-central1.run.app)**<br>全栈应用（Python + React） |
| **[company-anatomia](https://github.com/AlphaMao1/company-anatomia)** | 空间纵轴看六层（市场→链条→同业→财务→运转→单点），时间横轴左锁真账右拧物理阀门推演未来五年。把分散财报收成能缩放、能验算的立体地图，内置 SpaceX、蜜雪冰城、阿里巴巴三套跨行业标杆与便携 Agent Skill。 | **[在线交互沙盘 →](https://alphamao1.github.io/company-anatomia/)**<br>开源引擎（Apache-2.0） |
| **[AlphaMao-technology-mapping](https://github.com/AlphaMao1/AlphaMao-technology-mapping)** | 看未来科技核心是看团队：过去做过什么，决定了他们怎么选技术路线。把论文、实验室与创业公司串成全景图谱与 16:9 汇报页。 | **[Robot Atlas 在线图谱 →](https://alphamao1.github.io/robot-atlas/)**<br>独立 Skill（60★） |
| **[price-action-arena](https://github.com/AlphaMao1/price-action-arena)** | 教材静态复盘图看的是事后答案，练不出盘中执行力。在 208 局真实 A 股（T+1）与美股/ETF（T+0）历史裸 K 上盲测画线、10% 逐拍调仓、与防偷看 AI 对战并完成 4 帧动态画线复盘。 | **[在线开玩 →](https://alphamao1.github.io/price-action-arena/?lang=zh)**<br>可玩发布（网页版 & 离线单文件） |
| **[progressive-investment-research](https://github.com/AlphaMao1/progressive-investment-research)** | 早期纯 Skill 版的渐进式公司研究档案库，用于解决 AI 一次性研报不留存的问题 *（低频维护中；完整工作台已演进至 `research-studio`）*。 | **[查看仓库 →](https://github.com/AlphaMao1/progressive-investment-research)**<br>独立 Skill（10★） |

#### 实景展示

<p>
  <a href="https://github.com/AlphaMao1/research-studio"><img src="./showcase/exhibit_01_research_studio.png" alt="Research Studio 基本面投研工作台" width="100%"></a>
</p>
<p>
  <a href="https://alphamao1.github.io/company-anatomia/"><img src="./showcase/exhibit_08_company_anatomia.png" alt="Company Anatomia 跨行业商业解剖与估值沙盘（SpaceX × 蜜雪冰城 × 阿里巴巴）" width="100%"></a>
</p>
<p>
  <a href="https://github.com/AlphaMao1/AlphaMao-technology-mapping"><img src="./showcase/exhibit_02_tech_mapping.png" alt="磁约束核聚变技术源流图谱" width="100%"></a>
</p>
<p>
  <a href="https://github.com/AlphaMao1/price-action-arena"><img src="./showcase/exhibit_07_price_action_arena.png" alt="Price Action Arena K线价格行为实战台" width="100%"></a>
</p>

---

### 二、可直接安装的轻量研究模块（`modules/`）

以下 `SKILL.md` 模块在本仓库持续维护：

| 模块 | 解决什么问题 | 目录与案例 |
| :--- | :--- | :--- |
| **Reverse Valuation** | 传统 DCF 容易沦为“先有目标价再倒凑假设”；不如反过来先看懂当前股价已经隐含了怎样的增长与利润率路径。 | [`modules/reverse-valuation/`](./modules/reverse-valuation/)<br>[Palantir 在线交互报告 →](https://alphamao1.github.io/palantir-reverse-dcf-report/) |
| **Market Sizing** | 告别拍脑袋写死数字的伪精密测算。先锁清市场边界，再生成首页即结论、公式联动可调的 Excel TAM/SAM/SOM 模型。 | [`modules/market-sizing/`](./modules/market-sizing/) |
| **Position Thesis Monitor** | 跟踪二级持仓时，对照你**最初的买入逻辑与证伪条件**去筛新公告与行情变动，不被日常波动带偏节奏。 | [`modules/position-thesis-monitor/`](./modules/position-thesis-monitor/) |
| **Research Report** | 围绕真实经营对象和一手证据写公司与行业深研，让读者能顺着正文自己推演、复核与更新，不堆砌 AI 空话。 | [`modules/research-report/`](./modules/research-report/) |

#### 估值与测算样例（全部基于公开市场数据）

配套在线案例：**[Palantir 反向 DCF 交互报告](https://alphamao1.github.io/palantir-reverse-dcf-report/)**（[源码](https://github.com/AlphaMao1/palantir-reverse-dcf-report)）。

<p>
  <a href="https://alphamao1.github.io/palantir-reverse-dcf-report/"><img src="./showcase/exhibit_03_reverse_dcf.png" alt="Palantir 反向 DCF 案例" width="100%"></a>
</p>
<p>
  <a href="./modules/market-sizing/"><img src="./showcase/exhibit_04_market_sizing.png" alt="市场规模测算 Excel 模型概览" width="100%"></a>
</p>

---

### 三、未开源系统与在研架构（`architecture/`）

出于合规与机构交付边界，以下内部工具暂不公开源码，仅提供一页纸架构说明与脱敏样张：

| 系统 | 状态 | 解决什么问题 | 架构说明 |
| :--- | :--- | :--- | :--- |
| **买方交付流水线** | `Private · Production` | 让 Word 投决报告（保留修订痕迹与人工批注）和 16:9 原生可编辑 PPTX 共享同一套核验事实，修改不漂移。 | [`buyside-delivery-pipeline.zh-CN.md`](./architecture/buyside-delivery-pipeline.zh-CN.md) |
| **一级市场 Mapping & Sourcing 引擎** | `Private · Active Dev` | 跨公开源梳理国内赛道企业差异，结合融资线索追查可实际联系的公司、投资人或转介绍路径。 | [`primary-market-sourcing.zh-CN.md`](./architecture/primary-market-sourcing.zh-CN.md) |
| **30 日多源边际变化雷达** | `In Development` | 滚动扫描过去 30 天跨信源动态，把真正影响持仓判断的边际变化聚出来。 | [`marginal-change-radar.zh-CN.md`](./architecture/marginal-change-radar.zh-CN.md) |

---

## For AI Agents & Developers

### 快速安装轻量模块（`SKILL.md`）

支持 Claude Code、Codex、Cursor、Kiro 等宿主：

```bash
npx skills add AlphaMao1/investment-ai-lab --skill reverse-valuation
npx skills add AlphaMao1/investment-ai-lab --skill market-sizing
npx skills add AlphaMao1/investment-ai-lab --skill position-thesis-monitor
npx skills add AlphaMao1/investment-ai-lab --skill research-report
```

### 共通工程边界

- **先审阅再落盘**：AI 在沙箱或独立回合里提议改动，由人类核对差异后决定是否采纳，绝不静默覆盖底稿。
- **确定性代码做计算**：多期财务排期（`Decimal`）、Excel 公式链（`workbook_qa.py`）与反向 DCF 求解全部由代码与公式完成，模型不口算数字。
- **一手出处锚定**：每个节点、参数与结论均绑定公开披露或学术记录，缺失数据显式标为缺口，不靠脑补填平。

### 常见问题（FAQ）

- **仓库之间是什么关系？** 完整独立系统（[`research-studio`](https://github.com/AlphaMao1/research-studio)、[`company-anatomia`](https://github.com/AlphaMao1/company-anatomia)、[`AlphaMao-technology-mapping`](https://github.com/AlphaMao1/AlphaMao-technology-mapping)、[`price-action-arena`](https://github.com/AlphaMao1/price-action-arena)、[`progressive-investment-research`](https://github.com/AlphaMao1/progressive-investment-research)）在各自独立仓维护；轻量模块在 `modules/`；未开源内部系统见 `architecture/`。
- **没有付费金融终端能跑吗？** 可以，反向 DCF 求解器零第三方依赖，市场规模测算校验脚本完全本地运行。

---

*本仓库所有公开案例、数据表与样张均基于公开市场披露、公开学术数据库或明确标注的合成样例，不构成任何投资建议。*

*更多开源项目见 [github.com/AlphaMao1](https://github.com/AlphaMao1) · [AlphaMao_Skills](https://github.com/AlphaMao1/AlphaMao_Skills) · [MIT License](LICENSE)。*
