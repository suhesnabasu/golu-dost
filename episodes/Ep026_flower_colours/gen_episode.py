"""Golu & Dost Ep 26 — गोलू के रंग #2: फूलों के रंग | Golu's Colours #2 — Flower Colours (soft-3D glossy).
Golu's winter FLOWER GARDEN beside his hut on a sunny December morning. Golu sniffs a fallen marigold bloom — it hops onto
his trunk tip ("फूल मेरी नाक पर!") → नारंगी Orange (same as his scarf), गुलाबी Pink rose (Bunny waits "मेरी बारी?"),
बैंगनी Purple petunia (kids answer; a fallen bloom lands on Mithu = hat #19), भूरा Brown clay pot. Recap, "फूल देखो, तोड़ो मत!", loop.
usage: python3 gen_episode.py <project dir>   (needs timing.json next to this file and <proj>/assets/lips.json)"""
import json, math, sys, os, random
PROJ = sys.argv[1]; BEAT = 0.5
HERE = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(f"{HERE}/timing.json")); DUR = T["DUR"]; D = T["D"]
CUE = dict((k, v) for k, v in T["CUES"])
lips = json.load(open(f"{PROJ}/assets/lips.json"))
END = lambda lid: CUE[lid] + D[lid]
def f(v): return f"{v:.3f}"

# ---- Golu v2 + his Ep20 winter clothes (cap, sweater, sleeves, yellow mittens) — scarf + yellow knot on top
exec(open(f"{HERE}/golu_rig_ep20.py").read())
for k in ('id="g-cap" opacity="0"', 'id="g-sweat" opacity="0"'):
    assert k in GOLU; GOLU = GOLU.replace(k, k.replace(' opacity="0"', ''))
GOLU = GOLU.replace('class="sleeve" opacity="0"', 'class="sleeve"').replace('class="gmit" opacity="0"', 'class="gmit"')
F3D = tsrc[tsrc.index('<filter id="f3d"'):tsrc.index('</filter>') + len('</filter>')]
MITHU = open(f"{HERE}/mithu_src.txt").read()
BUNNY = open(f"{HERE}/bunny_v2.svg.txt").read()

def lg(id_, stops, x2=0, y2=1):
    return f'<linearGradient id="{id_}" x1="0" y1="0" x2="{x2}" y2="{y2}">' + "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops) + '</linearGradient>'

# ---- flowers (glossy, no outlines) — colours checked by the script review: deep orange / clear pink / true purple / mid-brown
def marigold(r=40):
    """गेंदा: ruffled deep-orange pompom (local origin = centre)"""
    out = f'<circle r="{r}" fill="url(#gMari)"/>'
    for ring, (rr, n, pr) in enumerate(((r * .78, 12, r * .34), (r * .5, 9, r * .3), (r * .22, 6, r * .24))):
        for i in range(n):
            a = 2 * math.pi * i / n + ring * .3
            out += f'<circle cx="{rr*math.cos(a):.1f}" cy="{rr*math.sin(a):.1f}" r="{pr:.1f}" fill="{["#ff9a2a","#ff7f12","#ffad45"][ring]}"/>'
    out += f'<circle r="{r*.18:.1f}" fill="#e8590c"/><ellipse cx="{-r*.35:.1f}" cy="{-r*.42:.1f}" rx="{r*.28:.1f}" ry="{r*.14:.1f}" fill="#fff3d0" opacity=".55"/>'
    return out
def rose(r=34):
    """clear pink rose bloom (spiral)"""
    return (f'<circle r="{r}" fill="url(#gRose)"/>'
            f'<path d="M{-r*.55:.0f},{r*.1:.0f} Q{-r*.5:.0f},{-r*.6:.0f} {r*.1:.0f},{-r*.55:.0f} Q{r*.65:.0f},{-r*.35:.0f} {r*.5:.0f},{r*.2:.0f}" stroke="#e0457f" stroke-width="{r*.13:.1f}" fill="none" stroke-linecap="round"/>'
            f'<path d="M{-r*.2:.0f},{r*.05:.0f} Q{-r*.15:.0f},{-r*.3:.0f} {r*.15:.0f},{-r*.22:.0f} Q{r*.3:.0f},{-r*.05:.0f} {r*.12:.0f},{r*.12:.0f}" stroke="#e0457f" stroke-width="{r*.11:.1f}" fill="none" stroke-linecap="round"/>'
            f'<path d="M{-r*.75:.0f},{r*.35:.0f} Q0,{r*1.0:.0f} {r*.75:.0f},{r*.35:.0f}" stroke="#ffc2da" stroke-width="{r*.1:.1f}" fill="none" stroke-linecap="round" opacity=".8"/>'
            f'<ellipse cx="{-r*.38:.0f}" cy="{-r*.5:.0f}" rx="{r*.25:.0f}" ry="{r*.12:.0f}" fill="#fff" opacity=".5"/>')
def petunia(r=34):
    """true-purple 5-lobed trumpet bloom with a dark throat and white star lines"""
    lob = "".join(f'<circle cx="{r*.55*math.cos(2*math.pi*i/5 - math.pi/2):.1f}" cy="{r*.55*math.sin(2*math.pi*i/5 - math.pi/2):.1f}" r="{r*.55:.1f}" fill="url(#gPet)"/>' for i in range(5))
    star = "".join(f'<path d="M0,0 L{r*.8*math.cos(2*math.pi*i/5 - math.pi/2 + .63):.1f},{r*.8*math.sin(2*math.pi*i/5 - math.pi/2 + .63):.1f}" stroke="#c9a8f5" stroke-width="{r*.07:.1f}" stroke-linecap="round" opacity=".8"/>' for i in range(5))
    return (lob + star + f'<circle r="{r*.26:.1f}" fill="#3b1a6e"/><circle r="{r*.1:.1f}" fill="#ffe27a"/>'
            f'<ellipse cx="{-r*.45:.0f}" cy="{-r*.55:.0f}" rx="{r*.25:.0f}" ry="{r*.12:.0f}" fill="#fff" opacity=".45"/>')
def leaf(x, y, a, s=1.0, g="gLeafR"):
    return f'<ellipse cx="{x}" cy="{y}" rx="{30*s:.0f}" ry="{15*s:.0f}" fill="url(#{g})" transform="rotate({a} {x} {y})"/>'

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
    rg("gHalo", [(0, "#fff4cc"), (.45, "#fff0c088"), (1, "#fff0c000")], "50%", "50%", "50%"),
    rg("gHillW1", [(0, "#c6d8ef"), (1, "#9fb6dc")], "40%", "20%", "80%"),
    rg("gHillW2", [(0, "#d4dcef"), (1, "#aab8dc")], "60%", "20%", "80%"),
    rg("gWin", [(0, "#f4fbff"), (.6, "#d6ecff"), (1, "#a9d0f2")], "50%", "45%", "70%"),
    rg("gLeafR", [(0, "#a8f07a"), (.6, "#4fbf3a"), (1, "#2a8a24")], "40%", "30%", "80%"),
    rg("gLeafD", [(0, "#8fd86a"), (.6, "#3f9f34"), (1, "#22701e")], "40%", "30%", "80%"),
    rg("gMari", [(0, "#ffb347"), (.6, "#ff8a1a"), (1, "#e8590c")], "40%", "35%", "75%"),
    rg("gRose", [(0, "#ffc4dc"), (.55, "#ff7fb0"), (1, "#e6508e")], "40%", "35%", "75%"),
    rg("gPet", [(0, "#b48cf0"), (.55, "#7b4fc9"), (1, "#5a2fa8")], "40%", "35%", "75%"),
    rg("gScarfT", [(0, "#ffb055"), (.55, "#ff8a1a"), (1, "#e8590c")], "40%", "30%", "80%"),
    rg("gPot", [(0, "#b07a52"), (.55, "#8a5a36"), (1, "#653e22")], "35%", "30%", "80%"),
    lg("gSkyG", [(0, "#a9cdee"), (.6, "#dcebfa"), (1, "#f3f7ff")]),
    lg("gHaze", [(0, "#ffffff00"), (.5, "#ffffffcc"), (1, "#ffffff00")]),
    lg("gGround", [(0, "#cfe3a8"), (1, "#9cc27a")]),
    lg("gSoil", [(0, "#8f6a4e"), (1, "#5e3f2a")]),
    lg("gWall", [(0, "#fff4dc"), (1, "#f0d6a8")]),
    lg("gRoof", [(0, "#e2735a"), (1, "#a8443a")]),
    lg("gWood", [(0, "#d99a5b"), (1, "#a8693a")]),
])

# ---- layout (WORLD coords inside the zoomed world group)
GX, GY, GS = 300, 1720, .74                 # Golu, left in front of the hut door
BED_Y = 1600                                # top of the flower bed soil
S1, S2 = 480, 590                           # marigold bush (front, base MARI_Y), rose bush (bed)
MARI_Y = 1790
POT = (700, 1665)                           # clay pot base centre (pot height 104)
POT_TOP = POT[1] - 104
BUN = (830, 1612); BS = .5                  # Bunny standing on an upturned crate (top 1612)
MI = (290, 1122); MS = .7                   # Mithu on the hut roof peak
HAT_W = (MI[0] + 18 * MS, MI[1] - 236 * MS) # Mithu's crown
Z, X0, Y0 = 1.3, 125, 423                   # whole-world zoom: world (x,y) -> screen ((x-X0)*Z, (y-Y0)*Z)
def SC(x, y): return (x - X0) * Z, (y - Y0) * Z
TIPL = (40, -238)                           # trunk-tip flower spot (Golu-local, inside #g-trunk)
MB = (446, 1552)                        # the fallen marigold bloom resting on the marigold bush (world)
UB = (POT[0] + 16, POT_TOP + 6)             # the fallen purple bloom resting on the pot soil (world)

def tip_world(trot, lrot=0.0, lx=0.0, base=-30):
    """world position of the trunk-tip flower for a trunk rotation (GSAP rotation is absolute; drawn shape = rotation 0)"""
    x, y = TIPL[0], TIPL[1] + 352
    a = math.radians(trot)
    x, y = x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)
    y -= 352
    b = math.radians(lrot)
    x, y = x * math.cos(b) - y * math.sin(b) + lx, x * math.sin(b) + y * math.cos(b)
    return GX + GS * x, GY + GS * y

WORDS = [
    ("wWow", "आहा, ख़ुशबू!", "Mmm, flowers!", "#e65100", "#1565c0"),
    ("wOrange", "नारंगी", "Orange", "#ef6c00", "#1565c0"),
    ("wTell1", "तुम बताओ!", "You tell!", "#d81b60", "#1565c0"),
    ("wPink", "गुलाबी", "Pink", "#e91e63", "#1565c0"),
    ("wTell2", "तुम बताओ!", "You tell!", "#d81b60", "#1565c0"),
    ("wPurple", "बैंगनी", "Purple", "#6a2fc2", "#1565c0"),
    ("wBrown", "भूरा", "Brown", "#7a4a26", "#1565c0"),
    ("wAgain", "चलो फिर से!", "Let's do it again!", "#2e7d32", "#1565c0"),
    ("wMoral", "फूल देखो, तोड़ो मत!", "Look, don't pick!", "#2e7d32", "#1565c0"),
    ("wYou", "तुम्हारे कपड़े किस रंग के हैं?", "What colour are your clothes?", "#6a1fc2", "#1565c0"),
    ("wBye", "कल फिर मिलेंगे!", "See you tomorrow!", "#6a1fc2", "#1565c0"),
]
RECAP = [("नारंगी", "Orange", "#ef6c00"), ("गुलाबी", "Pink", "#e91e63"), ("बैंगनी", "Purple", "#6a2fc2"), ("भूरा", "Brown", "#7a4a26")]
def overlays():
    w = '<div class="badge">गोलू के रंग #2 · Golu\'s Colours</div>'
    for i, hi, en, hc, ec in WORDS:
        st = ' style="left:200px"' if i == "wOrange" else ''
        w += f'<div class="word" id="{i}"{st}><div class="hi" style="color:{hc}">{hi}</div><div class="en" style="color:{ec}">{en}</div></div>'
    # recap pills: one per colour, popping in on the beat (Hindi row + English row)
    w += '<div id="recap" class="recap">' + "".join(
        f'<div class="pill" id="rc{i}"><div class="dot" style="background:{c}"></div><div class="ph" style="color:{c}">{hi}</div><div class="pe">{en}</div></div>'
        for i, (hi, en, c) in enumerate(RECAP)) + '</div>'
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
def g_nod(t): tl(f'tl.fromTo("#g-head",{{y:0}},{{y:14,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{f(t)});')
def b_hop(t, h=40, d=.18): tl(f'tl.fromTo("#rbunny",{{y:0}},{{y:{-h},duration:{d},yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def bunny_cheer(t, hold=.8):
    barm("L", 120, t, .18); barm("R", -120, t + .06, .18)
    barm("L", 0, t + hold, .3, "power2.inOut"); barm("R", 0, t + hold + .06, .3, "power2.inOut")
def cam(t, s, px, py, d=.5, ease="power2.inOut"):
    """zoom by s keeping WORLD point (px,py) fixed on screen; clamped so no blank edge shows"""
    px, py = SC(px, py)
    x = min(0, max(1080 * (1 - s), px * (1 - s))); y = min(0, max(1920 * (1 - s), py * (1 - s)))
    tl(f'tl.to("#cam",{{scale:{s},x:{x:.1f},y:{y:.1f},duration:{d},ease:"{ease}"}},{f(t)});')
def ears(t, a, d=.3):
    tl(f'tl.to("#g-ear",{{rotation:{-a},duration:{d},ease:"power2.out"}},{f(t)}); tl.to("#g-ear2",{{rotation:{a},duration:{d+.05},ease:"power2.out"}},{f(t+.06)});')
def tfr(x, y, r=0, s=1.0): return f"translate({x:.1f},{y:.1f}) rotate({r:.1f}) scale({s:.3f})"
def fly(sel, t, p0, p1, r0, r1, s0, s1, d=.6, lift=150, hide=True, mid=None):
    mid = mid or ((p0[0] + p1[0]) / 2, min(p0[1], p1[1]) - lift)
    tl(f'tl.set("{sel}",{{opacity:1}},{f(t)});')
    tl(f'tl.fromTo("{sel}",{{attr:{{transform:"{tfr(*p0, r0, s0)}"}}}},{{attr:{{transform:"{tfr(*mid, (r0+r1)/2, (s0+s1)/2)}"}},duration:{d/2},ease:"power2.out",immediateRender:false}},{f(t)});')
    tl(f'tl.fromTo("{sel}",{{attr:{{transform:"{tfr(*mid, (r0+r1)/2, (s0+s1)/2)}"}}}},{{attr:{{transform:"{tfr(*p1, r1, s1)}"}},duration:{d/2},ease:"power2.in",immediateRender:false}},{f(t+d/2)});')
    if hide: tl(f'tl.set("{sel}",{{opacity:0}},{f(t+d)});')
def sway(sel, t, n=4, a=6, d=.14, o="50% 100%"):
    tl(f'tl.fromTo("{sel}",{{rotation:{-a}}},{{rotation:{a},transformOrigin:"{o}",duration:{d},yoyo:true,repeat:{2*n-1},ease:"sine.inOut",immediateRender:false}},{f(t)}); tl.to("{sel}",{{rotation:0,transformOrigin:"{o}",duration:.15}},{f(t+2*n*d)});')
def bounce(sel, t, s=1.22, o="50% 50%"):
    tl(f'tl.fromTo("{sel}",{{scale:1}},{{scale:{s},transformOrigin:"{o}",duration:.14,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def qmark(k, t, d):
    tl(f'tl.fromTo("#q{k}",{{opacity:0,scale:.2}},{{opacity:1,scale:1,transformOrigin:"50% 50%",duration:.3,ease:"back.out(2.4)",immediateRender:false}},{f(t)});')
    tl(f'tl.to("#q{k}",{{rotation:12,transformOrigin:"50% 100%",duration:.25,yoyo:true,repeat:{max(1,int(d/.25)-2)},ease:"sine.inOut"}},{f(t+.3)}); tl.to("#q{k}",{{opacity:0,scale:.4,duration:.18}},{f(t+d)});')
def sparkle_at(k, t):
    tl(f'tl.fromTo("#sp{k}",{{opacity:0,scale:.3}},{{opacity:1,scale:1.15,transformOrigin:"50% 50%",duration:.25,ease:"back.out(2)",immediateRender:false}},{f(t)}); tl.to("#sp{k}",{{opacity:0,scale:1.4,duration:.35}},{f(t+.45)});')

HOOK_TR, HOOK_LR, HOOK_LX = 0, 12, 40        # sniff pose: trunk toward the marigold bush, lean right

def build():
    tl('gsap.set(".word",{opacity:0,scale:.3}); gsap.set(".conf",{opacity:0}); gsap.set(".qm",{opacity:0}); gsap.set(".spk",{opacity:0}); gsap.set(".pill",{opacity:0,scale:.3}); gsap.set(".heart",{opacity:0});')
    tl('gsap.set("#g-trunk",{svgOrigin:"0 -352",rotation:-30}); gsap.set("#g-ear",{svgOrigin:"-90 -380"}); gsap.set("#g-ear2",{svgOrigin:"90 -380"});')
    tl('gsap.set("#b-earL",{svgOrigin:"-40 -300"}); gsap.set("#b-earR",{svgOrigin:"44 -300"}); gsap.set("#cam",{transformOrigin:"0px 0px"});')
    tl('gsap.set("#flyM,#flyU,#m-hat,#g-tipflower,#breeze",{opacity:0});')
    nb = int(DUR / BEAT)
    # idle life (finite repeats)
    tl(f'tl.to("#g-body",{{scaleY:.955,scaleX:1.022,svgOrigin:"0 0",duration:{BEAT/2},yoyo:true,repeat:{nb*2-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#g-head",{{y:8,rotation:2,svgOrigin:"0 -240",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.1);')
    tl(f'tl.to("#m-wing",{{rotation:-6,svgOrigin:"-24 -140",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#mbob",{{y:-8,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.2);')
    tl(f'tl.to("#b-head",{{rotation:3,svgOrigin:"0 -150",duration:{BEAT},yoyo:true,repeat:{nb-3},ease:"sine.inOut"}},0.15);')
    for sel, ph in (("#mari", 0.0), ("#rosew", 0.35), ("#petw", 0.7)):
        tl(f'tl.fromTo("{sel}",{{rotation:-1.6}},{{rotation:1.6,transformOrigin:"50% 100%",duration:{BEAT*2},yoyo:true,repeat:{nb//2-2},ease:"sine.inOut",immediateRender:false}},{ph});')
    for i, d in enumerate([50, -40, 30]): tl(f'tl.fromTo("#cl{i}",{{x:0}},{{x:{d},duration:{DUR},ease:"none"}},0);')
    tl(f'tl.fromTo("#sunglow",{{opacity:.7}},{{opacity:1,duration:{DUR},ease:"none"}},0);')
    for k in range(int(DUR / 3)):
        t = 2.6 + k * 3.0
        if t > DUR - 1.5: break
        tl(f'tl.fromTo("#g-ear",{{rotation:0}},{{rotation:-8,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{t:.2f}); tl.fromTo("#g-ear2",{{rotation:0}},{{rotation:8,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{t+.12:.2f});')
    # ===== HOOK (frame 1): Golu leans over the marigold bush, sniffing the fallen bloom; card "वाह, फूल!"
    tl(f'tl.set("#lean",{{rotation:{HOOK_LR},x:{HOOK_LX},svgOrigin:"0 0"}},0); tl.set("#g-trunk",{{rotation:{HOOK_TR},svgOrigin:"0 -352"}},0); tl.set("#g-armR",{{rotation:-40,svgOrigin:"128 -226"}},0);')
    tl('tl.set("#wWow",{opacity:1,scale:.92},0); tl.to("#wWow",{scale:1,duration:.3,ease:"back.out(3)"},0.02);')
    tl('tl.set("#g-eyes",{opacity:0},0); tl.set("#g-happy",{opacity:1},0);')          # eyes closed: blissful sniff
    tl(f'tl.set("#g-eyes",{{opacity:1}},{f(T["hop"])}); tl.set("#g-happy",{{opacity:0}},{f(T["hop"])});')
    tl('tl.set(".bpup",{x:-14,y:6},0); tl.set(".mpup",{x:8,y:6},0);')
    sn = T["hop"] - .1
    tl(f'tl.fromTo("#g-trunk",{{rotation:{HOOK_TR}}},{{rotation:{HOOK_TR-6},svgOrigin:"0 -352",duration:.2,yoyo:true,repeat:{max(1, int(sn/.2)) | 1},ease:"sine.inOut",immediateRender:false}},0.1);')
    word_out("wWow", T["hop"] + .3)
    # a breeze puff: the fallen bloom hops onto the OUTSIDE of the trunk tip
    hp = T["hop"]
    tl(f'tl.set("#breeze",{{opacity:1}},{f(hp-.1)}); tl.fromTo("#breeze",{{x:-60}},{{x:60,duration:.45,ease:"power1.out",immediateRender:false}},{f(hp-.1)}); tl.to("#breeze",{{opacity:0,duration:.2}},{f(hp+.25)});')
    tl(f'tl.set("#mbloom",{{opacity:0}},{f(hp)});')
    fly("#flyM", hp, MB, tip_world(HOOK_TR, HOOK_LR, HOOK_LX), 0, 40, .8, GS * .8, .45, 70)
    st = T["stick"]
    tl(f'tl.set("#g-tipflower",{{opacity:1}},{f(st)}); tl.fromTo("#g-tipflower",{{scale:.6}},{{scale:1,transformOrigin:"50% 50%",duration:.3,ease:"back.out(3)",immediateRender:false}},{f(st)});')
    tl(f'tl.fromTo("#punch",{{scale:1}},{{scale:1.05,duration:.1,yoyo:true,repeat:1,immediateRender:false}},{f(st)});')
    sparkle_at(0, st)
    # surprise → cross-eyed look at the trunk tip, giggle
    tl(f'tl.to("#lean",{{rotation:0,x:0,svgOrigin:"0 0",duration:.35,ease:"power2.out"}},{f(st+.1)});')
    trunk(-40, st + .1, .35)
    tl(f'tl.to("#gwrap .pup",{{x:16,y:-26,duration:.15}},{f(st+.15)});')
    garm("R", 0, st + .2, .3, "power2.inOut")
    g_hop(CUE["h2"] + .1, 22)
    happy(END("h2") - .4, END("h2") + .2)
    # ===== ORANGE: proud look down at his scarf
    o = T["orange"]
    card("wOrange", o, END("o3") + .1)
    cam(o - .1, 1.3, X0, 1538, .5)
    look(-10, o, 30); trunk(-36, o, .3)
    tl(f'tl.fromTo("#g-tipflower",{{rotation:-14}},{{rotation:14,transformOrigin:"50% 50%",duration:.15,yoyo:true,repeat:3,ease:"sine.inOut",immediateRender:false}},{f(o)});')
    garm("L", 70, CUE["o1b"], .25); garm("L", 0, END("o1b") + .1, .3, "power2.inOut")     # pats his scarf
    tl(f'tl.fromTo("#scarfglow",{{opacity:0}},{{opacity:.9,duration:.2,yoyo:true,repeat:3,immediateRender:false}},{f(CUE["o1b"])});')
    happy(END("o1b") - .3, END("o3"))
    cam(CUE["o2"] - .1, 1.0, 540, 1300, .5)
    mithu_talk(CUE["o2"], D["o2"]); mlook(10, CUE["o2"], 10)
    look(-20, CUE["o2"], -26); bounce("#g-tipflower", CUE["o3"] + .05); bounce("#g-tipflower", CUE["o3"] + D["o3"] * .55)
    b_hop(CUE["o3"], 22)
    # ===== PINK: Golu points at the rose bush; Bunny zooms, stops, raises her paw and waits
    pk = T["pink"]
    look(18, pk, 10); trunk(30, pk, .3); sway("#rosew", pk + .1, 3, 5)
    z = T["zoomB"]
    tl(f'tl.to("#rbunny",{{x:-70,duration:.14,ease:"power3.in"}},{f(z)}); tl.to("#rbunny",{{x:-56,duration:.2,ease:"back.out(3)"}},{f(z+.14)}); tl.to("#rbunny",{{x:0,duration:.35,ease:"power2.inOut"}},{f(z+.4)});')
    tl(f'tl.set("#speedv",{{opacity:1}},{f(z)}); tl.to("#speedv",{{opacity:0,duration:.2}},{f(z+.2)});')
    barm("R", -110, T["paw"] - .05, .22); tl(f'tl.to("#b-armR",{{rotation:-96,svgOrigin:"60 -148",duration:.2,yoyo:true,repeat:5,ease:"sine.inOut"}},{f(T["paw"]+.25)});')
    blook(-6, T["paw"], -10); look(26, T["paw"] + .1, 0); trunk(-30, T["paw"], .3, "power2.inOut")
    g_nod(T["nod"]); happy(T["nod"], T["nod"] + .4)
    p1 = T["pause1"]
    card("wTell1", p1, T["ans1"] + .05, False); qmark(1, p1, .95)
    cam(p1, 1.1, 1000, 1500, .5)
    barm("R", 0, T["ans1"] + .1, .3, "power2.inOut")
    a1 = T["ans1"]
    sway("#rosew", a1, 3, 7); sparkle_at(1, a1 + .05)
    card("wPink", a1 + .05, END("p5") + .1)
    cam(a1 + .2, 1.0, 540, 1300, .5)
    bhappy(a1, END("p5") + .2); b_hop(a1 + .05, 30)
    mithu_talk(CUE["p4"], D["p4"]); mlook(14, CUE["p4"], 10)
    bunny_cheer(CUE["p5"], .8); happy(CUE["p5"], END("p5"))
    for k in range(3): bounce(f"#rb{k}", CUE["p5"] + .1 + k * .25)
    # ===== PURPLE: the petunia in the pot sways; kids answer; the fallen bloom becomes Mithu's hat #19
    pu = T["purple"]
    look(26, pu, 18); trunk(36, pu, .3); sway("#petw", pu + .1, 3, 6); blook(-26, pu, 12)
    p2 = T["pause2"]
    card("wTell2", p2, T["ans2"] + .05, False); qmark(2, p2, .95)
    trunk(-30, p2 + .2, .3, "power2.inOut")
    a2 = T["ans2"]
    card("wPurple", a2 + .05, END("u5") + .1)
    sparkle_at(2, a2)
    tl(f'tl.set("#ubloom",{{opacity:0}},{f(T["shoot"])});')
    fly("#flyU", T["shoot"], UB, HAT_W, 0, -14, 1.0, .7, .7, mid=(520, 1090))
    look(-14, T["shoot"] + .2, -30); blook(-30, T["shoot"] + .2, -30); mlook(6, T["shoot"], -16)
    hl = T["hat"]
    tl(f'tl.set("#m-hat",{{opacity:1}},{f(hl)}); tl.fromTo("#m-all",{{scaleY:1}},{{scaleY:.86,svgOrigin:"0 0",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(hl)});')
    sparkle_at(3, hl)
    mithu_talk(CUE["u3"], D["u3"]); mithu_talk(CUE["u4"], D["u4"])
    tl(f'tl.to("#mbody",{{scale:1.06,svgOrigin:"0 -100",duration:.25,yoyo:true,repeat:3,ease:"sine.inOut"}},{f(CUE["u3"])});')
    happy(CUE["u3"], END("u5") + .2); bhappy(CUE["u3"] + .1, END("u5") + .2)
    b_hop(CUE["u5"], 24); g_hop(CUE["u5"] + .1, 18)
    # ===== BROWN: the clay pot — Golu points, the pot bounces tok-tok
    br = T["brown"]
    look(28, br, 22); trunk(40, br, .3); blook(-24, br, 18)
    cam(br, 1.1, 1000, 1500, .5)
    bounce("#potw", CUE["b1"] + D["b1"] * .55, 1.12, "50% 100%"); bounce("#potw", CUE["b1"] + D["b1"] * .55 + .3, 1.08, "50% 100%")
    card("wBrown", CUE["b1"] + D["b1"] * .55, END("b3") + .1)
    trunk(-30, END("b1") + .1, .3, "power2.inOut")
    cam(CUE["b2"], 1.0, 540, 1300, .5)
    mithu_talk(CUE["b2"], D["b2"]); bounce("#potw", CUE["b3"] + .1, 1.1, "50% 100%"); happy(CUE["b3"], END("b3"))
    # ===== RECAP "चलो फिर से!" — one pill per colour, each object bounces on its word
    ag = T["again"]
    card("wAgain", ag, END("y0") + .15)
    garm("L", 110, ag, .22); garm("R", -110, ag + .06, .22); g_hop(ag + .05, 24)
    garm("L", 0, END("y0") + .1, .3, "power2.inOut"); garm("R", 0, END("y0") + .16, .3, "power2.inOut")
    objs = [("#g-tipflower", "50% 50%", (-10, 30)), ("#rosew", "50% 100%", (20, 10)), ("#m-hat", "50% 100%", (-14, -30)), ("#potw", "50% 100%", (28, 22))]
    for line, t0, dur in (("y1", CUE["y1"], D["y1"]), ("y2", CUE["y2"], D["y2"])):
        for i, (sel, o, lk) in enumerate(objs):
            t = t0 + dur * (i + .1) / 4.1
            bounce(sel, t, 1.25, o)
            tl(f'tl.fromTo("#rc{i}",{{scale:1}},{{scale:1.18,duration:.14,yoyo:true,repeat:1,immediateRender:false}},{f(t)});')
            if line == "y1":
                tl(f'tl.fromTo("#rc{i}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.25,ease:"back.out(2.4)",immediateRender:false}},{f(t-.02)});')
                look(lk[0], t, lk[1])
    tl(f'tl.to(".pill",{{opacity:0,scale:.6,duration:.2,ease:"power2.in"}},{f(END("y2")+.15)});')
    bhappy(CUE["y2"], END("y2")); b_hop(CUE["y2"] + .1, 20)
    # ===== LESSON: gentle sniff from a distance; Golu sets the marigold back on the bush (loop prep); hearts
    m = T["lesson"]
    word_in("wMoral", m); word_out("wMoral", END("l2") + .2)
    tl(f'tl.fromTo("#wMoral .en",{{scale:1}},{{scale:1.1,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{f(CUE["l2"])});')
    tl(f'tl.to("#lean",{{rotation:{HOOK_LR},x:{HOOK_LX},svgOrigin:"0 0",duration:.4,ease:"power2.inOut"}},{f(m)});')
    trunk(HOOK_TR, m, .4, "power2.inOut")
    tl(f'tl.set("#g-tipflower",{{opacity:0}},{f(m+.45)});')
    fly("#flyM", m + .45, tip_world(HOOK_TR, HOOK_LR, HOOK_LX), MB, 40, 0, GS * .8, .8, .4, 40)
    tl(f'tl.set("#mbloom",{{opacity:1}},{f(m+.85)});')
    tl(f'tl.to("#lean",{{rotation:0,x:0,svgOrigin:"0 0",duration:.35,ease:"power2.out"}},{f(m+.95)});'); trunk(-30, m + .95, .35)
    happy(m + .9, END("l2"))
    for k in range(3):
        t = CUE["l2"] + k * .18
        tl(f'tl.fromTo("#ht{k}",{{opacity:0,y:0,scale:.5}},{{opacity:1,y:-120,scale:1,duration:.9,ease:"power1.out",immediateRender:false}},{f(t)}); tl.to("#ht{k}",{{opacity:0,duration:.25}},{f(t+.9)});')
    b_hop(CUE["l2"], 22); bhappy(CUE["l2"], END("l2"))
    random.seed(26)
    for k in range(30):
        x0 = random.uniform(80, 1000); dly = random.uniform(0, .9); rot = random.uniform(-540, 540)
        tl(f'tl.fromTo("#cf{k}",{{x:{x0:.0f},y:700,rotation:0,opacity:1}},{{x:{x0 + random.uniform(-120,120):.0f},y:{random.uniform(1500,1900):.0f},rotation:{rot:.0f},duration:2.2,ease:"power1.in",immediateRender:false}},{f(CUE["l2"]+dly)}); tl.set("#cf{k}",{{opacity:0}},{f(CUE["l2"]+dly+2.2)});')
    # ===== YOU? push in on Golu, 1 s pause
    y0 = T["you"]
    cam(y0 - .15, 1.2, X0, 1000, .5)          # Bunny slides fully out of frame (Shorts buttons zone)
    look(0, y0, 6); blook(-20, y0, 0)
    tl(f'tl.to("#lean",{{rotation:-4,svgOrigin:"0 0",duration:.35,ease:"power2.out"}},{f(y0)}); tl.to("#lean",{{rotation:0,svgOrigin:"0 0",duration:.35}},{f(T["bye"]-.3)});')
    card("wYou", y0, T["bye"] - .05)
    garm("R", -70, T["pause3"], .3); garm("R", 0, T["bye"] - .1, .3, "power2.inOut")
    # ===== BYE + loop pose
    by = T["bye"]
    cam(by - .1, 1.0, 540, 1300, .45)
    word_in("wBye", by); word_out("wBye", T["loop"])
    happy(by + .05, END("e2") + .2)
    tl(f'tl.to("#g-trunk",{{rotation:-80,svgOrigin:"0 -352",duration:.25,yoyo:true,repeat:3,ease:"sine.inOut"}},{f(by+.1)}); tl.to("#g-trunk",{{rotation:-30,svgOrigin:"0 -352",duration:.3}},{f(by+1.15)});')
    barm("R", -120, CUE["e3"], .2); tl(f'tl.to("#b-armR",{{rotation:-100,svgOrigin:"60 -148",duration:.15,yoyo:true,repeat:3}},{f(CUE["e3"]+.2)});'); barm("R", 0, CUE["e3"] + .9, .3, "power2.inOut")
    # Mithu bows: his petunia hat slides back into the pot (loop prep)
    e3 = CUE["e3"]
    tl(f'tl.to("#m-all",{{rotation:22,svgOrigin:"0 0",duration:.25,yoyo:true,repeat:1,ease:"power2.inOut"}},{f(e3)});')
    tl(f'tl.set("#m-hat",{{opacity:0}},{f(e3+.25)});')
    fly("#flyU", e3 + .25, HAT_W, UB, -14, 0, .7, 1.0, .55, mid=(500, 1140))
    tl(f'tl.set("#ubloom",{{opacity:1}},{f(e3+.8)});')
    # loop: Golu leans back over the marigold, eyes closed (= frame 1), card "वाह, फूल!"
    lp = T["loop"]
    tl(f'tl.to("#lean",{{rotation:{HOOK_LR},x:{HOOK_LX},svgOrigin:"0 0",duration:.4,ease:"power2.inOut"}},{f(lp)}); tl.to("#g-trunk",{{rotation:{HOOK_TR},svgOrigin:"0 -352",duration:.4,ease:"power2.inOut"}},{f(lp)});')
    garm("R", -40, lp, .4, "power2.inOut")
    tl(f'tl.set("#g-eyes",{{opacity:0}},{f(lp+.3)}); tl.set("#g-happy",{{opacity:1}},{f(lp+.3)});')
    blook(-14, lp, 6); mlook(8, lp, 6)
    sway("#mari", lp - .2, 2, 4)
    word_in("wWow", DUR - .5, False)
    # blinks (offset)
    t = 3.4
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

# ---- Golu: marigold bloom at the trunk tip (inside #g-trunk, follows the trunk) + scarf glow for "मेरा मफ़लर भी!"
TRUNK_END = '<ellipse cx="70" cy="-268" rx="9" ry="6" fill="#5470c4"/>'
assert TRUNK_END in GOLU
GOLU = GOLU.replace(TRUNK_END, TRUNK_END + f'<g transform="translate({TIPL[0]},{TIPL[1]})"><g id="g-tipflower">{marigold(32)}</g></g>', 1)
FLAP = '<path d="M-12,-238 l-34,58 l52,-30z" fill="#ff9a5c"/>'
assert FLAP in GOLU
TAIL = ('<path d="M-40,-232 C-62,-200 -78,-160 -92,-112 L-58,-104 C-50,-150 -36,-190 -22,-226Z" fill="url(#gScarfT)"/>'
        '<path d="M-90,-110 l-4,22 M-80,-108 l-2,22 M-70,-106 l0,22 M-60,-104 l2,20" stroke="#ff9a2a" stroke-width="6" stroke-linecap="round"/>'
        '<path d="M-48,-214 C-60,-186 -70,-160 -78,-128" stroke="#ffc27a" stroke-width="6" fill="none" stroke-linecap="round" opacity=".7"/>')
GOLU = GOLU.replace(FLAP, TAIL + FLAP, 1)
GOLU = GOLU.replace(FLAP, '<ellipse id="scarfglow" cx="0" cy="-232" rx="150" ry="46" fill="#ffe0a0" opacity="0" style="mix-blend-mode:screen"/>' + FLAP, 1)

# ---------------- set ----------------
def hut():
    return ('<g id="hut" transform="translate(125,60)">'
            '<ellipse cx="170" cy="1478" rx="230" ry="24" fill="#4a5a3a" opacity=".2"/>'
            '<rect x="-10" y="1230" width="330" height="245" rx="18" fill="url(#gWall)"/>'
            '<path d="M-60,1250 L165,1060 L390,1250 Q380,1272 360,1268 L165,1104 L-30,1268 Q-52,1272 -60,1250Z" fill="url(#gRoof)"/>'
            '<path d="M-30,1262 L165,1100 L360,1262 L330,1262 L165,1128 L0,1262Z" fill="#c7563f"/>'
            '<path d="M-56,1246 L165,1058 L386,1246" stroke="#ffffff" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round" opacity=".75"/>'
            '<rect x="28" y="1290" width="118" height="100" rx="14" fill="#8a5a30"/>'
            '<rect x="38" y="1300" width="98" height="80" rx="10" fill="url(#gWin)"/>'
            '<path d="M48,1370 L80,1310 M70,1374 L100,1318" stroke="#ffffff" stroke-width="7" stroke-linecap="round" opacity=".6"/>'
            '<path d="M87,1300 V1380 M38,1340 H136" stroke="#8a5a30" stroke-width="8"/>'
            '<rect x="188" y="1300" width="96" height="175" rx="40" fill="#9a6a3a"/><circle cx="268" cy="1392" r="7" fill="#ffd24a"/>'
            '<g transform="translate(160,1238)"><rect x="-108" y="-26" width="216" height="52" rx="12" fill="#c98a4e"/><rect x="-102" y="-20" width="204" height="40" rx="9" fill="#e2a868"/>'
            '<text x="0" y="12" text-anchor="middle" font-family="Baloo2" font-weight="800" font-size="30" fill="#5a3210">गोलू और दोस्त</text></g>'
            '</g>')
def fence():
    posts = "".join(f'<rect x="{x}" y="1478" width="22" height="104" rx="9" fill="url(#gWood)"/><path d="M{x},{1482} l11,-14 l11,14z" fill="#c98a4e"/>' for x in range(432, 1080, 70))
    return f'<g id="fence"><rect x="420" y="1500" width="660" height="16" rx="7" fill="url(#gWood)"/><rect x="420" y="1540" width="660" height="16" rx="7" fill="url(#gWood)"/>{posts}</g>'
def bed():
    clods = "".join(f'<ellipse cx="{x}" cy="{BED_Y + 22 + (i%2)*12}" rx="{14 + (i%3)*5}" ry="7" fill="#6f4c34" opacity=".7"/>' for i, x in enumerate(range(520, 760, 34)))
    stones = "".join(f'<ellipse cx="{x}" cy="{BED_Y+56}" rx="22" ry="12" fill="#e8e2d6"/><ellipse cx="{x-5}" cy="{BED_Y+51}" rx="9" ry="4" fill="#fff" opacity=".7"/>' for x in range(516, 770, 40))
    return (f'<g id="bed"><ellipse cx="640" cy="{BED_Y+66}" rx="150" ry="22" fill="#3a4a2a" opacity=".2"/>'
            f'<path d="M500,{BED_Y+60} Q500,{BED_Y-6} 550,{BED_Y-4} L730,{BED_Y-4} Q780,{BED_Y-6} 780,{BED_Y+60}Z" fill="url(#gSoil)"/>{clods}{stones}</g>')
def marigold_bush():
    """front marigold bush right of Golu (closer to camera than the bed)"""
    x, y = S1, MARI_Y
    stems = "".join(f'<path d="M{x},{y} Q{x+dx*.3},{y+dy*.5} {x+dx},{y+dy}" stroke="#3f8a30" stroke-width="8" fill="none" stroke-linecap="round"/>' for dx, dy in ((-30, -230), (34, -236), (2, -270), (56, -180)))
    lv = "".join(leaf(x + dx, y + dy, a, s, "gLeafD") for dx, dy, a, s in
                 ((-50, -60, -30, 1.2), (50, -64, 30, 1.2), (-52, -120, -40, 1.25), (56, -126, 36, 1.25), (-10, -100, 80, 1.2), (-44, -180, -20, 1.15), (70, -170, 24, 1.1), (6, -200, 90, 1.1), (-30, -228, -60, 1.0), (84, -214, 40, 1.0)))
    blooms = "".join(f'<g transform="translate({x+dx},{y+dy})">{marigold(r)}</g>' for dx, dy, r in ((34, -236, 40), (2, -280, 42), (58, -184, 34)))
    return (f'<ellipse cx="{x}" cy="{y+6}" rx="90" ry="16" fill="#3a4a2a" opacity=".22"/>'
            f'<g id="mari"><g filter="url(#f3d)">{stems}{lv}{blooms}</g></g>')
def rose_bush():
    x, y = S2, BED_Y
    stems = "".join(f'<path d="M{x},{y} Q{x+dx*.4},{y-60} {x+dx},{y+dy}" stroke="#3f8a30" stroke-width="8" fill="none" stroke-linecap="round"/>' for dx, dy in ((-40, -170), (8, -205), (46, -150)))
    lv = "".join(leaf(x + dx, y + dy, a, s, "gLeafR") for dx, dy, a, s in
                 ((-44, -40, -30, 1.1), (46, -44, 30, 1.1), (-30, -100, -50, .9), (36, -100, 40, .9), (-10, -150, -70, .8), (24, -170, 60, .8), (-56, -130, -20, .8)))
    blooms = "".join(f'<g transform="translate({x+dx},{y+dy})"><g id="rb{k}">{rose(r)}</g></g>' for k, (dx, dy, r) in enumerate(((-40, -176, 32), (8, -212, 36), (46, -156, 30))))
    return f'<g id="rosew"><g filter="url(#f3d)">{stems}{lv}{blooms}</g></g>'
def pot():
    x, y = POT; h = 104
    body = (f'<path d="M{x-62},{y-h+18} L{x-48},{y} Q{x},{y+10} {x+48},{y} L{x+62},{y-h+18}Z" fill="url(#gPot)"/>'
            f'<rect x="{x-72}" y="{y-h}" width="144" height="30" rx="12" fill="url(#gPot)"/>'
            f'<rect x="{x-64}" y="{y-h+4}" width="128" height="8" rx="4" fill="#c49a74" opacity=".6"/>'
            f'<ellipse cx="{x-28}" cy="{y-50}" rx="10" ry="30" fill="#c8a07c" opacity=".35"/>')
    stems = "".join(f'<path d="M{x},{y-h+8} Q{x+dx*.5},{y-h-40} {x+dx},{y-h+dy}" stroke="#3f8a30" stroke-width="7" fill="none" stroke-linecap="round"/>' for dx, dy in ((-50, -96), (6, -126), (52, -84)))
    lv = "".join(leaf(x + dx, y - h + dy, a, s, "gLeafR") for dx, dy, a, s in ((-40, -20, -30, .9), (40, -24, 30, .9), (-20, -60, -60, .8), (26, -66, 60, .8)))
    blooms = "".join(f'<g transform="translate({x+dx},{y-h+dy})">{petunia(r)}</g>' for dx, dy, r in ((-50, -100, 32), (6, -132, 36), (52, -88, 30)))
    soil = f'<ellipse cx="{x}" cy="{y-h+8}" rx="60" ry="10" fill="#5e3f2a"/>'
    return (f'<ellipse cx="{x}" cy="{y+8}" rx="80" ry="14" fill="#3a4a2a" opacity=".22"/>'
            f'<g id="potw"><g id="petw"><g filter="url(#f3d)">{stems}{lv}{blooms}</g></g><g filter="url(#f3d)">{body}</g>{soil}</g>')
def crate():
    x, y = BUN
    return (f'<g><ellipse cx="{x}" cy="{y+96}" rx="96" ry="16" fill="#3a4a2a" opacity=".2"/><rect x="{x-66}" y="{y}" width="132" height="92" rx="12" fill="url(#gWood)"/>'
            f'<rect x="{x-66}" y="{y+40}" width="132" height="10" fill="#8a5a30" opacity=".6"/><path d="M{x-58},{y+8} L{x+58},{y+84} M{x+58},{y+8} L{x-58},{y+84}" stroke="#8a5a30" stroke-width="9" opacity=".5"/>'
            f'<rect x="{x-70}" y="{y-6}" width="140" height="14" rx="6" fill="#e2a868"/></g>')
def sparkle(id_, x, y, sc=1.0):
    st = "".join(f'<path d="M0,-34 L8,-8 L34,0 L8,8 L0,34 L-8,8 L-34,0 L-8,-8Z" fill="#fff6b0" transform="translate({dx},{dy}) scale({s})"/>' for dx, dy, s in [(0, 0, 1), (-62, 30, .55), (58, 36, .5), (30, -50, .4), (-40, -44, .35)])
    return f'<g transform="translate({x:.0f},{y:.0f}) scale({sc})"><g id="{id_}" class="spk">{st}</g></g>'
def qm(k, x, y):
    return (f'<g transform="translate({x},{y})"><g id="q{k}" class="qm"><circle r="52" fill="#ffffff" opacity=".95"/>'
            '<text x="0" y="30" text-anchor="middle" font-family="Baloo2" font-weight="800" font-size="84" fill="#d81b60">?</text></g></g>')
def heart(k, x, y):
    return (f'<g transform="translate({x},{y})"><g id="ht{k}" class="heart"><path d="M0,14 C-30,-8 -26,-34 -8,-34 C0,-34 0,-26 0,-24 C0,-26 0,-34 8,-34 C26,-34 30,-8 0,14Z" '
            f'fill="#ff6f9f" transform="scale(1.4)"/><ellipse cx="-12" cy="-30" rx="6" ry="4" fill="#fff" opacity=".6"/></g></g>')

# Mithu's 19th hat: a purple PETUNIA bloom (block, sand, leaf, sock, web puff, feather, pom-pom, carrot, star, mitten, petal,
# peacock feather, snowflake, bow, Chunmun, radish, paper boat, doily, petunia)
HAT = f'<g id="m-hat"><g transform="translate(14,-262) rotate(-10)"><ellipse cx="0" cy="18" rx="44" ry="10" fill="#3f8a30"/>{petunia(48)}</g></g>'
MITHU = MITHU.replace('<g id="m-beak">', HAT + '<g id="m-beak">', 1)
assert MITHU.count('id="m-hat"') == 1

def html():
    build()
    sunrays = "".join(f'<path d="M0,-100 L11,-126 L-11,-126Z" fill="#fff6d8" transform="rotate({a})"/>' for a in range(0, 360, 30))
    frost = "".join(f'<ellipse cx="{(i*137)%1080}" cy="{1660 + (i*53)%280}" rx="{4+(i%3)*3}" ry="3" fill="#ffffff" opacity=".5"/>' for i in range(30))
    motes = "".join(f'<circle cx="{(i*173+40)%1080}" cy="{700 + (i*311)%800}" r="{3+(i%3)}" fill="#ffffff" opacity=".45"/>' for i in range(24))
    tufts = "".join(f'<path d="M{x},{y} l-6,-18 M{x+6},{y} l0,-22 M{x+12},{y} l6,-18" stroke="#7fae5a" stroke-width="5" stroke-linecap="round"/>' for x, y in ((60, 1760), (210, 1880), (470, 1800), (930, 1790), (1010, 1900), (700, 1890)))
    conf = "".join(f'<rect class="conf" id="cf{k}" x="-9" y="-5" width="18" height="10" rx="3" fill="{["#ff8a1a","#ff7fb0","#7b4fc9","#8a5a36","#ffc51c"][k%5]}"/>' for k in range(30))
    speedv = ('<g id="speedv" opacity="0">' + "".join(f'<path d="M{BUN[0]+40+i*30},{BUN[1]-120+i*40} l110,0" stroke="#ffffff" stroke-width="9" stroke-linecap="round" opacity=".9"/>' for i in range(3)) + '</g>')
    breeze = ('<g id="breeze">' + "".join(f'<path d="M{MB[0]-150+i*20},{MB[1]-60+i*34} q40,-18 80,0 t80,0" stroke="#ffffff" stroke-width="7" fill="none" stroke-linecap="round" opacity=".85"/>' for i in range(3)) + '</g>')
    flyM = f'<g id="flyM" transform="{tfr(*MB)}"><g filter="url(#f3d)">{marigold(40)}</g></g>'
    flyU = f'<g id="flyU" transform="{tfr(*UB)}">{petunia(34)}</g>'
    mbloom = f'<g transform="translate({MB[0]},{MB[1]})"><g id="mbloom"><g filter="url(#f3d)">{marigold(40)}</g></g></g>'
    ubloom = f'<g transform="translate({UB[0]},{UB[1]})"><g id="ubloom">{petunia(34)}</g></g>'
    hearts = "".join(heart(k, x, 1420) for k, x in enumerate((380, 470, 560)))
    mithu = f'<g filter="url(#f3d)"><g transform="translate({MI[0]},{MI[1]}) scale({MS})"><g id="mbob"><g id="mbody">{MITHU}</g></g></g></g>'
    golu = (f'<ellipse cx="{GX}" cy="{GY+8}" rx="150" ry="22" fill="#3a4a2a" opacity=".22"/>'
            f'<g id="pgolu" transform="translate({GX},{GY}) scale({GS})"><g id="rgolu"><g id="lean"><g id="gsq"><g id="gwrap" filter="url(#f3d)">{GOLU}</g></g></g></g></g>')
    bunny = f'<g id="pbunny" transform="translate({BUN[0]},{BUN[1]}) scale({BS})"><g id="rbunny"><g filter="url(#f3d)">{BUNNY}</g></g></g>'
    svg = f'''<svg id="world" viewBox="0 0 1080 1920" width="1080" height="1920" xmlns="http://www.w3.org/2000/svg">
<defs>{defs}<filter id="fblurH" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="6"/></filter></defs>
<g transform="translate({-X0*Z:.1f},{-Y0*Z:.1f}) scale({Z})">
<rect y="-200" width="1080" height="2320" fill="url(#gSkyG)"/>
<g transform="translate(915,800) scale(.5)"><circle id="sunglow" r="270" fill="url(#gHalo)"/><g>{sunrays}</g><circle r="86" fill="url(#gSunG)"/>
  <ellipse cx="-24" cy="-8" rx="7" ry="11" fill="#9a4a10"/><ellipse cx="24" cy="-8" rx="7" ry="11" fill="#9a4a10"/>
  <path d="M-26,18 q26,22 52,0" stroke="#9a4a10" stroke-width="6" fill="none" stroke-linecap="round"/><ellipse cx="-40" cy="12" rx="12" ry="7" fill="#ff9a7a" opacity=".6"/><ellipse cx="40" cy="12" rx="12" ry="7" fill="#ff9a7a" opacity=".6"/></g>
{cloud("cl0", 140, 760, .8)}{cloud("cl1", 700, 880, .6)}{cloud("cl2", 420, 980, .45)}
<g filter="url(#fblurH)"><ellipse cx="200" cy="1390" rx="720" ry="230" fill="url(#gHillW1)"/><ellipse cx="960" cy="1410" rx="680" ry="250" fill="url(#gHillW2)"/></g>
<rect x="0" y="1170" width="1080" height="260" fill="url(#gHaze)" opacity=".5"/>
<rect x="0" y="1420" width="1080" height="560" fill="url(#gGround)"/>
<g>{motes}</g>
{frost}{tufts}
{hut()}
{fence()}
{mithu}
{bed()}
{rose_bush()}
{crate()}
{pot()}
{ubloom}
{golu}
{marigold_bush()}
{mbloom}
{bunny}
{speedv}{breeze}
{hearts}
{sparkle("sp0", *tip_world(-40), 1.0)}{sparkle("sp1", S2, BED_Y-190, 1.2)}{sparkle("sp2", POT[0], POT_TOP-110, 1.1)}{sparkle("sp3", HAT_W[0], HAT_W[1]-20, 1.0)}
{qm(1, S2, 1330)}{qm(2, POT[0]+10, 1370)}
{flyM}{flyU}
</g>
{conf}
</svg>'''
    css = """
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-latin-800-normal.woff2) format("woff2");font-weight:800}
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-devanagari-800-normal.woff2) format("woff2");font-weight:800;unicode-range:U+0900-097F,U+1CD0-1CF9,U+200C-200D,U+20A8,U+20B9,U+25CC,U+A830-A839,U+A8E0-A8FF}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#dcebfa}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Baloo2,sans-serif}
#cam{position:absolute;inset:0}
#punch{position:absolute;inset:0;transform-origin:50% 60%}
#world{position:absolute;inset:0}
#ovl{position:absolute;inset:0}
.word{position:absolute;left:60px;width:860px;top:428px;text-align:center;line-height:1.08;white-space:nowrap}
.word .hi{font-size:124px;font-weight:800;-webkit-text-stroke:16px #fff;paint-order:stroke fill;text-shadow:0 10px 0 rgba(20,20,60,.22)}
.word .en{font-size:80px;font-weight:800;-webkit-text-stroke:14px #fff;paint-order:stroke fill;margin-top:4px;text-shadow:0 8px 0 rgba(20,20,60,.22)}
.badge{position:absolute;top:296px;left:60px;padding:10px 24px;border-radius:40px;background:rgba(255,255,255,.94);color:#ef6c00;font-size:34px;font-weight:800;box-shadow:0 6px 0 rgba(20,20,60,.2)}
.recap{position:absolute;left:40px;top:420px;width:880px;display:grid;grid-template-columns:1fr 1fr 1fr 1fr;gap:14px}
.pill{background:rgba(255,255,255,.95);border-radius:30px;padding:34px 6px 10px;text-align:center;box-shadow:0 8px 0 rgba(20,20,60,.18);position:relative}
.pill .dot{position:absolute;left:50%;margin-left:-16px;top:-14px;width:32px;height:32px;border-radius:50%;box-shadow:inset -5px -6px 0 rgba(0,0,0,.18)}
.pill .ph{font-size:54px;font-weight:800;line-height:1.1}
.pill .pe{font-size:36px;font-weight:800;color:#1565c0;line-height:1.05}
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
