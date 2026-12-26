# every sentence the new code can show, asked to the app's own dictionary
from T import *
import re
src_=open('mod.js').read().replace('"@@CONTENT@@";',open('d.js').read())+open('call.js').read()+open('bar.js').read()
C=set()
for m in re.finditer(r"'((?:[^'\\\n]|\\.)*)'|\"((?:[^\"\\\n]|\\.)*)\"",src_):
    x=(m[1] or m[2] or '').replace("\\'","'")
    if re.search(r'[A-Za-z]{2}',x) and not re.search(r'[<>{};=$]|^[#.\[]|^[a-z0-9_:\-./]+$|^M[\d. ]|var\(|px',x):C.add(x)
for m in re.finditer(r'>([^<>${}`]*[A-Za-z]{2}[^<>${}`]*)<',src_):C.add(m[1].strip())
for m in re.finditer(r'(?:aria-label|placeholder)="([^"$]+)"',src_):C.add(m[1])
for m in re.finditer(r'`([^`<>\n]*\$\{[^`<>\n]*)`',src_):C.add('TPL '+m[1])
T_=[x for x in C if x.startswith('TPL ')];C=[x for x in C if not x.startswith('TPL ')]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=page(b,'fr','light',8)
    m=pg.evaluate("L=>{const o=[];for(const x of L){const n=NB.LMISS.size;NB.LMISS.clear();NB.LX(x);if(NB.LMISS.size)o.push([...NB.LMISS][0])}return [...new Set(o)]}",C)
json.dump(m,open('m_static.json','w'),ensure_ascii=False);print(len(m));print('\n'.join(sorted(m)));print('=====');print('\n'.join(sorted(T_)))
