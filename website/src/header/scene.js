const W=3840,H=1646,D=14,cv=document.getElementById('c'),X=cv.getContext('2d',{alpha:false});cv.width=W;cv.height=H;
const cl=(a,b,x)=>Math.min(b,Math.max(a,x)),lp=(a,b,u)=>a+(b-a)*u,ss=u=>{u=cl(0,1,u);return u*u*u*(u*(6*u-15)+10)},st=(a,b,t)=>ss((t-a)/(b-a)),mod=(a,b)=>((a%b)+b)%b,TAU=Math.PI*2;
const rnd=s=>()=>((s=Math.imul(s^s>>>15,2246822519)+0x9E3779B9|0,(s^s>>>13)>>>0)/4294967296);
const hx=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)),mx=(a,b,u)=>{const p=typeof a==='string'?hx(a):a,q=typeof b==='string'?hx(b):b;return p.map((v,i)=>v+(q[i]-v)*u)},rgb=(c,a=1)=>{c=typeof c==='string'?hx(c):c;return`rgba(${c.map(Math.round).join()},${a})`};
// keys: [time, value or list]; smooth between, looped
const K=(...k)=>t=>{t=mod(t,D);let a=k[k.length-1],b=k[0],ta=a[0]-D,tb=b[0];for(let i=0;i<k.length;i++){if(k[i][0]<=t){a=k[i];ta=a[0];b=k[(i+1)%k.length];tb=i+1<k.length?b[0]:b[0]+D}}const u=ss((t-ta)/Math.max(1e-6,tb-ta));return Array.isArray(a[1])?a[1].map((v,i)=>lp(v,b[1][i],u)):lp(a[1],b[1],u)};
// ---------- the story ----------
const storm=t=>1-st(3.95,5.05,t)+st(12.1,13.5,t),dusk=t=>st(10.2,12.0,t)*(1-st(12.5,13.6,t)),grey=t=>1-st(4.15,5.0,t)+st(12.9,13.9,t);
const breath=K([0,0],[2.15,0],[3.65,1],[3.85,1.03],[4.85,-.6],[5.25,0]);
const hop=t=>{const j=(a,b,h)=>t>a&&t<b?h*4*((t-a)/(b-a))*(1-(t-a)/(b-a)):0;return j(5.42,6.02,25)+j(6.06,6.4,7)};
const sqT=K([0,0],[5.22,0],[5.36,-.17],[5.46,.13],[5.7,0],[5.98,.03],[6.04,-.15],[6.1,.03],[6.36,.02],[6.42,-.07],[6.5,0],[7.02,0],[7.1,-.07],[7.2,0],[12.4,0]);
const lean=K([0,0],[.5,-.03],[2,0],[5.2,0],[6.6,0],[7.3,0],[7.65,-.05],[8.05,.05],[8.45,-.02],[8.8,.035],[9.8,.035],[10.2,-.03],[10.9,.02],[11.6,-.02],[12.35,0],[12.7,-.1],[13.2,-.02]);
const lid=K([0,.86],[1.12,.86],[1.2,.02],[1.3,.9],[2.2,.86],[2.5,0],[4.95,0],[5.12,1.1],[5.4,1],[5.5,0],[6.3,0],[6.42,1.05],[7,1.1],[12.7,1.15],[13.0,1.18],[13.12,.03],[13.24,1],[13.7,.86]);
const lidUp=K([0,-1],[5,-1],[5.2,1],[6.4,1],[7,-1]);
const gaze=K([0,[0,0]],[.35,[0,0]],[.6,[1,-3]],[1.1,[1,-3]],[1.35,[0,0]],[6.35,[0,0]],[6.55,[0,-3.4]],[6.85,[0,-3.4]],[7.05,[0,0]],[12.6,[0,0]],[12.85,[-3.4,-1.5]],[13.1,[-3.4,-1.5]],[13.45,[0,0]]);
const face=K([0,[0,0]],[.6,[1.5,-2]],[1.1,[1.5,-2]],[1.5,[0,0]],[3.6,[0,-2.4]],[4.7,[0,1.2]],[5.3,[0,0]],[6.6,[0,-2]],[7.1,[0,.8]],[7.6,[-2.6,0]],[8.1,[2.8,-.4]],[8.7,[2.4,1]],[9.8,[2.4,1]],[10.2,[-2,-.6]],[10.9,[2.6,-1.4]],[11.8,[2.2,-1.4]],[12.4,[0,0]],[12.75,[-3,0]],[13.2,[-1,0]],[13.7,[0,0]]);
const brow=K([0,1],[2.2,1],[2.9,0],[13.05,0],[13.6,1]);
// mouth: half width, top, bottom, roundness, drop
const mouth=K([0,[5.6,-3.6,-3.6,.45,3]],[2.2,[5.6,-3.6,-3.6,.45,3]],[2.6,[2.6,-2.6,2.6,1,1]],[3.7,[3,-3,3,1,0]],[3.95,[4.1,-5.4,5.4,1,1]],[4.7,[3.6,-4.4,4.4,1,1]],[5.05,[4,1,3.6,.7,0]],[5.4,[8.3,.6,14.5,1,-1.6]],[6.35,[8.3,.6,13,1,-1.6]],[6.6,[5.4,.3,6.6,.9,0]],[7.0,[5.4,.3,6.6,.9,0]],[7.35,[7.4,5.4,5.4,.5,1.8]],[8.35,[7.4,5.4,5.4,.5,1.8]],[8.65,[2,-1.6,1.6,1,1.6]],[9.75,[2,-1.6,1.6,1,1.6]],[10.0,[7.8,.6,12.5,1,1.2]],[10.6,[7.8,.6,12.5,1,1.2]],[11,[7,5,5,.5,1.8]],[12.45,[7,5,5,.5,1.8]],[12.7,[3.5,-4.8,4.8,1,1]],[13.1,[3.5,-4.8,4.8,1,1]],[13.6,[5.6,-3.6,-3.6,.45,3]]);
const blush=K([0,0],[4.4,0],[5.3,.62],[9.6,.62],[10.1,.95],[11,.7],[12.9,.6],[13.6,0]);
// arms: control x,y, end x,y (left; mirrored for the right)
const AR=[10,74,9.5,82],AU=[9,61,7.500,49],AS=[6,68,1,71],AO=[5,66,-2,60];
const armL=K([0,AR],[2.2,AR],[3.7,AS],[4.3,AO],[5.0,AS],[5.36,AR],[5.55,AU],[6.3,AU],[6.75,AR],[7.5,[8,75,12,83]],[10,[8,75,12,83]],[10.3,AS],[10.9,AR],[12.4,AR],[12.75,AU],[13.1,AU],[13.6,AR]);
const armR=K([0,AR],[2.2,AR],[3.7,AS],[4.3,AO],[5.0,AS],[5.36,AR],[5.55,AU],[6.3,AU],[6.75,AR],[12.4,AR],[12.75,AS],[13.2,AR]);
const cup=K([0,[133,170,.2]],[7.55,[133,170,.2]],[8.05,[131,56,.08]],[8.3,[131,57,.06]],[8.75,[103,81,.1]],[9.75,[103,81,.1]],[10.1,[131,54,.1]],[10.55,[131,56,.06]],[11.1,[135,170,.25]]);
const grip=t=>st(7.86,8.03,t)*(1-st(10.6,10.78,t)),sipU=t=>st(8.42,8.72,t)*(1-st(9.75,9.98,t)),level=t=>t>13?1:1-.36*st(8.85,9.75,t);
const cam=K([0,1.04],[3.7,1.09],[5.0,1.0],[9,1.03],[12.4,1.03],[13.4,1.02]);
const sunY=K([0,1750],[4.2,1750],[5.5,520],[5.9,560],[9.8,585],[12.6,1040],[13.4,1750]);
// ---------- springs, settled over one loop so the end meets the start ----------
const N=D*240,SP={};const spring=(name,target,k,c)=>{const a=new Float32Array(N+1);let x=target(0),v=0;for(let r=0;r<3;r++)for(let i=0;i<=N;i++){const t=i/240;v+=((target(t)-x)*k-v*c)/240;x+=v/240;if(r===2)a[i]=x}SP[name]=t=>{const f=mod(t,D)*240,i=Math.floor(f);return lp(a[i],a[Math.min(N,i+1)],f-i)}};
const dv=(f,t)=>(f(t+.01)-f(t-.01))/.02;
const gust=t=>st(12.15,12.5,t)*(1-st(13.0,13.7,t));
const idle=t=>Math.sin(TAU*5*t/D);
spring('curl',t=>cl(-1.1,1.1,-dv(lean,t)*.5+dv(hop,t)*.0032-gust(t)*(.7+.16*Math.sin(TAU*46*t/D))+(breath(t)>0?breath(t)*.22:breath(t)*.5)),190,9);
spring('sq',sqT,420,17);spring('lean',lean,170,15);
spring('floor',t=>{const h=(a)=>t>a&&t<a+.09?1:0;return h(6.0)*9+h(6.4)*4+Math.max(0,-sqT(t))*1.2},150,8);
spring('fx',t=>face(t)[0],150,16);spring('fy',t=>face(t)[1],150,16);
spring('cx',t=>cup(t)[0],210,17);spring('cy',t=>cup(t)[1],210,17);spring('cr',t=>cup(t)[2]-dv(t=>cup(t)[0],t)*.0016,160,11);
spring('shy',t=>t<6.45||t>13.6?-190:t<6.98?-190+190*((t-6.45)/.53)**2:0,900,26);
spring('push',t=>st(4.0,4.75,t)*(1-st(12.0,13.3,t)),46,9);
// ---------- sky pieces ----------
const PAL={storm:['#6F7DA0','#4B587C'],stormFar:['#58658A','#465273'],day:['#FFFFFF','#CFE6F9'],dayFar:['#D9EEFD','#BCDDF7'],dusk:['#FFE3D3','#F3A9A0'],duskFar:['#F8B3A6','#DE8B9C']};
const shape=(w,h,seed,n)=>{const r=rnd(seed),a=[];for(let i=0;i<n;i++){const u=(i+.5)/n,e=Math.sin(Math.PI*u)**.7,R=h*(.24+.26*e)*(0.82+.36*r());a.push([lp(R*.7,w-R*.7,u),h-R*.75-e*h*.34*(.7+.5*r()),R])}return a};
const sprite=(w,h,seed,n,pal,flat,blur=0)=>{const pad=Math.round(h*.45)+blur*3,c=new OffscreenCanvas(w+pad*2,h+pad*2),g=c.getContext('2d'),C=shape(w,h,seed,n);if(blur)g.filter=`blur(${blur}px)`;g.translate(pad,pad);const P=new Path2D();C.forEach(([x,y,r])=>{P.moveTo(x+r,y);P.arc(x,y,r,0,TAU)});P.addPath((()=>{const q=new Path2D();const b=h-h*.2;q.roundRect(h*.18,b-h*.22,w-h*.36,flat?h:h*.42-2,flat?0:h*.2);return q})());
 g.fillStyle=pal[1];g.fill(P);const c2=new OffscreenCanvas(c.width,c.height),q=c2.getContext('2d');q.translate(pad,pad);q.fillStyle=pal[0];C.forEach(([x,y,r])=>{q.beginPath();q.arc(x-r*.06,y-r*.2,r*.93,0,TAU);q.fill()});q.globalCompositeOperation='destination-in';q.fillStyle='#000';q.fill(P);g.drawImage(c2,-pad,-pad);return{c,pad,w,h}};
const tri=(w,h,s,n,far,flat,blur)=>['storm','day','dusk'].map(k=>sprite(w,h,s,n,PAL[k+(far?'Far':'')],flat,blur));
const put=(S,x,y,u,sc=1,sy=1)=>{ // u = [storm, dusk]
 const dr=(s,a)=>{if(a<=.003)return;X.globalAlpha=a;X.drawImage(s.c,x-s.pad*sc,y-s.pad*sc*sy,s.c.width*sc,s.c.height*sc*sy)};const A=X.globalAlpha;dr(S[1],A);dr(S[2],A*u[1]);dr(S[0],A*u[0]);X.globalAlpha=A};
const sky=[[700,230,5,6,860,170,1],[520,180,14,5,3010,730,-1],[620,210,41,5,2230,110,1],[420,150,52,4,250,800,-1],[700,240,61,6,-60,430,1],[640,230,66,6,3330,190,-1]].map(a=>({s:tri(a[0],a[1],a[2],a[3],0,0),x:a[4],y:a[5],d:a[6]}));
const bumps=(w,seed,r0,r1)=>{const r=rnd(seed),a=[];let x=-r1*.4;while(x<w+r1){const q=lp(r0,r1,r());a.push([x+q*.72,r1+(r()-.3)*r0*.28,q]);x+=q*1.18}return a};
// ground: light on top of each bump, soft shade lower down, so every row stands out from the one behind
const ground=(seed,r0,r1,h,pals)=>pals.map(([a,b,d])=>{const w=4500,c=new OffscreenCanvas(w,h+120),g=c.getContext('2d'),C=bumps(w,seed,r0,r1),P=new Path2D();g.translate(0,120);C.forEach(([x,y,q])=>{P.moveTo(x+q,y);P.arc(x,y,q,0,TAU)});P.rect(0,r1*1.02,w,h);g.fillStyle=a;g.fill(P);g.save();g.clip(P);C.forEach(([x,y,q],i)=>{const G=g.createLinearGradient(0,y-q*.4,0,y+q*1.1);G.addColorStop(0,b);G.addColorStop(1,d);g.fillStyle=G;g.beginPath();g.arc(x+q*.1,y+q*.34,q*.98,0,TAU);g.fill()});const G=g.createLinearGradient(0,r1*.9,0,h);G.addColorStop(0,rgb(d,0));G.addColorStop(.35,rgb(d,.75));G.addColorStop(1,d);g.fillStyle=G;g.fillRect(0,0,w,h);g.restore();return{c,pad:120}});
const ceil=(seed,r0,r1,h,a,b,left)=>{const w=2500,c=new OffscreenCanvas(w,h+r1),g=c.getContext('2d'),C=bumps(w-r1*1.3,seed,r0,r1).map(([x,y,q],i,A)=>[left?x:w-x,h-r1*.2-(x/w)**6*(h+r1)*1.25+(y-r1),q]),P=new Path2D();C.forEach(([x,y,q])=>{P.moveTo(x+q,y);P.arc(x,y,q,0,TAU);P.rect(x-q*.75,-10,q*1.5,y+10)});g.fillStyle=b;g.fill(P);g.save();g.clip(P);g.fillStyle=a;C.forEach(([x,y,q])=>{g.beginPath();g.arc(x-q*.08,y-q*.24,q*.95,0,TAU);g.fill()});const G=g.createLinearGradient(0,0,0,h);G.addColorStop(0,b);G.addColorStop(1,rgb(b,0));g.fillStyle=G;g.fillRect(0,0,w,h);g.restore();return{c,left}};
const roof=[[ceil(301,150,250,330,'#3D4970','#2B355A',1),0],[ceil(307,150,250,330,'#3D4970','#2B355A',0),0],[ceil(313,120,210,150,'#5A6790','#3F4B73',1),1],[ceil(331,120,210,150,'#5A6790','#3F4B73',0),1]];
const gr0=ground(401,170,250,760,[['#7C8AAF','#6B799F','#56638A'],['#E8F5FF','#C9E5FA','#A6D2F4'],['#FFC9B8','#F7A8A4','#E58898']]);
const gr1=ground(419,210,320,800,[['#98A5C6','#8391B4','#66749A'],['#FFFFFF','#EAF5FE','#BFDFF7'],['#FFE9DB','#FFD0BE','#F3A39F']]);
const gr2=ground(433,170,290,600,[['#B0BBD7','#96A3C4','#7886AB'],['#FFFFFF','#F6FBFF','#D8ECFB'],['#FFF4EA','#FFDFD0','#FAB9AE']]);
const R=rnd(5),drops=[...Array(330)].map(()=>{const z=R();return{x:R()*(W+700)-100,ph:R(),n:Math.round(lp(13,24,z)),z}}),stars=[...Array(70)].map(()=>[R()*W,R()*800,2.500+R()*4.500,R(),1+Math.floor(R()*4)]),spk=[...Array(16)].map((_,i)=>[R(),R(),R(),R()]);
const wind=[...Array(18)].map((_,i)=>({s:i%2?1:-1,a:lp(-.62,.42,R()),d:R()*.42,l:.7+R()*.6}));
const BODY=new Path2D('M27 91C18.500 91 13 85.500 13 77.500C13 68 20 61 29 60.500C28.500 38.500 42 23 61.500 23C78.500 23 91 33.500 94 49.500C105 49.500 113 58.500 113 69.500C113 83 107.500 91 98 91Z');
const SH=[...new DOMParser().parseFromString('<svg xmlns="http://www.w3.org/2000/svg">'+SHADES+'</svg>','image/svg+xml').querySelectorAll('path')].map(p=>({p:new Path2D(p.getAttribute('d')),f:p.getAttribute('fill'),s:p.getAttribute('stroke'),w:+p.getAttribute('stroke-width')||0,o:+p.getAttribute('opacity')||1}));
const line=(d,c,w)=>{X.lineWidth=w;X.strokeStyle=c;X.stroke(d)};
// ---------- Nimbo ----------
const CX=2350,BASE=1185,S=6.95;
function drawCup(t){const x=SP.cx(t),y=SP.cy(t),r=SP.cr(t);if(y>158)return;const ol=rgb(mx('#8FBADC','#D98B8B',dusk(t)));const s=sipU(t),k=.9;
 // bendy straw: from the lid to its resting tip, or to the mouth
 const co=Math.cos(r),si=Math.sin(r),L=(a,b)=>[x+(a*co-b*si)*k,y+(a*si+b*co)*k],b0=L(2,-18),tip=L(8.500,-47),mid=L(5,-33),m=[62.500+SP.fx(t)*1.5+2.4,66.300+SP.fy(t)],e=[lp(tip[0],m[0],s),lp(tip[1],m[1],s)],c=[lp(mid[0],b0[0]-4,s),lp(mid[1],b0[1]-13,s)];
 const p=new Path2D();p.moveTo(...b0);p.quadraticCurveTo(...c,...e);X.lineCap='round';line(p,ol,7.6);line(p,'#fff',5);X.setLineDash([3.2,3.2]);X.lineCap='butt';line(p,'#6FAE43',5);X.setLineDash([]);X.lineCap='round';
 X.save();X.translate(x,y);X.rotate(r);X.scale(k,k);
 const G=new Path2D('M-14.700-18h29.400l-3.300 38q-.4 4-4.400 4h-14q-4 0-4.400-4z'),dome=new Path2D('M-15.500-21a15.500 14 0 0 1 31 0z');X.lineJoin='round';line(dome,ol,3);line(G,ol,3);X.fillStyle='#DDF1FA';X.fill(dome);line(new Path2D('M-11-24.500a11 8.500 0 0 1 7-6.500'),'#fff',2.2);
 X.fillStyle='#FFFDF4';X.fill(G);X.save();X.clip(G);line(G,'#8DB48A',0);const l=level(t),top=lp(20,-12,l),w=Math.sin(t*7)*SP.cr(t)*4;
 const wv=(y0,a,c)=>{X.fillStyle=c;X.beginPath();X.moveTo(-20,y0+w);for(let i=-20;i<=20;i+=2)X.lineTo(i,y0-w*(i/20)*-1+Math.sin(i*.35+t*TAU*4/D)*a);X.lineTo(20,30);X.lineTo(-20,30);X.fill()};wv(top,.6,'#6FAE43');wv(lp(21,7,l),1.8,'#B5D88C');wv(lp(23,14,l),1.5,'#F3F8DF');
 X.fillStyle='rgba(255,255,255,.62)';[[-6.500,2.500,-.24],[5,1.500,.3]].forEach(([a,b,q])=>{X.save();X.translate(a,top+b+3);X.rotate(q+w*.05);X.beginPath();X.roundRect(-4,-4,8,8,2);X.fill();X.restore()});X.restore();
 X.beginPath();X.roundRect(-17,-22.500,34,5.800,2.900);X.lineWidth=2.6;X.strokeStyle=ol;X.stroke();X.fillStyle='#fff';X.fill();line(new Path2D('M-15.700-17.200h31.400'),'#CFE2EC',1.2);line(new Path2D('M-11.300-11l2.300 27'),'rgba(255,255,255,.75)',2.4);X.restore()}
function shades(t){const y=SP.shy(t),b=st(12.52,13.15,t);if(y<-150||b>=1)return;X.save();const u=b;X.translate(62.5+SP.fx(t)*1.5-u*330,49.8+SP.fy(t)+y-Math.sin(u*Math.PI*.62)*118*(u>0));X.rotate((t<7?Math.sin(t*9)*.1:0)-u*5.2);X.translate(-62.5,-52);SH.forEach(q=>{X.globalAlpha=q.o;if(q.f&&q.f!=='none'){X.fillStyle=q.f;X.fill(q.p)}if(q.s){X.lineCap='round';line(q.p,q.s,q.w)}});X.globalAlpha=1;X.restore()}
function nimbo(t){const g=grey(t),B=breath(t),q=SP.sq(t),h=hop(t),du=dusk(t),so=storm(t);
 const A=rgb(mx(mx('#FFFFFF','#FFF1E8',du),'#AFBDCB',g)),SB=rgb(mx(mx('#D8EAF8','#F9BFAE',du),'#8093A6',g)),RR=rgb(mx(mx('#8FBADC','#D98B8B',du),'#5B7186',g)),FF=rgb(mx(mx('#7FACCF','#C97A80',du),'#566B80',g)),KK=rgb('#1F3B4D');
 const shiv=Math.sin(TAU*126*t/D)*.32*(1-st(1.9,2.3,t))*st(.15,.4,t),fly=h;
 X.save();X.translate(CX,BASE+SP.floor(t)*3.2);X.scale(S,S);
 // shadow on the cloud
 X.fillStyle=rgb(mx(mx('#6FA9DA','#C46A7A',du),'#202A45',so),.34*(1-fly/40));X.beginPath();X.ellipse(0,3.5,38*(1-fly/90)*(1+B*.08),3.6,0,0,TAU);X.fill();
 X.translate(shiv,-fly);X.rotate(SP.lean(t));
 const sy=1+.13*B+q+idle(t)*.013*(1-Math.abs(B)),sx=1+.1*B-q*.7-idle(t)*.008*(1-Math.abs(B));
 // legs: the feet stay flat, the legs stretch in the air
 const air=cl(0,1,fly/14),fd=air*4;X.lineCap='round';[-14,13.5].forEach((x,i)=>{const p=new Path2D();p.moveTo(x*sx,-12*sy);p.lineTo(x*sx,-1.5+fd);X.lineCap='butt';line(p,FF,7.5);X.lineCap='round';const f=new Path2D(),d=i?1:-1;X.save();X.translate(x*sx+(i?2.2:-2.2),-.6+fd);X.rotate(air*.4*d);f.moveTo(-3.8,0);f.lineTo(3.8,0);line(f,FF,8);X.restore()});
 X.scale(sx,sy);X.translate(-62,-99.5);
 // curl on top, swings behind the body
 const c=SP.curl(t),sad=g;X.save();X.translate(60,27);X.rotate(c*.75-sad*.1);X.scale(1,1+B*.1);const cu=lp(1,0,sad),cp=new Path2D();const P=(a,b)=>[lp(b[0],a[0],cu),lp(b[1],a[1],cu)];cp.moveTo(0,1);cp.bezierCurveTo(...P([-5,-12],[-4,-7]),...P([2,-20],[-9,-11]),...P([10,-17.5],[-13,-6]));cp.bezierCurveTo(...P([17,-15],[-13.5,-5]),...P([16,-7.5],[-13,-4]),...P([10,-7],[-12,-3]));X.lineCap='round';X.lineJoin='round';line(cp,RR,9.6);line(cp,A,5.4);X.restore();
 // arms
 const gr=grip(t),aL=armL(t),aR=armR(t),wob=Math.sin(TAU*56*t/D)*2.2*(st(5.55,5.7,t)*(1-st(6.2,6.5,t))+gust(t)*.5);
 const arm=(x0,y0,a,m,w)=>{const f=v=>m?125-v:v,p=new Path2D();p.moveTo(f(x0),y0);p.quadraticCurveTo(f(a[0]),a[1],f(a[2])+w,a[3]);line(p,RR,11.6);line(p,A,7.4)};
 arm(18,69.5,aL,0,wob);const cxy=[125-(SP.cx(t)+lp(-9,5,sipU(t))),SP.cy(t)+8],aH=[lp(aR[0],125-(lp(118,122,sipU(t))),gr),lp(aR[1],lp(74,88,sipU(t)),gr),lp(aR[2],cxy[0],gr),lp(aR[3],cxy[1],gr)];if(gr<.02)arm(18,69.5,aH,1,-wob);
 X.lineJoin='round';line(BODY,RR,4.8);X.fillStyle=A;X.fill(BODY);X.save();X.clip(BODY);
 // soft light, then the shade under the belly
 let G=X.createRadialGradient(44,38,4,58,56,62);G.addColorStop(0,rgb(mx('#FFFFFF','#C6D2DE',g),1));G.addColorStop(.55,rgb(mx('#FFFFFF','#B4C1CF',g),.0));X.fillStyle=G;X.fillRect(0,10,126,90);
 X.fillStyle=SB;X.beginPath();X.moveTo(4,79.5);X.bezierCurveTo(30,88.500,50,85.500,66,81);X.bezierCurveTo(84,76,102,79,118,72.5);X.lineTo(118,98);X.lineTo(4,98);X.fill();
 // sun on the edge
 const su=cl(0,1,(1500-sunY(t))/700)*(1-so);if(su>0){X.globalAlpha=su*.9;const rim=new Path2D('M78 24.500C89 31 94.500 40 95.500 50.500C106 50.500 113.500 59 113.500 70C113.500 78 111 84 107 88');line(rim,rgb(mx('#FFF3B8','#FFB36B',du)),4.6);X.globalAlpha=1}
 X.restore();
 // face
 X.save();X.translate(SP.fx(t)*1.5,SP.fy(t));const fx=SP.fx(t),bl=blush(t);if(bl>0){X.fillStyle=`rgba(255,130,118,${bl})`;[38,87].forEach((x,i)=>{X.beginPath();X.ellipse(x+(i?-1:1)*0,62.5,5.6*(1+(i?-fx:fx)*.03),3.5,0,0,TAU);X.fill()})}
 const L=lid(t),up=lidUp(t),gz=gaze(t),bw=brow(t);[49,76].forEach((x,i)=>{const px=1+(i?fx:-fx)*.02;if(L<.2){const k=1-L/.2,p=new Path2D(),y=52+(up>0?2.5:-.5);p.moveTo(x-5.7,y);p.quadraticCurveTo(x,y-up*8.6*k,x+5.7,y);line(p,KK,3.5)}else{const lq=Math.min(1,L);X.save();X.translate(x+gz[0]*.9,52.5+gz[1]*.75);X.scale(px,1);X.fillStyle=KK;X.beginPath();X.ellipse(0,0,5.1,7*L,0,0,TAU);X.fill();X.save();X.clip();X.fillStyle='#fff';X.beginPath();X.arc(1.8+gz[0]*.35,-2.6*L+gz[1]*.4,2.1,0,TAU);X.fill();X.fillStyle='rgba(255,255,255,.55)';X.beginPath();X.arc(-1.7,3*L,1.05,0,TAU);X.fill();X.restore();X.restore()}
  if(bw>.02){X.globalAlpha=Math.min(1,bw*1.6);const d=i?-1:1,p=new Path2D(),yy=43+gz[1]*.5-(1-bw)*3;p.moveTo(x-d*6,yy-2.6*bw);p.lineTo(x+d*5,yy+2.4*bw);line(p,KK,3.3);X.globalAlpha=1}});
 const m=mouth(t),mp=new Path2D(),my=62.8+m[4],hw=m[0]*m[3];mp.moveTo(62.5-m[0],my);mp.bezierCurveTo(62.5-hw,my+m[1],62.5+hw,my+m[1],62.5+m[0],my);mp.bezierCurveTo(62.5+hw,my+m[2],62.5-hw,my+m[2],62.5-m[0],my);const op=m[2]-m[1];X.fillStyle=KK;if(op>.6)X.fill(mp);line(mp,KK,op>5?2.2:3.3);if(op>8&&m[0]>5){X.save();X.clip(mp);X.fillStyle='#FF8A7A';X.beginPath();X.ellipse(62.5,my+m[2]*.75+.6,5.4,3.8,0,0,TAU);X.fill();X.restore()}
 X.restore();shades(t);
 if(gr>=.02||SP.cy(t)<158){drawCup(t);if(gr>=.02)arm(18,69.5,aH,1,0)}
 X.restore()}
// ---------- the name: droopy in the rain, pops up when the sky clears ----------
const FS=212,BY=812;let LT=null;
const tilt=[-.09,.13,-.07,.1,-.13],drop=[16,34,8,30,20];
[0,1,2,3,4].forEach(i=>{spring('n'+i,t=>st(4.3+i*.09,4.5+i*.09,t)*(1-st(13.0+i*.05,13.7+i*.05,t)),230,9);spring('j'+i,t=>(t>5.98+(4-i)*.05&&t<6.06+(4-i)*.05?-150:0)+gust(t)*Math.sin(TAU*(28+i)*t/D+i)*5,260,11)});
function word(t,so,du){X.font=`800 ${FS}px U`;X.textAlign='center';X.textBaseline='alphabetic';X.lineJoin='round';
 if(!LT){const m=[...'Nimbo'].map((c,i)=>X.measureText('Nimbo'.slice(0,i+1)).width-FS*.004*i),w=[...'Nimbo'].map(c=>X.measureText(c).width);LT=[...'Nimbo'].map((c,i)=>({c,x:m[i]-w[i]/2}));LT.w=m[4]}
 const x0=1888-LT.w,g=grey(t),A=rgb(mx(mx('#FFFFFF','#FFF4EA',du),'#A9B6CC',g)),B=rgb(mx(mx('#1660BE','#6E2F86',du),'#1D2645',so));
 for(let p=0;p<2;p++)LT.forEach((l,i)=>{const u=SP['n'+i](t),y=BY+(1-u)*drop[i]+SP['j'+i](t)+Math.sin(TAU*3*t/D-i*.7)*7*cl(0,1,u);X.save();X.translate(x0+l.x,y-FS*.36);X.rotate((1-u)*tilt[i]+gust(t)*-.07);X.scale(1+(1-u)*.02,1+cl(-.2,.2,u-1)*.5);if(!p){for(let k=13;k>=1;k-=2){X.fillStyle=B;X.fillText(l.c,0,FS*.36+k)}X.lineWidth=9;X.strokeStyle=B;X.strokeText(l.c,0,FS*.36+9)}else{X.fillStyle=A;X.fillText(l.c,0,FS*.36)}X.restore()})}
// ---------- one picture ----------
const headY=x=>{const u=(x-CX)/S;return Math.abs(u)<33?BASE-S*(99.5-23)+S*(33-Math.sqrt(Math.max(0,1089-u*u))):null};
function draw(t){t=mod(t,D);const so=cl(0,1,storm(t)),du=dusk(t),u=[so,du],p=SP.push(t),z=cam(t);X.setTransform(1,0,0,1,0,0);
 const c=(a,b,d)=>rgb(mx(mx(a,b,du),d,so)),G=X.createLinearGradient(0,0,0,H);G.addColorStop(0,c('#1B7FE6','#5B43B8','#1A2240'));G.addColorStop(.45,c('#58B0F7','#EE7391','#374366'));G.addColorStop(.82,c('#C9E9FF','#FFC593','#66749A'));X.fillStyle=G;X.fillRect(0,0,W,H);
 X.translate(W/2,H*.6);X.scale(z,z);X.translate(-W/2,-H*.6);
 // stars at dusk
 if(du>.35)stars.forEach(([x,y,r,q,n])=>{X.globalAlpha=(du-.35)*1.4*(1-y/900)*(.55+.45*Math.sin(TAU*(n*3*t/D+q)))*(1-so);if(X.globalAlpha>0){X.fillStyle='#FFF6DC';X.beginPath();X.arc(x,y,r,0,TAU);X.fill()}});X.globalAlpha=1;
 // sun
 const sy=sunY(t);if(sy<1700){const sx=CX+485,vis=1-so*.7,sc=mx('#FFE27A','#FFB45E',du);X.globalAlpha=vis;const Q=X.createRadialGradient(sx,sy,150,sx,sy,1250);Q.addColorStop(0,rgb(mx('#FFF2B0','#FFC27A',du),.78));Q.addColorStop(.35,rgb(mx('#FFF2B0','#FF9C7A',du),.26));Q.addColorStop(1,rgb(mx('#FFF2B0','#FF9C7A',du),0));X.fillStyle=Q;X.fillRect(0,-100,W,H+200);
  X.save();X.translate(sx,sy);X.rotate(TAU*t/D/14*2);const ra=st(4.6,5.6,t)*(1-du*.6);for(let i=0;i<14;i++){X.rotate(TAU/14);const l=1500*(.8+.2*Math.sin(i*2.1+TAU*2*t/D)),g=X.createLinearGradient(0,0,l,0);g.addColorStop(.12,`rgba(255,248,210,${.2*ra})`);g.addColorStop(1,'rgba(255,248,210,0)');X.fillStyle=g;X.beginPath();X.moveTo(180,-22);X.lineTo(l,-l*.095);X.lineTo(l,l*.095);X.lineTo(180,22);X.fill()}X.restore();
  X.fillStyle=rgb(mx('#FFF0A8','#FFCB7C',du),.55);X.beginPath();X.arc(sx,sy,262+6*Math.sin(TAU*4*t/D),0,TAU);X.fill();X.fillStyle=rgb(sc);X.beginPath();X.arc(sx,sy,214,0,TAU);X.fill();X.globalAlpha=1}
 // far banks
 
 // fair weather clouds glide in as the storm leaves
 const inn=st(4.3,6.2,t)*(1-st(12.3,13.6,t));if(inn>0)sky.forEach((f,i)=>{X.globalAlpha=inn;put(f.s,f.x+f.d*(t-9)*17+(1-inn)*(f.x>1700?700:-700),f.y+Math.sin(TAU*2*t/D+i)*7,u);X.globalAlpha=1});
 // birds
 if(t>5.9&&t<11.6)[[0,0,1],[-150,64,.8],[-120,-74,.72]].forEach(([dx,dy,k],i)=>{const v=(t-5.9)/5.7,x=lp(420,3500,v)+dx,y=430+dy-Math.sin(v*3)*170,f=Math.sin(TAU*(t*2.6+i*.3))*.5+.25*Math.sin(t*2+i);X.save();X.translate(x,y);X.scale(k*1.5,k*1.5);const b=new Path2D();b.moveTo(-46,-30*f);b.quadraticCurveTo(-20,-24*f-14,0,0);b.quadraticCurveTo(20,-24*f-14,46,-30*f);X.lineCap='round';X.lineJoin='round';line(b,rgb(mx('#FFFFFF','#7A3F6E',du),.95),9);X.restore()});
 word(t,so,du);
 // the storm roof: blown apart, later rolls back
 const fl=t>.55&&t<1.35?Math.sin(Math.PI*(t-.55)/.8)**2*.5:0;
 roof.forEach(([f,k],i)=>{const o=p*(2900+k*500),b=Math.sin(TAU*2*t/D+i*1.7)*16;if(p>.985)return;X.drawImage(f.c,f.left?-330-o+b:W+330-2500+o+b,-70-p*120+Math.sin(TAU*3*t/D+i)*7)});
 if(fl){const q=X.createRadialGradient(900,150,20,900,150,900);q.addColorStop(0,`rgba(214,226,255,${fl})`);q.addColorStop(1,'rgba(214,226,255,0)');X.fillStyle=q;X.fillRect(0,-60,2200,1200)}
 const rain=so*(1-st(3.8,4.5,t))*(t<5?1:1)+(t>12?st(12.9,13.8,t):0)*1;const ra=cl(0,1,t<6?1-st(3.9,4.5,t):st(12.8,13.7,t)),slant=-.16;
 const rainPass=(front)=>{if(ra<=0)return;X.lineCap='round';drops.forEach((d,i)=>{if((d.z>.62)!==front)return;const f=mod(d.n*t/D+d.ph,1),y=lp(-160,H+60,f),x=d.x+slant*y,hy=front?headY(x):null;const len=lp(38,104,d.z);if(hy!==null&&hop(t)===0&&y>hy-10){const k=(y-hy+10)/190;if(k<1){X.strokeStyle=`rgba(214,228,250,${.75*ra*(1-k)})`;X.lineWidth=7;[-1,1].forEach(s=>{const a=k*62*s,b=-54*Math.sin(Math.PI*Math.min(1,k*1.05))*.9;X.beginPath();X.moveTo(x+a,hy+b);X.lineTo(x+a*1.12,hy+b-5);X.stroke()})}return}X.strokeStyle=`rgba(198,214,244,${lp(.28,.75,d.z)*ra})`;X.lineWidth=lp(3,7.5,d.z);X.beginPath();X.moveTo(x,y);X.lineTo(x-slant*len,y-len);X.stroke()})};
 rainPass(false);
 const fy=SP.floor(t);put(gr0,-210+Math.sin(TAU*t/D)*34,905+Math.sin(TAU*2*t/D)*8,u);put(gr1,-210+Math.sin(TAU*t/D+2)*16,1010+Math.sin(TAU*2*t/D+1.3)*5+fy*2.4,u);
 // wind while it breathes in, then the big breath out
 const wi=(k,out)=>wind.forEach((w,i)=>{const a=(k-w.d)/.55;if(a<=0||a>=1)return;const e=out?1-(1-a)**2.2:1-a**1.6,r0=lp(330,out?2100:1050,e),r1=r0+(out?330:180)*w.l*Math.sin(Math.PI*a),sg=w.s;X.strokeStyle=`rgba(255,255,255,${(out?.8:.42)*Math.sin(Math.PI*a)})`;X.lineWidth=out?13:8;X.lineCap='round';X.beginPath();for(let q=0;q<=14;q++){const r=lp(r0,r1,q/14),y=850+Math.sin(w.a)*r*.62+Math.sin(r*.006+i)*24;q?X.lineTo(CX+sg*r,y):X.moveTo(CX+sg*r,y)}X.stroke()});
 if(t>2.15&&t<3.75)wi((t-2.15)/1.6*1.05,false);
 if(t>3.92&&t<5.3){const k=(t-3.92)/1.38,r=lp(200,2500,1-(1-k)**2),q=X.createRadialGradient(CX,850,Math.max(1,r*.72),CX,850,r);q.addColorStop(0,'rgba(255,255,255,0)');q.addColorStop(.8,`rgba(255,253,235,${.42*(1-k)})`);q.addColorStop(1,'rgba(255,255,255,0)');X.fillStyle=q;X.fillRect(-200,-200,W+400,H+400);wi(k*1.05,true)}
 nimbo(t);
 // drops shaken off on the hop
 if(t>5.44&&t<6.5)for(let i=0;i<14;i++){const a=(t-5.44)*(.9+.25*spk[i%16][0]),s=i%2?1:-1,vx=s*(330+520*spk[i%16][1]),x=CX+s*250+vx*a,y=900-(760+420*spk[i%16][2])*a+1750*a*a;const o=1-st(.7,1,a);if(y<1230){X.fillStyle=`rgba(150,208,250,${.95*o})`;X.beginPath();X.arc(x,y,7+9*spk[i%16][3],0,TAU);X.fill()}}
 // twinkles when the shades land
 if(t>7.02&&t<7.75){const a=(t-7.02)/.73;[[-215,-395,1],[262,-440,.75],[300,-330,.5]].forEach(([x,y,k],i)=>{const q=cl(0,1,a*1.3-i*.14),s=Math.sin(Math.PI*q)*62*k;if(s<=0)return;X.save();X.translate(CX+x,BASE+y-70);X.rotate(q*.6);X.fillStyle='#fff';X.beginPath();for(let j=0;j<8;j++){const r=j%2?s*.2:s,an=j*Math.PI/4;X.lineTo(Math.cos(an)*r,Math.sin(an)*r)}X.fill();X.restore()})}
 rainPass(true);
 put(gr2,-210-Math.sin(TAU*t/D)*60,1322+Math.sin(TAU*2*t/D+2.1)*11+fy*1.5,u)}
window.shot=(t,w)=>{draw(t);if(!w)return cv.toDataURL('image/jpeg',.94).slice(23);const o=document.createElement('canvas');o.width=w;o.height=Math.round(w*H/W);const g=o.getContext('2d');g.imageSmoothingQuality='high';g.drawImage(cv,0,0,o.width,o.height);return o.toDataURL('image/jpeg',.92).slice(23)};
