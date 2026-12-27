# test variants of the website: which one makes Safari take the right colour behind the clock?
import os,re
s=open('b/index.html').read()
k=s.rindex("<script>history.scrollRestoration");base=s[:k]
live=open('index.html').read().replace('<head>','<head><base href="/">',1)
walk='''<script>history.scrollRestoration='manual';(()=>{const L=document.createElement('b');L.style.cssText='position:absolute;left:8px;z-index:50;background:#000;color:#fff;font:700 26px/1.3 sans-serif;padding:4px 10px';document.body.append(L);const V='%s';let i=0;const go=()=>{const S=[...document.querySelectorAll('.mob>section,.mob section[data-c]')].filter((e,k,a)=>a.indexOf(e)===k);const Q=['#m-fall','#m-features','#m-best','#m-get','.mz'],e=document.querySelector(Q[i%%5]);i++;const a=scrollY,z=a+e.getBoundingClientRect().top+(i%%5===1?700:240);const t0=performance.now();(function s(t){const k=Math.min(1,(t-t0)/900);scrollTo({top:a+(z-a)*k,behavior:'instant'});if(k<1)requestAnimationFrame(s);else{L.style.top=scrollY+300+'px';L.textContent=V+' '+Q[(i-1)%%5]+' '+getComputedStyle(document.documentElement).backgroundColor}})(t0)};setTimeout(()=>{go();setInterval(go,5000)},1500)})()</script>'''
def rep(x,a,b):
    assert x.count(a)==1,(a,x.count(a));return x.replace(a,b)
bg="if(ch)document.documentElement.style.backgroundColor=document.body.style.backgroundColor=`rgb(${nud(x,na)})`"
V={}
V['0live']=live
V['1noA']=base
V['2Afresh']=rep(base,bg,bg+";if(ch&&!na){if(window.A1)A1.remove();window.A1=null;if(m0.getBoundingClientRect().bottom<6){A1=mk(1);A1.style.top='0';A1.style.background=`rgb(${x})`}}")
V['3Akeep']=rep(base,bg,bg+";if(ch){if(!window.A1){A1=mk(1);A1.style.top='0'}A1.style.background=`rgb(${nud(x,na)})`}")
V['4nosticky']=base+"<style>.mob .fst,.mob .box{position:relative!important;top:0!important}</style>"
V['5noB']=rep(base,"document.body.append(e);return e},B=mk(0);","return e},B=mk(0);")
V['6htmlonly']=rep(base,bg,"if(ch)document.documentElement.style.backgroundColor=`rgb(${nud(x,na)})`")+"<style>body{background:transparent!important}</style>"
V['7notheme']=re.sub(r'<meta name="theme-color"[^>]*>','<meta name="x" id="tc">',base)
V['8theme']=rep(base,bg,bg+";if(ch)document.querySelector('#tc').content=`rgb(${nud(x,na)})`")
V['9m0off']=rep(base,bg,bg+";st.style.visibility=m0.getBoundingClientRect().bottom<-50?'hidden':''")
for v,h in V.items():
    os.makedirs('v'+v[0],exist_ok=True);open('v'+v[0]+'/index.html','w').write(h+walk%v)
