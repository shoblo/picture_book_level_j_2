"""check10.py [1|2] [book-id ...] : honest, non-listening checks of the Picture books 10th clips against books10.py.
For every page: the clip exists, its speech length, syllables per second of voiced time (pauses left out) (rough vowel-group count;
flags < 2.0 or > 6.5 when the text has at least MIN_SYL syllables - very short texts like a one-word title
are naturally slow), and duplicate clips (md5) inside a book (allowed only where the printed words are the same). It cannot tell whether the voice says the right words."""
import sys, os, json, hashlib, re
import books10
from segs import load, segs
H = os.path.dirname(os.path.abspath(__file__))
PART = sys.argv[1] if len(sys.argv) > 1 and sys.argv[1] in ("1", "2") else "1"
BOOKS = books10.BOOKS if PART == "1" else books10.BOOKS_B
SITE10 = "/home/claude/site10/books" if PART == "1" else "/home/claude/site10b/books"
LOW, HIGH, MIN_SYL = 2.0, 6.5, 4
ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()
def say_number(n):
    """0..9999 in words, so numbers printed as digits are counted as they are spoken (years such as 2012 the
    way they are usually read: "twenty twelve")"""
    if n >= 1000: return say_number(n // 100) + " " + (say_number(n % 100) if n % 100 else "hundred")
    if n < 20: return ONES[n]
    if n < 100: return TENS[n // 10] + ("" if n % 10 == 0 else " " + ONES[n % 10])
    return ONES[n // 100] + " hundred" + ("" if n % 100 == 0 else " " + say_number(n % 100))
def syllables(text):
    text = re.sub(r"\d+", lambda m: say_number(int(m.group())), text)
    return sum(max(1, len(re.findall(r"[aeiouy]+", w)) - (w.endswith("e") and len(re.findall(r"[aeiouy]+", w)) > 1)) for w in re.findall(r"[a-z]+", text.lower()))
want = {a for a in sys.argv[1:] if a not in ("1", "2")}
bad = 0
for bid, title, pages in BOOKS:
    if want and bid not in want:
        continue
    tm = json.load(open(f"{H}/timing10_{bid}.json"))
    auds = ["title.mp3"] + [f"p{i}.mp3" for i in range(3, 3 + len(pages) - 1)]
    seen, texts = {}, {}
    for (text, _), au in zip(pages, auds):
        if tm[au] is None:                     # silent cover (the PDF has no title clip)
            print(f"{bid:26s} {au:9s} no recording - silent cover"); continue
        f = f"{SITE10}/{bid}/{au}"
        h = hashlib.md5(open(f, "rb").read()).hexdigest()
        dup = seen.get(h); seen.setdefault(h, au); texts[au] = text
        s, e = tm[au]; n = syllables(text); voiced = sum(b - a for a, b in segs(load(f))[0]); rate = n / max(voiced, .1)
        same_words = dup and texts[dup] == text                  # a refrain printed word for word: one recording is right
        flag = ("DUPLICATE of " + dup if dup and not same_words else
                "SUSPECT rate" if n >= MIN_SYL and not LOW <= rate <= HIGH else
                "ok (same words and clip as " + dup + ")" if dup else "ok")
        bad += not flag.startswith("ok")
        print(f"{bid:26s} {au:9s} speech {e - s:5.2f}s voiced {voiced:5.2f}s  syllables {n:2d}  {rate:4.2f}/s  {flag}")
    assert len(tm) == len(pages), f"{bid}: {len(tm)} clips for {len(pages)} pages"
print("flags:", bad)
