"""Golu & Dost Ep 20 — गोलू सीखो #1: सर्दी के कपड़े | Winter Clothes
Outside GOLU'S HUT on a FROSTY WINTER MORNING (Ep16 hut, first time by day). Golu shivers; Oonie pops up behind the frosty
bush and tosses him knitted clothes one by one: टोपी Cap, स्वेटर Sweater, दस्ताने Mittens, मोज़े Socks. Mithu's 13th hat =
a SNOWFLAKE. Recap + lesson "ठंड में गरम कपड़े पहनो — Wear warm clothes!".
usage: python3 gen_episode.py <project dir>   (needs timing.json next to this file and <proj>/assets/lips.json)"""
import json, math, sys, os
PROJ = sys.argv[1]; BEAT = 0.5
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, "/home/claude/golu_pipeline")
import oonie as OO
T = json.load(open(f"{HERE}/timing.json")); DUR = T["DUR"]; D = T["D"]
CUE = dict((k, v) for k, v in T["CUES"])
lips = json.load(open(f"{PROJ}/assets/lips.json"))
END = lambda lid: CUE[lid] + D[lid]
def f(v): return f"{v:.3f}"

# ---- v2 cast from the series template (+ worry rig) + glossy Mithu + Oonie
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

# ---- NEW clothes rigs (Ep20), all drawn in Golu-local coords, hidden until they land
CAP = ('<g id="g-cap" opacity="0"><g id="g-capi">'
       '<path d="M-150,-488 C-164,-648 164,-648 150,-488 Z" fill="url(#gCap)"/>'
       '<path d="M-128,-548 Q0,-590 128,-548" stroke="#fff3f7" stroke-width="13" fill="none" stroke-linecap="round" opacity=".9"/>'
       '<path d="M-96,-588 Q0,-616 96,-588" stroke="#fff3f7" stroke-width="10" fill="none" stroke-linecap="round" opacity=".75"/>'
       '<ellipse cx="-62" cy="-585" rx="40" ry="16" fill="#fff" opacity=".28" transform="rotate(-14 -62 -585)"/>'
       '<rect x="-160" y="-512" width="320" height="46" rx="22" fill="url(#gCuff)"/>'
       + "".join(f'<path d="M{x},-506 v34" stroke="#e7d2b8" stroke-width="6" stroke-linecap="round"/>' for x in range(-136, 140, 24)) +
       '<circle cx="0" cy="-624" r="34" fill="url(#gPom)"/><circle cx="-10" cy="-636" r="10" fill="#fff" opacity=".6"/>'
       '</g></g>')
GOLU = GOLU.replace(BROWS, CAP + '<g id="g-brow">' + BROWS + '</g><g id="g-worry" opacity="0"><path d="M-106,-450 q30,-4 62,-30" stroke="#5a78cf" stroke-width="10" fill="none" stroke-linecap="round"/><path d="M44,-480 q32,26 62,30" stroke="#5a78cf" stroke-width="10" fill="none" stroke-linecap="round"/></g>')
SMILE = '<path id="g-smile" d="M-92,-296 q30,34 62,4" stroke="#7a2140" stroke-width="8" fill="#d23a5e" stroke-linecap="round"/>'
assert SMILE in GOLU
GOLU = GOLU.replace(SMILE, '<g id="g-rest">' + SMILE + '<path id="g-frown" d="M-90,-278 q30,-24 58,-2" stroke="#7a2140" stroke-width="8" fill="none" stroke-linecap="round" opacity="0"/></g>')

zig = "M-118,-150 " + " ".join(f"l22,{'-' if i % 2 == 0 else ''}20" for i in range(11))
SWEATER = ('<g id="g-sweat" opacity="0"><g id="g-sweati">'
           '<ellipse cx="0" cy="-160" rx="147" ry="126" fill="url(#gSwt)"/>'
           f'<path d="{zig}" stroke="#f4fff4" stroke-width="11" fill="none" stroke-linejoin="round" stroke-linecap="round"/>'
           '<path d="M-110,-112 Q0,-80 110,-112" stroke="#f4fff4" stroke-width="7" fill="none" stroke-linecap="round" opacity=".7" stroke-dasharray="2 18"/>'
           '<path d="M-126,-74 Q0,-18 126,-74" stroke="#2f8f4c" stroke-width="26" fill="none" stroke-linecap="round"/>'
           + "".join(f'<path d="M{x},{-46 - 28*(x/126)**2 - 10:.0f} v20" stroke="#4ab86a" stroke-width="5" stroke-linecap="round"/>' for x in range(-100, 104, 20)) +
           '<ellipse cx="-46" cy="-214" rx="64" ry="28" fill="#fff" opacity=".2"/>'
           '</g></g>')
SOCKS = '<g id="g-socks" opacity="0"><g id="g-socksi">' + "".join(
    f'<rect x="{x}" y="-76" width="96" height="82" rx="38" fill="url(#gSock)"/>'
    f'<rect x="{x+4}" y="-58" width="88" height="11" rx="5" fill="#fff4f4"/><rect x="{x+4}" y="-34" width="88" height="11" rx="5" fill="#fff4f4"/>'
    f'<rect x="{x}" y="-84" width="96" height="22" rx="10" fill="#fff4f4"/>'
    f'<ellipse cx="{x+30}" cy="-64" rx="16" ry="7" fill="#fff" opacity=".35"/>' for x in (-114, 18)) + '</g></g>'

def hand_mitten(side):
    """Golu's YELLOW mitten at the end of his arm (local arm coords; side -1 = left arm, +1 = right arm)."""
    hx, hy = 158 * side, -118
    th = -26 * side   # thumb on the inner side (towards the body)
    return (f'<ellipse cx="{hx + th:.0f}" cy="{hy - 14}" rx="13" ry="20" fill="url(#gMitY)" transform="rotate({-30*side} {hx + th:.0f} {hy - 14})"/>'
            f'<ellipse cx="{hx}" cy="{hy}" rx="31" ry="36" fill="url(#gMitY)"/>'
            f'<ellipse cx="{hx - 9*side}" cy="{hy - 14}" rx="10" ry="14" fill="#fff6c8" opacity=".55"/>'
            f'<ellipse cx="{hx - 8*side}" cy="{hy - 40}" rx="30" ry="13" fill="url(#gCuff)" transform="rotate({22*side} {hx - 8*side} {hy - 40})"/>')
ARML = '<g id="g-armL"><ellipse cx="-138" cy="-170" rx="38" ry="62" fill="url(#gLeg)" transform="rotate(22 -138 -170)"/></g>'
ARMR = '<g id="g-armR"><ellipse cx="138" cy="-170" rx="38" ry="62" fill="url(#gLeg)" transform="rotate(-22 138 -170)"/></g>'
assert ARML in GOLU and ARMR in GOLU
def arm(side, rot):
    s = "L" if side < 0 else "R"; cx = 138 * side
    return (f'<g id="g-arm{s}"><ellipse cx="{cx}" cy="-170" rx="38" ry="62" fill="url(#gLeg)" transform="rotate({rot} {cx} -170)"/>'
            f'<g class="sleeve" opacity="0"><ellipse cx="{cx}" cy="-176" rx="41" ry="58" fill="url(#gSwt)" transform="rotate({rot} {cx} -176)"/>'
            f'<ellipse cx="{cx - 14*side}" cy="-132" rx="34" ry="13" fill="#2f8f4c" transform="rotate({rot} {cx - 14*side} -132)"/></g>'
            f'<g class="gmit" opacity="0">{hand_mitten(side)}</g></g>')
GOLU = GOLU.replace(ARML, SWEATER + arm(-1, 22)).replace(ARMR, arm(1, -22))
TOES = '<ellipse cx="88" cy="-14" rx="11" ry="8"/></g>'
assert TOES in GOLU
GOLU = GOLU.replace(TOES, TOES + SOCKS)
# frost-breath puff at the trunk tip (inside #g-trunk so it follows the trunk)
TIP = '<ellipse cx="70" cy="-268" rx="9" ry="6" fill="#5470c4"/>'
assert TIP in GOLU
GOLU = GOLU.replace(TIP, TIP + '<g id="g-breath" opacity="0"><circle cx="112" cy="-284" r="22" fill="#ffffff" opacity=".85"/><circle cx="142" cy="-300" r="16" fill="#ffffff" opacity=".7"/><circle cx="164" cy="-318" r="10" fill="#ffffff" opacity=".55"/></g>')

MITHU = open(f"{HERE}/mithu_src.txt").read()
def flake(r=40, sw=9, col="#ffffff"):
    arms = "".join(f'<g transform="rotate({a})"><path d="M0,0 V{-r}" stroke="{col}" stroke-width="{sw}" stroke-linecap="round"/>'
                   f'<path d="M0,{-r*.55:.0f} l{-r*.28:.0f},{-r*.22:.0f} M0,{-r*.55:.0f} l{r*.28:.0f},{-r*.22:.0f}" stroke="{col}" stroke-width="{sw*.7:.1f}" stroke-linecap="round"/></g>' for a in range(0, 360, 60))
    return f'<g>{arms}<circle r="{r*.22:.0f}" fill="{col}"/></g>'
# Mithu's 13th hat: a glossy SNOWFLAKE (block, sand, leaf, sock, web puff, feather, pom-pom, carrot, star, mitten, petal, peacock feather, snowflake)
HAT = ('<g id="m-hat" opacity="0"><g transform="translate(20,-232) rotate(-14) scale(1.25)">'
       '<g opacity=".9">' + flake(46, 13, "#7fb8ff") + '</g>' + flake(44, 8, "#ffffff") + '</g></g>')
MITHU = MITHU.replace('<g id="m-beak">', HAT + '<g id="m-beak">', 1)
assert MITHU.count('id="m-hat"') == 1
F3D = tsrc[tsrc.index('<filter id="f3d"'):tsrc.index('</filter>') + len('</filter>')]

def lg(id_, stops, x2=0, y2=1):
    return f'<linearGradient id="{id_}" x1="0" y1="0" x2="{x2}" y2="{y2}">' + "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops) + '</linearGradient>'
defs = ns["defs"] + F3D + OO.DEFS + "".join([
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
    rg("gBush", [(0, "#c4dca4"), (.55, "#6f9e68"), (1, "#3f6a4c")], "40%", "30%", "75%"),
    rg("gBush2", [(0, "#b6d29c"), (.6, "#5e9060"), (1, "#36603f")], "40%", "30%", "75%"),
    rg("gSunG", [(0, "#fffdf0"), (.55, "#fff0b8"), (1, "#ffd77a")], "40%", "38%", "65%"),
    rg("gHalo", [(0, "#fff3cc"), (.45, "#fff3cc88"), (1, "#fff3cc00")], "50%", "50%", "50%"),
    rg("gHillW1", [(0, "#c9cfe8"), (1, "#a7b4d8")], "40%", "20%", "80%"),
    rg("gHillW2", [(0, "#d6d4ea"), (1, "#b3b6d8")], "60%", "20%", "80%"),
    rg("gWin", [(0, "#fff4cf"), (.6, "#ffd98a"), (1, "#ffbf5a")], "50%", "45%", "70%"),
    lg("gSkyW", [(0, "#a9cdee"), (.6, "#dbe9f8"), (1, "#f3f7ff")]),
    lg("gHaze", [(0, "#ffffff00"), (.5, "#ffffffcc"), (1, "#ffffff00")]),
    lg("gGround", [(0, "#cfe0b4"), (1, "#a3bd8e")]),
    lg("gWall", [(0, "#f9e3bd"), (1, "#e0b985")]),
    lg("gRoof", [(0, "#e2735a"), (1, "#a8443a")]),
])

# ---- layout (screen/world coords)
GX, GY, GS = 470, 1668, .8          # Golu centre-left, in front of the hut
BX, BY = 805, 1400                  # frosty bush (Oonie behind it)
LH, LUP = 1770, 1092                # Oonie head y hidden / up
MI = (190, 1062); MS = .7          # Mithu on the hut roof peak
def W(lx, ly): return GX + GS * lx, GY + GS * ly    # Golu-local -> world
TGT = {1: W(0, -560), 2: W(0, -170), 3: W(0, -130), 4: W(0, -40)}
SRC = (BX - 40, LUP + 40)
HAT_W = (MI[0] + 20 * MS, MI[1] - 232 * MS)

WORDS = [  # id, hindi, english, hi colour, en colour
    ("wBrr", "ब्ररर! ठंडी!", "Brrr! So cold!", "#1565c0", "#6a1fc2"),
    ("wHere", "ये लो!", "Here you go!", "#6a1fc2", "#d81b60"),
    ("wCap", "टोपी", "Cap", "#d81b60", "#1565c0"),
    ("wHat", "मेरी टोपी!", "My cap!", "#2e7d32", "#d81b60"),
    ("wSwt", "स्वेटर", "Sweater", "#2e7d32", "#1565c0"),
    ("wMit", "दस्ताने", "Mittens", "#e08a00", "#1565c0"),
    ("wSock", "मोज़े", "Socks", "#c62828", "#1565c0"),
    ("wWarm", "अब गरम!", "Warm now!", "#e65100", "#d81b60"),
    ("wThanks", "धन्यवाद!", "Thank you!", "#d81b60", "#2e7d32"),
    ("wWear", "ठंड में गरम कपड़े पहनो", "Wear warm clothes!", "#1565c0", "#e65100"),
    ("wAll", "टोपी, स्वेटर, दस्ताने, मोज़े", "Cap, sweater, mittens, socks!", "#d81b60", "#1565c0"),
    ("wBye", "कल फिर मिलेंगे!", "See you tomorrow!", "#d81b60", "#1565c0"),
]

def overlays():
    w = ""
    for i, hi, en, hc, ec in WORDS:
        w += f'<div class="word" id="{i}"><div class="hi" style="color:{hc}">{hi}</div><div class="en" style="color:{ec}">{en}</div></div>'
    return w + '<div class="badge">गोलू सीखो #1 · Learn with Golu</div>'

J = []
def tl(s): J.append(s)
def word_in(i, t, punch=True):
    tl(f'tl.fromTo("#{i}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.32,ease:"back.out(2.6)",immediateRender:false}},{f(t)});')
    if punch: tl(f'tl.fromTo("#punch",{{scale:1}},{{scale:1.035,duration:.14,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def word_out(i, t): tl(f'tl.to("#{i}",{{opacity:0,scale:.6,duration:.18,ease:"power2.in"}},{f(t)});')
def card(i, t0, t1, punch=True): word_in(i, t0, punch); word_out(i, t1 - .18)
def en_pulse(i, t, dur):
    tl(f'tl.to("#{i} .en",{{scale:1.18,duration:.15,yoyo:true,repeat:1}},{f(t + .05)}); tl.to("#{i} .en",{{scale:1.18,duration:.15,yoyo:true,repeat:1}},{f(t + dur*.5)});')
def happy(t0, t1):
    tl(f'tl.set("#g-eyes",{{opacity:0}},{f(t0)}); tl.set("#g-happy",{{opacity:1}},{f(t0)}); tl.set("#g-eyes",{{opacity:1}},{f(t1)}); tl.set("#g-happy",{{opacity:0}},{f(t1)});')
def worry(t0, t1):
    tl(f'tl.set("#g-brow",{{opacity:0}},{f(t0)}); tl.set("#g-worry",{{opacity:1}},{f(t0)}); tl.set("#g-smile",{{opacity:0}},{f(t0)}); tl.set("#g-frown",{{opacity:1}},{f(t0)});')
    tl(f'tl.set("#g-brow",{{opacity:1}},{f(t1)}); tl.set("#g-worry",{{opacity:0}},{f(t1)}); tl.set("#g-smile",{{opacity:1}},{f(t1)}); tl.set("#g-frown",{{opacity:0}},{f(t1)});')
def l_happy(t0, t1):
    tl(f'tl.set("#l-eyes",{{opacity:0}},{f(t0)}); tl.set("#l-happy",{{opacity:1}},{f(t0)}); tl.set("#l-eyes",{{opacity:1}},{f(t1)}); tl.set("#l-happy",{{opacity:0}},{f(t1)});')
def look(x, t, y=0): tl(f'tl.to("#gwrap .pup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def l_look(x, t, y=0): tl(f'tl.to(".lpup",{{x:{x},y:{y},duration:.2,ease:"power2.out"}},{f(t)});')
def trunk(rot, t, d=.25, ease="back.out(2)"): tl(f'tl.to("#g-trunk",{{rotation:{rot},svgOrigin:"0 -352",duration:{d},ease:"{ease}"}},{f(t)});')
def g_hop(t, h=50): tl(f'tl.fromTo("#rgolu",{{y:0}},{{y:{-h},duration:.22,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def squash(t, sy=.88, sx=1.08):
    tl(f'tl.fromTo("#lean",{{scaleY:1,scaleX:1}},{{scaleY:{sy},scaleX:{sx},svgOrigin:"0 0",duration:.1,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def golu_arm(side, rot, t, hold, d=.22):
    o = "-138 -170" if side == "L" else "138 -170"
    tl(f'tl.to("#g-arm{side}",{{rotation:{rot},svgOrigin:"{o}",duration:{d},ease:"back.out(2)"}},{f(t)}); tl.to("#g-arm{side}",{{rotation:0,svgOrigin:"{o}",duration:.3,ease:"power2.inOut"}},{f(t+hold)});')
def shiver(t, dur, a=4, arms=True):
    n = max(2, int(dur / .05))
    tl(f'tl.fromTo("#shiv",{{x:{-a}}},{{x:{a},duration:.05,yoyo:true,repeat:{n-1},ease:"none",immediateRender:false}},{f(t)}); tl.set("#shiv",{{x:0}},{f(t+n*.05)});')
    if arms:
        tl(f'tl.to("#g-armL",{{rotation:-26,svgOrigin:"-138 -170",duration:.2}},{f(t)}); tl.to("#g-armR",{{rotation:24,svgOrigin:"138 -170",duration:.24}},{f(t+.05)});')
        tl(f'tl.to("#g-armL",{{rotation:0,svgOrigin:"-138 -170",duration:.25}},{f(t+dur)}); tl.to("#g-armR",{{rotation:0,svgOrigin:"138 -170",duration:.28}},{f(t+dur+.04)});')
def breath(t):
    tl(f'tl.fromTo("#g-breath",{{opacity:0,x:-20,y:10}},{{opacity:1,x:0,y:0,duration:.25,ease:"power2.out",immediateRender:false}},{f(t)}); tl.to("#g-breath",{{opacity:0,x:30,y:-30,duration:.5,ease:"power1.in"}},{f(t+.3)});')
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
def bush_shake(t, n=6, a=4):
    tl(f'tl.fromTo("#bush",{{rotation:0}},{{rotation:{a},svgOrigin:"{BX} {BY+200}",duration:.06,yoyo:true,repeat:{n-1},ease:"sine.inOut",immediateRender:false}},{f(t)});')
    tl(f'tl.set("#bush",{{rotation:0,svgOrigin:"{BX} {BY+200}"}},{f(t + n*.06 + .01)});')
def cam(t, s, ox, oy, d=.6, ease="power2.inOut"):
    tl(f'tl.to("#cam",{{scale:{s},x:{ox*(1-s):.1f},y:{oy*(1-s):.1f},duration:{d},ease:"{ease}"}},{f(t)});')
def fly(k, t, x0, y0, x1, y1, d=.55, arc=-220, spin=360):
    """flying item k: #fk = position, #fkr = rotation only (transformOrigin 50% 50%)"""
    mx, my = (x0 + x1) / 2, min(y0, y1) + arc
    tl(f'tl.set("#f{k}",{{opacity:1}},{f(t)});')
    tl(f'tl.fromTo("#f{k}",{{x:{x0:.1f},y:{y0:.1f},scale:.5}},{{x:{mx:.1f},y:{my:.1f},scale:1,duration:{d/2},ease:"power1.out",immediateRender:false}},{f(t)});')
    tl(f'tl.to("#f{k}",{{x:{x1:.1f},y:{y1:.1f},duration:{d/2},ease:"power1.in"}},{f(t+d/2)});')
    tl(f'tl.fromTo("#f{k}r",{{rotation:0}},{{rotation:{spin},transformOrigin:"50% 50%",duration:{d},ease:"power1.inOut",immediateRender:false}},{f(t)});')
    tl(f'tl.set("#f{k}",{{opacity:0}},{f(t+d)});')
def poof(k, t):
    tl(f'tl.fromTo("#sp{k}",{{opacity:0,scale:.3}},{{opacity:1,scale:1.2,transformOrigin:"50% 50%",duration:.22,ease:"back.out(2)",immediateRender:false}},{f(t)}); tl.to("#sp{k}",{{opacity:0,duration:.3}},{f(t+.32)});')
def wear(sel, t, dy=-36):
    tl(f'tl.set("{sel}",{{opacity:1}},{f(t)}); tl.fromTo("{sel} > g",{{y:{dy}}},{{y:0,duration:.3,ease:"bounce.out",immediateRender:false}},{f(t)});')

def build():
    tl('tl.set(".word",{opacity:0,scale:.3},0); tl.set("#g-trunk",{svgOrigin:"0 -352"},0); tl.set("#g-ear",{svgOrigin:"-90 -380"},0); tl.set("#g-ear2",{svgOrigin:"90 -380"},0);')
    tl(f'tl.set("#cam",{{scale:1.08,x:{520*-0.08:.1f},y:{1460*-0.08:.1f}}},0); tl.set("#aL",{{y:0}},0);')
    nb = int(DUR / BEAT)
    # idle life (finite repeats so the timeline stays seekable)
    tl(f'tl.to("#g-body",{{scaleY:.96,scaleX:1.02,svgOrigin:"0 0",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#g-head",{{y:8,rotation:2,svgOrigin:"0 -240",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.1);')
    tl(f'tl.to("#g-ear",{{rotation:-7,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.16);')
    tl(f'tl.to("#g-ear2",{{rotation:6,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.3);')
    tl(f'tl.to("#mbob",{{y:-10,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.2);')
    tl(f'tl.to("#l-head",{{rotation:2,svgOrigin:"0 120",duration:{BEAT*2},yoyo:true,repeat:{nb//2-1},ease:"sine.inOut"}},0.35);')
    for i, d in enumerate([60, -50, 40]): tl(f'tl.fromTo("#cl{i}",{{x:0}},{{x:{d},duration:{DUR},ease:"none"}},0);')
    tl(f'tl.fromTo("#snow",{{y:0,x:0}},{{y:420,x:-60,duration:{DUR},ease:"none"}},0);')
    tl(f'tl.fromTo("#sunglow",{{opacity:.75}},{{opacity:1,duration:{DUR},ease:"none"}},0);')
    tl('tl.set("#gwrap .pup",{x:8,y:-8},0);')    # frame 1 == last frame eye-line
    # ---------- HOOK: Golu hops out, squash-lands, shivers, frost breath
    tl('tl.fromTo("#rgolu",{y:-70},{y:0,duration:.22,ease:"power2.in",immediateRender:false},0);')
    squash(0.22, .84, 1.1)
    worry(0.0, T["land1"] + .1)
    tl('tl.set("#wBrr",{opacity:1,scale:1},0); tl.fromTo("#wBrr",{scale:.86},{scale:1,duration:.3,ease:"back.out(2.6)",immediateRender:false},0);'); word_out("wBrr", CUE["n1"] - .12)
    tl('tl.fromTo("#punch",{scale:1.06},{scale:1,duration:.5,ease:"power2.out",immediateRender:false},0);')
    shiver(0.4, END("h1") - .2, 6)
    tl(f'tl.fromTo("#mshiv",{{x:-3}},{{x:3,duration:.05,yoyo:true,repeat:{int((T["m2"]-.3)/.05)},ease:"none",immediateRender:false}},0.3);')
    breath(0.55); breath(END("h1") - .3)
    look(8, 0.6, 6)
    # ---------- Oonie pops up behind the frosty bush
    tl(f'tl.fromTo("#aL",{{y:0}},{{y:{LUP-LH},duration:.38,ease:"back.out(1.8)",immediateRender:false}},{f(T["oon_up"])});')
    bush_shake(T["oon_up"], 6, 3); ears(T["oon_up"] + .3, 2)
    card("wHere", CUE["n1"] + .1, T["land1"] + .1)
    look(16, T["oon_up"] + .1, -6); l_look(-12, T["oon_up"] + .3, 4)
    l_happy(CUE["n1"] + D["n1"] * .5, T["toss1"] + .1)
    # ---------- items: Oonie tosses (nod), item arcs onto Golu, poof, Golu names it, Mithu x2, kids chorus
    items = [(1, "#g-cap", "c1", "m1", "k1", "wCap", 4), (2, "#g-sweat, #gwrap .sleeve", "c2", "m3", "k2", "wSwt", 3),
             (3, "#gwrap .gmit", "c3", "m4", "k3", "wMit", 2), (4, "#g-socks", "c4", "m5", "k4", "wSock", 0)]
    for k, sel, c, m, kk, w, amp in items:
        t0, t1 = T[f"toss{k}"], T[f"land{k}"]
        l_nod(t0 - .15, 1); tl(f'tl.fromTo("#l-shake",{{rotation:0}},{{rotation:-8,svgOrigin:"0 200",duration:.12,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t0-.1)});')
        tx, ty = TGT[k]
        fly(k, t0, SRC[0], SRC[1], tx, ty, .55, -260 if k == 1 else -200, 360 if k != 2 else 0)
        look(14, t0, -14); look(0, t1 - .1, 4 if k > 1 else -16)
        poof(k, t1)
        if k == 2:
            tl(f'tl.set("#g-sweat",{{opacity:1}},{f(t1)}); tl.set("#gwrap .sleeve",{{opacity:1}},{f(t1)}); tl.fromTo("#g-sweati",{{y:-30}},{{y:0,duration:.3,ease:"bounce.out",immediateRender:false}},{f(t1)});')
        elif k == 3:
            tl(f'tl.set("#gwrap .gmit",{{opacity:1}},{f(t1)});')
            golu_arm("L", 120, t1 + .05, .7); golu_arm("R", -120, t1 + .12, .7)    # clap-up with mittens
        else:
            wear(sel, t1, -40 if k == 1 else -24)
        squash(t1, .92, 1.05)
        if k == 4: g_hop(t1 + .25, 60)
        tl(f'tl.fromTo("#punch",{{scale:1}},{{scale:1.04,duration:.14,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t1)});')
        happy(CUE[c], END(c) + .25)
        card(w, CUE[c] - .05, END(kk) + .1, punch=False)
        mithu_talk(CUE[m], D[m]); m_wing(CUE[m], 3); en_pulse(w, CUE[m], D[m])
        tl(f'tl.fromTo("#{w} .hi",{{scale:1}},{{scale:1.12,duration:.16,yoyo:true,repeat:1,immediateRender:false}},{f(CUE[kk]+.05)});')
        l_happy(CUE[kk], END(kk))
        if amp: shiver(END(kk) - .4 if k == 1 else CUE[kk] + .2, .8, amp, arms=(k != 3)); breath(END(kk) - .2)
        trunk(18, CUE[c] + .05, .2); trunk(0, END(c) + .1)
        if k == 1:
            # snowflake drifts down onto Mithu: hat #13
            fx0, fy0 = HAT_W[0] + 140, HAT_W[1] - 420
            tl(f'tl.set("#f5",{{opacity:1}},{f(T["flake"])});')
            tl(f'tl.fromTo("#f5",{{x:{fx0},y:{fy0}}},{{x:{HAT_W[0]:.0f},y:{HAT_W[1]:.0f},duration:{T["flake_land"]-T["flake"]:.2f},ease:"sine.inOut",immediateRender:false}},{f(T["flake"])});')
            tl(f'tl.fromTo("#f5r",{{rotation:0}},{{rotation:200,transformOrigin:"50% 50%",duration:{T["flake_land"]-T["flake"]:.2f},ease:"none",immediateRender:false}},{f(T["flake"])});')
            tl(f'tl.set("#f5",{{opacity:0}},{f(T["flake_land"])}); tl.set("#m-hat",{{opacity:1}},{f(T["flake_land"])});')
            tl(f'tl.fromTo("#m-hat",{{y:-30}},{{y:0,duration:.25,ease:"bounce.out",immediateRender:false}},{f(T["flake_land"])});')
            tl(f'tl.to("#cam",{{scale:1.45,x:0,y:-450,duration:.6,ease:"power2.inOut"}},{f(T["flake"]+.2)});')
            mithu_talk(CUE["m2"], D["m2"]); m_wing(CUE["m2"], 4)
            card("wHat", CUE["m2"], END("m2") + .05, punch=False)
            look(-16, T["flake"] + .3, -18); l_look(-18, T["flake"] + .3, -10)
            cam(END("m2") - .15, 1.08, 520, 1460, .55)
            l_happy(CUE["m2"] + .3, END("m2"))
    # ---------- warm! (no more shiver) + thank you
    happy(T["warm"], END("w1") + .2)
    card("wWarm", CUE["w1"], END("w1") + .12)
    for j in range(3): tl(f'tl.fromTo("#lean",{{rotation:0}},{{rotation:{6 if j % 2 == 0 else -6},svgOrigin:"0 0",duration:.18,yoyo:true,repeat:1,ease:"sine.inOut",immediateRender:false}},{f(T["warm"] + j*.38)});')
    golu_arm("L", 110, T["warm"] + .1, .8); golu_arm("R", -104, T["warm"] + .18, .8)
    card("wThanks", CUE["w2"], END("w2") + .15)
    trunk(34, CUE["w2"] + .1, .25); trunk(0, END("w2")); tl(f'tl.to("#lean",{{rotation:5,svgOrigin:"0 0",duration:.3,ease:"power2.out"}},{f(CUE["w2"])}); tl.to("#lean",{{rotation:0,svgOrigin:"0 0",duration:.35}},{f(END("w2")+.1)});')
    look(16, CUE["w2"], -8); l_look(-14, CUE["w2"], 4)
    l_happy(CUE["w2"] + .3, END("w2") + .4); ears(CUE["w2"] + .4, 2); l_nod(CUE["w2"] + .4, 2)
    # ---------- lesson to the viewer
    cam(CUE["l1"] - .1, 1.2, 470, 1330, .6)
    look(0, CUE["l1"], 8); l_look(0, CUE["l1"], 6)
    card("wWear", CUE["l1"], END("l2") + .1)
    tl(f'tl.fromTo("#g-head",{{y:0}},{{y:12,duration:.18,yoyo:true,repeat:3,ease:"sine.inOut",immediateRender:false}},{f(CUE["l1"]+.3)});')
    en_pulse("wWear", CUE["l2"], D["l2"])
    # ---------- recap
    cam(CUE["r1a"] - .3, 1.08, 520, 1460, .5)
    card("wAll", CUE["r1a"], END("r2") + .1)
    # each item flashes on its word (r1a: cap, sweater; r1b: mittens, socks), recap again on the kids' English
    for lid, ks in (("r1a", (1, 2)), ("r1b", (3, 4)), ("r2", (1, 2, 3, 4))):
        for j, k in enumerate(ks):
            t = CUE[lid] + D[lid] * (j / len(ks)) + .05
            poof(k, t)
            if k == 1: tl(f'tl.fromTo("#g-capi",{{y:0}},{{y:-18,duration:.12,yoyo:true,repeat:1,immediateRender:false}},{f(t)});')
            if k == 4: tl(f'tl.fromTo("#g-socksi",{{y:0}},{{y:-10,duration:.12,yoyo:true,repeat:1,immediateRender:false}},{f(t)});')
    happy(CUE["r2"], END("r2") + .1)
    for j in range(4): tl(f'tl.fromTo("#rgolu",{{y:0}},{{y:-26,duration:.16,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(CUE["r2"] + j*D["r2"]/4)});')
    # ---------- bye + loop
    card("wBye", CUE["g1"], DUR - .5, punch=False)
    tl(f'tl.to("#g-trunk",{{rotation:-26,svgOrigin:"0 -352",duration:.2,yoyo:true,repeat:5,ease:"sine.inOut"}},{f(CUE["g1"])});')
    l_happy(CUE["g2"], DUR - .4); ears(CUE["g2"], 2)
    tl(f'tl.to("#aL",{{y:0,duration:.35,ease:"power2.in"}},{f(DUR-.7)});')
    breath(DUR - .7)
    tl(f'tl.set("#gwrap .pup",{{x:8,y:-8}},{f(DUR-.35)}); tl.set("#g-trunk",{{rotation:0}},{f(DUR-.35)});')
    tl(f'tl.to("#punch",{{scale:1.06,duration:.45,ease:"power2.in"}},{f(DUR-.5)});')
    # blinks (offset Golu / Oonie)
    t = 1.9
    while t < DUR - 1:
        tl(f'tl.to("#gwrap .pup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t)});')
        tl(f'tl.to(".lpup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t+1.3)});')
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
    lipsync(lips["golu"], "#g-mouth", "#g-rest", "-62 -314", [0, .5, .8, 1.1])
    lipsync(lips["nar"], "#l-mouth", "#l-smile", "0 82", [0, .55, .85, 1.1])

def bush():
    clumps = [(-150, 40, 110), (150, 40, 110), (-80, -60, 120), (80, -60, 120), (0, -110, 110), (0, 40, 150), (-190, 120, 80), (190, 120, 80)]
    s = "".join(f'<circle cx="{BX+x}" cy="{BY+y}" r="{r}" fill="url(#{"gBush" if i % 2 else "gBush2"})"/>' for i, (x, y, r) in enumerate(clumps))
    s += "".join(f'<ellipse cx="{BX+x}" cy="{BY+y}" rx="28" ry="10" fill="#fffaf0" opacity=".6" transform="rotate(-20 {BX+x} {BY+y})"/>' for x, y in [(-110, -110), (40, -175), (120, -95), (-180, 0), (-40, -20), (90, 60)])
    return f'<g id="bush" filter="url(#f3d)">{s}</g>'

def hut():
    # Ep16 hut by DAY: cream walls, red-tile roof with frost, softly lit window, nameplate; no lantern glow
    return ('<g id="hut">'
            '<ellipse cx="170" cy="1478" rx="230" ry="24" fill="#3a4a6a" opacity=".22"/>'
            '<rect x="-10" y="1230" width="330" height="245" rx="18" fill="url(#gWall)"/>'
            '<path d="M-60,1250 L165,1060 L390,1250 Q380,1272 360,1268 L165,1104 L-30,1268 Q-52,1272 -60,1250Z" fill="url(#gRoof)"/>'
            '<path d="M-30,1262 L165,1100 L360,1262 L330,1262 L165,1128 L0,1262Z" fill="#c7563f"/>'
            '<path d="M-56,1246 L165,1058 L386,1246" stroke="#ffffff" stroke-width="16" fill="none" stroke-linecap="round" stroke-linejoin="round" opacity=".9"/>'
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="9" ry="14" fill="#ffffff" opacity=".85"/>' for x, y in [(-20, 1236), (60, 1170), (270, 1170), (350, 1236)]) +
            '<rect x="28" y="1290" width="118" height="100" rx="14" fill="#8a5a30"/>'
            '<rect x="38" y="1300" width="98" height="80" rx="10" fill="url(#gWin)"/>'
            '<path d="M87,1300 V1380 M38,1340 H136" stroke="#8a5a30" stroke-width="8"/>'
            '<path d="M44,1310 l24,0 l-24,24z" fill="#ffffff" opacity=".7"/>'
            '<rect x="188" y="1300" width="96" height="175" rx="40" fill="#9a6a3a"/><circle cx="268" cy="1392" r="7" fill="#ffd24a"/>'
            '<g transform="translate(160,1238)"><rect x="-108" y="-26" width="216" height="52" rx="12" fill="#c98a4e"/><rect x="-102" y="-20" width="204" height="40" rx="9" fill="#e2a868"/>'
            '<text x="0" y="12" text-anchor="middle" font-family="Baloo2" font-weight="800" font-size="30" fill="#5a3210">गोलू और दोस्त</text></g>'
            '<rect x="170" y="1470" width="140" height="18" rx="8" fill="#b98a58"/>'
            '</g>')

def items():
    """flying copies of the clothes (world coords via #fk x/y; #fkr spins)"""
    cap = ('<path d="M-70,10 C-76,-70 76,-70 70,10 Z" fill="url(#gCap)"/><path d="M-58,-26 Q0,-46 58,-26" stroke="#fff3f7" stroke-width="8" fill="none" stroke-linecap="round"/>'
           '<rect x="-76" y="-4" width="152" height="26" rx="12" fill="url(#gCuff)"/><circle cx="0" cy="-62" r="18" fill="url(#gPom)"/>')
    swt = ('<ellipse cx="-62" cy="-6" rx="26" ry="52" fill="url(#gSwt)" transform="rotate(40 -62 -6)"/><ellipse cx="62" cy="-6" rx="26" ry="52" fill="url(#gSwt)" transform="rotate(-40 62 -6)"/>'
           '<rect x="-62" y="-60" width="124" height="120" rx="40" fill="url(#gSwt)"/><path d="M-50,-4 l17,-14 l17,14 l17,-14 l17,14 l17,-14 l17,14" stroke="#f4fff4" stroke-width="7" fill="none" stroke-linejoin="round"/>'
           '<path d="M-30,-60 q30,22 60,0" stroke="#ff7a3c" stroke-width="0" fill="none"/><rect x="-60" y="40" width="120" height="20" rx="9" fill="#2f8f4c"/>')
    mit = "".join(f'<g transform="translate({dx},0)"><ellipse cx="{-20*s}" cy="-14" rx="11" ry="17" fill="url(#gMitY)" transform="rotate({-30*s} {-20*s} -14)"/><ellipse cx="0" cy="0" rx="27" ry="34" fill="url(#gMitY)"/><rect x="-26" y="22" width="52" height="20" rx="9" fill="url(#gCuff)"/></g>' for dx, s in ((-34, 1), (34, -1)))
    sock = "".join(f'<g transform="translate({dx},0)"><path d="M-16,-48 h32 v52 q0,18 22,18 q14,0 14,14 q0,14 -18,14 h-34 q-16,0 -16,-18z" fill="url(#gSock)"/><rect x="-16" y="-48" width="32" height="12" rx="5" fill="#fff4f4"/><rect x="-16" y="-24" width="32" height="8" rx="4" fill="#fff4f4"/><rect x="-16" y="-6" width="32" height="8" rx="4" fill="#fff4f4"/></g>' for dx in (-34, 30))
    out = ""
    for k, g in ((1, cap), (2, swt), (3, mit), (4, sock)):
        out += f'<g id="f{k}" opacity="0"><g id="f{k}r" filter="url(#f3d)">{g}</g></g>'
    out += f'<g id="f5" opacity="0"><g id="f5r"><g transform="scale({MS*1.25:.2f})"><g opacity=".9">{flake(46, 13, "#7fb8ff")}</g>{flake(44, 8, "#ffffff")}</g></g></g>'
    return out

def sparkle(id_, x, y, sc=1.0):
    st = "".join(f'<path d="M0,-34 L8,-8 L34,0 L8,8 L0,34 L-8,8 L-34,0 L-8,-8Z" fill="#fff6b0" transform="translate({dx},{dy}) scale({s})"/>' for dx, dy, s in [(0, 0, 1), (-62, 30, .55), (58, 36, .5), (30, -50, .4), (-40, -44, .35)])
    return f'<g transform="translate({x:.0f},{y:.0f}) scale({sc})"><g id="{id_}" opacity="0">{st}</g></g>'

def html():
    build()
    sunrays = "".join(f'<path d="M0,-96 L11,-122 L-11,-122Z" fill="#fff0b8" transform="rotate({a})"/>' for a in range(0, 360, 30))
    frost = "".join(f'<ellipse cx="{(i*137)%1080}" cy="{1500 + (i*53)%420}" rx="{6+(i%3)*3}" ry="3" fill="#ffffff" opacity=".8"/>' for i in range(70))
    snow = "".join(f'<circle cx="{(i*173+40)%1080}" cy="{(i*311)%2300 - 500}" r="{3+(i%4)*1.6:.1f}" fill="#ffffff" opacity="{.55+(i%3)*.15:.2f}"/>' for i in range(70))
    oonie = f'<g transform="translate({BX},{LH})"><g id="aL"><g filter="url(#f3d)">{OO.oonie()}</g></g></g>'
    mithu = f'<g filter="url(#f3d)"><g transform="translate({MI[0]},{MI[1]}) scale({MS})"><g id="mshiv"><g id="mbob">{MITHU}</g></g></g></g>'
    spk = "".join(sparkle(f"sp{k}", x, y, .9) for k, (x, y) in TGT.items())
    svg = f'''<svg id="world" viewBox="0 0 1080 1920" width="1080" height="1920" xmlns="http://www.w3.org/2000/svg">
<defs>{defs}<clipPath id="clipAn"><rect x="0" y="0" width="1080" height="1548"/></clipPath><filter id="fblurH" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="6"/></filter></defs>
<rect y="-200" width="1080" height="2320" fill="url(#gSkyW)"/>
<g transform="translate(985,428) scale(.82)"><circle id="sunglow" r="260" fill="url(#gHalo)"/><g>{sunrays}</g><circle r="84" fill="url(#gSunG)"/>
  <ellipse cx="-24" cy="-8" rx="7" ry="11" fill="#9a5a10"/><ellipse cx="24" cy="-8" rx="7" ry="11" fill="#9a5a10"/>
  <path d="M-26,18 q26,22 52,0" stroke="#9a5a10" stroke-width="6" fill="none" stroke-linecap="round"/></g>
{cloud("cl0", 120, 720, .8)}{cloud("cl1", 760, 860, .62)}{cloud("cl2", 420, 900, .5)}
<g filter="url(#fblurH)"><ellipse cx="200" cy="1380" rx="720" ry="230" fill="url(#gHillW1)"/><ellipse cx="960" cy="1400" rx="680" ry="250" fill="url(#gHillW2)"/></g>
<rect x="0" y="1150" width="1080" height="260" fill="url(#gHaze)" opacity=".6"/>
<rect x="0" y="1420" width="1080" height="560" fill="url(#gGround)"/>
{frost}
{hut()}
<ellipse cx="{BX}" cy="1612" rx="260" ry="26" fill="#3a4a6a" opacity=".24"/>
<g clip-path="url(#clipAn)">{oonie}</g>
{bush()}
{mithu}
<ellipse cx="{GX}" cy="{GY+8}" rx="150" ry="22" fill="#3a4a6a" opacity=".24"/>
<g id="pgolu" transform="translate({GX},{GY}) scale({GS})"><g id="rgolu"><g id="lean"><g id="shiv"><g id="gwrap" filter="url(#f3d)">{GOLU}</g></g></g></g></g>
{items()}
{spk}
<g id="snow">{snow}</g>
</svg>'''
    css = """
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-latin-800-normal.woff2) format("woff2");font-weight:800}
@font-face{font-family:Baloo2;src:url(assets/fonts/baloo-2-devanagari-800-normal.woff2) format("woff2");font-weight:800;unicode-range:U+0900-097F,U+1CD0-1CF9,U+200C-200D,U+20A8,U+20B9,U+25CC,U+A830-A839,U+A8E0-A8FF}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#dbe9f8}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Baloo2,sans-serif}
#cam{position:absolute;inset:0;transform-origin:0 0}
#punch{position:absolute;inset:0;transform-origin:50% 62%}
#world{position:absolute;inset:0}
#ovl{position:absolute;inset:0}
.word{position:absolute;left:60px;width:860px;top:420px;text-align:center;line-height:1.08;white-space:nowrap}
.word .hi{font-size:124px;font-weight:800;-webkit-text-stroke:16px #fff;paint-order:stroke fill;text-shadow:0 10px 0 rgba(20,20,60,.22)}
.word .en{font-size:80px;font-weight:800;-webkit-text-stroke:14px #fff;paint-order:stroke fill;margin-top:4px;text-shadow:0 8px 0 rgba(20,20,60,.22)}
.word{opacity:0}
.badge{position:absolute;top:300px;left:60px;padding:12px 26px;border-radius:40px;background:rgba(255,255,255,.94);color:#2e7d32;font-size:38px;font-weight:800;box-shadow:0 6px 0 rgba(20,20,60,.2)}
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
print("ok", len(J), "DUR", DUR, "TGT", TGT)
