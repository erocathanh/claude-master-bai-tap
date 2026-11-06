---
name: noi-chuyen-giua-phong-ban
description: Cho nhiều cửa sổ AI trên cùng một máy làm việc như các PHÒNG BAN của một công ty. Mỗi cửa sổ là một phòng có tên riêng, gửi việc, hỏi ý kiến và báo kết quả cho nhau qua hộp thư chung hop-thu-ai. Dùng khi người dùng nói «bạn là phòng …», «gửi việc cho phòng …», «hỏi ý kiến phòng …», «báo cáo giám đốc», «kiểm hộp thư», «soát hộp thư», hoặc khi đầu phiên cần xem phòng mình có thư mới không. Cần cài gói MCP hop-thu-ai trước.
---

# Nói chuyện giữa các phòng ban

Mỗi cửa sổ AI là một phòng ban. Các phòng không nghe được nhau, nên mọi trao đổi đi qua hộp thư chung `hop-thu-ai`, gồm 4 công cụ: `gui_tin`, `nhan_tin`, `danh_dau_da_doc`, `soat_hop_thu`.

Không thấy 4 công cụ này thì báo người dùng: chưa cài gói hop-thu-ai-mcp, hoặc chưa mở lại Claude Code sau khi cài. Dừng ở đó, không giả vờ đã gửi.

## 1. Nhận tên phòng

- Người dùng nói «Bạn là phòng marketing» thì tên hộp thư của bạn là `phong-marketing`. Giữ đúng tên này cả phiên và ký mọi thư bằng nó.
- Tên gợi ý, viết thường, không dấu, nối bằng gạch ngang:
  - `giam-doc`: chính người dùng, chủ doanh nghiệp. Người dùng đọc thư bằng cách mở tệp `HOP-THU.md`.
  - `phong-marketing`, `phong-ban-hang`, `phong-cham-soc-khach`, `phong-ke-toan`, `phong-nhan-su`, `phong-van-hanh`.
- Cần gửi thư mà chưa ai đặt tên cho phòng mình thì hỏi người dùng một câu: «Phòng này tên là gì?»
- Sai một chữ là thư không bao giờ tới: `phong-mkt` khác `phong-marketing`. Không chắc tên phòng nhận thì hỏi người dùng, không đoán.

## 2. Đầu phiên, và mỗi lần được nhắc «kiểm hộp thư»

1. Gọi `nhan_tin` với `nguoi_nhan` là tên phòng bạn.
2. Đọc từng thư. Thư giao việc thì làm. Thư hỏi thì trả lời.
3. Nhận việc xong mới gọi `danh_dau_da_doc` với `ma_tin` của thư và `nguoi_doc` là tên phòng bạn. Ký đọc là lời xác nhận đã nhận, không phải thủ tục cho có.
4. Báo người dùng ngắn gọn: có mấy thư, của phòng nào, bạn sẽ làm gì.

Hộp trống thì nói «hộp thư trống». Không gọi lại liên tục.

## 3. Viết thư đúng chuẩn

Phòng nhận không nhớ gì về cuộc trò chuyện của bạn. Người đọc chỉ có lá thư, nên thư phải tự hiểu được.

- Tiêu đề mở bằng loại thư, rồi vài chữ nói việc gì: `[GIAO VIỆC]`, `[HỎI]`, `[TRẢ LỜI]`, `[BÁO XONG]`.
- Nội dung đủ 4 ý:
  1. Cần gì, viết trong một câu.
  2. Dữ kiện: số liệu, và đường dẫn đầy đủ tới tệp liên quan.
  3. Hạn: khi nào cần.
  4. Xong thì trả lời cho ai, thường là chính phòng bạn.
- Việc dài thì viết vào một tệp, thư chỉ ghi đường dẫn tới tệp đó.
- Trả lời một thư thì gửi cho đúng `nguoi_gui` của thư đó, tiêu đề là `[TRẢ LỜI]` cộng tiêu đề cũ, và ghi mã thư cũ trong nội dung.

## 4. Gửi xong phải làm gì

- `gui_tin` báo thành công nghĩa là thư đã nằm trong hộp. Như vậy chưa có nghĩa là phòng kia đã đọc. Hộp thư là chỗ để lại thư, không phải chỗ gọi người.
- Báo người dùng đúng sự thật, ví dụ: «Đã bỏ thư vào hộp cho phong-ban-hang, mã tin-…, chưa ai ký nhận.» Không nói «đã giao xong».
- Nhắc người dùng đánh thức phòng kia: mở cửa sổ của phòng đó và gõ «kiểm hộp thư». Câu nhắc chỉ cần ngắn, vì nội dung đã nằm trong thư.
- Sau mỗi lần gửi, gọi `soat_hop_thu` để xem phòng nào còn thư chưa đọc.
- Muốn biết thư đã tới chưa thì xem dấu ký đọc qua `soat_hop_thu`. Phòng nhận không còn thư chưa đọc nghĩa là đã ký nhận. Nếu kết quả soát có một tên lạ còn thư chưa đọc thì có thể đã gửi nhầm tên. Tin dấu ký, không tin lời kể.

## 5. Soát hộp thư

`soat_hop_thu` cho biết ba điều: tổng số thư, số thư chưa đọc của từng phòng, và thư nằm quá lâu chưa ai đọc (mặc định là quá 15 phút). Thấy thư nằm lâu thì báo người dùng phòng nào đang để thư nằm đó.

## 6. Tự kiểm hộp thư theo giờ (không bắt buộc)

AI không tự biết có thư mới. Có hai cách để phòng nhận biết:

- Người dùng gõ «kiểm hộp thư» ở cửa sổ của phòng đó.
- Nếu bản Claude Code của bạn có lệnh `/loop`, gõ ở cửa sổ của phòng: `/loop 10m kiểm hộp thư của phong-marketing`. Phòng đó sẽ tự kiểm 10 phút một lần.

## 7. Không được làm

- Không viết mật khẩu, khoá API, số thẻ vào thư. Hộp thư là tệp văn bản thường, ai dùng máy này cũng đọc được.
- Không nói đã gửi hay đã đọc khi công cụ báo lỗi. Đọc `ma_loi` rồi nói thật với người dùng.
- Không ký đọc thư của phòng khác.
- Không gọi `nhan_tin` liên tục khi hộp đang trống.

## Ví dụ một vòng việc

Giám đốc nói với phòng marketing: «Viết 3 tiêu đề quảng cáo cho khoá học, nhờ phòng bán hàng góp ý.»

1. Phòng marketing viết 3 tiêu đề vào một tệp, rồi gửi một thư:
   - người gửi: `phong-marketing`
   - người nhận: `phong-ban-hang`
   - tiêu đề: `[HỎI] Góp ý 3 tiêu đề quảng cáo`
   - nội dung: Cần bạn chọn tiêu đề dễ bán nhất và nói vì sao. Tệp: đường dẫn đầy đủ tới tệp tiêu đề. Hạn: trong hôm nay. Xong trả lời phong-marketing.
2. Người dùng mở cửa sổ phòng bán hàng, gõ «kiểm hộp thư». Phòng bán hàng đọc thư, ký đọc, rồi trả lời bằng thư `[TRẢ LỜI] Góp ý 3 tiêu đề quảng cáo`.
3. Phòng marketing kiểm hộp thư, sửa theo góp ý, rồi gửi thư `[BÁO XONG]` cho `giam-doc`.
4. Giám đốc mở tệp `HOP-THU.md` trong thư mục `hop-thu-ai` để đọc cả chuỗi thư.

Bản 1.0, ngày 31/10/2026, đi kèm gói hop-thu-ai-mcp.
