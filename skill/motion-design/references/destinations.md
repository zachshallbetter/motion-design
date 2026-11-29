# Destinations: rules to state at the brief

Say these back to the user before the storyboard, especially any that change the idea.

## Social reels (TikTok, Instagram Reels, YouTube Shorts)

- 9:16. Build at `portrait-4k` (2160×3840); the 1080p draft is the same canvas downscaled.
- **Shared safe box** (where all three platforms leave the frame clear; `check` enforces it on text
  only). At 4K: y 576–2496 and x 240–1776, narrowing to x ≤ 1560 below y 1680 (TikTok's action rail).
  At 1080×1920, halve the numbers. The box sits left of centre, so centre panels and images on the
  frame but keep their text inside the box. Lay out to these numbers from the start.
- For one platform only, check against it alone: `check --safe-zone tiktok|reels|shorts`.
- **Frame 0 is the thumbnail**: the hero or title is already partly in frame (`first_frame_empty`).
- Entrances and exits are audited too: enter vertically near the right rail, and don't let one
  scene's exit overlap the next scene's text.

## App Store previews

- **Mac**: 1920×1080, landscape only, 15–30s, 30fps max, H.264 or ProRes 422 HQ, ≤500 MB. If the
  user asks for another size, build 1920×1080 and say why. iPhone and iPad have their own sizes:
  check App Store Connect's app preview specifications page before building.
- **Guideline 2.3.4**: previews may only use screen captures of the app itself, with narration and
  text, video or graphic overlays. A pure motion graphic, brand art or recreated UI risks rejection.
  Say so at the brief and plan real screen recordings for the feature scenes; the user records
  them, since the agent shouldn't drive their Finder or apps.
- Lead with the value proposition in frame 0, hold each scene 4s or more, avoid fast cuts and fast
  motion, and make it work muted. Sound, if any, is a short music loop that loops cleanly, not
  information.
- Previews autoplay and repeat: build it as a loop (`loops.md`).
- Mux a silent stereo AAC track; App Store Connect has been reported to refuse files without one:

```bash
ffmpeg -i video-only.mp4 -f lavfi -i anullsrc=channel_layout=stereo:sample_rate=48000 \
  -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart preview.mp4
```

## Site hero loops

- Muted autoplay, so a loop (`loops.md`), 6–12s, landscape or square. Keep text out of the video if
  the page sets its own headline; offer a WebM alongside the MP4.

## Editor handoff

- `--format mov` (ProRes 4444 with alpha) or `--format png-sequence` for After Effects, Nuke or
  Fusion. Keep the frame rate the editor's timeline uses.
