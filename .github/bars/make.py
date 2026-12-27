# the website walks down by itself, stops at every screen, and says where it is
import os
s=open('b/index.html').read();s=s[:s.rindex("<script>history.scrollRestoration")]
W='''<script>history.scrollRestoration='manual';(()=>{const n=+new URLSearchParams(location.search).get('n')||0,H=innerHeight,go=()=>{const E=document.documentElement.scrollHeight-H,z=Math.min(E,n*H);let k=0;const f=()=>{k++;scrollTo({top:z*Math.min(1,k/70),behavior:'instant'});if(k<70)requestAnimationFrame(f)};f()};setTimeout(go,900)})()</script>'''
os.makedirs('w',exist_ok=True);open('w/index.html','w').write(s+W)
