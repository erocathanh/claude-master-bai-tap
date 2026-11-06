# Hướng dẫn sử dụng CLAUDE-MASTER

1. Mở Terminal tại **thư mục GỐC** (thư mục CHA của `CLAUDE-MASTER/`, chỗ có tệp `CLAUDE.md` và thư mục `CAC-DU-AN/`), gõ `claude` rồi gõ `/context` để xem `CLAUDE.md` đã được nạp (mục Memory files); `CLAUDE-MASTER/BO-NHO.md` không nằm trong danh sách `Memory files` là bình thường, vì Claude Code đọc tệp đó theo mục 1 của `CLAUDE.md`, không nạp tự động như `CLAUDE.md`.
2. Để hiện thư mục ẩn `.claude/` trên macOS, hãy nhấn tổ hợp phím `Cmd+Shift+.`.
3. Nếu đã có thư mục CLAUDE-MASTER từ Bài 2: đọc HUONG-DAN-GHEP.md trước, không kéo thả chép đè lên thư mục cũ.
4. Điền 12 ô cấu hình sau: 6 ô đầu trong CAC-DU-AN/DU-AN-01/DU-AN.md (Tên dự án [bắt buộc lần đầu], Chủ trì [bắt buộc lần đầu], Mục tiêu [bắt buộc lần đầu], Bối cảnh [bắt buộc lần đầu], Đầu ra cần có [bắt buộc lần đầu], Deadline [bắt buộc lần đầu]); 6 ô sau trong CLAUDE-MASTER/BO-NHO.md (Vai trò [bắt buộc lần đầu], Ngành / lĩnh vực [bắt buộc lần đầu], Quy mô tổ chức [bắt buộc lần đầu], Cách tôi muốn Claude làm việc [điền sau], Nguyên tắc điều hành [điền sau], Khi viết nội dung cho khán giả [điền sau]).
5. Cũng cần điền: CLAUDE-MASTER/BANG-DIEU-KHIEN.md dòng Cập nhật lần cuối [bắt buộc lần đầu]; CLAUDE-MASTER/CLAUDE.md mục 9 ba dòng Ba điều máy không được tự quyết [xong trước lượt chạy không có người đầu tiên].
6. Câu lệnh mẫu gõ nguyên văn: "Chốt bản này" · "Lưu trữ dự án này" · "Dự án này tới đâu rồi" · "Cập nhật tình hình các dự án đang được thực hiện".

---

## 🔴 HAI VIỆC PHẢI LÀM NGAY, TRƯỚC KHI GIAO BẤT KỲ VIỆC GÌ

### ① Điền ba dòng «Ba điều máy không được tự quyết» trong `CLAUDE-MASTER/CLAUDE.md`
Còn ô trong ngoặc vuông thì **mọi lượt chạy vắng chủ dừng ngay ở đó**, và nó dừng **im lặng** —
nhìn vào chỉ thấy nhà đứng yên, KHÔNG thấy lỗi nào. Ai tưởng mình cài sai thì thường là chưa điền ba dòng này.
Cùng bệnh ở `.claude/skills/tao-ba-ban-nhap/SKILL.md` (hai ô trong ngoặc vuông) — điền luôn.

Ba dòng đó là **ba lằn ranh thật của nghề bạn**. Ví dụ một nhà đã điền:
```
AI chuẩn bị: soạn nội dung  / dừng trước: tự tiêu tiền
AI chuẩn bị: dựng bản nháp  / dừng trước: tự xuất bản ra ngoài
AI chuẩn bị: gợi ý hình ảnh / dừng trước: tự dùng mặt và giọng thật của tôi
```

### ② DIỄN THỬ MỘT LƯỢT VẮNG CHỦ TRÊN GIẤY, trước khi tin là nhà chạy được
Tự kể ra một ca thật, rồi lần theo `CLAUDE-MASTER/CLAUDE.md` **từng bước** xem nó đi tới đâu:

> *«Tôi nhắn trong phiên, máy muốn sửa `CLAUDE-MASTER/BANG-DIEU-KHIEN.md` — luật hiện tại có cho phép không?»*

Đi tới bước nào thì **dừng ở đó**, và chỗ dừng cho bạn biết nhà mình thật sự đang chặn ở đâu.

📌 **Vì sao bước này đáng một phút của bạn:** đếm chữ trong `CLAUDE.md` chỉ soi được thứ **CÓ MẶT**.
Thứ làm nhà đứng im lại thường là thứ **VẮNG MẶT** — một ô chưa điền, một luật chưa viết.
Chỉ có diễn thử một lượt mới thấy được cái vắng.



---

## 🌳 VÌ SAO CÓ HAI TỆP `CLAUDE.md`, VÀ MỞ CLAUDE CODE Ở ĐÂU

Bộ này có **hai nhánh ngang hàng nhau**:
```
bai-tap-5-claude-workspace/     ← MỞ CLAUDE CODE Ở ĐÂY
├── CLAUDE.md                  ← tệp thứ nhất: KHUNG, máy tự nạp lúc khởi động
├── .claude/                   cài đặt và kỹ năng
├── CLAUDE-MASTER/             bộ não dùng chung
│   └── CLAUDE.md              ← tệp thứ hai: LUẬT ĐẦY ĐỦ, máy đọc theo lệnh
└── CAC-DU-AN/                 các dự án
```

**Tệp nào làm gì:**
- `CLAUDE.md` ở **gốc** — Claude Code tự nạp tệp ở thư mục bạn đang mở. Nó giữ phần khung:
  cây thư mục, chỗ mở phiên, ba điều cốt lõi.
- `CLAUDE-MASTER/CLAUDE.md` — bộ luật dài. Máy đọc nó ngay bước đầu theo lệnh ghi trong tệp gốc.

⚠️ **Mở Claude Code BÊN TRONG `CLAUDE-MASTER/` thì hỏng.** Lúc đó `CAC-DU-AN/` nằm NGOÀI tầm nhìn
của máy — nó không đọc được dự án của bạn, và mấy mục chặn trong `.claude/settings.json`
cũng trỏ sai chỗ. Nhà trông vẫn chạy, nhưng máy làm việc trên một nửa bộ.

✅ **Cách kiểm trong mười giây:** mở `claude` ở thư mục gốc rồi gõ `/context`.
Mục *Memory files* phải có `CLAUDE.md`. Rồi hỏi máy một câu: **«cây thư mục của tôi gồm những gì?»**
— nó phải kể ra được CẢ `CLAUDE-MASTER/` lẫn `CAC-DU-AN/`. Kể thiếu một nhánh là bạn đang mở sai chỗ.

📌 Vì sao tách hai nhánh: bộ não (`CLAUDE-MASTER/`) dùng chung cho mọi dự án, nên nó KHÔNG nên nằm
lồng bên trong một dự án nào. Để ngang hàng thì thêm dự án thứ hai, thứ ba cũng không phải sắp lại nhà.
