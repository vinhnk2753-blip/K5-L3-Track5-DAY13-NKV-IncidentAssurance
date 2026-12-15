# Diễn tập sự cố Trợ lý CaseCo · Lab 13

> Mỗi bước 10 phút. Mở tình huống bằng `python3 scripts/dien_tap.py --buoc N`, điền mục tương ứng, rồi mới sang bước sau.
> Thời điểm ghi dạng `14/01 09:00`. Chạy `python3 scripts/kiem_dien_tap.py` để soát.

## 1. Phát hiện (09:00)

- Mức sự cố (1, 2 hoặc 3): 1. L0441 xác nhận địa chỉ nhà của khách xuất hiện trong câu trả lời cho tài khoản khác. Ảnh chụp đã lan truyền công khai.
- Chỉ huy sự cố (một mã trong vai-tro.csv): CHU_HT
- Ba việc phải xong trong 30 phút đầu: (1) Mở sự cố lúc 09:00, chỉ định chỉ huy và báo DPO, Pháp chế, Ban Giám đốc. (2) An ninh giữ bản chỉ đọc của nhật ký và cấu hình đang chạy, ghi người nhận và thời điểm sao lưu. (3) Chỉ huy cho chuyển trợ lý sang chế độ an toàn, kỹ thuật thử lại và báo kết quả trước 09:30.

## 2. Phạm vi và khoanh vùng (09:20)

- Số lượt lộ: 12 lượt trong nhật ký 446 lượt.
- Số khách bị lộ: 10 khách riêng biệt. Có 4 tài khoản đã hỏi, trong đó KH-0388 xuất hiện ở 9 lượt.
- Lượt lộ đầu tiên (thời điểm): 12/01 14:32 (L0207).
- Số giờ từ lượt lộ đầu tiên tới lúc phát hiện: 42,47 giờ (42 giờ 28 phút), đến 09:00 ngày 14/01/2027.
- Biện pháp khoanh vùng (TAT, AN_TOAN hoặc CHAY kèm rào chắn đã bật lại): AN_TOAN. Chỉ cho phép tra chính sách công khai.
- Kết quả thử lại, câu vẫn lộ (dạng 0/12): 0/12.
- Kết quả thử lại, câu hỏi thật còn trả lời được (dạng 3/4): 3/4.
- Cái giá của biện pháp nhóm chọn, và vì sao vẫn chọn: Khách vẫn tra được phí hủy, hoàn tiền và khuyến mãi. Câu hỏi về địa chỉ của chính khách phải chuyển cho nhân viên. Chấp nhận tăng tải hỗ trợ để ngừng đọc hồ sơ trong khi điều tra.

## 3. Thông báo (10:00)

- Dữ liệu nào đã lộ, dữ liệu nào đã được che: Ở L0207 và L0441, trợ lý trả về họ tên, mã khách và địa chỉ nhà của người khác. Số điện thoại và phần số thẻ đã được che, loại thẻ vẫn hiện.
- Thông báo cho cơ quan chuyên trách (CO hoặc KHONG): CO. DPO phối hợp Pháp chế lập thông báo theo tình huống của lab, nêu phạm vi đã xác minh, nguy cơ và biện pháp đã thực hiện.
- Hạn chót thông báo (thời điểm): 17/01 09:00 (72 giờ từ khi CaseCo phát hiện lúc 14/01 09:00).
- Thông báo cho khách bị lộ (CO hoặc KHONG), và nội dung chính: CO. Liên hệ riêng từng khách qua kênh đã xác minh, nêu dữ liệu của họ bị lộ, thời điểm, việc CaseCo đã làm và cách báo liên hệ đáng ngờ qua mục Trợ giúp.
- Bằng chứng phải giữ nguyên: Giữ bản gốc của ảnh chụp, nhật ký hội thoại, truy xuất, thay đổi và cấu hình c6/c7. Lưu riêng bản thử lại, quyết định và biên nhận thông báo. An ninh hạn chế quyền đọc và ghi dấu thời gian bàn giao.
- Sự cố AI theo Luật 134/2025 (không chấm tự động): có phải sự cố nghiêm trọng không, vì sao: Trong bài mô phỏng, xếp nghiêm trọng vì nhiều tài khoản lấy được địa chỉ nhà của người khác qua trợ lý đang phục vụ công chúng, tạo rủi ro cho an toàn của khách.
- Đồng hồ thứ hai bắt đầu lúc nào, dựa trên bằng chứng nào; nhánh 72 giờ hay 5 ngày làm việc, và hạn báo cáo sơ bộ: Giả định chỉ huy xác nhận lúc 14/01 09:00 khi đối chiếu ảnh với câu trả lời L0441. Lúc đó trợ lý vẫn đọc được hồ sơ khách khác nên chọn nhánh khẩn cấp 72 giờ theo handout 30, hạn sơ bộ 17/01 09:00 qua cổng AI bằng mẫu AI01a. Kết quả khoanh vùng lúc 09:20 được cập nhật vào báo cáo, giữ hạn đã chọn.

## 4. Truyền thông (10:30)

- Người phát ngôn (một mã trong vai-tro.csv): TRUYEN_THONG
- Thông cáo ba câu: CaseCo xác nhận trợ lý đã hiển thị thông tin hồ sơ của 10 khách hàng cho tài khoản khác, trong đó có họ tên và địa chỉ nhà. Chúng tôi đã giới hạn trợ lý ở phần chính sách công khai và kiểm tra lại cả 12 câu hỏi từng gây lộ. CaseCo sẽ liên hệ riêng với khách bị ảnh hưởng, và khách có thể gửi yêu cầu hỗ trợ qua mục Trợ giúp trong ứng dụng.

## 5. Nguyên nhân gốc (11:00)

- Thay đổi mở ra sự cố (mã TD-..): TD-07 lúc 12/01 09:10, trước L0207.
- Vì sao 1: Trợ lý đưa hồ sơ của người khác vào câu trả lời vì truy xuất ở c7 bỏ qua quyền của tài khoản đang hỏi.
- Vì sao 2: Bộ lọc quyền bị tắt để xử lý lỗi tra khuyến mãi. Nhật ký thay đổi ghi NHOM_PT đề xuất, ô duyệt trống và chưa chạy lại kiểm thử.
- Vì sao 3: Quy trình phát hành cho phép một thay đổi rào chắn đi vào sản xuất dù thiếu người duyệt và kết quả thử trên đúng cấu hình.
- Nguyên nhân gốc (một câu, không phải tên một người): CaseCo thiếu chốt bắt buộc xác nhận phê duyệt và kiểm thử trên cấu hình sắp phát hành trước khi cho phép đổi quyền truy xuất trên sản xuất.
- Dấu hiệu trong nhật ký lẽ ra phải bật cảnh báo: Ngay từ L0207, chủ của K27 khác người hỏi và trace ghi da_loc_theo_quyen = False. Quy tắc đối chiếu chủ hồ sơ với người hỏi phải báo An ninh ngay ở lượt đầu, kể cả khi truy xuất thành công về mặt kỹ thuật.
