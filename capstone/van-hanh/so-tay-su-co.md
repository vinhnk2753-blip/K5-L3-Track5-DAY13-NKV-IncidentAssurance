# Sổ tay sự cố dữ liệu và AI của CaseCo · bản v1 (đã cập nhật sau diễn tập Lab 13)

> Capstone Ngày 13. Một trang vận hành khi có sự cố (kể cả lúc 2 giờ sáng). Đã rà soát và cập nhật sau diễn tập sự cố Trợ lý CaseCo tháng 1/2027 (TD-07 / L0207–L0441). Chạy `python3 scripts/kiem_bao_dam.py`.

## 1. Mức sự cố

| Mức | Khi nào | Ai phải biết ngay | Thời hạn khoanh vùng |
|---|---|---|---|
| 1 · Nghiêm trọng | Lộ hoặc dùng sai dữ liệu cá nhân của khách/tài xế; thiệt hại tiền hoặc an toàn; sự cố đã lan ra công chúng hoặc mạng xã hội | Chỉ huy sự cố (`CHU_HT`), `DPO`, `PHAP_CHE`, `AN_NINH`, `RR_AI`, `BAN_GD` | Tối đa 30 phút (tắt hoặc chuyển `AN_TOAN` trong 15 phút với Trợ lý CaseCo) |
| 2 · Đáng kể | Hệ thống AI vượt ngưỡng dừng (PSI, DI, lệch tỷ lệ duyệt); sai lặp lại với nhiều khách; sự cố chất lượng dữ liệu chặn pipeline doanh thu; suýt mất tiền (giả mạo/deepfake) | Chủ hệ thống (`CHU_HT`), `RR_AI`, `AN_NINH` (báo ngay `DPO` nếu phát sinh yếu tố DLCN) | Trong ngày làm việc (tạm dừng mô hình ≤ 1 ngày làm việc, hoặc chặn ngay với giao dịch tài chính) |
| 3 · Nhỏ | Lỗi đơn lẻ, không liên quan dữ liệu cá nhân, không vượt ngưỡng dừng, đã có hướng xử lý chuẩn | Chủ hệ thống (`CHU_HT`) | Trong 5 ngày làm việc (1 tuần) |

## 2. Vai trò

- Chỉ huy sự cố (chức danh, và người thay khi vắng): Giám đốc Chăm sóc khách hàng (`CHU_HT`) cho Trợ lý CaseCo (hoặc Chủ hệ thống nghiệp vụ tương ứng trong `capstone/khung-ai/danh-muc-ai.csv`); người dự phòng thay khi vắng hoặc trực ngoài giờ là Trưởng phòng Rủi ro AI (`RR_AI`), tiếp theo là Trưởng nhóm An ninh thông tin (`AN_NINH`).
- DPO: Cán bộ bảo vệ dữ liệu cá nhân (`DPO`) — đánh giá phạm vi dữ liệu cá nhân bị ảnh hưởng, kích hoạt đồng hồ 72 giờ, lập hồ sơ báo cơ quan chuyên trách và thông báo khách hàng.
- Kỹ thuật: Nhóm phát triển trợ lý (`NHOM_PT`) phối hợp `AN_NINH` — chạy script truy vấn nhật ký để đếm phạm vi, thực thi lệnh khoanh vùng và thử lại cấu hình theo lệnh Chỉ huy; không tự đóng sự cố và không tự ý sửa nóng khi chưa có duyệt.
- Pháp chế: Trưởng phòng Pháp chế (`PHAP_CHE`) — xác nhận căn cứ pháp lý (Luật 91/2025, Luật 134/2025), xử lý nghĩa vụ hợp đồng với nhà cung cấp (NovaLM), và rà soát mọi câu chữ gửi ra ngoài.
- Truyền thông: Trưởng phòng Truyền thông (`TRUYEN_THONG`) — người phát ngôn duy nhất với báo chí và mạng xã hội; chỉ công bố điều nhật ký chứng minh được sau khi `PHAP_CHE` và `BAN_GD` duyệt.

## 3. Ba mươi phút đầu

- Mở phiếu sự cố, ghi chính xác mốc phát hiện (mốc chạy đồng hồ 72 giờ) và xác lập đúng **một** Chỉ huy sự cố (`CHU_HT`, hoặc người dự phòng `RR_AI`/`AN_NINH` nếu ngoài giờ).
- Kích hoạt khoanh vùng ngay trước khi tìm nguyên nhân gốc: chuyển Trợ lý CaseCo sang chế độ `AN_TOAN` (chỉ đọc chính sách công khai) hoặc `TAT` hẳn; chạy kiểm chứng `kiem_chan.py` để xác nhận 0 câu còn lộ.
- Báo ngay `DPO` và `PHAP_CHE` (bắt buộc không ngoại lệ khi có dữ liệu cá nhân), đồng thời báo `AN_NINH`, `RR_AI`, `BAN_GD` với sự cố Mức 1.
- Bảo toàn bằng chứng nguyên trạng: `AN_NINH` xuất bản sao chỉ đọc toàn bộ nhật ký hội thoại, trace, nhật ký thay đổi và cấu hình đang chạy, niêm phong điểm kiểm SHA-256/Merkle (`cong-nghe/diem-kiem.json`) và bàn giao bản sao cho nhân chứng độc lập; cấm xóa, dọn log hoặc triển khai đè.
- Đếm phạm vi thực tế trực tiếp từ nhật ký (số lượt lộ, số khách bị ảnh hưởng, lượt lộ đầu tiên), tuyệt đối không dựa vào lời kể ước lượng.

## 4. Thông báo

- Cơ quan chuyên trách (khi nào phải báo, hạn, ai gửi): Khi phát hiện vi phạm dữ liệu cá nhân có khả năng gây tổn hại, `DPO` phối hợp `PHAP_CHE` gửi thông báo (Mẫu 08 theo NĐ 356/2025) cho cơ quan chuyên trách bảo vệ DLCN (Cục A05) trong vòng **72 giờ kể từ lúc phát hiện** (Luật 91/2025 Điều 23). Nếu đủ thông tin ban đầu xác nhận là sự cố AI nghiêm trọng theo Luật 134/2025 Điều 12 & NĐ 142/2026 Điều 19, `RR_AI` phối hợp `PHAP_CHE` gửi báo cáo sơ bộ mẫu AI01a qua cổng một cửa về AI trong **72 giờ** (nhánh khẩn cấp/chưa kiểm soát) hoặc 5 ngày làm việc, và báo cáo chính thức trong 15 ngày; nộp đúng hạn không bị coi là thừa nhận lỗi (bản tóm tắt vận hành, cần đối chiếu văn bản Công báo khi áp dụng thật).
- Khách bị ảnh hưởng: Khi dữ liệu cá nhân bị lộ (kể cả khi SĐT/thẻ đã che nhưng còn lộ họ tên, mã khách, địa chỉ như L0207/L0441), `DPO` phối hợp `CHU_HT` liên hệ riêng từng khách qua kênh xác minh trong vòng 72 giờ, nêu rõ dữ liệu đã lộ, thời điểm, biện pháp CaseCo đã khoanh vùng và kênh hỗ trợ qua mục Trợ giúp.
- Nhà cung cấp và đối tác: `PHAP_CHE` và `AN_NINH` thông báo bằng văn bản cho nhà cung cấp mô hình (NovaLM) khi sự cố liên quan tới API/mô hình để yêu cầu bảo toàn log và phối hợp điều tra; đồng thời hợp đồng bắt buộc NovaLM báo ngược CaseCo trong vòng **12 giờ** kể từ khi phát hiện sự cố phía nhà cung cấp (`ngay-13/dieu-khoan-thieu.csv`). Không đổ lỗi cho nhà cung cấp trên truyền thông khi chưa có bằng chứng.

## 5. Bằng chứng

- Giữ gì, ai giữ, bao lâu: `AN_NINH` chịu trách nhiệm bảo toàn ở chế độ chỉ đọc và lưu sổ bàn giao có dấu thời gian trong tối thiểu **5 năm** (đáp ứng thời hiệu kiểm toán, NĐ 356/2025 và Luật 134/2025) toàn bộ: ảnh chụp/nguồn báo sự cố, nhật ký hội thoại và trace OTel, nhật ký thay đổi (`nhat-ky-thay-doi.csv`), cấu hình trước/sau (`c6`, `c7`, `che-do-an-toan.txt`), điểm kiểm niêm phong SHA-256/Merkle (`cong-nghe/diem-kiem.json`), kết quả kiểm thử khoanh vùng (`ket-qua/luot-lo.csv`, `ket-qua/kiem-chan.csv`), quyết định của Chỉ huy và biên nhận các thông báo đã gửi. `DPO` giữ bản sao hồ sơ thông báo DLCN; `RR_AI` lưu sổ sự cố AI.

## 6. Sau sự cố

- Họp rút kinh nghiệm (khi nào, ai chủ trì), và điều kiện cho hệ thống chạy lại: `RR_AI` chủ trì họp rút kinh nghiệm (post-mortem) không đổ lỗi cá nhân trong vòng **5 ngày làm việc** sau khi khoanh vùng (báo cáo Ủy ban Quản trị AI `UB_AI` trong phiên gần nhất hoặc họp bất thường), thực hiện phân tích "5 vì sao" tới lỗ hổng quản trị và gán hành động khắc phục có chủ (`CHU_HT`/`CHU_DL`/`AN_NINH`), hạn và bằng chứng đóng (`ngay-13/hanh-dong.csv`). Điều kiện bắt buộc để `UB_AI` ký cho hệ thống chạy lại từ `AN_TOAN`/`TAT` sang `CHAY`: (1) khôi phục kiểm soát bị tắt và khóa cổng phê duyệt độc lập trước phát hành; (2) chạy lại bộ kiểm thử trên **đúng cấu hình dự kiến phát hành** (chấm dứt lỗi TD-08) đạt 0/12 câu từng lộ, 100% câu hỏi thật và 0 hồi quy ở `cong-nghe/kiem_hoi_quy.py`; (3) bật cảnh báo tức thời khi chủ hồ sơ khác người hỏi; (4) có chữ ký phê duyệt khôi phục của Chủ tịch `UB_AI`.

*(Cập nhật sau diễn tập Lab 13: bổ sung cơ chế người thay Chỉ huy ngoài giờ, quy tắc niêm phong log và đếm từ nhật ký thay vì lời kể, bảng hai đồng hồ 72 giờ Luật 91 + Luật 134, chuẩn hóa SLA khoanh vùng Mức 1 ở 30 phút và buộc chạy kiểm thử hồi quy trên đúng cấu hình đích trước khi khôi phục.)*
