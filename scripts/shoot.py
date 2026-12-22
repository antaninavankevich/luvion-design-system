"""Screenshot a page in headless Chrome: a component from the catalog, or a screen you built.

  python scripts/shoot.py button                 → out/button.png (catalog, that component only, Figma left, code right)
  python scripts/shoot.py button --hue lime
  python scripts/shoot.py path/to/index.html     → out/index.png
Options: --out FILE, --width 1600, --height 1200, --scale 2.
Needs Google Chrome (or set CHROME to its path).
"""
import argparse
import os
import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ap = argparse.ArgumentParser()
ap.add_argument("target")
ap.add_argument("--hue")
ap.add_argument("--out")
ap.add_argument("--width", type=int, default=1600)
ap.add_argument("--height", type=int, default=1200)
ap.add_argument("--scale", type=float, default=2)
a = ap.parse_args()

chrome = os.environ.get("CHROME") or next((p for p in [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    shutil.which("google-chrome") or "", shutil.which("chromium") or "", shutil.which("chrome") or ""] if p and Path(p).exists()), None)
if not chrome:
    raise SystemExit("Chrome not found: set CHROME to its path")

t = Path(a.target)
if t.suffix == ".html":
    url, name = t.resolve().as_uri(), t.stem
    if a.hue:
        url += f"?hue={a.hue}"
else:
    url = (ROOT / "components" / "catalog.html").resolve().as_uri() + f"?c={a.target}" + (f"&hue={a.hue}" if a.hue else "")
    name = a.target + (f"-{a.hue}" if a.hue else "")
out = Path(a.out) if a.out else ROOT / "out" / f"{name}.png"
out.parent.mkdir(parents=True, exist_ok=True)
with tempfile.TemporaryDirectory() as prof:
    subprocess.run([chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
                    f"--user-data-dir={prof}", f"--window-size={a.width},{a.height}", f"--force-device-scale-factor={a.scale}",
                    "--virtual-time-budget=4000", f"--screenshot={out.resolve()}", url],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
print(out)
