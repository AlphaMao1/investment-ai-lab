<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/banner_dark.png">
  <source media="(prefers-color-scheme: light)" srcset="./assets/banner_light.png">
  <img alt="Investment AI Lab" src="./assets/banner_light.png" width="100%">
</picture>

[简体中文](README.md) | **English**

**Open-source AI tools for fundamental investors — let AI handle the heavy lifting while you stay in control of the thesis, the assumptions, and the model.**

Most investment AI tools today optimize for quick stock summaries or technical trading signals. **Investment AI Lab** comes from a primary-market fundamental investing perspective: every tool here is built to help you trace real teams and industry structure, turn qualitative research into legible operating assumptions, and keep humans firmly in the driver's seat so complex research never runs away from you.

---

### How the Pieces Fit Together

```mermaid
flowchart LR
    subgraph D["1. Sector & Team Discovery"]
      TM["technology-mapping<br/>Hard-Tech Lineage Maps"]
      PM["primary-market-sourcing<br/>Primary Mapping & Routing (Private)"]
    end
    subgraph Q["2. Sizing & Valuation"]
      MS["market-sizing<br/>Editable TAM/SAM/SOM Excel"]
      RV["reverse-valuation<br/>Expectations Reverse DCF"]
      CA["company-anatomia<br/>6+1 Spatial Anatomy & DCF Engine"]
    end
    subgraph R["3. Deep Research & Market Training"]
      RS["research-studio<br/>Fundamental Research Workbench"]
      PR["progressive-investment-research<br/>Rolling Research Dossier"]
      RR["research-report<br/>Evidence-Backed Research Writing"]
      PTM["position-thesis-monitor<br/>Holdings & Thesis Monitor"]
      PAA["price-action-arena<br/>Price Action Candlestick Arena"]
    end
    subgraph O["4. Buy-Side Delivery (Private)"]
      BD["buyside-delivery-pipeline<br/>Word / PPTX Delivery Pipeline"]
    end

    D --> R
    Q --> R
    R --> O
```

---

### 1. Flagship Projects & Playable Releases

Each project lives in its own repository with its own docs and release cycle:

| Project | What Problem It Solves | Try It / Explore |
| :--- | :--- | :--- |
| **[research-studio](https://github.com/AlphaMao1/research-studio/blob/main/README.en.md)** | Keeps your evolving investment thesis and operating assumptions in sync. AI drafts evidence updates and sandboxed model changes; you review every driver and keep full control. | **[Live Sandbox Demo →](https://research-studio-856206696998.us-central1.run.app)**<br>Full-Stack App (Python + React) |
| **[company-anatomia](https://github.com/AlphaMao1/company-anatomia/blob/main/README.en.md)** | Six spatial layers (market → chain → peers → ledger → scaling → unit cutaway) crossed with time (locked audited history on the left, live leaf-driver valves on the right). Turns scattered filings into a zoomable, auditable map with SpaceX, Mixue & Alibaba benchmarks and a portable Agent Skill. | **[Live Workbench →](https://alphamao1.github.io/company-anatomia/?lang=en)**<br>Open-Source Engine (Apache-2.0) |
| **[AlphaMao-technology-mapping](https://github.com/AlphaMao1/AlphaMao-technology-mapping/blob/main/README.en.md)** | In frontier hard-tech, what a team built in the past shapes the technical route they choose. Traces labs, papers, and spin-offs into a clear lineage map & 16:9 slide. | **[Robot Atlas Live Map →](https://alphamao1.github.io/robot-atlas/)**<br>Standalone Skill (60★) |
| **[price-action-arena](https://github.com/AlphaMao1/price-action-arena/blob/main/README.en.md)** | Textbook chart screenshots teach hindsight, not execution. Practice reading real CN (T+1) & US/ETF (T+0) daily bars blind — draw key levels, size in 10% steps, duel a zero-leakage AI, and inspect 4-frame post-match coaching. | **[Play Live →](https://alphamao1.github.io/price-action-arena/)**<br>Playable Release (Web & Offline HTML) |
| **[progressive-investment-research](https://github.com/AlphaMao1/progressive-investment-research/blob/main/README.en.md)** | Earlier Skill-only workflow for keeping rolling company research dossiers instead of one-shot AI reports *(lightly maintained; full workbench now lives in `research-studio`)*. | **[Dossier Repo →](https://github.com/AlphaMao1/progressive-investment-research/blob/main/README.en.md)**<br>Standalone Skill (10★) |

#### Live Exhibits

<p>
  <a href="https://github.com/AlphaMao1/research-studio/blob/main/README.en.md"><img src="./showcase/exhibit_01_research_studio.png" alt="Research Studio Fundamental Research Workbench" width="100%"></a>
</p>
<p>
  <a href="https://alphamao1.github.io/company-anatomia/?lang=en"><img src="./showcase/exhibit_08_company_anatomia.png" alt="Company Anatomia Interactive Business Anatomy Engine (SpaceX × Mixue × Alibaba)" width="100%"></a>
</p>
<p>
  <a href="https://github.com/AlphaMao1/AlphaMao-technology-mapping/blob/main/README.en.md"><img src="./showcase/exhibit_02_tech_mapping.png" alt="Magnetic Confinement Fusion Technology Map" width="100%"></a>
</p>
<p>
  <a href="https://github.com/AlphaMao1/price-action-arena/blob/main/README.en.md"><img src="./showcase/exhibit_07_price_action_arena.png" alt="Price Action Arena Interactive Candlestick Simulator" width="100%"></a>
</p>

---

### 2. Ready-to-Use Research Skills (`modules/`)

Lightweight standalone `SKILL.md` workflows maintained right here:

| Module | What Problem It Solves | Explore |
| :--- | :--- | :--- |
| **Reverse Valuation** | Traditional DCFs easily turn into tweaking assumptions to justify a target price. Instead, unpack what growth and margin path today's stock price already implies. | [`modules/reverse-valuation/`](./modules/reverse-valuation/README.en.md)<br>[Live Palantir Case →](https://alphamao1.github.io/palantir-reverse-dcf-report/) |
| **Market Sizing** | Stop hiding hardcoded guesses inside messy spreadsheets. Locks clear market boundaries first and builds a clean, formula-driven Excel TAM/SAM/SOM model you can actually adjust. | [`modules/market-sizing/`](./modules/market-sizing/README.en.md) |
| **Position Thesis Monitor** | Keeps track of live holdings by checking new filings, news, and price moves against your *original* buy thesis and stop-loss criteria — so daily noise doesn't make you forget why you bought. | [`modules/position-thesis-monitor/`](./modules/position-thesis-monitor/README.en.md) |
| **Research Report** | Helps turn raw evidence into deep company and sector reports where every causal step can be traced and checked by the reader — no generic AI filler. | [`modules/research-report/`](./modules/research-report/README.en.md) |

#### Valuation & Sizing Exhibits (Public Market Data Only)

Interactive companion case: **[Palantir Reverse DCF Report](https://alphamao1.github.io/palantir-reverse-dcf-report/)** ([source](https://github.com/AlphaMao1/palantir-reverse-dcf-report/blob/main/README.en.md)).

<p>
  <a href="https://alphamao1.github.io/palantir-reverse-dcf-report/"><img src="./showcase/exhibit_03_reverse_dcf.png" alt="Palantir Reverse DCF Showcase" width="100%"></a>
</p>
<p>
  <a href="./modules/market-sizing/README.en.md"><img src="./showcase/exhibit_04_market_sizing.png" alt="Market Sizing Formula-First Overview" width="100%"></a>
</p>

---

### 3. Private & In-Development Systems (`architecture/`)

For institutional and compliance boundaries, source code for these internal tools stays private; each brief documents the architecture and sanitized exhibits:

| System | Status | What It Does | Brief |
| :--- | :--- | :--- | :--- |
| **Buy-Side Delivery Pipeline** | `Private · Production` | Keeps investment memos (Word with Track Changes) and committee decks (editable 16:9 PPTX) synced to one verified fact base without overwriting human edits. | [`buyside-delivery-pipeline.md`](./architecture/buyside-delivery-pipeline.md) |
| **Primary-Market Sourcing Engine** | `Private · Active Dev` | Maps domestic private-market companies across public sources and surfaces reachable company, investor, or warm-intro paths in one clean table. | [`primary-market-sourcing.md`](./architecture/primary-market-sourcing.md) |
| **30-Day Marginal Change Radar** | `In Development` | Scans multi-source updates over rolling 30-day windows and surfaces thesis-relevant marginal changes for tracked equities and sectors. | [`marginal-change-radar.md`](./architecture/marginal-change-radar.md) |

---

## For AI Agents & Developers

### Quick Install (`SKILL.md` Modules)

Install any lightweight module from this repository into Claude Code, Codex, Cursor, or Kiro:

```bash
npx skills add AlphaMao1/investment-ai-lab --skill reverse-valuation
npx skills add AlphaMao1/investment-ai-lab --skill market-sizing
npx skills add AlphaMao1/investment-ai-lab --skill position-thesis-monitor
npx skills add AlphaMao1/investment-ai-lab --skill research-report
```

### Shared Engineering Guardrails

- **Human Review Before Mutation**: Agents propose changes in isolated sandboxes or review rounds; humans inspect diffs and retain final promotion rights.
- **Code Does the Math**: Multi-period financial schedules (`Decimal`), Excel formula chains (`workbook_qa.py`), and reverse DCF root-finding run in Python/Excel formulas rather than LLM prose arithmetic.
- **Primary Source Anchoring**: Every node, metric, and claim links back to primary disclosures or public academic records; missing data stays explicitly flagged as a gap.

### FAQ

- **How is this repository organized?** Independent full systems ([`research-studio`](https://github.com/AlphaMao1/research-studio/blob/main/README.en.md), [`company-anatomia`](https://github.com/AlphaMao1/company-anatomia/blob/main/README.en.md), [`AlphaMao-technology-mapping`](https://github.com/AlphaMao1/AlphaMao-technology-mapping/blob/main/README.en.md), [`price-action-arena`](https://github.com/AlphaMao1/price-action-arena/blob/main/README.en.md), [`progressive-investment-research`](https://github.com/AlphaMao1/progressive-investment-research/blob/main/README.en.md)) live in their own repositories; reusable skills live in `modules/`; non-public production systems are summarized under `architecture/`.
- **Do the quantitative modules need paid financial terminals?** No — the reverse DCF solver uses zero-dependency Python stdlib, and the market-sizing workbook validator runs locally on public disclosures.

---

*All public cases, tables, and exhibits rely exclusively on public market disclosures, public academic databases, or clearly labeled synthetic examples. Nothing herein constitutes investment advice.*

*More open-source tools at [github.com/AlphaMao1](https://github.com/AlphaMao1) · [AlphaMao_Skills](https://github.com/AlphaMao1/AlphaMao_Skills/blob/main/README.en.md) · [MIT License](LICENSE).*
