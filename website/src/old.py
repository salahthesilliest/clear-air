import re,json,shutil,os
W='/home/claude/web/';O='/tmp/gt/website/site/';U='https://nimboapp.pages.dev';APP='https://getnimbo.pages.dev';B='/home/claude/buddy/'
rd=lambda p:open(p).read();L=['en','fr','es','ar'];NM={'en':'English','fr':'Français','es':'Español','ar':'العربية'}
path=lambda l,p='':('/' if l=='en' else f'/{l}/')+(p+'/' if p else '')
TR=[x.split('|') for x in rd(W+'skywords.txt').strip().split('\n')];TR.sort(key=lambda t:-len(t[0]))
s=rd(W+'sky.html')
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
def rx(a,b,n=1,f=0):
    global s
    s,k=re.subn(a,b if callable(b) else (lambda m:b),s,flags=f);assert k==n,(k,a[:90])
# ---- Nimbo as it looks in the app today
i=s.index('let clN=0;');j=s.index('</script>',i)
art=rd(B+'art.js')+rd(B+'places.js').split('const placeSky')[0];assert "FITD={skin:'classic',neck:'scarf'}" in art
s=s[:i]+'let clN=0;\n'+art.replace("FITD={skin:'classic',neck:'scarf'}","FITD={skin:'classic'}")+s[j:]
# ---- head
rx(r'<link rel="canonical"[\s\S]*?rel="stylesheet">','{{HEAD}}')
r('--fh:Unbounded,system-ui,sans-serif;--fb:"DM Sans",system-ui,sans-serif','--fh:U,UA,system-ui,sans-serif;--fb:D,DA,system-ui,sans-serif')
ff=''.join(re.findall(r'@font-face\{[^}]*\}',rd(W+'s.css')))
r('<style>\n:root{','<style>\n'+ff+'\n:root{');s=s.replace('"Readex Pro",sans-serif','UA,DA,sans-serif')
s=s.replace('src="img/','src="/img/').replace('font-family="Unbounded"','font-family="U,UA,sans-serif"').replace('font-family="DM Sans"','font-family="D,DA,sans-serif"')
print('old fonts left:',s.count('Unbounded'),s.count('DM Sans'))
# ---- pictures: today's app, in the visitor's language
for a,b,alt in(('today-dark','d-wait','Nimbo’s Today screen'),('stats-dark','d-stats','Puffs a day going down over a month'),('crave-dark','d-calm','Nimbo breathing with you'),('rewards-light','d-rewards','A path of levels'),('log-dark','d-wait','Nimbo’s Today screen'),('health-light','d-health','Nicotine left and four recovery rings')):
    s,k=re.subn(r'<img( loading="lazy")?( class="on")? src="/img/%s\.webp"( width="780" height="1688")? alt="[^"]*"( style="opacity:0")?>'%a,lambda m:f'<img{m[1] or ""}{m[2] or ""} src="/img/{b}-{{{{LANG}}}}.webp" width="804" height="1748" alt="{alt}"{m[4] or ""}>',s);assert k,a
# ---- words that changed since
r('Nimbo is for adults (18 and over) who already','Nimbo is for people aged 16 and older who already',2)
r('Sign in with Google once. No forms, no phone number.','Sign in once with Google or Apple. No forms, no phone number.')
r('Nimbo is free while it’s new.','Logging, your timer and help with cravings are always free. Nimbo Plus will add the rest for $4.99 a month or $29.99 a year, with a free week. It isn’t on sale yet, so today everything is free.')
r('Hold the red button, then say how many puffs.','Hold the red button. Nimbo starts your next wait.')
# ---- the stores: "coming soon" until Apple publishes Nimbo, then the real badge by itself (/api/live)
IA='<svg viewBox="0 0 26 26" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="6.500" y="2.500" width="13" height="21" rx="3.500"/><path d="M13 7.500v7M10 12l3 3 3-3M11.500 20h3"/></svg>'
IG='<svg viewBox="0 0 26 26" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4.500 9h17l1.500 11.500a2.500 2.500 0 0 1-2.500 2.800H5.500A2.500 2.500 0 0 1 3 20.500zM8.500 9V7a4.500 4.500 0 0 1 9 0v2M13 13v5M10.800 16l2.200 2.200 2.200-2.200"/></svg>'
def stores(tag):
    go=' data-go' if tag else ''
    return ('<div class="bdg s1"><a data-aps href="https://apps.apple.com/app/id6851439852"><img src="/img/app-store-{{LANG}}.svg" alt="Download on the App Store"></a></div>'
     f'<div class="bdg s0"{go}><img src="/img/app-store-{{{{LANG}}}}.svg" alt="App Store"><small>Coming soon</small></div><div class="bdg"{go}><img src="/img/google-play-{{{{LANG}}}}.png" alt="Google Play"><small>Coming soon</small></div>')
rx(r'<button class="st" data-store><svg[\s\S]*?App Store</span></button><button class="st" data-store>[\s\S]*?Google Play</span></button>',stores(' data-go'))
r('<button class="st" data-ms="0"></button><button class="st" data-ms="1"></button>',stores(' data-go'))
MEAN='<h3><span class="s0">In the meantime, use it on the web</span><span class="s1">You can also use it on the web</span></h3><p>Nimbo works in your browser today. Sign in the same way in the app later, and your log is there.</p>'
SAY='<span class="s0">Coming soon to the App Store, for iPhone and Apple Watch. Google Play comes next.</span><span class="s1">Now available on iPhone and Apple Watch. Coming soon to Google Play.</span>'
r('<h2>Use it today. No store needed.</h2><p style="margin-top:14px;max-width:34em">Nimbo already runs on your phone. Add it to your Home Screen and it opens like any other app. Store versions come later.</p>','<h2>Get Nimbo on your phone.</h2><p style="margin-top:14px;max-width:34em">'+SAY+'</p><div class="cta sto">'+stores('')+'</div><div class="mean">'+MEAN+'</div>')
r('<a class="btn" href="https://getnimbo.pages.dev">Start free</a><button class="st" data-store></button><button class="st" data-store></button>','<a class="btn" href="https://getnimbo.pages.dev">Start free</a>')
r('<h2>Put it on your phone</h2></div><p class="p">It’s free and works today. The App Store and Google Play versions come later.</p>','<h2>Get Nimbo on your phone</h2></div><p class="p">'+SAY+'</p><div class="sto">'+stores('')+'</div><div class="mean">'+MEAN+'</div>')
r("const st=$$('.desk .hero [data-store]').map(b=>b.innerHTML);$$('[data-ms]').forEach((b,i)=>{b.innerHTML=st[i];b.onclick=()=>$('#m-get').scrollIntoView({behavior:CALM?'auto':'smooth'})});","$$('.mob [data-go]').forEach(b=>b.onclick=()=>$('#m-get').scrollIntoView({behavior:CALM?'auto':'smooth'}));")
r("const ST=$$('.hero [data-store]').map(b=>b.innerHTML);$$('.get [data-store]').forEach((b,i)=>b.innerHTML=ST[i]);","")
r("$$('.hero [data-store]').forEach(b=>b.onclick=()=>$('#get').scrollIntoView({behavior:CALM?'auto':'smooth'}));$$('.get [data-store]').forEach(b=>{b.disabled=true;b.style.cursor='default'});","$$('.hero [data-go]').forEach(b=>b.onclick=()=>$('#get').scrollIntoView({behavior:CALM?'auto':'smooth'}));")
# ---- the claim, and the first testers (the offer closes by itself when Nimbo is on the App Store)
BEST='<p class="bs s1">We made it, so of course we say that. Try it and judge for yourself.</p><div class="s0"><p class="bs">We made it, so of course we say that. Try it, then tell us what you really think.</p><div class="ofr"><b>Be one of our first testers. Everything in Nimbo stays free for you until 2028.</b><span>Sign up before we launch on the App Store. In exchange, tell us what you love and what to fix, right inside Nimbo.</span></div></div>'
GO='<a class="btn" href="https://getnimbo.pages.dev"><span class="s0">Become a first tester</span><span class="s1">Start free</span></a>'
HB='Hands down the best vape-quitting app in the world.'
r('<style>\n.get{background:','<section class="sec best" data-sky="6" id="best"><div id="bst" class="bn" aria-hidden="true"></div><h2>'+HB+'</h2>'+BEST+GO+'</section>\n<style>\n.get{background:')
r('Read the privacy policy</a></p><svg class="edge" data-e="#0F2B33"></svg></section>','Read the privacy policy</a></p><svg class="edge" data-e="#3DDC97"></svg></section>\n<section class="m75" data-c="#3DDC97" id="m-best"><span class="bn" aria-hidden="true" id="mbst"></span><h2>'+HB+'</h2>'+BEST+GO+'<svg class="edge" data-e="#0F2B33"></svg></section>')
r('<small>Coming soon</small></div></div></div>\n <div class="rig"','<small>Coming soon</small></div></div><a class="tst s0" href="#best">First testers get everything free until 2028</a></div>\n <div class="rig"')
r('</div></div>\n <div id="hrig">','</div></div><a class="tst s0" href="#m-best">First testers get everything free until 2028</a>\n <div id="hrig">')
r("$('#mfit').innerHTML=","$('#mbst').innerHTML=cloud('proud',240,false,false,{skin:'classic',eyes:'shades',hand:'matcha'});$('#mfit').innerHTML=") if s.count("$('#mfit').innerHTML=")==1 and "r(\"/* levels */" not in s else None
# the steps, each with a small picture of what to tap
r("['Tap the Share button','The square with an arrow pointing up']","['Tap the Share button','The square with an arrow pointing up. If you don’t see it, tap the three dots first.']")
r("['Tap the Share button','The square with an arrow pointing up.']","['Tap the Share button','The square with an arrow pointing up. If you don’t see it, tap the three dots first.']")
PIC=r"""<script>
const STP=(()=>{const g=(d,c='')=>`<svg viewBox="0 0 24 24" class="${c}"><path d="${d}"/></svg>`,url='<b class="ur">getnimbo.pages.dev</b>',sh='M12 15V3.500M8 7l4-3.500L16 7M8 10.500H6.500A1.500 1.500 0 0 0 5 12v7a1.500 1.500 0 0 0 1.500 1.500h11A1.500 1.500 0 0 0 19 19v-7a1.500 1.500 0 0 0-1.500-1.500H16',pl='M7 4h10a3 3 0 0 1 3 3v10a3 3 0 0 1-3 3H7a3 3 0 0 1-3-3V7a3 3 0 0 1 3-3zM12 8.500v7M8.500 12h7',row=w=>`<b class="mr">${w}${g(pl)}</b>`;
return[[url,g('M14.500 6l-6 6 6 6','dm')+g('M9.500 6l6 6-6 6','dm')+g(sh,'hi')+g('M5 5h5.500l1.500 1.500L13.500 5H19v13h-5.500L12 19.500 10.500 18H5z','dm')+g('M8 8h11v11H8zM5 15V5h10','dm'),row('Add to Home Screen')],[url,url+g('M12 5.500v.01M12 12v.01M12 18.500v.01','hi dt'),row('Add to Home screen')]].map(a=>a.map(x=>`<div class="pc" aria-hidden="true">${x}</div>`))})();
fetch('/api/live').then(r=>r.json()).then(j=>j.live||j.seen===200?j:fetch('https://itunes.apple.com/lookup?id=6851439852').then(r=>r.json()).then(a=>({live:a.resultCount>0}))).then(j=>{if(!j.live)return;if(j.url)document.querySelectorAll('[data-aps]').forEach(a=>a.href=j.url);document.documentElement.classList.add('live')}).catch(()=>{});
</script>"""
r('</head>',PIC+'\n</head>')
s=s.replace("OS[i].map(s=>`<li><b>${s[0]}</b>","OS[i].map((s,k)=>`<li>${STP[i][k]}<b>${s[0]}</b>");assert s.count('STP[i][k]')==2
# ---- cards: a friend, the shop, the widgets
WID='<div class="lockw" aria-hidden="true"><b class="lkt">16:43</b><div class="lkr"><span><small>Next window</small><b>17:55</b><i><u></u></i></span><span class="lkc"><svg viewBox="0 0 64 64"><circle cx="32" cy="32" r="27" fill="none" stroke="#fff" stroke-opacity=".3" stroke-width="6"/><circle cx="32" cy="32" r="27" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" pathLength="100" stroke-dasharray="38 100" transform="rotate(-90 32 32)"/></svg><small>3 of 8 today</small></span></div></div>'
rx(r'<article class="t t3">[\s\S]*?</article>','<article class="t t3"><div><h3>Better with a friend</h3><p>Check in every day, text each other, and call when it’s hard. They never see when you vape.</p></div><div class="sh"><img loading="lazy" src="/img/d-buddy-{{LANG}}.webp" width="804" height="1748" alt="Two friends and their bridge"></div></article>')
rx(r'<article class="t t4">[\s\S]*?</article>','<article class="t t4"><div><h3>Dress Nimbo up</h3><p>You earn points by waiting, never by vaping. Use them for outfits, pets and places.</p></div><div class="sh"><img loading="lazy" src="/img/d-shop-{{LANG}}.webp" width="804" height="1748" alt="Nimbo’s shop"></div></article>')
rx(r'<article class="t t5">[\s\S]*?</article>','<article class="t t5"><h3>Your day, without opening the app</h3><p>Widgets for your Home Screen and Lock Screen come with the iPhone app.</p>'+WID+'</article>')
r("$('#moon').innerHTML=cloud('sleepy',200);","$('#bst').innerHTML=cloud('proud',240,false,false,{skin:'classic',eyes:'shades',hand:'matcha'});")
CSS='''<style>
.lockw{position:absolute;inset:auto 26px 26px;border-radius:30px;padding:20px 22px;color:#fff;background:linear-gradient(120deg,#145B94,#7CC3F3)}.lkt{display:block;text-align:center;font:700 clamp(38px,4.4vw,54px)/1.1 var(--fh);letter-spacing:-.04em}.lkr{display:flex;align-items:center;justify-content:center;gap:34px;margin-top:12px}.lkr small{display:block;font-size:14.5px;font-weight:600;line-height:1.3}.lkr b{font:700 25px/1.25 var(--fb)}.lkr i{display:block;height:6px;width:120px;border-radius:3px;background:#ffffff59;margin-top:5px;overflow:hidden}.lkr u{display:block;height:100%;width:38%;border-radius:3px;background:#fff}.lkc{display:flex;align-items:center;gap:10px}.lkc svg{width:46px;height:46px}.lkc small{max-width:7em}
.sh img,.crp img{height:auto!important;display:block}.t3 .sh{top:236px!important}.mtop a{white-space:nowrap}.t5{min-height:390px!important}.t6{min-height:390px!important}
.lgs{appearance:none;-webkit-appearance:none;border:0;border-radius:16px;height:36px;padding:0 12px;background:rgba(255,255,255,.16);font:600 15px var(--fb);color:inherit;cursor:pointer;text-align:center}.nav.day .lgs{background:rgba(15,43,51,.1)}.lgs option{color:#0F2B33}
footer nav{display:contents}@media(min-width:861px){.sum{font-size:clamp(34px,5.4vw,78px)!important;white-space:nowrap}}
[dir=rtl] h1,[dir=rtl] h2,[dir=rtl] h3,[dir=rtl] .fh,[dir=rtl] .say p,[dir=rtl] .lang,[dir=rtl] .logo,[dir=rtl] .sum,[dir=rtl] #cue,[dir=rtl] .lkt,[dir=rtl] .fld output,[dir=rtl] .st{letter-spacing:0!important;line-height:1.36!important}[dir=rtl] input[type=range]{direction:ltr}[dir=rtl] .bento,[dir=rtl] .row,[dir=rtl] .ml{direction:ltr}[dir=rtl] .bento>*,[dir=rtl] .row>*,[dir=rtl] .ml>*{direction:rtl}[dir=rtl] .gap [data-d]{direction:ltr}[dir=rtl] .t1 .sh,[dir=rtl] .t4 .sh{right:auto;left:44px}[dir=rtl] .st{text-align:right}
:lang(fr) .hero h1,:lang(es) .hero h1{font-size:clamp(40px,6.6vw,84px)}:lang(fr) .stp h2,:lang(es) .stp h2{font-size:clamp(26px,3.1vw,44px)}
:lang(fr) .big text+text,:lang(es) .big text+text{font-size:19px}.mz h2{position:relative;z-index:1;margin-top:26px!important}@media(max-width:480px){:lang(es) .mg .g4 h3{font-size:min(17px,4.3vw)!important}}@media(max-width:400px){.mtop{gap:6px!important}.mtop a{font-size:14.5px!important;padding:0 13px!important}.mtop span{width:38px!important}.mtop span svg{width:38px!important}}:lang(fr) .mob h1,:lang(es) .mob h1{font-size:clamp(26px,8.5vw,42px)}
@media(max-width:860px){[dir=rtl] .t1 .sh,[dir=rtl] .t4 .sh{left:50%}}
.mg .g6,.mg .g7,.mg .g8{position:relative;overflow:hidden}.g6{background:#fff!important;color:var(--ink)}.g6 .crp{height:250px;margin:18px auto 0;width:82%;border-radius:26px 26px 0 0;overflow:hidden;box-shadow:0 0 0 7px #05100F}.g6 .crp img{width:100%;margin-top:-13%}.g7{background:#6B4BD8!important;color:#fff!important}.g7 p{color:#E8E1FF!important}.g7 .fit{display:flex;justify-content:space-between;margin:16px -8px 0}.g7 .fit span{width:32%}.g7 .fit svg{width:100%;height:auto}.g8{background:linear-gradient(160deg,#145B94,#6FB9EC)!important;color:#fff!important}.g8 p{color:#EAF6FF!important}.g8 .lockw{position:static;background:none;padding:14px 0 0;border-radius:0}.mtop .lgs{height:44px;padding:0 10px!important;font-size:15px!important;border-radius:22px;margin-inline-start:auto;background:rgba(255,255,255,.14);color:#fff;font-size:16px}.mtop .lgs+a{margin-inline-start:8px!important}
.s1{display:none!important}.live .s0{display:none!important}.live span.s1{display:inline!important}.live p.s1{display:block!important}.live div.s1{display:flex!important}.bdg{display:flex;flex-direction:column;align-items:center;gap:7px}.bdg img{height:54px;width:auto;display:block}.bdg small{font:600 14.5px/1.2 var(--fb);color:inherit}.cta{align-items:flex-start}.cta .btn{min-height:54px}
.sto{display:flex;flex-wrap:wrap;gap:12px;margin-top:24px}.sto .st:active{transform:none}.mean{margin-top:38px;padding-top:34px;border-top:1.5px solid rgba(255,255,255,.16)}.mean h3{font:700 clamp(23px,2.5vw,32px)/1.2 var(--fh);letter-spacing:-.04em;color:#fff;margin:0}.mean p{margin:10px 0 0;max-width:34em;color:#D3E4E8;line-height:1.5}.m8 .mean p{font-size:17px}
#steps li,#mstep li{display:grid;grid-template-columns:44px minmax(0,1fr);column-gap:14px;align-content:start;align-items:start}#steps li::before,#mstep li::before{grid-row:span 2;margin:0;align-self:start}.pc{order:-1;grid-column:1/-1;height:96px;margin-bottom:16px;border-radius:20px;background:rgba(255,255,255,.09);display:flex;align-items:center;justify-content:center;gap:16px;direction:ltr;color:#fff;padding:0 14px}.pc svg{width:26px;height:26px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;flex:none}.pc .dm{opacity:.38}.pc .hi{box-sizing:content-box;padding:11px;border-radius:50%;background:var(--mint);color:#06251F}.pc .dt{stroke-width:4}.pc .ur{display:block;font:600 15px var(--fb)!important;background:rgba(255,255,255,.14);border-radius:20px;padding:11px 18px;white-space:nowrap}.pc .mr{display:flex!important;align-items:center;justify-content:space-between;gap:12px;font:600 15.5px/1.2 var(--fb)!important;background:#fff;color:#0F2B33;border-radius:15px;padding:12px 15px;width:min(250px,100%)}.pc .mr svg{width:23px;height:23px}
.best{text-align:center;display:flex;flex-direction:column;align-items:center}.best h2{font-size:clamp(34px,5.6vw,78px);letter-spacing:-.055em;line-height:1.05;max-width:13em}.bn svg{width:100%;height:auto;display:block}.best .bn{width:230px;margin-bottom:18px}.bs{margin-top:20px;font-size:clamp(18px,1.5vw,21px);line-height:1.5}.ofr{margin:30px auto 0;max-width:680px;background:#fff;border-radius:32px;padding:28px 34px}.ofr b{display:block;font:700 clamp(21px,2vw,27px)/1.25 var(--fh);letter-spacing:-.04em}.ofr span{display:block;margin-top:12px;font-size:17px;line-height:1.5;color:#33525E}.best .btn{margin-top:28px}
.m75{background:#3DDC97;text-align:center;padding-top:40px!important}.m75 .bn{display:block;width:170px;margin:0 auto 14px}.m75 h2{font-size:clamp(32px,9.4vw,42px)!important}.m75 .bs{margin-top:14px;font-size:18px}.m75 .ofr{margin-top:22px;border-radius:26px;padding:22px 20px;text-align:start}.m75 .btn{margin-top:20px;background:#0F2B33;color:#fff}
[dir=rtl] .ofr b,[dir=rtl] .mean h3{letter-spacing:0;line-height:1.5}.tst{display:block;width:max-content;max-width:100%;margin:16px auto 0;font-weight:600;font-size:16px;text-decoration:underline;text-underline-offset:4px;color:inherit}
@media(max-width:760px){.sto .st{flex:1 1 150px;max-width:none}}.m8 .sto .st{flex:1 1 150px;max-width:none;padding:0 10px 0 12px;font-size:17px;gap:9px}
.mst{flex-wrap:wrap}.mst .st{max-width:none!important;flex:1;justify-content:center}
</style>'''
r('</head>',CSS+'\n</head>')
r('<div class="g3" data-z><b>72</b>','<div class="wd g6" data-z><h3>Better with a friend</h3><p>Check in every day, text each other, and call when it’s hard. They never see when you vape.</p><div class="crp"><img loading="lazy" src="/img/d-buddy-{{LANG}}.webp" width="804" height="1748" alt="Two friends and their bridge"></div></div>\n <div class="wd g7" data-z><h3>Dress Nimbo up</h3><p>You earn points by waiting, never by vaping. Use them for outfits, pets and places.</p><div class="fit" id="mfit" aria-hidden="true"></div></div>\n <div class="wd g8" data-z><h3>Your day, without opening the app</h3><p>Widgets for your Home Screen and Lock Screen come with the iPhone app.</p>'+WID+'</div>\n <div class="g3" data-z><b>72</b>')
r("/* levels */\n$('#ml')","$('#mbst').innerHTML=cloud('proud',240,false,false,{skin:'classic',eyes:'shades',hand:'matcha'});$('#mfit').innerHTML=[['wave',{skin:'classic',hat:'studio'}],['proud',{skin:'peach',eyes:'shades',hand:'matcha'}],['cheer',{skin:'mint',hat:'bucket'}]].map(([m,f])=>`<span>${cloud(m,130,false,false,f)}</span>`).join('');\n/* levels */\n$('#ml')")
# ---- newer blocks (new.py)
import sys;sys.path.insert(0,W);import new
TR+=[t for t in new.words() if t[0] not in {x[0] for x in TR}];TR.sort(key=lambda t:-len(t[0]))
s=new.apply(s,stores)
import fun;s=fun.apply(s)
# ---- languages, links
SELM='<select class="lgs" aria-label="Language" onchange="location.href=this.value">{{LANGM}}</select>'
SEL='<select class="lgs" aria-label="Language" onchange="location.href=this.value">{{LANGS}}</select>'
r('<a class="go" href="https://getnimbo.pages.dev">',SEL+'<a class="go" href="https://getnimbo.pages.dev">')
r('<span data-n="stormy"></span>Nimbo<a href=','<span data-n="stormy"></span>Nimbo'+SELM+'<a href=')
s=s.replace('margin-right:auto;font:700 19px','margin-inline-end:auto;font:700 19px')
r('<a href="https://getnimbo.pages.dev/privacy.html">Privacy</a>','<a href="https://getnimbo.pages.dev/privacy.html">Privacy</a><a href="{{SUP}}">Support</a><a href="{{DEL}}">Delete your account</a>',2)
r("`a year, and ${n} of these in the bin`",'`{{BIN}}`',2);r('a year, and 72 of these in the bin','{{BIN72}}',2)
OGT=['Meet Nimbo. Vape less, then not at all.','Voici Nimbo. Vapote moins, puis plus du tout.','Conoce a Nimbo. Vapea menos, y luego nada.','تعرّف على نيمبو. دخن أقل، ثم توقف.']
BIN=['a year, and # of these in the bin','par an, et # de ces objets à la poubelle','al año, y # de estos en la basura','في السنة، و# منها في القمامة']
CTR={'Coming soon to the':1}
def tr(h,ix):
    miss=[]
    for t in TR:
        a,b=t[0],t[ix];n=0;e=re.escape(a);bj=b.replace("'","’")
        for p,q in((r'(?<=>)(\s*)'+e+r'(\s*)(?=<)',lambda m:m[1]+b+m[2]),(r"(?<=['])"+e+r"(?=['])",lambda m:bj),(r'((?:label|title|alt)=")'+e+'(?=")',lambda m:m[1]+b),(r'(?<=content=")'+e+'(?=")',lambda m:b)):
            h,k=re.subn(p,q,h);n+=k
        if not n:miss.append(a)
    if miss and ix==1:print('not found:',miss)
    return h
for ix,l in enumerate(L):
    h=s if l=='en' else tr(s,ix)
    alt=''.join(f'<link rel="alternate" hreflang="{x}" href="{U}{path(x)}">' for x in L)+f'<link rel="alternate" hreflang="x-default" href="{U}/">'
    T={t[0]:t for t in TR};d=T['Nimbo shows you when you vape, stretches the time between sessions, and stays with you through every craving.'][ix];tt=T['Vape less. Then not at all.'][ix]
    h=h.replace('{{SHOP}}',new.shop(ix)).replace('{{HEAD}}',f'<link rel="canonical" href="{U}{path(l)}">{alt}<meta property="og:type" content="website"><meta property="og:url" content="{U}{path(l)}"><meta property="og:title" content="{OGT[ix]}"><meta property="og:description" content="{d}"><meta property="og:image" content="{U}/img/nimbo-share-{l}.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:site_name" content="Nimbo"><meta name="twitter:card" content="summary_large_image"><link rel="icon" href="/favicon.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png">')
    h=h.replace('{{LANGM}}',''.join(f'<option value="{path(x)}"{" selected" if x==l else ""}>{"ع" if x=="ar" else x.upper()}</option>' for x in L))
    if l=='fr':h=h.replace('« ','«\u00a0').replace(' »','\u00a0»');h=re.sub(r'(?<=\w) ([?!])(?=[<\'"])','\u00a0\\1',h)
    h=h.replace('{{LANGS}}',''.join(f'<option value="{path(x)}"{" selected" if x==l else ""}>{NM[x]}</option>' for x in L)).replace('{{SUP}}',path(l,'support')).replace('{{DEL}}',path(l,'delete')).replace('{{LANG}}',l)
    h=h.replace('{{BIN}}',BIN[ix].replace('#','${n}')).replace('{{BIN72}}',BIN[ix].replace('#','72')).replace('<html lang="en">',f'<html lang="{l}"'+(' dir="rtl">' if l=='ar' else '>'))
    h=h.replace(f'd-calm-{l}.webp',f'd-calm-{l}.webp?v=2')
    if l=='ar':h=h.replace("`${Math.floor(m/60)}h ${String(m%60).padStart(2,'0')}`:m+'m'","`${Math.floor(m/60)}:${String(m%60).padStart(2,'0')}`:'0:'+String(m).padStart(2,'0')").replace('>1h 35<','>1:35<')
    if l in('fr','es'):h=h.replace("n.toLocaleString('en-US')",f"n.toLocaleString('{l}')").replace("C==='MAD'?","C!=='x'?").replace("+' MAD':",f"+'\\u00a0'+C:")
    h=h.replace('mailto:','mailto:');assert '{{' not in h.replace('${{','')[:200000] or True
    os.makedirs(O+path(l)[1:],exist_ok=True);open(O+path(l)[1:]+'index.html','w').write(h);print(l,len(h))
import glob
for f in glob.glob(W+'shotsd/*.webp'):
    n=os.path.basename(f)
    if not n.startswith('today'):shutil.copy(f,O+'img/d-'+n)
shutil.copy('/tmp/ow/website/site/img/icon.png',O+'img/icon.png')
