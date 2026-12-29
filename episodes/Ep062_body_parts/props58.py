"""Ep58 props (glossy soft-3D, no outlines, local origin = bottom centre on the ground, drawn FACING RIGHT).
cycle(), scooter(), heli(), haystack(), bellribbon(), defs DEFS."""

def _rg(id_, stops, cx="40%", cy="30%", r="80%"):
    return f'<radialGradient id="{id_}" cx="{cx}" cy="{cy}" r="{r}">' + "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops) + '</radialGradient>'
def _lg(id_, stops, x2=0, y2=1):
    return f'<linearGradient id="{id_}" x1="0" y1="0" x2="{x2}" y2="{y2}">' + "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops) + '</linearGradient>'

DEFS = "".join([
    _rg("gTyre", [(0, "#5a5a6e"), (.7, "#34344a"), (1, "#1e1e2e")], "40%", "35%", "70%"),
    _rg("gHub", [(0, "#ffffff"), (.6, "#dfe6f2"), (1, "#9aa8c0")], "38%", "30%", "75%"),
    _lg("gFrameR", [(0, "#ff8a7a"), (.5, "#ff4d4d"), (1, "#c22a2a")]),
    _rg("gBell", [(0, "#fff7c0"), (.5, "#ffd23f"), (1, "#d99a00")], "35%", "30%", "75%"),
    _rg("gSeat", [(0, "#8a6a5a"), (.6, "#5a3f34"), (1, "#3a2620")], "40%", "30%", "80%"),
    _rg("gScoot", [(0, "#c8f6ff"), (.45, "#4fc8e8"), (1, "#1f86b8")], "36%", "28%", "80%"),
    _rg("gScootD", [(0, "#ffffff"), (.6, "#f0f4fa"), (1, "#c9d4e6")], "36%", "28%", "80%"),
    _rg("gLamp", [(0, "#ffffff"), (.5, "#fff4b8"), (1, "#ffc93c")], "40%", "35%", "70%"),
    _rg("gHeli", [(0, "#fff3a8"), (.45, "#ffb52e"), (1, "#e8740c")], "36%", "28%", "80%"),
    _rg("gHeliW", [(0, "#eaf8ff"), (.6, "#9fdcff"), (1, "#5aa8e0")], "35%", "30%", "75%"),
    _rg("gHay", [(0, "#fff0a8"), (.5, "#f2c95a"), (1, "#c9922e")], "40%", "25%", "85%"),
    _rg("gRib", [(0, "#ff8a8a"), (.5, "#ee3b4a"), (1, "#b81e30")], "38%", "30%", "80%"),
])

def wheel(x, y, r, spin_id=None):
    sp = "".join(f'<path d="M0,0 L{r*.72*__import__("math").cos(a*0.5236):.1f},{r*.72*__import__("math").sin(a*0.5236):.1f}" stroke="#e6ecf6" stroke-width="3"/>' for a in range(0, 12, 2))
    sid = f' id="{spin_id}"' if spin_id else ''
    return (f'<g transform="translate({x},{y})"><circle r="{r}" fill="url(#gTyre)"/><circle r="{r*.78:.1f}" fill="#4a4a60"/>'
            f'<g{sid}>{sp}<circle r="{r*.2:.1f}" fill="url(#gHub)"/></g>'
            f'<ellipse cx="{-r*.35:.1f}" cy="{-r*.55:.1f}" rx="{r*.3:.1f}" ry="{r*.12:.1f}" fill="#fff" opacity=".35" transform="rotate(-30 {-r*.35:.1f} {-r*.55:.1f})"/></g>')

def cycle(p="cy"):
    """bicycle facing right ~250 wide x 175 tall; front wheel at +74, rear at -74, bell on the handlebar."""
    r = 46; wy = -r
    tube = lambda d, w=13: f'<path d="{d}" stroke="url(#gFrameR)" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    return (f'<ellipse cx="0" cy="4" rx="130" ry="12" fill="#5a4a2a" opacity=".22"/>'
            + wheel(-74, wy, r, f"{p}w1") + wheel(74, wy, r, f"{p}w2") +
            tube(f"M-74,{wy} L-26,-128 L52,-128 L74,{wy}") + tube(f"M-74,{wy} L4,{wy} L-26,-128") + tube(f"M4,{wy} L52,-128") +
            tube("M-26,-128 L-34,-150", 10) + tube("M52,-128 L60,-168", 11) +
            '<ellipse cx="-38" cy="-154" rx="30" ry="11" fill="url(#gSeat)"/>'
            '<path d="M42,-172 Q62,-182 84,-170" stroke="#3a3a50" stroke-width="10" fill="none" stroke-linecap="round"/>'
            '<rect x="78" y="-178" width="22" height="14" rx="7" fill="#3a3a50"/>'
            f'<g id="{p}bell"><circle cx="44" cy="-188" r="16" fill="url(#gBell)"/><rect x="40" y="-206" width="8" height="6" rx="2" fill="#d99a00"/><ellipse cx="39" cy="-194" rx="4" ry="6" fill="#fff" opacity=".6"/></g>'
            '<path d="M70,-168 h26 l-4,26 h-20Z" fill="#f7e0b0" opacity=".0"/>'
            '<circle cx="4" cy="-46" r="9" fill="#3a3a50"/><path d="M4,-46 l14,10" stroke="#3a3a50" stroke-width="6" stroke-linecap="round"/>')

def scooter(p="sc"):
    """scooter facing right ~270 wide x 200 tall: rounded rear body, seat, front shield with a round headlight + mirror, small wheels."""
    return (f'<ellipse cx="0" cy="4" rx="140" ry="12" fill="#5a4a2a" opacity=".22"/>'
            + wheel(-80, -30, 30, f"{p}w1") + wheel(88, -30, 30, f"{p}w2") +
            '<path d="M-130,-70 Q-136,-130 -70,-136 L10,-136 Q20,-96 40,-60 L50,-44 L-120,-44 Q-132,-52 -130,-70Z" fill="url(#gScoot)"/>'
            '<path d="M-120,-60 Q-40,-56 40,-60" stroke="#ffffff" stroke-width="5" fill="none" opacity=".55"/>'
            '<path d="M-60,-44 L60,-44 L70,-28 L-50,-28Z" fill="#2f6f95"/>'
            '<ellipse cx="-58" cy="-146" rx="62" ry="15" fill="url(#gSeat)"/>'
            '<path d="M40,-60 Q66,-150 92,-178 L112,-174 Q96,-120 104,-46 L90,-30 L50,-44Z" fill="url(#gScoot)"/>'
            '<path d="M96,-160 L100,-60" stroke="#ffffff" stroke-width="6" stroke-linecap="round" opacity=".5"/>'
            '<path d="M88,-182 L80,-210" stroke="#3a3a50" stroke-width="8" stroke-linecap="round"/>'
            '<path d="M70,-212 Q86,-220 110,-208" stroke="#3a3a50" stroke-width="9" fill="none" stroke-linecap="round"/>'
            f'<g id="{p}mir"><path d="M78,-214 L70,-234" stroke="#3a3a50" stroke-width="5" stroke-linecap="round"/><ellipse cx="68" cy="-242" rx="15" ry="11" fill="url(#gScootD)" stroke="#3a3a50" stroke-width="4"/></g>'
            f'<g id="{p}lamp"><circle cx="112" cy="-186" r="17" fill="#e2e8f2"/><circle cx="114" cy="-186" r="12" fill="url(#gLamp)"/><circle cx="110" cy="-190" r="4" fill="#fff"/></g>'
            f'<g id="{p}beam" opacity="0"><path d="M126,-186 L190,-210 L190,-162Z" fill="#fff6c0" opacity=".7"/></g>'
            '<path d="M70,-40 Q88,-74 110,-40" fill="url(#gScoot)"/>'
            '<path d="M-118,-40 Q-80,-78 -44,-40" fill="url(#gScoot)"/>'
            '<rect x="-150" y="-92" width="16" height="12" rx="5" fill="#ff6b6b"/>'
            '<path d="M-40,-28 l-10,26" stroke="#3a3a50" stroke-width="6" stroke-linecap="round" id="%sstand" opacity="0"/>' % p)

def heli(p="he"):
    """helicopter facing right ~340 wide x 190 tall (origin = bottom of the skids, centre of cabin)."""
    blades = (f'<g transform="translate(10,-176)"><ellipse cx="0" cy="0" rx="205" ry="26" fill="#cfd6e6" opacity=".45"/><g id="{p}rot"><path d="M-200,0 Q-100,-16 0,-6 Q100,-16 200,0 Q100,14 0,6 Q-100,14 -200,0Z" fill="#4a4a60"/>'
              '<ellipse cx="-150" cy="-3" rx="34" ry="5" fill="#8a8aa0"/></g>'
              '<rect x="-8" y="-4" width="16" height="22" rx="5" fill="#4a4a60"/><circle cx="0" cy="-4" r="9" fill="#6a6a80"/></g>')
    tail = (f'<path d="M-60,-110 L-200,-128 L-200,-112 L-60,-80Z" fill="url(#gHeli)"/>'
            f'<path d="M-200,-150 L-186,-150 L-178,-104 L-204,-104Z" fill="#e8740c"/>'
            f'<g transform="translate(-196,-136)"><g id="{p}trot"><ellipse rx="6" ry="34" fill="#4a4a60"/></g><circle r="6" fill="#6a6a80"/></g>')
    return (f'<ellipse cx="0" cy="4" rx="150" ry="10" fill="#5a4a2a" opacity="0"/>'
            '<path d="M-80,-6 H90 Q110,-6 116,-20" stroke="#4a4a60" stroke-width="9" fill="none" stroke-linecap="round"/>'
            '<path d="M-50,-6 L-40,-40 M50,-6 L42,-40" stroke="#4a4a60" stroke-width="8" stroke-linecap="round"/>'
            + tail +
            '<ellipse cx="10" cy="-92" rx="100" ry="62" fill="url(#gHeli)"/>'
            '<path d="M44,-140 Q112,-132 108,-80 L48,-80Z" fill="url(#gHeliW)"/>'
            '<rect x="-34" y="-128" width="46" height="36" rx="12" fill="url(#gHeliW)"/>'
            '<ellipse cx="-20" cy="-136" rx="44" ry="12" fill="#fff" opacity=".35"/>'
            '<path d="M-80,-70 Q10,-46 100,-70" stroke="#ffffff" stroke-width="6" fill="none" opacity=".6"/>'
            '<circle cx="-56" cy="-82" r="6" fill="#ff5a4e"/>' + blades)

def haystack():
    """big golden haystack, ~300 wide x 290 tall (origin bottom centre)."""
    strands = "".join(f'<path d="M{x},{y} q{6 if i%2 else -6},-22 {12 if i%2 else -12},-34" stroke="#d9a63e" stroke-width="4" fill="none" stroke-linecap="round" opacity=".8"/>'
                      for i, (x, y) in enumerate([(-110, -40), (-80, -120), (-40, -200), (10, -240), (60, -180), (100, -90), (-20, -90), (40, -60), (-60, -40), (80, -40), (0, -150)]))
    return ('<ellipse cx="0" cy="6" rx="170" ry="18" fill="#5a4a2a" opacity=".22"/>'
            '<path d="M-160,0 Q-170,-150 -60,-250 Q0,-300 60,-250 Q170,-150 160,0Z" fill="url(#gHay)"/>'
            '<path d="M-150,-60 Q0,-30 150,-60" stroke="#c9922e" stroke-width="6" fill="none" opacity=".5"/>'
            '<path d="M-120,-170 Q0,-140 120,-170" stroke="#c9922e" stroke-width="5" fill="none" opacity=".45"/>'
            + strands +
            '<ellipse cx="-50" cy="-210" rx="40" ry="16" fill="#fff8d0" opacity=".45" transform="rotate(-30 -50 -210)"/>'
            '<path d="M-12,-288 l-6,-26 M0,-292 l2,-30 M12,-288 l10,-22" stroke="#e8b84a" stroke-width="5" stroke-linecap="round"/>')

def bellribbon():
    """red ribbon bow with a little golden bell hanging under it (origin = bow centre)."""
    return ('<path d="M0,0 C-20,-26 -54,-24 -50,0 C-54,24 -20,26 0,0Z" fill="url(#gRib)"/>'
            '<path d="M0,0 C20,-26 54,-24 50,0 C54,24 20,26 0,0Z" fill="url(#gRib)"/>'
            '<path d="M-4,4 L-18,40 L-8,36 L-2,46Z M4,4 L18,40 L8,36 L2,46Z" fill="#d82a3c"/>'
            '<circle r="10" fill="#ff5a6a"/><ellipse cx="-30" cy="-8" rx="10" ry="5" fill="#fff" opacity=".4"/>'
            '<path d="M0,8 V22" stroke="#d99a00" stroke-width="3"/>'
            '<path d="M-16,46 Q-16,22 0,22 Q16,22 16,46Z" fill="url(#gBell)"/><rect x="-19" y="44" width="38" height="7" rx="3.5" fill="#d99a00"/>'
            '<circle cx="0" cy="54" r="5" fill="#b87a00"/><ellipse cx="-6" cy="30" rx="4" ry="7" fill="#fff" opacity=".6"/>')
