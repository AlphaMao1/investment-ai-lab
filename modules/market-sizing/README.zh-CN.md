# Market Sizing（市场规模测算）

[English](README.md) | **简体中文**

**建立一份公式联动、假设可追溯、随时可调参数的 Excel TAM/SAM/SOM 市场规模模型——拒绝拍脑袋写死数字，拒绝伪精确。**

<p>
  <img src="../../showcase/exhibit_04_market_sizing.png" alt="Market Sizing Excel 核心结论页示例" width="100%">
</p>

## 为什么做这个 Skill

做投资估 TAM、做产品看市场空间、做战略看增长天花板，市场规模估算的核心逻辑并不复杂——就是费米（Fermi）层层拆解。真正让人头疼的是三件事：

1. 数据散落在财报、白皮书、统计局和行业报告里，手动整理耗时耗力；
2. 算完第一版想改个渗透率或客单价假设，公式容易断链、到处留着写死的常数；
3. 汇报时别人追问一句「这个 20% 怎么来的」，你得把整个推演从头捋一遍。

**Market Sizing** 的目标不是制造“算得很精准”的幻觉——市场规模本来就是量级判断。它解决的是**完整度与可复盘性**：先锁死市场边界，再交付一套全公式驱动的 Excel 模型和配套说明文档，改任何参数全表联动刷新。

## 你会得到什么

- **先锁清五维市场边界，再动笔算账**——先明确产品范围、地理口径、买单主体、时间周期与计量单位，不把两套不同口径混进一个数。
- **首页即「核心结论」的全公式 Excel**——打开 Sheet 1 一眼看清逐年 TAM/SAM/SOM 与子市场构成，所有关键数值全部由 Excel 公式承载，改参数实时重算。
- **每条数据有出处、每个假设有逻辑**——自动沉淀 `source card` 与 `assumption ledger`，拒绝出现没有上下文的“裸比例”（例如凭空拍一个 `5%` 渗透率）。
- **主模型 + 交叉验证 + 确定性情景测试**——支持自下而上、自上而下、替代法、价值链法与价值基础法；用交叉验证暴露口径差异，用清晰的悲观/基准/乐观情景和敏感性分析替代黑盒蒙特卡洛。

## 快速安装

安装到 Claude Code、Codex、Cursor 或 Kiro：

```bash
npx skills add AlphaMao1/investment-ai-lab --skill market-sizing
```

使用示例：

> *“帮我建立中国商业猫粮市场 2025–2030 年的 TAM/SAM/SOM Excel 模型，采用养猫数量 × 年消费自下而上测算，并用宠物市场总盘做自上而下交叉验证，给出完整数据出处和敏感性情景。”*

---

## For AI Agents & Developers

- **完整执行协议**：[`SKILL.md`](./SKILL.md)
- **内置脚本**：
  - `scripts/report_generator.py` — 生成全公式多 Sheet Excel 工作簿与配套 Markdown 备忘录
  - `scripts/workbook_qa.py` — 校验公式链完整性、拦截断链与硬编码常数覆盖
  - `scripts/render_exhibit.py` — （可选）基于同一份模型 JSON 渲染 16:9 Style A 汇报级展示图（PNG + SVG）
  - `scripts/test_market_sizing_contract.py` — 契约测试（`python -B -m unittest scripts/test_market_sizing_contract.py`）
- **参考资料**：`references/methodology.md`、`references/data_sources.md`、`references/fermi_patterns.md`、`references/industry_templates.md`

---

*隶属 [investment-ai-lab](../../README.zh-CN.md) · [MIT License](./LICENSE)。*
