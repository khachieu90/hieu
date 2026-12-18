# Flow chốt: từ nguyên liệu đến bài đăng (14/12/2026, đợt 2 sửa ngày 18/12/2026: chuyển sang ảnh lướt, mỗi bài một truyện trọn)

**Định dạng:** bài ảnh lướt TikTok (photo), 25–35 ảnh khung 3:4. Nét bút chì tô màu nhẹ, chữ tiếng Việt trên nền giấy kem. Mỗi bài là **một truyện trọn**. Chỉ có chữ và nhạc, không giọng đọc. Căn cứ: `hoc-anh-luot.md` (6/6 kênh mẫu Việt đăng ảnh lướt).

```
[0] Hồ sơ kênh (1 lần)
        ↓
[1] Ý tưởng → [2a] Dàn ý → [2b] Kịch bản ảnh → [3] Mô tả ảnh → [4] Tạo ảnh → [5] Xuất bộ ảnh → [6] Đăng & đo
        ↑                                                                                          │
        └──────────────── số liệu quay lại chọn ý tưởng / ngoại truyện ────────────────────────────┘
```

| Bước | Ai làm | Đầu vào | Đầu ra | Điểm kiểm tra | Token |
|---|---|---|---|---|---|
| 0. Hồ sơ kênh (1 lần) | Claude Code viết hồ sơ và mô tả nhân vật, Gemini vẽ ảnh mẫu | 4 điểm anh chốt | `ho_so_kenh/ho_so_kenh.md`, ảnh mẫu 5 nhân vật, khuôn ảnh | Anh duyệt nhân vật và 3 ảnh mẫu | Vừa, 1 lần |
| 1. Ý tưởng | Anh ghi ý thô, Claude Code chuẩn hóa 10–20 ý một lượt | Ý tưởng của anh và mô-típ đã kiểm chứng | `y_tuong/kho_y_tuong.csv` | Đạt 5 điểm cốt truyện, có câu mở | Ít |
| 2a. Dàn ý | Claude Code | Ý tưởng đã chọn | `kich_ban/truyen_XX/dan_y.md` | **Anh duyệt logic truyện** trước khi viết từng ảnh | Vừa |
| 2b. Kịch bản ảnh | Claude Code | Dàn ý đã duyệt | `kich_ban/truyen_XX/kich_ban.csv`, `chu_thich.txt` | Anh duyệt chữ trước khi tạo ảnh | Chính |
| 3. Mô tả ảnh | Code tự ghép | Kịch bản và hồ sơ kênh | Mô tả từng ảnh | Máy tự soát | 0 |
| 4. Tạo ảnh | Gemini API (Claude Code điều khiển) | Mô tả và ảnh mẫu nhân vật | Tranh `t01.png`… (chỉ ảnh có `anh = moi`), trang xem nhanh | Anh xem trang tổng, báo ảnh cần vẽ lại | Rất ít |
| 5. Xuất bộ ảnh | Công cụ Claude Code viết | Tranh, kịch bản, khuôn ảnh | `01.jpg`…`35.jpg` đã có chữ, lưu lên Drive | Anh lướt thử trên điện thoại | Rất ít |
| 6. Đăng và đo | Anh (đăng ảnh lướt, chọn nhạc trong TikTok) | Bộ ảnh + chú thích | `so_lieu/so_lieu.csv`, số sau 48 giờ | Truyện ≥ 3 lần trung vị → viết ngoại truyện | Rất ít |

**Dự phòng bước 4:** anh tự dán mô tả vào ChatGPT, tải ảnh lên Drive theo đúng tên file.

## Bước 2a: Dàn ý (`dan_y.md`, 1 trang)
Dàn ý giữ cho truyện có chiều sâu và logic xuyên suốt. Chưa duyệt dàn ý thì chưa viết kịch bản ảnh.
1. **Tóm tắt 3 câu:** ai bị thiệt, vì sao, kết cục ra sao.
2. **Nhân vật và động cơ:** mỗi nhân vật muốn gì, sợ gì, vì sao hành động như vậy. Kẻ xấu xấu có lý do (tham, sợ mất quyền, thiên vị), không xấu vô cớ.
3. **Dòng thời gian:** các mốc có năm, tuổi, số tiền. Mọi con số phải khớp với nhau từ đầu đến cuối.
4. **Chuỗi nhân quả:** mỗi sự việc là hệ quả của sự việc trước ("vì… nên…"). Không có trùng hợp cứu nguy.
5. **Gài – gặt:** liệt kê chi tiết gài ở đầu truyện và nơi nó được gặt. Chi tiết nào gài mà không gặt thì bỏ.
6. **4 hồi và số ảnh:** theo khung truyện bên dưới.
7. **Câu mở và câu kết:** viết sẵn hai câu này.

## Bước 2b: Kịch bản ảnh (`kich_ban.csv`)
Mỗi dòng một ảnh, các cột:
`anh_so, loai, loi_ke, thoai, bong, tu_khoa_do, mo_ta_canh, nhan_vat, tong_mau, do_vat_nhan, anh, hoi_tuong`
- `loai`: `canh` (ảnh có tranh) | `canh_trong` (tranh bối cảnh không người: phòng khách, ngõ, cổng bệnh viện, bầu trời chiều; lưu vào kho bối cảnh, dùng lại nhiều truyện) | `the_chu` (một câu to trên nền tối, không tranh).
- `the_chu` có 3 vai, mỗi truyện 2–3 thẻ:
  - Nhảy thời gian: "8 năm trước…", "Ba tháng sau."
  - Mỉa mai báo trước, đặt ngay sau cảnh yên ấm: "Tôi đã nghĩ vậy."
  - Câu lắng trước cái kết.
- `loi_ke`: lời kể ngôi "tôi", **20–35 chữ, 2–4 dòng**, đặt ở vùng chữ phía trên.
- `thoai`: câu thoại trong bong bóng trên tranh, dưới 20 chữ. Để trống nếu ảnh không có thoại.
- `bong`: vị trí bong bóng: `trai` | `phai` | `giua`.
- `tong_mau`: `binh_thuong` (kem, vàng ấm) | `xung_dot` (giảm màu, xám xanh) | `cao_trao`.
- `do_vat_nhan`: đồ vật then chốt duy nhất được tô màu nổi. Mỗi truyện một đồ vật hoặc con số giữ cảm xúc.
- `anh`:
  - `moi` = tạo tranh mới.
  - `=05` = dùng lại tranh của ảnh 05.
  - `=05@x,y,r` = cắt phóng từ tranh ảnh 05 thành cận cảnh (tỉ lệ 0–1).
  - Mục tiêu: số tranh cần tạo ít hơn số ảnh 30–40%.
- `hoi_tuong`: `co` = ảnh thuộc đoạn hồi tưởng. Công cụ phủ xám lên tranh. Ảnh đầu đoạn có "Nhớ lại…", ảnh sau đoạn có thẻ nhảy thời gian.
- Một ảnh chỉ một tranh. Không ghép nhiều ô nhỏ vào một ảnh.

### Khung truyện 4 hồi (25–35 ảnh)
| Hồi | Ảnh | Việc cần làm |
|---|---|---|
| 1. Mở | 1–3 | Câu mở (công thức dưới). Đặt nạn nhân và cái giá họ đang trả |
| 2. Đặt nền | 4–8 | Hoàn cảnh; thẻ nhảy thời gian; cảnh yên ấm; thẻ mỉa mai "Tôi đã nghĩ vậy." |
| 3. Leo thang | 9–24 | 3 lần vượt giới hạn, mỗi lần gắn một đồ vật hoặc con số; người đứng giữa né tránh; người thứ ba chứng kiến; cảnh chửi bằng lý lẽ |
| 4. Lật và khép | 25–35 | Sự thật lộ hoặc trả đũa có lý; hậu quả cụ thể bằng con số; câu kết có dư âm |

- **Câu mở (ảnh 1):** một câu kể khoảng 28 chữ. Có tuổi hoặc con số, kèm một biến cố sốc hoặc so sánh bất công, "tôi" ở trong cuộc.
  - Ví dụ: "Em gái chồng ở cữ, bố chồng chuyển ngay 60 triệu. Đến lượt tôi, ông chỉ đưa 600 nghìn."
  - Cấm mở bằng bối cảnh bình thường hoặc đạo lý.
- **Đổi chiều mỗi 3–5 ảnh:** một tin mới, một lời nói dối lộ ra hoặc một lần đáp trả.
- **Cảnh chửi bằng lý lẽ:**
  - Mỗi câu một ảnh, xen kẽ mặt người nói với tranh minh họa đúng điều câu đó nói.
  - Câu chốt tô đỏ.
  - Theo 3 bước: nêu quy tắc → đưa sự thật cụ thể vạch ra kẻ xấu nói một đằng làm một nẻo → chốt nguyên tắc.
- **Câu kết:** khép lại, không treo. Một câu lặng có dư âm, ví dụ một câu thoại ngắn hoặc một hình ảnh đồ vật nhấn.

### Kiểm tra cốt truyện (5 điểm bắt buộc)
1. Đúng–sai rõ: người xem biết ngay phải đứng về ai.
2. Nạn nhân yếu thế: trẻ con, người già, người đang ốm, mẹ bỉm.
3. Mỗi truyện một đồ vật hoặc con số giữ cảm xúc.
4. Có người thứ ba phán xử: hàng xóm, bác sĩ, họ hàng, sếp.
5. Kẻ xấu có biệt danh dễ nhớ.

### Văn phong
- Kể kiểu truyện ngắn Trung (Zhihu): câu ngắn, kể thẳng, không than thở dài.
- Có con số tiền cụ thể; mỗi đoạn một sự việc.
- Tiếng Việt đời thường, xưng hô đúng vai (mẹ chồng, em chồng, bố chồng).
- Không dùng từ Hán Việt nặng.

### Chú thích khi đăng (`chu_thich.txt`)
- Dòng 1: câu móc lấy từ ảnh 1, rút còn dưới 15 chữ.
- Dòng 2: Kẻ xấu: "…" → Tôi: "…" → kết lửng ("…và kết cục là", "Không ai ngờ…").
- 3–5 hashtag chủ đề: `#truyenhay #nhachong #giadinh` + 1–2 thẻ riêng truyện.

## Khuôn ảnh (bước 5)
- 1080×1440 (3:4), nền giấy kem.
- **Vùng chữ** khoảng 30% phía trên: lời kể 2–4 dòng, chữ đậm, từ khóa đỏ.
- **Tranh** ở dưới. Bong bóng thoại do code vẽ lên tranh, đặt theo cột `bong`.
- **Chân trang:** tên truyện + số trang, chữ nhỏ.
- **Thẻ chữ:** nền tối, chữ trắng to giữa ảnh, từ khóa đỏ.
- **Hồi tưởng:** phủ xám/tối lên tranh.
- Không viết chữ trong tranh do Gemini vẽ. Mọi chữ do code thêm.
- Xuất `01.jpg`…`35.jpg`. Tối đa 35 ảnh (giới hạn của TikTok).
- Kiểm tra trước khi giao: số ảnh, dấu tiếng Việt, chữ không tràn khung, không bong bóng che mặt nhân vật.
- **MP4 để sau:** nếu muốn thử video, công cụ ghép thêm chuyển động máy quay theo `hoc-manga-may-quay.md` (90% ảnh đứng yên, 3 giây/ảnh). Không phải định dạng chính.

## Nhạc (bước 6, anh chọn trong TikTok)
- Nhạc không lời nhẹ trong thư viện TikTok: piano, violin, hộp nhạc. Ví dụ: "Violin and Bow", "Deep Reflection", "Moonlit Letter", "Silent Drizzle on Keys", "Paper Rain Window".
- Truyện buồn có thể dùng bài hát Việt buồn đang thịnh.
- Không dùng nhạc sôi động.

## Google Drive
```
Kenh-truyen/
├── 00_ho_so_kenh/          ← ảnh mẫu nhân vật
│   └── boi_canh/           ← kho tranh cảnh trống dùng lại
└── truyen_01/
    ├── tranh/              ← t01.png ... (tranh chưa có chữ)
    └── xuat/               ← 01.jpg ... (ảnh đã có chữ, để đăng)
```

## Lịch 30 ngày đầu
| Ngày | Việc | Mục tiêu |
|---|---|---|
| 1–10 | 1 truyện trọn mỗi 1–2 ngày, cùng dàn nhân vật, cùng giờ (18–21h) | Tìm 2–3 truyện có view 48 giờ gấp 3 lần trung vị |
| 11–20 | Truyện mạnh nhất viết ngoại truyện hoặc phần tiếp (vẫn trọn trong 1 bài); xen truyện mới | Ngoại truyện giữ ≥ 40% view truyện gốc |
| 21–30 | Ổn định nhịp 4–5 truyện/tuần, thử 1 bối cảnh phụ | Có bình luận xin truyện tiếp |

**Đổi hướng khi:** sau 30 bài không bài nào vượt 5 lần trung vị → đổi hình ảnh hoặc kiểu nhân vật, giữ tài khoản.

## Thứ tự triển khai
1. Viết công cụ bước 3–5 (xuất bộ ảnh), chạy thử bằng tranh giả.
2. Bước 0: hồ sơ kênh và ảnh mẫu nhân vật (cần Gemini có tiền).
3. Truyện 1: dàn ý → kịch bản → ảnh → đăng thử.
