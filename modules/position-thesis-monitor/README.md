# Position Thesis Monitor

**English** | [简体中文](README.zh-CN.md)

**Keep live holdings anchored to why you actually bought them — continuously check incoming filings, calls, news, and daily price action against your original buy thesis and risk triggers.**

## Why This Exists

Once you hold a company for months, daily price moves and headlines easily blur your original thesis. It becomes hard to tell whether a 10% drop is market noise or a real crack in your assumptions — and easy to rationalize away warning signs you promised yourself you would respect.

**Position Thesis Monitor** separates routine daily screening from deep research. You can start with a ticker and a few sources, refine your hypotheses over time, or test the full workflow offline using historical simulation mode.

## How It Works

| Layer | Responsibility |
| :--- | :--- |
| **Local Python Runner** | Archives sources & publish timestamps; computes returns, drawdowns, moving averages, and volume metrics; enforces explicit risk triggers; persists evidence, tasks, and alert state in SQLite. |
| **Jev Classifier** | Evaluates whether incoming documents fall in scope and how they support or challenge your thesis; classifies market moves relative to your hypotheses with structured outputs. |
| **Host Agent / Human Review** | Picks up escalated divergences or high-signal items, checks primary disclosures, and writes evidence-backed conclusions and next watchpoints. |

Documents and market bars enter in parallel and converge by thesis and timestamp: routine noise is logged quietly, relevant evidence enters review, meaningful divergences become structured research tasks, and explicit price-risk rules raise alerts immediately.

## Quick Install & 5-Minute Simulation

Install into Claude Code, Codex, Cursor, or Kiro:

```bash
npx skills add AlphaMao1/investment-ai-lab --skill position-thesis-monitor
```

Or run the standalone Python 3.11+ stdlib CLI directly (keep `<workspace>` **outside** any Git repository; set `TYPESAFE_API_KEY` in your environment or `<workspace>/.secrets/typesafe.env`):

```bash
python scripts/ptm.py --workspace <workspace> plan examples/plan.json
python scripts/ptm.py --workspace <workspace> check
python scripts/ptm.py --workspace <workspace> cycle DEMO examples/market-cycle.json --as-of 2026-01-02T23:00:00-05:00
python scripts/ptm.py --workspace <workspace> day DEMO --date 2026-01-02
```

---

## For AI Agents & Developers

- **CLI Commands**: `plan`, `capture`, `ingest`, `run`, `cycle`, `status`, `day`, `claim`, `complete`, `defer`, `resume` (see [`references/runtime.md`](references/runtime.md), [`references/intake.md`](references/intake.md), [`references/unified-evidence.md`](references/unified-evidence.md), [`references/replay.md`](references/replay.md), and [`SKILL.md`](SKILL.md)).
- **Scope & Safety Boundaries**: Jev confidence measures classification certainty, not investment win rate; alerts and research tasks never execute automated trades; `simulation` mode stays cleanly isolated from live workspaces; missing price history surfaces as explicit gaps rather than fabricated bars.
- **Unit Tests** (uses mocked responses, no API key required):
  ```bash
  python -B -m unittest discover -s tests
  ```

---

*Part of [investment-ai-lab](../../README.md) · [MIT License](./LICENSE).*
