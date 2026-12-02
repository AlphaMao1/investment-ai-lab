# Reverse Valuation · 反向现金流估值

[English](README.md) | **简体中文**

基于 Mauboussin & Rappaport《预期投资》框架构建的反向 DCF 估值工作流与零依赖 Python 标准库求解器（`scripts/reverse_valuation.py`），从现价倒推市场隐含的增长、利润率、预测期与再投资条件。

## 在线公开案例

- **[Palantir 反向 DCF 在线交互研究报告](https://alphamao1.github.io/palantir-reverse-dcf-report/)**（[源码仓库](https://github.com/AlphaMao1/palantir-reverse-dcf-report)）——完整展示现金流折现反求、经营等值组合与来源下钻。

## 快速安装

```bash
npx skills add AlphaMao1/investment-ai-lab --skill reverse-valuation
```

完整协议与确定性求解代码见 [`SKILL.md`](./SKILL.md) 与 [`scripts/reverse_valuation.py`](./scripts/reverse_valuation.py)。

---

*隶属 [investment-ai-lab](../../README.zh-CN.md) · 更多项目见 [github.com/AlphaMao1](https://github.com/AlphaMao1) · [MIT License](../../LICENSE)。*
