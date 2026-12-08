import asyncio,json
from pathlib import Path
from playwright.async_api import async_playwright
async def main():
 async with async_playwright() as p:
  b=await p.chromium.launch(channel='chrome',headless=True);page=await b.new_page(viewport={'width':1440,'height':1000});errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
  await page.goto('http://127.0.0.1:5173');await page.locator('#results-heading').filter(has_text='26,850').wait_for();await page.screenshot(path='/tmp/metro-redesign-desktop.png',full_page=True)
  await page.locator('#station').fill('rajiv');await page.locator('[role=option]').filter(has_text='Rajiv Chowk').click();assert 'RG' in await page.evaluate('localStorage.getItem("metro.station")') or await page.locator('#station').input_value()
  assert '26,850' not in await page.locator('#results-heading').inner_text();await page.reload();await page.wait_for_timeout(500);assert 'Rajiv' in await page.locator('#station').input_value()
  await page.locator('#clear').click();await page.locator('#search').fill('black wallet');await page.wait_for_timeout(350);assert await page.locator('.item-button').count()>0
  await page.locator('.item-button').first.click();assert await page.locator('.detail-row:visible').count()==1;await page.locator('.item-button').first.click();assert await page.locator('.detail-row:visible').count()==0
  await page.locator('#clear').click();await page.locator('#search').fill('umbrela');await page.wait_for_timeout(350);assert await page.locator('.item-button').count()>0
  await page.locator('#search').fill('zzzzqqqq');await page.wait_for_timeout(350);assert await page.locator('#empty').is_visible();await page.locator('#reset-empty').click();await page.locator('#next').click();assert 'Page 2 ' in await page.locator('#page-label').inner_text();await page.locator('#previous').click()
  await page.locator('#category').select_option('Keys');assert await page.locator('.item-button').count()>0;await page.locator('#clear').click();assert await page.locator('#from, #to').count()==0
  await page.locator('#station').fill('कश्मीरी');await page.locator('#station').press('ArrowDown');await page.locator('#station').press('ArrowDown');await page.locator('#station').press('Enter');assert 'Kashmere' in await page.locator('#station').input_value();await page.locator('#clear').click()
  for width in [390,320]:
   await page.set_viewport_size({'width':width,'height':844});assert await page.evaluate('document.documentElement.scrollWidth<=innerWidth');await page.screenshot(path=f'/tmp/metro-redesign-mobile-{width}.png',full_page=True)
  assert not errors,errors
  print(json.dumps({'passed':True,'tests':['station English/Hindi keyboard and persistence','color and typo search','inline recovery','empty state','pagination','category','mobile 390/320 no overflow'],'browserErrors':errors}));await b.close()
asyncio.run(main())
