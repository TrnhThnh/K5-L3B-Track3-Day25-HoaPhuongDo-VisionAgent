# Nguồn nhãn BD

Nhãn ban đầu người dùng cung cấp: dmg_01=CORRECT, inv_01=CORRECT, pod_01=INCORRECT. Sau khi xem lại ba ảnh overlay cùng decision/rationale trong hội thoại, người dùng xác nhận lại: **cả 3 CORRECT**. labels.csv hiện ghi nhận xác nhận mới nhất; không suy nhãn từ gold và không sửa output model-judge.

Nhãn áp dụng predictions_main.jsonl hiện có: trace_ids 5f14c6cf3d2b4f17, af51d86372364c8c, 4045cd0283574d79. Đây là đánh giá hậu kiểm sau khi xem kết quả/overlay, không phải phép đánh giá mù. Kết quả judge thật được giữ nguyên và chỉ tính lại metric theo nhãn mới, không gọi lại model và không sửa trace.

Cả human và judge cùng một nhãn CORRECT nên p_e=1; κ=1 theo quy ước đặc biệt của hàm cohen_kappa trong repo. Với một lớp duy nhất và N=3, không dùng giá trị này để kết luận khả năng phân biệt lỗi hoặc độ tin cậy production của judge.
