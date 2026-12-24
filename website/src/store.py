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
.scn{position:absolute;width:1320px;height:1083px;overflow:visible;clip-path:inset(-900px 0 0 0)}.gr{position:absolute;width:1320px;top:1380px;bottom:0}.sun{position:absolute;border-radius:50%%}
.ring{position:absolute;border-radius:50%%;left:50%%;transform:translate(-50%%,-50%%)}
.card{position:absolute;z-index:5;overflow:hidden;background:#fff;box-shadow:0 70px 120px -30px #030a2ab3}
.st{position:absolute;inset:0;width:100%%;height:100%%}
</style><body><div class="sky" style="left:0;background:linear-gradient(#1B84E3,#58B0F5 24%%,#C4E8FD 37%%)"></div><div class="sky" style="left:1320px;background:linear-gradient(#EE5C46,#FF8A66 20%%,#FFC58F 34%%)"></div><div class="sky" style="left:2640px;background:linear-gradient(#0F1440,#26306F 22%%,#4A66A0 36%%)"></div>
<div class="sun" style="width:760px;height:760px;right:3960px;margin-right:-1500px;top:560px;background:#FFE48A;opacity:.0"></div>
<svg class="scn" id="s1" style="left:0;top:330px"></svg><svg class="scn" id="s2" style="left:1320px;top:250px"></svg><svg class="scn" id="s3" style="left:2640px;top:330px"></svg><div class="gr" style="left:0;background:#F8DFA6"></div><div class="gr" style="top:1325px;left:1320px;background:#F0A868"></div><div class="gr" style="left:2640px;background:#B9CBE6"></div><svg class="st" viewBox="0 0 3960 2868"><g fill="#fff" id="stars"></g></svg><div class="p p1">'''%('rtl' if L=='ar' else 'ltr',b64(F+'u.woff2'),b64(F+'d.woff2'))+h(0)+phone('wait','a')+'''<div class="n" id="n1"></div></div>
<div class="p p2">'''+h(1)+'<div class="ring" style="width:2000px;height:2000px;background:#ffffff24"></div><div class="ring" style="width:1620px;height:1620px;background:#ffffff33"></div><div class="ring" style="width:1240px;height:1240px;background:#ffffff40"></div>'+phone('calm','b')+'''<div class="n" id="n2"></div></div>
<div class="p p3">'''+h(2)+phone('stats','c')+'''<div class="card" id="cd"><img src="'''+im('stats')+'''"></div><div class="n" id="n3"></div></div>
<svg class="st" style="z-index:7" viewBox="0 0 3960 2868" id="near"></svg>
<style>.a{top:1150px}.b{top:760px}.c{top:760px}</style>
<script>let clN=0;'''+art+'''
const put=(id,m,w,x,y,r,fit)=>{const e=document.getElementById(id);e.innerHTML=cloud(m,w,false,false,{skin:'classic',...fit});e.style.cssText+=`left:${x}px;top:${y}px;${r?'transform:rotate('+r+'deg)':''}`};
put('n1','cheer',760,270,560,0,{hat:'straw',pet:'cat'});
const cy=760+30+(1040-60)*2868/1320*.383;document.querySelectorAll('.ring').forEach(r=>r.style.top=cy+'px');put('n2','breathe',800,265,cy-372,0,{hat:'studio'});
/* the graph card, cut out of the real screen and enlarged */
{const s=1210/1200,k=1,cd=document.getElementById('cd'),z=1236/(1200),x=60,y=585,w=1200,h=845;cd.style.cssText+=`left:${(1320-w*z)/2}px;top:1196px;width:${w*z}px;height:${h*z}px;border-radius:${72*z}px`;const i=cd.firstElementChild;i.style.cssText=`position:absolute;width:${1320*z}px;left:${-x*z}px;top:${-y*z}px`}
put('n3','cheer',370,752,1464,8,{hat:'beanie',eyes:'ski'});
let a=7,o='';const rnd=()=>(a=(a*73+41)%997)/997;for(let i=0;i<95;i++){const X=2560+rnd()*1400,Y=rnd()*1500;if(X>2700&&X<3900&&Y>170&&Y<660)continue;o+=`<circle cx="${X}" cy="${Y}" r="${2+rnd()*4.5}" opacity="${Math.min(1,(X-2560)/400)*(.35+rnd()*.6)}"/>`}document.getElementById('stars').innerHTML=o;
const sc=(id,p,d,f)=>{const e=document.getElementById(id);e.setAttribute('viewBox','0 0 390 320');let h=PLACE[p](d).replace(/<rect width="390" height="320" fill="url\(#pg\)"\/>/,'');if(f)h=f(h);e.innerHTML=h};
sc('s1','beach',false,h=>h.replace('<path d="M54 84h64','<path transform="translate(-62 34) scale(.92)" d="M54 84h64'));sc('s2','sahara',false,h=>h.replace(/<circle cx="292"[^>]*>/,'<circle cx="195" cy="222" r="97" fill="#FFE08F"/>').replace('#F2B673','#FFA877').replace('#E09A52','#F08A5A').replace('#E59A54','#EE8B58').replace('#CF7F3B','#D86F48').replace('#F6C98C','#F0A868').replace('#FFF4D2','#FFE3A0'));sc('s3','snow',true,h=>h.replace(/<g fill="#fff">.*?<\/g>/,''));
const hill=(x,c,c2,q)=>`<g transform="translate(${x} 0)"><svg x="0" y="0" width="1320" height="2868" viewBox="0 0 1320 2868"><path d="M-20 ${2636+q}Q360 2550 760 2604T1340 2590V2900H-20z" fill="${c}"/><path d="M-20 2770Q420 2680 860 2750T1340 2725V2900H-20z" fill="${c2}"/></svg></g>`;
document.getElementById('near').innerHTML=hill(0,'#FBE7B8','#F8DFA6',0)+hill(1320,'#F7BA80','#F0A868',0)+hill(2640,'#DCE8F7','#C3D3EA',0);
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
