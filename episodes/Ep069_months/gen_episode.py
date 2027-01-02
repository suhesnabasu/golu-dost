"""Golu & Dost Ep 69 — गोलू सीखो #6: 12 महीनों के नाम | Months of the Year (Sat 2 Jan 2027, 11:00 IST).
Set: Golu's hut VERANDAH (Ep64 set idea) re-lit for a SUNNY WINTER MORNING: blue sky, cream wall, tiled eave, warm window + Mithu's
shelf LEFT, the Ep64 marigold garland draped between the pillar tops, blue door RIGHT (behind Bunny's पीढ़ा), potted tulsi.
NEW prop: big spiral WALL CALENDAR (HTML pages, 3-D flip over the top edge): cover "नया साल! / New Year!" (+ small 2027 tag),
intro page "12 महीने", then 12 month pages (colour band, icon, Hindi big, English lit on the kids' word, 12 progress dots).
Frame 1: Golu looks up at the new calendar, card "नया कैलेंडर!". Bunny zooms in, her wind riffles the calendar, the paper cover
flutters onto Mithu = hat #62. Pairs Hindi→English with a page flip per Hindi word. Bunny asks, waits for two nods, names the
last three. Payoff confetti. Recap = 4×3 grid of month pills (Hindi takes re-used). Bye, reset to frame 1.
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
    rg("gSunM", [(0, "#fffbe6"), (.5, "#ffe066"), (1, "#ffc21a")], "40%", "38%", "65%"),
    rg("gGlowS", [(0, "#fff7cc"), (.45, "#fff7cc88"), (1, "#fff7cc00")], "50%", "50%", "50%"),
    rg("gPlant", [(0, "#9be08a"), (.6, "#4fb05a"), (1, "#2c7a3a")], "40%", "30%", "80%"),
    rg("gHillM", [(0, "#a8ec86"), (1, "#5cc24a")], "40%", "20%", "80%"),
    rg("gBrass", [(0, "#fff4b0"), (.5, "#f4c542"), (1, "#b07a10")], "35%", "30%", "75%"),
    rg("gMari", [(0, "#ffe27a"), (.55, "#ffa51c"), (1, "#e8740c")], "38%", "30%", "75%"),
    rg("gMari2", [(0, "#fff0a0"), (.55, "#ffd21c"), (1, "#e0a00c")], "38%", "30%", "75%"),
    lg("gSole", [(0, "#fff6e6"), (1, "#f1dcbc")]),
    lg("gGoldB", [(0, "#fff1a0"), (.5, "#f4c542"), (1, "#c98a10")], 1, 1),
    lg("gSkyM", [(0, "#5cb8f5"), (.6, "#a8dcff"), (1, "#e6f7ff")]),
    lg("gWallV", [(0, "#fff6e4"), (1, "#f7dfba")]),
    lg("gTile", [(0, "#ef7a5a"), (1, "#b8442f")]),
    lg("gPillar", [(0, "#a8693a"), (.45, "#e0a868"), (1, "#8a5228")], 1, 0),
    lg("gDoor", [(0, "#4aa8d8"), (1, "#2a7ab0")]),
    lg("gFloorV", [(0, "#f6e2bf"), (1, "#e6c696")]),
    lg("gYard", [(0, "#dccb9e"), (1, "#c8ae7e")]),
    lg("gWood", [(0, "#d99a5b"), (1, "#a8693a")]),
    lg("gPot", [(0, "#c98a5e"), (1, "#8a5a36")]),
    lg("gWin", [(0, "#d6f1ff"), (1, "#9fd8f7")]),
    lg("gPaper", [(0, "#fffdf4"), (1, "#f3e8cc")]),
])

# ---------------- layout ----------------
GX, GY, GS = 540, 1790, .8           # Golu on the verandah floor, centre
BUN = (880, 1665); BS = .58          # Bunny's पीढ़ा (right)
MI = (150, 1080); MS = .68           # Mithu on the wall shelf (left)
CALX, CALY, CALW, CALH = 350, 852, 380, 360   # calendar page box (HTML, screen px)
def mhat_world(): return (MI[0] + MS * 12, MI[1] + MS * -246)

def cloud(id_, x, y, s):
    return (f'<g transform="translate({x},{y}) scale({s})"><g id="{id_}">' +
            "".join(f'<ellipse cx="{dx}" cy="{dy}" rx="{r*1.2}" ry="{r}" fill="url(#gCloud)"/>' for dx, dy, r in
                    [(-70, 10, 48), (0, -16, 64), (72, 10, 50), (0, 22, 52)]) + '</g></g>')

def garland():
    """the Ep64 marigold garland, draped between the pillar tops ABOVE the calendar"""
    out = ""; n = 22
    for k in range(n + 1):
        u = k / n; x = 330 + 410 * u; y = 814 + 18 * math.sin(math.pi * u)
        out += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="13" fill="url(#{"gMari" if k % 2 else "gMari2"})"/>'
    out += '<g transform="translate(310,826)"><ellipse cx="0" cy="22" rx="13" ry="20" fill="#e0303f"/><ellipse cx="0" cy="2" rx="11" ry="9" fill="url(#gBrass)"/></g>'
    return out

def verandah():
    rays = "".join(f'<path d="M0,-96 L10,-122 L-10,-122Z" fill="#fff0a0" transform="rotate({a})"/>' for a in range(0, 360, 30))
    sun = (f'<g transform="translate(900,560) scale(.5)"><circle r="240" fill="url(#gGlowS)"/><g id="sunr">{rays}</g><circle r="86" fill="url(#gSunM)"/>'
           '<ellipse cx="-24" cy="-10" rx="8" ry="11" fill="#9a5a10"/><ellipse cx="24" cy="-10" rx="8" ry="11" fill="#9a5a10"/>'
           '<path d="M-20,20 q20,18 40,0" stroke="#9a5a10" stroke-width="7" fill="none" stroke-linecap="round"/>'
           '<ellipse cx="-46" cy="14" rx="12" ry="7" fill="#ff9a7a" opacity=".6"/><ellipse cx="46" cy="14" rx="12" ry="7" fill="#ff9a7a" opacity=".6"/></g>')
    s = f'<rect y="-10" width="1100" height="800" fill="url(#gSkyM)"/>{sun}{cloud("cl0", 330, 600, .5)}{cloud("cl1", 700, 470, .38)}'
    s += '<g filter="url(#fblurH)"><ellipse cx="200" cy="760" rx="420" ry="120" fill="url(#gHillM)"/><ellipse cx="900" cy="750" rx="380" ry="110" fill="url(#gHillM)"/></g>'
    s += '<rect x="-10" y="760" width="1100" height="890" fill="url(#gWallV)"/>'
    s += "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="#f0cf9e" opacity=".5"/>' for x, y in [(90, 1160), (290, 980), (800, 940), (990, 1010), (60, 1320), (990, 1240), (170, 1580)])
    s += '<rect x="-10" y="700" width="1100" height="92" fill="url(#gTile)"/>'
    s += "".join(f'<path d="M{x},700 q30,30 60,0" stroke="#a83a26" stroke-width="5" fill="none"/>' for x in range(-10, 1100, 60))
    s += '<rect x="-10" y="782" width="1100" height="26" rx="6" fill="#9a5a30"/><rect x="-10" y="786" width="1100" height="6" fill="#c98a4e"/>'
    # window (left, morning light) + Mithu's shelf
    s += ('<rect x="40" y="880" width="200" height="170" rx="16" fill="#8a5a30"/><rect x="52" y="892" width="176" height="146" rx="12" fill="url(#gWin)"/>'
          '<path d="M70,1020 L120,910 M110,1024 L150,936" stroke="#ffffff" stroke-width="8" stroke-linecap="round" opacity=".5"/>'
          '<path d="M140,892 V1038 M52,965 H228" stroke="#8a5a30" stroke-width="8"/>'
          '<rect x="60" y="1080" width="190" height="20" rx="8" fill="url(#gWood)"/><path d="M80,1100 l20,30 M230,1100 l-20,30" stroke="#8a5a30" stroke-width="9" stroke-linecap="round"/>')
    # blue door (right, behind Bunny) with the nameplate over it
    s += ('<path d="M790,1640 V1240 Q790,1180 885,1172 Q980,1180 980,1240 V1640Z" fill="#8a5a30"/>'
          '<path d="M802,1640 V1244 Q802,1192 885,1184 Q968,1192 968,1244 V1640Z" fill="url(#gDoor)"/>'
          '<path d="M885,1188 V1640" stroke="#24689a" stroke-width="6"/><circle cx="868" cy="1460" r="8" fill="url(#gBrass)"/><circle cx="902" cy="1460" r="8" fill="url(#gBrass)"/>'
          '<g transform="translate(885,1120) scale(.62)"><rect x="-122" y="-34" width="244" height="68" rx="14" fill="#c98a4e"/><rect x="-114" y="-26" width="228" height="52" rx="10" fill="#e2a868"/>'
          '<text x="0" y="13" text-anchor="middle" font-family="Baloo2" font-weight="800" font-size="34" fill="#5a3210">गोलू और दोस्त</text></g>')
    # calendar nail (the calendar itself is HTML)
    s += f'<circle cx="540" cy="{CALY-34}" r="7" fill="#8a6a40"/><path d="M540,{CALY-34} L{CALX+40},{CALY-8} M540,{CALY-34} L{CALX+CALW-40},{CALY-8}" stroke="#6a4a2a" stroke-width="3"/>'
    # pillars
    for cx in (320, 750):
        s += (f'<rect x="{cx-24}" y="792" width="48" height="860" rx="10" fill="url(#gPillar)"/>'
              f'<rect x="{cx-34}" y="792" width="68" height="34" rx="8" fill="#8a5228"/><rect x="{cx-34}" y="1620" width="68" height="40" rx="8" fill="#8a5228"/>'
              f'<path d="M{cx-14},840 V1600" stroke="#f0c088" stroke-width="5" opacity=".5"/>')
    s += garland()
    # floor + step + yard
    s += ('<rect x="-10" y="1640" width="1100" height="110" fill="url(#gFloorV)"/><rect x="-10" y="1640" width="1100" height="10" fill="#e0c090"/>'
          '<rect x="-10" y="1744" width="1100" height="18" rx="6" fill="#cfa878"/><rect x="-10" y="1760" width="1100" height="170" fill="url(#gYard)"/>')
    s += "".join(f'<path d="M{x},{y} q4,-16 8,0 q4,-12 8,0" stroke="#7fa858" stroke-width="4" fill="none" stroke-linecap="round"/>' for x, y in [(60, 1840), (980, 1860), (420, 1900), (760, 1890)])
    s += ('<g transform="translate(200,1648)"><ellipse cx="0" cy="6" rx="34" ry="8" fill="#4a3a2a" opacity=".2"/><path d="M-26,-36 L26,-36 L19,4 L-19,4Z" fill="url(#gPot)"/>'
          '<rect x="-30" y="-44" width="60" height="12" rx="6" fill="#b07a52"/><g id="tulsi"><ellipse cx="0" cy="-78" rx="26" ry="34" fill="url(#gPlant)"/>'
          '<ellipse cx="-17" cy="-58" rx="15" ry="13" fill="url(#gPlant)"/><ellipse cx="17" cy="-60" rx="15" ry="13" fill="url(#gPlant)"/></g></g>')
    return s

def pidha(x, y, w=150):
    return (f'<g><ellipse cx="{x}" cy="{y+56}" rx="{w*.62:.0f}" ry="12" fill="#4a3a2a" opacity=".25"/>'
            f'<rect x="{x-w/2+14:.0f}" y="{y+8}" width="16" height="48" rx="6" fill="#8a5a30"/><rect x="{x+w/2-30:.0f}" y="{y+8}" width="16" height="48" rx="6" fill="#8a5a30"/>'
            f'<rect x="{x-w/2:.0f}" y="{y-6}" width="{w}" height="24" rx="10" fill="url(#gWood)"/><path d="M{x-w/2+14:.0f},{y+2} h{w-28}" stroke="#f0c088" stroke-width="4" opacity=".7"/></g>')

# ---------------- month icons (small glossy SVGs, viewBox -60..60) ----------------
def ico(k):
    W = '<ellipse cx="-16" cy="-22" rx="14" ry="7" fill="#fff" opacity=".5" transform="rotate(-20 -16 -22)"/>'
    if k == 0:   # kite पतंग
        return ('<path d="M0,-52 L38,0 L0,52 L-38,0Z" fill="#ff5a6a"/><path d="M0,-52 L38,0 L0,0Z" fill="#ff8a94"/><path d="M0,0 L0,52 L-38,0Z" fill="#e0404f"/>'
                '<path d="M0,-52 V52 M-38,0 H38" stroke="#fff3c0" stroke-width="3"/><path d="M0,52 q12,14 0,24 q-12,10 4,20" stroke="#8a5a30" stroke-width="3" fill="none"/>'
                '<path d="M-6,72 l-10,-6 l0,12z M6,84 l10,-6 l0,12z" fill="#ffd23f"/>')
    if k == 1:   # yellow mustard flower
        pet = "".join(f'<ellipse cx="0" cy="-24" rx="13" ry="22" fill="#ffd21c" transform="rotate({a})"/>' for a in range(0, 360, 72))
        return f'<path d="M0,20 q-4,24 0,40" stroke="#3f9a3a" stroke-width="7" fill="none"/><ellipse cx="-16" cy="44" rx="14" ry="6" fill="#4fb84a" transform="rotate(-30 -16 44)"/>{pet}<circle r="13" fill="#ff9a1c"/>'
    if k == 2:   # butterfly
        return ('<ellipse cx="-24" cy="-16" rx="24" ry="28" fill="#b06bff" transform="rotate(-20 -24 -16)"/><ellipse cx="24" cy="-16" rx="24" ry="28" fill="#b06bff" transform="rotate(20 24 -16)"/>'
                '<ellipse cx="-20" cy="22" rx="16" ry="18" fill="#ff7eb6"/><ellipse cx="20" cy="22" rx="16" ry="18" fill="#ff7eb6"/>'
                '<circle cx="-26" cy="-18" r="7" fill="#fff3c0"/><circle cx="26" cy="-18" r="7" fill="#fff3c0"/>'
                '<ellipse cx="0" cy="4" rx="6" ry="30" fill="#5a3a7a"/><path d="M-2,-24 q-8,-16 -16,-20 M2,-24 q8,-16 16,-20" stroke="#5a3a7a" stroke-width="3" fill="none"/>')
    if k == 3:   # ice-lolly
        return ('<rect x="-6" y="20" width="12" height="40" rx="5" fill="#e0b070"/><rect x="-26" y="-50" width="52" height="78" rx="24" fill="#ff8ab0"/>'
                '<path d="M-26,-6 H26 V10 H-26Z" fill="#ffd23f"/><path d="M-26,10 H26 V24 Q26,28 22,28 H-22 Q-26,28 -26,24Z" fill="#7ad3ff"/>' + W)
    if k == 4:   # sun
        rays = "".join(f'<path d="M0,-34 L9,-52 L-9,-52Z" fill="#ffb21c" transform="rotate({a})"/>' for a in range(0, 360, 45))
        return (f'{rays}<circle r="32" fill="#ffd23f"/><circle cx="-10" cy="-6" r="4" fill="#8a5a10"/><circle cx="10" cy="-6" r="4" fill="#8a5a10"/>'
                '<path d="M-10,8 q10,10 20,0" stroke="#8a5a10" stroke-width="4" fill="none" stroke-linecap="round"/>')
    if k == 5:   # mango
        return ('<path d="M0,-44 C34,-44 46,-6 38,22 C30,48 -10,56 -30,36 C-48,18 -40,-44 0,-44Z" fill="#ffb21c"/>'
                '<path d="M20,-30 C36,-14 40,10 30,30" stroke="#ff7a1c" stroke-width="10" fill="none" opacity=".5"/>'
                '<path d="M0,-44 q4,-10 10,-14" stroke="#6a4a20" stroke-width="5" fill="none"/><ellipse cx="22" cy="-58" rx="18" ry="8" fill="#4fb84a" transform="rotate(-20 22 -58)"/>' + W)
    if k == 6:   # rain cloud
        drops = "".join(f'<path d="M{x},{y} q-7,12 0,16 q7,-4 0,-16Z" fill="#4da6ff"/>' for x, y in ((-22, 24), (0, 34), (22, 24)))
        return ('<ellipse cx="-20" cy="-4" rx="26" ry="22" fill="#e8f2ff"/><ellipse cx="8" cy="-18" rx="30" ry="26" fill="#f4f9ff"/><ellipse cx="30" cy="0" rx="22" ry="18" fill="#dfeaf8"/>'
                '<rect x="-40" y="-4" width="86" height="22" rx="11" fill="#e8f2ff"/>' + drops)
    if k == 7:   # paper boat
        return ('<path d="M-50,8 L50,8 L34,34 L-34,34Z" fill="#f4f0e4"/><path d="M-50,8 L50,8 L34,34 L-34,34Z" fill="#ffffff" opacity=".0"/>'
                '<path d="M-24,8 L0,-44 L24,8Z" fill="#ffe9a0"/><path d="M0,-44 L24,8 L8,8Z" fill="#f4d070"/>'
                '<path d="M-58,44 q14,-10 29,0 q14,10 29,0 q14,-10 29,0 q14,10 29,0" stroke="#4da6ff" stroke-width="7" fill="none" stroke-linecap="round"/>')
    if k == 8:   # rainbow
        return "".join(f'<path d="M-50,30 A50,50 0 0 1 50,30" transform="translate(0,{0}) scale({1 - .17*i})" stroke="{c}" stroke-width="9" fill="none"/>'
                       for i, c in enumerate(["#ff3b4e", "#ff9a3c", "#ffc51c", "#2fcf5a", "#2f8cff"])) + \
               '<ellipse cx="-44" cy="34" rx="16" ry="10" fill="#fff"/><ellipse cx="44" cy="34" rx="16" ry="10" fill="#fff"/>'
    if k == 9:   # autumn leaf
        return ('<path d="M0,-50 C30,-40 46,-6 30,24 C18,44 -4,48 -14,40 C-40,20 -38,-24 0,-50Z" fill="#ff8a2a"/>'
                '<path d="M-14,40 L14,-34 M4,-6 l14,-6 M-2,10 l-14,-4 M8,-20 l-12,-4" stroke="#c0501a" stroke-width="4" fill="none" stroke-linecap="round"/>'
                '<path d="M-14,40 q-6,10 -12,14" stroke="#8a4a1a" stroke-width="4" fill="none"/>' + W)
    if k == 10:  # scarf (orange, like Golu's)
        return ('<path d="M-44,-24 Q0,-4 44,-24 L44,-6 Q0,14 -44,-6Z" fill="#ff8a1a"/><path d="M14,-8 L26,50 L8,52 L0,0Z" fill="#ff7a0a"/>'
                '<path d="M10,52 l-2,10 M16,52 l0,10 M22,51 l2,10" stroke="#ff9a2a" stroke-width="4" stroke-linecap="round"/>'
                '<path d="M-40,-16 Q0,2 40,-16" stroke="#ffd24a" stroke-width="4" fill="none"/><circle cx="10" cy="-6" r="9" fill="#ffd24a"/>')
    # star
    pts = " ".join(f"{(44 if i % 2 == 0 else 19)*math.sin(math.pi*i/5):.1f},{-(44 if i % 2 == 0 else 19)*math.cos(math.pi*i/5):.1f}" for i in range(10))
    return f'<polygon points="{pts}" fill="#ffd23f" stroke="#f0a010" stroke-width="3" stroke-linejoin="round"/><circle cx="-8" cy="-4" r="3.5" fill="#8a5a10"/><circle cx="8" cy="-4" r="3.5" fill="#8a5a10"/><path d="M-6,6 q6,6 12,0" stroke="#8a5a10" stroke-width="3" fill="none"/>'

def ico_svg(k, size):
    return f'<svg viewBox="-62 -62 124 124" width="{size}" height="{size}">{ico(k)}</svg>'

HI = ["जनवरी", "फ़रवरी", "मार्च", "अप्रैल", "मई", "जून", "जुलाई", "अगस्त", "सितंबर", "अक्टूबर", "नवंबर", "दिसंबर"]
EN = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
COL = ["#d62839", "#a86a00", "#7b3fd6", "#c8336e", "#c25e00", "#b35a00", "#1f66c8", "#0b7a72", "#c0321f", "#b04e10", "#c44d00", "#4a4cc0"]

def calendar():
    """HTML wall calendar: pages stacked, top page first in the DOM order reversed via z-index"""
    rings = "".join(f'<span class="ring" style="left:{30 + k*44}px"></span>' for k in range(8))
    pages = []
    # cover
    pages.append('<div class="pg cover" id="pgC"><div class="cv1">नया साल!</div><div class="cv2">New Year!</div>'
                 f'<div class="cvs">{ico_svg(11, 96)}</div><div class="yr">2027</div></div>')
    pages.append('<div class="pg intro" id="pgI"><div class="band" style="background:#6a1fc2">2027</div><div class="i12">12</div>'
                 '<div class="ihi">महीने</div><div class="ien">months</div></div>')
    for k in range(12):
        dots = "".join(f'<i class="{"on" if j <= k else ""}" style="{"background:" + COL[j] if j <= k else ""}"></i>' for j in range(12))
        pages.append(f'<div class="pg" id="pg{k}"><div class="band" style="background:{COL[k]}">{k+1}</div><div class="ic">{ico_svg(k, 114)}</div>'
                     f'<div class="mhi" style="color:{COL[k]}">{HI[k]}</div><div class="men" id="men{k}">{EN[k]}</div><div class="dots">{dots}</div></div>')
    n = len(pages)
    html = "".join(p.replace('class="pg', f'style="z-index:{n - i}" class="pg', 1) for i, p in enumerate(pages))
    return f'<div id="cal"><div id="calsw"><div class="bind">{rings}</div><div class="stack" data-layout-allow-overlap>{html}</div></div></div>'

def grid():
    return '<div id="grid">' + "".join(
        f'<div class="gp" id="gp{k}" style="border-color:{COL[k]}"><div class="gi">{ico_svg(k, 54)}</div><div class="gh" style="color:{COL[k]}">{HI[k]}</div>'
        f'<div class="ge" id="ge{k}">{EN[k]}</div></div>' for k in range(12)) + '</div>'

WORDS = [
    ("wHook", ["नया कैलेंडर!"], ["New calendar!"], "#6a1fc2"),
    ("w12", ["1 साल = 12 महीने"], ["12 months in a year"], "#6a1fc2"),
    ("wTurn", ["मेरी बारी?"], ["My turn?"], "#00838f"),
    ("wWell", ["शाबाश! 12 महीने!"], ["Well done! 12 months!"], "#c2185b"),
    ("wAgain", ["चलो फिर से!"], ["Let's say them again!"], "#2e7d32"),
    ("wBye", ["कल फिर मिलेंगे!"], ["See you tomorrow!"], "#6a1fc2"),
]
def overlays():
    w = '<div class="badge">गोलू सीखो #6 · Learn with Golu</div>'
    for i, his, ens, hc in WORDS:
        w += (f'<div class="word" id="{i}"><div class="card">' + "".join(f'<div class="hi" style="color:{hc}">{h}</div>' for h in his)
              + "".join(f'<div class="en" style="color:#1565c0">{e}</div>' for e in ens) + '</div></div>')
    return w + grid()

# Mithu's hat #62 = the calendar's paper COVER folded into a paper hat (cream, red band, tiny "2027")
def paperhat(s=1.0):
    return (f'<g transform="scale({s})"><path d="M-46,0 L0,-66 L46,0Z" fill="url(#gPaper)"/><path d="M0,-66 L46,0 L18,0Z" fill="#efe2c0"/>'
            '<rect x="-52" y="-10" width="104" height="18" rx="6" fill="#ffd0d6"/>'
            '<text x="0" y="5" text-anchor="middle" font-family="Baloo2" font-weight="800" font-size="15" fill="#7a1020">2027</text>'
            '<path d="M-26,-14 L-6,-46" stroke="#fff" stroke-width="5" opacity=".6" stroke-linecap="round"/></g>')
HATG = f'<g id="m-hat"><g transform="translate(12,-246) rotate(-10)"><g id="m-hats" transform="scale(1)">{paperhat(1.5)}</g></g></g>'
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

def confetti():
    rnd = random.Random(69); out = ""
    cols = ["#ff6fa0", "#ffd23f", "#4fb4f2", "#5ccf6a", "#ff8a3c", "#b48cf0"]
    for k in range(30):
        x = rnd.uniform(60, 1000); y0 = rnd.uniform(560, 860); r = rnd.uniform(0, 360)
        out += f'<g transform="translate({x:.0f},{y0:.0f})"><rect class="cf" data-k="{k}" x="-9" y="-5" width="18" height="10" rx="2" fill="{cols[k%6]}" transform="rotate({r:.0f})"/></g>'
    return f'<g id="conf" opacity="0">{out}</g>'

def speedlines():
    return '<g id="spd" opacity="0">' + "".join(f'<path d="M{x},{y} h{w}" stroke="#ffffff" stroke-width="8" stroke-linecap="round" opacity=".85"/>'
                                                for x, y, w in ((960, 1560, 110), (990, 1610, 80), (950, 1660, 120))) + '</g>'

def flip_page(sel, t, d=.34):
    """page flips UP over the top edge (wall calendar), then vanishes"""
    tl(f'tl.fromTo("{sel}",{{rotationX:0}},{{rotationX:-105,transformOrigin:"50% 0%",duration:{d},ease:"power2.in",immediateRender:false}},{f(t)});')
    tl(f'tl.set("{sel}",{{opacity:0}},{f(t + d)});')

def build():
    tl('gsap.set(".word",{opacity:0,scale:.3}); gsap.set(".spk",{opacity:0}); gsap.set(".men",{opacity:.3}); gsap.set("#grid",{opacity:0}); gsap.set(".gp",{opacity:0,scale:.4}); gsap.set(".ge",{opacity:.3});')
    tl('gsap.set("#g-trunk",{svgOrigin:"0 -352",rotation:-46}); gsap.set("#g-ear",{svgOrigin:"-90 -380"}); gsap.set("#g-ear2",{svgOrigin:"90 -380"});')
    tl('gsap.set("#b-earL",{svgOrigin:"-40 -300"}); gsap.set("#b-earR",{svgOrigin:"44 -300"}); gsap.set("#m-hat",{opacity:0}); gsap.set("#hatfly",{opacity:0});')
    tl('gsap.set(".stack",{perspective:1400});')
    nb = int(DUR / BEAT)
    tl(f'tl.to("#g-body",{{scaleY:.955,scaleX:1.022,svgOrigin:"0 0",duration:{BEAT/2},yoyo:true,repeat:{nb*2-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#g-head",{{y:4,rotation:1,svgOrigin:"0 -240",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.1);')
    tl(f'tl.to("#m-wing",{{rotation:-6,svgOrigin:"-24 -140",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#mbob",{{y:-8,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.2);')
    tl(f'tl.to("#b-head",{{rotation:3,svgOrigin:"0 -150",duration:{BEAT},yoyo:true,repeat:{nb-3},ease:"sine.inOut"}},0.15);')
    tl(f'tl.fromTo("#cl0",{{x:0}},{{x:50,duration:{DUR},ease:"none"}},0); tl.fromTo("#cl1",{{x:0}},{{x:-30,duration:{DUR},ease:"none"}},0);')
    tl(f'tl.to("#sunr",{{rotation:45,svgOrigin:"0 0",duration:{DUR},ease:"none"}},0);')
    tl(f'tl.fromTo("#tulsi",{{rotation:-3}},{{rotation:3,svgOrigin:"0 -44",duration:1.6,yoyo:true,repeat:{int(DUR/1.6)},ease:"sine.inOut"}},0);')
    tl(f'tl.fromTo("#calsw",{{rotation:-.6}},{{rotation:.6,transformOrigin:"50% -40px",duration:2.0,yoyo:true,repeat:{int(DUR/2.0)},ease:"sine.inOut"}},0);')

    # ===== HOOK: frame 1 = Golu looks up at the new calendar (cover), card up; Bunny ZOOMS in from the right
    tl('gsap.set("#wHook",{opacity:1,scale:1}); gsap.set("#gwrap .pup",{x:0,y:-16}); gsap.set("#bzip",{x:420});')
    tl('gsap.set("#g-armL",{rotation:95,svgOrigin:"-128 -226"});')
    z0 = T["zoom"]
    tl(f'tl.to("#bzip",{{x:-40,duration:.32,ease:"power3.out"}},{f(z0)}); tl.to("#bzip",{{x:0,duration:.25,ease:"back.out(2)"}},{f(z0+.32)});')
    tl(f'tl.set("#spd",{{opacity:1}},{f(z0)}); tl.fromTo("#spd",{{x:-120}},{{x:60,duration:.4,ease:"power2.out",immediateRender:false}},{f(z0)}); tl.set("#spd",{{opacity:0}},{f(z0+.42)});')
    tl(f'tl.fromTo("#bsq",{{scaleX:1,scaleY:1}},{{scaleX:1.12,scaleY:.9,svgOrigin:"0 0",duration:.1,yoyo:true,repeat:1,immediateRender:false}},{f(z0+.3)});')
    blook(-12, z0 + .3, -8); bhappy(CUE["b0"], END("b0")); barm("L", 110, CUE["b0"], .16); barm("L", 0, END("b0") + .1, .25, "power2.inOut")
    # riffle: the wind shakes the pages, then the cover flutters off onto Mithu
    rf = T["riffle"]
    for j, a in enumerate((-22, 10, -28, 6, 0)):
        tl(f'tl.to("#pgC",{{rotationX:{a},transformOrigin:"50% 0%",duration:.08,ease:"sine.inOut"}},{f(rf + .08*j)});')
        tl(f'tl.to("#pgI",{{rotationX:{a*.5:.0f},transformOrigin:"50% 0%",duration:.08,ease:"sine.inOut"}},{f(rf + .04 + .08*j)});')
    hf = T["hatfly"]
    tl(f'tl.to("#pgC",{{rotationX:-100,opacity:0,transformOrigin:"50% 0%",duration:.22,ease:"power2.in"}},{f(hf - .2)});')
    hw = mhat_world()
    fly("#hatfly", hf, (540, CALY + 60), hw, -30, -10, 1.6, MS * 1.5, d=.7, lift=120, mid=(330, CALY - 60))
    tl(f'tl.set("#m-hat",{{opacity:1}},{f(hf + .7)}); tl.fromTo("#m-all",{{scaleY:1}},{{scaleY:.88,svgOrigin:"0 0",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(hf+.7)});')
    sparkle_at(0, hf + .7)
    look(-10, rf, -16); look(-13, hf + .2, -10); look(-13, hf + .6, -6)
    word_out("wHook", hf + .2)
    mtalk("m1", True); mlook(3, CUE["m1"], -4)
    tl(f'tl.to("#m-wing",{{rotation:-30,svgOrigin:"-24 -140",duration:.12,yoyo:true,repeat:3}},{f(CUE["m1"])});')
    # Golu giggles at Mithu's new hat (happy eyes), then trunk back up to the calendar
    m1 = CUE["m1"]
    happy(m1 + .2, END("m1") - .1); g_hop(m1 + .2, 18); ears(m1 + .2, 12, .2); ears(END("m1"), 0, .3)
    look(0, END("m1"), -16); trunk(-50, END("m1"), .25); blook(-12, m1, -4)
    # g2: seven days... twelve months (arms open wide), the intro page "12" bounces
    g2 = CUE["g2"]
    card("w12", g2 + .2, END("k1") + .2)
    garm("L", 80, g2, .25); garm("R", -80, g2 + .06, .25); garm("L", 40, END("k1"), .3, "power2.inOut"); garm("R", 0, END("k1") + .06, .3, "power2.inOut")
    look(0, g2, 2); look(0, g2 + D["g2"] * .55, -16)
    bounce("#pgI .i12", g2 + D["g2"] * .6, 1.25); sparkle_at(1, g2 + D["g2"] * .6)
    happy(CUE["k1"], END("k1")); bhappy(CUE["k1"], END("k1"))

    # ===== 12 PAIRS: page flips on the Hindi word, English lights + page bounces on the kids' word
    prev = "#pgI"
    for k in range(12):
        h, e = f"h{k+1}", f"k{k+1}x"
        th = CUE[h]
        flip_page(prev, th - .12, .3)
        tl(f'tl.fromTo("#pg{k}",{{scale:.96}},{{scale:1,transformOrigin:"50% 0%",duration:.25,ease:"back.out(2.5)",immediateRender:false}},{f(th+.16)});')
        tl(f'tl.to("#men{k}",{{opacity:1,duration:.08}},{f(CUE[e])});')
        tl(f'tl.fromTo("#pg{k} .ic",{{scale:1}},{{scale:1.18,transformOrigin:"50% 50%",duration:.12,yoyo:true,repeat:1,immediateRender:false}},{f(CUE[e])});')
        tl(f'tl.fromTo("#men{k}",{{scale:1}},{{scale:1.15,transformOrigin:"50% 50%",duration:.12,yoyo:true,repeat:1,immediateRender:false}},{f(CUE[e])});')
        prev = f"#pg{k}"
        if k < 9:   # Golu names it: trunk points up, left arm beat (alternating ears)
            trunk(-56, th, .14); trunk(-44, th + .3, .2, "sine.inOut")
            garm("L", 100 if k % 2 == 0 else 78, th, .16); ears(th, 10 if k % 2 else -8, .2)
            look(0, th, -16); look(6, CUE[e], -6)
            if k % 3 == 2: happy(CUE[e] + .1, END(e)); g_hop(CUE[e] + .05, 14)
        else:       # Bunny names it with a hop
            b_hop(th, 34); bhappy(th, th + .5); blook(-12, th, -8); look(12, th, -6)
            barm("L", 100, th, .14); barm("L", 0, th + .45, .2, "power2.inOut")
        blook(-10 if k < 9 else -12, CUE[e], -6)
    garm("L", 30, END("k9x") + .1, .3, "power2.inOut")
    # m2 June! June! — it's hot, he fans himself with a wing
    mtalk("m2", True); mlook(4, CUE["m2"], -3)
    tl(f'tl.to("#m-wing",{{rotation:-38,svgOrigin:"-24 -140",duration:.1,yoyo:true,repeat:7}},{f(CUE["m2"])});')
    look(-13, CUE["m2"], -4); blook(-12, CUE["m2"], -4)
    # Bunny's patience: two foot taps, reach toward the calendar, STOP, paw up, asks, waits for two nods
    ft = T["taps"]
    for j in range(2):
        tl(f'tl.fromTo("#b-foot",{{rotation:0}},{{rotation:-14,svgOrigin:"10 -8",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(ft+j*.2)});')
    barm("L", 80, ft + .35, .2); barm("L", 30, ft + .62, .16, "power2.out")
    barm("R", -110, CUE["b1"], .25); blook(-12, CUE["b1"], -4)
    tl(f'tl.to("#b-armR",{{rotation:-122,svgOrigin:"60 -148",duration:.14,yoyo:true,repeat:3,ease:"sine.inOut"}},{f(CUE["b1"]+.3)});')
    card("wTurn", CUE["b1"], CUE["g3"] + .2); look(13, CUE["b1"], 2)
    g_nod(T["nod1"]); g_nod(T["nod2"]); happy(CUE["g3"], END("g3"))
    barm("R", 0, CUE["h10"] - .05, .2, "power2.inOut"); barm("L", 0, CUE["h10"] - .1, .2, "power2.inOut")
    # ===== PAYOFF: Golu laughs, confetti, Mithu's hat wobbles
    g4 = CUE["g4"]; tb = T["burst"]
    card("wWell", g4 + .1, END("g4") + .3)
    tl(f'tl.set("#conf",{{opacity:1}},{f(tb)}); tl.to("#conf",{{opacity:0,duration:.4}},{f(END("g4")+.4)});')
    rnd = random.Random(7)
    for kk in range(30):
        dy = rnd.uniform(600, 1000); dx = rnd.uniform(-60, 60); rr = rnd.uniform(-540, 540); dd = rnd.uniform(2.2, 3.0)
        tl(f'tl.fromTo(".cf[data-k=\\"{kk}\\"]",{{x:0,y:-260,rotation:0}},{{x:{dx:.0f},y:{dy:.0f},rotation:{rr:.0f},transformOrigin:"50% 50%",duration:{dd:.2f},ease:"power1.in",immediateRender:false}},{f(tb+rnd.uniform(0,.4))});')
    happy(g4, END("g4")); garm("L", 100, g4, .2); garm("R", -95, g4 + .06, .2); garm("L", 40, END("g4"), .3, "power2.inOut"); garm("R", 0, END("g4") + .05, .3, "power2.inOut")
    g_hop(g4 + .05, 30); look(12, g4, -4)
    bunny_cheer(g4 + .08, 1.2); b_hop(g4 + .1, 40); bhappy(g4, END("g4"))
    tl(f'tl.fromTo("#m-hats",{{rotation:0}},{{rotation:12,svgOrigin:"0 0",duration:.12,yoyo:true,repeat:5,immediateRender:false}},{f(tb+.2)});')
    tl(f'tl.to("#m-wing",{{rotation:-34,svgOrigin:"-24 -140",duration:.12,yoyo:true,repeat:5}},{f(tb+.1)});')
    # ===== RECAP: calendar fades, 4×3 grid pops one pill per Hindi take (Hindi + English lit together)
    r0 = CUE["r0"]
    card("wAgain", r0, CUE["r1"] + .1)
    tl(f'tl.to("#cal",{{opacity:0,y:-30,duration:.3,ease:"power2.in"}},{f(r0 + .2)});')
    tl(f'tl.set("#grid",{{opacity:1}},{f(CUE["r1"] - .1)});')
    trunk(-56, r0, .2); trunk(-44, r0 + .4, .2)
    for k in range(12):
        tr = CUE[f"r{k+1}"]
        tl(f'tl.fromTo("#gp{k}",{{opacity:0,scale:.4}},{{opacity:1,scale:1,duration:.22,ease:"back.out(2.4)",immediateRender:false}},{f(tr)});')
        tl(f'tl.to("#ge{k}",{{opacity:1,duration:.1}},{f(tr + .1)});')
        if k < 9:
            look(-10 + 10 * (k % 3), tr, -16); trunk(-52 if k % 2 else -46, tr, .12)
        else:
            b_hop(tr, 26); blook(-12, tr, -8); look(12, tr, -6)
    happy(END("r12"), END("r12") + .6); bhappy(END("r12"), END("r12") + .6); g_hop(END("r12"), 16)
    # ===== BYE
    by = CUE["x1"]
    tl(f'tl.to(".gp",{{opacity:0,scale:.6,duration:.14,ease:"power2.in"}},{f(by - .1)}); tl.set("#grid",{{opacity:0}},{f(by + .05)});')
    card("wBye", by + .08, DUR - .6)
    happy(by + .05, END("k5")); garm("L", 95, by + .1, .2)
    tl(f'tl.fromTo("#g-trunk",{{rotation:-46}},{{rotation:-14,svgOrigin:"0 -352",duration:.18,yoyo:true,repeat:5,immediateRender:false}},{f(by+.2)});')
    garm("L", 40, END("k5") - .1, .25, "power2.inOut")
    bhappy(CUE["k5"], END("k5")); barm("L", 95, CUE["k5"], .2); barm("L", 0, CUE["k5"] + .8, .25, "power2.inOut")
    # ===== LOOP RESET (calendar is invisible): all pages back, cover back, calendar returns; hat sparkles off; Bunny zips out right
    rs = by + .05
    tl(f'tl.set(".pg",{{rotationX:0,opacity:1,scale:1}},{f(rs)}); tl.set(".men",{{opacity:.3}},{f(rs)});')
    tl(f'tl.set(".gp",{{scale:.4}},{f(by + .5)}); tl.set(".ge",{{opacity:.3}},{f(by + .5)});')
    lp = DUR - .95
    tl(f'tl.fromTo("#cal",{{opacity:0,y:-30}},{{opacity:1,y:0,duration:.35,ease:"power2.out",immediateRender:false}},{f(by + .15)});')
    tl(f'tl.to("#cl0",{{x:0,duration:.4,ease:"sine.inOut"}},{f(DUR - .5)}); tl.to("#cl1",{{x:0,duration:.4,ease:"sine.inOut"}},{f(DUR - .5)});')
    tl(f'tl.to("#m-hats",{{attr:{{transform:"scale(0.2)"}},duration:.25,ease:"back.in(2)"}},{f(lp)}); tl.to("#m-hat",{{opacity:0,duration:.25}},{f(lp)});'); sparkle_at(0, lp)
    tl(f'tl.to("#bzip",{{x:420,duration:.3,ease:"power3.in"}},{f(DUR - .55)});')
    tl(f'tl.set("#spd",{{opacity:1}},{f(DUR-.5)}); tl.set("#spd",{{opacity:0}},{f(DUR-.2)});')
    tl(f'tl.to("#gwrap .pup",{{x:0,y:-16,duration:.2}},{f(DUR-.45)}); trunk_final=0;'.replace(" trunk_final=0;", ""))
    trunk(-46, DUR - .45, .2); garm("L", 95, DUR - .45, .2); garm("R", 0, DUR - .45, .2)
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
    build()
    mithu = f'<g filter="url(#f3d)"><g transform="translate({MI[0]},{MI[1]}) scale({MS})"><g id="mbob"><g id="mbody">{MITHU}</g></g></g></g>'
    golu = (f'<ellipse cx="{GX}" cy="{GY+8}" rx="150" ry="20" fill="#4a3a2a" opacity=".22"/>'
            f'<g id="pgolu" transform="translate({GX},{GY}) scale({GS})"><g id="rgolu"><g id="gsq"><g id="gwrap" filter="url(#f3d)">{GOLU}</g></g></g></g>')
    bunny = (f'<g id="bzip"><ellipse cx="{BUN[0]}" cy="{BUN[1]+8}" rx="70" ry="12" fill="#4a3a2a" opacity=".2"/>'
             f'<g id="pbunny" transform="translate({BUN[0]},{BUN[1]}) scale({BS})"><g id="rbunny"><g id="bsq"><g id="bsiti" transform="rotate(0)">'
             f'<g filter="url(#f3d)">{BUNNY}</g></g></g></g></g></g>')
    hatfly = f'<g id="hatfly" opacity="0">{paperhat(1.0)}</g>'
    spk = sparkle("sp0", *mhat_world(), .8) + sparkle("sp1", 540, CALY + 170, 1.2)
    back = f'''<svg id="world" viewBox="0 0 1080 1920" width="1080" height="1920" xmlns="http://www.w3.org/2000/svg">
<defs>{defs}<filter id="fblurH" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="5"/></filter></defs>
{verandah()}
{pidha(BUN[0], BUN[1] + 6, 160)}
</svg>'''
    front = f'''<svg id="front" viewBox="0 0 1080 1920" width="1080" height="1920" xmlns="http://www.w3.org/2000/svg">
{mithu}
{golu}
{bunny}
{speedlines()}
{hatfly}
{confetti()}
{spk}
</svg>'''
    css = """
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-latin-800-normal.woff2) format("woff2");font-weight:800}
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-devanagari-800-normal.woff2) format("woff2");font-weight:800;unicode-range:U+0900-097F,U+1CD0-1CF9,U+200C-200D,U+20A8,U+20B9,U+25CC,U+A830-A839,U+A8E0-A8FF}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#a8dcff}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Baloo2,sans-serif}
#cam{position:absolute;inset:0}
#punch{position:absolute;inset:0;transform-origin:50% 60%}
#world,#front{position:absolute;inset:0}
#ovl{position:absolute;inset:0}
#cal{position:absolute;left:%CALX%px;top:%CALY%px;width:%CALW%px;height:%CALH%px}
#calsw{position:absolute;inset:0}
.bind{position:absolute;left:0;top:-14px;width:100%;height:30px;background:linear-gradient(#7a4a2a,#5a3418);border-radius:10px;z-index:50;box-shadow:0 4px 0 rgba(0,0,0,.15)}
.ring{position:absolute;top:-12px;width:14px;height:30px;border:4px solid #c9c9d6;border-radius:8px;background:transparent}
.stack{position:absolute;left:0;top:10px;width:100%;height:100%}
.pg{position:absolute;inset:0;background:linear-gradient(#fffdf6,#f6ecd6);border-radius:0 0 22px 22px;box-shadow:0 10px 18px rgba(60,40,10,.22),inset 0 -6px 0 rgba(0,0,0,.05);text-align:center;overflow:hidden;backface-visibility:hidden}
.pg .band{height:44px;color:#fff;font-size:34px;font-weight:800;line-height:48px;text-shadow:0 2px 0 rgba(0,0,0,.25)}
.pg .ic{margin-top:4px;height:116px}
.pg .mhi{font-size:88px;font-weight:800;line-height:1.0;margin-top:-4px;-webkit-text-stroke:10px #fff;paint-order:stroke fill;text-shadow:0 6px 0 rgba(20,20,60,.15)}
.pg .men{font-size:50px;font-weight:800;line-height:1.05;color:#1565c0}
.pg .dots{position:absolute;left:0;right:0;bottom:12px;display:flex;justify-content:center;gap:6px}
.pg .dots i{display:block;width:16px;height:16px;border-radius:50%;background:#e6dcc4}
.cover{background:linear-gradient(160deg,#7b2ff7,#ff5fa2)}
.cover .cv1{margin-top:30px;font-size:92px;font-weight:800;color:#fff;-webkit-text-stroke:8px #5a1aa0;paint-order:stroke fill;line-height:1.05}
.cover .cv2{font-size:60px;font-weight:800;color:#fff3a0;line-height:1.05}
.cover .cvs{margin-top:8px}
.cover .yr{position:absolute;right:16px;bottom:12px;font-size:32px;font-weight:800;color:#fff;background:rgba(255,255,255,.2);border-radius:14px;padding:0 12px}
.intro .i12{font-size:150px;font-weight:800;color:#6a1fc2;line-height:1.0;margin-top:4px;-webkit-text-stroke:10px #fff;paint-order:stroke fill}
.intro .ihi{font-size:80px;font-weight:800;color:#d84315;line-height:1.0}
.intro .ien{font-size:52px;font-weight:800;color:#1565c0;line-height:1.1}
.word{position:absolute;left:120px;width:780px;top:384px;text-align:center;line-height:1.08;white-space:nowrap}
.word .card{display:inline-block;background:rgba(255,246,232,.94);border-radius:48px;padding:8px 36px 14px}
.word .hi{font-size:92px;font-weight:800;-webkit-text-stroke:16px #fff;paint-order:stroke fill;text-shadow:0 10px 0 rgba(20,20,60,.22)}
.word .en{font-size:58px;font-weight:800;-webkit-text-stroke:14px #fff;paint-order:stroke fill;margin-top:4px;text-shadow:0 8px 0 rgba(20,20,60,.22)}
.badge{position:absolute;top:296px;left:120px;padding:10px 24px;border-radius:40px;background:rgba(255,255,255,.94);color:#1565c0;font-size:34px;font-weight:800;box-shadow:0 6px 0 rgba(20,20,60,.2)}
#grid{position:absolute;left:62px;top:392px;width:956px;display:grid;grid-template-columns:repeat(4,227px);grid-auto-rows:148px;gap:12px 16px}
.gp{background:rgba(255,250,240,.97);border:8px solid;border-radius:30px;text-align:center;box-shadow:0 7px 0 rgba(20,20,60,.18);position:relative}
.gp .gi{position:absolute;right:2px;top:-22px}
.gp .gh{font-size:52px;font-weight:800;line-height:1.0;margin-top:26px}
.gp .ge{font-size:34px;font-weight:800;line-height:1.1;color:#1565c0}
""".replace("%CALX%", str(CALX)).replace("%CALY%", str(CALY)).replace("%CALW%", str(CALW)).replace("%CALH%", str(CALH))
    fit = """
function fitWords(){ document.querySelectorAll('.word .card > div.hi, .word .card > div.en, .pg .mhi, .pg .men, .gp .gh, .gp .ge').forEach(function(el){
  var lim = el.closest('.gp') ? (el.classList.contains('gh') ? 170 : 195) : (el.closest('.pg') ? 350 : 700);
  if(!el.dataset.fs) el.dataset.fs = parseFloat(getComputedStyle(el).fontSize);
  var fs = +el.dataset.fs; el.style.fontSize = fs + 'px'; el.style.display='inline-block';
  while (el.offsetWidth > lim && fs > 24) { fs -= 2; el.style.fontSize = fs + 'px'; }
  el.style.display='block'; }); }
fitWords(); if (document.fonts) document.fonts.ready.then(fitWords);"""
    js = "\n".join(J)
    return f'''<!doctype html><html lang="hi" data-resolution="portrait"><head><meta charset="UTF-8"/>
<script src="assets/gsap.min.js"></script><style>{css}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
  <audio id="song" class="clip" src="assets/song.mp3" data-start="0" data-duration="{DUR}" data-volume="1"></audio>
  <div id="stage" class="clip" data-start="0" data-duration="{DUR}" data-track-index="0"><div id="cam"><div id="punch">{back}{calendar()}{front}</div></div><div id="ovl">{overlays()}</div></div>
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
