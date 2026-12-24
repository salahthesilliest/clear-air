import json,os,shutil,html
from words import S,L
W='/home/claude/web/';O='/tmp/gt/website/site/';U='https://nimboapp.pages.dev';APP='https://getnimbo.pages.dev/'
rd=lambda p:open(p).read();B='/home/claude/buddy/'
t=rd(W+'t.html');css=rd(W+'s.css');js=rd(W+'j.js').replace('/*ART*/',rd(B+'art.js')+rd(B+'places.js').split('const placeSky')[0])
TR={}
for ln in rd(B+'trshop.txt').split('\n'):
    p=ln.split('|')
    if len(p)==4:TR[p[0]]=p
IT=[('neck','silk','Silk scarf','Feel it. Go on. So soft.'),('hat','studio','Studio headphones','I can’t hear you. It’s perfect.'),('eyes','shades','Sunglasses','Too cool to vape.'),('hand','matcha','Iced matcha','It tastes like grass. I love it.'),('pet','cat','Cat','It picked me. I had no choice.'),('wrist','gold','Gold watch','It’s always time to look good.'),('hat','fez','Tarbouche','Very serious now. Very.'),('feet','babouches','Babouches','Comfort first. Always.'),('pet','dragon','Baby dragon','It breathes fire. We’re working on it.'),('skin','night','Night sky','I’ve got stars in me.'),('place','beach','Beach','I can’t swim. I can float.'),('place','sahara','Desert','Not a cloud in the sky. Just me.')]
NM={'en':'English','fr':'Français','es':'Español','ar':'العربية'}
path=lambda l,p='':('/' if l=='en' else f'/{l}/')+(p+'/' if p else '')
CK='<svg class="ck" viewBox="0 0 26 26" role="img" aria-label="%s"><path d="M5 14l5.500 5.500L21 8" fill="none" stroke="currentColor" stroke-width="3.400" stroke-linecap="round" stroke-linejoin="round"/></svg>'
shutil.rmtree(O,ignore_errors=True);[os.makedirs(O+x) for x in('img','f')]
F=W+'f/'
for a,b in(('unbounded-5.3.1','x'),):pass
import glob
g=lambda p:glob.glob(F+'*/package/files/'+p)[0]
for n,p in(('u','unbounded-latin-wght-normal.woff2'),('d','dm-sans-latin-wght-normal.woff2'),('r4','readex-pro-arabic-400-normal.woff2'),('r6','readex-pro-arabic-600-normal.woff2'),('a8','alexandria-arabic-800-normal.woff2')):shutil.copy(g(p),O+f'f/{n}.woff2')
for f in glob.glob(W+'shots/*.webp'):
    if not f.split('/')[-1].startswith(('shop','rewards')):shutil.copy(f,O+'img/')
IC='sky coral mint lilac night sunset gold aurora glass comic dunes poster'.split()
for i in IC:shutil.copy(f'/tmp/gt/public/icons/{i}.webp',O+'img/i-'+i+'.webp')
for n in('apple-touch-icon.png','favicon.png'):shutil.copy('/tmp/gt/public/'+n,O+n)
if os.path.exists(W+'share.jpg'):shutil.copy(W+'share.jpg',O+'img/share.jpg')
def page(l,p,body=None,ti=None):
    s=S[l];v=dict(s);alt=''.join(f'<link rel="alternate" hreflang="{x}" href="{U}{path(x,p)}">' for x in L)+f'<link rel="alternate" hreflang="x-default" href="{U}{path("en",p)}">'
    v.update(lang=l,dir='rtl' if l=='ar' else 'ltr',home=path(l),app=APP,brand='نيمبو' if l=='ar' else 'Nimbo',cls='pg' if body else '',css=css,title=ti or s['title'])
    v['head']=f'<link rel="canonical" href="{U}{path(l,p)}">{alt}<meta property="og:type" content="website"><meta property="og:title" content="{s["h1"]}"><meta property="og:description" content="{s["desc"]}"><meta property="og:url" content="{U}{path(l,p)}"><meta property="og:image" content="{U}/img/share.jpg"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="{"#A8D8F8" if body else "#7CC2F6"}"><link rel="icon" href="/favicon.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png">'+f'<link rel="preload" as="font" type="font/woff2" crossorigin href="/f/{"a8" if l=="ar" else "u"}.woff2">'
    v['langs']=''.join(f'<option value="{path(x,p)}"{" selected" if x==l else ""}>{NM[x]}</option>' for x in L)
    v['icons']=''.join(f'<img src="/img/i-{i}.webp" width="120" height="120" alt="" loading="lazy">' for i in IC)
    ck=CK%s['yes'];cell=lambda k:ck if k=='y' else s[k]
    v['rows']=''.join(f'<tr><th scope="row">{s[a]}</th><td>{cell(b)}</td><td>{cell(c)}</td></tr>' for a,b,c in(('r1','y','y'),('r2','y','y'),('r3','y','y'),('r4','v1','v2'),('r5','v3','v4'),('r6','v5','v6'),('r7','v7','v4'),('r8','v8','v9')))
    v['faq']=''.join(f'<details><summary>{s["q%d"%i]}</summary><p>{s["a%d"%i]}</p></details>' for i in range(1,6))
    v['foot']=f'<nav><a href="{APP}privacy.html">{s["fp"]}</a><a href="{path(l,"support")}">{s["fs"]}</a><a href="{path(l,"delete")}">{s["fd"]}</a></nav><p>{s["fn"]}</p>'
    ix=L.index(l);q0=TR['Tap something. I’ll try it on.'][ix] if 'Tap something. I’ll try it on.' in TR else s['dr']
    v['js']=js.replace('/*T*/',json.dumps({**{k:s[k] for k in('wof','wp','wmg','cin','cout','cd','t2')},'dc':',' if l in('fr','es') else '.','q0':q0},ensure_ascii=False)).replace('/*IT*/',json.dumps([{'s':a,'id':b,'n':TR[n][ix],'q':TR[q][ix]} for a,b,n,q in IT],ensure_ascii=False))
    h=t
    if body:
        a=h.index('<main id="main">');z=h.index('</main>');h=h[:a]+'<main id="main"><section>'+body+'</section><footer>{{foot}}</footer>'+h[z:]
        h=h.replace('<nav><a href="#how">{{n1}}</a><a href="#widgets">{{n2}}</a><a href="#buddies">{{n3}}</a><a href="#price">{{n4}}</a></nav>','')
    for _ in range(2):
        for k,x in v.items():
            if '{{'+k+'}}' in h:h=h.replace('{{'+k+'}}',x)
    assert '{{' not in h.split('<script>')[0],h[h.index('{{'):][:40]
    d=O+path(l,p)[1:];os.makedirs(d,exist_ok=True);open(d+'index.html','w').write(h);return len(h)
for l in L:
    print(l,page(l,''),page(l,'support','<h1>{{sh}}</h1><p class="lead">{{sp}}</p><a class="btn" href="{{app}}">{{open}}</a><p><a href="mailto:iamsalah@icloud.com" dir="ltr">iamsalah@icloud.com</a></p><h3>{{s4t}}</h3><p>{{s4}}</p><h3>{{s5t}}</h3><p>{{s5}}</p>',f'Nimbo: {S[l]["fs"]}'),
      page(l,'delete','<h1>{{xh}}</h1><p class="lead">{{xp}}</p><ol><li>{{x1}}</li><li>{{x2}}</li><li>{{x3}}</li></ol><p>{{xw}}</p><a class="btn" href="{{app}}">{{open}}</a>',f'Nimbo: {S[l]["fd"]}'))
open(O+'robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {U}/sitemap.xml\n')
open(O+'sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{U}{path(l,p)}</loc></url>' for l in L for p in('','support','delete'))+'</urlset>')
open(O+'_headers','w').write('/f/*\n  Cache-Control: public, max-age=31536000, immutable\n/img/*\n  Cache-Control: public, max-age=86400\n')
open(O+'404.html','w').write('<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Nimbo</title><style>body{margin:0;min-height:100vh;display:grid;place-content:center;text-align:center;background:#A8D8F8;color:#102A33;font:600 20px system-ui}a{color:inherit}</style><p>This page drifted away.<br><a href="/">Back to Nimbo</a></p>')

import subprocess,sys
subprocess.run([sys.executable,W+'old.py'] if 'W' in globals() else [sys.executable,'/home/claude/web/old.py'],check=True)
