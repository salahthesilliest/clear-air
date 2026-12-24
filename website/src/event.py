import base64
from playwright.sync_api import sync_playwright
B='/home/claude/buddy/'
JS=open(B+'art.js').read()
H='''<!doctype html><meta charset=utf-8><style>*{margin:0}body{width:%(w)dpx;height:%(h)dpx;overflow:hidden;position:relative;background:linear-gradient(#FF8A66,#FFB08A 42%%,#FFDDBE 74%%)}svg.bg{position:absolute;inset:0;width:100%%;height:100%%}.n{position:absolute}.n svg{overflow:visible;display:block}</style><body><svg class="bg" id="bg" viewBox="0 0 %(w)d %(h)d"></svg><script>let clN=0;%(js)s;
const put=(m,w,x,y,f)=>{const e=document.createElement('div');e.className='n';e.innerHTML=cloud(m,w,false,true,f);e.style.cssText=`left:${x}px;top:${y}px`;document.body.append(e)};
const W=%(w)d,HH=%(h)d;const puff=(y,r0,r1,c,q)=>{let s='<g fill="'+c+'">';for(let x=-160;x<W+200;){q=(q*73+41)%%997;const r=r0+q/997*(r1-r0);s+=`<circle cx="${x+r*.7}" cy="${y+r*.55}" r="${r}"/>`;x+=r}return s+`<rect x="-10" y="${y+r0*.55}" width="${W+20}" height="${HH}"/></g>`};
const bg=document.getElementById('bg');%(body)s</script>'''
A={'card':(1920,1080,"bg.innerHTML='<circle cx=\"960\" cy=\"400\" r=\"430\" fill=\"#FFF1D6\" opacity=\".55\"/><circle cx=\"960\" cy=\"400\" r=\"320\" fill=\"#FFF6E6\" opacity=\".7\"/>'+puff(690,110,190,'#F27F63',9)+puff(780,100,170,'#7E3358',21);put('happy',430,96,360,{skin:'mint',hat:'bucket',hand:'tumbler',feet:'sneakers'});put('wink',430,1352,360,{skin:'night',hat:'studio',neck:'bag',feet:'chunky'});put('cheer',640,640,215,{skin:'peach',eyes:'shades',hand:'matcha',feet:'chunky',pet:'cat'});"),
'page':(1080,1920,"bg.innerHTML='<circle cx=\"540\" cy=\"640\" r=\"520\" fill=\"#FFF1D6\" opacity=\".5\"/><circle cx=\"540\" cy=\"640\" r=\"380\" fill=\"#FFF6E6\" opacity=\".7\"/>'+puff(500,120,200,'#F27F63',9)+puff(1130,110,190,'#7E3358',21);put('happy',420,40,205,{skin:'mint',hat:'bucket',hand:'tumbler',feet:'sneakers'});put('wink',420,618,205,{skin:'night',hat:'studio',neck:'bag',feet:'chunky'});put('cheer',690,195,600,{skin:'peach',eyes:'shades',hand:'matcha',feet:'chunky',pet:'cat'});")}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for n,(w,h,body) in A.items():
        g=b.new_page(viewport={'width':w,'height':h});g.on('pageerror',lambda e:print('ERR',e));open('/tmp/ev.html','w').write(H%dict(w=w,h=h,js=JS,body=body));g.goto('file:///tmp/ev.html');g.wait_for_timeout(300);g.screenshot(path=f'/home/claude/web/event/{n}.png')
    b.close()
