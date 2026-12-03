# Research Report

**English** | [简体中文](README.zh-CN.md)

**Write company, sector, and investment research reports grounded in real operating units and primary evidence — so readers can follow your reasoning, check the math, and update the conclusion as new facts arrive.**

## Why This Exists

Most AI-generated investment reports look polished on the surface and collapse the moment you ask *"why?"*. They pile up macro clichés, skip intermediate causal links, and drop conclusions that readers have no way to verify or stress-test.

**Research Report** flips the workflow around a single discipline: anchor your analysis on a **concrete, traceable operating unit** — one customer order, one machine, one unit of cost, or one clinical/engineering milestone — and walk forward step by step so every comparison, number, and judgment can be reproduced right from the text.

## What You Get

- **Causal chains readers can actually check** — for every load-bearing step, explains *what happened first*, *who acts next*, and *under what condition the outcome changes*, marking missing facts as explicit verification questions instead of hand-waving.
- **Apples-to-apples comparisons** — locks a shared task or boundary before comparing competing companies or routes, tracing differences down to specific equipment, unit economics, or risk shifts.
- **Built-in public case studies** — includes cross-industry reference examples (including semiconductor & AI supply-chain mechanism analyses) showing the exact bar for evidence and structure.

## Quick Install

Install into Claude Code, Codex, Cursor, or Kiro:

```bash
npx skills add AlphaMao1/investment-ai-lab --skill research-report
```

Example prompt:

> *"Write a deep-dive sector report on [company / industry] anchored on the core unit economics and supply-chain bottleneck. Keep every key causal jump backed by primary evidence and flag any unverified gaps explicitly."*

---

## For AI Agents & Developers

- **Scope**: Full company/sector investment reports, focused thematic memos, and evidence-driven updates. *Not intended for general tech tutorials, single-fact lookups, or software engineering RFCs.*
- **Full Protocol & References**: See [`SKILL.md`](./SKILL.md) and `references/` (`quality-standard.md`, `full-report.md`, `evidence-and-calculation.md`, `language.md`, `delivery-and-review.md`, `examples.md`).

---

*Part of [investment-ai-lab](../../README.md) · [MIT License](../../LICENSE).*
