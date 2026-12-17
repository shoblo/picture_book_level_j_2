"""Gordon Finds His Way — new pictures for Picture books 8th.
Gordon (roster Jack, orange T-shirt) is new at school and lost on his way to music class.  Our own school:
a hall with coloured doors and a big staircase, the art room with easels and the art teacher (roster Teacher),
and the music room with its yellow door, where his teacher Mr. Lewis (roster Uncle) waits.  Music notes,
the paint pots and a clock make it a school.  Moving parts: eyes blink, notes drift, the clock hand spins,
the ? bobs."""
from b8lib import *

GORDON = "jack"
HR, HL = (92, -226), (-92, -226)

def gordon(x, y, s=.5, expr="happy", over="", wave=False):
    return person(GORDON, x, y, s, expr=expr, over=over, wave=wave)

def lewis(x, y, s=.62, expr="happy", over="", wave=False):
    return person("uncle", x, y, s, expr=expr, over=over, wave=wave, colors=dict(shirt="#fff", pants="#8a7a5a"))

def artteacher(x, y, s=.6, expr="happy", over=""):
    return person("teacher", x, y, s, expr=expr, over=over, colors=dict(shirt="#7cc7ff"))

def hall(wall="#fff3d6", floor="#c9b28a", bricks=True):
    br = "".join(f'<rect x="{bx + (j % 2) * 30}" y="{330 + j * 30}" width="60" height="30" fill="#d9775a" stroke="#a8503a" stroke-width="3"/>' for j in range(5) for bx in range(-30, 600, 60)) if bricks else ""
    return (f'<rect width="600" height="600" fill="{wall}"/>' + br + f'<rect y="480" width="600" height="120" fill="{floor}"/><path d="M0 480 H600" stroke="{K}" stroke-width="6"/>'
            + "".join(f'<path d="M{tx} 480 L{tx - 40} 600" stroke="#a8946a" stroke-width="3"/>' for tx in range(60, 700, 100)))

def door(x, w=120, h=250, c="#7cc7ff", y=480, sign=""):
    return (f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" fill="{c}" {O}/><rect x="{x + 20}" y="{y - h + 24}" width="{w - 40}" height="60" fill="#e8f6ff" {O4}/>'
            f'<circle cx="{x + w - 22}" cy="{y - h / 2 + 20:.0f}" r="9" fill="#ffd23f" {O4}/>' + (text(x + w / 2, y - h - 14, sign, 30, K) if sign else ""))

def stairs(x0, y0, steps=7, sw=60, sh=40, rail=True):
    """stairs climbing to the right from (x0, y0)"""
    g = "".join(f'<rect x="{x0 + k * sw}" y="{y0 - (k + 1) * sh}" width="{(steps - k) * sw}" height="{sh}" fill="{("#e0c99a", "#d0b682")[k % 2]}" stroke="{K}" stroke-width="4"/>' for k in range(steps))
    if rail:
        g += f'<path d="M{x0} {y0 - 100} L{x0 + steps * sw} {y0 - steps * sh - 100}" stroke="{K}" stroke-width="14" stroke-linecap="round"/><path d="M{x0} {y0 - 100} L{x0 + steps * sw} {y0 - steps * sh - 100}" stroke="#a0683a" stroke-width="7" stroke-linecap="round"/>'
        g += "".join(f'<path d="M{x0 + k * sw + 20} {y0 - k * sh - sh} V{y0 - k * sh - 100 - 24}" stroke="{K}" stroke-width="5"/>' for k in range(steps))
    return g

def clock(x, y):
    return f'<circle cx="{x}" cy="{y}" r="34" fill="#fff" {O}/>' + part("spin", f'<path d="M{x} {y} V{y - 24}" stroke="{K}" stroke-width="5" stroke-linecap="round"/>', f"{x / 6:.0f}% {y / 6:.0f}%") + f'<path d="M{x} {y} L{x + 16} {y + 6}" stroke="{K}" stroke-width="5" stroke-linecap="round"/>'

def notes(x, y):
    return part("drift", f'<path d="M{x} {y} v-40 l26 -8 v40" fill="none" stroke="{K}" stroke-width="5"/><ellipse cx="{x - 8}" cy="{y}" rx="10" ry="7" fill="{K}"/><ellipse cx="{x + 18}" cy="{y - 8}" rx="10" ry="7" fill="{K}"/>'
                + f'<path d="M{x + 70} {y - 30} v-36" stroke="{K}" stroke-width="5"/><ellipse cx="{x + 62}" cy="{y - 30}" rx="10" ry="7" fill="{K}"/>')

def easel(x, y, pic_c="#ff8fb1"):
    return (f'<path d="M{x - 50} {y} L{x} {y - 220} L{x + 50} {y} M{x} {y - 220} V{y}" fill="none" stroke="#8a5626" stroke-width="10"/>'
            f'<rect x="{x - 60}" y="{y - 210}" width="120" height="100" fill="#fff" {O4}/><circle cx="{x - 10}" cy="{y - 165}" r="24" fill="{pic_c}"/><path d="M{x - 50} {y - 120} Q{x} {y - 150} {x + 50} {y - 125}" fill="none" stroke="#3fbf7f" stroke-width="8"/>')

def pots(x, y):
    return "".join(f'<rect x="{x + k * 44}" y="{y - 40}" width="34" height="40" rx="6" fill="{c}" {O4}/><path d="M{x + k * 44 + 17} {y - 40} l6 -40" stroke="#a0683a" stroke-width="5"/>' for k, c in enumerate(("#ef4b3c", "#2f9be1", "#ffd23f")))

def playground_door():
    out = f'<rect x="150" y="60" width="300" height="420" fill="#cfeeff"/>' + cloud(260, 120, .6) + f'<rect x="150" y="330" width="300" height="150" fill="#8bd46a"/>'
    slide = f'<path d="M200 330 L250 180 H290 L380 330" fill="none" stroke="#ef4b3c" stroke-width="12"/><path d="M250 180 V330 M290 180 V330" stroke="#ef4b3c" stroke-width="8"/>'
    doors = f'<rect x="100" y="60" width="60" height="420" fill="#ffd27a" {O}/><rect x="440" y="60" width="60" height="420" fill="#ffd27a" {O}/>'
    return out + slide + doors + f'<rect x="150" y="60" width="300" height="420" fill="none" {O}/>'

P = {}
# cover: Gordon at the open doors to the playground, wondering which way to go
P["cover"] = svg("#fff3d6", hall() + playground_door() + gordon(300, 590, .62, expr="sad", wave=True) + part("bob", text(470, 180, "?", 90, "#7c4dff")))

# p3 Gordon stood alone in the hall: he hadn't heard the bell to go inside (the playground is empty)
bell = f'<path d="M520 120 q-30 0 -30 40 v20 h60 v-20 q0 -40 -30 -40 Z" fill="#ffd23f" {O4}/><circle cx="520" cy="190" r="8" fill="#ffd23f" {O4}/>'
P["p3"] = svg("#fff3d6", hall() + playground_door() + bell + gordon(300, 590, .55, expr="sad"))

# p4 he had to go to music class but didn't know where: the hall, the stairs and lots of doors
P["p4"] = svg("#fff3d6", hall("#fdf0e0") + door(20, 110, 240, "#ff9f6b") + stairs(260, 480, 6, 56, 40) + door(470, 110, 240, "#8ad45a") + gordon(170, 590, .45, expr="sad")
    + part("bob", text(170, 200, "?", 70, "#7c4dff")) + clock(80, 130))

# p5 the music room isn't on the first floor; his classroom is on the first floor (first-floor doors, no music)
P["p5"] = svg("#e8f6ff", hall("#e8f6ff") + door(40, 120, 250, "#7cc7ff", sign="1") + door(240, 120, 250, "#ff9f6b", sign="K") + door(440, 120, 250, "#c9a2e8", sign="2")
    + gordon(300, 600, .5, expr="sad") + f'<g transform="translate(470 120)">{notes(0, 0)}</g>' + '<path d="M440 60 L560 160 M560 60 L440 160" stroke="#ef3b2c" stroke-width="10" stroke-linecap="round"/>')

# p6 so Gordon went up the stairs; he had to hurry; his teacher would be worried
P["p6"] = svg("#fdf0e0", hall("#fdf0e0", bricks=False) + stairs(40, 600, 9, 62, 50) + gordon(270, 400, .45, expr="happy") + '<path d="M200 330 h-50 M200 360 h-60" stroke="#7aa0c0" stroke-width="6" stroke-linecap="round"/>'
    + clock(520, 100))

# p7 at the top of the stairs he turned right, went down the hall; on the left he saw a door
P["p7"] = svg("#fff3d6", hall("#fff3d6") + door(60, 130, 270, "#ffd23f") + gordon(330, 600, .55, expr="happy")
    + '<path d="M430 290 H560 L538 268 M560 290 L538 312" fill="none" stroke="#ef4b3c" stroke-width="8" stroke-linecap="round"/>' + thought(330, 140, 200, 120, f'<g transform="translate(330 170)">{notes(-30, 0)}</g>', (300, 262)))

# p8 no, it was the art room: "Do you know where the music room is?" "Sure," the teacher said
P["p8"] = svg("#fff4ec", hall("#fff4ec", "#d9c4a0", bricks=False) + f'<rect x="300" y="60" width="260" height="160" fill="#cfeaff" {O}/><path d="M430 60 V220" stroke="{K}" stroke-width="6"/>'
    + easel(410, 480) + pots(470, 480) + artteacher(260, 590, .6) + gordon(90, 600, .5) + bubble(150, 110, "Where is music?", 30, "left"))

# p9 "Turn to the right and go past the stairs. On your left, you'll see a door like this one."
point = f'<path d="M92 -330 L200 -340" stroke="{K}" stroke-width="34" stroke-linecap="round"/><path d="M92 -330 L200 -340" stroke="#7cc7ff" stroke-width="22" stroke-linecap="round"/>'
P["p9"] = svg("#fff4ec", hall("#fff4ec", "#d9c4a0", bricks=False) + door(430, 140, 290, "#ffd23f") + artteacher(160, 590, .6, over=point) + gordon(330, 600, .45)
    + f'<path d="M300 140 H420 L400 120 M420 140 L400 160" fill="none" stroke="#ef4b3c" stroke-width="8" stroke-linecap="round"/>')

# p10 Gordon thanked her and hurried down the hall; Mr. Lewis was outside the music room
P["p10"] = svg("#fff3d6", hall() + door(300, 140, 300, "#ffd23f") + f'<g transform="translate(330 150)">{notes(0, 0)}</g>' + lewis(480, 590, .64) + gordon(170, 600, .48, expr="happy")
    + '<path d="M100 520 h-60 M110 560 h-70" stroke="#7aa0c0" stroke-width="6" stroke-linecap="round"/>')

# p11 "There you are! Mr. Green asked me to find you." Gordon smiled: "I found you first!"
music = (f'<rect width="600" height="600" fill="#e9e2ff"/><rect x="40" y="60" width="240" height="140" fill="#fff" {O}/>' + "".join(f'<path d="M60 {90 + k * 20} H260" stroke="{K}" stroke-width="3"/>' for k in range(5))
         + notes(120, 160) + f'<rect y="470" width="600" height="130" fill="#c9a77a"/><path d="M0 470 H600" stroke="{K}" stroke-width="6"/>')
P["p11"] = svg("#e9e2ff", music + bust("mia", 380, 360, .32) + bust("kai", 470, 370, .32) + bust("zoe", 550, 360, .3) + f'<rect x="320" y="410" width="300" height="200" rx="12" fill="#a0683a" {O}/><path d="M320 460 H620" stroke="#8a5626" stroke-width="6"/>'
    + lewis(240, 590, .62, wave=True) + gordon(420, 600, .5, expr="excited") + bubble(150, 260, "There you are!", 28, "left"))

save("gordon-finds-his-way", P)
