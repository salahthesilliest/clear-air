import * as G from './gear.js';
const T=G.T,W=520,H=900;
const L=[['boxScreen',{}],['softBox',{}],['crystal',{}],['stick',{}],['clearBox',{}],['podKit',{c:0x8fa0b8}],['softBox',{c:[[0,'#1c8b6b'],[.5,'#48d18a'],[1,'#d9ff9a']],name:['GREEN','APPLE'],tip:0xe9ffe4}],['mod',{}],['crystal',{c:[[0,'#ff3d6e'],[.5,'#ff8a5c'],[1,'#ffd36b']],name:'PEACH'}],['clearBox',{j:'#4a6bff',k:'#c9f2ff',name:'BLUEBERRY'}],['slim',{}],['podKit',{c:0xc0405a,j:0xff5f7a,a:'#ffb3c4',b:'#ff5f7a'}]];
const c=document.createElement('canvas');document.body.append(c);const R=new T.WebGLRenderer({canvas:c,antialias:true,alpha:true,preserveDrawingBuffer:true});R.setSize(W,H,false);R.toneMapping=T.ACESFilmicToneMapping;R.toneMappingExposure=1.12;R.setClearColor(0,0);
const env=G.studio(R,{wide:.7,amb:.35,key:8,rim:12,top:8});
window.N=L.length;window.draw=async(i,ry,rx)=>{const s=new T.Scene();s.environment=env;s.environmentIntensity=1.15;const v=G[L[i][0]](L[i][1]),h=new T.Group();h.add(v);h.rotation.set(rx,ry,0);s.add(h);h.updateMatrixWorld(true);const b=new T.Box3().setFromObject(h),z=b.getSize(new T.Vector3()),m=b.getCenter(new T.Vector3());h.position.sub(m);const cam=new T.PerspectiveCamera(20,W/H,.1,200);cam.position.z=Math.max(z.y/2/Math.tan(10*Math.PI/180),z.x/2/Math.tan(10*Math.PI/180)/(W/H))*1.12+z.z/2;R.render(s,cam);return[z.x,z.y]};
document.fonts.ready.then(()=>window.OK=1);
