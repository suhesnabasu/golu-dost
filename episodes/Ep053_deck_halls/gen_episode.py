"""Golu & Dost Ep 53 (based on Ep 51) — गोलू सीखो #3: गिनती 1 से 10 🎄 | Counting 1 to 10 (Christmas Eve tree).
NEW SET: Golu's LIVING ROOM on Christmas Eve evening — night window with moon + stars, marigold toran, peach walls, red rug,
tall wooden shelf (Mithu's perch, left), small potted pine (terracotta pot, red cloth) centre-right, ornament BOX on a low chowki
under Golu's trunk. Golu tosses ornaments 1-6 from the box with his trunk, Bunny asks "मेरी बारी? मैं लगाऊँ?", waits, then zips
7-8-9 on; the gold STAR (10) floats from Golu's trunk to the top and the fairy lights glow. Recap reuses the number takes.
Hook/loop: trunk in the box; gold tinsel springs out onto Mithu's head (hat #44) and bows back into the box at the end.
usage: python3 gen_episode.py <project dir>"""
import json, math, sys, os
PROJ = sys.argv[1]; BEAT = 0.5
HERE = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(f"{HERE}/timing.json")); DUR = T["DUR"]; D = T["D"]
OCC = {}
for k, v in T["CUES"]: OCC.setdefault(k, []).append(v)
CUE = {k: v[0] for k, v in OCC.items()}
lips = json.load(open(f"{PROJ}/assets/lips.json"))
END = lambda lid, i=0: OCC[lid][i] + D[lid]
def f(v): return f"{v:.3f}"

exec(open(f"{HERE}/golu_rig_ep20.py").read())
k = 'id="g-sweat" opacity="0"'; assert k in GOLU; GOLU = GOLU.replace(k, 'id="g-sweat"')
GOLU = GOLU.replace('class="sleeve" opacity="0"', 'class="sleeve"')
F3D = tsrc[tsrc.index('<filter id="f3d"'):tsrc.index('</filter>') + len('</filter>')]
MITHU = open(f"{HERE}/mithu_src.txt").read()
BUNNY = open(f"{HERE}/bunny_v2.svg.txt").read()

def lg(id_, stops, x2=0, y2=1):
    return f'<linearGradient id="{id_}" x1="0" y1="0" x2="{x2}" y2="{y2}">' + "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops) + '</linearGradient>'
BCOL = [("#ff7a90", "#ff3b5c", "#c4183a"), ("#7fb8ff", "#2f8cff", "#1659c2"), ("#c79bff", "#a05cff", "#6e2fd0"),
        ("#ffb877", "#ff8a1f", "#d0600a"), ("#ffa8d4", "#ff6fb5", "#d23d86"), ("#6fe8dc", "#14c8b8", "#0a8f84"),
        ("#ff9af0", "#e040c8", "#a01890"), ("#ff7a90", "#ff3b5c", "#c4183a"), ("#fff3a8", "#ffd23f", "#c77a12")]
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
    rg("gWallR", [(0, "#ffe3b8"), (.6, "#ffd09a"), (1, "#f0aa72")], "55%", "45%", "75%"),
    rg("gMoon", [(0, "#fffbe6"), (.6, "#ffe9a0"), (1, "#f5cf62")], "40%", "35%", "70%"),
    rg("gMoonH", [(0, "#ffe9a055"), (1, "#ffe9a000")], "50%", "50%", "50%"),
    rg("gPine1", [(0, "#8ef0a2"), (.45, "#5ed37a"), (1, "#2fa956")], "38%", "25%", "85%"),
    rg("gPine2", [(0, "#6fe08a"), (.5, "#2fa956"), (1, "#167a3e")], "38%", "25%", "85%"),
    rg("gPot", [(0, "#f6a27a"), (.5, "#d9653b"), (1, "#a8442a")], "35%", "25%", "85%"),
    rg("gCloth", [(0, "#ff7a8a"), (.55, "#e8455a"), (1, "#b52a40")], "35%", "25%", "85%"),
    rg("gGold", [(0, "#fff7cc"), (.4, "#ffd23f"), (.8, "#f5a623"), (1, "#c77a12")], "35%", "28%", "80%"),
    rg("gGlowT", [(0, "#ffd27a88"), (.5, "#ffd27a33"), (1, "#ffd27a00")], "50%", "50%", "50%"),
    rg("gBox", [(0, "#ff8a9a"), (.5, "#e8455a"), (1, "#a82a3e")], "35%", "25%", "85%"),
    rg("gBoxIn", [(0, "#7a2236"), (1, "#4a1222")], "50%", "40%", "70%"),
    rg("gMari", [(0, "#ffd36b"), (.6, "#ff9f1c"), (1, "#e07a00")], "40%", "35%", "70%"),
    rg("gMari2", [(0, "#fff0a0"), (.6, "#ffc300"), (1, "#e09a00")], "40%", "35%", "70%"),
    rg("gLeafM", [(0, "#8fe07a"), (1, "#2f9a3a")], "40%", "30%", "80%"),
    rg("gHalo", [(0, "#fff3c4"), (.4, "#ffe08a88"), (1, "#ffe08a00")], "50%", "50%", "50%"),
] + [rg(f"gB{i}", [(0, a), (.55, b), (1, c)], "34%", "28%", "80%") for i, (a, b, c) in enumerate(BCOL)] + [
    lg("gNight", [(0, "#8fcaf2"), (.6, "#bfe6ff"), (1, "#eaf7ff")]),
    rg("gSun", [(0, "#fffbe0"), (.55, "#ffe066"), (1, "#ffb627")], "40%", "35%", "70%"),
    rg("gSunH", [(0, "#fff3b088"), (1, "#fff3b000")], "50%", "50%", "50%"),
    rg("gHolly", [(0, "#9cf0a4"), (.5, "#34a853"), (1, "#167a3e")], "35%", "25%", "85%"),
    rg("gBerry", [(0, "#ff9a9a"), (.5, "#e8243c"), (1, "#a8102a")], "35%", "30%", "75%"),
    lg("gShaft", [(0, "#fff6d8"), (1, "#fff6d800")]),
    lg("gFloor", [(0, "#d99060"), (1, "#b8743e")]),
    lg("gWood", [(0, "#e2a868"), (1, "#a8693a")]),
    lg("gWoodD", [(0, "#c98a4e"), (1, "#8a5a30")]),
    lg("gSkirt", [(0, "#e8a06a"), (1, "#d0844e")]),
    lg("gTinsel", [(0, "#fff3a0"), (.5, "#ffd23f"), (1, "#e0a010")], 1, 0),
])

# ---------------- layout (world = screen) ----------------
GX, GY, GS = 245, 1600, .8
def tipw(r):
    a = math.radians(r); vx, vy = 70, 84
    return (GX + GS * (vx * math.cos(a) - vy * math.sin(a)), GY + GS * (-352 + vx * math.sin(a) + vy * math.cos(a)))
RREST = 8
_t = tipw(RREST); HOLLY0 = (_t[0] + 44, _t[1] - 4)      # holly sprig on the OUTSIDE of the trunk curl (frame 1 / loop)
TC = 662; POTB = 1612
ORN = [(512, 1388), (597, 1334), (560, 1240), (614, 1160), (704, 1122), (680, 1258), (790, 1386), (776, 1228), (712, 990)]
SHOW = [0, 1, 2, 3, 4, 5, 7, 8]                          # ornament 7 (index 6) is gone: Bunny's star hangs there today
STAR = (TC, 792)
BUN = (898, 1640); BS = .52
MI = (100, 1000); MS = .7
HAT = (MI[0] + 14 * MS, MI[1] - 232 * MS)
BST0 = (BUN[0] - 84, BUN[1] - 66, -8, 1.02)               # Bunny's crayon star held LOW in front of her
BSTZ = (BUN[0] - 204, BUN[1] - 76, -8, 1.02)              # ... after her zip-hop toward the tree
BSTH = (ORN[6][0] + 6, ORN[6][1] + 2, 4, .8)               # hung on the low branch
HOLLY_MID = (250, 770)                                  # flight peak ABOVE Golu's head (never across his face)

def ornament(i, r=31):
    num = i + 1
    cap = (f'<rect x="{-r*.34:.1f}" y="{-r-9:.1f}" width="{r*.68:.1f}" height="12" rx="4" fill="url(#gGold)"/>'
           f'<path d="M-4,{-r-9} q4,-12 8,0" stroke="#e0a010" stroke-width="3" fill="none"/>')
    if i == 8:
        body = (f'<path d="M0,{-r} C{r*.75:.1f},{-r} {r*.7:.1f},{r*.2:.1f} {r*1.05:.1f},{r*.7:.1f} L{-r*1.05:.1f},{r*.7:.1f} C{-r*.7:.1f},{r*.2:.1f} {-r*.75:.1f},{-r} 0,{-r}Z" fill="url(#gB8)"/>'
                f'<circle cy="{r*.82:.1f}" r="8" fill="#c77a12"/><ellipse cx="{-r*.35:.1f}" cy="{-r*.35:.1f}" rx="{r*.22:.1f}" ry="{r*.4:.1f}" fill="#fff" opacity=".6" transform="rotate(20 {-r*.35:.1f} {-r*.35:.1f})"/>')
    else:
        body = (f'<circle r="{r}" fill="url(#gB{i})"/><path d="M{r*.55:.1f},{r*.55:.1f} A{r},{r} 0 0 1 {-r*.4:.1f},{r*.88:.1f}" stroke="#ffffff" stroke-width="4" fill="none" opacity=".25"/>'
                f'<ellipse cx="{-r*.36:.1f}" cy="{-r*.42:.1f}" rx="{r*.34:.1f}" ry="{r*.2:.1f}" fill="#fff" opacity=".8" transform="rotate(-30 {-r*.36:.1f} {-r*.42:.1f})"/>'
                f'<circle cx="{-r*.08:.1f}" cy="{-r*.62:.1f}" r="{r*.07:.1f}" fill="#fff" opacity=".8"/>')
    return cap + body          # Christmas morning: no number badges any more
def star_svg(s=1.0):
    pts = " ".join(f"{(52 if j % 2 == 0 else 22) * math.sin(math.pi * j / 5):.1f},{-(52 if j % 2 == 0 else 22) * math.cos(math.pi * j / 5):.1f}" for j in range(10))
    rays = "".join(f'<path d="M0,-62 L6,-86 L-6,-86Z" fill="#fff3a0" transform="rotate({a})"/>' for a in range(0, 360, 45))
    return (f'<g transform="scale({s})"><g class="srays" opacity="0">{rays}</g><polygon points="{pts}" fill="url(#gGold)" stroke="#f5a623" stroke-width="7" stroke-linejoin="round"/>'
            '<ellipse cx="-14" cy="-20" rx="10" ry="6" fill="#fff" opacity=".75" transform="rotate(-30 -14 -20)"/></g>')
def bstar_svg(s=1.0):   # Bunny's crooked yellow crayon-drawn paper star (Ep52)
    return (f'<g transform="scale({s}) rotate(-9)"><path d="M2,-58 L17,-18 L60,-20 L25,6 L40,50 L0,24 L-38,52 L-24,8 L-58,-16 L-14,-18Z" fill="#fff2a8" stroke="#f0a000" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M-8,-30 l10,-6 M20,-6 l12,2 M-30,-6 l10,4 M10,20 l-6,10 M-14,22 l8,4" stroke="#ffbf1f" stroke-width="6" stroke-linecap="round"/>'
            f'<circle cx="-8" cy="0" r="4" fill="#5a3a20"/><circle cx="12" cy="0" r="4" fill="#5a3a20"/><path d="M-8,12 q10,9 20,0" stroke="#5a3a20" stroke-width="4" fill="none" stroke-linecap="round"/></g>')
LEAF = ('M0,0 C-8,-6 -18,-8 -20,-14 L-13,-22 C-22,-28 -24,-36 -20,-42 L-12,-46 C-15,-58 -10,-68 0,-80 '
        'C10,-68 15,-58 12,-46 L20,-42 C24,-36 22,-28 13,-22 L20,-14 C18,-8 8,-6 0,0Z')
def holly_svg(s=1.0):
    """holly sprig: 3 glossy spiky leaves + 3 red berries; origin = berry cluster"""
    lv = "".join(f'<g transform="rotate({a})"><path d="{LEAF}" fill="url(#gHolly)" stroke="#0b4a24" stroke-width="4.5" stroke-linejoin="round"/>'
                 f'<path d="M0,-4 V-70" stroke="#c8f5c8" stroke-width="3" opacity=".7" stroke-linecap="round"/></g>' for a in (-62, 62, -2))
    be = "".join(f'<circle cx="{x}" cy="{y}" r="13.5" fill="url(#gBerry)" stroke="#7a0a1c" stroke-width="2"/><circle cx="{x-3}" cy="{y-4}" r="3.6" fill="#fff" opacity=".85"/>' for x, y in ((-10, 6), (10, 6), (0, -8)))
    return f'<g transform="scale({s})">{lv}{be}</g>'

# ---------------- set ----------------
def room():
    win = (f'<g id="win"><rect x="270" y="690" width="560" height="470" rx="26" fill="#9a6a3a"/><rect x="292" y="712" width="516" height="426" rx="16" fill="url(#gNight)"/>'
           f'<circle cx="400" cy="800" r="120" fill="url(#gSunH)"/><g id="sun"><circle cx="400" cy="800" r="54" fill="url(#gSun)"/>'
           '<path d="M380,792 q8,-8 16,0 M406,792 q8,-8 16,0" stroke="#c46a10" stroke-width="5" fill="none" stroke-linecap="round"/>'
           '<path d="M386,814 q14,14 28,0" stroke="#c46a10" stroke-width="5" fill="none" stroke-linecap="round"/>'
           '<circle cx="374" cy="810" r="7" fill="#ff9a7a" opacity=".6"/><circle cx="426" cy="810" r="7" fill="#ff9a7a" opacity=".6"/></g>'
           f'<g id="cloud"><ellipse cx="740" cy="900" rx="56" ry="24" fill="#fff"/><ellipse cx="764" cy="884" rx="38" ry="26" fill="#fff"/><ellipse cx="718" cy="890" rx="34" ry="24" fill="#fff"/></g>'
           '<path d="M292,1040 q90,-46 180,-14 q90,30 170,-22 q90,-40 166,2 V1138 H292Z" fill="#9ad88a"/>'
           '<path d="M292,1080 q120,-30 250,-4 q130,26 266,-10 V1138 H292Z" fill="#6fc06a"/>'
           '<path d="M550,712 V1138 M292,925 H808" stroke="#9a6a3a" stroke-width="14"/>'
           '<path d="M312,730 L392,730 L312,830Z" fill="#fff" opacity=".22"/>'
           '<rect x="250" y="1150" width="600" height="26" rx="10" fill="#c98a4e"/></g>')
    tor = '<path d="M250,690 Q550,740 850,690" stroke="#8a5a30" stroke-width="4" fill="none"/>'
    for j in range(13):
        x = 262 + j * 48; y = 692 + 30 * math.sin(math.pi * j / 12) * .8
        g = "gMari" if j % 2 == 0 else "gMari2"
        tor += (f'<path d="M{x},{y+6} q-10,26 0,40 q10,-14 0,-40Z" fill="url(#gLeafM)"/>' if j % 3 == 1 else '') + f'<circle cx="{x}" cy="{y}" r="15" fill="url(#{g})"/>'
    wall = ('<rect width="1080" height="1440" fill="url(#gWallR)"/>'
            + "".join(f'<circle cx="{(i*157+60)%1080}" cy="{560 + (i*211)%800}" r="5" fill="#ffffff" opacity=".22"/>' for i in range(30))
            + '<rect y="1380" width="1080" height="60" fill="url(#gSkirt)"/><rect y="1436" width="1080" height="490" fill="url(#gFloor)"/>'
            + "".join(f'<path d="M0,{1500+j*90} H1080" stroke="#a8693a" stroke-width="3" opacity=".35"/>' for j in range(5)))
    rug = ('<ellipse cx="560" cy="1660" rx="520" ry="150" fill="#b52a40" opacity=".35"/>'
           '<ellipse cx="560" cy="1650" rx="500" ry="140" fill="#ffc94a"/><ellipse cx="560" cy="1650" rx="470" ry="122" fill="#e8455a"/>'
           + "".join(f'<circle cx="{560+400*math.cos(a):.0f}" cy="{1650+100*math.sin(a):.0f}" r="6" fill="#fff1d6"/>' for a in [x * math.pi / 12 for x in range(24)]))
    shaft = ('<g id="shaft" style="mix-blend-mode:screen"><path d="M300,1150 L800,1150 L1010,1760 L150,1760Z" fill="url(#gShaft)" opacity=".38"/>'
             '<ellipse cx="580" cy="1690" rx="360" ry="70" fill="#fff3c0" opacity=".22"/></g>')
    return f'{wall}<g filter="url(#fblurB)">{win}{tor}</g>{rug}{shaft}'

def shelf():
    x0, x1, top = 22, 178, 1006
    return (f'<g><ellipse cx="{(x0+x1)/2}" cy="1612" rx="100" ry="12" fill="#5a3a20" opacity=".25"/>'
            f'<rect x="{x0}" y="{top}" width="{x1-x0}" height="{1606-top}" rx="12" fill="url(#gWood)"/>'
            f'<rect x="{x0+12}" y="{top+30}" width="{x1-x0-24}" height="250" rx="8" fill="#a8693a" opacity=".55"/>'
            f'<rect x="{x0+12}" y="{top+300}" width="{x1-x0-24}" height="250" rx="8" fill="#a8693a" opacity=".55"/>'
            f'<rect x="{x0-8}" y="{top-8}" width="{x1-x0+16}" height="18" rx="7" fill="#e8b878"/>'
            f'<circle cx="70" cy="{top+230}" r="22" fill="#f5b83d"/><rect x="56" y="{top+180}" width="28" height="30" rx="8" fill="#f5b83d"/>'
            f'<rect x="104" y="{top+200}" width="42" height="52" rx="6" fill="#6fb8e8"/><rect x="104" y="{top+520}" width="52" height="30" rx="6" fill="#ff8fb0"/></g>')

def tree():
    tiers = [(1222, 1426, 112, 206, 5, "gPine2"), (1030, 1262, 82, 166, 4, "gPine2"), (846, 1068, 22, 122, 3, "gPine1")]
    out = (f'<ellipse cx="{TC}" cy="{POTB+4}" rx="150" ry="18" fill="#5a2a20" opacity=".25"/>'
           f'<rect x="{TC-20}" y="1400" width="40" height="70" fill="#8a5230"/>')
    for (yt, yb, wt, wb, nb, g) in tiers:
        bw = 2 * wb / nb
        out += (f'<path d="M{TC-wt},{yt} Q{TC},{yt-40} {TC+wt},{yt} L{TC+wb},{yb}{"".join(f" Q{TC+wb-bw*(j+.5):.1f},{yb+22} {TC+wb-bw*(j+1):.1f},{yb}" for j in range(nb))} Z" fill="url(#{g})"/>'
                f'<path d="M{TC-wb+14},{yb-14}{"".join(f" Q{TC-wb+bw*(j+.5):.1f},{yb+4} {TC-wb+bw*(j+1):.1f},{yb-14}" for j in range(nb))}" stroke="#167a3e" stroke-width="10" fill="none" opacity=".35" transform="translate(0,-2)"/>'
                f'<path d="M{TC-wt+10},{yt+20} Q{TC-wb*.6},{(yt+yb)/2} {TC-wb*.7},{yb-24}" stroke="#b6ffc4" stroke-width="10" fill="none" opacity=".35" stroke-linecap="round"/>')
    out += (f'<path d="M{TC-118},1440 L{TC-96},{POTB} Q{TC},{POTB+14} {TC+96},{POTB} L{TC+118},1440Z" fill="url(#gPot)"/>'
            f'<path d="M{TC-122},1462 Q{TC},1500 {TC+122},1462 L{TC+112},1548 Q{TC},1585 {TC-112},1548Z" fill="url(#gCloth)"/>'
            f'<path d="M{TC-112},1548 Q{TC},1585 {TC+112},1548" stroke="#ffc94a" stroke-width="8" fill="none"/>'
            + "".join(f'<circle cx="{TC-80+j*40}" cy="{1520 + (6 if j in (1, 3) else 0)}" r="5" fill="#ffe08a"/>' for j in range(5)) +
            f'<rect x="{TC-128}" y="1426" width="256" height="24" rx="10" fill="#f08a55"/><path d="M{TC-110},1432 H{TC-20}" stroke="#ffd0b0" stroke-width="5" opacity=".6" stroke-linecap="round"/>')
    return out
BULBS = []
for (y0, y1, x0, x1) in ((1300, 1400, 470, 830), (1120, 1220, 515, 790), (950, 1035, 570, 728)):
    for j in range(7):
        u = j / 6; x = x0 + (x1 - x0) * u; y = y0 + (y1 - y0) * u + 18 * math.sin(math.pi * u)
        BULBS.append((x, y))
BULBC = ["#ffe08a", "#ffb347", "#ff7a7a", "#8fe3ff"]
def lights():
    wire = "".join(f'<path d="M{BULBS[r*7][0]:.0f},{BULBS[r*7][1]-6:.0f}' + "".join(f' L{x:.0f},{y-6:.0f}' for x, y in BULBS[r*7:r*7+7]) + '" stroke="#2f5a30" stroke-width="3" fill="none" opacity=".7"/>' for r in range(3))
    halos = "".join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="33" fill="url(#gHalo)"/>' for x, y in BULBS)
    bulbs = "".join(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="6" ry="8" fill="{BULBC[i%4]}"/>' for i, (x, y) in enumerate(BULBS))
    off = "".join(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="6" ry="8" fill="#9e968a"/>' for x, y in BULBS)
    return f'{wire}<g id="boff">{off}</g><g id="bon" opacity="0"><g id="bhalo">{halos}</g>{bulbs}</g>'

WORDS = [
    ("wTitle", ["फ़ा-ला-ला! क्रिसमस गीत"], ["Deck the Halls"], "#c62828"),
    ("wHat", ["हरी पत्ती की टोपी!"], ["Holly hat!"], "#2e7d32"),
    ("wMorn", ["क्रिसमस की सुबह!"], ["Christmas morning!"], "#c62828"),
    ("wV1", ["घर सजाओ, पेड़ सजाओ!"], ["Decorate the house and tree!"], "#2e7d32"),
    ("wFa1", ["फ़ा-ला-ला-ला-ला!"], ["Fa-la-la-la-la!"], "#6a1fc2"),
    ("wV3", ["चमके तारा, घंटी बोले!"], ["The star shines, the bell rings!"], "#b25e00"),
    ("wFa2", ["फ़ा-ला-ला-ला-ला!"], ["Fa-la-la-la-la!"], "#6a1fc2"),
    ("wTurn", ["मेरी बारी?"], ["My turn?"], "#00838f"),
    ("wLights", ["शाबाश! बत्ती!"], ["Well done! Lights!"], "#b25e00"),
    ("wE1", ["घर सजाओ!"], ["Deck the halls", "with boughs of holly"], "#2e7d32"),
    ("wFa3", ["फ़ा-ला-ला-ला-ला!"], ["Fa-la-la-la-la!"], "#6a1fc2"),
    ("wE3", ["ख़ुश हो जाओ!"], ["'Tis the season to be jolly"], "#c62828"),
    ("wFa4", ["फ़ा-ला-ला-ला-ला!"], ["Fa-la-la-la-la!"], "#6a1fc2"),
    ("wYes", ["हाँ, बनी! लगाओ!"], ["Yes, Bunny!"], "#00838f"),
    ("wSings", ["मिठू भी गा रहा है!"], ["Mithu sings too!"], "#2e7d32"),
    ("wTree", ["पेड़"], ["Tree"], "#2e7d32"),
    ("wStar", ["तारा"], ["Star"], "#b25e00"),
    ("wBatti", ["बत्ती"], ["Lights"], "#c62828"),
    ("wMerry", ["क्रिसमस मुबारक!"], ["Merry Christmas!"], "#c62828"),
    ("wQ", ["बनी का तारा कहाँ है?"], ["Where is Bunny's star?"], "#00838f"),
    ("wBye", ["कल फिर मिलेंगे!"], ["See you tomorrow!"], "#6a1fc2"),
]
def overlays():
    w = '<div class="badge">गोलू की कविता #15 · Golu\'s Rhymes</div>'
    for i, his, ens, hc in WORDS:
        w += (f'<div class="word" id="{i}"><div class="card">' + "".join(f'<div class="hi" style="color:{hc}">{h}</div>' for h in his)
              + "".join(f'<div class="en" style="color:#1565c0">{e}</div>' for e in ens) + '</div></div>')
    return w

HATG = f'<g id="m-hat"><g transform="translate(14,-232)"><g id="m-hatz">{holly_svg(1.45)}</g></g></g>'
MITHU = MITHU.replace('<g id="m-beak">', HATG + '<g id="m-beak">', 1)
assert MITHU.count('id="m-hat"') == 1
i0 = BUNNY.index('<path id="b-sad"'); i1 = BUNNY.index('/>', BUNNY.index('id="b-smile"')) + 2
BUNNY = BUNNY[:i0] + '<g id="b-rest">' + BUNNY[i0:i1] + '</g>' + BUNNY[i1:]

def mtalk(lid, i=0): mithu_talk(OCC[lid][i], D[lid])
def owig(k, t, a=14):
    x, y = ORN[k]
    tl(f'tl.fromTo("#o{k}",{{attr:{{transform:"{tfr(x, y, 0, 1)}"}}}},{{attr:{{transform:"{tfr(x, y, a, 1.12)}"}},duration:.12,yoyo:true,repeat:1,ease:"sine.inOut",immediateRender:false}},{f(t)});')
def punch(t, s=1.025):
    tl(f'tl.fromTo("#punch",{{scale:1}},{{scale:{s},duration:.12,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def gsway(t, a):   # Golu leans on the beat (feet planted: pivot at his feet)
    tl(f'tl.to("#lean",{{rotation:{a},svgOrigin:"0 0",duration:.45,ease:"sine.inOut"}},{f(t)});')
def bpose(sel, p, t, d=.3, ease="power2.inOut"):
    tl(f'tl.to("{sel}",{{attr:{{transform:"{tfr(*p)}"}},duration:{d},ease:"{ease}"}},{f(t)});')
def falala(t0, n=8, who=SHOW):   # ornaments wiggle one after another on the "la"s
    for j in range(n):
        owig(who[j % len(who)], t0 + j * .23, 14 if j % 2 == 0 else -14)
def dance_bar(t0, k):
    gsway(t0, 4 if k % 2 == 0 else -4); gsway(t0 + 1.0, -4 if k % 2 == 0 else 4)
    garm("L", 40 if k % 2 == 0 else 10, t0, .3, "power2.inOut"); garm("R", -10 if k % 2 == 0 else -40, t0 + .08, .3, "power2.inOut")
    b_hop(t0 + .5, 22); b_hop(t0 + 1.5, 22)

def build():
    tl('gsap.set(".word",{opacity:0,scale:.3}); gsap.set(".spk",{opacity:0});')
    tl(f'gsap.set("#g-trunk",{{svgOrigin:"0 -352",rotation:{RREST}}}); gsap.set("#g-ear",{{svgOrigin:"-90 -380"}}); gsap.set("#g-ear2",{{svgOrigin:"90 -380"}});')
    tl('gsap.set("#b-earL",{svgOrigin:"-40 -300"}); gsap.set("#b-earR",{svgOrigin:"44 -300"}); gsap.set("#cam",{transformOrigin:"0px 0px"});')
    tl('gsap.set("#wTitle",{opacity:1,scale:.92}); gsap.set("#m-hat",{opacity:0}); gsap.set("#qm0",{opacity:0});')
    nb = int(DUR / BEAT)
    tl(f'tl.to("#g-body",{{scaleY:.955,scaleX:1.022,svgOrigin:"0 0",duration:{BEAT/2},yoyo:true,repeat:{nb*2-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#g-head",{{y:8,rotation:2,svgOrigin:"0 -240",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.1);')
    tl(f'tl.to("#m-wing",{{rotation:-6,svgOrigin:"-24 -140",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#mbob",{{y:-8,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.2);')
    tl(f'tl.to("#b-head",{{rotation:3,svgOrigin:"0 -150",duration:{BEAT},yoyo:true,repeat:{nb-3},ease:"sine.inOut"}},0.15);')
    tl(f'tl.fromTo("#sun",{{y:0}},{{y:-6,duration:2,yoyo:true,repeat:{int(DUR/2)},ease:"sine.inOut"}},0);')
    tl(f'tl.fromTo("#cloud",{{x:0}},{{x:40,duration:{DUR/2:.2f},yoyo:true,repeat:1,ease:"sine.inOut"}},0);')
    tl(f'tl.fromTo("#shaft",{{opacity:.8}},{{opacity:1,duration:1.5,yoyo:true,repeat:{int(DUR/1.5)},ease:"sine.inOut"}},0);')
    tl(f'tl.fromTo("#starRot",{{rotation:-6}},{{rotation:6,svgOrigin:"0 0",duration:1.0,yoyo:true,repeat:{int(DUR)-1},ease:"sine.inOut"}},0);')
    for k in range(int(DUR / 3)):
        t = 2.6 + k * 3.0
        if t > DUR - 1.5: break
        tl(f'tl.fromTo("#g-ear",{{rotation:0}},{{rotation:-8,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{t:.2f}); tl.fromTo("#g-ear2",{{rotation:0}},{{rotation:8,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{t+.12:.2f});')

    # ===== HOOK: frame 1 = holly on the trunk curl + title; trumpet "पूं-पूं!" launches it over his head onto Mithu's crown
    tl('tl.set("#gwrap .pup",{x:8,y:-6},0); tl.set(".bpup",{x:-12,y:6},0); tl.set(".mpup",{x:4,y:4},0);')
    tl('tl.to("#wTitle",{scale:1,duration:.3,ease:"back.out(3)"},0.02);')
    sp = T["spring"]
    trunk(-44, CUE["h1"], .14, "power3.out"); trunk(-20, sp + .55, .3, "power2.inOut")
    tl(f'tl.fromTo("#rgolu",{{y:0}},{{y:-24,duration:.13,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(CUE["h1"]+.05)});')
    ears(CUE["h1"], 22, .12); ears(sp + .4, 0, .3)
    fly("#holly", sp, HOLLY0, HAT, 0, 0, .8, 1.45 * MS, .7, hide=True, mid=HOLLY_MID)
    look(-10, sp + .1, -16); mlook(4, sp + .3, -5); blook(-12, sp + .3, -8)
    tl(f'tl.set("#m-hat",{{opacity:1}},{f(sp+.7)}); tl.fromTo("#m-all",{{scaleY:1}},{{scaleY:.92,svgOrigin:"0 0",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(sp+.7)});')
    sparkle_at(0, sp + .7)
    word_out("wTitle", CUE["m1"] - .1)
    mtalk("m1"); card("wHat", CUE["m1"], END("m1") + .15)
    tl(f'tl.to("#mbody",{{scale:1.06,svgOrigin:"0 -100",duration:.25,yoyo:true,repeat:1,ease:"sine.inOut"}},{f(CUE["m1"])});')
    happy(CUE["m1"] + .3, END("m1"))
    # g1 Christmas morning
    look(10, CUE["g1"], -4); card("wMorn", CUE["g1"], END("g1") + .15)
    garm("L", 70, CUE["g1"] + .1, .25); garm("R", -70, CUE["g1"] + .16, .25); garm("L", 0, END("g1"), .3, "power2.inOut"); garm("R", 0, END("g1") + .06, .3, "power2.inOut")
    sparkle_at(5, T["shaft"]); happy(END("g1") - .4, END("g1") + .2)
    # ===== HINDI VERSE
    V0 = T["V0"]
    card("wV1", CUE["v1"], END("v1") + .1); trunk(26, CUE["v1"] + .3, .3, "back.out(1.6)"); look(13, CUE["v1"], -2); trunk(-10, END("v1"), .3, "power2.inOut")
    card("wFa1", CUE["v2"], END("v2") + .1); falala(CUE["v2"] + .1)
    card("wV3", CUE["v3"], END("v3") + .1); look(10, CUE["v3"], -16)
    tl(f'tl.fromTo("#starT .srays",{{opacity:0}},{{opacity:1,duration:.15,yoyo:true,repeat:3,immediateRender:false}},{f(CUE["v3"]+.05)});')
    tl(f'tl.fromTo("#starS",{{attr:{{transform:"scale(1)"}}}},{{attr:{{transform:"scale(1.18)"}},duration:.15,yoyo:true,repeat:1,immediateRender:false}},{f(CUE["v3"]+.05)});')
    owig(8, CUE["v3"] + 1.0, 22); owig(8, CUE["v3"] + 1.3, -22); look(12, CUE["v3"] + .9, -12)
    card("wFa2", CUE["v4"], END("v4") + .1); falala(CUE["v4"] + .1)
    for k in range(4): dance_bar(V0 + 2 * k, k)
    gsway(V0 + 8.0, 0); garm("L", 0, V0 + 8.0, .3, "power2.inOut"); garm("R", 0, V0 + 8.05, .3, "power2.inOut")
    # ===== BUNNY asks, waits, hangs her star -> lights ON
    tt = T["tap"]
    for j in range(2):
        tl(f'tl.fromTo("#b-foot",{{rotation:0}},{{rotation:-14,svgOrigin:"10 -8",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(tt+j*.22)});')
    blook(-12, tt, 4)
    barm("R", -108, CUE["b1"] + .05, .25); tl(f'tl.to("#b-armR",{{rotation:-118,svgOrigin:"60 -148",duration:.14,yoyo:true,repeat:3,ease:"sine.inOut"}},{f(CUE["b1"]+.35)});')
    card("wTurn", CUE["b1"], END("b1") + .25); look(13, CUE["b1"], 0)
    g_nod(T["nod"]); g_nod(T["nod"] + .4); barm("R", 0, T["nod"] + .3, .25, "power2.inOut"); bhappy(CUE["g2"], END("g2"))
    happy(CUE["g2"], END("g2")); card("wYes", CUE["g2"], END("g2") + .1)
    hg = T["hang"]
    tl(f'tl.fromTo("#dbunny",{{x:0,y:0}},{{x:{-120/BS:.0f},y:{-10/BS:.0f},duration:.18,ease:"power3.in",immediateRender:false}},{f(hg-.5)});')
    tl(f'tl.fromTo("#zoomS",{{opacity:0}},{{opacity:.8,duration:.08,yoyo:true,repeat:1,immediateRender:false}},{f(hg-.52)});')
    bpose("#bstar", BSTZ, hg - .5, .18, "power3.in")
    barm("L", 110, hg - .25, .14); fly("#bstar", hg - .18, BSTZ[:2], BSTH[:2], BSTZ[2], BSTH[2], BST0[3], BSTH[3], .3, hide=False, mid=((BSTZ[0] + BSTH[0]) / 2, BSTH[1] - 50))
    sparkle_at(1, hg + .12); barm("L", 0, hg + .3, .2, "power2.inOut")
    tl(f'tl.to("#dbunny",{{x:0,y:0,duration:.2,ease:"power3.out"}},{f(hg+.4)});'); blook(-12, hg, -6); look(13, hg - .2, -2)
    lt = T["lights"]
    tl(f'tl.set("#bon",{{opacity:1}},{f(lt)}); tl.set("#boff",{{opacity:0}},{f(lt)}); tl.fromTo("#tglow",{{opacity:0}},{{opacity:.8,duration:.4}},{f(lt)});')
    tl(f'tl.to("#warm",{{opacity:.2,duration:.5}},{f(lt)});')
    tl(f'tl.fromTo("#bhalo",{{opacity:.55}},{{opacity:1,duration:.75,yoyo:true,repeat:{int((DUR-lt)/0.75)-2},ease:"sine.inOut",immediateRender:false}},{f(lt+.5)});')
    sparkle_at(4, lt); sparkle_at(6, lt + .15)
    card("wLights", CUE["g5"], END("g5") + .3); happy(CUE["g5"], END("g5")); b_hop(CUE["g5"] + .2, 34); bhappy(CUE["g5"], END("g5") + .3)
    garm("L", 110, CUE["g5"], .2); garm("R", -110, CUE["g5"] + .06, .2); garm("L", 0, END("g5") + .1, .3, "power2.inOut"); garm("R", 0, END("g5") + .16, .3, "power2.inOut")
    # ===== ENGLISH VERSE (kids)
    E0 = T["E0"]
    card("wE1", CUE["e1"], END("e1") + .1)
    tl(f'tl.fromTo("#tglow",{{opacity:.8}},{{opacity:1,duration:.2,yoyo:true,repeat:1,immediateRender:false}},{f(CUE["e1"]+.75)});')   # "boughs" -> branches glow
    tl(f'tl.fromTo("#m-hatz",{{attr:{{transform:"rotate(0)"}}}},{{attr:{{transform:"rotate(14)"}},duration:.14,yoyo:true,repeat:3,ease:"sine.inOut",immediateRender:false}},{f(CUE["e1"]+1.25)});')  # "holly"
    mlook(-3, CUE["e1"] + 1.2, -5)
    card("wFa3", CUE["e2"], END("e2") + .1); falala(CUE["e2"] + .1)
    card("wE3", CUE["e3"], END("e3") + .1); happy(CUE["e3"] + .3, END("e3"))
    card("wFa4", CUE["e4"], END("e4") + .1); falala(CUE["e4"] + .1)
    for k in range(4): dance_bar(E0 + 2 * k, k)
    gsway(E0 + 8.0, 0); garm("L", 0, E0 + 8.0, .3, "power2.inOut"); garm("R", 0, E0 + 8.05, .3, "power2.inOut")
    # ===== MITHU gag + Golu laughs
    mtalk("m2"); look(-13, CUE["m2"], -10)
    tl(f'tl.fromTo("#m-hatz",{{attr:{{transform:"rotate(0)"}}}},{{attr:{{transform:"rotate(-16)"}},duration:.12,yoyo:true,repeat:{int(D["m2"]/.24)*2-1},ease:"sine.inOut",immediateRender:false}},{f(CUE["m2"])});')
    happy(CUE["g3"], END("g3") + .1); card("wSings", CUE["g3"], END("g3") + .1); g_hop(CUE["g3"] + .2, 16); g_hop(CUE["g3"] + .6, 12)
    # ===== RECAP
    card("wTree", CUE["r1"], END("r2") + .05); look(13, CUE["r1"], -6); trunk(26, CUE["r1"], .25, "back.out(1.6)")
    tl(f'tl.fromTo("#tglow",{{opacity:.8}},{{opacity:1,duration:.18,yoyo:true,repeat:3,immediateRender:false}},{f(CUE["r1"])});'); bounce("#treeB", CUE["r1"] + .05, 1.04, "50% 100%")
    card("wStar", CUE["r3"], END("r4") + .05); look(10, CUE["r3"], -16); trunk(-30, CUE["r3"], .25, "back.out(1.6)")
    tl(f'tl.fromTo("#starS",{{attr:{{transform:"scale(1)"}}}},{{attr:{{transform:"scale(1.25)"}},duration:.15,yoyo:true,repeat:3,immediateRender:false}},{f(CUE["r3"])});')
    tl(f'tl.fromTo("#starT .srays",{{opacity:0}},{{opacity:1,duration:.15,yoyo:true,repeat:3,immediateRender:false}},{f(CUE["r3"])});')
    card("wBatti", CUE["r5"], END("r6") + .05); look(12, CUE["r5"], -8); trunk(10, CUE["r5"], .25, "back.out(1.6)")
    tl(f'tl.set("#bon",{{opacity:0}},{f(CUE["r5"]+.05)}); tl.set("#bon",{{opacity:1}},{f(CUE["r5"]+.2)}); tl.set("#bon",{{opacity:0}},{f(CUE["r5"]+.35)}); tl.set("#bon",{{opacity:1}},{f(CUE["r5"]+.5)});')
    trunk(-10, END("r6"), .3, "power2.inOut"); look(0, END("r6"), 0)
    for k, lid in enumerate(("r2", "r4", "r6")): mtalk(lid)
    # ===== GREETING + QUESTION + BYE
    card("wMerry", CUE["g4"], END("k1") + .3); happy(CUE["g4"], END("k1"))
    garm("L", 115, CUE["g4"], .2); garm("R", -115, CUE["g4"] + .06, .2); garm("L", 0, END("k1"), .3, "power2.inOut"); garm("R", 0, END("k1") + .06, .3, "power2.inOut")
    b_hop(CUE["k1"], 36); bunny_cheer(CUE["k1"] + .05, .6); bhappy(CUE["k1"], END("k1") + .2)
    for k, (x, y) in enumerate(((300, 900), (860, 1000), (540, 760))): sparkle_at(5 + k if k < 2 else 2, CUE["k1"] + k * .15)
    card("wQ", CUE["x1"], T["pause"] + .9); look(2, CUE["x1"], 4); blook(0, CUE["x1"], 0); mlook(0, CUE["x1"], 0)
    tl(f'tl.fromTo("#bstarS",{{attr:{{transform:"scale(1)"}}}},{{attr:{{transform:"scale(1.25)"}},duration:.2,yoyo:true,repeat:5,immediateRender:false}},{f(T["pause"]-.4)});')
    tl(f'tl.fromTo("#qm0",{{opacity:0,scale:.3}},{{opacity:1,scale:1,transformOrigin:"50% 50%",duration:.25,ease:"back.out(2.4)",immediateRender:false}},{f(T["pause"]-.4)}); tl.to("#qm0",{{opacity:0,duration:.18}},{f(T["pause"]+.9)});')
    by = CUE["x2"]
    card("wBye", by, END("x3") + .1)
    happy(by + .05, END("x3")); garm("R", -120, by + .1, .2); tl(f'tl.to("#g-armR",{{rotation:-95,svgOrigin:"128 -226",duration:.16,yoyo:true,repeat:3}},{f(by+.3)});')
    garm("R", 0, by + 1.0, .25, "power2.inOut")
    barm("R", -120, by + .15, .2); tl(f'tl.to("#b-armR",{{rotation:-100,svgOrigin:"60 -148",duration:.15,yoyo:true,repeat:3}},{f(by+.35)});'); barm("R", 0, by + 1.0, .3, "power2.inOut")
    # ===== LOOP (sparkle wipe): lights off, Bunny's star back to her paws, holly back to the trunk curl
    lp = T["wipe"]
    tl(f'tl.fromTo("#wipe",{{opacity:0,scale:.4}},{{opacity:1,scale:1.15,transformOrigin:"50% 50%",duration:.3,ease:"power2.out",immediateRender:false}},{f(lp)}); tl.to("#wipe",{{opacity:0,scale:1.4,duration:.4}},{f(lp+.4)});')
    tl(f'tl.set("#bon",{{opacity:0}},{f(lp+.3)}); tl.set("#boff",{{opacity:1}},{f(lp+.3)}); tl.to("#tglow",{{opacity:0,duration:.3}},{f(lp+.3)}); tl.to("#warm",{{opacity:0,duration:.3}},{f(lp+.3)});')
    fly("#bstar", lp + .1, BSTH[:2], BST0[:2], BSTH[2], BST0[2], BSTH[3], BST0[3], .45, hide=False, mid=((BSTH[0] + BST0[0]) / 2, BST0[1] - 120))
    tl(f'tl.to("#m-all",{{rotation:22,svgOrigin:"0 0",duration:.2,yoyo:true,repeat:1,ease:"power2.inOut"}},{f(lp-.05)}); tl.set("#m-hat",{{opacity:0}},{f(lp+.1)});')
    fly("#holly", lp + .1, HAT, HOLLY0, 0, 0, 1.45 * MS, .8, .55, hide=False, mid=HOLLY_MID)
    trunk(RREST, DUR - .6, .3, "power2.inOut"); look(8, DUR - .55, -6); blook(-12, DUR - .45, 6); mlook(4, DUR - .45, 4)
    tl(f'tl.fromTo("#wTitle",{{opacity:0,scale:.3}},{{opacity:1,scale:.92,duration:.3,ease:"back.out(1.5)",immediateRender:false}},{f(DUR-.6)});')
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
    gshadow = f'<ellipse cx="{GX}" cy="{GY+8}" rx="130" ry="20" fill="#5a2a20" opacity=".25"/>'
    bunny = f'<g id="pbunny" transform="translate({BUN[0]},{BUN[1]}) scale({BS})"><g id="dbunny"><g id="rbunny"><g filter="url(#f3d)">{BUNNY}</g></g></g></g>'
    bshadow = f'<ellipse cx="{BUN[0]}" cy="{BUN[1]+6}" rx="70" ry="12" fill="#5a2a20" opacity=".25"/>'
    zoomS = ('<g id="zoomS" opacity="0">' + "".join(f'<path d="M{BUN[0]+60},{BUN[1]-120+i*34} L{BUN[0]-120},{BUN[1]-140+i*30}" stroke="#ffffff" stroke-width="12" stroke-linecap="round" opacity="{.9-i*.2:.1f}"/>' for i in range(3)) + '</g>')
    orns = "".join(f'<g id="o{k}" class="orn" transform="{tfr(*ORN[k], 0, 1)}"><g filter="url(#f3d)">{ornament(k)}</g></g>' for k in SHOW)
    starT = f'<g id="starT"><g transform="translate({STAR[0]},{STAR[1]})"><g id="starRot"><g id="starS" transform="scale(1)">{star_svg()}</g></g></g></g>'
    bstar = f'<g id="bstar" transform="{tfr(*BST0)}"><g id="bstarS" transform="scale(1)"><g filter="url(#f3d)">{bstar_svg()}</g></g></g>'
    holly = f'<g id="holly" transform="{tfr(*HOLLY0, 0, .8)}"><g filter="url(#f3d)">{holly_svg(1.25)}</g></g>'
    tglow = f'<ellipse id="tglow" cx="{TC}" cy="1120" rx="420" ry="520" fill="url(#gGlowT)" opacity="0"/>'
    qm0 = (f'<g transform="translate({BSTH[0]+70},{BSTH[1]-110})"><g id="qm0"><circle r="46" fill="#ffffff" opacity=".95"/>'
           '<text x="0" y="27" text-anchor="middle" font-family="Baloo2" font-weight="800" font-size="74" fill="#d81b60">?</text></g></g>')
    wipe = ('<g transform="translate(600,1150)"><g id="wipe" opacity="0">' + "".join(
        f'<path d="M0,-34 L8,-8 L34,0 L8,8 L0,34 L-8,8 L-34,0 L-8,-8Z" fill="#fff6b0" transform="translate({dx},{dy}) scale({s})"/>' for dx, dy, s in
        [(0, 0, 2.2), (-260, 120, 1.2), (240, 160, 1.3), (-180, -260, 1.0), (200, -220, 1.1), (-320, -60, .8), (330, -40, .9), (40, 300, 1.0), (-60, -420, .9)]) + '</g></g>')
    svg = f'''<svg id="world" viewBox="0 0 1080 1920" width="1080" height="1920" xmlns="http://www.w3.org/2000/svg">
<defs>{defs}<filter id="fblurB" x="-5%" y="-5%" width="110%" height="110%"><feGaussianBlur stdDeviation="2.2"/></filter></defs>
<g>
{room()}
{shelf()}
{mithu}
{tglow}
<g id="treeB">{tree()}
{lights()}
{orns}
{starT}</g>
{gshadow}
{golu}
{bshadow}
{bunny}
{zoomS}
{bstar}
<rect id="warm" width="1080" height="1920" fill="#ffb86b" opacity="0" style="mix-blend-mode:screen"/>
{sparkle("sp0", *HAT, .8)}{sparkle("sp1", *BSTH[:2], .7)}{sparkle("sp2", 540, 760, .9)}{sparkle("sp3", 300, 900, .7)}{sparkle("sp4", *STAR, 1.0)}{sparkle("sp5", 470, 1250, .9)}{sparkle("sp6", 860, 1000, .9)}
{qm0}
{holly}
{wipe}
</g>
</svg>'''
    css = """
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-latin-800-normal.woff2) format("woff2");font-weight:800}
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-devanagari-800-normal.woff2) format("woff2");font-weight:800;unicode-range:U+0900-097F,U+1CD0-1CF9,U+200C-200D,U+20A8,U+20B9,U+25CC,U+A830-A839,U+A8E0-A8FF}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#ffd09a}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Baloo2,sans-serif}
#cam{position:absolute;inset:0}
#punch{position:absolute;inset:0;transform-origin:50% 60%}
#world{position:absolute;inset:0}
#ovl{position:absolute;inset:0}
.word{position:absolute;left:60px;width:860px;top:420px;text-align:center;line-height:1.08;white-space:nowrap}
.word .card{display:inline-block;background:rgba(255,246,232,.92);border-radius:48px;padding:8px 36px 14px}
.word .hi{font-size:100px;font-weight:800;-webkit-text-stroke:16px #fff;paint-order:stroke fill;text-shadow:0 10px 0 rgba(20,20,60,.22)}
.word .en{font-size:64px;font-weight:800;-webkit-text-stroke:14px #fff;paint-order:stroke fill;margin-top:4px;text-shadow:0 8px 0 rgba(20,20,60,.22)}
.badge{position:absolute;top:296px;left:60px;padding:10px 24px;border-radius:40px;background:rgba(255,255,255,.94);color:#c62828;font-size:34px;font-weight:800;box-shadow:0 6px 0 rgba(20,20,60,.2)}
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
