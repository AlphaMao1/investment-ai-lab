"""16:9 Presentation-Adapted Exhibit Renderer for Market Sizing (Style A).

Renders MarketSizingData (or serialized JSON) into an institutional 16:9 slide exhibit
matching technology-mapping's Style A palette:
  - Left panel: Yearly TAM stacked segments + SAM / SOM trajectory + CAGR callout
  - Right panel: Deterministic Sensitivity Matrix (Bear / Base / Bull) + Side-check parity card
Outputs both SVG and 300 DPI PNG for slide insertion and video production.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib import font_manager

STYLE_A = {
    "bg": "#FFFFFF",
    "mist": "#F8FAFC",
    "tint": "#EEF4FF",
    "ink": "#111827",
    "body": "#374151",
    "muted": "#6B7280",
    "line": "#D1D5DB",
    "line_soft": "#E5E7EB",
    "blue": "#0047AB",
    "blue_mid": "#3B82F6",
    "blue_light": "#93C5FD",
    "teal": "#0F766E",
    "amber": "#B45309",
    "risk": "#B42318",
    "dark_card": "#0F172A",
}

SEG_COLORS = ["#0047AB", "#0F766E", "#64748B", "#93C5FD", "#38BDF8"]


def _configure_cjk_font() -> str:
    preferred = [
        r"C:\Windows\Fonts\msyh.ttc",
        r"C:\Windows\Fonts\msyhbd.ttc",
        r"C:\Windows\Fonts\simhei.ttf",
    ]
    for fp in preferred:
        if Path(fp).exists():
            font_manager.fontManager.addfont(fp)
    plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "PingFang SC", "Noto Sans CJK SC", "SimHei", "DejaVu Sans"]
    plt.rcParams["axes.unicode_minus"] = False
    return "Microsoft YaHei"


def _compute_yearly_series(data: dict[str, Any]) -> tuple[list[int], list[float], list[float], list[float], list[dict[str, Any]]]:
    base_year = int(data.get("base_year", 2026))
    n_years = int(data.get("forecast_years", 5))
    years = [base_year + i for i in range(n_years)]

    # Support explicit yearly_series if provided, otherwise compute from base tam/sam/som + cagr / segments
    if data.get("yearly_series"):
        ys = data["yearly_series"]
        years = [int(x["year"]) for x in ys]
        tams = [float(x["tam"]) for x in ys]
        sams = [float(x["sam"]) for x in ys]
        soms = [float(x["som"]) for x in ys]
    else:
        cagr = float(data.get("cagr", 0.15))
        tam0 = float(data["tam"])
        sam0 = float(data["sam"])
        som0 = float(data["som"])
        tams = [round(tam0 * ((1 + cagr) ** i), 2) for i in range(n_years)]
        sams = [round(sam0 * ((1 + cagr) ** i), 2) for i in range(n_years)]
        soms = [round(som0 * ((1 + cagr) ** i), 2) for i in range(n_years)]

    segments_out: list[dict[str, Any]] = []
    raw_segs = data.get("market_segments") or []
    if raw_segs:
        for seg in raw_segs:
            if seg.get("yearly_values"):
                vals = [float(v) for v in seg["yearly_values"]][:len(years)]
            else:
                b = float(seg["base_value"])
                g = float(seg.get("growth_rate", data.get("cagr", 0.15)))
                vals = [round(b * ((1 + g) ** i), 2) for i in range(len(years))]
            segments_out.append({"name": seg["name"], "values": vals})
        # If explicit yearly_series not set, align TAM total to segment sum
        if not data.get("yearly_series"):
            tams = [round(sum(s["values"][i] for s in segments_out), 2) for i in range(len(years))]
    else:
        segments_out.append({"name": "总目标市场 (TAM)", "values": tams})

    return years, tams, sams, soms, segments_out


def render_exhibit(data: dict[str, Any], out_png: Path, out_svg: Path | None = None) -> None:
    _configure_cjk_font()
    years, tams, sams, soms, segments = _compute_yearly_series(data)
    unit = data.get("unit", "亿元")
    market_name = data.get("market_name", "市场规模测算")
    geography = data.get("geography", "")
    core_insight = data.get("core_insight", "")

    fig = plt.figure(figsize=(16, 9), dpi=300, facecolor=STYLE_A["bg"])

    # --- Top Header Banner ---
    fig.text(0.04, 0.945, f"MARKET SIZING EXHIBIT  ·  {geography}  ·  {years[0]}–{years[-1]}E",
             fontsize=10, fontweight="bold", color=STYLE_A["blue"])
    fig.text(0.96, 0.945, "FORMULA-FIRST EXCEL MODEL  |  ALPHAMAO_SKILLS",
             fontsize=9, color=STYLE_A["muted"], ha="right")
    fig.text(0.04, 0.895, f"{market_name}：{years[0]}–{years[-1]}E TAM / SAM / SOM 测算",
             fontsize=20, fontweight="bold", color=STYLE_A["ink"])
    if core_insight:
        short_insight = core_insight if len(core_insight) <= 95 else core_insight[:94] + "…"
        fig.text(0.04, 0.858, short_insight, fontsize=11.0, color=STYLE_A["body"])

    # Subtle top divider
    line_top = plt.Line2D([0.04, 0.96], [0.838, 0.838], color=STYLE_A["line"], linewidth=1.0, transform=fig.transFigure)
    fig.add_artist(line_top)

    # --- KPI Strip (3 cards across left-top) ---
    cagr_tam = ((tams[-1] / max(tams[0], 1e-6)) ** (1 / max(1, len(years) - 1)) - 1) * 100
    kpis = [
        (f"{years[-1]}E TAM（目标总市场）", f"{tams[-1]:,.1f} {unit}", f"{years[0]}–{years[-1]} CAGR +{cagr_tam:.1f}%", STYLE_A["blue"]),
        (f"{years[-1]}E SAM（可服务市场）", f"{sams[-1]:,.1f} {unit}", f"占 TAM {sams[-1]/max(tams[-1],1e-6)*100:.1f}%", STYLE_A["teal"]),
        (f"{years[-1]}E SOM（可获取市场）", f"{soms[-1]:,.1f} {unit}", f"占 SAM {soms[-1]/max(sams[-1],1e-6)*100:.1f}%", STYLE_A["amber"]),
    ]
    for idx, (label, val, sub, accent) in enumerate(kpis):
        x0 = 0.04 + idx * 0.195
        rect = mpatches.FancyBboxPatch(
            (x0, 0.720), 0.182, 0.095,
            boxstyle="round,pad=0.004,rounding_size=0.008",
            facecolor=STYLE_A["mist"], edgecolor=STYLE_A["line_soft"], linewidth=1.0,
            transform=fig.transFigure
        )
        fig.add_artist(rect)
        bar = mpatches.Rectangle((x0, 0.720), 0.0045, 0.095, facecolor=accent, edgecolor="none", transform=fig.transFigure)
        fig.add_artist(bar)
        fig.text(x0 + 0.012, 0.792, label, fontsize=9.2, color=STYLE_A["muted"], fontweight="bold")
        fig.text(x0 + 0.012, 0.752, val, fontsize=16, color=STYLE_A["ink"], fontweight="bold")
        fig.text(x0 + 0.012, 0.729, sub, fontsize=8.8, color=accent, fontweight="bold")

    # --- Left Main Chart: Stacked TAM Segments + SAM/SOM Overlay ---
    ax = fig.add_axes([0.055, 0.125, 0.56, 0.545])
    ax.set_facecolor(STYLE_A["bg"])
    x = list(range(len(years)))
    width = 0.50
    bottom = [0.0] * len(years)

    for s_idx, seg in enumerate(segments):
        color = SEG_COLORS[s_idx % len(SEG_COLORS)]
        vals = seg["values"]
        ax.bar(x, vals, width=width, bottom=bottom, label=seg["name"], color=color, edgecolor="#FFFFFF", linewidth=1.2, zorder=3)
        # Segment labels inside taller bars
        for xi, v in enumerate(vals):
            if v >= max(tams) * 0.12:
                ax.text(xi, bottom[xi] + v / 2, f"{v:,.0f}", ha="center", va="center",
                        fontsize=8.8, color="#FFFFFF", fontweight="bold", zorder=4)
        bottom = [b + v for b, v in zip(bottom, vals)]

    # Total TAM labels on top of stacked bars
    for xi, tot in enumerate(tams):
        ax.text(xi, tot + max(tams) * 0.025, f"{tot:,.1f}", ha="center", va="bottom",
                fontsize=10.5, color=STYLE_A["ink"], fontweight="bold", zorder=5)

    # SAM & SOM lines
    ax.plot(x, sams, marker="o", markersize=6.5, linewidth=2.2, color="#111827", linestyle="--", label="SAM 可服务市场", zorder=6)
    ax.plot(x, soms, marker="D", markersize=6.0, linewidth=2.2, color=STYLE_A["amber"], linestyle="-", label="SOM 可获取市场", zorder=7)
    for xi in [0, len(years) - 1]:
        ax.annotate(f"SOM {soms[xi]:,.1f}", (xi, soms[xi]), textcoords="offset points", xytext=(0, 8),
                    ha="center", fontsize=8.5, fontweight="bold", color=STYLE_A["amber"],
                    bbox=dict(boxstyle="round,pad=0.2", fc="#FFFBEB", ec=STYLE_A["amber"], lw=0.7), zorder=8)

    ax.set_xticks(x)
    ax.set_xticklabels([f"{y}E" for y in years], fontsize=10.5, fontweight="bold", color=STYLE_A["ink"])
    ax.set_ylabel(f"年度市场规模（{unit}）", fontsize=10, color=STYLE_A["body"], fontweight="bold")
    ax.set_ylim(0, max(tams) * 1.18)
    ax.yaxis.grid(True, linestyle=":", color=STYLE_A["line"], alpha=0.8, zorder=0)
    ax.set_axisbelow(True)
    for spine in ["top", "right"]:
        ax.spines[spine].set_visible(False)
    ax.spines["left"].set_color(STYLE_A["line"])
    ax.spines["bottom"].set_color(STYLE_A["line"])
    ax.tick_params(axis="y", labelsize=9.5, colors=STYLE_A["muted"])
    ax.legend(loc="upper left", frameon=True, facecolor="#FFFFFF", edgecolor=STYLE_A["line_soft"], fontsize=8.8, ncol=2)
    ax.set_title(f"逐年 TAM 构成拆解与 SAM / SOM 演进（单年口径，非累计）", fontsize=11.5, fontweight="bold", color=STYLE_A["ink"], loc="left", pad=12)

    # --- Right Panel Top: Deterministic Sensitivity Matrix (Bear / Base / Bull) ---
    sens = data.get("sensitivity_matrix")
    if not sens:
        # Auto-derive a deterministic 3x3 sensitivity matrix around terminal SOM
        base_som = soms[-1]
        sens = {
            "title": f"{years[-1]}E SOM 确定性情景敏感性（{unit}）",
            "row_label": "渗透/采用情景",
            "col_label": "可获取份额",
            "rows": ["保守 (0.8×)", "基准 (1.0×)", "乐观 (1.2×)"],
            "cols": ["保守 (0.75×)", "基准 (1.0×)", "乐观 (1.25×)"],
            "values": [
                [round(base_som * r * c, 1) for c in (0.75, 1.0, 1.25)]
                for r in (0.8, 1.0, 1.2)
            ],
        }

    card_r1 = mpatches.FancyBboxPatch(
        (0.645, 0.455), 0.315, 0.360,
        boxstyle="round,pad=0.004,rounding_size=0.008",
        facecolor=STYLE_A["mist"], edgecolor=STYLE_A["line_soft"], linewidth=1.0,
        transform=fig.transFigure
    )
    fig.add_artist(card_r1)
    fig.text(0.660, 0.785, sens["title"], fontsize=11, fontweight="bold", color=STYLE_A["ink"])
    fig.text(0.660, 0.758, "禁用伪精确 Monte Carlo · 改用可复核确定性双驱动矩阵", fontsize=8.5, color=STYLE_A["muted"])

    # Draw 4x4 table grid inside right-top panel
    cols = sens["cols"]
    rows = sens["rows"]
    vals_m = sens["values"]
    tx0, ty0, tw, th = 0.660, 0.485, 0.285, 0.245
    cw = tw / (len(cols) + 1)
    rh = th / (len(rows) + 1)
    # Header row
    fig.text(tx0 + cw * 0.5, ty0 + th - rh * 0.5, f"{sens.get('row_label','行')}\\{sens.get('col_label','列')}",
             ha="center", va="center", fontsize=8.0, fontweight="bold", color=STYLE_A["muted"])
    for ci, cname in enumerate(cols):
        fig.text(tx0 + cw * (ci + 1.5), ty0 + th - rh * 0.5, cname,
                 ha="center", va="center", fontsize=8.5, fontweight="bold", color=STYLE_A["ink"])
    # Data rows
    for ri, rname in enumerate(rows):
        ry = ty0 + th - rh * (ri + 2)
        fig.text(tx0 + cw * 0.5, ry + rh * 0.5, rname, ha="center", va="center", fontsize=8.5, fontweight="bold", color=STYLE_A["body"])
        for ci, cell_v in enumerate(vals_m[ri]):
            is_base = (ri == 1 and ci == 1)
            bg_c = STYLE_A["tint"] if is_base else "#FFFFFF"
            ec_c = STYLE_A["blue"] if is_base else STYLE_A["line_soft"]
            cell_box = mpatches.Rectangle(
                (tx0 + cw * (ci + 1) + 0.002, ry + 0.004), cw - 0.004, rh - 0.008,
                facecolor=bg_c, edgecolor=ec_c, linewidth=1.4 if is_base else 0.8,
                transform=fig.transFigure
            )
            fig.add_artist(cell_box)
            fig.text(tx0 + cw * (ci + 1.5), ry + rh * 0.5, f"{cell_v:,.1f}",
                     ha="center", va="center", fontsize=10.5 if is_base else 9.5,
                     fontweight="bold" if is_base else "normal",
                     color=STYLE_A["blue"] if is_base else STYLE_A["ink"])

    # --- Right Panel Bottom: Side-Check & Anti-Hallucination Guardrails ---
    card_r2 = mpatches.FancyBboxPatch(
        (0.645, 0.125), 0.315, 0.305,
        boxstyle="round,pad=0.004,rounding_size=0.008",
        facecolor=STYLE_A["dark_card"], edgecolor="none",
        transform=fig.transFigure
    )
    fig.add_artist(card_r2)
    fig.text(0.662, 0.398, "CROSS-CHECK & AUDIT GUARDRAILS", fontsize=9.2, fontweight="bold", color="#38BDF8")
    side_checks = data.get("side_checks") or []
    y_cursor = 0.360
    if side_checks:
        sc = side_checks[0]
        fig.text(0.662, y_cursor, f"交叉验证：{sc.get('method', '')}", fontsize=10, fontweight="bold", color="#F8FAFC")
        y_cursor -= 0.032
        res_txt = sc.get("result", "")
        fig.text(0.662, y_cursor, res_txt if len(res_txt) <= 44 else res_txt[:43] + "…", fontsize=9.0, color="#93C5FD")
        y_cursor -= 0.036
        interp = sc.get("interpretation", "")
        # Simple 2-line wrap
        l1, l2 = interp[:34], interp[34:68] + ("…" if len(interp) > 68 else "")
        fig.text(0.662, y_cursor, l1, fontsize=8.8, color="#CBD5E1")
        if l2:
            y_cursor -= 0.026
            fig.text(0.662, y_cursor, l2, fontsize=8.8, color="#CBD5E1")
        y_cursor -= 0.042

    guardrails = [
        "1. 全公式 Excel 驱动：零硬编码，改假设全表实时联动",
        "2. 禁止裸比例：每项渗透率与份额均绑定 Source Card 与推导逻辑",
        "3. 口径校验门禁：强制检验 TAM ≥ SAM ≥ SOM 与细分项对账",
    ]
    for g in guardrails:
        fig.text(0.662, y_cursor, g, fontsize=8.6, color="#E2E8F0")
        y_cursor -= 0.032

    # --- Footer ---
    line_bot = plt.Line2D([0.04, 0.96], [0.068, 0.068], color=STYLE_A["line_soft"], linewidth=1.0, transform=fig.transFigure)
    fig.add_artist(line_bot)
    src_ids = ", ".join(s.get("source_id", "") for s in (data.get("source_cards") or [])[:5])
    fig.text(0.04, 0.036, f"来源登记：{src_ids or '见 Source_Cards Sheet'}  |  所有测算均以配套 .xlsx 公式模型为唯一真相源",
             fontsize=8.5, color=STYLE_A["muted"])
    fig.text(0.96, 0.036, "AlphaMao1 / investment-ai-lab · market-sizing",
             fontsize=8.5, color=STYLE_A["muted"], ha="right")

    out_png.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_png, dpi=300)
    if out_svg:
        out_svg.parent.mkdir(parents=True, exist_ok=True)
        fig.savefig(out_svg)
    plt.close(fig)
    print(f"Exhibit rendered: {out_png}")
    if out_svg:
        print(f"Exhibit SVG rendered: {out_svg}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Render 16:9 Style A Market Sizing Exhibit PNG/SVG.")
    parser.add_argument("input_json", type=Path, help="Serialized MarketSizingData JSON file")
    parser.add_argument("--png", type=Path, required=True, help="Output 300 DPI PNG path")
    parser.add_argument("--svg", type=Path, default=None, help="Optional output SVG path")
    args = parser.parse_args()
    data = json.loads(args.input_json.read_text(encoding="utf-8"))
    render_exhibit(data, args.png, args.svg)


if __name__ == "__main__":
    main()
