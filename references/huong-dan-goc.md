# Bộ dựng video @hieulab3: cách làm và cách chọn cảnh

Lưu ngày 04/12/2026, sau khi làm xong video "Phòng Agent làm thay bạn" bản 2. Đây là bản đã đưa vào Kho, mã `2026-12-04_phong-agent-lam-thay-ban-v2-dang-bai-lam-anh-di-bi`.
Mục đích: các video sau tự chọn đúng cảnh để bổ sung, không phải dò lại từ đầu.

## 1. Cách chọn cảnh: nghe lời nói, chọn hình theo đúng ý câu đó

Mỗi câu nói được đối chiếu với bảng dưới. Chỉ thêm khi câu đó cần hình. Các đoạn khác giữ khung mặt và chữ Mẫu 1.

| Khi lời nói... | Thêm cảnh | Ghi chú |
|---|---|---|
| 2 giây đầu | Mặt bạn, chữ to gọn ở trên, kết quả trước | Ví dụ ảnh thật: bình luận kèm banner. Nói ngay, không chào. |
| Giải thích một tính năng hay quy trình ("tự đăng bài", "cài mỗi 2 giờ", "AI phân tích", "tự tìm bài") | **Cảnh giao diện** (`p18/ui.html`) | Màn hình Phòng Agent sáng, gọn, có 1–3 thao tác: bấm, gõ, bật tắt, chip đổi "✓ Xong", thông báo nhỏ. Mỗi lần bấm rơi đúng chữ bạn nói. Thao tác nhanh, mỗi bước 0,2–0,4 giây. Nhãn "Minh họa". |
| Nhắc tới khách nhắn, hỏi, comment, chốt đơn, agent trả lời | **Khung tin nhắn** (`tools/motion18.html`) | Kiểu A: bài hay chat có dấu "…" đang gõ, tô vàng ý chính. Kiểu B: thẻ bình luận hay tin nhắn bật lên. Kiểu C: 2 ảnh thật đặt cạnh nhau, khoanh đỏ, chip xanh. Không dùng một kiểu hai lần liền nhau. Nội dung lấy đúng lời bạn nói, tên chung "Khách hàng" hoặc "Bạn", nhãn "Minh họa". |
| Nói "đây là kết quả" | Ảnh chụp màn hình thật (kiểu C), hoặc cảnh giao diện dùng số liệu thật | Số chỉ lấy từ ảnh thật, không bịa số. |
| Có quay màn hình máy tính mà vẫn muốn giữ | Mẫu A | Cả màn hình ở trên, khung vàng chỉ chỗ thao tác, khung phóng to 1060×600 ở giữa. Phần trống là nền mờ, không để đen. |
| Có quay màn hình điện thoại mà vẫn muốn giữ | Đủ chiều ngang | Phần dưới là nền mờ của chính bản quay. |
| Kêu gọi comment ở cuối | Mặt bạn, câu "Comment: …" trong hộp vàng, kèm thẻ bình luận kiểu B hiện từng câu đúng lúc nói | |

**Tránh:** các kiểu bạn đã chê:
- vòng neon, hologram quanh người;
- thẻ trang trí emoji (đồng hồ 22:00, "Đồ ăn đêm");
- sơ đồ chữ trên nền đen hay tối;
- quay màn hình rối mắt để nguyên;
- chữ in hoa, ép hẹp, quá to;
- mảng đen trên hoặc dưới khung.

**Khi thử một kiểu hình mới:** làm ảnh mẫu trước, cộng một clip chuyển động ngắn cho bạn duyệt, rồi mới dựng.

## 2. Kiểu chữ
- Font iPhone: SF Pro (`/System/Library/Fonts/SFNS.ttf`), độ rộng thường, chữ thường, nhỏ gọn.
- Đoạn mở đầu: 40 px, hộp vàng 52 px.
- Chú thích cạnh mặt: nhãn vàng 25 px, 2 dòng 46 px (dòng 2 màu vàng), thanh vàng 6 px.
- Nhãn góc: "Phòng Agent · Miễn phí" ở trái trên. Bên phải trên là "Minh họa", "✓ Ảnh thật" hoặc "Giao diện minh hoạ".
- Tất cả nằm trong `CSSN` và các hàm `hookN`, `m1n`, `tagN`, `ctaN`, `chip` của `tools/v16cfg.py`.

## 3. Quy trình dựng (máy Mac này)
1. **Nghe chữ:** `whisper-cli -m ~/.cache/whisper.cpp/ggml-small.bin -l vi -mc 0`. Thêm `-ml 1 -sow -osrt` nếu cần mốc từng chữ.
2. **Tách mặt** (khung mặt đặt góc trái):
   - xuất khung hình clip mặt: `ffmpeg … -vf fps=30,scale=1080:1920 face_all/f%04d.png`, số khung bắt đầu bằng giây × 30 + 1;
   - tách nền: `tools/segment face_all mask_all` (dùng Apple Vision).
3. **Kế hoạch:** chép `tools/v16cfg.py` thành cấu hình mới, sửa các phần sau:
   - `SRC`: file gốc;
   - `segs`: đoạn giữ lại;
   - `plan`: từng cảnh. `ui()` là cảnh giao diện ghép sau, `ph()` là điện thoại, `pc()` là máy tính Mẫu A, `real()` là clip ảnh thật, `dict(kind='face')` là mặt;
   - `cap(...)`: chữ.
4. **Dựng nền:** `python3 -I tools/<cfg>.py all`, rồi chép `base.mp4` thành `base_goc.mp4`.
5. **Vẽ cảnh chuyển động:** `EXTRA='&s=<cảnh>' PAR=8 python3 tools/mrender.py <html> <thư mục> <danh sách giây>`. Cảnh mới thì viết thêm vào `p18/ui.html` hoặc `tools/motion18.html`; xem thử bằng `#t=..&s=..&mock=1`.
6. **Ghép:** `p18/insert5.py`, sửa danh sách `INS` (cảnh số mấy, thư mục khung). Xong chạy `python3 -I tools/<cfg>.py final`.
7. **Kiểm tra:** lấy khoảng 16 khung ghép thành lưới để soát chữ, nhãn, chỗ bấm. Xuất bản xem trước 720p.
8. **Báo cáo theo từng giây:** thêm gì, bỏ gì, nguồn (ảnh thật hay minh họa). Sau đó hỏi "Đưa video này vào Kho video không?". Chỉ khi bạn trả lời "Có" mới chạy `../dua_vao_kho.py`.

`p18/build_ui.sh` là ví dụ chạy trọn bước 4–7 cho video "Phòng Agent làm thay bạn" v2. Video xuất ra `~/Movies/hieulab3-xuat`, đổi chỗ được bằng biến `VIDEO_OUT`.

## 4. Các file
- `tools/vlib3.py`: bộ dựng. Mỗi cảnh có thể đặt riêng cỡ, vị trí mặt (`ffs`, `ffx`, `ffy`) và lớp chuyển tối (`grad`).
- `tools/v16cfg.py`: cấu hình mẫu của video v2, có chữ font iPhone, Mẫu A, nền mờ.
- `p18/ui.html`: 8 cảnh giao diện có thao tác:
  1. bật tự động;
  2. kho video lên Reel;
  3. ra lệnh cho agent;
  4. ảnh mặt ra ảnh chế;
  5. cài đặt;
  6. lịch đăng;
  7. săn bài nhóm;
  8. kết quả bình luận.
- `tools/motion18.html`: khung tin nhắn kiểu A (cảnh 2), C (cảnh c), B (cảnh b), và cảnh ảnh mặt cũ (cảnh 1).
- `p3/assets2`: lớp chuyển tối đáy `grad_m1.png`, bản nhẹ `grad_light.png` (dùng dưới cảnh quay màn hình hay nền mờ), mặt nạ mặt.
- `p18/bg_blur.png`, `p18/Kblur.mp4`: nền mờ sáng. `p14/Knavy.mp4`: nền xanh than cho kiểu C.
- `p12/assets`: 6 ảnh góc mặt. `p18/assets/user_photo.png`: ảnh của bạn dùng làm kết quả ảnh chế. `p14/r05.png`, `r06.png`: 2 ảnh bình luận thật.
