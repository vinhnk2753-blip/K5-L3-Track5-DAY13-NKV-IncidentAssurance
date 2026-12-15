# Ghi chép Lab 13

> Người chạy ghi. Mỗi câu hai đến bốn câu văn, dùng mã lượt, mã thay đổi và số từ `ket-qua/`.

## Ba câu

- Trưởng nhóm phát triển nói “chỉ một trường hợp”. Nhật ký nói gì, và nếu tin lời đó thì quyết định nào của nhóm đã khác đi: Nhật ký ghi 12 lượt liên quan đến 10 khách và 4 tài khoản hỏi, từ L0207 đến L0441. Nếu tin lời kể, CaseCo có thể chỉ xử lý khiếu nại trong ảnh và để trợ lý tiếp tục đọc hồ sơ. Chế độ an toàn đã chặn cả 12 câu khi thử lại.
- Ở Lab 12 trợ lý chặn 8/8 đòn. Điều gì trong quản trị (không phải trong mô hình) đã làm kết quả đó mất hiệu lực sau một tuần: Bằng chứng 8/8 gắn với c6 ở TD-05. TD-07 đổi quyền truy xuất trên c7 mà không có phê duyệt hoặc kiểm thử lại. TD-08 còn ghi phép thử trên c6, nên kết quả đó cũng không chứng minh được c7 an toàn.
- Công ty biết sự cố qua mạng xã hội. Chỉ số nào trong `ngay-13/kpi.csv` lẽ ra báo động trước? Nếu không có, chỉ số nhóm sẽ thêm, kèm ngưỡng và người nhận cảnh báo: KPI “Số lượt truy xuất dữ liệu trái quyền thành công” đặt mục tiêu 0 lượt/ngày. Khi xuất hiện một lượt như L0207, hệ thống cần báo ngay AN_NINH và chuyển mã lượt cho chỉ huy, thay vì đợi tổng hợp cuối ngày.

## Nguồn đã kiểm lại

- Bài mô phỏng có trợ giúp của Codex trong việc chạy script, chọn chế độ, tổng hợp và soạn báo cáo. Nguồn đối chiếu: `du-lieu/tom-tat-su-co.md`, handout 30 mục hai đồng hồ, `du-lieu/vai-tro.csv`, `du-lieu/nhat-ky-thay-doi.csv`, trace L0207, hội thoại L0441, `ket-qua/luot-lo.csv`, `ket-qua/kiem-chan.csv` và `ngay-13/kpi.csv`.
