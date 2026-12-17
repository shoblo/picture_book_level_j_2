"""Math Test Mix-Up — new pictures for Picture books 9th part 2.
Emily is roster girl Zoe, Joe is roster boy Ben, Mrs. Meed is the roster teacher (in a green cardigan here).
New props: a green chalkboard with sums, a wall clock, school desks with chairs, math test sheets (a big sheet
shows its name line, sums and red ticks or crosses; a small one is just ticks and crosses), a red pen, a pile of
returned tests, a "study" book, a thought cloud with a test inside.
Moving parts: eyes blink, the clock hands turn (spin), ticks twinkle, the stamp of Emily's foot shakes dust
(drift).  No sun in this book."""
from b9blib import *

EMILY, JOE, MEED = "zoe", "ben", "teacher"
TEACH = dict(shirt="#3f8a5a")

EM = dict(shirt="#ff5fa2", pants="#7c4dff")

def emily(x, y, s=.6, expr="happy", **k):
    """Emily: roster girl Zoe in a pink top, so she never looks like Mrs. Meed in green"""
    return person(EMILY, x, y, s, expr, colors=EM, **k)

def teacher(x, y, s=.62, expr="happy", over="", wave=False):
    return person(MEED, x, y, s, expr, over=over, wave=wave, colors=TEACH)

def classroom(board="3 + 4 = 7", wall="#fff1d6", floor="#d7b98a", fy=470):
    clock = (f'<circle cx="520" cy="80" r="44" fill="#fff" {O}/>' + part("spin", f'<path d="M520 80 V50" stroke="{K}" stroke-width="6" stroke-linecap="round"/>', "520px 80px")
             + f'<path d="M520 80 H542" stroke="{K}" stroke-width="7" stroke-linecap="round"/><circle cx="520" cy="80" r="5" fill="{K}"/>')
    chalk = (f'<rect x="40" y="40" width="400" height="200" rx="6" fill="#2f5a46" stroke="#a8743f" stroke-width="14"/>'
             f'<text x="240" y="160" text-anchor="middle" font-size="54" fill="#f6f6ee" {FONT}>{board}</text>')
    return f'<rect width="600" height="600" fill="{wall}"/><rect y="{fy}" width="600" height="140" fill="{floor}" {O}/>' + chalk + clock

def testsheet(x, y, s=1, rot=0, name="", ticks=6, crosses=0, big=True):
    """a math test, centre x,y (200 x 260 at s=1): name line, rows of sums, a red tick or cross on each row"""
    rows = ticks + crosses
    marks = []
    for i in range(min(rows, 7)):
        yy = -70 + i * 26
        marks.append(f'<path d="M-70 {yy} h70" stroke="#5a6a7a" stroke-width="5" stroke-linecap="round"/>')
        if i < crosses:
            marks.append(f'<path d="M30 {yy - 8} l16 16 M46 {yy - 8} l-16 16" stroke="#ef3b2c" stroke-width="5" stroke-linecap="round"/>')
        else:
            marks.append(f'<path d="M28 {yy} l8 8 l16 -18" fill="none" stroke="#ef3b2c" stroke-width="5" stroke-linecap="round"/>')
    nm = f'<text x="-50" y="-96" font-size="22" fill="#2f4f9a" {FONT}>{name}</text>' if name else ""
    head = f'<path d="M-80 -100 H60" stroke="#9fb0c8" stroke-width="3"/>' if big else ""
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-100" y="-130" width="200" height="260" rx="6" fill="#ffffff" {O}/>'
            f'{head}{nm}{"".join(marks)}</g>')

def schooldesk(x, y, w=200, items=""):
    """a school desk, top at y; items drawn on top"""
    return (f'<rect x="{x - w / 2 + 14}" y="{y + 16}" width="16" height="{586 - y - 16}" fill="#8a96a0" {O4}/><rect x="{x + w / 2 - 30}" y="{y + 16}" width="16" height="{586 - y - 16}" fill="#8a96a0" {O4}/>'
            f'<rect x="{x - w / 2}" y="{y}" width="{w}" height="22" rx="6" fill="#e0a85a" {O}/>{items}')

def bust_at_desk(who, x, y, s, expr, desk_y, cid, colors=None):
    """a pupil sitting behind a desk: the body is clipped at the desk top"""
    return f'<clipPath id="{cid}"><rect x="0" y="0" width="600" height="{desk_y}"/></clipPath><g clip-path="url(#{cid})">{person(who, x, y, s, expr, colors=colors)}</g>'

def redpen(x, y, s=1, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-8" y="-70" width="16" height="90" rx="4" fill="#ef3b2c" {O4}/><path d="M-8 20 L0 40 L8 20 Z" fill="#ffffff" {O4}/></g>'

def stack(x, y):
    return "".join(f'<rect x="{x - 70 + k * 3}" y="{y - 14 - k * 8}" width="140" height="16" rx="3" fill="#ffffff" {O4}/>' for k in range(5))

def studybook(x, y, s=1, c="#2f9be1"):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 L-90 -16 V-110 L0 -94 Z" fill="#ffffff" {O}/><path d="M0 0 L90 -16 V-110 L0 -94 Z" fill="#ffffff" {O}/>'
            f'<text x="-46" y="-50" text-anchor="middle" font-size="26" fill="#2f4f9a" {FONT}>2+2</text><text x="46" y="-50" text-anchor="middle" font-size="26" fill="#2f4f9a" {FONT}>5-1</text>'
            f'<path d="M-92 -12 L0 6 L92 -12 V-2 L0 16 L-92 -2 Z" fill="{c}" {O4}/></g>')

P = {}
# cover: Emily and Joe both reach for the same test with one mistake
P["cover"] = svg("#fff1d6", classroom("? + ? = ?") + emily(160, 600, .66, "mad") + person(JOE, 450, 600, .7, "mad")
    + testsheet(300, 360, .9, -6, "", 5, 1))

# p3 Emily couldn't wait to get her test back: she had studied hard and knew she had done well
P["p3"] = svg("#fff1d6", classroom("8 - 3 = 5") + schooldesk(300, 470, 260, studybook(250, 466, .6) + f'<rect x="330" y="440" width="70" height="30" rx="4" fill="#ffd23f" {O4}/>')
    + bust_at_desk(EMILY, 300, 640, .62, "excited", 470, "d3", EM))

# p4 Mrs. Meed handed back all the tests, but Emily and Joe didn't get theirs
P["p4"] = svg("#fff1d6", classroom("6 + 6 = 12") + teacher(150, 600, .66, "smile", over=stack(-40, -220))
    + schooldesk(320, 480, 170, testsheet(320, 450, .25, 0, "", 6, 0)) + bust_at_desk("nina", 320, 650, .5, "happy", 480, "d4a")
    + schooldesk(500, 480, 170) + bust_at_desk(JOE, 470, 650, .5, "lookup", 480, "d4b") + bust_at_desk(EMILY, 545, 640, .44, "lookup", 480, "d4c", EM))

# p5 "I have two tests without names. Do you know which test is yours?" Mrs. Meed asked Emily and Joe
P["p5"] = svg("#fff1d6", classroom("? + ? = ?") + teacher(300, 600, .72, "smile", over=testsheet(-110, -220, .55, -8, "", 4, 0) + testsheet(110, -220, .55, 8, "", 3, 2))
    + emily(90, 600, .5, "lookup") + person(JOE, 510, 600, .52, "lookup"))

# p6 one test had one mistake, but the other had fifteen mistakes
P["p6"] = svg("#e8f0ff", f'<rect width="600" height="600" fill="#e8f0ff"/>' + testsheet(160, 290, 1.3, -4, "", 6, 1) + testsheet(440, 290, 1.3, 5, "", 0, 7)
    + f'<circle cx="160" cy="520" r="40" fill="#3fbf7f" {O}/><text x="160" y="536" text-anchor="middle" font-size="46" fill="#fff" {FONT}>1</text>'
    + f'<circle cx="440" cy="520" r="40" fill="#ef3b2c" {O}/><text x="440" y="534" text-anchor="middle" font-size="40" fill="#fff" {FONT}>15</text>')

# p7 Emily reached for the paper with one mistake: "This one is mine." Joe said, "No, I think it's mine."
P["p7"] = svg("#fff1d6", classroom("2 + 5 = 7") + schooldesk(300, 470, 220, testsheet(300, 440, .3, 0, "", 6, 1))
    + emily(140, 600, .62, "excited", wave=True) + person(JOE, 470, 600, .64, "mad"))

# p8 "It looks like my writing," Emily said. "It looks like mine, too," Joe said. Emily stomped her foot: "I know it's mine!"
dust = part("drift", f'<path d="M180 590 q-30 -10 -40 -30 M240 590 q30 -10 40 -30" fill="none" stroke="#a8743f" stroke-width="6" stroke-linecap="round"/>')
P["p8"] = svg("#fff1d6", classroom("9 - 4 = 5") + dust + emily(210, 600, .7, "mad") + person(JOE, 450, 600, .66, "sad"))

# p9 "Your name isn't on it," Joe said. "Neither is yours," Emily said back
P["p9"] = svg("#fff1d6", classroom("4 + 4 = 8") + person(JOE, 170, 600, .66, "mad", over=testsheet(92, -250, .5, 6, "", 6, 1)) + emily(430, 600, .62, "mad"))

# p10 "There's only one thing to do since you can't decide," Mrs. Meed said. "What's that?" Emily and Joe asked
P["p10"] = svg("#fff1d6", classroom("? + ? = ?") + teacher(150, 600, .74, "happy") + emily(360, 600, .52, "lookup") + person(JOE, 490, 600, .54, "lookup"))

# p11 "You'll both have to take the test again." Emily and Joe groaned. "This time, please follow all the directions."
P["p11"] = svg("#fff1d6", classroom("Test again") + teacher(140, 600, .72, "smile", wave=True) + emily(360, 600, .52, "sorry") + person(JOE, 490, 600, .54, "sorry"))

# p12 "First, write your name on your paper. Then answer the questions. When you're finished, bring me your test."
P["p12"] = svg("#fff1d6", classroom("1. Name") + teacher(510, 600, .66, "smile")
    + schooldesk(170, 480, 200, testsheet(170, 450, .3, 0, "", 0, 0) + redpen(230, 446, .5, 70)) + bust_at_desk(EMILY, 140, 650, .5, "happy", 480, "d12a", EM)
    + schooldesk(380, 480, 180, testsheet(380, 450, .3, 0, "", 0, 0)) + bust_at_desk(JOE, 380, 650, .5, "lookdown", 480, "d12b"))

# p13 Emily thought the test was easy; she didn't miss any questions
P["p13"] = svg("#e9f7e0", f'<rect width="600" height="600" fill="#e9f7e0"/>' + testsheet(420, 280, 1.5, 4, "Emily", 7, 0)
    + emily(160, 600, .7, "excited", wave="both") + part("twinkle", stars([(300, 90, .6), (560, 470, .5)], "#ffd23f")))

# p14 Joe thought it was hard; he missed twelve questions
P["p14"] = svg("#e8eef8", f'<rect width="600" height="600" fill="#e8eef8"/>' + testsheet(180, 280, 1.5, -4, "Joe", 1, 6)
    + person(JOE, 440, 600, .7, "sad"))

# p15 Emily: "Next time, I'll put my name on my paper." Joe: "Next time, I'll study for the test."
P["p15"] = svg("#fff1d6", classroom("Next time!") + emily(160, 600, .64, "smile", over=testsheet(92, -250, .5, 6, "Emily", 6, 0))
    + person(JOE, 440, 600, .66, "smile", over=studybook(-92, -220, .7)))

# p16 "I could help you study," Emily offered. "Would you?" Joe asked. "Then maybe I'll do as well as you."
P["p16"] = svg("#fff6d8", f'<rect width="600" height="600" fill="#fff6d8"/><rect y="470" width="600" height="140" fill="#d7b98a" {O}/>'
    + schooldesk(300, 470, 360, studybook(300, 460, .8, "#3fbf7f")) + bust_at_desk(EMILY, 170, 700, .72, "happy", 470, "d16a", EM) + bust_at_desk(JOE, 430, 700, .74, "excited", 470, "d16b")
    + heart(300, 120, .8))

save("math-test-mix-up", P)
