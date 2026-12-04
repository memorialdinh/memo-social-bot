"""Turns a Canva carousel's slides into a vertical reel (MP4).

Memo, Dec 4 2026: "Can the carousel be a reel as well" -> every carousel, every
day, posts as a REEL on the platforms in config `carousel_as_reel` (Instagram and
Facebook), replacing the slide post there. LinkedIn keeps the multi-image post.

The reel is 1080x1920: each slide sits on a blurred, darkened copy of itself,
scaled to stay clear of the Reels caption area at the bottom and the like/comment
buttons on the right, with a slow push-in and a short crossfade between slides.
Silent audio track (same as the bot's other reels).

  python -m bot.carousel_reel queue/2026-12-04/c1.yaml   # make one by hand
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageEnhance, ImageFilter

from .common import CFG, ROOT, Item

W, H, FPS = 1080, 1920, 30
HOLD = 4.5          # seconds each slide is on screen (before the fade); text-heavy slides
FADE = 0.5          # crossfade length
SCALE = 0.88        # slide width as a share of the frame
TOP = 190           # under the profile bar
ZOOM = 0.035        # push-in over one slide


def reel_platforms() -> list[str]:
    return list(CFG.get("carousel_as_reel") or [])


def reel_path(item: Item) -> Path:
    return item.path.parent / "media" / f"{item.id}-reel.mp4"


def _backdrop(slide: Image.Image) -> Image.Image:
    bg = slide.resize((W, round(slide.height * W / slide.width)))
    s = max(W / bg.width, H / bg.height)
    bg = bg.resize((round(bg.width * s), round(bg.height * s)))
    x, y = (bg.width - W) // 2, (bg.height - H) // 2
    bg = bg.crop((x, y, x + W, y + H)).filter(ImageFilter.GaussianBlur(45))
    return ImageEnhance.Brightness(bg).enhance(0.45)


def _frame(slide: Image.Image, bg: Image.Image, p: float) -> Image.Image:
    """One frame of a slide, p = 0..1 through its time on screen."""
    s = SCALE * (1 + ZOOM * p)
    w = round(W * s)
    h = round(slide.height * w / slide.width)
    card = slide.resize((w, h), Image.BILINEAR)
    out = bg.copy()
    cx = (W - round(W * SCALE)) // 2 + round(W * SCALE) // 2
    out.paste(card, (cx - w // 2, TOP + (round(slide.height * W * SCALE / slide.width) - h) // 2))
    return out


def make_reel(item: Item, force: bool = False) -> Path | None:
    """Builds the reel from the carousel's slides. Returns its path, or None when
    the slides aren't downloaded yet (fetch_media.py runs first)."""
    plats = item.platforms()
    src = next((item.media_paths(p) for p in plats if len(item.media_paths(p)) >= 2), [])
    if len(src) < 2 or not all(p.exists() for p in src):
        return None
    out = reel_path(item)
    if out.exists() and not force:
        return out
    slides = [Image.open(p).convert("RGB") for p in src]
    bgs = [_backdrop(s) for s in slides]
    out.parent.mkdir(parents=True, exist_ok=True)
    cmd = ["ffmpeg", "-y", "-loglevel", "error",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo",
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p",
           "-c:a", "aac", "-b:a", "96k", "-shortest", "-movflags", "+faststart", str(out)]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    seg = HOLD + FADE
    hold_n, fade_n = int(HOLD * FPS), int(FADE * FPS)
    last_hold = int((HOLD + 1.0) * FPS)   # the last slide (the CTA) stays up a bit longer
    for i, (sl, bg) in enumerate(zip(slides, bgs)):
        n = last_hold if i == len(slides) - 1 else hold_n
        for f in range(n):
            proc.stdin.write(_frame(sl, bg, f / (seg * FPS)).tobytes())
        if i < len(slides) - 1:
            nxt, nbg = slides[i + 1], bgs[i + 1]
            for f in range(fade_n):
                a = _frame(sl, bg, (hold_n + f) / (seg * FPS))
                b = _frame(nxt, nbg, 0.0)
                proc.stdin.write(Image.blend(a, b, (f + 1) / fade_n).tobytes())
    proc.stdin.close()
    if proc.wait() != 0:
        out.unlink(missing_ok=True)
        raise RuntimeError("ffmpeg failed making the carousel reel")
    return out


def attach(item: Item, force: bool = False) -> str | None:
    """Makes the reel if needed and records it on the item as `reel_media`."""
    if not item.is_carousel or not reel_platforms():
        return None
    out = make_reel(item, force)
    if not out:
        return None
    rel = str(out.relative_to(ROOT))
    if item.d.get("reel_media") != rel:
        item.d["reel_media"] = rel
        item.save()
    return rel


if __name__ == "__main__":
    for f in sys.argv[1:]:
        print(attach(Item(ROOT / f), force=True))
