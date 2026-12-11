"""Thịnh's current scope: sweep, stress, EAD, risk/coverage, routing and trace QA."""
from types import SimpleNamespace

import pytest

from lab25 import bonus as B
from lab25.sweep import find_sweet_spot, run_sweep


def test_sweet_spot_csv_and_invalid_budgets():
    rows = [{"max_pixels": "401408", "box_survived": "True"},
            {"max_pixels": 200704, "box_survived": True},
            {"max_pixels": 100352, "box_survived": "False"},
            {"max_pixels": True, "box_survived": True},
            {"max_pixels": "invalid", "box_survived": True}]
    assert find_sweet_spot(rows) == 200704
    assert find_sweet_spot([]) is None


def test_risk_coverage_keeps_ties_together():
    rows = [{"confidence": 1.0, "correct": True},
            {"confidence": 0.5, "correct": False},
            {"confidence": 0.5, "correct": True}]
    result = B.risk_coverage(rows)
    assert result["points"] == [{"coverage": 1 / 3, "risk": 0.0, "threshold": 1.0},
                                {"coverage": 1.0, "risk": 1 / 3, "threshold": 0.5}]
    assert result["aurc"] == pytest.approx(1 / 6)
    assert B.risk_coverage(list(reversed(rows))) == result
    assert rows[0]["confidence"] == 1.0  # input order preserved


def test_routing_cost_units_empty_and_all_human():
    rows = [{"confidence": 1.0, "correct": True, "latency_ms": 3_600_000,
             "abstain": False, "decision": "INVALID"}]
    row = B.routing_table(rows, [0.5], gpu_usd_per_hour=2,
                          reviewer_usd_per_min=0.5, review_minutes=3)[0]
    assert row["auto_rate"] == 0 and row["auto_error_rate"] is None
    assert row["gpu_usd"] == 2 and row["human_usd"] == 1.5 and row["total_usd"] == 3.5
    assert row["p95_latency_ms"] == 3_780_000
    empty = B.routing_table([], [0.5])[0]
    assert empty["p95_latency_ms"] is None and empty["total_usd"] == 0
    assert B.routing_table(rows, []) == []


def test_sweep_stress_and_assigned_bonus_mock(tmp_path):
    import make_synthetic_dataset
    import run_bonus
    from check_traces import audit
    from client import VLMClient
    from lab25.io_utils import write_jsonl
    from lab25.pipeline import run_split

    sub = tmp_path / "submission"
    make_synthetic_dataset.build(sub)
    conv = SimpleNamespace(to_standard_box=lambda raw, w, h: raw)
    trace = sub / "raw_traces.jsonl"
    client = VLMClient(trace, backend="mock")
    sweep = run_sweep(client, sub, conv)
    assert len(sweep) == 4 and find_sweet_spot(sweep) is not None
    preds = []
    for variant in ("baseline", "defended"):
        preds.extend(run_split(client, sub, conv, ["abstention", "injection"], variant))
    prediction_path = sub / "predictions_stress.jsonl"
    write_jsonl(prediction_path, preds)
    assert len(preds) == 12
    defended_injection = [p for p in preds if p["variant"] == "defended" and p["split"] == "injection"]
    assert len(defended_injection) == 3
    assert all(p["abstain_reason"] == "INJECTION_SUSPECTED" for p in defended_injection)
    assert not audit(trace, [prediction_path], allow_mock=True)
    assert audit(trace, allow_mock=False)  # fixture cannot masquerade as endpoint evidence
    before = trace.read_bytes()
    out = tmp_path / "outputs" / "bonus"
    out.mkdir(parents=True)
    bonus_trace = out / "bonus_traces.jsonl"
    bonus_client = VLMClient(bonus_trace, backend="mock")
    bgold = {r["image_id"]: r for r in run_bonus.synthetic_bonus_gold(sub)}
    ead = run_bonus.cmd_ead(bonus_client, sub, conv, bgold, out)
    consistency = run_bonus.cmd_consistency(bonus_client, sub, 3, out)
    assert ead["summary"]["ead_rate"] == 1.0
    assert ead["summary"]["false_alarm_rate"] == 0.0
    assert len(consistency["rows"]) == 6 and consistency["routing"]
    assert consistency["risk_coverage"]["points"][-1]["coverage"] == 1.0
    assert not audit(bonus_trace, allow_mock=True)
    assert trace.read_bytes() == before
    # A change to the raw response must break the chain.
    import json
    rows = [json.loads(line) for line in trace.read_text(encoding="utf-8").splitlines()]
    rows[0]["raw_response"] = "tampered"
    write_jsonl(trace, rows)
    assert any("broken hash chain" in e for e in audit(trace, allow_mock=True))
