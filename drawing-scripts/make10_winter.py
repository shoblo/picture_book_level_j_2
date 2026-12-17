"""Winter Vacation — new pictures for Picture books 10th part 2 (our own drawings, not the book's).
Denise and her three friends (Marcus and two girls) are new roster people.
From the shared library: person, bust, arm, cut_below, think, table, rug, bigbook, clockface, soundword, notes,
sparkle, house-free indoor room walls.
New: a winter window (grey sky, or snow falling), a jigsaw puzzle, a board game, a telephone handset, a lamp-free
blanket stage, a wooden-spoon microphone, a pad of paper on an easel, markers, a CD player, game cards with
scribbled directions, a card box, a front door, a light bulb idea.
Moving parts: eyes blink, music notes and snowflakes twinkle, the dancer's card wags. The sun never appears
(it is a grey winter day)."""
from b10lib import *

ROSTER.update({
    "denise": (KD.P(style="braids", hair="#3a2418", bow="#2f9be1", shirt="#ff6f91"), SKINS["tan"], dict(shirt="#ff6f91", pants="#3f6fb5", shoes="#ffffff")),
    "marcus": (KD.P(style="short", hair="#1f1a17", shirt="#3fbf7f"), SKINS["dark"], dict(shirt="#3fbf7f", pants="#3d4b5c", shoes="#ef4b3c")),
    "ella": (KD.P(style="long", hair="#e8c050", shirt="#9a5ad9"), SKINS["light"], dict(shirt="#9a5ad9", pants="#2f4f8a", shoes="#ffd23f")),
    "rosa": (KD.P(style="bun", hair="#6b3a20", shirt="#ffb347"), SKINS["brown"], dict(shirt="#ffb347", pants="#7a3a5a", shoes="#ffffff")),
})
WALL, FLOOR = "#e9f1ff", "#c99a66"


def winwin(x, y, w=170, h=150, snow=False):
    """a window, top-left x, y; grey winter sky, or snow falling"""
    flakes = ""
    if snow:
        pts = [(x + 20 + (i * 37) % (w - 30), y + 18 + (i * 53) % (h - 26)) for i in range(12)]
        flakes = part("twinkle", "".join(f'<circle cx="{px}" cy="{py}" r="6" fill="#fff" stroke="#9aa8bd" stroke-width="2"/>' for px, py in pts))
        flakes += f'<path d="M{x} {y + h - 18} Q{x + w / 2} {y + h - 34} {x + w} {y + h - 18} V{y + h} H{x} Z" fill="#fff"/>'
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#cdd5df" {O}/>' + flakes
            + f'<path d="M{x + w / 2} {y} V{y + h} M{x} {y + h / 2} H{x + w}" stroke="{K}" stroke-width="6"/>'
            + f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="none" {O}/><rect x="{x - 12}" y="{y + h}" width="{w + 24}" height="14" rx="5" fill="#fff" {O4}/>')


def indoor(fy=470, win=(390, 70), snow=False):
    return f'<rect width="600" height="{fy}" fill="{WALL}"/><rect y="{fy}" width="600" height="{600 - fy}" fill="{FLOOR}" {O}/>' + (winwin(*win, snow=snow) if win else "")


def puzzle(x, y, s=1):
    """a jigsaw puzzle on a table top, centre x, y"""
    cs = ("#ef4b3c", "#ffd23f", "#2f9be1", "#3fbf7f", "#ff8fd0", "#ff9f1c")
    pcs = "".join(f'<rect x="{-90 + (i % 3) * 60}" y="{-30 + (i // 3) * 30}" width="60" height="30" fill="{c}" stroke="{K}" stroke-width="4"/>' for i, c in enumerate(cs))
    return (f'<g transform="translate({x} {y}) scale({s})">{pcs}'
            f'<g transform="translate(130 10) rotate(20)"><rect x="-26" y="-14" width="52" height="28" fill="#7c4dff" {O4}/><circle cx="26" cy="0" r="8" fill="#7c4dff" {O4}/></g></g>')


def boardgame(x, y, s=1):
    sq = "".join(f'<rect x="{-120 + i * 40}" y="-20" width="40" height="40" fill="{c}" stroke="{K}" stroke-width="3"/>' for i, c in enumerate(("#ef4b3c", "#fff", "#ffd23f", "#fff", "#2f9be1", "#fff")))
    return (f'<g transform="translate({x} {y}) scale({s}) skewX(-20)"><rect x="-140" y="-40" width="280" height="80" rx="8" fill="#3fbf7f" {O}/>{sq}</g>'
            f'<g transform="translate({x - 50} {y - 22}) scale({s})"><path d="M-10 0 Q-10 -30 0 -30 Q10 -30 10 0 Z" fill="#7c4dff" {O4}/></g>'
            f'<g transform="translate({x + 170 * s} {y}) scale({s})"><rect x="-18" y="-18" width="36" height="36" rx="6" fill="#fff" {O4}/><circle cx="-7" cy="-7" r="4" fill="{K}"/><circle cx="7" cy="7" r="4" fill="{K}"/></g>')


def bulb(x, y, s=1):
    rays = "".join(f'<path d="M{70 * math.cos(a):.0f} {70 * math.sin(a) - 10:.0f} L{95 * math.cos(a):.0f} {95 * math.sin(a) - 10:.0f}" stroke="#ffb400" stroke-width="7" stroke-linecap="round"/>' for a in [math.pi + k * math.pi / 6 for k in range(7)])
    return part("twinkle", f'<g transform="translate({x} {y}) scale({s})">{rays}<circle cx="0" cy="-10" r="44" fill="#fff36b" {O}/>'
                f'<rect x="-22" y="30" width="44" height="30" rx="6" fill="#9aa3ad" {O4}/></g>')


def handset(x, y, s=1, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M-14 -60 Q-34 0 -14 60" fill="none" stroke="{K}" stroke-width="30" stroke-linecap="round"/>'
            f'<path d="M-14 -60 Q-34 0 -14 60" fill="none" stroke="#ef4b3c" stroke-width="20" stroke-linecap="round"/></g>')


def spoon(x, y, s=1, rot=0):
    """a wooden spoon held as a microphone: bowl at the top"""
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-7" y="-20" width="14" height="110" rx="7" fill="#d9a45a" {O4}/>'
            f'<ellipse cx="0" cy="-48" rx="24" ry="32" fill="#e8b468" {O4}/></g>')


def easelpad(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-80 0 L-40 -300 M80 0 L40 -300 M0 0 L0 -280" stroke="#8a5a34" stroke-width="14" stroke-linecap="round"/>'
            f'<path d="M-80 0 L-40 -300 M80 0 L40 -300" stroke="{K}" stroke-width="4" fill="none"/>'
            f'<rect x="-100" y="-330" width="200" height="220" rx="6" fill="#fff" {O}/><rect x="-100" y="-330" width="200" height="24" fill="#c9d3e0" {O4}/></g>')


def markers(x, y, s=1):
    cs = ("#ef4b3c", "#2f9be1", "#3fbf7f", "#ffd23f")
    return f'<g transform="translate({x} {y}) scale({s})">' + "".join(
        f'<g transform="translate({i * 34} 0)"><rect x="-12" y="-80" width="24" height="80" rx="6" fill="#fff" {O4}/><rect x="-12" y="-104" width="24" height="30" rx="8" fill="{c}" {O4}/></g>'
        for i, c in enumerate(cs)) + '</g>'


def cdplayer(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-110" y="-90" width="220" height="90" rx="20" fill="#5a6b80" {O}/>'
            f'<circle cx="0" cy="-45" r="34" fill="#c9d3e0" {O4}/><circle cx="0" cy="-45" r="8" fill="#5a6b80"/>'
            f'<circle cx="-75" cy="-45" r="20" fill="#2b2b30" {O4}/><circle cx="75" cy="-45" r="20" fill="#2b2b30" {O4}/><path d="M-60 -90 Q0 -150 60 -90" fill="none" stroke="{K}" stroke-width="8"/></g>')


def gamecard(x, y, s=1, rot=0, c="#fff8d6"):
    """a small game card with a scribbled direction"""
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-40" y="-28" width="80" height="56" rx="6" fill="{c}" {O4}/>'
            f'<path d="M-26 -10 q8 -6 16 0 t16 0 t16 0 M-26 8 q8 -6 16 0 t16 0" fill="none" stroke="#2f6fd0" stroke-width="4"/></g>')


def cardbox(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-80" y="-90" width="160" height="90" fill="#ffb347" {O}/>'
            f'<path d="M-80 -90 L-104 -122 L56 -122 L80 -90 Z" fill="#ffd27a" {O4}/><text x="0" y="-34" text-anchor="middle" {FONT} font-size="34" fill="{K}">?</text></g>')


def pencil(x, y, s=1, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-8" y="-70" width="16" height="70" fill="#ffd23f" {O4}/>'
            f'<path d="M-8 0 L0 20 L8 0 Z" fill="#f3cfa8" {O4}/></g>')


def frontdoor(x, y, w=170, h=330, open_=True):
    """a front door, bottom-left x, y; open shows the snowy-grey outside"""
    if open_:
        return (f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" fill="#cdd5df" {O}/><rect x="{x}" y="{y - 40}" width="{w}" height="40" fill="#9aa3ad"/>'
                f'<path d="M{x + w} {y - h} L{x + w + 60} {y - h + 30} L{x + w + 60} {y + 20} L{x + w} {y} Z" fill="#2f9be1" {O}/>')
    return f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" fill="#2f9be1" {O}/><circle cx="{x + w - 28}" cy="{y - h / 2}" r="10" fill="#ffd23f" {O4}/>'


def talkstage(x, y, w=300, h=70):
    """a blanket laid on the floor as a stage"""
    return (f'<path d="M{x - w / 2} {y} L{x - w / 2 + 40} {y - h} H{x + w / 2 - 40} L{x + w / 2} {y} Z" fill="#7c4dff" {O}/>'
            f'<path d="M{x - w / 2 + 20} {y - 12} L{x - w / 2 + 52} {y - h + 12} H{x + w / 2 - 52} L{x + w / 2 - 20} {y - 12} Z" fill="none" stroke="#ffd23f" stroke-width="5" stroke-dasharray="12 10"/>')


def held(who, x, y, s, expr, item_r="", item_l="", wave=False):
    """a whole person with things in their hands (item_r / item_l in body coordinates)"""
    return person(who, x, y, s, expr=expr, over=item_r + item_l, wave=wave)


P = {}
# cover: Denise with her wooden-spoon microphone, cards flying, snow at the window
P["cover"] = svg(WALL, indoor(snow=True) + talkstage(250, 560) + held("denise", 250, 545, .62, "excited", item_r=spoon(-92, -226, 1.2, -10), wave=False)
    + gamecard(90, 300, 1, -15) + gamecard(470, 330, 1, 12, "#d6f0ff") + notes([(90, 180, 1), (130, 140, .8)]))

# p3 Denise is bored. It is winter vacation, and she is out of ideas of things to do.
P["p3"] = svg(WALL, indoor() + held("denise", 250, 560, .62, "sad")
    + think(130, 120, 150, 110, text(130, 140, "?", 70, "#7c4dff"), (250, 560 - 560 * .62)))

# p4 "I wish it would snow," she says. While Denise waits for snow, she does puzzles.
P["p4"] = svg(WALL, indoor() + cut_below(bust("denise", 200, 300, .62, "smile"), 440, "c4") + table(300, 600, 500, 160)
    + puzzle(310, 415, .9) + think(110, 110, 160, 110, "".join(f'<circle cx="{110 + dx}" cy="{110 + dy}" r="10" fill="#fff" stroke="#9aa8bd" stroke-width="3"/>' for dx, dy in ((-40, -10), (0, 14), (40, -16), (-14, -30), (26, 24))), (200, 300 - 98 * .62 - 20)))

# p5 She plays games. She reads books. One book she reads gives her a HUGE idea.
P["p5"] = svg(WALL, indoor() + boardgame(110, 555, .65) + person("denise", 260, 560, .62, "excited", over=bigbook(0, -260, .55))
    + bulb(250, 140, .9))

# p6 She calls three neighborhood friends and says, "Come to my house today at 2:00!"
P["p6"] = svg(WALL, indoor(win=None) + clockface(470, 140, 70, 2, 0) + bust("denise", 240, 290, 1, "excited",
    arms=arm("denise", "M-110 200 Q-200 120 -96 40", -96, 40), over=handset(-96, 10, 1.1, 0)))

# p7 Denise lays a blanket on the floor for a stage. She gets a wooden spoon for a microphone.
P["p7"] = svg(WALL, indoor() + talkstage(300, 580, 420, 100) + held("denise", 300, 560, .62, "happy", item_r=spoon(-92, -226, 1.2, -10)))

# p8 She gets markers and a big pad of paper. She also gets her CD player.
P["p8"] = svg(WALL, indoor() + easelpad(120, 560, .9) + held("denise", 300, 560, .62, "smile", item_r=markers(-150, -226, .6))
    + cdplayer(490, 560, .8) + notes([(450, 400, .8), (520, 370, .9)]))

# p9 Then she makes her game. She gets ten cards and writes a direction on each one.
cards9 = "".join(gamecard(80 + i * 50, 362, .62, (-8, 6, -4, 10, -6)[i % 5], ("#fff8d6", "#d6f0ff")[i % 2]) for i in range(10))
P["p9"] = svg(WALL, indoor() + cut_below(bust("denise", 300, 260, .62, "smile"), 390, "c9") + table(300, 600, 560, 220) + cards9 + pencil(370, 350, .8, 30))

# p10 DING DONG. Denise puts the cards in a box just as her friends arrive. "Ready to play Talent Show?" squeals Denise.
P["p10"] = svg(WALL, indoor(win=None) + frontdoor(330, 560, 200, 360) + person("marcus", 380, 560, .5, "happy", wave=True) + person("ella", 470, 560, .48, "excited")
    + person("rosa", 430, 575, .46, "smile") + held("denise", 170, 575, .62, "excited", item_r=cardbox(92, -190, .7)) + soundword(400, 90, "DING DONG", 38))

# p11 Marcus pulls the first card from the box. "Dance to a song," he reads. The friends laugh and cheer as Marcus dances.
P["p11"] = svg(WALL, indoor() + talkstage(300, 590, 360, 90) + person("marcus", 300, 570, .62, "excited", wave=True, over=part("wag", gamecard(-92, -240, 1, 10), "50% 100%"))
    + person("denise", 90, 590, .5, "happy") + person("ella", 520, 590, .5, "excited", wave=True) + notes([(170, 200, 1), (330, 140, .9)]))

# p12 All afternoon the friends play the game. ... They don't see that it's snowing.
P["p12"] = svg(WALL, indoor(snow=True) + easelpad(60, 560, .55) + held("rosa", 190, 570, .5, "happy", item_r=spoon(-92, -226, 1.2, -10))
    + person("marcus", 300, 580, .5, "excited", wave=True) + person("ella", 415, 585, .5, "happy") + person("denise", 530, 590, .5, "excited")
    + notes([(250, 230, .9), (320, 200, .8)]))

save("winter-vacation", P)
