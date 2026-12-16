# Buy-Side Single Source of Truth & Native Word / PPTX Delivery Pipeline

**English** | [简体中文](buyside-delivery-pipeline.zh-CN.md)

> **Status**: `Private · Production System` (source code and institutional templates remain private; this brief documents the general architecture and anti-drift guardrails only)

![Buy-Side Delivery Pipeline Architecture](../showcase/exhibit_05_buyside_pipeline.png)

## 1. Core Investment Workflow Pain Points

Across primary and secondary deal cycles, materials evolve through multiple interviews, diligence updates, and committee revisions. Generating Word memos or PPTX decks directly from an LLM fails in three recurring ways:
1. **Metric Drift Across Deliverables**: Revenue, shareholding, or valuation updates land in working notes while the IC Word memo, PPTX deck, and meeting notes diverge right before committee review.
2. **Clobbered Human Edits**: Once an analyst refines language, risk disclosures, and footnotes in Word, subsequent AI revisions overwrite manual edits or break native footnote separators.
3. **Cross-Sector Presentation Gaps**: Generalist IC committees understand business risk and valuation but lack domain-specific physics/engineering priors; AI decks either cram walls of tiny text or recite shallow "policy + CAGR" clichés.

## 2. Three-Layer System Architecture

```mermaid
flowchart TB
    subgraph CP["Layer 1 · Canonical Control Plane (Single Source of Truth)"]
      F["project-facts.current.json<br/>Structured canonical facts & definitions"]
      S["sources/source-manifest.jsonl<br/>Source tiering & public/private boundary"]
      Q["requests/<br/>Change queue guarded by base_facts_hash"]
    end

    subgraph DEL["Layer 2 · Read-Only Delivery Consumers"]
      W["Native Word (OOXML) Chain<br/>Pre-draft primary-source gate · Native Track Changes · proposal.fact-map.json"]
      P["Native 16:9 PPTX Chain<br/>Cognitive bridging storyboard · Swiss grid · 13 chart primitives · deck.fact-map.json"]
    end

    subgraph QA["Layer 3 · Automated Verification Gates"]
      G1["Sanitization & committee-stage blacklist scan"]
      G2["Cross-model read-only factual & arithmetic review"]
      G3["Native Word / PowerPoint COM render inspection"]
    end

    CP -->|"Read-Only Consumption + Hash Check"| DEL
    DEL -.->|"Fact updates submitted as proposals only"| Q
    DEL --> QA
```

## 3. Anti-Hallucination & Engineering Guardrails

- **Strict Ownership & `base_facts_hash` Guard**: The Control Plane owns canonical facts and citations; Word and PPTX consumers are strictly read-only. Any new figure discovered during drafting must be submitted as a structured change request carrying `base_facts_hash`, eliminating silent metric drift.
- **Pre-Draft Primary-Source Gate**: High-risk hard numbers sourced from secondary summaries or company decks (competitor specs, latest valuation dates, FX conversions, arithmetic ratios) must pass a primary-source check before prose drafting starts.
- **Native OOXML Track Changes**: A human-edited `.docx` becomes the new baseline; the toolkit diffs all manual changes and writes subsequent AI updates exclusively via native `<w:del>` / `<w:ins>` XML nodes, preserving 100% of human edits and native footnotes.
- **100% Editable Native PPTX + Render QA**: Every chart, table, and diagram is built as editable native PPTX objects or deterministic Python code plots with `deck.fact-map.json` provenance, verified by exporting PDF/PNG via desktop COM rendering to catch overflow or line-wrap defects.

---

[← Back to Investment AI Lab](../README.en.md)
