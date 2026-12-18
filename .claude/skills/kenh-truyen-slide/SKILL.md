---
name: kenh-truyen-slide
description: Chạy flow sản xuất bài truyện TikTok dạng ảnh lướt (25–35 ảnh, nét bút chì tô màu nhẹ, mỗi bài một truyện trọn) cho kênh truyện mới của anh: ý tưởng → dàn ý → kịch bản ảnh → mô tả ảnh → tạo ảnh Gemini → xuất bộ ảnh → đo số liệu. Dùng khi anh nhắc tới kênh truyện, dàn ý, kịch bản, truyện mới, tạo ảnh nhân vật, xuất ảnh/slide hoặc số liệu đăng TikTok. Không dùng cho việc FMCG hay trading.
---

# Kênh truyện ảnh lướt: cách chạy flow

Đọc `CLAUDE.md` ở gốc kho trước. Flow chi tiết: `kenh-truyen/docs/flow.md`. Nguyên tắc: `kenh-truyen/docs/nguyen-tac.md`. Chỉ mở thêm file khi bước đang làm cần.

## Xác định bước đang làm
Hỏi hoặc suy ra anh đang ở bước nào, rồi chỉ làm đúng bước đó:

| Anh nói | Bước |
|---|---|
| "chốt nhân vật", "hồ sơ kênh" | 0 |
| "ý tưởng mới", gửi vài dòng ý thô | 1 |
| "làm truyện X", "dàn ý" | 2a |
| "dàn ý ok", "viết kịch bản" | 2b |
| "tạo ảnh truyện X" | 3 + 4 |
| "xuất ảnh truyện X", "tranh đã lên Drive" | 5 |
| "số liệu", "truyện nào nên viết tiếp" | 6 |

## Bước 0: Hồ sơ kênh (1 lần)
Cần 4 điểm anh chốt: bối cảnh, người kể "tôi", giọng đọc (mặc định không), tên kênh. Viết `kenh-truyen/ho_so_kenh/ho_so_kenh.md` gồm:
- Định vị một đoạn.
- 5 nhân vật: vai trò (người bị oan / người gây chuyện / người đứng giữa né tránh / người có quyền / người phán xử), động cơ, tính cách, cách xưng hô, và **đoạn mô tả ngoại hình cố định bằng tiếng Anh** (tuổi, tóc, trang phục, màu chủ đạo) để dùng nguyên văn mỗi lần tạo ảnh.
- Đoạn mô tả nét vẽ cố định (STYLE), ví dụ:
  `Hand-drawn colored pencil illustration, soft graphite outlines, light watercolor wash, cream paper texture, muted warm palette, Vietnamese everyday setting, storybook style. No text, no letters, no captions, no speech bubbles in the image. Square 1:1 composition (cropped later to the 1080x950 picture area).`
- 3 tông màu: `binh_thuong`, `xung_dot`, `cao_trao`, và quy tắc một đồ vật then chốt tô màu nổi.
Tạo ảnh mẫu mỗi nhân vật (mặt trước, toàn thân) bằng `tools/gemimg.py`, gửi anh duyệt. Lưu ảnh đã duyệt vào Drive `Kenh-truyen/00_ho_so_kenh/`.

## Bước 1: Ý tưởng
Chuẩn hóa 10–20 ý một lượt vào `kenh-truyen/y_tuong/kho_y_tuong.csv`, cột: `id, ten_truyen, ai_bi_thiet, con_so_tien, bi_mat, cau_mo, ket, trang_thai`. Loại ý nào không đạt 5 điểm cốt truyện trong `flow.md` hoặc chưa có câu mở đủ sốc.

## Bước 2a: Dàn ý
Viết `kenh-truyen/kich_ban/truyen_XX/dan_y.md` theo 7 mục trong `flow.md`. Soát:
- [ ] Mỗi nhân vật có động cơ rõ, kẻ xấu xấu có lý do
- [ ] Dòng thời gian và mọi con số khớp nhau
- [ ] Chuỗi nhân quả liền mạch, không có trùng hợp cứu nguy
- [ ] Mọi chi tiết gài đều được gặt
- [ ] Đạt 5 điểm cốt truyện
Gửi anh duyệt. Chỉ sang 2b khi anh đồng ý.

## Bước 2b: Kịch bản ảnh
Viết `kenh-truyen/kich_ban/truyen_XX/kich_ban.csv` và `chu_thich.txt` theo định dạng trong `flow.md`. Soát checklist trước khi gửi anh:
- [ ] Ảnh 1: câu kể khoảng 28 chữ, có tuổi/con số + biến cố sốc hoặc so sánh bất công
- [ ] Đúng khung 4 hồi, 25–35 ảnh, đổi chiều mỗi 3–5 ảnh
- [ ] `loi_ke` 20–35 chữ mỗi ảnh; `thoai` dưới 20 chữ, có cột `bong`
- [ ] 2–3 thẻ chữ đúng 3 vai; hồi tưởng đánh dấu `hoi_tuong = co`; cảnh chuyển dùng `canh_trong`
- [ ] Cảnh chửi lý lẽ (nếu có): mỗi câu một ảnh, xen tranh minh họa, câu chốt đỏ
- [ ] Mỗi truyện một đồ vật hoặc con số giữ cảm xúc (`do_vat_nhan`)
- [ ] Kết khép lại, có dư âm, không "Phần 2"
- [ ] Bám đúng dàn ý đã duyệt; con số khớp dàn ý
- [ ] Cột `anh`: dùng lại và cắt phóng để số tranh mới ít hơn số ảnh 30–40%
- [ ] Đúng chính tả, xưng hô đúng vai, không tên hoặc logo nhãn hàng thật
Gửi anh duyệt. Chỉ sang bước 3 khi anh đồng ý.

## Bước 3 + 4: Mô tả ảnh và tạo tranh
- Chỉ tạo tranh cho ảnh có `anh = moi` và `loai` là `canh` hoặc `canh_trong`. Tranh `canh_trong` lưu vào kho `00_ho_so_kenh/boi_canh/` để dùng lại.
- Khung toàn cảnh chừa khoảng trống cho bong bóng thoại; mặt nhân vật đủ rõ để cắt phóng làm cận cảnh.
- Mô tả mỗi tranh = STYLE + mô tả ngoại hình cố định của các nhân vật có mặt + `mo_ta_canh` + tông màu + đồ vật nhấn. Đưa kèm ảnh mẫu nhân vật làm tham chiếu.
- Chạy: `python3 kenh-truyen/tools/gemimg.py gemini-3.1-flash-image t01.png "<mô tả>" ref1.png ref2.png`
- Key Gemini do proxy gắn (Network secrets). Không bao giờ ghi key vào file. Lỗi 429 "free_tier ... limit: 0" là chưa bật thanh toán; lỗi 402 là hết tiền trả trước. Báo anh.
- Soát tranh lỗi: sai mặt nhân vật, thừa ngón tay, có chữ trong tranh, sai bối cảnh Việt. Làm trang xem nhanh, gửi anh. Chỉ vẽ lại tranh anh chỉ ra.
- Tạo xong, xem tranh rồi điền tọa độ cắt `=NN@x,y,r`.
- Dự phòng: xuất file mô tả để anh dán vào ChatGPT.

## Bước 5: Xuất bộ ảnh
- Lấy tranh từ Drive `Kenh-truyen/truyen_XX/tranh/`.
- Chạy công cụ xuất trong `kenh-truyen/tools/` theo "Khuôn ảnh" trong `flow.md`: 1080×1440, vùng chữ trên, tranh dưới, bong bóng thoại, từ khóa đỏ, chân trang tên truyện + số trang, thẻ chữ, phủ xám hồi tưởng.
- Kiểm tra: số ảnh ≤ 35, dấu tiếng Việt, chữ không tràn, bong bóng không che mặt. Trả `01.jpg`… về `xuat/` trên Drive hoặc gửi trực tiếp.

## Bước 6: Đăng và đo
Anh đăng ảnh lướt, chọn nhạc không lời nhẹ trong TikTok (danh sách trong `flow.md`). Anh ghi `so_lieu/so_lieu.csv`: `ngay, truyen, view_48h, thich, binh_luan, chia_se, luu, theo_doi_moi`. Tính:
- Trung vị kênh; truyện nào ≥ 3 lần trung vị → đề xuất ngoại truyện hoặc truyện cùng mô-típ.
- Tỉ lệ lưu và chia sẻ trên view: so giữa các truyện để biết kiểu truyện nào được giữ lại.
- Sau 30 bài không bài nào vượt 5 lần trung vị → đề xuất đổi hình ảnh hoặc kiểu nhân vật.

## Kết thúc mỗi phiên
Cập nhật mục "Trạng thái" trong `CLAUDE.md`, commit và push.
