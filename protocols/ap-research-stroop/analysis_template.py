#!/usr/bin/env python3
"""Zero-dependency Stroop Color-Word Test trial analyzer for high school research.

Reads a trial-level CSV with columns:
  participant_id, condition, correct, rt_ms

Applies transparent RT trimming (default 200 ms <= rt_ms <= 3000 ms) on correct
trials and prints per-participant and cohort Stroop interference metrics.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import statistics
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any


def parse_bool(raw: str) -> bool:
    val = raw.strip().lower()
    if val in {"1", "true", "yes", "y"}:
        return True
    if val in {"0", "false", "no", "n"}:
        return False
    raise ValueError(f"Unrecognized boolean value for 'correct': {raw!r}")


def analyze_csv(
    csv_path: Path,
    min_rt_ms: float = 200.0,
    max_rt_ms: float = 3000.0,
) -> dict[str, Any]:
    by_participant: dict[str, list[dict[str, Any]]] = defaultdict(list)
    total_rows = 0
    trimmed_rt_rows = 0

    with csv_path.open("r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        required = {"participant_id", "condition", "correct", "rt_ms"}
        missing = required - set(reader.fieldnames or [])
        if missing:
            raise ValueError(f"Missing required CSV columns: {sorted(missing)}")

        for row in reader:
            total_rows += 1
            pid = row["participant_id"].strip()
            cond = row["condition"].strip().lower()
            correct = parse_bool(row["correct"])
            rt_ms = float(row["rt_ms"])
            in_bounds = min_rt_ms <= rt_ms <= max_rt_ms
            if not in_bounds:
                trimmed_rt_rows += 1
            by_participant[pid].append(
                {
                    "condition": cond,
                    "correct": correct,
                    "rt_ms": rt_ms,
                    "in_bounds": in_bounds,
                }
            )

    participants: list[dict[str, Any]] = []
    interferences: list[float] = []

    for pid in sorted(by_participant):
        trials = by_participant[pid]
        congruent_all = [t for t in trials if t["condition"] == "congruent"]
        incongruent_all = [t for t in trials if t["condition"] == "incongruent"]

        congruent_valid = [
            t["rt_ms"] for t in congruent_all if t["correct"] and t["in_bounds"]
        ]
        incongruent_valid = [
            t["rt_ms"] for t in incongruent_all if t["correct"] and t["in_bounds"]
        ]

        cong_acc = (
            sum(1 for t in congruent_all if t["correct"]) / len(congruent_all)
            if congruent_all
            else None
        )
        incong_acc = (
            sum(1 for t in incongruent_all if t["correct"]) / len(incongruent_all)
            if incongruent_all
            else None
        )

        cong_mean = statistics.fmean(congruent_valid) if congruent_valid else None
        incong_mean = statistics.fmean(incongruent_valid) if incongruent_valid else None
        interference = (
            round(incong_mean - cong_mean, 2)
            if cong_mean is not None and incong_mean is not None
            else None
        )
        if interference is not None:
            interferences.append(interference)

        participants.append(
            {
                "participant_id": pid,
                "n_trials": len(trials),
                "congruent_mean_rt_ms": round(cong_mean, 2) if cong_mean is not None else None,
                "incongruent_mean_rt_ms": round(incong_mean, 2) if incong_mean is not None else None,
                "stroop_interference_ms": interference,
                "congruent_accuracy": round(cong_acc, 4) if cong_acc is not None else None,
                "incongruent_accuracy": round(incong_acc, 4) if incong_acc is not None else None,
            }
        )

    cohort_summary: dict[str, Any] = {
        "n_participants": len(participants),
        "n_with_interference": len(interferences),
        "total_trials": total_rows,
        "trimmed_rt_trials": trimmed_rt_rows,
        "mean_interference_ms": round(statistics.fmean(interferences), 2) if interferences else None,
        "median_interference_ms": round(statistics.median(interferences), 2) if interferences else None,
        "sd_interference_ms": (
            round(statistics.stdev(interferences), 2)
            if len(interferences) >= 2 and not math.isnan(statistics.stdev(interferences))
            else None
        ),
    }

    return {
        "settings": {"min_rt_ms": min_rt_ms, "max_rt_ms": max_rt_ms},
        "cohort": cohort_summary,
        "participants": participants,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Compute Stroop Color-Word Test interference metrics from trial CSV."
    )
    parser.add_argument("csv_file", type=Path, help="Path to trial-level Stroop CSV file")
    parser.add_argument("--min-rt", type=float, default=200.0, help="Minimum valid RT in ms")
    parser.add_argument("--max-rt", type=float, default=3000.0, help="Maximum valid RT in ms")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    args = parser.parse_args(argv)

    result = analyze_csv(args.csv_file, min_rt_ms=args.min_rt, max_rt_ms=args.max_rt)

    if args.json:
        print(json.dumps(result, indent=2))
        return 0

    cohort = result["cohort"]
    print(f"Participants analyzed: {cohort['n_participants']}")
    print(f"Total trials: {cohort['total_trials']} (trimmed out-of-bounds RT: {cohort['trimmed_rt_trials']})")
    print(f"Mean Stroop interference: {cohort['mean_interference_ms']} ms")
    print(f"Median Stroop interference: {cohort['median_interference_ms']} ms")
    print(f"SD Stroop interference: {cohort['sd_interference_ms']} ms")
    print()
    print("participant_id,congruent_mean_rt_ms,incongruent_mean_rt_ms,stroop_interference_ms,congruent_accuracy,incongruent_accuracy")
    for p in result["participants"]:
        print(
            f"{p['participant_id']},{p['congruent_mean_rt_ms']},{p['incongruent_mean_rt_ms']},"
            f"{p['stroop_interference_ms']},{p['congruent_accuracy']},{p['incongruent_accuracy']}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
