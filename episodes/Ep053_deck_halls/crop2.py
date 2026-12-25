import sys; from playwright.sync_api import sync_playwright; from PIL import Image; import io
out=sys.argv[1]; ts=[float(x) for x in sys.argv[2:]]
with sync_playwright() as p:
    b=p.chromium.launch(args=["--allow-file-access-from-files"]); pg=b.new_page(viewport={"width":1080,"height":1920})
    pg.goto("file:///home/claude/ep53/ep/index.html"); pg.wait_for_timeout(800); ims=[]
    for t in ts:
        pg.evaluate(f"void window.__timelines.main.seek({t},false)"); ims.append(Image.open(io.BytesIO(pg.screenshot())).convert("RGB").crop((0,700,1080,1700)).resize((432,400)))
    b.close()
S=Image.new("RGB",(432*len(ims),400))
for i,im in enumerate(ims): S.paste(im,(i*432,0))
S.save(out,quality=88)
