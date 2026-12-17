"""Terell's Taste Buds — new pictures for Picture books 9th part 2.
Terell is roster boy Leo; Grandma Kay is b6lib's granny; the rest of the family are roster grown-ups and kids.
New props: a cereal bowl with a banana, a peanut-butter-and-grape-jelly sandwich, a plate of buttery pasta with
cheese, a long Thanksgiving table (busts clipped at the table top, part 1's at_table), part 1's turkey, potatoes,
beans and stuffing helpers, baked apples, sweet potatoes, a gift box (b4lib.gift), a "Yum!" bubble, and a
tongue whose taste buds wake up (little faces opening their eyes).
Moving parts: eyes blink, steam bobs, stars and the taste buds twinkle, hearts bob.  No sun in this book."""
from b9blib import *

_T = borrow9("make9_thanksgiving.py", ["turkey", "beanpot", "potatoes", "at_table"])
turkey, beanpot, potatoes, at_table = _T["turkey"], _T["beanpot"], _T["potatoes"], _T["at_table"]
bubble_say = borrow9("make5_swamp.py", ["bubble_say"])["bubble_say"]
stuffing = borrow9("make9b_maria.py", ["stuffing"])["stuffing"]
TERELL = "leo"

def kitchen(wall="#fff1d6"):
    return f'<rect width="600" height="600" fill="{wall}"/><rect y="470" width="600" height="140" fill="#d9a066" {O}/><rect x="40" y="60" width="160" height="130" rx="8" fill="#cfeaff" {O}/><path d="M120 60 V190 M40 125 H200" stroke="#ffffff" stroke-width="8"/>'

def tabletop(y=470):
    return f'<rect x="-10" y="{y}" width="620" height="30" fill="#c98a4b" {O}/><rect x="-10" y="{y + 30}" width="620" height="110" fill="#a0683a" {O}/>'

def seated(who, x, s, expr, cut=470, cid="sd", **k):
    """a person sitting at a table: clipped at the table top"""
    return f'<clipPath id="{cid}"><rect x="0" y="0" width="600" height="{cut}"/></clipPath><g clip-path="url(#{cid})">{person(who, x, cut + 200 * s, s, expr, **k)}</g>'

def cerealbowl(x, y, s=1):
    flakes = "".join(f'<ellipse cx="{fx}" cy="{fy}" rx="10" ry="6" fill="#e8a84a" {O4}/>' for fx, fy in ((-40, -36), (-14, -44), (14, -38), (40, -32), (0, -30)))
    return f'<g transform="translate({x} {y}) scale({s})">{flakes}<path d="M-70 -30 H70 Q66 30 0 34 Q-66 30 -70 -30 Z" fill="#2f9be1" {O}/><path d="M-70 -30 Q0 -20 70 -30" fill="none" stroke="#ffffff" stroke-width="6"/></g>'

def pbj(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-70 0 L70 0 L0 -90 Z" fill="#f2d39a" {O}/><path d="M-56 -8 L56 -8" stroke="#8a3a7a" stroke-width="10"/><path d="M-50 -16 L50 -16" stroke="#c98a4b" stroke-width="8"/>'
            f'<path d="M-76 6 L76 6 L0 -84 Z" fill="none" stroke="{K}" stroke-width="5"/></g>')

def pastaplate(x, y, s=1):
    noodles = "".join(f'<path d="M{nx} -20 q10 -20 20 0 t20 0" fill="none" stroke="#ffe08a" stroke-width="9" stroke-linecap="round"/>' for nx in (-50, -20, 10))
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="90" ry="26" fill="#ffffff" {O}/><ellipse cx="0" cy="-16" rx="60" ry="26" fill="#ffe08a" {O4}/>{noodles}'
            f'<path d="M-20 -40 l10 -16 l10 16 Z M10 -36 l8 -12 l8 12 Z" fill="#ffd23f" {O4}/>' + part("bob", '<path d="M-20 -66 q-8 -14 0 -28 M20 -66 q8 -14 0 -28" fill="none" stroke="#ffffff" stroke-width="5" opacity=".9"/>') + '</g>')

def bakedapples(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-70" y="-14" width="140" height="22" rx="8" fill="#c9ced6" {O}/>' + "".join(f'<circle cx="{ax}" cy="-34" r="24" fill="#c0392b" {O4}/><path d="M{ax} -58 v-12" stroke="#5a3414" stroke-width="5"/>' for ax in (-36, 0, 36)) + '</g>'

def sweetpotatoes(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="80" ry="22" fill="#ffffff" {O}/>' + "".join(f'<ellipse cx="{px}" cy="-18" rx="28" ry="18" fill="#ff8a1f" {O4}/>' for px in (-38, 0, 38)) + '</g>'

def wakingtongue(x, y, s=1, awake=True):
    buds = ""
    for bx, by in ((-50, -10), (0, -24), (50, -10), (-26, 24), (26, 24)):
        if awake:
            buds += part("twinkle", f'<circle cx="{bx}" cy="{by}" r="14" fill="#ff9fb0" stroke="#d9465f" stroke-width="3"/><circle cx="{bx - 5}" cy="{by - 2}" r="3" fill="{K}"/><circle cx="{bx + 5}" cy="{by - 2}" r="3" fill="{K}"/><path d="M{bx - 5} {by + 5} q5 5 10 0" fill="none" stroke="{K}" stroke-width="2"/>')
        else:
            buds += f'<circle cx="{bx}" cy="{by}" r="14" fill="#ff9fb0" stroke="#d9465f" stroke-width="3"/><path d="M{bx - 8} {by} q4 3 8 0 M{bx} {by} q4 3 8 0" fill="none" stroke="{K}" stroke-width="2"/>'
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-110 -70 H110 V20 Q110 110 0 110 Q-110 110 -110 20 Z" fill="#ff7a9a" {O}/>{buds}</g>'

P = {}
# cover: Terell at the Thanksgiving table, surprised by a fork full of food, Grandma Kay smiling
P["cover"] = svg("#fff1d6", kitchen() + seated(TERELL, 200, .6, "excited", cid="c0") + f'<clipPath id="c0g"><rect x="0" y="0" width="600" height="470"/></clipPath><g clip-path="url(#c0g)">{granny(430, 600, .62, "smile")}</g>'
    + tabletop() + turkey(300, 500, .5) + sweetpotatoes(110, 490, .6) + bakedapples(500, 494, .6))

# p3 Terell was a fussy eater; he ate the same thing every day
P["p3"] = svg("#fff1d6", kitchen() + seated(TERELL, 300, .62, "mad", cid="c3") + tabletop() + pastaplate(300, 486, .8))

# p4 cereal and a banana for breakfast; a peanut butter and grape jelly sandwich for lunch
P["p4"] = svg("#fff6d8", f'<rect width="600" height="600" fill="#fff6d8"/>' + f'<rect x="20" y="80" width="270" height="440" rx="24" fill="#ffe9c8" {O}/><rect x="310" y="80" width="270" height="440" rx="24" fill="#e8f0ff" {O}/>'
    + cerealbowl(155, 340, 1.2) + banana(155, 440, .9) + pbj(445, 380, 1.3) + sun(155, 150, 30) + sun(445, 150, 30))

# p5 pasta with butter and cheese for dinner; but Terell's eating habits were about to change
P["p5"] = svg("#2a2e5e", f'<rect width="600" height="600" fill="#2a2e5e"/>' + moon(500, 90, 34) + f'<rect y="430" width="600" height="180" fill="#c98a4b" {O}/>'
    + seated(TERELL, 300, .66, "happy", cut=430, cid="c5") + f'<rect x="-10" y="430" width="620" height="30" fill="#a0683a" {O}/>' + pastaplate(300, 500, 1.1))

# p6 it happened one Thanksgiving (the family arrives at Grandma Kay's door)
P["p6"] = svg("#ffe2b0", f'<rect width="600" height="600" fill="#ffe2b0"/>' + house(300, 470, 260, 220, "#f2c98a", "#8a3a2a", "#c0392b") + f'<path d="M-10 470 H610 V610 H-10 Z" fill="#c9a24a" {O}/>'
    + part("drift", "".join(f'<path d="M{lx} {ly} q10 -16 20 0 q-10 16 -20 0 Z" fill="{c}" {O4}/>' for lx, ly, c in ((80, 120, "#ff8a1f"), (200, 200, "#ef4b3c"), (520, 80, "#ffd23f"))))
    + person("mom", 110, 600, .55, "happy") + person(TERELL, 220, 600, .42, "happy"))

# p7 Terell looked at all the food: there was no pasta with butter and cheese!
P["p7"] = svg("#fff1d6", kitchen() + seated(TERELL, 300, .6, "scared", cid="c7") + tabletop() + turkey(300, 500, .5) + beanpot(90, 510, .45) + sweetpotatoes(500, 494, .6))

# p8 the family started to pass the turkey and mashed potatoes
diners8 = bust("dad", 110, 300, .4, "happy") + bust(TERELL, 300, 320, .38, "sorry") + bust("aunt", 490, 300, .4, "happy")
P["p8"] = svg("#fff1d6", kitchen() + at_table(diners8, 420, 10, 590, "t8", "#ffffff") + turkey(200, 470, .45) + potatoes(420, 470, .6))

# p9 they passed the beans and baked apples, the stuffing and sweet potatoes
diners9 = bust("uncle", 110, 300, .4, "happy") + bust(TERELL, 300, 320, .38, "sorry") + bust("mom", 490, 300, .4, "smile")
P["p9"] = svg("#fff1d6", kitchen() + at_table(diners9, 420, 10, 590, "t9", "#ffffff") + beanpot(80, 480, .4) + bakedapples(220, 470, .55) + stuffing(380, 470, .55) + sweetpotatoes(520, 470, .5))

# p10 "Grandma Kay, do you have any pasta with butter and cheese?" "No," she said
P["p10"] = svg("#fff1d6", kitchen() + person(TERELL, 170, 600, .6, "sorry") + granny(410, 600, .74, "smile"))

# p11 "I do have a gift for you. You must taste all the food to get it." Terell didn't want to taste the food
P["p11"] = svg("#fff1d6", kitchen() + person(TERELL, 170, 600, .6, "mad") + granny(410, 600, .74, "happy", over=gift(-92, -230, .8, "#7c4dff", "#ffd23f")))

# p12 but he did want a gift: he put some food in his mouth and tasted this food and that food
P["p12"] = svg("#fff1d6", kitchen() + seated(TERELL, 300, .62, "excited", cid="c12") + tabletop() + bakedapples(110, 500, .55) + potatoes(300, 500, .5) + sweetpotatoes(490, 494, .55))

# p13 "Yum!" he shouted
P["p13"] = svg("#ffe6f0", f'<rect width="600" height="600" fill="#ffe6f0"/>' + part("twinkle", stars([(80, 100, .7), (520, 120, .7), (500, 400, .5)], "#ffd23f"))
    + person(TERELL, 260, 600, .78, "excited", wave="both") + bubble_say(430, 150, "Yum!", 64, 200))

# p14 "It looks like your taste buds are now awake," said Grandma Kay. "This is my gift to you!"
P["p14"] = svg("#fff1d6", kitchen() + granny(130, 600, .7, "happy") + wakingtongue(400, 300, 1.1, awake=True) + heart(400, 110, .7))

# p15 Terell never forgot that Thanksgiving; now his taste buds try everything
P["p15"] = svg("#e9f7e0", f'<rect width="600" height="600" fill="#e9f7e0"/>' + seated(TERELL, 300, .62, "excited", cid="c15")
    + tabletop(470) + bakedapples(90, 500, .5) + sweetpotatoes(510, 494, .5) + pastaplate(300, 500, .7))

save("terells-taste-buds", P)
