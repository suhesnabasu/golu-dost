"""Golu & Dost Ep 47 — गोलू सीखो #2: उल्टे शब्द | Opposites (खुला/बंद · बड़ा/छोटा · भरी/खाली).
NEW SET: Golu's PLAY SHOP "गोलू की दुकान" in the misty winter meadow (crate counter, striped awning on two bamboo poles).
Counter L->R: blue TIN BOX on a little stand (hinged lid) · BASKET of 6 oranges · BIG pumpkin · small pumpkin. Golu behind the counter,
Bunny on her crate at the right end, Mithu on the left bamboo pole. Bunny asks "मेरी बारी? मैं बाँटूँ?", waits, shares the oranges with the
off-screen kids ("Thank you!"); the last orange floats softly onto Mithu's head = hat #40. Recap pills, bye, loop (lid open = frame 1).
usage: python3 gen_episode.py <project dir>"""
import json, math, sys, os
PROJ = sys.argv[1]; BEAT = 0.5
HERE = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(f"{HERE}/timing.json")); DUR = T["DUR"]; D = T["D"]; ON = T["ON"]
CUE = dict((k, v) for k, v in T["CUES"])
lips = json.load(open(f"{PROJ}/assets/lips.json"))
END = lambda lid: CUE[lid] + D[lid]
def f(v): return f"{v:.3f}"
def at(lid, k): return CUE[lid] + ON[lid][k]

exec(open(f"{HERE}/golu_rig_ep20.py").read())
RDOWN = 5; GS = .85
k = 'id="g-sweat" opacity="0"'; assert k in GOLU; GOLU = GOLU.replace(k, 'id="g-sweat"')
GOLU = GOLU.replace('class="sleeve" opacity="0"', 'class="sleeve"')
_TIP = '<g id="g-breath" opacity="0">'; assert _TIP in GOLU
GOLU = GOLU.replace(_TIP, f'<g id="g-tiplid" opacity="1" transform="translate(70,-268) rotate({-RDOWN}) scale({1/GS:.4f})">LIDSVG</g>' + _TIP, 1)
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
    rg("gHillB", [(0, "#cfe3c0"), (1, "#a6c9a0")], "40%", "20%", "80%"),
    rg("gTree", [(0, "#a8dc8a"), (.6, "#6dbb5e"), (1, "#3f8f45")], "40%", "30%", "80%"),
    # NEW props
    rg("gTin", [(0, "#a8d8ff"), (.45, "#3f8ef0"), (1, "#1c56b0")], "30%", "25%", "85%"),
    rg("gTinLid", [(0, "#c8e6ff"), (.5, "#5aa2f5"), (1, "#2a64c0")], "35%", "25%", "85%"),
    rg("gTinIn", [(0, "#4a3f78"), (1, "#231c46")], "50%", "40%", "70%"),
    rg("gPump", [(0, "#ffe08a"), (.45, "#ffb52e"), (1, "#e0780c")], "34%", "28%", "82%"),
    rg("gPumpS", [(0, "#ffd06a"), (1, "#d96a08")], "40%", "30%", "80%"),
    rg("gOrange", [(0, "#ffe0a8"), (.4, "#ffa83a"), (1, "#f07a10")], "34%", "28%", "80%"),
    rg("gLeafO", [(0, "#9be86a"), (1, "#2f9a3a")], "40%", "30%", "80%"),
    rg("gWick", [(0, "#f3cf8e"), (.6, "#d9a35a"), (1, "#a8702e")], "40%", "25%", "85%"),
    lg("gSkyM", [(0, "#a9cdee"), (.6, "#dcebfa"), (1, "#f6f9ff")]),
    lg("gGrass", [(0, "#d8ecc0"), (1, "#9ccc80")]),
    lg("gWood", [(0, "#e2a868"), (1, "#a8693a")]),
    lg("gWoodD", [(0, "#c98a4e"), (1, "#8a5a30")]),
    lg("gBamboo", [(0, "#e8d58a"), (1, "#c2a24e")], 1, 0),
    lg("gStripeA", [(0, "#ffe27a"), (1, "#ffc93c")]),
    lg("gStripeB", [(0, "#7fe0d6"), (1, "#2fb3a8")]),
    lg("gWall", [(0, "#fff6e4"), (1, "#f1d9b4")]),
    lg("gRoof", [(0, "#e2735a"), (1, "#a8443a")]),
    lg("gWin", [(0, "#cfe9ff"), (1, "#9fcff3")]),
])

# ---------------- layout (world = screen, no zoom) ----------------
GX, GY, GS = 250, 1560, .85
CT = 1470                                  # counter top
def tipw(r):                               # world position of Golu's trunk tip at trunk rotation r (head bob ignored)
    a = math.radians(r); vx, vy = 70, 84
    return (GX + GS * (vx * math.cos(a) - vy * math.sin(a)), GY + GS * (-352 + vx * math.sin(a) + vy * math.cos(a)))
RDOWN, RUP = 5, -46                        # trunk down on the knob / trunk up holding the lid
KNOB = tipw(RDOWN)                         # closed lid knob = trunk tip when the trunk is down
TBW, TBH = 112, 78
TB = (round(KNOB[0]), round(KNOB[1] + 28 + TBH))   # tin box bottom centre (on its short stand)
BK = (470, CT)                             # basket bottom centre
BP = (618, CT); SP = (745, CT)             # big / small pumpkin bottom centres
BUN = (830, 1520); BS = .52
MI = (95, 990); MS = .7
HAT = (MI[0] + 16 * MS, MI[1] - 252 * MS)
Z, X0, Y0 = 1.06, 0, 150
def SC(x, y): return ((x - X0) * Z, (y - Y0) * Z)
ORS = [(-33, -14), (0, -16), (33, -14), (-17, -42), (17, -42), (0, -68)]     # oranges in the basket (basket-local)
OR_POS = [(BK[0] + dx, BK[1] - 50 + dy) for dx, dy in ORS]

def orange_svg(r=22):
    return (f'<circle r="{r}" fill="url(#gOrange)"/>'
            + "".join(f'<circle cx="{r*.45*math.cos(a):.1f}" cy="{r*.45*math.sin(a):.1f}" r="1.6" fill="#e2650a" opacity=".45"/>' for a in (0.4, 1.9, 3.3, 4.6)) +
            f'<ellipse cx="{-r*.35:.1f}" cy="{-r*.4:.1f}" rx="{r*.3:.1f}" ry="{r*.18:.1f}" fill="#fff" opacity=".55" transform="rotate(-30 {-r*.35:.1f} {-r*.4:.1f})"/>'
            f'<path d="M0,{-r} q2,-6 0,-10" stroke="#6b4a1e" stroke-width="3" fill="none" stroke-linecap="round"/>'
            f'<path d="M1,{-r-6} q14,-12 26,-2 q-12,10 -26,2Z" fill="url(#gLeafO)"/>')

def pumpkin_svg(w, h, grad="gPump"):
    lobes = ""
    for i, (dx, sx) in enumerate([(-.32, .42), (.32, .42), (-.14, .44), (.14, .44), (0, .4)]):
        lobes += f'<ellipse cx="{dx*w:.1f}" cy="{-h/2:.1f}" rx="{sx*w:.1f}" ry="{h/2:.1f}" fill="url(#{grad})"/>'
    ribs = "".join(f'<path d="M{x*w:.1f},{-h*.9:.1f} Q{x*w*1.25:.1f},{-h/2:.1f} {x*w:.1f},{-h*.1:.1f}" stroke="#d96a08" stroke-width="{max(2,w/60):.1f}" fill="none" opacity=".45"/>' for x in (-.24, 0.0, .24))
    return (f'<ellipse cx="0" cy="2" rx="{w*.5:.1f}" ry="{h*.08:.1f}" fill="#6e6aa0" opacity=".25"/>{lobes}{ribs}'
            f'<ellipse cx="{-w*.2:.1f}" cy="{-h*.68:.1f}" rx="{w*.1:.1f}" ry="{h*.12:.1f}" fill="#fff" opacity=".45" transform="rotate(-28 {-w*.2:.1f} {-h*.68:.1f})"/>'
            f'<path d="M{-w*.03:.1f},{-h*.96:.1f} q{-w*.02:.1f},{-h*.2:.1f} {w*.08:.1f},{-h*.26:.1f}" stroke="#4d8a2a" stroke-width="{max(5,w/14):.1f}" fill="none" stroke-linecap="round"/>'
            f'<path d="M{w*.04:.1f},{-h*1.0:.1f} q{w*.16:.1f},{-h*.1:.1f} {w*.22:.1f},{h*.04:.1f}" stroke="#6cbf3a" stroke-width="{max(3,w/40):.1f}" fill="none" stroke-linecap="round"/>')

def lid_svg():          # knob centre = (0,0); rim at y +28
    return ('<path d="M-62,28 Q-64,8 -32,5 Q0,2 32,5 Q64,8 62,28 Q0,40 -62,28Z" fill="url(#gTinLid)"/>'
            '<path d="M-60,26 Q0,36 60,26" stroke="#ffd24a" stroke-width="5" fill="none"/>'
            '<rect x="-15" y="-8" width="30" height="16" rx="8" fill="#ffd24a" stroke="#e09400" stroke-width="3"/>'
            '<path d="M-44,14 Q-20,8 0,8" stroke="#fff" stroke-width="5" fill="none" opacity=".55" stroke-linecap="round"/>')
GOLU = GOLU.replace('LIDSVG', lid_svg(), 1)
def tinbox():
    x, y = TB; w, h = TBW, TBH
    stand = (f'<g><rect x="{x-62}" y="{y}" width="124" height="{CT-y}" rx="10" fill="url(#gWoodD)"/>'
             f'<path d="M{x-54},{y+12} L{x+54},{CT-10} M{x+54},{y+12} L{x-54},{CT-10}" stroke="#6e4422" stroke-width="7" opacity=".45"/>'
             f'<rect x="{x-66}" y="{y-4}" width="132" height="12" rx="5" fill="#e2a868"/></g>')
    body = (f'<ellipse cx="{x}" cy="{y-h}" rx="{w/2}" ry="13" fill="url(#gTinIn)"/><path d="M{x-30},{y-h} q10,-6 20,0" stroke="#fff" stroke-width="3" fill="none" opacity=".4"/>'          # opening (seen only when the lid is up)
            f'<path d="M{x-w/2},{y-h} L{x-w/2},{y-8} Q{x},{y+10} {x+w/2},{y-8} L{x+w/2},{y-h} Q{x},{y-h+14} {x-w/2},{y-h}Z" fill="url(#gTin)"/>'
            f'<path d="M{x-w/2+4},{y-h+22} Q{x},{y-h+34} {x+w/2-4},{y-h+22}" stroke="#ffd24a" stroke-width="6" fill="none"/>'
            f'<path d="M{x-w/2+4},{y-14} Q{x},{y-2} {x+w/2-4},{y-14}" stroke="#ffd24a" stroke-width="6" fill="none"/>'
            f'<path d="M{x},{y-56} l6,12 13,2 -9,9 2,13 -12,-6 -12,6 2,-13 -9,-9 13,-2Z" fill="#ffe27a" stroke="#ffc21c" stroke-width="2"/>'
            f'<rect x="{x-w/2+10}" y="{y-h+26}" width="12" height="{h-44}" rx="6" fill="#fff" opacity=".35"/>')
    lid = f'<g transform="translate({KNOB[0]:.1f},{KNOB[1]:.1f})"><g id="lidTin" opacity="0" transform="translate(0,0) rotate(0)">{lid_svg()}</g></g>'
    return f'{stand}<g filter="url(#f3d)">{body}</g>{lid}'

def basket_back():
    x, y = BK
    return (f'<ellipse cx="{x}" cy="{y+2}" rx="72" ry="9" fill="#6e6aa0" opacity=".25"/>'
            f'<ellipse cx="{x}" cy="{y-56}" rx="64" ry="14" fill="#8a5a2a"/>')
def basket_front():
    x, y = BK
    weave = "".join(f'<path d="M{x-58+i*14},{y-50} Q{x-56+i*14},{y-25} {x-52+i*13},{y-4}" stroke="#a8702e" stroke-width="3" fill="none" opacity=".6"/>' for i in range(9))
    rows = "".join(f'<path d="M{x-60+j*2},{y-40+j*12} Q{x},{y-32+j*12} {x+60-j*2},{y-40+j*12}" stroke="#fbe2ae" stroke-width="4" fill="none" opacity=".6"/>' for j in range(3))
    return (f'<g id="bkf"><path d="M{x-66},{y-56} L{x-52},{y-4} Q{x},{y+6} {x+52},{y-4} L{x+66},{y-56} Q{x},{y-40} {x-66},{y-56}Z" fill="url(#gWick)"/>{weave}{rows}'
            f'<path d="M{x-68},{y-56} Q{x},{y-38} {x+68},{y-56}" stroke="#c98a4e" stroke-width="10" fill="none" stroke-linecap="round"/>'
            f'<path d="M{x-58},{y-50} Q{x-30},{y-40} {x-10},{y-40}" stroke="#fff3d0" stroke-width="4" fill="none" opacity=".6" stroke-linecap="round"/></g>')
def oranges():
    return "".join(f'<g id="or{k}" transform="{tfr(*OR_POS[k], 0, 1)}"><g filter="url(#f3d)">{orange_svg()}</g></g>' for k in range(len(OR_POS)))
def pumpkins():
    return (f'<g transform="translate({BP[0]},{BP[1]})"><g id="pmB" transform="translate(0,0) scale(1,1)"><g filter="url(#f3d)">{pumpkin_svg(150, 118)}</g></g></g>'
            f'<g transform="translate({SP[0]},{SP[1]})"><g id="pmS" transform="translate(0,0) scale(1,1)"><g filter="url(#f3d)">{pumpkin_svg(62, 50, "gPumpS")}</g></g></g>')

# ---------------- set: the play shop in the winter meadow ----------------
def meadow():
    sun_rays = "".join(f'<path d="M0,-96 L10,-122 L-10,-122Z" fill="#fff0b8" transform="rotate({a})"/>' for a in range(0, 360, 30))
    sun = (f'<g transform="translate(900,560) scale(.5)"><circle r="220" fill="url(#gGlowS)"/><g id="sunr">{sun_rays}</g><circle r="86" fill="url(#gSunG)"/>'
           '<path d="M-30,-8 q10,-10 20,0 M12,-8 q10,-10 20,0" stroke="#b5651d" stroke-width="7" fill="none" stroke-linecap="round"/>'
           '<path d="M-20,20 q20,18 40,0" stroke="#b5651d" stroke-width="7" fill="none" stroke-linecap="round"/>'
           '<ellipse cx="-46" cy="14" rx="12" ry="7" fill="#ff9a7a" opacity=".6"/><ellipse cx="46" cy="14" rx="12" ry="7" fill="#ff9a7a" opacity=".6"/></g>')
    huts = "".join(f'<g transform="translate({x},{y}) scale({s})"><rect x="-40" y="-50" width="80" height="50" fill="#f3e2c8"/><path d="M-52,-46 L0,-86 L52,-46Z" fill="#d98a6a"/><rect x="-10" y="-30" width="20" height="30" fill="#b58a5a"/></g>' for x, y, s in ((210, 1150, .8), (330, 1160, .6), (760, 1150, .7)))
    far = (f'<g filter="url(#fblurH)"><ellipse cx="200" cy="1180" rx="560" ry="150" fill="url(#gHillA)"/><ellipse cx="930" cy="1170" rx="520" ry="160" fill="url(#gHillA)"/>'
           f'<ellipse cx="560" cy="1250" rx="700" ry="120" fill="url(#gHillB)"/>{huts}'
           '<circle cx="880" cy="1150" r="60" fill="url(#gTree)"/><circle cx="940" cy="1170" r="46" fill="url(#gTree)"/><circle cx="60" cy="1170" r="55" fill="url(#gTree)"/></g>')
    mist = '<g id="mist"><ellipse cx="300" cy="1235" rx="520" ry="34" fill="#ffffff" opacity=".55" filter="url(#fblurH)"/><ellipse cx="860" cy="1215" rx="460" ry="30" fill="#ffffff" opacity=".5" filter="url(#fblurH)"/></g>'
    ground = ('<rect x="0" y="1250" width="1080" height="700" fill="url(#gGrass)"/>'
              + "".join(f'<circle cx="{(i*137+30)%1080}" cy="{1290 + (i*97)%600}" r="{2+(i%3)}" fill="#ffffff" opacity=".7"/>' for i in range(46))
              + "".join(f'<path d="M{(i*211+70)%1080},{1660 + (i*53)%240} q4,-18 8,0 q4,-14 8,0" stroke="#6faa52" stroke-width="4" fill="none"/>' for i in range(14)))
    motes = "".join(f'<circle cx="{(i*173+40)%1080}" cy="{720 + (i*311)%560}" r="{3+(i%3)}" fill="#ffffff" opacity=".6"/>' for i in range(18))
    return f'<rect y="-10" width="1080" height="1300" fill="url(#gSkyM)"/>{sun}{cloud("cl0", 210, 800, .7)}{cloud("cl1", 640, 700, .5)}{far}{mist}{ground}<g id="motes">{motes}</g>'

def awning():
    xl, xr, top, bot = 95, 960, 1000, 1070
    n = 10; w = (xr - xl) / n
    stripes = "".join(f'<rect x="{xl + i*w:.1f}" y="{top}" width="{w+1:.1f}" height="{bot-top}" fill="url(#{"gStripeA" if i % 2 == 0 else "gStripeB"})"/>' for i in range(n))
    scallop = "".join(f'<path d="M{xl + i*w:.1f},{bot} q{w/2:.1f},40 {w:.1f},0Z" fill="url(#{"gStripeA" if i % 2 == 0 else "gStripeB"})"/>' for i in range(n))
    return (f'<g id="awn"><path d="M{xl-14},{top} L{xr+14},{top}" stroke="#c2a24e" stroke-width="12" stroke-linecap="round"/>{stripes}{scallop}'
            f'<path d="M{xl},{top+8} H{xr}" stroke="#fff" stroke-width="5" opacity=".5"/></g>')
def poles():
    out = ""
    for x in (95, 960):
        out += (f'<ellipse cx="{x}" cy="1640" rx="34" ry="8" fill="#4a5a3a" opacity=".25"/><rect x="{x-11}" y="990" width="22" height="680" rx="9" fill="url(#gBamboo)"/>'
                + "".join(f'<rect x="{x-13}" y="{y}" width="26" height="8" rx="4" fill="#b89640"/>' for y in (1100, 1260, 1420, 1580)) +
                f'<circle cx="{x}" cy="990" r="14" fill="#d9bf6a"/>')
    return out
def counter():
    x0, x1 = 195, 880
    planks = "".join(f'<path d="M{x0+8},{y} H{x1-8}" stroke="#8a5a30" stroke-width="4" opacity=".5"/>' for y in (1530, 1585))
    return (f'<ellipse cx="{(x0+x1)/2}" cy="1650" rx="{(x1-x0)/2+40}" ry="18" fill="#4a5a3a" opacity=".22"/>'
            f'<rect x="{x0}" y="{CT}" width="{x1-x0}" height="{1640-CT}" rx="10" fill="url(#gWood)"/>{planks}'
            f'<rect x="{x0-10}" y="{CT-8}" width="{x1-x0+20}" height="18" rx="8" fill="#e8b878"/>'
            f'<path d="M{x0},{CT+2} H{x1}" stroke="#fff3d6" stroke-width="4" opacity=".6"/>'
            f'<g transform="translate(560,1565)"><rect x="-150" y="-30" width="300" height="62" rx="14" fill="#c98a4e"/><rect x="-142" y="-22" width="284" height="46" rx="10" fill="#fff3d6"/>'
            '<text x="0" y="14" text-anchor="middle" font-family="Baloo2" font-weight="800" font-size="34" fill="#c2185b">गोलू की दुकान</text></g>')

WORDS = [
    ("wTitle", ["उल्टे शब्द"], ["Opposites"], "#6a1fc2"),
    ("wShut0", ["बंद!"], ["Closed!"], "#1565c0"),
    ("wOpen", ["खुला"], ["Open"], "#2e7d32"),
    ("wShut", ["बंद"], ["Closed"], "#c62828"),
    ("wBig", ["बड़ा"], ["Big"], "#e65100"),
    ("wSmall", ["छोटा"], ["Small"], "#00838f"),
    ("wFull", ["भरी टोकरी"], ["Full"], "#2e7d32"),
    ("wTurn", ["मेरी बारी?"], ["My turn?"], "#00838f"),
    ("wThanks", ["धन्यवाद!"], ["Thank you!"], "#c2185b"),
    ("wMyHat", ["मेरी टोपी!"], ["My hat!"], "#2e7d32"),
    ("wEmpty", ["खाली टोकरी"], ["Empty"], "#6d4c41"),
    ("wWell", ["शाबाश!"], ["Well done!"], "#2e7d32"),
    ("wBye", ["कल फिर मिलेंगे!"], ["See you tomorrow!"], "#6a1fc2"),
]
ARR = ('<svg width="64" height="40" viewBox="0 0 64 40" style="display:inline-block;vertical-align:middle;margin:0 10px">'
       '<path d="M6,20 H58 M18,8 L6,20 L18,32 M46,8 L58,20 L46,32" stroke="#7b4fc9" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>')
ARRs = ARR.replace('width="64" height="40"', 'width="40" height="26"').replace('margin:0 10px', 'margin:0 4px')
BASKET_ICON = ('<svg width="46" height="34" viewBox="0 0 46 34" style="display:block;margin:0 auto -4px"><path d="M3,10 L9,31 H37 L43,10Z" fill="#d9a35a"/>'
               '<circle cx="15" cy="8" r="7" fill="#ff9a2a"/><circle cx="25" cy="6" r="7" fill="#ff9a2a"/><circle cx="33" cy="9" r="6" fill="#ff9a2a"/><path d="M3,10 H43" stroke="#a8702e" stroke-width="4"/></svg>')
PAIRS = [("खुला", "बंद", "Open", "Closed", "#2e7d32", "#c62828", ""), ("बड़ा", "छोटा", "Big", "Small", "#e65100", "#00838f", ""),
         ("भरी", "खाली", "Full", "Empty", "#2e7d32", "#6d4c41", BASKET_ICON)]
def overlays():
    w = '<div class="badge">गोलू सीखो #2 · Learn with Golu</div>'
    for i, his, ens, hc in WORDS:
        w += (f'<div class="word" id="{i}"><div class="card">' + "".join(f'<div class="hi" style="color:{hc}">{h}</div>' for h in his)
              + "".join(f'<div class="en" style="color:#1565c0">{e}</div>' for e in ens) + '</div></div>')
    for k, (h1, h2, e1, e2, c1, c2, ic) in enumerate(PAIRS):      # big pair cards during the kids' English pairs
        w += (f'<div class="word pair" id="wPair{k}"><div class="card">{ic}<div class="hi"><span style="color:{c1}">{h1}</span>{ARR}<span style="color:{c2}">{h2}</span></div>'
              f'<div class="en" style="color:#1565c0">{e1}{ARR}{e2}</div></div></div>')
    w += '<div class="pills" id="pills">' + "".join(
        f'<div class="pill" id="pl{k}">{ic}<div class="ph"><span style="color:{c1}">{h1}</span>{ARRs}<span style="color:{c2}">{h2}</span></div><div class="pe">{e1}{ARRs}{e2}</div></div>'
        for k, (h1, h2, e1, e2, c1, c2, ic) in enumerate(PAIRS)) + '</div>'
    return w

# Mithu's hat #40 = an orange with a leaf (Mithu-local, on his crown)
HATG = f'<g id="m-hat"><g transform="translate(16,-252) scale(2.0)">{orange_svg()}</g></g>'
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
ARMR_B = '<g id="b-armR"><ellipse cx="66" cy="-112" rx="20" ry="40" fill="url(#gBun)" transform="rotate(-24 66 -112)"/></g>'
assert ARMR_B in BUNNY
BOR_L = (84, -60)
BUNNY = BUNNY.replace(ARMR_B, ARMR_B[:-4] + f'<g id="bor" opacity="0" transform="translate({BOR_L[0]},{BOR_L[1]}) rotate(108) scale(1.7)"><g transform="translate(0,-4)">{orange_svg()}</g></g></g>', 1)

def _paw():
    a = math.radians(-108); px, py = BOR_L[0] - 60, BOR_L[1] + 148
    x = 60 + px * math.cos(a) - py * math.sin(a); y = -148 + px * math.sin(a) + py * math.cos(a)
    return (BUN[0] + x * BS, BUN[1] + y * BS)
PAW = _paw()
def mtalk(lid): mithu_talk(CUE[lid], D[lid])
def pbounce(sel, t, h=24, sx=1.0):
    tl(f'tl.fromTo("{sel}",{{attr:{{transform:"translate(0,0) scale(1,1)"}}}},{{attr:{{transform:"translate(0,{-h}) scale({.94*sx:.2f},{1.1*sx:.2f})"}},duration:.14,ease:"power2.out",immediateRender:false}},{f(t)});')
    tl(f'tl.to("{sel}",{{attr:{{transform:"translate(0,0) scale({1.12*sx:.2f},{.86*sx:.2f})"}},duration:.12,ease:"power2.in"}},{f(t+.14)});')
    tl(f'tl.to("{sel}",{{attr:{{transform:"translate(0,0) scale(1,1)"}},duration:.24,ease:"back.out(2.5)"}},{f(t+.26)});')
def grow(sel, t, s=1.12, d=.9):
    tl(f'tl.fromTo("{sel}",{{attr:{{transform:"translate(0,0) scale(1,1)"}}}},{{attr:{{transform:"translate(0,0) scale({s},{s})"}},duration:.25,ease:"back.out(2)",immediateRender:false}},{f(t)});')
    tl(f'tl.to("{sel}",{{attr:{{transform:"translate(0,0) scale(1,1)"}},duration:.3,ease:"power2.inOut"}},{f(t+d)});')
def tin_squash(t):
    tl(f'tl.fromTo("#tinw",{{attr:{{transform:"translate(0,0)"}}}},{{attr:{{transform:"translate(0,3)"}},duration:.06,yoyo:true,repeat:1,immediateRender:false}},{f(t)});')
def lid_pick(t, up=-40, dd=.25, du=.3):     # trunk dips onto the knob, picks the lid up (open)
    trunk(RDOWN, t - dd - .02, dd, "power2.inOut")
    tl(f'tl.set("#lidTin",{{opacity:0}},{f(t)}); tl.set("#g-tiplid",{{opacity:1}},{f(t)});')
    trunk(up, t + .03, du, "back.out(1.4)")
def lid_put(t, dd=.25, du=.3):              # trunk puts the lid back down (closed) — ठक!
    trunk(RDOWN, t - dd, dd, "power2.in")
    tl(f'tl.set("#g-tiplid",{{opacity:0}},{f(t)}); tl.set("#lidTin",{{opacity:1}},{f(t)});'); tin_squash(t)
    trunk(-30, t + .04, du, "power2.out")
def pair_card(k, t0, t1): card(f"wPair{k}", t0, t1)
def or_out(k, t, d=.45):
    x, y = OR_POS[k]
    fly(f"#or{k}", t, (x, y), (1160, 1180 + 20 * k), 0, 200, 1, 1, d, mid=((x + 1160) / 2 + 40, 1170))

def build():
    tl('gsap.set(".word",{opacity:0,scale:.3}); gsap.set(".spk",{opacity:0}); gsap.set(".pill",{opacity:0}); gsap.set("#pills",{opacity:0});')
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
    tl(f'tl.fromTo("#awn",{{skewX:-.6}},{{skewX:.6,transformOrigin:"50% 0%",duration:1.5,yoyo:true,repeat:{int(DUR/1.5)},ease:"sine.inOut"}},0);')
    for i, d in enumerate([40, -30]): tl(f'tl.fromTo("#cl{i}",{{x:0}},{{x:{d},duration:{DUR},ease:"none"}},0);')
    tl(f'tl.fromTo("#mist",{{x:-30,opacity:1}},{{x:30,opacity:.75,duration:{DUR},ease:"none"}},0);')
    tl(f'tl.fromTo("#motes",{{y:0}},{{y:-40,duration:{DUR},ease:"none"}},0);')
    for k in range(int(DUR / 3)):
        t = 2.6 + k * 3.0
        if t > DUR - 1.5: break
        tl(f'tl.fromTo("#g-ear",{{rotation:0}},{{rotation:-8,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{t:.2f}); tl.fromTo("#g-ear2",{{rotation:0}},{{rotation:8,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{t+.12:.2f});')

    # ===== HOOK: frame 1 = lid OPEN, Golu peeks (trunk up, eyes down-right), title card; lid snaps shut ठक!
    tl('tl.set("#g-trunk",{rotation:-46,svgOrigin:"0 -352"},0); tl.set("#gwrap .pup",{x:13,y:10},0); tl.set(".bpup",{x:-12,y:6},0); tl.set(".mpup",{x:4,y:4},0);')
    tl('tl.set("#wTitle",{opacity:1,scale:.92},0); tl.to("#wTitle",{scale:1,duration:.3,ease:"back.out(3)"},0.02);')
    sn = T["snap"]
    tl('tl.set("#g-tiplid",{opacity:1},0); tl.set("#lidTin",{opacity:0},0);')
    tl(f'tl.fromTo("#lean",{{rotation:0}},{{rotation:3,svgOrigin:"0 0",duration:.3,yoyo:true,repeat:1,ease:"sine.inOut",immediateRender:false}},0.05);')   # peek wobble
    tl(f'tl.fromTo("#g-trunk",{{rotation:{RUP}}},{{rotation:{RUP-6},svgOrigin:"0 -352",duration:.18,yoyo:true,repeat:1,ease:"sine.inOut",immediateRender:false}},0.15);')
    TUP = tipw(RUP)
    tl(f'tl.set("#g-tiplid",{{opacity:0}},{f(sn)});')     # the lid slips off the trunk and drops onto the tin
    tl(f'tl.fromTo("#lidTin",{{opacity:1,attr:{{transform:"translate({TUP[0]-KNOB[0]:.1f},{TUP[1]-KNOB[1]:.1f}) rotate({RUP-RDOWN})"}}}},{{opacity:1,attr:{{transform:"translate(0,0) rotate(0)"}},duration:.14,ease:"power2.in",immediateRender:false}},{f(sn)});')
    tin_squash(sn + .14)
    word_out("wTitle", sn - .25); card("wShut0", sn + .05, CUE["g2"] + .3)
    tl(f'tl.fromTo("#rgolu",{{y:0}},{{y:-30,duration:.13,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(sn+.04)});')
    ears(sn + .04, 22, .12); ears(sn + .4, 0, .3)
    trunk(-62, sn + .02, .12, "power2.out"); trunk(-30, sn + .5, .3, "power2.inOut")
    look(0, sn + .05, -14); blook(-20, sn + .1, 0); mlook(5, sn + .1, 2)
    happy(at("g1", 2) - .05, END("g1") + .15)
    # g2 / k1: "चलो, सीखें — उल्टे शब्द!"
    look(0, CUE["g2"], 4); card("wTitle", CUE["g2"] + .4, END("k1") + .2); g_hop(END("g2") - .3, 18)
    garm("L", 60, CUE["k1"], .2); garm("R", -60, CUE["k1"] + .05, .2); garm("L", 0, END("k1") + .1, .3, "power2.inOut"); garm("R", 0, END("k1") + .15, .3, "power2.inOut")
    # ===== PAIR 1: खुला / बंद
    o1 = T["open1"]; c1 = T["close1"]
    lid_pick(o1 + .05); card("wOpen", o1, c1 - .05); look(10, o1 - .3, 12)
    lid_put(c1 + .15); card("wShut", c1 + .02, END("g4") + .1)
    kon = [CUE["k2"] + x for x in ON.get("k2", [0, D["k2"] / 2])]
    pair_card(0, CUE["k2"], END("m1") + .1)
    lid_pick(kon[0], dd=.2, du=.2); lid_put(kon[1] + .14, dd=.18, du=.25)
    mtalk("m1"); mlook(5, CUE["m1"], 4); look(-16, CUE["m1"], -8)
    # ===== PAIR 2: बड़ा / छोटा
    look(18, CUE["g5"], 8); trunk(-10, CUE["g5"] + .1, .3, "power2.out")
    bt = at("g5", 1)
    garm("L", 80, bt - .1, .25); garm("R", -80, bt - .05, .25); grow("#pmB", bt, 1.12, 1.0)
    g_hop(at("g5", 2) - .05, 16); card("wBig", bt - .05, END("g5") + .1)
    garm("L", 0, END("g5"), .3, "power2.inOut"); garm("R", 0, END("g5") + .05, .3, "power2.inOut"); trunk(-30, END("g5"), .3, "power2.inOut")
    st = at("b1", 1)
    blook(-12, CUE["b1"], 8); barm("L", 70, CUE["b1"], .25); barm("L", 55, st, .15); pbounce("#pmS", st, 22); card("wSmall", st - .05, END("b1") + .1)
    look(26, CUE["b1"], 8); barm("L", 0, END("b1"), .3, "power2.inOut")
    pair_card(1, CUE["k3"], END("k3") + .25)
    kon3 = [CUE["k3"] + x for x in ON.get("k3", [0, D["k3"] / 2])]
    grow("#pmB", kon3[0], 1.1, .35); pbounce("#pmS", kon3[-1] if len(kon3) > 1 else CUE["k3"] + .5, 18)
    # ===== PAIR 3: भरी — Bunny waits — shares — खाली
    look(4, CUE["g6"], 12); trunk(6, CUE["g6"] + .1, .3, "power2.out")
    ft = at("g6", 1)
    card("wFull", ft - .05, END("g6") + .1); pbounce("#bkb", ft, 10)
    for k in range(6): tl(f'tl.fromTo("#or{k}",{{y:0}},{{y:-10,duration:.12,yoyo:true,repeat:1,immediateRender:false}},{f(ft+.03*k)});')
    trunk(-30, END("g6"), .3, "power2.inOut")
    tt = T["taps"]
    for j in range(2):
        tl(f'tl.fromTo("#b-foot",{{rotation:0}},{{rotation:-14,svgOrigin:"10 -8",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(tt+j*.2)});')
    blook(-12, tt, 6); barm("L", 80, tt + .1, .18, "power2.out"); barm("L", 30, CUE["b2"] - .05, .15, "power2.out")   # reaches… stops
    barm("R", -108, CUE["b2"] + .05, .25); tl(f'tl.to("#b-armR",{{rotation:-118,svgOrigin:"60 -148",duration:.14,yoyo:true,repeat:3,ease:"sine.inOut"}},{f(CUE["b2"]+.35)});')
    barm("L", 0, CUE["b2"] + .2, .2, "power2.inOut")
    card("wTurn", CUE["b2"], END("b2") + .25); look(26, CUE["b2"], 0)
    g_nod(CUE["g7"] + .05); g_nod(CUE["g7"] + .45); barm("R", 0, CUE["g7"] + .3, .25, "power2.inOut"); bhappy(CUE["g7"] + .2, CUE["g7"] + .8)
    zt = T["zoom"]
    # zoom: Bunny streaks to the basket and away right; oranges fly out right one by one
    tl(f'tl.fromTo("#zoomS",{{opacity:0}},{{opacity:.8,duration:.08,yoyo:true,repeat:1,immediateRender:false}},{f(zt)});')
    tl(f'tl.fromTo("#dbunny",{{x:0}},{{x:{(1250-BUN[0])/BS:.0f},duration:.18,ease:"power3.in",immediateRender:false}},{f(zt+.05)});')
    for k in range(6): or_out(5 - k, zt + .12 + k * .11, .42)
    tl(f'tl.fromTo("#zoomS2",{{opacity:0}},{{opacity:.7,duration:.1,yoyo:true,repeat:3,immediateRender:false}},{f(zt+.2)});')
    look(20, zt + .1, 0); blook(0, zt, 0)
    card("wThanks", CUE["k4"], END("k4") + .2)
    back = CUE["k4"] + D["k4"] * .6
    tl(f'tl.to("#dbunny",{{x:0,duration:.22,ease:"power3.out"}},{f(back)});'); barm("R", -108, back, .2); tl(f'tl.set("#bor",{{opacity:1}},{f(back)});')
    bhappy(back + .2, T["float"] + .8)
    # the last orange floats softly from Bunny's paw up onto Mithu's head (sparkle trail, pop)
    fl = T["float"]
    tl(f'tl.set("#bor",{{opacity:0}},{f(fl)});'); barm("R", 0, fl + .2, .3, "power2.inOut")
    fly("#orF", fl, PAW, HAT, 0, -20, 1.7 * BS, 2.0 * MS, .85, hide=True, mid=(480, 880))
    sparkle_at(2, fl + .4)
    tl(f'tl.set("#m-hat",{{opacity:1}},{f(fl+.85)}); tl.fromTo("#m-all",{{scaleY:1}},{{scaleY:.9,svgOrigin:"0 0",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(fl+.85)});')
    sparkle_at(0, fl + .85); look(-26, fl + .3, -16); blook(-40, fl + .3, -12); mlook(2, fl + .3, -5)
    mtalk("m2"); card("wMyHat", CUE["m2"], END("m2") + .15)
    tl(f'tl.to("#mbody",{{scale:1.06,svgOrigin:"0 -100",duration:.25,yoyo:true,repeat:1,ease:"sine.inOut"}},{f(CUE["m2"])});')
    # g8: "अब टोकरी खाली — खाली! Empty!" Golu looks into the empty basket
    look(6, CUE["g8"], 12); trunk(6, CUE["g8"] + .1, .3, "power2.out")
    et = at("g8", 1); card("wEmpty", et - .05, END("g8") + .1); pbounce("#bkb", et, 12)
    trunk(-30, END("g8"), .3, "power2.inOut")
    pair_card(2, CUE["k5"], END("k5") + .25); pbounce("#bkb", CUE["k5"] + .1, 10)
    # g9 laugh + praise
    happy(CUE["g9"], CUE["g9"] + 1.1); garm("L", 60, CUE["g9"], .2); garm("R", -60, CUE["g9"] + .05, .2)
    tl(f'tl.fromTo("#lean",{{rotation:0}},{{rotation:-4,svgOrigin:"0 0",duration:.15,yoyo:true,repeat:3,immediateRender:false}},{f(CUE["g9"])});')
    garm("L", 0, END("g9"), .3, "power2.inOut"); garm("R", 0, END("g9") + .05, .3, "power2.inOut")
    card("wWell", CUE["g9"] + .6, END("g9") + .2); b_hop(CUE["g9"] + .7, 30); look(26, CUE["g9"] + 1.0, 4)
    # ===== RECAP: pills + the props act again
    r1 = CUE["r1"]
    tl(f'tl.set("#pills",{{opacity:1}},{f(r1)}); tl.to("#pills",{{opacity:0,duration:.2}},{f(END("r6")+.3)});')
    for k, lid_ in enumerate(("r1", "r3", "r5")):
        t = CUE[lid_] - .05
        tl(f'tl.fromTo("#pl{k}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2)",immediateRender:false}},{f(t)});')
        e = CUE[["r2", "r4", "r6"][k]]
        tl(f'tl.fromTo("#pl{k}",{{scale:1}},{{scale:1.12,duration:.14,yoyo:true,repeat:1,immediateRender:false}},{f(e)});')
    w1 = at("r1", 1); w2 = at("r1", 2)
    lid_pick(w1 + .05, dd=.2, du=.18); lid_put(w2 + .17, dd=.18, du=.25); look(10, w1 - .2, 12)
    grow("#pmB", at("r3", 0), 1.1, .35); pbounce("#pmS", at("r3", 1), 18); look(22, CUE["r3"], 8)
    pbounce("#bkb", at("r5", 0), 10); pbounce("#bkb", at("r5", 1), 10); look(6, CUE["r5"], 10)
    for k in range(6):
        x, y = OR_POS[k]; t0 = at("r5", 0) - .1 + k * .03; t1 = at("r5", 1) - .05 + k * .03
        tl(f'tl.set("#or{k}",{{attr:{{transform:"{tfr(x, y, 0, .2)}"}},opacity:1}},{f(t0)}); tl.to("#or{k}",{{attr:{{transform:"{tfr(x, y, 0, 1)}"}},duration:.2,ease:"back.out(2.5)"}},{f(t0)});')
        tl(f'tl.to("#or{k}",{{attr:{{transform:"{tfr(x, y, 0, .1)}"}},duration:.15,ease:"power2.in"}},{f(t1)}); tl.set("#or{k}",{{opacity:0}},{f(t1+.15)});')
    look(0, END("r6"), 0)
    # ===== BYE + LOOP: oranges pop back into the basket, Mithu bows his orange back, lid springs open, trunk up = frame 1
    by = CUE["g10"]
    word_in("wBye", by); word_out("wBye", DUR - .6)
    happy(by + .05, END("k6")); garm("R", -120, by + .1, .2); tl(f'tl.to("#g-armR",{{rotation:-95,svgOrigin:"128 -226",duration:.16,yoyo:true,repeat:5}},{f(by+.3)});')
    garm("R", 0, by + 1.4, .25, "power2.inOut")
    barm("R", -120, by + .15, .2); tl(f'tl.to("#b-armR",{{rotation:-100,svgOrigin:"60 -148",duration:.15,yoyo:true,repeat:3}},{f(by+.35)});'); barm("R", 0, by + 1.1, .3, "power2.inOut")
    bhappy(CUE["k6"], END("k6"))
    mb = CUE["k6"] - .1
    tl(f'tl.to("#m-all",{{rotation:22,svgOrigin:"0 0",duration:.22,yoyo:true,repeat:1,ease:"power2.inOut"}},{f(mb-.12)});')
    tl(f'tl.set("#m-hat",{{opacity:0}},{f(mb)});')
    fly("#orF", mb, HAT, OR_POS[5], -20, 0, 2.0 * MS, 1.0, .7, hide=True, mid=(420, 900))
    for k in range(5):
        x, y = OR_POS[k]
        tl(f'tl.set("#or{k}",{{attr:{{transform:"{tfr(x, y, 0, .2)}"}},opacity:1}},{f(by+.3+k*.1)}); tl.to("#or{k}",{{attr:{{transform:"{tfr(x, y, 0, 1)}"}},duration:.3,ease:"back.out(2.5)"}},{f(by+.3+k*.1)});')
    tl(f'tl.set("#or5",{{attr:{{transform:"{tfr(*OR_POS[5], 0, 1)}"}},opacity:1}},{f(mb+.7)});')
    sparkle_at(1, by + .35)
    lp = DUR - .55
    lid_pick(DUR - .75, up=RUP, dd=.22, du=.35); look(13, lp, 10); blook(-12, lp, 6); mlook(4, lp, 4)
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

def html():
    build()
    mithu = f'<g filter="url(#f3d)"><g transform="translate({MI[0]},{MI[1]}) scale({MS})"><g id="mbob"><g id="mbody">{MITHU}</g></g></g></g>'
    golu = (f'<g id="pgolu" transform="translate({GX},{GY}) scale({GS})"><g id="rgolu"><g id="lean"><g id="gsq"><g id="gwrap" filter="url(#f3d)">{GOLU}</g></g></g></g></g>')
    bunny = f'<g id="pbunny" transform="translate({BUN[0]},{BUN[1]}) scale({BS})"><g id="dbunny"><g id="rbunny"><g filter="url(#f3d)">{BUNNY}</g></g></g></g>'
    zoomS = ('<g id="zoomS" opacity="0">' + "".join(f'<path d="M{BUN[0]-30},{BUN[1]-120+i*34} L{BK[0]+20},{CT-110+i*24} L1100,{CT-160+i*30}" stroke="#ffffff" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round" opacity="{.9-i*.2:.1f}"/>' for i in range(3)) + '</g>'
             '<g id="zoomS2" opacity="0">' + "".join(f'<path d="M{BK[0]+80},{CT-120+i*30} L1100,{CT-150+i*26}" stroke="#ffffff" stroke-width="9" stroke-linecap="round" opacity="{.8-i*.2:.1f}"/>' for i in range(3)) + '</g>')
    orF = f'<g id="orF" opacity="0" transform="{tfr(*PAW, 0, 1)}"><g filter="url(#f3d)">{orange_svg()}</g></g>'
    svg = f'''<svg id="world" viewBox="0 0 1080 1920" width="1080" height="1920" xmlns="http://www.w3.org/2000/svg">
<defs>{defs}<filter id="fblurH" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="6"/></filter></defs>
<g transform="translate({-X0*Z:.1f},{-Y0*Z:.1f}) scale({Z})">
{meadow()}
{poles()}
{awning()}
{mithu}
{golu}
{counter()}
<g id="tinw" transform="translate(0,0)">{tinbox()}</g>
<g transform="translate({BK[0]},{BK[1]})"><g id="bkb" transform="translate(0,0) scale(1,1)"><g transform="translate({-BK[0]},{-BK[1]})">{basket_back()}{oranges()}{basket_front()}</g></g></g>
{pumpkins()}
{crate()}
{bunny}
{zoomS}
{sparkle("sp0", *HAT, .9)}{sparkle("sp1", BK[0], CT - 90, .9)}{sparkle("sp2", 480, 880, .8)}
{orF}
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
.word{position:absolute;left:60px;width:860px;top:400px;text-align:center;line-height:1.08;white-space:nowrap}
.word .card{display:inline-block;background:rgba(255,246,232,.9);border-radius:48px;padding:8px 36px 14px}
.word .hi{font-size:112px;font-weight:800;-webkit-text-stroke:16px #fff;paint-order:stroke fill;text-shadow:0 10px 0 rgba(20,20,60,.22)}
.word .en{font-size:72px;font-weight:800;-webkit-text-stroke:14px #fff;paint-order:stroke fill;margin-top:4px;text-shadow:0 8px 0 rgba(20,20,60,.22)}
.pair .hi{font-size:96px}.pair .en{font-size:62px}
.badge{position:absolute;top:296px;left:60px;padding:10px 24px;border-radius:40px;background:rgba(255,255,255,.94);color:#6a1fc2;font-size:34px;font-weight:800;box-shadow:0 6px 0 rgba(20,20,60,.2)}
.pills{position:absolute;left:200px;width:660px;top:384px;display:flex;flex-direction:column;align-items:center;gap:12px}
.pill{width:600px;background:rgba(255,255,255,.95);border-radius:36px;padding:4px 10px 8px;text-align:center;box-shadow:0 6px 0 rgba(20,20,60,.2);display:flex;align-items:center;justify-content:center;gap:18px}
.pill svg{flex:none}
.pill .ph{font-size:62px;font-weight:800;line-height:1.15;white-space:nowrap}
.pill .pe{font-size:42px;font-weight:800;color:#1565c0;line-height:1.1;white-space:nowrap}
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
