"""Golu & Dost Ep 51 — गोलू सीखो #3: गिनती 1 से 10 🎄 | Counting 1 to 10 (Christmas Eve tree).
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
    lg("gNight", [(0, "#0b1a4a"), (.55, "#1c3f94"), (1, "#3a6fd0")]),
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
RDOWN, RUP = 5, -46
TIP = tipw(RDOWN)
BOX = (round(TIP[0]) + 4, round(TIP[1]) + 96)        # box bottom centre (open top just under the trunk tip)
TC = 662                                              # tree centre x
POTB = 1612                                           # pot bottom
ORN = [(512, 1388), (597, 1334), (560, 1240), (614, 1160), (704, 1122), (680, 1258), (790, 1386), (776, 1228), (712, 990)]
STAR = (TC, 792)
BUN = (898, 1640); BS = .52
MI = (100, 1000); MS = .7
HAT = (MI[0] + 22 * MS, MI[1] - 244 * MS)
BSPOT = [(-120, 0), (-118, -10), (-150, -6)]        # Bunny's zip-hop offsets (screen px) toward the tree for 7, 8, 9

def ornament(i, r=31):
    num = i + 1
    cap = (f'<rect x="{-r*.34:.1f}" y="{-r-9:.1f}" width="{r*.68:.1f}" height="12" rx="4" fill="url(#gGold)"/>'
           f'<path d="M-4,{-r-9} q4,-12 8,0" stroke="#e0a010" stroke-width="3" fill="none"/>')
    if i == 8:   # 9 = small gold BELL (Ep49 callback)
        body = (f'<path d="M0,{-r} C{r*.75:.1f},{-r} {r*.7:.1f},{r*.2:.1f} {r*1.05:.1f},{r*.7:.1f} L{-r*1.05:.1f},{r*.7:.1f} C{-r*.7:.1f},{r*.2:.1f} {-r*.75:.1f},{-r} 0,{-r}Z" fill="url(#gB8)"/>'
                f'<circle cy="{r*.82:.1f}" r="8" fill="#c77a12"/><ellipse cx="{-r*.35:.1f}" cy="{-r*.35:.1f}" rx="{r*.22:.1f}" ry="{r*.4:.1f}" fill="#fff" opacity=".6" transform="rotate(20 {-r*.35:.1f} {-r*.35:.1f})"/>')
        ty = 8
    else:
        body = (f'<circle r="{r}" fill="url(#gB{i})"/><path d="M{r*.55:.1f},{r*.55:.1f} A{r},{r} 0 0 1 {-r*.4:.1f},{r*.88:.1f}" stroke="#ffffff" stroke-width="4" fill="none" opacity=".25"/>'
                f'<ellipse cx="{-r*.36:.1f}" cy="{-r*.42:.1f}" rx="{r*.34:.1f}" ry="{r*.2:.1f}" fill="#fff" opacity=".8" transform="rotate(-30 {-r*.36:.1f} {-r*.42:.1f})"/>'
                f'<circle cx="{-r*.08:.1f}" cy="{-r*.62:.1f}" r="{r*.07:.1f}" fill="#fff" opacity=".8"/>')
        ty = 11
    return (cap + body + f'<circle cy="{ty-11}" r="17" fill="#ffffff" opacity=".95"/><text x="0" y="{ty}" text-anchor="middle" font-family="Baloo2" font-weight="800" font-size="28" fill="#3a2060">{num}</text>')
def star_svg(s=1.0):
    pts = " ".join(f"{(52 if j % 2 == 0 else 22) * math.sin(math.pi * j / 5):.1f},{-(52 if j % 2 == 0 else 22) * math.cos(math.pi * j / 5):.1f}" for j in range(10))
    rays = "".join(f'<path d="M0,-62 L6,-86 L-6,-86Z" fill="#fff3a0" transform="rotate({a})"/>' for a in range(0, 360, 45))
    return (f'<g transform="scale({s})"><g class="srays" opacity="0">{rays}</g><polygon points="{pts}" fill="url(#gGold)" stroke="#f5a623" stroke-width="7" stroke-linejoin="round"/>'
            '<ellipse cx="-14" cy="-20" rx="10" ry="6" fill="#fff" opacity=".75" transform="rotate(-30 -14 -20)"/>'
            '<text x="0" y="13" text-anchor="middle" font-family="Baloo2" font-weight="800" font-size="32" fill="#b25e00">10</text></g>')
def tinsel_svg():
    """tinsel-wrapped party CONE (red cloth cone, gold + green tinsel spiral, red pom, strands down ONE side) — tip at (0,-96), base y 0"""
    cone = '<path d="M-46,0 L0,-96 L46,0 Q0,14 -46,0Z" fill="url(#gCloth)"/>'
    spiral = "".join(f'<path d="M{-40+j*13},{-6-j*22} Q{4},{-2-j*22} {38-j*13},{-18-j*22}" stroke="{c}" stroke-width="9" fill="none" stroke-linecap="round"/>' for j, c in enumerate(["#ffd23f", "#3fbf4a", "#ffd23f", "#3fbf4a"]))
    fr = "".join(f'<path d="M{-40+j*10},{2} l{-2+j%2*3},{10}" stroke="#ffd23f" stroke-width="4" stroke-linecap="round"/>' for j in range(9))
    strands = "".join(f'<path d="M40,-4 q{14+j*6},{18+j*8} {6+j*4},{40+j*8}" stroke="{c}" stroke-width="5" fill="none" stroke-linecap="round"/>' for j, c in enumerate(["#ffd23f", "#3fbf4a"]))
    return (f'{strands}{cone}{spiral}{fr}<ellipse cx="-16" cy="-40" rx="6" ry="16" fill="#fff" opacity=".35" transform="rotate(25 -16 -40)"/>'
            '<circle cy="-100" r="13" fill="#ff3b5c"/><circle cx="-4" cy="-104" r="4" fill="#fff" opacity=".7"/>')

# ---------------- set ----------------
def room():
    stars = "".join(f'<g transform="translate({x},{y}) scale({s})"><path d="M0,-10 L3,-3 L10,0 L3,3 L0,10 L-3,3 L-10,0 L-3,-3Z" fill="#fff6c2"/></g>' for x, y, s in
                    ((360, 760, 1), (450, 860, .7), (560, 740, .8), (420, 1010, .6), (520, 960, .9), (650, 880, .6), (330, 920, .7), (600, 1050, .6), (700, 760, .5)))
    win = (f'<g id="win"><rect x="270" y="690" width="560" height="470" rx="26" fill="#9a6a3a"/><rect x="292" y="712" width="516" height="426" rx="16" fill="url(#gNight)"/>'
           f'<circle cx="738" cy="800" r="110" fill="url(#gMoonH)"/><g id="moon"><circle cx="738" cy="800" r="52" fill="url(#gMoon)"/>'
           '<path d="M718,792 q8,-7 16,0 M744,792 q8,-7 16,0" stroke="#c48a2a" stroke-width="5" fill="none" stroke-linecap="round"/>'
           '<path d="M726,814 q12,12 24,0" stroke="#c48a2a" stroke-width="5" fill="none" stroke-linecap="round"/></g>'
           f'<g id="stars">{stars}</g>'
           '<path d="M292,1050 q90,-40 180,-10 q90,30 170,-20 q90,-40 166,0 V1138 H292Z" fill="#2a4f9a" opacity=".7"/>'
           '<path d="M550,712 V1138 M292,925 H808" stroke="#9a6a3a" stroke-width="14"/>'
           '<path d="M312,730 L372,730 L312,800Z" fill="#fff" opacity=".12"/>'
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
    warm = '<rect id="warm" width="1080" height="1920" fill="#ffb86b" opacity="0" style="mix-blend-mode:screen"/>'
    return f'{wall}<g filter="url(#fblurB)">{win}{tor}</g>{rug}'

def shelf():
    x0, x1, top = 22, 178, 1006
    return (f'<g><ellipse cx="{(x0+x1)/2}" cy="1612" rx="100" ry="12" fill="#5a3a20" opacity=".25"/>'
            f'<rect x="{x0}" y="{top}" width="{x1-x0}" height="{1606-top}" rx="12" fill="url(#gWood)"/>'
            f'<rect x="{x0+12}" y="{top+30}" width="{x1-x0-24}" height="250" rx="8" fill="#a8693a" opacity=".55"/>'
            f'<rect x="{x0+12}" y="{top+300}" width="{x1-x0-24}" height="250" rx="8" fill="#a8693a" opacity=".55"/>'
            f'<rect x="{x0-8}" y="{top-8}" width="{x1-x0+16}" height="18" rx="7" fill="#e8b878"/>'
            f'<circle cx="70" cy="{top+230}" r="22" fill="#f5b83d"/><rect x="56" y="{top+180}" width="28" height="30" rx="8" fill="#f5b83d"/>'   # brass lota
            f'<rect x="104" y="{top+200}" width="42" height="52" rx="6" fill="#6fb8e8"/><rect x="104" y="{top+520}" width="52" height="30" rx="6" fill="#ff8fb0"/></g>')

def tree():
    tiers = [(1222, 1426, 112, 206, 5, "gPine2"), (1030, 1262, 82, 166, 4, "gPine2"), (846, 1068, 22, 122, 3, "gPine1")]
    out = (f'<ellipse cx="{TC}" cy="{POTB+4}" rx="150" ry="18" fill="#5a2a20" opacity=".25"/>'
           f'<rect x="{TC-20}" y="1400" width="40" height="70" fill="#8a5230"/>')
    for (yt, yb, wt, wb, nb, g) in tiers:
        bw = 2 * wb / nb; sc = "".join(f' Q{TC-wb+bw*(j+.5):.1f},{yb+20} {TC-wb+bw*(j+1):.1f},{yb}' for j in range(nb))
        out += (f'<path d="M{TC-wt},{yt} Q{TC},{yt-40} {TC+wt},{yt} L{TC+wb},{yb}{"".join(f" Q{TC+wb-bw*(j+.5):.1f},{yb+22} {TC+wb-bw*(j+1):.1f},{yb}" for j in range(nb))} Z" fill="url(#{g})"/>'
                f'<path d="M{TC-wb+14},{yb-14}{"".join(f" Q{TC-wb+bw*(j+.5):.1f},{yb+4} {TC-wb+bw*(j+1):.1f},{yb-14}" for j in range(nb))}" stroke="#167a3e" stroke-width="10" fill="none" opacity=".35" transform="translate(0,-2)"/>'
                f'<path d="M{TC-wt+10},{yt+20} Q{TC-wb*.6},{(yt+yb)/2} {TC-wb*.7},{yb-24}" stroke="#b6ffc4" stroke-width="10" fill="none" opacity=".35" stroke-linecap="round"/>')
    # pot (terracotta, red cloth with gold border)
    out += (f'<path d="M{TC-118},1440 L{TC-96},{POTB} Q{TC},{POTB+14} {TC+96},{POTB} L{TC+118},1440Z" fill="url(#gPot)"/>'
            f'<path d="M{TC-122},1462 Q{TC},1500 {TC+122},1462 L{TC+112},1548 Q{TC},1585 {TC-112},1548Z" fill="url(#gCloth)"/>'
            f'<path d="M{TC-112},1548 Q{TC},1585 {TC+112},1548" stroke="#ffc94a" stroke-width="8" fill="none"/>'
            + "".join(f'<circle cx="{TC-80+j*40}" cy="{1520 + (6 if j in (1, 3) else 0)}" r="5" fill="#ffe08a"/>' for j in range(5)) +
            f'<rect x="{TC-128}" y="1426" width="256" height="24" rx="10" fill="#f08a55"/><path d="M{TC-110},1432 H{TC-20}" stroke="#ffd0b0" stroke-width="5" opacity=".6" stroke-linecap="round"/>')
    return out
# fairy-light bulbs along the tiers (battery fairy lights — no plug)
BULBS = []
for (y0, y1, x0, x1) in ((1300, 1400, 470, 830), (1120, 1220, 515, 790), (950, 1035, 570, 728)):
    for j in range(7):
        u = j / 6; x = x0 + (x1 - x0) * u; y = y0 + (y1 - y0) * u + 18 * math.sin(math.pi * u)
        BULBS.append((x, y))
BULBC = ["#ffe08a", "#ffb347", "#ff7a7a", "#8fe3ff"]
def lights():
    wire = "".join(f'<path d="M{BULBS[r*7][0]:.0f},{BULBS[r*7][1]-6:.0f}' + "".join(f' L{x:.0f},{y-6:.0f}' for x, y in BULBS[r*7:r*7+7]) + '" stroke="#2f5a30" stroke-width="3" fill="none" opacity=".7"/>' for r in range(3))
    halos = "".join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="22" fill="url(#gHalo)"/>' for x, y in BULBS)
    bulbs = "".join(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="6" ry="8" fill="{BULBC[i%4]}"/>' for i, (x, y) in enumerate(BULBS))
    off = "".join(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="6" ry="8" fill="#d9d2c4"/>' for x, y in BULBS)
    return f'{wire}<g id="boff">{off}</g><g id="bon" opacity="0"><g id="bhalo">{halos}</g>{bulbs}</g>'

def chowki_box():
    x, y = BOX; w, h = 150, 74
    ch = (f'<ellipse cx="{x}" cy="1612" rx="120" ry="14" fill="#5a2a20" opacity=".25"/>'
          f'<rect x="{x-96}" y="{y+6}" width="192" height="22" rx="8" fill="#c98a4e"/>'
          f'<rect x="{x-86}" y="{y+26}" width="22" height="{1606-y-26}" rx="6" fill="url(#gWoodD)"/><rect x="{x+64}" y="{y+26}" width="22" height="{1606-y-26}" rx="6" fill="url(#gWoodD)"/>'
          f'<rect x="{x-70}" y="{y+60}" width="140" height="12" rx="5" fill="#a8693a"/>')
    back = f'<ellipse cx="{x}" cy="{y-h}" rx="{w/2}" ry="14" fill="url(#gBoxIn)"/>'
    front = (f'<path d="M{x-w/2},{y-h} L{x-w/2+6},{y} Q{x},{y+10} {x+w/2-6},{y} L{x+w/2},{y-h} Q{x},{y-h+16} {x-w/2},{y-h}Z" fill="url(#gBox)"/>'
             f'<path d="M{x-w/2+3},{y-h+10} Q{x},{y-h+26} {x+w/2-3},{y-h+10}" stroke="#ffd23f" stroke-width="7" fill="none"/>'
             f'<rect x="{x-9}" y="{y-h+16}" width="18" height="{h-10}" fill="#ffd23f"/>'
             f'<path d="M{x-w/2+12},{y-h+30} L{x-w/2+14},{y-10}" stroke="#fff" stroke-width="6" opacity=".35" stroke-linecap="round"/>')
    return ch, back, front

WORDS = [
    ("wTitle", ["गिनती 1 से 10"], ["Counting 1 to 10"], "#6a1fc2"),
    ("wHat", ["नई टोपी!"], ["New hat!"], "#2e7d32"),
    ("wEve", ["क्रिसमस की शाम"], ["Christmas Eve"], "#c62828"),
    ("wTurn", ["मेरी बारी?"], ["My turn?"], "#00838f"),
    ("wWell", ["शाबाश!"], ["Well done!"], "#2e7d32"),
    ("wMerry", ["क्रिसमस मुबारक!"], ["Merry Christmas!"], "#c62828"),
    ("wAgain", ["चलो फिर से!"], ["Let's count again!"], "#6a1fc2"),
    ("wBye", ["कल फिर मिलेंगे!"], ["See you tomorrow!"], "#6a1fc2"),
]
HI = ["एक", "दो", "तीन", "चार", "पाँच", "छह", "सात", "आठ", "नौ", "दस"]
EN = ["One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine", "Ten"]
NCOL = ["#c62840", "#1f6fd8", "#7a3fd8", "#b85200", "#b8387a", "#08877c", "#a01890", "#b8202f", "#9a6400", "#b07800"]
STAR_ICON = '<svg width="34" height="34" viewBox="-30 -30 60 60" style="display:block"><polygon points="0,-27 7,-9 26,-8 11,4 16,23 0,12 -16,23 -11,4 -26,-8 -7,-9" fill="#ffd23f" stroke="#f5a623" stroke-width="4" stroke-linejoin="round"/></svg>'
def overlays():
    w = '<div class="badge">गोलू सीखो #3 · Learn with Golu</div>'
    for i, his, ens, hc in WORDS:
        w += (f'<div class="word" id="{i}"><div class="card">' + "".join(f'<div class="hi" style="color:{hc}">{h}</div>' for h in his)
              + "".join(f'<div class="en" style="color:#1565c0">{e}</div>' for e in ens) + '</div></div>')
    for n in range(10):
        st = " ⭐" if n == 9 else ""
        w += (f'<div class="word num" id="n{n}"><div class="card"><div class="hi"><span style="color:{NCOL[n]}">{n+1}</span> · <span style="color:{NCOL[n]}">{HI[n]}</span></div>'
              f'<div class="en" style="color:#1565c0">{EN[n]}{st}</div></div></div>')
    w += '<div class="row" id="row">' + "".join(
        f'<div class="slot"><div class="dash"></div><div class="dot" id="d{n}" style="background:{NCOL[n]}">{STAR_ICON if n == 9 else n+1}</div></div>' for n in range(10)) + '</div>'
    return w

HATG = f'<g id="m-hat"><g transform="translate(22,-244) rotate(28)">{tinsel_svg()}</g></g>'
MITHU = MITHU.replace('<g id="m-beak">', HATG + '<g id="m-beak">', 1)
assert MITHU.count('id="m-hat"') == 1
i0 = BUNNY.index('<path id="b-sad"'); i1 = BUNNY.index('/>', BUNNY.index('id="b-smile"')) + 2
BUNNY = BUNNY[:i0] + '<g id="b-rest">' + BUNNY[i0:i1] + '</g>' + BUNNY[i1:]

def mtalk(lid, i=0): mithu_talk(OCC[lid][i], D[lid])
def opop(k, t):          # ornament k lands on its branch at t (tiny squash), from the box
    x, y = ORN[k]
    tl(f'tl.set("#o{k}",{{opacity:1}},{f(t-.32)});')
    tl(f'tl.fromTo("#o{k}",{{attr:{{transform:"{tfr(BOX[0], BOX[1]-80, 0, .5)}"}}}},{{attr:{{transform:"{tfr((BOX[0]+x)/2, min(y, BOX[1])-130, 0, .85)}"}},duration:.16,ease:"power2.out",immediateRender:false}},{f(t-.32)});')
    tl(f'tl.to("#o{k}",{{attr:{{transform:"{tfr(x, y, 0, 1.15)}"}},duration:.16,ease:"power2.in"}},{f(t-.16)});')
    tl(f'tl.to("#o{k}",{{attr:{{transform:"{tfr(x, y, 0, 1)}"}},duration:.2,ease:"back.out(3)"}},{f(t)});')
def opop_b(k, t):        # Bunny-hung: pops in place with a sparkle (she zips to it)
    x, y = ORN[k]
    tl(f'tl.set("#o{k}",{{opacity:1,attr:{{transform:"{tfr(x, y, 0, .2)}"}}}},{f(t-.12)}); tl.to("#o{k}",{{attr:{{transform:"{tfr(x, y, 0, 1)}"}},duration:.25,ease:"back.out(3)"}},{f(t-.12)});')
def owig(k, t, a=14):
    x, y = ORN[k]
    tl(f'tl.fromTo("#o{k}",{{attr:{{transform:"{tfr(x, y, 0, 1)}"}}}},{{attr:{{transform:"{tfr(x, y, a, 1.12)}"}},duration:.12,yoyo:true,repeat:1,ease:"sine.inOut",immediateRender:false}},{f(t)});')
def num_card(n, t0, t1):
    tl(f'tl.fromTo("#n{n}",{{opacity:0,scale:.4}},{{opacity:1,scale:1,duration:.22,ease:"back.out(2.2)",immediateRender:false}},{f(t0)});')
    tl(f'tl.to("#n{n}",{{opacity:0,scale:.7,duration:.12,ease:"power2.in"}},{f(t1-.12)}); tl.set("#n{n}",{{opacity:0}},{f(t1)});')
def dot_on(n, t):
    tl(f'tl.fromTo("#d{n}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.25,ease:"back.out(2.6)",immediateRender:false}},{f(t)});')
def dot_pulse(n, t):
    tl(f'tl.fromTo("#d{n}",{{scale:1}},{{scale:1.25,duration:.12,yoyo:true,repeat:1,immediateRender:false}},{f(t)});')
def punch(t, s=1.025):
    tl(f'tl.fromTo("#punch",{{scale:1}},{{scale:{s},duration:.12,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def flick(t):            # trunk tosses from the box
    trunk(RDOWN, t - .38, .1, "power2.in"); trunk(-34, t - .28, .16, "back.out(2)")

def build():
    tl('gsap.set(".word",{opacity:0,scale:.3}); gsap.set(".spk",{opacity:0}); gsap.set(".dot",{opacity:0}); gsap.set("#row",{opacity:0}); gsap.set(".orn",{opacity:0});')
    tl('gsap.set("#g-trunk",{svgOrigin:"0 -352",rotation:5}); gsap.set("#g-ear",{svgOrigin:"-90 -380"}); gsap.set("#g-ear2",{svgOrigin:"90 -380"});')
    tl('gsap.set("#b-earL",{svgOrigin:"-40 -300"}); gsap.set("#b-earR",{svgOrigin:"44 -300"}); gsap.set("#cam",{transformOrigin:"0px 0px"});')
    tl('gsap.set("#wTitle",{opacity:1,scale:.92}); gsap.set("#m-hat",{opacity:0}); gsap.set("#tins",{opacity:0}); gsap.set("#starF",{opacity:0});')
    nb = int(DUR / BEAT)
    tl(f'tl.to("#g-body",{{scaleY:.955,scaleX:1.022,svgOrigin:"0 0",duration:{BEAT/2},yoyo:true,repeat:{nb*2-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#g-head",{{y:8,rotation:2,svgOrigin:"0 -240",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.1);')
    tl(f'tl.to("#m-wing",{{rotation:-6,svgOrigin:"-24 -140",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#mbob",{{y:-8,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.2);')
    tl(f'tl.to("#b-head",{{rotation:3,svgOrigin:"0 -150",duration:{BEAT},yoyo:true,repeat:{nb-3},ease:"sine.inOut"}},0.15);')
    tl(f'tl.fromTo("#stars",{{opacity:.75}},{{opacity:1,duration:1.2,yoyo:true,repeat:{int(DUR/1.2)},ease:"sine.inOut"}},0);')
    tl(f'tl.fromTo("#moon",{{y:0}},{{y:-6,duration:2,yoyo:true,repeat:{int(DUR/2)},ease:"sine.inOut"}},0);')
    for k in range(int(DUR / 3)):
        t = 2.6 + k * 3.0
        if t > DUR - 1.5: break
        tl(f'tl.fromTo("#g-ear",{{rotation:0}},{{rotation:-8,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{t:.2f}); tl.fromTo("#g-ear2",{{rotation:0}},{{rotation:8,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{t+.12:.2f});')

    # ===== HOOK: frame 1 = trunk in the box, title card; tinsel springs out onto Mithu's head
    tl('tl.set("#gwrap .pup",{x:6,y:11},0); tl.set(".bpup",{x:-12,y:6},0); tl.set(".mpup",{x:4,y:4},0);')
    tl('tl.set("#wTitle",{opacity:1,scale:.92},0); tl.to("#wTitle",{scale:1,duration:.3,ease:"back.out(3)"},0.02);')
    sp = T["spring"]
    trunk(-62, sp, .14, "power3.out"); trunk(-30, sp + .55, .3, "power2.inOut")
    fly("#tins", sp, (BOX[0], BOX[1] - 90), HAT, -40, 28, .6, MS, .8, hide=True, mid=(20, 1040))     # high arc up the LEFT edge, lands on the crown
    tl(f'tl.fromTo("#rgolu",{{y:0}},{{y:-30,duration:.13,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(sp+.05)});')
    ears(sp + .05, 22, .12); ears(sp + .45, 0, .3)
    look(-13, sp + .1, -16); mlook(4, sp + .3, -5); blook(-12, sp + .3, -8)
    tl(f'tl.set("#m-hat",{{opacity:1}},{f(sp+.8)}); tl.fromTo("#m-all",{{scaleY:1}},{{scaleY:.9,svgOrigin:"0 0",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(sp+.8)});')
    sparkle_at(0, sp + .8)
    happy(CUE["g1"] + .35, END("g1") + .1)
    word_out("wTitle", CUE["m1"] - .1)
    mtalk("m1"); card("wHat", CUE["m1"], END("m1") + .15)
    tl(f'tl.to("#mbody",{{scale:1.06,svgOrigin:"0 -100",duration:.25,yoyo:true,repeat:1,ease:"sine.inOut"}},{f(CUE["m1"])});')
    # g2 / g3 / k1
    look(13, CUE["g2"], -4); card("wEve", CUE["g2"], END("g2") + .15); trunk(-40, CUE["g2"], .3)
    happy(CUE["g2"] + .2, END("g2"))
    card("wTitle", CUE["g3"], END("g3") + .1); look(0, CUE["g3"], 4); g_hop(END("g3") - .3, 18)
    garm("L", 60, CUE["g3"] + .1, .2); garm("R", -60, CUE["g3"] + .15, .2); garm("L", 0, END("g3"), .3, "power2.inOut"); garm("R", 0, END("g3") + .05, .3, "power2.inOut")
    tl(f'tl.fromTo("#row",{{opacity:0,y:-20}},{{opacity:1,y:0,duration:.3,ease:"back.out(2)",immediateRender:false}},{f(T["row"])});')
    trunk(RDOWN, END("g3"), .3, "power2.inOut")
    # ===== COUNT 1-6 (Golu)
    for n in range(6):
        t = OCC[f"h{n+1}"][0]
        flick(t); opop(n, t + .02); dot_on(n, t + .02); num_card(n, t, t + .6); punch(t)
        look(max(-13, min(13, (ORN[n][0] - 400) / 20)), t - .3, max(-16, min(11, (ORN[n][1] - 1300) / 15)))
    for n in range(6):
        t = OCC[f"e{n+1}"][0]; owig(n, t); dot_pulse(n, t); num_card(n, t - .02, t + D[f"e{n+1}"] + .05)
    trunk(-30, END("e6"), .3, "power2.inOut")
    # ===== BUNNY asks, waits
    tt = T["taps"]
    for j in range(2):
        tl(f'tl.fromTo("#b-foot",{{rotation:0}},{{rotation:-14,svgOrigin:"10 -8",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(tt+j*.22)});')
    blook(-12, tt, 4); barm("L", 80, tt + .1, .18, "power2.out"); barm("L", 30, CUE["b1"] - .05, .15, "power2.out")
    barm("R", -108, CUE["b1"] + .05, .25); tl(f'tl.to("#b-armR",{{rotation:-118,svgOrigin:"60 -148",duration:.14,yoyo:true,repeat:3,ease:"sine.inOut"}},{f(CUE["b1"]+.35)});')
    barm("L", 0, CUE["b1"] + .2, .2, "power2.inOut")
    card("wTurn", CUE["b1"], END("b1") + .25); look(13, CUE["b1"], 0)
    g_nod(CUE["g6"] + .05); g_nod(CUE["g6"] + .45); barm("R", 0, CUE["g6"] + .3, .25, "power2.inOut"); bhappy(CUE["g6"] + .2, CUE["g6"] + .9)
    happy(CUE["g6"], END("g6"))
    # ===== COUNT 7-9 (Bunny zips to each, stops, says it)
    for j, n in enumerate((6, 7, 8)):
        t = OCC[f"bh{n+1}"][0]; dx, dy = BSPOT[j]
        tl(f'tl.fromTo("#dbunny",{{x:0,y:0}},{{x:{dx/BS:.0f},y:{dy/BS:.0f},duration:.16,ease:"power3.in",immediateRender:false}},{f(t-.34)});')
        tl(f'tl.fromTo("#zoomS",{{opacity:0}},{{opacity:.8,duration:.08,yoyo:true,repeat:1,immediateRender:false}},{f(t-.36)});')
        barm("L", 110, t - .18, .14); opop_b(n, t + .02); sparkle_at(1 + j, t); dot_on(n, t + .02); num_card(n, t, t + .75); punch(t)
        barm("L", 0, t + .3, .2, "power2.inOut")
        tl(f'tl.to("#dbunny",{{x:0,y:0,duration:.18,ease:"power3.out"}},{f(t+.4)});')
        look(13, t - .2, -6)
    for n in (6, 7, 8):
        t = OCC[f"e{n+1}"][0]; owig(n, t); dot_pulse(n, t); num_card(n, t - .02, t + D[f"e{n+1}"] + .05)
    # ===== TEN: Golu tiptoes, star floats to the top, lights on
    g7 = CUE["g7"]; st = T["star"]
    look(10, g7, -16); trunk(RUP, g7 + .1, .35, "back.out(1.6)")
    tl(f'tl.to("#rgolu",{{y:-26,duration:.3,ease:"power2.out"}},{f(g7+.1)}); tl.to("#rgolu",{{y:0,duration:.3,ease:"power2.inOut"}},{f(st+.9)});')
    TT = tipw(RUP)
    fly("#starF", st, (TT[0], TT[1] - 20), STAR, -20, 0, .5, 1.0, .9, hide=True, mid=(430, 760))
    tl(f'tl.set("#starT",{{opacity:1}},{f(st+.9)});'); sparkle_at(4, st + .9)
    tl(f'tl.fromTo("#starT .srays",{{opacity:0}},{{opacity:1,duration:.3}},{f(st+.9)});')
    tl(f'tl.fromTo("#starRot",{{rotation:-8}},{{rotation:8,svgOrigin:"0 0",duration:.6,yoyo:true,repeat:{int((DUR-st)/0.6)-2},ease:"sine.inOut",immediateRender:false}},{f(st+.95)});')
    dot_on(9, st + .9); num_card(9, st + .9, END("m2") + .1); punch(st + .9, 1.04)
    lt = T["lights"]
    tl(f'tl.set("#bon",{{opacity:1}},{f(lt)}); tl.set("#boff",{{opacity:0}},{f(lt)}); tl.fromTo("#tglow",{{opacity:0}},{{opacity:1,duration:.4}},{f(lt)});')
    tl(f'tl.to("#warm",{{opacity:.16,duration:.5}},{f(lt)}); tl.to("#dim",{{opacity:0,duration:.5}},{f(lt)});')
    tl(f'tl.fromTo("#bhalo",{{opacity:.5}},{{opacity:1,duration:.6,yoyo:true,repeat:{int((DUR-lt)/0.6)-1},ease:"sine.inOut",immediateRender:false}},{f(lt+.5)});')
    trunk(-30, lt + .3, .3, "power2.inOut"); look(0, lt + .2, -10); blook(-20, lt, -8); mlook(5, lt, 0)
    mtalk("m2")
    # g8 laugh + praise, k6 Merry Christmas
    happy(CUE["g8"], END("g8")); garm("L", 110, CUE["g8"], .2); garm("R", -110, CUE["g8"] + .06, .2)
    garm("L", 0, END("g8"), .3, "power2.inOut"); garm("R", 0, END("g8") + .06, .3, "power2.inOut")
    card("wWell", CUE["g8"] + .3, CUE["k6"] - .05); b_hop(CUE["g8"] + .7, 30); bhappy(CUE["g8"] + .6, END("k6"))
    card("wMerry", CUE["k6"] - .05, END("k6") + .3); sparkle_at(5, CUE["k6"]); sparkle_at(6, CUE["k6"] + .2)
    # ===== RECAP
    card("wAgain", CUE["r0"], END("r0") + .1); look(13, CUE["r0"], -6)
    for n in range(10):
        t = OCC[f"h{n+1}"][-1]
        dot_pulse(n, t); punch(t, 1.015)
        if n < 9: owig(n, t, 10)
        else: tl(f'tl.fromTo("#starT",{{scale:1}},{{scale:1.15,svgOrigin:"{STAR[0]} {STAR[1]}",duration:.12,yoyo:true,repeat:1,immediateRender:false}},{f(t)});')
        if n < 9: look(max(-13, min(13, (ORN[n][0] - 400) / 20)), t - .15, max(-16, min(11, (ORN[n][1] - 1300) / 15)))
        else: look(10, t - .15, -16)
        e = OCC[f"e{n+1}"][-1]; dot_pulse(n, e)
        num_card(n, t - .02, t + D[f"h{n+1}"] + .02); num_card(n, e - .02, e + D[f"e{n+1}"] + .02)
    look(0, END("e10", 1), 0)
    # ===== BYE + LOOP
    by = CUE["g9"]
    word_in("wBye", by); word_out("wBye", DUR - .7)
    happy(by + .05, END("k7")); garm("R", -120, by + .1, .2); tl(f'tl.to("#g-armR",{{rotation:-95,svgOrigin:"128 -226",duration:.16,yoyo:true,repeat:5}},{f(by+.3)});')
    garm("R", 0, by + 1.4, .25, "power2.inOut")
    barm("R", -120, by + .15, .2); tl(f'tl.to("#b-armR",{{rotation:-100,svgOrigin:"60 -148",duration:.15,yoyo:true,repeat:3}},{f(by+.35)});'); barm("R", 0, by + 1.1, .3, "power2.inOut")
    bhappy(CUE["k7"], END("k7"))
    lp = DUR - .95
    for n in range(9):      # ornaments sparkle back into the box
        x, y = ORN[n]; t0 = lp + n * .03
        tl(f'tl.to("#o{n}",{{attr:{{transform:"{tfr(BOX[0], BOX[1]-80, 0, .3)}"}},duration:.3,ease:"power2.in"}},{f(t0)}); tl.set("#o{n}",{{opacity:0}},{f(t0+.3)});')
    tl(f'tl.set("#starT",{{opacity:0}},{f(lp)});'); fly("#starF", lp, STAR, (BOX[0], BOX[1] - 80), 0, 0, 1.0, .4, .4, hide=True, mid=(420, 900))
    tl(f'tl.to("#m-all",{{rotation:22,svgOrigin:"0 0",duration:.2,yoyo:true,repeat:1,ease:"power2.inOut"}},{f(lp-.1)}); tl.set("#m-hat",{{opacity:0}},{f(lp+.05)});')
    fly("#tins", lp + .05, HAT, (BOX[0], BOX[1] - 80), 28, 70, MS, .6, .45, hide=True, mid=(20, 1060))
    for n in range(10): tl(f'tl.to("#d{n}",{{opacity:0,scale:.4,duration:.15}},{f(lp+n*.025)});')
    tl(f'tl.to("#row",{{opacity:0,duration:.2}},{f(lp+.3)});')
    tl(f'tl.set("#bon",{{opacity:0}},{f(lp+.3)}); tl.set("#boff",{{opacity:1}},{f(lp+.3)}); tl.to("#tglow",{{opacity:0,duration:.3}},{f(lp+.3)}); tl.to("#warm",{{opacity:0,duration:.3}},{f(lp+.3)}); tl.to("#dim",{{opacity:.14,duration:.3}},{f(lp+.3)});')
    trunk(RDOWN, DUR - .55, .3, "power2.inOut"); look(6, DUR - .55, 11); blook(-12, DUR - .45, 6); mlook(4, DUR - .45, 4)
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
    ch, bback, bfront = chowki_box()
    mithu = f'<g filter="url(#f3d)"><g transform="translate({MI[0]},{MI[1]}) scale({MS})"><g id="mbob"><g id="mbody">{MITHU}</g></g></g></g>'
    golu = (f'<g id="pgolu" transform="translate({GX},{GY}) scale({GS})"><g id="rgolu"><g id="lean"><g id="gsq"><g id="gwrap" filter="url(#f3d)">{GOLU}</g></g></g></g></g>')
    bunny = f'<g id="pbunny" transform="translate({BUN[0]},{BUN[1]}) scale({BS})"><g id="dbunny"><g id="rbunny"><g filter="url(#f3d)">{BUNNY}</g></g></g></g>'
    bshadow = f'<ellipse cx="{BUN[0]}" cy="{BUN[1]+6}" rx="70" ry="12" fill="#5a2a20" opacity=".25"/>'
    zoomS = ('<g id="zoomS" opacity="0">' + "".join(f'<path d="M{BUN[0]+60},{BUN[1]-120+i*34} L{BUN[0]-120},{BUN[1]-140+i*30}" stroke="#ffffff" stroke-width="12" stroke-linecap="round" opacity="{.9-i*.2:.1f}"/>' for i in range(3)) + '</g>')
    orns = "".join(f'<g id="o{k}" class="orn" transform="{tfr(*ORN[k], 0, 1)}"><path d="M0,-40 V-80" stroke="#2f5a30" stroke-width="3" opacity="0"/><g filter="url(#f3d)">{ornament(k)}</g></g>' for k in range(9))
    starT = f'<g id="starT" opacity="0"><g transform="translate({STAR[0]},{STAR[1]})"><g id="starRot">{star_svg()}</g></g></g>'
    starF = f'<g id="starF" opacity="0" transform="{tfr(*STAR, 0, 1)}">{star_svg()}</g>'
    tins = f'<g id="tins" opacity="0" transform="{tfr(*HAT, 0, 1)}">{tinsel_svg()}</g>'
    tglow = f'<ellipse id="tglow" cx="{TC}" cy="1120" rx="420" ry="520" fill="url(#gGlowT)" opacity="0"/>'
    svg = f'''<svg id="world" viewBox="0 0 1080 1920" width="1080" height="1920" xmlns="http://www.w3.org/2000/svg">
<defs>{defs}<filter id="fblurB" x="-5%" y="-5%" width="110%" height="110%"><feGaussianBlur stdDeviation="2.2"/></filter></defs>
<g>
{room()}
<rect id="dim" width="1080" height="1920" fill="#1c2a6a" opacity=".14"/>
{shelf()}
{mithu}
{tglow}
{tree()}
{lights()}
{orns}
{starT}
{golu}
{ch}{bback}{bfront}
{bshadow}
{bunny}
{zoomS}
<rect id="warm" width="1080" height="1920" fill="#ffb86b" opacity="0" style="mix-blend-mode:screen"/>
{sparkle("sp0", *HAT, .8)}{sparkle("sp1", *ORN[6], .7)}{sparkle("sp2", *ORN[7], .7)}{sparkle("sp3", *ORN[8], .7)}{sparkle("sp4", *STAR, 1.0)}{sparkle("sp5", 300, 900, .9)}{sparkle("sp6", 860, 1000, .9)}
{starF}{tins}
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
.word{position:absolute;left:60px;width:860px;top:470px;text-align:center;line-height:1.08;white-space:nowrap}
.word .card{display:inline-block;background:rgba(255,246,232,.92);border-radius:48px;padding:8px 36px 14px}
.word .hi{font-size:104px;font-weight:800;-webkit-text-stroke:16px #fff;paint-order:stroke fill;text-shadow:0 10px 0 rgba(20,20,60,.22)}
.word .en{font-size:68px;font-weight:800;-webkit-text-stroke:14px #fff;paint-order:stroke fill;margin-top:4px;text-shadow:0 8px 0 rgba(20,20,60,.22)}
.num .hi{font-size:96px}.num .en{font-size:62px}
.badge{position:absolute;top:296px;left:60px;padding:10px 24px;border-radius:40px;background:rgba(255,255,255,.94);color:#6a1fc2;font-size:34px;font-weight:800;box-shadow:0 6px 0 rgba(20,20,60,.2)}
.row{position:absolute;top:378px;left:60px;width:840px;display:flex;justify-content:space-between}
.slot{position:relative;width:76px;height:76px}
.dash{position:absolute;inset:4px;border-radius:50%;border:5px dashed rgba(255,255,255,.95);background:rgba(255,255,255,.25)}
.dot{position:absolute;inset:0;border-radius:50%;color:#fff;font-size:44px;font-weight:800;line-height:80px;text-align:center;border:5px solid #fff;box-shadow:0 5px 0 rgba(20,20,60,.22);display:flex;align-items:center;justify-content:center}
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
