# Dự án: Kênh truyện TikTok dạng slide (bộ nhớ dự án)

Đọc file này trước tiên ở mọi phiên mới. Chỉ mở thêm file khác khi việc đang làm cần đến.

## Người dùng
- Gọi là "anh", trả lời bằng tiếng Việt, xưng "em".
- Dự án này **tách hẳn** khỏi công việc FMCG / nước đóng chai và việc trading XAUUSD của anh. Không trộn dữ liệu, công cụ, skill của các việc đó vào đây.
- Anh thích đi chắc: thiết kế xong flow mới làm, không vội. Luôn có điểm kiểm tra để anh duyệt.
- **Không hỏi lẻ (anh chốt 18/12):** anh chỉ duyệt 3 lần mỗi truyện (chọn ý tưởng, kịch bản, bộ ảnh cuối) và vẽ trên Muse. Việc nhỏ em tự quyết theo đề xuất Kiểm duyệt, ghi vào phiếu. Phiếu vẽ: 1 ảnh đính kèm, ảnh hiện ngay trong thẻ.

## Mục tiêu
**Thị trường (anh chốt 18/12):** Nhật và Việt Nam, **2 tài khoản TikTok riêng**, **ra kênh Nhật trước**. Dùng chung dàn ý; kịch bản, tranh, khuôn ảnh bản địa hóa riêng. Em viết tiếng Nhật và tiếng Việt; mọi dòng tiếng Nhật kèm bản dịch tiếng Việt để anh duyệt.

Lập một kênh TikTok mới kể truyện gia đình dạng **ảnh lướt** (TikTok photo, 25–35 ảnh khung 3:4, **mỗi bài một truyện trọn**, logic xuyên suốt), nét vẽ: **kênh Nhật anime ấm** (theo video mẫu anh tạo), **kênh Việt bút chì tô màu nhẹ** trên nền giấy kem, **chỉ có chữ và nhạc, không giọng đọc**. Dựa trên kết quả học 34 kênh / 1.591 video (xem `kenh-truyen/docs/hoc-34-kenh.md`).

## Tài liệu và nơi lưu
| Thứ | Ở đâu |
|---|---|
| Flow chốt 7 bước + bản đồ lưu trữ (GitHub/Drive) + luồng dữ liệu từng bước | `kenh-truyen/docs/flow.md` |
| Nguyên tắc làm việc | `kenh-truyen/docs/nguyen-tac.md` |
| Tóm tắt kết quả học 34 kênh | `kenh-truyen/docs/hoc-34-kenh.md` |
| Học manga Nhật: panel tĩnh + máy quay | `kenh-truyen/docs/hoc-manga-may-quay.md` |
| Học 17 kênh manga Nhật + văn phong Nhật/Trung | `kenh-truyen/docs/hoc-manga-18-kenh.md` |
| Học sâu 6 kênh slide Việt: định dạng ảnh lướt | `kenh-truyen/docs/hoc-anh-luot.md` |
| Kho chủ đề Nhật (17 chủ đề tách riêng, đo view) | `kenh-truyen/y_tuong/chu_de.md`, thô: `chu_de_top.json` |
| Kho mô-típ | `kenh-truyen/y_tuong/mo_tip.md` |
| Quy chế phòng ban + thẻ 10 phòng | `kenh-truyen/phong_ban/` |
| Trang phiếu vẽ Muse (nút Chép prompt, anh dùng trên điện thoại) | https://claude.ai/artifact/9dvE9uC6VNc7UdVcJax8s3, tạo bằng `kenh-truyen/tools/phieu_ve_html.py` |
| Skill chạy flow | `.claude/skills/kenh-truyen-slide/SKILL.md` |
| Công cụ tạo ảnh Gemini | `kenh-truyen/tools/gemimg.py` |
| Hồ sơ kênh, ý tưởng, kịch bản, số liệu | `kenh-truyen/ho_so_kenh/`, `y_tuong/`, `kich_ban/`, `so_lieu/` |
| Tranh và bộ ảnh xuất | Google Drive, thư mục `Kenh-truyen/truyen_XX/tranh` và `/xuat` |
| Báo cáo phân tích đầy đủ (Claude Doc) | https://claude.ai/artifact/2WzPvGR5moHCQUPhLm5ax9 (tab "Cẩm nang mở kênh mới", "10 kênh đợt 3", "Panel tĩnh + máy quay", "Manga Nhật 18 kênh", "Ảnh lướt 6 kênh Việt", "Kênh Nhật: khuôn ra mắt") |
| Video gốc 34 kênh | Drive folder `1JOMSI5UjrBY8f7H-mtF7wVHXZGdtOFm6` (+ `muc-luc-tong-hop.csv`) |

Hiện đang lưu trong kho `khachieu90/hieu`, nhánh `claude/tiktok-storytelling-analysis-94q8aq`. Khi anh tạo kho riêng `kenh-truyen`, chuyển toàn bộ sang đó.

## Phân vai đã chốt
- **Chế độ phòng ban (18/12):** phiên này ("học Tiktok") là phiên chính, đóng vai trưởng phòng: anh thảo luận ở đây, em giao từng khâu cho phiên phụ rồi nhận báo cáo về. Mỗi truyện mỗi khâu một phiên mới `KT · T01 · <Phòng>`, nhãn `kt`, xong khâu thì lưu trữ; Dàn trang và Số liệu chạy sonnet mức suy nghĩ thấp. Quy chế, phiếu giao việc, thẻ 10 phòng: `kenh-truyen/phong_ban/`. Phiên chính id `session_01GDMCGKRymrzygexGQoJQXc`.
- **Claude Code:** ý tưởng, kịch bản, mô tả ảnh, viết công cụ xuất bộ ảnh, chạy công cụ.
- **Gemini API** (Claude Code điều khiển): tạo ảnh nhân vật mẫu và ảnh từng slide. Dự phòng: anh tự dán mô tả vào ChatGPT.
- **Công cụ xuất do Claude Code viết:** chèn chữ, bong bóng thoại vào tranh, xuất 01.jpg…35.jpg để đăng ảnh lướt. Mấy truyện đầu đi qua Google Drive, em xuất. Khi khuôn ổn định thì chuyển sang chạy trên máy anh.
- **Anh:** góp ý tưởng thô, duyệt ở các điểm kiểm tra, chọn nhạc trong TikTok khi đăng, ghi số liệu.
- **Không** dùng Google Flow hay làm hoạt ảnh. Chỉ ảnh tĩnh.
- **Chưa làm video** (anh dặn 18/12). Phép thử video chỉ làm khi anh bảo, sớm nhất sau 5 bài kênh Nhật.

## Gemini API
- Key lưu trong **Network secrets** của môi trường cloud "Mặc định": host `generativelanguage.googleapis.com`, header `x-goog-api-key`. Proxy tự gắn key. Code gửi giá trị giả `proxy-injected`.
- **Không bao giờ** ghi key thật vào file, commit hay chat. Nếu anh dán key vào chat: không dùng lâu dài, khuyên xóa và tạo key mới cất vào Network secrets.
- Mô hình ảnh đề xuất: `gemini-3.1-flash-image` (khung 9:16). Có thêm `gemini-3-pro-image`.
- Ngày 14/12/2026: key hoạt động nhưng project đang ở Free Tier, hạn mức ảnh = 0. Cần bật thanh toán (anh hẹn làm ngày 15/12).

## Trạng thái (cập nhật 18/12/2026)
- [x] Học 34 kênh, 1.591 video
- [x] Chốt flow 7 bước và phân vai
- [x] Lưu key Gemini vào Network secrets
- [x] Học 3 kênh manga Nhật (33 video), áp 9 thay đổi vào flow: cột `loai`, `may_quay`, `anh`; mở lạnh; thẻ chữ; dùng lại/cắt ảnh (17/12)
- [x] Học 17 kênh manga Nhật (160 video). Anh duyệt, đã áp 7 thay đổi vào flow: 90% slide tĩnh 3 giây, `canh_trong`, `hoi_tuong`, 3 vai thẻ chữ, 5 điểm cốt truyện, chửi lý lẽ, chú thích khi đăng (18/12)
- [x] Học sâu 6 kênh slide Việt: cả 6 đăng ảnh lướt, truyện trọn 1 bài, ~30 chữ/ảnh. anh duyệt, đã viết lại flow, skill, nguyên tắc: ảnh lướt, truyện trọn, thêm bước dàn ý 2a (18/12)
- [x] 9 đề xuất khuôn kênh Nhật + flow 2 nhánh: anh duyệt, đã áp vào flow, skill, nguyên tắc (18/12)
- [x] Viết công cụ xuất song ngữ `tools/xuat_anh.py`, chạy thử tranh giả (18/12). Chờ anh duyệt khuôn qua ảnh mẫu
- [x] Anh chốt: ảnh lướt không giọng là định dạng chính; thử video sau 5 bài kênh Nhật. Công cụ có thêm vệt tập trung (`hieu_ung`) và bản duyệt Nhật kèm dịch Việt (18/12)
- [x] Khuôn Nhật v2 (anh duyệt 18/12, đối chiếu ponko/youichi/honda/tamako): chữ to, bong bóng mập, 4 kiểu bong bóng (thường/gai/đen/ý nghĩ), cột `am_thanh`, `tu_khoa_do`, ảnh bìa viền màu kênh, thẻ cuối mời theo dõi, đóng dấu @kênh, phông kana kiểu truyện tranh, 14–22 ảnh. Giữ khung tràn 4:5
- [x] Anh chốt nét vẽ (18/12): kênh Nhật anime ấm như video mẫu, kênh Việt giữ bút chì (thử 2 kiểu khi mở kênh Việt). Đã ghi STYLE vào skill, bật nhãn AI khi đăng
- [x] Video mẫu `demo-30s.mp4`: anh làm trên **web Muse (Meta)**, em không điều khiển được web. Prompt anh gửi 18/12, lưu ở `kenh-truyen/docs/prompt-demo-muse.md`: Muse chỉ vẽ 4 tranh, chuyển động là ffmpeg (zoom, thở, rung). Đã thay STYLE kênh Nhật theo prompt này, giữ mặt bằng tranh gốc làm tham chiếu. Chạy thử flow đầu ở chế độ Muse: phòng soạn phiếu vẽ, anh vẽ trên Muse
- [ ] Học đợt mới kênh Nhật cho đa dạng nội dung (18/12): CHỜ ANH GỬI TÊN KÊNH. Chủ đề: ママ友, công sở, hàng xóm, trường học, ngoại tình, gia tài, chăm bố mẹ, khách quá quắt, cảm động, trinh thám, tội phạm, siêu nhiên. Công cụ tự lấy danh sách bài + tải ảnh lướt (yt-dlp, `kenh-truyen/tools/hoc/pm.py`, `hoso.py`; dữ liệu 4.285 bài ở `kenh-truyen/du_lieu_hoc/`); TikTok search không dùng được từ cloud
- [ ] Anh bật thanh toán Gemini (17/12: Gemini báo 402, hết tiền trả trước)
- [ ] Anh tạo kho GitHub `kenh-truyen`
- [x] Tên kênh Nhật (anh chốt 18/12): **お茶の間劇場**, handle đề xuất `@ochanoma_gekijo` (còn trống lúc kiểm tra 18/12; anh đăng ký sớm), màu kênh `#C83E3A`. Chạy xuất: `--kenh "@ochanoma_gekijo" --mau-kenh "#C83E3A"`
- [x] Anh chốt bước 0 (18/12): kiểu tuyển tập, mỗi truyện một dàn vai riêng (`dan_vai.md` ở bước 2a, vẽ ảnh mẫu ở bước 4a); bước 0 chỉ làm 5 khuôn vai + bộ thử nét; người kể 私; không giọng đọc
- [x] Thử Muse (18/12): anh vẽ lại 4 panel video mẫu ở 4:5. Muse có khung 4:5, giữ mặt rất tốt. Đã bỏ câu "chừa khoảng trống" (gây mảng trống 40%). **Anh chốt tông ấm** như video mẫu. Tải ảnh lên Drive qua kết nối: chạy được (4 panel ở `truyen_01/ja/nhan_vat/`)
- [x] Bước 0: hồ sơ kênh お茶の間劇場 (`ho_so_kenh/`), **anh duyệt 18/12**. Bộ thử nét 7 tranh còn lại vẽ khi cần
- [ ] **Truyện 01 = Y01 「嫁の登記簿」 (anh chọn 18/12)**, chạy thử flow hoàn chỉnh chế độ Muse. Theo dõi ở `kenh-truyen/kich_ban/truyen_01/phieu.md`
- [ ] Viết công cụ bước 3–4 (ghép mô tả, gọi Gemini)
- [ ] Truyện 1: dàn ý → kịch bản → ảnh → đăng thử
