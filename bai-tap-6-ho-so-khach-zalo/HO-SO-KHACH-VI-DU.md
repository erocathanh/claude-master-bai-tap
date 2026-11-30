# MẪU ĐỂ XEM, KHÔNG NỘP LẠI — HỒ SƠ KHÁCH HÀNG 9 Ô TỪ TIN NHẮN ZALO

> **Lưu ý quan trọng:** Đây là **BẢN MẪU ĐỂ XEM** dùng dữ liệu giả định hoàn toàn (nhân vật, doanh nghiệp và hội thoại đều giả). **KHÔNG nộp lại tệp này.** Bạn hãy chạy bộ skill trên dữ liệu của chính mình (hoặc chạy thử trên `du-lieu-mau/` rồi thay bằng dự án thật của bạn) để xuất bản của riêng bạn.

---

## Thông tin chung của doanh nghiệp mẫu

- **Chủ doanh nghiệp (giả định):** Chị Minh Khuê — chủ xưởng thiết kế và thi công nội thất căn hộ, văn phòng nhỏ (quy mô 4 người, nhận làm trọn gói theo từng dự án).
- **Nguồn dữ liệu đã đọc:** 7 hội thoại Zalo giả định trong thư mục `du-lieu-mau/hoi-thoai-zalo-mau.json`.
- **Ngày tổng hợp:** 30/11/2026.
- **Số hội thoại đã phân loại:** 7 hội thoại (3 khách đang hỏi · 1 đang chờ khách · 2 không phải khách · 1 chưa chắc).
- **Số khách hàng đã ghi nhận vào 9 ô (đếm đầu người):** 4 khách đã xác nhận (`Khách 01`, `Khách 02`, `Khách 04`, `Khách 07`).

---

## Phần 1 — Bảng phân loại 4 nhóm hội thoại Zalo

| # | Mã hội thoại / Vai khách (đã ẩn tên thật) | Nhóm phân loại | Tin cuối (tóm tắt ngắn) | Hành động tiếp theo |
|---|---|---|---|---|
| 1 | `Khách 01` (Chủ phòng khám nha khoa 6 ghế) | **Khách đang hỏi (CAO)** | 09:15: lo trễ tiến độ khai trương cơ sở mới 110m2, hỏi báo giá sơ bộ | Soạn bản nháp đồng cảm + hỏi mốc ngày khai trương (ô 05/04), chờ chị Khuê duyệt |
| 2 | `Khách 02` (Chưa nêu ngành nghề — nhóm H) | **Khách đang hỏi (CAO)** | 09:45: muốn sửa căn hộ 78m2, ngại sửa bản vẽ nhiều vòng và sợ phát sinh chi phí | Soạn bản nháp đồng cảm + hỏi nhẹ ngành nghề và vai (ô 01) để không rơi vào nhóm H |
| 3 | `Liên hệ 03` (Mục Khác) | **Chưa chắc** | 10:02: nhắn nhắc người quen và nói hôm nào rảnh hỏi thăm chuyện văn phòng | **Không mở sâu, không đoán.** Hỏi chị Khuê xác nhận rồi cập nhật danh sách bỏ qua |
| 4 | `Khách 04` (Chủ trung tâm tiếng Anh 4 phòng học) | **Đang chờ người kia** | 16:35 hôm qua: tin cuối là của chị Khuê gửi tóm tắt hai hướng thiết kế | Chờ khách phản hồi, không nhắn thúc giục; vẫn rút thẻ 9 ô từ lịch sử tin nhắn đã có |
| 5 | `Nhóm 05` (Nhóm gia đình) | **Không phải khách** | Hôm qua: bàn lịch ăn cơm cuối tuần | Không đọc sâu, không soạn trả lời; thêm vào `khong_mo` |
| 6 | `Tài khoản 06` (Ngân hàng) | **Không phải khách (thông báo)** | Hôm nay: thông báo bảo trì hệ thống | Không mở thêm; thêm vào `khong_mo` |
| 7 | `Khách 07` (Giám đốc công ty tư vấn nhân sự 12 người) | **Khách đang hỏi (TRUNG BÌNH)** | 11:08: cần cải tạo phòng họp trong 4 tuần, hỏi quy trình mất mấy vòng sửa | Soạn bản nháp trả lời ngắn số vòng sửa (2 vòng) + gợi hỏi điều họ lo nhất (ô 06) |

### Danh sách nhóm «Chưa chắc» đã hỏi chủ xác nhận

| # | Hội thoại | Vì sao chưa chắc | Chủ chốt | Cập nhật danh sách bỏ qua |
|---|---|---|---|---|
| 1 | `Liên hệ 03` (mục Khác) | Nhắn qua người quen nhưng chưa nói rõ hỏi thuê thiết kế hay chào hợp tác | Chị Khuê xác nhận: «Người quen giới thiệu khách tiềm năng, để vào danh sách theo dõi» | Đã thêm vào nhóm theo dõi để không bỏ sót lần sau |

---

## Phần 2 — Hồ sơ khách hàng 9 ô (Customer Wiki)

### 01 — Khách là ai (WHO)
- 🟢 · **Nhóm A — Chủ cơ sở dịch vụ trực tiếp mở rộng mặt bằng (2 người):**
  - `Khách 01` (30/11 09:12): «Mình mở phòng khám nha khoa 6 ghế, tháng tới chuẩn bị mở thêm cơ sở hai khoảng 110m2.»
  - `Khách 04` (29/11 16:15): «Mình đang mở trung tâm tiếng Anh nhỏ có 4 phòng học, cần làm lại quầy tiếp phụ huynh.»
- 🟢 · **Nhóm B — Giám đốc công ty dịch vụ văn phòng (1 người):**
  - `Khách 07` (30/11 11:05): «Bên mình là công ty tư vấn nhân sự 12 người, muốn cải tạo lại phòng họp và khu tiếp khách.»
- 🟢 · **Nhóm H — Chưa rõ ngành nghề (1 người — cần hỏi bổ sung ô 01):**
  - `Khách 02` (30/11 09:40): mới nêu «Mình cần sửa lại căn hộ 78m2 cuối tháng này», chưa nói ngành nghề và vai trò.

### 02 — Họ đang cố làm gì (JOBS)
- 🟢 · `Khách 01` (30/11 09:12): hoàn thiện nội thất cơ sở phòng khám thứ hai (110m2) kịp ngày khai trương tháng tới.
- 🟢 · `Khách 07` (30/11 11:05): cải tạo phòng họp và khu tiếp khách cho văn phòng 12 người gói gọn trong 4 tuần.
- 🟢 · `Khách 02` (30/11 09:40): làm mới căn hộ 78m2 gọn gàng, dễ dọn dẹp theo ngân sách cố định.

### 03 — Cái gì làm họ khó chịu (PAINS)
- 🟢 · `Khách 01` (30/11 09:15): nhà thầu trước bàn giao trễ 3 tuần làm mất thêm tiền thuê mặt bằng và suýt lỡ ngày khai trương.
- 🟢 · `Khách 02` (30/11 09:42): từng làm việc với đơn vị trước phải sửa bản vẽ đi lại tới 5 vòng mà vẫn lệch ý.

### 04 — Họ thật sự muốn đạt gì (GAINS)
- 🟢 · `Khách 07` (30/11 11:08): muốn chốt bản vẽ gọn trong ít vòng sửa để kịp tiến độ 4 tuần.
- 🟡 · *(ô mỏng — 1 thẻ xanh, cần bồi thêm)*: bảng dự toán rõ từng hạng mục và lịch bàn giao theo tuần (suy từ ghi chú dịch vụ của xưởng, cần hỏi khách xác nhận thêm).

### 05 — Cái gì làm họ bắt đầu đi tìm (TRIGGERS)
- 🟢 · `Khách 01` (30/11 09:12): vừa ký nhận bàn giao mặt bằng cơ sở thứ hai sáng nay và đã ấn định ngày khai trương.
- 🟢 · `Khách 07` (30/11 11:05): tháng sau có đoàn đối tác tới làm việc nên cần làm gọn phòng họp ngay trong 4 tuần.

### 06 — Vì sao họ chưa mua (OBJECTIONS)
- 🟢 · `Khách 04` (29/11 16:20) & `Khách 02` (30/11 09:45) *(2 đầu người)*: sợ thiết kế trên hình rất đẹp nhưng khi thi công thực tế bị phát sinh, đội chi phí so với báo giá ban đầu.

### 07 — Họ gọi vấn đề bằng từ gì (LANGUAGE — nguyên văn)
- 🟢 · `Khách 04` (29/11 16:20): «đẹp trên hình mà làm ra đội giá gấp rưỡi»
- 🟢 · `Khách 02` (30/11 09:42): «sửa đi sửa lại 5 vòng mà vẫn lệch ý»

### 08 — Họ đi qua mấy chặng trước khi quyết (BUYING JOURNEY)
- 🟢 · `Khách 07` (30/11 11:05): xem bài chia sẻ ảnh công trình hoàn thiện của xưởng trước rồi mới nhắn Zalo hỏi quy trình số vòng sửa.
- `_ô mỏng (1 thẻ) — cần bồi thêm ở các hội thoại tiếp theo_`

### 09 — Câu vàng để trích (VOICE OF CUSTOMER — nguyên văn)
- 🟢 · `Khách 01` (30/11 09:15): «Đợt trước đội cũ bàn giao trễ 3 tuần, mình vừa mất tiền thuê mặt bằng vừa suýt lỡ ngày khai trương.»
- 🟢 · `Khách 04` (29/11 16:20): «Mình ngại nhất khoản vẽ đẹp trên hình mà làm ra đội giá gấp rưỡi, cứ báo sát từ đầu cho dễ tính.»

---

## Phần 3 — Bản nháp câu hỏi bổ sung ô còn thiếu (chờ chủ duyệt)

1. **Cho `Khách 02` — ưu tiên bổ sung ô 01 (nghề và vai, tránh rơi vào nhóm H):**
   - **Tin 1 (đồng cảm):** Nghe bạn kể phải sửa bản vẽ tới 5 vòng mà vẫn lệch ý đúng là rất mất sức và sốt ruột.
   - **Tin 2 (gợi 1 ô thiếu — ô 01):** Để mình hình dung thói quen sinh hoạt cho sát căn hộ 78m2, hiện tại bạn đang làm công việc bên mảng nào và có hay làm việc tại nhà không?
   - **Trạng thái:** Chờ chị Khuê duyệt đúng hai câu này rồi mới tự gửi.

2. **Cho `Khách 01` — bổ sung ô 04/05 (mốc ngày khai trương để lên lịch thực tế):**
   - **Tin 1 (đồng cảm):** Bị trễ bàn giao 3 tuần ngay sát ngày khai trương cơ sở mới chắc chắn rất áp lực cho phòng khám.
   - **Tin 2 (gợi 1 ô thiếu):** Bạn dự kiến khai trương cơ sở thứ hai vào tuần nào để mình đối chiếu xem lịch xưởng có đáp ứng kịp không?
   - **Trạng thái:** Chờ chị Khuê duyệt đúng hai câu này rồi mới tự gửi.

---

## Phần 4 — Minh hoạ nối tiếp sang Hai hồ sơ và Tường 3×3

- **Từ thẻ 9 ô + ghi chú doanh nghiệp mẫu:** chạy `script-chay.py` của skill `hai-ho-so-opc` sinh ra 4 tệp Markdown (`ho-so-doanh-nghiep.md`, `ho-so-khach-hang.md`, `bo-nao-thu-hai.md`, `checklist-tu-cham.md`) chỉ rõ 2 ô đang mỏng (`04-GAINS`, `08-BUYING-JOURNEY`) để làm việc bồi tiếp theo.
- **Dựng tường 3×3:** chạy `sinh-tuong-nhom.py` của skill `ho-so-khach-hang-web` tạo ra trang HTML mở trực tiếp trên máy tính chị Khuê, có nút lọc theo 3 nhóm (`A`, `B`, `H`), ô `01-WHO` nằm chính giữa, bấm từng sticky note xem trọn câu nguyên văn và ngày giờ.
