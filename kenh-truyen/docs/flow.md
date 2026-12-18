# Flow chốt: từ nguyên liệu đến video (14/12/2026, cập nhật 18/12/2026 theo bài học 17 kênh manga Nhật)

**Định dạng:** video slide ảnh tĩnh, nét bút chì tô màu nhẹ, chữ tiếng Việt trên nền giấy kem, chỉ có chữ và nhạc (không giọng đọc).

```
[0] Hồ sơ kênh (1 lần)
        ↓
[1] Ý tưởng → [2] Kịch bản → [3] Mô tả ảnh → [4] Tạo ảnh → [5] Ghép video → [6] Đăng & đo
        ↑                                                                          │
        └──────────── số liệu quay lại chọn ý tưởng / series tiếp theo ────────────┘
```

| Bước | Ai làm | Đầu vào | Đầu ra | Điểm kiểm tra | Token |
|---|---|---|---|---|---|
| 0. Hồ sơ kênh (1 lần) | Claude Code viết hồ sơ và mô tả nhân vật, Gemini vẽ ảnh mẫu | 4 điểm anh chốt | `ho_so_kenh/ho_so_kenh.md`, ảnh mẫu 5 nhân vật, khuôn video | Anh duyệt nhân vật và slide mẫu | Vừa, 1 lần |
| 1. Ý tưởng | Anh ghi ý thô, Claude Code chuẩn hóa 10–20 ý một lượt | Ý tưởng của anh và mô-típ đã kiểm chứng | `y_tuong/kho_y_tuong.csv` | Có người bị thiệt, có con số tiền, có bí mật | Ít |
| 2. Kịch bản | Claude Code | Ý tưởng đã duyệt | `kich_ban/series_XX/tap_XX.csv` | Anh duyệt trước khi tạo ảnh | Chính |
| 3. Mô tả ảnh | Code tự ghép | Kịch bản và hồ sơ kênh | Mô tả từng slide | Máy tự soát | 0 |
| 4. Tạo ảnh | Gemini API (Claude Code điều khiển) | Mô tả và ảnh mẫu nhân vật | `slide_01.png`… (chỉ slide có `anh = moi`), trang xem nhanh | Anh xem trang tổng, báo slide cần vẽ lại | Rất ít |
| 5. Ghép video | Công cụ Claude Code viết | Ảnh, kịch bản, khuôn video | `tap_XX.mp4`, ảnh bìa, lưu lên Drive | Anh xem bản nháp trên điện thoại | Rất ít |
| 6. Đăng và đo | Anh (chọn nhạc trong TikTok) | Video | `so_lieu/so_lieu.csv`, số sau 48 giờ | "Phần 1" gấp 3 lần trung vị thì làm tiếp; tập sau ≥ 40% tập 1 là đạt | Rất ít |

**Dự phòng bước 4:** anh tự dán mô tả vào ChatGPT, tải ảnh lên Drive theo đúng tên file.

## Định dạng file kịch bản `tap_XX.csv`
Mỗi dòng một slide, các cột:
`slide, loai, chu_man_hinh, tu_khoa_do, mo_ta_canh, nhan_vat, tong_mau, do_vat_nhan, may_quay, anh, hoi_tuong`
- `loai`: `canh` (slide có tranh) | `canh_trong` (tranh bối cảnh không người: phòng khách, ngõ, cổng bệnh viện, bầu trời chiều; kèm chữ tiếng động nếu cần; lưu vào kho bối cảnh, dùng lại nhiều tập) | `the_ten` (tên truyện + số tập, không cần tranh) | `the_chu` (một câu to trên nền tối, không cần tranh).
- `the_chu` có 3 vai, mỗi tập 2–3 thẻ:
  - Nhảy thời gian: "8 năm trước…", "Ba tháng sau."
  - Mỉa mai báo trước, đặt ngay sau cảnh yên ấm: "Tôi đã nghĩ vậy."
  - Câu treo cuối tập.
- Một slide chỉ một ô tranh. Không ghép nhiều ô nhỏ vào một slide.
- `chu_man_hinh`: ngôi "tôi", **dưới 15 từ**. Câu dài thì tách thành 2 slide dùng chung một ảnh.
- `tong_mau`: `binh_thuong` (kem, vàng ấm) | `xung_dot` (giảm màu, xám xanh) | `cao_trao`.
- `do_vat_nhan`: đồ vật then chốt duy nhất được tô màu nổi (ví dụ cuốn sổ bìa đỏ). Mỗi tập một đồ vật hoặc con số giữ cảm xúc.
- `may_quay` (để trống = đứng yên):

  | Giá trị | Chuyển động | Mặc định cho |
  |---|---|---|
  | `dung` | Đứng yên | mọi slide (mặc định) |
  | `troi` | Trôi chậm 2–3% suốt slide | chỉ khi ghi rõ |
  | `zoom_vao` | 100% → 113% trong 1,7 giây, gia tốc mềm | chỉ khi ghi rõ |
  | `zoom_nhanh` | Phóng vào mặt trong 0,3 giây rồi dừng, rung nhẹ | 1–2 cận cảnh cao trào mỗi tập |
  | `zoom_ra` | 115% → 100% trong 2,4 giây | chỉ khi ghi rõ |
  | `lia_xuong` | Trượt từ trên xuống qua tranh cao | tranh dọc dài |

  Khoảng 90% slide đứng yên. Mỗi tập chỉ 1–2 lần zoom, đặt ở cao trào. (Sửa 18/12: con số 60% cũ lấy từ trailer quảng cáo; 6 kênh slide truyện có 88–100% slide đứng yên.)
- `anh`: `moi` = tạo ảnh mới | `=05` = dùng lại nguyên ảnh slide 05 (cùng khung, đổi chữ) | `=05@x,y,r` = cắt phóng từ ảnh slide 05 thành cận cảnh (x, y là góc trên trái, r là bề rộng, đều theo tỉ lệ 0–1). Em điền tọa độ cắt sau khi xem ảnh đã tạo. Mục tiêu: số ảnh cần tạo ít hơn số slide 30–40%.
- `hoi_tuong`: `co` = slide thuộc đoạn hồi tưởng. Công cụ ghép phủ xám/tối lên tranh, không cần tạo ảnh riêng. Slide đầu đoạn có chữ "Nhớ lại…", slide sau đoạn có "Hết hồi tưởng." hoặc thẻ nhảy thời gian.

### Khung một tập
1. Slide 1: câu thoại gắt MỚI của tập (mở lạnh, không chào hỏi). Không tóm tắt tập trước. Tập 1 được phép hé lộ cái kết (kẻ xấu hoặc "tôi" kể lại kết cục), người xem ở lại để biết "bằng cách nào".
2. Slide 2: thẻ tên truyện + "Phần X".
3. Thân: xen toàn cảnh và cận cảnh (2–3 toàn cảnh lại một cận mặt). 2–3 điểm "sướng" (lật mặt, bí mật lộ, câu đáp trả), mỗi điểm là một cận cảnh; chỉ 1–2 điểm mạnh nhất dùng `zoom_nhanh`.
4. 2–3 thẻ chữ mỗi tập theo 3 vai ở trên.
5. Cảnh chửi bằng lý lẽ: mỗi câu một slide, xen kẽ mặt người nói với tranh minh họa đúng điều câu đó nói (ví dụ đứa trẻ ngồi một mình). Câu chốt tô đỏ, đứng riêng một slide.
6. Slide cuối: câu hỏi bỏ ngỏ hoặc tiếng động + một chữ, rồi "Phần 2: …". Không giải đáp trong tập.

### Kiểm tra cốt truyện (5 điểm bắt buộc)
1. Đúng–sai rõ: người xem biết ngay phải đứng về ai. Kẻ xấu không được nói có lý.
2. Nạn nhân yếu thế: trẻ con, người già, người đang ốm, mẹ bỉm.
3. Mỗi tập một đồ vật hoặc con số giữ cảm xúc.
4. Có người thứ ba phán xử: hàng xóm, bác sĩ, họ hàng, sếp.
5. Kẻ xấu có biệt danh dễ nhớ.

### Chú thích khi đăng (`tap_XX_chu_thich.txt`)
- Một câu chung cho cả series, lặp lại mỗi tập.
- Một dòng riêng của tập: Kẻ xấu: "…" → Tôi: "…" → kết lửng ("…và kết cục là", "Không ai ngờ…").
- Ghi "Phần 2/5". Che một chữ bằng ■■ khi cần gây tò mò.

## Khuôn video (bước 5)
- 1080×1920, nền giấy kem. Chữ ở nửa trên, tranh ở nửa dưới. Từ khóa tô đỏ. Chuyển động máy quay chỉ áp lên khung tranh, chữ đứng yên.
- Thẻ chữ và thẻ tên: chữ to giữa màn hình, nền kem hoặc nền tối, từ khóa đỏ.
- Thời gian mỗi slide: mặc định 3 giây; 2,5 giây cho câu cảm thán một chữ; 4–5 giây cho slide nhiều chữ hoặc cảnh lắng.
- Chuyển cảnh: cắt thẳng là mặc định; chèn nền tối 0,3 giây ngay trước slide cao trào; mờ dần chỉ ở slide kết.
- Không chèn nhạc (anh chọn trong TikTok). Video phải hiểu được khi tắt tiếng.

## Google Drive
```
Kenh-truyen/
├── 00_ho_so_kenh/          ← ảnh mẫu nhân vật
└── series_01/
    └── tap_01/
        ├── anh/            ← slide_01.png ... (hai chữ số)
        └── video/          ← tap_01.mp4
```

## Lịch 30 ngày đầu
| Ngày | Việc | Mục tiêu |
|---|---|---|
| 1–10 | Mỗi ngày 1 "Phần 1" của một ý tưởng khác nhau, cùng dàn nhân vật, cùng giờ (18–21h) | Tìm 2–3 ý tưởng có view 48 giờ gấp 3 lần trung vị |
| 11–20 | Ý tưởng mạnh nhất làm thành series 5 tập; xen 1 "Phần 1" mới mỗi 2–3 ngày | Tập 2–5 giữ ≥ 40% view tập 1 |
| 21–30 | Series thứ hai; tiếp tục xen "Phần 1" mới | Có bình luận hỏi tập mới |

**Đổi hướng khi:** sau 30 bài không bài nào vượt 5 lần trung vị → đổi hình ảnh hoặc kiểu nhân vật, giữ tài khoản.

## Thứ tự triển khai
1. Tạo kho `kenh-truyen`, chuyển các file này sang.
2. Bước 0: hồ sơ kênh và ảnh mẫu nhân vật.
3. Viết công cụ bước 3–5, chạy thử 5 slide.
4. Series 1 (5 tập), sản xuất thật.
