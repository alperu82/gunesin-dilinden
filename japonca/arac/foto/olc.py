"""Bir kanjinin çizgi konumlarını ölçer (Noto Sans CJK JP Bold, 504 px, 600x600 tuval, merkez 300,318).
Kullanım: python3 -I olc.py 当   → her 12 px satırda koyu aralıklar. Sahne bu ölçülere göre kurulur."""
import sys,asyncio
from playwright.async_api import async_playwright
from PIL import Image
k=sys.argv[1]
H=f'<html><head><meta charset="utf-8"></head><body style="margin:0;background:#fff"><svg viewBox="0 0 600 600" width="600" height="600"><text x="300" y="318" text-anchor="middle" dominant-baseline="central" font-size="504" font-weight="700" style="font-family:\'Noto Sans CJK JP\'" fill="#000">{k}</text></svg></body></html>'
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={"width":600,"height":600});await pg.set_content(H);await pg.wait_for_timeout(300);await pg.screenshot(path="/tmp/olc.png");await b.close()
asyncio.run(m())
im=Image.open("/tmp/olc.png").convert("L");px=im.load()
for y in range(40,600,12):
    r=[];x=0
    while x<600:
        if px[x,y]<128:
            s=x
            while x<600 and px[x,y]<128:x+=1
            r.append((s,x-1))
        x+=1
    if r:print(y,r)
