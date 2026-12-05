"""Golu & Dost Ep 21 — गोलू की कहानियाँ #6: मिलकर खेलो | Sharing the Teddy (soft-3D glossy, Golu's playroom on a winter evening).
usage: python3 gen_episode.py <project dir>   (needs timing.json next to this file and <proj>/assets/lips.json)
Built from src_Ep011 (playroom, teddy, star night-light, kids, Bunny v2) + src_Ep015 (g-rest / b-rest sad rigs)."""
import json, math, sys, os, random
PROJ = sys.argv[1]; BEAT = 0.5
HERE = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(f"{HERE}/timing.json")); DUR = T["DUR"]; D = T["D"]
CUE = dict((k, v) for k, v in T["CUES"])
lips = json.load(open(f"{PROJ}/assets/lips.json"))
END = lambda lid: CUE[lid] + D[lid]
def f(v): return f"{v:.3f}"

# ---- v2 cast from the series template
tsrc = open("/home/claude/golu_pipeline/gen_episode_template.py").read()
ns = {"math": math}
exec(tsrc[tsrc.index("COLS = ["):tsrc.index("def overlays():")], ns)
rg, GOLU, KIDS = ns["rg"], ns["GOLU"], ns["KIDS"]
FLAP = '<path d="M-12,-238 l-34,58 l52,-30z" fill="#ff9a5c"/><circle cx="0" cy="-236" r="13" fill="#ffd24a"/>'
assert FLAP in GOLU
GOLU = GOLU.replace(FLAP, FLAP + '<g transform="translate(-52,-220)"><ellipse cx="-17" cy="0" rx="17" ry="12" fill="#ffc51c" transform="rotate(-18 -17 0)"/><ellipse cx="17" cy="0" rx="17" ry="12" fill="#ffc51c" transform="rotate(18 17 0)"/><circle r="12" fill="#ffd24a" stroke="#e09400" stroke-width="3"/><circle cx="-4" cy="-4" r="4" fill="#fff6c0"/></g>')
BROWS = ('<path d="M-104,-460 q34,-22 64,-6" stroke="#5a78cf" stroke-width="9" fill="none" stroke-linecap="round"/>\n'
         '    <path d="M40,-466 q30,-16 64,6" stroke="#5a78cf" stroke-width="9" fill="none" stroke-linecap="round"/>')
assert BROWS in GOLU
GOLU = GOLU.replace(BROWS, '<g id="g-brow">' + BROWS + '</g><g id="g-worry" opacity="0"><path d="M-106,-450 q30,-4 62,-30" stroke="#5a78cf" stroke-width="10" fill="none" stroke-linecap="round"/><path d="M44,-480 q32,26 62,30" stroke="#5a78cf" stroke-width="10" fill="none" stroke-linecap="round"/></g>')
SMILE = '<path id="g-smile" d="M-92,-296 q30,34 62,4" stroke="#7a2140" stroke-width="8" fill="#d23a5e" stroke-linecap="round"/>'
assert SMILE in GOLU
GOLU = GOLU.replace(SMILE, '<g id="g-rest">' + SMILE + '<path id="g-frown" d="M-90,-278 q30,-24 58,-2" stroke="#7a2140" stroke-width="8" fill="none" stroke-linecap="round" opacity="0"/></g>')
F3D = tsrc[tsrc.index('<filter id="f3d"'):tsrc.index('</filter>') + len('</filter>')]
SRC11 = "/home/claude/src/e11/src_Ep011_scared_of_dark"
MITHU = open(f"{SRC11}/mithu_src.txt").read()
# Mithu's 14th hat: the teddy's BLUE BOW (block, sand, leaf, sock, web puff, feather, pom-pom, carrot, star, mitten, petal, peacock feather, snowflake, bow)
def bow_shape(s=1.0):
    return (f'<g transform="scale({s})"><path d="M0,0 C-20,-34 -66,-40 -70,-6 C-72,26 -26,26 0,0Z" fill="#4a8fe0"/><path d="M0,0 C20,-34 66,-40 70,-6 C72,26 26,26 0,0Z" fill="#4a8fe0"/>'
            '<path d="M-6,6 l-22,40 l16,-4 l6,14 l8,-44z M6,6 l22,40 l-16,-4 l-6,14 l-8,-44z" fill="#2a62b8"/>'
            '<ellipse cx="-40" cy="-12" rx="18" ry="7" fill="#bfe0ff" opacity=".7" transform="rotate(-20 -40 -12)"/><ellipse cx="38" cy="-14" rx="16" ry="6" fill="#bfe0ff" opacity=".6" transform="rotate(20 38 -14)"/>'
            '<circle r="15" fill="#2a62b8"/><circle cx="-4" cy="-5" r="5" fill="#9fd0ff"/></g>')
HAT = f'<g id="m-hat" opacity="0"><g transform="translate(14,-252) rotate(-8)">{bow_shape(1.05)}</g></g>'
MITHU = MITHU.replace('<g id="m-beak">', HAT + '<g id="m-beak">', 1)
assert MITHU.count('id="m-hat"') == 1
BUNNY = open(f"{SRC11}/bunny_v2.svg.txt").read()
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
    rg("gTed", [(0, "#f2c58e"), (.55, "#c98a4e"), (1, "#8f5a2c")], "38%", "30%", "75%"),
    rg("gTedIn", [(0, "#ffe6c8"), (1, "#f0c08c")], "45%", "40%", "70%"),
    rg("gNL", [(0, "#fff3b0"), (.35, "#ffd86a88"), (1, "#ffc04a00")], "50%", "50%", "50%"),
    rg("gStar", [(0, "#fffbe0"), (.5, "#ffd23f"), (1, "#f0a000")], "40%", "35%", "70%"),
    rg("gMoon", [(0, "#fffbe6"), (.7, "#fff0b0"), (1, "#f2d77a")], "40%", "35%", "70%"),
    rg("gLamp", [(0, "#fff4c8"), (.5, "#ffe08a55"), (1, "#ffe08a00")], "50%", "50%", "50%"),
    rg("gPlate", [(0, "#ffffff"), (.7, "#eef4ff"), (1, "#c9d6ee")], "45%", "35%", "70%"),
    rg("gBisc", [(0, "#ffe7b0"), (.6, "#f2c26a"), (1, "#c98a3a")], "40%", "35%", "70%"),
    rg("gLeaf", [(0, "#b8ff8a"), (1, "#3f9a22")], "40%", "30%", "75%"),
    lg("gCarrot", [(0, "#ffb05a"), (.55, "#ff8a2a"), (1, "#e0601a")]),
    lg("gWall", [(0, "#ffefdc"), (.7, "#ffe0c4"), (1, "#ffd2ae")]),
    lg("gWin", [(0, "#2d3f8e"), (.55, "#5b6fb8"), (1, "#f2a89a")]),
    lg("gFloor", [(0, "#eebb85"), (1, "#d99a5f")]),
    lg("gWood", [(0, "#d99a5b"), (1, "#a8693a")]),
    lg("gCurt", [(0, "#cbbcff"), (1, "#9c86f0")]),
    '<filter id="fblur" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="4"/></filter>',
])
ka, kb = KIDS[KIDS.index('<g id="kidA"'):KIDS.index('<g id="kidB"')], KIDS[KIDS.index('<g id="kidB"'):]
ka = ka.replace(' transform="translate(150,1880) scale(.78)"', '')
kb = kb.replace(' transform="translate(930,1880) scale(.78)"', '')

# ---- layout (scene coords; the scene group is translate(0,-200))
GX, GY, GS = 455, 1846, .68
KS = .46
PARI, CHINTU = (78, 1852), (196, 1858)
TED = (676, 1800); TS = .82                 # teddy sits on the rug between Golu and Bunny
BUN = (862, 1848); BS = .5
MI = (712, 1212); MS = .62                  # Mithu on the wall shelf (mirrored, faces left)
HAT_W = (MI[0] - 14 * MS, MI[1] - 252 * MS)
BOW_W = (TED[0], TED[1] - 8 * TS)            # teddy's bow in scene coords
CAR = (764, 1818); PLT = (660, 1892)          # carrot (left of the teddy), biscuit plate (in front)

WORDS = [
    ("wMine", "मेरा टेडी!", "My teddy!", "#c2185b", "#1565c0"),
    ("wHat", "टोपी!", "Hat!", "#1e63d6", "#c2185b"),
    ("wSad", "उदास", "Sad", "#5c4bb8", "#1565c0"),
    ("wShare", "बाँटना", "Sharing", "#e65100", "#1565c0"),
    ("wCarrot", "गाजर", "Carrot", "#e65100", "#1565c0"),
    ("wBisc", "बिस्कुट", "Biscuits", "#a0522d", "#1565c0"),
    ("wPlay", "मिलकर खेलो", "Play together!", "#2e7d32", "#1565c0"),
    ("wMoral", "मिलकर खेलें, ज़्यादा मज़ा!", "When we share, it's more fun!", "#d81b60", "#1565c0"),
    ("wYou", "तुम किसके साथ बाँटोगे?", "Who will you share with?", "#6a1fc2", "#1565c0"),
    ("wBye", "कल फिर मिलेंगे!", "See you tomorrow!", "#6a1fc2", "#1565c0"),
    ("wOurs", "हमारा टेडी!", "Our teddy!", "#c2185b", "#1565c0"),
]
def overlays():
    w = '<div class="badge">गोलू की कहानियाँ #6 · Golu\'s Stories</div>'
    for i, hi, en, hc, ec in WORDS:
        w += f'<div class="word" id="{i}"><div class="hi" style="color:{hc}">{hi}</div><div class="en" style="color:{ec}">{en}</div></div>'
    return w

J = []
def tl(s): J.append(s)
def word_in(i, t, punch=True):
    tl(f'tl.fromTo("#{i}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.35,ease:"back.out(1.5)",immediateRender:false}},{f(t)});')
    if punch: tl(f'tl.fromTo("#punch",{{scale:1}},{{scale:1.04,duration:.15,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def word_out(i, t): tl(f'tl.to("#{i}",{{opacity:0,scale:.6,duration:.18,ease:"power2.in"}},{f(t)});')
def card(i, t0, t1, punch=True): word_in(i, t0, punch); word_out(i, t1 - .18)
def happy(t0, t1):
    tl(f'tl.set("#g-eyes",{{opacity:0}},{f(t0)}); tl.set("#g-happy",{{opacity:1}},{f(t0)}); tl.set("#g-eyes",{{opacity:1}},{f(t1)}); tl.set("#g-happy",{{opacity:0}},{f(t1)});')
def bhappy(t0, t1):
    tl(f'tl.set("#b-eyes",{{opacity:0}},{f(t0)}); tl.set("#b-happy",{{opacity:1}},{f(t0)}); tl.set("#b-eyes",{{opacity:1}},{f(t1)}); tl.set("#b-happy",{{opacity:0}},{f(t1)});')
def look(x, t, y=0): tl(f'tl.to("#gwrap .pup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def blook(x, t, y=0): tl(f'tl.to(".bpup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def trunk(rot, t, d=.25, ease="back.out(2)"): tl(f'tl.to("#g-trunk",{{rotation:{rot},svgOrigin:"0 -352",duration:{d},ease:"{ease}"}},{f(t)});')
def mithu_talk(t, dur):
    n = max(1, int(round(dur / 0.5)))
    tl(f'tl.to("#m-head",{{rotation:-10,svgOrigin:"18 -140",duration:.25,yoyo:true,repeat:{2*n-1},ease:"sine.inOut"}},{f(t)});')
    tl(f'tl.to("#m-jaw",{{y:8,duration:.125,yoyo:true,repeat:{4*n-1}}},{f(t)});')
    tl(f'tl.to("#m-all",{{y:-24,duration:.25,yoyo:true,repeat:{2*n-1},ease:"power2.out"}},{f(t)});')
def kids_talk(t, dur):
    for k, d in (("A", 0), ("B", .1)):
        n = int(dur / .11)
        tl(f'tl.set("#kid{k} .ksmile",{{opacity:0}},{f(t+d)});')
        for j in range(n):
            big = j % 2 == 0
            tl(f'tl.set("#kid{k} .kmouth",{{opacity:{1 if big else 0}}},{f(t+d+j*.11)}); tl.set("#kid{k} .ksmall",{{opacity:{0 if big else 1}}},{f(t+d+j*.11)});')
        tl(f'tl.set("#kid{k} .kmouth",{{opacity:0}},{f(t+d+n*.11)}); tl.set("#kid{k} .ksmall",{{opacity:0}},{f(t+d+n*.11)}); tl.set("#kid{k} .ksmile",{{opacity:1}},{f(t+d+n*.11)});')
def kids_cheer(t, hold=.8):
    for k, d in (("A", 0), ("B", .07)):
        tl(f'tl.to("#k{k}-armL",{{rotation:80,duration:.18,ease:"back.out(2)"}},{f(t+d)}); tl.to("#k{k}-armR",{{rotation:-80,duration:.18,ease:"back.out(2)"}},{f(t+d+.05)});')
        tl(f'tl.to("#k{k}-armL",{{rotation:0,duration:.3,ease:"power2.inOut"}},{f(t+d+hold)}); tl.to("#k{k}-armR",{{rotation:0,duration:.3,ease:"power2.inOut"}},{f(t+d+hold+.06)});')
def kid_wave(k, t, hold):
    arm = f"#k{k}-armR"
    tl(f'tl.to("{arm}",{{rotation:-115,duration:.2,ease:"back.out(2)"}},{f(t)}); tl.to("{arm}",{{rotation:-95,duration:.15,yoyo:true,repeat:3,ease:"sine.inOut"}},{f(t+.2)}); tl.to("{arm}",{{rotation:0,duration:.3}},{f(t+hold)});')
# Golu arms: RIGHT arm (toward the teddy) rises with NEGATIVE rotation about 128 -226
def garm(side, rot, t, d=.25, ease="back.out(2)"):
    sel, o = ("#g-armR", "128 -226") if side == "R" else ("#g-armL", "-128 -226")
    tl(f'tl.to("{sel}",{{rotation:{rot},svgOrigin:"{o}",duration:{d},ease:"{ease}"}},{f(t)});')
def barm(side, rot, t, d=.22, ease="back.out(2)"):
    sel, o = ("#b-armL", "-60 -148") if side == "L" else ("#b-armR", "60 -148")
    tl(f'tl.to("{sel}",{{rotation:{rot},svgOrigin:"{o}",duration:{d},ease:"{ease}"}},{f(t)});')
def g_hop(t, h=26): tl(f'tl.fromTo("#rgolu",{{y:0}},{{y:{-h},duration:.16,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def g_squash(t, amt=.1): tl(f'tl.fromTo("#rgolu",{{scaleX:1,scaleY:1}},{{scaleX:{1+amt},scaleY:{1-amt},svgOrigin:"0 0",duration:.1,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def b_hop(t, h=40, d=.18): tl(f'tl.fromTo("#rbunny",{{y:0}},{{y:{-h},duration:{d},yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def bunny_cheer(t, hold=.8):
    barm("L", 120, t, .18); barm("R", -120, t + .06, .18)
    barm("L", 0, t + hold, .3, "power2.inOut"); barm("R", 0, t + hold + .06, .3, "power2.inOut")
def cam(t, s, x=0, y=0, d=.45, ease="power2.inOut"):
    tl(f'tl.to("#cam",{{scale:{s},x:{x},y:{y},duration:{d},ease:"{ease}"}},{f(t)});')
def ears(t, a, d=.3):
    tl(f'tl.to("#g-ear",{{rotation:{-a},duration:{d},ease:"power2.out"}},{f(t)}); tl.to("#g-ear2",{{rotation:{a},duration:{d+.05},ease:"power2.out"}},{f(t+.06)});')
def tfr(x, y, r=0, s=1.0): return f"translate({x:.1f},{y:.1f}) rotate({r:.1f}) scale({s:.3f})"
def fly(sel, t, p0, p1, r0, r1, s0, s1, d=.6, lift=150):
    mid = ((p0[0] + p1[0]) / 2, min(p0[1], p1[1]) - lift)
    tl(f'tl.set("{sel}",{{opacity:1}},{f(t)});')
    tl(f'tl.fromTo("{sel}",{{attr:{{transform:"{tfr(*p0, r0, s0)}"}}}},{{attr:{{transform:"{tfr(*mid, (r0+r1)/2, (s0+s1)/2)}"}},duration:{d/2},ease:"power2.out",immediateRender:false}},{f(t)});')
    tl(f'tl.fromTo("{sel}",{{attr:{{transform:"{tfr(*mid, (r0+r1)/2, (s0+s1)/2)}"}}}},{{attr:{{transform:"{tfr(*p1, r1, s1)}"}},duration:{d/2},ease:"power2.in",immediateRender:false}},{f(t+d/2)});')
    tl(f'tl.set("{sel}",{{opacity:0}},{f(t+d)});')

def build():
    tl('gsap.set(".word",{opacity:0,scale:.3}); gsap.set(".conf",{opacity:0}); gsap.set("#stars",{opacity:0}); gsap.set("#speedv",{opacity:0}); gsap.set(".heart",{opacity:0}); gsap.set("#bowf",{opacity:0}); gsap.set("#carrot",{opacity:0}); gsap.set("#plate",{opacity:0});')
    tl('gsap.set("#g-trunk",{svgOrigin:"0 -352",rotation:-30}); gsap.set("#g-ear",{svgOrigin:"-90 -380"}); gsap.set("#g-ear2",{svgOrigin:"90 -380"});')
    tl('gsap.set("#kA-armL",{svgOrigin:"-62 -230"}); gsap.set("#kA-armR",{svgOrigin:"62 -230"}); gsap.set("#kB-armL",{svgOrigin:"-60 -232"}); gsap.set("#kB-armR",{svgOrigin:"60 -232"});')
    tl('gsap.set("#b-earL",{svgOrigin:"-40 -300"}); gsap.set("#b-earR",{svgOrigin:"44 -300"});')
    tl('gsap.set("#gwrap .pup",{x:12,y:4}); gsap.set(".bpup",{x:-10,y:4}); gsap.set("#cam",{transformOrigin:"0px 0px"});')
    # frame-1 pose: Golu's right arm and Bunny's left paw both reach for the teddy
    tl('gsap.set("#g-armR",{rotation:-62,svgOrigin:"128 -226"}); gsap.set("#b-armL",{rotation:62,svgOrigin:"-60 -148"});')
    nb = int(DUR / BEAT)
    tl(f'tl.to("#g-body",{{scaleY:.955,scaleX:1.022,svgOrigin:"0 0",duration:{BEAT/2},yoyo:true,repeat:{nb*2-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#g-head",{{y:9,rotation:2,svgOrigin:"0 -240",duration:{BEAT/2},yoyo:true,repeat:{nb*2-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#kA",{{y:-8,duration:{BEAT/2},yoyo:true,repeat:{nb*2-3},ease:"sine.inOut"}},0.1);')
    tl(f'tl.to("#kB",{{y:-7,duration:{BEAT/2},yoyo:true,repeat:{nb*2-3},ease:"sine.inOut"}},0.33);')
    tl(f'tl.to("#kA-head",{{rotation:4,svgOrigin:"0 -250",duration:{BEAT},yoyo:true,repeat:{nb-3},ease:"sine.inOut"}},0.2);')
    tl(f'tl.to("#kB-head",{{rotation:-4,svgOrigin:"0 -250",duration:{BEAT},yoyo:true,repeat:{nb-3},ease:"sine.inOut"}},0.45);')
    tl(f'tl.to("#m-wing",{{rotation:-6,svgOrigin:"-24 -140",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#b-head",{{rotation:3,svgOrigin:"0 -150",duration:{BEAT},yoyo:true,repeat:{nb-3},ease:"sine.inOut"}},0.15);')
    tl(f'tl.to("#twinkle",{{opacity:.4,duration:.75,yoyo:true,repeat:{int(DUR/.75)-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#nlglow",{{opacity:.55,duration:1.0,yoyo:true,repeat:{int(DUR/1.0)-1},ease:"sine.inOut"}},0);')
    for k in range(int(DUR / 3)):
        t = 2.6 + k * 3.0
        if t > DUR - 1.5: break
        if T["boing"] - .5 < t < T["idea"] + 1.0: continue
        tl(f'tl.fromTo("#g-ear",{{rotation:0}},{{rotation:-8,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{t:.2f}); tl.fromTo("#g-ear2",{{rotation:0}},{{rotation:8,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{t+.12:.2f});')
    # ===== HOOK: both on the teddy, "मेरा टेडी!" / "नहीं, मेरा टेडी!", a little tug, BOING
    tl('tl.set("#wMine",{opacity:1,scale:.9},0); tl.to("#wMine",{scale:1,duration:.3,ease:"back.out(3)"},0.02);')
    look(16, 0.1, 10); blook(-16, 0.1, 10)
    tug = END("h2") - CUE["h1"]
    tl(f'tl.fromTo("#tedi",{{x:0}},{{x:-12,duration:.18,yoyo:true,repeat:{max(1, int(tug/.18))},ease:"sine.inOut",immediateRender:false}},{f(CUE["h1"]+.1)});')
    b_hop(CUE["h2"], 26); g_squash(CUE["h1"], .06)
    word_out("wMine", T["boing"] + .1)
    bo = T["boing"]
    tl(f'tl.set("#tbow",{{opacity:0}},{f(bo)});')
    fly("#bowf", bo, BOW_W, HAT_W, 0, 352, TS, 1.05 * MS, .6, 190)
    tl(f'tl.fromTo("#punch",{{scale:1}},{{scale:1.05,duration:.15,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(bo)});')
    # both let go (arms fly back with surprise), eyes follow the bow up to Mithu
    garm("R", 0, bo + .05, .3, "back.out(2.5)"); barm("L", 0, bo + .08, .3, "back.out(2.5)")
    g_hop(bo + .05, 18); b_hop(bo + .08, 22)
    look(14, bo + .1, -26); blook(-22, bo + .1, -26)
    # teddy topples gently onto its back (inner group, pivot at its seat)
    tp = T["topple"]
    tl(f'tl.to("#tedr",{{rotation:-78,svgOrigin:"0 70",duration:.5,ease:"bounce.out"}},{f(tp+.35)});')
    bl = T["bow_land"]
    tl(f'tl.set("#m-hat",{{opacity:1}},{f(bl)});')
    tl(f'tl.fromTo("#m-all",{{scaleY:1}},{{scaleY:.86,svgOrigin:"0 0",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(bl)});')
    tl(f'tl.set("#stars",{{opacity:1}},{f(bl)}); tl.fromTo("#starsR",{{rotation:0}},{{rotation:200,svgOrigin:"{HAT_W[0]:.0f} {HAT_W[1]-10:.0f}",duration:1.0,ease:"none",immediateRender:false}},{f(bl)}); tl.set("#stars",{{opacity:0}},{f(bl+1.0)});')
    card("wHat", CUE["m1"], END("m2") + .15); mithu_talk(CUE["m1"], D["m1"]); mithu_talk(CUE["m2"], D["m2"])
    tl(f'tl.to(".mpup",{{x:-6,y:4,duration:.2}},{f(CUE["m1"])});')
    # ===== SAD: the teddy lies there; ears droop, worried brows, frown (g-rest), Bunny sad
    sd = T["sad"]; sad_end = T["idea"]
    look(16, sd, 22); blook(-18, sd, 22)
    tl(f'tl.set("#g-brow",{{opacity:0}},{f(sd)}); tl.set("#g-worry",{{opacity:1}},{f(sd)}); tl.set("#g-smile",{{opacity:0}},{f(sd)}); tl.set("#g-frown",{{opacity:1}},{f(sd)});')
    tl(f'tl.set("#g-brow",{{opacity:1}},{f(sad_end)}); tl.set("#g-worry",{{opacity:0}},{f(sad_end)}); tl.set("#g-smile",{{opacity:1}},{f(sad_end)}); tl.set("#g-frown",{{opacity:0}},{f(sad_end)});')
    ears(sd, -14, .45); trunk(-8, sd, .5, "power2.out")
    bs = CUE["s2"] - .1
    tl(f'tl.set("#b-smile",{{opacity:0}},{f(bs)}); tl.set("#b-sad",{{opacity:1}},{f(bs)}); tl.set("#b-smile",{{opacity:1}},{f(sad_end)}); tl.set("#b-sad",{{opacity:0}},{f(sad_end)});')
    tl(f'tl.to("#b-earL",{{rotation:-28,duration:.45,ease:"power2.out"}},{f(bs)}); tl.to("#b-earR",{{rotation:30,duration:.5,ease:"power2.out"}},{f(bs+.08)});')
    card("wSad", CUE["s2"], END("s3") - .1)
    cam(CUE["s1"] - .1, 1.08, -45, -116, .6)            # gentle push onto the three of them
    # Golu sighs on s3
    tl(f'tl.to("#gwrap",{{scaleX:1.03,scaleY:.96,svgOrigin:"0 0",duration:.4,ease:"sine.inOut",yoyo:true,repeat:1}},{f(CUE["s3"])});')
    # s4: Bunny raises her paw and WAITS ("मैं भी खेलूँ?"), Golu looks at her
    pw = T["paw"]
    barm("R", -78, pw, .25); tl(f'tl.to("#b-armR",{{rotation:-66,svgOrigin:"60 -148",duration:.2,yoyo:true,repeat:3,ease:"sine.inOut"}},{f(pw+.3)});')
    tl(f'tl.to("#b-earL",{{rotation:-8,duration:.3}},{f(pw)}); tl.to("#b-earR",{{rotation:10,duration:.3}},{f(pw+.06)});')
    blook(-18, pw, -4); look(22, pw + .1, -6)
    cam(T["think"], 1.0, 0, 0, .55)
    # thinking pause: Golu looks from Bunny to the teddy, trunk to chin
    look(18, T["think"] + .2, 20); look(24, T["think"] + .7, -4); trunk(-62, T["think"] + .1, .4, "sine.inOut")
    # ===== IDEA: ears flap up, hop, happy; Golu sets the teddy upright
    ide = T["idea"]
    barm("R", 0, ide, .3, "power2.inOut")
    tl(f'tl.to("#b-earL",{{rotation:0,duration:.35,ease:"back.out(2.5)"}},{f(ide)}); tl.to("#b-earR",{{rotation:0,duration:.35,ease:"back.out(2.5)"}},{f(ide+.07)});')
    g_squash(ide - .08, .1); g_hop(ide + .02, 34)
    tl(f'tl.to("#g-ear",{{rotation:-20,duration:.15,ease:"back.out(3)"}},{f(ide)}); tl.to("#g-ear2",{{rotation:20,duration:.17,ease:"back.out(3)"}},{f(ide+.05)}); tl.to("#g-ear",{{rotation:0,duration:.3}},{f(ide+.6)}); tl.to("#g-ear2",{{rotation:0,duration:.3}},{f(ide+.66)});')
    happy(ide + .05, END("i1")); trunk(-30, ide, .3)
    tl(f'tl.fromTo("#bulbI",{{opacity:0,scale:.3}},{{opacity:1,scale:1,transformOrigin:"50% 50%",duration:.3,ease:"back.out(2)",immediateRender:false}},{f(ide)}); tl.to("#bulbI",{{opacity:0,duration:.25}},{f(END("i1")+.2)});')
    garm("R", -55, END("i1") - .2, .3); tl(f'tl.to("#tedr",{{rotation:0,svgOrigin:"0 70",duration:.45,ease:"back.out(2)"}},{f(END("i1")-.05)});')
    garm("R", 0, END("i1") + .45, .3, "power2.inOut")
    look(14, END("i1"), 10); blook(-14, END("i1"), 10)
    # SHARING x3 (Golu points with the trunk at the teddy, Mithu x2, kids)
    card("wShare", CUE["w1"], END("k1") + .15)
    trunk(30, CUE["w1"], .3); trunk(-30, END("w1") + .1, .35, "power2.inOut")
    mithu_talk(CUE["w2"], D["w2"])
    kids_talk(CUE["k1"], D["k1"]); kids_cheer(CUE["k1"], .9)
    tl(f'tl.to("#kidA .kpup, #kidB .kpup",{{x:8,duration:.2}},{f(CUE["k1"])});')
    # ===== CARROT: Bunny zooms off and back with a carrot, sets it by the teddy
    z = T["zoom"]
    tl(f'tl.to("#rbunny",{{x:260,duration:.16,ease:"power3.in"}},{f(z)}); tl.to("#rbunny",{{x:0,duration:.22,ease:"back.out(1.6)"}},{f(z+.2)});')
    tl(f'tl.set("#speedv",{{opacity:1}},{f(z)}); tl.to("#speedv",{{opacity:0,duration:.25}},{f(z+.4)});')
    tl(f'tl.fromTo("#carrot",{{opacity:0,scale:.2}},{{opacity:1,scale:1,transformOrigin:"50% 50%",duration:.3,ease:"back.out(2.2)",immediateRender:false}},{f(z+.38)});')
    card("wCarrot", CUE["b1"], END("b1") + .1)
    bhappy(CUE["b1"] - .05, END("b2") + .2); b_hop(CUE["b1"] + .1, 20)
    # Golu praises Bunny
    happy(CUE["b2"], END("b2") + .1); look(22, CUE["b2"], 0); garm("L", 70, CUE["b2"], .25); garm("L", 0, END("b2") + .2, .3, "power2.inOut")
    # ===== BISCUITS: a plate pops in front of the teddy
    pl = T["plate"]
    trunk(26, pl, .3)
    tl(f'tl.fromTo("#plate",{{opacity:0,scale:.2,y:-60}},{{opacity:1,scale:1,y:0,transformOrigin:"50% 50%",duration:.38,ease:"back.out(2)",immediateRender:false}},{f(pl+.1)});')
    trunk(-30, END("g1") + .1, .35, "power2.inOut")
    card("wBisc", CUE["g1"], END("g1") + .1); look(16, pl, 24)
    # ===== MITHU gives the bow back: bows, the bow drops onto the teddy
    bw = T["bow"]
    tl(f'tl.to("#mlean",{{rotation:-24,svgOrigin:"0 0",duration:.3,ease:"power2.out"}},{f(bw)}); tl.to("#mlean",{{rotation:0,svgOrigin:"0 0",duration:.4,ease:"back.out(2)"}},{f(bw+.75)});')
    tl(f'tl.set("#m-hat",{{opacity:0}},{f(bw+.15)});')
    fly("#bowf", bw + .15, HAT_W, BOW_W, -8, -360, 1.05 * MS, TS, .5, 40)
    tl(f'tl.set("#tbow",{{opacity:1}},{f(bw+.65)}); tl.fromTo("#tedi",{{scale:1}},{{scale:1.1,svgOrigin:"0 20",duration:.12,yoyo:true,repeat:1,immediateRender:false}},{f(bw+.65)});')
    mithu_talk(CUE["m3"], D["m3"]); look(10, bw, -30); blook(-10, bw, -30)
    # ===== PICNIC play beat: pretend-feeding, giggles, hearts, everyone sways
    pc = T["picnic"]
    look(14, pc, 18); blook(-14, pc, 18)
    tl(f'tl.to("#carrot",{{rotation:-24,transformOrigin:"50% 50%",duration:.3,yoyo:true,repeat:3,ease:"sine.inOut"}},{f(pc)});')
    tl(f'tl.fromTo("#tedi",{{rotation:0}},{{rotation:6,svgOrigin:"0 60",duration:.3,yoyo:true,repeat:5,ease:"sine.inOut",immediateRender:false}},{f(pc+.2)});')
    happy(pc + .1, T["picnic_end"] + .3); bhappy(pc + .2, T["picnic_end"] + .3)
    garm("R", -50, pc + .1, .3); barm("L", 55, pc + .2, .3)
    for k in range(5):
        tl(f'tl.fromTo("#ht{k}",{{opacity:0,y:20,scale:.4}},{{opacity:1,y:-90,scale:1,transformOrigin:"50% 50%",duration:.7,ease:"power2.out",immediateRender:false}},{f(pc+.3+k*.32)}); tl.to("#ht{k}",{{opacity:0,duration:.25}},{f(pc+1.0+k*.32)});')
    card("wPlay", CUE["k2"], END("k2") + .15)
    kids_talk(CUE["k2"], D["k2"]); kids_cheer(CUE["k2"] + .1, 1.0)
    # ===== LESSON: hug the teddy together, then the kids say it in English + confetti
    m = T["moral"]
    garm("R", -58, m, .25); barm("L", 64, m + .05, .25)
    tl(f'tl.fromTo("#tedi",{{scale:1}},{{scale:.9,svgOrigin:"0 40",duration:.22,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(m+.3)});')
    happy(m + .2, END("l2")); bhappy(m + .25, END("l2"))
    word_in("wMoral", m); word_out("wMoral", END("l2") + .3)
    tl(f'tl.fromTo("#wMoral .en",{{opacity:0}},{{opacity:1,duration:.25,immediateRender:false}},{f(CUE["l2"])});')
    tl(f'tl.fromTo("#wMoral .en",{{scale:1}},{{scale:1.12,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{f(CUE["l2"])});')
    kids_talk(CUE["l2"], D["l2"]); kids_cheer(CUE["l2"], 1.1); bunny_cheer(CUE["l2"] + .1, 1.0); b_hop(CUE["l2"] + .1, 28)
    garm("R", 0, CUE["l2"], .3, "power2.inOut")
    random.seed(21)
    for k in range(30):
        x0 = random.uniform(80, 1000); dly = random.uniform(0, .9); rot = random.uniform(-540, 540)
        tl(f'tl.fromTo("#cf{k}",{{x:{x0:.0f},y:700,rotation:0,opacity:1}},{{x:{x0 + random.uniform(-120,120):.0f},y:{random.uniform(1500,1900):.0f},rotation:{rot:.0f},duration:2.2,ease:"power1.in",immediateRender:false}},{f(CUE["l2"]+dly)}); tl.set("#cf{k}",{{opacity:0}},{f(CUE["l2"]+dly+2.2)});')
    # ===== YOU? Golu leans to camera, push-in, 1 s pause
    y0 = T["you"]
    cam(y0 - .15, 1.22, -125, -400, .5)
    look(0, y0, 6); blook(0, y0, 6)
    tl(f'tl.to("#rgolu",{{rotation:-4,svgOrigin:"0 0",duration:.35,ease:"power2.out"}},{f(y0)}); tl.to("#rgolu",{{rotation:0,svgOrigin:"0 0",duration:.35}},{f(T["bye"]-.3)});')
    tl(f'tl.to("#carrot",{{opacity:0,duration:.3}},{f(y0)}); tl.to("#plate",{{opacity:0,duration:.3}},{f(y0)});')
    card("wYou", y0, T["bye"] - .05)
    trunk(-46, T["pause"], .4, "sine.inOut")
    # ===== BYE + loop pose
    by = T["bye"]
    cam(by - .1, 1.0, 0, 0, .45)
    word_in("wBye", by); word_out("wBye", T["loop"])
    happy(by + .05, END("e2") + .2)
    tl(f'tl.to("#g-trunk",{{rotation:-80,svgOrigin:"0 -352",duration:.25,yoyo:true,repeat:3,ease:"sine.inOut"}},{f(by+.1)}); tl.to("#g-trunk",{{rotation:-30,svgOrigin:"0 -352",duration:.3}},{f(by+1.15)});')
    kids_talk(CUE["e3"], D["e3"]); kid_wave("A", CUE["e3"], 1.0); kid_wave("B", CUE["e3"] + .08, 1.0)
    barm("R", -120, CUE["e3"], .2); barm("R", 0, CUE["e3"] + .9, .3, "power2.inOut")
    lp = T["loop"]
    garm("R", -62, lp, .35, "power2.inOut"); barm("L", 62, lp + .05, .35, "power2.inOut")
    look(12, lp, 4); blook(-10, lp, 4)
    tl(f'tl.to("#gwrap .pup",{{x:16,y:10,duration:.2}},{f(DUR-.35)}); tl.to(".bpup",{{x:-16,y:10,duration:.2}},{f(DUR-.35)});')
    word_in("wOurs", lp + .05, False); word_out("wOurs", DUR - .5)
    tl(f'tl.fromTo("#wMine",{{opacity:0,scale:.6}},{{opacity:1,scale:.9,duration:.25,ease:"power2.out",immediateRender:false}},{DUR-.28:.2f});')
    # blinks (offset)
    t = 2.9
    while t < DUR - 1:
        tl(f'tl.to("#gwrap .pup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t)});')
        tl(f'tl.to("#kidA .kpup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t+1.1)});')
        tl(f'tl.to("#kidB .kpup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t+.6)});')
        tl(f'tl.to(".mpup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t+1.9)});')
        tl(f'tl.to(".bpup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t+1.5)});')
        t += 3.2
    # lip-sync: pre-drawn mouths toggled by opacity; the rest wrappers hold smile/frown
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
    lipsync(lips["bunny"], "#b-mouth", "#b-rest", "0 -204", [0, .55, .8, 1.05])

# ---------------- set: Golu's playroom on a WINTER EVENING (Ep8/Ep11 set, dusk window, lamp ON) ----------------
def room():
    planks = "".join(f'<rect x="0" y="{y}" width="1080" height="4" fill="#c88a52" opacity=".45"/>' for y in range(1560, 1920, 70))
    seams = "".join(f'<rect x="{(i*263 + (y//70)*131) % 1080}" y="{y}" width="4" height="70" fill="#c88a52" opacity=".4"/>' for y in range(1500, 1920, 70) for i in range(4))
    stars = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffffff"/>' for x, y, r in ((110, 780, 4), (170, 850, 3), (330, 770, 3), (140, 920, 3), (250, 800, 2)))
    win = ('<g transform="translate(0,150)"><rect x="60" y="720" width="330" height="380" rx="28" fill="url(#gWood)"/><rect x="78" y="738" width="294" height="344" rx="18" fill="url(#gWin)"/>'
           f'<g clip-path="url(#clipWin)"><g id="twinkle">{stars}</g><circle cx="290" cy="830" r="70" fill="#fff6c0" opacity=".18"/><circle cx="290" cy="830" r="44" fill="url(#gMoon)"/><circle cx="310" cy="818" r="38" fill="#3d4f9c"/>'
           '<g filter="url(#fblur)"><path d="M78,1060 L120,1010 L170,1040 L170,1082 L78,1082Z" fill="#7a5a9a" opacity=".7"/><path d="M200,1082 L200,1030 L250,990 L300,1030 L300,1082Z" fill="#7a5a9a" opacity=".7"/></g></g>'
           '<rect x="219" y="738" width="12" height="344" fill="url(#gWood)"/><rect x="78" y="902" width="294" height="12" fill="url(#gWood)"/>'
           '<path d="M52,712 Q130,820 100,1110 L44,1110 Z" fill="url(#gCurt)"/><path d="M398,712 Q320,820 350,1110 L406,1110 Z" fill="url(#gCurt)"/>'
           '<rect x="36" y="696" width="378" height="24" rx="12" fill="#7b5cd6"/><rect x="50" y="1098" width="350" height="22" rx="11" fill="url(#gWood)"/></g>')
    flags = "".join(f'<path d="M{x},676 l30,0 l-15,40z" fill="{c}"/>' for x, c in zip(range(470, 1080, 52), ["#ff5a4e", "#ffc51c", "#4a8fe0", "#47c46a", "#ff8fb3", "#ff8a3d"] * 3))
    bunting = f'<g transform="translate(0,150)"><path d="M455,672 Q760,700 1080,668" stroke="#a8693a" stroke-width="4" fill="none"/>{flags}</g>'
    rug = ('<g id="rug"><ellipse cx="540" cy="1838" rx="540" ry="86" fill="#3fa79b"/><ellipse cx="540" cy="1834" rx="510" ry="74" fill="#5fc4b8"/>'
           '<ellipse cx="540" cy="1834" rx="420" ry="56" fill="none" stroke="#9fe3da" stroke-width="8" stroke-dasharray="20 14"/></g>')
    lamp = ('<g transform="translate(0,150)"><circle id="lampglow" cx="560" cy="1000" r="190" fill="url(#gLamp)" opacity=".75"/>'
            '<rect x="553" y="880" width="14" height="70" fill="#a8693a"/><path d="M510,880 L610,880 L585,820 L535,820Z" fill="#ffd36a"/>'
            '<ellipse cx="560" cy="884" rx="30" ry="9" fill="#fffbe0"/><path d="M518,872 L602,872" stroke="#ffe9a8" stroke-width="5"/></g>')
    star = "M0,-46 L13,-16 L45,-14 L20,6 L28,38 L0,20 L-28,38 L-20,6 L-45,-14 L-13,-16Z"
    shelf = ('<g><rect x="600" y="1212" width="380" height="22" rx="8" fill="url(#gWood)"/><path d="M630,1234 l18,34 M950,1234 l-18,34" stroke="#a8693a" stroke-width="10" stroke-linecap="round"/>'
             '<circle id="nlglow" cx="895" cy="1170" r="110" fill="url(#gNL)" opacity=".3" style="mix-blend-mode:screen"/>'
             f'<g transform="translate(895,1162)"><rect x="-26" y="34" width="52" height="16" rx="6" fill="#7b5cd6"/><g><path d="{star}" fill="url(#gStar)" stroke="#f0a000" stroke-width="3"/>'
             '<circle cx="-8" cy="-10" r="4" fill="#3a2a55"/><circle cx="8" cy="-10" r="4" fill="#3a2a55"/><path d="M-9,4 q9,8 18,0" stroke="#3a2a55" stroke-width="3" fill="none" stroke-linecap="round"/></g></g></g>')
    blocks = ('<g transform="translate(1000,1560)"><rect x="-40" y="-60" width="64" height="60" rx="12" fill="#ff8a3d"/><rect x="-24" y="-112" width="52" height="52" rx="10" fill="#4a8fe0"/>'
              '<rect x="-30" y="-52" width="24" height="10" rx="5" fill="#ffffff" opacity=".4"/></g>')
    return (f'<rect width="1080" height="1500" fill="url(#gWall)"/>'
            '<g opacity=".18">' + "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="#ff9f6b"/>' for x in range(40, 1080, 110) for y in range(120, 1480, 110)) + '</g>'
            f'{win}{bunting}{lamp}{shelf}'
            '<rect x="0" y="1488" width="1080" height="22" fill="#f3c9a0"/>'
            f'<rect x="0" y="1508" width="1080" height="412" fill="url(#gFloor)"/>{planks}{seams}{blocks}{rug}')
def teddy():
    return (f'<g transform="translate({TED[0]},{TED[1]}) scale({TS})"><ellipse cx="0" cy="74" rx="70" ry="14" fill="#2a1a10" opacity=".18"/><g id="tedi"><g id="tedr"><g filter="url(#f3d)">'
            '<ellipse cx="-34" cy="66" rx="22" ry="16" fill="url(#gTed)"/><ellipse cx="34" cy="66" rx="22" ry="16" fill="url(#gTed)"/>'
            '<ellipse cx="-44" cy="10" rx="16" ry="26" fill="url(#gTed)" transform="rotate(30 -44 10)"/><ellipse cx="44" cy="10" rx="16" ry="26" fill="url(#gTed)" transform="rotate(-30 44 10)"/>'
            '<ellipse cx="0" cy="24" rx="46" ry="50" fill="url(#gTed)"/><ellipse cx="0" cy="30" rx="26" ry="28" fill="url(#gTedIn)"/>'
            '<circle cx="-30" cy="-84" r="17" fill="url(#gTed)"/><circle cx="30" cy="-84" r="17" fill="url(#gTed)"/><circle cx="-30" cy="-84" r="8" fill="#f0c08c"/><circle cx="30" cy="-84" r="8" fill="#f0c08c"/>'
            '<circle cx="0" cy="-50" r="42" fill="url(#gTed)"/><ellipse cx="0" cy="-36" rx="19" ry="14" fill="url(#gTedIn)"/><ellipse cx="0" cy="-42" rx="7" ry="5" fill="#4a2a14"/>'
            '<circle cx="-15" cy="-58" r="5" fill="#2a1a10"/><circle cx="15" cy="-58" r="5" fill="#2a1a10"/><circle cx="-13" cy="-60" r="1.8" fill="#fff"/><circle cx="17" cy="-60" r="1.8" fill="#fff"/>'
            '<path d="M-6,-32 q6,6 12,0" stroke="#4a2a14" stroke-width="3" fill="none" stroke-linecap="round"/></g>'
            f'<g id="tbow" transform="translate(0,-8)">{bow_shape(.42)}</g></g></g></g>')
def carrot():
    return (f'<g transform="translate({CAR[0]},{CAR[1]})"><g id="carrot"><g transform="rotate(-80) scale(.9)">'
            '<path d="M-58,-14 Q-62,0 -58,14 L44,4 Q52,0 44,-4Z" fill="url(#gCarrot)"/>'
            '<path d="M-36,-10 l6,8 M-12,-8 l6,8 M12,-6 l5,6" stroke="#d8641a" stroke-width="4" stroke-linecap="round" opacity=".6"/>'
            '<path d="M-58,0 q-30,-30 -40,-14 M-58,0 q-36,4 -40,18 M-58,0 q-24,-40 -16,-44" stroke="url(#gLeaf)" stroke-width="10" fill="none" stroke-linecap="round"/>'
            '<path d="M-48,-8 L30,-3" stroke="#ffd2a0" stroke-width="4" stroke-linecap="round" opacity=".7"/></g></g></g>')
def plate():
    bis = "".join(f'<g transform="translate({x},{y})"><circle r="24" fill="url(#gBisc)"/><circle r="17" fill="none" stroke="#c98a3a" stroke-width="2" stroke-dasharray="4 5" opacity=".7"/>'
                  '<circle cx="-6" cy="-5" r="2.5" fill="#b0702a"/><circle cx="6" cy="3" r="2.5" fill="#b0702a"/><circle cx="-2" cy="8" r="2" fill="#b0702a"/><ellipse cx="-8" cy="-10" rx="8" ry="4" fill="#fff6d8" opacity=".6"/></g>'
                  for x, y in ((-36, -6), (36, -6), (0, -20)))
    return (f'<g transform="translate({PLT[0]},{PLT[1]})"><g id="plate"><ellipse cx="0" cy="10" rx="96" ry="26" fill="#2a1a10" opacity=".15"/>'
            '<ellipse cx="0" cy="0" rx="92" ry="28" fill="url(#gPlate)"/><ellipse cx="0" cy="-2" rx="66" ry="17" fill="#ffffff" opacity=".7"/>'
            f'{bis}</g></g>')

def html():
    build()
    conf = "".join(f'<rect class="conf" id="cf{k}" x="-9" y="-5" width="18" height="10" rx="3" fill="{["#ff3b4e","#ffc51c","#2f8cff","#2fcf5a","#ff5fa2"][k%5]}" opacity="0"/>' for k in range(30))
    speedv = ('<g id="speedv">' + "".join(f'<path d="M{BUN[0]-20+i*44},{1640+(i%2)*40} l120,0" stroke="#ffffff" stroke-width="9" stroke-linecap="round" opacity=".85"/>' for i in range(4)) + '</g>')
    hx, hy = HAT_W
    stars = (f'<g id="stars"><g id="starsR">' + "".join(f'<path d="M0,-12 L4,-4 L12,-4 L6,2 L8,11 L0,6 L-8,11 L-6,2 L-12,-4 L-4,-4Z" fill="#ffd23f" stroke="#ff8a00" stroke-width="2" transform="translate({hx+70*math.cos(a):.0f},{hy-10+26*math.sin(a):.0f}) scale(1.5)"/>' for a in (0, 2.1, 4.2)) + '</g></g>')
    bowf = f'<g id="bowf" transform="{tfr(*BOW_W, 0, TS)}">{bow_shape(.42 / TS * TS)}</g>'
    hearts = "".join(f'<g transform="translate({650 + 50*(k%3)},{1690 - 40*(k%2)}) scale({1.2 if k%2 else 1.5})"><path id="ht{k}" class="heart" d="M0,10 C-30,-14 -18,-40 0,-24 C18,-40 30,-14 0,10Z" fill="{["#ff5f8f","#ff8fb3","#ff5f8f","#ffb0c8","#ff5f8f"][k]}"/></g>' for k in range(5))
    bulb = (f'<g transform="translate({GX + 40},{GY - 560 * GS})"><g id="bulbI" opacity="0"><circle r="40" fill="#fff6b0"/><circle r="26" fill="#ffd23f"/>'
            '<rect x="-14" y="30" width="28" height="18" rx="5" fill="#9aa4c8"/><path d="M-56,-30 l-20,-12 M56,-30 l20,-12 M0,-56 l0,-22 M-50,10 l-22,0 M50,10 l22,0" stroke="#ffc51c" stroke-width="7" stroke-linecap="round"/></g></g>')
    mithu = f'<g id="pmithu"><g filter="url(#f3d)"><g transform="translate({MI[0]},{MI[1]}) scale(-{MS},{MS})"><g id="mlean">{MITHU}</g></g></g></g>'
    chars = (f'<g transform="translate({PARI[0]},{PARI[1]}) scale({KS})">{ka}</g><g transform="translate({CHINTU[0]},{CHINTU[1]}) scale({KS})">{kb}</g>'
             f'<g id="pgolu" transform="translate({GX},{GY}) scale({GS})"><g id="rgolu"><g id="gwrap" filter="url(#f3d)">{GOLU}</g></g></g>'
             f'<g id="pbunny" transform="translate({BUN[0]},{BUN[1]}) scale({BS})"><g id="rbunny"><g filter="url(#f3d)">{BUNNY}</g></g></g>')
    svg = f'''<svg id="world" viewBox="0 0 1080 1920" width="1080" height="1920" xmlns="http://www.w3.org/2000/svg">
<defs>{defs}<clipPath id="clipWin"><rect x="78" y="738" width="294" height="344" rx="18"/></clipPath></defs>
<rect x="0" y="0" width="1080" height="1920" fill="#d99a5f"/>
<g id="shiftall" transform="translate(0,-200)">
{room()}
{mithu}
{chars}
{teddy()}
{carrot()}
{plate()}
{speedv}
{stars}
{bowf}
{bulb}
{hearts}
</g>
{conf}
</svg>'''
    css = """
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-latin-800-normal.woff2) format("woff2");font-weight:800}
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-devanagari-800-normal.woff2) format("woff2");font-weight:800;unicode-range:U+0900-097F,U+1CD0-1CF9,U+200C-200D,U+20A8,U+20B9,U+25CC,U+A830-A839,U+A8E0-A8FF}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#ffefdc}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Baloo2,sans-serif}
#cam{position:absolute;inset:0}
#punch{position:absolute;inset:0;transform-origin:50% 55%}
#world{position:absolute;inset:0}
#ovl{position:absolute;inset:0}
.word{position:absolute;left:60px;width:860px;top:428px;text-align:center;line-height:1.08;white-space:nowrap}
.word .hi{font-size:118px;font-weight:800;-webkit-text-stroke:16px #fff;paint-order:stroke fill;text-shadow:0 10px 0 rgba(20,20,60,.25)}
.word .en{font-size:78px;font-weight:800;-webkit-text-stroke:14px #fff;paint-order:stroke fill;margin-top:4px;text-shadow:0 8px 0 rgba(20,20,60,.25)}
.badge{position:absolute;top:296px;left:150px;padding:10px 24px;border-radius:40px;background:rgba(255,255,255,.94);color:#e65100;font-size:34px;font-weight:800;box-shadow:0 6px 0 rgba(20,20,60,.2)}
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
