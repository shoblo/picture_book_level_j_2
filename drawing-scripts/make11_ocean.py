"""Ocean Animals — new pictures for Picture books 11th part 2 (our own drawings; the book has photographs).
New: an undersea background with light rays, sand, seaweed and bubbles, an ice floe, a walrus with ivory tusks,
a hammerhead shark (eyes at the ends of its head), a leatherback turtle with ridges and white spots, an ink cloud,
krill, a dolphin pod, a beach clean-up with kids and a trash bag.
Gentle on purpose: the great white shark is shown with a school of fish, nothing is eaten.
Borrowed, unchanged: dolphin from make10_splash.py, sealion from make9_legs.py, ray and seahorse from
make10_fish.py, jelly from make_ocean.py (through borrow11file).
From the shared library: sharkk, octopus, whale, person, cloud, sun.
Moving parts: eyes blink, tails and fins wag, dolphins bob, seaweed and bubbles drift, ray wings flap.
The sun never moves."""
from b11lib import *

dolphin = borrow11file("make10_splash.py", ["dolphin"])["dolphin"]
sealion = borrow11file("make9_legs.py", ["sealion"])["sealion"]
_F = borrow11file("make10_fish.py", ["ray", "seahorse"])
ray, seahorse = _F["ray"], _F["seahorse"]
jelly = borrow11file("make_ocean.py", ["jelly"])["jelly"]


def sea(top="#5ac8f5", deep="#2f7de1", sand=True):
    rays = "".join(f'<path d="M{rx} 0 L{rx + 60} 0 L{rx + 160} 600 L{rx + 100} 600 Z" fill="#ffffff" opacity=".12"/>' for rx in (60, 260, 440))
    weed = part("drift", "".join(f'<path d="M{wx} 600 q-20 -50 0 -100 q20 -50 0 -100" fill="none" stroke="#3fae49" stroke-width="14" stroke-linecap="round"/>' for wx in (40, 560)))
    bubbles = part("drift", "".join(f'<circle cx="{bx}" cy="{by}" r="{r}" fill="none" stroke="#e6f7ff" stroke-width="4"/>' for bx, by, r in ((500, 120, 10), (520, 80, 7), (90, 200, 8), (110, 160, 5))))
    floor = f'<path d="M0 540 Q300 500 600 540 V600 H0 Z" fill="#f2d79a" {O}/>' if sand else ""
    return (f'<defs><linearGradient id="seag" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{deep}"/></linearGradient></defs>'
            f'<rect width="600" height="600" fill="url(#seag)"/>{rays}{floor}{weed}{bubbles}')


def fishy(x, y, s=1, c="#ffd23f", flip=False):
    f = -1 if flip else 1
    return (f'<g transform="translate({x} {y}) scale({s * f} {s})"><path d="M-30 0 L-52 -16 V16 Z" fill="{c}" {O4}/>'
            f'<ellipse cx="0" cy="0" rx="32" ry="18" fill="{c}" {O4}/><circle cx="16" cy="-4" r="4" fill="{K}"/></g>')


def school(x, y, n=6, c="#ffd23f", flip=False):
    return "".join(fishy(x + (k % 3) * 60 + (k // 3) * 30, y + (k // 3) * 40, .8, c, flip) for k in range(n))


def walrus(x, y, s=1, flip=False):
    """a walrus lying on its belly, facing right, belly line at y, with two long ivory tusks"""
    f = -1 if flip else 1
    return (f'<g transform="translate({x} {y}) scale({s * f} {s})"><path d="M-200 0 Q-220 -60 -150 -110 Q-40 -170 80 -150 Q160 -130 170 -60 L170 0 Z" fill="#b98a6a" {O}/>'
            f'<path d="M-200 0 L-250 -20 L-240 20 Z" fill="#9a6f50" {O4}/><path d="M20 -10 l30 30 h40 l-20 -30 Z" fill="#9a6f50" {O4}/>'
            f'<ellipse cx="160" cy="-110" rx="70" ry="60" fill="#c99a78" {O}/><ellipse cx="200" cy="-86" rx="44" ry="30" fill="#e8c4a4" {O4}/>'
            f'<path d="M184 -66 L178 10 L192 -60 Z M214 -66 L222 10 L228 -62 Z" fill="#fff8ea" stroke="{K}" stroke-width="4"/>'
            + "".join(f'<circle cx="{wx}" cy="{wy}" r="3" fill="{K}"/>' for wx, wy in ((188, -92), (200, -84), (212, -92), (222, -82)))
            + part("blink", f'<circle cx="160" cy="-130" r="8" fill="{K}"/><circle cx="196" cy="-136" r="8" fill="{K}"/>') + '</g>')


def hammerhead(x, y, s=1, flip=False):
    f = -1 if flip else 1
    return (f'<g transform="translate({x} {y}) scale({s * f} {s})">'
            + part("wag", f'<path d="M-170 0 L-240 -60 L-220 0 L-240 50 Z" fill="#8aa0b4" {O}/>', "100% 50%")
            + f'<path d="M-30 -40 L0 -110 L30 -40 Z" fill="#8aa0b4" {O}/>'
            f'<path d="M-180 0 Q-100 -50 120 -36 Q160 -30 160 0 Q160 30 120 36 Q-100 50 -180 0 Z" fill="#8aa0b4" {O}/>'
            f'<path d="M-150 10 Q0 40 140 20" fill="none" stroke="#eef2f6" stroke-width="16"/>'
            f'<path d="M150 -14 L190 -90 Q200 -104 214 -96 L222 -84 L180 -6 L222 70 L214 84 Q200 92 190 78 L150 14 Z" fill="#8aa0b4" {O}/>'
            + part("blink", f'<circle cx="208" cy="-86" r="8" fill="{K}"/><circle cx="208" cy="74" r="8" fill="{K}"/>') + '</g>')


def leatherback(x, y, s=1, flip=False):
    f = -1 if flip else 1
    spots = "".join(f'<circle cx="{sx}" cy="{sy}" r="5" fill="#fff"/>' for sx, sy in ((-60, -40), (-20, -60), (30, -50), (60, -30), (-80, -10), (0, -20)))
    return (f'<g transform="translate({x} {y}) scale({s * f} {s})">'
            + part("wag", f'<path d="M40 -20 Q120 -120 200 -110 Q150 -40 60 0 Z" fill="#3d4b5c" {O}/>', "0% 100%")
            + f'<path d="M-40 20 Q-90 80 -150 90 Q-110 40 -50 0 Z" fill="#3d4b5c" {O}/>'
            f'<path d="M-140 0 Q-120 -90 0 -90 Q120 -80 130 0 Q100 40 0 40 Q-110 40 -140 0 Z" fill="#3d4b5c" {O}/>'
            + "".join(f'<path d="M-120 {ry} Q0 {ry - 40} 120 {ry}" fill="none" stroke="#5a6b7c" stroke-width="6"/>' for ry in (-40, -10))
            + spots + f'<ellipse cx="160" cy="-10" rx="44" ry="34" fill="#3d4b5c" {O}/><circle cx="180" cy="-4" r="4" fill="#fff"/>'
            + part("blink", f'<circle cx="174" cy="-20" r="7" fill="{K}"/>') + '</g>')


def krill(pts):
    return "".join(f'<path d="M{kx} {ky} q8 -8 16 0" fill="none" stroke="#ff7a9a" stroke-width="5" stroke-linecap="round"/>' for kx, ky in pts)


def inkcloud(x, y, s=1):
    return part("drift", "".join(f'<circle cx="{x + cx * s}" cy="{y + cy * s}" r="{r * s}" fill="#2b2b3a" opacity=".8"/>' for cx, cy, r in ((0, 0, 50), (40, -30, 40), (60, 20, 36), (-30, 30, 34))))


def floe(x, y, w=380):
    return f'<path d="M{x} {y} L{x + 30} {y - 60} H{x + w - 30} L{x + w} {y} Z" fill="#f4fbff" {O}/><path d="M{x + 30} {y - 60} H{x + w - 30}" stroke="#bfe0f0" stroke-width="10"/>'


def beach():
    return (f'<rect width="600" height="600" fill="#bfe9ff"/>' + part("drift", cloud(130, 80, .5)) + sun(520, 80, 34)
            + f'<rect y="240" width="600" height="140" fill="#2f9be1"/><path d="M0 240 H600" stroke="{K}" stroke-width="5"/>'
            + part("drift", "".join(f'<path d="M{wx} {wy} q20 -10 40 0" fill="none" stroke="#fff" stroke-width="5"/>' for wx, wy in ((80, 290), (300, 270), (460, 320))))
            + f'<path d="M0 380 Q300 340 600 380 V600 H0 Z" fill="#f2d79a" {O}/>')


def trashbag(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-50 0 Q-70 -80 -20 -110 L20 -110 Q70 -80 50 0 Z" fill="#3d4b5c" {O}/><path d="M-20 -110 l-10 -24 M20 -110 l10 -24" stroke="{K}" stroke-width="8"/></g>'


def bottle(x, y, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot})"><rect x="-12" y="-40" width="24" height="40" rx="6" fill="#bfe9b6" {O4}/><rect x="-6" y="-52" width="12" height="14" fill="#2f9be1" {O4}/></g>'


P = {}
# cover: a dolphin, a sea horse and a turtle swim together
P["cover"] = svg("#5ac8f5", sea() + dolphin(300, 220, .9) + seahorse(120, 420, .8) + leatherback(420, 460, .55, True))

# p3 Many kinds of animals live in the ocean. They are part of the ocean community ... mammals, fish, or reptiles.
P["p3"] = svg("#5ac8f5", sea() + whale(420, 150, .45) + school(60, 260, 6, "#ffd23f") + octopus(130, 520, .4) + leatherback(420, 400, .45, True) + jelly(300, 330, .6))

# p4 I am a dolphin ... I live in a group called a pod, and I like to eat fish. I whistle to talk to other dolphins.
P["p4"] = svg("#5ac8f5", sea() + dolphin(200, 180, .8) + dolphin(400, 300, .9, True) + dolphin(220, 420, .7) + school(400, 470, 3, "#ffd23f"))

# p5 I am a walrus, and I have ivory tusks ... I live on ice and in cold water. My thick layer of fat keeps me warm.
P["p5"] = svg("#cfeeff", f'<rect width="600" height="600" fill="#cfeeff"/>' + part("drift", cloud(140, 90, .5))
              + f'<rect y="380" width="600" height="220" fill="#3f8fd8"/><path d="M0 380 H600" stroke="{K}" stroke-width="5"/>'
              + floe(60, 420, 480) + walrus(270, 360, .95))

# p6 I am a hammerhead shark, and my head has a very funny shape. My eyes and nostrils are at the ends of lobes.
P["p6"] = svg("#5ac8f5", sea() + hammerhead(270, 300, 1.05) + school(60, 120, 3, "#ff8a1f"))

# p7 I am a California sea lion. I am smart, noisy, and playful. I bark like a dog ... short fur ...
P["p7"] = svg("#bfe9ff", beach() + f'<path d="M180 420 Q300 360 440 420 Z" fill="#9aa3ad" {O}/>' + sealion(320, 420, .95))

# p8 I am an octopus. I have a soft body and no skeleton. I have eight arms with suckers. I shoot black ink ...
P["p8"] = svg("#5ac8f5", sea() + inkcloud(130, 200, 1.2) + octopus(360, 420, .8, "#ff7a5a"))

# p9 I am a great white shark. I am a large and fierce shark. I have very sharp teeth that are shaped like triangles ...
P["p9"] = svg("#5ac8f5", sea() + sharkk(290, 300, 1.15, "white") + school(380, 470, 6, "#7cc7ff"))

# p10 I am a manta ray. I have fins that look like wings. I am related to stingrays, but I do not sting.
P["p10"] = svg("#5ac8f5", sea() + ray(300, 290, 1.4, "#3d4b5c", 30))

# p11 I am a sea horse, but I am not a horse. I am a fish. I change color to hide ... Male sea horses ... carry eggs ...
P["p11"] = svg("#5ac8f5", sea() + seahorse(220, 300, 1.4) + seahorse(430, 340, 1.0, "#ffd23f", True))

# p12 I am a leatherback turtle, the biggest turtle in the world. I lay eggs on land. Jellyfish are my favorite food ...
P["p12"] = svg("#5ac8f5", sea() + leatherback(280, 320, 1.1) + jelly(500, 90, .6) + jelly(110, 110, .5, "#c9b0ff"))

# p13 I am a blue whale. I am the largest mammal ever to live. I make deep sounds ... I eat tiny animals called krill.
P["p13"] = svg("#5ac8f5", sea() + whale(310, 330, 1.15, False, "#2f6fd0") + krill([(80, 160), (120, 200), (60, 240), (500, 470), (540, 430), (100, 460)]))

# p14 The ocean is home to all these animals. Many of them are endangered ... Keeping our oceans clean will help ...
P["p14"] = svg("#bfe9ff", beach() + person("nina", 160, 590, .42, "happy", over=trashbag(-110, -226, .9)) + person("sam", 420, 590, .42, "excited", wave=True)
               + bottle(300, 560, 70) + bottle(520, 470, -30) + dolphin(460, 300, .4))

save("ocean-animals", P)
