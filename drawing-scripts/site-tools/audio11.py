"""audio11.py <extract-dir> <book-id> <title-cut-seconds> [pdf-page ...]
(site 11) Copies page MP3s unchanged, trims the title MP3 at the pause before "Written by ...", and
prints the speech [start, end] of every clip (used for the word highlight).
Pages: PDF page 1 = title.mp3 (page 2 repeats the title and is skipped). Give the PDF pages to keep after
it (default: every page from 3 that has one MP3). They are renumbered p3.mp3, p4.mp3 ... in that order,
so skipped pages leave no gaps. A PDF page with two clips (main text plus a sidebar box such as
"Do You Know?") is given as 6t (its *_text.mp3) and 6s (its *_side.mp3); each becomes its own page card.
Also prints each clip's md5 and stops if two kept clips are identical - unless every page of that group is
listed in --repeat (a refrain printed word for word on several pages, where the PDF reuses one recording;
check11.py then confirms the printed words of those pages are the same).
--no-title: the PDF has no title clip at all; no title.mp3 is written and the cover card is silent (timing null)."""
import sys, os, glob, re, shutil, subprocess, json, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from segs import load, segs
SITE11 = "/home/claude/site11b/books" if os.environ.get("PB11_PART") == "2" else "/home/claude/site11/books"
src, bid, cut = sys.argv[1], sys.argv[2], float(sys.argv[3])
args = sys.argv[4:]
repeat = {x for a in args if a.startswith("--repeat=") for x in a.split("=", 1)[1].split(",")}
notitle = "--no-title" in args
args = [a for a in args if not a.startswith("--repeat=") and a != "--no-title"]
out = f"{SITE11}/{bid}"; os.makedirs(out, exist_ok=True)
bypage = {}
for f in sorted(glob.glob(src + "/page*__*.mp3")):
    bypage.setdefault(int(re.search(r"page(\d+)__", f).group(1)), []).append(f)

def clip(key):
    """the MP3 for a page key: '7' (the page's only clip), '7t' (its text clip) or '7s' (its sidebar clip)"""
    m = re.fullmatch(r"(\d+)([ts]?)", key)
    assert m, f"bad page {key!r}"
    fs = bypage.get(int(m.group(1)), [])
    if m.group(2):
        fs = [f for f in fs if f.endswith({"t": "_text.mp3", "s": "_side.mp3"}[m.group(2)])]
    assert len(fs) == 1, f"PDF page {key} has {len(fs)} matching MP3s - choose with {key}t or {key}s"
    return fs[0]

keep = args or [str(p) for p in sorted(bypage) if p >= 3]
if notitle:
    assert not bypage.get(1), "--no-title, but PDF page 1 has a clip"
first = [] if notitle else ["1"]
files = {k: clip(k) for k in first + keep}
md5 = {k: hashlib.md5(open(f, "rb").read()).hexdigest() for k, f in files.items()}
groups = {}
for k, h in md5.items():
    groups.setdefault(h, []).append(k)
for h, ks in groups.items():
    if len(ks) > 1:
        assert set(ks) <= repeat, f"identical clips on PDF pages {ks} (md5 {h[:8]}) - list them in --repeat only if they print the same words"
        print(f"repeated clip (allowed by --repeat) on PDF pages {ks}  md5 {h[:8]}")
res = {"title.mp3": None} if notitle else {}
for n, key in ((n, key) for n, key in enumerate(["1"] + keep) if key in files):
    f = files[key]
    name = "title.mp3" if key == "1" else f"p{n + 2}.mp3"
    dst = os.path.join(out, name)
    if key == "1":
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f, "-t", f"{cut:.2f}", "-af", f"afade=t=out:st={cut - 0.08:.2f}:d=0.08",
                        "-ac", "1", "-ar", "44100", "-b:a", "80k", dst], check=True)
    else:
        shutil.copyfile(f, dst)
    sg, d = segs(load(dst))
    res[name] = [max(0.02, round(sg[0][0], 2)), round(sg[-1][1], 2)]
    print(f"{name:10s} <- pdf p{key:<4s} dur {d:5.2f} speech {res[name]}  md5 {md5[key][:8]}  segs {sg}")
json.dump(res, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), f"timing11_{bid}.json"), "w"))
