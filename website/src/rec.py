# films the real app, one frame at a time, on a clock that this script moves
import sys,json,subprocess,time,re;ARGV=sys.argv[1:];sys.argv=['x']
import capst;from capst import *
import numpy as np,cv2
W,H,FPS=440,850,30;SC=760/440
CK='''()=>{let on=false,now=0,t0=0,id=1e6,base=0;const q=[],rf=[],R=Date,ST=setTimeout,CT=clearTimeout,SI=setInterval,CI=clearInterval,RA=requestAnimationFrame.bind(window),CA=cancelAnimationFrame.bind(window),PN=performance.now.bind(performance);
window.__date0=T0;const off=T0-R.now();window.Date=class extends R{constructor(...a){a.length?super(...a):super(on?t0+now:R.now()+off)}static now(){return on?t0+now:R.now()+off}};performance.now=()=>on?base+now:PN();
window.setTimeout=(f,d=0,...a)=>{if(!on)return ST(f,d,...a);q.push({id:++id,at:now+Math.max(0,+d||0),f,a});return id};window.setInterval=(f,d=0,...a)=>{if(!on)return SI(f,d,...a);q.push({id:++id,at:now+Math.max(4,+d||0),f,a,e:Math.max(4,+d||0)});return id};
const rm=i=>{const k=q.findIndex(x=>x.id===i);if(k>=0)q.splice(k,1);else{CT(i);CI(i)}};window.clearTimeout=rm;window.clearInterval=rm;
window.requestAnimationFrame=f=>{if(!on)return RA(f);rf.push({id:++id,f});return id};window.cancelAnimationFrame=i=>{const k=rf.findIndex(x=>x.id===i);if(k>=0)rf.splice(k,1);else CA(i)};
let s=7;const an=()=>{for(const a of document.getAnimations()){if(a.__t==null){a.pause();const c=+a.currentTime||0;a.__t=now-(a.__seen?c:(window.__warm?c:Math.min(c,16)))}const tm=a.effect&&a.effect.getComputedTiming(),c=now-a.__t;try{if(tm&&isFinite(tm.endTime)&&c>=tm.endTime)a.finish();else a.currentTime=c}catch(e){}}};
window.__freeze=()=>{t0=Date.now();base=PN();on=true;Math.random=()=>(s=(s*16807)%2147483647)/2147483647;window.__warm=true;an();window.__warm=false};
window.__step=ms=>{const to=now+ms;for(let g=0;g<400;g++){q.sort((a,b)=>a.at-b.at);const x=q[0];if(!x||x.at>to)break;now=Math.max(now,x.at);if(x.e)x.at+=x.e;else q.shift();try{typeof x.f==='function'&&x.f(...x.a)}catch(e){console.log('T '+e)}}now=to;const L=rf.splice(0);for(const x of L)try{x.f(base+now)}catch(e){console.log('R '+e)}an()}}'''
F1={'skin':'classic','hat':'straw','pet':'cat','place':'beach'}
OUT="document.querySelectorAll('#ob,#sheet,#scrim,#cel,#calm').forEach(x=>x.classList.remove('on'));document.querySelector('#tour')&&document.querySelector('#tour').remove()"
GAME='''()=>{const G=window.__G&&window.__G();if(!G||G.st!=='play')return false;const p=G.pipes.find(p=>p.x+56>G.cx-26);const aim=p?p.y+p.g*.62:G.H*.5;return G.cy>aim&&G.vy>-1}'''
A1={'skin':'classic','hand':'matcha'}
CAPB={'skin':'classic','hat':'cap'};HP={'skin':'classic','hat':'studio'}
SCN={
 'storm':({'skin':'classic'},"NB.setTab('rewards')",4.6,[]),
 'log':(A1,"NB.setTab('today')",5.0,[(1.1,'down','#hold'),(2.3,'up','#hold'),(3.05,'js',"document.querySelector('#scrim').click()")]),
 'crave':(HP,"NB.setTab('today')",4.8,[(.5,'tap','[data-crave]')]),
 'game':(CAPB,"NB.setTab('today');document.querySelector('[data-crave]').click();setTimeout(()=>[...document.querySelectorAll('#calm .grid2 button')].find(b=>/game/i.test(b.textContent)).click(),400)",4.2,[(.12,'tap','#cmCv')]),
 'stats':(CAPB,"NB.setTab('stats')",3.4,[(.75,'tap','#sr [data-v=Month]')]),
 'buddy':(HP,"NB.setTab('me');NB.push('buddy','p0')",4.8,[(1.1,'tapt','Text Lina'),(1.9,'type','.chi textarea|I want one so bad right now'),(3.05,'sql',''),(3.1,'tap','.chi button')]),
 'shop':({'skin':'classic'},"NB.setTab('rewards');NB.push('shop','trend')",6.0,[(.55,'tap','[data-it="hat:studio"]'),(1.05,'tap','#sW'),(1.6,'tap','[data-it="feet:chunky"]'),(2.1,'tap','#sW'),(2.65,'tap','[data-it="hand:tumbler"]'),(3.15,'tap','#sW'),(3.8,'tap','.stn')]),
}
def rec(name,L='en',prev=False):
    fit,setup,secs,ev=SCN[name];ev=sorted(ev);n=int(secs*FPS)
    src=capst.SRC.replace('62px','16px').replace('30px','10px') if 0 else open('/tmp/gt/public/index.html').read().replace('env(safe-area-inset-top)','16px').replace('env(safe-area-inset-top,0px)','16px').replace('env(safe-area-inset-bottom)','8px').replace('env(safe-area-inset-bottom,0px)','8px')
    src=src.replace("const reset=()=>{st='ready'","window.__G=()=>({st,cy,vy,pipes,cx:CX(),H:Hc});const reset=()=>{st='ready'",1)
    now=shots.ms(shots.NOW)
    for t in('buds','bud_state','bud_msg','bud_days'):sql('DELETE FROM '+t)
    for nn,h,f in zip(NM[L],H_,(fit,{'skin':'peach','hat':'ribbon','neck':'pearls'})):sql("INSERT INTO bud_state (uid,name,g,prom,brk,t,fit) VALUES ('%s','%s','[100,96,90,84,80,70,64,60]','',0,0,'%s')"%(h,nn,json.dumps(f)))
    sql("INSERT INTO buds VALUES ('p0','%s','%s',1,'dinner','2026-12-01')"%(H_[0],H_[1]))
    for i in range(13):sql("INSERT INTO bud_days VALUES ('p0','2026-12-%02d',1,1)"%(i+4))
    for i,x in enumerate(['Day 13. We did it again','Proud of us']):sql("INSERT INTO bud_msg (id,uid,frm,k,t,pair,seen,x) VALUES ('m%d','%s','%s','txt',%d,'p0',1,'%s')"%(i,H_[(i+1)%2],H_[i%2],now-(5-i)*60000,x))
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--disable-gpu-vsync']);c=b.new_context(viewport={'width':W,'height':H},device_scale_factor=SC,service_workers='block',has_touch=True,is_mobile=True,timezone_id='UTC');pg=c.new_page();pg.on('pageerror',lambda e:print('ERR',str(e)[:200]));pg.on('console',lambda m:print(m.text[:200]) if m.text[:2] in('T ','R ') else None)
        pg.route(nic.U,lambda r:r.fulfill(body=src,content_type='text/html'))
        D=json.loads(json.dumps(shots.D));D['look']={'theme':'light','lang':L};D['v6']=D['v4']=1;D['me']['name']=NM[L][0];D['consent']['sync']=True;D['bsh']=True;D['shop']={'own':{k:{'t':1,'p':0} for k in('feet:chunky','feet:board','eyes:shades','hand:tumbler','neck:bag','hat:ribbon','neck:pearls','pet:cat','hat:straw','hat:cap','hat:fez','hat:beanie','eyes:ski','place:beach','place:snow','place:town','hat:studio','hand:matcha')},'gv':{},'got':{},'ft':1,'fit':fit};D['used'].update(shopc=1,shop=1);D['prof']['sleep']=0
        if name=='storm':D['logs']=sorted(D['logs'],key=lambda l:l['t'])[-3:];D['urges']=[];D['shop']['own']={}
        pg.add_init_script("Object.defineProperty(navigator,'standalone',{value:true})");pg.add_init_script('('+CK.replace('T0',str(now))+')()')
        sql('DELETE FROM docs');pg.goto(nic.U+'privacy.html');pg.evaluate("([k,s,l])=>{localStorage.clear();localStorage.setItem('clearair_key',k);localStorage.setItem('clearair',s);localStorage.setItem('nimbo_lang',l)}",[K,json.dumps(D),L]);pg.goto(nic.U);pg.wait_for_timeout(2600)
        pg.evaluate("NB.S.seenB=NB.calc().unl.slice();NB.save(true)");pg.wait_for_timeout(2500);pg.evaluate(OUT);pg.evaluate("s=>{(0,eval)(s)}",setup);pg.wait_for_timeout(2200)
        if name!='game':pg.evaluate(OUT);pg.wait_for_timeout(500)
        pg.add_style_tag(content='.cht0{display:none!important}');pg.evaluate('__freeze()');touch=[];i=0;held=None
        ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s','760x1468','-r','30','-i','-','-c:v','libx264','-crf','10','-preset','veryfast','-pix_fmt','yuv444p',f'vid/{name}.tmp.mp4'],stdin=subprocess.PIPE) if not prev else None
        cdp=c.new_cdp_session(pg);sheet=[]
        def xy(s):
            return pg.evaluate("s=>{const e=s[0]==='='?[...document.querySelectorAll('button')].find(x=>x.textContent.trim()===s.slice(1)&&x.offsetWidth):[...document.querySelectorAll(s)].filter(x=>x.offsetWidth).pop();if(!e)return null;const r=e.getBoundingClientRect();return[r.left+r.width/2,r.top+r.height/2]}",s)
        for f in range(n):
            t=f/FPS
            while i<len(ev) and ev[i][0]<=t:
                _,k,a=ev[i];i+=1
                if k=='sql':sql("INSERT INTO bud_msg (id,uid,frm,k,t,pair,seen,x) VALUES ('m9','%s','%s','txt',%d,'p0',1,'Same. Walk with me?')"%(H_[0],H_[1],int(time.time()*1000)+4000));continue
                if k=='js':pg.evaluate("s=>{(0,eval)(s)}",a);continue
                if k=='type':typ=a.split('|');held=('type',t,typ);continue
                q=xy('='+a if k=='tapt' else a)
                if not q:print('no',a);continue
                if name=='game':pg.evaluate("s=>document.querySelector(s).dispatchEvent(new PointerEvent('pointerdown',{bubbles:true,cancelable:true}))",a);touch.append((f,*q,8));continue
                if k=='down':pg.evaluate("s=>document.querySelector(s).dispatchEvent(new PointerEvent('pointerdown',{bubbles:true,cancelable:true}))",a);touch.append((f,*q,int(1.15*FPS)));continue
                if k=='up':pg.evaluate("s=>{const e=document.querySelector(s);e&&e.dispatchEvent(new PointerEvent('pointerup',{bubbles:true}))}",a);continue
                pg.evaluate("s=>{const e=s[0]==='='?[...document.querySelectorAll('button')].find(x=>x.textContent.trim()===s.slice(1)&&x.offsetWidth):[...document.querySelectorAll(s)].filter(x=>x.offsetWidth).pop();e.click()}",'='+a if k=='tapt' else a);touch.append((f,*q,8))
            if held and held[0]=='type':
                s,x=held[2];m=int((t-held[1])*34);pg.evaluate("([s,x])=>{const e=document.querySelector(s);if(e){e.value=x;e.dispatchEvent(new Event('input',{bubbles:true}))}}",[s,x[:m]])
                if m>=len(x):held=None
            if name=='game' and pg.evaluate(GAME):pg.evaluate("()=>document.querySelector('#cmCv').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true,cancelable:true}))");touch.append((f,220,560,6))
            pg.evaluate('ms=>__step(ms)',1000/FPS)
            if prev and f%(prev)!=0:continue
            im=cv2.imdecode(np.frombuffer(__import__('base64').b64decode(cdp.send('Page.captureScreenshot',{'format':'jpeg','quality':95})['data']),np.uint8),1)
            if im.shape[:2]!=(1468,760):im=cv2.resize(im,(760,1468),interpolation=cv2.INTER_AREA)
            if prev:sheet.append(cv2.resize(im,(228,440),interpolation=cv2.INTER_AREA))
            else:ff.stdin.write(im.tobytes())
        b.close()
        if prev:cv2.imwrite(f'/tmp/r-{name}.png',np.hstack(sheet))
        else:
            ff.stdin.close();assert ff.wait()==0;import os;os.replace(f'vid/{name}.tmp.mp4',f'vid/{name}.mp4');json.dump(touch,open(f'vid/{name}.json','w'))
        print(name,n,'frames',len(touch),'touches')
H_=[hashlib.sha256(k.encode()).hexdigest() for k in(K,K2)]
if __name__=='__main__':
    for n in ARGV[0].split(','):t=time.time();rec(n,prev=int(ARGV[1]) if len(ARGV)>1 else False);print(round(time.time()-t),'s')
