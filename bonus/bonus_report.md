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
