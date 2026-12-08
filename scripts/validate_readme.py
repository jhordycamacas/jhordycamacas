"""Validate the profile README and its generated assets.

Usage: python -I scripts/validate_readme.py [repo_dir]
Exits with status 1 when any check fails. Network access is required.
"""
import re, sys, pathlib, subprocess, urllib.request, html, xml.dom.minidom
repo = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "."); fails = []
def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (f" -> {detail}" if detail else ""))
    if not ok: fails.append(name)

# 1. generator is deterministic and assets are in sync
subprocess.run([sys.executable, "-I", "scripts/generate_assets.py"], cwd=repo, check=True, capture_output=True)
diff = subprocess.run(["git", "status", "--porcelain", "assets"], cwd=repo, capture_output=True, text=True).stdout.strip()
check("generator output matches committed assets", diff == "", diff)

# 2. every SVG parses
svgs = sorted((repo / "assets").glob("*.svg")); bad = []
for f in svgs:
    try: xml.dom.minidom.parse(str(f))
    except Exception as e: bad.append(f"{f.name}: {e}")
check(f"{len(svgs)} SVGs are valid XML", not bad, "; ".join(bad))

# 3. every SVG has a light and a dark twin
stems = {f.stem.rsplit("-", 1)[0] for f in svgs}
unpaired = [s for s in stems if not ((repo/"assets"/f"{s}-light.svg").exists() and (repo/"assets"/f"{s}-dark.svg").exists())]
check(f"{len(stems)} assets have light+dark pairs", not unpaired, unpaired)

readme = "\n".join((repo / f).read_text(encoding="utf-8") for f in ("README.md", "README.en.md"))  # Spanish + English
# 4. local references exist, no orphans
local = set(re.findall(r'(?:src|srcset)="(assets/[^"]+)"', readme))
missing = [p for p in local if not (repo / p).exists()]
orphans = [f.name for f in svgs if f"assets/{f.name}" not in local]
check(f"{len(local)} local refs exist", not missing, missing)
check("no orphan assets", not orphans, orphans)

# 5. every <picture> has dark + light source and an <img> with alt
pics = re.findall(r"<picture>(.*?)</picture>", readme, re.S); badpic = []
for i, p in enumerate(pics):
    if 'prefers-color-scheme: dark' not in p or 'prefers-color-scheme: light' not in p or not re.search(r'<img[^>]+alt="[^"]+"', p):
        badpic.append(i)
check(f"{len(pics)} <picture> blocks themed with alt text", not badpic, badpic)
naked = [m for m in re.findall(r"<img[^>]+>", re.sub(r"<picture>.*?</picture>", "", readme, flags=re.S))]
check("no unthemed images outside <picture>", not naked, naked)

bad_srcset = re.findall(r'srcset="([^"]*,[^"]*)"', readme)
check("srcset URLs have no raw commas", not bad_srcset, bad_srcset)

# 6. external images return 200 with an image content type
def fetch(u):
    req = urllib.request.Request(u, headers={"User-Agent": "readme-validator"})
    with urllib.request.urlopen(req, timeout=30) as r: return r.status, r.headers.get("Content-Type", "")
ext = sorted({u.replace("&amp;","&") for u in re.findall(r'(?:src|srcset)="(https?://[^"]+)"', readme)})
for u in ext:
    try: st, ct = fetch(u); check(f"image {u[:70]}", st == 200 and ("svg" in ct or "image" in ct or "text/plain" in ct), f"{st} {ct}")
    except Exception as e: check(f"image {u[:70]}", False, str(e))

# 7. links
for u in sorted({u.replace("&amp;","&") for u in re.findall(r'href="([^"]+)"', readme) + re.findall(r"\]\((https?://[^)]+)\)", readme)}):
    if u.startswith("mailto:"): check(f"link {u}", "@" in u); continue
    try: st, _ = fetch(u); check(f"link {u}", st == 200, st)
    except urllib.error.HTTPError as e: check(f"link {u}", "linkedin" in u and e.code == 999, f"{e.code}{' (LinkedIn blocks bots; expected)' if 'linkedin' in u else ''}")
    except Exception as e: check(f"link {u}", False, str(e))

print(f"\n{len(fails)} failures")
sys.exit(1 if fails else 0)
