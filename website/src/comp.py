# puts the filmed app on the skies, with titles, touches, slides and music. 886x1920, 30 fps, what Apple asks for
import json,subprocess,base64,sys,numpy as np,cv2
from playwright.sync_api import sync_playwright
W,H=886,1920;AW,AH=760,1468;AX,AY=63,372;R=62;L='en'
SKY={'storm':('#232B45','#465273','#8391B0','#5B6784','#3C4766'),'log':('#1F86E4','#5DB0F4','#B9E0FB','#E1F1FD','#9BD0F9'),'crave':('#F0604A','#FF8E6E','#FFC79C','#FFE3CB','#FFB891'),'game':('#0E9A6B','#35BE8D','#A9EBCF','#E2F8EE','#7CDDB6'),'stats':('#0F1440','#2A2C78','#6B5BB0','#7F74C4','#4B469A'),'buddy':('#6B4BE0','#9A7CF5','#D0BFFF','#EFE8FF','#B7A0FA'),'shop':('#F0447F','#FF7FA8','#FFC2D6','#FFE4EE','#FFA3C1')}
T={'en':{'a':['Quit vaping','with Nimbo.'],'s':['It starts','stormy.'],'b':['Wait longer.','It clears up.'],'c':['Craving?','Breathe.'],'d':['Or play','it away.'],'e':['Watch it','go down.'],'f':['Better with','a friend.'],'g':['Dress','Nimbo up.'],'h':['Your turn.','Start today.']}}[L]
# scene, start frame inside the clip, frames, titles [(from frame, key)]
CUT=[('storm',0,122,[(0,'a'),(58,'s')]),('log',0,140,[(0,'b')]),('crave',0,138,[(0,'c')]),('game',0,112,[(0,'d')]),('stats',0,96,[(0,'e')]),('buddy',0,138,[(0,'f')]),('shop',0,176,[(0,'g'),(124,'h')])]
X=14 # frames of overlap
b64=lambda p:base64.b64encode(open(p,'rb').read()).decode()
def assets():
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport={'width':W,'height':H});O={}
        for k,(a,m,z,n,f) in SKY.items():
            g.set_content(f'''<body style="margin:0;height:{H}px;background:linear-gradient({a},{m} 46%,{z} 88%);overflow:hidden"><svg width="{W}" height="{H}" id="s"></svg><script>let h='',q=0;const puff=(y,r0,r1,c,s)=>{{q=s;h+='<g fill="'+c+'">';for(let x=-90;x<980;){{q=(q*73+41)%997;const r=r0+q/997*(r1-r0);h+='<circle cx="'+(x+r*.7)+'" cy="'+(y+r*.55)+'" r="'+r+'"/>';x+=r}}h+='<rect x="0" y="'+(y+r0*.55)+'" width="{W}" height="900"/></g>'}};{"for(let i=0,q=5;i<46;i++){q=(q*73+41)%997;const x=q%886;q=(q*73+41)%997;const y=q%760;if(y>50&&y<310&&x>90&&x<800)continue;h+='<circle cx='+x+' cy='+y+' r='+(1.4+i%4)+' fill=#fff opacity='+(.35+(i%5)/8)+' />'}" if k=='stats' else ''}puff(1250,110,190,'{f}',11);puff(1770,80,140,'{n}',5);document.getElementById('s').innerHTML=h</script>''');O['bg:'+k]=cv2.imdecode(np.frombuffer(g.screenshot(),np.uint8),1)
        for k,l in T.items():
            g.set_content(f'''<style>@font-face{{font-family:U;font-weight:200 900;src:url(data:font/woff2;base64,{b64('/tmp/gt/website/site/f/u.woff2')})}}</style><body style="margin:0;background:transparent"><h1 id=h style="position:absolute;top:66px;left:0;right:0;margin:0;text-align:center;font:800 112px/1.12 U;letter-spacing:-.035em;color:#fff;white-space:nowrap"><span id=x style="display:inline-block">{'<br>'.join(l)}</span></h1>''');g.evaluate('document.fonts.ready');g.wait_for_timeout(120)
            w=g.evaluate("document.getElementById('x').offsetWidth")
            if w>770:g.evaluate("s=>document.getElementById('h').style.fontSize=s+'px'",112*770/w)
            im=cv2.imdecode(np.frombuffer(g.screenshot(omit_background=True),np.uint8),-1)[:350];O['t:'+k]=(im[...,:3],im[...,3])
        b.close()
    return O
def clip(n):
    d=subprocess.run(['ffmpeg','-loglevel','error','-i',f'vid/{n}.mp4','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout;return np.frombuffer(d,np.uint8).reshape(-1,AH,AW,3)
ez=lambda u:1-(1-min(1,max(0,u)))**3
io=lambda u:(lambda u:4*u*u*u if u<.5 else 1-(-2*u+2)**3/2)(min(1,max(0,u)))
mask=np.zeros((AH*4//4,AW),np.uint8);big=np.zeros((AH*4,AW*4),np.uint8);r=R*4;cv2.rectangle(big,(r,0),(AW*4-r,AH*4),255,-1);cv2.rectangle(big,(0,r),(AW*4,AH*4-r),255,-1);[cv2.circle(big,c,r,255,-1) for c in((r,r),(AW*4-r,r),(r,AH*4-r),(AW*4-r,AH*4-r))];mask=cv2.resize(big,(AW,AH),interpolation=cv2.INTER_AREA)
sh=np.zeros((H//4,W//4),np.uint8);sh[(AY+44)//4:(AY+AH+30)//4,(AX+16)//4:(AX+AW-16)//4]=255;sh=cv2.resize(cv2.GaussianBlur(sh,(0,0),12),(W,H))
def blend(dst,src,a,x,y,op=1.0):
    h,w=src.shape[:2];x0,y0=max(0,x),max(0,y);x1,y1=min(dst.shape[1],x+w),min(dst.shape[0],y+h)
    if x0>=x1 or y0>=y1 or op<=0:return
    s=src[y0-y:y1-y,x0-x:x1-x];m=a[y0-y:y1-y,x0-x:x1-x];d=dst[y0:y1,x0:x1]
    if op>=1:
        k=m==255;f=(m.astype(np.uint16))[...,None];o=((s.astype(np.uint16)*f+d.astype(np.uint16)*(255-f)+127)//255).astype(np.uint8);dst[y0:y1,x0:x1]=o
    else:
        f=(m.astype(np.float32)*op/255)[...,None];dst[y0:y1,x0:x1]=(s*f+d*(1-f)+.5).astype(np.uint8)
def frame(out,O,C,TO,i,f,dx):
    n,s0,N,tt=CUT[i];im=C[n][min(len(C[n])-1,s0+f)].copy()
    for a,x,y,hold in TO[n]:
        u=f+s0-a
        if -3<=u<hold+7:
            op=min(1,(u+4)/4)*min(1,(hold+7-u)/7);px,py=int(x*AW/440),int(y*AW/440);rr=int(46-10*min(1,max(0,u+1)/3)) if u<hold else 40
            ov=im.copy();cv2.circle(ov,(px,py),rr+5,(60,40,20),-1,cv2.LINE_AA);im=cv2.addWeighted(ov,.18*op,im,1-.18*op,0);ov=im.copy();cv2.circle(ov,(px,py),rr,(255,255,255),-1,cv2.LINE_AA);im=cv2.addWeighted(ov,.62*op,im,1-.62*op,0)
    M=np.float32([[1,0,dx],[0,1,0]]);s=cv2.warpAffine(sh,M,(W,H)) if dx else sh
    k=(256-(s.astype(np.uint16)*70//255));out[AY:]=((out[AY:].astype(np.uint16)*k[AY:][...,None])>>8).astype(np.uint8)
    blend(out,im,mask,AX+dx,AY)
def title(out,O,i,f,op):
    n,s0,N,tt=CUT[i]
    for j,(a,k) in enumerate(tt):
        z=tt[j+1][0] if j+1<len(tt) else 10**6;u=f-a
        if u<0 and j:continue
        o=1.0
        if j:o=ez(u/9)
        if f>=z:o*=1-(f-z)/6
        if o<=0:continue
        im,al=O['t:'+k];blend(out,im,al,0,int((1-ez(u/12))*26) if (j or i) else 0,min(1,o*op) if o*op<.999 else 1.0)
def main(still=None):
    O=assets();C={n:clip(n) for n,*_ in CUT};TO={n:json.load(open(f'vid/{n}.json')) for n,*_ in CUT}
    st=[];t=0
    for n,_,N,_t in CUT:st.append(t);t+=N-X
    tot=t+X;print(tot,tot/30,st);hits=[(st[i]+a-s0)/30 for i,(n,s0,N,_t) in enumerate(CUT) for a,*_ in TO[n] if 0<=a-s0<N];json.dump({'len':tot/30,'hits':hits,'cuts':[x/30 for x in st]},open('vid/beats.json','w'))
    def draw(F):
        i=max(k for k in range(len(CUT)) if st[k]<=F);f=F-st[i]
        if i and f<X:
            u=io((f+1)/(X+1));g=f+st[i]-st[i-1];d=int(round(u*W));P=[]
            for j,h in((i-1,g),(i,f)):
                o=O['bg:'+CUT[j][0]].copy();frame(o,O,C,TO,j,h,0);title(o,O,j,h if j==i-1 else 99 if len(CUT[j][3])<2 else 40,1);P.append(o)
            out=np.hstack([P[0][:,d:],P[1][:,:d]])
        else:
            out=O['bg:'+CUT[i][0]].copy();frame(out,O,C,TO,i,f,0);title(out,O,i,f if not i else max(f,40),1)
        return out
    if still:
        cv2.imwrite('/tmp/vs.png',np.hstack([cv2.resize(draw(F),(354,768),interpolation=cv2.INTER_AREA) for F in still]));return
    ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-profile:v','high','-level','4.0','-preset','fast','-b:v','11M','-maxrate','12M','-bufsize','20M','-g','30','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','vid/_v.tmp.mp4'],stdin=subprocess.PIPE)
    for F in range(tot):ff.stdin.write(draw(F).tobytes())
    ff.stdin.close();assert ff.wait()==0;import os;os.replace('vid/_v.tmp.mp4','vid/_v.mp4');print('video ok')
if __name__=='__main__':main([int(x) for x in sys.argv[1].split(',')] if len(sys.argv)>1 else None)
