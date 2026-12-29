"""Golu & Dost Ep 62 — गोलू की पहेली #13: कौन-सा अंग? | Which Body Part? (NEW zoom-out PHOTO riddle).
Set: the Ep58 LANE at winter golden hour (sandy lane behind a picket fence, haystack right, lilac hills, low sun).
Mithu's round pastel TOY CAMERA sits on a little shelf beside his post: he pecks it -> क्लिक! + soft flash -> a Polaroid
pops up in the sky with an EXTREME close-up of a body part (a live, magnified <use> of the real character) -> clue -> pause ->
the photo zooms out on 4 beat-steps -> reveal. Rounds: Golu's trunk = नाक (Golu models; trumpet blows Golu's yellow MITTEN onto
Mithu = hat #55) -> Bunny's ears = कान (Bunny: "मेरी बारी?", waits, two nods, her ears twitch with the photo) -> Golu's eyes = आँखें
(viewer round) -> recap pairs -> lesson pairs सूँघो/सुनो/देखो -> bye -> loop (click, trunk photo back = frame 1).
usage: python3 gen_episode.py <project dir>"""
import json, math, sys, os
PROJ = sys.argv[1]; BEAT = 0.5
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import props58 as P
import props62 as Q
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

def lg(id_, stops, x2=0, y2=1):
    return f'<linearGradient id="{id_}" x1="0" y1="0" x2="{x2}" y2="{y2}">' + "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops) + '</linearGradient>'

defs = ns["defs"] + F3D + P.DEFS + Q.DEFS + "".join([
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
    rg("gHillG1", [(0, "#e3cdea"), (1, "#bfa3d6")], "40%", "20%", "80%"),
    rg("gHillG2", [(0, "#d6c0e6"), (1, "#a98fcc")], "60%", "20%", "80%"),
    rg("gTree", [(0, "#a8dc8a"), (.6, "#6dbb5e"), (1, "#3f8f45")], "40%", "30%", "80%"),
    rg("gBigCl", [(0, "#ffffff"), (.6, "#fff4ea"), (1, "#f2d6cc")], "40%", "30%", "80%"),
    lg("gSkyGH", [(0, "#8fbde8"), (.5, "#cfd9ef"), (.78, "#f8d8c6"), (1, "#ffe6c2")]),
    lg("gHazeG", [(0, "#ffe2c400"), (.5, "#ffe2c4aa"), (1, "#ffe2c400")]),
    lg("gLaneS", [(0, "#f1dcb4"), (1, "#dcc08e")]),
    lg("gNear", [(0, "#d9c79a"), (1, "#c2a878")]),
    lg("gGrass", [(0, "#b7d27a"), (1, "#8fb45a")]),
    lg("gWood", [(0, "#d99a5b"), (1, "#a8693a")]),
    lg("gPicket", [(0, "#f6d2a0"), (1, "#d49a62")], 1, 0),
    lg("gHutW", [(0, "#f6e2c4"), (1, "#e2c29a")]),
])

# ---------------- layout (world coords; the world group is zoomed Z about X0,Y0) ----------------
GX, GY, GS = 300, 1840, .9
BUN = (730, 1700); BS = .62
MI = (150, 1262); MS = .7
HATL = (14, -236)                     # mitten hat (cuff centre) in Mithu-local coords
HAT = (MI[0] + HATL[0] * MS, MI[1] + HATL[1] * MS)
FENCE_Y = 1452
HAY = (905, 1402)
MIT0 = (583, 1384)                    # Golu's mitten resting on the fence rail between two pickets
CAMP = (224, 1252)                    # toy camera (bottom centre) on the shelf right of Mithu's post
CLOUDB = (790, 900)
Z, X0, Y0 = 1.18, 60, 250
def SC(x, y): return ((x - X0) * Z, (y - Y0) * Z)

# Polaroid (screen coords)
PX0, PY0, PW, PH = 250, 356, 580, 660          # frame
WX0, WY0, WW, WH = 274, 380, 532, 420          # photo window
WC = (WX0 + WW / 2, WY0 + WH / 2)
# photo subjects: (use, centre px,py in the subject's local coords, scale)
SHOT = {
    "trunk": ("G", 58, -276, 3.2),
    "golu": ("G", 0, -330, .6),
    "ears": ("B", 2, -414, 2.2),
    "bunny": ("B", 0, -236, .8),
    "eyes": ("G", 0, -404, 2.2),
}

# ---------------- set (from Ep58) ----------------
def lane_set():
    sun_rays = "".join(f'<path d="M0,-96 L10,-122 L-10,-122Z" fill="#fff0b8" transform="rotate({a})"/>' for a in range(0, 360, 30))
    sun = (f'<g transform="translate(600,1040) scale(.62)"><circle r="260" fill="url(#gGlowS)"/><g id="sunr">{sun_rays}</g><circle r="86" fill="url(#gSunG)"/>'
           '<path d="M-30,-8 q10,-10 20,0 M12,-8 q10,-10 20,0" stroke="#b5651d" stroke-width="7" fill="none" stroke-linecap="round"/>'
           '<path d="M-20,20 q20,18 40,0" stroke="#b5651d" stroke-width="7" fill="none" stroke-linecap="round"/>'
           '<ellipse cx="-46" cy="14" rx="12" ry="7" fill="#ff9a7a" opacity=".6"/><ellipse cx="46" cy="14" rx="12" ry="7" fill="#ff9a7a" opacity=".6"/></g>')
    hutf = lambda x, y, s: (f'<g transform="translate({x},{y}) scale({s})"><rect x="-40" y="-50" width="80" height="50" fill="url(#gHutW)"/>'
                           '<path d="M-56,-46 L0,-92 L56,-46Z" fill="#d9735a"/><rect x="-10" y="-30" width="20" height="30" fill="#a8693a"/></g>')
    far = (f'<g filter="url(#fblurH)"><ellipse cx="180" cy="1230" rx="640" ry="190" fill="url(#gHillG1)"/><ellipse cx="960" cy="1240" rx="600" ry="210" fill="url(#gHillG2)"/>'
           f'{hutf(300, 1110, .8)}{hutf(380, 1122, .6)}{hutf(760, 1100, .7)}'
           '<circle cx="470" cy="1090" r="40" fill="url(#gTree)"/><circle cx="510" cy="1104" r="30" fill="url(#gTree)"/><circle cx="880" cy="1092" r="34" fill="url(#gTree)"/></g>')
    haze = '<rect x="0" y="1060" width="1080" height="200" fill="url(#gHazeG)" opacity=".6"/>'
    lane = ('<path d="M0,1250 Q540,1236 1080,1250 L1080,1420 Q540,1404 0,1420Z" fill="url(#gLaneS)"/>'
            '<path d="M0,1326 Q540,1312 1080,1326" stroke="#fff4dc" stroke-width="6" fill="none" opacity=".55" stroke-dasharray="18 22"/>'
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*.45:.0f}" fill="#c9ab78" opacity=".55"/>' for x, y, r in ((140, 1300, 12), (420, 1380, 9), (700, 1290, 10), (880, 1370, 8), (260, 1360, 7))))
    near = ('<rect x="0" y="1410" width="1080" height="520" fill="url(#gNear)"/>'
            '<path d="M0,1430 Q540,1414 1080,1430 L1080,1470 Q540,1456 0,1470Z" fill="url(#gGrass)" opacity=".9"/>'
            '<path d="M0,1700 Q540,1670 1080,1700 L1080,1740 Q540,1712 0,1740Z" fill="#cdb488" opacity=".5"/>'
            + "".join(f'<path d="M{x},{y} l-6,-18 M{x+6},{y} l0,-22 M{x+12},{y} l6,-18" stroke="#8fb45a" stroke-width="5" stroke-linecap="round"/>' for x, y in ((60, 1800), (520, 1830), (620, 1880), (960, 1820), (1020, 1900), (440, 1900))))
    return (f'<rect y="-20" width="1080" height="1300" fill="url(#gSkyGH)"/>{sun}'
            f'{cloud("cl0", 160, 760, .7)}{cloud("cl1", 470, 980, .45)}{far}{haze}{lane}{near}')

def bigcloud():
    x, y = CLOUDB
    puffs = "".join(f'<ellipse cx="{dx}" cy="{dy}" rx="{r*1.25:.0f}" ry="{r}" fill="url(#gBigCl)"/>' for dx, dy, r in
                    [(-150, 30, 66), (-70, -30, 90), (40, -46, 100), (140, 0, 80), (0, 40, 80), (-40, 10, 90)])
    return f'<g transform="translate({x},{y})"><g id="bcl">{puffs}<ellipse cx="-50" cy="-80" rx="60" ry="18" fill="#fff" opacity=".7"/></g></g>'

def fence():
    def picket(x, h=72):
        return (f'<path d="M{x-12},{FENCE_Y} V{FENCE_Y-h+12} Q{x},{FENCE_Y-h-6} {x+12},{FENCE_Y-h+12} V{FENCE_Y}Z" fill="url(#gPicket)"/>'
                f'<rect x="{x-7}" y="{FENCE_Y-h+10}" width="5" height="{h-18}" rx="2.5" fill="#fff" opacity=".35"/>')
    pk = "".join(picket(x) for x in range(220, 1080, 38))
    rails = f'<rect x="200" y="{FENCE_Y-52}" width="900" height="10" rx="5" fill="#c98a4e"/><rect x="200" y="{FENCE_Y-26}" width="900" height="10" rx="5" fill="#c98a4e"/>'
    post = (f'<ellipse cx="{MI[0]}" cy="{FENCE_Y+4}" rx="40" ry="9" fill="#5a4a2a" opacity=".22"/>'
            f'<rect x="{MI[0]-14}" y="{MI[1]-6}" width="28" height="{FENCE_Y-MI[1]+6}" rx="9" fill="url(#gWood)"/>'
            f'<rect x="{MI[0]-34}" y="{MI[1]-10}" width="68" height="16" rx="8" fill="#a8693a"/>'
            # NEW little camera shelf on the right of the post + bracket
            f'<rect x="{MI[0]+20}" y="{CAMP[1]}" width="{CAMP[0]-MI[0]+30}" height="13" rx="6" fill="#a8693a"/>'
            f'<path d="M{MI[0]+14},{CAMP[1]+10} L{MI[0]+14},{CAMP[1]+46} L{MI[0]+50},{CAMP[1]+12}Z" fill="#8a5a30"/>')
    return f'<g id="fence"><ellipse cx="640" cy="{FENCE_Y+4}" rx="460" ry="10" fill="#5a4a2a" opacity=".16"/>{rails}{pk}{post}</g>'

def crate():
    x, y = BUN
    return (f'<g><ellipse cx="{x}" cy="{y+96}" rx="96" ry="16" fill="#3a4a2a" opacity=".2"/><rect x="{x-66}" y="{y}" width="132" height="92" rx="12" fill="url(#gWood)"/>'
            f'<rect x="{x-66}" y="{y+40}" width="132" height="10" fill="#8a5a30" opacity=".6"/><path d="M{x-58},{y+8} L{x+58},{y+84} M{x+58},{y+8} L{x-58},{y+84}" stroke="#8a5a30" stroke-width="9" opacity=".5"/>'
            f'<rect x="{x-70}" y="{y-6}" width="140" height="14" rx="6" fill="#e2a868"/></g>')

WORDS = [
    ("wWhat", ["यह क्या है?"], ["What is it?"], "#d84315"),
    ("wSmell", ["सूँघो!"], ["Smell!"], "#c2185b"),
    ("wTell", ["बताओ!"], ["Tell me!"], "#6a1fc2"),
    ("wNose", ["नाक"], ["Nose"], "#d84315"),
    ("wTrunk", ["सूँड = नाक"], ["Trunk = Nose"], "#5c6bc0"),
    ("wLong", ["लंबे-लंबे! सुनो!"], ["Long, long! Hear!"], "#00838f"),
    ("wTurn", ["मेरी बारी?"], ["My turn?"], "#00838f"),
    ("wLook", ["पहले देखो!"], ["Look first!"], "#2e7d32"),
    ("wMine", ["मेरे जैसे!"], ["Like mine!"], "#00838f"),
    ("wEars", ["कान"], ["Ears"], "#c2185b"),
    ("wWell", ["शाबाश!"], ["Well done!"], "#2e7d32"),
    ("wSee", ["देखो!"], ["See!"], "#1565c0"),
    ("wGuess", ["तुम बताओ!"], ["You guess!"], "#c2185b"),
    ("wEyes", ["आँखें"], ["Eyes"], "#6a1fc2"),
    ("wRule", ["सूँघो, सुनो, देखो!"], ["Smell, hear, see!"], "#2e7d32"),
    ("wBye", ["कल फिर मिलेंगे!"], ["See you tomorrow!"], "#6a1fc2"),
]
PILLS = [("नाक", "Nose", "#d84315"), ("कान", "Ears", "#c2185b"), ("आँखें", "Eyes", "#6a1fc2")]
def overlays():
    w = '<div class="badge">गोलू की पहेली #13 · Golu\'s Riddles</div>'
    for i, his, ens, hc in WORDS:
        w += (f'<div class="word" id="{i}"><div class="card">' + "".join(f'<div class="hi" style="color:{hc}">{h}</div>' for h in his)
              + "".join(f'<div class="en" style="color:#1565c0">{e}</div>' for e in ens) + '</div></div>')
    w += '<div class="pills" id="pills">' + "".join(f'<div class="pill" id="pl{k}"><div class="ph" style="color:{c}">{h}</div><div class="pe">{e}</div></div>' for k, (h, e, c) in enumerate(PILLS)) + '</div>'
    w += '<div class="dots" id="dots"><span id="d0"></span><span id="d1"></span><span id="d2"></span></div>'
    w += '<div id="flash"></div>'
    return w

# Mithu's hat #55 = Golu's yellow mitten
HATG = f'<g id="m-hat"><g transform="translate({HATL[0]},{HATL[1]}) rotate(-14) scale(1.15)">{Q.mitten()}</g></g>'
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
def pill_hl(k, t):
    tl(f'tl.fromTo("#pl{k}",{{scale:1}},{{scale:1.15,duration:.14,yoyo:true,repeat:1,immediateRender:false}},{f(t)});')
def dots(t0, d=1.5):
    tl(f'tl.set("#dots",{{opacity:1}},{f(t0)}); tl.set("#dots",{{opacity:0}},{f(t0+d)});')
    for k in range(3):
        tl(f'tl.fromTo("#d{k}",{{opacity:0,scale:.2}},{{opacity:1,scale:1,duration:.25,ease:"back.out(3)",immediateRender:false}},{f(t0+.1+k*d/3.2)});')
def lean(t, a, d=.3, ease="power2.out"):
    tl(f'tl.to("#lean",{{attr:{{transform:"rotate({a})"}},duration:{d},ease:"{ease}"}},{f(t)});')
def blean(t, a, d=.3, ease="power2.out"):
    tl(f'tl.to("#blean",{{attr:{{transform:"rotate({a})"}},duration:{d},ease:"{ease}"}},{f(t)});')

# ---- photo helpers
def shot_attrs(name):
    u, px, py, s = SHOT[name]; return u, f"scale({s})", f"translate({-px},{-py})"
def set_shot(name, t):
    u, s, p = shot_attrs(name)
    tl(f'tl.set("#phs",{{attr:{{transform:"{s}"}}}},{f(t)}); tl.set("#php",{{attr:{{transform:"{p}"}}}},{f(t)});')
    tl(f'tl.set("#uG",{{opacity:{1 if u == "G" else 0}}},{f(t)}); tl.set("#uB",{{opacity:{1 if u == "B" else 0}}},{f(t)});')
def zoom_out(a, b, t0, dur):
    """4 beat-steps from shot a to shot b (geometric scale, linear focus point), each step eases out = 'click-click' zoom"""
    _, ax, ay, as_ = SHOT[a]; _, bx, by, bs = SHOT[b]; st = dur / 4
    for i in range(1, 5):
        k = i / 4; s = as_ * (bs / as_) ** k; px = ax + (bx - ax) * k; py = ay + (by - ay) * k
        tl(f'tl.to("#phs",{{attr:{{transform:"scale({s:.4f})"}},duration:{st*.8:.3f},ease:"power3.out"}},{f(t0+(i-1)*st)});')
        tl(f'tl.to("#php",{{attr:{{transform:"translate({-px:.2f},{-py:.2f})"}},duration:{st*.8:.3f},ease:"power3.out"}},{f(t0+(i-1)*st)});')
def pol_in(t, d=.35):
    tl(f'tl.fromTo("#pol",{{opacity:0,scale:.5,rotation:-8,svgOrigin:"540 686"}},{{opacity:1,scale:1,rotation:0,svgOrigin:"540 686",duration:{d},ease:"back.out(1.8)",immediateRender:false}},{f(t)});')
def pol_out(t, d=.25):
    tl(f'tl.to("#pol",{{opacity:0,scale:.6,rotation:6,svgOrigin:"540 686",duration:{d},ease:"power2.in"}},{f(t)});')
def pol_swap(name, t):
    """new click: photo flips quickly to the next close-up"""
    tl(f'tl.to("#phwin",{{opacity:0,duration:.08}},{f(t)});')
    set_shot(name, t + .08)
    tl(f'tl.to("#phwin",{{opacity:1,duration:.18}},{f(t+.1)});')
    tl(f'tl.fromTo("#pol",{{scale:1,svgOrigin:"540 686"}},{{scale:1.05,svgOrigin:"540 686",duration:.1,yoyo:true,repeat:1,immediateRender:false}},{f(t)});')
def click(t, peck=True):
    """Mithu pecks the camera button: shutter, bulb, soft screen flash"""
    if peck:
        tl(f'tl.fromTo("#m-all",{{rotation:0}},{{rotation:16,svgOrigin:"0 0",duration:.12,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t-.12)});')
        tl(f'tl.fromTo("#m-head",{{rotation:0}},{{rotation:26,svgOrigin:"18 -140",duration:.12,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t-.1)});')
    tl(f'tl.fromTo("#cambtn",{{y:0}},{{y:6,duration:.06,yoyo:true,repeat:1,immediateRender:false}},{f(t)});')
    tl(f'tl.fromTo("#cambulb",{{opacity:1}},{{opacity:0,duration:.3,ease:"power2.in",immediateRender:false}},{f(t+.02)});')
    tl(f'tl.fromTo("#camr",{{scaleY:1,scaleX:1}},{{scaleY:.9,scaleX:1.06,transformOrigin:"50% 100%",duration:.06,yoyo:true,repeat:1,immediateRender:false}},{f(t)});')
    tl(f'tl.fromTo("#flash",{{opacity:.5}},{{opacity:0,duration:.2,ease:"power2.in",immediateRender:false}},{f(t+.02)});')
    bst("bClick", t, t + .7)
def bst(i, t0, t1):
    tl(f'tl.fromTo("#{i}",{{opacity:0,attr:{{transform:"scale(.3)"}}}},{{opacity:1,attr:{{transform:"scale(1)"}},duration:.2,ease:"back.out(2.5)",immediateRender:false}},{f(t0)});')
    tl(f'tl.to("#{i}",{{opacity:0,attr:{{transform:"scale(.6)"}},duration:.14}},{f(t1-.14)});')
def burst(id_, x, y, hi, en, s=1.0, col="#c62828"):
    pts = " ".join(f"{(92 if j % 2 == 0 else 70) * math.cos(math.pi * j / 9):.0f},{(62 if j % 2 == 0 else 46) * math.sin(math.pi * j / 9):.0f}" for j in range(18))
    return (f'<g transform="translate({x},{y}) scale({s})"><g id="{id_}" class="bst" opacity="0"><polygon points="{pts}" fill="#ffffff" stroke="{col}" stroke-width="5" stroke-linejoin="round"/>'
            f'<text x="0" y="{-2 if en else 14}" text-anchor="middle" font-family="Baloo2" font-weight="800" font-size="40" fill="{col}">{hi}</text>'
            + (f'<text x="0" y="34" text-anchor="middle" font-family="Baloo2" font-weight="800" font-size="26" fill="#1565c0">{en}</text>' if en else '') + '</g></g>')
def blink_g(t):
    tl(f'tl.to("#gwrap .pup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t)});')
def ear_twitch(t, n=2):
    for j in range(n):
        tt = t + j * .32
        tl(f'tl.fromTo("#b-earL",{{rotation:0}},{{rotation:-14,svgOrigin:"-40 -300",duration:.08,yoyo:true,repeat:1,immediateRender:false}},{f(tt)});')
        tl(f'tl.fromTo("#b-earR",{{rotation:0}},{{rotation:16,svgOrigin:"44 -300",duration:.08,yoyo:true,repeat:1,immediateRender:false}},{f(tt+.05)});')

def build():
    tl('gsap.set(".word",{opacity:0,scale:.3}); gsap.set(".spk",{opacity:0}); gsap.set(".pill",{opacity:0}); gsap.set("#pills",{opacity:0}); gsap.set("#dots",{opacity:0}); gsap.set("#dots span",{opacity:0}); gsap.set("#flash",{opacity:0});')
    tl('gsap.set("#g-trunk",{svgOrigin:"0 -352",rotation:-30}); gsap.set("#g-ear",{svgOrigin:"-90 -380"}); gsap.set("#g-ear2",{svgOrigin:"90 -380"});')
    tl('gsap.set("#b-earL",{svgOrigin:"-40 -300"}); gsap.set("#b-earR",{svgOrigin:"44 -300"}); gsap.set("#cam",{transformOrigin:"0px 0px"});')
    tl('gsap.set("#m-hat",{opacity:0}); gsap.set("#b-stars",{opacity:0});')
    nb = int(DUR / BEAT)
    tl(f'tl.to("#g-body",{{scaleY:.955,scaleX:1.022,svgOrigin:"0 0",duration:{BEAT/2},yoyo:true,repeat:{nb*2-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#g-head",{{y:8,rotation:2,svgOrigin:"0 -240",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.1);')
    tl(f'tl.to("#m-wing",{{rotation:-6,svgOrigin:"-24 -140",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#mbob",{{y:-8,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.2);')
    tl(f'tl.to("#b-head",{{rotation:3,svgOrigin:"0 -150",duration:{BEAT},yoyo:true,repeat:{nb-3},ease:"sine.inOut"}},0.15);')
    tl(f'tl.to("#sunr",{{rotation:30,svgOrigin:"0 0",duration:{DUR},ease:"none"}},0);')
    tl(f'tl.fromTo("#cl0",{{x:0}},{{x:40,duration:{DUR},ease:"none"}},0); tl.fromTo("#cl1",{{x:0}},{{x:-30,duration:{DUR},ease:"none"}},0);')
    tl(f'tl.fromTo("#bcl",{{y:0}},{{y:-8,duration:1.2,yoyo:true,repeat:{int(DUR/1.2)},ease:"sine.inOut",immediateRender:false}},0);')
    tl(f'tl.fromTo("#mitsw",{{rotation:-4}},{{rotation:4,svgOrigin:"0 0",duration:.9,yoyo:true,repeat:{int(T["fly"]/.9)},ease:"sine.inOut",immediateRender:false}},0);')
    # idle ear flaps (offset L/R)
    for kk in range(int(DUR / 3)):
        t = 2.7 + kk * 3.1
        if t > DUR - 1.5: break
        tl(f'tl.fromTo("#g-ear",{{rotation:0}},{{rotation:-8,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{t:.2f}); tl.fromTo("#g-ear2",{{rotation:0}},{{rotation:8,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{t+.12:.2f});')

    # ===== FRAME 1 / HOOK: photo already up (trunk close-up), card "यह क्या है?", Golu leaning in, flash fading
    tl('gsap.set("#gwrap .pup",{x:10,y:-14}); gsap.set(".bpup",{x:-10,y:-8}); gsap.set(".mpup",{x:5,y:-3});')
    tl('gsap.set("#lean",{attr:{transform:"rotate(5)"}}); gsap.set("#pol",{opacity:1}); gsap.set("#wWhat",{opacity:1,scale:1});')
    set_shot("trunk", 0)
    tl('tl.fromTo("#flash",{opacity:.35},{opacity:0,duration:.2,ease:"power2.in",immediateRender:false},0);')
    tl('tl.fromTo("#cambulb",{opacity:.8},{opacity:0,duration:.25,immediateRender:false},0);')
    tl('tl.fromTo("#rgolu",{y:0},{y:-14,duration:.12,yoyo:true,repeat:1,immediateRender:false},0.1);')
    trunk(-34, .05, .25); ears(.1, 12, .2)
    # boing: the curl wiggle-sniffs (the real trunk) -> Golu double-take
    bo = T["boing"]
    tl(f'tl.to("#g-trunk",{{rotation:-16,svgOrigin:"0 -352",duration:.08,yoyo:true,repeat:3,ease:"sine.inOut"}},{f(bo)});')
    tl(f'tl.to("#g-trunk",{{rotation:-30,svgOrigin:"0 -352",duration:.15}},{f(bo+.34)});')
    look(-4, bo + .12, 4); look(10, bo + .35, -14)
    tl(f'tl.fromTo("#rgolu",{{y:0}},{{y:-22,duration:.1,yoyo:true,repeat:1,immediateRender:false}},{f(bo+.35)});')
    ears(bo + .35, 20, .12); ears(bo + .7, 0, .3)
    mlook(5, T["boing"], -3)
    tl(f'tl.to("#m-head",{{rotation:14,svgOrigin:"18 -140",duration:.18,yoyo:true,repeat:3}},{f(T["boing"]+.3)});')
    word_out("wWhat", CUE["g2"] - .1)
    # clue: smell
    card("wSmell", CUE["g2"], END("m1b") + .12)
    sn = T["sniff"]
    for j in range(3):
        tl(f'tl.to("#g-trunk",{{rotation:-22,svgOrigin:"0 -352",duration:.07,yoyo:true,repeat:1,ease:"sine.inOut"}},{f(sn+j*.2)});')
    tl(f'tl.fromTo("#rgolu",{{scale:1}},{{scale:1.02,svgOrigin:"0 0",duration:.1,yoyo:true,repeat:3,immediateRender:false}},{f(sn)});')
    mtalk("m1b"); mlook(5, CUE["m1b"], -3)
    # ask + pause
    lean(CUE["g3"], 0, .35, "power2.inOut"); look(0, CUE["g3"], 4)
    card("wTell", CUE["g3"], T["rev1"] + .05); dots(T["pause1"], T["rev1"] - T["pause1"])
    tl(f'tl.fromTo("#rgolu",{{scale:1}},{{scale:1.04,svgOrigin:"0 0",duration:.3,ease:"power2.out",immediateRender:false}},{f(CUE["g3"])}); tl.to("#rgolu",{{scale:1,svgOrigin:"0 0",duration:.3}},{f(T["rev1"])});')
    # reveal
    r1 = T["rev1"]; zoom_out("trunk", "golu", r1, T["ZOOM"]); look(8, r1, -14)
    sparkle_at(0, CUE["g4"]); card("wNose", CUE["g4"], END("m2") + .12)
    happy(CUE["g4"], END("g4") + .35); g_hop(CUE["g4"], 26); ears(CUE["g4"], -10, .2); ears(END("g4"), 0)
    bunny_cheer(CUE["k1"], .6); mtalk("m2"); mlook(5, CUE["m2"], 0)
    tl(f'tl.to("#m-wing",{{rotation:-30,svgOrigin:"-24 -140",duration:.12,yoyo:true,repeat:5}},{f(CUE["m2"])});')
    # g5: trunk = nose -> trumpet -> mitten flies onto Mithu
    g5 = CUE["g5"]; card("wTrunk", g5, T["toot"] + .45)
    trunk(-62, g5 + .1, .35, "back.out(1.6)"); look(6, g5, -10)
    garm("R", -40, g5 + .1, .25); garm("R", 0, END("g5") + .2, .3, "power2.inOut")
    to = T["toot"]
    tl(f'tl.fromTo("#gsq",{{scaleY:1,scaleX:1}},{{scaleY:.94,scaleX:1.05,svgOrigin:"0 0",duration:.1,yoyo:true,repeat:1,immediateRender:false}},{f(to-.12)});')
    tl(f'tl.to("#g-trunk",{{rotation:-66,svgOrigin:"0 -352",duration:.12,ease:"back.out(3)"}},{f(to)});')
    trunk(-30, to + .7, .35, "power2.inOut")
    bst("bToot", to, to + .9); ears(to, 24, .1); ears(to + .5, 0, .3)
    tl(f'tl.set("#mitw",{{opacity:0}},{f(T["fly"])});')
    fly("#mitf", T["fly"], MIT0, HAT, 10, -14, 1.3, 1.15 * MS, .75, hide=True, mid=(400, 960))
    tl(f'tl.fromTo("#mitf",{{rotation:0}},{{rotation:0}},{f(T["fly"])});')
    look(-10, T["fly"] + .1, -14); blook(-12, T["fly"] + .2, -8); mlook(2, T["fly"], -5)
    hl = T["fly"] + .75
    tl(f'tl.set("#m-hat",{{opacity:1}},{f(hl)}); tl.fromTo("#m-all",{{scaleY:1}},{{scaleY:.88,svgOrigin:"0 0",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(hl)});')
    sparkle_at(3, hl); mtalk("m3"); happy(CUE["m3"], END("m3"))
    tl(f'tl.to("#mbody",{{scale:1.06,svgOrigin:"0 -100",duration:.25,yoyo:true,repeat:1,ease:"sine.inOut"}},{f(CUE["m3"])});')

    # ===== ROUND 2: Bunny's ears
    c1 = T["c1"]; mlook(5, c1 - .3, 5); click(c1); pol_swap("ears", c1); look(10, c1 + .1, -14); blook(-10, c1 + .1, -8)
    g6 = CUE["g6"]; card("wLong", g6, END("m3b") + .12)
    ears(g6 + .1, -18, .25); ears(END("g6"), 0, .3)
    tl(f'tl.to("#g-head",{{rotation:-6,svgOrigin:"0 -240",duration:.25,yoyo:true,repeat:1}},{f(g6+.3)});')
    mtalk("m3b")
    tt = T["taps"]
    for j in range(2):
        tl(f'tl.fromTo("#b-foot",{{rotation:0}},{{rotation:-14,svgOrigin:"10 -8",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(tt+j*.22)});')
    blean(tt, -9, .25); blean(CUE["b1"] - .05, 0, .2, "power2.out")
    blook(-12, tt, -6); barm("R", -108, CUE["b1"] + .05, .25)
    tl(f'tl.to("#b-armR",{{rotation:-118,svgOrigin:"60 -148",duration:.14,yoyo:true,repeat:3,ease:"sine.inOut"}},{f(CUE["b1"]+.35)});')
    card("wTurn", CUE["b1"], CUE["g7"] + .45); look(13, CUE["b1"], 0)
    g_nod(CUE["g7"] + .05); g_nod(CUE["g7"] + .45); barm("R", 0, CUE["g7"] + .3, .25, "power2.inOut"); bhappy(CUE["g7"] + .2, CUE["g7"] + .9)
    happy(CUE["g7"], END("g7")); card("wLook", CUE["g7"] + .5, T["twitch"] + .3)
    # Bunny looks at the photo; the ears twitch (photo shows her real ears) -> she touches her own ears
    tw = T["twitch"]; blook(-6, tw - .2, -8); ear_twitch(tw, 2)
    tl(f'tl.fromTo("#b-head",{{rotation:0}},{{rotation:-8,svgOrigin:"0 -150",duration:.2,yoyo:true,repeat:1,immediateRender:false}},{f(tw+.5)});')
    barm("L", 150, CUE["b2"] + .1, .25); barm("R", -150, CUE["b2"] + .16, .25); card("wMine", CUE["b2"], END("b2") + .08)
    ear_twitch(CUE["b2"] + .6, 1)
    r2 = T["rev2"]; zoom_out("ears", "bunny", r2, T["ZOOM"])
    sparkle_at(1, CUE["b3"]); card("wEars", CUE["b3"], END("m4") + .12)
    barm("L", 150, CUE["b3"], .2); barm("R", -150, CUE["b3"] + .05, .2); barm("L", 0, END("b3") + .3, .25, "power2.inOut"); barm("R", 0, END("b3") + .35, .25, "power2.inOut")
    b_hop(CUE["b3"] + .1, 34, .16); bhappy(CUE["b3"], END("b3") + .3); ear_twitch(CUE["k2"], 1)
    happy(CUE["k2"], END("k2") + .2); mtalk("m4")
    tl(f'tl.to("#m-wing",{{rotation:-30,svgOrigin:"-24 -140",duration:.12,yoyo:true,repeat:3}},{f(CUE["m4"])});')
    g8 = CUE["g8"]; card("wWell", g8, END("g8") + .3); happy(g8, END("g8") + .2); g_nod(g8 + .1)
    bunny_cheer(g8 + .1, .6)
    tl(f'tl.fromTo("#b-crown",{{rotation:-6}},{{rotation:6,svgOrigin:"0 -318",duration:.12,yoyo:true,repeat:3,immediateRender:false}},{f(g8)});')

    # ===== ROUND 3: Golu's eyes (viewer)
    c2 = T["c2"]; mlook(5, c2 - .3, 5); click(c2); pol_swap("eyes", c2); look(0, c2 + .1, -6); blook(-10, c2 + .1, -8)
    card("wSee", CUE["g9"], END("m4b") + .12)
    blink_g(T["blink3"]); blink_g(T["blink3"] + .45)
    mtalk("m4b")
    look(0, CUE["g10"], 4)
    card("wGuess", CUE["g10"], T["rev3"] + .05); dots(T["pause3"], T["rev3"] - T["pause3"])
    tl(f'tl.fromTo("#rgolu",{{scale:1}},{{scale:1.04,svgOrigin:"0 0",duration:.3,ease:"power2.out",immediateRender:false}},{f(CUE["g10"])}); tl.to("#rgolu",{{scale:1,svgOrigin:"0 0",duration:.3}},{f(T["rev3"])});')
    r3 = T["rev3"]; zoom_out("eyes", "golu", r3, T["ZOOM"])
    sparkle_at(2, CUE["g11"]); card("wEyes", CUE["g11"], END("m5") + .12)
    g_hop(CUE["g11"], 22); blink_g(CUE["g11"] + .55); look(-8, CUE["k3"], -2); look(8, CUE["k3"] + .4, -2); look(0, CUE["m5"], 0)
    bunny_cheer(CUE["k3"], .6); mtalk("m5")
    pol_out(T["phout"])

    # ===== RECAP pairs (pills) + LESSON pairs
    pills(CUE["r1"] - .15, END("e3") + .3, [CUE["r1"], CUE["r2"], CUE["r3"]])
    for k, (r, e) in enumerate((("r1", "e1"), ("r2", "e2"), ("r3", "e3"))):
        pill_hl(k, CUE[e])
    # gestures: nose (trunk wiggle), ears (flap), eyes (blink); Bunny wiggles her ears on कान
    tl(f'tl.to("#g-trunk",{{rotation:-20,svgOrigin:"0 -352",duration:.08,yoyo:true,repeat:3}},{f(CUE["r1"])});')
    ears(CUE["r2"], -22, .15); ears(CUE["r2"] + .35, 0, .25); ear_twitch(CUE["r2"], 1)
    blink_g(CUE["r3"] + .1)
    card("wRule", CUE["l1"], END("f3") + .25)
    for j in range(3):
        tl(f'tl.to("#g-trunk",{{rotation:-22,svgOrigin:"0 -352",duration:.07,yoyo:true,repeat:1}},{f(CUE["l1"]+j*.18)});')
    ears(CUE["l2"], -24, .15); ears(END("f2"), 0, .25)
    tl(f'tl.to("#g-head",{{rotation:-7,svgOrigin:"0 -240",duration:.2,yoyo:true,repeat:1}},{f(CUE["l2"])});')
    look(-10, CUE["l3"], -6); look(10, CUE["l3"] + .3, -6); look(0, END("f3"), 0)
    bhappy(CUE["f1"], END("f3")); happy(CUE["f3"], END("f3") + .2)

    # ===== BYE + LOOP
    by = CUE["g14"]
    word_in("wBye", by); word_out("wBye", T["c3"] - .05)
    happy(by + .05, END("k6")); garm("R", -120, by + .1, .2); tl(f'tl.to("#g-armR",{{rotation:-95,svgOrigin:"128 -226",duration:.16,yoyo:true,repeat:5}},{f(by+.3)});')
    garm("R", 0, by + 1.4, .25, "power2.inOut")
    barm("R", -120, by + .15, .2); tl(f'tl.to("#b-armR",{{rotation:-100,svgOrigin:"60 -148",duration:.15,yoyo:true,repeat:3}},{f(by+.35)});'); barm("R", 0, by + 1.1, .3, "power2.inOut")
    bhappy(CUE["k6"], END("k6"))
    # mitten hops back to the fence rail during the bye (Mithu bows)
    mb = by + .2
    tl(f'tl.to("#m-all",{{rotation:18,svgOrigin:"0 0",duration:.2,yoyo:true,repeat:1,ease:"power2.inOut"}},{f(mb-.1)}); tl.set("#m-hat",{{opacity:0}},{f(mb+.05)});')
    fly("#mitf", mb + .05, HAT, MIT0, -14, 10, 1.15 * MS, 1.3, .6, hide=True, mid=(400, 1000))
    tl(f'tl.set("#mitw",{{opacity:1}},{f(mb+.65)});')
    c3 = T["c3"]; mlook(5, c3 - .3, 5); click(c3); set_shot("trunk", c3 - .05); pol_in(c3)
    word_in("wWhat", c3 + .05)
    lean(c3, 5, .3); look(10, c3 + .1, -14); blook(-10, c3 + .1, -8); mlook(5, DUR - .2, -3)
    trunk(-30, c3 - .4, .3, "power2.inOut")
    # blinks
    t = 3.3
    while t < DUR - 1:
        if all(abs(t - x) > .5 for x in (T["blink3"], T["blink3"] + .45)): blink_g(t)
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

def polaroid():
    u, s, p = shot_attrs("trunk")
    ground = '<rect x="-3000" y="-6" width="6000" height="900" fill="url(#gNear)"/><rect x="-3000" y="-14" width="6000" height="16" fill="url(#gGrass)"/><ellipse cx="0" cy="6" rx="190" ry="24" fill="#5a4a2a" opacity=".22"/>'
    win = (f'<g id="phwin"><rect x="{WX0}" y="{WY0}" width="{WW}" height="{WH}" fill="url(#gPhotoBg)"/>'
           f'<g transform="translate({WC[0]},{WC[1]})"><g id="phs" transform="{s}"><g id="php" transform="{p}">{ground}'
           '<use id="uG" href="#gwrap"/><use id="uB" href="#bwrap" opacity="0"/></g></g></g>'
           f'<rect x="{WX0}" y="{WY0}" width="{WW}" height="{WH*.35:.0f}" fill="#ffffff" opacity=".08"/></g>')
    return (f'<g id="pol" opacity="0"><g transform="rotate(-2 {PX0+PW/2} {PY0+PH/2})">'
            f'<rect x="{PX0+10}" y="{PY0+16}" width="{PW}" height="{PH}" rx="18" fill="#3a2a40" opacity=".22"/>'
            f'<rect x="{PX0}" y="{PY0}" width="{PW}" height="{PH}" rx="18" fill="#fffdf6"/>'
            f'<g clip-path="url(#phclip)">{win}</g>'
            f'<rect x="{WX0}" y="{WY0}" width="{WW}" height="{WH}" fill="none" stroke="#e8dcc8" stroke-width="3"/>'
            # tape strip on top
            f'<rect x="{PX0+PW/2-70}" y="{PY0-18}" width="140" height="40" rx="6" fill="#ffd6e6" opacity=".9" transform="rotate(4 {PX0+PW/2} {PY0})"/>'
            '</g></g>')

def html():
    build()
    mithu = f'<g filter="url(#f3d)"><g transform="translate({MI[0]},{MI[1]}) scale({MS})"><g id="mbob"><g id="mbody">{MITHU}</g></g></g></g>'
    golu = (f'<ellipse cx="{GX}" cy="{GY+8}" rx="160" ry="22" fill="#5a4a2a" opacity=".22"/>'
            f'<g id="pgolu" transform="translate({GX},{GY}) scale({GS})"><g id="rgolu"><g id="lean" transform="rotate(0)"><g id="gsq"><g id="gwrap" filter="url(#f3d)">{GOLU}</g></g></g></g></g>')
    bunny = (f'<g id="pbunny" transform="translate({BUN[0]},{BUN[1]}) scale({BS})"><g id="rbunny"><g id="blean" transform="rotate(0)">'
             f'<g id="bwrap" filter="url(#f3d)">{BUNNY}</g></g></g></g>')
    hay = f'<g transform="translate({HAY[0]},{HAY[1]})"><g filter="url(#f3d)">{P.haystack()}</g></g>'
    cam = f'<g transform="translate({CAMP[0]},{CAMP[1]}) scale(.8)"><g id="camr" filter="url(#f3d)">{Q.toycam()}</g></g>'
    mitw = f'<g id="mitw" transform="translate({MIT0[0]},{MIT0[1]})"><g id="mitsw"><g transform="rotate(10) scale(1.3)">{Q.mitten()}</g></g></g>'
    mitf = f'<g id="mitf" opacity="0" transform="{tfr(*MIT0, 10, 1.3)}">{Q.mitten()}</g>'
    cx, cy = CAMP
    bursts = burst("bClick", cx + 80, cy - 70, "क्लिक!", "Click!", .8, "#c2185b") + burst("bToot", 545, 1440, "पूँ!", "Toot!", 1.0, "#5c6bc0")
    svg = f'''<svg id="world" viewBox="0 0 1080 1920" width="1080" height="1920" xmlns="http://www.w3.org/2000/svg">
<defs>{defs}<filter id="fblurH" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="5"/></filter>
<clipPath id="phclip"><rect x="{WX0}" y="{WY0}" width="{WW}" height="{WH}" rx="6"/></clipPath></defs>
<g transform="translate({-X0*Z:.1f},{-Y0*Z:.1f}) scale({Z})">
{lane_set()}
{bigcloud()}
{hay}
{fence()}
{mitw}
{cam}
{mithu}
{crate()}
{golu}
{bunny}
{mitf}
<rect id="warm" x="0" y="0" width="1080" height="1920" fill="#ffb86b" opacity=".08" style="mix-blend-mode:screen"/>
{bursts}
{sparkle("sp3", *HAT, .9)}
</g>
{polaroid()}
{sparkle("sp0", 640, 560, 1.0)}{sparkle("sp1", 640, 520, 1.0)}{sparkle("sp2", 640, 560, 1.0)}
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
#flash{position:absolute;inset:0;background:#fffdf0;opacity:0;pointer-events:none}
.word{position:absolute;left:180px;width:720px;top:818px;text-align:center;line-height:1.06;white-space:nowrap}
.word .card{display:inline-block;background:rgba(255,246,232,.94);border-radius:44px;padding:6px 32px 12px}
.word .hi{font-size:88px;font-weight:800;-webkit-text-stroke:15px #fff;paint-order:stroke fill;text-shadow:0 9px 0 rgba(20,20,60,.22)}
.word .en{font-size:58px;font-weight:800;-webkit-text-stroke:13px #fff;paint-order:stroke fill;margin-top:2px;text-shadow:0 7px 0 rgba(20,20,60,.22)}
.badge{position:absolute;top:268px;left:120px;padding:8px 22px;border-radius:40px;background:rgba(255,255,255,.94);color:#d84315;font-size:40px;font-weight:800;box-shadow:0 6px 0 rgba(20,20,60,.2)}
.pills{position:absolute;left:120px;width:768px;top:430px;display:flex;justify-content:center;gap:14px}
.pill{width:240px;background:rgba(255,255,255,.95);border-radius:36px;padding:8px 4px 12px;text-align:center;box-shadow:0 6px 0 rgba(20,20,60,.2)}
.pill .ph{font-size:76px;font-weight:800;line-height:1.1;white-space:nowrap}
.pill .pe{font-size:48px;font-weight:800;color:#1565c0;line-height:1.05}
.dots{position:absolute;left:180px;width:720px;top:1036px;display:flex;justify-content:center;gap:34px}
.dots span{display:block;width:46px;height:46px;border-radius:50%;background:#fff;box-shadow:0 5px 0 rgba(20,20,60,.25);border:9px solid #c2185b}
"""
    fit = """
function fitWords(){ document.querySelectorAll('.word .card > div, .pill .ph').forEach(function(el){
  if(!el.dataset.fs) el.dataset.fs = parseFloat(getComputedStyle(el).fontSize);
  var mw = el.classList.contains('ph') ? 228 : 600;
  var fs = +el.dataset.fs; el.style.fontSize = fs + 'px'; el.style.display='inline-block';
  while (el.offsetWidth > mw && fs > 30) { fs -= 2; el.style.fontSize = fs + 'px'; }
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
