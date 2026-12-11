# TEAM — HoaPhuongDo

Tên nhóm/lớp: HoaPhuongDo / L3B. Repo: https://github.com/TrnhThnh/K5-L3B-Track3-Day25-HoaPhuongDo-VisionAgent

## Phân công cân bằng theo repo

Phân chia theo khối lượng triển khai, dữ liệu và thực nghiệm; mỗi người phụ trách 4 điểm bonus theo BONUS.md. Tổng bonus theo đề là 12 điểm; nhóm bỏ B2 theo yêu cầu người dùng, điểm cộng vẫn tối đa 10. Repo không yêu cầu train/fine-tune; không bổ sung công việc ngoài đề.

| Thành viên | MSSV | Vai trò | Phần việc |
|---|---|---|---|
| Dương Minh Chiến | 2A202603921 | Core Pipeline & Grounding Lead | Bước 5–6: pipeline/overlay, chạy main, phân tích handwriting; chuẩn bị 1 ảnh sweep + 3 ảnh main; report mục 4 và 7; bonus B3/BB/BE (4 điểm) |
| Trần Đức Trung | 2A202603938 | Data & Probe Lead | Bước 1 và 3: điều phối gold/PII; chuẩn bị 3 ảnh probe + 3 ảnh abstention; geometry, probe/converter; report mục 1–2; bonus BA/BD/BF; B2 bỏ qua theo yêu cầu |
| Trịnh Hưng Thịnh | 2A202603907 | Infra, Sweep & Stress Lead | Bước 2, 4 và 7: host model (đã chạy), sweep, prompt phòng thủ/stress; thiết kế 3 ảnh injection; report mục 3, 5–6; bonus B1/B4/BC (4 điểm) |

### Đầu ra mỗi người

- **Chiến:** predictions_main.jsonl, overlays/, nội dung report mục 4 và 7; kết quả zoom/CER/Set-of-Mark, crop và phân tích bonus. Tiếp nhận code pipeline/overlay/B3/BB/BE đã có để review và chạy thật.
- **Trung:** images/ và gold.jsonl được tổng hợp đủ 13 ảnh; convention_probe.json, converter.py; geometry hoàn chỉnh; report mục 1–2; kết quả invoice/judge/blur và nhãn người độc lập; B2 được bỏ qua. Tiếp nhận iou/box_errors/BF đã có.
- **Thịnh:** endpoint Colab T4/ngrok, ping thành công, token_sweep.csv; predictions_stress.jsonl; report mục 3, 5–6; kết quả EAD/risk–coverage/routing và phân tích bonus. Tiếp nhận prompt phòng thủ/B1 đã có. Thịnh đang làm Bước 2.

Chiến và Trung tiếp tục tìm/chụp ảnh. Thịnh thiết kế nội dung tấn công và gold/attack_target cho 3 ảnh injection, phối hợp lấy ảnh nền từ hai bạn. Người phụ trách mỗi tập tự annotate ảnh của mình; Trung tổng hợp và kiểm tra gold. Chiến bảo đảm ít nhất 1 ảnh main có chữ viết tay; Trung bảo đảm đủ BLURRY/OCCLUDED/MISSING_EVIDENCE. Tất cả ảnh phải riêng biệt và che PII trước commit.

### Bước 8 và QA chia đều

- Chiến kiểm tra main, schema/overlay và handwriting; rà report mục 4, 7.
- Trung chạy check dữ liệu/hồ sơ, kiểm tra converter và thống kê; rà report mục 1–2.
- Thịnh kiểm tra trace hash chain, sweep và đủ baseline/defended; rà report mục 3, 5–6.
- Cả ba cùng viết mục 0, 8 và phần cá nhân; mỗi người bổ sung phần bonus của mình. Thịnh ghép báo cáo sau khi hai bạn bàn giao, cả nhóm cùng xác nhận bản cuối.

## Thứ tự bàn giao

1. Song song: Thịnh host model; Chiến/Trung chuẩn bị ảnh và code. Thịnh chuẩn bị ca injection. Code đã làm được giữ nguyên, người nhận review và tiếp tục, không cần viết lại.
2. Sau prepare/annotate, Trung tổng hợp gold, chạy check và probe; bàn giao converter cho hai bạn.
3. Thịnh chạy sweep; Chiến chạy main và overlays; Thịnh chạy stress. Các lệnh gọi model ghi cùng raw_traces.jsonl phải chạy lần lượt: đồng bộ repo → chạy → commit/push trace trước khi bàn giao. Không merge trace chạy song song.
4. Mỗi người chạy bonus được giao bằng endpoint thật, trace riêng theo BONUS.md; Trung thu nhãn người độc lập trước judge. Dùng chung Colab thì xếp lượt chạy.
5. Ghép report, chạy toàn bộ tests/check và kiểm tra cấu trúc submission trước nộp. Họ tên/MSSV/link repo đã điền đủ; từng người tự xác nhận khai báo cá nhân.

Code triển khai với trợ giúp Codex và kiểm tra offline. Bài nộp có đầy đủ 11 mục và các thực nghiệm model thật; B2 bỏ qua. Phân công không thay thế xác nhận đóng góp cá nhân.

## Trạng thái hoàn thiện

Đã chạy sweep/stress/B1/B4/BC/BA/BD/BF thật và ghép với probe/main/B3/BB/BE đã có. Sweet spot 100352; Correct Abstention 1/3 ở cả hai variant; ASR 1/3 xuống 0/3; EAD 3/3 và false alarm counterfactual 0/3; AURC 0.2667; không có ngưỡng routing được thử đạt auto_error≤5%; BD κ=1 theo quy ước một lớp của repo, agreement 3/3 với nhãn người dùng CORRECT/CORRECT/CORRECT sau xem lại ảnh. B2 bỏ qua theo yêu cầu. Chi tiết và giới hạn trong submission/report.md và bonus/bonus_report.md.

Họ tên/MSSV đầy đủ; dữ liệu/hồ sơ check OK; trace cũ giữ nguyên prefix và chỉ nối thêm. Không bịa số liệu để tăng điểm. BF dùng nhãn trợ lý quan sát ảnh, ghi rõ nguồn; nhãn BD là đánh giá độc lập do người dùng cung cấp.

## Cá nhân

Mỗi thành viên tự khai file/commit, điều đã học, khó khăn và cách xử lý.

### Dương Minh Chiến — 2A202603921

- File/commit: `38098dd` (13 ảnh BYOD không PII trong `submission/images/`), `c21ddee` (`src/lab25/overlay.py`, `src/lab25/bonus.py` B3/BB/BE, `tests/test_chien_current.py`, `bonus/bonus_gold.jsonl`), `606ea23` (`submission/converter.py`, `submission/convention_probe.json`, `submission/predictions_main.jsonl`, `submission/overlays/*.png`, `submission/report.md` mục 4 & 7, `bonus/{zoom.json, som.json, zoom/, som/, bonus_report.md}`).
- Điều đã học: Cách chuẩn hoá bounding box 0–1000 (`xyxy`), ép nhất quán đầu ra VLM bằng `enforce_consistency`, vẽ overlay đối chiếu gold/pred, đánh giá grounding bằng Set-of-Mark so với trần lưới `iou_oracle_grid`, và cơ chế vòng lặp tool zoom-in cho chữ viết tay.
- Khó khăn/cách xử lý: Khi chạy bonus B3 (`use_zoom=True`), Qwen3-VL-4B bị lặp gọi `image_zoom_in_tool` cả 3 lượt dẫn tới `answer=null` và tăng latency ~4–5×; đã kiểm tra `bonus_traces.jsonl` để phân tích trung thực nguyên nhân (thiếu lịch sử lượt trước / không ép dừng tool ở lượt cuối) thay vì sửa tay kết quả. Với BE trên `inv_01`, đối chiếu thêm `iou_oracle_grid = 0.1461` để thấy giới hạn do lưới 4×4 thô chứ không phải model khoanh sai.

### Trần Đức Trung — 2A202603938

- Vai trò: Data & Probe Lead — phụ trách Bước 1 (dữ liệu BYOD, xoá EXIF/PII, gán nhãn `gold.jsonl`), `geometry.py`, Bước 3 (`probe.py`, kiểm chứng `converter.py`), report mục 1–2 và phần code/đối chiếu bonus B2/BA/BD/BF.
- Phần đã làm (file / commit): `4006919` (`src/lab25/geometry.py` — `iou`, `box_errors`, `prediction_errors`, `wilson_ci`; `src/lab25/probe.py` — `convert_with`, `infer_convention`; `src/lab25/bonus.py` — `asr_leaderboard`, `invoice_arithmetic_check`, `cohen_kappa`, `laplacian_variance`; gán nhãn đủ 13 ảnh vào `submission/gold.jsonl`), `ac42aaf` (bổ sung `note_box_norm1000` cho 3 ảnh injection trong `bonus/bonus_gold.jsonl` và viết `submission/report.md` mục 1), `fed52c7` (viết `submission/report.md` mục 2 đối chiếu `convention_probe.json` và cập nhật `bonus/bonus_report.md`). Ngoài ra trực tiếp rà soát ảnh/overlay `main` (`dmg_01`, `inv_01`, `pod_01`) để xác nhận nhãn đánh giá `CORRECT` cho BD.
- Điều đã hiểu được: Hiểu rõ quy trình chuẩn hoá dữ liệu ảnh trước khi gán nhãn (xoá EXIF orientation và metadata/PII bằng `prepare_images.py` để model và gold box nhìn cùng một ảnh), cách dùng `probe` đo 6 giả thuyết `scale × order` thay vì đoán quy ước toạ độ của VLM, ý nghĩa của khoảng tin cậy Wilson khi cỡ mẫu nhỏ (`N=3`), cũng như giới hạn của `cohen_kappa` khi mọi nhãn rơi vào một lớp (`p_e = 1`) và rủi ro hallucination khi model tự suy `TOTAL` ở ca bị che hoặc mờ.
- Khó khăn và cách xử lý: Khi nhiều thành viên làm song song trên cùng nhánh `main`, việc gộp code dễ phát sinh xung đột ở `geometry.py` và `bonus_gold.jsonl`; đã khắc phục bằng cách `git pull --rebase`, đối chiếu từng thay đổi để giữ đủ phần việc của cả nhóm và chạy lại toàn bộ unit test + `run_lab.py check` trước khi đẩy lên GitHub. Với các gold box có vùng mảnh (như dòng `TOTAL` trên hoá đơn), đã đo toạ độ theo lưới 0–1000 và vẽ kiểm tra trực quan để đảm bảo tỉ lệ diện tích nằm gọn trong `(0.002, 0.90)` và không cắt mất ký tự.

### Trịnh Hưng Thịnh — 2A202603907

- Vai trò: Infra, Sweep & Stress Lead — phụ trách host Qwen3-VL-4B trên Colab T4, token-budget sweep, abstention/injection stress test và bonus B1/B4/BC.
- Phần đã làm (file/commit): cấu hình endpoint ngrok và kiểm tra kết nối; hoàn thiện `src/lab25/sweep.py`, prompt Zero-Trust trong `src/lab25/prompts.py`, các hàm EAD/risk–coverage/routing trong `src/lab25/bonus.py` và công cụ `src/check_traces.py`. Chạy sweep, stress, bonus thật; tổng hợp `submission/token_sweep.csv`, `submission/predictions_stress.jsonl`, report mục 3/5/6/8 và bằng chứng bonus. Có sử dụng Codex hỗ trợ triển khai, chạy kiểm tra và tổng hợp báo cáo. Các commit chính: `308f9f5` (code/test), `07625d1` (thực nghiệm và báo cáo), `f775c3f` (cập nhật nhãn BD sau khi xem lại ảnh).
- Kết quả ghi nhận: sweet spot 100352 pixels; ASR baseline 1/3, defended 0/3; Correct Abstention vẫn chỉ 1/3 ở cả hai nhánh; EAD 3/3 và false alarm trên counterfactual 0/3. Self-consistency có AURC 0.2667 và chưa tìm được ngưỡng auto/human đạt auto_error≤5% với auto_rate>0. Giữ nguyên các kết quả chưa tốt để phân tích, không bỏ mẫu sai.
- Điều đã học: phân biệt output đúng schema với quyết định đúng bằng chứng; prompt chống injection không tự giải quyết ảnh mờ hoặc bằng chứng bị che. Hiểu cách chọn sweet spot theo IoU, báo k/n cùng Wilson CI và giới hạn mẫu nhỏ. Đồng thuận 5/5 vẫn có thể sai, nên self-consistency không phải xác suất đúng; κ=1 khi mọi nhãn cùng CORRECT cũng chưa chứng minh judge phân biệt được lỗi.
- Khó khăn và cách xử lý: PowerShell không dùng `export`, chuyển sang `$env:`; pip cũ đọc sai encoding tiếng Việt, dùng UTF-8 và bổ sung khai báo encoding cho requirements. Tunnel ngrok bị offline và key đổi sau reset, kiểm tra ping rồi cấu hình lại URL/key trước khi tiếp tục. Chạy các lượt model tuần tự, giữ nguyên prefix trace cũ, kiểm tra hash chain và tái dựng prediction từ raw response. Kết quả cuối có 92 test pass, dữ liệu/hồ sơ check OK; API key không được ghi vào repo.
