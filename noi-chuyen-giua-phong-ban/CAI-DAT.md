# Cài skill «nói chuyện giữa các phòng ban»

Bạn cần cài gói hộp thư chung hop-thu-ai-mcp trước. Skill này dạy các cửa sổ AI cách dùng hộp thư đó như các phòng ban trong một công ty.

## Máy Mac

1. Lấy thư mục `noi-chuyen-giua-phong-ban` về máy tính: nếu có tệp zip riêng của gói thì bấm đúp; nếu tải từ GitHub thì bấm đúp tệp vừa tải rồi vào thư mục `claude-master-bai-tap-main` lấy `noi-chuyen-giua-phong-ban`. Máy tính đã tự giải nén thì mở thẳng thư mục vừa có.
2. Mở Terminal, gõ `cd`, thêm một dấu cách, kéo thư mục `noi-chuyen-giua-phong-ban` thả vào cửa sổ Terminal, rồi bấm Enter.
3. Dán lệnh này rồi bấm Enter:

```
mkdir -p ~/.claude/skills && cp -R "$PWD" ~/.claude/skills/
```

## Máy Windows

1. Bấm chuột phải vào tệp zip, chọn Extract All; nếu tải từ GitHub thì vào thư mục `claude-master-bai-tap-main` vừa giải nén, thấy hai lớp cùng tên thì vào tới lớp có các thư mục bài, để lấy `noi-chuyen-giua-phong-ban`.
2. Mở thư mục `noi-chuyen-giua-phong-ban`, bấm vào thanh địa chỉ, gõ `cmd` rồi bấm Enter.
3. Dán lệnh này rồi bấm Enter:

```
xcopy /E /I /Y "%cd%" "%USERPROFILE%\.claude\skills\noi-chuyen-giua-phong-ban"
```

## Sau khi cài

- Tắt Claude Code rồi mở lại.
- Mở mấy cửa sổ Claude Code, mỗi cửa sổ là một phòng. Nói với cửa sổ thứ nhất: «Bạn là phòng marketing, kiểm hộp thư.» Nói với cửa sổ thứ hai: «Bạn là phòng bán hàng, kiểm hộp thư.»
- Muốn gọi skill bằng lệnh thì gõ `/noi-chuyen-giua-phong-ban`.
