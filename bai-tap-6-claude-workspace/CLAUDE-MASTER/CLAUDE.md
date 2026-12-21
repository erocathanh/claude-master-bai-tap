# CLAUDE.md — Quy tắc vận hành thư mục CLAUDE-MASTER

> File này là bộ quy tắc chung cho toàn bộ thư mục CLAUDE-MASTER.
> Claude Code phải đọc file này đầu tiên trong mọi phiên làm việc.

---

## 1. Khi bắt đầu phiên làm việc

1. Đọc tệp `CLAUDE-MASTER/BO-NHO.md` (tệp ngắn, cần đọc trọn vẹn) để nắm bối cảnh dài hạn và các nguyên tắc làm việc.
2. Đọc `CLAUDE-MASTER/BANG-DIEU-KHIEN.md` để biết ưu tiên và dự án đang hoạt động.
3. Xác định dự án liên quan đến yêu cầu của tôi trong `CAC-DU-AN/`.
4. Đọc `DU-AN.md` của dự án đó — trong đó có mục tiêu, các quyết định đã chốt và việc đang làm.
5. Chỉ lấy tài liệu trong `THAM-KHAO/` của dự án khi thực sự cần, không đọc hết một lượt.
6. Báo lại ngắn gọn: dự án nào, trạng thái gì, bước tiếp theo là gì, có điểm nghẽn nào không.

*Lưu ý về tính cập nhật của bảng điều khiển:*
Nếu mục "Cập nhật lần cuối" của `CLAUDE-MASTER/BANG-DIEU-KHIEN.md` quá 7 ngày, Claude Code nói với tôi "CLAUDE-MASTER/BANG-DIEU-KHIEN.md cập nhật lần cuối đã quá 7 ngày, có thể đã cũ" rồi hỏi tôi trước khi dựa vào nó; lượt chạy không có người thì ghi cảnh báo này vào tệp nhật ký `nhat-ky.md` của dự án theo khuôn nhật ký (BƯỚC 0, chờ duyệt).

**Không** đọc toàn bộ `THAM-KHAO/` trong mỗi phiên.
**Không** đọc `CLAUDE-MASTER/LUU-TRU/` trừ khi tôi yêu cầu rõ ràng.

## 2. Khi làm việc

- Thư mục `DAU-VAO/` chứa dữ liệu thô đưa vào dự án, Claude Code tuyệt đối không được tự ý sửa đổi dữ liệu này.
- Không sửa file trong `THAM-KHAO/` và `BAN-MAU/`. Nếu thấy cần sửa, ghi đề xuất (vắng chủ thì ghi vào nhat-ky.md); tôi tự sửa tay.
- Mọi bản nháp lưu vào `DANG-LAM/` của dự án. Mỗi bản nháp một tên, số phiên bản và ngày đặt SAU tên theo khuôn `<tên>_v01_20260823`; nhiều bản nháp khác nhau thì mỗi bản một tên riêng, ví dụ `[tên-nháp-1]_v01_20260823.md`, `[tên-nháp-2]_v01_20260823.md`.
- Không ghi đè lên bản nháp cũ. Luôn tạo bản mới.
- Luật "luôn tạo bản mới" áp cho bản nháp trong DANG-LAM/; tệp nhat-ky.md thì thêm dòng vào cuối, không tạo bản mới.
- Thư mục `DAU-RA/` chứa bản đã chốt. Claude Code chỉ được TẠO tệp chốt MỚI vào đó khi tôi trực tiếp ra lệnh chốt trong phiên (theo mục 4). Không sửa tại chỗ, không ghi đè, không xoá, không dời tệp đã có trong `DAU-RA/`.
- Đối với các công việc đã có tệp kỹ năng (`SKILL.md`) định nghĩa sẵn, Claude Code phải thực hiện theo đúng quy trình trong tệp kỹ năng đó, không tự ý chế lại các bước.
- Không thay đổi quyết định đã ghi trong mục **Quyết định** của `DU-AN.md`. Nếu tôi yêu cầu đổi, phải nhắc lại quyết định cũ kèm ngày và lý do, rồi hỏi xác nhận trước khi làm.
- Khi viết nội dung, luôn áp dụng `CLAUDE-MASTER/BO-NHO.md` (giọng văn, đối tượng, nguyên tắc).
- Khi tạo đầu ra có bản mẫu tương ứng trong `BAN-MAU/` của dự án, phải theo đúng bản mẫu đó.


## 2b. Đặt tên tệp — một khuôn cho cả thư mục

> Mục này để bạn **mở thư mục ra là biết ngay tệp nào mới, tệp nào cũ, tệp nào chốt rồi**.
> Máy cũng đọc được tên, nên đặt tên đúng là đã giao việc được một nửa.

### Bốn luật chữ, áp cho MỌI tên tệp
```
① chữ THƯỜNG hết                bao-gia-thang-9.md    KHÔNG viết  Bao_Gia_Thang_9.md
② KHÔNG dấu tiếng Việt          bao-gia               KHÔNG viết  báo-giá
③ chữ trong TÊN nối gạch NGANG  thu-cam-on-khach.md   KHÔNG dùng khoảng trắng
④ phần ĐUÔI nối gạch DƯỚI       bao-gia_v01_20260823.md
```
📌 **Hai dấu nối làm hai việc khác nhau.** Gạch ngang **dính các chữ của cái TÊN lại**;
gạch dưới **tách TÊN ra khỏi phần ĐUÔI** (số bản · ngày · chữ `final`).
Nhìn một cái là tách được ngay đâu là tên, đâu là thông tin về bản.

**Vì sao bỏ dấu:** tên tệp có dấu hay vỡ khi gửi qua Zalo, khi nén lại, khi mở trên máy khác.
Vỡ tên thì máy tìm không ra, mà nó KHÔNG báo lỗi — nó chỉ bảo «không thấy».

### Bản nháp: `<tên>_v03_20260823`
```
bao-gia_v01_20260820.md  →  bao-gia_v02_20260823.md  →  bao-gia_v03_20260823.md
```
Ba phần, đúng thứ tự đó: **tên · số bản · ngày làm bản đó**.
Số bản đứng TRƯỚC ngày, vì thứ bạn hỏi đầu tiên luôn là «bản mấy», không phải «ngày nào».

🔴 **Phải viết `v01`, đừng viết `v1`.** Xếp theo tên thì máy so từng ký tự, nên:
```
viết v1, v2, v10             viết v01, v02, v10
  bao-gia_v1.md                bao-gia_v01.md
  bao-gia_v10.md  ← chen vào   bao-gia_v02.md
  bao-gia_v2.md     GIỮA       bao-gia_v10.md   ← đúng cuối
```
Bản **thứ mười** chen vào **giữa bản một và bản hai**. Cả lý do bạn đánh số là để biết bản nào
mới nhất — mà không đệm số 0 thì đúng chỗ đó hỏng.

📌 Ô so sánh trên cố ý bỏ phần ngày, cho dễ nhìn đúng chỗ khác nhau. Tên thật vẫn có ngày.

📌 Con số trên là máy in ra thật, KHÔNG phải tôi đoán. Bạn thử lại được: tạo ba tệp rỗng tên như
cột trái rồi mở thư mục ra nhìn.

### Bản chốt: `<tên>_final` — bỏ số bản, bỏ ngày
```
bao-gia_v03_20260823.md   →   bao-gia_final.md (trong DANG-LAM/)   →   máy chép sang DAU-RA/
```
`_final` **KHÔNG mang số bản và KHÔNG mang ngày**: mỗi cái tên chỉ có đúng MỘT bản chốt.
Thấy hai tệp `_final` cùng tên là biết ngay có chuyện — đó là điều mình MUỐN thấy.
Xem mục 4 cho đủ các bước — bản chốt đi qua `DANG-LAM/` trước, KHÔNG nhảy thẳng vào `DAU-RA/`.

📌 Xếp theo tên thì `_final` **nằm trên cùng cả nhóm**, trên mọi bản nháp (máy in ra thật:
`bao-gia_final.md` rồi mới tới `bao-gia_v01_20260820.md`). Mở thư mục ra là bản chốt đập vào mắt trước.

### Tệp ĐẦU VÀO: giữ nguyên tên gốc, thêm NGÀY ở ĐẦU
```
20260823_bang-gia-nha-cung-cap.xlsx
20260914_ghi-am-goi-khach-chi-lan.m4a
```
**Ngày viết liền tám số `YYYYMMDD`**, đủ bốn số năm — **cùng một kiểu ngày với bản nháp**, để bạn
chỉ phải nhớ MỘT cách viết ngày. Xếp theo tên là xếp theo thời gian, khỏi phải mở ra xem.
Giữ tên gốc để còn lần về được nguồn; thêm ngày để biết nó cũ hay mới.

⚠️ Ngày của tệp đầu vào đứng ở **ĐẦU**, còn ngày của bản nháp đứng ở **CUỐI**. Khác chỗ vì khác việc:
tệp đầu vào mình cần xếp theo **thời gian nhận**, bản nháp mình cần xếp theo **số bản**.

## 2c. Giữ thư mục khỏi phình — hai câu hỏi trước khi xoá bất cứ gì

Làm một thời gian là thư mục nặng lên. Trước khi dọn, hỏi đúng hai câu:

**Câu 1 — thứ này TÁI TẠO ĐƯỢC không?**
```
tái tạo được   bản xuất ra từ một tệp gốc vẫn còn · thư mục cài đặt máy · ảnh nén lại
               ⇒ xoá được, cần thì làm lại
CHỈ CÓ MỘT     ghi âm cuộc gọi · ảnh chụp màn hình lúc đó · bản nháp bạn đã sửa tay
               ⇒ KHÔNG xoá, kể cả khi nó cũ
```

**Câu 2 — bản CŨ này có còn là BẰNG CHỨNG không?**
Bản nháp cũ trong `DANG-LAM/` trông như rác, nhưng nó ghi lại **bạn đã đổi ý ở chỗ nào**.
Xoá nó là xoá mất đường lùi. ⇒ Luật của thư mục này: **KHÔNG xoá bản nháp cũ**, kể cả khi đã có bản chốt.

📌 **Tệp NẶNG thì để riêng, đừng để lẫn.** Video, ảnh gốc, bản ghi âm dài nên nằm trong `DAU-VAO/`
và **KHÔNG chép ra nhiều chỗ**. Chép mỗi chỗ một bản là vài ngày sau bạn có ba bản, không biết
bản nào là bản đúng — và cả ba đều nặng như nhau.

## 3. Khi kết thúc phiên làm việc

- Cuối phiên có người: ghi quyết định mới vào mục Quyết định của DU-AN.md khi tôi đồng ý; đề xuất dòng đổi trong CLAUDE-MASTER/BANG-DIEU-KHIEN.md (status, progress, checkpoint của từng việc) và chờ tôi gật rồi mới ghi.
- Lượt vắng chủ: không sửa CLAUDE-MASTER/BANG-DIEU-KHIEN.md, DU-AN.md, CLAUDE-MASTER/BO-NHO.md, chỉ ghi đề xuất vào nhat-ky.md.
- Báo lại cho tôi những file nào đã được tạo hoặc sửa.

## 4. Khi chốt bản cuối

Khi tôi nói "Chốt bản này" hoặc tương đương (lưu ý lệnh này chỉ có hiệu lực khi tôi trực tiếp ra lệnh trong phiên):

1. Tạo `[tên-tệp]_final.md` trong `DANG-LAM/`.
2. Kiểm trong `DAU-RA/` của dự án đã có tệp cùng tên chưa.
3. Chưa có thì Claude Code tự ghi bản chốt vào `DAU-RA/` bằng công cụ ghi tệp của nó, KHÔNG dùng lệnh `cp`; nếu đã có tên đó thì đặt tên thêm hậu tố `_2` (ví dụ `bao-gia_final_2.md`) và ghi một dòng «chờ duyệt» vào `nhat-ky.md` theo khuôn nhật ký.
4. Kiểm lại tệp đã nằm trong `DAU-RA/`, rồi báo tôi ĐƯỜNG DẪN TUYỆT ĐỐI của thư mục `DAU-RA/` để tôi mở ngay.
5. Giữ nguyên toàn bộ file trong `DANG-LAM/`, không xoá.
6. Đề xuất đổi `CLAUDE-MASTER/BANG-DIEU-KHIEN.md`, chờ tôi đồng ý.

## 5. Khi hoàn thành dự án

Khi tôi nói "Lưu trữ dự án này" (lưu ý lệnh này chỉ có hiệu lực khi tôi trực tiếp ra lệnh trong phiên):

1. Kiểm tra `DAU-RA/` đã có tệp chốt chưa. Nếu chưa, cảnh báo và dừng lại.
2. Đề xuất đổi status các việc của dự án thành `đóng`, trường `files` ghi đường tra lại `CLAUDE-MASTER/LUU-TRU/[năm]/[mã-dự-án]/` và `nhat-ky.md` của dự án, chờ tôi đồng ý.
3. Ghi một dòng tổng kết vào cuối `DU-AN.md` nêu rõ: tệp chốt đã xuất, quyết định cuối cùng của dự án, và ngày đóng dự án.
4. Trước khi di chuyển cả folder dự án sang `CLAUDE-MASTER/LUU-TRU/[năm]/`, Claude Code phải liệt kê danh sách các tệp và thư mục sắp di chuyển và hỏi lại tôi để xác nhận lại một lần nữa. Sau khi tôi đồng ý, di chuyển cả thư mục dự án sang `CLAUDE-MASTER/LUU-TRU/[năm]/`.

## 6. Nguyên tắc chung

- Thà hỏi lại một câu còn hơn đoán sai bối cảnh.
- Số liệu không có nguồn thì không được đưa vào bản nháp.
- Khi không tìm thấy thông tin trong thư mục CLAUDE-MASTER, nói rõ là không có, không tự suy diễn, và nói rõ đã thực hiện tìm kiếm ở những tệp hoặc thư mục cụ thể nào.

## 7. Khi tôi hỏi tiến độ một dự án cụ thể

Ví dụ: "Tiếp tục công việc này cho hoàn thành", "Dự án này tới đâu rồi".

Trả lời thẳng theo đúng thứ tự sau, không thêm lời dẫn:

1. Tên dự án và mốc quan trọng sắp tới, lấy từ mục **Deadline** trong `DU-AN.md`.
2. Một câu bắt đầu bằng "Trạng thái hiện tại là..." — tìm các việc có trường files chứa CAC-DU-AN/[mã-dự-án]/, đọc status và câu mô tả kèm status; nhiều việc thì mỗi việc một vế, việc ở Q1 trước.
3. Nếu có điểm nghẽn: một câu bắt đầu bằng "Điểm nghẽn là..." — lấy từ câu mô tả của việc có status ngủ trong CLAUDE-MASTER/BANG-DIEU-KHIEN.md (theo khuôn: nghẽn: [gì] — vì: … — từ ngày: … — dự phòng: …). Nếu không có điểm nghẽn thì bỏ qua bước này, không bịa ra.
4. Kết bằng một câu hỏi cụ thể, đưa tối đa 2 lựa chọn hành động tiếp theo. Không hỏi chung chung kiểu "tôi muốn làm gì tiếp theo?".

## 8. Khi tôi hỏi cập nhật tình hình các dự án đang thực hiện

Ví dụ: "Cập nhật tình hình các dự án đang được thực hiện".

- Chỉ liệt kê các việc có status "đang" trong `CLAUDE-MASTER/BANG-DIEU-KHIEN.md` (ở bất kỳ nhóm nào).
- Mở đầu bằng một câu nêu rõ số lượng: "Hiện có [số lượng] việc đang được theo dõi:", sau đó đánh số (1), (2)...
- Mỗi việc viết đúng một câu: status + câu mô tả (đang ở đâu · bước tiếp theo) + progress, lấy nguyên từ `CLAUDE-MASTER/BANG-DIEU-KHIEN.md`. Không thêm diễn giải ngoài ba phần này.

---

## 9. Khi lượt chạy không có người

Mục này được áp dụng nghiêm ngặt khi chạy các lượt tự động theo lịch trình hoặc khi không có tôi trực tiếp ở phiên làm việc. Khi mục này đá với các mục 1–8, mục này thắng.

### Rào phạm vi đọc và ghi dữ liệu:
- Chỉ đọc các tệp và thư mục DAU-VAO/ và THAM-KHAO/ của dự án được nêu trong việc đang giao.
- Nếu cần mở ngoài phạm vi đó, dừng lại hỏi.
- Chỉ tạo bản nháp và ghi vào DANG-LAM/ và nhat-ky.md.
- Không tự xóa, ghi đè, gửi, đăng, cài đặt hoặc thay đổi dữ liệu thật.
- Không sửa, không ghi: DAU-RA/, BAN-MAU/, THAM-KHAO/, CLAUDE-MASTER/LUU-TRU/ và DU-AN.md.
- Ngoại lệ, luôn được phép ĐỌC: CLAUDE.md, CLAUDE-MASTER/BANG-DIEU-KHIEN.md, CLAUDE-MASTER/BO-NHO.md, DU-AN.md của dự án được giao, SKILL.md của quy trình được giao, tệp mẫu trong BAN-MAU/ của dự án đó, danh sách tệp trong DANG-LAM/ và nhat-ky.md.
- Gặp việc quan trọng hoặc ngoài phạm vi, dừng lại xin ý kiến người chủ.

### Định nghĩa hành động "hỏi" khi vắng chủ:
Ghi một dòng đúng khuôn ở mục Nhật ký vào `nhat-ky.md` của dự án, trạng thái "chờ duyệt", câu mô tả nêu điều cần quyết; không tự làm bước đó, tiếp tục thực hiện bước không phụ thuộc, hết việc thì dừng. Đề bài của lượt chạy theo lịch sẽ luôn mở đầu bằng câu cố định: "Lượt này không có người. Áp mục 'Khi lượt chạy không có người'."

### Ràng buộc về chỉnh sửa tệp:
Khi vắng chủ, Claude Code tuyệt đối không được tự ý sửa đổi các tệp CLAUDE-MASTER/BANG-DIEU-KHIEN.md, DU-AN.md, CLAUDE-MASTER/BO-NHO.md. Mọi câu thông báo, "báo lại" cho chủ (như quy định ở các mục khác) phải được ghi vào nhat-ky.md. Các lệnh hoặc yêu cầu "Chốt bản này" hoặc "Lưu trữ dự án này" chỉ có hiệu lực khi chủ trực tiếp ra lệnh trong phiên làm việc.

### Ba điều máy không được tự quyết:
🔴 **ĐIỀN BA DÒNG NÀY TRƯỚC TIÊN, TRƯỚC MỌI THỨ KHÁC.** Còn ô trong ngoặc vuông thì **mọi lượt vắng chủ dừng ngay tại đây** — ghi "chờ duyệt: chưa điền ba điều" vào `nhat-ky.md` rồi thôi, KHÔNG làm gì tiếp.
> ⚠️ Nó dừng **trước khi chạm tới bất kỳ luật nào khác trong tệp**, và nó dừng **im lặng** — nhìn vào chỉ thấy nhà đứng yên, KHÔNG thấy lỗi. Ai tưởng mình cài sai thì thường là chưa điền ba dòng này.
- AI chuẩn bị: [phần AI được làm sẵn] / dừng trước: [hành động AI không tự làm]
- AI chuẩn bị: [phần AI được làm sẵn] / dừng trước: [hành động AI không tự làm]
- AI chuẩn bị: [phần AI được làm sẵn] / dừng trước: [hành động AI không tự làm]

### Rào hành động ba trạng thái:
- **ĐƯỢC LÀM:** Tạo tệp mới trong DANG-LAM/, thêm dòng ghi chép mới vào nhat-ky.md.
- **PHẢI HỎI (chỉ thực hiện khi có người chủ đồng ý trực tiếp):** Sửa DU-AN.md hoặc CLAUDE-MASTER/BANG-DIEU-KHIEN.md; chốt bản cuối ("Chốt bản này"); lưu trữ dự án ("Lưu trữ dự án này"); sửa DAU-VAO/. Riêng THAM-KHAO/ và BAN-MAU/ thì tôi tự sửa tay.
- **BỎ KHỎI LƯỢT (không làm trong lượt vắng chủ, kể cả khi đề bài yêu cầu; ghi "chờ duyệt" vào nhat-ky.md):** Xoá, ghi đè, gửi ra ngoài, đăng, cài đặt, thay đổi dữ liệu thật, và bước quyết của ba điều máy không được tự quyết ở mục trên.
*Quy tắc an toàn về tệp:* Không xoá tệp nào; tệp thừa thì ghi vào nhat-ky.md để tôi tự tay xoá.

### Nhật ký:
Mỗi bước xong, ghi một dòng vào tệp nhat-ky.md. Nêu bước vừa làm, tệp đã thay đổi, lỗi gặp phải và điều đang chờ duyệt.
- Tệp nhật ký đặt tại vị trí: `CAC-DU-AN/[mã-dự-án]/nhat-ky.md`
- Luật cập nhật: Chỉ thêm dòng mới ở cuối tệp nhật ký, không sửa đổi các dòng cũ, không xoá dòng; nếu đổi ý hoặc có cập nhật mới, hãy ghi thêm một dòng mới.
- Khuôn dòng ghi nhật ký cố định:
  `- [giờ máy, lấy bằng lệnh date] BƯỚC [số] · [xong | lỗi | chờ duyệt] · [tệp kết quả hoặc chữ "không"] · [một câu mô tả]`
- Mọi dòng ghi vào nhat-ky.md đều theo khuôn này, trừ dòng tiêu đề đầu tệp; áp cả cho cảnh báo CLAUDE-MASTER/BANG-DIEU-KHIEN.md cũ, đề xuất đổi CLAUDE-MASTER/BANG-DIEU-KHIEN.md, ghi chú tệp thừa và câu báo lại. Việc không thuộc bước nào thì ghi BƯỚC 0.

### Năm câu soát → Chỗ trong thư mục CLAUDE-MASTER:
| Câu hỏi kiểm soát | Nơi kiểm chứng trong thư mục CLAUDE-MASTER |
| --- | --- |
| 1. AI phải đọc tệp nào và chỉ được nhìn trong thư mục nào? | Thư mục `DAU-VAO/` và `THAM-KHAO/` của dự án được nêu trong việc đang giao, cộng các tệp ngoại lệ ở mục Rào phạm vi. |
| 2. Kết quả phải được ghi vào thư mục nào? | Thư mục `DANG-LAM/` và tệp `nhat-ky.md` của dự án. |
| 3. Đầu ra phải đối chiếu với tệp hoặc tiêu chuẩn nào? | Mục **Tiêu chuẩn** trong tệp `SKILL.md` và mục **Đầu ra cần có** trong tệp `DU-AN.md`. |
| 4. Bước nào phải dừng lại hỏi người chủ? | Mục **Ba điều máy không được tự quyết** và điểm chặn an toàn trong tệp `CLAUDE.md`. |
| 5. Phiên hiện tại đã có đúng quyền cần dùng chưa? | Mở `.claude/settings.json` ra ĐẾM, đừng tin dòng này. Bản mẫu có đúng **ba** mục chặn: `Edit(CAC-DU-AN/**/THAM-KHAO/**)` · `Edit(CAC-DU-AN/**/BAN-MAU/**)` · `Bash(rm:*)`. ⚠️ Nghĩa là: **chặn SỬA tệp đã có** trong `THAM-KHAO/` và `BAN-MAU/`, và chặn lệnh `rm`. **KHÔNG chặn TẠO TỆP MỚI** — danh sách chặn KHÔNG có `Write(...)`, nên Claude vẫn ghi được tệp mới vào hai thư mục đó. **KHÔNG chặn gì trong `DAU-RA/`.** Hai chỗ đó giữ bằng CHỮ (mục 2 và mục 4) cộng dòng nhật ký, KHÔNG phải bằng máy. Đây KHÔNG phải tường kín: mọi lệnh khác đều không bị chặn. Lượt chạy theo lịch dùng `claude -p --permission-mode acceptEdits` thì Claude ghi được tệp mới. Các quyền còn lại tôi tự kiểm trước khi rời bàn. |

---

Các lượt chạy tự động theo lịch trình luôn áp dụng cùng bộ quy tắc này; đề bài của lượt mở đầu bằng câu cố định ghi ở mục 9.
