from playwright.sync_api import sync_playwright
from pathlib import Path
import shutil
with sync_playwright() as p:
 b=p.chromium.launch(args=['--no-sandbox'])
 t=b.new_page()
 errors=[]
 t.on('pageerror',lambda e:errors.append(str(e)))
 t.goto(Path('Infosight.html').resolve().as_uri())
 t.set_default_timeout(2500)
 for width in (1440,390):
  t.set_viewport_size(dict(width=width,height=900))
  for i in range(12):
   t.locator('nav button').nth(i).click()
   assert t.locator('h1').inner_text()==t.evaluate('pages[page]')
   assert t.evaluate('document.documentElement.scrollWidth<=innerWidth')
   if i<6:
    for v in ('0','8','19'): t.select_option('#period',v)
   if i==8:
    for q in ['net profit','employee count','top sector','utilization','revenue','operating profit','unknown']:
     t.fill('#q',q);t.press('#q','Enter');print(q,t.inner_text('#answer').splitlines()[0])
   if i==10:
    assert '36,254' in t.inner_text('#simulation')
    t.locator('#x0').press('ArrowRight')
    assert '36,254' not in t.inner_text('#simulation')
   if i==11:
    with t.expect_download() as event:t.locator('section .primary').click()
    assert len(event.value.path().read_text().splitlines())==21
 assert not errors,errors
 b.close()
