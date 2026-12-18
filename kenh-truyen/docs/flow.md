# Flow chốt: từ nguyên liệu đến bài đăng (14/12/2026; 18/12/2026: chuyển sang ảnh lướt, mỗi bài một truyện trọn; 18/12/2026: 2 thị trường Nhật – Việt, ra kênh Nhật trước)

**Định dạng chung:** bài ảnh lướt TikTok (photo), mỗi bài là **một truyện trọn**, chỉ có chữ và nhạc, không giọng đọc.

**Hai thị trường, hai tài khoản riêng. Kênh Nhật ra trước.** Dùng chung hồ sơ vai, ý tưởng, dàn ý. Từ bước 2b, mỗi nước có kịch bản, tranh và khuôn ảnh riêng.

| | Kênh Nhật (ra trước) | Kênh Việt |
|---|---|---|
| Nét vẽ (anh chốt 18/12) | Anime ấm như video mẫu của anh: nắng chiều vàng, tông be – nâu gỗ, nét mảnh, mặt rõ cảm xúc | Bút chì tô màu nhẹ, nền kem (theo 34 kênh Việt). Khi mở kênh Việt: vẽ thử 1 cảnh cả 2 kiểu để anh chọn |
| Số ảnh | 14–22 (+ thẻ cuối) | 25–35 |
| Khung | 1080×1350 (4:5), tranh tràn khung | 1080×1440 (3:4), chữ trên, tranh dưới |
| Chữ | Thoại trong bong bóng chữ dọc (縦書き); lời kể là ô vuông ngắn; nội tâm trên nền tối | Lời kể 20–35 chữ ở trên; thoại trong bong bóng |
| Nhạc | Vui hoặc hợp chủ đề | Piano, violin nhẹ |
| Giờ đăng | 19–20h giờ Nhật (17–18h giờ Việt) | 18–21h |
| Căn cứ | `hoc-manga-18-kenh.md`, doc tab "Kênh Nhật: khuôn ra mắt" | `hoc-anh-luot.md` |

```
[0] Hồ sơ kênh (1 lần)
        ↓
[1] Ý tưởng → [2a] Dàn ý (tiếng Việt, chung)
                     ├─→ [2b-ja] Kịch bản Nhật → [3] Mô tả → [4] Tranh Nhật → [5] Xuất khuôn Nhật → [6] Đăng TikTok Nhật
                     └─→ [2b-vi] Kịch bản Việt → [3] Mô tả → [4] Tranh Việt → [5] Xuất khuôn Việt → [6] Đăng TikTok Việt
        ↑                                                                                              │
        └────────────────── số liệu 2 kênh quay lại chọn ý tưởng / ngoại truyện ──────────────────────┘
```

| Bước | Ai làm | Đầu vào | Đầu ra | Điểm kiểm tra | Token |
|---|---|---|---|---|---|
| 0. Hồ sơ kênh (1 lần) | Claude Code viết hồ sơ, Gemini vẽ bộ thử nét | 4 điểm anh chốt (đã chốt 18/12) | `ho_so_kenh/ho_so_kenh.md`: kiểu tuyển tập, 5 khuôn vai, STYLE, mẫu `dan_vai.md` | Anh duyệt nét vẽ và cách phân biệt vai | Vừa, 1 lần |
| 1. Ý tưởng | Anh ghi ý thô, Claude Code chuẩn hóa 10–20 ý một lượt | Ý tưởng của anh và mô-típ đã kiểm chứng | `y_tuong/kho_y_tuong.csv` | Đạt 5 điểm cốt truyện, có câu mở | Ít |
| 2a. Dàn ý | Claude Code | Ý tưởng đã chọn | `kich_ban/truyen_XX/dan_y.md` + `dan_vai.md` (dàn vai riêng của truyện) | **Anh duyệt logic truyện** trước khi viết từng ảnh | Vừa |
| 2b. Kịch bản ảnh | Claude Code | Dàn ý đã duyệt | `kich_ban/truyen_XX/kich_ban_ja.csv` (kèm cột `vi` dịch từng dòng), `kich_ban_vi.csv`, `chu_thich_ja.txt`, `chu_thich_vi.txt` | Anh duyệt (bản Nhật qua cột `vi`) trước khi tạo ảnh | Chính |
| 3. Mô tả ảnh | Code tự ghép | Kịch bản và hồ sơ kênh | Mô tả từng ảnh | Máy tự soát | 0 |
| 4. Tạo ảnh | Gemini API (Claude Code điều khiển) | 4a: vẽ dàn vai truyện trước, anh xem; 4b: vẽ cảnh theo mô tả và ảnh mẫu | Tranh `t01.png`… (chỉ ảnh có `anh = moi`), trang xem nhanh | Anh xem trang tổng, báo ảnh cần vẽ lại | Rất ít |
| 5. Xuất bộ ảnh | Công cụ Claude Code viết | Tranh, kịch bản, khuôn ảnh | Bộ ảnh đã có chữ theo khuôn từng nước, lưu lên Drive | Anh lướt thử trên điện thoại | Rất ít |
| 6. Đăng và đo | Anh (đăng ảnh lướt trên đúng tài khoản, chọn nhạc trong TikTok) | Bộ ảnh + chú thích | `so_lieu/so_lieu.csv` (cột `thi_truong`), số sau 48 giờ; kênh Nhật kiểm tra quốc gia người xem sau 5 bài | Truyện ≥ 3 lần trung vị → viết ngoại truyện | Rất ít |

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

## Bước 2b-vi: Kịch bản ảnh nhánh Việt (`kich_ban_vi.csv`)
Mỗi dòng một ảnh, các cột:
`anh_so, loai, loi_ke, thoai, bong, tu_khoa_do, mo_ta_canh, nhan_vat, tong_mau, do_vat_nhan, anh, hoi_tuong, hieu_ung`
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
  - `=05@x,y,r` = cắt phóng từ tranh ảnh 05 thành cận cảnh: `x,y` là tâm, `r` là bề rộng vùng cắt so với tranh (0.5 = phóng 2 lần), mọi số 0–1. Trong CSV đặt ô này trong ngoặc kép, hoặc dùng `;` thay dấu phẩy.
  - Mục tiêu: số tranh cần tạo ít hơn số ảnh 30–40%.
- `hoi_tuong`: `co` = ảnh thuộc đoạn hồi tưởng. Công cụ phủ xám lên tranh. Ảnh đầu đoạn có "Nhớ lại…", ảnh sau đoạn có thẻ nhảy thời gian.
- `hieu_ung`: `tap_trung` = vệt tập trung (集中線) do code vẽ, cho khoảnh khắc sốc, lật mặt. `tap_trung@x,y` = dồn vào điểm x,y. Mỗi truyện 1–3 lần, chỉ ở điểm cao trào.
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

### Kiểm tra cốt truyện (5 điểm bắt buộc, áp cho cả 2 nhánh)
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

### Chú thích khi đăng (`chu_thich_vi.txt`)
- Dòng 1: câu móc lấy từ ảnh 1, rút còn dưới 15 chữ.
- Dòng 2: Kẻ xấu: "…" → Tôi: "…" → kết lửng ("…và kết cục là", "Không ai ngờ…").
- 3–5 hashtag chủ đề: `#truyenhay #nhachong #giadinh` + 1–2 thẻ riêng truyện.

## Bước 2b-ja: Kịch bản ảnh nhánh Nhật (`kich_ban_ja.csv`)
Viết từ cùng dàn ý, **bản địa hóa chứ không dịch từng chữ**. Mỗi dòng một ảnh, các cột:
`anh_so, loai, thoai, bong, loi_ke, chu_do, tu_khoa_do, vi, mo_ta_canh, nhan_vat, tong_mau, do_vat_nhan, anh, hoi_tuong, hieu_ung, am_thanh`
- `loai`:
  - `canh`: tranh tràn khung.
  - `canh_trong`: bối cảnh không người.
  - `noi_tam`: tranh phủ tối, chữ trắng là ý nghĩ thật của nhân vật. Dùng cho kẻ xấu hai mặt: ngoài ngọt (bong bóng trắng), trong độc (nền tối).
  - `the_chu`: nền đen, chữ dọc to, ví dụ "8年前に遡る".
- `thoai`: một hoặc nhiều bong bóng, ngăn bằng ` | `, dạng `người nói:câu` (ví dụ `夫:親父なりに考えてるんだよ | 私:……え？`). Mỗi bong bóng dưới 25 ký tự. Người nói chỉ để soát, không in ra. Dấu `/` trong câu = ngắt sang cột mới; nên ngắt ở chỗ tự nhiên (`あんたの子に/お祝い？/3千円で/十分でしょ`), không để máy cắt đôi một từ.
- `bong`: vị trí từng bong bóng, cùng thứ tự với `thoai`: `phai_tren`, `trai_tren`, `phai_duoi`, `trai_duoi`, `giua` (hoặc `x;y` tỉ lệ 0–1). Thêm kiểu sau dấu `:`: `:den` = bong bóng đen chữ trắng cho câu ác ý nói ra trong cảnh; `:nghi` = bong bóng ý nghĩ, đuôi chấm tròn. Không ghi = bong bóng trắng thường.
- Mỗi đoạn giữa hai dấu `/` tối đa 7 ký tự (bong bóng gai 6). Bong bóng không rộng quá 60% khung; công cụ cảnh báo nếu vượt.
- `loi_ke`: ô lời kể vuông chữ dọc, dưới 25 ký tự, chỉ ghi thời gian, bối cảnh hoặc một ý ngắn: "出産から三日後。"
- `chu_do`: số thứ tự bong bóng gai chữ to (câu gắt, thường `1`). Với `noi_tam`, `the_chu`: điền bất kỳ = chữ đỏ.
- `tu_khoa_do`: từ in đỏ trong câu, ngăn bằng dấu phẩy (ví dụ `息子のもの,社長`). Dùng cho con số, đồ vật, chữ then chốt; không tô đỏ cả câu.
- `am_thanh`: chữ tiếng động to, nghiêng, viền trắng: `ズバッ@phai_duoi`, nhiều cái ngăn ` | `, thêm `:do` = chữ đỏ (`ガーン@0.26;0.86:do`). Gần như ảnh nào có hành động cũng nên có: ガチャッ (mở cửa), ドンッ (đập bàn), ズバッ (câu đâm thẳng), ニヤ (cười nham hiểm), ガーン (sốc).
- `vi`: bản dịch tiếng Việt của mọi chữ trên ảnh, để anh duyệt. Không in ra.
- Các cột `mo_ta_canh, nhan_vat, tong_mau, do_vat_nhan, anh, hoi_tuong, hieu_ung` giống nhánh Việt.
- **Bản duyệt:** công cụ tự xuất thêm thư mục `xuat/duyet/`, mỗi ảnh Nhật có dải dịch tiếng Việt (lấy từ cột `vi`) ở dưới. Anh duyệt bản Nhật bằng thư mục này. Bản duyệt không đăng.

### Khung truyện Nhật (14–22 ảnh + thẻ cuối)
| Hồi | Ảnh | Việc cần làm |
|---|---|---|
| 1. Mở | 1–2 | Ảnh bìa: câu gắt nhất của kẻ xấu (bong bóng gai), hoặc kẻ xấu tự kể cái kết bằng giọng khoe |
| 2. Đặt nền | 3–5 | Ô lời kể thời gian, bối cảnh; "私" là ai; thẻ đen nhảy thời gian nếu cần |
| 3. Leo thang | 6–15 | 2–3 lần vượt giới hạn có đồ vật hoặc con số; mặt ngoài/mặt trong (表/裏); chồng đứng giữa né tránh |
| 4. Lật và khép | 16–22 | Chửi bằng lý lẽ 3 bước (正論パンチ) hoặc bằng chứng lộ ra; người thứ ba phán xử; cú hả dạ (スカッと); câu kết |

- Công cụ tự thêm **thẻ cuối** 「次のお話も/フォローして/待っててね」 (truyện tiếp theo, theo dõi kênh và chờ nhé) kèm @tên kênh và dòng "※この物語はフィクションです" (truyện hư cấu). Không ghi "dựa trên chuyện có thật".
- Kiểu tuyển tập (anh chốt 18/12): mỗi truyện một dàn vai riêng theo 5 khuôn vai trong `ho_so_kenh/ho_so_kenh.md`. Truyện được xem nhiều thì giữ dàn vai làm ngoại truyện; kẻ xấu quen mặt có thể có biệt danh (kiểu ズル子). Bài nào cũng trọn, không treo.
- Văn phong:
  - Thoại ngắn, có câu cảm thán một chữ đứng riêng một ảnh: 「は？」「え…？」「ぐっ」.
  - Kính ngữ đúng vai: con dâu với mẹ chồng dùng です/ます, mẹ chồng nói trống không.
  - Tiếng động viết bằng chữ: ガチャッ, ドン.

### Bản địa hóa (Việt → Nhật)
| Việt | Nhật |
|---|---|
| Mẹ chồng, bố chồng, em chồng | お義母さん (義母), お義父さん (義父), 義妹 |
| Đầy tháng, ở cữ | お宮参り, 里帰り出産, 産後 |
| Tiền triệu | Quy theo ý nghĩa xã hội, không theo tỷ giá: 60 triệu / 600 nghìn → 30万円 / 3千円 |
| Nhà ống, mâm cơm | マンション, 実家, 食卓 |
| Tên người | Tên Nhật phổ thông, 2–3 âm tiết |

### Soát tiếng Nhật
1. Em soát 2 lượt: ngữ pháp và chính tả; độ tự nhiên, kính ngữ đúng vai.
2. Cột `vi` phải khớp nghĩa từng chữ trên ảnh.
3. 2–3 truyện đầu: nếu anh nhờ được người Nhật thì gửi bản xuất để đọc soát.
4. Sau khi đăng: đọc bình luận, ghi lại cách nói bị chê là thiếu tự nhiên.

### Chú thích khi đăng (`chu_thich_ja.txt`)
- Dòng 1: 【tên truyện】.
- Dòng 2: 義母「…」私「…」→結果… (kết lửng).
- Dòng 3: ※この物語はフィクションです.
- 3–5 hashtag: `#漫画 #スカッと #義母 #漫画が読めるハッシュタグ` + 1 thẻ riêng truyện.

## Công cụ xuất (bước 5)
`kenh-truyen/tools/xuat_anh.py` (đã chạy thử bằng tranh giả 18/12). Ra `01.jpg`… và `xem_nhanh.jpg`; in cảnh báo: số ảnh, chữ quá dài, lời kể ngoài 20–35 chữ, thiếu tranh, thiếu cột `vi`. Mẫu thử: `kenh-truyen/tools/mau_thu/`.

## Khuôn ảnh Việt (bước 5)
- 1080×1440 (3:4), nền giấy kem.
- **Vùng chữ** khoảng 30% phía trên: lời kể 2–4 dòng, chữ đậm, từ khóa đỏ.
- **Tranh** ở dưới. Bong bóng thoại do code vẽ lên tranh, đặt theo cột `bong`.
- **Chân trang:** tên truyện + số trang, chữ nhỏ.
- **Thẻ chữ:** nền tối, chữ trắng to giữa ảnh, từ khóa đỏ.
- **Hồi tưởng:** phủ xám/tối lên tranh.
- Không viết chữ trong tranh do Gemini vẽ. Mọi chữ do code thêm.
- Xuất `01.jpg`…`35.jpg`. Tối đa 35 ảnh (giới hạn của TikTok).
- Kiểm tra trước khi giao: số ảnh, dấu tiếng Việt, chữ không tràn khung, không bong bóng che mặt nhân vật.
- **Định dạng chính là ảnh lướt, không giọng đọc** (anh chốt 18/12 sau khi xem video mẫu 16:9 có giọng máy). Căn cứ: video có giọng máy 6,5 nghìn view so với chỉ chữ + nhạc 1,65 triệu; các kênh slide Nhật 88–100% ảnh đứng yên; 10/10 kênh slide Việt và Nhật đăng ảnh lướt.
- **Phép thử video (sau 5 bài kênh Nhật, chỉ làm khi anh bảo; anh dặn 18/12 chưa làm video):** dựng bản video của 1–2 truyện mạnh nhất bằng ffmpeg từ chính tranh và kịch bản: khung 9:16, không giọng máy, phần lớn ảnh đứng yên, phóng nhanh và vệt tập trung ở 2–3 điểm cao trào (theo `hoc-manga-may-quay.md`). Đăng song song, so số liệu 48 giờ. Video thắng rõ mới chuyển.

## Khuôn ảnh Nhật (bước 5)
- 1080×1350 (4:5). Tranh tràn khung, cắt vừa khung.
- Bong bóng thoại trắng viền đen, chữ dọc (縦書き) đọc từ phải sang trái, bầu dục mập, chữ lấp gần kín. Cỡ chữ (khung 1080): thoại 58px, câu gắt 84px trong bong bóng gai, lời kể 44px, thẻ chữ 96px, tiếng động 118px (theo ponko ~60/~100px).
- Phông kiểu truyện tranh: kana nét thanh đậm (Noto Serif JP), chữ Hán nét đều (Noto Sans JP Black).
- 4 kiểu bong bóng: thường, gai (câu gắt), đen (câu ác ý), ý nghĩ.
- Ô lời kể: vuông, nền kem, viền đen, chữ dọc, đặt góc trên phải.
- `noi_tam`: phủ tối tranh 70%, chữ trắng dọc giữa ảnh.
- `the_chu`: nền đen, chữ trắng dọc to giữa ảnh.
- Hồi tưởng: phủ xám.
- **Ảnh 1 là ảnh bìa:** viền màu kênh (`--mau-kenh`), chữ to hơn 12%. Câu gắt nhất đặt ở đây.
- **Đóng dấu** @tên kênh nhỏ góc dưới phải mọi ảnh (`--kenh @tên`), chống lấy cắp như honda, tamako.
- **Thẻ cuối** mời theo dõi, nền kem viền màu kênh, kèm dòng truyện hư cấu.
- Không chân trang số trang.
- Xuất `01.jpg`…`23.jpg`. Kiểm tra: bong bóng không che mặt, chữ không tràn bong bóng, đúng thứ tự đọc.

## Nhạc (bước 6, anh chọn trong TikTok)
- Nhạc không lời nhẹ trong thư viện TikTok: piano, violin, hộp nhạc. Ví dụ: "Violin and Bow", "Deep Reflection", "Moonlit Letter", "Silent Drizzle on Keys", "Paper Rain Window".
- Truyện buồn có thể dùng bài hát Việt buồn đang thịnh.
- Không dùng nhạc sôi động cho kênh Việt.
- **Kênh Nhật:** nhạc vui hoặc hợp chủ đề trong thư viện TikTok Nhật, ví dụ "因果応報" (nhân quả báo ứng) mà ponko dùng cho truyện trả đũa. Truyện cảm động dùng piano nhẹ.

## Lưu trữ: cái gì ở đâu (chốt 18/12)
**Nguyên tắc:** chữ và số (tài liệu, kịch bản, công cụ, số liệu) lưu ở **GitHub**. Ảnh và video (nặng) lưu ở **Google Drive**. Máy cloud của em chỉ là bàn làm việc tạm, tắt phiên là mất, nên cuối mỗi phiên phải đẩy hết lên GitHub hoặc Drive.

| Nơi | Chứa gì | Ai đọc/ghi |
|---|---|---|
| **GitHub** kho `khachieu90/hieu`, nhánh `claude/tiktok-storytelling-analysis-94q8aq`, thư mục `kenh-truyen/` (sau chuyển sang kho riêng `kenh-truyen`) | Tài liệu học, flow, nguyên tắc; hồ sơ kênh; kho chủ đề, mô-típ, ý tưởng; dàn ý, kịch bản CSV, chú thích; công cụ, phông chữ; dữ liệu học dạng gọn; số liệu đăng bài | Em ghi; anh xem trên GitHub |
| **Google Drive** thư mục `Kenh-truyen/` (chưa tạo, tạo ở bước 0) | Ảnh mẫu nhân vật, kho cảnh trống, tranh Gemini vẽ, bộ ảnh xuất để đăng, bản duyệt | Em tải lên; anh tải về điện thoại để đăng |
| **Google Drive** thư mục video gốc (`1JOMSI5UjrBY8f7H-mtF7wVHXZGdtOFm6` và 2 thư mục manga) | Video các kênh mẫu để học. Học xong anh xóa cho nhẹ | Anh tải lên; em đọc |
| **Claude Doc** báo cáo phân tích | Bản đọc dễ cho anh: cẩm nang, kết quả học từng đợt | Em ghi; anh đọc, bình luận |
| **Máy cloud của em** (tạm) | Video tải về để học, ảnh tải từ TikTok, tranh khi đang xuất | Chỉ em. Không giữ gì quan trọng ở đây |
| **Gemini API** | Không lưu. Nhận mô tả, trả tranh | Em gọi; key nằm trong Network secrets |
| **TikTok** | 2 tài khoản: Nhật, Việt | Anh đăng |

### Cây thư mục GitHub `kenh-truyen/`
```
kenh-truyen/
├── docs/            flow.md, nguyen-tac.md, hoc-*.md (kết quả học)
├── ho_so_kenh/      ho_so_kenh.md (kiểu tuyển tập, 5 khuôn vai, STYLE)
├── y_tuong/         chu_de.md + chu_de_top.json (17 chủ đề), mo_tip.md, kho_y_tuong.csv
├── kich_ban/
│   └── truyen_01/   dan_y.md, kich_ban_ja.csv, chu_thich_ja.txt, kich_ban_vi.csv, chu_thich_vi.txt
├── so_lieu/         so_lieu.csv (view 48 giờ, cột thi_truong)
├── du_lieu_hoc/     bai_nhat_chu_de.json.gz (4.285 bài Nhật đã gắn chủ đề)
└── tools/
    ├── xuat_anh.py  công cụ xuất bộ ảnh (bước 5)
    ├── gemimg.py    gọi Gemini vẽ tranh (bước 4)
    ├── phan_chu_de.py  phân 17 chủ đề
    ├── hoc/         pm.py (tải ảnh lướt TikTok), hoso.py (số liệu kênh)
    ├── fonts/       Noto Sans JP, Noto Serif JP, Noto Serif
    └── mau_thu/     kịch bản và tranh giả để chạy thử
```

### Cây thư mục Drive `Kenh-truyen/`
```
Kenh-truyen/
├── 00_ho_so_kenh/
│   ├── ja/                 ← bộ thử nét: 5 khuôn vai kênh Nhật
│   ├── vi/                 ← ảnh mẫu nhân vật kênh Việt
│   └── boi_canh/           ← cảnh trống dùng lại (phòng khách, bếp …)
└── truyen_01/
    ├── ja/
    │   ├── nhan_vat/       ← ảnh mẫu dàn vai của truyện (nv_<ten>.png)
    │   ├── tranh/          ← t01.png … (tranh Gemini vẽ, chưa có chữ)
    │   └── xuat/           ← 01.jpg … 23.jpg (để đăng) + xem_nhanh.jpg
    │       └── duyet/      ← bản có dải dịch tiếng Việt cho anh duyệt
    └── vi/
        ├── tranh/
        └── xuat/
```

## Luồng dữ liệu từng bước
| Bước | Đầu vào (lấy ở đâu) | Ai làm, bằng gì | Đầu ra (lưu ở đâu) | Anh làm gì | Trạng thái 18/12 |
|---|---|---|---|---|---|
| Học liên tục | Tên kênh anh gửi; video trên Drive | Em: `tools/hoc/` (yt-dlp, tải ảnh lướt), phân chủ đề | `docs/hoc-*.md`, `y_tuong/chu_de.md` (GitHub); tab mới trong Claude Doc | Gửi tên kênh theo chủ đề | Chờ anh gửi tên kênh |
| 0. Hồ sơ kênh (1 lần) | 4 điểm đã chốt; nét vẽ (skill) | Em viết hồ sơ; Gemini vẽ bộ thử nét | `ho_so_kenh/ho_so_kenh.md` (GitHub); bộ thử nét (Drive `00_ho_so_kenh/ja/`) | **Duyệt** nét vẽ, khuôn vai | Chờ Gemini |
| 1. Ý tưởng | Kho chủ đề, mô-típ, ý thô của anh, số liệu | Em | `y_tuong/kho_y_tuong.csv` (GitHub) | Góp ý thô, chọn ý | Sẵn sàng |
| 2a. Dàn ý | Ý đã chọn | Em | `dan_y.md` + `dan_vai.md` (GitHub) | **Duyệt logic truyện** | Sẵn sàng |
| 2b. Kịch bản | Dàn ý đã duyệt | Em | `kich_ban_ja.csv` (cột `vi` dịch từng dòng) + `chu_thich_ja.txt` (GitHub) | **Duyệt** qua cột `vi` | Sẵn sàng |
| 3. Mô tả ảnh | Kịch bản + hồ sơ kênh + STYLE | Code tự ghép | Mô tả từng ảnh (đi thẳng vào bước 4) | — | Chưa viết công cụ |
| 4. Tạo tranh | 4a: `dan_vai.md` → ảnh mẫu nhân vật truyện (Drive `truyen_XX/ja/nhan_vat/`, anh xem); 4b: mô tả + ảnh mẫu | Gemini API, em điều khiển | `t01.png`… (Drive `truyen_XX/ja/tranh/`) | **Xem** trang tổng, báo ảnh cần vẽ lại | Gemini báo hết tiền |
| 5. Xuất bộ ảnh | Tranh + kịch bản | `tools/xuat_anh.py` | `01.jpg`…, `xem_nhanh.jpg`, `duyet/` (Drive `truyen_XX/ja/xuat/`) | **Lướt thử** bản duyệt trên điện thoại | Sẵn sàng (đã thử tranh giả) |
| 6. Đăng và đo | Bộ ảnh + chú thích | Anh đăng: chọn nhạc, bật nhãn AI, dán chú thích, 19–20h giờ Nhật | Số view 48 giờ → `so_lieu/so_lieu.csv` (GitHub) | Đăng, ghi số (hoặc chụp màn hình gửi em) | — |
| ↺ | Số liệu | Em | Truyện ≥ 3 lần trung vị → ngoại truyện; quay lại bước 1 | — | — |

**Chưa thử:** em tải ảnh lên Drive qua kết nối. Thử ở bước 0. Nếu không được: em đẩy bộ ảnh lên GitHub (nhánh riêng), anh tải về.

**Quy ước tên:** truyện `truyen_01`, `truyen_02`…; tranh `t01.png` (2 chữ số, khớp cột `anh_so`); ảnh xuất `01.jpg`; ảnh mẫu `nv_<vai>.png`.

## Lịch 30 ngày đầu
| Ngày | Việc | Mục tiêu |
|---|---|---|
| 1–10 | Kênh Nhật: 1 truyện trọn mỗi 1–2 ngày, cùng dàn nhân vật, 19–20h giờ Nhật. Sau 5 bài kiểm tra quốc gia người xem | Người xem chủ yếu ở Nhật; tìm 2–3 truyện có view 48 giờ gấp 3 lần trung vị |
| 11–20 | Truyện mạnh nhất viết ngoại truyện hoặc phần tiếp (vẫn trọn trong 1 bài); xen truyện mới | Ngoại truyện giữ ≥ 40% view truyện gốc |
| 21–30 | Ổn định nhịp 4–5 truyện/tuần. Mở kênh Việt bằng bản Việt của các truyện mạnh nhất | Có bình luận xin truyện tiếp |

**Đổi hướng khi:** sau 30 bài không bài nào vượt 5 lần trung vị → đổi hình ảnh hoặc kiểu nhân vật, giữ tài khoản.

## Thứ tự triển khai
1. ~~Viết công cụ xuất bộ ảnh song ngữ, chạy thử bằng tranh giả.~~ Xong 18/12.
2. Bước 0: hồ sơ kênh お茶の間劇場, 5 khuôn vai, bộ thử nét (cần Gemini có tiền).
3. Truyện 1 bản Nhật: dàn ý → kịch bản → tranh → xuất → đăng thử.
