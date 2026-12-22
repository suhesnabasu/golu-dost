"""Golu & Dost Ep 48 — गोलू की कहानियाँ #13: इंतज़ार | Waiting for Chunmun (patience story).
Ep28/33/37 LANE at WINTER DUSK (string-lights) + NEW low wooden GATE and picket fence with the lane behind it.
Bunny keeps zooming to the gate ("आ गया?") — only a leaf / a breeze; Mithu "अभी नहीं! / Not yet!" ×2. She slumps; Golu names it
(इंतज़ार मुश्किल है), they PLAY while they wait: count 5 string-light bulbs, then Bunny helps stand Golu's Ep44 drawing at the gate as a
welcome card. Mummy's arm brings Nani's open cloth bundle — Chunmun pops out, a knitted MITTEN-STRING from Nani flips onto Mithu (hat #41).
Lesson, viewer question + pause, bye; Chunmun dips back into the bundle, the arm lowers it out, Bunny zooms back to the gate = frame 1.
usage: python3 gen_episode.py <project dir>"""
import json, math, sys, os
PROJ = sys.argv[1]; BEAT = 0.5
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
T = json.load(open(f"{HERE}/timing.json")); DUR = T["DUR"]; D = T["D"]; ON = T["ON"]
CUE = dict((k, v) for k, v in T["CUES"])
lips = json.load(open(f"{PROJ}/assets/lips.json"))
END = lambda lid: CUE[lid] + D[lid]
def f(v): return f"{v:.3f}"

# ---- Golu v2 + Ep20 winter clothes (cap, sweater, sleeves, yellow mittens) — scarf + yellow knot
exec(open(f"{HERE}/golu_rig_ep20.py").read())
for k in ('id="g-cap" opacity="0"', 'id="g-sweat" opacity="0"'):
    assert k in GOLU; GOLU = GOLU.replace(k, k.replace(' opacity="0"', ''))
GOLU = GOLU.replace('class="sleeve" opacity="0"', 'class="sleeve"').replace('class="gmit" opacity="0"', 'class="gmit"')
F3D = tsrc[tsrc.index('<filter id="f3d"'):tsrc.index('</filter>') + len('</filter>')]
MITHU = open(f"{HERE}/mithu_src.txt").read()
BUNNY = open(f"{HERE}/bunny_v2.svg.txt").read()
import props22
MOUSE = props22.mouse()

def lg(id_, stops, x2=0, y2=1):
    return f'<linearGradient id="{id_}" x1="0" y1="0" x2="{x2}" y2="{y2}">' + "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops) + '</linearGradient>'

defs = ns["defs"] + F3D + props22.DEFS + "".join([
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
    rg("gHillW1", [(0, "#a99cd0"), (1, "#7d6fb0")], "40%", "20%", "80%"),
    rg("gHillW2", [(0, "#b7a3d0"), (1, "#8f79b8")], "60%", "20%", "80%"),
    rg("gWin", [(0, "#fff6e0"), (.6, "#ffe2b0"), (1, "#f6c27a")], "50%", "45%", "70%"),
    rg("gScarfT", [(0, "#ffb055"), (.55, "#ff8a1a"), (1, "#e8590c")], "40%", "30%", "80%"),
    rg("gCrown", [(0, "#fff7b8"), (.55, "#ffd23f"), (1, "#f0a000")], "40%", "25%", "85%"),
    rg("gGlowC", [(0, "#fff3a0"), (.45, "#ffd84acc"), (1, "#ffd84a00")], "50%", "50%", "50%"),
    rg("gMoon", [(0, "#fffbe8"), (.6, "#fff0b8"), (1, "#f5d77a")], "40%", "35%", "70%"),
    rg("gBulbG", [(0, "#ffffffee"), (.35, "#fff3a0aa"), (1, "#fff3a000")], "50%", "50%", "50%"),
    rg("gHandM", [(0, "#c3d2fb"), (.6, "#99aeea"), (1, "#7088d0")], "40%", "30%", "75%"),
    rg("gCloth", [(0, "#ff9a8a"), (.55, "#e2524a"), (1, "#a8302c")], "38%", "30%", "80%"),
    rg("gClothIn", [(0, "#7a2424"), (1, "#4a1414")], "50%", "40%", "70%"),
    rg("gMitR", [(0, "#ffb0c0"), (.5, "#f0566e"), (1, "#c22a48")], "36%", "28%", "80%"),
    rg("gLeaf", [(0, "#ffd08a"), (.6, "#e8913a"), (1, "#b8601e")], "40%", "30%", "80%"),
    lg("gArmM", [(0, "#a9b8f2"), (1, "#7d8fd8")]),
    lg("gSkyG", [(0, "#2d3f8e"), (.45, "#5b6fb8"), (.8, "#f2a89a"), (1, "#ffd6b0")]),
    lg("gHaze", [(0, "#ffd9c000"), (.5, "#ffd9c099"), (1, "#ffd9c000")]),
    lg("gGround", [(0, "#dcc5a2"), (1, "#bca07c")]),
    lg("gLane", [(0, "#efdcbc"), (1, "#e2c89e")]),
    lg("gWall", [(0, "#fff0d4"), (1, "#f0cfa0")]),
    lg("gRoof", [(0, "#e2735a"), (1, "#a8443a")]),
    lg("gWood", [(0, "#d99a5b"), (1, "#a8693a")]),
    lg("gPicket", [(0, "#f6d2a0"), (1, "#d49a62")], 1, 0),
    lg("gGateW", [(0, "#8fd0c8"), (1, "#4f9c96")], 1, 0),
    lg("gPaper", [(0, "#fffdf6"), (1, "#f4ead6")]),
])

# ---- layout (WORLD coords inside the zoomed world group; Ep37 lane, same zoom)
GX, GY, GS = 300, 1730, .74
CRATE = (560, 1650); BS = .5                 # Bunny on her crate (feet on the crate top)
GATEP = (800, 1726)                          # Bunny standing at the gate (ground, in front of it)
MI = (290, 1122); MS = .7
Z, X0, Y0 = 1.3, 125, 423
def SC(x, y): return (x - X0) * Z, (y - Y0) * Z
FENCE_Y = 1612                               # fence/gate base line (lane behind it)
GATE = (700, 905)
BND = (706, 1716)                            # Nani's bundle on the ground inside the gate
CARD_GATE = (790, 1528); HELPP = (684, 1726)                      # welcome card leaning on the gate
HAT_W = (MI[0] + 6 * MS, MI[1] - 268 * MS)  # Mithu's hat centre (world)
TRUNK_PIV = (0, -352); TIP_LOCAL = (82, 96)
def tip_world(rot, lift=30):
    a = math.radians(rot); vx, vy = TIP_LOCAL
    x = vx * math.cos(a) - vy * math.sin(a); y = vx * math.sin(a) + vy * math.cos(a)
    lx, ly = TRUNK_PIV[0] + x, TRUNK_PIV[1] + y
    return (GX + lx * GS + 46, GY + ly * GS - lift - 18)
HOOK = dict(tr=-52, al=60, ar=-70)
TIP = tip_world(HOOK["tr"])
CARD_TIP = (TIP[0] + 62, TIP[1] - 22)
SC_TIP, SC_GATE, SC_HUG = .62, .55, .34
LEAF0, LEAF1 = (948, 1548), (600, 1560)
BULBS = [(125 + 168 + i * 23, 60 + 1062 + i * 19.4 + 14) for i in range(2, 7)]

WORDS = [
    ("wHere", ["आ गया?"], ["Is he here?"], "#e65100"),
    ("wNot", ["अभी नहीं!"], ["Not yet!"], "#5c6bc0"),
    ("wComing", ["चुनमुन आएगा!"], ["Chunmun is coming!"], "#c2185b"),
    ("wWhen", ["कब?"], ["When?"], "#e65100"),
    ("wHard", ["इंतज़ार मुश्किल है"], ["Waiting is hard"], "#6a1fc2"),
    ("wPlay", ["इंतज़ार में खेलो"], ["Play while you wait"], "#2e7d32"),
    ("wCard", ["स्वागत कार्ड"], ["Welcome card"], "#c2185b"),
    ("wTog", ["साथ-साथ!"], ["Together!"], "#00788a"),
    ("wArr", ["आ गया!"], ["He's here!"], "#e65100"),
    ("wWel", ["स्वागत है!"], ["Welcome back!"], "#c2185b"),
    ("wCosy", ["गरम-गरम!"], ["Cosy!"], "#e65100"),
    ("wThx", ["धन्यवाद, नानी!"], ["Thank you, Nani!"], "#2e7d32"),
    ("wMoral", ["इंतज़ार में खेलो!"], ["Play while you wait!"], "#2e7d32"),
    ("wYou", ["तुम किसका इंतज़ार", "करते हो?"], ["Who do you wait for?"], "#6a1fc2"),
    ("wBye", ["कल फिर मिलेंगे!"], ["See you tomorrow!"], "#6a1fc2"),
]
NUMS = [("1", "एक", "One"), ("2", "दो", "Two"), ("3", "तीन", "Three"), ("4", "चार", "Four"), ("5", "पाँच", "Five")]
def overlays():
    w = '<div class="badge">गोलू की कहानियाँ #13 · Golu\'s Stories</div>'
    for i, his, ens, hc in WORDS:
        sm = " sm" if len(his) > 1 else ""
        w += (f'<div class="word{sm}" id="{i}"><div class="card">' + "".join(f'<div class="hi" style="color:{hc}">{h}</div>' for h in his)
              + "".join(f'<div class="en" style="color:#1565c0">{e}</div>' for e in ens) + '</div></div>')
    for k, (d, h, e) in enumerate(NUMS):
        w += f'<div class="num" id="n{k}" style="left:{334 + k * 136}px"><div class="d">{d}</div><div class="h">{h}</div><div class="e">{e}</div></div>'
    return w

# ---------------- Bunny (Ep33 crown + Ep37 rest wrapper + brows) ----------------
def crown_svg(w=1.0):
    pts = "M-56,0 L-58,-34 L-44,-16 L-28,-50 L-14,-18 L0,-56 L14,-18 L28,-50 L44,-16 L58,-34 L56,0Z"
    return (f'<g transform="scale({w})"><path d="{pts}" fill="url(#gCrown)" stroke="#f0a000" stroke-width="5" stroke-linejoin="round"/>'
            '<rect x="-58" y="-16" width="116" height="18" rx="6" fill="#ffc21c"/>'
            '<circle cx="-30" cy="-7" r="5" fill="#ff5a8a"/><circle cx="0" cy="-7" r="5" fill="#3fa9f5"/><circle cx="30" cy="-7" r="5" fill="#4cc36a"/>'
            '<circle cx="-28" cy="-50" r="5" fill="#ff5a8a"/><circle cx="0" cy="-57" r="6" fill="#3fa9f5"/><circle cx="28" cy="-50" r="5" fill="#ff5a8a"/>'
            '<path d="M-44,-28 l10,-14" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".7"/></g>')
BUNNY = BUNNY.replace('<ellipse cx="-34" cy="-290"', f'<g id="b-crown" transform="translate(0,-318) rotate(-6)">{crown_svg(1.05)}</g><ellipse cx="-34" cy="-290"', 1)
i0 = BUNNY.index('<path id="b-sad"'); i1 = BUNNY.index('/>', BUNNY.index('id="b-smile"')) + 2
BUNNY = BUNNY[:i0] + '<g id="b-rest">' + BUNNY[i0:i1] + '</g>' + BUNNY[i1:]
BUNNY = BUNNY.replace('<g id="b-happy"', '<g id="b-brow" opacity="0"><path d="M-70,-300 q20,-2 40,14 M70,-300 q-20,-2 -40,14" stroke="#3a2a55" stroke-width="8" fill="none" stroke-linecap="round"/></g><g id="b-happy"', 1)
assert 'id="b-brow"' in BUNNY and 'id="b-rest"' in BUNNY and 'id="b-crown"' in BUNNY

# ---------------- NEW props ----------------
def mittens_svg(w=1.0):
    """Nani's knitted MITTEN-STRING: two red mittens (thumbs on opposite sides, cream cuffs) on a cream string; origin = string apex."""
    def mit(x, side):
        th = -1 if side < 0 else 1
        return (f'<g transform="translate({x},38)"><ellipse cx="{12*th}" cy="-2" rx="9" ry="12" fill="url(#gMitR)" transform="rotate({30*th} {12*th} -2)"/>'
                f'<ellipse cx="0" cy="6" rx="17" ry="21" fill="url(#gMitR)"/>'
                + "".join(f'<path d="M{-10+k*7},-4 l3,6 3,-6" stroke="#ffd0da" stroke-width="2.5" fill="none" opacity=".8"/>' for k in range(3)) +
                f'<rect x="-17" y="-24" width="34" height="12" rx="5" fill="url(#gCuff)"/><ellipse cx="-6" cy="2" rx="5" ry="8" fill="#fff" opacity=".35"/></g>')
    return (f'<g transform="scale({w})"><path d="M-48,16 Q-40,-14 0,-16 Q40,-14 48,16" stroke="#fff6e4" stroke-width="7" fill="none" stroke-linecap="round"/>'
            f'<path d="M-48,16 Q-40,-14 0,-16 Q40,-14 48,16" stroke="#e8cfae" stroke-width="2" fill="none" stroke-dasharray="3 5"/>'
            f'{mit(-48, -1)}{mit(48, 1)}</g>')
HAT = f'<g id="m-hat"><g transform="translate(6,-268) scale(1.3)">{mittens_svg(1.0)}</g></g>'
MITHU = MITHU.replace('<g id="m-beak">', HAT + '<g id="m-beak">', 1)
assert MITHU.count('id="m-hat"') == 1

def card_svg():
    """Golu's Ep44 drawing as the welcome card: Golu + Chunmun + heart + Bunny's yellow star sticker; crayon banner on top. origin = centre."""
    return ('<g><rect x="-104" y="-80" width="208" height="160" rx="10" fill="url(#gPaper)"/>'
            '<rect x="-104" y="-80" width="208" height="160" rx="10" fill="none" stroke="#e8d6b4" stroke-width="4"/>'
            '<path d="M-80,-56 q20,-12 40,0 t40,0 t40,0 t40,0" stroke="#ff6f9f" stroke-width="7" fill="none" stroke-linecap="round"/>'
            # crayon Golu (blue head, ears, trunk)
            '<circle cx="-46" cy="14" r="30" fill="#8fb0f0"/><circle cx="-76" cy="6" r="16" fill="#8fb0f0"/><circle cx="-16" cy="6" r="16" fill="#8fb0f0"/>'
            '<path d="M-46,22 q-2,22 12,26" stroke="#8fb0f0" stroke-width="10" fill="none" stroke-linecap="round"/>'
            '<circle cx="-54" cy="8" r="4" fill="#2a2a55"/><circle cx="-38" cy="8" r="4" fill="#2a2a55"/><path d="M-62,40 h32" stroke="#ff8a1a" stroke-width="7" stroke-linecap="round"/>'
            # crayon Chunmun
            '<circle cx="50" cy="28" r="20" fill="#c3b3e3"/><circle cx="36" cy="8" r="11" fill="#c3b3e3"/><circle cx="64" cy="8" r="11" fill="#c3b3e3"/>'
            '<circle cx="44" cy="26" r="3" fill="#2a2a55"/><circle cx="56" cy="26" r="3" fill="#2a2a55"/><circle cx="50" cy="34" r="3" fill="#ff6f91"/>'
            # heart + star sticker
            '<path d="M4,14 C-8,4 -6,-8 2,-8 C6,-8 6,-4 6,-3 C6,-4 6,-8 10,-8 C18,-8 20,4 6,14Z" fill="#f0405a" transform="translate(-2,10) scale(1.3)"/>'
            '<path d="M78,-50 l6,13 14,2 -10,10 3,14 -13,-7 -13,7 3,-14 -10,-10 14,-2Z" fill="#ffd23f" stroke="#f0a000" stroke-width="2"/></g>')

def bundle_back():
    return ('<ellipse cx="0" cy="4" rx="96" ry="14" fill="#3a2a3a" opacity=".25"/>'
            '<ellipse cx="0" cy="-104" rx="58" ry="17" fill="url(#gClothIn)"/>'
            '<path d="M-58,-104 Q-66,-130 -46,-138 Q-20,-120 0,-122 Q22,-122 46,-140 Q68,-130 58,-104Z" fill="#c23c38"/>')
def bundle_front():
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="#ffe9d6" opacity=".9"/>' for x, y in ((-50, -70), (-18, -40), (20, -74), (52, -44), (-40, -20), (8, -14), (44, -14), (-8, -86)))
    return ('<path d="M-62,-104 C-96,-80 -92,-14 -54,-2 Q0,10 54,-2 C92,-14 96,-80 62,-104 Q0,-88 -62,-104Z" fill="url(#gCloth)"/>'
            f'{dots}<path d="M-64,-106 Q0,-90 64,-106" stroke="#ffcfb8" stroke-width="12" fill="none" stroke-linecap="round"/>'
            '<ellipse cx="-44" cy="-66" rx="12" ry="22" fill="#fff" opacity=".22" transform="rotate(16 -44 -66)"/>')
def arm_svg():   # Ep44 Mummy arm; hand at local (150,226), arm runs down-right
    return ('<path d="M640,640 C500,520 330,380 176,236" stroke="url(#gArmM)" stroke-width="96" fill="none" stroke-linecap="round"/>'
            '<path d="M620,600 C480,480 330,350 196,214" stroke="#fff" stroke-width="10" fill="none" stroke-linecap="round" opacity=".18"/>'
            '<path d="M236,288 L268,318" stroke="#fff3e0" stroke-width="106" stroke-linecap="butt"/><path d="M236,288 L268,318" stroke="#f0dcc0" stroke-width="106" stroke-linecap="butt" stroke-dasharray="4 10" opacity=".5"/>'
            '<ellipse cx="150" cy="226" rx="60" ry="54" fill="url(#gHandM)"/><path d="M112,188 q-16,26 0,58 M134,180 q-16,30 0,64" stroke="#7c93cf" stroke-width="5" fill="none" stroke-linecap="round" opacity=".7"/>'
            '<ellipse cx="112" cy="206" rx="22" ry="30" fill="url(#gHandM)" transform="rotate(-30 112 206)"/><ellipse cx="106" cy="198" rx="8" ry="11" fill="#fff" opacity=".35"/>')

def leaf_svg():
    return ('<path d="M0,-22 C16,-14 18,8 0,22 C-18,8 -16,-14 0,-22Z" fill="url(#gLeaf)"/>'
            '<path d="M0,-18 V20 M0,-4 l8,-6 M0,6 l-8,-6" stroke="#a8561a" stroke-width="2.5" fill="none" stroke-linecap="round"/>')

def lane_fence():
    x0, x1 = 560, 1010; base = FENCE_Y
    out = f'<path d="M520,1508 Q760,1492 1010,1500 L1010,1586 Q760,1574 520,1592Z" fill="url(#gLane)"/>'
    out += '<path d="M560,1530 Q760,1518 1010,1524" stroke="#fff4dc" stroke-width="5" fill="none" opacity=".6" stroke-dasharray="14 18"/>'
    out += f'<ellipse cx="{(x0+x1)/2}" cy="{base+4}" rx="{(x1-x0)/2+20}" ry="10" fill="#5a4a2a" opacity=".18"/>'
    def picket(x, h=86, grad="gPicket"):
        return (f'<path d="M{x-13},{base} V{base-h+12} Q{x},{base-h-6} {x+13},{base-h+12} V{base}Z" fill="url(#{grad})"/>'
                f'<rect x="{x-8}" y="{base-h+10}" width="5" height="{h-18}" rx="2.5" fill="#fff" opacity=".35"/>')
    fence = "".join(picket(x) for x in list(range(574, GATE[0] - 10, 34)) + list(range(GATE[1] + 28, x1, 34)))
    fence += f'<rect x="{x0}" y="{base-62}" width="{GATE[0]-x0-6}" height="11" rx="5" fill="#c98a4e"/><rect x="{GATE[1]+10}" y="{base-62}" width="{x1-GATE[1]}" height="11" rx="5" fill="#c98a4e"/>'
    gate = "".join(picket(x, 80, "gGateW") for x in range(GATE[0] + 22, GATE[1] - 8, 30))
    gate += (f'<rect x="{GATE[0]+8}" y="{base-64}" width="{GATE[1]-GATE[0]-16}" height="13" rx="6" fill="#3f8c86"/>'
             f'<rect x="{GATE[0]+8}" y="{base-30}" width="{GATE[1]-GATE[0]-16}" height="13" rx="6" fill="#3f8c86"/>'
             f'<path d="M{GATE[0]+16},{base-24} L{GATE[1]-16},{base-58}" stroke="#3f8c86" stroke-width="12" stroke-linecap="round"/>'
             f'<circle cx="{GATE[1]-26}" cy="{base-44}" r="7" fill="#ffd24a"/>')
    posts = "".join(f'<rect x="{x-12}" y="{base-108}" width="24" height="112" rx="8" fill="url(#gWood)"/><circle cx="{x}" cy="{base-112}" r="15" fill="#e2a868"/><circle cx="{x-4}" cy="{base-116}" r="5" fill="#fff" opacity=".5"/>' for x in GATE)
    return out + f'<g id="fence">{fence}{gate}{posts}</g>'

# ---------------- helpers ----------------
exec(open(f"{HERE}/helpers_part.py").read())
def look(x, t, y=0):
    x = max(-13, min(13, x)); y = max(-16, min(11, y)); tl(f'tl.to("#gwrap .pup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def blook(x, t, y=0):
    x = max(-12, min(12, x)); y = max(-8, min(8, y)); tl(f'tl.to(".bpup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def mlook(x, t, y=0):
    x = max(-5, min(5, x)); y = max(-5, min(5, y)); tl(f'tl.to(".mpup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def mtalk(lid): mithu_talk(CUE[lid], D[lid])
def g_pose_hook(t, d=.35, ease="power2.out"):
    trunk(HOOK["tr"], t, d, ease); garm("L", HOOK["al"], t, d, ease); garm("R", HOOK["ar"], t + .05, d, ease); look(13, t, -16)
def g_rest(t, d=.35):
    trunk(-30, t, d, "power2.inOut"); garm("L", 0, t, d, "power2.inOut"); garm("R", 0, t + .05, d, "power2.inOut")
BP = {"p": GATEP}
def btf(p): return f"translate({p[0]:.1f},{p[1]:.1f}) scale({BS})"
def bzoom(t, p1, d=.2):
    """Bunny zooms (too fast!) between her crate and the gate; white speed streaks behind her"""
    p0 = BP["p"]
    tl(f'tl.fromTo("#pbunny",{{attr:{{transform:"{btf(p0)}"}}}},{{attr:{{transform:"{btf(p1)}"}},duration:{d},ease:"power3.inOut",immediateRender:false}},{f(t)});')
    tl(f'tl.fromTo("#rbunny",{{scaleX:1,scaleY:1}},{{scaleX:1.12,scaleY:.9,svgOrigin:"0 0",duration:{d/2},yoyo:true,repeat:1,immediateRender:false}},{f(t)});')
    sx = -1 if p1[0] > p0[0] else 1
    tl(f'tl.set("#speedv",{{attr:{{transform:"translate({p1[0]:.0f},{p1[1]:.0f}) scale({sx},1)"}}}},{f(t+d*.6)}); tl.fromTo("#speedv",{{opacity:.95}},{{opacity:0,duration:.35,immediateRender:false}},{f(t+d*.6)});')
    BP["p"] = p1
def ears_up(t): tl(f'tl.to("#b-earL",{{rotation:0,duration:.25,ease:"back.out(2)"}},{f(t)}); tl.to("#b-earR",{{rotation:0,duration:.28,ease:"back.out(2)"}},{f(t+.05)});')
def ears_droop(t): tl(f'tl.to("#b-earL",{{rotation:-34,duration:.45,ease:"power2.inOut"}},{f(t)}); tl.to("#b-earR",{{rotation:28,duration:.5,ease:"power2.inOut"}},{f(t+.08)});')
def bsad(t, on=True):
    a, b = (1, 0) if on else (0, 1)
    tl(f'tl.set("#b-sad",{{opacity:{a}}},{f(t)}); tl.set("#b-smile",{{opacity:{b}}},{f(t)}); tl.to("#b-brow",{{opacity:{a},duration:.2}},{f(t)});')
def foot_taps(t, n=3):
    tl(f'tl.fromTo("#b-foot",{{rotation:0}},{{rotation:-22,svgOrigin:"10 -8",duration:.1,yoyo:true,repeat:{2*n-1},immediateRender:false}},{f(t)});')
def chwave(t, n=3): tl(f'tl.to("#mo-armR",{{rotation:-120,svgOrigin:"36 -50",duration:.15}},{f(t)}); tl.to("#mo-armR",{{rotation:-95,svgOrigin:"36 -50",duration:.14,yoyo:true,repeat:{2*n-1}}},{f(t+.15)}); tl.to("#mo-armR",{{rotation:0,svgOrigin:"36 -50",duration:.2}},{f(t+.15+.28*n)});')
def mo_y(t, y, d=.3, ease="back.out(2)"): tl(f'tl.to("#mzy",{{y:{y},duration:{d},ease:"{ease}"}},{f(t)});')
def mo_happy(t0, t1): tl(f'tl.set("#mo-eyes",{{opacity:0}},{f(t0)}); tl.set("#mo-happy",{{opacity:1}},{f(t0)}); tl.set("#mo-eyes",{{opacity:1}},{f(t1)}); tl.set("#mo-happy",{{opacity:0}},{f(t1)});')
def num_pop(k, t): tl(f'tl.fromTo("#n{k}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2.2)",immediateRender:false}},{f(t)});')
def num_bump(k, t): tl(f'tl.fromTo("#n{k}",{{scale:1}},{{scale:1.18,duration:.12,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def bulb_glow(k, t, hold=.5):
    tl(f'tl.fromTo("#bg{k}",{{opacity:0,scale:.4}},{{opacity:1,scale:1,transformOrigin:"50% 50%",duration:.2,ease:"back.out(2)",immediateRender:false}},{f(t)}); tl.to("#bg{k}",{{opacity:.35,scale:.8,duration:.4}},{f(t+hold)});')

def build():
    tl('gsap.set(".word,.num",{opacity:0,scale:.3}); gsap.set(".spk",{opacity:0}); gsap.set(".heart",{opacity:0}); gsap.set(".bglow",{opacity:0}); gsap.set("#speedv,#card,#mit,#mit2",{opacity:0});')
    tl('gsap.set("#g-trunk",{svgOrigin:"0 -352",rotation:-30}); gsap.set("#g-ear",{svgOrigin:"-90 -380"}); gsap.set("#g-ear2",{svgOrigin:"90 -380"});')
    tl('gsap.set("#b-earL",{svgOrigin:"-40 -300"}); gsap.set("#b-earR",{svgOrigin:"44 -300"}); gsap.set("#cam",{transformOrigin:"0px 0px"});')
    tl('gsap.set("#m-hat",{opacity:0}); gsap.set("#mo-earL",{svgOrigin:"-38 -100"}); gsap.set("#mo-earR",{svgOrigin:"38 -100"});')
    tl('gsap.set("#arrive",{x:560,y:460}); gsap.set("#mzy",{y:0});')
    nb = int(DUR / BEAT)
    tl(f'tl.to("#g-body",{{scaleY:.955,scaleX:1.022,svgOrigin:"0 0",duration:{BEAT/2},yoyo:true,repeat:{nb*2-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#g-head",{{y:8,rotation:2,svgOrigin:"0 -240",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.1);')
    tl(f'tl.to("#m-wing",{{rotation:-6,svgOrigin:"-24 -140",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#mbob",{{y:-8,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.2);')
    tl(f'tl.to("#b-head",{{rotation:3,svgOrigin:"0 -150",duration:{BEAT},yoyo:true,repeat:{nb-3},ease:"sine.inOut"}},0.15);')
    for i, d in enumerate([50, -40, 30]): tl(f'tl.fromTo("#cl{i}",{{x:0}},{{x:{d},duration:{DUR},ease:"none"}},0);')
    tl(f'tl.fromTo("#motes",{{y:0}},{{y:-40,duration:{DUR},ease:"none"}},0);')
    for k in range(8):
        tl(f'tl.fromTo("#tw{k}",{{opacity:.35}},{{opacity:1,duration:{.6 + (k % 3) * .25:.2f},yoyo:true,repeat:{int(DUR / (.6 + (k % 3) * .25))},ease:"sine.inOut"}},{k * .17:.2f});')
    tl(f'tl.fromTo(".bulbA",{{opacity:1}},{{opacity:.45,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"steps(1)"}},0); tl.fromTo(".bulbB",{{opacity:.45}},{{opacity:1,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"steps(1)"}},0);')
    for k in range(int(DUR / 3)):
        t = 2.6 + k * 3.0
        if t > DUR - 1.5: break
        tl(f'tl.fromTo("#g-ear",{{rotation:0}},{{rotation:-8,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{t:.2f}); tl.fromTo("#g-ear2",{{rotation:0}},{{rotation:8,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{t+.12:.2f});')

    # ===== HOOK (frame 1): Bunny at the gate, ears up, looking down the lane; a leaf tumbles past
    tl('tl.set("#wHere",{opacity:1,scale:.92},0); tl.to("#wHere",{scale:1,duration:.3,ease:"back.out(3)"},0.02);')
    tl('tl.set("#gwrap .pup",{x:12,y:-4},0); tl.set(".bpup",{x:12,y:-2},0); tl.set(".mpup",{x:4,y:3},0);')
    tl(f'tl.fromTo("#leaf",{{attr:{{transform:"{tfr(*LEAF0, 0, 1)}"}}}},{{attr:{{transform:"{tfr(*LEAF1, -420, 1)}"}},duration:1.9,ease:"none",immediateRender:false}},0);')
    tl(f'tl.fromTo("#leafy",{{y:0}},{{y:-22,duration:.24,yoyo:true,repeat:7,ease:"sine.out",immediateRender:false}},0); tl.to("#leaf",{{opacity:0,duration:.3}},1.7);')
    tl(f'tl.fromTo("#rbunny",{{y:0}},{{y:-14,duration:.14,yoyo:true,repeat:3,ease:"power2.out",immediateRender:false}},{f(CUE["b1"])});')
    blook(8, 1.0, 2)
    word_out("wHere", END("b1") + .1)
    # Mithu: "अभी नहीं! अभी नहीं!" (head tilt + wing point at the leaf)
    card("wNot", CUE["m1"], END("m1") + .15); mtalk("m1"); mlook(5, CUE["m1"], 3)
    tl(f'tl.to("#m-all",{{rotation:-10,svgOrigin:"0 0",duration:.3,ease:"power2.inOut"}},{f(CUE["m1"])}); tl.to("#m-all",{{rotation:0,svgOrigin:"0 0",duration:.3}},{f(END("m1"))});')
    # Golu: "आज चुनमुन वापस आएगा!" — excited, trunk up
    card("wComing", CUE["g1"] + .25, END("g1") + .25)
    trunk(-46, CUE["g1"], .3); garm("L", 70, CUE["g1"] + .1, .3); garm("R", -70, CUE["g1"] + .15, .3); happy(CUE["g1"] + .3, CUE["g1"] + 1.1)
    g_hop(CUE["g1"] + .35, 18); blook(-12, CUE["g1"], -2)
    g_rest(END("g1") - .1)
    # ===== Bunny zooms back to her crate, taps her foot "कब आएगा? कब?", zooms to the gate again: only a breeze
    bzoom(T["zc1"], CRATE)
    card("wWhen", CUE["b2"] + .2, END("b2") + .1); foot_taps(CUE["b2"] + .1, 4); blook(12, CUE["b2"], 0); look(13, CUE["b2"], -2)
    bzoom(T["zg2"], GATEP); blook(12, T["zg2"] + .2, -2)
    tl(f'tl.fromTo("#breeze",{{x:120,opacity:0}},{{x:-260,opacity:.85,duration:.7,ease:"power1.inOut",immediateRender:false}},{f(T["leaf2"])}); tl.to("#breeze",{{opacity:0,duration:.25}},{f(T["leaf2"]+.65)});')
    for k in range(2):
        tl(f'tl.fromTo("#sl{k}",{{attr:{{transform:"{tfr(990, 1530 + k*24, 0, .6)}"}},opacity:1}},{{attr:{{transform:"{tfr(700 - k*40, 1540 + k*20, -300, .6)}"}},duration:1.0,ease:"power1.in",immediateRender:false}},{f(T["leaf2"] + k*.15)}); tl.to("#sl{k}",{{opacity:0,duration:.2}},{f(T["leaf2"] + k*.15 + .85)});')
    card("wNot", CUE["m2"], END("m2") + .15); mtalk("m2"); mlook(5, CUE["m2"], 3)
    tl(f'tl.to("#m-all",{{rotation:-10,svgOrigin:"0 0",duration:.3,ease:"power2.inOut"}},{f(CUE["m2"])}); tl.to("#m-all",{{rotation:0,svgOrigin:"0 0",duration:.3}},{f(END("m2"))});')
    # slump on the crate
    bzoom(T["zc2"], CRATE)
    sl = T["slump"]; ears_droop(sl); bsad(sl); blook(-6, sl, 8)
    tl(f'tl.to("#rbunny",{{scaleY:.93,scaleX:1.04,svgOrigin:"0 0",duration:.4,ease:"power2.out"}},{f(sl)});')
    tl(f'tl.fromTo("#sadtint",{{opacity:0}},{{opacity:.25,duration:.6}},{f(sl)}); tl.to("#sadtint",{{opacity:0,duration:.7}},{f(CUE["g3"])});')
    # ===== NAME IT (Golu soft, leans to Bunny)
    tl(f'tl.set("#g-worry",{{opacity:1}},{f(CUE["g2"])}); tl.set("#g-brow",{{opacity:0}},{f(CUE["g2"])});')
    look(13, CUE["g2"] - .2, 4); tl(f'tl.to("#lean",{{rotation:4,svgOrigin:"0 0",duration:.4,ease:"power2.inOut"}},{f(CUE["g2"])});')
    card("wHard", CUE["g2"] + .3, END("b3") + .1)
    blook(-12, CUE["k1"], -2)
    tl(f'tl.fromTo("#b-head",{{y:0}},{{y:12,duration:.16,yoyo:true,repeat:1,immediateRender:false}},{f(CUE["b3"]+.3)});')
    g_nod(END("b3") - .3); garm("R", -38, CUE["b3"] + .1, .3, "power2.inOut"); garm("R", 0, END("b3"), .3, "power2.inOut")
    # ===== PLAY #1: count the string-light bulbs
    ia = T["idea"]
    tl(f'tl.set("#g-worry",{{opacity:0}},{f(ia)}); tl.set("#g-brow",{{opacity:1}},{f(ia)}); tl.to("#lean",{{rotation:0,svgOrigin:"0 0",duration:.3}},{f(ia)});')
    tl(f'tl.to("#rbunny",{{scaleY:1,scaleX:1,svgOrigin:"0 0",duration:.3,ease:"back.out(2)"}},{f(CUE["g3"]+.3)});')
    ears_up(CUE["g3"] + .35); bsad(CUE["g3"] + .35, False)
    trunk(-60, CUE["g3"] + .4, .3); look(2, CUE["g3"] + .3, -16); blook(-12, CUE["g3"] + .5, -8)
    card("wPlay", CUE["g3"] + .3, CUE["g4"] + .1)
    bulb_glow(0, END("g3") - .4, .3)
    for k, o in enumerate(ON["g4"]):
        t = CUE["g4"] + o
        bulb_glow(k, t); num_pop(k, t)
        tl(f'tl.fromTo("#g-head",{{y:0}},{{y:10,duration:.1,yoyo:true,repeat:1,immediateRender:false}},{f(t)});')
    for k, o in enumerate(ON["k2"]):
        t = CUE["k2"] + o
        bulb_glow(k, t, .3); num_bump(k, t)
        tl(f'tl.fromTo("#b-head",{{y:0}},{{y:10,duration:.1,yoyo:true,repeat:1,immediateRender:false}},{f(t)});')
    happy(CUE["k2"] + .1, END("k2")); bhappy(END("k2") - .4, END("k2") + .4)
    for k in range(5): tl(f'tl.to("#n{k}",{{opacity:0,scale:.6,duration:.18}},{f(END("k2") + .15 + k*.04)});')
    trunk(-30, END("k2"), .3, "power2.inOut"); look(10, END("k2"), -2)
    # ===== PLAY #2: help — the welcome card
    cu = T["cardup"]
    g_pose_hook(cu)
    tl(f'tl.fromTo("#card",{{opacity:0,attr:{{transform:"{tfr(*CARD_TIP, -6, .1)}"}}}},{{opacity:1,attr:{{transform:"{tfr(*CARD_TIP, -6, SC_TIP)}"}},duration:.35,ease:"back.out(2)",immediateRender:false}},{f(cu + .15)});')
    card("wCard", CUE["g5"] + .4, END("b4") + .1); blook(-12, cu + .2, -6)
    sparkle_at(0, cu + .3)
    # Bunny asks, waits for the nod
    barm("R", -108, CUE["b4"], .25); tl(f'tl.to("#b-armR",{{rotation:-96,svgOrigin:"60 -148",duration:.18,yoyo:true,repeat:3}},{f(CUE["b4"]+.3)});')
    g_nod(T["nod"]); g_nod(T["nod"] + .36); look(13, T["nod"], 2)
    barm("R", 0, CUE["g6"] + .3, .2, "power2.inOut")
    # "हाँ! साथ-साथ!" — Bunny zooms to the gate, they stand the card against it; the Ep44 star sparkles
    card("wTog", CUE["g6"] + .1, T["helpback"] + .1)
    bzoom(T["help"], HELPP)
    fly("#card", T["cardgate"], CARD_TIP, CARD_GATE, -6, -8, SC_TIP, SC_GATE, .55, lift=120, hide=False, mid=(640, 1330))
    g_rest(T["cardgate"] + .2); look(13, T["cardgate"], 0); blook(10, T["cardgate"], 0)
    barm("R", -70, T["cardgate"] + .45, .18); barm("R", 0, T["cardgate"] + .85, .2, "power2.inOut")
    b_hop(T["cardgate"] + .5, 20); sparkle_at(1, T["cardgate"] + .6); bhappy(T["cardgate"] + .6, T["helpback"])
    bzoom(T["helpback"], CRATE); blook(10, T["helpback"] + .2, 0)
    # ===== ARRIVAL: a squeak, Mummy's arm brings Nani's open bundle; Chunmun's ears peek over the rim
    sq = T["sq"]
    ears_up(sq); tl(f'tl.fromTo("#b-earL",{{rotation:0}},{{rotation:-10,duration:.1,yoyo:true,repeat:1,immediateRender:false}},{f(sq)});')
    blook(12, sq + .1, 6); look(13, sq + .15, 6); mlook(5, sq + .2, 5)
    tl(f'tl.to("#arrive",{{x:0,y:0,duration:.75,ease:"power3.out"}},{f(T["arm"])});')
    for k in range(2):
        tl(f'tl.fromTo("#mo-earL",{{rotation:0}},{{rotation:-14,duration:.1,yoyo:true,repeat:1,immediateRender:false}},{f(T["down"] + k*.3)}); tl.fromTo("#mo-earR",{{rotation:0}},{{rotation:14,duration:.1,yoyo:true,repeat:1,immediateRender:false}},{f(T["down"] + .05 + k*.3)});')
    card("wArr", CUE["m3"], END("b5") + .1); mtalk("m3"); mlook(5, CUE["m3"], 5)
    tl(f'tl.fromTo("#mbody",{{scale:1}},{{scale:1.1,svgOrigin:"0 -100",duration:.2,yoyo:true,repeat:3,immediateRender:false}},{f(CUE["m3"])});')
    pp = T["pop"]
    mo_y(pp, -62, .35); mo_happy(pp + .3, pp + 1.0); chwave(pp + .4, 3)
    b_hop(CUE["b5"], 40); bhappy(CUE["b5"], END("b5") + .3); bunny_cheer(CUE["b5"] + .05, .8)
    # Golu: "मम्मी ले आईं! स्वागत है!" (happy hop) — the arm leaves
    happy(CUE["g7"] + .2, END("g7")); g_hop(CUE["g7"] + .3, 22); garm("L", 100, CUE["g7"] + .2, .25); garm("R", -100, CUE["g7"] + .25, .25)
    garm("L", 0, END("g7"), .3, "power2.inOut"); garm("R", 0, END("g7") + .05, .3, "power2.inOut")
    tl(f'tl.to("#marm",{{x:560,y:460,duration:.7,ease:"power2.in"}},{f(T["armout"])});')
    card("wWel", CUE["g7"] + .5, END("k5") + .2); chwave(CUE["k5"], 2)
    # ===== SURPRISE: Nani's mitten-string -> Mithu's hat #41
    pu = T["pull"]
    tl(f'tl.to("#mo-armR",{{rotation:-140,svgOrigin:"36 -50",duration:.2}},{f(pu)}); tl.to("#mo-armR",{{rotation:0,svgOrigin:"36 -50",duration:.25}},{f(pu+.45)});')
    MIT0 = (BND[0] + 30, BND[1] - 150)
    tl(f'tl.fromTo("#mit",{{opacity:0,attr:{{transform:"{tfr(*MIT0, 0, .3)}"}}}},{{opacity:1,attr:{{transform:"{tfr(*MIT0, 0, .9)}"}},duration:.2,immediateRender:false}},{f(pu)});')
    fly("#mit", pu + .2, MIT0, HAT_W, 0, 360, .9, 1.3 * MS, T["hat"] - pu - .2, mid=(640, 900))
    tl(f'tl.set("#m-hat",{{opacity:1}},{f(T["hat"])}); tl.fromTo("#m-all",{{scaleY:1}},{{scaleY:.86,svgOrigin:"0 0",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(T["hat"])});')
    sparkle_at(2, T["hat"]); look(-4, pu + .3, -16); blook(-12, pu + .3, -8)
    card("wCosy", CUE["m4"], END("m4") + .1); mtalk("m4")
    tl(f'tl.to("#mbody",{{scale:1.06,svgOrigin:"0 -100",duration:.25,yoyo:true,repeat:1,ease:"sine.inOut"}},{f(CUE["m4"])});')
    # Bunny: "धन्यवाद, नानी!" paws together
    card("wThx", CUE["b6"], END("b6") + .3); blook(0, CUE["b6"], 0)
    barm("L", 40, CUE["b6"], .2); barm("R", -40, CUE["b6"] + .04, .2); bhappy(CUE["b6"] + .3, END("b6") + .2)
    barm("L", 0, END("b6") + .2, .25, "power2.inOut"); barm("R", 0, END("b6") + .24, .25, "power2.inOut")
    # Chunmun hugs his card (it hops off the gate to him)
    hg = T["hug"]
    HUG = (BND[0] + 4, BND[1] - 92)
    fly("#card", hg, CARD_GATE, HUG, -8, 0, SC_GATE, SC_HUG, .55, lift=80, hide=False)
    mo_happy(hg + .5, hg + 1.6); sparkle_at(3, hg + .55)
    tl(f'tl.to("#mo-armL",{{rotation:40,svgOrigin:"-36 -50",duration:.2}},{f(hg+.5)}); tl.to("#mo-armR",{{rotation:-40,svgOrigin:"36 -50",duration:.2}},{f(hg+.52)});')
    # ===== LESSON
    happy(CUE["g8a"] + .1, END("g8a")); look(13, CUE["g8a"], 6)
    card("wMoral", CUE["g8b"], END("k3") + .25); look(0, CUE["g8b"], 4); g_nod(CUE["g8b"] + .3)
    garm("L", 100, CUE["k3"], .3); garm("R", -100, CUE["k3"] + .05, .3); garm("L", 0, END("k3"), .3, "power2.inOut"); garm("R", 0, END("k3") + .05, .3, "power2.inOut")
    bunny_cheer(CUE["k3"] + .05, .9); sparkle_at(4, CUE["k3"] + .1)
    # ===== VIEWER question + 1 s pause (Golu still, to camera)
    yv = CUE["g9"]
    look(0, yv - .1, 6); blook(-4, yv, 2); card("wYou", yv, CUE["g10"] - .05)
    tl(f'tl.fromTo("#rgolu",{{scale:1}},{{scale:1.05,svgOrigin:"0 0",duration:.3,ease:"power2.out",immediateRender:false}},{f(yv)}); tl.to("#rgolu",{{scale:1,svgOrigin:"0 0",duration:.3,ease:"power2.inOut"}},{f(CUE["g10"]-.25)});')
    g_nod(END("g9") + .3)
    # ===== BYE + LOOP: Chunmun yawns and dips into the bundle with his card, the hat drops in, the arm lowers the bundle out,
    # Bunny zooms back to the gate = frame 1
    by = CUE["g10"]
    word_in("wBye", by); word_out("wBye", T["zg_end"] + .05)
    happy(by + .05, END("k4")); garm("R", -120, by + .1, .2); tl(f'tl.to("#g-armR",{{rotation:-95,svgOrigin:"128 -226",duration:.16,yoyo:true,repeat:5}},{f(by+.3)});')
    garm("R", 0, by + 1.4, .3, "power2.inOut")
    barm("R", -110, by + .15, .2); tl(f'tl.to("#b-armR",{{rotation:-96,svgOrigin:"60 -148",duration:.15,yoyo:true,repeat:3}},{f(by+.35)});'); barm("R", 0, by + 1.0, .25, "power2.inOut")
    dp = T["dip"]
    tl(f'tl.set("#mo-smile",{{opacity:0}},{f(dp-.4)}); tl.set("#mo-o",{{opacity:1}},{f(dp-.4)}); tl.set("#mo-o",{{opacity:0}},{f(dp)}); tl.set("#mo-smile",{{opacity:1}},{f(dp)});')
    tl(f'tl.to("#mo-armL",{{rotation:0,svgOrigin:"-36 -50",duration:.2}},{f(dp)}); tl.to("#mo-armR",{{rotation:0,svgOrigin:"36 -50",duration:.2}},{f(dp)});')
    mo_y(dp, 6, .4, "power2.inOut")
    fly("#card", dp, HUG, (BND[0], BND[1] - 60), 0, 0, SC_HUG, .2, .4, lift=10, hide=True)
    hi = T["hatin"]
    tl(f'tl.set("#m-hat",{{opacity:0}},{f(hi)})'); tl(';')
    fly("#mit2", hi, HAT_W, (BND[0], BND[1] - 112), 0, 360, 1.3 * MS, .7, .6, mid=(640, 1000))
    tl(f'tl.to("#marm",{{x:0,y:0,duration:.5,ease:"power2.out"}},{f(T["armin2"])}); tl.to("#arrive",{{y:560,duration:.6,ease:"power2.in"}},{f(T["lift"])});')
    zg = T["zg_end"]
    bzoom(zg, GATEP); blook(12, zg + .15, -2); look(12, zg + .1, -4); mlook(4, zg, 3); g_rest(zg - .3)
    tl(f'tl.set("#leaf",{{opacity:1,attr:{{transform:"{tfr(*LEAF0, 0, 1)}"}}}},{f(DUR - .5)});')
    word_in("wHere", DUR - .45)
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
            tt = round(i / lips["fps"], 3)
            if vv == prev: continue
            if vv == 0: tl(f'tl.set("{mouth}",{{opacity:0}},{tt});tl.set("{rest}",{{opacity:1}},{tt});')
            else: tl(f'tl.set("{mouth}",{{opacity:1,scaleY:{scales[vv]},svgOrigin:"{origin}"}},{tt});tl.set("{rest}",{{opacity:0}},{tt});')
            prev = vv
    lipsync(lips["golu"], "#g-mouth", "#g-rest", "-62 -314", [0, .5, .8, 1.1])
    lipsync(lips["bunny"], "#b-mouth", "#b-rest", "0 -204", [0, .55, .8, 1.05])

def hut():
    return ('<g id="hut" transform="translate(125,60)">'
            '<ellipse cx="170" cy="1478" rx="230" ry="24" fill="#4a3a3a" opacity=".2"/>'
            '<rect x="-10" y="1230" width="330" height="245" rx="18" fill="url(#gWall)"/>'
            '<path d="M-60,1250 L165,1060 L390,1250 Q380,1272 360,1268 L165,1104 L-30,1268 Q-52,1272 -60,1250Z" fill="url(#gRoof)"/>'
            '<path d="M-30,1262 L165,1100 L360,1262 L330,1262 L165,1128 L0,1262Z" fill="#c7563f"/>'
            '<path d="M-56,1246 L165,1058 L386,1246" stroke="#ffe2c0" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round" opacity=".75"/>'
            '<rect x="28" y="1290" width="118" height="100" rx="14" fill="#8a5a30"/>'
            '<rect x="38" y="1300" width="98" height="80" rx="10" fill="url(#gWin)"/>'
            '<rect x="38" y="1300" width="98" height="80" rx="10" fill="#ffd27a" opacity=".35" style="mix-blend-mode:screen"/>'
            '<path d="M87,1300 V1380 M38,1340 H136" stroke="#8a5a30" stroke-width="8"/>'
            '<rect x="188" y="1300" width="96" height="175" rx="40" fill="#9a6a3a"/><circle cx="268" cy="1392" r="7" fill="#ffd24a"/>'
            '<g transform="translate(160,1238)"><rect x="-108" y="-26" width="216" height="52" rx="12" fill="#c98a4e"/><rect x="-102" y="-20" width="204" height="40" rx="9" fill="#e2a868"/>'
            '<text x="0" y="12" text-anchor="middle" font-family="Baloo2" font-weight="800" font-size="30" fill="#5a3210">गोलू और दोस्त</text></g>'
            '</g>')
def crate():
    x, y = CRATE
    return (f'<g><ellipse cx="{x}" cy="{y+96}" rx="96" ry="16" fill="#3a2a2a" opacity=".2"/><rect x="{x-66}" y="{y}" width="132" height="92" rx="12" fill="url(#gWood)"/>'
            f'<rect x="{x-66}" y="{y+40}" width="132" height="10" fill="#8a5a30" opacity=".6"/><path d="M{x-58},{y+8} L{x+58},{y+84} M{x+58},{y+8} L{x-58},{y+84}" stroke="#8a5a30" stroke-width="9" opacity=".5"/>'
            f'<rect x="{x-70}" y="{y-6}" width="140" height="14" rx="6" fill="#e2a868"/></g>')

def html():
    build()
    twinkles = "".join(f'<g transform="translate({x},{y}) scale({sc})"><path id="tw{k}" d="M0,-16 L4,-4 L16,0 L4,4 L0,16 L-4,4 L-16,0 L-4,-4Z" fill="#fff6d0"/></g>' for k, (x, y, sc) in enumerate([(180, 700, 1), (330, 760, .7), (560, 690, .9), (700, 800, .6), (980, 760, .8), (450, 880, .55), (230, 900, .6), (1010, 900, .7)]))
    pts = ([(125 - 50 + i * 23, 60 + 1250 - i * 19.4 + 14, i) for i in range(10)] + [(125 + 168 + i * 23, 60 + 1062 + i * 19.4 + 14, 10 + i) for i in range(1, 10)])
    cols = ["#ffd23f", "#ff6f9f", "#7fd6ff", "#9be8a8"]
    glows = "".join(f'<circle id="bg{k}" class="bglow" cx="{x:.0f}" cy="{y:.0f}" r="34" fill="url(#gBulbG)"/>' for k, (x, y) in enumerate(BULBS))
    lights = "".join(f'<circle class="{"bulbA" if k % 2 else "bulbB"}" cx="{x:.0f}" cy="{y:.0f}" r="9" fill="{cols[k % 4]}"/>' for (x, y, k) in pts)
    motes = "".join(f'<circle cx="{(i*173+40)%1080}" cy="{700 + (i*311)%800}" r="{3+(i%3)}" fill="#fff4d8" opacity=".5"/>' for i in range(24))
    tufts = "".join(f'<path d="M{x},{y} l-6,-18 M{x+6},{y} l0,-22 M{x+12},{y} l6,-18" stroke="#a7b86a" stroke-width="5" stroke-linecap="round"/>' for x, y in ((150, 1790), (470, 1820), (640, 1760), (930, 1700), (1010, 1880), (700, 1880)))
    speedv = ('<g id="speedv" transform="translate(800,1726)">' + "".join(f'<path d="M{-70+i*6},{-200+i*46} l-150,0" stroke="#ffffff" stroke-width="10" stroke-linecap="round" opacity=".9"/>' for i in range(4)) + '</g>')
    mithu = f'<g filter="url(#f3d)"><g transform="translate({MI[0]},{MI[1]}) scale({MS})"><g id="mbob"><g id="mbody">{MITHU}</g></g></g></g>'
    golu = (f'<ellipse cx="{GX}" cy="{GY+8}" rx="150" ry="22" fill="#5a3a2a" opacity=".22"/>'
            f'<g id="pgolu" transform="translate({GX},{GY}) scale({GS})"><g id="rgolu"><g id="lean"><g id="gsq"><g id="gwrap" filter="url(#f3d)">{GOLU}</g></g></g></g></g>')
    bunny = (f'<ellipse id="bshadow" cx="0" cy="0" rx="0" ry="0"/>'
             f'<g id="pbunny" transform="{btf(GATEP)}"><g id="dbunny"><g id="rbunny"><g filter="url(#f3d)">{BUNNY}</g></g></g></g>')
    leaf = f'<g id="leaf" transform="{tfr(*LEAF0, 0, 1)}"><g id="leafy">{leaf_svg()}</g></g>'
    small_leaves = "".join(f'<g id="sl{k}" opacity="0" transform="{tfr(990, 1530, 0, .6)}">{leaf_svg()}</g>' for k in range(2))
    breeze = ('<g id="breeze" opacity="0">' + "".join(f'<path d="M{760+i*40},{1470+i*36} q60,-24 120,0 t120,0" stroke="#fff6ea" stroke-width="7" fill="none" stroke-linecap="round" opacity=".8"/>' for i in range(3)) + '</g>')
    cardg = f'<g id="card" transform="{tfr(*CARD_TIP, -6, SC_TIP)}">{card_svg()}</g>'
    arrive = (f'<g id="arrive"><g id="bund" transform="translate({BND[0]},{BND[1]})">{bundle_back()}'
              f'<g id="mzy"><g filter="url(#f3d)"><g transform="scale(.8)">{MOUSE}</g></g></g>{bundle_front()}</g>'
              f'<g id="marm"><g transform="translate({BND[0]+72-150},{BND[1]-58-226})">{arm_svg()}</g></g></g>')
    mit = f'<g id="mit" transform="{tfr(*HAT_W, 0, .9)}">{mittens_svg(1.0)}</g><g id="mit2" transform="{tfr(*HAT_W, 0, .9)}">{mittens_svg(1.0)}</g>'
    svg = f'''<svg id="world" viewBox="0 0 1080 1920" width="1080" height="1920" xmlns="http://www.w3.org/2000/svg">
<defs>{defs}<filter id="fblurH" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="6"/></filter></defs>
<g transform="translate({-X0*Z:.1f},{-Y0*Z:.1f}) scale({Z})">
<rect y="-200" width="1080" height="2320" fill="url(#gSkyG)"/>
<g transform="translate(860,930) scale(.55)"><circle r="200" fill="url(#gGlowC)" opacity=".55"/><circle r="86" fill="url(#gMoon)"/>
  <path d="M-30,-6 q10,-10 20,0 M14,-6 q10,-10 20,0" stroke="#9a6a20" stroke-width="6" fill="none" stroke-linecap="round"/>
  <path d="M-18,22 q16,14 32,0" stroke="#9a6a20" stroke-width="6" fill="none" stroke-linecap="round"/><ellipse cx="-44" cy="16" rx="12" ry="7" fill="#ffb08a" opacity=".6"/><ellipse cx="44" cy="16" rx="12" ry="7" fill="#ffb08a" opacity=".6"/></g>
{twinkles}
{cloud("cl0", 140, 760, .8)}{cloud("cl1", 700, 900, .6)}{cloud("cl2", 420, 990, .45)}
<g filter="url(#fblurH)"><ellipse cx="200" cy="1390" rx="720" ry="230" fill="url(#gHillW1)"/><ellipse cx="960" cy="1410" rx="680" ry="250" fill="url(#gHillW2)"/></g>
<rect x="0" y="1170" width="1080" height="260" fill="url(#gHaze)" opacity=".55"/>
<rect x="0" y="1420" width="1080" height="560" fill="url(#gGround)"/>
<path d="M0,1660 Q540,1620 1080,1660 L1080,1700 Q540,1670 0,1700Z" fill="#dcc394" opacity=".5"/>
<g id="motes">{motes}</g>
{lane_fence().split('<g id="fence">')[0]}
{leaf}{small_leaves}{breeze}
<g id="fence">{lane_fence().split('<g id="fence">')[1]}
{tufts}
{hut()}{glows}<g>{lights}</g>
{mithu}
{crate()}
{golu}
{bunny}
{speedv}
{arrive}
{cardg}
{mit}
{sparkle("sp0", *CARD_TIP, .8)}{sparkle("sp1", *CARD_GATE, .9)}{sparkle("sp2", *HAT_W, .9)}{sparkle("sp3", BND[0], BND[1]-170, .8)}{sparkle("sp4", GX, GY-440, .9)}
<rect id="sadtint" x="0" y="0" width="1080" height="2200" fill="#6a6ab8" opacity="0" style="mix-blend-mode:multiply"/>
</g>
</svg>'''
    css = """
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-latin-800-normal.woff2) format("woff2");font-weight:800}
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-devanagari-800-normal.woff2) format("woff2");font-weight:800;unicode-range:U+0900-097F,U+1CD0-1CF9,U+200C-200D,U+20A8,U+20B9,U+25CC,U+A830-A839,U+A8E0-A8FF}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#f6d6c2}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Baloo2,sans-serif}
#cam{position:absolute;inset:0}
#punch{position:absolute;inset:0;transform-origin:50% 60%}
#world{position:absolute;inset:0}
#ovl{position:absolute;inset:0}
.word{position:absolute;left:60px;width:860px;top:374px;text-align:center;line-height:1.08;white-space:nowrap}
.word .card{display:inline-block;background:rgba(255,246,232,.85);border-radius:48px;padding:8px 36px 14px}
.word .hi{font-size:118px;font-weight:800;-webkit-text-stroke:16px #fff;paint-order:stroke fill;text-shadow:0 10px 0 rgba(20,20,60,.22)}
.word .en{font-size:76px;font-weight:800;-webkit-text-stroke:14px #fff;paint-order:stroke fill;margin-top:4px;text-shadow:0 8px 0 rgba(20,20,60,.22)}
.word.sm{top:360px}
.word.sm .hi{font-size:78px}
.word.sm .en{font-size:52px}
.badge{position:absolute;top:296px;left:60px;padding:10px 24px;border-radius:40px;background:rgba(255,255,255,.94);color:#e65100;font-size:34px;font-weight:800;box-shadow:0 6px 0 rgba(20,20,60,.2)}
.num{position:absolute;top:664px;width:128px;padding:6px 0 8px;background:rgba(255,255,255,.95);border-radius:30px;text-align:center;font-weight:800;box-shadow:0 6px 0 rgba(20,20,60,.22)}
.num .d{font-size:84px;line-height:86px;color:#e65100}
.num .h{font-size:42px;line-height:46px;color:#6a1fc2}
.num .e{font-size:30px;line-height:34px;color:#1565c0}
"""
    fit = """
function fitWords(){ document.querySelectorAll('.word .card > div').forEach(function(el){
  if(!el.dataset.fs) el.dataset.fs = parseFloat(getComputedStyle(el).fontSize);
  var fs = +el.dataset.fs; el.style.fontSize = fs + 'px'; el.style.display='inline-block';
  while (el.offsetWidth > 760 && fs > 40) { fs -= 2; el.style.fontSize = fs + 'px'; }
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
print("ok", len(J), "DUR", DUR, "TIP", TIP)
