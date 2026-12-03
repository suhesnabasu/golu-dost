"""Golu & Dost Ep 18 — गोलू की कविता #4: मछली जल की रानी है | Little Fish, Queen of the Water
(anonymous traditional Hindi folk rhyme — opening lines kept, the 'बाहर निकालो, मर जाएगी' line replaced by OUR OWN kind line;
English verse = our own words; our own music_gm melody). NEW set: the village pond गाँव का तालाब on a sunny winter morning
(peepal tree, mist, lily pads + lotus, stone ghat + wooden railing). NEW prop-character: मछली रानी the Fish Queen + 3 baby fish.
Pari & Chintu sing the kids' chorus on screen. Mithu's 11th hat = a pink lotus petal.
usage: python3 gen_episode.py <project dir>   (needs timing.json next to this file and <proj>/assets/lips.json)"""
import json, math, sys, os
PROJ = sys.argv[1]; BEAT = 0.5
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, "/home/claude/golu_pipeline")
import props18 as P
T = json.load(open(f"{HERE}/timing.json")); DUR = T["DUR"]; D = T["D"]
CUE = dict((k, v) for k, v in T["CUES"])
lips = json.load(open(f"{PROJ}/assets/lips.json"))
END = lambda lid: CUE[lid] + D[lid]
def f(v): return f"{v:.3f}"

# ---- v2 cast from the series template + glossy Mithu
tsrc = open("/home/claude/golu_pipeline/gen_episode_template.py").read()
ns = {"math": math}
exec(tsrc[tsrc.index("COLS = ["):tsrc.index("def overlays():")], ns)
rg, GOLU, KIDS = ns["rg"], ns["GOLU"], ns["KIDS"]
FLAP = '<path d="M-12,-238 l-34,58 l52,-30z" fill="#ff9a5c"/><circle cx="0" cy="-236" r="13" fill="#ffd24a"/>'
assert FLAP in GOLU   # signature yellow bow-knot left of the collar
GOLU = GOLU.replace(FLAP, FLAP + '<g transform="translate(-52,-220)"><ellipse cx="-17" cy="0" rx="17" ry="12" fill="#ffc51c" transform="rotate(-18 -17 0)"/><ellipse cx="17" cy="0" rx="17" ry="12" fill="#ffc51c" transform="rotate(18 17 0)"/><circle r="12" fill="#ffd24a" stroke="#e09400" stroke-width="3"/><circle cx="-4" cy="-4" r="4" fill="#fff6c0"/></g>')
F3D = tsrc[tsrc.index('<filter id="f3d"'):tsrc.index('</filter>') + len('</filter>')]
MITHU = open(f"{HERE}/mithu_src.txt").read()
# Mithu's 11th hat: a pink LOTUS PETAL (block, sand, leaf, sock, web puff, feather, pom-pom, carrot, star, mitten, petal)
HAT = '<g id="m-hat" opacity="0"><g transform="translate(10,-250) rotate(-28)">' + P.petal("m-petal", 2.4) + '</g></g>'
MITHU = MITHU.replace('<g id="m-beak">', HAT + '<g id="m-beak">', 1)
assert MITHU.count('id="m-hat"') == 1

# ---- layout (screen coords)
GX, GY, GS = 580, 1690, .74          # Golu
KY, KS = 1700, .70                   # kids' feet + scale
PX, CX = 125, 293                    # Pari, Chintu (both LEFT of Golu; the fish lives RIGHT)
FX, FW = 820, 1290                   # Fish Queen spot + waterline
FS = 1.05
BABY = [(570, 1150, "gBabyY"), (710, 1150, "gBabyB"), (850, 1150, "gBabyL")]
BW = 1150                            # babies' waterline (farther into the pond)
MI = (262, 792); MS = .55            # Mithu on the peepal branch
HAT_W = (MI[0] + 10 * MS, MI[1] - 250 * MS)
SUN = (900, 770)
KIDS = KIDS.replace('<g id="kidA" transform="translate(150,1880) scale(.78)"', f'<g id="kidA" transform="translate({PX},{KY}) scale({KS})"')
KIDS = KIDS.replace('<g id="kidB" transform="translate(930,1880) scale(.78)"', f'<g id="kidB" transform="translate({CX},{KY}) scale({KS})"')
assert KIDS.count(f"translate({PX},{KY})") == 1 and KIDS.count(f"translate({CX},{KY})") == 1

defs = ns["defs"] + F3D + P.DEFS + "".join([
    rg("gMBody", [(0, "#b8ff8a"), (.5, "#4fd65a"), (1, "#1f9c3a")], "38%", "30%", "75%"),
    rg("gMHead", [(0, "#c9ff9c"), (.55, "#5ade62"), (1, "#25a540")], "38%", "30%", "75%"),
    rg("gMWing", [(0, "#5fe36a"), (1, "#178a33")], "40%", "30%", "80%"),
    rg("gBeak", [(0, "#ffb08a"), (.5, "#ff5a3c"), (1, "#d02a1a")], "35%", "30%", "75%"),
])

WORDS = [  # id, hindi, english, hi colour, en colour
    ("wSplash", "छपाक!", "SPLASH!", "#0277bd", "#e65100"),
    ("wFish", "मछली", "Fish", "#d81b60", "#1565c0"),
    ("wWater", "पानी", "Water", "#0277bd", "#6a1fc2"),
    ("wQueen", "मछली जल की रानी है", "Fish is the queen of the water", "#d81b60", "#1565c0"),
    ("wShy", "डर जाएगी", "She'll get shy & hide", "#6a1fc2", "#d81b60"),
    ("wFar", "दूर से देखो", "Look from far away", "#2e7d32", "#1565c0"),
    ("wLittle", "मछली रानी", "Little fish, the water queen", "#d81b60", "#1565c0"),
    ("wWater2", "पानी", "Water", "#0277bd", "#6a1fc2"),
    ("wWave", "हाथ हिलाओ!", "Wave hello!", "#e65100", "#1565c0"),
    ("wHello", "नमस्ते!", "Hello!", "#d81b60", "#1565c0"),
    ("wSplash2", "छपाक! छपाक!", "SPLASH! SPLASH!", "#0277bd", "#e65100"),
    ("wHat", "मेरी टोपी!", "My hat!", "#2e7d32", "#d81b60"),
    ("wStay", "पानी में रहने दो!", "Let her stay in the water!", "#0277bd", "#d81b60"),
    ("wCount", "एक · दो · तीन", "One · Two · Three", "#d81b60", "#1565c0"),
    ("wBye", "कल फिर मिलेंगे!", "See you tomorrow!", "#d81b60", "#1565c0"),
]
NB = [("nb1", "1", "एक", "One", BABY[0][0] - 70, BABY[0][1] - 245, "#e6a100"),
      ("nb2", "2", "दो", "Two", BABY[1][0] - 70, BABY[1][1] - 245, "#0277bd"),
      ("nb3", "3", "तीन", "Three", BABY[2][0] - 70, BABY[2][1] - 245, "#6a1fc2")]

def overlays():
    w = ""
    for i, hi, en, hc, ec in WORDS:
        w += f'<div class="word" id="{i}"><div class="hi" style="color:{hc}">{hi}</div><div class="en" style="color:{ec}">{en}</div></div>'
    for i, n, hi, en, x, y, c in NB:
        w += f'<div class="nb" id="{i}" style="left:{x}px;top:{y}px"><div class="nbn" style="background:{c}">{n}</div><div class="nbw" style="color:{c}">{hi} · {en}</div></div>'
    return w + '<div class="badge">गोलू की कविता #4 · Golu\'s Rhymes</div>'

J = []; ROT = []
def tl(s): J.append(s)
def word_in(i, t, punch=True):
    tl(f'tl.fromTo("#{i}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.32,ease:"back.out(2.6)",immediateRender:false}},{f(t)});')
    if punch: tl(f'tl.fromTo("#punch",{{scale:1.06}},{{scale:1.09,duration:.14,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def word_out(i, t): tl(f'tl.to("#{i}",{{opacity:0,scale:.6,duration:.18,ease:"power2.in"}},{f(t)});')
def card(i, t0, t1, punch=True): word_in(i, t0, punch); word_out(i, t1 - .18)
def en_pulse(i, t): tl(f'tl.to("#{i} .en",{{scale:1.18,duration:.15,yoyo:true,repeat:1}},{f(t)});')
def nb_in(i, t): tl(f'tl.fromTo("#{i}",{{opacity:0,scale:.2,y:30}},{{opacity:1,scale:1,y:0,duration:.4,ease:"back.out(2.2)",immediateRender:false}},{f(t)});')
def nb_out(i, t): tl(f'tl.to("#{i}",{{opacity:0,scale:.4,duration:.16,ease:"power2.in"}},{f(t)});')
def nb_flash(i, t): tl(f'tl.fromTo("#{i}",{{scale:1}},{{scale:1.25,duration:.14,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def happy(t0, t1):
    tl(f'tl.set("#g-eyes",{{opacity:0}},{f(t0)}); tl.set("#g-happy",{{opacity:1}},{f(t0)}); tl.set("#g-eyes",{{opacity:1}},{f(t1)}); tl.set("#g-happy",{{opacity:0}},{f(t1)});')
def look(x, t, y=0): tl(f'tl.to("#gwrap .pup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def k_look(x, t, y=0): tl(f'tl.to(".kpup",{{x:{x},y:{y},duration:.2,ease:"power2.out",stagger:.06}},{f(t)});')
def trunk(rot, t, d=.25, ease="back.out(2)"): tl(f'tl.to("#g-trunk",{{rotation:{rot},svgOrigin:"0 -352",duration:{d},ease:"{ease}"}},{f(t)});')
def golu_arm(side, rot, t, hold, d=.22):
    o = "-138 -170" if side == "L" else "138 -170"
    tl(f'tl.to("#g-arm{side}",{{rotation:{rot},svgOrigin:"{o}",duration:{d},ease:"back.out(2)"}},{f(t)}); tl.to("#g-arm{side}",{{rotation:0,svgOrigin:"{o}",duration:.3,ease:"power2.inOut"}},{f(t+hold)});')
def k_arm(k, side, rot, t, hold, d=.2):
    o = {("A", "L"): "-62 -230", ("A", "R"): "62 -230", ("B", "L"): "-60 -232", ("B", "R"): "60 -232"}[(k, side)]
    tl(f'tl.to("#k{k}-arm{side}",{{rotation:{rot},svgOrigin:"{o}",duration:{d},ease:"back.out(2)"}},{f(t)}); tl.to("#k{k}-arm{side}",{{rotation:0,svgOrigin:"{o}",duration:.3,ease:"power2.inOut"}},{f(t+hold)});')
def k_wave(k, side, t, n=3):
    o = {("A", "L"): "-62 -230", ("A", "R"): "62 -230", ("B", "L"): "-60 -232", ("B", "R"): "60 -232"}[(k, side)]
    up = -115 if side == "R" else 115
    tl(f'tl.to("#k{k}-arm{side}",{{rotation:{up},svgOrigin:"{o}",duration:.2,ease:"back.out(2)"}},{f(t)});')
    tl(f'tl.to("#k{k}-arm{side}",{{rotation:{up + (22 if side == "R" else -22)},svgOrigin:"{o}",duration:.16,yoyo:true,repeat:{2*n-1},ease:"sine.inOut"}},{f(t+.2)});')
    tl(f'tl.to("#k{k}-arm{side}",{{rotation:0,svgOrigin:"{o}",duration:.3,ease:"power2.inOut"}},{f(t+.2+.32*n)});')
def mithu_talk(t, dur):
    n = max(1, int(round(dur / 0.5)))
    tl(f'tl.to("#m-head",{{rotation:-10,svgOrigin:"18 -140",duration:.25,yoyo:true,repeat:{2*n-1},ease:"sine.inOut"}},{f(t)});')
    tl(f'tl.to("#m-jaw",{{y:8,duration:.125,yoyo:true,repeat:{4*n-1}}},{f(t)});')
    tl(f'tl.to("#m-all",{{y:-24,duration:.25,yoyo:true,repeat:{2*n-1},ease:"power2.out"}},{f(t)});')
def m_wing(t, n=3): tl(f'tl.to("#m-wing",{{rotation:-30,svgOrigin:"-10 -130",duration:.12,yoyo:true,repeat:{2*n-1}}},{f(t)});')
def ears(t, n=2):
    tl(f'tl.fromTo("#g-ear",{{rotation:0}},{{rotation:-16,duration:.12,yoyo:true,repeat:{2*n-1},immediateRender:false}},{f(t)});')
    tl(f'tl.fromTo("#g-ear2",{{rotation:0}},{{rotation:15,duration:.12,yoyo:true,repeat:{2*n-1},immediateRender:false}},{f(t+.06)});')
# ---- fish rig: #fq = position (x,y relative to the spot), #fq-rot = rotation only (svgOrigin 0 0), faces RIGHT
HIDE, PEEK, UP = 150, -18, -45
def fq_to(y, t, d=.35, ease="back.out(1.8)", x=None):
    xs = f",x:{x}" if x is not None else ""
    tl(f'tl.to("#fq",{{y:{y}{xs},duration:{d},ease:"{ease}"}},{f(t)});')
def fq_face(state, t):
    """state: smile | o | grin | happy | wink"""
    eyes = 0 if state == "happy" else 1
    tl(f'tl.set("#fq-eyes",{{opacity:{eyes}}},{f(t)}); tl.set("#fq-happy",{{opacity:{1-eyes}}},{f(t)});')
    tl(f'tl.set("#fq-eyeR",{{opacity:{0 if state == "wink" else 1}}},{f(t)}); tl.set("#fq-wink",{{opacity:{1 if state == "wink" else 0}}},{f(t)});')
    tl(f'tl.set("#fq-smile",{{opacity:{1 if state in ("smile", "happy") else 0}}},{f(t)}); tl.set("#fq-o",{{opacity:{1 if state == "o" else 0}}},{f(t)}); tl.set("#fq-grin",{{opacity:{1 if state in ("grin", "wink") else 0}}},{f(t)});')
def ripple(n, t, s=1.6):
    rx, ry = RIPR[n]
    tl(f'tl.fromTo("#rip{n}",{{opacity:.9}},{{opacity:0,duration:.9,ease:"power2.in",immediateRender:false}},{f(t)});')
    for suf, k in (("a", 1), ("b", .55)):
        tl(f'tl.fromTo("#rip{n}{suf}",{{attr:{{rx:{rx*k*.4:.0f},ry:{ry*k*.4:.0f}}}}},{{attr:{{rx:{rx*k*s/1.2:.0f},ry:{ry*k*s/1.2:.0f}}},duration:.9,ease:"power2.out",immediateRender:false}},{f(t)});')
def splash_fx(n, t):
    tl(f'tl.set("#spl{n}",{{opacity:1}},{f(t)}); tl.fromTo("#spl{n}i",{{y:45}},{{y:0,duration:.3,ease:"back.out(2)",immediateRender:false}},{f(t)});')
    tl(f'tl.to("#spl{n}",{{opacity:0,duration:.3,ease:"power2.in"}},{f(t+.4)});')
def leap(t, h=330, dx=70, d=.9, spin=True):
    tl(f'tl.fromTo("#fq",{{x:{-dx/2},y:{PEEK}}},{{x:{dx/2},duration:{d},ease:"none",immediateRender:false}},{f(t)});')
    tl(f'tl.to("#fq",{{y:{-h},duration:{d/2},ease:"power2.out"}},{f(t)}); tl.to("#fq",{{y:{HIDE},duration:{d/2},ease:"power2.in"}},{f(t+d/2)});')
    tl(f'tl.fromTo("#fq-rot",{{rotation:-40}},{{rotation:{50 if spin else 30},transformOrigin:"50% 50%",duration:{d},ease:"sine.inOut",immediateRender:false}},{f(t)}); tl.to("#fq-rot",{{rotation:0,transformOrigin:"50% 50%",duration:.06}},{f(t+d+.01)});')
    tl(f'tl.set("#fq",{{x:0}},{f(t+d+.02)});')
    ripple(0, t + .02); ripple(0, t + d - .05)
def tail_wag(t, n=4): tl(f'tl.fromTo("#fq-tail",{{rotation:-14}},{{rotation:14,svgOrigin:"-62 0",duration:.13,yoyo:true,repeat:{2*n-1},ease:"sine.inOut",immediateRender:false}},{f(t)}); tl.to("#fq-tail",{{rotation:0,svgOrigin:"-62 0",duration:.1}},{f(t+.26*n)});')
def k_mouths():
    for k, o in (("A", "0 -292"), ("B", "0 -288")):
        lipsync(lips["kids"], f"#kid{k} .kmouth", f"#kid{k} .ksmile", o, [0, .55, .85, 1.1], lag=0 if k == "A" else 3)
def lipsync(levels, mouth, rest, origin, scales, lag=0):
    Lv = list(levels)
    if lag: Lv = [0] * lag + Lv[:-lag]
    for i in range(1, len(Lv) - 1):
        if Lv[i] and not Lv[i-1] and not Lv[i+1]: Lv[i] = 0
    prev = 0
    for i, v in enumerate(Lv):
        t = round(i / lips["fps"], 3)
        if v == prev: continue
        if v == 0: tl(f'tl.set("{mouth}",{{opacity:0}},{t});tl.set("{rest}",{{opacity:1}},{t});')
        else: tl(f'tl.set("{mouth}",{{opacity:1,scaleY:{scales[v]},svgOrigin:"{origin}"}},{t});tl.set("{rest}",{{opacity:0}},{t});')
        prev = v

RIPR = {n: ((110, 22) if n < 4 else (70, 15)) for n in range(7)}
RIP = {0: (FX, FW + 4), 1: (300, 1220), 2: (560, 1290), 3: (870, 1160), 4: (BABY[0][0], BW + 4), 5: (BABY[1][0], BW + 4), 6: (BABY[2][0], BW + 4)}

def build():
    tl('tl.set(".word",{opacity:0,scale:.3},0); tl.set(".nb",{opacity:0},0); tl.set("#ptl",{opacity:0},0);')
    tl(f'tl.set("#fq",{{x:0,y:{HIDE}}},0); tl.set("#fq-rot",{{rotation:0,transformOrigin:"50% 50%"}},0); tl.set(".bb",{{y:{HIDE-20}}},0);')
    tl('tl.set("#g-trunk",{svgOrigin:"0 -352"},0); tl.set("#g-ear",{svgOrigin:"-90 -380"},0); tl.set("#g-ear2",{svgOrigin:"90 -380"},0);')
    tl('tl.set("#punch",{scale:1.12},0);')
    nb = int(DUR / BEAT)
    # idle life (finite repeats so the timeline stays seekable); body parts offset, never in unison
    tl(f'tl.to("#g-body",{{scaleY:.96,scaleX:1.02,svgOrigin:"0 0",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#g-head",{{y:8,rotation:2,svgOrigin:"0 -240",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.1);')
    tl(f'tl.to("#g-ear",{{rotation:-7,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.16);')
    tl(f'tl.to("#g-ear2",{{rotation:6,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.3);')
    tl(f'tl.to("#kA",{{y:-10,duration:{BEAT/2},yoyo:true,repeat:{nb*2-3},ease:"sine.inOut"}},0.2);')
    tl(f'tl.to("#kB",{{y:-9,duration:{BEAT/2},yoyo:true,repeat:{nb*2-3},ease:"sine.inOut"}},0.45);')
    tl(f'tl.to("#kA-head",{{rotation:4,svgOrigin:"0 -250",duration:{BEAT},yoyo:true,repeat:{nb-3},ease:"sine.inOut"}},0.3);')
    tl(f'tl.to("#kB-head",{{rotation:-4,svgOrigin:"0 -250",duration:{BEAT},yoyo:true,repeat:{nb-3},ease:"sine.inOut"}},0.55);')
    tl('tl.set("#kA-armL",{svgOrigin:"-62 -230"},0); tl.set("#kA-armR",{svgOrigin:"62 -230"},0); tl.set("#kB-armL",{svgOrigin:"-60 -232"},0); tl.set("#kB-armR",{svgOrigin:"60 -232"},0);')
    tl(f'tl.to("#mbob",{{y:-8,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.2);')
    for i in range(4):
        tl(f'tl.to("#lily{i}",{{y:{4 if i % 2 else -4},duration:{BEAT*2},yoyo:true,repeat:{int(nb/2)-1},ease:"sine.inOut"}},{f(.2*i)});')
    tl(f'tl.fromTo("#mist",{{x:-60}},{{x:60,duration:{DUR},ease:"none"}},0);')
    tl(f'tl.fromTo("#mist2",{{x:40}},{{x:-50,duration:{DUR},ease:"none"}},0);')
    for k in range(len(GL)):
        per = .7 + (k * 37 % 9) / 10; rep = int(DUR / per) - 1
        tl(f'tl.fromTo("#gl{k}",{{opacity:.2}},{{opacity:1,duration:{per/2:.2f},yoyo:true,repeat:{rep},ease:"sine.inOut",immediateRender:false}},{f((k*0.17) % 1.1)});')
    tl('tl.set("#gwrap .pup",{x:12,y:4},0); tl.set(".kpup",{x:10,y:2},0);')   # everyone looks at the fish spot (frame 1 == last frame)
    # ---------- HOOK: SPLASH! the Fish Queen leaps out
    ripple(0, 0.0, 1.3)
    splash_fx(0, T["splash"]); leap(T["splash"], 360, 80, .95)
    splash_fx(0, T["splash"] + .93)
    tl(f'tl.fromTo("#punch",{{scale:1.12}},{{scale:1.06,duration:.6,ease:"power2.out",immediateRender:false}},{f(T["splash"])});')
    ears(T["splash"] + .1, 2); look(14, T["splash"] + .1, -12); k_look(14, T["splash"] + .15, -10)
    look(14, T["splash"] + .55, 6); k_look(12, T["splash"] + .6, 4)
    happy(CUE["h1"] + .1, END("h1") + .1)
    card("wSplash", CUE["h1"] + .02, T["bow"] - .02, punch=False)
    # ---------- the queen pops up and bows; मछली / Fish
    fq_to(PEEK, T["bow"] - .2, .4); ripple(0, T["bow"] - .15)
    tl(f'tl.fromTo("#fq-rot",{{rotation:0}},{{rotation:22,transformOrigin:"50% 50%",duration:.25,yoyo:true,repeat:1,ease:"power2.inOut",immediateRender:false}},{f(T["bow"]+.3)});')
    tl(f'tl.fromTo("#fq-crown",{{scale:1}},{{scale:1.25,svgOrigin:"0 0",duration:.14,yoyo:true,repeat:1,immediateRender:false}},{f(T["bow"]+.35)});')
    tail_wag(T["bow"], 3)
    trunk(28, CUE["h2"] + .3); trunk(0, END("m0") - .1)
    k_arm("B", "R", -110, CUE["h2"] + .5, 1.2)
    card("wFish", CUE["h2"] + D["h2"] * .5, END("m0") + .1)
    mithu_talk(CUE["m0"], D["m0"]); m_wing(CUE["m0"])
    en_pulse("wFish", CUE["m0"] + .05); en_pulse("wFish", CUE["m0"] + D["m0"] * .5)
    fq_face("happy", CUE["m0"] + .1); fq_face("smile", END("m0"))
    # ---------- और ये सारा… पानी! — trunk sweeps, ripples ring L→R
    trunk(-34, CUE["c1"] + .2, .3); trunk(34, T["sweep"] - .1, .6, "sine.inOut"); trunk(0, END("c1") + .15)
    look(-10, T["sweep"] - .2, 6); look(12, T["sweep"] + .5, 6)
    for j, n in enumerate((1, 2, 3)): ripple(n, T["sweep"] + .25 * j, 1.8)
    fq_to(HIDE, T["sweep"] - .3, .35, "power2.in")
    card("wWater", T["sweep"], END("m1") + .1)
    mithu_talk(CUE["m1"], D["m1"]); m_wing(CUE["m1"])
    en_pulse("wWater", CUE["m1"] + .05); en_pulse("wWater", CUE["m1"] + D["m1"] * .5)
    # ---------- Verse 1 (Hindi): everybody sways on the beat
    vt0, vt1 = CUE["v1"], END("e4")
    nsw = int((vt1 - vt0) / BEAT)
    tl(f'tl.fromTo("#sway",{{rotation:-2.5}},{{rotation:2.5,svgOrigin:"0 0",duration:{BEAT},yoyo:true,repeat:{nsw},ease:"sine.inOut",immediateRender:false}},{f(vt0)}); tl.to("#sway",{{rotation:0,svgOrigin:"0 0",duration:.3}},{f(vt1+.1)});')
    for k, d in (("A", .25), ("B", .4)):
        tl(f'tl.fromTo("#k{k}sw",{{rotation:-3}},{{rotation:3,svgOrigin:"0 0",duration:{BEAT},yoyo:true,repeat:{nsw},ease:"sine.inOut",immediateRender:false}},{f(vt0+d)}); tl.to("#k{k}sw",{{rotation:0,svgOrigin:"0 0",duration:.3}},{f(vt1+.15)});')
    card("wQueen", CUE["v1"], END("v2") + .05)
    fq_to(PEEK, CUE["v1"] - .2, .35); ripple(0, CUE["v1"] - .1)
    tl(f'tl.fromTo("#fq-crown",{{scale:1}},{{scale:1.25,svgOrigin:"0 0",duration:.14,yoyo:true,repeat:1,immediateRender:false}},{f(CUE["v1"]+.4)});')
    tail_wag(CUE["v1"], 4)
    # v2: the fish swims a little loop (dip + come back) while the kids sing
    fq_to(HIDE, CUE["v2"] + .1, .3, "power2.in"); fq_to(PEEK, CUE["v2"] + .9, .35)
    tl(f'tl.fromTo("#fq",{{x:0}},{{x:-40,duration:.5,yoyo:true,repeat:1,ease:"sine.inOut",immediateRender:false}},{f(CUE["v2"]+.4)});')
    ripple(0, CUE["v2"] + .9)
    # v3: हाथ लगाओ… trunk reaches (stops above the rail, body upright) → the fish goes shy, "bloop", bubbles → oops, trunk back
    card("wShy", T["duck"] - .45, END("v3") + .3, punch=False)
    trunk(40, T["reach"], .55, "power2.out"); look(16, T["reach"], 4)
    fq_face("o", T["duck"] - .15)
    fq_to(HIDE, T["duck"], .3, "power2.in"); ripple(0, T["duck"] + .2)
    tl(f'tl.set("#bubs",{{opacity:1}},{f(T["duck"]+.15)}); tl.fromTo("#bubs .bub",{{y:0,opacity:.9}},{{y:-70,opacity:0,duration:.9,stagger:.12,ease:"power1.out",immediateRender:false}},{f(T["duck"]+.15)}); tl.set("#bubs",{{opacity:0}},{f(T["duck"]+1.5)});')
    trunk(0, T["duck"] + .25, .4, "power2.inOut")
    tl(f'tl.to("#g-ear",{{rotation:12,duration:.25}},{f(T["duck"]+.25)}); tl.to("#g-ear2",{{rotation:-11,duration:.25}},{f(T["duck"]+.32)});')
    tl(f'tl.to("#g-ear",{{rotation:0,duration:.3}},{f(END("v3")+.2)}); tl.to("#g-ear2",{{rotation:0,duration:.3}},{f(END("v3")+.26)});')
    look(4, T["duck"] + .3, 18); k_look(6, T["duck"] + .3, 10)
    # v4: दूर से देखो — kids wave from behind the rail, the fish peeks and SMILES
    card("wFar", CUE["v4"], END("v4") + .1, punch=False)
    k_wave("A", "R", CUE["v4"] + .05, 3); k_wave("B", "R", CUE["v4"] + .2, 3); trunk(0, CUE["v4"] + 1.2, .25, "power2.inOut")
    tl(f'tl.fromTo("#g-trunk",{{rotation:22}},{{rotation:-30,svgOrigin:"0 -352",duration:.22,yoyo:true,repeat:3,immediateRender:false,ease:"sine.inOut"}},{f(CUE["v4"]+.3)});')
    fq_face("smile", T["smile"] - .5); fq_to(PEEK - 45, T["smile"] - .45, .4); fq_to(PEEK, T["smile"] + 1.4, .3, "sine.inOut"); ripple(0, T["smile"] - .4)
    fq_face("grin", T["smile"]); fq_face("smile", T["smile"] + 1.0)
    look(14, T["smile"] - .3, 4); k_look(14, T["smile"] - .3, 2); happy(T["smile"] + .1, END("v4") + .2)
    # ---------- Verse 2 (English, kids on screen)
    card("wLittle", CUE["e1"], END("e1") + .05)
    leap(CUE["e1"] + .4, 200, 50, .75, spin=False); splash_fx(1, CUE["e1"] + .4); splash_fx(1, CUE["e1"] + 1.12)
    fq_to(PEEK, CUE["e1"] + 1.4, .35)
    card("wWater2", CUE["e2"], END("e2") + .05, punch=False)
    for j, n in enumerate((1, 2, 3)): ripple(n, CUE["e2"] + .3 + .3 * j, 1.6)
    tl(f'tl.fromTo(".gl",{{opacity:.3}},{{opacity:1,duration:.2,yoyo:true,repeat:1,stagger:.03,immediateRender:false}},{f(CUE["e2"]+.4)});')
    tail_wag(CUE["e2"] + .2, 4)
    # e3: Touch her? — kids "oh!" hands up, the fish ducks shyly, then back
    for k, d in (("A", 0), ("B", .08)):
        k_arm(k, "L", 120, CUE["e3"] + .4 + d, .9); k_arm(k, "R", -120, CUE["e3"] + .46 + d, .85)
    fq_face("o", CUE["e3"] + .7); fq_to(HIDE, CUE["e3"] + .8, .25, "power2.in"); ripple(0, CUE["e3"] + 1.0)
    fq_face("smile", CUE["e3"] + 1.6); fq_to(PEEK, CUE["e3"] + 1.7, .35); ripple(0, CUE["e3"] + 1.75)
    # e4: Wave hello — everybody waves, the fish happy-eyed
    card("wWave", CUE["e4"], END("e4") + .1, punch=False)
    k_wave("A", "R", CUE["e4"] + .1, 4); k_wave("B", "R", CUE["e4"] + .25, 4); trunk(0, CUE["e4"] + 1.55, .25, "power2.inOut")
    tl(f'tl.fromTo("#g-trunk",{{rotation:22}},{{rotation:-30,svgOrigin:"0 -352",duration:.22,yoyo:true,repeat:5,immediateRender:false,ease:"sine.inOut"}},{f(CUE["e4"]+.2)});')
    fq_face("happy", CUE["e4"] + .9); fq_face("smile", END("e4") + .1); tail_wag(CUE["e4"] + .8, 5); happy(CUE["e4"] + 1.0, END("e4"))
    for tt in (CUE["e1"], CUE["e3"]):
        tl(f'tl.fromTo("#punch",{{scale:1.06}},{{scale:1.085,duration:.12,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(tt)});')
    # ---------- Twist: नमस्ते, मछली रानी! → wink → छपाक! छपाक! double leap → lotus petal → Mithu's hat
    card("wHello", CUE["t1"] + .1, END("t1") + .1)
    tl(f'tl.fromTo("#g-trunk",{{rotation:20}},{{rotation:-28,svgOrigin:"0 -352",duration:.24,yoyo:true,repeat:5,immediateRender:false,ease:"sine.inOut"}},{f(CUE["t1"]+.2)});')
    golu_arm("R", -50, CUE["t1"] + .3, 1.2); trunk(0, CUE["t1"] + 1.66, .25, "power2.inOut")
    fq_face("wink", END("t1") - .7); fq_face("smile", END("t1") + .05)
    card("wSplash2", CUE["t2"] - .05, T["fall"] + .05, punch=True)
    for n, tt in ((2, T["leap1"]), (3, T["leap2"])):
        if n == 3: tl(f'tl.set("#fq",{{y:{PEEK}}},{f(tt-.02)});')
        leap(tt, 300 if n == 2 else 400, 60, .72 if n == 2 else .85); splash_fx(n, tt); splash_fx(n, tt + (.7 if n == 2 else .83))
    fq_face("happy", T["leap1"]); fq_face("smile", T["leap2"] + 1.0)
    happy(T["leap1"] + .1, T["leap2"] + .7); k_look(12, T["leap1"], -10); look(12, T["leap1"], -12)
    # lotus petal: flips up from the 2nd splash, lazy zig-zag to Mithu's head
    p0 = (FX - 30, FW - 120); t0 = T["fall"]; d = T["hat"] - t0
    tl(f'tl.set("#ptl",{{opacity:1,x:{p0[0]},y:{p0[1]},rotation:0,scale:1.3}},{f(t0)});')
    tl(f'tl.to("#ptl",{{x:520,y:780,rotation:200,scale:1.9,duration:{d*.55},ease:"power2.out"}},{f(t0)});')
    tl(f'tl.to("#ptl",{{x:{HAT_W[0]},y:{HAT_W[1]},rotation:348,scale:1.4,duration:{d*.45},ease:"sine.in"}},{f(t0+d*.55)}); tl.set("#ptl",{{opacity:0}},{f(T["hat"])});')
    tl(f'tl.set("#m-hat",{{opacity:1}},{f(T["hat"])}); tl.fromTo("#m-hat",{{y:-40}},{{y:0,duration:.3,ease:"back.out(3)",immediateRender:false}},{f(T["hat"])});')
    look(-16, t0 + .5, -12); k_look(-4, t0 + .6, -14)
    mithu_talk(CUE["m2"], D["m2"]); m_wing(CUE["m2"], 4)
    card("wHat", CUE["m2"], END("m2") + .1, punch=False)
    fq_to(PEEK, CUE["m2"] + .2, .35); ripple(0, CUE["m2"] + .25)
    # ---------- Lesson: इसे पानी में रहने दो! / Let her stay in the water!
    card("wStay", CUE["r1"], END("r2") + .05)
    look(12, CUE["r1"], 4); k_look(12, CUE["r1"], 2); happy(CUE["r1"] + .3, END("r1") + .2)
    trunk(14, CUE["r1"] + .2, .4, "sine.inOut"); trunk(0, END("r1"))
    for k, d in (("A", 0), ("B", .1)):
        tl(f'tl.fromTo("#k{k}-head",{{y:0}},{{y:10,duration:.16,yoyo:true,repeat:3,ease:"sine.inOut",immediateRender:false}},{f(CUE["r2"]+.2+d)});')
    tl(f'tl.fromTo("#fq-rot",{{rotation:0}},{{rotation:360,transformOrigin:"50% 50%",duration:.7,ease:"power2.inOut",immediateRender:false}},{f(CUE["r2"]+.3)}); tl.set("#fq-rot",{{rotation:0,transformOrigin:"50% 50%"}},{f(CUE["r2"]+1.02)});')
    ripple(0, CUE["r2"] + .4); fq_face("happy", CUE["r2"] + .3); fq_face("smile", END("r2") + .2)
    # ---------- Count: 3 baby fish pop up
    card("wCount", CUE["d1"], END("d2"), punch=False)
    c = [CUE["d1"] + D["d1"] * k for k in (.03, .3, .58)]
    for n, tt in enumerate(c):
        tl(f'tl.to("#bb{n}",{{y:-24,duration:.35,ease:"back.out(2.4)"}},{f(tt-.05)});'); ripple(4 + n, tt)
        nb_in(f"nb{n+1}", tt); look(-10 + 10 * n, tt, -10)
    for n in range(3):
        tl(f'tl.to("#bb{n}",{{y:-32,duration:.25,yoyo:true,repeat:{int((END("d2")-c[2])/.5)},ease:"sine.inOut"}},{f(c[2]+.4+.12*n)});')
    for k, n in enumerate((1, 2, 3)):
        nb_flash(f"nb{n}", CUE["d2"] + D["d2"] * (.05 + .25 * k))
    # ---------- Bye + loop
    card("wBye", CUE["g1"], DUR - .55, punch=False)
    for n in (1, 2, 3): nb_out(f"nb{n}", CUE["g1"] + .05 * n)
    look(0, CUE["g1"], 4); k_look(0, CUE["g1"], 2)
    tl(f'tl.fromTo("#g-trunk",{{rotation:22}},{{rotation:-30,svgOrigin:"0 -352",duration:.22,yoyo:true,repeat:5,immediateRender:false,ease:"sine.inOut"}},{f(CUE["g1"])});')
    k_wave("A", "R", CUE["g1"] + .1, 3); k_wave("B", "R", CUE["g1"] + .22, 3); trunk(0, CUE["g1"] + 1.35, .25, "power2.inOut")
    mithu_talk(CUE["g2"], D["g2"]); m_wing(CUE["g2"], 4)
    for n in range(3):
        tl(f'tl.to("#bb{n}",{{y:{HIDE},duration:.3,ease:"power2.in"}},{f(T["exit"]+.3+.35*n)});'); ripple(4 + n, T["exit"] + .5 + .35 * n)
    fq_face("wink", T["exit"] + .6); fq_face("smile", T["exit"] + 1.3)
    fq_to(HIDE, T["exit"] + 1.4, .35, "power2.in"); ripple(0, T["exit"] + 1.6)
    tl(f'tl.to("#m-hat",{{opacity:0,y:-30,duration:.3}},{f(DUR-.9)});')
    look(12, DUR - 1.0, 4); k_look(10, DUR - 1.0, 2)
    tl(f'tl.set("#gwrap .pup",{{x:12,y:4}},{f(DUR-.3)}); tl.set(".kpup",{{x:10,y:2}},{f(DUR-.3)}); tl.set("#g-trunk",{{rotation:0}},{f(DUR-.3)});')
    ripple(0, DUR - .55, 1.1)
    tl(f'tl.to("#punch",{{scale:1.12,duration:.5,ease:"power2.in"}},{f(DUR-.5)});')
    # chorus lines: Mithu bobs along
    for lid in ("v2", "v4", "e1", "e2", "e3", "e4", "r2", "d2"):
        tl(f'tl.to("#m-all",{{y:-14,duration:.25,yoyo:true,repeat:{max(1, int(D[lid]/.5))*2-1},ease:"sine.inOut"}},{f(CUE[lid])});')
    # blinks (offset Golu / kids / fish)
    t = 1.9
    while t < DUR - 1.2:
        tl(f'tl.to("#gwrap .pup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t)});')
        tl(f'tl.to("#kidA .kpup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t+1.1)});')
        tl(f'tl.to("#kidB .kpup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t+1.9)});')
        t += 3.3
    lipsync(lips["golu"], "#g-mouth", "#g-smile", "-62 -314", [0, .5, .8, 1.1])
    k_mouths()

# sun glints on the water (fixed seeded positions in a band under the sun)
GL = [(SUN[0] - 260 + (i * 97) % 380, 1110 + (i * 53) % 150) for i in range(9)]
def glints():
    return "".join(f'<path id="gl{k}" class="gl" d="M{x},{y-10} Q{x},{y} {x+16},{y} Q{x},{y} {x},{y+10} Q{x},{y} {x-16},{y} Q{x},{y} {x},{y-10}Z" fill="#fffbe0" opacity=".6"/>' for k, (x, y) in enumerate(GL))

def reeds(x0, n, h, flip=1):
    s = ""
    for i in range(n):
        x = x0 + flip * i * 18; hh = h - (i * 23) % 40
        s += f'<path d="M{x},1100 q{flip*6},{-hh/2} {flip*(4 + i % 3 * 5)},{-hh}" stroke="#8fbf4a" stroke-width="7" fill="none" stroke-linecap="round"/>'
        if i % 2 == 0: s += f'<ellipse cx="{x + flip*(4 + i % 3 * 5)}" cy="{1100-hh+14}" rx="7" ry="20" fill="#9a6a3a"/>'
    return s

def html():
    build()
    fish = (f'<g clip-path="url(#clipFQ)"><g transform="translate({FX},{FW})"><g id="fq"><g id="fq-rot"><g id="fq-sq">'
            f'<g transform="scale({FS})">{P.fish_queen()}</g></g></g></g></g></g>')
    babies = "".join(f'<g clip-path="url(#clipBB)"><g transform="translate({x},{BW})"><g id="bb{n}" class="bb"><g transform="scale(1.3)">{P.baby(c)}</g></g></g></g>' for n, (x, _, c) in enumerate(BABY))
    rips = "".join(P.ripple(f"rip{n}", x, y, *RIPR[n]) for n, (x, y) in RIP.items())
    spl = "".join(P.splash(f"spl{n}", FX, FW + 6, .9 if n != 1 else .7) for n in range(4))
    kids = KIDS.replace('<g id="kA">', '<g id="kAsw"><g id="kA">').replace('<g id="kB">', '<g id="kBsw"><g id="kB">').replace('</g></g>\n<g id="kidB"', '</g></g></g>\n<g id="kidB"')
    kids = kids[:kids.rstrip().rindex('</g></g>')] + '</g></g></g>'
    assert kids.count('<g') == kids.count('</g>'), (kids.count('<g'), kids.count('</g>'))
    mithu = f'<g filter="url(#f3d)"><g transform="translate({MI[0]},{MI[1]}) scale({MS})"><g id="mbob">{MITHU}</g></g></g>'
    svg = f'''<svg id="world" viewBox="0 0 1080 1920" width="1080" height="1920" xmlns="http://www.w3.org/2000/svg">
<defs>{defs}<clipPath id="clipFQ"><rect x="0" y="-400" width="1080" height="{FW+400}"/></clipPath><clipPath id="clipBB"><rect x="0" y="-400" width="1080" height="{BW+400}"/></clipPath>
<filter id="fblurH" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="4"/></filter><filter id="fblurM" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="14"/></filter></defs>
<rect y="-200" width="1080" height="2320" fill="url(#gSkyP)"/>
<g transform="translate(0,-70)">
<g opacity=".85"><ellipse cx="300" cy="240" rx="120" ry="40" fill="#fff"/><ellipse cx="360" cy="215" rx="70" ry="38" fill="#fff"/><ellipse cx="640" cy="330" rx="110" ry="34" fill="#fff" opacity=".8"/></g>
{P.sun(*SUN)}
<g filter="url(#fblurH)"><ellipse cx="820" cy="1040" rx="520" ry="120" fill="url(#gHillP2)"/><ellipse cx="200" cy="1060" rx="560" ry="140" fill="url(#gHillP1)"/></g>
<rect x="0" y="1060" width="1080" height="60" fill="url(#gBank)"/>
<g opacity=".95">{reeds(380, 6, 90)}{reeds(1070, 7, 110, -1)}</g>
<rect x="0" y="1095" width="1080" height="470" fill="url(#gWater)"/>
<path d="M0,1097 Q270,1090 540,1098 T1080,1096" stroke="#d9f6ff" stroke-width="6" fill="none" opacity=".7"/>
<g id="mist" filter="url(#fblurM)" opacity=".75"><ellipse cx="300" cy="1085" rx="420" ry="34" fill="#fff"/><ellipse cx="820" cy="1100" rx="360" ry="28" fill="#fff"/></g>
{glints()}
<g opacity=".5">{"".join(f'<path d="M{x},{y} q30,-8 60,0" stroke="#e6fbff" stroke-width="4" fill="none"/>' for x, y in [(80, 1180), (420, 1150), (240, 1300), (600, 1240), (980, 1290), (720, 1400), (130, 1420)])}</g>
{P.peepal(60, 1100)}
{P.lily(150, 1260, .8, True, 0)}{P.lily(470, 1225, .62, False, 1)}{P.lily(1000, 1150, .55, False, 2)}{P.lily(420, 1420, .9, True, 3)}
{babies}
{rips}
{fish}
{spl}
{P.bubbles("bubs", FX + 30, FW - 10)}
{mithu}
<rect x="0" y="1548" width="1080" height="520" fill="url(#gStone)"/>
<rect x="0" y="1548" width="1080" height="14" fill="#c9b293" opacity=".7"/>
<path d="M0,1650 H1080 M0,1790 H1080" stroke="#c7af90" stroke-width="6" opacity=".7"/>
<path d="M180,1562 V1650 M520,1562 V1650 M860,1562 V1650 M90,1650 V1790 M400,1650 V1790 M720,1650 V1790 M1000,1650 V1790" stroke="#cdb797" stroke-width="4" opacity=".6"/>
{P.railing(1450, 1548)}
<ellipse cx="{GX}" cy="{GY+8}" rx="150" ry="22" fill="#6a5a48" opacity=".25"/>
{kids}
<g id="pgolu" transform="translate({GX},{GY}) scale({GS})"><g id="rgolu"><g id="sway"><g id="gwrap" filter="url(#f3d)">{GOLU}</g></g></g></g>
{P.petal("ptl", 1.0)}
</g>
</svg>'''
    css = """
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-latin-800-normal.woff2) format("woff2");font-weight:800}
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-devanagari-800-normal.woff2) format("woff2");font-weight:800;unicode-range:U+0900-097F,U+1CD0-1CF9,U+200C-200D,U+20A8,U+20B9,U+25CC,U+A830-A839,U+A8E0-A8FF}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#9fd3f2}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Baloo2,sans-serif}
#cam{position:absolute;inset:0}
#punch{position:absolute;inset:0;transform-origin:50% 60%}
#world{position:absolute;inset:0}
#ovl{position:absolute;inset:0}
.word{position:absolute;left:60px;width:860px;top:400px;text-align:center;line-height:1.08;white-space:nowrap}
.word .hi{font-size:124px;font-weight:800;-webkit-text-stroke:16px #fff;paint-order:stroke fill;text-shadow:0 10px 0 rgba(10,40,70,.3)}
.word .en{font-size:80px;font-weight:800;-webkit-text-stroke:14px #fff;paint-order:stroke fill;margin-top:4px;text-shadow:0 8px 0 rgba(10,40,70,.3)}
.word,.nb{opacity:0}
.nb{position:absolute;width:140px;text-align:center;transform-origin:50% 0%}
.nb .nbn{width:80px;height:80px;margin:0 auto;border-radius:50%;color:#fff;font-size:52px;line-height:1;display:flex;align-items:center;justify-content:center;padding-top:7px;font-weight:800;border:6px solid #fff;box-shadow:0 6px 0 rgba(0,30,60,.25)}
.nb .nbw{display:inline-block;margin-top:4px;padding:2px 12px;border-radius:30px;background:rgba(255,255,255,.95);font-size:25px;font-weight:800;white-space:nowrap}
.badge{position:absolute;top:296px;left:60px;padding:12px 26px;border-radius:40px;background:rgba(255,255,255,.94);color:#0277bd;font-size:38px;font-weight:800;box-shadow:0 6px 0 rgba(10,40,70,.25)}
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
