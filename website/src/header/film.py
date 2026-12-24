import sys,base64,subprocess,time,cv2,numpy as np,os
from playwright.sync_api import sync_playwright
HD='/home/claude/web/hd/';open(HD+'p.html','w').write('<style>@font-face{font-family:U;font-weight:200 900;src:url(u.woff2)}</style><canvas id=c></canvas><script src=parts.js></script><script src=scene.js></script>')
def page(p):
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files']);g=b.new_page();g.on('pageerror',lambda e:print('ERR',e));g.goto('file://'+HD+'p.html');print(g.evaluate("document.fonts.load('800 100px U').then(x=>x.length)"));return b,g
if __name__=='__main__':
    with sync_playwright() as p:
        if sys.argv[1]=='s':
            b,g=page(p);T=[float(x) for x in sys.argv[2].split(',')];w=int(sys.argv[3]) if len(sys.argv)>3 else 960;c=int(sys.argv[4]) if len(sys.argv)>4 else 2;t0=time.time()
            I=[cv2.imdecode(np.frombuffer(base64.b64decode(g.evaluate('([t,w])=>shot(t,w)',[t,w])),np.uint8),1) for t in T];print((time.time()-t0)/len(T))
            while len(I)%c:I.append(I[0]*0)
            cv2.imwrite('/tmp/h.jpg',np.vstack([np.hstack(I[i:i+c]) for i in range(0,len(I),c)]))
        else:
            a,z=int(sys.argv[2]),int(sys.argv[3]);b,g=page(p);out=f'{HD}part-{a}.mp4'
            ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-framerate','60','-i','-','-vf','scale=in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p','-c:v','libx264','-profile:v','high','-preset','veryfast','-crf','15','-maxrate','60M','-bufsize','60M','-g','60','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv',out+'.tmp.mp4'],stdin=subprocess.PIPE)
            for f in range(a,z):ff.stdin.write(base64.b64decode(g.evaluate('t=>shot(t)',f/60)))
            ff.stdin.close();assert ff.wait()==0;os.replace(out+'.tmp.mp4',out);print(out)
        b.close()
