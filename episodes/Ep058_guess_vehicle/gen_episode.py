"""Golu & Dost Ep 58 — गोलू की पहेली #12: कौन-सी गाड़ी? | Guess the Vehicle (sound + peek riddle).
Set: NEW wide LANE at WINTER GOLDEN HOUR beside Golu's home: sandy lane across the middle behind a low picket fence, a big HAYSTACK at
the right end (vehicles hide behind it and peek out), lilac hills + far village, low warm sun, big cloud in the sky (helicopter hides behind it).
Rounds: cycle (Golu models) -> scooter (Bunny: "मेरी बारी?" waits, "पहले सुनो!") -> helicopter in the sky (viewer round) -> Golu's ear-fan
"मैं भी हेलीकॉप्टर!" lifts the Christmas bell ribbon onto Mithu = hat #51 -> recap -> "पहले सुनो, फिर बताओ!" -> tease -> loop.
usage: python3 gen_episode.py <project dir>"""
import json, math, sys, os
PROJ = sys.argv[1]; BEAT = 0.5
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import props58 as P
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

defs = ns["defs"] + F3D + P.DEFS + "".join([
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

# ---------------- layout (world = screen, no zoom) ----------------
GX, GY, GS = 300, 1840, .9          # Golu standing on the near side of the fence
BUN = (730, 1700); BS = .62         # Bunny on her crate (crate top y)
MI = (150, 1262); MS = .7           # Mithu on the tall left fence post
HATL = (-4, -312)                     # bell-ribbon hat in Mithu-local coords
HAT = (MI[0] + HATL[0] * MS, MI[1] + HATL[1] * MS)
LANE_Y = 1388                        # vehicles' wheels touch here
FENCE_Y = 1452
HAY = (905, 1402)
RIB0 = (574, 1392)                   # bell ribbon tied on the picket right of Golu
CLOUDB = (790, 900)                  # big cloud the helicopter hides behind
def SC(x, y): return (x, y)

# vehicle x positions (centre), all face LEFT (scale(-1,1))
CY = dict(hide=965, p0=835, p1=781, rev=560, out=-260)
SCX = dict(hide=975, p0=855, p1=813, rev=580, out=-280)
HE = dict(hide=(830, 1000), p=(595, 945), rev=(470, 930), out=(-360, 850))
HS = .75
Z, X0, Y0 = 1.18, 60, 250

def vtf(x, y=LANE_Y, s=1.0): return f"translate({x:.1f},{y:.1f}) scale({-s:.3f},{s:.3f})"

# ---------------- set ----------------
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
    neem = ('<g filter="url(#f3d)"><rect x="-6" y="1000" width="34" height="290" rx="14" fill="#8a5a30"/>'
            '<circle cx="10" cy="960" r="120" fill="url(#gTree)"/><circle cx="-70" cy="1030" r="80" fill="url(#gTree)"/><circle cx="100" cy="1040" r="80" fill="url(#gTree)"/></g>')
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
            f'<rect x="{MI[0]-34}" y="{MI[1]-10}" width="68" height="16" rx="8" fill="#a8693a"/>')
    return f'<g id="fence"><ellipse cx="640" cy="{FENCE_Y+4}" rx="460" ry="10" fill="#5a4a2a" opacity=".16"/>{rails}{pk}{post}</g>'

def crate():
    x, y = BUN
    return (f'<g><ellipse cx="{x}" cy="{y+96}" rx="96" ry="16" fill="#3a4a2a" opacity=".2"/><rect x="{x-66}" y="{y}" width="132" height="92" rx="12" fill="url(#gWood)"/>'
            f'<rect x="{x-66}" y="{y+40}" width="132" height="10" fill="#8a5a30" opacity=".6"/><path d="M{x-58},{y+8} L{x+58},{y+84} M{x+58},{y+8} L{x-58},{y+84}" stroke="#8a5a30" stroke-width="9" opacity=".5"/>'
            f'<rect x="{x-70}" y="{y-6}" width="140" height="14" rx="6" fill="#e2a868"/></g>')

WORDS = [
    ("wWhich", ["कौन-सी गाड़ी?"], ["Which vehicle?"], "#d84315"),
    ("wClue1", ["पहिये + घंटी"], ["Wheels + a bell"], "#c62828"),
    ("wTell", ["बताओ!"], ["Tell me!"], "#6a1fc2"),
    ("wCycle", ["साइकिल"], ["Cycle"], "#c62828"),
    ("wWho", ["अब कौन?"], ["Who now?"], "#d84315"),
    ("wTurn", ["मेरी बारी?"], ["My turn?"], "#00838f"),
    ("wListen", ["पहले सुनो!"], ["Listen first!"], "#2e7d32"),
    ("wClue2", ["छोटे पहिये"], ["Small wheels"], "#0277bd"),
    ("wScooter", ["स्कूटर"], ["Scooter"], "#0277bd"),
    ("wWell", ["शाबाश!"], ["Well done!"], "#2e7d32"),
    ("wUp", ["ऊपर देखो!"], ["Look up!"], "#6a1fc2"),
    ("wBlades", ["घूमते पंखे"], ["Spinning blades"], "#e65100"),
    ("wGuess", ["तुम बताओ!"], ["You guess!"], "#c2185b"),
    ("wHeli", ["हेलीकॉप्टर"], ["Helicopter"], "#e65100"),
    ("wMe", ["घर्र-घर्र!"], ["Whirr! Whirr!"], "#5c6bc0"),
    ("wHat", ["घंटी टोपी!"], ["Bell hat!"], "#c62828"),
    ("wRule", ["पहले सुनो, फिर बताओ!"], ["Listen first, then guess!"], "#2e7d32"),
    ("wNext", ["कल कौन-सी?"], ["Which one tomorrow?"], "#c2185b"),
    ("wBye", ["कल फिर मिलेंगे!"], ["See you tomorrow!"], "#6a1fc2"),
]
PILLS = [("साइकिल", "Cycle", "#c62828"), ("स्कूटर", "Scooter", "#0277bd"), ("हेलीकॉप्टर", "Helicopter", "#e65100")]
def overlays():
    w = '<div class="badge">गोलू की पहेली #12 · Golu\'s Riddles</div>'
    for i, his, ens, hc in WORDS:
        w += (f'<div class="word" id="{i}"><div class="card">' + "".join(f'<div class="hi" style="color:{hc}">{h}</div>' for h in his)
              + "".join(f'<div class="en" style="color:#1565c0">{e}</div>' for e in ens) + '</div></div>')
    w += '<div class="pills" id="pills">' + "".join(f'<div class="pill" id="pl{k}"><div class="ph" style="color:{c}">{h}</div><div class="pe">{e}</div></div>' for k, (h, e, c) in enumerate(PILLS)) + '</div>'
    w += '<div class="dots" id="dots"><span id="d0"></span><span id="d1"></span><span id="d2"></span></div>'
    return w

# Mithu's hat #51 = the red bell ribbon
HATG = f'<g id="m-hat"><g transform="translate({HATL[0]},{HATL[1]}) rotate(25) scale(1.5)">{P.bellribbon()}</g></g>'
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
def dots(t0, d=1.5):
    tl(f'tl.set("#dots",{{opacity:1}},{f(t0)}); tl.set("#dots",{{opacity:0}},{f(t0+d)});')
    for k in range(3):
        tl(f'tl.fromTo("#d{k}",{{opacity:0,scale:.2}},{{opacity:1,scale:1,duration:.25,ease:"back.out(3)",immediateRender:false}},{f(t0+.1+k*d/3.2)});')
def lean(t, a, d=.3, ease="power2.out"):
    tl(f'tl.to("#lean",{{attr:{{transform:"rotate({a})"}},duration:{d},ease:"{ease}"}},{f(t)});')
def vmove(sel, t, x0, x1, d, y=LANE_Y, s=1.0, ease="power1.inOut"):
    tl(f'tl.fromTo("{sel}",{{attr:{{transform:"{vtf(x0, y, s)}"}}}},{{attr:{{transform:"{vtf(x1, y, s)}"}},duration:{d:.2f},ease:"{ease}",immediateRender:false}},{f(t)});')
def spin(sel, t, d, r=46, rev=False):
    # wheel spokes rotate (vehicle faces left, so a leftward roll is positive rotation in local coords)
    rot = 360 * (d * 1.2)
    tl(f'tl.fromTo("{sel}",{{rotation:0}},{{rotation:{rot:.0f},svgOrigin:"0 0",duration:{d:.2f},ease:"power1.inOut",immediateRender:false}},{f(t)});')
def jiggle(sel, t, n=3, a=4):
    tl(f'tl.fromTo("{sel}",{{rotation:0}},{{rotation:{a},transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:{2*n-1},immediateRender:false}},{f(t)});')

def build():
    tl('gsap.set(".word",{opacity:0,scale:.3}); gsap.set(".spk",{opacity:0}); gsap.set(".pill",{opacity:0}); gsap.set("#pills",{opacity:0}); gsap.set("#dots",{opacity:0}); gsap.set("#dots span",{opacity:0});')
    tl('gsap.set("#g-trunk",{svgOrigin:"0 -352",rotation:-30}); gsap.set("#g-ear",{svgOrigin:"-90 -380"}); gsap.set("#g-ear2",{svgOrigin:"90 -380"});')
    tl('gsap.set("#b-earL",{svgOrigin:"-40 -300"}); gsap.set("#b-earR",{svgOrigin:"44 -300"}); gsap.set("#cam",{transformOrigin:"0px 0px"});')
    tl('gsap.set("#m-hat",{opacity:0}); gsap.set("#b-stars",{opacity:0}); gsap.set("#heroot",{opacity:1});')
    nb = int(DUR / BEAT)
    tl(f'tl.to("#g-body",{{scaleY:.955,scaleX:1.022,svgOrigin:"0 0",duration:{BEAT/2},yoyo:true,repeat:{nb*2-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#g-head",{{y:8,rotation:2,svgOrigin:"0 -240",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.1);')
    tl(f'tl.to("#m-wing",{{rotation:-6,svgOrigin:"-24 -140",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#mbob",{{y:-8,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.2);')
    tl(f'tl.to("#b-head",{{rotation:3,svgOrigin:"0 -150",duration:{BEAT},yoyo:true,repeat:{nb-3},ease:"sine.inOut"}},0.15);')
    tl(f'tl.to("#sunr",{{rotation:30,svgOrigin:"0 0",duration:{DUR},ease:"none"}},0);')
    tl(f'tl.fromTo("#cl0",{{x:0}},{{x:40,duration:{DUR},ease:"none"}},0); tl.fromTo("#cl1",{{x:0}},{{x:-30,duration:{DUR},ease:"none"}},0);')
    tl(f'tl.fromTo("#bcl",{{y:0}},{{y:-8,duration:1.2,yoyo:true,repeat:{int(DUR/1.2)},ease:"sine.inOut",immediateRender:false}},0);')
    tl(f'tl.fromTo("#rib",{{rotation:-5}},{{rotation:5,svgOrigin:"0 0",duration:.9,yoyo:true,repeat:{int(T["fan"]/.9)},ease:"sine.inOut",immediateRender:false}},0);')

    # ===== HOOK: bell rings, front wheel peeks, Golu leans in
    tl('gsap.set("#gwrap .pup",{x:13,y:-6}); gsap.set(".bpup",{x:12,y:-6}); gsap.set(".mpup",{x:5,y:0});')
    tl(f'gsap.set("#cyc",{{attr:{{transform:"{vtf(CY["p0"])}"}}}}); gsap.set("#lean",{{attr:{{transform:"rotate(5)"}}}}); gsap.set("#g-ear",{{rotation:-14}}); gsap.set("#g-ear2",{{rotation:14}});')
    tl(f'gsap.set("#sco",{{attr:{{transform:"{vtf(SCX["hide"])}"}}}}); gsap.set("#heli",{{attr:{{transform:"translate({HE["hide"][0]},{HE["hide"][1]}) scale({-HS},{HS})"}}}});')
    tl('gsap.set("#wWhich",{opacity:1,scale:1});')
    jiggle("#cybell", 0.08, 4, 14); jiggle("#cyc_in", 0.08, 2, 1.5)
    tl('tl.fromTo("#rgolu",{y:0},{y:-14,duration:.12,yoyo:true,repeat:1,immediateRender:false},0.12);')
    trunk(-12, CUE["g1"], .3); look(13, CUE["g1"], -4)
    tl('tl.to("#gwrap .pup",{scaleY:.1,transformOrigin:"50% 50%",duration:.05,yoyo:true,repeat:1},0.5);')
    mtalk("m1"); mlook(5, CUE["m1"], 1)
    tl(f'tl.to("#m-head",{{rotation:14,svgOrigin:"18 -140",duration:.18,yoyo:true,repeat:3}},{f(CUE["m1"])});')
    word_out("wWhich", END("m1") + .05)
    # ---- ROUND 1 clue: bell again, cycle rolls a little further (wheel + bell)
    p1 = T["peek1"]
    jiggle("#cybell", p1, 4, 14); vmove("#cyc", p1, CY["p0"], CY["p1"], .5); spin("#cyw2", p1, .5); spin("#cyw1", p1, .5)
    card("wClue1", CUE["g2"], END("m5") + .15)
    trunk(-4, CUE["g2"], .3); look(13, CUE["g2"], -2); lean(CUE["g2"], 7)
    mtalk("m5"); mlook(5, CUE["m5"], 0)
    tl(f'tl.fromTo("#mbody",{{scale:1}},{{scale:1.06,svgOrigin:"0 -100",duration:.25,yoyo:true,repeat:1,immediateRender:false}},{f(CUE["m5"])});')
    # ask the viewer + pause
    lean(CUE["g3"], 0, .35, "power2.inOut"); look(0, CUE["g3"], 4); trunk(-30, CUE["g3"], .3, "power2.inOut")
    card("wTell", CUE["g3"], T["rev1"] + .05); dots(T["pause1"], T["rev1"] - T["pause1"])
    tl(f'tl.fromTo("#rgolu",{{scale:1}},{{scale:1.04,svgOrigin:"0 0",duration:.3,ease:"power2.out",immediateRender:false}},{f(CUE["g3"])}); tl.to("#rgolu",{{scale:1,svgOrigin:"0 0",duration:.3}},{f(T["rev1"])});')
    # reveal: cycle rolls out at walking pace and stops
    r1 = T["rev1"]
    vmove("#cyc", r1, CY["p1"], CY["rev"], 1.0, ease="power2.out"); spin("#cyw1", r1, 1.0); spin("#cyw2", r1, 1.0); jiggle("#cybell", r1 + 1.0, 3, 12)
    look(8, r1, -2); sparkle_at(0, CUE["g4"])
    card("wCycle", CUE["g4"], END("m2") + .15)
    happy(CUE["g4"], END("g4") + .3); g_hop(CUE["g4"], 26); ears(CUE["g4"], -10, .2); ears(END("g4"), 0)
    bunny_cheer(CUE["k1"], .6); mtalk("m2"); mlook(5, CUE["m2"], 0)
    tl(f'tl.to("#m-wing",{{rotation:-30,svgOrigin:"-24 -140",duration:.12,yoyo:true,repeat:5}},{f(CUE["m2"])});')
    # cycle rolls away left along the lane (behind the fence and the cast)
    e1 = T["ex1"]
    vmove("#cyc", e1, CY["rev"], CY["out"], 3.0, ease="power1.in"); spin("#cyw1", e1, 3.0); spin("#cyw2", e1, 3.0)
    look(-6, e1 + .3, -4); blook(-8, e1 + .3, -4)

    # ===== ROUND 2: horn, headlight + mirror peek
    h1 = T["horn1"]
    vmove("#sco", h1 - .5, SCX["hide"], SCX["p0"], .5, ease="power2.out")
    tl(f'tl.fromTo("#sclamp",{{scale:1}},{{scale:1.25,svgOrigin:"112 -186",duration:.1,yoyo:true,repeat:3,immediateRender:false}},{f(h1)});')
    tl(f'tl.set("#scbeam",{{opacity:1}},{f(h1)}); tl.set("#scbeam",{{opacity:0}},{f(h1+.5)});')
    look(13, h1, -2); ears(h1, -16, .2); ears(h1 + .5, 0)
    card("wWho", CUE["g5"], END("g5") + .2); lean(CUE["g5"], 5)
    # PATIENCE: Bunny taps twice, reaches, stops, paw up
    ft = T["taps"]
    for j in range(2):
        tl(f'tl.fromTo("#b-foot",{{rotation:0}},{{rotation:-14,svgOrigin:"10 -8",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(ft+j*.2)});')
    tl(f'tl.to("#blean",{{attr:{{transform:"rotate(10)"}},duration:.25,ease:"power2.out"}},{f(ft+.45)}); tl.to("#blean",{{attr:{{transform:"rotate(0)"}},duration:.2,ease:"power2.inOut"}},{f(CUE["b1"])});')
    barm("R", -110, CUE["b1"], .25); blook(12, CUE["b1"], -4)
    tl(f'tl.to("#b-armR",{{rotation:-122,svgOrigin:"60 -148",duration:.14,yoyo:true,repeat:3,ease:"sine.inOut"}},{f(CUE["b1"]+.3)});')
    card("wTurn", CUE["b1"], END("b1") + .3); lean(CUE["b1"], 0); look(13, CUE["b1"], 4)
    g6 = CUE["g6"]
    g_nod(g6 - .5); g_nod(g6 - .15); barm("R", 0, g6 + .3, .25, "power2.inOut"); happy(g6, END("g6"))
    card("wListen", g6, END("g6") + .2)
    tl(f'tl.fromTo("#b-earL",{{rotation:0}},{{rotation:-18,duration:.2,yoyo:true,repeat:1,immediateRender:false}},{f(END("g6"))}); tl.fromTo("#b-earR",{{rotation:0}},{{rotation:16,duration:.22,yoyo:true,repeat:1,immediateRender:false}},{f(END("g6")+.06)});')
    # horn again + small front wheel shows
    h2 = T["horn2"]
    vmove("#sco", h2, SCX["p0"], SCX["p1"], .45, ease="power2.out"); spin("#scw2", h2, .45, 30); spin("#scw1", h2, .45, 30)
    tl(f'tl.fromTo("#sclamp",{{scale:1}},{{scale:1.25,svgOrigin:"112 -186",duration:.1,yoyo:true,repeat:3,immediateRender:false}},{f(h2+.4)}); tl.set("#scbeam",{{opacity:1}},{f(h2+.4)}); tl.set("#scbeam",{{opacity:0}},{f(h2+.9)});')
    card("wClue2", CUE["b2"], END("b2") + .1); blook(12, CUE["b2"], 2)
    barm("L", 70, CUE["b2"], .25); tl(f'tl.to("#b-armL",{{rotation:85,svgOrigin:"-60 -148",duration:.15,yoyo:true,repeat:3}},{f(CUE["b2"]+.3)});')
    tl(f'tl.fromTo("#b-head",{{rotation:0}},{{rotation:-8,svgOrigin:"0 -150",duration:.3,yoyo:true,repeat:1,immediateRender:false}},{f(CUE["b2"]+.2)});')
    barm("L", 0, END("b2"), .2, "power2.inOut")
    # reveal 2
    r2 = T["rev2"]
    vmove("#sco", r2, SCX["p1"], SCX["rev"], 1.0, ease="power2.out"); spin("#scw1", r2, 1.0, 30); spin("#scw2", r2, 1.0, 30)
    tl(f'tl.fromTo("#sco_in",{{y:0}},{{y:-3,duration:.07,yoyo:true,repeat:{int(1.0/.07)},immediateRender:false}},{f(r2)}); tl.set("#scstand",{{opacity:1}},{f(r2+1.05)});')
    card("wScooter", CUE["b3"], END("m3") + .15); sparkle_at(1, CUE["b3"] + .1)
    bhappy(CUE["b3"], END("k2") + .3); b_hop(CUE["b3"], 40); bunny_cheer(CUE["b3"] + .1, .7)
    mtalk("m3"); mlook(5, CUE["m3"], 0); tl(f'tl.to("#m-wing",{{rotation:-30,svgOrigin:"-24 -140",duration:.12,yoyo:true,repeat:5}},{f(CUE["m3"])});')
    look(13, CUE["g7"], 6); happy(CUE["g7"], END("g7") + .3); card("wWell", CUE["g7"], END("g7") + .25)
    tl(f'tl.fromTo("#gsq",{{scaleY:1}},{{scaleY:.93,scaleX:1.04,svgOrigin:"0 0",duration:.12,yoyo:true,repeat:3,immediateRender:false}},{f(CUE["g7"]+.1)});')
    tl(f'tl.fromTo("#b-crown",{{rotation:-6}},{{rotation:6,svgOrigin:"0 -318",duration:.15,yoyo:true,repeat:3,immediateRender:false}},{f(CUE["g7"]+.2)});')
    # scooter rolls away left
    e2 = T["ex2"]
    tl(f'tl.set("#scstand",{{opacity:0}},{f(e2)});')
    vmove("#sco", e2, SCX["rev"], SCX["out"], 3.2, ease="power1.in"); spin("#scw1", e2, 3.2, 30); spin("#scw2", e2, 3.2, 30)

    # ===== ROUND 3: whirr from the sky, blades peek over the big cloud
    w0 = T["whirr"]
    tl(f'tl.to("#heli",{{attr:{{transform:"translate({HE["p"][0]},{HE["p"][1]}) scale({-HS},{HS})"}},duration:.8,ease:"power2.out"}},{f(w0)});')
    tl(f'tl.fromTo("#herot",{{scaleX:1}},{{scaleX:.2,duration:.07,repeat:{int((T["out3"]+1.6-w0)/.07)},yoyo:true,ease:"none",immediateRender:false}},{f(w0)});')
    tl(f'tl.fromTo("#hetrot",{{rotation:0}},{{rotation:3600,svgOrigin:"0 0",duration:{T["out3"]+1.6-w0:.2f},ease:"none",immediateRender:false}},{f(w0)});')
    look(10, w0, -16); blook(8, w0, -8); mlook(5, w0, -5); ears(w0, -12)
    card("wUp", CUE["g8"], END("g8") + .1)
    tl(f'tl.fromTo("#rgolu",{{y:0}},{{y:-12,duration:.12,yoyo:true,repeat:1,immediateRender:false}},{f(CUE["g8"])});')
    card("wBlades", CUE["g13"], END("m6") + .15); trunk(-50, CUE["g13"], .3)
    for j in range(4): tl(f'tl.to("#g-trunk",{{rotation:{-62 if j % 2 == 0 else -40},svgOrigin:"0 -352",duration:.14,ease:"sine.inOut"}},{f(CUE["g13"]+.3+j*.14)});')
    mtalk("m6"); mlook(5, CUE["m6"], -5)
    look(0, CUE["g9"], 4); trunk(-30, CUE["g9"], .3, "power2.inOut"); ears(CUE["g9"], 0)
    card("wGuess", CUE["g9"], T["rev3"] + .05); tl(f'tl.set("#dots",{{x:-210}},{f(T["pause3"]-.01)});'); dots(T["pause3"], T["rev3"] - T["pause3"])
    tl(f'tl.fromTo("#rgolu",{{scale:1}},{{scale:1.04,svgOrigin:"0 0",duration:.3,ease:"power2.out",immediateRender:false}},{f(CUE["g9"])}); tl.to("#rgolu",{{scale:1,svgOrigin:"0 0",duration:.3}},{f(T["rev3"])});')
    r3 = T["rev3"]
    tl(f'tl.to("#heli",{{attr:{{transform:"translate({HE["rev"][0]},{HE["rev"][1]}) scale({-HS},{HS})"}},duration:1.3,ease:"power2.inOut"}},{f(r3)});')
    tl(f'tl.fromTo("#heroot",{{rotation:0}},{{rotation:-6,svgOrigin:"0 -90",duration:.4,yoyo:true,repeat:1,immediateRender:false}},{f(r3)});')
    look(6, r3, -16); blook(4, r3, -8); mlook(3, r3, -5)
    card("wHeli", CUE["g10"], END("k3") + .2); sparkle_at(2, CUE["g10"] + .1)
    happy(CUE["g10"], END("k3")); garm("L", 80, CUE["g10"], .25); garm("R", -80, CUE["g10"] + .07, .25); garm("L", 0, END("k3"), .3, "power2.inOut"); garm("R", 0, END("k3") + .07, .3, "power2.inOut")
    bunny_cheer(CUE["k3"], .6)
    o3 = T["out3"]
    tl(f'tl.to("#heli",{{attr:{{transform:"translate({HE["out"][0]},{HE["out"][1]}) scale({-HS},{HS})"}},duration:1.6,ease:"power1.in"}},{f(o3)});')
    look(-10, o3 + .3, -14)
    # ===== Golu = helicopter: ear-fan lifts the bell ribbon onto Mithu
    fn = T["fan"]
    card("wMe", CUE["g14"], END("g14") + .15); happy(CUE["g14"] + D["g14"] * .45, END("g14"))
    for j in range(int(D["g14"] / .18)):
        t = CUE["g14"] + .2 + j * .18
        tl(f'tl.to("#g-ear",{{rotation:-32,duration:.09,yoyo:true,repeat:1,ease:"sine.inOut"}},{f(t)}); tl.to("#g-ear2",{{rotation:32,duration:.09,yoyo:true,repeat:1,ease:"sine.inOut"}},{f(t+.05)});')
    tl(f'tl.fromTo("#lean",{{attr:{{transform:"rotate(-3)"}}}},{{attr:{{transform:"rotate(3)"}},duration:.25,yoyo:true,repeat:{max(1,int(D["g14"]/.25)-1)},ease:"sine.inOut",immediateRender:false}},{f(CUE["g14"])}); tl.to("#lean",{{attr:{{transform:"rotate(0)"}},duration:.2}},{f(END("g14"))});')
    tl(f'tl.to("#rib",{{rotation:40,svgOrigin:"0 0",duration:.2,yoyo:true,repeat:3}},{f(fn-.6)});')
    tl(f'tl.set("#ribw",{{opacity:0}},{f(fn)});')
    fly("#ribf", fn, RIB0, (HAT[0], HAT[1] - 30), 0, -360 + 25, 1.0, 1.5 * MS, 1.0, hide=False, mid=(330, 1060))
    ht = fn + 1.0
    tl(f'tl.to("#ribf",{{attr:{{transform:"{tfr(HAT[0], HAT[1], 25, 1.5*MS)}"}},duration:.12}},{f(ht)}); tl.set("#ribf",{{opacity:0}},{f(ht+.12)}); tl.set("#m-hat",{{opacity:1}},{f(ht+.12)});')
    tl(f'tl.fromTo("#m-all",{{scaleY:1}},{{scaleY:.88,svgOrigin:"0 0",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(ht+.12)});')
    sparkle_at(3, ht + .1); look(-13, fn + .2, -10); mlook(-2, fn + .3, -5)
    mtalk("m4"); card("wHat", CUE["m4"], END("m4") + .15)
    tl(f'tl.fromTo("#m-hat",{{rotation:0}},{{rotation:8,svgOrigin:"-4 -312",duration:.12,yoyo:true,repeat:5,immediateRender:false}},{f(CUE["m4"])});')
    tl(f'tl.to("#mbody",{{scale:1.06,svgOrigin:"0 -100",duration:.25,yoyo:true,repeat:1,ease:"sine.inOut"}},{f(CUE["m4"])});')
    happy(CUE["m4"] + .3, END("m4")); bhappy(CUE["m4"] + .3, END("m4"))
    # ===== RECAP
    onr = onsets("g11", 3)
    pills(onr[0] - .05, END("k4") - .1, onr)
    for t in onr: tl(f'tl.fromTo("#gsq",{{scaleY:1}},{{scaleY:.94,scaleX:1.03,svgOrigin:"0 0",duration:.13,yoyo:true,repeat:1,immediateRender:false}},{f(t)});')
    look(0, CUE["g11"], -10); happy(onr[2], onr[2] + .6)
    pill_hl(onsets("k4", 3)); bunny_cheer(CUE["k4"], .9)
    # ===== LESSON
    card("wRule", CUE["g12"], END("k5") + .15); look(0, CUE["g12"], 2)
    trunk(-60, CUE["g12"], .3); trunk(-30, END("g12"), .3, "power2.inOut"); ears(CUE["g12"], -8); ears(END("k5"), 0)
    tl(f'tl.to("#b-earL",{{rotation:-10,duration:.2,yoyo:true,repeat:1}},{f(CUE["g12"])}); tl.to("#b-earR",{{rotation:10,duration:.22,yoyo:true,repeat:1}},{f(CUE["g12"]+.06)});')
    happy(CUE["k5"], END("k5")); bhappy(CUE["k5"], END("k5"))
    # ===== TEASE + BYE
    card("wNext", CUE["x1"], CUE["x2"] - .05); look(0, CUE["x1"], 4)
    tl(f'tl.fromTo("#rgolu",{{scale:1}},{{scale:1.05,svgOrigin:"0 0",duration:.3,ease:"power2.out",immediateRender:false}},{f(CUE["x1"])}); tl.to("#rgolu",{{scale:1,svgOrigin:"0 0",duration:.3,ease:"power2.inOut"}},{f(CUE["x2"]-.1)});')
    tl(f'tl.fromTo("#g-head",{{rotation:0}},{{rotation:-6,svgOrigin:"0 -240",duration:.3,yoyo:true,repeat:1,immediateRender:false}},{f(T["pause"])});')
    by = CUE["x2"]
    word_in("wBye", by); word_out("wBye", DUR - .62)
    happy(by + .05, END("x3")); garm("R", -85, by + .1, .2); tl(f'tl.to("#g-armR",{{rotation:-65,svgOrigin:"128 -226",duration:.16,yoyo:true,repeat:5}},{f(by+.3)});')
    garm("R", 0, by + 1.4, .25, "power2.inOut")
    barm("R", -110, by + .15, .2); tl(f'tl.to("#b-armR",{{rotation:-95,svgOrigin:"60 -148",duration:.15,yoyo:true,repeat:3}},{f(by+.35)});'); barm("R", 0, by + 1.1, .3, "power2.inOut")
    bhappy(CUE["x3"], END("x3"))
    # ===== LOOP: wheel peeks again, Golu leans in, ribbon back on the picket
    lp = DUR - .55
    vmove("#cyc", lp, CY["hide"], CY["p0"], .45, ease="power2.out"); spin("#cyw2", lp, .45)
    tl(f'tl.to("#m-hat",{{opacity:0,duration:.3}},{f(lp)}); tl.to("#ribw",{{opacity:1,duration:.3}},{f(lp)});')
    lean(lp, 5, .4); look(13, lp, -6); blook(12, lp, -6); mlook(5, lp, 0); trunk(-30, lp, .3, "power2.inOut")
    tl(f'tl.to("#g-ear",{{rotation:-14,duration:.3}},{f(lp)}); tl.to("#g-ear2",{{rotation:14,duration:.3}},{f(lp)});')
    word_in("wWhich", DUR - .5)
    t = 3.0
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
    golu = (f'<ellipse cx="{GX}" cy="{GY+8}" rx="160" ry="22" fill="#5a4a2a" opacity=".22"/>'
            f'<g id="pgolu" transform="translate({GX},{GY}) scale({GS})"><g id="rgolu"><g id="lean" transform="rotate(0)"><g id="gsq"><g id="gwrap" filter="url(#f3d)">{GOLU}</g></g></g></g></g>')
    bunny = (f'<g id="pbunny" transform="translate({BUN[0]},{BUN[1]}) scale({BS})"><g id="rbunny"><g id="blean" transform="rotate(0)">'
             f'<g filter="url(#f3d)">{BUNNY}</g></g></g></g>')
    cyc = f'<g id="cyc" transform="{vtf(CY["p0"])}"><g id="cyc_in" filter="url(#f3d)">{P.cycle("cy")}</g></g>'
    sco = f'<g id="sco" transform="{vtf(SCX["hide"])}"><g id="sco_in" filter="url(#f3d)">{P.scooter("sc")}</g></g>'
    heli = f'<g id="heli" transform="translate({HE["hide"][0]},{HE["hide"][1]}) scale({-HS},{HS})"><g id="heroot">{P.heli("he")}</g></g>'
    rib = f'<g id="ribw" transform="translate({RIB0[0]},{RIB0[1]})"><g id="rib">{P.bellribbon()}</g></g>'
    ribf = f'<g id="ribf" opacity="0" transform="{tfr(*RIB0, 0, 1)}">{P.bellribbon()}</g>'
    hay = f'<g transform="translate({HAY[0]},{HAY[1]})"><g filter="url(#f3d)">{P.haystack()}</g></g>'
    svg = f'''<svg id="world" viewBox="0 0 1080 1920" width="1080" height="1920" xmlns="http://www.w3.org/2000/svg">
<defs>{defs}<filter id="fblurH" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="5"/></filter></defs>
<g transform="translate({-X0*Z:.1f},{-Y0*Z:.1f}) scale({Z})">
{lane_set()}
{heli}
{bigcloud()}
<g transform="translate(40,0)">{'' }</g>
{cyc}{sco}
{hay}
{fence()}
{rib}
{mithu}
{crate()}
{golu}
{bunny}
{ribf}
<rect id="warm" x="0" y="0" width="1080" height="1920" fill="#ffb86b" opacity=".08" style="mix-blend-mode:screen"/>
{sparkle("sp0", 560, 1230, .9)}{sparkle("sp1", 590, 1210, .9)}{sparkle("sp2", 520, 760, 1.0)}{sparkle("sp3", *HAT, .9)}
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
.word{position:absolute;left:120px;width:768px;top:384px;text-align:center;line-height:1.08;white-space:nowrap}
.word .card{display:inline-block;background:rgba(255,246,232,.9);border-radius:48px;padding:8px 36px 14px}
.word .hi{font-size:96px;font-weight:800;-webkit-text-stroke:16px #fff;paint-order:stroke fill;text-shadow:0 10px 0 rgba(20,20,60,.22)}
.word .en{font-size:68px;font-weight:800;-webkit-text-stroke:14px #fff;paint-order:stroke fill;margin-top:4px;text-shadow:0 8px 0 rgba(20,20,60,.22)}
.badge{position:absolute;top:296px;left:120px;padding:10px 24px;border-radius:40px;background:rgba(255,255,255,.94);color:#d84315;font-size:34px;font-weight:800;box-shadow:0 6px 0 rgba(20,20,60,.2)}
.pills{position:absolute;left:120px;width:768px;top:400px;display:flex;justify-content:center;gap:12px}
.pill{width:248px;background:rgba(255,255,255,.95);border-radius:36px;padding:6px 4px 10px;text-align:center;box-shadow:0 6px 0 rgba(20,20,60,.2)}
.pill .ph{font-size:54px;font-weight:800;line-height:1.1;white-space:nowrap}
.pill .pe{font-size:40px;font-weight:800;color:#1565c0;line-height:1.05}
.dots{position:absolute;left:120px;width:768px;top:660px;display:flex;justify-content:center;gap:34px}
.dots span{display:block;width:44px;height:44px;border-radius:50%;background:#fff;box-shadow:0 5px 0 rgba(20,20,60,.25);border:8px solid #c2185b}
"""
    fit = """
function fitWords(){ document.querySelectorAll('.word .card > div, .pill .ph').forEach(function(el){
  if(!el.dataset.fs) el.dataset.fs = parseFloat(getComputedStyle(el).fontSize);
  var mw = el.classList.contains('ph') ? 236 : 700;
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
