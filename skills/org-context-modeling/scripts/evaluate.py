#!/usr/bin/env python3
"""Audit one simulation run. Supply held-out observations to score matching events."""

import argparse
import csv
import json
import math
import statistics
from collections import Counter


KEY = ("case_id", "step", "actor")
COMMON = KEY + ("action", "recipient", "executed", "wait")
RUN = ("mode", "blocked", "calls", "tokens")


def read_rows(path, observed=False):
    required = COMMON if observed else COMMON + RUN
    rows = {}
    with open(path, encoding="utf-8-sig", newline="") as stream:
        reader = csv.reader(stream, strict=True)
        try:
            header = [s.strip() for s in next(reader, [])]
            optional = set() if observed else {"group", "x"}
            if (len(set(header)) != len(header) or not set(required) <= set(header)
                    or set(header) - set(required) - optional):
                raise ValueError("expected columns " + ", ".join(required)
                                 + ("" if observed else " (optional: group, x)"))
            for cells in reader:
                if not cells:
                    continue
                if len(cells) != len(header):
                    raise ValueError("wrong number of columns")
                row = dict(zip(header, (s.strip() for s in cells)))
                key = tuple(row[k] for k in KEY)
                if not all(key) or key in rows:
                    raise ValueError(f"empty or duplicate event key {key}")
                if row.get("x"):
                    row["x"] = float(row["x"])
                    if not math.isfinite(row["x"]):
                        raise ValueError("x must be finite")
                if row["wait"]:
                    delay = float(row["wait"])
                    if not math.isfinite(delay) or delay < 0:
                        raise ValueError("wait must be finite and nonnegative")
                    row["wait"] = delay
                if bool(row["action"]) != bool(row["recipient"]):
                    raise ValueError("action and recipient must appear together")
                if observed:
                    if not (row["action"] or row["executed"] or row["wait"] != ""):
                        raise ValueError("observation has no labels")
                else:
                    if not row["action"] or row["mode"] not in ("llm", "rule"):
                        raise ValueError("provide action, recipient and mode llm or rule")
                    if row["blocked"] not in ("0", "1"):
                        raise ValueError("blocked must be 0 or 1")
                    for field in ("calls", "tokens"):
                        value = row[field]
                        if value and not value.isdecimal():
                            raise ValueError(f"{field} must be a nonnegative integer or blank")
                        row[field] = int(value) if value else None
                rows[key] = row
        except (csv.Error, ValueError) as err:
            raise ValueError(f"{path}, line {reader.line_num}: {err}") from err
    if not rows:
        raise ValueError(f"{path}: no data rows")
    return rows


def audit(rows):
    blocked = sum(int(r["blocked"]) for r in rows.values())
    over = [k for k, r in rows.items()
            if r["calls"] is not None and r["calls"] > int(r["mode"] == "llm")]
    result = dict(rows=len(rows), blocked=blocked, block_rate=blocked / len(rows),
                  budget_violations=len(over), budget_keys=over)
    for field in ("calls", "tokens"):
        values = [r[field] for r in rows.values()]
        result["unknown_" + field] = values.count(None)
        result[field] = None if None in values else sum(values)
    return result


def score(values):
    hits = sum(values)
    return dict(hits=hits, n=len(values), rate=hits / len(values) if values else None)


def compare(pred, obs):
    missing = sorted(obs.keys() - pred.keys())
    extra = sorted(pred.keys() - obs.keys())
    matched = len(obs) - len(missing)
    joint = {"llm": [], "rule": []}
    execution, errors, mismatches = [], [], []
    for key, actual in obs.items():
        if key not in pred:
            continue
        row = pred[key]
        differences = []
        if actual["action"]:
            differences = [f for f in ("action", "recipient") if row[f] != actual[f]]
            joint[row["mode"]].append(not differences)
        if actual["executed"]:
            execution.append(row["executed"] == actual["executed"])
            if not execution[-1]:
                differences.append("executed")
        if actual["wait"] != "":
            if row["wait"] != "":
                errors.append(abs(row["wait"] - actual["wait"]))
            if row["wait"] != actual["wait"]:
                differences.append("wait")
        if differences:
            mismatches.append(dict(key=key, fields=differences))
    return dict(matched=matched, missing=len(missing), extra=len(extra),
                coverage=matched / len(obs), missing_keys=missing, extra_keys=extra,
                joint={mode: score(values) for mode, values in joint.items()},
                execution=score(execution), mismatches=mismatches,
                wait=dict(n=len(errors), mae=statistics.mean(errors) if errors else None))


def js(a, b):
    """Jensen-Shannon divergence in nats over the union of action labels."""
    if not a or not b:
        return None
    p, q = Counter(a), Counter(b)
    terms = []
    for label in p.keys() | q.keys():
        u, v = p[label] / len(a), q[label] / len(b)
        for z in (u, v):
            if z:
                terms.append(z * math.log(2 * z / (u + v)) / 2)
    return min(math.log(2), max(0.0, math.fsum(terms)))


def corr(x, y):
    if len(x) < 2 or len(set(x)) < 2 or len(set(y)) < 2:
        return None
    # Remove a common offset before centering nearly equal predictors.
    lo, hi = min(x), max(x)
    span = hi - lo
    if math.isfinite(span):
        x = [(v - lo) / span for v in x]
    else:
        scale = max(abs(lo), abs(hi))
        x = [v / scale for v in x]
    mx, my = statistics.mean(x), statistics.mean(y)
    a, b = [v - mx for v in x], [v - my for v in y]
    r = math.fsum(u * v for u, v in zip(a, b)) / math.hypot(*a) / math.hypot(*b)
    return min(1.0, max(-1.0, r))


def context_metrics(base, obs, perturbed, repeat, positive):
    """Adapt Zhen et al. (2026), sec. 5. Use discretionary proposals only."""
    def paired(other):
        return [k for k in base if k in other and other[k].get("mode", "llm") == "llm"
                and other[k]["action"]]

    def divergence(keys, other):
        return js([base[k]["action"] for k in keys], [other[k]["action"] for k in keys])

    result = {"n_llm": len(base)}
    if obs is not None:
        keys = paired(obs)
        d = divergence(keys, obs)
        result["fidelity"] = dict(n=len(keys), js_nats=d)
        if positive:
            subset = [k for k in keys if base[k].get("x", "") != ""]
            x = [base[k]["x"] for k in subset]
            a, b = [corr(x, [int(rows[k]["action"] == positive) for k in subset])
                    for rows in (base, obs)]
            result["validity"] = dict(n=len(x), positive=positive, simulated_r=a,
                                      observed_r=b, gap=None if None in (a, b) else abs(a - b))
    if perturbed is not None:
        keys = paired(perturbed)
        result["robustness"] = score([base[k]["action"] == perturbed[k]["action"]
                                      for k in keys])
    if repeat is not None:
        keys = paired(repeat)
        d = divergence(keys, repeat)
        result["consistency"] = dict(n=len(keys), similarity=None if d is None
                                     else 1 - d / math.log(2))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("predictions")
    parser.add_argument("--observed", help="CSV of independent event labels")
    parser.add_argument("--positive", help="action for correlation with numeric x")
    parser.add_argument("--perturbed", help="predictions after equivalent rewording")
    parser.add_argument("--repeat", help="independent predictions with unchanged settings")
    args = parser.parse_args()
    try:
        pred = read_rows(args.predictions)
        report = audit(pred)
        obs = read_rows(args.observed, observed=True) if args.observed else None
        if obs is not None:
            report.update(compare(pred, obs))
        if args.positive and (obs is None or 'x' not in next(iter(pred.values()))):
            raise ValueError("--positive requires --observed and a prediction column x")
        pert = read_rows(args.perturbed) if args.perturbed else None
        repeat = read_rows(args.repeat) if args.repeat else None
        for name, run in (("perturbed", pert), ("repeat", repeat)):
            if run is None:
                continue
            if any(pred[k].get(f, "") != run[k].get(f, "")
                   for k in pred.keys() & run.keys() for f in ("x", "group")):
                raise ValueError(f"{name} changed group or x for a paired event")
            report[name] = audit(run)
        if obs or pert or repeat:
            base = {k: v for k, v in pred.items() if v["mode"] == "llm"}
            report["context"] = context_metrics(base, obs, pert, repeat, args.positive)
            if "group" in next(iter(pred.values())):
                groups = {}
                for k, row in base.items():
                    if not row["group"]:
                        raise ValueError("group must be populated for every llm event")
                    groups.setdefault(row["group"], {})[k] = row
                report["groups"] = {g: context_metrics(rows, obs, pert, repeat, args.positive)
                                    for g, rows in groups.items()}
        print(json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False))
    except (ValueError, OSError) as err:
        parser.error(str(err))


if __name__ == "__main__":
    main()
