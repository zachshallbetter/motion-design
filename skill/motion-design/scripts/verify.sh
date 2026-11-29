#!/usr/bin/env bash
# Verify a rendered video: stream facts, a contact sheet, and (with --loop) the loop seam.
# Usage: verify.sh <video.mp4> [--loop] [--expect WxH] [--max-fps N] [--min-s N] [--max-s N]
# Prints facts from the file itself; exits 1 if an expectation fails.
set -euo pipefail
video="${1:?usage: verify.sh <video> [--loop] [--expect WxH] [--max-fps N] [--min-s N] [--max-s N]}"; shift
loop=0; expect=""; maxfps=""; mins=""; maxs=""
while [ $# -gt 0 ]; do
  case "$1" in
    --loop) loop=1 ;;
    --expect) expect="$2"; shift ;;
    --max-fps) maxfps="$2"; shift ;;
    --min-s) mins="$2"; shift ;;
    --max-s) maxs="$2"; shift ;;
    *) echo "unknown option: $1" >&2; exit 2 ;;
  esac; shift
done
[ -f "$video" ] || { echo "no such file: $video" >&2; exit 2; }
out="$(dirname "$video")/verify-$(basename "${video%.*}")"; mkdir -p "$out"

w=$(ffprobe -v error -select_streams v:0 -show_entries stream=width -of csv=p=0 "$video")
h=$(ffprobe -v error -select_streams v:0 -show_entries stream=height -of csv=p=0 "$video")
fps=$(ffprobe -v error -select_streams v:0 -show_entries stream=r_frame_rate -of csv=p=0 "$video")
codec=$(ffprobe -v error -select_streams v:0 -show_entries stream=codec_name -of csv=p=0 "$video")
dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$video")
audio=$(ffprobe -v error -select_streams a -show_entries stream=codec_name,channels -of csv=p=0 "$video" | head -1)
size=$(stat -f %z "$video" 2>/dev/null || stat -c %s "$video")
fpsn=$(python3 -c "from fractions import Fraction; print(float(Fraction('$fps')))")
echo "file      $video"
echo "video     ${codec} ${w}x${h} @ ${fpsn} fps, ${dur}s"
echo "audio     ${audio:-none}"
echo "size      $((size / 1024 / 1024)) MB"

fail=0
check() { if [ "$2" = ok ]; then echo "  ok      $1"; else echo "  FAIL    $1"; fail=1; fi; }
if [ -n "$expect" ]; then [ "${w}x${h}" = "$expect" ] && check "size ${w}x${h}" ok || check "size ${w}x${h}, expected $expect" bad; fi
if [ -n "$maxfps" ]; then python3 -c "import sys; sys.exit(0 if $fpsn <= $maxfps else 1)" && check "fps ≤ $maxfps" ok || check "fps $fpsn > $maxfps" bad; fi
if [ -n "$mins" ]; then python3 -c "import sys; sys.exit(0 if $dur >= $mins else 1)" && check "length ≥ ${mins}s" ok || check "length ${dur}s < ${mins}s" bad; fi
if [ -n "$maxs" ]; then python3 -c "import sys; sys.exit(0 if $dur <= $maxs else 1)" && check "length ≤ ${maxs}s" ok || check "length ${dur}s > ${maxs}s" bad; fi

# Contact sheet: 12 frames spread evenly across the video
ffmpeg -v error -y -i "$video" -vf "fps=12/${dur},scale=480:-2,tile=4x3" -frames:v 1 "$out/contact-sheet.png"
echo "sheet     $out/contact-sheet.png"

if [ "$loop" = 1 ]; then
  ffmpeg -v error -y -i "$video" -frames:v 1 "$out/first.png"
  ffmpeg -v error -y -sseof -0.04 -i "$video" -frames:v 1 "$out/last.png"
  # Ordinary motion: the median of 8 neighbouring-frame pairs spread across the piece, so one
  # held moment doesn't make the reference step look tiny
  frames=$(python3 -c "print(int(float('$dur') * $fpsn))")
  sel=""; for k in 1 2 3 4 5 6 7 8; do n=$((frames * k / 9)); sel="$sel+eq(n\,$n)+eq(n\,$((n + 1)))"; done
  ffmpeg -v error -y -i "$video" -vf "select='${sel#+}'" -fps_mode passthrough "$out/adj-%02d.png"
  python3 -I -W ignore - "$out" <<'EOF'
import sys, statistics
from PIL import Image, ImageChops
d = sys.argv[1]
def diff(a, b):
    px = list(ImageChops.difference(Image.open(f"{d}/{a}").convert("RGB"), Image.open(f"{d}/{b}").convert("RGB")).getdata())
    return sum(map(sum, px)) / (len(px) * 3)
seam = diff("first.png", "last.png")
steps = [diff(f"adj-{2 * k - 1:02d}.png", f"adj-{2 * k:02d}.png") for k in range(1, 9)]
step = statistics.median(steps)
verdict = "seamless" if seam <= max(1.0, step * 1.5) else "visible jump (fine only if the seam is a designed event)"
print(f"loop      seam {seam:.2f} vs median step {step:.2f} (range {min(steps):.2f}–{max(steps):.2f}): {verdict}")
EOF
fi
exit $fail
