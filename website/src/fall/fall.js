/* ================= the fall: Nimbo jumps off a cloud when you scroll, and lands on the phone =================
   Fall({stage,back,front,nb,chute,labels,seat,land,small,calm}) -> {draw(f, dt)}   f = 0 on the cloud, 1 landed
   back  = canvas behind Nimbo (sky, sun, clouds, friends)   front = canvas in front of it (near clouds, sparks) */
function Fall(o){
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),mix=(a,b,t)=>a+(b-a)*t,sm=t=>{t=cl(t);return t*t*(3-2*t)},seg=(f,a,b)=>cl((f-a)/(b-a)),TAU=Math.PI*2;
const B=o.back.getContext('2d'),F=o.front.getContext('2d');let W=0,H=0,R=1,small=o.small,seed=11;const PT=o.over||0,PB=o.over||0;/* drawn past the top and the bottom, behind the browser's own bars */let tone='';const rnd=()=>(seed=(seed*16807)%2147483647)/2147483647;
const cv=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c};
/* marshmallow clouds, the same white and blue as Nimbo, lit by a warm sun on the right */
const SH=[[[90,150,58],[160,112,74],[240,96,86],[322,124,70],[392,156,54],[130,172,56],[210,176,66],[300,178,62]],[[80,164,46],[140,130,62],[214,136,60],[280,104,76],[356,140,62],[416,170,42],[190,180,54],[320,184,52]],[[110,158,54],[182,120,72],[262,142,62],[330,162,50],[230,182,56],[150,184,46]],[[70,170,40],[122,140,58],[190,104,76],[270,86,88],[352,116,72],[414,154,54],[150,184,52],[240,184,62],[340,184,58]]];
const paint=(S,warm)=>{const c=cv(500,250),g=c.getContext('2d');for(const [x,y,r] of S){g.fillStyle='#fff';g.beginPath();g.arc(x,y,r,0,TAU);g.fill()}
 g.globalCompositeOperation='source-atop';for(const [x,y,r] of [...S].sort((a,b)=>a[1]-b[1])){const q=g.createRadialGradient(x+r*.28,y-r*.42,r*.1,x,y,r*1.04);q.addColorStop(0,'#FFFFFF');q.addColorStop(.7,'#FDFEFF');q.addColorStop(.93,'#EEF6FD');q.addColorStop(1,'#E1EFFA');g.fillStyle=q;g.beginPath();g.arc(x,y,r,0,TAU);g.fill()}
 let q=g.createLinearGradient(0,112,0,240);q.addColorStop(0,'rgba(150,200,238,0)');q.addColorStop(.55,'rgba(146,198,238,.24)');q.addColorStop(1,'rgba(120,180,230,.72)');g.fillStyle=q;g.fillRect(0,0,500,250);
 if(warm){q=g.createRadialGradient(430,20,10,430,20,330);q.addColorStop(0,'rgba(255,216,160,.42)');q.addColorStop(1,'rgba(255,214,150,0)');g.fillStyle=q;g.fillRect(0,0,500,250)}return c};
const blur=(c,k)=>{const s=cv(Math.ceil(c.width/k),Math.ceil(c.height/k)),a=s.getContext('2d');a.imageSmoothingQuality='high';a.drawImage(c,0,0,s.width,s.height);const d=cv(c.width/2,c.height/2),b=d.getContext('2d');b.imageSmoothingQuality='high';b.globalAlpha=.34;for(const [x,y] of [[-k/4,0],[k/4,0],[0,-k/4],[0,k/4]])b.drawImage(s,x,y,d.width,d.height);return d};
const SP=SH.map(s=>paint(s,0)),SW=SH.map(s=>paint(s,1)),NEAR=SP.map(c=>blur(c,14));
/* friends from the shop, each one under something that floats */
const pic=(svg,w,h)=>{const i=new Image(),out={c:null};i.onload=()=>{const c=cv(w,h);c.getContext('2d').drawImage(i,0,0,w,h);out.c=c};i.src='data:image/svg+xml;charset=utf-8,'+encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}" viewBox="${o.petBox||'-30 -84 60 96'}">${svg}</svg>`);return out};
const umb=(a,b)=>`<g stroke="#0F2B33" stroke-opacity=".32" stroke-width="1" fill="none"><path d="M-22-56L-6-20M22-56L6-20M0-58V-26"/></g><path d="M-26-54a26 24 0 0 1 52 0q-6.500-5-13 0-6.500-5-13 0-6.500-5-13 0-6.500-5-13 0z" fill="${a}"/><path d="M-13-54Q-11-74 0-78 11-74 13-54 6.500-59 0-54-6.500-59-13-54z" fill="${b}"/>`;
const PETS=(o.pets||[]).map((p,i)=>pic(umb(['#FF6B57','#F7B92B','#8662E8','#1FA971'][i%4],'#FFF7E8')+`<g transform="translate(0 6) scale(.86)">${p}</g>`,240,384));
/* the world: x across, y down (1 = one screen when close), z away from you */
const DEEP=9.4,C=[],N=[],A=[];
const build=()=>{seed=11;C.length=N.length=A.length=0;const k=small?.62:1;
 /* the sea of clouds you start on */
 for(let i=0;i<Math.round(58*k)+14;i++){const t=rnd(),z=1.55+t*t*9;C.push({x:(rnd()-.5)*(2.1+z*1.05),y:.5+rnd()*.14,z,s:.62+rnd()*.5,k:i%4,w:1,sea:1})}
 for(let i=0;i<Math.round(66*k);i++){const z=1.5+rnd()*6.4;let x=(rnd()-.5)*(1.5+z*.95);C.push({x,y:1.1+rnd()*(DEEP+z*.55),z,s:.34+rnd()*.52,k:i%4,w:rnd()<.35})}
 C.sort((a,b)=>b.z-a.z);
 for(let i=0;i<(small?9:13);i++){const sd=i%2?1:-1;N.push({x:sd*(.42+rnd()*.34),y:1+i*(DEEP-1.6)/(small?9:13)+rnd()*.3,z:.62+rnd()*.24,s:.7+rnd()*.5,k:i%4})}
 PETS.forEach((p,i)=>A.push({p,x:[.34,-.37,.35,-.35][i]*(small?1:.92)*(o.rtl?-1:1),y:[2.75,4.05,5.35,6.7][i],z:[1.35,1.5,1.45,1.4][i],s:small?.2:.23,r:i*1.7}))};
/* rings: the wait, longer each time */
const RG=[{y:2.5,r:.92,c:['#FFD25E','#F29F1D']},{y:4.3,r:1.18,c:['#FF9684','#F2513B']},{y:6.1,r:1.46,c:['#63EBB0','#17A56C']}];
const DUST=[];const spark=(x,y,n,c)=>{for(let i=0;i<n;i++){const a=rnd()*TAU,v=(.35+rnd())*Math.min(W,H)*.9;DUST.push({x,y,vx:Math.cos(a)*v,vy:Math.sin(a)*v*.7,l:1,s:3+rnd()*6,c:c[i%c.length],r:rnd()*6})}};
const size=()=>{const b=o.stage.getBoundingClientRect();W=b.width;H=o.stage.clientHeight;R=Math.min(devicePixelRatio||1,small?2:1.6);for(const c of [o.back,o.front]){c.width=Math.round(W*R);c.height=Math.round((H+PT+PB)*R)}build()};
let cam=0,vel=0,last=0,T=0,intro=o.calm?1:0,mx=0,my=0,tx=0,ty=0,done=-1,mood='',peek=0;
if(!small)addEventListener('pointermove',e=>{tx=e.clientX/innerWidth-.5;ty=e.clientY/innerHeight-.5},{passive:true});
const camAt=f=>f<.1?mix(0,.1,sm(f/.1)):f<.72?mix(.1,7.35,(f-.1)/.62):mix(7.35,DEEP-.7,1-(1-seg(f,.72,.98))**2);
const place=(p,cy)=>{const k=1/p.z;return[W/2+(p.x-mx*.05*k)*W*k*(small?1.5:1),cy+(p.y-cam)*H*k,k]};
const sky=(a,f)=>{const t=sm(f*2.1),c=(x,y)=>{const p=[1,3,5].map(i=>parseInt(x.slice(i,i+2),16)),q=[1,3,5].map(i=>parseInt(y.slice(i,i+2),16));return`rgb(${p.map((v,i)=>Math.round(mix(v,q[i],t)))})`};const g=B.createLinearGradient(0,0,0,H);g.addColorStop(0,c('#4FB2F6',o.end[0]));g.addColorStop(.42,c('#A6DBFB',o.end[2]));g.addColorStop(.66,c('#FFF0D8',o.end[2]));const low=c('#FFDFB4',o.end[1]);g.addColorStop(1,low);if(o.tone&&low!==tone){tone=low;o.tone(low)}B.globalAlpha=a;B.fillStyle=g;B.fillRect(0,-PT,W,H+PT+PB)};
const sun=(a,f)=>{const S=o.seat(),x=S.x+S.w*.02,y=S.y-S.w*.2-f*H*1.1+(1-intro)*H*.12,r=S.w*.6;if(y<-r*6||a<.02)return;B.save();B.translate(x,y);let g=B.createRadialGradient(0,0,r*.4,0,0,r*3.4);g.addColorStop(0,'rgba(255,240,196,.95)');g.addColorStop(.25,'rgba(255,232,176,.42)');g.addColorStop(1,'rgba(255,232,176,0)');B.globalAlpha=a;B.fillStyle=g;B.fillRect(-r*3.5,-r*3.5,r*7,r*7);B.globalAlpha=a*.3;B.fillStyle='#FFF6DA';for(let i=0;i<9;i++){const q=i/9*TAU+T*.03,w=.07+.035*Math.sin(T*.5+i*2);B.beginPath();B.moveTo(0,0);B.arc(0,0,Math.max(W,H)*1.05,q-w,q+w);B.fill()}B.globalAlpha=a;B.fillStyle='#FFE28A';B.beginPath();B.arc(0,0,r,0,TAU);B.fill();B.fillStyle='#FFF1BE';B.beginPath();B.arc(r*.1,-r*.1,r*.76,0,TAU);B.fill();B.restore()};
const birds=(a,f)=>{B.strokeStyle='#2E6E95';B.lineWidth=2.4;B.lineCap='round';for(let i=0;i<5;i++){const x=((T*16+i*46+(i%2)*20)%(W+260))-130,y=(small?o.seat().y-o.seat().w*.7:H*.16)+H*.026*Math.abs(i-2)-f*H*1.3+Math.sin(T+i)*5,w=9+(i%3)*2,u=Math.sin(T*6+i)*5;if(y<-20)continue;B.globalAlpha=a*.6;B.beginPath();B.moveTo(x-w,y-u);B.quadraticCurveTo(x-w*.4,y-3,x,y);B.quadraticCurveTo(x+w*.4,y-3,x+w,y-u);B.stroke()}};
const ring=(g,q,x,y,front,a)=>{const w=Math.min(W*.36,H*.34)*(small?.86:.8)*q.r,h=w*.26,t=w*.085;g.save();g.translate(x,y);g.rotate(-.07);g.globalAlpha=a;g.lineCap='butt';const s=front?0:Math.PI,e=front?Math.PI:TAU;
 g.strokeStyle=q.c[1];g.lineWidth=t*1.5;g.beginPath();g.ellipse(0,t*.42,w,h,0,s,e);g.stroke();g.strokeStyle=q.c[0];g.lineWidth=t;g.beginPath();g.ellipse(0,0,w,h,0,s,e);g.stroke();g.strokeStyle='rgba(255,255,255,.72)';g.lineWidth=t*.2;g.beginPath();g.ellipse(0,-t*.24,w,h,0,front?.25:Math.PI+.3,front?1.5:TAU-.9);g.stroke();g.restore()};
const cloudAt=(g,im,p,x,y,k,a)=>{const w=p.s*W*k*(small?1.55:.92),h=w/2;if(y+h<-40-PT||y-h>H+40+PB||x+w/2<-20||x-w/2>W+20)return;g.globalAlpha=a;g.drawImage(im,x-w/2,y-h*.62,w,h)};
const set=m=>{if(m!==mood){mood=m;for(const e of o.nb.querySelectorAll('[data-m]'))e.style.opacity=e.dataset.m===m?1:0}};
/* where Nimbo is, for any f */
const pose=(f)=>{const S=o.seat(),L=o.land(),w0=S.w,mid={x:W/2,y:H*(small?.53:.5)};let x,y,r=0,w,sx=1,sy=1,b=Math.sin(T*1.9)*3;
 if(f<.03){const t=sm(f/.03);x=S.x;y=S.y+b*(1-t);w=w0;sy=1-.16*t;sx=1+.11*t;set('wave')}
 else if(f<.17){const t=seg(f,.03,.17),j=Math.sin(Math.min(1,t*1.12)*Math.PI);x=mix(S.x,mid.x,sm(t));y=mix(S.y,mid.y,t*t)-j*H*(small?.2:.26);w=mix(w0,o.fw(),t);r=(S.x>=W/2-2?-1:1)*360*sm(t);const q=Math.min(1,t*6);sy=mix(.84,1.06,q);sx=mix(1.11,.96,q);set('cheer')}
 else{const t=seg(f,.17,.72),g=RG.map(()=>0);x=mid.x+Math.sin(t*Math.PI*4)*W*(small?.035:.03)*(1-seg(f,.66,.72));y=mid.y+Math.sin(T*2.3)*5;w=o.fw();r=Math.sin(t*Math.PI*4+1.2)*9*(1-seg(f,.66,.72));const v=cl(Math.abs(vel)*.05,0,.14);sy=1+v;sx=1-v*.7;set(f<.735?'cheer':'proud');
  if(f>.72){const u=seg(f,.72,.95),e=sm(u),k=Math.sin(seg(f,.72,.78)*Math.PI);if(!small)y+=H*.13*sm(seg(f,.715,.76))*(1-e);x=mix(x,L.x,e);y=mix(y,L.y,e)-k*H*.05;w=mix(w,L.w,e);r=Math.sin(u*9)*8*(1-u);sx=sy=1}
  if(f>=.95){const u=seg(f,.95,1),k=Math.sin(u*Math.PI)*(1-u);x=L.x;y=L.y;w=L.w;r=0;sy=1-k*.34;sx=1+k*.24;set('wave')}}
 return{x,y,w,r,sx,sy}};
const sizeOnce=()=>{size();addEventListener('resize',()=>{const b=o.stage.getBoundingClientRect();if(Math.abs(b.width-W)>1||Math.abs(o.stage.clientHeight-H)>120||!small)size()})};sizeOnce();
let was=0;
return{size,get rect(){return{W,H}},draw(f,dt){
 T+=dt;intro=o.calm?1:cl(intro+dt/1.7);const I=1-(1-intro)**4;mx+=(tx-mx)*.06;my+=(ty-my)*.06;
 const c0=cam;cam=camAt(f)-(1-I)*.62-my*.02;const v=dt?(camAt(f)-camAt(last))/dt:0;vel+=(v-vel)*.18;
 const fade=1-seg(f,.93,1);o.back.style.opacity=fade;
 B.setTransform(R,0,0,R,0,PT*R);F.setTransform(R,0,0,R,0,PT*R);F.clearRect(0,-PT,W,H+PT+PB);
 if(fade>0){sky(1,f);sun(1-seg(f,.5,.85),f);birds(1-seg(f,.1,.3),f)}else B.clearRect(0,-PT,W,H+PT+PB);
 const cy=mix(H*(small?.6:.46),H*.5,sm(seg(f,.05,.2)));
 if(fade>0)for(const p of C){const q=place(p,cy);const x=q[0]+Math.sin(T*.12+p.x*9)*8*q[2]*(p.sea?1:1.6);cloudAt(B,(p.w?SW:SP)[p.k],p,x,q[1],q[2],cl(1.3-p.z*.055))}
 /* the cloud Nimbo sits on */
 const S=o.seat(),sw=S.w*(small?2.5:2.35),sy=S.y+S.w*.36-(cam+(1-I)*.62)*H*1.05+(1-I)*H*.5;if(sy>-sw&&fade>0){B.globalAlpha=1;B.drawImage(SW[3],S.x-sw/2,sy-sw*.2,sw,sw/2)}
 for(const a of A){const q=place(a,cy);const w=a.s*Math.min(W,H*1.2)*q[2],h=w*1.6,x=q[0]+Math.sin(T*.8+a.r)*10;if(q[1]<-h||q[1]>H+h||!a.p.c||fade<=0)continue;B.save();B.globalAlpha=1;B.translate(x,q[1]);B.rotate(Math.sin(T*1.1+a.r)*.1);B.drawImage(a.p.c,-w/2,-h/2,w,h);B.restore()}
 const P=pose(f),done2=[];
 RG.forEach((q,i)=>{const y=P.y+(q.y-cam)*H*.95,x=W/2+(i-1)*W*.012,a=cl((H*1.15-y)/(H*.2))*cl((y+H*.2)/(H*.2));if(a>0){ring(B,q,x,y,false,a);ring(F,q,x,y,true,a)}const near=q.y-cam;const lb=o.labels[i];if(lb){const s=cl((.8-near)/.3)*cl((near+1.02)/.28);lb.style.opacity=s;lb.style.visibility=s>.01?'visible':'hidden';lb.style.transform=`translateY(${((1-cl((.8-near)/.3))*60-(1-cl((near+1.02)/.28))*60).toFixed(1)}px) scale(${mix(.86,1,cl((.8-near)/.3)).toFixed(3)})`}
  if(!o.calm&&(last<f)&&c0<q.y&&cam>=q.y)spark(P.x,P.y,small?26:44,[q.c[0],q.c[1],'#fff'])});
 if(o.cap){const s=seg(f,.2,.25)*(1-seg(f,.68,.72));o.cap.style.opacity=s}
 /* Nimbo itself */
 const rise=(1-I)*H*.42;o.nb.style.transform=`translate(${P.x.toFixed(1)}px,${(P.y+rise).toFixed(1)}px) rotate(${P.r.toFixed(2)}deg) scale(${(P.w/200*P.sx).toFixed(4)},${(P.w/200*P.sy).toFixed(4)})`;
 const u=seg(f,.715,.765),ov=u<=0?0:1+Math.sin(u*Math.PI)*.16*(u<1?1:0)-(1-u)**3,off=seg(f,.95,.995);o.chute.style.opacity=u>0?(1-off):0;o.chute.style.transform=`translate(-50%,-100%) translate(${off*180}px,${-off*70}px) rotate(${off*38}deg) scale(${(ov*mix(.75,1,u)*(small?1:.8)).toFixed(3)},${(ov*(small?1:.8)).toFixed(3)})`;
 if(o.on)o.on(f,P);
 if(!o.calm&&last<.955&&f>=.955)spark(P.x,P.y+P.w*.3,small?34:60,['#FF6B57','#F7B92B','#3DDC97','#6FC3FF','#fff']);
 /* near clouds rush past, and the white-out when you go through the sea */
 for(const p of N){const q=place(p,cy);cloudAt(F,NEAR[p.k],p,q[0],q[1],q[2],.94*fade)}
 const wh=Math.max(0,1-Math.abs(cam-.62)/.36);if(wh>0&&f>.08){const g=F.createRadialGradient(W/2,H/2,Math.min(W,H)*.1,W/2,H/2,Math.max(W,H)*.75);g.addColorStop(0,`rgba(255,255,255,${.35*wh})`);g.addColorStop(1,`rgba(255,255,255,${.96*wh})`);F.globalAlpha=1;F.fillStyle=g;F.fillRect(0,-PT,W,H+PT+PB)}
 const sp=cl(Math.abs(vel)*.34-.12,0,.75);if(sp>.02&&f>.16&&f<.74){F.strokeStyle='#fff';F.lineCap='round';for(let i=0;i<(small?12:22);i++){const a=(i*.618034)%1,x=a*W,k=.6+((i*37)%10)/10,y=H-((cam*H*2.2*k+i*211)%(H*1.4)),l=H*.12*k*sp*2;if(Math.abs(x-W/2)<P.w*.7)continue;F.globalAlpha=sp*.8;F.lineWidth=2+k*1.6;F.beginPath();F.moveTo(x,y);F.lineTo(x,y+l);F.stroke()}}
 for(let i=DUST.length-1;i>=0;i--){const d=DUST[i];d.l-=dt*1.05;if(d.l<=0){DUST.splice(i,1);continue}d.vx*=.965;d.vy=d.vy*.965+H*.55*dt;d.x+=d.vx*dt;d.y+=d.vy*dt;F.globalAlpha=cl(d.l*1.6);F.fillStyle=d.c;F.save();F.translate(d.x,d.y);F.rotate(d.r+d.l*5);F.beginPath();F.roundRect?F.roundRect(-d.s/2,-d.s/2,d.s,d.s,d.s*.3):F.rect(-d.s/2,-d.s/2,d.s,d.s);F.fill();F.restore()}
 F.globalAlpha=B.globalAlpha=1;last=f}}}
