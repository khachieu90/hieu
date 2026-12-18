# Quy chế phòng sản xuất (chốt 18/12/2026)

## Sơ đồ
```
                 ANH (duyệt 3 lần mỗi truyện)
                          ↕  chỉ nói chuyện ở đây
        PHIÊN CHÍNH "học Tiktok" = TRƯỞNG PHÒNG (điều phối)
   giao việc ↓ (create_session / send_message)   ↑ báo cáo (send_message)
 ┌──────────┬──────────┬────────┬────────┬──────────┬────────┬─────────┬────────┐
 Nghiên cứu  Nhân vật   Ý tưởng  Dàn ý    Kịch bản   Họa sĩ   Dàn trang  Số liệu
 (học kênh)  (bước 0)   (1)      (2a)     Nhật/Việt  (3+4)    (5)        (6)
                                          (2b)
                    Kiểm duyệt: soát độc lập sau Dàn ý, Kịch bản, Dàn trang
```

## Vai
- **Trưởng phòng (phiên chính):** thảo luận với anh, chốt quyết định, viết phiếu giao việc, mở phiên phụ, nhận báo cáo, đưa kết quả cho anh duyệt, chuyển sang phòng sau. Không tự làm việc của phòng, trừ việc nhỏ.
- **Phòng (phiên phụ):** chỉ làm đúng khâu của mình. Không hỏi anh trực tiếp; câu hỏi gửi về trưởng phòng.
- **Kiểm duyệt:** phòng độc lập, không viết lại, chỉ chấm ĐẠT / SỬA kèm danh sách lỗi cụ thể.

## 5 bước bắt buộc của mọi phòng
1. **Nhận:** đọc `CLAUDE.md`, thẻ phòng mình (`kenh-truyen/phong_ban/<phong>.md`), phiếu giao việc, rồi chỉ các file đầu vào ghi trong phiếu.
2. **Xét đầu vào:** chạy checklist "Đầu vào" trong thẻ phòng. Thiếu hoặc sai → dừng, báo `TRẢ LẠI` kèm lý do. Không tự đoán để làm tiếp.
3. **Làm:** theo đúng mục tương ứng trong `docs/flow.md` và skill `kenh-truyen-slide`.
4. **Tự soát đầu ra:** chạy checklist "Đầu ra". Lỗi thì tự sửa, tối đa 2 vòng.
5. **Giao:** ghi một dòng vào phiếu, commit và push, rồi gửi báo cáo về trưởng phòng.

## Phiếu giao việc (`phieu.md`)
Mỗi truyện một phiếu: `kenh-truyen/kich_ban/truyen_XX/phieu.md`. Việc không thuộc truyện (học kênh, hồ sơ kênh): `kenh-truyen/phong_ban/phieu/<ngay>_<phong>.md`.

Trưởng phòng ghi phần giao:
```
## Giao: <phòng> · <ngày>
- Việc: …
- Đầu vào: <đường dẫn file>
- Đầu ra cần có: <đường dẫn file>
- Lưu ý của anh: …
```
Phòng ghi phần nhận và giao:
```
## <phòng> · <ngày> · ĐẠT | TRẢ LẠI | XONG
- Xét đầu vào: …
- Đã làm: …
- Đầu ra: <đường dẫn file>
- Ghi chú cho phòng sau: …
- Câu hỏi cho anh: … (nếu có)
```

## Báo cáo về trưởng phòng
Gửi bằng `send_message` tới phiên chính `session_01GDMCGKRymrzygexGQoJQXc`, tối đa 10 dòng:
`[<phòng>] <truyện> · XONG | TRẢ LẠI` · file đầu ra · 3 điểm chính · câu hỏi cho anh (nếu có).
Không dán nguyên văn kịch bản vào tin nhắn; trưởng phòng tự đọc file.

## Điểm anh duyệt: 3 lần mỗi truyện (anh chốt 18/12, làm gọn)
| Lần | Anh làm |
|---|---|
| 1. Sau Ý tưởng | Chọn 1 ý trong top 3 |
| 2. Sau Kịch bản (+ Kiểm duyệt) | Đọc cột `vi` + xem ảnh duyệt `xem_nhanh.jpg`. Dàn ý không đưa anh riêng nữa: Kiểm duyệt ĐẠT là đi tiếp |
| 3. Sau Dàn trang (+ Kiểm duyệt) | Lướt bộ ảnh cuối trước khi đăng |

Ngoài 3 lần này anh chỉ **vẽ trên Muse** theo trang phiếu vẽ rồi gửi ảnh.

**Việc nhỏ trưởng phòng tự quyết, không hỏi anh:** chỗ ngồi, bố cục, câu chữ nhỏ, tông từng tranh, cách đính kèm, lỗi Kiểm duyệt đã có đề xuất. Lấy đề xuất của Kiểm duyệt làm mặc định, ghi quyết định vào phiếu (`Trưởng phòng quyết: …`). Chỉ hỏi anh khi đổi cốt truyện, đổi định hướng kênh, tốn tiền, hoặc đăng/công khai. Câu hỏi của phòng thì gộp vào lần duyệt kế tiếp, không hỏi lẻ.
Nét vẽ và 5 khuôn vai của kênh: anh đã duyệt 1 lần ở bước 0 (18/12).

## Chế độ Muse (anh chốt 18/12, chạy thử flow đầu)
- Tranh vẽ bằng **web Muse (Meta)**, anh tự vẽ. Không gọi Gemini.
- Phòng Nhân vật và Họa sĩ không vẽ mà soạn **phiếu vẽ** `phieu_ve_*.md`: mỗi tranh một khối có tên file (`t01.png`), đoạn prompt tiếng Anh dán nguyên vào Muse, **đúng 1 ảnh** tham chiếu cần đính kèm (anh chốt 18/12: không dùng nhiều ảnh), khung 4:5 dọc. Truyện có nhân vật chưa có trong tranh gốc: vẽ trước 1 **tranh neo** có đủ cả dàn vai (tả kỹ bằng chữ), các tranh sau đính kèm tranh neo. Không vẽ ảnh mẫu nhân vật riêng.
- **Trang phiếu vẽ có nút Chép** (anh dùng trên điện thoại): https://claude.ai/artifact/9dvE9uC6VNc7UdVcJax8s3. Mỗi phiếu vẽ mới: trưởng phòng chạy `python3 kenh-truyen/tools/phieu_ve_html.py kenh-truyen/trang/phieu_ve_muse.html --anh kenh-truyen/kich_ban/truyen_XX/tranh_goc "<tên tab>=<phiếu 1>" "<tên tab>=<phiếu 2>" …` (liệt kê mọi phiếu còn dùng, phiếu mới nhất để cuối) rồi cập nhật đúng trang đó bằng Artifact với `url` của trang (giữ link), kèm `files` cho từng dòng `tai len: anh/<tên>` công cụ in ra, để ảnh đính kèm hiện ngay trong thẻ có nút Lưu ảnh. Phòng soạn phiếu phải giữ đúng khuôn khối `### tên.png (mô tả)` / `Đính kèm:` / `Prompt:` / `Ghi chú tiếng Việt:` để công cụ đọc được.
- Anh vẽ, tải về, đặt đúng tên, đưa lên thư mục Drive (ID ở `phong_ban/drive.md`) hoặc gửi thẳng vào phiên chính.
- Trưởng phòng tải tranh về, nén JPG, commit vào `kich_ban/truyen_XX/tranh/` rồi giao Dàn trang.

## Kỹ thuật
- Mọi phiên phụ làm trên kho `khachieu90/hieu`, nhánh `claude/tiktok-storytelling-analysis-94q8aq`. Trước khi push: `git pull --rebase`. Chỉ sửa file trong phần việc của mình.
- Key Gemini nằm trong Network secrets của môi trường, phiên phụ dùng chung. Không ghi key vào file.
- **Mỗi truyện một phiên mới cho mỗi phòng** (anh chốt 18/12). Góp ý sửa trong cùng truyện gửi vào phiên đó. Phiên không cần nhớ truyện cũ vì mọi thứ nằm trong file.
- **Tên phiên:** `KT · T01 · <Phòng>` (truyện 01). Việc theo đợt: `KT · Nghiên cứu · <ngày>`, `KT · Ý tưởng · <ngày>`, `KT · Nhân vật · ja`.
- **Nhãn:** `kt` + `truyen_01` (hoặc `nghien_cuu`, `y_tuong`, `nhan_vat`).
- **Đóng phiên:** phòng XONG và anh duyệt xong khâu đó → trưởng phòng lưu trữ (archive) phiên ngay. Cùng lúc chỉ để 1–2 phiên mở. Cần xem lại thì mở lại phiên đã lưu trữ.
- **Mô hình và mức suy nghĩ:**
  | Phòng | Mô hình | Mức suy nghĩ |
  |---|---|---|
  | Nhân vật, Dàn ý, Kịch bản, Kiểm duyệt | mạnh như phiên chính | mặc định |
  | Nghiên cứu, Ý tưởng, Họa sĩ | `sonnet` | mặc định |
  | Dàn trang, Số liệu | `sonnet` | `low` |
- Mỗi báo cáo kèm số token phiên đã dùng.
- Giữ nguyên các lời dặn trong `CLAUDE.md`: chưa làm video; không ghi "dựa trên chuyện có thật"; không lẫn việc FMCG hay trading.
