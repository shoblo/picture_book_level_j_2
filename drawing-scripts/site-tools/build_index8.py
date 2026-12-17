"""build_index8.py : write /home/claude/site8/index.html from index8.template.html + books8.py + timing8_*.json
Stops with an error if a page asks for a whole-picture movement that index8.template.html does not define,
or if a picture uses a moving-part class (part(cls, ...)) that the template does not animate."""
import json, os, re, sys
from books8 import BOOKS
H = os.path.dirname(os.path.abspath(__file__))
SITE = "/home/claude/site8"
TEMPLATE = open(f"{H}/index8.template.html", encoding="utf-8").read()
ANIMS = set(re.findall(r"\.pic\[data-anim=([a-z]+)\]", TEMPLATE))   # whole-picture movements the page knows
PARTS = set(re.findall(r"\.art svg \.([A-Za-z]+)", TEMPLATE))           # moving-part classes the page animates
bad = [(bid, i, anim) for bid, _, pages in BOOKS for i, (_, anim) in enumerate(pages) if anim not in ANIMS]
if bad:
    sys.exit("unknown whole-picture movement(s) - not in index8.template.html: "
             + ", ".join(f"{bid} page {i + 1}: {a!r}" for bid, i, a in bad) + f"\nknown: {sorted(ANIMS)}")
out = []
for bid, title, pages in BOOKS:
    tm = json.load(open(f"{H}/timing8_{bid}.json"))
    names = ["cover.svg"] + [f"p{i}.svg" for i in range(3, 3 + len(pages) - 1)]
    auds = ["title.mp3"] + [f"p{i}.mp3" for i in range(3, 3 + len(pages) - 1)]
    pics = open(f"{SITE}/books/{bid}/pictures.js").read()
    if len(tm) != len(pages):
        sys.exit(f"{bid}: {len(tm)} clips for {len(pages)} pages")
    odd = sorted(set(re.findall(r'class=\\"([A-Za-z]+)', pics)) - PARTS)
    if odd:
        sys.exit(f"{bid}: moving-part class(es) {odd} are not animated by index8.template.html (known: {sorted(PARTS)})")
    rows = []
    for (text, anim), img, au in zip(pages, names, auds):
        if f'"{img}"' not in pics: sys.exit(f"{bid}: {img} is not in pictures.js")
        if not os.path.exists(f"{SITE}/books/{bid}/{au}"): sys.exit(f"{bid}: {au} is missing")
        s, e = tm[au]
        rows.append(f'      {{ img: {json.dumps(img)}, text: {json.dumps(text)}, anim: {json.dumps(anim)}, audio: {json.dumps(au)}, speech: [{s:.2f}, {e:.2f}] }}')
    out.append(f'  {{ id: {json.dumps(bid)}, title: {json.dumps(title)}, cover: "cover.svg",\n    pages: [\n' + ",\n".join(rows) + "\n    ] }")
t = TEMPLATE.replace("/*BOOKS*/", ",\n".join(out))
open(f"{SITE}/index.html", "w", encoding="utf-8").write(t)
print("books:", len(BOOKS))
