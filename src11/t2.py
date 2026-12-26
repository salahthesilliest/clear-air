from T import *
from PIL import Image
import sys
lang=AR[0] if AR else 'en';th=AR[1] if len(AR)>1 else 'light'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);ims=[]
    NW=shots.ms(shots.NOW)
    def fresh(D):D['shop']={'own':{},'gv':{},'got':{},'ft':1,'fit':{'skin':'classic'}}
    pg=page(b,lang,th,8,mut=fresh)
    def shot(n):pg.screenshot(path='/tmp/s.png');ims.append((n,Image.open('/tmp/s.png').convert('RGB').resize((393,852))))
    pg.evaluate("NB.S.seenB=new Proxy([],{get:(t,k)=>k==='includes'?()=>true:t[k]})") if 0 else pg.evaluate("const e=document.createElement('style');e.textContent='#cel{display:none!important}';document.head.append(e);setInterval(()=>document.querySelector('#cel').classList.remove('on'),100)")
    st=lambda:pg.evaluate("()=>{const c=NB.calc(),l=c.last;return [NB.S.logs.length,l.puffs,l.trig,l.mood||'',Math.round((Date.now()-l.t)/6e4),Math.round((c.next-Date.now())/6e4)]}")
    def ev(j,w=900):
        pg.evaluate(j);pg.wait_for_timeout(w)
    print('start',st());ev("document.querySelector('#hld')._auto()",500);shot('hold');pg.wait_for_timeout(1300);shot('sheet');print('held',st())
    ev("document.querySelectorAll('[data-w]')[1].click();document.querySelectorAll('[data-md]')[3].click();document.querySelectorAll('#sheet [data-t]')[2].click();for(let i=0;i<3;i++)document.querySelector('[data-n=\"1\"]').click()",400);shot('filled')
    ev("document.querySelector('#sv').click()",900);shot('ring');pg.wait_for_timeout(3000);shot('after');print('saved',st())
    ev("document.querySelector('[data-add=\"2\"]').click()",3500);shot('plus2');print('+2',st())
    ev("document.querySelector('#hld')._auto()",2200);ev("document.querySelector('#un').click()",1200);print('undo',st())
    ev("document.querySelector('#hld')._auto()",2200);ev("document.querySelector('[data-ad]').click()",400);ev("const i=document.querySelector('.cf1 input');i.value='Gaming';i.oninput()",300);shot('newcat');ev("document.querySelector('.cok').click()",400);shot('cat2');ev("document.querySelector('#un').click()",800)
    ev("document.querySelector('#forgot').click()",1000);shot('forgot')
    ev("document.querySelector('#cuS [data-v=h]').click()",700);shot('hours');ev("document.querySelector('#ok').click()",1000);print('hours',st());shot('hoursdone')
    ev("document.querySelector('#forgot').click()",900);ev("document.querySelector('#cuS [data-v=d]').click()",700);shot('days')
    ev("document.querySelector('#scrim').click()",600)
    ev("NB.setTab('today');document.querySelector('[data-crave]').click()",3000);shot('calm');ev("document.querySelector('#iCall').click()",500);shot('call0')
    ev("document.querySelector('#cfN').value='Mom';document.querySelector('#cfT').value='0612345678';document.querySelector('#cfS').click()",500);shot('call');ev("document.querySelector('[data-x]').click();document.querySelector('#iText').click()",500);shot('text');ev("document.querySelector('.cmOv [data-x]').click();document.querySelector('#cmI').click()",5000);shot('why');ev("document.querySelector('.whp [data-q]').click();document.querySelector('#iPlay').click()",900);shot('game');ev("document.querySelector('#cmX').click()",600)
    pg.context.close()
    def m2(D):
        fresh(D);D['logs']=[l for l in D['logs'] if l['t']<NW-6.5*36e5 and not(NW-3.6*864e5<l['t']<NW-2.0*864e5)];D['shop']['fit']={'skin':'classic','pet':'turtle'};D['shop']['own']={'pet:turtle':{'t':1,'p':0}}
        # make a long gap while awake
        D['logs'].append({'id':'zz','t':NW-int(6.4*36e5),'puffs':5,'trig':''})
    pg=page(b,lang,th,8,mut=m2);pg.wait_for_timeout(600);shot('gap');ev("const g=document.querySelector('[data-gc]');g&&g.click()",900);shot('gapsheet');ev("document.querySelector('#cuS [data-v=d]').click()",600);ev("document.querySelector('.d7 .ms').click()",300);ev("document.querySelector('[data-m=v]').click()",400);shot('daysel');n=st();ev("document.querySelector('#ok').click()",900);print('day',n,st());shot('dayafter')
    pg.context.close()
    pg=page(b,lang,th,8,mut=lambda D:(fresh(D),D.update(v11=0)));pg.wait_for_timeout(2500);shot('news0')
    for k in range(1,8):ev("document.querySelector('[data-nx]').click()",2600);shot(f'news{k}')
    ev("document.querySelector('[data-nx]').click()",1500);shot('newsend');print('v11',pg.evaluate("[NB.S.v11,!!document.querySelector('#wn')]"))
    ev("document.querySelector('#t-today')&&NB.push('learn')",700);ev("document.querySelector('#tr').click()",1500);shot('tour1');
    for k in range(9):
        ev("document.querySelector('#tN').click()",1000)
        if k in(2,5,8):shot(f'tour{k+2}')
    json.dump(pg.evaluate("[...NB.LMISS]"),open('miss2.json','w'))
    for i in range(0,len(ims),10):
        G=ims[i:i+10];o=Image.new('RGB',(5*403,2*862),'#888')
        for j,(n,m) in enumerate(G):o.paste(m,(j%5*403,j//5*862))
        o.save(f'f{i//10}.png')
    print([n for n,_ in ims]);print('ERR',E)
