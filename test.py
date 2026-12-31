import os
from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH'),args=['--no-sandbox'])
 for w in [320,390,768,1366]:
  t=b.new_page(viewport={'width':w,'height':900},reduced_motion='reduce')
  t.goto(Path("index.html").resolve().as_uri())
  t.get_by_text('Start train').click()
  t.get_by_text('Pause train').click()
  for i in range(4):
   assert t.locator('nav button').nth(i).get_attribute('aria-pressed')=='true'
   assert t.evaluate('document.documentElement.scrollWidth<=innerWidth')
   assert '/commit/' in t.locator('#commit').get_attribute('href')
   t.get_by_label('Next project').click()
  t.get_by_label('Previous project').click()
  t.locator('nav button').first.click()
  if w in [390,1366]: t.screenshot(path=f'/tmp/{w}.png',full_page=True)
  print(w,'ok')
