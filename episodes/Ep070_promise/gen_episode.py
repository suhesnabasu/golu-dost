"""Golu & Dost Ep 70 — गोलू की कहानियाँ #18: वादा निभाओ | Keep Your Promise (Sat 2 Jan 2027, evening slot).
Set: Golu's KITCHEN on a WINTER EVENING (dusk window + smiling moon top-left with Mithu on the sill, warm wall, jar shelf, pendant lamp,
holiday string-lights, open doorway right, low wooden table with a steel plate, Bunny's pink stool right).
Story: Chunmun (silent) brings Nani's big til LADDOO in a green leaf DONA and asks Golu to keep it safe -> "पक्का वादा!" -> Chunmun zips off ->
sweet smell, Golu's trunk creeps toward it by itself -> "नहीं-नहीं, सूँड! वादा किया है!" -> Bunny zooms in, reaches, stops herself
("किसका है?"), asks "मेरी बारी? मैं भी पहरा दूँ?" -> two nods -> guard march -> Mithu "Yummy!" -> "ना-ना!" -> "Promise! Promise!" ->
Chunmun back, laddoo safe (joy) -> lesson -> Chunmun shares in 4 -> the empty leaf dona flips onto Mithu (hat #63) -> question -> bye ->
magic-sparkle reset: Chunmun hops back with a new laddoo = frame 1.
usage: python3 gen_episode.py <project dir>"""
import json, math, sys, os, random
PROJ = sys.argv[1]; BEAT = 0.5
HERE = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(f"{HERE}/timing.json")); DUR = T["DUR"]; D = T["D"]
CUE = dict((k, v) for k, v in T["CUES"])
lips = json.load(open(f"{PROJ}/assets/lips.json"))
END = lambda lid: CUE[lid] + D[lid]
def f(v): return f"{v:.3f}"

exec(open(f"{HERE}/golu_rig_ep20.py").read())          # GOLU (indoors: sweater/cap stay hidden), ns, rg
F3D = tsrc[tsrc.index('<filter id="f3d"'):tsrc.index('</filter>') + len('</filter>')]
MITHU = open(f"{HERE}/mithu_src.txt").read()
BUNNY = open(f"{HERE}/bunny_v2.svg.txt").read()
sys.path.insert(0, "/home/claude/golu_pipeline")
import props22

def lg(id_, stops, x2=0, y2=1):
    return f'<linearGradient id="{id_}" x1="0" y1="0" x2="{x2}" y2="{y2}">' + "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops) + '</linearGradient>'
MOUSE_DEFS = "".join(props22.rg(i, s, cx, cy, r) for i, s, cx, cy, r in [
    ("gMouse", [(0, "#efe8fb"), (.55, "#b9a9d6"), (1, "#8a78b0")], "38%", "30%", "75%"),
    ("gMEar", [(0, "#d9cdf0"), (1, "#9a88c2")], "40%", "35%", "70%"),
    ("gMEarIn", [(0, "#ffd6df"), (1, "#ff9fb4")], "45%", "40%", "70%"),
    ("gMBelly", [(0, "#ffffff"), (1, "#efe6f7")], "45%", "35%", "70%"),
    ("gMNose", [(0, "#ffc4d2"), (1, "#ff6f91")], "35%", "30%", "70%")])
defs = ns["defs"] + F3D + MOUSE_DEFS + "".join([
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
    rg("gLad", [(0, "#ffe19a"), (.45, "#f2b04a"), (.85, "#d9892a"), (1, "#b8701f")], "36%", "30%", "75%"),
    rg("gDona", [(0, "#b6e38a"), (.55, "#6fbf4a"), (1, "#3f8a2e")], "40%", "25%", "80%"),
    rg("gLamp", [(0, "#ffe9a8"), (1, "#ffe9a800")], "50%", "50%", "50%"),
    rg("gStool", [(0, "#ffc1d8"), (.6, "#ff86b0"), (1, "#d9588a")], "38%", "28%", "80%"),
    rg("gMoon", [(0, "#fffbe0"), (1, "#ffe08a")], "40%", "35%", "70%"),
    lg("gWallK", [(0, "#ffe9cf"), (.6, "#ffdcb6"), (1, "#f8c99c")]),
    lg("gDusk", [(0, "#4b4fa8"), (.4, "#7f78cc"), (.75, "#e7a2b4"), (1, "#ffd4a8")]),
    lg("gWoodK", [(0, "#d99a5b"), (1, "#a8693a")]),
    lg("gFloorK", [(0, "#f2d3a2"), (1, "#e4a86a")]),
    lg("gSteel", [(0, "#f4f7fb"), (.45, "#c9d2dd"), (.55, "#eef2f7"), (1, "#9eabbb")], 1, 0),
    lg("gHall", [(0, "#fff3dc"), (1, "#ffe0b8")]),
    lg("gShade", [(0, "#ffb266"), (1, "#f0802a")]),
])

# ---------------- layout (screen coords, no world zoom) ----------------
GX, GY, GS = 380, 1780, .8          # Golu, left of the table
BUN = (880, 1650); BS = .56         # Bunny on her pink stool (right), face <= x 930
MI = (200, 1112); MS = .7           # Mithu on the window sill (top-left)
MZ = (770, 1600); MZS = .9          # Chunmun on the table (right end)
PLATE = (650, 1598)                 # steel plate centre on the table top
LAD0 = (MZ[0], 1476)                # laddoo (dona bottom) held over Chunmun's head
LADP = (PLATE[0], 1592)             # laddoo on the plate
LADS = (650, 1592)                  # plate slid toward Chunmun (g9)
WZ, WX0, WY0 = 1.15, 95, 190     # world zoom (cast bigger on a phone)
TIP = (GX + GS * 70, GY + GS * -268)

def mouse_rig():
    return (f'<g id="mz" transform="translate({MZ[0]},{MZ[1]}) scale({MZS})"><g id="mzh"><g id="mzs" transform="scale(1,1)">'
            f'<g filter="url(#f3d)">{props22.mouse()}</g></g></g></g>')

def dona(s=1.0, gid=None):
    vein = "".join(f'<path d="M{x},-4 L{x*1.35:.0f},-34" stroke="#2f7a24" stroke-width="2.5" opacity=".55"/>' for x in (-36, -18, 0, 18, 36))
    return ((f'<g id="{gid}">' if gid else '<g>') + f'<g transform="scale({s})">'
            '<path d="M-60,-36 Q0,-46 60,-36 L44,0 Q0,8 -44,0Z" fill="url(#gDona)"/>' + vein +
            '<path d="M-60,-36 Q0,-46 60,-36" stroke="#2f7a24" stroke-width="4" fill="none" stroke-linecap="round"/>'
            '<path d="M-64,-38 l8,-10 l6,10 l8,-10 l6,10 l8,-10 l6,10 l8,-10 l6,10 l8,-10 l6,10 l8,-10 l6,10 l8,-10 l6,10 l8,-10 l6,10" '
            'stroke="#8fd16a" stroke-width="3" fill="none" stroke-linejoin="round" opacity=".8"/>'
            '<ellipse cx="-22" cy="-20" rx="14" ry="5" fill="#eaffd0" opacity=".4"/></g></g>')
def sesame(rnd, n, r):
    out = ""
    for _ in range(n):
        a = rnd.uniform(0, 2 * math.pi); d = r * math.sqrt(rnd.uniform(0, .85))
        out += f'<ellipse cx="{d*math.cos(a):.1f}" cy="{d*math.sin(a):.1f}" rx="3.2" ry="1.9" fill="#fff6dc" transform="rotate({rnd.uniform(0,180):.0f} {d*math.cos(a):.1f} {d*math.sin(a):.1f})"/>'
    return out
def laddoo_ball(r=54, seed=70):
    rnd = random.Random(seed)
    return (f'<circle r="{r}" fill="url(#gLad)"/>' + sesame(rnd, 34, r) +
            f'<ellipse cx="{-r*.35:.0f}" cy="{-r*.42:.0f}" rx="{r*.32:.0f}" ry="{r*.16:.0f}" fill="#fff8e0" opacity=".55" transform="rotate(-24 {-r*.35:.0f} {-r*.42:.0f})"/>')
def lad_group():
    """#lad = dona + laddoo ball, origin = dona bottom centre; moved only by attr transform (ladto)."""
    return (f'<g id="lad" transform="translate({LAD0[0]},{LAD0[1]}) rotate(0) scale(1)">'
            f'<g id="lball" transform="translate(0,-84) scale(1)">{laddoo_ball()}'
            '<g id="crack" opacity="0"><path d="M0,-54 L4,-20 L-3,6 L2,54 M-54,2 L-20,-2 L8,4 L54,-1" stroke="#a8601a" stroke-width="4" fill="none" stroke-linecap="round"/></g></g>'
            + dona(1.0, "ldona") +
            '<g transform="translate(34,-14)"><rect x="-6" y="-2" width="44" height="22" rx="5" fill="#fff3d6" stroke="#c98a4e" stroke-width="2" transform="rotate(12)"/>'
            '<text x="16" y="15" text-anchor="middle" font-family="Baloo2" font-weight="800" font-size="14" fill="#8a4a1a" transform="rotate(12)" data-layout-ignore="true">नानी</text></g>'
            '</g>')
LADST = {"p": LAD0, "r": 0, "s": 1.0}
def ladto(t, p, r=0, s=1.0, d=.4, ease="power2.inOut", mid=None):
    a = f'translate({LADST["p"][0]:.1f},{LADST["p"][1]:.1f}) rotate({LADST["r"]:.1f}) scale({LADST["s"]:.3f})'
    b = f'translate({p[0]:.1f},{p[1]:.1f}) rotate({r:.1f}) scale({s:.3f})'
    if mid:
        m = f'translate({mid[0]:.1f},{mid[1]:.1f}) rotate({(LADST["r"]+r)/2:.1f}) scale({(LADST["s"]+s)/2:.3f})'
        tl(f'tl.fromTo("#lad",{{attr:{{transform:"{a}"}}}},{{attr:{{transform:"{m}"}},duration:{d/2},ease:"power2.out",immediateRender:false}},{f(t)});')
        tl(f'tl.fromTo("#lad",{{attr:{{transform:"{m}"}}}},{{attr:{{transform:"{b}"}},duration:{d/2},ease:"power2.in",immediateRender:false}},{f(t+d/2)});')
    else:
        tl(f'tl.fromTo("#lad",{{attr:{{transform:"{a}"}}}},{{attr:{{transform:"{b}"}},duration:{d},ease:"{ease}",immediateRender:false}},{f(t)});')
    LADST.update(p=p, r=r, s=s)
def piece(k, r=27):
    rnd = random.Random(700 + k)
    return (f'<g id="pc{k}" opacity="0" transform="translate(0,0)"><circle r="{r}" fill="url(#gLad)"/>{sesame(rnd, 9, r)}'
            f'<ellipse cx="-8" cy="-10" rx="8" ry="4" fill="#fff8e0" opacity=".55"/></g>')

# ---------------- set ----------------
def wall():
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="#ffffff" opacity=".28"/>' for x in range(40, 1080, 90) for y in range(120 + (x // 90 % 2) * 45, 1600, 90))
    return f'<rect width="1080" height="1720" fill="url(#gWallK)"/>{dots}'
def window():
    stars = "".join(f'<g transform="translate({x},{y}) scale({s})"><path class="tw" d="M0,-12 L3,-3 L12,0 L3,3 L0,12 L-3,3 L-12,0 L-3,-3Z" fill="#fff7c8"/></g>'
                    for x, y, s in [(120, 820, .9), (200, 900, .6), (270, 800, .7), (150, 990, .5), (380, 960, .6)])
    moon = ('<g transform="translate(330,860)"><g id="moon"><circle r="46" fill="url(#gMoon)"/><circle cx="22" cy="-14" r="40" fill="#7f78cc"/>'
            '<path d="M-30,-6 q6,-6 12,0" stroke="#8a6a20" stroke-width="4" fill="none" stroke-linecap="round"/>'
            '<path d="M-28,12 q8,8 16,0" stroke="#8a6a20" stroke-width="4" fill="none" stroke-linecap="round"/>'
            '<ellipse cx="-34" cy="6" rx="6" ry="4" fill="#ffab91" opacity=".7"/></g></g>')
    return ('<rect x="62" y="752" width="376" height="376" rx="26" fill="#a8693a"/>'
            '<rect x="80" y="770" width="340" height="340" rx="18" fill="url(#gDusk)"/>'
            '<ellipse cx="170" cy="1080" rx="150" ry="40" fill="#9e7fc8" opacity=".55"/><ellipse cx="350" cy="1094" rx="120" ry="34" fill="#8a6cba" opacity=".55"/>'
            + stars + moon +
            '<path d="M250,770 V1110 M80,940 H420" stroke="#a8693a" stroke-width="12"/>'
            '<path d="M96,790 L150,790 L96,860Z" fill="#ffffff" opacity=".18"/>'
            '<path d="M62,752 Q40,940 70,1110 L110,1110 Q80,940 100,752Z" fill="#ff9ab8" opacity=".85"/>'
            '<path d="M438,752 Q460,940 430,1110 L390,1110 Q420,940 400,752Z" fill="#ff9ab8" opacity=".85"/>'
            '<rect x="40" y="1110" width="420" height="30" rx="10" fill="url(#gWoodK)"/><rect x="40" y="1110" width="420" height="8" rx="4" fill="#f0c088" opacity=".7"/>')
def lights():
    pts = []; out = '<path d="M20,690 Q270,760 540,700 Q810,760 1060,690" stroke="#6a4a2a" stroke-width="3" fill="none"/>'
    cols = ["#ff5f7a", "#ffd23f", "#4fc3f7", "#7ee07a", "#ff9a3c", "#c48cff"]
    for k in range(17):
        x = 40 + k * 60
        y = (690 + (760 - 690) * 4 * ((x - 20) / 520) * (1 - (x - 20) / 520)) if x <= 540 else (700 + (760 - 700) * 4 * ((x - 540) / 520) * (1 - (x - 540) / 520))
        cls = "bA" if k % 2 else "bB"
        out += (f'<g transform="translate({x},{y+6:.0f})"><rect x="-4" y="-8" width="8" height="8" fill="#6a4a2a"/>'
                f'<circle class="halo {cls}" r="20" fill="{cols[k%6]}" opacity=".3"/><ellipse rx="8" ry="11" cy="6" fill="{cols[k%6]}"/>'
                f'<ellipse cx="-3" cy="2" rx="2.5" ry="4" fill="#fff" opacity=".7"/></g>')
    return out
def shelf():
    jar = lambda x, c, h, lid: (f'<g transform="translate({x},1040)"><rect x="-30" y="{-h}" width="60" height="{h}" rx="14" fill="{c}" opacity=".9"/>'
                                f'<rect x="-34" y="{-h-14}" width="68" height="18" rx="7" fill="{lid}"/><rect x="-20" y="{-h+12}" width="10" height="{h-28}" rx="5" fill="#fff" opacity=".4"/></g>')
    return ('<rect x="520" y="1040" width="270" height="20" rx="8" fill="url(#gWoodK)"/><path d="M548,1060 l0,26 M762,1060 l0,26" stroke="#a8693a" stroke-width="10" stroke-linecap="round"/>'
            + jar(565, "#ffc4d6", 74, "#e86a92") + jar(640, "#fff0a8", 92, "#e0a100") + jar(715, "#c8f0dc", 66, "#2f9f7a") +
            '<g transform="translate(770,1040)"><path d="M-14,0 L-18,-30 L18,-30 L14,0Z" fill="#d9774a"/><path d="M0,-30 q-20,-30 -8,-52 M0,-30 q16,-26 10,-50 M0,-30 q2,-30 0,-44" stroke="#3fa34a" stroke-width="8" fill="none" stroke-linecap="round"/></g>')
def lamp():
    return ('<path d="M650,0 V770" stroke="#6a4a2a" stroke-width="4"/>'
            '<ellipse id="lampglow" cx="650" cy="900" rx="330" ry="260" fill="url(#gLamp)" opacity=".45" style="mix-blend-mode:screen"/>'
            '<path d="M596,830 Q650,740 704,830Z" fill="url(#gShade)"/><ellipse cx="650" cy="830" rx="56" ry="10" fill="#ffd48a"/>'
            '<circle cx="650" cy="842" r="12" fill="#fff3c0"/><path d="M620,800 Q640,780 660,774" stroke="#ffd3a0" stroke-width="5" fill="none" opacity=".7" stroke-linecap="round"/>')
def door():
    return ('<rect x="842" y="1000" width="210" height="720" rx="0" fill="url(#gHall)"/>'
            '<path d="M842,1720 V1060 Q947,930 1052,1060 V1720" stroke="#8a5530" stroke-width="22" fill="none"/>'
            '<path d="M842,1720 V1060 Q947,930 1052,1060 V1720 L1080,1720 L1080,900 L820,900 L820,1720Z" fill="url(#gWallK)"/>'
            '<path d="M842,1720 V1060 Q947,930 1052,1060 V1720" stroke="#8a5530" stroke-width="22" fill="none"/>'
            '<ellipse cx="947" cy="1700" rx="90" ry="14" fill="#e6b27a" opacity=".6"/>')
def floor():
    planks = "".join(f'<path d="M0,{y} H1080" stroke="#d9955a" stroke-width="3" opacity=".5"/>' for y in (1760, 1820, 1890))
    return (f'<rect y="1700" width="1080" height="220" fill="url(#gFloorK)"/>{planks}'
            '<rect y="1696" width="1080" height="14" fill="#d08a50"/>'
            '<ellipse cx="540" cy="1800" rx="420" ry="70" fill="#5fb8a8" opacity=".55"/><ellipse cx="540" cy="1800" rx="380" ry="56" fill="none" stroke="#fff5e0" stroke-width="6" stroke-dasharray="4 14" opacity=".8"/>')
def table():
    x0, x1, top = 515, 830, 1604
    return (f'<ellipse cx="{(x0+x1)/2}" cy="1742" rx="190" ry="16" fill="#5a3a2a" opacity=".2"/>'
            f'<rect x="{x0+24}" y="{top+20}" width="22" height="118" rx="8" fill="#9a5f33"/><rect x="{x1-46}" y="{top+20}" width="22" height="118" rx="8" fill="#9a5f33"/>'
            f'<rect x="{x0}" y="{top}" width="{x1-x0}" height="30" rx="12" fill="url(#gWoodK)"/><rect x="{x0+6}" y="{top+2}" width="{x1-x0-12}" height="8" rx="4" fill="#f0c088" opacity=".7"/>'
            f'<rect x="{x0+14}" y="{top+30}" width="{x1-x0-28}" height="16" rx="6" fill="#a8693a"/>')
def plate():
    x, y = PLATE
    return (f'<g id="plate"><ellipse cx="{x}" cy="{y+4}" rx="100" ry="22" fill="#5a3a2a" opacity=".18"/><ellipse cx="{x}" cy="{y}" rx="98" ry="22" fill="url(#gSteel)"/>'
            f'<ellipse cx="{x}" cy="{y-2}" rx="76" ry="15" fill="#dfe6ee"/><ellipse cx="{x-34}" cy="{y-8}" rx="22" ry="4" fill="#fff" opacity=".7"/></g>')
def stool():
    x, y = BUN
    return (f'<g><ellipse cx="{x}" cy="1742" rx="86" ry="13" fill="#5a3a2a" opacity=".2"/><rect x="{x-52}" y="{y+6}" width="16" height="84" rx="6" fill="#c9457a"/><rect x="{x+36}" y="{y+6}" width="16" height="84" rx="6" fill="#c9457a"/>'
            f'<ellipse cx="{x}" cy="{y+4}" rx="78" ry="22" fill="url(#gStool)"/><ellipse cx="{x-24}" cy="{y-2}" rx="26" ry="6" fill="#fff" opacity=".45"/></g>')

def smell():
    out = ""
    for k in range(3):
        x0, y0 = PLATE[0] - 8 + 26 * k, PLATE[1] - 150
        out += (f'<path id="sm{k}" d="M{x0},{y0} C{x0-22},{y0-40} {x0+22},{y0-70} {x0-8},{y0-105} S{x0+40},{y0-150} {x0+52-6*k},{y0-185}" '
                f'pathLength="1" stroke="#ffc94a" stroke-width="{10-2*k}" fill="none" stroke-linecap="round" stroke-dasharray=".4 .6" stroke-dashoffset="1" opacity="0"/>')
    return out
def speed():
    return '<g id="speed" opacity="0">' + "".join(f'<path d="M{x},{y} h{w}" stroke="#ffffff" stroke-width="10" stroke-linecap="round" opacity=".85"/>'
                                                   for x, y, w in [(930, 1470, 150), (960, 1530, 120), (940, 1590, 140)]) + '</g>'

WORDS = [
    ("wHook", ["इतना बड़ा लड्डू!"], ["Such a big laddoo!"], "#c25a00"),
    ("wSafe", ["संभाल के रखूँ?"], ["Keep it safe?"], "#6a1fc2"),
    ("wPromise", ["पक्का वादा!"], ["I promise!"], "#c2185b"),
    ("wSmell", ["मीठी ख़ुशबू!"], ["Sweet smell!"], "#c25a00"),
    ("wNo", ["वादा किया है!"], ["I promised!"], "#c2185b"),
    ("wTurn", ["मेरी बारी?"], ["My turn?"], "#00838f"),
    ("wGuard", ["साथ में पहरा!"], ["Let's guard it!"], "#2e7d32"),
    ("wLesson", ["वादा किया, तो निभाओ!"], ["Keep your promise!"], "#c2185b"),
    ("wShare", ["धन्यवाद, चुनमुन!"], ["Thank you, Chunmun!"], "#6a1fc2"),
    ("wQ", ["किससे वादा?"], ["Who did you promise?"], "#6a1fc2"),
    ("wBye", ["कल फिर मिलेंगे!"], ["See you tomorrow!"], "#6a1fc2"),
]
def overlays():
    w = '<div class="badge">गोलू की कहानियाँ #18 · Golu\'s Stories</div>'
    for i, his, ens, hc in WORDS:
        w += (f'<div class="word" id="{i}"><div class="card">' + "".join(f'<div class="hi" style="color:{hc}">{h}</div>' for h in his)
              + "".join(f'<div class="en" id="{i}e" style="color:#1565c0">{e}</div>' for e in ens)
              + ('<div class="tag">कल नई कहानी! · New story tomorrow!</div>' if i == "wBye" else "")
              + ('<div class="dots"><span id="d0"></span><span id="d1"></span><span id="d2"></span></div>' if i == "wQ" else "") + '</div></div>')
    return w

# Mithu's hat #63 = the green leaf DONA, upside down as a little dome on his crown
HATG = ('<g id="m-hat"><g transform="translate(12,-282) rotate(-10)"><g id="m-hats" transform="scale(1)"><g transform="rotate(180) scale(1.05)">'
        + dona(1.0) + '</g></g></g></g>')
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
def lean(t, a, d=.3, ease="power2.inOut"):
    tl(f'tl.to("#lean",{{attr:{{transform:"rotate({a})"}},duration:{d},ease:"{ease}"}},{f(t)});')
def gx(t, x, d=.4, ease="power2.inOut"):
    tl(f'tl.to("#rgolu",{{x:{x},duration:{d},ease:"{ease}"}},{f(t)});')
def worry(t0, t1):
    tl(f'tl.set("#g-brow",{{opacity:0}},{f(t0)}); tl.set("#g-worry",{{opacity:1}},{f(t0)}); tl.set("#g-brow",{{opacity:1}},{f(t1)}); tl.set("#g-worry",{{opacity:0}},{f(t1)});')
MZST = {"p": MZ, "s": MZS}
def mzto(t, p, d=.35, ease="power2.inOut"):
    a = f'translate({MZST["p"][0]:.1f},{MZST["p"][1]:.1f}) scale({MZS})'; b = f'translate({p[0]:.1f},{p[1]:.1f}) scale({MZS})'
    tl(f'tl.fromTo("#mz",{{attr:{{transform:"{a}"}}}},{{attr:{{transform:"{b}"}},duration:{d},ease:"{ease}",immediateRender:false}},{f(t)});'); MZST["p"] = p
def mz_hop(t, h=26, d=.14): tl(f'tl.fromTo("#mzh",{{y:0}},{{y:{-h},duration:{d},yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def mz_sq(t): tl(f'tl.fromTo("#mzs",{{attr:{{transform:"scale(1,1)"}}}},{{attr:{{transform:"scale(1.12,0.86)"}},duration:.08,yoyo:true,repeat:1,immediateRender:false}},{f(t)});')
def mzarm(side, rot, t, d=.2, ease="back.out(2)"):
    sel, o = ("#mo-armL", "-30 -52") if side == "L" else ("#mo-armR", "30 -52")
    tl(f'tl.to("{sel}",{{rotation:{rot},svgOrigin:"{o}",duration:{d},ease:"{ease}"}},{f(t)});')
def mzhappy(t0, t1):
    tl(f'tl.set("#mo-eyes",{{opacity:0}},{f(t0)}); tl.set("#mo-happy",{{opacity:1}},{f(t0)}); tl.set("#mo-eyes",{{opacity:1}},{f(t1)}); tl.set("#mo-happy",{{opacity:0}},{f(t1)});')
def mz_nod(t): tl(f'tl.fromTo("#mo-head",{{y:0}},{{y:8,duration:.12,yoyo:true,repeat:1,immediateRender:false}},{f(t)});')
def squeak_o(t, d=.25): tl(f'tl.set("#mo-o",{{opacity:1}},{f(t)}); tl.set("#mo-smile",{{opacity:0}},{f(t)}); tl.set("#mo-o",{{opacity:0}},{f(t+d)}); tl.set("#mo-smile",{{opacity:1}},{f(t+d)});')
BDST = {"x": 640}
def bdash(t, x, d=.3, ease="power3.out"):
    tl(f'tl.fromTo("#dbunny",{{attr:{{transform:"translate({BDST["x"]},0)"}}}},{{attr:{{transform:"translate({x},0)"}},duration:{d},ease:"{ease}",immediateRender:false}},{f(t)});'); BDST["x"] = x
def en_on(i, t):
    tl(f'tl.fromTo("#{i}e",{{opacity:.35}},{{opacity:1,duration:.08,immediateRender:false}},{f(t)}); tl.fromTo("#{i} .card",{{scale:1}},{{scale:1.06,duration:.1,yoyo:true,repeat:1,immediateRender:false}},{f(t)});')
def pfly(k, t, p0, p1, d=.55, lift=140, mid=None):
    fly(f"#pc{k}", t, p0, p1, 0, 0, 1.0, 1.0, d, lift, hide=False, mid=mid)

CHUN_PIECE = (MZ[0] - 30, MZ[1] - 28)       # held against Chunmun's belly (world)
PIECES = [(560, 1590), (BUN[0] - 60, 1560), (MI[0] + 74, 1098), CHUN_PIECE]
def mhat_world(): return (MI[0] + MS * 12, MI[1] + MS * -282)

def build():
    tl('gsap.set(".word",{opacity:0,scale:.3}); gsap.set(".en",{opacity:1}); gsap.set("#wPromisee, #wLessone",{opacity:.35}); gsap.set(".spk",{opacity:0}); gsap.set(".qm",{opacity:0});')
    tl('gsap.set("#wQ .dots span",{scale:0,opacity:0}); gsap.set(".heart",{opacity:0});')
    tl('gsap.set("#g-trunk",{svgOrigin:"0 -352",rotation:-12}); gsap.set("#g-ear",{svgOrigin:"-90 -380"}); gsap.set("#g-ear2",{svgOrigin:"90 -380"});')
    tl('gsap.set("#b-earL",{svgOrigin:"-40 -300"}); gsap.set("#b-earR",{svgOrigin:"44 -300"}); gsap.set("#m-hat",{opacity:0});')
    nb = int(DUR / BEAT)
    tl(f'tl.to("#g-body",{{scaleY:.955,scaleX:1.022,svgOrigin:"0 0",duration:{BEAT/2},yoyo:true,repeat:{nb*2-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#g-head",{{y:4,rotation:1,svgOrigin:"0 -240",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.1);')
    tl(f'tl.to("#m-wing",{{rotation:-6,svgOrigin:"-24 -140",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#mbob",{{y:-8,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.2);')
    tl(f'tl.to("#b-head",{{rotation:3,svgOrigin:"0 -150",duration:{BEAT},yoyo:true,repeat:{nb-3},ease:"sine.inOut"}},0.15);')
    tl(f'tl.fromTo("#mo-tail",{{rotation:-8}},{{rotation:8,svgOrigin:"30 -20",duration:.6,yoyo:true,repeat:{int(DUR/.6)},ease:"sine.inOut"}},0);')
    tl(f'tl.fromTo(".tw",{{opacity:.35}},{{opacity:1,duration:.7,yoyo:true,repeat:{int(DUR/.7)},stagger:.23,ease:"sine.inOut"}},0);')
    tl(f'tl.fromTo(".bA",{{opacity:.12}},{{opacity:.5,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0); tl.fromTo(".bB",{{opacity:.5}},{{opacity:.12,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.fromTo("#lampglow",{{opacity:.38}},{{opacity:.5,duration:1.6,yoyo:true,repeat:{int(DUR/1.6)},ease:"sine.inOut"}},0);')
    tl(f'tl.fromTo("#moon",{{rotation:-4}},{{rotation:4,svgOrigin:"0 0",duration:2,yoyo:true,repeat:{int(DUR/2)},ease:"sine.inOut"}},0);')

    # ===== HOOK (frame 1): Chunmun wobbling under the huge laddoo, arms up; Golu wide-eyed; card up
    tl('gsap.set("#wHook",{opacity:1,scale:1}); gsap.set("#gwrap .pup",{x:12,y:2}); gsap.set("#mo-armL",{rotation:100,svgOrigin:"-30 -52"}); gsap.set("#mo-armR",{rotation:-100,svgOrigin:"30 -52"});')
    tl('gsap.set("#g-ear",{rotation:-12}); gsap.set("#g-ear2",{rotation:12});')
    for j in range(5):   # wobble: mouse sways, laddoo tilts with him
        a = 7 if j % 2 == 0 else -7
        tl(f'tl.to("#mzh",{{x:{a*1.4:.1f},duration:.18,ease:"sine.inOut"}},{f(.02 + j*.18)});')
        ladto(.02 + j * .18, (LAD0[0] + a * 1.3, LAD0[1]), a, 1.0, .18, "sine.inOut")
    tl(f'tl.to("#mzh",{{x:0,duration:.15}},{f(.92)});')
    g_hop(CUE["g0"] + .15, 18); ears(END("g0"), 0, .3)
    mtalk("m1"); mlook(5, CUE["m1"], 4)
    # plop: hop + toss onto the plate (arc), squash, sparkle
    tp = T["plop"]
    mz_hop(tp - .2, 16); mzarm("L", 160, tp - .2, .12); mzarm("R", -160, tp - .2, .12)
    ladto(tp - .1, LADP, 0, 1.0, .42, mid=((LAD0[0] + LADP[0]) / 2, LAD0[1] - 110))
    tl(f'tl.fromTo("#lball",{{attr:{{transform:"translate(0,-84) scale(1)"}}}},{{attr:{{transform:"translate(0,-78) scale(1.12,0.88)"}},duration:.08,yoyo:true,repeat:1,immediateRender:false}},{f(tp+.32)});')
    sparkle_at(0, tp + .3); mzarm("L", 0, tp + .3, .3, "power2.inOut"); mzarm("R", 0, tp + .35, .3, "power2.inOut")
    look(9, tp + .2, 8); word_out("wHook", END("m1") + .02)
    # please: Chunmun points at the laddoo, then at Golu, paws together, "?" bubble
    pl = T["please"]
    mzarm("R", -70, pl, .15); mzarm("R", 0, pl + .3, .15); mzarm("L", 80, pl + .45, .18); mzarm("L", 40, pl + .75, .15); mzarm("R", -40, pl + .75, .15)
    qmark(0, pl + .4, END("g1") + .4 - (pl + .4)); squeak_o(pl + .1)
    tl(f'tl.to("#mzh",{{rotation:-8,svgOrigin:"0 0",duration:.2,yoyo:true,repeat:1}},{f(pl+.75)});')
    # g1: Golu leans to Chunmun, head tilt
    card("wSafe", CUE["g1"], T["nods"] + .6); lean(CUE["g1"], 5, .35); look(12, CUE["g1"], 6)
    # Chunmun: two nods + squeak
    mz_nod(T["nods"]); mz_nod(T["nods"] + .32); squeak_o(T["nods"] + .05, .2); mzhappy(T["nods"], T["nods"] + .6)
    mzarm("L", 0, T["nods"], .2, "power2.inOut"); mzarm("R", 0, T["nods"], .2, "power2.inOut")
    # g2: hand on heart (left arm tucked in low), nod, trunk proud
    g2 = CUE["g2"]
    lean(g2 - .1, 0, .25); card("wPromise", g2, END("k1") + .3); en_on("wPromise", CUE["k1"])
    garm("L", -40, g2, .25); trunk(-40, g2 + .1, .25); g_nod(g2 + .5); happy(g2 + .3, END("k1")); trunk(-12, END("k1"), .3, "sine.inOut")
    garm("L", 0, END("k1") + .1, .3, "power2.inOut"); look(10, g2, 4)
    # g3: Chunmun waves + zips off right through the doorway; Golu trunk-waves
    z = T["zip"]
    mzarm("R", -120, CUE["g3"] - .05, .15)
    tl(f'tl.to("#mo-armR",{{rotation:-95,svgOrigin:"30 -52",duration:.1,yoyo:true,repeat:3}},{f(CUE["g3"]+.1)});')
    mzarm("R", 0, z + .3, .1); mz_hop(z + .28, 30, .1); mzto(z + .35, (1180, MZ[1]), .35, "power3.in")
    tl(f'tl.fromTo("#g-trunk",{{rotation:-40}},{{rotation:-10,svgOrigin:"0 -352",duration:.16,yoyo:true,repeat:3,immediateRender:false}},{f(CUE["g3"]+.1)});')
    look(13, z + .4, 0)
    # glance at the empty doorway, then two sniffs (smell swirls)
    gl = T["glance"]
    look(13, gl, -2); lean(gl, -3, .3); look(-6, gl + .45, 2); lean(gl + .45, 0, .3)
    sn = T["sniff"]
    for j in range(2):
        tl(f'tl.fromTo("#g-trunk",{{rotation:-12}},{{rotation:-30,svgOrigin:"0 -352",duration:.1,yoyo:true,repeat:1,immediateRender:false}},{f(sn + j*.28)});')
    for k in range(3):
        tl(f'tl.set("#sm{k}",{{opacity:.85}},{f(sn + .1*k)}); tl.fromTo("#sm{k}",{{attr:{{"stroke-dashoffset":1}}}},{{attr:{{"stroke-dashoffset":-.2}},duration:1.6,ease:"none",repeat:1,immediateRender:false}},{f(sn + .1*k)});')
        tl(f'tl.to("#sm{k}",{{opacity:0,duration:.3}},{f(T["catch"] + .05)});')
    # g4: dreamy, the TRUNK creeps toward the laddoo by itself (shuffle + lean + stretch); stops a hand-width above it
    g4 = CUE["g4"]; cr = T["creep"]
    card("wSmell", g4, END("g4") + .25); happy(g4, T["catch"])
    tl(f'tl.fromTo("#g-head",{{rotation:0}},{{rotation:5,svgOrigin:"0 -240",duration:.5,yoyo:true,repeat:1,immediateRender:false}},{f(g4)});')
    gx(cr, 78, 1.2, "sine.inOut"); lean(cr, 10, 1.2, "sine.inOut")
    tl(f'tl.to("#g-trunk",{{rotation:-28,scale:1.42,svgOrigin:"0 -352",duration:1.2,ease:"sine.inOut"}},{f(cr)});')
    for j in range(4): g_hop(cr + .05 + j * .3, 8)
    # g5: double take, trunk snaps back, arms hug in, head shake — "नहीं-नहीं, सूँड! वादा किया है!"
    c = T["catch"]
    tl(f'tl.to("#g-trunk",{{rotation:-12,scale:1,svgOrigin:"0 -352",duration:.22,ease:"back.out(3)"}},{f(c+.05)});')
    gx(c + .05, 0, .3, "power2.out"); lean(c + .05, -4, .2, "power2.out"); lean(c + .35, 0, .25)
    look(6, c, 10); look(0, c + .3, 2); worry(c, END("g5") - .4)
    garm("L", -40, c + .1, .2); garm("R", 40, c + .14, .2); g_hop(c + .02, 24)
    card("wNo", CUE["g5"] + .2, END("g5") + .3)
    for j in range(3): lean(CUE["g5"] + .3 + j * .2, 5 if j % 2 == 0 else -5, .1, "sine.inOut")
    lean(CUE["g5"] + .9, 0, .15); g_nod(END("g5") - .35)
    garm("L", 0, END("g5") + .05, .3, "power2.inOut"); garm("R", 0, END("g5") + .1, .3, "power2.inOut")
    # ===== Bunny zooms in (white streaks), reaches… stops herself
    bz = T["bzoom"]
    tl(f'tl.set("#speed",{{opacity:1}},{f(bz)}); tl.fromTo("#speed",{{x:120}},{{x:-40,duration:.35,immediateRender:false}},{f(bz)}); tl.to("#speed",{{opacity:0,duration:.2}},{f(bz+.3)});')
    bdash(bz, 0, .32); tl(f'tl.fromTo("#bsq",{{scaleY:1}},{{scaleY:.86,scaleX:1.08,svgOrigin:"0 0",duration:.08,yoyo:true,repeat:1,immediateRender:false}},{f(bz+.3)});')
    look(13, bz + .1, 0); blook(-12, bz + .35, 4); g_hop(bz + .2, 14)
    b1 = CUE["b1"]; bs = T["bstop"]
    tl(f'tl.to("#bsiti",{{attr:{{transform:"rotate(-12)"}},duration:.3,ease:"power2.out"}},{f(b1)});'); barm("L", 100, b1, .3, "power2.out"); bhappy(b1, b1 + .5)
    tl(f'tl.to("#bsiti",{{attr:{{transform:"rotate(0)"}},duration:.25,ease:"power2.inOut"}},{f(bs)});'); barm("L", -30, bs, .2, "power2.out")
    tl(f'tl.fromTo("#b-earL",{{rotation:0}},{{rotation:-14,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{f(bs)}); tl.fromTo("#b-earR",{{rotation:0}},{{rotation:12,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{f(bs+.05)});')
    blook(-6, bs, -2); blook(-10, END("b1") - .2, 0)
    # g6: Golu kind — points with the trunk at the plate, then at the doorway
    g6 = CUE["g6"]
    look(13, g6, 2); trunk(-44, g6, .25); trunk(-20, g6 + .7, .25); look(13, g6 + .7, -4); trunk(-12, END("g6"), .3)
    barm("L", 0, g6, .25, "power2.inOut")
    # b2: "मेरी बारी? मैं भी पहरा दूँ?" paw up, visible wait, two nods
    b2 = CUE["b2"]
    card("wTurn", b2, CUE["g7"] - .05); barm("R", -108, b2 + .05, .25); blook(-12, b2, -4)
    tl(f'tl.to("#b-armR",{{rotation:-122,svgOrigin:"60 -148",duration:.14,yoyo:true,repeat:3,ease:"sine.inOut"}},{f(b2+.35)});')
    look(13, b2, 2); g_nod(T["nod1"]); g_nod(T["nod2"])
    g7 = CUE["g7"]
    card("wGuard", g7, END("k4") + .4); happy(g7, END("g7")); barm("R", 0, g7, .2, "power2.inOut"); bhappy(g7 + .2, END("k4") + .3)
    # guard march: both stand tall and march in place on the beat (drum taps), Golu's trunk up like a bugle
    gd = T["guard"]
    trunk(-46, gd - .1, .2)
    for j in range(4):
        g_hop(gd + j * .25, 14); b_hop(gd + .12 + j * .25, 26, .1)
    tl(f'tl.fromTo("#b-earL",{{rotation:0}},{{rotation:10,duration:.25,yoyo:true,repeat:3,immediateRender:false}},{f(gd)});')
    trunk(-12, gd + 1.0, .25, "sine.inOut")
    # m2: Mithu leans down sniffing "Yummy! Yummy!"
    m2 = CUE["m2"]
    tl(f'tl.to("#mlean",{{attr:{{transform:"rotate(18)"}},duration:.3,ease:"power2.out"}},{f(m2-.1)}); tl.to("#mlean",{{attr:{{transform:"rotate(0)"}},duration:.3,ease:"power2.inOut"}},{f(END("m3")-.2)});')
    mtalk("m2"); mlook(5, m2, 5); look(-13, m2 + .2, -8); blook(-12, m2 + .2, -6)
    # g8 + b3: "ना-ना!" trunk wag; Bunny paws crossed (both arms in), little hop
    g8 = CUE["g8"]
    tl(f'tl.fromTo("#g-trunk",{{rotation:-30}},{{rotation:-4,svgOrigin:"0 -352",duration:.13,yoyo:true,repeat:3,immediateRender:false}},{f(g8)});'); trunk(-12, END("g8") + .05, .2)
    b3 = CUE["b3"]
    barm("L", -40, b3, .2); barm("R", 40, b3 + .04, .2); b_hop(b3 + .1, 22); barm("L", 0, END("b3") + .2, .25, "power2.inOut"); barm("R", 0, END("b3") + .24, .25, "power2.inOut")
    # m3: Mithu salutes with a wing "Promise! Promise!"
    m3 = CUE["m3"]
    mtalk("m3", True); mlook(3, m3, -2)
    tl(f'tl.to("#m-wing",{{rotation:-70,svgOrigin:"-24 -140",duration:.2,ease:"back.out(2)"}},{f(m3)}); tl.to("#m-wing",{{rotation:0,svgOrigin:"-24 -140",duration:.25}},{f(END("m3")+.1)});')
    look(-10, m3, -8); happy(m3 + .3, END("m3")); bhappy(m3 + .3, END("m3"))
    # ===== Chunmun zips back in; Golu slides the plate over with his hand
    bk = T["back"]
    mzto(bk, MZ, .4, "power3.out"); mz_sq(bk + .4); look(13, bk, 0); blook(-12, bk + .1, 0)
    g9 = CUE["g9"]; sl = T["slide"]
    garm("R", -42, sl - .15, .25); ladto(sl, LADS, 0, 1.0, .45)
    tl(f'tl.to("#plate",{{x:{LADS[0]-LADP[0]},duration:.45,ease:"power2.inOut"}},{f(sl)});')
    garm("R", 0, sl + .6, .3, "power2.inOut"); look(13, g9, 4)
    # joy beat: happy eyes, hearts, hugs the laddoo (eyes on Chunmun — nobody eyes the laddoo)
    jy = T["joy"]
    mzhappy(jy - .3, jy + .9); mz_hop(jy - .25, 24); squeak_o(jy - .2, .3)
    mzarm("L", -60, jy, .2); mzarm("R", 60, jy, .2)
    for k in range(3): tl(f'tl.fromTo("#ht{k}",{{opacity:0,y:20,scale:.4}},{{opacity:1,y:-50,scale:1,transformOrigin:"50% 50%",duration:.45,ease:"back.out(2)",immediateRender:false}},{f(jy - .2 + .15*k)}); tl.to("#ht{k}",{{opacity:0,y:-90,duration:.3}},{f(jy + .75 + .1*k)});')
    happy(jy - .2, jy + .8); bhappy(jy - .1, jy + .8)
    mzarm("L", 0, END("g11") - .2, .25, "power2.inOut"); mzarm("R", 0, END("g11") - .2, .25, "power2.inOut")
    # g11 + k2: lesson to camera
    g11 = CUE["g11"]
    card("wLesson", g11, END("k2") + .35); en_on("wLesson", CUE["k2"]); look(0, g11, 4); blook(0, g11, 2)
    trunk(-42, g11 + .1, .25); garm("L", 60, g11 + .1, .25); garm("L", 0, END("g11"), .3, "power2.inOut"); trunk(-12, END("k2"), .3, "sine.inOut")
    tl(f'tl.fromTo("#rgolu",{{y:0}},{{y:-12,duration:.2,yoyo:true,repeat:1,immediateRender:false}},{f(g11+.1)});')
    sparkle_at(1, CUE["k2"]); happy(CUE["k2"], END("k2")); bhappy(CUE["k2"], END("k2"))
    # break: Chunmun's own idea — arms up, crack, 4 pieces (Golu table edge, Bunny's paws, Mithu's sill, Chunmun keeps one)
    br = T["brk"]
    look(13, br, 4); blook(-12, br, 2); mzarm("L", 100, br, .15); mzarm("R", -100, br, .15)
    tl(f'tl.set("#crack",{{opacity:1}},{f(br+.2)}); tl.fromTo("#lball",{{attr:{{transform:"translate(0,-84) scale(1)"}}}},{{attr:{{transform:"translate(0,-80) scale(1.1,0.9)"}},duration:.08,yoyo:true,repeat:1,immediateRender:false}},{f(br+.2)});')
    lb = (LADS[0], LADS[1] - 84)
    tl(f'tl.set("#lball",{{opacity:0}},{f(br+.42)});')
    offs = [(-22, -22), (22, -22), (-22, 22), (22, 22)]
    for k in range(4):
        p0 = (lb[0] + offs[k][0], lb[1] + offs[k][1])
        tl(f'tl.set("#pc{k}",{{opacity:1,attr:{{transform:"translate({p0[0]},{p0[1]})"}}}},{f(br+.42)});')
    pfly(0, br + .5, (lb[0] - 22, lb[1] - 22), PIECES[0], .5, 90)
    pfly(1, br + .62, (lb[0] + 22, lb[1] - 22), PIECES[1], .5, 100)
    pfly(2, br + .74, (lb[0] - 22, lb[1] + 22), PIECES[2], .8, mid=(560, 980))
    pfly(3, br + .5, (lb[0] + 22, lb[1] + 22), CHUN_PIECE, .35, 0, mid=((lb[0] + 22 + CHUN_PIECE[0]) / 2, CHUN_PIECE[1] + 10))
    for k in range(4): sparkle_at(2 + k, br + .5 + .12 * k + (.3 if k == 2 else .5))
    mzarm("L", -60, br + .8, .2); mzarm("R", 60, br + .8, .2); mzhappy(br + .5, CUE["x1"])
    barm("L", -30, br + 1.05, .2); barm("R", 30, br + 1.09, .2)
    # g10 thanks, hat flips: the empty dona arcs high over Golu onto Mithu's head
    g10 = CUE["g10"]
    card("wShare", g10, END("g10") + .2); happy(g10 + .2, END("g10")); bhappy(g10, END("m4")); g_hop(g10 + .1, 16)
    th = T["hat"]; hw = mhat_world(); dp = (LADS[0], LADS[1])
    tl(f'tl.set("#ldona",{{opacity:0}},{f(th)});')
    fly("#dfly", th, dp, hw, 0, 170, 1.0, MS * 1.05, .6, mid=(460, 830))
    tl(f'tl.set("#m-hat",{{opacity:1}},{f(th+.6)}); tl.fromTo("#m-hats",{{attr:{{transform:"scale(0.6)"}}}},{{attr:{{transform:"scale(1)"}},duration:.25,ease:"back.out(3)",immediateRender:false}},{f(th+.6)});')
    tl(f'tl.fromTo("#m-all",{{scaleY:1}},{{scaleY:.88,svgOrigin:"0 0",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(th+.6)});')
    sparkle_at(6, th + .6); look(-13, th + .2, -12); blook(-12, th + .2, -8)
    mtalk("m4", True); mlook(4, CUE["m4"], 3)
    # g12 question to camera + 1.2 s pause with dots
    g12 = CUE["g12"]; pz = T["pz"]
    card("wQ", g12, CUE["x1"] - .05); look(0, g12, 4); blook(0, g12, 0); mlook(0, g12, 2)
    tl(f'tl.fromTo("#g-head",{{rotation:0}},{{rotation:-5,svgOrigin:"0 -240",duration:.3,yoyo:true,repeat:1,immediateRender:false}},{f(g12+.2)});')
    for j in range(3): tl(f'tl.fromTo("#d{j}",{{scale:0,opacity:0}},{{scale:1,opacity:1,duration:.15,ease:"back.out(3)",immediateRender:false}},{f(pz + .05 + .36*j)});')
    # bye: trunk wave, Bunny waves then zooms off right; Chunmun hops off right with his piece
    by = T["bye"]
    word_in("wBye", by); word_out("wBye", T["reset"] - .15)
    happy(by + .05, END("k3")); garm("L", 60, by + .1, .2)
    tl(f'tl.fromTo("#g-trunk",{{rotation:-40}},{{rotation:-10,svgOrigin:"0 -352",duration:.18,yoyo:true,repeat:5,immediateRender:false}},{f(by+.2)});')
    garm("L", 0, by + 1.3, .25, "power2.inOut")
    barm("L", 0, by, .2); barm("R", -110, by + .05, .2)
    tl(f'tl.to("#b-armR",{{rotation:-90,svgOrigin:"60 -148",duration:.15,yoyo:true,repeat:3}},{f(by+.3)});')
    bx = END("k3") - .05
    barm("R", 0, bx, .12); b_hop(bx, 20, .1)
    tl(f'tl.set("#pc1",{{opacity:0}},{f(bx+.1)});')
    tl(f'tl.set("#speed",{{opacity:1}},{f(bx+.1)}); tl.fromTo("#speed",{{x:-60}},{{x:160,duration:.3,immediateRender:false}},{f(bx+.1)}); tl.to("#speed",{{opacity:0,duration:.15}},{f(bx+.3)});')
    bdash(bx + .1, 640, .28, "power3.in")
    mzarm("L", 0, END("x1"), .15); mzarm("R", 0, END("x1"), .15)
    tl(f'tl.set("#pc3",{{opacity:0}},{f(END("x1")+.2)});')
    mz_hop(END("x1") + .15, 26, .1); mzto(END("x1") + .2, (1180, MZ[1]), .3, "power3.in")
    # ===== LOOP RESET: hat + pieces sparkle away, laddoo back over Chunmun who hops back onto the table = frame 1
    rs = T["reset"]
    tl(f'tl.to("#m-hats",{{attr:{{transform:"scale(0.2)"}},duration:.25,ease:"back.in(2)"}},{f(rs-.3)}); tl.to("#m-hat",{{opacity:0,duration:.25}},{f(rs-.3)});')
    tl(f'tl.to("#pc0, #pc2",{{opacity:0,duration:.2}},{f(rs-.3)});'); sparkle_at(6, rs - .3); sparkle_at(2, rs - .3); sparkle_at(4, rs - .3)
    tl(f'tl.set("#ldona",{{opacity:1}},{f(rs-.2)}); tl.set("#lball",{{opacity:1,attr:{{transform:"translate(0,-84) scale(1)"}}}},{f(rs-.2)}); tl.set("#crack",{{opacity:0}},{f(rs-.2)});')
    tl(f'tl.set("#plate",{{x:0}},{f(rs-.2)});')
    tl(f'tl.set("#mo-armL",{{rotation:100,svgOrigin:"-30 -52"}},{f(rs-.2)}); tl.set("#mo-armR",{{rotation:-100,svgOrigin:"30 -52"}},{f(rs-.2)});')
    tl(f'tl.set("#lad",{{attr:{{transform:"translate({1180},{LAD0[1]}) rotate(0) scale(1)"}}}},{f(rs-.2)});')
    tl(f'tl.fromTo("#lad",{{attr:{{transform:"translate(1180,{LAD0[1]}) rotate(0) scale(1)"}}}},{{attr:{{transform:"translate({LAD0[0]},{LAD0[1]}) rotate(0) scale(1)"}},duration:.35,ease:"power3.out",immediateRender:false}},{f(rs)});')
    MZST["p"] = (1180, MZ[1]); mzto(rs, MZ, .35, "power3.out"); mz_sq(rs + .35)
    tl(f'tl.set("#mzh",{{x:0}},{f(rs)});')
    look(12, rs + .1, 2); ears(rs + .2, 12, .2); word_in("wHook", rs + .15)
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
    mithu = (f'<g filter="url(#f3d)"><g transform="translate({MI[0]},{MI[1]}) scale({MS})"><g id="mlean" transform="rotate(0)"><g id="mbob"><g id="mbody">{MITHU}</g></g></g></g></g>')
    golu = (f'<ellipse cx="{GX}" cy="{GY+8}" rx="150" ry="20" fill="#5a3a2a" opacity=".2"/>'
            f'<g id="pgolu" transform="translate({GX},{GY}) scale({GS})"><g id="rgolu"><g id="lean" transform="rotate(0)"><g id="gsq"><g id="gwrap" filter="url(#f3d)">{GOLU}</g></g></g></g></g>')
    bunny = (f'<g id="pbunny" transform="translate({BUN[0]},{BUN[1]}) scale({BS})"><g id="dbunny" transform="translate(640,0)"><g id="rbunny"><g id="bsq"><g id="bsiti" transform="rotate(0)">'
             f'<g filter="url(#f3d)">{BUNNY}</g></g></g></g></g></g>')
    spk = (sparkle("sp0", LADP[0], LADP[1] - 90, .9) + sparkle("sp1", 540, 1250, 1.1) + "".join(sparkle(f"sp{2+k}", *PIECES[k], .6) for k in range(4))
           + sparkle("sp6", *mhat_world(), .8))
    hearts = "".join(heart(k, MZ[0] - 40 + 40 * k, 1440 - 20 * (k % 2)) for k in range(3))
    dfly = f'<g id="dfly" opacity="0" transform="translate(0,0)">{dona(1.0)}</g>'
    svg = f'''<svg id="world" viewBox="0 0 1080 1920" width="1080" height="1920" xmlns="http://www.w3.org/2000/svg">
<defs>{defs}</defs>
<g id="wz" transform="translate({-WX0*WZ:.1f},{-WY0*WZ:.1f}) scale({WZ})">
{wall()}
{window()}
{shelf()}
{lamp()}
{lights()}
{door()}
{floor()}
{table()}
{plate()}
{stool()}
{mithu}
{golu}
{bunny}
{speed()}
{mouse_rig()}
{lad_group()}
{"".join(piece(k) for k in range(4))}
{dfly}
{smell()}
{hearts}
{qm(0, MZ[0], 1300)}
{spk}
</g>
</svg>'''
    css = """
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-latin-800-normal.woff2) format("woff2");font-weight:800}
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-devanagari-800-normal.woff2) format("woff2");font-weight:800;unicode-range:U+0900-097F,U+1CD0-1CF9,U+200C-200D,U+20A8,U+20B9,U+25CC,U+A830-A839,U+A8E0-A8FF}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#ffe3c8}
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
.badge{position:absolute;top:296px;left:120px;padding:10px 24px;border-radius:40px;background:rgba(255,255,255,.94);color:#c2185b;font-size:34px;font-weight:800;box-shadow:0 6px 0 rgba(20,20,60,.2)}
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
