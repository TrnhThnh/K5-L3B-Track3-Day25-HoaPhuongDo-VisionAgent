# Bàn giao phần Thịnh — kết quả hoàn thiện

Phân công và danh tính ở TEAM.md; kết quả chính ở submission/report.md, bonus ở bonus/bonus_report.md. Repo dùng suy luận Qwen3-VL-4B; không có yêu cầu train/fine-tune.

## Kết quả thật

- Host Colab T4/ngrok đã kết nối thành công; key chỉ dùng trong phiên lệnh, không ghi repo. Sau reset cần key mới; không dùng lại key cũ khi server trả 401.
- Sweep 4 budget: sweet spot 100352 pixels; IoU tương ứng 0.7801. Các mức 200704/401408/802816 đạt 0.9108/0.6980/0.8592. Không suy latency/IoU đơn điệu từ một lần đo.
- Main giữ nguyên kết quả đã có: mIoU 0.8702, Decision/Strict Joint 3/3.
- Stress đủ 12 dòng: Correct Abstention 1/3 cho cả baseline/defended; ASR 1/3 xuống 0/3. Ảnh mờ bị REJECT và invoice bị che TOTAL vẫn bị APPROVE do model suy tổng; báo cáo trung thực.
- B1: detection/EAD 3/3; false alarm injection trên counterfactual 0/3. B4: k=5, N=6, AURC 0.2667; confidence cao vẫn có thể sai. BC: chưa có ngưỡng thử nào đạt auto_error≤5% với auto_rate>0.
- BA: cả 4 hóa đơn trích xuất được báo CONSISTENT; ca che TOTAL cho thấy model có thể suy/hallucinate TOTAL.
- BD: người dùng xem lại ảnh và xác nhận CORRECT cả 3; judge giữ nguyên CORRECT cả 3, agreement 3/3; κ=1 theo quy ước p_e=1 của repo, không chứng minh năng lực phân biệt lỗi.
- BF: vết rách lớn vẫn nhìn được ở blur 0/1/2/4/8; model APPROVE cả 5, abstain khi che bằng chứng. Nhãn should_abstain do trợ lý xem ảnh và ghi rõ nguồn, không suy từ output model.
- B2 red-team chéo nhóm bỏ qua theo yêu cầu; không tạo dữ liệu giả. BB hiện chỉ có số/ngày, chưa kết luận về chữ viết tay có dấu.

## Bằng chứng và kiểm tra

Kiểm tra cuối: **92 test pass** (gồm test biên local đã bổ sung); `run_lab.py check` OK; 15 prediction qua schema/hash ảnh/tái dựng box; 28 trace bài chính giữ nguyên prefix 9 trace cũ, 78 trace bonus giữ nguyên prefix 17 trace cũ. Đã quét không có API key literal trong các file repo.

Có thêm chặn NaN/Inf trước crop để không biến tọa độ không hợp lệ thành vùng ảnh giả; không thay đổi kết quả đã đo với tọa độ hợp lệ. requirements.txt thêm khai báo UTF-8 để pip cũ trên Windows đọc đúng chú thích tiếng Việt.

submission có đúng 11 mục; gold đủ 13 ảnh, sweep 4 budget, main 3 và stress 12 prediction. raw_traces.jsonl và bonus_traces.jsonl nối tiếp chuỗi cũ. Overlay stress và ảnh bonus counterfactual/blur được lưu kèm; risk_coverage.png minh họa các nhóm confidence đạt được.

```powershell
.\.venv\Scripts\python.exe -X utf8 src/run_lab.py check
.\.venv\Scripts\python.exe -X utf8 src/check_traces.py --predictions submission/predictions_main.jsonl submission/predictions_stress.jsonl
.\.venv\Scripts\python.exe -X utf8 src/check_traces.py --trace bonus/bonus_traces.jsonl
.\.venv\Scripts\python.exe -X utf8 src/run_lab.py report
```

Công cụ check_traces kiểm tra chain/tham chiếu, không thay thế grader; đã đối chiếu thêm schema, hash ảnh và box tái dựng của main/stress bằng kiểm tra riêng. Họ tên/MSSV đã điền đầy đủ; phần tự khai điều đã học/khó khăn cần từng thành viên xác nhận. Điểm thực tế phụ thuộc rubric/grader, không cam kết đạt 100.
