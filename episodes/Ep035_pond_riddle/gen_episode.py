"""Golu & Dost Ep 35 — गोलू की पहेली #7: पानी में कौन? | Who's in the Pond? (soft-3D glossy).
The village POND (Ep18 set) re-lit at WINTER GOLDEN HOUR. Golu + Bunny stand on the stone ghat behind the railing; Mithu on the peepal branch.
A MAGNIFIER BUBBLE (Ep31 device) shows each clue. Riddles: fish (Mithu answers; Fish Queen leaps + winks), frog (kids; its hop flips a small
lily pad onto Mithu = hat #28), turtle (Bunny asks "मेरी बारी?", waits, answers). Kindness line, recap, bye, loop.
usage: python3 gen_episode.py <project dir>   (needs timing.json next to this file and <proj>/assets/lips.json)"""
import json, math, sys, os
PROJ = sys.argv[1]; BEAT = 0.5
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import props18 as P18, props35 as P35
T = json.load(open(f"{HERE}/timing.json")); DUR = T["DUR"]; D = T["D"]
CUE = dict((k, v) for k, v in T["CUES"])
lips = json.load(open(f"{PROJ}/assets/lips.json"))
END = lambda lid: CUE[lid] + D[lid]
def f(v): return f"{v:.3f}"

# ---- Golu v2 + Ep20 winter clothes — scarf + yellow knot + Ep26 scarf tail on top
exec(open(f"{HERE}/golu_rig_ep20.py").read())
for k in ('id="g-cap" opacity="0"', 'id="g-sweat" opacity="0"'):
    assert k in GOLU; GOLU = GOLU.replace(k, k.replace(' opacity="0"', ''))
GOLU = GOLU.replace('class="sleeve" opacity="0"', 'class="sleeve"').replace('class="gmit" opacity="0"', 'class="gmit"')
F3D = tsrc[tsrc.index('<filter id="f3d"'):tsrc.index('</filter>') + len('</filter>')]
MITHU = open(f"{HERE}/mithu_src.txt").read()
BUNNY = open(f"{HERE}/bunny_v2.svg.txt").read()
FLAP = '<path d="M-12,-238 l-34,58 l52,-30z" fill="#ff9a5c"/>'
assert FLAP in GOLU
TAIL = ('<path d="M-40,-232 C-62,-200 -78,-160 -92,-112 L-58,-104 C-50,-150 -36,-190 -22,-226Z" fill="url(#gScarfT)"/>'
        '<path d="M-90,-110 l-4,22 M-80,-108 l-2,22 M-70,-106 l0,22 M-60,-104 l2,20" stroke="#ff9a2a" stroke-width="6" stroke-linecap="round"/>'
        '<path d="M-48,-214 C-60,-186 -70,-160 -78,-128" stroke="#ffc27a" stroke-width="6" fill="none" stroke-linecap="round" opacity=".7"/>')
GOLU = GOLU.replace(FLAP, TAIL + FLAP, 1)

lg = P35.lg
defs = ns["defs"] + F3D + P18.DEFS + P35.DEFS + "".join([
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
    rg("gLens", [(0, "#ffffff"), (.7, "#f4f9ff"), (1, "#dcebfb")], "42%", "38%", "70%"),
    lg("gHandle", [(0, "#c98a4e"), (1, "#8a5a30")], 1, 0),
    lg("gBlock", [(0, "#eedcbf"), (1, "#cdb18c")]),
])

# ---- layout (WORLD coords inside <g translate(0,SHIFT)>; screen y = world y + SHIFT)
SHIFT = -70
GX, GY, GS = 330, 1712, .78                  # Golu on the ghat, left-centre
BUN = (840, 1624); BS = .52                  # Bunny on a stone block (right)
MI = (262, 796); MS = .62                    # Mithu on the peepal branch
HAT_W = (MI[0] + 10 * MS, MI[1] - 258 * MS)  # world point of Mithu's hat
WL = 1302                                    # waterline where the animals surface (clip below)
FX = 640                                     # Fish Queen spot
HIDE, PEEK = 150, -18
FRX, FRY, FRS = 676, 1306, .62               # frog base on its lily pad
PADS = (556, 1318)                           # small lily pad (hat) floating left of the frog
TUX0, TUX1, TUY, TUS = 600, 700, 1318, .62   # turtle drifts right (slowly)
LENS = (790, 880, 150)                       # magnifier bubble (SCREEN coords)

WORDS = [
    ("wHook", "पानी में कौन?", "Who's in the pond?", "#6a1fc2"),
    ("wBub", "बुलबुले", "Bubbles", "#00788a"),
    ("wYou", "तुम बताओ! ❓", "You tell!", "#e65100"),
    ("wFish", "मछली", "Fish", "#e8435e"),
    ("wJump", "कूदता है!", "It jumps!", "#2e7d32"),
    ("wFrog", "मेंढक", "Frog", "#2e7d32"),
    ("wHat", "मेरी टोपी!", "My hat!", "#2e7d32"),
    ("wSlow", "धीरे-धीरे", "Slowly", "#00695c"),
    ("wTurn", "मेरी बारी?", "My turn?", "#c2185b"),
    ("wTurt", "कछुआ", "Turtle", "#00695c"),
    ("wWell", "शाबाश, बनी!", "Well done, Bunny!", "#c2185b"),
    ("wLook", "दूर से देखो!", "Look from far!", "#2e7d32"),
    ("wBye", "कल फिर मिलेंगे!", "See you tomorrow!", "#6a1fc2"),
]
RECAP = [("rc1", "मछली", "Fish", "#e8435e"), ("rc2", "मेंढक", "Frog", "#2e7d32"), ("rc3", "कछुआ", "Turtle", "#00695c")]
def overlays():
    w = '<div class="badge">गोलू की पहेली #7 · Golu\'s Riddles</div>'
    for i, hi, en, hc in WORDS:
        hi = hi.replace("❓", '<span class="q">?</span>')
        w += f'<div class="word" id="{i}"><div class="card"><div class="hi" style="color:{hc}">{hi}</div><div class="en" style="color:#1565c0">{en}</div></div></div>'
    w += '<div id="recap">' + "".join(f'<div class="pill" id="{i}"><div class="phi" style="color:{c}">{hi}</div><div class="pen">{en}</div></div>' for i, hi, en, c in RECAP) + '</div>'
    return w

# ---------------- art ----------------
PAD_HAT = P35.lilypad(1.0)
HAT = f'<g id="m-hat" opacity="0"><g transform="translate(10,-262) rotate(-8) scale(1.7)">{PAD_HAT}</g></g>'
MITHU = MITHU.replace('<g id="m-beak">', HAT + '<g id="m-beak">', 1)
assert MITHU.count('id="m-hat"') == 1

def sparkle(id_, x, y, sc=1.0):
    st = "".join(f'<path d="M0,-34 L8,-8 L34,0 L8,8 L0,34 L-8,8 L-34,0 L-8,-8Z" fill="#fff6b0" transform="translate({dx},{dy}) scale({s})"/>' for dx, dy, s in [(0, 0, 1), (-62, 30, .55), (58, 36, .5), (30, -50, .4), (-40, -44, .35)])
    return f'<g transform="translate({x:.0f},{y:.0f}) scale({sc})"><g id="{id_}" class="spk">{st}</g></g>'

def reeds(x0, n, h, d=1):
    out = ""
    for i in range(n):
        x = x0 - d * i * 24
        out += (f'<path d="M{x},1100 q{4*d},{-h*.6:.0f} {-6*d},{-h-(i%3)*18}" stroke="#7fa65a" stroke-width="7" fill="none" stroke-linecap="round"/>'
                + (f'<ellipse cx="{x-6*d}" cy="{1100-h-(i%3)*18+16}" rx="7" ry="18" fill="#9a6a3e"/>' if i % 2 == 0 else ""))
    return out

def glints():
    return '<g id="glints">' + "".join(f'<path class="gl" d="M{x-18},{y} q18,-6 36,0" stroke="#ffe7a8" stroke-width="5" fill="none" stroke-linecap="round" opacity=".9"/>'
                                       for x, y in ((560, 1130), (640, 1160), (520, 1190), (700, 1210), (600, 1250), (480, 1150), (760, 1180))) + '</g>'

def lens():
    cx, cy, r = LENS
    bub = "".join(f'<circle cx="{x}" cy="{y}" r="{rr}" fill="url(#gBubble)" stroke="#7cc0d6" stroke-width="4"/>' for x, y, rr in ((-40, -10, 34), (20, -60, 24), (52, 6, 18), (-6, -100, 14)))
    fin = '<g transform="translate(10,70)"><g id="lfin"><path d="M-10,0 Q-60,-40 -86,-34 Q-66,0 -86,34 Q-60,40 -10,0Z" fill="url(#gFin)"/><path d="M-26,-4 L-70,-22 M-26,4 L-70,22" stroke="#ff7f95" stroke-width="4" opacity=".6"/></g></g>'
    rings = "".join(f'<ellipse cx="0" cy="40" rx="{rx}" ry="{rx*.3:.0f}" fill="none" stroke="#7cc0d6" stroke-width="5" opacity="{o}"/>' for rx, o in ((120, .5), (86, .8)))
    frogc = (f'<g id="lc_frog" opacity="0">{rings}<g transform="translate(0,40)">{P35.lilypad(1.9)}</g>'
             '<path d="M-70,-50 q-22,-30 0,-60 M-92,-40 q-34,-40 0,-80 M70,-50 q22,-30 0,-60 M92,-40 q34,-40 0,-80" stroke="#2e7d32" stroke-width="9" fill="none" stroke-linecap="round" opacity=".8"/></g>')
    shell = ('<g id="lc_turt" opacity="0"><circle r="140" fill="url(#gShell)"/>'
             + "".join(f'<path d="M{x-34},{y} l17,-29 h34 l17,29 l-17,29 h-34z" fill="url(#gPlate)" opacity=".9"/>' for x, y in ((0, 0), (0, -66), (0, 66), (-60, -33), (60, -33), (-60, 33), (60, 33))) + '</g>')
    fish = f'<g id="lc_fish" opacity="0">{fin}{bub}</g>'
    q = '<g id="lq" opacity="0"><text x="0" y="46" text-anchor="middle" font-family="Baloo2" font-weight="800" font-size="150" fill="#6a1fc2" stroke="#fff" stroke-width="10" paint-order="stroke">?</text></g>'
    return (f'<g transform="translate({cx},{cy})"><g id="lensz" transform="scale(0)">'
            f'<g transform="rotate(-40)"><rect x="-20" y="{r-6}" width="40" height="95" rx="18" fill="url(#gHandle)"/><rect x="-24" y="{r-14}" width="48" height="32" rx="12" fill="#e2b07a"/></g>'
            f'<circle r="{r+13}" fill="#7f9fd6"/><circle r="{r}" fill="url(#gLens)"/>'
            f'<clipPath id="lensClip"><circle r="{r-4}"/></clipPath><g clip-path="url(#lensClip)">{fish}{frogc}{shell}{q}</g>'
            f'<circle r="{r-8}" fill="none" stroke="#ffffff" stroke-width="8" opacity=".9"/>'
            f'<path d="M{-r*.62:.0f},{-r*.3:.0f} A{r*.7:.0f},{r*.7:.0f} 0 0 1 {-r*.2:.0f},{-r*.66:.0f}" stroke="#ffffff" stroke-width="14" fill="none" stroke-linecap="round" opacity=".85"/>'
            f'</g></g>')

# ---------------- timeline helpers ----------------
J = []
def tl(s): J.append(s)
def word_in(i, t):
    tl(f'tl.fromTo("#{i}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.35,ease:"back.out(1.5)",immediateRender:false}},{f(t)});')
def word_out(i, t): tl(f'tl.to("#{i}",{{opacity:0,scale:.6,duration:.18,ease:"power2.in"}},{f(t)});')
def card(i, t0, t1): word_in(i, t0); word_out(i, t1 - .18)
def happy(t0, t1):
    tl(f'tl.set("#g-eyes",{{opacity:0}},{f(t0)}); tl.set("#g-happy",{{opacity:1}},{f(t0)}); tl.set("#g-eyes",{{opacity:1}},{f(t1)}); tl.set("#g-happy",{{opacity:0}},{f(t1)});')
def bhappy(t0, t1):
    tl(f'tl.set("#b-eyes",{{opacity:0}},{f(t0)}); tl.set("#b-happy",{{opacity:1}},{f(t0)}); tl.set("#b-eyes",{{opacity:1}},{f(t1)}); tl.set("#b-happy",{{opacity:0}},{f(t1)});')
def look(x, t, y=0): tl(f'tl.to("#gwrap .pup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def blook(x, t, y=0): tl(f'tl.to(".bpup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def mlook(x, t, y=0):
    x = max(-5, min(5, x * .3)); y = max(-5, min(5, y * .3))      # Ep34 QA: keep the pupil on the eye
    tl(f'tl.to(".mpup",{{x:{x:.1f},y:{y:.1f},duration:.2,ease:"power2.out"}},{f(t)});')
def trunk(rot, t, d=.25, ease="back.out(2)"): tl(f'tl.to("#g-trunk",{{rotation:{rot},svgOrigin:"0 -352",duration:{d},ease:"{ease}"}},{f(t)});')
def mithu_talk(t, dur):
    n = max(1, int(round(dur / 0.5)))
    tl(f'tl.to("#m-head",{{rotation:-10,svgOrigin:"18 -140",duration:.25,yoyo:true,repeat:{2*n-1},ease:"sine.inOut"}},{f(t)});')
    tl(f'tl.to("#m-jaw",{{y:8,duration:.125,yoyo:true,repeat:{4*n-1}}},{f(t)});')
    tl(f'tl.to("#m-all",{{y:-22,duration:.25,yoyo:true,repeat:{2*n-1},ease:"power2.out"}},{f(t)});')
def mtalk(lid): mithu_talk(CUE[lid], D[lid])
def m_wing(t, n=3): tl(f'tl.to("#m-wing",{{rotation:-30,svgOrigin:"-24 -140",duration:.12,yoyo:true,repeat:{2*n-1}}},{f(t)});')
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
def tfr(x, y, r=0, s=1.0): return f"translate({x:.1f},{y:.1f}) rotate({r:.1f}) scale({s:.3f})"
def fly(sel, t, p0, p1, r0, r1, s0, s1, d=.6, mid=None, hide=True):
    mid = mid or ((p0[0] + p1[0]) / 2, min(p0[1], p1[1]) - 150)
    tl(f'tl.set("{sel}",{{opacity:1}},{f(t)});')
    tl(f'tl.fromTo("{sel}",{{attr:{{transform:"{tfr(*p0, r0, s0)}"}}}},{{attr:{{transform:"{tfr(*mid, (r0+r1)/2, (s0+s1)/2)}"}},duration:{d/2},ease:"power2.out",immediateRender:false}},{f(t)});')
    tl(f'tl.fromTo("{sel}",{{attr:{{transform:"{tfr(*mid, (r0+r1)/2, (s0+s1)/2)}"}}}},{{attr:{{transform:"{tfr(*p1, r1, s1)}"}},duration:{d/2},ease:"power2.in",immediateRender:false}},{f(t+d/2)});')
    if hide: tl(f'tl.set("{sel}",{{opacity:0}},{f(t+d)});')
def sparkle_at(k, t):
    tl(f'tl.fromTo("#sp{k}",{{opacity:0,scale:.3}},{{opacity:1,scale:1.15,transformOrigin:"50% 50%",duration:.25,ease:"back.out(2)",immediateRender:false}},{f(t)}); tl.to("#sp{k}",{{opacity:0,scale:1.4,duration:.35}},{f(t+.45)});')
def ripple(n, t, s=1.6):
    rx, ry = RIPR[n]
    tl(f'tl.fromTo("#rip{n}",{{opacity:.9}},{{opacity:0,duration:.9,ease:"power2.in",immediateRender:false}},{f(t)});')
    for suf, k in (("a", 1), ("b", .55)):
        tl(f'tl.fromTo("#rip{n}{suf}",{{attr:{{rx:{rx*k*.4:.0f},ry:{ry*k*.4:.0f}}}}},{{attr:{{rx:{rx*k*s/1.2:.0f},ry:{ry*k*s/1.2:.0f}}},duration:.9,ease:"power2.out",immediateRender:false}},{f(t)});')
def splash_fx(n, t):
    tl(f'tl.set("#spl{n}",{{opacity:1}},{f(t)}); tl.fromTo("#spl{n}i",{{y:45}},{{y:0,duration:.3,ease:"back.out(2)",immediateRender:false}},{f(t)});')
    tl(f'tl.to("#spl{n}",{{opacity:0,duration:.3,ease:"power2.in"}},{f(t+.4)});')
def bubbles_up(t, n=0, d=1.2):
    tl(f'tl.set("#bubs{n}",{{opacity:1}},{f(t)}); tl.fromTo("#bubs{n} .bub",{{y:20,opacity:0}},{{y:-90,opacity:.95,duration:{d},stagger:.12,ease:"sine.out",immediateRender:false}},{f(t)});')
    tl(f'tl.to("#bubs{n}",{{opacity:0,duration:.25}},{f(t+d+.3)});')
# ---- Fish Queen (#fq = y relative to her spot, #fq-rot rotation)
def fq_to(y, t, d=.35, ease="back.out(1.8)"): tl(f'tl.to("#fq",{{y:{y},duration:{d},ease:"{ease}"}},{f(t)});')
def fq_face(state, t):
    eyes = 0 if state == "happy" else 1
    tl(f'tl.set("#fq-eyes",{{opacity:{eyes}}},{f(t)}); tl.set("#fq-happy",{{opacity:{1-eyes}}},{f(t)});')
    tl(f'tl.set("#fq-eyeR",{{opacity:{0 if state == "wink" else 1}}},{f(t)}); tl.set("#fq-wink",{{opacity:{1 if state == "wink" else 0}}},{f(t)});')
    tl(f'tl.set("#fq-smile",{{opacity:{1 if state in ("smile", "happy") else 0}}},{f(t)}); tl.set("#fq-o",{{opacity:{1 if state == "o" else 0}}},{f(t)}); tl.set("#fq-grin",{{opacity:{1 if state in ("grin", "wink") else 0}}},{f(t)});')
def tail_wag(t, n=4): tl(f'tl.fromTo("#fq-tail",{{rotation:-14}},{{rotation:14,svgOrigin:"-62 0",duration:.13,yoyo:true,repeat:{2*n-1},ease:"sine.inOut",immediateRender:false}},{f(t)}); tl.to("#fq-tail",{{rotation:0,svgOrigin:"-62 0",duration:.1}},{f(t+.26*n)});')
def leap(t, h=300, d=.9):
    tl(f'tl.to("#fq",{{y:{-h},duration:{d/2},ease:"power2.out"}},{f(t)}); tl.to("#fq",{{y:{PEEK},duration:{d/2},ease:"power2.in"}},{f(t+d/2)});')
    tl(f'tl.fromTo("#fq-rot",{{rotation:-30}},{{rotation:30,transformOrigin:"50% 50%",duration:{d},ease:"sine.inOut",immediateRender:false}},{f(t)}); tl.to("#fq-rot",{{rotation:0,transformOrigin:"50% 50%",duration:.15}},{f(t+d+.01)});')
    splash_fx(0, t); ripple(0, t + .02); splash_fx(1, t + d - .05); ripple(0, t + d - .05)
# ---- frog (#frog = y relative to its pad spot; #frogi squash)
def fr_to(y, t, d=.35, ease="back.out(1.8)"): tl(f'tl.to("#frog",{{y:{y},duration:{d},ease:"{ease}"}},{f(t)});')
def fr_face(happy_, t):
    tl(f'tl.set("#fr-eyes",{{opacity:{0 if happy_ else 1}}},{f(t)}); tl.set("#fr-happy",{{opacity:{1 if happy_ else 0}}},{f(t)});')
def fr_sac(t, n=2):
    for j in range(n):
        tl(f'tl.fromTo("#fr-sac",{{attr:{{transform:"translate(0,-40) scale(0)"}}}},{{attr:{{transform:"translate(0,-40) scale(1)"}},duration:.14,yoyo:true,repeat:1,ease:"sine.inOut",immediateRender:false}},{f(t + j*.34)});')
# ---- turtle (#turt moved by attr transform; #tu-headz attr scale)
TU = {"x": TUX0}
def tu_head(t, show=True):
    a, b = ("scale(0)", "scale(1)") if show else ("scale(1)", "scale(0)")
    tl(f'tl.fromTo("#tu-headz",{{attr:{{transform:"{a}"}}}},{{attr:{{transform:"{b}"}},duration:{.3 if show else .2},ease:"{"back.out(2)" if show else "power2.in"}",immediateRender:false}},{f(t)});')
LS = {"on": False}
def lens_in(t, show):
    if not LS["on"]:
        tl(f'tl.fromTo("#lensz",{{attr:{{transform:"scale(0)"}}}},{{attr:{{transform:"scale(1)"}},duration:.35,ease:"back.out(1.8)",immediateRender:false}},{f(t)});')
        LS["on"] = True
    for k in ("fish", "frog", "turt", "q"):
        sel = "#lq" if k == "q" else f"#lc_{k}"
        tl(f'tl.set("{sel}",{{opacity:{1 if k == show else 0}}},{f(t)});')
def lens_out(t):
    tl(f'tl.fromTo("#lensz",{{attr:{{transform:"scale(1)"}}}},{{attr:{{transform:"scale(0)"}},duration:.22,ease:"power2.in",immediateRender:false}},{f(t)});'); LS["on"] = False
HOOK_TR = 28
def you_tell(t0, t1):
    card("wYou", t0, t1)
    tl(f'tl.fromTo("#wYou .q",{{scale:1}},{{scale:1.3,transformOrigin:"50% 60%",duration:.2,yoyo:true,repeat:3,ease:"sine.inOut",immediateRender:false}},{f(t0+.3)});')
RIP = {0: (FX, WL + 4), 1: (FRX, FRY + 6), 2: (TUX1, TUY + 4)}
RIPR = {0: (120, 26), 1: (110, 22), 2: (150, 26)}

def build():
    tl('gsap.set(".word",{opacity:0,scale:.3}); gsap.set(".spk",{opacity:0}); gsap.set(".pill",{opacity:0,scale:.3});')
    tl(f'gsap.set("#g-trunk",{{svgOrigin:"0 -352",rotation:{HOOK_TR}}}); gsap.set("#g-ear",{{svgOrigin:"-90 -380"}}); gsap.set("#g-ear2",{{svgOrigin:"90 -380"}});')
    tl('gsap.set("#b-earL",{svgOrigin:"-40 -300"}); gsap.set("#b-earR",{svgOrigin:"44 -300"});')
    tl(f'gsap.set("#flyPad",{{opacity:0}}); gsap.set("#fq",{{y:{HIDE}}}); gsap.set("#frog",{{y:230}});')
    nb = int(DUR / BEAT)
    tl(f'tl.to("#g-body",{{scaleY:.955,scaleX:1.022,svgOrigin:"0 0",duration:{BEAT/2},yoyo:true,repeat:{nb*2-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#g-head",{{y:6,rotation:1.5,svgOrigin:"0 -240",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.1);')
    tl(f'tl.to("#m-wing",{{rotation:-6,svgOrigin:"-24 -140",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#mbob",{{y:-8,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.2);')
    tl(f'tl.to("#b-head",{{rotation:3,svgOrigin:"0 -150",duration:{BEAT},yoyo:true,repeat:{nb-3},ease:"sine.inOut"}},0.15);')
    tl(f'tl.to(".gl",{{opacity:.25,duration:{BEAT*2},yoyo:true,repeat:{int(nb/2)-1},stagger:.2,ease:"sine.inOut"}},0);')
    tl(f'tl.to(".lily",{{y:4,duration:{BEAT*2},yoyo:true,repeat:{int(nb/2)-1},stagger:.3,ease:"sine.inOut"}},0);')
    tl(f'tl.to("#padS",{{y:4,duration:{BEAT*2},yoyo:true,repeat:{int(nb/2)-1},ease:"sine.inOut"}},0.4);')
    tl(f'tl.fromTo("#mist",{{x:0}},{{x:60,duration:{DUR},ease:"none"}},0);')
    tl(f'tl.fromTo("#sunglow",{{opacity:.75}},{{opacity:1,duration:{DUR},ease:"none"}},0);')
    for k in range(int(DUR / 3)):
        t = 2.6 + k * 3.0
        if t > DUR - 1.5: break
        tl(f'tl.fromTo("#g-ear",{{rotation:0}},{{rotation:-8,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{t:.2f}); tl.fromTo("#g-ear2",{{rotation:0}},{{rotation:8,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{t+.12:.2f});')
    # ===== HOOK (frame 1): Golu upright on the ghat, trunk points at rising bubbles; lens "?"; card
    tl('tl.set("#lensz",{attr:{transform:"scale(1)"}},0); tl.set("#lq",{opacity:1},0);'); LS["on"] = True
    tl('tl.set("#wHook",{opacity:1,scale:.92},0); tl.to("#wHook",{scale:1,duration:.3,ease:"back.out(3)"},0.02);')
    tl('tl.set("#gwrap .pup",{x:20,y:16},0); tl.set(".bpup",{x:-16,y:14},0); tl.set(".mpup",{x:4,y:4},0);')
    tl('tl.set("#bubs0",{opacity:1},0); tl.fromTo("#bubs0 .bub",{y:0,opacity:.95},{y:-90,duration:1.0,stagger:.1,ease:"sine.out",immediateRender:false},0);')
    pp = T["pop"]   # the big bubble pops right over the water → ears flap, Golu hops
    tl(f'tl.fromTo("#bigbub",{{attr:{{r:20}},opacity:1}},{{attr:{{r:52}},duration:.55,ease:"power2.out",immediateRender:false}},0); tl.set("#bigbub",{{opacity:0}},{f(pp)});')
    tl(f'tl.to("#bubs0",{{opacity:0,duration:.25}},{f(pp)});')
    g_hop(pp + .05, 30); trunk(-40, pp + .05, .18); trunk(HOOK_TR, pp + .55, .3, "power2.out")
    tl(f'tl.fromTo("#g-ear",{{rotation:0}},{{rotation:-16,duration:.12,yoyo:true,repeat:1,immediateRender:false}},{f(pp+.05)}); tl.fromTo("#g-ear2",{{rotation:0}},{{rotation:16,duration:.12,yoyo:true,repeat:1,immediateRender:false}},{f(pp+.1)});')
    sparkle_at(0, pp); b_hop(pp + .1, 26)
    word_out("wHook", END("h1") + .3)
    mtalk("h2"); m_wing(CUE["h2"], 3); mlook(16, CUE["h2"], 16)
    # ===== RIDDLE 1: fish
    r1 = T["r1"]
    lens_in(r1, "fish"); bubbles_up(r1 + .1, 1, 1.4)
    tl(f'tl.fromTo("#lfin",{{rotation:-12}},{{rotation:12,svgOrigin:"-10 0",duration:.18,yoyo:true,repeat:9,ease:"sine.inOut",immediateRender:false}},{f(r1+.2)});')
    tl(f'tl.fromTo("#fq",{{y:{HIDE}}},{{y:96,duration:.4,ease:"power2.out",immediateRender:false}},{f(r1+.4)});')
    tail_wag(r1 + .6, 5)
    card("wBub", CUE["c1"], T["p1"] - .05)
    look(20, CUE["c1"], 8); trunk(36, CUE["c1"] + .1, .3)
    look(0, CUE["c1b"], 6); trunk(-20, CUE["c1b"], .25); garm("L", 100, CUE["c1b"], .22); garm("L", 0, T["p1"] + .3, .3, "power2.inOut")
    you_tell(T["p1"], T["rev1"] + .05)
    blook(-14, T["p1"], -10); mlook(20, T["p1"], 0)
    rv = T["rev1"]
    fq_face("o", rv - .3); lens_out(rv - .1); leap(rv, 240, .9); fq_face("happy", rv + .9); fq_face("wink", CUE["k1"] + .3); fq_face("smile", END("g1"))
    sparkle_at(1, rv + .3)
    mtalk("a1"); m_wing(CUE["a1"], 3)
    card("wFish", rv + .1, END("g1") + .15)
    happy(CUE["k1"], END("k1") + .2); g_hop(CUE["k1"], 20); look(24, rv + .1, -10); blook(-24, rv + .1, -16)
    tl(f'tl.fromTo("#wFish .en",{{scale:1}},{{scale:1.12,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{f(CUE["k1"])});')
    tl(f'tl.fromTo("#wFish .en",{{scale:1}},{{scale:1.12,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{f(CUE["g1"]+D["g1"]*.6)});')
    g_nod(CUE["g1"])
    # ===== RIDDLE 2: frog
    r2 = T["r2"]
    fq_to(HIDE, r2, .35, "power2.in")
    lens_in(r2, "frog")
    tl(f'tl.fromTo("#lily5",{{rotation:0}},{{rotation:4,transformOrigin:"50% 50%",duration:.1,yoyo:true,repeat:7,ease:"sine.inOut",immediateRender:false}},{f(CUE["c2"])});')
    ripple(1, CUE["c2"]); ripple(1, CUE["c2"] + .4)
    card("wJump", CUE["c2"], T["p2"] - .05)
    look(26, CUE["c2"], 10); trunk(36, CUE["c2"] + .1, .3)
    look(0, CUE["c2b"], 6); trunk(-20, CUE["c2b"], .25); garm("L", 100, CUE["c2b"], .22); garm("L", 0, T["p2"] + .3, .3, "power2.inOut")
    you_tell(T["p2"], T["rev2"] + .05); blook(-14, T["p2"], -10)
    rv = T["rev2"]
    fr_to(0, rv - .1, .4, "back.out(1.6)"); ripple(1, rv); sparkle_at(2, rv + .2); fr_sac(rv + .4, 2)
    tl(f'tl.fromTo("#frogi",{{scaleY:.8}},{{scaleY:1,svgOrigin:"0 0",duration:.35,ease:"back.out(3)",immediateRender:false}},{f(rv+.3)});')
    card("wFrog", rv, END("a2") + .15)
    look(26, rv, -8); blook(-24, rv, -14); mlook(22, rv, 4)
    tl(f'tl.fromTo("#wFrog .en",{{scale:1}},{{scale:1.12,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{f(CUE["k2e"])});')
    happy(CUE["a2"], END("a2") + .1); g_hop(CUE["a2"] + .05, 22); fr_face(True, CUE["a2"]); fr_face(False, T["hop"] + .9)
    # frog HOPS (squash → up and back onto its pad); the small lily pad flips onto Mithu (hat #28)
    hp = T["hop"]
    tl(f'tl.fromTo("#frogi",{{scaleY:1}},{{scaleY:.72,scaleX:1.12,svgOrigin:"0 0",duration:.12,ease:"power2.out",immediateRender:false}},{f(hp)});')
    tl(f'tl.to("#frogi",{{scaleY:1.1,scaleX:.94,svgOrigin:"0 0",duration:.14,ease:"power2.out"}},{f(hp+.12)}); tl.to("#frogi",{{scaleY:1,scaleX:1,svgOrigin:"0 0",duration:.25,ease:"back.out(2)"}},{f(hp+.62)});')
    tl(f'tl.to("#frog",{{y:-100,duration:.25,ease:"power2.out"}},{f(hp+.12)}); tl.to("#frog",{{y:0,duration:.25,ease:"power2.in"}},{f(hp+.37)});')
    splash_fx(2, hp + .6); ripple(1, hp + .6)
    tl(f'tl.set("#padS",{{opacity:0}},{f(hp+.15)});')
    fly("#flyPad", hp + .15, PADS, HAT_W, 0, -8, .62, MS * 1.7, .7, mid=(430, 1020))
    tl(f'tl.set("#m-hat",{{opacity:1}},{f(T["hat"])}); tl.fromTo("#m-all",{{scaleY:1}},{{scaleY:.86,svgOrigin:"0 0",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(T["hat"])});')
    sparkle_at(3, T["hat"]); look(-20, hp + .3, -30); blook(-30, hp + .3, -26); mlook(6, hp + .3, -16)
    card("wHat", T["hat"], END("m2") + .1)
    mtalk("m2"); tl(f'tl.to("#mbody",{{scale:1.06,svgOrigin:"0 -100",duration:.25,yoyo:true,repeat:3,ease:"sine.inOut"}},{f(CUE["m2"])});')
    happy(CUE["m2"], END("m2")); bhappy(CUE["m2"] + .1, END("m2"))
    # ===== RIDDLE 3: turtle (Bunny asks, waits)
    r3 = T["r3"]
    fr_to(230, r3, .35, "power2.in")
    tl(f'tl.set("#turt",{{opacity:1}},{f(r3)}); tl.fromTo("#turt",{{attr:{{transform:"{tfr(TUX0, TUY + 90, 0, TUS)}"}}}},{{attr:{{transform:"{tfr(TUX0, TUY, 0, TUS)}"}},duration:.4,ease:"power2.out",immediateRender:false}},{f(r3)});')
    tl(f'tl.fromTo("#turt",{{attr:{{transform:"{tfr(TUX0, TUY, 0, TUS)}"}}}},{{attr:{{transform:"{tfr(TUX1, TUY, 0, TUS)}"}},duration:{T["rev3"] - r3 - .5:.2f},ease:"none",immediateRender:false}},{f(r3+.45)});')
    lens_in(r3 + .1, "turt")
    card("wSlow", CUE["c3"], END("c3") + .15)
    look(26, CUE["c3"], 8); trunk(36, CUE["c3"] + .1, .3); trunk(-20, END("c3") - .2, .3)
    card("wTurn", CUE["b1"], T["p3"] + .02)
    barm("R", -140, CUE["b1"], .2); blook(-30, CUE["b1"], -4); look(30, CUE["b1"], 4)
    g_nod(T["p3"] + .1); g_nod(T["p3"] + .45)
    you_tell(T["p3"] + .05, T["rev3"] + .05)
    rv = T["rev3"]
    barm("R", 0, rv, .2)
    tu_head(T["head"]); ripple(2, T["head"]); sparkle_at(4, T["head"] + .1)
    tl(f'tl.fromTo("#tu-flip",{{rotation:0}},{{rotation:-18,svgOrigin:"80 0",duration:.2,yoyo:true,repeat:5,ease:"sine.inOut",immediateRender:false}},{f(T["head"]+.3)});')
    tl(f'tl.set("#tu-eyes",{{opacity:0}},{f(CUE["g2"])}); tl.set("#tu-happy",{{opacity:1}},{f(CUE["g2"])}); tl.set("#tu-eyes",{{opacity:1}},{f(END("g2"))}); tl.set("#tu-happy",{{opacity:0}},{f(END("g2"))});')
    card("wTurt", rv + .05, END("k3") + .15)
    look(26, rv, -6); blook(-26, rv + .1, -18)
    bhappy(rv + .1, END("k3")); b_hop(CUE["k3"], 36)
    card("wWell", CUE["g2"], END("g2") + .15)
    look(30, CUE["g2"], 6); blook(-30, CUE["g2"], 0); happy(CUE["g2"], END("g2")); garm("R", -110, CUE["g2"], .25); garm("R", 0, END("g2") + .1, .3, "power2.inOut")
    bunny_cheer(CUE["g2"] + .1, .7); b_hop(CUE["g2"] + .15, 30)
    # ===== LESSON
    m = T["lesson"]
    lens_out(m - .1); tu_head(m + .3, False)
    tl(f'tl.fromTo("#turt",{{attr:{{transform:"{tfr(TUX1, TUY, 0, TUS)}"}}}},{{attr:{{transform:"{tfr(TUX1, TUY + 90, 0, TUS)}"}},duration:.5,ease:"power2.in",immediateRender:false}},{f(m+.5)}); tl.set("#turt",{{opacity:0}},{f(m+1.02)});')
    card("wLook", m, END("l2") + .2)
    look(4, m, 6); g_nod(m + .3); garm("L", 100, m + .1, .25); garm("L", 0, END("l1") + .2, .3, "power2.inOut")
    tl(f'tl.fromTo("#wLook .en",{{scale:1}},{{scale:1.1,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{f(CUE["l2"])});')
    blook(-10, m, 8); mlook(10, m, 10)
    # ===== RECAP: pills pop with the words (Golu Hindi, kids English); each animal peeks up
    rc = T["recap"]
    nw = 3; dh = D["r1"] / nw; de = D["r2"] / nw
    for j, (i, *_x) in enumerate(RECAP):
        t = rc + j * dh
        tl(f'tl.fromTo("#{i}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2)",immediateRender:false}},{f(t)});')
        tl(f'tl.fromTo("#{i}",{{scale:1}},{{scale:1.14,duration:.14,yoyo:true,repeat:1,immediateRender:false}},{f(CUE["r2"] + j*de)});')
        tl(f'tl.to("#{i}",{{opacity:0,scale:.6,duration:.2}},{f(END("r2")+.3)});')
    fq_to(PEEK, rc, .3); fq_face("happy", rc + .1); fq_to(HIDE, rc + dh - .3, .25, "power2.in")
    fr_to(0, rc + dh, .3); fr_to(230, rc + 2 * dh - .3, .25, "power2.in")
    tl(f'tl.set("#turt",{{opacity:1}},{f(rc+2*dh)}); tl.fromTo("#turt",{{attr:{{transform:"{tfr(TUX1, TUY + 90, 0, TUS)}"}}}},{{attr:{{transform:"{tfr(TUX1, TUY, 0, TUS)}"}},duration:.3,ease:"back.out(1.6)",immediateRender:false}},{f(rc+2*dh)});')
    tu_head(rc + 2 * dh + .2)
    ex = END("r2") + .25
    tu_head(ex, False)
    tl(f'tl.fromTo("#turt",{{attr:{{transform:"{tfr(TUX1, TUY, 0, TUS)}"}}}},{{attr:{{transform:"{tfr(TUX1, TUY + 90, 0, TUS)}"}},duration:.3,ease:"power2.in",immediateRender:false}},{f(ex+.15)}); tl.set("#turt",{{opacity:0}},{f(ex+.47)});')
    g_nod(rc + .1); happy(CUE["r2"], END("r2")); bhappy(CUE["r2"], END("r2"))
    # ===== BYE + Mithu bows → pad glides back to the water; hook pose; loop
    by = T["bye"]
    word_in("wBye", by); word_out("wBye", T["loop"] - .05)
    happy(by + .05, END("e1") + .2)
    garm("R", -120, by + .05, .2); tl(f'tl.to("#g-armR",{{rotation:-95,svgOrigin:"128 -226",duration:.15,yoyo:true,repeat:3}},{f(by+.25)});'); garm("R", 0, by + .9, .25, "power2.inOut")
    barm("R", -120, by + .1, .2); tl(f'tl.to("#b-armR",{{rotation:-100,svgOrigin:"60 -148",duration:.15,yoyo:true,repeat:3}},{f(by+.3)});'); barm("R", 0, by + 1.0, .3, "power2.inOut")
    mtalk("e2"); bb = T["bowback"]
    tl(f'tl.to("#m-all",{{rotation:22,svgOrigin:"0 0",duration:.25,yoyo:true,repeat:1,ease:"power2.inOut"}},{f(bb)});')
    tl(f'tl.set("#m-hat",{{opacity:0}},{f(bb+.25)});')
    fly("#flyPad", bb + .25, HAT_W, PADS, -8, 0, MS * 1.7, .62, .6, mid=(430, 1020))
    tl(f'tl.set("#padS",{{opacity:1}},{f(bb+.85)});'); ripple(0, bb + .85)
    lp = T["loop"]
    tl(f'tl.set("#bubs0",{{opacity:1}},{f(lp-.2)}); tl.fromTo("#bubs0 .bub",{{y:40,opacity:0}},{{y:0,opacity:.95,duration:.5,stagger:.06,ease:"sine.out",immediateRender:false}},{f(lp-.2)});')
    tl(f'tl.fromTo("#bigbub",{{attr:{{r:6}},opacity:0}},{{attr:{{r:20}},opacity:1,duration:.4,immediateRender:false}},{f(DUR-.45)});')
    lens_in(lp - .2, "q")
    trunk(HOOK_TR, lp, .4, "power2.inOut"); look(20, lp, 16)
    blook(-16, lp, 14); mlook(4, lp, 4)
    word_in("wHook", DUR - .55)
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
        for i, vv in enumerate(Lv):
            tt = round(i / lips["fps"], 3)
            if vv == prev: continue
            if vv == 0: tl(f'tl.set("{mouth}",{{opacity:0}},{tt});tl.set("{rest}",{{opacity:1}},{tt});')
            else: tl(f'tl.set("{mouth}",{{opacity:1,scaleY:{scales[vv]},svgOrigin:"{origin}"}},{tt});tl.set("{rest}",{{opacity:0}},{tt});')
            prev = vv
    lipsync(lips["golu"], "#g-mouth", "#g-rest", "-62 -314", [0, .5, .8, 1.1])
    bun = [max(a, b) for a, b in zip(lips["bunny"], lips["kids"])]          # Bunny joins the kids' chorus
    lipsync(bun, "#b-mouth", "#b-smile", "0 -204", [0, .55, .8, 1.05])

def html():
    build()
    sunrays = "".join(f'<path d="M0,-100 L11,-126 L-11,-126Z" fill="#fff0cc" transform="rotate({a})"/>' for a in range(0, 360, 30))
    motes = "".join(f'<circle cx="{(i*173+40)%1080}" cy="{560 + (i*311)%520}" r="{3+(i%3)}" fill="#fff4d8" opacity=".55"/>' for i in range(20))
    fish = (f'<g transform="translate({FX},{WL})"><g id="fq"><g id="fq-rot"><g transform="scale(1.0)">{P18.fish_queen()}</g></g></g></g>')
    frog = (f'<g transform="translate({FRX},{FRY}) scale({FRS})"><g id="frog"><g id="frogi" filter="url(#f3d)">{P35.frog()}</g></g></g>')
    turt = f'<g id="turt" opacity="0" transform="{tfr(TUX0, TUY + 90, 0, TUS)}"><g filter="url(#f3d)">{P35.turtle()}</g></g>'
    animals = (f'<clipPath id="clipW"><rect x="-200" y="-400" width="1500" height="{WL+400+8}"/></clipPath>'
               f'<g clip-path="url(#clipW)">{fish}{frog}{turt}</g>')
    rips = "".join(P18.ripple(f"rip{n}", x, y, *RIPR[n]) for n, (x, y) in RIP.items())
    spl = P18.splash("spl0", FX, WL + 6, .9) + P18.splash("spl1", FX, WL + 6, .7) + P18.splash("spl2", FRX, FRY + 6, .6)
    bubs = (f'<g id="bubs0" opacity="0">' + "".join(f'<circle class="bub" cx="{FX - 60 + dx}" cy="{WL - 10 + dy}" r="{r}" fill="url(#gBubble)" opacity=".9"/>' for dx, dy, r in ((-20, 0, 14), (14, -26, 10), (34, -8, 8), (-2, -50, 7)))
            + f'<circle id="bigbub" cx="{FX - 70}" cy="{WL - 60}" r="20" fill="url(#gBubble)" stroke="#e6fbff" stroke-width="3" opacity="1"/></g>')
    bubs1 = (f'<g id="bubs1" opacity="0">' + "".join(f'<circle class="bub" cx="{FX + dx}" cy="{WL - 4 + dy}" r="{r}" fill="url(#gBubble)" opacity=".9"/>' for dx, dy, r in ((-24, 0, 12), (8, -26, 9), (26, -8, 7), (-6, -50, 6))) + '</g>')
    padS = f'<g transform="translate({PADS[0]},{PADS[1]})"><g id="padS"><g transform="scale(.62)">{PAD_HAT}</g></g></g>'
    flyPad = f'<g id="flyPad" transform="{tfr(*PADS)}">{PAD_HAT}</g>'
    mithu = f'<g filter="url(#f3d)"><g transform="translate({MI[0]},{MI[1]}) scale({MS})"><g id="mbob"><g id="mbody">{MITHU}</g></g></g></g>'
    golu = (f'<ellipse cx="{GX}" cy="{GY+8}" rx="150" ry="22" fill="#6a5a48" opacity=".25"/>'
            f'<g id="pgolu" transform="translate({GX},{GY}) scale({GS})"><g id="rgolu"><g id="lean"><g id="gsq"><g id="gwrap" filter="url(#f3d)">{GOLU}</g></g></g></g></g>')
    bx, by = BUN
    block = (f'<ellipse cx="{bx}" cy="{by+92}" rx="110" ry="14" fill="#6a5a48" opacity=".22"/>'
             f'<rect x="{bx-96}" y="{by}" width="192" height="90" rx="14" fill="url(#gBlock)"/><rect x="{bx-96}" y="{by}" width="192" height="14" rx="7" fill="#f8ecd6"/>'
             f'<path d="M{bx-40},{by+20} v62 M{bx+36},{by+20} v62" stroke="#c4a882" stroke-width="4" opacity=".6"/>')
    bunny = f'<g id="pbunny" transform="translate({bx},{by}) scale({BS})"><g id="rbunny"><g filter="url(#f3d)">{BUNNY}</g></g></g>'
    lilies = P18.lily(150, 1260, .8, True, 4) + P18.lily(FRX, FRY + 2, .78, False, 5) + P18.lily(1000, 1150, .5, False, 6) + P18.lily(880, 1400, .8, True, 7)
    svg = f'''<svg id="world" viewBox="0 0 1080 1920" width="1080" height="1920" xmlns="http://www.w3.org/2000/svg">
<defs>{defs}<filter id="fblurH" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="5"/></filter><filter id="fblurM" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="14"/></filter></defs>
<rect y="-200" width="1080" height="2320" fill="url(#gSkyG)"/>
<g transform="translate(0,{SHIFT})">
{cloud("cl0", 380, 470, .6)}{cloud("cl1", 760, 640, .45)}
<g transform="translate(520,1000) scale(.62)"><circle id="sunglow" r="270" fill="url(#gHaloG)"/><g>{sunrays}</g><circle r="86" fill="url(#gSunG2)"/>
  <ellipse cx="-24" cy="-8" rx="7" ry="11" fill="#9a4a10"/><ellipse cx="24" cy="-8" rx="7" ry="11" fill="#9a4a10"/>
  <path d="M-26,18 q26,22 52,0" stroke="#9a4a10" stroke-width="6" fill="none" stroke-linecap="round"/><ellipse cx="-40" cy="12" rx="12" ry="7" fill="#ff9a7a" opacity=".6"/><ellipse cx="40" cy="12" rx="12" ry="7" fill="#ff9a7a" opacity=".6"/></g>
<g filter="url(#fblurH)"><ellipse cx="840" cy="1050" rx="540" ry="120" fill="url(#gHillG2)"/><ellipse cx="180" cy="1066" rx="560" ry="130" fill="url(#gHillG1)"/></g>
<g id="motes">{motes}</g>
<rect x="0" y="1060" width="1080" height="60" fill="url(#gBankG)"/>
<g opacity=".95">{reeds(400, 6, 90)}{reeds(1070, 7, 110, -1)}</g>
<rect x="0" y="1095" width="1080" height="470" fill="url(#gWaterG)"/>
<path d="M0,1097 Q270,1090 540,1098 T1080,1096" stroke="#fff1d2" stroke-width="6" fill="none" opacity=".7"/>
<path d="M440,1110 L640,1110 L700,1500 L380,1500Z" fill="#ffe2a0" opacity=".16"/>
<g id="mist" filter="url(#fblurM)" opacity=".6"><ellipse cx="300" cy="1088" rx="420" ry="30" fill="#fff3e0"/><ellipse cx="820" cy="1100" rx="360" ry="26" fill="#fff3e0"/></g>
{glints()}
<g opacity=".5">{"".join(f'<path d="M{x},{y} q30,-8 60,0" stroke="#fff1d2" stroke-width="4" fill="none"/>' for x, y in [(80, 1180), (240, 1300), (980, 1290), (130, 1420), (900, 1460)])}</g>
{P18.peepal(60, 1100)}
{lilies}
{padS}
{rips}
{bubs}{bubs1}
{animals}
{spl}
{mithu}
<rect x="0" y="1548" width="1080" height="520" fill="url(#gStoneG)"/>
<rect x="0" y="1548" width="1080" height="14" fill="#cdb38f" opacity=".7"/>
<path d="M0,1650 H1080 M0,1790 H1080" stroke="#cdb38f" stroke-width="6" opacity=".7"/>
<path d="M180,1562 V1650 M520,1562 V1650 M860,1562 V1650 M90,1650 V1790 M400,1650 V1790 M720,1650 V1790 M1000,1650 V1790" stroke="#d3bb98" stroke-width="4" opacity=".6"/>
{P18.railing(1450, 1548)}
{block}
{golu}
{bunny}
{sparkle("sp0", FX-70, WL-70, .7)}{sparkle("sp1", FX, WL-160, 1.0)}{sparkle("sp2", FRX, FRY-150, .9)}{sparkle("sp3", HAT_W[0], HAT_W[1]-20, 1.0)}{sparkle("sp4", TUX1+90, TUY-80, .9)}
{flyPad}
</g>
{lens()}
</svg>'''
    css = """
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-latin-800-normal.woff2) format("woff2");font-weight:800}
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-devanagari-800-normal.woff2) format("woff2");font-weight:800;unicode-range:U+0900-097F,U+1CD0-1CF9,U+200C-200D,U+20A8,U+20B9,U+25CC,U+A830-A839,U+A8E0-A8FF}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#f6d6c2}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Baloo2,sans-serif}
#cam{position:absolute;inset:0}
#world{position:absolute;inset:0}
#ovl{position:absolute;inset:0}
.word{position:absolute;left:270px;width:820px;top:404px;text-align:center;line-height:1.08;white-space:nowrap}
.word .card{display:inline-block;background:rgba(255,246,232,.88);border-radius:48px;padding:6px 36px 12px}
.word .hi{font-size:104px;font-weight:800;-webkit-text-stroke:16px #fff;paint-order:stroke fill;text-shadow:0 10px 0 rgba(20,20,60,.22)}
.word .en{font-size:68px;font-weight:800;-webkit-text-stroke:14px #fff;paint-order:stroke fill;margin-top:4px;text-shadow:0 8px 0 rgba(20,20,60,.22)}
.word .q{display:inline-block;color:#6a1fc2}
.badge{position:absolute;top:296px;left:60px;padding:10px 24px;border-radius:40px;background:rgba(255,255,255,.94);color:#1e64d0;font-size:34px;font-weight:800;box-shadow:0 6px 0 rgba(20,20,60,.2)}
#recap{position:absolute;top:404px;left:190px;width:850px;display:flex;justify-content:space-between}
.pill{width:262px;background:rgba(255,246,232,.94);border-radius:40px;text-align:center;padding:6px 8px 12px;box-shadow:0 6px 0 rgba(20,20,60,.18)}
.pill .phi{font-size:68px;font-weight:800;line-height:1.15;-webkit-text-stroke:10px #fff;paint-order:stroke fill}
.pill .pen{font-size:48px;font-weight:800;color:#1565c0;line-height:1.05;-webkit-text-stroke:8px #fff;paint-order:stroke fill}
"""
    fit = """
function fitWords(){ document.querySelectorAll('.word .card > div').forEach(function(el){
  if(!el.dataset.fs) el.dataset.fs = parseFloat(getComputedStyle(el).fontSize);
  var fs = +el.dataset.fs; el.style.fontSize = fs + 'px'; el.style.display='inline-block';
  while (el.offsetWidth > 740 && fs > 40) { fs -= 2; el.style.fontSize = fs + 'px'; }
  el.style.display='block'; }); }
fitWords(); if (document.fonts) document.fonts.ready.then(fitWords);"""
    js = "\n".join(J)
    return f'''<!doctype html><html lang="hi" data-resolution="portrait"><head><meta charset="UTF-8"/>
<script src="assets/gsap.min.js"></script><style>{css}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
  <audio id="song" class="clip" src="assets/song.mp3" data-start="0" data-duration="{DUR}" data-volume="1"></audio>
  <div id="stage" class="clip" data-start="0" data-duration="{DUR}" data-track-index="0"><div id="cam">{svg}</div><div id="ovl">{overlays()}</div></div>
</div>
<script>
{fit}
const tl = gsap.timeline({{paused:true}});
{js}
tl.set({{}},{{}},{DUR});
window.__timelines = window.__timelines || {{}}; window.__timelines["main"] = tl; tl.seek(0);
</script></body></html>'''

open(f"{PROJ}/index.html", "w").write(html())
print("ok", len(J), "DUR", DUR, "hatW", HAT_W)
