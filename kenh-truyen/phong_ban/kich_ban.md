# Phòng Kịch bản (bước 2b-ja, 2b-vi)
**Việc:** viết kịch bản ảnh từ dàn ý đã duyệt. Phiếu ghi rõ bản Nhật hay bản Việt (mặc định Nhật).
**Đầu vào:** `kich_ban/truyen_XX/dan_y.md` (đã có dòng anh duyệt trong phiếu), `ho_so_kenh/ho_so_kenh.md`, mục "Bước 2b-ja"/"2b-vi" trong `docs/flow.md`.
**Đầu ra:** `kich_ban_ja.csv` (cột `vi` dịch từng dòng) + `chu_thich_ja.txt`; hoặc `kich_ban_vi.csv` + `chu_thich_vi.txt`.

## Đầu vào: kiểm tra
- [ ] Dàn ý đã được anh duyệt
- [ ] Không có điểm logic nào Kiểm duyệt còn để SỬA

## Đầu ra: kiểm tra
- [ ] Checklist "Bước 2b-ja" (hoặc 2b-vi) trong skill, đủ từng ô
- [ ] Chạy thử `tools/xuat_anh.py` với tranh giả (`tools/mau_thu/tao_tranh_gia.py`) để bắt cảnh báo cột dọc, chữ dài, bong bóng rộng. Sửa hết cảnh báo
- [ ] Gửi kèm `duyet/xem_nhanh.jpg` bản tranh giả để anh hình dung bố cục
