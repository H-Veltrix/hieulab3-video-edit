# Phong cách @hieulab3 (đã được người dùng duyệt)

Kênh: video dọc 9:16 tiếng Việt về công cụ AI cho chủ shop, kinh doanh nhỏ. Người xem phần lớn nam, 35+. Người xem hay bỏ đi ở giây thứ 2, nên 2 giây đầu và nhịp là quan trọng nhất.

## Chữ
- Font iPhone: SF Pro `/System/Library/Fonts/SFNS.ttf`, độ rộng thường. Chữ thường (viết hoa đầu câu), nhỏ gọn. Không IN HOA, không ép hẹp, không quá đậm.
- Cỡ trên khung 1080×1920: mở đầu 40 px + hộp vàng 52 px; tiêu đề chú thích ~46 px đậm 700; nhãn 25 px; chip/nhãn góc 23–24 px.
- **Mẫu 1:** thanh vàng dọc 6 px bên trái, nhãn vàng nhỏ ở trên, 2 dòng chữ (dòng 2 màu vàng #E8C547). Đặt dưới (khi cảnh là mặt) hoặc bên phải khung mặt nhỏ.
- Hộp vàng #E8C547 chữ tối #1C1B10 cho câu chính mở đầu và câu kêu gọi cuối.
- Nhãn góc trái trên (tuỳ video), chip phải trên: "Minh họa" (trắng), "✓ Ảnh thật / ✓ Live thật" (xanh #1F9D55).
- Tất cả có sẵn trong `tools/v16cfg.py`: `CSSN`, `m1n`, `ctaN`, `chip`, `tagN`, `countupN`.

## Hình
- Cảnh mặt: toàn khung, đổi z 1.0 ↔ 1.08 giữa các khúc để có nhịp. Đáy có lớp chuyển tối nhẹ để chữ dễ đọc.
- Khi cắt sang quay màn hình/demo mà vẫn cần người nói: mặt tách nền (Apple Vision) đặt góc dưới trái (`live=True`).
- Quay màn hình máy tính 16:9: **Mẫu A to** — cả màn hình đủ ngang ở trên, khung vàng đánh dấu chỗ phóng, khung phóng to 1060×600 ở giữa, mặt góc trái dưới. (`V.PCA`, `V.zbox`)
- Quay màn hình điện thoại: đủ ngang. (`V.PFB`)
- **Không bao giờ để vùng đen**: phần trống lấp bằng bản mờ của chính video đó; dưới cảnh màn hình dùng lớp chuyển tối nhẹ `V.GRAD_L` để nền mờ vẫn thấy.
- Giải thích tính năng: giao diện sáng, gọn, 1–3 thao tác nhanh (chấm bấm, gõ chữ, bật công tắc, chip đổi "✓ Xong", thông báo nhỏ), mỗi bước 0,2–0,4 s, bấm đúng chữ đang nói.

## Người dùng đã chê (tránh)
- Vòng neon, hologram quanh người.
- Thẻ trang trí emoji (đồng hồ 22:00, "Đồ ăn đêm").
- Sơ đồ chữ trên nền đen/tối.
- Quay màn hình rối mắt để nguyên.
- Chữ in hoa, ép hẹp, quá to.
- Mảng đen trên/dưới khung.
- Thẻ trắng dựng lại đè lên màn hình bình luận thật (phải phóng to vào màn hình thật).

## Nhịp và giữ chân người xem
- Khung đầu tiên: mặt hoặc kết quả thật + chữ to dễ đọc ở giữa/trên (tránh vùng nút và chú thích của TikTok ở dưới/phải). Nói ngay.
- Không mở bằng quay màn hình chưa giải thích. Kết quả trước, cách làm sau.
- Trong 0–5 s đổi hình mỗi 2–4 s.
- Cắt im lặng, câu lặp, ngập ngừng. Đoạn chờ dài thì tua nhanh hoặc phóng vào chỗ quan trọng.
- Không đổi lời, ý của người nói; không thêm khẳng định hay số mới.
- Mọi thứ thêm vào đều liệt kê trong báo cáo giao (giây, thêm gì, nguồn).
