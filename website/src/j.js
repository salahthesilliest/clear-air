let clN=0;
/*ART*/
const T=/*T*/,$=s=>document.querySelector(s),RM=matchMedia('(prefers-reduced-motion:reduce)').matches;
const put=(e,m,w,s,f)=>{e.innerHTML=cloud(m,w||+e.dataset.w,true,!!s,f||{skin:'classic',neck:'scarf'})};
document.querySelectorAll('[data-n]').forEach(e=>put(e,e.dataset.n,0,e.dataset.s));
addEventListener('scroll',()=>$('.top').classList.toggle('on',scrollY>30),{passive:true});$('.top').classList.toggle('on',scrollY>30);
$('#lg').onchange=e=>{try{localStorage.setItem('nl',e.target.value)}catch(x){}location.href=e.target.value};
const sit=$('#sit');if(sit){
 let ms=['cheer','wink','proud','wave'],mi=0;sit.onclick=()=>put(sit,ms[mi++%4]);
 const st=[...document.querySelectorAll('.steps li')],im=[...document.querySelectorAll('#hph img')];
 const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){const k=st.indexOf(e.target);st.forEach((x,i)=>x.classList.toggle('on',i===k));im.forEach((x,i)=>x.classList.toggle('on',i===k))}}),{rootMargin:'-49% 0px -50% 0px'});st.forEach(x=>io.observe(x));
 /* widgets */
 let pf=0,se=3,ss=0;const all=(q,v)=>document.querySelectorAll(q).forEach(x=>x.textContent=v),wd=()=>{all('#wof,.lof',T.wof.replace('{n}',se));all('#wpf,.lpf',T.wp.replace('{n}',18+pf));all('#wmg,.lmg',T.wmg.replace('{n}',((18+pf)*.045).toFixed(1).replace('.',T.dc)))};wd();
 document.querySelectorAll('.plus').forEach(b=>b.onclick=()=>{if(!ss){ss=1;se++}pf++;wd();document.querySelectorAll('.wtm').forEach(x=>x.textContent=T.t2);all('.wat','18:43');$('.wb u').style.width='4%';[b,$('.wl')].forEach(x=>{x.classList.remove('pop');void x.offsetWidth;x.classList.add('pop')});put($('#wn'),'wink',66,1);clearTimeout(b.t);b.t=setTimeout(()=>put($('#wn'),'happy',66,1),1400);navigator.vibrate&&navigator.vibrate(10)});
 /* one breath: 4 seconds in, 6 out */
 const orb=$('#orb'),say=$('#say'),bb=$('#brb');let go=0;const tw=(a,b,ms,f)=>{const t0=performance.now(),ez=x=>x<.5?2*x*x:1-(-2*x+2)**2/2;(function s(t){const u=Math.min(1,Math.max(0,(t-t0)/ms));orb.style.setProperty('--k',a+(b-a)*ez(u));u<1?requestAnimationFrame(s):f()})(t0)};
 bb.onclick=()=>{if(go)return;go=1;bb.style.visibility='hidden';put($('#on'),'breathe');say.textContent=T.cin;tw(0,1,4e3,()=>{say.textContent=T.cout;tw(1,0,6e3,()=>{say.textContent=T.cd;put($('#on'),'cheer');bb.style.visibility='';go=0})})};
 /* dress */
 const IT=/*IT*/,VB={hat:'15 -7 96 57',eyes:'27 34 71 36',neck:'12 50 102 58',feet:'20 80 82 34',wrist:'-13 -13 26 26',pet:'-24 -42 48 46',studio:'14 6 96 66',matcha:'102 18 30 56'},SRC={hat:HATS,eyes:EYES,neck:NECK,feet:FEET,wrist:WRIST,pet:PET};
 let fit={skin:'classic',neck:'scarf'};const tl=$('#tiles'),stg=$('#stage'),dn=$('#dn'),qp=$('#quip');
 const th=i=>i.s==='place'?placeSvg(i.id):i.s==='skin'?cloud('happy',70,false,false,{skin:i.id}):`<svg viewBox="${VB[i.id]||VB[i.s]}" aria-hidden="true"><defs><clipPath id="t${i.id}"><path d="${CRES}"/></clipPath></defs>${(i.s==='hand'?(HAND[i.id].b||'')+HAND[i.id].f:SRC[i.s][i.id]).replaceAll('#CRS','#t'+i.id)}</svg>`;
 const draw=(m,q)=>{stg.querySelectorAll(':scope>svg').forEach(x=>x.remove());if(fit.place)stg.insertAdjacentHTML('afterbegin',placeSvg(fit.place));put(dn,m,240,1,fit);qp.textContent=q;[...tl.children].forEach((b,k)=>b.setAttribute('aria-pressed',fit[IT[k].s]===IT[k].id))};
 tl.innerHTML=IT.map((i,k)=>`<button data-k="${k}" class="${i.s==='place'?'pl':''}" aria-label="${i.n}">${th(i)}</button>`).join('');
 tl.onclick=e=>{const b=e.target.closest('button');if(!b)return;const i=IT[b.dataset.k];if(fit[i.s]===i.id){delete fit[i.s];if(i.s==='neck')fit.neck='scarf';if(i.s==='skin')fit.skin='classic';return draw('happy',T.q0)}fit={...fit,[i.s]:i.id};draw('cheer',i.q)};
 $('#rnd').onclick=()=>{fit={skin:'classic',neck:'scarf'};let l;[...new Set(IT.map(i=>i.s))].forEach(s=>{const o=IT.filter(i=>i.s===s);if(Math.random()<.6){l=o[Math.random()*o.length|0];fit[s]=l.id}});l=l||IT[4];fit[l.s]=l.id;draw(['cheer','wink','proud'][Math.random()*3|0],l.q)};
 draw('happy',T.q0);
}
