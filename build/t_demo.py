from playwright.sync_api import sync_playwright
U='http://127.0.0.1:8124/demo/index.html'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=b.new_page(viewport={'width':1280,'height':900},reduced_motion='reduce')
    pg.on('pageerror',lambda e:print('ERR',e)); pg.on('console',lambda m:m.type=='error' and print('console',m.text[:160]))
    pg.goto(U); pg.fill('#q','fence'); pg.wait_for_timeout(80); print(pg.locator('#sug li').all_inner_texts())
    pg.goto('about:blank'); pg.goto(U+'#s-permit'); pg.click('text=Start the form'); pg.wait_for_timeout(150); print(pg.url, pg.inner_text('.stepn'), '|', pg.evaluate('document.activeElement.tagName'))
    pg.click('#pf button[type=submit]'); print('errors:',pg.inner_text('#sum').replace('\n',' / '), '| focus', pg.evaluate('document.activeElement.id'))
    pg.click('label:has-text("Fence")'); pg.fill('#p-h','3'); pg.click('#pf button[type=submit]'); print(pg.inner_text('#v-page h1'))
    pg.goto('about:blank'); pg.goto(U+'#permit-form'); pg.click('label:has-text("Fence")'); pg.fill('#p-h','6'); pg.click('#pf button[type=submit]'); pg.wait_for_timeout(100); print(pg.inner_text('.stepn'), pg.inner_text('#v-page h1'))
    pg.click('#pf button[type=submit]'); print('errors2:',pg.inner_text('#sum').replace('\n',' / '))
    pg.fill('#p-w','14 Oak <i>Street'); pg.fill('#p-n','Pat Lee'); pg.fill('#p-c','555-0100'); pg.click('#pf button[type=submit]'); pg.wait_for_timeout(100); print(pg.inner_text('.stepn'), pg.inner_text('.facts').replace('\n',' / '))
    pg.click('a[data-s="1"]'); pg.wait_for_timeout(80); print('back to', pg.inner_text('.stepn'), pg.input_value('#p-h'), pg.is_checked('input[value=Fence]'))
    pg.click('#pf button[type=submit]'); pg.click('#pf button[type=submit]'); pg.wait_for_timeout(80); pg.screenshot(path='pf3.png'); pg.click('#pf button[type=submit]'); pg.wait_for_timeout(100); print(pg.inner_text('#v-page')[:420].replace('\n',' / ')); pg.screenshot(path='pf4.png',full_page=True)
    b.close()
