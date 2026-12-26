"""Golu & Dost Ep 55 — अच्छी आदतें #3: पानी पियो | Drink Water (habit).
Set: Golu's courtyard आँगन (Ep46/50) on a sunny winter late morning. NEW: two-tier wooden stand with a covered clay MATKA + brass tap,
two steel glasses. Bunny snatches + gulps -> hiccups -> her empty glass floats onto Mithu (hat #48) -> Golu shows: sit, sip slowly ->
Mithu bows the glass back -> Bunny asks "मेरी बारी?", waits, fills at the tap, SITS, sips -> hiccups gone -> recap -> winter line -> viewer -> loop.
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
k = 'id="g-sweat" opacity="0"'; assert k in GOLU; GOLU = GOLU.replace(k, 'id="g-sweat"')
GOLU = GOLU.replace('class="sleeve" opacity="0"', 'class="sleeve"')
F3D = tsrc[tsrc.index('<filter id="f3d"'):tsrc.index('</filter>') + len('</filter>')]
MITHU = open(f"{HERE}/mithu_src.txt").read()
BUNNY = open(f"{HERE}/bunny_v2.svg.txt").read()
# sweat drop (thirsty) on Golu's head, left of the left ear root
GOLU = GOLU.replace('<g id="g-brow">', '<g id="g-drop" opacity="0"><path d="M-170,-560 q-22,34 0,44 q22,-10 0,-44Z" fill="#8fd3f5" stroke="#4aa8e0" stroke-width="4"/><ellipse cx="-176" cy="-530" rx="4" ry="7" fill="#fff"/></g><g id="g-brow">', 1)
assert 'id="g-drop"' in GOLU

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
    rg("gHillA", [(0, "#d6cdea"), (1, "#b3a7d6")], "40%", "20%", "80%"),
    rg("gTree", [(0, "#a8dc8a"), (.6, "#6dbb5e"), (1, "#3f8f45")], "40%", "30%", "80%"),
    rg("gPlant", [(0, "#9be08a"), (.6, "#4fb05a"), (1, "#2c7a3a")], "40%", "30%", "80%"),
    rg("gMatka", [(0, "#f4b183"), (.45, "#d9824f"), (.8, "#a85a30"), (1, "#7d3b1f")], "34%", "30%", "78%"),
    rg("gLid", [(0, "#f0a878"), (.6, "#c46e3e"), (1, "#8a4423")], "36%", "28%", "80%"),
    rg("gBrass", [(0, "#fff2b0"), (.5, "#f0c040"), (1, "#b8860b")], "35%", "30%", "75%"),
    lg("gSteel", [(0, "#7d8ca3"), (.18, "#dfe7f3"), (.32, "#ffffff"), (.5, "#b9c6d8"), (.8, "#8e9db4"), (1, "#6b7a91")], 1, 0),
    lg("gWat", [(0, "#d6f3ff"), (1, "#5cc1ee")]),
    lg("gSkyD", [(0, "#8fc8f2"), (.55, "#cfe6f8"), (1, "#fff1d8")]),
    lg("gWallC", [(0, "#fff3de"), (1, "#f4d7ae")]),
    lg("gEave", [(0, "#e2735a"), (1, "#a8443a")]),
    lg("gFloor", [(0, "#f6dcb4"), (1, "#e0b483")]),
    lg("gDoor", [(0, "#5aa6e8"), (1, "#2f6fb8")]),
    lg("gWood", [(0, "#d99a5b"), (1, "#a8693a")]),
    lg("gWinC", [(0, "#cfe9ff"), (1, "#9fcff3")]),
    lg("gPot", [(0, "#c98a5e"), (1, "#8a5a36")]),
])

# ---------------- layout (world coords; world zoom 1.2) ----------------
GX, GY, GS = 392, 1500, .8          # Golu sits on a low पीढ़ा
BUN = (806, 1640); BS = .6         # Bunny on her stool (stands, later sits)
MI = (185, 1120); MS = .7
HAT = (MI[0] + 14 * MS, MI[1] - 302 * MS)
Z, X0, Y0 = 1.2, 90, 340
def SC(x, y): return ((x - X0) * Z, (y - Y0) * Z)
TIER2 = 1580                         # lower shelf top (glasses)
TIER1 = 1440                         # upper shelf top (matka)
MK = (636, TIER1)                    # matka bottom centre
SPOUT = (710, 1474)                  # tap spout tip
GA0 = (710, TIER2)                   # Bunny's glass on the shelf (under the spout)
GB0 = (532, TIER2)                   # Golu's glass
GSC = .9                             # glass scale on the shelf
GMOUTH = (352, 1322)                 # Golu's glass bottom while sipping
GBS = round(1.19 * BS, 3)            # Bunny-held glass scale
BHOLD = (BUN[0] - 65 * BS, BUN[1] - 44 * BS)   # Bunny holds her glass (bottom)
BMOUTH = (BUN[0] - 12 * BS / .52, BUN[1] - 186 * BS + 28.6 * BS / .52)   # Bunny sips (bottom), tilted
GHAND = (516, 1420)

# ---------------- props ----------------
def glass_svg(wid):
    """steel tumbler, local origin = bottom centre, h 84; #wid = water surface (opacity)."""
    return ('<path d="M-31,-84 L31,-84 L25,-5 Q24,0 19,0 L-19,0 Q-24,0 -25,-5Z" fill="url(#gSteel)"/>'
            '<ellipse cx="0" cy="-84" rx="31" ry="7" fill="#4e5b70"/>'
            f'<ellipse id="{wid}" cx="0" cy="-83" rx="27" ry="5.5" fill="#8fd3f5"/>'
            '<ellipse cx="0" cy="-84" rx="31" ry="7" fill="none" stroke="#eef3fb" stroke-width="3"/>'
            '<path d="M-14,-74 L-11,-12" stroke="#ffffff" stroke-width="7" stroke-linecap="round" opacity=".85"/>'
            '<path d="M-27,-30 Q0,-24 27,-30" stroke="#7d8ca3" stroke-width="3" fill="none" opacity=".7"/>')
def glass_empty():
    return ('<path d="M-31,-84 L31,-84 L25,-5 Q24,0 19,0 L-19,0 Q-24,0 -25,-5Z" fill="url(#gSteel)"/>'
            '<ellipse cx="0" cy="-84" rx="31" ry="7" fill="#4e5b70"/><ellipse cx="0" cy="-84" rx="31" ry="7" fill="none" stroke="#eef3fb" stroke-width="3"/>'
            '<path d="M-14,-74 L-11,-12" stroke="#ffffff" stroke-width="7" stroke-linecap="round" opacity=".85"/>')

def stand():
    x0, x1 = 482, 792
    legs = "".join(f'<rect x="{x}" y="{TIER2-4}" width="20" height="{1636-TIER2}" rx="7" fill="url(#gWood)"/>' for x in (x0 + 10, x1 - 30))
    up = (f'<rect x="564" y="{TIER1}" width="16" height="{TIER2-TIER1}" rx="6" fill="#a8693a"/><rect x="692" y="{TIER1}" width="16" height="{TIER2-TIER1}" rx="6" fill="#a8693a"/>'
          f'<rect x="550" y="{TIER1-8}" width="172" height="22" rx="9" fill="url(#gWood)"/><path d="M560,{TIER1-2} h152" stroke="#f0c088" stroke-width="4" opacity=".7"/>')
    return (f'<g><ellipse cx="{(x0+x1)/2}" cy="1640" rx="190" ry="16" fill="#6e6aa0" opacity=".25"/>{legs}{up}'
            f'<rect x="{x0}" y="{TIER2-8}" width="{x1-x0}" height="24" rx="10" fill="url(#gWood)"/><path d="M{x0+12},{TIER2-2} h{x1-x0-24}" stroke="#f0c088" stroke-width="4" opacity=".7"/>'
            f'<rect x="{x0+8}" y="1618" width="{x1-x0-16}" height="14" rx="6" fill="#a8693a"/></g>')

def matka():
    x, y = MK
    band = "".join(f'<circle cx="{x + 70*math.sin(a):.0f}" cy="{y-92 + 6*math.cos(a):.0f}" r="5" fill="#fff4e0"/>' for a in [i * .42 - 1.26 for i in range(7)])
    return (f'<g><ellipse cx="{x}" cy="{y}" rx="58" ry="9" fill="#6e4a3a" opacity=".3"/>'
            f'<ellipse cx="{x}" cy="{y-80}" rx="88" ry="82" fill="url(#gMatka)"/>'
            f'<path d="M{x-70},{y-100} Q{x},{y-84} {x+70},{y-100}" stroke="#fff0dc" stroke-width="9" fill="none" stroke-linecap="round" opacity=".9"/>{band}'
            f'<path d="M{x-62},{y-58} Q{x},{y-44} {x+62},{y-58}" stroke="#7d3b1f" stroke-width="5" fill="none" opacity=".5"/>'
            f'<rect x="{x-40}" y="{y-176}" width="80" height="26" rx="10" fill="#b8643a"/>'
            f'<ellipse cx="{x}" cy="{y-176}" rx="48" ry="12" fill="#c97445"/>'
            # lid (always on)
            f'<ellipse cx="{x}" cy="{y-180}" rx="54" ry="14" fill="url(#gLid)"/><path d="M{x-46},{y-184} Q{x},{y-214} {x+46},{y-184}Z" fill="url(#gLid)"/>'
            f'<circle cx="{x}" cy="{y-210}" r="10" fill="#b8643a"/><circle cx="{x-3}" cy="{y-213}" r="3.5" fill="#ffd2b0"/>'
            f'<ellipse cx="{x-40}" cy="{y-112}" rx="18" ry="30" fill="#fff" opacity=".28" transform="rotate(-20 {x-40} {y-112})"/>'
            # brass tap on the right side
            f'<rect x="{x+78}" y="{y-38}" width="26" height="14" rx="6" fill="url(#gBrass)"/>'
            f'<path d="M{x+100},{y-34} Q{SPOUT[0]+4},{y-34} {SPOUT[0]},{SPOUT[1]}" stroke="#d9a520" stroke-width="12" fill="none" stroke-linecap="round"/>'
            f'<g id="tapk"><rect x="{x+97}" y="{y-56}" width="12" height="22" rx="4" fill="#c9971c"/><circle cx="{x+103}" cy="{y-60}" r="11" fill="url(#gBrass)"/></g></g>')

def stream():
    x, y0, y1 = SPOUT[0], SPOUT[1] + 4, GA0[1] - 84 * GSC + 2
    return (f'<g id="strm" opacity="0"><rect x="{x-6}" y="{y0}" width="12" height="{y1-y0:.0f}" rx="6" fill="url(#gWat)"/>'
            f'<path d="M{x-2},{y0+6} v{y1-y0-12:.0f}" stroke="#fff" stroke-width="3" stroke-dasharray="6 10" opacity=".8"/>'
            f'<ellipse cx="{x}" cy="{y1:.0f}" rx="16" ry="5" fill="#d6f3ff" opacity=".9"/></g>')

def pidha(x, y, w=150):
    return (f'<g><ellipse cx="{x}" cy="{y+56}" rx="{w*.62:.0f}" ry="12" fill="#6e6aa0" opacity=".25"/>'
            f'<rect x="{x-w/2+14:.0f}" y="{y+8}" width="16" height="48" rx="6" fill="#8a5a30"/><rect x="{x+w/2-30:.0f}" y="{y+8}" width="16" height="48" rx="6" fill="#8a5a30"/>'
            f'<rect x="{x-w/2:.0f}" y="{y-6}" width="{w}" height="24" rx="10" fill="url(#gWood)"/><path d="M{x-w/2+14:.0f},{y+2} h{w-28}" stroke="#f0c088" stroke-width="4" opacity=".7"/></g>')

def seat(x, y, w):
    h = GY - y
    return (f'<g><rect x="{x-w/2+16:.0f}" y="{y+8}" width="18" height="{h-4}" rx="6" fill="#8a5a30"/><rect x="{x+w/2-34:.0f}" y="{y+8}" width="18" height="{h-4}" rx="6" fill="#8a5a30"/>'
            f'<rect x="{x-w/2:.0f}" y="{y-6}" width="{w}" height="26" rx="10" fill="url(#gWood)"/><path d="M{x-w/2+14:.0f},{y+2} h{w-28}" stroke="#f0c088" stroke-width="4" opacity=".7"/></g>')

# ---------------- set: courtyard by late morning ----------------
def courtyard():
    sun_rays = "".join(f'<path d="M0,-96 L10,-122 L-10,-122Z" fill="#fff0b8" transform="rotate({a})"/>' for a in range(0, 360, 30))
    sun = (f'<g transform="translate(820,880) scale(.45)"><circle r="220" fill="url(#gGlowS)"/><g id="sunr">{sun_rays}</g><circle r="86" fill="url(#gSunG)"/>'
           '<path d="M-30,-8 q10,-10 20,0 M12,-8 q10,-10 20,0" stroke="#b5651d" stroke-width="7" fill="none" stroke-linecap="round"/>'
           '<path d="M-20,20 q20,18 40,0" stroke="#b5651d" stroke-width="7" fill="none" stroke-linecap="round"/>'
           '<ellipse cx="-46" cy="14" rx="12" ry="7" fill="#ff9a7a" opacity=".6"/><ellipse cx="46" cy="14" rx="12" ry="7" fill="#ff9a7a" opacity=".6"/></g>')
    far = ('<g filter="url(#fblurH)"><ellipse cx="220" cy="1040" rx="520" ry="120" fill="url(#gHillA)"/><ellipse cx="900" cy="1050" rx="480" ry="130" fill="url(#gHillA)"/>'
           '<circle cx="840" cy="930" r="90" fill="url(#gTree)"/><circle cx="930" cy="960" r="70" fill="url(#gTree)"/><circle cx="760" cy="975" r="60" fill="url(#gTree)"/></g>')
    wall = ('<rect x="0" y="1010" width="1080" height="440" fill="url(#gWallC)"/>'
            '<rect x="0" y="1010" width="1080" height="20" fill="#e9c79a" opacity=".6"/>'
            '<path d="M-20,1022 L1100,1022 L1100,980 Q540,968 -20,980Z" fill="url(#gEave)"/>'
            + "".join(f'<path d="M{x},984 q20,-12 40,0" stroke="#c7563f" stroke-width="5" fill="none"/>' for x in range(-10, 1100, 40)) +
            '<path d="M-20,1020 L1100,1020" stroke="#ffe2c0" stroke-width="5" opacity=".7"/>'
            '<rect x="372" y="1090" width="150" height="150" rx="18" fill="#8a5a30"/><rect x="384" y="1102" width="126" height="126" rx="12" fill="url(#gWinC)"/>'
            '<path d="M447,1102 V1228" stroke="#8a5a30" stroke-width="8"/>'
            '<path d="M396,1216 L430,1120 M416,1220 L446,1140" stroke="#fff" stroke-width="7" stroke-linecap="round" opacity=".55"/>'
            '<rect x="352" y="1084" width="22" height="162" rx="8" fill="#3f8ef0"/><rect x="520" y="1084" width="22" height="162" rx="8" fill="#3f8ef0"/>'
            '<rect x="812" y="1120" width="176" height="330" rx="70" fill="#9a6a3a"/><rect x="826" y="1136" width="148" height="314" rx="60" fill="url(#gDoor)"/>'
            '<path d="M900,1140 V1450" stroke="#2a5fa0" stroke-width="6"/><circle cx="885" cy="1300" r="8" fill="#ffd24a"/><circle cx="915" cy="1300" r="8" fill="#ffd24a"/>'
            '<path d="M826,1200 h148 M826,1380 h148" stroke="#7fb8ef" stroke-width="5" opacity=".6"/>'
            + "".join(f'<path d="M{x},1122 q-9,22 0,40 q9,-18 0,-40Z" fill="#4cb35a"/><circle cx="{x}" cy="1118" r="8" fill="#ff9a1a"/>' for x in range(822, 990, 24)) +
            '<rect x="0" y="1440" width="1080" height="16" fill="#d9b07e"/>')
    floor = ('<rect x="0" y="1450" width="1080" height="560" fill="url(#gFloor)"/>'
             + "".join(f'<path d="M{540 + (x-540)*0.55:.0f},1456 L{x},2000" stroke="#d6a876" stroke-width="3" opacity=".55"/>' for x in range(-600, 1700, 180)) +
             "".join(f'<path d="M0,{y} H1080" stroke="#d6a876" stroke-width="3" opacity=".5"/>' for y in (1520, 1620, 1760, 1950)) +
             '<ellipse cx="560" cy="1560" rx="560" ry="40" fill="#fff6dc" opacity=".25"/>'
             '<path d="M640,1040 L520,1450 L900,1450 L760,1040Z" fill="#fff6d0" opacity=".12"/>')
    pole = ('<ellipse cx="185" cy="1468" rx="40" ry="10" fill="#6e6aa0" opacity=".25"/><rect x="175" y="1126" width="20" height="342" rx="8" fill="url(#gWood)"/>'
            '<rect x="155" y="1122" width="60" height="16" rx="8" fill="#a8693a"/><rect x="173" y="1440" width="24" height="30" rx="6" fill="#8a5a30"/>')
    plant = ('<g transform="translate(250,1450)"><ellipse cx="0" cy="8" rx="44" ry="9" fill="#6e6aa0" opacity=".22"/><path d="M-34,-44 L34,-44 L26,6 L-26,6Z" fill="url(#gPot)"/>'
             '<rect x="-38" y="-52" width="76" height="14" rx="6" fill="#b07a52"/>'
             '<g id="tulsi"><ellipse cx="0" cy="-92" rx="34" ry="42" fill="url(#gPlant)"/><ellipse cx="-22" cy="-70" rx="20" ry="18" fill="url(#gPlant)"/><ellipse cx="22" cy="-72" rx="20" ry="18" fill="url(#gPlant)"/>'
             '<circle cx="-8" cy="-120" r="5" fill="#b06ad0"/><circle cx="10" cy="-112" r="4" fill="#b06ad0"/></g></g>')
    motes = "".join(f'<circle cx="{(i*173+40)%1080}" cy="{700 + (i*311)%700}" r="{3+(i%3)}" fill="#fff8e0" opacity=".55"/>' for i in range(20))
    ball = ('<g transform="translate(470,1606)"><ellipse cx="0" cy="22" rx="30" ry="6" fill="#6e6aa0" opacity=".25"/><circle r="26" fill="#ff5a4e"/>'
            '<path d="M-26,0 Q0,-12 26,0" stroke="#ffd23f" stroke-width="8" fill="none"/><path d="M-22,12 Q0,2 22,12" stroke="#3fa9f5" stroke-width="6" fill="none"/>'
            '<ellipse cx="-9" cy="-12" rx="7" ry="4" fill="#fff" opacity=".6"/></g>')
    return f'<rect y="-10" width="1080" height="1100" fill="url(#gSkyD)"/>{sun}{cloud("cl0", 200, 820, .7)}{cloud("cl1", 620, 720, .5)}{far}{wall}{floor}{plant}{pole}{ball}<g id="motes">{motes}</g>'

WORDS = [
    ("wThirst", ["प्यास लगी!"], ["I'm thirsty!"], "#e65100"),
    ("wGulp", ["गट-गट-गट!"], ["Gulp-gulp!"], "#1565c0"),
    ("wHat", ["गिलास टोपी!"], ["Glass hat!"], "#2e7d32"),
    ("wSlow", ["धीरे-धीरे"], ["Slowly"], "#6a1fc2"),
    ("wSit", ["बैठकर · घूँट-घूँट"], ["Sit · Sip"], "#00838f"),
    ("wWater", ["पानी"], ["Water"], "#0277bd"),
    ("wTurn", ["मेरी बारी?"], ["My turn?"], "#00838f"),
    ("wSitFirst", ["पहले बैठो!"], ["Sit first!"], "#00838f"),
    ("wGone", ["हिचकी भाग गई!"], ["Hiccups gone!"], "#c2185b"),
    ("wWell", ["शाबाश!"], ["Well done!"], "#2e7d32"),
    ("wWinter", ["ठंड में भी पानी पियो!"], ["Drink water in winter too!"], "#0277bd"),
    ("wYou", ["तुमने आज पानी पिया?"], ["Did you drink water today?"], "#c2185b"),
    ("wBye", ["कल फिर मिलेंगे!"], ["See you tomorrow!"], "#6a1fc2"),
]
PILLS = [("बैठो", "Sit", "#00838f"), ("धीरे-धीरे", "Slowly", "#6a1fc2"), ("पानी", "Water", "#0277bd")]
def overlays():
    w = '<div class="badge">अच्छी आदतें #3 · Good Habits</div>'
    for i, his, ens, hc in WORDS:
        w += (f'<div class="word" id="{i}"><div class="card">' + "".join(f'<div class="hi" style="color:{hc}">{h}</div>' for h in his)
              + "".join(f'<div class="en" style="color:#1565c0">{e}</div>' for e in ens) + '</div></div>')
    w += '<div class="pills" id="pills">' + "".join(f'<div class="pill" id="pl{k}"><div class="ph" style="color:{c}">{h}</div><div class="pe">{e}</div></div>' for k, (h, e, c) in enumerate(PILLS)) + '</div>'
    # hiccup bubbles (HTML so Devanagari shapes correctly)
    hx, hy = SC(BUN[0] - 170, BUN[1] - 330)
    for j in range(2):
        w += f'<div class="hic" id="hic{j}" style="left:{hx - 90 + j*40:.0f}px;top:{hy - 60 - j*70:.0f}px">हिक!</div>'
    return w

# Mithu's hat #48 = Bunny's empty steel glass upside down on his crown
HATG = f'<g id="m-hat"><g transform="translate(14,-302) rotate(180) scale(1.0)">{glass_empty()}</g></g>'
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
    return [CUE[lid] + D[lid] * (i + .3) / n for i in range(n)]
def gmove(sel, t, p0, p1, r0, r1, s0, s1, d, mid=None):
    """glass move (attr transform), stays visible."""
    if mid is None:
        tl(f'tl.fromTo("{sel}",{{attr:{{transform:"{tfr(*p0, r0, s0)}"}}}},{{attr:{{transform:"{tfr(*p1, r1, s1)}"}},duration:{d},ease:"power2.inOut",immediateRender:false}},{f(t)});')
    else:
        fly(sel, t, p0, p1, r0, r1, s0, s1, d, hide=False, mid=mid)
def water(wid, t, on, d=.3): tl(f'tl.to("#{wid}",{{opacity:{1 if on else 0},duration:{d}}},{f(t)});')
def gulp_sway(sel_pos, t, n, r0, r1, s, d=.22):
    """tilt glass back and forth at the mouth n times."""
    p = sel_pos
    for j in range(n):
        tl(f'tl.to("{p[0]}",{{attr:{{transform:"{tfr(*p[1], r1, s)}"}},duration:{d/2},ease:"sine.inOut"}},{f(t+j*d)}); tl.to("{p[0]}",{{attr:{{transform:"{tfr(*p[1], r0, s)}"}},duration:{d/2},ease:"sine.inOut"}},{f(t+j*d+d/2)});')

def build():
    tl('gsap.set(".word",{opacity:0,scale:.3}); gsap.set(".spk",{opacity:0}); gsap.set(".pill",{opacity:0}); gsap.set("#pills",{opacity:0}); gsap.set(".hic",{opacity:0});')
    tl('gsap.set("#g-trunk",{svgOrigin:"0 -352",rotation:-30}); gsap.set("#g-ear",{svgOrigin:"-90 -380"}); gsap.set("#g-ear2",{svgOrigin:"90 -380"});')
    tl('gsap.set("#b-earL",{svgOrigin:"-40 -300"}); gsap.set("#b-earR",{svgOrigin:"44 -300"}); gsap.set("#cam",{transformOrigin:"0px 0px"});')
    tl('gsap.set("#m-hat",{opacity:0}); gsap.set("#b-stars",{opacity:0});')
    nb = int(DUR / BEAT)
    tl(f'tl.to("#g-body",{{scaleY:.955,scaleX:1.022,svgOrigin:"0 0",duration:{BEAT/2},yoyo:true,repeat:{nb*2-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#g-head",{{y:8,rotation:2,svgOrigin:"0 -240",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.1);')
    tl(f'tl.to("#m-wing",{{rotation:-6,svgOrigin:"-24 -140",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#mbob",{{y:-8,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.2);')
    tl(f'tl.to("#b-head",{{rotation:3,svgOrigin:"0 -150",duration:{BEAT},yoyo:true,repeat:{nb-3},ease:"sine.inOut"}},0.15);')
    tl(f'tl.to("#sunr",{{rotation:30,svgOrigin:"0 0",duration:{DUR},ease:"none"}},0);')
    for i, d in enumerate([40, -30]): tl(f'tl.fromTo("#cl{i}",{{x:0}},{{x:{d},duration:{DUR},ease:"none"}},0);')
    tl(f'tl.fromTo("#motes",{{y:0}},{{y:-40,duration:{DUR},ease:"none"}},0);')
    tl(f'tl.fromTo("#tulsi",{{rotation:-2}},{{rotation:2,transformOrigin:"50% 100%",duration:1.4,yoyo:true,repeat:{int(DUR/1.4)},ease:"sine.inOut"}},0);')

    # ===== HOOK (frame 1): Golu seated, thirsty: trunk up, sweat drop, ears fanning, card
    tl('tl.set("#g-trunk",{rotation:-46,svgOrigin:"0 -352"},0); tl.set("#g-drop",{opacity:1},0); tl.set("#g-worry",{opacity:1},0); tl.set("#g-brow",{opacity:0},0);  tl.set("#gwrap .pup",{x:8,y:-6},0); tl.set(".bpup",{x:-12,y:4},0); tl.set(".mpup",{x:4,y:4},0);')
    tl(f'tl.set("#g-worry",{{opacity:0}},{f(T["zoom"])}); tl.set("#g-brow",{{opacity:1}},{f(T["zoom"])});')
    tl('tl.set("#wThirst",{opacity:1,scale:.92},0); tl.to("#wThirst",{scale:1,duration:.3,ease:"back.out(3)"},0.02);')
    for j in range(6):   # ears fanning (offset)
        t = .05 + j * .34
        tl(f'tl.fromTo("#g-ear",{{rotation:0}},{{rotation:-16,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{f(t)}); tl.fromTo("#g-ear2",{{rotation:0}},{{rotation:16,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{f(t+.08)});')
    tl(f'tl.fromTo("#g-drop",{{y:0}},{{y:24,duration:.5,ease:"power1.in",repeat:3,immediateRender:false}},0.05); tl.to("#g-drop",{{opacity:0,duration:.2}},{f(T["zoom"])});')
    tl(f'tl.fromTo("#lean",{{rotation:0}},{{rotation:-2,svgOrigin:"0 0",duration:.25,yoyo:true,repeat:5,ease:"sine.inOut",immediateRender:false}},0.1);')   # panting
    word_out("wThirst", END("k1") + .05)
    # Bunny snatches: zoom-reach to her glass (streak), back on her stool, then gulps standing
    zt = T["zoom"]
    tl(f'tl.fromTo("#zoomS",{{opacity:0}},{{opacity:.8,duration:.08,yoyo:true,repeat:1,immediateRender:false}},{f(zt)});')
    tl(f'tl.fromTo("#rbunny",{{x:0}},{{x:-150,duration:.18,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(zt)});')
    tl(f'tl.set("#gA",{{attr:{{transform:"{tfr(*BHOLD, 0, GBS)}"}}}},{f(zt+.2)});')
    barm("L", -40, zt + .12, .15); barm("R", 40, zt + .12, .15); blook(-8, zt, -4)
    # gulp: glass at mouth, tilting fast
    g0 = CUE["b1"]; card("wGulp", g0 + .3, END("b1") + .1)
    gmove("#gA", g0, BHOLD, BMOUTH, 0, -28, GBS, GBS, .15)
    tl(f'tl.to(".bpup",{{x:0,y:-8,duration:.1}},{f(g0)});')
    gulp_sway(("#gA", BMOUTH), g0 + .2, int((D["b1"] - .2) / .2), -28, -50, GBS, .2)
    water("wA", END("b1") - .2, False, .15)
    # hiccups: hop + bubble each; second one flips the EMPTY glass up on a slow sparkle arc to Mithu
    hs = onsets("b2", 2)
    for j, t in enumerate(hs):
        b_hop(t, 34, .12)
        tl(f'tl.fromTo("#hic{j}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.18,ease:"back.out(3)",immediateRender:false}},{f(t)}); tl.to("#hic{j}",{{opacity:0,y:-30,duration:.25}},{f(t+.55)});')
        ears_b(t)
    bsurp(hs[0], END("b2") + .2)
    ht = T["hat"]
    fly("#gA", ht, BMOUTH, (HAT[0] - 6, HAT[1] - 70), -50, 180, GBS, 1.0 * MS, .8, hide=False, mid=(520, 860))
    gmove("#gA", ht + .8, (HAT[0] - 6, HAT[1] - 70), (HAT[0], HAT[1] + 2), 180, 180, 1.0 * MS, 1.0 * MS, .12)
    tl(f'tl.set("#gA",{{opacity:0}},{f(ht+.92)}); tl.set("#m-hat",{{opacity:1}},{f(ht+.92)});')
    tl(f'tl.fromTo("#m-all",{{scaleY:1}},{{scaleY:.86,svgOrigin:"0 0",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(ht+.92)});')
    sparkle_at(0, ht + .9); barm("L", 0, ht, .3, "power2.inOut"); barm("R", 0, ht + .05, .3, "power2.inOut")
    look(-13, ht + .2, -16); blook(-12, ht + .2, -8); mlook(-2, ht + .5, -5)
    mtalk("m1"); card("wHat", CUE["m1"], END("m1") + .15); mlook(3, CUE["m1"], 4)
    tl(f'tl.to("#mbody",{{scale:1.06,svgOrigin:"0 -100",duration:.25,yoyo:true,repeat:1,ease:"sine.inOut"}},{f(CUE["m1"])});')
    happy(CUE["m1"] + .2, END("m1")); tl(f'tl.fromTo("#lean",{{rotation:0}},{{rotation:-4,svgOrigin:"0 0",duration:.15,yoyo:true,repeat:3,immediateRender:false}},{f(CUE["m1"]+.2)});')
    # ===== LEARN: Golu kind "धीरे-धीरे"
    look(13, CUE["g2"], 4); blook(-12, CUE["g2"], 2); trunk(-20, CUE["g2"], .3, "power2.out")
    garm("R", -60, CUE["g2"] + .3, .25); tl(f'tl.to("#g-armR",{{rotation:-50,svgOrigin:"128 -226",duration:.25,yoyo:true,repeat:3,ease:"sine.inOut"}},{f(CUE["g2"]+.55)});')
    card("wSlow", CUE["g2"] + .5, END("k2") + .15); garm("R", 0, END("g2"), .25, "power2.inOut")
    # g3: Golu takes his glass, sips (sitting)
    tk = T["take"]
    look(13, tk - .2, 10); garm("R", -62, tk, .25, "power2.out")
    gmove("#gB", tk + .2, GB0, GHAND, 0, 0, GSC, .8, .25)
    gmove("#gB", tk + .5, GHAND, GMOUTH, 0, -22, .8, .8, .45)
    garm("R", 40, tk + .5, .4, "power2.inOut"); garm("L", -40, tk + .55, .4, "power2.inOut"); trunk(-50, tk + .4, .3, "power2.out")
    card("wSit", CUE["g3"] + .3, END("g3") + .2); look(-6, tk + .6, 4)
    sp = T["sip"]
    for j in range(2):
        tl(f'tl.to("#gB",{{attr:{{transform:"{tfr(*GMOUTH, -34, .8)}"}},duration:.3,ease:"sine.inOut"}},{f(sp+j*.7)}); tl.to("#gB",{{attr:{{transform:"{tfr(*GMOUTH, -22, .8)}"}},duration:.3,ease:"sine.inOut"}},{f(sp+j*.7+.35)});')
        tl(f'tl.fromTo("#g-head",{{y:0}},{{y:6,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{f(sp+j*.7+.1)});')
    happy(sp, END("g4") + .1)
    # g4 "आह! पानी!" glass back to the shelf (its water level drops)
    ah = CUE["g4"]
    gmove("#gB", ah + .1, GMOUTH, GHAND, -22, 0, .8, .8, .3); gmove("#gB", ah + .4, GHAND, GB0, 0, 0, .8, GSC, .25)
    water("wB", ah, False, .2)
    garm("L", 0, ah + .1, .3, "power2.inOut"); garm("R", -62, ah + .1, .3, "power2.inOut"); garm("R", 0, ah + .65, .3, "power2.inOut"); trunk(-30, ah + .2, .3, "power2.inOut")
    tl(f'tl.fromTo("#gsq",{{scaleY:1}},{{scaleY:.94,scaleX:1.03,svgOrigin:"0 0",duration:.14,yoyo:true,repeat:1,immediateRender:false}},{f(ah)});')
    card("wWater", CUE["g4"] + .45, END("m2") + .15); look(0, END("g4"), 2)
    mtalk("m2"); mlook(4, CUE["m2"], 4)
    # Mithu bows: the empty glass floats back to the shelf under the tap
    bb = T["back"]
    tl(f'tl.to("#m-all",{{rotation:22,svgOrigin:"0 0",duration:.22,yoyo:true,repeat:1,ease:"power2.inOut"}},{f(bb-.12)});')
    tl(f'tl.set("#m-hat",{{opacity:0}},{f(bb)}); tl.set("#gA",{{opacity:1}},{f(bb)});')
    fly("#gA", bb, HAT, GA0, 180, 360, 1.0 * MS, GSC, .9, hide=False, mid=(520, 880))
    tl(f'tl.set("#gA",{{attr:{{transform:"{tfr(*GA0, 0, GSC)}"}}}},{f(bb+.92)});')
    sparkle_at(1, bb + .9); look(13, bb + .3, -10); blook(-12, bb + .6, 4); mlook(5, bb, 5)
    # ===== TRY: Bunny two foot taps -> reach -> STOP -> paw high "मेरी बारी?"
    ft = T["taps"]
    for j in range(2):
        tl(f'tl.fromTo("#b-foot",{{rotation:0}},{{rotation:-14,svgOrigin:"10 -8",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(ft+j*.2)});')
    tl(f'tl.fromTo("#rbunny",{{rotation:0}},{{rotation:-10,svgOrigin:"0 0",duration:.18,immediateRender:false}},{f(ft+.45)}); tl.to("#rbunny",{{rotation:0,svgOrigin:"0 0",duration:.18}},{f(ft+.8)});')
    barm("R", -118, CUE["b3"], .25); blook(-12, CUE["b3"], -6)
    tl(f'tl.to("#b-armR",{{rotation:-128,svgOrigin:"60 -148",duration:.14,yoyo:true,repeat:3,ease:"sine.inOut"}},{f(CUE["b3"]+.3)});')
    card("wTurn", CUE["b3"], END("b3") + .3); look(13, CUE["b3"], -4)
    # Golu: two nods + "हाँ, बनी! पहले बैठो!"
    g5 = CUE["g5"]
    g_nod(g5 - .45); g_nod(g5 - .1); barm("R", 0, g5 + .3, .25, "power2.inOut")
    card("wSitFirst", g5 + .6, END("m3") + .15)
    # Bunny fills at the tap (calm reach, not a zoom): presses the tap knob, stream fills her glass
    fl = T["fill"]
    tl(f'tl.fromTo("#rbunny",{{rotation:0}},{{rotation:0,svgOrigin:"0 0",duration:.2,immediateRender:false}},{f(fl-.4)});')
    barm("L", 122, fl - .3, .22); b_hop(fl - .12, 90, .12)
    tl(f'tl.fromTo("#tapk",{{y:0}},{{y:6,duration:.12,immediateRender:false}},{f(fl)}); tl.to("#tapk",{{y:0,duration:.12}},{f(fl+1.0)});')
    tl(f'tl.fromTo("#strm",{{opacity:0}},{{opacity:1,duration:.1,immediateRender:false}},{f(fl+.05)}); tl.to("#strm",{{opacity:0,duration:.12}},{f(fl+.95)});')
    water("wA", fl + .5, True, .45); blook(-12, fl, 8)
    # she takes the glass and hops back, then SITS on her stool
    gt = fl + 1.1
    barm("L", -40, gt, .2); barm("R", 40, gt, .2)
    gmove("#gA", gt, GA0, BHOLD, 0, 0, GSC, GBS, .4)
    tl(f'tl.to("#rbunny",{{rotation:0,svgOrigin:"0 0",duration:.3,ease:"power2.inOut"}},{f(gt+.3)});')
    st = T["sit"]
    tl(f'tl.to("#bsit",{{attr:{{transform:"translate(0,46) scale(1.04,.9)"}},duration:.25,ease:"power2.inOut"}},{f(st)});')
    gmove("#gA", st, BHOLD, (BHOLD[0], BHOLD[1] + 46 * BS), 0, 0, GBS, GBS, .25)
    mtalk("m3"); mlook(5, CUE["m3"], 5)
    # b4 slow sips (two), then happy
    b4 = CUE["b4"]; SIPB = (BMOUTH[0], BMOUTH[1] + 24)
    gmove("#gA", b4 - .05, (BHOLD[0], BHOLD[1] + 46 * BS), SIPB, 0, -26, GBS, GBS, .25)
    for j in range(2):
        tl(f'tl.to("#gA",{{attr:{{transform:"{tfr(*SIPB, -38, GBS)}"}},duration:.35,ease:"sine.inOut"}},{f(b4+.25+j*.75)}); tl.to("#gA",{{attr:{{transform:"{tfr(*SIPB, -26, GBS)}"}},duration:.35,ease:"sine.inOut"}},{f(b4+.6+j*.75)});')
    bhappy(b4 + .2, b4 + 1.6)
    gd = b4 + 1.75
    gmove("#gA", gd, SIPB, (BHOLD[0], BHOLD[1] + 46 * BS), -26, 0, GBS, GBS, .25)
    water("wA", gd, False, .2)
    card("wGone", gd - .1, END("b4") + .2); bhappy(gd + .3, END("g6") + .2)
    tl(f'tl.fromTo("#rbunny",{{y:0}},{{y:-20,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{f(END("b4")-.4)});')
    # g6 praise: Golu laughs, bounces in his seat
    card("wWell", CUE["g6"], END("g6") + .2); happy(CUE["g6"], END("g6") + .2)
    tl(f'tl.fromTo("#gsq",{{scaleY:1}},{{scaleY:.93,scaleX:1.04,svgOrigin:"0 0",duration:.13,yoyo:true,repeat:3,immediateRender:false}},{f(CUE["g6"])});')
    garm("L", 70, CUE["g6"], .2); garm("R", -70, CUE["g6"] + .06, .2); garm("L", 0, END("g6") + .1, .3, "power2.inOut"); garm("R", 0, END("g6") + .16, .3, "power2.inOut")
    # ===== RECAP: 3 pills on "बैठो… धीरे-धीरे… पानी"
    onr = [CUE["g7"] + o for o in T["ON"]["g7p"]]
    pills(onr[0] - .05, END("k4") - .1, onr)
    tl(f'tl.fromTo("#gsq",{{scaleY:1}},{{scaleY:.94,svgOrigin:"0 0",duration:.15,yoyo:true,repeat:1,immediateRender:false}},{f(onr[0])});')
    tl(f'tl.fromTo("#bsiti",{{y:0}},{{y:10,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{f(onr[0]+.05)});')
    garm("R", -50, onr[1], .2); tl(f'tl.to("#g-armR",{{rotation:-40,svgOrigin:"128 -226",duration:.2,yoyo:true,repeat:1}},{f(onr[1]+.2)});'); garm("R", 0, onr[2], .25, "power2.inOut")
    happy(onr[2], onr[2] + .7)
    pill_hl(onsets("k4", 3) if "k4" in T["ON"] else [CUE["k4"] + .1, CUE["k4"] + .9, CUE["k4"] + 1.6])
    # winter line: a little shiver + glint
    card("wWinter", CUE["g8"] + .12, END("k5") + .15)
    tl(f'tl.fromTo("#rgolu",{{x:-4}},{{x:4,duration:.06,yoyo:true,repeat:9,immediateRender:false}},{f(CUE["g8"]+.1)}); tl.to("#rgolu",{{x:0,duration:.05}},{f(CUE["g8"]+.7)});')
    garm("L", -30, CUE["g8"] + .1, .2); garm("R", 30, CUE["g8"] + .1, .2); garm("L", 0, CUE["g8"] + .8, .25, "power2.inOut"); garm("R", 0, CUE["g8"] + .8, .25, "power2.inOut")
    look(0, CUE["g8"], 6); blook(-10, CUE["g8"], 0)
    # viewer question + pause
    card("wYou", CUE["g9"], CUE["g10"] - .05); look(0, CUE["g9"], 8)
    tl(f'tl.fromTo("#rgolu",{{scale:1}},{{scale:1.05,svgOrigin:"0 0",duration:.3,ease:"power2.out",immediateRender:false}},{f(CUE["g9"])}); tl.to("#rgolu",{{scale:1,svgOrigin:"0 0",duration:.3,ease:"power2.inOut"}},{f(CUE["g10"]-.1)});')
    trunk(-40, T["pause"], .3, "sine.inOut"); trunk(-30, CUE["g10"], .3, "sine.inOut")
    # Bunny gets up and puts her glass back; both glasses refill (sparkle) for the loop
    tl(f'tl.to("#bsit",{{attr:{{transform:"translate(0,0) scale(1,1)"}},duration:.25,ease:"power2.out"}},{f(T["pause"])});')
    gmove("#gA", T["pause"] + .1, (BHOLD[0], BHOLD[1] + 46 * BS), GA0, 0, 0, GBS, GSC, .5, mid=(820, 1460))
    barm("L", 0, T["pause"] + .2, .25, "power2.inOut"); barm("R", 0, T["pause"] + .2, .25, "power2.inOut")
    # bye
    by = CUE["g10"]
    word_in("wBye", by); word_out("wBye", DUR - .62)
    happy(by + .05, END("k6")); garm("R", -85, by + .1, .2); tl(f'tl.to("#g-armR",{{rotation:-65,svgOrigin:"128 -226",duration:.16,yoyo:true,repeat:5}},{f(by+.3)});')
    garm("R", 0, by + 1.4, .25, "power2.inOut")
    barm("R", -120, by + .15, .2); tl(f'tl.to("#b-armR",{{rotation:-100,svgOrigin:"60 -148",duration:.15,yoyo:true,repeat:3}},{f(by+.35)});'); barm("R", 0, by + 1.1, .3, "power2.inOut")
    bhappy(CUE["k6"], END("k6"))
    rf = DUR - 1.0
    water("wA", rf, True, .3); water("wB", rf, True, .3); sparkle_at(2, rf); sparkle_at(3, rf + .05)
    lp = DUR - .5
    trunk(-46, lp, .4, "power2.inOut"); look(8, lp, -6); blook(-12, lp, 4); mlook(4, lp, 4)
    tl(f'tl.set("#g-drop",{{opacity:1,y:0}},{f(DUR-.35)}); tl.set("#g-worry",{{opacity:1}},{f(DUR-.35)}); tl.set("#g-brow",{{opacity:0}},{f(DUR-.35)});')
    word_in("wThirst", DUR - .55)
    t = 3.4
    while t < DUR - 1:
        tl(f'tl.to("#gwrap .pup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t)});')
        tl(f'tl.to(".mpup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t+1.9)});')
        tl(f'tl.to(".bpup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t+1.3)});')
        t += 3.2
    for k in range(int(DUR / 3)):
        t = 2.6 + k * 3.0
        if t > DUR - 1.5: break
        if t < 2.3: continue
        tl(f'tl.fromTo("#g-ear",{{rotation:0}},{{rotation:-8,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{t:.2f}); tl.fromTo("#g-ear2",{{rotation:0}},{{rotation:8,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{t+.12:.2f});')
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
    tl('tl.set("#g-mouth",{opacity:1,scaleY:.6,svgOrigin:"-62 -314"},0); tl.set("#g-rest",{opacity:0},0);')
    lipsync(lips["golu"], "#g-mouth", "#g-rest", "-62 -314", [0, .5, .8, 1.1])
    tl(f'tl.set("#g-mouth",{{opacity:1,scaleY:.6,svgOrigin:"-62 -314"}},{f(DUR-.35)}); tl.set("#g-rest",{{opacity:0}},{f(DUR-.35)});')
    lipsync(lips["bunny"], "#b-mouth", "#b-rest", "0 -204", [0, .55, .8, 1.05])

exec(open(f"{HERE}/helpers_part.py").read())
def look(x, t, y=0):
    x = max(-13, min(13, x)); y = max(-16, min(11, y)); tl(f'tl.to("#gwrap .pup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def blook(x, t, y=0):
    x = max(-12, min(12, x)); y = max(-8, min(8, y)); tl(f'tl.to(".bpup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def mlook(x, t, y=0):
    x = max(-5, min(5, x)); y = max(-5, min(5, y)); tl(f'tl.to(".mpup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def ears_b(t):
    tl(f'tl.fromTo("#b-earL",{{rotation:0}},{{rotation:-14,duration:.1,yoyo:true,repeat:1,immediateRender:false}},{f(t)}); tl.fromTo("#b-earR",{{rotation:0}},{{rotation:12,duration:.1,yoyo:true,repeat:1,immediateRender:false}},{f(t+.05)});')
def bsurp(t0, t1):
    tl(f'tl.to(".bpup",{{scale:1.15,transformOrigin:"50% 50%",duration:.1}},{f(t0)}); tl.to(".bpup",{{scale:1,transformOrigin:"50% 50%",duration:.2}},{f(t1)});')

def html():
    build()
    mithu = f'<g filter="url(#f3d)"><g transform="translate({MI[0]},{MI[1]}) scale({MS})"><g id="mbob"><g id="mbody">{MITHU}</g></g></g></g>'
    golu = (f'<ellipse cx="{GX}" cy="{GY+58}" rx="150" ry="20" fill="#6e6aa0" opacity=".25"/>{seat(GX, GY - 84, 290)}'
            f'<g id="pgolu" transform="translate({GX},{GY}) scale({GS})"><g id="rgolu"><g id="lean"><g id="gsq"><g id="gwrap" filter="url(#f3d)">{GOLU}</g></g></g></g></g>')
    bunny = (f'<g id="pbunny" transform="translate({BUN[0]},{BUN[1]}) scale({BS})"><g id="dbunny"><g id="rbunny"><g id="bsit" transform="translate(0,0) scale(1,1)"><g id="bsiti">'
             f'<g filter="url(#f3d)">{BUNNY}</g></g></g></g></g></g>')
    zoomS = ('<g id="zoomS" opacity="0">' + "".join(f'<path d="M{BUN[0]-30},{BUN[1]-130+i*34} L{GA0[0]-10},{GA0[1]-90+i*24}" stroke="#ffffff" stroke-width="12" stroke-linecap="round" opacity="{.9-i*.2:.1f}"/>' for i in range(3)) + '</g>')
    gA = f'<g id="gA" transform="{tfr(*GA0, 0, GSC)}">{glass_svg("wA")}</g>'
    gB = f'<g id="gB" transform="{tfr(*GB0, 0, GSC)}">{glass_svg("wB")}</g>'
    svg = f'''<svg id="world" viewBox="0 0 1080 1920" width="1080" height="1920" xmlns="http://www.w3.org/2000/svg">
<defs>{defs}<filter id="fblurH" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="6"/></filter></defs>
<g transform="translate({-X0*Z:.1f},{-Y0*Z:.1f}) scale({Z})">
{courtyard()}
{mithu}
{stand()}{matka()}{stream()}
{golu}
{pidha(BUN[0], BUN[1] + 6, 160)}
{zoomS}
{bunny}
{gA}{gB}
{sparkle("sp0", *HAT, .9)}{sparkle("sp1", GA0[0], GA0[1] - 60, .8)}{sparkle("sp2", GA0[0], GA0[1] - 70, .7)}{sparkle("sp3", GB0[0], GB0[1] - 70, .7)}
</g>
</svg>'''
    css = """
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-latin-800-normal.woff2) format("woff2");font-weight:800}
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-devanagari-800-normal.woff2) format("woff2");font-weight:800;unicode-range:U+0900-097F,U+1CD0-1CF9,U+200C-200D,U+20A8,U+20B9,U+25CC,U+A830-A839,U+A8E0-A8FF}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#cfe6f8}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Baloo2,sans-serif}
#cam{position:absolute;inset:0}
#punch{position:absolute;inset:0;transform-origin:50% 60%}
#world{position:absolute;inset:0}
#ovl{position:absolute;inset:0}
.word{position:absolute;left:60px;width:860px;top:384px;text-align:center;line-height:1.08;white-space:nowrap}
.word .card{display:inline-block;background:rgba(255,246,232,.88);border-radius:48px;padding:8px 36px 14px}
.word .hi{font-size:112px;font-weight:800;-webkit-text-stroke:16px #fff;paint-order:stroke fill;text-shadow:0 10px 0 rgba(20,20,60,.22)}
.word .en{font-size:72px;font-weight:800;-webkit-text-stroke:14px #fff;paint-order:stroke fill;margin-top:4px;text-shadow:0 8px 0 rgba(20,20,60,.22)}
.badge{position:absolute;top:296px;left:60px;padding:10px 24px;border-radius:40px;background:rgba(255,255,255,.94);color:#00838f;font-size:34px;font-weight:800;box-shadow:0 6px 0 rgba(20,20,60,.2)}
.pills{position:absolute;left:60px;width:860px;top:400px;display:flex;justify-content:center;gap:14px}
.pill{width:270px;background:rgba(255,255,255,.95);border-radius:36px;padding:6px 4px 10px;text-align:center;box-shadow:0 6px 0 rgba(20,20,60,.2)}
.pill .ph{font-size:66px;font-weight:800;line-height:1.1}
.pill .pe{font-size:46px;font-weight:800;color:#1565c0;line-height:1.05}
.hic{position:absolute;padding:4px 22px 8px;border-radius:40px;background:#fff;color:#c2185b;font-size:54px;font-weight:800;box-shadow:0 6px 0 rgba(20,20,60,.2)}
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
print("ok", len(J), "DUR", DUR)
