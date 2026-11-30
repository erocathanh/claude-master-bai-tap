# Bài tập khoá CLAUDE MASTER

Đây là các gói bài tập của khoá CLAUDE MASTER do Eroca Thanh dạy, dành cho chủ doanh nghiệp một người, tải về không cần tài khoản GitHub.

## Trong kho có gì

- `bai-tap-1-viec-lap-lai`: Tả một việc lặp lại hằng tuần bằng bốn ô, nhờ Claude Chat dọn sổ sách mẫu và lưu thành quy trình, không cần cài gì. Mở `bai-tap-1-viec-lap-lai-hoc-vien-doc.pdf` trước.
- `bai-tap-2-noi-quy-goc`: Dựng tệp nội quy `CLAUDE.md` từ một ô chat cũ. Mở `bai-tap-2-noi-quy-goc-hoc-vien-doc.pdf` trước. PDF còn nhắc tên tệp cũ `CAU-LENH-moi-tri-nho-tu-chatgpt.md`; tệp đúng là `CAU-LENH-1-xuat-tri-nho-tu-o-chat-cu.md`.
- `bai-tap-3-dna`: Dựng bộ DNA sáu lớp cho giọng và cách kể của bạn. Mở `bai-tap-3-dna-hoc-vien-doc.pdf` trước.
- `bai-tap-4-xep-tang`: Xếp nội quy thành hai tầng, tờ nhà và tờ phòng. Mở `bai-tap-4-xep-tang-hoc-vien-doc.pdf` trước.
- `bai-tap-5-claude-workspace`: Bộ làm việc mẫu cho nhiều dự án. Mở `HUONG-DAN-SU-DUNG.md` trước. Bản này mở Claude Code ở thư mục gốc của bộ, khác bài giảng 6 của khoá (mở ở phòng dự án); bản theo bài giảng 6 chưa có.
- `bai-tap-6-ho-so-khach-zalo`: Đọc tin nhắn Zalo bằng trình duyệt có sẵn trong app Claude Desktop (thẻ Code) hoặc tập trên dữ liệu mẫu, phân loại bốn nhóm, soạn câu hỏi 9 ô chờ bạn duyệt, dựng hai hồ sơ và tường thẻ dán khách hàng 3×3. Mở `bai-tap-6-ho-so-khach-zalo-hoc-vien-doc.pdf` trước.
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
Cài hộp thư hop-thu-ai và skill noi-chuyen-giua-phong-ban từ kho này, làm đúng mục Dành cho AI — cài hộp thư trong README: https://github.com/erocathanh/claude-master-bai-tap
```

Không cần tài khoản GitHub.

## Dành cho AI — làm bài tập

Các bước dưới đây dành cho AI trong Claude Code để cùng bạn làm bài tập.

1. AI hỏi bạn dùng macOS hay Windows. Chỗ làm bài là thư mục `CLAUDE-MASTER`: `~/CLAUDE-MASTER` trong thư mục nhà trên macOS, hoặc `C:\CLAUDE-MASTER` trên Windows, như gói bài 2 hướng dẫn.
2. AI tải `https://github.com/erocathanh/claude-master-bai-tap/archive/refs/heads/main.zip`, giải nén vào một thư mục tạm, rồi chép thư mục bài đang làm ra chỗ làm bài ở bước 1. Không làm bài trong bản git clone, tức bản sao tạo bằng lệnh `git clone`. Xem lý do ở mục «Đừng làm bài ngay trong bản git clone».
3. AI cùng bạn làm lần lượt từ bài 1 tới bài 6, bắt đầu từ bài 1, vì bài sau dùng kết quả bài trước. Mỗi bài, AI mở tệp hướng dẫn và làm theo đúng các bước trong đó. PDF là tệp hướng dẫn mở bằng trình xem tài liệu. Bài 1 tới bài 4 và bài 6 dùng PDF có tên kết thúc bằng `-hoc-vien-doc.pdf`; bài 5 dùng `HUONG-DAN-SU-DUNG.md`.
4. Trước mỗi bước, AI giải thích ngắn bằng lời dễ hiểu: sắp làm gì, vì sao, cần bạn đưa gì. Thuật ngữ nào dùng lần đầu thì giải nghĩa ngay.
5. Bài 1 làm trên Claude Chat ở trình duyệt. AI chỉ hướng dẫn để bạn tự làm, không làm thay.
6. Riêng bài 6:
   - Mở Claude Code trong app Claude Desktop (thẻ Code), vì cần trình duyệt có sẵn ở đó.
   - Bạn tự quét mã QR Zalo; AI không chụp, không đọc màn mã QR.
   - AI chỉ đọc, chỉ gửi tin cho khách khi bạn duyệt đúng câu đó.
   - Muốn tập trước thì chạy trên thư mục `du-lieu-mau/` của gói.
   - Dữ liệu khách lưu trong `du-lieu-rieng/`, không đẩy lên mạng.
7. Bước nào cần thông tin của bạn, AI dừng lại hỏi. Thông tin có thể là việc kinh doanh, ô chat cũ hoặc câu trả lời DNA. DNA là bộ sáu lớp mô tả giọng và cách kể của bạn trong gói bài 3. AI không tự đoán, không bịa. Gặp cửa dừng trong câu lệnh của bài, như chờ bạn gõ «xong» hoặc «ghi», AI dừng đúng chỗ đó.
8. AI không cài hộp thư `hop-thu-ai` hay skill nào khi bạn chưa yêu cầu. Skill là một gói hướng dẫn cài vào Claude để nó làm một việc theo quy trình.
9. AI không đưa thông tin riêng của bạn ra ngoài máy. Không đẩy tệp nào lên mạng.
10. Xong mỗi bài, AI:
   - Báo đã tạo tệp nào và ở đâu.
   - Nhắc bạn tự soát theo danh sách ĐẠT trong tệp hướng dẫn.
   - Nhắc nộp theo đường ghi trong gói, nếu bạn là học viên khoá.
   - Hỏi bạn có làm tiếp bài sau không.

## Dành cho AI — cài hộp thư

1. Tải `https://github.com/erocathanh/claude-master-bai-tap/archive/refs/heads/main.zip`, giải nén vào một thư mục tạm.
2. Chép thư mục `hop-thu-ai-mcp` ra `~/hop-thu-ai-mcp` trên macOS, `C:\hop-thu-ai-mcp` trên Windows.
3. Trong thư mục đó chạy `npm install`. Thiếu Node.js thì dừng, bảo người dùng cài bản LTS ở nodejs.org.
4. Chạy `claude mcp add --scope user hop-thu-ai -- node <đường dẫn đầy đủ tới index.js>`. Nếu báo `already exists` thì chạy `claude mcp remove hop-thu-ai` rồi chạy lại.
5. Tạo thư mục `~/.claude/skills` nếu chưa có (Windows: `%USERPROFILE%\.claude\skills`), rồi chép thư mục `noi-chuyen-giua-phong-ban` vào đó. Kết quả phải có đúng tệp `~/.claude/skills/noi-chuyen-giua-phong-ban/SKILL.md` (Windows: `%USERPROFILE%\.claude\skills\noi-chuyen-giua-phong-ban\SKILL.md`); chưa thấy tệp đó thì chưa xong bước này.
6. Báo người dùng đã làm những gì, rồi nhắc họ đóng hết cửa sổ Claude Code, mở lại, gõ `claude mcp list` trong Terminal hoặc cmd, không gõ vào ô chat, phải thấy `hop-thu-ai` kèm chữ Connected.
7. Không làm thêm việc nào ngoài các bước của mục này.

## Nộp bài và hỗ trợ

Đường nộp bài và kênh hỗ trợ nhắc trong các gói chỉ dành cho học viên khoá. Người ngoài khoá làm để tự kiểm, không cần nộp.
