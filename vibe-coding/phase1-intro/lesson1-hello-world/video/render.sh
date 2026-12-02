#!/usr/bin/env bash
# 剧本 → 视频：把 slides.html 里的 8 幕逐幕截成图，再用 ffmpeg 连成一条竖版引导视频。
#
# 依赖：google-chrome（headless 截图）、ffmpeg。
# 用法：./render.sh            # 产物写到 ../assets/guide.mp4
#      SECS="3 3 3.2 3.6 3.6 3.4 3.6 3.4" ./render.sh   # 改每幕时长
set -euo pipefail

HERE="$(cd "$(dirname "$0")" && pwd)"
OUT="$HERE/../assets/guide.mp4"
WORK="$(mktemp -d)"
trap 'rm -rf "$WORK"' EXIT

CHROME="${CHROME:-google-chrome}"
SIZE="1080,1920"
FPS=30
FADE=0.3
SECS="${SECS:-3.0 3.0 3.2 3.6 3.6 3.4 3.6 3.4}"

read -r -a DUR <<<"$SECS"
[ "${#DUR[@]}" -eq 8 ] || { echo "SECS 要给 8 个数（8 幕）" >&2; exit 1; }

# 1. 逐幕截图
for i in $(seq 1 8); do
  "$CHROME" --headless=new --disable-gpu --hide-scrollbars --no-sandbox \
    --virtual-time-budget=3000 --window-size="$SIZE" \
    --screenshot="$WORK/s$i.png" "file://$HERE/slides.html?s=$i" >/dev/null 2>&1
done

# 2. 每幕加缓推镜头与头尾淡出，编码成等长片段
: >"$WORK/list.txt"
for i in $(seq 1 8); do
  d="${DUR[$((i-1))]}"
  ffmpeg -y -loglevel error -loop 1 -i "$WORK/s$i.png" -t "$d" \
    -vf "scale=1188:2112,zoompan=z='min(1.0+0.00028*on,1.09)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=$FPS,setsar=1,fade=t=in:st=0:d=$FADE,fade=t=out:st=$(awk "BEGIN{print $d-$FADE}"):d=$FADE,format=yuv420p" \
    -r "$FPS" -c:v libx264 -preset medium -crf 20 "$WORK/clip$i.mp4"
  echo "file '$WORK/clip$i.mp4'" >>"$WORK/list.txt"
done

# 3. 拼接并压到适合上站与发账号的体积（竖版 1080×1920，约 1.2 MB）
ffmpeg -y -loglevel error -f concat -safe 0 -i "$WORK/list.txt" -c copy "$WORK/raw.mp4"
ffmpeg -y -loglevel error -i "$WORK/raw.mp4" -c:v libx264 -preset slower -crf 30 \
  -movflags +faststart -an "$OUT"

printf 'done: %s (%s s, %s bytes)\n' "$OUT" \
  "$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT")" \
  "$(stat -c%s "$OUT")"
