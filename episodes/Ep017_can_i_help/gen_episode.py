"""Golu & Dost Ep 17 — गोलू की कहानियाँ #5: मैं मदद करूँ? | Can I Help?
Golu's frosty meadow (Ep13/14 set) at WINTER GOLDEN HOUR. Oonie's NEW red mittens (दस्ताने), a gust blows one into the
mango tree, Bunny is too short, Golu notices Oonie is sad and asks "मैं मदद करूँ?", Mithu's 10th hat = the red mitten,
Golu catches it on his trunk; then Oonie asks HIM and warms his cold trunk with a wool puff.
usage: python3 gen_episode.py <project dir>   (needs timing.json next to this file and <proj>/assets/lips.json)"""
import json, math, sys, os
PROJ = sys.argv[1]; BEAT = 0.5
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import oonie as OO
T = json.load(open(f"{HERE}/timing.json")); DUR = T["DUR"]; D = T["D"]
CUE = dict((k, v) for k, v in T["CUES"])
lips = json.load(open(f"{PROJ}/assets/lips.json"))
END = lambda lid: CUE[lid] + D[lid]
def f(v): return f"{v:.3f}"

# ---- v2 cast from the series template (+ Ep15 worry rig) + glossy Mithu + v2 Bunny + Oonie
tsrc = open("/home/claude/golu_pipeline/gen_episode_template.py").read()
ns = {"math": math}
exec(tsrc[tsrc.index("COLS = ["):tsrc.index("def overlays():")], ns)
rg, GOLU, cloud = ns["rg"], ns["GOLU"], ns["cloud"]
FLAP = '<path d="M-12,-238 l-34,58 l52,-30z" fill="#ff9a5c"/><circle cx="0" cy="-236" r="13" fill="#ffd24a"/>'
assert FLAP in GOLU   # signature yellow bow-knot left of the collar
GOLU = GOLU.replace(FLAP, FLAP + '<g transform="translate(-52,-220)"><ellipse cx="-17" cy="0" rx="17" ry="12" fill="#ffc51c" transform="rotate(-18 -17 0)"/><ellipse cx="17" cy="0" rx="17" ry="12" fill="#ffc51c" transform="rotate(18 17 0)"/><circle r="12" fill="#ffd24a" stroke="#e09400" stroke-width="3"/><circle cx="-4" cy="-4" r="4" fill="#fff6c0"/></g>')
BROWS = ('<path d="M-104,-460 q34,-22 64,-6" stroke="#5a78cf" stroke-width="9" fill="none" stroke-linecap="round"/>\n'
         '    <path d="M40,-466 q30,-16 64,6" stroke="#5a78cf" stroke-width="9" fill="none" stroke-linecap="round"/>')
assert BROWS in GOLU
GOLU = GOLU.replace(BROWS, '<g id="g-brow">' + BROWS + '</g><g id="g-worry" opacity="0"><path d="M-106,-450 q30,-4 62,-30" stroke="#5a78cf" stroke-width="10" fill="none" stroke-linecap="round"/><path d="M44,-480 q32,26 62,30" stroke="#5a78cf" stroke-width="10" fill="none" stroke-linecap="round"/></g>')
SMILE = '<path id="g-smile" d="M-92,-296 q30,34 62,4" stroke="#7a2140" stroke-width="8" fill="#d23a5e" stroke-linecap="round"/>'
assert SMILE in GOLU
GOLU = GOLU.replace(SMILE, '<g id="g-rest">' + SMILE + '<path id="g-frown" d="M-90,-278 q30,-24 58,-2" stroke="#7a2140" stroke-width="8" fill="none" stroke-linecap="round" opacity="0"/></g>')
# trunk-tip wool puff (Oonie's gift) lives inside #g-trunk so it follows the trunk
TIP = '<ellipse cx="70" cy="-268" rx="9" ry="6" fill="#5470c4"/>'

assert TIP in GOLU
F3D = tsrc[tsrc.index('<filter id="f3d"'):tsrc.index('</filter>') + len('</filter>')]

def mitten(side=1, sc=1.0):
    """NEW prop (Ep17): Oonie's knitted red mitten दस्ताना — one fat blob + thumb + ribbed cream cuff. Bottom-centre at (0,0)."""
    tx = -36 * side
    return (f'<g transform="scale({sc})">'
            f'<ellipse cx="{tx}" cy="-64" rx="16" ry="25" fill="url(#gMit)" transform="rotate({-28*side} {tx} -64)"/>'
            '<ellipse cx="0" cy="-80" rx="38" ry="50" fill="url(#gMit)"/>'
            '<ellipse cx="-12" cy="-104" rx="13" ry="20" fill="#ff9aa0" opacity=".55" transform="rotate(-18 -12 -104)"/>'
            '<path d="M-22,-70 q22,10 44,0 M-24,-52 q24,10 48,0" stroke="#c42d3b" stroke-width="4" fill="none" stroke-linecap="round" opacity=".45"/>'
            '<rect x="-36" y="-36" width="72" height="34" rx="12" fill="url(#gCuff)"/>'
            '<path d="M-22,-32 v26 M-8,-33 v28 M8,-33 v28 M22,-32 v26" stroke="#e7d2b8" stroke-width="5" stroke-linecap="round"/>'
            '</g>')

GOLU = GOLU.replace(TIP, TIP + '<g id="g-tippuff" opacity="0">' + OO.puff(96, -262, 34, "gPuffL") + OO.puff(74, -286, 24, "gPuffL") + OO.puff(118, -284, 22, "gPuffL") + '</g>' + '<g id="g-tipmit" opacity="0"><g transform="translate(72,-258) rotate(125) scale(1.1)">' + mitten(1) + '</g></g>')
MITHU = open(f"{HERE}/mithu_src.txt").read()
# Mithu's 10th hat: the RED MITTEN (block, sand, leaf, sock, web puff, feather, pom-pom, carrot, star, mitten)
HAT = f'<g id="m-hat" opacity="0"><g transform="translate(16,-238) rotate(-16)">{mitten(1, 1.7)}</g></g>'
MITHU = MITHU.replace('<g id="m-beak">', HAT + '<g id="m-beak">', 1)
assert MITHU.count('id="m-hat"') == 1
BUNNY = open(f"{HERE}/bunny_v2.svg.txt").read()
i0 = BUNNY.index('<path id="b-sad"'); i1 = BUNNY.index('/>', BUNNY.index('<path id="b-smile"')) + 2
BUNNY = BUNNY[:i0] + '<g id="b-rest">' + BUNNY[i0:i1] + '</g>' + BUNNY[i1:]

def lg(id_, stops, x2=0, y2=1):
    return f'<linearGradient id="{id_}" x1="0" y1="0" x2="{x2}" y2="{y2}">' + "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops) + '</linearGradient>'
defs = ns["defs"] + F3D + OO.DEFS + "".join([
    rg("gMBody", [(0, "#b8ff8a"), (.5, "#4fd65a"), (1, "#1f9c3a")], "38%", "30%", "75%"),
    rg("gMHead", [(0, "#c9ff9c"), (.55, "#5ade62"), (1, "#25a540")], "38%", "30%", "75%"),
    rg("gMWing", [(0, "#5fe36a"), (1, "#178a33")], "40%", "30%", "80%"),
    rg("gBeak", [(0, "#ffb08a"), (.5, "#ff5a3c"), (1, "#d02a1a")], "35%", "30%", "75%"),
    rg("gBun", [(0, "#ffffff"), (.6, "#f1ecff"), (1, "#c7b8ef")], "38%", "30%", "75%"),
    rg("gBunIn", [(0, "#ffd3e2"), (1, "#f59ab9")], "45%", "40%", "70%"),
    rg("gMit", [(0, "#ff8a8f"), (.5, "#e8434f"), (1, "#b52634")], "36%", "28%", "78%"),
    rg("gPuffL", [(0, "#c3c7ea"), (.5, "#8d92bd"), (1, "#5d6290")]),
    rg("gCuff", [(0, "#fffaf2"), (1, "#f3e2c8")], "40%", "30%", "80%"),
    rg("gBush", [(0, "#c4dca4"), (.55, "#6f9e68"), (1, "#3f6a4c")], "40%", "30%", "75%"),
    rg("gBush2", [(0, "#b6d29c"), (.6, "#5e9060"), (1, "#36603f")], "40%", "30%", "75%"),
    rg("gCanopyW", [(0, "#c8dc9c"), (.6, "#6a9e5c"), (1, "#3f6c44")], "40%", "30%", "75%"),
    rg("gSunG", [(0, "#fffdf0"), (.55, "#ffe3a0"), (1, "#ffc46a")], "40%", "38%", "65%"),
    rg("gHalo", [(0, "#ffe6b8"), (.45, "#ffd9a0aa"), (1, "#ffd9a000")], "50%", "50%", "50%"),
    rg("gHillW1", [(0, "#c9cfe8"), (1, "#a7b4d8")], "40%", "20%", "80%"),
    rg("gHillW2", [(0, "#d6d4ea"), (1, "#b3b6d8")], "60%", "20%", "80%"),
    rg("gGlow", [(0, "#ffd9a066"), (1, "#ffd9a000")], "50%", "50%", "50%"),
    lg("gSkyG", [(0, "#9ec3ea"), (.55, "#f6d6c2"), (1, "#ffe9c7")]),
    lg("gHaze", [(0, "#fff3e000"), (.5, "#fff3e0cc"), (1, "#fff3e000")]),
    lg("gGround", [(0, "#c3d79e"), (1, "#97b47e")]),
    lg("gTrunkT", [(0, "#b07a4a"), (1, "#7a4a24")], 1, 0),
    lg("gFence", [(0, "#f8e2bc"), (1, "#d6ac78")]),
])

# ---- layout (world coords; the whole world group is shifted up 170 px like Ep13/14)
GX, GY, GS = 470, 1830, .8           # Golu centre-left
GSTEP = -90                          # Golu's step left to catch the falling mitten
BX, BY = 800, 1560                   # bush (Oonie behind it)
LH, LUP = 1910, 1240                 # Oonie head y hidden / up
MI = (236, 1196); MS = .55           # Mithu on the mango-tree branch
BUN = (178, 1800); BS = .5; BUN_OFF = -260    # Bunny under the tree (left)
MIT_A = (652, 1478); MIT_B = (952, 1484)      # mittens on the bush shoulders
MIT_TREE = (352, 1176)               # mitten A caught on the branch tip beside Mithu
HAT_W = (MI[0] + 14, MI[1] - 150)    # Mithu's head-top in world coords
def tip(rot, dx=0):
    """Golu trunk tip (local 72,-258 around pivot 0,-352) rotated by rot degrees -> world coords"""
    a = math.radians(rot); rx, ry = 72, 94
    x = rx * math.cos(a) - ry * math.sin(a); y = rx * math.sin(a) + ry * math.cos(a)
    return GX + dx + GS * x, GY + GS * (-352 + y)
CATCH_ROT = -50
CATCH = tip(CATCH_ROT, GSTEP)

WORDS = [  # id, hindi, english, hi colour, en colour
    ("wOh", "अरे नहीं!", "Oh no!", "#d81b60", "#1565c0"),
    ("wMit", "दस्ताना", "Mitten", "#c62828", "#1565c0"),
    ("wHigh", "बहुत ऊँचा!", "Too high!", "#6a1fc2", "#e65100"),
    ("wSad", "ऊनी उदास है", "Oonie is sad", "#3f51b5", "#1565c0"),
    ("wHelp", "मैं मदद करूँ?", "Can I help?", "#2e7d32", "#d81b60"),
    ("wHat", "मेरी टोपी!", "My hat!", "#2e7d32", "#d81b60"),
    ("wGot", "मिल गया!", "Got it!", "#e65100", "#1565c0"),
    ("wThanks", "धन्यवाद!", "Thank you!", "#d81b60", "#2e7d32"),
    ("wBrr", "ब्र्र्र! ठंड!", "Brrr! So cold!", "#1565c0", "#6a1fc2"),
    ("wHelp2", "मैं मदद करूँ?", "Can I help?", "#6a1fc2", "#2e7d32"),
    ("wThanks2", "धन्यवाद!", "Thank you!", "#d81b60", "#2e7d32"),
    ("wAsk", "मदद चाहिए? पूछो!", "Need help? Ask!", "#e65100", "#1565c0"),
    ("wHelp3", "मैं मदद करूँ?", "Can I help?", "#2e7d32", "#d81b60"),
    ("wBye", "कल फिर मिलेंगे!", "See you tomorrow!", "#d81b60", "#1565c0"),
]

def overlays():
    w = ""
    for i, hi, en, hc, ec in WORDS:
        w += f'<div class="word" id="{i}"><div class="hi" style="color:{hc}">{hi}</div><div class="en" style="color:{ec}">{en}</div></div>'
    return w + '<div class="badge">गोलू की कहानियाँ #5 · Golu\'s Stories</div>'

J = []
def tl(s): J.append(s)
def word_in(i, t, punch=True):
    tl(f'tl.fromTo("#{i}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.32,ease:"back.out(2.6)",immediateRender:false}},{f(t)});')
    if punch: tl(f'tl.fromTo("#punch",{{scale:1}},{{scale:1.035,duration:.14,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def word_out(i, t): tl(f'tl.to("#{i}",{{opacity:0,scale:.6,duration:.18,ease:"power2.in"}},{f(t)});')
def card(i, t0, t1, punch=True): word_in(i, t0, punch); word_out(i, t1 - .18)
def happy(t0, t1):
    tl(f'tl.set("#g-eyes",{{opacity:0}},{f(t0)}); tl.set("#g-happy",{{opacity:1}},{f(t0)}); tl.set("#g-eyes",{{opacity:1}},{f(t1)}); tl.set("#g-happy",{{opacity:0}},{f(t1)});')
def worry(t0, t1):
    tl(f'tl.set("#g-brow",{{opacity:0}},{f(t0)}); tl.set("#g-worry",{{opacity:1}},{f(t0)}); tl.set("#g-smile",{{opacity:0}},{f(t0)}); tl.set("#g-frown",{{opacity:1}},{f(t0)});')
    tl(f'tl.set("#g-brow",{{opacity:1}},{f(t1)}); tl.set("#g-worry",{{opacity:0}},{f(t1)}); tl.set("#g-smile",{{opacity:1}},{f(t1)}); tl.set("#g-frown",{{opacity:0}},{f(t1)});')
def l_happy(t0, t1):
    tl(f'tl.set("#l-eyes",{{opacity:0}},{f(t0)}); tl.set("#l-happy",{{opacity:1}},{f(t0)}); tl.set("#l-eyes",{{opacity:1}},{f(t1)}); tl.set("#l-happy",{{opacity:0}},{f(t1)});')
def look(x, t, y=0): tl(f'tl.to("#gwrap .pup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def l_look(x, t, y=0): tl(f'tl.to(".lpup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def blook(x, t, y=0): tl(f'tl.to(".bpup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def trunk(rot, t, d=.25, ease="back.out(2)"): tl(f'tl.to("#g-trunk",{{rotation:{rot},svgOrigin:"0 -352",duration:{d},ease:"{ease}"}},{f(t)});')
def g_hop(t, h=50): tl(f'tl.fromTo("#rgolu",{{y:0}},{{y:{-h},duration:.22,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def golu_x(x, t, d=.45): tl(f'tl.to("#rgolu",{{x:{x},duration:{d},ease:"power2.inOut"}},{f(t)});')
def golu_arm(side, rot, t, hold, d=.22):
    o = "-138 -170" if side == "L" else "138 -170"
    tl(f'tl.to("#g-arm{side}",{{rotation:{rot},svgOrigin:"{o}",duration:{d},ease:"back.out(2)"}},{f(t)}); tl.to("#g-arm{side}",{{rotation:0,svgOrigin:"{o}",duration:.3,ease:"power2.inOut"}},{f(t+hold)});')
def shiver(t, dur):
    n = max(2, int(dur / .05))
    tl(f'tl.fromTo("#shiv",{{x:-4}},{{x:4,duration:.05,yoyo:true,repeat:{n-1},ease:"none",immediateRender:false}},{f(t)}); tl.set("#shiv",{{x:0}},{f(t+n*.05)});')
    tl(f'tl.to("#g-armL",{{rotation:-28,svgOrigin:"-138 -170",duration:.2}},{f(t)}); tl.to("#g-armR",{{rotation:28,svgOrigin:"138 -170",duration:.2}},{f(t)});')
    tl(f'tl.to("#g-armL",{{rotation:0,svgOrigin:"-138 -170",duration:.25}},{f(t+dur)}); tl.to("#g-armR",{{rotation:0,svgOrigin:"138 -170",duration:.25}},{f(t+dur)});')
def mithu_talk(t, dur):
    n = max(1, int(round(dur / 0.5)))
    tl(f'tl.to("#m-head",{{rotation:-10,svgOrigin:"18 -140",duration:.25,yoyo:true,repeat:{2*n-1},ease:"sine.inOut"}},{f(t)});')
    tl(f'tl.to("#m-jaw",{{y:8,duration:.125,yoyo:true,repeat:{4*n-1}}},{f(t)});')
    tl(f'tl.to("#m-all",{{y:-24,duration:.25,yoyo:true,repeat:{2*n-1},ease:"power2.out"}},{f(t)});')
def m_wing(t, n=3): tl(f'tl.to("#m-wing",{{rotation:-30,svgOrigin:"-10 -130",duration:.12,yoyo:true,repeat:{2*n-1}}},{f(t)});')
def l_nod(t, n=2): tl(f'tl.fromTo("#l-head",{{y:0}},{{y:14,duration:.16,yoyo:true,repeat:{2*n-1},ease:"sine.inOut",immediateRender:false}},{f(t)});')
def ears(t, n=2):
    tl(f'tl.fromTo("#l-earL",{{rotation:0}},{{rotation:-14,svgOrigin:"-110 0",duration:.14,yoyo:true,repeat:{2*n-1},ease:"sine.inOut",immediateRender:false}},{f(t)});')
    tl(f'tl.fromTo("#l-earR",{{rotation:0}},{{rotation:14,svgOrigin:"110 0",duration:.14,yoyo:true,repeat:{2*n-1},ease:"sine.inOut",immediateRender:false}},{f(t+.06)});')
def ears_droop(t0, t1):
    tl(f'tl.to("#l-earL",{{rotation:-34,svgOrigin:"-110 0",duration:.45,ease:"power2.out"}},{f(t0)}); tl.to("#l-earR",{{rotation:30,svgOrigin:"110 0",duration:.5,ease:"power2.out"}},{f(t0+.1)});')
    tl(f'tl.to("#l-earL",{{rotation:0,svgOrigin:"-110 0",duration:.35,ease:"back.out(2.4)"}},{f(t1)}); tl.to("#l-earR",{{rotation:0,svgOrigin:"110 0",duration:.35,ease:"back.out(2.4)"}},{f(t1+.08)});')
def lshake(t, n=6, a=7):
    tl(f'tl.fromTo("#l-shake",{{rotation:0}},{{rotation:{a},svgOrigin:"0 200",duration:.06,yoyo:true,repeat:{n-1},ease:"sine.inOut",immediateRender:false}},{f(t)}); tl.set("#l-shake",{{rotation:0,svgOrigin:"0 200"}},{f(t+n*.06+.01)});')
    ears(t, n // 2)
def bush_shake(t, n=6, a=4):
    tl(f'tl.fromTo("#bush",{{rotation:0}},{{rotation:{a},svgOrigin:"{BX} {BY+200}",duration:.06,yoyo:true,repeat:{n-1},ease:"sine.inOut",immediateRender:false}},{f(t)});')
    tl(f'tl.set("#bush",{{rotation:0,svgOrigin:"{BX} {BY+200}"}},{f(t + n*.06 + .01)});')
def b_hop(t, h=46, d=.18): tl(f'tl.fromTo("#rbunny",{{y:0}},{{y:{-h},duration:{d},yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def cam(t, s, ox, oy, d=.6, ease="power2.inOut"):
    tl(f'tl.to("#cam",{{scale:{s},x:{ox*(1-s):.1f},y:{oy*(1-s):.1f},duration:{d},ease:"{ease}"}},{f(t)});')
def gust(t, y=1300, d=1.1, k=0):
    tl(f'tl.fromTo("#gust{k}",{{x:-700,y:{y},opacity:0}},{{x:300,opacity:.9,duration:{d*.45},ease:"power1.out",immediateRender:false}},{f(t)});')
    tl(f'tl.to("#gust{k}",{{x:1250,opacity:0,duration:{d*.55},ease:"power1.in"}},{f(t+d*.45)});')
def mit_to(t, x0, y0, x1, y1, d=.7, arc=-200, spin=0):
    """mitten A flies world (x0,y0) -> (x1,y1) on an arc; #mitA = position, #mitAr = rotation only."""
    mx, my = (x0 + x1) / 2, min(y0, y1) + arc
    tl(f'tl.set("#mitA",{{opacity:1}},{f(t)});')
    tl(f'tl.fromTo("#mitA",{{x:{x0:.1f},y:{y0:.1f}}},{{x:{mx:.1f},y:{my:.1f},duration:{d/2},ease:"power1.out",immediateRender:false}},{f(t)});')
    tl(f'tl.to("#mitA",{{x:{x1:.1f},y:{y1:.1f},duration:{d/2},ease:"power1.in"}},{f(t+d/2)});')
    if spin: tl(f'tl.fromTo("#mitAr",{{rotation:0}},{{rotation:{spin},svgOrigin:"0 -50",duration:{d},ease:"power1.inOut",immediateRender:false}},{f(t)});')

def build():
    tl('tl.set(".word",{opacity:0,scale:.3},0); tl.set("#g-trunk",{svgOrigin:"0 -352"},0); tl.set("#g-ear",{svgOrigin:"-90 -380"},0); tl.set("#g-ear2",{svgOrigin:"90 -380"},0);')
    tl(f'tl.set("#mitA",{{x:{MIT_A[0]},y:{MIT_A[1]}}},0); tl.set("#cam",{{scale:1.12,x:{520*-0.12:.1f},y:{1500*-0.12:.1f}}},0); tl.set("#aL",{{y:{LUP-LH}}},0);')
    nb = int(DUR / BEAT)
    # idle life (finite repeats so the timeline stays seekable)
    tl(f'tl.to("#g-body",{{scaleY:.96,scaleX:1.02,svgOrigin:"0 0",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#g-head",{{y:8,rotation:2,svgOrigin:"0 -240",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.1);')
    tl(f'tl.to("#g-ear",{{rotation:-7,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.16);')
    tl(f'tl.to("#g-ear2",{{rotation:6,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.3);')
    tl(f'tl.to("#mbob",{{y:-10,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.2);')
    tl(f'tl.to("#bbob",{{y:-6,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.05);')
    tl(f'tl.to("#l-head",{{rotation:2,svgOrigin:"0 120",duration:{BEAT*2},yoyo:true,repeat:{nb//2-1},ease:"sine.inOut"}},0.35);')
    for i, d in enumerate([60, -50, 40]): tl(f'tl.fromTo("#cl{i}",{{x:0}},{{x:{d},duration:{DUR},ease:"none"}},0);')
    tl(f'tl.fromTo("#motes",{{y:0,x:0}},{{y:90,x:60,duration:{DUR},ease:"none"}},0);')
    tl(f'tl.fromTo("#sunglow",{{opacity:.75}},{{opacity:1,duration:{DUR},ease:"none"}},0);')
    tl('tl.set("#gwrap .pup",{x:12,y:-4},0); tl.set(".lpup",{x:-6,y:4},0);')   # frame 1 == last frame: Golu + Oonie look at the mittens
    # ---------- HOOK: gust lifts mitten A into the tree
    gust(0.0, 1290, 1.2, 0); gust(0.12, 1420, 1.1, 1)
    tl(f'tl.fromTo("#mitBr",{{rotation:-10}},{{rotation:10,svgOrigin:"0 0",duration:.1,yoyo:true,repeat:5,ease:"sine.inOut",immediateRender:false}},0.1); tl.set("#mitBr",{{rotation:0}},0.75);')
    mit_to(T["gust"], MIT_A[0], MIT_A[1], MIT_TREE[0], MIT_TREE[1], .8, -180, -720)
    tl(f'tl.fromTo("#branch",{{rotation:0}},{{rotation:-3,svgOrigin:"260 1200",duration:.12,yoyo:true,repeat:3,ease:"sine.inOut",immediateRender:false}},{f(T["gust"]+.8)});')
    word_in("wOh", 0.08, punch=False); word_out("wOh", CUE["h1"] + D["h1"] * .5)
    tl(f'tl.fromTo("#punch",{{scale:1.05}},{{scale:1,duration:.5,ease:"power2.out",immediateRender:false}},0);')
    tl(f'tl.fromTo("#l-shake",{{y:0}},{{y:-30,duration:.16,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(CUE["h1"])});')
    ears(CUE["h1"] + .05, 2); look(-10, .7, -14); l_look(-14, .7, -12)
    word_in("wMit", CUE["h1"] + D["h1"] * .5 + .02); word_out("wMit", END("m1") - .1)
    # Mithu: Mitten! Mitten! (points at it on his branch)
    mithu_talk(CUE["m1"], D["m1"]); m_wing(CUE["m1"])
    tl(f'tl.to("#wMit .en",{{scale:1.18,duration:.15,yoyo:true,repeat:1}},{f(CUE["m1"] + .05)}); tl.to("#wMit .en",{{scale:1.18,duration:.15,yoyo:true,repeat:1}},{f(CUE["m1"] + D["m1"]*.5)});')
    # ---------- Bunny zooms in, jumps, too short
    tl(f'tl.fromTo("#xbunny",{{x:{BUN_OFF}}},{{x:16,duration:.22,ease:"power3.out",immediateRender:false}},{f(T["bun_in"])}); tl.to("#xbunny",{{x:0,duration:.3,ease:"back.out(3)"}},{f(T["bun_in"]+.22)});')
    tl(f'tl.fromTo("#speedb",{{opacity:.9}},{{opacity:0,duration:.4,immediateRender:false}},{f(T["bun_in"])});')
    blook(10, T["bun_in"] + .2, -14); look(-16, T["bun_in"] + .1, 0)
    for t in (T["jump1"], T["jump2"]):
        tl(f'tl.fromTo("#rbunny",{{scaleY:1,scaleX:1}},{{scaleY:.82,scaleX:1.12,svgOrigin:"0 0",duration:.1,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t-.2)});')
        b_hop(t, 300, .28)
        tl(f'tl.fromTo("#rbunny",{{x:0}},{{x:40,duration:.28,yoyo:true,repeat:1,ease:"power1.out",immediateRender:false}},{f(t)});')
        tl(f'tl.to("#b-armL",{{rotation:150,svgOrigin:"-66 -146",duration:.2,yoyo:true,repeat:1}},{f(t)}); tl.to("#b-armR",{{rotation:-150,svgOrigin:"66 -146",duration:.2,yoyo:true,repeat:1}},{f(t+.04)});')
    card("wHigh", CUE["b2"], END("b2") + .05)
    tl(f'tl.set("#b-smile",{{opacity:0}},{f(CUE["b2"])}); tl.set("#b-sad",{{opacity:1}},{f(CUE["b2"])}); tl.set("#b-sad",{{opacity:0}},{f(CUE["g2"])}); tl.set("#b-smile",{{opacity:1}},{f(CUE["g2"])});')
    blook(14, CUE["b2"] + D["b2"] * .6, 0)                 # "गोलू!" — Bunny looks at Golu
    # ---------- Oonie is sad (silent beat, push-in)
    cam(T["sad"], 1.4, 950, 1300, .7)
    ears_droop(T["sad"] + .1, END("n2") - .4)
    l_look(0, T["sad"] + .2, 14)
    tl(f'tl.to("#aL",{{y:{LUP - LH + 40},duration:.5,ease:"power2.out"}},{f(T["sad"]+.2)}); tl.to("#aL",{{y:{LUP - LH},duration:.35,ease:"back.out(2)"}},{f(END("n2")-.4)});')
    worry(T["sad"] + .3, CUE["g2"] + .2)
    look(16, T["sad"] + .3, 4)
    card("wSad", CUE["g1"], END("g1") + .3, punch=False)
    cam(CUE["g2"] - .15, 1.18, 560, 1500, .75)
    # ---------- Can I help?
    tl(f'tl.to("#lean",{{rotation:6,svgOrigin:"0 0",duration:.35,ease:"power2.out"}},{f(CUE["g2"])}); tl.to("#lean",{{rotation:0,svgOrigin:"0 0",duration:.4,ease:"power2.inOut"}},{f(END("k1"))});')
    trunk(24, CUE["g2"] + .2); trunk(0, END("g2"))
    golu_arm("R", -50, CUE["g2"] + .1, 1.4)
    card("wHelp", CUE["k1"], END("k1") + .1)
    l_look(-8, CUE["k1"], -4)
    l_happy(CUE["n2"] + .3, END("n2") + .4); l_nod(CUE["n2"] + .2, 2)
    # ---------- Mithu tugs -> mitten flops on his head (hat #10)
    tl(f'tl.fromTo("#mlean",{{rotation:0}},{{rotation:22,svgOrigin:"0 0",duration:.2,yoyo:true,repeat:1,ease:"power2.inOut",immediateRender:false}},{f(T["tug"])});')
    m_wing(T["tug"], 2)
    tl(f'tl.fromTo("#mitAr",{{rotation:0}},{{rotation:14,svgOrigin:"0 -50",duration:.1,yoyo:true,repeat:3,immediateRender:false}},{f(T["tug"])});')
    mit_to(T["tug"] + .3, MIT_TREE[0], MIT_TREE[1], HAT_W[0], HAT_W[1], .3, -60, 0)
    tl(f'tl.set("#mitA",{{opacity:0}},{f(T["tug"]+.6)}); tl.set("#m-hat",{{opacity:1}},{f(T["tug"]+.6)});')
    tl(f'tl.fromTo("#m-hat",{{y:-40}},{{y:0,duration:.3,ease:"back.out(3)",immediateRender:false}},{f(T["tug"]+.6)});')
    mithu_talk(CUE["m2"], D["m2"]); m_wing(CUE["m2"], 4)
    card("wHat", CUE["m2"], END("m2") + .05, punch=False)
    look(-14, T["tug"], -16); l_look(-16, T["tug"], -12); blook(10, T["tug"], -14)
    happy(CUE["m2"] + .3, END("m2") - .2)
    # ---------- Golu: trunk up, step left, Mithu bows, mitten falls onto the trunk
    golu_x(GSTEP, T["reach"], .5)
    trunk(CATCH_ROT, T["reach"] + .2, .35)
    tl(f'tl.fromTo("#mlean",{{rotation:0}},{{rotation:28,svgOrigin:"0 0",duration:.25,yoyo:true,repeat:1,ease:"power2.inOut",immediateRender:false}},{f(T["drop"]-.25)});')
    tl(f'tl.set("#m-hat",{{opacity:0}},{f(T["drop"])});')
    mit_to(T["drop"], HAT_W[0] + 20, HAT_W[1] + 30, CATCH[0] + 30, CATCH[1] - 10, .6, -40, 360)
    tl(f'tl.set("#mitA",{{opacity:0}},{f(T["drop"]+.6)}); tl.set("#g-tipmit",{{opacity:1}},{f(T["drop"]+.6)});')
    g_hop(T["drop"] + .62, 34)
    look(-10, T["reach"], -18); look(4, T["drop"] + .6, -6)
    card("wGot", T["drop"] + .62, END("g3") + .2)
    tl(f'tl.fromTo("#spark",{{opacity:0,scale:.3}},{{opacity:1,scale:1.2,svgOrigin:"0 0",duration:.25,ease:"back.out(2)",immediateRender:false}},{f(T["drop"]+.6)}); tl.to("#spark",{{opacity:0,duration:.3}},{f(T["drop"]+1.0)});')
    # swing: mitten flies to the bush beside its pair, Golu steps back
    tl(f'tl.set("#g-tipmit",{{opacity:0}},{f(T["swing"])});')
    trunk(20, T["swing"] - .1, .2)
    mit_to(T["swing"], CATCH[0] + 30, CATCH[1] - 10, MIT_A[0], MIT_A[1], .6, -160, 360)
    tl(f'tl.set("#mitAr",{{rotation:0}},{f(T["swing"]+.62)});')
    golu_x(0, T["swing"] + .1, .5); trunk(0, T["swing"] + .5, .3)
    bush_shake(T["swing"] + .6, 4, 3)
    tl(f'tl.fromTo("#spark2",{{opacity:0,scale:.3}},{{opacity:1,scale:1.2,svgOrigin:"{MIT_A[0]} {MIT_A[1]-60}",duration:.25,ease:"back.out(2)",immediateRender:false}},{f(T["swing"]+.6)}); tl.to("#spark2",{{opacity:0,duration:.3}},{f(T["swing"]+1.0)});')
    look(12, T["swing"], -4)
    # ---------- Thank you
    l_happy(CUE["n3"], END("k2")); ears(CUE["n3"], 3); l_nod(CUE["n3"] + .3, 2)
    card("wThanks", CUE["n3"], END("m3") + .1)
    happy(CUE["k2"], END("k2")); g_hop(CUE["k2"], 40); b_hop(CUE["k2"] + .1, 60)
    tl(f'tl.to("#b-armL",{{rotation:120,svgOrigin:"-66 -146",duration:.2,yoyo:true,repeat:3}},{f(CUE["k2"])});')
    mithu_talk(CUE["m3"], D["m3"]); m_wing(CUE["m3"], 3)
    tl(f'tl.to("#wThanks .en",{{scale:1.18,duration:.15,yoyo:true,repeat:1}},{f(CUE["m3"] + .05)}); tl.to("#wThanks .en",{{scale:1.18,duration:.15,yoyo:true,repeat:1}},{f(CUE["m3"] + D["m3"]*.5)});')
    # ---------- Reversal: Golu's cold trunk, Oonie helps
    gust(T["gust2"], 1380, 1.0, 2)
    tl(f'tl.fromTo("#mitBr",{{rotation:-8}},{{rotation:8,svgOrigin:"0 0",duration:.1,yoyo:true,repeat:5,ease:"sine.inOut",immediateRender:false}},{f(T["gust2"]+.3)}); tl.set("#mitBr",{{rotation:0}},{f(T["gust2"]+.95)});')
    tl(f'tl.fromTo("#mitAw",{{rotation:-8}},{{rotation:8,svgOrigin:"0 0",duration:.1,yoyo:true,repeat:5,ease:"sine.inOut",immediateRender:false}},{f(T["gust2"]+.3)}); tl.set("#mitAw",{{rotation:0}},{f(T["gust2"]+.95)});')
    shiver(CUE["g4"] - .1, D["g4"] + .3)
    tl(f'tl.to("#g-trunk",{{rotation:-22,svgOrigin:"0 -352",duration:.12,yoyo:true,repeat:7,ease:"sine.inOut"}},{f(CUE["g4"])}); tl.set("#g-trunk",{{rotation:0}},{f(CUE["g4"]+.98)});')
    worry(CUE["g4"], END("g4") + .1)
    card("wBrr", CUE["g4"], END("g4") + .1)
    cam(T["gust2"], 1.3, 640, 1360, .7)
    card("wHelp2", CUE["n4"], END("n4") + .1)
    l_look(-14, CUE["n4"], 0); look(12, CUE["n4"] + .2, -4)
    lshake(CUE["n5"] - .05, 10, 8)
    tl(f'tl.fromTo("#puffFly",{{opacity:1,x:{BX-40},y:{LUP+40},scale:.6}},{{x:{(BX+tip(0)[0])/2:.0f},y:{LUP-80},scale:1,duration:.35,ease:"power1.out",immediateRender:false}},{f(T["puff"])});')
    tl(f'tl.to("#puffFly",{{x:{tip(0)[0]:.0f},y:{tip(0)[1]:.0f},scale:.7,duration:.35,ease:"power1.in"}},{f(T["puff"]+.35)}); tl.set("#puffFly",{{opacity:0}},{f(T["puff"]+.7)});')
    tl(f'tl.set("#g-tippuff",{{opacity:1}},{f(T["puff"]+.7)});')
    tl(f'tl.fromTo("#g-tippuff",{{scale:.5}},{{scale:1,svgOrigin:"74 -270",duration:.3,ease:"back.out(3)",immediateRender:false}},{f(T["puff"]+.7)});')
    happy(T["puff"] + .75, END("g5") + .2)
    tl(f'tl.to("#g-trunk",{{rotation:-16,svgOrigin:"0 -352",duration:.18,yoyo:true,repeat:5,ease:"sine.inOut"}},{f(CUE["g5"])});')
    card("wThanks2", CUE["g5"], END("g5") + .15)
    l_happy(CUE["g5"] + .2, END("g5") + .2)
    cam(END("g5") + .05, 1.12, 520, 1500, .7)
    # ---------- Lesson to the viewer + pause
    look(0, CUE["g6"], 6); l_look(0, CUE["g6"], 4); blook(0, CUE["g6"], 4)
    card("wAsk", CUE["g6"] + .1, T["pause"] + 1.0)
    golu_arm("L", 70, T["pause"] - .1, 1.0)          # cups his ear: "you say it!"
    tl(f'tl.to("#g-head",{{rotation:-6,svgOrigin:"0 -240",duration:.3}},{f(T["pause"])});')
    card("wHelp3", CUE["k3"], END("m4") + .1)
    for lid in ("k3", "m4"):
        tl(f'tl.fromTo("#shiv",{{rotation:0}},{{rotation:3,svgOrigin:"0 0",duration:{BEAT},yoyo:true,repeat:{max(1,int(D[lid]/BEAT))},ease:"sine.inOut",immediateRender:false}},{f(CUE[lid])});')
        b_hop(CUE[lid] + .1, 40); b_hop(CUE[lid] + .7, 30)
    tl(f'tl.set("#shiv",{{rotation:0}},{f(END("m4")+.4)});')
    mithu_talk(CUE["m4"], D["m4"]); m_wing(CUE["m4"], 3)
    l_nod(CUE["k3"] + .2, 3)
    # ---------- Bye + loop back to frame 1
    card("wBye", CUE["g7"], DUR - .55, punch=False)
    tl(f'tl.to("#g-trunk",{{rotation:-26,svgOrigin:"0 -352",duration:.2,yoyo:true,repeat:5,ease:"sine.inOut"}},{f(CUE["g7"])});')
    tl(f'tl.to("#g-tippuff",{{opacity:0,y:-80,x:30,duration:.6,ease:"power1.in"}},{f(CUE["g7"]+.2)});')
    tl(f'tl.to("#xbunny",{{x:{BUN_OFF},duration:.3,ease:"power3.in"}},{f(CUE["k4"]+.3)});')
    b_hop(CUE["k4"] + .05, 50)
    gust(DUR - 1.1, 1400, 1.1, 1)
    tl(f'tl.fromTo("#mitBr",{{rotation:-8}},{{rotation:8,svgOrigin:"0 0",duration:.1,yoyo:true,repeat:3,ease:"sine.inOut",immediateRender:false}},{f(DUR-.75)}); tl.set("#mitBr",{{rotation:0}},{f(DUR-.33)});')
    tl(f'tl.set("#gwrap .pup",{{x:12,y:-4}},{f(DUR-.4)}); tl.set(".lpup",{{x:-6,y:4}},{f(DUR-.4)}); tl.set("#g-trunk",{{rotation:0}},{f(DUR-.4)}); tl.set("#g-head",{{rotation:0}},{f(DUR-.4)});')
    tl(f'tl.to("#punch",{{scale:1.05,duration:.45,ease:"power2.in"}},{f(DUR-.5)});')
    # blinks (offset Golu / Oonie / Bunny)
    t = 1.9
    while t < DUR - 1:
        tl(f'tl.to("#gwrap .pup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t)});')
        tl(f'tl.to(".lpup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t+1.3)});')
        tl(f'tl.to(".bpup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t+2.1)});')
        t += 3.3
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
    lipsync(g, "#g-mouth", "#g-rest", "-62 -314", [0, .5, .8, 1.1])
    lipsync(lips["nar"], "#l-mouth", "#l-smile", "0 82", [0, .55, .85, 1.1])
    bl = [max(a, b) for a, b in zip(lips["bunny"], lips["kids"])]
    lipsync(bl, "#b-mouth", "#b-rest", "0 -204", [0, .55, .8, 1.05])

def bush():
    clumps = [(-150, 40, 110), (150, 40, 110), (-80, -60, 120), (80, -60, 120), (0, -110, 110), (0, 40, 150), (-190, 120, 80), (190, 120, 80)]
    s = "".join(f'<circle cx="{BX+x}" cy="{BY+y}" r="{r}" fill="url(#{"gBush" if i % 2 else "gBush2"})"/>' for i, (x, y, r) in enumerate(clumps))
    s += "".join(f'<ellipse cx="{BX+x}" cy="{BY+y}" rx="26" ry="10" fill="#fffaf0" opacity=".5" transform="rotate(-20 {BX+x} {BY+y})"/>' for x, y in [(-110, -110), (40, -170), (120, -90), (-180, 0), (-40, -20), (90, 60)])
    return f'<g id="bush" filter="url(#f3d)">{s}</g>'

def tree():
    return ('<g id="tree">'
            '<path d="M180,1640 C190,1400 170,1250 200,1120 L270,1120 C290,1260 280,1420 300,1640Z" fill="url(#gTrunkT)"/>'
            '<g id="branch"><path d="M240,1200 C300,1170 340,1180 384,1186" stroke="#8a5a30" stroke-width="22" fill="none" stroke-linecap="round"/></g>'
            '<g filter="url(#f3d)"><circle cx="110" cy="960" r="150" fill="url(#gCanopyW)"/><circle cx="300" cy="900" r="160" fill="url(#gCanopyW)"/>'
            '<circle cx="220" cy="1040" r="150" fill="url(#gCanopyW)"/><circle cx="400" cy="1010" r="110" fill="url(#gCanopyW)"/><circle cx="30" cy="1060" r="110" fill="url(#gCanopyW)"/></g>'
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="30" ry="9" fill="#fffaf0" opacity=".55"/>' for x, y in [(80, 830), (280, 760), (420, 920), (160, 950), (330, 980)]) + '</g>')

def fence():
    posts = "".join(f'<rect x="{x}" y="1560" width="34" height="140" rx="10" fill="url(#gFence)"/><circle cx="{x+17}" cy="1562" r="17" fill="#f8e2bc"/><ellipse cx="{x+17}" cy="1548" rx="15" ry="6" fill="#fff" opacity=".8"/>' for x in range(-10, 1100, 110))
    return f'<g id="fence" opacity=".95"><rect x="0" y="1590" width="1080" height="20" rx="8" fill="#e8c898"/><rect x="0" y="1648" width="1080" height="20" rx="8" fill="#e8c898"/>{posts}</g>'

def gusts():
    out = ""
    for k in range(3):
        p = "".join(f'<path d="M{dx},{dy} C{dx+120},{dy-40} {dx+260},{dy+40} {dx+380},{dy} C{dx+440},{dy-20} {dx+480},{dy-62} {dx+446},{dy-90}" stroke="#ffffff" stroke-width="{w}" fill="none" stroke-linecap="round" opacity="{o}"/>'
                    for dx, dy, w, o in [(0, 0, 11, .85), (60, 70, 8, .6), (-40, 130, 6, .45)])
        out += f'<g id="gust{k}" opacity="0">{p}</g>'
    return out

def sparkle(id_, x, y, sc=1.0):
    st = "".join(f'<path d="M0,-34 L8,-8 L34,0 L8,8 L0,34 L-8,8 L-34,0 L-8,-8Z" fill="#fff6b0" transform="translate({dx},{dy}) scale({s})"/>' for dx, dy, s in [(0, 0, 1), (-56, 30, .55), (52, 36, .5), (30, -46, .4)])
    return f'<g transform="translate({x},{y}) scale({sc})"><g id="{id_}" opacity="0">{st}</g></g>'

def html():
    build()
    sunrays = "".join(f'<path d="M0,-100 L11,-126 L-11,-126Z" fill="#ffe3a0" transform="rotate({a})"/>' for a in range(0, 360, 30))
    frost = "".join(f'<ellipse cx="{(i*137)%1080}" cy="{1760 + (i*53)%320}" rx="{6+(i%3)*3}" ry="3" fill="#fffaf0" opacity=".75"/>' for i in range(60))
    motes = "".join(f'<circle cx="{(i*211)%1080}" cy="{(i*97)%1400 + 300}" r="{2+(i%3)}" fill="#fff4d6" opacity=".55"/>' for i in range(28))
    oonie = f'<g transform="translate({BX},{LH})"><g id="aL"><g filter="url(#f3d)">{OO.oonie()}</g></g></g>'
    mithu = f'<g filter="url(#f3d)"><g transform="translate({MI[0]},{MI[1]}) scale({MS})"><g id="mlean"><g id="mbob">{MITHU}</g></g></g></g>'
    bunny = (f'<g transform="translate({BUN[0]},{BUN[1]}) scale({BS})"><g id="xbunny" transform="translate({BUN_OFF},0)"><g id="rbunny"><g id="bbob"><g filter="url(#f3d)">{BUNNY}</g></g></g></g></g>')
    speedb = f'<g id="speedb" opacity="0">' + "".join(f'<path d="M{BUN[0]-300},{BUN[1]-y} h{200-y//3}" stroke="#ffffff" stroke-width="9" stroke-linecap="round" opacity=".8"/>' for y in (60, 110, 160)) + '</g>'
    mitB = f'<g transform="translate({MIT_B[0]},{MIT_B[1]})"><g id="mitBr" filter="url(#f3d)">{mitten(-1)}</g></g>'
    mitA = f'<g id="mitA" opacity="1"><g id="mitAw"><g id="mitAr">{mitten(1)}</g></g></g>'
    # caught-mitten pose on Golu's trunk tip lives in world coords at CATCH (Golu doesn't move during the hold)
    tipmit = ''
    puffFly = f'<g id="puffFly" opacity="0">{OO.puff(0, 0, 28, "gPuffL")}{OO.puff(-18, -16, 20, "gPuffL")}{OO.puff(18, -16, 20, "gPuffL")}</g>'
    svg = f'''<svg id="world" viewBox="0 0 1080 1920" width="1080" height="1920" xmlns="http://www.w3.org/2000/svg">
<defs>{defs}<clipPath id="clipAn"><rect x="0" y="0" width="1080" height="1712"/></clipPath><filter id="fblurH" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="6"/></filter></defs>
<rect width="1080" height="1920" fill="url(#gSkyG)"/>
<g transform="translate(905,900)"><circle id="sunglow" r="300" fill="url(#gHalo)"/><g>{sunrays}</g><circle r="88" fill="url(#gSunG)"/>
  <ellipse cx="-26" cy="-8" rx="7" ry="11" fill="#9a5a10"/><ellipse cx="26" cy="-8" rx="7" ry="11" fill="#9a5a10"/>
  <path d="M-28,18 q28,24 56,0" stroke="#9a5a10" stroke-width="6" fill="none" stroke-linecap="round"/></g>
{cloud("cl0", 120, 700, .9)}{cloud("cl1", 640, 640, .75)}{cloud("cl2", 420, 820, .55)}
<g transform="translate(0,-170)">
<g filter="url(#fblurH)"><ellipse cx="200" cy="1600" rx="720" ry="300" fill="url(#gHillW1)"/><ellipse cx="960" cy="1620" rx="680" ry="320" fill="url(#gHillW2)"/></g>
<rect x="0" y="1300" width="1080" height="260" fill="url(#gHaze)" opacity=".65"/>
{tree()}
{fence()}
<rect x="0" y="1720" width="1080" height="400" fill="url(#gGround)"/>
{frost}
<ellipse cx="{BX}" cy="1782" rx="260" ry="26" fill="#3a4a6a" opacity=".26"/>
<g clip-path="url(#clipAn)">{oonie}</g>
{bush()}
{mitB}
{speedb}
{bunny}
{mithu}
<ellipse cx="{GX}" cy="{GY+8}" rx="150" ry="22" fill="#3a4a6a" opacity=".22"/>
<g id="pgolu" transform="translate({GX},{GY}) scale({GS})"><g id="rgolu"><g id="lean"><g id="shiv"><g id="gwrap" filter="url(#f3d)">{GOLU}</g></g></g></g></g>
{tipmit}
{mitA}
{puffFly}
{sparkle("spark", CATCH[0], CATCH[1] - 40)}{sparkle("spark2", MIT_A[0], MIT_A[1] - 60)}
{gusts()}
</g>
<g id="motes">{motes}</g>
<rect width="1080" height="1920" fill="url(#gGlow)" style="mix-blend-mode:screen" opacity=".5"/>
</svg>'''
    css = """
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-latin-800-normal.woff2) format("woff2");font-weight:800}
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-devanagari-800-normal.woff2) format("woff2");font-weight:800;unicode-range:U+0900-097F,U+1CD0-1CF9,U+200C-200D,U+20A8,U+20B9,U+25CC,U+A830-A839,U+A8E0-A8FF}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#f6d6c2}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Baloo2,sans-serif}
#cam{position:absolute;inset:0;transform-origin:0 0}
#punch{position:absolute;inset:0;transform-origin:55% 70%}
#world{position:absolute;inset:0}
#ovl{position:absolute;inset:0}
.word{position:absolute;left:60px;width:860px;top:400px;text-align:center;line-height:1.08;white-space:nowrap}
.word .hi{font-size:124px;font-weight:800;-webkit-text-stroke:16px #fff;paint-order:stroke fill;text-shadow:0 10px 0 rgba(20,20,60,.22)}
.word .en{font-size:80px;font-weight:800;-webkit-text-stroke:14px #fff;paint-order:stroke fill;margin-top:4px;text-shadow:0 8px 0 rgba(20,20,60,.22)}
.word{opacity:0}
.badge{position:absolute;top:300px;left:150px;padding:12px 26px;border-radius:40px;background:rgba(255,255,255,.94);color:#3f4363;font-size:38px;font-weight:800;box-shadow:0 6px 0 rgba(20,20,60,.2)}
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
print("ok", len(J), "DUR", DUR, "CATCH", CATCH)
