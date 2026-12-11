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

Trạng thái: đã hoàn thiện code `crop_norm1000` (B3), `diacritic_cer` (BB), `som_ids_to_box` (BE) và pass toàn bộ test offline (`tests/test_chien_current.py`, `tests/test_bonus.py`). Chưa có số liệu endpoint thật; đang chờ `gold.jsonl`, `converter.py` (Trung) và URL endpoint Qwen3-VL-4B (Thịnh) để chạy `python src/run_bonus.py zoom` và `python src/run_bonus.py som`.

## B3 — Zoom-in tool agent

Đã chuẩn bị sẵn chú thích chữ viết tay cho `inv_01` (`250,000 VND`) và `pod_01` (`11/12/2026`) trong `bonus/bonus_gold.jsonl`. Sau khi chạy `python src/run_bonus.py zoom` trên endpoint thật, cần bổ sung bảng so sánh `use_zoom=False` vs `use_zoom=True` (kết quả đọc, `exact`, số bước zoom, độ trễ tăng thêm) và chép ảnh crop từ `outputs/bonus/zoom/` sang `bonus/zoom/`.

## BB — Chữ viết tay tiếng Việt (CER có dấu vs bỏ dấu)

Hàm `diacritic_cer` chuẩn hoá NFC, gộp khoảng trắng, không phân biệt hoa/thường và tách riêng `cer`, `cer_no_diacritics`, `diacritic_share`. Sau khi chạy `zoom` trên endpoint thật, sẽ báo tỉ lệ lỗi đến từ dấu (`diacritic_share`) trên các ca chữ viết tay.

## BE — Set-of-Mark grounding (lưới 4×4)

Hàm `som_ids_to_box` hợp các ô lưới hợp lệ `1..16` (bỏ qua id ngoài biên/sai kiểu). Sau khi có `gold.jsonl` và `converter.py`, chạy `python src/run_bonus.py som` để so `iou_som` với `iou_free` và khoảng cách tới trần lưới `iou_oracle_grid` trên 3 ảnh `main` (`dmg_01`, `pod_01`, `inv_01`), kèm ảnh lưới trong `outputs/bonus/som/`.
