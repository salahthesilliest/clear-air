from T import *
from PIL import Image
def ev(pg,j):
    try:pg.evaluate(j)
    except Exception as e:print(str(e)[:120])
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ims=[]
    def go(tag,w,h,lang='en',th='light'):
        pg=page(b,lang,th,8,w=w,h=h,dsf=1)
        def s(n,j=None,t=900):
            if j:ev(pg,j);pg.wait_for_timeout(t)
            pg.screenshot(path='/tmp/s.png');ims.append((tag+n,Image.open('/tmp/s.png').convert('RGB')))
        s('home');s('sheet',"{const h=document.querySelector('#hld');h&&h._auto()}",2300);ev(pg,"{const h=document.querySelector('#un');h&&h.click()}");pg.wait_for_timeout(500)
        s('stats',"NB.setTab('stats')");s('sleep',"NB.setTab('me');NB.push('sleep')");s('news',"NB.STACK.pop().el.remove();NB.push('settings');document.querySelector('[data-wn]').click()",1500);
        for k in range(3):ev(pg,"document.querySelector('[data-nx]').click()");pg.wait_for_timeout(1500)
        s('n3');pg.context.close()
    go('se',320,568,'fr');go('mini',375,667);go('max',440,956,'es','dark');go('duo',951,669);go('duow',669,951)
    for tag in('se','mini','max','duo','duow'):
        G=[m for n,m in ims if n.startswith(tag) and n[len(tag)].isalpha() and not(tag=='duo' and n.startswith('duow'))]
        W=sum(m.width+8 for m in G);o=Image.new('RGB',(W,max(m.height for m in G)),'#888');x=0
        for m in G:o.paste(m,(x,0));x+=m.width+8
        o.save(f'z_{tag}.png')
    print(E)
