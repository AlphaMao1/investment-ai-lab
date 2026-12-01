"""Auditable non-financial reverse valuation. Python standard library only.

The financial projector follows the author's aggregate operating drivers.
External projectors must be reviewed local Python, and are rerun for each trial.
No network, workbook mutation, investment decision, or implicit installation.
"""
from __future__ import annotations

import argparse
import copy
import csv
import hashlib
import importlib.util
import json
import math
import sys
from datetime import date
from pathlib import Path
from typing import Callable

VERSION = "0.1.0"
CLAIMS = ("debt", "preferred", "nci", "other_claims")
ASSETS = ("excess_cash", "nonoperating_assets")
OPERATING_FIELDS = ("revenue", "ebit", "cash_tax", "capex", "depreciation",
                    "working_capital_change", "other_investment")
PARAMETER_LABELS = {
    "model.growth": {"name": "收入年增长率", "unit": "%"},
    "model.margin": {"name": "经营利润率", "unit": "%"},
    "model.fixed_investment_rate": {"name": "增量固定资本投入率", "unit": "%"},
    "model.working_investment_rate": {"name": "增量营运资金投入率", "unit": "%"},
    "assumptions.wacc": {"name": "资本成本", "unit": "%"},
    "assumptions.tax_rate": {"name": "经营现金税率", "unit": "%"},
    "assumptions.terminal.growth": {"name": "长期增长率", "unit": "%"},
    "assumptions.terminal.roiic": {"name": "稳态新增投资回报", "unit": "%"},
}


class ModelError(ValueError):
    pass


def number(value, label):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
        raise ModelError(f"{label} 必须为有限数值")
    return float(value)


def required(obj, key, label=""):
    if not isinstance(obj, dict) or key not in obj:
        raise ModelError(f"缺少字段：{label + '.' if label else ''}{key}")
    return obj[key]


def numeric(obj, key, label=""):
    return number(required(obj, key, label), f"{label}.{key}")


def nonempty(value, label):
    if not isinstance(value, str) or not value.strip():
        raise ModelError(f"{label} 必须为非空文本")
    return value


def day(value, label):
    try:
        return date.fromisoformat(value)
    except (TypeError, ValueError):
        raise ModelError(f"{label} 必须为 YYYY-MM-DD 日期") from None


def get_path(obj, path):
    for part in path.split("."):
        if isinstance(obj, list) and part.isdigit() and int(part) < len(obj):
            obj = obj[int(part)]
        else:
            obj = required(obj, part, path)
    return obj


def set_path(obj, path, value):
    parts = path.split(".")
    target = obj
    for part in parts[:-1]:
        target = required(target, part, path)
    if parts[-1] not in target:
        raise ModelError(f"参数不存在：{path}")
    target[parts[-1]] = value


def numeric_leaves(obj, prefix=""):
    if isinstance(obj, dict):
        for key, value in obj.items():
            yield from numeric_leaves(value, f"{prefix}.{key}" if prefix else key)
    elif isinstance(obj, list):
        for i, value in enumerate(obj):
            yield from numeric_leaves(value, f"{prefix}.{i}")
    elif isinstance(obj, (int, float)) and not isinstance(obj, bool):
        yield prefix


def bridge(case):
    m = required(case, "market")
    equity = numeric(m, "price", "market") * numeric(m, "shares", "market")
    claims = sum(numeric(m, k, "market") for k in CLAIMS)
    assets = sum(numeric(m, k, "market") for k in ASSETS)
    return {"market_equity": equity, "claims": claims, "assets": assets,
            "target_operating_value": equity + claims - assets}


def validate(case):
    if required(case, "version") != 1:
        raise ModelError("不支持此输入版本")
    info = required(case, "case")
    for key in ("name", "currency", "unit"):
        nonempty(required(info, key), f"case.{key}")
    as_of = day(required(info, "as_of"), "case.as_of")
    cutoff = day(required(info, "information_cutoff"), "case.information_cutoff")
    kind = required(info, "data_kind")
    if kind not in ("synthetic", "historical_reference", "public_company"):
        raise ModelError("data_kind 仅支持 synthetic/historical_reference/public_company")
    if required(info, "model_family") != "nonfinancial_fcff":
        raise ModelError("第一版仅计算一般非金融企业自由现金流；请先适配估值方法")
    if kind == "public_company" and cutoff > as_of:
        raise ModelError("真实时点案例的信息截止日不能晚于估值日")
    m = required(case, "market")
    for key in ("price", "shares") + CLAIMS + ASSETS:
        val = numeric(m, key, "market")
        if val < 0 or (key in ("price", "shares") and val == 0):
            raise ModelError(f"market.{key} 必须为非负数，价格与股份必须为正")
    a = required(case, "assumptions")
    if numeric(a, "wacc", "assumptions") <= 0:
        raise ModelError("资本成本必须为正")
    if not 0 <= numeric(a, "tax_rate", "assumptions") < 1:
        raise ModelError("现金税率必须在 [0,1) 内")
    horizon = required(a, "horizon")
    if type(horizon) is not int or not 1 <= horizon <= 100:
        raise ModelError("预测期必须为 1–100 的整数年")
    term = required(a, "terminal")
    method = required(term, "method")
    if method not in ("author_inflation", "value_driver"):
        raise ModelError("终值方法必须明确为 author_inflation 或 value_driver")
    g = numeric(term, "growth", "assumptions.terminal")
    if not 0 <= g < a["wacc"]:
        raise ModelError("第一版持续经营终值要求 0 <= 长期增长 < 资本成本；衰退/清算需另建模型")
    nonempty(required(term, "rationale"), "终值经济依据")
    if method == "value_driver":
        r = numeric(term, "roiic", "assumptions.terminal")
        if r <= g or r <= 0:
            raise ModelError("本终值实现要求新增资本回报为正且高于长期增长，以保留正稳态现金流")
    elif "roiic" in term:
        raise ModelError("作者原版终值不使用 roiic，请移除以免误认为已计入终端再投资")
    if set(term)-{"method", "growth", "roiic", "rationale"}:
        raise ModelError("存在未支持的终值字段；不能静默忽略消退等额外假设")
    model = required(case, "model")
    if required(model, "kind") == "financial":
        if set(model)-{"kind", "base_revenue", "growth", "margin", "fixed_investment_rate", "working_investment_rate"}:
            raise ModelError("聚合模型存在未支持的经营字段，请用适配程序明确计算")
        if numeric(model, "base_revenue", "model") <= 0:
            raise ModelError("基期收入必须为正")
        if not 0 <= numeric(model, "growth", "model") <= 5:
            raise ModelError("聚合比例模型仅支持 0–500% 增长；收缩和其他路径请用经营适配程序")
        if not 0 < numeric(model, "margin", "model") < 1:
            raise ModelError("聚合模型仅支持正经营利润率；亏损及达盈路径请用经营适配程序")
        for key in ("fixed_investment_rate", "working_investment_rate"):
            numeric(model, key, "model")
        if model["fixed_investment_rate"] < 0:
            raise ModelError("固定资本持续净回收需经营适配程序，不能按聚合增长比例自动回收")
    elif model["kind"] == "external":
        if not isinstance(required(model, "parameters"), dict):
            raise ModelError("经营适配参数必须为对象")
    else:
        raise ModelError("model.kind 必须为 financial 或 external")
    for key in ("market", "assumptions", "model"):
        for path in numeric_leaves(case[key], key):
            number(get_path(case, path), path)
    assessment = required(case, "assessment")
    for key in ("business_logic", "model_depth", "reality_basis"):
        nonempty(required(assessment, key), f"assessment.{key}")
    if required(assessment, "reality_status") not in ("not_assessed", "partial", "supported"):
        raise ModelError("必须明确现实核验程度")
    if not isinstance(required(assessment, "limitations"), list) or not all(
            isinstance(x, str) for x in assessment["limitations"]):
        raise ModelError("limitations 必须为文本列表")
    sources = required(case, "sources")
    evidence = required(case, "evidence")
    if not isinstance(sources, list) or not isinstance(evidence, list):
        raise ModelError("sources/evidence 必须为列表")
    source_map = {}
    for source in sources:
        sid = nonempty(required(source, "id"), "来源编号")
        if sid in source_map:
            raise ModelError(f"重复来源编号：{sid}")
        nonempty(required(source, "title"), "来源标题")
        nonempty(required(source, "location"), "来源网址或本地文件")
        pub = day(required(source, "published_at"), "来源公开日")
        if pub > cutoff:
            raise ModelError(f"来源 {sid} 晚于信息截止日")
        source_map[sid] = source
    covered = set()
    for item in evidence:
        path = nonempty(required(item, "path"), "证据字段")
        get_path(case, path)
        if path in covered:
            raise ModelError(f"重复证据字段：{path}")
        covered.add(path)
        nonempty(required(item, "note"), f"{path} 的来源位置/推导依据")
        if required(item, "kind") not in ("fact", "assumption"):
            raise ModelError("证据分类为 fact 或 assumption")
        if item["kind"] == "fact" and item.get("source_id") not in source_map:
            raise ModelError(f"事实 {path} 缺少有效来源")
        if item.get("source_id") and item["source_id"] not in source_map:
            raise ModelError(f"{path} 使用了未知来源")
    if kind != "synthetic":
        needed = set()
        for key in ("market", "assumptions", "model"):
            needed.update(numeric_leaves(case[key], key))
        missing = sorted(needed - covered)
        if missing:
            raise ModelError("缺少输入依据：" + ", ".join(missing))
        facts = {x["path"] for x in evidence if x["kind"] == "fact"}
        if not {"market.price", "market.shares"}.issubset(facts):
            raise ModelError("非合成案例的价格和股份必须引用事实来源")
    constraints = case.get("constraints", [])
    if not isinstance(constraints, list):
        raise ModelError("constraints 必须为列表")
    for c in constraints:
        nonempty(required(c, "label"), "约束名称")
        nonempty(required(c, "metric"), "约束指标")
        nonempty(required(c, "basis"), "约束依据")
        if required(c, "severity") not in ("hard", "soft"):
            raise ModelError("约束必须区分 hard/soft")
        year = required(c, "year")
        if year not in ("all", "last") and (type(year) is not int or not 1 <= year <= 100):
            raise ModelError("约束年份必须为 all/last 或正整数")
        if "min" not in c and "max" not in c:
            raise ModelError("约束至少需要一个边界")
        for key in ("min", "max"):
            if key in c:
                number(c[key], f"约束 {key}")
        if "min" in c and "max" in c and c["min"] > c["max"]:
            raise ModelError("约束上下界倒置")
    bridge(case)


def financial_rows(case, years):
    m, a = case["model"], case["assumptions"]
    revenue = m["base_revenue"]
    rows = []
    for t in range(1, years + 1):
        old = revenue
        revenue *= 1 + m["growth"]
        ebit = revenue * m["margin"]
        rows.append({"year": t, "revenue": revenue, "ebit": ebit,
                     "cash_tax": ebit * a["tax_rate"],
                     "net_fixed_investment": (revenue-old)*m["fixed_investment_rate"],
                     "working_capital_change": (revenue-old)*m["working_investment_rate"],
                     "other_investment": 0, "kpis": {}})
    return rows


def evaluate(case, projector=None):
    validate(case)
    a = case["assumptions"]
    n = a["horizon"]
    if case["model"]["kind"] == "financial":
        rows = financial_rows(case, n)
    else:
        if projector is None:
            raise ModelError("此案例需要经检查的公司经营适配程序")
        rows = projector(copy.deepcopy(case), n)
        if not isinstance(rows, list) or len(rows) != n:
            raise ModelError("经营适配程序必须返回恰好覆盖预测期的年度列表")
        rows = copy.deepcopy(rows)
        for t, row in enumerate(rows, 1):
            if row.get("year") != t:
                raise ModelError("经营适配年份必须从 1 连续递增")
            for key in OPERATING_FIELDS:
                numeric(row, key, f"第 {t} 年")
            if any(row[k] < 0 for k in ("revenue", "cash_tax", "capex", "depreciation")):
                raise ModelError("本接口的收入/税/资本开支/折旧须非负；返税或处置用有解释的其他净投资处理")
            row["net_fixed_investment"] = row["capex"] - row["depreciation"]
    pv_explicit = cumulative_investment = 0.0
    for row in rows:
        t = row["year"]
        kpis = row.setdefault("kpis", {})
        if not isinstance(kpis, dict):
            raise ModelError("kpis 必须为指标名称到数值的对象")
        for key, val in kpis.items():
            number(val, f"第 {t} 年经营指标 {key}")
        row["nopat"] = row["ebit"] - row["cash_tax"]
        row["reinvestment"] = row["net_fixed_investment"] + row["working_capital_change"] + row["other_investment"]
        row["fcff"] = row["nopat"] - row["reinvestment"]
        cumulative_investment += row["reinvestment"]
        row["cumulative_reinvestment"] = cumulative_investment
        row["pv_fcff"] = row["fcff"] / (1+a["wacc"])**t
        pv_explicit += row["pv_fcff"]
        for key in ("nopat", "reinvestment", "fcff", "pv_fcff", "cumulative_reinvestment"):
            number(row[key], f"第 {t} 年 {key}")
    terminal = a["terminal"]
    next_nopat = rows[-1]["nopat"]*(1+terminal["growth"])
    if next_nopat <= 0:
        raise ModelError("末期税后经营利润未转正；不能直接接正增长持续经营终值，应延长路径或换模型")
    terminal_investment = (0.0 if terminal["method"] == "author_inflation"
                           else next_nopat*terminal["growth"]/terminal["roiic"])
    terminal_cash = next_nopat-terminal_investment
    tv = terminal_cash/(a["wacc"]-terminal["growth"])
    pv_terminal = tv/(1+a["wacc"])**n
    operating = pv_explicit+pv_terminal
    b = bridge(case)
    equity = operating-b["claims"]+b["assets"]
    failures = []
    for constraint in case.get("constraints", []):
        year = constraint["year"]
        if type(year) is int and year > n:
            raise ModelError(f"约束 {constraint['label']} 的年份超出预测期，不能静默跳过")
        selected = rows if year == "all" else [rows[-1] if year == "last" else rows[year-1]]
        for row in selected:
            metric = constraint["metric"]
            value = get_path(row, metric)
            number(value, f"约束指标 {metric}")
            if ("min" in constraint and value < constraint["min"]) or ("max" in constraint and value > constraint["max"]):
                failures.append({"label": constraint["label"], "year": row["year"],
                                 "metric": metric, "value": value, "severity": constraint["severity"],
                                 "basis": constraint["basis"]})
    result = {"horizon": n, "operating_value": operating, "equity_value": equity,
              "model_price": equity/case["market"]["shares"],
              "gap": operating-b["target_operating_value"],
              "pv_explicit": pv_explicit, "pv_terminal": pv_terminal,
              "terminal_share": pv_terminal/operating if abs(operating) > 1e-12 else None,
              "next_nopat": next_nopat, "terminal_reinvestment": terminal_investment,
              "terminal_cash": terminal_cash, "last_revenue": rows[-1]["revenue"],
              "cumulative_reinvestment": cumulative_investment,
              "hard_constraints_checked": sum(c["severity"] == "hard" for c in case.get("constraints", [])),
              "constraint_failures": failures,
              "feasible": not any(f["severity"] == "hard" for f in failures), "rows": rows}
    for key in ("operating_value", "equity_value", "gap", "model_price", "pv_terminal"):
        number(result[key], key)
    return result


def allowed_parameter(case, path, solving=True):
    fixed = {"model.growth", "model.margin", "model.fixed_investment_rate", "model.working_investment_rate"}
    external = path.startswith("model.parameters.") and case["model"]["kind"] == "external"
    if not solving:
        fixed |= {"assumptions.wacc", "assumptions.tax_rate", "assumptions.terminal.growth", "assumptions.terminal.roiic"}
    if path not in fixed and not external:
        raise ModelError(f"不支持此{'反解' if solving else '敏感性'}参数：{path}；市场价格和索取权不能作为拟合旋钮")
    number(get_path(case, path), path)
    if external:
        label = required(case.get("labels", {}), path, "labels")
        nonempty(required(label, "name"), "经营参数中文名称")
        nonempty(required(label, "unit"), "经营参数单位")


def compact(result):
    return {k: v for k, v in result.items() if k != "rows"}


def scan_roots(fn: Callable[[float], float], low, high, steps=120, tolerance=1e-6):
    """Finite-grid + bracket refinement + local absolute-residual minima.

    Detects sampled flat solutions and some tangencies; never claims all roots.
    A sign jump is NOT accepted unless the re-evaluated residual is small.
    """
    low, high = number(low, "求解下界"), number(high, "求解上界")
    if low >= high or type(steps) is not int or not 4 <= steps <= 2000:
        raise ModelError("求解范围须递增，steps 必须为 4–2000 整数")
    cache = {}
    invalid = []

    def f(x):
        if x not in cache:
            try:
                cache[x] = number(fn(x), "价值残差")
            except (ModelError, OverflowError, ZeroDivisionError) as exc:
                cache[x] = None
                if len(invalid) < 8:
                    invalid.append({"parameter": x, "reason": str(exc)})
        return cache[x]

    xs = [low+(high-low)*i/steps for i in range(steps+1)]
    ys = [f(x) for x in xs]
    found = []
    flat_intervals = []

    def add(x):
        y = f(x)
        if y is not None and abs(y) <= tolerance:
            if not any(abs(x-r["value"]) <= max(1e-10, (high-low)*1e-7) for r in found):
                found.append({"value": x, "residual": y, "at_boundary": min(abs(x-low), abs(x-high)) <= (high-low)*1e-7})

    if all(y is not None and abs(y) <= tolerance for y in ys):
        return {"status": "sampled_continuum", "roots": [], "range": [low, high],
                "flat_intervals": [[low, high]], "invalid_samples": invalid,
                "coverage": "整个采样区间均近似匹配，参数在此分辨率下不能被价格识别"}
    for x, y in zip(xs, ys):
        if y is not None and abs(y) <= tolerance:
            add(x)
    for i in range(steps):
        a, b, fa, fb = xs[i], xs[i+1], ys[i], ys[i+1]
        if fa is None or fb is None:
            continue
        if abs(fa) <= tolerance and abs(fb) <= tolerance:
            flat_intervals.append([a, b])
        if fa*fb >= 0:
            continue
        for _ in range(80):
            mid = (a+b)/2
            fm = f(mid)
            if fm is None:
                break
            if abs(fm) <= tolerance:
                add(mid)
                break
            if fa*fm <= 0:
                b, fb = mid, fm
            else:
                a, fa = mid, fm
        else:
            add((a+b)/2)
    # Tangent roots do not change sign. Refine sampled local minima of |f|.
    ratio = (math.sqrt(5)-1)/2
    for i in range(1, steps):
        if any(v is None for v in ys[i-1:i+2]):
            continue
        if not abs(ys[i]) < min(abs(ys[i-1]), abs(ys[i+1])):
            continue
        a, b = xs[i-1], xs[i+1]
        for _ in range(60):
            c, d = b-ratio*(b-a), a+ratio*(b-a)
            fc, fd = f(c), f(d)
            if fc is None or fd is None:
                break
            if abs(fc) < abs(fd):
                b = d
            else:
                a = c
        add((a+b)/2)
    found.sort(key=lambda item: item["value"])
    return {"status": "roots_found" if found else "no_root_found_in_scan",
            "roots": found, "range": [low, high], "flat_intervals": flat_intervals,
            "invalid_samples": invalid, "valid_grid_points": sum(y is not None for y in ys),
            "grid_points": len(xs), "tolerance": tolerance,
            "coverage": "有限扫描及局部细化；不能证明全局无解、唯一性或已找到全部根"}


def solve(case, spec, projector=None):
    path = required(spec, "path")
    allowed_parameter(case, path)
    tolerance = max(1.0, abs(bridge(case)["target_operating_value"]))*1e-8

    def trial(x):
        changed = copy.deepcopy(case)
        set_path(changed, path, x)
        return evaluate(changed, projector)

    result = scan_roots(lambda x: trial(x)["gap"], required(spec, "lower"), required(spec, "upper"),
                        spec.get("steps", 120), tolerance)
    result["parameter"] = path
    for root in result["roots"]:
        root["valuation"] = compact(trial(root["value"]))
    result["feasible_roots"] = sum(r["valuation"]["feasible"] for r in result["roots"])
    return result


def analyze(case, projector=None):
    baseline = evaluate(case, projector)
    output = {"engine_version": VERSION, "bridge": bridge(case), "baseline": baseline}
    analysis = case.get("analysis", {})
    if "solve" in analysis:
        output["solution"] = solve(case, analysis["solve"], projector)
        output["solved_paths"] = []
        for root in output["solution"]["roots"]:
            changed = copy.deepcopy(case)
            set_path(changed, analysis["solve"]["path"], root["value"])
            output["solved_paths"].append({"parameter_value": root["value"], "valuation": evaluate(changed, projector)})
    if "horizon_range" in analysis:
        bounds = analysis["horizon_range"]
        if not isinstance(bounds, list) or len(bounds) != 2 or any(type(x) is not int for x in bounds) or not 1 <= bounds[0] <= bounds[1] <= 100:
            raise ModelError("horizon_range 必须为递增的 1–100 整数区间")
        horizon_rows = []
        tolerance = max(1, abs(output["bridge"]["target_operating_value"]))*1e-8
        for n in range(bounds[0], bounds[1]+1):
            changed = copy.deepcopy(case)
            changed["assumptions"]["horizon"] = n
            try:
                result = compact(evaluate(changed, projector))
                result["exact_match"] = abs(result["gap"]) <= tolerance
            except (ModelError, OverflowError, ZeroDivisionError) as exc:
                result = {"horizon": n, "error": str(exc)}
            horizon_rows.append(result)
        brackets = []
        for left, right in zip(horizon_rows, horizon_rows[1:]):
            if "gap" in left and "gap" in right and left["gap"]*right["gap"] < 0:
                brackets.append([left["horizon"], right["horizon"]])
        output["horizons"] = {"rows": horizon_rows, "brackets": brackets,
                              "exact_integer_years": [r["horizon"] for r in horizon_rows if r.get("exact_match")],
                              "meaning": "条件化预测期；未单独建模竞争回报消退，不自动称为竞争优势持续期"}
    if "contour" in analysis:
        contour = analysis["contour"]
        x = required(contour, "x")
        path = required(x, "path")
        y = required(contour, "y")
        if path == required(y, "path"):
            raise ModelError("等值组合的两个参数必须不同")
        allowed_parameter(case, path)
        values = required(x, "values")
        if not isinstance(values, list) or not 1 <= len(values) <= 50:
            raise ModelError("等值组合的固定横轴点必须为 1–50 个值")
        slices = []
        for val in values:
            changed = copy.deepcopy(case)
            set_path(changed, path, number(val, "等值横轴"))
            slices.append({"x": val, "solution": solve(changed, y, projector)})
        output["contour"] = {"x_parameter": path, "y_parameter": y["path"], "slices": slices,
                             "meaning": "其余条件固定的等值切片；不在断点之间自动连接成可执行路径"}
    sensitivities = []
    for spec in analysis.get("sensitivities", []):
        path = required(spec, "path")
        allowed_parameter(case, path, solving=False)
        values = required(spec, "values")
        if not isinstance(values, list) or not 1 <= len(values) <= 50:
            raise ModelError("敏感性值必须为 1–50 个值")
        for val in values:
            changed = copy.deepcopy(case)
            set_path(changed, path, number(val, "敏感性"))
            row = {"parameter": path, "value": val}
            try:
                row["valuation"] = compact(evaluate(changed, projector))
                if "solve" in analysis:
                    row["solution"] = solve(changed, analysis["solve"], projector)
            except (ModelError, OverflowError, ZeroDivisionError) as exc:
                row["error"] = str(exc)
            sensitivities.append(row)
    output["sensitivities"] = sensitivities
    notes = list(case["assessment"]["limitations"])
    if case["case"]["data_kind"] != "public_company":
        notes.append("这是合成测试或作者历史方法参照，不能作为当前上市公司研究结论。")
    if case["assessment"]["reality_status"] != "supported":
        notes.append("经营现实尚未充分核验；数值只能作为明确条件下的分析。")
    if case["assumptions"]["terminal"]["method"] == "author_inflation":
        notes.append("采用作者带通胀的简化延续价值，未显式扣除终端新增投资。")
    if not baseline["feasible"]:
        notes.append("输入基准路径违反已编码硬约束；数学估值不代表可行经营路径。")
    if any(f["severity"] == "soft" for f in baseline["constraint_failures"]):
        notes.append("输入基准路径超出已列研究情景边界，需要解释边界能否突破。")
    sol = output.get("solution")
    if sol and (sol["status"] != "roots_found" or sol["feasible_roots"] == 0):
        notes.append("本次搜索未识别出满足已编码硬约束的孤立根；见求解诊断。")
    if sol and sol["flat_intervals"]:
        notes.append("采样发现近似平坦的解区间，不能把单个参数值视为已识别。")
    output["status"] = "DEGRADE" if notes else "PROCEED"
    output["notes"] = notes
    return output


def fmt(value):
    return "不适用" if value is None else f"{value:,.6g}"


def clean(value):
    return str(value).replace("|", " / ").replace("\n", " ").replace("\r", " ")


def parameter_name(case, path):
    return case.get("labels", {}).get(path, PARAMETER_LABELS.get(path, {})).get("name", path)


def parameter_value(case, path, value):
    unit = case.get("labels", {}).get(path, PARAMETER_LABELS.get(path, {})).get("unit", "")
    return f"{value:.4%}" if unit == "%" else f"{fmt(value)} {clean(unit)}".strip()


def constraint_status(valuation):
    if not valuation["hard_constraints_checked"]:
        return "未设置硬约束"
    return "已列硬约束满足" if valuation["feasible"] else "已列硬约束不满足"


def render_report(case, out):
    info, a, b, v = case["case"], case["assumptions"], out["bridge"], out["baseline"]
    data_label = {"synthetic": "合成测试，非真实公司", "historical_reference": "作者历史方法参照，非当前公司实测", "public_company": "公开公司条件化研究"}[info["data_kind"]]
    lines = [f"# {clean(info['name'])}：反向现金流估值", "", data_label, "",
             f"估值日：{info['as_of']}；信息截止日：{info['information_cutoff']}；币种：{clean(info['currency'])}；金额单位：{clean(info['unit'])}。", "",
             "## 经营逻辑与模型范围", "", case["assessment"]["business_logic"], "",
             case["assessment"]["model_depth"], "", "现实核验依据："+case["assessment"]["reality_basis"], "",
             "## 价格起点与固定条件", "", "| 项目 | 数值 |", "|---|---:|",
             f"| 普通股市值 | {fmt(b['market_equity'])} |", f"| 加：债务及其他索取权 | {fmt(b['claims'])} |",
             f"| 减：超额现金及非经营资产 | {fmt(b['assets'])} |", f"| 目标经营价值 | {fmt(b['target_operating_value'])} |",
             f"| 基准预测年数 | {a['horizon']} |", f"| 资本成本 | {a['wacc']:.2%} |",
             f"| 聚合税率/适配参考税率 | {a['tax_rate']:.2%} |",
             f"| 长期增长 | {a['terminal']['growth']:.2%} |", "",
             "终值方法："+("作者带通胀延续价值。" if a['terminal']['method']=='author_inflation' else "增长与再投资回报联动的终值。"),
             a["terminal"]["rationale"], "", "其余输入见 input.json；反解仅改变指定参数，经营路径每次重新计算。", "",
             "## 反解结果", ""]
    if "solution" in out:
        s = out["solution"]
        lines += [f"反解参数：{clean(parameter_name(case,s['parameter']))}；搜索范围 {parameter_value(case,s['parameter'],s['range'][0])} 至 {parameter_value(case,s['parameter'],s['range'][1])}。", "", s["coverage"], ""]
        if not s["roots"]:
            lines += ["本次没有识别出孤立根；可能是区间内未发现根，或近似连续解，不能据此作唯一经营预期判断。", ""]
        for i, root in enumerate(s["roots"], 1):
            rv = root["valuation"]
            lines += [f"解 {i}：{parameter_value(case,s['parameter'],root['value'])}；价值差 {fmt(rv['gap'])}；{constraint_status(rv)}；{'贴近搜索边界' if root['at_boundary'] else '区间内部'}。",
                      f"对应终年收入 {fmt(rv['last_revenue'])}，累计净投资 {fmt(rv['cumulative_reinvestment'])}，延续价值现值占比 {fmt(rv['terminal_share']*100 if rv['terminal_share'] is not None else None)}%。", ""]
            for fail in rv["constraint_failures"]:
                lines += [f"- 第 {fail['year']} 年：{clean(fail['label'])}，实际 {fmt(fail['value'])}。"]
        if s["invalid_samples"]:
            lines += ["", "部分试算无效："+"；".join(clean(x["reason"]) for x in s["invalid_samples"]), ""]
    else:
        lines += ["未指定连续反解参数。", ""]
    if "horizons" in out:
        h = out["horizons"]
        lines += [f"整数年精确匹配：{h['exact_integer_years'] or '无'}；相邻年夹住价格的区间：{h['brackets'] or '未发现'}。", h["meaning"], ""]
    if "contour" in out:
        c = out["contour"]
        lines += ["## 等值组合", "", f"横轴：{clean(parameter_name(case,c['x_parameter']))}；纵轴：{clean(parameter_name(case,c['y_parameter']))}。", "",
                  "| 横轴条件 | 纵轴解 | 已编码硬约束 |", "|---:|---:|---|"]
        for sl in c["slices"]:
            roots = sl["solution"]["roots"]
            if not roots:
                lines.append(f"| {parameter_value(case,c['x_parameter'],sl['x'])} | 未识别孤立根 | 未确定 |")
            for root in roots:
                lines.append(f"| {parameter_value(case,c['x_parameter'],sl['x'])} | {parameter_value(case,c['y_parameter'],root['value'])} | {constraint_status(root['valuation'])} |")
        lines += ["", c["meaning"], ""]
    lines += ["## 输入基准路径的价值分解", "", f"显式现金流现值：{fmt(v['pv_explicit'])}；延续价值现值：{fmt(v['pv_terminal'])}；两者合计：{fmt(v['operating_value'])}。",
              f"基准路径与目标价值相差 {fmt(v['gap'])}。这不是自动求解结果，也不是目标价建议。", ""]
    if out["sensitivities"]:
        lines += ["## 条件敏感性", "", "| 改变参数 | 条件值 | 基准经营价值 | 重新求得的参数值 |", "|---|---:|---:|---|"]
        for row in out["sensitivities"]:
            if "error" in row:
                lines.append(f"| {clean(parameter_name(case,row['parameter']))} | {parameter_value(case,row['parameter'],row['value'])} | 无效 | {clean(row['error'])} |")
            else:
                roots = row.get("solution", {}).get("roots", [])
                solution_path = row.get("solution", {}).get("parameter", "")
                lines.append(f"| {clean(parameter_name(case,row['parameter']))} | {parameter_value(case,row['parameter'],row['value'])} | {fmt(row['valuation']['operating_value'])} | {', '.join(parameter_value(case,solution_path,r['value']) for r in roots) or '未指定或未识别'} |")
        lines.append("")
    lines += ["## 限制与核验", ""]
    lines += ["- "+clean(note) for note in out["notes"]] or ["当前编码检查未发现需要降级的项；现实判断仍依赖所列证据和假设。"]
    lines += ["", "输入、计算程序和公司适配程序的摘要见 result.json，可用于检查本次结果对应哪个版本。", "",
              "## 输入依据", "", "| 输入 | 类型 | 来源或假设依据 |", "|---|---|---|"]
    for item in case["evidence"]:
        lines.append(f"| {clean(item['path'])} | {'事实' if item['kind']=='fact' else '假设'} | {clean(item.get('source_id',''))} {clean(item['note'])} |")
    if not case["evidence"]:
        lines.append("| 本案例输入 | 合成设定 | 仅用于程序测试，不是公司事实 |")
    if case["sources"]:
        lines += ["", "## 来源", ""]
    for source in case["sources"]:
        lines.append(f"- {clean(source['id'])}：{clean(source['title'])}；公开日 {source['published_at']}；{clean(source['location'])}")
    return "\n".join(lines)+"\n"


def write_outputs(case, output, directory, input_bytes=None, adapter_bytes=None):
    directory = Path(directory)
    if directory.exists() and any(directory.iterdir()):
        raise ModelError("输出目录非空；请使用新的目录以保留原有结果")
    directory.mkdir(parents=True, exist_ok=True)
    (directory/"input.json").write_bytes(input_bytes if input_bytes is not None else (json.dumps(case, ensure_ascii=False, indent=2, allow_nan=False)+"\n").encode("utf-8"))
    (directory/"result.json").write_text(json.dumps(output, ensure_ascii=False, indent=2, allow_nan=False)+"\n", encoding="utf-8")
    (directory/"研究说明.md").write_text(render_report(case, output), encoding="utf-8")
    if adapter_bytes is not None:
        (directory/"company_model.py").write_bytes(adapter_bytes)
    fields = ["year", "revenue", "ebit", "cash_tax", "nopat", "net_fixed_investment", "working_capital_change", "other_investment", "reinvestment", "fcff", "pv_fcff"]
    labels = ["预测年", "收入", "经营利润", "经营现金税", "税后经营利润", "净固定资本投入", "营运资金增加", "其他净投资", "净投资合计", "自由现金流", "自由现金流现值"]
    with (directory/"年度现金流.csv").open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(labels)
        writer.writerows([[row[k] for k in fields] for row in output["baseline"]["rows"]])
    for i, solution in enumerate(output.get("solved_paths", []), 1):
        with (directory/f"反解路径-{i}.csv").open("w", encoding="utf-8-sig", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(labels)
            writer.writerows([[row[k] for k in fields] for row in solution["valuation"]["rows"]])


def load_adapter(path):
    path = Path(path).resolve()
    if not path.is_file() or path.suffix.lower() != ".py":
        raise ModelError("适配程序须为已检查的本地 .py 文件")
    spec = importlib.util.spec_from_file_location("company_valuation_adapter", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    if not callable(getattr(module, "project", None)):
        raise ModelError("适配程序必须提供 project(case, years) 函数")
    return module.project


def main():
    parser = argparse.ArgumentParser(description="上市公司反向现金流估值；输入与结果可复核")
    parser.add_argument("input", type=Path)
    parser.add_argument("--out", type=Path, required=True, help="新的输出目录")
    parser.add_argument("--adapter", type=Path, help="明确运行已经阅读检查的本地经营适配程序")
    args = parser.parse_args()
    try:
        raw = args.input.read_bytes()
        case = json.loads(raw.decode("utf-8-sig"))
        validate(case)
        if args.adapter and case["model"]["kind"] != "external":
            raise ModelError("financial 模型不应传入经营适配程序")
        projector = load_adapter(args.adapter) if args.adapter else None
        result = analyze(case, projector)
        result["provenance"] = {"input_sha256": hashlib.sha256(raw).hexdigest(),
                                "engine_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                                "adapter_sha256": hashlib.sha256(args.adapter.read_bytes()).hexdigest() if args.adapter else None}
        write_outputs(case, result, args.out, input_bytes=raw,
                      adapter_bytes=args.adapter.read_bytes() if args.adapter else None)
        print(f"已生成中文研究说明、年度明细和可复核结果：{args.out.resolve()}")
        return 0
    except (ModelError, OSError, json.JSONDecodeError, UnicodeError, OverflowError, ZeroDivisionError) as exc:
        print(f"无法完成数值输出：{exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
