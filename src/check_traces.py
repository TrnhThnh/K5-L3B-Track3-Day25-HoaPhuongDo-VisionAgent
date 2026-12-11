"""Read-only hash-chain and prediction/trace reference checks (not a replacement for the grader)."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from client import GENESIS, chain_hash
from lab25.io_utils import read_jsonl


def audit(trace_path: Path, predictions=(), allow_mock=False) -> list[str]:
    errors = []
    rows = read_jsonl(trace_path)
    if not rows:
        return [f"Missing or empty trace: {trace_path}"]
    previous, by_id = GENESIS, {}
    for index, row in enumerate(rows, 1):
        if not isinstance(row, dict):
            errors.append(f"Trace line {index}: expected object")
            continue
        if row.get("prev_hash") != previous or row.get("hash") != chain_hash(previous, row):
            errors.append(f"Trace line {index}: broken hash chain")
        previous = row.get("hash", "")
        tid = row.get("trace_id")
        if not isinstance(tid, str) or not tid or tid in by_id:
            errors.append(f"Trace line {index}: missing or duplicate trace_id")
        else:
            by_id[tid] = row
        if not allow_mock and (row.get("backend") != "openai" or "qwen3-vl" not in str(row.get("model", "")).lower()):
            errors.append(f"Trace line {index}: expected real Qwen3-VL endpoint")
    for path in predictions:
        preds = read_jsonl(path)
        if not preds:
            errors.append(f"Missing or empty predictions: {path}")
        for index, pred in enumerate(preds, 1):
            if not isinstance(pred, dict):
                errors.append(f"{path.name}:{index}: expected object")
                continue
            aux = pred.get("aux_trace_ids", [])
            if not isinstance(aux, list):
                errors.append(f"{path.name}:{index}: aux_trace_ids must be a list")
                aux = []
            for tid in [pred.get("trace_id"), *aux]:
                trace = by_id.get(tid) if isinstance(tid, str) else None
                if trace is None or trace.get("image_id") != pred.get("image_id"):
                    errors.append(f"{path.name}:{index}: missing trace or image_id mismatch")
    return errors


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--trace", type=Path, default=Path("submission/raw_traces.jsonl"))
    parser.add_argument("--predictions", type=Path, nargs="*", default=[])
    parser.add_argument("--allow-mock", action="store_true", help="offline fixtures only")
    args = parser.parse_args(argv)
    try:
        errors = audit(args.trace, args.predictions, args.allow_mock)
    except (OSError, ValueError, TypeError) as exc:
        errors = [f"Unable to read trace/predictions: {exc}"]
    for error in errors:
        print(f"FAIL: {error}")
    if not errors:
        print("OK: hash chain and supplied prediction references; box reconstruction/schema not checked.")
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
