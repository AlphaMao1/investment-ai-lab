# 30-Day Multi-Source Marginal Change Radar (`investment-last30days`)

**English** | [简体中文](marginal-change-radar.zh-CN.md)

> **Status**: `In Development` (architecture placeholder — full documentation and public-equity showcase will be published upon evaluation sign-off)

## 1. Objective

A platform-agnostic **30-day multi-source marginal-change scanner** for listed equities and public-market sectors, addressing the fragmentation of filings, earnings transcripts, industry releases, and technical community discussions when tracking what actually changed fundamentals over the last 30 days.

## 2. Planned Architecture Boundaries

- **Declarative Multi-Source Ingestion**: Unified YAML recipes over public disclosures, wire releases, and transcript feeds with explicit time windows and raw-source hashing.
- **Marginal-Change Clustering (Not Generic News Summaries)**: Deduplicates consensus repetition and clusters only incremental evidence that shifts operating assumptions or valuation drivers.
- **Pluggable Downstream Feeds**: Emits structured JSON / Markdown delta packets consumable by [`research-studio`](https://github.com/AlphaMao1/research-studio/blob/main/README.en.md) isolated exploration rounds or [`position-thesis-monitor`](../modules/position-thesis-monitor/README.en.md).

---

*This page reserves the architecture slot for an active-development module; benchmark results and public-market exhibits will follow upon completion.*

[← Back to Investment AI Lab](../README.en.md)
