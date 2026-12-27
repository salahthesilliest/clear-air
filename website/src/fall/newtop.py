# the new opening (27 Dec 2026): starts from the pages as they were at commit ff15410 and writes website/site
import re,subprocess,os,sys
SITE='/tmp/gw/website/site/';D=os.path.dirname(os.path.abspath(__file__))+'/'
FALL=open(D+'fall.js').read();CSS=open(D+'top.css').read()
T={'en':dict(h='Scroll to jump',a='Nimbo on a cloud. Tap to jump.'),'fr':dict(h='Défile pour sauter',a='Nimbo sur un nuage. Touche pour sauter.'),'es':dict(h='Desliza y salta',a='Nimbo en una nube. Toca para saltar.'),'ar':dict(h='مرّر لتقفز',a='نيمبو على سحابة. المس ليقفز.')}
CHUTE='<svg viewBox="0 0 300 290" aria-hidden="true"><g stroke="#0F2B33" stroke-opacity=".34" stroke-width="2.4" fill="none"><path d="M14 118L128 284M80 128L138 284M220 128L162 284M286 118L172 284"/></g><path d="M8 120C8 46 72 4 150 4s142 42 142 116c-12-13-36-14-48 0-10-13-34-14-46 0-12-14-36-14-48 0-12-14-36-14-48 0-12-14-36-13-46 0-12-14-36-13-48 0z" fill="#FF6B57"/><path d="M56 120C56 60 100 8 150 4 118 30 100 74 102 120c-12-14-36-13-46 0zM150 4c50 4 94 56 94 116-10-13-34-14-46 0C200 74 182 30 150 4z" fill="#FFF7E8"/><path d="M8 120C8 46 72 4 150 4c-70 10-118 48-128 104-6 3-11 7-14 12z" fill="#fff" opacity=".22"/></svg>'
ARW='<i><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 4v15M5.500 12.500L12 19l6.500-6.500"/></svg></i>'
BRAND={'Instagram':'#E1306C','TikTok':'#111111','YouTube':'#FF0033','Facebook':'#1877F2','Threads':'#111111','X':'#111111'}
def clouds(s):
    def one(m):
        a,n,d=m.group(1),m.group(2),m.group(3)
        return a.replace('<a ','<a style="--c:'+BRAND[n]+'" ')+f'<svg viewBox="8 14 110 92" aria-hidden="true"><g class="ft"><rect x="42" y="90" width="17" height="11" rx="5.5"/><rect x="67" y="90" width="17" height="11" rx="5.5"/></g><g class="up"><path class="bd" d="{NB}"/><path class="sd" d="M15.500 80C17 86 21 88.700 27 88.700H98C105 88.700 110 84 110.700 76 98 84 84 80 72 82.500S32 86 15.500 80z"/><path class="gl" transform="translate(44.500 40) scale(1.54)" d="{d}"/></g></svg></a>'
    s,k=re.subn(r'(<a href="[^"]+" target="_blank" rel="noopener me" aria-label="([^"]+)" title="[^"]+">)<svg viewBox="0 0 24 24" aria-hidden="true"><path d="([^"]+)"/></svg></a>',one,s);assert k in(6,12),k;return s
NB='M27 91C18.500 91 13 85.500 13 77.500C13 68 20 61 29 60.500C28.500 38.500 42 23 61.500 23C78.500 23 91 33.500 94 49.500C105 49.500 113 58.500 113 69.500C113 83 107.500 91 98 91Z'
for l in T:
    f=('' if l=='en' else l+'/')+'index.html';s=subprocess.run(['git','-C','/tmp/gw','show','ff15410:website/site/'+f],capture_output=True,text=True,check=True).stdout
    def r(a,b,n=1):
        global s
        assert s.count(a)==n,(l,a[:80],s.count(a));s=s.replace(a,b)
    WK=re.findall(r'<b>([^<]+)</b></div><span>([^<]+)',s[s.index('id="gap"'):s.index('id="gap"')+3200])[:3]
    i=s.index('id="m-why"');cap=re.search(r'font-weight:600">([^<]+)</p>',s[i:]).group(1);note=re.search(r'color:#DCECF1">([^<]+)</p>',s[i:]).group(1)
    scene=lambda:'<canvas class="fcv bk" aria-hidden="true"></canvas>'+''.join(f'<div class="flb{" b" if k==1 else ""}" aria-hidden="true"><b>{a}</b><span>{b}</span></div>' for k,(a,b) in enumerate(WK))+f'<div class="fnb" role="img" aria-label="{T[l]["a"]}"><div class="fch">{CHUTE}</div></div><canvas class="fcv fr" aria-hidden="true"></canvas><p class="fcp" aria-hidden="true">{cap}<small>{note}</small></p>'
    hint=f'<button type="button" class="fhn">{T[l]["h"]}{ARW}</button>'
    # ---- laptop
    r('<div class="stage">\n <div class="hero" id="hero">','<div class="stage">\n '+scene()+hint+'\n <div class="hero" id="hero">')
    r('<div class="rig" id="rig">','<div class="rig pre" id="rig">')
    r('stroke="#fff" stroke-opacity=".16" stroke-width="26"','stroke="#0F2B33" stroke-opacity=".13" stroke-width="26"');r('fill="#fff" font-family="U,UA,sans-serif"','fill="#0F2B33" font-family="U,UA,sans-serif"',2);r('text-anchor="middle" fill="#E3F1F5"','text-anchor="middle" fill="#24454F"',2)
    r('stroke="#6FC3FF" stroke-width="11"','stroke="#2F93E0" stroke-width="11"');r('fill="#fff" stroke="#6FC3FF" stroke-width="8"','fill="#fff" stroke="#2F93E0" stroke-width="8"')
    r("SK=SKY.map((s,i)=>{const a=hx(s[1]),b=hx(s[2]);return[a,b,s[3],","SKB=[['#6FC1F5','#D6EEFD'],['#74C4F6','#D8EFFD'],['#74C4F6','#D8EFFD'],['#79C7F7','#DAF0FD'],['#7CC8F7','#DAF0FD']],SK=SKY.map((s,i)=>{const n=SKB[i]||[s[1],s[2]],a=hx(n[0]),b=hx(n[1]);return[a,b,i<5?.2:s[3],")
    r("['stormy','wave','happy','proud','cheer'].map((m,i)=>`<span class=\"${i?'':'on'}\">","['wave','wave','happy','proud','cheer'].map((m,i)=>`<span class=\"${i?'':'on'}\">")
    r("tint=s>2.6?1:0","tint=1");r("cloud(SKY[L][4],42,false);nav.classList.toggle('day',s>4.4)","cloud(L<5?'happy':SKY[L][4],42,false)");s=s.replace('<header class="nav" id="nav">','<header class="nav day" id="nav">',1)
    r("p=cl((-(r.top+lag))/(r.height-vh)),h=ease(cl(p/.15)),rr=(p-.13)/.87*4;","sc=-(r.top+lag),FP=vh*4.5,f=cl(sc/FP),p=sc<=FP?.1:.13+.87*cl((sc-FP)/(r.height-vh-FP)),h=1,rr=(p-.13)/.87*4;const tn=performance.now();if(r.bottom>0)FL.draw(f,Math.min(.05,(tn-tL)/1000));tL=tn;")
    r("hero.style.opacity=1-cl(p/.075);hero.style.transform=`translateY(${-h*90}px)`;hero.style.visibility=p>.09?'hidden':'';","hero.style.opacity=HN.style.opacity=1-cl(f/.055);hero.style.transform=`translateY(calc(-46% - ${(f*vh*2.2).toFixed(1)}px))`;hero.style.visibility=HN.style.visibility=f>.06?'hidden':'';")
    a=s.index("const base=small?Math.max(0,hero.offsetTop");b=s.index("const ex=cl((vh-(r.bottom+lag))/(vh*.7));",a)
    s=s[:a]+"const up=1-ease(cl((f-.72)/.22));rig.style.transform=`translateY(${up*vh*1.02}px)`;rig.style.visibility=up>.999?'hidden':'';rig.classList.toggle('pre',f<.998);\n    "+s[b:]
    r("rig.style.opacity=1-ex*ex;if(ex>0)","rig.style.opacity=1-ex*ex;if(ex>0)")
    r("k=p<.1?-1:Math.min(3","k=p<=.1?-1:Math.min(3")
    boot="""const ST=$('.stage'),q0=s=>ST.querySelector(s),HN=q0('.fhn'),RT=document.documentElement.dir==='rtl';let tL=performance.now();const NBX=q0('.fnb');NBX.insertAdjacentHTML('beforeend',['wave','cheer','proud'].map(m=>`<div data-m="${m}">${cloud(m,200)}</div>`).join(''));
const FL=Fall({stage:ST,back:q0('.bk'),front:q0('.fr'),nb:NBX,chute:q0('.fch'),labels:[...ST.querySelectorAll('.flb')],cap:q0('.fcp'),small:false,rtl:RT,calm:CALM,end:['#6FC1F5','#D6EEFD','#A3D8F9'],pets:['chick','puppy','dragon','cat'].map(k=>PET[k]),
 fw:()=>Math.min(250,ST.clientHeight*.3),seat:()=>{const W=ST.clientWidth,H=ST.clientHeight,w=Math.min(W*.27,H*.5,400);return{x:RT?W*.25:W*.75,y:H*.53,w}},land:()=>{const w=rig.offsetWidth*.5;return{x:ST.clientWidth/2,y:rig.offsetTop+rig.offsetWidth*.09-w*.4525,w}}});
RIDE(()=>{const r=story.getBoundingClientRect();return[scrollY+r.top,innerHeight*4.5]},[HN,NBX],CALM);
"""
    r("function frame(){\n  y+=",boot+"function frame(){\n  y+=")
    for n in('wait','stats','heart','rewards'):s=s.replace(f'/img/d-{n}-{l}.webp?v=11',f'/img/l-{n}-{l}.webp')
    # ---- phone
    a=s.index('<section class="m0 lt"');b=s.index('</section>',a);m=s[a:b]
    top=re.search(r'<div class="mtop">.*?</a></div>',m,re.S).group(0).replace('data-n="stormy"','data-n="happy"')
    h1=re.search(r'<h1>.*?</h1><p class="p">.*?</p>',m,re.S).group(0);cta=re.search(r'<a class="btn".*?</a><div class="mst">.*?</div></div><a class="tst s0".*?</a>',m,re.S).group(0)
    rig=re.search(r'<div id="hrig">.*?</button><div class="mph" id="hph".*?</div></div>',m,re.S).group(0).replace('<div id="hrig">','<div id="hrig" class="pre">')
    rig=re.sub(r' style="width:min\(78vw,320px\)"','',rig)
    s=s[:a]+'<section class="m0" data-c="#4FB2F6"><div class="mstg"><i class="mhs"></i>'+scene()+'<div class="mhr">'+h1+cta+'</div>'+top+hint+rig+'</div>\n <svg class="edge" data-e="#DCF1FD"></svg>'+s[b:]
    r('<section id="m-why" class="m1 lt" data-c="#123B4A">','<section id="m-why" class="m1" data-c="#DCF1FD">');r('.m1{background:#123B4A}','.m1{background:#DCF1FD}')
    a=s.index('<p class="p" style="margin-top:34px;font-weight:600">');b=s.index('<svg class="edge"',a);s=s[:a]+'<div id="gap" hidden></div>'+s[b:]
    M=s.index('<div class="mob" id="mob">');E=s.index('let clN=0;')
    mob=s[M:E]
    for x,y in(('#0D3F6B','#1B6DB5'),('#165A80','#1F78BE'),('#1B6796','#2279B9')):mob=mob.replace(x,y)
    s=s[:M]+mob+s[E:];s=s.replace('#0D3F6B','#1B6DB5')
    r("MO=['stormy','sad','calm','happy','wave','cheer'];let mi=0;","MO=['wave','happy','cheer','proud'];let mi=0;")
    r("hph.style.transform=`rotateX(${((1-t)*38).toFixed(2)}deg) scale(${(.84+.16*t).toFixed(4)})`;","")
    boot2="""let SKYC="#FFDFB4",bgl="";const bgc=()=>{let c=SKYC,k=0;$$(".mob [data-c]").filter(e=>e.tagName==="SECTION"||e.className==="mft").forEach((s,i)=>{if(i&&s.getBoundingClientRect().top<=innerHeight-10)c=s.dataset.c});if(c!==bgl){bgl=c;document.documentElement.style.backgroundColor=document.body.style.backgroundColor=c}};
const ST=$('.mstg'),q0=s=>ST.querySelector(s),HN=q0('.fhn'),NBX=q0('.fnb'),HB=q0('.mhr'),PB=q0('.mhs'),SEC=$('.m0');let tL=performance.now();NBX.insertAdjacentHTML('beforeend',['wave','cheer','proud'].map(m=>`<div data-m="${m}">${cloud(m,200)}</div>`).join(''));
const hs=()=>PB.offsetHeight,FL=Fall({stage:ST,back:q0('.bk'),front:q0('.fr'),nb:NBX,chute:q0('.fch'),labels:[...ST.querySelectorAll('.flb')],cap:q0('.fcp'),small:true,over:130,tone:c=>{SKYC=c;bgc()},calm:CALM,end:['#8FD0F9','#DCF1FD','#B6E0FB'],pets:['chick','puppy','dragon','cat'].map(k=>PET[k]),
 fw:()=>Math.min(170,ST.clientWidth*.42),seat:()=>{const H=hs(),t=HB.offsetTop+HB.offsetHeight,room=H-66-t,w=Math.max(96,Math.min(ST.clientWidth*.46,room*1.02));return ST.clientWidth>H?{x:ST.clientWidth*.77,y:H*.52,w:H*.62}:{x:ST.clientWidth/2,y:H-62-w*.46,w}},land:()=>{const w=hrig.offsetWidth*.44;return{x:ST.clientWidth/2,y:hrig.offsetTop+12-w*.4525,w}}});
const seatHint=()=>{HN.style.top=(hs()-58)+'px'};seatHint();addEventListener('resize',seatHint);
RIDE(()=>{const r=SEC.getBoundingClientRect();return[scrollY+r.top,(r.height-ST.clientHeight)*.92]},[HN,NBX],CALM);
"""
    r("function move(){const vh=innerHeight,",boot2+"function move(){const vh=innerHeight,")
    r("let r=pin.getBoundingClientRect();if(near(r)){const p=cl(-(r.top-18)","let r=SEC.getBoundingClientRect();const tn=performance.now();if(r.bottom>0){const f=CALM?0:cl(-(r.top+lag)/((r.height-ST.clientHeight)*.92)),up=1-(t=>t*t*(3-2*t))(cl((f-.72)/.22));FL.draw(f,Math.min(.05,(tn-tL)/1000));HB.style.opacity=HN.style.opacity=1-cl(f/.055);HB.style.transform=`translateY(${(-f*vh*2.4).toFixed(1)}px)`;HB.style.visibility=HN.style.visibility=f>.06?'hidden':'';hrig.style.transform=`translate(-50%,${(up*vh*.95).toFixed(1)}px)`;hrig.style.visibility=up>.999?'hidden':'';hrig.classList.toggle('pre',f<.998)}tL=tn;\n r=pin.getBoundingClientRect();if(near(r)){const p=cl(-(r.top-18)")
    # ---- social clouds
    for f0 in ('hero',):pass
    r("tc.content=c;document.documentElement.style.backgroundColor=c}}","tc.content=c}bgc()}")
    # ---- both
    ride="""/* a tap on Nimbo or on the button plays the whole fall */
function RIDE(at,L,calm){let id=0;const stop=()=>{cancelAnimationFrame(id);id=0};for(const e of['wheel','touchstart','keydown'])addEventListener(e,stop,{passive:true});L.forEach(b=>b.addEventListener('click',()=>{const [y0,len]=at(),a=scrollY,z=y0+len+4;if(calm)return scrollTo(0,z);if(id||a>z-9)return;const t0=performance.now(),ms=7200*(1-(a-y0)/len);(function s(t){const p=Math.min(1,(t-t0)/ms),q=p<.12?p*p*4.2:p>.9?1-(1-p)*(1-p)*4.2:.0605+(p-.12)*(.958-.0605)/.78;scrollTo({top:a+(z-a)*q,behavior:'instant'});id=p<1?requestAnimationFrame(s):0})(t0)}))}
"""
    r("const PHONE=matchMedia('(max-width:860px)');",FALL+ride+"const PHONE=matchMedia('(max-width:860px)');")
    r('<div class="mob" id="mob">\n<style>','<div class="mob" id="mob">\n<style>')
    # my styles come last so that they win
    k=s.index('<script>\nlet clN=0;') if '<script>\nlet clN=0;' in s else s.rindex('<script>',0,s.index('let clN=0;'))
    s=s[:k]+'<style>\n'+CSS+'</style>\n'+s[k:]
    r('html{-webkit-text-size-adjust:100%;scroll-padding-top:80px;background:#101615}','html{-webkit-text-size-adjust:100%;scroll-padding-top:80px;background:#4FB2F6}');r('<meta name="theme-color" content="#101615" id="tc">','<meta name="theme-color" content="#4FB2F6" id="tc">');r('background:linear-gradient(#101615,#2A2E2B)','background:linear-gradient(#6FC1F5,#D6EEFD)')
    r('linear-gradient(135deg,#08243F,#12508C 62%,#2F86D3)','linear-gradient(135deg,#1459A0,#1F74C2 62%,#3E9BE6)')
    s=clouds(s);open(SITE+f,'w').write(s);print(l,len(s))
    for q in('support/','delete/'):
        g=('' if l=='en' else l+'/')+q+'index.html';t=subprocess.run(['git','-C','/tmp/gw','show','ff15410:website/site/'+g],capture_output=True,text=True,check=True).stdout
        k=t.index('</style>');t=clouds(t[:k]+CSS[CSS.index('/* social:'):]+t[k:]);open(SITE+g,'w').write(t)
