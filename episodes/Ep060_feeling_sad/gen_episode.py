"""Golu & Dost Ep 60 — गोलू की कहानियाँ #16: उदास होना ठीक है 🖍️ | It's Okay to Feel Sad.
Set: Golu's PLAYROOM (Ep27/36) on a winter EVENING (night window + moon, ceiling lamp on, bunting, teal cupboard, teal rug,
Bunny's pink pouf). NEW low drawing TABLE: Golu sits behind it colouring a SUN on a card with an orange crayon held in his
trunk tip → SNAP → one half flips onto Mithu (hat #53 "Crayon hat!") → "अरे! टूट गया!" → sad (worry brows, frown, ears
droop, a small tear, cool wash) → Bunny "गोलू, क्या हुआ?" → "मैं उदास हूँ।" → kids "उदास… Sad." → Mithu "Sad… sad…" →
Bunny taps, "मेरी बारी? मैं गले लगाऊँ?" → waits → two nods "हाँ, बनी! गले लगाओ!" → zip → HUG (warm light, hearts, tear
fades) → "साँस लो… साँस छोड़ो…" (2 slow breaths) → "थोड़ा अच्छा लगा!" → Mithu bows the crayon half down to Bunny →
"देखो! अब दो क्रेयॉन!" → "एक तुम्हारा, एक मेरा!" → they colour the sun together → "हमारा सूरज!" → lesson → viewer
question with helper pills → bye → loop.
usage: python3 gen_episode.py <project dir>"""
import json, math, sys, os
PROJ = sys.argv[1]; BEAT = 0.5
HERE = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(f"{HERE}/timing.json")); DUR = T["DUR"]; D = T["D"]
OCC = {}
for k, v in T["CUES"]: OCC.setdefault(k, []).append(v)
CUE = {k: v[0] for k, v in OCC.items()}
lips = json.load(open(f"{PROJ}/assets/lips.json"))
END = lambda lid, i=0: OCC[lid][i] + D[lid]
def f(v): return f"{v:.3f}"

exec(open(f"{HERE}/golu_rig_ep20.py").read())
k = 'id="g-sweat" opacity="0"'; assert k in GOLU; GOLU = GOLU.replace(k, 'id="g-sweat"')
GOLU = GOLU.replace('class="sleeve" opacity="0"', 'class="sleeve"')
F3D = tsrc[tsrc.index('<filter id="f3d"'):tsrc.index('</filter>') + len('</filter>')]
MITHU = open(f"{HERE}/mithu_src.txt").read()
BUNNY = open(f"{HERE}/bunny_v2.svg.txt").read()

# ---- NEW: crayon (plain orange, no wrapper text), drawn pointing DOWN along +y; origin = where the trunk holds it
def crayon_svg(part="whole"):
    body = ('<rect x="-12" y="-48" width="24" height="{h}" rx="6" fill="url(#gCray)"/>'
            '<rect x="-12" y="-30" width="24" height="9" fill="#d9560f" opacity=".75"/>'
            '<rect x="-8" y="-46" width="6" height="{hh}" rx="3" fill="#ffd2a8" opacity=".75"/>')
    if part == "whole":
        return (body.format(h=80, hh=70) + '<rect x="-12" y="18" width="24" height="9" fill="#d9560f" opacity=".75"/>'
                '<path d="M-12,30 L0,56 L12,30Z" fill="url(#gCray)"/><path d="M-4,46 L0,56 L4,46Z" fill="#c2470a"/>')
    if part == "stub":    # the upper half left in the trunk (jagged broken end)
        return body.format(h=64, hh=56) + '<path d="M-12,14 L-6,20 L0,13 L6,21 L12,15 L12,16 L-12,16Z" fill="#ffa25c"/>'
    # "half": the lower half with the tip, local origin = its middle
    return ('<rect x="-12" y="-22" width="24" height="38" rx="5" fill="url(#gCray)"/><path d="M-12,-22 L-6,-28 L0,-21 L6,-29 L12,-23 L12,-20 L-12,-20Z" fill="#ffa25c"/>'
            '<rect x="-12" y="-4" width="24" height="9" fill="#d9560f" opacity=".75"/><rect x="-8" y="-20" width="6" height="32" rx="3" fill="#ffd2a8" opacity=".75"/>'
            '<path d="M-12,16 L0,42 L12,16Z" fill="url(#gCray)"/><path d="M-4,32 L0,42 L4,32Z" fill="#c2470a"/>')
TIPL = (70, -262)
CRAY = (f'<g transform="translate({TIPL[0]},{TIPL[1]}) rotate(-28)"><g id="crW">{crayon_svg("whole")}</g>'
        f'<g id="crS" opacity="0">{crayon_svg("stub")}</g></g>')
TIP = '<ellipse cx="70" cy="-268" rx="9" ry="6" fill="#5470c4"/>'
assert TIP in GOLU
GOLU = GOLU.replace(TIP, TIP + CRAY, 1)
# small tear on the left cheek (fades in the warm light; never drips)
SM = '<g id="g-rest">'
assert SM in GOLU
GOLU = GOLU.replace(SM, '<g id="g-tear" opacity="0"><path d="M-112,-356 q13,17 0,27 q-13,-10 0,-27Z" fill="#cfeaff" stroke="#7fb0e8" stroke-width="3"/>'
                    '<circle cx="-115" cy="-340" r="3" fill="#fff"/></g>' + SM, 1)

def lg(id_, stops, x2=0, y2=1):
    return f'<linearGradient id="{id_}" x1="0" y1="0" x2="{x2}" y2="{y2}">' + "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops) + '</linearGradient>'
defs = ns["defs"] + F3D + "".join([
    rg("gMBody", [(0, "#b8ff8a"), (.5, "#4fd65a"), (1, "#1f9c3a")], "38%", "30%", "75%"),
    rg("gMHead", [(0, "#c9ff9c"), (.55, "#5ade62"), (1, "#25a540")], "38%", "30%", "75%"),
    rg("gMWing", [(0, "#5fe36a"), (1, "#178a33")], "40%", "30%", "80%"),
    rg("gBeak", [(0, "#ffb08a"), (.5, "#ff5a3c"), (1, "#d02a1a")], "35%", "30%", "75%"),
    rg("gBun", [(0, "#ffffff"), (.6, "#f1ecff"), (1, "#c7b8ef")], "38%", "30%", "75%"),
    rg("gBunIn", [(0, "#ffd3e2"), (1, "#f59ab9")], "45%", "40%", "70%"),
    rg("gCap", [(0, "#ffb3cc"), (.5, "#ff6f9f"), (1, "#d9406f")], "36%", "28%", "80%"),
    rg("gPom", [(0, "#ffffff"), (.6, "#ffe6ef"), (1, "#f4b6cb")], "38%", "30%", "75%"),
    rg("gSwt", [(0, "#9be8a8"), (.5, "#45b866"), (1, "#25864a")], "36%", "28%", "80%"),
    rg("gMitY", [(0, "#fff1a8"), (.5, "#ffc93c"), (1, "#e59a10")], "36%", "28%", "78%"),
    rg("gSock", [(0, "#bfe6ff"), (.5, "#5fb4ef"), (1, "#2a78c0")], "36%", "28%", "80%"),
    rg("gCuff", [(0, "#fffaf2"), (1, "#f3e2c8")], "40%", "30%", "80%"),
    rg("gScarfT", [(0, "#ffb055"), (.55, "#ff8a1a"), (1, "#e8590c")], "40%", "30%", "80%"),
    rg("gMoon", [(0, "#fffbe6"), (.6, "#ffe9a0"), (1, "#f5cf62")], "40%", "35%", "70%"),
    rg("gMoonH", [(0, "#ffe9a066"), (1, "#ffe9a000")], "50%", "50%", "50%"),
    rg("gLamp", [(0, "#ffe2a8cc"), (.45, "#ffc87a55"), (1, "#ffc87a00")], "50%", "50%", "50%"),
    rg("gPouf", [(0, "#ffb3cf"), (.6, "#f06a9a"), (1, "#c83f70")], "40%", "30%", "75%"),
    rg("gHeart", [(0, "#ffc2d6"), (.5, "#ff6f9f"), (1, "#d9406f")], "35%", "28%", "80%"),
    rg("gSunO", [(0, "#ffe9a0"), (.6, "#ffb347"), (1, "#ff8a1f")], "45%", "40%", "70%"),
    rg("gSunY", [(0, "#fff8c0"), (.6, "#ffe066"), (1, "#ffc93c")], "45%", "40%", "70%"),
    lg("gCray", [(0, "#ffb070"), (.5, "#ff7a1f"), (1, "#e05a0a")], 1, 0),
    lg("gWallE", [(0, "#f9e0bc"), (.7, "#f2cf9f"), (1, "#e8bb8a")]),
    lg("gNight", [(0, "#1f2f7a"), (.6, "#3f5bb8"), (1, "#7a8fd8")]),
    lg("gFloor", [(0, "#e6b07a"), (1, "#c98c58")]),
    lg("gWood", [(0, "#e2a868"), (1, "#a8693a")]),
    lg("gTop", [(0, "#f2c48a"), (1, "#d99a5b")]),
    lg("gCurt", [(0, "#ffffff"), (1, "#e3dcff")]),
    lg("gCup", [(0, "#7fd6c8"), (1, "#3fa79b")]),
])

# ---------------- layout (screen = world) ----------------
GX, GY, GS = 360, 1720, .8
RCOL, RREST = 4, 6            # trunk: colouring pose / rest
BUN = (830, 1652); BS = .52     # Bunny on her pouf
HUG = (592, 1590)               # Bunny's spot beside Golu (behind the table)
BDX, BDY = (HUG[0] - BUN[0]) / BS, (HUG[1] - BUN[1]) / BS
MI = (198, 1000); MS = .62
HATL = (8, -266, 24, 1.9)     # crayon hat in Mithu-local coords
HAT = (MI[0] + HATL[0] * MS, MI[1] + HATL[1] * MS)
SUN = (452, 1626); SR_ = 40     # sun on the card
TABLE_TOP = 1574
def gl(x, y, r=0):
    """Golu-local point (inside #g-trunk if r given) -> screen"""
    if r:
        a = math.radians(r); px, py = 0, -352; dx, dy = x - px, y - py
        x, y = px + dx * math.cos(a) - dy * math.sin(a), py + dx * math.sin(a) + dy * math.cos(a)
    return (GX + GS * x, GY + GS * y)
HALF0 = gl(TIPL[0] + 22, TIPL[1] + 44, RCOL)      # where the lower half sits when it breaks off
BPAW = (HUG[0] - 8, 1548)                         # Bunny's crayon, held at chest height (screen)
BCOL = (HUG[0] - 92, 1590)                         # Bunny colouring the right half of the sun

WORDS = [
    ("wTitle", ["उदास होना ठीक है"], ["It's Okay to Feel Sad"], "#3949ab"),
    ("wHat", ["क्रेयॉन टोपी!"], ["Crayon hat!"], "#e65100"),
    ("wBroke", ["अरे! टूट गया!"], ["Oh no! It broke!"], "#c62828"),
    ("wFav", ["मेरा प्यारा क्रेयॉन…"], ["My favourite crayon…"], "#3949ab"),
    ("wWhat", ["क्या हुआ?"], ["What happened?"], "#00838f"),
    ("wSad", ["मैं उदास हूँ"], ["I feel sad"], "#3949ab"),
    ("wSad2", ["उदास"], ["Sad"], "#3949ab"),
    ("wTurn", ["मेरी बारी? गले लगाऊँ?"], ["My turn? A hug?"], "#00838f"),
    ("wYes", ["हाँ! गले लगाओ!"], ["Yes! A hug!"], "#d81b60"),
    ("wBreath", ["साँस लो…", "साँस छोड़ो…"], ["Breathe in…", "breathe out…"], "#00796b"),
    ("wBetter", ["थोड़ा अच्छा लगा!"], ["A little better!"], "#2e7d32"),
    ("wTwo", ["अब दो क्रेयॉन!"], ["Now two crayons!"], "#e65100"),
    ("wShare", ["एक तुम्हारा, एक मेरा!"], ["One for you, one for me!"], "#6a1fc2"),
    ("wSun", ["हमारा सूरज!"], ["Our sun!"], "#e65100"),
    ("wLesson", ["उदास होना ठीक है —", "किसी को बताओ!"], ["It's okay to feel sad —", "tell someone!"], "#3949ab"),
    ("wQ", ["तुम किसे बताते हो?"], ["Who do you tell?"], "#6a1fc2"),
    ("wBye", ["कल फिर मिलेंगे!"], ["See you tomorrow!"], "#6a1fc2"),
]
PILLS = [("मम्मी", "Mummy", "#ff6f9f"), ("पापा", "Papa", "#2f8cff"), ("नानी", "Nani", "#ffb300"), ("दोस्त", "Friend", "#2fbf71")]
def overlays():
    w = '<div class="badge">गोलू की कहानियाँ #16 · Golu\'s Stories</div>'
    for i, his, ens, hc in WORDS:
        two = " two" if len(his) > 1 else ""
        w += (f'<div class="word{two}" id="{i}"><div class="card">' + "".join(f'<div class="hi" style="color:{hc}">{h}</div>' for h in his)
              + "".join(f'<div class="en" style="color:#1565c0">{e}</div>' for e in ens) + '</div></div>')
    w += '<div id="pills">' + "".join(f'<div class="pill" id="pl{j}"><span class="dot" style="background:{c}"></span><span><span class="phi" style="color:{c}">{h}</span><br><span class="pen">{e}</span></span></div>' for j, (h, e, c) in enumerate(PILLS)) + '</div>'
    w += '<div id="dots">• • •</div>'
    return w

# ---------------- set ----------------
def room():
    planks = "".join(f'<rect x="0" y="{y}" width="1080" height="4" fill="#b87a48" opacity=".4"/>' for y in range(1560, 1920, 70))
    seams = "".join(f'<rect x="{(i*263 + (y//70)*131) % 1080}" y="{y}" width="4" height="70" fill="#b87a48" opacity=".35"/>' for y in range(1500, 1920, 70) for i in range(4))
    stars = "".join(f'<path d="M0,-11 L3,-3 L11,0 L3,3 L0,11 L-3,3 L-11,0 L-3,-3Z" fill="#fff6c8" transform="translate({x},{y}) scale({s})"/>' for x, y, s in ((940, 800, 1), (1050, 900, .7), (960, 1010, .8)))
    moon = ('<g id="moon"><circle cx="1010" cy="860" r="70" fill="url(#gMoonH)"/><circle cx="1010" cy="860" r="38" fill="url(#gMoon)"/>'
            '<path d="M996,856 q6,5 12,0 M1014,856 q6,5 12,0" stroke="#c48a10" stroke-width="4" fill="none" stroke-linecap="round"/>'
            '<path d="M1000,872 q10,8 20,0" stroke="#c48a10" stroke-width="4" fill="none" stroke-linecap="round"/></g>')
    win = ('<g transform="translate(-50,0)"><rect x="896" y="748" width="184" height="330" rx="24" fill="url(#gWood)"/><rect x="912" y="764" width="168" height="298" rx="14" fill="url(#gNight)"/>'
           f'<g clip-path="url(#clipWin)"><g id="twk">{stars}</g>{moon}<path d="M912,1010 q60,-30 120,-6 q30,10 48,0 V1062 H912Z" fill="#2c4a86"/></g>'
           '<path d="M890,740 Q930,850 912,1080 L884,1080 Z" fill="url(#gCurt)"/><rect x="880" y="730" width="200" height="20" rx="10" fill="#7b5cd6"/></g>')
    flags = "".join(f'<path d="M{x},596 l30,0 l-15,40z" fill="{c}"/>' for x, c in zip(range(250, 860, 56), ["#ff5a4e", "#ffc51c", "#4a8fe0", "#47c46a", "#ff8fb3", "#ff8a3d"] * 2))
    bunting = f'<g id="flags"><path d="M232,590 Q550,620 868,590" stroke="#a8693a" stroke-width="4" fill="none"/>{flags}</g>'
    lamp = ('<g transform="translate(560,770)"><rect x="-7" y="-80" width="14" height="60" fill="#a8693a"/><path d="M-50,30 L50,30 L30,-26 L-30,-26Z" fill="#ffe7a8"/>'
            '<ellipse cx="0" cy="34" rx="30" ry="9" fill="#fff6d0"/><ellipse cx="0" cy="40" rx="14" ry="8" fill="#ffffff"/></g>')
    cupboard = ('<g><rect x="30" y="1010" width="236" height="500" rx="22" fill="url(#gCup)"/><rect x="30" y="1000" width="236" height="26" rx="12" fill="#2f8a80"/>'
                '<rect x="52" y="1050" width="90" height="190" rx="14" fill="#5fc4b8"/><rect x="154" y="1050" width="90" height="190" rx="14" fill="#5fc4b8"/>'
                '<circle cx="128" cy="1146" r="8" fill="#ffd23f"/><circle cx="168" cy="1146" r="8" fill="#ffd23f"/>'
                '<rect x="52" y="1262" width="192" height="200" rx="14" fill="#2a7a70"/><rect x="46" y="1452" width="204" height="18" rx="8" fill="#f3e2c0"/>'
                '<rect x="44" y="1030" width="20" height="440" rx="10" fill="#ffffff" opacity=".18"/></g>')
    rug = ('<g><ellipse cx="560" cy="1840" rx="520" ry="80" fill="#3fa79b"/><ellipse cx="560" cy="1836" rx="490" ry="68" fill="#5fc4b8"/>'
           '<ellipse cx="560" cy="1836" rx="400" ry="50" fill="none" stroke="#9fe3da" stroke-width="8" stroke-dasharray="20 14"/></g>')
    walls = (f'<rect width="1080" height="1500" fill="url(#gWallE)"/>'
             '<g opacity=".14">' + "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="#ff9f6b"/>' for x in range(40, 1080, 110) for y in range(120, 1480, 110)) + '</g>'
             f'{win}{bunting}{lamp}'
             '<rect x="0" y="1488" width="1080" height="22" fill="#e9b98c"/>'
             f'<rect x="0" y="1508" width="1080" height="412" fill="url(#gFloor)"/>{planks}{seams}{rug}')
    glow = '<ellipse id="lampglow" cx="560" cy="1150" rx="640" ry="720" fill="url(#gLamp)" style="mix-blend-mode:screen" opacity=".7"/>'
    return walls, cupboard, glow
def pouf():
    return (f'<g transform="translate({BUN[0]},{BUN[1]}) scale(.82)"><ellipse cx="0" cy="118" rx="120" ry="18" fill="#3a2e4a" opacity=".2"/>'
            '<rect x="-108" y="0" width="216" height="112" rx="44" fill="url(#gPouf)"/><ellipse cx="0" cy="6" rx="108" ry="30" fill="#ffc4dc"/>'
            '<ellipse cx="-40" cy="0" rx="40" ry="10" fill="#ffffff" opacity=".45"/><path d="M-80,60 Q0,80 80,60" stroke="#ffd6e6" stroke-width="8" fill="none" opacity=".6"/></g>')
def table():
    y0, y1 = TABLE_TOP, 1676
    top = f'M222,{y0} L742,{y0} L792,{y1} L172,{y1}Z'
    legs = ''.join(f'<rect x="{x}" y="{y1+30}" width="34" height="{1812-y1-30}" rx="10" fill="#a8693a"/>' for x in (206, 724))
    return (f'<g><ellipse cx="482" cy="1818" rx="360" ry="22" fill="#3a2e4a" opacity=".22"/>{legs}'
            f'<g filter="url(#f3d)"><path d="{top}" fill="url(#gTop)"/><rect x="168" y="{y1-4}" width="628" height="44" rx="12" fill="url(#gWood)"/>'
            f'<path d="M232,{y0+8} L732,{y0+8}" stroke="#fff1d0" stroke-width="5" opacity=".6" stroke-linecap="round"/></g></g>')
def card_svg():
    x0, x1, xa, xb, ya, yb = 318, 602, 300, 622, 1580, 1672
    rays = "".join(f'<path d="M{SUN[0]+ (SR_+8)*math.cos(a):.1f},{SUN[1]+(SR_+8)*math.sin(a)*.82:.1f} L{SUN[0]+(SR_+24)*math.cos(a):.1f},{SUN[1]+(SR_+24)*math.sin(a)*.82:.1f}" stroke="#9a8f86" stroke-width="5" stroke-linecap="round"/>' for a in [j * math.pi / 4 for j in range(8)])
    raysC = rays.replace("#9a8f86", "#ff9a1f").replace("stroke-width=\"5\"", "stroke-width=\"7\"")
    sunO = f'<ellipse cx="{SUN[0]}" cy="{SUN[1]}" rx="{SR_}" ry="{SR_*.82:.1f}" fill="none" stroke="#9a8f86" stroke-width="5" stroke-dasharray="7 5"/>'
    fillL = f'<g clip-path="url(#clipL)"><ellipse cx="{SUN[0]}" cy="{SUN[1]}" rx="{SR_}" ry="{SR_*.82:.1f}" fill="url(#gSunO)"/></g>'
    fillR = f'<g clip-path="url(#clipR)"><ellipse cx="{SUN[0]}" cy="{SUN[1]}" rx="{SR_}" ry="{SR_*.82:.1f}" fill="url(#gSunY)"/></g>'
    face = (f'<g id="sunface" opacity="0"><circle cx="{SUN[0]-13}" cy="{SUN[1]-5}" r="4" fill="#7a4a1a"/><circle cx="{SUN[0]+13}" cy="{SUN[1]-5}" r="4" fill="#7a4a1a"/>'
            f'<path d="M{SUN[0]-12},{SUN[1]+9} q12,10 24,0" stroke="#7a4a1a" stroke-width="4" fill="none" stroke-linecap="round"/></g>')
    heart = f'<path d="M570,1652 c-10,-8 -8,-18 0,-14 c8,-4 10,6 0,14z" fill="#ff6f9f"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="4" fill="{c}"/>' for x, y, c in ((340, 1662, "#4a8fe0"), (556, 1604, "#47c46a"), (580, 1614, "#ff8fb3")))
    return (f'<g><path d="M{x0},{ya} L{x1},{ya} L{xb},{yb} L{xa},{yb}Z" fill="#fffdf6"/><path d="M{x0},{ya} L{x1},{ya}" stroke="#e8dcc6" stroke-width="3"/>'
            f'{heart}{sunO}<g id="raysG">{rays}</g><g id="raysC" opacity="0">{raysC}</g>{fillL}{fillR}{face}</g>')
def heart_svg(s=1.0):
    return (f'<g transform="scale({s})"><path d="M0,22 C-46,-10 -40,-52 -12,-52 C0,-52 0,-40 0,-36 C0,-40 0,-52 12,-52 C40,-52 46,-10 0,22Z" fill="url(#gHeart)"/>'
            '<ellipse cx="-18" cy="-36" rx="9" ry="6" fill="#fff" opacity=".7" transform="rotate(-30 -18 -36)"/></g>')

HATG = f'<g id="m-hat"><g transform="translate({HATL[0]},{HATL[1]}) rotate({HATL[2]}) scale({HATL[3]})"><g id="m-hatz">{crayon_svg("half")}</g></g></g>'
MITHU = MITHU.replace('<g id="m-beak">', HATG + '<g id="m-beak">', 1)
assert MITHU.count('id="m-hat"') == 1
i0 = BUNNY.index('<path id="b-sad"'); i1 = BUNNY.index('/>', BUNNY.index('id="b-smile"')) + 2
BUNNY = BUNNY[:i0] + '<g id="b-rest">' + BUNNY[i0:i1] + '</g>' + BUNNY[i1:]
BUNNY = BUNNY.replace('<g id="b-stars">', '<g id="b-stars" opacity="0">')

exec(open(f"{HERE}/helpers_part.py").read())
def look(x, t, y=0):
    x = max(-13, min(13, x)); y = max(-16, min(11, y)); tl(f'tl.to("#gwrap .pup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def blook(x, t, y=0):
    x = max(-12, min(12, x)); y = max(-8, min(8, y)); tl(f'tl.to(".bpup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def mlook(x, t, y=0):
    x = max(-5, min(5, x)); y = max(-5, min(5, y)); tl(f'tl.to(".mpup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def mtalk(lid, i=0): mithu_talk(OCC[lid][i], D[lid])
def lean(t, a, d=.35, ease="power2.out"): tl(f'tl.to("#lean",{{attr:{{transform:"rotate({a})"}},duration:{d},ease:"{ease}"}},{f(t)});')
def blean(t, a, d=.3, ease="power2.out"): tl(f'tl.to("#bleani",{{attr:{{transform:"rotate({a})"}},duration:{d},ease:"{ease}"}},{f(t)});')
def bmove(t, x, y, d=.25, ease="power3.out"): tl(f'tl.to("#dbunny",{{attr:{{transform:"translate({x:.1f},{y:.1f})"}},duration:{d},ease:"{ease}"}},{f(t)});')
def sad(t0, t1):
    tl(f'tl.set("#g-worry",{{opacity:1}},{f(t0)}); tl.set("#g-brow",{{opacity:0}},{f(t0)}); tl.set("#g-frown",{{opacity:1}},{f(t0)}); tl.set("#g-smile",{{opacity:0}},{f(t0)});')
    tl(f'tl.set("#g-worry",{{opacity:0}},{f(t1)}); tl.set("#g-brow",{{opacity:1}},{f(t1)}); tl.set("#g-frown",{{opacity:0}},{f(t1)}); tl.set("#g-smile",{{opacity:1}},{f(t1)});')
    ears(t0, -14, .5); ears(t1, 0, .4)
    tl(f'tl.to("#gsq",{{scaleY:.96,svgOrigin:"0 0",duration:.5,ease:"power2.out"}},{f(t0)}); tl.to("#gsq",{{scaleY:1,svgOrigin:"0 0",duration:.35,ease:"back.out(2)"}},{f(t1)});')

def build():
    tl('gsap.set(".word",{opacity:0,scale:.3}); gsap.set(".spk",{opacity:0}); gsap.set(".pill",{opacity:0,scale:.4}); gsap.set("#dots",{opacity:0});')
    tl(f'gsap.set("#g-trunk",{{svgOrigin:"0 -352",rotation:{RCOL}}}); gsap.set("#g-ear",{{svgOrigin:"-90 -380"}}); gsap.set("#g-ear2",{{svgOrigin:"90 -380"}});')
    tl('gsap.set("#b-earL",{svgOrigin:"-40 -300"}); gsap.set("#b-earR",{svgOrigin:"44 -300"});')
    tl('gsap.set("#g-eyes",{opacity:0}); gsap.set("#g-happy",{opacity:1});');
    tl('gsap.set("#wTitle",{opacity:1,scale:1}); gsap.set("#m-hat",{opacity:0});')
    tl('gsap.set("#clipLr",{attr:{width:14}}); gsap.set("#clipRr",{attr:{width:0}});')
    nb = int(DUR / BEAT)
    tl(f'tl.to("#g-body",{{scaleY:.96,scaleX:1.02,svgOrigin:"0 0",duration:{BEAT/2},yoyo:true,repeat:{nb*2-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#g-head",{{y:6,rotation:1.5,svgOrigin:"0 -240",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.1);')
    tl(f'tl.to("#m-wing",{{rotation:-6,svgOrigin:"-24 -140",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#mbob",{{y:-7,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.2);')
    tl(f'tl.to("#b-head",{{rotation:3,svgOrigin:"0 -150",duration:{BEAT},yoyo:true,repeat:{nb-3},ease:"sine.inOut"}},0.15);')
    tl(f'tl.fromTo("#moon",{{y:0}},{{y:-5,duration:2,yoyo:true,repeat:{int(DUR/2)},ease:"sine.inOut"}},0);')
    tl(f'tl.fromTo("#twk",{{opacity:1}},{{opacity:.5,duration:.9,yoyo:true,repeat:{int(DUR/.9)},ease:"sine.inOut"}},0);')
    for kk in range(int(DUR / 3)):
        t = 2.9 + kk * 3.1
        if t > DUR - 1.5 or T["sad"] - .5 < t < T["hug"] + .5: continue
        tl(f'tl.fromTo("#g-ear",{{rotation:0}},{{rotation:-8,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{t:.2f}); tl.fromTo("#g-ear2",{{rotation:0}},{{rotation:8,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{t+.12:.2f});')

    # ===== HOOK: colouring (trunk wiggles, left of the sun fills) -> SNAP -> half flips onto Mithu (hat #53)
    tl('tl.set("#gwrap .pup",{x:8,y:10},0); tl.set(".bpup",{x:-12,y:6},0); tl.set(".mpup",{x:4,y:5},0);')
    sn, ld = T["snap"], T["land"]
    tl(f'tl.fromTo("#g-trunk",{{rotation:{RCOL}}},{{rotation:{RCOL-7},svgOrigin:"0 -352",duration:.16,yoyo:true,repeat:9,ease:"sine.inOut",immediateRender:false}},0.05);')
    tl(f'tl.to("#clipLr",{{attr:{{width:30}},duration:1.6,ease:"none"}},0.1);')
    happy(0, sn - .05)
    tl(f'tl.set("#crW",{{opacity:0}},{f(sn)}); tl.set("#crS",{{opacity:1}},{f(sn)});')
    trunk(RCOL - 14, sn, .08, "power3.out"); trunk(RREST, sn + .35, .3, "power2.inOut")
    tl(f'tl.fromTo("#snapfx",{{opacity:0,scale:.3}},{{opacity:1,scale:1.1,transformOrigin:"50% 50%",duration:.1,immediateRender:false}},{f(sn)}); tl.to("#snapfx",{{opacity:0,duration:.25}},{f(sn+.25)});')
    fly("#half", sn, HALF0, HAT, -28, 24, 1.0, HATL[3] * MS, ld - sn, hide=True, mid=(560, 1000))
    tl(f'tl.to("#half .spin",{{rotation:360,svgOrigin:"0 0",duration:{ld-sn-.05:.2f},ease:"power1.out"}},{f(sn)});')
    ears(sn, 22, .1); ears(sn + .4, 0, .3); g_hop(sn + .02, 14)
    look(-12, sn + .1, -16); mlook(4, sn + .2, -5); blook(-12, sn + .2, -6)
    tl(f'tl.set("#m-hat",{{opacity:1}},{f(ld)}); tl.fromTo("#m-all",{{scaleY:1}},{{scaleY:.92,svgOrigin:"0 0",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(ld)});')
    sparkle_at(0, ld)
    word_out("wTitle", T["land"] - .35)
    mtalk("m1"); card("wHat", CUE["m1"], END("m1") + .1)
    tl(f'tl.to("#mbody",{{scale:1.06,svgOrigin:"0 -100",duration:.25,yoyo:true,repeat:1,ease:"sine.inOut"}},{f(CUE["m1"])});')
    # g1 oh no it broke (looks at the stub)
    card("wBroke", CUE["g1"], END("g1") + .1); look(6, CUE["g1"], 10)
    tl(f'tl.to("#g-eyes",{{scale:1.07,svgOrigin:"0 -400",duration:.12,yoyo:true,repeat:1}},{f(CUE["g1"])});')
    trunk(RREST - 4, CUE["g1"] + .1, .25, "back.out(2)")
    # ===== SAD beat (g2 … until the hug)
    sd = T["sad"]
    sad(sd, T["hug"] + .5)
    trunk(RREST + 12, sd, .6, "power2.inOut"); look(2, sd, 11); lean(sd, -3, .6)
    tl(f'tl.to("#sadtint",{{opacity:.16,duration:.6}},{f(sd)}); tl.to("#sadtint",{{opacity:0,duration:.6}},{f(T["hug"])});')
    tl(f'tl.fromTo("#g-tear",{{opacity:0,y:-6}},{{opacity:1,y:0,duration:.6,immediateRender:false}},{f(sd+.6)}); tl.to("#g-tear",{{opacity:0,duration:.4}},{f(T["hug"]-.1)});')
    card("wFav", CUE["g2"], END("g2") + .25)
    # Mithu notices: soft head tilt (no line)
    tl(f'tl.to("#m-all",{{rotation:-12,svgOrigin:"0 0",duration:.4,yoyo:true,repeat:1,ease:"sine.inOut"}},{f(T["tilt"])});'); mlook(5, T["tilt"], 4)
    # b0 Bunny notices
    card("wWhat", CUE["b0"], END("b0") + .2); blook(-12, CUE["b0"] - .2, 2)
    tl(f'tl.set("#b-smile",{{opacity:0}},{f(CUE["b0"])}); tl.set("#b-sad",{{opacity:1}},{f(CUE["b0"])}); tl.set("#b-smile",{{opacity:1}},{f(T["hug"])}); tl.set("#b-sad",{{opacity:0}},{f(T["hug"])});')
    blean(CUE["b0"] - .1, -9, .4); blean(END("b0") + .3, 0, .4, "power2.inOut")
    # g3 I feel sad (looks at Bunny)
    look(12, CUE["g3"] - .1, 4); card("wSad", CUE["g3"], END("g3") + .2)
    card("wSad2", CUE["k1"], END("m2") + .15); mtalk("m2"); look(2, CUE["k1"], 11)
    tl(f'tl.to("#m-all",{{rotation:-8,svgOrigin:"0 0",duration:.35,yoyo:true,repeat:1,ease:"sine.inOut"}},{f(CUE["m2"])});')
    # ===== Bunny asks, waits, two nods
    tt = T["tap"]
    for j in range(2):
        tl(f'tl.fromTo("#b-foot",{{rotation:0}},{{rotation:-14,svgOrigin:"10 -8",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(tt+j*.22)});')
    blook(-12, tt, -2)
    barm("R", -108, CUE["b1"] + .05, .25); tl(f'tl.to("#b-armR",{{rotation:-118,svgOrigin:"60 -148",duration:.14,yoyo:true,repeat:3,ease:"sine.inOut"}},{f(CUE["b1"]+.35)});')
    card("wTurn", CUE["b1"], END("b1") + .4); look(12, CUE["b1"], 2)
    nd = T["nod"]
    g_nod(nd); g_nod(nd + .4); barm("R", 0, nd + .3, .25, "power2.inOut")
    card("wYes", CUE["g4"], END("g4") + .1)
    tl(f'tl.set("#g-frown",{{opacity:0}},{f(CUE["g4"]+.3)}); tl.set("#g-smile",{{opacity:1}},{f(CUE["g4"]+.3)});')
    # ===== zip to Golu -> HUG
    zp, hg = T["zip"], T["hug"]
    tl(f'tl.fromTo("#zoomS",{{opacity:0}},{{opacity:.8,duration:.08,yoyo:true,repeat:1,immediateRender:false}},{f(zp-.02)});')
    bmove(zp, BDX, BDY, .26, "power3.in")
    mtalk("m5"); mlook(5, zp, 4)
    blean(hg, -18, .3); barm("L", 140, hg, .3, "power2.out"); barm("R", -70, hg + .08, .3, "power2.out")
    lean(hg + .05, 6, .4); look(12, hg, 4); blook(-12, hg, -4)
    tl(f'tl.to("#warm",{{opacity:.16,duration:.6}},{f(hg)}); tl.to("#lampglow",{{opacity:.95,duration:.6}},{f(hg)});')
    happy(hg + .2, CUE["b2"]); bhappy(hg + .2, CUE["b2"])
    for j, (x, y) in enumerate(((470, 1270), (560, 1200), (650, 1290))):
        tl(f'tl.fromTo("#ht{j}",{{opacity:0,y:20,scale:.4}},{{opacity:1,y:-60,scale:1,transformOrigin:"50% 50%",duration:.7,ease:"power2.out",immediateRender:false}},{f(hg+.2+j*.25)}); tl.to("#ht{j}",{{opacity:0,y:-110,duration:.5}},{f(hg+1.0+j*.25)});')
    # breathe: two slow rise/fall cycles (b2 + k2), card up until g5
    br = T["breath"]; cyc = (T["better"] - br - .2) / 2
    card("wBreath", CUE["b2"], CUE["g5"])
    for j in range(2):
        t0 = br + j * cyc
        tl(f'tl.to("#gsq",{{scaleY:1.04,scaleX:1.02,svgOrigin:"0 0",duration:{cyc*.5:.2f},ease:"sine.inOut"}},{f(t0)}); tl.to("#gsq",{{scaleY:.985,scaleX:1,svgOrigin:"0 0",duration:{cyc*.5:.2f},ease:"sine.inOut"}},{f(t0+cyc*.5)});')
        tl(f'tl.to("#bsq",{{attr:{{transform:"scale(1.03,1.05)"}},duration:{cyc*.5:.2f},ease:"sine.inOut"}},{f(t0+.05)}); tl.to("#bsq",{{attr:{{transform:"scale(1,1)"}},duration:{cyc*.5:.2f},ease:"sine.inOut"}},{f(t0+.05+cyc*.5)});')
        tl(f'tl.fromTo("#bring",{{opacity:0,scale:.6}},{{opacity:.75,scale:1.15,transformOrigin:"50% 50%",duration:{cyc*.5:.2f},ease:"sine.inOut",immediateRender:false}},{f(t0)}); tl.to("#bring",{{opacity:0,scale:.7,duration:{cyc*.5:.2f},ease:"sine.inOut"}},{f(t0+cyc*.5)});')
    tl(f'tl.set("#gwrap .pup",{{y:0}},{f(br)});')
    # g5 a little better: unhug
    bt = T["better"]
    tl(f'tl.to("#gsq",{{scaleY:1,scaleX:1,svgOrigin:"0 0",duration:.3}},{f(bt)});')
    card("wBetter", bt, END("g5") + .2); happy(bt + .1, END("g5") + .1); lean(bt, 0, .4, "power2.inOut")
    blean(bt, 0, .3, "power2.inOut"); barm("L", 0, bt, .3, "power2.inOut"); barm("R", 0, bt + .05, .3, "power2.inOut")
    tl(f'tl.to("#warm",{{opacity:.06,duration:.6}},{f(bt)});')
    trunk(RREST - 2, bt, .3, "back.out(2)"); ears(bt, 10, .2); ears(bt + .3, 0, .3)
    # ===== Mithu bows: the crayon half slides down into Bunny's paws -> "now two crayons!"
    bw, ct = T["bow"], T["catch"]
    tl(f'tl.to("#m-all",{{rotation:24,svgOrigin:"0 0",duration:.25,yoyo:true,repeat:1,ease:"power2.inOut"}},{f(bw)}); tl.set("#m-hat",{{opacity:0}},{f(bw+.12)});')
    fly("#half", bw + .12, HAT, BPAW, HATL[2], 0, HATL[3] * MS, .8, ct - bw - .12, hide=True, mid=(470, 1080))
    tl(f'tl.set("#bcr",{{opacity:1}},{f(ct)});'); barm("L", 70, ct - .1, .2); barm("R", -70, ct - .05, .2)
    blook(-6, bw, -8); look(-10, bw, -14); mlook(5, bw, 5)
    card("wTwo", CUE["b3"], END("b3") + .15); bhappy(CUE["b3"], END("b3")); b_hop(CUE["b3"] + .05, 26)
    barm("L", 120, CUE["b3"] + .05, .2); barm("L", 70, END("b3") - .1, .25, "power2.inOut")
    look(12, CUE["b3"] + .3, 0)
    # g6 one for you, one for me -> h2 colour together
    card("wShare", CUE["g6"], END("g6") + .1); happy(CUE["g6"] + .2, END("g6")); g_hop(CUE["g6"] + .1, 14)
    co = T["colour"]
    trunk(RCOL, co - .2, .3, "power2.inOut"); look(4, co, 11); blook(-10, co, 8)
    tl(f'tl.fromTo("#g-trunk",{{rotation:{RCOL}}},{{rotation:{RCOL-7},svgOrigin:"0 -352",duration:.15,yoyo:true,repeat:7,ease:"sine.inOut",immediateRender:false}},{f(co+.1)});')
    tl(f'tl.to("#bcr",{{attr:{{transform:"{tfr(*BCOL, -30, .8)}"}},duration:.3,ease:"power2.inOut"}},{f(co)}); tl.to("#bcr",{{attr:{{transform:"{tfr(BPAW[0], BPAW[1], 0, .8)}"}},duration:.3,ease:"power2.inOut"}},{f(co+1.45)});')
    tl(f'tl.fromTo("#bcri",{{x:0,y:0}},{{x:12,y:6,duration:.12,yoyo:true,repeat:7,ease:"sine.inOut",immediateRender:false}},{f(co+.3)});')
    blean(co, -6, .3); barm("L", 40, co, .25); barm("L", 70, co + 1.45, .25); blean(co + 1.45, 0, .3, "power2.inOut")
    tl(f'tl.to("#clipLr",{{attr:{{width:{SR_+6}}},duration:1.2,ease:"none"}},{f(co+.1)}); tl.to("#clipRr",{{attr:{{width:{SR_+2}}},duration:1.2,ease:"none"}},{f(co+.3)});')
    tl(f'tl.set("#raysG",{{opacity:0}},{f(co+1.5)}); tl.set("#raysC",{{opacity:1}},{f(co+1.5)}); tl.set("#sunface",{{opacity:1}},{f(co+1.5)});')
    sparkle_at(1, co + 1.5); trunk(RREST, co + 1.4, .3, "power2.inOut")
    card("wSun", CUE["h2"], END("m3") + .15); happy(CUE["h2"], END("h2") + .1); bhappy(CUE["h2"], END("h2") + .1)
    g_hop(CUE["h2"] + .1, 16); g_hop(CUE["h2"] + .5, 12); b_hop(CUE["h2"] + .2, 24)
    mtalk("m3"); mlook(5, CUE["m3"], 5)
    tl(f'tl.to("#m-wing",{{rotation:-40,svgOrigin:"-24 -140",duration:.12,yoyo:true,repeat:5}},{f(CUE["m3"])});')
    # ===== lesson
    card("wLesson", CUE["g7"], END("k3") + .2); look(2, CUE["g7"], 2); blook(0, CUE["g7"], 0); mlook(0, CUE["g7"], 0)
    ears(CUE["g7"], 16, .2); ears(CUE["g7"] + .3, 0, .3); g_nod(CUE["g7"] + .5); g_nod(END("g7") - .4)
    sparkle_at(3, END("g7") - .2); bhappy(CUE["k3"], END("k3"))
    barm("L", 150, CUE["k3"] + .05, .2); barm("R", -150, CUE["k3"] + .12, .2); barm("L", 0, END("k3") - .2, .3, "power2.inOut"); barm("R", 0, END("k3") - .15, .3, "power2.inOut")
    mtalk("m4"); tl(f'tl.to("#m-all",{{rotation:10,svgOrigin:"0 0",duration:.3,yoyo:true,repeat:1,ease:"sine.inOut"}},{f(CUE["m4"])});')
    # ===== Bunny hops back to her pouf (still holding her crayon), viewer question + helper pills + bye
    rb = END("m4") - .4
    tl(f'tl.to("#bcr",{{opacity:0,duration:.12}},{f(rb-.05)});'); barm("L", 0, rb, .25, "power2.inOut")
    bmove(rb, 0, 0, .3, "power2.inOut"); b_hop(rb, 30, .15)
    card("wQ", CUE["x1"], T["pause"] + 1.45); look(2, CUE["x1"], 4); blook(0, CUE["x1"], 0); mlook(0, CUE["x1"], 0)
    pa = T["pause"]
    for j in range(4):
        tl(f'tl.to("#pl{j}",{{opacity:1,scale:1,duration:.3,ease:"back.out(2)"}},{f(pa-.6+j*.22)});')
        tl(f'tl.to("#pl{j}",{{opacity:0,scale:.6,duration:.18}},{f(pa+1.45)});')
    tl(f'tl.fromTo("#dots",{{opacity:0}},{{opacity:1,duration:.2,immediateRender:false}},{f(pa)}); tl.to("#dots",{{opacity:0,duration:.15}},{f(pa+1.45)});')
    by = CUE["x2"]
    card("wBye", by, END("x3") + .1)
    happy(by + .05, END("x3")); g_hop(by + .1, 16); g_hop(by + .7, 12)
    lean(by + .1, -5, .25); lean(by + .5, 4, .25); lean(by + .9, 0, .25)
    barm("R", -140, by + .15, .2); b_hop(by + .2, 30); tl(f'tl.to("#b-armR",{{rotation:-95,svgOrigin:"60 -148",duration:.15,yoyo:true,repeat:3}},{f(by+.35)});'); barm("R", 0, by + 1.0, .3, "power2.inOut")
    # ===== LOOP: sparkle wipe -> whole crayon back in the trunk, sun outline, colouring pose, title
    lp = T["wipe"]
    tl(f'tl.fromTo("#wipe",{{opacity:0,scale:.4}},{{opacity:1,scale:1.15,transformOrigin:"50% 50%",duration:.3,ease:"power2.out",immediateRender:false}},{f(lp)}); tl.to("#wipe",{{opacity:0,scale:1.4,duration:.4}},{f(lp+.4)});')
    tl(f'tl.set("#crS",{{opacity:0}},{f(lp+.3)}); tl.set("#crW",{{opacity:1}},{f(lp+.3)});')
    tl(f'tl.set("#clipLr",{{attr:{{width:14}}}},{f(lp+.3)}); tl.set("#clipRr",{{attr:{{width:0}}}},{f(lp+.3)}); tl.set("#raysG",{{opacity:1}},{f(lp+.3)}); tl.set("#raysC",{{opacity:0}},{f(lp+.3)}); tl.set("#sunface",{{opacity:0}},{f(lp+.3)});')
    tl(f'tl.to("#warm",{{opacity:0,duration:.3}},{f(lp)}); tl.to("#lampglow",{{opacity:.7,duration:.3}},{f(lp)});')
    trunk(RCOL, lp + .2, .3, "power2.inOut"); look(8, DUR - .55, 10); blook(-12, DUR - .45, 6); mlook(4, DUR - .45, 5)
    tl(f'tl.fromTo("#wTitle",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.3,ease:"back.out(1.5)",immediateRender:false}},{f(DUR-.6)});'); happy(DUR - .45, DUR + 1)
    t = 3.3
    while t < DUR - 1:
        if not (T["sad"] < t < T["hug"]):
            tl(f'tl.to("#gwrap .pup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t)});')
        tl(f'tl.to(".mpup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t+1.9)});')
        tl(f'tl.to(".bpup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t+1.3)});')
        t += 3.2
    # slow sad blink
    tl(f'tl.to("#gwrap .pup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.15,yoyo:true,repeat:1}},{f(T["sad"]+2.2)});')
    def lipsync(levels, mouth, rest, origin, scales):
        Lv = list(levels)
        for i in range(1, len(Lv) - 1):
            if Lv[i] and not Lv[i-1] and not Lv[i+1]: Lv[i] = 0
        prev = 0
        for i, vv in enumerate(Lv):
            tt_ = round(i / lips["fps"] - .004, 3)
            if vv == prev: continue
            if vv == 0: tl(f'tl.set("{mouth}",{{opacity:0}},{max(0,tt_)});tl.set("{rest}",{{opacity:1}},{max(0,tt_)});')
            else: tl(f'tl.set("{mouth}",{{opacity:1,scaleY:{scales[vv]},svgOrigin:"{origin}"}},{max(0,tt_)});tl.set("{rest}",{{opacity:0}},{max(0,tt_)});')
            prev = vv
    lipsync(lips["golu"], "#g-mouth", "#g-rest", "-62 -314", [0, .5, .8, 1.1])
    lipsync(lips["bunny"], "#b-mouth", "#b-rest", "0 -204", [0, .55, .8, 1.05])

def html():
    build()
    walls, cupboard, glow = room()
    mithu = f'<g filter="url(#f3d)"><g transform="translate({MI[0]},{MI[1]}) scale({MS})"><g id="mbob"><g id="mbody">{MITHU}</g></g></g></g>'
    golu = (f'<g id="pgolu" transform="translate({GX},{GY}) scale({GS})"><g id="rgolu"><g id="lean" transform="rotate(0)"><g id="gsq"><g id="gwrap" filter="url(#f3d)">{GOLU}</g></g></g></g></g>')
    bunny = (f'<g id="pbunny" transform="translate({BUN[0]},{BUN[1]}) scale({BS})"><g id="dbunny" transform="translate(0,0)"><g id="rbunny"><g id="bleani" transform="rotate(0)">'
             f'<g id="bsq" transform="scale(1,1)"><g filter="url(#f3d)">{BUNNY}</g></g></g></g></g></g>')
    bshadow = f'<ellipse cx="{BUN[0]}" cy="{BUN[1]+6}" rx="60" ry="10" fill="#3a2e4a" opacity=".2"/>'
    zoomS = ('<g id="zoomS" opacity="0">' + "".join(f'<path d="M{BUN[0]+40},{BUN[1]-110+i*30} L{HUG[0]+60},{HUG[1]-120+i*26}" stroke="#ffffff" stroke-width="12" stroke-linecap="round" opacity="{.9-i*.2:.1f}"/>' for i in range(3)) + '</g>')
    half = (f'<g id="half" opacity="0" transform="{tfr(*HALF0, -28, 1.0)}"><g class="spin">{crayon_svg("half")}</g></g>')
    bcr = f'<g id="bcr" opacity="0" transform="{tfr(BPAW[0], BPAW[1], 0, .8)}"><g id="bcri">{crayon_svg("half")}</g></g>'
    snapfx = (f'<g transform="translate({HALF0[0]:.0f},{HALF0[1]-10:.0f})"><g id="snapfx" opacity="0">' + "".join(
        f'<path d="M{14*math.cos(a):.0f},{14*math.sin(a):.0f} L{40*math.cos(a):.0f},{40*math.sin(a):.0f}" stroke="#ffffff" stroke-width="8" stroke-linecap="round"/>' for a in [j * math.pi / 4 + .3 for j in range(8)]) +
        '<text x="40" y="-34" font-family="Baloo2" font-weight="800" font-size="46" fill="#e65100" stroke="#fff" stroke-width="10" paint-order="stroke">चट!</text></g></g>')
    hearts = "".join(f'<g transform="translate({x},{y})"><g id="ht{j}" opacity="0">{heart_svg(.8)}</g></g>' for j, (x, y) in enumerate(((470, 1270), (560, 1200), (650, 1290))))
    bring = f'<g transform="translate({(GX+HUG[0])/2:.0f},1400)"><g id="bring" opacity="0"><circle r="180" fill="none" stroke="#bff3ea" stroke-width="12" opacity=".8"/></g></g>'
    cring = f'<g transform="translate({gl(TIPL[0], TIPL[1], RREST)[0]+10:.0f},{gl(TIPL[0], TIPL[1], RREST)[1]+18:.0f})"><g id="cring" opacity="0"><circle r="44" fill="#fff6b0" opacity=".55"/><text x="0" y="-52" text-anchor="middle" font-family="Baloo2" font-weight="800" font-size="52" fill="#e65100" stroke="#fff" stroke-width="10" paint-order="stroke">1</text></g></g>'
    cring2 = f'<g transform="translate({BPAW[0]},{BPAW[1]})"><g id="cring2" opacity="0"><circle r="44" fill="#fff6b0" opacity=".55"/><text x="0" y="-56" text-anchor="middle" font-family="Baloo2" font-weight="800" font-size="52" fill="#e65100" stroke="#fff" stroke-width="10" paint-order="stroke">2</text></g></g>'
    wipe = ('<g transform="translate(560,1250)"><g id="wipe" opacity="0">' + "".join(
        f'<path d="M0,-34 L8,-8 L34,0 L8,8 L0,34 L-8,8 L-34,0 L-8,-8Z" fill="#fff6b0" transform="translate({dx},{dy}) scale({s})"/>' for dx, dy, s in
        [(0, 0, 2.2), (-260, 120, 1.2), (240, 160, 1.3), (-180, -260, 1.0), (200, -220, 1.1), (-320, -60, .8), (330, -40, .9), (40, 300, 1.0), (-60, -420, .9)]) + '</g></g>')
    cx0 = SUN[0] - SR_ - 2
    clips = (f'<clipPath id="clipL"><rect id="clipLr" x="{cx0}" y="{SUN[1]-SR_}" width="14" height="{2*SR_}"/></clipPath>'
             f'<clipPath id="clipR"><rect id="clipRr" x="{SUN[0]}" y="{SUN[1]-SR_}" width="0" height="{2*SR_}"/></clipPath>'
             '<clipPath id="clipWin"><rect x="912" y="764" width="168" height="298" rx="14"/></clipPath>')
    svg = f'''<svg id="world" viewBox="0 0 1080 1920" width="1080" height="1920" xmlns="http://www.w3.org/2000/svg">
<defs>{defs}{clips}</defs>
<g id="wz" transform="translate(-95,-254) scale(1.15)">
{walls}
<g transform="translate(50,0)">{cupboard}</g>
{mithu}
{pouf()}
{bshadow}
{golu}
{bunny}
{zoomS}
{table()}
{card_svg()}
{glow}
<rect id="sadtint" width="1080" height="1920" fill="#8fa8d8" opacity="0"/>
<rect id="warm" width="1080" height="1920" fill="#ffb86b" opacity="0" style="mix-blend-mode:screen"/>
{bring}
{hearts}
{cring}{cring2}
{bcr}
{snapfx}
{sparkle("sp0", *HAT, .7)}{sparkle("sp1", SUN[0], SUN[1], .9)}{sparkle("sp3", 540, 1150, .9)}
{half}
{wipe}
</g>
</svg>'''
    css = """
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-latin-800-normal.woff2) format("woff2");font-weight:800}
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-devanagari-800-normal.woff2) format("woff2");font-weight:800;unicode-range:U+0900-097F,U+1CD0-1CF9,U+200C-200D,U+20A8,U+20B9,U+25CC,U+A830-A839,U+A8E0-A8FF}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#f2cf9f}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Baloo2,sans-serif}
#cam{position:absolute;inset:0}
#world{position:absolute;inset:0}
#ovl{position:absolute;inset:0}
.word{position:absolute;left:120px;width:840px;top:420px;text-align:center;line-height:1.08;white-space:nowrap}
.word.two{top:404px}
.word .card{display:inline-block;background:rgba(255,246,232,.92);border-radius:48px;padding:8px 36px 14px}
.word .hi{font-size:96px;font-weight:800;-webkit-text-stroke:16px #fff;paint-order:stroke fill;text-shadow:0 10px 0 rgba(20,20,60,.22)}
.word.two .hi{font-size:62px}
.word .en{font-size:62px;font-weight:800;-webkit-text-stroke:14px #fff;paint-order:stroke fill;margin-top:4px;text-shadow:0 8px 0 rgba(20,20,60,.22)}
.word.two .en{font-size:42px}
.badge{position:absolute;top:296px;left:120px;padding:10px 24px;border-radius:40px;background:rgba(255,255,255,.94);color:#3949ab;font-size:34px;font-weight:800;box-shadow:0 6px 0 rgba(20,20,60,.2)}
#pills{position:absolute;top:660px;left:120px;width:840px;display:flex;flex-wrap:wrap;justify-content:center;gap:16px 18px}
.pill{display:flex;align-items:center;gap:12px;padding:10px 24px 12px 16px;border-radius:44px;background:rgba(255,255,255,.95);box-shadow:0 6px 0 rgba(20,20,60,.2);width:284px}
.pill .dot{width:30px;height:30px;border-radius:50%;flex:none}
.pill .phi{font-size:54px;font-weight:800;line-height:1.0}
.pill .pen{font-size:36px;font-weight:800;color:#1565c0;line-height:1.0}
#dots{position:absolute;top:960px;left:120px;width:840px;text-align:center;font-size:90px;font-weight:800;color:#6a1fc2;-webkit-text-stroke:12px #fff;paint-order:stroke fill;letter-spacing:12px}
"""
    fit = """
function fitWords(){ document.querySelectorAll('.word .card > div').forEach(function(el){
  if(!el.dataset.fs) el.dataset.fs = parseFloat(getComputedStyle(el).fontSize);
  var fs = +el.dataset.fs; el.style.fontSize = fs + 'px'; el.style.display='inline-block';
  while (el.offsetWidth > 700 && fs > 40) { fs -= 2; el.style.fontSize = fs + 'px'; }
  el.style.display='block'; }); }
fitWords(); if (document.fonts) document.fonts.ready.then(fitWords);"""
    js = "\n".join(J)
    return f'''<!doctype html><html lang="hi" data-resolution="portrait"><head><meta charset="UTF-8"/>
<script src="assets/gsap.min.js"></script><style>{css}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
  <audio id="song" class="clip" src="assets/song.mp3" data-start="0" data-duration="{DUR}" data-volume="1"></audio>
  <div id="stage" class="clip" data-start="0" data-duration="{DUR}" data-track-index="0"><div id="cam">{svg}</div><div id="ovl">{overlays()}</div></div>
</div>
<script>
{fit}
const tl = gsap.timeline({{paused:true}});
{js}
tl.set({{}},{{}},{DUR});
window.__timelines = window.__timelines || {{}}; window.__timelines["main"] = tl; tl.seek(0);
</script></body></html>'''

open(f"{PROJ}/index.html", "w").write(html())
print("ok", len(J), "DUR", DUR)
