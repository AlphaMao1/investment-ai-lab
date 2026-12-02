<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/banner_dark.png">
  <source media="(prefers-color-scheme: light)" srcset="./assets/banner_light.png">
  <img alt="Investment AI Lab" src="./assets/banner_light.png" width="100%">
</picture>

**English** | [简体中文](README.zh-CN.md)

A curated portfolio and methodology hub for fundamental investment research and deterministic AI agent engineering — uniting independent open-source systems, reproducible research modules, and sanitized architecture briefs for private production systems.

**Core Design Guardrails**
- **Human Cognitive Sovereignty**: Theses, assumptions, and falsifiers belong to the analyst; external AI agents propose changes through isolated rounds and sandbox diffs — never silent overwrites.
- **Deterministic Computation Boundary**: Financial schedules, Excel formula chains, DCF root-finding, and unit/dimension validation execute in deterministic code (`Decimal` / Python / Excel formulas), never LLM arithmetic.
- **Primary Source Anchoring**: Every node, parameter, and conclusion binds to primary disclosures with explicit timestamps; missing evidence surfaces as explicit gaps rather than model guesses.

---

### System Map

```mermaid
flowchart LR
    subgraph D["1. Sector & Deal Discovery"]
      TM["technology-mapping<br/>Deep-Tech Lineage Atlas"]
      PM["primary-market-sourcing<br/>Primary Mapping & Routing (Private)"]
    end
    subgraph Q["2. Quantitative Sizing & Valuation"]
      MS["market-sizing<br/>Formula-First Excel TAM/SAM/SOM"]
      RV["reverse-valuation<br/>Expectations Investing Reverse DCF"]
    end
    subgraph R["3. Deep Research & Position Monitoring"]
      RS["research-studio<br/>Local-First Workbench + MCP"]
      PR["progressive-investment-research<br/>Cumulative Dossier Model"]
      RR["research-report<br/>Evidence-Anchored Research Method"]
      PTM["position-thesis-monitor<br/>Filings + Price Unified Evidence Flow"]
    end
    subgraph O["4. Buy-Side Delivery Pipeline (Private)"]
      BD["buyside-delivery-pipeline<br/>Single Source of Truth + OOXML/PPTX"]
    end

    D --> R
    Q --> R
    R --> O
```

---

### 1. Independent Open-Source Systems

Each system maintains its own canonical repository, dependencies, and test suite; this hub indexes them in a single workflow view:

| Repository | Investment / Engineering Problem Solved | Key Anti-Hallucination & Engineering Guardrails | Stack |
| :--- | :--- | :--- | :--- |
| **research-studio** *(Private · Releasing Soon)* | Eliminates embedded LLM chatboxes that overwrite theses, mix run-rate ARR with quarterly GAAP revenue, and hallucinate financial math | Git-native belief ledger (immutable `supersedes` chains + falsifiers); 38-digit `Decimal` multi-period engine with unit & `measure_kind` enforcement; stateless loopback MCP (11 tools) + Sandbox Model Diff & 1-click Atomic Undo; bundled offline sandbox (`NASDAQ: ANT` & `688008.SH`) | Full-Stack App<br>Python + React 19 + DuckDB |
| **[AlphaMao-technology-mapping](https://github.com/AlphaMao1/AlphaMao-technology-mapping)** | Deep-tech research often stops at fragmented funding news instead of tracing academic lineage, national-lab spin-offs, and technical divergence | Single Canonical JSON driving dual-mode Graphviz Atlas + 16:9 slide swimlanes; orthogonal `relation_strength` × `evidence_confidence` axes (no `source_refs`, no node); OpenAlex + Wikidata P184 lookup | Standalone Skill<br>60★ · Python + Graphviz |
| **[progressive-investment-research](https://github.com/AlphaMao1/progressive-investment-research)** | Prevents AI research reports from becoming disposable artifacts that lose thesis history and context across research rounds | Human-recoverable `Current Model`, `model-map`, `open-questions`, and `update-log`; single-source-of-truth P0/P1 signal & assumption registry | Standalone Skill<br>10★ · Dossier Protocol |

#### Flagship Workbench & Tech Lineage Exhibits

<p>
  <img src="./showcase/exhibit_01_research_studio.png" alt="Research Studio Live Workbench" width="100%">
</p>
<p>
  <a href="https://github.com/AlphaMao1/AlphaMao-technology-mapping"><img src="./showcase/exhibit_02_tech_mapping.png" alt="Magnetic Confinement Fusion Technology Map" width="100%"></a>
</p>

---

### 2. Open-Source Research Modules (`modules/`)

Lightweight, reusable modules maintained here as their **single canonical source** (compatible with standard `SKILL.md` agent hosts):

| Module | Investment Problem Solved | Deterministic / Anti-Hallucination Mechanism | Path |
| :--- | :--- | :--- | :--- |
| **Reverse Valuation** | Traditional DCF often degenerates into curve-fitting a target price; analysts first need to unpack what operating path today's stock price implies | Built on Mauboussin & Rappaport's *Expectations Investing*; zero-dependency Python stdlib solver for market-implied forecast periods, root-finding, and equivalent growth/margin combinations | [`modules/reverse-valuation/`](./modules/reverse-valuation/)<br>[Live PLTR Case](https://alphamao1.github.io/palantir-reverse-dcf-report/) |
| **Market Sizing** | Sizing models frequently hide hardcoded assumptions behind false-precision Monte Carlo outputs | Locks five-axis market boundaries before modeling; Sheet 1 enforces a formula-driven Executive Overview verified by `workbook_qa.py`; cross-checks expose scope gaps rather than forcing agreement | [`modules/market-sizing/`](./modules/market-sizing/) |
| **Position Thesis Monitor** | Live holding monitoring easily drowns original buy theses and stop-loss criteria in daily news and price noise | Merges filings/transcripts and daily market bars into one unified evidence stream; deterministic code manages chunking, watermarks, and extreme-risk triggers with two-stage scope-before-direction checks | [`modules/position-thesis-monitor/`](./modules/position-thesis-monitor/) |
| **Research Report** | AI research prose often stacks macro clichés and skips intermediate causal steps so readers cannot audit conclusions | Anchors causal chains and comparisons on a single traceable operating unit; includes an original public-market semiconductor & personal-agent supply-chain case study (10 mechanism figures) | [`modules/research-report/`](./modules/research-report/) |

#### Valuation & Sizing Exhibits (Public Market Data Only)

Live interactive reverse DCF companion showcase: **[Palantir Reverse DCF Interactive Report](https://alphamao1.github.io/palantir-reverse-dcf-report/)** ([source repository](https://github.com/AlphaMao1/palantir-reverse-dcf-report)).

<p>
  <a href="https://alphamao1.github.io/palantir-reverse-dcf-report/"><img src="./showcase/exhibit_03_reverse_dcf.png" alt="Palantir Reverse DCF Showcase" width="100%"></a>
</p>
<p>
  <a href="./modules/market-sizing/"><img src="./showcase/exhibit_04_market_sizing.png" alt="Market Sizing Formula-First Overview" width="100%"></a>
</p>

---

### 3. Private & In-Development System Architecture (`architecture/`)

For compliance, institutional boundaries, or active-development status, source code for the systems below remains private; each brief documents the system architecture, guardrails, and sanitized/synthetic exhibits:

| System | Status | Core Engineering Summary | Architecture Brief |
| :--- | :--- | :--- | :--- |
| **Buy-Side Single Source of Truth & Native Delivery Pipeline** | `Private · Production` | Canonical `project-facts.current.json` control plane with `base_facts_hash` write guards; pre-draft primary-source fact gate; native OOXML Track Changes preserving human edits & footnotes; 16:9 editable PPTX & COM render QA | [`buyside-delivery-pipeline.md`](./architecture/buyside-delivery-pipeline.md) |
| **Primary-Market Multi-Source Mapping & Sourcing Engine** | `Private · Active Dev` | `<600`-line Python engine over declarative YAML recipes (`WindowWatermark` + `raw_sha256` hashing + strict login-gate compliance); ≤3-degree anti-placeholder routing; single-table 19-column XLSX/CSV/JSON/MD delivery | [`primary-market-sourcing.md`](./architecture/primary-market-sourcing.md) |
| **30-Day Multi-Source Marginal Change Radar** | `In Development` | Platform-agnostic 30-day incremental scanner and thesis-relevant marginal-change clusterer for listed equities and public-market sectors | [`marginal-change-radar.md`](./architecture/marginal-change-radar.md) |

---

### Quick Install (`SKILL.md` Agent Hosts)

Install individual modules via `npx skills` or point any `SKILL.md`-compatible agent host (Claude Code / Codex / Antigravity / Cursor) to `modules/<name>`:

```bash
npx skills add AlphaMao1/investment-ai-lab --skill reverse-valuation
npx skills add AlphaMao1/investment-ai-lab --skill market-sizing
npx skills add AlphaMao1/investment-ai-lab --skill position-thesis-monitor
npx skills add AlphaMao1/investment-ai-lab --skill research-report
```

## Comparison & FAQ

| Dimension | Chat-First AI Financial Tools | Investment AI Lab Architecture |
| :--- | :--- | :--- |
| **Thesis Ownership** | LLM chat overwrites notes silently | Human analyst owns beliefs, falsifiers, and final promotion |
| **Financial Arithmetic** | LLM estimates tables in text | Deterministic Python (`Decimal` / stdlib solvers) and formula-first Excel verified by QA scripts |
| **Source Auditability** | Unanchored summaries | Primary disclosures, public academic graphs, and explicit data-gap flags |

### FAQ

- **How is this repository organized?** Independent full systems (`AlphaMao-technology-mapping`, `progressive-investment-research`, and upcoming `research-studio`) live in their own canonical repos; lightweight modules live under `modules/`; non-public production systems are documented under `architecture/`.
- **Can I run the quantitative modules without paid financial terminals?** Yes — the reverse DCF solver uses zero-dependency Python stdlib, and the market-sizing workbook QA runs locally on public disclosures.

---

*All public cases, tables, and visual exhibits in this repository rely exclusively on public market disclosures, public academic databases, or clearly labeled synthetic examples. Nothing herein constitutes investment advice.*

*More open-source systems & agent workflows at [github.com/AlphaMao1](https://github.com/AlphaMao1) · [AlphaMao_Skills](https://github.com/AlphaMao1/AlphaMao_Skills) · [MIT License](LICENSE).*
