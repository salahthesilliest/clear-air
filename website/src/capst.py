import sys,json,re,hashlib;sys.path.insert(0,'/home/claude/t');A=sys.argv[1:];sys.argv=['x']
import nic,shots,datetime as dt
from playwright.sync_api import sync_playwright
from PIL import Image
sql=nic.sql;K=nic.K;K2='phoneBBBBBBBBBBBBBBB';H=[hashlib.sha256(k.encode()).hexdigest() for k in(K,K2)]
SRC=open('/tmp/gt/public/index.html').read().replace('env(safe-area-inset-top)','62px').replace('env(safe-area-inset-top,0px)','62px').replace('env(safe-area-inset-bottom)','30px')
NM={'en':('Sam','Lina'),'fr':('Sam','Lina'),'es':('Sam','Lina'),'ar':('سامي','لينا')}
CH={'en':['I want one so bad right now','Same. Walk with me?','Two minutes. Going out now','It passed. Thank you'],'fr':['J’en ai trop envie, là','Pareil. On marche un peu ?','Deux minutes. Je sors','C’est passé. Merci'],'es':['Tengo muchas ganas ahora mismo','Yo igual. ¿Caminamos?','Dos minutos. Ya salgo','Ya pasó. Gracias'],'ar':['أريد واحدة بشدة الآن','وأنا أيضاً. هل نمشي قليلاً؟','دقيقتان. سأخرج الآن','انتهت الرغبة. شكراً لك']}
FIT={'skin':'classic','eyes':'shades','hand':'matcha'}
FITS={'storm':"NB.setTab('rewards')",'today':{'skin':'classic','hand':'matcha'},'wait':{'skin':'classic','eyes':'shades'},'stats':{'skin':'classic','hat':'cap'},'calm':{'skin':'classic','hat':'studio'},'buddy':{'skin':'classic','hand':'matcha'},'storm':{'skin':'classic'}}
def run(langs,names,theme='light',out='store',vw=440,vh=956,dpr=3):
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        for L in langs:
            for t in('buds','bud_state','bud_msg','bud_days'):sql('DELETE FROM '+t)
            for n,h,f in zip(NM[L],H,(FIT,{'skin':'peach','hat':'ribbon','neck':'pearls'})):sql("INSERT INTO bud_state (uid,name,g,prom,brk,t,fit) VALUES ('%s','%s','[100,96,90,84,80,70,64,60]','',0,0,'%s')"%(h,n,json.dumps(f)))
            sql("INSERT INTO buds VALUES ('p0','%s','%s',1,'dinner','2026-12-01')"%(H[0],H[1]));now=shots.ms(shots.NOW)
            for i in range(12):sql("INSERT INTO bud_days VALUES ('p0','2026-12-%02d',1,1)"%(i+4))
            sql("INSERT INTO bud_days VALUES ('p0','2026-12-16',1,1)")
            for i,x in enumerate(CH[L]):sql("INSERT INTO bud_msg (id,uid,frm,k,t,pair,seen,x) VALUES ('m%d','%s','%s','txt',%d,'p0',1,'%s')"%(i,H[(i+1)%2],H[i%2],now-(5-i)*60000,x))
            c=b.new_context(viewport={'width':vw,'height':vh},device_scale_factor=dpr,service_workers='block',has_touch=True,is_mobile=True,timezone_id='UTC');pg=c.new_page();pg.on('pageerror',lambda e:print('ERR',str(e)[:200]))
            pg.route(nic.U,lambda r:r.fulfill(body=SRC,content_type='text/html'))
            D=json.loads(json.dumps(shots.D));D['look']={'theme':theme,'lang':L};D['v6']=D['v4']=1;D['me']['name']=NM[L][0];D['consent']['sync']=True;D['bsh']=True;D['shop']={'own':{k:{'t':1,'p':0} for k in('pet:cat','hat:bucket','place:beach','neck:silk','hat:studio','hand:matcha')},'gv':{},'got':{},'ft':1,'fit':FIT};D['used'].update(shopc=1,shop=1);D['prof']['sleep']=0
            if names==['storm']:D['logs']=sorted(D['logs'],key=lambda l:l['t'])[-3:];D['urges']=[];D['shop']['own']={}
            pg.add_init_script("Object.defineProperty(navigator,'standalone',{value:true})");pg.add_init_script(f"({shots.CLK})({now})")
            sql('DELETE FROM docs');pg.goto(nic.U+'privacy.html');pg.evaluate("([k,s,l])=>{localStorage.clear();localStorage.setItem('clearair_key',k);localStorage.setItem('clearair',s);localStorage.setItem('nimbo_lang',l)}",[K,json.dumps(D),L]);pg.goto(nic.U);pg.wait_for_timeout(2600)
            clr="document.querySelectorAll('#ob,#sheet,#scrim,#cel,#calm').forEach(x=>x.classList.remove('on'));document.querySelector('#tour')&&document.querySelector('#tour').remove()"
            pg.evaluate("NB.S.seenB=NB.calc().unl.slice();NB.save(true)");pg.wait_for_timeout(2500);pg.evaluate(clr)
            S={'storm':"NB.setTab('rewards')",'today':"NB.setTab('today')",'stats':"NB.setTab('stats');setTimeout(()=>document.querySelector('#sr [data-v=Month]').click(),300)",'nic':"NB.setTab('stats');NB.push('rec','nic/day');setTimeout(()=>document.querySelector('#nsg [data-v=All]').click(),600)",'health':"NB.setTab('health')",'buddy':"NB.setTab('me');NB.push('buddy','p0')",'chat':"NB.setTab('me');NB.push('bchat','p0')",'shop':"NB.setTab('rewards');NB.push('shop','trend')",'course':"NB.setTab('me');NB.push('course')",'calm':"NB.setTab('today');setTimeout(()=>document.querySelector('[data-crave]').click(),400)",'rewards':"NB.setTab('rewards')",'icons':"NB.setTab('me');NB.push('icons')",'wait':"NB.S.logs.push({id:'zz',t:Date.now()-47*6e4,puffs:4,trig:'',back:false});NB.save();NB.setTab('today')"}
            for n in names:
                pg.evaluate("f=>{NB.S.shop.fit=f;NB.S.shop.ft=Date.now();NB.save()}",FITS.get(n,FIT));pg.evaluate("s=>{(0,eval)(s)}",S[n]);pg.wait_for_timeout(2600);n!='calm' and pg.evaluate(clr);pg.wait_for_timeout(1300 if n=='calm' else 300);pg.screenshot(path=f'{out}/{n}-{L}.png')
            c.close()
        b.close()
if __name__=='__main__':run(A[0].split(','),A[1].split(','))
