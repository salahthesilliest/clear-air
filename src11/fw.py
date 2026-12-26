import sys;from playwright.sync_api import sync_playwright
BASE=sys.argv[1]
P=open('/tmp/gw/public/index.html').read();N=open('/tmp/gw/public/next.html').read();E=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for app in(0,6):
        c=b.new_context(viewport={'width':393,'height':852},is_mobile=True,has_touch=True,service_workers='block');g=c.new_page();g.on('pageerror',lambda e:E.append(str(e)[:200]))
        if BASE=='test':
            g.route('https://getnimbo.pages.dev/**',lambda r:r.fulfill(body=N if '/next' in r.request.url else P,content_type='text/html') if r.request.resource_type=='document' else r.fulfill(status=404,body=''))
        if app:g.add_init_script("window.NIMBO_APP=6;window.webkit={messageHandlers:{nimbo:{postMessage:async()=>null}}}")
        g.goto('https://getnimbo.pages.dev/?b=ABC123');g.wait_for_timeout(4000);print(app,g.url,g.title(),'1.1 page:',g.evaluate("typeof WFB!=='undefined'"));g.screenshot(path=f'fw{app}.png')
    print(E)
