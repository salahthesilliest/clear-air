from T import *
def fresh(D):D['shop']={'own':{},'gv':{},'got':{},'ft':1,'fit':{'skin':'classic'}}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=page(b,'en','light',8,mut=fresh)
    ev=lambda j,w=900:(pg.evaluate(j),pg.wait_for_timeout(w))
    P="()=>{const c=NB.calc(),l=c.last;return [NB.S.logs.length,l.puffs,!!l.est,c.P.lvl,c.P.good,c.P.bad,Math.round(c.maxGap*10)/10,c.onTime]}"
    print(pg.evaluate(P));ev("document.querySelector('[data-add=\"2\"]').click()",3500);print('+2',pg.evaluate(P));ev("document.querySelector('#forgot').click()",900);ev("document.querySelector('#cuS [data-v=h]').click()",600);ev("document.querySelector('#ok').click()",1500);print('h',pg.evaluate(P))
    ev("NB.save()",3000);print('sync',pg.evaluate(P));ev("[...document.querySelectorAll('button')].filter(b=>b.textContent==='Undo').pop().click()",800);print('undo',pg.evaluate(P))
    # notifications + native messages
    pg.evaluate("NB.S.nt={on:true};NB.save()");pg.wait_for_timeout(14000);L=pg.evaluate("SENT.filter(x=>x.k==='reminders').pop()");print(len(L['list']));[print(shots.dt.datetime.utcfromtimestamp(x['t']/1000).strftime('%a %H:%M'),x['id'],x['title'],'|',x['body']) for x in L['list']]
    print(pg.evaluate("SENT.filter(x=>x.k==='live').pop()"));print(pg.evaluate("NB.S.rem"))
    print('ERR',E)
