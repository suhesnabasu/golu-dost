"""Golu & Dost Ep 63 — गोलू की कविता #18: एक, दो — जूते पहनो! | One, Two, Buckle My Shoe (traditional PD counting rhyme,
Songs for the Nursery 1805, Roud 11284; our own Hindi verse + melody). Set: Golu's FRONT YARD on a sunny winter morning — hut LEFT
(Mithu on the roof peak), NEW teal garden GATE in a picket fence RIGHT, dry sticks on the ground, NEW little red buckled SHOES.
NEW silent prop-character मुर्गी मौसी / Aunty Hen — the mystery knocker behind the gate; her rainbow paper STREAMER = Mithu's hat #56.
usage: python3 gen_episode.py <project dir>"""
import json, math, sys, os
PROJ = sys.argv[1]; BEAT = 0.5
HERE = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(f"{HERE}/timing.json")); DUR = T["DUR"]; D = T["D"]
CUE = dict((k, v) for k, v in T["CUES"])
lips = json.load(open(f"{PROJ}/assets/lips.json"))
END = lambda lid: CUE[lid] + D[lid]
def f(v): return f"{v:.3f}"

exec(open(f"{HERE}/golu_rig_ep20.py").read())
for k in ('id="g-sweat" opacity="0"', 'id="g-cap" opacity="0"'):
    assert k in GOLU; GOLU = GOLU.replace(k, k.replace(' opacity="0"', ''))
GOLU = GOLU.replace('class="sleeve" opacity="0"', 'class="sleeve"')
assert 'id="g-worry" opacity="0"' in GOLU and '<g id="g-brow">' in GOLU
F3D = tsrc[tsrc.index('<filter id="f3d"'):tsrc.index('</filter>') + len('</filter>')]
MITHU = open(f"{HERE}/mithu_src.txt").read()
BUNNY = open(f"{HERE}/bunny_v2.svg.txt").read()

# ---- NEW: Golu's little RED SHOES with gold buckles, on his feet (Golu-local; feet centres x ±66, soles at y ≈ 6)
def shoe_svg(cx=0, by=0, s=1.0, sid=""):
    return (f'<g transform="translate({cx},{by}) scale({s})">'
            '<path d="M-56,0 C-60,-30 -50,-58 -20,-60 L24,-60 C52,-58 64,-30 60,0Z" fill="url(#gShoe)"/>'
            '<rect x="-60" y="-12" width="122" height="18" rx="9" fill="url(#gSole)"/>'
            '<path d="M-58,4 q8,6 16,0 q8,6 16,0 q8,6 16,0 q8,6 16,0 q8,6 16,0 q8,6 16,0 q8,6 16,0" stroke="#e8d4b4" stroke-width="3" fill="none"/>'
            '<path d="M-44,-44 C-20,-56 22,-56 46,-44 L46,-30 C22,-42 -20,-42 -44,-30Z" fill="#b82632"/>'
            f'<g class="buck{sid}"><rect x="8" y="-50" width="26" height="24" rx="6" fill="none" stroke="url(#gGoldB)" stroke-width="6"/>'
            '<rect x="19" y="-46" width="4" height="16" rx="2" fill="#f4c542"/></g>'
            '<ellipse cx="-24" cy="-42" rx="18" ry="7" fill="#fff" opacity=".45" transform="rotate(-12 -24 -42)"/></g>')
SHOES_IN = ('<g id="g-shoes"><g id="shL" opacity="0">' + shoe_svg(-66, 8, .92, "L") + '</g><g id="shR" opacity="0">' + shoe_svg(66, 8, .92, "R") + '</g></g>')
TOES = '<ellipse cx="88" cy="-14" rx="11" ry="8"/></g>'
assert TOES in GOLU
GOLU = GOLU.replace(TOES, TOES + SHOES_IN, 1)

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
    rg("gSock", [(0, "#ff8a8a"), (.5, "#e94b4b"), (1, "#b82c2c")], "36%", "28%", "80%"),
    rg("gCuff", [(0, "#fffaf2"), (1, "#f3e2c8")], "40%", "30%", "80%"),
    rg("gScarfT", [(0, "#ffb055"), (.55, "#ff8a1a"), (1, "#e8590c")], "40%", "30%", "80%"),
    rg("gCrown", [(0, "#fff7b8"), (.55, "#ffd23f"), (1, "#f0a000")], "40%", "25%", "85%"),
    rg("gSunG", [(0, "#fffbe6"), (.5, "#ffd27a"), (1, "#ffb347")], "40%", "38%", "65%"),
    rg("gGlowS", [(0, "#fff3c4"), (.45, "#fff3c488"), (1, "#fff3c400")], "50%", "50%", "50%"),
    rg("gTree", [(0, "#a8dc8a"), (.6, "#6dbb5e"), (1, "#3f8f45")], "40%", "30%", "80%"),
    rg("gPlant", [(0, "#9be08a"), (.6, "#4fb05a"), (1, "#2c7a3a")], "40%", "30%", "80%"),
    rg("gHillA", [(0, "#cfe7c0"), (1, "#9cc98a")], "40%", "20%", "80%"),
    rg("gHillB", [(0, "#d9cdea"), (1, "#b3a7d6")], "40%", "20%", "80%"),
    # shoes
    rg("gShoe", [(0, "#ff7a85"), (.5, "#e63946"), (1, "#a8242f")], "36%", "28%", "80%"),
    lg("gSole", [(0, "#fff6e6"), (1, "#f1dcbc")]),
    lg("gGoldB", [(0, "#fff1a0"), (.5, "#f4c542"), (1, "#c98a10")], 1, 1),
    # hen
    rg("gHen", [(0, "#fffdf6"), (.55, "#fff1dc"), (1, "#e9c79a")], "36%", "28%", "80%"),
    rg("gHenW", [(0, "#fff3e0"), (1, "#e2b27a")], "40%", "30%", "85%"),
    rg("gComb", [(0, "#ffa094"), (.55, "#ff6f61"), (1, "#e0473b")], "40%", "30%", "80%"),
    rg("gHBeak", [(0, "#ffd08a"), (.6, "#ffa43a"), (1, "#e07a10")], "35%", "30%", "75%"),
    lg("gShawl", [(0, "#ffd96a"), (1, "#e0a92a")]),
    # set
    lg("gSkyD", [(0, "#8fc8f2"), (.6, "#cfe8f8"), (1, "#fff1d8")]),
    lg("gGrass", [(0, "#cfe8b4"), (.5, "#b2d995"), (1, "#93c47a")]),
    lg("gPath", [(0, "#efdcb4"), (1, "#dcc08e")]),
    lg("gGate", [(0, "#5fe0d2"), (.5, "#2ec4b6"), (1, "#1e9488")], 1, 0),
    lg("gPick", [(0, "#fffaf0"), (1, "#efe0c8")], 1, 0),
    lg("gStick", [(0, "#c08a5a"), (1, "#8a5a32")]),
    lg("gWood", [(0, "#d99a5b"), (1, "#a8693a")]),
    lg("gPot", [(0, "#c98a5e"), (1, "#8a5a36")]),
    lg("gWall", [(0, "#fff6e4"), (1, "#f3dcb8")]),
    lg("gRoof", [(0, "#ef7a5a"), (1, "#c24a36")]),
    lg("gWin", [(0, "#dff2ff"), (1, "#a9d6f5")]),
])

# ---------------- layout (world coords; world zoom 1.2) ----------------
Z, X0, Y0 = 1.2, 90, 340
GX, GY, GS = 500, 1780, .76           # Golu
BUN = (205, 1640); BS = .64          # Bunny on her पीढ़ा (in front of the hut)
MI = (290, 1122); MS = .7            # Mithu on the hut roof peak
FEN_T, FEN_B = 1340, 1530            # picket fence top / base
GATE = (712, 872)                    # gate leaf x range, hinge at the LEFT post
GT = 1316                            # gate leaf top
HEN_B = (792, 1528); HEN = (806, 1672); HS = 1.05
SHOE0 = [(648, 1792), (716, 1798)]   # shoes waiting on the ground (frame 1 / loop)
STK0 = [(128, 1806, 18), (262, 1838, -14), (330, 1796, 32), (178, 1872, -26)]   # scattered sticks (x, y, rot)
ROW = [(222, 1786 + 27 * k, 0) for k in range(4)]                                   # laid straight, side by side
NUMS = {1: (700, 1556), 2: (800, 1556), 3: (722, 1236), 4: (820, 1236), 5: (200, 1200), 6: (304, 1200),
        7: (200, 1200), 8: (304, 1200), 9: (722, 1236), 10: (820, 1236)}
NCOL = {1: "#f26b1d", 2: "#e0a100", 3: "#2ea043", 4: "#1e88e5", 5: "#7e3fe0", 6: "#e0357f", 7: "#e53935", 8: "#00897b", 9: "#f26b1d", 10: "#6d28d9"}

# ---------------- set ----------------
def hut():
    return ('<g id="hut" transform="translate(125,60)">'
            '<ellipse cx="170" cy="1478" rx="230" ry="24" fill="#4a5a3a" opacity=".2"/>'
            '<rect x="-10" y="1230" width="330" height="245" rx="18" fill="url(#gWall)"/>'
            '<path d="M-60,1250 L165,1060 L390,1250 Q380,1272 360,1268 L165,1104 L-30,1268 Q-52,1272 -60,1250Z" fill="url(#gRoof)"/>'
            '<path d="M-30,1262 L165,1100 L360,1262 L330,1262 L165,1128 L0,1262Z" fill="#c7563f"/>'
            '<path d="M-56,1246 L165,1058 L386,1246" stroke="#ffffff" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round" opacity=".75"/>'
            '<rect x="28" y="1290" width="118" height="100" rx="14" fill="#8a5a30"/>'
            '<rect x="38" y="1300" width="98" height="80" rx="10" fill="url(#gWin)"/>'
            '<path d="M48,1370 L80,1310 M70,1374 L100,1318" stroke="#ffffff" stroke-width="7" stroke-linecap="round" opacity=".6"/>'
            '<path d="M87,1300 V1380 M38,1340 H136" stroke="#8a5a30" stroke-width="8"/>'
            '<rect x="188" y="1300" width="96" height="175" rx="40" fill="#9a6a3a"/><circle cx="268" cy="1392" r="7" fill="#ffd24a"/>'
            '<g transform="translate(160,1238)"><rect x="-108" y="-26" width="216" height="52" rx="12" fill="#c98a4e"/><rect x="-102" y="-20" width="204" height="40" rx="9" fill="#e2a868"/>'
            '<text x="0" y="12" text-anchor="middle" font-family="Baloo2" font-weight="800" font-size="30" fill="#5a3210">गोलू और दोस्त</text></g>'
            '</g>')

def picket(x, top, base, w=46, fill="url(#gPick)"):
    return (f'<path d="M{x},{base} V{top+22} Q{x+w/2},{top-8} {x+w},{top+22} V{base}Z" fill="{fill}"/>'
            f'<path d="M{x+8},{base-6} V{top+30}" stroke="#fff" stroke-width="5" opacity=".5" stroke-linecap="round"/>')

def fence_back():
    """picket fence across the back from the hut to the right edge, with the two gate posts; gate leaf drawn separately"""
    s = f'<rect x="440" y="{FEN_T+44}" width="680" height="16" rx="6" fill="#e6d3b4"/><rect x="440" y="{FEN_B-60}" width="680" height="16" rx="6" fill="#e6d3b4"/>'
    for x in list(range(452, GATE[0] - 40, 58)) + list(range(GATE[1] + 30, 1110, 58)):
        s += picket(x, FEN_T, FEN_B)
    for px in (GATE[0] - 22, GATE[1] + 2):   # gate posts
        s += (f'<rect x="{px}" y="{GT-30}" width="22" height="{FEN_B-GT+36}" rx="8" fill="#1e8a80"/>'
              f'<circle cx="{px+11}" cy="{GT-34}" r="15" fill="#f4c542"/><circle cx="{px+7}" cy="{GT-38}" r="5" fill="#fff6c0"/>')
    return s

def gate_leaf():
    x0, x1 = GATE; w = (x1 - x0)
    s = ''
    for k in range(4):
        px = x0 + 4 + k * (w - 8) / 4
        s += (f'<path d="M{px:.0f},{FEN_B-2} V{GT+20} Q{px + (w-8)/8:.0f},{GT-6} {px + (w-8)/4 - 4:.0f},{GT+20} V{FEN_B-2}Z" fill="url(#gGate)"/>'
              f'<path d="M{px+7:.0f},{FEN_B-8} V{GT+28}" stroke="#a8fff4" stroke-width="5" opacity=".55" stroke-linecap="round"/>')
    s += (f'<rect x="{x0}" y="{GT+52}" width="{w}" height="18" rx="7" fill="#1e9488"/><rect x="{x0}" y="{FEN_B-64}" width="{w}" height="18" rx="7" fill="#1e9488"/>'
          f'<path d="M{x0+8},{FEN_B-56} L{x1-8},{GT+64}" stroke="#1e9488" stroke-width="14" stroke-linecap="round"/>'
          f'<circle cx="{x1-24}" cy="{(GT+FEN_B)/2:.0f}" r="10" fill="#f4c542" stroke="#c98a10" stroke-width="3"/>')
    return s

def stick_svg(L=150):
    return (f'<g><rect x="{-L/2}" y="-7" width="{L}" height="14" rx="7" fill="url(#gStick)"/>'
            f'<path d="M{L*.18:.0f},-4 l18,-16" stroke="#9a6a3e" stroke-width="7" stroke-linecap="round"/>'
            f'<ellipse cx="{L*.18+22:.0f}" cy="-24" rx="9" ry="5" fill="#7cc35a" transform="rotate(-30 {L*.18+22:.0f} -24)"/>'
            f'<path d="M{-L/2+10},-2 H{L/2-12}" stroke="#e0b07e" stroke-width="3" opacity=".6"/>'
            f'<ellipse cx="{-L*.2:.0f}" cy="0" rx="5" ry="3" fill="#6e4424"/></g>')

def yard():
    rays = "".join(f'<path d="M0,-96 L10,-122 L-10,-122Z" fill="#fff0b8" transform="rotate({a})"/>' for a in range(0, 360, 30))
    sun = (f'<g transform="translate(930,700) scale(.55)"><circle r="230" fill="url(#gGlowS)"/><g id="sunr">{rays}</g><circle r="86" fill="url(#gSunG)"/>'
           '<path d="M-30,-8 q10,-10 20,0 M12,-8 q10,-10 20,0" stroke="#b5651d" stroke-width="7" fill="none" stroke-linecap="round"/>'
           '<path d="M-20,20 q20,18 40,0" stroke="#b5651d" stroke-width="7" fill="none" stroke-linecap="round"/>'
           '<ellipse cx="-46" cy="14" rx="12" ry="7" fill="#ff9a7a" opacity=".6"/><ellipse cx="46" cy="14" rx="12" ry="7" fill="#ff9a7a" opacity=".6"/></g>')
    hills = ('<g filter="url(#fblurH)">'
             '<ellipse cx="250" cy="1420" rx="520" ry="200" fill="url(#gHillB)"/><ellipse cx="900" cy="1400" rx="480" ry="190" fill="url(#gHillB)"/>'
             '<ellipse cx="600" cy="1470" rx="640" ry="170" fill="url(#gHillA)"/>'
             '<circle cx="640" cy="1290" r="70" fill="url(#gTree)"/><circle cx="700" cy="1310" r="54" fill="url(#gTree)"/><rect x="664" y="1320" width="14" height="60" fill="#8a6a4a"/>'
             '<circle cx="1010" cy="1280" r="80" fill="url(#gTree)"/></g>')
    ground = (f'<rect x="-20" y="1500" width="1140" height="560" fill="url(#gGrass)"/>'
              '<path d="M250,2000 C330,1800 420,1640 520,1540 L640,1540 C640,1650 700,1820 820,2000Z" fill="url(#gPath)" opacity=".75"/>'
              + "".join(f'<path d="M{x},{y} q4,-16 8,0 q4,-12 8,0" stroke="#6fae58" stroke-width="4" fill="none" stroke-linecap="round"/>' for x, y in
                        [(80, 1580), (380, 1600), (930, 1620), (1000, 1760), (60, 1950), (900, 1900), (560, 1960), (980, 1560)])
              + "".join(f'<g transform="translate({x},{y})"><circle r="9" fill="#ffd84a"/><circle r="4" fill="#ff9a2a"/></g>' for x, y in [(70, 1640), (960, 1700), (1020, 1880), (110, 1930)]))
    plant = ('<g transform="translate(470,1540)"><ellipse cx="0" cy="8" rx="40" ry="9" fill="#4a5a3a" opacity=".2"/><path d="M-30,-40 L30,-40 L22,6 L-22,6Z" fill="url(#gPot)"/>'
             '<rect x="-34" y="-48" width="68" height="13" rx="6" fill="#b07a52"/>'
             '<g id="tulsi"><ellipse cx="0" cy="-86" rx="30" ry="38" fill="url(#gPlant)"/><ellipse cx="-20" cy="-64" rx="18" ry="16" fill="url(#gPlant)"/><ellipse cx="20" cy="-66" rx="18" ry="16" fill="url(#gPlant)"/></g></g>')
    return (f'<rect y="-10" width="1200" height="1520" fill="url(#gSkyD)"/>{sun}{cloud("cl0", 560, 860, .55)}{hills}{ground}{hut()}{plant}')

def hen_svg(p):
    """मुर्गी मौसी / Aunty Hen — glossy cream hen facing LEFT; origin = feet. Parts: #p-h head, #p-w wing, #p-bd body,
    #p-eyes / #p-happy, #p-beako (open beak), #p-str streamer held in the beak."""
    return (f'<g><ellipse cx="0" cy="4" rx="64" ry="11" fill="#4a5a3a" opacity=".22"/>'
            '<path d="M-14,-12 v14 l-12,6 M-14,2 l-2,10 M14,-12 v14 l12,6 M14,2 l2,10" stroke="#ffa43a" stroke-width="7" stroke-linecap="round" fill="none"/>'
            f'<g id="{p}-bd"><path d="M48,-70 C84,-104 92,-60 76,-40 C96,-56 98,-24 70,-20Z" fill="url(#gHenW)"/>'
            '<ellipse cx="6" cy="-62" rx="66" ry="56" fill="url(#gHen)"/>'
            '<path d="M-52,-84 C-20,-64 30,-64 62,-86 L64,-66 C30,-44 -20,-44 -56,-64Z" fill="url(#gShawl)"/>'
            '<path d="M-40,-66 l6,10 M-22,-60 l5,10 M-4,-57 l4,10 M14,-57 l3,10 M32,-60 l2,10 M48,-66 l1,10" stroke="#c98a10" stroke-width="3" stroke-linecap="round"/>'
            f'<g id="{p}-w"><ellipse cx="22" cy="-56" rx="34" ry="24" fill="url(#gHenW)" transform="rotate(-14 22 -56)"/>'
            '<path d="M2,-50 q16,10 40,0" stroke="#d29a5e" stroke-width="3" fill="none" opacity=".6"/></g>'
            '<ellipse cx="-20" cy="-90" rx="20" ry="9" fill="#fff" opacity=".55"/></g>'
            f'<g id="{p}-h"><circle cx="-34" cy="-122" r="40" fill="url(#gHen)"/>'
            '<path d="M-58,-154 C-62,-176 -44,-180 -42,-162 C-40,-186 -20,-184 -24,-160 C-18,-178 0,-170 -10,-150Z" fill="url(#gComb)"/>'
            '<path d="M-66,-104 C-74,-90 -60,-82 -56,-96Z" fill="url(#gComb)"/>'
            f'<g id="{p}-beakc"><path d="M-70,-124 L-92,-114 L-70,-106Z" fill="url(#gHBeak)"/></g>'
            f'<g id="{p}-beako" opacity="0"><path d="M-70,-126 L-92,-122 L-70,-114Z" fill="url(#gHBeak)"/><path d="M-70,-110 L-88,-104 L-70,-100Z" fill="#e88a20"/></g>'
            f'<g id="{p}-eyes"><ellipse cx="-50" cy="-132" rx="9" ry="11" fill="#2b1e1a"/><circle cx="-47" cy="-136" r="3.6" fill="#fff"/><circle cx="-53" cy="-127" r="1.8" fill="#fff"/>'
            '<ellipse cx="-22" cy="-132" rx="9" ry="11" fill="#2b1e1a"/><circle cx="-19" cy="-136" r="3.6" fill="#fff"/><circle cx="-25" cy="-127" r="1.8" fill="#fff"/></g>'
            f'<g id="{p}-happy" opacity="0"><path d="M-60,-130 q10,-12 20,0 M-32,-130 q10,-12 20,0" stroke="#2b1e1a" stroke-width="5" fill="none" stroke-linecap="round"/></g>'
            '<ellipse cx="-60" cy="-112" rx="8" ry="5" fill="#ffb3b3" opacity=".7"/><ellipse cx="-12" cy="-112" rx="8" ry="5" fill="#ffb3b3" opacity=".7"/>'
            f'<g id="{p}-str">{streamer_svg(.62, -96, -112)}</g>'
            '<ellipse cx="-44" cy="-150" rx="12" ry="6" fill="#fff" opacity=".6"/></g></g>')

def streamer_svg(s=1.0, x=0, y=0):
    """curly rainbow paper STREAMER (New-Year decoration): 4 coloured curls hanging from a knot"""
    cols = ["#ff5a8a", "#ffc21c", "#3fa9f5", "#4cc36a"]
    cur = "".join(f'<path d="M0,0 c{-22+12*k},10 {-30+14*k},30 {-14+10*k},44 c14,12 -6,26 {-4+6*k},40" stroke="{c}" stroke-width="7" fill="none" stroke-linecap="round"/>'
                  for k, c in enumerate(cols))
    return f'<g transform="translate({x},{y}) scale({s})">{cur}<circle r="8" fill="#ffd23f" stroke="#f0a000" stroke-width="3"/></g>'

def pidha(x, y, w=150):
    return (f'<g><ellipse cx="{x}" cy="{y+56}" rx="{w*.62:.0f}" ry="12" fill="#4a5a3a" opacity=".25"/>'
            f'<rect x="{x-w/2+14:.0f}" y="{y+8}" width="16" height="48" rx="6" fill="#8a5a30"/><rect x="{x+w/2-30:.0f}" y="{y+8}" width="16" height="48" rx="6" fill="#8a5a30"/>'
            f'<rect x="{x-w/2:.0f}" y="{y-6}" width="{w}" height="24" rx="10" fill="url(#gWood)"/><path d="M{x-w/2+14:.0f},{y+2} h{w-28}" stroke="#f0c088" stroke-width="4" opacity=".7"/></g>')

def numb(k):
    x, y = NUMS[k]
    return (f'<g transform="translate({x},{y})"><g id="n{k}" opacity="0" transform="scale(.3)"><circle r="48" fill="#fff" opacity=".96"/><circle r="40" fill="{NCOL[k]}"/>'
            f'<text x="0" y="{19 if k < 10 else 17}" text-anchor="middle" font-family="Baloo2" font-weight="800" font-size="{58 if k < 10 else 48}" fill="#fff">{k}</text></g></g>')

WORDS = [
    ("wKnock", ["ठक-ठक!"], ["Knock knock!"], "#d84315", ""),
    ("wWho", ["कौन है?"], ["Who's there?"], "#6a1fc2", ""),
    ("wSing", ["चलो, गाएँ!"], ["Let's sing!"], "#c2185b", ""),
    ("wV1", ["एक, दो — जूते पहनो!"], ["1, 2 — Put on your shoes!"], "#e65100", ""),
    ("wV2", ["तीन, चार — ठक-ठक, खोलो द्वार!"], ["3, 4 — Knock knock, open the door!"], "#2e7d32", ""),
    ("wV3", ["पाँच, छह — लकड़ी उठाओ!"], ["5, 6 — Pick up sticks!"], "#6a1fc2", ""),
    ("wTurn", ["मेरी बारी?"], ["My turn?"], "#00838f", ""),
    ("wYes", ["हाँ, बनी! उठाओ!"], ["Yes, Bunny! Pick them up!"], "#2e7d32", ""),
    ("wV4", ["सात, आठ — सीधी रखो साथ-साथ!"], ["7, 8 — Lay them straight, side by side!"], "#c62828", ""),
    ("wShab", ["शाबाश, बनी!"], ["Well done!"], "#00838f", ""),
    ("wV5", ["नौ, दस — मुर्गी आई हँस-हँस!"], ["9, 10 — Here comes Hen, giggling!"], "#e65100", ""),
    ("wE1", ["1, 2 — जूते का बकल लगाओ"], ["One, two,", "buckle my shoe!"], "#e65100", " sm"),
    ("wE2", ["3, 4 — ठक-ठक, द्वार!"], ["Three, four,", "knock at the door!"], "#2e7d32", " sm"),
    ("wE3", ["5, 6 — लकड़ी उठाओ!"], ["Five, six,", "pick up sticks!"], "#6a1fc2", " sm"),
    ("wE4", ["7, 8 — सीधी रखो"], ["Seven, eight,", "lay them straight!"], "#c62828", " sm"),
    ("wE5", ["9, 10 — मुर्गी मौसी"], ["Nine, ten,", "a big fat hen!"], "#e65100", " sm"),
    ("wYou", ["अरे! आप थीं, मुर्गी मौसी?"], ["It was you, Aunty Hen?"], "#c2185b", ""),
    ("wHat", ["रंगीन टोपी!"], ["Streamer hat!"], "#6a1fc2", ""),
    ("wCount", ["अब तुम गिनो!"], ["Now you count — 1 to 10!"], "#c2185b", ""),
    ("wBye", ["कल फिर मिलेंगे!"], ["See you tomorrow!"], "#6a1fc2", ""),
]
PILLS = [("जूते", "Shoes", "#e65100"), ("द्वार", "Door", "#2e7d32"), ("लकड़ी", "Sticks", "#6a1fc2"), ("मुर्गी", "Hen", "#c62828")]
def overlays():
    w = '<div class="badge">गोलू की कविता #18 · Golu\'s Rhymes</div>'
    for i, his, ens, hc, cls in WORDS:
        w += (f'<div class="word{cls}" id="{i}"><div class="card">' + "".join(f'<div class="hi" style="color:{hc}">{h}</div>' for h in his)
              + "".join(f'<div class="en" style="color:#1565c0">{e}</div>' for e in ens) + '</div></div>')
    w += '<div class="pills" id="pills">' + "".join(f'<div class="pill" id="pl{k}"><div class="ph" style="color:{c}">{h}</div><div class="pe">{e}</div></div>' for k, (h, e, c) in enumerate(PILLS)) + '</div>'
    w += '<div class="cnt" id="cnt">' + "".join(f'<div class="cn" id="c{k}" style="background:{NCOL[k]}">{k}</div>' for k in range(1, 11)) + '</div>'
    return w

# Mithu's hat #56 = Aunty Hen's curly rainbow STREAMER, worn as a curly mop on his crown
HATG = f'<g id="m-hat"><g transform="translate(14,-262) rotate(-8)">{streamer_svg(1.25)}</g></g>'
MITHU = MITHU.replace('<g id="m-beak">', HATG + '<g id="m-beak">', 1)
assert MITHU.count('id="m-hat"') == 1
def crown_svg(w=1.0):
    pts = "M-56,0 L-58,-34 L-44,-16 L-28,-50 L-14,-18 L0,-56 L14,-18 L28,-50 L44,-16 L58,-34 L56,0Z"
    return (f'<g transform="scale({w})"><path d="{pts}" fill="url(#gCrown)" stroke="#f0a000" stroke-width="5" stroke-linejoin="round"/>'
            '<rect x="-58" y="-16" width="116" height="18" rx="6" fill="#ffc21c"/>'
            '<circle cx="-30" cy="-7" r="5" fill="#ff5a8a"/><circle cx="0" cy="-7" r="5" fill="#3fa9f5"/><circle cx="30" cy="-7" r="5" fill="#4cc36a"/>'
            '<circle cx="-28" cy="-50" r="5" fill="#ff5a8a"/><circle cx="0" cy="-57" r="6" fill="#3fa9f5"/><circle cx="28" cy="-50" r="5" fill="#ff5a8a"/></g>')
BUNNY = BUNNY.replace('<ellipse cx="-34" cy="-290"', f'<g id="b-crown" transform="translate(0,-318) rotate(-6)">{crown_svg(1.05)}</g><ellipse cx="-34" cy="-290"', 1)
assert 'id="b-crown"' in BUNNY
i0 = BUNNY.index('<path id="b-sad"'); i1 = BUNNY.index('/>', BUNNY.index('id="b-smile"')) + 2
BUNNY = BUNNY[:i0] + '<g id="b-rest">' + BUNNY[i0:i1] + '</g>' + BUNNY[i1:]
# bundle of sticks held LOW in both paws (Bunny-local, in front of her belly)
BSTK = '<g id="bstk">' + "".join(f'<g id="bs{k}" opacity="0" transform="translate(0,{-74 + 12*k}) rotate({(-1)**k * 4}) scale(.95)">{stick_svg(150)}</g>' for k in range(4)) + '</g>'

def mtalk(lid): mithu_talk(CUE[lid], D[lid])
def pills(t_in, t_out, ts):
    tl(f'tl.set("#pills",{{opacity:1}},{f(t_in)}); tl.to("#pills",{{opacity:0,duration:.2}},{f(t_out)});')
    for k, t in enumerate(ts):
        tl(f'tl.fromTo("#pl{k}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2)",immediateRender:false}},{f(t)});')
def pill_hl(ts):
    for k, t in enumerate(ts):
        tl(f'tl.fromTo("#pl{k}",{{scale:1}},{{scale:1.15,duration:.14,yoyo:true,repeat:1,immediateRender:false}},{f(t)});')
def onsets(lid, n):
    on = T["ON"].get(lid)
    if on and len(on) >= n: return [CUE[lid] + o for o in on[:n]]
    return [CUE[lid] + D[lid] * (i + .15) / n for i in range(n)]
def sing_sway(t0, t1, a=4):
    n = max(1, int((t1 - t0) / BEAT))
    tl(f'tl.fromTo("#lean",{{attr:{{transform:"rotate({-a})"}}}},{{attr:{{transform:"rotate({a})"}},duration:{BEAT},yoyo:true,repeat:{n-1},ease:"sine.inOut",immediateRender:false}},{f(t0)}); tl.to("#lean",{{attr:{{transform:"rotate(0)"}},duration:.25}},{f(t0+n*BEAT)});')
def bsway(t0, t1, a=5):
    n = max(1, int((t1 - t0) / BEAT))
    tl(f'tl.fromTo("#bsiti",{{attr:{{transform:"rotate({a})"}}}},{{attr:{{transform:"rotate({-a})"}},duration:{BEAT},yoyo:true,repeat:{n-1},ease:"sine.inOut",immediateRender:false}},{f(t0)}); tl.to("#bsiti",{{attr:{{transform:"rotate(0)"}},duration:.25}},{f(t0+n*BEAT)});')
def num(k, t, hold=1.0):
    tl(f'tl.fromTo("#n{k}",{{opacity:1,attr:{{transform:"scale(.3)"}}}},{{opacity:1,attr:{{transform:"scale(1)"}},duration:.3,ease:"back.out(2.6)",immediateRender:false}},{f(t)});')
    tl(f'tl.to("#n{k}",{{opacity:0,attr:{{transform:"scale(.6)"}},duration:.2,ease:"power2.in"}},{f(t+hold)});')
def rattle(t, n=3):
    tl(f'tl.fromTo("#gater",{{x:0}},{{x:7,duration:.05,yoyo:true,repeat:{2*n-1},ease:"sine.inOut",immediateRender:false}},{f(t)}); tl.set("#gater",{{x:0}},{f(t+.1*n+.01)});')
    tl(f'tl.fromTo("#knk",{{opacity:0,scale:.4}},{{opacity:1,scale:1,transformOrigin:"50% 50%",duration:.15,immediateRender:false}},{f(t)}); tl.to("#knk",{{opacity:0,duration:.25}},{f(t+.1*n+.1)});')
GOPEN = lambda s: f"translate({GATE[0]},0) scale({s},1) translate({-GATE[0]},0)"
def henmove(t, p0, p1, d=.45, h=60, sel="#phf"):
    mid = ((p0[0] + p1[0]) / 2, min(p0[1], p1[1]) - h)
    tl(f'tl.fromTo("{sel}",{{attr:{{transform:"translate({p0[0]},{p0[1]}) scale({HS})"}}}},{{attr:{{transform:"translate({mid[0]:.0f},{mid[1]:.0f}) scale({HS})"}},duration:{d/2:.3f},ease:"power2.out",immediateRender:false}},{f(t)});')
    tl(f'tl.fromTo("{sel}",{{attr:{{transform:"translate({mid[0]:.0f},{mid[1]:.0f}) scale({HS})"}}}},{{attr:{{transform:"translate({p1[0]},{p1[1]}) scale({HS})"}},duration:{d/2:.3f},ease:"power2.in",immediateRender:false}},{f(t+d/2)});')
def hflap(t, n=3, p="hf"):
    tl(f'tl.fromTo("#{p}-w",{{rotation:0}},{{rotation:-34,svgOrigin:"0 -56",duration:.09,yoyo:true,repeat:{2*n-1},ease:"sine.inOut",immediateRender:false}},{f(t)});')
def hpeck(t, n=2, p="hf"):
    tl(f'tl.fromTo("#{p}-h",{{rotation:0}},{{rotation:-18,svgOrigin:"-10 -90",duration:.08,yoyo:true,repeat:{2*n-1},ease:"power2.in",immediateRender:false}},{f(t)});')
def hnod(t, p="hf"):
    tl(f'tl.fromTo("#{p}-h",{{y:0}},{{y:10,duration:.13,yoyo:true,repeat:1,immediateRender:false}},{f(t)});')
def hhappy(t0, t1, p="hf"):
    tl(f'tl.set("#{p}-eyes",{{opacity:0}},{f(t0)}); tl.set("#{p}-happy",{{opacity:1}},{f(t0)}); tl.set("#{p}-eyes",{{opacity:1}},{f(t1)}); tl.set("#{p}-happy",{{opacity:0}},{f(t1)});')
def hbeak(t0, t1, p="hf"):
    tl(f'tl.set("#{p}-beako",{{opacity:1}},{f(t0)}); tl.set("#{p}-beakc",{{opacity:0}},{f(t0)}); tl.set("#{p}-beako",{{opacity:0}},{f(t1)}); tl.set("#{p}-beakc",{{opacity:1}},{f(t1)});')
def stick_to(k, t, p0, p1, d=.35, lift=60):
    mid = ((p0[0] + p1[0]) / 2, min(p0[1], p1[1]) - lift)
    tr = lambda p: f"translate({p[0]:.0f},{p[1]:.0f}) rotate({p[2]:.0f})"
    tl(f'tl.fromTo("#st{k}",{{attr:{{transform:"{tr(p0)}"}}}},{{attr:{{transform:"{tr((mid[0], mid[1], (p0[2]+p1[2])/2))}"}},duration:{d/2:.3f},ease:"power2.out",immediateRender:false}},{f(t)});')
    tl(f'tl.fromTo("#st{k}",{{attr:{{transform:"{tr((mid[0], mid[1], (p0[2]+p1[2])/2))}"}}}},{{attr:{{transform:"{tr(p1)}"}},duration:{d/2:.3f},ease:"power2.in",immediateRender:false}},{f(t+d/2)});')
def bunny_to(t, dx, dy, d=.3):
    tl(f'tl.to("#dbunny",{{attr:{{transform:"translate({dx/BS:.0f},{dy/BS:.0f})"}},duration:{d},ease:"power3.inOut"}},{f(t)});')
    tl(f'tl.fromTo("#streak",{{opacity:0}},{{opacity:.85,duration:{d/2:.2f},yoyo:true,repeat:1,immediateRender:false}},{f(t)});')

def build():
    tl('gsap.set(".word",{opacity:0,scale:.3}); gsap.set(".spk",{opacity:0}); gsap.set(".pill",{opacity:0}); gsap.set("#pills",{opacity:0}); gsap.set(".cn",{opacity:0,scale:.3}); gsap.set("#cnt",{opacity:0});')
    tl('gsap.set("#g-trunk",{svgOrigin:"0 -352",rotation:-30}); gsap.set("#g-ear",{svgOrigin:"-90 -380"}); gsap.set("#g-ear2",{svgOrigin:"90 -380"});')
    tl('gsap.set("#b-earL",{svgOrigin:"-40 -300"}); gsap.set("#b-earR",{svgOrigin:"44 -300"}); gsap.set("#cam",{transformOrigin:"0px 0px"});')
    tl('gsap.set("#m-hat",{opacity:0}); gsap.set("#b-stars",{opacity:0}); gsap.set("#fstr",{opacity:0});')
    nb = int(DUR / BEAT)
    tl(f'tl.to("#g-body",{{scaleY:.955,scaleX:1.022,svgOrigin:"0 0",duration:{BEAT/2},yoyo:true,repeat:{nb*2-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#g-head",{{y:8,rotation:2,svgOrigin:"0 -240",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.1);')
    tl(f'tl.to("#m-wing",{{rotation:-6,svgOrigin:"-24 -140",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#mbob",{{y:-8,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.2);')
    tl(f'tl.to("#b-head",{{rotation:3,svgOrigin:"0 -150",duration:{BEAT},yoyo:true,repeat:{nb-3},ease:"sine.inOut"}},0.15);')
    tl(f'tl.to("#sunr",{{rotation:30,svgOrigin:"0 0",duration:{DUR},ease:"none"}},0);')
    tl(f'tl.fromTo("#cl0",{{x:0}},{{x:60,duration:{DUR},ease:"none"}},0);')
    tl(f'tl.fromTo("#tulsi",{{rotation:-2}},{{rotation:2,transformOrigin:"50% 100%",duration:1.4,yoyo:true,repeat:{int(DUR/1.4)},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#hfbob",{{y:-4,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.05);')

    # ===== HOOK: the gate rattles (frame 1), Golu startled mid-hop, Mithu speaks at once
    tl('gsap.set("#gwrap .pup",{x:13,y:-10}); gsap.set(".bpup",{x:12,y:-6}); gsap.set(".mpup",{x:5,y:2});')
    tl('gsap.set("#wKnock",{opacity:1,scale:.92}); tl.to("#wKnock",{scale:1,duration:.3,ease:"back.out(3)"},0.02);')
    tl('gsap.set("#knk",{opacity:1}); gsap.set("#gater",{x:6}); gsap.set("#rgolu",{y:-40}); gsap.set("#g-ear",{rotation:16}); gsap.set("#g-ear2",{rotation:-16});')
    tl('tl.fromTo("#gater",{x:6},{x:-6,duration:.05,yoyo:true,repeat:7,ease:"sine.inOut",immediateRender:false},0.001); tl.set("#gater",{x:0},0.41);')
    tl('tl.to("#knk",{opacity:0,duration:.25},0.5); tl.fromTo("#rgolu",{y:-40},{y:0,duration:.3,ease:"power2.in",immediateRender:false},0.001);')
    tl('tl.fromTo("#gsq",{scaleY:1},{scaleY:.9,scaleX:1.06,svgOrigin:"0 0",duration:.09,yoyo:true,repeat:1,immediateRender:false},0.3);')
    ears(.32, 0, .35)
    mtalk("h1"); mlook(5, .1, 2)
    rattle(CUE["h1"] + D["h1"] * .55, 2)
    word_out("wKnock", END("h1") + .05)
    card("wWho", CUE["g1"], END("g1") + .2); look(13, CUE["g1"], -4); trunk(-50, CUE["g1"], .3)
    tl(f'tl.to("#lean",{{attr:{{transform:"rotate(4)"}},duration:.3,ease:"power2.out"}},{f(CUE["g1"])}); tl.to("#lean",{{attr:{{transform:"rotate(0)"}},duration:.3}},{f(END("g1")+.1)});')
    # g2: looks down at the shoes, happy
    look(10, CUE["g2"], 11); trunk(-20, CUE["g2"], .3, "power2.out"); happy(CUE["g2"] + D["g2"] * .55, END("g2") + .1)
    card("wSing", CUE["g2"] + D["g2"] * .45, END("g2") + .2)
    for k in range(2): bounce(f"#shw{k}", CUE["g2"] + .1 + k * .12, 1.15, "50% 100%")
    trunk(-30, END("g2"), .3, "sine.inOut")
    # ===== HINDI VERSE
    sing_sway(CUE["v1"], END("v5"), 3); bsway(CUE["v1"], CUE["b1"] - .3, 4)
    # v1: shoes hop onto his feet on एक / दो, buckles sparkle on पहनो
    card("wV1", CUE["v1"], END("v1") + .1)
    o1 = onsets("v1", 3)
    feet = [(GX - 66 * GS, GY + 6), (GX + 66 * GS, GY + 6)]
    for k in range(2):
        t = CUE["v1"] + D["v1"] * (.04 + .22 * k); num(k + 1, t, 1.3 + (.2 if k == 0 else 0))
        p0, p1 = SHOE0[k], feet[k]; mid = ((p0[0] + p1[0]) / 2, min(p0[1], p1[1]) - 120)
        tl(f'tl.fromTo("#sh{k}",{{attr:{{transform:"translate({p0[0]},{p0[1]}) scale(.74)"}}}},{{attr:{{transform:"translate({mid[0]:.0f},{mid[1]:.0f}) scale(.74)"}},duration:.18,ease:"power2.out",immediateRender:false}},{f(t+.05)});')
        tl(f'tl.fromTo("#sh{k}",{{attr:{{transform:"translate({mid[0]:.0f},{mid[1]:.0f}) scale(.74)"}}}},{{attr:{{transform:"translate({p1[0]:.0f},{p1[1]:.0f}) scale(.74)"}},duration:.18,ease:"power2.in",immediateRender:false}},{f(t+.23)});')
        tl(f'tl.set("#sh{k}",{{opacity:0}},{f(t+.42)});')
    t2 = CUE["v1"] + D["v1"] * .26 + .42
    tl(f'tl.set("#shL",{{opacity:1}},{f(CUE["v1"] + D["v1"] * .04 + .42)});')   # left shoe visible first
    tl(f'tl.set("#shR",{{opacity:1}},{f(t2)});')
    tb = CUE["v1"] + D["v1"] * .72
    sparkle_at(0, tb); tl(f'tl.fromTo("#gsq",{{scaleY:1}},{{scaleY:.93,scaleX:1.04,svgOrigin:"0 0",duration:.12,yoyo:true,repeat:1,immediateRender:false}},{f(tb)});')
    look(4, CUE["v1"], 11); look(13, END("v1"), -6); happy(tb, tb + .6)
    # v2: 3, 4 + the gate rattles again on ठक-ठक; Golu leans to peek (stays in place)
    card("wV2", CUE["v2"], END("m2") + .1)
    for k in range(2): num(3 + k, CUE["v2"] + D["v2"] * (.03 + .2 * k), 1.2)
    rattle(CUE["v2"] + D["v2"] * .45, 3); look(13, CUE["v2"] + D["v2"] * .4, -6)
    mtalk("m2"); rattle(CUE["m2"] + .05, 2); rattle(CUE["m2"] + D["m2"] * .55, 2)
    # v3: 5, 6 — the sticks glow/bounce
    card("wV3", CUE["v3"], END("v3") + .15)
    for k in range(2): num(5 + k, CUE["v3"] + D["v3"] * (.03 + .2 * k), 1.2)
    for k in range(4): bounce(f"#stb{k}", CUE["v3"] + D["v3"] * .62 + k * .08, 1.18)
    look(-13, CUE["v3"] + D["v3"] * .5, 11); trunk(-8, CUE["v3"] + D["v3"] * .55, .3, "power2.out"); trunk(-30, END("v3") + .2, .3, "sine.inOut")
    # ===== PATIENCE: Bunny taps twice, paw up, waits for two nods
    ft = T["taps"]
    for j in range(2):
        tl(f'tl.fromTo("#b-foot",{{rotation:0}},{{rotation:-14,svgOrigin:"10 -8",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(ft+j*.2)});')
    barm("R", -112, CUE["b1"], .25); blook(12, CUE["b1"], -4)
    tl(f'tl.to("#b-armR",{{rotation:-124,svgOrigin:"60 -148",duration:.14,yoyo:true,repeat:3,ease:"sine.inOut"}},{f(CUE["b1"]+.3)});')
    card("wTurn", CUE["b1"], END("b1") + .35); look(-13, CUE["b1"], 2)
    g3 = CUE["g3"]
    card("wYes", g3, END("g3") + .1); g_nod(g3 - .5); g_nod(g3 - .15); barm("R", 0, g3 + .3, .25, "power2.inOut"); happy(g3, END("g3"))
    # Bunny zips down to the sticks, gathers them LOW in both paws, zips back to her पीढ़ा
    zp, bk = T["zip"], T["back"]
    SPOT = (-14, 128)                          # world offset from her पीढ़ा spot to the ground among the sticks
    bunny_to(zp, *SPOT, .28)
    barm("L", 40, zp + .3, .2); barm("R", -40, zp + .32, .2); blook(-6, zp + .3, 8)
    hand = (BUN[0] + SPOT[0], BUN[1] + SPOT[1] - 74 * BS)
    for k in range(4):
        t = zp + .35 + k * .22
        x, y, r = STK0[k]
        stick_to(k, t, (x, y, r), (hand[0], hand[1] + 12 * k * BS, 0), .2, 40)
        tl(f'tl.set("#st{k}",{{opacity:0}},{f(t+.2)}); tl.set("#bs{k}",{{opacity:1}},{f(t+.2)});')
        tl(f'tl.fromTo("#bsq",{{attr:{{transform:"scale(1,1)"}}}},{{attr:{{transform:"scale(1.04,.94)"}},duration:.07,yoyo:true,repeat:1,immediateRender:false}},{f(t+.2)});')
    bunny_to(bk - .3, 0, 0, .3); barm("L", 0, bk + .6, .3, "power2.inOut"); barm("R", 0, bk + .62, .3, "power2.inOut")
    # v4: 7, 8 — she lays the sticks straight, side by side (each from her paws to the row)
    card("wV4", CUE["v4"], END("v4") + .1)
    for k in range(2): num(7 + k, CUE["v4"] + D["v4"] * (.03 + .2 * k), 1.2)
    hand0 = (BUN[0], BUN[1] - 74 * BS)
    for k in range(4):
        t = CUE["v4"] + D["v4"] * .45 + k * .2
        tl(f'tl.set("#bs{k}",{{opacity:0}},{f(t)}); tl.set("#st{k}",{{opacity:1}},{f(t)});')
        stick_to(k, t, (hand0[0], hand0[1] + 12 * k * BS, 0), ROW[k], .28, 30)
        tl(f'tl.fromTo("#bsiti",{{attr:{{transform:"rotate(0)"}}}},{{attr:{{transform:"rotate(-7)"}},duration:.1,yoyo:true,repeat:1,immediateRender:false}},{f(t)});')
    blook(-4, CUE["v4"] + D["v4"] * .4, 8); look(-13, CUE["v4"], 11)
    word_in("wShab", T["shab"]); word_out("wShab", CUE["v5"] - .1); bhappy(T["shab"], CUE["v5"] + .2); bunny_cheer(T["shab"], .55)
    # v5: 9, 10 — the gate swings open from the HEN's side; Aunty Hen hops out beside the row... at the gate, giggling
    card("wV5", CUE["v5"], END("v5") + .1)
    for k in range(2): num(9 + k, CUE["v5"] + D["v5"] * (.03 + .2 * k), 1.0)
    to = CUE["v5"] + D["v5"] * .42
    tl(f'tl.to("#gateo",{{attr:{{transform:"{GOPEN(.16)}"}},duration:.35,ease:"power2.out"}},{f(to)});')
    tl(f'tl.set("#phb",{{opacity:1}},0); tl.set("#phb",{{opacity:0}},{f(to+.36)}); tl.set("#phf",{{opacity:1}},{f(to+.36)});')
    henmove(to + .36, HEN_B, HEN, .45, 15)
    hflap(to + .36, 3); hbeak(to + .82, END("v5") + .2); hhappy(to + .82, END("v5") + .5)
    look(13, to, -2); blook(12, to, -6); mlook(5, to, 4)
    tl(f'tl.fromTo("#rgolu",{{y:0}},{{y:-20,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{f(to+.85)});')
    ears(to + .8, 16, .25); ears(END("v5") + .2, 0, .3)
    # ===== ENGLISH VERSE (kids) — every action replays, now we SEE who knocked
    for lid, wid in (("e1", "wE1"), ("e2", "wE2"), ("e3", "wE3"), ("e4", "wE4"), ("e5", "wE5")):
        card(wid, CUE[lid], END(lid) + .08)
    bsway(CUE["e1"], END("e5"), 5); look(4, CUE["e1"], 11)
    for k in range(2): num(1 + k, CUE["e1"] + D["e1"] * (.03 + .2 * k), .9)
    te = CUE["e1"] + D["e1"] * .6; sparkle_at(0, te)
    tl(f'tl.fromTo("#gsq",{{scaleY:1}},{{scaleY:.93,scaleX:1.04,svgOrigin:"0 0",duration:.12,yoyo:true,repeat:3,immediateRender:false}},{f(te)});')
    for k in range(2): num(3 + k, CUE["e2"] + D["e2"] * (.03 + .2 * k), .9)
    tp = CUE["e2"] + D["e2"] * .55
    hpeck(tp, 2); rattle(tp, 2); look(13, CUE["e2"], -2); happy(tp + .3, END("e2"))
    for k in range(2): num(5 + k, CUE["e3"] + D["e3"] * (.03 + .2 * k), .9)
    for k in range(4):
        tl(f'tl.fromTo("#stb{k}",{{y:0}},{{y:-26,duration:.13,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(CUE["e3"] + D["e3"] * .55 + k * .1)});')
    look(-13, CUE["e3"], 11)
    for k in range(2): num(7 + k, CUE["e4"] + D["e4"] * (.03 + .2 * k), .9)
    for k in range(4): sway(f"#stb{k}", CUE["e4"] + D["e4"] * .5 + k * .05, 2, 5, .1, "50% 50%")
    for k in range(2): num(9 + k, CUE["e5"] + D["e5"] * (.03 + .2 * k), .9)
    hflap(CUE["e5"] + D["e5"] * .45, 4); hhappy(CUE["e5"] + D["e5"] * .45, END("e5") + .2); look(13, CUE["e5"], -2)
    # ===== PAYOFF: "it was you?" — two nods + cluck; she flaps, the streamer floats high onto Mithu's head = hat #56
    card("wYou", CUE["g4"], END("g4") + .25); look(13, CUE["g4"], -4); trunk(-52, CUE["g4"], .3)
    happy(END("g4") - .2, END("g4") + .6); trunk(-30, END("g4") + .3, .3, "sine.inOut")
    nd = T["nods"]; hnod(nd); hnod(nd + .32); hbeak(nd + .05, nd + .55); hhappy(nd, nd + .7)
    st, ht = T["str"], T["hat"]
    hflap(st, 3)
    p0 = (HEN[0] - 96 * HS, HEN[1] - 112 * HS); p1 = (MI[0] + 14 * MS, MI[1] - 262 * MS)
    tl(f'tl.set("#hf-str",{{opacity:0}},{f(st+.12)}); tl.set("#fstr",{{opacity:1}},{f(st+.12)});')
    mid = (600, 960)
    tl(f'tl.fromTo("#fstr",{{attr:{{transform:"translate({p0[0]:.0f},{p0[1]:.0f}) rotate(0) scale(.57)"}}}},{{attr:{{transform:"translate({mid[0]},{mid[1]}) rotate(-20) scale(.75)"}},duration:{(ht-st-.12)/2:.3f},ease:"power2.out",immediateRender:false}},{f(st+.12)});')
    tl(f'tl.fromTo("#fstr",{{attr:{{transform:"translate({mid[0]},{mid[1]}) rotate(-20) scale(.75)"}}}},{{attr:{{transform:"translate({p1[0]:.1f},{p1[1]:.1f}) rotate(-8) scale({1.25*MS:.3f})"}},duration:{(ht-st-.12)/2:.3f},ease:"power2.in",immediateRender:false}},{f(st+.12+(ht-st-.12)/2)});')
    tl(f'tl.set("#fstr",{{opacity:0}},{f(ht+.02)}); tl.set("#m-hat",{{opacity:1}},{f(ht+.02)});')
    tl(f'tl.fromTo("#m-all",{{scaleY:1}},{{scaleY:.88,svgOrigin:"0 0",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(ht+.02)});')
    sparkle_at(1, ht); look(-6, st + .3, -16); look(-13, ht, -14); mlook(3, st + .3, 2); blook(6, st + .3, -8)
    mtalk("m4"); card("wHat", CUE["m4"], END("m4") + .12); mlook(4, CUE["m4"], 4)
    tl(f'tl.to("#mbody",{{scale:1.06,svgOrigin:"0 -100",duration:.25,yoyo:true,repeat:1,ease:"sine.inOut"}},{f(CUE["m4"])});')
    happy(CUE["m4"] + .3, END("m4")); bhappy(CUE["m4"] + .2, END("m4") + .2)
    # ===== VIEWER: now you count — numerals 1..10 pop one per beat
    card("wCount", CUE["x1"], T["pause"] - .05); look(0, CUE["x1"], 4)
    pz = T["pause"]
    tl(f'tl.set("#cnt",{{opacity:1}},{f(pz)}); tl.to("#cnt",{{opacity:0,duration:.2}},{f(CUE["x2"]-.2)});')
    for k in range(1, 11):
        t = pz + (k - 1) * .5
        tl(f'tl.fromTo("#c{k}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.28,ease:"back.out(2.4)",immediateRender:false}},{f(t)});')
        if k % 2 == 0: g_nod(t)
        else: tl(f'tl.fromTo("#m-all",{{scaleY:1}},{{scaleY:.9,svgOrigin:"0 0",duration:.1,yoyo:true,repeat:1,immediateRender:false}},{f(t)});')
    tl(f'tl.fromTo("#rgolu",{{scale:1}},{{scale:1.04,svgOrigin:"0 0",duration:.3,ease:"power2.out",immediateRender:false}},{f(pz)}); tl.to("#rgolu",{{scale:1,svgOrigin:"0 0",duration:.3,ease:"power2.inOut"}},{f(CUE["x2"]-.1)});')
    happy(pz + 4.6, CUE["x2"])
    # bye
    by = CUE["x2"]
    word_in("wBye", by); word_out("wBye", DUR - .8)
    happy(by + .05, END("x3")); garm("R", -85, by + .1, .2); tl(f'tl.to("#g-armR",{{rotation:-65,svgOrigin:"128 -226",duration:.16,yoyo:true,repeat:5}},{f(by+.3)});')
    garm("R", 0, by + 1.4, .25, "power2.inOut")
    barm("R", -110, by + .15, .2); tl(f'tl.to("#b-armR",{{rotation:-95,svgOrigin:"60 -148",duration:.15,yoyo:true,repeat:3}},{f(by+.35)});'); barm("R", 0, by + 1.1, .3, "power2.inOut")
    bhappy(CUE["x3"], END("x3")); hflap(CUE["x3"], 2)
    # ===== LOOP (last ~0.6 s): magic sparkle reset — streamer back in the hen's beak, sticks + shoes back, hen behind the gate, gate shut
    lp = DUR - .78
    sparkle_at(2, lp)
    tl(f'tl.to("#m-hat",{{opacity:0,duration:.2}},{f(lp)}); tl.set("#hf-str",{{opacity:1}},{f(lp+.1)});')
    henmove(lp, HEN, HEN_B, .32, 50)
    tl(f'tl.set("#phf",{{opacity:0}},{f(lp+.33)}); tl.set("#phb",{{opacity:1}},{f(lp+.33)});')
    tl(f'tl.to("#gateo",{{attr:{{transform:"{GOPEN(1)}"}},duration:.18,ease:"power2.in"}},{f(lp+.34)});')
    for k in range(4): stick_to(k, lp + k * .03, ROW[k], STK0[k], .28, 40)
    tl(f'tl.set("#shL",{{opacity:0}},{f(lp+.05)}); tl.set("#shR",{{opacity:0}},{f(lp+.05)}); tl.set("#sh0",{{opacity:1}},{f(lp+.05)}); tl.set("#sh1",{{opacity:1}},{f(lp+.05)});')
    for k in range(2):
        p0, p1 = feet[k], SHOE0[k]; mid = ((p0[0] + p1[0]) / 2, min(p0[1], p1[1]) - 80)
        tl(f'tl.fromTo("#sh{k}",{{attr:{{transform:"translate({p0[0]:.0f},{p0[1]:.0f}) scale(.74)"}}}},{{attr:{{transform:"translate({mid[0]:.0f},{mid[1]:.0f}) scale(.74)"}},duration:.13,ease:"power2.out",immediateRender:false}},{f(lp+.05)});')
        tl(f'tl.fromTo("#sh{k}",{{attr:{{transform:"translate({mid[0]:.0f},{mid[1]:.0f}) scale(.74)"}}}},{{attr:{{transform:"translate({p1[0]},{p1[1]}) scale(.74)"}},duration:.13,ease:"power2.in",immediateRender:false}},{f(lp+.18)});')
    look(13, lp, -10); blook(12, lp, -6); mlook(5, lp, 2); trunk(-30, lp, .3, "power2.inOut")
    tl(f'tl.fromTo("#gater",{{x:0}},{{x:6,duration:.05,yoyo:true,repeat:2,immediateRender:false}},{f(DUR-.2)}); tl.set("#gater",{{x:6}},{f(DUR-.03)});')
    tl(f'tl.fromTo("#knk",{{opacity:0}},{{opacity:1,duration:.1,immediateRender:false}},{f(DUR-.2)});')
    tl(f'tl.to("#g-ear",{{rotation:16,duration:.15}},{f(DUR-.18)}); tl.to("#g-ear2",{{rotation:-16,duration:.15}},{f(DUR-.16)}); tl.to("#rgolu",{{y:-40,duration:.16,ease:"power2.out"}},{f(DUR-.18)});')
    word_in("wKnock", DUR - .45)
    t = 3.4
    while t < DUR - 1:
        tl(f'tl.to("#gwrap .pup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t)});')
        tl(f'tl.to(".mpup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t+1.9)});')
        tl(f'tl.to(".bpup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t+1.3)});')
        t += 3.2
    for tt in [x * 3.6 + 1.7 for x in range(int(DUR / 3.6))]:
        if not any(a - .3 < tt < b + .3 for a, b in [(CUE["v5"] + D["v5"] * .42, END("v5") + .5), (T["nods"], T["nods"] + .8), (CUE["e5"], END("e5") + .3)]):
            tl(f'tl.fromTo("#hf-eyes",{{scaleY:1}},{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1,immediateRender:false}},{f(tt)});')
    def lipsync(levels, mouth, rest, origin, scales):
        Lv = list(levels)
        for i in range(1, len(Lv) - 1):
            if Lv[i] and not Lv[i-1] and not Lv[i+1]: Lv[i] = 0
        prev = 0
        for i, vv in enumerate(Lv):
            tt = round(i / lips["fps"], 3)
            if vv == prev: continue
            if vv == 0: tl(f'tl.set("{mouth}",{{opacity:0}},{tt});tl.set("{rest}",{{opacity:1}},{tt});')
            else: tl(f'tl.set("{mouth}",{{opacity:1,scaleY:{scales[vv]},svgOrigin:"{origin}"}},{tt});tl.set("{rest}",{{opacity:0}},{tt});')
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

def html():
    build()
    mithu = f'<g filter="url(#f3d)"><g transform="translate({MI[0]},{MI[1]}) scale({MS})"><g id="mbob"><g id="mbody">{MITHU}</g></g></g></g>'
    golu = (f'<ellipse cx="{GX}" cy="{GY+8}" rx="150" ry="20" fill="#4a5a3a" opacity=".25"/>'
            f'<g id="pgolu" transform="translate({GX},{GY}) scale({GS})"><g id="rgolu"><g id="lean" transform="rotate(0)"><g id="gsq"><g id="gwrap" filter="url(#f3d)">{GOLU}</g></g></g></g></g>')
    bunny = (f'<g id="pbunny" transform="translate({BUN[0]},{BUN[1]}) scale({BS})"><g id="dbunny" transform="translate(0,0)"><g id="rbunny"><g id="bsiti" transform="rotate(0)"><g id="bsq" transform="scale(1,1)">'
             f'<g filter="url(#f3d)">{BUNNY}</g>{BSTK}</g></g></g>'
             '<g id="streak" opacity="0"><path d="M120,-160 h220 M140,-110 h180 M130,-60 h200" stroke="#fff" stroke-width="16" stroke-linecap="round" opacity=".8"/></g></g></g>')
    henb = f'<g id="phb" transform="translate({HEN_B[0]},{HEN_B[1]}) scale({HS})"><g filter="url(#f3d)">{hen_svg("hb")}</g></g>'
    henf = f'<g id="phf" opacity="0" transform="translate({HEN[0]},{HEN[1]}) scale({HS})"><g id="hfbob"><g filter="url(#f3d)">{hen_svg("hf")}</g></g></g>'
    gate = f'<g id="gateo" transform="{GOPEN(1)}"><g id="gater">{gate_leaf()}</g></g>'
    knock = ('<g transform="translate(676,1420)"><g id="knk" opacity="0">'
             '<path d="M0,-30 l-34,-14 M-4,0 l-40,0 M0,30 l-34,14" stroke="#ff7043" stroke-width="9" stroke-linecap="round"/></g></g>')
    sticks = "".join(f'<g id="st{k}" transform="translate({x},{y}) rotate({r})"><g id="stb{k}">{stick_svg(150)}</g></g>' for k, (x, y, r) in enumerate(STK0))
    shoes = "".join(f'<g id="sh{k}" transform="translate({x},{y}) scale(.74)"><g id="shw{k}">{shoe_svg(0, 0, 1.0)}</g></g>' for k, (x, y) in enumerate(SHOE0))
    svg = f'''<svg id="world" viewBox="0 0 1080 1920" width="1080" height="1920" xmlns="http://www.w3.org/2000/svg">
<defs>{defs}<filter id="fblurH" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="5"/></filter></defs>
<g transform="translate({-X0*Z:.1f},{-Y0*Z:.1f}) scale({Z})">
{yard()}
{henb}
{fence_back()}
{gate}
{knock}
{mithu}
{pidha(BUN[0], BUN[1] + 6, 160)}
<g id="strow">{sticks}</g>
{bunny}
{golu}
{shoes}
{henf}
<g id="fstr" opacity="0" transform="translate(0,0)">{streamer_svg(1.0)}</g>
{"".join(numb(k) for k in range(1, 11))}
<rect id="warm" x="0" y="0" width="1200" height="2400" fill="#ffb86b" opacity=".07" style="mix-blend-mode:screen"/>
{sparkle("sp0", GX + 30, GY - 30, .9)}
{sparkle("sp1", MI[0] + 12 * MS, MI[1] - 230 * MS, .9)}
{sparkle("sp2", 540, 1500, 1.3)}
</g>
</svg>'''
    css = """
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-latin-800-normal.woff2) format("woff2");font-weight:800}
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-devanagari-800-normal.woff2) format("woff2");font-weight:800;unicode-range:U+0900-097F,U+1CD0-1CF9,U+200C-200D,U+20A8,U+20B9,U+25CC,U+A830-A839,U+A8E0-A8FF}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#cfe8f8}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Baloo2,sans-serif}
#cam{position:absolute;inset:0}
#punch{position:absolute;inset:0;transform-origin:50% 60%}
#world{position:absolute;inset:0}
#ovl{position:absolute;inset:0}
.word{position:absolute;left:120px;width:780px;top:384px;text-align:center;line-height:1.08;white-space:nowrap}
.word .card{display:inline-block;background:rgba(255,246,232,.9);border-radius:48px;padding:8px 36px 14px}
.word .hi{font-size:96px;font-weight:800;-webkit-text-stroke:16px #fff;paint-order:stroke fill;text-shadow:0 10px 0 rgba(20,20,60,.22)}
.word .en{font-size:60px;font-weight:800;-webkit-text-stroke:14px #fff;paint-order:stroke fill;margin-top:4px;text-shadow:0 8px 0 rgba(20,20,60,.22)}
.word.sm .hi{font-size:70px}
.word.sm .en{font-size:62px;margin-top:0}
.badge{position:absolute;top:296px;left:120px;padding:10px 24px;border-radius:40px;background:rgba(255,255,255,.94);color:#1565c0;font-size:34px;font-weight:800;box-shadow:0 6px 0 rgba(20,20,60,.2)}
.pills{position:absolute;left:120px;width:780px;top:400px;display:flex;justify-content:center;gap:10px}
.pill{width:186px;background:rgba(255,255,255,.95);border-radius:36px;padding:6px 4px 10px;text-align:center;box-shadow:0 6px 0 rgba(20,20,60,.2)}
.pill .ph{font-size:58px;font-weight:800;line-height:1.1}
.pill .pe{font-size:42px;font-weight:800;color:#1565c0;line-height:1.05}
.cnt{position:absolute;left:150px;width:720px;top:400px;display:flex;flex-wrap:wrap;justify-content:center;gap:18px 22px}
.cn{width:118px;height:118px;border-radius:59px;border:8px solid #fff;color:#fff;font-size:70px;font-weight:800;line-height:100px;text-align:center;box-shadow:0 6px 0 rgba(20,20,60,.22)}
"""
    fit = """
function fitWords(){ document.querySelectorAll('.word .card > div, .pill > div').forEach(function(el){
  var lim = el.parentNode.classList.contains('pill') ? 172 : 720;
  if(!el.dataset.fs) el.dataset.fs = parseFloat(getComputedStyle(el).fontSize);
  var fs = +el.dataset.fs; el.style.fontSize = fs + 'px'; el.style.display='inline-block';
  while (el.offsetWidth > lim && fs > 30) { fs -= 2; el.style.fontSize = fs + 'px'; }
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
