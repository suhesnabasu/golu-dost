"""Golu & Dost Ep 15 — गोलू की कहानियाँ #4: माफ़ करना! | Saying Sorry (soft-3D glossy, Golu's kitchen on a WINTER EVENING,
NEW low wooden chowki + Bunny's carrot sun, Mithu's 8th hat = a carrot stick which he gives back).
usage: python3 gen_episode.py <project dir>   (needs timing.json next to this file and <proj>/assets/lips.json)"""
import json, math, sys, os, random
PROJ = sys.argv[1]; BEAT = 0.5
HERE = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(f"{HERE}/timing.json")); DUR = T["DUR"]; D = T["D"]
CUE = dict((k, v) for k, v in T["CUES"])
lips = json.load(open(f"{PROJ}/assets/lips.json"))
END = lambda lid: CUE[lid] + D[lid]
def f(v): return f"{v:.3f}"

# ---- v2 cast from the series template + glossy Mithu + v2 Bunny (Ep13 rigs)
tsrc = open("/home/claude/golu_pipeline/gen_episode_template.py").read()
ns = {"math": math}
exec(tsrc[tsrc.index("COLS = ["):tsrc.index("def overlays():")], ns)
rg, GOLU = ns["rg"], ns["GOLU"]
FLAP = '<path d="M-12,-238 l-34,58 l52,-30z" fill="#ff9a5c"/><circle cx="0" cy="-236" r="13" fill="#ffd24a"/>'
assert FLAP in GOLU
GOLU = GOLU.replace(FLAP, FLAP + '<g transform="translate(-52,-220)"><ellipse cx="-17" cy="0" rx="17" ry="12" fill="#ffc51c" transform="rotate(-18 -17 0)"/><ellipse cx="17" cy="0" rx="17" ry="12" fill="#ffc51c" transform="rotate(18 17 0)"/><circle r="12" fill="#ffd24a" stroke="#e09400" stroke-width="3"/><circle cx="-4" cy="-4" r="4" fill="#fff6c0"/></g>')
# worried brows (Ep11 idea) + frown inside a rest wrapper so lip-sync never re-shows the smile while Golu is sad
BROWS = ('<path d="M-104,-460 q34,-22 64,-6" stroke="#5a78cf" stroke-width="9" fill="none" stroke-linecap="round"/>\n'
         '    <path d="M40,-466 q30,-16 64,6" stroke="#5a78cf" stroke-width="9" fill="none" stroke-linecap="round"/>')
assert BROWS in GOLU
GOLU = GOLU.replace(BROWS, '<g id="g-brow">' + BROWS + '</g><g id="g-worry" opacity="0"><path d="M-106,-450 q30,-4 62,-30" stroke="#5a78cf" stroke-width="10" fill="none" stroke-linecap="round"/><path d="M44,-480 q32,26 62,30" stroke="#5a78cf" stroke-width="10" fill="none" stroke-linecap="round"/></g>')
SMILE = '<path id="g-smile" d="M-92,-296 q30,34 62,4" stroke="#7a2140" stroke-width="8" fill="#d23a5e" stroke-linecap="round"/>'
assert SMILE in GOLU
GOLU = GOLU.replace(SMILE, '<g id="g-rest">' + SMILE + '<path id="g-frown" d="M-90,-278 q30,-24 58,-2" stroke="#7a2140" stroke-width="8" fill="none" stroke-linecap="round" opacity="0"/></g>')
F3D = tsrc[tsrc.index('<filter id="f3d"'):tsrc.index('</filter>') + len('</filter>')]
MITHU = open(f"{HERE}/mithu_src.txt").read()
# Mithu's 8th hat: a CARROT STICK (block, sand, leaf, sock, web puff, feather, pom-pom, carrot)
def stick(w=24, l=96):
    return (f'<rect x="{-l/2}" y="{-w/2}" width="{l}" height="{w}" rx="{w/2}" fill="url(#gCarrot)"/>'
            f'<path d="M{-l/2+18},{-w/2+5} l{l-36},0" stroke="#ffd2a0" stroke-width="4" stroke-linecap="round" opacity=".75"/>'
            f'<path d="M{-l/2+30},{w/2-2} l6,-6 M{-l/2+56},{w/2-2} l6,-6" stroke="#d8641a" stroke-width="3" stroke-linecap="round" opacity=".6"/>')
HAT = f'<g id="m-hat" opacity="0"><g transform="translate(18,-262) rotate(-62)">{stick(32, 120)}</g></g>'
MITHU = MITHU.replace('<g id="m-beak">', HAT + '<g id="m-beak">', 1)
assert MITHU.count('id="m-hat"') == 1
BUNNY = open(f"{HERE}/bunny_v2.svg.txt").read()
i0 = BUNNY.index('<path id="b-sad"'); i1 = BUNNY.index('/>', BUNNY.index('<path id="b-smile"')) + 2
BUNNY = BUNNY[:i0] + '<g id="b-rest">' + BUNNY[i0:i1] + '</g>' + BUNNY[i1:]

def lg(id_, stops, x2=0, y2=1):
    return f'<linearGradient id="{id_}" x1="0" y1="0" x2="{x2}" y2="{y2}">' + "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops) + '</linearGradient>'
defs = ns["defs"] + F3D + "".join([
    rg("gMBody", [(0, "#b8ff8a"), (.5, "#4fd65a"), (1, "#1f9c3a")], "38%", "30%", "75%"),
    rg("gMHead", [(0, "#c9ff9c"), (.55, "#5ade62"), (1, "#25a540")], "38%", "30%", "75%"),
    rg("gMWing", [(0, "#5fe36a"), (1, "#178a33")], "40%", "30%", "80%"),
    rg("gBeak", [(0, "#ffb08a"), (.5, "#ff5a3c"), (1, "#d02a1a")], "35%", "30%", "75%"),
    rg("gBun", [(0, "#ffffff"), (.6, "#f1ecff"), (1, "#c7b8ef")], "38%", "30%", "75%"),
    rg("gBunIn", [(0, "#ffd3e2"), (1, "#f59ab9")], "45%", "40%", "70%"),
    rg("gRoti", [(0, "#fff1c9"), (.55, "#f5d28c"), (1, "#d9a55a")], "40%", "35%", "70%"),
    rg("gJar", [(0, "#ffffff"), (.5, "#d8f1ff"), (1, "#9fcde8")], "35%", "30%", "75%"),
    rg("gLamp", [(0, "#fff3c8"), (.35, "#ffd98a"), (1, "#ffd98a00")], "50%", "50%", "50%"),
    rg("gMoon", [(0, "#fffbe6"), (1, "#ffe7a0")], "40%", "35%", "70%"),
    rg("gPlate", [(0, "#ffffff"), (.7, "#eef4ff"), (1, "#c9d6ee")], "45%", "35%", "70%"),
    rg("gSlice", [(0, "#ffd08a"), (.45, "#ff9a3c"), (1, "#e8661a")], "45%", "40%", "60%"),
    rg("gPea", [(0, "#d6ff9a"), (.6, "#6ccf3a"), (1, "#3f9a22")], "35%", "30%", "75%"),
    rg("gCheekS", [(0, "#ff7a8a"), (1, "#ff7a8a00")], "50%", "50%", "50%"),
    lg("gCarrot", [(0, "#ffb05a"), (.55, "#ff8a2a"), (1, "#e0601a")]),
    lg("gWall", [(0, "#f9e6c8"), (.7, "#f6dcb4"), (1, "#efcd9c")]),
    lg("gWin", [(0, "#2d3f8e"), (.55, "#5b6fb8"), (1, "#f2a89a")]),
    lg("gFloor", [(0, "#f2d3a2"), (1, "#e4a86a")]),
    lg("gWood", [(0, "#d99a5b"), (1, "#a8693a")]),
    lg("gChowki", [(0, "#d8935a"), (1, "#a8642f")]),
    lg("gCounter", [(0, "#4fb3ad"), (1, "#3fa9a4")]),
    '<filter id="fblur" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="4"/></filter>',
    '<filter id="fmist" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="10"/></filter>',
    '<filter id="fsoft" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="9"/></filter>',
])

# ---- layout
GX, GY, GS = 320, 1690, .70          # Golu (left)
PX, PY = 600, 1586                   # plate centre on the chowki
BUN = (805, 1662); BS = .53; BUN_OFF = (1260, 1688)
MI = (800, 1250); MS = .55            # Mithu on the shelf, mirrored (faces left)
HATW = (MI[0] - 18 * MS, MI[1] - 262 * MS)   # carrot-hat position in the world
NR = 8
RAYS = []
for k in range(NR):
    a = math.radians(-90 + k * 360 / NR)
    x, y = PX + 98 * math.cos(a), PY + 98 * .62 * math.sin(a)
    rot = math.degrees(math.atan2(.62 * math.sin(a), math.cos(a)))
    RAYS.append((x, y, rot))
MITHU_RAY = 1                        # the ray that lands on Mithu's head
# where each carrot lands when scattered (world), and the extra spin
SCAT = [(500, 1745, 140), (None, None, 300), (760, 1770, -160), (930, 1790, 210), (660, 1800, -250), (420, 1790, 190), (190, 1750, -130), (580, 1720, 260)]

WORDS = [  # id, hindi, english, hi colour, en colour
    ("wCarrot", "गाजर!", "Carrots!", "#cc520c", "#1565c0"),
    ("wOops", "धप्प!", "Oops!", "#d81b60", "#1565c0"),
    ("wHat", "मेरी टोपी!", "My hat!", "#16802c", "#1565c0"),
    ("wSun", "गाजर का सूरज", "Carrot sun", "#cc520c", "#1565c0"),
    ("wAcc", "ग़लती से हुआ", "It was an accident", "#6a1fc2", "#1565c0"),
    ("wSad", "बनी उदास है", "Bunny is sad", "#3f51b5", "#1565c0"),
    ("wBad", "मुझे बुरा लग रहा है", "I feel bad", "#3f51b5", "#1565c0"),
    ("wBreathe", "रुको, साँस लो", "Stop, breathe", "#00897b", "#1565c0"),
    ("wSorry", "माफ़ करना", "I'm sorry", "#d81b60", "#1565c0"),
    ("wOk", "कोई बात नहीं", "It's okay", "#2e7d32", "#1565c0"),
    ("wFix", "मिलकर ठीक करें", "Let's fix it together", "#cc520c", "#1565c0"),
    ("wSmile", "सूरज मुस्कुराया!", "The sun smiled!", "#cc520c", "#1565c0"),
    ("wQ", "ग़लती हो जाए तो?", "Oops — what do we say?", "#6a1fc2", "#1565c0"),
    ("wSorry2", "माफ़ करना", "I'm sorry", "#d81b60", "#1565c0"),
    ("wBye", "कल फिर मिलेंगे!", "See you tomorrow!", "#d81b60", "#1565c0"),
]

def overlays():
    w = ""
    for i, hi, en, hc, ec in WORDS:
        w += f'<div class="word" id="{i}"><div class="hi" style="color:{hc}">{hi}</div><div class="en" style="color:{ec}">{en}</div></div>'
    w += '<div class="fixpill" id="wFixP"><div class="hi">मिलकर ठीक करें</div><div class="en">Let\'s fix it together</div></div>'
    return w + '<div class="badge">गोलू की कहानियाँ #4 · Golu\'s Stories</div>'

J = []
def tl(s): J.append(s)
def word_in(i, t, punch=True):
    tl(f'tl.fromTo("#{i}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.32,ease:"back.out(2.6)",immediateRender:false}},{f(t)});')
    if punch: tl(f'tl.fromTo("#punch",{{scale:1}},{{scale:1.04,duration:.14,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def word_out(i, t): tl(f'tl.to("#{i}",{{opacity:0,scale:.6,duration:.18,ease:"power2.in"}},{f(t)});')
def card(i, t0, t1, punch=True): word_in(i, t0, punch); word_out(i, t1 - .18)
def happy(t0, t1):
    tl(f'tl.set("#g-eyes",{{opacity:0}},{f(t0)}); tl.set("#g-happy",{{opacity:1}},{f(t0)}); tl.set("#g-eyes",{{opacity:1}},{f(t1)}); tl.set("#g-happy",{{opacity:0}},{f(t1)});')
def worry(t0, t1):
    tl(f'tl.set("#g-brow",{{opacity:0}},{f(t0)}); tl.set("#g-worry",{{opacity:1}},{f(t0)}); tl.set("#g-smile",{{opacity:0}},{f(t0)}); tl.set("#g-frown",{{opacity:1}},{f(t0)});')
    tl(f'tl.set("#g-brow",{{opacity:1}},{f(t1)}); tl.set("#g-worry",{{opacity:0}},{f(t1)}); tl.set("#g-smile",{{opacity:1}},{f(t1)}); tl.set("#g-frown",{{opacity:0}},{f(t1)});')
def bsad(t0, t1):
    tl(f'tl.set("#b-smile",{{opacity:0}},{f(t0)}); tl.set("#b-sad",{{opacity:1}},{f(t0)}); tl.set("#b-sad",{{opacity:0}},{f(t1)}); tl.set("#b-smile",{{opacity:1}},{f(t1)});')
    # ears droop (offset, never in unison) and lift again
    tl(f'tl.to("#b-earL",{{rotation:-28,svgOrigin:"-44 -300",duration:.35,ease:"power2.out"}},{f(t0)}); tl.to("#b-earR",{{rotation:32,svgOrigin:"48 -300",duration:.4,ease:"power2.out"}},{f(t0+.08)});')
    tl(f'tl.to("#b-earL",{{rotation:0,svgOrigin:"-44 -300",duration:.35,ease:"back.out(2)"}},{f(t1)}); tl.to("#b-earR",{{rotation:0,svgOrigin:"48 -300",duration:.35,ease:"back.out(2)"}},{f(t1+.1)});')
def look(x, t, y=0): tl(f'tl.to("#gwrap .pup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def blook(x, t, y=0): tl(f'tl.to(".bpup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def trunk(rot, t, d=.25, ease="back.out(2)"): tl(f'tl.to("#g-trunk",{{rotation:{rot},svgOrigin:"0 -352",duration:{d},ease:"{ease}"}},{f(t)});')
def g_hop(t, h=50): tl(f'tl.fromTo("#rgolu",{{y:0}},{{y:{-h},duration:.22,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def golu_arm(side, rot, t, hold, d=.22):
    o = "-138 -170" if side == "L" else "138 -170"
    tl(f'tl.to("#g-arm{side}",{{rotation:{rot},svgOrigin:"{o}",duration:{d},ease:"back.out(2)"}},{f(t)}); tl.to("#g-arm{side}",{{rotation:0,svgOrigin:"{o}",duration:.3,ease:"power2.inOut"}},{f(t+hold)});')
def mithu_talk(t, dur):
    n = max(1, int(round(dur / 0.5)))
    tl(f'tl.to("#m-head",{{rotation:-10,svgOrigin:"18 -140",duration:.25,yoyo:true,repeat:{2*n-1},ease:"sine.inOut"}},{f(t)});')
    tl(f'tl.to("#m-jaw",{{y:8,duration:.125,yoyo:true,repeat:{4*n-1}}},{f(t)});')
    tl(f'tl.to("#m-all",{{y:-24,duration:.25,yoyo:true,repeat:{2*n-1},ease:"power2.out"}},{f(t)});')
def m_wing(t, n=3): tl(f'tl.to("#m-wing",{{rotation:-30,svgOrigin:"-10 -130",duration:.12,yoyo:true,repeat:{2*n-1}}},{f(t)});')
def b_hop(t, h=46, d=.18): tl(f'tl.fromTo("#rbunny",{{y:0}},{{y:{-h},duration:{d},yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def cam(t, s, ox, oy, d=.6, ease="power2.inOut"):
    tl(f'tl.to("#cam",{{scale:{s},transformOrigin:"{ox}px {oy}px",duration:{d},ease:"{ease}"}},{f(t)});')
def carrot_fly(k, t, x1, y1, rot, d=.5, ease="power2.out", arc=-140):
    """move carrot k (relative to its ray spot) to world (x1,y1) along a small arc"""
    x0, y0, _ = RAYS[k]
    dx, dy = x1 - x0, y1 - y0
    tl(f'tl.to("#cr{k}",{{x:{dx/2:.1f},y:{min(dy, 0)/2 + arc:.1f},duration:{d/2},ease:"power1.out"}},{f(t)});')
    tl(f'tl.to("#cr{k}",{{x:{dx:.1f},y:{dy:.1f},duration:{d/2},ease:"power1.in"}},{f(t + d/2)});')
    tl(f'tl.to("#crr{k}",{{rotation:{rot},svgOrigin:"0 0",duration:{d},ease:"none"}},{f(t)});')
def carrot_home(k, t, d=.34):
    tl(f'tl.to("#cr{k}",{{x:0,y:0,duration:{d},ease:"back.out(1.6)"}},{f(t)});')
    tl(f'tl.to("#crr{k}",{{rotation:0,svgOrigin:"0 0",duration:{d},ease:"power2.out"}},{f(t)});')

def build():
    tl('tl.set(".word",{opacity:0,scale:.3},0); tl.set("#wFixP",{opacity:0},0);')
    tl('tl.set("#g-trunk",{svgOrigin:"0 -352"},0); tl.set("#g-ear",{svgOrigin:"-90 -380"},0); tl.set("#g-ear2",{svgOrigin:"90 -380"},0);')
    nb = int(DUR / BEAT)
    # idle life (finite repeats so the timeline stays seekable)
    tl(f'tl.to("#g-body",{{scaleY:.97,scaleX:1.015,svgOrigin:"0 0",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#g-head",{{y:7,rotation:2,svgOrigin:"0 -240",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.1);')
    tl(f'tl.to("#g-ear",{{rotation:-7,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.16);')
    tl(f'tl.to("#g-ear2",{{rotation:6,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.3);')
    tl(f'tl.to("#mbob",{{y:-8,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.2);')
    tl(f'tl.to("#bbob",{{y:-6,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.05);')
    tl(f'tl.fromTo("#lampglow",{{opacity:.85}},{{opacity:1,duration:{BEAT*4},yoyo:true,repeat:{nb//4-1},ease:"sine.inOut",immediateRender:false}},0);')
    tl(f'tl.to(".twk",{{opacity:.25,duration:{BEAT*2},yoyo:true,repeat:{nb//2-1},ease:"sine.inOut",stagger:.3}},0);')
    tl(f'tl.fromTo("#mist0",{{x:-20}},{{x:30,duration:{DUR},ease:"none",immediateRender:false}},0);')
    # FRAME 1 = Golu sniffing the carrot sun (trunk up toward the plate) — the loop's last frame matches
    tl('tl.set("#gwrap .pup",{x:12,y:6},0); tl.set("#g-trunk",{rotation:-34,svgOrigin:"0 -352"},0);')
    tl('tl.set(".bpup",{x:-8,y:4},0); tl.set("#cam",{scale:1.22,transformOrigin:"500px 1640px"},0);')
    # ---------- HOOK: "पों पों! गाजर!" → trunk swing → carrots fly, one onto Mithu
    card("wCarrot", 0.15, T["hit"] + .05, punch=False)
    tl(f'tl.fromTo("#punch",{{scale:1.05}},{{scale:1,duration:.6,ease:"power2.out",immediateRender:false}},0);')
    tl(f'tl.fromTo("#g-trunk",{{rotation:-34}},{{rotation:-12,svgOrigin:"0 -352",duration:.12,yoyo:true,repeat:3,ease:"sine.inOut",immediateRender:false}},0.12);')   # excited trumpet wiggle
    happy(0.1, T["swing"])
    # anticipation (lean back) → swing (lean right) → settle
    tl(f'tl.to("#rgolu",{{rotation:-4,svgOrigin:"0 0",duration:.18,ease:"power2.out"}},{f(T["swing"]-.18)});')
    trunk(-78, T["swing"], .2, "power3.out")
    tl(f'tl.to("#rgolu",{{rotation:7,svgOrigin:"0 0",duration:.2,ease:"power3.out"}},{f(T["swing"])}); tl.to("#rgolu",{{rotation:0,svgOrigin:"0 0",duration:.5,ease:"back.out(2)"}},{f(T["swing"]+.25)});')
    trunk(-20, T["swing"] + .3, .4, "power2.inOut")
    tl(f'tl.fromTo("#swish",{{opacity:.95}},{{opacity:0,duration:.35,immediateRender:false}},{f(T["swing"]+.05)});')
    card("wOops", T["hit"], T["hat"] + .3, punch=True)
    tl(f'tl.fromTo("#cam",{{x:0}},{{x:12,duration:.05,yoyo:true,repeat:5,ease:"sine.inOut",immediateRender:false}},{f(T["hit"])});')
    for k, (x1, y1, rot) in enumerate(SCAT):
        if k == MITHU_RAY:
            carrot_fly(k, T["hit"], HATW[0], HATW[1], -62 - RAYS[k][2] + 360, .5, arc=-120)
        else:
            carrot_fly(k, T["hit"] + .02 * k, x1, y1, rot, .5 + .03 * k, arc=-160 - 20 * (k % 3))
    tl(f'tl.set("#cr{MITHU_RAY}",{{opacity:0}},{f(T["hat"])}); tl.set("#m-hat",{{opacity:1}},{f(T["hat"])});')
    tl(f'tl.fromTo("#mbonk",{{opacity:1,scale:.4}},{{opacity:0,scale:1.3,svgOrigin:"{HATW[0]} {HATW[1]}",duration:.45,ease:"power2.out",immediateRender:false}},{f(T["hat"])});')
    look(-2, T["hit"] + .1, 0); look(14, T["hat"] - .05, -14)          # eyes follow the carrot up to Mithu
    card("wHat", T["m1"], END("m1") + .1)
    mithu_talk(CUE["m1"], D["m1"]); m_wing(CUE["m1"])
    # ---------- Bunny zooms in, stops, sees the mess
    tl(f'tl.fromTo("#pbunny",{{attr:{{transform:"translate({BUN_OFF[0]},{BUN_OFF[1]}) scale({BS})"}}}},{{attr:{{transform:"translate({BUN[0]-40},{BUN[1]}) scale({BS})"}},duration:.2,ease:"power3.out",immediateRender:false}},{f(T["bun_in"])});')
    tl(f'tl.to("#pbunny",{{attr:{{transform:"translate({BUN[0]},{BUN[1]}) scale({BS})"}},duration:.3,ease:"back.out(3)"}},{f(T["bun_in"]+.2)});')
    tl(f'tl.fromTo("#speedb",{{opacity:.9}},{{opacity:0,duration:.4,immediateRender:false}},{f(T["bun_in"])});')
    look(16, T["bun_in"] + .1, 2)
    blook(-10, T["b1"], 8)                                              # Bunny looks down at the plate
    card("wSun", T["b1"], END("b2") + .1)
    bsad(T["b1"] + .3, T["b3"])
    tl(f'tl.fromTo("#rbunny",{{scaleY:1}},{{scaleY:.93,svgOrigin:"0 0",duration:.3,ease:"power2.out",immediateRender:false}},{f(T["b2"])}); tl.to("#rbunny",{{scaleY:1,svgOrigin:"0 0",duration:.4,ease:"back.out(2)"}},{f(T["b3"])});')
    # ---------- FEELING: close on Golu; worried face; "ग़लती से…", "बनी उदास है", "मुझे बुरा…"
    cam(T["push"], 1.6, 270, 1440, .7)
    tl(f'tl.to("#pbunny",{{opacity:0,duration:.25}},{f(T["push"]+.45)}); tl.to("#pbunny",{{opacity:1,duration:.25}},{f(T["g4"]-.35)});')
    worry(T["push"], T["g4"] + .2)
    trunk(14, T["push"], .4, "power2.inOut")                              # trunk curls in (shy)
    look(4, T["g1"], 14)
    card("wAcc", T["g1"], END("g1") + .15)
    look(18, T["g1b"], 4)
    card("wSad", T["g1b"], END("g1b") + .15)
    look(2, T["g2"], 18)                                                 # eyes down
    golu_arm("L", 36, T["g2"], D["g2"] + .1)
    card("wBad", T["g2"], END("g2") + .15)
    # calm breath (Ep8 callback): belly swells in, then out
    card("wBreathe", T["g3"], T["breath"] + 1.4)
    tl(f'tl.to("#rgolu",{{scaleX:1.07,scaleY:1.05,svgOrigin:"0 0",duration:.7,ease:"sine.inOut"}},{f(T["breath"])}); tl.to("#rgolu",{{scaleX:1,scaleY:1,svgOrigin:"0 0",duration:.7,ease:"sine.inOut"}},{f(T["breath"]+.7)});')
    tl(f'tl.set("#g-eyes",{{opacity:0}},{f(T["breath"])}); tl.set("#g-happy",{{opacity:1}},{f(T["breath"])}); tl.set("#g-eyes",{{opacity:1}},{f(T["breath"]+1.3)}); tl.set("#g-happy",{{opacity:0}},{f(T["breath"]+1.3)});')
    tl(f'tl.fromTo("#puff",{{opacity:.8,x:0,y:0,scale:.5}},{{opacity:0,x:60,y:-30,scale:1.3,svgOrigin:"0 0",duration:.8,ease:"power1.out",immediateRender:false}},{f(T["breath"]+.75)});')
    # ---------- SORRY: camera back to the two-shot, Golu steps to Bunny
    cam(T["g4"] - .35, 1.22, 500, 1640, .6)
    tl(f'tl.to("#rgolu",{{x:46,duration:.4,ease:"power2.inOut"}},{f(T["g4"]-.3)});')
    look(18, T["g4"] - .2, 0); trunk(-10, T["g4"])
    card("wSorry", T["g4"], END("m2") + .1)
    tl(f'tl.to("#wSorry .en",{{scale:1.18,duration:.15,yoyo:true,repeat:1}},{f(CUE["k1"])}); tl.to("#wSorry .en",{{scale:1.18,duration:.15,yoyo:true,repeat:1}},{f(CUE["m2"])});')
    mithu_talk(CUE["m2"], D["m2"]); m_wing(CUE["m2"])
    # Bunny forgives right after the sorry
    blook(-14, T["b3"] - .1, 0)
    b_hop(T["b3"], 60); b_hop(T["b3"] + .45, 36)
    tl(f'tl.set("#b-eyes",{{opacity:0}},{f(T["b3"])}); tl.set("#b-happy",{{opacity:1}},{f(T["b3"])}); tl.set("#b-eyes",{{opacity:1}},{f(END("k2"))}); tl.set("#b-happy",{{opacity:0}},{f(END("k2"))});')
    tl(f'tl.fromTo("#b-stars",{{opacity:0,scale:.3}},{{opacity:1,scale:1,svgOrigin:"0 -200",duration:.3,ease:"back.out(2)",immediateRender:false}},{f(T["b3"])}); tl.to("#b-stars",{{opacity:0,duration:.3}},{f(END("k2"))});')
    card("wOk", T["b3"], END("k2") + .15)
    tl(f'tl.to("#b-armL",{{rotation:60,svgOrigin:"-66 -146",duration:.22,ease:"back.out(2)"}},{f(T["b3"])}); tl.to("#b-armL",{{rotation:0,svgOrigin:"-66 -146",duration:.3}},{f(END("k2"))});')
    happy(T["k2"], END("k2") + .3); tl(f'tl.to("#rgolu",{{x:0,duration:.4,ease:"power2.inOut"}},{f(END("k2"))});')
    # ---------- FIX IT TOGETHER
    card("wFix", T["g5"], END("m2b") + .1)
    golu_arm("R", -80, T["g5"], 1.0); g_hop(T["g5"] + .1, 40)
    mithu_talk(CUE["m2b"], D["m2b"]); m_wing(CUE["m2b"])
    tl(f'tl.to("#wFix .en",{{scale:1.15,duration:.15,yoyo:true,repeat:1}},{f(CUE["m2b"])});')
    tl(f'tl.fromTo("#wFixP",{{opacity:0,y:-30}},{{opacity:1,y:0,duration:.3,ease:"back.out(2)",immediateRender:false}},{f(T["mont"])}); tl.to("#wFixP",{{opacity:0,duration:.2}},{f(T["smile"]-.1)});')
    # montage: carrots come home one per 0.55 s — Bunny zooms (fast, for good!), Golu uses his trunk
    order = [k for k in (0, 2, 3, 4, 5, 6, 7) if k != MITHU_RAY]
    for j, k in enumerate(order[:6]):
        t = T["mont"] + .55 * j
        carrot_home(k, t)
        if j % 2 == 0:
            b_hop(t - .05, 40, .14)
            tl(f'tl.fromTo("#rbunny",{{x:0}},{{x:-60,duration:.12,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t-.05)});')
        else:
            trunk(-62, t - .1, .15, "power2.out"); trunk(-10, t + .2, .25, "power2.inOut")
    last = [k for k in (0, 2, 3, 4, 5, 6, 7) if k not in order[:6]]
    for k in last: carrot_home(k, T["mont"] + .55 * 5 + .25)
    look(16, T["mont"], 6); blook(-12, T["mont"], 6)
    # Mithu gives his carrot hat back: "ये लो! ये लो!"
    mithu_talk(CUE["m3"], D["m3"]); m_wing(CUE["m3"], 4)
    tl(f'tl.set("#m-hat",{{opacity:0}},{f(T["toss"])}); tl.set("#cr{MITHU_RAY}",{{opacity:1,x:{HATW[0]-RAYS[MITHU_RAY][0]:.1f},y:{HATW[1]-RAYS[MITHU_RAY][1]:.1f}}},{f(T["toss"])}); tl.set("#crr{MITHU_RAY}",{{rotation:{-62-RAYS[MITHU_RAY][2]+360:.0f},svgOrigin:"0 0"}},{f(T["toss"])});')
    tl(f'tl.to("#cr{MITHU_RAY}",{{x:{(HATW[0]-RAYS[MITHU_RAY][0])/2:.1f},y:-120,duration:.3,ease:"power1.out"}},{f(T["toss"])}); tl.to("#cr{MITHU_RAY}",{{x:0,y:0,duration:.3,ease:"power1.in"}},{f(T["toss"]+.3)}); tl.to("#crr{MITHU_RAY}",{{rotation:0,svgOrigin:"0 0",duration:.6,ease:"power1.inOut"}},{f(T["toss"])});')
    look(14, T["toss"] - .1, -14); look(14, T["toss"] + .35, 6)
    # ---------- PAYOFF: the sun smiles
    tl(f'tl.fromTo("#sunface",{{opacity:0}},{{opacity:1,duration:.3,ease:"power2.out",immediateRender:false}},{f(T["smile"])});')
    tl(f'tl.fromTo("#sunglow",{{opacity:0}},{{opacity:.9,duration:.5,ease:"power2.out",immediateRender:false}},{f(T["smile"])}); tl.to("#sunglow",{{opacity:0,duration:.6}},{f(T["smile"]+1.2)});')
    cam(T["smile"] - .1, 1.42, PX - 20, PY - 80, .5)
    card("wSmile", T["g6"], END("g6") + .2)
    happy(T["g6"], END("g6") + .2); g_hop(T["g6"], 50); golu_arm("R", -70, T["g6"], .9)
    tl(f'tl.set("#b-eyes",{{opacity:0}},{f(T["g6"])}); tl.set("#b-happy",{{opacity:1}},{f(T["g6"])}); tl.set("#b-eyes",{{opacity:1}},{f(END("g6"))}); tl.set("#b-happy",{{opacity:0}},{f(END("g6"))});')
    b_hop(T["g6"] + .2, 50)
    for k in range(NR):
        tl(f'tl.fromTo("#crr{k}",{{scale:1}},{{scale:1.18,svgOrigin:"0 0",duration:.12,yoyo:true,repeat:1,immediateRender:false}},{f(T["g6"] + .06 * k)});')
    # ---------- LESSON to the viewer: question → pause → everyone answers
    cam(END("g6") + .2, 1.22, 500, 1640, .5)
    look(0, T["g7"], 0); trunk(-40, T["g7"]); trunk(-10, END("g7") + .2)
    card("wQ", T["g7"], CUE["a1"] - .05)
    tl(f'tl.fromTo("#think",{{opacity:0,scale:.4}},{{opacity:1,scale:1,svgOrigin:"0 0",duration:.25,ease:"back.out(2)",immediateRender:false}},{f(END("g7")+.05)}); tl.to("#think",{{opacity:0,duration:.2}},{f(CUE["a1"]-.1)});')
    card("wSorry2", T["a1"], END("a1") + .15)
    tl(f'tl.to("#wSorry2 .en",{{scale:1.18,duration:.15,yoyo:true,repeat:1}},{f(T["a1"] + D["a1"]*.55)});')
    card("wFix", T["a2"], END("a2") + .1, punch=False)
    for lid in ("k1", "a1", "a2", "k3"):
        mithu_talk(CUE[lid], D[lid]); b_hop(CUE[lid], 30, .2)
    golu_arm("L", 60, T["a1"], .8); golu_arm("R", -60, T["a2"], .8)
    # ---------- BYE + loop back to frame 1
    card("wBye", T["g8"], DUR - .5, punch=False)
    tl(f'tl.to("#g-trunk",{{rotation:-30,svgOrigin:"0 -352",duration:.2,yoyo:true,repeat:5,ease:"sine.inOut"}},{f(T["g8"])});')
    look(0, T["g8"], 2)
    tl(f'tl.fromTo("#conf",{{opacity:1}},{{opacity:0,duration:.4,immediateRender:false}},{f(DUR-1.1)});')
    for k in range(18):
        rnd = random.Random(k)
        x0 = rnd.uniform(80, 1000); tl(f'tl.fromTo("#cf{k}",{{x:{x0:.0f},y:-40,rotation:0}},{{x:{x0 + rnd.uniform(-90, 90):.0f},y:{rnd.uniform(1100, 1500):.0f},rotation:{rnd.uniform(-400, 400):.0f},duration:2.2,ease:"power1.in",immediateRender:false}},{f(T["g8"] - .2 + rnd.uniform(0, .5))});')
    # last 0.6 s = frame 1 again: sniffing the sun, trunk up, eyes on the plate, Bunny looking at it
    tl(f'tl.to("#gwrap .pup",{{x:12,y:6,duration:.3}},{f(DUR-.7)}); tl.to("#g-trunk",{{rotation:-34,svgOrigin:"0 -352",duration:.35,ease:"power2.out"}},{f(DUR-.6)});')
    tl(f'tl.to(".bpup",{{x:-8,y:4,duration:.3}},{f(DUR-.7)});')
    tl(f'tl.to("#pbunny",{{attr:{{transform:"translate({BUN_OFF[0]},{BUN_OFF[1]}) scale({BS})"}},duration:.25,ease:"power3.in"}},{f(DUR-.75)});')
    tl(f'tl.fromTo("#speedb",{{opacity:.9}},{{opacity:0,duration:.3,immediateRender:false}},{f(DUR-.7)});')
    tl(f'tl.set("#sunface",{{opacity:0}},{f(DUR-.05)});')
    tl(f'tl.to("#punch",{{scale:1.05,duration:.5,ease:"power2.in"}},{f(DUR-.5)});')
    # blinks (offset Golu / Bunny / Mithu)
    t = 1.9
    while t < DUR - 1:
        tl(f'tl.to("#gwrap .pup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t)});')
        tl(f'tl.to(".bpup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t+1.1)});')
        tl(f'tl.to(".mpup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t+.5)});')
        t += 3.1
    # lip-sync (pre-drawn mouths toggled by opacity, scale only with svgOrigin)
    def lipsync(levels, mouth, rest, origin, scales):
        Lv = list(levels)
        for i in range(1, len(Lv) - 1):
            if Lv[i] and not Lv[i-1] and not Lv[i+1]: Lv[i] = 0
        prev = 0
        for i, v in enumerate(Lv):
            t = round(i / lips["fps"], 3)
            if v == prev: continue
            if v == 0: tl(f'tl.set("{mouth}",{{opacity:0}},{t});tl.set("{rest}",{{opacity:1}},{t});')
            else: tl(f'tl.set("{mouth}",{{opacity:1,scaleY:{scales[v]},svgOrigin:"{origin}"}},{t});tl.set("{rest}",{{opacity:0}},{t});')
            prev = v
    g = [max(a, b) for a, b in zip(lips["golu"], lips["kids"])]
    bl = [max(a, b) for a, b in zip(lips["bunny"], lips["kids"])]
    lipsync(g, "#g-mouth", "#g-rest", "-62 -314", [0, .5, .8, 1.1])
    lipsync(bl, "#b-mouth", "#b-rest", "0 -204", [0, .55, .8, 1.05])

# ---------------- set: Golu's kitchen on a winter EVENING (Ep7 kitchen re-lit) ----------------
def kitchen():
    tiles = "".join(f'<rect x="{x}" y="{y}" width="58" height="58" rx="6" fill="{"#e6f6f2" if (x//60 + y//60) % 2 else "#d2eee8"}"/>' for x in range(0, 1080, 60) for y in range(1290, 1400, 60))
    floor = "".join(f'<rect x="{x}" y="{y}" width="118" height="78" fill="{"#f2d3a2" if (x//120 + y//80) % 2 else "#e4a86a"}"/>' for x in range(0, 1080, 120) for y in range(1500, 1920, 80))
    stars = "".join(f'<path class="twk" d="M{x},{y-9} l3,6 7,1 -5,5 1,7 -6,-3 -6,3 1,-7 -5,-5 7,-1Z" fill="#fff6c8"/>' for x, y in [(120, 730), (300, 712), (250, 790), (150, 860)])
    win = ('<g><rect x="56" y="666" width="300" height="340" rx="26" fill="url(#gWood)"/><rect x="74" y="684" width="264" height="304" rx="16" fill="url(#gWin)"/>'
           + stars +
           '<g transform="translate(272,760)"><circle r="40" fill="url(#gMoon)"/><circle cx="18" cy="-12" r="36" fill="#3d4f9c"/></g>'
           '<g filter="url(#fblur)"><ellipse cx="130" cy="975" rx="90" ry="26" fill="#4a5a9a"/><ellipse cx="290" cy="980" rx="110" ry="30" fill="#55659f"/></g>'
           '<g filter="url(#fmist)" opacity=".55"><rect id="mist0" x="60" y="920" width="280" height="40" rx="20" fill="#dfe6ff"/></g>'
           '<rect x="200" y="684" width="12" height="304" fill="url(#gWood)"/><rect x="74" y="830" width="264" height="12" fill="url(#gWood)"/>'
           '<path d="M50,662 Q120,760 92,1010 L44,1010 Z" fill="#ff8fb3"/><path d="M362,662 Q292,760 320,1010 L368,1010 Z" fill="#ff8fb3"/>'
           '<rect x="40" y="648" width="336" height="22" rx="11" fill="#d4566f"/><rect x="48" y="1000" width="318" height="20" rx="10" fill="url(#gWood)"/></g>')
    clock = ('<g><circle cx="990" cy="720" r="58" fill="#ff7a59"/><circle cx="990" cy="720" r="46" fill="#fffaf0"/>'
             + "".join(f'<circle cx="{990+37*math.sin(a*math.pi/6):.1f}" cy="{720-37*math.cos(a*math.pi/6):.1f}" r="4" fill="#7a4a2a"/>' for a in range(12)) +
             '<path d="M990,720 L990,758" stroke="#4a2a1a" stroke-width="7" stroke-linecap="round"/><path d="M990,720 L1018,704" stroke="#d81b60" stroke-width="5" stroke-linecap="round"/><circle cx="990" cy="720" r="6" fill="#4a2a1a"/></g>')
    shelf = ('<g><rect x="720" y="1248" width="360" height="22" rx="8" fill="url(#gWood)"/><path d="M760,1270 l20,36 M1040,1270 l-20,36" stroke="#a8693a" stroke-width="10" stroke-linecap="round"/>'
             '<g transform="translate(1000,1248)"><rect x="-30" y="-92" width="60" height="92" rx="16" fill="url(#gJar)"/><rect x="-34" y="-104" width="68" height="18" rx="7" fill="#ff7a59"/><rect x="-24" y="-40" width="48" height="36" rx="10" fill="#ffd36a" opacity=".85"/></g>'
             '<g transform="translate(1052,1248)"><rect x="-18" y="-62" width="36" height="62" rx="12" fill="url(#gJar)"/><rect x="-21" y="-72" width="42" height="14" rx="6" fill="#4fb3ff"/></g></g>')
    lamp = ('<g><path d="M540,0 L540,150" stroke="#7a5a3a" stroke-width="6"/>'
            '<path d="M470,206 Q540,128 610,206Z" fill="#ff8a5c"/><rect x="466" y="200" width="148" height="12" rx="6" fill="#e0643a"/>'
            '<ellipse cx="540" cy="216" rx="26" ry="14" fill="#fff6c8"/></g>')
    glow = '<g id="lampglow" style="mix-blend-mode:screen"><circle cx="540" cy="330" r="520" fill="url(#gLamp)" opacity=".55"/></g>'
    counter = ('<rect x="0" y="1400" width="1080" height="34" fill="url(#gCounter)"/><rect x="0" y="1430" width="1080" height="80" fill="#3a948f"/>'
               '<rect x="0" y="1430" width="1080" height="10" fill="#2f7a76" opacity=".6"/>'
               '<g transform="translate(150,1400)"><path d="M-70,-10 L70,-10 L56,-70 L-56,-70Z" fill="#c98a4a"/><path d="M-62,-30 L62,-30 M-58,-50 L58,-50" stroke="#a8693a" stroke-width="5"/>'
               '<circle cx="-24" cy="-78" r="26" fill="url(#gRoti)"/><circle cx="18" cy="-82" r="26" fill="url(#gRoti)"/></g>')
    return (f'<rect width="1080" height="1300" fill="url(#gWall)"/>{tiles}{win}{clock}{shelf}{counter}'
            f'<rect x="0" y="1500" width="1080" height="420" fill="url(#gFloor)"/>{floor}'
            f'<rect x="0" y="1500" width="1080" height="14" fill="#c98a55" opacity=".5"/>'
            f'<rect x="0" y="1300" width="1080" height="620" fill="#3a2e4a" opacity=".08"/>{lamp}{glow}')

def chowki():
    """NEW prop: a low round wooden chowki (table) with a white plate."""
    return (f'<ellipse cx="{PX}" cy="{PY+118}" rx="200" ry="22" fill="#3a2e4a" opacity=".22" filter="url(#fsoft)"/>'
            f'<rect x="{PX-150}" y="{PY+20}" width="26" height="92" rx="10" fill="#9a5a2a"/><rect x="{PX+124}" y="{PY+20}" width="26" height="92" rx="10" fill="#9a5a2a"/>'
            f'<rect x="{PX-60}" y="{PY+34}" width="22" height="84" rx="9" fill="#8a4e22"/><rect x="{PX+40}" y="{PY+34}" width="22" height="84" rx="9" fill="#8a4e22"/>'
            f'<g filter="url(#f3d)"><ellipse cx="{PX}" cy="{PY+22}" rx="196" ry="56" fill="#a8642f"/><ellipse cx="{PX}" cy="{PY+6}" rx="196" ry="56" fill="url(#gChowki)"/>'
            f'<ellipse cx="{PX-60}" cy="{PY-18}" rx="80" ry="14" fill="#ffd2a0" opacity=".35"/>'
            f'<ellipse cx="{PX}" cy="{PY+4}" rx="160" ry="46" fill="#c9d6ee"/><ellipse cx="{PX}" cy="{PY}" rx="158" ry="44" fill="url(#gPlate)"/>'
            f'<ellipse cx="{PX}" cy="{PY}" rx="118" ry="31" fill="none" stroke="#dfe7f6" stroke-width="4"/></g>')

def carrots():
    s = f'<g transform="translate({PX},{PY})"><g id="sunglow" opacity="0"><ellipse cx="0" cy="0" rx="230" ry="120" fill="url(#gLamp)"/></g></g>'
    s += (f'<g filter="url(#f3d)"><ellipse cx="{PX}" cy="{PY}" rx="54" ry="38" fill="#e0601a"/><ellipse cx="{PX}" cy="{PY-3}" rx="52" ry="35" fill="url(#gSlice)"/>'
          f'<ellipse cx="{PX}" cy="{PY-3}" rx="32" ry="21" fill="none" stroke="#ffc48a" stroke-width="4" opacity=".8"/></g>')
    s += (f'<g transform="translate({PX},{PY})"><g id="sunface" opacity="0"><g transform="translate({-PX},{-PY})"><circle cx="{PX-18}" cy="{PY-12}" r="9" fill="url(#gPea)"/><circle cx="{PX+18}" cy="{PY-12}" r="9" fill="url(#gPea)"/>'
          + "".join(f'<circle cx="{PX+22*math.cos(a):.1f}" cy="{PY+4+14*math.sin(a):.1f}" r="6" fill="url(#gPea)"/>' for a in (math.radians(d) for d in (20, 55, 90, 125, 160)))
          + f'<ellipse cx="{PX-34}" cy="{PY+2}" rx="9" ry="6" fill="url(#gCheekS)"/><ellipse cx="{PX+34}" cy="{PY+2}" rx="9" ry="6" fill="url(#gCheekS)"/></g></g></g>')
    for k, (x, y, rot) in enumerate(RAYS):
        s += f'<g transform="translate({x:.1f},{y:.1f})"><g id="cr{k}"><g id="crr{k}"><g filter="url(#f3d)"><g transform="rotate({rot:.1f}) scale(1,.9)">{stick(24, 84)}</g></g></g></g></g>'
    return s

def html():
    build()
    mithu = f'<g filter="url(#f3d)"><g transform="translate({MI[0]},{MI[1]}) scale({-MS},{MS})"><g id="mbob">{MITHU}</g></g></g>'
    mbonk = (f'<g id="mbonk" opacity="0">' + "".join(f'<path d="M0,-12 L4,-4 L12,-4 L6,2 L8,11 L0,6 L-8,11 L-6,2 L-12,-4 L-4,-4Z" fill="#ffd23f" stroke="#ff8a00" stroke-width="2" transform="translate({HATW[0]+70*math.cos(a):.0f},{HATW[1]-10+36*math.sin(a):.0f}) scale(1.6)"/>' for a in (math.pi*.9, math.pi*1.3, math.pi*1.7, math.pi*2.1)) + '</g>')
    speedb = '<g id="speedb" opacity="0">' + "".join(f'<path d="M{1000+i*14},{1470+i*40} l140,0" stroke="#ffffff" stroke-width="10" stroke-linecap="round"/>' for i in range(4)) + '</g>'
    swish = f'<g id="swish" opacity="0"><path d="M{GX+40},{GY-300} Q{GX+150},{GY-250} {PX-40},{PY-40}" stroke="#ffffff" stroke-width="12" fill="none" stroke-linecap="round" opacity=".9"/><path d="M{GX+60},{GY-260} Q{GX+150},{GY-210} {PX-60},{PY-10}" stroke="#ffffff" stroke-width="8" fill="none" stroke-linecap="round" opacity=".7"/></g>'
    puff = f'<g transform="translate({GX+120},{GY-330})"><g id="puff" opacity="0"><circle r="22" fill="#ffffff"/><circle cx="26" cy="-8" r="16" fill="#ffffff"/><circle cx="-20" cy="-12" r="14" fill="#ffffff"/></g></g>'
    think = (f'<g transform="translate({GX+150},{GY-560})"><g id="think" opacity="0"><circle cx="-60" cy="70" r="12" fill="#fff"/><circle cx="-34" cy="40" r="18" fill="#fff"/>'
             f'<ellipse cx="20" cy="-20" rx="70" ry="54" fill="#fff"/><text x="20" y="4" text-anchor="middle" font-family="Baloo2" font-weight="800" font-size="76" fill="#6a1fc2">?</text></g></g>')
    conf = '<g id="conf">' + "".join(f'<rect id="cf{k}" x="-9" y="-5" width="18" height="10" rx="3" fill="{["#ff3b4e","#ffc51c","#2f8cff","#2fcf5a","#ff5fa2"][k%5]}"/>' for k in range(18)) + '</g>'
    svg = f'''<svg id="world" viewBox="0 0 1080 1920" width="1080" height="1920" xmlns="http://www.w3.org/2000/svg">
<defs>{defs}</defs>
{kitchen()}
{mithu}
{mbonk}
<g id="pgolu" transform="translate({GX},{GY}) scale({GS})"><g id="rgolu"><g id="gwrap" filter="url(#f3d)">{GOLU}</g></g></g>
{puff}
<g id="pbunny" transform="translate({BUN_OFF[0]},{BUN_OFF[1]}) scale({BS})"><g id="rbunny"><g id="bbob"><g filter="url(#f3d)">{BUNNY}</g></g></g></g>
{chowki()}
{carrots()}
{swish}
{speedb}
{think}
{conf}
</svg>'''
    css = """
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-latin-800-normal.woff2) format("woff2");font-weight:800}
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-devanagari-800-normal.woff2) format("woff2");font-weight:800;unicode-range:U+0900-097F,U+1CD0-1CF9,U+200C-200D,U+20A8,U+20B9,U+25CC,U+A830-A839,U+A8E0-A8FF}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#f6e7cf}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Baloo2,sans-serif}
#cam{position:absolute;inset:0}
#punch{position:absolute;inset:0;transform-origin:50% 70%}
#world{position:absolute;inset:0}
#ovl{position:absolute;inset:0}
.word{position:absolute;left:80px;width:840px;top:390px;text-align:center;line-height:1.08;white-space:nowrap}
.word .hi{font-size:124px;font-weight:800;-webkit-text-stroke:16px #fff;paint-order:stroke fill;text-shadow:0 10px 0 rgba(58,46,74,.22)}
.word .en{font-size:80px;font-weight:800;-webkit-text-stroke:14px #fff;paint-order:stroke fill;margin-top:4px;text-shadow:0 8px 0 rgba(58,46,74,.22)}
.fixpill{position:absolute;left:190px;width:620px;top:1060px;background:rgba(255,255,255,.92);border-radius:34px;padding:6px 18px;text-align:center;line-height:1.05;white-space:nowrap;box-shadow:0 8px 0 rgba(58,46,74,.2)}
.fixpill .hi{font-size:62px;font-weight:800;color:#cc520c}
.fixpill .en{font-size:40px;font-weight:800;color:#1565c0}
.word,.fixpill{opacity:0}
.badge{position:absolute;top:290px;left:150px;padding:12px 26px;border-radius:40px;background:rgba(255,255,255,.94);color:#e8661a;font-size:38px;font-weight:800;box-shadow:0 6px 0 rgba(58,46,74,.2)}
"""
    fit = """
function fitWords(){ document.querySelectorAll('.word > div').forEach(function(el){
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
