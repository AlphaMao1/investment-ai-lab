# Reverse Valuation（预期投资 · 反向估值）

[English](README.md) | **简体中文**

**告别“先有目标价、再倒凑假设”的传统 DCF——直接从当前股价反推，看清市场现在到底已经给这家公司定价了怎样的增长、利润率与高增长年限。**

> **[在线交互案例：Palantir (PLTR) 反向 DCF 报告 →](https://alphamao1.github.io/palantir-reverse-dcf-report/)**（[源码仓库](https://github.com/AlphaMao1/palantir-reverse-dcf-report)）

<p>
  <a href="https://alphamao1.github.io/palantir-reverse-dcf-report/"><img src="../../showcase/exhibit_03_reverse_dcf.png" alt="Palantir 反向 DCF 交互案例" width="100%"></a>
</p>

## 为什么做这个 Skill

传统 DCF 很容易沦为“调参游戏”——心里早就想要一个目标价，于是微调增长率和永续倍数直到表里算出想要的数字。

基于 Mauboussin 与 Rappaport 的《预期投资（Expectations Investing）》，**Reverse Valuation** 把问题倒过来问：**按今天的股价，这家公司未来必须兑现怎样的经营路径，才能撑住现在的市值？** 一旦把股价隐含的增长与利润率组合摆在台面上，你就能用基本面常识去判断“市场预期是太乐观还是太悲观”。

## 你会得到什么

- **当前股价隐含的经营路径**——直接反推市场已经计价的预测期长度、营收增速、营业利润率与再投资需求。
- **增长 × 利润率等值组合矩阵**——列出多组支撑当前估值的经营组合，方便对比公司真实商业模式是否达得到。
- **确定性代码求解**——纯 Python 标准库完成折现与连续求根，避免大模型口算估值数字。

## 快速安装

安装到 Claude Code、Codex、Cursor 或 Kiro：

```bash
npx skills add AlphaMao1/investment-ai-lab --skill reverse-valuation
```

使用示例：

> *“基于最新年报/季报和当前股价，帮我对 [目标公司] 做一次反向 DCF 测算，列出当前市值分别隐含了怎样的 5 年/10 年营收增速和营业利润率组合。”*

---

## For AI Agents & Developers

- **完整执行协议**：[`SKILL.md`](./SKILL.md)
- **零依赖求解脚本**：[`scripts/reverse_valuation.py`](./scripts/reverse_valuation.py)（仅用 Python 3.10+ 标准库，强制先对齐股价与现金流口径再求解）。

---

*隶属 [investment-ai-lab](../../README.zh-CN.md) · [MIT License](../../LICENSE)。*
