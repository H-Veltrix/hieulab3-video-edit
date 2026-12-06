#!/bin/bash
# Nghe lời nói tiếng Việt, có mốc thời gian từng chữ. Dùng: nghe_chu.sh <clip> <thư_mục_ra>
# Ra: <thư_mục>/loi.srt (từng chữ), <thư_mục>/loi_cau.srt (từng câu), <thư_mục>/im_lang.txt (chỗ im lặng để cắt).
set -e
mkdir -p "$2"; W="$2/am.wav"; M="$HOME/.cache/whisper.cpp/ggml-small.bin"
ffmpeg -nostdin -v error -y -i "$1" -ac 1 -ar 16000 "$W"
whisper-cli -m "$M" -l vi -mc 0 -ml 1 -sow -osrt -of "$2/loi" -f "$W" > /dev/null 2>&1
whisper-cli -m "$M" -l vi -mc 0 -osrt -of "$2/loi_cau" -f "$W" > /dev/null 2>&1
ffmpeg -nostdin -i "$W" -af silencedetect=noise=-30dB:d=0.3 -f null - 2>&1 | grep -o "silence_\(start\|end\): [0-9.]*" > "$2/im_lang.txt" || true
echo "Xong: $2/loi.srt, $2/loi_cau.srt, $2/im_lang.txt"
