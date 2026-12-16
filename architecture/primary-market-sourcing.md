# Primary-Market Multi-Source Mapping & Sourcing Engine (`pmsource`)

**English** | [简体中文](primary-market-sourcing.zh-CN.md)

> **Status**: `Private · Active Development` (scraping recipes and personal contact-matching code remain private; all entities and tables below are 100% synthetic examples)

![Primary-Market Mapping & Sourcing Architecture](../showcase/exhibit_06_primary_sourcing.png)

## 1. Core Investment Workflow Pain Points

Mapping an unfamiliar private-market sector requires reconciling fragmented signals across venture news feeds, VC portfolio pages, trade-show exhibitor lists, company sites, and personal contact graphs:
1. **Coverage Bias**: Relying only on funding press releases systematically misses bootstrapped manufacturers and national-lab spin-offs that have not announced rounds.
2. **Brittle Scrapers & Lost Round History**: Ad-hoc per-site scripts balloon to thousands of lines, lack raw evidence hashing or window watermarks, and frequently overwrite earlier financing rounds.
3. **Fragmented Tables & Placeholder Intro Chains**: Splitting business profiles, funding records, and contacts across spreadsheets — or outputting unactionable placeholders like "internal VC contact (unnamed)" — breaks real-world sourcing execution.

## 2. Lean Architecture (Declarative Foundation + `<600`-Line Engine)

The core business engine stays under **600 lines of Python**, delegating transport, SSR extraction, and watermark tracking to a shared declarative crawler foundation using 15–25-line YAML recipes:

```mermaid
flowchart LR
    Y["Declarative YAML Recipes<br/>VC News · Portfolios · Trade Shows"] --> CF["Unified Async Crawler Foundation<br/>SSR Unpacking · WindowWatermark · raw_sha256"]
    CF --> EN["Concurrent Enrichment<br/>Publish Dates · Product Diffs · Stops at blocked_gate"]
    L["Authorized Local Clip (clip)<br/>User-exported PDF / Notes"] --> EN
    VCF["Local Contacts (.vcf) + Public Investor/FA Graph"] --> RT["<=3-Degree Anti-Placeholder Router<br/>A/B/C/U Tiers · Blocks Unnamed Chains"]
    EN --> EX["19-Column Single-Table Export<br/>XLSX / CSV / JSON / MD"]
    RT --> EX
```

## 3. Anti-Hallucination & Compliance Guardrails

- **Per-Source `WindowWatermark` & `raw_sha256` Provenance**: Every record preserves its raw content hash and verified publication timestamp; multi-round financing history is appended rather than overwritten; disclosed revenue and backlog/orders are strictly separated into distinct columns.
- **Strict Site-Gate Compliance**: Never bypasses CAPTCHAs or login walls; encountering a gate immediately records `blocked_gate` and routes to `clip` for user-authorized local imports under the same provenance schema.
- **Anti-Placeholder ≤3-Degree Routing**: Joins local `.vcf` contacts with publicly disclosed lead investors and financial advisors to compute concrete warm-intro paths (at most two intermediaries), programmatically rejecting unnamed placeholder chains.
- **One-Row-Per-Company Acceptance Standard**: Exports a clean 19-column master table (zero merged cells, frozen header/company panes) exposing business differentiation, financing history, actionable intro route, and explicit evidence gaps side by side.

---

[← Back to Investment AI Lab](../README.en.md)
