"""Anna and the Dancing Goose — new pictures for Picture books 9th.
Anna (teal top, yellow trousers, braids with green bows), her mother (orange top) and her grandmother (b4lib's
grandma, white bun and glasses) are this site's own looks, not the book's.  New here: a white goose with a red
neck bow (walking, dancing with wings out, hurt and lying in the snow, flying), a yellow gosling, the blue egg
music box with doors that open on a tiny dancing goose, a rocking chair, decorated Easter eggs, an old storybook.
The story pages (the old woman long ago) sit inside a gold storybook border, and the old woman wears a long
blue skirt and a red shawl.  People who sit are drawn as busts clipped at the seat.  Moving parts: eyes blink,
music notes drift, the goose's wings flap, the fire flickers, snow twinkles, the gosling bobs."""
import random
from b9lib import *
import kids as KDS

fireplace = borrow9("make6_sweettale.py", ["fireplace"])["fireplace"]
GRAN_P = KD.P(style="bun", hair="#e4e4e4", shirt="#c9a2e8", neck="cardigan", inner="#fff")
GLASSES = (f'<g fill="#fff" fill-opacity=".3" stroke="#2f7de1" stroke-width="6"><circle cx="-36" cy="-4" r="24"/><circle cx="36" cy="-4" r="24"/></g>'
           f'<path d="M-12 -6 Q0 -14 12 -6 M-60 -8 L-94 -16 M60 -8 L94 -16" fill="none" stroke="#2f7de1" stroke-width="6"/>')

def gran_bust(x, y, s=.5, expr="smile", arms="", p=GRAN_P):
    """grandma's head and shoulders (head centre x,y); the body runs far down, so clip it"""
    return KDS.kid(p, SKINS["light"], expr, x, y, s, arms=arms, hat=GLASSES)

def skirt_shawl(skirt="#3f6fb5", shawl="#d9443a"):
    """a long skirt and a shawl for the story's old woman (body coordinates of person/granny)"""
    return (f'<path d="M-66 -262 H66 L112 -22 Q0 -6 -112 -22 Z" fill="{skirt}" {O}/><path d="M-100 -60 Q0 -44 100 -60" fill="none" stroke="#fff" stroke-width="6"/>'
            f'<path d="M-84 -400 Q0 -360 84 -400 L40 -300 Q0 -280 -40 -300 Z" fill="{shawl}" {O4}/><path d="M-60 -380 l20 30 M60 -380 l-20 30" stroke="#ffd23f" stroke-width="5"/>')

def oldwoman(x, y, s=.8, expr="smile", wave=False):
    return granny(x, y, s, expr, wave, over=skirt_shawl())

def seated(x, y, cut, inner, cid):
    """inner (busts) clipped so nothing shows below the seat line cut"""
    return f'<clipPath id="{cid}"><rect x="0" y="0" width="600" height="{cut}"/></clipPath><g clip-path="url(#{cid})">{inner}</g>'

def sofa_with(x, y, w, sitters, c="#7c9ad8", c2="#5f7fc0", cid="sf"):
    """a sofa front view (front feet at y, seat top at y-120) with sitters between its back and its seat"""
    l, r = x - w / 2, x + w / 2
    back = f'<rect x="{l + 20}" y="{y - 260}" width="{w - 40}" height="170" rx="40" fill="{c2}" {O}/>'
    front = (f'<rect x="{l + 30}" y="{y - 130}" width="{w - 60}" height="76" rx="20" fill="{c}" {O}/>'
             f'<rect x="{l}" y="{y - 180}" width="64" height="150" rx="28" fill="{c}" {O}/><rect x="{r - 64}" y="{y - 180}" width="64" height="150" rx="28" fill="{c}" {O}/>'
             f'<rect x="{l + 20}" y="{y - 56}" width="{w - 40}" height="44" rx="10" fill="{c2}" {O}/>')
    return back + seated(x, y, y - 110, sitters, cid) + front

def rocker(x, y, sitter, cid="rk"):
    """a green rocking chair seen from the front with a sitter clipped at the seat"""
    back = f'<rect x="{x - 110}" y="{y - 330}" width="220" height="230" rx="30" fill="#4fae6a" {O}/>' + "".join(f'<path d="M{x + dx} {y - 310} V{y - 120}" stroke="#3a8a52" stroke-width="10"/>' for dx in (-60, -20, 20, 60))
    front = (f'<rect x="{x - 120}" y="{y - 130}" width="240" height="40" rx="12" fill="#4fae6a" {O}/>'
             f'<path d="M{x - 120} {y - 200} V{y - 90} M{x + 120} {y - 200} V{y - 90}" stroke="{K}" stroke-width="26" stroke-linecap="round"/><path d="M{x - 120} {y - 200} V{y - 90} M{x + 120} {y - 200} V{y - 90}" stroke="#4fae6a" stroke-width="14" stroke-linecap="round"/>'
             f'<path d="M{x - 100} {y - 90} V{y - 20} M{x + 100} {y - 90} V{y - 20}" stroke="{K}" stroke-width="20"/><path d="M{x - 100} {y - 90} V{y - 20} M{x + 100} {y - 90} V{y - 20}" stroke="#4fae6a" stroke-width="10"/>'
             f'<path d="M{x - 160} {y - 30} Q{x} {y + 20} {x + 160} {y - 30}" fill="none" stroke="{K}" stroke-width="22" stroke-linecap="round"/><path d="M{x - 160} {y - 30} Q{x} {y + 20} {x + 160} {y - 30}" fill="none" stroke="#3a8a52" stroke-width="10" stroke-linecap="round"/>')
    return back + seated(x, y, y - 110, sitter, cid) + front

def goose9(x, y, s=1, flip=False, pose="walk"):
    """a white goose with a red neck bow, side view facing right, feet at y.
    pose: walk, dance (wings up and out), hurt (lying down, eyes half shut), fly (wings spread, no feet)"""
    f = -1 if flip else 1
    W, BEAK = "#ffffff", "#ff9f1c"
    feet = (f'<path d="M-10 -60 V-6 M20 -60 V-6" stroke="{BEAK}" stroke-width="9"/><path d="M-30 -2 L-10 -10 L6 -2 Z M0 -2 L20 -10 L36 -2 Z" fill="{BEAK}" {O4}/>'
            if pose in ("walk", "dance") else "")
    body = f'<path d="M-110 -110 Q-150 -150 -120 -170 Q-60 -160 10 -150 Q90 -150 100 -100 Q90 -50 20 -50 Q-80 -50 -110 -110 Z" fill="{W}" {O}/>'
    neck = (f'<path d="M60 -130 Q70 -200 90 -250 Q110 -290 140 -284 Q164 -276 160 -250 Q120 -230 110 -180 Q100 -140 96 -110 Z" fill="{W}" {O}/>'
            f'<path d="M158 -262 L204 -252 L158 -240 Z" fill="{BEAK}" {O4}/>')
    eye = (f'<path d="M136 -266 q8 4 14 0" fill="none" stroke="{K}" stroke-width="4"/>' if pose == "hurt"
           else part("blink", f'<circle cx="142" cy="-264" r="6" fill="{K}"/><circle cx="144" cy="-266" r="2" fill="#fff"/>'))
    bow = f'<path d="M96 -196 l-26 -14 v28 Z M96 -196 l26 -14 v28 Z" fill="#ef3b2c" {O4}/><circle cx="96" cy="-196" r="7" fill="#ef3b2c" {O4}/>'
    if pose == "dance":
        wings = (part("flap", f'<path d="M-20 -140 Q-90 -260 -150 -300 Q-110 -230 -60 -130 Z" fill="{W}" {O4}/>', "100% 100%")
                 + part("flapR", f'<path d="M30 -140 Q40 -270 10 -330 Q80 -240 70 -130 Z" fill="#f4f6f8" {O4}/>', "0% 100%"))
        g = wings + feet + body + neck + bow + eye
    elif pose == "fly":
        wings = (part("flap", f'<path d="M-30 -140 Q-80 -270 -60 -340 Q20 -250 30 -140 Z" fill="{W}" {O4}/>', "50% 100%")
                 + part("flapR", f'<path d="M-20 -110 Q-90 -10 -40 40 Q20 -40 40 -110 Z" fill="#eef2f6" {O4}/>', "50% 0%"))
        g = wings + body + neck + bow + eye
    elif pose == "hurt":
        g = (f'<g transform="translate(0 60) rotate(8)">{body}<path d="M60 -130 Q120 -130 170 -120 Q200 -110 196 -94 Q150 -90 100 -96 Z" fill="{W}" {O}/>'
             f'<path d="M194 -110 L230 -102 L194 -92 Z" fill="{BEAK}" {O4}/><path d="M170 -112 q8 4 14 0" fill="none" stroke="{K}" stroke-width="4"/>'
             f'<path d="M-40 -110 Q0 -90 50 -104" fill="none" stroke="#c9d0d8" stroke-width="10"/></g>')
    else:
        g = feet + body + f'<path d="M-60 -120 Q0 -100 60 -120" fill="none" stroke="#c9d0d8" stroke-width="10"/>' + neck + bow + eye
    return f'<g transform="translate({x} {y}) scale({s * f} {s})">{g}</g>'

def gosling(x, y, s=1, flip=False):
    f = -1 if flip else 1
    g = (f'<ellipse cx="0" cy="-40" rx="46" ry="38" fill="#ffe14a" {O}/><circle cx="30" cy="-86" r="28" fill="#ffe14a" {O}/>'
         f'<path d="M54 -88 L80 -82 L54 -74 Z" fill="#ff9f1c" {O4}/>' + part("blink", f'<circle cx="38" cy="-94" r="5" fill="{K}"/>')
         + part("flap", f'<path d="M-20 -50 Q-60 -80 -70 -50 Q-50 -30 -20 -30 Z" fill="#ffd21a" {O4}/>', "100% 50%")
         + f'<path d="M14 -116 q6 -16 14 -8" fill="none" stroke="#e0b020" stroke-width="5"/>')
    return part("bob", f'<g transform="translate({x} {y}) scale({s * f} {s})">{g}</g>')

def musicbox(x, y, s=1, open_=True, notes_=True):
    """the blue egg music box on a gold stand (base at y); open: the two doors swing out and a tiny goose dances inside"""
    egg = f'<ellipse cx="0" cy="-150" rx="80" ry="104" fill="#3f6fd0" {O}/>'
    stand = (f'<path d="M-50 -48 Q0 -30 50 -48 L60 -10 H-60 Z" fill="#ffc94a" {O}/><path d="M-50 -10 L-60 0 M50 -10 L60 0 M0 -10 V0" stroke="{K}" stroke-width="10" stroke-linecap="round"/>'
             f'<path d="M84 -120 h24 m-10 -14 v28" stroke="{K}" stroke-width="8" stroke-linecap="round"/>')
    if open_:
        inner = (f'<ellipse cx="0" cy="-150" rx="56" ry="84" fill="#bfe3ff" {O4}/><path d="M-56 -120 Q0 -96 56 -120 L56 -100 Q0 -70 -56 -100 Z" fill="#6cc04a"/>'
                 + f'<g transform="translate(0 -96)">{goose9(-10, 0, .3, pose="dance")}</g>')
        doors = (f'<path d="M-56 -230 Q-150 -200 -150 -150 Q-150 -100 -56 -70 Q-90 -150 -56 -230 Z" fill="#5a8ae0" {O}/>'
                 f'<path d="M56 -230 Q150 -200 150 -150 Q150 -100 56 -70 Q90 -150 56 -230 Z" fill="#5a8ae0" {O}/>'
                 f'<path d="M-120 -170 l10 10 l-10 10 M120 -170 l-10 10 l10 10" fill="none" stroke="#ffc94a" stroke-width="5"/>')
        g = egg + inner + doors + stand
    else:
        g = egg + f'<path d="M0 -254 V-46" stroke="#2a4fa0" stroke-width="5"/><path d="M-60 -180 Q0 -160 60 -180 M-70 -120 Q0 -100 70 -120" fill="none" stroke="#ffc94a" stroke-width="6"/>' + stand
    n = NOTES([(-130, -260), (110, -300), (150, -220)]) if notes_ and open_ else ""
    return f'<g transform="translate({x} {y}) scale({s})">{g}{n}</g>'

def eastereggs(pts):
    pats = ("#ff8fc0", "#7cc7ff", "#ffd23f", "#9be07a", "#c9a2e8")
    out = []
    for k, (ex, ey, sc) in enumerate(pts):
        c = pats[k % len(pats)]
        out.append(f'<g transform="translate({ex} {ey}) scale({sc})"><ellipse cx="0" cy="0" rx="26" ry="34" fill="{c}" {O4}/>'
                   f'<path d="M-24 -6 l8 -8 l8 8 l8 -8 l8 8 l8 -8 l8 8" fill="none" stroke="#fff" stroke-width="5"/><circle cx="0" cy="16" r="6" fill="#fff"/></g>')
    return "".join(out)

def vase(x, y, s=1):
    fl = "".join(f'<path d="M0 -80 L{fx * .5:.0f} {fy + 30}" stroke="#3f8f3a" stroke-width="6"/>' for fx, fy in ((-60, -170), (0, -200), (60, -170), (-30, -140), (40, -130)))
    heads = "".join(f'<circle cx="{fx}" cy="{fy}" r="22" fill="{c}" {O4}/><circle cx="{fx}" cy="{fy}" r="8" fill="#ffd23f"/>' for (fx, fy), c in zip(((-60, -170), (0, -200), (60, -170), (-30, -140), (40, -130)), ("#ff8fc0", "#ffd23f", "#ffffff", "#7cc7ff", "#ff9f1c")))
    return f'<g transform="translate({x} {y}) scale({s})">{fl}{heads}<path d="M-34 0 Q-50 -50 -20 -80 H20 Q50 -50 34 0 Z" fill="#7cc7ff" {O}/><path d="M-30 -40 H30" stroke="#fff" stroke-width="6"/></g>'

def openbox(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-110 -100 L-150 -150 L-70 -150 Z M110 -100 L150 -150 L70 -150 Z" fill="#d9a066" {O4}/>'
            f'<rect x="-110" y="-100" width="220" height="100" fill="#c98a4b" {O}/>' + eastereggs([(-60, -100, .8), (-10, -110, .85), (44, -100, .8)])
            + '<path d="M-110 -100 H110" stroke="#fff6d8" stroke-width="10"/></g>')

def storybook(x, y, s=1, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M0 -10 Q-60 -30 -120 -10 V-150 Q-60 -170 0 -150 Q60 -170 120 -150 V-10 Q60 -30 0 -10 Z" fill="#fff6e4" {O}/>'
            f'<path d="M0 -150 V-10" stroke="{K}" stroke-width="5"/><path d="M-100 -120 h70 M-100 -100 h60 M-100 -80 h70 M20 -120 h70 M20 -100 h60" stroke="#c9b8a6" stroke-width="5"/>'
            f'<path d="M-124 -6 Q-60 -26 0 -6 Q60 -26 124 -6 V6 Q60 -14 0 6 Q-60 -14 -124 6 Z" fill="#8a3a24" {O4}/></g>')

def frame_story(inner):
    """the story pages sit inside a gold storybook border"""
    return (inner + f'<rect x="14" y="14" width="572" height="572" rx="26" fill="none" stroke="#ffc94a" stroke-width="16"/>'
            f'<rect x="14" y="14" width="572" height="572" rx="26" fill="none" stroke="{K}" stroke-width="4"/>'
            + "".join(f'<circle cx="{cx}" cy="{cy}" r="12" fill="#ffc94a" {O4}/>' for cx, cy in ((30, 30), (570, 30), (30, 570), (570, 570))))

def snow(seed=3, n=26):
    r = random.Random(seed)
    return part("twinkle", "".join(f'<circle cx="{r.randint(10, 590)}" cy="{r.randint(10, 560)}" r="{r.randint(4, 8)}" fill="#fff" stroke="#9fb0c8" stroke-width="2"/>' for _ in range(n)))

def shelf(x, y, w=260):
    return f'<rect x="{x - w / 2}" y="{y}" width="{w}" height="18" fill="#a0683a" {O4}/><path d="M{x - w / 2 + 30} {y + 18} l20 30 M{x + w / 2 - 30} {y + 18} l-20 30" stroke="{K}" stroke-width="8"/>'

def eggstand(x, y, s=1, c="#ff8fc0"):
    """one decorated egg on a little gold stand (stand base at y)"""
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-16 0 L-22 12 H22 L16 0 Z" fill="#ffc94a" {O4}/><ellipse cx="0" cy="-32" rx="24" ry="32" fill="{c}" {O4}/>'
            f'<path d="M-22 -36 l7 -7 l7 7 l7 -7 l7 7 l7 -7 l7 7" fill="none" stroke="#fff" stroke-width="5"/></g>')

def livingroom(wall="#fff1d6", floor="#d9a066"):
    return room(wall, floor, 470) + f'<rect x="420" y="70" width="130" height="150" rx="10" fill="#cfeaff" {O}/><path d="M485 70 V220 M420 145 H550" stroke="#a0683a" stroke-width="8"/>'

def cottage_room(wall="#e8d2b0", floor="#a8743a"):
    return room(wall, floor, 480) + "".join(f'<path d="M0 {yy} H600" stroke="#d4bc94" stroke-width="4"/>' for yy in (120, 220, 320, 420))

def NOTES(pts, s=1):
    """drifting music notes at the given points"""
    return notes([(x, y, s) for x, y in pts], "#7c4dff")

P = {}
# cover: Anna holds the open music box; the little goose dances; Grandma smiles behind her
P["cover"] = svg("#fff1d6", livingroom() + granny(420, 560, .72, "smile")
    + person("anna", 170, 590, .78, "excited") + musicbox(285, 440, .42) + NOTES([(80, 120), (330, 90), (150, 60)]))

# p3 Anna loved Easter: the flowers and the Easter eggs her grandmother brought
P["p3"] = svg("#e8f6ff", livingroom("#e8f6ff", "#c9a77a") + f'<rect x="30" y="400" width="380" height="30" rx="8" fill="#e8b468" {O}/><path d="M70 430 V560 M370 430 V560" stroke="{K}" stroke-width="16"/>'
    + vase(110, 400, .9) + openbox(290, 400, .9) + person("anna", 500, 600, .62, "happy"))

# p4 Anna's mother puts the old Easter eggs on the shelf; Anna watches
P["p4"] = svg("#ffe9f0", room("#ffe9f0", "#c9a77a", 470) + shelf(390, 230, 300)
    + eggstand(290, 230, 1, "#ff8fc0") + eggstand(360, 230, 1, "#7cc7ff") + eggstand(430, 230, 1, "#ffd23f")
    + person("annamom", 460, 600, .85, "smile", wave=True, over=eggstand(128, -490, 1.3, "#9be07a")) + person("anna", 160, 600, .62, "lookup"))

# p5 "Grandmother brought this for you," her mother said.  "A music box!"
P["p5"] = svg("#fff1d6", livingroom() + person("annamom", 390, 600, .85, "smile") + musicbox(305, 425, .42, open_=False)
    + person("anna", 150, 600, .62, "excited", wave="both"))

# p6 the music box plays, the doors open: "Is that a dancing goose?"
P["p6"] = svg("#ffe9c8", f'<rect width="600" height="600" fill="#ffe9c8"/><rect y="470" width="600" height="130" fill="#c98a4b"/><path d="M0 470 H600" stroke="{K}" stroke-width="6"/>'
    + seated(0, 0, 600, bust("anna", 120, 300, .9, "lookup"), "an6") + musicbox(400, 520, 1.25) + NOTES([(300, 100), (520, 90)]))

# p7 Anna sits by her grandmother: "Why is there a dancing goose in a blue egg?"
P["p7"] = svg("#ffe2d0", livingroom("#ffe2d0", "#b07a4a")
    + sofa_with(300, 580, 480, gran_bust(380, 300, .62, "smile") + bust("anna", 200, 340, .52, "lookup"), cid="s7")
    + musicbox(200, 470, .35, notes_=False))

# p8 "There is an old story about this goose."  "Will you read it to me?"
P["p8"] = svg("#e8f0ff", livingroom("#e8f0ff", "#b07a4a")
    + sofa_with(300, 580, 480, gran_bust(380, 300, .62, "happy") + bust("anna", 200, 340, .52, "happy"), "#ef8f6c", "#d97050", cid="s8")
    + storybook(380, 545, .9))

# p9 (story) once there was a kind old woman; she lived far away from her family and felt very alone
far = (f'<rect width="600" height="600" fill="#e0eefc"/>' + part("drift", cloud(140, 90, .5)) + hills(380, "#a8d86a", "#8bc85a")
    + house(495, 330, 80, 60, "#ffd27a", "#ef6f6c") + house(420, 340, 60, 50, "#b9a0e8", "#7c4dff")
    + f'<path d="M-10 610 Q150 470 330 470 Q480 470 610 430 V610 Z" fill="#7cbf5a" {O}/>' + house(150, 520, 200, 160, "#fff1d6", "#a0683a", "#3f6fb5"))
P["p9"] = svg("#e0eefc", frame_story(far + oldwoman(330, 580, .55, "sad")))

# p10 (story) she sat by her fire at night and played her music box; she loved the music but didn't dance
P["p10"] = svg("#3b2f6b", frame_story(cottage_room("#7a5a8a", "#5a3a2a") + fireplace(160, 480, 260, 300) + musicbox(160, 176, .28, open_=True)
    + rocker(400, 560, gran_bust(400, 300, .62, "smile", p=KD.P(style="bun", hair="#e4e4e4", shirt="#3f6fb5", neck="round")), "r10")
    + NOTES([(80, 90), (260, 60)])))

# p11 (story) one day she saw a hurt goose in the snow and took it home to help it
P["p11"] = svg("#dfe8f2", frame_story(f'<rect width="600" height="600" fill="#dfe8f2"/>' + "".join(pine(px, 420, .7) for px in (70, 210, 520))
    + f'<path d="M-10 420 Q300 390 610 420 V610 H-10 Z" fill="#ffffff" {O}/>' + oldwoman(220, 580, .7, "sad") + goose9(410, 560, .6, pose="hurt") + snow(11)))

# p12 (story) the goose was well again; it laid one blue egg to thank her; then it flew away
P["p12"] = svg("#ffe9d6", frame_story(cottage_room("#efd8b8", "#a8743a")
    + f'<rect x="300" y="70" width="240" height="210" rx="12" fill="#bfe3ff" {O}/><path d="M420 70 V280 M300 175 H540" stroke="#a0683a" stroke-width="10"/>'
    + goose9(460, 230, .4, pose="fly") + basket(170, 560, 1.1) + f'<ellipse cx="170" cy="470" rx="34" ry="44" fill="#3f6fd0" {O}/>' + oldwoman(420, 590, .58, "smile")))

# p13 (story) she took care of the blue egg all winter; one day: crack! then: peep!  "A baby goose!"
shell = f'<path d="M230 500 Q220 420 260 400 L280 420 L300 396 L320 420 L340 400 Q380 420 370 500 Z" fill="#3f6fd0" {O}/>'
P["p13"] = svg("#f2e2f8", frame_story(cottage_room("#f2e2f8", "#a8743a") + basket(300, 580, 1.4) + gosling(300, 460, .9) + shell
    + part("twinkle", f'<path d="M200 330 l20 20 M400 330 l-20 20 M300 300 v26" stroke="#ff9f1c" stroke-width="8" stroke-linecap="round"/>')))

# p14 (story) the baby goose loved the kind woman and stayed with her always; she never felt alone again
P["p14"] = svg("#e8f6ff", frame_story(street("#e8f6ff", 470) + shop(110, 470, 200, 260, "#ffd27a", "#3f6fb5", "BREAD") + shop(480, 470, 200, 300, "#b9e0a8", "#ef4b3c", "SHOP")
    + oldwoman(345, 590, .66, "happy") + goose9(480, 590, .5, flip=True)))

# p15 (story) now the woman played her music box by the fire, and she and the goose danced!  "That's my dancing goose!"
P["p15"] = svg("#ffe0c0", frame_story(cottage_room("#f3cfa0", "#a8743a") + fireplace(300, 470, 300, 290) + musicbox(300, 176, .3)
    + oldwoman(200, 590, .62, "excited", wave=True) + goose9(420, 590, .6, flip=True, pose="dance") + NOTES([(90, 110), (510, 120)])))

# p16 "I loved that story!"  Anna and the dancing goose danced around and around her grandmother
swirl = part("drift", '<path d="M80 420 Q60 300 160 260 M520 420 Q560 300 450 250" fill="none" stroke="#ff8fc0" stroke-width="8" stroke-linecap="round" stroke-dasharray="4 18"/>')
P["p16"] = svg("#fff1d6", livingroom() + swirl + granny(330, 570, .72, "smile")
    + person("anna", 150, 600, .62, "excited", wave=True, over=musicbox(140, -480, .4, notes_=False)) + NOTES([(470, 140), (520, 260), (90, 110)]))

save("anna-and-the-dancing-goose", P)
