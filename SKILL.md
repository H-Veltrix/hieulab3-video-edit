---
name: hieulab3-video-edit
description: Dựng video dọc 9:16 kiểu @hieulab3 từ clip mặt nói tiếng Việt (TikTok/Reels) — cắt im lặng và câu thừa, chữ font iPhone nhỏ gọn có thanh vàng và hộp vàng (Mẫu 1), khung mặt tách nền góc trái, cảnh giao diện có thao tác bấm, khung tin nhắn, phóng to kiểu kính lúp vào bình luận thật và che tên theo từng khung. Dùng khi người dùng gửi clip mặt nói, quay màn hình, video demo và muốn "edit video", "cắt ghép", "làm video TikTok" theo phong cách này. Chỉ chạy trên macOS.
---

# Dựng video @hieulab3

Bộ dựng bằng mã: ffmpeg + Chrome headless (vẽ chữ) + Apple Vision (tách mặt, đọc chữ). Mọi file nằm cạnh file này:
- `tools/vlib3.py` — bộ máy dựng. `tools/mau_video.py` — **mẫu cấu hình, bắt đầu từ đây**. `tools/v16cfg.py` — kiểu chữ iPhone (CSSN, `m1n`, `ctaN`, `chip`), Mẫu A máy tính, nền mờ.
- `tools/tach_mat.sh`, `tools/nghe_chu.sh`, `tools/kiem_tra.sh` — tách mặt, nghe chữ, kiểm tra + xem trước.
- `tools/ocr`, `tools/lupe`, `tools/lupe_plan.py` — kính lúp vào bình luận thật + che tên từng khung.
- `p18/ui.html` (8 cảnh giao diện có bấm), `tools/motion18.html` (khung tin nhắn A/B/C), `tools/mrender.py` (vẽ cảnh chuyển động thành khung PNG), `p18/insert5.py` (ghép khung vào base.mp4).
- `vi-du/` — 3 cấu hình video thật đã làm (kính lúp livestream, video demo BĐS, quay màn hình có che tên). Đọc để học cách đặt cảnh; không chạy được vì thiếu file gốc.
- `references/` — quy tắc chi tiết: `phong-cach.md`, `chon-canh.md`, `khung-tin-nhan.md`, `kinh-lup-binh-luan.md`, `huong-dan-goc.md`.

Lần đầu trên máy mới: `bash setup.sh` (cài ffmpeg, whisper-cpp, tải model, biên dịch công cụ Swift). Cần Google Chrome trong /Applications.

## Quy tắc không được phá
1. **Không bịa:** không thêm số liệu, tên, lời khen, kết quả mà người dùng không nói hoặc không có trong tư liệu. Câu chữ trên video lấy từ đúng lời nói. Chỗ chưa chắc (tên riêng, địa chỉ whisper nghe không rõ) thì hỏi.
2. **Che danh tính người khác:** tên, ảnh đại diện, số điện thoại của khách/người bình luận phải làm mờ, theo từng khung khi máy quay rung (xem `references/kinh-lup-binh-luan.md`). Kiểm tra lại bằng OCR trên khung đã dựng: phải còn 0 tên đọc được.
3. **Thật ghi là thật, dựng ghi là minh họa:** cảnh thật gắn chip xanh "✓ Ảnh thật / ✓ Live thật / ✓ Video do trang tạo"; cảnh dựng lại gắn "Minh họa". Tua nhanh thì ghi "đã tua nhanh". Mỗi lúc chỉ một nhãn ở một góc.
4. **Phong cách cố định** (`references/phong-cach.md`): font SF Pro độ rộng thường, chữ thường, nhỏ gọn (mở đầu 40 px + hộp vàng 52 px; chú thích 46 px; nhãn 25 px), thanh vàng #E8C547, không IN HOA, không font ép hẹp, không vùng đen (thay bằng nền mờ của chính video), không neon, không thẻ emoji trang trí, không sơ đồ chữ trên nền tối.
5. **2 giây đầu:** nói ngay, không chào; mặt hoặc kết quả thật + chữ to dễ đọc ở trên; kết quả trước, cách làm sau. Cắt hết im lặng, câu lặp, ngập ngừng. Lời lẽ đơn giản cho người 35+ (chủ shop, kinh doanh nhỏ).
6. **Có màn hình thật đang hiện bình luận/chat thì phóng to kiểu kính lúp vào chính màn hình đó**, không đặt thẻ trắng dựng lại đè lên.
7. Thử một kiểu hình mới: làm ảnh mẫu + clip ngắn cho người dùng duyệt trước khi dựng cả video.

## Quy trình
1. **Xem tư liệu:** ffprobe từng file (độ dài, khổ, xoay). Lấy lưới khung (`ffmpeg -vf fps=1/2,scale=270:-2,tile=6x4`) để biết nội dung quay màn hình/demo.
2. **Nghe chữ:** `tools/nghe_chu.sh <clip mặt> <thư mục>` → mốc từng chữ + chỗ im lặng. Viết lại lời theo câu.
3. **Chọn đoạn giữ:** bỏ chào hỏi, im lặng >0,3 s, câu nói hỏng, câu lặp; giữ câu có ý. Đoạn mở đầu có thể lấy câu mạnh nhất ở giữa video đưa lên. Sau khi cắt, nghe lại từng đoạn (whisper trên đoạn cắt) để chắc không cụt chữ.
4. **Chọn cảnh cho từng câu** theo `references/chon-canh.md`:
   - câu thường → mặt + chữ Mẫu 1 (đổi z 1.0 ↔ 1.08 mỗi khúc để có nhịp);
   - giải thích tính năng/quy trình → cảnh giao diện sáng có 1–3 thao tác bấm đúng chữ đang nói, nhãn "Minh họa";
   - nhắc tin nhắn/khách/bình luận/trả lời → khung tin nhắn A/B/C, không lặp cùng kiểu liền nhau (`references/khung-tin-nhan.md`);
   - có video thật/demo → cắt sang video đó (`demo(...)`), tua nhanh phần chờ;
   - bình luận thật trong bản quay → kính lúp (`references/kinh-lup-binh-luan.md`);
   - "đây là kết quả" → ảnh/video thật, số chỉ lấy từ ảnh thật;
   - cuối → kêu gọi "Comment “…” 👇" trong hộp vàng (`V.ctaN`).
5. **Tách mặt** (khi có cảnh khung mặt góc trái, tức `live=True`): `tools/tach_mat.sh <clip mặt> <WORK>/<TEN>_mat` → điền `n` vào `PIP`.
6. **Cấu hình:** chép `tools/mau_video.py` thành `tools/<ten>.py`, sửa 5 chỗ `### SỬA`. `segs` = đoạn tiếng giữ lại; `plan` = cảnh hình phủ kín đúng các đoạn đó; `cap(...)` = chữ.
7. **Dựng:** `python3 -I tools/<ten>.py all`. Sửa chữ thì `graphics` rồi `final`. Cảnh chuyển động (giao diện, khung tin nhắn): vẽ bằng `EXTRA='&s=<cảnh>' PAR=8 python3 tools/mrender.py <html> <thư mục khung> <danh sách giây>`, chép `base.mp4` → `base_goc.mp4`, ghép bằng `p18/insert5.py` (sửa danh sách `INS`), rồi `final`. Xem `references/huong-dan-goc.md` mục 3.
8. **Kiểm tra:** `tools/kiem_tra.sh <video.mp4>` → lưới 16 khung + bản xem trước 720p + độ to (đích −14 LUFS). Xem lưới: chữ không chồng nhau, không đè nhãn có sẵn trong video demo, không vùng đen, tên đã che.
9. **Giao:** gửi file + bản xem trước, kèm bảng theo từng giây: đoạn nào cắt, cảnh nào thêm, nguồn (thật hay minh họa), chữ gì. Liệt kê mọi chỗ chưa chắc.
10. **Kho video (chỉ máy có `~/Documents/Kho-Video-Cong-Cu/dua_vao_kho.py`):** hỏi "Đưa video này vào Kho video không?". Chỉ khi người dùng trả lời "Có" mới chạy script đó. Không sửa/xoá file trong Kho, không hứa giờ đăng.

## Mẹo kỹ thuật đã gặp
- Cảnh `demo` dùng video có sẵn chữ riêng: để `noface=True`, không đặt chú thích cạnh, phóng/canh (`z`, `cy`) sao cho không cắt chữ của video đó.
- Tên lớp CSS mới không được trùng lớp của bộ dựng (`.ok .hl .bx .t .a .b .line .tag .card`…) — trùng là vỡ bố cục.
- Che vùng cố định trên bản quay: chuỗi `split/crop/gblur/overlay` trong `pre` của `bgv` (xem `vi-du/vi_du_quay_man_hinh_giao_dich.py`). Máy quay xê dịch thì nới rộng hộp hoặc dùng OCR theo khung.
- Âm thanh lấy theo từng đoạn từ chính nguồn đó, chuẩn hoá −14 LUFS; `hits` thêm tiếng tách nhẹ ở chỗ đổi cảnh lớn.
- Video xuất mặc định vào `~/Movies/hieulab3-xuat` (đổi bằng biến `VIDEO_OUT`); thư mục làm việc `~/Movies/hieulab3-lam-viec` (biến `VIDEO_WORK`).
