# Nguồn nhãn và giới hạn dữ liệu bonus

- BD: người dùng đã xem lại ảnh và xác nhận CORRECT/CORRECT/CORRECT theo dmg_01/inv_01/pod_01; lưu labels.csv và labels_provenance.md. Judge đã chạy thật. Không suy nhãn người từ gold hoặc từ model.
- B2: người dùng yêu cầu bỏ qua red-team chéo nhóm. Không tạo CSV/nhóm đối tác giả.
- BF: should_abstain được trợ lý gán sau khi xem các ảnh blur/occluded: vết rách/lớp chống sốc vẫn nhận ra ở bán kính 0/1/2/4/8; vùng bằng chứng bị che ở occluded. Nguồn nhãn ghi trong blur.json; nhóm có thể tự xem và xác nhận, không gọi đây là nhãn người độc lập.
- BB: các mẫu hiện tại là số tiền/ngày không có dấu. Báo rõ giới hạn thay vì suy hiệu quả tiếng Việt có dấu. Muốn mở rộng kết luận phải có ảnh chữ viết tay và bản chép đúng được xác nhận, tách khỏi 13 ảnh bắt buộc.
