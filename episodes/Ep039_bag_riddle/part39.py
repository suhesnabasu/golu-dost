# ---- layout (scene coords; world zoom 1.1)
GX, GY, GS = 374, 1846, .76
OX, OY, OS = 140, 1850, .42
BUN = (852, 1804); BS = .56
MI = (250, 1240); MS = .7
P.clock(830, 1720); G = P.G                    # only for helper compatibility (clock not drawn)
BX, BY = 634, 1874                             # the mystery bag: base centre
HOLE = (BX, BY - 144); MS_C = MS_G = 1.1; INHOLE = 184; EARS = 70
SPOT = {"oT": (628, 1330, 0, .84), "oB": (768, 1358, 0, 1.38), "oC": (886, 1346, 0, 1.0)}   # on the counter
INBAG = (BX, 1806, 0, .55)
def gp(x, y): return (GX + GS * x, GY + GS * y)
HAT_W = (MI[0] + 14 * MS, MI[1] - 226 * MS)
TUFT_P = (SPOT["oC"][0], SPOT["oC"][1] - 54)
ic_soft = '<svg viewBox="-50 -50 100 100"><g fill="#ffb7d2"><circle cx="-20" cy="6" r="22"/><circle cx="20" cy="6" r="22"/><circle cx="0" cy="-14" r="24"/><circle cx="0" cy="16" r="22"/></g><g fill="#fff" opacity=".7"><circle cx="-10" cy="-18" r="9"/><circle cx="-24" cy="0" r="6"/></g></svg>'
ic_smooth = '<svg viewBox="-50 -50 100 100"><circle r="40" fill="#3fb4ff"/><path d="M-26,-8 Q-20,-28 2,-30" stroke="#fff" stroke-width="10" fill="none" stroke-linecap="round"/><circle cx="16" cy="-26" r="5" fill="#fff"/></svg>'
ic_rough = '<svg viewBox="-50 -50 100 100"><path d="M0,-44 L10,-30 L26,-36 L28,-19 L44,-12 L34,2 L42,18 L26,22 L22,38 L6,32 L-8,44 L-16,30 L-34,32 L-32,14 L-45,2 L-33,-10 L-36,-27 L-19,-28 L-12,-42Z" fill="#a06a36"/><path d="M-16,-8 l8,12 M4,-14 l6,14 M-6,14 l10,8 M18,4 l4,12" stroke="#5a3518" stroke-width="5" stroke-linecap="round"/></svg>'
ic_ears = '<svg viewBox="-50 -50 100 100"><circle cx="-29" cy="-22" r="19" fill="#b9773c"/><circle cx="29" cy="-22" r="19" fill="#b9773c"/><circle cx="-29" cy="-22" r="10" fill="#ffd9b0"/><circle cx="29" cy="-22" r="10" fill="#ffd9b0"/><circle cx="0" cy="10" r="34" fill="#fff6e8" stroke="#b9773c" stroke-width="5" stroke-dasharray="9 7"/><path d="M-9,2 C-9,-12 11,-12 10,3 C9,11 0,11 0,20" stroke="#b9773c" stroke-width="7" fill="none" stroke-linecap="round"/><circle cx="0" cy="31" r="4" fill="#b9773c"/></svg>'
ic_bounce = '<svg viewBox="-50 -50 100 100"><path d="M-44,32 Q-30,-38 -12,32 Q4,-14 22,30" stroke="#e8430f" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle cx="32" cy="10" r="15" fill="#8a8fa8"/><path d="M-46,45 H46" stroke="#8a5628" stroke-width="8" stroke-linecap="round"/></svg>'
ic_drop = '<svg viewBox="-50 -50 100 100"><path d="M0,-44 C18,-14 30,2 30,18 A30,30 0 0 1 -30,18 C-30,2 -18,-14 0,-44Z" fill="#35b0f5"/><path d="M-16,16 a16,16 0 0 0 12,16" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round"/></svg>'
WORDS = [
    ("wHook", "थैले में क्या है?", "What's in the bag?", "#6a1fc2", "#1565c0", ""),
    ("wSoft", "नरम", "Soft", "#d81b60", "#1565c0", ic_soft),
    ("wG1", "तुम बताओ!", "You tell!", "#e65100", "#1565c0", ic_ears),
    ("wTed", "नरम टेडी", "Soft teddy", "#d81b60", "#1565c0", ""),
    ("wSmooth", "चिकना", "Smooth", "#0277bd", "#1565c0", ic_smooth),
    ("wG2", "तुम बताओ!", "You tell!", "#e65100", "#1565c0", ic_bounce),
    ("wBall", "चिकनी गेंद", "Smooth ball", "#0277bd", "#1565c0", ""),
    ("wRough", "खुरदरा", "Rough", "#8a4a12", "#1565c0", ic_rough),
    ("wG3", "तुम बताओ!", "You tell!", "#e65100", "#1565c0", ic_drop),
    ("wCoco", "खुरदरा नारियल", "Rough coconut", "#8a4a12", "#1565c0", ""),
    ("wHair", "मेरे बाल!", "My hair!", "#2e7d32", "#1565c0", ""),
    ("wWho", "कौन है?", "Who is it?", "#6a1fc2", "#1565c0", ""),
    ("wChun", "चुनमुन!", "Chunmun!", "#d81b60", "#1565c0", ""),
    ("wYou", "तुम्हारे घर में नरम क्या है?", "What's soft at your home?", "#d81b60", "#1565c0", ""),
    ("wBye", "कल फिर मिलेंगे!", "See you tomorrow!", "#6a1fc2", "#1565c0", ""),
]
def overlays():
    w = '<div class="badge">गोलू की पहेली #8 · Golu\'s Riddles</div>'
    for i, hi, en, hc, ec, ic in WORDS:
        w += f'<div class="word" id="{i}"><div class="pill"><div class="hi" style="color:{hc}">{ic}{hi}</div><div class="en" style="color:{ec}">{en}</div></div></div>'
    w += '<div class="word" id="wRec" style="left:40px;width:880px"><div class="pills">' + "".join(
        f'<div class="p" id="rp{k}">{ic}<div class="ph" style="color:{c}">{h}</div><div class="pe" style="color:#1565c0">{e}</div></div>'
        for k, (ic, h, e, c) in enumerate(((ic_soft, "नरम", "Soft", "#d81b60"), (ic_smooth, "चिकना", "Smooth", "#0277bd"), (ic_rough, "खुरदरा", "Rough", "#8a4a12")))) + '</div></div>'
    return w

#@@SPLIT@@
# ---- the long feeling trunk (stroked path morph; same structure as the template trunk)
D0 = "M0,-352 C2,-300 0,-262 26,-240 C48,-222 74,-232 72,-258"
D1 = "M0,-352 C2,-300 50,-236 140,-280 C210,-320 282,-340 316,-268"
D2 = "M0,-352 C2,-300 44,-226 134,-262 C224,-300 330,-320 342,-96"
D3 = "M0,-352 C2,-300 44,-222 130,-256 C214,-296 306,-312 310,-92"
D4 = "M0,-352 C2,-300 44,-230 138,-268 C234,-306 356,-326 370,-100"
H0, H1, H2 = "M-10,-340 C-8,-300 -8,-270 12,-252", "M-10,-340 C-8,-296 34,-250 110,-282", "M-10,-340 C-8,-296 30,-242 104,-264"
def morph(t, a, b_, d, ease="power2.inOut", rep=0):
    r = f',yoyo:true,repeat:{rep}' if rep else ''
    tl(f'tl.fromTo("#ltp",{{attr:{{d:"{a}"}}}},{{attr:{{d:"{b_}"}},duration:{d},ease:"{ease}"{r},immediateRender:false}},{f(t)});')
def hmorph(t, a, b_, d): tl(f'tl.fromTo("#ltl",{{attr:{{d:"{a}"}}}},{{attr:{{d:"{b_}"}},duration:{d},ease:"power2.inOut",immediateRender:false}},{f(t)});')
def reach_in(t):
    trunk(0, t - .12, .1, "none")
    tl(f'tl.set("#g-trunk",{{opacity:0}},{f(t)}); tl.set("#lt",{{opacity:1}},{f(t)});')
    morph(t, D0, D1, .24, "power2.out"); hmorph(t, H0, H1, .24); morph(t + .24, D1, D2, .22, "power2.in"); hmorph(t + .24, H1, H2, .22)
    look(22, t, 20)
def rummage(t, t1):
    n = max(1, int((t1 - t) / .44)); bag_wig(t, t1 - t, 2.2)
    for k in range(n):
        u = t + k * .44
        morph(u, D2, D3 if k % 2 else D4, .2, "sine.inOut", 1)
def reach_out(t):
    morph(t, D2, D1, .2, "power2.out"); hmorph(t, H2, H1, .2); morph(t + .22, D1, D0, .24, "power2.inOut"); hmorph(t + .22, H1, H0, .24)
    tl(f'tl.set("#g-trunk",{{opacity:1}},{f(t+.47)}); tl.set("#lt",{{opacity:0}},{f(t+.47)});')
    trunk(-28, t + .49, .25)
def bag_wig(t, d, a=5):
    n = max(1, int(round(d / .13)))
    if n % 2 == 0: n += 1
    tl(f'tl.fromTo(".bagw",{{rotation:{-a}}},{{rotation:{a},svgOrigin:"{BX} {BY}",duration:.13,yoyo:true,repeat:{n-1},ease:"sine.inOut",immediateRender:false}},{f(t)}); tl.to(".bagw",{{rotation:0,svgOrigin:"{BX} {BY}",duration:.1}},{f(t+.13*n+.01)});')
def bag_squash(t): tl(f'tl.fromTo(".bags",{{scaleX:1,scaleY:1}},{{scaleX:1.07,scaleY:.9,svgOrigin:"{BX} {BY}",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(t)});')
def fly2(sel, t, p0, p1, d, top, spin=0):
    mid = ((p0[0] + p1[0]) / 2, top, spin / 2, (p0[3] + p1[3]) / 2 * 1.12); e = (p1[0], p1[1], spin, p1[3])
    s = lambda p: tfr(*p)
    tl(f'tl.set("{sel}",{{opacity:1}},{f(t)});')
    tl(f'tl.fromTo("{sel}",{{attr:{{transform:"{s(p0)}"}}}},{{attr:{{transform:"{s(mid)}"}},duration:{d*.5:.3f},ease:"power2.out",immediateRender:false}},{f(t)});')
    tl(f'tl.fromTo("{sel}",{{attr:{{transform:"{s(mid)}"}}}},{{attr:{{transform:"{s(e)}"}},duration:{d*.5:.3f},ease:"power2.in",immediateRender:false}},{f(t+d*.5)});')
    tl(f'tl.fromTo("{sel}y",{{y:0}},{{y:-12,duration:.1,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t+d)});')
def o_hop(sel, t, h=34): tl(f'tl.fromTo("{sel}y",{{y:0}},{{y:{-h},duration:.17,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{f(t)});')
def reveal(sel, t, spin=0):
    reach_out(t); bag_squash(t); fly2(sel, t + .08, INBAG, SPOT[sel[1:]], .62, 1190, spin)
    sparkle(t + .72, SPOT[sel[1:]][0], SPOT[sel[1:]][1]); g_hop(t + .1, 22)
def guess(i, t0, t1):      # "तुम बताओ!" + everyone leans in, the bag holds still
    card(i, t0, t1)
    tl(f'tl.to("#rgolu",{{rotation:-3,svgOrigin:"0 0",duration:.3,ease:"power2.out"}},{f(t0+.1)}); tl.to("#rgolu",{{rotation:0,svgOrigin:"0 0",duration:.25}},{f(t1-.1)});')
    look(0, t0 + .1, 2); look(22, t1, 14)
def cheer(t0, t1):
    bhappy(t0, t1); lhappy(t0, t1); b_hop(t0 + .05, 34); barm("L", 118, t0, .18); barm("R", -118, t0 + .07, .18)
    barm("L", 0, t1, .3, "power2.inOut"); barm("R", 0, t1 + .07, .3, "power2.inOut")

def build():
    tl('gsap.set(".word",{opacity:0,scale:.3}); gsap.set(".conf",{opacity:0}); gsap.set("#spk",{opacity:0}); gsap.set("#lt",{opacity:0});')
    tl('gsap.set("#g-trunk",{svgOrigin:"0 -352",rotation:-28}); gsap.set("#g-ear",{svgOrigin:"-90 -380"}); gsap.set("#g-ear2",{svgOrigin:"90 -380"});')
    tl('gsap.set("#b-earL",{svgOrigin:"-40 -300"}); gsap.set("#b-earR",{svgOrigin:"44 -300"});')
    tl(f'gsap.set("#cam",{{transformOrigin:"0px 0px"}}); gsap.set("#gwrap .pup",{{x:22,y:18}}); gsap.set(".mpup",{{x:3,y:5}}); gsap.set(".bpup",{{x:-12,y:8}}); gsap.set(".lpup",{{x:8,y:3}}); gsap.set("#mzi",{{y:{INHOLE}}});')
    nb = int(DUR / BEAT)
    tl(f'tl.to("#g-body",{{scaleY:.96,scaleX:1.018,svgOrigin:"0 0",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#g-head, #ltb",{{y:7,rotation:1.5,svgOrigin:"0 -240",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#b-head",{{rotation:3,svgOrigin:"0 -150",duration:{BEAT},yoyo:true,repeat:{nb-3},ease:"sine.inOut"}},0.15);')
    tl(f'tl.to("#l-head",{{y:-6,duration:{BEAT*1.5},yoyo:true,repeat:{int(DUR/(BEAT*1.5))-1},ease:"sine.inOut"}},0.3);')
    tl(f'tl.to("#m-wing",{{rotation:-6,svgOrigin:"-24 -140",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#twinkle",{{opacity:.35,duration:.75,yoyo:true,repeat:{int(DUR/.75)-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#lampglow",{{opacity:.6,duration:1.5,yoyo:true,repeat:{int(DUR/1.5)-1},ease:"sine.inOut"}},0);')
    tl(f'tl.fromTo(".bulbA",{{opacity:1}},{{opacity:.45,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"steps(1)",immediateRender:false}},0); tl.fromTo(".bulbB",{{opacity:.45}},{{opacity:1,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"steps(1)",immediateRender:false}},0);')
    tl(f'tl.to("#mo-tail",{{rotation:10,svgOrigin:"30 -20",duration:.6,yoyo:true,repeat:{int(DUR/.6)},ease:"sine.inOut"}},0);')
    for k in range(int(DUR / 3)):
        t = 3.4 + k * 3.1
        if t > DUR - 1.5: break
        ear_flap(t)
    C = CUE
    # ===== HOOK: frame 1 = the bag is already wiggling, Golu jumps
    tl('tl.set("#wHook",{opacity:1,scale:.9},0); tl.to("#wHook",{scale:1,duration:.3,ease:"back.out(3)"},0.02);')
    bag_wig(0, 1.5, 7); g_hop(.12, 30); trunk(-44, .1, .18); trunk(-28, 1.0, .35, "power2.inOut")
    tl(f'tl.fromTo("#b-earL",{{rotation:0}},{{rotation:-14,svgOrigin:"-40 -300",duration:.15,yoyo:true,repeat:3,immediateRender:false}},.1);')
    pulse("wHook", C["m1"]); mithu_talk(C["m1"], D["m1"]); bag_wig(C["m1"] + .5, .6, 5)
    word_out("wHook", T["t1"] - .05)
    cam(T["t1"] - .1, 1.06, -8, -95, .5)
    # ===== 1 SOFT -> teddy (Oonie answers)
    reach_in(T["t1"]); rummage(T["t1"] + .5, END("g2b"))
    card("wSoft", C["g2"] + D["g2"] * .5, T["p1"] - .02); pulse("wSoft", C["k1"])
    happy(C["k1"], END("k1") + .2); look(22, END("k1") + .25, 20)
    guess("wG1", T["p1"], C["o1"])
    llook(0, T["p1"], -8); tl(f'tl.to("#l-head",{{rotation:-7,svgOrigin:"0 60",duration:.3}},{f(T["p1"]+.1)}); tl.to("#l-head",{{rotation:0,svgOrigin:"0 60",duration:.25}},{f(C["o1"]-.1)});')
    l_earwave(C["o1"], 2); look(-24, C["o1"], 4); llook(8, C["o1"], 3)
    reveal("#oT", T["r1"]); blook(-8, T["r1"], -16); llook(12, T["r1"] + .3, -14); mlook(5, T["r1"] + .2, 3)
    card("wTed", T["r1"] + .5, END("k2") + .2); pulse("wTed", C["k2"]); happy(C["k2"], END("k2") + .1); cheer(C["k2"], END("k2")); lhappy(C["g3"] + .1, C["k2"] - .05)
    o_hop("#oT", C["k2"])
    # ===== 2 SMOOTH -> ball (Mithu answers)
    reach_in(T["t2"]); blook(-12, T["t2"], 8); llook(8, T["t2"], 3); rummage(T["t2"] + .5, END("g4"))
    card("wSmooth", C["g4"] + D["g4"] * .22, T["p2"] - .02); pulse("wSmooth", C["k3"])
    guess("wG2", T["p2"], C["m2"])
    mithu_talk(C["m2"], D["m2"]); look(-20, C["m2"], -26)
    reveal("#oB", T["r2"], 360); blook(-4, T["r2"], -16); llook(12, T["r2"] + .3, -14)
    card("wBall", T["r2"] + .5, END("k4") + .2); pulse("wBall", C["k4"]); happy(C["k4"], END("k4") + .1); cheer(C["k4"], END("k4"))
    o_hop("#oB", C["g5"] + .5, 60); o_hop("#oB", C["k4"], 60)
    # ===== 3 ROUGH -> coconut (Bunny waits for her turn)
    reach_in(T["t3"]); blook(-12, T["t3"], 8); llook(8, T["t3"], 3); rummage(T["t3"] + .5, END("g6"))
    ears(C["g6"], 12, .15); ears(C["g6"] + .5, 0, .3)
    card("wRough", C["g6"] + D["g6"] * .2, C["b1"] - .02); pulse("wRough", C["k5"])
    barm("R", -108, C["b1"] - .05, .2); b_hop(C["b1"], 26)
    tl(f'tl.to("#b-armR",{{rotation:-92,svgOrigin:"60 -148",duration:.16,yoyo:true,repeat:5,ease:"sine.inOut"}},{f(C["b1"]+.2)});'); look(26, C["b1"], 0)
    guess("wG3", T["p3"], C["b2"])
    g_squash(T["p3"] + .35, .05); g_squash(T["p3"] + .62, .05)
    barm("R", 0, C["b2"], .2); b_hop(C["b2"], 46); bhappy(C["b2"], END("b2"))
    reveal("#oC", T["r3"], 0); blook(2, T["r3"], -18); llook(12, T["r3"] + .3, -14)
    card("wCoco", T["r3"] + .5, END("k6") + .2); pulse("wCoco", C["k6"]); happy(C["k6"], END("k6") + .1); cheer(C["k6"], END("k6"))
    # coir tuft floats to Mithu = hat #32
    tu = T["tuft"]
    o_hop("#oC", tu, 26)
    tl(f'tl.set("#tuftc",{{opacity:0}},{f(tu)});'); fly("#tuftf", tu, TUFT_P, HAT_W, 0, -24, .8, 1.25 * MS, T["hat"] - tu, 190)
    tl(f'tl.set("#m-hat",{{opacity:1}},{f(T["hat"])});')
    tl(f'tl.fromTo("#m-all",{{scaleY:1}},{{scaleY:.86,svgOrigin:"0 0",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(T["hat"])});')
    look(-16, tu + .2, -30); blook(-20, tu + .2, -18); llook(6, tu + .2, -18)
    card("wHair", C["m3"], END("h1") + .05); mithu_talk(C["m3"], D["m3"])
    tl(f'tl.fromTo("#mlean",{{rotation:0}},{{rotation:10,svgOrigin:"0 0",duration:.22,yoyo:true,repeat:3,ease:"sine.inOut",immediateRender:false}},{f(END("m3"))});')
    happy(C["h1"], END("h1")); cheer(C["h1"], END("h1")); g_hop(C["h1"] + .1, 18)
    # ===== TWIST: the bag STILL wiggles -> Chunmun
    w8 = C["g8"]
    cam(w8 - .1, 1.08, -25, -130, .5)
    bag_wig(w8 + .1, T["pop"] - w8 - .2, 6); look(22, w8, 20); blook(-14, w8, 10); llook(9, w8, 4); mlook(5, w8, 5)
    trunk(-40, w8 + .1, .3); ears(w8, -6, .3)
    card("wWho", w8 + .5, T["pop"])
    pp = T["pop"]
    bag_squash(pp - .12); pop_up(pp, .26); mo_o(pp, pp + .45); ears(pp, 10, .15); ears(pp + .6, 0, .3); g_hop(pp + .02, 30); b_hop(pp + .04, 40)
    sparkle(pp + .1, BX, BY - 250)
    card("wChun", C["g9"], T["rec"] - .1)
    happy(C["g9"] + .2, END("g9") + .3); bhappy(pp + .3, END("g9") + .3); lhappy(pp + .35, END("g9") + .3)
    mhappy(pp + .45, C["k8"]); m_wave(pp + .4, 1.2)
    random.seed(39)
    for k in range(26):
        x0 = random.uniform(80, 1000); dly = random.uniform(0, .7); rot = random.uniform(-540, 540)
        tl(f'tl.fromTo("#cf{k}",{{x:{x0:.0f},y:680,rotation:0,opacity:1}},{{x:{x0 + random.uniform(-120,120):.0f},y:{random.uniform(1500,1900):.0f},rotation:{rot:.0f},duration:1.9,ease:"power1.in",immediateRender:false}},{f(pp+.1+dly)}); tl.set("#cf{k}",{{opacity:0}},{f(pp+dly+2.0)});')
    # ===== RECAP pills, objects hop with their word
    rc = T["rec"]; cam(rc - .1, 1.0, 0, 0, .5)
    tl(f'tl.set("#wRec",{{opacity:1,scale:1}},{f(rc)});'); word_out("wRec", T["you"] - .05)
    look(24, rc, -18); blook(-4, rc, -16); llook(12, rc, -12); trunk(-36, rc, .3)
    for k, o in enumerate(("#oT", "#oB", "#oC")):
        u = T["rw"][k]; tl(f'tl.fromTo("#rp{k}",{{opacity:0,y:40,scale:.6}},{{opacity:1,y:0,scale:1,duration:.3,ease:"back.out(2)",immediateRender:false}},{f(u)});'); o_hop(o, u, 44)
        v = C["k7"] + D["k7"] * k / 3; tl(f'tl.fromTo("#rp{k}",{{scale:1}},{{scale:1.1,duration:.14,yoyo:true,repeat:1,immediateRender:false}},{f(v)});'); o_hop(o, v, 30)
    bhappy(C["k7"], END("k7")); lhappy(C["k7"], END("k7"))
    # ===== ASK the child
    yo = T["you"]; card("wYou", yo, T["bye"] - .05); look(0, yo, 4); blook(-14, yo, 0); llook(10, yo, 0)
    tl(f'tl.to("#rgolu",{{rotation:-4,svgOrigin:"0 0",duration:.4,ease:"power2.out"}},{f(T["pause"])}); tl.to("#rgolu",{{rotation:0,svgOrigin:"0 0",duration:.3}},{f(T["bye"]-.2)});')
    # ===== BYE + reset: the things hop back into the bag, Chunmun dives last (ears on top), bag wiggles
    by = C["e1"]; word_in("wBye", by); word_out("wBye", T["loop"] - .02); happy(by + .05, END("e1"))
    tl(f'tl.to("#g-trunk",{{rotation:-46,svgOrigin:"0 -352",duration:.22,yoyo:true,repeat:3,ease:"sine.inOut"}},{f(by+.1)});')
    bhappy(C["k8"], END("k8")); lhappy(C["k8"], END("k8")); barm("R", -125, by, .2); barm("R", 0, END("k8"), .25, "power2.inOut"); l_earwave(C["k8"], 2)
    bk = T["back"]
    tl(f'tl.fromTo("#mlean",{{rotation:0}},{{rotation:22,svgOrigin:"0 0",duration:.22,yoyo:true,repeat:1,ease:"power2.inOut",immediateRender:false}},{f(bk-.5)}); tl.set("#m-hat",{{opacity:0}},{f(bk-.3)});')
    fly("#tuftf", bk - .3, HAT_W, TUFT_P, -24, 0, 1.25 * MS, .8, .55, 50); tl(f'tl.set("#tuftc",{{opacity:1}},{f(bk+.25)});')
    for k, o in enumerate(("#oT", "#oB", "#oC")):
        u = bk + k * .16; sp = SPOT[o[1:]]
        fly2(o, u, sp, INBAG, .5, 1230); tl(f'tl.set("{o}",{{opacity:0}},{f(u+.52)});')
    bag_squash(bk + .5); bag_squash(bk + .82)
    look(22, bk, 14); blook(-12, bk + .3, 8); llook(8, bk + .3, 3); mlook(3, bk + .5, 5)
    dv = T["dive"]
    tl(f'tl.to("#mzi",{{y:{EARS},duration:.18,ease:"power2.in"}},{f(dv)}); tl.to("#mzi",{{y:{INHOLE},duration:.16,ease:"power2.in"}},{f(dv+.42)});')
    tl(f'tl.set("#mo-smile",{{opacity:1}},{f(dv)});')
    lp = T["loop"]; trunk(-28, lp - .1, .25, "power2.out"); bag_wig(DUR - .4, .38, 7)
    tl(f'tl.fromTo("#wHook",{{opacity:0,scale:.6}},{{opacity:1,scale:.9,duration:.25,ease:"power2.out",immediateRender:false}},{DUR-.28:.2f});')
#@@SPLIT@@
def decor():
    n = 13; pts = [(x, 560 + 70 * math.sin(math.pi * ((x % 360) / 360))) for x in range(0, 1081, 45)]
    wire = "M" + " L".join(f"{x},{y:.0f}" for x, y in pts); cols = ["#ffd23f", "#ff6fa5", "#4fb3ff", "#5fd66f"]
    bulbs = "".join(f'<g class="{"bulbA" if i%2 else "bulbB"}"><circle cx="{x}" cy="{y+18:.0f}" r="24" fill="{cols[i%4]}" opacity=".25"/><circle cx="{x}" cy="{y+16:.0f}" r="12" fill="{cols[i%4]}"/><circle cx="{x-4}" cy="{y+11:.0f}" r="4" fill="#fff" opacity=".8"/></g>' for i, (x, y) in enumerate(pts))
    lights = f'<path d="{wire}" stroke="#4a6a5a" stroke-width="5" fill="none"/>{bulbs}'
    sh = '<rect x="690" y="1130" width="300" height="18" rx="7" fill="url(#gWood)"/><rect x="720" y="1146" width="14" height="30" rx="5" fill="#a8693a"/><rect x="946" y="1146" width="14" height="30" rx="5" fill="#a8693a"/>'
    cup = lambda x, c: f'<path d="M{x+30},1094 q26,0 20,20 q-6,12 -24,8" stroke="{c}" stroke-width="8" fill="none"/><rect x="{x-32}" y="1078" width="64" height="53" rx="16" fill="{c}"/><rect x="{x-24}" y="1086" width="12" height="34" rx="6" fill="#fff" opacity=".5"/>'
    plates = '<g><circle cx="905" cy="1076" r="54" fill="url(#gPlate)"/><circle cx="905" cy="1076" r="36" fill="none" stroke="#9ec8f5" stroke-width="5"/></g>'
    return lights + sh + cup(750, "#ff8f6b") + cup(826, "#5bc8bb") + plates
#@@KITCHEN@@
def bag_back():
    return (f'<g class="bagw"><g class="bags"><g transform="translate({BX},{BY})"><ellipse cx="0" cy="2" rx="128" ry="22" fill="#3a2e4a" opacity=".22"/>'
            '<ellipse cx="0" cy="-174" rx="98" ry="28" fill="#b78cf2"/><ellipse cx="0" cy="-172" rx="88" ry="22" fill="#43246f"/></g></g></g>')
def bag_front():
    stars = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffd86a"/>' for x, y, r in ((-86, -108, 8), (-96, -52, 9), (-58, -14, 7), (84, -112, 8), (98, -56, 9), (60, -12, 7), (0, -134, 7)))
    body = "M-96,-172 C-124,-116 -134,-34 -100,-4 Q0,22 100,-4 C134,-34 124,-116 96,-172 A96 26 0 0 1 -96,-172Z"
    return (f'<g class="bagw"><g class="bags"><g transform="translate({BX},{BY})"><g filter="url(#f3d)"><path d="{body}" fill="url(#gBag)"/>'
            '<path d="M-60,-140 C-78,-100 -82,-50 -70,-12 M62,-140 C80,-100 82,-50 70,-12" stroke="#5a2fa8" stroke-width="5" fill="none" opacity=".35" stroke-linecap="round"/></g>'
            f'{stars}<path d="M-96,-172 A96 26 0 0 0 96,-172" stroke="#e2c8ff" stroke-width="15" fill="none" stroke-linecap="round"/>'
            '<path d="M92,-150 C118,-140 124,-116 114,-96" stroke="#ffc53a" stroke-width="7" fill="none" stroke-linecap="round"/><circle cx="114" cy="-90" r="9" fill="#ffc53a"/>'
            '<rect x="-46" y="-116" width="92" height="92" rx="22" fill="#fff6e8"/><rect x="-39" y="-109" width="78" height="78" rx="17" fill="none" stroke="#e0609a" stroke-width="4" stroke-dasharray="9 7"/>'
            '<path d="M-17,-84 C-17,-104 19,-104 18,-82 C17,-70 0,-70 0,-56" stroke="#6a1fc2" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle cx="0" cy="-38" r="7" fill="#6a1fc2"/></g></g></g>')
def obj(i, inner): return f'<g id="{i}" opacity="0" transform="{tfr(*INBAG)}"><g id="{i}y">{inner}</g></g>'

def html():
    build()
    conf = "".join(f'<rect class="conf" id="cf{k}" x="-9" y="-5" width="18" height="10" rx="3" fill="{["#ff3b4e","#ffc51c","#2f8cff","#2fcf5a","#ff5fa2"][k%5]}" opacity="0"/>' for k in range(26))
    spk = ('<g id="spk" transform="translate(0,0)">' + "".join(
        f'<path d="M0,-14 L4,-4 L14,0 L4,4 L0,14 L-4,4 L-14,0 L-4,-4Z" fill="{c}" transform="translate({84*math.cos(a):.0f},{84*math.sin(a):.0f}) scale(1.6)"/>'
        for a, c in zip([k * math.pi / 3 for k in range(6)], ["#ffd23f", "#ff8fb8", "#7fd0ff"] * 2)) + '</g>')
    mouse = (f'<g clip-path="url(#clipMz)"><g id="mz" transform="{tfr(*HOLE, 0, MS_C)}"><g id="mzi"><g id="mzw"><g id="mzs"><g filter="url(#f3d)">{MOUSE}</g></g></g></g></g></g>')
    mithu = f'<g id="pmithu"><g filter="url(#f3d)"><g transform="translate({MI[0]},{MI[1]}) scale({MS})"><g id="mlean">{MITHU}</g></g></g></g>'
    oonie = (f'<g transform="translate({OX},{OY - 370 * OS}) scale({OS})"><ellipse cx="0" cy="372" rx="170" ry="26" fill="#3a2e4a" opacity=".22"/>'
             f'<g id="roonie"><g filter="url(#f3d)">{O.oonie()}</g></g></g>')
    golu = f'<g id="pgolu" transform="translate({GX},{GY}) scale({GS})"><g id="rgolu"><g id="gwrap" filter="url(#f3d)">{GOLU}</g></g></g>'
    ltr = (f'<g transform="translate({GX},{GY}) scale({GS})"><g id="lt" opacity="0"><g id="ltb" filter="url(#f3d)"><rect x="-140" y="-500" width="680" height="560" fill="none"/><path id="ltp" d="{D0}" stroke="#8eaaf0" stroke-width="54" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
           f'<path id="ltl" d="{H0}" stroke="#e3ecff" stroke-width="12" fill="none" stroke-linecap="round" opacity=".7"/><path d="M-18,-318 q18,8 36,0" stroke="#6f8edb" stroke-width="5" fill="none" stroke-linecap="round"/></g></g></g>')
    stool = (f'<g><ellipse cx="{BUN[0]}" cy="{BUN[1]+62}" rx="90" ry="14" fill="#3a2e4a" opacity=".22"/><rect x="{BUN[0]-58}" y="{BUN[1]+2}" width="18" height="60" rx="8" fill="#b06a38"/><rect x="{BUN[0]+40}" y="{BUN[1]+2}" width="18" height="60" rx="8" fill="#b06a38"/>'
             f'<g filter="url(#f3d)"><ellipse cx="{BUN[0]}" cy="{BUN[1]+4}" rx="82" ry="22" fill="url(#gStool)"/></g></g>')
    bunny = f'<g id="pbunny" transform="{tfr(*BUN, 0, BS)}"><g id="rbunny"><g filter="url(#f3d)">{BUNNY}</g></g></g>'
    objs = obj("oT", teddy_svg()) + obj("oB", ball_svg(1.0)) + obj("oC", coco_svg() + f'<g id="tuftc" transform="translate(0,-54)">{wig_svg(.8)}</g>')
    svg = f'''<svg id="world" viewBox="0 0 1080 1920" width="1080" height="1920" xmlns="http://www.w3.org/2000/svg">
<defs>{defs}{P.clip_defs()}<clipPath id="clipWin"><rect x="74" y="884" width="284" height="336" rx="16"/></clipPath><clipPath id="clipCoco"><circle r="57"/></clipPath><clipPath id="clipMz"><rect x="0" y="0" width="1080" height="{BY-8}"/></clipPath></defs>
<rect x="0" y="0" width="1080" height="1920" fill="#e4a86a"/>
<g id="shiftall" transform="translate(-48,-370) scale(1.1)">
{kitchen()}
{mithu}
{oonie}
{golu}
{bag_back()}
{objs}
{mouse}
{ltr}
{bag_front()}
{stool}
{bunny}
<g id="tuftf" opacity="0" transform="{tfr(*TUFT_P, 0, .8)}">{wig_svg(1.0)}</g>
{spk}
</g>
{conf}
</svg>'''
