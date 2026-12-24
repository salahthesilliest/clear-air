# the App Store set: one small story. 1320x2868 each
import sys,base64
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw
W='/home/claude/web/';B='/home/claude/buddy/';F='/tmp/gt/website/site/f/'
b64=lambda p:base64.b64encode(open(p,'rb').read()).decode();L=sys.argv[1] if len(sys.argv)>1 else 'en'
H={'en':[['Quit vaping','with Nimbo.'],['It starts','stormy.'],['Wait longer.','It clears up.'],['Craving?','Breathe.'],['Watch it','go down.'],['Better with','a friend.']],
'fr':[['Arrête la vape','avec Nimbo.'],['Au début,','c’est l’orage.'],['Attends un peu.','Ça s’éclaircit.'],['Une envie ?','Respire.'],['Regarde','ça baisser.'],['C’est mieux','à deux.']],
'es':[['Deja el vapeo','con Nimbo.'],['Al principio,','hay tormenta.'],['Espera un poco.','Se despeja.'],['¿Ganas?','Respira.'],['Mira cómo','baja.'],['Mejor','con un amigo.']],
'ar':[['اترك الفيب','مع نيمبو'],['في البداية','عاصفة'],['انتظر أكثر','وستصفو السماء'],['تشعر برغبة؟','تنفّس'],['شاهد الأرقام','تنخفض'],['مع صديق','أسهل']]}[L]
# screen, sky, cloud colours (front, back), phone top
P=[('today',('#FF7A5C','#FF9E7A','#FFD0AE'),('#FFF0E2','#FFBC97'),1130),('storm',('#232B45','#465273','#8391B0'),('#5B6784','#3C4766'),1130),('wait',('#1F86E4','#5DB0F4','#B9E0FB'),('#EAF5FE','#93CBF8'),1130),('calm',('#5B45D6','#8A73F0','#CDBDFF'),('#EFE9FF','#A795F5'),770),('stats',('#0F1440','#2A2C78','#6B5BB0'),('#7F74C4','#4B469A'),770),('buddy',('#0C9A6C','#36BF8E','#AEEBD1'),('#E6F9F0','#7DDDB7'),1130)]
SB='<div class="sb"><b>9:41</b><i></i><span><svg viewBox="0 0 78 14" width="200" height="36" fill="#0F2B33"><rect x="0" y="8" width="3.200" height="5" rx="1"/><rect x="5" y="5.500" width="3.200" height="7.500" rx="1"/><rect x="10" y="3" width="3.200" height="10" rx="1"/><rect x="15" y=".5" width="3.200" height="12.500" rx="1"/><path d="M32.500 2.300c2.700 0 5.200 1 7.100 2.800l1.400-1.500C38.700 1.500 35.700.3 32.500.3S26.300 1.500 24 3.600l1.400 1.500c1.900-1.800 4.400-2.800 7.100-2.800zm0 4.300c1.500 0 2.900.6 4 1.500l1.400-1.500c-1.500-1.300-3.400-2.100-5.400-2.100s-3.900.8-5.400 2.100l1.400 1.500c1.100-.9 2.500-1.500 4-1.500zm2.300 3.300c-.6-.5-1.400-.9-2.300-.9s-1.700.4-2.300.9l2.300 2.500z"/><rect x="47.500" y=".9" width="24" height="12" rx="3.700" fill="none" stroke="#0F2B33" stroke-opacity=".4"/><rect x="49.200" y="2.600" width="20.600" height="8.600" rx="2.300"/><path d="M73 5v4c.9-.3 1.500-1.100 1.500-2S73.900 5.300 73 5z" opacity=".45"/></svg></span></div>'
CSS='''@font-face{font-family:U;font-weight:200 900;src:url(data:font/woff2;base64,%s)}@font-face{font-family:D;font-weight:100 1000;src:url(data:font/woff2;base64,%s)}
@font-face{font-family:UA;font-weight:600 900;src:url(data:font/woff2;base64,%s)}*{margin:0;box-sizing:border-box}[data-l=ar] h1{font-family:UA!important;letter-spacing:0!important;font-size:152px;line-height:1.3!important;top:150px!important}body{width:1320px;height:2868px;overflow:hidden;position:relative;font-family:D}h1{position:absolute;top:190px;left:0;right:0;text-align:center;font:800 176px/1.1 U;letter-spacing:-.035em;color:#fff;z-index:6;white-space:nowrap}h1 span{display:inline-block}
.ph{position:absolute;width:1040px;left:140px;border-radius:176px;padding:9px;background:linear-gradient(105deg,#8E979F,#3A4249 12%%,#22282D 50%%,#454E56 88%%,#A3ABB2);box-shadow:0 90px 140px -40px #04122a8c;z-index:2}.bz{border-radius:168px;padding:21px;background:#05080B}.sc{position:relative;border-radius:148px;overflow:hidden;aspect-ratio:1320/2868}.sc img{display:block;width:100%%;height:100%%}
.ph u{position:absolute;width:9px;border-radius:5px;background:#394148;left:-7px;top:420px;height:66px}.ph u:nth-child(2){top:550px;height:128px}.ph u:nth-child(3){top:710px;height:128px}.ph u:nth-child(4){left:auto;right:-7px;top:600px;height:206px}
.sb{position:absolute;inset:0 0 auto;direction:ltr;height:150px}.sb b{position:absolute;left:112px;top:50px;font:700 48px/1 D;color:#0F2B33}.sb i{position:absolute;left:50%%;top:32px;width:272px;height:80px;margin-left:-136px;border-radius:40px;background:#05080B}.sb span{position:absolute;right:62px;top:55px}
.n{position:absolute;z-index:5}.n svg{overflow:visible;display:block}.bg{position:absolute;inset:0;width:1320px;height:2868px}.fr{z-index:7}.card{position:absolute;z-index:4;overflow:hidden;background:#fff;box-shadow:0 70px 120px -30px #030a2ab3}'''%(b64(F+'u.woff2'),b64(F+'d.woff2'),b64(F+'a8.woff2'))
JS='''let clN=0;%s;const put=(m,w,x,y,r,f)=>{const e=document.createElement('div');e.className='n';e.innerHTML=cloud(m,w,false,false,{skin:'classic',...f});e.style.cssText=`left:${x}px;top:${y}px;transform:rotate(${r}deg)`;document.body.append(e)};
const bg=document.getElementById('bg'),fr=document.getElementById('fr');const puff=(y,r0,r1,c,q)=>{let s='<g fill="'+c+'">';for(let x=-160;x<1500;){q=(q*73+41)%%997;const r=r0+q/997*(r1-r0);s+=`<circle cx="${x+r*.7}" cy="${y+r*.55}" r="${r}"/>`;x+=r}return s+`<rect x="-10" y="${y+r0*.55}" width="1400" height="1900"/></g>`};'''%(open(B+'art.js').read())
EX=[ # what happens in each picture
 "bg.innerHTML=puff(1900,190,320,'%(b)s',11);put('wave',760,262,574,0,{hand:'matcha'});",
 "let s='',q=9;for(let i=0;i<95;i++){q=(q*73+41)%%997;const x=q/997*1500-60;q=(q*73+41)%%997;const y=q/997*2500+80;if(y<700&&x>60&&x<1260)continue;const l=60+(i%%4)*22;s+=`<path d=\"M${x} ${y}l${-l*.28} ${l}\"/>`}bg.innerHTML='<g stroke=\"#B9C7E6\" stroke-width=\"9\" stroke-linecap=\"round\" opacity=\".55\">'+s+'</g>'+puff(1900,190,320,'%(b)s',23);put('stormy',780,262,556,0,{});document.querySelectorAll('.n svg path').forEach(p=>{if(/F7B92B/i.test(p.getAttribute('fill')||''))p.remove()});",
 "bg.innerHTML='<circle cx=\"1190\" cy=\"1010\" r=\"270\" fill=\"#FFE27A\"/><circle cx=\"1190\" cy=\"1010\" r=\"350\" fill=\"#FFE27A\" opacity=\".28\"/>'+puff(1900,190,320,'%(b)s',5);put('cheer',760,262,574,0,{eyes:'shades'});",
 "const cy=770+30+980*2868/1320*.383;bg.innerHTML=[1000,810,620].map((r,i)=>`<circle cx=\"660\" cy=\"${cy}\" r=\"${r}\" fill=\"#fff\" opacity=\"${.12+i*.04}\"/>`).join('')+puff(2000,190,320,'%(b)s',11);put('breathe',780,267,cy-368,0,{hat:'studio'});",
 "let s='',q=7;for(let i=0;i<80;i++){q=(q*73+41)%%997;const x=q/997*1320;q=(q*73+41)%%997;const y=q/997*1500;if(y>170&&y<660&&x>80&&x<1240)continue;s+=`<circle cx=\"${x}\" cy=\"${y}\" r=\"${2+i%%5}\" opacity=\"${.35+(i%%6)/10}\"/>`}bg.innerHTML='<g fill=\"#fff\">'+s+'</g>'+puff(2000,190,320,'%(b)s',3);{const z=1.03,c=document.createElement('div');c.className='card';c.style.cssText=`left:${(1320-1200*z)/2}px;top:1206px;width:${1200*z}px;height:${%(ch)d*z}px;border-radius:${72*z}px`;c.innerHTML='<img src=\"'+document.querySelector('.sc img').src+'\" style=\"position:absolute;width:'+1320*z+'px;left:'+-60*z+'px;top:'+-%(cy)d*z+'px\">';document.body.append(c)}put('cheer',%(nw)d,%(nx)d,%(ny)d,9,{feet:'board'});",
 "bg.innerHTML=puff(1900,190,320,'%(b)s',17);put('cheer',600,60,694,0,{hand:'matcha'});put('proud',600,640,694,0,{skin:'peach',hat:'ribbon'});"]
CD=dict(cy={'en':585,'fr':585,'es':675,'ar':600}[L],ch=881 if L=='ar' else 845,nw=390 if L=='en' else 340,nx=735 if L=='en' else 765,ny={'en':1446,'ar':1524}.get(L,1492))
def page(i):
    s,(a,m,z),(f,b),top=P[i];ex=(EX[i]%{'b':b,**CD})
    return f'''<!doctype html><html dir="ltr"><meta charset=utf-8><style>{CSS}</style><body data-l="{L}" style="background:linear-gradient({a},{m} 46%,{z} 84%)"><svg class="bg" id="bg" viewBox="0 0 1320 2868"></svg><h1 dir="auto"><span>{'<br>'.join(H[i])}</span></h1><div class="ph" style="top:{top}px"><u></u><u></u><u></u><u></u><div class="bz"><div class="sc"><img src="data:image/png;base64,{b64(f'{W}store/{s}-{L}.png')}">{SB}</div></div></div><svg class="bg fr" id="fr" viewBox="0 0 1320 2868"></svg><script>{JS}{ex}fr.innerHTML=puff(2700,130,225,'{f}',{5+i*9});</script>'''
if __name__=='__main__':
    O=[]
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport={'width':1320,'height':2868});g.on('pageerror',lambda e:print('ERR',e))
        for i in range(6):
            open('/tmp/sp.html','w').write(page(i));g.goto('file:///tmp/sp.html');g.evaluate('document.fonts.ready');g.wait_for_timeout(250);w=g.evaluate("document.querySelector('h1 span').offsetWidth")
            if w>1160:g.evaluate("s=>document.querySelector('h1').style.fontSize=s+'px'",(152 if L=='ar' else 176)*1160/w);g.wait_for_timeout(80)
            f=f'{W}store/n{i+1}-{L}.png';g.screenshot(path=f);O.append(Image.open(f).convert('RGB'))
            O[-1].save(f)
        b.close()
    G=50;S=Image.new('RGB',(1320*3+G*4,2868*2+G*3),'#fff');m=Image.new('L',(1320,2868),0);ImageDraw.Draw(m).rounded_rectangle((0,0,1319,2867),110,fill=255)
    for i,x in enumerate(O):S.paste(x,(G+i%3*(1320+G),G+i//3*(2868+G)),m)
    S.resize((S.width//3,S.height//3),Image.LANCZOS).save('/tmp/sheet6.png')
