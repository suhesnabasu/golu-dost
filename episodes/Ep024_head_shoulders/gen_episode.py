"""Golu & Dost Ep 24 — गोलू की कविता #6: सिर, कंधे, घुटने, पंजे | Head, Shoulders, Knees and Toes (soft-3D glossy).
NEW set: the आंगनवाड़ी (school) COURTYARD on a sunny winter morning — exercise time. Golu (Ep20 winter clothes), Pari, Chintu,
Mithu on the neem branch. Hook: Golu tries to touch his toes and flops (धम!). Hindi verse (our words) → English verse
(traditional 1912 text) → twist: "मेरी नाक… इतनी लम्बी!" trunk-nose stretch + trumpet blows a paper boat onto Mithu (hat #17)
→ "और तेज़! Faster!" round at 1.35× → "नाक छुओ / Touch your nose" → loop to the toe-touch.
usage: python3 gen_episode.py <project dir>   (needs timing.json, golu_rig_ep20.py, mithu_src.txt next to this file and <proj>/assets/lips.json)"""
import json, math, sys, os, random
PROJ = sys.argv[1]; BEAT = 0.5
HERE = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(f"{HERE}/timing.json")); DUR = T["DUR"]; D = T["D"]; W = T["W"]
CUE = dict((k, v) for k, v in T["CUES"])
lips = json.load(open(f"{PROJ}/assets/lips.json"))
END = lambda lid: CUE[lid] + D[lid]
def f(v): return f"{v:.3f}"

# ---- Golu v2 + Ep20 winter clothes (cap, sweater, sleeves, yellow mittens) — scarf on top
exec(open(f"{HERE}/golu_rig_ep20.py").read())
for k in ('id="g-cap" opacity="0"', 'id="g-sweat" opacity="0"'):
    assert k in GOLU; GOLU = GOLU.replace(k, k.replace(' opacity="0"', ''))
GOLU = GOLU.replace('class="sleeve" opacity="0"', 'class="sleeve"').replace('class="gmit" opacity="0"', 'class="gmit"')
F3D = tsrc[tsrc.index('<filter id="f3d"'):tsrc.index('</filter>') + len('</filter>')]
KIDS = ns["KIDS"]
ka, kb = KIDS[KIDS.index('<g id="kidA"'):KIDS.index('<g id="kidB"')], KIDS[KIDS.index('<g id="kidB"'):]
ka = ka.replace(' transform="translate(150,1880) scale(.78)"', '')
kb = kb.replace(' transform="translate(930,1880) scale(.78)"', '')
MITHU = open(f"{HERE}/mithu_src.txt").read()

def lg(id_, stops, x2=0, y2=1):
    return f'<linearGradient id="{id_}" x1="0" y1="0" x2="{x2}" y2="{y2}">' + "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops) + '</linearGradient>'
defs = ns["defs"] + F3D + "".join([
    rg("gMBody", [(0, "#b8ff8a"), (.5, "#4fd65a"), (1, "#1f9c3a")], "38%", "30%", "75%"),
    rg("gMHead", [(0, "#c9ff9c"), (.55, "#5ade62"), (1, "#25a540")], "38%", "30%", "75%"),
    rg("gMWing", [(0, "#5fe36a"), (1, "#178a33")], "40%", "30%", "80%"),
    rg("gBeak", [(0, "#ffb08a"), (.5, "#ff5a3c"), (1, "#d02a1a")], "35%", "30%", "75%"),
    rg("gCap", [(0, "#ffb3cc"), (.5, "#ff6f9f"), (1, "#d9406f")], "36%", "28%", "80%"),
    rg("gPom", [(0, "#ffffff"), (.6, "#ffe6ef"), (1, "#f4b6cb")], "38%", "30%", "75%"),
    rg("gSwt", [(0, "#9be8a8"), (.5, "#45b866"), (1, "#25864a")], "36%", "28%", "80%"),
    rg("gMitY", [(0, "#fff1a8"), (.5, "#ffc93c"), (1, "#e59a10")], "36%", "28%", "78%"),
    rg("gSock", [(0, "#ff8a8a"), (.5, "#e94b4b"), (1, "#b82c2c")], "36%", "28%", "80%"),
    rg("gCuff", [(0, "#fffaf2"), (1, "#f3e2c8")], "40%", "30%", "80%"),
    rg("gSunG", [(0, "#fffbe6"), (.5, "#ffe08a"), (1, "#ffb84a")], "40%", "38%", "65%"),
    rg("gHalo", [(0, "#fff3c4"), (.45, "#ffe9a088"), (1, "#ffe9a000")], "50%", "50%", "50%"),
    rg("gCanopy", [(0, "#a8ef7a"), (.55, "#58c24a"), (1, "#2f8f3a")], "38%", "30%", "75%"),
    rg("gBell", [(0, "#fff1a8"), (.5, "#ffc93c"), (1, "#c98a10")], "36%", "28%", "78%"),
    rg("gSunPatch", [(0, "#fff7d6aa"), (1, "#fff7d600")], "50%", "50%", "50%"),
    lg("gSky", [(0, "#8fd3ff"), (.7, "#cfeeff"), (1, "#eef9ff")]),
    lg("gSchool", [(0, "#fff4dc"), (1, "#f7deb2")]),
    lg("gRoofS", [(0, "#ef8a62"), (1, "#c45a3c")]),
    lg("gYard", [(0, "#f4dcac"), (1, "#e2b97c")]),
    lg("gTrunkT", [(0, "#a8724a"), (1, "#7a4a2a")], 1, 0),
    lg("gShutter", [(0, "#5fc3ff"), (1, "#2f8cff")]),
    lg("gBoard", [(0, "#3fbf7a"), (1, "#228a52")]),
    lg("gBrick", [(0, "#e2805a"), (1, "#c25a3a")]),
    lg("gPaper", [(0, "#fffbe8"), (1, "#f3e6b8")]),
])

# ---- layout (screen coords; no world shift)
GX, GY, GS = 540, 1702, .8
KS = .62
PARI, CHINTU = (168, 1712), (902, 1716)
MI = (268, 1062); MS = .7                        # Mithu on the neem branch, facing right
BOAT = (835, 1212)                               # Chintu's paper boat on the right window sill
M_CROWN = (MI[0] + 14 * MS, MI[1] - 262 * MS)
def gp(x, y): return (GX + GS * x, GY + GS * y)

COL = {"head": "#e0282e", "shoulders": "#b85c00", "knees": "#1e64d0", "toes": "#16853a",
       "eyes": "#8e24aa", "ears": "#d84a00", "mouth": "#c2185b", "nose": "#00788a"}
HI = {"head": "सिर", "shoulders": "कंधे", "knees": "घुटने", "toes": "पंजे", "eyes": "आँखें", "ears": "कान", "mouth": "मुँह", "nose": "नाक"}
EN = {"head": "Head", "shoulders": "Shoulders", "knees": "Knees", "toes": "Toes", "eyes": "Eyes", "ears": "Ears", "mouth": "Mouth", "nose": "Nose"}
# glow rings in Golu-local coords: list of (cx, cy, r)
RING = {"head": [(0, -548, 150)], "shoulders": [(-150, -226, 62), (150, -226, 62)], "knees": [(-62, -64, 50), (62, -64, 50)],
        "toes": [(-60, -8, 52), (60, -8, 52)], "eyes": [(-58, -398, 56), (58, -398, 56)], "ears": [(-236, -392, 86), (236, -392, 86)],
        "mouth": [(-62, -304, 44)], "nose": [(40, -316, 66)]}
KAR = {"qA": ["head", "shoulders", "knees", "toes"], "qB": ["knees", "toes"], "qC": ["eyes", "ears", "mouth", "nose"]}
LINEKAR = {"v1": "qA", "v2": "qB", "v3": "qA", "v4": "qB", "v5": "qC", "v6": "qA",
           "e1": "qA", "e2": "qB", "e3": "qA", "e4": "qB", "e5": "qC", "e6": "qA", "e7": "qB",
           "x1": "qA", "x2": "qA", "x3": "qC", "x4": "qC"}

WORDS = [
    ("wTouch", "पंजे छुओ", "Touch your toes", "#22b84a", "#1565c0"),
    ("wDham", "धम!", "Bump!", "#e65100", "#1565c0"),
    ("wSing", "चलो, गाएँ!", "Let's sing!", "#6a1fc2", "#1565c0"),
    ("wNose", "नाक", "Nose", "#00a5b8", "#1565c0"),
    ("wHat", "मेरी टोपी!", "My hat!", "#2e7d32", "#1565c0"),
    ("wFast", "और तेज़!", "Faster!", "#d81b60", "#1565c0"),
    ("wTouchN", "नाक छुओ", "Touch your nose", "#00a5b8", "#1565c0"),
    ("wBye", "शाबाश! कल फिर मिलेंगे!", "Well done! See you tomorrow!", "#6a1fc2", "#1565c0"),
]
def overlays():
    w = '<div class="badge">गोलू की कविता #6 · Golu\'s Rhymes</div>'
    for i, hi, en, hc, ec in WORDS:
        w += f'<div class="word" id="{i}"><div class="hi" style="color:{hc}">{hi}</div><div class="en" style="color:{ec}">{en}</div></div>'
    for k, parts in KAR.items():
        hi = '<span class="sep">·</span>'.join(f'<span class="kw" id="{k}h{j}" style="color:{COL[p]}">{HI[p]}<i class="ul" id="{k}u{j}" style="background:{COL[p]}"></i></span>' for j, p in enumerate(parts))
        en = '<span class="sep">·</span>'.join(f'<span class="kw" id="{k}e{j}" style="color:{COL[p]}">{EN[p]}</span>' for j, p in enumerate(parts))
        w += f'<div class="word kar" id="{k}"><div class="hi">{hi}</div><div class="en">{en}</div></div>'
    return w

J = []
def tl(s): J.append(s)
def word_in(i, t, punch=True):
    tl(f'tl.fromTo("#{i}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.3,ease:"back.out(1.5)",immediateRender:false}},{f(t)});')
    if punch: tl(f'tl.fromTo("#punch",{{scale:1}},{{scale:1.035,duration:.14,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def word_out(i, t): tl(f'tl.to("#{i}",{{opacity:0,scale:.6,duration:.16,ease:"power2.in"}},{f(t)});')
def card(i, t0, t1, punch=True): word_in(i, t0, punch); word_out(i, t1 - .16)
def happy(t0, t1):
    tl(f'tl.set("#g-eyes",{{opacity:0}},{f(t0)}); tl.set("#g-happy",{{opacity:1}},{f(t0)}); tl.set("#g-eyes",{{opacity:1}},{f(t1)}); tl.set("#g-happy",{{opacity:0}},{f(t1)});')
def look(x, t, y=0): tl(f'tl.to("#gwrap .pup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def mlook(x, t, y=0): tl(f'tl.to(".mpup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def trunk(rot, t, d=.25, ease="back.out(2)"): tl(f'tl.to("#g-trunk",{{rotation:{rot},svgOrigin:"0 -352",duration:{d},ease:"{ease}",overwrite:"auto"}},{f(t)});')
def garm(side, rot, t, d=.22, ease="back.out(2)"):
    sel, o = ("#g-armR", "128 -226") if side == "R" else ("#g-armL", "-128 -226")
    tl(f'tl.to("{sel}",{{rotation:{rot},svgOrigin:"{o}",duration:{d},ease:"{ease}",overwrite:"auto"}},{f(t)});')
def mithu_talk(t, dur):
    n = max(1, int(round(dur / 0.5)))
    tl(f'tl.to("#m-head",{{rotation:-10,svgOrigin:"18 -140",duration:.25,yoyo:true,repeat:{2*n-1},ease:"sine.inOut"}},{f(t)});')
    tl(f'tl.to("#m-jaw",{{y:8,duration:.125,yoyo:true,repeat:{4*n-1}}},{f(t)});')
    tl(f'tl.to("#m-all",{{y:-22,duration:.25,yoyo:true,repeat:{2*n-1},ease:"power2.out"}},{f(t)});')
def kids_talk(t, dur):
    for k, d in (("A", 0), ("B", .1)):
        n = int(dur / .11)
        tl(f'tl.set("#kid{k} .ksmile",{{opacity:0}},{f(t+d)});')
        for j in range(n):
            big = j % 2 == 0
            tl(f'tl.set("#kid{k} .kmouth",{{opacity:{1 if big else 0}}},{f(t+d+j*.11)}); tl.set("#kid{k} .ksmall",{{opacity:{0 if big else 1}}},{f(t+d+j*.11)});')
        tl(f'tl.set("#kid{k} .kmouth",{{opacity:0}},{f(t+d+n*.11)}); tl.set("#kid{k} .ksmall",{{opacity:0}},{f(t+d+n*.11)}); tl.set("#kid{k} .ksmile",{{opacity:1}},{f(t+d+n*.11)});')
def cam(t, s, px, py, d=.5, ease="power2.inOut"):
    tl(f'tl.to("#cam",{{scale:{s},x:{px*(1-s):.1f},y:{py*(1-s):.1f},duration:{d},ease:"{ease}"}},{f(t)});')
def ears(t, a, d=.25):
    tl(f'tl.to("#g-ear",{{rotation:{-a},duration:{d},ease:"power2.out"}},{f(t)}); tl.to("#g-ear2",{{rotation:{a},duration:{d+.04},ease:"power2.out"}},{f(t+.05)});')
def tfr(x, y, r=0, s=1.0): return f"translate({x:.1f},{y:.1f}) rotate({r:.1f}) scale({s:.3f})"

# ---- POSE RIG: every body-part word = one pose for Golu + both kids (offset in time: Golu leads, Pari +.05, Chintu +.1)
# Golu: arms (L positive raises, R negative raises), squash wrapper #gsq (feet stay planted), head dip #g-head y, trunk.
GP = {"rest": (0, 0, 1.0, 0, -30), "head": (100, -100, 1.0, 0, -42), "shoulders": (62, -62, 1.04, 0, -30),
      "knees": (-18, 18, .9, 10, -14), "toes": (-30, 30, .8, 30, 12), "eyes": (108, -108, 1.0, 0, -30),
      "ears": (96, -96, 1.0, 0, -30), "mouth": (84, -84, 1.0, 0, -30), "nose": (70, -70, 1.0, 0, -58)}
# kids: arm angle (L positive raises, R mirrored), body squash scaleY, head dip
KP = {"rest": (0, 1.0, 0), "head": (122, 1.0, 0), "shoulders": (62, 1.0, 6), "knees": (-22, .9, 6), "toes": (-34, .84, 14),
      "eyes": (104, 1.0, 0), "ears": (112, 1.0, 0), "mouth": (92, 1.0, 0), "nose": (98, 1.0, 0)}
def pose(p, t, d=.2):
    aL, aR, sq, dip, tr = GP[p]
    garm("L", aL, t, d); garm("R", aR, t + .03, d)
    tl(f'tl.to("#gsq",{{scaleY:{sq},scaleX:{2-sq:.3f},svgOrigin:"0 0",duration:{d},ease:"back.out(1.6)",overwrite:"auto"}},{f(t)});')
    tl(f'tl.to("#gdip",{{y:{dip},duration:{d},ease:"power2.out",overwrite:"auto"}},{f(t+.02)});')
    trunk(tr, t + .04, d)
    if p == "ears": tl(f'tl.fromTo("#g-ear",{{rotation:0}},{{rotation:-20,duration:.12,yoyo:true,repeat:1,immediateRender:false}},{f(t+.05)}); tl.fromTo("#g-ear2",{{rotation:0}},{{rotation:20,duration:.12,yoyo:true,repeat:1,immediateRender:false}},{f(t+.1)});')
    if p == "nose": tl(f'tl.fromTo("#g-trunk",{{rotation:{tr}}},{{rotation:{tr+16},svgOrigin:"0 -352",duration:.1,yoyo:true,repeat:3,immediateRender:false}},{f(t+d)});')
    a, ksq, kdip = KP[p]
    for k, dd, ox in (("A", .05, "-62 -230"), ("B", .1, "-60 -232")):
        oxr = ox.replace("-6", "6", 1)
        tl(f'tl.to("#k{k}-armL",{{rotation:{a},svgOrigin:"{ox}",duration:{d},ease:"back.out(2)",overwrite:"auto"}},{f(t+dd)}); tl.to("#k{k}-armR",{{rotation:{-a},svgOrigin:"{oxr}",duration:{d},ease:"back.out(2)",overwrite:"auto"}},{f(t+dd+.03)});')
        tl(f'tl.to("#ksq{k}",{{scaleY:{ksq},scaleX:{2-ksq:.3f},svgOrigin:"0 0",duration:{d},ease:"back.out(1.6)",overwrite:"auto"}},{f(t+dd)});')
        tl(f'tl.to("#k{k}-head",{{y:{kdip},duration:{d},ease:"power2.out",overwrite:"auto"}},{f(t+dd)});')
def ring(p, t, hold=.5):
    for j, (x, y, r) in enumerate(RING[p]):
        tl(f'tl.fromTo("#r_{p}{j}",{{opacity:0}},{{opacity:1,duration:.12,immediateRender:false}},{f(t)}); tl.fromTo("#r_{p}{j} circle",{{attr:{{r:{r*.55:.0f}}}}},{{attr:{{r:{r}}},duration:.18,ease:"back.out(2.5)",immediateRender:false}},{f(t)}); tl.to("#r_{p}{j}",{{opacity:0,duration:.2}},{f(t+hold)});')
def karaoke(k, ts, t_end, sing_in=True):
    """card k shows; word j lights at ts[j] (others dim)"""
    n = len(KAR[k])
    if sing_in: tl(f'tl.fromTo("#{k}",{{opacity:0,scale:.5}},{{opacity:1,scale:1,duration:.18,ease:"back.out(1.6)",immediateRender:false,overwrite:"auto"}},{f(ts[0]-.12)});')
    for j, tj in enumerate(ts):
        sel_on = f"#{k}h{j},#{k}e{j}"
        tl(f'tl.fromTo("{sel_on}",{{scale:1,y:0}},{{scale:1.12,y:-10,duration:.12,ease:"power2.out",yoyo:true,repeat:1,immediateRender:false}},{f(tj)});')
        tl(f'tl.fromTo("#{k}u{j}",{{scaleX:0,opacity:1}},{{scaleX:1,duration:.14,ease:"power2.out",immediateRender:false}},{f(tj)});')
    tl(f'tl.to("#{k}",{{opacity:0,scale:.7,duration:.14}},{f(t_end)});')
    tl(f'tl.set("#{k} .ul",{{opacity:0,scaleX:0}},{f(t_end+.15)});')

def sing_line(lid, fast=False):
    k = LINEKAR[lid]; parts = KAR[k]; ts = W[lid]
    karaoke(k, ts, END(lid) + .12)
    d = .12 if fast else .2
    for p, tj in zip(parts, ts):
        pose(p, tj - .04, d); ring(p, tj, .35 if fast else .5)
    tl(f'tl.fromTo("#punch",{{scale:1}},{{scale:1.03,duration:.12,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(ts[0])});')

def build():
    tl('gsap.set(".word",{opacity:0,scale:.3}); gsap.set(".conf",{opacity:0}); gsap.set(".ring",{opacity:0}); gsap.set("#m-hat,#flyB,#gust,#dham",{opacity:0});')
    tl('gsap.set("#g-ear",{svgOrigin:"-90 -380"}); gsap.set("#g-ear2",{svgOrigin:"90 -380"}); gsap.set("#cam",{transformOrigin:"0px 0px"}); gsap.set(".kw",{display:"inline-block",transformOrigin:"50% 60%"}); gsap.set(".ul",{opacity:0,scaleX:0});')
    tl('gsap.set("#gwrap .pup",{x:0,y:16}); gsap.set(".mpup",{x:6,y:4});')
    nb = int(DUR / BEAT)
    # idle life on the beat (finite repeats)
    tl(f'tl.to("#g-body",{{scaleY:.96,scaleX:1.02,svgOrigin:"0 0",duration:{BEAT/2},yoyo:true,repeat:{nb*2-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#g-head",{{rotation:2,svgOrigin:"0 -240",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.1);')
    tl(f'tl.to("#m-wing",{{rotation:-6,svgOrigin:"-24 -140",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#mbob",{{y:-7,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.2);')
    tl(f'tl.to("#kA",{{y:-7,duration:{BEAT/2},yoyo:true,repeat:{nb*2-3},ease:"sine.inOut"}},0.1);')
    tl(f'tl.to("#kB",{{y:-6,duration:{BEAT/2},yoyo:true,repeat:{nb*2-3},ease:"sine.inOut"}},0.33);')
    tl(f'tl.to("#canopy",{{rotation:1.2,svgOrigin:"120 900",duration:2,yoyo:true,repeat:{int(DUR/2)},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#bell",{{rotation:6,svgOrigin:"0 0",duration:1,yoyo:true,repeat:{int(DUR)},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#cl0",{{x:60,duration:{DUR},ease:"none"}},0); tl.to("#cl1",{{x:-50,duration:{DUR},ease:"none"}},0);')

    # ===== HOOK (frame 1 = Golu bending to his toes, card पंजे छुओ already on screen)
    tl('tl.set("#wTouch",{opacity:1,scale:1},0);')
    tl('gsap.set("#gsq",{scaleY:.86,scaleX:1.14,svgOrigin:"0 0"}); gsap.set("#gdip",{y:22}); gsap.set("#g-trunk",{svgOrigin:"0 -352",rotation:8});')
    tl('gsap.set("#g-armL",{rotation:-26,svgOrigin:"-128 -226"}); gsap.set("#g-armR",{rotation:26,svgOrigin:"128 -226"});')
    tl('gsap.set("#gwrap .pup",{x:6,y:24});')
    for k in "AB": tl(f'gsap.set("#ksq{k}",{{svgOrigin:"0 0"}});')
    pose("toes", .15, .45)
    fl = T["flop"]
    tl(f'tl.fromTo("#lean",{{rotation:0}},{{rotation:5,svgOrigin:"0 0",duration:.12,yoyo:true,repeat:3,ease:"sine.inOut",immediateRender:false}},{f(fl-.5)});')   # wobble
    tl(f'tl.to("#lean",{{rotation:-3,y:24,svgOrigin:"0 0",duration:.14,ease:"power3.in"}},{f(fl)}); tl.to("#lean",{{rotation:0,y:0,svgOrigin:"0 0",duration:.4,ease:"back.out(2)"}},{f(fl+.75)});')
    tl(f'tl.fromTo("#gsq",{{scaleY:.8}},{{scaleY:.76,scaleX:1.08,svgOrigin:"0 0",duration:.08,yoyo:true,repeat:1,immediateRender:false}},{f(fl+.14)});')
    tl(f'tl.set("#dham",{{opacity:1}},{f(fl+.14)}); tl.fromTo("#dhamI",{{scale:.4}},{{scale:1.1,transformOrigin:"50% 50%",duration:.2,ease:"back.out(3)",immediateRender:false}},{f(fl+.14)}); tl.to("#dham",{{opacity:0,duration:.2}},{f(fl+.7)});')
    tl(f'tl.fromTo("#punch",{{scale:1}},{{scale:1.05,duration:.1,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(fl+.14)});')
    word_out("wTouch", fl - .12); card("wDham", fl + .14, CUE["m0"] + D["m0"] * .6, False)
    happy(fl + .3, CUE["c1"] + .1)   # giggles at once — not hurt
    ears(fl + .14, 18, .12); ears(fl + .45, 0, .3)
    mithu_talk(CUE["m0"], D["m0"]); mlook(14, CUE["m0"], 18)
    tl(f'tl.fromTo("#m-all",{{rotation:-6}},{{rotation:6,svgOrigin:"0 -60",duration:.12,yoyo:true,repeat:5,immediateRender:false}},{f(CUE["m0"]+.1)}); tl.to("#m-all",{{rotation:0,svgOrigin:"0 -60",duration:.1}},{f(CUE["m0"]+.85)});')
    # kids giggle (heads tilt)
    tl(f'tl.fromTo("#kA-head",{{rotation:-5}},{{rotation:5,svgOrigin:"0 -250",duration:.13,yoyo:true,repeat:3,immediateRender:false}},{f(fl+.3)}); tl.fromTo("#kB-head",{{rotation:5}},{{rotation:-5,svgOrigin:"0 -250",duration:.13,yoyo:true,repeat:3,immediateRender:false}},{f(fl+.38)});')
    # "चलो, मिलकर गाएँ!" — springs up, trunk up, kids cheer
    up = T["up"]
    pose("rest", up - .05, .25)
    tl(f'tl.fromTo("#rgolu",{{y:0}},{{y:-34,duration:.18,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(up)});')
    trunk(-62, up + .1, .25); trunk(-30, END("c1") + .1, .3, "power2.inOut")
    card("wSing", up + .1, END("c1") + .25)
    look(0, up, 8)
    for k, dd in (("A", .1), ("B", .17)):
        tl(f'tl.to("#k{k}-armL",{{rotation:118,svgOrigin:"-62 -230",duration:.18,ease:"back.out(2)"}},{f(up+dd)}); tl.to("#k{k}-armR",{{rotation:-118,svgOrigin:"62 -230",duration:.18,ease:"back.out(2)"}},{f(up+dd+.04)});')
    cam(up + .2, 1.06, 540, 1500, .6)
    # ===== HINDI VERSE (our words) — Golu leads, kids answer
    for lid in ("v1", "v2", "v5", "v6"):
        sing_line(lid)
        if lid in ("v2", "v6"): kids_talk(CUE[lid], D[lid])
    cam(CUE["v5"] - .1, 1.1, 540, 1350, .45); cam(END("v5") + .05, 1.06, 540, 1500, .45)
    pose("rest", END("v6") + .12, .3)
    # ===== ENGLISH VERSE (traditional 1912 text) — kids' chorus, everyone does the actions
    cam(CUE["e1"] - .3, 1.0, 540, 1500, .5)
    for lid in ("e1", "e2", "e5", "e6", "e7"):
        sing_line(lid); kids_talk(CUE[lid], D[lid])
    pose("rest", END("e7") + .12, .3)
    # ===== TWIST: "मेरी नाक… इतनी लम्बी!" — trunk stretch (scaleY on the trunk), proud; trumpet gust blows the boat onto Mithu
    n1 = CUE["n1"]
    cam(n1 - .1, 1.12, 540, 1330, .5)
    card("wNose", n1 + .1, END("n2") + .1)
    tl(f'tl.to("#g-trunk",{{rotation:-8,svgOrigin:"0 -352",duration:.3,ease:"power2.out"}},{f(n1+.05)});')
    tl(f'tl.fromTo("#g-trunk",{{scale:1}},{{scale:1.22,svgOrigin:"0 -352",duration:.35,ease:"back.out(2)",immediateRender:false}},{f(T["stretch"])});')
    tl(f'tl.to("#g-trunk",{{scale:1,svgOrigin:"0 -352",duration:.3,ease:"power2.inOut"}},{f(T["toot"]+.5)});')
    ring("nose", T["stretch"], .7); happy(T["stretch"], END("n1") + .2)
    look(10, n1, -14)
    cam(T["toot"] - .05, 1.0, 540, 1500, .45)
    to = T["toot"]
    trunk(-62, to, .15, "power3.out"); trunk(-30, to + .7, .3, "power2.inOut")
    tl(f'tl.set("#gust",{{opacity:1}},{f(to)}); tl.fromTo("#gustI",{{x:0,y:0,scale:.5}},{{x:150,y:-120,scale:1.3,transformOrigin:"0% 100%",duration:.5,ease:"power2.out",immediateRender:false}},{f(to)}); tl.to("#gust",{{opacity:0,duration:.25}},{f(to+.4)});')
    ears(to, 20, .12); ears(to + .4, 0, .3)
    # paper boat: off the sill, big arc over the yard, lands on Mithu's crown
    bf, ld = T["boatfly"], T["land"]
    tl(f'tl.set("#boat0",{{opacity:0}},{f(bf)});')
    tl(f'tl.set("#flyB",{{opacity:1}},{f(bf)});')
    mid = ((BOAT[0] + M_CROWN[0]) / 2, 760)
    tl(f'tl.fromTo("#flyB",{{attr:{{transform:"{tfr(*BOAT, 0, 1.0)}"}}}},{{attr:{{transform:"{tfr(*mid, -200, 1.1)}"}},duration:{(ld-bf)/2:.2f},ease:"power2.out",immediateRender:false}},{f(bf)});')
    tl(f'tl.fromTo("#flyB",{{attr:{{transform:"{tfr(*mid, -200, 1.1)}"}}}},{{attr:{{transform:"{tfr(*M_CROWN, -360, MS)}"}},duration:{(ld-bf)/2:.2f},ease:"power2.in",immediateRender:false}},{f(bf+(ld-bf)/2)});')
    tl(f'tl.set("#flyB",{{opacity:0}},{f(ld)}); tl.set("#m-hat",{{opacity:1}},{f(ld)});')
    tl(f'tl.fromTo("#m-all",{{scaleY:1}},{{scaleY:.86,svgOrigin:"0 0",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(ld)});')
    look(-30, bf + .2, -30); mlook(0, bf + .2, -8)
    tl(f'tl.to("#kA-head",{{rotation:-8,svgOrigin:"0 -250",duration:.25}},{f(bf+.2)}); tl.to("#kA-head",{{rotation:0,svgOrigin:"0 -250",duration:.3}},{f(ld+.6)});')
    mithu_talk(CUE["n2"], D["n2"])
    cam(ld + .05, 1.3, 0, 1400, .45)
    card("wHat", CUE["m2"], END("m2") + .2)
    mithu_talk(CUE["m2"], D["m2"])
    tl(f'tl.fromTo("#sparkM",{{opacity:0,scale:.3}},{{opacity:1,scale:1.15,transformOrigin:"50% 50%",duration:.25,ease:"back.out(2)",immediateRender:false}},{f(ld+.05)}); tl.to("#sparkM",{{opacity:0,scale:1.4,duration:.35}},{f(ld+.5)});')
    cam(END("m2") + .05, 1.0, 540, 1500, .45)
    look(0, END("m2"), 8)
    # ===== FASTER!
    fa = CUE["f1"]
    card("wFast", fa, END("f2") + .1)
    tl(f'tl.fromTo("#rgolu",{{y:0}},{{y:-30,duration:.15,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(fa)});')
    kids_talk(CUE["f2"], D["f2"])
    tl(f'tl.fromTo("#wFast .en",{{scale:1}},{{scale:1.15,duration:.12,yoyo:true,repeat:1,immediateRender:false}},{f(CUE["f2"])});')
    for lid in ("x1", "x3"):
        sing_line(lid, fast=True); kids_talk(CUE[lid], D[lid])
    tl(f'tl.fromTo("#sunburst",{{opacity:0}},{{opacity:.5,duration:.3,immediateRender:false}},{f(CUE["x1"])}); tl.to("#sunburst",{{opacity:0,duration:.4}},{f(END("x3"))});')
    tl(f'tl.to("#sunburst",{{rotation:40,svgOrigin:"0 0",duration:{END("x3")-CUE["x1"]:.2f},ease:"none"}},{f(CUE["x1"])});')
    pose("rest", END("x3") + .12, .3)
    random.seed(24)
    for k in range(28):
        x0 = random.uniform(80, 1000); dly = random.uniform(0, .8); rot = random.uniform(-540, 540)
        tl(f'tl.fromTo("#cf{k}",{{x:{x0:.0f},y:640,rotation:0,opacity:1}},{{x:{x0 + random.uniform(-120,120):.0f},y:{random.uniform(1500,1900):.0f},rotation:{rot:.0f},duration:2.0,ease:"power1.in",immediateRender:false}},{f(T["conf"]+dly)}); tl.set("#cf{k}",{{opacity:0}},{f(T["conf"]+dly+2.0)});')
    # ===== "अब तुम! नाक छुओ!" — talk to the viewer
    g1 = CUE["g1"]
    cam(g1 - .1, 1.07, 540, 1420, .5)
    look(0, g1, 0)
    card("wTouchN", g1 + D["g1"] * .4, END("g2") + .15)
    pose("nose", g1 + D["g1"] * .45, .22); ring("nose", g1 + D["g1"] * .5, .9)
    kids_talk(CUE["g2"], D["g2"])
    pose("rest", END("g2") + .1, .3)
    cam(END("g2") + .1, 1.0, 540, 1500, .5)
    # ===== BYE
    by = CUE["g3"]
    card("wBye", by, CUE["m3"] + D["m3"] * .7)
    happy(by + .05, END("g3"))
    tl(f'tl.to("#g-trunk",{{rotation:-62,svgOrigin:"0 -352",duration:.25,yoyo:true,repeat:3,ease:"sine.inOut"}},{f(by+.1)}); tl.to("#g-trunk",{{rotation:-30,svgOrigin:"0 -352",duration:.3}},{f(by+1.15)});')
    for k, dd in (("A", .1), ("B", .2)):
        tl(f'tl.to("#k{k}-armR",{{rotation:-118,svgOrigin:"62 -230",duration:.2,ease:"back.out(2)"}},{f(by+dd)}); tl.to("#k{k}-armR",{{rotation:-95,svgOrigin:"62 -230",duration:.15,yoyo:true,repeat:3}},{f(by+dd+.2)}); tl.to("#k{k}-armR",{{rotation:0,svgOrigin:"62 -230",duration:.25}},{f(by+dd+.9)});')
    mithu_talk(CUE["m3"], D["m3"])
    # ===== LOOP: back to the toe-touch bend + card (same as frame 1)
    lp = T["loop"]
    t0 = DUR - .55
    tl(f'tl.to("#gsq",{{scaleY:.86,scaleX:1.14,svgOrigin:"0 0",duration:.4,ease:"power2.inOut"}},{f(t0)}); tl.to("#gdip",{{y:22,duration:.4}},{f(t0)});')
    tl(f'tl.to("#g-trunk",{{rotation:8,svgOrigin:"0 -352",duration:.4}},{f(t0)}); tl.to("#g-armL",{{rotation:-26,svgOrigin:"-128 -226",duration:.4}},{f(t0)}); tl.to("#g-armR",{{rotation:26,svgOrigin:"128 -226",duration:.4}},{f(t0)});')
    tl(f'tl.to("#gwrap .pup",{{x:6,y:24,duration:.3}},{f(t0)}); tl.to(".mpup",{{x:6,y:4,duration:.2}},{f(t0)});')
    tl(f'tl.set("#m-hat",{{opacity:0}},{f(t0)}); tl.set("#flyB",{{opacity:1}},{f(t0)});')
    tl(f'tl.fromTo("#flyB",{{attr:{{transform:"{tfr(*M_CROWN, 0, MS)}"}}}},{{attr:{{transform:"{tfr(*BOAT, 0, 1.0)}"}},duration:.42,ease:"power2.inOut",immediateRender:false}},{f(t0)});')
    tl(f'tl.set("#flyB",{{opacity:0}},{f(t0+.43)}); tl.set("#boat0",{{opacity:1}},{f(t0+.43)});')
    tl(f'tl.fromTo("#wTouch",{{opacity:0,scale:.6}},{{opacity:1,scale:1,duration:.25,ease:"power2.out",immediateRender:false}},{f(DUR-.3)});')
    # blinks (offset)
    t = 2.9
    while t < DUR - 1:
        tl(f'tl.to("#gwrap .pup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t)});')
        tl(f'tl.to("#kidA .kpup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t+1.1)});')
        tl(f'tl.to("#kidB .kpup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t+.6)});')
        tl(f'tl.to(".mpup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t+1.9)});')
        t += 3.2
    def lipsync(levels, mouth, rest, origin, scales):
        Lv = list(levels)
        for i in range(1, len(Lv) - 1):
            if Lv[i] and not Lv[i-1] and not Lv[i+1]: Lv[i] = 0
        prev = 0
        for i, v in enumerate(Lv):
            tt = round(i / lips["fps"], 3)
            if v == prev: continue
            if v == 0: tl(f'tl.set("{mouth}",{{opacity:0}},{tt});tl.set("{rest}",{{opacity:1}},{tt});')
            else: tl(f'tl.set("{mouth}",{{opacity:1,scaleY:{scales[v]},svgOrigin:"{origin}"}},{tt});tl.set("{rest}",{{opacity:0}},{tt});')
            prev = v
    lipsync(lips["golu"], "#g-mouth", "#g-rest", "-62 -314", [0, .5, .8, 1.1])

# ---------------- set: आंगनवाड़ी (school) COURTYARD, sunny winter morning ----------------
def school():
    win = lambda x: (f'<g><rect x="{x-92}" y="1010" width="184" height="190" rx="18" fill="#a8693a"/><rect x="{x-80}" y="1022" width="160" height="166" rx="12" fill="#cfeeff"/>'
                     f'<path d="M{x},1022 V1188 M{x-80},1105 H{x+80}" stroke="#a8693a" stroke-width="8"/>'
                     f'<rect x="{x-140}" y="1010" width="50" height="190" rx="10" fill="url(#gShutter)"/><rect x="{x+90}" y="1010" width="50" height="190" rx="10" fill="url(#gShutter)"/>'
                     f'<rect x="{x-104}" y="1196" width="208" height="20" rx="8" fill="#c98a4e"/>'
                     f'<path d="M{x-60},1040 l40,0 M{x+20},1060 l40,0" stroke="#ffffff" stroke-width="8" stroke-linecap="round" opacity=".7"/></g>')
    hands = "".join(f'<g transform="translate({x},{y}) rotate({r})" opacity=".85"><ellipse rx="22" ry="26" fill="{c}"/>'
                    + "".join(f'<ellipse cx="{dx}" cy="{dy}" rx="7" ry="13" fill="{c}" transform="rotate({a} {dx} {dy})"/>' for dx, dy, a in ((-20, -30, -25), (-7, -38, -8), (7, -38, 8), (20, -30, 25), (28, -4, 60))) + '</g>'
                    for x, y, r, c in ((210, 1330, -10, "#ff5a5f"), (330, 1360, 8, "#ffc51c"), (720, 1335, -6, "#2f8cff"), (1010, 1350, 10, "#22b84a"), (470, 1380, 4, "#ff7a00")))
    abc = ('<g font-family="Baloo2" font-weight="800" font-size="54" text-anchor="middle">'
           '<text x="420" y="1290" fill="#ff5a5f">अ</text><text x="480" y="1300" fill="#2f8cff">आ</text><text x="600" y="1296" fill="#22b84a">A</text><text x="656" y="1290" fill="#ff7a00">B</text></g>')
    board = ('<g transform="translate(540,935)"><rect x="-210" y="-48" width="420" height="96" rx="20" fill="#a8693a"/><rect x="-198" y="-38" width="396" height="76" rx="14" fill="url(#gBoard)"/>'
             '<text x="0" y="18" text-anchor="middle" font-family="Baloo2" font-weight="800" font-size="50" fill="#ffffff">आंगनवाड़ी</text></g>')
    bell = ('<g transform="translate(980,1000)"><rect x="-6" y="-60" width="12" height="40" fill="#8a5a30"/><g id="bell">'
            '<path d="M-38,40 Q-40,-20 0,-24 Q40,-20 38,40 Z" fill="url(#gBell)"/><rect x="-44" y="36" width="88" height="12" rx="6" fill="#e59a10"/>'
            '<circle cy="54" r="9" fill="#c98a10"/><ellipse cx="-14" cy="-2" rx="8" ry="16" fill="#fff6c8" opacity=".6"/></g></g>')
    return (f'<g id="school"><ellipse cx="600" cy="1462" rx="560" ry="30" fill="#7a4a2a" opacity=".15"/>'
            f'<rect x="150" y="880" width="960" height="580" fill="url(#gSchool)"/>'
            f'<rect x="130" y="848" width="1000" height="48" rx="10" fill="url(#gRoofS)"/><rect x="130" y="886" width="1000" height="10" fill="#a8443a" opacity=".5"/>'
            f'{board}{win(300)}{win(800)}{hands}{bell}'
            f'<rect x="150" y="1410" width="960" height="52" fill="url(#gBrick)"/>'
            + "".join(f'<path d="M{x},1410 v52" stroke="#a8443a" stroke-width="3" opacity=".5"/>' for x in range(190, 1100, 60)) +
            '<path d="M150,1436 H1110" stroke="#a8443a" stroke-width="3" opacity=".5"/></g>')
def tree():
    leaves = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#gCanopy)"/>' for x, y, r in
                     ((60, 860, 150), (210, 800, 140), (330, 880, 110), (120, 960, 130), (250, 960, 110), (-20, 960, 120)))
    hl = "".join(f'<ellipse cx="{x}" cy="{y}" rx="34" ry="16" fill="#e6ffb0" opacity=".35" transform="rotate(-20 {x} {y})"/>' for x, y in ((40, 790), (200, 740), (310, 840)))
    return (f'<g id="tree"><path d="M40,1660 Q70,1300 60,1000 L150,1000 Q130,1300 170,1660Z" fill="url(#gTrunkT)"/>'
            f'<path d="M130,1110 Q220,1080 330,1072" stroke="#8a5a30" stroke-width="30" fill="none" stroke-linecap="round"/>'
            f'<g id="canopy">{leaves}{hl}</g></g>')
def yard():
    dots = "".join(f'<circle cx="{GX + 300*math.cos(a):.0f}" cy="{GY + 6 + 64*math.sin(a):.0f}" r="9" fill="{c}"/>'
                   for a, c in zip([i * math.pi / 9 for i in range(18)], ["#ff5a5f", "#ffc51c", "#2f8cff", "#22b84a", "#ff7a00", "#8e24aa"] * 3))
    pots = "".join(f'<g transform="translate({x},1520)"><path d="M-34,0 L34,0 L26,58 L-26,58Z" fill="#d0703a"/><rect x="-38" y="-8" width="76" height="14" rx="6" fill="#e2805a"/>'
                   f'<circle cx="-14" cy="-26" r="22" fill="url(#gCanopy)"/><circle cx="14" cy="-30" r="24" fill="url(#gCanopy)"/><circle cx="0" cy="-44" r="10" fill="{c}"/></g>'
                   for x, c in ((360, "#ff5a5f"), (720, "#ffc51c")))
    return (f'<rect x="0" y="1460" width="1080" height="520" fill="url(#gYard)"/>'
            f'<ellipse cx="560" cy="1700" rx="520" ry="150" fill="url(#gSunPatch)"/>'
            f'<ellipse cx="{GX}" cy="{GY+6}" rx="300" ry="64" fill="none" stroke="#ffffff" stroke-width="7" stroke-dasharray="18 14" opacity=".85"/>{dots}{pots}'
            + "".join(f'<ellipse cx="{(i*157)%1080}" cy="{1500+(i*71)%400}" rx="{6+(i%3)*3}" ry="3" fill="#c99a5e" opacity=".45"/>' for i in range(30)))
def paper_boat(s=1.0):
    return (f'<g transform="scale({s})"><path d="M-62,-6 L62,-6 L40,26 L-40,26Z" fill="url(#gPaper)" stroke="#d9c88a" stroke-width="3" stroke-linejoin="round"/>'
            '<path d="M-30,-6 L0,-62 L30,-6Z" fill="#fffdf2" stroke="#d9c88a" stroke-width="3" stroke-linejoin="round"/>'
            '<path d="M-40,6 H40 M-34,16 H34" stroke="#8fc3ff" stroke-width="2.5" opacity=".8"/><path d="M0,-58 V-8" stroke="#e6d6a0" stroke-width="2"/></g>')
def ring_svg():
    out = '<g id="rings">'
    for p, lst in RING.items():
        for j, (x, y, r) in enumerate(lst):
            out += (f'<g transform="translate({x},{y})"><g id="r_{p}{j}" class="ring"><circle r="{r}" fill="{COL[p]}" opacity=".18"/>'
                    f'<circle r="{r}" fill="none" stroke="{COL[p]}" stroke-width="12"/><circle r="{r}" fill="none" stroke="#ffffff" stroke-width="4" stroke-dasharray="6 16"/></g></g>')
    return out + '</g>'
def sparkle(id_, x, y, sc=1.0):
    st = "".join(f'<path d="M0,-34 L8,-8 L34,0 L8,8 L0,34 L-8,8 L-34,0 L-8,-8Z" fill="#fff6b0" transform="translate({dx},{dy}) scale({s})"/>' for dx, dy, s in [(0, 0, 1), (-62, 30, .55), (58, 36, .5), (30, -50, .4), (-40, -44, .35)])
    return f'<g transform="translate({x:.0f},{y:.0f}) scale({sc})"><g id="{id_}" opacity="0">{st}</g></g>'

# Mithu's 17th hat: Chintu's PAPER BOAT (block, sand, leaf, sock, web puff, feather, pom-pom, carrot, star, mitten, petal, peacock feather, snowflake, bow, Chunmun, radish, paper boat)
HAT = f'<g id="m-hat"><g transform="translate(14,-262) rotate(-8)">{paper_boat(1.0)}</g></g>'
MITHU = MITHU.replace('<g id="m-beak">', HAT + '<g id="m-beak">', 1)
assert MITHU.count('id="m-hat"') == 1

def html():
    build()
    conf = "".join(f'<rect class="conf" id="cf{k}" x="-9" y="-5" width="18" height="10" rx="3" fill="{["#ff3b4e","#ffc51c","#2f8cff","#2fcf5a","#ff5fa2"][k%5]}"/>' for k in range(28))
    sunrays = "".join(f'<path d="M0,-100 L11,-128 L-11,-128Z" fill="#fff0c8" transform="rotate({a})"/>' for a in range(0, 360, 30))
    burst = '<g transform="translate(540,1300)"><g id="sunburst" opacity="0">' + "".join(f'<path d="M0,0 L{1400*math.cos(math.radians(a-6)):.0f},{1400*math.sin(math.radians(a-6)):.0f} L{1400*math.cos(math.radians(a+6)):.0f},{1400*math.sin(math.radians(a+6)):.0f}Z" fill="#fff6c8"/>' for a in range(0, 360, 30)) + '</g></g>'
    tipx, tipy = gp(84, -262)
    gust = (f'<g transform="translate({tipx+20:.0f},{tipy-30:.0f})"><g id="gust"><g id="gustI">'
            + "".join(f'<path d="M{i*18},{-i*30} q40,-20 80,-6 q30,10 44,-12" stroke="#ffffff" stroke-width="{9-i*2}" fill="none" stroke-linecap="round" opacity=".9"/>' for i in range(3)) +
            '<text x="40" y="-120" font-family="Baloo2" font-weight="800" font-size="56" fill="#00a5b8" stroke="#ffffff" stroke-width="10" paint-order="stroke">पू-पू!</text></g></g></g>')
    dham = (f'<g transform="translate({GX+250},{GY-300})"><g id="dham"><g id="dhamI">'
            '<path d="M0,-70 L18,-24 L66,-34 L34,4 L70,40 L22,34 L8,80 L-10,36 L-60,46 L-30,6 L-66,-30 L-16,-22Z" fill="#ffd23f" stroke="#ff8a00" stroke-width="6" stroke-linejoin="round"/></g></g></g>')
    mithu = f'<g filter="url(#f3d)"><g transform="translate({MI[0]},{MI[1]}) scale({MS})"><g id="mbob"><g id="mbody">{MITHU}</g></g></g></g>'
    golu = (f'<ellipse cx="{GX}" cy="{GY+8}" rx="160" ry="24" fill="#5a3a2a" opacity=".22"/>'
            f'<g id="pgolu" transform="translate({GX},{GY}) scale({GS})"><g id="rgolu"><g id="lean"><g id="gsq"><g id="gdip"><g id="gwrap" filter="url(#f3d)">{GOLU}</g>{ring_svg()}</g></g></g></g></g>')
    kids = (f'<ellipse cx="{PARI[0]}" cy="{PARI[1]+6}" rx="80" ry="14" fill="#5a3a2a" opacity=".2"/><ellipse cx="{CHINTU[0]}" cy="{CHINTU[1]+6}" rx="80" ry="14" fill="#5a3a2a" opacity=".2"/>'
            f'<g transform="translate({PARI[0]},{PARI[1]}) scale({KS})"><g id="ksqA">{ka}</g></g><g transform="translate({CHINTU[0]},{CHINTU[1]}) scale({KS})"><g id="ksqB">{kb}</g></g>')
    boat0 = f'<g transform="translate({BOAT[0]},{BOAT[1]})"><g id="boat0">{paper_boat(1.0)}</g></g>'
    flyB = f'<g id="flyB" transform="{tfr(*BOAT)}">{paper_boat(1.0)}</g>'
    svg = f'''<svg id="world" viewBox="0 0 1080 1920" width="1080" height="1920" xmlns="http://www.w3.org/2000/svg">
<defs>{defs}<filter id="fblurH" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="6"/></filter></defs>
<rect y="-100" width="1080" height="2120" fill="url(#gSky)"/>
<g transform="translate(985,735) scale(.55)"><circle r="270" fill="url(#gHalo)"/><g>{sunrays}</g><circle r="86" fill="url(#gSunG)"/>
  <ellipse cx="-24" cy="-8" rx="7" ry="11" fill="#9a4a10"/><ellipse cx="24" cy="-8" rx="7" ry="11" fill="#9a4a10"/>
  <path d="M-26,18 q26,22 52,0" stroke="#9a4a10" stroke-width="6" fill="none" stroke-linecap="round"/><ellipse cx="-40" cy="12" rx="12" ry="7" fill="#ff9a7a" opacity=".6"/><ellipse cx="40" cy="12" rx="12" ry="7" fill="#ff9a7a" opacity=".6"/></g>
<g id="cl0">{cloud("cl0i", 560, 760, .7)}</g><g id="cl1">{cloud("cl1i", 760, 690, .5)}</g>
{burst}
{school()}
{boat0}
{yard()}
{tree()}
{mithu}
{kids}
{golu}
{dham}
{gust}
{flyB}
{sparkle("sparkM", *M_CROWN, 1.0)}
{conf}
</svg>'''
    css = """
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-latin-800-normal.woff2) format("woff2");font-weight:800}
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-devanagari-800-normal.woff2) format("woff2");font-weight:800;unicode-range:U+0900-097F,U+1CD0-1CF9,U+200C-200D,U+20A8,U+20B9,U+25CC,U+A830-A839,U+A8E0-A8FF}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#cfeeff}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Baloo2,sans-serif}
#cam{position:absolute;inset:0}
#punch{position:absolute;inset:0;transform-origin:50% 60%}
#world{position:absolute;inset:0}
#ovl{position:absolute;inset:0}
.word{position:absolute;left:60px;width:860px;top:428px;text-align:center;line-height:1.08;white-space:nowrap}
.word .hi{font-size:118px;font-weight:800;-webkit-text-stroke:16px #fff;paint-order:stroke fill;text-shadow:0 10px 0 rgba(20,20,60,.22)}
.word .en{font-size:76px;font-weight:800;-webkit-text-stroke:14px #fff;paint-order:stroke fill;margin-top:4px;text-shadow:0 8px 0 rgba(20,20,60,.22)}
.kar{left:50px;width:860px;top:420px;background:rgba(255,255,255,.93);border-radius:44px;padding:10px 0 16px;box-shadow:0 8px 0 rgba(20,20,60,.18)}
.kar .hi,.kar .en{-webkit-text-stroke:0;text-shadow:none}
.kar .hi{font-size:86px}.kar .en{font-size:58px;margin-top:0}
.kw{position:relative;margin:0 6px}
.ul{position:absolute;left:4%;right:4%;bottom:-4px;height:9px;border-radius:5px;opacity:0;transform-origin:0 50%}
.sep{color:#5a6488;margin:0 16px;font-size:.7em}
.badge{position:absolute;top:296px;left:60px;padding:10px 24px;border-radius:40px;background:rgba(255,255,255,.94);color:#e65100;font-size:34px;font-weight:800;box-shadow:0 6px 0 rgba(20,20,60,.2)}
"""
    fit = """
function fitWords(){ document.querySelectorAll('.word > div').forEach(function(el){
  if(!el.dataset.fs) el.dataset.fs = parseFloat(getComputedStyle(el).fontSize);
  var fs = +el.dataset.fs; el.style.fontSize = fs + 'px'; el.style.display='inline-block';
  while (el.offsetWidth > (el.parentNode.classList.contains('kar') ? 800 : 760) && fs > 36) { fs -= 2; el.style.fontSize = fs + 'px'; }
  el.style.display='block'; }); }
fitWords(); if (document.fonts) document.fonts.ready.then(fitWords);"""
    js = "\n".join(x for x in J if x)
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
