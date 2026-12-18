---
name: kenh-truyen-slide
description: Chạy flow sản xuất bài truyện TikTok dạng ảnh lướt (kênh Nhật nét anime ấm, kênh Việt nét bút chì tô màu nhẹ, mỗi bài một truyện trọn) cho 2 kênh truyện mới của anh: kênh Nhật (ra trước, 14–22 ảnh, bong bóng chữ dọc) và kênh Việt (25–35 ảnh). Các bước: ý tưởng → dàn ý chung → kịch bản Nhật/Việt → mô tả ảnh → tạo ảnh Gemini → xuất bộ ảnh → đo số liệu. Dùng khi anh nhắc tới kênh truyện, dàn ý, kịch bản, truyện mới, bản tiếng Nhật, tạo ảnh nhân vật, xuất ảnh/slide hoặc số liệu đăng TikTok. Không dùng cho việc FMCG hay trading.
---

# Kênh truyện ảnh lướt: cách chạy flow

Đọc `CLAUDE.md` ở gốc kho trước. Flow chi tiết: `kenh-truyen/docs/flow.md`. Nguyên tắc: `kenh-truyen/docs/nguyen-tac.md`. Chỉ mở thêm file khi bước đang làm cần.

## Chế độ phòng ban (anh chốt 18/12)
- **Phiên chính "học Tiktok" là trưởng phòng:** anh chỉ thảo luận ở phiên chính. Phiên chính không tự làm các khâu; nó giao việc cho phiên phụ.
- **Mỗi truyện, mỗi khâu một phiên phụ mới, tên `KT · T01 · <Phòng>`, nhãn `kt` + `truyen_01`; xong khâu và anh duyệt thì lưu trữ phiên ngay.** Quy chế ở `kenh-truyen/phong_ban/quy_che.md`. Thẻ từng phòng nằm ở `kenh-truyen/phong_ban/<phong>.md`.
- **Giao việc:**
  - Ghi phần giao vào `phieu.md`, commit và push.
  - Nếu phòng chưa có phiên thì mở phiên mới bằng `create_session` với các tham số:
    - `source_url` `https://github.com/khachieu90/hieu`
    - `source_revision` và `outcome_branch`: nhánh làm việc
    - `title` `KT · T01 · <Phòng>`
    - `model` và `effort` theo bảng trong quy chế; rồi `set_session_tags`
  - Góp ý sửa trong cùng truyện thì gửi vào phiên đó bằng `send_message`.
  - Lời giao: "Em là phòng <X>. Đọc CLAUDE.md, kenh-truyen/phong_ban/quy_che.md, kenh-truyen/phong_ban/<x>.md, rồi làm phiếu <đường dẫn>."
- **Nhận báo cáo:**
  - Đọc file đầu ra.
  - Với Dàn ý, Kịch bản và Dàn trang: gửi phòng Kiểm duyệt trước, rồi mới đưa anh duyệt.
  - Anh duyệt xong thì ghi dòng duyệt vào phiếu và giao phòng sau.
- **Phiên phụ khi nhận việc:** làm đúng 5 bước trong quy chế: nhận, xét đầu vào, làm, tự soát, giao. Không hỏi anh trực tiếp.

## Xác định bước đang làm
Hỏi hoặc suy ra anh đang ở bước nào, rồi chỉ làm đúng bước đó:

| Anh nói | Bước |
|---|---|
| "chốt nhân vật", "hồ sơ kênh" | 0 |
| "ý tưởng mới", gửi vài dòng ý thô | 1 |
| "làm truyện X", "dàn ý" | 2a |
| "dàn ý ok", "viết kịch bản", "bản Nhật", "bản Việt" | 2b-ja / 2b-vi (mặc định làm bản Nhật trước) |
| "tạo ảnh truyện X" | 3 + 4 |
| "xuất ảnh truyện X", "tranh đã lên Drive" | 5 |
| "số liệu", "truyện nào nên viết tiếp" | 6 |

## Bước 0: Hồ sơ kênh (1 lần)
Cần 4 điểm anh chốt: bối cảnh, người kể "tôi", giọng đọc (mặc định không), tên kênh. Viết `kenh-truyen/ho_so_kenh/ho_so_kenh.md` gồm:
- Định vị một đoạn.
- 5 vai: người bị oan / người gây chuyện / người đứng giữa né tránh / người có quyền / người phán xử. Mỗi vai có **bản Nhật** (tên Nhật, cách nói, kính ngữ) và **bản Việt** (tên Việt, xưng hô), cùng động cơ và tính cách. Mỗi bản có **đoạn mô tả ngoại hình cố định bằng tiếng Anh** (tuổi, tóc, trang phục, màu chủ đạo, bối cảnh Nhật hoặc Việt) để dùng nguyên văn mỗi lần tạo ảnh.
- Đoạn mô tả nét vẽ cố định (STYLE), mỗi kênh một đoạn:
  - Kênh Nhật (anh chốt 18/12, theo video mẫu anh tạo): `Warm Japanese anime illustration, clean thin lineart, soft cel shading, painterly detailed background, golden-hour sunlight through windows, warm amber, beige and wood-brown palette with soft green plants, cozy Japanese home interior, expressive faces, same character design in every image. No text, no letters, no captions, no speech bubbles in the image.`
  - Kênh Việt: `Hand-drawn colored pencil illustration, soft graphite outlines, light watercolor wash, cream paper texture, muted warm palette, storybook style. No text, no letters, no captions, no speech bubbles in the image.`
  - Nếu anh gửi prompt gốc đã dùng cho video mẫu, thay đoạn kênh Nhật bằng prompt đó.
  - Khung tranh: kênh Nhật `4:5 vertical composition` (tràn khung 1080×1350), bối cảnh Nhật; kênh Việt `5:4 composition` (vùng tranh 1080×950), bối cảnh Việt. Chừa khoảng trống phía trên cho bong bóng.
- 3 tông màu: `binh_thuong`, `xung_dot`, `cao_trao`, và quy tắc một đồ vật then chốt tô màu nổi.
Tạo ảnh mẫu mỗi nhân vật của cả 2 bản (mặt trước, toàn thân) bằng `tools/gemimg.py`, làm bản Nhật trước, gửi anh duyệt. Lưu ảnh đã duyệt vào Drive `Kenh-truyen/00_ho_so_kenh/`.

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

## Bước 2b-ja: Kịch bản Nhật (làm trước)
Viết `kenh-truyen/kich_ban/truyen_XX/kich_ban_ja.csv` và `chu_thich_ja.txt` theo mục "Bước 2b-ja" trong `flow.md`. Soát:
- [ ] 14–22 ảnh, đúng khung 4 hồi Nhật; bám dàn ý đã duyệt
- [ ] Mỗi đoạn giữa hai dấu `/` ≤ 7 ký tự (gai ≤ 6); ảnh có hành động có `am_thanh`; từ then chốt vào `tu_khoa_do`; câu ác ý dùng `:den`
- [ ] Ảnh 1: câu gắt nhất của kẻ xấu (`chu_do = 1`) hoặc kẻ xấu tự kể cái kết
- [ ] Bản địa hóa: tên, xưng hô, phong tục, tiền theo ý nghĩa xã hội, nhà cửa Nhật
- [ ] Mỗi bong bóng dưới 25 ký tự; `bong` đủ vị trí cho từng bong bóng; `loi_ke` dưới 25 ký tự
- [ ] Kính ngữ đúng vai; có câu cảm thán một chữ; tiếng động bằng chữ
- [ ] Cột `vi` dịch đủ và khớp mọi chữ trên ảnh
- [ ] Ảnh cuối có "※この物語はフィクションです"; không ghi "dựa trên chuyện có thật"
- [ ] Soát tiếng Nhật 2 lượt (ngữ pháp; tự nhiên và kính ngữ)
Gửi anh duyệt qua cột `vi`. Chỉ sang bước 3 khi anh đồng ý.

## Bước 2b-vi: Kịch bản Việt
Viết `kenh-truyen/kich_ban/truyen_XX/kich_ban_vi.csv` và `chu_thich_vi.txt` theo định dạng trong `flow.md`. Soát checklist trước khi gửi anh:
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
- Tranh Nhật và tranh Việt tạo riêng (nhân vật, nhà cửa, trang phục theo từng nước). Tranh Nhật tràn khung 4:5, chừa chỗ cho bong bóng ở góc trên.
- Chỉ tạo tranh cho ảnh có `anh = moi` và `loai` là `canh` hoặc `canh_trong`. Tranh `canh_trong` lưu vào kho `00_ho_so_kenh/boi_canh/` để dùng lại.
- Khung toàn cảnh chừa khoảng trống cho bong bóng thoại; mặt nhân vật đủ rõ để cắt phóng làm cận cảnh.
- Mô tả mỗi tranh = STYLE + mô tả ngoại hình cố định của các nhân vật có mặt + `mo_ta_canh` + tông màu + đồ vật nhấn. Đưa kèm ảnh mẫu nhân vật làm tham chiếu.
- Chạy: `python3 kenh-truyen/tools/gemimg.py gemini-3.1-flash-image t01.png "<mô tả>" ref1.png ref2.png`
- Key Gemini do proxy gắn (Network secrets). Không bao giờ ghi key vào file. Lỗi 429 "free_tier ... limit: 0" là chưa bật thanh toán; lỗi 402 là hết tiền trả trước. Báo anh.
- Soát tranh lỗi: sai mặt nhân vật, thừa ngón tay, có chữ trong tranh, sai bối cảnh Việt. Làm trang xem nhanh, gửi anh. Chỉ vẽ lại tranh anh chỉ ra.
- Tạo xong, xem tranh rồi điền tọa độ cắt `=NN@x,y,r`.
- Dự phòng: xuất file mô tả để anh dán vào ChatGPT.

## Bước 5: Xuất bộ ảnh
- Lấy tranh từ Drive `Kenh-truyen/truyen_XX/ja/tranh/` hoặc `vi/tranh/`.
- Chạy `python3 kenh-truyen/tools/xuat_anh.py --thi-truong ja|vi --kich-ban <csv> --tranh <thư mục> --ra <thư mục> --ten-truyen "<tên>" --kenh "@tên_tài_khoản"`. Khuôn Nhật: 1080×1350, bong bóng chữ dọc, ảnh 1 viền màu kênh, tự thêm thẻ cuối. Khuôn Việt: 1080×1440, chữ trên, tranh dưới. Chi tiết ở "Khuôn ảnh Nhật" và "Khuôn ảnh Việt" trong `flow.md`.
- Khuôn Nhật tự xuất thêm `duyet/` (ảnh kèm dải dịch tiếng Việt). Gửi anh `duyet/xem_nhanh.jpg` để duyệt, đăng bản trong thư mục chính.
- Không làm video, không giọng đọc. Phép thử video chỉ làm sau 5 bài kênh Nhật, theo mục "Phép thử video" trong `flow.md`.
- Kiểm tra: số ảnh (Nhật ≤ 20, Việt ≤ 35), dấu tiếng Việt và chữ Nhật hiển thị đúng, chữ không tràn, bong bóng không che mặt. Trả ảnh về `xuat/` trên Drive hoặc gửi trực tiếp.

## Bước 6: Đăng và đo
Anh đăng ảnh lướt lên đúng tài khoản (Nhật hoặc Việt), chọn nhạc theo `flow.md`. Anh ghi `so_lieu/so_lieu.csv`: `ngay, thi_truong, truyen, view_48h, thich, binh_luan, chia_se, luu, theo_doi_moi`. Tính riêng từng kênh:
- Kênh Nhật sau 5 bài: xem quốc gia người xem trong phân tích TikTok. Nếu chủ yếu là Việt Nam, báo anh xem lại cài đặt tài khoản trước khi làm tiếp.
- Trung vị kênh; truyện nào ≥ 3 lần trung vị → đề xuất ngoại truyện hoặc truyện cùng mô-típ.
- Tỉ lệ lưu và chia sẻ trên view: so giữa các truyện để biết kiểu truyện nào được giữ lại.
- Sau 30 bài không bài nào vượt 5 lần trung vị → đề xuất đổi hình ảnh hoặc kiểu nhân vật.

## Kết thúc mỗi phiên
Cập nhật mục "Trạng thái" trong `CLAUDE.md`, commit và push.
