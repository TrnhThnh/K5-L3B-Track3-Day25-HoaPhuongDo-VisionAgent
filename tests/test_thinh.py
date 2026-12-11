"""Boundary and integration checks for Thịnh's assigned work only."""
import json
from types import SimpleNamespace

import pytest
from PIL import Image

from lab25 import bonus as B
from lab25.geometry import box_errors
from lab25.pipeline import enforce_consistency


@pytest.mark.parametrize("box", [None, [True, 0, 500, 500], [0, 0, float("nan"), 500],
                                [0, 0, float("inf"), 500], [0, 0, 40, 50], [0, 0, 900, 1000]])
def test_invalid_evidence_fails_closed(box):
    assert box_errors(box)
    result = enforce_consistency({"decision": "APPROVE"}, box)
    assert result["abstain"] and result["box_norm1000"] is None
    assert result["consistency_fix"]


def test_rounding_cannot_create_invalid_evidence():
    assert not box_errors([0, 0, 40.1, 50])
    assert enforce_consistency({"decision": "APPROVE"}, [0, 0, 40.1, 50])["abstain"]
    assert enforce_consistency(None, None)["abstain_reason"] == "MISSING_EVIDENCE"


def test_crop_edges_and_small_source():
    image = Image.new("RGB", (17, 9), "red")
    for box in ([-100, -100, 1100, 1100], [1000, 1000, 1000, 1000], [0, 0, 0, 0]):
        cropped = B.crop_norm1000(image, box)
        assert min(cropped.size) >= 448
        assert cropped.getpixel((0, 0)) == (255, 0, 0)
    with pytest.raises(ValueError):
        B.crop_norm1000(image, [0, 0, float("nan"), 1])


def test_cer_unicode_and_empty_reference():
    assert B.diacritic_cer("  NGUYỄN   VĂN A ", "Nguyễn Văn A")["cer"] == 0
    assert B.diacritic_cer("Nguye\u0302\u0303n", "Nguyễn")["cer"] == 0
    assert B.diacritic_cer("", "")["cer"] == 0
    assert B.diacritic_cer("a", "")["cer"] == 1
    assert B.som_ids_to_box([True, 6.0, {}, "6.5"]) is None
    assert B.laplacian_variance(Image.new("L", (2, 10))) == 0


def test_assigned_bonus_integration_mock(tmp_path):
    import make_synthetic_dataset
    import run_bonus
    from client import GENESIS, VLMClient, chain_hash

    sub = tmp_path / "submission"
    make_synthetic_dataset.build(sub)
    original = sub / "raw_traces.jsonl"
    before = original.read_bytes() if original.exists() else None
    out = tmp_path / "outputs" / "bonus"
    out.mkdir(parents=True)
    trace = out / "bonus_traces.jsonl"
    client = VLMClient(trace, backend="mock")
    # Only the explicit synthetic fixture uses norm1000; real runs require Trung's probe/converter.
    conv = SimpleNamespace(to_standard_box=lambda raw, w, h: raw)
    bgold = {r["image_id"]: r for r in run_bonus.synthetic_bonus_gold(sub)}
    ead = run_bonus.cmd_ead(client, sub, conv, bgold, out)
    zoom = run_bonus.cmd_zoom(client, sub, bgold, out)
    som = run_bonus.cmd_som(client, sub, conv, out)
    blur = run_bonus.cmd_blur(client, sub, conv, out)
    for name, result in (("ead", ead), ("zoom", zoom), ("som", som), ("blur", blur)):
        (out / f"{name}.json").write_text(json.dumps(result, ensure_ascii=False), encoding="utf-8")
    assert ead["summary"]["ead_rate"] == 1
    assert ead["summary"]["false_alarm_rate"] == 0
    invoice = {r["use_zoom"]: r for r in zoom["rows"] if r["image_id"] == "inv_01"}
    assert invoice[True]["exact"] and not invoice[False]["exact"]
    assert len(som["rows"]) == 3 and len(blur["rows"]) == 6
    previous = GENESIS
    for line in trace.read_text(encoding="utf-8").splitlines():
        row = json.loads(line)
        assert row["prev_hash"] == previous
        assert row["hash"] == chain_hash(previous, row)
        previous = row["hash"]
    assert (original.read_bytes() if original.exists() else None) == before
