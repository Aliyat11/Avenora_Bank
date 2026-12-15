from playwright.sync_api import sync_playwright
from pathlib import Path
import subprocess,sys,time
root=Path(__file__).resolve().parents[1]
server=subprocess.Popen([sys.executable,'-m','http.server','8766'],cwd=root,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
results=[]
try:
 time.sleep(.5)
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--allow-file-access-from-files']); page=b.new_page(viewport={'width':1280,'height':900}); page.set_content((root/'app.html').read_text().replace("(location.protocol==='file:' ?", "(true ?").replace("function records(){", "const memory={}; Object.defineProperty(window,'localStorage',{value:{getItem:k=>memory[k],setItem:(k,v)=>memory[k]=v,removeItem:k=>delete memory[k]}}); function records(){").replace("crypto.randomUUID().slice(0,8)","'TEST1234'")); page.locator('#hiddenMetric .hidden-rate').wait_for()
  def check(name,condition):
   results.append(name+': '+('PASS' if condition else 'FAIL'))
  check('1 hidden figure', '12.03%' in page.locator('#hiddenMetric').inner_text() and '802 failed / 6,665 assessed' in page.locator('#hiddenMetric').inner_text())
  check('2 totals','100,000' in page.locator('#overview').inner_text() and '19,843' in page.locator('#overview').inner_text().replace('19843','19,843'))
  page.screenshot(path=str(root/'tests/dashboard.png'),full_page=True)
  page.click('[data-tab=employee]');check('3 employee','12.03%' in page.locator('#employeeHidden').inner_text() and '13.91%' in page.locator('#ot').inner_text())
  page.click('[data-tab=voice]');page.fill('#message','Fictional workload example');page.click('#concern button');page.click('#track');ok='Received (simulated)' in page.locator('#status').inner_text();page.click('#clear');page.click('#track');check('4 concern',ok and 'not found' in page.locator('#status').inner_text())
  page.click('[data-tab=board]');page.click('#scoreBtn');check('5 score','88.18' in page.locator('#score').inner_text());page.fill('#goal','0');page.click('#scoreBtn');check('6 invalid score','valid values' in page.locator('#score').inner_text())
  page.click('[data-tab=customer]');check('7 restrictions','8,119' in page.locator('#customerMetrics').inner_text() and '55.99%' in page.locator('#customerMetrics').inner_text());page.click('[data-tab=management]');page.select_option('#year','2023');check('8 year','30,000' in page.locator('#overview').inner_text());b.close()
finally: server.terminate()
print('\n'.join(results))
with (root/'tests/test-log.md').open('a') as f:f.write('\n## Automated Chromium results\n\n'+'\n'.join('- '+x for x in results)+'\n')
