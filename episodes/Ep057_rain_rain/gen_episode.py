"""Golu & Dost Ep 57 — गोलू की कविता #16: बारिश, जाओ ना! | Rain Rain Go Away (traditional PD rhyme, our own Hindi verse + melody).
Set: Golu's courtyard आँगन (Ep46/50/55) on a grey winter-shower morning, seen from under a NEW wooden VERANDA canopy (छज्जा) across
the top of the frame — the cast stay dry; rain falls behind them in the open courtyard. NEW silent prop-character बादल भैया (sleepy grey
cloud). Rain stops -> FOG rolls in (thick behind the cast, light low bands in front) -> Golu fans with his ears (gag) -> Bunny asks
"मेरी बारी?", waits, sings "कोहरा-कोहरा, जाओ ना!" -> sun clears the fog, one puff stays on Mithu = hat #50 -> rainbow -> recap -> ball -> loop.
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
GOLU = GOLU.replace('id="g-worry" opacity="0"', 'id="g-worry" opacity="1"').replace('<g id="g-brow">', '<g id="g-brow" opacity="0">')
F3D = tsrc[tsrc.index('<filter id="f3d"'):tsrc.index('</filter>') + len('</filter>')]
MITHU = open(f"{HERE}/mithu_src.txt").read()
BUNNY = open(f"{HERE}/bunny_v2.svg.txt").read()
# rain drop that lands on the pom-pom of Golu's cap (never near his eyes — on the trunk it read as a tear)
POM = '<circle cx="0" cy="-624" r="34" fill="url(#gPom)"/>'
assert POM in GOLU
DROPG = ('<g id="g-drop"><g transform="translate(10,-660) scale(1.7) translate(-10,660)"><path d="M10,-700 q-22,32 0,44 q22,-12 0,-44Z" fill="#9fdcff" stroke="#3f8fd8" stroke-width="5"/>'
         '<ellipse cx="4" cy="-672" rx="5" ry="8" fill="#fff"/>'
         '<g id="g-splash" opacity="0"><path d="M-40,-660 l-18,-14 M40,-660 l18,-14 M-24,-672 l-8,-20 M24,-672 l8,-20" stroke="#7fc4f0" stroke-width="6" stroke-linecap="round"/></g></g></g>')
GOLU = GOLU.replace(POM, POM + DROPG, 1)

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
    rg("gRCloud", [(0, "#ffffff"), (.55, "#e6ebf5"), (1, "#bcc6da")], "40%", "30%", "80%"),
    rg("gFogP", [(0, "#ffffff"), (.6, "#f4f7fc"), (1, "#dde5f2")], "40%", "30%", "80%"),
    rg("gFog", [(0, "#ffffff"), (.6, "#ffffffcc"), (1, "#ffffff00")], "50%", "50%", "50%"),
    lg("gSkyD", [(0, "#8fc8f2"), (.55, "#cfe6f8"), (1, "#fff1d8")]),
    lg("gSkyR", [(0, "#7a87a8"), (.6, "#9aa6c0"), (1, "#c3c9d9")]),
    lg("gWallC", [(0, "#fff3de"), (1, "#f4d7ae")]),
    lg("gEave", [(0, "#e2735a"), (1, "#a8443a")]),
    lg("gFloor", [(0, "#f6dcb4"), (1, "#e0b483")]),
    lg("gDoor", [(0, "#5aa6e8"), (1, "#2f6fb8")]),
    lg("gWood", [(0, "#d99a5b"), (1, "#a8693a")]),
    lg("gWinC", [(0, "#cfe9ff"), (1, "#9fcff3")]),
    lg("gPot", [(0, "#c98a5e"), (1, "#8a5a36")]),
    lg("gCanU", [(0, "#a8693a"), (1, "#c98a4e")]),
    lg("gTileC", [(0, "#c7563f"), (1, "#e2735a")]),
])

# ---------------- layout (world coords; world zoom 1.2) ----------------
GX, GY, GS = 420, 1760, .8          # Golu standing
BUN = (800, 1640); BS = .64         # Bunny on her पीढ़ा
MI = (185, 1120); MS = .7
HAT = (MI[0] + 14 * MS, MI[1] - 260 * MS)
Z, X0, Y0 = 1.2, 90, 340
def SC(x, y): return ((x - X0) * Z, (y - Y0) * Z)
CAN_Y = 742                          # veranda beam bottom (world) -> screen ~482
def tipw(r):
    a = math.radians(r); x, y = 70, 84
    return (GX + GS * (x * math.cos(a) - y * math.sin(a)), GY + GS * (x * math.sin(a) + y * math.cos(a) - 352))
BALL0 = (650, 1716); BALL1 = (585, 1728)
CLOUD = (640, 900)

# ---------------- set ----------------
def courtyard():
    sun_rays = "".join(f'<path d="M0,-96 L10,-122 L-10,-122Z" fill="#fff0b8" transform="rotate({a})"/>' for a in range(0, 360, 30))
    sun = (f'<g id="sunG" opacity="0"><g transform="translate(740,860) scale(.5)"><g id="sunY"><circle r="220" fill="url(#gGlowS)"/><g id="sunr">{sun_rays}</g><circle r="86" fill="url(#gSunG)"/>'
           '<path d="M-30,-8 q10,-10 20,0 M12,-8 q10,-10 20,0" stroke="#b5651d" stroke-width="7" fill="none" stroke-linecap="round"/>'
           '<path d="M-20,20 q20,18 40,0" stroke="#b5651d" stroke-width="7" fill="none" stroke-linecap="round"/>'
           '<ellipse cx="-46" cy="14" rx="12" ry="7" fill="#ff9a7a" opacity=".6"/><ellipse cx="46" cy="14" rx="12" ry="7" fill="#ff9a7a" opacity=".6"/></g></g></g>')
    rb = "".join(f'<path d="M120,1010 A{r},{r} 0 0 1 {120+2*r},1010" stroke="{c}" stroke-width="16" fill="none"/>' for r, c in
                 [(330, "#ff6b6b"), (314, "#ffa94d"), (298, "#ffe066"), (282, "#69db7c"), (266, "#4dabf7"), (250, "#9775fa")])
    rainbow = f'<g id="rbow" opacity="0" filter="url(#fblurS)">{rb}</g>'
    far = ('<g filter="url(#fblurH)"><ellipse cx="220" cy="1040" rx="520" ry="120" fill="url(#gHillA)"/><ellipse cx="900" cy="1050" rx="480" ry="130" fill="url(#gHillA)"/>'
           '<circle cx="840" cy="930" r="90" fill="url(#gTree)"/><circle cx="930" cy="960" r="70" fill="url(#gTree)"/><circle cx="760" cy="975" r="60" fill="url(#gTree)"/></g>')
    wall = ('<rect x="0" y="1010" width="1080" height="440" fill="url(#gWallC)"/>'
            '<rect x="0" y="1010" width="1080" height="20" fill="#e9c79a" opacity=".6"/>'
            '<path d="M-20,1022 L1100,1022 L1100,980 Q540,968 -20,980Z" fill="url(#gEave)"/>'
            + "".join(f'<path d="M{x},984 q20,-12 40,0" stroke="#c7563f" stroke-width="5" fill="none"/>' for x in range(-10, 1100, 40)) +
            '<path d="M-20,1020 L1100,1020" stroke="#ffe2c0" stroke-width="5" opacity=".7"/>'
            '<rect x="372" y="1090" width="150" height="150" rx="18" fill="#8a5a30"/><rect x="384" y="1102" width="126" height="126" rx="12" fill="url(#gWinC)"/>'
            '<path d="M447,1102 V1228" stroke="#8a5a30" stroke-width="8"/>'
            '<rect x="352" y="1084" width="22" height="162" rx="8" fill="#3f8ef0"/><rect x="520" y="1084" width="22" height="162" rx="8" fill="#3f8ef0"/>'
            '<rect x="812" y="1120" width="176" height="330" rx="70" fill="#9a6a3a"/><rect x="826" y="1136" width="148" height="314" rx="60" fill="url(#gDoor)"/>'
            '<path d="M900,1140 V1450" stroke="#2a5fa0" stroke-width="6"/><circle cx="885" cy="1300" r="8" fill="#ffd24a"/><circle cx="915" cy="1300" r="8" fill="#ffd24a"/>'
            + "".join(f'<path d="M{x},1122 q-9,22 0,40 q9,-18 0,-40Z" fill="#4cb35a"/><circle cx="{x}" cy="1118" r="8" fill="#ff9a1a"/>' for x in range(822, 990, 24)) +
            '<rect x="0" y="1440" width="1080" height="16" fill="#d9b07e"/>')
    floor = ('<rect x="0" y="1450" width="1080" height="560" fill="url(#gFloor)"/>'
             + "".join(f'<path d="M{540 + (x-540)*0.55:.0f},1456 L{x},2000" stroke="#d6a876" stroke-width="3" opacity=".55"/>' for x in range(-600, 1700, 180)) +
             "".join(f'<path d="M0,{y} H1080" stroke="#d6a876" stroke-width="3" opacity=".5"/>' for y in (1520, 1620, 1760, 1950)) +
             # wet strip beyond the veranda (near the wall) with puddles
             '<g id="wet"><rect x="0" y="1452" width="1080" height="62" fill="#b9a8a0" opacity=".35"/>'
             '<ellipse cx="300" cy="1486" rx="120" ry="16" fill="#a9c4e0" opacity=".75"/><ellipse cx="700" cy="1492" rx="90" ry="13" fill="#a9c4e0" opacity=".75"/>'
             '<ellipse cx="980" cy="1484" rx="70" ry="11" fill="#a9c4e0" opacity=".7"/></g>')
    pole = ('<ellipse cx="185" cy="1468" rx="40" ry="10" fill="#6e6aa0" opacity=".25"/><rect x="175" y="1126" width="20" height="342" rx="8" fill="url(#gWood)"/>'
            '<rect x="155" y="1122" width="60" height="16" rx="8" fill="#a8693a"/><rect x="173" y="1440" width="24" height="30" rx="6" fill="#8a5a30"/>')
    plant = ('<g transform="translate(270,1450)"><ellipse cx="0" cy="8" rx="44" ry="9" fill="#6e6aa0" opacity=".22"/><path d="M-34,-44 L34,-44 L26,6 L-26,6Z" fill="url(#gPot)"/>'
             '<rect x="-38" y="-52" width="76" height="14" rx="6" fill="#b07a52"/>'
             '<g id="tulsi"><ellipse cx="0" cy="-92" rx="34" ry="42" fill="url(#gPlant)"/><ellipse cx="-22" cy="-70" rx="20" ry="18" fill="url(#gPlant)"/><ellipse cx="22" cy="-72" rx="20" ry="18" fill="url(#gPlant)"/>'
             '<circle cx="-8" cy="-120" r="5" fill="#b06ad0"/><circle cx="10" cy="-112" r="4" fill="#b06ad0"/></g></g>')
    return (f'<rect y="-10" width="1080" height="1100" fill="url(#gSkyD)"/>{rainbow}{sun}'
            f'<rect id="skyR" y="-10" width="1080" height="1100" fill="url(#gSkyR)"/>'
            f'{cloud("cl0", 210, 840, .6)}{rcloud()}{far}{wall}{floor}{plant}{pole}')

def rcloud():
    """बादल भैया: friendly light-grey cloud, sleepy face (silent)."""
    x, y = CLOUD
    puffs = "".join(f'<ellipse cx="{dx}" cy="{dy}" rx="{r*1.2:.0f}" ry="{r}" fill="url(#gRCloud)"/>' for dx, dy, r in
                    [(-120, 18, 58), (-50, -26, 78), (52, -34, 84), (128, 14, 60), (0, 34, 66)])
    face = ('<g id="rc-closed"><path d="M-62,6 q20,16 40,0 M24,6 q20,16 40,0" stroke="#5a6a8a" stroke-width="8" fill="none" stroke-linecap="round"/></g>'
            '<g id="rc-open" opacity="0"><circle cx="-42" cy="4" r="12" fill="#4a5a7a"/><circle cx="44" cy="4" r="12" fill="#4a5a7a"/><circle cx="-38" cy="0" r="4" fill="#fff"/><circle cx="48" cy="0" r="4" fill="#fff"/></g>'
            '<ellipse cx="-80" cy="30" rx="16" ry="9" fill="#ffb3c6" opacity=".7"/><ellipse cx="82" cy="30" rx="16" ry="9" fill="#ffb3c6" opacity=".7"/>'
            '<path id="rc-smile" d="M-14,36 q14,12 28,0" stroke="#5a6a8a" stroke-width="7" fill="none" stroke-linecap="round"/>'
            '<ellipse id="rc-yawn" cx="0" cy="40" rx="14" ry="16" fill="#6a5a8a" opacity="0"/>')
    return (f'<g transform="translate({x},{y})"><g id="rcloud"><g id="rcs">{puffs}'
            '<ellipse cx="-40" cy="-60" rx="50" ry="16" fill="#fff" opacity=".6"/>'
            f'{face}</g></g></g>')

def rain_layer():
    """streaks falling in the open courtyard (behind the cast), clipped to the open area."""
    st = ""
    for i in range(90):
        x = (i * 137 + 23) % 1120 - 20; y = 740 + (i * 263) % 760; L = 34 + (i % 4) * 8
        st += f'<path d="M{x},{y} l-8,{L}" stroke="#eef4ff" stroke-width="{4 + i % 2}" stroke-linecap="round" opacity="{.7 + (i % 3) * .1:.2f}"/>'
    two = f'<g>{st}</g><g transform="translate(0,-760)">{st}</g>'
    ripples = "".join(f'<ellipse class="rip" id="rp{k}" cx="{x}" cy="{y}" rx="26" ry="5" fill="none" stroke="#ffffff" stroke-width="3" opacity="0"/>'
                      for k, (x, y) in enumerate([(260, 1488), (340, 1482), (690, 1494), (730, 1488), (960, 1484), (150, 1480)]))
    return (f'<g id="rainA"><g clip-path="url(#clipRain)"><g id="rain">{two}</g></g>{ripples}</g>')

def fog_back():
    blobs = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="url(#gFog)"/>' for x, y, rx, ry in
                    [(150, 1080, 380, 230), (560, 1010, 420, 260), (960, 1100, 380, 240), (320, 1320, 420, 220), (800, 1340, 420, 230), (540, 1180, 520, 200)])
    return f'<g id="fogB" opacity="0"><g id="fogBx" filter="url(#fblurF)">{blobs}</g></g>'
def fog_front():
    blobs = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="url(#gFog)"/>' for x, y, rx, ry in
                    [(200, 1770, 360, 90), (620, 1800, 420, 100), (1000, 1760, 320, 90)])
    return f'<g id="fogF" opacity="0"><g id="fogFx" filter="url(#fblurF)">{blobs}</g></g>'

def canopy():
    """wooden veranda canopy across the top (in front of everything in the world)."""
    tiles = "".join(f'<path d="M{x},{CAN_Y-150} q36,-22 72,0 v-70 q-36,-22 -72,0Z" fill="url(#gTileC)" opacity=".95"/>' for x in range(-30, 1120, 72))
    beams = "".join(f'<rect x="{x}" y="300" width="26" height="{CAN_Y-300-40}" fill="#9a5f30" opacity=".9"/>' for x in range(40, 1100, 220))
    drips = "".join(f'<path d="M{x},{CAN_Y+4} q-8,14 0,20 q8,-6 0,-20Z" fill="#cfeaff" stroke="#7fb4e0" stroke-width="2"/>' for x in range(70, 1080, 130))
    return (f'<g id="canopy"><rect x="0" y="300" width="1080" height="{CAN_Y-300}" fill="url(#gCanU)"/>{beams}{tiles}'
            f'<rect x="-10" y="{CAN_Y-46}" width="1100" height="46" rx="8" fill="#b8763e"/><rect x="-10" y="{CAN_Y-46}" width="1100" height="10" fill="#e2a868" opacity=".8"/>'
            f'<path d="M0,{CAN_Y} H1080" stroke="#7a4a22" stroke-width="5"/><g id="drips">{drips}</g></g>')
def falling_drop():
    return ('<g transform="scale(1.6)"><path d="M0,-26 q-16,24 0,32 q16,-8 0,-32Z" fill="#9fdcff" stroke="#3f8fd8" stroke-width="4"/>'
            '<ellipse cx="-5" cy="-6" rx="4" ry="6" fill="#fff"/></g>')
def ball_svg():
    return ('<ellipse cx="0" cy="22" rx="30" ry="6" fill="#6e6aa0" opacity=".25"/><g id="ballr"><circle r="26" fill="#ff5a4e"/>'
            '<path d="M-26,0 Q0,-12 26,0" stroke="#ffd23f" stroke-width="8" fill="none"/><path d="M-22,12 Q0,2 22,12" stroke="#3fa9f5" stroke-width="6" fill="none"/>'
            '<ellipse cx="-9" cy="-12" rx="7" ry="4" fill="#fff" opacity=".6"/></g>')
def fogpuff(s=1.0):
    return (f'<g transform="scale({s})"><ellipse cx="-26" cy="4" rx="30" ry="22" fill="url(#gFogP)" stroke="#a9bbdc" stroke-width="3"/>'
            '<ellipse cx="22" cy="2" rx="32" ry="24" fill="url(#gFogP)" stroke="#a9bbdc" stroke-width="3"/>'
            '<ellipse cx="0" cy="-16" rx="30" ry="24" fill="url(#gFogP)" stroke="#a9bbdc" stroke-width="3"/>'
            '<ellipse cx="0" cy="8" rx="44" ry="16" fill="url(#gFogP)"/><ellipse cx="-8" cy="-22" rx="12" ry="6" fill="#fff"/></g>')

def pidha(x, y, w=150):
    return (f'<g><ellipse cx="{x}" cy="{y+56}" rx="{w*.62:.0f}" ry="12" fill="#6e6aa0" opacity=".25"/>'
            f'<rect x="{x-w/2+14:.0f}" y="{y+8}" width="16" height="48" rx="6" fill="#8a5a30"/><rect x="{x+w/2-30:.0f}" y="{y+8}" width="16" height="48" rx="6" fill="#8a5a30"/>'
            f'<rect x="{x-w/2:.0f}" y="{y-6}" width="{w}" height="24" rx="10" fill="url(#gWood)"/><path d="M{x-w/2+14:.0f},{y+2} h{w-28}" stroke="#f0c088" stroke-width="4" opacity=".7"/></g>')

WORDS = [
    ("wRain", ["बारिश!"], ["Rain!"], "#1565c0"),
    ("wSing", ["चलो, गाएँ!"], ["Let's sing!"], "#6a1fc2"),
    ("wV1", ["बादल भैया, जाओ ना!"], ["Cloud, please go away!"], "#455a8a"),
    ("wV2", ["फिर किसी दिन आओ ना!"], ["Come again another day!"], "#455a8a"),
    ("wV3", ["हमें है बाहर खेलना,"], ["We want to play outside,"], "#2e7d32"),
    ("wV4", ["धूप में गेंद उछालना!"], ["Toss the ball in the sun!"], "#e65100"),
    ("wE1", ["बारिश, जाओ ना!"], ["Rain, rain, go away,"], "#1565c0"),
    ("wE2", ["फिर किसी दिन आओ ना!"], ["Come again another day."], "#1565c0"),
    ("wE3", ["बारिश, जाओ ना!"], ["Rain, rain, go away,"], "#1565c0"),
    ("wE4", ["फिर किसी दिन आओ ना!"], ["Come again another day!"], "#1565c0"),
    ("wStop", ["बारिश रुक गई!"], ["The rain stopped!"], "#2e7d32"),
    ("wFog", ["कोहरा!"], ["Fog!"], "#5c6bc0"),
    ("wFlap", ["फड़-फड़!"], ["Flap! Flap!"], "#c2185b"),
    ("wTurn", ["मेरी बारी?"], ["My turn?"], "#00838f"),
    ("wFogGo", ["कोहरा, जाओ ना!"], ["Fog, fog, go away!"], "#5c6bc0"),
    ("wHat", ["बादल टोपी!"], ["Cloud hat!"], "#2e7d32"),
    ("wSun", ["धूप!"], ["Sun!"], "#e65100"),
    ("wPlay", ["चलो खेलें!"], ["Let's play!"], "#c2185b"),
    ("wYou", ["बारिश या धूप?"], ["Rain or sun?"], "#c2185b"),
    ("wBye", ["कल फिर मिलेंगे!"], ["See you tomorrow!"], "#6a1fc2"),
]
PILLS = [("बारिश", "Rain", "#1565c0"), ("कोहरा", "Fog", "#5c6bc0"), ("धूप", "Sun", "#e65100")]
def overlays():
    w = '<div class="badge">गोलू की कविता #16 · Golu\'s Rhymes</div>'
    for i, his, ens, hc in WORDS:
        w += (f'<div class="word" id="{i}"><div class="card">' + "".join(f'<div class="hi" style="color:{hc}">{h}</div>' for h in his)
              + "".join(f'<div class="en" style="color:#1565c0">{e}</div>' for e in ens) + '</div></div>')
    w += '<div class="pills" id="pills">' + "".join(f'<div class="pill" id="pl{k}"><div class="ph" style="color:{c}">{h}</div><div class="pe">{e}</div></div>' for k, (h, e, c) in enumerate(PILLS)) + '</div>'
    return w

# Mithu's hat #50 = the last little FOG PUFF
HATG = f'<g id="m-hat"><g transform="translate(14,-260) scale(1.45)">{fogpuff()}</g></g>'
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
    return [CUE[lid] + D[lid] * (i + .2) / n for i in range(n)]
def sing_sway(t0, t1, a=4):
    n = max(1, int((t1 - t0) / BEAT))
    tl(f'tl.fromTo("#lean",{{attr:{{transform:"rotate({-a})"}}}},{{attr:{{transform:"rotate({a})"}},duration:{BEAT},yoyo:true,repeat:{n-1},ease:"sine.inOut",immediateRender:false}},{f(t0)}); tl.to("#lean",{{attr:{{transform:"rotate(0)"}},duration:.25}},{f(t0+n*BEAT)});')
def bsway(t0, t1, a=5):
    n = max(1, int((t1 - t0) / BEAT))
    tl(f'tl.fromTo("#bsiti",{{attr:{{transform:"rotate({a})"}}}},{{attr:{{transform:"rotate({-a})"}},duration:{BEAT},yoyo:true,repeat:{n-1},ease:"sine.inOut",immediateRender:false}},{f(t0)}); tl.to("#bsiti",{{attr:{{transform:"rotate(0)"}},duration:.25}},{f(t0+n*BEAT)});')
def cl_eyes(t, open_):
    tl(f'tl.set("#rc-open",{{opacity:{1 if open_ else 0}}},{f(t)}); tl.set("#rc-closed",{{opacity:{0 if open_ else 1}}},{f(t)});')

def build():
    tl('gsap.set(".word",{opacity:0,scale:.3}); gsap.set(".spk",{opacity:0}); gsap.set(".pill",{opacity:0}); gsap.set("#pills",{opacity:0});')
    tl('gsap.set("#g-trunk",{svgOrigin:"0 -352",rotation:-30}); gsap.set("#g-ear",{svgOrigin:"-90 -380"}); gsap.set("#g-ear2",{svgOrigin:"90 -380"});')
    tl('gsap.set("#b-earL",{svgOrigin:"-40 -300"}); gsap.set("#b-earR",{svgOrigin:"44 -300"}); gsap.set("#cam",{transformOrigin:"0px 0px"});')
    tl('gsap.set("#m-hat",{opacity:0}); gsap.set("#b-stars",{opacity:0}); gsap.set("#g-drop",{opacity:0}); gsap.set("#fdrop",{opacity:1,attr:{transform:"translate(428,850)"}});')
    nb = int(DUR / BEAT)
    tl(f'tl.to("#g-body",{{scaleY:.955,scaleX:1.022,svgOrigin:"0 0",duration:{BEAT/2},yoyo:true,repeat:{nb*2-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#g-head",{{y:8,rotation:2,svgOrigin:"0 -240",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.1);')
    tl(f'tl.to("#m-wing",{{rotation:-6,svgOrigin:"-24 -140",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#mbob",{{y:-8,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.2);')
    tl(f'tl.to("#b-head",{{rotation:3,svgOrigin:"0 -150",duration:{BEAT},yoyo:true,repeat:{nb-3},ease:"sine.inOut"}},0.15);')
    tl(f'tl.to("#sunr",{{rotation:30,svgOrigin:"0 0",duration:{DUR},ease:"none"}},0);')
    tl(f'tl.fromTo("#cl0",{{x:0}},{{x:40,duration:{DUR},ease:"none"}},0);')
    tl(f'tl.fromTo("#tulsi",{{rotation:-2}},{{rotation:2,transformOrigin:"50% 100%",duration:1.4,yoyo:true,repeat:{int(DUR/1.4)},ease:"sine.inOut"}},0);')
    tl(f'tl.fromTo("#rcs",{{y:0}},{{y:-8,duration:1.0,yoyo:true,repeat:{int(DUR)-1},ease:"sine.inOut"}},0);')
    # ---- weather states: rain (0 .. stop), fog (fog .. sun), sun
    stop, fog, sun = T["stop"], T["fog"], T["sun"]
    tl(f'tl.fromTo("#rain",{{y:0}},{{y:760,duration:.55,ease:"none",repeat:{int(stop/.55)+1},immediateRender:false}},0);')
    tl(f'tl.to("#rainA",{{opacity:0,duration:1.2,ease:"power1.in"}},{f(stop-1.0)});')
    for k in range(6):   # puddle ripples while raining
        t = .1 + k * .27
        while t < stop - .5:
            tl(f'tl.fromTo("#rp{k}",{{opacity:.9,scale:.3}},{{opacity:0,scale:1.4,transformOrigin:"50% 50%",duration:.6,ease:"power1.out",immediateRender:false}},{f(t)});')
            t += 1.6
    tl(f'tl.fromTo("#drips",{{y:0,opacity:1}},{{y:14,opacity:.2,duration:.5,ease:"power1.in",repeat:{int(stop/.5)},immediateRender:false}},0); tl.to("#drips",{{opacity:0,duration:.3}},{f(stop)});')
    # cloud acting through the song: blink, yawn, drift away
    cl_eyes(T["song"] + .3, True); cl_eyes(T["song"] + .45, False)
    cl_eyes(CUE["v2"] + .2, True); cl_eyes(CUE["v3"] + .1, False)
    tl(f'tl.set("#rc-yawn",{{opacity:1}},{f(T["eng"])}); tl.set("#rc-smile",{{opacity:0}},{f(T["eng"])}); tl.fromTo("#rc-yawn",{{scaleY:.4}},{{scaleY:1.2,transformOrigin:"50% 0%",duration:.5,yoyo:true,repeat:1,immediateRender:false}},{f(T["eng"])});')
    tl(f'tl.set("#rc-yawn",{{opacity:0}},{f(T["eng"]+1.1)}); tl.set("#rc-smile",{{opacity:1}},{f(T["eng"]+1.1)});')
    tl(f'tl.fromTo("#rcs",{{scaleX:1}},{{scaleX:1.06,scaleY:.94,transformOrigin:"50% 50%",duration:.3,yoyo:true,repeat:1,immediateRender:false}},{f(T["eng"]+.1)});')
    tl(f'tl.to("#rcloud",{{x:620,y:-40,duration:{stop - CUE["e3"]:.2f},ease:"power1.in"}},{f(CUE["e3"])});')
    cl_eyes(CUE["e3"] + .2, True)
    # sky: grey -> (fog) -> clear
    tl(f'tl.to("#skyR",{{opacity:.35,duration:1.0}},{f(stop-.6)}); tl.to("#skyR",{{opacity:0,duration:1.2}},{f(sun)});')
    tl(f'tl.to("#wash",{{opacity:.05,duration:1.0}},{f(stop-.6)}); tl.to("#wash",{{opacity:0,duration:1.0}},{f(sun)});')
    tl(f'tl.to("#sunG",{{opacity:1,duration:1.0}},{f(sun)}); tl.fromTo("#sunY",{{y:60}},{{y:0,duration:1.4,ease:"power2.out",immediateRender:false}},{f(sun)});')
    tl(f'tl.to("#warm",{{opacity:.14,duration:1.2}},{f(sun)}); tl.to("#rbow",{{opacity:.6,duration:1.2}},{f(CUE["g6"])});')
    tl(f'tl.to("#wet",{{opacity:.35,duration:2}},{f(sun+1)});')
    # fog rolls in from the left, swirls on the ear flaps, then the sun clears it to the right
    tl(f'tl.fromTo("#fogBx",{{x:-1100}},{{x:0,duration:1.4,ease:"power2.out",immediateRender:false}},{f(fog)}); tl.to("#fogB",{{opacity:.92,duration:1.0}},{f(fog)});')
    tl(f'tl.fromTo("#fogFx",{{x:-1100}},{{x:0,duration:1.6,ease:"power2.out",immediateRender:false}},{f(fog+.2)}); tl.to("#fogF",{{opacity:.45,duration:1.0}},{f(fog+.2)});')
    fl = T["flap"]
    tl(f'tl.to("#fogBx",{{x:40,duration:.2,yoyo:true,repeat:5,ease:"sine.inOut"}},{f(fl)}); tl.to("#fogFx",{{x:-30,duration:.2,yoyo:true,repeat:5,ease:"sine.inOut"}},{f(fl)});')
    fo = T["fogout"]
    tl(f'tl.to("#fogBx",{{x:1200,duration:1.8,ease:"power2.in"}},{f(fo)}); tl.to("#fogB",{{opacity:0,duration:1.6}},{f(fo+.3)});')
    tl(f'tl.to("#fogFx",{{x:1200,duration:1.6,ease:"power2.in"}},{f(fo+.1)}); tl.to("#fogF",{{opacity:0,duration:1.4}},{f(fo+.3)});')

    # ===== HOOK: drop falls from the canopy edge onto the trunk tip
    tl('gsap.set("#gwrap .pup",{x:6,y:-16}); gsap.set(".bpup",{x:-12,y:-6}); gsap.set(".mpup",{x:4,y:-4});')
    tl('gsap.set("#wRain",{opacity:1,scale:.92}); tl.to("#wRain",{scale:1,duration:.3,ease:"back.out(3)"},0.02);')
    px, py = GX + 10 * GS, GY - 700 * GS
    tl(f'tl.set("#g-drop",{{opacity:0}},0.001); tl.set("#fdrop",{{opacity:1}},0.001);')
    tl(f'tl.fromTo("#fdrop",{{attr:{{transform:"translate({px:.0f},850)"}}}},{{attr:{{transform:"translate({px:.0f},{py+20:.0f})"}},duration:.28,ease:"power2.in",immediateRender:false}},0.001);')
    tl(f'tl.set("#fdrop",{{opacity:0}},0.29); tl.set("#g-drop",{{opacity:1}},0.29);')
    tl('tl.fromTo("#g-splash",{opacity:1},{opacity:0,duration:.35,immediateRender:false},0.29);')
    tl('tl.fromTo("#g-capi",{scaleY:1},{scaleY:.9,svgOrigin:"0 -490",duration:.08,yoyo:true,repeat:1,immediateRender:false},0.29);')
    tl(f'tl.fromTo("#lean",{{attr:{{transform:"rotate(0)"}}}},{{attr:{{transform:"rotate(-3)"}},duration:.12,yoyo:true,repeat:1,immediateRender:false}},0.3);')
    tl('tl.to("#gwrap .pup",{scaleY:.1,transformOrigin:"50% 50%",duration:.05,yoyo:true,repeat:1},0.32);')
    ears(.35, -14, .3)
    # drop slides off the trunk at the end of m1
    tl(f'tl.to("#g-drop",{{x:-150,y:90,opacity:0,duration:.45,ease:"power2.in"}},{f(CUE["m1"]+.3)});')
    word_out("wRain", END("m1") + .05)
    mtalk("m1"); mlook(3, CUE["m1"], 2)
    tl(f'tl.fromTo("#m-all",{{x:0}},{{x:5,duration:.05,yoyo:true,repeat:7,immediateRender:false}},{f(CUE["m1"])});')   # shakes drops off
    # g1: sad glance at the ball, then brightens
    look(13, CUE["g1"], 10); blook(-12, CUE["g1"], 6)
    tb = CUE["g1"] + D["g1"] * .45
    tl(f'tl.set("#g-worry",{{opacity:0}},{f(tb)}); tl.set("#g-brow",{{opacity:1}},{f(tb)});')
    ears(tb, 0, .3); look(0, tb, 4); happy(tb + .1, END("g1") + .2)
    garm("L", 70, tb, .25); garm("R", -70, tb + .06, .25); garm("L", 0, END("g1") + .2, .3, "power2.inOut"); garm("R", 0, END("g1") + .26, .3, "power2.inOut")
    card("wSing", tb, END("g1") + .2)
    # ===== HINDI VERSE: Golu sings to the cloud
    for lid, wid in (("v1", "wV1"), ("v2", "wV2"), ("v3", "wV3"), ("v4", "wV4")):
        card(wid, CUE[lid], (CUE["m2"] if lid == "v1" else END(lid)) + .15)
    trunk(-44, CUE["v1"], .3, "power2.out"); look(4, CUE["v1"], -16); ears(CUE["v1"], -8)
    sing_sway(CUE["v1"], END("v4"), 4)
    mtalk("m2"); mlook(4, CUE["m2"], -4)
    tl(f'tl.fromTo("#mbody",{{scale:1}},{{scale:1.06,svgOrigin:"0 -100",duration:.25,yoyo:true,repeat:1,immediateRender:false}},{f(CUE["m2"])});')
    trunk(-30, CUE["v2"], .3, "sine.inOut"); look(-4, CUE["v2"], -12)
    look(13, CUE["v3"], 10); blook(-12, CUE["v3"], 4)   # glance at the ball
    trunk(-46, CUE["v4"], .15); trunk(-26, CUE["v4"] + .35, .2); trunk(-46, CUE["v4"] + .7, .15); trunk(-30, CUE["v4"] + 1.05, .25)   # toss mime
    look(0, CUE["v4"], -6); happy(CUE["v4"] + .3, END("v4"))
    bsway(CUE["v1"], END("v4"), 4)
    # ===== ENGLISH VERSE (kids x2) — cloud yawns, drifts away, rain thins
    for lid, wid in (("e1", "wE1"), ("e2", "wE2"), ("e3", "wE3"), ("e4", "wE4")):
        card(wid, CUE[lid], END(lid) + .12)
    sing_sway(CUE["e1"], END("e4"), 5); bsway(CUE["e1"], END("e4"), 6)
    garm("L", 60, CUE["e1"], .25); garm("L", 0, CUE["e2"], .3, "power2.inOut")
    garm("R", -60, CUE["e3"], .25); garm("R", 0, CUE["e4"], .3, "power2.inOut")
    look(6, CUE["e3"], -16); blook(-4, CUE["e3"], -8); mlook(5, CUE["e3"], -5)
    tl(f'tl.to("#m-wing",{{rotation:-30,svgOrigin:"-24 -140",duration:.12,yoyo:true,repeat:5}},{f(CUE["e4"])});')
    # g2: rain stopped — hop
    card("wStop", CUE["g2"], END("g2") + .15); happy(CUE["g2"], END("g2") + .2); g_hop(CUE["g2"] + .05, 30); b_hop(CUE["g2"] + .12, 36)
    # ===== FOG
    look(-13, fog + .2, -4); blook(-12, fog + .3, -2); mlook(-5, fog + .3, 0)
    tl(f'tl.to(".bpup",{{scale:1.15,transformOrigin:"50% 50%",duration:.1}},{f(CUE["g3"])}); tl.to(".bpup",{{scale:1,transformOrigin:"50% 50%",duration:.2}},{f(END("g3")+.4)});')
    card("wFog", CUE["g3"], END("m4") + .15)
    tl(f'tl.fromTo("#rgolu",{{y:0}},{{y:-16,duration:.12,yoyo:true,repeat:1,immediateRender:false}},{f(CUE["g3"])});')
    look(-8, CUE["g3"], 0)
    mtalk("m4"); mlook(-4, CUE["m4"], 3)
    tl(f'tl.to(".mpup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:3}},{f(CUE["m4"]+.2)});')
    # g4: ear fans
    card("wFlap", fl, END("g4") + .2)
    for j in range(6):
        t = fl + j * .2
        tl(f'tl.to("#g-ear",{{rotation:-30,duration:.1,yoyo:true,repeat:1,ease:"sine.inOut"}},{f(t)}); tl.to("#g-ear2",{{rotation:30,duration:.1,yoyo:true,repeat:1,ease:"sine.inOut"}},{f(t+.06)});')
    tl(f'tl.set("#g-worry",{{opacity:1}},{f(END("g4"))}); tl.set("#g-brow",{{opacity:0}},{f(END("g4"))}); tl.set("#g-worry",{{opacity:0}},{f(CUE["g5"]-.5)}); tl.set("#g-brow",{{opacity:1}},{f(CUE["g5"]-.5)});')
    # ===== PATIENCE: Bunny taps twice, reaches, stops, paw up
    ft = T["taps"]
    for j in range(2):
        tl(f'tl.fromTo("#b-foot",{{rotation:0}},{{rotation:-14,svgOrigin:"10 -8",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(ft+j*.2)});')
    barm("R", -110, CUE["b1"], .25); blook(-12, CUE["b1"], -4)
    tl(f'tl.to("#b-armR",{{rotation:-122,svgOrigin:"60 -148",duration:.14,yoyo:true,repeat:3,ease:"sine.inOut"}},{f(CUE["b1"]+.3)});')
    card("wTurn", CUE["b1"], END("b1") + .3); look(13, CUE["b1"], 2)
    g5 = CUE["g5"]
    g_nod(g5 - .5); g_nod(g5 - .15); barm("R", 0, g5 + .3, .25, "power2.inOut"); happy(g5, END("g5"))
    # b2: Bunny sings, sun starts warming, fog leaves
    card("wFogGo", CUE["b2"], END("k1") + .15); bsway(CUE["b2"], END("k1"), 7)
    barm("L", 100, CUE["b2"], .25); barm("L", 0, END("b2"), .3, "power2.inOut"); bhappy(CUE["k1"], END("k1"))
    sing_sway(CUE["k1"], END("k1"), 4); look(13, CUE["b2"], 0)
    # last fog puff floats onto Mithu's crown
    ht = T["hat"]
    fly("#fpuff", ht - .9, (520, 1180), (HAT[0], HAT[1] - 40), 0, 0, .9, 1.45 * MS, .9, hide=False, mid=(300, 1000))
    tl(f'tl.to("#fpuff",{{attr:{{transform:"{tfr(HAT[0], HAT[1], 0, 1.45*MS)}"}},duration:.12}},{f(ht)}); tl.set("#fpuff",{{opacity:0}},{f(ht+.12)}); tl.set("#m-hat",{{opacity:1}},{f(ht+.12)});')
    tl(f'tl.fromTo("#m-all",{{scaleY:1}},{{scaleY:.88,svgOrigin:"0 0",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(ht+.12)});')
    sparkle_at(0, ht + .1); mlook(-2, ht - .6, -5)
    mtalk("m5"); card("wHat", CUE["m5"], END("m5") + .15); mlook(3, CUE["m5"], 4)
    tl(f'tl.to("#mbody",{{scale:1.06,svgOrigin:"0 -100",duration:.25,yoyo:true,repeat:1,ease:"sine.inOut"}},{f(CUE["m5"])});')
    look(-13, CUE["m5"], -6); happy(CUE["m5"] + .3, END("m5"))
    # ===== SUN
    card("wSun", CUE["g6"], END("m6") + .15); sparkle_at(1, CUE["g6"] + .1)
    look(13, CUE["g6"], -16); garm("L", 110, CUE["g6"], .25); garm("R", -110, CUE["g6"] + .07, .25)
    garm("L", 0, END("g6") + .2, .3, "power2.inOut"); garm("R", 0, END("g6") + .27, .3, "power2.inOut"); g_hop(CUE["g6"] + .1, 26)
    bunny_cheer(CUE["g6"] + .15, .8); mtalk("m6"); mlook(5, CUE["m6"], -5)
    # ===== RECAP
    onr = onsets("g7", 3)
    pills(onr[0] - .05, END("k3") - .1, onr)
    for t in onr: tl(f'tl.fromTo("#gsq",{{scaleY:1}},{{scaleY:.94,scaleX:1.03,svgOrigin:"0 0",duration:.13,yoyo:true,repeat:1,immediateRender:false}},{f(t)});')
    look(0, CUE["g7"], -10); happy(onr[2], onr[2] + .6)
    pill_hl(onsets("k3", 3))
    # ===== PLAY: Bunny hops to the ball and rolls it gently to Golu
    card("wPlay", CUE["b3"], END("b3") + .3); bhappy(CUE["b3"], END("b3") + .3)
    rl = T["roll"]
    b_hop(rl, 30, .15)
    tl(f'tl.fromTo("#ball",{{attr:{{transform:"translate({BALL0[0]},{BALL0[1]})"}}}},{{attr:{{transform:"translate({BALL1[0]},{BALL1[1]})"}},duration:.9,ease:"power2.out",immediateRender:false}},{f(rl+.25)});')
    tl(f'tl.fromTo("#ballr",{{rotation:0}},{{rotation:-260,transformOrigin:"50% 50%",duration:.9,ease:"power2.out",immediateRender:false}},{f(rl+.25)});')
    barm("L", 60, rl + .15, .15); barm("L", 0, rl + .5, .25, "power2.inOut")
    look(10, rl + .3, 13); trunk(10, rl + 1.0, .3, "power2.out"); trunk(-30, rl + 1.6, .3, "power2.inOut")
    # viewer question
    card("wYou", CUE["x1"], CUE["x2"] - .05); look(0, CUE["x1"], 4)
    tl(f'tl.fromTo("#rgolu",{{scale:1}},{{scale:1.05,svgOrigin:"0 0",duration:.3,ease:"power2.out",immediateRender:false}},{f(CUE["x1"])}); tl.to("#rgolu",{{scale:1,svgOrigin:"0 0",duration:.3,ease:"power2.inOut"}},{f(CUE["x2"]-.1)});')
    trunk(-40, T["pause"], .3, "sine.inOut")
    # bye
    by = CUE["x2"]
    word_in("wBye", by); word_out("wBye", DUR - .62)
    happy(by + .05, END("x3")); garm("R", -85, by + .1, .2); tl(f'tl.to("#g-armR",{{rotation:-65,svgOrigin:"128 -226",duration:.16,yoyo:true,repeat:5}},{f(by+.3)});')
    garm("R", 0, by + 1.4, .25, "power2.inOut")
    barm("R", -110, by + .15, .2); tl(f'tl.to("#b-armR",{{rotation:-95,svgOrigin:"60 -148",duration:.15,yoyo:true,repeat:3}},{f(by+.35)});'); barm("R", 0, by + 1.1, .3, "power2.inOut")
    bhappy(CUE["x3"], END("x3"))
    # ===== LOOP: back to the grey shower (ball rolls back, hat floats off, cloud returns, drop on trunk)
    lp = DUR - .55
    tl(f'tl.to("#skyR",{{opacity:1,duration:.4}},{f(lp)}); tl.to("#wash",{{opacity:.1,duration:.4}},{f(lp)}); tl.to("#sunG",{{opacity:0,duration:.3}},{f(lp)}); tl.to("#rbow",{{opacity:0,duration:.3}},{f(lp)}); tl.to("#warm",{{opacity:0,duration:.3}},{f(lp)});')
    tl(f'tl.to("#rainA",{{opacity:1,duration:.3}},{f(lp)}); tl.to("#wet",{{opacity:1,duration:.3}},{f(lp)});')
    tl(f'tl.to("#rcloud",{{x:0,y:0,duration:.45,ease:"power2.out"}},{f(lp)}); tl.set("#rc-open",{{opacity:0}},{f(lp)}); tl.set("#rc-closed",{{opacity:1}},{f(lp)});')
    tl(f'tl.to("#ball",{{attr:{{transform:"translate({BALL0[0]},{BALL0[1]})"}},duration:.45,ease:"power2.inOut"}},{f(lp)}); tl.to("#m-hat",{{opacity:0,duration:.3}},{f(lp)});')
    tl(f'tl.fromTo("#rain",{{y:0}},{{y:760,duration:.55,ease:"none",immediateRender:false}},{f(lp)}); tl.to("#drips",{{opacity:1,y:0,duration:.2}},{f(lp)});')
    trunk(-30, lp, .3, "power2.inOut"); look(6, lp, -16); blook(-12, lp, -6); mlook(4, lp, -4)
    tl(f'tl.set("#g-drop",{{opacity:0,x:0,y:0}},{f(DUR-.3)}); tl.set("#fdrop",{{opacity:1,attr:{{transform:"translate({GX+10*GS:.0f},850)"}}}},{f(DUR-.3)}); tl.set("#g-worry",{{opacity:1}},{f(DUR-.3)}); tl.set("#g-brow",{{opacity:0}},{f(DUR-.3)}); tl.to("#g-ear",{{rotation:14,duration:.3}},{f(lp)}); tl.to("#g-ear2",{{rotation:-14,duration:.3}},{f(lp)});')
    word_in("wRain", DUR - .5)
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
    tl('gsap.set("#g-mouth",{opacity:1,scaleY:.55,svgOrigin:"-62 -314"}); gsap.set("#g-rest",{opacity:0});')
    lipsync(lips["golu"], "#g-mouth", "#g-rest", "-62 -314", [0, .5, .8, 1.1])
    tl(f'tl.set("#g-mouth",{{opacity:1,scaleY:.55,svgOrigin:"-62 -314"}},{f(DUR-.3)}); tl.set("#g-rest",{{opacity:0}},{f(DUR-.3)});')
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
    golu = (f'<ellipse cx="{GX}" cy="{GY+8}" rx="150" ry="20" fill="#6e6aa0" opacity=".25"/>'
            f'<g id="pgolu" transform="translate({GX},{GY}) scale({GS})"><g id="rgolu"><g id="lean" transform="rotate(0)"><g id="gsq"><g id="gwrap" filter="url(#f3d)">{GOLU}</g></g></g></g></g>')
    bunny = (f'<g id="pbunny" transform="translate({BUN[0]},{BUN[1]}) scale({BS})"><g id="dbunny"><g id="rbunny"><g id="bsiti" transform="rotate(0)">'
             f'<g filter="url(#f3d)">{BUNNY}</g></g></g></g></g>')
    svg = f'''<svg id="world" viewBox="0 0 1080 1920" width="1080" height="1920" xmlns="http://www.w3.org/2000/svg">
<defs>{defs}<filter id="fblurH" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="6"/></filter>
<filter id="fblurS" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="3"/></filter>
<filter id="fblurF" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="22"/></filter>
<clipPath id="clipRain"><rect x="0" y="{CAN_Y}" width="1080" height="{1500-CAN_Y}"/></clipPath></defs>
<g transform="translate({-X0*Z:.1f},{-Y0*Z:.1f}) scale({Z})">
{courtyard()}
{rain_layer()}
{fog_back()}
{mithu}
{golu}
{pidha(BUN[0], BUN[1] + 6, 160)}
{bunny}
<g id="ball" transform="translate({BALL0[0]},{BALL0[1]})"><g transform="scale(1.35)">{ball_svg()}</g></g>
<g id="fpuff" opacity="0" transform="translate(520,1180)">{fogpuff()}</g>
{fog_front()}
<rect id="wash" x="0" y="0" width="1200" height="2400" fill="#5a6a90" opacity=".1"/>
<rect id="warm" x="0" y="0" width="1200" height="2400" fill="#ffb86b" opacity="0" style="mix-blend-mode:screen"/>
<g id="fdrop" opacity="0" transform="translate(0,0)">{falling_drop()}</g>
{canopy()}
{sparkle("sp0", *HAT, .9)}{sparkle("sp1", 740, 862, 1.0)}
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
.word .card{display:inline-block;background:rgba(255,246,232,.9);border-radius:48px;padding:8px 36px 14px}
.word .hi{font-size:104px;font-weight:800;-webkit-text-stroke:16px #fff;paint-order:stroke fill;text-shadow:0 10px 0 rgba(20,20,60,.22)}
.word .en{font-size:68px;font-weight:800;-webkit-text-stroke:14px #fff;paint-order:stroke fill;margin-top:4px;text-shadow:0 8px 0 rgba(20,20,60,.22)}
.badge{position:absolute;top:296px;left:60px;padding:10px 24px;border-radius:40px;background:rgba(255,255,255,.94);color:#1565c0;font-size:34px;font-weight:800;box-shadow:0 6px 0 rgba(20,20,60,.2)}
.pills{position:absolute;left:30px;width:860px;top:400px;display:flex;justify-content:center;gap:14px}
.pill{width:270px;background:rgba(255,255,255,.95);border-radius:36px;padding:6px 4px 10px;text-align:center;box-shadow:0 6px 0 rgba(20,20,60,.2)}
.pill .ph{font-size:66px;font-weight:800;line-height:1.1}
.pill .pe{font-size:46px;font-weight:800;color:#1565c0;line-height:1.05}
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
