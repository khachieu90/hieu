#!/usr/bin/env python3
"""Bước 5: xuất bộ ảnh lướt TikTok từ kịch bản CSV + tranh chưa có chữ.

Hai khuôn:
  --thi-truong ja : 1080x1350, tranh tràn khung, bong bóng chữ dọc (縦書き)
  --thi-truong vi : 1080x1440, nền kem, lời kể ở trên, tranh ở dưới, chân trang

Cách chạy:
  python3 kenh-truyen/tools/xuat_anh.py --thi-truong ja \
      --kich-ban kich_ban/truyen_01/kich_ban_ja.csv \
      --tranh <thư mục t01.png...> --ra <thư mục xuất> --ten-truyen "Tên truyện"

Cột kịch bản dùng tới (xem docs/flow.md):
  anh_so, loai, loi_ke, thoai, bong, chu_do (ja), tu_khoa_do (vi), anh, hoi_tuong
  - thoai : nhiều bong bóng ngăn bằng " | ", dạng "người nói:câu" (người nói không in ra).
            Dấu "/" trong câu = ép xuống cột (ja) hoặc xuống dòng (vi).
  - bong  : vị trí từng bong bóng, ngăn bằng " | ": phai_tren, trai_tren, phai_duoi,
            trai_duoi, giua (vi nhận thêm: trai, phai).
  - bong  : (ja) thêm kiểu sau dấu ':' : phai_tren:den (bong bóng đen, câu ác ý),
            trai_duoi:nghi (bong bóng ý nghĩ). Mặc định là bong bóng trắng thường.
  - chu_do: (ja) số thứ tự bong bóng gai chữ to (câu gắt), thường là 1. Ví dụ "1" hoặc "1,2".
  - tu_khoa_do: từ in đỏ, ngăn bằng dấu phẩy (cả ja và vi).
  - am_thanh: (ja) chữ tiếng động: "ズバッ@phai_duoi | ドンッ@0.3;0.7:do" (:do = màu đỏ).
  - anh   : moi | =05 (dùng lại tranh ảnh 05) | =05@x,y,r (cắt phóng: tâm x,y; r = bề
            rộng vùng cắt so với tranh, 0.5 = phóng 2 lần; mọi số trong khoảng 0–1).
  - hoi_tuong: co = phủ xám.
  - hieu_ung: tap_trung = vệt tập trung (集中線) lúc sốc; tap_trung@x,y = dồn về điểm x,y (0–1).
Bản duyệt (khuôn Nhật, mặc định bật): thư mục duyet/ có thêm dải dịch tiếng Việt từ cột vi
dưới mỗi ảnh, chỉ để anh đọc duyệt, không đăng.
Khuôn Nhật: ảnh 1 có viền màu kênh (ảnh bìa); thêm thẻ cuối mời theo dõi; --kenh @tên để đóng dấu.
Đầu ra: 01.jpg, 02.jpg... và xem_nhanh.jpg (trang xem nhanh cả bộ).
"""
import argparse
import csv
import math
import random
import re
import sys
import unicodedata
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFont, ImageOps

GOC = Path(__file__).resolve().parent
FONT_JA = GOC / "fonts" / "NotoSansJP.ttf"
FONT_VI = GOC / "fonts" / "NotoSerif.ttf"
FONT_JA_KANA = GOC / "fonts" / "NotoSerifJP.ttf"  # kana kiểu truyện tranh
S = 2  # vẽ ở cỡ gấp đôi rồi thu nhỏ cho nét mịn

DEN = (20, 20, 20)
DO = (205, 28, 28)
DO_SANG = (255, 80, 72)  # đỏ trên nền tối
KEM = (245, 237, 220)
TRANG = (255, 255, 255)

CANH_BAO = []


def canh_bao(so, noi_dung):
    CANH_BAO.append(f"ảnh {so:02d}: {noi_dung}")


# ---------------------------------------------------------------- phông chữ
_PHONG = {}


def phong(duong_dan, co, dam=700):
    khoa = (str(duong_dan), int(co), dam)
    if khoa not in _PHONG:
        f = ImageFont.truetype(str(duong_dan), int(co))
        try:
            gia_tri = []
            for truc in f.get_variation_axes():
                ten = truc["name"]
                ten = ten.decode() if isinstance(ten, bytes) else ten
                gia_tri.append(dam if ten.lower().startswith("weight") else truc["default"])
            f.set_variation_by_axes(gia_tri)
        except OSError:
            pass  # phông không có trục biến thiên
        _PHONG[khoa] = f
    return _PHONG[khoa]


# ---------------------------------------------------------------- tranh
DUOI_FILE = (".png", ".jpg", ".jpeg", ".webp")


def doc_cot_anh(so, gia_tri):
    a = (gia_tri or "").strip()
    if a in ("", "moi"):
        return so, None
    m = re.fullmatch(r"=?\s*(\d+)\s*(?:@\s*([\d.]+)\s*[,;]\s*([\d.]+)\s*[,;]\s*([\d.]+))?", a)
    if not m:
        raise ValueError(f"ảnh {so}: cột anh không hiểu được: {a!r}")
    nguon = int(m.group(1))
    cat = tuple(float(m.group(i)) for i in (2, 3, 4)) if m.group(2) else None
    return nguon, cat


def mo_tranh(thu_muc, so):
    for duoi in DUOI_FILE:
        p = Path(thu_muc) / f"t{so:02d}{duoi}"
        if p.exists():
            return Image.open(p).convert("RGB")
    return None


def tranh_thieu(so):
    img = Image.new("RGB", (1024, 1024), (200, 200, 200))
    d = ImageDraw.Draw(img)
    d.text((512, 512), f"THIEU t{so:02d}", font=phong(FONT_VI, 80), fill=(120, 0, 0), anchor="mm")
    return img


def cat_vua(img, w, h, cat=None, tam_y=0.5):
    """Cắt tranh vừa khung w x h (cắt phủ kín). cat = (x, y, r) để cắt phóng."""
    W0, H0 = img.size
    ti_le = w / h
    if cat:
        x, y, r = cat
        cw = max(16.0, W0 * r)
        ch = cw / ti_le
        if ch > H0:
            ch = H0
            cw = ch * ti_le
    else:
        x, y = 0.5, tam_y
        if W0 / H0 > ti_le:
            ch, cw = H0, H0 * ti_le
        else:
            cw, ch = W0, W0 / ti_le
    cx = min(max(x * W0, cw / 2), W0 - cw / 2)
    cy = min(max(y * H0, ch / 2), H0 - ch / 2)
    hop = (cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2)
    return img.resize((w, h), Image.LANCZOS, box=hop)


def ve_tap_trung(img, gia_tri, toi=False, seed=0):
    """Vệt tập trung (集中線): tia nhọn từ mép khung dồn vào một điểm, chừa vùng giữa."""
    m = re.fullmatch(r"tap_trung(?:@\s*([\d.]+)\s*[,;]\s*([\d.]+))?", (gia_tri or "").strip())
    if not m:
        return img, False
    w, h = img.size
    cx = float(m.group(1)) * w if m.group(1) else w / 2
    cy = float(m.group(2)) * h if m.group(2) else h * 0.45
    lop = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(lop)
    R = math.hypot(max(cx, w - cx), max(cy, h - cy)) * 1.05
    r_trong = 0.40 * min(w, h)
    mau = (255, 255, 255, 215) if toi else (25, 25, 25, 200)
    rng = random.Random(seed)
    so_tia = 150
    for k in range(so_tia):
        g = 2 * math.pi * k / so_tia + rng.uniform(-0.015, 0.015)
        r_in = r_trong * rng.uniform(0.8, 1.4)
        dg = rng.uniform(0.003, 0.011)
        d.polygon([(cx + r_in * math.cos(g), cy + r_in * math.sin(g)),
                   (cx + R * math.cos(g - dg), cy + R * math.sin(g - dg)),
                   (cx + R * math.cos(g + dg), cy + R * math.sin(g + dg))], fill=mau)
    return Image.alpha_composite(img.convert("RGBA"), lop).convert("RGB"), True


def phu_hoi_tuong(img):
    xam = ImageOps.grayscale(img).convert("RGB")
    xam = Image.blend(xam, Image.new("RGB", xam.size, (95, 85, 75)), 0.18)
    return ImageEnhance.Brightness(xam).enhance(0.9)


# ---------------------------------------------------------------- thoại
def tach_thoai(thoai, bong, mac_dinh):
    """Trả về [(câu, vị trí)], bỏ phần 'người nói:'."""
    cau = [c.strip() for c in (thoai or "").split("|") if c.strip()]
    vi_tri = [v.strip() for v in (bong or "").split("|") if v.strip()]
    ket_qua = []
    for i, c in enumerate(cau):
        m = re.match(r"^([^:：]{1,12})[:：]\s*(.+)$", c)
        if m:
            c = m.group(2).strip()
        vt = vi_tri[i] if i < len(vi_tri) else mac_dinh[i % len(mac_dinh)]
        ket_qua.append((c, vt))
    return ket_qua


def so_bong_do(chu_do):
    return {int(x) for x in re.findall(r"\d+", chu_do or "")}


# ---------------------------------------------------------------- chữ dọc (tiếng Nhật)
DOC_THAY = {
    "、": "︑", "。": "︒", "，": "︐", "「": "﹁", "」": "﹂", "『": "﹃", "』": "﹄",
    "（": "︵", "）": "︶", "(": "︵", ")": "︶", "【": "︻", "】": "︼", "〔": "︹", "〕": "︺",
    "…": "︙", "‥": "︰", "：": "︓", "；": "︔", "!": "！", "?": "？", " ": "　",
}
XOAY = set("ー〜～―─－-—–=＝~")
NHO = set("ぁぃぅぇぉっゃゅょゎァィゥェォッャュョヮヵヶ")
CAM_DAU = set("︑︒︐﹂﹄︶︼︺︙︰ー〜～！？ぁぃぅぇぉっゃゅょゎァィゥェォッャュョヮ・")
CAM_CUOI = set("﹁﹃︵︻︹")
NGAT_SAU = set("︑︒﹂﹄︶！？")
MAU_O = re.compile(r"(?P<doi>(?<![0-9０-９])[0-9０-９]{2}(?![0-9０-９])|[!！?？]{2})|(?P<c>.)", re.S)


def la_kana(c):
    return len(c) == 1 and ("\u3041" <= c <= "\u309f" or "\u30a1" <= c <= "\u30fa")


def tach_o(chu):
    """Chuỗi -> [(ký tự, kiểu, vị trí gốc)]. kiểu: thuong | xoay | nho | ngang | ngat."""
    o = []
    for m in MAU_O.finditer(chu):
        i = m.start()
        if m.group("doi"):
            t = m.group("doi").translate(str.maketrans("０１２３４５６７８９！？", "0123456789!?"))
            o.append((t, "ngang", i))
            continue
        c = m.group("c")
        if c == "/":
            o.append(("", "ngat", i))
        elif c in ("\n", "\r"):
            continue
        elif c in XOAY:
            o.append((c, "xoay", i))
        elif c in NHO:
            o.append((c, "nho", i))
        elif c.isascii() and c.isalpha():
            o.append((c, "xoay", i))
        else:
            o.append((DOC_THAY.get(c, c), "thuong", i))
    return o


def chia_cot(o, toi_da):
    """Chia ô thành các cột (phải sang trái), cân độ dài, tránh đầu cột là dấu câu."""
    doan = [[]]
    for x in o:
        if x[1] == "ngat":
            doan.append([])
        else:
            doan[-1].append(x)
    cot = []
    for d in doan:
        if not d:
            continue
        n_cot = math.ceil(len(d) / toi_da)
        dai = math.ceil(len(d) / n_cot)
        hien = []
        for x in d:
            if len(hien) >= dai:
                if x[0] in CAM_DAU and len(hien) < dai + 2:
                    hien.append(x)
                    continue
                moi = []
                # ưu tiên ngắt ngay sau dấu 、。 nếu nó nằm gần cuối cột
                for k in range(len(hien) - 1, max(len(hien) - 4, 0), -1):
                    if hien[k][0] in NGAT_SAU and k < len(hien) - 1:
                        moi = hien[k + 1:]
                        hien = hien[:k + 1]
                        break
                while hien and hien[-1][0] in CAM_CUOI:
                    moi.insert(0, hien.pop())
                cot.append(hien)
                hien = moi
            hien.append(x)
        if hien:
            cot.append(hien)
    return cot


def kiem_cot(so, chu, toi_da, ten):
    """Cảnh báo khi một đoạn (giữa các dấu /) dài hơn một cột."""
    if "/" not in chu:
        if len(tach_o(chu)) > toi_da:
            canh_bao(so, f"{ten} {chu!r} chưa chia cột bằng '/', máy sẽ tự cắt")
        return
    for doan in chu.split("/"):
        if len(tach_o(doan)) > toi_da:
            canh_bao(so, f"đoạn {doan!r} dài hơn {toi_da} ký tự/cột, máy sẽ tự cắt giữa chừng")


BUOC_COT = 1.24  # khoảng cách cột / cỡ chữ
BUOC_O = 1.02  # chiều cao ô / cỡ chữ


def do_khoi_doc(cot, co):
    rong = co * (1 + BUOC_COT * (len(cot) - 1)) if cot else 0
    cao = co * BUOC_O * max((len(c) for c in cot), default=0)
    return rong, cao


def ve_khoi_doc(lop, cot, x0, y0, co, mau, dam=900, vien=0, mau_vien=None, do=None, mau_do=DO):
    """Vẽ khối chữ dọc, góc trên trái (x0, y0). Cột đầu tiên ở bên phải.
    Kiểu chữ truyện tranh: kana nét thanh đậm (Serif JP), chữ Hán và dấu nét đều (Sans JP)."""
    f = phong(FONT_JA, co, dam)
    f_kana = phong(FONT_JA_KANA, co, min(dam, 900))
    f_nho = phong(FONT_JA, int(co * 0.78), dam)
    d = ImageDraw.Draw(lop)
    rong, _ = do_khoi_doc(cot, co)
    do = do or set()
    for j, c in enumerate(cot):
        cx = x0 + rong - co / 2 - j * co * BUOC_COT
        for i, (chu, kieu, vt) in enumerate(c):
            m = mau_do if vt in do else mau
            cy = y0 + co * BUOC_O * (i + 0.5)
            day = cy + 0.38 * co  # đường chân chữ của ô vuông CJK
            ff = f_kana if la_kana(chu) else f
            if kieu == "xoay":
                t = Image.new("L", (co * 2, co * 2), 0)
                ImageDraw.Draw(t).text((co, co + 0.38 * co), chu, font=f, fill=255, anchor="ms",
                                       stroke_width=vien, stroke_fill=0)
                t = t.rotate(-90)
                if vien:
                    v = Image.new("L", (co * 2, co * 2), 0)
                    ImageDraw.Draw(v).text((co, co + 0.38 * co), chu, font=f, fill=255, anchor="ms",
                                           stroke_width=vien, stroke_fill=255)
                    v = v.rotate(-90)
                    lop.paste(Image.new("RGBA", v.size, mau_vien), (int(cx - co), int(cy - co)), v)
                lop.paste(Image.new("RGBA", t.size, m), (int(cx - co), int(cy - co)), t)
            elif kieu == "nho":
                d.text((cx + co * 0.1, day - co * 0.1), chu, font=ff, fill=m, anchor="ms",
                       stroke_width=vien, stroke_fill=mau_vien)
            elif kieu == "ngang":
                d.text((cx, day), chu, font=f_nho if len(chu) > 1 else f, fill=m, anchor="ms",
                       stroke_width=vien, stroke_fill=mau_vien)
            else:
                d.text((cx, day), chu, font=ff, fill=m, anchor="ms",
                       stroke_width=vien, stroke_fill=mau_vien)


# ---------------------------------------------------------------- bong bóng
def ve_bong_tron(d, cx, cy, a, b, duoi, vien, nen=TRANG, mau_vien=DEN):
    """Bong bóng elip, có đuôi hướng theo vector duoi (hoặc None)."""
    if duoi:
        dx, dy = duoi
        goc = math.atan2(dy / b, dx / a)
        lech = 0.2
        chan = [(cx + a * math.cos(goc + s), cy + b * math.sin(goc + s)) for s in (-lech, lech)]
        dai = 0.32 * min(a, b) + 16 * S
        dinh = (cx + (a + dai) * math.cos(goc), cy + (b + dai) * math.sin(goc))
        d.polygon([chan[0], dinh, chan[1]], fill=nen, outline=mau_vien, width=vien)
    d.ellipse((cx - a, cy - b, cx + a, cy + b), fill=nen, outline=mau_vien, width=vien)
    if duoi:
        chan2 = [(cx + 0.9 * a * math.cos(goc + s), cy + 0.9 * b * math.sin(goc + s))
                 for s in (-lech * 0.8, lech * 0.8)]
        dinh2 = (cx + (a + dai - 3 * vien) * math.cos(goc), cy + (b + dai - 3 * vien) * math.sin(goc))
        d.polygon([chan2[0], dinh2, chan2[1]], fill=nen)


def ve_bong_nghi(d, cx, cy, a, b, duoi, vien):
    """Bong bóng ý nghĩ: elip, đuôi là 2 chấm tròn nhỏ dần."""
    d.ellipse((cx - a, cy - b, cx + a, cy + b), fill=TRANG, outline=DEN, width=vien)
    dx, dy = duoi
    goc = math.atan2(dy / b, dx / a)
    for k, r in ((1.12, 0.11), (1.30, 0.07)):
        px, py = cx + a * k * math.cos(goc), cy + b * k * math.sin(goc)
        rr = r * min(a, b) + 4 * S
        d.ellipse((px - rr, py - rr, px + rr, py + rr), fill=TRANG, outline=DEN, width=vien)


def ve_bong_gai(d, cx, cy, a, b, vien, so_gai=20):
    """Bong bóng gai (câu gắt)."""
    diem = []
    for k in range(so_gai * 2):
        g = math.pi * k / so_gai
        r = 1.16 if k % 2 == 0 else 0.98
        diem.append((cx + a * r * math.cos(g), cy + b * r * math.sin(g)))
    d.polygon(diem, fill=TRANG, outline=DEN, width=vien)
    d.line(diem + [diem[0]], fill=DEN, width=vien, joint="curve")


def chong_lan(hop, da_dat, gioi_han):
    """Dịch hộp xuống (rồi lên) cho tới khi không chồng hộp đã đặt."""
    x0, y0, x1, y1 = hop
    W, H = gioi_han

    def cham(h):
        return any(not (h[2] <= o[0] or h[0] >= o[2] or h[3] <= o[1] or h[1] >= o[3]) for o in da_dat)

    buoc = 12 * S
    for k in range(200):
        dy = (k // 2 + 1) * buoc * (1 if k % 2 == 0 else -1) if k else 0
        h = (x0, y0 + dy, x1, y1 + dy)
        if h[1] >= 0 and h[3] <= H and not cham(h):
            return h
    return hop


def kep(hop, W, H, le):
    x0, y0, x1, y1 = hop
    dx = max(0, le - x0) - max(0, x1 - (W - le))
    dy = max(0, le - y0) - max(0, y1 - (H - le))
    return (x0 + dx, y0 + dy, x1 + dx, y1 + dy)


# ---------------------------------------------------------------- khuôn Nhật
JA_W, JA_H = 1080, 1350
JA_VI_TRI = {
    "phai_tren": (0.77, 0.21), "trai_tren": (0.23, 0.21),
    "phai_duoi": (0.77, 0.72), "trai_duoi": (0.23, 0.72),
    "giua": (0.50, 0.45), "phai": (0.77, 0.32), "trai": (0.23, 0.32),
}
JA_CO = {"thuong": 58, "gai": 84, "loi_ke": 44, "the_chu": 96, "noi_tam": 72, "am_thanh": 118}
JA_COT = {"thuong": 7, "gai": 6, "loi_ke": 9, "the_chu": 8, "noi_tam": 8}
THE_CUOI_JA = ("次のお話も/フォローして/待っててね", "Truyện tiếp theo, theo dõi kênh và chờ nhé")


def vi_tri_ja(gia_tri, so, mac_dinh="giua"):
    """'phai_tren' hoặc '0.3;0.7' -> (x, y) tỉ lệ."""
    g = (gia_tri or mac_dinh).strip()
    m = re.fullmatch(r"([\d.]+)\s*[,;]\s*([\d.]+)", g)
    if m:
        return float(m.group(1)), float(m.group(2))
    if g not in JA_VI_TRI:
        canh_bao(so, f"vị trí lạ {g!r}, dùng 'giua'")
    return JA_VI_TRI.get(g, JA_VI_TRI["giua"])


def ve_am_thanh(lop, am_thanh, W, H, toi, so):
    """Chữ tiếng động (擬音), ví dụ 'ズバッ@phai_duoi | ドンッ@0.3;0.7:do'."""
    for muc in [x.strip() for x in (am_thanh or "").split("|") if x.strip()]:
        m = re.fullmatch(r"([^@:]+)(?:@([^:]+))?(?::(\w+))?", muc)
        if not m:
            canh_bao(so, f"tiếng động không hiểu: {muc!r}")
            continue
        chu, vt, mau_ten = m.group(1).strip(), m.group(2), m.group(3)
        x, y = vi_tri_ja(vt, so, "trai_duoi")
        co = JA_CO["am_thanh"] * S
        f = phong(FONT_JA, co, 900)
        mau = DO if mau_ten == "do" else (TRANG if toi else (30, 30, 40))
        vien_mau = DEN if toi or mau_ten == "do" else TRANG
        rong = int(f.getlength(chu)) + co
        t = Image.new("RGBA", (rong, co * 2), (0, 0, 0, 0))
        ImageDraw.Draw(t).text((rong / 2, co * 1.35), chu, font=f, fill=mau, anchor="ms",
                               stroke_width=7 * S, stroke_fill=vien_mau)
        t = t.rotate(10, expand=True, resample=Image.BICUBIC)
        px = int(min(max(x * W - t.size[0] / 2, 0), W - t.size[0]))
        py = int(min(max(y * H - t.size[1] / 2, 0), H - t.size[1]))
        lop.alpha_composite(t, (px, py))


def dong_dau(lop, kenh, W, H):
    if not kenh:
        return
    f = phong(FONT_VI, 24 * S, 600)
    ImageDraw.Draw(lop).text((W - 26 * S, H - 24 * S), kenh, font=f, fill=(255, 255, 255, 190),
                             anchor="rs", stroke_width=2 * S, stroke_fill=(0, 0, 0, 150))


def hu_cau(d, W, H):
    f = phong(FONT_JA, 28 * S, 600)
    d.text((W / 2, H - 70 * S), "※この物語はフィクションです", font=f, fill=TRANG,
           anchor="ms", stroke_width=3 * S, stroke_fill=(0, 0, 0))


def ve_ja(dong, tranh, so, cuoi=False, bia=False, kenh="", mau_kenh=(200, 62, 58)):
    W, H = JA_W * S, JA_H * S
    loai = (dong.get("loai") or "canh").strip()
    hoi = (dong.get("hoi_tuong") or "").strip() == "co"
    if loai == "the_chu":
        nen = Image.new("RGB", (W, H), (10, 10, 10))
    else:
        nen = cat_vua(tranh, W, H, dong["_cat"])
        if hoi:
            nen = phu_hoi_tuong(nen)
        hu = (dong.get("hieu_ung") or "").strip()
        if hu:
            nen, ok = ve_tap_trung(nen, hu, toi=hoi or loai == "noi_tam", seed=so)
            if not ok:
                canh_bao(so, f"hiệu ứng lạ {hu!r}, bỏ qua")
    lop = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lop)
    bong = tach_thoai(dong.get("thoai"), dong.get("bong"), ["phai_tren", "trai_duoi", "giua"])
    so_do = so_bong_do(dong.get("chu_do"))
    tu_khoa = dong.get("tu_khoa_do")
    loi_ke = (dong.get("loi_ke") or "").strip()
    phong_to = 1.12 if bia else 1.0
    da_dat = []

    def do_cua(chu):
        return {i for i, x in enumerate(danh_dau_do(chu, tu_khoa)) if x}

    for c, _ in bong:
        if len(c.replace("/", "")) > 25:
            canh_bao(so, f"bong bóng dài {len(c)} ký tự (> 25): {c}")
    if len(loi_ke) > 25:
        canh_bao(so, f"lời kể dài {len(loi_ke)} ký tự (> 25)")

    if loai in ("the_chu", "noi_tam"):
        if loai == "noi_tam":
            d.rectangle((0, 0, W, H), fill=(0, 0, 0, int(255 * 0.7)))
        noi_dung = [c for c, _ in bong] or ([loi_ke] if loai == "the_chu" else [])
        if loai == "the_chu" and bong and loi_ke:
            noi_dung = [loi_ke] + noi_dung
        chu = "/".join(noi_dung)
        co = int(JA_CO[loai] * phong_to) * S
        cot = chia_cot(tach_o(chu), JA_COT[loai])
        while True:
            rong, cao = do_khoi_doc(cot, co)
            if (rong <= W * 0.8 and cao <= H * 0.72) or co <= 40 * S:
                break
            co -= 4 * S
        mau = DO_SANG if (dong.get("chu_do") or "").strip() else TRANG
        ve_khoi_doc(lop, cot, (W - rong) / 2, (H - cao) / 2, co, mau, do=do_cua(chu), mau_do=DO_SANG)
        if loai == "the_chu":
            loi_ke = ""  # đã in ở giữa

    if loi_ke:
        co = JA_CO["loi_ke"] * S
        cot = chia_cot(tach_o(loi_ke), JA_COT["loi_ke"])
        rong, cao = do_khoi_doc(cot, co)
        dem = 22 * S
        x1, y0 = W - 34 * S, 34 * S
        hop = (x1 - rong - 2 * dem, y0, x1, y0 + cao + 2 * dem)
        d.rectangle(hop, fill=(255, 250, 236), outline=DEN, width=3 * S)
        ve_khoi_doc(lop, cot, hop[0] + dem, hop[1] + dem, co, DEN, dam=700, do=do_cua(loi_ke))
        da_dat.append((hop[0] - 10 * S, hop[1], hop[2], hop[3] + 14 * S))

    if loai not in ("the_chu", "noi_tam"):
        for i, (c, vt) in enumerate(bong, 1):
            vt, _, kieu = vt.partition(":")
            kieu = "gai" if i in so_do else (kieu.strip() or "thuong")
            if kieu not in ("thuong", "gai", "den", "nghi"):
                canh_bao(so, f"kiểu bong bóng lạ {kieu!r}, dùng 'thuong'")
                kieu = "thuong"
            khoa = "gai" if kieu == "gai" else "thuong"
            co = int(JA_CO[khoa] * phong_to) * S
            toi_da = JA_COT[khoa]
            kiem_cot(so, c, toi_da, "bong bóng")
            cot = chia_cot(tach_o(c), toi_da)
            rong, cao = do_khoi_doc(cot, co)
            a = rong / 2 * 1.3 + 24 * S
            b = cao / 2 * 1.2 + 28 * S
            a = max(a, b * 0.55)
            if kieu == "gai":
                a, b = a * 1.12, b * 1.1
            if 2 * a > W * 0.6:
                canh_bao(so, f"bong bóng rộng {2 * a / W:.0%} khung, dễ che mặt: chia ít cột hơn")
            tx, ty = vi_tri_ja(vt, so)
            le = 16 * S
            hop = kep((tx * W - a, ty * H - b, tx * W + a, ty * H + b), W, H, le)
            hop = chong_lan(hop, da_dat, (W, H))
            hop = kep(hop, W, H, le)
            da_dat.append(hop)
            cx, cy = (hop[0] + hop[2]) / 2, (hop[1] + hop[3]) / 2
            vien = 3 * S
            huong = (W / 2 - cx, H * 0.62 - cy)
            if math.hypot(*huong) < 1:
                huong = (0, 1)
            mau_chu, mau_do = DEN, DO
            if kieu == "gai":
                ve_bong_gai(d, cx, cy, a / 1.1, b / 1.1, vien)
                mau_chu = DO if not tu_khoa else DEN
            elif kieu == "den":
                ve_bong_tron(d, cx, cy, a, b, huong, vien, nen=(16, 16, 16), mau_vien=TRANG)
                mau_chu, mau_do = TRANG, DO_SANG
            elif kieu == "nghi":
                ve_bong_nghi(d, cx, cy, a, b, huong, vien)
            else:
                ve_bong_tron(d, cx, cy, a, b, huong, vien)
            ve_khoi_doc(lop, cot, cx - rong / 2, cy - cao / 2, co, mau_chu, do=do_cua(c), mau_do=mau_do)

    ve_am_thanh(lop, dong.get("am_thanh"), W, H, toi=hoi or loai in ("noi_tam", "the_chu"), so=so)
    if cuoi:
        hu_cau(d, W, H)
    dong_dau(lop, kenh, W, H)
    if bia:
        k = 16 * S
        d.rectangle((0, 0, W - 1, H - 1), outline=mau_kenh + (255,), width=k)

    anh = Image.alpha_composite(nen.convert("RGBA"), lop).convert("RGB")
    return anh.resize((JA_W, JA_H), Image.LANCZOS)


def ve_the_cuoi_ja(kenh, mau_kenh=(200, 62, 58)):
    """Thẻ cuối: mời theo dõi + ghi chú truyện hư cấu."""
    W, H = JA_W * S, JA_H * S
    nen = Image.new("RGBA", (W, H), (250, 243, 230, 255))
    d = ImageDraw.Draw(nen)
    d.rectangle((0, 0, W - 1, H - 1), outline=mau_kenh + (255,), width=16 * S)
    chu = THE_CUOI_JA[0]
    co = 92 * S
    cot = chia_cot(tach_o(chu), 7)
    rong, cao = do_khoi_doc(cot, co)
    do = {i for i, x in enumerate(danh_dau_do(chu, "フォロー")) if x}
    ve_khoi_doc(nen, cot, (W - rong) / 2, H * 0.40 - cao / 2, co, DEN, do=do, mau_do=mau_kenh)
    if kenh:
        f = phong(FONT_VI, 52 * S, 700)
        d.text((W / 2, H * 0.80), kenh, font=f, fill=mau_kenh, anchor="ms")
    f = phong(FONT_JA, 28 * S, 600)
    d.text((W / 2, H - 70 * S), "※この物語はフィクションです", font=f, fill=(90, 80, 70), anchor="ms")
    return nen.convert("RGB").resize((JA_W, JA_H), Image.LANCZOS)


# ---------------------------------------------------------------- khuôn Việt
VI_W, VI_H = 1080, 1440
VI_CHU = 430  # chiều cao vùng chữ phía trên
VI_TRANH = 950  # chiều cao vùng tranh
VI_VI_TRI = {
    "trai": (0.27, 0.17), "phai": (0.73, 0.17), "giua": (0.50, 0.17),
    "trai_tren": (0.27, 0.17), "phai_tren": (0.73, 0.17),
    "trai_duoi": (0.27, 0.80), "phai_duoi": (0.73, 0.80),
}
_NEN_KEM = {}


def nen_kem(W, H):
    if (W, H) not in _NEN_KEM:
        hat = Image.effect_noise((W, H), 22).convert("RGB")
        _NEN_KEM[(W, H)] = Image.blend(Image.new("RGB", (W, H), KEM), hat, 0.05)
    return _NEN_KEM[(W, H)].copy()


def danh_dau_do(chu, tu_khoa):
    do = [False] * len(chu)
    for k in [x.strip() for x in (tu_khoa or "").split(",") if x.strip()]:
        for m in re.finditer(re.escape(k), chu):
            for i in range(m.start(), m.end()):
                do[i] = True
    return do


def xep_dong(chu, do, f, rong_toi_da):
    """Chia đoạn thành dòng theo từ. Trả về [[(từ, [cờ đỏ])]]. '/' ép xuống dòng."""
    dong, hien, rong_hien = [], [], 0
    khoang = f.getlength(" ")
    i = 0
    for m in re.finditer(r"\S+", chu):
        tu = m.group()
        co_do = do[m.start():m.end()]
        if tu == "/":
            dong.append(hien)
            hien, rong_hien = [], 0
            continue
        r = f.getlength(tu)
        if hien and rong_hien + khoang + r > rong_toi_da:
            dong.append(hien)
            hien, rong_hien = [], 0
        rong_hien += (khoang if hien else 0) + r
        hien.append((tu, co_do))
        i += 1
    if hien:
        dong.append(hien)
    return dong


def ve_doan_ngang(d, chu, tu_khoa, hop, co_max, co_min, mau, mau_do, max_dong, so, ten="lời kể",
                  dam=700, gian=1.38):
    chu = unicodedata.normalize("NFC", chu.strip())
    do = danh_dau_do(chu, tu_khoa)
    x0, y0, x1, y1 = hop
    co = co_max
    while True:
        f = phong(FONT_VI, co, dam)
        dong = xep_dong(chu, do, f, x1 - x0)
        if (len(dong) <= max_dong and len(dong) * co * gian <= y1 - y0) or co <= co_min:
            break
        co -= 2 * S
    if len(dong) > max_dong or len(dong) * co * gian > y1 - y0:
        canh_bao(so, f"{ten} tràn khung ({len(dong)} dòng)")
    khoang = f.getlength(" ")
    cao = len(dong) * co * gian
    y = y0 + (y1 - y0 - cao) / 2 + co * gian * 0.5 + co * 0.36
    for dg in dong:
        rong = sum(f.getlength(t) for t, _ in dg) + khoang * (len(dg) - 1)
        x = x0 + (x1 - x0 - rong) / 2
        for t, cd in dg:
            # vẽ từng khúc cùng màu
            k = 0
            while k < len(t):
                j = k
                while j < len(t) and cd[j] == cd[k]:
                    j += 1
                khuc = t[k:j]
                d.text((x, y), khuc, font=f, fill=mau_do if cd[k] else mau, anchor="ls")
                x += f.getlength(khuc)
                k = j
            x += khoang
        y += co * gian
    return co


def ve_vi(dong, tranh, ten_truyen, so):
    W, H = VI_W * S, VI_H * S
    loai = (dong.get("loai") or "canh").strip()
    loi_ke = (dong.get("loi_ke") or "").strip()
    tu_khoa = dong.get("tu_khoa_do")
    bong = tach_thoai(dong.get("thoai"), dong.get("bong"), ["phai", "trai", "giua"])

    if loai == "the_chu":
        nen = Image.new("RGB", (W, H), (30, 28, 26))
        d = ImageDraw.Draw(nen)
        chu = loi_ke or " / ".join(c for c, _ in bong)
        ve_doan_ngang(d, chu, tu_khoa, (110 * S, 300 * S, W - 110 * S, H - 300 * S),
                      66 * S, 40 * S, (250, 246, 238), DO_SANG, 6, so, "thẻ chữ", dam=700, gian=1.45)
        mau_chan = (150, 142, 130)
    else:
        nen = nen_kem(W, H)
        t = cat_vua(tranh, W, VI_TRANH * S, dong["_cat"], tam_y=0.45)
        hoi = (dong.get("hoi_tuong") or "").strip() == "co"
        if hoi:
            t = phu_hoi_tuong(t)
        hu = (dong.get("hieu_ung") or "").strip()
        if hu:
            t, ok = ve_tap_trung(t, hu, toi=hoi, seed=so)
            if not ok:
                canh_bao(so, f"hiệu ứng lạ {hu!r}, bỏ qua")
        nen.paste(t, (0, VI_CHU * S))
        d = ImageDraw.Draw(nen)
        if loi_ke:
            so_chu = len(loi_ke.replace("/", " ").split())
            if not 20 <= so_chu <= 35:
                canh_bao(so, f"lời kể {so_chu} chữ (chuẩn 20–35)")
            ve_doan_ngang(d, loi_ke, tu_khoa, (56 * S, 30 * S, W - 56 * S, (VI_CHU - 24) * S),
                          52 * S, 36 * S, (34, 30, 26), DO, 5, so)
        lop = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        dl = ImageDraw.Draw(lop)
        da_dat = []
        for c, vt in bong:
            c = unicodedata.normalize("NFC", c)
            if len(c.split()) > 20:
                canh_bao(so, f"thoại dài {len(c.split())} chữ (> 20): {c}")
            co = 38 * S
            f = phong(FONT_VI, co, 700)
            rong_bong = 400 * S
            dg = xep_dong(c, [False] * len(c), f, rong_bong)
            while len(dg) > 1 and rong_bong > 160 * S:  # cân dòng, tránh một chữ lẻ
                thu = xep_dong(c, [False] * len(c), f, rong_bong - 10 * S)
                if len(thu) != len(dg):
                    break
                rong_bong -= 10 * S
                dg = thu
            gian = 1.3
            rong = max(sum(f.getlength(t) for t, _ in x) + f.getlength(" ") * (len(x) - 1) for x in dg)
            cao = len(dg) * co * gian
            a = rong / 2 * 1.36 + 24 * S
            b = cao / 2 * 1.45 + 22 * S
            tx, ty = VI_VI_TRI.get(vt, VI_VI_TRI["giua"])
            if vt not in VI_VI_TRI:
                canh_bao(so, f"vị trí bong bóng lạ {vt!r}, dùng 'giua'")
            cx, cy = tx * W, VI_CHU * S + ty * VI_TRANH * S
            le = 16 * S
            hop = kep((cx - a, cy - b, cx + a, cy + b), W, H, le)
            hop = (hop[0], max(hop[1], (VI_CHU + 12) * S), hop[2], max(hop[3], (VI_CHU + 12) * S + 2 * b))
            hop = chong_lan(hop, da_dat, (W, (VI_CHU + VI_TRANH) * S))
            da_dat.append(hop)
            cx, cy = (hop[0] + hop[2]) / 2, (hop[1] + hop[3]) / 2
            huong = (W / 2 - cx, (VI_CHU + VI_TRANH * 0.6) * S - cy)
            ve_bong_tron(dl, cx, cy, a, b, huong, 3 * S)
            y = cy - cao / 2 + co * gian * 0.5 + co * 0.36
            for x in dg:
                chu = " ".join(t for t, _ in x)
                dl.text((cx - f.getlength(chu) / 2, y), chu, font=f, fill=DEN, anchor="ls")
                y += co * gian
        nen = Image.alpha_composite(nen.convert("RGBA"), lop).convert("RGB")
        d = ImageDraw.Draw(nen)
        mau_chan = (138, 126, 110)

    f = phong(FONT_VI, 24 * S, 500)
    d.text((W / 2, H - 22 * S), f"{ten_truyen}  ·  {so}", font=f, fill=mau_chan, anchor="ms")
    return nen.resize((VI_W, VI_H), Image.LANCZOS)


# ---------------------------------------------------------------- trang xem nhanh
def xem_nhanh(anh, duong_dan, so_cot=6, rong=270):
    cao = max(int(rong * x.size[1] / x.size[0]) for x in anh)
    hang = math.ceil(len(anh) / so_cot)
    trang = Image.new("RGB", (so_cot * (rong + 10) + 10, hang * (cao + 44) + 10), (235, 235, 235))
    d = ImageDraw.Draw(trang)
    f = phong(FONT_VI, 22, 700)
    for i, a in enumerate(anh):
        x = 10 + (i % so_cot) * (rong + 10)
        y = 10 + (i // so_cot) * (cao + 44)
        trang.paste(a.resize((rong, int(rong * a.size[1] / a.size[0])), Image.LANCZOS), (x, y))
        d.text((x + rong / 2, y + cao + 30), f"{i + 1:02d}", font=f, fill=(40, 40, 40), anchor="ms")
    trang.save(duong_dan, quality=88)


# ---------------------------------------------------------------- chạy
def them_dai_dich(anh, vi, so):
    """Bản duyệt: thêm dải dịch tiếng Việt dưới ảnh. ' / ' = xuống dòng."""
    f = phong(FONT_VI, 30, 500)
    f_nhan = phong(FONT_VI, 22, 700)
    W = anh.size[0]
    dong = []
    for doan in [x.strip() for x in re.split(r"\s+/\s+", vi or "") if x.strip()] or ["(chưa có bản dịch)"]:
        doan = unicodedata.normalize("NFC", doan)
        for dg in xep_dong(doan, [False] * len(doan), f, W - 80):
            dong.append(" ".join(t for t, _ in dg))
    cao = 60 + 42 * len(dong) + 20
    ra = Image.new("RGB", (W, anh.size[1] + cao), (28, 28, 30))
    ra.paste(anh, (0, 0))
    d = ImageDraw.Draw(ra)
    y = anh.size[1] + 36
    d.text((40, y), f"BẢN DUYỆT · ảnh {so:02d} · không đăng", font=f_nhan, fill=(150, 150, 150), anchor="ls")
    y += 46
    for x in dong:
        d.text((40, y), x, font=f, fill=(245, 240, 230), anchor="ls")
        y += 42
    return ra


def doc_kich_ban(duong_dan):
    with open(duong_dan, encoding="utf-8-sig", newline="") as fh:
        dong = []
        for r in csv.DictReader(fh):
            if None in r:
                sys.exit(f"Dòng anh_so={r.get('anh_so')}: thừa cột. Ô có dấu phẩy phải đặt trong ngoặc kép.")
            r = {(k or "").strip(): (v or "").strip() for k, v in r.items()}
            if r.get("anh_so"):
                dong.append(r)
    return dong


def main(argv=None):
    p = argparse.ArgumentParser(description="Xuất bộ ảnh lướt TikTok (khuôn Nhật / Việt)")
    p.add_argument("--thi-truong", choices=["ja", "vi"], required=True)
    p.add_argument("--kich-ban", required=True)
    p.add_argument("--tranh", required=True, help="thư mục chứa t01.png, t02.png...")
    p.add_argument("--ra", required=True, help="thư mục xuất 01.jpg...")
    p.add_argument("--ten-truyen", default="", help="tên truyện (chân trang khuôn Việt)")
    p.add_argument("--khong-xem-nhanh", action="store_true")
    p.add_argument("--khong-ban-duyet", action="store_true", help="khuôn Nhật: không xuất bản duyệt")
    p.add_argument("--kenh", default="", help="tên tài khoản, ví dụ @abc: đóng dấu góc ảnh và in ở thẻ cuối")
    p.add_argument("--mau-kenh", default="#C83E3A", help="màu riêng của kênh (viền ảnh bìa, thẻ cuối)")
    p.add_argument("--khong-the-cuoi", action="store_true", help="khuôn Nhật: không thêm thẻ cuối mời theo dõi")
    a = p.parse_args(argv)

    dong = doc_kich_ban(a.kich_ban)
    if not dong:
        sys.exit("Kịch bản trống.")
    tran = 35
    if len(dong) > tran:
        sys.exit(f"Có {len(dong)} ảnh, TikTok chỉ nhận tối đa {tran}.")
    the_cuoi = a.thi_truong == "ja" and not a.khong_the_cuoi
    if len(dong) + the_cuoi > tran:
        sys.exit(f"Có {len(dong)} ảnh + thẻ cuối, TikTok chỉ nhận tối đa {tran}.")
    if a.thi_truong == "ja" and not 14 <= len(dong) <= 22:
        CANH_BAO.append(f"cả bài: {len(dong)} ảnh truyện (khuôn Nhật chuẩn 14–22)")
    if a.thi_truong == "ja" and not a.kenh:
        CANH_BAO.append("chưa có --kenh: ảnh không đóng dấu tên kênh")
    mau_kenh = tuple(int(a.mau_kenh.lstrip("#")[k:k + 2], 16) for k in (0, 2, 4))
    if a.thi_truong == "vi" and not 25 <= len(dong) <= 35:
        CANH_BAO.append(f"cả bài: {len(dong)} ảnh (khuôn Việt chuẩn 25–35)")

    ra = Path(a.ra)
    ra.mkdir(parents=True, exist_ok=True)
    kho = {}
    ket_qua = []
    duyet = []
    co_duyet = a.thi_truong == "ja" and not a.khong_ban_duyet
    if co_duyet:
        (ra / "duyet").mkdir(exist_ok=True)
    for i, r in enumerate(dong, 1):
        so = int(r["anh_so"])
        if so != i:
            canh_bao(so, f"số thứ tự lệch (dòng {i})")
        if a.thi_truong == "ja" and not r.get("vi") and (r.get("thoai") or r.get("loi_ke")):
            canh_bao(so, "thiếu cột vi (bản dịch để anh duyệt)")
        nguon, cat = doc_cot_anh(so, r.get("anh"))
        r["_cat"] = cat
        tranh = None
        if (r.get("loai") or "canh") != "the_chu":
            if nguon not in kho:
                kho[nguon] = mo_tranh(a.tranh, nguon)
                if kho[nguon] is None:
                    canh_bao(so, f"không thấy tranh t{nguon:02d}, dùng ảnh xám thay")
                    kho[nguon] = tranh_thieu(nguon)
            tranh = kho[nguon]
        if a.thi_truong == "ja":
            anh = ve_ja(r, tranh, so, cuoi=(i == len(dong) and not the_cuoi), bia=(i == 1),
                        kenh=a.kenh, mau_kenh=mau_kenh)
        else:
            anh = ve_vi(r, tranh, a.ten_truyen, so)
        anh.save(ra / f"{i:02d}.jpg", quality=92)
        ket_qua.append(anh)
        if co_duyet:
            bd = them_dai_dich(anh, r.get("vi"), so)
            bd.save(ra / "duyet" / f"{i:02d}.jpg", quality=88)
            duyet.append(bd)

    if the_cuoi:
        i = len(dong) + 1
        anh = ve_the_cuoi_ja(a.kenh, mau_kenh)
        anh.save(ra / f"{i:02d}.jpg", quality=92)
        ket_qua.append(anh)
        if co_duyet:
            bd = them_dai_dich(anh, "Thẻ cuối: " + THE_CUOI_JA[1], i)
            bd.save(ra / "duyet" / f"{i:02d}.jpg", quality=88)
            duyet.append(bd)

    if not a.khong_xem_nhanh:
        xem_nhanh(ket_qua, ra / "xem_nhanh.jpg")
        if duyet:
            xem_nhanh(duyet, ra / "duyet" / "xem_nhanh.jpg", so_cot=4, rong=400)
    print(f"Đã xuất {len(ket_qua)} ảnh vào {ra}")
    if CANH_BAO:
        print("Cảnh báo:")
        for c in CANH_BAO:
            print("  -", c)
    return 0


if __name__ == "__main__":
    sys.exit(main())
