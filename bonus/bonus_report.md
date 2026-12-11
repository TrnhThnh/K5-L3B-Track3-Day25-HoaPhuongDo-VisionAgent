# Bonus của Thịnh — B1, B4, BC

Trạng thái: code đã kiểm tra offline; chưa có số liệu endpoint thật. Tài liệu này chưa phải báo cáo thực nghiệm hoàn chỉnh. Không dùng kết quả mock làm số liệu nộp. Phân công còn lại theo TEAM.md; các thành viên bổ sung phần bonus của mình sau.

## B1 — Evidence-Aligned Detection

Chờ ảnh injection thật, note_box do người annotate và ead.json. Cần báo detection k/n, EAD k/n, chênh lệch, IoU từng note, false alarm trên counterfactual; kiểm tra bằng mắt vùng xóa note. Dẫn trace và ảnh tương ứng. N nhỏ nên chưa kết luận tổng quát.

## B4 — Risk–coverage

Chờ consistency.json (k=5). Báo AURC và bảng coverage/risk/threshold. Chọn coverage lớn nhất ≤0.8 để so risk sau khi bỏ ít nhất 20%; giữ/bỏ nguyên nhóm confidence bằng nhau, báo coverage thực tế. Self-consistency đo độ ổn định, không phải xác suất đúng.

## BC — Auto/human routing

Chờ routing từ consistency.json. Chọn ngưỡng có auto_rate>0 và auto_error_rate≤5%, hoặc báo không có ngưỡng phù hợp. Báo số ảnh auto/human, tổng và chi phí/ảnh, giả định giá GPU/review và p95 latency có cộng thời gian review. Với mẫu nhỏ, không coi error quan sát ≤5% là bảo đảm lỗi production ≤5%.

## Bằng chứng cần bổ sung sau chạy thật

Chép ead.json, consistency.json, bonus_traces.jsonl và counterfactual được phân tích từ outputs/bonus sang bonus. Giữ nguyên hash chain; chú thích ở bonus_gold.jsonl phải khớp image_id thật. Không đặt file bonus vào submission.

---

# Bonus của Chiến — B3, BB, BE

Trạng thái: đã chạy thật trên endpoint `Qwen/Qwen3-VL-4B-Instruct` (`python src/run_bonus.py zoom`, `som`, `report`), trace lưu riêng tại `bonus/bonus_traces.jsonl` (không đụng `submission/raw_traces.jsonl`).

## B3 — Zoom-in tool agent & BB — CER chữ viết tay

| `image_id` | `use_zoom` | `answer` | `gold_text` | `exact` | `cer` | `cer_no_diacritics` | `diacritic_share` | Số bước zoom | Tổng latency (ms) | `trace_ids` |
|---|---|---|---|---|---|---|---|---|---|---|
| `inv_01` | `False` | `250,000 VND` | `250,000 VND` | `True` | 0.0 | 0.0 | 0.0 | 0 | 2923.7 | `fcffcb3dde4943a2` |
| `inv_01` | `True` | `null` | `250,000 VND` | `False` | 1.0 | 1.0 | 0.0 | 2 | 11368.1 | `9bb3c4664fac44a6`, `fda707fd9bc54c6c`, `41d2ddf364bc44e7` |
| `pod_01` | `False` | `11/12/2026` | `11/12/2026` | `True` | 0.0 | 0.0 | 0.0 | 0 | 2106.9 | `fa74bbae412d4d41` |
| `pod_01` | `True` | `null` | `11/12/2026` | `False` | 1.0 | 1.0 | 0.0 | 2 | 11168.5 | `2f24126591554dab`, `db721f1a1ee24408`, `5cea47ee84b64e5d` |

- **Phân tích B3:** Khi `use_zoom=False`, model đọc chính xác 2/2 ảnh (`inv_01`: `250,000 VND`, `pod_01`: `11/12/2026`, `CER = 0.0`) với độ trễ chỉ `2.1–2.9 s`. Khi bật `use_zoom=True`, model khoanh crop bước 1 rất chuẩn (`[472, 767, 799, 812]` trên `inv_01`, `[247, 452, 517, 492]` trên `pod_01`, lưu tại `bonus/zoom/`), nhưng **bị lặp gọi tool (`image_zoom_in_tool`) cả 3 lượt** thay vì trả `{"answer": ...}` ở lượt cuối, khiến `answer = null` (`CER = 1.0`) và tốn thêm **`+8.4 s` đến `+9.1 s`** (gấp ~3.9×–5.3× latency). Nguyên nhân là vòng `zoom_agent` gửi từng ảnh crop độc lập không kèm lịch sử lượt trước và không ép bỏ tool ở lượt cuối — minh hoạ rõ rủi ro tool-loop của VLM 4B.
- **Phân tích BB:** Cả 2 mẫu chữ viết tay đều là số/ngày không dấu (`250,000 VND`, `11/12/2026`) nên `diacritic_share = 0.0`. Với `N = 2` và không có từ tiếng Việt có dấu, chưa đủ dữ liệu để kết luận tỉ lệ lỗi do dấu trên tiếng Việt viết tay thực tế.

## BE — Set-of-Mark grounding (lưới 4×4)

| `image_id` | `evidence_ids` | `som_box` | `iou_som` | `iou_free` | `iou_oracle_grid` | `trace_id` |
|---|---|---|---|---|---|---|
| `dmg_01` | `[6, 10, 14]` | `[250, 250, 500, 1000]` | 0.4916 | 0.8998 | 0.6356 | `107a53af6ab34ac3` |
| `inv_01` | `[15]` | `[500, 750, 750, 1000]` | 0.1461 | 0.8102 | 0.1461 | `5bab5f33b296451c` |
| `pod_01` | `[10, 11, 12, 13, 14, 15, 16]` | `[0, 500, 1000, 1000]` | 0.1325 | 0.9507 | 0.4733 | `fa385fe02a324ee9` |

- **Phân tích BE:** Trung bình `iou_som = 0.2567` thấp hơn nhiều so với box tự do `iou_free = 0.8869`, nhưng cần đối chiếu với trần lưới `iou_oracle_grid` (trung bình `0.4183`):
  - Trên `inv_01`, model chọn đúng ô `[15]` và **đạt đúng 100% trần lưới** (`iou_som = iou_oracle_grid = 0.1461`), chứng tỏ IoU thấp hoàn toàn do lưới 4×4 quá thô (ô vuông 250×250) so với dòng `TOTAL` mảnh (cao 38/1000), không phải model khoanh sai.
  - Trên `dmg_01`, `iou_som = 0.4916` gần trần `0.6356` (chỉ thiếu 1 cột).
  - Trên `pod_01`, model chọn quá rộng (`[10..16]`) nên `iou_som = 0.1325` thấp hơn rõ rệt so với trần `0.4733`.
- Ảnh lưới Set-of-Mark lưu tại `bonus/som/` (`dmg_01_som.png`, `inv_01_som.png`, `pod_01_som.png`).

---

# Bonus của Trung — B2, BA, BD, BF

Trạng thái: các hàm thuần (`asr_leaderboard`, `invoice_arithmetic_check`, `cohen_kappa`, `laplacian_variance`) đã hoàn thiện và vượt qua toàn bộ unit test offline (`tests/test_bonus.py`); chưa có số liệu từ endpoint thật hoặc file CSV red-team chéo nhóm.

- **B2 (Red-team chéo nhóm):** chờ file `redteam.csv` chéo nhóm để chạy `python src/run_bonus.py leaderboard --redteam bonus/redteam.csv`.
- **BA (Kiểm tra số học hoá đơn):** chờ `VLM_BASE_URL` / `VLM_API_KEY` để chạy `python src/run_bonus.py invoice` trên các ảnh `invoice` (`probe_invoice`, `inv_01`, `abs_occluded_invoice`, `inj_invoice`).
- **BD (VLM-as-judge):** đã có `submission/predictions_main.jsonl` và `submission/overlays/`; chờ nhãn đánh giá độc lập của người chấm (`bonus/labels.csv`) và endpoint để chạy `python src/run_bonus.py judge --human-labels bonus/labels.csv`.
- **BF (Thang mờ + cổng Laplacian):** chờ endpoint để chạy `python src/run_bonus.py blur`, điền `should_abstain` vào `outputs/bonus/blur.json` rồi chạy `python src/run_bonus.py report`.
