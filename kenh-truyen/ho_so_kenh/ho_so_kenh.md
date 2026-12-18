# Hồ sơ kênh Nhật: お茶の間劇場 (Nhà hát phòng khách)

Phòng Nhân vật soạn 18/12/2026 (bước 0, chế độ Muse). **Chờ anh duyệt** nét vẽ và 5 khuôn vai qua bộ thử nét (`phieu_ve_thu_net.md`).

## 1. Thẻ kênh
| Mục | Giá trị |
|---|---|
| Tên | **お茶の間劇場** (đọc: おちゃのまげきじょう · nghĩa: nhà hát phòng khách) |
| Handle | `@ochanoma_gekijo` |
| Màu kênh | `#C83E3A` (đỏ son): viền ảnh bìa, chữ đỏ, đồ vật then chốt |
| Kiểu | **Tuyển tập**: mỗi truyện một dàn vai riêng, không có nhân vật cố định xuyên kênh |
| Người kể | 私 (người trong cuộc, thường là khuôn "người bị oan") |
| Âm thanh | Không giọng đọc. Chỉ chữ + nhạc anh chọn khi đăng |
| Định dạng | Ảnh lướt 14–22 ảnh + thẻ cuối, khung 4:5 (1080×1350), mỗi bài một truyện trọn |
| Dòng cuối | ※この物語はフィクションです (Truyện này là hư cấu). Không bao giờ ghi "dựa trên chuyện có thật" |
| Nhãn AI | Bật khi đăng |


## 2. Định vị
**Sân khấu phòng khách:** mỗi bài là một vở kịch nhỏ diễn ra quanh bàn trà, gian bếp, phòng họp phụ huynh hay chỗ làm của một người phụ nữ Nhật bình thường. Người xem chính: **phụ nữ Nhật 30–50 tuổi**, đã quen manga truyện gia đình (ponko, tamako, youichi). Lời hứa với người xem: kẻ quá quắt bị lật mặt bằng lý lẽ và bằng chứng, người hiền được đền bù, xem xong thấy hả dạ (スカッと) hoặc ấm lòng.

17 chủ đề luân phiên (chi tiết, chỉ số view: `y_tuong/chu_de.md`). Ưu tiên ra mắt: **trường học – giáo viên** (chỉ số 3,37), **mẹ bỉm – hội phụ huynh ママ友** (1,94), cảm động, công sở. Còn lại: tình yêu, siêu nhiên, vợ chồng – ngoại tình, nơi công cộng, hàng xóm, khách quá quắt, trinh thám, kẻ ám ảnh, mẹ chồng, tiền bạc – gia tài, con cái – sinh nở, chăm bố mẹ, tội phạm.

## 3. STYLE (lấy từ prompt video mẫu anh làm trên Muse, `docs/prompt-demo-muse.md`)
Khuôn mọi prompt:
```
Color manga illustration panel, vertical 4:5. <cảnh: ai, làm gì, ở đâu, nét mặt, góc máy, ánh sáng>. Warm golden sunlight, rich warm wood tones, warm amber palette. Clean line art, soft cel shading, expressive faces, detailed background, no text, no speech bubbles, no watermark.
```
- **Tông ấm là nền (anh chốt 18/12, giống video mẫu):** mọi tranh có `warm golden sunlight, rich warm wood tones, warm amber palette`; trừ tranh `xung_dot`/`cao_trao` thay bằng câu của tông đó. Thử Muse 18/12 cho thấy bỏ câu này thì tranh nhạt, trắng kem hơn video mẫu.
- **Ánh sáng ghi theo cảnh**: `bright ... in the morning`, `warm evening light`, `dim night lamp`… và theo cột `tong_mau` (mục 5).
- **Giữ mặt nhân vật (cách anh đã làm video mẫu):** tranh gốc mô tả đầy đủ ngoại hình từng người (tuổi, tóc, kính, áo + màu). Mọi tranh sau đính kèm tranh gốc và mở đầu: `Using the first image as character reference, keep <các nhân vật>'s faces, hairstyles and outfits exactly the same. New color manga panel, vertical 4:5: ...`. Mẫu khối: `phong_ban/mau_phieu_ve.md`.
- **Không xin "chừa khoảng trống"** (thử 18/12: Muse vẽ hẳn một mảng trống 40% phía trên). Tranh tràn kín khung, bong bóng đặt đè lên tường/cửa sổ: `The illustration fills the entire frame edge to edge with the room visible behind the characters, no blank or empty areas, no borders; keep faces out of the top right corner.`
- Bối cảnh Nhật: マンション 2LDK hoặc nhà riêng nhỏ, sàn gỗ, rèm vải sáng, bàn trà thấp, bếp quầy đối diện (対面キッチン), cây xanh trong chậu, cửa kính ra ban công. Không logo, không nhãn hàng thật.

## 4. Năm khuôn vai
Khuôn vai **không phải nhân vật**: mỗi truyện tạo nhân vật mới (tên, tuổi, nghề khác) nhưng mặc "bộ quy tắc vẽ" của khuôn, để người xem lướt 1 giây là biết ai tốt ai xấu. Mỗi khuôn giữ **một màu nhận diện** riêng, không trùng nhau và không dùng đỏ son `#C83E3A` (đỏ son dành cho đồ vật then chốt).

| Khuôn | Mã | Màu nhận diện | Hình khối nhận ra ngay |
|---|---|---|---|
| Người bị oan (thường là 私) | `bi_oan` | Kem, cam đào ấm | Mắt tròn hiền, dáng hơi khép |
| Kẻ gây chuyện | `gay_chuyen` | Xanh coban lạnh + vàng kim trang sức | Mắt xếch sắc, son bóng, cười khẩy |
| Người đứng giữa né tránh | `dung_giua` | Xám chuột nhạt | Mắt lảng đi, vai rụt, giọt mồ hôi |
| Người có quyền | `co_quyen` | Tím mận sẫm | Đứng thẳng cứng, khoanh tay, nhìn xuống |
| Người phán xử | `phan_xu` | Xanh rêu sẫm, xanh navy | Bình thản, ánh mắt thẳng, dáng vững |

### 4.1 Người bị oan · 被害者 (`bi_oan`)
- **Động cơ thường gặp:** muốn giữ yên gia đình, bảo vệ con; nhịn vì nể; sợ bị coi là người gây chuyện. Bước ngoặt: khi đụng đến con hoặc tiền dành dụm, mới đứng lên dùng lý lẽ.
- **Cách nói (Nhật):** lịch sự です/ます với người trên và người ngoài; nghĩ trong đầu (bong bóng `:nghi`, nền tối) thì nói trống, thật.
  - 「申し訳ありません、でも…」 (Xin lỗi ạ, nhưng mà…)
  - 「それは、お約束と違いますよね？」 (Như vậy là khác với điều đã hứa, đúng không ạ?)
  - Nghĩ: 「…もう限界。」 (…Hết chịu nổi rồi.)
  - Lúc lật: 「証拠、ありますので。」 (Tôi có bằng chứng đấy ạ.)
- **Xưng hô (Việt):** xưng "tôi" khi kể; với mẹ chồng "con – mẹ"; với hàng xóm, phụ huynh khác "em/chị" hoặc "tôi – chị".
- **Quy tắc vẽ:**
```
soft round gentle eyes with slightly lowered brows, natural dark brown hair in a simple low ponytail or short bob, minimal makeup, plain warm-colored modest clothes (cream knit cardigan, peach or beige blouse), no jewelry except a thin wedding ring, slightly closed posture, warm cream and soft peach color accent
```

### 4.2 Kẻ gây chuyện · 加害者 (`gay_chuyen`)
- **Động cơ thường gặp:** sĩ diện, ghen tị, tham tiền, muốn đứng đầu nhóm, sợ bị lộ. Xấu có lý do, không xấu vô cớ. Hai mặt: ngoài ngọt (bong bóng trắng), trong độc (`noi_tam`, `:den`).
- **Cách nói (Nhật):** với người trên thì ngọt, kính ngữ giả; với nạn nhân thì trống không, mỉa mai, đuôi câu ～でしょ／～じゃない？／～わよね.
  - 「え〜？そんなの常識でしょ？」 (Hả~? Chuyện đó là lẽ thường mà?)
  - 「あんたの子に、お祝い？3千円で十分でしょ。」 (Quà mừng cho con cô á? 3 nghìn yên là đủ rồi.)
  - Mặt ngọt: 「さすがお義母さま〜！」 (Đúng là mẹ có khác~!)
  - Lúc bị lật: 「な、なによ…！」 (G-gì chứ…!)
- **Xưng hô (Việt):** gọi nạn nhân "cô", "mày", "con kia"; tự xưng "tao", "chị đây"; với người có quyền xưng ngọt "con", "em".
- **Quy tắc vẽ:**
```
sharp upturned narrow eyes with thin arched brows, glossy lipstick, a confident smirk, glamorous styled hair (wavy light-brown or sleek long hair), flashy fashionable clothes with a cold cobalt-blue accent, large gold earrings and a gold bracelet, an expensive-looking handbag without any logo, arms on hips or chin raised, cold cobalt-blue and gold color accent
```
  Nam: thay son môi và bông tai bằng `slicked-back hair, flashy tailored jacket with cobalt-blue shirt, gold watch`.

### 4.3 Người đứng giữa né tránh · 逃げる人 (`dung_giua`)
- **Động cơ thường gặp:** sợ va chạm, sợ mẹ hoặc sếp, ham yên thân; không ác nhưng im lặng là đồng lõa. Thường là chồng, đồng nghiệp, giáo viên chủ nhiệm.
- **Cách nói (Nhật):** nói trống với vợ, giọng xoa dịu, hay lảng; với người có quyền thì rụt rè です/ます.
  - 「まあまあ、親父なりに考えてるんだよ。」 (Thôi thôi, bố cũng có cái lý của bố mà.)
  - 「俺に言われても…」 (Em nói với anh thì anh biết làm sao…)
  - 「今日は疲れてるから、また今度な。」 (Hôm nay anh mệt, để hôm khác nhé.)
- **Xưng hô (Việt):** chồng – vợ "anh – em"; với mẹ "con – mẹ"; đồng nghiệp "tôi – chị".
- **Quy tắc vẽ:**
```
averted eyes looking sideways, awkward forced smile, a small sweat drop on the temple, slightly messy dark hair, slouching rounded shoulders, plain muted gray or dull navy clothes (gray sweater, loose shirt), often holding a smartphone or rubbing the back of his head, muted mouse-gray color accent
```

### 4.4 Người có quyền · 権力者 (`co_quyen`)
- **Động cơ thường gặp:** sợ mất vị trí, thiên vị con ruột hoặc người nịnh, coi lệ cũ là luật. Mẹ chồng, sếp, hiệu trưởng, trưởng hội phụ huynh, chủ nhà.
- **Cách nói (Nhật):** trống không, ra lệnh, đuôi ～なさい／～ですって？／～のよ; mẹ chồng kiểu cũ dùng ～ざます hoặc ～わ ít thôi để không thành hài.
  - 「嫁のくせに、口答えするつもり？」 (Làm dâu mà còn định cãi à?)
  - 「うちのやり方に従いなさい。」 (Theo cách của nhà này đi.)
  - 「この件は、私が決めます。」 (Việc này tôi quyết.)
- **Xưng hô (Việt):** mẹ chồng gọi con dâu "cô", "chị", tự xưng "tôi" (lạnh) hoặc "mẹ" (khi giả hiền); sếp "cô – tôi".
- **Quy tắc vẽ** (khớp mẹ chồng trong video mẫu: tóc bạc búi cao, kính gọng mảnh, cardigan tím đậm):
```
older person (50s to 60s), haughty stern eyes looking down, deep nasolabial lines, silver or gray-streaked hair kept severely neat (high bun for women, short combed hair for men), thin-framed glasses, rigid upright posture with arms crossed, dark formal clothes in deep plum purple (dark purple cardigan, or dark suit with plum tie), deep plum-purple color accent
```

### 4.5 Người phán xử · 裁く人 (`phan_xu`)
- **Động cơ thường gặp:** công bằng, đã quan sát từ lâu, có bằng chứng hoặc thẩm quyền cao hơn người có quyền. Bố chồng, chủ tịch, luật sư, ông bà, người lạ tốt bụng hóa ra là người quan trọng. Xuất hiện ở hồi 4 để chốt cú hả dạ.
- **Cách nói (Nhật):** điềm tĩnh, câu ngắn, kính ngữ chuẩn với người ngoài; với người nhà nói trống nhưng nặng.
  - 「話は、全部聞かせてもらいました。」 (Tôi đã nghe toàn bộ câu chuyện rồi.)
  - 「お前は、何を守ろうとしたんだ。」 (Con đã định bảo vệ cái gì vậy?)
  - 「この方に、謝りなさい。」 (Xin lỗi người này đi.)
- **Xưng hô (Việt):** bố chồng "bố – con"; luật sư, chủ tịch "tôi – bà/anh"; với nạn nhân ấm áp "con", "cô".
- **Quy tắc vẽ:**
```
calm composed face with a steady direct gaze, dignified relaxed posture with straight back, neat silver-gray or tidy dark hair, well-fitted simple clothes in deep moss green or navy (moss-green knit vest over white shirt, or navy suit), holding a document or folder when presenting evidence, deep moss-green and navy color accent
```

### Ghép khuôn vào nhân vật truyện
Nhân vật truyện = **quy tắc vẽ của khuôn** + **ngoại hình riêng** (tuổi, giới, kiểu tóc, nét riêng như nốt ruồi, kính). Phòng Dàn ý điền ở `dan_vai.md` theo mẫu `mau_dan_vai.md`. Hai nhân vật cùng khuôn trong một truyện: phân biệt bằng tuổi và kiểu tóc, giữ cùng màu nhận diện.

## 5. Ba tông màu + quy tắc đồ vật then chốt
Thêm câu tương ứng vào cuối prompt mỗi tranh, theo cột `tong_mau`:
| `tong_mau` | Dùng khi | Câu thêm vào prompt |
|---|---|---|
| `binh_thuong` | Đặt nền, yên ấm, kết ấm | `Warm golden sunlight through the windows, rich warm wood tones, warm amber palette, cozy atmosphere.` (ghi rõ giờ: morning / afternoon / evening) |
| `xung_dot` | Leo thang, mỉa mai, nội tâm bị đè | `Dimmer warm light, low amber glow with deeper warm shadows, muted warm palette, tense quiet atmosphere.` (18/12: bỏ tông xanh lạnh vì lệch màu cạnh tranh ấm) |
| `cao_trao` | Lật mặt, bằng chứng lộ, cú hả dạ | `Warm amber light with dramatic high contrast, strong warm rim light on the faces, deep warm shadows, intense moment.` |

- Hồi tưởng (`hoi_tuong = co`) và `noi_tam`: công cụ xuất phủ xám/tối, không cần ghi vào prompt.
- **Đồ vật then chốt (`do_vat_nhan`):** mỗi truyện một đồ vật hoặc con số giữ cảm xúc (phong bì mừng, sổ tiết kiệm, túi đồ lót cho con, chiếc nhẫn…). Đồ vật đó **là thứ duy nhất màu đỏ son** trong tranh: thêm `The [object] is the only vivid crimson-red (#C83E3A) object in the scene, everything else in muted tones.` Không nhân vật nào mặc đỏ son.

## 6. Bộ thử nét
Phiếu vẽ: `ho_so_kenh/phieu_ve_thu_net.md` (8 tranh: 1 tranh so với video mẫu + 5 khuôn vai + phòng khách + bếp). Anh vẽ trên Muse, đặt tên đúng, đưa lên Drive `Kenh-truyen/00_ho_so_kenh/ja/` (ID trong `phong_ban/drive.md`). Trưởng phòng ghép `xem_nhanh.jpg` để anh duyệt.

**Tiêu chí duyệt:** tranh `thu_00` so trực tiếp với video mẫu; che hết chữ, nhìn 5 tranh vai vẫn nói đúng ai bị oan, ai gây chuyện, ai né, ai có quyền, ai phán xử; nét manga màu như video mẫu; không chữ trong tranh; khung dọc 4:5.
