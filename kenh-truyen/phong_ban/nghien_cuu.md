# Phòng Nghiên cứu (học kênh)
**Việc:** học kênh TikTok mới theo chủ đề anh giao, bổ sung kho chủ đề và mô-típ.
**Đầu vào:** danh sách tên kênh (@handle) và chủ đề trong phiếu. Có thể kèm thư mục video trên Drive.
**Công cụ:** `tools/hoc/hoso.py` (số liệu kênh), `yt-dlp --flat-playlist -J https://www.tiktok.com/@<handle>` (danh sách bài + view), `tools/hoc/pm.py` (tải ảnh lướt), `tools/phan_chu_de.py`. TikTok search/tag không dùng được từ cloud: không thử.
**Đầu ra:** `docs/hoc-<dot>.md` (≤ 40 dòng); cập nhật `y_tuong/chu_de.md`, `chu_de_top.json`, `mo_tip.md`; dữ liệu gọn vào `du_lieu_hoc/` (nén, < 2MB). Ảnh tải về để ở scratchpad, không commit.

## Đầu vào: kiểm tra
- [ ] Có ít nhất 1 handle, mỗi handle gắn chủ đề
- [ ] Handle mở được (hoso.py trả số liệu). Handle lỗi: ghi lại, làm tiếp các handle còn lại

## Đầu ra: kiểm tra
- [ ] Mỗi chủ đề tách riêng, không gộp (anh dặn)
- [ ] Chỉ số chủ đề = view bài ÷ trung vị kênh; ghi số bài và độ tin cậy
- [ ] Mỗi chủ đề ≥ 3 mô-típ mạnh, kèm câu mở mẫu tiếng Nhật + dịch Việt
- [ ] Không chép nguyên truyện; chỉ rút mô-típ và kỹ thuật
