"""Golu & Dost Ep 59 — गोलू की कविता #17: दो नन्ही चिड़ियाँ | Two Little Dicky Birds (traditional PD finger-play rhyme c.1765,
our own Hindi verse + melody). NEW set: Golu's ROOFTOP छत on a sunny winter morning (terracotta parapet = the "wall", far rooftops,
blue water tank, drying line with a marigold loop). NEW silent prop-characters: PETER (sky-blue bird) and PAUL (yellow bird).
Twist: Paul stops on the water tank; Golu's LOUD call makes him shy; Bunny asks "मेरी बारी?", waits, calls softly -> Paul returns,
bringing the marigold loop = Mithu's hat #52. usage: python3 gen_episode.py <project dir>"""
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
    rg("gTree", [(0, "#a8dc8a"), (.6, "#6dbb5e"), (1, "#3f8f45")], "40%", "30%", "80%"),
    rg("gPlant", [(0, "#9be08a"), (.6, "#4fb05a"), (1, "#2c7a3a")], "40%", "30%", "80%"),
    rg("gTank", [(0, "#9fd8ff"), (.55, "#3f9be8"), (1, "#1f5fb0")], "35%", "30%", "85%"),
    # birds
    rg("gBlue", [(0, "#d6f1ff"), (.5, "#5cc0f5"), (1, "#2a7fc8")], "36%", "28%", "80%"),
    rg("gBlueW", [(0, "#7fd0ff"), (1, "#1f6cb8")], "40%", "30%", "85%"),
    rg("gYel", [(0, "#fff8c8"), (.5, "#ffd84a"), (1, "#e8a010")], "36%", "28%", "80%"),
    rg("gYelW", [(0, "#ffe37a"), (1, "#d88a00")], "40%", "30%", "85%"),
    rg("gBelly", [(0, "#ffffff"), (1, "#fbe6d0")], "40%", "30%", "80%"),
    rg("gMari", [(0, "#ffe08a"), (.55, "#ffa21c"), (1, "#e86a00")], "40%", "30%", "80%"),
    rg("gMari2", [(0, "#fff4a8"), (.55, "#ffcc22"), (1, "#f09a00")], "40%", "30%", "80%"),
    lg("gSkyD", [(0, "#8fc8f2"), (.6, "#bfe3f5"), (1, "#fff1d8")]),
    lg("gRoofA", [(0, "#f6dcc2"), (1, "#e9c4a2")]),
    lg("gRoofB", [(0, "#e8d9f0"), (1, "#cdb8de")]),
    lg("gRoofC", [(0, "#fbe7b8"), (1, "#eccb86")]),
    lg("gPara", [(0, "#eea27a"), (1, "#c97a52")]),
    lg("gCapP", [(0, "#fff4e2"), (1, "#f0d7b6")]),
    lg("gFloorR", [(0, "#efe3d2"), (1, "#dcc8ae")]),
    lg("gWood", [(0, "#d99a5b"), (1, "#a8693a")]),
    lg("gPot", [(0, "#c98a5e"), (1, "#8a5a36")]),
])

# ---------------- layout (world coords; world zoom 1.2) ----------------
GX, GY, GS = 420, 1760, .8          # Golu standing on the roof floor
BUN = (810, 1640); BS = .64         # Bunny on her पीढ़ा
MI = (185, 1160); MS = .7           # Mithu on the clothes-pole
HAT = (MI[0] + 14 * MS, MI[1] - 250 * MS)
Z, X0, Y0 = 1.2, 90, 340
PAR_T, PAR_B = 1250, 1470           # parapet top / base
P1 = (650, PAR_T); P2 = (828, PAR_T)  # Peter (blue) / Paul (yellow) on the wall
TANK = (840, 960)                   # tank top (Paul's shy spot)
GARL = (498, 1198)                  # marigold loop on the drying line
BSC = 1.6                          # bird scale

# ---------------- set ----------------
def rooftop():
    sun_rays = "".join(f'<path d="M0,-96 L10,-122 L-10,-122Z" fill="#fff0b8" transform="rotate({a})"/>' for a in range(0, 360, 30))
    sun = (f'<g transform="translate(860,700) scale(.55)"><g id="sunY"><circle r="230" fill="url(#gGlowS)"/><g id="sunr">{sun_rays}</g><circle r="86" fill="url(#gSunG)"/>'
           '<path d="M-30,-8 q10,-10 20,0 M12,-8 q10,-10 20,0" stroke="#b5651d" stroke-width="7" fill="none" stroke-linecap="round"/>'
           '<path d="M-20,20 q20,18 40,0" stroke="#b5651d" stroke-width="7" fill="none" stroke-linecap="round"/>'
           '<ellipse cx="-46" cy="14" rx="12" ry="7" fill="#ff9a7a" opacity=".6"/><ellipse cx="46" cy="14" rx="12" ry="7" fill="#ff9a7a" opacity=".6"/></g></g>')
    # far neighbour rooftops + trees (blurred, lower contrast)
    far = ('<g filter="url(#fblurH)" opacity=".92">'
           '<circle cx="150" cy="1060" r="110" fill="url(#gTree)"/><circle cx="260" cy="1100" r="80" fill="url(#gTree)"/><circle cx="990" cy="1080" r="100" fill="url(#gTree)"/>'
           '<rect x="40" y="1100" width="300" height="200" fill="url(#gRoofA)"/><rect x="40" y="1090" width="300" height="18" fill="#d79a74"/>'
           '<rect x="330" y="1140" width="260" height="160" fill="url(#gRoofB)"/><rect x="330" y="1130" width="260" height="16" fill="#b79ccc"/>'
           '<rect x="580" y="1070" width="230" height="230" fill="url(#gRoofC)"/><rect x="580" y="1060" width="230" height="18" fill="#dcae5c"/>'
           '<rect x="800" y="1120" width="300" height="180" fill="url(#gRoofA)"/><rect x="800" y="1110" width="300" height="16" fill="#d79a74"/>'
           + "".join(f'<rect x="{x}" y="{y}" width="34" height="40" rx="6" fill="#9fcff3" opacity=".8"/>' for x, y in [(90, 1160), (170, 1160), (400, 1190), (640, 1120), (720, 1120), (880, 1170), (960, 1170)]) +
           '</g>')
    # water tank on a stand (behind the parapet, right)
    tx, ty = TANK
    tank = (f'<g id="tank"><rect x="{tx-70}" y="{ty+150}" width="14" height="{PAR_T-ty-150}" fill="#8a8aa0"/><rect x="{tx+56}" y="{ty+150}" width="14" height="{PAR_T-ty-150}" fill="#8a8aa0"/>'
            f'<rect x="{tx-80}" y="{ty+146}" width="160" height="14" rx="5" fill="#a0a0b8"/>'
            f'<rect x="{tx-78}" y="{ty+14}" width="156" height="136" rx="40" fill="url(#gTank)"/>'
            f'<path d="M{tx-76},{ty+60} H{tx+76} M{tx-76},{ty+104} H{tx+76}" stroke="#2a6fc0" stroke-width="5" opacity=".5"/>'
            f'<ellipse cx="{tx}" cy="{ty+16}" rx="78" ry="20" fill="#6fbaf0"/><ellipse cx="{tx}" cy="{ty+8}" rx="34" ry="12" fill="#2f86d8"/>'
            f'<ellipse cx="{tx-40}" cy="{ty+70}" rx="12" ry="40" fill="#fff" opacity=".35"/></g>')
    parapet = (f'<rect x="-20" y="{PAR_T+20}" width="1120" height="{PAR_B-PAR_T-20}" fill="url(#gPara)"/>'
               + "".join(f'<path d="M{x},{PAR_T+24} V{PAR_B}" stroke="#b86c46" stroke-width="3" opacity=".45"/>' for x in range(60, 1100, 150)) +
               "".join(f'<rect x="{x}" y="{PAR_T+80}" width="44" height="60" rx="20" fill="#a85e3e" opacity=".55"/>' for x in range(110, 1100, 150)) +
               f'<rect x="-20" y="{PAR_T-4}" width="1120" height="30" rx="8" fill="url(#gCapP)"/><rect x="-20" y="{PAR_T+22}" width="1120" height="6" fill="#b86c46" opacity=".4"/>'
               f'<rect x="-20" y="{PAR_B-6}" width="1120" height="12" fill="#b0704c" opacity=".6"/>')
    floor = (f'<rect x="-20" y="{PAR_B}" width="1120" height="560" fill="url(#gFloorR)"/>'
             + "".join(f'<path d="M{540 + (x-540)*0.55:.0f},{PAR_B+4} L{x},2000" stroke="#cdb69a" stroke-width="3" opacity=".55"/>' for x in range(-600, 1700, 180)) +
             "".join(f'<path d="M0,{y} H1080" stroke="#cdb69a" stroke-width="3" opacity=".5"/>' for y in (1540, 1640, 1780, 1950)) +
             '<ellipse cx="560" cy="1700" rx="520" ry="200" fill="#fff3c8" opacity=".35"/>')   # sun patch
    # drying line: pole (left, under Mithu) -> tank stand; two pegs + a small cloth
    line = (f'<path id="dline" d="M190,1206 Q480,1192 {tx-70},1196" stroke="#7a6a5a" stroke-width="4" fill="none"/>'
            '<g transform="translate(330,1222)"><rect x="-4" y="-10" width="8" height="18" rx="2" fill="#4cb35a"/><path d="M-30,6 h60 v54 l-10,-6 l-10,6 l-10,-6 l-10,6 l-10,-6 l-10,6Z" fill="#ff7a9a"/></g>'
            '<g transform="translate(480,1228)"><rect x="-4" y="-10" width="8" height="18" rx="2" fill="#ffb12a"/></g>')
    pole = (f'<ellipse cx="185" cy="{PAR_B+18}" rx="40" ry="10" fill="#6e6aa0" opacity=".25"/><rect x="175" y="{MI[1]+6}" width="20" height="{PAR_B+18-MI[1]-6}" rx="8" fill="url(#gWood)"/>'
            f'<rect x="155" y="{MI[1]+2}" width="60" height="16" rx="8" fill="#a8693a"/>')
    plant = (f'<g transform="translate(300,{PAR_B+6})"><ellipse cx="0" cy="8" rx="44" ry="9" fill="#6e6aa0" opacity=".22"/><path d="M-34,-44 L34,-44 L26,6 L-26,6Z" fill="url(#gPot)"/>'
             '<rect x="-38" y="-52" width="76" height="14" rx="6" fill="#b07a52"/>'
             '<g id="tulsi"><ellipse cx="0" cy="-92" rx="34" ry="42" fill="url(#gPlant)"/><ellipse cx="-22" cy="-70" rx="20" ry="18" fill="url(#gPlant)"/><ellipse cx="22" cy="-72" rx="20" ry="18" fill="url(#gPlant)"/>'
             '<circle cx="-8" cy="-120" r="5" fill="#ff8f1f"/><circle cx="10" cy="-112" r="4" fill="#ffc21c"/></g></g>')
    return (f'<rect y="-10" width="1080" height="1400" fill="url(#gSkyD)"/>{sun}'
            f'{cloud("cl0", 300, 860, .55)}{far}{tank}{line}{parapet}{floor}{plant}{pole}')

def bird(bid, body, wing, face_left=False):
    """glossy little bird, local origin = feet on the wall top. Parts: #bid-w wing, #bid-h head, #bid-bd body (puff)."""
    sx = -1 if face_left else 1
    return (f'<g transform="scale({sx * BSC},{BSC})"><ellipse cx="0" cy="2" rx="26" ry="5" fill="#6e6aa0" opacity=".22" class="bsh"/>'
            f'<path d="M-6,-6 l-4,8 M6,-6 l4,8" stroke="#e07a2a" stroke-width="4" stroke-linecap="round"/>'
            f'<g id="{bid}-bd"><path d="M-30,-30 L-56,-44 L-52,-26Z" fill="url(#{wing})"/>'
            f'<ellipse cx="-2" cy="-30" rx="32" ry="26" fill="url(#{body})"/><ellipse cx="6" cy="-24" rx="18" ry="16" fill="url(#gBelly)"/>'
            f'<g id="{bid}-w"><ellipse cx="-12" cy="-32" rx="20" ry="13" fill="url(#{wing})" transform="rotate(-18 -12 -32)"/>'
            f'<path d="M-26,-30 q10,6 22,2" stroke="#ffffff" stroke-width="3" fill="none" opacity=".5"/></g></g>'
            f'<g id="{bid}-h"><circle cx="20" cy="-58" r="20" fill="url(#{body})"/>'
            f'<path d="M36,-62 L52,-56 L36,-50Z" fill="#ff8a3a"/>'
            f'<circle cx="26" cy="-62" r="6.5" fill="#1d1d3a"/><circle cx="28" cy="-64" r="2.4" fill="#fff"/>'
            f'<ellipse cx="24" cy="-50" rx="6" ry="3.5" fill="#ff9ab0" opacity=".7"/>'
            f'<ellipse cx="12" cy="-72" rx="8" ry="4" fill="#fff" opacity=".55"/></g></g>')

def garland(s=1.0):
    """marigold loop (U shape, open at the top); 13 flowers along a half circle + 2 leaves."""
    fl = ""
    for i in range(13):
        a = math.radians(180 * i / 12); x = -46 * math.cos(a); y = 46 * math.sin(a)
        g = "gMari" if i % 2 == 0 else "gMari2"
        fl += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="11" fill="url(#{g})" stroke="#d86a00" stroke-width="1.5"/><circle cx="{x-2:.1f}" cy="{y-3:.1f}" r="3" fill="#fff6c0" opacity=".8"/>'
    lv = ('<path d="M-46,-2 q-14,-14 -4,-24 q10,10 4,24Z" fill="#4cb35a"/><path d="M46,-2 q14,-14 4,-24 q-10,10 -4,24Z" fill="#4cb35a"/>')
    return f'<g transform="scale({s})">{lv}{fl}</g>'

def pidha(x, y, w=150):
    return (f'<g><ellipse cx="{x}" cy="{y+56}" rx="{w*.62:.0f}" ry="12" fill="#6e6aa0" opacity=".25"/>'
            f'<rect x="{x-w/2+14:.0f}" y="{y+8}" width="16" height="48" rx="6" fill="#8a5a30"/><rect x="{x+w/2-30:.0f}" y="{y+8}" width="16" height="48" rx="6" fill="#8a5a30"/>'
            f'<rect x="{x-w/2:.0f}" y="{y-6}" width="{w}" height="24" rx="10" fill="url(#gWood)"/><path d="M{x-w/2+14:.0f},{y+2} h{w-28}" stroke="#f0c088" stroke-width="4" opacity=".7"/></g>')

WORDS = [
    ("wMon", ["आज सोमवार!"], ["Monday!"], "#c2185b", ""),
    ("wTwo", ["दो चिड़ियाँ!"], ["Two birds!"], "#1565c0", ""),
    ("wSing", ["चलो, गाएँ!"], ["Let's sing!"], "#6a1fc2", ""),
    ("wV1", ["दो नन्ही चिड़ियाँ, दीवार पर बैठीं!"], ["Two little birds sit on the wall!"], "#e65100", ""),
    ("wV2", ["उड़ जाओ, चिड़िया!"], ["Fly away, little bird!"], "#0277bd", ""),
    ("wV3", ["वापस आओ, चिड़िया!"], ["Come back, little bird!"], "#2e7d32", ""),
    ("wE1", ["दीवार पर दो चिड़ियाँ"], ["Two little dicky birds", "sitting on a wall,"], "#e65100", " sm"),
    ("wE2", ["नीला पीटर, पीला पॉल"], ["One named Peter,", "one named Paul."], "#6a1fc2", " sm"),
    ("wE3", ["उड़ जाओ!"], ["Fly away, Peter!", "Fly away, Paul!"], "#0277bd", " sm"),
    ("wE4", ["वापस आओ!"], ["Come back, Peter!", "Come back, Paul!"], "#2e7d32", " sm"),
    ("wWhere", ["पीली चिड़िया कहाँ गई?"], ["Where is the yellow bird?"], "#c2185b", ""),
    ("wLoud", ["वापस आओ!!"], ["Come back!!"], "#d84315", ""),
    ("wTurn", ["मेरी बारी?"], ["My turn?"], "#00838f", ""),
    ("wSoft", ["धीरे से!"], ["Softly!"], "#00838f", ""),
    ("wBunny", ["वापस आओ, नन्ही चिड़िया!"], ["Come back, little bird!"], "#2e7d32", ""),
    ("wHat", ["फूलों की टोपी!"], ["Flower hat!"], "#e65100", ""),
    ("wQuiet", ["धीरे बोलो!"], ["Speak softly!"], "#00838f", ""),
    ("wYou", ["अब तुम करो!"], ["Your turn!"], "#c2185b", ""),
    ("wBye", ["कल फिर मिलेंगे!"], ["See you tomorrow!"], "#6a1fc2", ""),
]
PILLS = [("चिड़िया", "Bird", "#1565c0"), ("उड़ जाओ", "Fly away", "#0277bd"), ("वापस आओ", "Come back", "#2e7d32")]
def overlays():
    w = '<div class="badge">गोलू की कविता #17 · Golu\'s Rhymes</div>'
    for i, his, ens, hc, cls in WORDS:
        w += (f'<div class="word{cls}" id="{i}"><div class="card">' + "".join(f'<div class="hi" style="color:{hc}">{h}</div>' for h in his)
              + "".join(f'<div class="en" style="color:#1565c0">{e}</div>' for e in ens) + '</div></div>')
    w += '<div class="pills" id="pills">' + "".join(f'<div class="pill" id="pl{k}"><div class="ph" style="color:{c}">{h}</div><div class="pe">{e}</div></div>' for k, (h, e, c) in enumerate(PILLS)) + '</div>'
    return w

# Mithu's hat #52 = the MARIGOLD loop worn as a flower headband (arc over the crown, touching the head — never floating)
HATG = f'<g id="m-hat"><g transform="translate(6,-196) rotate(158) scale(1.0)">{garland()}</g></g>'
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

# ---- birds: position by attr transform on #pbX (world), flap while flying
POS = {"b1": list(P1), "b2": list(P2)}
def bmove(b, t, p, d=.6, mid=None, ease_in="power2.out", ease_out="power2.in"):
    """fly bird b from its current position to p (via mid), wings flapping."""
    p0 = tuple(POS[b])
    mid = mid or ((p0[0] + p[0]) / 2, min(p0[1], p[1]) - 90)
    tl(f'tl.fromTo("#p{b}",{{attr:{{transform:"translate({p0[0]:.0f},{p0[1]:.0f})"}}}},{{attr:{{transform:"translate({mid[0]:.0f},{mid[1]:.0f})"}},duration:{d/2:.3f},ease:"{ease_in}",immediateRender:false}},{f(t)});')
    tl(f'tl.fromTo("#p{b}",{{attr:{{transform:"translate({mid[0]:.0f},{mid[1]:.0f})"}}}},{{attr:{{transform:"translate({p[0]:.0f},{p[1]:.0f})"}},duration:{d/2:.3f},ease:"{ease_out}",immediateRender:false}},{f(t+d/2)});')
    n = max(2, int(d / .08)); n += n % 2
    tl(f'tl.fromTo("#{b}-w",{{rotation:0}},{{rotation:-70,svgOrigin:"-4 -34",duration:.04,yoyo:true,repeat:{n-1},ease:"sine.inOut",immediateRender:false}},{f(t)});')
    POS[b] = list(p)
def bhop(b, t, h=22):
    tl(f'tl.fromTo("#f{b}",{{y:0}},{{y:{-h},duration:.12,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def bflip(b, t, sx):
    tl(f'tl.to("#f{b}",{{scaleX:{sx},svgOrigin:"0 0",duration:.14,ease:"power2.inOut"}},{f(t)});')
def bbob(b, t0, t1, a=6):
    n = max(1, int((t1 - t0) / BEAT))
    tl(f'tl.fromTo("#{b}-h",{{rotation:{-a}}},{{rotation:{a},svgOrigin:"10 -40",duration:{BEAT},yoyo:true,repeat:{n-1},ease:"sine.inOut",immediateRender:false}},{f(t0)}); tl.to("#{b}-h",{{rotation:0,svgOrigin:"10 -40",duration:.2}},{f(t0+n*BEAT)});')
OFF_L = (-150, 860); OFF_R = (1250, 860)

def build():
    tl('gsap.set(".word",{opacity:0,scale:.3}); gsap.set(".spk",{opacity:0}); gsap.set(".pill",{opacity:0}); gsap.set("#pills",{opacity:0});')
    tl('gsap.set("#g-trunk",{svgOrigin:"0 -352",rotation:-30}); gsap.set("#g-ear",{svgOrigin:"-90 -380"}); gsap.set("#g-ear2",{svgOrigin:"90 -380"});')
    tl('gsap.set("#b-earL",{svgOrigin:"-40 -300"}); gsap.set("#b-earR",{svgOrigin:"44 -300"}); gsap.set("#cam",{transformOrigin:"0px 0px"});')
    tl('gsap.set("#m-hat",{opacity:0}); gsap.set("#b-stars",{opacity:0}); gsap.set("#fgarl",{opacity:0});')
    nb = int(DUR / BEAT)
    tl(f'tl.to("#g-body",{{scaleY:.955,scaleX:1.022,svgOrigin:"0 0",duration:{BEAT/2},yoyo:true,repeat:{nb*2-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#g-head",{{y:8,rotation:2,svgOrigin:"0 -240",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.1);')
    tl(f'tl.to("#m-wing",{{rotation:-6,svgOrigin:"-24 -140",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#mbob",{{y:-8,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.2);')
    tl(f'tl.to("#b-head",{{rotation:3,svgOrigin:"0 -150",duration:{BEAT},yoyo:true,repeat:{nb-3},ease:"sine.inOut"}},0.15);')
    tl(f'tl.to("#sunr",{{rotation:30,svgOrigin:"0 0",duration:{DUR},ease:"none"}},0);')
    tl(f'tl.fromTo("#cl0",{{x:0}},{{x:50,duration:{DUR},ease:"none"}},0);')
    tl(f'tl.fromTo("#tulsi",{{rotation:-2}},{{rotation:2,transformOrigin:"50% 100%",duration:1.4,yoyo:true,repeat:{int(DUR/1.4)},ease:"sine.inOut"}},0);')
    tl(f'tl.fromTo("#lgarl",{{rotation:-4}},{{rotation:4,svgOrigin:"0 -6",duration:1.2,yoyo:true,repeat:{int(DUR/1.2)},ease:"sine.inOut"}},0);')

    # ===== HOOK: the two birds drop onto the wall (frame 1 = mid-air above the wall), Mithu speaks at once
    tl('gsap.set("#gwrap .pup",{x:10,y:-12}); gsap.set(".bpup",{x:-12,y:-8}); gsap.set(".mpup",{x:5,y:2});')
    tl('gsap.set("#wMon",{opacity:1,scale:.92}); tl.to("#wMon",{scale:1,duration:.3,ease:"back.out(3)"},0.02);')
    for b, p, dt in (("b1", P1, 0.0), ("b2", P2, .08)):
        tl(f'gsap.set("#p{b}",{{attr:{{transform:"translate({p[0]},{p[1]-140})"}}}});')
        tl(f'tl.fromTo("#p{b}",{{attr:{{transform:"translate({p[0]},{p[1]-140})"}}}},{{attr:{{transform:"translate({p[0]},{p[1]})"}},duration:.26,ease:"power2.in",immediateRender:false}},{f(.001+dt)});')
        tl(f'tl.fromTo("#{b}-w",{{rotation:-60}},{{rotation:0,svgOrigin:"-4 -34",duration:.05,yoyo:true,repeat:4,immediateRender:false}},{f(.001+dt)}); tl.to("#{b}-w",{{rotation:0,svgOrigin:"-4 -34",duration:.05}},{f(.27+dt)});')
        tl(f'tl.fromTo("#{b}-bd",{{scaleY:1}},{{scaleY:.82,scaleX:1.1,svgOrigin:"0 0",duration:.07,yoyo:true,repeat:1,immediateRender:false}},{f(.27+dt)});')
    mtalk("h1"); mlook(5, .1, 2)
    ears(.3, -10, .3)
    word_out("wMon", END("h1") + .05)
    # g1 delighted; kids k0
    card("wTwo", CUE["g1"], END("k0") + .15); look(13, CUE["g1"], -10); happy(CUE["g1"] + .25, END("g1") + .1)
    trunk(-50, CUE["g1"], .3); g_hop(CUE["g1"] + .1, 22); blook(-8, CUE["g1"], -8)
    bhop("b1", CUE["k0"] + .1, 18); bhop("b2", CUE["k0"] + .3, 18); trunk(-30, END("k0"), .3, "sine.inOut")
    garm("L", 80, END("k0"), .25); garm("R", -80, END("k0") + .06, .25); garm("L", 0, T["song"] + .3, .3, "power2.inOut"); garm("R", 0, T["song"] + .36, .3, "power2.inOut")
    # ===== HINDI VERSE (Golu sings; birds act)
    for lid, wid, t1 in (("v1", "wV1", END("v1")), ("v2", "wV2", END("m2")), ("v3", "wV3", END("v3"))):
        card(wid, CUE[lid], t1 + .15)
    sing_sway(CUE["v1"], END("v3"), 4); bsway(CUE["v1"], END("v3"), 4)
    look(13, CUE["v1"], -10); trunk(-46, CUE["v1"], .3, "power2.out"); bbob("b1", CUE["v1"], END("v1")); bbob("b2", CUE["v1"] + .25, END("v1"))
    tv = CUE["v2"] + D["v2"] * .2
    bmove("b1", tv, OFF_L, .7, (P1[0] - 260, 1020)); bmove("b2", tv + .1, OFF_R, .7, (P2[0] + 160, 1020))
    look(6, tv, -16); blook(-4, tv, -8); mlook(5, tv, -5); trunk(-60, tv, .3)
    mtalk("m2"); tl(f'tl.to("#m-wing",{{rotation:-30,svgOrigin:"-24 -140",duration:.12,yoyo:true,repeat:5}},{f(CUE["m2"])});')
    tr = CUE["v3"] + D["v3"] * .2
    bmove("b1", tr, P1, .7, (P1[0] - 260, 1020)); bmove("b2", tr + .1, P2, .7, (P2[0] + 160, 1020))
    look(13, tr + .3, -10); trunk(-30, tr, .3, "sine.inOut"); happy(END("v3") - .3, END("v3") + .4)
    # ===== ENGLISH VERSE (kids)
    for lid, wid in (("e1", "wE1"), ("e2", "wE2"), ("e3", "wE3"), ("e4", "wE4")):
        card(wid, CUE[lid], END(lid) + .1)
    sing_sway(CUE["e1"], END("e2"), 5); bsway(CUE["e1"], END("e4"), 6)
    bbob("b1", CUE["e1"], END("e1"), 8); bbob("b2", CUE["e1"] + .25, END("e1"), 8)
    bhop("b1", CUE["e2"] + D["e2"] * .25, 26); bhop("b2", CUE["e2"] + D["e2"] * .75, 26)
    look(11, CUE["e2"] + D["e2"] * .2, -10); look(13, CUE["e2"] + D["e2"] * .7, -10)
    t3a, t3b = CUE["e3"] + D["e3"] * .2, CUE["e3"] + D["e3"] * .65
    bmove("b1", t3a, OFF_L, .8, (P1[0] - 200, 980)); bmove("b2", t3b, OFF_R, .8, (P2[0] + 200, 980))
    look(-6, t3a + .2, -14); look(13, t3b + .2, -14); mlook(-5, t3a + .2, -5); mlook(5, t3b + .2, -5)
    t4a, t4b = CUE["e4"] + D["e4"] * .2, CUE["e4"] + D["e4"] * .7
    bmove("b1", t4a, P1, .8, (P1[0] - 200, 980)); bmove("b2", t4b, TANK, .7, (TANK[0] + 140, 860))
    look(13, t4a + .4, -10); look(13, t4b + .4, -14)
    garm("L", 60, CUE["e3"], .25); garm("L", 0, CUE["e4"], .3, "power2.inOut"); garm("R", -60, CUE["e4"], .25); garm("R", 0, END("e4") + .2, .3, "power2.inOut")
    # ===== WHERE IS PAUL?  (he sits on the tank top, small and shy)
    tl(f'tl.set("#g-worry",{{opacity:1}},{f(CUE["g3"])}); tl.set("#g-brow",{{opacity:0}},{f(CUE["g3"])});')
    card("wWhere", CUE["g3"], END("m3") + .1); look(0, CUE["g3"], -6); look(13, CUE["g3"] + .6, -16)
    tl(f'tl.fromTo("#lean",{{attr:{{transform:"rotate(0)"}}}},{{attr:{{transform:"rotate(-4)"}},duration:.3,yoyo:true,repeat:1,immediateRender:false}},{f(CUE["g3"])});')
    mtalk("m3"); mlook(5, CUE["m3"], -5); tl(f'tl.to("#m-wing",{{rotation:-40,svgOrigin:"-24 -140",duration:.15,yoyo:true,repeat:3}},{f(CUE["m3"])});')
    # g4 LOUD call: stands in place, trunk cupped up; Paul puffs up and turns away (head only + flip)
    g4 = CUE["g4"]
    card("wLoud", g4, END("g4") + .25)
    trunk(-80, g4 - .05, .15); tl(f'tl.fromTo("#gsq",{{scaleY:1}},{{scaleY:1.06,scaleX:.97,svgOrigin:"0 0",duration:.15,yoyo:true,repeat:1,immediateRender:false}},{f(g4)});')
    tl(f'tl.fromTo("#shout",{{opacity:0,scale:.4}},{{opacity:1,scale:1.1,svgOrigin:"0 0",duration:.2,immediateRender:false}},{f(g4+.05)}); tl.to("#shout",{{opacity:0,duration:.3}},{f(END("g4")+.1)});')
    sh = T["shy"]
    tl(f'tl.to("#b2-bd",{{scale:1.18,svgOrigin:"0 -30",duration:.15,ease:"back.out(2)"}},{f(sh)});')
    tl(f'tl.set("#b2L",{{opacity:0}},{f(sh+.15)}); tl.set("#b2R",{{opacity:1}},{f(sh+.15)}); tl.set("#b2r-bd",{{scale:1.18,svgOrigin:"0 -30"}},{f(sh+.15)}); tl.set("#b2-bd",{{scale:1,svgOrigin:"0 -30"}},{f(sh+.16)});')   # turns away (faces right, away from the cast) — swap, never a negative scale (f3d turns it black)
    tl(f'tl.to("#b2r-h",{{rotation:14,svgOrigin:"10 -40",duration:.2}},{f(sh+.2)}); tl.to("#b2r-bd",{{scale:1,svgOrigin:"0 -30",duration:.3}},{f(sh+.9)});')
    ears(END("g4") + .1, 18, .3); trunk(-30, END("g4") + .1, .3, "power2.inOut"); look(4, END("g4") + .2, 4)   # small oops
    ears(END("g4") + .7, 0, .3); look(13, END("g4") + .8, -14)
    # ===== PATIENCE: Bunny taps twice, paw up, waits for two nods
    ft = T["taps"]
    for j in range(2):
        tl(f'tl.fromTo("#b-foot",{{rotation:0}},{{rotation:-14,svgOrigin:"10 -8",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(ft+j*.2)});')
    barm("R", -110, CUE["b1"], .25); blook(-12, CUE["b1"], -4)
    tl(f'tl.to("#b-armR",{{rotation:-122,svgOrigin:"60 -148",duration:.14,yoyo:true,repeat:3,ease:"sine.inOut"}},{f(CUE["b1"]+.3)});')
    card("wTurn", CUE["b1"], END("b1") + .3); look(13, CUE["b1"], 2)
    g5 = CUE["g5"]
    tl(f'tl.set("#g-worry",{{opacity:0}},{f(g5-.5)}); tl.set("#g-brow",{{opacity:1}},{f(g5-.5)});')
    g_nod(g5 - .5); g_nod(g5 - .15); barm("R", 0, g5 + .3, .25, "power2.inOut"); happy(g5, END("g5")); card("wSoft", g5, END("g5") + .15)
    # b2: Bunny calls softly, paws open low; Paul perks up, takes the marigold loop, brings it to Mithu, lands home
    card("wBunny", CUE["b2"], END("b2") + .3)
    barm("L", 50, CUE["b2"], .3, "power2.out"); barm("R", -50, CUE["b2"] + .05, .3, "power2.out"); blook(10, CUE["b2"], -10)
    tl(f'tl.fromTo("#bsiti",{{attr:{{transform:"rotate(0)"}}}},{{attr:{{transform:"rotate(-5)"}},duration:.4,yoyo:true,repeat:1,ease:"sine.inOut",immediateRender:false}},{f(CUE["b2"])});')
    pk = T["perk"]
    tl(f'tl.set("#b2R",{{opacity:0}},{f(pk)}); tl.set("#b2L",{{opacity:1}},{f(pk)}); tl.fromTo("#fb2",{{y:0}},{{y:-14,duration:.1,yoyo:true,repeat:1,immediateRender:false}},{f(pk+.05)});')
    gr, ht, hm = T["grab"], T["hat"], T["home"]
    gp = (GARL[0] + 6, GARL[1] - 10)
    bmove("b2", pk + .15, gp, gr - pk - .15, (700, 880))
    tl(f'tl.set("#lgarl",{{opacity:0}},{f(gr)}); tl.set("#fgarl",{{opacity:1,attr:{{transform:"translate({GARL[0]},{GARL[1]})"}}}},{f(gr)});')
    tl(f'tl.fromTo("#dline",{{y:0}},{{y:8,duration:.12,yoyo:true,repeat:1,immediateRender:false}},{f(gr)});')
    hx, hy = MI[0] + 6 * MS, MI[1] - 196 * MS
    bmove("b2", gr + .05, (hx + 30, hy - 90), ht - gr - .05, (420, 900))
    # garland hangs from the beak (local below the bird) while flying, then rotates onto Mithu's head
    tl(f'tl.fromTo("#fgarl",{{attr:{{transform:"translate({GARL[0]},{GARL[1]}) rotate(0) scale(1)"}}}},{{attr:{{transform:"translate(420,{900+4}) rotate(0) scale(1)"}},duration:{(ht-gr)/2:.3f},ease:"power2.out",immediateRender:false}},{f(gr+.05)});')
    tl(f'tl.fromTo("#fgarl",{{attr:{{transform:"translate(420,{900+4}) rotate(0) scale(1)"}}}},{{attr:{{transform:"translate({hx:.1f},{hy:.1f}) rotate(158) scale({MS/.85:.3f})"}},duration:{(ht-gr)/2:.3f},ease:"power2.in",immediateRender:false}},{f(gr+.05+(ht-gr)/2)});')
    tl(f'tl.set("#fgarl",{{opacity:0}},{f(ht+.02)}); tl.set("#m-hat",{{opacity:1}},{f(ht+.02)});')
    tl(f'tl.fromTo("#m-all",{{scaleY:1}},{{scaleY:.88,svgOrigin:"0 0",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(ht+.02)});')
    sparkle_at(0, ht); mlook(3, ht - .7, -5); look(-10, ht - .8, -16)
    bmove("b2", ht + .05, P2, hm - ht - .05, (480, 960))
    bhappy(CUE["b2"] + D["b2"], hm + .6); look(13, hm - .2, -10)
    mtalk("m5"); card("wHat", CUE["m5"], END("m5") + .12); mlook(3, CUE["m5"], 4)
    tl(f'tl.to("#mbody",{{scale:1.06,svgOrigin:"0 -100",duration:.25,yoyo:true,repeat:1,ease:"sine.inOut"}},{f(CUE["m5"])});')
    look(-13, CUE["m5"], -6); happy(CUE["m5"] + .3, END("m5"))
    # g6 lesson + m6
    card("wQuiet", CUE["g6"], END("m6") + .12); look(0, CUE["g6"], 2); happy(CUE["g6"] + .2, END("g6"))
    trunk(-14, CUE["g6"], .35, "power2.out"); trunk(-30, END("g6"), .3, "sine.inOut")
    bbob("b1", CUE["g6"], END("m6"), 5); bbob("b2", CUE["g6"] + .25, END("m6"), 5)
    mtalk("m6"); mlook(4, CUE["m6"], 2)
    # ===== RECAP: birds act each word
    onr = onsets("g7", 3); onk = onsets("k3", 3)
    pills(onr[0] - .05, END("k3") - .1, onr)
    for t in onr: tl(f'tl.fromTo("#gsq",{{scaleY:1}},{{scaleY:.94,scaleX:1.03,svgOrigin:"0 0",duration:.13,yoyo:true,repeat:1,immediateRender:false}},{f(t)});')
    look(0, CUE["g7"], -10); happy(onr[2], onr[2] + .6)
    pill_hl(onk)
    for b in ("b1", "b2"):
        bhop(b, onr[0], 16); bhop(b, onk[0], 16)
        for t in (onr[1], onk[1]):
            tl(f'tl.fromTo("#f{b}",{{y:0}},{{y:-90,duration:.3,ease:"power2.out",immediateRender:false}},{f(t)});')
            tl(f'tl.fromTo("#{b}-w",{{rotation:0}},{{rotation:-70,svgOrigin:"-4 -34",duration:.04,yoyo:true,repeat:7,ease:"sine.inOut",immediateRender:false}},{f(t)});')
        for t in (onr[2], onk[2]):
            tl(f'tl.to("#f{b}",{{y:0,duration:.3,ease:"power2.in"}},{f(t)});')
            tl(f'tl.fromTo("#{b}-w",{{rotation:0}},{{rotation:-60,svgOrigin:"-4 -34",duration:.04,yoyo:true,repeat:5,ease:"sine.inOut",immediateRender:false}},{f(t)});')
    # ===== VIEWER: your turn — birds fly up and come back, then a pause
    card("wYou", CUE["x1"], CUE["x2"] - .05); look(0, CUE["x1"], 4)
    xa, xb = CUE["x1"] + D["x1"] * .45, CUE["x1"] + D["x1"] * .78
    bmove("b1", xa, (P1[0] - 40, 980), .5, (P1[0] - 30, 1100), "power2.out", "power2.out"); bmove("b2", xa + .06, (P2[0] + 40, 980), .5, (P2[0] + 30, 1100), "power2.out", "power2.out")
    bmove("b1", xb, P1, .5, (P1[0] - 30, 1080), "power2.in", "power2.out"); bmove("b2", xb + .06, P2, .5, (P2[0] + 30, 1080), "power2.in", "power2.out")
    garm("L", 100, xa, .2); garm("R", -100, xa + .05, .2); garm("L", 0, xb, .25, "power2.inOut"); garm("R", 0, xb + .05, .25, "power2.inOut")
    tl(f'tl.fromTo("#rgolu",{{scale:1}},{{scale:1.04,svgOrigin:"0 0",duration:.3,ease:"power2.out",immediateRender:false}},{f(T["pause"])}); tl.to("#rgolu",{{scale:1,svgOrigin:"0 0",duration:.3,ease:"power2.inOut"}},{f(CUE["x2"]-.1)});')
    # bye
    by = CUE["x2"]
    word_in("wBye", by); word_out("wBye", DUR - .62)
    happy(by + .05, END("x3")); garm("R", -85, by + .1, .2); tl(f'tl.to("#g-armR",{{rotation:-65,svgOrigin:"128 -226",duration:.16,yoyo:true,repeat:5}},{f(by+.3)});')
    garm("R", 0, by + 1.4, .25, "power2.inOut")
    barm("R", -110, by + .15, .2); tl(f'tl.to("#b-armR",{{rotation:-95,svgOrigin:"60 -148",duration:.15,yoyo:true,repeat:3}},{f(by+.35)});'); barm("R", 0, by + 1.1, .3, "power2.inOut")
    bhappy(CUE["x3"], END("x3"))
    # ===== LOOP: birds rise to their frame-1 spot above the wall, hat fades, garland back on the line, frame-1 card
    lp = DUR - .5
    for b, p in (("b1", P1), ("b2", P2)):
        tl(f'tl.fromTo("#p{b}",{{attr:{{transform:"translate({p[0]},{p[1]})"}}}},{{attr:{{transform:"translate({p[0]},{p[1]-140})"}},duration:.45,ease:"power2.out",immediateRender:false}},{f(lp)});')
        tl(f'tl.fromTo("#{b}-w",{{rotation:0}},{{rotation:-70,svgOrigin:"-4 -34",duration:.04,yoyo:true,repeat:9,ease:"sine.inOut",immediateRender:false}},{f(lp)}); tl.set("#{b}-w",{{rotation:-60}},{f(DUR-.04)});')
    tl(f'tl.to("#m-hat",{{opacity:0,duration:.3}},{f(lp)}); tl.to("#lgarl",{{opacity:1,duration:.3}},{f(lp)});')
    look(10, lp, -12); blook(-12, lp, -8); mlook(5, lp, 2); trunk(-30, lp, .3, "power2.inOut")
    word_in("wMon", DUR - .45)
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
    golu = (f'<ellipse cx="{GX}" cy="{GY+8}" rx="150" ry="20" fill="#6e6aa0" opacity=".25"/>'
            f'<g id="pgolu" transform="translate({GX},{GY}) scale({GS})"><g id="rgolu"><g id="lean" transform="rotate(0)"><g id="gsq"><g id="gwrap" filter="url(#f3d)">{GOLU}</g></g></g></g></g>')
    bunny = (f'<g id="pbunny" transform="translate({BUN[0]},{BUN[1]}) scale({BS})"><g id="dbunny"><g id="rbunny"><g id="bsiti" transform="rotate(0)">'
             f'<g filter="url(#f3d)">{BUNNY}</g></g></g></g></g>')
    birds = (f'<g id="pb1" transform="translate({P1[0]},{P1[1]})"><g id="fb1"><g filter="url(#f3d)">{bird("b1", "gBlue", "gBlueW")}</g></g></g>'
             f'<g id="pb2" transform="translate({P2[0]},{P2[1]})"><g id="fb2"><g id="b2L" filter="url(#f3d)">{bird("b2", "gYel", "gYelW", True)}</g><g id="b2R" opacity="0" filter="url(#f3d)">{bird("b2r", "gYel", "gYelW")}</g></g></g>')
    shout = ('<g transform="translate(612,1350)"><g id="shout" opacity="0">'
             '<path d="M0,0 l40,-30 M6,24 l52,-4 M0,48 l40,30" stroke="#ff7043" stroke-width="10" stroke-linecap="round"/></g></g>')
    svg = f'''<svg id="world" viewBox="0 0 1080 1920" width="1080" height="1920" xmlns="http://www.w3.org/2000/svg">
<defs>{defs}<filter id="fblurH" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="5"/></filter></defs>
<g transform="translate({-X0*Z:.1f},{-Y0*Z:.1f}) scale({Z})">
{rooftop()}
<g transform="translate({GARL[0]},{GARL[1]})"><g id="lgarl">{garland(.85)}</g></g>
{mithu}
{birds}
{golu}
{pidha(BUN[0], BUN[1] + 6, 160)}
{bunny}
{shout}
<g id="fgarl" opacity="0" transform="translate({GARL[0]},{GARL[1]})">{garland(.85)}</g>
<rect id="warm" x="0" y="0" width="1200" height="2400" fill="#ffb86b" opacity=".08" style="mix-blend-mode:screen"/>
{sparkle("sp0", MI[0] + 12 * MS, MI[1] - 206 * MS, .9)}
</g>
</svg>'''
    css = """
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-latin-800-normal.woff2) format("woff2");font-weight:800}
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-devanagari-800-normal.woff2) format("woff2");font-weight:800;unicode-range:U+0900-097F,U+1CD0-1CF9,U+200C-200D,U+20A8,U+20B9,U+25CC,U+A830-A839,U+A8E0-A8FF}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#bfe3f5}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Baloo2,sans-serif}
#cam{position:absolute;inset:0}
#punch{position:absolute;inset:0;transform-origin:50% 60%}
#world{position:absolute;inset:0}
#ovl{position:absolute;inset:0}
.word{position:absolute;left:120px;width:780px;top:384px;text-align:center;line-height:1.08;white-space:nowrap}
.word .card{display:inline-block;background:rgba(255,246,232,.9);border-radius:48px;padding:8px 36px 14px}
.word .hi{font-size:100px;font-weight:800;-webkit-text-stroke:16px #fff;paint-order:stroke fill;text-shadow:0 10px 0 rgba(20,20,60,.22)}
.word .en{font-size:66px;font-weight:800;-webkit-text-stroke:14px #fff;paint-order:stroke fill;margin-top:4px;text-shadow:0 8px 0 rgba(20,20,60,.22)}
.word.sm .hi{font-size:80px}
.word.sm .en{font-size:58px;margin-top:0}
.badge{position:absolute;top:296px;left:120px;padding:10px 24px;border-radius:40px;background:rgba(255,255,255,.94);color:#1565c0;font-size:34px;font-weight:800;box-shadow:0 6px 0 rgba(20,20,60,.2)}
.pills{position:absolute;left:120px;width:780px;top:400px;display:flex;justify-content:center;gap:12px}
.pill{width:252px;background:rgba(255,255,255,.95);border-radius:36px;padding:6px 4px 10px;text-align:center;box-shadow:0 6px 0 rgba(20,20,60,.2)}
.pill .ph{font-size:62px;font-weight:800;line-height:1.1}
.pill .pe{font-size:44px;font-weight:800;color:#1565c0;line-height:1.05}
"""
    fit = """
function fitWords(){ document.querySelectorAll('.word .card > div, .pill > div').forEach(function(el){
  var lim = el.parentNode.classList.contains('pill') ? 236 : 700;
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
