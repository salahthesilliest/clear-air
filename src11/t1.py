from T import *
from PIL import Image
PG=['settings','reminders','notes','look','cats','privacy','talk','fbvote','missions','lessons','lesson:alarm','lesson:stress','habits','sleep','badges','ladder:0','ladder:3','widgets','livea','window','learn','cards','words','src','plan','profile','icons','plus','csrc','buddies','calendar','history','spend','reasons','course','toolbox','report','levels','shop']
lang=AR[0] if AR else 'en';app=int(AR[1]) if len(AR)>1 else 8;th=AR[2] if len(AR)>2 else 'light'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=page(b,lang,th,app)
    ims=[]
    def shot(n):pg.screenshot(path='/tmp/s.png');ims.append((n,Image.open('/tmp/s.png').convert('RGB').resize((393,852))))
    for t in('today','stats','health','rewards','me'):pg.evaluate("t=>NB.setTab(t)",t);pg.wait_for_timeout(900);shot(t)
    pg.evaluate("NB.setTab('today')")
    for n in PG:
        k=len(E)
        try:pg.evaluate("n=>{const [a,x]=n.split(':');while(NB.STACK.length)NB.STACK.pop().el.remove();NB.push(a,x)}",n);pg.wait_for_timeout(900);shot(n)
        except Exception as e:E.append(n+' '+str(e)[:200])
        if len(E)>k:print(n,E[k:])
    for i in range(0,len(ims),10):
        G=ims[i:i+10];o=Image.new('RGB',(5*403,2*862),'#888')
        for j,(n,m) in enumerate(G):o.paste(m,(j%5*403,j//5*862))
        o.save(f'g{i//10}.png')
    print([n for n,_ in ims]);print('ERR',E);print(len(pg.evaluate("[...NB.LMISS]")))
    json.dump(pg.evaluate("[...NB.LMISS]"),open('miss.json','w'))
