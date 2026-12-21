# ĐÂY LÀ TỆP CỦA BẠN — HỒ SƠ KHÁCH HÀNG 9 Ô TỪ TIN NHẮN ZALO (BÀI TẬP 7)

> **Hướng dẫn nhanh:** Đây là **khung trống** dành riêng cho dự án của bạn. Không dùng tệp mẫu để nộp lại. Để AI tự điền và xuất thành tệp `bai-tap-6_[ten-goi-tat].md` sau khi chạy xong luồng đọc Zalo (hoặc chạy tập trên `du-lieu-mau/`). Trước khi nộp, kiểm tra để không còn tên thật, số điện thoại, Email hay số tài khoản của khách hàng.
Đường nộp và tên tệp nộp giữ số cũ để bài đã nộp không lạc.

---

## Thông tin chung của dự án

- **Ngành / dịch vụ của bạn:** `[điền ngắn gọn, ví dụ: thiết kế nhận diện thương hiệu theo dự án]`
- **Nguồn dữ liệu đã đọc:** `[Zalo thật / thư mục du-lieu-mau / Trang Facebook]`
- **Ngày đọc và tổng hợp:** `[DD/MM/YYYY]`
- **Số hội thoại đã phân loại:** `[tổng số hội thoại]`
- **Số khách hàng đã ghi nhận vào 9 ô (đếm đầu người):** `[N người]`

---

## Phần 1 — Bảng phân loại 4 nhóm hội thoại Zalo

| # | Mã hội thoại / Vai khách (đã ẩn tên thật) | Nhóm phân loại | Tin cuối (tóm tắt ngắn) | Hành động tiếp theo |
|---|---|---|---|---|
| 1 | `Khách 01` | `[Khách đang hỏi / Đang chờ / Không phải khách / Chưa chắc]` | `...` | `...` |
| 2 | `Khách 02` | `...` | `...` | `...` |

### Danh sách nhóm «Chưa chắc» (AI hỏi, bạn xác nhận — không tự đoán)

| # | Hội thoại | Vì sao chưa chắc | Bạn chốt (Khách / Bỏ qua) | Đã cập nhật danh sách bỏ qua? |
|---|---|---|---|---|
| 1 | `...` | `...` | `[Khách / Bỏ qua]` | `[Đã thêm vào luon_doc / khong_mo]` |

---

## Phần 2 — Hồ sơ khách hàng 9 ô (Customer Wiki)

> Quy ước tầng bằng chứng: 🟢 **Khách nói** (có nguồn và giờ) · 🟡 **Mình suy** · 🔴 **Mình đoán** · 🕸 **Bụi** (cũ quá 90 ngày). Ô nào chưa có dữ liệu thì ghi rõ `_chưa có dữ liệu — cần bồi_`, không bịa cho đủ ô.

### 01 — Khách là ai (WHO)
*(Ghi rõ ngành nghề, vai trò và quy mô khách tự nói; ai chưa nói nghề xếp vào nhóm H để hỏi bổ sung)*
- `[Tầng] · [Nhóm A/B/.../H] · [Ngày giờ]`: `...`

### 02 — Họ đang cố làm gì (JOBS)
- `[Tầng] · [Ngày giờ]`: `...`

### 03 — Cái gì làm họ khó chịu (PAINS)
- `[Tầng] · [Ngày giờ]`: `...`

### 04 — Họ thật sự muốn đạt gì (GAINS)
- `[Tầng] · [Ngày giờ]`: `...`

### 05 — Cái gì làm họ bắt đầu đi tìm (TRIGGERS)
- `[Tầng] · [Ngày giờ]`: `...`

### 06 — Vì sao họ chưa mua (OBJECTIONS)
- `[Tầng] · [Ngày giờ]`: `...`

### 07 — Họ gọi vấn đề bằng từ gì (LANGUAGE — giữ nguyên văn)
- `[Tầng] · [Ngày giờ]`: «`...`»

### 08 — Họ đi qua mấy chặng trước khi quyết (BUYING JOURNEY)
- `[Tầng] · [Ngày giờ]`: `...`

### 09 — Câu vàng để trích (VOICE OF CUSTOMER — nguyên văn)
- `[Tầng] · [Ngày giờ]`: «`...`»

---

## Phần 3 — Bản nháp câu hỏi bổ sung ô còn thiếu (chờ bạn duyệt trước khi gửi)

> Luật bắt buộc: mỗi lần gửi **tối đa 2 tin**, mỗi tin **1 câu ngắn**, mở bằng đồng cảm và chỉ gợi **1 ô còn thiếu** (ưu tiên ô 01 để khách không rơi vào nhóm H). Không tự gửi khi bạn chưa duyệt.

1. **Cho `[Khách ...]` — bổ sung ô `[01 / 03 / 04 / 06]`:**
   - **Tin 1 (đồng cảm):** `...`
   - **Tin 2 (gợi 1 ô thiếu):** `...`
   - **Trạng thái duyệt:** `[Chờ duyệt / Đã duyệt và tự gửi]`
2. **Cho `[Khách ...]` — bổ sung ô `[...]`:**
   - **Tin 1 (đồng cảm):** `...`
   - **Tin 2 (gợi 1 ô thiếu):** `...`
   - **Trạng thái duyệt:** `[Chờ duyệt / Đã duyệt và tự gửi]`

---

## Phần 4 — Tự kiểm trước khi nộp

- [ ] Không còn tên thật, số điện thoại, Email hay số tài khoản ngân hàng của khách trong tệp này (đã kiểm bằng `che-pii.py`).
- [ ] Đủ 4 nhóm phân loại hội thoại và có bước xác nhận cho nhóm «Chưa chắc».
- [ ] Đủ 9 ô Customer Wiki (ô trống ghi `_chưa có dữ liệu — cần bồi_`, không bịa).
- [ ] Có ít nhất 2 bản nháp câu hỏi đúng luật tối đa 2 tin, mỗi tin 1 câu ngắn, ưu tiên ô 01.
- [ ] Đã chạy script sinh tường khách hàng 3×3 và chụp ảnh màn hình đính kèm khi nộp.
