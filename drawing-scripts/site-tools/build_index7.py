"""build_index7.py : write /home/claude/site7/index.html from index7.template.html + books7.py + timing7_*.json"""
import json, os, re
from books7 import BOOKS
H = os.path.dirname(os.path.abspath(__file__))
SITE = "/home/claude/site7"
TEMPLATE = open(f"{H}/index7.template.html", encoding="utf-8").read()
ANIMS = set(re.findall(r"\.pic\[data-anim=([a-z]+)\]", TEMPLATE))   # whole-picture movements the page knows
out = []
for bid, title, pages in BOOKS:
    tm = json.load(open(f"{H}/timing7_{bid}.json"))
    names = ["cover.svg"] + [f"p{i}.svg" for i in range(3, 3 + len(pages) - 1)]
    auds = ["title.mp3"] + [f"p{i}.mp3" for i in range(3, 3 + len(pages) - 1)]
    pics = open(f"{SITE}/books/{bid}/pictures.js").read()
    rows = []
    for (text, anim), img, au in zip(pages, names, auds):
        assert f'"{img}"' in pics, (bid, img)
        assert os.path.exists(f"{SITE}/books/{bid}/{au}"), (bid, au)
        assert anim in ANIMS, (bid, img, anim, "is not a whole-picture movement in index7.template.html")
        s, e = tm[au]
        rows.append(f'      {{ img: {json.dumps(img)}, text: {json.dumps(text)}, anim: {json.dumps(anim)}, audio: {json.dumps(au)}, speech: [{s:.2f}, {e:.2f}] }}')
    out.append(f'  {{ id: {json.dumps(bid)}, title: {json.dumps(title)}, cover: "cover.svg",\n    pages: [\n' + ",\n".join(rows) + "\n    ] }")
t = TEMPLATE.replace("/*BOOKS*/", ",\n".join(out))
open(f"{SITE}/index.html", "w", encoding="utf-8").write(t)
print("books:", len(BOOKS))
