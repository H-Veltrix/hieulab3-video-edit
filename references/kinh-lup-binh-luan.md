# Kính lúp vào bình luận/chat thật + che tên theo từng khung

Người dùng chốt: khi bản quay đã có bình luận thật (livestream, chat), **phóng to vào chính màn hình đó** như kính lúp (~2×, vào/ra mượt), viền vàng câu quan trọng, câu trả lời bằng giọng nói hiện thành chữ Mẫu 1 ở trên. Không đặt thẻ trắng dựng lại đè lên. Che tên + ảnh đại diện từng khung.

## Các bước
1. Cắt đoạn cần dùng và xuất khung gốc (giữ độ phân giải gốc, ví dụ 1440×2560):
   `ffmpeg -ss <a> -t <dài> -i live.mov -vf fps=30 khung/f%04d.png`
2. Đọc chữ mọi khung: `tools/ocr khung ocr.json` → `{file: [[chữ, x, y, w, h], …]}`.
3. Mở ocr.json, tìm tên người bình luận hiện trong cột chat → viết biểu thức `--ten` (không dấu, chữ thường, ví dụ `'vong|quoc'`).
4. Lập kế hoạch: `python3 tools/lupe_plan.py ocr.json --ten '<regex>' --cua-so 9.0-14.4,29.0-35.4 --to-vang 29.3-35.6 --khung 1440x2560`
   - Khung nào OCR đọc thiếu tên (máy rung, nhoè) thì nội suy hộp tên từ 2 khung đủ gần nhất trong ±8 khung.
   - Hộp che tên `[x−12, y−6, w+24, min(h,40)+8]`, ảnh đại diện `[x−112, y−38, 104, 112]`.
5. Dựng khung: `tools/lupe khung lupe_plan.json ra` (làm mờ → cắt/phóng → viền vàng), rồi ghép thành video:
   `ffmpeg -framerate 30 -i ra/f%04d.png -i live.mov(đoạn tiếng tương ứng) … Lz.mp4` và dùng Lz.mp4 làm một nguồn trong cấu hình (xem `vi-du/vi_du_kinh_lup_livestream.py`).
6. **Kiểm tra bắt buộc:** `tools/ocr ra ocr_ra.json` rồi `python3 tools/lupe_plan.py ocr_ra.json --ten '<regex>' --cua-so 0-0 --kiem-tra` → phải ra 0 khung còn đọc được tên. Còn thì nới hộp/tăng phạm vi nội suy và làm lại.
