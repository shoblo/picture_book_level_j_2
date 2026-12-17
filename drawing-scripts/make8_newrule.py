"""New Rule! — new pictures for Picture books 8th.
Three friends play hide-and-seek in a back yard: Ike (roster Jack, orange T-shirt), Abdul (roster Leo with his
cap, red T-shirt) and Eliza (roster Nina, light-blue T-shirt).  The seeker counts with his hands over his eyes
behind the garden hedge (a bust with arms, so the hidden legs need no drawing); each "New rule!" is a speech
burst; Eliza hides indoors and peeks out of the window; in the end everyone eats sandwiches at the picnic table
(borrowed from make8_carlos.py).  Moving parts: eyes blink, numbers drift, the hiders bob."""
from b8lib import *

picnic = borrow8("make8_carlos.py", ["picnic"])["picnic"]

IKE, ABDUL, ELIZA = "jack", "leo", "nina"
HR, HL, UP = (92, -226), (-92, -226), (128, -478)

def eyes_covered(who):
    """bust arms with both hands over the eyes (bust coordinates: head centre 0,0, radius 98)"""
    return arm(who, "M-150 250 Q-130 80 -46 -2", -40, -6) + arm(who, "M150 250 Q130 80 46 -2", 40, -6)

def finger_lips(who):
    return arm(who, "M150 250 Q120 120 20 60", 10, 52)

def hands_up(who):
    return arm(who, "M-150 250 Q-210 120 -200 -10", -200, -20) + arm(who, "M150 250 Q210 120 200 -10", 200, -20)

def yard(sky="#cfeeff"):
    house_ = (f'<rect x="360" y="190" width="260" height="290" fill="#f4d6a0" {O}/><path d="M340 192 L500 90 L640 192 Z" fill="#7a8fa6" {O}/>'
              f'<rect x="400" y="250" width="90" height="80" fill="#cfeaff" {O4}/><path d="M445 250 V330 M400 290 H490" stroke="{K}" stroke-width="4"/>'
              f'<rect x="520" y="330" width="70" height="150" fill="#2f9be1" {O4}/>')
    return (f'<rect width="600" height="600" fill="{sky}"/>' + sun(80, 80, 34) + cloud(240, 70, .7)
            + house_ + f'<path d="M-10 470 H610 V610 H-10 Z" fill="#8bd46a" {O}/>')

def burst(x, y, words, size=40):
    return soundword(x, y, words, size)

def hedge(x0, x1, y):
    return "".join(bush(x, y, 1.1, "#4fae3f") for x in range(x0, x1 + 1, 110))

def counting(x, y, s, nums, hx0, hx1, hy=480):
    """the seeker behind a hedge (from hx0 to hx1 at ground hy), hands over his eyes, numbers floating up;
    his bust is cut off at the hedge's foot so nothing shows below it"""
    numbers = part("drift", text(x, y - 110 * s - 20, nums, 40, "#7c4dff")) if nums else ""
    cid = f"ct{x}"
    return (f'<clipPath id="{cid}"><rect width="600" height="{hy}"/></clipPath><g clip-path="url(#{cid})">{bust(IKE, x, y, s, expr="happy", arms=eyes_covered(IKE))}</g>'
            + hedge(hx0, hx1, hy) + numbers)

def hider(who, x, y, s, cut, expr="happy"):
    """a bust that bobs, cut off at y=cut (put a bush or tree in front of the cut)"""
    cid = f"hd{x}"
    return f'<clipPath id="{cid}"><rect width="600" height="{cut}"/></clipPath><g clip-path="url(#{cid})">' + part("bob", bust(who, x, y, s, expr=expr)) + "</g>"

def peek_window(who="nina"):
    """Eliza's face at the house window (window x 400-490, y 250-330)"""
    return (f'<clipPath id="pw"><rect x="402" y="252" width="86" height="76"/></clipPath><g clip-path="url(#pw)">' + part("bob", bust(who, 445, 300, .3, expr="smile")) + "</g>"
            + f'<path d="M445 250 V330 M400 290 H490" stroke="{K}" stroke-width="4"/>')

def sandwich(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-40 0 L0 -50 L40 0 Z" fill="#f2c46a" {O4}/><path d="M-34 -6 L0 -46 L34 -6" fill="none" stroke="#5bbf4a" stroke-width="8"/>'
            f'<path d="M-30 -14 L0 -50 L30 -14" fill="none" stroke="#ef4b3c" stroke-width="5"/></g>')

P = {}
# cover: Ike counts at the hedge while Abdul hides behind the tree and Eliza behind a bush
P["cover"] = svg("#cfeeff", yard() + tree(150, 480, 1.0) + counting(310, 370, .42, None, 260, 370)
    + part("bob", person(ABDUL, 70, 590, .42, expr="smile")) + hider(ELIZA, 530, 500, .3, 590) + bush(530, 590, 1.3) + bush(560, 600, 1.0))

# p3 "Let's play hide-and-seek," said Ike. "I'll seek first, and you two can hide."
P["p3"] = svg("#cfeeff", yard() + tree(110, 480, .9) + person(IKE, 300, 590, .6, wave=True) + person(ABDUL, 140, 590, .5, expr="excited") + person(ELIZA, 470, 590, .52, expr="excited"))

# p4 "One, two, three," shouted Ike. "Ready or not, here I come!" (the others are still running!)
P["p4"] = svg("#cfeeff", yard() + counting(220, 360, .5, "1, 2, 3!", 100, 320) + runkid(ABDUL, 470, 600, .45) + runkid(ELIZA, 90, 600, .42))

# p5 "New rule!" said Abdul. "You have to count to thirty so we have time to hide. Okay?"
P["p5"] = svg("#cfeeff", yard() + burst(150, 120, "New rule!", 40) + person(ABDUL, 160, 590, .58, wave=True) + person(IKE, 330, 590, .52, expr="smile")
    + person(ELIZA, 470, 590, .5, expr="happy") + f'<rect x="250" y="160" width="90" height="70" rx="12" fill="#fff" {O4}/>' + text(295, 212, "30", 46, "#ef4b3c"))

# p6 "... twenty-eight, twenty-nine, thirty. Ready or not, here I come!" (Abdul hides behind the tree)
P["p6"] = svg("#cfeeff", yard() + counting(170, 360, .5, "28, 29, 30!", 60, 280) + part("bob", person(ABDUL, 470, 590, .4, expr="smile")) + tree(510, 600, 1.0))

# p7 "New rule!" said Eliza. "You can't tell where anyone else is hiding. Okay?"
P["p7"] = svg("#cfeeff", yard() + burst(440, 120, "New rule!", 40) + f'<clipPath id="el"><rect width="600" height="470"/></clipPath><g clip-path="url(#el)">{bust(ELIZA, 430, 300, .62, expr="smile", arms=finger_lips(ELIZA))}</g>'
    + f'<rect x="-10" y="470" width="620" height="140" fill="#8bd46a" {O}/>' + person(IKE, 130, 590, .52, expr="smile") + text(560, 250, "Shh!", 34, "#7c4dff"))

# p8 "Did you see where Eliza went?" "I did, but I can't tell you. You won't find her out here." (she peeks from the house)
P["p8"] = svg("#cfeeff", yard() + peek_window() + person(IKE, 150, 590, .55, expr="lookup") + person(ABDUL, 300, 590, .52, expr="smile"))

# p9 "New rule!" said Ike. "No one can hide in the house. Okay?" (Eliza comes out of the door)
P["p9"] = svg("#cfeeff", yard() + burst(160, 120, "New rule!", 40) + f'<clipPath id="ik"><rect width="600" height="470"/></clipPath><g clip-path="url(#ik)">{bust(IKE, 200, 300, .62, expr="smile", arms=hands_up(IKE))}</g>'
    + f'<rect x="-10" y="470" width="620" height="140" fill="#8bd46a" {O}/>' + person(ELIZA, 470, 590, .5, expr="sorry"))

# p10 "Now, this is fun!" said Abdul (everyone hides outside: Abdul in the bush, Eliza behind the tree, Ike looks)
P["p10"] = svg("#cfeeff", yard() + part("bob", person(ELIZA, 150, 590, .44, expr="happy")) + tree(110, 600, 1.0) + person(IKE, 300, 590, .5, expr="lookup")
    + hider(ABDUL, 500, 452, .32, 580, "excited") + bush(500, 600, 1.4))

# p11 "I'm starving," said Ike. "Me, too!" said Abdul. "Can we make a new rule?"
P["p11"] = svg("#ffe9c9", yard("#ffe9c9") + person(IKE, 150, 590, .55, expr="sad") + person(ABDUL, 300, 590, .52, expr="sorry") + person(ELIZA, 460, 590, .5, expr="happy", wave=True)
    + text(150, 220, "rumble!", 32, "#a0683a"))

# p12 "New rule!" said Eliza. "When starving, you have to stop and eat." "We like that rule!"
plates = "".join(sandwich(x, 482, .8) for x in (200, 300, 400))
P["p12"] = svg("#ffe9c9", yard("#ffe9c9") + burst(140, 110, "New rule!", 40)
    + f'<clipPath id="eat"><rect width="600" height="490"/></clipPath><g clip-path="url(#eat)">' + "".join(bust(w, x, 380, .42, expr=e) for w, x, e in ((IKE, 160, "happy"), (ELIZA, 300, "smile"), (ABDUL, 440, "excited"))) + "</g>"
    + picnic(300, 600, 440) + plates)

save("new-rule", P)
