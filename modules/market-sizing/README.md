# Market Sizing

**English** | [简体中文](README.zh-CN.md)

**Build an adjustable, formula-driven Excel TAM/SAM/SOM market sizing model where every assumption is traceable — no hardcoded guesses, no false precision.**

<p>
  <img src="../../showcase/exhibit_04_market_sizing.png" alt="Market Sizing Formula-First Excel Overview" width="100%">
</p>

## Why This Exists

Estimating a market size (TAM/SAM/SOM) isn't conceptually hard — it's structured Fermi decomposition. The real friction is everything around it:

1. Data is scattered across filings, white papers, and public databases.
2. Once you build version 1, tweaking one assumption breaks formulas or leaves stale hardcoded numbers behind.
3. In a review meeting, someone asks *"where did that 20% penetration rate come from?"* and you have to reconstruct the trail from scratch.

**Market Sizing** doesn't pretend to calculate a magically exact number — markets are inherently uncertain. Instead, it turns sizing into a clean, transparent, adjustable **Excel workbook + decision memo** that anyone can stress-test and audit.

## What You Get

- **Locked five-axis market boundaries before any math** — product scope, geography, buyer segment, time period, and unit so incompatible definitions never mix into one number.
- **Formula-first Excel workbook (`核心结论` on Sheet 1)** — Sheet 1 gives an executive overview of annual TAM/SAM/SOM and market breakdown powered 100% by live Excel formulas; change any input and the whole workbook refreshes.
- **Source cards & assumption ledger** — every number links back to a source card and every rate/share/penetration assumption records its reasoning (no bare `5%` guesses).
- **Primary model + side check + deterministic scenarios** — supports Bottom-up, Top-down, Substitution, Value-chain, and Value-based architectures, using cross-checks to surface scope gaps and deterministic Bear/Base/Bull sensitivity tables instead of black-box Monte Carlo.

## Quick Install

Install into Claude Code, Codex, Cursor, or Kiro:

```bash
npx skills add AlphaMao1/investment-ai-lab --skill market-sizing
```

Example prompt:

> *"Build a 2025–2030 TAM/SAM/SOM Excel model for China's commercial pet cat food market using bottom-up (cat population × annual spend) plus a top-down cross-check, with full source cards and sensitivity scenarios."*

---

## For AI Agents & Developers

- **Full Protocol**: [`SKILL.md`](./SKILL.md)
- **Scripts**:
  - `scripts/report_generator.py` — generates the formula-first multi-sheet `.xlsx` workbook and matching Markdown memo
  - `scripts/workbook_qa.py` — verifies live formula chains, catches broken references and hardcoded overrides
  - `scripts/render_exhibit.py` — (optional) renders a 16:9 Style A presentation exhibit (PNG + SVG) from the same model JSON
  - `scripts/test_market_sizing_contract.py` — automated contract tests (`python -B -m unittest scripts/test_market_sizing_contract.py`)
- **References**: `references/methodology.md`, `references/data_sources.md`, `references/fermi_patterns.md`, `references/industry_templates.md`

---

*Part of [investment-ai-lab](../../README.md) · [MIT License](./LICENSE).*
