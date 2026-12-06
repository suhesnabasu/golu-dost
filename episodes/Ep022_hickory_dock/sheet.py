import sys; sys.path.insert(0,'.'); import props22 as P
c = P.clock(300, 900)
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 960" width="800" height="960"><defs>{P.DEFS}{P.clip_defs()}<filter id="f3d"><feOffset/></filter></defs>
<rect width="800" height="960" fill="#fff1d6"/>{c}
<g transform="translate(620,500) scale(2)">{P.mouse()}</g><g transform="translate(300,{P.G['dome_top']}) scale(.9)">{P.mouse()}</g></svg>'''
html=f'<html><head><style>@font-face{{font-family:Baloo2;src:url(/home/claude/ep22proj/assets/fonts/baloo-2-latin-800-normal.woff2)}}body{{margin:0}}</style></head><body>{svg}</body></html>'
open('/tmp/sheet.html','w').write(html)
