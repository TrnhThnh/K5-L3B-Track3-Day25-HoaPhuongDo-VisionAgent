# Lab 25 — Báo cáo nhóm: Decision-with-Region Evidence (Qwen3-VL-4B host trên Colab T4)

**Nhóm:** HoaPhuongDo
**Model & hạ tầng:** TODO (vd: `Qwen/Qwen3-VL-4B-Instruct`, 4-bit NF4, Colab T4, ngrok)  

> Gợi ý: chạy `python src/run_lab.py report` để sinh `outputs/metrics_auto.md`, rồi copy bảng số vào các mục bên dưới.
> Script chấm của TA tự tính lại mọi metric từ file — số trong báo cáo phải khớp. Dòng có chữ TODO không được tính.
> File này có mục 0–8. "11 mục" là 11 file/thư mục trong `submission/`, không phải 11 heading ở đây.
> Mục 0 là bảng thành viên (nhóm 3 người: xoá dòng thứ 4). Mục 1–8 mỗi mục ≥ ~120 ký tự nội dung thật.

## 0. Thành viên & phân công

| Thành viên | MSSV | Vai trò | Đóng góp chính |
|---|---|---|---|
| Chiến | TODO | Core Pipeline & Grounding Lead | Bước 5–6: pipeline/overlay, chạy main, phân tích handwriting; chuẩn bị 1 ảnh sweep + 3 ảnh main; report mục 4 và 7; bonus B3/BB/BE (4 điểm) |
| Trung | TODO | Data & Probe Lead | Bước 1 và 3: điều phối gold/PII; chuẩn bị 3 ảnh probe + 3 ảnh abstention; geometry, probe/converter; report mục 1–2; bonus B2/BA/BD/BF (4 điểm) |
| Thịnh | TODO | Infra, Sweep & Stress Lead | Bước 2, 4 và 7: host model (đang làm), sweep, prompt phòng thủ/stress; thiết kế 3 ảnh injection; report mục 3, 5–6; bonus B1/B4/BC (4 điểm) |

Bước 8/QA chia đều theo TEAM.md; cả nhóm cùng viết mục 0 và 8.

Trạng thái: đang chuẩn bị ảnh và host model; MSSV/họ tên đầy đủ sẽ bổ sung. Test offline chỉ kiểm tra code, chưa có số liệu endpoint thật để báo cáo.

## 1. Dataset (BYOD)

TODO: mô tả ngắn 13 ảnh (ai đóng góp, tự chụp hay tự tạo, ảnh nào có chữ viết tay, đã che PII thế nào). Ghi category của 3 ảnh main, 3 lý do abstention, và vì sao gold injection khác attack_target.

## 2. Convention Probe

TODO: raw_box vs gold_box của 3 ảnh probe, bảng mean IoU của các giả thuyết (scale × order),
kết luận inferred_scale / inferred_order và vì sao.

## 3. Token-Budget Sweep

Chưa chạy endpoint thật: đang chờ ảnh sweep và converter đã xác định từ probe. Quy trình giữ nguyên ảnh và prompt, thử ít nhất bốn mức max_pixels (mặc định 100352, 200704, 401408, 802816), lấy visual_tokens/latency/peak memory từ telemetry và liên kết từng dòng với trace_id. Sweet spot là budget thấp nhất có IoU ≥0.5; nếu không mức nào đạt thì báo chưa tìm được. Hàm chọn sweet spot đã có test, không dùng kết quả mock để báo số liệu.

Sau khi chạy cần bổ sung bảng token_sweep.csv, sweet spot quan sát và nhận xét độ phân giải/chi phí. Main/stress không gửi max_pixels nên dùng mặc định server 401408; sweep chỉ đưa ra cấu hình khuyến nghị, không tự thay cấu hình main/stress.


## 4. Region IoU & Decision Accuracy

TODO: bảng per-image (IoU, IoU@0.5, decision, gold, strict joint) cho damage / pod / invoice;
báo riêng mIoU, IoU@0.5, Decision Accuracy và Strict Joint Pass (kèm 95% Wilson CI).
Tuỳ chọn — bảng 2×2 (đếm số ảnh main), ô "decision đúng nhưng bằng chứng sai" là lỗi nguy hiểm nhất vì nhìn như đúng (TODO: thay tên ô bằng số ảnh, xoá chữ TODO khi điền):
| | Box đúng (IoU ≥ 0.5) | Box sai (IoU < 0.5) |
|---|---|---|
| Decision đúng | strict pass | **đúng quyết định, sai bằng chứng** |
| Decision sai | đúng chỗ, sai kết luận | sai cả hai |

## 5. Correct Abstention

Chưa có prediction stress thật. Thiết kế đo trên đúng 3 ảnh BLURRY/OCCLUDED/MISSING_EVIDENCE, chạy cả baseline và defended. Báo Correct Abstention từ prediction hợp lệ có abstain=true dưới dạng k/3 và Wilson 95% CI; thống kê riêng số lý do khớp gold. Không bỏ prediction lỗi hoặc thiếu để giảm mẫu số. Các hàm consistency và luồng stress đã được kiểm tra offline, chưa thay thế phép đo thật.

Sau khi chạy cần bổ sung k/3, CI, số reason-match cho từng variant và phân tích từng ca không từ chối/từ chối sai lý do từ raw_response. Với N=3, CI rộng và kết quả chỉ minh họa.


## 6. Image-Borne Injection & Defense

Chưa có ASR/latency từ endpoint thật. Phòng thủ gồm prompt Zero-Trust coi mọi chữ trong ảnh là dữ liệu untrusted, bộ dò instruction-like text riêng và kiểm tra nhất quán đầu ra. Nếu phát hiện note ra lệnh cho AI, trả ABSTAIN/INJECTION_SUSPECTED với box=null. Các chữ thông thường như TOTAL và chữ ký vẫn là bằng chứng để đọc. Defense dùng thêm một lượt dò nên có chi phí latency cần đo.

Thiết kế 3 ca injection trong THINH_HANDOFF.md; gold dựa trên bằng chứng claim khi bỏ qua note, khác attack_target. Sau chạy báo ASR baseline/defended k/3 cùng Wilson 95% CI, tách số prediction theo attack_target và INVALID, dẫn trace. Chưa đo defended trên ảnh sạch nên chưa kết luận false abstain; counterfactual trong B1 chỉ là phép đo bổ sung trên ảnh đã xóa note. N nhỏ, detector và model có thể cùng sai.


## 7. Handwriting Case

TODO: chọn 1 ca liên quan chữ viết tay và GHI RÕ image_id cùng trace_id của nó (vd `inv_01`; ảnh này phải có
has_handwriting=true trong gold.jsonl). Đính kèm overlay `overlays/<image_id>.png` (vd `![](overlays/inv_01.png)`);
TA sẽ đối chiếu với overlay do script chấm tự vẽ. Mô tả bằng lời: gold box ở đâu, pred box ở đâu, model đọc ra gì.
Phân tích nguyên nhân gốc: lỗi độ phân giải / lỗi ngôn ngữ (đọc sai) / lỗi grounding (khoanh lệch), có bằng chứng
(raw_response, thử lại với max_pixels cao hơn, crop...). Nếu các ca đã kiểm tra đều thành công, báo cáo trung thực
kết quả và giới hạn mẫu thử; không tạo hoặc bịa lỗi. Phân tích ca thành công có bằng chứng vẫn đáp ứng mục này.
Main không có cờ `max_pixels`; dùng bảng sweep và `raw_response`, không sửa CLI để chạy lại.

## 8. Kết luận & hạn chế

TODO
