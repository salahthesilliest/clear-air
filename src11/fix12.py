# 1.1 fixes, 26 Dec evening. Runs inside build.py, before the translations go in
# --- nothing is saved until Save is tapped ---
r("vib('log');TWEEN=true;await new Promise(r=>setTimeout(r,QT?0:200));TWEEN=false;logSheet(l,pre);setTimeout(()=>save(true),450)};","vib('log');TWEEN=true;await new Promise(r=>setTimeout(r,QT?0:200));TWEEN=false;logSheet(l,pre)};\n/* a log that isn't saved yet: it only lives in the sheet */\nconst draft=()=>({id:rid(),t:Date.now(),puffs:S.set.puffs||5,trig:'',back:false});")
r("l={id:rid(),t:Date.now(),puffs:S.set.puffs||5,trig:'',back:false};S.logs.push(l);vib('log');TWEEN=true","l=draft();vib('log');TWEEN=true")
r("${ed?'Edit session':'Logged'}</h2>","${ed?'Edit session':'New session'}</h2>")
r("${ic(ed?'trash':'undo',16,'currentColor',2.3)}${ed?'Remove':'Undo'}</button>","${ic(ed?'trash':'x',16,'currentColor',2.3)}${ed?'Remove':'Cancel'}</button>")
r("const sv=()=>{const x=S.logs.find(y=>y.id===l.id);sheetClose=null;if(!x)return;","const sv=()=>{let x=S.logs.find(y=>y.id===l.id);sheetClose=null;if(!x){if(ed)return;S.logs.push(x=l)}")
r("q('#un').onclick=()=>{S.logs=S.logs.filter(x=>x.id!==l.id);sheetClose=null;closeSheet();save();toast('Removed')};q('#sv').onclick","q('#un').onclick=()=>{if(!ed)return closeSheet();S.logs=S.logs.filter(x=>x.id!==l.id);sheetClose=null;closeSheet();save();toast('Removed')};SVL=()=>{sv();render();toast('Saved')};q('#sv').onclick")
r("catchSheet('h',l.t)}},()=>pre?ringAfter(pre):render())}","catchSheet('h',l.t)}},()=>{render();if(!ed){const f=SVL;toast('Not saved',f,'Save it')}})}\nlet SVL=null;")
r("done()};\n h.onpointerdown","done();setTimeout(()=>{if(on)return;R=0;A.forEach(a=>a.style.clipPath='circle(0 at 50% 50%)')},900)};\n h.onpointerdown")
r("""${ic('ok',21,'currentColor',3)}Logged</span>`;h.style""","""${ic('ok',21,'currentColor',3)}</span>`;h.style""")
r("calm.end(false);close();const l=logNow(true);sessionSheet(l,true)}","calm.end(false);close();save(true);sessionSheet(draft(),true)}")
# --- the Lock Screen: a puff just logged there is opened, never logged a second time ---
r("if(p.go==='log'){const l=logNow(true);hap('log');sessionSheet(l,true)}","if(p.go==='log'){const l=wFresh();hap('log');sessionSheet(l||draft(),!l)}")
r("async function wSync(){","/* the session a widget added to in the last 3 minutes, if there is one */\nfunction wFresh(){const n=Date.now(),m=Object.values(wTaken()).filter(r=>!r[4]&&n-r[3]<18e4&&n>=r[3]-6e4).sort((a,b)=>b[3]-a[3])[0];return m?S.logs.find(l=>l.id===m[0]):null}\nasync function wSync(){")
r("window.nimboSync=()=>wSync();","window.nimboSync=()=>wBusy?wSoon():wSync();")
# --- Sleep lives in Me ---
r("['rewards','y','Badges',`${calc().unl.length} earned`,'badges'],","['moon','v','Sleep',`${hmH(SW().s)} to ${hmH(SW().w)}`,'sleep'],['rewards','y','Badges',`${calc().unl.length} earned`,'badges'],")
r("{i:'moon',k:'v',t:'Sleep',s:`${hmH(SW().s)} to ${hmH(SW().w)}`,go:'sleep'},{i:'list'","{i:'list'")
r("Notifications, Live Activity, sleep and language.","Notifications, Live Activity, look and language.")
r(".g2t b{display:block",".g2t>:last-child:nth-child(odd){grid-column:1/-1}.g2t b{display:block")
r("const bad=/didn’t|","const bad=/didn’t|^Not saved|")
# reports say where they really come from
r("return`Nimbo web · ${m?","return`${INAPP?'Nimbo iPhone app':'Nimbo web'} · ${m?")
r("?'home screen':'browser'}`}","?(INAPP?'':'home screen'):'browser'}`.replace(/ · $/,'')}")
