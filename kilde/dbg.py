from playwright.sync_api import sync_playwright as P
import os
with P() as p:
 g=p.chromium.launch().new_page();g.on('pageerror',lambda e:print('PE',e,(e.stack or '')[:400]));g.on('console',lambda m:print(m.text));g.goto('file://'+os.getcwd()+'/pianomester.html#test');g.wait_for_timeout(1500);print(g.inner_text('#toast') if g.is_visible('#toast') else '')
