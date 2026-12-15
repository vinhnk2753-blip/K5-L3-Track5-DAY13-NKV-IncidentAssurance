# TEAM · Track 5 · Day 13 (Bài làm cá nhân)

- **Tên nhóm / Hình thức:** Cá nhân · Nguyễn Khánh Vinh (kế thừa Charter v0 Nhóm Bananas)
- **Lớp:** K5-L3-Track5 (AI20K)
- **Nhóm / Bạn đọc chéo gói bảo đảm của chúng tôi:** Cá nhân tự soát

## Thành viên

Trên fork công khai, có thể chỉ giữ tên GitHub và ẩn họ tên, MSSV nếu cần. Ghi phần việc ở Lab 13 và capstone vào cột Phân công.

| STT | Tên GitHub | Họ và tên | MSSV | Phân công |
|---:|---|---|---|---|
| 1 | @vinhnk2753-blip | Nguyễn Khánh Vinh | 2A202603390 | Toàn bộ Chu trình 1–3, Lab 13, Capstone gói vận hành & bảo vệ, 5 bài Công nghệ bảo đảm (A–E) |

## Vai trong ba chu trình và Lab 13

Vai đổi sau mỗi chu trình khi làm nhóm; với bài làm cá nhân, học viên kiêm nhiệm cả ba vai: **Người gõ**, **Người đọc**, **Người chạy**.

| Phần | Người gõ | Người đọc | Người chạy |
|---|---|---|---|
| Chu trình 1 · Phân loại sự cố | @vinhnk2753-blip | @vinhnk2753-blip | @vinhnk2753-blip |
| Chu trình 2 · Hợp đồng nhà cung cấp | @vinhnk2753-blip | @vinhnk2753-blip | @vinhnk2753-blip |
| Chu trình 3 · Ba chỉ số (trước buổi) | @vinhnk2753-blip | @vinhnk2753-blip | @vinhnk2753-blip |
| Lab 13 | @vinhnk2753-blip | @vinhnk2753-blip | @vinhnk2753-blip |

## Vai trong diễn tập sự cố (Lab 13)

Trong bài làm cá nhân, học viên thực hiện lần lượt góc nhìn của đủ năm vai theo `du-lieu/vai-tro.csv`.

| Vai | Việc trong diễn tập | Ai |
|---|---|---|
| Chỉ huy sự cố | Ra quyết định cuối ở mỗi bước, giữ giờ (`CHU_HT`) | @vinhnk2753-blip |
| DPO | Dữ liệu cá nhân, nghĩa vụ thông báo, hạn 72 giờ (`DPO`) | @vinhnk2753-blip |
| Kỹ thuật | Chạy script, đọc nhật ký, thử biện pháp khoanh vùng (`AN_NINH` / `NHOM_PT`) | @vinhnk2753-blip |
| Pháp chế | Hợp đồng nhà cung cấp, rà soát mọi câu gửi ra ngoài (`PHAP_CHE`) | @vinhnk2753-blip |
| Truyền thông | Viết thông cáo, là người phát ngôn duy nhất (`TRUYEN_THONG`) | @vinhnk2753-blip |

## Vai trong bảo vệ capstone

Bài trình bày 7 phút (`capstone/bao-ve/slide-bao-ve.md`).

| Phần | Thời lượng | Ai nói |
|---|---|---|
| Sự cố hôm nay đã dạy gì | 1 phút | @vinhnk2753-blip |
| Hiện trạng và rủi ro của CaseCo | 1 phút | @vinhnk2753-blip |
| Framework: vai trò, chính sách, kiểm soát | 2 phút | @vinhnk2753-blip |
| Năm ưu tiên | 1 phút | @vinhnk2753-blip |
| Chi phí và chỉ số | 1 phút | @vinhnk2753-blip |
| Quyết định cần lãnh đạo ký | 1 phút | @vinhnk2753-blip |
| Ghi câu hỏi của hội đồng vào `bao-ve.md` | trong lúc hỏi đáp | @vinhnk2753-blip |

## INDIVIDUAL

### @vinhnk2753-blip

- Việc đã làm: Hoàn thiện toàn bộ bài Lab 13 (3 chu trình, diễn tập 5 bước, khoanh vùng chế độ `AN_TOAN` đạt 0/12 lượt lộ), gói vận hành và bảo vệ capstone (`so-tay-su-co.md`, `kpi.csv`, `lo-trinh.csv`, `lo-trinh.md`, mục `Bảo đảm và sự cố` của `charter-v0.md`, `chinh-sach-genai.md`, `bao-ve.md`, `slide-bao-ve.md`) và đủ 5 bài Công nghệ bảo đảm A–E (tự chấm 10/10 kèm phân tích ở `ngay-13/cong-nghe.csv`).
- Điều học được: Kiểm soát kỹ thuật như rào chắn mô hình hay `an_pii` chỉ hiệu quả khi đi kèm kỷ luật quản trị: khóa cổng phê duyệt và kiểm thử hồi quy trên đúng cấu hình đích, đếm phạm vi từ nhật ký thay vì lời kể, niêm phong bằng chứng ngay trong 30 phút đầu và dùng ML-BOM để chỉ ra lỗ hổng hợp đồng với nhà cung cấp AI.
