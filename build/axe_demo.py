from playwright.sync_api import sync_playwright
AX=open('/home/claude/vendor/axe.min.js').read(); U='http://127.0.0.1:8124/demo/index.html'
tags=['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa','best-practice']; tot=0; runs=0
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for vw in (1440,390):
        pg=b.new_context(viewport={'width':vw,'height':900},reduced_motion='reduce').new_page(); pg.on('pageerror',lambda e:print('ERR',e))
        def run(label):
            global tot,runs
            pg.evaluate(AX); r=pg.evaluate('t=>axe.run(document,{runOnly:{type:"tag",values:t}})',tags); v=r['violations']; tot+=len(v); runs+=1
            for x in v:
                print(vw,label,x['id'],x['impact'],x['help'])
                for nd in x['nodes'][:3]: print('      ',nd['target'],(nd.get('failureSummary') or '').replace('\n',' ')[:260])
        def go(h,w=200): pg.goto('about:blank'); pg.goto(U+'#'+h); pg.wait_for_timeout(w)
        sub=lambda f: (pg.click(f+' button[type=submit]'),pg.wait_for_timeout(150))
        for h in ['home','services','s-pay','s-trash','events','library','contact','staff','staff-pages','staff-alerts','staff-insights','staff-people','tour','track','my','search']: go(h); run(h)
        go('my'); pg.fill('#m-a','30 River Road'); sub('#mf'); run('my result'); pg.fill('#m-a','zz'); sub('#mf'); run('my error')
        go('track'); pg.fill('#t-n','P 2231'); sub('#tf'); run('track result'); pg.fill('#t-n','X 1'); sub('#tf'); run('track error')
        go('events'); pg.click('#vl'); run('events list')
        if vw>700: pg.click('#vm'); pg.wait_for_timeout(100); run('events month')
        go('e2'); run('event page')
        go('pay'); sub('#pf2'); run('pay error'); pg.fill('#a-n','10-3310'); sub('#pf2'); run('pay 2'); sub('#pf2'); run('pay 2 error'); pg.check('input[value=bank]'); sub('#pf2'); run('pay 3'); sub('#pf2'); run('pay done')
        go('reserve'); sub('#rf2'); run('reserve error'); pg.check('input[value=Orchard]'); v=pg.evaluate("[...document.querySelectorAll('#r-d option')].find(o=>o.value&&!o.disabled).value"); pg.select_option('#r-d',v); sub('#rf2'); run('reserve 2'); sub('#rf2'); run('reserve 2 error')
        pg.locator('#rf2 input[name=h]').first.check(); pg.fill('#r-g','12'); pg.fill('#r-n','Pat Lee'); pg.fill('#r-c','555-0100'); sub('#rf2'); run('reserve 3'); sub('#rf2'); run('reserve done')
        go('library'); pg.fill('#lq','oz'); pg.wait_for_timeout(100); pg.locator('#ll a').first.click(); pg.wait_for_timeout(200); run('hold'); sub('#hf'); run('hold error'); pg.fill('#h-c','4455'); sub('#hf'); run('hold done')
        go('home'); pg.fill('#q','story'); pg.click('#q-f button'); pg.wait_for_timeout(250); run('search results'); pg.fill('#sq','pool'); sub('#sf2'); run('search nothing'); pg.fill('#sq','trsh'); sub('#sf2'); run('search near')
        go('staff-pages'); pg.fill('#ea','PLEASE utilize the portal.'); pg.click('#ck'); pg.wait_for_timeout(100); run('staff check'); pg.fill('#ea',''); sub('#ef'); run('staff page error'); pg.fill('#ea','Pay online in 3 minutes.'); sub('#ef'); pg.wait_for_timeout(200); run('staff published')
        go('staff-alerts'); pg.check('input[value=w]'); pg.fill('#a-t','Boil water notice'); pg.fill('#a-x','Boil water for 1 minute.'); sub('#af2'); run('alert warning'); pg.check('input[value=n]'); sub('#af2'); run('alert notice'); pg.select_option('#role','Viewer'); pg.wait_for_timeout(200); run('staff viewer')
        go('s-dog'); pg.locator('#fb [data-v="0"]').click(); run('feedback')
        go('home'); pg.click('[data-l=es]'); pg.wait_for_timeout(200); run('es home'); go('my'); pg.fill('#m-a','12 Oak Street'); sub('#mf'); run('es my'); pg.fill('#m-a',''); sub('#mf'); run('es my error'); go('services'); run('es inner')
        pg.click('[data-l=en]'); go('home'); pg.click('#hc'); run('contrast home'); go('s-pay'); run('contrast page'); pg.click('[data-z="2"]'); run('large text')
    b.close()
print('RUNS',runs,'TOTAL',tot)
