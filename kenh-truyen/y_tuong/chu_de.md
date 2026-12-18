# Kho chủ đề Nhật: mỗi chủ đề một nguồn nguyên liệu riêng (18/12/2026)

Anh dặn: học càng nhiều chủ đề càng tốt, **không gộp vào một chủ đề**. File này là kho theo từng chủ đề. Mỗi đợt học mới bổ sung vào đây.

## Cách đo
- Nguồn: 4.285 bài của 20+ kênh Nhật đã học (TikTok + YouTube), có lượt xem và mô tả.
- Gán chủ đề bằng từ khóa tiếng Nhật trong tiêu đề/mô tả (`tools/phan_chu_de.py`). Một bài có thể thuộc nhiều chủ đề.
- **Chỉ số** = view của bài ÷ view trung vị của chính kênh đó, rồi lấy trung vị theo chủ đề. 1,0 = ngang bài thường của kênh; 2,0 = gấp đôi. Cách này loại bỏ chênh lệch kênh to/kênh nhỏ.
- Dữ liệu thô top 25 bài mỗi chủ đề: `chu_de_top.json`.

## Bảng chủ đề

| Chủ đề | Bài | Kênh | Chỉ số | Bài ≥ 3 lần | Độ tin |
|---|---|---|---|---|---|
| Trường học, giáo viên (学校・先生) | 271 | 13 | **3,37** | **54%** | Vừa: phần lớn nhờ 1 loạt truyện "cô giáo hai mặt" của ponko (6,3 lần) |
| Mẹ bỉm, hội phụ huynh (ママ友・保育園) | 132 | 5 | **1,94** | **31%** | Khá: mạnh ở 3 kênh (ponko 3,3; youichi 2,9; haruto 1,1) |
| Cảm động, ân tình (感動・恩返し) | 140 | 12 | 1,08 | 19% | Khá: loạt "trả ơn sau 10 năm" của ran_gonza đạt 5–38 lần |
| Tình yêu (恋愛) | 1.166 | 16 | 0,95 | 17% | Cao |
| Công sở (職場・同僚) | 262 | 10 | 1,04 | 15% | Khá: honda 5,3; youichi 2,6 |
| Siêu nhiên (心霊・不思議) | 36 | 9 | 0,89 | 14% | **Thấp: chưa có kênh chuyên** |
| Vợ chồng, ngoại tình (夫・浮気・離婚) | 1.583 | 17 | 1,03 | 8% | Cao |
| Nơi công cộng (電車・優先席) | 101 | 10 | 1,09 | 8% | Vừa |
| Hàng xóm (近所・隣人) | 26 | 8 | 1,19 | 8% | Thấp |
| Khách hàng quá quắt (客・カスハラ) | 45 | 9 | 1,01 | 7% | Thấp |
| Trinh thám (推理・謎) | 50 | 10 | 0,92 | 6% | **Thấp: chưa có kênh chuyên** |
| Kẻ ám ảnh (ヒトコワ・執着) | 46 | 6 | 0,31 | 7% | **Thấp: chưa có kênh chuyên** |
| Mẹ chồng, nhà chồng (義母・義実家) | 517 | 10 | 1,09 | 4% | Cao |
| Tiền bạc, gia tài (お金・相続) | 98 | 10 | 0,97 | 4% | Vừa |
| Con cái, sinh nở (育児・出産) | 941 | 17 | 1,02 | 4% | Cao |
| Chăm bố mẹ (親・介護) | 559 | 13 | 1,04 | 2% | Cao |
| Tội phạm (事件・詐欺) | 131 | 10 | 0,79 | 2% | **Thấp: chưa có kênh chuyên** |

**Đọc bảng:** "mẹ chồng" là chủ đề đông nhất nhưng ít bài bùng nổ (4%). "Trường học" và "mẹ bỉm" có tỉ lệ bài bùng nổ cao nhất. Trinh thám, tội phạm, siêu nhiên, kẻ ám ảnh: số liệu hiện tại chỉ là bài lẻ trong kênh gia đình, chưa nói được gì. **Cần kênh chuyên các mảng này** (chờ anh gửi).

## Mô-típ mạnh theo chủ đề (tóm tắt tiếng Việt, kèm view)

### Trường học, giáo viên
- Cô giáo nhà trẻ tự tin vào nhan sắc, khinh trẻ "xấu", hai mặt với phụ huynh → lộ ngoại tình với bố học sinh (ponko, 3,8 triệu; 64,8 lần).
- Cô giáo luyện thi bằng cấp cao coi thường mọi người (ponko, 1,4 triệu; 23,9 lần).
- Nữ sinh nghèo cho ông lão rách rưới 1 vạn yên cuối cùng → hôm sau ông là chủ tịch hội đồng trường, vạch trần gian lận (ran_gonza, 1,1 triệu; 26,3 lần).

### Mẹ bỉm, hội phụ huynh
- Cô giáo nhà trẻ hay bắt nạt, có "bộ mặt thật" (ponko, 759 nghìn; 13 lần).
- Đồng nghiệp/mẹ bỉm "ズル子" (kẻ chơi bẩn) bị trưởng phòng "chửi bằng lý lẽ" mà vẫn không biết xấu hổ (youichi, 3,2 triệu; 20,1 lần).

### Công sở
- Đồng nghiệp "痛女" (người đàn bà lố) chế giễu mẹ đơn thân → kết cục (honda, 364 nghìn; 14,9 lần).
- Người đàn ông xăm kín người không ai dám chữa, chỉ y tá mới phát hiện "vết thương" 15 năm (ran_gonza, 368 nghìn; 8,8 lần).

### Cảm động, ân tình
- Ông cho cháu 50 vạn yên, một năm sau số tiền quay về theo cách không ngờ (ran_gonza, 1,6 triệu; 38,3 lần).
- Cô bé 10 yên mua 1 quả dâu, ông chủ tặng nguyên bánh kem → 10 năm sau cô thành người thành đạt, cứu tiệm sắp đóng cửa (ran_gonza, 381 nghìn; 9,1 lần).
- Đôi vợ chồng già quên ví ở nhà hàng sang, chủ tiệm mời cơm lươn → chủ tiệm sắp bị đuổi vì nợ, kết bất ngờ (ran_gonza, 804 nghìn; 19,3 lần).

### Nơi công cộng
- Người phụ nữ tự xưng có bầu chiếm ghế tàu cao tốc hạng sang → lời nói dối bị lật (ran_gonza, 258 nghìn; 6,2 lần).
- "Bà mẹ mượn mượn": cái gì cũng đòi mượn, "có mất gì đâu" (haruto, 1,2 triệu).

### Hàng xóm, nhà cửa
- Chị dâu đuổi em chồng "ăn bám" ra khỏi căn hộ cao cấp → căn hộ là của em chồng, em là người đóng thuế cao (haruto, 1,1 triệu). Cùng kiểu với video mẫu của anh.
- Thằng con nhà hàng xóm côn đồ gõ cửa lúc nửa đêm hỏi "mua ở đâu?" (etrachan, 9,3 triệu).

### Mẹ chồng, nhà chồng
- Chị chồng thấy em bé dễ thương đòi "cho chị nuôi" rồi định bế đi (haruto, 4,3 triệu).
- Mẹ chồng ép con dâu nuôi em chồng 40 tuổi ở lì trong nhà (haruto, 2,7 triệu).

### Vợ chồng
- Chồng đẹp trai nhưng bám mẹ và gia trưởng → vợ ly hôn, lấy lại cuộc đời (honda, 470 nghìn; 19,3 lần).
- Chồng đi làm, vợ ôm con: cả hai đều mệt, còn đứa bé thì sao (youichi, 3,1 triệu; 19,5 lần).

## Mô-típ xuyên chủ đề (dùng được ở mọi chủ đề)
1. **Lộ thân phận (正体):** người bị khinh hóa ra là chủ tịch, giám đốc, chủ nhà, người đóng thuế cao. Có ở trường học, cảm động, hàng xóm, video mẫu của anh.
2. **Trả ơn sau nhiều năm (恩返し):** một việc tốt nhỏ có con số cụ thể (10 yên, 1 vạn yên) → 10 năm sau được đền gấp bội.
3. **Hai mặt (表/裏):** ngoài ngọt, trong độc; lộ bằng tin nhắn hoặc ghi âm.
4. **Lời nói dối bị lật trước đám đông:** tự xưng có bầu, tự xưng bị bắt nạt.
5. **Chửi bằng lý lẽ (正論パンチ)** của người có quyền (trưởng phòng, chủ tịch).

## Việc tiếp theo
- Anh gửi kênh chuyên các mảng còn mỏng: trinh thám, tội phạm, siêu nhiên, kẻ ám ảnh, hàng xóm, khách hàng, mẹ bỉm.
- Với mỗi chủ đề có từ 3 kênh chuyên trở lên: em đọc ảnh của bài top và bài cuối bảng, viết thêm cấu trúc, câu mở, cú lật riêng của chủ đề đó.
