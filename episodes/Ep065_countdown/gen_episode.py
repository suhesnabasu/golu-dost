"""Golu & Dost Ep 65 — गोलू सीखो #5: उल्टी गिनती 10 से 1 | New Year Countdown for Kids (New Year's Eve, 31 Dec 2026).
Set: the Ep59 ROOFTOP छत re-lit at WINTER DUSK (peach horizon -> periwinkle sky, never black; crescent moon, early stars), parapet,
water tank, drying line with 10 NEW battery FAIRY BULBS (one lights per count). Bunny zooms in shouting "एक! नया साल!" too early;
her zoom wind blows her paper PINWHEEL (चकरी) onto Mithu = hat #58. Golu: not yet — first the countdown. Golu says 10..4 in Hindi,
kids answer in English; Bunny asks "मेरी बारी?", waits for two nods and says the last three. Payoff: all lights, 3 balloons TIED to the
tank stand float up from behind the parapet, paper confetti. Loop: lights off, balloons sink, pinwheel back, Bunny zips off right.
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
assert 'id="g-worry" opacity="0"' in GOLU and '<g id="g-brow">' in GOLU
F3D = tsrc[tsrc.index('<filter id="f3d"'):tsrc.index('</filter>') + len('</filter>')]
MITHU = open(f"{HERE}/mithu_src.txt").read()
BUNNY = open(f"{HERE}/bunny_v2.svg.txt").read()

# ---- Golu's Ep63 RED SHOES (he owns them: winter outdoor kit)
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
    rg("gShoe", [(0, "#ff7a85"), (.5, "#e63946"), (1, "#a8242f")], "36%", "28%", "80%"),
    lg("gSole", [(0, "#fff6e6"), (1, "#f1dcbc")]),
    lg("gGoldB", [(0, "#fff1a0"), (.5, "#f4c542"), (1, "#c98a10")], 1, 1),
    rg("gTree", [(0, "#8fbf8a"), (.6, "#5f9a6a"), (1, "#3c6f55")], "40%", "30%", "80%"),
    rg("gPlant", [(0, "#9be08a"), (.6, "#4fb05a"), (1, "#2c7a3a")], "40%", "30%", "80%"),
    rg("gTank", [(0, "#a9c8f5"), (.55, "#4f86d8"), (1, "#2a4fa0")], "35%", "30%", "85%"),
    rg("gMoon", [(0, "#fffdf0"), (.6, "#fff1b8"), (1, "#f5d77a")], "40%", "35%", "70%"),
    rg("gMoonG", [(0, "#fff6c8aa"), (1, "#fff6c800")], "50%", "50%", "50%"),
    rg("gBalR", [(0, "#ffb0a8"), (.45, "#f2453b"), (1, "#a81c1c")], "35%", "28%", "80%"),
    rg("gBalY", [(0, "#fff6c0"), (.45, "#ffd23f"), (1, "#d99a00")], "35%", "28%", "80%"),
    rg("gBalB", [(0, "#d8f2ff"), (.45, "#4fb4f2"), (1, "#1f6cb8")], "35%", "28%", "80%"),
    rg("gHalo", [(0, "#fff7c8ee"), (.4, "#fff2a855"), (1, "#fff2a800")], "50%", "50%", "50%"),
    lg("gSkyN", [(0, "#4b4fa8"), (.38, "#7f78cc"), (.72, "#e7a2b4"), (1, "#ffd4a8")]),
    lg("gRoofA", [(0, "#c7a6b8"), (1, "#a98aa8")]),
    lg("gRoofB", [(0, "#a8a0cc"), (1, "#8a82b4")]),
    lg("gRoofC", [(0, "#d8b498"), (1, "#b8957e")]),
    lg("gPara", [(0, "#e8977a"), (1, "#b86a52")]),
    lg("gCapP", [(0, "#ffe9d8"), (1, "#e6c6ae")]),
    lg("gFloorR", [(0, "#e2cfc6"), (1, "#c9b0a8")]),
    lg("gWood", [(0, "#d99a5b"), (1, "#a8693a")]),
    lg("gPot", [(0, "#c98a5e"), (1, "#8a5a36")]),
])

# ---------------- layout (world coords; world zoom 1.2) ----------------
GX, GY, GS = 420, 1760, .8          # Golu standing on the roof floor
BUN = (810, 1640); BS = .64         # Bunny on her पीढ़ा
MI = (185, 1160); MS = .7           # Mithu on the clothes-pole
Z, X0, Y0 = 1.2, 90, 340
def SC(x, y): return ((x - X0) * Z, (y - Y0) * Z)
PAR_T, PAR_B = 1250, 1470           # parapet top / base
TANK = (840, 960)                   # tank top
LINE = ((190, 1168), (480, 1196), (770, 1158))   # drying line: start, control, end (quadratic)
def qpt(s):
    (x0, y0), (cx, cy), (x1, y1) = LINE
    return ((1-s)**2*x0 + 2*(1-s)*s*cx + s*s*x1, (1-s)**2*y0 + 2*(1-s)*s*cy + s*s*y1)
BULBS = [qpt(.1 + .085 * k) for k in range(10)]    # bulb k lights for the number 10-k
BAL = [(610, "gBalR", 0), (680, "gBalY", .12), (750, "gBalB", .06)]   # x, fill, delay
BAL_DOWN, BAL_UP = 1350, 1118      # balloon centre y: hidden behind the parapet / risen
NUMC = ["#f26b1d", "#e0a100", "#2ea043", "#1e88e5", "#7e3fe0", "#e0357f", "#e53935", "#00897b", "#f4511e", "#3949ab"]
NUMT = ["#c2410c", "#a16207", "#15803d", "#1d4ed8", "#6d28d9", "#be185d", "#b91c1c", "#00695c", "#bf360c", "#283593"]
HI = {10: "दस", 9: "नौ", 8: "आठ", 7: "सात", 6: "छह", 5: "पाँच", 4: "चार", 3: "तीन", 2: "दो", 1: "एक"}
EN = {10: "Ten", 9: "Nine", 8: "Eight", 7: "Seven", 6: "Six", 5: "Five", 4: "Four", 3: "Three", 2: "Two", 1: "One"}

def cloud(id_, x, y, s=1.0, op=.85):
    return (f'<g transform="translate({x},{y}) scale({s})"><g id="{id_}" opacity="{op}">'
            '<ellipse cx="0" cy="0" rx="120" ry="44" fill="#f6d8e6"/><circle cx="-50" cy="-20" r="46" fill="#f8e0ea"/>'
            '<circle cx="20" cy="-36" r="58" fill="#fbe6ee"/><circle cx="74" cy="-10" r="40" fill="#f6d8e6"/></g></g>')

# ---------------- set ----------------
def rooftop():
    stars = "".join(f'<g transform="translate({x},{y}) scale({s})"><path class="tw tw{k%3}" d="M0,-14 L4,-4 L14,0 L4,4 L0,14 L-4,4 L-14,0 L-4,-4Z" fill="#fff8d8"/></g>'
                    for k, (x, y, s) in enumerate([(420, 420, 1.0), (560, 520, .7), (700, 400, .9), (900, 560, .8), (300, 600, .6), (980, 380, .7), (630, 650, .6)]))
    # crescent moon top-left (screen ~160/560), clear of the cards and of the watermark box
    moon = ('<g transform="translate(225,810)"><circle r="120" fill="url(#gMoonG)"/><g id="moonY">'
            '<path d="M18,-56 A60,60 0 1,0 18,56 A46,46 0 1,1 18,-56Z" fill="url(#gMoon)"/>'
            '<path d="M-26,-6 q6,-6 12,0" stroke="#b58a3a" stroke-width="4" fill="none" stroke-linecap="round"/>'
            '<path d="M-30,14 q10,8 20,0" stroke="#b58a3a" stroke-width="4" fill="none" stroke-linecap="round"/>'
            '<ellipse cx="-34" cy="4" rx="7" ry="4" fill="#ff9a8a" opacity=".6"/></g></g>')
    far = ('<g filter="url(#fblurH)" opacity=".95">'
           '<circle cx="150" cy="1060" r="110" fill="url(#gTree)"/><circle cx="260" cy="1100" r="80" fill="url(#gTree)"/><circle cx="990" cy="1080" r="100" fill="url(#gTree)"/>'
           '<rect x="40" y="1100" width="300" height="200" fill="url(#gRoofA)"/><rect x="40" y="1090" width="300" height="18" fill="#b98aa0"/>'
           '<rect x="330" y="1140" width="260" height="160" fill="url(#gRoofB)"/><rect x="330" y="1130" width="260" height="16" fill="#9a8ec0"/>'
           '<rect x="580" y="1070" width="230" height="230" fill="url(#gRoofC)"/><rect x="580" y="1060" width="230" height="18" fill="#c89a7e"/>'
           '<rect x="800" y="1120" width="300" height="180" fill="url(#gRoofA)"/><rect x="800" y="1110" width="300" height="16" fill="#b98aa0"/>'
           + "".join(f'<rect x="{x}" y="{y}" width="34" height="40" rx="6" fill="#ffd88a" opacity=".95"/>' for x, y in [(90, 1160), (170, 1160), (400, 1190), (640, 1120), (720, 1120), (880, 1170), (960, 1170)]) +
           '</g>')
    tx, ty = TANK
    tank = (f'<g id="tank"><rect x="{tx-70}" y="{ty+150}" width="14" height="{PAR_T-ty-150}" fill="#7a7898"/><rect x="{tx+56}" y="{ty+150}" width="14" height="{PAR_T-ty-150}" fill="#7a7898"/>'
            f'<rect x="{tx-80}" y="{ty+146}" width="160" height="14" rx="5" fill="#9290b0"/>'
            f'<rect x="{tx-78}" y="{ty+14}" width="156" height="136" rx="40" fill="url(#gTank)"/>'
            f'<path d="M{tx-76},{ty+60} H{tx+76} M{tx-76},{ty+104} H{tx+76}" stroke="#23458f" stroke-width="5" opacity=".5"/>'
            f'<ellipse cx="{tx}" cy="{ty+16}" rx="78" ry="20" fill="#7fa6e8"/><ellipse cx="{tx}" cy="{ty+8}" rx="34" ry="12" fill="#3a6cc8"/>'
            f'<ellipse cx="{tx-40}" cy="{ty+70}" rx="12" ry="40" fill="#fff" opacity=".3"/></g>')
    parapet = (f'<rect x="-20" y="{PAR_T+20}" width="1120" height="{PAR_B-PAR_T-20}" fill="url(#gPara)"/>'
               + "".join(f'<path d="M{x},{PAR_T+24} V{PAR_B}" stroke="#a85e46" stroke-width="3" opacity=".45"/>' for x in range(60, 1100, 150)) +
               "".join(f'<rect x="{x}" y="{PAR_T+80}" width="44" height="60" rx="20" fill="#9a523a" opacity=".55"/>' for x in range(110, 1100, 150)) +
               f'<rect x="-20" y="{PAR_T-4}" width="1120" height="30" rx="8" fill="url(#gCapP)"/><rect x="-20" y="{PAR_T+22}" width="1120" height="6" fill="#a85e46" opacity=".4"/>'
               f'<rect x="-20" y="{PAR_B-6}" width="1120" height="12" fill="#a0604c" opacity=".6"/>')
    floor = (f'<rect x="-20" y="{PAR_B}" width="1120" height="560" fill="url(#gFloorR)"/>'
             + "".join(f'<path d="M{540 + (x-540)*0.55:.0f},{PAR_B+4} L{x},2000" stroke="#b89e98" stroke-width="3" opacity=".5"/>' for x in range(-600, 1700, 180)) +
             "".join(f'<path d="M0,{y} H1080" stroke="#b89e98" stroke-width="3" opacity=".45"/>' for y in (1540, 1640, 1780, 1950)) +
             '<ellipse id="floorglow" cx="520" cy="1700" rx="520" ry="200" fill="#ffe9a8" opacity=".12"/>')
    (x0, y0), (cx, cy), (x1, y1) = LINE
    line = f'<path id="dline" d="M{x0},{y0} Q{cx},{cy} {x1},{y1}" stroke="#6a5a5a" stroke-width="4" fill="none"/>'
    pole = (f'<ellipse cx="185" cy="{PAR_B+18}" rx="40" ry="10" fill="#4e4a80" opacity=".25"/><rect x="175" y="{MI[1]+6}" width="20" height="{PAR_B+18-MI[1]-6}" rx="8" fill="url(#gWood)"/>'
            f'<rect x="155" y="{MI[1]+2}" width="60" height="16" rx="8" fill="#a8693a"/>')
    plant = (f'<g transform="translate(300,{PAR_B+6})"><ellipse cx="0" cy="8" rx="44" ry="9" fill="#4e4a80" opacity=".22"/><path d="M-34,-44 L34,-44 L26,6 L-26,6Z" fill="url(#gPot)"/>'
             '<rect x="-38" y="-52" width="76" height="14" rx="6" fill="#b07a52"/>'
             '<g id="tulsi"><ellipse cx="0" cy="-92" rx="34" ry="42" fill="url(#gPlant)"/><ellipse cx="-22" cy="-70" rx="20" ry="18" fill="url(#gPlant)"/><ellipse cx="22" cy="-72" rx="20" ry="18" fill="url(#gPlant)"/>'
             '<circle cx="-8" cy="-120" r="5" fill="#ff8f1f"/><circle cx="10" cy="-112" r="4" fill="#ffc21c"/></g></g>')
    return (f'<rect y="-10" width="1080" height="1400" fill="url(#gSkyN)"/>{stars}{moon}{cloud("cl0", 700, 900, .5, .7)}'
            f'{far}{tank}{balloons()}{line}{bulbs()}{parapet}{floor}{plant}{pole}')

def bulbs():
    out = ""
    for k, (x, y) in enumerate(BULBS):
        c = NUMC[k]
        out += (f'<g transform="translate({x:.1f},{y+4:.1f}) scale(1.45)"><circle id="bh{k}" cy="26" r="46" fill="url(#gHalo)" opacity="0"/>'
                f'<rect x="-7" y="-4" width="14" height="14" rx="3" fill="#5a5a6e"/>'
                f'<ellipse cy="24" rx="13" ry="17" fill="#8e8698"/>'
                f'<ellipse id="bon{k}" cy="24" rx="13" ry="17" fill="{c}" opacity="0"/>'
                f'<ellipse cx="-4" cy="18" rx="4" ry="6" fill="#fff" opacity=".6"/></g>')
    return out

def balloon_svg(fill, s=1.0):
    return (f'<g transform="scale({s})"><path d="M0,78 C-6,140 10,200 -4,300" stroke="#f5f0ff" stroke-width="3" fill="none"/>'
            f'<path d="M-9,86 L9,86 L0,74Z" fill="#7a3030" opacity=".7"/>'
            f'<ellipse rx="54" ry="64" fill="url(#{fill})"/><ellipse cx="-18" cy="-26" rx="12" ry="20" fill="#fff" opacity=".55" transform="rotate(-24 -18 -26)"/></g>')
def balloons():
    # tied on short ribbons to the tank stand behind the parapet: they rise, bob and sink back — never released, never popped
    return "".join(f'<g id="bal{i}" transform="translate({x},{BAL_DOWN})"><g id="balb{i}">{balloon_svg(fl, .9)}</g></g>' for i, (x, fl, _) in enumerate(BAL))

def pinwheel(s=1.0, pid=""):
    """paper pinwheel चकरी: stick down from the hub (origin = the hand end of the stick), 4 coloured petals, red pin — no gold disc."""
    pet = ""
    for k, c in enumerate(["#ff6fa0", "#ffd23f", "#4fb4f2", "#5ccf6a"]):
        pet += f'<path d="M0,0 L0,-46 Q30,-40 34,-6 Z" fill="{c}" stroke="#ffffff" stroke-width="2.5" transform="rotate({90*k})"/>'
    return (f'<g transform="scale({s})"><rect x="-3.5" y="-100" width="7" height="100" rx="3" fill="#c98a4e"/>'
            f'<g transform="translate(0,-104)"><g id="pwr{pid}">{pet}<circle r="6" fill="#e53935"/><circle cx="-2" cy="-2" r="2" fill="#fff"/></g></g></g>')

def pidha(x, y, w=150):
    return (f'<g><ellipse cx="{x}" cy="{y+56}" rx="{w*.62:.0f}" ry="12" fill="#4e4a80" opacity=".25"/>'
            f'<rect x="{x-w/2+14:.0f}" y="{y+8}" width="16" height="48" rx="6" fill="#8a5a30"/><rect x="{x+w/2-30:.0f}" y="{y+8}" width="16" height="48" rx="6" fill="#8a5a30"/>'
            f'<rect x="{x-w/2:.0f}" y="{y-6}" width="{w}" height="24" rx="10" fill="url(#gWood)"/><path d="M{x-w/2+14:.0f},{y+2} h{w-28}" stroke="#f0c088" stroke-width="4" opacity=".7"/></g>')

def confetti():
    rnd = random.Random(65); out = ""
    cols = ["#ff6fa0", "#ffd23f", "#4fb4f2", "#5ccf6a", "#ff8a3c", "#b48cf0"]
    for k in range(34):
        x = rnd.uniform(60, 960); y0 = rnd.uniform(560, 900); r = rnd.uniform(0, 360)
        out += f'<g transform="translate({x:.0f},{y0:.0f})"><rect class="cf" data-k="{k}" x="-9" y="-5" width="18" height="10" rx="2" fill="{cols[k%6]}" transform="rotate({r:.0f})"/></g>'
    return f'<g id="conf" opacity="0">{out}</g>'

WORDS = [
    ("wHook", ["एक! नया साल!"], ["One! New Year!"], "#c2185b", ""),
    ("wHat", ["चकरी टोपी!"], ["Spin hat!"], "#e65100", ""),
    ("wNot", ["अभी नहीं!"], ["Not yet!"], "#d84315", ""),
    ("wNY", ["नया साल — आज रात! शुक्रवार!"], ["New Year — tonight! Friday!"], "#6a1fc2", ""),
    ("wCD", ["उल्टी गिनती — 10 से 1!"], ["Countdown — 10 to 1!"], "#1565c0", ""),
    ("wTurn", ["मेरी बारी?"], ["My turn?"], "#00838f", ""),
    ("wYours", ["आख़िरी तीन — तुम्हारे!"], ["The last three are yours!"], "#00838f", ""),
    ("wHNY", ["नया साल मुबारक!"], ["Happy New Year!"], "#c2185b", ""),
    ("wTonight", ["आज रात — सबके साथ उल्टी गिनती!"], ["Tonight, count down together!"], "#1565c0", " sm"),
    ("wBye", ["नए साल में फिर मिलेंगे!"], ["See you next year!"], "#6a1fc2", ""),
]
def overlays():
    w = '<div class="badge">गोलू सीखो #5 · Learn with Golu</div>'
    for i, his, ens, hc, cls in WORDS:
        w += (f'<div class="word{cls}" id="{i}"><div class="card">' + "".join(f'<div class="hi" style="color:{hc}">{h}</div>' for h in his)
              + "".join(f'<div class="en" style="color:#1565c0">{e}</div>' for e in ens) + '</div></div>')
    for n in range(10, 0, -1):
        k = 10 - n
        w += (f'<div class="num" id="n{n}"><div class="ncard" style="border-color:{NUMC[k]}">'
              f'<div class="dig" style="color:{NUMC[k]}">{n}</div><div class="nh" id="nh{n}" style="color:{NUMT[k]}">{HI[n]}</div>'
              f'<div class="ne" id="ne{n}">{EN[n]}</div></div></div>')
    return w

# Mithu's hat #58 = Bunny's paper PINWHEEL, tilted on the SIDE of his crown, stick visible (never a halo/disc)
HATG = f'<g id="m-hat"><g transform="translate(-6,-150) rotate(-28)">{pinwheel(1.05, "H")}</g></g>'
MITHU = MITHU.replace('<g id="m-beak">', HATG + '<g id="m-beak">', 1)
assert MITHU.count('id="m-hat"') == 1
# Bunny holds the pinwheel in her right paw (arm raised -110 -> upright)
ARMR = '<g id="b-armL">'
assert ARMR in BUNNY
i0 = BUNNY.index(ARMR); i1 = BUNNY.index('</g>', i0)
BUNNY = BUNNY[:i1] + f'<g id="bpw" transform="translate(-80,-70) rotate(-70)">{pinwheel(1.6, "B")}</g>' + BUNNY[i1:]
i0 = BUNNY.index('<path id="b-sad"'); i1 = BUNNY.index('/>', BUNNY.index('id="b-smile"')) + 2
BUNNY = BUNNY[:i0] + '<g id="b-rest">' + BUNNY[i0:i1] + '</g>' + BUNNY[i1:]

exec(open(f"{HERE}/helpers_part.py").read())
def look(x, t, y=0):
    x = max(-13, min(13, x)); y = max(-16, min(11, y)); tl(f'tl.to("#gwrap .pup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def blook(x, t, y=0):
    x = max(-12, min(12, x)); y = max(-8, min(8, y)); tl(f'tl.to(".bpup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def mlook(x, t, y=0):
    x = max(-5, min(5, x)); y = max(-5, min(5, y)); tl(f'tl.to(".mpup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def mtalk(lid): mithu_talk(CUE[lid], D[lid])

BOFF = 70 / BS     # Bunny's frame-1 offset to the right (local units), mid-zoom
def bulb_on(k, t):
    tl(f'tl.to("#bon{k}",{{opacity:1,duration:.08}},{f(t)}); tl.fromTo("#bh{k}",{{opacity:0,scale:.3}},{{opacity:1,scale:1.25,transformOrigin:"50% 50%",duration:.18,ease:"power2.out",immediateRender:false}},{f(t)}); tl.to("#bh{k}",{{scale:1,duration:.3}},{f(t+.18)});')
def num_card(n, t_in, t_en, t_out):
    tl(f'tl.fromTo("#n{n}",{{opacity:0,scale:.4}},{{opacity:1,scale:1,duration:.22,ease:"back.out(2.2)",immediateRender:false}},{f(t_in)});')
    tl(f'tl.fromTo("#ne{n}",{{opacity:.35}},{{opacity:1,duration:.08,immediateRender:false}},{f(t_en)}); tl.fromTo("#n{n} .ncard",{{scale:1}},{{scale:1.08,duration:.1,yoyo:true,repeat:1,immediateRender:false}},{f(t_en)});')
    tl(f'tl.to("#n{n}",{{opacity:0,scale:.7,duration:.12,ease:"power2.in"}},{f(t_out-.12)});')
def g_count(t, k):
    """small acting beat per number: trunk flick + squash, offset ear"""
    tl(f'tl.fromTo("#gsq",{{scaleY:1}},{{scaleY:.95,scaleX:1.03,svgOrigin:"0 0",duration:.1,yoyo:true,repeat:1,immediateRender:false}},{f(t)});')
    trunk(-46 if k % 2 == 0 else -20, t, .18)
    tl(f'tl.fromTo("{"#g-ear" if k % 2 else "#g-ear2"}",{{rotation:0}},{{rotation:{-12 if k % 2 else 12},duration:.12,yoyo:true,repeat:1,immediateRender:false}},{f(t+.05)});')

def build():
    tl('gsap.set(".word",{opacity:0,scale:.3}); gsap.set(".num",{opacity:0,scale:.4}); gsap.set(".ne",{opacity:.35}); gsap.set(".spk",{opacity:0});')
    tl('gsap.set("#g-trunk",{svgOrigin:"0 -352",rotation:-30}); gsap.set("#g-ear",{svgOrigin:"-90 -380"}); gsap.set("#g-ear2",{svgOrigin:"90 -380"});')
    tl('gsap.set("#b-earL",{svgOrigin:"-40 -300"}); gsap.set("#b-earR",{svgOrigin:"44 -300"});')
    tl('gsap.set("#m-hat",{opacity:0}); gsap.set("#fpw",{opacity:0});')
    nb = int(DUR / BEAT)
    tl(f'tl.to("#g-body",{{scaleY:.955,scaleX:1.022,svgOrigin:"0 0",duration:{BEAT/2},yoyo:true,repeat:{nb*2-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#g-head",{{y:8,rotation:2,svgOrigin:"0 -240",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.1);')
    tl(f'tl.to("#m-wing",{{rotation:-6,svgOrigin:"-24 -140",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#mbob",{{y:-8,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.2);')
    tl(f'tl.to("#b-head",{{rotation:3,svgOrigin:"0 -150",duration:{BEAT},yoyo:true,repeat:{nb-3},ease:"sine.inOut"}},0.15);')
    tl(f'tl.fromTo("#cl0",{{x:0}},{{x:40,duration:{DUR},ease:"none"}},0);')
    tl(f'tl.fromTo("#tulsi",{{rotation:-2}},{{rotation:2,transformOrigin:"50% 100%",duration:1.4,yoyo:true,repeat:{int(DUR/1.4)},ease:"sine.inOut"}},0);')
    for j in range(3):
        tl(f'tl.fromTo(".tw{j}",{{opacity:.35}},{{opacity:1,duration:{.7+.2*j},yoyo:true,repeat:{int(DUR/(.7+.2*j))},ease:"sine.inOut"}},{.1*j});')
    tl(f'tl.to("#pwrH",{{rotation:360,svgOrigin:"0 0",duration:1.2,repeat:{int(DUR/1.2)},ease:"none"}},0);')
    tl(f'tl.to("#pwrF",{{rotation:720,svgOrigin:"0 0",duration:1.2,repeat:{int(DUR/1.2)},ease:"none"}},0);')

    # ===== HOOK (frame 1): Bunny mid-zoom from the right, pinwheel up, card up; Golu startled facing her
    tl(f'gsap.set("#dbunny",{{x:{BOFF:.1f}}}); gsap.set("#speed",{{opacity:1}}); gsap.set("#wHook",{{opacity:1,scale:1}});')
    tl('gsap.set("#b-armR",{rotation:-100,svgOrigin:"60 -148"}); gsap.set("#b-armL",{rotation:60,svgOrigin:"-60 -148"});')
    tl('gsap.set("#gwrap .pup",{x:13,y:-6}); gsap.set(".bpup",{x:-12,y:-4}); gsap.set(".mpup",{x:5,y:0}); gsap.set("#rgolu",{y:-18});')
    tl('gsap.set("#g-happy",{opacity:0});')
    tl(f'tl.to("#dbunny",{{x:0,duration:.32,ease:"power3.out"}},0.001); tl.to("#speed",{{opacity:0,duration:.2}},0.2);')
    tl('tl.fromTo("#bsq",{scaleY:1},{scaleY:.86,scaleX:1.1,svgOrigin:"0 0",duration:.08,yoyo:true,repeat:1,immediateRender:false},0.32);')
    tl('tl.to("#rgolu",{y:0,duration:.25,ease:"bounce.out"},0.05);')
    tl(f'tl.to("#pwrB",{{rotation:540,svgOrigin:"0 0",duration:.7,ease:"power2.out"}},0);')
    b_hop(CUE["b0"] + .05, 30, .15)
    word_out("wHook", END("b0") + .02)
    # pinwheel blows off her paw on a HIGH arc above Golu's head onto Mithu's crown
    tp = T["pw"]
    hx, hy = MI[0] - 6 * MS, MI[1] - 150 * MS
    pa = (BUN[0] - 137.5 * BS, BUN[1] - 126 * BS)
    tl(f'tl.set("#bpw",{{opacity:0}},{f(tp)});')
    fly("#fpw", tp, pa, (hx, hy), 0, -28, BS, 1.05 * MS / 1.6, d=.8, hide=True, mid=(480, 1000))
    tl(f'tl.set("#m-hat",{{opacity:1}},{f(tp+.8)}); tl.fromTo("#m-all",{{scaleY:1}},{{scaleY:.88,svgOrigin:"0 0",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(tp+.8)});')
    sparkle_at(0, tp + .8)
    look(-2, tp + .1, -14); look(-13, tp + .45, -12); blook(-12, tp + .2, -8); mlook(2, tp + .3, -5)
    barm("R", 0, tp + .25, .3, "power2.inOut"); barm("L", 0, tp + .3, .3, "power2.inOut")
    mtalk("m1"); card("wHat", CUE["m1"], END("m1") + .1); mlook(3, CUE["m1"], 4)
    tl(f'tl.to("#mbody",{{scale:1.06,svgOrigin:"0 -100",duration:.25,yoyo:true,repeat:1,ease:"sine.inOut"}},{f(CUE["m1"])});')
    happy(CUE["m1"] + .2, END("m1") + .1)
    # g1 not yet (kind, laughing) ; g2 New Year tonight ; k1
    card("wNot", CUE["g1"], END("g1") + .1); look(12, CUE["g1"], -4)
    trunk(-12, CUE["g1"], .25); tl(f'tl.fromTo("#g-trunk",{{rotation:-12}},{{rotation:-30,svgOrigin:"0 -352",duration:.14,yoyo:true,repeat:3,immediateRender:false}},{f(CUE["g1"]+.25)});')
    ears(CUE["g1"], 10, .25); ears(END("g1"), 0, .3)
    tl(f'tl.to("#b-earL",{{rotation:-20,duration:.25}},{f(CUE["g1"]+.3)}); tl.to("#b-earR",{{rotation:16,duration:.28}},{f(CUE["g1"]+.36)});')
    tl(f'tl.to("#b-earL",{{rotation:0,duration:.3}},{f(END("g1")+.3)}); tl.to("#b-earR",{{rotation:0,duration:.3}},{f(END("g1")+.36)});')
    card("wNY", CUE["g2"], END("k1") + .12); look(-8, CUE["g2"], -16); trunk(-56, CUE["g2"], .3)
    garm("L", 70, CUE["g2"] + .1, .25); garm("L", 0, END("k1"), .3, "power2.inOut"); blook(-10, CUE["g2"], -8); mlook(4, CUE["g2"], -3)
    happy(CUE["k1"], END("k1")); bhappy(CUE["k1"], END("k1")); b_hop(CUE["k1"] + .05, 26)
    # g3 countdown ; k2 ; g4 go
    card("wCD", CUE["g3"], CUE["h10"] - .02); look(0, CUE["g3"], 2); trunk(-46, CUE["g3"], .3)
    tl(f'tl.fromTo("#rgolu",{{scale:1}},{{scale:1.05,svgOrigin:"0 0",duration:.18,yoyo:true,repeat:1,immediateRender:false}},{f(CUE["g3"]+.1)});')
    g_hop(T["go"] + .1, 20); trunk(-30, T["go"] + .3, .25)
    # ===== COUNT 10..4: Golu Hindi, kids English; one bulb per Hindi word
    for n in range(10, 3, -1):
        k = 10 - n; th, te = CUE[f"h{n}"], CUE[f"e{n}"]
        nxt = CUE[f"h{n-1}"] if n > 4 else END("e4") + .25
        num_card(n, th, te, nxt); bulb_on(k, th + .05); g_count(th, k)
        look((k % 3 - 1) * 6, th, -2)
        if n % 2 == 0: bhappy(te, te + .4)
        tl(f'tl.fromTo("#bsq",{{scaleY:1}},{{scaleY:.94,svgOrigin:"0 0",duration:.1,yoyo:true,repeat:1,immediateRender:false}},{f(te)});')
    # ===== PATIENCE: two foot taps, reach, stop, paw up, wait, two nods
    ft = T["taps"]
    for j in range(2):
        tl(f'tl.fromTo("#b-foot",{{rotation:0}},{{rotation:-14,svgOrigin:"10 -8",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(ft+j*.2)});')
    tl(f'tl.fromTo("#bsiti",{{attr:{{transform:"rotate(0)"}}}},{{attr:{{transform:"rotate(-10)"}},duration:.2,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(ft+.4)});')
    barm("R", -110, CUE["b1"], .25); blook(-12, CUE["b1"], -4)
    tl(f'tl.to("#b-armR",{{rotation:-122,svgOrigin:"60 -148",duration:.14,yoyo:true,repeat:3,ease:"sine.inOut"}},{f(CUE["b1"]+.3)});')
    card("wTurn", CUE["b1"], END("b1") + .3); look(13, CUE["b1"], 2)
    g5 = CUE["g5"]
    g_nod(g5 - .5); g_nod(g5 - .15); barm("R", 0, g5 + .3, .25, "power2.inOut"); happy(g5, END("g5")); card("wYours", g5, END("g5") + .12)
    trunk(-10, g5, .3); trunk(-30, END("g5"), .3, "sine.inOut")
    # ===== BUNNY 3, 2, 1
    for n in (3, 2, 1):
        k = 10 - n; th, te = CUE[f"bh{n}"], CUE[f"e{n}"]
        nxt = CUE[f"bh{n-1}"] if n > 1 else END("e1") + .2
        num_card(n, th, te, nxt); bulb_on(k, th + .05)
        b_hop(th, 34 + 8 * (3 - n), .14); barm("L" if n % 2 else "R", 100 if n % 2 else -100, th, .14); barm("L" if n % 2 else "R", 0, th + .4, .2, "power2.inOut")
        look(13, th, -2); tl(f'tl.fromTo("#gsq",{{scaleY:1}},{{scaleY:.95,svgOrigin:"0 0",duration:.1,yoyo:true,repeat:1,immediateRender:false}},{f(te)});')
    happy(CUE["e1"], CUE["e1"] + .6); g_nod(CUE["e1"] + .1)
    # ===== CELEBRATION
    tc = CUE["g6"]
    for k in range(10): tl(f'tl.fromTo("#bh{k}",{{scale:1}},{{scale:1.3,transformOrigin:"50% 50%",duration:.12,yoyo:true,repeat:1,immediateRender:false}},{f(tc+.04*k)});')
    card("wHNY", tc, END("k3") + .3)
    for i, (x, fl, dl) in enumerate(BAL):
        tl(f'tl.fromTo("#bal{i}",{{attr:{{transform:"translate({x},{BAL_DOWN})"}}}},{{attr:{{transform:"translate({x},{BAL_UP - 16*i})"}},duration:.9,ease:"back.out(1.4)",immediateRender:false}},{f(tc+dl)});')
        tl(f'tl.fromTo("#balb{i}",{{rotation:-5}},{{rotation:5,transformOrigin:"50% 100%",duration:.7,yoyo:true,repeat:{int((T["sink"]-tc)/.7)},ease:"sine.inOut",immediateRender:false}},{f(tc+dl+.9)});')
    tl(f'tl.set("#conf",{{opacity:1}},{f(tc)}); tl.to("#conf",{{opacity:0,duration:.4}},{f(T["sink"]-.2)});')
    rnd = random.Random(7)
    for kk in range(34):
        dy = rnd.uniform(620, 980); dx = rnd.uniform(-60, 60); rr = rnd.uniform(-540, 540); dd = rnd.uniform(2.4, 3.6)
        tl(f'tl.fromTo(".cf[data-k=\\"{kk}\\"]",{{x:0,y:-260,rotation:0}},{{x:{dx:.0f},y:{dy:.0f},rotation:{rr:.0f},transformOrigin:"50% 50%",duration:{dd:.2f},ease:"power1.in",immediateRender:false}},{f(tc+rnd.uniform(0,.4))});')
    tl(f'tl.to("#floorglow",{{opacity:.22,duration:.4}},{f(tc)}); tl.to("#floorglow",{{opacity:.12,duration:.4}},{f(T["sink"])});')
    happy(tc, END("k3")); bhappy(tc + .05, END("k3"))
    garm("L", 95, tc, .2); garm("R", -95, tc + .1, .2); garm("L", 0, END("k3") + .1, .3, "power2.inOut"); garm("R", 0, END("k3") + .16, .3, "power2.inOut")
    trunk(-46, tc, .2); g_hop(tc + .05, 30); g_hop(CUE["k3"] + .1, 24)
    bunny_cheer(tc + .08, 1.2); b_hop(tc + .1, 40); b_hop(CUE["k3"] + .15, 36)
    tl(f'tl.to("#m-wing",{{rotation:-34,svgOrigin:"-24 -140",duration:.12,yoyo:true,repeat:7}},{f(CUE["k3"])});')
    # ===== VIEWER: tonight, count down together — bulbs chase 10 -> 1
    card("wTonight", CUE["g7"], END("g7") + .25); look(0, CUE["g7"], 4)
    trunk(-14, CUE["g7"], .3); trunk(-30, END("g7"), .3, "sine.inOut")
    for k in range(10):
        tl(f'tl.fromTo("#bh{k}",{{scale:1}},{{scale:1.35,transformOrigin:"50% 50%",duration:.1,yoyo:true,repeat:1,immediateRender:false}},{f(CUE["g7"]+.2+.12*k)});')
    tl(f'tl.fromTo("#rgolu",{{scale:1}},{{scale:1.04,svgOrigin:"0 0",duration:.3,ease:"power2.out",immediateRender:false}},{f(CUE["g7"])}); tl.to("#rgolu",{{scale:1,svgOrigin:"0 0",duration:.3}},{f(END("g7"))});')
    # bye
    by = CUE["x1"]
    word_in("wBye", by); word_out("wBye", DUR - .62)
    happy(by + .05, END("k5")); garm("R", -95, by + .1, .2); tl(f'tl.fromTo("#g-trunk",{{rotation:-46}},{{rotation:-14,svgOrigin:"0 -352",duration:.18,yoyo:true,repeat:5,immediateRender:false}},{f(by+.3)});')
    garm("R", 0, by + 1.4, .25, "power2.inOut")
    bhappy(CUE["k5"], END("k5")); barm("L", 95, CUE["k5"], .2); barm("L", 0, CUE["k5"] + .9, .25, "power2.inOut")
    # ===== LOOP RESET: balloons sink, lights go off in a sparkle sweep, pinwheel floats back to Bunny, Bunny zips off right
    sk = T["sink"]
    for i, (x, fl, dl) in enumerate(BAL):
        tl(f'tl.to("#bal{i}",{{attr:{{transform:"translate({x},{BAL_DOWN})"}},duration:.7,ease:"power2.in"}},{f(sk+dl)});')
    for k in range(10):
        tl(f'tl.to("#bon{k}",{{opacity:0,duration:.1}},{f(sk+.3+.04*k)}); tl.to("#bh{k}",{{opacity:0,duration:.12}},{f(sk+.3+.04*k)});')
    lp = DUR - 1.0
    fly("#fpw", lp - .1, (hx, hy), pa, -28, 0, 1.05 * MS / 1.6, BS, d=.55, hide=True, mid=(480, 1010))
    tl(f'tl.set("#m-hat",{{opacity:0}},{f(lp-.1)}); tl.set("#bpw",{{opacity:1}},{f(lp+.45)});')
    tl(f'tl.fromTo("#m-all",{{rotation:0}},{{rotation:-10,svgOrigin:"0 0",duration:.15,yoyo:true,repeat:1,immediateRender:false}},{f(lp-.15)});')
    barm("R", -100, lp + .3, .18); barm("L", 60, lp + .35, .18)
    tl(f'tl.to("#dbunny",{{x:{BOFF:.1f},duration:.3,ease:"power3.in"}},{f(DUR-.32)}); tl.to("#speed",{{opacity:1,duration:.1}},{f(DUR-.3)});')
    tl(f'tl.to("#rgolu",{{y:-18,duration:.2,ease:"power2.out"}},{f(DUR-.24)});')
    look(13, DUR - .4, -6); blook(-12, DUR - .4, -4); mlook(5, DUR - .4, 0)
    word_in("wHook", DUR - .4)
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
    build()
    mithu = f'<g filter="url(#f3d)"><g transform="translate({MI[0]},{MI[1]}) scale({MS})"><g id="mbob"><g id="mbody">{MITHU}</g></g></g></g>'
    golu = (f'<ellipse cx="{GX}" cy="{GY+8}" rx="150" ry="20" fill="#4e4a80" opacity=".25"/>'
            f'<g id="pgolu" transform="translate({GX},{GY}) scale({GS})"><g id="rgolu"><g id="lean" transform="rotate(0)"><g id="gsq"><g id="gwrap" filter="url(#f3d)">{GOLU}</g></g></g></g></g>')
    speed = ''.join(f'<path d="M{60+i*14},{-300+i*70} h{170-i*20}" stroke="#ffffff" stroke-width="{14-i*2}" stroke-linecap="round" opacity="{.9-i*.15}"/>' for i in range(4))
    bunny = (f'<g id="pbunny" transform="translate({BUN[0]},{BUN[1]}) scale({BS})"><g id="dbunny"><g id="speed" opacity="0">{speed}</g><g id="rbunny"><g id="bsq"><g id="bsiti" transform="rotate(0)">'
             f'<g filter="url(#f3d)">{BUNNY}</g></g></g></g></g></g>')
    fpw = f'<g id="fpw" opacity="0" transform="translate(0,0)">{pinwheel(1.6, "F")}</g>'
    svg = f'''<svg id="world" viewBox="0 0 1080 1920" width="1080" height="1920" xmlns="http://www.w3.org/2000/svg">
<defs>{defs}<filter id="fblurH" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="5"/></filter></defs>
<g transform="translate({-X0*Z:.1f},{-Y0*Z:.1f}) scale({Z})">
{rooftop()}
{mithu}
{golu}
{pidha(BUN[0], BUN[1] + 6, 160)}
{bunny}
{fpw}
{confetti()}
<rect id="warm" x="0" y="0" width="1200" height="2400" fill="#ffb86b" opacity=".07" style="mix-blend-mode:screen"/>
{sparkle("sp0", MI[0] - 10 * MS, MI[1] - 220 * MS, .9)}
</g>
</svg>'''
    css = """
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-latin-800-normal.woff2) format("woff2");font-weight:800}
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-devanagari-800-normal.woff2) format("woff2");font-weight:800;unicode-range:U+0900-097F,U+1CD0-1CF9,U+200C-200D,U+20A8,U+20B9,U+25CC,U+A830-A839,U+A8E0-A8FF}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#7f78cc}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Baloo2,sans-serif}
#cam{position:absolute;inset:0}
#punch{position:absolute;inset:0;transform-origin:50% 60%}
#world{position:absolute;inset:0}
#ovl{position:absolute;inset:0}
.word{position:absolute;left:120px;width:780px;top:384px;text-align:center;line-height:1.08;white-space:nowrap}
.word .card{display:inline-block;background:rgba(255,246,232,.92);border-radius:48px;padding:8px 36px 14px}
.word .hi{font-size:96px;font-weight:800;-webkit-text-stroke:16px #fff;paint-order:stroke fill;text-shadow:0 10px 0 rgba(20,20,60,.22)}
.word .en{font-size:62px;font-weight:800;-webkit-text-stroke:14px #fff;paint-order:stroke fill;margin-top:4px;text-shadow:0 8px 0 rgba(20,20,60,.22)}
.word.sm .hi{font-size:78px}
.word.sm .en{font-size:56px;margin-top:0}
.badge{position:absolute;top:296px;left:120px;padding:10px 24px;border-radius:40px;background:rgba(255,255,255,.94);color:#1565c0;font-size:34px;font-weight:800;box-shadow:0 6px 0 rgba(20,20,60,.2)}
.num{position:absolute;left:120px;width:780px;top:372px;text-align:center}
.num .ncard{display:inline-block;min-width:400px;background:rgba(255,248,236,.95);border:9px solid;border-radius:56px;padding:0 40px 16px;box-shadow:0 10px 0 rgba(20,20,60,.22)}
.num .dig{font-size:290px;font-weight:800;line-height:.95;-webkit-text-stroke:14px #fff;paint-order:stroke fill;text-shadow:0 12px 0 rgba(20,20,60,.25)}
.num .nh{font-size:96px;font-weight:800;line-height:1.05}
.num .ne{font-size:66px;font-weight:800;line-height:1.05;color:#1565c0}
"""
    fit = """
function fitWords(){ document.querySelectorAll('.word .card > div').forEach(function(el){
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
