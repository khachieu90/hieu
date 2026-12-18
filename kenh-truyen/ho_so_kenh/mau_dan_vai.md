# Mẫu dàn vai truyện (`kich_ban/truyen_XX/dan_vai.md`)

Phòng Dàn ý chép mẫu này vào thư mục truyện ở bước 2a và điền. Phòng Họa sĩ dùng ở bước 4a (ảnh mẫu nhân vật) và 4b (mọi cảnh có nhân vật đó).

## Quy tắc điền
- Mỗi truyện 3–5 nhân vật có mặt trong tranh. Ít nhất 1 `bi_oan` và 1 kẻ xấu: kẻ xấu có thể mang khuôn `gay_chuyen` hoặc `co_quyen` (mẹ chồng, sếp vừa có quyền vừa gây chuyện; anh duyệt 18/12), ghi rõ ở cột ghi chú.
- Tên Nhật phổ thông, 2–3 âm tiết, không trùng tên nhân vật truyện trước (soát `kich_ban/*/dan_vai.md`). Kẻ xấu có thể có biệt danh trong truyện (ズル子, 自慢ママ…) kèm nghĩa tiếng Việt.
- **Ngoại hình cố định** = câu quy tắc vẽ của khuôn (chép nguyên từ `ho_so_kenh/ho_so_kenh.md` mục 4) + phần riêng của nhân vật. Viết một đoạn tiếng Anh liền, **dùng nguyên văn mọi lần vẽ**, không sửa lẻ từng tranh.
- Phần riêng phải đủ để phân biệt: tuổi, giới, chiều cao/dáng, kiểu và màu tóc, một nét riêng (kính, nốt ruồi, tạp dề, đồng phục công ty…).
- Không ai mặc đỏ son: màu đó để cho đồ vật then chốt.
- Tên file ảnh mẫu: `nv_<ten_romaji>.png` (ví dụ `nv_yumi.png`).

## Bảng dàn vai
| Mã | Tên (Nhật · đọc · Việt) | Tuổi | Nghề / vị trí | Quan hệ với 私 | Khuôn vai | Xưng hô (Nhật → Việt) |
|---|---|---|---|---|---|---|
| `yumi` | 由美 · ゆみ · Yumi | 34 | Nội trợ, làm thêm siêu thị | 私 | `bi_oan` | 私 → tôi |
| `…` | | | | | | |

## Động cơ (một dòng mỗi người)
- `yumi`: muốn… / sợ… / vì sao hành động như vậy.

## Ngoại hình cố định (tiếng Anh, dán nguyên vào prompt)
```
yumi: [quy tắc vẽ khuôn bi_oan] + a 34-year-old Japanese woman, slim average height, shoulder-length dark brown hair in a low ponytail, small mole under her left eye, often wears a beige apron
```
```
<ma>: <quy tắc vẽ khuôn> + <phần riêng>
```

## Đồ vật then chốt của truyện
- Đồ vật: … (tiếng Anh cho prompt: `…`). Xuất hiện ở ảnh: …, gặt ở ảnh: …

## Mẫu prompt ảnh mẫu nhân vật (bước 4a)
Tranh gốc của truyện = tranh đầu tiên có đủ các nhân vật chính, viết theo khuôn "Panel 1" trong `docs/prompt-demo-muse.md`: mô tả đầy đủ ngoại hình từng người, không có câu "Using the first image". Mọi tranh cảnh sau (4b) đính kèm tranh gốc và mở đầu bằng `Using the first image as character reference, keep <tên>'s faces, hairstyles and outfits exactly the same. New color manga panel, vertical 4:5: ...` (mẫu ở `phong_ban/mau_phieu_ve.md`).

Ảnh mẫu từng người (nếu cần cho anh xem trước):
```
Color manga illustration panel, vertical 4:5. Character reference sheet of one character: on the left a head-and-shoulders portrait facing the viewer, on the right the same character standing in full body facing the viewer, plain soft beige background, bright soft lighting. <Ngoại hình cố định>. Clean line art, soft cel shading, expressive faces, no text, no speech bubbles, no watermark.
```
