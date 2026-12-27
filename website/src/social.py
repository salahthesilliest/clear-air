# social logos in the footer of every page (27 Dec 2026). Run from website/src: python3 social.py <folder with the simple-icons svgs>
import re,sys
SI=sys.argv[1]
L=[('instagram','Instagram','https://www.instagram.com/nimboofficial'),('tiktok','TikTok','https://www.tiktok.com/@nimboapp'),('youtube','YouTube','https://www.youtube.com/@Nimboappofficial'),('facebook','Facebook','https://www.facebook.com/profile.php?id=61598164198942'),('threads','Threads','https://www.threads.com/@nimboofficial'),('x','X','https://x.com/tryNimbo')]
P={k:re.search(r'<path d="([^"]+)"',open(f'{SI}/{k}.svg').read()).group(1) for k,_,_ in L}
W={'en':'Follow Nimbo','fr':'Suis Nimbo','es':'Sigue a Nimbo','ar':'تابع نيمبو'}
CSS='.soc{flex:1 1 100%;display:flex;flex-wrap:wrap;align-items:center;gap:12px 16px;margin:0 0 16px}.soc b{font:700 20px/1.3 var(--fh);letter-spacing:-.03em;color:var(--ink)}.soc ul{display:flex;flex-wrap:wrap;gap:10px;list-style:none;margin:0;padding:0}.soc li{margin:0}.soc a{display:grid;place-items:center;width:48px;height:48px;min-height:48px;padding:0;border-radius:24px;background:var(--ink);color:#fff!important;transition:transform .2s var(--ease,ease),background .2s}.soc a:hover{background:#FF6B57;color:#2B0A05!important;transform:translateY(-2px)}.soc a:active{transform:scale(.95)}.soc svg{width:22px;height:22px;fill:currentColor}[lang=ar] .soc b{letter-spacing:0}.mft .soc{margin:6px 0 14px}.mft .soc a{display:grid;padding:0}@media(prefers-reduced-motion:reduce){.soc a{transition:none}}'
for l in W:
    for q in('','support/','delete/'):
        f='../site/'+('' if l=='en' else l+'/')+q+'index.html';s=open(f).read()
        s=re.sub(r'<div class="soc">.*?</div>','',s);s=re.sub(r'\.soc\{flex.*?\.soc a\{transition:none\}\}','',s)
        assert s.count('<footer>')==1 and '</style>' in s,f
        h='<div class="soc"><b>'+W[l]+'</b><ul>'+''.join(f'<li><a href="{u}" target="_blank" rel="noopener me" aria-label="{n}" title="{n}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="{P[k]}"/></svg></a></li>' for k,n,u in L)+'</ul></div>'
        i=s.index('</style>');s=s[:i]+CSS+s[i:]
        s=s.replace('<footer>','<footer>'+h);s,n=re.subn(r'(<div class="mft"[^>]*>)',lambda m:m.group(1)+h,s);assert n==(1 if q=='' else 0),(f,n);open(f,'w').write(s)
print('ok')
