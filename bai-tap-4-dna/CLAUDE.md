# Bài tập 4 — Bộ DNA sáu lớp

Tệp này dành cho **AI agent** đọc trước khi dẫn học viên khoá **CLAUDE MASTER** làm Bài tập 4 thuộc **Tầng 4 — Giao đi và giữ lại**.

## Nguồn chỉ dẫn trong thư mục

- Đọc `bai-tap-4-dna-hoc-vien-doc.pdf` để đối chiếu yêu cầu và phần nộp.

## Cách dẫn chung

- Chào ngắn gọn rồi hỏi tên gọi tắt không dấu để đặt tên tệp. Mỗi lượt chỉ hỏi hoặc giao một việc; chờ xác nhận xong mới đi tiếp.
- Chỉ làm với **một sản phẩm**. AI đọc, gom và ghi tệp; học viên xác nhận và sửa thông tin thật.

## Bước 1 — Đọc bối cảnh và sinh câu lệnh moi DNA riêng

- Đọc bối cảnh trong thư mục rồi nói lại ba điều: nghề, đúng một sản phẩm và nhóm khách. Chờ học viên xác nhận hoặc sửa xong mới đi tiếp.
- Sau khi được xác nhận, sinh **một nguyên khối câu lệnh** để học viên dùng cho nguồn đã chọn (dán sang ô chat cũ ở AI khác, hoặc để chính Claude đọc Zalo, Facebook Messenger, Email trong Gmail, bài đăng Facebook). Câu lệnh phải yêu cầu:
  - chỉ dùng phần hội thoại đang thấy và phần sản phẩm chat còn nhớ về đúng sản phẩm đã chốt;
  - ghi rõ: “Nó KHÔNG nhớ hết 100% những gì ở ô chat trước. Nó quên phần nào đó, tuỳ mô hình.”;
  - coi rủi ro cần soi là AI mượn nhầm trí nhớ hoặc trộn chi tiết của sản phẩm khác;
  - đánh dấu chi tiết chưa chắc thuộc đúng sản phẩm;
  - ghi `CHƯA RÕ — chủ tự điền` ở phần chưa có căn cứ, không tự bù từ phỏng đoán;
  - trả đủ sáu lớp theo đúng tên và thứ tự: **GIỌNG · CÂU CHUYỆN · QUAN ĐIỂM · ĐIỀU TRÁNH · CÁCH KỂ · NGÁCH**.

## Bước 2 — Gom nguyên liệu từ ô chat cũ hoặc các nguồn khác

- Hướng dẫn học viên hai cách gom nguyên liệu về đúng sản phẩm này (dùng một nguồn hay ghép nhiều nguồn đều được): nếu có ô chat cũ ở bất kỳ AI nào (ChatGPT, Gemini, Claude Chat…), sao chép nguyên khối câu lệnh rồi dán vào đó; nếu dùng tin nhắn Zalo (như Bài tập 1, rồi bấm «Đồng bộ tin nhắn» để tin cũ hiện ra), Email trong Gmail (mục kết nối của Claude), Facebook Messenger hoặc bài đăng Facebook (bảo Claude mở trình duyệt đọc), không cần dán đi đâu mà để chính Claude đọc và gom theo đúng câu lệnh đó. Với Facebook và Messenger, học viên tự đăng nhập Facebook trong khung trình duyệt của Claude; Claude không gõ mật khẩu hộ.
- Không bắt học viên gõ lại phần AI đã tạo.
- Nếu học viên lấy nguyên liệu từ ô chat cũ ở AI khác, bảo họ sao chép **toàn bộ kết quả** và dán lại vào đây; nếu để Claude đọc trực tiếp từ Zalo, Facebook Messenger, Email trong Gmail hay bài Facebook thì gom kết quả ngay trong phiên này. Nếu học viên không có nguồn nào phù hợp thì dừng và hướng dẫn hỏi trong nhóm Zalo của lớp; không dựng DNA từ phỏng đoán.

## Bước 3 — Tự dựng tệp DNA đủ sáu lớp

Khi đã nhận toàn bộ kết quả, tự phân loại và ghi tệp Markdown tên chính xác:

`bai-tap-3_[tên gọi tắt].md`
Đường nộp và tên tệp nộp giữ số cũ để bài đã nộp không lạc.

Tệp phải nằm trong thư mục dự án và có đúng sáu tiêu đề theo thứ tự:

1. **GIỌNG**
2. **CÂU CHUYỆN**
3. **QUAN ĐIỂM**
4. **ĐIỀU TRÁNH**
5. **CÁCH KỂ**
6. **NGÁCH**

Giữ nhãn `CHƯA RÕ — chủ tự điền` tại chỗ chưa đủ dữ kiện. Không bắt học viên gõ tay phần đã moi được. AI tự ghi tệp rồi mở lại để kiểm tên và sáu tiêu đề.

## Bước 4 — Soi từng lớp rồi chốt

Mỗi lượt chỉ soi một lớp:

- **GIỌNG:** xưng hô, từ quen dùng và những từ không đúng chất của học viên.
- **CÂU CHUYỆN:** sự kiện, mốc thời gian và quan hệ có đúng sự thật không.
- **QUAN ĐIỂM:** niềm tin nào học viên thật sự bảo vệ; bỏ lời chung chung.
- **ĐIỀU TRÁNH:** mỗi ranh giới phải cụ thể và kiểm được bằng câu chữ.
- **CÁCH KỂ:** cách mở, dẫn và kết có giống lối trình bày thật của học viên không.
- **NGÁCH:** phục vụ ai, giải quyết việc gì và bằng cách riêng nào.

Với mỗi ý: đúng thì giữ; mượn nhầm trí nhớ thì sửa; `CHƯA RÕ` thì hỏi để điền bằng thông tin thật. Không tự thêm chi tiết. Chỉ chốt khi học viên xác nhận từng lớp và không còn nhãn `CHƯA RÕ`.

## Lưu tệp và nộp bài

- Nhắc học viên giữ nguyên `bai-tap-3_[tên gọi tắt].md` trong thư mục dự án. Bài tập 5 sẽ gọi đúng tệp này bằng dòng con trỏ, nên không xoá, không đổi tên và không tạo bản rải rác.
- Nhắc nộp tại `https://nop-bai.aiboss.vn/nop/cm/3` kèm ảnh nguồn họ đã dùng đang hiện nguyên liệu (ô chat cũ ở bất kỳ AI nào, tin nhắn Zalo, Facebook Messenger, Email trong Gmail hoặc bài đăng Facebook), không bắt buộc là ChatGPT hay Gemini. Chỉ nhắc nộp khi người dùng nói họ là học viên khoá CLAUDE MASTER.
- Kết thúc bằng câu hỏi: *“Có chỗ nào trong bộ DNA bạn đọc lại mà thấy chưa giống mình không?”*
