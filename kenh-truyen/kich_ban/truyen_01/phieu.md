# Phiếu truyện 01 (chạy thử flow hoàn chỉnh, chế độ Muse)

## Giao: Ý tưởng · 18/12
- Việc: đề xuất 10 ý cho truyện đầu tiên kênh お茶の間劇場, xếp hạng 3 ý nên làm trước. Truyện đầu cần: dễ hiểu ngay từ ảnh 1, cảm xúc mạnh (bị coi thường → lật ngược), ít bối cảnh (≤ 4 nơi, để vẽ ít tranh), dàn vai ≤ 4 người.
- Đầu vào: `y_tuong/chu_de.md`, `y_tuong/mo_tip.md`, `y_tuong/chu_de_top.json`, `phong_ban/y_tuong.md`.
- Đầu ra cần có: `y_tuong/kho_y_tuong.csv` (10 dòng), mục "Top 3" ghi vào phiếu này: mỗi ý 3 dòng tiếng Việt + câu mở ảnh 1 bằng tiếng Nhật kèm dịch.
- Lưu ý của anh: chủ đề đa dạng, mỗi chủ đề tách riêng. Có thể xét mô-típ video mẫu (con dâu bị khinh hóa ra là giám đốc) nhưng không bắt buộc.

## Ý tưởng · 18/12 · XONG
- Xét đầu vào: kênh Nhật (お茶の間劇場); kho chưa có file, không trùng. Chỉ số chủ đề lấy từ `chu_de.md`.
- Đã làm: 10 ý, 10 chủ đề khác nhau, đều ≤ 4 vai, ≤ 3 nơi, bị khinh → lật. Có cột `chu_de`, `chi_so_chu_de`, `cau_mo_vi`.
- Đầu ra: `y_tuong/kho_y_tuong.csv`
- Ghi chú cho phòng sau: tên người/số tiền là gợi ý, Dàn ý có thể đổi. Chưa dùng Y05 cho đợt đầu vì ít kịch tính ác.

### Top 3 (xếp hạng cho truyện 01)
**1. Y02 保護者会の裏の顔** (trường học, chỉ số 3,37 cao nhất)
- Mẹ đơn thân bị cô giáo nhà trẻ hai mặt chê con trước phụ huynh; bé Ren ghi âm lại.
- Viện trưởng nghe ghi âm, cô giáo mất việc; nạn nhân là mẹ và trẻ con, đồ vật rõ (máy ghi âm).
- Câu mở ảnh 1: 「お宅の子、うちの園に向いてませんね」 = "Con chị không hợp trường này."

**2. Y01 嫁の登記簿** (mô-típ video mẫu anh đã duyệt; mẹ chồng 1,09)
- Mẹ chồng khinh con dâu "công ty là của con trai tôi"; tờ đăng ký ghi cô là đại diện.
- Lật cực gọn, một đồ vật, 3 nơi; dễ dịch sang kênh Việt.
- Câu mở ảnh 1: 「この会社は息子のものよ。あなたは出ていきなさい」 = "Công ty là của con trai tôi. Cô cút đi."

**3. Y03 ママ友ランチの除け者** (mẹ bỉm, chỉ số 1,94)
- Mẹ Aya bị nhóm mẹ bỉm loại vì ăn mặc; hóa ra cô là chủ trung tâm cả nhóm xin vào.
- Chủ đề khác Y02 nên giữ đa dạng nếu làm 2 truyện đầu.
- Câu mở ảnh 1: 「その服、何年着てるの？」 = "Áo đó mặc mấy năm rồi?"

- Câu hỏi cho anh: truyện đầu chọn Y02 (số liệu cao) hay Y01 (video mẫu anh thích)?
