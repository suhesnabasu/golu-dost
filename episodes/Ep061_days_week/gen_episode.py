"""Golu & Dost Ep 61 — गोलू सीखो #4: हफ़्ते के दिन 🚂 | Days of the Week.
SET: Golu's LIVING ROOM (Ep51/53/56) re-lit for a SUNNY WINTER MORNING: day window with smiling sun + clouds, marigold toran,
peach wall, red rug, tall wooden shelf (Mithu, left), small 2027 wall calendar right. NEW: high wall TRAIN SHELF with a toy track,
navy toy ENGINE at its left end (faces left); 7 coloured day CARRIAGES (सोम मंगल बुध गुरु शुक्र शनि रवि) roll in from the right and couple.
Hook/loop: engine toots, steam puff pops its gold paper New-Year CROWN onto Mithu (hat #54) and the crown hops back at the end.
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

def lg(id_, stops, x2=0, y2=1):
    return f'<linearGradient id="{id_}" x1="0" y1="0" x2="{x2}" y2="{y2}">' + "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops) + '</linearGradient>'
# day colours (visual refs 01b): Mon orange, Tue gold, Wed green, Thu blue, Fri purple, Sat pink, Sun red
DAYC = [("#ffb27a", "#f26b1d", "#b84a0a"), ("#ffe07a", "#e0a100", "#a87400"), ("#8be39a", "#2ea043", "#1b6e2c"),
        ("#8cc6ff", "#1e88e5", "#1158a8"), ("#c3a0ff", "#7e3fe0", "#5223a8"), ("#ff9cc8", "#e0357f", "#a81f5a"), ("#ff9a96", "#e53935", "#a81f1c")]
DTXT = ["#c2410c", "#a16207", "#15803d", "#1d4ed8", "#6d28d9", "#be185d", "#b91c1c"]
HI = ["सोमवार", "मंगलवार", "बुधवार", "गुरुवार", "शुक्रवार", "शनिवार", "रविवार"]
SH = ["सोम", "मंगल", "बुध", "गुरु", "शुक्र", "शनि", "रवि"]
EN = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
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
    rg("gSock", [(0, "#ff8a8a"), (.5, "#e94b4b"), (1, "#b82c2c")], "36%", "28%", "80%"),
    rg("gCuff", [(0, "#fffaf2"), (1, "#f3e2c8")], "40%", "30%", "80%"),
    rg("gScarfT", [(0, "#ffb055"), (.55, "#ff8a1a"), (1, "#e8590c")], "40%", "30%", "80%"),
    rg("gWallR", [(0, "#fff0cf"), (.6, "#ffdcaa"), (1, "#f3b97f")], "55%", "45%", "75%"),
    rg("gSunW", [(0, "#fffbe0"), (.6, "#ffd93a"), (1, "#ffb300")], "40%", "38%", "65%"),
    rg("gSunH", [(0, "#fff3a055"), (1, "#fff3a000")], "50%", "50%", "50%"),
    rg("gGold", [(0, "#fff7cc"), (.4, "#ffd23f"), (.8, "#f5a623"), (1, "#c77a12")], "35%", "28%", "80%"),
    rg("gEng", [(0, "#7f9ae8"), (.5, "#3553b0"), (1, "#1d2f78")], "35%", "25%", "85%"),
    rg("gCab", [(0, "#ff8a9a"), (.5, "#e8455a"), (1, "#a82a3e")], "35%", "25%", "85%"),
    rg("gWheel", [(0, "#6a6a80"), (.6, "#3a3a50"), (1, "#22222e")], "40%", "35%", "70%"),
    rg("gSteam", [(0, "#ffffff"), (.7, "#f4f8ff"), (1, "#d8e4f4")], "40%", "35%", "70%"),
    rg("gMari", [(0, "#ffd36b"), (.6, "#ff9f1c"), (1, "#e07a00")], "40%", "35%", "70%"),
    rg("gMari2", [(0, "#fff0a0"), (.6, "#ffc300"), (1, "#e09a00")], "40%", "35%", "70%"),
    rg("gLeafM", [(0, "#8fe07a"), (1, "#2f9a3a")], "40%", "30%", "80%"),
    rg("gCloudW", [(0, "#ffffff"), (.7, "#ffffff"), (1, "#dcefff")], "45%", "30%", "70%"),
] + [rg(f"gD{i}", [(0, a), (.55, b), (1, c)], "30%", "25%", "85%") for i, (a, b, c) in enumerate(DAYC)] + [
    lg("gDay", [(0, "#3aa8ff"), (.6, "#8fd6ff"), (1, "#dff5ff")]),
    lg("gFloor", [(0, "#d99060"), (1, "#b8743e")]),
    lg("gWood", [(0, "#e2a868"), (1, "#a8693a")]),
    lg("gWoodD", [(0, "#c98a4e"), (1, "#8a5a30")]),
    lg("gSkirt", [(0, "#e8a06a"), (1, "#d0844e")]),
])

# ---------------- layout (world = screen) ----------------
GX, GY, GS = 430, 1600, .82
BUN = (830, 1640); BS = .52
MI = (100, 1000); MS = .7
HAT = (MI[0] + 18 * MS, MI[1] - 246 * MS)
RAIL = 560                         # top of the rail (wheel bottoms)
SLOT = [222 + 102 * k for k in range(7)]
CHIM = (78, 438)                   # chimney top (crown sits here)
OFF = 1180                         # carriages wait off-screen right

def carriage(k):
    """day carriage, local origin = centre of the rail contact; body 92x70"""
    w, h = 92, 70
    star = ''
    if k == 4:   # Friday: gold star flag (hidden until "नया साल")
        pts = " ".join(f"{(42 if j % 2 == 0 else 18) * math.sin(math.pi * j / 5):.1f},{-(42 if j % 2 == 0 else 18) * math.cos(math.pi * j / 5):.1f}" for j in range(10))
        star = (f'<g id="fflag" opacity="0"><path d="M0,-{h+20} V-{h+70}" stroke="#8a5a30" stroke-width="5" stroke-linecap="round"/>'
                f'<g transform="translate(0,-{h+92})"><g id="fstar" transform="scale(.8)"><polygon points="{pts}" fill="url(#gGold)" stroke="#f5a623" stroke-width="4" stroke-linejoin="round"/>'
                '<ellipse cx="-11" cy="-14" rx="8" ry="5" fill="#fff" opacity=".8" transform="rotate(-30 -7 -9)"/></g></g></g>')
    return (f'<ellipse cx="0" cy="2" rx="50" ry="6" fill="#5a3a20" opacity=".25"/>'
            f'<rect x="{-w/2-6}" y="-26" width="10" height="8" rx="3" fill="#4a4a5a"/>'
            f'<rect x="{-w/2}" y="-{h+14}" width="{w}" height="{h}" rx="16" fill="url(#gD{k})"/>'
            f'<rect x="{-w/2-4}" y="-{h+22}" width="{w+8}" height="16" rx="8" fill="{DAYC[k][2]}"/>'
            f'<rect x="{-w/2+8}" y="-{h+2}" width="{w-16}" height="42" rx="10" fill="#fffaf0"/>'
            f'<text x="0" y="-{h-30}" text-anchor="middle" font-family="Baloo2" font-weight="800" font-size="{28 if len(SH[k]) > 3 else 32}" fill="{DTXT[k]}">{SH[k]}</text>'
            f'<ellipse cx="{-w/2+16}" cy="-{h+4}" rx="8" ry="16" fill="#fff" opacity=".35"/>'
            + "".join(f'<circle cx="{x}" cy="-12" r="13" fill="url(#gWheel)"/><circle cx="{x}" cy="-12" r="4" fill="#d8d8e8"/>' for x in (-26, 26))
            + star)

def engine():
    """toy engine facing LEFT; local origin = rail contact, x from -10 (front) to 130 (cab back)"""
    return ('<ellipse cx="62" cy="2" rx="74" ry="7" fill="#5a3a20" opacity=".25"/>'
            '<path d="M-14,-6 L4,-34 L14,-34 L14,-6Z" fill="#c62828"/>'                                   # cow-catcher
            '<rect x="6" y="-78" width="88" height="56" rx="26" fill="url(#gEng)"/>'                        # boiler
            '<rect x="10" y="-66" width="80" height="8" rx="4" fill="#ffd23f"/><rect x="10" y="-44" width="80" height="8" rx="4" fill="#ffd23f"/>'
            '<circle cx="8" cy="-50" r="12" fill="#fff3a0"/><circle cx="8" cy="-50" r="6" fill="#ffd23f"/>'  # lamp
            f'<rect x="{CHIM[0]-12-40}" y="-118" width="24" height="44" rx="6" fill="url(#gEng)" transform="translate(0,0)"/>'
            f'<rect x="{CHIM[0]-18-40}" y="-124" width="36" height="12" rx="5" fill="#1d2f78"/>'
            '<rect x="84" y="-112" width="50" height="90" rx="12" fill="url(#gCab)"/>'                      # cab
            '<rect x="80" y="-122" width="58" height="14" rx="7" fill="#7a1a2a"/>'
            '<rect x="94" y="-98" width="30" height="30" rx="7" fill="#dff5ff"/><path d="M98,-72 L118,-96" stroke="#fff" stroke-width="5" opacity=".7"/>'
            '<ellipse cx="22" cy="-66" rx="10" ry="6" fill="#fff" opacity=".4" transform="rotate(-20 22 -66)"/>'
            + "".join(f'<circle cx="{x}" cy="-14" r="{r}" fill="url(#gWheel)"/><circle cx="{x}" cy="-14" r="5" fill="#ffd23f"/>' for x, r in ((26, 15), (62, 15), (110, 17))))

def crown_svg():
    """gold paper New-Year crown, base centre (0,0), 92 wide x 54 tall"""
    pts = "-46,0 -46,-34 -30,-18 -15,-50 0,-22 15,-50 30,-18 46,-34 46,0"
    return (f'<polygon points="{pts}" fill="url(#gGold)" stroke="#e09400" stroke-width="4" stroke-linejoin="round"/>'
            '<rect x="-46" y="-14" width="92" height="14" fill="#ffb300" opacity=".55"/>'
            + "".join(f'<circle cx="{x}" cy="{y}" r="6" fill="{c}"/>' for x, y, c in ((-15, -50, "#e8455a"), (15, -50, "#2f8cff"), (-46, -34, "#2ea043"), (46, -34, "#e0357f")))
            + '<text x="0" y="-2" text-anchor="middle" font-family="Baloo2" font-weight="800" font-size="20" fill="#8a4a00">2027</text>'
            '<ellipse cx="-24" cy="-26" rx="5" ry="10" fill="#fff" opacity=".55"/>')

# ---------------- set ----------------
def room():
    clouds = "".join(f'<g transform="translate({x},{y}) scale({s})">' + "".join(f'<ellipse cx="{dx}" cy="{dy}" rx="{r*1.2}" ry="{r}" fill="url(#gCloudW)"/>' for dx, dy, r in [(-50, 8, 34), (0, -12, 46), (52, 8, 36), (0, 16, 38)]) + '</g>'
                     for x, y, s in ((400, 820, .9), (640, 1000, .7), (360, 1060, .55)))
    win = (f'<g id="win"><rect x="270" y="690" width="560" height="470" rx="26" fill="#9a6a3a"/><rect x="292" y="712" width="516" height="426" rx="16" fill="url(#gDay)"/>'
           f'<circle cx="720" cy="810" r="120" fill="url(#gSunH)"/><g id="sun"><circle cx="720" cy="810" r="56" fill="url(#gSunW)"/>'
           '<path d="M698,800 q8,-7 16,0 M726,800 q8,-7 16,0" stroke="#c47a10" stroke-width="5" fill="none" stroke-linecap="round"/>'
           '<path d="M704,822 q16,14 32,0" stroke="#c47a10" stroke-width="5" fill="none" stroke-linecap="round"/></g>'
           f'<g id="clouds">{clouds}</g>'
           '<path d="M292,1060 q90,-40 180,-10 q90,30 170,-20 q90,-40 166,0 V1138 H292Z" fill="#7fd36a" opacity=".85"/>'
           '<path d="M550,712 V1138 M292,925 H808" stroke="#9a6a3a" stroke-width="14"/>'
           '<path d="M312,730 L372,730 L312,800Z" fill="#fff" opacity=".25"/>'
           '<rect x="250" y="1150" width="600" height="26" rx="10" fill="#c98a4e"/></g>')
    tor = '<path d="M250,690 Q550,740 850,690" stroke="#8a5a30" stroke-width="4" fill="none"/>'
    for j in range(13):
        x = 262 + j * 48; y = 692 + 30 * math.sin(math.pi * j / 12) * .8
        g = "gMari" if j % 2 == 0 else "gMari2"
        tor += (f'<path d="M{x},{y+6} q-10,26 0,40 q10,-14 0,-40Z" fill="url(#gLeafM)"/>' if j % 3 == 1 else '') + f'<circle cx="{x}" cy="{y}" r="15" fill="url(#{g})"/>'
    cal = ('<g><rect x="880" y="830" width="150" height="190" rx="12" fill="#ffffff"/><rect x="880" y="830" width="150" height="48" rx="12" fill="#e8455a"/>'
           '<rect x="880" y="860" width="150" height="18" fill="#e8455a"/><circle cx="915" cy="830" r="7" fill="#7a1a2a"/><circle cx="995" cy="830" r="7" fill="#7a1a2a"/>'
           '<text x="955" y="866" text-anchor="middle" font-family="Baloo2" font-weight="800" font-size="30" fill="#fff">2027</text>'
           + "".join(f'<rect x="{892 + (j % 7) * 19}" y="{892 + (j // 7) * 22}" width="13" height="14" rx="3" fill="{DAYC[j % 7][1]}" opacity=".55"/>' for j in range(35)) + '</g>')
    wall = ('<rect width="1080" height="1440" fill="url(#gWallR)"/>'
            + "".join(f'<circle cx="{(i*157+60)%1080}" cy="{620 + (i*211)%740}" r="5" fill="#ffffff" opacity=".25"/>' for i in range(30))
            + '<rect y="1380" width="1080" height="60" fill="url(#gSkirt)"/><rect y="1436" width="1080" height="490" fill="url(#gFloor)"/>'
            + "".join(f'<path d="M0,{1500+j*90} H1080" stroke="#a8693a" stroke-width="3" opacity=".35"/>' for j in range(5))
            + '<path d="M300,1160 L170,1436 H690 L800,1160Z" fill="#fff6d0" opacity=".18"/>')     # sun patch from the window
    rug = ('<ellipse cx="620" cy="1660" rx="500" ry="150" fill="#b52a40" opacity=".35"/>'
           '<ellipse cx="620" cy="1650" rx="480" ry="140" fill="#ffc94a"/><ellipse cx="620" cy="1650" rx="450" ry="122" fill="#e8455a"/>'
           + "".join(f'<circle cx="{620+385*math.cos(a):.0f}" cy="{1650+100*math.sin(a):.0f}" r="6" fill="#fff1d6"/>' for a in [x * math.pi / 12 for x in range(24)]))
    return f'{wall}<g filter="url(#fblurB)">{win}{tor}{cal}</g>{rug}'

def shelf():
    x0, x1, top = 22, 178, 1006
    return (f'<g><ellipse cx="{(x0+x1)/2}" cy="1612" rx="100" ry="12" fill="#5a3a20" opacity=".25"/>'
            f'<rect x="{x0}" y="{top}" width="{x1-x0}" height="{1606-top}" rx="12" fill="url(#gWood)"/>'
            f'<rect x="{x0+12}" y="{top+30}" width="{x1-x0-24}" height="250" rx="8" fill="#a8693a" opacity=".55"/>'
            f'<rect x="{x0+12}" y="{top+300}" width="{x1-x0-24}" height="250" rx="8" fill="#a8693a" opacity=".55"/>'
            f'<rect x="{x0-8}" y="{top-8}" width="{x1-x0+16}" height="18" rx="7" fill="#e8b878"/>'
            f'<circle cx="70" cy="{top+230}" r="22" fill="#f5b83d"/><rect x="56" y="{top+180}" width="28" height="30" rx="8" fill="#f5b83d"/>'
            f'<rect x="104" y="{top+200}" width="42" height="52" rx="6" fill="#6fb8e8"/><rect x="104" y="{top+520}" width="52" height="30" rx="6" fill="#ff8fb0"/></g>')

def train_shelf():
    """wall plank + brackets + toy rails, the plank top = RAIL"""
    out = (f'<rect x="20" y="{RAIL+4}" width="900" height="26" rx="10" fill="url(#gWood)"/>'
           f'<rect x="20" y="{RAIL+26}" width="900" height="8" rx="4" fill="#8a5a30" opacity=".45"/>'
           + "".join(f'<path d="M{x},{RAIL+30} v40 h-40 Z" fill="url(#gWoodD)"/>' for x in (150, 520, 880))
           + f'<rect x="20" y="{RAIL-2}" width="900" height="7" rx="3" fill="#8a8aa0"/>'
           + "".join(f'<rect x="{x}" y="{RAIL+2}" width="14" height="6" rx="2" fill="#6a4a2a"/>' for x in range(30, 910, 34)))
    slots = "".join(f'<rect class="slotd" x="{x-46}" y="{RAIL-86}" width="92" height="74" rx="16" fill="#ffffff" fill-opacity=".3" stroke="#ffffff" stroke-width="5" stroke-dasharray="12 9"/>' for x in SLOT)
    return out, f'<g id="slots" opacity="0">{slots}</g>'

def burst(id_, x, y, hi, en, s=1.0, col="#c62828"):
    pts = " ".join(f"{(92 if j % 2 == 0 else 70) * math.cos(math.pi * j / 9):.0f},{(62 if j % 2 == 0 else 46) * math.sin(math.pi * j / 9):.0f}" for j in range(18))
    return (f'<g transform="translate({x},{y}) scale({s})"><g id="{id_}" class="bst"><polygon points="{pts}" fill="#ffffff" stroke="{col}" stroke-width="5" stroke-linejoin="round"/>'
            f'<text x="0" y="{-2 if en else 14}" text-anchor="middle" font-family="Baloo2" font-weight="800" font-size="40" fill="{col}">{hi}</text>'
            + (f'<text x="0" y="34" text-anchor="middle" font-family="Baloo2" font-weight="800" font-size="26" fill="#1565c0">{en}</text>' if en else '') + '</g></g>')

WORDS = [
    ("wHat", ["नया ताज!"], ["New crown!"], "#b8860b"),
    ("wWhen", ["नया साल कब?"], ["When is New Year?"], "#c62828"),
    ("w7", ["हफ़्ते के 7 दिन"], ["7 days of the week"], "#6a1fc2"),
    ("wTurn", ["मेरी बारी?"], ["My turn?"], "#00838f"),
    ("wNY", ["शुक्रवार को नया साल!"], ["New Year on Friday!"], "#6d28d9"),
    ("wHNY", ["नया साल मुबारक!"], ["Happy New Year!"], "#c62828"),
    ("wWait", ["मैं इंतज़ार करूँगी!"], ["I will wait!"], "#00838f"),
    ("wWell", ["शाबाश!"], ["Well done!"], "#2e7d32"),
    ("wAgain", ["चलो फिर से!"], ["Let's say them again!"], "#6a1fc2"),
    ("wBye", ["कल फिर मिलेंगे!"], ["See you tomorrow!"], "#6a1fc2"),
]
def overlays():
    w = '<div class="badge">गोलू सीखो #4 · Days of the Week</div>'
    for i, his, ens, hc in WORDS:
        w += (f'<div class="word" id="{i}"><div class="card">' + "".join(f'<div class="hi" style="color:{hc}">{h}</div>' for h in his)
              + "".join(f'<div class="en" style="color:#1565c0">{e}</div>' for e in ens) + '</div></div>')
    for n in range(7):
        w += (f'<div class="word num" id="n{n}"><div class="card" style="border:7px solid {DAYC[n][1]}"><div class="hi" style="color:{DTXT[n]}">{HI[n]}</div>'
              f'<div class="en" style="color:#1565c0">{EN[n]}</div></div></div>')
    return w

HATG = f'<g id="m-hat"><g transform="translate(18,-246) rotate(10)">{crown_svg()}</g></g>'
MITHU = MITHU.replace('<g id="m-beak">', HATG + '<g id="m-beak">', 1)
assert MITHU.count('id="m-hat"') == 1
i0 = BUNNY.index('<path id="b-sad"'); i1 = BUNNY.index('/>', BUNNY.index('id="b-smile"')) + 2
BUNNY = BUNNY[:i0] + '<g id="b-rest">' + BUNNY[i0:i1] + '</g>' + BUNNY[i1:]

def mtalk(lid, i=0): mithu_talk(OCC[lid][i], D[lid])
def car_in(k, t):          # carriage k rolls in from the right and couples at t
    tl(f'tl.set("#c{k}",{{opacity:1}},{f(t-.42)});')
    tl(f'tl.fromTo("#c{k}",{{x:{OFF-SLOT[k]}}},{{x:-8,duration:.4,ease:"power3.out",immediateRender:false}},{f(t-.4)});')
    tl(f'tl.to("#c{k}",{{x:0,duration:.18,ease:"back.out(3)"}},{f(t)});')
    tl(f'tl.fromTo("#ci{k}",{{scaleX:1,scaleY:1}},{{scaleX:1.1,scaleY:.9,transformOrigin:"50% 100%",duration:.08,yoyo:true,repeat:1,immediateRender:false}},{f(t)});')
def cbounce(k, t, h=16):
    tl(f'tl.fromTo("#ci{k}",{{y:0}},{{y:{-h},duration:.12,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def num_card(n, t0, t1):
    tl(f'tl.fromTo("#n{n}",{{opacity:0,scale:.4}},{{opacity:1,scale:1,duration:.22,ease:"back.out(2.2)",immediateRender:false}},{f(t0)});')
    tl(f'tl.to("#n{n}",{{opacity:0,scale:.7,duration:.12,ease:"power2.in"}},{f(t1-.12)}); tl.set("#n{n}",{{opacity:0}},{f(t1)});')
def bst(i, t0, t1):
    tl(f'tl.fromTo("#{i}",{{opacity:0,attr:{{transform:"scale(.3)"}}}},{{opacity:1,attr:{{transform:"scale(1)"}},duration:.2,ease:"back.out(2.5)",immediateRender:false}},{f(t0)});')
    tl(f'tl.to("#{i}",{{opacity:0,attr:{{transform:"scale(.6)"}},duration:.14}},{f(t1-.14)});')
def punch(t, s=1.025):
    tl(f'tl.fromTo("#punch",{{scale:1}},{{scale:{s},duration:.12,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def lookcar(k, t):
    look(max(-13, min(13, (SLOT[k] - GX) / 25)), t, -16)
def steam(t):
    tl(f'tl.fromTo("#steam",{{opacity:0,y:10}},{{opacity:1,y:-10,duration:.3,ease:"power2.out",immediateRender:false}},{f(t)});')
    tl(f'tl.to("#steam",{{opacity:0,y:-26,duration:.5,ease:"power1.in"}},{f(t+.3)});')
    tl(f'tl.fromTo("#eng",{{scaleY:1,scaleX:1}},{{scaleY:.9,scaleX:1.06,transformOrigin:"50% 100%",duration:.08,yoyo:true,repeat:1,immediateRender:false}},{f(t-.05)});')

def build():
    tl('gsap.set(".word",{opacity:0,scale:.3}); gsap.set(".spk",{opacity:0}); gsap.set(".bst",{opacity:0}); gsap.set(".car",{opacity:0}); gsap.set("#steam",{opacity:0}); gsap.set(".cf",{opacity:0});')
    tl('gsap.set("#g-trunk",{svgOrigin:"0 -352",rotation:-30}); gsap.set("#g-ear",{svgOrigin:"-90 -380"}); gsap.set("#g-ear2",{svgOrigin:"90 -380"});')
    tl('gsap.set("#b-earL",{svgOrigin:"-40 -300"}); gsap.set("#b-earR",{svgOrigin:"44 -300"}); gsap.set("#cam",{transformOrigin:"0px 0px"});')
    tl('gsap.set("#m-hat",{opacity:0}); gsap.set("#crownF",{opacity:0});')
    nb = int(DUR / BEAT)
    tl(f'tl.to("#g-body",{{scaleY:.955,scaleX:1.022,svgOrigin:"0 0",duration:{BEAT/2},yoyo:true,repeat:{nb*2-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#g-head",{{y:8,rotation:2,svgOrigin:"0 -240",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.1);')
    tl(f'tl.to("#m-wing",{{rotation:-6,svgOrigin:"-24 -140",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#mbob",{{y:-8,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.2);')
    tl(f'tl.to("#b-head",{{rotation:3,svgOrigin:"0 -150",duration:{BEAT},yoyo:true,repeat:{nb-3},ease:"sine.inOut"}},0.15);')
    tl(f'tl.fromTo("#clouds",{{x:0}},{{x:30,duration:{DUR/2:.2f},yoyo:true,repeat:1,ease:"sine.inOut"}},0);')
    tl(f'tl.fromTo("#sun",{{y:0}},{{y:-6,duration:2,yoyo:true,repeat:{int(DUR/2)},ease:"sine.inOut"}},0);')
    for kk in range(int(DUR / 3)):
        t = 2.6 + kk * 3.0
        if t > DUR - 1.5: break
        tl(f'tl.fromTo("#g-ear",{{rotation:0}},{{rotation:-8,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{t:.2f}); tl.fromTo("#g-ear2",{{rotation:0}},{{rotation:8,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{t+.12:.2f});')

    # ===== HOOK: frame 1 = Golu looking up at the engine with its crown; toot, steam, crown hops onto Mithu
    tl('tl.set("#gwrap .pup",{x:-13,y:-16},0); tl.set(".bpup",{x:-12,y:-8},0); tl.set(".mpup",{x:2,y:-5},0);')
    sp = T["spring"]
    steam(sp); bst("bToot", sp, sp + 1.3)
    fly("#crownF", sp + .1, (CHIM[0], CHIM[1]), HAT, 0, 10, 1.0, MS, .7, hide=True, mid=(250, 600))
    tl(f'tl.set("#crownE",{{opacity:0}},{f(sp+.1)});')
    tl(f'tl.fromTo("#rgolu",{{y:0}},{{y:-30,duration:.13,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(sp+.05)});')
    ears(sp + .05, 22, .12); ears(sp + .45, 0, .3)
    look(-13, sp + .3, -2); mlook(4, sp + .4, -5); blook(-12, sp + .4, -6)
    tl(f'tl.set("#m-hat",{{opacity:1}},{f(sp+.8)}); tl.fromTo("#m-all",{{scaleY:1}},{{scaleY:.9,svgOrigin:"0 0",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(sp+.8)});')
    sparkle_at(0, sp + .8)
    happy(CUE["g1"] + .3, END("g1") + .1)
    mtalk("m1"); card("wHat", CUE["m1"], END("m1") + .15)
    tl(f'tl.to("#mbody",{{scale:1.06,svgOrigin:"0 -100",duration:.25,yoyo:true,repeat:1,ease:"sine.inOut"}},{f(CUE["m1"])});')
    # b0: Bunny impatient
    b0 = CUE["b0"]; look(13, b0, 2); blook(-10, b0, -6)
    b_hop(b0 + .05, 34, .16); b_hop(b0 + .45, 24, .14)
    barm("L", 60, b0, .18); barm("R", -60, b0 + .05, .18); barm("L", 0, END("b0"), .3, "power2.inOut"); barm("R", 0, END("b0") + .05, .3, "power2.inOut")
    card("wWhen", b0, END("b0") + .2)
    # g2 / k1 — trunk up to the track, dashed slots
    g2 = CUE["g2"]; look(0, g2, 4); happy(g2 + .1, g2 + .7); trunk(-50, g2 + .1, .3)
    garm("L", 60, g2 + .1, .2); garm("R", -60, g2 + .15, .2); garm("L", 0, END("g2"), .3, "power2.inOut"); garm("R", 0, END("g2") + .05, .3, "power2.inOut")
    card("w7", g2 + .3, END("k1") + .15)
    tl(f'tl.fromTo("#slots",{{opacity:0}},{{opacity:1,duration:.3}},{f(T["slots"])});')
    look(5, T["slots"], -16); g_hop(CUE["k1"], 16)
    # ===== DAYS 1-4 (Golu)
    for n in range(4):
        t = CUE[f"h{n+1}"]; car_in(n, t); lookcar(n, t - .3); trunk(-46 if n % 2 == 0 else -38, t - .2, .2)
        num_card(n, t, END(f"e{n+1}") + .05); punch(t); bst(f"ck{n}", t + .02, t + .62)
        cbounce(n, CUE[f"e{n+1}"])
        tl(f'tl.to("#slot{n}",{{opacity:0,duration:.1}},{f(t)});')
    # ===== BUNNY asks, waits, two nods
    tt = T["taps"]
    for j in range(2):
        tl(f'tl.fromTo("#b-foot",{{rotation:0}},{{rotation:-14,svgOrigin:"10 -8",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(tt+j*.22)});')
    blook(-12, tt, -8); barm("L", 80, tt + .1, .18, "power2.out"); barm("L", 30, CUE["b1"] - .05, .15, "power2.out")
    barm("R", -108, CUE["b1"] + .05, .25); tl(f'tl.to("#b-armR",{{rotation:-118,svgOrigin:"60 -148",duration:.14,yoyo:true,repeat:3,ease:"sine.inOut"}},{f(CUE["b1"]+.35)});')
    barm("L", 0, CUE["b1"] + .2, .2, "power2.inOut")
    card("wTurn", CUE["b1"], END("g6") + .1); look(13, CUE["b1"], 0); trunk(-30, CUE["b1"], .3, "power2.inOut")
    g_nod(CUE["g6"] + .05); g_nod(CUE["g6"] + .45); barm("R", 0, CUE["g6"] + .3, .25, "power2.inOut"); bhappy(CUE["g6"] + .2, CUE["g6"] + .9)
    happy(CUE["g6"], END("g6"))
    # ===== DAYS 5-7 (Bunny hops and points up)
    for n in (4, 5, 6):
        t = CUE[f"bh{n+1}"]; car_in(n, t); b_hop(t - .15, 40, .16); barm("R", -140, t - .2, .16); barm("R", 0, t + .45, .25, "power2.inOut")
        blook(-6, t - .2, -8); lookcar(n, t - .25)
        num_card(n, t, END(f"e{n+1}") + (END("m2") - END("e5") if n == 4 else 0) + .05); punch(t); bst(f"ck{n}", t + .02, t + .62)
        cbounce(n, CUE[f"e{n+1}"]); sparkle_at(1 + n - 4, t + .05)
        tl(f'tl.to("#slot{n}",{{opacity:0,duration:.1}},{f(t)});')
    mtalk("m2"); cbounce(4, CUE["m2"] + .1, 12); cbounce(4, CUE["m2"] + .5, 12)
    # ===== PAYOFF: New Year on Friday
    g7 = CUE["g7"]; st = T["star"]
    lookcar(4, g7); trunk(-52, g7 + .05, .3, "back.out(1.6)"); blook(-4, g7, -8); mlook(5, g7, -5)
    card("wNY", g7 + .1, CUE["k6"] + .02)
    tl(f'tl.fromTo("#fflag",{{opacity:0,y:-40}},{{opacity:1,y:0,duration:.3,ease:"back.out(2.5)",immediateRender:false}},{f(st)});')
    pass
    sparkle_at(4, st); punch(st, 1.04)
    k6 = CUE["k6"]; card("wHNY", k6 + .04, END("k6") + .25)
    for j in range(24):
        x0 = 120 + (j * 37) % 840; dl = (j % 6) * .05
        tl(f'tl.fromTo("#cf{j}",{{opacity:1,y:0,rotation:0}},{{y:{620 + (j*53) % 360},rotation:{(j%2*2-1)*(200+j*13)},duration:1.5,ease:"power1.in",immediateRender:false}},{f(k6+dl)}); tl.set("#cf{j}",{{opacity:0}},{f(k6+dl+1.5)});')
    happy(k6, END("k6")); garm("L", 110, k6, .2); garm("R", -110, k6 + .06, .2); garm("L", 0, END("k6") + .1, .3, "power2.inOut"); garm("R", 0, END("k6") + .16, .3, "power2.inOut")
    bunny_cheer(k6 + .05, .7); trunk(-30, END("k6"), .3, "power2.inOut")
    # Bunny decides to wait (calm), Mithu repeats, Golu praises (card only)
    b2 = CUE["b2a"]; look(13, b2, 0); blook(-12, b2, 0)
    tl(f'tl.to("#rbunny",{{scaleY:.96,svgOrigin:"0 0",duration:.3,yoyo:true,repeat:1,ease:"sine.inOut"}},{f(b2)});')
    card("wWait", CUE["b2b"], END("m3") + .1); bhappy(CUE["b2b"] + .2, END("b2b") + .4)
    tl(f'tl.fromTo("#b-head",{{y:0}},{{y:10,duration:.14,yoyo:true,repeat:3,immediateRender:false}},{f(CUE["b2b"]+.3)});')
    mtalk("m3"); mlook(5, CUE["m3"], 0)
    g_nod(T["well"]); happy(T["well"], END("m3"))
    sparkle_at(5, END("m3"))
    # ===== RECAP (pairs)
    card("wAgain", CUE["r0"] + .04, END("r0") + .1); look(0, CUE["r0"], -16); trunk(-46, CUE["r0"], .3)
    for n in range(7):
        t = OCC[f"h{n+1}"][-1]; e = OCC[f"e{n+1}"][-1]
        cbounce(n, t); cbounce(n, e, 10); punch(t, 1.015); lookcar(n, t - .15)
        num_card(n, t - .02, e + D[f"e{n+1}"] + .02)
    look(0, END("e7", 1), 0); trunk(-30, END("e7", 1), .3, "power2.inOut")
    # ===== BYE + LOOP
    by = CUE["g9"]
    word_in("wBye", by); word_out("wBye", DUR - .75)
    happy(by + .05, END("k7")); garm("R", -120, by + .1, .2); tl(f'tl.to("#g-armR",{{rotation:-95,svgOrigin:"128 -226",duration:.16,yoyo:true,repeat:5}},{f(by+.3)});')
    garm("R", 0, by + 1.4, .25, "power2.inOut")
    barm("R", -120, by + .15, .2); tl(f'tl.to("#b-armR",{{rotation:-100,svgOrigin:"60 -148",duration:.15,yoyo:true,repeat:3}},{f(by+.35)});'); barm("R", 0, by + 1.1, .3, "power2.inOut")
    bhappy(CUE["k7"], END("k7"))
    lp = DUR - .95
    for n in range(7):      # carriages roll off to the right, last one first
        t0 = lp + (6 - n) * .04
        tl(f'tl.to("#c{n}",{{x:{OFF-SLOT[n]},duration:.4,ease:"power3.in"}},{f(t0)}); tl.set("#c{n}",{{opacity:0}},{f(t0+.4)});')
    tl(f'tl.to("#fflag",{{opacity:0,duration:.15}},{f(lp)});')
    tl(f'tl.to("#m-all",{{rotation:18,svgOrigin:"0 0",duration:.2,yoyo:true,repeat:1,ease:"power2.inOut"}},{f(lp-.1)}); tl.set("#m-hat",{{opacity:0}},{f(lp+.05)});')
    fly("#crownF", lp + .05, HAT, CHIM, 10, 0, MS, 1.0, .5, hide=True, mid=(250, 620))
    tl(f'tl.set("#crownE",{{opacity:1}},{f(lp+.55)});')
    trunk(-30, DUR - .55, .3, "power2.inOut"); look(-13, DUR - .45, -16); blook(-12, DUR - .45, -8); mlook(2, DUR - .45, -5)
    t = 3.4
    while t < DUR - 1:
        tl(f'tl.to("#gwrap .pup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t)});')
        tl(f'tl.to(".mpup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t+1.9)});')
        tl(f'tl.to(".bpup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t+1.3)});')
        t += 3.2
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

exec(open(f"{HERE}/helpers_part.py").read())
def look(x, t, y=0):
    x = max(-13, min(13, x)); y = max(-16, min(11, y)); tl(f'tl.to("#gwrap .pup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def blook(x, t, y=0):
    x = max(-12, min(12, x)); y = max(-8, min(8, y)); tl(f'tl.to(".bpup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def mlook(x, t, y=0):
    x = max(-5, min(5, x)); y = max(-5, min(5, y)); tl(f'tl.to(".mpup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')

CFC = ["#f26b1d", "#e0a100", "#2ea043", "#1e88e5", "#7e3fe0", "#e0357f", "#e53935", "#ffffff"]
def html():
    build()
    mithu = f'<g filter="url(#f3d)"><g transform="translate({MI[0]},{MI[1]}) scale({MS})"><g id="mbob"><g id="mbody">{MITHU}</g></g></g></g>'
    golu = (f'<g id="pgolu" transform="translate({GX},{GY}) scale({GS})"><g id="rgolu"><g id="lean"><g id="gsq"><g id="gwrap" filter="url(#f3d)">{GOLU}</g></g></g></g></g>')
    bunny = f'<g id="pbunny" transform="translate({BUN[0]},{BUN[1]}) scale({BS})"><g id="dbunny"><g id="rbunny"><g filter="url(#f3d)">{BUNNY}</g></g></g></g>'
    bshadow = f'<ellipse cx="{BUN[0]}" cy="{BUN[1]+6}" rx="70" ry="12" fill="#5a2a20" opacity=".25"/>'
    plank, slots = train_shelf()
    slots = slots.replace('<rect class="slotd"', '<rect class="slotd"')
    slots_ids = "".join(f'<g id="slot{k}">' for k in range(0))
    sl = '<g id="slots" opacity="0">' + "".join(f'<g id="slot{k}"><rect x="{x-46}" y="{RAIL-86}" width="92" height="74" rx="16" fill="#ffffff" fill-opacity=".3" stroke="#ffffff" stroke-width="5" stroke-dasharray="12 9"/></g>' for k, x in enumerate(SLOT)) + '</g>'
    cars = "".join(f'<g id="c{k}" class="car" transform="translate(0,0)"><g transform="translate({SLOT[k]},{RAIL})"><g id="ci{k}" filter="url(#f3d)">{carriage(k)}</g></g></g>' for k in range(7))
    eng = f'<g transform="translate(40,{RAIL})"><g id="eng" filter="url(#f3d)">{engine()}</g></g>'
    crownE = f'<g id="crownE" transform="translate({CHIM[0]},{CHIM[1]})">{crown_svg()}</g>'
    crownF = f'<g id="crownF" opacity="0" transform="{tfr(*CHIM, 0, 1)}">{crown_svg()}</g>'
    steamg = f'<g id="steam">' + "".join(f'<circle cx="{CHIM[0]+dx}" cy="{CHIM[1]+dy}" r="{r}" fill="url(#gSteam)"/>' for dx, dy, r in ((-10, -10, 26), (22, -30, 20), (-30, -38, 16), (8, -52, 14))) + '</g>'
    conf = "".join(f'<g transform="translate({120 + (j*37) % 840},{430 + (j*29) % 90})"><rect id="cf{j}" class="cf" x="-7" y="-11" width="14" height="22" rx="3" fill="{CFC[j%8]}"/></g>' for j in range(24))
    bursts = burst("bToot", 460, 452, "पूँ!", "Toot!", 1.75, "#c62828") + "".join(burst(f"ck{k}", SLOT[k] + (0 if k < 6 else -40), RAIL - 150, "छुक-छुक!", "", .78, DTXT[k]) for k in range(7))
    svg = f'''<svg id="world" viewBox="0 0 1080 1920" width="1080" height="1920" xmlns="http://www.w3.org/2000/svg">
<defs>{defs}<filter id="fblurB" x="-5%" y="-5%" width="110%" height="110%"><feGaussianBlur stdDeviation="2.2"/></filter></defs>
<g>
{room()}
{plank}
{sl}
{cars}
{eng}
{crownE}
{steamg}
{shelf()}
{mithu}
{golu}
{bshadow}
{bunny}
{sparkle("sp0", *HAT, .8)}{sparkle("sp1", SLOT[4], RAIL - 60, .7)}{sparkle("sp2", SLOT[5], RAIL - 60, .7)}{sparkle("sp3", SLOT[6], RAIL - 60, .7)}{sparkle("sp4", SLOT[4] + 30, RAIL - 190, 1.0)}{sparkle("sp5", 640, 1250, .9)}
{bursts}
{conf}
{crownF}
</g>
</svg>'''
    css = """
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-latin-800-normal.woff2) format("woff2");font-weight:800}
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-devanagari-800-normal.woff2) format("woff2");font-weight:800;unicode-range:U+0900-097F,U+1CD0-1CF9,U+200C-200D,U+20A8,U+20B9,U+25CC,U+A830-A839,U+A8E0-A8FF}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#ffdcaa}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Baloo2,sans-serif}
#cam{position:absolute;inset:0}
#punch{position:absolute;inset:0;transform-origin:50% 60%}
#world{position:absolute;inset:0}
#ovl{position:absolute;inset:0}
.word{position:absolute;left:170px;width:780px;top:640px;text-align:center;line-height:1.08;white-space:nowrap}
.word .card{display:inline-block;background:rgba(255,246,232,.94);border-radius:48px;padding:8px 36px 14px}
.word .hi{font-size:100px;font-weight:800;-webkit-text-stroke:16px #fff;paint-order:stroke fill;text-shadow:0 10px 0 rgba(20,20,60,.22)}
.word .en{font-size:66px;font-weight:800;-webkit-text-stroke:14px #fff;paint-order:stroke fill;margin-top:4px;text-shadow:0 8px 0 rgba(20,20,60,.22)}
.num .hi{font-size:112px}.num .en{font-size:66px}
.badge{position:absolute;top:250px;left:60px;padding:10px 24px;border-radius:40px;background:rgba(255,255,255,.94);color:#6a1fc2;font-size:34px;font-weight:800;box-shadow:0 6px 0 rgba(20,20,60,.2)}
"""
    fit = """
function fitWords(){ document.querySelectorAll('.word .card > div').forEach(function(el){
  if(!el.dataset.fs) el.dataset.fs = parseFloat(getComputedStyle(el).fontSize);
  var fs = +el.dataset.fs; el.style.fontSize = fs + 'px'; el.style.display='inline-block';
  while (el.offsetWidth > 690 && fs > 40) { fs -= 2; el.style.fontSize = fs + 'px'; }
  el.style.display='block'; }); }
fitWords(); if (document.fonts) document.fonts.ready.then(fitWords);"""
    js = "\n".join(J)
    return f'''<!doctype html><html lang="hi" data-resolution="portrait"><head><meta charset="UTF-8"/>
<script src="assets/gsap.min.js"></script><style>{css}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
  <audio id="song" class="clip" src="assets/song.mp3" data-start="0" data-duration="{DUR}" data-volume="1"></audio>
  <div id="stage" class="clip" data-start="0" data-duration="{DUR}" data-track-index="0"><div id="cam"><div id="punch">{svg}</div></div><div id="ovl">{overlays()}</div></div>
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
