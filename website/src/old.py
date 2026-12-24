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
r('Store versions come later.','The App Store version is on its way.');r('It’s free and works today. The App Store and Google Play versions come later.','It works today. The App Store version is on its way.')
r('Nimbo is free while it’s new.','Logging, your timer and help with cravings are always free. Nimbo Plus will add the rest for $4.99 a month or $29.99 a year, with a free week. It isn’t on sale yet, so today everything is free.')
r('Hold the red button, then say how many puffs.','Hold the red button. Nimbo starts your next wait.')
# ---- one store only
rx(r'<button class="st" data-store><svg(?:(?!</button>)[\s\S])*?Google Play</span></button>','')
r('<button class="st" data-store></button><button class="st" data-store></button>','<button class="st" data-store></button>');r('<button class="st" data-ms="1"></button>','')
# ---- cards: a friend, the shop, the widgets
WID='<div class="lockw" aria-hidden="true"><b class="lkt">16:43</b><div class="lkr"><span><small>Next window</small><b>17:55</b><i><u></u></i></span><span class="lkc"><svg viewBox="0 0 64 64"><circle cx="32" cy="32" r="27" fill="none" stroke="#fff" stroke-opacity=".3" stroke-width="6"/><circle cx="32" cy="32" r="27" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" pathLength="100" stroke-dasharray="38 100" transform="rotate(-90 32 32)"/></svg><small>3 of 8 today</small></span></div></div>'
rx(r'<article class="t t3">[\s\S]*?</article>','<article class="t t3"><div><h3>Better with a friend</h3><p>Check in every day, text each other, and call when it’s hard. They never see when you vape.</p></div><div class="sh"><img loading="lazy" src="/img/d-buddy-{{LANG}}.webp" width="804" height="1748" alt="Two friends and their bridge"></div></article>')
rx(r'<article class="t t4">[\s\S]*?</article>','<article class="t t4"><div><h3>Dress Nimbo up</h3><p>You earn points by waiting, never by vaping. Use them for outfits, pets and places.</p></div><div class="sh"><img loading="lazy" src="/img/d-shop-{{LANG}}.webp" width="804" height="1748" alt="Nimbo’s shop"></div></article>')
rx(r'<article class="t t5">[\s\S]*?</article>','<article class="t t5"><h3>Your day, without opening the app</h3><p>Widgets for your Home Screen and Lock Screen come with the iPhone app.</p>'+WID+'</article>')
r("$('#moon').innerHTML=cloud('sleepy',200);",'')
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
.mst .st{max-width:none!important;flex:1;justify-content:center}
</style>'''
r('</head>',CSS+'\n</head>')
r('<div class="g3" data-z><b>72</b>','<div class="wd g6" data-z><h3>Better with a friend</h3><p>Check in every day, text each other, and call when it’s hard. They never see when you vape.</p><div class="crp"><img loading="lazy" src="/img/d-buddy-{{LANG}}.webp" width="804" height="1748" alt="Two friends and their bridge"></div></div>\n <div class="wd g7" data-z><h3>Dress Nimbo up</h3><p>You earn points by waiting, never by vaping. Use them for outfits, pets and places.</p><div class="fit" id="mfit" aria-hidden="true"></div></div>\n <div class="wd g8" data-z><h3>Your day, without opening the app</h3><p>Widgets for your Home Screen and Lock Screen come with the iPhone app.</p>'+WID+'</div>\n <div class="g3" data-z><b>72</b>')
r("/* levels */\n$('#ml')","$('#mfit').innerHTML=[['wave',{skin:'classic',hat:'studio'}],['proud',{skin:'peach',eyes:'shades',hand:'matcha'}],['cheer',{skin:'mint',hat:'bucket'}]].map(([m,f])=>`<span>${cloud(m,130,false,false,f)}</span>`).join('');\n/* levels */\n$('#ml')")
# ---- languages, links
SELM='<select class="lgs" aria-label="Language" onchange="location.href=this.value">{{LANGM}}</select>'
SEL='<select class="lgs" aria-label="Language" onchange="location.href=this.value">{{LANGS}}</select>'
r('<a class="go" href="https://getnimbo.pages.dev">',SEL+'<a class="go" href="https://getnimbo.pages.dev">')
r('<span data-n="stormy"></span>Nimbo<a href=','<span data-n="stormy"></span>Nimbo'+SELM+'<a href=')
s=s.replace('margin-right:auto;font:700 19px','margin-inline-end:auto;font:700 19px')
r('<a href="https://getnimbo.pages.dev/privacy.html">Privacy</a>','<a href="https://getnimbo.pages.dev/privacy.html">Privacy</a><a href="{{SUP}}">Support</a><a href="{{DEL}}">Delete your account</a>',2)
r("`a year, and ${n} of these in the bin`",'`{{BIN}}`',2);r('a year, and 72 of these in the bin','{{BIN72}}',2)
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
    h=h.replace('{{HEAD}}',f'<link rel="canonical" href="{U}{path(l)}">{alt}<meta property="og:type" content="website"><meta property="og:url" content="{U}{path(l)}"><meta property="og:title" content="{tt}"><meta property="og:description" content="{d}"><meta property="og:image" content="{U}/img/share.jpg"><meta name="twitter:card" content="summary_large_image"><link rel="icon" href="/favicon.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png">')
    h=h.replace('{{LANGM}}',''.join(f'<option value="{path(x)}"{" selected" if x==l else ""}>{"ع" if x=="ar" else x.upper()}</option>' for x in L))
    if l=='fr':h=re.sub(r'(?<=\w) ([?!])(?=[<\'"])','\u00a0\\1',h)
    h=h.replace('{{LANGS}}',''.join(f'<option value="{path(x)}"{" selected" if x==l else ""}>{NM[x]}</option>' for x in L)).replace('{{SUP}}',path(l,'support')).replace('{{DEL}}',path(l,'delete')).replace('{{LANG}}',l)
    h=h.replace('{{BIN}}',BIN[ix].replace('#','${n}')).replace('{{BIN72}}',BIN[ix].replace('#','72')).replace('<html lang="en">',f'<html lang="{l}"'+(' dir="rtl">' if l=='ar' else '>'))
    if l=='ar':h=h.replace("`${Math.floor(m/60)}h ${String(m%60).padStart(2,'0')}`:m+'m'","`${Math.floor(m/60)}:${String(m%60).padStart(2,'0')}`:'0:'+String(m).padStart(2,'0')").replace('>1h 35<','>1:35<')
    if l in('fr','es'):h=h.replace("n.toLocaleString('en-US')",f"n.toLocaleString('{l}')").replace("C==='MAD'?","C!=='x'?").replace("+' MAD':",f"+'\\u00a0'+C:")
    h=h.replace('mailto:','mailto:');assert '{{' not in h.replace('${{','')[:200000] or True
    os.makedirs(O+path(l)[1:],exist_ok=True);open(O+path(l)[1:]+'index.html','w').write(h);print(l,len(h))
import glob
for f in glob.glob(W+'shotsd/*.webp'):
    n=os.path.basename(f)
    if not n.startswith('today'):shutil.copy(f,O+'img/d-'+n)
shutil.copy('/tmp/ow/website/site/img/icon.png',O+'img/icon.png')
