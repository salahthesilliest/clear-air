from T import *
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    g=page(b,'en','light',8);g.wait_for_timeout(2500)
    for go in('log','missions','sleep'):
        g.evaluate("""go=>{let n=0;const m=webkit.messageHandlers.nimbo,o=m.postMessage;m.postMessage=async x=>x.k==='pending'&&!n++?{logs:[],undo:[],go}:o(x);document.querySelectorAll('.sheet,.scrim').length;nimboSync()}""",go);g.wait_for_timeout(1500);g.screenshot(path=f'go_{go}.png')
        g.reload();g.wait_for_timeout(3500)
    print(E)
from PIL import Image
o=Image.new('RGB',(3*400,860))
for i,k in enumerate(('log','missions','sleep')):o.paste(Image.open(f'go_{k}.png').convert('RGB').resize((393,852)),(i*400,0))
o.save('go.png')
