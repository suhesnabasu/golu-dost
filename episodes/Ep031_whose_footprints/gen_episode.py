"""Golu & Dost Ep 31 — गोलू की पहेली #6: किसके पैरों के निशान? | Whose Footprints? (soft-3D glossy).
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
    lg("gSkyM", [(0, "#a9cdee"), (.6, "#dcebfa"), (1, "#f3f7ff")]),
    lg("gHaze", [(0, "#ffffff00"), (.5, "#ffffffcc"), (1, "#ffffff00")]),
    lg("gGrass", [(0, "#cfe8b4"), (.5, "#a9d48c"), (1, "#8cc070")]),
    lg("gBark", [(0, "#a8744a"), (1, "#7a4e2e")], 1, 0),
    lg("gHandle", [(0, "#c98a4e"), (1, "#8a5a30")], 1, 0),
])

# ---- layout (WORLD coords inside the zoomed world group; screen = (w - X0)*Z)
Z, X0, Y0 = 1.2, 100, 330
def SC(x, y): return (x - X0) * Z, (y - Y0) * Z
GX, GY, GS = 360, 1730, .74                  # Golu, left-centre
BUN = (566, 1660); BS = .5                   # Bunny on the tree stump (centre)
MI = (300, 1176); MS = .7                    # Mithu on the mango-tree branch
HAT_W = (MI[0] + 14 * MS, MI[1] - 252 * MS)  # world point of Mithu's hat
BX, BY, BSC = 792, 1545, .78                 # bush centre + scale
AS = .74                                     # animal head scale
UPY, AH = 1305, 1640                         # animal head centre up / hidden
CLIPY = 1440                                 # animals clipped below this line (bush covers the rest)
BELL_L = (84, -150)                          # bell on the cow's right horn (cow-local)
BELL_W = (BX + BELL_L[0] * AS, UPY + BELL_L[1] * AS)
LENS = (566, 880, 175)
LSC = {"duck": 1.25, "cow": 1.1, "pup": 1.2, "golu": .95}                       # magnifier bubble (SCREEN coords: cx, cy, r)

WORDS = [
    ("wHook", "किसके पैरों के निशान?", "Whose footprints?", "#6a1fc2"),
    ("wToes", "तीन उँगलियाँ", "Three toes", "#00788a"),
    ("wYou", "तुम बताओ! ❓", "You tell!", "#e65100"),
    ("wDuck", "बत्तख", "Duck", "#d88a00"),
    ("wHoof", "दो हिस्से", "Two halves", "#8a4b2a"),
    ("wCow", "गाय", "Cow", "#8a4b2a"),
    ("wHat", "मेरी टोपी!", "My hat!", "#2e7d32"),
    ("wPad", "गद्दी + नाखून", "Pad + claws", "#b85c00"),
    ("wTurn", "मेरी बारी?", "My turn?", "#c2185b"),
    ("wPup", "पिल्ला", "Puppy", "#b85c00"),
    ("wWell", "शाबाश, बनी!", "Well done, Bunny!", "#c2185b"),
    ("wWhose", "किसके?", "Whose?", "#6a1fc2"),
    ("wGolu", "गोलू के!", "Golu's!", "#1e64d0"),
    ("wLook", "देखो, पीछा मत करो!", "Look, don't chase!", "#2e7d32"),
    ("wBye", "कल फिर मिलेंगे!", "See you tomorrow!", "#6a1fc2"),
]
RECAP = [("rc1", "बत्तख", "Duck", "#d88a00"), ("rc2", "गाय", "Cow", "#8a4b2a"), ("rc3", "पिल्ला", "Puppy", "#b85c00")]
def overlays():
    w = '<div class="badge">गोलू की पहेली #6 · Golu\'s Riddles</div>'
    for i, hi, en, hc in WORDS:
        hi = hi.replace("❓", '<span class="q">?</span>')
        w += f'<div class="word" id="{i}"><div class="card"><div class="hi" style="color:{hc}">{hi}</div><div class="en" style="color:#1565c0">{en}</div></div></div>'
    w += '<div id="recap">' + "".join(f'<div class="pill" id="{i}"><div class="phi" style="color:{c}">{hi}</div><div class="pen">{en}</div></div>' for i, hi, en, c in RECAP) + '</div>'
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
HAT = f'<g id="m-hat" opacity="0"><g transform="translate(14,-262) rotate(-10) scale(1.7)">{BELL}</g></g>'
MITHU = MITHU.replace('<g id="m-beak">', HAT + '<g id="m-beak">', 1)
assert MITHU.count('id="m-hat"') == 1

# ---- footprints (local, ~200 units tall, toes UP). Flat decals, never f3d.
RIM = 'stroke="#ffffff" stroke-width="7" stroke-opacity=".75"'
FP = {
    "duck": (f'<path d="M0,74 C-30,54 -70,-6 -82,-60 Q-74,-74 -60,-62 Q-42,-40 -22,-48 Q-14,-82 0,-96 Q14,-82 22,-48 Q42,-40 60,-62 Q74,-74 82,-60 C70,-6 30,54 0,74Z" fill="url(#gPrint)" {RIM}/>'
             '<path d="M0,60 L-66,-56 M0,60 L0,-84 M0,60 L66,-56" stroke="#4e8a3e" stroke-width="9" stroke-linecap="round" opacity=".55"/>'),
    "cow": (f'<path d="M-10,-88 C-62,-86 -76,20 -52,76 C-38,98 -10,92 -10,58Z" fill="url(#gPrint)" {RIM}/>'
            f'<path d="M10,-88 C62,-86 76,20 52,76 C38,98 10,92 10,58Z" fill="url(#gPrint)" {RIM}/>'),
    "pup": (f'<path d="M0,6 C-40,6 -72,40 -64,70 C-58,92 -26,90 0,80 C26,90 58,92 64,70 C72,40 40,6 0,6Z" fill="url(#gPrint)" {RIM}/>'
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="21" ry="27" fill="url(#gPrint)" {RIM} transform="rotate({r} {x} {y})"/>'
                      f'<ellipse cx="{x*1.12:.0f}" cy="{y-38}" rx="6" ry="8" fill="#4e8a3e"/>'
                      for x, y, r in ((-66, -24, -24), (-24, -54, -8), (24, -54, 8), (66, -24, 24)))),
    "golu": (f'<ellipse cx="0" cy="10" rx="96" ry="90" fill="url(#gPrint)" {RIM}/>'
             + "".join(f'<ellipse cx="{x}" cy="{y}" rx="24" ry="13" fill="#e9f6ff" transform="rotate({r} {x} {y})"/>' for x, y, r in ((-54, -58, -30), (0, -76, 0), (54, -58, 30)))),
}
TRAILS = {   # world positions (x, y, scale, rot) along the frost toward the bush (smaller = further)
    "duck": [(500, 1800, .26, 10), (540, 1772, .24, -14), (590, 1754, .22, 10), (630, 1730, .2, -14), (668, 1712, .18, 10)],
    "cow": [(486, 1806, .3, 6), (560, 1764, .27, -6), (636, 1732, .24, 6)],
    "pup": [(492, 1812, .24, 12), (534, 1790, .23, -12), (578, 1770, .21, 12), (618, 1748, .2, -12), (656, 1728, .18, 12)],
    "golu": [(160, 1846, .4, -8), (240, 1818, .38, 8), (306, 1796, .36, -6)],
}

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

def bush():
    clumps = [(-150, 40, 110), (150, 40, 110), (-80, -60, 120), (80, -60, 120), (0, -110, 110), (0, 40, 150), (-190, 120, 80), (190, 120, 80)]
    s = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#{"gBush" if i % 2 else "gBush2"})"/>' for i, (x, y, r) in enumerate(clumps))
    s += "".join(f'<path d="M{x-r*.55:.0f},{y-r+18:.0f} q{r*.55:.0f},-26 {r*1.1:.0f},0" stroke="#ffffff" stroke-width="13" fill="none" stroke-linecap="round" opacity=".8"/>' for x, y, r in clumps[2:5])
    s += "".join(f'<circle cx="{x}" cy="{y}" r="12" fill="#ff7fb0"/><circle cx="{x}" cy="{y}" r="5" fill="#ffd24a"/>' for x, y in [(-60, -40), (110, 10), (-150, 90), (30, 80), (170, -20)])
    s += "".join(f'<circle cx="{(i*53)%360-180}" cy="{(i*37)%220-120}" r="4" fill="#fff" opacity=".8"/>' for i in range(14))
    return (f'<ellipse cx="{BX}" cy="{BY+190*BSC:.0f}" rx="{260*BSC:.0f}" ry="20" fill="#3a5a2a" opacity=".2"/>'
            f'<g transform="translate({BX},{BY}) scale({BSC})"><g id="bush" filter="url(#f3d)">{s}</g></g>')

def stump():
    x, y = BUN
    return (f'<g><ellipse cx="{x}" cy="{y+70}" rx="92" ry="15" fill="#3a5a2a" opacity=".22"/>'
            f'<path d="M{x-62},{y} L{x-70},{y+66} Q{x},{y+80} {x+70},{y+66} L{x+62},{y}Z" fill="url(#gBark)"/>'
            f'<ellipse cx="{x}" cy="{y}" rx="62" ry="18" fill="url(#gStumpTop)"/><ellipse cx="{x}" cy="{y}" rx="34" ry="9" fill="none" stroke="#b0844e" stroke-width="3"/></g>')

def sparkle(id_, x, y, sc=1.0):
    st = "".join(f'<path d="M0,-34 L8,-8 L34,0 L8,8 L0,34 L-8,8 L-34,0 L-8,-8Z" fill="#fff6b0" transform="translate({dx},{dy}) scale({s})"/>' for dx, dy, s in [(0, 0, 1), (-62, 30, .55), (58, 36, .5), (30, -50, .4), (-40, -44, .35)])
    return f'<g transform="translate({x:.0f},{y:.0f}) scale({sc})"><g id="{id_}" class="spk">{st}</g></g>'

def trails():
    out = ""
    for k, pts in TRAILS.items():
        g = ""
        for j, (x, y, s, r) in enumerate(pts):
            g += f'<g transform="translate({x},{y}) scale({s},{s*.62:.3f}) rotate({r})"><g id="tp_{k}{j}" class="tp" transform="scale(0)">{FP[k]}</g></g>'
        out += f'<g id="tr_{k}">{g}</g>'
    return out

def lens():
    cx, cy, r = LENS
    prints = "".join(f'<g id="lp_{k}" opacity="0"><g transform="scale({LSC[k]})">{FP[k]}</g></g>' for k in FP)
    q = '<g id="lq" opacity="0"><text x="0" y="40" text-anchor="middle" font-family="Baloo2" font-weight="800" font-size="150" fill="#6a1fc2" stroke="#fff" stroke-width="10" paint-order="stroke">?</text></g>'
    specks = "".join(f'<circle cx="{(i*71)%300-150}" cy="{(i*113)%300-150}" r="{3+i%3}" fill="#cfe2f6"/>' for i in range(16))
    return (f'<g transform="translate({cx},{cy})"><g id="lensz" transform="scale(0)">'
            f'<g transform="rotate(-40)"><rect x="-22" y="{r-6}" width="44" height="105" rx="20" fill="url(#gHandle)"/><rect x="-26" y="{r-14}" width="52" height="34" rx="12" fill="#e2b07a"/></g>'
            f'<circle r="{r+14}" fill="#7f9fd6"/><circle r="{r}" fill="url(#gLens)"/>'
            f'<clipPath id="lensClip"><circle r="{r-4}"/></clipPath><g clip-path="url(#lensClip)">{specks}{prints}{q}</g>'
            f'<circle r="{r-8}" fill="none" stroke="#ffffff" stroke-width="8" opacity=".9"/>'
            f'<path d="M{-r*.62:.0f},{-r*.3:.0f} A{r*.7:.0f},{r*.7:.0f} 0 0 1 {-r*.2:.0f},{-r*.66:.0f}" stroke="#ffffff" stroke-width="14" fill="none" stroke-linecap="round" opacity=".85"/>'
            f'</g></g>')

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
def mlook(x, t, y=0): tl(f'tl.to(".mpup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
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
def a_move(k, t, up, d=.35, ease="back.out(1.8)"):
    y0, y1 = (AH - AH, UPY - AH) if up else (UPY - AH, 0)
    tl(f'tl.fromTo("#a{k}",{{y:{y0}}},{{y:{y1},duration:{d},ease:"{ease if up else "power2.in"}",immediateRender:false}},{f(t)});')
def a_wiggle(k, t, n=4, a=6):
    tl(f'tl.fromTo("#a{k}i",{{rotation:0}},{{rotation:{a},transformOrigin:"50% 80%",duration:.12,yoyo:true,repeat:{n-1},ease:"sine.inOut",immediateRender:false}},{f(t)});')
def bush_shake(t, n=6, a=3):
    tl(f'tl.fromTo("#bush",{{rotation:0}},{{rotation:{a},svgOrigin:"0 200",duration:.06,yoyo:true,repeat:{n-1},ease:"sine.inOut",immediateRender:false}},{f(t)});')
    tl(f'tl.set("#bush",{{rotation:0,svgOrigin:"0 200"}},{f(t + n*.06 + .01)});')
def trail_in(k, t, step=.16):
    for j in range(len(TRAILS[k])):
        tl(f'tl.fromTo("#tp_{k}{j}",{{attr:{{transform:"scale(0)"}}}},{{attr:{{transform:"scale(1)"}},duration:.2,ease:"back.out(2.2)",immediateRender:false}},{f(t + j*step)});')
def trail_out(k, t):
    tl(f'tl.to("#tr_{k}",{{opacity:0,duration:.3}},{f(t)}); tl.set("#tr_{k} .tp",{{attr:{{transform:"scale(0)"}}}},{f(t+.32)}); tl.set("#tr_{k}",{{opacity:1}},{f(t+.33)});')
LS = {"on": False}
def lens_in(t, show):
    if not LS["on"]:
        tl(f'tl.fromTo("#lensz",{{attr:{{transform:"scale(0)"}}}},{{attr:{{transform:"scale(1)"}},duration:.35,ease:"back.out(1.8)",immediateRender:false}},{f(t)});')
        LS["on"] = True
    for k in list(FP) + ["q"]:
        sel = "#lq" if k == "q" else f"#lp_{k}"
        tl(f'tl.set("{sel}",{{opacity:{1 if k == show else 0}}},{f(t + (.0 if LS["on"] else .05))});')
    if show != "q": tl(f'tl.fromTo("#lp_{show} > g",{{attr:{{transform:"scale({LSC[show]*.6:.2f})"}}}},{{attr:{{transform:"scale({LSC[show]})"}},duration:.3,ease:"back.out(2)",immediateRender:false}},{f(t)});')
def lens_out(t):
    tl(f'tl.fromTo("#lensz",{{attr:{{transform:"scale(1)"}}}},{{attr:{{transform:"scale(0)"}},duration:.22,ease:"power2.in",immediateRender:false}},{f(t)});'); LS["on"] = False
HOOK = dict(lean=5, tr=26, al=-8, ar=8)
def g_pose_hook(t, d=.35, ease="power2.out", instant=False):
    if instant:
        tl(f'tl.set("#lean",{{rotation:{HOOK["lean"]},svgOrigin:"0 0"}},{f(t)}); tl.set("#g-trunk",{{rotation:{HOOK["tr"]},svgOrigin:"0 -352"}},{f(t)});')
        tl(f'tl.set("#gwrap .pup",{{x:14,y:22}},{f(t)});')
        return
    tl(f'tl.to("#lean",{{rotation:{HOOK["lean"]},svgOrigin:"0 0",duration:{d},ease:"{ease}"}},{f(t)});')
    trunk(HOOK["tr"], t, d, ease); look(14, t, 22)
def unlean(t): tl(f'tl.to("#lean",{{rotation:0,svgOrigin:"0 0",duration:.35,ease:"power2.out"}},{f(t)});')
def you_tell(t0, t1):
    card("wYou", t0, t1)
    tl(f'tl.fromTo("#wYou .q",{{scale:1}},{{scale:1.3,transformOrigin:"50% 60%",duration:.2,yoyo:true,repeat:3,ease:"sine.inOut",immediateRender:false}},{f(t0+.3)});')

def build():
    tl('gsap.set(".word",{opacity:0,scale:.3}); gsap.set(".spk",{opacity:0}); gsap.set(".pill",{opacity:0,scale:.3});')
    tl('gsap.set("#g-trunk",{svgOrigin:"0 -352",rotation:-30}); gsap.set("#g-ear",{svgOrigin:"-90 -380"}); gsap.set("#g-ear2",{svgOrigin:"90 -380"});')
    tl('gsap.set("#b-earL",{svgOrigin:"-40 -300"}); gsap.set("#b-earR",{svgOrigin:"44 -300"});')
    tl('gsap.set("#flyBell",{opacity:0});')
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
    # ===== HOOK (frame 1): Golu leans in at a frosty trail; lens shows "?"; card "किसके पैरों के निशान?"
    g_pose_hook(0, instant=True)
    tl('tl.set("#lensz",{attr:{transform:"scale(1)"}},0); tl.set("#lq",{opacity:1},0);'); LS["on"] = True
    tl('tl.set("#wHook",{opacity:1,scale:.92},0); tl.to("#wHook",{scale:1,duration:.3,ease:"back.out(3)"},0.02);')
    tl('tl.set(".bpup",{x:12,y:14},0); tl.set(".mpup",{x:14,y:10},0);')
    tl('tl.set("#tr_duck .tp",{attr:{transform:"scale(1)"}},0); tl.set("#tr_duck",{opacity:.0},0); tl.to("#tr_duck",{opacity:1,duration:.4},0.05);')
    pl = T["plip"]   # a fresh print plips right by Golu's toe → he jumps, trunk curls
    tl(f'tl.fromTo("#tpx",{{attr:{{transform:"scale(0)"}}}},{{attr:{{transform:"scale(1)"}},duration:.2,ease:"back.out(2.5)",immediateRender:false}},{f(pl)});')
    g_hop(pl + .08, 30); trunk(-70, pl + .08, .18); trunk(HOOK["tr"], pl + .55, .3, "power2.out")
    tl(f'tl.fromTo("#g-ear",{{rotation:0}},{{rotation:-16,duration:.12,yoyo:true,repeat:1,immediateRender:false}},{f(pl+.08)});')
    sparkle_at(0, pl)
    word_out("wHook", END("h1") + .3)
    mtalk("h2"); m_wing(CUE["h2"], 3); mlook(16, CUE["h2"], 16)
    tl(f'tl.to("#tpx",{{opacity:0,duration:.3}},{f(T["r1"])});')
    # ===== RIDDLE 1: duck
    r1 = T["r1"]
    lens_in(r1, "duck"); tl(f'tl.to("#tr_duck .tp",{{opacity:.55,duration:.2,yoyo:true,repeat:5}},{f(r1)});')
    card("wToes", CUE["c1"], T["p1"] - .05)
    look(20, CUE["c1"], -30); unlean(CUE["c1"] + .1); trunk(-30, CUE["c1"] + .1, .3)
    look(0, T["p1"] - .6, 6)
    you_tell(T["p1"], T["rev1"] + .05)
    blook(-14, T["p1"], -10); mlook(20, T["p1"], 0)
    rv = T["rev1"]
    a_move("duck", rv + .05, True); bush_shake(rv, 5); sparkle_at(1, rv + .15)
    a_wiggle("duck", rv + .4, 4)
    tl(f'tl.fromTo("#dwL",{{rotation:0}},{{rotation:24,svgOrigin:"-90 40",duration:.14,yoyo:true,repeat:5,immediateRender:false}},{f(rv+.35)}); tl.fromTo("#dwR",{{rotation:0}},{{rotation:-24,svgOrigin:"90 40",duration:.14,yoyo:true,repeat:5,immediateRender:false}},{f(rv+.42)});')
    mtalk("a1"); m_wing(CUE["a1"], 3)
    card("wDuck", rv + .1, END("k1") + .2)
    happy(CUE["k1"], END("k1") + .2); g_hop(CUE["k1"], 20); look(26, rv + .1, -24); blook(26, rv + .1, -20)
    tl(f'tl.fromTo("#wDuck .en",{{scale:1}},{{scale:1.12,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{f(CUE["k1"])});')
    # ===== RIDDLE 2: cow
    r2 = T["r2"]
    a_move("duck", r2, False, .3); trail_out("duck", r2)
    trail_in("cow", r2 + .15, .22); lens_in(r2 + .1, "cow")
    card("wHoof", CUE["c2"], T["p2"] - .05)
    look(20, CUE["c2"], -30); trunk(18, CUE["c2"] + .1, .3); trunk(-30, END("c2") - .3, .3)
    look(0, T["p2"] - .5, 6)
    you_tell(T["p2"], T["rev2"] + .05); blook(-14, T["p2"], -10)
    rv = T["rev2"]
    a_move("cow", rv - .1, True, .45, "back.out(1.4)"); bush_shake(rv - .15, 6, 4); sparkle_at(1, rv + .2)
    card("wCow", rv, END("a2") + .15)
    look(26, rv, -24); blook(26, rv, -22); mlook(22, rv, 4)
    happy(CUE["a2"], END("a2") + .1); g_hop(CUE["a2"] + .05, 22)
    tl(f'tl.set("#cw-eyes",{{opacity:0}},{f(CUE["a2"])}); tl.set("#cw-happy",{{opacity:1}},{f(CUE["a2"])}); tl.set("#cw-eyes",{{opacity:1}},{f(T["bell"]+.4)}); tl.set("#cw-happy",{{opacity:0}},{f(T["bell"]+.4)});')
    # cow shakes her head → bell flies onto Mithu (hat #24)
    bl = T["bell"]
    tl(f'tl.fromTo("#acowi",{{rotation:0}},{{rotation:7,transformOrigin:"50% 80%",duration:.08,yoyo:true,repeat:5,ease:"sine.inOut",immediateRender:false}},{f(bl)});')
    tl(f'tl.set("#cowbell",{{opacity:0}},{f(bl+.3)});')
    fly("#flyBell", bl + .3, BELL_W, HAT_W, 0, -10, AS * .9, MS * 1.7, .7, mid=(560, 1040))
    tl(f'tl.set("#m-hat",{{opacity:1}},{f(T["hat"])}); tl.fromTo("#m-all",{{scaleY:1}},{{scaleY:.86,svgOrigin:"0 0",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(T["hat"])});')
    sparkle_at(2, T["hat"]); look(-24, bl + .4, -30); blook(-30, bl + .4, -26); mlook(6, bl + .3, -16)
    card("wHat", T["hat"], END("m2") + .1)
    mtalk("m2"); tl(f'tl.to("#mbody",{{scale:1.06,svgOrigin:"0 -100",duration:.25,yoyo:true,repeat:3,ease:"sine.inOut"}},{f(CUE["m2"])});')
    happy(CUE["m2"], END("m2")); bhappy(CUE["m2"] + .1, END("m2"))
    # ===== RIDDLE 3: puppy (Bunny asks, waits)
    r3 = T["r3"]
    a_move("cow", r3, False, .35); trail_out("cow", r3)
    trail_in("pup", r3 + .15, .16); lens_in(r3 + .1, "pup")
    card("wPad", CUE["c3"], END("c3") + .1)
    look(20, CUE["c3"], -30); trunk(18, CUE["c3"] + .1, .3); trunk(-30, END("c3") - .2, .3)
    card("wTurn", CUE["b1"], T["p3"] + .02)
    barm("R", -120, CUE["b1"], .2); blook(-26, CUE["b1"], -4); look(26, CUE["b1"], 4)
    g_nod(T["p3"] + .1); g_nod(T["p3"] + .45)
    you_tell(T["p3"] + .05, T["rev3"] + .05)
    rv = T["rev3"]
    barm("R", 0, rv, .2)
    a_move("pup", rv + .05, True); bush_shake(rv, 5); sparkle_at(1, rv + .2)
    tl(f'tl.set("#pup-tongue",{{opacity:1}},{f(rv+.3)}); tl.set("#pup-tongue",{{opacity:0}},{f(T["tw"])});')
    a_wiggle("pup", rv + .4, 6, 5)
    tl(f'tl.fromTo("#pEarL",{{rotation:0}},{{rotation:10,svgOrigin:"-96 -50",duration:.12,yoyo:true,repeat:5,immediateRender:false}},{f(rv+.4)}); tl.fromTo("#pEarR",{{rotation:0}},{{rotation:-10,svgOrigin:"96 -50",duration:.12,yoyo:true,repeat:5,immediateRender:false}},{f(rv+.46)});')
    card("wPup", rv + .05, END("k3") + .15)
    look(26, rv, -24); blook(26, rv + .1, -20)
    bhappy(rv + .1, END("k3")); b_hop(CUE["k3"], 36)
    card("wWell", CUE["g2"], END("g2") + .15)
    look(30, CUE["g2"], 6); blook(-30, CUE["g2"], 0); happy(CUE["g2"], END("g2")); garm("R", -110, CUE["g2"], .25); garm("R", 0, END("g2") + .1, .3, "power2.inOut")
    bunny_cheer(CUE["g2"] + .1, .7); b_hop(CUE["g2"] + .15, 30)
    # ===== TWIST: the big round prints behind Golu
    tw = T["tw"]
    a_move("pup", tw, False, .35); trail_out("pup", tw)
    trail_in("golu", tw + .1, .2); lens_in(tw + .1, "golu")
    look(-26, tw + .2, 20); tl(f'tl.to("#lean",{{rotation:-4,svgOrigin:"0 0",duration:.35,ease:"power2.out"}},{f(tw+.2)});')
    card("wWhose", CUE["c4"], END("c4") + .15)
    blook(-30, tw + .2, 14); mlook(10, tw + .2, 20)
    tl(f'tl.to("#g-ear",{{rotation:-10,svgOrigin:"-90 -380",duration:.3}},{f(CUE["c4"])}); tl.to("#g-ear",{{rotation:0,svgOrigin:"-90 -380",duration:.3}},{f(END("c4"))});')
    card("wGolu", CUE["k4"], END("g3") + .2)
    unlean(CUE["k4"]); look(0, CUE["k4"], 0); blook(-30, CUE["k4"], 0); mlook(20, CUE["k4"], 8)
    lg_ = T["laugh"]
    happy(lg_, END("g3") + .3); trunk(-75, lg_, .22); trunk(-30, END("g3") + .2, .3, "power2.inOut")
    g_hop(lg_ + .05, 24); g_hop(lg_ + .45, 18)
    tl(f'tl.fromTo("#lean",{{rotation:0}},{{rotation:4,svgOrigin:"0 0",duration:.12,yoyo:true,repeat:5,immediateRender:false}},{f(lg_)});')
    bhappy(lg_, END("g3") + .2); b_hop(lg_ + .1, 24)
    sparkle_at(3, lg_ + .1)
    # ===== LESSON
    m = T["lesson"]
    lens_out(m - .1); trail_out("golu", m)
    card("wLook", m, END("l2") + .2)
    look(4, m, 6); g_nod(m + .3); garm("L", 100, m + .1, .25); garm("L", 0, END("l1") + .2, .3, "power2.inOut")
    tl(f'tl.fromTo("#wLook .en",{{scale:1}},{{scale:1.1,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{f(CUE["l2"])});')
    blook(-10, m, 8); mlook(10, m, 10)
    # ===== RECAP: pills pop with the words (Golu Hindi, kids English)
    rc = T["recap"]
    nw = 3; dh = D["r1"] / nw; de = D["r2"] / nw
    for j, (i, *_x) in enumerate(RECAP):
        t = rc + j * dh
        tl(f'tl.fromTo("#{i}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2)",immediateRender:false}},{f(t)});')
        tl(f'tl.fromTo("#{i}",{{scale:1}},{{scale:1.14,duration:.14,yoyo:true,repeat:1,immediateRender:false}},{f(CUE["r2"] + j*de)});')
        tl(f'tl.to("#{i}",{{opacity:0,scale:.6,duration:.2}},{f(END("r2")+.3)});')
    for j, k in enumerate(("duck", "cow", "pup")):
        tl(f'tl.fromTo("#a{k}",{{y:0}},{{y:{UPY-AH},duration:.3,ease:"back.out(1.6)",immediateRender:false}},{f(rc + j*dh)}); tl.to("#a{k}",{{y:0,duration:.25,ease:"power2.in"}},{f(rc + (j+1)*dh - .05 if j < 2 else END("r2") + .2)});')
    g_nod(rc + .1); happy(CUE["r2"], END("r2")); bhappy(CUE["r2"], END("r2"))
    # ===== BYE + Mithu bows → bell back to the cow spot; Golu leans into the hook pose; loop
    by = T["bye"]
    word_in("wBye", by); word_out("wBye", T["loop"] - .05)
    happy(by + .05, END("e1") + .2)
    garm("R", -120, by + .05, .2); tl(f'tl.to("#g-armR",{{rotation:-95,svgOrigin:"128 -226",duration:.15,yoyo:true,repeat:3}},{f(by+.25)});'); garm("R", 0, by + .9, .25, "power2.inOut")
    barm("R", -120, by + .1, .2); tl(f'tl.to("#b-armR",{{rotation:-100,svgOrigin:"60 -148",duration:.15,yoyo:true,repeat:3}},{f(by+.3)});'); barm("R", 0, by + 1.0, .3, "power2.inOut")
    mtalk("e2"); bb = T["bowback"]
    tl(f'tl.to("#m-all",{{rotation:22,svgOrigin:"0 0",duration:.25,yoyo:true,repeat:1,ease:"power2.inOut"}},{f(bb)});')
    tl(f'tl.set("#m-hat",{{opacity:0}},{f(bb+.25)});')
    fly("#flyBell", bb + .25, HAT_W, (BX - 40, BY - 150), -10, 0, MS * 1.7, AS * .9, .6, mid=(560, 1040))
    tl(f'tl.set("#cowbell",{{opacity:1}},{f(bb+.9)});')
    lp = T["loop"]
    tl(f'tl.set("#tr_duck .tp",{{attr:{{transform:"scale(1)"}}}},{f(lp-.3)}); tl.fromTo("#tr_duck",{{opacity:0}},{{opacity:1,duration:.4,immediateRender:false}},{f(lp-.3)});')
    lens_in(lp - .2, "q")
    g_pose_hook(lp, .4, "power2.inOut")
    blook(12, lp, 14); mlook(14, lp, 10)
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
    bun = [max(a, b) for a, b in zip(lips["bunny"], lips["kids"])]          # Bunny joins the kids' chorus
    lipsync(bun, "#b-mouth", "#b-smile", "0 -204", [0, .55, .8, 1.05])

def html():
    build()
    sunrays = "".join(f'<path d="M0,-100 L11,-126 L-11,-126Z" fill="#fff6d8" transform="rotate({a})"/>' for a in range(0, 360, 30))
    frost = "".join(f'<ellipse cx="{(i*137)%1080}" cy="{1700 + (i*53)%240}" rx="{4+(i%3)*3}" ry="3" fill="#ffffff" opacity=".6"/>' for i in range(30))
    motes = "".join(f'<circle cx="{(i*173+40)%1080}" cy="{700 + (i*311)%800}" r="{3+(i%3)}" fill="#ffffff" opacity=".5"/>' for i in range(24))
    tufts = "".join(f'<g class="tuft"><path d="M{x},{y} l-6,-18 M{x+6},{y} l0,-22 M{x+12},{y} l6,-18" stroke="#7fb862" stroke-width="5" stroke-linecap="round"/></g>' for x, y in ((150, 1760), (880, 1790), (980, 1860), (760, 1880), (420, 1880)))
    flowers = "".join(f'<g transform="translate({x},{y})"><circle r="7" fill="{c}"/><circle cx="-8" cy="4" r="6" fill="{c}"/><circle cx="8" cy="4" r="6" fill="{c}"/><circle cy="2" r="4" fill="#fff3a3"/></g>' for x, y, c in ((230, 1700, "#ff9ec4"), (930, 1760, "#ff9ec4"), (330, 1870, "#ffd23f")))
    sheen = ('<g opacity=".5"><path d="M380,1830 C420,1740 560,1690 700,1690 C780,1692 800,1730 760,1760 C700,1800 560,1850 460,1880 C400,1890 370,1860 380,1830Z" fill="#ffffff"/>'
             '<path d="M60,1850 C80,1790 200,1760 300,1760 C340,1770 330,1810 280,1830 C200,1860 120,1880 60,1850Z" fill="#ffffff"/></g>')
    tpx = f'<g transform="translate({GX+150},{GY+40}) scale(.3,.19) rotate(10)"><g id="tpx" transform="scale(0)">{FP["duck"]}</g></g>'
    mithu = f'<g filter="url(#f3d)"><g transform="translate({MI[0]},{MI[1]}) scale({MS})"><g id="mbob"><g id="mbody">{MITHU}</g></g></g></g>'
    golu = (f'<ellipse cx="{GX}" cy="{GY+8}" rx="150" ry="22" fill="#3a5a2a" opacity=".22"/>'
            f'<g id="pgolu" transform="translate({GX},{GY}) scale({GS})"><g id="rgolu"><g id="lean"><g id="gsq"><g id="gwrap" filter="url(#f3d)">{GOLU}</g></g></g></g></g>')
    bunny = f'<g id="pbunny" transform="translate({BUN[0]},{BUN[1]}) scale({BS})"><g id="rbunny"><g filter="url(#f3d)">{BUNNY}</g></g></g>'
    animals = (f'<clipPath id="clipAn"><rect x="0" y="0" width="1300" height="{CLIPY}"/></clipPath><g clip-path="url(#clipAn)">'
               + "".join(f'<g transform="translate({BX},{AH})"><g id="a{k}"><g transform="scale({AS})"><g id="a{k}i" filter="url(#f3d)">{art}</g></g></g></g>'
                         for k, art in (("duck", DUCK), ("cow", COW), ("pup", PUP))) + '</g>')
    flyBell = f'<g id="flyBell" transform="{tfr(0, 0)}">{BELL}</g>'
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
{frost}{sheen}{flowers}{tufts}
{trails()}{tpx}
{mango_tree()}
{mithu}
{animals}
{bush()}
{stump()}
{golu}
{bunny}
{sparkle("sp0", GX+150, GY+20, .6)}{sparkle("sp1", BX, UPY-40, 1.0)}{sparkle("sp2", HAT_W[0], HAT_W[1]-20, 1.0)}{sparkle("sp3", GX+40, GY-520, 1.0)}
{flyBell}
</g>
{lens()}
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
#recap{position:absolute;top:420px;left:40px;width:860px;display:flex;justify-content:space-between}
.pill{width:270px;background:rgba(255,246,232,.94);border-radius:40px;text-align:center;padding:6px 8px 12px;box-shadow:0 6px 0 rgba(20,20,60,.18)}
.pill .phi{font-size:68px;font-weight:800;line-height:1.15;-webkit-text-stroke:10px #fff;paint-order:stroke fill}
.pill .pen{font-size:48px;font-weight:800;color:#1565c0;line-height:1.05;-webkit-text-stroke:8px #fff;paint-order:stroke fill}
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
print("ok", len(J), "DUR", DUR, "bellW", BELL_W, "hatW", HAT_W)
