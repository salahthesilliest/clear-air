from T import *
import T,re
C=[x for x in json.load(open('cand.json'))]
S0=T.src
T.src=lambda:S0().replace("window.NB={get S(){return S},","window.__LD=LD;window.__TK=LTOK;window.NB={get S(){return S},")
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=page(b,'fr','light',8)
    m=pg.evaluate("L=>{const o=new Set(),D=__LD.fr;for(const x0 of L){const x=x0.replace(/\\s+/g,' ').trim(),k=x.replace(__TK,'#');if(D[x]==null&&D[k]==null)o.add(k)}return [...o]}",C)
json.dump(m,open('todo.json','w'),ensure_ascii=False,indent=0);print(len(m))
