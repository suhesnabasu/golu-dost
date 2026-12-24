"""Ep22 props: NEW tall pendulum clock बड़ी घड़ी + NEW mouse friend चुनमुन / Chunmun (soft-3D glossy, no outlines).
clock(cx, base_y) draws the clock standing on the floor; mouse() draws Chunmun at the origin (feet at y=0, ~120 px tall)."""
import math

def rg(id_, stops, cx="40%", cy="35%", r="70%"):
    return f'<radialGradient id="{id_}" cx="{cx}" cy="{cy}" r="{r}">' + "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops) + '</radialGradient>'
def lg(id_, stops, x2=0, y2=1):
    return f'<linearGradient id="{id_}" x1="0" y1="0" x2="{x2}" y2="{y2}">' + "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops) + '</linearGradient>'

DEFS = "".join([
    lg("gCase", [(0, "#d98e57"), (.5, "#b86b3c"), (1, "#8c4a26")], 1, 0),
    rg("gDome", [(0, "#e8a56c"), (.6, "#b86b3c"), (1, "#8c4a26")], "38%", "30%", "75%"),
    rg("gFace", [(0, "#ffffff"), (.7, "#fffbef"), (1, "#f3e3c0")], "42%", "38%", "70%"),
    rg("gBrass", [(0, "#fff3b0"), (.5, "#f2c14e"), (1, "#c98e1a")], "38%", "32%", "75%"),
    lg("gGlass", [(0, "#fff6e0"), (1, "#f0dcb8")]),
    rg("gMouse", [(0, "#efe8fb"), (.55, "#b9a9d6"), (1, "#8a78b0")], "38%", "30%", "75%"),
    rg("gMEar", [(0, "#d9cdf0"), (1, "#9a88c2")], "40%", "35%", "70%"),
    rg("gMEarIn", [(0, "#ffd6df"), (1, "#ff9fb4")], "45%", "40%", "70%"),
    rg("gMBelly", [(0, "#ffffff"), (1, "#efe6f7")], "45%", "35%", "70%"),
    rg("gMNose", [(0, "#ffc4d2"), (1, "#ff6f91")], "35%", "30%", "70%"),
    rg("gChime", [(0, "#fff8c8"), (.5, "#ffd84a88"), (1, "#ffc04a00")], "50%", "50%", "50%"),
])

# clock geometry (scene coords), filled by clock()
G = {}

def clock(cx, base_y):
    """Tall pendulum clock: plinth with mouse-hole arch, case with glass + pendulum, round dome head with a big face."""
    face_y = base_y - 680; R = 122
    case_top = face_y + 100
    G.update(cx=cx, base=base_y, face_y=face_y, R=R, dome_top=face_y - R - 34, case_top=case_top,
             pend_pivot=(cx, case_top + 26), hole=(cx, base_y - 6))
    nums = {12: "12", 3: "3", 6: "6", 9: "9"}
    ticks = "".join(f'<circle cx="{cx+92*math.sin(a*math.pi/6):.1f}" cy="{face_y-92*math.cos(a*math.pi/6):.1f}" r="{7 if a%3==0 else 5}" fill="{"#e8434f" if a%3==0 else "#b9895a"}"/>' for a in range(12) if a % 3)
    numt = "".join(f'<text x="{cx+86*math.sin(a*math.pi/6):.1f}" y="{face_y-86*math.cos(a*math.pi/6)+16:.1f}" font-family="Baloo2" font-weight="800" font-size="{46 if a==0 else 40}" fill="#4a2f3d" text-anchor="middle">{s}</text>' for a, s in ((0, "12"), (3, "3"), (6, "6"), (9, "9")))
    pp = G["pend_pivot"]
    pend = (f'<g id="pend"><path d="M{pp[0]},{pp[1]} L{pp[0]},{pp[1]+330}" stroke="url(#gBrass)" stroke-width="12" stroke-linecap="round"/>'
            f'<circle cx="{pp[0]}" cy="{pp[1]+352}" r="40" fill="url(#gBrass)"/><circle cx="{pp[0]-12}" cy="{pp[1]+340}" r="11" fill="#fffbe0" opacity=".8"/></g>')
    return (
        f'<ellipse cx="{cx}" cy="{base_y+8}" rx="150" ry="22" fill="#7a4e6b" opacity=".28"/>'
        # plinth with the mouse-hole arch (Chunmun's home)
        f'<rect x="{cx-112}" y="{base_y-96}" width="224" height="100" rx="26" fill="url(#gCase)"/>'
        f'<path d="M{cx-38},{base_y-2} L{cx-38},{base_y-40} A38,38 0 0 1 {cx+38},{base_y-40} L{cx+38},{base_y-2}Z" fill="#4a2f3d"/>'
        f'<path d="M{cx-30},{base_y-2} L{cx-30},{base_y-38} A30,30 0 0 1 {cx+30},{base_y-38} L{cx+30},{base_y-2}Z" fill="#5e3b4e"/>'
        # case
        f'<rect x="{cx-86}" y="{case_top}" width="172" height="{base_y-96-case_top+6}" rx="30" fill="url(#gCase)"/>'
        f'<rect x="{cx-62}" y="{case_top+20}" width="124" height="{base_y-96-case_top-36}" rx="54" fill="url(#gGlass)"/>'
        f'<g id="pendbox"><g clip-path="url(#clipGlass)">{pend}</g></g>'
        f'<rect x="{cx-50}" y="{case_top+34}" width="18" height="{base_y-96-case_top-120}" rx="9" fill="#ffffff" opacity=".35"/>'
        f'<g id="dots">' + "".join(f'<circle id="dot{k}" cx="{cx-26+52*k}" cy="{base_y-140}" r="17" fill="#e8434f" opacity="0"/>' for k in range(2)) + '</g>'
        # head: dome + face
        f'<g filter="url(#f3d)"><circle cx="{cx}" cy="{face_y}" r="{R+30}" fill="url(#gDome)"/>'
        f'<path d="M{cx-58},{face_y-R-18} Q{cx},{face_y-R-64} {cx+58},{face_y-R-18}Z" fill="url(#gDome)"/><circle cx="{cx}" cy="{face_y-R-48}" r="14" fill="url(#gBrass)"/></g>'
        f'<circle cx="{cx}" cy="{face_y}" r="{R+8}" fill="url(#gBrass)"/><circle cx="{cx}" cy="{face_y}" r="{R-4}" fill="url(#gFace)"/>'
        f'{ticks}{numt}'
        f'<g id="hHour"><path d="M{cx},{face_y} L{cx},{face_y-50}" stroke="#4a2f3d" stroke-width="14" stroke-linecap="round"/></g>'
        f'<g id="hMin"><path d="M{cx},{face_y} L{cx},{face_y-80}" stroke="#e8434f" stroke-width="9" stroke-linecap="round"/></g>'
        f'<circle cx="{cx}" cy="{face_y}" r="11" fill="#4a2f3d"/>'
        f'<ellipse cx="{cx-56}" cy="{face_y-70}" rx="38" ry="16" fill="#ffffff" opacity=".55" transform="rotate(-30 {cx-56} {face_y-70})"/>'
        # chime burst ring (animated)
        f'<g id="chime" opacity="0"><circle cx="{cx}" cy="{face_y}" r="{R+60}" fill="url(#gChime)"/>'
        f'<circle id="chring" cx="{cx}" cy="{face_y}" r="{R+20}" fill="none" stroke="#ffd23f" stroke-width="12"/></g>'
    )

def clip_defs():
    cx, ct, b = G["cx"], G["case_top"], G["base"]
    return f'<clipPath id="clipGlass"><rect x="{cx-62}" y="{ct+20}" width="124" height="{b-96-ct-36}" rx="54"/></clipPath>'

def mouse():
    """Chunmun: tiny round lilac-grey mouse, front-facing, big pink ears, glossy eyes, pink nose, curly tail, feet at y=0.
    Rig: #mo-body (squash), #mo-earL/#mo-earR (pivots -34 -92 / 34 -92), #mo-eyes / #mo-happy, #mo-smile / #mo-o, #mo-tail, #mo-armL/#mo-armR (wave)."""
    return (
        '<ellipse cx="0" cy="4" rx="46" ry="9" fill="#7a4e6b" opacity=".3"/>'
        '<g id="mo-tail"><path d="M30,-20 C70,-20 78,-60 56,-70 C40,-76 36,-56 50,-54" stroke="#c79bb6" stroke-width="8" fill="none" stroke-linecap="round"/></g>'
        '<g id="mo-body">'
        '<ellipse cx="-18" cy="-4" rx="16" ry="9" fill="#ffb3c1"/><ellipse cx="18" cy="-4" rx="16" ry="9" fill="#ffb3c1"/>'
        '<ellipse cx="0" cy="-36" rx="40" ry="36" fill="url(#gMouse)"/><ellipse cx="0" cy="-30" rx="24" ry="22" fill="url(#gMBelly)"/>'
        '<g id="mo-armL"><ellipse cx="-36" cy="-42" rx="9" ry="15" fill="url(#gMouse)" transform="rotate(25 -36 -42)"/></g>'
        '<g id="mo-armR"><ellipse cx="36" cy="-42" rx="9" ry="15" fill="url(#gMouse)" transform="rotate(-25 36 -42)"/></g>'
        '<g id="mo-head">'
        '<g id="mo-earL"><circle cx="-38" cy="-118" r="28" fill="url(#gMEar)"/><circle cx="-37" cy="-116" r="18" fill="url(#gMEarIn)"/></g>'
        '<g id="mo-earR"><circle cx="38" cy="-118" r="28" fill="url(#gMEar)"/><circle cx="37" cy="-116" r="18" fill="url(#gMEarIn)"/></g>'
        '<ellipse cx="0" cy="-88" rx="44" ry="38" fill="url(#gMouse)"/>'
        '<ellipse cx="-16" cy="-108" rx="18" ry="9" fill="#ffffff" opacity=".45"/>'
        '<g id="mo-eyes"><ellipse cx="-16" cy="-94" rx="10" ry="12" fill="#2a1a2e"/><ellipse cx="16" cy="-94" rx="10" ry="12" fill="#2a1a2e"/>'
        '<circle cx="-12" cy="-99" r="4" fill="#fff"/><circle cx="20" cy="-99" r="4" fill="#fff"/><circle cx="-18" cy="-89" r="2" fill="#fff"/><circle cx="14" cy="-89" r="2" fill="#fff"/></g>'
        '<g id="mo-happy" opacity="0"><path d="M-26,-92 q10,-12 20,0 M6,-92 q10,-12 20,0" stroke="#2a1a2e" stroke-width="5" fill="none" stroke-linecap="round"/></g>'
        '<ellipse cx="-28" cy="-76" rx="9" ry="5" fill="#ff9eae" opacity=".7"/><ellipse cx="28" cy="-76" rx="9" ry="5" fill="#ff9eae" opacity=".7"/>'
        '<path d="M-10,-78 l-30,-6 M-10,-74 l-30,4 M10,-78 l30,-6 M10,-74 l30,4" stroke="#8a78b0" stroke-width="2.5" stroke-linecap="round" opacity=".8"/>'
        '<ellipse cx="0" cy="-80" rx="8" ry="6" fill="url(#gMNose)"/>'
        '<path id="mo-smile" d="M-8,-70 q4,6 8,0 q4,6 8,0" stroke="#7a2140" stroke-width="3" fill="none" stroke-linecap="round"/>'
        '<g id="mo-o" opacity="0"><ellipse cx="0" cy="-66" rx="6" ry="7" fill="#7a1838"/></g>'
        '</g></g>'
    )
