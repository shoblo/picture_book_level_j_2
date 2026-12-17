"""audio7.py <extract-dir> <book-id> <title-cut-seconds> [pdf-page ...]
(site 8) Copies page MP3s unchanged, trims the title MP3 at the pause before "Written by ...", and
prints the speech [start, end] of every clip (used for the word highlight).
Pages: PDF page 1 = title.mp3 (page 2 repeats the title and is skipped). Give the PDF pages to keep after
it (default: every page from 3 that has one MP3). They are renumbered p3.mp3, p4.mp3 ... in that order,
so skipped pages leave no gaps. Also prints each clip's md5 and stops if two kept clips are identical -
unless every page of that group is listed in --repeat (a refrain printed word for word on several pages,
where the PDF reuses one recording; check8.py then confirms the printed words of those pages are the same)."""
import sys, os, glob, re, shutil, subprocess, json, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from segs import load, segs
SITE8 = "/home/claude/site8/books"
src, bid, cut = sys.argv[1], sys.argv[2], float(sys.argv[3])
args = sys.argv[4:]
repeat = {int(x) for a in args if a.startswith("--repeat=") for x in a.split("=", 1)[1].split(",")}
args = [a for a in args if not a.startswith("--repeat=")]
out = f"{SITE8}/{bid}"; os.makedirs(out, exist_ok=True)
bypage = {}
for f in sorted(glob.glob(src + "/page*__*.mp3")):
    bypage.setdefault(int(re.search(r"page(\d+)__", f).group(1)), []).append(f)
keep = [int(a) for a in args] or [p for p in sorted(bypage) if p >= 3]
for p in [1] + keep:
    assert len(bypage.get(p, [])) == 1, f"PDF page {p} has {len(bypage.get(p, []))} MP3s - choose by hand"
md5 = {p: hashlib.md5(open(bypage[p][0], "rb").read()).hexdigest() for p in [1] + keep}
groups = {}
for p, h in md5.items():
    groups.setdefault(h, []).append(p)
for h, ps in groups.items():
    if len(ps) > 1:
        assert set(ps) <= repeat, f"identical clips on PDF pages {ps} (md5 {h[:8]}) - list them in --repeat only if they print the same words"
        print(f"repeated clip (allowed by --repeat) on PDF pages {ps}  md5 {h[:8]}")
res = {}
for k, pg in enumerate([1] + keep):
    f = bypage[pg][0]
    name = "title.mp3" if pg == 1 else f"p{k+2}.mp3"
    dst = os.path.join(out, name)
    if pg == 1:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f, "-t", f"{cut:.2f}", "-af", f"afade=t=out:st={cut-0.08:.2f}:d=0.08",
                        "-ac", "1", "-ar", "44100", "-b:a", "80k", dst], check=True)
    else:
        shutil.copyfile(f, dst)
    sg, d = segs(load(dst))
    res[name] = [max(0.02, round(sg[0][0], 2)), round(sg[-1][1], 2)]
    print(f"{name:10s} <- pdf p{pg:<3d} dur {d:4.2f} speech {res[name]}  md5 {md5[pg][:8]}  segs {sg}")
json.dump(res, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), f"timing8_{bid}.json"), "w"))
