import sys; from playwright.sync_api import sync_playwright; from PIL import Image; import io
out=sys.argv[1]; box=tuple(int(x) for x in sys.argv[2].split(',')); ts=[float(x) for x in sys.argv[3:]]
with sync_playwright() as p:
    b=p.chromium.launch(args=["--allow-file-access-from-files"]); pg=b.new_page(viewport={"width":1080,"height":1920})
    pg.goto("file:///home/claude/golu_ep70/ep/index.html"); pg.wait_for_timeout(800); ims=[]
    for t in ts:
        pg.evaluate(f"void window.__timelines.main.seek({t},false)"); ims.append(Image.open(io.BytesIO(pg.screenshot())).convert("RGB").crop(box))
    b.close()
w,h=ims[0].size; cols=min(4,len(ims)); rows=-(-len(ims)//cols); S=Image.new("RGB",(w*cols,h*rows))
for i,im in enumerate(ims): S.paste(im,((i%cols)*w,(i//cols)*h))
S.save(out,quality=88)
