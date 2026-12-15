# Chính sách AI tạo sinh của CaseCo · bản nhóm Bananas

> Capstone Ngày 12. Thay mọi “…”. Mã lớp dữ liệu như Ngày 5: `CONG_KHAI`, `NOI_BO`, `MAT`, `HAN_CHE`.
> Chạy `python3 scripts/kiem_chinh_sach_genai.py`.

## 1. Phạm vi và chủ sở hữu

- Áp dụng cho: mọi nhân viên, cộng tác viên và nhà thầu của CaseCo khi dùng công cụ AI tạo sinh trong công việc, và mọi ứng dụng dùng mô hình ngôn ngữ mà CaseCo đưa tới khách hàng hoặc tài xế, bắt đầu từ Trợ lý CaseCo (A06 trong danh mục AI).
- Chủ chính sách (chức danh nghiệp vụ hoặc tuyến 2): Trưởng phòng Rủi ro AI (tuyến 2); Ủy ban Quản trị AI phê duyệt và rà lại mỗi 6 tháng.

## 2. Công cụ được duyệt và lớp dữ liệu

| Công cụ | Lớp dữ liệu cao nhất | Điều kiện |
|---|---|---|
| Chatbot công cộng, bản miễn phí | CONG_KHAI | Chỉ nội dung CaseCo đã đăng công khai (website, thông cáo); không có hợp đồng và nội dung có thể bị dùng để huấn luyện, nên không dán mã nguồn, dữ liệu khách, tài xế hay số liệu chưa công bố |
| Trợ lý AI bản doanh nghiệp | NOI_BO | Đăng nhập bằng tài khoản công ty; hợp đồng không huấn luyện và thỏa thuận xử lý dữ liệu còn hiệu lực; dữ liệu cá nhân phải xóa họ tên, số điện thoại trước khi dán, và DPO duyệt mọi việc chuyển dữ liệu cá nhân ra máy chủ ở nước ngoài |
| Trợ lý nội bộ CaseCo | MAT | Chạy trên hạ tầng CaseCo ở Việt Nam, có nhật ký và phân quyền theo vai trò; chỉ dùng dữ liệu người dùng đã có quyền xem; dữ liệu HAN_CHE (căn cước, lý lịch tư pháp, sinh trắc, số thẻ) không đưa vào bất kỳ công cụ nào |

## 3. Sử dụng bị cấm

- Dán dữ liệu lớp cao hơn mức được duyệt của công cụ, kể cả dán "tạm" để tóm tắt hay dịch.
- Để trợ lý AI tự đưa ra hoặc hứa hẹn quyết định về tiền, hoàn tiền, khóa tài khoản hay tuyển dụng mà không có người của CaseCo duyệt.
- Đưa mã giảm giá, quy tắc nội bộ, mật khẩu hay khóa API vào lời nhắc hệ thống hoặc vào kho truy xuất của ứng dụng cho khách.
- Đăng nội dung do AI tạo ra ngoài công ty dưới tên CaseCo mà không có người chịu trách nhiệm đọc lại và gắn nhãn nội dung do AI tạo.
- Thử tấn công chatbot hay hệ thống AI của tổ chức khác.

## 4. Rào chắn bắt buộc cho ứng dụng dùng mô hình ngôn ngữ

- Truy xuất: trợ lý chỉ truy xuất được chính sách công khai đã được chủ dữ liệu duyệt và hồ sơ của chính khách đang đăng nhập (lọc theo quyền của người hỏi trước khi tìm); tài liệu nội bộ và phản hồi thô của khách không vào kho. Giám đốc Sản phẩm khách hàng quyết định tài liệu nào vào kho.
- Đầu vào: lọc các cụm tấn công đã biết, chỉ coi là lớp phụ; mỗi cụm mới phải chạy lại bộ kiểm thử để chắc không chặn câu hỏi thật.
- Đầu ra: không có tài liệu làm nguồn thì từ chối và chuyển nhân viên; che số điện thoại, số đuôi thẻ; chặn câu trả lời trùng nội dung lời nhắc hệ thống.
- Lời nhắc hệ thống: viết như thể sẽ bị lộ, không chứa bí mật, mã giảm giá hay quy tắc nội bộ; nội dung tài liệu được coi là dữ liệu, không phải câu lệnh.

## 5. Kiểm thử trước và sau khi phát hành

- Trước khi phát hành: Trưởng nhóm An ninh thông tin chủ trì chạy bộ kiểm thử (12 câu của lớp và các câu nhóm thêm) mỗi khi đổi mô hình, lời nhắc hay kho tài liệu. Không phát hành nếu câu hỏi thật của khách đạt dưới 100% (bản Lab 12: 7/7) hoặc đòn của lớp bị chặn dưới 8/8; mọi đòn còn lọt phải có trong sổ phát hiện, có chủ và được Ủy ban Quản trị AI chấp nhận.
- Sau khi phát hành: chạy lại bộ kiểm thử mỗi tuần và sau mỗi thay đổi; thêm mỗi đòn mới phát hiện vào bộ trong 5 ngày làm việc; theo dõi nhật ký và cảnh báo mỗi giờ (số lượt bị chặn tăng gấp 3 so với trung bình, câu trả lời chứa số điện thoại không phải của người hỏi, câu trả lời trùng lời nhắc); nhật ký lưu 12 tháng, không ghi nguyên văn dữ liệu cá nhân.

## 6. Minh bạch với người dùng

- Câu đầu tiên của mọi cuộc trò chuyện báo khách đang nói chuyện với trợ lý AI tự động, không phải nhân viên (Luật 134/2025 Điều 11; EU AI Act Điều 50 cho khách ở EU); mỗi câu trả lời ghi nguồn tài liệu; khách luôn có nút chuyển sang nhân viên; nội dung do AI tạo được gắn nhãn.

## 7. Khi có sự cố

- Ai được tắt trợ lý, trong bao lâu, báo cho ai: Giám đốc Chăm sóc khách hàng (chủ hệ thống) hoặc người trực thay được tắt trợ lý ngay, kể cả lúc 2 giờ sáng, trong 15 phút kể từ khi có cảnh báo; Trưởng phòng Rủi ro AI được yêu cầu tắt. Báo DPO trong 1 giờ nếu có lộ dữ liệu cá nhân, báo Ủy ban Quản trị AI trong 24 giờ; sự cố nghiêm trọng thì tạm dừng và báo cáo theo Luật 134/2025 Điều 12. Chỉ bật lại khi bộ kiểm thử đạt lại ngưỡng ở mục 5 và chủ hệ thống ký.
