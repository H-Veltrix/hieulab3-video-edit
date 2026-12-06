#!/bin/bash
# Tách mặt người khỏi nền cho khung mặt góc trái. Dùng: tach_mat.sh <clip_mat.mov> <thư_mục_làm_việc>
# Ra: <thư_mục>/face_all/f0001.png… và <thư_mục>/mask_all/f0001.png… (khung số k = giây*30 + 1). In ra số khung (n) để điền vào PIP.
set -e
T="$(cd "$(dirname "$0")" && pwd)"; mkdir -p "$2/face_all" "$2/mask_all"
ffmpeg -nostdin -v error -y -i "$1" -vf "fps=30,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920" "$2/face_all/f%04d.png"
"$T/segment" "$2/face_all" "$2/mask_all" | tail -1
ls "$2/face_all" | wc -l
