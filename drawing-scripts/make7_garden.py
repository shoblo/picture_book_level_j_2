"""In a Chinese Garden — new pictures for Picture books 7th.
Mia (roster girl) visits a Chinese garden: a round moon gate with no doors, a still pond that mirrors a red
pavilion, a tall holey scholar's rock on a stone stand, willow trees giving shade, and the whole peaceful
garden.  Each page has a small red seal-style tile with the Chinese character the book teaches
(門/門 gate, 水 water, 石 rock, 树 tree) drawn as text, so it uses the reader's own Chinese font.
Moving parts: eyes blink, willow branches sway, ripples drift, lanterns bob."""
from b7lib import *

CJK = "'Noto Serif CJK SC','Noto Serif SC','Songti SC','SimSun','PingFang SC','Microsoft YaHei',serif"

def seal(x, y, ch, word, s=1):
    """a red tile with a white character and the English word under it"""
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-52" y="-52" width="104" height="104" rx="14" fill="#d92f2f" {O}/>'
            f'<text x="0" y="30" text-anchor="middle" font-size="78" font-family="{CJK}" font-weight="700" fill="#fff">{ch}</text>'
            f'<rect x="-52" y="60" width="104" height="34" rx="10" fill="#fff" {O4}/>' + text(0, 86, word, 24) + '</g>')

def wall(y=420, c="#f4efe6"):
    return f'<rect x="-10" y="{y - 180}" width="620" height="180" fill="{c}" {O}/><path d="M-10 {y - 190} H610 L590 {y - 214} H10 Z" fill="#4a5a6a" {O}/>'

def moongate(x, y, r=150, inner=""):
    return (f'<clipPath id="mg"><circle cx="{x}" cy="{y - r}" r="{r}"/></clipPath><g clip-path="url(#mg)">{inner}</g>'
            f'<circle cx="{x}" cy="{y - r}" r="{r}" fill="none" stroke="{K}" stroke-width="6"/><circle cx="{x}" cy="{y - r}" r="{r + 16}" fill="none" stroke="#c9c2b6" stroke-width="20"/>'
            f'<circle cx="{x}" cy="{y - r}" r="{r + 26}" fill="none" stroke="{K}" stroke-width="5"/><rect x="{x - 50}" y="{y - 2 * r - 60}" width="100" height="36" rx="6" fill="#3d3330" {O4}/>')

def pavilion(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-90" y="-130" width="14" height="130" fill="#c0392b" {O4}/><rect x="76" y="-130" width="14" height="130" fill="#c0392b" {O4}/>'
            f'<rect x="-30" y="-130" width="12" height="130" fill="#c0392b" {O4}/><rect x="18" y="-130" width="12" height="130" fill="#c0392b" {O4}/>'
            f'<path d="M-140 -130 Q-100 -140 -80 -180 H80 Q100 -140 140 -130 Q150 -150 160 -150 Q120 -170 100 -210 H-100 Q-120 -170 -160 -150 Q-150 -150 -140 -130 Z" fill="#3d5a4a" {O}/>'
            f'<path d="M-70 -210 L0 -250 L70 -210 Z" fill="#2f4a3a" {O4}/><rect x="-110" y="-10" width="220" height="14" fill="#8a7a6a" {O4}/></g>')

def lantern(x, y):
    return part("bob", f'<path d="M{x} {y - 40} v20" stroke="{K}" stroke-width="3"/><ellipse cx="{x}" cy="{y}" rx="18" ry="22" fill="#ef3b2c" {O4}/><path d="M{x} {y + 22} v14" stroke="#ffd23f" stroke-width="4"/>')

def willow(x, y, s=1):
    strands = "".join(f'<path d="M{dx} -300 Q{dx + 10} -200 {dx - 6} -110" fill="none" stroke="#7cbf3a" stroke-width="14" stroke-linecap="round"/>' for dx in range(-150, 160, 26))
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-20 0 Q-30 -150 0 -300 M10 0 Q30 -150 0 -300" fill="#7a5a3a" stroke="{K}" stroke-width="5"/>'
            f'<path d="M-30 0 Q-20 -160 -10 -300 H14 Q30 -160 30 0 Z" fill="#7a5a3a" {O}/>' + "".join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#9ad66a" {O4}/>' for cx, cy, r in ((-100, -310, 70), (90, -310, 70), (0, -360, 80)))
            + part("tilt", strands, "50% 0%") + '</g>')

def scholar_rock(x, y, s=1):
    holes = "".join(f'<ellipse cx="{dx}" cy="{dy}" rx="{rx}" ry="{ry}" fill="#8f949a" {O4}/>' for dx, dy, rx, ry in ((-20, -330, 16, 24), (30, -270, 20, 14), (-34, -220, 12, 18), (16, -180, 18, 24), (-10, -110, 14, 10)))
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-80 0 H80 L60 -40 H-60 Z" fill="#c9c2b6" {O}/><rect x="-70" y="-60" width="140" height="22" fill="#d9d2c6" {O4}/>'
            f'<path d="M-50 -60 Q-80 -150 -50 -220 Q-90 -300 -40 -380 Q10 -420 50 -370 Q80 -310 50 -250 Q90 -170 50 -60 Z" fill="#c9ccd1" {O}/>{holes}</g>')

def pond(y=420, h=180):
    return (f'<path d="M-10 {y} Q300 {y - 20} 610 {y} V{y + h} H-10 Z" fill="#5ab8c8" {O}/>'
            + part("drift", "".join(f'<path d="M{x} {yy} q20 -8 40 0" fill="none" stroke="#fff" stroke-width="5" opacity=".7"/>' for x, yy in ((60, y + 50), (380, y + 70), (200, y + 120), (470, y + 140)))))

def lily(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><ellipse rx="40" ry="14" fill="#5bbf4a" {O4}/><path d="M-10 -6 L0 -26 L10 -6 Z M-18 -4 L-10 -20 L0 -6 Z M18 -4 L10 -20 L0 -6 Z" fill="#ff9fd0" {O4}/></g>'

def mia(x, y, s=.5, expr="happy", wave=False):
    return person("mia", x, y, s, expr, wave=wave, colors=dict(shirt="#ffd23f", pants="#ef4b3c", shoes="#fff"))

P = {}
# cover: Mia waves through the moon gate, a pavilion and lanterns beyond
P["cover"] = svg("#cfeaff", f'<rect width="600" height="600" fill="#cfeaff"/>' + wall(470) + moongate(300, 470, 150, f'<rect width="600" height="600" fill="#bfe6ff"/>' + willow(220, 470, .7) + pavilion(360, 460, .8) + f'<rect y="440" width="600" height="40" fill="#9ad66a"/>')
    + f'<rect y="470" width="600" height="130" fill="#c9c2b6"/><path d="M0 470 H600" stroke="{K}" stroke-width="6"/>' + lantern(90, 150) + lantern(510, 150) + mia(300, 590, .5, wave=True))

# p3 the gate without doors: Mia walks through the round moon gate
P["p3"] = svg("#cfeaff", f'<rect width="600" height="600" fill="#cfeaff"/>' + wall(460) + moongate(300, 460, 160, f'<rect width="600" height="600" fill="#d7efc8"/>' + willow(330, 460, .8) + f'<rect y="430" width="600" height="40" fill="#9ad66a"/>')
    + f'<rect y="460" width="600" height="140" fill="#c9c2b6"/><path d="M0 460 H600" stroke="{K}" stroke-width="6"/>' + mia(300, 590, .5, "excited") + seal(80, 110, "門", "gate"))

# p4 a lot of water: from a stone bank Mia looks into the pond, smooth as a mirror, that holds the pavilion's reflection
mirror = f'<g transform="translate(0 860) scale(1 -1)" opacity=".45">{pavilion(330, 430, .9)}</g>'
P["p4"] = svg("#dff3ff", f'<rect width="600" height="600" fill="#dff3ff"/>' + willow(80, 430, .8) + pavilion(330, 430, .9) + pond(430, 170) + mirror + lily(130, 520, .9) + lily(520, 560, .7)
    + f'<path d="M450 600 Q460 470 520 450 Q570 440 610 445 V610 Z" fill="#c9c2b6" {O}/>' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="22" ry="10" fill="#b0a898" {O4}/>' for x, y in ((500, 520), (560, 490), (540, 570)))
    + mia(540, 540, .38, "lookdown") + seal(520, 110, "水", "water"))

# p5 a huge rock: it looks so strong it will never fall; Mia stands tall beside it like a strongman
P["p5"] = svg("#fff4e0", f'<rect width="600" height="600" fill="#fff4e0"/>' + wall(470, "#ffe9c4") + f'<rect y="470" width="600" height="130" fill="#c9c2b6"/><path d="M0 470 H600" stroke="{K}" stroke-width="6"/>'
    + scholar_rock(250, 560, 1.1) + person("mia", 470, 590, .5, "excited", wave="both", colors=dict(shirt="#ffd23f", pants="#ef4b3c", shoes="#fff")) + seal(80, 110, "石", "rock"))

# p6 trees: Mia rests in the cool shade under a willow on a sunny day
P["p6"] = svg("#e6f7e0", f'<rect width="600" height="600" fill="#e6f7e0"/>' + sun(530, 80, 44, True) + f'<rect y="460" width="600" height="140" fill="#9ad66a"/><path d="M0 460 H600" stroke="{K}" stroke-width="6"/>'
    + f'<ellipse cx="270" cy="560" rx="200" ry="30" fill="#7cb84a"/>' + willow(270, 540, 1.2) + f'<rect x="300" y="520" width="160" height="16" rx="5" fill="#a8692f" {O4}/><rect x="315" y="536" width="12" height="40" fill="#8a5a33" {O4}/><rect x="433" y="536" width="12" height="40" fill="#8a5a33" {O4}/>'
    + cut_below(mia(380, 610, .44, "smile"), 525, "miaseat") + seal(80, 110, "树", "tree"))

# p7 the whole garden, beautiful and peaceful: water, rocks and trees, with all four tiles in a row
P["p7"] = svg("#dff3ff", f'<rect width="600" height="600" fill="#dff3ff"/>' + wall(360) + willow(90, 380, .6) + pavilion(420, 380, .7) + scholar_rock(250, 400, .45) + pond(380, 220)
    + lily(160, 470, .8) + lily(470, 500, .7) + "".join(seal(x, 520, ch, w, .62) for x, ch, w in ((120, "門", "gate"), (240, "水", "water"), (360, "石", "rock"), (480, "树", "tree"))))

save("in-a-chinese-garden", P)
