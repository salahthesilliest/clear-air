from playwright.sync_api import sync_playwright
from PIL import Image
import io,os
O='/tmp/gt/website/site/img/';I=[]
with sync_playwright() as p:
    B=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--allow-file-access-from-files']);g=B.new_page(viewport={'width':520,'height':900});g.on('pageerror',lambda e:print('ERR',str(e)[:300]));g.goto('file:///home/claude/film3d/sprites.html');g.wait_for_timeout(1500)
    n=g.evaluate('N')
    for i in range(n):
        g.evaluate('([i,a,b])=>draw(i,a,b)',[i,-.42 if i%2 else .42,.12]);im=Image.open(io.BytesIO(g.locator('canvas').screenshot(omit_background=True))).convert('RGBA');im=im.crop(im.getbbox());h=430;im=im.resize((round(im.width*h/im.height),h),Image.LANCZOS);I.append(im)
    B.close()
w=max(i.width for i in I)+6;S=Image.new('RGBA',(w*len(I),434),(0,0,0,0))
for k,i in enumerate(I):S.paste(i,(k*w+(w-i.width)//2,2))
S.save(O+'vapes.webp',quality=86,method=6);print(S.size,w,[i.width for i in I],os.path.getsize(O+'vapes.webp'));B=Image.new('RGB',S.size,'#BFE3FA');B.paste(S,(0,0),S);B.save('/tmp/vp.png')
