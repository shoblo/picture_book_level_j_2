"""build_index10.py [1|2] [--two-a-day=YYYY-MM-DD] : write the Picture books 10th site (part 1: /home/claude/site10, part 2: /home/claude/site10b)
from index10.template.html + books10.py (BOOKS for part 1, BOOKS_B for part 2) + timing10_*.json.
Stops with an error if
  - a page asks for a whole-picture movement that is not one of WHOLE (or that the template does not define), or
  - a picture uses a moving-part class (part(cls, ...)) that is not one of PARTS (or that the template does not animate).
("rock", "float", "sway" and "wiggle" are whole-picture movements, never part classes.)
Without --two-a-day the shelf shows every book (SHOW_ALL = true, while building). With --two-a-day=YYYY-MM-DD it sets
SHOW_ALL = false and ROTATION_START to that day (the day of the switch to two books a day)."""
import json, os, re, sys
import books10
H = os.path.dirname(os.path.abspath(__file__))
ARGS = [a for a in sys.argv[1:] if not a.startswith("--")]
OPTS = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith("--"))
assert set(OPTS) <= {"two-a-day"}, f"unknown option(s) {sorted(set(OPTS) - {'two-a-day'})}"
PART = ARGS[0] if ARGS else "1"
SITE, BOOKS, NAME = {"1": ("/home/claude/site10", books10.BOOKS, "Picture books 10th part 1"),
                     "2": ("/home/claude/site10b", books10.BOOKS_B, "Picture books 10th part 2")}[PART]
WHOLE = set("bounce buzz crawl drive float flutter fly glide grow hop march peck peek pulse rock shake stomp sway swim swing turn wiggle wobble".split())
PARTS = set("blink wag flap flapR spin bob twinkle talk tilt drift".split())
TEMPLATE = open(f"{H}/index10.template.html", encoding="utf-8").read()
T_ANIMS = set(re.findall(r"\.pic\[data-anim=([a-z]+)\]", TEMPLATE))   # whole-picture movements the page defines
T_PARTS = set(re.findall(r"\.art svg \.([A-Za-z]+)", TEMPLATE))           # moving-part classes the page animates
assert WHOLE <= T_ANIMS, f"template is missing whole-picture movements {sorted(WHOLE - T_ANIMS)}"
assert PARTS <= T_PARTS, f"template is missing part animations {sorted(PARTS - T_PARTS)}"
ALLOWED_PARTS = PARTS & T_PARTS
bad = [(bid, i, a) for bid, _, pages in BOOKS for i, (_, a) in enumerate(pages) if a not in WHOLE or a not in T_ANIMS]
if bad:
    sys.exit("unsupported whole-picture movement(s): " + ", ".join(f"{bid} page {i + 1}: {a!r}" for bid, i, a in bad)
             + f"\nallowed: {sorted(WHOLE)}")
out = []
for bid, title, pages in BOOKS:
    tm = json.load(open(f"{H}/timing10_{bid}.json"))
    names = ["cover.svg"] + [f"p{i}.svg" for i in range(3, 3 + len(pages) - 1)]
    auds = ["title.mp3"] + [f"p{i}.mp3" for i in range(3, 3 + len(pages) - 1)]
    pics = open(f"{SITE}/books/{bid}/pictures.js", encoding="utf-8").read()
    cover = open(f"{SITE}/books/{bid}/cover.svg", encoding="utf-8").read()
    if len(tm) != len(pages):
        sys.exit(f"{bid}: {len(tm)} clips for {len(pages)} pages")
    used = set(re.findall(r'class=\\"([^"\\]+)', pics)) | set(re.findall(r'class="([^"]+)"', cover))
    used = {c for u in used for c in u.split()}
    odd = sorted(used - ALLOWED_PARTS)
    if odd:
        sys.exit(f"{bid}: moving-part class(es) {odd} are not animated by index.html (allowed: {sorted(ALLOWED_PARTS)})")
    rows = []
    for (text, anim), img, au in zip(pages, names, auds):
        if f'"{img}"' not in pics: sys.exit(f"{bid}: {img} is not in pictures.js")
        if tm[au] is None:                     # no recording for this page (a cover with no title clip): silent card
            if au != "title.mp3": sys.exit(f"{bid}: only the cover may be silent, not {au}")
            rows.append(f'      {{ img: {json.dumps(img)}, text: {json.dumps(text)}, anim: {json.dumps(anim)}, silent: true }}')
            continue
        if not os.path.exists(f"{SITE}/books/{bid}/{au}"): sys.exit(f"{bid}: {au} is missing")
        s, e = tm[au]
        rows.append(f'      {{ img: {json.dumps(img)}, text: {json.dumps(text)}, anim: {json.dumps(anim)}, audio: {json.dumps(au)}, speech: [{s:.2f}, {e:.2f}] }}')
    out.append(f'  {{ id: {json.dumps(bid)}, title: {json.dumps(title)}, cover: "cover.svg",\n    pages: [\n' + ",\n".join(rows) + "\n    ] }")
t = TEMPLATE.replace("/*BOOKS*/", ",\n".join(out)).replace("__SITE_TITLE__", NAME)
if "two-a-day" in OPTS:
    y, m, d = (int(v) for v in OPTS["two-a-day"].split("-"))
    for old, new in (("const SHOW_ALL = true;", "const SHOW_ALL = false;"),
                     ("const ROTATION_START = [2026, 11, 15];", f"const ROTATION_START = [{y}, {m - 1}, {d}];")):
        assert t.count(old) == 1, f"template line not found once: {old}"
        t = t.replace(old, new)
open(f"{SITE}/index.html", "w", encoding="utf-8").write(t)
print(NAME, "books:", len(BOOKS), "- two a day from " + OPTS["two-a-day"] if "two-a-day" in OPTS else "- every book shown")
