# CÂU LỆNH DỰNG NỘI QUY TỪ CỬA SỔ CHAT CŨ

## Dùng ở đâu

Bạn dán nguyên câu lệnh dưới đây vào cửa sổ Claude Code khi làm việc trong thư mục `CLAUDE-MASTER`. Chưa có thư mục `CLAUDE-MASTER` thì tạo trong thư mục nhà của bạn. Đặt thư mục `bai-tap-3-noi-quy-goc` và tệp `nguyen-lieu-noi-quy.md` ngay trong `CLAUDE-MASTER` trước khi dán.

Mỗi phiên làm việc chỉ được sử dụng những gì thực sự nhìn thấy trong tệp nguyên liệu `nguyen-lieu-noi-quy.md` và tệp mẫu `bai-tap-3-noi-quy-goc/MAU-CLAUDE.md`. Nó KHÔNG được tự ý suy đoán hay bịa đặt thông tin.

## Câu lệnh để bạn chép nguyên

```text
Bạn là một trợ lý AI vận hành qua Claude Code. Hãy giúp tôi tạo tệp CLAUDE.md từ tệp nguyên liệu "nguyen-lieu-noi-quy.md" và tệp mẫu "bai-tap-3-noi-quy-goc/MAU-CLAUDE.md" theo đúng các bước nghiêm ngặt sau:

Bước 1: Rà soát thông tin riêng tư (Cửa dừng 1 - "xong")
- Hãy đọc tệp "nguyen-lieu-noi-quy.md" và rà soát kỹ. Tìm mọi dòng chứa thông tin riêng tư như: tên người thân, tên và ngày sinh của con, tên trường, địa chỉ nhà, số điện thoại, ngày sinh, giấy tờ, thư điện tử cá nhân, lương, sức khoẻ, chuyện gia đình.
- Liệt kê toàn bộ các dòng nghi ngờ chứa thông tin riêng tư này lên màn hình để tôi kiểm tra.
- Sau đó, hãy DỪNG LẠI và yêu cầu tôi làm sạch tệp nguyên liệu. Hãy đợi cho đến khi tôi gõ chữ "xong" mới được tiếp tục sang Bước 2.

Bước 2: Dựng nội dung và chờ duyệt (Cửa dừng 2 - "ghi")
- Sau khi tôi gõ "xong", hãy đọc lại tệp "nguyen-lieu-noi-quy.md" đã làm sạch và đọc tệp mẫu "bai-tap-3-noi-quy-goc/MAU-CLAUDE.md".
- Hãy dựng nội dung cho tệp CLAUDE.md mới bằng cách:
  1. Chỉ điền thông tin vào hai mục "## Về dự án" và "## Điều cấm" dựa trên nguyên liệu đã chắt lọc. Xoá bỏ các dòng gợi ý trong ngoặc vuông [ ] ở hai mục này. Đối với mục "## Điều cấm", phải có ít nhất ba điều cấm cụ thể (ví dụ: không tự ý đổi giá sản phẩm, không tự ý đổi đơn vị giao hàng, không dùng từ chuyên môn phức tạp...). Nếu không tìm thấy thông tin cụ thể, ghi "CHƯA RÕ — chủ tự điền".
  2. GIỮ NGUYÊN 100% mục "## Cách làm việc" gồm đúng 6 luật có sẵn từ tệp mẫu. Không thêm bớt bất kỳ chữ nào ở mục này.
  3. GIỮ NGUYÊN dòng con trỏ ở cuối tệp mẫu (dòng "[Dòng con trỏ — giữ nguyên dòng này, bài sau sẽ dạy cách điền]"). Không điền bất kỳ thông tin nào vào đây.
- Sau khi dựng xong bản thảo, KHÔNG được ghi tệp ngay. Hãy hiển thị toàn bộ nội dung bản thảo lên màn hình để tôi duyệt.
- Hãy DỪNG LẠI và hỏi tôi: "Bạn có đồng ý ghi tệp không? Hãy gõ 'ghi' để xác nhận." Đợi cho đến khi tôi gõ chữ "ghi" mới thực hiện ghi tệp.

Bước 3: Ghi tệp đích
- Khi tôi đã gõ "ghi", hãy tạo tệp CLAUDE.md và lưu NGAY TRONG thư mục CLAUDE-MASTER hiện tại (không đặt trong thư mục con hay thư mục khác).
- Báo cáo rõ ràng rằng tệp CLAUDE.md đã được ghi thành công.
```

## Sau khi tạo tệp thành công

Bạn chưa dùng ngay.

Mở `CLAUDE.md` ra và đọc lại từng dòng. Chỗ nào đúng thì giữ. Chỗ nào AI nhớ nhầm hoặc ghi `CHƯA RÕ — chủ tự điền` thì tự điền lại cho đúng bối cảnh của bạn.

Đặc biệt soi kỹ tên sản phẩm, khách hàng, giá cả và những chuyện AI tự suy diễn. Đây là những chỗ dễ bị mượn nhầm từ một bối cảnh khác.

Khi đã duyệt xong và bảo đảm tệp nằm đúng vị trí:
```text
Windows: C:\CLAUDE-MASTER\CLAUDE.md (hoặc D:\CLAUDE-MASTER\CLAUDE.md nếu bạn để ở ổ D)
MacBook: ~/CLAUDE-MASTER/CLAUDE.md
```

Tên tệp phải là `CLAUDE.md`, giữ nguyên chữ hoa và dấu chấm. Sau đó, hãy tạo một bản sao tên là `bai-tap-2_[ten].md` (ví dụ: `bai-tap-2_nguyen-van-an.md`) để nộp bài.
Đường nộp và tên tệp nộp giữ số cũ để bài đã nộp không lạc.


## Ghi chú về ba phần của nội quy

Thanh giữ cấu trúc tinh gọn gồm ba phần vì mỗi phần đóng vai trò cốt lõi khác nhau:

Mục "Về dự án" thiết lập bối cảnh chung nhanh nhất cho trợ lý AI (làm cho ai, sản phẩm là gì, giọng nói ra sao).

Mục "Điều cấm" đặt ra ranh giới cứng (ít nhất ba điều cụ thể) để trợ lý AI tuyệt đối KHÔNG bao giờ tự ý vượt qua hoặc làm sai lệch chính sách của bạn.

Mục "Cách làm việc" gồm đúng 6 luật có sẵn để chuẩn hoá quy trình làm việc, báo cáo, quản lý nguồn dữ liệu và tránh suy diễn bừa bãi.

Hai cửa dừng "xong" và "ghi" trong câu lệnh là các cổng kiểm soát an toàn nghiêm ngặt. Cửa dừng "xong" giúp bạn soát thông tin riêng tư trước khi đi tiếp. Cửa dừng "ghi" buộc bạn phải duyệt lại toàn bộ bản thảo trước khi ghi tệp. Phép kiểm soát này đánh thẳng vào rủi ro AI mượn nhầm chi tiết từ bối cảnh khác mà bài học đang dạy.
