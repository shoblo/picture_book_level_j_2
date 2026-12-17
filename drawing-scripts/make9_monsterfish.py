"""A Monster Fish Tale — new pictures for Picture books 9th.
The five monsters of the earlier sites (mon() from make6_snag.py: pink Bonk with antennae, teal Uzzle with curly
orange horns, green Lurk, purple Jupe, orange Snag) go fishing.  New here: fishing rods with a line, bobber
and catch (shoe, pond weeds, tin can, rusty bucket, fish), a pond bank with cattails and lily pads, a worm-digging
meadow, a raspberry wood with nuts and ladybugs.  Moving parts: eyes blink, tails wag, bobbers bob, flies
buzz, tummy-grumble lines drift, the fish flips its tail, ripples drift.  The sun never moves."""
from b9lib import *

mon = borrow9("make6_snag.py", ["mon", "MON"])["mon"]

DOWN, OUT, UP2 = ((-80, -100), (80, -100)), ((-150, -210), (150, -210)), ((-100, -360), (100, -360))

def pond(sky="#bfe9ff", wy=330, sun_at=(520, 80)):
    """sky, far hills, the pond as a wide band from wy to about wy+150, and a grass bank in front (feet go below wy+170)"""
    g = [f'<rect width="600" height="600" fill="{sky}"/>']
    if sun_at:
        g.append(sun(*sun_at, 38))
    g.append(part("drift", cloud(150 if not sun_at or sun_at[0] > 300 else 420, 80, .55)))
    g.append(f'<path d="M-10 {wy + 10} Q60 {wy - 80} 140 {wy - 40} Q220 {wy - 110} 320 {wy - 50} Q420 {wy - 120} 520 {wy - 40} Q580 {wy - 80} 610 {wy - 50} V{wy + 20} H-10 Z" fill="#5fae5a" {O}/>')
    g.append(f'<rect x="-10" y="{wy}" width="620" height="190" fill="#6cc3e8"/><path d="M-10 {wy} H610" stroke="{K}" stroke-width="5"/>')
    g.append(part("drift", "".join(f'<path d="M{rx} {ry} q20 -10 40 0" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round"/>' for rx, ry in ((90, wy + 40), (330, wy + 60), (480, wy + 30), (220, wy + 100)))))
    g.append(f'<path d="M-10 {wy + 160} Q120 {wy + 120} 260 {wy + 150} Q420 {wy + 180} 610 {wy + 130} V610 H-10 Z" fill="#8bd46a" {O}/>')
    return "".join(g)

def wrod(x, y, s, hand, tip, end, catch="", flip=False, bend=0):
    """a fishing rod drawn in picture coordinates, starting at the hand of a monster drawn with mon(x, y, s, ...)"""
    f = -1 if flip else 1
    return rod((x + hand[0] * s * f, y + hand[1] * s), tip, end, catch, bend)

def lily(x, y, s=1, flower=True):
    g = f'<path d="M-50 0 A50 22 0 1 1 0 0 Z" transform="translate(30 0)" fill="#4caa4a" {O4}/>'
    if flower:
        g += f'<path d="M10 -6 l-14 -26 l18 10 l8 -24 l8 24 l18 -10 l-14 26 Z" fill="#ff8fc0" {O4}/>'
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'

def cattails(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})">' + "".join(
        f'<path d="M{dx} 0 Q{dx + 6} -80 {dx + 2} -150" fill="none" stroke="#3f8f3a" stroke-width="7"/><rect x="{dx - 9}" y="-190" width="18" height="52" rx="9" fill="#8a5626" {O4}/>'
        for dx in (-20, 6, 30)) + '<path d="M-40 0 Q-50 -60 -70 -90 M44 0 Q56 -50 80 -80" fill="none" stroke="#5aa64a" stroke-width="8"/></g>'

def rod(hand, tip, end, catch="", bend=0):
    """a fishing rod in body coordinates: from the hand to the tip, then a line hanging to end (where the catch hangs)"""
    (hx, hy), (tx, ty), (ex, ey) = hand, tip, end
    mx, my = (hx + tx) / 2, (hy + ty) / 2 - bend
    return (f'<path d="M{hx} {hy} Q{mx} {my} {tx} {ty}" fill="none" stroke="{K}" stroke-width="12" stroke-linecap="round"/>'
            f'<path d="M{hx} {hy} Q{mx} {my} {tx} {ty}" fill="none" stroke="#c98a4b" stroke-width="6" stroke-linecap="round"/>'
            f'<circle cx="{hx + (tx - hx) * .12:.0f}" cy="{hy + (ty - hy) * .12:.0f}" r="10" fill="#d7dde3" {O4}/>'
            f'<path d="M{tx} {ty} L{ex} {ey}" stroke="{K}" stroke-width="3"/>' + catch)

def bobber(x, y):
    return part("bob", f'<circle cx="{x}" cy="{y}" r="12" fill="#ef4b3c" {O4}/><path d="M{x - 12} {y} H{x + 12}" stroke="#fff" stroke-width="5"/>')

def oldshoe(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s}) rotate(-20)">' + shoe("sneaker", 0, 0, .45, "#9a8a7a", "#d7cfc4")
            + part("drift", '<path d="M-30 20 q-4 16 0 24 M10 20 q-4 18 0 26" fill="none" stroke="#5ab8e6" stroke-width="5" stroke-linecap="round"/>') + '</g>')

def weeds(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})">' + "".join(
        f'<path d="M0 0 Q{dx} 40 {dx * 1.4:.0f} 110" fill="none" stroke="{K}" stroke-width="16" stroke-linecap="round"/><path d="M0 0 Q{dx} 40 {dx * 1.4:.0f} 110" fill="none" stroke="{c}" stroke-width="9" stroke-linecap="round"/>'
        for dx, c in ((-40, "#4f9a3a"), (-10, "#7cbf5a"), (24, "#5aa64a"), (50, "#8fd06a"))) + part("drift", '<circle cx="-20" cy="120" r="6" fill="#5ab8e6"/><circle cx="40" cy="130" r="5" fill="#5ab8e6"/>') + '</g>')

def tincan(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s}) rotate(14)"><rect x="-30" y="0" width="60" height="80" rx="6" fill="#c9ced6" {O}/>'
            f'<path d="M-30 20 H30 M-30 60 H30" stroke="#9aa3ad" stroke-width="5"/><ellipse cx="0" cy="2" rx="30" ry="8" fill="#e6eaef" {O4}/><path d="M-6 40 h12" stroke="#ef4b3c" stroke-width="10"/></g>')

def rustybucket(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-40 0 Q0 -50 40 0" fill="none" stroke="{K}" stroke-width="6"/>'
            f'<path d="M-40 0 H40 L30 80 H-30 Z" fill="#c0703a" {O}/><circle cx="-14" cy="30" r="8" fill="#8a4a1a"/><circle cx="16" cy="54" r="10" fill="#8a4a1a"/><circle cx="8" cy="20" r="5" fill="#8a4a1a"/></g>')

def bucket(x, y, s=1, worms=True):
    w = (worm(-30, -6, .4) + worm(0, -10, .35, "#ff6f8f")) if worms else ""
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-46 -60 H46 L36 0 H-36 Z" fill="#7cc7ff" {O}/><path d="M-46 -60 Q0 -120 46 -60" fill="none" stroke="{K}" stroke-width="6"/>{w}</g>'

def shovel(x, y, s=1, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M0 0 V-150" stroke="{K}" stroke-width="16" stroke-linecap="round"/><path d="M0 0 V-150" stroke="#c98a4b" stroke-width="9" stroke-linecap="round"/>'
            f'<path d="M-24 0 H24 L18 50 Q0 70 -18 50 Z" fill="#b8c0ca" {O4}/></g>')

def grumble(x, y):
    """tummy-grumble squiggles"""
    return part("drift", f'<path d="M{x} {y} q8 -10 16 0 t16 0 t16 0 M{x + 6} {y + 20} q8 -10 16 0 t16 0" fill="none" stroke="#ef4b3c" stroke-width="5" stroke-linecap="round"/>')

def bigfish(x, y, s=1, flip=False, rot=0):
    return f'<g transform="rotate({rot} {x} {y})">' + fish(x, y, s, "#ff7aa8", "#ffd0e0", flip=flip) + '</g>'

def splash(x, y, s=1):
    return part("drift", f'<g transform="translate({x} {y}) scale({s})">' + "".join(f'<path d="M{dx} 0 q{dx * .3:.0f} -40 {dx * .8:.0f} -50" fill="none" stroke="#5ab8e6" stroke-width="7" stroke-linecap="round"/>' for dx in (-50, -20, 20, 50)) + '</g>')

def flies(pts):
    return part("drift", "".join(fly(fx, fy, .45, r) for fx, fy, r in pts))

def raspberries(x, y, s=1):
    berries = "".join(f'<circle cx="{bx}" cy="{by}" r="12" fill="#e8336a" {O4}/><circle cx="{bx - 3}" cy="{by - 3}" r="3" fill="#ff9fc0"/>' for bx, by in ((-60, -60), (-20, -100), (30, -70), (60, -110), (0, -40), (70, -50), (-50, -120)))
    return f'<g transform="translate({x} {y}) scale({s})">' + blob([(-70, -60, 60), (0, -100, 70), (70, -70, 60), (10, -40, 60)], "#3f9a4a", w=6) + berries + '</g>'

def nut(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="18" ry="22" fill="#b07a44" {O4}/><path d="M-20 -10 Q0 -30 20 -10 Q0 -20 -20 -10 Z" fill="#7a4f2a" {O4}/></g>'

def ladybug(x, y, s=1, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><circle cx="0" cy="-24" r="12" fill="{K}"/><ellipse cx="0" cy="0" rx="22" ry="26" fill="#ef3b2c" {O4}/>'
            f'<path d="M0 -24 V26" stroke="{K}" stroke-width="3"/><circle cx="-10" cy="-4" r="5" fill="{K}"/><circle cx="10" cy="8" r="5" fill="{K}"/><circle cx="8" cy="-10" r="4" fill="{K}"/></g>')

def woods(sky="#d8f0d0"):
    trees = "".join(tree(tx, 380, s) for tx, s in ((80, .9), (300, 1.0), (520, .9)))
    return (f'<rect width="600" height="600" fill="{sky}"/>' + trees
            + f'<path d="M-10 380 Q300 350 610 380 V610 H-10 Z" fill="#8bd46a" {O}/><path d="M240 610 Q300 480 330 380" fill="none" stroke="#e0c08a" stroke-width="70"/>')

P = {}
# cover: Bonk's line pulls a pink fish leaping out of the pond; Uzzle cheers on the bank
BH = (30, -200)
P["cover"] = svg("#bfe9ff", pond() + lily(470, 400) + cattails(570, 500, .7)
    + mon("uzzle", 100, 580, .55, ((-150, -210), (100, -360)), "happy")
    + mon("bonk", 260, 580, .72, ((-60, -150), BH), "happy")
    + wrod(260, 580, .72, BH, (440, 250), (470, 290)) + splash(480, 380) + part("bob", bigfish(500, 300, .75, rot=-30)))

# p3 Jupe, Uzzle and Snag dig for worms; Bonk has the fishing poles; Snag's tummy grumbles; the pond is far away
far = (f'<rect width="600" height="600" fill="#d8f2ff"/>' + sun(90, 80, 38) + part("drift", cloud(400, 90, .55))
    + f'<path d="M-10 330 Q300 300 610 330 V610 H-10 Z" fill="#8bd46a" {O}/><ellipse cx="480" cy="330" rx="70" ry="12" fill="#6cc3e8" {O4}/>'
    + f'<path d="M-10 610 Q200 450 470 336" fill="none" stroke="#e0c08a" stroke-width="40"/>')
dirt = f'<ellipse cx="260" cy="560" rx="120" ry="28" fill="#9a6a3a" {O4}/>' + worm(200, 556, .45) + worm(290, 562, .4, "#ff6f8f")
poles = "".join(f'<path d="M-150 -210 L{-190 + k * 26} -470" stroke="{K}" stroke-width="10" stroke-linecap="round"/><path d="M-150 -210 L{-190 + k * 26} -470" stroke="#c98a4b" stroke-width="5" stroke-linecap="round"/>' for k in range(3))
P["p3"] = svg("#d8f2ff", far + dirt
    + mon("bonk", 110, 470, .5, ((-150, -210), (80, -100)), "happy", held=poles)
    + mon("jupe", 200, 540, .45, ((-40, -140), (60, -120)), "happy", held=shovel(60, -120, .8, 30))
    + mon("uzzle", 350, 545, .45, ((-60, -120), (60, -130)), "look")
    + mon("snag", 480, 580, .5, ((-40, -120), (40, -120)), "upset") + grumble(510, 470) + bucket(330, 595, .7))

# p4 Bonk casts, waits, reels in his line: a shoe!  Uzzle asks what he caught
P["p4"] = svg("#c8ecff", pond(sun_at=(90, 80)) + lily(480, 400, .9, False) + cattails(30, 520, .7)
    + mon("uzzle", 130, 590, .55, ((-80, -100), (150, -230)), "surprised")
    + mon("bonk", 320, 570, .62, ((-60, -170), BH), "surprised")
    + wrod(320, 570, .62, BH, (500, 220), (500, 290), oldshoe(500, 290, 1.1)))

# p5 Lurk thinks he has a fish ... he caught a salad!  Jupe says those are weeds from the pond
P["p5"] = svg("#e0f4ff", pond() + lily(530, 380) + lily(380, 420, .7, False)
    + mon("jupe", 120, 590, .55, ((-80, -100), (160, -250)), "happy")
    + mon("lurk", 330, 580, .66, ((-50, -170), (50, -200)), "proud")
    + wrod(330, 580, .66, (50, -200), (510, 230), (500, 270), weeds(500, 270, .9)))

# p6 Snag catches a tin can; Uzzle catches a rusty bucket; Lurk's tummy grumbles: "I'm hungry"
P["p6"] = svg("#d0eeff", pond(wy=310) + cattails(590, 480, .6)
    + mon("lurk", 90, 590, .55, ((-34, -150), (34, -150)), "upset") + grumble(150, 460)
    + mon("snag", 250, 570, .5, ((-50, -170), (50, -200)), "mean")
    + wrod(250, 570, .5, (50, -200), (330, 250), (340, 300), tincan(340, 300, .9))
    + mon("uzzle", 450, 595, .5, ((-50, -170), (50, -200)), "upset")
    + wrod(450, 595, .5, (50, -200), (560, 260), (560, 320), rustybucket(560, 320, .9)))

# p7 the air is hot and flies buzz; fishing is boring, says Uzzle ... then Bonk feels a tug and catches a fish!
P["p7"] = svg("#fff0c8", pond("#fff0c8", sun_at=(300, 80)) + flies([(120, 160, -10), (200, 120, 20), (90, 250, 0), (420, 200, 15)])
    + mon("uzzle", 110, 590, .5, ((-34, -150), (80, -100)), "sleepy")
    + mon("bonk", 300, 580, .65, ((-60, -170), BH), "surprised")
    + wrod(300, 580, .65, BH, (470, 270), (500, 390), bend=-30) + splash(500, 400, .9) + part("wag", bigfish(500, 420, .4, rot=20), "50% 50%"))

# p8 the fish flops and wiggles on the grass; Jupe looks at it, Uzzle sniffs, Lurk stares at the ground
P["p8"] = svg("#d8f6ff", pond("#d8f6ff", wy=290) + lily(540, 360, .8)
    + mon("jupe", 100, 560, .5, ((-80, -100), (80, -100)), "upset")
    + mon("bonk", 290, 530, .5, ((-150, -230), (150, -230)), "happy")
    + mon("lurk", 480, 570, .55, ((-34, -150), (34, -150)), "sleepy", tilt=10)
    + part("wag", bigfish(300, 555, .55, rot=-14), "50% 50%") + part("drift", '<path d="M245 520 l-10 -14 M355 520 l10 -14 M300 505 v-16" stroke="#5ab8e6" stroke-width="6" stroke-linecap="round"/>'))

# p9 "Let's let him go."  Bonk puts the fish back in the water and it swims away
P["p9"] = svg("#c8ecff", pond(wy=300) + lily(540, 340, .8)
    + mon("snag", 70, 590, .48, ((-150, -230), (60, -120)), "happy") + mon("lurk", 170, 600, .5, ((-80, -100), (150, -230)), "happy")
    + mon("bonk", 330, 560, .6, ((-40, -120), (150, -170)), "happy")
    + part("drift", fish(470, 380, .45, "#ff7aa8", "#ffd0e0") + '<path d="M390 380 q14 -10 28 0 M400 400 q14 -10 28 0" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round"/>'))
# p10 Bonk's tummy grumbles: "But what will we eat?"  "Follow me," says Jupe, pointing down the path
P["p10"] = svg("#e4f6e0", woods("#e4f6e0")
    + mon("bonk", 190, 580, .62, ((-34, -150), (34, -150)), "upset") + grumble(230, 470)
    + mon("jupe", 420, 560, .58, ((-80, -100), (170, -300)), "happy", flip=True))

# p11 the monsters follow Jupe on a hike: wild raspberries, nuts, tasty ladybugs; they eat until they are full
P["p11"] = svg("#d8f0d0", woods() + raspberries(110, 470, 1.1) + raspberries(500, 450, 1.0)
    + mon("uzzle", 120, 580, .45, ((-40, -150), (40, -160)), "chew") + mon("lurk", 300, 560, .52, ((-60, -200), (60, -200)), "chew")
    + mon("snag", 470, 590, .45, ((-40, -150), (40, -160)), "chew")
    + nut(230, 590, .9) + nut(380, 595, .8) + ladybug(540, 330, .9, 20) + ladybug(80, 330, .8, -30) + ladybug(330, 300, .7))

# p12 "That was better than a fish fry!"  Bonk likes it best that there are no dishes to wash
P["p12"] = svg("#ffe9c8", woods("#ffe9c8")
    + mon("lurk", 90, 570, .5, ((-80, -100), (80, -100)), "happy") + mon("snag", 200, 600, .45, ((-150, -230), (150, -230)), "happy")
    + mon("bonk", 320, 560, .6, ((-100, -360), (100, -360)), "proud") + mon("jupe", 440, 600, .45, ((-80, -100), (80, -100)), "happy")
    + mon("uzzle", 535, 570, .45, ((-150, -230), (80, -100)), "happy"))

save("a-monster-fish-tale", P)
