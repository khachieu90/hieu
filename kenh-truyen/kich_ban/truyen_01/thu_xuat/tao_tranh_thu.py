#!/usr/bin/env python3
"""Dựng thư mục tranh chạy thử cho truyện 01 (phòng Kịch bản, 18/12).
R1–R4 = tranh gốc thật; N1–N13 = tranh giả 1408x1760 có nhãn, chỉ để soát chữ và bong bóng.
Chạy: python3 tao_tranh_thu.py <thư mục ra>
"""
import sys, random
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

GOC = Path(__file__).resolve().parent.parent / "tranh_goc"
FONT = Path(__file__).resolve().parents[3] / "tools" / "fonts" / "NotoSerif.ttf"
THAT = {1: "muse_panel2.jpg", 3: "muse_panel1.jpg", 12: "muse_panel3.jpg", 14: "muse_panel4.jpg"}
GIA = {4: "N1", 5: "N2", 6: "N3", 7: "N4", 8: "N5", 9: "N6", 10: "N7", 13: "N8",
       17: "N9", 18: "N10", 20: "N11", 21: "N12", 22: "N13"}

ra = Path(sys.argv[1]); ra.mkdir(parents=True, exist_ok=True)
for so, ten in THAT.items():
    Image.open(GOC / ten).convert("RGB").save(ra / f"t{so:02d}.jpg", quality=92)
f = ImageFont.truetype(str(FONT), 90)
for so, ma in GIA.items():
    W, H = 1408, 1760
    img = Image.new("RGB", (W, H)); d = ImageDraw.Draw(img)
    a, b = (236, 214, 180), (196, 160, 120)
    for y in range(H):
        t = y / (H - 1); d.line([(0, y), (W, y)], fill=tuple(int(a[i] * (1 - t) + b[i] * t) for i in range(3)))
    random.seed(so)
    for _ in range(250):
        x, y = random.randint(0, W), random.randint(0, H)
        d.line([(x, y), (x + random.randint(-80, 80), y + random.randint(-10, 10))], fill=(150, 120, 90))
    for cx in (420, 1000):  # hai người, mặt ở giữa khung, tránh góc trên phải
        d.ellipse((cx - 120, 700, cx + 120, 960), fill=(245, 225, 205), outline=(60, 50, 40), width=5)
        d.rounded_rectangle((cx - 200, 980, cx + 200, H), 80, fill=(170, 150, 175), outline=(60, 50, 40), width=5)
    d.text((W / 2, 1650), f"{ma} · anh {so:02d}", font=f, fill=(80, 50, 30), anchor="ms")
    img.save(ra / f"t{so:02d}.png")
print("ok", ra)
