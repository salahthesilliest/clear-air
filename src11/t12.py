from T import *
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);ims=[]
    ST="()=>{const c=NB.calc(),l=c.last;return [NB.S.logs.length,l.puffs,c.todayN,JSON.parse(localStorage.clearair).logs.length]}"
    KILL="const e=document.createElement('style');e.textContent='#cel{display:none!important}';document.head.append(e);setInterval(()=>document.querySelector('#cel').classList.remove('on'),100)"
    for lang in('en','ar'):
        pg=page(b,lang,'light',9);pg.evaluate(KILL);st=lambda:pg.evaluate(ST)
        def ev(j,w=900):pg.evaluate(j);pg.wait_for_timeout(w)
        def shot():pg.screenshot(path='/tmp/s.png');ims.append(Image.open('/tmp/s.png').convert('RGB').resize((393,852)))
        n0=st();ev("document.querySelector('#hld')._auto()",2300);print(lang,'start',n0,'held',st());shot()
        ev("document.querySelector('#scrim').click()",700);print(' dismissed',st(),pg.inner_text('#toast'));shot()
        ev("document.querySelector('#toast button').click()",900);print(' save it',st());n1=st()
        ev("document.querySelector('#hld')._auto()",2300);ev("document.querySelector('#un').click()",700);print(' cancel',st());pg.wait_for_timeout(500)
        ev("document.querySelector('#hld')._auto()",2300);ev("document.querySelector('[data-n=\"1\"]').click();document.querySelector('#sv').click()",4500);print(' saved',st());shot()
        # lock screen: a puff was logged there AND the tap opened Nimbo
        inj="""([logs,go])=>{let n=0;const m=webkit.messageHandlers.nimbo,o=(m._o=m._o||m.postMessage);m.postMessage=async x=>x.k==='pending'?(n++?{logs:[],undo:[],go:''}:{logs,undo:[],go}):o(x);nimboSync()}"""
        a=st();t=pg.evaluate("Date.now()");pg.evaluate(inj,[[{'id':'wtest'+lang,'t':t,'puffs':5}],'log']);pg.wait_for_timeout(1500);print(' lock+open',a,'->',st(),'sheet:',pg.inner_text('#sheet h2'));shot()
        ev("document.querySelector('#sv').click()",900);print(' after save',st())
        pg.evaluate("localStorage.nimbo_w='{}'");a=st();pg.evaluate(inj,[[],'log']);pg.wait_for_timeout(1200);print(' open only',a,'->',st(),pg.inner_text('#sheet h2'));ev("document.querySelector('#un').click()",900);print(' cancelled',st())
        ev("NB.setTab('me')",800);ev("document.querySelector('#t-me').scrollTop=430",500);shot()
        ev("NB.push('sleep')",900);shot();ev("NB.STACK.length&&document.querySelector('.sub .ib,.sub button').click()",600);ev("NB.push('settings')",900);shot()
        pg.context.close()
    W=len(ims)//2;o=Image.new('RGB',(W*400,2*860),'#888')
    for i,m in enumerate(ims):o.paste(m,(i%W*400,i//W*860))
    o.save('t12.png');print('ERR',E)
