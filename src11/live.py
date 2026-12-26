from T import *
import json
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for l in('en','fr','es','ar'):
        g=page(b,l,'light',8);g.wait_for_timeout(4500)
        w=[x for x in g.evaluate('SENT') if x['k']=='widget'][-1];s=json.loads(w['snap'])
        print(l,{k:s['txt'][k] for k in('until','left','ptd','open','undo','add')},s['added'][:3],s['added'][10],s['v6'],s['pn'],len(s['yd']),(s['yd'][:2],s['day']))
        R=[x for x in g.evaluate('SENT') if x['k']=='reminders'];print([ (r['win'],[(y['id'],y['go']) for y in r['list']][:9]) for r in R[-1:]], [x for x in g.evaluate('SENT') if x['k']=='live'],len(json.dumps(s)))
    print(E)
