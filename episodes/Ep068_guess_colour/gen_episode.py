"""Golu & Dost Ep 68 — गोलू की पहेली #14: कौन-सा रंग? | Guess the Colour (New Year's Day evening, 1 Jan 2027).
Set: Golu's home MEADOW (mango tree LEFT with Mithu on a branch, Golu's hut + nameplate right-back, hills, smiling sun top-right,
flowers, a little 2027 bunting on the hut eave). NEW prop: Golu's New-Year MAGIC PAINTBRUSH (in his trunk tip). Frame 1: Golu mid-swish
"जादू का ब्रश!" -> every colour of the set swirls INTO the brush tip (soft pastel grey world; characters stay coloured; the brush tip shows a
swirling rainbow). Riddles: sky -> नीला Blue, sun -> पीला Yellow, mango leaves -> हरा Green (Bunny answers after "मेरी बारी?" + two nods).
Each answer = a magic paint trail from the brush that brings that colour back. Payoff: all colours back + rainbow, a rainbow paper party hat
pops onto Mithu (hat #61). Recap, bye, loop to the frame-1 brush-raised pose.
usage: python3 gen_episode.py <project dir>"""
import json, math, sys, os, random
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
F3D = tsrc[tsrc.index('<filter id="f3d"'):tsrc.index('</filter>') + len('</filter>')]
MITHU = open(f"{HERE}/mithu_src.txt").read()
BUNNY = open(f"{HERE}/bunny_v2.svg.txt").read()

# ---- Golu's Ep63 RED SHOES (winter outdoor kit)
def shoe_svg(cx=0, by=0, s=1.0):
    return (f'<g transform="translate({cx},{by}) scale({s})">'
            '<path d="M-56,0 C-60,-30 -50,-58 -20,-60 L24,-60 C52,-58 64,-30 60,0Z" fill="url(#gShoe)"/>'
            '<rect x="-60" y="-12" width="122" height="18" rx="9" fill="url(#gSole)"/>'
            '<path d="M-44,-44 C-20,-56 22,-56 46,-44 L46,-30 C22,-42 -20,-42 -44,-30Z" fill="#b82632"/>'
            '<rect x="8" y="-50" width="26" height="24" rx="6" fill="none" stroke="url(#gGoldB)" stroke-width="6"/>'
            '<rect x="19" y="-46" width="4" height="16" rx="2" fill="#f4c542"/>'
            '<ellipse cx="-24" cy="-42" rx="18" ry="7" fill="#fff" opacity=".45" transform="rotate(-12 -24 -42)"/></g>')
TOES = '<ellipse cx="88" cy="-14" rx="11" ry="8"/></g>'
assert TOES in GOLU
GOLU = GOLU.replace(TOES, TOES + '<g id="g-shoes">' + shoe_svg(-66, 8, .92) + shoe_svg(66, 8, .92) + '</g>', 1)

# ---- NEW: magic paintbrush जादू का ब्रश in the trunk tip (Golu-local; grip at the tip, points up-right)
BR_ROT = 100; BR_S = 1.3; HAND = (158, -118)
BAND = ["#2f8cff", "#ffc51c", "#2fcf5a", "#ff5fa2"]
def brush_svg():
    bands = "".join(f'<rect id="bb{k}" class="bb" x="{-30 + 15*k}" y="-160" width="15" height="84" fill="{c}" opacity="0"/>' for k, c in enumerate(BAND))
    return (f'<g id="g-brush" transform="translate({HAND[0]},{HAND[1]}) rotate({BR_ROT}) scale({BR_S})">'
            '<clipPath id="brclip"><path d="M-22,-80 C-30,-110 -16,-150 0,-162 C16,-150 30,-110 22,-80Z"/></clipPath>'
            '<rect x="-8" y="-62" width="16" height="104" rx="8" fill="url(#gHandle)"/>'
            '<circle cx="0" cy="40" r="9" fill="#e85d4a"/>'
            '<rect x="-13" y="-84" width="26" height="26" rx="5" fill="url(#gGoldB)"/>'
            '<path d="M-13,-74 h26" stroke="#c98a10" stroke-width="3"/>'
            '<path d="M-22,-80 C-30,-110 -16,-150 0,-162 C16,-150 30,-110 22,-80Z" fill="#fff8ea"/>'
            f'<g clip-path="url(#brclip)">{bands}</g>'
            '<path d="M-10,-96 C-14,-118 -8,-138 0,-148" stroke="#ffffff" stroke-width="5" fill="none" stroke-linecap="round" opacity=".7"/>'
            '<g id="brspk"><path d="M0,-188 L5,-176 L17,-172 L5,-168 L0,-156 L-5,-168 L-17,-172 L-5,-176Z" fill="#fff6b0"/></g>'
            '</g>')
ARMR_OPEN = '<g id="g-armR">'
assert GOLU.count(ARMR_OPEN) == 1
_i = GOLU.index(ARMR_OPEN); _j = GOLU.index('<g class="gmit"', _i)
GOLU = GOLU[:_j] + brush_svg() + GOLU[_j:]

def lg(id_, stops, x2=0, y2=1):
    return f'<linearGradient id="{id_}" x1="0" y1="0" x2="{x2}" y2="{y2}">' + "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops) + '</linearGradient>'
def gray_filter(k):
    fn = "".join(f'<feFunc{c} class="ct{k}" type="linear" slope="1" intercept="0"/>' for c in "RGB")
    return (f'<filter id="fg{k}" x="-5%" y="-5%" width="110%" height="110%" color-interpolation-filters="sRGB">'
            f'<feColorMatrix id="cm{k}" type="saturate" values="1"/><feComponentTransfer>{fn}</feComponentTransfer></filter>')

defs = ns["defs"] + F3D + "".join(gray_filter(k) for k in "SUTR") + "".join([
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
    rg("gShoe", [(0, "#ff7a85"), (.5, "#e63946"), (1, "#a8242f")], "36%", "28%", "80%"),
    lg("gSole", [(0, "#fff6e6"), (1, "#f1dcbc")]),
    lg("gGoldB", [(0, "#fff1a0"), (.5, "#f4c542"), (1, "#c98a10")], 1, 1),
    lg("gHandle", [(0, "#e0a468"), (.5, "#c47a3c"), (1, "#8a5226")], 1, 0),
    rg("gLeaf", [(0, "#9fe07a"), (.55, "#4fb84a"), (1, "#2a8a3a")], "38%", "30%", "80%"),
    rg("gLeafD", [(0, "#7cc86a"), (.6, "#3a9c40"), (1, "#1f6e30")], "40%", "30%", "80%"),
    lg("gBark", [(0, "#a8723f"), (.5, "#8a5a30"), (1, "#6a4020")], 1, 0),
    lg("gWall", [(0, "#fff1d6"), (1, "#f2d3a6")]),
    lg("gRoof", [(0, "#ff8a6a"), (1, "#d9543a")]),
    lg("gWin", [(0, "#bfe8ff"), (1, "#7cc6f2")]),
    lg("gWood", [(0, "#d99a5b"), (1, "#a8693a")]),
    lg("gGround", [(0, "#7fd65a"), (1, "#4fb53a")]),
    lg("gHatA", [(0, "#ff5fa2"), (1, "#d9407f")], 1, 0),
])

# ---------------- layout (screen coords, no world zoom) ----------------
GX, GY, GS = 580, 1790, .8          # Golu on the grass
BUN = (205, 1668); BS = .6          # Bunny on her पीढ़ा under the mango tree (left), clear of the brush
MI = (430, 1214); MS = .68          # Mithu on the mango branch (clear of the green canopy)
Z, X0, Y0 = 1.0, 0, 0
def SC(x, y): return ((x - X0) * Z, (y - Y0) * Z)
SUN = (900, 800); SUNS = .82
CAN = (150, 990)                    # canopy centre
SKYT = (600, 700)                   # sky paint target (open sky between the cards and Golu, away from the sun)
def rot(p, a, o=(0, 0)):
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); x, y = p[0] - o[0], p[1] - o[1]
    return (o[0] + x * c - y * s, o[1] + x * s + y * c)
def tip(arm_ang):
    p = rot((0, -150 * BR_S), BR_ROT); p = (p[0] + HAND[0], p[1] + HAND[1]); p = rot(p, arm_ang, (128, -226))
    return (GX + GS * p[0], GY + GS * p[1] - 4)

def flower(x, y, c, i, s=1.0):
    pet = "".join(f'<circle cx="{14*math.cos(a):.1f}" cy="{14*math.sin(a):.1f}" r="11" fill="{c}"/>' for a in [k*2*math.pi/5 for k in range(5)])
    return (f'<g transform="translate({x},{y}) scale({s})"><g class="flw" id="flw{i}"><path d="M0,0 q4,-25 0,-48" stroke="#2f9a2c" stroke-width="6" fill="none"/>'
            f'<g transform="translate(0,-52)">{pet}<circle r="9" fill="#fff3a3"/></g></g></g>')
def cloud(id_, x, y, s):
    return (f'<g transform="translate({x},{y}) scale({s})"><g id="{id_}">' +
            "".join(f'<ellipse cx="{dx}" cy="{dy}" rx="{r*1.2}" ry="{r}" fill="url(#gCloud)"/>' for dx, dy, r in
                    [(-70, 10, 48), (0, -16, 64), (72, 10, 50), (0, 22, 52)]) + '</g></g>')

# ---------------- set ----------------
def sky():
    return (f'<g filter="url(#fgS)"><rect y="-10" width="1080" height="1500" fill="url(#gSky)"/>'
            f'{cloud("cl0", 560, 520, .62)}{cloud("cl1", 160, 640, .55)}</g>')
def sun():
    rays = "".join(f'<path d="M0,-118 L14,-150 L-14,-150Z" fill="#ffd93a" transform="rotate({a})"/>' for a in range(0, 360, 30))
    return (f'<g filter="url(#fgU)"><g transform="translate({SUN[0]},{SUN[1]}) scale({SUNS})"><g id="sunb"><g id="sunface">{rays}</g><circle r="105" fill="url(#gSun)"/>'
            '<ellipse cx="-30" cy="-12" rx="9" ry="13" fill="#7a4a00"/><ellipse cx="30" cy="-12" rx="9" ry="13" fill="#7a4a00"/>'
            '<path d="M-34,22 q34,30 68,0" stroke="#7a4a00" stroke-width="7" fill="none" stroke-linecap="round"/>'
            '<ellipse cx="-56" cy="18" rx="16" ry="10" fill="#ff8f6b" opacity=".6"/><ellipse cx="56" cy="18" rx="16" ry="10" fill="#ff8f6b" opacity=".6"/></g></g></g>')
def rainbow():
    return ('<g id="rbow" opacity="0">' + "".join(
        f'<path d="M-60,1440 A600,520 0 0 1 1140,1440" stroke="{c}" stroke-width="30" fill="none" transform="translate(0,{i*30})"/>'
        for i, c in enumerate(["#ff3b4e", "#ff9a3c", "#ffc51c", "#2fcf5a", "#2f8cff", "#a66bff"])) + '</g>')
def hut68():
    return ('<g transform="translate(560,170) scale(.8)"><g transform="translate(125,60)">'
            '<ellipse cx="170" cy="1478" rx="230" ry="24" fill="#4a5a3a" opacity=".2"/>'
            '<rect x="-10" y="1230" width="330" height="245" rx="18" fill="url(#gWall)"/>'
            '<path d="M-60,1250 L165,1060 L390,1250 Q380,1272 360,1268 L165,1104 L-30,1268 Q-52,1272 -60,1250Z" fill="url(#gRoof)"/>'
            '<path d="M-30,1262 L165,1100 L360,1262 L330,1262 L165,1128 L0,1262Z" fill="#c7563f"/>'
            '<path d="M-56,1246 L165,1058 L386,1246" stroke="#ffffff" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round" opacity=".75"/>'
            '<rect x="28" y="1290" width="118" height="100" rx="14" fill="#8a5a30"/><rect x="38" y="1300" width="98" height="80" rx="10" fill="url(#gWin)"/>'
            '<path d="M48,1370 L80,1310 M70,1374 L100,1318" stroke="#ffffff" stroke-width="7" stroke-linecap="round" opacity=".6"/>'
            '<path d="M87,1300 V1380 M38,1340 H136" stroke="#8a5a30" stroke-width="8"/>'
            '<rect x="188" y="1300" width="96" height="175" rx="40" fill="#9a6a3a"/><circle cx="268" cy="1392" r="7" fill="#ffd24a"/>'
            '<g transform="translate(160,1238)"><rect x="-108" y="-26" width="216" height="52" rx="12" fill="#c98a4e"/><rect x="-102" y="-20" width="204" height="40" rx="9" fill="#e2a868"/>'
            '<text x="0" y="12" text-anchor="middle" font-family="Baloo2" font-weight="800" font-size="30" fill="#5a3210">गोलू और दोस्त</text></g>'
            # little 2027 paper bunting under the eave
            + '<path d="M-20,1276 Q165,1306 340,1276" stroke="#8a5a30" stroke-width="3" fill="none"/>'
            + "".join(f'<g transform="translate({x},{1280 + 22*math.sin(math.pi*(x+20)/360):.0f})"><path d="M-17,0 L17,0 L0,32Z" fill="{c}"/>'
                      f'<text x="0" y="17" text-anchor="middle" font-family="Baloo2" font-weight="800" font-size="16" fill="#2a1f50">{t}</text></g>'
                      for x, c, t in [(40, "#ffd23f", "2"), (100, "#7ad3ff", "0"), (230, "#ff9ac0", "2"), (290, "#9be86a", "7")]) +
            '</g></g>')
def tree():
    trunk = ('<path d="M120,1590 C130,1460 110,1330 140,1180 L190,1180 C200,1330 196,1460 212,1590Z" fill="url(#gBark)"/>'
             f'<path d="M180,1290 C260,1250 330,1236 {MI[0]+50},{MI[1]+6} L{MI[0]+52},{MI[1]+22} C330,1258 262,1276 186,1318Z" fill="url(#gBark)"/>'
             f'<ellipse cx="{MI[0]+51}" cy="{MI[1]+14}" rx="8" ry="10" fill="#a8723f"/>'
             '<path d="M140,1250 C150,1360 146,1460 152,1560" stroke="#b9854f" stroke-width="7" fill="none" opacity=".6"/>'
             '<ellipse cx="166" cy="1592" rx="110" ry="18" fill="#2a6a2a" opacity=".25"/>')
    rnd = random.Random(68)
    blobs = [(-110, -40, 120), (0, -120, 140), (110, -40, 125), (-40, 60, 130), (80, 70, 115), (-150, 70, 90), (170, 60, 85)]
    can = "".join(f'<circle cx="{CAN[0]+x}" cy="{CAN[1]+y}" r="{r}" fill="url(#gLeafD)"/>' for x, y, r in blobs)
    can += "".join(f'<circle cx="{CAN[0]+x*.9}" cy="{CAN[1]+y*.9-14}" r="{r*.78:.0f}" fill="url(#gLeaf)"/>' for x, y, r in blobs)
    leaves = ""
    for k in range(26):   # long mango leaves around the edge
        a = rnd.uniform(0, 2 * math.pi); rr = rnd.uniform(150, 215)
        x, y = CAN[0] + rr * math.cos(a) * 1.12, CAN[1] + rr * math.sin(a) * .82
        leaves += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="34" ry="12" fill="{"#3fae46" if k % 2 else "#5cc85a"}" transform="rotate({math.degrees(a)+90+rnd.uniform(-30,30):.0f} {x:.0f} {y:.0f})"/>'
    shine = f'<ellipse cx="{CAN[0]-40}" cy="{CAN[1]-150}" rx="70" ry="26" fill="#d8ffb0" opacity=".35"/>'
    return trunk, f'<g filter="url(#fgT)"><g id="canopy">{leaves}{can}{shine}</g></g>'
def pidha(x, y, w=150):
    return (f'<g><ellipse cx="{x}" cy="{y+56}" rx="{w*.62:.0f}" ry="12" fill="#2a6a2a" opacity=".25"/>'
            f'<rect x="{x-w/2+14:.0f}" y="{y+8}" width="16" height="48" rx="6" fill="#8a5a30"/><rect x="{x+w/2-30:.0f}" y="{y+8}" width="16" height="48" rx="6" fill="#8a5a30"/>'
            f'<rect x="{x-w/2:.0f}" y="{y-6}" width="{w}" height="24" rx="10" fill="url(#gWood)"/><path d="M{x-w/2+14:.0f},{y+2} h{w-28}" stroke="#f0c088" stroke-width="4" opacity=".7"/></g>')
def rest_set(trunk):
    hills = ('<ellipse cx="160" cy="1560" rx="760" ry="240" fill="url(#gHillA)"/><ellipse cx="1000" cy="1580" rx="700" ry="250" fill="url(#gHillB)"/>'
             '<rect x="0" y="1600" width="1080" height="330" fill="url(#gGround)"/>'
             '<path d="M0,1606 Q540,1570 1080,1606" stroke="#9be86a" stroke-width="10" fill="none" opacity=".6"/>')
    fl = "".join(flower(x, y, c, i, s) for i, (x, y, c, s) in enumerate(
        [(60, 1730, "#ff6b9a", 1), (250, 1850, "#ffc51c", 1.05), (1010, 1760, "#a66bff", 1), (980, 1880, "#ff6b6b", 1.1), (330, 1700, "#ff9a3c", .85), (770, 1890, "#ff6b9a", .95)]))
    return f'<g filter="url(#fgR)">{rainbow()}{hills}{hut68()}{trunk}{pidha(BUN[0], BUN[1] + 6, 160)}{fl}</g>'

def confetti():
    rnd = random.Random(68); out = ""
    cols = ["#ff6fa0", "#ffd23f", "#4fb4f2", "#5ccf6a", "#ff8a3c", "#b48cf0"]
    for k in range(30):
        x = rnd.uniform(60, 1000); y0 = rnd.uniform(560, 860); r = rnd.uniform(0, 360)
        out += f'<g transform="translate({x:.0f},{y0:.0f})"><rect class="cf" data-k="{k}" x="-9" y="-5" width="18" height="10" rx="2" fill="{cols[k%6]}" transform="rotate({r:.0f})"/></g>'
    return f'<g id="conf" opacity="0">{out}</g>'

# swirl dots: colours flying from the set into the brush at the drain
SW_SRC = [((620, 560), "#2f8cff"), ((300, 640), "#5fb8ff"), ((820, 600), "#2f8cff"), ((SUN[0] - 40, SUN[1]), "#ffc51c"), ((SUN[0] + 30, SUN[1] - 50), "#ffd93a"),
          ((CAN[0] + 60, CAN[1] - 80), "#2fcf5a"), ((CAN[0] - 80, CAN[1] + 40), "#4fb84a"), ((CAN[0] + 120, CAN[1] + 60), "#2fcf5a"),
          ((760, 1240), "#ff6b4a"), ((980, 1500), "#7fd65a"), ((120, 1520), "#7fd65a"), ((60, 1680), "#ff6b9a"), ((1010, 1700), "#a66bff"), ((250, 1800), "#ffc51c")]
def swirls():
    return "".join(f'<g id="sw{k}" opacity="0" transform="translate(0,0)"><circle r="16" fill="{c}"/><circle cx="-5" cy="-5" r="5" fill="#fff" opacity=".7"/></g>' for k, (_, c) in enumerate(SW_SRC))

# trails: magic paint path from the brush tip to the target (pathLength=1 so dash tweens are simple)
TRAILS = {}
def trail_path(k, p0, p1, col, lift=220):
    mx, my = (p0[0] + p1[0]) / 2, min(p0[1], p1[1]) - lift
    TRAILS[k] = (p0, p1)
    return (f'<path id="tr{k}" d="M{p0[0]:.0f},{p0[1]:.0f} Q{mx:.0f},{my:.0f} {p1[0]:.0f},{p1[1]:.0f}" pathLength="1" stroke="{col}" stroke-width="22" '
            f'stroke-linecap="round" fill="none" stroke-dasharray="1 1" stroke-dashoffset="1" opacity="0"/>'
            f'<path id="trw{k}" d="M{p0[0]:.0f},{p0[1]:.0f} Q{mx:.0f},{my:.0f} {p1[0]:.0f},{p1[1]:.0f}" pathLength="1" stroke="#ffffff" stroke-width="7" '
            f'stroke-linecap="round" fill="none" stroke-dasharray="1 1" stroke-dashoffset="1" opacity="0"/>')
PAINT_ANG = -75; HOLD_ANG = -50
def mhat_world():
    return (MI[0] + MS * 10, MI[1] + MS * -250)

WORDS = [
    ("wHook", ["जादू का ब्रश!"], ["Magic brush!"], "#7b1fa2", ""),
    ("wGone", ["अरे! रंग कहाँ गए?"], ["Where did the colours go?"], "#d84315", ""),
    ("wSolve", ["पहेली बूझो!"], ["Solve the riddle!"], "#6a1fc2", ""),
    ("wQ1", ["आसमान का रंग?"], ["What colour is the sky?"], "#1565c0", ""),
    ("wQ2", ["सूरज का रंग?"], ["What colour is the sun?"], "#c77800", ""),
    ("wQ3", ["पत्तों का रंग?"], ["What colour are the leaves?"], "#2e7d32", ""),
    ("wTurn", ["मेरी बारी?"], ["My turn?"], "#00838f", ""),
    ("wWell", ["शाबाश, बनी!"], ["Well done, Bunny!"], "#c2185b", ""),
    ("wAll", ["सारे रंग वापस!"], ["All the colours are back!"], "#6a1fc2", ""),
    ("wBye", ["कल फिर मिलेंगे!"], ["See you tomorrow!"], "#6a1fc2", ""),
]
ANS = [("aBlue", "नीला", "Blue", "#1565c0", "#2f8cff"), ("aYellow", "पीला", "Yellow", "#b06d00", "#ffc51c"), ("aGreen", "हरा", "Green", "#1b7a2e", "#2fcf5a")]
def overlays():
    w = '<div class="badge">गोलू की पहेली #14 · Golu\'s Riddles</div>'
    for i, his, ens, hc, cls in WORDS:
        w += (f'<div class="word{cls}" id="{i}"><div class="card">' + "".join(f'<div class="hi" style="color:{hc}">{h}</div>' for h in his)
              + "".join(f'<div class="en" style="color:#1565c0">{e}</div>' for e in ens)
              + ('<div class="tag">कल नई पहेली! · New riddle tomorrow!</div>' if i == "wBye" else "") + '</div></div>')
    w += ('<div class="word" id="wTell"><div class="card"><div class="hi" style="color:#ad1457">तुम बताओ!</div><div class="en" style="color:#1565c0">You tell me!</div>'
          '<div class="dots"><span id="d0"></span><span id="d1"></span><span id="d2"></span></div></div></div>')
    for i, hi, en, tc, sc in ANS:
        w += (f'<div class="ans" id="{i}"><div class="acard" style="border-color:{sc}"><div class="sw" style="background:{sc}"></div>'
              f'<div class="ah" style="color:{tc}">{hi}</div><div class="ae" id="{i}e" style="color:{tc}">{en}</div></div></div>')
    w += '<div class="recap" id="recap">' + "".join(
        f'<div class="pill" id="pl{k}" style="border-color:{sc}"><div class="ph" style="color:{tc}">{hi}</div><div class="pe" id="pe{k}" style="color:{tc}">{en}</div></div>'
        for k, (i, hi, en, tc, sc) in enumerate(ANS)) + '</div>'
    return w

# Mithu's hat #61 = rainbow-striped paper New-Year PARTY HAT (cone, pom-pom), tilted on his crown
HATG = ('<g id="m-hat"><g transform="translate(10,-246) rotate(-12)"><g id="m-hats" transform="scale(1)">'
        '<clipPath id="hatclip"><path d="M-36,0 L0,-96 L36,0Z"/></clipPath>'
        '<g clip-path="url(#hatclip)">' + "".join(f'<rect x="-40" y="{-100 + 17*k}" width="80" height="17" fill="{c}"/>' for k, c in enumerate(["#a66bff", "#2f8cff", "#2fcf5a", "#ffc51c", "#ff9a3c", "#ff3b4e"])) + '</g>'
        '<path d="M-36,0 Q0,10 36,0" stroke="#ffffff" stroke-width="6" fill="none" stroke-linecap="round"/>'
        '<circle cx="0" cy="-98" r="11" fill="#ffffff"/><circle cx="-3" cy="-101" r="4" fill="#ffe6ef"/>'
        '<path d="M-20,-30 L-10,-62" stroke="#ffffff" stroke-width="5" opacity=".45" stroke-linecap="round"/></g></g></g>')
MITHU = MITHU.replace('<g id="m-beak">', HATG + '<g id="m-beak">', 1)
assert MITHU.count('id="m-hat"') == 1
i0 = BUNNY.index('<path id="b-sad"'); i1 = BUNNY.index('/>', BUNNY.index('id="b-smile"')) + 2
BUNNY = BUNNY[:i0] + '<g id="b-rest">' + BUNNY[i0:i1] + '</g>' + BUNNY[i1:]

exec(open(f"{HERE}/helpers_part.py").read())
def look(x, t, y=0):
    x = max(-13, min(13, x)); y = max(-16, min(11, y)); tl(f'tl.to("#gwrap .pup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def blook(x, t, y=0):
    x = max(-12, min(12, x)); y = max(-8, min(8, y)); tl(f'tl.to(".bpup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def mlook(x, t, y=0):
    x = max(-5, min(5, x)); y = max(-5, min(5, y)); tl(f'tl.to(".mpup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def mtalk(lid, preen=False):
    mithu_talk(CUE[lid], D[lid])
    if preen: tl(f'tl.to("#mbody",{{scale:1.06,svgOrigin:"0 -100",duration:.25,yoyo:true,repeat:1,ease:"sine.inOut"}},{f(CUE[lid])});')

def gray(k, t, on, d=.7):
    v, sl, ic = (0, .6, .38) if on else (1, 1, 0)
    tl(f'tl.to("#cm{k}",{{attr:{{values:{v}}},duration:{d},ease:"power2.inOut"}},{f(t)}); tl.to(".ct{k}",{{attr:{{slope:{sl},intercept:{ic}}},duration:{d},ease:"power2.inOut"}},{f(t)});')
def ans_card(i, t_in, t_en, t_out):
    tl(f'tl.fromTo("#{i}",{{opacity:0,scale:.4}},{{opacity:1,scale:1,duration:.25,ease:"back.out(2.2)",immediateRender:false}},{f(t_in)});')
    tl(f'tl.fromTo("#{i}e",{{opacity:.35}},{{opacity:1,duration:.08,immediateRender:false}},{f(t_en)}); tl.fromTo("#{i} .acard",{{scale:1}},{{scale:1.08,duration:.1,yoyo:true,repeat:1,immediateRender:false}},{f(t_en)});')
    tl(f'tl.to("#{i}",{{opacity:0,scale:.7,duration:.14,ease:"power2.in"}},{f(t_out-.14)});')
def tell(t0, t1):
    card("wTell", t0, t1)
    for j in range(3): tl(f'tl.fromTo("#d{j}",{{scale:0,opacity:0}},{{scale:1,opacity:1,duration:.15,ease:"back.out(3)",immediateRender:false}},{f(t0 + .55 + .38*j)});')
    tl(f'tl.set("#wTell .dots span",{{scale:0,opacity:0}},{f(t1)});')
def paint(k, t, target_sel, band, d=.6):
    """Golu swings the brush up, a magic trail flies to the target, that part of the world gets its colour back"""
    garm("R", PAINT_ANG + 30, t - .2, .14, "power2.in"); garm("R", PAINT_ANG - 10, t - .06, .12, "power2.out"); garm("R", PAINT_ANG, t + .08, .2)
    tl(f'tl.set("#tr{k}",{{opacity:1}},{f(t)}); tl.fromTo("#tr{k}",{{attr:{{"stroke-dashoffset":1}}}},{{attr:{{"stroke-dashoffset":0}},duration:.35,ease:"power2.out",immediateRender:false}},{f(t)});')
    tl(f'tl.set("#trw{k}",{{opacity:.9}},{f(t)}); tl.fromTo("#trw{k}",{{attr:{{"stroke-dashoffset":1}}}},{{attr:{{"stroke-dashoffset":0}},duration:.35,ease:"power2.out",immediateRender:false}},{f(t)});')
    tl(f'tl.to("#tr{k}, #trw{k}",{{attr:{{"stroke-dashoffset":-1}},duration:.35,ease:"power2.in"}},{f(t + .4)}); tl.set("#tr{k}, #trw{k}",{{opacity:0}},{f(t + .76)});')
    gray(target_sel, t + .3, False, d)
    sparkle_at(k, t + .32)
    if band is not None: tl(f'tl.to("#bb{band}",{{opacity:0,duration:.3}},{f(t + .1)});')
    tl(f'tl.fromTo("#brspk",{{scale:.4,opacity:.4}},{{scale:1.5,opacity:1,svgOrigin:"0 -172",duration:.15,yoyo:true,repeat:1,immediateRender:false}},{f(t)});')

def build():
    tl('gsap.set(".word",{opacity:0,scale:.3}); gsap.set(".ans",{opacity:0,scale:.4}); gsap.set(".ae",{opacity:.35}); gsap.set(".spk",{opacity:0});')
    tl('gsap.set("#recap",{opacity:0}); gsap.set(".pill",{opacity:0,scale:.4}); gsap.set(".pe",{opacity:.35}); gsap.set("#wTell .dots span",{scale:0,opacity:0});')
    tl(f'gsap.set("#g-trunk",{{svgOrigin:"0 -352",rotation:-30}}); gsap.set("#g-armR",{{svgOrigin:"128 -226",rotation:{PAINT_ANG}}}); gsap.set("#g-ear",{{svgOrigin:"-90 -380"}}); gsap.set("#g-ear2",{{svgOrigin:"90 -380"}});')
    tl('gsap.set("#b-earL",{svgOrigin:"-40 -300"}); gsap.set("#b-earR",{svgOrigin:"44 -300"}); gsap.set("#m-hat",{opacity:0});')
    nb = int(DUR / BEAT)
    tl(f'tl.to("#g-body",{{scaleY:.955,scaleX:1.022,svgOrigin:"0 0",duration:{BEAT/2},yoyo:true,repeat:{nb*2-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#g-head",{{y:4,rotation:1,svgOrigin:"0 -240",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.1);')
    tl(f'tl.to("#m-wing",{{rotation:-6,svgOrigin:"-24 -140",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#mbob",{{y:-8,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.2);')
    tl(f'tl.to("#b-head",{{rotation:3,svgOrigin:"0 -150",duration:{BEAT},yoyo:true,repeat:{nb-3},ease:"sine.inOut"}},0.15);')
    tl(f'tl.fromTo("#cl0",{{x:0}},{{x:50,duration:{DUR},ease:"none"}},0); tl.fromTo("#cl1",{{x:0}},{{x:30,duration:{DUR},ease:"none"}},0);')
    tl(f'tl.to("#sunface",{{rotation:60,svgOrigin:"0 0",duration:{DUR},ease:"none"}},0);')
    tl(f'tl.fromTo("#canopy",{{rotation:-1.2}},{{rotation:1.2,svgOrigin:"{CAN[0]} {CAN[1]+260}",duration:1.6,yoyo:true,repeat:{int(DUR/1.6)},ease:"sine.inOut"}},0);')
    tl(f'tl.fromTo(".flw",{{rotation:-5}},{{rotation:5,transformOrigin:"50% 100%",duration:{BEAT*2},yoyo:true,repeat:{int(DUR/(BEAT*2))},ease:"sine.inOut"}},0);')
    tl(f'tl.fromTo("#brspk",{{rotation:0}},{{rotation:90,svgOrigin:"0 -172",duration:1,repeat:{int(DUR)},ease:"none"}},0);')
    for k in range(4):
        tl(f'tl.fromTo("#bb{k}",{{y:0}},{{y:-8,duration:{.35+.07*k},yoyo:true,repeat:{int(DUR/(.35+.07*k))},ease:"sine.inOut"}},{.05*k});')

    # ===== HOOK: frame 1 = brush raised, sparkling, card up; the swish drains every colour INTO the brush (pastel grey, never dark)
    tl('gsap.set("#wHook",{opacity:1,scale:1}); gsap.set("#gwrap .pup",{x:8,y:-12});')
    tl('gsap.set("#g-armL",{rotation:60,svgOrigin:"-128 -226"});')
    sw, dr = T["sw"], T["drain"]
    garm("R", PAINT_ANG + 45, sw - .1, .14, "power2.in"); garm("R", PAINT_ANG - 15, sw + .06, .14, "power2.out"); garm("R", PAINT_ANG, sw + .3, .3); trunk(-46, sw, .2); trunk(-30, sw + .4, .3)
    tl(f'tl.fromTo("#gsq",{{scaleY:1}},{{scaleY:.94,scaleX:1.04,svgOrigin:"0 0",duration:.12,yoyo:true,repeat:1,immediateRender:false}},{f(sw)});')
    garm("L", 0, sw + .2, .3, "power2.inOut")
    word_out("wHook", END("g0") + .05)
    for k in "SUTR": gray(k, dr, True, .7)
    tp = tip(PAINT_ANG)
    rnd = random.Random(681)
    for k, (p, c) in enumerate(SW_SRC):
        t0 = dr + .04 * k
        fly(f"#sw{k}", t0, p, tp, 0, 0, 1.0, .35, d=.55 + rnd.uniform(0, .15), mid=((p[0] + tp[0]) / 2 + rnd.uniform(-120, 120), min(p[1], tp[1]) - 120))
    for k in range(4): tl(f'tl.to("#bb{k}",{{opacity:1,duration:.2}},{f(dr + .3 + .1*k)});')
    look(-10, dr, -14); look(12, dr + .4, -10)
    # g1 surprised double-take (wide eyes, trunk curl wobble, uh-oh grin — never sad)
    g1 = CUE["g1"]
    card("wGone", g1, END("m1") + .1); g_hop(g1 - .1, 22)
    look(-13, g1, -8); look(13, g1 + .35, -10); look(0, g1 + .7, -16); look(3, END("g1"), 2)
    tl(f'tl.fromTo("#g-trunk",{{rotation:-30}},{{rotation:-50,svgOrigin:"0 -352",duration:.12,yoyo:true,repeat:3,immediateRender:false}},{f(g1+.1)});')
    ears(g1, 14, .2); ears(END("g1") + .1, 0, .3)
    blook(12, g1, -6); tl(f'tl.fromTo("#rbunny",{{y:0}},{{y:-30,duration:.14,yoyo:true,repeat:1,immediateRender:false}},{f(g1)});')
    mtalk("m1"); mlook(-5, CUE["m1"], 4)
    # g2 idea: solve the riddle
    card("wSolve", CUE["g2"], END("g2") + .15); look(0, CUE["g2"], 2); trunk(-46, CUE["g2"], .25); trunk(-30, END("g2"), .3, "sine.inOut")
    garm("L", 70, CUE["g2"] + .1, .25); garm("L", 0, END("g2"), .3, "power2.inOut"); happy(CUE["g2"] + .4, END("g2"))
    tl(f'tl.fromTo("#rgolu",{{scale:1}},{{scale:1.04,svgOrigin:"0 0",duration:.18,yoyo:true,repeat:1,immediateRender:false}},{f(CUE["g2"]+.1)});')

    def riddle(n, qid, qcard, pid, aid, eid, sid, mid, ans, target, band, look_q):
        c0 = CUE[qid]
        card(qcard, c0, CUE[pid] + .05); look(*look_q(c0))
        tell(CUE[pid], CUE[aid] if aid in CUE else T["taps"] + .45)
        tl(f'tl.fromTo("#rgolu",{{scale:1}},{{scale:1.05,svgOrigin:"0 0",duration:.25,ease:"power2.out",immediateRender:false}},{f(CUE[pid])}); tl.to("#rgolu",{{scale:1,svgOrigin:"0 0",duration:.3}},{f(END(pid)+.9)});')
        look(0, CUE[pid], 4); garm("L", 60, CUE[pid] + .05, .25); garm("L", 0, END(pid) + .9, .3, "power2.inOut"); garm("R", HOLD_ANG, CUE[pid] + .05, .3, "power2.inOut")
        if aid in CUE:
            happy(CUE[aid], CUE[aid] + .7); g_hop(CUE[aid] + .05, 22)
        ans_card(ans, CUE[aid] if aid in CUE else CUE["b2"], CUE[eid], END(mid) + .15)
        paint(n, CUE[eid], target, band)
        look(*look_q(CUE[sid])); trunk(-40, CUE[sid], .25); trunk(-30, END(sid), .3)
        mtalk(mid, True); mlook(3, CUE[mid], -3)
        tl(f'tl.fromTo("#bsq",{{scaleY:1}},{{scaleY:.92,svgOrigin:"0 0",duration:.1,yoyo:true,repeat:1,immediateRender:false}},{f(CUE[eid])});')
        bhappy(CUE[eid], CUE[eid] + .5)

    riddle(0, "c1", "wQ1", "p1", "a1", "e1", "s1", "m2", "aBlue", "S", 0, lambda t: (0, t, -16))
    blook(4, CUE["c1"], -8); mlook(2, CUE["c1"], -5)
    # sun: Golu shades his eyes with his raised arm and squints playfully (never stares)
    riddle(1, "c2", "wQ2", "p1b", "a2", "e2", "s2", "m3", "aYellow", "U", 1, lambda t: (10, t, -12))
    for t0 in (CUE["c2"], CUE["s2"]):
        garm("L", 100, t0 + .05, .25); happy(t0 + .15, t0 + 1.0); garm("L", 0, t0 + 1.1, .3, "power2.inOut")
    tl(f'tl.fromTo("#sunb",{{scale:1}},{{scale:1.12,svgOrigin:"0 0",duration:.18,yoyo:true,repeat:1,immediateRender:false}},{f(T["paint2"]+.35)});')
    blook(10, CUE["c2"], -4)
    # leaves + Bunny's patience
    c3 = CUE["c3"]
    card("wQ3", c3, CUE["p1c"] + .05); look(-13, c3, -10); blook(-6, c3, -8); mlook(-5, c3, -2)
    tell(CUE["p1c"], T["taps"] - .05)
    tl(f'tl.fromTo("#rgolu",{{scale:1}},{{scale:1.05,svgOrigin:"0 0",duration:.25,ease:"power2.out",immediateRender:false}},{f(CUE["p1c"])}); tl.to("#rgolu",{{scale:1,svgOrigin:"0 0",duration:.3}},{f(T["taps"])});')
    look(0, CUE["p1c"], 4); garm("L", 60, CUE["p1c"] + .05, .25); garm("L", 0, T["taps"], .3, "power2.inOut"); garm("R", HOLD_ANG, CUE["p1c"] + .05, .3, "power2.inOut")
    ft = T["taps"]
    for j in range(2):
        tl(f'tl.fromTo("#b-foot",{{rotation:0}},{{rotation:-14,svgOrigin:"10 -8",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(ft+j*.2)});')
    tl(f'tl.fromTo("#bsiti",{{attr:{{transform:"rotate(0)"}}}},{{attr:{{transform:"rotate(-10)"}},duration:.2,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(ft+.4)});')
    barm("R", -110, CUE["b1"], .25); blook(12, CUE["b1"], -4)
    tl(f'tl.to("#b-armR",{{rotation:-122,svgOrigin:"60 -148",duration:.14,yoyo:true,repeat:3,ease:"sine.inOut"}},{f(CUE["b1"]+.3)});')
    card("wTurn", CUE["b1"], CUE["g3"] + .2); look(-13, CUE["b1"], 2)
    g_nod(T["nod1"]); g_nod(T["nod2"]); happy(CUE["g3"], END("g3")); barm("R", 0, CUE["b2"] - .05, .2, "power2.inOut")
    b_hop(CUE["b2"], 40); barm("L", 110, CUE["b2"], .16); barm("L", 0, CUE["b2"] + .5, .25, "power2.inOut"); bhappy(CUE["b2"], CUE["b2"] + .6)
    ans_card("aGreen", CUE["b2"], CUE["e3"], CUE["s3"] + .45)
    paint(2, CUE["e3"], "T", 2)
    look(-13, CUE["s3"], 2); trunk(-40, CUE["s3"], .25); trunk(-30, END("s3"), .3); happy(CUE["s3"] + .5, END("s3"))
    card("wWell", CUE["s3"] + .45, END("m4") + .1); bhappy(CUE["s3"] + .5, END("s3")); b_hop(CUE["s3"] + .55, 30)
    mtalk("m4", True); mlook(3, CUE["m4"], -3)
    # ===== PAYOFF: every colour back + rainbow + confetti; party hat flies from the brush onto Mithu on "टोपी"
    tb = T["burst"]
    card("wAll", CUE["g4"], END("m5") + .2)
    gray("R", tb + .2, False, .8)
    tl(f'tl.to("#rbow",{{opacity:.5,duration:.8}},{f(tb+.3)});')
    tl(f'tl.set("#conf",{{opacity:1}},{f(tb)}); tl.to("#conf",{{opacity:0,duration:.4}},{f(END("m5")+.4)});')
    rnd = random.Random(7)
    for kk in range(30):
        dy = rnd.uniform(600, 1000); dx = rnd.uniform(-60, 60); rr = rnd.uniform(-540, 540); dd = rnd.uniform(2.2, 3.2)
        tl(f'tl.fromTo(".cf[data-k=\\"{kk}\\"]",{{x:0,y:-260,rotation:0}},{{x:{dx:.0f},y:{dy:.0f},rotation:{rr:.0f},transformOrigin:"50% 50%",duration:{dd:.2f},ease:"power1.in",immediateRender:false}},{f(tb+rnd.uniform(0,.4))});')
    tl(f'tl.to(".bb",{{opacity:0,duration:.3}},{f(tb)});')
    happy(tb, CUE["g4"] + 1.0); garm("L", 95, tb, .2); garm("L", 0, END("m5"), .3, "power2.inOut"); g_hop(tb + .05, 30)
    bunny_cheer(tb + .08, 1.2); b_hop(tb + .1, 40)
    th = T["hat"]; hw = mhat_world()
    garm("R", PAINT_ANG + 30, th - .2, .14, "power2.in"); garm("R", PAINT_ANG - 10, th - .06, .12, "power2.out"); garm("R", PAINT_ANG, th + .08, .2)
    tl(f'tl.set("#tr3",{{opacity:1}},{f(th)}); tl.fromTo("#tr3",{{attr:{{"stroke-dashoffset":1}}}},{{attr:{{"stroke-dashoffset":0}},duration:.3,ease:"power2.out",immediateRender:false}},{f(th)});')
    tl(f'tl.to("#tr3",{{attr:{{"stroke-dashoffset":-1}},duration:.3,ease:"power2.in"}},{f(th + .32)}); tl.set("#tr3",{{opacity:0}},{f(th + .64)});')
    tl(f'tl.set("#m-hat",{{opacity:1}},{f(th+.3)}); tl.fromTo("#m-hats",{{attr:{{transform:"scale(0.2)"}}}},{{attr:{{transform:"scale(1)"}},duration:.3,ease:"back.out(3)",immediateRender:false}},{f(th+.3)});')
    tl(f'tl.fromTo("#m-all",{{scaleY:1}},{{scaleY:.88,svgOrigin:"0 0",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(th+.3)});')
    sparkle_at(3, th + .3); look(-13, th, -12); blook(12, th + .1, -8)
    mtalk("m5", True); mlook(4, CUE["m5"], 3)
    tl(f'tl.to("#m-wing",{{rotation:-34,svgOrigin:"-24 -140",duration:.12,yoyo:true,repeat:5}},{f(CUE["m5"])});')
    # ===== RECAP: pills pop on each word, the sky / sun / leaves answer back
    g5 = CUE["g5"]; d5 = D["g5"]
    tl(f'tl.set("#recap",{{opacity:1}},{f(g5)}); tl.to("#recap",{{opacity:0,duration:.18}},{f(END("k4")+.25)});')
    for k, fr in enumerate((.46, .64, .82)):
        tt = g5 + d5 * fr
        tl(f'tl.fromTo("#pl{k}",{{opacity:0,scale:.4}},{{opacity:1,scale:1,duration:.22,ease:"back.out(2.4)",immediateRender:false}},{f(tt)});')
        tl(f'tl.fromTo("#pe{k}",{{opacity:.35}},{{opacity:1,duration:.08,immediateRender:false}},{f(CUE["k4"] + D["k4"] * (.12 + .3*k))});')
        sparkle_at(4 + k, tt)
    look(0, g5, -16); look(12, g5 + d5 * .64, -12); look(-13, g5 + d5 * .82, -8); look(0, CUE["k4"], 2)
    tl(f'tl.fromTo("#sunb",{{scale:1}},{{scale:1.12,svgOrigin:"0 0",duration:.15,yoyo:true,repeat:1,immediateRender:false}},{f(g5 + d5*.64)});')
    happy(CUE["k4"], END("k4")); bhappy(CUE["k4"], END("k4")); b_hop(CUE["k4"] + .1, 26); g_hop(CUE["k4"] + .1, 18)
    # ===== BYE
    by = CUE["x1"]
    word_in("wBye", by); word_out("wBye", DUR - .62)
    happy(by + .05, END("k5")); garm("L", 95, by + .1, .2)
    tl(f'tl.fromTo("#g-trunk",{{rotation:-46}},{{rotation:-14,svgOrigin:"0 -352",duration:.18,yoyo:true,repeat:5,immediateRender:false}},{f(by+.2)});')
    garm("L", 0, by + 1.4, .25, "power2.inOut")
    bhappy(CUE["k5"], END("k5")); barm("L", 95, CUE["k5"], .2); barm("L", 0, CUE["k5"] + .9, .25, "power2.inOut")
    # ===== LOOP RESET: hat sparkles away, Golu back to the frame-1 pose (left arm up, brush raised), card back
    lp = DUR - 1.0
    tl(f'tl.to("#rbow",{{opacity:0,duration:.5}},{f(lp-.2)});')
    tl(f'tl.to("#m-hats",{{attr:{{transform:"scale(0.2)"}},duration:.3,ease:"back.in(2)"}},{f(lp)}); tl.to("#m-hat",{{opacity:0,duration:.3}},{f(lp)});'); sparkle_at(3, lp)
    garm("L", 60, DUR - .45, .25); garm("R", PAINT_ANG, DUR - .45, .2); trunk(-30, DUR - .45, .2)
    tl(f'tl.to("#gwrap .pup",{{x:8,y:-12,duration:.2}},{f(DUR-.4)});')
    blook(0, DUR - .4, 0); mlook(0, DUR - .4, 0)
    word_in("wHook", DUR - .42)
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

def html():
    trunk_svg, canopy_svg = tree()
    tp = tip(PAINT_ANG)
    trails = (trail_path(0, tp, SKYT, "#2f8cff") + trail_path(1, tp, (SUN[0], SUN[1]), "#ffc51c", 140) +
              trail_path(2, tp, (CAN[0] + 40, CAN[1] - 20), "#2fcf5a", 200) + trail_path(3, tp, mhat_world(), "#ff5fa2", 120))
    build()
    mithu = f'<g filter="url(#f3d)"><g transform="translate({MI[0]},{MI[1]}) scale({MS})"><g id="mbob"><g id="mbody">{MITHU}</g></g></g></g>'
    golu = (f'<ellipse cx="{GX}" cy="{GY+8}" rx="150" ry="20" fill="#2a6a2a" opacity=".25"/>'
            f'<g id="pgolu" transform="translate({GX},{GY}) scale({GS})"><g id="rgolu"><g id="gsq"><g id="gwrap" filter="url(#f3d)">{GOLU}</g></g></g></g>')
    bunny = (f'<g id="pbunny" transform="translate({BUN[0]},{BUN[1]}) scale({BS})"><g id="rbunny"><g id="bsq"><g id="bsiti" transform="rotate(0)">'
             f'<g filter="url(#f3d)">{BUNNY}</g></g></g></g></g>')
    spk = (sparkle("sp0", *SKYT, 1.1) + sparkle("sp1", SUN[0], SUN[1], 1.1) + sparkle("sp2", CAN[0] + 40, CAN[1] - 20, 1.2) + sparkle("sp3", *mhat_world(), .8)
           + sparkle("sp4", *SKYT, .9) + sparkle("sp5", SUN[0], SUN[1], .9) + sparkle("sp6", CAN[0] + 40, CAN[1] - 20, .9))
    svg = f'''<svg id="world" viewBox="0 0 1080 1920" width="1080" height="1920" xmlns="http://www.w3.org/2000/svg">
<defs>{defs}</defs>
{sky()}
{sun()}
{rest_set(trunk_svg)}
{canopy_svg}
{mithu}
{golu}
{bunny}
{trails}
{swirls()}
{confetti()}
{spk}
</svg>'''
    css = """
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-latin-800-normal.woff2) format("woff2");font-weight:800}
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-devanagari-800-normal.woff2) format("woff2");font-weight:800;unicode-range:U+0900-097F,U+1CD0-1CF9,U+200C-200D,U+20A8,U+20B9,U+25CC,U+A830-A839,U+A8E0-A8FF}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#8fdcff}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Baloo2,sans-serif}
#cam{position:absolute;inset:0}
#punch{position:absolute;inset:0;transform-origin:50% 60%}
#world{position:absolute;inset:0}
#ovl{position:absolute;inset:0}
.word{position:absolute;left:120px;width:780px;top:384px;text-align:center;line-height:1.08;white-space:nowrap}
.word .card{display:inline-block;background:rgba(255,246,232,.94);border-radius:48px;padding:8px 36px 14px}
.word .hi{font-size:96px;font-weight:800;-webkit-text-stroke:16px #fff;paint-order:stroke fill;text-shadow:0 10px 0 rgba(20,20,60,.22)}
.word .en{font-size:62px;font-weight:800;-webkit-text-stroke:14px #fff;paint-order:stroke fill;margin-top:4px;text-shadow:0 8px 0 rgba(20,20,60,.22)}
.word .tag{font-size:40px;font-weight:800;color:#2e7d32;margin-top:6px}
.word .dots{height:44px;margin-top:6px}
.word .dots span{display:inline-block;width:34px;height:34px;border-radius:50%;margin:0 12px;background:#ad1457}
.badge{position:absolute;top:296px;left:120px;padding:10px 24px;border-radius:40px;background:rgba(255,255,255,.94);color:#1565c0;font-size:34px;font-weight:800;box-shadow:0 6px 0 rgba(20,20,60,.2)}
.ans{position:absolute;left:120px;width:780px;top:384px;text-align:center}
.ans .acard{display:inline-block;min-width:420px;background:rgba(255,248,236,.96);border:10px solid;border-radius:56px;padding:18px 44px 16px;box-shadow:0 10px 0 rgba(20,20,60,.22)}
.ans .sw{width:120px;height:120px;border-radius:50%;margin:0 auto 4px;box-shadow:inset -12px -14px 0 rgba(0,0,0,.14),inset 10px 10px 0 rgba(255,255,255,.35)}
.ans .ah{font-size:150px;font-weight:800;line-height:1.0;-webkit-text-stroke:14px #fff;paint-order:stroke fill;text-shadow:0 10px 0 rgba(20,20,60,.22)}
.ans .ae{font-size:84px;font-weight:800;line-height:1.05;-webkit-text-stroke:12px #fff;paint-order:stroke fill}
.recap{position:absolute;left:60px;width:960px;top:400px;display:flex;justify-content:center;gap:24px}
.pill{background:rgba(255,248,236,.96);border:9px solid;border-radius:40px;padding:6px 26px 10px;text-align:center;min-width:250px;box-shadow:0 8px 0 rgba(20,20,60,.2)}
.pill .ph{font-size:84px;font-weight:800;line-height:1.05}
.pill .pe{font-size:54px;font-weight:800;line-height:1.05}
"""
    fit = """
function fitWords(){ document.querySelectorAll('.word .card > div.hi, .word .card > div.en').forEach(function(el){
  var lim = 700;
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
