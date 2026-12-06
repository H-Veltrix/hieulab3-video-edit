#!/bin/bash
# Cài đặt bộ dựng video @hieulab3 (chỉ chạy trên macOS: dùng Apple Vision + font SF Pro của máy Mac).
set -e
D="$(cd "$(dirname "$0")" && pwd)"
[ "$(uname)" = Darwin ] || { echo "Cần máy Mac (macOS)."; exit 1; }
command -v brew >/dev/null || { echo "Chưa có Homebrew: cài ở https://brew.sh rồi chạy lại."; exit 1; }
command -v ffmpeg >/dev/null || brew install ffmpeg
command -v whisper-cli >/dev/null || brew install whisper-cpp
M="$HOME/.cache/whisper.cpp/ggml-small.bin"
if [ ! -s "$M" ]; then
  mkdir -p "$(dirname "$M")"
  curl -L --fail -o "$M" https://huggingface.co/ggerganov/whisper.cpp/resolve/main/ggml-small.bin
fi
[ -x "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" ] || echo "CẢNH BÁO: cần Google Chrome trong /Applications (dùng để vẽ chữ và cảnh)."
[ -f /System/Library/Fonts/SFNS.ttf ] || echo "CẢNH BÁO: không thấy font SF Pro (/System/Library/Fonts/SFNS.ttf)."
cd "$D/tools"
for t in segment ocr lupe; do swiftc -O "$t.swift" -o "$t"; done
chmod +x *.sh
echo "Xong. Thư mục bộ dựng: $D"
