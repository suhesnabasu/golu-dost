"""Golu & Dost Ep 56 (based on Ep 53/51 living room) — गोलू की कहानियाँ #15: धन्यवाद कहो 🧦 | Say Thank You.
Set: Golu's LIVING ROOM on a winter EVENING (night window with smiling moon + stars, toran, tree with fairy lights ON, Bunny's
crayon star on the low branch). Golu tugs the string of NANI's parcel → pink tissue puff pops onto Mithu (hat #49 "Paper hat!")
→ knitted blue socks rise into a showcase → "बस… मोज़े?" (disappointed) → Bunny: "थोड़ा उदास हो?" → "मेरी बारी? मैं देखूँ?"
→ waits for two nods → flips the sock: a knitted little ELEPHANT → thought bubble: Nani knitting with love → "धन्यवाद, नानी!"
→ cold breeze → socks on → "गरम-गरम!" → "धन्यवाद, बनी!" / "आपका स्वागत है!" → lesson → viewer question → loop.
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
# Nani's socks: the Ep20 sock rig recoloured sky-blue (gSock redefined below) + a tiny knitted elephant on each
k = '</g></g><g id="g-socks"'
SOCKMOTIF = "".join(f'<g transform="translate({x+48},-42) scale(.8)"><ellipse cx="-20" cy="0" rx="13" ry="15" fill="#c9d6ff"/><ellipse cx="20" cy="0" rx="13" ry="15" fill="#c9d6ff"/>'
                    f'<circle r="17" fill="#a6c0f7"/><path d="M4,8 q10,10 4,20" stroke="#a6c0f7" stroke-width="8" fill="none" stroke-linecap="round"/>'
                    f'<circle cx="-6" cy="-3" r="3" fill="#2b2f5e"/><circle cx="7" cy="-3" r="3" fill="#2b2f5e"/></g>' for x in (-114, 18))
i0 = GOLU.index('<g id="g-socksi">') + len('<g id="g-socksi">'); i1 = GOLU.index('</g></g>', i0)
GOLU = GOLU[:i1] + SOCKMOTIF + GOLU[i1:]
GOLU = GOLU.replace('<g id="g-socksi">', '<g id="g-socksi" transform="matrix(1.3,0,0,1.3,0,10)">', 1)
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
    rg("gSock", [(0, "#bfe6ff"), (.5, "#5fb4ef"), (1, "#2a78c0")], "36%", "28%", "80%"),
    rg("gCuff", [(0, "#fffaf2"), (1, "#f3e2c8")], "40%", "30%", "80%"),
    rg("gScarfT", [(0, "#ffb055"), (.55, "#ff8a1a"), (1, "#e8590c")], "40%", "30%", "80%"),
    rg("gWallR", [(0, "#ffd9a8"), (.6, "#f6c08a"), (1, "#d9915e")], "55%", "45%", "75%"),
    rg("gMoon", [(0, "#fffbe6"), (.6, "#ffe9a0"), (1, "#f5cf62")], "40%", "35%", "70%"),
    rg("gMoonH", [(0, "#ffe9a066"), (1, "#ffe9a000")], "50%", "50%", "50%"),
    rg("gPine1", [(0, "#8ef0a2"), (.45, "#5ed37a"), (1, "#2fa956")], "38%", "25%", "85%"),
    rg("gPine2", [(0, "#6fe08a"), (.5, "#2fa956"), (1, "#167a3e")], "38%", "25%", "85%"),
    rg("gPot", [(0, "#f6a27a"), (.5, "#d9653b"), (1, "#a8442a")], "35%", "25%", "85%"),
    rg("gCloth", [(0, "#ff7a8a"), (.55, "#e8455a"), (1, "#b52a40")], "35%", "25%", "85%"),
    rg("gGold", [(0, "#fff7cc"), (.4, "#ffd23f"), (.8, "#f5a623"), (1, "#c77a12")], "35%", "28%", "80%"),
    rg("gGlowT", [(0, "#ffd27a88"), (.5, "#ffd27a33"), (1, "#ffd27a00")], "50%", "50%", "50%"),
    rg("gMari", [(0, "#ffd36b"), (.6, "#ff9f1c"), (1, "#e07a00")], "40%", "35%", "70%"),
    rg("gMari2", [(0, "#fff0a0"), (.6, "#ffc300"), (1, "#e09a00")], "40%", "35%", "70%"),
    rg("gLeafM", [(0, "#8fe07a"), (1, "#2f9a3a")], "40%", "30%", "80%"),
    rg("gHalo", [(0, "#fff3c4"), (.4, "#ffe08a88"), (1, "#ffe08a00")], "50%", "50%", "50%"),
    rg("gLamp", [(0, "#ffe2a8aa"), (.5, "#ffc87a44"), (1, "#ffc87a00")], "50%", "50%", "50%"),
    rg("gShow", [(0, "#fffbe8ee"), (.6, "#fff1c0aa"), (1, "#ffe7a000")], "50%", "50%", "50%"),
    rg("gTis", [(0, "#ffffff"), (.45, "#ffd1e3"), (1, "#ff8fbb")], "35%", "28%", "80%"),
    rg("gYarn", [(0, "#bfe6ff"), (.5, "#5fb4ef"), (1, "#2a78c0")], "35%", "28%", "80%"),
    rg("gEle", [(0, "#d6e2ff"), (.55, "#a6c0f7"), (1, "#6688dd")], "38%", "30%", "80%"),
    rg("gHeart", [(0, "#ffc2d6"), (.5, "#ff6f9f"), (1, "#d9406f")], "35%", "28%", "80%"),
] + [rg(f"gB{i}", [(0, a), (.55, b), (1, c)], "34%", "28%", "80%") for i, (a, b, c) in enumerate(BCOL)] + [
    lg("gNight", [(0, "#1f2f7a"), (.6, "#3f5bb8"), (1, "#7a8fd8")]),
    lg("gKraft", [(0, "#d99a55"), (1, "#a86a32")]),
    lg("gKraftT", [(0, "#e8ad68"), (1, "#c2834a")]),
    lg("gFloor", [(0, "#d99060"), (1, "#b8743e")]),
    lg("gWood", [(0, "#e2a868"), (1, "#a8693a")]),
    lg("gSkirt", [(0, "#e8a06a"), (1, "#d0844e")]),
])

# ---------------- layout (world = screen) ----------------
GX, GY, GS = 245, 1600, .8
def tipw(r):
    a = math.radians(r); vx, vy = 70, 84
    return (GX + GS * (vx * math.cos(a) - vy * math.sin(a)), GY + GS * (-352 + vx * math.sin(a) + vy * math.cos(a)))
RREST = -12
TC = 662; POTB = 1612
ORN = [(512, 1388), (597, 1334), (560, 1240), (614, 1160), (704, 1122), (680, 1258), (790, 1386), (776, 1228), (712, 990)]
SHOW = [0, 1, 2, 3, 4, 5, 7, 8]
STAR = (TC, 792)
BUN = (860, 1640); BS = .52
MI = (100, 1000); MS = .7
HAT = (MI[0] + 14 * MS, MI[1] - 236 * MS)
BSTH = (ORN[6][0] + 6, ORN[6][1] + 2, 4, .8)
PX, PT = 412, 1436          # parcel centre x, top of the box (chowki under it)
PW, PH = 150, 112
TIS0 = (PX, PT - 4)          # tissue puff in the box (frame 1 / loop)
TIS_MID = (540, 880)         # flight up the RIGHT of Golu's head, then above it (never across his face)
SHOWC = (690, 1300)           # showcase centre (screen)
SOCK_BOX = (PX + 6, PT - 2, -8, .62)       # socks lying over the box rim
SOCK_LIFT = (PX + 40, PT - 60, -6, .8)
SOCK_PAW = (BUN[0] - 150 - 40, 1545, 0, .62)
SOCK_SHOW = (690, 1290, 0, 1.45)
SOCK_BUN = (BUN[0] - 40, 1560, 0, .55)
BUNZ = -150                  # Bunny's zip-hop (screen px)
SOCK_FEET = (GX, GY - 40, 0, .9)
_t = tipw(RREST); TIP0 = (_t[0], _t[1])
BOW = (PX, PT - 8)

def ornament(i, r=31):
    cap = (f'<rect x="{-r*.34:.1f}" y="{-r-9:.1f}" width="{r*.68:.1f}" height="12" rx="4" fill="url(#gGold)"/>'
           f'<path d="M-4,{-r-9} q4,-12 8,0" stroke="#e0a010" stroke-width="3" fill="none"/>')
    if i == 8:
        body = (f'<path d="M0,{-r} C{r*.75:.1f},{-r} {r*.7:.1f},{r*.2:.1f} {r*1.05:.1f},{r*.7:.1f} L{-r*1.05:.1f},{r*.7:.1f} C{-r*.7:.1f},{r*.2:.1f} {-r*.75:.1f},{-r} 0,{-r}Z" fill="url(#gB8)"/>'
                f'<circle cy="{r*.82:.1f}" r="8" fill="#c77a12"/>')
    else:
        body = (f'<circle r="{r}" fill="url(#gB{i})"/>'
                f'<ellipse cx="{-r*.36:.1f}" cy="{-r*.42:.1f}" rx="{r*.34:.1f}" ry="{r*.2:.1f}" fill="#fff" opacity=".8" transform="rotate(-30 {-r*.36:.1f} {-r*.42:.1f})"/>')
    return cap + body
def star_svg(s=1.0):
    pts = " ".join(f"{(52 if j % 2 == 0 else 22) * math.sin(math.pi * j / 5):.1f},{-(52 if j % 2 == 0 else 22) * math.cos(math.pi * j / 5):.1f}" for j in range(10))
    return (f'<g transform="scale({s})"><polygon points="{pts}" fill="url(#gGold)" stroke="#f5a623" stroke-width="7" stroke-linejoin="round"/>'
            '<ellipse cx="-14" cy="-20" rx="10" ry="6" fill="#fff" opacity=".75" transform="rotate(-30 -14 -20)"/></g>')
def bstar_svg(s=1.0):
    return (f'<g transform="scale({s}) rotate(-9)"><path d="M2,-58 L17,-18 L60,-20 L25,6 L40,50 L0,24 L-38,52 L-24,8 L-58,-16 L-14,-18Z" fill="#fff2a8" stroke="#f0a000" stroke-width="5" stroke-linejoin="round"/>'
            f'<circle cx="-8" cy="0" r="4" fill="#5a3a20"/><circle cx="12" cy="0" r="4" fill="#5a3a20"/><path d="M-8,12 q10,9 20,0" stroke="#5a3a20" stroke-width="4" fill="none" stroke-linecap="round"/></g>')
def tissue_svg(s=1.0):
    """crumpled pink tissue-paper puff (round, 3 lobes + crinkle lines); origin = bottom centre"""
    return (f'<g transform="scale({s})"><ellipse cx="-22" cy="-30" rx="30" ry="26" fill="url(#gTis)"/><ellipse cx="22" cy="-32" rx="30" ry="27" fill="url(#gTis)"/>'
            '<ellipse cx="0" cy="-52" rx="30" ry="27" fill="url(#gTis)"/>'
            '<path d="M-36,-30 l12,-8 l6,10 l10,-12 M8,-44 l10,8 l8,-10 l10,6 M-12,-62 l8,10 l10,-8" stroke="#e86a9a" stroke-width="3" fill="none" stroke-linejoin="round" opacity=".7"/>'
            '<path d="M-30,-44 q6,-8 14,-6 M6,-70 q8,-4 14,2" stroke="#ffffff" stroke-width="5" fill="none" stroke-linecap="round" opacity=".85"/></g>')
def sock_svg(front=True):
    """one knitted sky-blue sock (leg up, foot to the right); front side carries the knitted elephant; origin = cuff top centre"""
    p = ('<path d="M-34,0 H34 V96 Q34,118 56,122 H92 Q122,124 122,150 Q122,178 92,178 H6 Q-34,178 -34,138Z" fill="url(#gSock)"/>'
         '<rect x="-38" y="-6" width="76" height="30" rx="10" fill="#fffaf2"/>' + "".join(f'<path d="M{x},-2 v22" stroke="#e7d2b8" stroke-width="4" stroke-linecap="round"/>' for x in range(-28, 32, 10)) +
         '<path d="M86,124 Q122,124 122,150 Q122,178 92,178 H78 Q92,150 86,124Z" fill="#fffaf2"/>'
         '<path d="M-34,146 Q-34,178 6,178 H18 Q-6,160 -6,130 Q-22,134 -34,128Z" fill="#fffaf2"/>'
         + "".join(f'<path d="M-30,{y} H30" stroke="#ffffff" stroke-width="3" opacity=".35" stroke-dasharray="6 6"/>' for y in (40, 56, 72, 88)))
    if front:
        p += ('<g transform="translate(0,70) scale(1.35)"><ellipse cx="-24" cy="-2" rx="15" ry="18" fill="url(#gEle)"/><ellipse cx="24" cy="-2" rx="15" ry="18" fill="url(#gEle)"/>'
              '<ellipse cx="-24" cy="-1" rx="8" ry="11" fill="#ffc2d6"/><ellipse cx="24" cy="-1" rx="8" ry="11" fill="#ffc2d6"/>'
              '<circle r="21" fill="url(#gEle)"/><path d="M6,10 q14,14 6,28" stroke="#8aa6ee" stroke-width="9" fill="none" stroke-linecap="round"/>'
              '<circle cx="-7" cy="-4" r="4" fill="#2b2f5e"/><circle cx="8" cy="-4" r="4" fill="#2b2f5e"/><circle cx="-6" cy="-5.5" r="1.4" fill="#fff"/><circle cx="9" cy="-5.5" r="1.4" fill="#fff"/>'
              '<path d="M-10,8 h-1 M-14,6 q4,6 8,3" stroke="#d23a5e" stroke-width="3" fill="none" stroke-linecap="round"/>'
              '<path d="M-14,-18 l3,-6 l3,6" stroke="#8aa6ee" stroke-width="3" fill="none"/></g>')
    else:
        p += ''.join(f'<path d="M-34,{y} H34" stroke="#ffffff" stroke-width="9" opacity=".85"/>' for y in (50, 80))
    return p
def socks_pair(front=True):
    return f'<g transform="translate(-34,0)">{sock_svg(front)}</g><g transform="translate(30,14)">{sock_svg(front)}</g>'
def heart_svg(s=1.0):
    return (f'<g transform="scale({s})"><path d="M0,22 C-46,-10 -40,-52 -12,-52 C0,-52 0,-40 0,-36 C0,-40 0,-52 12,-52 C40,-52 46,-10 0,22Z" fill="url(#gHeart)"/>'
            '<ellipse cx="-18" cy="-36" rx="9" ry="6" fill="#fff" opacity=".7" transform="rotate(-30 -18 -36)"/></g>')

# ---------------- set ----------------
def room():
    stars = "".join(f'<path d="M0,-12 L3,-3 L12,0 L3,3 L0,12 L-3,3 L-12,0 L-3,-3Z" fill="#fff6c8" transform="translate({x},{y}) scale({s})" class="tw"/>'
                    for x, y, s in ((340, 760, 1.0), (470, 840, .7), (620, 760, .9), (360, 900, .6), (760, 1000, .7)))
    win = (f'<g id="win"><rect x="270" y="690" width="560" height="470" rx="26" fill="#9a6a3a"/><rect x="292" y="712" width="516" height="426" rx="16" fill="url(#gNight)"/>'
           f'<g id="twk">{stars}</g><circle cx="720" cy="810" r="120" fill="url(#gMoonH)"/><g id="moon"><circle cx="720" cy="810" r="56" fill="url(#gMoon)"/>'
           '<path d="M700,806 q8,6 16,0 M726,806 q8,6 16,0" stroke="#c48a10" stroke-width="5" fill="none" stroke-linecap="round"/>'
           '<path d="M708,826 q12,10 24,0" stroke="#c48a10" stroke-width="5" fill="none" stroke-linecap="round"/>'
           '<circle cx="694" cy="822" r="7" fill="#ffb08a" opacity=".6"/><circle cx="746" cy="822" r="7" fill="#ffb08a" opacity=".6"/></g>'
           '<path d="M292,1040 q90,-46 180,-14 q90,30 170,-22 q90,-40 166,2 V1138 H292Z" fill="#3a5a9a"/>'
           '<path d="M292,1080 q120,-30 250,-4 q130,26 266,-10 V1138 H292Z" fill="#2c4a86"/>'
           '<rect x="380" y="1060" width="16" height="14" rx="3" fill="#ffd27a"/><rect x="660" y="1072" width="16" height="14" rx="3" fill="#ffd27a"/>'
           '<path d="M550,712 V1138 M292,925 H808" stroke="#9a6a3a" stroke-width="14"/>'
           '<rect x="250" y="1150" width="600" height="26" rx="10" fill="#c98a4e"/></g>')
    tor = '<path d="M250,690 Q550,740 850,690" stroke="#8a5a30" stroke-width="4" fill="none"/>'
    for j in range(13):
        x = 262 + j * 48; y = 692 + 30 * math.sin(math.pi * j / 12) * .8
        g = "gMari" if j % 2 == 0 else "gMari2"
        tor += (f'<path d="M{x},{y+6} q-10,26 0,40 q10,-14 0,-40Z" fill="url(#gLeafM)"/>' if j % 3 == 1 else '') + f'<circle cx="{x}" cy="{y}" r="15" fill="url(#{g})"/>'
    wall = ('<rect width="1080" height="1440" fill="url(#gWallR)"/>'
            + "".join(f'<circle cx="{(i*157+60)%1080}" cy="{560 + (i*211)%800}" r="5" fill="#ffffff" opacity=".18"/>' for i in range(30))
            + '<rect y="1380" width="1080" height="60" fill="url(#gSkirt)"/><rect y="1436" width="1080" height="490" fill="url(#gFloor)"/>'
            + "".join(f'<path d="M0,{1500+j*90} H1080" stroke="#a8693a" stroke-width="3" opacity=".35"/>' for j in range(5)))
    rug = ('<ellipse cx="560" cy="1660" rx="520" ry="150" fill="#b52a40" opacity=".35"/>'
           '<ellipse cx="560" cy="1650" rx="500" ry="140" fill="#ffc94a"/><ellipse cx="560" cy="1650" rx="470" ry="122" fill="#e8455a"/>'
           + "".join(f'<circle cx="{560+400*math.cos(a):.0f}" cy="{1650+100*math.sin(a):.0f}" r="6" fill="#fff1d6"/>' for a in [x * math.pi / 12 for x in range(24)]))
    lamp = '<ellipse cx="560" cy="1400" rx="620" ry="520" fill="url(#gLamp)" style="mix-blend-mode:screen" opacity=".55"/>'
    return f'{wall}<g filter="url(#fblurB)">{win}<g id="toran">{tor}</g></g>{rug}{lamp}'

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
                f'<path d="M{TC-wt+10},{yt+20} Q{TC-wb*.6},{(yt+yb)/2} {TC-wb*.7},{yb-24}" stroke="#b6ffc4" stroke-width="10" fill="none" opacity=".35" stroke-linecap="round"/>')
    out += (f'<path d="M{TC-118},1440 L{TC-96},{POTB} Q{TC},{POTB+14} {TC+96},{POTB} L{TC+118},1440Z" fill="url(#gPot)"/>'
            f'<path d="M{TC-122},1462 Q{TC},1500 {TC+122},1462 L{TC+112},1548 Q{TC},1585 {TC-112},1548Z" fill="url(#gCloth)"/>'
            f'<path d="M{TC-112},1548 Q{TC},1585 {TC+112},1548" stroke="#ffc94a" stroke-width="8" fill="none"/>'
            f'<rect x="{TC-128}" y="1426" width="256" height="24" rx="10" fill="#f08a55"/>')
    return out
BULBS = []
for (y0, y1, x0, x1) in ((1300, 1400, 470, 830), (1120, 1220, 515, 790), (950, 1035, 570, 728)):
    for j in range(7):
        u = j / 6; BULBS.append((x0 + (x1 - x0) * u, y0 + (y1 - y0) * u + 18 * math.sin(math.pi * u)))
BULBC = ["#ffe08a", "#ffb347", "#ff7a7a", "#8fe3ff"]
def lights():
    wire = "".join(f'<path d="M{BULBS[r*7][0]:.0f},{BULBS[r*7][1]-6:.0f}' + "".join(f' L{x:.0f},{y-6:.0f}' for x, y in BULBS[r*7:r*7+7]) + '" stroke="#2f5a30" stroke-width="3" fill="none" opacity=".7"/>' for r in range(3))
    halos = "".join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="33" fill="url(#gHalo)" class="{"hA" if i % 2 else "hB"}"/>' for i, (x, y) in enumerate(BULBS))
    bulbs = "".join(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="6" ry="8" fill="{BULBC[i%4]}"/>' for i, (x, y) in enumerate(BULBS))
    return f'{wire}<g id="bon">{halos}{bulbs}</g>'

def chowki():
    x0, x1, top = PX - 112, PX + 112, PT + PH
    return (f'<g><ellipse cx="{PX}" cy="1618" rx="130" ry="14" fill="#5a2a20" opacity=".28"/>'
            f'<rect x="{x0+10}" y="{top+14}" width="20" height="{1612-top-14}" rx="6" fill="#8a5a30"/><rect x="{x1-30}" y="{top+14}" width="20" height="{1612-top-14}" rx="6" fill="#8a5a30"/>'
            f'<rect x="{x0}" y="{top}" width="{x1-x0}" height="26" rx="9" fill="url(#gWood)"/><path d="M{x0+14},{top+7} H{x1-40}" stroke="#ffd9a8" stroke-width="5" opacity=".5" stroke-linecap="round"/></g>')
def parcel_back():
    x0 = PX - PW / 2
    return (f'<rect x="{x0}" y="{PT}" width="{PW}" height="{PH}" rx="10" fill="url(#gKraft)"/>'
            f'<g id="popen" opacity="0"><path d="M{x0},{PT} L{x0-40},{PT-34} L{x0+30},{PT-30} L{x0+PW/2},{PT}Z" fill="url(#gKraftT)"/>'
            f'<path d="M{x0+PW},{PT} L{x0+PW+40},{PT-34} L{x0+PW-30},{PT-30} L{x0+PW/2},{PT}Z" fill="url(#gKraftT)"/>'
            f'<ellipse cx="{PX}" cy="{PT+4}" rx="{PW/2-6}" ry="14" fill="#7a4a22"/></g>')
def parcel_front():
    x0 = PX - PW / 2
    return (f'<rect x="{x0}" y="{PT+12}" width="{PW}" height="{PH-12}" rx="10" fill="url(#gKraft)"/>'
            f'<path d="M{x0+10},{PT+30} H{x0+PW-30}" stroke="#f6d6a6" stroke-width="5" opacity=".5" stroke-linecap="round"/>'
            f'<g id="pclosed"><rect x="{x0-6}" y="{PT-10}" width="{PW+12}" height="30" rx="8" fill="url(#gKraftT)"/>'
            f'<path d="M{PX},{PT-10} V{PT+PH}" stroke="#fff2d8" stroke-width="7"/><path d="M{x0-6},{PT+60} H{x0+PW+6}" stroke="#fff2d8" stroke-width="7"/>'
            f'<g id="pbow"><ellipse cx="{PX-16}" cy="{PT-16}" rx="16" ry="10" fill="none" stroke="#fff2d8" stroke-width="6"/><ellipse cx="{PX+16}" cy="{PT-16}" rx="16" ry="10" fill="none" stroke="#fff2d8" stroke-width="6"/><circle cx="{PX}" cy="{PT-14}" r="6" fill="#fff2d8"/></g></g>'
            f'<g transform="translate({PX+36},{PT+78}) rotate(-6)"><rect x="-38" y="-20" width="76" height="40" rx="8" fill="#fffaf0" stroke="#c98a4e" stroke-width="3"/>'
            f'<text x="0" y="11" text-anchor="middle" font-family="Baloo2" font-weight="800" font-size="27" fill="#b5332e">नानी</text></g>')
def bubble_svg():
    cx, cy = 540, 900
    lobes = "".join(f'<circle cx="{cx+dx}" cy="{cy+dy}" r="{r}" fill="#ffffff"/>' for dx, dy, r in
                    ((-150, 0, 95), (-70, -70, 100), (40, -80, 105), (140, -20, 95), (110, 70, 95), (-20, 85, 100), (-120, 70, 85)))
    trail = '<circle cx="380" cy="1080" r="30" fill="#ffffff"/><circle cx="340" cy="1140" r="20" fill="#ffffff"/>'
    knit = (f'<g transform="translate({cx-30},{cy+10})"><g id="needles"><path d="M-110,-70 L40,40" stroke="#c98a4e" stroke-width="12" stroke-linecap="round"/><circle cx="-112" cy="-72" r="11" fill="#e8455a"/>'
            '<path d="M110,-70 L-40,40" stroke="#c98a4e" stroke-width="12" stroke-linecap="round"/><circle cx="112" cy="-72" r="11" fill="#e8455a"/></g>'
            '<g transform="translate(-6,48) scale(.62)">' + sock_svg(True) + '</g>'
            '<circle cx="150" cy="70" r="42" fill="url(#gYarn)"/><path d="M118,52 q30,-20 60,8 M116,76 q32,-14 66,10 M130,100 q20,-8 40,4" stroke="#ffffff" stroke-width="4" fill="none" opacity=".6"/>'
            '<path d="M110,80 Q60,110 20,96" stroke="#5fb4ef" stroke-width="6" fill="none"/></g>')
    hb = f'<g transform="translate({cx+120},{cy-100})"><g id="bheart">{heart_svg(.9)}</g></g>'
    return f'<g id="bubble" opacity="0"><g opacity=".96">{trail}{lobes}</g>{knit}{hb}</g>'

WORDS = [
    ("wTitle", ["धन्यवाद कहो"], ["Say Thank You"], "#c62828"),
    ("wHat", ["काग़ज़ की टोपी!"], ["Paper hat!"], "#d81b60"),
    ("wWhat", ["क्या है इसमें?"], ["What's inside?"], "#6a1fc2"),
    ("wJust", ["बस… मोज़े?"], ["Just socks?"], "#3949ab"),
    ("wSocks", ["मोज़े"], ["Socks"], "#1565c0"),
    ("wSad", ["थोड़ा उदास?"], ["A little sad?"], "#3949ab"),
    ("wTurn", ["मेरी बारी?"], ["My turn?"], "#00838f"),
    ("wLook", ["देखो! छोटा गोलू!"], ["Look! A little Golu!"], "#2e7d32"),
    ("wNani", ["नानी ने बनाए!"], ["Nani made them!"], "#b25e00"),
    ("wLove", ["प्यार से"], ["With love"], "#d81b60"),
    ("wThanks", ["धन्यवाद, नानी!"], ["Thank you, Nani!"], "#c62828"),
    ("wCold", ["ठंड!"], ["Cold!"], "#1565c0"),
    ("wWarm", ["गरम-गरम!"], ["Warm and cosy!"], "#e65100"),
    ("wThanks2", ["धन्यवाद, बनी!"], ["Thank you, Bunny!"], "#c62828"),
    ("wWelcome", ["आपका स्वागत है!"], ["You're welcome!"], "#00838f"),
    ("wMThanks", ["धन्यवाद! धन्यवाद!"], ["Thank you! Thank you!"], "#2e7d32"),
    ("wLesson", ["तोहफ़ा मिले तो कहो —", "धन्यवाद!"], ["When you get a gift,", "say thank you!"], "#c62828"),
    ("wQ", ["तुम आज किसे धन्यवाद कहोगे?"], ["Who will you thank today?"], "#6a1fc2"),
    ("wBye", ["कल फिर मिलेंगे!"], ["See you tomorrow!"], "#6a1fc2"),
]
def overlays():
    w = '<div class="badge">गोलू की कहानियाँ #15 · Golu\'s Stories</div>'
    for i, his, ens, hc in WORDS:
        two = " two" if len(his) > 1 else ""
        w += (f'<div class="word{two}" id="{i}"><div class="card">' + "".join(f'<div class="hi" style="color:{hc}">{h}</div>' for h in his)
              + "".join(f'<div class="en" style="color:#1565c0">{e}</div>' for e in ens) + '</div></div>')
    return w

HATG = f'<g id="m-hat"><g transform="translate(14,-236)"><g id="m-hatz">{tissue_svg(1.25)}</g></g></g>'
MITHU = MITHU.replace('<g id="m-beak">', HATG + '<g id="m-beak">', 1)
assert MITHU.count('id="m-hat"') == 1
i0 = BUNNY.index('<path id="b-sad"'); i1 = BUNNY.index('/>', BUNNY.index('id="b-smile"')) + 2
BUNNY = BUNNY[:i0] + '<g id="b-rest">' + BUNNY[i0:i1] + '</g>' + BUNNY[i1:]

def mtalk(lid, i=0): mithu_talk(OCC[lid][i], D[lid])
def bpose(sel, p, t, d=.3, ease="power2.inOut"):
    tl(f'tl.to("{sel}",{{attr:{{transform:"{tfr(*p)}"}},duration:{d},ease:"{ease}"}},{f(t)});')
def sad(t0, t1):
    tl(f'tl.set("#g-worry",{{opacity:1}},{f(t0)}); tl.set("#g-brow",{{opacity:0}},{f(t0)}); tl.set("#g-frown",{{opacity:1}},{f(t0)}); tl.set("#g-smile",{{opacity:0}},{f(t0)});')
    tl(f'tl.set("#g-worry",{{opacity:0}},{f(t1)}); tl.set("#g-brow",{{opacity:1}},{f(t1)}); tl.set("#g-frown",{{opacity:0}},{f(t1)}); tl.set("#g-smile",{{opacity:1}},{f(t1)});')
    tl(f'tl.to("#sadtint",{{opacity:.12,duration:.4}},{f(t0)}); tl.to("#sadtint",{{opacity:0,duration:.5}},{f(t1)});')
    ears(t0, -14, .4); ears(t1, 0, .35)
    tl(f'tl.to("#gsq",{{scaleY:.96,svgOrigin:"0 0",duration:.4,ease:"power2.out"}},{f(t0)}); tl.to("#gsq",{{scaleY:1,svgOrigin:"0 0",duration:.3,ease:"back.out(2)"}},{f(t1)});')

def build():
    tl('gsap.set(".word",{opacity:0,scale:.3}); gsap.set(".spk",{opacity:0});')
    tl(f'gsap.set("#g-trunk",{{svgOrigin:"0 -352",rotation:{RREST}}}); gsap.set("#g-ear",{{svgOrigin:"-90 -380"}}); gsap.set("#g-ear2",{{svgOrigin:"90 -380"}});')
    tl('gsap.set("#b-earL",{svgOrigin:"-40 -300"}); gsap.set("#b-earR",{svgOrigin:"44 -300"});')
    tl('gsap.set("#wTitle",{opacity:1,scale:.92}); gsap.set("#m-hat",{opacity:0}); gsap.set("#qm0",{opacity:0});')
    nb = int(DUR / BEAT)
    tl(f'tl.to("#g-body",{{scaleY:.955,scaleX:1.022,svgOrigin:"0 0",duration:{BEAT/2},yoyo:true,repeat:{nb*2-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#g-head",{{y:8,rotation:2,svgOrigin:"0 -240",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.1);')
    tl(f'tl.to("#m-wing",{{rotation:-6,svgOrigin:"-24 -140",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#mbob",{{y:-8,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.2);')
    tl(f'tl.to("#b-head",{{rotation:3,svgOrigin:"0 -150",duration:{BEAT},yoyo:true,repeat:{nb-3},ease:"sine.inOut"}},0.15);')
    tl(f'tl.fromTo("#moon",{{y:0}},{{y:-6,duration:2,yoyo:true,repeat:{int(DUR/2)},ease:"sine.inOut"}},0);')
    tl(f'tl.fromTo("#twk",{{opacity:1}},{{opacity:.55,duration:.9,yoyo:true,repeat:{int(DUR/.9)},ease:"sine.inOut"}},0);')
    tl(f'tl.fromTo(".hA",{{opacity:.5}},{{opacity:1,duration:.5,yoyo:true,repeat:{int(DUR/.5)-1},ease:"sine.inOut"}},0);')
    tl(f'tl.fromTo(".hB",{{opacity:1}},{{opacity:.5,duration:.5,yoyo:true,repeat:{int(DUR/.5)-1},ease:"sine.inOut"}},0);')
    for kk in range(int(DUR / 3)):
        t = 2.6 + kk * 3.0
        if t > DUR - 1.5: break
        tl(f'tl.fromTo("#g-ear",{{rotation:0}},{{rotation:-8,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{t:.2f}); tl.fromTo("#g-ear2",{{rotation:0}},{{rotation:8,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{t+.12:.2f});')

    # ===== HOOK: frame 1 = trunk on the parcel string + title; tug -> tissue puff over his head onto Mithu (hat #49)
    tl('tl.set("#gwrap .pup",{x:10,y:6},0); tl.set(".bpup",{x:-12,y:6},0); tl.set(".mpup",{x:4,y:4},0);')
    tl('tl.to("#wTitle",{scale:1,duration:.3,ease:"back.out(3)"},0.02);')
    tg, bu = T["tug"], T["burst"]
    trunk(RREST + 8, tg - .25, .2, "power2.in"); trunk(-46, tg, .14, "power3.out"); trunk(-16, bu + .45, .35, "power2.inOut")
    tl(f'tl.to("#gstring",{{opacity:0,duration:.08}},{f(tg+.05)});')
    g_hop(CUE["h1"] + .1, 18); ears(tg, 20, .12); ears(bu + .5, 0, .3)
    tl(f'tl.set("#pclosed",{{opacity:0}},{f(bu)}); tl.set("#popen",{{opacity:1}},{f(bu)});')
    tl(f'tl.fromTo("#pbox",{{attr:{{transform:"translate(0,0) scale(1,1)"}}}},{{attr:{{transform:"translate(0,6) scale(1.06,.9)"}},duration:.08,yoyo:true,repeat:1,immediateRender:false}},{f(bu)});')
    fly("#tis", bu, TIS0, HAT, 0, 0, 1.0, 1.25 * MS, .8, hide=True, mid=TIS_MID)
    look(-10, bu + .1, -16); mlook(4, bu + .3, -5); blook(-12, bu + .3, -8)
    tl(f'tl.set("#m-hat",{{opacity:1}},{f(bu+.8)}); tl.fromTo("#m-all",{{scaleY:1}},{{scaleY:.92,svgOrigin:"0 0",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(bu+.8)});')
    sparkle_at(0, bu + .8)
    word_out("wTitle", CUE["m1"] - .1)
    mtalk("m1"); card("wHat", CUE["m1"], END("m1") + .15)
    tl(f'tl.to("#mbody",{{scale:1.06,svgOrigin:"0 -100",duration:.25,yoyo:true,repeat:1,ease:"sine.inOut"}},{f(CUE["m1"])});')
    happy(CUE["m1"] + .3, END("m1"))
    # g1 what's inside? -> socks rise into the showcase
    card("wWhat", CUE["g1"], CUE["g2"]); look(13, CUE["g1"], 6)
    tl(f'tl.to("#lean",{{rotation:5,svgOrigin:"0 0",duration:.35,ease:"power2.out"}},{f(CUE["g1"])});')
    dp, lf = T["dip"], T["lift"]
    trunk(14, dp, .25, "power2.inOut"); trunk(-24, lf, .3, "back.out(1.6)")
    tl(f'tl.to("#lean",{{rotation:0,svgOrigin:"0 0",duration:.35,ease:"power2.inOut"}},{f(lf)});')
    fly("#socks", lf, (PX, PT + 20), SOCK_LIFT[:2], 0, SOCK_LIFT[2], .5, SOCK_LIFT[3], .4, hide=False, mid=(PX + 30, PT - 90))
    bpose("#socks", SOCK_BOX, CUE["g2b"] + .3, .4)
    look(13, lf, -12)
    # g2/g2b disappointed (answered by Bunny b0)
    card("wJust", CUE["g2"], END("g2b") + .1)
    sad(CUE["g2"] + .15, END("b0") + .45)
    look(4, CUE["g2b"], 10)
    mtalk("m2"); card("wSocks", CUE["m2"], END("m2") + .1); mlook(5, CUE["m2"], 3)
    tl(f'tl.to("#m-all",{{rotation:-10,svgOrigin:"0 0",duration:.3,yoyo:true,repeat:1,ease:"sine.inOut"}},{f(CUE["m2"])});')
    card("wSad", CUE["b0"], END("b0") + .15); blook(-12, CUE["b0"], 2)
    tl(f'tl.set("#b-smile",{{opacity:0}},{f(CUE["b0"])}); tl.set("#b-sad",{{opacity:1}},{f(CUE["b0"])}); tl.set("#b-smile",{{opacity:1}},{f(END("b0")+.3)}); tl.set("#b-sad",{{opacity:0}},{f(END("b0")+.3)});')
    tl(f'tl.to("#rbunny",{{rotation:-8,svgOrigin:"0 0",duration:.35,ease:"power2.out"}},{f(CUE["b0"])}); tl.to("#rbunny",{{rotation:0,svgOrigin:"0 0",duration:.3}},{f(END("b0")+.2)});')
    barm("R", -70, CUE["b0"] + .2, .3, "power2.out"); barm("R", -82, CUE["b0"] + .55, .15, "sine.inOut"); barm("R", -70, CUE["b0"] + .7, .15, "sine.inOut"); barm("R", 0, END("b0") + .1, .3, "power2.inOut")
    look(13, CUE["b0"], 0); g_nod(END("b0") - .1)
    # ===== BUNNY asks, waits, turns the sock: the knitted elephant
    tt = T["tap"]
    for j in range(2):
        tl(f'tl.fromTo("#b-foot",{{rotation:0}},{{rotation:-14,svgOrigin:"10 -8",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(tt+j*.22)});')
    tl(f'tl.to("#rbunny",{{rotation:-12,svgOrigin:"0 0",duration:.25,ease:"power2.out"}},{f(tt+.45)}); tl.to("#rbunny",{{rotation:0,svgOrigin:"0 0",duration:.2,ease:"back.out(2)"}},{f(CUE["b1"])});')
    blook(-12, tt, -6)
    barm("R", -108, CUE["b1"] + .05, .25); tl(f'tl.to("#b-armR",{{rotation:-118,svgOrigin:"60 -148",duration:.14,yoyo:true,repeat:3,ease:"sine.inOut"}},{f(CUE["b1"]+.35)});')
    card("wTurn", CUE["b1"], END("b1") + .25); look(13, CUE["b1"], 0)
    g_nod(T["nod"]); g_nod(T["nod"] + .4); barm("R", 0, T["nod"] + .3, .25, "power2.inOut")
    tl(f'tl.set("#g-frown",{{opacity:0}},{f(T["nod"])}); tl.set("#g-smile",{{opacity:1}},{f(T["nod"])});')
    zp, fl = T["zip"], T["flip"]
    tl(f'tl.fromTo("#dbunny",{{x:0,y:0}},{{x:{BUNZ/BS:.0f},y:{-10/BS:.0f},duration:.18,ease:"power3.in",immediateRender:false}},{f(zp)});')
    tl(f'tl.fromTo("#zoomS",{{opacity:0}},{{opacity:.8,duration:.08,yoyo:true,repeat:1,immediateRender:false}},{f(zp-.02)});')
    fly("#socks", zp + .05, SOCK_BOX[:2], SOCK_PAW[:2], SOCK_BOX[2], 0, SOCK_BOX[3], SOCK_PAW[3], .25, hide=False, mid=(SOCK_PAW[0] - 60, 1500))
    bpose("#socks", SOCK_SHOW, zp + .32, .25, "back.out(1.6)")
    tl(f'tl.fromTo("#showg",{{opacity:0}},{{opacity:1,duration:.3,immediateRender:false}},{f(zp+.3)});')
    barm("L", 110, zp + .2, .18); barm("R", -110, zp + .25, .18)
    tl(f'tl.fromTo("#sflip",{{attr:{{transform:"scale(1,1)"}}}},{{attr:{{transform:"scale(0.02,1)"}},duration:.15,ease:"power2.in",immediateRender:false}},{f(fl)});')
    tl(f'tl.set("#sockB",{{opacity:0}},{f(fl+.15)}); tl.set("#sockF",{{opacity:1}},{f(fl+.15)});')
    tl(f'tl.fromTo("#sflip",{{attr:{{transform:"scale(0.02,1)"}}}},{{attr:{{transform:"scale(1,1)"}},duration:.25,ease:"back.out(2)",immediateRender:false}},{f(fl+.15)});')
    sparkle_at(2, fl + .3); card("wLook", CUE["b2"], CUE["g4"]); bhappy(CUE["b2"], END("b2") + .2)
    barm("L", 0, END("b2"), .25, "power2.inOut"); barm("R", 0, END("b2") + .05, .25, "power2.inOut")
    tl(f'tl.to("#dbunny",{{x:0,y:0,duration:.25,ease:"power3.out"}},{f(END("b2")+.1)});')
    # g4 Nani made them? -> thought bubble
    look(6, CUE["g4"], -10); card("wNani", CUE["g4"], END("g4") + .1)
    tl(f'tl.to("#g-eyes",{{scale:1.06,svgOrigin:"0 -430",duration:.15,yoyo:true,repeat:1}},{f(CUE["g4"])});')
    bb = T["bubble"]
    tl(f'tl.to("#showg",{{opacity:0,duration:.25}},{f(END("b2")+.05)});')
    bpose("#socks", SOCK_BUN, END("b2") + .1, .25, "power3.out")
    tl(f'tl.fromTo("#bubble",{{opacity:0}},{{opacity:1,duration:.35,immediateRender:false}},{f(bb)}); tl.to("#bubble",{{opacity:0,duration:.3}},{f(T["bubout"])});')
    tl(f'tl.fromTo("#needles",{{attr:{{transform:"rotate(0)"}}}},{{attr:{{transform:"rotate(6)"}},duration:.18,yoyo:true,repeat:{int((T["bubout"]-bb)/.18)},ease:"sine.inOut",immediateRender:false}},{f(bb)});')
    tl(f'tl.fromTo("#bheart",{{attr:{{transform:"translate(0,30) scale(.4)"}}}},{{attr:{{transform:"translate(0,-20) scale(1.15)"}},duration:.6,ease:"back.out(2)",immediateRender:false}},{f(CUE["k1"])});')
    tl(f'tl.fromTo("#bheart",{{attr:{{transform:"translate(0,-20) scale(1.15)"}}}},{{attr:{{transform:"translate(0,-20) scale(1.0)"}},duration:.25,yoyo:true,repeat:{max(1,int(D["m4"]/.25))},ease:"sine.inOut",immediateRender:false}},{f(CUE["m4"])});')
    look(-6, bb, -16); card("wLove", CUE["k1"], END("m4") + .1); mtalk("m4"); happy(CUE["k1"] + .2, END("m4"))
    # g7 thank you Nani (BEFORE the warm payoff) -> heart floats to the window
    hh = T["heart"]
    card("wThanks", CUE["g7"], END("k2") + .1); happy(CUE["g7"], END("g7") + .1)
    garm("L", -40, CUE["g7"], .3, "power2.out"); garm("R", 40, CUE["g7"] + .06, .3, "power2.out")
    garm("L", 0, END("k2"), .3, "power2.inOut"); garm("R", 0, END("k2") + .06, .3, "power2.inOut")
    fly("#hrt", hh, (390, 1150), (700, 860), -10, 0, .5, .9, 1.1, hide=True, mid=(560, 960))
    sparkle_at(4, hh + 1.1); b_hop(CUE["k2"] + .1, 26); look(10, hh, -16); blook(-6, hh, -8)
    # breeze -> cold
    bz = T["breeze"]
    for j in range(6):
        tl(f'tl.fromTo("#fr{j}",{{opacity:0,x:0,y:0}},{{opacity:1,x:{-180-j*30},y:{220+j*35},duration:1.6,ease:"none",immediateRender:false}},{f(bz+j*.12)}); tl.to("#fr{j}",{{opacity:0,duration:.3}},{f(bz+j*.12+1.3)});')
    tl(f'tl.fromTo("#toran",{{x:0}},{{x:8,duration:.3,yoyo:true,repeat:3,ease:"sine.inOut",immediateRender:false}},{f(bz)});')
    card("wCold", CUE["g5"], END("g5") + .1)
    tl(f'tl.fromTo("#gsq",{{x:0}},{{x:5,duration:.05,yoyo:true,repeat:{int(D["g5"]/.05)},ease:"none",immediateRender:false}},{f(CUE["g5"])}); tl.set("#gsq",{{x:0}},{f(END("g5")+.05)});')
    garm("L", -34, CUE["g5"], .2); garm("R", 34, CUE["g5"] + .05, .2); look(0, CUE["g5"], 10)
    tl(f'tl.set("#g-worry",{{opacity:1}},{f(CUE["g5"])}); tl.set("#g-brow",{{opacity:0}},{f(CUE["g5"])}); tl.set("#g-worry",{{opacity:0}},{f(T["on"])}); tl.set("#g-brow",{{opacity:1}},{f(T["on"])});')
    # socks fly to his feet -> ON -> warm
    sk, on = T["socks"], T["on"]
    barm("L", 60, sk - .1, .15); barm("L", 0, sk + .35, .25, "power2.inOut")
    fly("#socks", sk, SOCK_BUN[:2], SOCK_FEET[:2], 0, 0, SOCK_BUN[3], SOCK_FEET[3], .55, hide=True, mid=(560, 1520))
    tl(f'tl.set("#g-socks",{{opacity:1}},{f(on)}); tl.to("#warm",{{opacity:.14,duration:.4}},{f(on)}); tl.to("#warm",{{opacity:0,duration:.6}},{f(END("g6")+.3)});')
    sparkle_at(5, on); sparkle_at(1, on + .5); g_hop(on + .05, 20)
    garm("L", 0, on, .25, "power2.inOut"); garm("R", 0, on + .05, .25, "power2.inOut")
    card("wWarm", CUE["g6"], END("g6") + .15); happy(CUE["g6"], END("g6") + .1)
    tl(f'tl.to("#lean",{{rotation:4,svgOrigin:"0 0",duration:.2,yoyo:true,repeat:3,ease:"sine.inOut"}},{f(CUE["g6"]+.1)});')
    # thanks Bunny / you're welcome
    card("wThanks2", CUE["g8"], END("g8") + .1); look(13, CUE["g8"], 2); blook(-12, CUE["g8"], 0)
    card("wWelcome", CUE["b3"], END("k3") + .1); b_hop(CUE["b3"] + .1, 38); b_hop(CUE["b3"] + .55, 26); bhappy(CUE["b3"], END("k3"))
    tl(f'tl.to("#rbunny",{{rotation:-6,svgOrigin:"0 0",duration:.25,yoyo:true,repeat:1,ease:"sine.inOut"}},{f(CUE["b3"])});')
    # Mithu bows "Thank you! Thank you!" -> Golu laughs
    mtalk("m3"); mlook(5, CUE["m3"], 4); card("wMThanks", CUE["m3"], END("m3") + .15)
    tl(f'tl.to("#m-all",{{rotation:16,svgOrigin:"0 0",duration:.3,yoyo:true,repeat:1,ease:"power2.inOut"}},{f(CUE["m3"]+.2)});')
    look(-13, CUE["m3"], -10); happy(CUE["h2"], END("h2") + .1); g_hop(CUE["h2"] + .1, 16); g_hop(CUE["h2"] + .45, 12)
    # lesson
    card("wLesson", CUE["g9"], END("k4") + .2); look(2, CUE["g9"], 2); trunk(-34, CUE["g9"], .3, "back.out(1.6)"); trunk(-16, END("g9"), .3, "power2.inOut")
    sparkle_at(3, END("g9") - .2); bunny_cheer(CUE["k4"] + .05, D["k4"] - .2); bhappy(CUE["k4"], END("k4"))
    # viewer question + bye
    card("wQ", CUE["x1"], T["pause"] + .9); look(2, CUE["x1"], 4); blook(0, CUE["x1"], 0); mlook(0, CUE["x1"], 0)
    tl(f'tl.fromTo("#qm0",{{opacity:0,scale:.3}},{{opacity:1,scale:1,transformOrigin:"50% 50%",duration:.25,ease:"back.out(2.4)",immediateRender:false}},{f(T["pause"]-.4)}); tl.to("#qm0",{{opacity:0,duration:.18}},{f(T["pause"]+.9)});')
    by = CUE["x2"]
    card("wBye", by, END("x3") + .1)
    happy(by + .05, END("x3")); g_hop(by + .1, 18); g_hop(by + .7, 14)
    tl(f'tl.to("#lean",{{rotation:-5,svgOrigin:"0 0",duration:.25,yoyo:true,repeat:3,ease:"sine.inOut"}},{f(by+.1)});'); garm("R", -120, by + .1, .2); tl(f'tl.to("#g-armR",{{rotation:-95,svgOrigin:"128 -226",duration:.16,yoyo:true,repeat:3}},{f(by+.3)});')
    garm("R", 0, by + 1.0, .25, "power2.inOut")
    barm("R", -140, by + .15, .2); b_hop(by + .2, 30); tl(f'tl.to("#b-armR",{{rotation:-95,svgOrigin:"60 -148",duration:.15,yoyo:true,repeat:3}},{f(by+.35)});'); barm("R", 0, by + 1.0, .3, "power2.inOut")
    # ===== LOOP: sparkle wipe, socks off, parcel closed + string, tissue back into the parcel, trunk on the string
    lp = T["wipe"]
    tl(f'tl.fromTo("#wipe",{{opacity:0,scale:.4}},{{opacity:1,scale:1.15,transformOrigin:"50% 50%",duration:.3,ease:"power2.out",immediateRender:false}},{f(lp)}); tl.to("#wipe",{{opacity:0,scale:1.4,duration:.4}},{f(lp+.4)});')
    tl(f'tl.set("#g-socks",{{opacity:0}},{f(lp+.3)}); tl.set("#popen",{{opacity:0}},{f(lp+.3)}); tl.set("#pclosed",{{opacity:1}},{f(lp+.3)}); tl.to("#gstring",{{opacity:1,duration:.2}},{f(lp+.35)});')
    tl(f'tl.set("#sockF",{{opacity:0}},{f(lp+.3)}); tl.set("#sockB",{{opacity:1}},{f(lp+.3)});')
    tl(f'tl.to("#m-all",{{rotation:22,svgOrigin:"0 0",duration:.2,yoyo:true,repeat:1,ease:"power2.inOut"}},{f(lp-.05)}); tl.set("#m-hat",{{opacity:0}},{f(lp+.1)});')
    fly("#tis", lp + .1, HAT, TIS0, 0, 0, 1.25 * MS, 1.0, .5, hide=True, mid=TIS_MID)
    trunk(RREST, lp + .2, .3, "power2.inOut"); look(10, DUR - .55, 6); blook(-12, DUR - .45, 6); mlook(4, DUR - .45, 4)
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
    zoomS = ('<g id="zoomS" opacity="0">' + "".join(f'<path d="M{BUN[0]+60},{BUN[1]-120+i*34} L{BUN[0]-150},{BUN[1]-140+i*30}" stroke="#ffffff" stroke-width="12" stroke-linecap="round" opacity="{.9-i*.2:.1f}"/>' for i in range(3)) + '</g>')
    orns = "".join(f'<g transform="{tfr(*ORN[k], 0, 1)}"><g filter="url(#f3d)">{ornament(k)}</g></g>' for k in SHOW)
    starT = f'<g transform="translate({STAR[0]},{STAR[1]})">{star_svg()}</g>'
    bstar = f'<g transform="{tfr(*BSTH)}"><g filter="url(#f3d)">{bstar_svg()}</g></g>'
    tglow = f'<ellipse cx="{TC}" cy="1120" rx="420" ry="520" fill="url(#gGlowT)" opacity=".8"/>'
    gstring = f'<path id="gstring" d="M{TIP0[0]+4:.0f},{TIP0[1]+6:.0f} Q{(TIP0[0]+BOW[0])/2:.0f},{max(TIP0[1],BOW[1])+30:.0f} {BOW[0]},{BOW[1]}" stroke="#fff2d8" stroke-width="6" fill="none" stroke-linecap="round"/>'
    pbox = f'<g id="pbox" transform="translate(0,0) scale(1,1)"><g filter="url(#f3d)">{parcel_back()}</g></g>'
    pfront = f'<g filter="url(#f3d)">{parcel_front()}</g>'
    tis = f'<g id="tis" opacity="0" transform="{tfr(*TIS0, 0, 1.0)}"><g filter="url(#f3d)">{tissue_svg(1.0)}</g></g>'
    socks = (f'<g id="socks" opacity="0" transform="{tfr(PX, PT + 20, 0, .5)}"><g id="sflip" transform="scale(1,1)"><g transform="translate(-30,-90)">'
             f'<g id="sockB">{socks_pair(False)}</g><g id="sockF" opacity="0">{socks_pair(True)}</g></g></g></g>')
    showg = f'<g id="showg" opacity="0"><circle cx="{SHOWC[0]}" cy="{SHOWC[1]}" r="230" fill="url(#gShow)"/></g>'
    hrt = f'<g id="hrt" opacity="0" transform="{tfr(390, 1150, 0, .5)}">{heart_svg(1.0)}</g>'
    frost = "".join(f'<g transform="translate({560+(j%3)*60},{950+(j//3)*50})"><g id="fr{j}" opacity="0"><path d="M0,-14 L4,-4 L14,0 L4,4 L0,14 L-4,4 L-14,0 L-4,-4Z" fill="#ffffff"/></g></g>' for j in range(6))
    qm0 = (f'<g transform="translate(560,1000)"><g id="qm0"><circle r="56" fill="#ffffff" opacity=".95"/>'
           '<text x="0" y="33" text-anchor="middle" font-family="Baloo2" font-weight="800" font-size="90" fill="#d81b60">?</text></g></g>')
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
<g>{tree()}
{lights()}
{orns}
{starT}{bstar}</g>
{gshadow}
{golu}
{chowki()}
{pbox}
{socks}
{pfront}
{gstring}
{bshadow}
{bunny}
{zoomS}
<rect id="sadtint" width="1080" height="1920" fill="#5a6ac0" opacity="0"/>
<rect id="warm" width="1080" height="1920" fill="#ffb86b" opacity="0" style="mix-blend-mode:screen"/>
{showg}
{bubble_svg()}
{frost}
{sparkle("sp0", *HAT, .8)}{sparkle("sp1", GX + 40, GY - 20, .8)}{sparkle("sp2", SHOWC[0], SHOWC[1], 1.1)}{sparkle("sp3", 540, 760, .9)}{sparkle("sp4", 700, 860, .9)}{sparkle("sp5", GX, GY - 40, 1.0)}{sparkle("sp6", 860, 1000, .9)}
{hrt}
{qm0}
{tis}
{wipe}
</g>
</svg>'''
    # socks must render ABOVE the showcase glow while shown: move the socks group after #showg
    svg = svg.replace(socks + "\n", "").replace("{showg}", "")
    svg = svg.replace(showg + "\n", showg + "\n" + socks + "\n", 1)
    css = """
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-latin-800-normal.woff2) format("woff2");font-weight:800}
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-devanagari-800-normal.woff2) format("woff2");font-weight:800;unicode-range:U+0900-097F,U+1CD0-1CF9,U+200C-200D,U+20A8,U+20B9,U+25CC,U+A830-A839,U+A8E0-A8FF}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#ffd09a}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Baloo2,sans-serif}
#cam{position:absolute;inset:0}
#world{position:absolute;inset:0}
#ovl{position:absolute;inset:0}
.word{position:absolute;left:60px;width:860px;top:420px;text-align:center;line-height:1.08;white-space:nowrap}
.word.two{top:362px}
.word .card{display:inline-block;background:rgba(255,246,232,.92);border-radius:48px;padding:8px 36px 14px}
.word .hi{font-size:100px;font-weight:800;-webkit-text-stroke:16px #fff;paint-order:stroke fill;text-shadow:0 10px 0 rgba(20,20,60,.22)}
.word.two .hi{font-size:70px}
.word .en{font-size:64px;font-weight:800;-webkit-text-stroke:14px #fff;paint-order:stroke fill;margin-top:4px;text-shadow:0 8px 0 rgba(20,20,60,.22)}
.word.two .en{font-size:48px}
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
  <div id="stage" class="clip" data-start="0" data-duration="{DUR}" data-track-index="0"><div id="cam">{svg}</div><div id="ovl">{overlays()}</div></div>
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
