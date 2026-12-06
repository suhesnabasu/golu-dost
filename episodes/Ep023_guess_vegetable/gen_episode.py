"""Golu & Dost Ep 23 — गोलू की पहेली #4: सब्ज़ियों की पहेली | Guess the Vegetable (soft-3D glossy).
Golu's winter VEGETABLE PATCH beside his hut at golden dusk. Golu tugs a leafy top and flops (THUD); three riddles:
गाजर Carrot (Bunny waits "मेरी बारी?" and answers), मटर Peas (pod on a pea plant tied to a bamboo stick, 5 peas counted),
मूली Radish (Mithu answers; the radish lands on his head = hat #16). Recap, "सब्ज़ी खाओ, ताक़त पाओ!", loop.
usage: python3 gen_episode.py <project dir>   (needs timing.json next to this file and <proj>/assets/lips.json)"""
import json, math, sys, os, random
PROJ = sys.argv[1]; BEAT = 0.5
HERE = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(f"{HERE}/timing.json")); DUR = T["DUR"]; D = T["D"]
CUE = dict((k, v) for k, v in T["CUES"])
lips = json.load(open(f"{PROJ}/assets/lips.json"))
END = lambda lid: CUE[lid] + D[lid]
def f(v): return f"{v:.3f}"

# ---- Golu v2 + his Ep20 winter clothes (cap, sweater, sleeves, yellow mittens) — all shown, scarf on top
exec(open(f"{HERE}/golu_rig_ep20.py").read())
for k in ('id="g-cap" opacity="0"', 'id="g-sweat" opacity="0"'):
    assert k in GOLU; GOLU = GOLU.replace(k, k.replace(' opacity="0"', ''))
GOLU = GOLU.replace('class="sleeve" opacity="0"', 'class="sleeve"').replace('class="gmit" opacity="0"', 'class="gmit"')
F3D = tsrc[tsrc.index('<filter id="f3d"'):tsrc.index('</filter>') + len('</filter>')]
MITHU = open(f"{HERE}/mithu_src.txt").read()
BUNNY = open(f"{HERE}/bunny_v2.svg.txt").read()

def lg(id_, stops, x2=0, y2=1):
    return f'<linearGradient id="{id_}" x1="0" y1="0" x2="{x2}" y2="{y2}">' + "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops) + '</linearGradient>'

# ---- vegetables (glossy, no outlines)
def carrot(s=1.0):
    return (f'<g transform="scale({s})">'
            '<path d="M-34,-6 Q-36,40 -6,150 Q0,168 6,150 Q36,40 34,-6 Q0,-22 -34,-6Z" fill="url(#gCarrotV)"/>'
            '<path d="M-26,30 l16,4 M14,52 l14,-3 M-18,84 l12,3 M8,110 l10,-2" stroke="#d8641a" stroke-width="5" stroke-linecap="round" opacity=".6"/>'
            '<path d="M-20,4 Q-24,60 -6,120" stroke="#ffd2a0" stroke-width="7" fill="none" stroke-linecap="round" opacity=".7"/>'
            '</g>')
def ctop(s=1.0):
    """feathery carrot top (local origin = top of the root)"""
    fr = "".join(f'<path d="M0,0 Q{dx*.4:.0f},{-60} {dx},{-120 - abs(dx)*.2:.0f}" stroke="url(#gLeafV)" stroke-width="14" fill="none" stroke-linecap="round"/>'
                 f'<circle cx="{dx}" cy="{-120 - abs(dx)*.2:.0f}" r="16" fill="#4fbf3a"/><circle cx="{dx*.7:.0f}" cy="{-88 - abs(dx)*.15:.0f}" r="13" fill="#5fd048"/>'
                 for dx in (-46, -16, 16, 46))
    return f'<g transform="scale({s})">{fr}</g>'
def radish(s=1.0):
    return (f'<g transform="scale({s})">'
            '<path d="M-32,0 Q-38,70 -10,170 Q0,192 10,170 Q38,70 32,0 Q0,-14 -32,0Z" fill="url(#gRadV)" stroke="#b4abd0" stroke-width="4"/>'
            '<path d="M-32,0 Q0,-14 32,0 Q34,22 30,30 Q0,18 -30,30 Q-34,22 -32,0Z" fill="#c8f0b0" opacity=".85"/>'
            '<path d="M-18,30 Q-22,90 -4,150" stroke="#ffffff" stroke-width="8" fill="none" stroke-linecap="round" opacity=".9"/>'
            '<path d="M14,70 l12,-2 M-20,110 l12,2" stroke="#d9dde8" stroke-width="4" stroke-linecap="round"/>'
            '<path d="M0,186 q4,18 -4,30" stroke="#e6e2ea" stroke-width="4" fill="none" stroke-linecap="round"/>'
            '</g>')
def rtop(s=1.0):
    """big radish leaves (local origin = top of the root)"""
    lv = "".join(f'<g transform="rotate({a})"><path d="M0,0 C-34,-40 -30,-118 0,-150 C30,-118 34,-40 0,0Z" fill="url(#gLeafR)"/>'
                 f'<path d="M0,-4 V-140" stroke="#2f8a2a" stroke-width="5" stroke-linecap="round"/></g>' for a in (-34, 0, 34))
    return f'<g transform="scale({s})">{lv}</g>'
def pod(open_=False, s=1.0, idp=""):
    body = ('<path d="M-70,0 Q0,-34 70,0 Q0,40 -70,0Z" fill="url(#gPod)"/>'
            '<path d="M-60,-4 Q0,-26 60,-4" stroke="#c9f5a0" stroke-width="5" fill="none" stroke-linecap="round" opacity=".8"/>'
            '<path d="M70,0 q16,-4 20,-18" stroke="#3f9a22" stroke-width="6" fill="none" stroke-linecap="round"/>')
    return f'<g transform="scale({s})">{body}</g>'
def pea(r=22):
    return f'<circle r="{r}" fill="url(#gPea)"/><circle cx="{-r*.35:.0f}" cy="{-r*.35:.0f}" r="{r*.3:.0f}" fill="#f2ffd8" opacity=".75"/>'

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
    rg("gSunG", [(0, "#fffbe6"), (.5, "#ffe08a"), (1, "#ffb84a")], "40%", "38%", "65%"),
    rg("gHalo", [(0, "#ffe7b8"), (.45, "#ffd9a088"), (1, "#ffd9a000")], "50%", "50%", "50%"),
    rg("gHillW1", [(0, "#d9c3e6"), (1, "#b49fd2")], "40%", "20%", "80%"),
    rg("gHillW2", [(0, "#e6cfe0"), (1, "#c2a8d4")], "60%", "20%", "80%"),
    rg("gWin", [(0, "#fff4cf"), (.6, "#ffd98a"), (1, "#ffbf5a")], "50%", "45%", "70%"),
    rg("gPea", [(0, "#d8ff9a"), (.5, "#7fd63a"), (1, "#3f9a1a")], "38%", "30%", "75%"),
    rg("gPod", [(0, "#c8ff8a"), (.55, "#6fcf3a"), (1, "#3a9420")], "40%", "35%", "75%"),
    rg("gLeafR", [(0, "#a8f07a"), (.6, "#4fbf3a"), (1, "#2a8a24")], "40%", "30%", "80%"),
    rg("gLeaf", [(0, "#b8ff8a"), (1, "#3f9a22")], "40%", "30%", "75%"),
    rg("gBasket", [(0, "#f2c27a"), (.6, "#d0904a"), (1, "#9a6028")], "40%", "30%", "80%"),
    lg("gCarrotV", [(0, "#ffb05a"), (.5, "#ff8a2a"), (1, "#e0601a")], 1, 0),
    lg("gRadV", [(0, "#fdfcff"), (.55, "#ece8f6"), (1, "#bdb6d6")], 1, 0),
    lg("gLeafV", [(0, "#7fe05a"), (1, "#2f9a2a")]),
    lg("gSkyG", [(0, "#9ec3ea"), (.55, "#f6d6c2"), (1, "#ffe9c7")]),
    lg("gHaze", [(0, "#ffffff00"), (.5, "#fff4e4cc"), (1, "#ffffff00")]),
    lg("gGround", [(0, "#d4dca0"), (1, "#a8b884")]),
    lg("gSoil", [(0, "#a8724a"), (1, "#74462a")]),
    lg("gWall", [(0, "#fbe6c0"), (1, "#e6bd86")]),
    lg("gRoof", [(0, "#e2735a"), (1, "#a8443a")]),
    lg("gWood", [(0, "#d99a5b"), (1, "#a8693a")]),
    lg("gBamboo", [(0, "#e8d48a"), (1, "#c2a24e")], 1, 0),
])

# ---- layout (screen coords; no global shift)
GX, GY, GS = 335, 1702, .74                 # Golu, left-centre in front of the hut door
BED_Y = 1600                                # top of the raised soil bed
S1, S2, S3 = 548, 655, 738                   # spot x: carrot, pea plant, radish
CR_UP = BED_Y + 10                          # carrot root top when hidden (just under the soil line)
BUN = (832, 1612); BS = .5                   # Bunny standing on an upturned crate (top 1612)
MI = (290, 1122); MS = .7                    # Mithu on the hut roof peak
HAT_W = (MI[0] + 18 * MS, MI[1] - 236 * MS)  # Mithu's crown in screen coords
PEAS = [(535 + 60 * i, 1300) for i in range(5)]
POD = (682, 1452)
Z, X0, Y0 = 1.22, 110, 292   # whole-world zoom: world (x,y) -> screen ((x-X0)*Z, (y-Y0)*Z)
def SC(x, y): return (x - X0) * Z, (y - Y0) * Z

WORDS = [
    ("wPull", "हैया!", "Pull!", "#2e7d32", "#1565c0"),
    ("wThud", "धम!", "Thud!", "#c2185b", "#1565c0"),
    ("wWho", "बताओ कौन?", "Guess who!", "#6a1fc2", "#1565c0"),
    ("wR1", "पहेली 1", "Riddle 1", "#e65100", "#1565c0"),
    ("wR2", "पहेली 2", "Riddle 2", "#2e7d32", "#1565c0"),
    ("wR3", "पहेली 3", "Riddle 3", "#6a1fc2", "#1565c0"),
    ("wTell1", "तुम बताओ!", "You tell!", "#d81b60", "#1565c0"),
    ("wTell2", "तुम बताओ!", "You tell!", "#d81b60", "#1565c0"),
    ("wTell3", "तुम बताओ!", "You tell!", "#d81b60", "#1565c0"),
    ("wCarrot", "गाजर", "Carrot", "#e65100", "#1565c0"),
    ("wPeas", "मटर", "Peas", "#2e7d32", "#1565c0"),
    ("wRadish", "मूली", "Radish", "#7b5cd6", "#1565c0"),
    ("wRecap", "गाजर · मटर · मूली", "Carrot · Peas · Radish", "#e65100", "#1565c0"),
    ("wMoral", "सब्ज़ी खाओ, ताक़त पाओ!", "Eat your veggies, grow strong!", "#2e7d32", "#1565c0"),
    ("wYou", "तुम्हें कौन-सी पसंद?", "Which one do you like?", "#6a1fc2", "#1565c0"),
    ("wBye", "कल फिर मिलेंगे!", "See you tomorrow!", "#6a1fc2", "#1565c0"),
]
def overlays():
    w = '<div class="badge">गोलू की पहेली #4 · Golu\'s Riddles</div>'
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
def mlook(x, t, y=0): tl(f'tl.to(".mpup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def trunk(rot, t, d=.25, ease="back.out(2)"): tl(f'tl.to("#g-trunk",{{rotation:{rot},svgOrigin:"0 -352",duration:{d},ease:"{ease}"}},{f(t)});')
def mithu_talk(t, dur):
    n = max(1, int(round(dur / 0.5)))
    tl(f'tl.to("#m-head",{{rotation:-10,svgOrigin:"18 -140",duration:.25,yoyo:true,repeat:{2*n-1},ease:"sine.inOut"}},{f(t)});')
    tl(f'tl.to("#m-jaw",{{y:8,duration:.125,yoyo:true,repeat:{4*n-1}}},{f(t)});')
    tl(f'tl.to("#m-all",{{y:-22,duration:.25,yoyo:true,repeat:{2*n-1},ease:"power2.out"}},{f(t)});')
def garm(side, rot, t, d=.25, ease="back.out(2)"):
    sel, o = ("#g-armR", "128 -226") if side == "R" else ("#g-armL", "-128 -226")
    tl(f'tl.to("{sel}",{{rotation:{rot},svgOrigin:"{o}",duration:{d},ease:"{ease}"}},{f(t)});')
def barm(side, rot, t, d=.22, ease="back.out(2)"):
    sel, o = ("#b-armL", "-60 -148") if side == "L" else ("#b-armR", "60 -148")
    tl(f'tl.to("{sel}",{{rotation:{rot},svgOrigin:"{o}",duration:{d},ease:"{ease}"}},{f(t)});')
def g_hop(t, h=26): tl(f'tl.fromTo("#rgolu",{{y:0}},{{y:{-h},duration:.16,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def g_squash(t, amt=.1): tl(f'tl.fromTo("#gsq",{{scaleX:1,scaleY:1}},{{scaleX:{1+amt},scaleY:{1-amt},svgOrigin:"0 0",duration:.1,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def b_hop(t, h=40, d=.18): tl(f'tl.fromTo("#rbunny",{{y:0}},{{y:{-h},duration:{d},yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def bunny_cheer(t, hold=.8):
    barm("L", 120, t, .18); barm("R", -120, t + .06, .18)
    barm("L", 0, t + hold, .3, "power2.inOut"); barm("R", 0, t + hold + .06, .3, "power2.inOut")
def cam(t, s, px, py, d=.5, ease="power2.inOut"):
    """zoom by s keeping screen point (px,py) fixed (cam transform-origin 0 0)"""
    px, py = SC(px, py)
    tl(f'tl.to("#cam",{{scale:{s},x:{px*(1-s):.1f},y:{py*(1-s):.1f},duration:{d},ease:"{ease}"}},{f(t)});')
def ears(t, a, d=.3):
    tl(f'tl.to("#g-ear",{{rotation:{-a},duration:{d},ease:"power2.out"}},{f(t)}); tl.to("#g-ear2",{{rotation:{a},duration:{d+.05},ease:"power2.out"}},{f(t+.06)});')
def tfr(x, y, r=0, s=1.0): return f"translate({x:.1f},{y:.1f}) rotate({r:.1f}) scale({s:.3f})"
def fly(sel, t, p0, p1, r0, r1, s0, s1, d=.6, lift=150):
    mid = ((p0[0] + p1[0]) / 2, min(p0[1], p1[1]) - lift)
    tl(f'tl.set("{sel}",{{opacity:1}},{f(t)});')
    tl(f'tl.fromTo("{sel}",{{attr:{{transform:"{tfr(*p0, r0, s0)}"}}}},{{attr:{{transform:"{tfr(*mid, (r0+r1)/2, (s0+s1)/2)}"}},duration:{d/2},ease:"power2.out",immediateRender:false}},{f(t)});')
    tl(f'tl.fromTo("{sel}",{{attr:{{transform:"{tfr(*mid, (r0+r1)/2, (s0+s1)/2)}"}}}},{{attr:{{transform:"{tfr(*p1, r1, s1)}"}},duration:{d/2},ease:"power2.in",immediateRender:false}},{f(t+d/2)});')
    tl(f'tl.set("{sel}",{{opacity:0}},{f(t+d)});')
def wiggle(sel, t, n=4, a=10, d=.12):
    tl(f'tl.fromTo("{sel}",{{rotation:{-a}}},{{rotation:{a},duration:{d},yoyo:true,repeat:{2*n-1},ease:"sine.inOut",immediateRender:false}},{f(t)}); tl.to("{sel}",{{rotation:0,duration:.15}},{f(t+2*n*d)});')
def qmark(k, t, d):
    tl(f'tl.fromTo("#q{k}",{{opacity:0,scale:.2}},{{opacity:1,scale:1,transformOrigin:"50% 50%",duration:.3,ease:"back.out(2.4)",immediateRender:false}},{f(t)});')
    tl(f'tl.to("#q{k}",{{rotation:12,transformOrigin:"50% 100%",duration:.25,yoyo:true,repeat:{max(1,int(d/.25)-2)},ease:"sine.inOut"}},{f(t+.3)}); tl.to("#q{k}",{{opacity:0,scale:.4,duration:.18}},{f(t+d)});')
def pop_up(sel, t, dy, d=.4):
    tl(f'tl.fromTo("{sel}",{{y:0}},{{y:{dy},duration:{d},ease:"back.out(1.8)",immediateRender:false}},{f(t)});')
def sparkle_at(k, t):
    tl(f'tl.fromTo("#sp{k}",{{opacity:0,scale:.3}},{{opacity:1,scale:1.15,transformOrigin:"50% 50%",duration:.25,ease:"back.out(2)",immediateRender:false}},{f(t)}); tl.to("#sp{k}",{{opacity:0,scale:1.4,duration:.35}},{f(t+.45)});')

def build():
    tl('gsap.set(".word",{opacity:0,scale:.3}); gsap.set(".conf",{opacity:0}); gsap.set(".qm",{opacity:0}); gsap.set(".spk",{opacity:0}); gsap.set(".nb",{opacity:0});')
    tl('gsap.set("#g-trunk",{svgOrigin:"0 -352",rotation:-30}); gsap.set("#g-ear",{svgOrigin:"-90 -380"}); gsap.set("#g-ear2",{svgOrigin:"90 -380"});')
    tl('gsap.set("#b-earL",{svgOrigin:"-40 -300"}); gsap.set("#b-earR",{svgOrigin:"44 -300"}); gsap.set("#cam",{transformOrigin:"0px 0px"});')
    tl('gsap.set("#flyC,#flyR,#bcar,#m-hat,#podO,#peas,#stars",{opacity:0});')
    nb = int(DUR / BEAT)
    # idle life (finite repeats)
    tl(f'tl.to("#g-body",{{scaleY:.955,scaleX:1.022,svgOrigin:"0 0",duration:{BEAT/2},yoyo:true,repeat:{nb*2-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#g-head",{{y:8,rotation:2,svgOrigin:"0 -240",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.1);')
    tl(f'tl.to("#m-wing",{{rotation:-6,svgOrigin:"-24 -140",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#mbob",{{y:-8,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.2);')
    tl(f'tl.to("#b-head",{{rotation:3,svgOrigin:"0 -150",duration:{BEAT},yoyo:true,repeat:{nb-3},ease:"sine.inOut"}},0.15);')
    tl(f'tl.to("#plant",{{rotation:2.5,svgOrigin:"{S2} {BED_Y}",duration:{BEAT*2},yoyo:true,repeat:{nb//2-1},ease:"sine.inOut"}},0.3);')
    for i, d in enumerate([50, -40, 30]): tl(f'tl.fromTo("#cl{i}",{{x:0}},{{x:{d},duration:{DUR},ease:"none"}},0);')
    tl(f'tl.fromTo("#sunglow",{{opacity:.7}},{{opacity:1,duration:{DUR},ease:"none"}},0);')
    for k in range(int(DUR / 3)):
        t = 2.6 + k * 3.0
        if t > DUR - 1.5: break
        tl(f'tl.fromTo("#g-ear",{{rotation:0}},{{rotation:-8,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{t:.2f}); tl.fromTo("#g-ear2",{{rotation:0}},{{rotation:8,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{t+.12:.2f});')
    # ===== HOOK (frame 1): Golu leans to spot 1 tugging the feathery top, card "हैया! Pull!"
    tl('tl.set("#lean",{rotation:9,x:34,svgOrigin:"0 0"},0); tl.set("#g-trunk",{rotation:40,svgOrigin:"0 -352"},0); tl.set("#g-armR",{rotation:-55,svgOrigin:"128 -226"},0);')
    tl('tl.set("#wPull",{opacity:1,scale:.92},0); tl.to("#wPull",{scale:1,duration:.3,ease:"back.out(3)"},0.02);')
    look(18, 0.05, 18); tl('tl.set(".bpup",{x:-14,y:6},0); tl.set(".mpup",{x:8,y:6},0);')
    tug = END("h1") - .1
    tl(f'tl.fromTo("#lean",{{rotation:9}},{{rotation:5,svgOrigin:"0 0",duration:.22,yoyo:true,repeat:{max(1, int(tug/.22))},ease:"sine.inOut",immediateRender:false}},0.1);')
    tl(f'tl.fromTo("#ct1",{{y:0}},{{y:-14,duration:.22,yoyo:true,repeat:{max(1, int(tug/.22))},ease:"sine.inOut",immediateRender:false}},0.1);')
    word_out("wPull", T["slip"])
    sl, th = T["slip"], T["thud"]
    # slip: trunk flicks up, Golu tips back and drops onto his bottom
    trunk(-70, sl, .18, "power3.out"); garm("R", 30, sl, .18, "power3.out"); garm("R", 0, CUE["h2"] + .5, .3, "power2.inOut")
    tl(f'tl.to("#lean",{{rotation:-8,x:0,svgOrigin:"0 0",duration:.25,ease:"power2.in"}},{f(sl)});')
    tl(f'tl.to("#rgolu",{{y:-40,duration:.12,ease:"power2.out"}},{f(sl)}); tl.to("#rgolu",{{y:26,duration:.16,ease:"power2.in"}},{f(sl+.12)});')
    g_squash(th, .14)
    tl(f'tl.set("#wThud",{{opacity:1,scale:.5}},{f(th)}); tl.to("#wThud",{{scale:1,duration:.25,ease:"back.out(3)"}},{f(th)});'); word_out("wThud", CUE["h2"] + .3)
    tl(f'tl.fromTo("#punch",{{scale:1}},{{scale:1.06,duration:.1,yoyo:true,repeat:1,immediateRender:false}},{f(th)});')
    tl(f'tl.set("#stars",{{opacity:1}},{f(th)}); tl.fromTo("#starsR",{{rotation:0}},{{rotation:220,svgOrigin:"{GX} {GY-640*GS:.0f}",duration:.9,ease:"none",immediateRender:false}},{f(th)}); tl.set("#stars",{{opacity:0}},{f(th+.9)});')
    tl(f'tl.set("#g-brow",{{opacity:0}},{f(th)}); tl.set("#g-worry",{{opacity:1}},{f(th)}); tl.set("#g-brow",{{opacity:1}},{f(CUE["h2"])}); tl.set("#g-worry",{{opacity:0}},{f(CUE["h2"])});')
    wiggle("#ct1", th + .1, 3, 8)
    # giggle + hop back up
    happy(CUE["h2"], CUE["h2"] + .8)
    tl(f'tl.to("#rgolu",{{y:0,duration:.3,ease:"back.out(2)"}},{f(CUE["h2"]+.5)}); tl.to("#lean",{{rotation:0,x:0,svgOrigin:"0 0",duration:.3,ease:"power2.out"}},{f(CUE["h2"]+.5)});')
    trunk(-30, CUE["h2"] + .5, .35)
    word_in("wWho", CUE["h2"] + .3); word_out("wWho", T["r1"] - .05)
    look(22, CUE["h2"] + .8, 14); blook(-18, CUE["h2"] + .8, 10)
    wiggle("#ct1", CUE["h2"] + .9, 2, 6); wiggle("#podw", CUE["h2"] + 1.3, 2, 6); wiggle("#rt3", CUE["h2"] + 1.6, 2, 6)
    # ===== RIDDLE 1 — carrot
    r1 = T["r1"]
    card("wR1", r1, END("c2") + .1)
    cam(r1, 1.08, S1, 1500, .6)
    trunk(30, CUE["c2"], .3); look(22, CUE["c2"], 16); wiggle("#ct1", CUE["c2"] + .1, 4, 10)
    trunk(-30, END("c2"), .3, "power2.inOut")
    # Bunny zooms forward, stops herself, raises her paw and waits
    z = T["zoomB"]
    tl(f'tl.to("#rbunny",{{x:-70,duration:.14,ease:"power3.in"}},{f(z)}); tl.to("#rbunny",{{x:-56,duration:.2,ease:"back.out(3)"}},{f(z+.14)}); tl.to("#rbunny",{{x:0,duration:.35,ease:"power2.inOut"}},{f(z+.4)});')
    tl(f'tl.set("#speedv",{{opacity:1}},{f(z)}); tl.to("#speedv",{{opacity:0,duration:.2}},{f(z+.2)});')
    barm("R", -110, T["paw"] - .05, .22); tl(f'tl.to("#b-armR",{{rotation:-96,svgOrigin:"60 -148",duration:.2,yoyo:true,repeat:3,ease:"sine.inOut"}},{f(T["paw"]+.25)});')
    blook(-6, T["paw"], -10); look(26, T["paw"] + .1, 0)
    tl(f'tl.fromTo("#g-head",{{y:0}},{{y:14,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{f(END("c3")-.1)});')    # Golu nods
    p1 = T["pause1"]
    card("wTell1", p1, T["ans1"] + .05, False); qmark(1, p1, .95); wiggle("#ct1", p1 + .1, 3, 9)
    barm("R", 0, T["ans1"] + .1, .3, "power2.inOut")
    # POP: carrot shoots out of the soil
    pp = T["pop1"]
    tl(f'tl.set("#veg1",{{opacity:1}},{f(pp)}); tl.fromTo("#veg1",{{y:0}},{{y:-190,duration:.38,ease:"back.out(1.6)",immediateRender:false}},{f(pp)});')
    tl(f'tl.fromTo("#veg1r",{{rotation:-8}},{{rotation:8,transformOrigin:"50% 0%",duration:.2,yoyo:true,repeat:3,ease:"sine.inOut",immediateRender:false}},{f(pp+.38)});')
    tl(f'tl.set("#ct1",{{opacity:0}},{f(pp)});')
    sparkle_at(1, pp + .2); card("wCarrot", CUE["c4"] + .05, END("k1") + .1)
    cam(pp, 1.0, 540, 1300, .5)
    happy(pp + .1, END("k1")); bhappy(CUE["c4"], END("g1") + .2); b_hop(CUE["c4"] + .05, 30)
    mithu_talk(CUE["m1"], D["m1"]); mlook(10, CUE["m1"], 10)
    bunny_cheer(CUE["k1"], .8)
    # the carrot hops over to Bunny's paws (her favourite) — praise for waiting
    gv = T["give"]
    tl(f'tl.set("#veg1",{{opacity:0}},{f(gv)});')
    fly("#flyC", gv, (S1, BED_Y - 190), (BUN[0] - 2, BUN[1] - 118 * BS), 0, -18, 1.0, .62, .5, 160)
    tl(f'tl.set("#bcar",{{opacity:1}},{f(gv+.5)}); tl.fromTo("#bcar",{{scale:.8}},{{scale:1,transformOrigin:"50% 50%",duration:.2,ease:"back.out(3)",immediateRender:false}},{f(gv+.5)});')
    barm("L", 58, gv + .45, .2); barm("R", -58, gv + .5, .2)
    look(26, CUE["g1"], 6); garm("R", -100, CUE["g1"], .25); garm("R", 0, END("g1") + .2, .3, "power2.inOut")
    happy(CUE["g1"] + .1, END("g1") + .1)
    # ===== RIDDLE 2 — peas on the plant
    r2 = T["r2"]
    card("wR2", r2, END("p1b") + .1)
    cam(r2, 1.08, POD[0], 1420, .6)
    look(20, r2, 0); trunk(36, CUE["p1b"], .3); wiggle("#podw", CUE["p1b"] + .1, 4, 9)
    trunk(-30, END("p1b"), .3, "power2.inOut")
    p2 = T["pause2"]
    card("wTell2", p2, T["ans2"] + .05, False); qmark(2, p2, .95); wiggle("#podw", p2 + .1, 3, 10)
    pp = T["pop2"]
    tl(f'tl.set("#podC",{{opacity:0}},{f(pp)}); tl.set("#podO",{{opacity:1}},{f(pp)}); tl.fromTo("#podw",{{scale:1}},{{scale:1.18,svgOrigin:"{POD[0]} {POD[1]}",duration:.12,yoyo:true,repeat:1,immediateRender:false}},{f(pp)});')
    sparkle_at(2, pp + .05)
    tl(f'tl.set("#peas",{{opacity:1}},{f(pp)});')
    for i, (x, y) in enumerate(PEAS):
        tl(f'tl.fromTo("#pe{i}",{{x:{POD[0]-x},y:{POD[1]-y},scale:.4}},{{x:0,y:0,scale:1,duration:.45,ease:"back.out(1.7)",immediateRender:false}},{f(pp+.05+i*.07)});')
    card("wPeas", CUE["p2"], CUE["p3"] - .05)
    cam(pp + .1, 1.0, 540, 1300, .5)
    happy(pp + .1, END("m2") + .2); mithu_talk(CUE["m2"], D["m2"]); look(14, pp, -20); blook(-20, pp, -20); mlook(14, CUE["m2"], 6)
    # counting: each pea bounces with its number badge, spread over the kids' line
    c0, cd = CUE["p3"], D["p3"]
    for i in range(5):
        t = c0 + cd * (i + .15) / 5.2
        tl(f'tl.fromTo("#pe{i}",{{y:0}},{{y:-36,duration:.14,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
        tl(f'tl.fromTo("#nb{i}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,transformOrigin:"50% 50%",duration:.25,ease:"back.out(2.4)",immediateRender:false}},{f(t)});')
    tl(f'tl.to(".nb",{{opacity:0,duration:.25}},{f(END("k2")+.1)});')
    card("wPeas", CUE["k2"], END("k2") + .15, False)
    bunny_cheer(CUE["k2"], .7)
    # peas hop back into the open pod
    pb = T["peas_back"]
    for i, (x, y) in enumerate(PEAS):
        tl(f'tl.to("#pe{i}",{{x:{POD[0]-x},y:{POD[1]-y},scale:.5,duration:.4,ease:"power2.in"}},{f(pb+i*.05)});')
    tl(f'tl.set("#peas",{{opacity:0}},{f(pb+.65)});')
    # ===== RIDDLE 3 — radish, Mithu answers
    r3 = T["r3"]
    card("wR3", r3, END("r1b") + .1)
    cam(r3, 1.08, S3, 1500, .6)
    look(24, r3, 14); trunk(40, CUE["r1b"], .3); wiggle("#rt3", CUE["r1b"] + .1, 4, 9); trunk(-30, END("r1b"), .3, "power2.inOut")
    p3 = T["pause3"]
    card("wTell3", p3, T["ans3"] + .05, False); qmark(3, p3, .95); wiggle("#rt3", p3 + .1, 3, 10)
    cam(p3 + .4, 1.0, 540, 1300, .5)
    # Mithu answers (wing up), the radish SHOOTS up and flies to his head
    an = T["ans3"]
    mithu_talk(an, D["r2"]); tl(f'tl.to("#m-wing",{{rotation:-40,svgOrigin:"-24 -140",duration:.15,yoyo:true,repeat:3}},{f(an)});')
    card("wRadish", an + .05, END("k3") + .1)
    sh = T["shoot"]
    tl(f'tl.set("#veg3",{{opacity:0}},{f(sh)});')
    fly("#flyR", sh, (S3, BED_Y - 34), (HAT_W[0], HAT_W[1]), 0, -20, 1.0, .5, .75, 0)
    sparkle_at(3, sh + .02)
    look(-10, sh + .2, -30); blook(-30, sh + .2, -30); mlook(6, sh, -16)
    hl = T["hat"]
    tl(f'tl.set("#m-hat",{{opacity:1}},{f(hl)}); tl.fromTo("#m-all",{{scaleY:1}},{{scaleY:.86,svgOrigin:"0 0",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(hl)});')
    mithu_talk(CUE["m3"], D["m3"]); mithu_talk(CUE["r3"], D["r3"])
    tl(f'tl.to("#mbody",{{scale:1.06,svgOrigin:"0 -100",duration:.25,yoyo:true,repeat:3,ease:"sine.inOut"}},{f(CUE["r3"])});')
    happy(CUE["r3"], END("k3") + .2); bhappy(CUE["r3"] + .1, END("k3") + .2)
    look(-14, CUE["r3"], -24); b_hop(CUE["k3"], 24)
    # ===== RECAP: each veg bounces in turn (carrot in Bunny's paws, peas pod, Mithu's hat)
    rc = T["recap"]
    cam(rc - .1, 1.0, 540, 1300, .3)
    word_in("wRecap", rc); word_out("wRecap", END("y2") + .1)
    for k, (t, sel, o) in enumerate([(rc + .05, "#bcar", "50% 50%"), (rc + D["y1"] * .36, "#podw", "50% 50%"), (rc + D["y1"] * .7, "#m-hat", "50% 100%")]):
        tl(f'tl.fromTo("{sel}",{{scale:1}},{{scale:1.25,transformOrigin:"{o}",duration:.14,yoyo:true,repeat:1,immediateRender:false}},{f(t)});')
    for k, (t, sel, o) in enumerate([(CUE["y2"] + .05, "#bcar", "50% 50%"), (CUE["y2"] + D["y2"] * .36, "#podw", "50% 50%"), (CUE["y2"] + D["y2"] * .7, "#m-hat", "50% 100%")]):
        tl(f'tl.fromTo("{sel}",{{scale:1}},{{scale:1.25,transformOrigin:"{o}",duration:.14,yoyo:true,repeat:1,immediateRender:false}},{f(t)});')
    look(26, rc, 10); look(26, rc + D["y1"] * .36, -6); look(-12, rc + D["y1"] * .7, -28)
    # ===== LESSON: strong pose (both arms up), confetti
    m = T["lesson"]
    garm("L", 110, m, .22); garm("R", -110, m + .06, .22)
    tl(f'tl.to("#g-armL",{{rotation:95,svgOrigin:"-128 -226",duration:.18,yoyo:true,repeat:3}},{f(m+.25)}); tl.to("#g-armR",{{rotation:-95,svgOrigin:"128 -226",duration:.18,yoyo:true,repeat:3}},{f(m+.31)});')
    garm("L", 0, END("l1") + .2, .3, "power2.inOut"); garm("R", 0, END("l1") + .26, .3, "power2.inOut")
    g_hop(m + .05, 30); happy(m, END("l2"))
    word_in("wMoral", m); word_out("wMoral", END("l2") + .2)
    tl(f'tl.fromTo("#wMoral .en",{{scale:1}},{{scale:1.1,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{f(CUE["l2"])});')
    b_hop(CUE["l2"], 28); bhappy(CUE["l2"], END("l2"))
    random.seed(23)
    for k in range(30):
        x0 = random.uniform(80, 1000); dly = random.uniform(0, .9); rot = random.uniform(-540, 540)
        tl(f'tl.fromTo("#cf{k}",{{x:{x0:.0f},y:700,rotation:0,opacity:1}},{{x:{x0 + random.uniform(-120,120):.0f},y:{random.uniform(1500,1900):.0f},rotation:{rot:.0f},duration:2.2,ease:"power1.in",immediateRender:false}},{f(CUE["l2"]+dly)}); tl.set("#cf{k}",{{opacity:0}},{f(CUE["l2"]+dly+2.2)});')
    # ===== YOU? push in on Golu, 1 s pause
    y0 = T["you"]
    cam(y0 - .15, 1.1, 600, 880, .5)
    look(0, y0, 6); blook(-20, y0, 0)
    tl(f'tl.to("#lean",{{rotation:-4,svgOrigin:"0 0",duration:.35,ease:"power2.out"}},{f(y0)}); tl.to("#lean",{{rotation:0,svgOrigin:"0 0",duration:.35}},{f(T["bye"]-.3)});')
    card("wYou", y0, T["bye"] - .05)
    trunk(-46, T["pause4"], .4, "sine.inOut")
    # ===== BYE + loop pose
    by = T["bye"]
    cam(by - .1, 1.0, 540, 1300, .45)
    word_in("wBye", by); word_out("wBye", T["loop"])
    happy(by + .05, END("e2") + .2)
    tl(f'tl.to("#g-trunk",{{rotation:-80,svgOrigin:"0 -352",duration:.25,yoyo:true,repeat:3,ease:"sine.inOut"}},{f(by+.1)}); tl.to("#g-trunk",{{rotation:-30,svgOrigin:"0 -352",duration:.3}},{f(by+1.15)});')
    barm("R", -120, CUE["e3"], .2); tl(f'tl.to("#b-armR",{{rotation:-100,svgOrigin:"60 -148",duration:.15,yoyo:true,repeat:3}},{f(CUE["e3"]+.2)});'); barm("R", -58, CUE["e3"] + .9, .3, "power2.inOut")
    tl(f'tl.to("#m-wing",{{rotation:-40,svgOrigin:"-24 -140",duration:.15,yoyo:true,repeat:3}},{f(CUE["e3"])});')
    # loop: a NEW feathery top pops up at spot 1, Golu leans + grabs (= frame 1), card "हैया!"
    lp = T["loop"]
    tl(f'tl.set("#ct1",{{y:60,opacity:1}},{f(lp-.3)}); tl.to("#ct1",{{y:0,duration:.3,ease:"back.out(2)"}},{f(lp-.3)});')
    tl(f'tl.to("#lean",{{rotation:9,x:34,svgOrigin:"0 0",duration:.4,ease:"power2.inOut"}},{f(lp)}); tl.to("#g-trunk",{{rotation:40,svgOrigin:"0 -352",duration:.4,ease:"power2.inOut"}},{f(lp)});')
    look(18, lp, 18); blook(-14, lp, 6); mlook(8, lp, 6)
    word_in("wPull", DUR - .45, False)
    # blinks (offset)
    t = 2.9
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
        for i, v in enumerate(Lv):
            tt = round(i / lips["fps"], 3)
            if v == prev: continue
            if v == 0: tl(f'tl.set("{mouth}",{{opacity:0}},{tt});tl.set("{rest}",{{opacity:1}},{tt});')
            else: tl(f'tl.set("{mouth}",{{opacity:1,scaleY:{scales[v]},svgOrigin:"{origin}"}},{tt});tl.set("{rest}",{{opacity:0}},{tt});')
            prev = v
    lipsync(lips["golu"], "#g-mouth", "#g-rest", "-62 -314", [0, .5, .8, 1.1])
    lipsync(lips["bunny"], "#b-mouth", "#b-smile", "0 -204", [0, .55, .8, 1.05])

# ---------------- set ----------------
def hut():
    return ('<g id="hut" transform="translate(125,60)">'
            '<ellipse cx="170" cy="1478" rx="230" ry="24" fill="#5a3a4a" opacity=".2"/>'
            '<rect x="-10" y="1230" width="330" height="245" rx="18" fill="url(#gWall)"/>'
            '<path d="M-60,1250 L165,1060 L390,1250 Q380,1272 360,1268 L165,1104 L-30,1268 Q-52,1272 -60,1250Z" fill="url(#gRoof)"/>'
            '<path d="M-30,1262 L165,1100 L360,1262 L330,1262 L165,1128 L0,1262Z" fill="#c7563f"/>'
            '<path d="M-56,1246 L165,1058 L386,1246" stroke="#fff3e6" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round" opacity=".7"/>'
            '<rect x="28" y="1290" width="118" height="100" rx="14" fill="#8a5a30"/>'
            '<rect x="38" y="1300" width="98" height="80" rx="10" fill="url(#gWin)"/>'
            '<circle cx="87" cy="1340" r="70" fill="#ffd98a" opacity=".25" style="mix-blend-mode:screen"/>'
            '<path d="M87,1300 V1380 M38,1340 H136" stroke="#8a5a30" stroke-width="8"/>'
            '<rect x="188" y="1300" width="96" height="175" rx="40" fill="#9a6a3a"/><circle cx="268" cy="1392" r="7" fill="#ffd24a"/>'
            '<g transform="translate(160,1238)"><rect x="-108" y="-26" width="216" height="52" rx="12" fill="#c98a4e"/><rect x="-102" y="-20" width="204" height="40" rx="9" fill="#e2a868"/>'
            '<text x="0" y="12" text-anchor="middle" font-family="Baloo2" font-weight="800" font-size="30" fill="#5a3210">गोलू और दोस्त</text></g>'
            '</g>')
def fence():
    posts = "".join(f'<rect x="{x}" y="1478" width="22" height="104" rx="9" fill="url(#gWood)"/><path d="M{x},{1482} l11,-14 l11,14z" fill="#c98a4e"/>' for x in range(432, 1080, 70))
    return f'<g id="fence"><rect x="420" y="1500" width="660" height="16" rx="7" fill="url(#gWood)"/><rect x="420" y="1540" width="660" height="16" rx="7" fill="url(#gWood)"/>{posts}</g>'
def bed():
    clods = "".join(f'<ellipse cx="{x}" cy="{BED_Y + 18 + (i%2)*14}" rx="{16 + (i%3)*5}" ry="8" fill="#8a5434" opacity=".7"/>' for i, x in enumerate(range(490, 790, 34)))
    return (f'<g id="bed"><ellipse cx="635" cy="{BED_Y+64}" rx="170" ry="24" fill="#4a2a1a" opacity=".2"/>'
            f'<path d="M470,{BED_Y+60} Q470,{BED_Y-6} 520,{BED_Y-4} L752,{BED_Y-4} Q800,{BED_Y-6} 800,{BED_Y+60}Z" fill="url(#gSoil)"/>'
            f'<path d="M470,{BED_Y+6} Q640,{BED_Y-20} 790,{BED_Y+6}" stroke="#c08a5e" stroke-width="8" fill="none" stroke-linecap="round" opacity=".6"/>{clods}</g>')
def soil_front():
    """front lip of the bed drawn OVER hidden roots (they rise out from behind it)"""
    return (f'<path d="M470,{BED_Y+60} Q470,{BED_Y+14} 520,{BED_Y+14} L752,{BED_Y+14} Q800,{BED_Y+14} 800,{BED_Y+60}Z" fill="url(#gSoil)"/>'
            + "".join(f'<ellipse cx="{x}" cy="{BED_Y + 14}" rx="30" ry="12" fill="#7e4c2e"/>' for x in (S1, S3)))
def crate():
    x, y = BUN
    return (f'<g><ellipse cx="{x}" cy="{y+96}" rx="96" ry="16" fill="#4a2a1a" opacity=".2"/><rect x="{x-66}" y="{y}" width="132" height="92" rx="12" fill="url(#gWood)"/>'
            f'<rect x="{x-66}" y="{y+40}" width="132" height="10" fill="#8a5a30" opacity=".6"/><path d="M{x-58},{y+8} L{x+58},{y+84} M{x+58},{y+8} L{x-58},{y+84}" stroke="#8a5a30" stroke-width="9" opacity=".5"/>'
            f'<rect x="{x-70}" y="{y-6}" width="140" height="14" rx="6" fill="#e2a868"/></g>')
def plant():
    st = S2 - 34
    leaves = "".join(f'<ellipse cx="{st + dx}" cy="{y}" rx="34" ry="18" fill="url(#gLeafR)" transform="rotate({a} {st+dx} {y})"/>' for dx, y, a in
                     ((-30, 1350, -30), (30, 1330, 30), (-34, 1420, -20), (36, 1400, 24), (-28, 1500, -26), (34, 1480, 20), (-20, 1270, -40), (22, 1262, 36)))
    tend = "".join(f'<path d="M{st},{y} q{d*30},-10 {d*36},-36 q4,-14 -8,-14" stroke="#5fc048" stroke-width="5" fill="none" stroke-linecap="round"/>' for y, d in ((1380, 1), (1300, -1), (1460, -1)))
    pods = (f'<g transform="translate({st-52},1452) rotate(70)">{pod(False, .62)}</g>')
    hero_closed = f'<g id="podC"><g transform="rotate(66)">{pod(False, 1.25)}</g></g>'
    hero_open = (f'<g id="podO"><g transform="rotate(66)"><g transform="scale(1.25)"><path d="M-70,0 Q0,-44 70,0 Q0,10 -70,0Z" fill="url(#gPod)"/>'
                 '<path d="M-70,0 Q0,46 70,0 Q0,22 -70,0Z" fill="#5fbf34"/><ellipse cx="0" cy="6" rx="58" ry="10" fill="#e8ffd0" opacity=".85"/>'+"".join(f'<circle cx="{x}" cy="2" r="11" fill="url(#gPea)"/>' for x in (-44,-22,0,22,44))+'</g></g></g>')
    return (f'<g id="plant"><rect x="{st+14}" y="1200" width="14" height="{BED_Y - 1196}" rx="6" fill="url(#gBamboo)"/>'
            + "".join(f'<rect x="{st+12}" y="{y}" width="18" height="6" rx="3" fill="#a88a3e"/>' for y in (1270, 1370, 1470)) +
            f'<path d="M{st},{BED_Y} C{st-16},1500 {st+16},1400 {st},1300 S{st+6},1220 {st},1196" stroke="#4fae3a" stroke-width="10" fill="none" stroke-linecap="round"/>'
            f'{tend}{leaves}{pods}'
            f'<path d="M{st},1404 Q{POD[0]-20},1404 {POD[0]},{POD[1]-60}" stroke="#4fae3a" stroke-width="6" fill="none"/>'
            f'<g transform="translate({POD[0]},{POD[1]})"><g id="podw"><g filter="url(#f3d)">{hero_closed}{hero_open}</g></g></g></g>')
def veg_hidden():
    c = (f'<g transform="translate({S1},{BED_Y+10})"><g id="ct1">{ctop(1.15)}</g></g>'
         f'<g transform="translate({S1},{BED_Y+10})"><g id="veg1" opacity="0"><g id="veg1r"><g filter="url(#f3d)">{carrot(.95)}</g>{ctop(.9)}</g></g></g>'
         f'<g transform="translate({S3},{BED_Y-34})"><g id="veg3"><g id="rt3">{rtop(.8)}</g><g transform="translate(0,0)">{radish(.85)}</g></g></g>')
    return c

def sparkle(id_, x, y, sc=1.0):
    st = "".join(f'<path d="M0,-34 L8,-8 L34,0 L8,8 L0,34 L-8,8 L-34,0 L-8,-8Z" fill="#fff6b0" transform="translate({dx},{dy}) scale({s})"/>' for dx, dy, s in [(0, 0, 1), (-62, 30, .55), (58, 36, .5), (30, -50, .4), (-40, -44, .35)])
    return f'<g transform="translate({x:.0f},{y:.0f}) scale({sc})"><g id="{id_}" class="spk">{st}</g></g>'
def qm(k, x, y):
    return (f'<g transform="translate({x},{y})"><g id="q{k}" class="qm"><circle r="52" fill="#ffffff" opacity=".95"/>'
            '<text x="0" y="30" text-anchor="middle" font-family="Baloo2" font-weight="800" font-size="84" fill="#d81b60">?</text></g></g>')

# Mithu's 16th hat: a little RADISH (block, sand, leaf, sock, web puff, feather, pom-pom, carrot, star, mitten, petal, peacock feather, snowflake, bow, Chunmun, radish)
HAT = f'<g id="m-hat"><g transform="translate(14,-262) rotate(-8)"><clipPath id="clipHat"><rect x="-70" y="-30" width="140" height="74"/></clipPath><g transform="translate(0,-20)">{rtop(.62)}</g><g clip-path="url(#clipHat)"><g transform="translate(0,-12) scale(1.15,.9)">{radish(.78)}</g></g></g></g>'
MITHU = MITHU.replace('<g id="m-beak">', HAT + '<g id="m-beak">', 1)
assert MITHU.count('id="m-hat"') == 1

def html():
    build()
    sunrays = "".join(f'<path d="M0,-100 L11,-126 L-11,-126Z" fill="#fff0c8" transform="rotate({a})"/>' for a in range(0, 360, 30))
    frost = "".join(f'<ellipse cx="{(i*137)%1080}" cy="{1640 + (i*53)%300}" rx="{5+(i%3)*3}" ry="3" fill="#ffffff" opacity=".55"/>' for i in range(40))
    motes = "".join(f'<circle cx="{(i*173+40)%1080}" cy="{700 + (i*311)%800}" r="{3+(i%3)}" fill="#fff4d8" opacity=".5"/>' for i in range(24))
    conf = "".join(f'<rect class="conf" id="cf{k}" x="-9" y="-5" width="18" height="10" rx="3" fill="{["#ff3b4e","#ffc51c","#2f8cff","#2fcf5a","#ff5fa2"][k%5]}"/>' for k in range(30))
    speedv = ('<g id="speedv" opacity="0">' + "".join(f'<path d="M{BUN[0]+40+i*30},{BUN[1]-120+i*40} l110,0" stroke="#ffffff" stroke-width="9" stroke-linecap="round" opacity=".9"/>' for i in range(3)) + '</g>')
    hx, hy = GX, GY - 640 * GS
    stars = (f'<g id="stars"><g id="starsR">' + "".join(f'<path d="M0,-12 L4,-4 L12,-4 L6,2 L8,11 L0,6 L-8,11 L-6,2 L-12,-4 L-4,-4Z" fill="#ffd23f" stroke="#ff8a00" stroke-width="2" transform="translate({hx+90*math.cos(a):.0f},{hy+30*math.sin(a):.0f}) scale(1.6)"/>' for a in (0, 2.1, 4.2)) + '</g></g>')
    peas = '<g id="peas">' + "".join(f'<g transform="translate({x},{y})"><g id="pe{i}">{pea(24)}</g></g>' for i, (x, y) in enumerate(PEAS)) + '</g>'
    nbs = "".join(f'<g transform="translate({x},{y-78})"><g id="nb{i}" class="nb"><circle r="34" fill="{c}"/><circle r="34" fill="none" stroke="#ffffff" stroke-width="6"/>'
                  f'<text x="0" y="16" text-anchor="middle" font-family="Baloo2" font-weight="800" font-size="46" fill="#ffffff">{i+1}</text></g></g>'
                  for i, ((x, y), c) in enumerate(zip(PEAS, ["#e53935", "#fb8c00", "#43a047", "#1e88e5", "#8e24aa"])))
    flyC = f'<g id="flyC" transform="{tfr(S1, BED_Y-190)}"><g filter="url(#f3d)">{carrot(.95)}</g>{ctop(.9)}</g>'
    flyR = f'<g id="flyR" transform="{tfr(S3, BED_Y)}"><g transform="translate(0,-8)">{rtop(.8)}</g>{radish(.85)}</g>'
    bcar = f'<g id="bcar"><g transform="translate(0,-150) rotate(-18) scale(.62)">{carrot(1)}<g>{ctop(.9)}</g></g></g>'
    BUN2 = BUNNY.replace('<g id="b-armL">', bcar + '<g id="b-armL">', 1)
    mithu = f'<g filter="url(#f3d)"><g transform="translate({MI[0]},{MI[1]}) scale({MS})"><g id="mbob"><g id="mbody">{MITHU}</g></g></g></g>'
    golu = (f'<ellipse cx="{GX}" cy="{GY+8}" rx="150" ry="22" fill="#4a2a1a" opacity=".22"/>'
            f'<g id="pgolu" transform="translate({GX},{GY}) scale({GS})"><g id="rgolu"><g id="lean"><g id="gsq"><g id="gwrap" filter="url(#f3d)">{GOLU}</g></g></g></g></g>')
    bunny = f'<g id="pbunny" transform="translate({BUN[0]},{BUN[1]}) scale({BS})"><g id="rbunny"><g filter="url(#f3d)">{BUN2}</g></g></g>'
    svg = f'''<svg id="world" viewBox="0 0 1080 1920" width="1080" height="1920" xmlns="http://www.w3.org/2000/svg">
<defs>{defs}<filter id="fblurH" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="6"/></filter>
<clipPath id="clipBed"><rect x="0" y="0" width="1080" height="{BED_Y+12}"/></clipPath></defs>
<g transform="translate({-X0*Z:.1f},{-Y0*Z:.1f}) scale({Z})">
<rect y="-200" width="1080" height="2320" fill="url(#gSkyG)"/>
<g transform="translate(888,708) scale(.62)"><circle id="sunglow" r="270" fill="url(#gHalo)"/><g>{sunrays}</g><circle r="86" fill="url(#gSunG)"/>
  <ellipse cx="-24" cy="-8" rx="7" ry="11" fill="#9a4a10"/><ellipse cx="24" cy="-8" rx="7" ry="11" fill="#9a4a10"/>
  <path d="M-26,18 q26,22 52,0" stroke="#9a4a10" stroke-width="6" fill="none" stroke-linecap="round"/><ellipse cx="-40" cy="12" rx="12" ry="7" fill="#ff9a7a" opacity=".6"/><ellipse cx="40" cy="12" rx="12" ry="7" fill="#ff9a7a" opacity=".6"/></g>
{cloud("cl0", 140, 760, .8)}{cloud("cl1", 700, 880, .6)}{cloud("cl2", 420, 980, .45)}
<g filter="url(#fblurH)"><ellipse cx="200" cy="1390" rx="720" ry="230" fill="url(#gHillW1)"/><ellipse cx="960" cy="1410" rx="680" ry="250" fill="url(#gHillW2)"/></g>
<rect x="0" y="1170" width="1080" height="260" fill="url(#gHaze)" opacity=".55"/>
<rect x="0" y="1420" width="1080" height="560" fill="url(#gGround)"/>
<g>{motes}</g>
{frost}
{hut()}
{fence()}
{mithu}
{bed()}
<g clip-path="url(#clipBed)">{veg_hidden()}</g>
{soil_front()}
{plant()}
{crate()}
{golu}
{bunny}
{speedv}
{stars}
{peas}{nbs}
{sparkle("sp1", S1, BED_Y-220, 1.2)}{sparkle("sp2", POD[0], POD[1], 1.1)}{sparkle("sp3", S3, BED_Y-120, 1.2)}
{qm(1, S1, 1330)}{qm(2, POD[0]+40, 1260)}{qm(3, S3, 1330)}
{flyC}{flyR}
</g>
{conf}
</svg>'''
    css = """
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-latin-800-normal.woff2) format("woff2");font-weight:800}
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-devanagari-800-normal.woff2) format("woff2");font-weight:800;unicode-range:U+0900-097F,U+1CD0-1CF9,U+200C-200D,U+20A8,U+20B9,U+25CC,U+A830-A839,U+A8E0-A8FF}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#f6d6c2}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Baloo2,sans-serif}
#cam{position:absolute;inset:0}
#punch{position:absolute;inset:0;transform-origin:50% 60%}
#world{position:absolute;inset:0}
#ovl{position:absolute;inset:0}
.word{position:absolute;left:60px;width:860px;top:428px;text-align:center;line-height:1.08;white-space:nowrap}
.word .hi{font-size:124px;font-weight:800;-webkit-text-stroke:16px #fff;paint-order:stroke fill;text-shadow:0 10px 0 rgba(20,20,60,.22)}
.word .en{font-size:80px;font-weight:800;-webkit-text-stroke:14px #fff;paint-order:stroke fill;margin-top:4px;text-shadow:0 8px 0 rgba(20,20,60,.22)}
.badge{position:absolute;top:296px;left:60px;padding:10px 24px;border-radius:40px;background:rgba(255,255,255,.94);color:#e65100;font-size:34px;font-weight:800;box-shadow:0 6px 0 rgba(20,20,60,.2)}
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
