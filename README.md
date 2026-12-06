# Skill dựng video @hieulab3

Skill cho Claude Code: dựng video dọc 9:16 từ clip mặt nói tiếng Việt theo phong cách @hieulab3.
- Chữ font iPhone nhỏ gọn, thanh vàng và hộp vàng.
- Khung mặt tách nền.
- Cảnh giao diện có thao tác bấm.
- Khung tin nhắn.
- Kính lúp vào bình luận thật, che tên theo từng khung.

Hướng dẫn đầy đủ cho Claude nằm trong [SKILL.md](SKILL.md).

## Yêu cầu
- Máy Mac (macOS 13 trở lên, cần Apple Vision và font SF Pro).
- Homebrew.
- Google Chrome trong /Applications.
- Xcode Command Line Tools (lệnh `swiftc`).
- Python 3.

## Cài đặt (dán cho Claude Code trên máy mới)
```bash
git clone https://github.com/H-Veltrix/hieulab3-video-edit.git ~/.claude/skills/hieulab3-video-edit
bash ~/.claude/skills/hieulab3-video-edit/setup.sh
```
`setup.sh` làm các việc sau:
- cài ffmpeg và whisper-cpp;
- tải model nghe tiếng Việt `ggml-small.bin` (~460 MB) vào `~/.cache/whisper.cpp`;
- biên dịch 3 công cụ Swift: `segment`, `ocr`, `lupe`.

Mở phiên Claude Code mới, skill sẽ tự được nạp. Thử bằng câu: "Edit video này theo skill hieulab3-video-edit: <đường dẫn clip>".

Không có git: tải file zip, giải nén thành thư mục `~/.claude/skills/hieulab3-video-edit`, rồi chạy `setup.sh`.

## Không kèm trong gói
Ảnh mặt, ảnh cá nhân và ảnh bình luận thật không có trong gói. Các file `p18/assets/user_photo.png`, `p12/assets/meme.png`, `p14/r05.png`, `p14/r06.png`, `p13/face_rgba.png` chỉ là ảnh giữ chỗ. Muốn dùng cảnh ảnh chế hay ảnh kết quả thật thì thay bằng ảnh của bạn, giữ nguyên tên file.
