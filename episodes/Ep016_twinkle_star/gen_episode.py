"""Golu & Dost Ep 16 — गोलू की कविता #3: टिम-टिम नन्हा तारा | Twinkle Twinkle Little Star
(traditional rhyme: Jane Taylor 1806 English text + OUR OWN Hindi words + our own music_gm melody — never the Ah vous dirai-je tune).
NEW set: Golu's meadow at NIGHT outdoors (indigo sky, never black) with a NEW glossy hut + warm window + nameplate,
electric glow lantern, smiling moon, a hero "little star" with a face (smiles + winks), Oonie behind the Ep13/14 bush,
Mithu on the hut roof; Mithu's 9th hat = a tiny glowing star.
usage: python3 gen_episode.py <project dir>   (needs timing.json next to this file and <proj>/assets/lips.json)"""
import json, math, sys, os
PROJ = sys.argv[1]; BEAT = 0.5
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, "/home/claude/golu_pipeline")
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
rg, GOLU = ns["rg"], ns["GOLU"]
FLAP = '<path d="M-12,-238 l-34,58 l52,-30z" fill="#ff9a5c"/><circle cx="0" cy="-236" r="13" fill="#ffd24a"/>'
assert FLAP in GOLU   # signature yellow bow-knot left of the collar
GOLU = GOLU.replace(FLAP, FLAP + '<g transform="translate(-52,-220)"><ellipse cx="-17" cy="0" rx="17" ry="12" fill="#ffc51c" transform="rotate(-18 -17 0)"/><ellipse cx="17" cy="0" rx="17" ry="12" fill="#ffc51c" transform="rotate(18 17 0)"/><circle r="12" fill="#ffd24a" stroke="#e09400" stroke-width="3"/><circle cx="-4" cy="-4" r="4" fill="#fff6c0"/></g>')
F3D = tsrc[tsrc.index('<filter id="f3d"'):tsrc.index('</filter>') + len('</filter>')]
MITHU = open(f"{HERE}/mithu_src.txt").read()

def star_path(R, ri=.55, n=5, rot=-90):
    pts = []
    for k in range(2 * n):
        r = R if k % 2 == 0 else R * ri
        a = math.radians(rot + k * 180 / n)
        pts.append(f"{r*math.cos(a):.1f},{r*math.sin(a):.1f}")
    return "M" + " L".join(pts) + "Z"

# Mithu's 9th hat: a tiny glowing star (block, sand, leaf, sock, web puff, feather, pom-pom, carrot, star)
HAT = (f'<g id="m-hat" opacity="0"><g transform="translate(14,-240) scale(1.5)"><circle r="46" fill="url(#gStarGlow)"/>'
       f'<path d="{star_path(34)}" fill="url(#gStar)" stroke="#ffd84d" stroke-width="10" stroke-linejoin="round"/>'
       '<ellipse cx="-9" cy="-12" rx="8" ry="5" fill="#fff" opacity=".8"/></g></g>')
MITHU = MITHU.replace('<g id="m-beak">', HAT + '<g id="m-beak">', 1)
assert MITHU.count('id="m-hat"') == 1

def lg(id_, stops, x2=0, y2=1):
    return f'<linearGradient id="{id_}" x1="0" y1="0" x2="{x2}" y2="{y2}">' + "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops) + '</linearGradient>'
defs = ns["defs"] + F3D + OO.DEFS + "".join([
    rg("gMBody", [(0, "#b8ff8a"), (.5, "#4fd65a"), (1, "#1f9c3a")], "38%", "30%", "75%"),
    rg("gMHead", [(0, "#c9ff9c"), (.55, "#5ade62"), (1, "#25a540")], "38%", "30%", "75%"),
    rg("gMWing", [(0, "#5fe36a"), (1, "#178a33")], "40%", "30%", "80%"),
    rg("gBeak", [(0, "#ffb08a"), (.5, "#ff5a3c"), (1, "#d02a1a")], "35%", "30%", "75%"),
    rg("gBushN", [(0, "#6fae98"), (.55, "#2f6b5e"), (1, "#1f4a45")], "40%", "30%", "75%"),
    rg("gBushN2", [(0, "#62a18c"), (.6, "#2a6155"), (1, "#1b423e")], "40%", "30%", "75%"),
    rg("gStar", [(0, "#fffef0"), (.45, "#ffe680"), (1, "#ffc23a")], "38%", "32%", "75%"),
    rg("gStarGlow", [(0, "#ffe680cc"), (.45, "#ffd84d55"), (1, "#ffd84d00")], "50%", "50%", "50%"),
    rg("gMoon", [(0, "#fffbe8"), (.55, "#ffe9a8"), (1, "#f2c96a")], "38%", "32%", "75%"),
    rg("gMoonHalo", [(0, "#fff6d6aa"), (.5, "#fff6d633"), (1, "#fff6d600")], "50%", "50%", "50%"),
    rg("gWin", [(0, "#ffe7a6"), (.6, "#ffc04d"), (1, "#ff9f2e")], "50%", "45%", "70%"),
    rg("gWarm", [(0, "#ffc27a88"), (.5, "#ffc27a2a"), (1, "#ffc27a00")], "50%", "50%", "50%"),
    rg("gHillN1", [(0, "#4c8f80"), (1, "#2f6b5e")], "40%", "20%", "80%"),
    rg("gHillN2", [(0, "#5a6fb0"), (1, "#3d4f8f")], "60%", "20%", "80%"),
    rg("gCloudN", [(0, "#9a9de8"), (.6, "#6a6ec8"), (1, "#5b5fb8")], "45%", "30%", "75%"),
    lg("gSkyN", [(0, "#24297a"), (.45, "#3a3f9e"), (.8, "#6c6fc9"), (.93, "#c79bb6"), (1, "#f7b98a")]),
    lg("gGroundN", [(0, "#3c7f70"), (1, "#245549")]),
    lg("gWall", [(0, "#f3d9b0"), (1, "#d9b07a")]),
    lg("gRoof", [(0, "#e2735a"), (1, "#a8443a")]),
    lg("gMat", [(0, "#ef6f86"), (1, "#c94a63")]),
])

# ---- layout (screen coords)
GX, GY, GS = 480, 1665, .74          # Golu centre
BX, BY = 810, 1395                   # bush (Oonie hides behind it)
LH, LUP = 1765, 1095                 # Oonie head y hidden / up
MI = (190, 1080); MS = .56            # Mithu on the hut roof peak
STARS = {1: (320, 705, 62), 2: (540, 800, 96), 3: (840, 705, 62)}   # counted stars (2 = hero)
MOON = (850, 322)
HAT_W = (MI[0] + 14 * MS, MI[1] - 240 * MS)

WORDS = [  # id, hindi, english, hi colour, en colour
    ("wWhat", "वो क्या चमका?", "What's that sparkle?", "#e65100", "#6a1fc2"),
    ("wStar", "तारा", "Star", "#e6a100", "#1565c0"),
    ("wMoon", "चाँद", "Moon", "#c77800", "#1565c0"),
    ("wSky", "आसमान", "Sky", "#1565c0", "#6a1fc2"),
    ("wTim", "टिम-टिम नन्हा तारा", "Twinkle, little star", "#e65100", "#1565c0"),
    ("wTitle", "टिम-टिम तारा", "Twinkle Twinkle Little Star", "#e65100", "#1565c0"),
    ("wSky2", "आसमान", "Sky", "#1565c0", "#6a1fc2"),
    ("wAbove", "ऊपर-ऊपर", "Up above", "#2e7d32", "#1565c0"),
    ("wDiamond", "हीरे जैसा", "Like a diamond", "#1565c0", "#d81b60"),
    ("wUp", "ऊपर… ऊपर!", "Up… up!", "#2e7d32", "#d81b60"),
    ("wSmile", "तारा मुस्काया!", "The star smiled!", "#e65100", "#d81b60"),
    ("wHat", "मेरी टोपी!", "My hat!", "#2e7d32", "#d81b60"),
    ("wAll", "तारा, चाँद, आसमान!", "Star, Moon, Sky!", "#6a1fc2", "#1565c0"),
    ("wCount", "एक, दो, तीन तारे!", "One, two, three stars!", "#d81b60", "#1565c0"),
    ("wYou", "तुम भी गिनना!", "Count them tonight!", "#d81b60", "#1565c0"),
    ("wBye", "कल फिर मिलेंगे!", "See you tomorrow!", "#d81b60", "#1565c0"),
]
NB = [("nb1", "1", "एक", "One", STARS[1][0] - 125, STARS[1][1] + 70, "#6a1fc2"),
      ("nb2", "2", "दो", "Two", STARS[2][0] - 125, STARS[2][1] + 86, "#c2185b"),
      ("nb3", "3", "तीन", "Three", STARS[3][0] - 125, STARS[3][1] + 70, "#e65100")]

def overlays():
    w = ""
    for i, hi, en, hc, ec in WORDS:
        w += f'<div class="word" id="{i}"><div class="hi" style="color:{hc}">{hi}</div><div class="en" style="color:{ec}">{en}</div></div>'
    for i, n, hi, en, x, y, c in NB:
        w += f'<div class="nb" id="{i}" style="left:{x}px;top:{y}px"><div class="nbn" style="background:{c}">{n}</div><div class="nbw" style="color:{c}">{hi} · {en}</div></div>'
    return w + '<div class="badge">गोलू की कविता #3 · Golu\'s Rhymes</div>'

J = []
def tl(s): J.append(s)
def word_in(i, t, punch=True):
    tl(f'tl.fromTo("#{i}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.32,ease:"back.out(2.6)",immediateRender:false}},{f(t)});')
    if punch: tl(f'tl.fromTo("#punch",{{scale:1}},{{scale:1.04,duration:.14,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def word_out(i, t): tl(f'tl.to("#{i}",{{opacity:0,scale:.6,duration:.18,ease:"power2.in"}},{f(t)});')
def card(i, t0, t1, punch=True): word_in(i, t0, punch); word_out(i, t1 - .18)
def nb_in(i, t): tl(f'tl.fromTo("#{i}",{{opacity:0,scale:.2,y:30}},{{opacity:1,scale:1,y:0,duration:.4,ease:"back.out(2.2)",immediateRender:false}},{f(t)});')
def nb_out(i, t): tl(f'tl.to("#{i}",{{opacity:0,scale:.4,duration:.16,ease:"power2.in"}},{f(t)});')
def nb_flash(i, t): tl(f'tl.fromTo("#{i}",{{scale:1}},{{scale:1.25,duration:.14,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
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
def mithu_talk(t, dur):
    n = max(1, int(round(dur / 0.5)))
    tl(f'tl.to("#m-head",{{rotation:-10,svgOrigin:"18 -140",duration:.25,yoyo:true,repeat:{2*n-1},ease:"sine.inOut"}},{f(t)});')
    tl(f'tl.to("#m-jaw",{{y:8,duration:.125,yoyo:true,repeat:{4*n-1}}},{f(t)});')
    tl(f'tl.to("#m-all",{{y:-24,duration:.25,yoyo:true,repeat:{2*n-1},ease:"power2.out"}},{f(t)});')
def m_wing(t, n=3): tl(f'tl.to("#m-wing",{{rotation:-30,svgOrigin:"-10 -130",duration:.12,yoyo:true,repeat:{2*n-1}}},{f(t)});')
def l_move(t, y0, y1, d=.35, ease="back.out(1.8)"):
    tl(f'tl.fromTo("#aL",{{y:{y0 - LH}}},{{y:{y1 - LH},duration:{d},ease:"{ease}",immediateRender:false}},{f(t)});')
def l_nod(t, n=2): tl(f'tl.fromTo("#l-head",{{y:0}},{{y:14,duration:.16,yoyo:true,repeat:{2*n-1},ease:"sine.inOut",immediateRender:false}},{f(t)});')
def ears(t, n=2):
    tl(f'tl.fromTo("#l-earL",{{rotation:0}},{{rotation:-14,svgOrigin:"-110 0",duration:.14,yoyo:true,repeat:{2*n-1},ease:"sine.inOut",immediateRender:false}},{f(t)});')
    tl(f'tl.fromTo("#l-earR",{{rotation:0}},{{rotation:14,svgOrigin:"110 0",duration:.14,yoyo:true,repeat:{2*n-1},ease:"sine.inOut",immediateRender:false}},{f(t+.06)});')
def bush_shake(t, n=6, a=4):
    tl(f'tl.fromTo("#bush",{{rotation:0}},{{rotation:{a},svgOrigin:"{BX} {BY+200}",duration:.06,yoyo:true,repeat:{n-1},ease:"sine.inOut",immediateRender:false}},{f(t)});')
    tl(f'tl.set("#bush",{{rotation:0,svgOrigin:"{BX} {BY+200}"}},{f(t + n*.06 + .01)});')
def star_on(n, t):   # pop-on with overshoot + glow burst
    tl(f'tl.fromTo("#st{n}",{{opacity:0,scale:.1}},{{opacity:1,scale:1,duration:.45,ease:"back.out(2.6)",immediateRender:false}},{f(t)});')
    tl(f'tl.fromTo("#burst{n}",{{opacity:.9,scale:.3}},{{opacity:0,scale:1.8,duration:.6,ease:"power2.out",immediateRender:false}},{f(t+.05)});')
def star_off(n, t, d=.3):
    tl(f'tl.to("#st{n}",{{opacity:0,scale:.2,duration:{d},ease:"power2.in"}},{f(t)});')
def star_pulse(n, t, s=1.2): tl(f'tl.fromTo("#stp{n}",{{scale:1}},{{scale:{s},duration:.14,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def glint(t): tl(f'tl.fromTo("#glint",{{opacity:0,scale:.2,rotation:0}},{{opacity:1,scale:1.1,rotation:45,duration:.22,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def tilt(t, hold):   # gentle camera tilt-up (cam moves down inside a 1.06 punch so no edge shows)
    tl(f'tl.to("#cam",{{y:36,duration:.6,ease:"power2.inOut"}},{f(t)}); tl.to("#cam",{{y:0,duration:.6,ease:"power2.inOut"}},{f(t+hold)});')

def build():
    tl('tl.set(".word",{opacity:0,scale:.3},0); tl.set(".nb",{opacity:0},0); tl.set("#spk",{opacity:0},0); tl.set(".dust",{opacity:0},0);')
    tl('tl.set("#st1",{opacity:0},0); tl.set("#st3",{opacity:0},0); tl.set("#st2",{opacity:0},0); tl.set("#s-wink",{opacity:0},0); tl.set("#s-grin",{opacity:0},0);')
    tl('tl.set("#mo-open",{opacity:0},0); tl.set("#mo-wink",{opacity:0},0);')
    tl('tl.set("#g-trunk",{svgOrigin:"0 -352"},0); tl.set("#g-ear",{svgOrigin:"-90 -380"},0); tl.set("#g-ear2",{svgOrigin:"90 -380"},0);')
    tl('tl.set("#punch",{scale:1.06},0);')
    nb = int(DUR / BEAT)
    # idle life (finite repeats so the timeline stays seekable)
    tl(f'tl.to("#g-body",{{scaleY:.96,scaleX:1.02,svgOrigin:"0 0",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#g-head",{{y:8,rotation:2,svgOrigin:"0 -240",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.1);')
    tl(f'tl.to("#g-ear",{{rotation:-7,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.16);')
    tl(f'tl.to("#g-ear2",{{rotation:6,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.3);')
    tl(f'tl.to("#mbob",{{y:-8,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.2);')
    for i, d in enumerate([50, -40]): tl(f'tl.fromTo("#ncl{i}",{{x:0}},{{x:{d},duration:{DUR},ease:"none"}},0);')
    # background twinkles: each tiny star blinks with its own period (finite repeats)
    for k in range(len(BG)):
        per = .6 + (k * 37 % 9) / 10; rep = int(DUR / per) - 1
        tl(f'tl.fromTo("#bg{k}",{{opacity:.35,scale:.8}},{{opacity:1,scale:1.15,svgOrigin:"{BG[k][0]} {BG[k][1]}",duration:{per/2:.2f},yoyo:true,repeat:{rep},ease:"sine.inOut",immediateRender:false}},{f((k*0.13) % 1.1)});')
    tl(f'tl.to("#winglow",{{opacity:.75,duration:1.6,yoyo:true,repeat:{int(DUR/1.6)-1},ease:"sine.inOut"}},0);')
    tl('tl.set("#gwrap .pup",{x:5,y:-12},0);')   # Golu looks up at the star spot (frame 1 == last frame)
    # ---------- HOOK: TING! the hero star pops on
    star_on(2, T["ting"])
    tl(f'tl.fromTo("#punch",{{scale:1.1}},{{scale:1.06,duration:.6,ease:"power2.out",immediateRender:false}},{f(T["ting"])});')
    tl(f'tl.fromTo("#g-ear",{{rotation:0}},{{rotation:-16,duration:.12,yoyo:true,repeat:3,immediateRender:false}},{f(T["ting"]+.1)});')
    tl(f'tl.fromTo("#g-ear2",{{rotation:0}},{{rotation:15,duration:.12,yoyo:true,repeat:3,immediateRender:false}},{f(T["ting"]+.16)});')
    trunk(-22, CUE["h1"] + .3); trunk(0, END("h1"))
    card("wWhat", CUE["h1"] + .05, T["pop"] - .02, punch=False)
    # ---------- Oonie pops up over the bush
    bush_shake(T["pop"] - .4, 7, 5)
    l_move(T["pop"], LH, LUP, .42, "back.out(2.2)"); ears(T["pop"] + .25, 2)
    look(12, T["pop"] + .05, -4); tl(f'tl.set(".lpup",{{x:-8,y:-6}},{f(T["pop"])});')
    l_happy(END("h2") - .4, END("h2") + .3)
    card("wStar", CUE["h2"] + D["h2"] * .45, END("m0") + .1)
    star_pulse(2, CUE["h2"] + D["h2"] * .6, 1.25)
    mithu_talk(CUE["m0"], D["m0"]); m_wing(CUE["m0"])
    star_pulse(2, CUE["m0"] + .05); star_pulse(2, CUE["m0"] + D["m0"] * .5)
    tl(f'tl.to("#wStar .en",{{scale:1.18,duration:.15,yoyo:true,repeat:1}},{f(CUE["m0"] + .05)}); tl.to("#wStar .en",{{scale:1.18,duration:.15,yoyo:true,repeat:1}},{f(CUE["m0"] + D["m0"]*.5)});')
    look(-6, CUE["m0"], -10)
    # ---------- the moon wakes up
    trunk(28, CUE["c1"] + .2); look(14, CUE["c1"], -14)
    tl(f'tl.set("#mo-closed",{{opacity:0}},{f(T["moon"])}); tl.set("#mo-open",{{opacity:1}},{f(T["moon"])});')
    tl(f'tl.fromTo("#moon",{{scale:1}},{{scale:1.14,svgOrigin:"{MOON[0]} {MOON[1]}",duration:.18,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(T["moon"])});')
    card("wMoon", T["moon"], END("m1") + .1)
    mithu_talk(CUE["m1"], D["m1"]); m_wing(CUE["m1"])
    tl(f'tl.fromTo("#moon",{{scale:1}},{{scale:1.08,svgOrigin:"{MOON[0]} {MOON[1]}",duration:.14,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(CUE["m1"]+.05)});')
    tl(f'tl.to("#wMoon .en",{{scale:1.18,duration:.15,yoyo:true,repeat:1}},{f(CUE["m1"] + .05)}); tl.to("#wMoon .en",{{scale:1.18,duration:.15,yoyo:true,repeat:1}},{f(CUE["m1"] + D["m1"]*.5)});')
    trunk(0, END("m1") - .1)
    # ---------- and the whole sky
    look(0, CUE["c2"], -14); golu_arm("R", -60, T["sky"] - .1, 1.4); golu_arm("L", 55, T["sky"], 1.3)
    tilt(T["sky"] - .1, 1.6)
    tl(f'tl.fromTo(".bgs",{{opacity:.4}},{{opacity:1,duration:.3,yoyo:true,repeat:1,stagger:.02,immediateRender:false}},{f(T["sky"])});')
    card("wSky", T["sky"], END("m3") + .1)
    mithu_talk(CUE["m3"], D["m3"]); m_wing(CUE["m3"])
    tl(f'tl.to("#wSky .en",{{scale:1.18,duration:.15,yoyo:true,repeat:1}},{f(CUE["m3"] + .05)});')
    # ---------- Verse 1 (Hindi, our own words): everybody sways on the beat
    vt0, vt1 = CUE["v1"], END("v4")
    nsw = int((END("e4") - vt0) / BEAT)
    tl(f'tl.fromTo("#sway",{{rotation:-2.5}},{{rotation:2.5,svgOrigin:"0 0",duration:{BEAT},yoyo:true,repeat:{nsw},ease:"sine.inOut",immediateRender:false}},{f(vt0)}); tl.to("#sway",{{rotation:0,svgOrigin:"0 0",duration:.3}},{f(END("e4")+.1)});')
    tl(f'tl.fromTo("#l-head",{{rotation:-4}},{{rotation:4,svgOrigin:"0 60",duration:{BEAT},yoyo:true,repeat:{nsw},ease:"sine.inOut",immediateRender:false}},{f(vt0+.25)}); tl.to("#l-head",{{rotation:0,svgOrigin:"0 60",duration:.3}},{f(END("e4")+.1)});')
    card("wTim", CUE["v1"], END("v2") + .05)
    t = CUE["v1"]
    while t < END("v2"): star_pulse(2, t, 1.12); t += BEAT
    l_happy(CUE["v2"], END("v2")); l_look(-6, CUE["v2"], -10)
    card("wSky2", CUE["v3"], END("v3") + .1, punch=False); tilt(CUE["v3"], D["v3"] - .3)
    trunk(-30, CUE["v3"] + .3); trunk(0, END("v3"))
    glint(CUE["v4"] + D["v4"] * .3); glint(CUE["v4"] + D["v4"] * .75); happy(CUE["v4"] + .2, END("v4"))
    # ---------- Verse 2 (English chorus, Taylor 1806): one beat per line
    card("wTitle", CUE["e1"], END("e2") + .05)
    star_pulse(2, CUE["e1"] + .05, 1.25); star_pulse(2, CUE["e1"] + D["e1"] * .5, 1.18)
    tl(f'tl.to("#g-head",{{rotation:-9,svgOrigin:"0 -240",duration:.3,yoyo:true,repeat:1,ease:"sine.inOut"}},{f(CUE["e2"]+.1)});')
    look(-4, CUE["e2"], -14)
    tilt(CUE["e3"], D["e3"])
    card("wAbove", CUE["e3"], END("e3") + .05, punch=False); card("wDiamond", CUE["e4"], END("e4") + .1, punch=False)
    glint(CUE["e4"] + D["e4"] * .55)
    tl(f'tl.fromTo(".dust",{{opacity:0,y:0}},{{opacity:1,y:-40,duration:.5,stagger:.12,yoyo:true,repeat:1,ease:"power1.out",immediateRender:false}},{f(CUE["e4"])});')
    tl(f'tl.set("#mo-open",{{opacity:0}},{f(CUE["e2"]+.3)}); tl.set("#mo-wink",{{opacity:1}},{f(CUE["e2"]+.3)}); tl.set("#mo-wink",{{opacity:0}},{f(CUE["e2"]+1.0)}); tl.set("#mo-open",{{opacity:1}},{f(CUE["e2"]+1.0)});')
    happy(CUE["e4"] + D["e4"] * .5, END("e4")); l_happy(CUE["e4"] + .1, END("e4"))
    for tt in (CUE["e1"], CUE["e3"]):
        tl(f'tl.fromTo("#punch",{{scale:1.06}},{{scale:1.085,duration:.12,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(tt)});')
    # ---------- Twist: Golu reaches up — the star smiles and winks
    card("wUp", CUE["t1"] + D["t1"] * .4, T["wink"] + .2)
    look(4, CUE["t1"], -16)
    tl(f'tl.to("#rgolu",{{y:-34,duration:.35,ease:"power2.out"}},{f(CUE["t1"]+.3)}); tl.to("#g-body",{{scaleY:1.05,svgOrigin:"0 0",duration:.3}},{f(CUE["t1"]+.3)});')
    trunk(-62, CUE["t1"] + .35, .45, "power2.out")
    golu_arm("R", -105, CUE["t1"] + .3, T["wink"] - CUE["t1"] - .1, .35); golu_arm("L", 105, CUE["t1"] + .38, T["wink"] - CUE["t1"] - .2, .35)
    tl(f'tl.to("#g-trunk",{{rotation:-70,svgOrigin:"0 -352",duration:.18,yoyo:true,repeat:3,ease:"sine.inOut"}},{f(CUE["t1"]+D["t1"]*.55)});')
    tl(f'tl.to("#rgolu",{{y:0,duration:.35,ease:"power2.inOut"}},{f(T["wink"]+.2)});'); trunk(0, T["wink"] + .2, .35, "power2.inOut")
    tl(f'tl.set("#s-smile",{{opacity:0}},{f(T["wink"])}); tl.set("#s-grin",{{opacity:1}},{f(T["wink"])}); tl.set("#s-eyeR",{{opacity:0}},{f(T["wink"])}); tl.set("#s-wink",{{opacity:1}},{f(T["wink"])});')
    tl(f'tl.set("#s-eyeR",{{opacity:1}},{f(T["wink"]+.6)}); tl.set("#s-wink",{{opacity:0}},{f(T["wink"]+.6)});')
    star_pulse(2, T["wink"], 1.3); happy(T["wink"] + .1, END("t2"))
    card("wSmile", CUE["t2"], END("t2") + .1, punch=False); l_happy(CUE["t2"], END("t2"))
    # sparkle-star floats down to Mithu (lazy zig-zag), lands = hat #9
    s0 = (STARS[2][0], STARS[2][1] + 60); t0 = T["fall"]; d = T["hat"] - t0
    tl(f'tl.set("#spk",{{opacity:1,x:{s0[0]},y:{s0[1]},scale:.6}},{f(t0)});')
    tl(f'tl.to("#spk",{{x:{(s0[0]+HAT_W[0])/2+120},y:{(s0[1]+HAT_W[1])/2},scale:.9,rotation:120,duration:{d/2},ease:"sine.inOut"}},{f(t0)});')
    tl(f'tl.to("#spk",{{x:{HAT_W[0]},y:{HAT_W[1]},scale:.5,rotation:240,duration:{d/2},ease:"sine.in"}},{f(t0+d/2)}); tl.set("#spk",{{opacity:0}},{f(T["hat"])});')
    tl(f'tl.set("#m-hat",{{opacity:1}},{f(T["hat"])}); tl.fromTo("#m-hat",{{y:-40}},{{y:0,duration:.3,ease:"back.out(3)",immediateRender:false}},{f(T["hat"])});')
    look(-16, T["fall"] + .3, -4); l_look(-12, T["fall"] + .3, -8)
    mithu_talk(CUE["m2"], D["m2"]); m_wing(CUE["m2"], 4)
    card("wHat", CUE["m2"], END("m2") + .1, punch=False)
    # ---------- Recap together: तारा, चाँद, आसमान → Star, Moon, Sky
    card("wAll", CUE["r1"], END("r2") + .05)
    look(4, CUE["r1"], -14)
    for lid in ("r1", "r2"):
        star_pulse(2, CUE[lid] + D[lid] * .05, 1.25)
        tl(f'tl.fromTo("#moon",{{scale:1}},{{scale:1.1,svgOrigin:"{MOON[0]} {MOON[1]}",duration:.14,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(CUE[lid] + D[lid]*.38)});')
        tl(f'tl.fromTo(".bgs",{{opacity:.4}},{{opacity:1,duration:.15,yoyo:true,repeat:1,stagger:.01,immediateRender:false}},{f(CUE[lid] + D[lid]*.7)});')
    happy(CUE["r2"], END("r2")); golu_arm("R", -60, CUE["r2"], 1.0); golu_arm("L", 55, CUE["r2"] + .08, .95)
    # ---------- Count 1-2-3 stars
    card("wCount", CUE["d1"], END("d2"), punch=False)
    c = [CUE["d1"] + D["d1"] * k for k in (.03, .27, .5)]
    star_on(1, c[0] - .05); nb_in("nb1", c[0]); look(-14, c[0], -12)
    star_pulse(2, c[1], 1.3); nb_in("nb2", c[1]); look(0, c[1], -16)
    star_on(3, c[2] - .05); nb_in("nb3", c[2]); look(14, c[2], -12)
    for k, n in enumerate((1, 2, 3)):
        tj = CUE["d2"] + D["d2"] * (.05 + .22 * k)
        nb_flash(f"nb{n}", tj); star_pulse(n, tj, 1.25)
    # ---------- Tease + bye + loop
    card("wYou", CUE["g1"], END("g1") + .1)
    look(0, CUE["g1"], 4); l_look(0, CUE["g1"], 2); trunk(-20, CUE["g1"] + .4); trunk(0, END("g1"))
    for n in (1, 2, 3): nb_out(f"nb{n}", CUE["g1"] + .05 * n)
    card("wBye", CUE["g2"], T["exit"] + .4, punch=False)
    tl(f'tl.to("#g-trunk",{{rotation:-26,svgOrigin:"0 -352",duration:.2,yoyo:true,repeat:5,ease:"sine.inOut"}},{f(CUE["g2"])});')
    m_wing(CUE["g2"], 4)
    star_off(1, T["exit"]); star_off(3, T["exit"] + .1)
    l_move(T["exit"] + .2, LUP, LH, .45, "power2.in"); bush_shake(T["exit"] + .2, 6, 4)
    tl(f'tl.set("#m-hat",{{opacity:0}},{f(DUR - .9)});')
    # peek-a-boo: the hero star blinks shut (sky stays indigo, moon + window stay lit), Golu looks up = frame 1
    tl(f'tl.set("#mo-open",{{opacity:0}},{f(DUR-.9)}); tl.set("#mo-closed",{{opacity:1}},{f(DUR-.9)});')
    star_off(2, DUR - .7, .35)
    look(5, DUR - .8, -12)
    tl(f'tl.set("#gwrap .pup",{{x:5,y:-12}},{f(DUR-.3)}); tl.set("#g-trunk",{{rotation:0}},{f(DUR-.3)});')
    tl(f'tl.to("#punch",{{scale:1.1,duration:.5,ease:"power2.in"}},{f(DUR-.5)});')
    # chorus lines: Mithu bobs along
    for lid in ("e1", "e2", "e3", "e4", "r2", "d2"):
        tl(f'tl.to("#m-all",{{y:-14,duration:.25,yoyo:true,repeat:{max(1, int(D[lid]/.5))*2-1},ease:"sine.inOut"}},{f(CUE[lid])});')
    # blinks (offset Golu / Oonie / star)
    t = 1.9
    while t < DUR - 1.2:
        tl(f'tl.to("#gwrap .pup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t)});')
        if T["pop"] < t + 1.3: tl(f'tl.to(".lpup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t+1.3)});')
        t += 3.3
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

# background stars: seeded fixed positions, kept out of the card band centre and the moon
BG = []
for i in range(46):
    x = (i * 233 + 57) % 1040 + 20; y = (i * 151 + 33) % 1060 + 60
    if (abs(x - MOON[0]) < 150 and abs(y - MOON[1]) < 150) or any(abs(x - sx) < 110 and abs(y - sy) < 110 for sx, sy, _ in STARS.values()): continue
    if 1000 < y and x < 380: continue      # hut roof area
    BG.append((x, y, 3 + (i % 3) * 2.5))

def bgstars():
    s = ""
    for k, (x, y, r) in enumerate(BG):
        if k % 3 == 0:
            s += f'<path id="bg{k}" class="bgs" d="M{x},{y-r*2.2} Q{x},{y} {x+r*2.2},{y} Q{x},{y} {x},{y+r*2.2} Q{x},{y} {x-r*2.2},{y} Q{x},{y} {x},{y-r*2.2}Z" fill="#fff6c8" opacity=".7"/>'
        else:
            s += f'<circle id="bg{k}" class="bgs" cx="{x}" cy="{y}" r="{r*.7:.1f}" fill="#fff6c8" opacity=".7"/>'
    return s

def hero_face(R):
    e = R * .17
    return (f'<g id="s-eyeL"><ellipse cx="{-R*.24:.1f}" cy="{-R*.02:.1f}" rx="{e*.75:.1f}" ry="{e:.1f}" fill="#4a2a10"/><circle cx="{-R*.2:.1f}" cy="{-R*.08:.1f}" r="{e*.35:.1f}" fill="#fff"/></g>'
            f'<g id="s-eyeR"><ellipse cx="{R*.24:.1f}" cy="{-R*.02:.1f}" rx="{e*.75:.1f}" ry="{e:.1f}" fill="#4a2a10"/><circle cx="{R*.28:.1f}" cy="{-R*.08:.1f}" r="{e*.35:.1f}" fill="#fff"/></g>'
            f'<path id="s-wink" d="M{R*.12:.1f},{-R*.02:.1f} q{R*.12:.1f},{-R*.14:.1f} {R*.24:.1f},0" stroke="#4a2a10" stroke-width="{R*.07:.1f}" fill="none" stroke-linecap="round"/>'
            f'<ellipse cx="{-R*.38:.1f}" cy="{R*.16:.1f}" rx="{R*.1:.1f}" ry="{R*.06:.1f}" fill="#ff9a8a" opacity=".7"/><ellipse cx="{R*.38:.1f}" cy="{R*.16:.1f}" rx="{R*.1:.1f}" ry="{R*.06:.1f}" fill="#ff9a8a" opacity=".7"/>'
            f'<path id="s-smile" d="M{-R*.12:.1f},{R*.14:.1f} q{R*.12:.1f},{R*.13:.1f} {R*.24:.1f},0" stroke="#4a2a10" stroke-width="{R*.06:.1f}" fill="none" stroke-linecap="round"/>'
            f'<g id="s-grin"><path d="M{-R*.16:.1f},{R*.12:.1f} q{R*.16:.1f},{R*.24:.1f} {R*.32:.1f},0Z" fill="#8a2a1a"/><ellipse cx="0" cy="{R*.25:.1f}" rx="{R*.07:.1f}" ry="{R*.035:.1f}" fill="#ff8a8a"/></g>')

def star(n):
    x, y, R = STARS[n]
    face = hero_face(R) if n == 2 else (f'<circle cx="{-R*.22:.1f}" cy="{-R*.02:.1f}" r="{R*.1:.1f}" fill="#4a2a10"/><circle cx="{R*.22:.1f}" cy="{-R*.02:.1f}" r="{R*.1:.1f}" fill="#4a2a10"/>'
                                         f'<path d="M{-R*.12:.1f},{R*.14:.1f} q{R*.12:.1f},{R*.12:.1f} {R*.24:.1f},0" stroke="#4a2a10" stroke-width="{R*.06:.1f}" fill="none" stroke-linecap="round"/>')
    glint = (f'<g id="glint" transform="translate({R*.45:.0f},{-R*.55:.0f})"><path d="M0,-34 Q0,0 34,0 Q0,0 0,34 Q0,0 -34,0 Q0,0 0,-34Z" fill="#fff"/></g>' if n == 2 else "")
    return (f'<g transform="translate({x},{y})"><g id="st{n}"><circle id="burst{n}" r="{R*1.6:.0f}" fill="url(#gStarGlow)" opacity="0"/>'
            f'<circle r="{R*1.5:.0f}" fill="url(#gStarGlow)"/><g id="stp{n}">'
            f'<path d="{star_path(R)}" fill="url(#gStar)" stroke="#ffcf3d" stroke-width="{R*.26:.0f}" stroke-linejoin="round"/>'
            f'<ellipse cx="{-R*.3:.0f}" cy="{-R*.42:.0f}" rx="{R*.2:.0f}" ry="{R*.11:.0f}" fill="#fff" opacity=".85" transform="rotate(-30 {-R*.3:.0f} {-R*.42:.0f})"/>'
            f'{face}{glint}</g></g></g>')

def moon():
    x, y = MOON; R = 96
    return (f'<g id="moon"><circle cx="{x}" cy="{y}" r="{R*2}" fill="url(#gMoonHalo)"/><circle cx="{x}" cy="{y}" r="{R}" fill="url(#gMoon)"/>'
            f'<circle cx="{x+40}" cy="{y-46}" r="14" fill="#f2c96a" opacity=".45"/><circle cx="{x+58}" cy="{y+30}" r="9" fill="#f2c96a" opacity=".45"/><circle cx="{x-60}" cy="{y-40}" r="10" fill="#f2c96a" opacity=".35"/>'
            f'<ellipse cx="{x-30}" cy="{y-52}" rx="26" ry="12" fill="#fff" opacity=".6" transform="rotate(-25 {x-30} {y-52})"/>'
            f'<g id="mo-closed" stroke="#8a5a1a" stroke-width="6" fill="none" stroke-linecap="round"><path d="M{x-44},{y-4} q14,12 28,0"/><path d="M{x+16},{y-4} q14,12 28,0"/></g>'
            f'<g id="mo-open"><ellipse cx="{x-30}" cy="{y-6}" rx="10" ry="14" fill="#5a3a10"/><circle cx="{x-27}" cy="{y-11}" r="4" fill="#fff"/>'
            f'<ellipse cx="{x+30}" cy="{y-6}" rx="10" ry="14" fill="#5a3a10"/><circle cx="{x+33}" cy="{y-11}" r="4" fill="#fff"/></g>'
            f'<g id="mo-wink" stroke="#5a3a10" stroke-width="6" fill="none" stroke-linecap="round"><ellipse cx="{x-30}" cy="{y-6}" rx="10" ry="14" fill="#5a3a10" stroke="none"/><path d="M{x+16},{y-6} q14,-12 28,0"/></g>'
            f'<ellipse cx="{x-52}" cy="{y+22}" rx="15" ry="9" fill="#ffb3a7" opacity=".7"/><ellipse cx="{x+52}" cy="{y+22}" rx="15" ry="9" fill="#ffb3a7" opacity=".7"/>'
            f'<path d="M{x-20},{y+28} q20,18 40,0" stroke="#8a5a1a" stroke-width="6" fill="none" stroke-linecap="round"/></g>')

def hut():
    # NEW glossy hut (left), warm window, wooden nameplate, electric glow lantern on the step (no flame)
    return ('<g id="hut">'
            '<ellipse cx="170" cy="1478" rx="230" ry="26" fill="#141a4a" opacity=".3"/>'
            '<rect x="-10" y="1230" width="330" height="245" rx="18" fill="url(#gWall)"/>'
            '<rect x="-10" y="1230" width="330" height="245" rx="18" fill="#3a3f9e" opacity=".28"/>'
            '<path d="M-60,1250 L165,1060 L390,1250 Q380,1272 360,1268 L165,1104 L-30,1268 Q-52,1272 -60,1250Z" fill="url(#gRoof)"/>'
            '<path d="M-30,1262 L165,1100 L360,1262 L330,1262 L165,1128 L0,1262Z" fill="#c7563f"/>'
            '<path d="M60,1180 L165,1092" stroke="#ffb59f" stroke-width="10" stroke-linecap="round" opacity=".55"/>'
            '<rect x="28" y="1290" width="118" height="100" rx="14" fill="#8a5a30"/>'
            '<rect x="38" y="1300" width="98" height="80" rx="10" fill="url(#gWin)"/>'
            '<path d="M87,1300 V1380 M38,1340 H136" stroke="#8a5a30" stroke-width="8"/>'
            '<circle id="winglow" cx="87" cy="1340" r="150" fill="url(#gWarm)" opacity=".45" style="mix-blend-mode:screen"/>'
            '<rect x="188" y="1300" width="96" height="175" rx="40" fill="#9a6a3a"/><circle cx="268" cy="1392" r="7" fill="#ffd24a"/>'
            '<g transform="translate(160,1238)"><rect x="-108" y="-26" width="216" height="52" rx="12" fill="#c98a4e"/><rect x="-102" y="-20" width="204" height="40" rx="9" fill="#e2a868"/>'
            '<text x="0" y="12" text-anchor="middle" font-family="Baloo2" font-weight="800" font-size="30" fill="#5a3210">गोलू और दोस्त</text></g>'
            '<rect x="170" y="1470" width="140" height="18" rx="8" fill="#b98a58"/>'
            '<g transform="translate(330,1446)"><circle r="70" fill="url(#gWarm)" style="mix-blend-mode:screen"/>'
            '<rect x="-16" y="-44" width="32" height="10" rx="5" fill="#5a4a6a"/><path d="M-10,-48 q10,-16 20,0" stroke="#5a4a6a" stroke-width="5" fill="none"/>'
            '<rect x="-20" y="-34" width="40" height="52" rx="12" fill="#ffd27a"/><rect x="-20" y="-34" width="40" height="52" rx="12" fill="none" stroke="#5a4a6a" stroke-width="5"/>'
            '<rect x="-22" y="16" width="44" height="12" rx="5" fill="#5a4a6a"/><ellipse cx="-6" cy="-18" rx="5" ry="10" fill="#fff6d0" opacity=".8"/></g>'
            '</g>')

def bush():
    clumps = [(-150, 40, 110), (150, 40, 110), (-80, -60, 120), (80, -60, 120), (0, -110, 110), (0, 40, 150), (-190, 120, 80), (190, 120, 80)]
    s = "".join(f'<circle cx="{BX+x}" cy="{BY+y}" r="{r}" fill="url(#{"gBushN" if i % 2 else "gBushN2"})"/>' for i, (x, y, r) in enumerate(clumps))
    s += "".join(f'<ellipse cx="{BX+x}" cy="{BY+y}" rx="24" ry="9" fill="#bfc6ff" opacity=".35" transform="rotate(-20 {BX+x} {BY+y})"/>' for x, y in [(-110, -110), (40, -170), (120, -90), (-180, 0)])
    s += "".join(f'<circle cx="{BX+x}" cy="{BY+y}" r="9" fill="#ffd6e8"/><circle cx="{BX+x}" cy="{BY+y}" r="4" fill="#ffe680"/>' for x, y in [(-120, -20), (60, -130), (150, 10), (-30, 60)])
    return f'<g id="bush" filter="url(#f3d)">{s}</g>'

def html():
    build()
    oonie = f'<g transform="translate({BX},{LH})"><g id="aL"><g filter="url(#f3d)">{OO.oonie()}</g>' + "".join(
        f'<path class="dust" d="M{x},{y-12} Q{x},{y} {x+12},{y} Q{x},{y} {x},{y+12} Q{x},{y} {x-12},{y} Q{x},{y} {x},{y-12}Z" fill="#fff6c8"/>'
        for x, y in [(-90, -60), (70, -90), (110, 10), (-120, 40), (10, -130)]) + '</g></g>'
    mithu = f'<g filter="url(#f3d)"><g transform="translate({MI[0]},{MI[1]}) scale({MS})"><g id="mbob">{MITHU}</g></g></g>'
    spk = (f'<g id="spk"><circle r="40" fill="url(#gStarGlow)"/><path d="{star_path(28)}" fill="url(#gStar)" stroke="#ffd84d" stroke-width="8" stroke-linejoin="round"/></g>')
    lights = "".join(f'<circle cx="{x}" cy="{y}" r="4" fill="#ffd27a" opacity=".85"/>' for x, y in [(560, 1182), (610, 1176), (700, 1190), (930, 1170), (980, 1182)])
    grass = "".join(f'<path d="M{x},{1540 + (i*37)%300} q6,-26 12,0" stroke="#7fd1b9" stroke-width="4" fill="none" opacity=".45"/>' for i, x in enumerate(range(10, 1080, 47)))
    svg = f'''<svg id="world" viewBox="0 0 1080 1920" width="1080" height="1920" xmlns="http://www.w3.org/2000/svg">
<defs>{defs}<clipPath id="clipAn"><rect x="0" y="0" width="1080" height="1545"/></clipPath><filter id="fblurH" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="3"/></filter></defs>
<rect y="-200" width="1080" height="2320" fill="url(#gSkyN)"/>
<g id="bgstars">{bgstars()}</g>
<g id="ncl0" opacity=".75"><ellipse cx="200" cy="470" rx="130" ry="42" fill="url(#gCloudN)"/><ellipse cx="260" cy="445" rx="80" ry="40" fill="url(#gCloudN)"/></g>
<g id="ncl1" opacity=".6"><ellipse cx="760" cy="560" rx="120" ry="38" fill="url(#gCloudN)"/><ellipse cx="700" cy="540" rx="70" ry="34" fill="url(#gCloudN)"/></g>
{moon()}
{star(1)}{star(3)}{star(2)}
<g filter="url(#fblurH)"><ellipse cx="760" cy="1300" rx="640" ry="170" fill="url(#gHillN2)"/><ellipse cx="150" cy="1360" rx="620" ry="200" fill="url(#gHillN1)"/></g>
{lights}
<rect x="0" y="1420" width="1080" height="560" fill="url(#gGroundN)"/>
{grass}
{hut()}
<ellipse cx="{BX}" cy="1612" rx="260" ry="26" fill="#141a4a" opacity=".3"/>
<g clip-path="url(#clipAn)">{oonie}</g>
{bush()}
{mithu}
<ellipse cx="{GX}" cy="{GY+8}" rx="150" ry="22" fill="#141a4a" opacity=".3"/>
<g id="pgolu" transform="translate({GX},{GY}) scale({GS})"><g id="rgolu"><g id="sway"><g id="gwrap" filter="url(#f3d)">{GOLU}</g></g></g></g>
{spk}
</svg>'''
    css = """
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-latin-800-normal.woff2) format("woff2");font-weight:800}
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-devanagari-800-normal.woff2) format("woff2");font-weight:800;unicode-range:U+0900-097F,U+1CD0-1CF9,U+200C-200D,U+20A8,U+20B9,U+25CC,U+A830-A839,U+A8E0-A8FF}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#24297a}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Baloo2,sans-serif}
#cam{position:absolute;inset:0}
#punch{position:absolute;inset:0;transform-origin:50% 60%}
#world{position:absolute;inset:0}
#ovl{position:absolute;inset:0}
.word{position:absolute;left:60px;width:860px;top:400px;text-align:center;line-height:1.08;white-space:nowrap}
.word .hi{font-size:124px;font-weight:800;-webkit-text-stroke:16px #fff;paint-order:stroke fill;text-shadow:0 10px 0 rgba(10,10,50,.35)}
.word .en{font-size:80px;font-weight:800;-webkit-text-stroke:14px #fff;paint-order:stroke fill;margin-top:4px;text-shadow:0 8px 0 rgba(10,10,50,.35)}
.word,.nb{opacity:0}
.nb{position:absolute;width:250px;text-align:center;transform-origin:50% 0%}
.nb .nbn{width:80px;height:80px;margin:0 auto;border-radius:50%;color:#fff;font-size:52px;line-height:1;display:flex;align-items:center;justify-content:center;padding-top:7px;font-weight:800;border:6px solid #fff;box-shadow:0 6px 0 rgba(0,0,40,.25)}
.nb .nbw{display:inline-block;margin-top:4px;padding:2px 12px;border-radius:30px;background:rgba(255,255,255,.95);font-size:34px;font-weight:800;white-space:nowrap}
.badge{position:absolute;top:296px;left:60px;padding:12px 26px;border-radius:40px;background:rgba(255,255,255,.94);color:#3a3f9e;font-size:38px;font-weight:800;box-shadow:0 6px 0 rgba(10,10,50,.3)}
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
