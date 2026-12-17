"""Smaller and Smaller — new pictures for Picture books 9th part 2.
Cow (make8_food.cow8), Goat (make_farm3.goat), Duck (b5lib.duck) and a new pink Pig drawn here stand on a hill and
look across a field at a barn on the other hill (make6_farms.barn).  The joke of the book is perspective: the
farther an animal runs, the smaller it is drawn; when Cow runs over, the barn grows big.  A dashed path shows
the way across the field; little "?" bubbles show Cow wondering.
Moving parts: eyes blink, tails wag, Duck's wings flap, clouds drift, the dashed path drifts.  The sun never
moves."""
from b9blib import *

cow8 = borrow9("make8_food.py", ["cow8"])["cow8"]
goat = borrow9("make_farm3.py", ["goat"])["goat"]
barn = borrow9("make6_farms.py", ["barn"])["barn"]

def pig(x, y, s=1, flip=False):
    """a pink pig, side view facing right, feet at x,y (about 170 tall, 260 long at s=1)"""
    f = -1 if flip else 1
    legs = "".join(f'<rect x="{lx}" y="-50" width="28" height="52" rx="10" fill="#f49ab4" {O4}/>' for lx in (-90, -50, 40, 76))
    return (f'<g transform="translate({x} {y}) scale({s * f} {s})">' + part("wag", f'<path d="M-120 -100 q-30 -10 -20 -30 q14 -10 10 10" fill="none" stroke="{K}" stroke-width="6"/>', "100% 50%")
            + legs + f'<ellipse cx="0" cy="-100" rx="125" ry="70" fill="#ffb3c8" {O}/><ellipse cx="110" cy="-120" rx="58" ry="52" fill="#ffb3c8" {O}/>'
            f'<path d="M90 -170 l-14 -34 l34 18 Z M130 -168 l10 -34 l14 32 Z" fill="#f49ab4" {O4}/><ellipse cx="164" cy="-112" rx="24" ry="20" fill="#f49ab4" {O4}/>'
            f'<circle cx="158" cy="-114" r="5" fill="{K}"/><circle cx="172" cy="-110" r="5" fill="{K}"/>'
            + part("blink", f'<circle cx="122" cy="-140" r="8" fill="{K}"/>') + f'<path d="M110 -92 q14 10 30 0" fill="none" stroke="{K}" stroke-width="4"/></g>')

def scene(near="#8bd46a", far="#7cc75a", sky="#cfeeff", barn_s=.35, barn_x=470, barn_y=330, path=True):
    """the near hill (left, bottom), the field and the far hill with the barn"""
    g = f'<rect width="600" height="600" fill="{sky}"/>' + sun(90, 80, 34) + part("drift", cloud(300, 90, .5))
    g += f'<path d="M260 380 Q470 250 640 330 V610 H260 Z" fill="{far}" {O}/>' + barn(barn_x, barn_y, barn_s)
    g += f'<path d="M-10 380 Q300 420 610 380 V610 H-10 Z" fill="#a8dc7a" {O}/>'
    if path:
        g += part("drift", f'<path d="M150 520 Q300 440 450 350" fill="none" stroke="#c9a24a" stroke-width="8" stroke-dasharray="14 12" stroke-linecap="round"/>')
    g += f'<path d="M-10 470 Q160 400 330 470 L330 610 H-10 Z" fill="{near}" {O}/>'
    return g

def wonder(x, y):
    return f'<circle cx="{x}" cy="{y}" r="26" fill="#ffffff" {O4}/><text x="{x}" y="{y + 12}" text-anchor="middle" font-size="34" fill="#7c4dff" {FONT}>?</text>'

P = {}
# cover: the four friends on their hill, the barn small on the far hill
P["cover"] = svg("#cfeeff", scene() + cow8(130, 560, .45, flip=True) + goat(240, 520, .4) + duck(360, 585, .4) + pig(300, 560, .4, flip=True))

# p3 the farm animals were standing on a hill; Goat said, "Look at that little barn on the other hill"
P["p3"] = svg("#cfeeff", scene(path=False) + cow8(110, 580, .45, flip=True) + goat(250, 520, .45) + duck(330, 585, .4) + pig(220, 590, .38))

# p4 "I think I will go to the barn," said Goat
P["p4"] = svg("#cfeeff", scene() + cow8(110, 590, .42, flip=True) + goat(270, 510, .5) + pig(200, 600, .34))

# p5 Goat ran down the hill and across a field: "Oh no, Goat is shrinking," said Cow
P["p5"] = svg("#cfeeff", scene() + cow8(110, 590, .45, flip=True) + duck(250, 585, .38) + goat(340, 460, .25))

# p6 Goat ran farther ... shrinking more ... "now Goat has disappeared," said Cow
P["p6"] = svg("#cfeeff", scene() + cow8(110, 590, .45, flip=True) + goat(420, 370, .08) + wonder(220, 420))

# p7 "I will fly to the barn to find Goat," said Duck; Duck is shrinking, too
P["p7"] = svg("#cfeeff", scene() + cow8(110, 590, .45, flip=True) + pig(230, 600, .34) + part("flap", duck(340, 300, .22), "50% 50%"))

# p8 Duck flew farther: "Oh no, now Duck has disappeared," said Cow
P["p8"] = svg("#cfeeff", scene() + cow8(110, 590, .45, flip=True) + pig(230, 600, .34) + duck(440, 260, .06) + wonder(220, 420))

# p9 "I will run to the barn and find Goat and Duck," said Pig; Pig ran to the barn
P["p9"] = svg("#cfeeff", scene() + cow8(110, 590, .45, flip=True) + pig(270, 520, .36))

# p10 "Oh no, Pig is shrinking, too"; Pig ran farther and farther; "now Pig has disappeared"
P["p10"] = svg("#cfeeff", scene() + cow8(110, 590, .45, flip=True) + pig(360, 450, .14) + pig(430, 375, .06) + wonder(220, 420))

# p11 "I'd better go find Pig, Duck, and Goat," she said; Cow began to run toward the barn, down the hill
P["p11"] = svg("#cfeeff", scene() + cow8(250, 520, .45, flip=True))

# p12 the barn began to get bigger as Cow ran across the field; the barn became bigger and bigger
P["p12"] = svg("#cfeeff", scene(barn_s=.6, barn_x=430, barn_y=380, path=False) + cow8(250, 590, .5, flip=True))

# p13 Cow reached the barn; she could see it was a very big barn
P["p13"] = svg("#cfeeff", f'<rect width="600" height="600" fill="#cfeeff"/>' + sun(90, 80, 34) + f'<path d="M-10 500 Q300 480 610 500 V610 H-10 Z" fill="#8bd46a" {O}/>'
    + barn(330, 510, 1.15) + cow8(120, 590, .45, flip=True))

# p14 Cow saw Pig, Duck and Goat; they were the right size now that she was near them again
P["p14"] = svg("#cfeeff", f'<rect width="600" height="600" fill="#cfeeff"/>' + sun(90, 80, 34) + f'<path d="M-10 480 Q300 460 610 480 V610 H-10 Z" fill="#8bd46a" {O}/>'
    + barn(450, 480, .8) + cow8(120, 590, .45, flip=True) + goat(300, 560, .4) + pig(470, 590, .36, flip=True) + duck(220, 590, .4) + heart(300, 160, .7))

save("smaller-and-smaller", P)
