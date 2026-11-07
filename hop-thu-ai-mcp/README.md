# Hộp thư AI (hop-thu-ai)

Hộp thư AI giúp nhiều cửa sổ AI trên cùng một máy tính, ví dụ hai cửa sổ Claude Code, gửi tin nhắn cho nhau qua một thư mục chung. Mỗi AI có thêm bốn công cụ: gửi tin, nhận tin, ký đã đọc và soát hộp thư, còn bạn đọc được mọi tin trong một tệp văn bản.

## Bạn cần có

- Node.js bản LTS, tải ở nodejs.org (chọn nút LTS, cài như phần mềm thường). Kiểm tra bằng lệnh `node -v`: thấy số phiên bản là được.
- Claude Code đã cài và đăng nhập. Kiểm tra bằng lệnh `claude --version`.
- Terminal là cửa sổ gõ lệnh: trên macOS là ứng dụng Terminal, trên Windows là Command Prompt (cmd).

Gói này là một MCP server: một chương trình nhỏ chạy kèm ứng dụng AI để cho AI thêm công cụ.

## Cài trên macOS

1. Lấy thư mục `hop-thu-ai-mcp` về máy tính: nếu có tệp zip riêng của gói thì bấm đúp; nếu tải từ GitHub thì bấm đúp tệp vừa tải rồi vào thư mục `claude-master-bai-tap-main` lấy `hop-thu-ai-mcp`. Máy tính đã tự giải nén thì mở thẳng thư mục vừa có. Kéo `hop-thu-ai-mcp` vào thư mục nhà của bạn rồi mới làm tiếp.
2. Mở Terminal: bấm Cmd + Space, gõ Terminal, bấm Enter.
3. Gõ `cd` và một dấu cách, kéo thư mục `hop-thu-ai-mcp` từ Finder thả vào cửa sổ Terminal, rồi bấm Enter.
4. Cài thư viện cần thiết (máy cần có mạng): gõ `npm install` rồi bấm Enter.
5. Đăng ký với Claude Code. Gõ dòng dưới, nhớ để một dấu cách sau chữ `node`, và chưa bấm Enter:

   ```
   claude mcp add --scope user hop-thu-ai -- node
   ```

   Kéo tệp `index.js` trong thư mục `hop-thu-ai-mcp` từ Finder thả vào cửa sổ Terminal. Đường dẫn đầy đủ của tệp sẽ tự hiện ra sau chữ `node`. Giờ mới bấm Enter.

## Cài trên Windows

1. Bấm chuột phải vào tệp zip, chọn Extract All; nếu tải từ GitHub thì vào thư mục `claude-master-bai-tap-main` vừa giải nén, thấy hai lớp cùng tên thì vào tới lớp có các thư mục bài; đặt thư mục `hop-thu-ai-mcp` vào chỗ bạn sẽ để lâu dài, ví dụ `C:\hop-thu-ai-mcp`. Bên trong phải thấy tệp `index.js`.
2. Mở thư mục đó trong File Explorer, bấm vào thanh địa chỉ, gõ `cmd` rồi bấm Enter. Cửa sổ Command Prompt mở ra, đứng sẵn trong thư mục đó.
3. Cài thư viện cần thiết (máy cần có mạng): gõ `npm install` rồi bấm Enter.
4. Đăng ký với Claude Code. Gõ dòng dưới, nhớ để một dấu cách sau chữ `node`, và chưa bấm Enter:

   ```
   claude mcp add --scope user hop-thu-ai -- node
   ```

   Kéo tệp `index.js` từ File Explorer thả vào cửa sổ cmd. Đường dẫn đầy đủ của tệp sẽ tự hiện ra sau chữ `node`. Giờ mới bấm Enter.

   Nếu không kéo thả được, gõ đủ đường dẫn trong ngoặc kép, ví dụ:

   ```
   claude mcp add --scope user hop-thu-ai -- node "C:\hop-thu-ai-mcp\index.js"
   ```

Nếu bạn dùng PowerShell và gặp lỗi «running scripts is disabled», hãy làm lại bằng cmd như bước 2.

## Sau khi đăng ký (macOS và Windows)

- `--scope user` giúp mọi cửa sổ Claude Code trên máy đều thấy cùng một hộp thư.
- Đóng hết các cửa sổ Claude Code rồi mở lại. Chỉ phiên MỚI mới nạp công cụ mới.
- Gõ `claude mcp list` trong Terminal hoặc cmd, không gõ vào ô chat của Claude Code, rồi bấm Enter: bạn phải thấy dòng `hop-thu-ai` kèm chữ Connected.
- Nếu thấy Failed: kiểm tra lại `node -v`, chạy lại `npm install` trong thư mục `hop-thu-ai-mcp`, và xem đường dẫn tới `index.js` đã đúng chưa.
- Nếu lệnh đăng ký báo `already exists`: gõ `claude mcp remove hop-thu-ai`, rồi đăng ký lại.
- Để thư mục `hop-thu-ai-mcp` ở yên sau khi đăng ký. Dời đi thì sẽ thấy Failed; khi đó gỡ rồi đăng ký lại với đường dẫn mới.

## Gửi tin giữa các AI

1. Mở hai cửa sổ Claude Code, ở thư mục nào cũng được.
2. Đặt tên cho từng cửa sổ. Nói với cửa sổ thứ nhất: «Bạn tên là may-a». Nói với cửa sổ thứ hai: «Bạn tên là may-b».
3. Ở cửa sổ A, nói: «Gửi tin cho may-b, tiêu đề Xong bài 1, nội dung Mình vừa làm xong bài 1, nhờ bạn kiểm tra giúp.»
4. Ở cửa sổ B, nói: «Kiểm hộp thư của may-b rồi ký đã đọc.»
5. Lần đầu dùng, Claude Code hỏi có cho phép công cụ `hop-thu-ai` không: chọn Yes.

Mấy điều nên biết:

- AI không tự biết khi có thư mới. Bạn nhắc nó: «kiểm hộp thư của may-b».
- Tên viết hoa hay thường, có dấu hay không dấu đều như nhau: «Máy B» và «may-b» là cùng một hộp thư.
- Tin đã ký đọc sẽ không hiện lại. Muốn xem lại, nói: «xem lại các tin gần nhất của may-b, kể cả tin đã đọc».
- Muốn xem tổng quan (bao nhiêu tin, ai chưa đọc tin nào), nói: «soát hộp thư».

## Tin nhắn nằm ở đâu

Thư mục `hop-thu-ai` trong thư mục người dùng của bạn. Thư mục này tự tạo khi có tin đầu tiên.

- macOS: `~/hop-thu-ai`
- Windows: `%USERPROFILE%\hop-thu-ai`

Bên trong có:

- `HOP-THU.md`: mọi tin nhắn, viết cho người đọc.
- `hop-thu.jsonl`: bản gốc cho máy đọc. Đừng sửa tay.
- `da-doc.json`: sổ ghi tin nào đã được đọc.
- `.khoa` và `.chuong-bao`: tệp ẩn, máy dùng để xếp lượt ghi và báo có thư mới.

Mở tệp `HOP-THU.md` để đọc:

- macOS: gõ `open -e ~/hop-thu-ai/HOP-THU.md` trong Terminal rồi bấm Enter.
- Windows: gõ `%USERPROFILE%\hop-thu-ai` vào thanh địa chỉ File Explorer, bấm Enter, rồi mở `HOP-THU.md` bằng Notepad.

Muốn lưu ở thư mục khác: đặt biến môi trường `HOP_THU_AI_DIR` trỏ tới thư mục đó, và đặt giống nhau cho mọi ứng dụng AI, nếu không chúng sẽ không thấy tin của nhau.

## Dùng với ứng dụng AI khác

Ứng dụng có hỗ trợ MCP và cấu hình bằng tệp JSON (ví dụ Claude Desktop, Cursor, Antigravity) thì thêm đoạn này vào tệp cấu hình MCP của ứng dụng:

```json
{
  "mcpServers": {
    "hop-thu-ai": {
      "command": "node",
      "args": ["C:\\hop-thu-ai-mcp\\index.js"]
    }
  }
}
```

- Thay đường dẫn trong `args` bằng đường dẫn đầy đủ tới `index.js` của bạn. Trên Windows, mỗi dấu `\` viết thành `\\`. Trên macOS, kéo `index.js` vào Terminal để thấy đường dẫn rồi chép vào.
- Nếu ứng dụng báo không tìm thấy node: thay `"node"` bằng đường dẫn đầy đủ của node, xem bằng lệnh `which node` (macOS) hoặc `where node` (Windows).
- Mọi ứng dụng dùng chung thư mục `hop-thu-ai`, nên AI ở ứng dụng này đọc được tin AI ở ứng dụng kia gửi.

## Gỡ bỏ

```
claude mcp remove hop-thu-ai
```

Lệnh này chỉ gỡ công cụ khỏi Claude Code. Thư mục tin nhắn `hop-thu-ai` vẫn còn; bạn tự xoá nếu không cần nữa. Sau khi gỡ, bạn cũng có thể xoá thư mục `hop-thu-ai-mcp`.
