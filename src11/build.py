import re,json,base64,subprocess,sys
subprocess.run([sys.executable,'c.py'],check=True)
s=open('base.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:110],s.count(a));s=s.replace(a,b)
# no more Home Screen web app
r('<link rel="manifest" href="/manifest.json">\n','');r('<link rel="apple-touch-icon" href="/apple-touch-icon.png?v=4">\n','')
# guessed hours never count as a long wait; Apple Health nights
r("let CUTS={},CUTK='';","let CUTS={},CUTK='';const HBED={};/* nights from Apple Health, by morning */")
r("const b=(S.bed||{})[ck(m)];let c=mid;","const b=(S.bed||{})[ck(m)]||(HBED[ck(m)]||[])[0];let c=mid;")
r("bd=(S.bed||{})[ck(m)],st=","hb=HBED[ck(m)];if(hb){if(hb[1]>a&&hb[0]<b)out.push([hb[0],hb[1]]);continue}const bd=(S.bed||{})[ck(m)],st=")
r("l._tgt=null;if(l.est)return;const pr=pv;","l._tgt=null;if(l.est){if(l.cu)pv=null;return}const pr=pv;")
r("l._early=false;if(l.est)return;const pr=pv;","l._early=false;if(l.est){if(l.cu)pv=null;return}const pr=pv;")
r("if(p&&l.quick&&","if(p&&l.quick&&!p.est&&!l.est&&")
# craving screen
r("${icb('iPlc','image','k4','Change place')}","");i=s.index("  /* the background */");j=s.index("  /* call, text */",i);s=s[:i]+s[j:]
r("'k1','Call someone')","'k1','Call')");r("'k2','Text a friend')","'k2','Text')")
r('<span class="h cmR" id="cmT">3:00</span></div>','<span class="row" style="gap:8px"><button class="cmR" id="cmI" aria-label="Why breathe slowly?">${ic(\'info\',22,\'currentColor\',2.2)}</button><span class="h cmR" id="cmT">3:00</span></span></div>')
r("['Remember why',`<span translate","['Why you’re doing this',`<span translate");r("['Remember why','<span>Write my first reason</span>']","['Why you’re doing this','<span>Write my first reason</span>']")
i=s.index("  const callForm=()=>{");j=s.index("  const flo=()=>",i)
s=s[:i]+open('call.js').read()+s[j:]
# an easier flight
r("LV=Math.min(.85,(FL.n*.6+FL.best*1.5)/60),gap=()=>Math.min(flo()*.36,196-LV*60),SPD=()=>2.3+LV*1.7;","LV=Math.min(.8,(FL.n*.4+FL.best*1.2)/90),gap=()=>Math.min(flo()*.44,238-LV*52),SPD=()=>1.9+LV*1.2;")
r("vy=-(5.6+LV*.7)","vy=-(5.1+LV*.5)");r("(.3+LV*.08)*dt","(.255+LV*.06)*dt");r("lp.x<W-(230-LV*45)","lp.x<W-(262-LV*48)")
r("cx+Rr-5>p.x&&cx-Rr+5<p.x+PWd&&(cy-Rr+5<p.y||cy+Rr-5>p.y+p.g)","cx+Rr-8>p.x&&cx-Rr+8<p.x+PWd&&(cy-Rr+8<p.y||cy+Rr-8>p.y+p.g)")
# stats
r("const overStats=c=>","const overStats=c=>todayS(c),_ov0=c=>")
s=re.sub(r'"(Nimbo Plus is free for everyone while Nimbo is new\.|Free while Nimbo is new)":"[^"]*",?','',s)
s=s.replace('Nimbo Plus is free for everyone while Nimbo is new.','Nimbo Plus is free for our first testers.').replace('Free while Nimbo is new','Free for our first testers')
# badges wait for the ring
r("if(busy()||(h&&/holding|done/.test(h.className)))return;","if(busy()||TWEEN)return;")
r("||!!$('#tour')||!!document.querySelector('.pay');","||!!$('#tour')||!!$('#wn')||!!document.querySelector('.pay');")
r("S.v3=1;S.v4=1;S.v6=1;","S.v3=1;S.v4=1;S.v6=1;S.v11=2;")
r("else{checkBadges();if(!S.v6)gReady.then(","else{checkBadges();if((S.v11||0)<newsLv())gReady.then(")
r("noteItems().n?'<i class=\"nb\"></i>':''","nNew()?`<span class=\"nbn\">${nNew()}</span>`:''")
# plain words: until when to wait
r("'Next window in',`<div id=\"cd\">","'Wait until',`<div id=\"cd\">")
r("title:'Your window'","title:'Your wait'")
r("cloud('calm',92),'Next window in',durH(c.next-now,40),`Opens at ${hm(c.next)}`)","cloud('calm',92),'Wait until',`<div class=\"h big\" style=\"font-size:${hmD(c.next).length>6?28:40}px\">${hmD(c.next)}</div>`,`${fmtD(c.next-now)} to go`)")
r("kv(open?'Opened at':'Opens at',hm(c.next))","kv(open?'Your wait ended at':'Wait until',hmD(c.next))")
r("Wait past the opening and you earn <b>10 points an hour</b>.","Wait even longer and you earn <b>10 points an hour</b>.")
r("`Wait for your window 10 times`","`Reach your wait 10 times`");r("`Wait for your window ${g} times`","`Reach your wait ${g} times`")
r("['Window','The time your plan says is fine to vape.',null,'hour','b'],","");r("'The time between two sessions. Longer is better.'","'The time between two sessions. Nimbo tells you until when. Longer is better.'")
r("['hour','b','Follow your window','See when the next one opens',u.window,'window','See']","['hour','b','Check your wait','See until when to wait',u.window,'window','See']")
r("['chat','v','Talk to Nimbo','Report a bug or vote on ideas'","['chat','v','Nimbo is yours','Report a bug or vote on ideas'")
r("cloud('calm',76),'Next window in',durH(48e5,30),''","cloud('calm',76),'Wait until','<div class=\"h\" style=\"font-size:30px;color:#0F2B33\">17:40</div>',''")
r("'Wait for your window','A window is the time your plan says is fine to vape. Until then, you wait. Your waits get a little longer each step.'","'Wait a little longer','Nimbo shows one time: wait until then. Your waits get a little longer with each step.'")
r("'Waiting until your window opens'","'Finishing a wait'",s.count("'Waiting until your window opens'")) if "'Waiting until your window opens'" in s else None
r("GOOG.mail?'<b style=\"color:var(--tsk);font-size:14px\">Sign out</b>'","GOOG.mail?''")
i=s.index("P.privacy=()=>");j=s.index("\n",i);L=s[i:j]
L=L.replace("numRow()?rows([numRow()]):'',","");s=s[:i]+L+s[j:]
r("id:'gs',end:GOOG.mail?'':undefined}]):''","id:GOOG.mail?undefined:'gs',end:GOOG.mail?'':undefined},GOOG.mail&&{i:'out',k:'y',t:'Log out',s:'Your log stays safe with your account',id:'gs'}]):''")
r("'Sign out on this phone?','Your log stays safe with your account. Sign in again to see it here.','Sign out',true","'Log out?','Your log stays safe. Sign in again to see it here.','Log out',true")
# sources
r("['WHO','World Health Organization','who.int','What nobody knows yet'","['Addictive Behaviors','Study from 2004','pubmed.gov','Slow, deep breaths','People who smoke felt less craving and less tense after breathing slowly.','https://pubmed.ncbi.nlm.nih.gov/15135559/',1],\n['Frontiers','Frontiers in Human Neuroscience, 2018','pubmed.gov','Why breathing out slowly calms you','A review of 15 studies: slow breathing goes with a calmer heart rhythm and feeling more relaxed.','https://pubmed.ncbi.nlm.nih.gov/30245619/'],\n['Sleep','Study from 2019','pubmed.gov','Nicotine before bed','Nicotine in the 4 hours before bed went with more broken sleep.','https://pubmed.ncbi.nlm.nih.gov/31386152/',1],\n['WHO','World Health Organization','who.int','What nobody knows yet'")
r("say('','Your iPhone may ask for Face ID","say('','Your iPhone may ask for Face ID")
# only the iPhone app has its own icon
i=s.index("mu('Your icon changes right away.',15,'text-align:center'):");j=s.index("),\n bind(el){const mark",i)
s=s[:i]+"mu('Your icon changes right away.',15,'text-align:center'):mu('Choosing an icon works in the iPhone app.',15,'text-align:center')"+s[j:]
i=s.index("  if(st==='none')return openSheet(");j=s.index("\n",i);s=s[:i]+"  if(st==='none')return toast('They work in the iPhone app');"+s[j:]
# how Nimbo works: the studies
r("'<button class=\"btn ghost\" id=\"tr\">Show me around the screen</button>'","rows([{i:'shield',k:'b',t:'Where this comes from',s:'The studies and services behind it',go:'src'}]),'<button class=\"btn ghost\" id=\"tr\">Show me around the screen</button>'")
# ---- what the new iPhone app needs ----
r("txt:{wait:LX('Next window in'),","added:[...Array(60)].map((_,i)=>LX(`${plural(i+1,'puff')} added`)),txt:{until:LX('Wait until'),left:LX('58m left').replace(/58\\s?\\p{L}*/u,'%1$@'),ptd:LX('puffs today'),wait:LX('Next window in'),")
r("txt:W.txt,puff:W.puff,lang:LG}}","txt:W.txt,puff:W.puff,added:W.added,wk:[6,5,4,3,2,1,0].map(i=>dayPuffs(dayAgo(i))),v6:[6,5,4,3,2,1].map(i=>dayPuffs(dayAgo(i))),yd:S.logs.filter(l=>l.t>=dayFrom(dayAgo(1))&&l.t<dayTo(dayAgo(1))).map(l=>[Math.round(l.t+(dayFrom(now)-dayFrom(dayAgo(1)))),+l.puffs||0]),lang:LG}}")
r("if(p.go&&!busy()){if(p.go==='log')","if(p.go&&/:/.test(p.go))budGo(p.go);else if(p.go&&!busy()){if(p.go==='log')")
r("p.go==='buddies'||p.go==='icons')","p.go==='buddies'||p.go==='icons'||['missions','report','window','calendar','sleep'].includes(p.go))")
# the module goes in before the first screen is drawn
css=open('ui.css').read()
m=re.search(r'\n</style>\n</head>',s);s=s[:m.start()]+'\n/* ---- 1.1 ---- */\n'+css+s[m.start():]
wf={k:"data:image/webp;base64,"+base64.b64encode(open(f"/home/claude/v4/{k}.webp","rb").read()).decode() for k in("wblue","wblack")}
mod="const WFB="+json.dumps(wf)+";\n"+open('mod.js').read().replace('"@@CONTENT@@";',open('d.js').read())+"\n"+open('bar.js').read()+"\ndrawTabs();\n"
r("/* ================= iPhone Duo =================",mod+"/* ================= iPhone Duo =================")
r('<span class="mu">${w.n} of ${w.L} today</span><span style="position:absolute;right:12px;bottom:12px;','<span class="mu">${w.n} of ${w.L} today</span><span style="position:absolute;inset-inline-start:7px;bottom:7px">${cloud("happy",66,false)}</span><span style="position:absolute;inset-inline-end:12px;bottom:12px;')
exec(open('fix12.py').read())
try:
    LT=json.load(open('tr.json'))
    i=s.index('const LD={"fr":{')
    for l in('fr','es','ar'):
        k='"%s":{'%l;p=s.index(k,i)+len(k)
        s=s[:p]+''.join(json.dumps(a,ensure_ascii=False)+':'+json.dumps(b,ensure_ascii=False)+',' for a,b in LT[l].items())+s[p:]
except FileNotFoundError:pass
s=s.replace('</script>','</script>')
open('/tmp/gn/public/index.html','w').write(s);print(len(s))
