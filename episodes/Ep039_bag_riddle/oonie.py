"""NEW character ऊनी / Oonie the lamb (Ep14) — soft-3D glossy, front-facing, chibi, no outlines.
Head centred at (0,0); wool cloud radius ~150; body below (y 120..300) is meant to sit behind the bush.
Rig ids: #oonie (whole), #l-head, #l-earL / #l-earR (flop, pivots -96 -8 / 96 -8), #l-smile / #l-mouth (talk),
#l-eyes / #l-happy (closed happy eyes), #l-shake (wrap for the 'झट-झट' shake)."""
import math

def rg(id_, stops, cx="38%", cy="30%", r="75%"):
    return f'<radialGradient id="{id_}" cx="{cx}" cy="{cy}" r="{r}">' + "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops) + '</radialGradient>'

DEFS = "".join([
    rg("gWool", [(0, "#8a8fb8"), (.45, "#4a4f72"), (1, "#262a42")]),
    rg("gWool2", [(0, "#7d82ab"), (.5, "#3f4363"), (1, "#23273d")]),
    rg("gLFace", [(0, "#fffaf2"), (.55, "#f6e4cc"), (1, "#dfc3a2")], "40%", "32%", "75%"),
    rg("gLEarIn", [(0, "#ffd0dc"), (1, "#ff9db3")], "45%", "40%", "70%"),
    rg("gHoof", [(0, "#8a6049"), (1, "#3a2419")]),
    rg("gSack", [(0, "#fbe6c2"), (.55, "#e2bb85"), (1, "#b88a52")], "36%", "28%", "80%"),
    rg("gPuff", [(0, "#9aa0c8"), (.5, "#555a80"), (1, "#2c3050")]),
])

def puff(x, y, r, g="gWool"):
    return (f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="url(#{g})"/>'
            f'<ellipse cx="{x - r*.32:.0f}" cy="{y - r*.38:.0f}" rx="{r*.3:.0f}" ry="{r*.18:.0f}" fill="#cfe3f5" opacity=".35"/>')

def eyes(x, y, r=16):
    return "".join(f'<g class="lpup"><ellipse cx="{sx*x}" cy="{y}" rx="{r}" ry="{r*1.28:.1f}" fill="#2a1f3d"/>'
                   f'<circle cx="{sx*x+r*.35:.1f}" cy="{y-r*.45:.1f}" r="{r*.4:.1f}" fill="#fff"/>'
                   f'<circle cx="{sx*x-r*.3:.1f}" cy="{y+r*.38:.1f}" r="{r*.17:.1f}" fill="#fff"/></g>' for sx in (-1, 1))

def oonie():
    # body (wool cloud) — mostly hidden behind the bush
    body = "".join(puff(x, y, r, "gWool2") for x, y, r in
                   [(-120, 200, 70), (120, 200, 70), (-60, 250, 80), (60, 250, 80), (0, 180, 90), (-140, 280, 60), (140, 280, 60)])
    legs = "".join(f'<rect x="{x-18}" y="300" width="36" height="70" rx="16" fill="url(#gLFace)"/><ellipse cx="{x}" cy="368" rx="22" ry="14" fill="url(#gHoof)"/>' for x in (-60, 60))
    ring = "".join(puff(math.cos(a) * 112, math.sin(a) * 100 - 6, 54 if i % 2 else 48) for i, a in enumerate([math.radians(d) for d in range(0, 360, 30)]))
    earL = ('<g id="l-earL"><path d="M-110,-20 C-180,-50 -236,-10 -226,28 C-196,48 -146,36 -106,14Z" fill="url(#gLFace)"/>'
            '<path d="M-130,-8 C-176,-26 -212,-4 -206,20 C-184,30 -152,22 -128,8Z" fill="url(#gLEarIn)"/></g>')
    earR = earL.replace('id="l-earL"', 'id="l-earR"').replace('<path d="M', '<path transform="scale(-1,1)" d="M')
    face = '<ellipse cx="0" cy="22" rx="80" ry="88" fill="url(#gLFace)"/><ellipse cx="-30" cy="-26" rx="26" ry="12" fill="#fff" opacity=".6"/>'
    fringe = "".join(puff(x, y, r) for x, y, r in [(-44, -64, 30), (44, -64, 30), (0, -80, 36)])
    happy = ('<g id="l-happy" opacity="0" stroke="#2a1f3d" stroke-width="7" fill="none" stroke-linecap="round">'
             '<path d="M-48,14 q16,-18 32,0"/><path d="M16,14 q16,-18 32,0"/></g>')
    blush = '<ellipse cx="-54" cy="46" rx="18" ry="11" fill="#ff9db3" opacity=".6"/><ellipse cx="54" cy="46" rx="18" ry="11" fill="#ff9db3" opacity=".6"/>'
    nose = '<path d="M-12,48 C-12,40 0,40 0,48 C0,40 12,40 12,48 C12,56 0,62 0,64 C0,62 -12,56 -12,48Z" fill="#ff8aa6"/>'
    smile = '<path id="l-smile" d="M-22,78 q11,12 22,0 q11,12 22,0" stroke="#7a2140" stroke-width="5" fill="none" stroke-linecap="round"/>'
    mouth = ('<g id="l-mouth" opacity="0"><ellipse cx="0" cy="82" rx="16" ry="14" fill="#7a2140"/>'
             '<ellipse cx="0" cy="88" rx="9" ry="5" fill="#ff8aa6"/></g>')
    head = (f'<g id="l-head">{ring}{earL}{earR}{face}{fringe}<g id="l-eyes">{eyes(32, 14)}</g>{happy}{blush}{nose}{smile}{mouth}</g>')
    return f'<g id="oonie"><g id="l-shake">{legs}{body}{head}</g></g>'

def sack(n):
    """Cloth wool bag (थैला) with wool puffs peeking out of the cinched top. Base centred at (0,0) bottom."""
    return (f'<g class="sack" id="sack{n}">'
            '<ellipse cx="0" cy="4" rx="74" ry="14" fill="#1c2340" opacity=".18"/>'
            '<path d="M-62,0 C-80,-40 -70,-110 -40,-130 L40,-130 C70,-110 80,-40 62,0Z" fill="url(#gSack)"/>'
            '<path d="M-40,-130 C-30,-146 30,-146 40,-130" fill="#d9a868"/>'
            '<rect x="-44" y="-138" width="88" height="14" rx="7" fill="#ff8a3d"/>'
            + puff(-22, -152, 24, "gPuff") + puff(16, -158, 28, "gPuff") +
            '<ellipse cx="-30" cy="-90" rx="14" ry="30" fill="#fff" opacity=".28"/></g>')

def sheet():
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 900" width="1080" height="900"><defs>{DEFS}</defs>'
            '<rect width="1080" height="900" fill="#e9f2fb"/>'
            f'<g transform="translate(330,380)">{oonie()}</g>'
            f'<g transform="translate(760,700)">{sack(1)}</g><g transform="translate(940,700)">{sack(2)}</g></svg>')

if __name__ == "__main__":
    open("/home/claude/ep14/oonie_sheet.svg", "w").write(sheet())
