# Prompt chi tiết sản xuất demo manga chuyển động nhẹ 30 giây

Video mẫu: `demo-30s.mp4` (34,9 giây, 1920×1080, 30fps) — cảnh スカッと mẹ chồng / con dâu, 4 panel manga màu, lồng tiếng Nhật 3 giọng, phụ đề Nhật + Việt, zoom Ken Burns, nhịp "thở" nhẹ, rung + đường tốc độ ở cú sốc.

Lưu ý: prompt vẽ panel dưới đây viết lại đúng nội dung đã dùng để tạo 4 panel (file gốc chỉ lưu ảnh, không lưu text prompt). Panel 2–4 tạo bằng cách đưa panel 1 làm ảnh tham chiếu nhân vật ("using the first image as character reference") để giữ mặt/trang phục nhất quán.

---

## 1. Prompt tổng (dán cho AI để sản xuất trọn video)

```
Sản xuất video manga chuyển động nhẹ (limited-motion manga video) 30 giây, khổ ngang 1920×1080, 30fps, phong cách マンガ動画 Nhật Bản (tranh tĩnh + lồng tiếng, KHÔNG phải anime).

CÂU CHUYỆN (スカッと mẹ chồng/con dâu, twist cuối):
Ba năm làm dâu bị mẹ chồng coi thường, hóa ra con dâu mới là giám đốc đại diện của công ty gia đình suốt 3 năm nay.

NHÂN VẬT CỐ ĐỊNH (giữ nguyên mặt, tóc, trang phục mọi panel):
- Con dâu (nhân vật chính, ~30 tuổi): tóc đen dài buộc thấp, áo len kem, vẻ điềm tĩnh, ánh mắt kiên định.
- Mẹ chồng (~60 tuổi): tóc bạc búi cao, kính gọng mảnh, áo cardigan tím đậm, vẻ kiêu kỳ, khinh khỉnh.

4 PANEL MANGA MÀU 16:9 (vẽ panel 1 trước, panel 2–4 dùng panel 1 làm ảnh tham chiếu nhân vật):
- Panel 1: phòng khách nhà Nhật buổi sáng, hai nhân vật đối diện qua bàn trà, không khí căng thẳng.
- Panel 2: cận cảnh mẹ chồng chỉ tay mắng, con dâu cúi đầu bên cạnh.
- Panel 3: con dâu bình tĩnh đưa tập hồ sơ qua bàn, mẹ chồng ngạc nhiên.
- Panel 4: mẹ chồng sốc, mắt mở to, tay ôm ngực; con dâu mỉm cười nhẹ tự tin.
Style: color manga illustration, clean line art, soft cel shading, bright lighting, no text, no speech bubbles, no watermark.

KỊCH BẢN LỒNG TIẾNG NHẬT (7 câu, 3 giọng: dẫn chuyện nữ trầm ấm / mẹ chồng gắt / con dâu nhẹ nhàng):
1. (dẫn) 結婚して三年。義母は、いつも私を見下していた。
2. (mẹ chồng) あんたみたいな嫁、うちの家にはふさわしくないのよ。
3. (mẹ chồng) この家も会社も、全部息子のものなんだから。
4. (con dâu) お義母さん。この書類、もう一度よく見てください。
5. (dẫn) 私が差し出したのは、会社の登記簿だった。
6. (mẹ chồng, sốc) えっ…代表取締役…あんたの名前…？
7. (con dâu) はい。三年前から、私が社長です。
End card: 続きは本編で…

CHUYỂN ĐỘNG NHẸ (ffmpeg):
- Mỗi câu thoại = 1 segment, độ dài = độ dài audio + 0,45s đuôi.
- Ken Burns zoom chậm 1.00→1.10 đến 1.16→1.26 tùy segment, tâm zoom đặt vào mặt người đang nói.
- Nhịp thở: crop dịch dọc sin biên độ 5px, chu kỳ 2,6s.
- Câu 6 (cú sốc): rung ngang giảm dần 0,6s đầu + đường tốc độ.
- Fade in 0,25s đầu mỗi segment.
- Phụ đề: tiếng Nhật cỡ 40 phía trên, tiếng Việt cỡ 54 trong hộp đen mờ phía dưới, hiện dần 0,3s, canh giữa.
- End card 2,2s: panel 4 tối đi, chữ 続きは本編で… + "Còn tiếp trong tập chính…", fade out 0,5s.
- Xuất H.264 CRF 19 + AAC 160k 48kHz.
```

## 2. Prompt vẽ từng panel (tiếng Anh, dùng cho image gen)

**Panel 1 (panel gốc, tạo trước):**
```
Color manga illustration panel, 16:9 landscape. A tense scene in a bright Japanese living room in the morning: a calm woman in her early 30s with long black hair tied low, wearing a cream sweater, sitting across a low tea table from her stern mother-in-law in her 60s with silver hair in a high bun, thin-framed glasses and a dark purple cardigan, arms crossed, looking down on her. Clean line art, soft cel shading, expressive faces, detailed background, no text, no speech bubbles, no watermark.
```

**Panel 2 (đính kèm panel 1 làm tham chiếu nhân vật):**
```
Using the first image as character reference, keep both women's faces, hairstyles and outfits exactly the same. New color manga panel, 16:9: close-up of the mother-in-law pointing her finger and scolding angrily, mouth open mid-shout; the daughter-in-law beside her bowing her head quietly. Same living room, clean line art, soft cel shading, no text, no speech bubbles.
```

**Panel 3 (đính kèm panel 1):**
```
Using the first image as character reference, keep both women's faces, hairstyles and outfits exactly the same. New color manga panel, 16:9: the daughter-in-law calmly sliding a document folder across the tea table toward her mother-in-law, who looks surprised and reaches for it. Same living room, clean line art, soft cel shading, no text, no speech bubbles.
```

**Panel 4 (đính kèm panel 1):**
```
Using the first image as character reference, keep both women's faces, hairstyles and outfits exactly the same. New color manga panel, 16:9: the mother-in-law in shock, eyes wide, hand clutching her chest, document in her other hand; the daughter-in-law smiling faintly with quiet confidence. Dramatic lighting, clean line art, soft cel shading, no text, no speech bubbles.
```

## 3. Kịch bản + giọng đọc đã dùng

| # | Panel | Giọng | Tiếng Nhật | Phụ đề Việt | Zoom | Tâm zoom |
|---|---|---|---|---|---|---|
| 1 | 1 | Dẫn chuyện (nữ trầm ấm, tốc độ 95) | 結婚して三年。義母は、いつも私を見下していた。 | Ba năm làm dâu, mẹ chồng luôn coi thường tôi. | 1.00→1.10 | con dâu |
| 2 | 2 | Mẹ chồng (gắt, tốc độ 92) | あんたみたいな嫁、うちの家にはふさわしくないのよ。 | "Con dâu như cô, không xứng với nhà này đâu." | 1.05→1.16 | mẹ chồng |
| 3 | 2 | Mẹ chồng | この家も会社も、全部息子のものなんだから。 | "Nhà này, công ty này, tất cả là của con trai tôi." | 1.16→1.26 | mẹ chồng |
| 4 | 3 | Con dâu (nhẹ, tốc độ 95) | お義母さん。この書類、もう一度よく見てください。 | "Mẹ xem kỹ lại giấy tờ này một lần nữa đi ạ." | 1.02→1.13 | con dâu |
| 5 | 3 | Dẫn chuyện | 私が差し出したのは、会社の登記簿だった。 | Thứ tôi đưa ra là giấy đăng ký công ty. | 1.13→1.22 | tập hồ sơ |
| 6 | 4 | Mẹ chồng (sốc, chậm) | えっ…代表取締役…あんたの名前…？ | "Hả… giám đốc đại diện… là tên của cô…?" | 1.00→1.14 + rung | mẹ chồng |
| 7 | 4 | Con dâu | はい。三年前から、私が社長です。 | "Vâng. Ba năm nay, con là giám đốc." | 1.14→1.24 | con dâu |
| End | 4 | — | 続きは本編で… | Còn tiếp trong tập chính… | 1.24→1.29, tối dần | giữa |

## 4. Thông số dựng hình (ffmpeg, từ build_demo.py)

- Ảnh panel phóng 2560×1440 → zoompan về 2048×1152 → crop 1920×1080 (chừa biên cho rung/thở).
- Nhịp thở: `crop y = 36 + 5*sin(2πt/2.6)`.
- Rung cú sốc (câu 6): `x += 10*sin(40t)*(0.6-t)` trong 0,6s đầu.
- Fade in 0,25s/segment; phụ đề fade in 0,3s.
- Phụ đề Nhật: Noto Sans CJK Bold 40px, viền đen, y = h-190. Phụ đề Việt: Noto Sans Bold 54px, hộp đen 62% mờ, y = h-125.
- Audio: TTS tiếng Nhật từng câu, segment = audio + 0,45s; nối concat; H.264 CRF 19 preset medium, AAC 160k/48kHz.

## 5. Giới hạn cần biết khi tham khảo

- Chưa có chớp mắt / mấp máy miệng thật (cần tách lớp nhân vật + rig). Chuyển động hiện tại là zoom + thở + rung.
- Ước tính mở rộng: tập 12–16 phút cần ~50–70 panel mới, 1–2 ngày/người; nút thắt là kịch bản tiếng Nhật tự nhiên + kiểm panel nhất quán nhân vật.
