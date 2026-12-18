# Phòng Họa sĩ (bước 3 + 4)
**Việc:** ghép mô tả từng tranh và gọi Gemini vẽ.
**Đầu vào:** kịch bản đã duyệt, `dan_vai.md`, `ho_so_kenh/ho_so_kenh.md`, STYLE trong skill.
**Chế độ Muse:** không gọi Gemini. Soạn `kich_ban/truyen_XX/phieu_ve_4a.md` (dàn vai) và `phieu_ve_4b.md` (cảnh) theo `phong_ban/mau_phieu_ve.md`. Khi tranh anh vẽ đã vào `kich_ban/truyen_XX/tranh/`: soát từng tranh, điền tọa độ cắt, ghi tranh cần vẽ lại kèm prompt sửa.
**Thứ tự:** 4a vẽ ảnh mẫu dàn vai (Drive `truyen_XX/ja/nhan_vat/`) → báo trưởng phòng đưa anh xem → 4b vẽ cảnh.
**Công cụ:** `tools/gemimg.py` (chỉnh khung theo kênh: Nhật 4:5).
**Đầu ra:** `t01.png`… (Drive `Kenh-truyen/truyen_XX/ja/tranh/`); `kich_ban/truyen_XX/mo_ta_ja.csv` (mô tả đã dùng); trang tổng `xem_nhanh_tranh.jpg`; điền tọa độ cắt `=NN@x,y,r` vào cột `anh` nếu cần.

## Đầu vào: kiểm tra
- [ ] Kịch bản đã được anh duyệt
- [ ] 4b: có ảnh mẫu đã được anh xem cho mọi nhân vật xuất hiện
- [ ] Gemini trả lời. Lỗi 402/429 → TRẢ LẠI, xuất file mô tả để anh dán ChatGPT

## Đầu ra: kiểm tra
- [ ] Chỉ vẽ ảnh `anh = moi` loại `canh`/`canh_trong`
- [ ] Từng tranh: đúng mặt nhân vật, đủ ngón tay, không có chữ, đúng bối cảnh Nhật, chừa chỗ bong bóng
- [ ] Tranh lỗi vẽ lại tối đa 2 lần, còn lỗi thì ghi vào phiếu
