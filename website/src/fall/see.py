import os,sys,threading,http.server,functools
from playwright.sync_api import sync_playwright
from PIL import Image
class Hh(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Hh,directory='/tmp/gw/website/site'));threading.Thread(target=sv.serve_forever,daemon=True).start()
pth,out,W,H=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]);Fs=[float(x) for x in sys.argv[5].split(',')]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=swiftshader']);c=b.new_context(viewport={'width':W,'height':H},reduced_motion='reduce' if len(sys.argv)>6 else 'no-preference',device_scale_factor=1,has_touch=W<800,is_mobile=W<800);g=c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]));g.goto(f'http://127.0.0.1:{sv.server_port}/{pth}');g.wait_for_timeout(3200);I=[]
    for f in Fs:
        g.evaluate("""([f,m])=>{let y,l;if(m){const s=document.querySelector('.m0'),r=s.getBoundingClientRect();y=scrollY+r.top;l=(r.height-document.querySelector('.mstg').clientHeight)*.92}else{y=0;l=innerHeight*4.5}const T=f<=1?y+l*f:y+l+(f-1)*innerHeight;const a=scrollY;let k=0;window._d=0;(function s(){k++;scrollTo({top:a+(T-a)*k/14,behavior:'instant'});k<14?requestAnimationFrame(s):window._d=1})()}""",[f,W<=860]);g.wait_for_function('window._d');g.wait_for_timeout(650);g.screenshot(path='/tmp/q%d.png'%os.getpid());I.append(Image.open('/tmp/q%d.png'%os.getpid()).convert('RGB'))
    s=min(1,(640 if W>800 else 330)/W);w,h=int(W*s),int(H*s);k=3 if W>800 else 6
    o=Image.new('RGB',(k*(w+8),-(-len(I)//k)*(h+8)),'#f0f')
    for j,m in enumerate(I):o.paste(m.resize((w,h),Image.LANCZOS),(j%k*(w+8),j//k*(h+8)))
    o.save(out);print(E,g.evaluate("document.documentElement.scrollWidth"))
