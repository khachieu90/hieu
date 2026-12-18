# Nguyên tắc làm việc

## 1. Tiết kiệm token
1. **Token chỉ dùng cho việc cần sáng tạo:** ý tưởng (bước 1) và kịch bản (bước 2). Việc lặp lại (mô tả ảnh, tạo ảnh, xuất bộ ảnh, tính số liệu) viết code một lần rồi để code chạy.
2. **Mọi thứ lưu thành file.** Phiên mới đọc `CLAUDE.md` rồi chỉ mở đúng file cần. Không đọc lại doc dài, không xem lại video 34 kênh.
3. **Kịch bản là nguồn duy nhất.** Bước 3, 4, 5 đều đọc từ `kich_ban.csv`. Sửa chữ thì sửa file kịch bản rồi xuất lại, không vẽ lại tranh.
4. **Làm theo lô:** chuẩn hóa 10–20 ý tưởng một lần, viết dàn ý 3–5 truyện một lần, duyệt ảnh bằng một trang tổng.
5. **Mỗi phiên một việc rõ ràng.** Xong việc thì mở phiên mới thay vì kéo dài cuộc trò chuyện.
6. **Góp ý ngắn theo số slide:** "slide 7 đổi câu chốt, slide 12 vẽ lại".
7. Trả lời anh ngắn gọn, đi thẳng vào việc.

## 2. Chất lượng
1. Chưa qua điểm kiểm tra thì chưa sang bước sau. Anh duyệt 3 lần mỗi truyện: chọn ý tưởng, kịch bản (cột `vi` + ảnh duyệt), bộ ảnh cuối. Việc nhỏ trưởng phòng tự quyết, ghi vào phiếu (anh chốt 18/12).
2. Duyệt kịch bản **trước** khi tốn tiền tạo ảnh.
3. Không viết chữ tiếng Việt vào tranh. Chữ và bong bóng thoại luôn do code thêm ở bước xuất bộ ảnh.
4. Không dùng tên hay logo nhãn hàng thật.
5. Nói rõ cái gì có số liệu chứng minh, cái gì là gợi ý của em.

## 3. Bảo mật và tách bạch
1. Không ghi key, mật khẩu hay thông tin cá nhân của anh vào file, commit hay gửi ra dịch vụ ngoài.
2. Key API chỉ nằm trong Network secrets của môi trường cloud.
3. Dự án tách hẳn khỏi công việc FMCG và trading của anh.

## 4. Công thức nội dung (chi tiết ở `flow.md`, `hoc-anh-luot.md`, `hoc-34-kenh.md`)
1. Mỗi bài là một truyện trọn, 25–35 ảnh lướt. Logic xuyên suốt, không rời rạc: dàn ý được duyệt trước khi viết từng ảnh.
2. Có người bị thiệt, có con số tiền cụ thể ngay từ ảnh 1.
3. Ảnh 1 là một câu kể gây sốc, khoảng 28 chữ: tuổi hoặc con số + biến cố sốc hoặc so sánh bất công. Không mở bằng bối cảnh bình thường hay đạo lý.
4. Đúng–sai phải rõ, nạn nhân phải yếu thế. Đây là điều quyết định view lớn nhất.
5. Nhân vật có động cơ; con số và thời gian khớp từ đầu đến cuối; chi tiết gài phải được gặt; không có trùng hợp cứu nguy.
6. Mỗi ảnh có 20–35 chữ lời kể, thoại đặt trong bong bóng. Một ảnh chỉ một tranh.
7. Kết khép lại, có dư âm. Truyện nổ thì viết ngoại truyện, không cắt truyện thành nhiều phần.
8. Mỗi tranh tạo ra dùng được nhiều ảnh: cận cảnh cắt từ toàn cảnh, cảnh trống dùng lại nhiều truyện.
9. Không xen bài bán hàng, video tổng hợp hay nội dung ngoài chủ đề.
10. Không bỏ cuộc trước khi thử ít nhất hai định dạng.

## 5. Hai thị trường Nhật – Việt
1. Hai tài khoản riêng, mỗi tài khoản một thứ tiếng. Không trộn tiếng Nhật và tiếng Việt trong một tài khoản.
2. Bản địa hóa chứ không dịch từng chữ: tên, xưng hô, phong tục, nhà cửa, tiền theo ý nghĩa xã hội.
3. Mọi chữ tiếng Nhật đều kèm bản dịch tiếng Việt để anh duyệt.
4. Truyện hư cấu ghi rõ "※この物語はフィクションです". Không bao giờ ghi "dựa trên chuyện có thật".
5. Kênh Nhật ra trước. Kênh Việt dùng lại dàn ý của các truyện Nhật mạnh nhất.
6. Nét vẽ riêng mỗi kênh: Nhật anime ấm, Việt bút chì tô màu nhẹ (anh chốt 18/12).
7. Tranh do AI vẽ: khi đăng bật nhãn "Nội dung do AI tạo" của TikTok. 5 bài đầu kênh Nhật theo dõi bình luận chê tranh AI ("AI絵") và báo anh.
