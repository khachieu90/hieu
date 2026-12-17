# Flow chốt: từ nguyên liệu đến video (14/12/2026, cập nhật 17/12/2026 theo bài học manga Nhật)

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
`slide, loai, chu_man_hinh, tu_khoa_do, mo_ta_canh, nhan_vat, tong_mau, do_vat_nhan, may_quay, anh`
- `loai`: `canh` (slide có tranh) | `the_ten` (tên truyện + số tập, không cần tranh) | `the_chu` (một câu to trên nền kem hoặc nền tối, không cần tranh).
- `chu_man_hinh`: ngôi "tôi", **dưới 15 từ**. Câu dài thì tách thành 2 slide dùng chung một ảnh.
- `tong_mau`: `binh_thuong` (kem, vàng ấm) | `xung_dot` (giảm màu, xám xanh) | `cao_trao`.
- `do_vat_nhan`: đồ vật then chốt duy nhất được tô màu nổi (ví dụ cuốn sổ bìa đỏ).
- `may_quay` (để trống = theo tông màu):

  | Giá trị | Chuyển động | Mặc định cho |
  |---|---|---|
  | `dung` | Đứng yên | thẻ chữ, thẻ tên |
  | `troi` | Trôi chậm 2–3% suốt slide | `binh_thuong` |
  | `zoom_vao` | 100% → 113% trong 1,7 giây, gia tốc mềm | `xung_dot` |
  | `zoom_nhanh` | Phóng vào mặt trong 0,3 giây rồi dừng, rung nhẹ | `cao_trao` |
  | `zoom_ra` | 115% → 100% trong 2,4 giây | slide mở một hồi mới |
  | `lia_xuong` | Trượt từ trên xuống qua tranh cao | tranh dọc dài |

  Mỗi slide chỉ một chuyển động. Chiếm khoảng 60% slide đứng yên hoặc trôi.
- `anh`: `moi` = tạo ảnh mới | `=05` = dùng lại nguyên ảnh slide 05 (cùng khung, đổi chữ) | `=05@x,y,r` = cắt phóng từ ảnh slide 05 thành cận cảnh (x, y là góc trên trái, r là bề rộng, đều theo tỉ lệ 0–1). Em điền tọa độ cắt sau khi xem ảnh đã tạo. Mục tiêu: số ảnh cần tạo ít hơn số slide 30–40%.

### Khung một tập
1. Slide 1: câu thoại gắt nhất của tập (mở lạnh, không chào hỏi).
2. Slide 2: thẻ tên truyện + "Phần X".
3. Thân: xen toàn cảnh và cận cảnh (2–3 toàn cảnh lại một cận mặt). 2–3 điểm "sướng" (lật mặt, bí mật lộ, câu đáp trả), mỗi điểm là một cận cảnh `zoom_nhanh`.
4. 2–3 thẻ chữ mỗi tập cho câu treo và câu chốt.
5. Slide cuối: câu hỏi bỏ ngỏ + "Phần 2: …". Không giải đáp trong tập.

## Khuôn video (bước 5)
- 1080×1920, nền giấy kem. Chữ ở nửa trên, tranh ở nửa dưới. Từ khóa tô đỏ. Chuyển động máy quay chỉ áp lên khung tranh, chữ đứng yên.
- Thẻ chữ và thẻ tên: chữ to giữa màn hình, nền kem hoặc nền tối, từ khóa đỏ.
- Thời gian mỗi slide theo độ dài chữ: tối thiểu 2 giây cho slide xung đột, 3–5 giây cho slide tình cảm hoặc lắng.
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
