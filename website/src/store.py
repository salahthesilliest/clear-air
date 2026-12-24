import sys,base64,json
from playwright.sync_api import sync_playwright
from PIL import Image
B='/home/claude/buddy/';W='/home/claude/web/';b64=lambda p:base64.b64encode(open(p,'rb').read()).decode()
F='/tmp/gt/website/site/f/'
H={'en':[['Vape less.','Then stop.'],['Craving?','Breathe.'],['Watch it','go down.']]}
def html(L):
    im=lambda n:'data:image/png;base64,'+b64(f'{W}store/{n}-{L}.png')
    bar='<div class="sb"><b>9:41</b><i></i><span><svg viewBox="0 0 78 14" width="234" height="42" fill="#0F2B33"><rect x="0" y="8" width="3.200" height="5" rx="1"/><rect x="5" y="5.500" width="3.200" height="7.500" rx="1"/><rect x="10" y="3" width="3.200" height="10" rx="1"/><rect x="15" y="0.500" width="3.200" height="12.500" rx="1"/><path d="M32.500 2.300c2.700 0 5.200 1 7.100 2.800l1.400-1.500C38.700 1.500 35.700.3 32.500.3S26.300 1.500 24 3.600l1.400 1.500c1.900-1.800 4.400-2.800 7.100-2.800zm0 4.300c1.500 0 2.900.6 4 1.500l1.400-1.500c-1.500-1.300-3.400-2.100-5.400-2.100s-3.900.8-5.400 2.100l1.400 1.500c1.100-.9 2.500-1.500 4-1.500zm2.300 3.300c-.6-.5-1.400-.9-2.300-.9s-1.700.4-2.300.9l2.300 2.500z"/><rect x="47.500" y=".9" width="24" height="12" rx="3.700" fill="none" stroke="#0F2B33" stroke-opacity=".4" stroke-width="1"/><rect x="49.200" y="2.600" width="20.600" height="8.600" rx="2.300"/><path d="M73 5v4c.9-.3 1.500-1.100 1.500-2S73.900 5.300 73 5z" opacity=".45"/></svg></span></div>'
    phone=lambda n,c:f'<div class="ph {c}"><u></u><u></u><u></u><u></u><div class="bz"><div class="sc"><img src="{im(n)}">{bar}</div></div></div>'
    h=lambda i:'<h1 class="h%d">%s</h1>'%(i+1,'<br>'.join(H[L][i]))
    art=open(B+'art.js').read()+open(B+'places.js').read().split('const placeSky')[0]
    return '''<!doctype html><html dir="%s"><meta charset=utf-8><style>
@font-face{font-family:U;font-weight:200 900;src:url(data:font/woff2;base64,%s)}@font-face{font-family:D;font-weight:100 1000;src:url(data:font/woff2;base64,%s)}
*{margin:0;box-sizing:border-box}body{width:3960px;height:2868px;overflow:hidden;position:relative;font-family:D;background:#fff}
.sky{position:absolute;top:0;width:1320px;height:2868px}
.p{overflow:hidden;position:absolute;top:0;width:1320px;height:2868px}.p1{left:0}.p2{left:1320px}.p3{left:2640px}
h1{position:absolute;left:0;right:0;text-align:center;font:800 172px/1.1 U;letter-spacing:-.035em;color:#fff;z-index:6;white-space:nowrap}
.h1{top:176px}.h2{top:196px;font-size:196px}.h3{top:196px;font-size:190px}
.ph{position:absolute;width:1040px;left:140px;border-radius:176px;padding:9px;background:linear-gradient(105deg,#8E979F,#3A4249 12%%,#22282D 50%%,#454E56 88%%,#A3ABB2);box-shadow:0 90px 140px -40px #04122a8c}
.bz{border-radius:168px;padding:21px;background:#05080B}.sc{position:relative;border-radius:148px;overflow:hidden;aspect-ratio:1320/2868}.sc img{display:block;width:100%%;height:100%%}
.ph u{position:absolute;width:9px;border-radius:5px;background:#394148;left:-7px;top:420px;height:66px}.ph u:nth-child(2){top:550px;height:128px}.ph u:nth-child(3){top:710px;height:128px}.ph u:nth-child(4){left:auto;right:-7px;top:600px;height:206px}
.sb{position:absolute;inset:0 0 auto;direction:ltr;height:150px}.sb b{position:absolute;left:112px;top:50px;font:700 48px/1 D;color:#0F2B33;letter-spacing:-.01em}.sb i{position:absolute;left:50%%;top:32px;width:272px;height:80px;margin-left:-136px;border-radius:40px;background:#05080B}.sb span{position:absolute;right:62px;top:55px}.sb svg{width:200px;height:36px}
.n{position:absolute;z-index:5}.n svg{overflow:visible;display:block}
.cv{position:absolute;left:0;width:3960px;bottom:0}
.sun{position:absolute;border-radius:50%%}
.ring{position:absolute;border-radius:50%%;left:50%%;transform:translate(-50%%,-50%%)}
.card{position:absolute;z-index:5;overflow:hidden;background:#fff;box-shadow:0 70px 120px -30px #030a2ab3}
.st{position:absolute;inset:0;width:100%%;height:100%%}
</style><body><div class="sky" style="left:0;background:linear-gradient(#1F86E4,#5DB0F4 45%%,#B9E0FB 82%%)"></div><div class="sky" style="left:1320px;background:linear-gradient(#F0604A,#FF8E6E 38%%,#FFC79C 82%%)"></div><div class="sky" style="left:2640px;background:linear-gradient(#0F1440,#2A2C78 48%%,#6B5BB0 86%%)"></div>
<div class="sun" style="width:760px;height:760px;right:3960px;margin-right:-1500px;top:560px;background:#FFE48A;opacity:.0"></div>
<svg class="st" viewBox="0 0 3960 2868"><g fill="#fff" id="stars"></g><circle cx="3700" cy="930" r="105" fill="#FFE9A8"/><circle cx="3655" cy="900" r="98" fill="#25296D"/></svg>
<svg class="cv" viewBox="0 0 3960 1500" height="1500"><defs><linearGradient id="a" gradientUnits="userSpaceOnUse" x1="0" x2="3960" y1="0" y2="0"><stop offset="0" stop-color="#8CC8F7"/><stop offset="0.33333" stop-color="#8CC8F7"/><stop offset="0.33334" stop-color="#FFB491"/><stop offset="0.66666" stop-color="#FFB491"/><stop offset="0.66667" stop-color="#4B469A"/><stop offset="1" stop-color="#4B469A"/></linearGradient><linearGradient id="b" gradientUnits="userSpaceOnUse" x1="0" x2="3960" y1="0" y2="0"><stop offset="0" stop-color="#E1F1FD"/><stop offset="0.33333" stop-color="#E1F1FD"/><stop offset="0.33334" stop-color="#FFE3CB"/><stop offset="0.66666" stop-color="#FFE3CB"/><stop offset="0.66667" stop-color="#7F74C4"/><stop offset="1" stop-color="#7F74C4"/></linearGradient></defs>
<g fill="url(#a)" id="far"></g></svg>
<div class="p p1">'''%('rtl' if L=='ar' else 'ltr',b64(F+'u.woff2'),b64(F+'d.woff2'))+h(0)+phone('wait','a')+'''<div class="n" id="n1"></div></div>
<div class="p p2">'''+h(1)+'<div class="ring" style="width:2000px;height:2000px;background:#ffffff24"></div><div class="ring" style="width:1620px;height:1620px;background:#ffffff33"></div><div class="ring" style="width:1240px;height:1240px;background:#ffffff40"></div>'+phone('calm','b')+'''<div class="n" id="n2"></div></div>
<div class="p p3">'''+h(2)+phone('stats','c')+'''<div class="card" id="cd"><img src="'''+im('stats')+'''"></div><div class="n" id="n3"></div></div>
<svg class="cv" style="z-index:7" viewBox="0 0 3960 1500" height="1500"><g fill="url(#b)" id="near"></g></svg>
<style>.a{top:1150px}.b{top:760px}.c{top:760px}</style>
<script>let clN=0;'''+art+'''
const fit={skin:'classic',neck:'scarf'},put=(id,m,w,x,y,r)=>{const e=document.getElementById(id);e.innerHTML=cloud(m,w,false,false,fit);e.style.cssText+=`left:${x}px;top:${y}px;${r?'transform:rotate('+r+'deg)':''}`};
put('n1','wave',690,315,652);
const cy=760+30+(1040-60)*2868/1320*.383;document.querySelectorAll('.ring').forEach(r=>r.style.top=cy+'px');put('n2','breathe',800,265,cy-372);
/* the graph card, cut out of the real screen and enlarged */
{const s=1210/1200,k=1,cd=document.getElementById('cd'),z=1236/(1200),x=60,y=585,w=1200,h=845;cd.style.cssText+=`left:${(1320-w*z)/2}px;top:1196px;width:${w*z}px;height:${h*z}px;border-radius:${72*z}px`;const i=cd.firstElementChild;i.style.cssText=`position:absolute;width:${1320*z}px;left:${-x*z}px;top:${-y*z}px`}
put('n3','cheer',350,772,1470,7);
let a=7,o='';const rnd=()=>(a=(a*73+41)%997)/997;for(let i=0;i<95;i++){const X=2560+rnd()*1400,Y=rnd()*1500;if(X>2700&&X<3900&&Y>170&&Y<660)continue;o+=`<circle cx="${X}" cy="${Y}" r="${2+rnd()*4.5}" opacity="${Math.min(1,(X-2560)/400)*(.35+rnd()*.6)}"/>`}document.getElementById('stars').innerHTML=o;
const puff=(id,y,rs,step,seed)=>{let s='',q=seed;for(let x=-200,i=0;x<4200;i++){q=(q*73+41)%997;const r=rs[0]+q/997*(rs[1]-rs[0]);s+=`<circle cx="${x+r*.7}" cy="${y+r*.55}" r="${r}"/>`;x+=r*step}s+=`<rect x="-10" y="${y+rs[0]*.55}" width="4000" height="1500"/>`;document.getElementById(id).innerHTML=s};
puff('far',560,[190,330],1.02,11);puff('near',1308,[130,230],1.0,5);
</script></body></html>'''
if __name__=='__main__':
    L=sys.argv[1] if len(sys.argv)>1 else 'en';open('/tmp/store.html','w').write(html(L))
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport={'width':3960,'height':2868});g.on('pageerror',lambda e:print('ERR',e));g.goto('file:///tmp/store.html');g.evaluate('document.fonts.ready');g.wait_for_timeout(700)
        0 and print(g.evaluate("[...document.querySelectorAll('h1')].map(h=>{const r=document.createRange();r.selectNodeContents(h);const b=r.getBoundingClientRect();return [Math.round(b.left%1320),Math.round(b.width),Math.round(b.bottom)]})"))
        g.screenshot(path='/tmp/store.png');b.close()
    im=Image.open('/tmp/store.png').convert('RGB')
    for i in range(3):im.crop((i*1320,0,(i+1)*1320,2868)).save(f'{W}store/out-{i+1}-{L}.png')
    G=60;S=Image.new('RGB',(3960+G*4,2868+G*2),'#fff')
    from PIL import ImageDraw
    m=Image.new('L',(1320,2868),0);ImageDraw.Draw(m).rounded_rectangle((0,0,1319,2867),110,fill=255)
    for i in range(3):S.paste(im.crop((i*1320,0,(i+1)*1320,2868)),(G+i*(1320+G),G),m)
    S.resize((S.width//3,S.height//3),Image.LANCZOS).save('/tmp/sheet.png')
