"""Ships and Boats — new pictures for Picture books 9th part 2.
The book is photographs, so every page is a new cartoon of boats through time.  Drawn here: a log boat pushed
with a pole, a reed boat with paddlers, oars pushing water (arrows), a frame canoe being covered with bark, a long
rowing boat with many rowers, a little sailboat with the wind (a puffing cloud) behind it, a motor boat with its
propeller, a cruise ship, a fishing boat and a kayak, a coast guard ship near the shore.  The tall sailing ship
is make9_blackbeard.ship with a plain white flag; the people are roster kids and grown-ups.
Moving parts: eyes blink, waves and the wind drift, flags tilt, paddles, oars and the propeller tilt
(spin is kept for wheels), the lighthouse light twinkles.  The sun never moves."""
from b9blib import *

_B = borrow9("make9_blackbeard.py", ["ship", "flag"])
ship = _B["ship"]

def sea(top=330, c="#3f9ae0", sky="#bfe9ff", sun_at=(510, 80)):
    return (f'<rect width="600" height="600" fill="{sky}"/>' + (sun(*sun_at, 36) if sun_at else "") + part("drift", cloud(130, 90, .5))
            + f'<rect y="{top}" width="600" height="{610 - top}" fill="{c}"/>' + waves(top)
            + part("drift", "".join(f'<path d="M{x} {y} q20 -10 40 0 t40 0" fill="none" stroke="#ffffff" stroke-width="5" opacity=".8"/>' for x, y in ((60, top + 120), (380, top + 160), (230, top + 230)))))

def logboat(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-200 -40 H200 Q220 -20 200 10 H-200 Q-220 -20 -200 -40 Z" fill="#8a5a34" {O}/>'
            f'<path d="M-160 -30 Q0 -46 160 -30" fill="none" stroke="#5a3414" stroke-width="6"/><ellipse cx="200" cy="-15" rx="14" ry="24" fill="#c9935a" {O4}/></g>')

def paddler(who, x, y, s, rot=-20, cid=""):
    """a person sitting in a boat, clipped at the gunwale (y), holding a paddle"""
    pad = part("tilt", f'<g transform="rotate({rot} 92 -226)"><path d="M92 -330 V-60" stroke="{K}" stroke-width="14"/><path d="M92 -330 V-60" stroke="#c9935a" stroke-width="8"/><ellipse cx="92" cy="-30" rx="24" ry="50" fill="#c9935a" {O}/></g>', "50% 20%")
    return f'<clipPath id="pc{cid}"><rect x="0" y="0" width="600" height="{y}"/></clipPath><g clip-path="url(#pc{cid})">{person(who, x, y + 160 * s, s, "happy", over=pad)}</g>'

def reedboat(x, y, s=1):
    bundles = "".join(f'<path d="M-220 {-40 + k * 14} Q0 {-20 + k * 14} 220 {-40 + k * 14}" fill="none" stroke="#c9a24a" stroke-width="14"/>' for k in range(4))
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-240 -80 Q-220 -10 0 10 Q220 -10 240 -80 Q200 -40 0 -36 Q-200 -40 -240 -80 Z" fill="#e0c06a" {O}/>{bundles}'
            + "".join(f'<path d="M{bx} -60 v60" stroke="#8a6a2a" stroke-width="5"/>' for bx in (-150, -50, 50, 150)) + '</g>')

def canoeframe(x, y, s=1, covered=0.5):
    """a boat frame of bent wooden ribs, part covered with bark (covered = 0..1 from the left)"""
    ribs = "".join(f'<path d="M{rx} -10 Q{rx} -90 {rx + 10} -100" fill="none" stroke="#a0683a" stroke-width="10"/>' for rx in range(-200, 220, 40))
    cover_w = 440 * covered
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-230 -100 Q0 -70 230 -100" fill="none" stroke="#a0683a" stroke-width="12"/>{ribs}'
            f'<path d="M-230 -100 Q-200 0 0 10 Q200 0 230 -100" fill="none" stroke="#a0683a" stroke-width="12"/>'
            f'<clipPath id="cv"><rect x="-240" y="-120" width="{cover_w}" height="140"/></clipPath><g clip-path="url(#cv)"><path d="M-230 -100 Q0 -70 230 -100 Q200 0 0 10 Q-200 0 -230 -100 Z" fill="#c9a07a" {O}/>'
            + "".join(f'<path d="M{bx} -80 v70" stroke="#8a6a4a" stroke-width="4"/>' for bx in range(-210, 220, 30)) + '</g></g>')

def galley(x, y, s=1, n=6):
    oars = part("tilt", "".join(f'<path d="M{ox} -40 L{ox - 50} 60" stroke="{K}" stroke-width="10"/><path d="M{ox} -40 L{ox - 50} 60" stroke="#c9935a" stroke-width="5"/>' for ox in range(-200, 220, 400 // n)), "50% 0%")
    heads = "".join(f'<circle cx="{hx}" cy="-70" r="24" fill="{SKINS[("light", "tan", "brown")[k % 3]]}" {O4}/><path d="M{hx - 24} -80 Q{hx} -104 {hx + 24} -80" fill="#3d2a1a"/>' for k, hx in enumerate(range(-180, 200, 360 // (n - 1))))
    return (f'<g transform="translate({x} {y}) scale({s})">{heads}{oars}<path d="M-260 -60 H240 Q280 -60 300 -110 Q300 -20 240 20 H-220 Q-260 0 -260 -60 Z" fill="#8a5a34" {O}/>'
            f'<path d="M-250 -30 H260" stroke="#ffd23f" stroke-width="8"/></g>')

def littlesail(x, y, s=1, sail="#ffffff", hull="#ef4b3c"):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 -40 V-300" stroke="{K}" stroke-width="10"/>'
            + part("tilt", f'<path d="M6 -290 Q130 -180 160 -60 H6 Z" fill="{sail}" {O}/><path d="M-6 -250 Q-90 -160 -110 -60 H-6 Z" fill="{sail}" {O}/>', "50% 100%")
            + f'<path d="M-170 -50 H180 L140 10 H-140 Z" fill="{hull}" {O}/></g>')

def motorboat(x, y, s=1, c="#ffffff"):
    prop = part("tilt", f'<g><ellipse cx="0" cy="-18" rx="8" ry="18" fill="#9aa3ad" {O4}/><ellipse cx="0" cy="18" rx="8" ry="18" fill="#9aa3ad" {O4}/></g>', "50% 50%")
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-200 -60 H200 L160 20 H-180 Z" fill="{c}" {O}/><path d="M-200 -30 H190" stroke="#2f9be1" stroke-width="12"/>'
            f'<path d="M-60 -60 L-30 -120 H80 L100 -60 Z" fill="#cfeaff" {O}/><rect x="-190" y="-110" width="40" height="60" rx="8" fill="#3d4b5c" {O4}/>'
            f'<path d="M-170 -50 V60" stroke="{K}" stroke-width="8"/><g transform="translate(-170 70)">{prop}</g></g>')

def cruiseship(x, y, s=1):
    decks = "".join(f'<rect x="{-200 + d * 30}" y="{-80 - d * 50}" width="{400 - d * 60}" height="50" fill="#ffffff" {O}/>' + "".join(f'<circle cx="{wx}" cy="{-55 - d * 50}" r="8" fill="#7cc7ff"/>' for wx in range(-180 + d * 30, 200 - d * 30, 34)) for d in range(3))
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-260 -80 H280 L230 20 H-230 Z" fill="#2f4f9a" {O}/>{decks}'
            f'<rect x="40" y="-280" width="60" height="70" fill="#ef3b2c" {O}/><path d="M-260 -50 H270" stroke="#ffffff" stroke-width="6"/></g>')

def fishingboat(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-180 -50 H170 L130 10 H-150 Z" fill="#3fbf7f" {O}/><rect x="-40" y="-130" width="100" height="80" fill="#ffffff" {O}/>'
            f'<rect x="-20" y="-110" width="40" height="30" fill="#cfeaff" {O4}/><path d="M100 -50 L160 -200" stroke="{K}" stroke-width="8"/><path d="M160 -200 Q190 -100 180 0" fill="none" stroke="{K}" stroke-width="3"/></g>')

def kayak(x, y, s=1, who="nina"):
    """a kayaker clipped at the kayak's deck, with a double paddle that tilts"""
    paddle = part("tilt", f'<path d="M-150 -420 L150 -380" stroke="{K}" stroke-width="10"/><ellipse cx="-160" cy="-422" rx="30" ry="12" fill="#ffd23f" {O4}/><ellipse cx="160" cy="-378" rx="30" ry="12" fill="#ffd23f" {O4}/>', "50% 50%")
    rider = person(who, 0, 120, .5, "happy", over=paddle)
    return (f'<g transform="translate({x} {y}) scale({s})"><clipPath id="ky"><rect x="-300" y="-400" width="600" height="380"/></clipPath>'
            f'<g clip-path="url(#ky)">{rider}</g><path d="M-190 -20 Q0 -50 190 -20 Q0 20 -190 -20 Z" fill="#ff8a1f" {O}/></g>')

def guardship(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-250 -70 H260 L220 20 H-220 Z" fill="#ffffff" {O}/><path d="M120 -70 L80 10" stroke="#ef3b2c" stroke-width="22"/><path d="M90 -70 L50 10" stroke="#2f4f9a" stroke-width="10"/>'
            f'<rect x="-120" y="-170" width="180" height="100" fill="#ffffff" {O}/><rect x="-100" y="-150" width="140" height="30" fill="#cfeaff" {O4}/><path d="M-30 -170 V-260" stroke="{K}" stroke-width="8"/>'
            + part("twinkle", f'<circle cx="-30" cy="-266" r="10" fill="#ffd23f" {O4}/>') + '</g>')

def lighthouse(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-40 0 L-26 -240 H26 L40 0 Z" fill="#ffffff" {O}/><path d="M-36 -60 H36 M-32 -130 H32" stroke="#ef3b2c" stroke-width="22"/>'
            f'<rect x="-34" y="-290" width="68" height="50" fill="#3d4b5c" {O}/>' + part("twinkle", f'<rect x="-22" y="-282" width="44" height="34" fill="#ffd23f"/>') + f'<path d="M-40 -290 L0 -326 L40 -290 Z" fill="#ef3b2c" {O4}/></g>')

def crate(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-40" y="-60" width="80" height="60" fill="#c9935a" {O4}/><path d="M-40 -60 L40 0 M40 -60 L-40 0" stroke="#8a5a34" stroke-width="5"/></g>'

P = {}
# cover: a sailboat, a ship and a motor boat on a bright sea
P["cover"] = svg("#bfe9ff", sea(330) + ship(170, 380, .45, flag_kind="white") + littlesail(470, 430, .55, "#ffd23f", "#2f9be1") + motorboat(330, 540, .55))

# p3 Introduction: ships and boats carry people and goods over water; they were once the fastest way to move things
dock = f'<rect x="-10" y="470" width="250" height="30" fill="#a0683a" {O}/>' + "".join(f'<rect x="{px}" y="500" width="18" height="110" fill="#7a4a24" {O4}/>' for px in (30, 120, 210))
P["p3"] = svg("#bfe9ff", sea(360) + ship(380, 420, .5, flag_kind="white", sails=True) + dock + crate(70, 470, .9) + crate(150, 470, .9) + crate(110, 410, .9))

# p4 Early Ships and Boats: the first boats were made out of logs; people used poles to push the boats
P["p4"] = svg("#dff3e8", sea(360, "#5ab8e6", "#dff3e8") + tree(80, 380, .6) + paddler("kai", 300, 450, .5, -5, "a") + logboat(300, 470, .9)
    + f'<path d="M330 250 L370 600" stroke="{K}" stroke-width="12"/><path d="M330 250 L370 600" stroke="#a0683a" stroke-width="6"/>')

# p5 other boats used paddles or oars; the oars pushed against the water to move the boats
arrows = part("drift", f'<path d="M150 560 h-80 l20 -14 M70 560 l20 14" fill="none" stroke="#ffffff" stroke-width="7" stroke-linecap="round"/>')
P["p5"] = svg("#bfe9ff", sea(380) + paddler("nina", 220, 450, .42, -25, "b") + paddler("leo", 380, 450, .42, -25, "c") + reedboat(300, 480, .9) + arrows)

# p6 later, people made boats with wooden frames, covered with bark or animal skins
P["p6"] = svg("#e9f7e0", f'<rect width="600" height="600" fill="#e9f7e0"/>' + sun(510, 80, 34) + f'<path d="M-10 420 Q300 400 610 420 V610 H-10 Z" fill="#c9e8a0" {O}/>'
    + canoeframe(300, 470, .9, .55) + person("dad", 520, 600, .5, "happy") + person("ben", 90, 600, .4, "excited"))

# p7 frame boats were larger than log boats; many people could row at the same time
P["p7"] = svg("#bfe9ff", sea(370) + galley(300, 450, .85, 6))

# p8 sails were used to move boats, too; the sails caught the wind to push the boat
wind = part("drift", "".join(f'<path d="M{wx} {wy} q30 -14 60 0 t60 0" fill="none" stroke="#ffffff" stroke-width="7" stroke-linecap="round"/>' for wx, wy in ((40, 220), (60, 290), (40, 360))))
P["p8"] = svg("#bfe9ff", sea(420, sun_at=None) + f'<g transform="translate(90 140)">{cloud(0, 0, .7)}</g>' + wind + littlesail(380, 480, .9, "#ff8a1f", "#8a5a34"))

# p9 larger ships needed more sails; sailing ships carried people around the world
P["p9"] = svg("#bfe9ff", sea(400) + ship(300, 450, .7, flag_kind="white", masts=3))

# p10 Ships and Boats Today: made of metal or plastic, often with motors to move through the water
P["p10"] = svg("#bfe9ff", sea(330) + cruiseship(330, 420, .7) + motorboat(220, 540, .6))

# p11 people still use smaller boats for fishing and fun; many still use paddles or oars
P["p11"] = svg("#bfe9ff", sea(330) + fishingboat(170, 430, .7) + kayak(420, 540, .8, "zoe"))

# p12 many countries use ships and boats to defend their coasts; ships and boats are still important
P["p12"] = svg("#bfe9ff", sea(360) + f'<path d="M-10 360 L-10 600 H150 Q120 450 200 360 Z" fill="#c9a24a" {O}/>' + lighthouse(70, 380, .8) + guardship(380, 470, .7))

save("ships-and-boats", P)
