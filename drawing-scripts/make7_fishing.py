"""Fishing with Grandpa — new pictures for Picture books 7th.
Sam (roster boy, in a striped orange T-shirt and a bucket hat) and Grandpa (roster grandpa in a green
checked shirt and a cap) dig worms, carry the poles, row out onto the big lake, bait their hooks, cast and
wait; a big silver fish jumps and Sam pulls it into the boat.  At home Grandpa cleans it, Grandma cooks it
and they all eat it together.  Rods and the dock are borrowed from make6_grandpa.py, the rowboat from make_coast.py.
Moving parts: eyes blink, floats bob, ripples drift, the fish flips (wag), steam rises."""
from b7lib import *

_g = borrow7("make6_grandpa.py", ["rod", "dock"])
rod, dock = _g["rod"], _g["dock"]
rowboat = borrow7("make_coast.py", ["rowboat"])["rowboat"]

SAM_COL = dict(shirt="#ff8a1f", pants="#3f6fb5", shoes="#ffffff")
GP_COL = dict(shirt="#3fbf7f", pants="#6b5a4a", shoes="#5a3a24")
STRIPES = "".join(f'<path d="M-66 {yy} H66" stroke="#fff" stroke-width="7"/>' for yy in (-350, -322, -294))
CHECKS = "".join(f'<path d="M{xx} -380 V-240" stroke="#2f9f6a" stroke-width="6"/>' for xx in (-40, -10, 20, 50)) + "".join(f'<path d="M-66 {yy} H66" stroke="#2f9f6a" stroke-width="6"/>' for yy in (-350, -310, -270))

def buckethat(c="#ffd23f"):
    return f'<path d="M-90 -40 Q-80 -110 0 -112 Q80 -110 90 -40 Z" fill="{c}" {O}/><path d="M-130 -40 Q0 -70 130 -40 Q0 -20 -130 -40 Z" fill="{c}" {O}/>'

def capgreen():
    return f'<path d="M-90 -40 Q-86 -116 0 -118 Q86 -116 90 -40 Z" fill="#2f5bd9" {O}/><path d="M60 -48 Q140 -50 150 -30 Q110 -24 60 -34 Z" fill="#2f5bd9" {O}/>'

def sam(x, y, s=.6, expr="happy", wave=False, over=""):
    return person("sam", x, y, s, expr, hat=buckethat(), wave=wave, colors=SAM_COL, over=STRIPES + over)

def gpa(x, y, s=.66, expr="happy", wave=False, over=""):
    return person("grandpa", x, y, s, expr, hat=capgreen(), wave=wave, colors=GP_COL, over=CHECKS + over)

def bigfish(x, y, s=1, rot=0, flip=False):
    return part("wag", f'<g transform="translate({x} {y}) rotate({rot})">{fish(0, 0, s, "#9fb3c8", "#dfe8f0", flip)}</g>', "50% 50%")

def lake(sky="#cdeeff", wy=330):
    return (f'<rect width="600" height="600" fill="{sky}"/>' + "".join(f'<circle cx="{x}" cy="{wy - 10}" r="{r}" fill="#4fae4a" {O4}/>' for x, r in ((30, 60), (120, 45), (230, 55), (370, 50), (480, 65), (590, 50)))
            + f'<rect y="{wy}" width="600" height="{600 - wy}" fill="#5ab8e6"/><path d="M0 {wy} H600" stroke="{K}" stroke-width="6"/>'
            + part("drift", "".join(f'<path d="M{x} {yy} q20 -10 40 0 t40 0" fill="none" stroke="#fff" stroke-width="5" opacity=".7"/>' for x, yy in ((40, wy + 60), (380, wy + 90), (180, wy + 180), (460, wy + 220)))))

def bobber(x, y):
    return part("bob", f'<circle cx="{x}" cy="{y}" r="12" fill="#ef4b3c" {O4}/><path d="M{x - 12} {y} H{x + 12}" stroke="#fff" stroke-width="4"/>') + f'<ellipse cx="{x}" cy="{y + 10}" rx="26" ry="6" fill="none" stroke="#fff" stroke-width="3"/>'

def wormcan(x, y):
    return f'<rect x="{x - 34}" y="{y - 60}" width="68" height="60" rx="6" fill="#9aa8b8" {O4}/><ellipse cx="{x}" cy="{y - 60}" rx="34" ry="10" fill="#7a4a22" {O4}/>' + worm(x - 6, y - 70, .4) + worm(x + 14, y - 66, .35)

def boat_with(x, y, s=1, front="", back=""):
    """a rowboat with people sitting in it (their legs hidden): back is drawn before the boat, front after"""
    return back + rowboat(x, y, s) + front

def seated(who_fn, x, y, s, cid, **kw):
    """a person sitting in the boat: only the part above the boat side shows"""
    return cut_below(who_fn(x, y + 240 * s, s, **kw), y, cid)

P = {}
# cover: Sam pulls up a big jumping fish from the boat while Grandpa cheers
P["cover"] = svg("#cdeeff", lake() + boat_with(330, 470, 1.4, back=seated(gpa, 400, 430, .5, "cvg", expr="excited") + seated(sam, 270, 430, .46, "cvs", expr="excited"))
    + rod(250, 380, 140, 170) + f'<path d="M140 170 Q120 220 110 250" fill="none" stroke="{K}" stroke-width="3"/>' + bigfish(110, 280, 1.1, -60) + splash(110, 360, .8))

# p3 on the porch steps: Grandpa and Sam with their poles, a fish sign on the door
porch = (f'<rect width="600" height="600" fill="#fff1d6"/><rect x="0" y="0" width="600" height="420" fill="#ffd27a"/>' + "".join(f'<path d="M0 {y} H600" stroke="#e8b45a" stroke-width="4"/>' for y in range(40, 420, 40))
         + f'<rect x="420" y="120" width="140" height="300" fill="#2f9be1" {O}/><circle cx="440" cy="280" r="8" fill="#ffd23f" {O4}/>' + fish(490, 200, .5, "#ef8a3a", "#ffd23f")
         + f'<rect y="420" width="600" height="180" fill="#c98a4b"/><path d="M0 420 H600 M0 500 H600" stroke="{K}" stroke-width="6"/>')
P["p3"] = svg("#fff1d6", porch + gpa(190, 590, .66, "smile") + sam(330, 590, .58, "happy") + rod(380, 470, 470, 60) + rod(250, 450, 150, 70) + heart(300, 120, .6))

# p4 Grandpa digs up worms in the garden; Sam carries the poles
P["p4"] = svg("#dff3ff", yard("#dff3ff", 420) + house(380, 420, 200, 150, "#fff", "#7c9cf0") + f'<ellipse cx="200" cy="520" rx="120" ry="30" fill="#7a4a22" {O}/>'
    + gpa(180, 590, .62, "lookdown", over=f'<path d="M92 -226 L130 -80" stroke="{K}" stroke-width="10"/><path d="M110 -90 l40 10 l-10 40 l-40 -10 Z" fill="#9aa8b8" {O4}/>') + wormcan(330, 560)
    + worm(220, 520, .5) + sam(470, 590, .55) + rod(430, 450, 300, 280) + rod(440, 455, 330, 260))

# p5 they push off from the dock in the rowboat onto the big lake
P["p5"] = svg("#cdeeff", lake() + dock(-20, 470, 260) + boat_with(400, 450, 1.1, back=seated(gpa, 450, 410, .42, "p5g") + seated(sam, 350, 410, .4, "p5s"))
    + f'<path d="M420 390 L520 480" stroke="{K}" stroke-width="10"/><path d="M420 390 L520 480" stroke="#c98a4b" stroke-width="5"/><ellipse cx="530" cy="490" rx="26" ry="10" fill="#c98a4b" {O4}/>')

# p6 out on the lake they get the fishing poles ready
P["p6"] = svg("#cdeeff", lake() + boat_with(300, 500, 1.6, back=seated(sam, 210, 450, .55, "p6s", expr="happy") + seated(gpa, 400, 450, .58, "p6g", expr="smile"))
    + rod(240, 400, 120, 120) + rod(370, 400, 500, 110))

# p7 on the dock Grandpa holds up a wriggly worm and a hook while Sam watches
worm_hook = (f'<path d="M110 -250 q-8 24 4 40 q12 16 0 32" fill="none" stroke="{K}" stroke-width="14" stroke-linecap="round"/><path d="M110 -250 q-8 24 4 40 q12 16 0 32" fill="none" stroke="#ff8fa3" stroke-width="8" stroke-linecap="round"/>'
             f'<path d="M150 -330 V-200 q0 20 -18 20 q-14 0 -14 -14" fill="none" stroke="#9aa8b8" stroke-width="6"/>')
P["p7"] = svg("#cdeeff", lake() + dock(-20, 500, 640) + gpa(220, 520, .78, "smile", wave=False, over=worm_hook) + sam(430, 520, .66, "lookdown") + rod(470, 400, 560, 80))

# p8 the worms are on the hooks: they toss their lines out into the water
P["p8"] = svg("#cdeeff", lake() + boat_with(220, 480, 1.1, back=seated(gpa, 270, 440, .42, "p8g") + seated(sam, 170, 440, .4, "p8s"))
    + rod(270, 400, 380, 250) + rod(180, 400, 320, 230) + f'<path d="M380 250 Q470 280 500 400 M320 230 Q400 300 420 430" fill="none" stroke="{K}" stroke-width="3"/>'
    + bobber(500, 400) + bobber(420, 430) + splash(500, 410, .4))

# p9 they wait for the fish to bite; the floats bob on the water
P["p9"] = svg("#cdeeff", lake() + boat_with(160, 500, 1.3, back=seated(sam, 130, 450, .5, "p9s", expr="lookup") + seated(gpa, 240, 450, .5, "p9g", expr="sleepy"))
    + rod(160, 400, 330, 220) + f'<path d="M330 220 Q420 240 450 420" fill="none" stroke="{K}" stroke-width="3"/>' + bobber(450, 420) + zzz(320, 320, .6))

# p10 a big fish jumps and bites Sam's hook with a splash
P["p10"] = svg("#cdeeff", lake() + boat_with(450, 490, 1.0, back=seated(sam, 420, 450, .4, "p10s", expr="excited") + seated(gpa, 510, 450, .4, "p10g", expr="excited"))
    + rod(410, 410, 280, 220) + f'<path d="M280 220 Q220 230 190 260" fill="none" stroke="{K}" stroke-width="3"/>' + bigfish(170, 280, 1.2, -40) + splash(170, 400, 1))

# p11 Sam pulls the big fish into the boat; Grandpa holds out the net
net = (f'<path d="M520 250 L400 215" stroke="{K}" stroke-width="10"/><path d="M520 250 L400 215" stroke="#c98a4b" stroke-width="5"/><ellipse cx="360" cy="215" rx="50" ry="30" fill="none" stroke="{K}" stroke-width="5"/>'
       f'<path d="M320 215 Q360 290 400 215" fill="#fff" fill-opacity=".4" stroke="{K}" stroke-width="3"/>')
P["p11"] = svg("#cdeeff", lake() + boat_with(330, 520, 1.6, back=seated(sam, 250, 470, .55, "p11s", expr="excited") + seated(gpa, 430, 470, .55, "p11g", expr="excited"))
    + rod(270, 420, 200, 90) + f'<path d="M200 90 Q260 100 300 130" fill="none" stroke="{K}" stroke-width="3"/>' + net + bigfish(340, 160, .9, 40))

# p12 home again: Grandma brings the cooked fish to the table and everyone eats
dinner = (f'<ellipse cx="300" cy="430" rx="150" ry="40" fill="#fff" {O}/><path d="M190 420 Q300 360 410 420 Q300 460 190 420 Z" fill="#e8a05a" {O4}/>'
          + "".join(f'<circle cx="{x}" cy="{y}" r="10" fill="{c}" {O4}/>' for x, y, c in ((220, 440, "#5bbf4a"), (380, 440, "#ef4b3c"), (250, 455, "#ffd23f"), (350, 455, "#5bbf4a")))
          + part("bob", f'<path d="M260 360 q-12 -30 0 -60 M300 350 q-12 -30 0 -60 M340 360 q-12 -30 0 -60" fill="none" stroke="#fff" stroke-width="7"/>'))
P["p12"] = svg("#fff4e0", room("#fff4e0", "#c9a77a", 470, None) + cut_below(grandma(300, 600, .7, "smile"), 420, "gm12") + cut_below(gpa(500, 600, .62, "smile"), 430, "gp12")
    + cut_below(sam(100, 610, .58, "excited"), 430, "sm12") + table(300, 600, 560, 170, "#e8b468", "#ffe0e0") + dinner)

save("fishing-with-grandpa", P)
