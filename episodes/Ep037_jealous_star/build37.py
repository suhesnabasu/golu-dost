STAR_HAT = (MI[0] + 16 * MS, MI[1] - 262 * MS)          # world centre of Mithu's star hat
CROWN_TOP = (BUN[0], BUN[1] - 360 * BS)                  # sparkle landing on Bunny's crown
SS_TIP, SS_HAT = .55, 1.15 * MS

def build():
    tl('gsap.set(".word",{opacity:0,scale:.3}); gsap.set(".spk",{opacity:0}); gsap.set(".heart",{opacity:0}); gsap.set(".dust",{opacity:0});')
    tl('gsap.set("#g-trunk",{svgOrigin:"0 -352",rotation:-30}); gsap.set("#g-ear",{svgOrigin:"-90 -380"}); gsap.set("#g-ear2",{svgOrigin:"90 -380"});')
    tl('gsap.set("#b-earL",{svgOrigin:"-40 -300"}); gsap.set("#b-earR",{svgOrigin:"44 -300"}); gsap.set("#cam",{transformOrigin:"0px 0px"});')
    tl('gsap.set("#m-hat,#b-stars",{opacity:0});')
    nb = int(DUR / BEAT)
    tl(f'tl.to("#g-body",{{scaleY:.955,scaleX:1.022,svgOrigin:"0 0",duration:{BEAT/2},yoyo:true,repeat:{nb*2-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#g-head",{{y:8,rotation:2,svgOrigin:"0 -240",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.1);')
    tl(f'tl.to("#m-wing",{{rotation:-6,svgOrigin:"-24 -140",duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0);')
    tl(f'tl.to("#mbob",{{y:-8,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"sine.inOut"}},0.2);')
    tl(f'tl.to("#b-head",{{rotation:3,svgOrigin:"0 -150",duration:{BEAT},yoyo:true,repeat:{nb-3},ease:"sine.inOut"}},0.15);')
    for i, d in enumerate([50, -40, 30]): tl(f'tl.fromTo("#cl{i}",{{x:0}},{{x:{d},duration:{DUR},ease:"none"}},0);')
    tl(f'tl.fromTo("#motes",{{y:0}},{{y:-40,duration:{DUR},ease:"none"}},0);')
    for k in range(8):   # twinkling stars + string lights
        tl(f'tl.fromTo("#tw{k}",{{opacity:.35}},{{opacity:1,duration:{.6 + (k % 3) * .25:.2f},yoyo:true,repeat:{int(DUR / (.6 + (k % 3) * .25))},ease:"sine.inOut"}},{k * .17:.2f});')
    tl(f'tl.fromTo(".bulbA",{{opacity:1}},{{opacity:.45,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"steps(1)"}},0); tl.fromTo(".bulbB",{{opacity:.45}},{{opacity:1,duration:{BEAT},yoyo:true,repeat:{nb-1},ease:"steps(1)"}},0);')
    for k in range(int(DUR / 3)):
        t = 2.6 + k * 3.0
        if t > DUR - 1.5: break
        tl(f'tl.fromTo("#g-ear",{{rotation:0}},{{rotation:-8,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{t:.2f}); tl.fromTo("#g-ear2",{{rotation:0}},{{rotation:8,duration:.15,yoyo:true,repeat:1,immediateRender:false}},{t+.12:.2f});')

    # ===== HOOK (frame 1): gold star on Golu's trunk, card "पों!"
    g_pose_hook(0, instant=True); hd_face(0, "smile")
    tl('tl.set("#wBoing",{opacity:1,scale:.92},0); tl.to("#wBoing",{scale:1,duration:.3,ease:"back.out(3)"},0.02);')
    tl('tl.set(".bpup",{x:-10,y:-8},0); tl.set(".mpup",{x:4,y:4},0); tl.set(".hpup",{x:-6,y:4},0);')
    bp = T["bop"]
    trunk(HOOK["tr"] + 14, bp - .14, .12, "power2.in"); trunk(-82, bp, .14, "power3.out")
    tl(f'tl.fromTo("#gsq",{{scaleY:1}},{{scaleY:.93,scaleX:1.04,svgOrigin:"0 0",duration:.1,yoyo:true,repeat:1,immediateRender:false}},{f(bp-.12)});')
    look(-6, bp, -40)
    fly("#star", bp, TIP, STAR_HAT, 0, 340, SS_TIP, SS_HAT, T["hat"] - bp, mid=(400, 960))
    word_out("wBoing", T["hat"] + .2)
    tl(f'tl.set("#m-hat",{{opacity:1}},{f(T["hat"])}); tl.fromTo("#m-all",{{scaleY:1}},{{scaleY:.86,svgOrigin:"0 0",duration:.09,yoyo:true,repeat:1,immediateRender:false}},{f(T["hat"])});')
    sparkle_at(1, T["hat"]); card("wHat", T["hat"], END("h2") + .2)
    mtalk("h2"); mlook(3, CUE["h2"], 4)
    tl(f'tl.to("#mbody",{{scale:1.06,svgOrigin:"0 -100",duration:.25,yoyo:true,repeat:1,ease:"sine.inOut"}},{f(CUE["h2"])});')
    trunk(-30, T["hat"], .3, "power2.inOut"); garm("L", 0, T["hat"], .3, "power2.inOut"); garm("R", 0, T["hat"], .3, "power2.inOut")
    blook(-20, T["hat"], -30); hd_face(T["hat"], "wow"); tl(f'tl.to(".hpup",{{x:-18,y:-6,duration:.2}},{f(T["hat"])});')
    # admire: Golu happy, kids "Wow! So shiny!"; star twinkles; Bunny first admires too
    happy(CUE["c1"], END("c1")); garm("L", 100, CUE["c1"] + .1, .3); garm("R", -100, CUE["c1"] + .16, .3)
    garm("L", 0, END("c1"), .3, "power2.inOut"); garm("R", 0, END("c1") + .05, .3, "power2.inOut")
    card("wShiny", CUE["c1"] + .3, END("k0") + .2)
    sparkle_at(2, T["k0"] + .15); hd_face(T["k0"], "happy"); bhappy(T["k0"], T["k0"] + .9)
    # ===== PROBLEM: Bunny looks up at her own crown, ears droop, frown, arms cross, turns away (cool tint)
    cr = T["crown"]
    blook(0, cr, -34); tl(f'tl.to("#rbunny",{{rotation:-4,svgOrigin:"0 0",duration:.3,ease:"power2.inOut"}},{f(cr)});')
    dr = T["droop"]
    tl(f'tl.to("#b-earL",{{rotation:-34,duration:.45,ease:"power2.inOut"}},{f(dr)}); tl.to("#b-earR",{{rotation:28,duration:.5,ease:"power2.inOut"}},{f(dr+.08)});')
    tl(f'tl.set("#b-smile",{{opacity:0}},{f(dr)}); tl.set("#b-sad",{{opacity:1}},{f(dr)}); tl.to("#b-brow",{{opacity:1,duration:.2}},{f(dr)});')
    tl(f'tl.fromTo("#sadtint",{{opacity:0}},{{opacity:.3,duration:.7}},{f(dr)}); tl.to("#sadtint",{{opacity:0,duration:.8}},{f(T["out"])});')
    blook(-10, dr, 10); hd_face(dr + .3, "worry"); tl(f'tl.to(".hpup",{{x:-24,y:10,duration:.3}},{f(dr+.3)});')
    card("wNot", CUE["b1"] + .4, END("b2") + .2)
    cx = T["cross"]
    barm("L", -42, cx, .25, "power2.out"); barm("R", 42, cx + .06, .25, "power2.out")
    tl(f'tl.fromTo("#rbunny",{{y:0}},{{y:-10,duration:.1,yoyo:true,repeat:1,immediateRender:false}},{f(cx)});')
    tu = T["turn"]
    tl(f'tl.to("#rbunny",{{rotation:7,svgOrigin:"0 0",duration:.35,ease:"back.out(2)"}},{f(tu)});'); blook(30, tu, 6)
    # ===== NOTICE + NAME: Golu notices first (worried brows), Mithu's soft echo, Bunny admits it
    nt = T["notice"]
    tl(f'tl.set("#g-worry",{{opacity:1}},{f(nt)}); tl.set("#g-brow",{{opacity:0}},{f(nt)});')
    look(24, nt - .3, -14); tl(f'tl.to("#lean",{{rotation:4,svgOrigin:"0 0",duration:.4,ease:"power2.inOut"}},{f(nt)});')
    card("wJealous", nt + .6, END("b3") + .2)
    mtalk("m1"); mlook(4, CUE["m1"], 5)
    tl(f'tl.to("#m-all",{{rotation:-10,svgOrigin:"0 0",duration:.35,ease:"power2.inOut"}},{f(CUE["m1"])}); tl.to("#m-all",{{rotation:0,svgOrigin:"0 0",duration:.35}},{f(END("m1")+.1)});')
    ad = T["admit"]
    tl(f'tl.to("#rbunny",{{rotation:0,svgOrigin:"0 0",duration:.35,ease:"power2.inOut"}},{f(ad-.2)});'); blook(-24, ad - .2, -6)
    tl(f'tl.fromTo("#b-head",{{y:0}},{{y:12,duration:.16,yoyo:true,repeat:1,immediateRender:false}},{f(ad+.25)});')
    blook(-6, ad + .7, 16)
    # it's okay
    ok = T["okay"]
    tl(f'tl.set("#g-worry",{{opacity:0}},{f(ok)}); tl.set("#g-brow",{{opacity:1}},{f(ok)});')
    g_nod(ok + .2); tl(f'tl.to("#lean",{{rotation:0,svgOrigin:"0 0",duration:.3}},{f(ok)});')
    card("wOkay", ok, END("k1") + .2); tl(f'tl.to("#b-brow",{{opacity:0,duration:.3}},{f(ok+.3)});')
    tl(f'tl.to("#b-earL",{{rotation:-18,duration:.4}},{f(ok+.4)}); tl.to("#b-earR",{{rotation:14,duration:.45}},{f(ok+.45)});')
    # ===== VIEWER question + pause (Golu looks into the camera, almost still)
    yv = T["you"]
    look(0, yv - .1, 6); g_nod(yv + .5); blook(-14, yv, -4)
    card("wFelt", yv, CUE["g1"] - .1)
    tl(f'tl.fromTo("#rgolu",{{scale:1}},{{scale:1.05,svgOrigin:"0 0",duration:.3,ease:"power2.out",immediateRender:false}},{f(yv)}); tl.to("#rgolu",{{scale:1,svgOrigin:"0 0",duration:.3,ease:"power2.inOut"}},{f(CUE["g1"]-.2)});')
    # ===== DEEP BREATH together (in: puff up, trunk lifts; out: frost-breath puff, tint lifts, arms uncross)
    bi, bo = T["in"], T["out"]
    look(24, CUE["g1"], -14)
    card("wBreath", bi - .1, bo + .8)
    tl(f'tl.to("#gsq",{{scaleY:1.05,scaleX:1.03,svgOrigin:"0 0",duration:.8,ease:"sine.inOut"}},{f(bi)}); tl.to("#gsq",{{scaleY:1,scaleX:1,svgOrigin:"0 0",duration:.7,ease:"sine.inOut"}},{f(bo)});')
    trunk(-42, bi, .8, "sine.inOut"); trunk(-30, bo, .6, "sine.inOut")
    tl(f'tl.to("#rbunny",{{scale:1.06,svgOrigin:"0 0",duration:.8,ease:"sine.inOut"}},{f(bi+.08)}); tl.to("#rbunny",{{scale:1,svgOrigin:"0 0",duration:.7,ease:"sine.inOut"}},{f(bo+.08)});')
    tl(f'tl.fromTo("#g-breath",{{opacity:0}},{{opacity:.9,duration:.25}},{f(bo)}); tl.to("#g-breath",{{opacity:0,duration:.5}},{f(bo+.6)});')
    barm("L", 0, bo + .1, .35, "power2.inOut"); barm("R", 0, bo + .16, .35, "power2.inOut")
    tl(f'tl.to("#b-earL",{{rotation:0,duration:.35,ease:"back.out(2)"}},{f(bo+.3)}); tl.to("#b-earR",{{rotation:0,duration:.35,ease:"back.out(2)"}},{f(bo+.36)});')
    tl(f'tl.set("#b-sad",{{opacity:0}},{f(bo+.3)}); tl.set("#b-smile",{{opacity:1}},{f(bo+.3)});')
    hd_face(bo + .3, "smile"); tl(f'tl.to(".hpup",{{x:-14,y:2,duration:.3}},{f(bo+.3)});')
    # ===== KIND WORDS: Bunny turns to Mithu, smiles
    kd = T["kind"]
    blook(-24, kd - .1, -30); card("wKind", kd, T["clap"] + .5)
    tl(f'tl.fromTo("#ht0",{{opacity:0,y:0,scale:.5}},{{opacity:1,y:-120,scale:1,duration:.9,ease:"power1.out",immediateRender:false}},{f(END("b4")-.4)}); tl.to("#ht0",{{opacity:0,duration:.25}},{f(END("b4")+.5)});')
    cl = T["clap"]
    bhappy(cl, cl + .7)
    for k in range(2):
        barm("L", 70, cl + k * .26, .1, "power2.out"); barm("R", -70, cl + k * .26 + .02, .1, "power2.out")
        barm("L", 30, cl + k * .26 + .12, .1, "power2.in"); barm("R", -30, cl + k * .26 + .14, .1, "power2.in")
    barm("L", 0, cl + .6, .25, "power2.inOut"); barm("R", 0, cl + .62, .25, "power2.inOut")
    # ===== MITHU'S IDEA: he keeps his star; star-shine sparkles fly to Bunny's crown -> it glows
    ia = T["idea"]
    tl(f'tl.fromTo("#bulb",{{opacity:0,scale:.3}},{{opacity:1,scale:1,transformOrigin:"50% 50%",duration:.3,ease:"back.out(2.4)",immediateRender:false}},{f(ia)}); tl.to("#bulb",{{opacity:0,duration:.2}},{f(ia+.9)});')
    mtalk("m2"); mlook(4, ia, 5)
    du = T["dust"]
    tl(f'tl.to("#m-all",{{rotation:18,svgOrigin:"0 0",duration:.25,yoyo:true,repeat:1,ease:"power2.inOut"}},{f(du-.05)});')
    sparkle_at(3, du)
    for k in range(5):
        p0 = (STAR_HAT[0] + (k - 2) * 8, STAR_HAT[1] + 10)
        p1 = (CROWN_TOP[0] + (k - 2) * 22, CROWN_TOP[1] + (abs(k - 2) * 8))
        fly(f"#d{k}", du + k * .07, p0, p1, 0, 200, .8, .6, .65, mid=(400 + k * 18, 1080 + k * 12))
    gl = T["glow"]
    tl(f'tl.fromTo("#cglow",{{opacity:0}},{{opacity:1,duration:.3}},{f(gl)}); tl.to("#cglow",{{opacity:.55,duration:.5,yoyo:true,repeat:{int((T["lesson"]-gl)/.5)},ease:"sine.inOut"}},{f(gl+.3)}); tl.to("#cglow",{{opacity:0,duration:.6}},{f(T["bye"])});')
    tl(f'tl.fromTo("#b-stars",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.35,ease:"back.out(2)",immediateRender:false}},{f(gl)}); tl.to("#b-stars",{{opacity:0,duration:.4}},{f(T["lesson"])});')
    sparkle_at(5, gl); b_hop(gl + .1, 30); bhappy(gl, END("b5")); blook(0, gl, -34)
    card("wShine", gl, END("k2") + .2)
    hd_face(gl, "happy")
    ch = T["cheer"]
    bunny_cheer(ch, 1.2); happy(ch, END("k2")); g_hop(ch + .1, 20); garm("L", 100, ch, .25); garm("R", -100, ch + .05, .25)
    garm("L", 0, END("k2"), .3, "power2.inOut"); garm("R", 0, END("k2") + .05, .3, "power2.inOut")
    hd_arm("L", 130, ch, .2); hd_arm("R", -130, ch + .05, .2); hd_squash(ch + .1); hd_rest(END("k2"))
    for k in range(1, 3):
        t = ch + .1 + k * .18
        tl(f'tl.fromTo("#ht{k}",{{opacity:0,y:0,scale:.5}},{{opacity:1,y:-120,scale:1,duration:.9,ease:"power1.out",immediateRender:false}},{f(t)}); tl.to("#ht{k}",{{opacity:0,duration:.25}},{f(t+.9)});')
    mlook(2, ch, 8)
    # ===== LESSON
    m = T["lesson"]
    card("wMoral", m, END("k3") + .25)
    look(0, m, 4); g_nod(m + .3); hd_face(m + .2, "smile"); blook(-10, m, -6)
    garm("L", 100, CUE["l2"], .3); garm("R", -100, CUE["l2"] + .05, .3); garm("L", 0, END("k3"), .3, "power2.inOut"); garm("R", 0, END("k3") + .05, .3, "power2.inOut")
    sparkle_at(4, CUE["l2"] + .1); bhappy(CUE["l2"], END("l2") + .2)
    # ===== BYE + LOOP (the star sparkles off Mithu's head back onto Golu's trunk = frame 1)
    by = T["bye"]
    word_in("wBye", by); word_out("wBye", T["loop"] - .1)
    happy(by + .05, END("e2")); garm("R", -120, by + .1, .2); tl(f'tl.to("#g-armR",{{rotation:-95,svgOrigin:"128 -226",duration:.16,yoyo:true,repeat:5}},{f(by+.3)});')
    barm("R", -120, by + .15, .2); tl(f'tl.to("#b-armR",{{rotation:-100,svgOrigin:"60 -148",duration:.15,yoyo:true,repeat:3}},{f(by+.35)});'); barm("R", 0, by + 1.1, .3, "power2.inOut")
    hd_arm("R", -120, by + .2, .2); tl(f'tl.to("#hd-armR",{{rotation:-95,svgOrigin:"58 -74",duration:.16,yoyo:true,repeat:3,ease:"sine.inOut"}},{f(by+.4)});'); hd_arm("R", 0, by + 1.1, .25, "power2.inOut")
    lp = T["loop"]
    g_pose_hook(lp, .4, "power2.inOut"); hd_face(lp, "smile")
    tl(f'tl.to("#lean",{{rotation:0,x:0,svgOrigin:"0 0",duration:.3}},{f(lp)});')
    sparkle_at(0, lp); tl(f'tl.set("#m-hat",{{opacity:0}},{f(lp+.05)});')
    fly("#star", lp + .05, STAR_HAT, TIP, 340, 360, SS_HAT, SS_TIP, .55, hide=False, mid=(400, 960))
    tl(f'tl.to(".hpup",{{x:-6,y:4,duration:.2}},{f(lp)});'); blook(-10, lp, -8); mlook(4, lp, 4)
    word_in("wBoing", DUR - .5, False)
    t = 3.4
    while t < DUR - 1:
        tl(f'tl.to("#gwrap .pup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t)});')
        tl(f'tl.to(".mpup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t+1.9)});')
        tl(f'tl.to(".bpup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t+1.3)});')
        tl(f'tl.to(".hpup",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},{f(t+2.5)});')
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
    lipsync(lips["bunny"], "#b-mouth", "#b-rest", "0 -204", [0, .55, .8, 1.05])
