import json,sys
from playwright.sync_api import sync_playwright
AX=open('/home/claude/vendor/axe.min.js').read(); U='http://127.0.0.1:8124/'
tags=['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa','best-practice']
tot=0;runs=0
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for vw in (1440,390):
      for mode in ('day','evening'):
        ctx=b.new_context(viewport={'width':vw,'height':900},reduced_motion='reduce'); ctx.add_init_script("try{localStorage.setItem('tf-time','%s')}catch(e){}"%mode)
        pg=ctx.new_page(); pg.on('pageerror',lambda e:print('ERR',e))
        def run(label):
            global tot,runs
            pg.evaluate(AX); r=pg.evaluate('t=>axe.run(document,{runOnly:{type:"tag",values:t}})',tags)
            v=r['violations']; tot+=len(v); runs+=1
            if v: print(vw,mode,label,'violations',len(v))
            for x in v:
                print('   ',x['id'],x['impact'],x['help'])
                for nd in x['nodes'][:4]: print('      ',nd['target'],(nd.get('failureSummary') or '').replace('\n',' ')[:230])
        pg.goto(U+'index.html'); pg.wait_for_timeout(500); run('home')
        if mode=='day':
            pg.evaluate("document.querySelectorAll('.door').forEach(d=>d.hidden=false)"); run('home all doors')
            pg.goto(U+'index.html'); pg.click('#brief button[type=submit]'); pg.wait_for_timeout(100); run('home form errors')
            for u in ['evaluate.html','capability.html','towns.html','schools.html','libraries.html','museums.html','visitors.html','agencies.html']:
                pg.goto(U+u); pg.wait_for_timeout(250); run(u)
            for h in ['home','services','s-permit','meetings','m2','report','visit','n-river','permit-form']:
                pg.goto('about:blank'); pg.goto(U+'demo/index.html#'+h); pg.wait_for_timeout(200); run('demo '+h)
            pg.goto('about:blank'); pg.goto(U+'demo/index.html#report'); pg.click('#rf button'); pg.wait_for_timeout(100); run('demo report errors')
            pg.goto('about:blank'); pg.goto(U+'demo/index.html#permit-form'); pg.click('#pf button[type=submit]'); pg.wait_for_timeout(100); run('demo permit errors')
            pg.click('label:has-text("Deck")'); pg.fill('#p-h','2'); pg.click('#pf button[type=submit]'); pg.wait_for_timeout(100); run('demo permit step 2')
            pg.fill('#p-w','1 Oak'); pg.fill('#p-n','A'); pg.fill('#p-c','b'); pg.click('#pf button[type=submit]'); pg.wait_for_timeout(100); run('demo permit step 3')
            pg.click('#pf button[type=submit]'); pg.wait_for_timeout(100); run('demo permit done')
            pg.goto('about:blank'); pg.goto(U+'demo/index.html'); pg.fill('#q','trail'); pg.wait_for_timeout(100); run('demo search open')
        if vw==390: pg.goto(U+'index.html'); pg.click('.burger'); run('home menu open')
        ctx.close()
    b.close()
print('RUNS',runs,'TOTAL',tot)
