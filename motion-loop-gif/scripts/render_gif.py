#!/usr/bin/env python3
"""Render a loop HTML (with window.seek) to a GIF, then measure the loop.

Usage:
  python3 render_gif.py scene.html out.gif [--fps 20] [--offset 4.4]
         [--colors 128] [--width 0] [--check 0,1,2.2,4.4,6.6,7.9]

--offset  seconds; frame 1 of the GIF shows this moment (use a hold-state
          time so link previews and inbox stills show the finished picture).
--width   output GIF width in px (0 = keep page size). Height keeps ratio.
--check   times (s) to save as check_<t>.png next to the GIF for visual review.
Prints: frames, seam, excursion, size_mb, and PASS/FAIL against targets.
"""
import argparse, os, shutil, subprocess, sys, tempfile
from pathlib import Path

from PIL import Image, ImageChops, ImageStat
from playwright.sync_api import sync_playwright


def find_chrome():
    for name in ("google-chrome", "chromium", "chromium-browser", "chrome"):
        p = shutil.which(name)
        if p:
            return p
    return None  # fall back to Playwright's bundled browser


def diff(a, b):
    """Mean absolute grey-level difference (0..255) on 216px-wide thumbnails."""
    return ImageStat.Stat(ImageChops.difference(a, b)).mean[0]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("html"); ap.add_argument("out")
    ap.add_argument("--fps", type=int, default=20)
    ap.add_argument("--offset", type=float, default=0.0)
    ap.add_argument("--colors", type=int, default=128)
    ap.add_argument("--width", type=int, default=0)
    ap.add_argument("--check", default="")
    ap.add_argument("--theme", default="", help="dark or warm (or any theme the scene defines)")
    ap.add_argument("--dots", default="1", help="flowing dots on connectors: 1 = on (default), 0 = off")
    ap.add_argument("--min-excursion", type=float, default=2.0,
                    help="use ~1.0 for spotlight infographics (small local motion)")
    a = ap.parse_args()

    if not shutil.which("ffmpeg"):
        sys.exit("ffmpeg not found. Install it, then run again.")
    html = Path(a.html).resolve()
    out = Path(a.out).resolve()
    tmp = Path(tempfile.mkdtemp(prefix="loopgif_"))

    with sync_playwright() as pw:
        chrome = find_chrome()
        browser = pw.chromium.launch(executable_path=chrome) if chrome else pw.chromium.launch()
        page = browser.new_page()
        q = "?render" + (f"&theme={a.theme}" if a.theme else "") + (f"&dots={a.dots}" if a.dots else "")
        page.goto(html.as_uri() + q)
        page.wait_for_function("window.ready !== undefined")
        page.evaluate("window.ready")
        dur = page.evaluate("window.DURATION")
        w, h = page.evaluate("[window.W, window.H]")
        page.set_viewport_size({"width": w, "height": h})
        stage = page.locator("#stage")

        n = round(dur * a.fps)
        for i in range(n):
            t = ((i / a.fps) + a.offset) % dur
            page.evaluate(f"window.seek({t})")
            stage.screenshot(path=str(tmp / f"f{i:04d}.png"))
        # frame at t = DURATION, for the seam test of the scene itself
        page.evaluate("window.seek(0)")
        stage.screenshot(path=str(tmp / "start.png"))
        page.evaluate(f"window.seek({dur})")
        stage.screenshot(path=str(tmp / "end.png"))
        for s in [x for x in a.check.split(",") if x.strip()]:
            page.evaluate(f"window.seek({float(s)})")
            stage.screenshot(path=str(out.parent / f"check_{s.strip()}.png"))
        browser.close()

    scale = f"scale={a.width}:-1:flags=lanczos," if a.width else ""
    subprocess.run([
        "ffmpeg", "-v", "error", "-y", "-framerate", str(a.fps),
        "-i", str(tmp / "f%04d.png"), "-filter_complex",
        f"[0:v]{scale}split[x][y];[x]palettegen=max_colors={a.colors}:stats_mode=full[p];"
        "[y][p]paletteuse=dither=none", "-loop", "0", str(out)], check=True)

    # measure on small grey thumbnails (inbox size)
    def thumb(p):
        im = Image.open(p).convert("L")
        return im.resize((216, max(1, round(216 * im.height / im.width))))
    frames = [thumb(tmp / f"f{i:04d}.png") for i in range(n)]
    scene_seam = diff(thumb(tmp / "end.png"), thumb(tmp / "start.png"))
    gif_seam = diff(frames[-1], frames[0])
    excursion = max(diff(f, frames[0]) for f in frames)
    size_mb = os.path.getsize(out) / 1e6

    print(f"frames     {n}  ({dur}s @ {a.fps}fps)")
    print(f"seam_scene {scene_seam:.2f}   (seek(0) vs seek(DURATION), target 0.00)")
    print(f"seam_gif   {gif_seam:.2f}   (last vs first frame, target <= 1.5 for smooth loop)")
    print(f"excursion  {excursion:.2f}   (biggest change vs frame 1, target >= {a.min_excursion})")
    print(f"size_mb    {size_mb:.2f}   (LinkedIn/X keep under ~5, inbox under ~2.5)")
    ok = scene_seam < 0.05 and excursion >= a.min_excursion
    print("RESULT     " + ("PASS" if ok else "FAIL"))
    shutil.rmtree(tmp, ignore_errors=True)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
