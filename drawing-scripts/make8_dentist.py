"""Going to the Dentist — new pictures for Picture books 8th.
A first visit to a children's dental office, told by a girl (roster Zoe, in a green dress) who comes with her dad
(roster Dad).  Jamie at the front desk is roster Mom; Dana, the dentist's helper, is roster Aunt in a teal scrub cap;
the dentist is roster Teacher in a purple cap and mask.  A smiling-tooth sign, a toy corner, a big practice tooth
and toothbrush, the tool tray, the X-ray camera and screen, the chair under its lamp, and a sticker at the end.
Moving parts: eyes blink, the tooth sign and the sticker bob, the lamp glows (twinkle), the brush tilts."""
from b8lib import *

_t = borrow8("make5_caretakers.py", ["tooth"]); tooth = _t["tooth"]
GIRL = dict(shirt="#3fbf7f", pants="#3fbf7f", shoes="#ff5fa2")
HR, HL = (92, -226), (-92, -226)

def girl(x, y, s=.48, expr="happy", over="", wave=False):
    return person("zoe", x, y, s, expr=expr, over=over, wave=wave, colors=GIRL)

def dad(x, y, s=.58, expr="happy", over=""):
    return person("dad", x, y, s, expr=expr, over=over, colors=dict(shirt="#2f9be1"))

def seated(x, y, seat_y, foot, s=.4, expr="happy", cid="seat"):
    """the girl sitting back in a chair: head centre x,y; her body is cut off at the seat (seat_y) and her legs
    run forward to her shoes at foot=(fx, fy)"""
    fx, fy = foot
    body = f'<clipPath id="{cid}"><rect x="0" y="0" width="600" height="{seat_y}"/></clipPath><g clip-path="url(#{cid})">{bust("zoe", x, y, s, expr=expr)}</g>'
    sk = f"M{x + 10} {seat_y - 14} L{(x + fx) / 2:.0f} {seat_y - 18} L{fx} {fy}"
    legs = (f'<path d="{sk}" fill="none" stroke="{K}" stroke-width="{46 * s / .4:.0f}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{sk}" fill="none" stroke="#3fbf7f" stroke-width="{34 * s / .4:.0f}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<ellipse cx="{fx + 10}" cy="{fy + 4}" rx="{22 * s / .4:.0f}" ry="{12 * s / .4:.0f}" fill="#ff5fa2" {O4}/>')
    return body + legs

def dana(x, y, s=.58, expr="happy", over="", mask=False, wave=False):
    return person("aunt", x, y, s, expr=expr, over=over, wave=wave, hat=scrubcap("#2fc4b0") + (facemask() if mask else ""), colors=dict(shirt="#2fc4b0", pants="#2fc4b0", shoes="#fff"))

def dentist(x, y, s=.6, expr="happy", over="", mask=True):
    return person("teacher", x, y, s, expr=expr, over=coat() + over, hat=scrubcap("#a77bf0") + (facemask() if mask else ""))

def office(wall="#e8fbf6", floor="#cfd6de"):
    return (f'<rect width="600" height="600" fill="{wall}"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="10" fill="#c8efe6"/>' for x in range(40, 600, 80) for y in range(40, 460, 80))
            + f'<rect y="470" width="600" height="130" fill="{floor}"/><path d="M0 470 H600" stroke="{K}" stroke-width="6"/>')

def chair_(x, y, s=1, recline=False):
    """the dentist's chair (bottom-centre x,y); recline tips the back"""
    back = f'<path d="M-170 -230 L-120 -120 L-60 -140 L-110 -250 Z" fill="#7c4dff" {O}/>' if recline else f'<rect x="-150" y="-330" width="80" height="210" rx="30" fill="#7c4dff" {O}/>'
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-20" y="-110" width="40" height="110" fill="#b8c0ca" {O4}/><ellipse cx="0" cy="-4" rx="90" ry="14" fill="#9aa3ad" {O4}/>'
            + back + f'<rect x="-140" y="-150" width="260" height="50" rx="20" fill="#7c4dff" {O}/><path d="M110 -140 L190 -110 L180 -80 L100 -110 Z" fill="#7c4dff" {O}/></g>')

def lamp(x, y):
    return (f'<path d="M{x} 0 V{y - 60} L{x - 60} {y - 20}" fill="none" stroke="{K}" stroke-width="14"/><path d="M{x} 0 V{y - 60} L{x - 60} {y - 20}" fill="none" stroke="#b8c0ca" stroke-width="8"/>'
            f'<ellipse cx="{x - 70}" cy="{y}" rx="50" ry="30" fill="#e0e6ec" {O}/>' + part("twinkle", f'<ellipse cx="{x - 70}" cy="{y + 10}" rx="34" ry="14" fill="#fff36b"/>'))

def bigbrush(hx, hy):
    return part("tilt", f'<path d="M{hx} {hy} L{hx + 120} {hy - 120}" stroke="{K}" stroke-width="22" stroke-linecap="round"/><path d="M{hx} {hy} L{hx + 120} {hy - 120}" stroke="#ff5fa2" stroke-width="13" stroke-linecap="round"/>'
                f'<rect x="{hx + 104}" y="{hy - 170}" width="40" height="60" rx="8" fill="#fff" {O4}/>', "20% 80%")

def tray(x, y):
    tools = (f'<path d="M{x - 70} {y - 10} L{x - 20} {y - 40}" stroke="{K}" stroke-width="6"/><circle cx="{x - 16}" cy="{y - 44}" r="10" fill="#cfeaff" {O4}/>'
             f'<path d="M{x - 10} {y - 8} L{x + 50} {y - 40} q10 -2 8 10" fill="none" stroke="{K}" stroke-width="6"/><path d="M{x + 20} {y - 8} L{x + 70} {y - 20}" stroke="{K}" stroke-width="6"/>')
    return f'<rect x="{x - 100}" y="{y - 20}" width="200" height="30" rx="8" fill="#b8c0ca" {O}/><rect x="{x - 6}" y="{y + 10}" width="12" height="{470 - y - 10}" fill="#9aa3ad" {O4}/>' + tools

def xray_screen(x, y):
    teeth = "".join(f'<path d="M{x - 110 + k * 28} {y - 40} q14 -10 24 0 v36 q-12 10 -24 0 Z" fill="#e8f0f8" stroke="#fff" stroke-width="2"/>' for k in range(8))
    teeth += "".join(f'<path d="M{x - 110 + k * 28} {y + 40} q14 10 24 0 v-36 q-12 -10 -24 0 Z" fill="#e8f0f8" stroke="#fff" stroke-width="2"/>' for k in range(8))
    return f'<rect x="{x - 140}" y="{y - 90}" width="280" height="180" rx="12" fill="#3d4651" {O}/><rect x="{x - 126}" y="{y - 76}" width="252" height="152" fill="#1c2a3a"/>' + teeth + f'<circle cx="{x + 30}" cy="{y + 22}" r="8" fill="#ff5c5c"/>'

def sticker(x, y):
    return part("bob", f'<circle cx="{x}" cy="{y}" r="34" fill="#ffd23f" {O}/><path d="M{x - 14} {y - 6} v4 M{x + 14} {y - 6} v4" stroke="{K}" stroke-width="6" stroke-linecap="round"/><path d="M{x - 16} {y + 10} q16 14 32 0" fill="none" stroke="{K}" stroke-width="5"/>')

P = {}
# cover: the girl smiles in the purple chair with Dana beside her and the lamp above
P["cover"] = svg("#e8fbf6", office() + lamp(420, 170) + chair_(300, 590, 1) + seated(205, 340, 450, (420, 455)) + dana(500, 590, .6, over=f'<path d="M-92 -226 L-150 -270" stroke="{K}" stroke-width="8"/><circle cx="-154" cy="-274" r="10" fill="#cfeaff" {O4}/>')
    + tooth(110, 150, 1.1))

# p3 I'm going to the dentist; I'm a little scared (outside the office, Dad holds the door)
building_ = (f'<rect width="600" height="600" fill="#cfeeff"/>' + cloud(480, 70, .7) + f'<rect x="40" y="140" width="520" height="340" fill="#f6d9b0" {O}/>'
             + f'<rect x="230" y="260" width="140" height="220" fill="#ef9f4a" {O}/><circle cx="350" cy="370" r="8" fill="#ffd23f" {O4}/>'
             + f'<rect x="70" y="250" width="120" height="120" fill="#cfeaff" {O}/><rect x="410" y="250" width="120" height="120" fill="#cfeaff" {O}/>'
             + f'<rect x="150" y="160" width="300" height="70" rx="14" fill="#2fc4b0" {O}/>' + text(300, 208, "Happy Teeth", 40, "#fff")
             + f'<rect y="480" width="600" height="120" fill="#c9ced6"/><path d="M0 480 H600" stroke="{K}" stroke-width="6"/>')
P["p3"] = svg("#cfeeff", building_ + tooth(530, 110, .7) + dad(160, 590, .55) + girl(420, 590, .45, expr="scared"))

# p4 Jamie asks me to wait: I can read, play with toys, or watch a movie
desk = f'<rect x="320" y="300" width="260" height="170" fill="#ffd23f" {O}/><rect x="310" y="290" width="280" height="24" rx="8" fill="#fff" {O4}/>'
P["p4"] = svg("#e8fbf6", office() + bust("mom", 460, 220, .55, expr="happy") + desk + f'<rect x="60" y="80" width="200" height="130" rx="10" fill="#3d4651" {O}/><rect x="74" y="94" width="172" height="102" fill="#7cc7ff"/>' + smallcloud(130, 140, .4)
    + toybox(90, 590, .55, "#ef4b3c") + girl(200, 590, .45) + dad(290, 590, .52))

# p5 after a few minutes, Dana calls my name (the waiting room: toys, a table, books)
table_ = f'<rect x="60" y="440" width="200" height="30" rx="8" fill="#a0683a" {O}/><rect x="80" y="470" width="16" height="100" fill="#8a5626" {O4}/><rect x="224" y="470" width="16" height="100" fill="#8a5626" {O4}/>'
blocks_ = "".join(f'<rect x="{bx}" y="{404}" width="34" height="36" fill="{c}" {O4}/>' for bx, c in ((90, "#ef4b3c"), (130, "#2f9be1"), (170, "#ffd23f")))
P["p5"] = svg("#f4ffe6", office("#f4ffe6") + f'<rect x="420" y="160" width="140" height="310" fill="#a77bf0" {O}/>' + table_ + blocks_ + girl(330, 590, .46, expr="happy")
    + dana(480, 590, .55, wave=True) + bubble(400, 110, "Come in!", 32, "left"))

# p6 Dana shows me around and teaches me how to clean my teeth at home (a big practice tooth and brush)
P["p6"] = svg("#e8fbf6", office() + dana(170, 590, .6, over=bigbrush(*HR)) + tooth(330, 330, 1.6, "bob") + girl(470, 590, .46, expr="happy"))

# p7 she shows me the tools; some look scary, but the cleaning doesn't hurt
P["p7"] = svg("#e8fbf6", office() + lamp(430, 160) + chair_(320, 590, 1) + seated(225, 340, 450, (440, 455), cid="seat7") + tray(115, 440) + dana(520, 590, .56, mask=True)
    + bubble(160, 120, "It doesn't hurt!", 30, "left"))

# p8 next, Dana takes special pictures of my teeth with the X-ray camera
camera = f'<path d="M560 0 V120 L470 170" fill="none" stroke="{K}" stroke-width="16"/><path d="M560 0 V120 L470 170" fill="none" stroke="#e0e6ec" stroke-width="9"/><rect x="380" y="160" width="110" height="60" rx="20" fill="#fff" {O}/><circle cx="380" cy="190" r="22" fill="#b8c0ca" {O4}/>'
P["p8"] = svg("#fff7e0", office("#fff7e0") + chair_(300, 590, 1) + seated(205, 340, 450, (420, 455), cid="seat8") + camera + dana(100, 590, .56) + part("twinkle", f'<path d="M340 180 l-20 -10 M340 200 l-24 4" stroke="#ffb627" stroke-width="5" stroke-linecap="round"/>'))

# p9 the dentist comes to check my teeth; she looks at the pictures of my teeth
P["p9"] = svg("#e8fbf6", office() + xray_screen(300, 190) + dentist(150, 590, .6, mask=False) + girl(440, 590, .46, expr="lookup"))

# p10 the dentist says I need a filling; I will have to come back another day
cal = f'<rect x="420" y="70" width="140" height="130" fill="#fff" {O}/><rect x="420" y="70" width="140" height="36" fill="#ef4b3c" {O4}/>' + text(490, 170, "Tue", 40, "#2f9be1")
P["p10"] = svg("#f0e8ff", office("#f0e8ff") + cal + lamp(330, 170) + chair_(260, 590, 1, recline=True) + seated(150, 380, 450, (390, 460), .38, expr="sad", cid="seat10") + dentist(480, 590, .58))

# p11 will the filling hurt? It won't hurt much because it will be small (she shows how tiny with her fingers)
pinch = f'<path d="M92 -226 l20 -30 M92 -226 l30 -14" stroke="{K}" stroke-width="6" stroke-linecap="round"/>'
P["p11"] = svg("#fffbe0", office("#fffbe0") + f'<rect x="60" y="400" width="480" height="70" rx="20" fill="#7c4dff" {O}/>' + dentist(220, 590, .56, mask=False, over=pinch)
    + girl(410, 590, .46, expr="happy") + text(300, 130, "Just a little one.", 34, "#7c4dff"))

# p12 good we found it early; I'm not happy about the filling, but I'm glad I went (sticker and goody bag)
bag = f'<rect x="0" y="0" width="70" height="80" rx="8" fill="#fff" {O4}/>' + f'<path d="M14 0 q21 -30 42 0" fill="none" stroke="{K}" stroke-width="5"/><circle cx="35" cy="44" r="18" fill="#2fc4b0"/>'
P["p12"] = svg("#e8fbf6", office() + dad(110, 590, .56) + girl(270, 590, .48, expr="happy", over=f'<g transform="translate(40 -260)">{bag}</g>') + dana(420, 590, .52) + dentist(530, 590, .5, mask=False)
    + sticker(270, 120))

save("going-to-the-dentist", P)
