from playwright.sync_api import sync_playwright
U='http://127.0.0.1:8124/demo/index.html'
errs=[]; out=[]
def ok(name,cond,extra=''): out.append(('ok  ' if cond else 'FAIL')+' '+name+(' | '+str(extra) if not cond or extra else ''))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); pg=b.new_page(viewport={'width':1280,'height':900})
    pg.on('console',lambda m: m.type=='error' and errs.append(m.text[:200])); pg.on('pageerror',lambda e: errs.append('PAGEERROR '+str(e)[:300]))
    pg.goto(U); pg.wait_for_timeout(500)
    ok('home tiles 12',pg.locator('#tiles a').count()==12,pg.locator('#tiles a').count()); ok('alert shows',pg.locator('#alert').is_visible()); ok('datalist',pg.locator('#adl option').count()==10)
    for r in ['services','s-pay','s-trash','my','track','events','pay','reserve','library','contact','staff','staff-pages','staff-alerts','staff-insights','staff-people','tour','meetings','report','visit','permit-form','n-river','search']:
        pg.goto(U+'#'+r); pg.wait_for_timeout(150); h=pg.locator('#v-page h1'); ok('route '+r,h.count()==1 and len(h.inner_text())>2,h.count())
    # address
    pg.goto(U); pg.wait_for_timeout(200); pg.fill('#aq','18 orchard'); pg.click('#af button'); pg.wait_for_timeout(300)
    ok('address card',pg.locator('#myh').inner_text()=='18 Orchard Lane' and pg.locator('svg.map').count()==1,pg.locator('#mr').inner_text()[:80])
    pg.fill('#m-a','zzz'); pg.click('#mf button'); pg.wait_for_timeout(200); ok('address error',pg.locator('#sb').count()==1)
    # pay
    pg.goto(U+'#pay'); pg.wait_for_timeout(200); pg.click('#pf2 button[type=submit]'); pg.wait_for_timeout(150); ok('pay empty error',pg.locator('#sb').count()==1 and pg.evaluate("document.activeElement.id")=='sb')
    pg.fill('#a-n','10-2044'); pg.click('#pf2 button[type=submit]'); pg.wait_for_timeout(200); ok('pay step2','48.20' in pg.locator('#v-page').inner_text())
    pg.click('#pf2 button[type=submit]'); pg.wait_for_timeout(150); ok('pay method error',pg.locator('#sb').count()==1)
    pg.check('input[value=card]'); pg.click('#pf2 button[type=submit]'); pg.wait_for_timeout(200); ok('pay fee','$49.41' in pg.locator('#v-page').inner_text(),pg.locator('.facts').inner_text()[-60:])
    pg.click('#pf2 button[type=submit]'); pg.wait_for_timeout(200); ok('pay receipt','WB 88120' in pg.locator('#v-page').inner_text())
    pg.goto(U+'#home'); pg.goto(U+'#pay'); pg.wait_for_timeout(150); pg.fill('#a-n','10-2044'); pg.click('#pf2 button[type=submit]'); pg.wait_for_timeout(200); ok('pay nothing due','Nothing is due' in pg.locator('#v-page h1').inner_text())
    # reserve
    pg.goto(U+'#reserve'); pg.wait_for_timeout(200); pg.click('#rf2 button[type=submit]'); pg.wait_for_timeout(150); ok('reserve errors',pg.locator('#sb li').count()==2)
    pg.check('input[value=River]'); v=pg.evaluate("[...document.querySelectorAll('#r-d option')].find(o=>o.value&&!o.disabled).value"); pg.select_option('#r-d',v); pg.click('#rf2 button[type=submit]'); pg.wait_for_timeout(200)
    pg.locator('#rf2 input[name=h]').first.check(); pg.fill('#r-g','60'); pg.fill('#r-n','Pat Lee'); pg.fill('#r-c','pat@example.org'); pg.click('#rf2 button[type=submit]'); pg.wait_for_timeout(150); ok('reserve too many',pg.locator('#sb').count()==1 and '40' in pg.locator('#sb').inner_text())
    pg.fill('#r-g','20'); pg.click('#rf2 button[type=submit]'); pg.wait_for_timeout(200); ok('reserve review','Check your answers' in pg.locator('#v-page h1').inner_text()); pg.click('#rf2 button[type=submit]'); pg.wait_for_timeout(200); ok('reserve done','R 3121' in pg.locator('#v-page').inner_text())
    pg.click('#v-page a[href="#track"]'); pg.wait_for_timeout(300); ok('track prefilled','R 3121' in pg.locator('#tr').inner_text(),pg.locator('#tr').inner_text()[:60])
    # report -> number
    pg.goto(U+'#report'); pg.wait_for_timeout(200); pg.check('input[value="Street light"]'); pg.fill('#r-w','Oak and Main'); pg.click('#rf button[type=submit]'); pg.wait_for_timeout(200); ok('report number','W 1048' in pg.locator('#v-page').inner_text())
    # staff
    pg.goto(U+'#staff'); pg.wait_for_timeout(200); ok('staff inbox rows',pg.locator('.rq').count()==6,pg.locator('.rq').count()); pg.select_option('#st0','2'); pg.wait_for_timeout(100); ok('staff save msg','Scheduled' in pg.locator('#sm').inner_text())
    pg.goto(U+'#staff-pages'); pg.wait_for_timeout(200); pg.fill('#ea','Please utilize the portal in order to pay.'); pg.click('#ck'); pg.wait_for_timeout(100); ok('check flags words',pg.locator('.chk .n').count()>=1,pg.locator('#cr').inner_text()[:120])
    pg.fill('#ea','Pay online in 3 minutes. Have your bill with you.'); pg.click('#ef button[type=submit]'); pg.wait_for_timeout(300); ok('published','Published' in pg.locator('#cr').inner_text() and pg.locator('[data-u]').count()==1,pg.locator('#cr').inner_text()[:80])
    pg.goto(U+'#home'); pg.wait_for_timeout(150); pg.fill('#q','water bill'); pg.wait_for_timeout(150); ok('search answer updated','Have your bill with you' in pg.locator('#sug').inner_text(),pg.locator('#sug').inner_text()[:120])
    pg.goto(U+'#staff-alerts'); pg.wait_for_timeout(200); pg.check('input[value=w]'); pg.fill('#a-t','Boil water notice for Orchard Lane'); pg.fill('#a-x','Boil water for 1 minute before you drink it.'); pg.click('#af2 button[type=submit]'); pg.wait_for_timeout(150); ok('alert posted',pg.locator('#alert.w').count()==1 and 'Boil water notice' in pg.locator('#alert').inner_text())
    pg.click('#a-rm'); pg.wait_for_timeout(100); ok('alert removed',not pg.locator('#alert').is_visible())
    pg.select_option('#role','Viewer'); pg.wait_for_timeout(200); ok('viewer locked',pg.locator('#a-t').is_disabled())
    # search
    pg.goto(U+'#home'); pg.wait_for_timeout(150); pg.fill('#q','trsh'); pg.click('#q-f button'); pg.wait_for_timeout(300); ok('did you mean','trash' in pg.locator('#sr').inner_text().lower(),pg.locator('#sr').inner_text()[:100])
    pg.fill('#sq','pool'); pg.click('#sf2 button'); pg.wait_for_timeout(300); ok('nothing found','Nothing matches' in pg.locator('#sr').inner_text())
    pg.fill('#sq','secret garden'); pg.click('#sf2 button'); pg.wait_for_timeout(300); ok('library results',pg.locator('#sr .tag').first.inner_text()=='Library',pg.locator('#sr').inner_text()[:100])
    pg.fill('#sq','library'); pg.click('#sf2 button'); pg.wait_for_timeout(300); n=pg.locator('#sr .chips button').count(); pg.locator('#sr .chips button').nth(1).click(); pg.wait_for_timeout(150); ok('chips filter',n>=3 and pg.locator('#sr .chips button[aria-pressed=true]').count()==1,n)
    pg.goto(U+'#staff-insights'); pg.wait_for_timeout(200); ok('insights logs pool','42' in pg.locator('#v-page').inner_text())
    # events
    pg.goto(U+'#events'); pg.wait_for_timeout(200); a=pg.locator('#el .rowm').count(); pg.click('#vm'); pg.wait_for_timeout(150); ok('month view',a>3 and pg.locator('table.cal td').count()>=35,(a,pg.locator('table.cal td').count()))
    pg.select_option('#ec','Library'); pg.wait_for_timeout(100); pg.click('#vl'); pg.wait_for_timeout(100); pg.locator('#el a').first.click(); pg.wait_for_timeout(200); ok('event page','Getting in' in pg.locator('#v-page').inner_text())
    # library hold
    pg.goto(U+'#library'); pg.wait_for_timeout(200); pg.fill('#lq','heidi'); pg.wait_for_timeout(100); pg.locator('#ll a').first.click(); pg.wait_for_timeout(200); pg.fill('#h-c','12345'); pg.click('#hf button'); pg.wait_for_timeout(200); ok('hold line','number 4' in pg.locator('#v-page').inner_text(),pg.locator('#v-page').inner_text()[:120])
    # language
    pg.goto(U+'#home'); pg.wait_for_timeout(150); pg.click('[data-l=es]'); pg.wait_for_timeout(200); ok('spanish home',pg.locator('#v-home h1').inner_text()=='¿Qué necesita hoy?' and pg.evaluate('document.documentElement.lang')=='es',pg.locator('#v-home h1').inner_text())
    ok('spanish nav',pg.locator('nav.m a').first.inner_text()=='Servicios'); pg.goto(U+'#my'); pg.wait_for_timeout(200); pg.fill('#m-a','12 Oak Street'); pg.click('#mf button'); pg.wait_for_timeout(200); ok('spanish my','Concejal' in pg.locator('#mr').inner_text())
    pg.goto(U+'#services'); pg.wait_for_timeout(200); ok('spanish notice',pg.locator('.esn').count()==1 and pg.get_attribute('#v-page','lang')=='en')
    pg.click('[data-l=en]'); pg.wait_for_timeout(200); ok('back to english',pg.locator('.esn').count()==0 and pg.get_attribute('#v-page','lang') is None)
    pg.click('[data-z="2"]'); ok('text size',pg.evaluate("getComputedStyle(document.documentElement).fontSize")=='20px',pg.evaluate("getComputedStyle(document.documentElement).fontSize")); pg.click('#hc'); ok('contrast',pg.evaluate("document.body.classList.contains('hc')"))
    # permit number + feedback
    pg.goto(U+'#s-dog'); pg.wait_for_timeout(200); pg.locator('#fb [data-v="1"]').click(); ok('feedback','Thank you' in pg.locator('#fbm').inner_text())
    b.close()
print('\n'.join(o for o in out if o.startswith('FAIL')) or 'ALL PASS'); print(len(out),'checks; console errors:',errs[:6])
