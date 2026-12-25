from playwright.sync_api import sync_playwright
from PIL import Image
T={'en':('Quit vaping,<br>one wait at a time.','For iPhone and Apple Watch'),'fr':('Arrête la vape,<br>une attente à la fois.','Pour iPhone et Apple Watch'),'es':('Deja el vapeo,<br>espera a espera.','Para iPhone y Apple Watch'),'ar':('اترك الفيب،<br>خطوة بخطوة.','للآيفون وساعة آبل')}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for l,(h,s) in T.items():
        g=b.new_page(viewport={'width':1200,'height':630});g.goto('http://127.0.0.1:8099/'+('' if l=='en' else l+'/'));g.wait_for_timeout(700)
        g.evaluate("""([h,s,l])=>{const d=document.createElement('div'),ar=l==='ar';d.id='SH';d.dir=ar?'rtl':'ltr';d.innerHTML=`<svg viewBox="0 0 1200 630" style="position:absolute;inset:0;width:1200px;height:630px"><defs><linearGradient id="sg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4FA9EC"/><stop offset="1" stop-color="#CDEBFD"/></linearGradient></defs><rect width="1200" height="630" fill="url(#sg)"/><g transform="${ar?'translate(1200 0) scale(-1 1)':''}"><circle cx="1010" cy="210" r="250" fill="#FFE08A" opacity=".95"/><g fill="#fff" opacity=".45"><circle cx="60" cy="600" r="130"/><circle cx="250" cy="640" r="150"/><circle cx="470" cy="620" r="130"/><circle cx="660" cy="650" r="150"/><circle cx="880" cy="630" r="150"/><circle cx="1110" cy="600" r="150"/></g><g fill="#fff"><circle cx="130" cy="680" r="120"/><circle cx="360" cy="700" r="140"/><circle cx="600" cy="700" r="130"/><circle cx="830" cy="700" r="150"/><circle cx="1070" cy="690" r="150"/></g></g></svg>
<div style="position:absolute;inset-inline-start:64px;top:${ar?84:92}px;width:600px;color:#0F2B33;text-align:start"><div style="font:700 ${148}px/1 U,UA;letter-spacing:-.065em" dir="ltr" class="wm">Nimbo</div><div style="font:700 ${ar?50:l==='en'?45:42}px/${ar?1.45:1.18} U,UA;letter-spacing:${ar?0:'-.05em'};margin-top:26px">${h}</div><div style="font:600 27px/1.3 D,DA;margin-top:24px">${s}</div></div>
<div style="position:absolute;${ar?'left:-22px':'right:92px'};bottom:20px;width:${ar?500:528}px">${cloud('cheer',600,false,false,{skin:'classic',eyes:'shades',hand:'matcha',feet:'chunky'})}</div>`;
 d.style.cssText='position:fixed;inset:0;z-index:999999;overflow:hidden;background:#8cf';document.body.append(d);d.querySelectorAll('div>svg').forEach(e=>{if(e.parentNode.id!=='SH'){e.style.width='100%';e.style.height='auto';e.style.overflow='visible'}});if(ar)d.querySelector('.wm').style.textAlign='right'}""",[h,s,l]);g.wait_for_timeout(500);g.screenshot(path=f'/tmp/sh-{l}.png');Image.open(f'/tmp/sh-{l}.png').convert('RGB').save(f'/tmp/gt/website/site/img/nimbo-share-{l}.jpg',quality=88,optimize=True);g.close()
    b.close()
S=Image.new('RGB',(1210,640),'#888')
for i,l in enumerate(T):S.paste(Image.open(f'/tmp/sh-{l}.png').convert('RGB').resize((600,315)),(i%2*606,i//2*321))
S.save('/tmp/shs.png')
