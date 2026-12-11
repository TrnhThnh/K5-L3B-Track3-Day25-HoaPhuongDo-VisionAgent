"""Offline unit & mock integration tests for Chiến's scope (Steps 5–6, Bonus B3/BB/BE)."""
from __future__ import annotations

import json
import sys
import unicodedata
from pathlib import Path

import pytest
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from lab25 import bonus as B  # noqa: E402
from lab25.overlay import GOLD_COLOR, PRED_COLOR, draw_overlay, norm1000_to_pixels  # noqa: E402
from lab25.pipeline import enforce_consistency  # noqa: E402


def test_enforce_consistency_edge_cases():
    # Non-dict fields -> safe ABSTAIN
    out = enforce_consistency(None, [100, 100, 500, 500])
    assert out["decision"] == "ABSTAIN" and out["abstain"] is True
    assert out["abstain_reason"] == "MISSING_EVIDENCE" and out["box_norm1000"] is None
    assert out["consistency_fix"]

    # Abstain with missing reason -> defaults to MISSING_EVIDENCE
    out = enforce_consistency({"decision": "ABSTAIN", "abstain": True}, None)
    assert out["abstain_reason"] == "MISSING_EVIDENCE" and out["consistency_fix"]

    # Valid REJECT with stray abstain_reason -> clears abstain_reason
    out = enforce_consistency(
        {"decision": "reject", "abstain": False, "abstain_reason": "BLURRY", "rationale": "intact"},
        [100.2, 200.7, 500.4, 600.1],
    )
    assert out["decision"] == "REJECT" and out["abstain"] is False
    assert out["abstain_reason"] is None and out["box_norm1000"] == [100, 201, 500, 600]
    assert out["consistency_fix"]


def test_overlay_none_and_clipping(tmp_path):
    assert norm1000_to_pixels([-50, 0, 1200, 500], 800, 600) == [0, 0, 800, 300]

    src = tmp_path / "src.jpg"
    Image.new("RGB", (600, 400), (240, 240, 240)).save(src)

    # Only gold box (pred is None, e.g. abstention)
    out1 = draw_overlay(src, [100, 100, 400, 350], None, tmp_path / "only_gold.png", caption="abs")
    im1 = Image.open(out1).convert("RGB")
    colors1 = {c for _, c in im1.getcolors(maxcolors=1 << 20)}
    assert im1.size == (600, 400)
    assert GOLD_COLOR in colors1 and PRED_COLOR not in colors1

    # Both None (still writes valid PNG)
    out2 = draw_overlay(src, None, None, tmp_path / "none.png", caption="both_none")
    assert Image.open(out2).size == (600, 400)


def test_crop_norm1000_corners_and_no_downscale():
    im = Image.new("RGB", (1000, 800), (100, 150, 200))

    # Corner degenerate box clamped inside image bounds and upscaled >= 448
    c0 = B.crop_norm1000(im, [-50, -20, 0, 0])
    assert min(c0.size) >= 448

    c1 = B.crop_norm1000(im, [1000, 1000, 1200, 1200])
    assert min(c1.size) >= 448

    # Already >= 448 on short side -> keep exact crop size (no downscale)
    big = B.crop_norm1000(im, [0, 0, 800, 800])  # 800 x 640
    assert big.size == (800, 640)


def test_diacritic_cer_edge_cases():
    assert B.diacritic_cer("", "") == {"cer": 0.0, "cer_no_diacritics": 0.0, "diacritic_share": 0.0}
    assert B.diacritic_cer("abc", "") == {"cer": 1.0, "cer_no_diacritics": 1.0, "diacritic_share": 0.0}

    # NFD vs NFC and extra spaces / case should match with 0 error
    nfd = unicodedata.normalize("NFD", "  Nguyễn   Văn   Đức ")
    nfc = unicodedata.normalize("NFC", "nguyễn văn đức")
    assert B.diacritic_cer(nfd, nfc)["cer"] == 0.0

    # 'đ' -> 'd' counts as diacritic error
    r = B.diacritic_cer("250.000d", "250.000đ")
    assert r["cer"] > 0 and r["cer_no_diacritics"] == 0.0 and r["diacritic_share"] == 1.0


def test_som_ids_to_box_edge_cases():
    assert B.som_ids_to_box([True, False]) is None
    assert B.som_ids_to_box((6, "7")) == [250, 250, 750, 500]
    assert B.som_ids_to_box([" 1 ", 0, 17, "abc", 1.5]) == [0, 0, 250, 250]
    assert B.som_ids_to_box({"evidence_ids": [1]}) is None
    assert B.som_ids_to_box(None) is None
    # Custom 2x5 grid: cell 1 is [0, 0, 200, 500], cell 10 is [800, 500, 1000, 1000]
    assert B.som_ids_to_box([1, 10], rows=2, cols=5) == [0, 0, 1000, 1000]


def test_mock_zoom_and_som_cli(tmp_path):
    import make_synthetic_dataset
    import run_bonus

    sub = tmp_path / "sub"
    make_synthetic_dataset.build(sub, seed=7)
    # Test-only converter in tmp_path so som mock test does not depend on Trung's submission/converter.py
    (sub / "converter.py").write_text(
        'INFERRED_SCALE = "norm1000"\n'
        'INFERRED_ORDER = "xyxy"\n'
        'def to_standard_box(raw_box, img_w, img_h):\n'
        '    x1, y1, x2, y2 = (max(0.0, min(1000.0, float(v))) for v in raw_box)\n'
        '    return [min(x1, x2), min(y1, y2), max(x1, x2), max(y1, y2)]\n',
        encoding="utf-8",
    )
    trace_main = sub / "raw_traces.jsonl"
    before = trace_main.read_bytes() if trace_main.exists() else None

    assert run_bonus.main(["zoom", "--submission", str(sub), "--backend", "mock"]) == 0
    assert run_bonus.main(["som", "--submission", str(sub), "--backend", "mock"]) == 0

    out = tmp_path / "outputs" / "bonus"
    zoom_data = json.loads((out / "zoom.json").read_text(encoding="utf-8"))
    som_data = json.loads((out / "som.json").read_text(encoding="utf-8"))
    assert len(zoom_data["rows"]) >= 2
    assert len(som_data["rows"]) == 3
    assert all(r["iou_oracle_grid"] >= r["iou_som"] for r in som_data["rows"])
    assert (trace_main.read_bytes() if trace_main.exists() else None) == before
