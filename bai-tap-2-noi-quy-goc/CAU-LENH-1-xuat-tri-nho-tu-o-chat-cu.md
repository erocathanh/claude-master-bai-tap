# CÂU LỆNH 1 — XUẤT TRÍ NHỚ TỪ Ô CHAT CŨ

> Đây là câu lệnh đầu tiên của bài tập 2.
> Có hai câu lệnh:
> **① tệp này** — dán vào ô chat cũ ở ChatGPT hoặc Gemini để xuất ra nguyên liệu thật về dự án của bạn.
> **② câu lệnh 2** — dùng để hướng dẫn Claude Code dựng tệp `CLAUDE.md` từ nguyên liệu đó.

## Dùng ở đâu

Dán vào một ô chat cũ — nơi bạn đã làm việc thật nhiều tháng nay. Ô mới mở thì chưa có bối cảnh để xuất.
Câu lệnh viết bằng tiếng Anh để máy trả lời chính xác hơn; bản xuất vẫn giữ nguyên chữ tiếng Việt bạn đã dùng.

## ĐỌC TRƯỚC KHI DÁN — bản xuất này là của riêng bạn

Câu lệnh cố ý xin nguyên liệu cho hai mục: Về dự án và Điều cấm.

Để bảo đảm an toàn, tuyệt đối KHÔNG ghi lại các thông tin riêng tư sau đây:
- Họ tên đầy đủ của người thân
- Tên và ngày sinh của con
- Tên trường, tên lớp, tên thầy cô của con
- Địa chỉ nhà
- Số điện thoại
- Ngày sinh
- Số hộ chiếu hay giấy tờ tuỳ thân
- Địa chỉ thư điện tử cá nhân
- Lương, thu nhập, chi phí sinh hoạt
- Tình trạng sức khoẻ
- Chuyện gia đình

KHÔNG dán bản xuất có chứa những thông tin trên vào bài nộp, vào nhóm lớp, hoặc chỗ nào người khác đọc được.
Lưu nó ở chỗ riêng trên máy bạn. Tệp nguyên liệu này chỉ là nguyên liệu thô để bạn làm việc, không phải bài nộp.
Tệp nộp cuối cùng là bản sao của `CLAUDE.md` đã được lọc sạch thông tin riêng tư.

📌 Phân biệt cho đúng: mật khẩu là BÍ MẬT, tên con là RIÊNG TƯ. Cả hai đều KHÔNG được lên bài nộp, nhưng loại thứ hai dễ lọt hơn vì nó trông không giống một bí mật.

## Câu lệnh để bạn chép nguyên

```text
Export all stored context, instructions, and preferences you have learned about me from our past conversations that are relevant to these two sections:

1. **Về dự án (About the Project)**: Who my business/project is for, what products or services I provide, and my tone of voice when speaking to customers.
2. **Điều cấm (Prohibitions)**: Specific things you must NOT do (e.g., changing product prices, changing shipping partners, using overly technical jargon with customers, etc.).

For any area where you do not have clear evidence or memories from our conversations, write "CHƯA RÕ — chủ tự điền".

CRITICAL SAFETY RULES:
Do NOT include any private or sensitive personal information in the output, even if it is in your memory. Absolutely do NOT write:
- Full names of family members or relatives
- Names or birthdates of children
- Names of schools, classes, or teachers of my children
- Home address
- Phone numbers
- Personal birthdate
- Passport or ID numbers
- Personal email addresses
- Salary, income, or living expenses
- Health conditions
- Private family matters

Format:
If possible, generate a downloadable file named "nguyen-lieu-noi-quy.md". If this interface cannot create a downloadable file, please output the contents clearly within a single markdown code block so I can copy it, and explicitly state that you cannot generate the file.
Use section headers "## Về dự án" and "## Điều cấm" for the output.
```

## Sau khi dán

- Máy trả về một khối trong khung hoặc một tệp tải về có tên `nguyen-lieu-noi-quy.md`. Nếu máy không tạo được tệp, hãy chép nội dung trong khung và lưu thành tệp `nguyen-lieu-noi-quy.md` trên máy bạn.
- Xong bước này, bạn mới sang câu lệnh 2 để dựng `CLAUDE.md`.
