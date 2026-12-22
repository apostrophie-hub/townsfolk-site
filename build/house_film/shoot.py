"""python3 shoot.py NAME t0 t1 part parts [fps]   or  python3 shoot.py NAME stills t t t"""
import sys,os,asyncio
from playwright.async_api import async_playwright
n=sys.argv[1]; W,H=(960,1200)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--disable-background-networking','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        pg=await b.new_page(viewport={'width':W,'height':H}); pg.on('pageerror',lambda e:print('ERR',e)); pg.on('console',lambda m:print('LOG',m.text) if m.type=='error' else None)
        async def rt(r):
            await (r.abort() if 'googleapis' in r.request.url or 'gstatic' in r.request.url else r.continue_())
        await pg.route('**/*',rt); await pg.goto(f'http://127.0.0.1:8126/films/{n}.html'); await pg.evaluate('window.ready')
        if sys.argv[2]=='stills': ts=[(f's{float(x):05.2f}',float(x)) for x in sys.argv[3:]]; out=f'/tmp/st_{n}'
        else:
            t0,t1,a,k=float(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]); fps=int(sys.argv[6]) if len(sys.argv)>6 else 30
            N=round((t1-t0)*fps); ts=[(f'f{i:05d}',t0+i/fps) for i in range(N*a//k,N*(a+1)//k)]; out=f'/home/claude/films/fr_{n}'
        os.makedirs(out,exist_ok=True)
        for f,t in ts:
            await pg.evaluate(f'render({t})'); await pg.evaluate('new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))')
            await pg.screenshot(path=f'{out}/{f}.jpg',type='jpeg',quality=93)
        await b.close()
asyncio.run(main())
