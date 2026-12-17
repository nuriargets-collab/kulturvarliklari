import asyncio,sys
from playwright.async_api import async_playwright
U=['','en/','yer/troya.html','ar/yer/troya.html','ja/gezilecek/istanbul.html','de/harita.html']
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for u in U:
     for w,h in((1366,844),(390,844)):
      pg=await b.new_page(viewport={'width':w,'height':h});er=[];pg.on('pageerror',lambda e:er.append(str(e)[:120]))
      await pg.goto('http://localhost:8765/'+u);await pg.wait_for_timeout(1500)
      await pg.evaluate("document.querySelectorAll('[class*=cbar],[class*=consent],[id*=cmp],.dilone').forEach(e=>e.remove())")
      r={}
      r['btn']=await pg.evaluate("(()=>{const b=document.querySelector('.kvm-open');if(!b)return null;const x=b.getBoundingClientRect();return [Math.round(x.x),Math.round(x.width),getComputedStyle(b).display]})()")
      r['closed']=await pg.evaluate("!document.getElementById('kvm').open")
      await pg.click('.kvm-open'); await pg.wait_for_timeout(300)
      r['open']=await pg.evaluate("document.getElementById('kvm').open")
      await pg.click('.kvm-det[data-g=tarih] .kvm-sum'); await pg.wait_for_timeout(200)
      r['grp']=await pg.evaluate("[...document.querySelectorAll('.kvm-det[data-g=tarih] .kvm-grp a')].map(a=>a.textContent.trim()).join(' | ')")
      r['sw']=await pg.evaluate("[document.querySelector('.kvm-scroll').scrollWidth,document.querySelector('.kvm-scroll').clientWidth]")
      nm=u.replace('/','_') or 'tr'
      await pg.screenshot(path=f'/tmp/M_{nm}_{w}.png')
      await pg.fill('.kvm-field input','har'); await pg.wait_for_timeout(100)
      r['srch']=await pg.evaluate("document.querySelector('.kvm-results').innerText.slice(0,60)")
      await pg.keyboard.press('Escape'); await pg.wait_for_timeout(200)
      r['esc']=await pg.evaluate("!document.getElementById('kvm').open && !document.documentElement.classList.contains('kvm-on')")
      await pg.click('.kvm-open'); await pg.click('[data-langs]'); await pg.wait_for_timeout(150)
      r['langs']=await pg.evaluate("[...document.querySelectorAll('.kvm-langs a')].map(a=>a.getAttribute('href').replace(location.origin,'')).slice(0,3).join(' ')")
      print(u or 'tr',w,r,er[:2]); await pg.close()
    await b.close()
asyncio.run(m())
