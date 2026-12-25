#!/bin/bash
# Upload encode for every page (Dec 25, 2026). Usage: tools/encode_upload.sh in.mp4 out.mp4
# Why: TikTok re-encodes every upload. A starved source (the old 3.75MB cap, ~300-450 kbps) on dark
# arenas turned into flashing dark blocks on the phone (Carter, Dec 25, Spurs @ Knicks sword).
# Buffer pulls the file from the raw GitHub link and takes up to 100MB, so the old cap is gone.
set -e
IN="$1"; OUT="$2"
ffmpeg -v error -y -i "$IN" -vf fps=30 -c:v libx264 -preset slow -crf 17 -tune animation \
  -profile:v high -pix_fmt yuv420p -maxrate 14M -bufsize 28M -g 60 \
  -c:a aac -b:a 128k -movflags +faststart "$OUT"
SZ=$(stat -c %s "$OUT")
ffmpeg -v error -i "$OUT" -f null - || { echo "DECODE FAILED: $OUT"; exit 1; }
if [ "$SZ" -gt 90000000 ]; then echo "TOO BIG for Buffer ($SZ bytes): raise -crf by 2 and re-run"; exit 1; fi
if [ "$SZ" -lt 4000000 ]; then echo "WARNING: only $SZ bytes, check the source is not already starved"; fi
echo "OK $OUT $((SZ/1000000))MB"
