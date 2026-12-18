#!/usr/bin/env bash
# Verify a rendered video: stream facts, a contact sheet, and (with --loop) the loop seam.
# Usage: verify.sh <video.mp4> [--loop | --loop-expect seamless|designed] [--expect WxH] [--max-fps N] [--min-s N] [--max-s N]
# Exits 1 on a failed expectation and 2 when the loop cannot be verified.
set -euo pipefail
video="${1:?usage: verify.sh <video> [--loop | --loop-expect seamless|designed] [--expect WxH] [--max-fps N] [--min-s N] [--max-s N]}"; shift
loop=""; expect=""; maxfps=""; mins=""; maxs=""
while [ $# -gt 0 ]; do
  case "$1" in
    --loop) loop=seamless ;;
    --loop-expect)
      case "${2:-}" in
        seamless|designed) loop="$2" ;;
        *) echo "--loop-expect requires seamless or designed" >&2; exit 2 ;;
      esac
      shift ;;
    --expect) expect="$2"; shift ;;
    --max-fps) maxfps="$2"; shift ;;
    --min-s) mins="$2"; shift ;;
    --max-s) maxs="$2"; shift ;;
    *) echo "unknown option: $1" >&2; exit 2 ;;
  esac; shift
done
[ -f "$video" ] || { echo "no such file: $video" >&2; exit 2; }
out=$(mktemp -d "$(dirname "$video")/verify-$(basename "${video%.*}").XXXXXX")

probe() {
  ffprobe -v error "$@" "$video" || { echo "video     unverified: could not read stream metadata" >&2; return 2; }
}
w=$(probe -select_streams v:0 -show_entries stream=width -of csv=p=0)
h=$(probe -select_streams v:0 -show_entries stream=height -of csv=p=0)
fps=$(probe -select_streams v:0 -show_entries stream=r_frame_rate -of csv=p=0)
codec=$(probe -select_streams v:0 -show_entries stream=codec_name -of csv=p=0)
dur=$(probe -show_entries format=duration -of csv=p=0)
audio=$(probe -select_streams a -show_entries stream=codec_name,channels -of csv=p=0)
audio=${audio%%$'\n'*}
[ -n "$w" ] && [ -n "$h" ] && [ -n "$fps" ] && [ -n "$dur" ] || {
  echo "video     unverified: video stream or timing is missing" >&2
  exit 2
}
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
ffmpeg -v error -y -i "$video" -vf "fps=12/${dur},scale=480:-2,tile=4x3" -frames:v 1 "$out/contact-sheet.png" &&
  [ -s "$out/contact-sheet.png" ] || { echo "sheet     unverified: could not build the contact sheet" >&2; exit 2; }
echo "sheet     $out/contact-sheet.png"

if [ -n "$loop" ]; then
  loop_status=0
  python3 -I - "$video" "$out" "$loop" <<'PY' || loop_status=$?
from decimal import Decimal, InvalidOperation
from hashlib import file_digest
import json
from pathlib import Path
import statistics
import subprocess
import sys

try:
    from PIL import Image, ImageChops, __version__ as pillow_version
except ImportError:
    print("loop      unverified: Pillow is required", file=sys.stderr)
    sys.exit(2)

video, directory, expected = sys.argv[1:]
out = Path(directory)


def digest():
    with open(video, "rb") as source:
        return file_digest(source, "sha256").hexdigest()


def difference(first, second):
    with Image.open(first) as a, Image.open(second) as b:
        if a.size != b.size:
            raise ValueError("sample dimensions differ")
        hist = ImageChops.difference(a.convert("RGB"), b.convert("RGB")).histogram()
        return sum((index % 256) * count for index, count in enumerate(hist)) / sum(hist)


try:
    original = digest()
    probe = subprocess.check_output([
        "ffprobe", "-v", "error", "-select_streams", "v:0", "-show_frames",
        "-show_entries", "frame=best_effort_timestamp_time", "-of", "json", video,
    ])
    times = [Decimal(frame["best_effort_timestamp_time"]) for frame in json.loads(probe)["frames"]]
    if len(times) < 3 or any(not time.is_finite() for time in times):
        raise ValueError("at least three timestamped decoded frames are needed")
    if any(later <= earlier for earlier, later in zip(times, times[1:])):
        raise ValueError("decoded frame timestamps are not strictly increasing")
    # Sample up to eight distinct adjacent pairs, distributed along the decoded frame sequence.
    spans = min(8, len(times) - 1)
    starts = [(len(times) - 2) * i // (spans - 1) for i in range(spans)]
    indices = sorted({0, len(times) - 1, *starts, *(i + 1 for i in starts)})
    selection = "+".join(f"eq(n\\,{index})" for index in indices)
    subprocess.run([
        "ffmpeg", "-v", "error", "-xerror", "-i", video, "-map", "0:v:0", "-vf", f"select={selection}",
        "-fps_mode", "passthrough", str(out / "sample-%03d.png"),
    ], check=True)
    frames = sorted(out.glob("sample-*.png"))
    if len(frames) != len(indices) or digest() != original:
        raise ValueError("sample frames are incomplete or the source changed during verification")
    by_index = dict(zip(indices, frames, strict=True))
    seam = difference(by_index[0], by_index[len(times) - 1])
    steps = [difference(by_index[index], by_index[index + 1]) for index in starts]
    step = statistics.median(steps)
    threshold = max(1.0, step * 1.5)
    jump = seam > threshold
    print(f"sha256    {original}")
    for tool in ("ffmpeg", "ffprobe"):
        print(subprocess.check_output([tool, "-version"], text=True).splitlines()[0])
    print(f"Pillow    {pillow_version}")
    print("samples   " + ", ".join(f"{index}@{times[index]}s" for index in indices))
    print(f"loop      {expected}: seam {seam:.2f} vs median step {step:.2f} "
          f"(threshold {threshold:.2f}); {'jump detected' if jump else 'no jump detected'}")
except (OSError, ValueError, KeyError, InvalidOperation, subprocess.CalledProcessError) as error:
    print(f"loop      unverified: {error}", file=sys.stderr)
    sys.exit(2)

sys.exit(1 if expected == "seamless" and jump else 0)
PY
  if [ "$loop_status" -ne 0 ]; then exit "$loop_status"; fi
fi
exit $fail
