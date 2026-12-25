from playwright.sync_api import sync_playwright
from PIL import Image
import io
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for l in('en','fr','es','ar'):
        g=b.new_page(viewport={'width':402,'height':874},device_scale_factor=2,is_mobile=True,has_touch=True);g.goto('http://127.0.0.1:8099/'+('' if l=='en' else l+'/'));g.wait_for_timeout(900)
        g.evaluate("""()=>{const e=document.querySelector('.m3 .bre'),w=document.createElement('div');w.className='mob';w.innerHTML='<section class="m3" style="padding:0!important;position:fixed;inset:0;z-index:99999;margin:0"></section>';e.demo();w.firstChild.append(e);document.body.append(w);e.style.cssText='margin:0;border-radius:0;height:874px';e.querySelector('.bsc').style.height='488px';e.querySelector('.bcu').style.cssText='top:76px;font-size:32px!important';const n=e.querySelector('.bnb');n.style.cssText+=';width:230px;height:230px;margin-left:-115px;bottom:44px';const q=e.querySelector('.bpn');q.style.cssText='height:386px;padding:24px 20px 34px;justify-content:space-between'}""")
        g.wait_for_timeout(1200);im=Image.open(io.BytesIO(g.screenshot())).convert('RGB');print(l,im.size);im.save(f'/tmp/calm-{l}.png');im.resize((804,1748)).save(f'/home/claude/web/shotsd/calm-{l}.webp',quality=88,method=5);g.close()
    b.close()
S=Image.new('RGB',(4*412,874),'#888')
for i,l in enumerate(('en','fr','es','ar')):S.paste(Image.open(f'/tmp/calm-{l}.png').resize((402,874)),(i*412,0))
S.save('/tmp/calms.png')
