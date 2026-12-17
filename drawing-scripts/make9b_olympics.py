"""Summer Olympics Events — new pictures for Picture books 9th part 2.
The book is photographs, so every page is a new cartoon.  Athletes are roster people in sports clothes (a swim
cap and goggles, a running vest with a number, a gymnast's leotard).  New here: a world globe with pins on many
cities, a stadium parade with plain coloured flags (no real countries), a swimming pool with lanes, three little
panels for three strokes, a high diving board, a running track with a finish line, a discus throw with its flight
path, a high-jump bar and a long-jump sand pit, gymnastics (a leap with ribbons of motion), a balance beam, still
rings, a wall of small sport icons, and gold, silver and bronze medals.  The Olympic rings and real flags are not
drawn.  Moving parts: eyes blink, water and motion lines drift, flags tilt, medals twinkle.  The sun never moves."""
from b9blib import *

SWIM = dict(shirt="#2f9be1", pants="#2f9be1", shoes="#f2c19a")
RUN = dict(shirt="#ef4b3c", pants="#2b2b36")
GYM = dict(shirt="#7c4dff", pants="#7c4dff", shoes="#f2c19a")

def swimcap(c="#ffd23f"):
    return f'<path d="M-100 -10 Q-104 -120 0 -124 Q104 -120 100 -10 Z" fill="{c}" {O}/><rect x="-70" y="-10" width="56" height="30" rx="12" fill="#7cc7ff" {O4}/><rect x="14" y="-10" width="56" height="30" rx="12" fill="#7cc7ff" {O4}/>'

def bib(n):
    return f'<rect x="-50" y="-360" width="100" height="70" rx="6" fill="#ffffff" {O4}/><text x="0" y="-310" text-anchor="middle" font-size="40" fill="#2b2118" {FONT}>{n}</text>'

def stadium(sky="#cfeeff", gy=430):
    stands = "".join(f'<rect x="{-10}" y="{180 + k * 40}" width="620" height="40" fill="{("#9aa3ad", "#b8c0ca")[k % 2]}"/>' for k in range(int((gy - 180) / 40) + 1))
    crowd = "".join(f'<circle cx="{cx}" cy="{cy}" r="9" fill="{("#ef4b3c", "#ffd23f", "#2f9be1", "#3fbf7f", "#ff5fa2")[(cx + cy) % 5]}"/>' for cx in range(20, 600, 34) for cy in range(200, gy - 20, 40))
    return f'<rect width="600" height="600" fill="{sky}"/>' + sun(520, 70, 30) + stands + crowd + f'<rect y="{gy}" width="600" height="180" fill="#d9603a" {O}/>' + "".join(f'<path d="M-10 {gy + 40 + k * 40} H610" stroke="#ffffff" stroke-width="4"/>' for k in range(4))

def pool(top=200):
    return (f'<rect width="600" height="600" fill="#e8f0ff"/><rect y="{top}" width="600" height="{610 - top}" fill="#5ac8f5" {O}/>'
            + "".join(f'<path d="M-10 {top + 60 + k * 100} H610" stroke="#ffffff" stroke-width="8" stroke-dasharray="20 14"/>' for k in range(4))
            + part("drift", "".join(f'<path d="M{x} {y} q20 -10 40 0 t40 0" fill="none" stroke="#ffffff" stroke-width="5"/>' for x, y in ((80, top + 130), (400, top + 230), (250, top + 330)))))

def swimmer(x, y, s=1, stroke="free", flip=False, cap="#ffd23f"):
    """a swimmer lying in the water, facing right; stroke: free, back, fly"""
    f = -1 if flip else 1
    skin = SKINS["tan"]
    arms = {"free": f'<path d="M40 -10 Q80 -90 140 -40" fill="none" stroke="{K}" stroke-width="26" stroke-linecap="round"/><path d="M40 -10 Q80 -90 140 -40" fill="none" stroke="{skin}" stroke-width="15" stroke-linecap="round"/>',
            "back": f'<path d="M20 -10 Q-20 -110 -80 -60" fill="none" stroke="{K}" stroke-width="26" stroke-linecap="round"/><path d="M20 -10 Q-20 -110 -80 -60" fill="none" stroke="{skin}" stroke-width="15" stroke-linecap="round"/>',
            "fly": "".join(f'<path d="M40 -10 Q60 {-100 + dy} 140 {-70 + dy}" fill="none" stroke="{K}" stroke-width="24" stroke-linecap="round"/><path d="M40 -10 Q60 {-100 + dy} 140 {-70 + dy}" fill="none" stroke="{skin}" stroke-width="13" stroke-linecap="round"/>' for dy in (0, 20))}[stroke]
    head = f'<circle cx="110" cy="-6" r="36" fill="{skin}" {O}/><path d="M76 -12 Q80 -50 110 -50 Q140 -50 146 -14 Z" fill="{cap}" {O4}/><rect x="112" y="-14" width="30" height="16" rx="6" fill="#7cc7ff" {O4}/>'
    return (f'<g transform="translate({x} {y}) scale({s * f} {s})"><ellipse cx="-20" cy="10" rx="110" ry="30" fill="#2f9be1" {O}/>{head}{arms}'
            + part("drift", f'<path d="M-150 10 q-20 -14 -40 0 M-150 26 q-20 -14 -40 0" fill="none" stroke="#ffffff" stroke-width="6" stroke-linecap="round"/>') + '</g>')

def water_band(y, h=90):
    return f'<rect x="-10" y="{y}" width="620" height="{h}" fill="#5ac8f5" fill-opacity=".85"/>'

def medal(x, y, c, n):
    return (f'<path d="M{x - 22} {y - 80} L{x} {y - 20} L{x + 22} {y - 80}" fill="none" stroke="#2f9be1" stroke-width="12"/>'
            + part("twinkle", f'<circle cx="{x}" cy="{y}" r="34" fill="{c}" {O}/>') + f'<text x="{x}" y="{y + 12}" text-anchor="middle" font-size="34" fill="#2b2118" {FONT}>{n}</text>')

def globe_pins(x, y, r=180):
    land = blob([(x - 60, y - 40, 60), (x - 20, y - 70, 40), (x + 70, y + 20, 70), (x - 40, y + 80, 40)], "#5bbf4a", w=5)
    pins = "".join(f'<path d="M{px} {py} l-12 -30 a14 14 0 1 1 24 0 Z" fill="#ef3b2c" {O4}/>' for px, py in ((x - 70, y - 30), (x + 60, y + 10), (x - 30, y + 80), (x + 100, y - 40), (x - 10, y - 90)))
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#5ab8e6" {O}/><clipPath id="gl"><circle cx="{x}" cy="{y}" r="{r}"/></clipPath><g clip-path="url(#gl)">{land}</g>{pins}'

def paradeflag(x, y, c1, c2, s=1):
    return (f'<path d="M{x} {y} V{y - 200 * s}" stroke="{K}" stroke-width="8"/>'
            + part("tilt", f'<rect x="{x}" y="{y - 200 * s}" width="{110 * s}" height="{70 * s}" fill="{c1}" {O4}/><rect x="{x}" y="{y - 200 * s + 23 * s}" width="{110 * s}" height="{24 * s}" fill="{c2}"/>', "0% 50%"))

def icon_tile(x, y, kind):
    inner = {"ball": '<circle cx="0" cy="0" r="30" fill="#ff8a1f" stroke="#2b2118" stroke-width="5"/><path d="M-30 0 H30 M0 -30 V30" stroke="#2b2118" stroke-width="4"/>',
             "bike": '<circle cx="-22" cy="12" r="18" fill="none" stroke="#2b2118" stroke-width="6"/><circle cx="24" cy="12" r="18" fill="none" stroke="#2b2118" stroke-width="6"/><path d="M-22 12 L0 -14 L24 12 M0 -14 H14" fill="none" stroke="#2b2118" stroke-width="6"/>',
             "racket": '<ellipse cx="-6" cy="-10" rx="22" ry="28" fill="#ffffff" stroke="#2b2118" stroke-width="6"/><path d="M6 14 L24 36" stroke="#2b2118" stroke-width="8"/><circle cx="24" cy="-20" r="9" fill="#ffd23f" stroke="#2b2118" stroke-width="4"/>',
             "boat": '<path d="M-36 6 H36 L24 24 H-24 Z" fill="#ef4b3c" stroke="#2b2118" stroke-width="5"/><path d="M0 6 V-34 L26 0 Z" fill="#ffffff" stroke="#2b2118" stroke-width="5"/>',
             "bow": '<path d="M-10 -34 Q24 0 -10 34" fill="none" stroke="#2b2118" stroke-width="7"/><path d="M-10 -34 V34" stroke="#2b2118" stroke-width="3"/><circle cx="24" cy="0" r="12" fill="#ef3b2c" stroke="#2b2118" stroke-width="4"/>',
             "horse": '<path d="M-30 20 V-6 Q-30 -20 -10 -20 H16 L26 -34 L36 -24 L28 -10 V20" fill="none" stroke="#2b2118" stroke-width="7" stroke-linejoin="round"/>',
             "glove": '<path d="M-24 30 V-6 Q-24 -30 4 -30 Q30 -30 30 -6 V14 Q30 30 12 30 Z" fill="#ef3b2c" stroke="#2b2118" stroke-width="5"/>',
             "net": '<path d="M-34 -20 H34 M-34 -4 H34 M-34 12 H34 M-20 -26 V20 M0 -26 V20 M20 -26 V20" stroke="#2b2118" stroke-width="3"/><circle cx="0" cy="-34" r="10" fill="#ffffff" stroke="#2b2118" stroke-width="4"/>',
             "weights": '<path d="M-30 0 H30" stroke="#2b2118" stroke-width="8"/><rect x="-42" y="-22" width="14" height="44" rx="4" fill="#3d4b5c" stroke="#2b2118" stroke-width="4"/><rect x="28" y="-22" width="14" height="44" rx="4" fill="#3d4b5c" stroke="#2b2118" stroke-width="4"/>'}[kind]
    return f'<rect x="{x - 56}" y="{y - 56}" width="112" height="112" rx="22" fill="#ffffff" {O}/><g transform="translate({x} {y})">{inner}</g>'

P = {}
# cover: three athletes on a podium with medals
podium = (f'<rect x="210" y="390" width="180" height="210" fill="#ffd23f" {O}/><rect x="40" y="450" width="170" height="150" fill="#c9ced6" {O}/><rect x="390" y="490" width="170" height="110" fill="#d9a066" {O}/>'
          f'<text x="300" y="470" text-anchor="middle" font-size="60" fill="#2b2118" {FONT}>1</text><text x="125" y="530" text-anchor="middle" font-size="54" fill="#2b2118" {FONT}>2</text><text x="475" y="560" text-anchor="middle" font-size="50" fill="#2b2118" {FONT}>3</text>')
P["cover"] = svg("#cfeeff", f'<rect width="600" height="600" fill="#cfeeff"/>' + part("twinkle", stars([(80, 90, .7), (300, 60, .7), (520, 100, .7)], "#ffd23f")) + podium
    + person("zoe", 300, 390, .42, "excited", wave="both", colors=RUN) + person("ben", 125, 450, .4, "happy", wave=True, colors=SWIM) + person("mia", 475, 490, .4, "smile", wave=True, colors=GYM))

# p3 The Summer Olympic Games: held every four years, in cities around the world
P["p3"] = svg("#e8f6ff", f'<rect width="600" height="600" fill="#e8f6ff"/>' + globe_pins(300, 300, 210) + "".join(badge(80 + k * 147, 560, str(k + 1), "#7c4dff", 28) for k in range(4)))

# p4 let's look at some of the games (the athletes walk in a parade with flags)
P["p4"] = svg("#cfeeff", stadium() + paradeflag(121, 420, "#ef3b2c", "#ffffff", .6) + paradeflag(321, 420, "#3fbf7f", "#ffd23f", .6) + paradeflag(521, 420, "#2f9be1", "#ffffff", .6)
    + person("dad", 70, 600, .4, "happy", wave=True) + person("aunt", 270, 600, .4, "happy", wave=True) + person("uncle", 470, 600, .4, "excited", wave=True))

# p5 Water Sports: there are many water sports; one is swimming
P["p5"] = svg("#e8f0ff", pool(200) + swimmer(220, 310, .9, "free", cap="#ef4b3c") + swimmer(380, 410, .9, "free", cap="#ffd23f") + swimmer(260, 510, .9, "free", cap="#3fbf7f"))

# p6 some races use only one kind of stroke; other races use many strokes (three panels)
def spanel(x, inner, cid):
    return f'<clipPath id="{cid}"><rect x="{x}" y="120" width="180" height="360" rx="20"/></clipPath><g clip-path="url(#{cid})"><rect x="{x}" y="120" width="180" height="360" fill="#5ac8f5"/>{inner}</g><rect x="{x}" y="120" width="180" height="360" rx="20" fill="none" {O}/>'
P["p6"] = svg("#e8f0ff", f'<rect width="600" height="600" fill="#e8f0ff"/>' + spanel(15, swimmer(100, 300, .6, "free", cap="#ef4b3c"), "s1") + spanel(210, swimmer(310, 300, .6, "back", cap="#ffd23f"), "s2") + spanel(405, swimmer(500, 300, .6, "fly", cap="#3fbf7f"), "s3"))

# p7 another water sport is diving; divers jump from high above the water
tower = f'<rect x="40" y="120" width="40" height="480" fill="#c9ced6" {O}/><rect x="40" y="120" width="230" height="24" fill="#ffffff" {O}/>'
diver = f'<g transform="translate(380 300) rotate(150)">{person("kai", 0, 0, .45, "happy", wave="both", colors=SWIM)}</g>'
P["p7"] = svg("#cfeeff", f'<rect width="600" height="600" fill="#cfeeff"/><rect y="470" width="600" height="140" fill="#5ac8f5" {O}/>' + tower + diver
    + part("drift", f'<path d="M260 150 Q340 120 380 230" fill="none" stroke="#ffffff" stroke-width="6" stroke-dasharray="6 12" stroke-linecap="round"/>'))

# p8 Track and Field: running, throwing and jumping; races can be short or long
runner = lambda who, x, n, c: person(who, x, 590, .45, "excited", wave="both", over=bib(n), colors=dict(shirt=c, pants="#2b2b36"))
P["p8"] = svg("#cfeeff", stadium("#cfeeff", 430) + f'<path d="M520 430 V610" stroke="#ffffff" stroke-width="12"/><path d="M520 430 V610" stroke="#2b2b36" stroke-width="12" stroke-dasharray="12 12"/>'
    + runner("ben", 380, 1, "#ef4b3c") + runner("nina", 250, 2, "#2f9be1") + runner("leo", 120, 3, "#3fbf7f"))

# p9 in throwing games, people win by throwing objects the farthest (discus)
P["p9"] = svg("#cfeeff", stadium("#cfeeff", 440) + person("uncle", 140, 600, .55, "excited", wave="both", colors=RUN)
    + part("drift", f'<path d="M200 300 Q380 120 560 330" fill="none" stroke="#ffffff" stroke-width="6" stroke-dasharray="8 12" stroke-linecap="round"/>') + f'<ellipse cx="470" cy="210" rx="24" ry="12" fill="#3d4b5c" {O4}/>')

# p10 in the high jump, people leap over a bar; in the long jump, they leap as far as they can
bar = f'<path d="M60 600 V350 M260 600 V350" stroke="#9aa3ad" stroke-width="10"/><path d="M60 360 H260" stroke="#ffd23f" stroke-width="10"/><rect x="40" y="520" width="240" height="70" rx="10" fill="#2f9be1" {O}/>'
jumper = f'<g transform="translate(215 330) rotate(-80)">{person("zoe", 0, 0, .32, "excited", colors=RUN)}</g>'
sandpit = f'<rect x="320" y="520" width="280" height="80" fill="#f2d79a" {O}/>'
P["p10"] = svg("#cfeeff", f'<rect width="600" height="600" fill="#cfeeff"/>' + sun(520, 70, 30) + f'<rect y="460" width="600" height="150" fill="#8bd46a" {O}/>' + bar + jumper + sandpit
    + person("kai", 470, 540, .36, "excited", wave="both", colors=RUN) + part("drift", f'<path d="M330 420 Q400 360 450 380" fill="none" stroke="#ffffff" stroke-width="6" stroke-dasharray="6 12"/>'))

# p11 Gymnasts leap, flip and twirl; they need strength, skill and good timing
P["p11"] = svg("#f3ecff", f'<rect width="600" height="600" fill="#f3ecff"/><rect y="480" width="600" height="130" fill="#2f9be1" {O}/>'
    + f'<g transform="translate(320 420) rotate(-20)">{person("mia", 0, 0, .6, "excited", wave="both", colors=GYM)}</g>'
    + part("drift", "".join(f'<path d="M{150 - k * 30} {300 + k * 30} q40 -20 80 0" fill="none" stroke="#ff5fa2" stroke-width="7" stroke-linecap="round"/>' for k in range(3))))

# p12 only women compete on the balance beam; they balance while they turn and flip
beam = f'<rect x="60" y="420" width="480" height="30" rx="8" fill="#e8d4b0" {O}/><path d="M120 450 V600 M480 450 V600" stroke="#9aa3ad" stroke-width="14"/>'
P["p12"] = svg("#f3ecff", f'<rect width="600" height="600" fill="#f3ecff"/><rect y="560" width="600" height="50" fill="#2f9be1" {O}/>' + beam + person("nina", 300, 420, .5, "smile", wave="both", colors=GYM))

# p13 only men compete on the rings; they hold onto the rings and flip their bodies in circles
rings = (f'<path d="M236 0 V244 M364 0 V244" stroke="{K}" stroke-width="6"/><circle cx="236" cy="270" r="26" fill="none" stroke="#c9a24a" stroke-width="10"/><circle cx="364" cy="270" r="26" fill="none" stroke="#c9a24a" stroke-width="10"/>')
P["p13"] = svg("#e8eef8", f'<rect width="600" height="600" fill="#e8eef8"/><rect y="560" width="600" height="50" fill="#2f9be1" {O}/>' + rings
    + person("leo", 300, 520, .5, "happy", wave="both", colors=GYM))

# p14 the list of Summer Olympic sports in 2012 (a wall of little sport pictures)
kinds = ["ball", "bike", "racket", "boat", "bow", "horse", "glove", "net", "weights"]
P["p14"] = svg("#fff6d8", f'<rect width="600" height="600" fill="#fff6d8"/>' + "".join(icon_tile(120 + (k % 3) * 180, 120 + (k // 3) * 180, kd) for k, kd in enumerate(kinds)))

# p15 the Summer Olympics include many sports; which sports do you like?
P["p15"] = svg("#cfeeff", f'<rect width="600" height="600" fill="#cfeeff"/>' + sun(520, 70, 30) + f'<rect y="470" width="600" height="140" fill="#8bd46a" {O}/>'
    + medal(130, 220, "#ffd23f", 1) + medal(300, 190, "#c9ced6", 2) + medal(470, 220, "#d9a066", 3)
    + person("kai", 170, 600, .5, "excited", wave="both") + person("zoe", 430, 600, .48, "lookup", wave=True))

save("summer-olympics-events", P)
