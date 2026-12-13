from pathlib import Path
from playwright.sync_api import sync_playwright
import csv, math
p=Path(__file__).with_name('laboratorio.html')
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 page=b.new_page(viewport={'width':320,'height':800},accept_downloads=True)
 errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.set_content(p.read_text())
 def text(id):return page.locator('#'+id).inner_text()
 def val(id,v):page.locator('#'+id).fill(str(v))
 def select(id,v):page.locator('#'+id).select_option(str(v))
 def check(name,condition):
  assert condition,name
  print('PASS',name)
 check('4 etapas',page.locator('article').count()==4)
 for mass,frac in [(1,1),(12,48/169),(56,224/3249)]:
  select('s1-mass',mass);check('colisión '+str(mass),f'{100*frac:.2f} %' in text('s1-result'))
 select('s1-mass',1)
 for energy in (0.5,1,1.6,3,4.4,5):
  val('s1-energy',energy)
  check('H proporción fija '+str(energy),page.locator('#s1-bar').evaluate('e=>parseFloat(e.style.width)')==100)
  check('H barra absoluta '+str(energy),math.isclose(page.locator('#s1-transfer-bar').evaluate('e=>parseFloat(e.style.width)'),energy*20))
  check('H restante cero '+str(energy),page.locator('#s1-rest-bar').evaluate('e=>parseFloat(e.style.width)')==0)
 select('s1-mass',56)
 val('s1-energy',4);check('energía escala','0.276 MeV' in text('s1-result'));page.click('#reset-stage1')
 val('s2-est',.8);check('baseline','amplitud estimada 1.20 V' in text('s2-result') and '20.0 %' in text('s2-result'));page.click('#reset-stage2')
 for bits in (3,4,8,10,12):
  select('s3-bits',bits);check('bits '+str(bits),f'{2**bits} códigos' in text('s3-summary'))
 for rate in (.8,1,2,5,50):
  select('s3-rate',rate);check('rate '+str(rate),f'{int(10*rate)} muestras' in text('s3-summary'))
 select('s3-rate',.8);page.check('#s3-alias');check('alias','0.30 Hz' in text('s3-interpret'))
 val('s3-noise',.4);check('alias disabled',page.locator('#s3-alias').is_disabled());page.click('#reset-stage3');check('reset adc',page.locator('#s3-noise').input_value()=='0' and not page.locator('#s3-alias').is_checked() and page.locator('#s3-original').is_checked())
 with page.expect_download() as d:page.click('#s3-save')
 rows=list(csv.DictReader(open(d.value.path())))
 check('CSV 500 rows',len(rows)==500)
 check('CSV equivalencia Python round',all(int(x['adc_raw'])==round(float(x['voltage_V'])/5*1023) for x in rows))
 check('CSV error <= media separación',all(abs(float(x['voltage_V'])-float(x['reconstructed_V']))<=5/1023/2+1e-12 for x in rows))
 for sep,n in [(0,1),(.3,2),(.6,2)]:
  val('s4-sep',sep);check('trigger '+str(sep),page.locator('#s4-rows tr').count()==n)
 page.click('#reset-stage4');check('reset trigger',page.locator('#s4-sep').input_value()=='0.3')
 for width in (320,390,768,1280):
  page.set_viewport_size({'width':width,'height':800});check('reflow '+str(width),page.evaluate('document.documentElement.scrollWidth <= innerWidth'))
 page.locator('body').click(position={'x':1,'y':1});page.locator('.skip').focus();page.keyboard.press('Enter');check('skip link',page.evaluate('document.activeElement.id')=='contenido')
 page.locator('#s1-energy').focus();page.keyboard.press('ArrowRight');check('keyboard slider',page.locator('#s1-energy').input_value()=='2.1')
 page.locator('#reset-stage1').focus();page.keyboard.press('Enter');check('keyboard reset',page.locator('#s1-energy').input_value()=='2')
 check('no JS exceptions',not errors)
 page.set_viewport_size({'width':1000,'height':900});page.evaluate('scrollTo(0,0)');page.screenshot(path=str(p.with_name('preview.png')))
 b.close()
