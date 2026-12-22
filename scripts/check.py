"""Check built screens against the Luvion rules (ai/rules.md).

  python scripts/check.py path/to/index.html          table per screen, exit code 1 if any rule fails
  python scripts/check.py path/to/index.html --json   machine-readable result

The page must wrap each screen in <div class="lv-screen" data-name="Today"> and build it from the components in
components/ (classes .lv-*) or tag pattern parts with data-pattern. The checks run in headless Chrome
(scripts/lv-check.js): screen size and fill, Status Bar and Home Indicator, untagged elements (K1), fonts (T1),
one big number and its glyph budget (T2), numbers in cards (T3), ellipsis and truncation (T4), «·» (T6),
text that spills or overlaps, nothing under the bottom control and its 34 px edge (L4), card margins (L1),
text contrast (C2), accent moments per area (C7), shades under text on photos (I2), rendered icons (K4).
Rules it cannot see (copy tone, photo choice, story) stay with you: go through the AGENTS.md checklist.
"""
import json
import io
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.stdout.reconfigure(encoding="utf-8")
args = [a for a in sys.argv[1:] if not a.startswith("--")]
if not args:
    raise SystemExit(__doc__)
page = Path(args[0]).resolve()
as_json = "--json" in sys.argv

chrome = os.environ.get("CHROME") or next((p for p in [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    shutil.which("google-chrome") or "", shutil.which("chromium") or "", shutil.which("chrome") or ""] if p and Path(p).exists()), None)
if not chrome:
    raise SystemExit("Chrome not found: set CHROME to its path")

src = (ROOT / "scripts" / "lv-check.js").read_text(encoding="utf-8")
inject = ("<script>window.addEventListener('load', () => setTimeout(async () => { if (document.fonts) await document.fonts.ready; "
          "const r = " + src + "; const p = document.createElement('pre'); p.id = 'lv-check-report'; p.textContent = JSON.stringify(r); "
          "document.body.appendChild(p); }, 1200));</script>")
html = page.read_text(encoding="utf-8")
m_end = re.search(r"</body>", html, re.I)
html = html[:m_end.start()] + inject + html[m_end.start():] if m_end else html + inject
tmp = page.with_name(f".lv-check-{page.stem}.html")
tmp.write_text(html, encoding="utf-8")
try:
    with tempfile.TemporaryDirectory() as prof:
        dom = subprocess.run([chrome, "--headless=new", "--disable-gpu", "--allow-file-access-from-files", f"--user-data-dir={prof}",
                              "--window-size=2400,1400", "--virtual-time-budget=8000", "--dump-dom", tmp.as_uri()],
                             capture_output=True, text=True, encoding="utf-8", errors="replace").stdout
finally:
    tmp.unlink(missing_ok=True)
m = re.search(r'<pre id="lv-check-report">(.*?)</pre>', dom, re.S)
if not m:
    raise SystemExit("the checker did not run: open the page in a browser and look for script errors")
import html as h
report = json.loads(h.unescape(m.group(1)))
if as_json:
    print(json.dumps(report, indent=1, ensure_ascii=False))
if report.get("error"):
    raise SystemExit(report["error"])
failed = 0
if not as_json:
    for s in report["screens"]:
        print(f"\n{s['name']}")
        for r in s["results"]:
            mark = {"pass": "PASS", "fail": "FAIL", "warn": "WARN"}[r["status"]]
            print(f"  {mark}  {r['id']:<10} {r['detail']}")
failed = sum(r["status"] == "fail" for s in report["screens"] for r in s["results"])
warned = sum(r["status"] == "warn" for s in report["screens"] for r in s["results"])
if not as_json:
    print(f"\n{len(report['screens'])} screen(s): {failed} fail, {warned} warn")
sys.exit(1 if failed else 0)
