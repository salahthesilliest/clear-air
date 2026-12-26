from T import *
from PIL import Image
ims=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    def m(D): D.pop('v11',None)
    for l,w,h in(('en',393,852),('ar',393,852),('fr',1280,800)):
        g=page(b,l,'light',0,w,h,mut=m);g.wait_for_timeout(3000)
        def s():g.screenshot(path='/tmp/w.png');ims.append(Image.open('/tmp/w.png').convert('RGB').resize((int(w*600/h),600)))
        s();print(l,'news',g.evaluate("!!document.querySelector('#wn')"),g.evaluate("[NB.S.v11,typeof NIMBO_APP]"))
        for k in range(12):
            if not g.evaluate("!!document.querySelector('#wn')"):break
            g.evaluate("(()=>{const x=document.querySelector('#wn');const b=[...x.querySelectorAll('button')].filter(b=>b.offsetParent);const n=b.find(b=>/btn/.test(b.className))||b[b.length-1];n.click()})()");g.wait_for_timeout(700)
        g.wait_for_timeout(1200);s()
        for n in('settings','reminders','widgets'):
            g.evaluate("n=>{while(NB.STACK.length)NB.STACK.pop().el.remove();NB.push(n)}",n);g.wait_for_timeout(700);s()
    print(E)
W=max(sum(i.width+6 for i in ims[k:k+5]) for k in(0,5,10));o=Image.new('RGB',(W,3*606),'#888')
for r in range(3):
    x=0
    for i in ims[r*5:r*5+5]:o.paste(i,(x,r*606));x+=i.width+6
o.save('web.png');print(o.size)
