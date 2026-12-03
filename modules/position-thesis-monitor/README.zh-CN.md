# Position Thesis Monitor · 持仓论点监控

[English](README.md) | **简体中文**

**把新闻、电话会、财报和日线行情持续放回你的原始持有理由里检验，识别新证据、价格压力与尚待解释的分歧。**

## 为什么做这个 Skill

持仓时间一长，每天的涨跌波动和满屏资讯很容易冲淡你最初的买入逻辑：要么基本面出现裂痕却在自我安慰，要么被不相关的短期噪音吓得草率决策。

本工具把“日常筛选”与“深入研究”拆开——既可作为 Agent Skill 加载，也提供可独立运行的 Python 命令行工具。你可以先只给出标的与信源、再逐步补充假设，也可以先用模拟模式回放历史事件。

## 它怎样工作

| 环节 | 负责什么 |
| :--- | :--- |
| **本地程序** | 保存资料来源与公开时间；计算收益、回撤、均线、量能等指标；执行明确的风险条件；维护证据、任务与提醒状态。 |
| **Jev 分类器** | 判断资料适用范围、证据性质和方向；判断行情变化类型及其与投资假设的关系，返回结构化结果与置信度。 |
| **宿主 Agent / 人工复核** | 对值得深挖的分歧核对一手原文，解释资料与行情背离的原因，产出带证据的研究结论与下一步观察点。 |

资料和行情并列输入，按投资假设与公开时间汇合：普通变化静默归档，有关证据进入复核，重要分歧生成研究任务，明确的风险阈值直接触发提醒。

> **当前实现范围**：程序、Jev 调用、证据归并、研究任务与提醒状态均有完整代码；深入研究由运行 Skill 的宿主 Agent 按 [研究闭环](references/review.md) 领取并回填。定时调度、真实行情接入与通知渠道需按需自行配置。

## 快速安装与五分钟模拟试跑

在支持 `SKILL.md` 的 Agent（Claude Code / Codex / Cursor / Kiro）中直接安装：

```bash
npx skills add AlphaMao1/investment-ai-lab --skill position-thesis-monitor
```

也可以直接运行独立命令行（需要 Python 3.11+ 标准库，把持久工作区 `<workspace>` 放在 Git 仓库之外，并通过环境变量或 `<workspace>/.secrets/typesafe.env` 提供 `TYPESAFE_API_KEY`）：

```bash
python scripts/ptm.py --workspace <workspace> plan examples/plan.json
python scripts/ptm.py --workspace <workspace> check
python scripts/ptm.py --workspace <workspace> cycle DEMO examples/market-cycle.json --as-of 2026-01-02T23:00:00-05:00
python scripts/ptm.py --workspace <workspace> day DEMO --date 2026-01-02
```

---

## For AI Agents & Developers

- **常用命令**：`plan` / `capture` / `ingest` / `run` / `cycle` / `status` / `day` / `claim` / `complete` / `defer` / `resume`（详见 [执行与状态](references/runtime.md)、[建档与监控计划](references/intake.md)、[统一证据流](references/unified-evidence.md)、[回放与验收](references/replay.md) 与 [`SKILL.md`](SKILL.md)）。
- **重要边界**：Jev 置信度表示分类把握而非投资胜率；只产出提醒与研究任务、绝不自动下单；`simulation` 与真实工作区严格隔离；历史行情不足时显式保留缺口，绝不编造价格序列。
- **单元测试**（使用模拟响应，无需 API Key）：
  ```bash
  python -B -m unittest discover -s tests
  ```

---

*隶属 [investment-ai-lab](../../README.zh-CN.md) · [MIT License](./LICENSE)。*
