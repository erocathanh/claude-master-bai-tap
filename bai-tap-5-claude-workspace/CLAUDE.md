# CLAUDE.md — bộ làm việc CLAUDE MASTER

> Claude Code đọc tệp này ĐẦU TIÊN trong mọi phiên.
> Bạn mở Claude Code **ngay tại thư mục chứa tệp này**, KHÔNG mở bên trong `CLAUDE-MASTER/`.

## 1. Cây thư mục — hai nhánh ngang hàng

```
bai-tap-5-claude-workspace/           ← MỞ CLAUDE CODE Ở ĐÂY
├── CLAUDE.md                         tệp này — luật khởi động
├── HUONG-DAN-SU-DUNG.md              ĐỌC TRƯỚC — dành cho bạn, KHÔNG phải cho máy
├── HUONG-DAN-GHEP.md                 chỉ dùng khi bạn ĐÃ có bộ cũ từ Bài 2
├── .claude/                          cài đặt + kỹ năng của Claude Code
│   ├── settings.json
│   └── skills/
├── CLAUDE-MASTER/                    BỘ NÃO — trí nhớ chung của cả nhà
│   ├── CLAUDE.md                     luật đầy đủ, đọc ở bước 2 dưới đây
│   ├── BO-NHO.md                     bối cảnh dài hạn, giọng văn, nguyên tắc
│   ├── BANG-DIEU-KHIEN.md            việc nào đang chạy, ưu tiên nào
│   └── LUU-TRU/                      dự án đã đóng
└── CAC-DU-AN/                        CÁC DỰ ÁN — mỗi dự án một thư mục con
    └── DU-AN-01/
        ├── DU-AN.md                  mục tiêu · quyết định đã chốt · việc đang làm
        ├── nhat-ky.md                mỗi bước xong ghi một dòng
        ├── DAU-VAO/                  dữ liệu thô — máy KHÔNG được sửa
        ├── DANG-LAM/                 bản nháp
        ├── DAU-RA/                   bản đã chốt
        ├── THAM-KHAO/                tài liệu — máy chỉ đọc
        └── BAN-MAU/                  khuôn mẫu — máy chỉ đọc
```

📌 **`CLAUDE-MASTER/` và `CAC-DU-AN/` là hai nhánh ANH EM, ngang hàng nhau.**
`CLAUDE-MASTER/` là bộ não dùng chung; `CAC-DU-AN/` là chỗ làm việc của từng dự án.
Tách ra để bộ não KHÔNG bị lẫn vào một dự án cụ thể nào.

## 2. Bước đầu tiên của mọi phiên

**Đọc trọn `CLAUDE-MASTER/CLAUDE.md`.** Đó là bộ luật đầy đủ: cách mở phiên, cách đặt tên tệp,
cách chốt bản cuối, cách chạy khi vắng chủ. Tệp bạn đang đọc chỉ giữ phần khung.

Rồi theo đúng thứ tự trong tệp đó: đọc `CLAUDE-MASTER/BO-NHO.md` trọn vẹn →
đọc `CLAUDE-MASTER/BANG-DIEU-KHIEN.md` → tìm dự án trong `CAC-DU-AN/` → đọc `DU-AN.md` của dự án đó.

## 3. Ba điều nhớ ngay cả khi chưa đọc gì thêm

```
① DAU-VAO/ là dữ liệu thô          máy KHÔNG được sửa, chỉ được đọc
② DANG-LAM/ là chỗ của bản nháp    mỗi lần sửa tạo bản MỚI, KHÔNG ghi đè bản cũ
③ DAU-RA/ là bản đã chốt           máy chỉ được thêm tệp khi bạn trực tiếp ra lệnh chốt
```
Ba điều này giữ bằng CHỮ ở đây và trong `CLAUDE-MASTER/CLAUDE.md`, cộng thêm vài mục chặn thật
trong `.claude/settings.json`. Mở tệp đó ra ĐẾM nếu cần chắc — đừng tin dòng này.

## 4. Vì sao có HAI tệp CLAUDE.md

Tệp này ở **gốc**, nên Claude Code tự nạp nó lúc khởi động — đó là chỗ duy nhất máy chắc chắn đọc.
Tệp kia nằm trong `CLAUDE-MASTER/`, giữ bộ luật dài; máy đọc nó theo lệnh ở mục 2.
📌 Chia vậy để **luật dài nằm cùng chỗ với bộ não**, còn phần khung thì luôn được nạp dù bạn
mở phiên kiểu gì.
