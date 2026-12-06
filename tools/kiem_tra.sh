#!/bin/bash
# Kiểm tra video xong: lưới 16 khung + bản xem trước 720p (2 lượt) + thông số. Dùng: kiem_tra.sh <video.mp4>
set -e
V="$1"; B="${V%.mp4}"; TMP="$(mktemp -d)"
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$V")
ffmpeg -nostdin -v error -y -i "$V" -vf "fps=16/$D,scale=270:480,tile=8x2" -frames:v 1 "${B}_luoi.jpg"
(cd "$TMP" && ffmpeg -nostdin -v error -y -i "$V" -vf scale=720:1280:flags=lanczos -c:v libx264 -preset medium -b:v 1250k -pass 1 -passlogfile pl -an -f mp4 /dev/null \
 && ffmpeg -nostdin -v error -y -i "$V" -vf scale=720:1280:flags=lanczos -c:v libx264 -preset medium -b:v 1250k -pass 2 -passlogfile pl -c:a aac -b:a 96k -movflags +faststart "${B}_xem_truoc.mp4")
ffprobe -v error -show_entries format=duration:stream=codec_type,width,height,r_frame_rate -of compact "$V"
ffmpeg -nostdin -i "$V" -af ebur128 -f null - 2>&1 | grep -A1 "Integrated loudness" | tail -1
echo "Lưới: ${B}_luoi.jpg  Xem trước: ${B}_xem_truoc.mp4"
