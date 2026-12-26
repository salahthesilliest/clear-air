# builds the pieces that come from the approved preview, with real data
import re
V='/home/claude/v4/'
p1=open(V+'proto.js').read();p2=open(V+'proto2.js').read();p3=open(V+'proto3.js').read();nw=open(V+'news.js').read()
def cut(s,a,b,inc=False):
    i=s.index(a);j=s.index(b,i+len(a));return s[i:j]
def r(s,a,b,n=1):
    assert s.count(a)==n,(a[:90],s.count(a));return s.replace(a,b)
B={}
# turtle
B['TURTLE']=cut(p2,'/* ---------- the turtle','/* ---------- main page: the ring')
# ring
t=cut(p2,'async function ringSeq','newLog=async function')
B['RING']=t
# hold
B['HOLD']=cut(p3,'const LMP=','let PRE=null;')
# icons + categories
t=cut(p3,'/* ---------- repeat while','P.cats=()=>')
CICL=re.search(r'const CIC=\{.*?\};\n',p2).group(0)
t=r(t,"/* ---------- your categories, all of them, and a new one ---------- */\n","/* ---------- your categories, all of them, and a new one ---------- */\n"+CICL)
G=[('game',r"gam(e|ing)|jeu|jug|console|ps5|xbox|لعب|ألعاب|بلاي"),('car',r"driv|\bcar\b|voiture|condu|traffic|coche|سيارة|قيادة"),('tv',r"\btv\b|film|movie|s[eé]rie|netflix|t[eé]l[eé]v|pel[ií]cula|تلفاز|فيلم|مسلسل"),('phone',r"\bcall|phone|scroll|tik ?tok|insta|appel|m[oó]vil|llamad|هاتف|مكالمة"),('note',r"musi|song|m[uú]sica|موسيق|أغان"),('glass',r"drink|\bbar\b|beer|part[yi]|alcohol|soir|club|wine|fiesta|beber|cerveza|حفل|سهرة"),('cup',r"coffee|\btea\b|caf[eé]|th[eé]\b|قهوة|شاي"),('plate',r"\beat|food|lunch|dinner|meal|repas|manger|comida|cena|أكل|غداء|عشاء|طعام"),('work',r"work\b|boss|meeting|office|travail|bureau|r[eé]uni|trabajo|jefe|عمل|اجتماع|مكتب"),('book',r"stud|exam|school|class|homework|[eé]tud|[eé]cole|escuela|دراسة|امتحان|مدرسة"),('laptop',r"comput|\bcode|laptop|e-?mail|ordi|حاسوب"),('gym',r"\bgym|sport|training|workout|deporte|رياضة|نادي"),('home',r"\bhome|house|maison|casa|منزل|بيت"),('moon',r"\bbed|sleep|night|dorm|nuit|noche|نوم|ليل"),('shoe',r"walk|march|camina|مشي"),('ball',r"foot|soccer|match|\bball|f[uú]tbol|كرة|مباراة"),('bag',r"shop|\bmall|store|courses|compras|تسوق"),('bus',r"\bbus|tram|\btrain\b|metro|m[eé]tro|commut|حافلة|قطار|ترام"),('plane',r"travel|\btrip|flight|airport|voyag|viaj|vuelo|سفر|طائرة"),('users',r"friend|people|famil|\bami|amig|gente|أصدقاء|صديق|عائلة|ناس"),('health',r"\blove|\bdate|wife|husband|amour|amor|novi[oa]|حب|زوج"),('paw',r"\b(dog|cat|pet)s?\b|chien|\bchat\b|perro|gato|كلب|قط"),('sadf',r"\bsad|alone|\bcry|lonel|triste|seul|\bsol[oa]\b|حزن|حزين|وحيد|وحدة"),('smile',r"happy|celebr|heureu|content|feliz|سعيد|فرح"),('bolt',r"angry|\bargu|fight|nerv|col[eè]re|disput|enfad|enoj|pelea|غضب|غاضب|توتر|شجار")]
i=t.index("CGS=[[");j=t.index("],cGuess",i)
t=t[:i]+"CGS=["+",".join("[/%s/i,'%s']"%(re_,k) for k,re_ in G)+t[j:]
t=t.replace("\\b(dog|cat|pet)s?\\b","\\b(?:dog|cat|pet)s?\\b")
t=r(t,'aria-label="${k}">${ic(k,21','aria-label="Icon ${CPIC.indexOf(k)+1}">${ic(k,21')
t=r(t,"value=\"${c?esc(c.n):''}\"","value=\"${c?esc(CIC[c.n]?LX(c.n):c.n):''}\"")
t=r(t,"const v=i.value.trim().replace(/,/g,' ');if(!v)return i.focus();","let v=i.value.trim().replace(/,/g,' ');if(!v)return i.focus();if(c&&v===LX(c.n))v=c.n;")
t=r(t,"S.cats=[...cats(),c];sel.add(c.n);","S.cats=[...cats(),c];syncCats();save(true);sel.add(c.n);")
t+=r"""P.cats=()=>({title:'Categories',html:pg(mu('What sets you off. Tap one to change its name or icon.',14.5),rows(cats().map((c,i)=>({i:cIc(c),k:'bgrvy'[i%5],t:CIC[c.n]?esc(c.n):`<span translate="no">${esc(c.n)}</span>`,s:'',attr:`data-ed="${i}"`,end:ic('pen',17,'var(--mu)')}))),'<button class="btn" data-ca>+ Add a category</button>',S.cats?'<button class="btn text" data-cr>Restore the default list</button>':''),bind(el){const setC=a=>{S.cats=a;syncCats();save(true);refreshTop();renderTab(TAB,false)},ed=i=>{const c=i==null?null:cats()[i];openSheet(`<div class="ls"><h2 class="h" style="margin-bottom:12px">${c?'Edit category':'New category'}</h2><div id="cfB"></div>${c?'<button class="btn text" data-rm style="color:var(--tco)">Remove</button>':''}</div>`,sh=>{catForm(sh.querySelector('#cfB'),c,x=>{const a=cats().map(y=>({...y}));if(c){a[i]={...c,...x};/* past sessions get the new name too */if(x.n!==c.n)S.logs.forEach(l=>{const t=trigs(l.trig);if(t.includes(c.n)){l.trig=t.map(z=>z===c.n?x.n:z).join(', ');l.e=Date.now()}})}else a.push(x);closeSheet();setC(a)},closeSheet);const r=sh.querySelector('[data-rm]');if(r)r.onclick=()=>{closeSheet();setC(cats().filter((_,j)=>j!==i));toast('Removed. Past sessions keep it.')}})};el.querySelectorAll('[data-ed]').forEach(b=>b.onclick=()=>ed(+b.dataset.ed));el.querySelector('[data-ca]').onclick=()=>ed(null);const cr=el.querySelector('[data-cr]');if(cr)cr.onclick=async()=>{if(await ask('Restore the default list?','Your own categories leave the list. Past sessions keep them.','Restore'))setC(null)}}});
/* a time typed today can belong to last night */
const tIn=d=>`${String(new Date(d).getHours()).padStart(2,'0')}:${String(new Date(d).getMinutes()).padStart(2,'0')}`,atT=v=>{const [a,b]=v.split(':').map(Number),d=new Date();d.setHours(a,b,0,0);let t=+d;if(t>Date.now()&&Date.now()-(t-DAY)<14*H)t-=DAY;return t};
"""
B['CATS']=t
# log sheet
t=cut(p3,'logSheet=function(l,pre){','/* ---------- catch up: one session')
t=r(t,'logSheet=function(l,pre){let n=+l.puffs||5,mood=\'\',w=\'Just now\',t=l.t;const sel=new Set(),','const usualP=()=>{const T=typical();return T.n&&sorted().filter(l=>!l.est).length>4?T.p:S.set.puffs||5};\nfunction logSheet(l,pre,ed){let n=+l.puffs||5,mood=\'\',t=l.t;const sel=new Set(trigs(l.trig)),')
t=r(t,'<h2 class="h">Logged</h2>',"<h2 class=\"h\">${ed?'Edit session':'Logged'}</h2>")
t=r(t,"${ic('undo',16,'currentColor',2.3)}Undo</button>","${ic(ed?'trash':'undo',16,'currentColor',2.3)}${ed?'Remove':'Undo'}</button>")
t=r(t,'Your usual is ${S.set.puffs}','Your usual is ${usualP()}')
t=r(t,'<div class="lsc"><b>When?</b>',"${ed?'':`<div class=\"lsc\"><b>When?</b>")
t=r(t,'aria-label="Time"></div></div>\n','aria-label="Time"></div></div>`}\n')
t=r(t,"${moodRow('')}","${moodRow(l.mood||'')}")
t=r(t,"<button class=\"btn text\" id=\"mo\">${long?`Nothing logged since ${hm(pr.t)}. `:''}Forgot more? Catch up</button>","${ed?'':`<button class=\"btn text\" id=\"mo\">${long?`<span>Nothing logged since ${hm(pr.t)}.</span> `:''}<span>Forgot more? Catch up</span></button>`}")
t=r(t,"const tm=q('.tmf');sh.querySelectorAll('[data-t]')","const tm=q('.tmf');if(tm)sh.querySelectorAll('[data-t]')")
t=r(t,"tm.firstChild.onchange=","if(tm)tm.firstChild.onchange=")
t=r(t,"const sv=()=>{l.puffs=n;l.trig=[...sel].join(', ');if(mood)l.mood=mood;l.t=t;S.logs.sort((a,b)=>a.t-b.t);sheetClose=null;save(true)};","const sv=()=>{const x=S.logs.find(y=>y.id===l.id);sheetClose=null;if(!x)return;x.puffs=n;x.trig=[...sel].join(', ');if(mood)x.mood=mood;if(!ed&&t!==x.t)x.t=Math.round(t);x.e=Date.now();if(!ed)S.set.puffs=n;S.logs.sort((a,b)=>a.t-b.t);save(true)};")
t=r(t,"closeSheet();save(true);renderTab('today',false);toast('Removed')};","closeSheet();save();toast('Removed')};")
t=r(t,"if(pre)ringAfter(pre);else{renderTab('today',false);toast('Saved')}};q('#mo').onclick=()=>{sv();renderTab('today',false);catchSheet('h',l.t)}},()=>pre?ringAfter(pre):renderTab('today',false))};","if(pre)ringAfter(pre);else{render();toast('Saved')}};const mo=q('#mo');if(mo)mo.onclick=()=>{sv();render();catchSheet('h',l.t)}},()=>pre?ringAfter(pre):render())}")
t+="/* every other way to log opens the same sheet: a widget, the watch, a craving that didn't pass */\nsessionSheet=(l,fresh)=>logSheet(l,null,!fresh);\n"
B['LOGSHEET']=t
# catch up
t=cut(p3,'function catchSheet(tab,upto){','/* ---------- settings: your name on top')
t=r(t,"const now=Date.now(),ty=typical(),c=calc(),","const now=Date.now(),ty=typical(),c=calc(),f0=c.L.length?sod(c.L[0].t):sod(now),")
t=r(t,"day=null,dm='',dn=ty.n,dp=ty.p;","day=null,dm='',dn=ty.n,dp=ty.p,wk=0,MSD=new Set(missedDays().map(d=>dk(+d)));const old=()=>[...Array(7)].some((_,i)=>MSD.has(dk(dayAgo(i+7))));if(![...Array(7)].some((_,i)=>MSD.has(dk(dayAgo(i))))&&old())wk=1;if(MSD.size===1)day=[...MSD][0];")
t=r(t,"const d=dayAgo(6-i),k=dk(d),m=MSD.has(k)&&!DN[k];return`<button class=\"${m?'ms':''}\" data-d7=\"${k}\" aria-pressed=\"${day===k}\"><i>${m?'?':ic('ok',17,'currentColor',2.8)}</i>${i===6?'Today':new Date(d).toLocaleDateString(LO(),{weekday:'short'})}</button>`}).join('')}</div></div>","const d=dayAgo(6-i+wk*7),k=dk(d),m=MSD.has(k),td=!wk&&i===6,no=sod(d)<f0;return`<button class=\"${m?'ms':''}\" data-d7=\"${k}\" data-w7=\"${td?1:no?2:0}\" aria-pressed=\"${day===k}\"><i ${td||no?'style=\"background:var(--track);color:var(--mu)\"':''}>${m?'?':td||no?'':ic('ok',17,'currentColor',2.8)}</i>${td?'Today':wday(d)}</button>`}).join('')}</div>${old()?`<button class=\"mini\" data-wk style=\"margin:10px auto 0;display:block\">${wk?'This week':'The week before'}</button>`:''}</div>")
t=r(t,"${cap1(new Date(dayAgo([...Array(7)].findIndex((_,i)=>dk(dayAgo(i))===day))).toLocaleDateString(","${cap1(new Date(dayAgo([...Array(14)].findIndex((_,i)=>dk(dayAgo(i))===day))).toLocaleDateString(")
t=r(t,"Your usual is ${S.set.puffs}","Your usual is ${usualP()}")
t=r(t,"q('#dr').textContent=dur();q('#ok').textContent=`Add ${plural(ns,'session')}, ${ns*np} puffs`;","q('#dr').textContent=dur();q('#ok').innerHTML=addT();",1)
t=r(t,'<button class="btn cgo" id="ok">Add ${plural(ns,\'session\')}, ${ns*np} puffs</button>','<button class="btn cgo" id="ok">${addT()}</button>')
t=r(t,"const draw=()=>","const addT=()=>`<span style=\"display:block\"><span>${`Add ${plural(ns,'session')}`}</span> · <span>${plural(ns*np,'puff')}</span></span>`;\n const draw=()=>")
t=r(t,"const k=b.dataset.d7;if(!MSD.has(k)||DN[k])return toast('This day is already logged');day=k;vib(6);draw()});","const k=b.dataset.d7;if(!MSD.has(k))return toast({0:'This day is already logged',1:'Today isn’t over yet',2:'That was before you started'}[b.dataset.w7]);day=k;vib(6);draw()});const w7=q('[data-wk]');if(w7)w7.onclick=()=>{wk^=1;vib(6);draw()};")
i=t.index("  q('#ok').onclick=()=>{");j=t.index(" openSheet(`<div class=\"ls cu\">")
t=t[:i]+r"""  q('#ok').onclick=()=>{const A=[],D=day,add=x=>{const l={id:rid(),trig:'',back:true,...x};S.logs.push(l);A.push(l.id)},und=()=>{const z=new Set(A);S.logs=S.logs.filter(l=>!z.has(l.id));if(D&&S.zero)delete S.zero[D];save()};if(T==='o')add({t:Math.round(o.t),puffs:o.n,trig:[...sel].join(', ')});else if(T==='h'){for(let i=0;i<ns;i++)add({t:Math.round(a+(i+.5)*(b-a)/ns),puffs:np,est:true,cu:true})}else if(dm==='z')S.zero={...(S.zero||{}),[D]:1};else{const i=[...Array(14)].findIndex((_,i)=>dk(dayAgo(i))===D),{s,w}=SW(),b0=new Date(dayAgo(i));b0.setHours(Math.floor(w),Math.round(w%1*60),0,0);const sp=((s-w+24)%24)||15;for(let j=0;j<dn;j++)add({t:Math.round(+b0+(j+.5)*sp/dn*H),puffs:dp,est:true,cu:true})}
   S.logs.sort((x,y)=>x.t-y.t);if(T!=='d'){const z=sorted().pop();S.gpk=z?z.id:0}vib('win');MSD.delete(D);
   if(T==='d'&&MSD.size){save();day=null;dm='';draw();return toast('Saved',und)}
   closeSheet();save();toast(T==='o'?'Added':T==='h'?`Added ${plural(ns,'session')}`:'Saved',und)}};
"""+t[j:]
t=r(t,"forgotSheet=function(){const c=calc();","{const f=forgotSheet;forgotSheet=function(day){if(day&&sod(+day)<sod(Date.now()))return f(day);const c=calc();")
t=r(t,"catchSheet(c.last&&Date.now()-c.last.t>3*H?'h':'o')};","catchSheet(c.last&&awakeMs(c.last.t,Date.now())>3*H?'h':'o')}}\n{const f=fillDays;fillDays=function(L){return L?f(L):catchSheet('d')}}")
t=t.replace("vib(6);draw()});q('.tmf input').onchange=","vib(6);draw()});q('.tmf input').onchange=")
B['CATCH']=t
# why breathe slowly
t=cut(p2,'/* ---------- why breathe slowly','/* ---------- live activity: undo')
t=r(t,"<svg viewBox=\"0 0 ${W} 140\" aria-label","<svg viewBox=\"0 0 ${W} 140\" style=\"direction:ltr\" aria-label")
B['WHY']=t
# ideas and feedback pages
B['WHY']+=r"""/* ---------- ideas: a real vote ---------- */
let VTB='top';P.fbvote=()=>({title:'Ideas',keep:true,html:`<div class="pad" style="display:flex;flex-direction:column;gap:12px"><div class="row rise">${cloud('wink',84)}<div class="lt">${Hh('You choose what’s next',19)}<div class="mu" id="vl" style="font-size:14.5px;margin-top:2px">You have 3 votes. We build what wins.</div></div></div>${segH('vt',[['top','Vote'],['done','Done']],VTB)}<div id="vL" style="display:flex;flex-direction:column;gap:10px"><p class="mu ctr">Loading…</p></div><button class="btn" data-go="fbidea">+ Add my own idea</button></div>`,
 async bind(el){let D=null;const box=el.querySelector('#vL'),draw=()=>{if(!D)return;const dn=D.ideas.filter(i=>i.tag==='shipped'),left=D.max-D.mine.length;el.querySelector('#vt [data-v=done]').textContent=LX(`Done ${dn.length}`);el.querySelector('#vl').textContent=LX(left===D.max?'You have 3 votes. We build what wins.':left?`${plural(left,'vote')} left`:'No votes left. Tap one to take it back.');
  if(VTB==='done'){box.innerHTML=say('proud','You asked, we built it.')+(dn.length?rows(dn.sort((a,b)=>b.t-a.t).map(i=>({i:'ok',k:'g',t:esc(i.title),s:esc(i.sub||''),end:''}))):'');return}
  const L=D.ideas.filter(i=>i.tag!=='shipped').sort((a,b)=>b.n-a.n);box.innerHTML=L.length?L.map(i=>{const on=D.mine.includes(i.id),tg={planned:['Planned','--tsk','--ib'],building:['Building now','--tgr','--ig']}[i.tag];return`<section class="card flat row" style="padding:12px"><button class="press" data-v="${i.id}" aria-pressed="${on}" aria-label="Vote" style="width:56px;height:62px;border-radius:17px;background:${on?'#6A48D7':'var(--s2)'};color:${on?'#fff':'var(--tx)'};display:flex;flex-direction:column;align-items:center;justify-content:center;font-weight:800;flex:none">${ic('vote',19,on?'#fff':'var(--tx)',2.3)}${i.n}</button><span class="lt"><b>${esc(i.title)}</b><small>${esc(i.sub||'')}</small>${tg?`<span style="display:inline-block;margin-top:5px;padding:3px 10px;border-radius:99px;background:var(${tg[2]});color:var(${tg[1]});font-size:12.5px;font-weight:700">${tg[0]}</span>`:''}</span></section>`}).join(''):'<p class="mu ctr">Nothing here yet.</p>';
  box.querySelectorAll('[data-v]').forEach(b=>b.onclick=async e=>{const id=b.dataset.v,on=!D.mine.includes(id);if(on&&D.mine.length>=D.max)return toast('No votes left. Tap one to take it back.');vib(on?'reward':6);try{D=await fbApi({act:'vote',idea:id,on});S.fb=S.fb||{};S.fb.voted=S.fb.voted||{};if(on&&!S.fb.voted[id]){S.fb.voted[id]=1;S.bonus=(S.bonus||0)+10;pop(e,'+10');save(true)}draw()}catch(x){toast('That didn’t work. Try again later.')}})};
 segInit(el.querySelector('#vt'),v=>{VTB=v;draw()});try{D=await fbApi(null,'?ideas=1');draw()}catch(e){box.innerHTML='<p class="mu ctr">No internet right now. Try again later.</p>'}}});
{const f=P.talk;P.talk=()=>{const o=f(),i=o.html.indexOf('<div class="ctr rise">'),j=o.html.indexOf('</section>',i)+10;o.title='Nimbo is yours';o.html=o.html.slice(0,i)+`<div class="ctr rise">${cloud('wave',130)}${Hh('Make it better with us',22)}${mu('We read everything. Every note makes our day.',15,'margin-top:4px')}</div>`+rows([{i:'bug',k:'r',t:'Something is broken',s:'Show us where',attr:'data-fb="bug"'},{i:'bulb',k:'y',t:'Ideas',s:'Vote, or add your own',attr:'data-fb="vote"'},{i:'health',k:'v',t:'Say something nice',s:'It keeps us going',attr:'data-fb="nice"'},{i:'rewards',k:'b',t:'Rate us',s:'On the App Store',attr:'data-rate'}])+o.html.slice(j);const b=o.bind;o.bind=el=>{b(el);el.querySelector('[data-rate]').onclick=goStore};return o}}
"""
# badges
t=cut(p2,'/* ---------- badges ---------- */','/* ---------- habits ---------- */')
t=r(t,"const c=calc(),st=LAD[S.prof.start],dl=new Set(sorted().map(l=>sod(l.t))).size,zd=c.zeroBest||0;return[","const c=calc(),p=S.prof||{},st=LAD[p.start??5],D=[];for(let d=sod(p.t||(c.L[0]||{t:Date.now()}).t)+DAY;d<sod(Date.now());d+=DAY)if(confirmed(d+12*H))D.push(d+12*H);const dl=D.filter(d=>countDay(d)>0).length,zd=D.length-dl;return[")
t=r(t,"{t:'Longest wait',i:'today',k:'y',v:Math.round(c.maxGap*10)/10,g:[2,4,6,8,12,16].map(k=>st*k/60),n:['Double up','Four times longer','6× longer','8× longer','12× longer','16× longer'],","{t:'Longest wait',i:'today',k:'y',v:c.maxGap,g:[2,4,6,8,12,16].filter(k=>k<3||st*k/60<=72).map(k=>st*k/60),n:['Double up','Four times longer','6× longer','8× longer','12× longer','16× longer'],")
t=r(t,"${fv(L,Math.round((L.nx-L.v)*10)/10)}","${fv(L,L.nx-L.v)}")
t=r(t,"bind(el){segInit(el.querySelector('#bv'),v=>{BV=v;refreshTop()});","bind(el){segInit(el.querySelector('#bv'),v=>{BV=v;const y=STACK[STACK.length-1];if(y)drawPage(y,false)});")
t=r(t,"const S0=L.filter(x=>x.nx).sort((a,b)=>b.p-a.p),f=S0[0];return`","const S0=L.filter(x=>x.nx).sort((a,b)=>b.p-a.p),f=S0[0];if(!f)return say('cheer','You did them all.');return`")
t=r(t,"${mu(x.nx?togo(x)+` until “${x.n[x.d]}”`:'You reached the top',15,'margin-top:2px')}","${mu(x.nx?togo(x):'You reached the top',15,'margin-top:2px')}${x.nx?`<b style=\"display:block;font-size:16px;margin-top:6px\">${x.n[x.d]}</b>`:''}")
t=r(t,"${fv(f,f.v)} of ${fv(f,f.nx)}, ${togo(f)}</div>","<span>${fv(f,f.v)} of ${fv(f,f.nx)}</span> · <span>${togo(f)}</span></div>")
t=r(t,"<small style=\"margin-top:6px\">${x.nx?`Next: ${x.n[x.d]}, ${togo(x)}`:'You did them all'}</small>","<small style=\"margin-top:6px\">${x.nx?`<span>${x.n[x.d]}</span> · <span>${togo(x)}</span>`:'You did them all'}</small>")
t=r(t,"${x.h?fmtD(g*H)+' in one go':g+' '+(g===1?x.u.replace(/s$/,''):x.u)}","${x.h?`${fmtD(g*H)} in one go`:g+' '+(g===1?x.u.replace(/s$/,''):x.u)}")
t=r(t,"badgePop(c.ACH.find(a=>a.id===b.dataset.badge),c))}}};BV='t';","badgePop(c.ACH.find(a=>a.id===b.dataset.badge),c))}}};BV='t';")
B['BADGES']=t
# widgets
t=cut(p2,'/* ---------- widgets, as they look','/* ---------- the tour')
t=t.replace('17:40','${w.t}').replace('4 of 8 today','${w.n} of ${w.L} today').replace('4/8','${w.n}/${w.L}').replace(',48,',',w.k,').replace('width:48%','width:${w.k}%').replace('20 puffs','${plural(w.p,\'puff\')}').replace('>20</div></div></div>','>${w.p}</div></div></div>')
t=r(t,"P.widgets=()=>({title:'Widgets',html:pg(","P.widgets=()=>{const c=calc(),op=!c.last||Date.now()>=c.next,w={t:op?'17:40':hm(c.next),n:c.todayN,L:c.P.limit,p:puffsToday(),k:op?48:Math.max(6,Math.round(prg(c)*100))};return{title:'Widgets',html:pg(")
t=r(t,"Wednesday, December 16","${cap1(new Date().toLocaleDateString(LO(),{weekday:'long',day:'numeric',month:'long'}))}")
i=t.index('<div class="wtw rise">');j=t.index('<div class="between" style="margin:8px 4px 10px',i)
t=t[:i]+"<div class=\"wtw rise\" style=\"justify-items:center\">${WFR(WW,['face'],'wblack',w)}${WFR(WW,['stack'],'wblack',w)}</div>"+t[j:]
t=t.rstrip();assert t.endswith("`)});"),t[-60:]
i=t.rindex("`<div>${lab('Apple Watch')}")
t=t[:i]+"APPV&&APPV<5?'':"+t[i:]
t=t[:-len("`)});")]+"`)}};\n"
t=r(t,"return{title:'Widgets'","const WW=Math.min(176,Math.floor((app.clientWidth-52)/2));return{title:'Widgets'")
# the tap targets on the drawings are only pictures
B['WIDGETS']=t+"const puffsToday=()=>dayPuffs(Date.now());\n"
wf=cut(p3,'const wbar=','"@@NEWS@@";')
wf=wf.replace('17:40','${w.t}').replace('4/8','${w.n}/${w.L}').replace("wr(48,10,48,","wr(48,10,w.k,").replace('0:58','${w.lf}')
wf=wf.replace("const wbar=`<span class=\"wbr2\"><u></u></span>`","const wbar=w=>`<span class=\"wbr2\"><u style=\"width:${w.k}%\"></u></span>`,WD0={t:'17:40',n:4,L:8,k:48,lf:'0:58'}").replace("${wbar}","${wbar(w)}")
for k in('app','face','stack'):wf=r(wf,k+':()=>`',k+':w=>`')
wf=r(wf,"WFR=(w,S,f='wblue')=>`","WFR=(w,S,f='wblue',D=WD0)=>`");wf=r(wf,"${WSC[s]()}","${WSC[s]({...WD0,...D})}")
B['WFR']=wf
# tour
t=cut(p2,'const TOUR=[','/* ---------- the preview\'s menu')
t=r(t,"tour=function(){if($('#tour'))return;","tour=function(){usedIt('tour');if($('#tour'))return;")
t=r(t,"'What’s new','Messages from friends, missions and badges arrive here.'","'Your bell','Friends, missions and badges arrive here.'")
B['TOUR']=t
# live activity
t='\n'.join(p1.split('\n')[68:78])
assert t.startswith("let LAK='n'"),t[:40]
t=r(t,"let LAK='n',LAN=20;const LAV=[31,28,30,24,26,22];","let LAK=(S.la&&S.la.k)||'n',LAN=20,LAV=[31,28,30,24,26,22],LAU={t:'18:02',l:'58m',k:.52,up:0};\n/* the examples on this page use your own numbers */\nfunction laReal(){const c=calc(),n=Date.now(),op=!c.last||n>=c.next,d=laDay();LAN=dayPuffs(n);LAV=[6,5,4,3,2,1].map(i=>dayPuffs(dayAgo(i)));LAU=op?{t:hm(n),l:'0m',k:1,up:LAN>d}:{t:hmD(c.next),l:fmtD(c.next-n),k:prg(c),up:LAN>d}}\n/* how much was vaped yesterday by this time of the day */\nfunction laDay(){const a=dayFrom(dayAgo(1)),b=Math.min(dayTo(dayAgo(1)),Date.now()-DAY);return sum(S.logs.filter(l=>l.t>=a&&l.t<b).map(l=>+l.puffs||0))}")
t=t.replace("LAN>26","LAU.up").replace("58m<svg","${LAU.l}<svg").replace('stroke-dasharray="52 100"','stroke-dasharray="${LAU.k*100} 100"').replace('<b>18:02</b>','<b>${LAU.t}</b>').replace('58 min left','${LAU.l} left').replace('width:52%','width:${LAU.k*100}%')
t=r(t,"const v=[...LAV,LAN],mx=Math.max(...v)*1.05","const v=[...LAV,LAN],mx=Math.max(4,...v)*1.05")
t=r(t,"mn=Math.min(...v)*.55","mn=Math.min(...v)*.55-.01")
i=t.index("P.livea=()=>")
t=t[:i]
t+=cut(p2,"let LUN=0,LUT=0;","/* ---------- look, profile, icons")
t+=r"""P.livea=()=>{laReal();const on=(S.la||{}).on!==false;return{title:'Live Activity',keep:true,html:pg(rows([{i:'sparkle',k:'v',t:'Show it',s:'At the top of your iPhone',end:sw(on,'t_la')}]),`<div style="${on?'':'opacity:.5;pointer-events:none'}">${lab('On the right, show')}<div style="display:grid;gap:10px">${Object.keys(LAT).map(k=>`<button class="card flat press" data-lk="${k}" style="padding:14px;${LAK===k?'box-shadow:0 0 0 3px var(--gr),var(--sh)':''}">${isle(k)}<span class="row" style="margin-top:12px"><span class="lt"><b>${LAT[k][0]}</b><small>${LAT[k][1]}</small></span>${LAK===k?ic('ok',22,'var(--gr)',3):''}</span></button>`).join('')}</div><div>${lab('When you hold it')}<div class="card flat" style="padding:12px 0" id="laX">${isle(LAK,true)}</div></div></div>`,say('','Tap the small one and Nimbo opens on “How many puffs?”. Hold it, and the plus adds puffs right there.','b')),
 bind(el){swT(el,(k,v)=>{S.la={...(S.la||{}),on:v};save(true);laSend();refreshTop()});el.querySelectorAll('[data-lk]').forEach(b=>b.onclick=()=>{LAK=b.dataset.lk;S.la={...(S.la||{}),k:LAK};vib(6);save(true);laSend();refreshTop()});const x=el.querySelector('#laX'),re=()=>{x.innerHTML=isle(LAK,true);plB(x,re)};plB(x,re)}}};
/* the iPhone draws it: Nimbo only sends the choice, the numbers travel with the widgets */
const laSend=()=>{if(APPV>=8)toApp('live',{on:(S.la||{}).on!==false,right:LAK})};if(APPV>=8)setTimeout(laSend,1500);
"""
B['LA']=t
# what's new
nw=r(nw,'left:-2px;bottom:46px;height:84px','left:-6px;bottom:-14px;height:84px')
nw=r(nw,"laB('today')","laB('puffs today')")
nw=r(nw,"LUN=0;LAN=20;const re=()=>","LUN=0;LAN=20;LAV=[31,28,30,24,26,22];LAU={t:'18:02',l:'58m',k:.52,up:0};const re=()=>")
nw=r(nw,"Wednesday, December 16","${cap1(new Date().toLocaleDateString(LO(),{weekday:'long',day:'numeric',month:'long'}))}")
nw=r(nw,"s:'7 new things, and you can try them right here.'","s:'New things, and you can try them right here.'")
nw=r(nw,"function newsUp(at){","function newsUp(at,auto){const NPG=NPG0.filter(p=>!p.v||APPV>=p.v||!INAPP),IX=NPG.map(p=>NPG0.indexOf(p)),pk=A=>IX.map(i=>A[i]),NSKY=pk(NSKY0),NBK=pk(NBK0),NSUN=pk(NSUN0),NMOON=pk(NMOON0),NLT=pk(NLT0),NMD=pk(NMD0),NST=pk([0,0,0,.35,1,.7,.25,0]),WI=NPG.findIndex(p=>p.w);")
for k in('NSKY','NBK','NSUN','NMOON','NLT','NMD','NPG'):
    nw=re.sub(r'(?<![\w])'+k+r'=\[',k+'0=[',nw,count=1)
nw=r(nw,"[0,0,0,.35,1,.7,.25,0],f0)","NST,f0)")
nw=r(nw,"i===6?0:1]","i===WI?0:1]")
nw=r(nw,"nim.style.opacity=i0===6||i0===5?(i0===5?","nim.style.opacity=i0===WI||i0===WI-1?(i0===WI-1?")
nw=r(nw,"{t:'Nimbo on your wrist'","{w:1,t:'Nimbo on your wrist'")
nw=r(nw,"{t:'Log from your Lock Screen'","{v:8,t:'Log from your Lock Screen'")
nw=r(nw,"!!used[i]&&i!==5","!!used[i]&&!P0.b")
nw=r(nw,"{t:'Your next badge is close'","{b:1,t:'Your next badge is close'")
nw=r(nw,"const end=()=>{if(out)return;out=1;LUN=0;LAN=20;","const end=()=>{if(out)return;out=1;LUN=0;if(auto)setTimeout(budNext,1400);")
nw=r(nw,"L.textContent=`${Math.floor(t)}:${String(","L.textContent=`${Math.floor(t)}:${String(")
nw=r(nw,"S1.textContent=`${n===1?'session':'sessions'} added for ${m===1?'1 hour':String(m).replace('.5','½').replace(/^0½/,'½')+(m===1?'':' hours')}`","S1.textContent=n===1?'session added':'sessions added'")
nw=r(nw,"<b>1</b><span>session added</span>","<b>1</b><span>session added</span>")
nw=r(nw,"<span>New in Nimbo 1.1</span>","<span>What’s new</span>")
nw=r(nw,'<b class="v11">','<b class="v11" translate="no">')
B['NEWS']=wf+nw+r"""
/* it opens by itself once: when these screens arrive, and again when the iPhone app brings Live Activity */
const newsLv=()=>APPV>=8?2:1;
whatsNew=function(){if((S.v11||0)>=newsLv()||!S.prof&&!S.logs.length)return;if(busy()||TWEEN||STACK.length||document.hidden||TAB!=='today')return setTimeout(whatsNew,1500);S.v11=newsLv();S.v6=S.v4=1;save(true);newsUp(0,1)};
"""
a=open('a.js').read()
a=r(a,"/*@@LA@@*/","") if '/*@@LA@@*/' in a else a
b=open('b.js').read()
for k in('TURTLE','RING','HOLD','CATS','LOGSHEET','CATCH','WHY','BADGES','WIDGETS','TOUR'):
    a=r(a,'/*@@%s@@*/'%k,B[k])
b=r(b,'/*@@LA@@*/',B['LA'])
open('mod.js','w').write(a+'\n"@@CONTENT@@";\n'+b+'\n'+B['NEWS'])
print(len(a),len(b),len(B['NEWS']))
