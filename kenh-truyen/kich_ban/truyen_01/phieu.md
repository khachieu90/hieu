# Phiếu truyện 01 (chạy thử flow hoàn chỉnh, chế độ Muse)

## Giao: Ý tưởng · 18/12
- Việc: đề xuất 10 ý cho truyện đầu tiên kênh お茶の間劇場, xếp hạng 3 ý nên làm trước. Truyện đầu cần: dễ hiểu ngay từ ảnh 1, cảm xúc mạnh (bị coi thường → lật ngược), ít bối cảnh (≤ 4 nơi, để vẽ ít tranh), dàn vai ≤ 4 người.
- Đầu vào: `y_tuong/chu_de.md`, `y_tuong/mo_tip.md`, `y_tuong/chu_de_top.json`, `phong_ban/y_tuong.md`.
- Đầu ra cần có: `y_tuong/kho_y_tuong.csv` (10 dòng), mục "Top 3" ghi vào phiếu này: mỗi ý 3 dòng tiếng Việt + câu mở ảnh 1 bằng tiếng Nhật kèm dịch.
- Lưu ý của anh: chủ đề đa dạng, mỗi chủ đề tách riêng. Có thể xét mô-típ video mẫu (con dâu bị khinh hóa ra là giám đốc) nhưng không bắt buộc.

## Ý tưởng · 18/12 · XONG
- Xét đầu vào: kênh Nhật (お茶の間劇場); kho chưa có file, không trùng. Chỉ số chủ đề lấy từ `chu_de.md`.
- Đã làm: 10 ý, 10 chủ đề khác nhau, đều ≤ 4 vai, ≤ 3 nơi, bị khinh → lật. Có cột `chu_de`, `chi_so_chu_de`, `cau_mo_vi`.
- Đầu ra: `y_tuong/kho_y_tuong.csv`
- Ghi chú cho phòng sau: tên người/số tiền là gợi ý, Dàn ý có thể đổi. Chưa dùng Y05 cho đợt đầu vì ít kịch tính ác.

### Top 3 (xếp hạng cho truyện 01)
**1. Y02 保護者会の裏の顔** (trường học, chỉ số 3,37 cao nhất)
- Mẹ đơn thân bị cô giáo nhà trẻ hai mặt chê con trước phụ huynh; bé Ren ghi âm lại.
- Viện trưởng nghe ghi âm, cô giáo mất việc; nạn nhân là mẹ và trẻ con, đồ vật rõ (máy ghi âm).
- Câu mở ảnh 1: 「お宅の子、うちの園に向いてませんね」 = "Con chị không hợp trường này."

**2. Y01 嫁の登記簿** (mô-típ video mẫu anh đã duyệt; mẹ chồng 1,09)
- Mẹ chồng khinh con dâu "công ty là của con trai tôi"; tờ đăng ký ghi cô là đại diện.
- Lật cực gọn, một đồ vật, 3 nơi; dễ dịch sang kênh Việt.
- Câu mở ảnh 1: 「この会社は息子のものよ。あなたは出ていきなさい」 = "Công ty là của con trai tôi. Cô cút đi."

**3. Y03 ママ友ランチの除け者** (mẹ bỉm, chỉ số 1,94)
- Mẹ Aya bị nhóm mẹ bỉm loại vì ăn mặc; hóa ra cô là chủ trung tâm cả nhóm xin vào.
- Chủ đề khác Y02 nên giữ đa dạng nếu làm 2 truyện đầu.
- Câu mở ảnh 1: 「その服、何年着てるの？」 = "Áo đó mặc mấy năm rồi?"

- Câu hỏi cho anh: truyện đầu chọn Y02 (số liệu cao) hay Y01 (video mẫu anh thích)?

## Anh duyệt · 18/12
- Ý tưởng: **anh chọn Y01 「嫁の登記簿」**. Tông màu: **tông ấm** như video mẫu (đã ghi vào STYLE).
- Anh đã vẽ trên Muse 4 panel của video mẫu ở khung 4:5: `kich_ban/truyen_01/tranh_goc/muse_panel1–4.jpg` (bản trên Drive `truyen_01/ja/nhan_vat/`). Mặt nhân vật giữ tốt, dùng làm **tranh gốc dàn vai** của truyện này. Lưu ý: 4 panel này tông sáng, có mảng trống phía trên; tranh vẽ mới sẽ theo tông ấm, tràn khung.

## Giao: Dàn ý · 18/12
- Việc: viết dàn ý 1 trang và dàn vai cho Y01, bản Nhật 14–22 ảnh, truyện trọn, kết khép (không 「続きは本編で」).
- Đầu vào: dòng Y01 trong `y_tuong/kho_y_tuong.csv`; `ho_so_kenh/ho_so_kenh.md`, `ho_so_kenh/mau_dan_vai.md`; `docs/prompt-demo-muse.md` (kịch bản 7 câu video mẫu); `docs/flow.md` mục Bước 2a và Khung truyện Nhật; xem 4 ảnh trong `kich_ban/truyen_01/tranh_goc/`.
- Đầu ra cần có: `kich_ban/truyen_01/dan_y.md`, `kich_ban/truyen_01/dan_vai.md`.
- Ràng buộc:
  - **Giữ 2 nhân vật đã vẽ**: con dâu (~30, tóc đen dài buộc thấp, kẹp tóc kem, áo len kem, váy dài be) và mẹ chồng (~60, tóc bạc búi cao, kính gọng mảnh, cardigan tím đậm, áo ren kem, trâm cài, đồng hồ). Ngoại hình tiếng Anh trong `dan_vai.md` viết khớp đúng 4 ảnh. Thêm tối đa 2 vai (chồng né tránh; người phán xử nếu cần).
  - ≤ 3 bối cảnh, phòng khách là chính (đã có tranh).
  - Ghi rõ ảnh nào **dùng lại 4 panel đã vẽ** (cắt phóng), ảnh nào cần vẽ mới; mục tiêu ≤ 12 tranh mới.
  - Lý do bí mật phải hợp lý pháp lý Nhật (代表取締役, 登記簿謄本, vì sao mẹ chồng không biết suốt 3 năm). Không trùng hợp cứu nguy.
  - Mọi câu tiếng Nhật kèm dịch Việt.

## Dàn ý · 18/12 · XONG
- Xét đầu vào: đủ (Y01 anh đã chọn; hồ sơ kênh, mẫu dàn vai, prompt video mẫu, 4 tranh gốc).
- Đã làm: dàn ý 7 mục, 22 ảnh + thẻ cuối, kết khép. Bí mật hợp lý pháp lý: Kenji bị cắt giảm 9/2023, Misaki bỏ 500万 tiết kiệm lập 株式会社ちゃのは 12/2023 (代表取締役, 100% cổ phần), Kenji nói dối mẹ là công ty của anh; 登記簿 công khai nhưng người thường không tra, và không ghi cổ đông. Misaki xin giấy (600円) vì được báo trước buổi họp; bố chồng là người Sawako tự mời làm chứng → không trùng hợp cứu nguy. 7 cặp gài–gặt (trà, sổ 500万, lời nói dối, "kế toán", 600円, người làm chứng, đơn ly hôn).
- Đầu ra: `kich_ban/truyen_01/dan_y.md`, `kich_ban/truyen_01/dan_vai.md`
- Ghi chú cho phòng sau: 8 ảnh dùng lại R1–R4 (cắt phóng phần dưới, 40% trên trống), 11 tranh mới N1–N11 (bảng cuối `dan_vai.md`), 3 bối cảnh. Thêm 2 vai: Kenji (`dung_giua`), bố chồng Shigeru (`phan_xu`, cựu nhân viên ngân hàng). Đỏ son chỉ ở con dấu 法務局 (tập hồ sơ giữ màu be như R3). Lời Nhật trong dàn ý là nháp, phòng Kịch bản chỉnh.
- Câu hỏi cho anh: (1) Mẹ chồng khớp khuôn `co_quyen` (cardigan tím) nhưng đóng vai kẻ xấu, truyện không có vai `gay_chuyen` riêng: anh chấp nhận? (2) Nạn nhân là con dâu bị đòi ly hôn, không phải trẻ con/mẹ bỉm/người ốm: đủ "yếu thế" chưa, hay thêm chi tiết Misaki đang mang thai?

## Giao: Kiểm duyệt · 18/12
- Việc: soát dàn ý và dàn vai truyện 01 trước khi đưa anh. Chấm ĐẠT hoặc SỬA kèm danh sách lỗi đánh số.
- Đầu vào: `kich_ban/truyen_01/dan_y.md`, `dan_vai.md`; dòng Y01 trong `y_tuong/kho_y_tuong.csv`; `ho_so_kenh/ho_so_kenh.md`; `docs/flow.md` (Bước 2a, Khung truyện Nhật, 5 điểm cốt truyện); 4 ảnh `kich_ban/truyen_01/tranh_goc/`.
- Soát thêm:
  - Pháp lý Nhật: 株式会社 thành lập, 登記簿謄本 (ai xin được, phí, ghi gì, không ghi cổ đông), 代表取締役; vì sao mẹ chồng không biết 3 năm.
  - Dòng thời gian, số tiền, tuổi khớp nhau.
  - Ảnh "dùng lại R1–R4" có thật khớp nội dung 4 tranh đã vẽ không (xem ảnh).
  - Ý kiến cho 2 câu hỏi của phòng Dàn ý: (1) mẹ chồng khuôn `co_quyen` đóng vai kẻ xấu, không có `gay_chuyen` riêng; (2) có nên thêm chi tiết Misaki mang thai để tăng "yếu thế".
- Đầu ra: mục "Kiểm duyệt · 18/12" trong phiếu này.

## Kiểm duyệt · 18/12 · SỬA (vòng 1)
- Xét đầu vào: đủ (dàn ý, dàn vai, Y01, hồ sơ kênh, flow, 4 tranh gốc đã xem).
- Pháp lý Nhật: **ĐẠT**. 履歴事項全部証明書 ai cũng xin được, 600円 ở quầy 法務局; ghi tên + địa chỉ 代表取締役, các 取締役, 資本金, ngày thành lập; không ghi cổ đông. Lý do 3 năm không biết hợp lý. Dòng thời gian, tiền, tuổi khớp. Cốt truyện liền mạch, không có trùng hợp cứu nguy, 7 cặp gài–gặt đủ.
- Lỗi cần sửa:
  1. **Ảnh 18** dồn 4 câu, trái quy tắc "chửi lý lẽ: mỗi câu một ảnh" (flow). Tách ra 2 ảnh: 18a (① quy tắc + ② bằng chứng 200万/500万) và 18b (③ 「家族でも、筋は通します」 tô đỏ). Muốn giữ 22 ảnh thì gộp ý nghĩ ở ảnh 12 vào ảnh 11.
  2. **Kenji chưa có kết cục.** Kẻ nói dối và đổ lỗi cho vợ chỉ thú nhận ở ảnh 19, sau đó không còn gì, nên cú hả dạ hụt. Thêm 1 dòng ở ảnh 20 hoặc 22, ví dụ Misaki: 「次に嘘をついたら、取締役も夫も解任です」 = "Nói dối lần nữa thì miễn nhiệm cả chức giám đốc lẫn chức chồng."
  3. **Đơn ly hôn chưa rõ:** cột của Kenji đã ký chưa? Nên ghi rõ (gợi ý: chưa ký). Đồng thời tận dụng chuyện 離婚届 bắt buộc có 2 người làm chứng (証人欄): Sawako mang chồng đến để ký ô chứng → 「証人よ」 ở ảnh 10 thành gài thật, và ảnh 20 bố chồng từ chối ký ô đó.
  4. **Tranh dùng lại R1/R3/R4:** phần tranh chỉ cao khoảng 1050 px, nên khung 4:5 tràn cắt ra rộng tối đa khoảng 840/1408 px, không lấy đủ 2 người. Ngoài ra R2–R4 chỉ có 2 người ngồi ở bàn, không có đơn ly hôn, trong khi buổi họp có 4 người. Ghi vùng cắt cho từng ảnh: ảnh 14 cắt giữa (tay Misaki, tập hồ sơ, tay Sawako với tới); ảnh 3 cắt Sawako khoanh tay + chén trà, hoặc giữ dải trống làm ô chữ. Ảnh 13–18 phải cắt cận để không lộ chỗ ngồi trống. R4 có tờ giấy + bút phía Misaki, có thể coi là đơn ly hôn. R1–R4 tông sáng, nên ghi cho Dàn trang chỉnh màu ấm cho đồng bộ với tranh mới.
  5. **Con dấu:** trên 証明書 là con dấu vuông đỏ của 登記官, không phải con dấu tròn. Sửa prompt đồ vật trong `dan_vai.md` thành "square red official seal"; lời ảnh 19 「法務局の印」 nên đổi thành 「登記官の印」.
- Lỗi nhỏ (tùy):
  6. Ảnh 3 「結婚して三年」: thực tế là 3 năm 8 tháng, có thể ghi 「三年半」 hoặc giữ nguyên.
  7. Khung Nhật đặt hồi lật ở ảnh 16–22, dàn ý lật từ ảnh 14. Chấp nhận được; sau khi sửa lỗi 1 thì nhịp tự dời.
  8. `dan_vai.md` misaki: đổi "long straight" thành "long slightly wavy" (tóc dài hơi gợn, mái thưa) và "cable-knit" thành "chunky ribbed knit" cho khớp tranh gốc.
  9. Prompt `living_room`: thêm "warm" theo tông ấm đã chốt.
  10. Ảnh 10 ガチャッ: ghi rõ Misaki mở cửa (Sawako không có chìa). 「出ていきなさい」 ở nhà của chính Misaki: kịch bản nên hiểu là "rời công ty và rời nhà con trai tôi".
- Ý kiến 2 câu hỏi của Dàn ý:
  - (1) Mẹ chồng mang khuôn `co_quyen` đóng vai kẻ xấu: **chấp nhận**. Tranh gốc và hồ sơ kênh đều định nghĩa mẹ chồng là `co_quyen`; Kenji đỡ phần `gay_chuyen` (đổ lỗi). Nhờ trưởng phòng sửa `mau_dan_vai.md` (dòng "ít nhất 1 `gay_chuyen`") thành "hoặc `co_quyen` đóng vai kẻ xấu".
  - (2) Thêm chi tiết Misaki mang thai: **không nên**. Chi tiết này mở thêm một chuyện không khép được trong 22 ảnh, dễ thành sáo, lại tốn thêm tranh. Thế yếu đã đủ: làm dâu, bị đòi ly hôn, bị chồng đổ lỗi và im lặng. Nếu cần tăng thì làm rõ hơn ảnh 8 (chồng đổ lỗi).
- Vòng sau: soát lại riêng 5 lỗi cần sửa.

## Anh quyết · 18/12
- **Không thêm chi tiết Misaki mang thai.**

## Dàn ý · 18/12 · XONG (vòng 2)
- Xét đầu vào: Kiểm duyệt vòng 1 (5 lỗi chính + 5 lỗi nhỏ), anh quyết không thêm mang thai, chỉ đạo trưởng phòng (≤22 ảnh, ≤14 tranh mới, không sửa `mau_dan_vai.md`).
- Đã làm: (1) chửi lý lẽ tách 2 ảnh: 16 (①②), 17 (③ 「家族でも、筋は通します」 chữ đỏ); bù bằng gộp hồi tưởng 4–5 và gộp ý nghĩ vào ảnh họp. (2) Kenji có kết cục ảnh 21: 「次に嘘をついたら、取締役も夫も解任です」. (3) Đơn ly hôn: ô Kenji và Misaki trống; cần 2 người làm chứng nên Sawako kéo bố chồng đến (「証人よ」, ảnh 9), ảnh 19 ông từ chối ký 「この証人欄に、わしは書かん」, ảnh 20 Sawako tự xé. (4) Ghi vùng cắt px cho 8 ảnh dùng lại (R1: 3; R2: 1, 2, 11; R3: 12, 16; R4: 14, 15), đều cận nên không lộ bàn 2 người; cảnh 4 người vẽ mới. Tranh mới 13 (N1–N13). (5) Con dấu vuông đỏ của 登記官; lời ảnh 18 「登記官の印」. Lỗi nhỏ: 「三年半」; tóc hơi gợn + áo len gân to; phòng khách thêm warm; Misaki mở cửa ảnh 9; 「出ていきなさい」 = ra khỏi công ty và đời con trai tôi.
- Đầu ra: `kich_ban/truyen_01/dan_y.md`, `kich_ban/truyen_01/dan_vai.md`
- Ghi chú cho phòng sau: Dàn trang chỉnh màu ấm cho 8 ảnh R1–R4; ảnh nào phóng vỡ nét thì báo để vẽ mới (còn 1 suất). Không sửa `mau_dan_vai.md`.
- Câu hỏi cho anh: không.

## Kiểm duyệt vòng 2 · 18/12 · ĐẠT
- 5 lỗi vòng 1 đều đã sửa đúng: (1) chửi lý lẽ tách thành ảnh 16 và 17, câu chốt chữ đỏ; (2) Kenji có kết cục ở ảnh 21 (Misaki giữ 100% cổ phần nên miễn nhiệm 取締役 là hợp lý); (3) đơn ly hôn ghi rõ hai ô trống, 証人欄 được gài ở ảnh 9 và gặt ở ảnh 19; (4) có vùng cắt cho từng ảnh, cảnh 4 người vẽ mới; (5) dấu vuông của 登記官 ghi ở cả prompt và lời thoại. 5 lỗi nhỏ cũng đã sửa.
- Đếm lại: 22 ảnh, 13 tranh mới (N1–N13 khớp giữa dàn ý và dàn vai), dòng thời gian và nhân quả vẫn liền mạch. Không có lỗi mới chặn việc.
- Vùng cắt R1–R4: cả 8 vùng đều đúng tỉ lệ 4:5 và lấy đúng nội dung khi đối chiếu với tranh gốc.
- Ghi chú cho phòng sau (không chặn việc):
  1. Ảnh 16 (R3 x 140–800): mép phải lọt bàn tay Sawako đang với tới tập hồ sơ, trong khi ở ảnh 14 bà đã cầm tờ giấy, nên cảnh bị lùi lại. Nên cắt x 0–660, y 900–1725. Việc của Dàn trang.
  2. Phòng Họa sĩ: tranh N7, N10, N11 giữ chỗ ngồi giống tranh gốc (Misaki bên trái, Sawako bên phải); Kenji và Shigeru ngồi hai đầu bàn. Như vậy các ảnh cắt cận từ R2–R4 không bị lệch chỗ.
  3. Phòng Kịch bản: ảnh 16 có 3 câu, phải tách thành 2–3 bong bóng, mỗi bong bóng dưới 25 ký tự. Bố chồng tự xưng 「わし」 hơi cổ so với người 65 tuổi làm ngân hàng, cân nhắc đổi sang 「私」.

## Anh duyệt · 18/12
- **Dàn ý + dàn vai: DUYỆT** (bản sau Kiểm duyệt vòng 2, commit c64e7fd).

## Giao: Kịch bản (bản Nhật) · 18/12
- Việc: viết `kich_ban_ja.csv` + `chu_thich_ja.txt` cho truyện 01 từ dàn ý đã duyệt.
- Đầu vào: `kich_ban/truyen_01/dan_y.md`, `dan_vai.md`, các mục Kiểm duyệt trong phiếu này (nhất là 3 ghi chú vòng 2: ảnh 16 tách 2–3 bong bóng < 25 ký tự, cân nhắc 「わし」→「私」); `ho_so_kenh/ho_so_kenh.md`; `docs/flow.md` mục Bước 2b-ja, Khuôn ảnh Nhật; skill mục Bước 2b-ja; mẫu cột `tools/mau_thu/kich_ban_ja_v2.csv`.
- Đầu ra: `kich_ban/truyen_01/kich_ban_ja.csv` (cột `vi` dịch từng dòng), `chu_thich_ja.txt`, và `kich_ban/truyen_01/thu_xuat/duyet/xem_nhanh.jpg`: chạy thử `tools/xuat_anh.py` với 4 tranh thật ở `tranh_goc/` cho ảnh R1–R4 (theo vùng cắt dàn ý ghi) + tranh giả cho N1–N13, `--kenh "@ochanoma_gekijo" --mau-kenh "#C83E3A"`. Sửa hết cảnh báo của công cụ.
- Lưu ý: cột `anh` cho ảnh dùng R1–R4 trỏ đúng file tranh; ảnh dùng tranh mới ghi `moi` và tên N tương ứng ở cột `mo_ta_canh`.

## Kịch bản (bản Nhật) · 18/12 · XONG
- Xét đầu vào: đủ. Dàn ý + dàn vai anh đã duyệt (c64e7fd), Kiểm duyệt vòng 2 ĐẠT. Không đổi cốt truyện.
- Đã làm: 22 ảnh + thẻ cuối tự động, bám đúng dàn ý (lời, số ảnh, R1–R4/N1–N13). Áp 3 ghi chú Kiểm duyệt vòng 2: ảnh 16 tách 3 bong bóng, mỗi bong bóng 14 ký tự; ảnh 16 cắt R3 x 0–660 (tránh lọt tay Sawako); bố chồng không dùng 「わし」, câu viết không đại từ: 「この証人欄には署名しない」. Số tiền viết chữ Hán (五百万, 二百万, 六百円) để chữ dọc không bị xếp từng chữ số. Có 20 tiếng động, 3 vệt tập trung (ảnh 13, 14, 17), câu chốt ảnh 17 là bong bóng gai chữ đỏ.
- Cột `anh`: công cụ chỉ đọc `t<số>.*`, nên tranh gốc đặt tên theo ảnh dùng đầu tiên: **t01 = muse_panel2 (R2)**, **t03 = muse_panel1 (R1)**, **t12 = muse_panel3 (R3)**, **t14 = muse_panel4 (R4)**. Vùng cắt px của dàn ý đã đổi sang dạng `=NN@x;y;r`. Ảnh vẽ mới ghi `moi`, mã N ở `mo_ta_canh`. N11 nằm ở t20 (ảnh 20 = cả cảnh); ảnh 19 = `=20@0.35;0.55;0.6` cắt cận Shigeru, **tọa độ tạm**, Dàn trang chỉnh khi có tranh.
- Chạy thử: `thu_xuat/tao_tranh_thu.py` (4 tranh thật + 13 tranh giả có nhãn N). `xuat_anh.py --kenh "@ochanoma_gekijo" --mau-kenh "#C83E3A"`: **0 cảnh báo**. Đã xem từng ảnh dùng tranh thật: ảnh 1 dời bong bóng gai sang phải cho thấy mặt và ngón tay chỉ. Bong bóng không che mặt ở cả 8 ảnh R.
- Đầu ra: `kich_ban/truyen_01/kich_ban_ja.csv`, `chu_thich_ja.txt`, `thu_xuat/xem_nhanh.jpg`, `thu_xuat/duyet/xem_nhanh.jpg` (có dải dịch Việt).
- Ghi chú cho phòng sau:
  - Họa sĩ: các tranh N chừa góc trên trái hoặc trên phải cho bong bóng (mặt nhân vật ở giữa hoặc dưới). N9 đặt mặt lệch phải-dưới, chừa góc trên trái cho bong bóng gai to.
  - Dàn trang: ảnh 1 có lọn tóc Misaki ló ở mép trái (cắt R2 từ x 520), có thể dời x sang phải một chút. Chỉnh màu ấm cho 8 ảnh R như dàn ý đã dặn.
  - Bản duyệt: cột `vi` không chứa chữ Nhật, vì phông của dải dịch không có chữ Nhật (hiện thành ô vuông).
- Chú thích khi đăng (dịch): 【Tờ đăng ký của con dâu】 / Mẹ chồng: "Công ty này là của con trai tôi. Cô cút đi." Tôi: "Mẹ ơi, mẹ xem kỹ giấy này ạ." → Kết cục… / ※Truyện hư cấu / hashtag: truyện tranh, hả dạ, mẹ chồng, hashtag đọc truyện tranh, dâu–mẹ chồng.
- Câu hỏi cho anh: (1) Câu 「次に嘘をついたら、取締役も夫も解任です」 (ảnh 21) chơi chữ "miễn nhiệm chức chồng": anh thấy hợp giọng kênh, hay đổi thành câu nghiêm hơn? (2) Ảnh 8, lời mẹ chồng qua điện thoại đặt trong bong bóng thường (bà không có trong tranh): giữ, hay chuyển thành ô lời kể?

## Giao: Kiểm duyệt kịch bản · 18/12
- Việc: soát `kich_ban_ja.csv`, `chu_thich_ja.txt`, `thu_xuat/duyet/xem_nhanh.jpg` theo thẻ `phong_ban/kiem_duyet.md`. Đối chiếu dàn ý đã duyệt: đúng cốt, đúng nhân quả, đúng giọng từng vai, tiếng Nhật tự nhiên (kính ngữ, giọng mẹ chồng お局, giọng bố chồng cựu ngân hàng), số chữ mỗi bong bóng, cột `vi` dịch sát nghĩa. Kiểm tra dấu ※この物語はフィクションです và không có chữ "chuyện có thật".
- Cho ý kiến 2 câu hỏi của phòng Kịch bản (ảnh 21 chơi chữ 「取締役も夫も解任です」; ảnh 8 lời mẹ chồng qua điện thoại để bong bóng hay ô lời kể). Anh quyết, Kiểm duyệt chỉ đề xuất.
- Kết quả: ĐẠT hoặc SỬA (liệt kê lỗi theo số ảnh), ghi vào phiếu này.

## Kiểm duyệt kịch bản (bản Nhật) · 18/12 · ĐẠT
- Đã soát `kich_ban_ja.csv`, `chu_thich_ja.txt`, `thu_xuat/duyet/xem_nhanh.jpg` (23 ảnh).
- Đạt:
  - Bám đúng dàn ý đã duyệt: 22 ảnh, 4 hồi, 7 cặp gài–gặt.
  - Con số khớp (五百万, 二百万, 六百円, 三年/三年半).
  - Kính ngữ đúng vai: Misaki dùng です・ます với mẹ chồng, nói thường với chồng, riêng ảnh 21 nói lạnh lịch sự. Sawako nói giọng お局 (〜よ, 〜なさい, 〜わ, あんた). Kenji né tránh. Shigeru không dùng わし.
  - Ngắt `/` đúng giới hạn: bong bóng gai ≤ 6 ký tự, bong bóng thường ≤ 7; không cắt đôi từ.
  - Chửi lý lẽ đủ 3 bước (ảnh 16 → 17). Cột `vi` dịch sát nghĩa.
  - Ảnh bìa có viền màu kênh. Bong bóng không che mặt ở 8 ảnh dùng tranh thật. Thẻ cuối có ※この物語はフィクションです. Không có chữ "chuyện có thật" hay 実話.
- Lỗi nhỏ (sửa nhanh, không cần soát lại):
  1. Ảnh 9, cột `vi`: "Mẹ dẫn cả bố đến" trái với xưng hô trong dàn vai (Sawako lạnh, xưng "tôi" gọi "cô" cho tới lúc xin lỗi ở ảnh 20). Sửa: "Tôi dẫn cả ông nhà đến. Để làm chứng."
  2. Ảnh 19: 「署名しない」 nghe cứng như văn viết. Gợi ý 「この証人欄には/署名できない」: người ngân hàng không ký xác nhận điều sai, nên "không thể ký" hợp vai hơn. Cột `vi` sửa thành "…tôi không thể ký."
  3. Ảnh 15 và 16 liền nhau, cùng là Misaki ngồi bên trái nên hình hơi lặp; ở ảnh 16 tay Misaki còn đặt trên tập hồ sơ. Không phải lỗi logic. Dàn trang có thể cắt ảnh 16 cận hơn (mặt + bong bóng) cho khác nhịp.
  4. Ảnh 1: lọn tóc Misaki ló ở mép trái, phòng Kịch bản đã ghi lại, để Dàn trang xử lý.
- Đề xuất cho 2 câu hỏi (anh quyết):
  - Ảnh 21 「取締役も夫も解任です」: **giữ**. Đây là câu hả dạ chốt cho Kenji. Misaki nói lạnh bằng です, đúng vai người giám đốc giữ 100% cổ phần. Chơi chữ nhẹ, hợp giọng スカッと, không thành hài.
  - Ảnh 8, lời mẹ chồng qua điện thoại: **chuyển thành ô lời kể** (đúng dàn ý anh đã duyệt), vì bong bóng thường mà không có người nói trong tranh dễ làm người xem tưởng Sawako đang có mặt. Gợi ý: ô kể 「木曜、義母の電話。/『日曜、あんたの/今後の話よ』」 (24 ký tự); bong bóng ý nghĩ 「金曜、法務局で/紙一枚。六百円。」. Nếu anh muốn giữ bong bóng thì Họa sĩ vẽ N5 có điện thoại trên bàn để người xem hiểu đây là cuộc gọi.

## Anh duyệt · 18/12 — Kịch bản bản Nhật: DUYỆT
- Ảnh 21: **giữ** 「取締役も夫も解任です」.
- Ảnh 8: **chuyển** lời mẹ chồng qua điện thoại sang ô lời kể + bong bóng ý nghĩ theo gợi ý Kiểm duyệt.
- Phòng Kịch bản sửa luôn lỗi nhỏ 1–2 (ảnh 9 cột `vi`, ảnh 19 「署名できない」) và ảnh 8, xuất lại bản duyệt. Không cần soát lại. Lỗi 3–4 để Dàn trang.

## Giao: Họa sĩ (chế độ Muse) · 18/12
- Việc: soạn `kich_ban/truyen_01/phieu_ve_4a.md` (ảnh mẫu dàn vai) và `phieu_ve_4b.md` (13 tranh mới N1–N13) theo `phong_ban/mau_phieu_ve.md`, thẻ `phong_ban/hoa_si.md`.
- Đầu vào: `dan_vai.md` (bảng N1–N13, khuôn vai, bối cảnh, tông), `dan_y.md`, `kich_ban_ja.csv`, `ho_so_kenh/ho_so_kenh.md` (STYLE, 3 câu tông, quy tắc vật chốt đỏ #C83E3A), `docs/prompt-demo-muse.md`, 4 tranh gốc `tranh_goc/muse_panel1–4.jpg`.
- Yêu cầu:
  - 4a: Misaki, Sawako, Kenji đã có trong 4 tranh gốc. Chỉ soạn ảnh mẫu cho vai **chưa có** (Shigeru) và ảnh mẫu toàn thân/cận nếu dàn vai cần; mỗi phiếu ghi rõ đính kèm tranh gốc nào.
  - 4b: mỗi tranh ghi đính kèm (tranh gốc hoặc ảnh mẫu 4a), ghi rõ nếu cần nhiều tranh tham chiếu (Muse chưa rõ có nhận nhiều ảnh: ghi phương án 1 ảnh tham chiếu).
  - Ghi chú Kiểm duyệt: N7, N10, N11 giữ chỗ ngồi như tranh gốc (Misaki trái, Sawako phải; Kenji và Shigeru hai đầu bàn). Ghi chú Kịch bản: mặt nhân vật ở giữa hoặc dưới, không xin chừa khoảng trống; N9 mặt lệch phải-dưới.
  - Ảnh 8 đã chuyển sang ô lời kể, N5 không cần vẽ điện thoại trừ khi dàn ý ghi.
  - Câu full-bleed + câu tông đúng theo mẫu phiếu. Mỗi phiếu có ghi chú tiếng Việt.
- Đầu ra: 2 file phiếu vẽ. Chạy `python3 kenh-truyen/tools/phieu_ve_html.py /tmp/x.html "4a=…" "4b=…"` để chắc trình phân tích đọc đủ khối (không commit file html, trưởng phòng tự xuất trang).

## Kịch bản (sửa sau anh duyệt) · 18/12 · XONG
- Ảnh 8: lời mẹ chồng qua điện thoại chuyển sang ô lời kể 「木曜、義母の電話。/『日曜、あんたの/今後の話よ』」, kèm bong bóng ý nghĩ 「金曜、法務局で/紙一枚。/六百円。」 ở góc trên trái. Ảnh 9: sửa cột vi thành "Tôi dẫn cả ông nhà đến. Để làm chứng." Ảnh 19: 「この証人欄には/署名できない」 (vi: "tôi không thể ký."). Ảnh 21 giữ nguyên. Xuất lại `thu_xuat/` và `thu_xuat/duyet/xem_nhanh.jpg`: 0 cảnh báo.

## Họa sĩ (chế độ Muse) · 18/12 · XONG
- Xét đầu vào: đủ (kịch bản đã duyệt, dàn vai, STYLE, 4 tranh gốc đã xem). **Sai lệch với phiếu giao:** phiếu ghi Kenji có trong 4 tranh gốc, nhưng cả 4 tranh chỉ có Misaki và Sawako. Em soạn ảnh mẫu cho cả Kenji lẫn Shigeru.
- Đã làm: `phieu_ve_4a.md` (2 phiếu: `nv_kenji.png`, `nv_shigeru.png`, đính kèm `muse_panel1.jpg` chỉ để giữ nét vẽ) và `phieu_ve_4b.md` (13 phiếu: t04 N1, t05 N2, t06 N3, t07 N4, t08 N5, t09 N6, t10 N7, t13 N8, t17 N9, t18 N10, t20 N11, t21 N12, t22 N13). Tên file theo ảnh dùng đầu tiên (công cụ xuất đọc `t<số>`). Trình `phieu_ve_html.py` đọc đủ 15 khối.
- Cách đính kèm: ảnh chính 1 tranh (phương án 1 ảnh) + ảnh thêm nếu Muse nhận nhiều. Tranh Misaki/Sawako: `muse_panel1.jpg`; tranh có Kenji: thêm `nv_kenji.png`; t09 thêm `nv_shigeru.png`; t18, t20 đính kèm **t10.png** (tranh neo 4 người, vẽ trước). Prompt viết "attached image(s)" nên dán được cả hai trường hợp.
- Theo ghi chú Kiểm duyệt/Kịch bản: N7/N10/N11 Misaki trái, Sawako phải; mặt nhân vật ở giữa hoặc dưới, không xin chừa trống; N9 mặt lệch phải-dưới; N5 không có điện thoại. Dấu vuông đỏ son là thứ đỏ duy nhất (t13, t18); sổ tiết kiệm, đơn ly hôn không đỏ. N5 để hồ sơ đóng kín, chưa lộ dấu đỏ (dấu đỏ lộ lần đầu ở ảnh 13).
- Đầu ra: `kich_ban/truyen_01/phieu_ve_4a.md`, `phieu_ve_4b.md`.
- Ghi chú cho phòng sau (Dàn trang): ảnh 19 cắt `=20@0.35;0.55;0.6` cần Shigeru nằm khoảng 35–45% từ trái ở t20; em đã ghi vào prompt, chỉnh lại tọa độ khi có tranh. Câu tông đêm (t07) chỉnh nhẹ từ câu `xung_dot` cho cảnh đêm; t20 dùng tông chuyển từ cao trào sang dịu.
- Câu hỏi cho anh: (1) Chỗ ngồi bàn 4 người, em hiểu "hai đầu bàn": Misaki trái, Sawako phải, Kenji (cạnh Misaki) và Shigeru (giữa-phải) ngồi phía xa bàn. Anh ok không? (2) Tông `xung_dot` lạnh (t05–t10) cạnh tranh gốc ấm (R2) có thể lệch màu; Dàn trang chỉnh được, hay anh muốn giữ tranh mới ấm hơn? (3) Muse nhận mấy ảnh đính kèm? Anh thử giúp em để chốt phương án.

## Anh chốt làm gọn · 18/12 + Trưởng phòng quyết
- Anh chỉ duyệt 3 lần mỗi truyện (ý tưởng, kịch bản, bộ ảnh cuối). Việc nhỏ trưởng phòng tự quyết, ghi ở đây. Mỗi tranh đính kèm đúng 1 ảnh. Quy chế đã sửa.
- Trưởng phòng quyết: bỏ phiếu 4a (ảnh mẫu Kenji, Shigeru). **t10 là tranh neo**, vẽ đầu tiên, đính kèm `muse_panel1.jpg`, Kenji và Shigeru tả bằng chữ. Tranh có Kenji/Shigeru (t04–t07, t09, t18, t20, t21) đính kèm t10; tranh chỉ có Misaki/Sawako (t08, t13, t17, t22) đính kèm `muse_panel1.jpg`.
- Trưởng phòng quyết: tông `xung_dot`/`cao_trao` đổi sang bản ấm (tối hơn, bóng sâu), không dùng xanh lạnh, để khớp tranh gốc. Đã sửa `ho_so_kenh.md` và phiếu 4b.
- Trưởng phòng quyết: chỗ ngồi giữ như phòng Họa sĩ đề xuất (Kenji cạnh Misaki, Shigeru giữa-phải phía xa bàn).
- Khi anh gửi t10: trưởng phòng tự soát mặt Kenji/Shigeru so với `dan_vai.md`, không đưa anh duyệt riêng.
