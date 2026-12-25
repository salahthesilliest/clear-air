const M=require('matter-js'),fs=require('fs');const {Engine,Bodies,Body,Composite}=M;
const SW=[195,196,119,80,184,94,195,185,119,184,77,94].map(w=>w/430);
let seed=7;const R=()=>{seed=(seed*16807)%2147483647;return seed/2147483647};
function run(name,JW,JH,L,hv,sd,gy,lim,open,v0,CR){seed=sd;const N=72,T=120,steps=T*15.2|0,every=8,F=Math.floor(steps/every)+1;const E=Engine.create({positionIterations:14,velocityIterations:10});E.gravity.scale=.0016*(JH/400);
 const W=Composite,wt=40,walls=[];for(let l=0;l<L;l++){const f={category:1<<l,mask:1<<l},o={isStatic:true,friction:.6,restitution:.1,collisionFilter:f};walls.push(Bodies.rectangle(0,200,20000,400,o),Bodies.rectangle(-JW/2-100,-JH/2-300,200,JH+600,o),Bodies.rectangle(JW/2+100,-JH/2-300,200,JH+600,o));for(const d of[-1,1])for(let k=0;k<7;k++){const a=(k+.5)/7*Math.PI/2,R2=CR+60;walls.push(Bodies.rectangle(d*(JW/2-CR+Math.cos(a)*R2),-CR+Math.sin(a)*R2,120,CR*.42+44,{...o,angle:d>0?a:-a}))}}
 {const f={category:1<<L,mask:1<<L},o={isStatic:true,friction:.12,restitution:.2,collisionFilter:f},g={isStatic:true,friction:.7,restitution:.3,collisionFilter:f},top=-JH-hv*.16;walls.push(Bodies.rectangle(0,gy+200,20000,400,g),...(open<0?[]:[Bodies.rectangle(0,(top-open)/2,JW+30,-open-top,{...o,chamfer:{radius:8}})]),Bodies.rectangle(-lim-100,-2000,200,8000,o),Bodies.rectangle(lim+100,-2000,200,8000,o))}W.add(E.world,walls);
 const B=[],spawn=[];const span=T*9.6;
 for(let i=0;i<N;i++){const out=i===N-1?1:i===N-4?-1:0,l=out?L:i%L,s=i===0?0:out?(out>0?[3,8][lim<300?0:1]:lim<300?11:9):Math.floor(R()*12),h=hv*(.94+R()*.12),w=SW[s]*h*.92;const t=i===0?0:Math.round(T*.7+span*Math.pow(i/N,.8));spawn.push(t);
  const x=i===0?0:out?out*(open<0?78:JW/2-h*.42):(R()-.5)*(JW-h*.9),b=Bodies.rectangle(x,-JH-hv*(i===0?1.6:2.4+R()*.8),w,h*.97,{chamfer:{radius:w*.16},friction:.45,frictionAir:.008,restitution:.16,density:.001,angle:i===0?0:out?out*1.1:(R()-.5)*2.6,collisionFilter:{category:1<<l,mask:1<<l}});
  if(out)Body.setVelocity(b,{x:out*v0,y:1});if(i)Body.setAngularVelocity(b,out?out*.05:(R()-.5)*.16);b.s=s;b.l=l;b.hh=h;B.push(b)}
 const D=new Int16Array(N*F*3);let fr=0;
 for(let k=0;k<steps+1;k++){B.forEach((b,i)=>{if(spawn[i]===k)W.add(E.world,b)});if(k%every===0&&fr<F){B.forEach((b,i)=>{const q=(fr*N+i)*3;D[q]=Math.round(b.position.x*8);D[q+1]=Math.round(b.position.y*8);D[q+2]=Math.round(b.angle*1000)});fr++}Engine.update(E,1000/T)}
 const inside=B.filter(b=>Math.abs(b.position.x)<JW/2).length,top=Math.min(...B.map(b=>b.bounds.min.y)),mv=Math.max(...B.map(b=>b.speed));
 fs.writeFileSync(name+'.bin',Buffer.from(D.buffer));const meta={W:JW,H:JH,N,F,L:L+1,g:gy,R:CR,s:B.map(b=>b.s),l:B.map(b=>b.l),h:B.map(b=>Math.round(b.hh)),t:spawn.map(t=>Math.round(t/every))};fs.writeFileSync(name+'.json',JSON.stringify(meta));
 console.log(name,'F',F,'in',inside,'top',Math.round(top),'outs',B.filter(b=>Math.abs(b.position.x)>=JW/2).map(b=>[Math.round(b.position.x),Math.round(b.position.y),b.angle.toFixed(2)]),'speed',mv.toFixed(2),D.byteLength)}
run('jar-d',960,400,3,190,11,16,738,0,1.0,112);run('jar-m',300,360,4,120,5,52,186,-1,.35,66);
