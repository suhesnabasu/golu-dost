"""Golu & Dost Ep 34 (header reused from Ep31)
Ep 31 — गोलू की पहेली #6: किसके पैरों के निशान? | Whose Footprints? (soft-3D glossy).
Golu's frosty winter MEADOW (Ep29 set: mango tree left with Mithu on the branch, Bunny on a stump) + the Ep13 round BUSH (frost-capped) right.
Prints plip in along the frost toward the bush; a MAGNIFIER BUBBLE shows each print big. Riddles: duck (Mithu answers), cow (kids; her bell →
Mithu's hat #24), puppy (Bunny asks "मेरी बारी?", waits, answers). Twist: the big round prints are Golu's own. Lesson, recap, bye, loop.
usage: python3 gen_episode.py <project dir>   (needs timing.json next to this file and <proj>/assets/lips.json)"""
import json, math, sys, os
PROJ = sys.argv[1]; BEAT = 0.5
HERE = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(f"{HERE}/timing.json")); DUR = T["DUR"]; D = T["D"]
CUE = dict((k, v) for k, v in T["CUES"])
lips = json.load(open(f"{PROJ}/assets/lips.json"))
END = lambda lid: CUE[lid] + D[lid]
def f(v): return f"{v:.3f}"

# ---- Golu v2 + Ep20 winter clothes (cap, sweater, sleeves, yellow mittens) — scarf + yellow knot + Ep26 scarf tail on top
exec(open(f"{HERE}/golu_rig_ep20.py").read())
for k in ('id="g-cap" opacity="0"', 'id="g-sweat" opacity="0"'):
    assert k in GOLU; GOLU = GOLU.replace(k, k.replace(' opacity="0"', ''))
GOLU = GOLU.replace('class="sleeve" opacity="0"', 'class="sleeve"').replace('class="gmit" opacity="0"', 'class="gmit"')
F3D = tsrc[tsrc.index('<filter id="f3d"'):tsrc.index('</filter>') + len('</filter>')]
MITHU = open(f"{HERE}/mithu_src.txt").read()
BUNNY = open(f"{HERE}/bunny_v2.svg.txt").read()
FLAP = '<path d="M-12,-238 l-34,58 l52,-30z" fill="#ff9a5c"/>'
assert FLAP in GOLU
TAIL = ('<path d="M-40,-232 C-62,-200 -78,-160 -92,-112 L-58,-104 C-50,-150 -36,-190 -22,-226Z" fill="url(#gScarfT)"/>'
        '<path d="M-90,-110 l-4,22 M-80,-108 l-2,22 M-70,-106 l0,22 M-60,-104 l2,20" stroke="#ff9a2a" stroke-width="6" stroke-linecap="round"/>'
        '<path d="M-48,-214 C-60,-186 -70,-160 -78,-128" stroke="#ffc27a" stroke-width="6" fill="none" stroke-linecap="round" opacity=".7"/>')
GOLU = GOLU.replace(FLAP, TAIL + FLAP, 1)

def lg(id_, stops, x2=0, y2=1):
    return f'<linearGradient id="{id_}" x1="0" y1="0" x2="{x2}" y2="{y2}">' + "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops) + '</linearGradient>'

import importlib.util as _iu
_sp = _iu.spec_from_file_location("oonie", "/home/claude/golu_pipeline/oonie.py"); OO = _iu.module_from_spec(_sp); _sp.loader.exec_module(OO)
defs = ns["defs"] + F3D + OO.DEFS + "".join([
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
    rg("gSunG", [(0, "#fffbe6"), (.5, "#ffe08a"), (1, "#ffb84a")], "40%", "38%", "65%"),
    rg("gHalo", [(0, "#fff4cc"), (.45, "#fff0c088"), (1, "#fff0c000")], "50%", "50%", "50%"),
    rg("gHillW1", [(0, "#c6d8ef"), (1, "#9fb6dc")], "40%", "20%", "80%"),
    rg("gHillW2", [(0, "#d4dcef"), (1, "#aab8dc")], "60%", "20%", "80%"),
    rg("gScarfT", [(0, "#ffb055"), (.55, "#ff8a1a"), (1, "#e8590c")], "40%", "30%", "80%"),
    rg("gCanopy", [(0, "#a8e88a"), (.55, "#4fae5a"), (1, "#2c7a3e")], "38%", "30%", "75%"),
    rg("gStumpTop", [(0, "#f3d6a6"), (1, "#c99a62")], "50%", "50%", "60%"),
    rg("gBush", [(0, "#9ee28a"), (.55, "#4fa35b"), (1, "#2f7a3c")], "40%", "30%", "75%"),
    rg("gBush2", [(0, "#8ad47a"), (.6, "#3f9450"), (1, "#276a34")], "40%", "30%", "75%"),
    rg("gCow", [(0, "#ffffff"), (.6, "#fff4e0"), (1, "#e6d2b0")], "38%", "30%", "75%"),
    rg("gMuz", [(0, "#ffd9e4"), (1, "#f2a0b8")], "40%", "30%", "75%"),
    rg("gHorn", [(0, "#fffbe6"), (1, "#e8cf8a")], "35%", "30%", "75%"),
    rg("gDuck", [(0, "#fff8c0"), (.55, "#ffd84d"), (1, "#f0b000")], "38%", "30%", "75%"),
    rg("gDBeak", [(0, "#ffc08a"), (.6, "#ff8a3d"), (1, "#e0601a")], "38%", "30%", "75%"),
    rg("gPup", [(0, "#fff4e0"), (.55, "#f3d2a2"), (1, "#d79a5a")], "38%", "30%", "75%"),
    rg("gPupEar", [(0, "#d99a62"), (1, "#8a5228")], "40%", "30%", "80%"),
    rg("gBell", [(0, "#fff6b8"), (.5, "#ffcf3a"), (1, "#c98a0a")], "38%", "28%", "78%"),
    rg("gPrint", [(0, "#5e9a4c"), (.7, "#78b060"), (1, "#93c47a")], "50%", "45%", "60%"),
    rg("gLens", [(0, "#ffffff"), (.7, "#f4f9ff"), (1, "#dcebfb")], "42%", "38%", "70%"),
    rg("gHay", [(0, "#fff2b0"), (.5, "#f6cf5c"), (1, "#c98f2a")], "40%", "28%", "78%"),
    rg("gHead", [(0, "#fffaf0"), (1, "#efdcbc")], "40%", "35%", "75%"),
    lg("gDhol", [(0, "#e8795a"), (.5, "#c9462e"), (1, "#8e2a1e")]),
    lg("gWood", [(0, "#c98a4e"), (1, "#9a6236")]),
    lg("gSkyM", [(0, "#a9cdee"), (.6, "#dcebfa"), (1, "#f3f7ff")]),
    lg("gHaze", [(0, "#ffffff00"), (.5, "#ffffffcc"), (1, "#ffffff00")]),
    lg("gGrass", [(0, "#cfe8b4"), (.5, "#a9d48c"), (1, "#8cc070")]),
    lg("gBark", [(0, "#a8744a"), (1, "#7a4e2e")], 1, 0),
    lg("gHandle", [(0, "#c98a4e"), (1, "#8a5a30")], 1, 0),
])



# ================= Ep34 — गोलू की कविता #9: Old MacDonald Had a Farm / जानवरों की आवाज़ =================
# Golu's frosty winter BACKYARD FARM corner: mango tree left (Mithu on the branch), golden HAYSTACK right (Ep19)
# with the animals popping up behind it one at a time (cow + bell, duck, puppy, Oonie), Bunny + dholak on the stump.
Z, X0, Y0 = 1.2, 100, 330
def SC(x, y): return (x - X0) * Z, (y - Y0) * Z
GX, GY, GS = 360, 1730, .74
BUN = (566, 1660); BS = .5
MI = (300, 1176); MS = .7
HAT_W = (MI[0] + 14 * MS, MI[1] - 252 * MS)
HX, HY, HS = 810, 1575, .8                   # haystack centre + scale (top of the dome ≈ HY-242*HS = 1381)
BX, BY = HX, HY
AS = .74
AH = 1650                                    # hidden spot (head centre) behind the hay
UP = {"cow": 1332, "duck": 1318, "pup": 1330, "oon": 1300}
OS = .5                                      # Oonie scale
CLIPY = 1450
BELL_L = (84, -150)
SIGN = (700, 1812)
STRAW_W = (HX + 165 * HS, HY - 200 * HS)           # world point where the straw tuft leaves the hay top

WORDS = [
    ("wHook", "कौन बोला?", "Who said that?", "#6a1fc2"),
    ("wSing", "चलो, गाएँ!", "Let's sing!", "#c2185b"),
    ("wFarm", "खेत", "Farm", "#2e7d32"),
    ("wCow", "गाय", "Cow", "#8a4b2a"),
    ("wMoo", "म्बाँ-म्बाँ", "Moo-moo", "#8a4b2a"),
    ("wDuck", "बत्तख · क्वैक-क्वैक", "Duck · quack", "#d88a00"),
    ("wPup", "पिल्ला · भौं-भौं", "Puppy · woof", "#b85c00"),
    ("wHat", "मेरी टोपी!", "My hat!", "#2e7d32"),
    ("wSheep", "भेड़ · मैं-मैं", "Sheep · baa", "#4a4f8a"),
    ("wCow2", "गाय · म्बाँ", "Cow · moo", "#8a4b2a"),
    ("wTwist", "हिंदी: म्बाँ", "English: Moo", "#6a1fc2"),
    ("wWho", "किसकी क्या आवाज़?", "Who says what?", "#1e64d0"),
    ("wYou", "तुम बोलो! ❓", "You say it!", "#e65100"),
    ("wEle", "हाथी · पूँ-पूँ!", "Elephant · toot!", "#1e64d0"),
    ("wBye", "कल फिर मिलेंगे!", "See you tomorrow!", "#6a1fc2"),
]
E4P = [("ep1", "क्वैक-क्वैक", "Quack", "#d88a00"), ("ep2", "भौं-भौं", "Woof", "#b85c00"), ("ep3", "मैं-मैं", "Baa", "#4a4f8a")]
RECAP = [("rc1", "गाय · म्बाँ", "Cow · moo", "#8a4b2a"), ("rc2", "बत्तख · क्वैक", "Duck · quack", "#d88a00"),
         ("rc3", "पिल्ला · भौं-भौं", "Puppy · woof", "#b85c00"), ("rc4", "भेड़ · मैं-मैं", "Sheep · baa", "#4a4f8a")]
def overlays():
    w = '<div class="badge">गोलू की कविता #9 · Golu\'s Rhymes</div>'
    for i, hi, en, hc in WORDS:
        hi = hi.replace("❓", '<span class="q">?</span>')
        w += f'<div class="word" id="{i}"><div class="card"><div class="hi" style="color:{hc}">{hi}</div><div class="en" style="color:#1565c0">{en}</div></div></div>'
    w += '<div id="e4p" class="prow">' + "".join(f'<div class="pill" id="{i}"><div class="phi" style="color:{c}">{hi}</div><div class="pen">{en}</div></div>' for i, hi, en, c in E4P) + '</div>'
    w += '<div id="recap">' + "".join(f'<div class="pill rp" id="{i}"><div class="phi" style="color:{c}">{hi}</div><div class="pen">{en}</div></div>' for i, hi, en, c in RECAP) + '</div>'
    return w

# ---------------- art ----------------
def eyes(x, y, r=17):
    return "".join(f'<g class="apup"><ellipse cx="{sx*x}" cy="{y}" rx="{r}" ry="{r*1.25:.1f}" fill="#2a1d3a"/><circle cx="{sx*x+r*.35:.1f}" cy="{y-r*.45:.1f}" r="{r*.38:.1f}" fill="#fff"/><circle cx="{sx*x-r*.3:.1f}" cy="{y+r*.35:.1f}" r="{r*.16:.1f}" fill="#fff"/></g>' for sx in (-1, 1))
def blush(x, y): return f'<ellipse cx="{-x}" cy="{y}" rx="20" ry="12" fill="#ff9eb1" opacity=".75"/><ellipse cx="{x}" cy="{y}" rx="20" ry="12" fill="#ff9eb1" opacity=".75"/>'
def happy_eyes(x, y): return f'<path d="M{-x-18},{y+4} q18,-24 36,0 M{x-18},{y+4} q18,-24 36,0" stroke="#2a1d3a" stroke-width="8" fill="none" stroke-linecap="round"/>'
BELL = ('<path d="M-4,-30 q-20,-18 -26,-2 q8,10 26,6 M4,-30 q20,-18 26,-2 q-8,10 -26,6" fill="#e8434f"/><circle cx="0" cy="-28" r="7" fill="#c62f3c"/>'
        '<path d="M-22,14 C-22,-24 22,-24 22,14 L28,22 L-28,22Z" fill="url(#gBell)"/><circle cx="0" cy="26" r="7" fill="#b07a10"/>'
        '<path d="M-12,-8 q-4,10 -4,20" stroke="#fffbe0" stroke-width="5" fill="none" stroke-linecap="round" opacity=".8"/>')
DUCK = ('<g id="duck"><g id="dk-in">'
        '<path d="M-6,-92 q-14,-40 6,-56 q4,26 10,52Z" fill="url(#gDuck)"/><path d="M8,-94 q10,-36 30,-40 q-12,22 -14,44Z" fill="url(#gDuck)"/>'
        '<ellipse cx="0" cy="0" rx="100" ry="96" fill="url(#gDuck)"/>' + eyes(38, -20, 16) + blush(66, 26) +
        '<ellipse cx="0" cy="34" rx="58" ry="22" fill="url(#gDBeak)"/><ellipse cx="0" cy="48" rx="46" ry="14" fill="#e0601a"/>'
        '<ellipse cx="-18" cy="26" rx="18" ry="6" fill="#fff" opacity=".45"/><ellipse cx="-40" cy="-56" rx="24" ry="10" fill="#fff" opacity=".5"/>'
        '<g id="duckwings"><g id="dwL"><ellipse cx="-104" cy="70" rx="22" ry="40" fill="url(#gDuck)" transform="rotate(30 -104 70)"/></g>'
        '<g id="dwR"><ellipse cx="104" cy="70" rx="22" ry="40" fill="url(#gDuck)" transform="rotate(-30 104 70)"/></g></g></g></g>')
COW = ('<g id="cow">'
       '<path d="M-60,-84 C-96,-110 -110,-150 -92,-172 C-80,-140 -60,-122 -30,-100Z" fill="url(#gHorn)"/>'
       '<path d="M60,-84 C96,-110 110,-150 92,-172 C80,-140 60,-122 30,-100Z" fill="url(#gHorn)"/>'
       f'<g id="cowbell" transform="translate({BELL_L[0]},{BELL_L[1]+22}) scale(.9)">{BELL}</g>'
       '<ellipse cx="-128" cy="-44" rx="52" ry="24" fill="url(#gCow)" transform="rotate(-20 -128 -44)"/><ellipse cx="-130" cy="-44" rx="30" ry="12" fill="#f5b0c4" transform="rotate(-20 -130 -44)"/>'
       '<ellipse cx="128" cy="-44" rx="52" ry="24" fill="url(#gCow)" transform="rotate(20 128 -44)"/><ellipse cx="130" cy="-44" rx="30" ry="12" fill="#f5b0c4" transform="rotate(20 130 -44)"/>'
       '<ellipse cx="0" cy="0" rx="104" ry="112" fill="url(#gCow)"/>'
       '<path d="M30,-96 C70,-100 92,-60 76,-30 C56,-20 34,-44 30,-96Z" fill="#6b4f3f"/><ellipse cx="-62" cy="-30" rx="22" ry="16" fill="#6b4f3f"/>'
       '<g id="cw-eyes">' + eyes(40, -28, 17) + '</g><g id="cw-happy" opacity="0">' + happy_eyes(40, -28) + '</g>' + blush(72, 14) +
       '<ellipse cx="0" cy="56" rx="82" ry="52" fill="url(#gMuz)"/><ellipse cx="-30" cy="52" rx="11" ry="15" fill="#b05470"/><ellipse cx="30" cy="52" rx="11" ry="15" fill="#b05470"/>'
       '<path d="M-24,84 q24,14 48,0" stroke="#7a2140" stroke-width="5" fill="none" stroke-linecap="round"/>'
       '<ellipse cx="-44" cy="-70" rx="26" ry="10" fill="#fff" opacity=".6"/></g>')
PUP = ('<g id="pup">'
       '<g id="pEarL"><ellipse cx="-104" cy="6" rx="36" ry="76" fill="url(#gPupEar)" transform="rotate(16 -104 6)"/></g>'
       '<g id="pEarR"><ellipse cx="104" cy="6" rx="36" ry="76" fill="url(#gPupEar)" transform="rotate(-16 104 6)"/></g>'
       '<ellipse cx="0" cy="0" rx="108" ry="100" fill="url(#gPup)"/>'
       '<ellipse cx="42" cy="-22" rx="40" ry="34" fill="#d99a5e" opacity=".85"/>'
       '<ellipse cx="0" cy="42" rx="62" ry="44" fill="#fff6e6"/>' + eyes(42, -16, 17) + blush(70, 26) +
       '<ellipse cx="0" cy="22" rx="22" ry="15" fill="#4a2e2a"/><ellipse cx="-7" cy="17" rx="7" ry="4" fill="#fff" opacity=".7"/>'
       '<path d="M0,36 q-14,18 -28,6 M0,36 q14,18 28,6" stroke="#4a2e2a" stroke-width="5" fill="none" stroke-linecap="round"/>'
       '<g id="pup-tongue" opacity="0"><ellipse cx="0" cy="58" rx="13" ry="15" fill="#ff7a9a"/></g>'
       '<ellipse cx="-46" cy="-62" rx="26" ry="10" fill="#fff" opacity=".6"/></g>')


STRAW = ('<path d="M-6,8 l-26,-46 M-2,6 l-10,-52 M2,6 l6,-56 M6,8 l22,-48 M0,8 l-2,-58" stroke="#f6cf5c" stroke-width="9" stroke-linecap="round"/>'
         '<path d="M-3,4 l-18,-40 M4,4 l16,-40" stroke="#fff3b8" stroke-width="5" stroke-linecap="round"/>'
         '<rect x="-16" y="-2" width="32" height="14" rx="7" fill="#e8434f"/><rect x="-12" y="0" width="12" height="4" rx="2" fill="#fff" opacity=".6"/>')
HAT = f'<g id="m-hat" opacity="0"><g transform="translate(14,-262) rotate(-8) scale(1.5)">{STRAW}</g></g>'
MITHU = MITHU.replace('<g id="m-beak">', HAT + '<g id="m-beak">', 1)
assert MITHU.count('id="m-hat"') == 1

def dholak():
    return ('<g id="dhol" transform="translate(0,-62)"><ellipse cx="0" cy="44" rx="100" ry="10" fill="#000" opacity=".12"/>'
            '<path d="M-78,-34 Q0,-46 78,-34 Q92,0 78,34 Q0,46 -78,34 Q-92,0 -78,-34Z" fill="url(#gDhol)"/>'
            '<path d="M-70,-30 L-40,30 L-10,-30 L20,30 L50,-30 L74,26" stroke="#ffe6a8" stroke-width="5" fill="none" stroke-linejoin="round"/>'
            '<ellipse cx="-80" cy="0" rx="14" ry="36" fill="url(#gHead)"/><ellipse cx="80" cy="0" rx="14" ry="36" fill="url(#gHead)"/>'
            '<path d="M-60,-28 Q0,-38 60,-28" stroke="#fff" stroke-width="6" fill="none" opacity=".4" stroke-linecap="round"/></g>')
BUNNY = BUNNY.replace('<g id="b-armL">', dholak() + '<g id="b-armL">', 1)
assert BUNNY.count('id="dhol"') == 1

def haystack():
    import random
    s = '<path d="M-262,205 C-280,-10 -190,-238 0,-242 C190,-238 280,-10 262,205Z" fill="url(#gHay)"/>'
    R = random.Random(34)
    for _ in range(50):
        x = R.uniform(-215, 215); y = R.uniform(-190, 180)
        if (x / 250) ** 2 + ((y + 10) / 230) ** 2 > .9: continue
        a = R.uniform(-35, 35); l = R.uniform(30, 60); c = R.choice(["#fff3b8", "#e3ad3e", "#ffe27a", "#d39a30"])
        s += f'<path d="M{x:.0f},{y:.0f} l{l*math.sin(math.radians(a)):.0f},{-l*math.cos(math.radians(a)):.0f}" stroke="{c}" stroke-width="5" stroke-linecap="round" opacity=".8"/>'
    s += "".join(f'<path d="M{x},{y} l{dx},-34" stroke="#f6cf5c" stroke-width="7" stroke-linecap="round"/>' for x, y, dx in [(-170, -150, -14), (-90, -222, -6), (10, -238, 4), (110, -214, 10), (190, -140, 16)])
    s += '<path d="M-150,-180 C-80,-246 80,-246 150,-180 C80,-200 -80,-200 -150,-180Z" fill="#ffffff" opacity=".7"/>'
    s += '<ellipse cx="-110" cy="-110" rx="46" ry="20" fill="#fff" opacity=".35" transform="rotate(-35 -110 -110)"/>'
    puff = "".join(f'<path d="M{x},{-230+y} l{dx},-26" stroke="#ffd95a" stroke-width="6" stroke-linecap="round"/>' for x, y, dx in [(-130, 20, -10), (-40, -10, 6), (60, 0, -8), (140, 30, 12), (0, 10, 2)])
    return (f'<ellipse cx="{HX}" cy="{HY+205*HS:.0f}" rx="{280*HS:.0f}" ry="20" fill="#3a5a2a" opacity=".22"/>'
            f'<g transform="translate({HX},{HY}) scale({HS})"><g id="hay"><g filter="url(#f3d)">{s}</g></g><g id="hpuff" opacity="0">{puff}</g>'
            f'<g id="strawHay" transform="translate(165,-196) rotate(22) scale(1.2)">{STRAW}</g></g>')

def sign():
    x, y = SIGN
    return (f'<g transform="translate({x},{y})"><g id="sign"><rect x="-8" y="-20" width="16" height="90" rx="6" fill="url(#gWood)"/>'
            '<rect x="-92" y="-104" width="184" height="92" rx="20" fill="url(#gWood)"/><rect x="-80" y="-94" width="160" height="72" rx="14" fill="#f3d6a6"/>'
            '<text x="0" y="-66" text-anchor="middle" font-family="Baloo2" font-weight="800" font-size="34" fill="#2e7d32">खेत</text>'
            '<text x="0" y="-32" text-anchor="middle" font-family="Baloo2" font-weight="800" font-size="28" fill="#1565c0">Farm</text>'
            '<path d="M-70,-100 q70,-12 140,0" stroke="#fff" stroke-width="6" fill="none" opacity=".5" stroke-linecap="round"/></g></g>')
OONIE = OO.oonie()

def mango_tree():
    x = 190
    canopy = "".join(f'<circle cx="{x+dx}" cy="{1060+dy}" r="{r}" fill="url(#gCanopy)"/>' for dx, dy, r in
                     [(-120, 60, 120), (110, 50, 125), (0, -40, 150), (-60, 120, 110), (80, 130, 105), (0, 80, 130)])
    frost = "".join(f'<path d="M{x+dx-40},{1060+dy-r+14} q40,-22 80,0" stroke="#ffffff" stroke-width="12" fill="none" stroke-linecap="round" opacity=".75"/>'
                    for dx, dy, r in [(-120, 60, 120), (110, 50, 125), (0, -40, 150)])
    mangos = "".join(f'<ellipse cx="{x+dx}" cy="{1060+dy}" rx="16" ry="21" fill="#7cc24a" transform="rotate(-18 {x+dx} {1060+dy})"/>' for dx, dy in ((-130, 150), (60, 170)))
    return (f'<g id="tree"><ellipse cx="{x}" cy="1660" rx="150" ry="20" fill="#3a5a2a" opacity=".22"/>'
            f'<path d="M{x-40},1660 C{x-30},1500 {x-30},1350 {x-20},1180 L{x+24},1180 C{x+30},1350 {x+36},1500 {x+52},1660Z" fill="url(#gBark)"/>'
            f'<path d="M{x+10},1300 C{x+60},1260 {x+110},1230 {MI[0]+40},1196" stroke="url(#gBark)" stroke-width="30" fill="none" stroke-linecap="round"/>'
            f'{canopy}{frost}{mangos}</g>')

def stump():
    x, y = BUN
    return (f'<g><ellipse cx="{x}" cy="{y+70}" rx="92" ry="15" fill="#3a5a2a" opacity=".22"/>'
            f'<path d="M{x-62},{y} L{x-70},{y+66} Q{x},{y+80} {x+70},{y+66} L{x+62},{y}Z" fill="url(#gBark)"/>'
            f'<ellipse cx="{x}" cy="{y}" rx="62" ry="18" fill="url(#gStumpTop)"/><ellipse cx="{x}" cy="{y}" rx="34" ry="9" fill="none" stroke="#b0844e" stroke-width="3"/></g>')

def sparkle(id_, x, y, sc=1.0):
    st = "".join(f'<path d="M0,-34 L8,-8 L34,0 L8,8 L0,34 L-8,8 L-34,0 L-8,-8Z" fill="#fff6b0" transform="translate({dx},{dy}) scale({s})"/>' for dx, dy, s in [(0, 0, 1), (-62, 30, .55), (58, 36, .5), (30, -50, .4), (-40, -44, .35)])
    return f'<g transform="translate({x:.0f},{y:.0f}) scale({sc})"><g id="{id_}" class="spk">{st}</g></g>'


# ---------------- timeline helpers ----------------
J = []
def tl(s): J.append(s)
def word_in(i, t, punch=True):
    tl(f'tl.fromTo("#{i}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.35,ease:"back.out(1.5)",immediateRender:false}},{f(t)});')
    if punch: tl(f'tl.fromTo("#punch",{{scale:1}},{{scale:1.03,duration:.15,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def word_out(i, t): tl(f'tl.to("#{i}",{{opacity:0,scale:.6,duration:.18,ease:"power2.in"}},{f(t)});')
def card(i, t0, t1, punch=True): word_in(i, t0, punch); word_out(i, t1 - .18)
def happy(t0, t1):
    tl(f'tl.set("#g-eyes",{{opacity:0}},{f(t0)}); tl.set("#g-happy",{{opacity:1}},{f(t0)}); tl.set("#g-eyes",{{opacity:1}},{f(t1)}); tl.set("#g-happy",{{opacity:0}},{f(t1)});')
def bhappy(t0, t1):
    tl(f'tl.set("#b-eyes",{{opacity:0}},{f(t0)}); tl.set("#b-happy",{{opacity:1}},{f(t0)}); tl.set("#b-eyes",{{opacity:1}},{f(t1)}); tl.set("#b-happy",{{opacity:0}},{f(t1)});')
def look(x, t, y=0): tl(f'tl.to("#gwrap .pup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def blook(x, t, y=0): tl(f'tl.to(".bpup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def mlook(x, t, y=0):
    x, y = max(-5, min(5, round(x * .3, 1))), max(-5, min(5, round(y * .3, 1)))   # Ep34 QA: keep the pupil on the eye white
    tl(f'tl.to(".mpup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def trunk(rot, t, d=.25, ease="back.out(2)"): tl(f'tl.to("#g-trunk",{{rotation:{rot},svgOrigin:"0 -352",duration:{d},ease:"{ease}"}},{f(t)});')
def mithu_talk(t, dur):
    n = max(1, int(round(dur / 0.5)))
    tl(f'tl.to("#m-head",{{rotation:-10,svgOrigin:"18 -140",duration:.25,yoyo:true,repeat:{2*n-1},ease:"sine.inOut"}},{f(t)});')
    tl(f'tl.to("#m-jaw",{{y:8,duration:.125,yoyo:true,repeat:{4*n-1}}},{f(t)});')
    tl(f'tl.to("#m-all",{{y:-22,duration:.25,yoyo:true,repeat:{2*n-1},ease:"power2.out"}},{f(t)});')
def mtalk(lid): mithu_talk(CUE[lid], D[lid])
def m_wing(t, n=3): tl(f'tl.to("#m-wing",{{rotation:-30,svgOrigin:"-24 -140",duration:.12,yoyo:true,repeat:{2*n-1}}},{f(t)});')
def garm(side, rot, t, d=.25, ease="back.out(2)"):
    sel, o = ("#g-armR", "128 -226") if side == "R" else ("#g-armL", "-128 -226")
    tl(f'tl.to("{sel}",{{rotation:{rot},svgOrigin:"{o}",duration:{d},ease:"{ease}"}},{f(t)});')
def barm(side, rot, t, d=.22, ease="back.out(2)"):
    sel, o = ("#b-armL", "-60 -148") if side == "L" else ("#b-armR", "60 -148")
    tl(f'tl.to("{sel}",{{rotation:{rot},svgOrigin:"{o}",duration:{d},ease:"{ease}"}},{f(t)});')
def g_hop(t, h=26): tl(f'tl.fromTo("#rgolu",{{y:0}},{{y:{-h},duration:.16,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def g_nod(t): tl(f'tl.fromTo("#g-head",{{y:0}},{{y:14,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{f(t)});')
def b_hop(t, h=40, d=.18): tl(f'tl.fromTo("#rbunny",{{y:0}},{{y:{-h},duration:{d},yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def bunny_cheer(t, hold=.8):
    barm("L", 120, t, .18); barm("R", -120, t + .06, .18)
    barm("L", 0, t + hold, .3, "power2.inOut"); barm("R", 0, t + hold + .06, .3, "power2.inOut")
def tfr(x, y, r=0, s=1.0): return f"translate({x:.1f},{y:.1f}) rotate({r:.1f}) scale({s:.3f})"
def fly(sel, t, p0, p1, r0, r1, s0, s1, d=.6, mid=None, hide=True):
    mid = mid or ((p0[0] + p1[0]) / 2, min(p0[1], p1[1]) - 150)
    tl(f'tl.set("{sel}",{{opacity:1}},{f(t)});')
    tl(f'tl.fromTo("{sel}",{{attr:{{transform:"{tfr(*p0, r0, s0)}"}}}},{{attr:{{transform:"{tfr(*mid, (r0+r1)/2, (s0+s1)/2)}"}},duration:{d/2},ease:"power2.out",immediateRender:false}},{f(t)});')
    tl(f'tl.fromTo("{sel}",{{attr:{{transform:"{tfr(*mid, (r0+r1)/2, (s0+s1)/2)}"}}}},{{attr:{{transform:"{tfr(*p1, r1, s1)}"}},duration:{d/2},ease:"power2.in",immediateRender:false}},{f(t+d/2)});')
    if hide: tl(f'tl.set("{sel}",{{opacity:0}},{f(t+d)});')
def sparkle_at(k, t):
    tl(f'tl.fromTo("#sp{k}",{{opacity:0,scale:.3}},{{opacity:1,scale:1.15,transformOrigin:"50% 50%",duration:.25,ease:"back.out(2)",immediateRender:false}},{f(t)}); tl.to("#sp{k}",{{opacity:0,scale:1.4,duration:.35}},{f(t+.45)});')
# animals: #a<k> moved in y only (relative to the hidden spot)


# ---------------- Ep34 helpers ----------------
def a_move(k, t, up, d=.35, ease="back.out(1.8)"):
    dy = UP[k] - AH
    y0, y1 = (0, dy) if up else (dy, 0)
    tl(f'tl.fromTo("#a{k}",{{y:{y0}}},{{y:{y1},duration:{d},ease:"{ease if up else "power2.in"}",immediateRender:false}},{f(t)});')
def a_turn(k, t, a, d=.14):
    tl(f'tl.to("#a{k}i",{{rotation:{a},transformOrigin:"50% 80%",duration:{d},ease:"back.out(2)"}},{f(t)});')
def a_wiggle(k, t, n=4, a=6):
    tl(f'tl.fromTo("#a{k}i",{{rotation:0}},{{rotation:{a},transformOrigin:"50% 80%",duration:.12,yoyo:true,repeat:{n-1},ease:"sine.inOut",immediateRender:false}},{f(t)});')
def hay_shake(t, n=6, a=3):
    tl(f'tl.fromTo("#hay",{{rotation:0}},{{rotation:{a},svgOrigin:"0 200",duration:.06,yoyo:true,repeat:{n-1},ease:"sine.inOut",immediateRender:false}},{f(t)});')
    tl(f'tl.set("#hay",{{rotation:0,svgOrigin:"0 200"}},{f(t + n*.06 + .01)});')
def hay_puff(t):
    tl(f'tl.fromTo("#hpuff",{{opacity:0,y:0}},{{opacity:1,y:-30,duration:.2,immediateRender:false}},{f(t)}); tl.to("#hpuff",{{opacity:0,y:-60,duration:.35}},{f(t+.2)});')
def duck_flap(t, n=6):
    tl(f'tl.fromTo("#dwL",{{rotation:0}},{{rotation:24,svgOrigin:"-90 40",duration:.12,yoyo:true,repeat:{n-1},immediateRender:false}},{f(t)}); tl.fromTo("#dwR",{{rotation:0}},{{rotation:-24,svgOrigin:"90 40",duration:.12,yoyo:true,repeat:{n-1},immediateRender:false}},{f(t+.06)});')
def pup_ears(t, n=6, tongue=None):
    tl(f'tl.fromTo("#pEarL",{{rotation:0}},{{rotation:10,svgOrigin:"-96 -50",duration:.12,yoyo:true,repeat:{n-1},immediateRender:false}},{f(t)}); tl.fromTo("#pEarR",{{rotation:0}},{{rotation:-10,svgOrigin:"96 -50",duration:.12,yoyo:true,repeat:{n-1},immediateRender:false}},{f(t+.06)});')
    if tongue: tl(f'tl.set("#pup-tongue",{{opacity:1}},{f(t)}); tl.set("#pup-tongue",{{opacity:0}},{f(tongue)});')
def cow_happy(t0, t1):
    tl(f'tl.set("#cw-eyes",{{opacity:0}},{f(t0)}); tl.set("#cw-happy",{{opacity:1}},{f(t0)}); tl.set("#cw-eyes",{{opacity:1}},{f(t1)}); tl.set("#cw-happy",{{opacity:0}},{f(t1)});')
def bell_ring(t):
    tl(f'tl.fromTo("#cowbell > *",{{rotation:0}},{{rotation:14,svgOrigin:"0 -28",duration:.08,yoyo:true,repeat:5,immediateRender:false}},{f(t)});')
def o_ears(t, droop, d=.3):
    l, r = (-22, 22) if droop else (8, -8)
    tl(f'tl.to("#l-earL",{{rotation:{l},svgOrigin:"-96 -8",duration:{d},ease:"power2.out"}},{f(t)}); tl.to("#l-earR",{{rotation:{r},svgOrigin:"96 -8",duration:{d},ease:"power2.out"}},{f(t+.05)});')
def o_happy(t0, t1):
    tl(f'tl.set("#l-eyes",{{opacity:0}},{f(t0)}); tl.set("#l-happy",{{opacity:1}},{f(t0)}); tl.set("#l-eyes",{{opacity:1}},{f(t1)}); tl.set("#l-happy",{{opacity:0}},{f(t1)});')
def b_drum(t, hold, fast=True):
    st = .09 if fast else .14; k, tt = 0, t
    while tt < t + hold - st:
        barm("L", 50 if k % 2 == 0 else 18, tt, st, "power1.inOut"); barm("R", -18 if k % 2 == 0 else -50, tt, st, "power1.inOut"); tt += st; k += 1
    barm("L", 0, tt, .2); barm("R", 0, tt, .2)
def g_dance(t, hold, arms=True):
    n = max(1, int(round(hold / BEAT)))
    for k in range(n):
        tl(f'tl.to("#lean",{{rotation:{6 if k%2==0 else -6},svgOrigin:"0 0",duration:{BEAT*.9:.2f},ease:"sine.inOut"}},{f(t+k*BEAT)});')
        if arms: garm("L", 100 if k % 2 == 0 else 55, t + k * BEAT, .25); garm("R", -55 if k % 2 == 0 else -100, t + k * BEAT + .04, .25)
    tl(f'tl.to("#lean",{{rotation:0,svgOrigin:"0 0",duration:.25}},{f(t+n*BEAT)});')
    if arms: garm("L", 0, t + n * BEAT, .25, "power2.inOut"); garm("R", 0, t + n * BEAT + .04, .25, "power2.inOut")
def m_sway(t, hold):
    tl(f'tl.to("#m-all",{{rotation:10,svgOrigin:"0 0",duration:{BEAT/2},yoyo:true,repeat:{max(1,int(hold/BEAT*2)//2*2-1)},ease:"sine.inOut"}},{f(t)});')
def sign_bounce(t):
    tl(f'tl.fromTo("#sign",{{rotation:0}},{{rotation:6,svgOrigin:"0 70",duration:.12,yoyo:true,repeat:3,ease:"sine.inOut",immediateRender:false}},{f(t)});')
HOOK = dict(lean=5, tr=26)
def g_pose_hook(t, d=.35, ease="power2.out", instant=False):
    if instant:
        tl(f'tl.set("#lean",{{rotation:{HOOK["lean"]},svgOrigin:"0 0"}},{f(t)}); tl.set("#g-trunk",{{rotation:{HOOK["tr"]},svgOrigin:"0 -352"}},{f(t)}); tl.set("#gwrap .pup",{{x:22,y:-6}},{f(t)});')
        return
    tl(f'tl.to("#lean",{{rotation:{HOOK["lean"]},svgOrigin:"0 0",duration:{d},ease:"{ease}"}},{f(t)});')
    trunk(HOOK["tr"], t, d, ease); look(22, t, -6)
def unlean(t): tl(f'tl.to("#lean",{{rotation:0,svgOrigin:"0 0",duration:.35,ease:"power2.out"}},{f(t)});')

def build():
    tl('gsap.set(".word",{opacity:0,scale:.3}); gsap.set(".spk",{opacity:0}); gsap.set(".pill",{opacity:0,scale:.3});')
    tl('gsap.set("#g-trunk",{svgOrigin:"0 -352",rotation:-30}); gsap.set("#g-ear",{svgOrigin:"-90 -380"}); gsap.set("#g-ear2",{svgOrigin:"90 -380"});')
    tl('gsap.set("#b-earL",{svgOrigin:"-40 -300"}); gsap.set("#b-earR",{svgOrigin:"44 -300"}); gsap.set("#flyStraw",{opacity:0});')
    nb = int(DUR / BEAT)
    tl(f'tl.to("#g-body",{{scaleY:.955,scaleX:1.022,svgOrigin:"0 0",duration:{BEAT/2},yoyo:true,repeat:{nb*2-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#g-head",{{y:6,rotation:1.5,svgOrigin:"0 -240",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.1);')
    tl(f'tl.to("#m-wing",{{rotation:-6,svgOrigin:"-24 -140",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#mbob",{{y:-8,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.2);')
    tl(f'tl.to("#b-head",{{rotation:3,svgOrigin:"0 -150",duration:{BEAT},yoyo:true,repeat:{nb-3},ease:"sine.inOut"}},0.15);')
    for i, d in enumerate([50, -40, 30]): tl(f'tl.fromTo("#cl{i}",{{x:0}},{{x:{d},duration:{DUR},ease:"none"}},0);')
    tl(f'tl.fromTo("#sunglow",{{opacity:.7}},{{opacity:1,duration:{DUR},ease:"none"}},0);')
    tl(f'tl.fromTo("#motes",{{y:0}},{{y:-60,duration:{DUR},ease:"none"}},0);')
    for k in range(int(DUR / 3)):
        t = 2.6 + k * 3.0
        if t > DUR - 1.5: break
        tl(f'tl.fromTo("#g-ear",{{rotation:0}},{{rotation:-8,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{t:.2f}); tl.fromTo("#g-ear2",{{rotation:0}},{{rotation:8,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{t+.12:.2f});')
    # ===== HOOK (frame 1): Golu leans toward the shaking haystack; card "कौन बोला?"
    g_pose_hook(0, instant=True)
    tl('tl.set("#wHook",{opacity:1,scale:.92},0); tl.to("#wHook",{scale:1,duration:.3,ease:"back.out(3)"},0.02);')
    tl('tl.set(".bpup",{x:14,y:-4},0); tl.set(".mpup",{x:4.8,y:3.6},0);')
    hay_shake(0.0, 8, 3); hay_shake(1.0, 6, 2.5)
    tl(f'tl.fromTo("#g-ear",{{rotation:0}},{{rotation:-16,duration:.15,yoyo:true,repeat:1,immediateRender:false}},0.4); tl.fromTo("#g-ear2",{{rotation:0}},{{rotation:16,duration:.15,yoyo:true,repeat:1,immediateRender:false}},0.5);')
    word_out("wHook", T["pop"] + .5)
    pp = T["pop"]
    a_move("cow", pp, True, .4, "back.out(1.6)"); hay_shake(pp - .05, 5, 4); sparkle_at(1, pp + .15); bell_ring(pp + .35)
    mtalk("h2"); m_wing(CUE["h2"], 3); mlook(18, CUE["h2"], 14)
    look(26, pp, -20); blook(26, pp, -16)
    # Golu laughs "हा-हा! चलो, गाएँ!", Bunny drums
    c1 = CUE["c1"]
    unlean(c1); happy(c1, END("c1")); trunk(-44, c1, .22); trunk(-30, END("c1"), .3, "power2.inOut"); g_hop(c1 + .05, 22)
    card("wSing", c1, CUE["v1"] + .3)
    cow_happy(c1, END("c1")); b_drum(c1 + .2, D["c1"] - .2)
    a_move("cow", T["cowdown"], False, .3)
    # ===== HINDI VERSE
    v1 = CUE["v1"]
    card("wFarm", v1 + .3, CUE["v2"] + .1); sign_bounce(v1 + .3); sign_bounce(v1 + 1.3)
    g_dance(v1, D["v1"] - .1); b_drum(v1, D["v1"] - .1, False); m_sway(v1, D["v1"])
    look(20, v1, -10); blook(20, v1, -10)
    cw = T["cow"]
    a_move("cow", cw - .1, True); hay_shake(cw - .15, 5); sparkle_at(1, cw); bell_ring(cw + .3)
    card("wCow", cw, CUE["v3"] + .1); look(26, cw, -22); blook(26, cw, -18)
    v3 = CUE["v3"]; dv = D["v3"] / 4
    card("wMoo", v3 + .1, END("v3") + .1)
    for j in range(4): a_turn("cow", v3 + j * dv + .05, -9 if j % 2 == 0 else 9)
    a_turn("cow", END("v3"), 0); cow_happy(v3, END("v3")); g_dance(v3, D["v3"], arms=False)
    # duck (Bunny sings)
    a_move("cow", CUE["v4"] - .3, False, .28)
    dk = T["duck"]
    a_move("duck", dk, True); hay_shake(dk - .05, 5); sparkle_at(1, dk + .1); duck_flap(dk + .35, 8)
    card("wDuck", dk + .05, END("v4") + .15); bhappy(CUE["v4"], END("v4")); b_hop(CUE["v4"] + .1, 30)
    blook(26, dk, -18); look(26, dk, -22)
    # puppy (Golu sings) → straw tuft flies onto Mithu = hat #27
    a_move("duck", CUE["v5"] - .3, False, .28)
    pu = T["pup"]
    a_move("pup", pu, True); hay_shake(pu - .05, 6, 4); sparkle_at(1, pu + .1); pup_ears(pu + .35, 8, END("v5"))
    card("wPup", pu + .05, T["hat"] - .02); happy(CUE["v5"] + .3, END("v5")); garm("R", -100, CUE["v5"] + .1); garm("R", 0, END("v5"), .3, "power2.inOut")
    st = T["straw"]
    hay_puff(st); tl(f'tl.set("#strawHay",{{opacity:0}},{f(st)});')
    fly("#flyStraw", st, STRAW_W, HAT_W, 0, -8, HS * 1.2, MS * 1.5, .7, mid=(560, 1080))
    tl(f'tl.set("#m-hat",{{opacity:1}},{f(T["hat"])}); tl.fromTo("#m-all",{{scaleY:1}},{{scaleY:.86,svgOrigin:"0 0",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(T["hat"])});')
    sparkle_at(2, T["hat"]); look(-24, st + .2, -30); blook(-30, st + .2, -26); mlook(6, st + .1, -16)
    card("wHat", T["hat"], END("m1") + .1)
    mtalk("m1"); tl(f'tl.to("#mbody",{{scale:1.06,svgOrigin:"0 -100",duration:.25,yoyo:true,repeat:3,ease:"sine.inOut"}},{f(CUE["m1"])});')
    happy(CUE["m1"], END("m1")); bhappy(CUE["m1"] + .1, END("m1"))
    # Oonie: shy peek → perks up "मैं-मैं! मैं भी!"
    on = T["oonie"]
    a_move("pup", on - .3, False, .28)
    tl(f'tl.fromTo("#aoon",{{y:0}},{{y:{(UP["oon"] + 70) - AH},duration:.4,ease:"power2.out",immediateRender:false}},{f(on)});')
    o_ears(on, True); tl(f'tl.to("#l-head",{{rotation:-6,svgOrigin:"0 60",duration:.3}},{f(on)});')
    look(26, on, -16); blook(26, on, -14); mlook(20, on, 4)
    pk = T["perk"]
    tl(f'tl.to("#aoon",{{y:{UP["oon"] - AH},duration:.3,ease:"back.out(2)"}},{f(CUE["o1"])});')
    o_ears(CUE["o1"], False, .25); tl(f'tl.to("#l-head",{{rotation:0,svgOrigin:"0 60",duration:.25}},{f(CUE["o1"])});')
    o_happy(pk, END("o1") + .3); sparkle_at(1, pk)
    card("wSheep", CUE["o1"] + .05, END("o1") + .3)
    tl(f'tl.fromTo("#l-shake",{{rotation:0}},{{rotation:5,svgOrigin:"0 100",duration:.1,yoyo:true,repeat:5,immediateRender:false}},{f(pk)});')
    # ===== ENGLISH VERSE (traditional text)
    e1 = CUE["e1"]
    a_move("oon", e1 - .2, False, .3)
    g_dance(e1, D["e1"]); b_drum(e1, D["e1"] - .1); m_sway(e1, D["e1"]); sign_bounce(e1 + .4); hay_puff(e1 + .9)
    look(10, e1, 0); blook(-10, e1, 0)
    ec = T["e_cow"]
    a_move("cow", ec - .1, True); hay_shake(ec - .15, 5); sparkle_at(1, ec); bell_ring(ec + .3)
    card("wCow2", ec, END("e3") + .05); look(26, ec, -22); blook(26, ec, -18)
    e3 = CUE["e3"]
    a_turn("cow", e3 + D["e3"] * .18, -9); a_turn("cow", e3 + D["e3"] * .62, 9); a_turn("cow", END("e3"), 0); cow_happy(e3, END("e3"))
    g_dance(e3, D["e3"], arms=False)
    e4 = CUE["e4"]; de = D["e4"] / 3
    a_move("cow", e4 - .25, False, .25)
    for j, (k, pid) in enumerate((("duck", "ep1"), ("pup", "ep2"), ("oon", "ep3"))):
        t = e4 + j * de
        a_move(k, t, True, .25); sparkle_at(1, t + .1)
        if j < 2: a_move(k, t + de - .12, False, .2)
        tl(f'tl.fromTo("#{pid}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2)",immediateRender:false}},{f(t)});')
    duck_flap(e4 + .2, 4); pup_ears(e4 + de + .15, 4)
    tl(f'tl.to(".prow .pill",{{opacity:0,scale:.6,duration:.2}},{f(END("e4")+.35)});')
    b_drum(e4, D["e4"]); o_happy(e4 + 2 * de, END("e4") + .2)
    # ===== LEARNING TWIST: Hindi म्बाँ vs English Moo
    t1 = CUE["t1"]
    a_move("oon", t1 - .25, False, .25); a_move("cow", t1, True, .35); bell_ring(t1 + .3)
    card("wTwist", t1 + .1, END("t1") + .25)
    look(0, t1, 6); garm("L", 100, t1 + .1); garm("L", 0, END("t1"), .3, "power2.inOut"); g_nod(t1 + .5)
    a_turn("cow", t1 + D["t1"] * .35, -9); a_turn("cow", t1 + D["t1"] * .8, 9); a_turn("cow", END("t1") + .1, 0)
    tl(f'tl.fromTo("#wTwist .en",{{scale:1}},{{scale:1.12,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{f(t1 + D["t1"]*.75)});')
    # ===== RECAP — card "किसकी क्या आवाज़?" then 2×2 pills, animal peeks per pair
    rc = T["recap"]
    a_move("cow", rc - .05, False, .25)
    card("wWho", rc, CUE["r1a"] + .05, False)
    for j, (s_, k) in enumerate(zip("abcd", ("cow", "duck", "pup", "oon"))):
        t = CUE["r1" + s_]; i = RECAP[j][0]
        tl(f'tl.fromTo("#{i}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2)",immediateRender:false}},{f(t)});')
        tl(f'tl.fromTo("#{i}",{{scale:1}},{{scale:1.12,duration:.14,yoyo:true,repeat:1,immediateRender:false}},{f(CUE["r2" + s_])});')
        a_move(k, t - .1, True, .28); a_move(k, END("r2" + s_) + .02, False, .2)
        g_nod(t + .05); happy(CUE["r2" + s_], END("r2" + s_))
    tl(f'tl.to("#recap .pill",{{opacity:0,scale:.6,duration:.2}},{f(END("r2d")+.25)});')
    bhappy(CUE["r2a"], END("r2d"))
    # ===== VIEWER PAUSE + ELEPHANT TWIST
    x1 = CUE["x1"]
    look(0, x1, 10); garm("L", 100, x1 + .1); garm("L", 0, CUE["x2"], .3, "power2.inOut")
    card("wYou", T["pause"] - .3, CUE["x2"] + .05)
    tl(f'tl.fromTo("#wYou .q",{{scale:1}},{{scale:1.3,transformOrigin:"50% 60%",duration:.2,yoyo:true,repeat:3,ease:"sine.inOut",immediateRender:false}},{f(T["pause"])});')
    blook(-20, T["pause"], 6); mlook(16, T["pause"], 10)
    x2 = CUE["x2"]
    trunk(-46, x2, .2); tl(f'tl.fromTo("#g-trunk",{{rotation:-46}},{{rotation:-36,svgOrigin:"0 -352",duration:.1,yoyo:true,repeat:5,immediateRender:false}},{f(x2+.22)});'); trunk(-30, T["laugh"] + .7, .3, "power2.inOut")
    tl(f'tl.fromTo("#g-ear",{{rotation:0}},{{rotation:-18,duration:.12,yoyo:true,repeat:3,immediateRender:false}},{f(x2)}); tl.fromTo("#g-ear2",{{rotation:0}},{{rotation:18,duration:.12,yoyo:true,repeat:3,immediateRender:false}},{f(x2+.06)});')
    g_hop(x2 + .05, 26); sparkle_at(3, x2 + .2)
    card("wEle", x2, T["bye"] - .05)
    lg_ = T["laugh"]
    happy(lg_, T["bye"]); bhappy(lg_, T["bye"]); b_hop(lg_ + .05, 30)
    tl(f'tl.fromTo("#lean",{{rotation:0}},{{rotation:4,svgOrigin:"0 0",duration:.12,yoyo:true,repeat:5,immediateRender:false}},{f(lg_)});')
    tl(f'tl.fromTo("#m-all",{{y:0}},{{y:-20,duration:.12,yoyo:true,repeat:5,immediateRender:false}},{f(lg_)});')
    # ===== BYE + Mithu bows → straw back on the hay; Golu leans into the hook pose; loop
    by = T["bye"]
    word_in("wBye", by); word_out("wBye", T["loop"] - .05)
    happy(by + .05, END("g1") + .2)
    garm("R", -120, by + .05, .2); tl(f'tl.to("#g-armR",{{rotation:-95,svgOrigin:"128 -226",duration:.15,yoyo:true,repeat:3}},{f(by+.25)});'); garm("R", 0, by + .9, .25, "power2.inOut")
    barm("R", -120, by + .1, .2); tl(f'tl.to("#b-armR",{{rotation:-100,svgOrigin:"60 -148",duration:.15,yoyo:true,repeat:3}},{f(by+.3)});'); barm("R", 0, by + 1.0, .3, "power2.inOut")
    mtalk("m2"); bb = T["bowback"]
    tl(f'tl.to("#m-all",{{rotation:22,svgOrigin:"0 0",duration:.25,yoyo:true,repeat:1,ease:"power2.inOut"}},{f(bb)});')
    tl(f'tl.set("#m-hat",{{opacity:0}},{f(bb+.25)});')
    fly("#flyStraw", bb + .25, HAT_W, STRAW_W, -8, 0, MS * 1.5, HS * 1.2, .6, mid=(560, 1080))
    tl(f'tl.set("#strawHay",{{opacity:1}},{f(bb+.85)});')
    lp = T["loop"]
    g_pose_hook(lp - .3, .4, "power2.inOut"); hay_shake(lp, 8, 3)
    blook(14, lp, -4); mlook(16, lp, 12)
    word_in("wHook", DUR - .55, False)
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
    bun = [max(a, b) for a, b in zip(lips["bunny"], lips["kids"])]
    lipsync(bun, "#b-mouth", "#b-smile", "0 -204", [0, .55, .8, 1.05])
    lipsync(lips["nar"], "#l-mouth", "#l-smile", "0 82", [0, .6, .85, 1.1])

def html():
    build()
    sunrays = "".join(f'<path d="M0,-100 L11,-126 L-11,-126Z" fill="#fff6d8" transform="rotate({a})"/>' for a in range(0, 360, 30))
    frost = "".join(f'<ellipse cx="{(i*137)%1080}" cy="{1700 + (i*53)%240}" rx="{4+(i%3)*3}" ry="3" fill="#ffffff" opacity=".6"/>' for i in range(30))
    motes = "".join(f'<circle cx="{(i*173+40)%1080}" cy="{700 + (i*311)%800}" r="{3+(i%3)}" fill="#ffffff" opacity=".5"/>' for i in range(24))
    tufts = "".join(f'<g class="tuft"><path d="M{x},{y} l-6,-18 M{x+6},{y} l0,-22 M{x+12},{y} l6,-18" stroke="#7fb862" stroke-width="5" stroke-linecap="round"/></g>' for x, y in ((150, 1760), (880, 1790), (980, 1860), (760, 1880), (420, 1880)))
    flowers = "".join(f'<g transform="translate({x},{y})"><circle r="7" fill="{c}"/><circle cx="-8" cy="4" r="6" fill="{c}"/><circle cx="8" cy="4" r="6" fill="{c}"/><circle cy="2" r="4" fill="#fff3a3"/></g>' for x, y, c in ((230, 1700, "#ff9ec4"), (930, 1760, "#ff9ec4"), (330, 1870, "#ffd23f")))
    sheen = ('<g opacity=".5"><path d="M380,1830 C420,1740 560,1690 700,1690 C780,1692 800,1730 760,1760 C700,1800 560,1850 460,1880 C400,1890 370,1860 380,1830Z" fill="#ffffff"/>'
             '<path d="M60,1850 C80,1790 200,1760 300,1760 C340,1770 330,1810 280,1830 C200,1860 120,1880 60,1850Z" fill="#ffffff"/></g>')
    tpx = ''
    mithu = f'<g filter="url(#f3d)"><g transform="translate({MI[0]},{MI[1]}) scale({MS})"><g id="mbob"><g id="mbody">{MITHU}</g></g></g></g>'
    golu = (f'<ellipse cx="{GX}" cy="{GY+8}" rx="150" ry="22" fill="#3a5a2a" opacity=".22"/>'
            f'<g id="pgolu" transform="translate({GX},{GY}) scale({GS})"><g id="rgolu"><g id="lean"><g id="gsq"><g id="gwrap" filter="url(#f3d)">{GOLU}</g></g></g></g></g>')
    bunny = f'<g id="pbunny" transform="translate({BUN[0]},{BUN[1]}) scale({BS})"><g id="rbunny"><g filter="url(#f3d)">{BUNNY}</g></g></g>'
    animals = (f'<clipPath id="clipAn"><rect x="0" y="0" width="1300" height="{CLIPY}"/></clipPath><g clip-path="url(#clipAn)">'
               + "".join(f'<g transform="translate({HX},{AH})"><g id="a{k}"><g transform="scale({AS})"><g id="a{k}i" filter="url(#f3d)">{art}</g></g></g></g>'
                         for k, art in (("duck", DUCK), ("cow", COW), ("pup", PUP)))
               + f'<g transform="translate({HX},{AH})"><g id="aoon"><g transform="scale({OS})"><g id="aooni" filter="url(#f3d)">{OONIE}</g></g></g></g></g>')
    flyBell = f'<g id="flyStraw" transform="{tfr(0, 0)}">{STRAW}</g>'
    svg = f'''<svg id="world" viewBox="0 0 1080 1920" width="1080" height="1920" xmlns="http://www.w3.org/2000/svg">
<defs>{defs}<filter id="fblurH" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="6"/></filter></defs>
<g transform="translate({-X0*Z:.1f},{-Y0*Z:.1f}) scale({Z})">
<rect x="-100" y="-200" width="1300" height="2320" fill="url(#gSkyM)"/>
<g transform="translate(912,630) scale(.42)"><circle id="sunglow" r="270" fill="url(#gHalo)"/><g>{sunrays}</g><circle r="86" fill="url(#gSunG)"/>
  <ellipse cx="-24" cy="-8" rx="7" ry="11" fill="#9a4a10"/><ellipse cx="24" cy="-8" rx="7" ry="11" fill="#9a4a10"/>
  <path d="M-26,18 q26,22 52,0" stroke="#9a4a10" stroke-width="6" fill="none" stroke-linecap="round"/><ellipse cx="-40" cy="12" rx="12" ry="7" fill="#ff9a7a" opacity=".6"/><ellipse cx="40" cy="12" rx="12" ry="7" fill="#ff9a7a" opacity=".6"/></g>
{cloud("cl0", 420, 760, .7)}{cloud("cl1", 700, 1020, .5)}{cloud("cl2", 300, 1000, .4)}
<g filter="url(#fblurH)"><ellipse cx="200" cy="1500" rx="720" ry="230" fill="url(#gHillW1)"/><ellipse cx="960" cy="1520" rx="680" ry="250" fill="url(#gHillW2)"/></g>
<rect x="-100" y="1300" width="1300" height="260" fill="url(#gHaze)" opacity=".5"/>
<path d="M-100,1600 Q540,1540 1200,1600 L1200,2000 L-100,2000Z" fill="url(#gGrass)"/>
<g id="motes">{motes}</g>
{frost}{flowers}{tufts}
{mango_tree()}
{mithu}
{animals}
{haystack()}
{stump()}
{sign()}
{golu}
{bunny}
{sparkle("sp0", GX+150, GY+20, .6)}{sparkle("sp1", HX, 1260, 1.0)}{sparkle("sp2", HAT_W[0], HAT_W[1]-20, 1.0)}{sparkle("sp3", GX+40, GY-520, 1.0)}
{flyBell}
</g>
</svg>'''
    css = """
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-latin-800-normal.woff2) format("woff2");font-weight:800}
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-devanagari-800-normal.woff2) format("woff2");font-weight:800;unicode-range:U+0900-097F,U+1CD0-1CF9,U+200C-200D,U+20A8,U+20B9,U+25CC,U+A830-A839,U+A8E0-A8FF}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#dcebfa}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Baloo2,sans-serif}
#cam{position:absolute;inset:0}
#punch{position:absolute;inset:0;transform-origin:50% 60%}
#world{position:absolute;inset:0}
#ovl{position:absolute;inset:0}
.word{position:absolute;left:30px;width:820px;top:420px;text-align:center;line-height:1.08;white-space:nowrap}
.word .card{display:inline-block;background:rgba(255,246,232,.88);border-radius:48px;padding:8px 36px 14px}
.word .hi{font-size:104px;font-weight:800;-webkit-text-stroke:16px #fff;paint-order:stroke fill;text-shadow:0 10px 0 rgba(20,20,60,.22)}
.word .en{font-size:68px;font-weight:800;-webkit-text-stroke:14px #fff;paint-order:stroke fill;margin-top:4px;text-shadow:0 8px 0 rgba(20,20,60,.22)}
.word .q{display:inline-block;color:#6a1fc2}
.badge{position:absolute;top:296px;left:60px;padding:10px 24px;border-radius:40px;background:rgba(255,255,255,.94);color:#1e64d0;font-size:34px;font-weight:800;box-shadow:0 6px 0 rgba(20,20,60,.2)}
#recap{position:absolute;top:404px;left:40px;width:860px;display:flex;flex-wrap:wrap;justify-content:space-between;row-gap:14px}
#recap .pill{width:420px}
#e4p{position:absolute;top:420px;left:30px;width:880px;display:flex;justify-content:space-between}
#e4p .pill{width:286px;white-space:nowrap}
#e4p .phi{font-size:54px}
.pill{width:270px;background:rgba(255,246,232,.94);border-radius:40px;text-align:center;padding:6px 8px 12px;box-shadow:0 6px 0 rgba(20,20,60,.18)}
.pill .phi{font-size:60px;font-weight:800;line-height:1.15;-webkit-text-stroke:10px #fff;paint-order:stroke fill}
.pill .pen{font-size:44px;font-weight:800;color:#1565c0;line-height:1.05;-webkit-text-stroke:8px #fff;paint-order:stroke fill}
"""
    fit = """
function fitWords(){ document.querySelectorAll('.word .card > div').forEach(function(el){
  if(!el.dataset.fs) el.dataset.fs = parseFloat(getComputedStyle(el).fontSize);
  var fs = +el.dataset.fs; el.style.fontSize = fs + 'px'; el.style.display='inline-block';
  while (el.offsetWidth > 740 && fs > 40) { fs -= 2; el.style.fontSize = fs + 'px'; }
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
print("ok", len(J), "DUR", DUR, "hatW", HAT_W, "strawW", STRAW_W)
