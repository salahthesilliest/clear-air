import sys,json;sys.path.insert(0,'/home/claude/t');AR=sys.argv[1:];sys.argv=['x']
import nic,shots
from playwright.sync_api import sync_playwright
U=nic.U;E=[]
def src():return open('/tmp/gn/public/index.html').read().replace('env(safe-area-inset-top)','58px').replace('env(safe-area-inset-top,0px)','58px').replace('env(safe-area-inset-bottom)','34px').replace('env(safe-area-inset-bottom,0px)','34px')
def page(b,lang='en',theme='light',app=7,w=393,h=852,mut=None,dsf=2,perm='granted'):
    c=b.new_context(viewport={'width':w,'height':h},device_scale_factor=dsf,service_workers='block',has_touch=True,is_mobile=True,timezone_id='UTC');pg=c.new_page()
    pg.on('pageerror',lambda e:E.append(f'{lang} '+str(e)[:400]));S=src();pg.route(U,lambda r:r.fulfill(body=S,content_type='text/html'))
    D=json.loads(json.dumps(shots.D));D['look']={'theme':theme,'lang':lang};D['v6']=D['v4']=1;D['v11']=2;D['consent']['sync']=True;D['used']={**D.get('used',{}),'tour':1};nic.sql('DELETE FROM docs')
    if mut:mut(D)
    pg.add_init_script("Object.defineProperty(navigator,'standalone',{value:true})")
    if app:pg.add_init_script("window.NIMBO_APP=%d;window.SENT=[];window.Notification=class{static get permission(){return '%s'}static async requestPermission(){return 'granted'}};window.webkit={messageHandlers:{nimbo:{postMessage:async m=>{SENT.push(JSON.parse(JSON.stringify(m)));if(m.k==='sleep')return window.NIGHTS||[];return m.k==='pending'?{logs:[],undo:[],go:''}:null}}}};"%(app,perm))
    pg.add_init_script(f"({shots.CLK})({shots.ms(shots.NOW)})")
    pg.goto(U+'privacy.html');pg.evaluate("([s,l])=>{localStorage.clear();localStorage.setItem('clearair',s);localStorage.setItem('clearair_key','phoneAAAAAAAAAAAAAAA');localStorage.setItem('nimbo_lang',l)}",[json.dumps(D),lang]);pg.goto(U);pg.wait_for_timeout(1800)
    return pg
