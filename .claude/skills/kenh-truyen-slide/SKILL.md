---
name: kenh-truyen-slide
description: Chạy flow sản xuất video truyện TikTok dạng slide ảnh tĩnh nét bút chì cho kênh truyện mới của anh (ý tưởng → kịch bản → mô tả ảnh → tạo ảnh Gemini → ghép video → đo số liệu). Dùng khi anh nhắc tới kênh truyện, kịch bản slide, tập/series mới, tạo ảnh nhân vật, ghép video slide hoặc số liệu đăng TikTok. Không dùng cho việc FMCG hay trading.
---

# Kênh truyện slide: cách chạy flow

Đọc `CLAUDE.md` ở gốc kho trước. Flow chi tiết: `kenh-truyen/docs/flow.md`. Nguyên tắc: `kenh-truyen/docs/nguyen-tac.md`. Chỉ mở thêm file khi bước đang làm cần.

## Xác định bước đang làm
Hỏi hoặc suy ra anh đang ở bước nào, rồi chỉ làm đúng bước đó:

| Anh nói | Bước |
|---|---|
| "chốt nhân vật", "hồ sơ kênh" | 0 |
| "ý tưởng mới", gửi vài dòng ý thô | 1 |
| "viết tập / series" | 2 |
| "tạo ảnh tập X" | 3 + 4 |
| "ghép tập X", "ảnh đã lên Drive" | 5 |
| "số liệu", "tập nào nên làm tiếp" | 6 |

## Bước 0: Hồ sơ kênh (1 lần)
Cần 4 điểm anh chốt: bối cảnh, người kể "tôi", giọng đọc (mặc định không), tên kênh. Viết `kenh-truyen/ho_so_kenh/ho_so_kenh.md` gồm:
- Định vị một đoạn.
- 5 nhân vật: vai trò (người bị oan / người gây chuyện / người đứng giữa né tránh / người có quyền / người phán xử), tính cách, cách nói, và **đoạn mô tả ngoại hình cố định bằng tiếng Anh** (tuổi, tóc, trang phục, màu chủ đạo) để dùng nguyên văn mỗi lần tạo ảnh.
- Đoạn mô tả nét vẽ cố định (STYLE), ví dụ:
  `Hand-drawn colored pencil illustration, soft graphite outlines, light watercolor wash, cream paper texture, muted warm palette, Vietnamese everyday setting, storybook style. No text, no letters, no captions in the image. Vertical 9:16.`
- 3 tông màu: `binh_thuong`, `xung_dot`, `cao_trao`, và quy tắc một đồ vật then chốt tô màu nổi.
Tạo ảnh mẫu mỗi nhân vật (mặt trước, toàn thân) bằng `tools/gemimg.py`, gửi anh duyệt. Lưu ảnh đã duyệt vào Drive `Kenh-truyen/00_ho_so_kenh/`.

## Bước 1: Ý tưởng
Chuẩn hóa 10–20 ý một lượt vào `kenh-truyen/y_tuong/kho_y_tuong.csv`, cột: `id, ten_series, ai_bi_thiet, con_so_tien, bi_mat, moc_mo_dau, trang_thai`. Loại ý nào thiếu người bị thiệt, con số tiền hoặc bí mật. Soát thêm 5 điểm cốt truyện trong `flow.md` (đúng–sai rõ, nạn nhân yếu thế, đồ vật/con số giữ cảm xúc, người thứ ba phán xử, biệt danh kẻ xấu).

## Bước 2: Kịch bản
Viết `kenh-truyen/kich_ban/series_XX/tap_XX.csv` theo định dạng trong `flow.md`. Soát checklist trước khi gửi anh:
- [ ] Slide 1 là câu thoại gắt MỚI của tập (không tóm tắt tập trước), slide 2 là thẻ tên + "Phần X"
- [ ] Con số tiền trong 5 slide đầu
- [ ] Có câu né tránh của người đứng giữa
- [ ] Có phản bác bằng sự thật
- [ ] Có câu chốt dễ nhớ
- [ ] 2–3 điểm "sướng", mỗi điểm một cận cảnh; chỉ 1–2 điểm mạnh nhất dùng `zoom_nhanh`
- [ ] 2–3 thẻ chữ (`loai = the_chu`): nhảy thời gian, mỉa mai báo trước, câu treo cuối
- [ ] Cảnh chửi bằng lý lẽ (nếu có): mỗi câu một slide, xen mặt người nói với tranh minh họa, câu chốt đỏ
- [ ] Hồi tưởng đánh dấu cột `hoi_tuong = co`; chuyển cảnh dùng `canh_trong` lấy từ kho bối cảnh
- [ ] Đạt 5 điểm kiểm tra cốt truyện
- [ ] Cắt trước khi lộ bí mật, slide cuối là câu hỏi bỏ ngỏ + "Phần 2: …"
- [ ] 20–35 slide, mỗi slide dưới 15 từ, đúng chính tả
- [ ] Cột `may_quay`: để trống = đứng yên; khoảng 90% slide đứng yên, chỉ 1–2 `zoom_nhanh` ở cao trào
- [ ] Cột `anh`: thoại liền nhau dùng chung ảnh (`=05`), cận cảnh cắt từ toàn cảnh (`=05@x,y,r`); ảnh mới ít hơn số slide 30–40%
- [ ] Không tên hoặc logo nhãn hàng thật
Viết kèm `tap_XX_chu_thich.txt` theo khuôn chú thích trong `flow.md`. Gửi anh duyệt. Chỉ sang bước 3 khi anh đồng ý.

## Bước 3 + 4: Mô tả ảnh và tạo ảnh
- Chỉ tạo ảnh cho slide có `anh = moi` và `loai` là `canh` hoặc `canh_trong`. Ảnh `canh_trong` lưu vào kho bối cảnh `Kenh-truyen/00_ho_so_kenh/boi_canh/` để dùng lại. Khung toàn cảnh chừa khoảng trống, mặt nhân vật đủ rõ để cắt phóng làm cận cảnh.
- Tạo xong, xem ảnh rồi điền tọa độ cắt `=NN@x,y,r` cho các slide dùng lại.
- Mô tả mỗi slide = STYLE + mô tả ngoại hình cố định của các nhân vật có mặt + `mo_ta_canh` + tông màu + đồ vật nhấn. Đưa kèm ảnh mẫu nhân vật làm tham chiếu.
- Chạy: `python3 kenh-truyen/tools/gemimg.py gemini-3.1-flash-image slide_01.png "<mô tả>" ref1.png ref2.png`
- Key Gemini do proxy gắn (Network secrets). Không bao giờ ghi key vào file. Lỗi 429 "free_tier ... limit: 0" nghĩa là project chưa bật thanh toán, báo anh.
- Làm trang xem nhanh toàn bộ slide, gửi anh. Chỉ vẽ lại các slide anh chỉ ra.
- Dự phòng: xuất file mô tả để anh dán vào ChatGPT.

## Bước 5: Ghép video
- Lấy ảnh từ Drive `Kenh-truyen/series_XX/tap_XX/anh/` (`slide_01.png`…, hai chữ số).
- Công cụ ghép (viết ở đợt 3 nếu chưa có, lưu vào `kenh-truyen/tools/`): 1080×1920, nền kem, chữ nửa trên, tranh nửa dưới, từ khóa đỏ, mặc định 3 giây/slide (2,5 giây cho câu một chữ, 4–5 giây cho slide nhiều chữ hoặc cảnh lắng), không nhạc.
- Đọc cột `loai`, `may_quay`, `anh`, `hoi_tuong` (phủ xám/tối lên tranh): vẽ thẻ chữ/thẻ tên bằng code; dùng lại và cắt phóng ảnh; chuyển động máy quay bằng ffmpeg zoompan có gia tốc mềm, chỉ trên khung tranh.
- Chuyển cảnh: cắt thẳng; nền tối 0,3 giây trước slide `zoom_nhanh`; mờ dần chỉ ở slide kết. Chi tiết số đo: `kenh-truyen/docs/hoc-manga-may-quay.md`.
- Kiểm tra: số ảnh khớp số slide, dấu tiếng Việt hiển thị đúng. Trả MP4 về `video/` trên Drive hoặc gửi trực tiếp.

## Bước 6: Đăng và đo
Anh ghi `so_lieu/so_lieu.csv`: `ngay, tap, series, phan, view_48h, thich, binh_luan, chia_se, theo_doi_moi`. Tính:
- Trung vị kênh; "Phần 1" nào ≥ 3 lần trung vị → đề xuất làm tiếp thành series.
- Tỉ lệ tập sau / tập 1: ≥ 40% đạt, ≥ 60% rất tốt, < 20% → xem lại nhân vật và câu chốt.
- Sau 30 bài không bài nào vượt 5 lần trung vị → đề xuất đổi hình ảnh hoặc kiểu nhân vật.

## Kết thúc mỗi phiên
Cập nhật mục "Trạng thái" trong `CLAUDE.md`, commit và push.
