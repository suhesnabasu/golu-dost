"""Golu & Dost Ep 14 — गोलू की कविता #2: मैं-मैं काली भेड़ | Baa Baa Black Sheep (traditional rhyme, our own Hindi words + own melody).
Golu's meadow on a FROSTY WINTER MORNING (Ep13 set re-lit), NEW lamb ऊनी / Oonie pops up from the Ep13 bush, 4 wool sacks,
Mithu's 7th hat = a wool pom-pom.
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

# ---- v2 cast from the series template + glossy Mithu
tsrc = open("/home/claude/golu_pipeline/gen_episode_template.py").read()
ns = {"math": math}
exec(tsrc[tsrc.index("COLS = ["):tsrc.index("def overlays():")], ns)
rg, GOLU, cloud = ns["rg"], ns["GOLU"], ns["cloud"]
FLAP = '<path d="M-12,-238 l-34,58 l52,-30z" fill="#ff9a5c"/><circle cx="0" cy="-236" r="13" fill="#ffd24a"/>'
assert FLAP in GOLU   # signature yellow bow-knot left of the collar
GOLU = GOLU.replace(FLAP, FLAP + '<g transform="translate(-52,-220)"><ellipse cx="-17" cy="0" rx="17" ry="12" fill="#ffc51c" transform="rotate(-18 -17 0)"/><ellipse cx="17" cy="0" rx="17" ry="12" fill="#ffc51c" transform="rotate(18 17 0)"/><circle r="12" fill="#ffd24a" stroke="#e09400" stroke-width="3"/><circle cx="-4" cy="-4" r="4" fill="#fff6c0"/></g>')
F3D = tsrc[tsrc.index('<filter id="f3d"'):tsrc.index('</filter>') + len('</filter>')]
MITHU = open(f"{HERE}/mithu_src.txt").read()
# Mithu's 7th hat: a fluffy dark-wool POM-POM (block, sand, leaf, sock, web puff, feather, pom-pom)
HAT = ('<g id="m-hat" opacity="0"><g transform="translate(12,-246)">'
       + OO.puff(-32, -6, 30, "gPuff") + OO.puff(32, -6, 30, "gPuff") + OO.puff(0, -36, 40, "gPuff") + '</g></g>')
MITHU = MITHU.replace('<g id="m-beak">', HAT + '<g id="m-beak">', 1)
assert MITHU.count('id="m-hat"') == 1

def lg(id_, stops, x2=0, y2=1):
    return f'<linearGradient id="{id_}" x1="0" y1="0" x2="{x2}" y2="{y2}">' + "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops) + '</linearGradient>'
defs = ns["defs"] + F3D + OO.DEFS + "".join([
    rg("gMBody", [(0, "#b8ff8a"), (.5, "#4fd65a"), (1, "#1f9c3a")], "38%", "30%", "75%"),
    rg("gMHead", [(0, "#c9ff9c"), (.55, "#5ade62"), (1, "#25a540")], "38%", "30%", "75%"),
    rg("gMWing", [(0, "#5fe36a"), (1, "#178a33")], "40%", "30%", "80%"),
    rg("gBeak", [(0, "#ffb08a"), (.5, "#ff5a3c"), (1, "#d02a1a")], "35%", "30%", "75%"),
    rg("gBush", [(0, "#b4dcae"), (.55, "#5f9a6c"), (1, "#3b6f4c")], "40%", "30%", "75%"),
    rg("gBush2", [(0, "#a6d0a2"), (.6, "#528c61"), (1, "#33613f")], "40%", "30%", "75%"),
    rg("gCanopyW", [(0, "#b6dca0"), (.6, "#5f9e5e"), (1, "#3c6e44")], "40%", "30%", "75%"),
    rg("gSunW", [(0, "#fffbe6"), (.6, "#ffe58a"), (1, "#ffc94a")], "40%", "38%", "65%"),
    rg("gHalo", [(0, "#fff1c9"), (.5, "#fff1c9"), (1, "#fff1c900")], "50%", "50%", "50%"),
    rg("gHillW1", [(0, "#d6e4ec"), (1, "#9fb8c8")], "40%", "20%", "80%"),
    rg("gHillW2", [(0, "#c8dae6"), (1, "#8eaabd")], "60%", "20%", "80%"),
    rg("gBreath", [(0, "#ffffff"), (.6, "#f2f8ff"), (1, "#f2f8ff00")], "50%", "50%", "50%"),
    lg("gSkyW", [(0, "#a9cdee"), (.5, "#cfe3f5"), (1, "#f3f7ff")]),
    lg("gHaze", [(0, "#ffffff00"), (.5, "#ffffffcc"), (1, "#ffffff00")]),
    lg("gGround", [(0, "#b9d6aa"), (1, "#93b884")]),
    lg("gTrunkT", [(0, "#b07a4a"), (1, "#7a4a24")], 1, 0),
    lg("gFence", [(0, "#f6e0bc"), (1, "#d6ac78")]),
])

# ---- layout (world coords; the whole world group is shifted up 170 px like Ep13)
GX, GY, GS = 410, 1830, .74          # Golu left-centre
BX, BY = 800, 1560                   # bush (Oonie hides behind it)
LH, LUP = 1910, 1240                 # Oonie head y hidden / up
MI = (236, 1196); MS = .55           # Mithu on the tree branch
SACKS = {1: (612, 1792), 2: (748, 1806), 3: (884, 1792), 4: (128, 1806)}
BREATH = (GX + 54, GY - 196)         # trunk tip in world coords

WORDS = [  # id, hindi, english, hi colour, en colour
    ("wBrr", "ब्ररर! सर्दी!", "Brrr! So cold!", "#1565c0", "#6a1fc2"),
    ("wBaa", "मैं-मैं!", "Baa!", "#3f4363", "#d81b60"),
    ("wWool", "ऊन", "Wool", "#3f4363", "#1565c0"),
    ("wBags", "तीन थैले", "Three bags", "#e65100", "#1565c0"),
    ("wYou", "तुम?", "You?", "#d81b60", "#1565c0"),
    ("wTitle", "मैं-मैं काली भेड़", "Baa Baa Black Sheep", "#3f4363", "#1565c0"),
    ("wFull", "तीन थैले!", "Three bags full!", "#e65100", "#1565c0"),
    ("wMe", "और मेरे लिए?", "And for me?", "#1565c0", "#6a1fc2"),
    ("wHat", "मेरी टोपी!", "My hat!", "#2e7d32", "#d81b60"),
    ("wThanks", "धन्यवाद!", "Thank you!", "#d81b60", "#2e7d32"),
    ("wCount", "एक, दो, तीन, चार!", "One, two, three, four!", "#6a1fc2", "#1565c0"),
    ("wBye", "कल फिर मिलेंगे!", "See you tomorrow!", "#d81b60", "#1565c0"),
]
NB = [("nb1", "1", "एक", "One", 40, "#6a1fc2"), ("nb2", "2", "दो", "Two", 270, "#c2185b"),
      ("nb3", "3", "तीन", "Three", 500, "#e65100"), ("nb4", "4", "चार", "Four", 730, "#2e7d32")]

def overlays():
    w = ""
    for i, hi, en, hc, ec in WORDS:
        w += f'<div class="word" id="{i}"><div class="hi" style="color:{hc}">{hi}</div><div class="en" style="color:{ec}">{en}</div></div>'
    for i, n, hi, en, x, c in NB:
        w += f'<div class="nb" id="{i}" style="left:{x}px;top:690px"><div class="nbn" style="background:{c}">{n}</div><div class="nbw" style="color:{c}">{hi} · {en}</div></div>'
    return w + '<div class="badge">गोलू की कविता #2 · Golu\'s Rhymes</div>'

J = []
def tl(s): J.append(s)
def word_in(i, t, punch=True):
    tl(f'tl.fromTo("#{i}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.32,ease:"back.out(2.6)",immediateRender:false}},{f(t)});')
    if punch: tl(f'tl.fromTo("#punch",{{scale:1}},{{scale:1.04,duration:.14,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def word_out(i, t): tl(f'tl.to("#{i}",{{opacity:0,scale:.6,duration:.18,ease:"power2.in"}},{f(t)});')
def card(i, t0, t1, punch=True): word_in(i, t0, punch); word_out(i, t1 - .18)
def nb_in(i, t): tl(f'tl.fromTo("#{i}",{{opacity:0,scale:.2,y:30}},{{opacity:1,scale:1,y:0,duration:.4,ease:"back.out(2.2)",immediateRender:false}},{f(t)});')
def nb_out(i, t): tl(f'tl.to("#{i}",{{opacity:0,scale:.4,duration:.16,ease:"power2.in"}},{f(t)});')
def nb_flash(i, t): tl(f'tl.fromTo("#{i}",{{scale:1}},{{scale:1.28,duration:.14,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def happy(t0, t1):
    tl(f'tl.set("#g-eyes",{{opacity:0}},{f(t0)}); tl.set("#g-happy",{{opacity:1}},{f(t0)}); tl.set("#g-eyes",{{opacity:1}},{f(t1)}); tl.set("#g-happy",{{opacity:0}},{f(t1)});')
def l_happy(t0, t1):
    tl(f'tl.set("#l-eyes",{{opacity:0}},{f(t0)}); tl.set("#l-happy",{{opacity:1}},{f(t0)}); tl.set("#l-eyes",{{opacity:1}},{f(t1)}); tl.set("#l-happy",{{opacity:0}},{f(t1)});')
def look(x, t, y=0): tl(f'tl.to("#gwrap .pup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def l_look(x, t, y=0): tl(f'tl.to(".lpup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def trunk(rot, t, d=.25, ease="back.out(2)"): tl(f'tl.to("#g-trunk",{{rotation:{rot},svgOrigin:"0 -352",duration:{d},ease:"{ease}"}},{f(t)});')
def g_hop(t, h=60): tl(f'tl.fromTo("#rgolu",{{y:0}},{{y:{-h},duration:.22,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def golu_arm(side, rot, t, hold, d=.22):
    o = "-138 -170" if side == "L" else "138 -170"
    tl(f'tl.to("#g-arm{side}",{{rotation:{rot},svgOrigin:"{o}",duration:{d},ease:"back.out(2)"}},{f(t)}); tl.to("#g-arm{side}",{{rotation:0,svgOrigin:"{o}",duration:.3,ease:"power2.inOut"}},{f(t+hold)});')
def shiver(t, dur):
    n = max(2, int(dur / .05))
    tl(f'tl.fromTo("#shiv",{{x:-4}},{{x:4,duration:.05,yoyo:true,repeat:{n-1},ease:"none",immediateRender:false}},{f(t)}); tl.set("#shiv",{{x:0}},{f(t+n*.05)});')
    tl(f'tl.to("#g-armL",{{rotation:-28,svgOrigin:"-138 -170",duration:.2}},{f(t)}); tl.to("#g-armR",{{rotation:28,svgOrigin:"138 -170",duration:.2}},{f(t)});')
    tl(f'tl.to("#g-armL",{{rotation:0,svgOrigin:"-138 -170",duration:.25}},{f(t+dur)}); tl.to("#g-armR",{{rotation:0,svgOrigin:"138 -170",duration:.25}},{f(t+dur)});')
def breath(t):
    for k in range(3):
        tl(f'tl.fromTo("#br{k}",{{opacity:0,scale:.3,x:0,y:0}},{{opacity:.95,scale:1,x:{70+k*30},y:{-8-k*10},duration:.45,ease:"power2.out",immediateRender:false}},{f(t+k*.18)});')
        tl(f'tl.to("#br{k}",{{opacity:0,scale:1.4,x:{120+k*36},y:{-24-k*14},duration:.5,ease:"power1.in"}},{f(t+k*.18+.45)});')
def mithu_talk(t, dur):
    n = max(1, int(round(dur / 0.5)))
    tl(f'tl.to("#m-head",{{rotation:-10,svgOrigin:"18 -140",duration:.25,yoyo:true,repeat:{2*n-1},ease:"sine.inOut"}},{f(t)});')
    tl(f'tl.to("#m-jaw",{{y:8,duration:.125,yoyo:true,repeat:{4*n-1}}},{f(t)});')
    tl(f'tl.to("#m-all",{{y:-24,duration:.25,yoyo:true,repeat:{2*n-1},ease:"power2.out"}},{f(t)});')
def m_wing(t, n=3): tl(f'tl.to("#m-wing",{{rotation:-30,svgOrigin:"-10 -130",duration:.12,yoyo:true,repeat:{2*n-1}}},{f(t)});')
def l_move(t, y0, y1, d=.35, ease="back.out(1.8)"):
    tl(f'tl.fromTo("#aL",{{y:{y0 - LH}}},{{y:{y1 - LH},duration:{d},ease:"{ease}",immediateRender:false}},{f(t)});')
def l_nod(t, n=2): tl(f'tl.fromTo("#l-head",{{rotation:0,y:0}},{{y:14,duration:.16,yoyo:true,repeat:{2*n-1},ease:"sine.inOut",immediateRender:false}},{f(t)});')
def ears(t, n=2):
    tl(f'tl.fromTo("#l-earL",{{rotation:0}},{{rotation:-14,svgOrigin:"-110 0",duration:.14,yoyo:true,repeat:{2*n-1},ease:"sine.inOut",immediateRender:false}},{f(t)});')
    tl(f'tl.fromTo("#l-earR",{{rotation:0}},{{rotation:14,svgOrigin:"110 0",duration:.14,yoyo:true,repeat:{2*n-1},ease:"sine.inOut",immediateRender:false}},{f(t+.06)});')
def lshake(t, n=6, a=7):
    tl(f'tl.fromTo("#l-shake",{{rotation:0}},{{rotation:{a},svgOrigin:"0 200",duration:.06,yoyo:true,repeat:{n-1},ease:"sine.inOut",immediateRender:false}},{f(t)}); tl.set("#l-shake",{{rotation:0,svgOrigin:"0 200"}},{f(t+n*.06+.01)});')
    ears(t, n // 2)
def bush_shake(t, n=6, a=4):
    tl(f'tl.fromTo("#bush",{{rotation:0}},{{rotation:{a},svgOrigin:"{BX} {BY+200}",duration:.06,yoyo:true,repeat:{n-1},ease:"sine.inOut",immediateRender:false}},{f(t)});')
    tl(f'tl.set("#bush",{{rotation:0,svgOrigin:"{BX} {BY+200}"}},{f(t + n*.06 + .01)});')
def fly(pid, t, x0, y0, x1, y1, d=.55, arc=-160):
    """a wool puff flies from (x0,y0) to (x1,y1) in world coords along an arc (two tweens)."""
    mx, my = (x0 + x1) / 2, min(y0, y1) + arc
    tl(f'tl.fromTo("#{pid}",{{opacity:1,x:{x0},y:{y0},scale:.6}},{{x:{mx},y:{my},scale:1,duration:{d/2},ease:"power1.out",immediateRender:false}},{f(t)});')
    tl(f'tl.to("#{pid}",{{x:{x1},y:{y1},scale:.7,duration:{d/2},ease:"power1.in"}},{f(t+d/2)}); tl.set("#{pid}",{{opacity:0}},{f(t+d)});')
def sack_in(n, t):
    tl(f'tl.fromTo("#sk{n}",{{opacity:0,scale:.2,y:-60}},{{opacity:1,scale:1,y:0,duration:.42,ease:"back.out(2.4)",immediateRender:false}},{f(t)});')
def sack_hop(n, t, h=34): tl(f'tl.fromTo("#skh{n}",{{y:0}},{{y:{-h},duration:.16,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')

def build():
    tl('tl.set(".word",{opacity:0,scale:.3},0); tl.set(".nb",{opacity:0},0); tl.set(".skw",{opacity:0},0); tl.set(".fp",{opacity:0},0); tl.set(".brp",{opacity:0},0);')
    tl('tl.set("#g-trunk",{svgOrigin:"0 -352"},0); tl.set("#g-ear",{svgOrigin:"-90 -380"},0); tl.set("#g-ear2",{svgOrigin:"90 -380"},0);')
    nb = int(DUR / BEAT)
    # idle life (finite repeats so the timeline stays seekable)
    tl(f'tl.to("#g-body",{{scaleY:.96,scaleX:1.02,svgOrigin:"0 0",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#g-head",{{y:8,rotation:2,svgOrigin:"0 -240",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.1);')
    tl(f'tl.to("#g-ear",{{rotation:-7,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.16);')
    tl(f'tl.to("#g-ear2",{{rotation:6,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.3);')
    tl(f'tl.to("#sunface",{{rotation:360,svgOrigin:"0 0",duration:{DUR},ease:"none"}},0);')
    for i, d in enumerate([70, -60, 50]): tl(f'tl.fromTo("#cl{i}",{{x:0}},{{x:{d},duration:{DUR},ease:"none"}},0);')
    tl(f'tl.to("#mbob",{{y:-10,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.2);')
    tl(f'tl.fromTo("#frostfall",{{y:0}},{{y:120,duration:{DUR},ease:"none"}},0);')
    tl('tl.set("#gwrap .pup",{x:9,y:-2},0);')   # Golu looks at the bush (frame 1 == last frame)
    # ---------- HOOK: Golu shivers, frost breath
    tl(f'tl.fromTo("#punch",{{scale:1.06}},{{scale:1,duration:.6,ease:"power2.out",immediateRender:false}},0);')
    card("wBrr", 0.08, T["pop"] - 0.05, punch=False)
    shiver(0.0, END("h1") + .1); breath(0.15); breath(1.4)
    # ---------- Oonie pops up from the bush
    bush_shake(T["pop"] - .45, 7, 5)
    l_move(T["pop"], LH, LUP, .42, "back.out(2.2)")
    ears(T["pop"] + .25, 2)
    tl(f'tl.fromTo("#punch",{{scale:1}},{{scale:1.05,duration:.16,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(T["pop"])});')
    g_hop(T["pop"] + .05, 50); look(14, T["pop"] + .05, -6)
    tl(f'tl.set(".lpup",{{x:-7,y:2}},{f(T["pop"])});')
    card("wBaa", CUE["h2"], CUE["v1"] - .05, punch=False)
    # ---------- Verse 1 (Hindi)
    trunk(26, CUE["v1"] + .2); trunk(0, END("v1") - .2)
    card("wWool", CUE["v1"] + .05, CUE["v2"] + D["v2"] * .42)
    l_nod(CUE["v2"], 2); l_happy(CUE["v2"] + .2, END("v2"))
    card("wBags", CUE["v2"] + D["v2"] * .45, END("v2") + .05, punch=False)
    for n, t in ((1, T["s1"]), (2, T["s2"]), (3, T["s3"])):
        lshake(t - .35, 4, 6)
        x, y = SACKS[n]
        fly(f"fp{n}", t - .3, BX, LUP + 20, x, y - 150, .45, -120)
        sack_in(n, t + .1); nb_in(f"nb{n}", t + .15)
    # bag 3 hops toward the camera + Golu points at the viewer: तुम?
    tl(f'tl.fromTo("#skh3",{{scale:1}},{{scale:1.35,svgOrigin:"0 0",duration:.25,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(T["you"])});')
    trunk(-20, T["you"]); trunk(0, T["you"] + .8); look(0, T["you"], 6); look(9, T["you"] + .9, -2)
    card("wYou", T["you"], CUE["m0"] - .05, punch=False)
    # Mithu: Wool! Wool!
    mithu_talk(CUE["m0"], D["m0"]); m_wing(CUE["m0"])
    card("wWool", CUE["m0"], END("m0") + .05, punch=False)
    tl(f'tl.to("#wWool .en",{{scale:1.18,duration:.15,yoyo:true,repeat:1}},{f(CUE["m0"] + .05)}); tl.to("#wWool .en",{{scale:1.18,duration:.15,yoyo:true,repeat:1}},{f(CUE["m0"] + D["m0"]*.5)});')
    # ---------- Verse 2 (English chorus): beat bounces
    card("wTitle", CUE["e1"], END("e1") + .05)
    card("wFull", CUE["e2"] + D["e2"] * .4, END("e2") + .05)
    t = CUE["e1"]; k = 0
    while t < END("e4b"):
        sack_hop(1 + k % 3, t + .05, 24); k += 1; t += BEAT
    tl(f'tl.fromTo("#shiv",{{rotation:0}},{{rotation:3,svgOrigin:"0 0",duration:{BEAT},yoyo:true,repeat:{int((END("e4b")-CUE["e1"])/BEAT)},ease:"sine.inOut",immediateRender:false}},{f(CUE["e1"])});')
    tl(f'tl.set("#shiv",{{rotation:0}},{f(END("e4b")+.3)});')
    l_nod(CUE["e2"] + .1, 2); l_nod(CUE["e2"] + D["e2"] * .6, 1)
    nb_flash("nb1", CUE["e3"] + .1); nb_flash("nb2", CUE["e3"] + D["e3"] * .55); nb_flash("nb3", CUE["e4a"] + D["e4a"] * .55)
    sack_hop(1, CUE["e3"] + .1, 46); sack_hop(2, CUE["e3"] + D["e3"] * .55, 46); sack_hop(3, CUE["e4a"] + D["e4a"] * .55, 46)
    for t in (CUE["e1"], CUE["e2"], CUE["e3"], CUE["e4a"]):
        tl(f'tl.fromTo("#punch",{{scale:1}},{{scale:1.025,duration:.12,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
    happy(CUE["e4b"], END("e4b"))
    # ---------- Twist: और मेरे लिए?
    card("wMe", CUE["t1"], CUE["t2"] + .3)
    shiver(CUE["t1"] - .1, D["t1"] + .5); breath(CUE["t1"]); look(12, CUE["t1"], -8)
    lshake(T["shake"], 10, 8)
    tl(f'tl.fromTo("#punch",{{scale:1}},{{scale:1.06,duration:.2,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(T["shake"] + .2)});')
    x4, y4 = SACKS[4]
    fly("fp4", T["shake"] + .3, BX, LUP + 20, x4, y4 - 150, .7, -260)
    fly("fp5", T["shake"] + .45, BX, LUP + 20, x4 + 10, y4 - 140, .7, -220)
    sack_in(4, T["s4"]); nb_in("nb4", T["s4"] + .05)
    # pom-pom arcs onto Mithu
    fly("fp6", T["hat"] - .55, BX, LUP + 20, MI[0] + 8, MI[1] - 150, .55, -200)
    tl(f'tl.set("#m-hat",{{opacity:1}},{f(T["hat"])});')
    tl(f'tl.fromTo("#m-hat",{{y:-60}},{{y:0,duration:.3,ease:"back.out(3)",immediateRender:false}},{f(T["hat"])});')
    mithu_talk(CUE["m1"], D["m1"]); m_wing(CUE["m1"], 4)
    card("wHat", CUE["m1"], END("m1") + .1, punch=False)
    look(-12, CUE["m1"], -10); l_look(-10, CUE["m1"], -6)
    # ---------- Thank you
    card("wThanks", CUE["t3"], END("t4") + .1)
    happy(CUE["t3"], END("t4")); l_happy(CUE["t3"] + .3, END("t4")); look(9, END("t4"), -2); l_look(0, CUE["t3"], 0)
    tl(f'tl.to("#g-trunk",{{rotation:-24,svgOrigin:"0 -352",duration:.2,yoyo:true,repeat:3,ease:"sine.inOut"}},{f(CUE["t3"])});')
    g_hop(CUE["t4"], 40); ears(CUE["t4"], 2)
    # ---------- Recap 1-2-3-4
    card("wCount", CUE["d1"], END("d2"), punch=False)
    for j, n in enumerate((1, 2, 3, 4)):
        for lid in ("d1", "d2"):
            tj = CUE[lid] + D[lid] * (.04 + .23 * j)
            nb_flash(f"nb{n}", tj); sack_hop(n, tj, 40)
    golu_arm("R", -70, CUE["d2"], 1.2); golu_arm("L", 60, CUE["d2"] + .1, 1.1)
    # ---------- Bye + loop back to frame 1
    card("wBye", CUE["g1"], DUR - .55, punch=False)
    tl(f'tl.to("#g-trunk",{{rotation:-26,svgOrigin:"0 -352",duration:.2,yoyo:true,repeat:5,ease:"sine.inOut"}},{f(CUE["g1"])});')
    look(0, CUE["g1"], 4); l_look(0, CUE["g1"], 2)
    mithu_talk(CUE["g2"], D["g2"]); m_wing(CUE["g2"])
    for n in (1, 2, 3, 4):
        nb_out(f"nb{n}", T["exit"] + .1 * n)
        tl(f'tl.to("#sk{n}",{{opacity:0,scale:.4,duration:.25,ease:"power2.in"}},{f(T["exit"] + .4 + .08 * n)});')
    l_move(DUR - 1.3, LUP, LH, .45, "power2.in"); bush_shake(DUR - 1.3, 6, 4)
    tl(f'tl.set("#m-hat",{{opacity:0}},{f(DUR - .8)});')
    look(9, DUR - .8, -2)
    tl(f'tl.set("#gwrap .pup",{{x:9,y:-2}},{f(DUR-.35)}); tl.set("#g-trunk",{{rotation:0}},{f(DUR-.35)});')
    shiver(DUR - .7, .65); breath(DUR - .6)
    tl(f'tl.to("#punch",{{scale:1.06,duration:.45,ease:"power2.in"}},{f(DUR-.5)});')
    # chorus lines: Mithu bobs along
    for lid in ("e1", "e2", "e3", "e4a", "t4", "d2"):
        tl(f'tl.to("#m-all",{{y:-14,duration:.25,yoyo:true,repeat:{max(1, int(D[lid]/.5))*2-1},ease:"sine.inOut"}},{f(CUE[lid])});')
    # blinks (offset Golu / Oonie)
    t = 1.7
    while t < DUR - 1:
        tl(f'tl.to("#gwrap .pup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t)});')
        tl(f'tl.to(".lpup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t+1.3)});')
        t += 3.2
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
    lipsync(g, "#g-mouth", "#g-smile", "-62 -314", [0, .5, .8, 1.1])
    lipsync(lips["nar"], "#l-mouth", "#l-smile", "0 82", [0, .55, .85, 1.1])

def bush():
    clumps = [(-150, 40, 110), (150, 40, 110), (-80, -60, 120), (80, -60, 120), (0, -110, 110), (0, 40, 150), (-190, 120, 80), (190, 120, 80)]
    s = "".join(f'<circle cx="{BX+x}" cy="{BY+y}" r="{r}" fill="url(#{"gBush" if i % 2 else "gBush2"})"/>' for i, (x, y, r) in enumerate(clumps))
    s += "".join(f'<ellipse cx="{BX+x}" cy="{BY+y}" rx="26" ry="10" fill="#f4fbff" opacity=".55" transform="rotate(-20 {BX+x} {BY+y})"/>' for x, y in [(-110, -110), (40, -170), (120, -90), (-180, 0), (-40, -20), (90, 60)])
    return f'<g id="bush" filter="url(#f3d)">{s}</g>'

def tree():
    return ('<g id="tree">'
            '<path d="M180,1640 C190,1400 170,1250 200,1120 L270,1120 C290,1260 280,1420 300,1640Z" fill="url(#gTrunkT)"/>'
            '<path d="M240,1200 C300,1170 330,1180 360,1190" stroke="#8a5a30" stroke-width="22" fill="none" stroke-linecap="round"/>'
            '<g filter="url(#f3d)"><circle cx="110" cy="960" r="150" fill="url(#gCanopyW)"/><circle cx="300" cy="900" r="160" fill="url(#gCanopyW)"/>'
            '<circle cx="220" cy="1040" r="150" fill="url(#gCanopyW)"/><circle cx="400" cy="1010" r="110" fill="url(#gCanopyW)"/><circle cx="30" cy="1060" r="110" fill="url(#gCanopyW)"/></g>'
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="30" ry="9" fill="#f4fbff" opacity=".6"/>' for x, y in [(80, 830), (280, 760), (420, 920), (160, 950), (330, 980)]) + '</g>')

def fence():
    posts = "".join(f'<rect x="{x}" y="1560" width="34" height="140" rx="10" fill="url(#gFence)"/><circle cx="{x+17}" cy="1562" r="17" fill="#f6e0bc"/><ellipse cx="{x+17}" cy="1548" rx="15" ry="6" fill="#fff" opacity=".8"/>' for x in range(-10, 1100, 110))
    return f'<g id="fence" opacity=".95"><rect x="0" y="1590" width="1080" height="20" rx="8" fill="#e8c898"/><rect x="0" y="1648" width="1080" height="20" rx="8" fill="#e8c898"/>{posts}</g>'

def html():
    build()
    sunrays = "".join(f'<path d="M0,-108 L12,-136 L-12,-136Z" fill="#ffe58a" transform="rotate({a})"/>' for a in range(0, 360, 30))
    frost = "".join(f'<ellipse cx="{(i*137)%1080}" cy="{1760 + (i*53)%320}" rx="{6+(i%3)*3}" ry="3" fill="#f4fbff" opacity=".8"/>' for i in range(60))
    fall = "".join(f'<circle cx="{(i*211)%1080}" cy="{(i*97)%1500 - 200}" r="{2+(i%3)}" fill="#ffffff" opacity=".5"/>' for i in range(40))
    oonie = f'<g transform="translate({BX},{LH})"><g id="aL"><g filter="url(#f3d)">{OO.oonie()}</g></g></g>'
    sacks = "".join(f'<g transform="translate({x},{y})"><g id="sk{n}" class="skw"><g id="skh{n}">{OO.sack(n)}'
                    f'<circle cx="0" cy="-62" r="30" fill="#fff" opacity=".92"/><text x="0" y="-48" text-anchor="middle" font-family="Baloo2" font-weight="800" font-size="44" fill="#6a1fc2">{n}</text></g></g></g>'
                    for n, (x, y) in SACKS.items())
    puffs = "".join(f'<g id="fp{k}" class="fp">{OO.puff(0, 0, 26 if k < 6 else 30, "gPuff")}</g>' for k in range(1, 7))
    brs = "".join(f'<circle id="br{k}" class="brp" cx="0" cy="0" r="{26+k*6}" fill="url(#gBreath)"/>' for k in range(3))
    mithu = f'<g filter="url(#f3d)"><g transform="translate({MI[0]},{MI[1]}) scale({MS})"><g id="mbob">{MITHU}</g></g></g>'
    svg = f'''<svg id="world" viewBox="0 0 1080 1920" width="1080" height="1920" xmlns="http://www.w3.org/2000/svg">
<defs>{defs}<clipPath id="clipAn"><rect x="0" y="0" width="1080" height="1712"/></clipPath><filter id="fblurH" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="3"/></filter></defs>
<rect width="1080" height="1920" fill="url(#gSkyW)"/>
<g transform="translate(860,250)"><circle r="230" fill="url(#gHalo)" opacity=".8"/><g id="sunface">{sunrays}</g><circle r="96" fill="url(#gSunW)"/>
  <ellipse cx="-28" cy="-10" rx="8" ry="12" fill="#8a5a00"/><ellipse cx="28" cy="-10" rx="8" ry="12" fill="#8a5a00"/>
  <path d="M-30,20 q30,26 60,0" stroke="#8a5a00" stroke-width="6" fill="none" stroke-linecap="round"/></g>
{cloud("cl0", 150, 640, 1.0)}{cloud("cl1", 700, 700, .8)}{cloud("cl2", 480, 200, .6)}
<g transform="translate(0,-170)">
<g filter="url(#fblurH)"><ellipse cx="200" cy="1600" rx="720" ry="300" fill="url(#gHillW1)"/><ellipse cx="960" cy="1620" rx="680" ry="320" fill="url(#gHillW2)"/></g>
<rect x="0" y="1300" width="1080" height="260" fill="url(#gHaze)" opacity=".7"/>
{tree()}
{fence()}
<rect x="0" y="1720" width="1080" height="400" fill="url(#gGround)"/>
{frost}
<ellipse cx="{BX}" cy="1782" rx="260" ry="26" fill="#2f5a3c" opacity=".3"/>
<g clip-path="url(#clipAn)">{oonie}</g>
{bush()}
<ellipse cx="{GX}" cy="{GY+8}" rx="150" ry="22" fill="#1c2340" opacity=".18"/>
{sacks}
{mithu}
<g id="pgolu" transform="translate({GX},{GY}) scale({GS})"><g id="rgolu"><g id="shiv"><g id="gwrap" filter="url(#f3d)">{GOLU}</g></g></g></g>
<g transform="translate({BREATH[0]},{BREATH[1]})">{brs}</g>
<g>{puffs}</g>
</g>
<g id="frostfall">{fall}</g>
</svg>'''
    css = """
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-latin-800-normal.woff2) format("woff2");font-weight:800}
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-devanagari-800-normal.woff2) format("woff2");font-weight:800;unicode-range:U+0900-097F,U+1CD0-1CF9,U+200C-200D,U+20A8,U+20B9,U+25CC,U+A830-A839,U+A8E0-A8FF}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#cfe3f5}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Baloo2,sans-serif}
#cam{position:absolute;inset:0}
#punch{position:absolute;inset:0;transform-origin:60% 62%}
#world{position:absolute;inset:0}
#ovl{position:absolute;inset:0}
.word{position:absolute;left:60px;width:860px;top:400px;text-align:center;line-height:1.08;white-space:nowrap}
.word .hi{font-size:124px;font-weight:800;-webkit-text-stroke:16px #fff;paint-order:stroke fill;text-shadow:0 10px 0 rgba(20,20,60,.22)}
.word .en{font-size:80px;font-weight:800;-webkit-text-stroke:14px #fff;paint-order:stroke fill;margin-top:4px;text-shadow:0 8px 0 rgba(20,20,60,.22)}
.word,.nb{opacity:0}
.nb{position:absolute;width:250px;text-align:center;transform-origin:50% 100%}
.nb .nbn{width:96px;height:96px;margin:0 auto;border-radius:50%;color:#fff;font-size:62px;line-height:1;display:flex;align-items:center;justify-content:center;padding-top:8px;font-weight:800;border:7px solid #fff;box-shadow:0 8px 0 rgba(0,40,90,.18)}
.nb .nbw{display:inline-block;margin-top:6px;padding:2px 14px;border-radius:30px;background:rgba(255,255,255,.95);font-size:40px;font-weight:800;white-space:nowrap}
.badge{position:absolute;top:290px;left:150px;padding:12px 26px;border-radius:40px;background:rgba(255,255,255,.94);color:#3f4363;font-size:38px;font-weight:800;box-shadow:0 6px 0 rgba(20,20,60,.2)}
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
