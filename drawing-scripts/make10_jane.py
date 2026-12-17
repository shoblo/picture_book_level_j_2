"""Jane Goodall — new pictures for Picture books 10th part 2 (a photo biography: every picture is a new drawing).
The people are made-up cartoon characters with our own looks, not likenesses of the real people in the photos:
"jane" (young Jane: "janegirl"; later, grey-haired: "janeold"), her mother, the scientist who invited her, and
other scientists. New chimps (no tail) sitting, with feelings (happy, sad, angry), a mother chimp with a baby,
a chimp using a stick on a termite mound.
From the shared library: person, bust, pine, tree, bush, sun, cloud, think, heart, coin, plane-free sky, globe.
New: a jungle background, a tent, a suitcase, a notebook and pencil, a termite mound, a tree stump, a podium with
microphones, a picture board.
Moving parts: eyes blink, chimps' heads tilt, hearts bob, leaves drift. The sun never moves."""
from b10lib import *

ROSTER.update({
    "jane": (KD.P(style="long", hair="#7a4a2a", shirt="#c9b48a", neck="collar"), SKINS["light"], dict(shirt="#c9b48a", pants="#8a7a5a", shoes="#6b4a33")),
    "janegirl": (KD.P(style="braids", hair="#7a4a2a", bow="#ef4b3c", shirt="#7cc7ff"), SKINS["light"], dict(shirt="#7cc7ff", pants="#3f6fb5", shoes="#ef4b3c")),
    "janeold": (KD.P(style="long", hair="#d9d9d9", shirt="#c9b48a", neck="collar"), SKINS["light"], dict(shirt="#c9b48a", pants="#8a7a5a", shoes="#6b4a33")),
    "janemom": (KD.P(style="bun", hair="#9a9a9a", shirt="#ff8fb8"), SKINS["light"], dict(shirt="#ff8fb8", pants="#7c4dff", shoes="#5a3a24")),
    "drl": (KD.P(style="bald", hair="#e8e8e8", shirt="#e8e2d0", neck="collar"), SKINS["light"], dict(shirt="#e8e2d0", pants="#6b5a4a", shoes="#3a2a20")),
    "sci1": (KD.P(style="short", hair="#2b2118", shirt="#ffffff", neck="collar"), SKINS["brown"], dict(shirt="#ffffff", pants="#3d4b5c", shoes="#2b2b2b")),
    "sci2": (KD.P(style="bun", hair="#c0601e", shirt="#ffffff", neck="collar"), SKINS["tan"], dict(shirt="#ffffff", pants="#5a4a3a", shoes="#2b2b2b")),
})
CH, FACE = "#3a2e2a", "#d9b08a"


def chimp(x, y, s=1, expr="happy", flip=False, arms="down", baby=False):
    """a chimpanzee sitting, seen from the front, bottom at y; expr: happy | sad | mad | calm; arms: down | up | hug"""
    f = -1 if flip else 1
    mouth = {"happy": f'<path d="M-24 -196 Q0 -176 24 -196" fill="none" stroke="{K}" stroke-width="5" stroke-linecap="round"/>',
             "sad": f'<path d="M-20 -182 Q0 -198 20 -182" fill="none" stroke="{K}" stroke-width="5" stroke-linecap="round"/>',
             "mad": f'<rect x="-22" y="-196" width="44" height="18" rx="6" fill="#fff" {O4}/><path d="M-10 -196 V-178 M2 -196 V-178 M14 -196 V-178" stroke="{K}" stroke-width="2"/>',
             "calm": f'<path d="M-14 -188 H14" stroke="{K}" stroke-width="5" stroke-linecap="round"/>'}[expr]
    brows = {"sad": f'<path d="M-36 -246 L-12 -256 M36 -246 L12 -256" stroke="{K}" stroke-width="6"/>',
             "mad": f'<path d="M-36 -258 L-12 -246 M36 -258 L12 -246" stroke="{K}" stroke-width="6"/>'}.get(expr, "")
    arm = {"down": ("M-50 -120 Q-80 -60 -60 -10", "M50 -120 Q80 -60 60 -10"),
           "up": ("M-50 -120 Q-110 -180 -100 -250", "M50 -120 Q110 -180 100 -250"),
           "hug": ("M-50 -120 Q-60 -60 0 -60", "M50 -120 Q60 -60 0 -60")}[arms]
    tears = part("bob", f'<path d="M-26 -226 q-8 14 0 20 q8 -6 0 -20 Z" fill="#6ec3ff" stroke="#2f7de1" stroke-width="2"/>') if expr == "sad" else ""
    kid = chimp(0, -40, .45, "happy") if baby else ""
    return (f'<g transform="translate({x} {y}) scale({s * f} {s})">'
            f'<ellipse cx="-50" cy="-10" rx="40" ry="18" fill="{CH}" {O4}/><ellipse cx="50" cy="-10" rx="40" ry="18" fill="{CH}" {O4}/>'
            f'<ellipse cx="0" cy="-80" rx="74" ry="86" fill="{CH}" {O}/><ellipse cx="0" cy="-70" rx="40" ry="50" fill="#6a5a4a"/>' + kid
            + "".join(f'<path d="{d}" fill="none" stroke="{K}" stroke-width="38" stroke-linecap="round"/><path d="{d}" fill="none" stroke="{CH}" stroke-width="26" stroke-linecap="round"/>' for d in arm)
            + part("tilt", f'<circle cx="-62" cy="-224" r="22" fill="{FACE}" {O4}/><circle cx="62" cy="-224" r="22" fill="{FACE}" {O4}/>'
                   f'<circle cx="0" cy="-230" r="64" fill="{CH}" {O}/><path d="M-46 -230 Q-50 -270 0 -268 Q50 -270 46 -230 Q50 -170 0 -166 Q-50 -170 -46 -230 Z" fill="{FACE}" {O4}/>'
                   + part("blink", f'<circle cx="-18" cy="-238" r="7" fill="{K}"/><circle cx="18" cy="-238" r="7" fill="{K}"/>') + brows
                   + f'<ellipse cx="-6" cy="-212" rx="4" ry="3" fill="{K}"/><ellipse cx="6" cy="-212" rx="4" ry="3" fill="{K}"/>' + mouth + tears, "50% 80%")
            + '</g>')


def jungle(gy=470):
    """a green forest with big trees and a grassy floor"""
    return (f'<rect width="600" height="600" fill="#cfeec0"/>' + tree(70, gy + 10, 1.1, "#3f9a3f") + tree(540, gy + 10, 1.2, "#2f8a3a")
            + f'<rect y="{gy}" width="600" height="{600 - gy}" fill="#7cc95a" {O}/>' + bush(300, gy + 10, .9, "#4fa53a"))


def branch(x0, y0, x1, y1):
    return f'<path d="M{x0} {y0} L{x1} {y1}" stroke="{K}" stroke-width="30" stroke-linecap="round"/><path d="M{x0} {y0} L{x1} {y1}" stroke="#8a5a34" stroke-width="20" stroke-linecap="round"/>'


def notebook(x, y, s=1, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-40" y="-50" width="80" height="100" rx="6" fill="#fff" {O4}/>'
            + "".join(f'<path d="M-28 {ly} H28" stroke="#9ab" stroke-width="3"/>' for ly in (-30, -14, 2, 18, 34))
            + f'<path d="M30 40 L80 -20" stroke="{K}" stroke-width="10" stroke-linecap="round"/><path d="M30 40 L80 -20" stroke="#ffd23f" stroke-width="5"/></g>')


def suitcase(x, y, s=1, c="#c0601e"):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-24 -90 V-110 H24 V-90" fill="none" stroke="{K}" stroke-width="8"/>'
            f'<rect x="-70" y="-90" width="140" height="90" rx="10" fill="{c}" {O}/><path d="M-40 -90 V0 M40 -90 V0" stroke="#8a3a10" stroke-width="6"/></g>')


def tent(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-140 0 L0 -170 L140 0 Z" fill="#e8c26a" {O}/>'
            f'<path d="M0 -170 L-40 0 H40 Z" fill="#a8782a" {O4}/><path d="M0 -170 V-190" stroke="{K}" stroke-width="6"/></g>')


def termites(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-90 0 Q-80 -120 -30 -170 Q0 -200 30 -170 Q80 -120 90 0 Z" fill="#c9905a" {O}/>'
            + "".join(f'<circle cx="{cx}" cy="{cy}" r="7" fill="#7a4a2a"/>' for cx, cy in ((-30, -60), (20, -100), (40, -40), (-10, -130)))
            + "".join(f'<ellipse cx="{ax}" cy="{ay}" rx="6" ry="4" fill="{K}"/>' for ax, ay in ((60, -30), (-50, -20), (10, -150))) + '</g>')


def stump(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-50 0 L-44 -60 H44 L50 0 Z" fill="#8a5a34" {O}/>'
            f'<ellipse cx="0" cy="-60" rx="44" ry="16" fill="#e8c38a" {O4}/><ellipse cx="0" cy="-60" rx="20" ry="7" fill="none" stroke="#c9a06a" stroke-width="3"/></g>')


def logs(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})">' + "".join(f'<rect x="-120" y="{-34 * (k + 1)}" width="240" height="34" rx="16" fill="#8a5a34" {O4}/><ellipse cx="120" cy="{-34 * k - 17}" rx="12" ry="16" fill="#e8c38a" {O4}/>' for k in range(3)) + '</g>'


def podium(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-90 0 L-70 -200 H70 L90 0 Z" fill="#6b4a33" {O}/>'
            f'<rect x="-100" y="-220" width="200" height="26" rx="6" fill="#8a5a34" {O}/>'
            + "".join(f'<path d="M{mx} -220 L{mx * .5:.0f} -280" stroke="{K}" stroke-width="6"/><ellipse cx="{mx * .5:.0f}" cy="-290" rx="12" ry="16" fill="#3d3d3d" {O4}/>' for mx in (-40, 0, 40)) + '</g>')


def picboard(x, y, w=260, h=180):
    """a board with chimp drawings pinned to it"""
    return (f'<rect x="{x - w / 2}" y="{y - h}" width="{w}" height="{h}" fill="#f2d9a0" {O}/>'
            + "".join(f'<rect x="{x - w / 2 + 20 + 80 * k}" y="{y - h + 30}" width="60" height="70" fill="#fff" {O4}/>' + f'<g transform="translate({x - w / 2 + 50 + 80 * k} {y - h + 96}) scale(.22)">{chimp(0, 0, 1, ("happy", "sad", "mad")[k])}</g>' for k in range(3)))


P = {}

# cover (silent): a scientist and a chimp friend in the forest
P["cover"] = svg("#cfeec0", jungle() + person("jane", 220, 600, .5, "happy") + chimp(400, 580, .95, "happy", flip=True) + heart(310, 230, .6))

# p3 The Watcher. As a young girl, Jane loved to watch animals and read stories about them ... dreamed of Africa ... wild animals.
P["p3"] = svg("#dff3ff", yard("#dff3ff", 470) + tree(500, 480, 1) + birdie(480, 250, .35) + person("janegirl", 180, 600, .48, "happy")
    + f'<g transform="translate(250 420)">{bigbook(0, 0, .45)}</g>' + think(200, 120, 260, 160, chimp(150, 190, .3) + palmtree(250, 200, .3), (180, 230)))

# p4 Off to Africa. Jane worked and saved her money ... a trip to Africa ... met Dr. Louis Leakey, a famous scientist.
P["p4"] = svg("#ffe8b8", f'<rect width="600" height="600" fill="#ffe8b8"/>' + sun(510, 80, 40) + f'<path d="M0 440 Q300 410 600 440 V600 H0 Z" fill="#e0b060" {O}/>'
    + f'<path d="M60 430 Q60 380 90 380 L110 330 Q130 330 120 380 Q150 380 150 430 Z" fill="#4f9a3a" {O4}/>' + palmtree(80, 450, .7)
    + person("jane", 230, 600, .48, "happy") + suitcase(300, 600, .7) + person("drl", 440, 600, .5, "happy", wave=True, hat=b_glasses()))

# p5 When Jane met Dr. Leakey, he needed help with a new animal study ... how chimpanzees behave ... work on the study with him.
P["p5"] = svg("#cfeec0", jungle() + person("drl", 120, 600, .46, "happy", hat=b_glasses()) + person("jane", 260, 600, .46, "happy")
    + chimp(450, 590, .9, "calm", arms="hug", baby=True))

# p6 Into the Forest. To work on the study, Jane and her mother moved to the country of Tanzania. They lived with chimpanzees in the Gombe Forest.
P["p6"] = svg("#cfeec0", jungle() + tent(330, 520, .9) + person("janemom", 120, 600, .44, "happy") + person("jane", 210, 600, .46, "happy")
    + branch(440, 170, 600, 230) + chimp(520, 220, .45, "happy") + chimp(90, 330, .35, "calm"))

# p7 The Gombe Gang. At first, most chimps were afraid ... Only a chimp she named David trusted her ... let her meet his family.
P["p7"] = svg("#cfeec0", jungle() + person("jane", 170, 600, .46, "happy", over=notebook(110, -250, .9))
    + chimp(380, 590, .8, "happy") + chimp(560, 470, .4, "calm", flip=True) + bush(540, 520, .9, "#3f8f3a"))

# p8 Jane wrote notes as she watched the chimps every day. Her notes upset many scientists ... their own beliefs and ideas.
P["p8"] = svg("#cfeec0", jungle() + branch(250, 200, 600, 160) + chimp(380, 200, .5, "happy") + chimp(500, 180, .45, "happy", flip=True, arms="up")
    + person("jane", 170, 600, .5, "happy", over=notebook(110, -250, .9)))

# p9 Jane said chimps were smart ... they used sticks as tools to dig up bugs ... chimps showed feelings, as humans do.
P["p9"] = svg("#cfeec0", jungle() + termites(420, 560, 1.1) + chimp(210, 590, .9, "happy")
    + f'<path d="M260 470 L370 450" stroke="{K}" stroke-width="10" stroke-linecap="round"/><path d="M260 470 L370 450" stroke="#a8782a" stroke-width="5" stroke-linecap="round"/>' + heart(120, 200, .6))

# p10 Jane saw chimps that were happy, sad, and angry. Each chimp behaved in its own way, just as humans do.
P["p10"] = svg("#cfeec0", jungle() + chimp(110, 560, .65, "happy", arms="up") + chimp(300, 560, .65, "sad") + chimp(490, 560, .65, "mad"))

# p11 Jane's work made some scientists think again about their old ideas ... might be wrong. Some scientists agreed with Jane.
P["p11"] = svg("#fff6e0", room("#fff6e0", "#d9a066", 470) + picboard(300, 300, 300, 200) + person("jane", 120, 600, .45, "happy", wave=True)
    + person("sci1", 380, 600, .44, "happy") + person("sci2", 500, 600, .42, "excited"))

# p12 Trouble in the Forest. Jane became very worried. People were cutting down trees. Hunters were stealing baby chimps.
P["p12"] = svg("#e8e0c8", f'<rect width="600" height="600" fill="#e8e0c8"/><rect y="440" width="600" height="170" fill="#b8a06a" {O}/>'
    + stump(320, 480, 1) + stump(450, 470, .8) + stump(560, 500, .9) + logs(430, 570, .8) + tree(80, 450, .9, "#3f9a3f")
    + chimp(80, 230, .4, "sad", arms="hug", baby=True) + person("jane", 220, 600, .46, "sad"))

# p13 Jane knew what she had to do. She talked about her work with many people all around the world ... help to save the chimps.
P["p13"] = svg("#dfe7f2", f'<rect width="600" height="600" fill="#dfe7f2"/>' + globe(470, 160, 90) + person("jane", 250, 520, .46, "happy", wave=True) + podium(250, 600, .9))

# p14 Jane Goodall Today. People trusted Jane and helped ... Today, over fifty years later, she still works to protect the forest and the chimpanzees.
P["p14"] = svg("#cfeec0", jungle() + person("janeold", 190, 600, .48, "happy") + chimp(390, 590, .8, "happy", flip=True) + chimp(520, 590, .5, "happy")
    + heart(300, 230, .7) + sun(300, 80, 38))

save("jane-goodall", P)
