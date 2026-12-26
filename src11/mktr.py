import json
T=json.load(open('todo.json'));LD=json.load(open('ld.json'));O={'fr':{},'es':{},'ar':{}};bad=0
def put(k,f):
    global bad
    if len(f)!=3:print('FIELDS',k,f);bad=1;return
    for l,v in zip(('fr','es','ar'),f):
        if k in LD[l]:continue
        O[l][k]=v
seen=set()
for fn in('tr1.txt','tr2.txt'):
    for x in open(fn):
        p=x.rstrip('\n').split('|')
        if len(p)<2:continue
        seen.add(int(p[0]));put(T[int(p[0])],p[1:])
for fn in('tr3.txt','tr4.txt'):
    try:
        for x in open(fn):
            p=x.rstrip('\n').split('|')
            if len(p)>1:put(p[0],p[1:])
    except FileNotFoundError:pass
print('not translated:',[(i,T[i]) for i in range(len(T)) if i not in seen])
import re
for l in O:
    for k,v in O[l].items():
        a=k.count('#');b=v.count('#')
        if '{' not in v and a!=b and not(l=='ar'):print(l,k,'|',v)
json.dump(O,open('tr.json','w'),ensure_ascii=False)
print({l:len(O[l]) for l in O})
