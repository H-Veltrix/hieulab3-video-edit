# Chọn cảnh theo từng câu nói

Nghe từng câu (mốc chữ từ `tools/nghe_chu.sh`), đối chiếu bảng. Chỉ thêm hình khi câu cần; còn lại là mặt + chữ Mẫu 1.

| Khi lời nói… | Thêm | Ghi chú |
|---|---|---|
| 2 giây đầu | Mặt hoặc kết quả thật + câu mở đầu (dòng nhỏ + hộp vàng) | Có thể đưa câu mạnh nhất hoặc khung kết quả đẹp nhất lên đầu. |
| Giải thích tính năng, quy trình ("tự đăng bài", "cài mỗi 2 giờ", "AI phân tích") | Cảnh giao diện `p18/ui.html` | Sáng, gọn, 1–3 thao tác, bấm đúng chữ. Nhãn "Minh họa". Cảnh mới thì viết thêm vào ui.html, xem thử `ui.html#t=1.2&s=<cảnh>&mock=1`. |
| Nhắc khách nhắn, hỏi, comment, chốt đơn, AI trả lời | Khung tin nhắn A/B/C (`tools/motion18.html`) | Không lặp cùng kiểu liền nhau. Nội dung đúng lời nói, tên chung "Khách hàng". Xem `khung-tin-nhan.md`. |
| Bản quay có bình luận/chat thật | Kính lúp vào màn hình thật | Xem `kinh-lup-binh-luan.md`. Không dùng thẻ dựng. |
| "Đây là kết quả" | Ảnh/video thật (kiểu C: 2 ảnh cạnh nhau, khoanh đỏ, chip xanh) | Số chỉ lấy từ ảnh thật. |
| Có video demo do công cụ tạo | Cắt sang video đó (`demo(...)`), tua nhanh phần chờ | Chip "✓ Video do trang tạo · đã tua nhanh". Video có chữ riêng thì không chồng chữ/mặt. |
| Quay màn hình máy tính muốn giữ | Mẫu A to | Khung vàng chỗ thao tác + khung phóng to. |
| Quay màn hình điện thoại muốn giữ | Đủ ngang, nền mờ thay đen | |
| Kêu gọi cuối | Mặt + `V.ctaN('Câu dẫn', 'Comment “từ khóa” 👇')` | Có thể kèm thẻ bình luận kiểu B hiện đúng lúc nói. |

## Báo cáo giao video (bắt buộc)
Bảng theo giây trên video cuối: `0:00–0:02 mở đầu: cảnh … (nguồn), chữ "…"`; mỗi lần chèn khung tin nhắn ghi kiểu A/B/C, nội dung, nguồn (ảnh thật hay dựng theo lời); các đoạn đã cắt; tổng thời lượng; chỗ cần người dùng xác nhận.
