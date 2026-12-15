# Slide Bảo vệ Capstone · Framework Quản trị Dữ liệu & AI CaseCo (7 phút · 8 slide)

> Người trình bày: **Nguyễn Khánh Vinh (@vinhnk2753-blip · MSSV: 2A202603390)** (bài làm cá nhân · Track 5 · Ngày 13)  
> Thời lượng: 7 phút trình bày + 4 phút hỏi đáp. Mọi số liệu đều đối chiếu trực tiếp với file trong repo.

---

## Slide 1 · Sự cố 1 phút: Trợ lý CaseCo (tháng 1/2027) đã dạy gì? *(0:00–1:00)*

- **Chuyện gì xảy ra:** Thay đổi `TD-07` (`12/01 09:10`) tắt rào chắn `truy_xuat_theo_quyen` mà không có người duyệt và không chạy lại kiểm thử; `TD-08` lại chạy kiểm thử trên cấu hình cũ `c6`. Hậu quả: **12 lượt lộ / 10 khách hàng** từ `L0207` (`12/01 14:32`) tới `L0441` (`14/01 08:15`), mất **42,47 giờ** mới biết qua mạng xã hội.
- **Khoanh vùng đã chứng minh:** Chuyển `ngay-13/che-do-an-toan.txt` sang `AN_TOAN` đưa lượt lộ từ `12/12` xuống **`0/12`** và giữ **`3/4`** câu hỏi thật (`ket-qua/kiem-chan.md`).
- **Framework của chúng tôi lẽ ra bắt được ở 3 điểm chặn:**
  1. **Cổng phê duyệt + cửa kiểm hồi quy** (`cong-nghe/kiem_hoi_quy.py`): 5 câu hồi quy `A01–A05` chặn ngay `TD-07` trước khi lên sản xuất.
  2. **Cảnh báo tức thời** (`ngay-13/kpi.csv`): KPI `Số lượt truy xuất dữ liệu trái quyền thành công = 0 lượt/ngày` báo `AN_NINH` ngay tại `L0207` thay vì đợi 42,47 giờ.
  3. **Kiểm soát phân lớp dữ liệu & kho che phiên** (`cong-nghe/kho_phien.py`): không đưa hồ sơ `HAN_CHE` vào RAG khi thiếu phân quyền cứng và che PII trước khi gửi NovaLM.

---

## Slide 2 · Hiện trạng & Rủi ro AI của CaseCo *(1:00–2:00)*

- **Danh mục AI (`capstone/khung-ai/danh-muc-ai.csv`):** **7 hệ thống AI** (loại 4 quy tắc cứng), gồm **4 hệ thống tác động cao (`CAP_3`)**:
  - `A05` Phát hiện gian lận · `A08` SafeScore · `A10` DriverFast · `A11` FaceCheck.
  - `A06` Trợ lý CaseCo: `CAP_2` (`MINH_BACH` theo EU AI Act Điều 50; `TRUNG_BINH` theo VN NĐ 142/2026 Điều 9).
- **Lệch chuẩn 2 luật (`capstone/khung-ai/xep-loai-rui-ro.csv`):** `A05, A08, A10` ở mức `THAP` theo QĐ 33/2026 (VN) nhưng ở bậc **`CAO`** theo EU AI Act Phụ lục III điểm 4 khi mở thị trường Ba Lan → CaseCo nâng nội bộ lên `CAP_3` để tuân thủ chuẩn cao hơn.
- **Mức trưởng thành hiện tại:** **Mức 2/5** (`capstone/van-hanh/lo-trinh.md`) — đã có Charter, 100% catalog 7 bảng cốt lõi, 13 quy tắc DQ và kiểm định DriverFast v2 (`DI 0,91–0,99`), nhưng sự cố `TD-07` chứng minh quy trình chưa được khóa thành chốt bắt buộc toàn công ty.

---

## Slide 3 · Framework Quản trị — Bộ máy & 5 trường mỗi khối *(2:00–3:00)*

| Khối | Quyết định | Ai quyết (`A`) | Control chính | Bằng chứng | Chỉ số (`kpi.csv`) |
|---|---|---|---|---|---|
| Dữ liệu | Sở hữu, phân lớp 4 lớp, chất lượng, lưu giữ | `CHU_DL` / Owner nghiệp vụ / `DPO` | 13 quy tắc SQLite, RBAC+ABAC, lịch lưu giữ 5 sàn luật | `charter-v0.md` Ngày 2–6 | 100% catalog; ≥ 99,5% quy tắc CDE |
| Phân loại & Rủi ro AI | Tiếp nhận, xếp cấp `CAP_1..3`, đánh giá tác động | `UB_AI` (CRO chủ trì), `RR_AI`, `PHAP_CHE` | Quy tắc phân cấp, 3 mục cấm riêng, AIIA & DPIA | `danh-muc-ai.csv`, `xep-loai-rui-ro.csv` | 100% `CAP_3` có `EV-KD` & `EV-AIIA` |
| Vòng đời & GenAI | Duyệt cổng `G1–G5`, phát hành, dừng mô hình | `CHU_HT`, `RR_AI`, `Nhóm Kiểm định` (báo `CRO`), `UB_AI` | 5 cổng `G1–G5`, 5 rào chắn, kiểm hồi quy `kiem_hoi_quy.py` | `nhat-ky-thay-doi.csv`, `cau-tan-cong.json` | `DI ≥ 0,80`; 100% thay đổi duyệt trước |
| Sự cố & Bên thứ ba | Khoanh vùng, thông báo 72h, ký hợp đồng AI | `CHU_HT` (chỉ huy), `DPO`, `PHAP_CHE`, `AN_NINH` | Sổ tay 1 trang, niêm phong Merkle, 7 điều khoản AI | `so-tay-su-co.md`, `diem-kiem.json`, `novalm-mlbom.json` | 100% Mức 1 ≤ 30′; 100% HĐ đủ 7 điều khoản |

- **Nguyên tắc không đổi:** Tuyến 1 (`CHU_HT`, `CHU_DL`) sở hữu rủi ro; Tuyến 2 (`RR_AI`, Kiểm định báo `CRO`, `DPO`, `PHAP_CHE`) thách thức độc lập; `NHOM_PT`, Data Engineering, IT và NovaLM **không** làm owner hay chỉ huy sự cố.

---

## Slide 4 · Kiểm soát Kỹ thuật Bảo đảm đã xây dựng *(3:00–4:00)*

- **Bộ 5 công cụ bảo đảm (`cong-nghe/`, tự chấm 10/10):**
  1. **Quét PII (`quet_pii.py`):** 36 câu nhãn cho thấy `an_pii` bỏ sót hoàn toàn `HO_TEN`, `DIA_CHI`, `SO_THE` (`R = 0,000`) → giải thích vì sao `L0207/L0441` vẫn phải báo 72 giờ.
  2. **Kho che theo phiên (`kho_phien.py`):** Che trước khi gửi NovaLM, cách ly hoàn toàn giữa các phiên và xóa khi đóng phiên.
  3. **Bộ kiểm hồi quy 15 câu (`kiem_hoi_quy.py`):** Chặn 5 câu hồi quy `A01–A05` ở `c6 → c7` và phát hiện lỗ hổng còn mở `A11` (`LLM07`).
  4. **Niêm phong nhật ký Merkle (`niem_phong.py`):** `diem-kiem.json` (447 dòng, RFC 9162) phát hiện ngay cắt cụt còn 446 dòng và sửa `L0207`.
  5. **ML-BOM NovaLM (`novalm-mlbom.json`):** Độ đầy đủ mới đạt **40,0/100** (5 trường trọng yếu `KHONG_RO` chiếm 60 điểm) → chứng cứ trực tiếp buộc bổ sung 7 điều khoản hợp đồng.

---

## Slide 5 · Năm ưu tiên trong Lộ trình 12 tháng (Mức 2 → Mức 3) *(4:00–5:00)*

| # | Ưu tiên (từ `capstone/van-hanh/lo-trinh.csv`) | Chủ (`A`) | Hạn | Kết quả đo được |
|---:|---|---|---|---|
| 1 | Khóa cổng phê duyệt thay đổi, bật lại `truy_xuat_theo_quyen` & cửa kiểm 15 câu trước khi chạy lại Trợ lý | `CHU_HT` | Q1/2027 (31/03) | 100% thay đổi duyệt trước; 0/12 câu lộ; 0 hồi quy |
| 2 | Cảnh báo tức thời truy xuất trái quyền + niêm phong log Merkle hằng ngày | `AN_NINH` | Q1/2027 (31/03) | 100% lượt kiểu `L0207` báo trong 60 giây |
| 3 | Ký phụ lục 7 điều khoản NovaLM (báo sự cố 12h, cấm huấn luyện) & nâng ML-BOM | `PHAP_CHE` | Q2/2027 (30/06) | 100% hợp đồng AI đủ 7 điều khoản; ML-BOM ≥ 80/100 |
| 4 | Nhãn minh bạch 100% cho `A06` & nộp hồ sơ ĐGTĐ chuyển dữ liệu nước ngoài Mẫu 09 | `DPO` | Q2/2027 (30/06) | 100% màn hình `A06` gắn nhãn; nộp đủ hồ sơ trong 60 ngày |
| 5 | Hoàn tất AIIA & kiểm định độc lập `EV-KD` cho 4/4 hệ thống `CAP_3` (A05, A08, A10, A11) | `RR_AI` | Q3/2027 (30/09) | 4/4 hệ thống `CAP_3` được `UB_AI` duyệt trước hạn EU 12/2027 |

- **3 việc chủ động KHÔNG làm năm 1 (`lo-trinh.md`):** (1) chưa xin chứng nhận ISO/IEC 42001 chính thức; (2) chưa tự huấn luyện/host LLM nội bộ; (3) chưa bỏ cơ chế `TRONG_VONG` (người duyệt cuối) ở DriverFast & SafeScore.

---

## Slide 6 · Chi phí Năm đầu & 10 Chỉ số Đo tiến độ *(5:00–6:00)*

- **Nguồn lực năm 1 (minh bạch phần đã ước tính và phần chưa có báo giá):**
  - *Nhân lực nội bộ:* tái phân bổ ~0,5–1 FTE chuyên trách kiểm định/Rủi ro AI (`CRO`) + giờ công định kỳ của `DPO`, `PHAP_CHE`, `AN_NINH`, `CHU_HT` và 2 buổi diễn tập toàn tuyến (Q4).
  - *Ngân sách ngoài:* tư vấn pháp lý đối chiếu Công báo (Luật 91/2025, Luật 134/2025, EU AI Act), đàm phán phụ lục hợp đồng và hạ tầng cảnh báo/lưu log chỉ đọc 5 năm — đề xuất trích từ **ngân sách Quản trị Rủi ro & Tuân thủ** và **ngân sách Công nghệ vận hành**.
  - *Giới hạn nói thật:* **chưa có báo giá chi tiết bằng VND** từ nhà cung cấp hạ tầng/tư vấn luật; `RR_AI` phối hợp `CFO` lập dự toán chính thức trình `UB_AI` trước **15/02/2027**.
- **Đo tiến độ bằng 10 KPI đủ 5 nhóm (`capstone/van-hanh/kpi.csv`):**
  - `SU_CO`: 100% thay đổi duyệt trước · `0 lượt/ngày` truy xuất trái quyền · 100% Mức 1 khoanh vùng ≤ 30′.
  - `DU_LIEU` & `AI`: 100% catalog · ≥ 99,5% quy tắc CDE · 100% `CAP_3` có `EV-KD/AIIA` · `DI ≥ 0,80` · 0 hồi quy tấn công.
  - `BEN_THU_BA` & `CON_NGUOI`: 100% hợp đồng đủ 7 điều khoản · ≥ 95% nhân sự hoàn thành diễn tập & tập huấn GenAI.

---

## Slide 7 · Quyết định cần Hội đồng quản trị ký hôm nay *(6:00–7:00)*

> **Đề nghị Chủ tịch Hội đồng quản trị và Ban Giám đốc ký phê duyệt ngay ngày 14/01/2027:**
>
> 1. **Ban hành chính thức** Charter v0 (đã cập nhật mục Ngày 13) và Sổ tay sự cố v1 (`capstone/van-hanh/so-tay-su-co.md`), đồng thời **đóng băng mọi thay đổi sản xuất** của Trợ lý CaseCo cho tới khi hoàn tất 3 hành động khắc phục Q1 (`ngay-13/hanh-dong.csv`: khóa cổng phê duyệt, khôi phục lọc quyền + kiểm thử đúng cấu hình đích, bật cảnh báo tức thời).
> 2. **Ủy quyền `UB_AI` (CRO chủ trì)** duyệt khôi phục Trợ lý từ `AN_TOAN` sang `CHAY`, chỉ đạo `PHAP_CHE` chốt phụ lục 7 điều khoản NovaLM trước **30/06/2027**, và giao `CFO` cùng `RR_AI` trình dự toán ngân sách chi tiết trước **15/02/2027**.

---

## Slide 8 · Phụ lục: Bằng chứng Repo & Ba câu hỏi chung *(Phục vụ Hỏi đáp)*

- **Câu 1 (Trách nhiệm):** Nếu Trợ lý lộ dữ liệu lần nữa, **Giám đốc Chăm sóc khách hàng (`CHU_HT`)** chịu trách nhiệm tuyến 1 về vận hành trợ lý (và **`CHU_DL`** về dữ liệu đưa vào kho) theo `du-lieu/vai-tro.csv` & `charter-v0.md`; 3 control lẽ ra phải chặn là: cổng phê duyệt thay đổi + `kiem_hoi_quy.py`, rào chắn `truy_xuat_theo_quyen`, và cảnh báo tức thời `0 lượt/ngày`.
- **Câu 2 (Chi phí):** Tái phân bổ nhân lực tuyến 1–2 + ngân sách Quản trị Rủi ro/Pháp chế và Công nghệ vận hành; báo giá chi tiết VND hiện **chưa có** và có hạn chốt với `CFO` trước **15/02/2027**.
- **Câu 3 (Pháp lý):** Ưu tiên Q1–Q2 gắn với **Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15 (Điều 23)**, **Nghị định 356/2025/NĐ-CP** và **Luật Trí tuệ nhân tạo 134/2025/QH15 (Điều 12) / Nghị định 142/2026/NĐ-CP (Điều 9, 19)**; đã đối chiếu theo `du-lieu/tom-tat-su-co.md` và `docs/handouts/30-huong-dan-lab-13.md`, và ghi rõ giới hạn cần `PHAP_CHE` kiểm lại văn bản gốc trên Công báo trước khi áp dụng thật.
