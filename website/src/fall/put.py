# puts the bar fix (strips.py) on the 4 language pages. Runs after newtop.py. Nothing else on the pages changes
import re,sys
src=open('/home/claude/fall/strips.py').read();J=re.search(r"J='''(.*?)'''\n",src,re.S).group(1).replace('\\\\','\\')
S='/tmp/gw/website/site/'
for f in('index.html','fr/index.html','es/index.html','ar/index.html'):
    s=open(S+f).read();s=re.sub(r"<script>/\* Safari paints its two bars.*?</script>",'',s,flags=re.S);assert s.count('</body>')==1
    open(S+f,'w').write(s.replace('</body>',J+'</body>'));print(f,len(J))
