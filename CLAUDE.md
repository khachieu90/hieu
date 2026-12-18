# Dự án: Kênh truyện TikTok dạng slide (bộ nhớ dự án)

Đọc file này trước tiên ở mọi phiên mới. Chỉ mở thêm file khác khi việc đang làm cần đến.

## Người dùng
- Gọi là "anh", trả lời bằng tiếng Việt, xưng "em".
- Dự án này **tách hẳn** khỏi công việc FMCG / nước đóng chai và việc trading XAUUSD của anh. Không trộn dữ liệu, công cụ, skill của các việc đó vào đây.
- Anh thích đi chắc: thiết kế xong flow mới làm, không vội. Luôn có điểm kiểm tra để anh duyệt.

## Mục tiêu
Lập một kênh TikTok mới kể truyện gia đình dạng **slide ảnh tĩnh**, nét **bút chì tô màu nhẹ**, chữ tiếng Việt trên nền giấy kem, **chỉ có chữ và nhạc, không giọng đọc**. Dựa trên kết quả học 34 kênh / 1.591 video (xem `kenh-truyen/docs/hoc-34-kenh.md`).

## Tài liệu và nơi lưu
| Thứ | Ở đâu |
|---|---|
| Flow chốt 7 bước | `kenh-truyen/docs/flow.md` |
| Nguyên tắc làm việc | `kenh-truyen/docs/nguyen-tac.md` |
| Tóm tắt kết quả học 34 kênh | `kenh-truyen/docs/hoc-34-kenh.md` |
| Học manga Nhật: panel tĩnh + máy quay | `kenh-truyen/docs/hoc-manga-may-quay.md` |
| Học 17 kênh manga Nhật + văn phong Nhật/Trung | `kenh-truyen/docs/hoc-manga-18-kenh.md` |
| Học sâu 6 kênh slide Việt: định dạng ảnh lướt | `kenh-truyen/docs/hoc-anh-luot.md` |
| Skill chạy flow | `.claude/skills/kenh-truyen-slide/SKILL.md` |
| Công cụ tạo ảnh Gemini | `kenh-truyen/tools/gemimg.py` |
| Hồ sơ kênh, ý tưởng, kịch bản, số liệu | `kenh-truyen/ho_so_kenh/`, `y_tuong/`, `kich_ban/`, `so_lieu/` |
| Ảnh và video | Google Drive, thư mục `Kenh-truyen/series_XX/tap_XX/anh` và `/video` |
| Báo cáo phân tích đầy đủ (Claude Doc) | https://claude.ai/artifact/2WzPvGR5moHCQUPhLm5ax9 (tab "Cẩm nang mở kênh mới", "10 kênh đợt 3", "Panel tĩnh + máy quay", "Manga Nhật 18 kênh", "Ảnh lướt 6 kênh Việt") |
| Video gốc 34 kênh | Drive folder `1JOMSI5UjrBY8f7H-mtF7wVHXZGdtOFm6` (+ `muc-luc-tong-hop.csv`) |

Hiện đang lưu trong kho `khachieu90/hieu`, nhánh `claude/tiktok-storytelling-analysis-94q8aq`. Khi anh tạo kho riêng `kenh-truyen`, chuyển toàn bộ sang đó.

## Phân vai đã chốt
- **Claude Code:** ý tưởng, kịch bản, mô tả ảnh, viết công cụ ghép video, chạy công cụ.
- **Gemini API** (Claude Code điều khiển): tạo ảnh nhân vật mẫu và ảnh từng slide. Dự phòng: anh tự dán mô tả vào ChatGPT.
- **Công cụ ghép do Claude Code viết:** ghép slide thành MP4. Mấy tập đầu đi qua Google Drive, em ghép. Khi khuôn ổn định thì chuyển sang chạy trên máy anh.
- **Anh:** góp ý tưởng thô, duyệt ở các điểm kiểm tra, chọn nhạc trong TikTok khi đăng, ghi số liệu.
- **Không** dùng Google Flow hay làm hoạt ảnh. Chỉ ảnh tĩnh.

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
- [x] Học sâu 6 kênh slide Việt: cả 6 đăng ảnh lướt, truyện trọn 1 bài, ~30 chữ/ảnh. 7 đề xuất sửa flow đợt 2 CHỜ DUYỆT (18/12)
- [ ] Anh bật thanh toán Gemini (17/12: Gemini báo 402, hết tiền trả trước)
- [ ] Anh tạo kho GitHub `kenh-truyen`
- [ ] Anh chốt 4 điểm bước 0: bối cảnh (a: tiệm ăn / món gia truyền, b: nhà chồng tiền bạc làm dâu, c: chia gia tài thử thách anh em), người kể "tôi", giọng đọc (đề xuất: không), tên kênh
- [ ] Bước 0: hồ sơ kênh và ảnh mẫu nhân vật
- [ ] Viết công cụ bước 3–5, chạy thử 5 slide
- [ ] Series 1, 5 tập
