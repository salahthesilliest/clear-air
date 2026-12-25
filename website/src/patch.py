s=open('old.b.py').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]);s=s.replace(a,b)
r("r('Store versions come later.','The App Store version is on its way.');r('It’s free and works today. The App Store and Google Play versions come later.','It works today. The App Store version is on its way.')\n","")
i=s.index('# ---- one store only');j=s.index('# ---- cards: a friend')
new=r'''# ---- the stores: "coming soon" until Apple publishes Nimbo, then the real badge by itself (/api/live)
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
'''
new=new.replace('''r("$('#mfit').innerHTML=","['#bst','#mbst']''','''#X''')
import re
new=re.sub(r'#X.*\n','',new)
s=s[:i]+new+s[j:]
r('''r("/* levels */\\n$('#ml')","$('#mfit')''','''r("/* levels */\\n$('#ml')","$('#mbst').innerHTML=cloud('proud',240,false,false,{skin:'classic',eyes:'shades',hand:'matcha'});$('#mfit')''')
css='''.s1{display:none!important}.live .s0{display:none!important}.live span.s1{display:inline!important}.live p.s1{display:block!important}.live div.s1{display:flex!important}.bdg{display:flex;flex-direction:column;align-items:center;gap:7px}.bdg img{height:54px;width:auto;display:block}.bdg small{font:600 14.5px/1.2 var(--fb);color:inherit}.cta{align-items:flex-start}.cta .btn{min-height:54px}
.sto{display:flex;flex-wrap:wrap;gap:12px;margin-top:24px}.sto .st:active{transform:none}.mean{margin-top:38px;padding-top:34px;border-top:1.5px solid rgba(255,255,255,.16)}.mean h3{font:700 clamp(23px,2.5vw,32px)/1.2 var(--fh);letter-spacing:-.04em;color:#fff;margin:0}.mean p{margin:10px 0 0;max-width:34em;color:#D3E4E8;line-height:1.5}.m8 .mean p{font-size:17px}
#steps li,#mstep li{display:grid;grid-template-columns:44px minmax(0,1fr);column-gap:14px;align-content:start;align-items:start}#steps li::before,#mstep li::before{grid-row:span 2;margin:0;align-self:start}.pc{order:-1;grid-column:1/-1;height:96px;margin-bottom:16px;border-radius:20px;background:rgba(255,255,255,.09);display:flex;align-items:center;justify-content:center;gap:16px;direction:ltr;color:#fff;padding:0 14px}.pc svg{width:26px;height:26px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;flex:none}.pc .dm{opacity:.38}.pc .hi{box-sizing:content-box;padding:11px;border-radius:50%;background:var(--mint);color:#06251F}.pc .dt{stroke-width:4}.pc .ur{display:block;font:600 15px var(--fb)!important;background:rgba(255,255,255,.14);border-radius:20px;padding:11px 18px;white-space:nowrap}.pc .mr{display:flex!important;align-items:center;justify-content:space-between;gap:12px;font:600 15.5px/1.2 var(--fb)!important;background:#fff;color:#0F2B33;border-radius:15px;padding:12px 15px;width:min(250px,100%)}.pc .mr svg{width:23px;height:23px}
.best{text-align:center;display:flex;flex-direction:column;align-items:center}.best h2{font-size:clamp(34px,5.6vw,78px);letter-spacing:-.055em;line-height:1.05;max-width:13em}.bn svg{width:100%;height:auto;display:block}.best .bn{width:230px;margin-bottom:18px}.bs{margin-top:20px;font-size:clamp(18px,1.5vw,21px);line-height:1.5}.ofr{margin:30px auto 0;max-width:680px;background:#fff;border-radius:32px;padding:28px 34px}.ofr b{display:block;font:700 clamp(21px,2vw,27px)/1.25 var(--fh);letter-spacing:-.04em}.ofr span{display:block;margin-top:12px;font-size:17px;line-height:1.5;color:#33525E}.best .btn{margin-top:28px}
.m75{background:#3DDC97;text-align:center;padding-top:40px!important}.m75 .bn{display:block;width:170px;margin:0 auto 14px}.m75 h2{font-size:clamp(32px,9.4vw,42px)!important}.m75 .bs{margin-top:14px;font-size:18px}.m75 .ofr{margin-top:22px;border-radius:26px;padding:22px 20px;text-align:start}.m75 .btn{margin-top:20px;background:#0F2B33;color:#fff}
[dir=rtl] .ofr b,[dir=rtl] .mean h3{letter-spacing:0;line-height:1.5}.tst{display:block;width:max-content;max-width:100%;margin:16px auto 0;font-weight:600;font-size:16px;text-decoration:underline;text-underline-offset:4px;color:inherit}
@media(max-width:760px){.sto .st{flex:1 1 150px;max-width:none}}.m8 .sto .st{flex:1 1 150px;max-width:none;padding:0 10px 0 12px;font-size:17px;gap:9px}
'''
r(".mst .st{max-width:none!important",css+".mst{flex-wrap:wrap}.mst .st{max-width:none!important")
r('''r("$('#moon').innerHTML=cloud('sleepy',200);",'')''','''r("$('#moon').innerHTML=cloud('sleepy',200);","$('#bst').innerHTML=cloud('proud',240,false,false,{skin:'classic',eyes:'shades',hand:'matcha'});")''')
i=s.index('# ---- languages, links');s=s[:i]+"# ---- newer blocks (new.py)\nimport sys;sys.path.insert(0,W);import new\nTR+=[t for t in new.words() if t[0] not in {x[0] for x in TR}];TR.sort(key=lambda t:-len(t[0]))\ns=new.apply(s,stores)\n"+s[i:]
r("h=h.replace('{{HEAD}}'","h=h.replace('{{SHOP}}',new.shop(ix)).replace('{{HEAD}}'")
r("    if l=='fr':h=re.sub(","    if l=='fr':h=h.replace('« ','«\\u00a0').replace(' »','\\u00a0»');h=re.sub(")
open('old.py','w').write(s)
r("    if l=='fr':h=re.sub(","    if l=='fr':h=h.replace('« ','«\\u00a0').replace(' »','\\u00a0»');h=re.sub(") if 0 else None
w=[x for x in open('skywords.b.txt').read().split('\n') if x]
drop=('Use it today. No store needed.|','Nimbo already runs on your phone.','It works today. The App Store version','Put it on your phone|','The square with an arrow pointing up|','The square with an arrow pointing up.|')
n=len(w);w=[x for x in w if not x.startswith(drop)];print('dropped',n-len(w))
add='''Get Nimbo on your phone.|Nimbo sur ton téléphone.|Nimbo en tu móvil.|نيمبو على هاتفك.
Get Nimbo on your phone|Nimbo sur ton téléphone|Nimbo en tu móvil|نيمبو على هاتفك
Coming soon to the App Store, for iPhone and Apple Watch. Google Play comes next.|Bientôt sur l’App Store, pour iPhone et Apple Watch. Google Play arrive ensuite.|Muy pronto en App Store, para iPhone y Apple Watch. Después llegará a Google Play.|قريباً على App Store للآيفون وساعة آبل. وبعدها على Google Play.
Now available on iPhone and Apple Watch. Coming soon to Google Play.|Disponible sur iPhone et Apple Watch. Bientôt sur Google Play.|Ya disponible en iPhone y Apple Watch. Muy pronto en Google Play.|متوفر الآن على الآيفون وساعة آبل. وقريباً على Google Play.
In the meantime, use it on the web|En attendant, utilise-le sur le web|Mientras tanto, úsalo en la web|في هذه الأثناء، استعمله على الويب
You can also use it on the web|Tu peux aussi l’utiliser sur le web|También puedes usarlo en la web|يمكنك أيضاً استعماله على الويب
Nimbo works in your browser today. Sign in the same way in the app later, and your log is there.|Nimbo marche déjà dans ton navigateur. Plus tard, connecte-toi de la même façon dans l’app et tu retrouves ton journal.|Nimbo ya funciona en tu navegador. Después, entra igual en la app y tu registro estará ahí.|نيمبو يعمل اليوم في متصفحك. لاحقاً، سجّل الدخول بنفس الطريقة في التطبيق وستجد سجلك.
The square with an arrow pointing up. If you don’t see it, tap the three dots first.|Le carré avec une flèche vers le haut. S’il n’est pas là, touche d’abord les trois points.|El cuadrado con una flecha hacia arriba. Si no lo ves, toca antes los tres puntos.|المربع الذي فيه سهم للأعلى. إن لم تجده، اضغط النقاط الثلاث أولاً.
Add to Home Screen|Sur l’écran d’accueil|Añadir a pantalla de inicio|إضافة إلى الشاشة الرئيسية
Add to Home screen|Ajouter à l’écran d’accueil|Añadir a pantalla de inicio|الإضافة إلى الشاشة الرئيسية
Download on the App Store|Télécharger dans l’App Store|Descárgalo en App Store|حمّله من App Store
Hands down the best vape-quitting app in the world.|De loin la meilleure app au monde pour arrêter la vape.|Sin duda, la mejor app del mundo para dejar el vapeo.|أفضل تطبيق في العالم لترك الفيب، بلا منازع.
We made it, so of course we say that. Try it and judge for yourself.|C’est nous qui l’avons faite, alors forcément on le dit. Essaie-la et juge par toi-même.|La hicimos nosotros, así que claro que lo decimos. Pruébala y juzga tú.|نحن من صنعه، فمن الطبيعي أن نقول ذلك. جرّبه واحكم بنفسك.
We made it, so of course we say that. Try it, then tell us what you really think.|C’est nous qui l’avons faite, alors forcément on le dit. Essaie-la, puis dis-nous ce que tu en penses vraiment.|La hicimos nosotros, así que claro que lo decimos. Pruébala y dinos lo que piensas de verdad.|نحن من صنعه، فمن الطبيعي أن نقول ذلك. جرّبه ثم أخبرنا برأيك بصراحة.
Be one of our first testers. Everything in Nimbo stays free for you until 2028.|Fais partie des premiers testeurs. Tout dans Nimbo reste gratuit pour toi jusqu’en 2028.|Sé de los primeros en probarla. Todo en Nimbo será gratis para ti hasta 2028.|كن من أوائل المجرّبين. كل شيء في نيمبو يبقى مجانياً لك حتى 2028.
Sign up before we launch on the App Store. In exchange, tell us what you love and what to fix, right inside Nimbo.|Inscris-toi avant la sortie sur l’App Store. En échange, dis-nous ce que tu aimes et ce qu’il faut corriger, directement dans Nimbo.|Regístrate antes de que salga en App Store. A cambio, dinos qué te encanta y qué hay que arreglar, dentro de Nimbo.|سجّل قبل إطلاقه على App Store. وفي المقابل، أخبرنا بما يعجبك وما يجب إصلاحه، من داخل نيمبو.
Become a first tester|Devenir testeur|Quiero probarla|أريد أن أجرّبه
First testers get everything free until 2028|Premiers testeurs : tout est gratuit jusqu’en 2028|Primeros en probarla: todo gratis hasta 2028|أوائل المجرّبين: كل شيء مجاني حتى 2028
Coming soon to|Bientôt sur|Muy pronto en|قريباً على'''.split('\n')+open('/home/claude/web/newwords.txt').read().strip().split('\n')
have={x.split('|')[0] for x in w}
for x in add:
    assert x.count('|')==3
    if x.split('|')[0] not in have:w.append(x)
open('skywords.txt','w').write('\n'.join(w)+'\n')
