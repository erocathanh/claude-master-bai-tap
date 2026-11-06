# Hướng dẫn ghép tệp CLAUDE-MASTER v3

## G1. Trước khi làm (Sao lưu)
- Nén toàn bộ thư mục `CLAUDE-MASTER` cũ thành một tệp `.zip`, đặt tên có chứa ngày hiện tại để sao lưu.
- Chép bộ mẫu mới này ra một vị trí khác. Tuyệt đối **KHÔNG** kéo thả chép đè trực tiếp lên thư mục cũ. Nếu Finder hỏi, chọn "Giữ cả hai" (Keep Both), không chọn "Thay thế" (Replace).

## G2. Ghép CLAUDE.md từ Bài 2
- Sao chép nguyên văn bốn mục (`BỐI CẢNH` · `PHẦN MỀM VÀ CHỖ LƯU` · `QUY ƯỚC` · `LỆNH HAY DÙNG`) và dòng con trỏ ở cuối (nếu có) từ tệp `CLAUDE.md` cũ của bạn.
- Dán chúng vào ngay **ĐẦU** tệp `CLAUDE.md` của bộ mẫu mới. Giữ nguyên toàn bộ nội dung mẫu có sẵn, không tạo tệp `CLAUDE.md` thứ hai.

## G3. Chuyển đổi từ bản cũ dùng CURRENT.md
Nếu bạn đang dùng bộ mẫu cũ có tệp `CURRENT.md`, hãy thực hiện chuyển đổi như sau:
- `CURRENT.md` → chuyển sang dùng **`CLAUDE-MASTER/BANG-DIEU-KHIEN.md`** làm nguồn trạng thái duy nhất.
- "Dự án đang thực hiện" → chuyển thành các việc có `status: đang` trong `CLAUDE-MASTER/BANG-DIEU-KHIEN.md`.
- "Bước tiếp theo" → ghi vào câu mô tả sau status của việc đó trong `CLAUDE-MASTER/BANG-DIEU-KHIEN.md`.
- "Việc cần làm" trong `DU-AN.md` → trở thành bản xem Claude Code sinh lại từ `CLAUDE-MASTER/BANG-DIEU-KHIEN.md` khi bạn hỏi.
- Chuyển từng dự án đang làm thành một khối việc trong `CLAUDE-MASTER/BANG-DIEU-KHIEN.md`, giữ nguyên nội dung bạn đã điền.
- Di dời tệp `CURRENT.md` cũ vào thư mục `CLAUDE-MASTER/LUU-TRU/` để lưu trữ chỉ đọc, không ghi thêm vào đó.

## G4. Gộp các tệp cấu hình khác
Nếu thư mục cũ của bạn đã có `STATE.md`, `MEMORY.md` (tên cũ tiếng Anh) hoặc thư mục `.claude/`, thì gộp nội dung đã điền lần lượt vào `CLAUDE-MASTER/BANG-DIEU-KHIEN.md`, `CLAUDE-MASTER/BO-NHO.md` và `.claude/` của bộ mẫu mới:
- So sánh từng mục, gộp phần nội dung bạn đã điền vào tệp mới của bộ mẫu.
- Không ghi đè làm mất phần cấu hình mới của bộ mẫu (như Mục 9 trong `CLAUDE-MASTER/CLAUDE.md`, `.claude/settings.json`, và `.claude/skills/`).

## G5. Cách lùi lại (Revert)
- Nếu gặp lỗi hoặc muốn làm lại, xoá thư mục mới đi và giải nén lại bản sao lưu đã tạo ở bước G1.

## G6. Kiểm tra sau khi ghép
- Mở Terminal tại thư mục gốc của bộ mẫu, tức thư mục cha của `CLAUDE-MASTER/`, chỗ có `CAC-DU-AN/`, gõ `claude` để khởi động.
- Gõ `/context` để kiểm tra tệp `CLAUDE.md` đã nằm trong danh sách `Memory files` hay chưa; `CLAUDE-MASTER/BO-NHO.md` không nằm trong danh sách `Memory files` là bình thường, vì Claude Code đọc tệp đó theo mục 1 của `CLAUDE.md`, không nạp tự động như `CLAUDE.md`.
- Thử hỏi Claude Code: "Bạn đọc CLAUDE-MASTER/BANG-DIEU-KHIEN.md ở đâu và việc nào đang ở Q1?" để xác nhận hệ thống nhận diện đúng cấu trúc mới.

## G7. Trước lượt chạy không có người
- Mở Terminal ở thư mục gốc của bộ mẫu, tức thư mục cha của `CLAUDE-MASTER/`, gõ `claude` một lần và bấm đồng ý khi Claude Code hỏi có tin cậy thư mục này không; chưa bấm thì các luật CHO PHÉP trong `.claude/settings.json` bị bỏ qua, còn luật CHẶN vẫn có hiệu lực.
- Lượt chạy theo lịch gọi `claude -p` kèm `--permission-mode acceptEdits` để Claude tự ghi được bản nháp và nhật ký mà không cần người bấm duyệt.
- Claude không dùng lệnh `cp` có cờ như `cp -n` để chép tệp, vì lệnh đó luôn cần người bấm duyệt nên lượt không người sẽ bị chặn.
- Nhắc: điền xong ba điều máy không được tự quyết ở mục 9 `CLAUDE-MASTER/CLAUDE.md` trước lượt đầu tiên.

