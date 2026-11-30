#!/usr/bin/env python3
"""che-pii.py — che thông tin nhận dạng người thật, và TỰ CHỨNG MINH thước còn sống.

Dùng: python3 che-pii.py <tệp-hoặc-thư-mục> ...        → che tại chỗ
      python3 che-pii.py --do  <tệp-hoặc-thư-mục> ...  → chỉ ĐẾM, không sửa
      python3 che-pii.py --tu-thu                       → chạy đối chứng dương rồi thoát

Luật: mọi lần báo «sạch» phải kèm đối chứng dương (--tu-thu), vì phép đếm ra 0
      có hai lý do: sạch thật, hoặc thước gãy. Không phân biệt được thì chưa được báo.
"""
import re, sys, pathlib, unicodedata

# ── các mẫu bắt PII ────────────────────────────────────────────────────────────
MAU = [
    ("dien-thoai-vn", re.compile(r'(?<!\d)(?:\+?84|0)(?:3|5|7|8|9)\d{8}(?!\d)')),
    ("dien-thoai-uk", re.compile(r'(?<!\d)(?:\+?44\s?7|07)\d{9}(?!\d)')),
    ("email",         re.compile(r'[\w.\-+]+@[\w\-]+\.[\w.\-]+')),
    ("link-ca-nhan",  re.compile(r'(?:facebook\.com|fb\.com|zalo\.me|m\.me)/[\w.\-]+')),
    ("so-tien",       re.compile(r'(?<!\d)\d{1,3}(?:[.,]\d{3}){1,3}\s?(?:đ|vnđ|vnd|k|tr|triệu)(?!\w)', re.I)),
]
THAY = {"dien-thoai-vn":"[số điện thoại đã che]", "dien-thoai-uk":"[số điện thoại đã che]",
        "email":"[email đã che]", "link-ca-nhan":"[liên kết cá nhân đã che]",
        "so-tien":"[số tiền đã che]"}

def _khong_dau(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn").lower()

def nap_ten_that(duong=None):
    """Danh sách tên người thật để thay bằng bí danh. Không có tệp thì trả rỗng."""
    ten = []
    p = pathlib.Path(duong).expanduser() if duong else None
    if p and p.exists():
        for d in p.read_text(encoding="utf-8").splitlines():
            d = d.strip()
            if d and not d.startswith("#"):
                ten.append(d)
    return ten

def quet(van, ten_that=()):
    """Trả về danh sách (loại, chuỗi tìm thấy). Không sửa gì."""
    thay = []
    for ten_mau, mau in MAU:
        for m in mau.finditer(van):
            thay.append((ten_mau, m.group(0)))
    kd = _khong_dau(van)
    for t in ten_that:
        if _khong_dau(t) in kd:
            thay.append(("ten-nguoi", t))
    return thay

def che(van, ten_that=()):
    """Trả về (văn bản đã che, số chỗ đã che)."""
    n = 0
    for ten_mau, mau in MAU:
        van, k = mau.subn(THAY[ten_mau], van)
        n += k
    for i, t in enumerate(ten_that, 1):
        mau = re.compile(re.escape(t), re.I)
        van, k = mau.subn("Khách %s" % chr(64 + i) if i <= 26 else "Khách %d" % i, van)
        n += k
    return van, n

def _tu_thu():
    """ĐỐI CHỨNG DƯƠNG: dựng mẫu CHẮC CHẮN có PII, thước phải bắt được từng loại."""
    # ⚠️ SÁU DÒNG DƯỚI LÀ MẪU THỬ BỊA RA, KHÔNG phải dữ liệu người thật.
    # Chúng CỐ Ý trông giống PII — nếu làm cho chúng vô hại thì phép thử mất tác dụng.
    # ⇒ Ở đây có SÁU mẫu thử. Máy quét khác nhau sẽ ra số khác nhau, và đều đúng:
    #   · thước trong tệp này báo 5 — mẫu TÊN NGƯỜI chỉ bắt được khi có ten-that.txt,
    #     mà tệp đó cố ý KHÔNG đi kèm skill;
    #   · thước bắt tên theo cách khác sẽ báo 6, thậm chí hơn nếu đếm mỗi lần xuất hiện.
    #   Nói cho đúng là «sáu MẪU THỬ», đừng nói «năm dấu vết» — hai thứ đó đếm khác nhau.
    thu = [
        ("dien-thoai-vn", "gọi em qua 0912345678 nhé"),
        ("dien-thoai-uk", "số bên này 07700900123"),
        ("email",         "gửi vào nguoi.mau@vi-du-khong-co-that.test giúp"),
        ("link-ca-nhan",  "kết bạn facebook.com/nguoi.mau.khong.co.that"),
        ("so-tien",       "chốt 12.500.000đ là xong"),
        ("ten-nguoi",     "chị Nguyễn Văn Mẫu Bịa Ra vừa nhắn"),
    ]
    ten_that = ["Nguyễn Văn Mẫu Bịa Ra"]
    hong = []
    for loai, cau in thu:
        bat = [l for l, _ in quet(cau, ten_that)]
        if loai not in bat:
            hong.append((loai, cau, bat))
    # đối chứng ÂM: câu sạch thì phải KHÔNG bắt gì
    sach = "khách nói bên dự án đang tắc ở khâu chốt báo giá"
    thua = quet(sach, ten_that)

    print("── ĐỐI CHỨNG DƯƠNG: thước có bắt được thứ CHẮC CHẮN có không ──")
    for loai, cau in thu:
        bat = [l for l, _ in quet(cau, ten_that)]
        print("   %-14s %s  «%s»" % (loai, "BẮT ĐƯỢC" if loai in bat else "TRƯỢT — THƯỚC GÃY", cau))
    print("── ĐỐI CHỨNG ÂM: câu sạch phải im ──")
    print("   %s  «%s»" % ("im (đúng)" if not thua else "KÊU NHẦM: %s" % thua, sach))
    ok = not hong and not thua
    print("\n⇒ %s" % ("THƯỚC SỐNG — số 0 do nó báo mới đáng tin" if ok
                      else "THƯỚC GÃY — chưa được báo sạch cho bất kỳ tệp nào"))
    return 0 if ok else 1

def _di(duong):
    p = pathlib.Path(duong).expanduser()
    return [p] if p.is_file() else sorted(x for x in p.rglob("*") if x.is_file())

if __name__ == "__main__":
    dt = sys.argv[1:]
    if not dt or "--tu-thu" in dt:
        sys.exit(_tu_thu())
    chi_do = "--do" in dt
    dt = [x for x in dt if not x.startswith("--")]
    ten_that = nap_ten_that(pathlib.Path(__file__).parent / "ten-that.txt")
    tong = 0
    for d in dt:
        for f in _di(d):
            try:
                van = f.read_text(encoding="utf-8")
            except Exception:
                continue
            if chi_do:
                tim = quet(van, ten_that)
                if tim:
                    tong += len(tim)
                    print("   %-52s %d chỗ: %s" % (f.name, len(tim),
                          ", ".join(sorted({l for l, _ in tim}))))
            else:
                moi, n = che(van, ten_that)
                if n:
                    f.write_text(moi, encoding="utf-8")
                    tong += n
                    print("   đã che %-3d chỗ trong %s" % (n, f.name))
    print("\n   tổng: %d chỗ" % tong)
    print("   ⚠️ số 0 chỉ đáng tin sau khi chạy: python3 che-pii.py --tu-thu")
