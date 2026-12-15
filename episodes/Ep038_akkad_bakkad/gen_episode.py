"""Golu & Dost Ep 38 — गोलू की कविता #10: अक्कड़ बक्कड़ बम्बे बो (traditional counting-out rhyme, own melody) — "किसकी बारी? / Whose turn?"
Winter PARK with a NEW glossy front SWING झूला. A red YARN BALL hops friend to friend, one friend per count; Mithu wins round 1 (hat #31),
Bunny round 2, then Chintu, Pari and Golu swing too; the ball hops out to the viewer. Swing, riders and ball are computed in Python per frame
(attr transforms, 30 fps). usage: python3 gen_episode.py <project dir>"""
import json, math, sys, os
PROJ = sys.argv[1]; BEAT = 0.5
HERE = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(f"{HERE}/timing.json")); DUR = T["DUR"]; D = T["D"]
CUE = dict((k, v) for k, v in T["CUES"])
lips = json.load(open(f"{PROJ}/assets/lips.json"))
END = lambda lid: CUE[lid] + D[lid]
def f(v): return f"{v:.3f}"

# ---- Golu v2 + Ep20 winter clothes + yellow knot (rig) + Ep26 scarf tail
exec(open(f"{HERE}/golu_rig_ep20.py").read())
for k in ('id="g-cap" opacity="0"', 'id="g-sweat" opacity="0"'):
    assert k in GOLU; GOLU = GOLU.replace(k, k.replace(' opacity="0"', ''))
GOLU = GOLU.replace('class="sleeve" opacity="0"', 'class="sleeve"').replace('class="gmit" opacity="0"', 'class="gmit"')
F3D = tsrc[tsrc.index('<filter id="f3d"'):tsrc.index('</filter>') + len('</filter>')]
FLAP = '<path d="M-12,-238 l-34,58 l52,-30z" fill="#ff9a5c"/>'
assert FLAP in GOLU
TAIL = ('<path d="M-40,-232 C-62,-200 -78,-160 -92,-112 L-58,-104 C-50,-150 -36,-190 -22,-226Z" fill="url(#gScarfT)"/>'
        '<path d="M-90,-110 l-4,22 M-80,-108 l-2,22 M-70,-106 l0,22 M-60,-104 l2,20" stroke="#ff9a2a" stroke-width="6" stroke-linecap="round"/>'
        '<path d="M-48,-214 C-60,-186 -70,-160 -78,-128" stroke="#ffc27a" stroke-width="6" fill="none" stroke-linecap="round" opacity=".7"/>')
GOLU = GOLU.replace(FLAP, TAIL + FLAP, 1)
KIDS = ns["KIDS"]
ka, kb = KIDS[KIDS.index('<g id="kidA"'):KIDS.index('<g id="kidB"')], KIDS[KIDS.index('<g id="kidB"'):]
ka = ka.replace(' transform="translate(150,1880) scale(.78)"', '')
kb = kb.replace(' transform="translate(930,1880) scale(.78)"', '')
MITHU = open(f"{HERE}/mithu_src.txt").read()
BUNNY = open(f"{HERE}/bunny_v2.svg.txt").read()

def lg(id_, stops, x2=0, y2=1):
    return f'<linearGradient id="{id_}" x1="0" y1="0" x2="{x2}" y2="{y2}">' + "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops) + '</linearGradient>'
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
    rg("gScarfT", [(0, "#ffb055"), (.55, "#ff8a1a"), (1, "#e8590c")], "40%", "30%", "80%"),
    rg("gSunG", [(0, "#fffbe6"), (.5, "#ffe08a"), (1, "#ffb84a")], "40%", "38%", "65%"),
    rg("gHalo", [(0, "#fff3c4"), (.45, "#ffe9a088"), (1, "#ffe9a000")], "50%", "50%", "50%"),
    rg("gCanopy", [(0, "#a8ef7a"), (.55, "#58c24a"), (1, "#2f8f3a")], "38%", "30%", "75%"),
    rg("gBell", [(0, "#fff1a8"), (.5, "#ffc93c"), (1, "#c98a10")], "36%", "28%", "78%"),
    rg("gSunPatch", [(0, "#fff7d6aa"), (1, "#fff7d600")], "50%", "50%", "50%"),
    rg("gStarP", [(0, "#fff7b8"), (.55, "#ffd23f"), (1, "#f0a000")], "40%", "35%", "70%"),
    rg("gHeartP", [(0, "#ffb3c8"), (.55, "#ff4d6d"), (1, "#d81b45")], "38%", "30%", "75%"),
    lg("gSkyP", [(0, "#8fd0f5"), (.65, "#c9e9fb"), (1, "#fff3dc")]),
    lg("gGrassP", [(0, "#b4e08a"), (1, "#62ad48")]),
    rg("gShowGlow", [(0, "#fffbe6ee"), (.6, "#fff0a0aa"), (1, "#fff0a000")], "50%", "50%", "50%"),
    rg("gYarn", [(0, "#ff9a94"), (.5, "#ee3f4b"), (1, "#a81a30")], "36%", "28%", "78%"),
    rg("gLeafT", [(0, "#ffe08a"), (.6, "#f0a83a"), (1, "#c9762a")], "38%", "30%", "75%"),
    lg("gPole", [(0, "#4fd0e8"), (1, "#1f8fc4")]), lg("gSeat", [(0, "#ffd95a"), (1, "#f09a10")]), lg("gWood", [(0, "#d39a62"), (1, "#a86a3a")]),
])
#=== HELP
# ---------------- timeline helpers ----------------
J = []
def tl(s): J.append(s)
def word_in(i, t, punch=True):
    tl(f'tl.fromTo("#{i}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.35,ease:"back.out(1.5)",immediateRender:false}},{f(t)});')
    if punch: tl(f'tl.fromTo("#punch",{{scale:1}},{{scale:1.03,duration:.15,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def word_out(i, t): tl(f'tl.to("#{i}",{{opacity:0,scale:.6,duration:.18,ease:"power2.in"}},{f(t)});')
def card(i, t0, t1, punch=True): word_in(i, t0, punch); word_out(i, t1 - .18)
def happy(t0, t1):
    tl(f'tl.set("#g-eyes",{{opacity:0}},{f(t0)}); tl.set("#g-happy",{{opacity:1}},{f(t0)}); tl.set("#g-eyes",{{opacity:1}},{f(t1)}); tl.set("#g-happy",{{opacity:0}},{f(t1)});')
def bhappy(t0, t1):
    tl(f'tl.set("#b-eyes",{{opacity:0}},{f(t0)}); tl.set("#b-happy",{{opacity:1}},{f(t0)}); tl.set("#b-eyes",{{opacity:1}},{f(t1)}); tl.set("#b-happy",{{opacity:0}},{f(t1)});')
def look(x, t, y=0): tl(f'tl.to("#gwrap .pup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def blook(x, t, y=0): tl(f'tl.to(".bpup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def mlook(x, t, y=0): tl(f'tl.to(".mpup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def klook(x, t, y=0): tl(f'tl.to(".kpup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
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
def g_nod(t): tl(f'tl.fromTo("#g-head",{{y:0}},{{y:16,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{f(t)});')
def b_hop(t, h=40, d=.18): tl(f'tl.fromTo("#rbunny",{{y:0}},{{y:{-h},duration:{d},yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def bunny_cheer(t, hold=.8):
    barm("L", 120, t, .18); barm("R", -120, t + .06, .18)
    barm("L", 0, t + hold, .3, "power2.inOut"); barm("R", 0, t + hold + .06, .3, "power2.inOut")
def kids_cheer(t, hold=.9):
    for k, dd, a in (("A", 0, 98), ("B", .08, 118)): kidarms(k, a, t + dd, .18, "back.out(1.4)"); kidarms(k, 0, t + dd + hold, .3, "power2.inOut")
def kids_talk(t, dur):
    for k, d in (("A", 0), ("B", .1)):
        n = int(dur / .11)
        tl(f'tl.set("#kid{k} .ksmile",{{opacity:0}},{f(t+d)});')
        for j in range(n):
            big = j % 2 == 0
            tl(f'tl.set("#kid{k} .kmouth",{{opacity:{1 if big else 0}}},{f(t+d+j*.11)}); tl.set("#kid{k} .ksmall",{{opacity:{0 if big else 1}}},{f(t+d+j*.11)});')
        tl(f'tl.set("#kid{k} .kmouth",{{opacity:0}},{f(t+d+n*.11)}); tl.set("#kid{k} .ksmall",{{opacity:0}},{f(t+d+n*.11)}); tl.set("#kid{k} .ksmile",{{opacity:1}},{f(t+d+n*.11)});')
def ktalk(lid): kids_talk(CUE[lid], D[lid])
def cam(t, s, px, py, d=.5, ease="power2.inOut"):
    x = min(0, max(1080 * (1 - s), px * (1 - s))); y = min(0, max(1920 * (1 - s), py * (1 - s)))
    tl(f'tl.to("#cam",{{scale:{s},x:{x:.1f},y:{y:.1f},duration:{d},ease:"{ease}"}},{f(t)});')
def tfr(x, y, r=0, s=1.0): return f"translate({x:.1f},{y:.1f}) rotate({r:.1f}) scale({s:.3f})"
def fly(sel, t, p0, p1, r0, r1, s0, s1, d=.6, mid=None, hide=True, show=True):
    mid = mid or ((p0[0] + p1[0]) / 2, min(p0[1], p1[1]) - 150)
    if show: tl(f'tl.set("{sel}",{{opacity:1}},{f(t)});')
    tl(f'tl.fromTo("{sel}",{{attr:{{transform:"{tfr(*p0, r0, s0)}"}}}},{{attr:{{transform:"{tfr(*mid, (r0+r1)/2, (s0+s1)/2)}"}},duration:{d/2},ease:"power2.out",immediateRender:false}},{f(t)});')
    tl(f'tl.fromTo("{sel}",{{attr:{{transform:"{tfr(*mid, (r0+r1)/2, (s0+s1)/2)}"}}}},{{attr:{{transform:"{tfr(*p1, r1, s1)}"}},duration:{d/2},ease:"power2.in",immediateRender:false}},{f(t+d/2)});')
    if hide: tl(f'tl.set("{sel}",{{opacity:0}},{f(t+d)});')
def sparkle_at(k, t):
    tl(f'tl.fromTo("#sp{k}",{{opacity:0,scale:.3}},{{opacity:1,scale:1.15,transformOrigin:"50% 50%",duration:.25,ease:"back.out(2)",immediateRender:false}},{f(t)}); tl.to("#sp{k}",{{opacity:0,scale:1.4,duration:.35}},{f(t+.45)});')
#=== LAYOUT (screen coords, no world zoom)
GX, GY, GS = 214, 1722, .71
KS = .6
BAR = (668, 905); ROPE = 415
HOME = {"P": (492, 1716, KS), "B": (670, 1642, .55), "C": (848, 1718, KS), "M": (668, 893, .62), "G": (GX, GY, GS)}
SEATS = {"P": .5, "B": .5, "C": .5, "M": .72, "G": .5}             # scale on the swing
FEET = {"P": 62, "B": 40, "C": 62, "M": 8, "G": 58}                # feet below the plank (plank is redrawn in front = "sitting")
TOPS = {"P": (492, 1400), "B": (670, 1346), "C": (848, 1394), "M": (678, 704)}   # where the ball lands (ball centre)
NB = 23; SWP = DUR / NB                                             # swing period: whole number of periods = seamless loop
FPS = 30
ON = T["ON"]
CIRC1 = "PBCM"; CIRC2 = "BCP"
PTS1 = [(CUE[l] + o) for l in ("v1", "v2", "v3", "v4") for o in ON[l]]
PTS2 = [(CUE[l] + o) for l in ("e1", "e2", "e3", "e4") for o in ON[l]]
HITS = [(t, CIRC1[i % 4]) for i, t in enumerate(PTS1)] + [(t, CIRC2[i % 3]) for i, t in enumerate(PTS2)]
assert HITS[15][1] == "M" and HITS[31][1] == "B"                    # the count really lands on Mithu / Bunny
# riders: (who, t_on, t_off)
RIDES = [("M", T["mfly"], T["mback"]), ("B", T["bfly"], T["bback"]), ("C", T["con"], T["coff"]), ("P", T["pon"], T["poff"]), ("G", T["gon"], T["goff"])]
HOP = .42
def sm(x): x = max(0, min(1, x)); return x * x * (3 - 2 * x)
def amp(t):
    a = 4.0
    for _, a0, a1 in RIDES: a = max(a, 4 + 11 * sm((t - a0 - .25) / .6) * (1 - sm((t - a1 + .05) / .5)))
    return a
def ang(t): return amp(t) * math.sin(2 * math.pi * t / SWP)
def rot(x, y, a): a = math.radians(a); return x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)
def seat(t, down=0):
    dx, dy = rot(0, ROPE + down, -ang(t)); return BAR[0] + dx, BAR[1] + dy
def rider(w, t):
    hx, hy, hs = HOME[w]
    for who, a0, a1 in RIDES:
        if who != w or not (a0 <= t <= a1 + HOP): continue
        sx, sy = seat(t, FEET[w]); ss = SEATS[w]; ra = -ang(t) * .35
        if t < a0 + HOP: k = (t - a0) / HOP
        elif t <= a1: k = 1
        else: k = 1 - (t - a1) / HOP
        e = sm(k); lift = 4 * k * (1 - k) * (150 if w != "M" else -10)
        return hx + (sx - hx) * e, hy + (sy - hy) * e - lift, ra * e, hs + (ss - hs) * e
    return hx, hy, 0, hs
def trs(v): return f"translate({v[0]:.1f},{v[1]:.1f}) rotate({v[2]:.2f}) scale({v[3]:.3f})"
# trunk: rest 22 deg (points right/down); ball sits on the OUTSIDE of the trunk tip
TR = 18
def on_trunk(t, rt=TR):
    x, y, r, s = rider("G", t); lx, ly = rot(140, 52, rt); dx, dy = rot(lx * s, (-352 + ly) * s, r); return x + dx, y + dy
def on_mithu(t):
    x, y, r, s = rider("M", t); dx, dy = rot(16 * s, -300 * s, r); return x + dx, y + dy
def on_head(t): return HOME["G"][0] + 4, HOME["G"][1] - 590 * GS
# ball keys: (t_arrive, position fn, arc height, travel time, scale)
BK = [(-5, on_trunk, 0, 0, 1)]
hb = T["headbop"]
BK += [(hb + .3, on_head, 90, .3, 1), (hb + .62, on_head, 70, .3, 1), (hb + 1.0, on_trunk, 110, .36, 1)]
prev = None
for i, (t, w) in enumerate(HITS):
    if i == 16: BK.append((T["ballback"] + .5, on_trunk, 60, .5, 1))
    gap = t - (HITS[i-1][0] if i and i != 16 else t - .5)
    BK.append((t, (lambda p: (lambda _t: p))(TOPS[w]) if i != 15 else on_mithu, (34 if w == "M" else 92) if gap > .3 else (30 if w == "M" else 60), min(.36, gap * .68), 1))
BK.append((T["bwin"] + .62, on_trunk, 120, .42, 1))
x2 = CUE["x2"]
BK += [(x2 + .55, lambda _t: (540, 1120), 60, .55, 4.2), (x2 + 1.75, lambda _t: (540, 1120), 0, .01, 4.2), (x2 + 2.3, on_trunk, 120, .5, 1)]
BK.sort(key=lambda b: b[0])
def ball(t):
    cur = BK[0]
    for k in range(len(BK)):
        if BK[k][0] <= t + 1e-6: cur = BK[k]; idx = k
    nxt = BK[idx + 1] if idx + 1 < len(BK) else None
    if nxt and t > nxt[0] - nxt[3]:
        t0 = nxt[0] - nxt[3]; k = (t - t0) / nxt[3]; p0, p1 = cur[1](t), nxt[1](t)
        x = p0[0] + (p1[0] - p0[0]) * k; y = p0[1] + (p1[1] - p0[1]) * k - 4 * k * (1 - k) * nxt[2]
        return x, y, 0, cur[4] + (nxt[4] - cur[4]) * sm(k), 1.06 - .12 * abs(2 * k - 1), idx + k
    x, y = cur[1](t); dt = t - cur[0]; sq = 1 - .2 * math.exp(-dt * 9) * math.cos(dt * 22)
    if cur[4] > 2: sq = 1 + .05 * math.sin(dt * 9)
    return x, y, 0, cur[4], sq, idx

#=== ART
def yarn():
    return ('<g id="ballt"><path d="M30,18 q26,6 30,26 q3,16 18,12" stroke="#d92f40" stroke-width="7" fill="none" stroke-linecap="round"/></g>'
            '<g id="bfeet" opacity="0"><ellipse cx="-18" cy="44" rx="15" ry="9" fill="#ffb03a"/><ellipse cx="18" cy="44" rx="15" ry="9" fill="#ffb03a"/></g>'
            '<circle r="44" fill="url(#gYarn)"/>'
            '<path d="M-40,-12 Q-6,-44 36,-22 M-43,4 Q-4,-30 42,-6 M-41,18 Q-2,-14 43,10 M-12,42 Q-34,8 -14,-41 M4,43 Q-16,6 4,-43 M20,39 Q2,4 22,-37" stroke="#ffb3ad" stroke-width="4.5" fill="none" stroke-linecap="round" opacity=".75"/>'
            '<path d="M-30,30 Q4,6 40,22" stroke="#8f1228" stroke-width="4" fill="none" stroke-linecap="round" opacity=".45"/>'
            '<ellipse cx="-16" cy="-24" rx="12" ry="7" fill="#fff" opacity=".6" transform="rotate(-28 -16 -24)"/>'
            '<g id="bface" opacity="0"><circle cx="-14" cy="-4" r="13" fill="#fff"/><circle cx="14" cy="-4" r="13" fill="#fff"/><circle cx="-10" cy="-3" r="7" fill="#2a1a3a"/><circle cx="18" cy="-3" r="7" fill="#2a1a3a"/>'
            '<circle cx="-8" cy="-6" r="2.4" fill="#fff"/><circle cx="20" cy="-6" r="2.4" fill="#fff"/><path d="M-11,16 q11,11 22,0" stroke="#5a0a1a" stroke-width="5" fill="none" stroke-linecap="round"/></g>')
def swing_frame():
    x, y = BAR; L, R = 398, 938
    leg = lambda a, b: f'<path d="M{a},{y+6} L{b},1500" stroke="url(#gPole)" stroke-width="30" stroke-linecap="round"/><path d="M{a-5},{y+16} L{b-6},1490" stroke="#c8f4ff" stroke-width="6" stroke-linecap="round" opacity=".65"/>'
    return (f'<ellipse cx="{x}" cy="1506" rx="330" ry="20" fill="#2a5a3a" opacity=".16"/>'
            f'{leg(L+18, L-34)}{leg(L+26, L+62)}{leg(R-18, R+34)}{leg(R-26, R-62)}'
            f'<rect x="{L-10}" y="{y-20}" width="{R-L+20}" height="38" rx="19" fill="#ff5fa2"/><rect x="{L+6}" y="{y-14}" width="{R-L-12}" height="9" rx="4.5" fill="#ffd0e4" opacity=".85"/>'
            f'<circle cx="{L}" cy="{y}" r="26" fill="url(#gSeat)"/><circle cx="{R}" cy="{y}" r="26" fill="url(#gSeat)"/>')
PLANK = (f'<rect x="-96" y="-12" width="192" height="30" rx="13" fill="url(#gSeat)"/><rect x="-84" y="-8" width="168" height="8" rx="4" fill="#fff3b0" opacity=".85"/>'
         f'<circle cx="-82" cy="3" r="7" fill="#c9762a"/><circle cx="82" cy="3" r="7" fill="#c9762a"/>')
ROPES = "".join(f'<g transform="translate({BAR[0]+k*82},{BAR[1]})"><g id="sw{n}" transform="rotate(0)"><path d="M0,6 V{ROPE}" stroke="#b98a52" stroke-width="13" stroke-linecap="round"/><path d="M0,12 V{ROPE}" stroke="#f0d09a" stroke-width="6" stroke-dasharray="10 9"/></g></g>' for k, n in ((-1, "L"), (1, "R")))
LEAFC = ["#ffb020", "#ff7a2a", "#e85a1a", "#ffd34a", "#c9a227"]
def leaf(c, s=1): return f'<g transform="scale({s})"><path d="M-22,0 Q0,-24 22,0 Q0,24 -22,0Z" fill="{c}"/><path d="M-18,0 L20,0" stroke="#8a4a10" stroke-width="3" opacity=".6"/></g>'
def park():
    trees = "".join(f'<g transform="translate({x},{y}) scale({s})" filter="url(#fblurT)"><rect x="-12" y="-30" width="24" height="110" rx="8" fill="#a8714a"/><circle cy="-80" r="78" fill="url(#{c})"/><circle cx="-56" cy="-46" r="48" fill="url(#{c})"/><circle cx="58" cy="-48" r="50" fill="url(#{c})"/></g>'
                    for x, y, s, c in [(60, 1120, 1.25, "gLeafT"), (250, 1090, .9, "gCanopy"), (470, 1110, .75, "gLeafT"), (800, 1105, .8, "gCanopy"), (1010, 1115, 1.2, "gLeafT")])
    ground = "".join(f'<g transform="translate({x},{y}) rotate({r})">{leaf(LEAFC[i%5], .9)}</g>' for i, (x, y, r) in enumerate([(60, 1560, 20), (330, 1600, -30), (590, 1770, 60), (760, 1790, -10), (990, 1580, 40), (110, 1840, -50), (960, 1830, 15), (520, 1850, 35)]))
    flowers = "".join(ns["flower"](x, y, c, i) for i, (x, y, c) in enumerate([(60, 1440, "#ffc51c"), (285, 1455, "#ff6b9a"), (1005, 1455, "#a66bff")]))
    tufts = "".join(f'<path d="M{x},{y} q-6,-22 -14,-28 M{x},{y} q0,-26 2,-36 M{x},{y} q6,-22 16,-26" stroke="#4f9a3c" stroke-width="5" fill="none" stroke-linecap="round" opacity=".7"/>' for x, y in [((i * 173) % 1060 + 10, 1530 + (i * 97) % 370) for i in range(16)])
    return (f'<g filter="url(#fblurH)"><ellipse cx="200" cy="1210" rx="560" ry="170" fill="#bfe3c8"/><ellipse cx="900" cy="1220" rx="600" ry="190" fill="#aedcb4"/></g>{trees}'
            f'<g id="mist" opacity=".6">' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="34" fill="#ffffff" filter="url(#fblurH)"/>' for x, y, rx in ((120, 1185, 260), (560, 1200, 300), (980, 1180, 260), (1300, 1195, 280))) + '</g>'
            f'<path d="M0,1230 Q540,1180 1080,1230 V1980 H0Z" fill="url(#gGrassP)"/><path d="M0,1500 Q540,1455 1080,1505 L1080,1560 Q540,1505 0,1555Z" fill="#d3f2a8" opacity=".45"/>{tufts}{ground}{flowers}')
def stump():
    x, y, _ = HOME["B"]
    return (f'<ellipse cx="{x}" cy="{y+76}" rx="104" ry="16" fill="#2a5a3a" opacity=".22"/><path d="M{x-78},{y} L{x-88},{y+74} Q{x},{y+92} {x+88},{y+74} L{x+78},{y}Z" fill="url(#gWood)"/>'
            f'<ellipse cx="{x}" cy="{y}" rx="78" ry="17" fill="#f3d09a"/><ellipse cx="{x}" cy="{y}" rx="50" ry="10" fill="none" stroke="#c98a4e" stroke-width="4"/><ellipse cx="{x}" cy="{y}" rx="22" ry="4" fill="none" stroke="#c98a4e" stroke-width="4"/>')

#=== CARDS
WORDS = [("wHook", "किसकी बारी?", "Whose turn?", "#6a1fc2"), ("wM", "मिठू की बारी!", "Mithu's turn!", "#2e7d32"), ("wB0", "मेरी बारी?", "My turn?", "#c2185b"),
         ("wAll", "सबकी बारी आएगी!", "Everyone gets a turn!", "#e65100"), ("wB", "बनी की बारी!", "Bunny's turn!", "#c2185b"), ("wC", "चिंटू की बारी!", "Chintu's turn!", "#b85c00"),
         ("wP", "परी की बारी!", "Pari's turn!", "#d81b60"), ("wWho", "अब किसकी बारी?", "Whose turn now?", "#6a1fc2"), ("wYou", "तुम्हारी बारी!", "Your turn!", "#e0282e"),
         ("wBye", "कल फिर मिलेंगे!", "See you tomorrow!", "#6a1fc2")]
CC = ["#e0282e", "#1e64d0", "#16853a", "#8e24aa"]
KAR = {"v1": (["अक्कड़", "बक्कड़", "बम्बे", "बो!"], "Akkad, bakkad, bambe, bo!", 1), "v3": (["सौ", "में", "लगा", "धागा!"], "A thread on the hundred!", 1),
       "v4": (["चोर", "निकल", "के", "भागा!"], "Off ran the naughty ball!", 1), "e1": (["अक्कड़", "बक्कड़", "बम्बे", "बो!"], "Akkad, bakkad, bambe, bo!", 1),
       "e3": ([("Round", 1), ("and", 0), ("round", 1), ("<br>", 2), ("the red", 0), ("thread", 1), ("goes!", 1)], "गोल-गोल घूमे धागा!", 0),
       "e4": ([("Who", 1), ("is", 0), ("next?", 1), ("<br>", 2), ("Nobody", 1), ("knows!", 1)], "अब कौन? किसे पता!", 0)}
NUMS = [("n80", "80", "अस्सी", "Eighty", "#e0282e"), ("n90", "90", "नब्बे", "Ninety", "#1e64d0"), ("n100", "100", "सौ", "One hundred", "#16853a")]
def overlays():
    w = '<div class="badge">गोलू की कविता #10 · Golu\'s Rhymes</div>'
    for i, hi, en, c in WORDS: w += f'<div class="word" id="{i}"><div class="card"><div class="hi" style="color:{c}">{hi}</div><div class="en" style="color:#1565c0">{en}</div></div></div>'
    for k, (ws, sub, hifirst) in KAR.items():
        spans = []; j = 0
        for x in ws:
            x, b = (x, 1) if isinstance(x, str) else x
            if b == 2: spans.append(x); continue
            if b: spans.append(f'<span class="kw" id="{k}w{j}" style="color:{CC[j]}">{x}</span>'); j += 1
            else: spans.append(f'<span class="kn">{x}</span>')
        assert j == 4
        row = f'<div class="{"hi" if hifirst else "hi lat"}">{" ".join(spans)}</div>'; s = f'<div class="en" style="color:#1565c0">{sub}</div>'
        w += f'<div class="word kar" id="k_{k}"><div class="card">{row}{s}</div></div>'
    w += '<div id="nums">' + "".join(f'<div class="num" data-layout-allow-overflow id="{i}"><div class="dg" data-layout-allow-overflow style="color:{c}">{d}</div><div class="nh">{h}</div><div class="ne">{e}</div></div>' for i, d, h, e, c in NUMS) + '</div>'
    return w

#=== TIMELINE
def frames(sel, fn, t0=0, t1=None, only_change=True):
    last = None
    for i in range(int(t0 * FPS), int((DUR if t1 is None else t1) * FPS) + 1):
        v = fn(i / FPS)
        if v != last: tl(f'tl.set("{sel}",{{attr:{{transform:"{v}"}}}},{max(0, i/FPS-.004):.4f});'); last = v
def klk(k, x, y, t): tl(f'tl.to("#kid{k} .kpup",{{x:{x},y:{y},duration:.14,ease:"power2.out"}},{f(t)});')
def allook(p, t, skip=""):     # everyone's eyes follow the ball
    def d(hx, hy, m): dx, dy = p[0] - hx, p[1] - hy; n = max(1, math.hypot(dx, dy)); g = min(1, n / 160); return round(dx / n * m * g, 1), round(dy / n * m * g, 1)
    a, b = d(GX, 1400, 26); look(a, t, b); a, b = d(670, 1500, 20); blook(a, t, b)
    a, b = d(492, 1520, 9); klk("A", a, b, t); a, b = d(848, 1520, 9); klk("B", a, b, t); a, b = d(678, 760, 5); mlook(a, t, b)
RID = {"P": "#hopP", "B": "#hopB", "C": "#hopC", "M": "#hopM"}
def phop(w, t, h=24):
    tl(f'tl.fromTo("{RID[w]}",{{y:0}},{{y:{-h},duration:.11,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t+.02)});')
    tl(f'tl.fromTo("#gl{w}",{{opacity:0}},{{opacity:1,duration:.07,immediateRender:false}},{f(t)}); tl.to("#gl{w}",{{opacity:0,duration:.12}},{f(t+.16)});')
def kidarms(k, a, t, d=.2, ease="back.out(1.6)"):
    tl(f'tl.to("#k{k}-armL",{{rotation:{a},svgOrigin:"-62 -230",duration:{d},ease:"{ease}"}},{f(t)}); tl.to("#k{k}-armR",{{rotation:{-a},svgOrigin:"62 -230",duration:{d},ease:"{ease}"}},{f(t+.04)});')
def kar(k, tend):
    t = CUE[k]; word_in("k_" + k, t - .08, False); word_out("k_" + k, tend - .18)
    for j, o in enumerate(ON[k]):
        tl(f'tl.fromTo("#{k}w{j}",{{opacity:.38,scale:.94}},{{opacity:1,scale:1.1,duration:.1,ease:"power2.out",immediateRender:true}},{f(t+o)}); tl.to("#{k}w{j}",{{scale:1,duration:.2}},{f(t+o+.16)});')
def nums(ts, tend, en=None):
    for j, (i, *_x) in enumerate(NUMS):
        tl(f'tl.fromTo("#{i}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.26,ease:"back.out(2.2)",immediateRender:false}},{f(ts[j]-.04)});')
        if en: tl(f'tl.fromTo("#{i}",{{scale:1}},{{scale:1.14,duration:.13,yoyo:true,repeat:1,immediateRender:false}},{f(en[j])});')
        tl(f'tl.to("#{i}",{{opacity:0,scale:.6,duration:.16}},{f(tend-.16)});')
def garms(a, t, d=.2): garm("L", a, t, d); garm("R", -a, t + .04, d)
def bsad(t0, t1):
    tl(f'tl.to("#b-earL",{{rotation:-30,duration:.3}},{f(t0)}); tl.to("#b-earR",{{rotation:26,duration:.3}},{f(t0+.05)}); tl.to("#b-earL",{{rotation:0,duration:.3,ease:"back.out(2)"}},{f(t1)}); tl.to("#b-earR",{{rotation:0,duration:.3,ease:"back.out(2)"}},{f(t1+.05)});')

def build():
    tl('gsap.set(".word,.num",{opacity:0,scale:.3}); gsap.set(".spk",{opacity:0}); gsap.set(".gl",{opacity:0});')
    tl(f'gsap.set("#g-trunk",{{svgOrigin:"0 -352",rotation:{TR}}}); gsap.set("#g-ear",{{svgOrigin:"-90 -380"}}); gsap.set("#g-ear2",{{svgOrigin:"90 -380"}});')
    tl('gsap.set("#b-earL",{svgOrigin:"-40 -300"}); gsap.set("#b-earR",{svgOrigin:"44 -300"}); gsap.set("#cam",{transformOrigin:"0px 0px"});')
    nb = int(DUR / BEAT)
    tl(f'tl.to("#g-body",{{scaleY:.955,scaleX:1.022,svgOrigin:"0 0",duration:{BEAT/2},yoyo:true,repeat:{nb*2-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#m-wing",{{rotation:-6,svgOrigin:"-24 -140",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#b-head",{{rotation:3,svgOrigin:"0 -150",duration:{BEAT},yoyo:true,repeat:{nb-3},ease:"sine.inOut"}},0.15);')
    tl(f'tl.to("#kA",{{y:-7,duration:{BEAT/2},yoyo:true,repeat:{nb*2-3},ease:"sine.inOut"}},0.1); tl.to("#kB",{{y:-6,duration:{BEAT/2},yoyo:true,repeat:{nb*2-3},ease:"sine.inOut"}},0.33);')
    tl(f'tl.fromTo("#mist",{{x:0}},{{x:-120,duration:{DUR/2},yoyo:true,repeat:1,ease:"sine.inOut"}},0); tl.fromTo("#cl0",{{x:0}},{{x:60,duration:{DUR/2},yoyo:true,repeat:1,ease:"sine.inOut"}},0); tl.fromTo("#cl1",{{x:0}},{{x:-50,duration:{DUR/2},yoyo:true,repeat:1,ease:"sine.inOut"}},0);')
    for k in range(9):      # slow falling leaves behind the swing
        a = (k * 5.1) % (DUR - 7); tl(f'tl.fromTo("#fl{k}",{{x:0,y:0,rotation:0,opacity:0}},{{x:{-120 if k%2 else 120},y:760,rotation:{300 if k%2 else -260},duration:6.5,ease:"none",immediateRender:false}},{f(a)}); tl.to("#fl{k}",{{opacity:.85,duration:.5}},{f(a)}); tl.to("#fl{k}",{{opacity:0,duration:.6}},{f(a+5.9)});')
    for k in range(int(DUR / 3)):
        t = 2.9 + k * 3.0
        if t > DUR - 1.5: break
        tl(f'tl.fromTo("#g-ear",{{rotation:0}},{{rotation:-8,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{t:.2f}); tl.fromTo("#g-ear2",{{rotation:0}},{{rotation:8,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{t+.12:.2f});')
    # computed motion: swing, riders, ball
    frames("#swL,#swR", lambda t: f"rotate({-ang(t):.2f})")      # each rope turns about its own ring; the plank stays level
    frames("#sw,#sw2", lambda t: f"translate({seat(t)[0]:.1f},{seat(t)[1]:.1f})")
    for _, a0, a1 in RIDES: tl(f'tl.set("#sw2",{{opacity:1}},{f(a0+HOP-.03)}); tl.set("#sw2",{{opacity:0}},{f(a1+.03)});')
    for w in "PBCMG": frames("#r" + w, lambda t, w=w: trs(rider(w, t)))
    def bt(t):
        x, y, r, s, sq, _ = ball(t); return f"translate({x:.1f},{y:.1f}) scale({s*(2-sq):.3f},{s*sq:.3f})"
    frames("#ball", bt)
    # rolling spin; unwinds smoothly to upright (nearest full turn) after each round instead of snapping
    SPINS = [(PTS1[0] - .4, PTS1[11]), (PTS2[0] - .4, T["bwin"])]; UNW = [(PTS1[11], CUE["v4"] - .1), (T["bwin"] + .2, T["bwin"] + .62)]
    sp = [0.0, None, 0.0]
    def spin(t):
        x = ball(t)[0]
        if sp[1] is not None and any(a <= t <= b for a, b in SPINS): sp[0] += (x - sp[1]) * .9 + (9 if CUE["e3"] <= t <= END("e3") else 0); sp[2] = sp[0]
        for a, b in UNW:
            if a < t <= b + .04: sp[0] = sp[2] + (round(sp[2] / 360) * 360 - sp[2]) * sm((t - a) / (b - a))
        sp[1] = x; return f"rotate({sp[0]:.1f})"
    frames("#balls", spin)
    # ===== HOOK: everyone hops with hands up "my turn!", ball bops Golu's head
    tl('gsap.set("#b-stars",{opacity:0}); gsap.set("#wHook",{opacity:1,scale:.94}); gsap.set("#kA-armL",{rotation:98,svgOrigin:"-62 -230"}); gsap.set("#kA-armR",{rotation:-98,svgOrigin:"62 -230"}); gsap.set("#kB-armL",{rotation:118,svgOrigin:"-62 -230"}); gsap.set("#kB-armR",{rotation:-118,svgOrigin:"62 -230"}); gsap.set("#gwrap .pup",{x:20,y:10}); gsap.set("#b-eyes",{opacity:0}); gsap.set("#b-happy",{opacity:1}); gsap.set("#b-armL",{rotation:120,svgOrigin:"-60 -148"}); gsap.set("#b-armR",{rotation:-120,svgOrigin:"60 -148"});')
    tl('tl.set("#wHook",{opacity:1,scale:.94},0); tl.to("#wHook",{scale:1,duration:.3,ease:"back.out(3)"},0.02);')
    for k in "AB": tl(f'tl.set("#k{k}-armL",{{rotation:{98 if k=="A" else 118},svgOrigin:"-62 -230"}},0); tl.set("#k{k}-armR",{{rotation:{-98 if k=="A" else -118},svgOrigin:"62 -230"}},0);')
    tl('tl.set("#b-armL",{rotation:120,svgOrigin:"-60 -148"},0); tl.set("#b-armR",{rotation:-120,svgOrigin:"60 -148"},0);')
    ktalk("h1"); bhappy(0, END("h1")); m_wing(.05, 6)
    for j in range(3):
        for w, dd in (("P", 0), ("C", .07), ("B", .14), ("M", .2)): tl(f'tl.fromTo("{RID[w]}",{{y:0}},{{y:-38,duration:.17,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(.02+j*.5+dd)});')
    kidarms("A", 0, END("h1"), .3, "power2.inOut"); kidarms("B", 0, END("h1") + .06, .3, "power2.inOut"); barm("L", 0, END("h1"), .3, "power2.inOut"); barm("R", 0, END("h1"), .3, "power2.inOut")
    h = T["headbop"]; allook((670, 1300), .01)
    look(20, 0.0, 10); trunk(-14, h - .02, .1, "power2.out"); trunk(TR, h + .2, .25)
    look(4, h + .1, -28)
    for q in (h + .3, h + .62): tl(f'tl.fromTo("#gsq",{{scaleY:1,scaleX:1}},{{scaleY:.93,scaleX:1.04,svgOrigin:"0 0",duration:.08,yoyo:true,repeat:1,immediateRender:false}},{f(q)});')
    happy(h + .34, h + .95); look(22, h + 1.0, 14); trunk(TR + 10, h + 1.0, .08, "power2.out"); trunk(TR, h + 1.1, .25)
    look(26, CUE["h2"], -4); g_nod(CUE["h2"] + .3)
    for j, w in enumerate("PBCM"): phop(w, CUE["h2"] + .85 + j * .13, 18)
    look(0, CUE["h2"] + 1.5, 4); g_nod(CUE["h2"] + 1.6); word_out("wHook", CUE["v1"] - .3)
    # ===== the counts
    for i, (t, w) in enumerate(HITS):
        allook(TOPS[w], t - .2); phop(w, t); 
        trunk(TR + 14, t - .06, .07, "power2.out"); trunk(TR, t + .08, .14, "power2.out")
        tl(f'tl.fromTo("#g-head",{{y:0}},{{y:9,duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(t)});')
        if i >= 16 and w == "B":    # Bunny's ears rise a little more each time the count touches her
            r = 4 + (i - 16) * .7; tl(f'tl.fromTo("#b-earL",{{rotation:0}},{{rotation:{r:.1f},duration:.12,yoyo:true,repeat:1,immediateRender:false}},{f(t)}); tl.fromTo("#b-earR",{{rotation:0}},{{rotation:{-r:.1f},duration:.12,yoyo:true,repeat:1,immediateRender:false}},{f(t)});')
    for l in ("v2", "v4", "e1", "e2", "e3", "e4"): ktalk(l)
    kar("v1", CUE["v2"] - .08); kar("v3", CUE["v4"] - .1); kar("v4", T["point"] + .35)
    nums([PTS1[4], PTS1[5], PTS1[7]], CUE["v3"] - .1)
    v4 = CUE["v4"]
    tl(f'tl.to("#bface,#bfeet",{{opacity:1,duration:.08}},{f(v4-.2)}); tl.to("#bfeet",{{opacity:0,duration:.1}},{f(T["hat"])}); tl.to("#bface",{{opacity:0,duration:.15}},{f(T["ballback"])});')
    ht = T["hat"]; sparkle_at(2, ht)
    tl(f'tl.fromTo("#m-all",{{scaleY:1}},{{scaleY:.84,svgOrigin:"0 0",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(ht)});')
    # surprise beat: Golu points to the swing, all cheer
    p = T["point"]; trunk(-44, p, .18); look(26, p, -24); kids_cheer(p + .05, .8); happy(p + .25, CUE["m1"] + .3); trunk(TR, CUE["m1"] + .5, .3, "power2.inOut")
    card("wM", CUE["m1"] - .02, END("m1") + .05, False); mtalk("m1"); m_wing(T["mfly"], 4)
    allook(seat(0), T["mfly"] + .1); klk("A", 6, -8, T["mfly"]); klk("B", -6, -8, T["mfly"])
    # ===== Bunny hopes
    b = CUE["b1"]; card("wB0", b - .02, END("b1") + .1, False); bsad(b - .1, CUE["g1"] + .9); barm("R", -118, b + .1, .22); barm("R", 0, CUE["g1"] + .8, .3, "power2.inOut"); blook(-18, b, -2)
    look(26, b, 6); g_nod(CUE["g1"] + .1); g_nod(CUE["g1"] + .6); card("wAll", CUE["g1"] - .02, END("k1") + .12, False); bhappy(CUE["g1"] + .9, END("k1"))
    ktalk("k1"); kids_cheer(CUE["k1"], 1.1); bunny_cheer(CUE["k1"] + .05, 1.0); happy(CUE["k1"], END("k1")); g_hop(CUE["k1"] + .1, 20); g_hop(CUE["k1"] + .6, 20)
    tl(f'tl.to("#m-all",{{rotation:20,svgOrigin:"0 0",duration:.18,yoyo:true,repeat:1,ease:"power2.inOut"}},{f(T["ballback"]-.14)});')
    # ===== round 2 (closer, ball glows)
    cam(CUE["e1"] - .4, 1.075, 300, 880, .6); kar("e1", CUE["e2"] - .08); nums([PTS2[4], PTS2[5], PTS2[6]], CUE["e3"] - .1); kar("e3", CUE["e4"] - .1); kar("e4", CUE["b2"] - .02)
    tl(f'tl.to("#bglow",{{opacity:1,duration:.3}},{f(CUE["e1"]-.3)}); tl.to("#bglow",{{opacity:0,duration:.3}},{f(T["bwin"]+.5)});')
    cam(T["bwin"] + .2, 1.0, 300, 880, .5)
    w = T["bwin"]; sparkle_at(3, w)
    # ===== Bunny swings
    card("wB", CUE["b2"], END("b2") + .28, False); bhappy(T["bfly"] + .5, T["bback"]); barm("L", 95, T["bfly"] + .2); barm("R", -95, T["bfly"] + .24); barm("L", 0, T["bback"] + .3, .3); barm("R", 0, T["bback"] + .3, .3)
    tl(f'tl.fromTo("#rgolu",{{y:0}},{{y:-30,duration:.17,yoyo:true,repeat:3,ease:"power2.out",immediateRender:false}},{f(w+.1)});'); happy(CUE["b2"] + .1, END("b2")); kids_cheer(CUE["b2"] + .1, 1.2)
    allook((670, 1150), CUE["b2"] + .4, "B"); blook(0, T["bfly"] + .3, 2)
    # ===== Chintu, Pari, Golu swing
    for k, a0, a1, c in (("B", T["con"], T["coff"], "wC"), ("A", T["pon"], T["poff"], "wP")):
        kidarms(k, 100, a0 + .15); kidarms(k, 0, a1 + .25, .25, "power2.inOut"); card(c, a0 + .1, a1 + .16, False); klk(k, 0, 3, a0 + .1)
    look(26, T["con"], -12); g_nod(CUE["l1"] + .2); g_nod(CUE["l1"] + 1.0); look(24, T["pon"], -12); bunny_cheer(T["pon"] + .2, .6)
    g0, g1_ = T["gon"], T["goff"]
    tl(f'tl.to("#shG",{{opacity:0,duration:.2}},{f(g0)}); tl.to("#shG",{{opacity:.22,duration:.2}},{f(g1_+HOP-.1)});')
    garms(88, g0 + .2); garms(0, g1_ + .2, .3); look(0, g0 + .3, 6); happy(CUE["r2"], g1_ + .2)
    r1, r2 = CUE["r1"], CUE["r2"]; d1, d2 = D["r1"], D["r2"]
    nums([r1 + .02, r1 + d1 * .36, r1 + d1 * .72], END("r2") + .25, [r2 + .02, r2 + d2 * .3, r2 + d2 * .6])
    ktalk("r2"); kids_cheer(r2, 1.4); bunny_cheer(r2 + .1, 1.2); bhappy(r2, END("r2")); klk("A", 7, -8, g0 + .2); klk("B", -7, -8, g0 + .2); blook(0, g0 + .2, -18)
    # ===== viewer's turn
    x1 = CUE["x1"]; card("wWho", x1, CUE["x2"] - .02, False); look(0, x1 + .2, 4); klk("A", 0, 2, x1 + .4); klk("B", 0, 2, x1 + .45); blook(0, x1 + .4, 2); mlook(0, x1 + .4, 3)
    tl(f'tl.fromTo("#g-head",{{rotation:0}},{{rotation:-7,svgOrigin:"0 -240",duration:.3,yoyo:true,repeat:1,repeatDelay:.7,ease:"power2.inOut",immediateRender:false}},{f(x1+.7)});')
    for j in range(2): tl(f'tl.fromTo("#bballj",{{y:0}},{{y:-46,duration:.2,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(T["pause"]+.1+j*.45)});')
    x = CUE["x2"]; card("wYou", x, x + 1.75, False); ktalk("x2"); happy(x + .1, END("x2")); bhappy(x + .1, END("x2")); kids_cheer(x + .1, 1.3); sparkle_at(4, x + .5)
    tl(f'tl.to("#bface",{{opacity:1,duration:.15}},{f(x+.1)}); tl.to("#bface",{{opacity:0,duration:.2}},{f(x+2.0)});')
    y = CUE["g9"]; card("wBye", max(y, x + 1.78), DUR - .32, False); happy(y + .1, END("g9"))
    garm("L", 110, y + .1, .2); tl(f'tl.to("#g-armL",{{rotation:84,svgOrigin:"-128 -226",duration:.15,yoyo:true,repeat:5}},{f(y+.3)});'); garm("L", 0, y + 1.3, .25, "power2.inOut"); m_wing(y + .2, 5)
    # ===== loop: arms up again, hook card back
    e = DUR - .42; kidarms("A", 98, e, .25); kidarms("B", 118, e + .05, .25); barm("L", 120, e, .25); barm("R", -120, e + .04, .25); allook((670, 1300), e); look(20, e, 10); tl(f'tl.fromTo("#wHook",{{opacity:0,scale:.3}},{{opacity:1,scale:.94,duration:.24,ease:"back.out(1.4)",immediateRender:false}},{f(DUR-.3)}); tl.set("#b-eyes",{{opacity:0}},{f(DUR-.12)}); tl.set("#b-happy",{{opacity:1}},{f(DUR-.12)});')
    t = 3.4
    while t < DUR - 1:
        for s, dd in (("#gwrap .pup", 0), (".mpup", 1.9), (".bpup", 1.3), ("#kidA .kpup", .7), ("#kidB .kpup", 2.4)):
            if t + dd < DUR - .6: tl(f'tl.to("{s}",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t+dd)});')
        t += 3.2
    def lipsync(levels, mouth, rest, origin, scales):
        Lv = list(levels)
        for i in range(1, len(Lv) - 1):
            if Lv[i] and not Lv[i-1] and not Lv[i+1]: Lv[i] = 0
        prev = 0
        for i, vv in enumerate(Lv):
            tt = round(max(0, i / lips["fps"] - .004), 4)
            if vv == prev: continue
            if vv == 0: tl(f'tl.set("{mouth}",{{opacity:0}},{tt});tl.set("{rest}",{{opacity:1}},{tt});')
            else: tl(f'tl.set("{mouth}",{{opacity:1,scaleY:{scales[vv]},svgOrigin:"{origin}"}},{tt});tl.set("{rest}",{{opacity:0}},{tt});')
            prev = vv
    lipsync(lips["golu"], "#g-mouth", "#g-rest", "-62 -314", [0, .5, .8, 1.1])
    lipsync(lips["bunny"], "#b-mouth", "#b-smile", "0 -204", [0, .55, .8, 1.05])

def sparkle(id_, x, y, sc=1.0):
    st = "".join(f'<path d="M0,-34 L8,-8 L34,0 L8,8 L0,34 L-8,8 L-34,0 L-8,-8Z" fill="#fff6b0" transform="translate({dx},{dy}) scale({s})"/>' for dx, dy, s in [(0, 0, 1), (-62, 30, .55), (58, 36, .5), (30, -50, .4), (-40, -44, .35)])
    return f'<g transform="translate({x:.0f},{y:.0f}) scale({sc})"><g id="{id_}" class="spk">{st}</g></g>'
def html():
    build()
    sunrays = "".join(f'<path d="M0,-100 L11,-128 L-11,-128Z" fill="#ffe08a" transform="rotate({a})"/>' for a in range(0, 360, 30))
    glow = lambda w, r: f'<g class="gl" id="gl{w}"><circle cx="{HOME[w][0]}" cy="{HOME[w][1]-(230 if w in "PC" else 190 if w=="B" else 110)}" r="{r}" fill="url(#gShowGlow)"/></g>'
    sh = lambda x, y, r, i="": f'<ellipse {i} cx="{x}" cy="{y+6}" rx="{r}" ry="{r*.17:.0f}" fill="#2a5a3a" opacity=".22"/>'
    r0 = lambda w: trs(rider(w, 0))
    mithu = f'<g id="rM" transform="{r0("M")}"><g id="hopM"><g filter="url(#f3d)"><g id="mbody">{MITHU}</g></g></g></g>'
    golu = f'<g id="rG" transform="{r0("G")}"><g id="rgolu"><g id="lean"><g id="gsq"><g id="gwrap" filter="url(#f3d)">{GOLU}</g></g></g></g></g>'
    pari = f'<g id="rP" transform="{r0("P")}"><g id="hopP">{ka}</g></g>'; chintu = f'<g id="rC" transform="{r0("C")}"><g id="hopC">{kb}</g></g>'
    bunny = f'<g id="rB" transform="{r0("B")}"><g id="hopB"><g id="rbunny"><g filter="url(#f3d)">{BUNNY}</g></g></g></g>'
    bx = ball(0)
    bal = f'<g id="ball" transform="translate({bx[0]:.1f},{bx[1]:.1f}) scale(1,1)"><g id="bballj"><g id="bglow" opacity="0"><circle r="76" fill="url(#gShowGlow)"/></g><g id="balls" transform="rotate(0)">{yarn()}</g></g></g>'
    leaves = "".join(f'<g transform="translate({(k*211+60)%1040},{640+(k*67)%120})"><g id="fl{k}" opacity="0">{leaf(LEAFC[k%5], .75)}</g></g>' for k in range(9))
    sw = f'translate({BAR[0]},{BAR[1]+ROPE})'
    svg = f'''<svg id="world" viewBox="0 0 1080 1920" width="1080" height="1920" xmlns="http://www.w3.org/2000/svg">
<defs>{defs}<filter id="fblurH" x="-10%" y="-30%" width="120%" height="160%"><feGaussianBlur stdDeviation="7"/></filter><filter id="fblurT" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="3.2"/></filter></defs>
<rect y="-100" width="1080" height="2120" fill="url(#gSkyP)"/>
<g transform="translate(960,470) scale(.62)"><circle r="270" fill="url(#gHalo)"/><g>{sunrays}</g><circle r="86" fill="url(#gSunG)"/>
  <ellipse cx="-24" cy="-8" rx="7" ry="11" fill="#9a4a10"/><ellipse cx="24" cy="-8" rx="7" ry="11" fill="#9a4a10"/>
  <path d="M-26,18 q26,22 52,0" stroke="#9a4a10" stroke-width="6" fill="none" stroke-linecap="round"/><ellipse cx="-40" cy="12" rx="12" ry="7" fill="#ff9a7a" opacity=".6"/><ellipse cx="40" cy="12" rx="12" ry="7" fill="#ff9a7a" opacity=".6"/></g>
<g id="cl0">{cloud("cl0i", 170, 800, .7)}</g><g id="cl1">{cloud("cl1i", 900, 760, .5)}</g>
{park()}
{leaves}
{swing_frame()}
{ROPES}<g id="sw" transform="{sw}">{PLANK}</g>
{glow("M", 190)}{mithu}
{sh(*HOME["P"][:2], 80)}{sh(*HOME["C"][:2], 80)}{stump()}
{glow("P", 190)}{glow("C", 190)}{glow("B", 190)}
{pari}{chintu}{bunny}
{sh(GX, GY, 150, 'id="shG"')}
{golu}
<g id="sw2" opacity="0" transform="{sw}">{PLANK}</g>
{sparkle("sp4", 540, 1120, 2.6)}
{bal}
{sparkle("sp2", TOPS["M"][0], TOPS["M"][1], 1.1)}{sparkle("sp3", TOPS["B"][0], TOPS["B"][1], 1.2)}{sparkle("sp0",0,-300)}{sparkle("sp1",0,-300)}
</svg>'''
    css = """
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-latin-800-normal.woff2) format("woff2");font-weight:800}
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-devanagari-800-normal.woff2) format("woff2");font-weight:800;unicode-range:U+0900-097F,U+1CD0-1CF9,U+200C-200D,U+20A8,U+20B9,U+25CC,U+A830-A839,U+A8E0-A8FF}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#c9e9fb}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Baloo2,sans-serif}
#cam,#punch,#world,#ovl{position:absolute;inset:0}
.word{position:absolute;left:24px;width:840px;top:384px;text-align:center;line-height:1.08;white-space:nowrap}
.word .card{display:inline-block;background:rgba(255,246,232,.92);border-radius:48px;padding:8px 34px 12px}
.word .hi{font-size:100px;font-weight:800;-webkit-text-stroke:14px #fff;paint-order:stroke fill;text-shadow:0 8px 0 rgba(20,20,60,.18)}
.word .hi.lat{font-size:86px;line-height:1.06}
.word .en{font-size:60px;font-weight:800;-webkit-text-stroke:12px #fff;paint-order:stroke fill;margin-top:4px;text-shadow:0 6px 0 rgba(20,20,60,.18)}
.kw{display:inline-block;margin:0 .05em}.kn{display:inline-block;color:#6b6480;font-size:.72em}
.badge{position:absolute;top:296px;left:60px;padding:10px 24px;border-radius:40px;background:rgba(255,255,255,.94);color:#1e64d0;font-size:34px;font-weight:800;box-shadow:0 6px 0 rgba(20,20,60,.2)}
#nums{position:absolute;top:388px;left:36px;width:830px;display:flex;justify-content:space-between}
.num{width:262px;background:rgba(255,246,232,.95);border-radius:40px;text-align:center;padding:0 4px 10px;box-shadow:0 6px 0 rgba(20,20,60,.18)}
.num .dg{font-size:108px;line-height:1.02;font-weight:800;-webkit-text-stroke:12px #fff;paint-order:stroke fill}
.num .nh{font-size:58px;line-height:1.05;font-weight:800;color:#43307a}.num .ne{font-size:40px;line-height:1.05;font-weight:800;color:#1565c0}
"""
    fit = """
function fitWords(){ document.querySelectorAll('.word .card > div').forEach(function(el){
  if(!el.dataset.fs) el.dataset.fs = parseFloat(getComputedStyle(el).fontSize);
  var fs = +el.dataset.fs; el.style.fontSize = fs + 'px'; el.style.display='inline-block';
  while (el.offsetWidth > 750 && fs > 40) { fs -= 2; el.style.fontSize = fs + 'px'; }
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
