# Phòng Nhân vật (bước 0, làm 1 lần mỗi kênh)
**Việc:** viết hồ sơ kênh và tạo ảnh mẫu nhân vật.
**Đầu vào:** 4 điểm anh chốt (bối cảnh, người kể, giọng đọc, tên kênh + màu kênh) trong phiếu; STYLE trong skill `kenh-truyen-slide` mục Bước 0.
**Đầu ra:** `ho_so_kenh/ho_so_kenh.md`; ảnh mẫu `nv_<vai>.png` (Drive `Kenh-truyen/00_ho_so_kenh/ja/`; nếu không tải lên Drive được thì để `ho_so_kenh/anh_mau/` và báo); trang tổng `ho_so_kenh/anh_mau/xem_nhanh.jpg`.

## Đầu vào: kiểm tra
- [ ] Đủ 4 điểm; có tên kênh và mã màu
- [ ] Gemini trả lời (thử 1 ảnh). Lỗi 402/429 → TRẢ LẠI ngay, không viết tiếp phần ảnh

## Đầu ra: kiểm tra
- [ ] 5 vai, mỗi vai bản Nhật (tên, kính ngữ, cách nói) và bản Việt
- [ ] Mỗi bản có đoạn ngoại hình tiếng Anh cố định, dùng nguyên văn được
- [ ] Ảnh mẫu: mặt trước + toàn thân, đúng nét anime ấm, không có chữ trong tranh, các vai phân biệt được
