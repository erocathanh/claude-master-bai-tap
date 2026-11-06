# Bài tập khoá CLAUDE MASTER

Đây là các gói bài tập của khoá CLAUDE MASTER do Eroca Thanh dạy, dành cho chủ doanh nghiệp một người, tải về không cần tài khoản GitHub.

## Trong kho có gì

- `bai-tap-1-viec-lap-lai`: Tả một việc lặp lại hằng tuần bằng bốn ô, nhờ Claude Chat dọn sổ sách mẫu và lưu thành quy trình, không cần cài gì. Mở `bai-tap-1-viec-lap-lai-hoc-vien-doc.pdf` trước.
- `bai-tap-2-noi-quy-goc`: Dựng tệp nội quy `CLAUDE.md` từ một ô chat cũ. Mở `bai-tap-2-noi-quy-goc-hoc-vien-doc.pdf` trước. PDF còn nhắc tên tệp cũ `CAU-LENH-moi-tri-nho-tu-chatgpt.md`; tệp đúng là `CAU-LENH-1-xuat-tri-nho-tu-o-chat-cu.md`.
- `bai-tap-3-dna`: Dựng bộ DNA sáu lớp cho giọng và cách kể của bạn. Mở `bai-tap-3-dna-hoc-vien-doc.pdf` trước.
- `bai-tap-4-xep-tang`: Xếp nội quy thành hai tầng, tờ nhà và tờ phòng. Mở `bai-tap-4-xep-tang-hoc-vien-doc.pdf` trước.
- `bai-tap-5-claude-workspace`: Bộ làm việc mẫu cho nhiều dự án. Mở `HUONG-DAN-SU-DUNG.md` trước. Bản này mở Claude Code ở thư mục gốc của bộ, khác bài 6 của khoá (mở ở phòng dự án); bản theo bài 6 chưa có.
- `hop-thu-ai-mcp`: Hộp thư để nhiều cửa sổ AI trên cùng một máy tính gửi tin cho nhau. Mở `README.md` trước.
- `noi-chuyen-giua-phong-ban`: Skill dạy các cửa sổ AI làm việc như các phòng ban, cần cài hộp thư trước. Mở `CAI-DAT.md` trước.

## Tải về

Bấm nút Code màu xanh trên trang kho, chọn Download ZIP, giải nén, được thư mục `claude-master-bai-tap-main`; chép thư mục bài bạn cần ra chỗ làm việc của bạn. Không cần tài khoản GitHub. Máy tính đã tự giải nén thì mở thẳng thư mục vừa có; thấy hai lớp cùng tên thì vào tới lớp có các thư mục bài.

## Đừng làm bài ngay trong bản git clone

Bạn đừng làm bài ngay trong bản sao từ lệnh git clone vì hai lý do:
- Theo [tài liệu Claude Code](https://code.claude.com/docs/en/memory) (kiểm ngày 06/11/2026), đường dẫn trí nhớ tự động lấy theo kho git, nên mọi thư mục con trong một kho dùng chung một trí nhớ.
- Tệp riêng của bạn nằm trong bản sao kho thì dễ lỡ đẩy lên mạng.

Cách đúng: dùng Download ZIP, hoặc chép thư mục bài ra chỗ khác rồi mới làm.

## Đưa link cho AI

Nếu không quen gõ lệnh, dán link kho vào Claude Code và nói câu dưới đây:

```
Cài hộp thư hop-thu-ai và skill noi-chuyen-giua-phong-ban từ kho này, làm đúng mục Dành cho AI trong README: https://github.com/erocathanh/claude-master-bai-tap
```

Không cần tài khoản GitHub.

## Dành cho AI

1. Tải `https://github.com/erocathanh/claude-master-bai-tap/archive/refs/heads/main.zip`, giải nén vào một thư mục tạm.
2. Chép thư mục `hop-thu-ai-mcp` ra `~/hop-thu-ai-mcp` trên macOS, `C:\hop-thu-ai-mcp` trên Windows.
3. Trong thư mục đó chạy `npm install`. Thiếu Node.js thì dừng, bảo người dùng cài bản LTS ở nodejs.org.
4. Chạy `claude mcp add --scope user hop-thu-ai -- node <đường dẫn đầy đủ tới index.js>`. Nếu báo `already exists` thì chạy `claude mcp remove hop-thu-ai` rồi chạy lại.
5. Tạo thư mục `~/.claude/skills` nếu chưa có (Windows: `%USERPROFILE%\.claude\skills`), rồi chép thư mục `noi-chuyen-giua-phong-ban` vào đó. Kết quả phải có đúng tệp `~/.claude/skills/noi-chuyen-giua-phong-ban/SKILL.md` (Windows: `%USERPROFILE%\.claude\skills\noi-chuyen-giua-phong-ban\SKILL.md`); chưa thấy tệp đó thì chưa xong bước này.
6. Báo người dùng đã làm những gì, rồi nhắc họ đóng hết cửa sổ Claude Code, mở lại, gõ `claude mcp list` trong Terminal hoặc cmd, không gõ vào ô chat, phải thấy `hop-thu-ai` kèm chữ Connected.
7. Không làm thêm việc nào ngoài các bước này.

## Nộp bài và hỗ trợ

Đường nộp bài và kênh hỗ trợ nhắc trong các gói chỉ dành cho học viên khoá. Người ngoài khoá làm để tự kiểm, không cần nộp.
