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

