# Reverse Valuation (Expectations Investing)

[简体中文](README.md) | **English**

**Stop tweaking DCF assumptions to justify a target price — start from today's stock price and unpack the exact revenue growth, margin, and forecast horizon the market is already pricing in.**

> **[Explore a Live Case Study: Palantir (PLTR) Reverse DCF Report →](https://alphamao1.github.io/palantir-reverse-dcf-report/)** ([source repo](https://github.com/AlphaMao1/palantir-reverse-dcf-report/blob/main/README.en.md))

<p>
  <a href="https://alphamao1.github.io/palantir-reverse-dcf-report/"><img src="../../showcase/exhibit_03_reverse_dcf.png" alt="Palantir Reverse DCF Interactive Report" width="100%"></a>
</p>

## Why This Exists

Traditional DCF models often turn into confirmation bias: you already have a price target in mind, so you nudge growth or terminal multiples until the spreadsheet agrees.

Built on Michael Mauboussin & Alfred Rappaport's *Expectations Investing*, **Reverse Valuation** flips the question: **what operating path must this company actually deliver to justify today's share price?** Once you see the implied growth and margin combinations clearly, judging whether expectations are too high or too low becomes a grounded fundamental question instead of a spreadsheet guessing game.

## What You Get

- **Market-implied operating paths** — solves for the implied forecast period, revenue growth, operating margin, and reinvestment rate baked into today's price.
- **Equivalent growth × margin trade-off tables** — shows multiple operating paths that justify the same valuation so you can judge which ones are realistic.
- **Code does the math** — zero-dependency Python solver handles all root-finding and discounting cleanly from primary financial disclosures.

## Quick Install

Install into Claude Code, Codex, Cursor, or Kiro:

```bash
npx skills add AlphaMao1/investment-ai-lab --skill reverse-valuation
```

Example prompt:

> *"Run a reverse DCF on [Ticker] using its latest 10-K/10-Q and current share price — show what 5-year and 10-year revenue growth and operating margin combinations today's price implies."*

---

## For AI Agents & Developers

- **Full Protocol**: [`SKILL.md`](./SKILL.md)
- **Zero-Dependency Solver**: [`scripts/reverse_valuation.py`](./scripts/reverse_valuation.py) (Python 3.10+ stdlib only; aligns price and cash-flow basis before solving).

---

*Part of [investment-ai-lab](../../README.en.md) · [MIT License](../../LICENSE).*
