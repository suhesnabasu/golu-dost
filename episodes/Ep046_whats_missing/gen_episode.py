"""Golu & Dost Ep 46 — गोलू की पहेली #10: क्या गायब है? | What's Missing? (memory riddle).
NEW SET: Golu's home COURTYARD आँगन on a sunny winter afternoon. Patchwork rajai on the charpai (Ep28 art, scale 1.8) with 4 winter things:
red cap, yellow mitten, blue muffler, green sock. Round 1: eyes closed -> the cap is gone -> it is on Mithu's head (hat #39) -> bowed back.
Round 2: Bunny asks "मेरी बारी?", waits for the nod, hides the mitten (zoom inside the dim), shows it, puts it back. Recap, viewer, bye, loop.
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
# Ep46: sweater only (no cap / socks / mittens — nothing on Golu competes with the items)
k = 'id="g-sweat" opacity="0"'; assert k in GOLU; GOLU = GOLU.replace(k, 'id="g-sweat"')
GOLU = GOLU.replace('class="sleeve" opacity="0"', 'class="sleeve"')
F3D = tsrc[tsrc.index('<filter id="f3d"'):tsrc.index('</filter>') + len('</filter>')]
MITHU = open(f"{HERE}/mithu_src.txt").read()
BUNNY = open(f"{HERE}/bunny_v2.svg.txt").read()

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
    # NEW item gradients (saturated primaries, one per item)
    rg("gItCap", [(0, "#ff9e94"), (.5, "#e8453c"), (1, "#b42a22")], "36%", "28%", "80%"),
    rg("gItMit", [(0, "#fff3a8"), (.5, "#ffc531"), (1, "#e0950c")], "36%", "28%", "80%"),
    rg("gItMuf", [(0, "#9cc8ff"), (.5, "#3d8beb"), (1, "#1f5fb8")], "36%", "28%", "80%"),
    rg("gItSock", [(0, "#a6f0b2"), (.5, "#4cc36b"), (1, "#278a45")], "36%", "28%", "80%"),
    rg("gPlant", [(0, "#9be08a"), (.6, "#4fb05a"), (1, "#2c7a3a")], "40%", "30%", "80%"),
    lg("gSkyD", [(0, "#8fc8f2"), (.55, "#cfe6f8"), (1, "#fff1d8")]),
    lg("gWallC", [(0, "#fff3de"), (1, "#f4d7ae")]),
    lg("gEave", [(0, "#e2735a"), (1, "#a8443a")]),
    lg("gFloor", [(0, "#f6dcb4"), (1, "#e0b483")]),
    lg("gDoor", [(0, "#5aa6e8"), (1, "#2f6fb8")]),
    lg("gWood", [(0, "#d99a5b"), (1, "#a8693a")]),
    lg("gRope", [(0, "#f3dcae"), (1, "#d8b77a")]),
    lg("gWinC", [(0, "#cfe9ff"), (1, "#9fcff3")]),
    lg("gPot", [(0, "#c98a5e"), (1, "#8a5a36")]),
])

# ---------------- layout (screen coords, no world zoom) ----------------
GX, GY, GS = 430, 1520, .8
CPX, CPY, CPS = 530, 1545, 1.9                 # charpai origin (rope frame top), scale
TOPY = CPY - 44 * CPS + 4                      # quilt top surface (items stand here)
ITX = [362, 474, 586, 698]
ITS = 1.08
BUN = (840, 1636); BS = .52
MI = (150, 1120); MS = .7
HAT = (MI[0] + 16 * MS, MI[1] - 250 * MS)       # world centre of Mithu's hat
Z, X0, Y0 = 1.2, 90, 340
def SC(x, y): return ((x - X0) * Z, (y - Y0) * Z)
TRUNK_PIV = (0, -352)
ITEM_NAMES = [("टोपी", "Cap", "#d32f2f"), ("दस्ताना", "Mitten", "#c77800"), ("मफ़लर", "Muffler", "#1565c0"), ("मोज़ा", "Sock", "#2e7d32")]

# ---------------- item art (local origin = bottom centre, ~95 px) ----------------
def cap_svg():
    return ('<path d="M-46,-8 C-52,-82 52,-82 46,-8Z" fill="url(#gItCap)"/>'
            '<path d="M-30,-40 Q0,-56 30,-40" stroke="#ffb0a8" stroke-width="5" fill="none" stroke-linecap="round" opacity=".7"/>'
            '<path d="M-22,-58 Q0,-68 22,-58" stroke="#ffb0a8" stroke-width="4" fill="none" stroke-linecap="round" opacity=".6"/>'
            '<rect x="-50" y="-24" width="100" height="24" rx="11" fill="url(#gCuff)"/>'
            + "".join(f'<path d="M{x},-20 v16" stroke="#e7d2b8" stroke-width="4" stroke-linecap="round"/>' for x in range(-40, 44, 12)) +
            '<circle cx="0" cy="-80" r="15" fill="url(#gPom)"/><circle cx="-5" cy="-85" r="5" fill="#fff" opacity=".7"/>'
            '<ellipse cx="-22" cy="-56" rx="10" ry="6" fill="#fff" opacity=".35" transform="rotate(-30 -22 -56)"/>')
def mitten_svg():
    return ('<ellipse cx="-30" cy="-56" rx="13" ry="22" fill="url(#gItMit)" transform="rotate(-38 -30 -56)" stroke="#e0950c" stroke-width="3"/>'
            '<path d="M-24,-26 C-30,-70 -22,-100 8,-100 C38,-100 42,-70 36,-26Z" fill="url(#gItMit)" stroke="#e0950c" stroke-width="3"/>'
            '<path d="M-8,-82 q14,-10 30,0" stroke="#fff8d0" stroke-width="4" fill="none" stroke-linecap="round" opacity=".7"/>'
            '<ellipse cx="-4" cy="-76" rx="8" ry="14" fill="#fff8d0" opacity=".5"/>'
            '<rect x="-30" y="-30" width="72" height="30" rx="12" fill="url(#gCuff)"/>'
            + "".join(f'<path d="M{x},-26 v22" stroke="#e7d2b8" stroke-width="4" stroke-linecap="round"/>' for x in range(-20, 36, 10)))
def muffler_svg():
    fr = "".join(f'<path d="M{x},-2 l{(x%3)-1},16" stroke="#3d8beb" stroke-width="5" stroke-linecap="round"/>' for x in range(16, 52, 8))
    return (f'<rect x="-50" y="-22" width="100" height="22" rx="10" fill="url(#gItMuf)"/>'
            '<rect x="-46" y="-44" width="92" height="22" rx="10" fill="url(#gItMuf)"/>'
            '<rect x="-42" y="-66" width="84" height="22" rx="10" fill="url(#gItMuf)"/>'
            '<path d="M-44,-11 h88 M-40,-33 h80 M-36,-55 h72" stroke="#ffffff" stroke-width="5" stroke-dasharray="10 8" opacity=".8"/>'
            f'<path d="M14,-4 L50,-4 L50,6 L14,6Z" fill="url(#gItMuf)"/>{fr}'
            '<ellipse cx="-20" cy="-60" rx="14" ry="5" fill="#fff" opacity=".4"/>')
def sock_svg():
    return ('<path d="M-30,-96 h40 v54 q0,14 14,16 h20 q22,2 22,22 q0,20 -22,20 h-58 q-18,0 -18,-18 Z" fill="url(#gItSock)"/>'
            '<rect x="-34" y="-104" width="48" height="22" rx="9" fill="#ffffff"/>'
            '<path d="M-30,-98 v14 M-20,-98 v14 M-10,-98 v14 M0,-98 v14" stroke="#cfe8d4" stroke-width="3"/>'
            '<path d="M48,-24 q18,4 18,20 q0,16 -16,20 q-6,-20 -2,-40Z" fill="#ffffff"/>'
            '<path d="M-30,-14 q0,14 16,14 h12 q-6,-14 2,-28 h-30Z" fill="#ffffff"/>'
            '<path d="M-30,-70 h40" stroke="#2e9a55" stroke-width="5" stroke-dasharray="6 6" opacity=".6"/>'
            '<ellipse cx="-18" cy="-60" rx="6" ry="14" fill="#fff" opacity=".35"/>')
ITEMS = [cap_svg, mitten_svg, muffler_svg, sock_svg]

def items():
    out = ""
    for k, fn in enumerate(ITEMS):
        x = ITX[k]
        ghost = (f'<g id="gh{k}" opacity="0"><rect x="-54" y="-104" width="108" height="104" rx="22" fill="#ffffff" fill-opacity=".18" stroke="#ffffff" stroke-width="6" stroke-dasharray="14 10"/>'
                 f'<g transform="translate(0,-52)"><circle r="34" fill="#7b4fc9"/><text x="0" y="21" text-anchor="middle" font-family="Baloo2" font-weight="800" font-size="58" fill="#fff">?</text></g></g>')
        out += (f'<g transform="translate({x},{TOPY:.0f}) scale({ITS})"><ellipse cx="0" cy="0" rx="46" ry="7" fill="#6e6aa0" opacity=".25"/>'
                f'<g id="itb{k}" transform="translate(0,0) scale(1,1)"><g id="itv{k}" filter="url(#f3d)">{fn()}</g></g>{ghost}</g>')
    return out

# ---------------- set: Golu's courtyard ----------------
def courtyard():
    sun_rays = "".join(f'<path d="M0,-96 L10,-122 L-10,-122Z" fill="#fff0b8" transform="rotate({a})"/>' for a in range(0, 360, 30))
    sun = (f'<g transform="translate(820,880) scale(.45)"><circle r="220" fill="url(#gGlowS)"/><g id="sunr">{sun_rays}</g><circle r="86" fill="url(#gSunG)"/>'
           '<path d="M-30,-8 q10,-10 20,0 M12,-8 q10,-10 20,0" stroke="#b5651d" stroke-width="7" fill="none" stroke-linecap="round"/>'
           '<path d="M-20,20 q20,18 40,0" stroke="#b5651d" stroke-width="7" fill="none" stroke-linecap="round"/>'
           '<ellipse cx="-46" cy="14" rx="12" ry="7" fill="#ff9a7a" opacity=".6"/><ellipse cx="46" cy="14" rx="12" ry="7" fill="#ff9a7a" opacity=".6"/></g>')
    far = ('<g filter="url(#fblurH)"><ellipse cx="220" cy="1040" rx="520" ry="120" fill="url(#gHillA)"/><ellipse cx="900" cy="1050" rx="480" ry="130" fill="url(#gHillA)"/>'
           '<circle cx="840" cy="930" r="90" fill="url(#gTree)"/><circle cx="930" cy="960" r="70" fill="url(#gTree)"/><circle cx="760" cy="975" r="60" fill="url(#gTree)"/></g>')
    # back wall of the house with a tiled eave, window, blue door, rangoli at the door
    wall = ('<rect x="0" y="1010" width="1080" height="440" fill="url(#gWallC)"/>'
            '<rect x="0" y="1010" width="1080" height="20" fill="#e9c79a" opacity=".6"/>'
            '<path d="M-20,1022 L1100,1022 L1100,980 Q540,968 -20,980Z" fill="url(#gEave)"/>'
            + "".join(f'<path d="M{x},984 q20,-12 40,0" stroke="#c7563f" stroke-width="5" fill="none"/>' for x in range(-10, 1100, 40)) +
            '<path d="M-20,1020 L1100,1020" stroke="#ffe2c0" stroke-width="5" opacity=".7"/>'
            # window (between Golu and the charpai)
            '<rect x="372" y="1110" width="150" height="150" rx="18" fill="#8a5a30"/><rect x="384" y="1122" width="126" height="126" rx="12" fill="url(#gWinC)"/>'
            '<path d="M447,1122 V1248" stroke="#8a5a30" stroke-width="8"/>'
            '<path d="M396,1236 L430,1140 M416,1240 L446,1160" stroke="#fff" stroke-width="7" stroke-linecap="round" opacity=".55"/>'
            '<rect x="352" y="1104" width="22" height="162" rx="8" fill="#3f8ef0"/><rect x="520" y="1104" width="22" height="162" rx="8" fill="#3f8ef0"/>'
            # door behind Bunny
            '<rect x="812" y="1120" width="176" height="330" rx="70" fill="#9a6a3a"/><rect x="826" y="1136" width="148" height="314" rx="60" fill="url(#gDoor)"/>'
            '<path d="M900,1140 V1450" stroke="#2a5fa0" stroke-width="6"/><circle cx="885" cy="1300" r="8" fill="#ffd24a"/><circle cx="915" cy="1300" r="8" fill="#ffd24a"/>'
            '<path d="M826,1200 h148 M826,1380 h148" stroke="#7fb8ef" stroke-width="5" opacity=".6"/>'
            # toran over the door (green mango leaves + marigold dots)
            + "".join(f'<path d="M{x},1122 q-9,22 0,40 q9,-18 0,-40Z" fill="#4cb35a"/><circle cx="{x}" cy="1118" r="8" fill="#ff9a1a"/>' for x in range(822, 990, 24)) +
            '<rect x="0" y="1440" width="1080" height="16" fill="#d9b07e"/>')
    floor = ('<rect x="0" y="1450" width="1080" height="560" fill="url(#gFloor)"/>'
             + "".join(f'<path d="M{540 + (x-540)*0.55:.0f},1456 L{x},2000" stroke="#d6a876" stroke-width="3" opacity=".55"/>' for x in range(-600, 1700, 180)) +
             "".join(f'<path d="M0,{y} H1080" stroke="#d6a876" stroke-width="3" opacity=".5"/>' for y in (1520, 1620, 1760, 1950)) +
             '<ellipse cx="560" cy="1560" rx="560" ry="40" fill="#fff6dc" opacity=".25"/>')
    # clothes-pole (Mithu's perch) + clothesline to a hook on the wall with a shawl and a small towel
    pole = ('<ellipse cx="150" cy="1468" rx="40" ry="10" fill="#6e6aa0" opacity=".25"/><rect x="140" y="1126" width="20" height="342" rx="8" fill="url(#gWood)"/>'
            '<rect x="120" y="1122" width="60" height="16" rx="8" fill="#a8693a"/><rect x="138" y="1440" width="24" height="30" rx="6" fill="#8a5a30"/>')
    line = ('<path d="M172,1132 Q460,1150 790,1070" stroke="#f3e6cc" stroke-width="4" fill="none"/><circle cx="790" cy="1070" r="7" fill="#8a5a30"/>'
            '<g id="shawl"><path d="M560,1118 l84,-12 l10,96 q-48,12 -96,6Z" fill="#c38ad9"/><path d="M566,1170 l86,-8" stroke="#f3dcff" stroke-width="5" stroke-dasharray="8 8"/>'
            + "".join(f'<path d="M{562+i*12},{1215-i*1.2:.0f} l0,12" stroke="#c38ad9" stroke-width="4" stroke-linecap="round"/>' for i in range(8)) +
            '<rect x="568" y="1110" width="8" height="18" rx="3" fill="#ff8a3c"/><rect x="632" y="1102" width="8" height="18" rx="3" fill="#ff8a3c"/></g>'
            '<g id="towel"><path d="M690,1094 l56,-8 l6,64 l-58,8Z" fill="#ffd9e6"/><path d="M694,1140 l56,-8" stroke="#ff8fb2" stroke-width="6"/>'
            '<rect x="698" y="1088" width="8" height="16" rx="3" fill="#4cc3c0"/></g>')
    plant = ('<g transform="translate(80,1450)"><ellipse cx="0" cy="8" rx="44" ry="9" fill="#6e6aa0" opacity=".22"/><path d="M-34,-44 L34,-44 L26,6 L-26,6Z" fill="url(#gPot)"/>'
             '<rect x="-38" y="-52" width="76" height="14" rx="6" fill="#b07a52"/>'
             '<g id="tulsi"><ellipse cx="0" cy="-92" rx="34" ry="42" fill="url(#gPlant)"/><ellipse cx="-22" cy="-70" rx="20" ry="18" fill="url(#gPlant)"/><ellipse cx="22" cy="-72" rx="20" ry="18" fill="url(#gPlant)"/>'
             '<circle cx="-8" cy="-120" r="5" fill="#b06ad0"/><circle cx="10" cy="-112" r="4" fill="#b06ad0"/></g></g>')
    shadows = '<path d="M0,1640 L1080,1580 L1080,1660 L0,1720Z" fill="#a9a3d6" opacity=".0"/>'
    motes = "".join(f'<circle cx="{(i*173+40)%1080}" cy="{700 + (i*311)%700}" r="{3+(i%3)}" fill="#fff8e0" opacity=".55"/>' for i in range(20))
    return f'<rect y="-10" width="1080" height="1100" fill="url(#gSkyD)"/>{sun}{cloud("cl0", 200, 820, .7)}{cloud("cl1", 620, 720, .5)}{far}{wall}{floor}{plant}{pole}{line}{shadows}<g id="motes">{motes}</g>'

def charpai():
    W = 240
    legs = "".join(f'<rect x="{x-9}" y="-6" width="18" height="86" rx="7" fill="url(#gWood)"/><ellipse cx="{x}" cy="82" rx="16" ry="5" fill="#6e6aa0" opacity=".3"/>' for x in (-W/2 + 12, W/2 - 12))
    frame = (f'<rect x="{-W/2}" y="-8" width="{W}" height="20" rx="9" fill="url(#gWood)"/>'
             + "".join(f'<path d="M{x},-2 l12,10" stroke="url(#gRope)" stroke-width="4"/>' for x in range(int(-W/2 + 14), int(W/2 - 14), 16)))
    cols = ["#f4b6a8", "#cfe6b8", "#f7dfa0", "#d9cdf0", "#ffd0b0", "#bfe0f5"]     # muted patchwork so the items pop
    patches = ""
    for i in range(6):
        x = -W/2 - 6 + i * (W + 12) / 6
        patches += f'<rect x="{x:.0f}" y="-34" width="{(W+12)/6+1:.0f}" height="30" fill="{cols[i]}"/>'
        patches += f'<rect x="{x:.0f}" y="-4" width="{(W+12)/6+1:.0f}" height="38" fill="{cols[(i+3)%6]}"/>'
        patches += f'<path d="M{x+8:.0f},-26 h{(W+12)/6-16:.0f}" stroke="#fff" stroke-width="3" stroke-dasharray="4 6" opacity=".8"/>'
    quilt = (f'<clipPath id="qclip"><path d="M{-W/2-8},-30 Q{-W/2-10},-44 {-W/2+20},-44 L{W/2-20},-44 Q{W/2+10},-44 {W/2+8},-30 L{W/2+12},28 Q{W/2+4},40 {W/2-12},36 L{-W/2+12},36 Q{-W/2-4},40 {-W/2-12},28Z"/></clipPath>'
             f'<g clip-path="url(#qclip)">{patches}</g>'
             f'<path d="M{-W/2+20},-40 Q0,-52 {W/2-20},-40" stroke="#fff" stroke-width="6" fill="none" opacity=".5" stroke-linecap="round"/>')
    return (f'<g transform="translate({CPX},{CPY}) scale({CPS})"><ellipse cx="0" cy="86" rx="{W/2+30}" ry="12" fill="#6e6aa0" opacity=".22"/>{legs}{frame}'
            f'<g id="qsq" transform="translate(0,0) scale(1,1)"><g>{quilt}</g></g></g>')

def stool():
    x, y = BUN
    return (f'<g><ellipse cx="{x}" cy="{y+60}" rx="92" ry="12" fill="#6e6aa0" opacity=".25"/>'
            f'<rect x="{x-64}" y="{y+8}" width="16" height="50" rx="6" fill="#8a5a30"/><rect x="{x+48}" y="{y+8}" width="16" height="50" rx="6" fill="#8a5a30"/>'
            f'<rect x="{x-80}" y="{y-6}" width="160" height="24" rx="10" fill="url(#gWood)"/><path d="M{x-66},{y+2} h132" stroke="#f0c088" stroke-width="4" opacity=".7"/></g>')

WORDS = [
    ("wTitle", ["क्या गायब है?"], ["What's missing?"], "#6a1fc2"),
    ("wEyes", ["आँखें बंद!"], ["Eyes closed!"], "#3949ab"),
    ("wEyes2", ["आँखें बंद!"], ["Eyes closed!"], "#3949ab"),
    ("wYou", ["तुम बताओ!"], ["You tell!"], "#c2185b"),
    ("wYou2", ["तुम बताओ!"], ["You tell!"], "#c2185b"),
    ("wCap", ["टोपी गायब!"], ["The cap is missing!"], "#d32f2f"),
    ("wMyCap", ["मेरी टोपी!"], ["My cap!"], "#2e7d32"),
    ("wMiss", ["गायब"], ["Missing"], "#6a1fc2"),
    ("wTurn", ["मेरी बारी?"], ["My turn?"], "#00838f"),
    ("wMit", ["दस्ताना गायब!"], ["The mitten is missing!"], "#c77800"),
    ("wWell", ["शाबाश!"], ["Well done!"], "#2e7d32"),
    ("wMiss2", ["गायब"], ["Missing"], "#6a1fc2"),
    ("wHome", ["घर पर भी खेलो!"], ["Play at home!"], "#c2185b"),
    ("wBye", ["कल फिर मिलेंगे!"], ["See you tomorrow!"], "#6a1fc2"),
]
EYES_SVG = ('<svg width="150" height="60" viewBox="0 0 150 60" style="display:block;margin:-18px auto 18px">'
            '<path d="M10,22 Q38,48 66,22 M84,22 Q112,48 140,22" stroke="#3949ab" stroke-width="9" fill="none" stroke-linecap="round"/>'
            '<path d="M20,34 l-8,12 M38,41 v14 M56,34 l8,12 M94,34 l-8,12 M112,41 v14 M130,34 l8,12" stroke="#3949ab" stroke-width="6" stroke-linecap="round"/></svg>')
def overlays():
    w = '<div class="badge">गोलू की पहेली #10 · Golu\'s Riddles</div>'
    for i, his, ens, hc in WORDS:
        icon = EYES_SVG if i.startswith("wEyes") else ""
        w += (f'<div class="word" id="{i}"><div class="card">{icon}' + "".join(f'<div class="hi" style="color:{hc}">{h}</div>' for h in his)
              + "".join(f'<div class="en" style="color:#1565c0">{e}</div>' for e in ens) + '</div></div>')
    # count pops "1 एक · 2 दो · 3 तीन" under the eyes card (two sets: round 1 / round 2)
    for r in (1, 2):
        w += f'<div class="nums" id="nums{r}">' + "".join(f'<div class="num" id="n{r}{k}"><b>{k}</b> {h}</div>' for k, h in ((1, "एक"), (2, "दो"), (3, "तीन"))) + '</div>'
    w += '<div class="pills" id="pills">' + "".join(f'<div class="pill" id="pl{k}"><div class="ph" style="color:{c}">{h}</div><div class="pe">{e}</div></div>' for k, (h, e, c) in enumerate(ITEM_NAMES)) + '</div>'
    return w

# Mithu's hat #39 = the red cap (Mithu-local, upright on his crown)
HATG = f'<g id="m-hat"><g transform="translate(16,-238) rotate(-8) scale(1.25)">{cap_svg()}</g></g>'
MITHU = MITHU.replace('<g id="m-beak">', HATG + '<g id="m-beak">', 1)
assert MITHU.count('id="m-hat"') == 1
# Bunny: paper crown (Ep33), sad/smile wrapper, mitten in her right paw (hidden until the reveal)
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
ARMR_B = '<g id="b-armR"><ellipse cx="66" cy="-112" rx="20" ry="40" fill="url(#gBun)" transform="rotate(-24 66 -112)"/></g>'
assert ARMR_B in BUNNY
BMIT_L = (84, -60)   # paw end, arm-local
BUNNY = BUNNY.replace(ARMR_B, ARMR_B[:-4] + f'<g id="bmit" opacity="0" transform="translate({BMIT_L[0]},{BMIT_L[1]}) rotate(108) scale(1.8)"><g transform="translate(0,45)">{mitten_svg()}</g></g></g>', 1)

def _paw():
    a = math.radians(-108); px, py = BMIT_L[0] - 60, BMIT_L[1] + 148
    x = 60 + px * math.cos(a) - py * math.sin(a); y = -148 + px * math.sin(a) + py * math.cos(a)
    return (BUN[0] + x * BS, BUN[1] + y * BS)
PAW = _paw()
def mtalk(lid): mithu_talk(CUE[lid], D[lid])
def bounce_item(k, t, h=34):
    tl(f'tl.fromTo("#itb{k}",{{attr:{{transform:"translate(0,0) scale(1,1)"}}}},{{attr:{{transform:"translate(0,{-h}) scale(.94,1.1)"}},duration:.14,ease:"power2.out",immediateRender:false}},{f(t)});')
    tl(f'tl.to("#itb{k}",{{attr:{{transform:"translate(0,0) scale(1.12,.86)"}},duration:.12,ease:"power2.in"}},{f(t+.14)});')
    tl(f'tl.to("#itb{k}",{{attr:{{transform:"translate(0,0) scale(1,1)"}},duration:.22,ease:"back.out(2.5)"}},{f(t+.26)});')
def item_hide(k, t, d=.25): tl(f'tl.to("#itv{k}",{{opacity:0,duration:{d}}},{f(t)});')
def item_show(k, t, d=.01): tl(f'tl.to("#itv{k}",{{opacity:1,duration:{d}}},{f(t)});')
def ghost(k, t0, t1):
    tl(f'tl.fromTo("#gh{k}",{{opacity:0}},{{opacity:1,duration:.25,immediateRender:false}},{f(t0)}); tl.to("#gh{k}",{{opacity:0,duration:.2}},{f(t1)});')
def dim(t0, t1):
    tl(f'tl.fromTo("#dim",{{opacity:0}},{{opacity:.9,duration:.35,ease:"power2.inOut",immediateRender:false}},{f(t0)}); tl.to("#dim",{{opacity:0,duration:.3,ease:"power2.out"}},{f(t1)});')
def nums(r, ts, t_out):
    tl(f'tl.set("#nums{r}",{{opacity:1}},{f(ts[0]-.05)}); tl.to("#nums{r}",{{opacity:0,duration:.2}},{f(t_out)});')
    for k, t in enumerate(ts, 1):
        tl(f'tl.fromTo("#n{r}{k}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2.2)",immediateRender:false}},{f(t)});')
def pills(t_in, t_out, ts):
    tl(f'tl.set("#pills",{{opacity:1}},{f(t_in)}); tl.to("#pills",{{opacity:0,duration:.2}},{f(t_out)});')
    for k, t in enumerate(ts):
        tl(f'tl.fromTo("#pl{k}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2)",immediateRender:false}},{f(t)});')
def pill_hl(ts):
    for k, t in enumerate(ts):
        tl(f'tl.fromTo("#pl{k}",{{scale:1}},{{scale:1.15,duration:.14,yoyo:true,repeat:1,immediateRender:false}},{f(t)});')
def point_item(k, t, d=.25):
    """trunk points right/down at item k (more positive = further right)."""
    trunk([22, 30, 36, 40][k], t, d, "power2.out"); look([10, 14, 16, 18][k], t, 10)

def onsets(lid, n):
    on = T["ON"].get(lid)
    if on and len(on) >= n: return [CUE[lid] + o for o in on[:n]]
    return [CUE[lid] + D[lid] * (i + .3) / n for i in range(n)]

def build():
    tl('gsap.set(".word",{opacity:0,scale:.3}); gsap.set(".spk",{opacity:0}); gsap.set(".num,.pill",{opacity:0}); gsap.set(".nums,#pills",{opacity:0});')
    tl('gsap.set("#g-trunk",{svgOrigin:"0 -352",rotation:-30}); gsap.set("#g-ear",{svgOrigin:"-90 -380"}); gsap.set("#g-ear2",{svgOrigin:"90 -380"});')
    tl('gsap.set("#b-earL",{svgOrigin:"-40 -300"}); gsap.set("#b-earR",{svgOrigin:"44 -300"}); gsap.set("#cam",{transformOrigin:"0px 0px"});')
    tl('gsap.set("#m-hat",{opacity:0});')
    nb = int(DUR / BEAT)
    tl(f'tl.to("#g-body",{{scaleY:.955,scaleX:1.022,svgOrigin:"0 0",duration:{BEAT/2},yoyo:true,repeat:{nb*2-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#g-head",{{y:8,rotation:2,svgOrigin:"0 -240",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.1);')
    tl(f'tl.to("#m-wing",{{rotation:-6,svgOrigin:"-24 -140",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#mbob",{{y:-8,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.2);')
    tl(f'tl.to("#b-head",{{rotation:3,svgOrigin:"0 -150",duration:{BEAT},yoyo:true,repeat:{nb-3},ease:"sine.inOut"}},0.15);')
    tl(f'tl.to("#sunr",{{rotation:30,svgOrigin:"0 0",duration:{DUR},ease:"none"}},0);')
    tl(f'tl.fromTo("#shawl",{{skewX:-2}},{{skewX:2,transformOrigin:"50% 0%",duration:1.5,yoyo:true,repeat:{int(DUR/1.5)},ease:"sine.inOut"}},0);')
    tl(f'tl.fromTo("#towel",{{skewX:2}},{{skewX:-2,transformOrigin:"50% 0%",duration:1.2,yoyo:true,repeat:{int(DUR/1.2)},ease:"sine.inOut"}},0.3);')
    for i, d in enumerate([40, -30]): tl(f'tl.fromTo("#cl{i}",{{x:0}},{{x:{d},duration:{DUR},ease:"none"}},0);')
    tl(f'tl.fromTo("#motes",{{y:0}},{{y:-40,duration:{DUR},ease:"none"}},0);')
    for k in range(int(DUR / 3)):
        t = 2.6 + k * 3.0
        if t > DUR - 1.5: break
        tl(f'tl.fromTo("#g-ear",{{rotation:0}},{{rotation:-8,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{t:.2f}); tl.fromTo("#g-ear2",{{rotation:0}},{{rotation:8,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{t+.12:.2f});')

    # ===== HOOK: frame 1 = trunk up over the charpai, card "क्या गायब है?"; ठक! tap -> quilt squash -> items hop
    tl('tl.set("#g-trunk",{rotation:-46,svgOrigin:"0 -352"},0); tl.set("#gwrap .pup",{x:14,y:10},0); tl.set(".bpup",{x:-12,y:6},0); tl.set(".mpup",{x:4,y:4},0);')
    tl('tl.set("#wTitle",{opacity:1,scale:.92},0); tl.to("#wTitle",{scale:1,duration:.3,ease:"back.out(3)"},0.02);')
    tp = T["tap"]
    trunk(34, tp, .14, "power3.in")
    tl(f'tl.fromTo("#qsq",{{attr:{{transform:"translate(0,0) scale(1,1)"}}}},{{attr:{{transform:"translate(0,4) scale(1.03,.8)"}},duration:.08,ease:"power2.out",immediateRender:false}},{f(tp+.12)}); tl.to("#qsq",{{attr:{{transform:"translate(0,0) scale(1,1)"}},duration:.35,ease:"elastic.out(1,.4)"}},{f(tp+.2)});')
    tl(f'tl.fromTo("#gsq",{{scaleY:1}},{{scaleY:.95,scaleX:1.03,svgOrigin:"0 0",duration:.1,yoyo:true,repeat:1,immediateRender:false}},{f(tp+.1)});')
    for k in range(4): bounce_item(k, tp + .16 + k * .07, 42)
    trunk(-30, tp + .6, .35, "power2.inOut")
    happy(CUE["g1"] + .9, END("g1") - .1); g_hop(END("g1") - .3, 18)
    blook(-20, CUE["g1"] + 1.0, 4); mlook(5, CUE["g1"] + 1.0, 6)
    word_out("wTitle", CUE["g2"] + .4)
    # ===== NAME the four things (trunk points, item bounces, pill pops)
    on2 = [CUE["g2"] + o for o in T["ON"]["g2i"]]
    pills(on2[0] - .05, T["pillsout"], on2)
    for k, t in enumerate(on2): point_item(k, t - .12); bounce_item(k, t)
    on_k2 = onsets("k2", 4)
    for k, t in enumerate(on_k2): bounce_item(k, t, 26)
    pill_hl(on_k2)
    trunk(-30, END("k2"), .3, "power2.inOut"); look(0, END("k2"), 0)
    # ===== ROUND 1: eyes closed (arms up ±100, happy-closed eyes, dim + count) -> the cap vanishes
    e1 = CUE["g3"]; on3 = [CUE["g3"] + o for o in T["ON"]["g3n"]]
    garm("L", 100, e1, .25); garm("R", -100, e1 + .05, .25); happy(e1 + .2, END("g3") + .2)
    card("wEyes", e1, END("g3") + .25)
    dim(e1 + .25, CUE["g4"] + .05); nums(1, on3, END("g3") + .2)
    item_hide(0, on3[1], .3)
    tl(f'tl.set("#m-hat",{{opacity:0}},0);')
    # open
    o1 = CUE["g4"]
    garm("L", 0, o1, .3, "power2.inOut"); garm("R", 0, o1 + .05, .3, "power2.inOut")
    tl(f'tl.fromTo("#rgolu",{{y:0}},{{y:-14,duration:.12,yoyo:true,repeat:1,immediateRender:false}},{f(o1+.05)});')
    look(14, o1 + .3, 10); blook(-30, o1 + .3, 12); mlook(6, o1 + .3, 8)
    ghost(0, o1 + .6, CUE["k3"] + .3)
    p1 = T["p1"]
    look(0, p1 - .1, 0); card("wYou", p1 - .2, CUE["k3"])
    # answer + reveal on Mithu
    card("wCap", CUE["k3"], END("k3e") + .1)
    hr = T["hat1"]
    tl(f'tl.set("#m-hat",{{opacity:1}},{f(hr)}); tl.fromTo("#m-all",{{scaleY:1}},{{scaleY:.86,svgOrigin:"0 0",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(hr)});')
    sparkle_at(0, hr); mtalk("m1"); mlook(3, CUE["m1"], 4)
    card("wMyCap", CUE["m1"], END("m1") + .15)
    look(-24, hr, -30); blook(-60, hr, -20)
    tl(f'tl.to("#mbody",{{scale:1.06,svgOrigin:"0 -100",duration:.25,yoyo:true,repeat:1,ease:"sine.inOut"}},{f(CUE["m1"])});')
    # Golu laughs
    happy(CUE["g5"], CUE["g5"] + 1.0); garm("L", 60, CUE["g5"], .2); garm("R", -60, CUE["g5"] + .05, .2)
    tl(f'tl.fromTo("#lean",{{rotation:0}},{{rotation:-4,svgOrigin:"0 0",duration:.15,yoyo:true,repeat:3,immediateRender:false}},{f(CUE["g5"])});')
    garm("L", 0, CUE["g5"] + 1.0, .3, "power2.inOut"); garm("R", 0, CUE["g5"] + 1.05, .3, "power2.inOut")
    card("wMiss", CUE["g5"] + .7, END("g5") + .25); look(0, CUE["g5"] + 1.0, 4)
    # Mithu bows, the cap flies back to its spot
    cb = T["capback"]
    tl(f'tl.to("#m-all",{{rotation:22,svgOrigin:"0 0",duration:.22,yoyo:true,repeat:1,ease:"power2.inOut"}},{f(cb-.12)});')
    tl(f'tl.set("#m-hat",{{opacity:0}},{f(cb)});')
    fly("#capF", cb, HAT, (196, 1330), -8, -4, 1.25 * MS, 1.0, .35, hide=False, mid=(180, 1080)); fly("#capF", cb + .35, (196, 1330), (ITX[0], TOPY), -4, 0, 1.0, 1.0, .3, mid=(250, 1430))
    item_show(0, cb + .65); tl(f'tl.set("#capF",{{opacity:0}},{f(cb+.65)});'); bounce_item(0, cb + .65, 20); mlook(8, cb, 12)
    # ===== ROUND 2: Bunny taps twice, stops herself, raises paw and asks
    ft = CUE["b1"] - .55
    for j in range(2):
        tl(f'tl.fromTo("#b-foot",{{rotation:0}},{{rotation:-14,svgOrigin:"10 -8",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(ft+j*.2)});')
    barm("R", -108, CUE["b1"], .25); blook(-10, CUE["b1"], -6)
    tl(f'tl.to("#b-armR",{{rotation:-118,svgOrigin:"60 -148",duration:.14,yoyo:true,repeat:3,ease:"sine.inOut"}},{f(CUE["b1"]+.3)});')
    card("wTurn", CUE["b1"], END("b1") + .2); look(26, CUE["b1"], -6)
    # Golu nods -> eyes closed -> zoom
    e2 = CUE["g6"]; on6 = [CUE["g6"] + o for o in T["ON"]["g6n"]]; ga = CUE["g6"] + T["ON"]["g6a"][0]
    g_nod(e2 + .1); g_nod(e2 + .5); barm("R", 0, e2 + .5, .25, "power2.inOut")
    garm("L", 100, ga, .25); garm("R", -100, ga + .05, .25); happy(ga + .2, END("g6") + .2)
    card("wEyes2", ga, END("g6") + .25)
    dim(ga + .25, CUE["g7"] + .05); nums(2, on6, END("g6") + .2)
    zt = T["zoom"]
    tl(f'tl.fromTo("#zoomS",{{opacity:0}},{{opacity:.75,duration:.08,yoyo:true,repeat:1,immediateRender:false}},{f(zt)});')
    tl(f'tl.fromTo("#rbunny",{{x:0}},{{x:-80,duration:.12,yoyo:true,repeat:1,immediateRender:false}},{f(zt)});')
    item_hide(1, zt + .05, .1)
    barm("L", -42, zt + .3, .2, "power2.out"); barm("R", 42, zt + .32, .2, "power2.out")    # paws behind her back
    # open: Bunny innocent (looking up, little sway)
    o2 = CUE["g7"]
    garm("L", 0, o2, .3, "power2.inOut"); garm("R", 0, o2 + .05, .3, "power2.inOut")
    look(18, o2 + .3, 10); ghost(1, o2 + .5, CUE["k4"] + .3)
    blook(8, o2, -26); tl(f'tl.fromTo("#rbunny",{{rotation:-3}},{{rotation:3,svgOrigin:"0 0",duration:.3,yoyo:true,repeat:5,ease:"sine.inOut",immediateRender:false}},{f(o2+.2)}); tl.to("#rbunny",{{rotation:0,svgOrigin:"0 0",duration:.2}},{f(o2+2.0)});')
    p2 = T["p2"]
    look(0, p2 - .1, 0); card("wYou2", p2 - .2, CUE["k4"])
    card("wMit", CUE["k4"], END("k4e") + .1)
    # reveal: mitten pops up in her raised paw
    rv = CUE["b2"] - .1
    barm("L", 0, rv, .2, "power2.out"); barm("R", -108, rv, .22); tl(f'tl.set("#bmit",{{opacity:1}},{f(rv+.08)});')
    sparkle_at(1, rv + .15); bhappy(rv, END("g8") + .3); blook(-6, rv, -10); look(30, rv, -10)
    # g8 praise: Bunny hops, then pops the mitten back into its place
    card("wWell", CUE["g8"], END("g8") + .2); b_hop(CUE["g8"] + .2, 36)
    g_nod(CUE["g8"] + .1)
    mb = T["mitback"]
    tl(f'tl.set("#bmit",{{opacity:0}},{f(mb)});')
    fly("#mitF", mb, PAW, (ITX[1], TOPY), 180, 360, 1.8 * BS, 1.0, .55, mid=(660, 1400))
    item_show(1, mb + .55); bounce_item(1, mb + .55, 20); barm("R", 0, mb + .1, .3, "power2.inOut")
    # ===== RECAP r1/r2: pills again + bounces
    onr = [CUE["r1"] + o for o in T["ON"]["r1i"]]
    tl(f'tl.set(".pill",{{opacity:0}},{f(CUE["r1"])});')
    pills(onr[0] - .05, CUE["m2"] - .05, onr)
    for k, t in enumerate(onr): point_item(k, t - .12); bounce_item(k, t)
    onr2 = onsets("r2", 4)
    for k, t in enumerate(onr2): bounce_item(k, t, 26)
    pill_hl(onr2); trunk(-30, END("r2"), .3, "power2.inOut"); look(0, END("r2"), 0)
    # m2 "Missing! Missing!"
    mtalk("m2"); card("wMiss2", CUE["m2"] + .15, END("m2") + .2); mlook(4, CUE["m2"], 5)
    # g9 viewer: Golu to camera, trunk sweeps over the items
    card("wHome", CUE["g9"], END("g9") + .25); look(0, CUE["g9"], 6)
    trunk(26, CUE["g9"] + .2, .5, "power2.inOut"); trunk(40, CUE["g9"] + .8, .6, "sine.inOut"); trunk(-30, END("g9") - .1, .35, "power2.inOut")
    tl(f'tl.fromTo("#rgolu",{{scale:1}},{{scale:1.05,svgOrigin:"0 0",duration:.3,ease:"power2.out",immediateRender:false}},{f(CUE["g9"])}); tl.to("#rgolu",{{scale:1,svgOrigin:"0 0",duration:.3,ease:"power2.inOut"}},{f(END("g9"))});')
    # ===== BYE + LOOP
    by = CUE["g10"]
    word_in("wBye", by); word_out("wBye", DUR - .55)
    happy(by + .05, END("k5")); garm("R", -120, by + .1, .2); tl(f'tl.to("#g-armR",{{rotation:-95,svgOrigin:"128 -226",duration:.16,yoyo:true,repeat:5}},{f(by+.3)});')
    garm("R", 0, by + 1.4, .25, "power2.inOut")
    barm("R", -120, by + .15, .2); tl(f'tl.to("#b-armR",{{rotation:-100,svgOrigin:"60 -148",duration:.15,yoyo:true,repeat:3}},{f(by+.35)});'); barm("R", 0, by + 1.1, .3, "power2.inOut")
    mlook(4, by, 4); bhappy(CUE["k5"], END("k5"))
    lp = DUR - .5
    trunk(-46, lp, .4, "power2.inOut"); look(14, lp, 10); blook(-12, lp, 6); mlook(4, lp, 4)
    word_in("wTitle", DUR - .6)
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
    golu = (f'<ellipse cx="{GX}" cy="{GY+8}" rx="150" ry="22" fill="#6e6aa0" opacity=".25"/>'
            f'<g id="pgolu" transform="translate({GX},{GY}) scale({GS})"><g id="rgolu"><g id="lean"><g id="gsq"><g id="gwrap" filter="url(#f3d)">{GOLU}</g></g></g></g></g>')
    bunny = f'<g id="pbunny" transform="translate({BUN[0]},{BUN[1]}) scale({BS})"><g id="dbunny"><g id="rbunny"><g filter="url(#f3d)">{BUNNY}</g></g></g></g>'
    zoomS = ('<g id="zoomS" opacity="0">' + "".join(f'<path d="M{BUN[0]-40},{BUN[1]-110+i*36} L{ITX[1]+40},{TOPY-60+i*22}" stroke="#ffffff" stroke-width="12" stroke-linecap="round" opacity="{.9-i*.2:.1f}"/>' for i in range(3)) + '</g>')
    capF = f'<g id="capF" opacity="0" transform="{tfr(*HAT, 0, 1)}">{cap_svg()}</g>'
    mitF = f'<g id="mitF" opacity="0" transform="{tfr(ITX[1], TOPY, 0, 1)}">{mitten_svg()}</g>'
    dimr = '<rect id="dim" x="-20" y="-20" width="1120" height="1960" fill="#2b2366" opacity="0"/>'
    svg = f'''<svg id="world" viewBox="0 0 1080 1920" width="1080" height="1920" xmlns="http://www.w3.org/2000/svg">
<defs>{defs}<filter id="fblurH" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="6"/></filter></defs>
<g transform="translate({-X0*Z:.1f},{-Y0*Z:.1f}) scale({Z})">
{courtyard()}
{mithu}
{golu}
{charpai()}
{items()}
{stool()}
{bunny}
{sparkle("sp0", *HAT, .9)}{sparkle("sp1", BUN[0] + 20, BUN[1] - 200, .9)}
{capF}{mitF}
</g>
{dimr}
<g transform="translate({-X0*Z:.1f},{-Y0*Z:.1f}) scale({Z})">{zoomS}</g>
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
.badge{position:absolute;top:296px;left:60px;padding:10px 24px;border-radius:40px;background:rgba(255,255,255,.94);color:#6a1fc2;font-size:34px;font-weight:800;box-shadow:0 6px 0 rgba(20,20,60,.2)}
.nums{position:absolute;left:0;width:1080px;top:760px;display:flex;justify-content:center;gap:26px}
.num{background:#fff;border-radius:40px;padding:6px 26px 10px;font-size:58px;font-weight:800;color:#3949ab;box-shadow:0 6px 0 rgba(20,20,60,.25)}
.num b{color:#e65100}
.pills{position:absolute;left:30px;width:880px;top:400px;display:flex;justify-content:center;gap:8px}
.pill{width:212px;background:rgba(255,255,255,.95);border-radius:36px;padding:6px 4px 10px;text-align:center;box-shadow:0 6px 0 rgba(20,20,60,.2)}
.pill .ph{font-size:62px;font-weight:800;line-height:1.1}
.pill .pe{font-size:40px;font-weight:800;color:#1565c0;line-height:1.05}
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
