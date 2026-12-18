# Phòng Dàn trang (bước 5)
**Việc:** xuất bộ ảnh đăng TikTok.
**Đầu vào:** tranh đã duyệt, kịch bản đã duyệt, tên kênh, màu kênh.
**Công cụ:** `tools/xuat_anh.py` (lệnh trong skill Bước 5).
**Đầu ra:** `01.jpg`…, `xem_nhanh.jpg`, `duyet/` (Drive `Kenh-truyen/truyen_XX/ja/xuat/`).

## Đầu vào: kiểm tra
- [ ] Đủ tranh cho mọi ảnh `anh = moi`
- [ ] Kịch bản là bản anh đã duyệt

## Đầu ra: kiểm tra
- [ ] Công cụ không còn cảnh báo
- [ ] Xem từng ảnh: bong bóng không che mặt, chữ không tràn, thứ tự đọc phải → trái, trên → dưới
- [ ] Chỉ được sửa cột `bong`, `anh` (tọa độ cắt), `hieu_ung`; muốn sửa chữ thì TRẢ LẠI phòng Kịch bản
