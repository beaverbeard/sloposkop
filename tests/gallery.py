"""Run local gallery QA with Playwright and Chromium."""
from pathlib import Path
import os
from playwright.sync_api import sync_playwright
docs=Path(__file__).resolve().parents[1]/'docs'
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.environ.get('CHROME'))
    for lang in ['index','en']:
        p=b.new_page()
        p.goto((docs/(lang+'.html')).as_uri())
        assert p.locator('.art').count()==100
        assert p.evaluate("""()=>[...document.querySelectorAll('a[href^="#"]')].every(a=>document.querySelector(a.hash))""")
        assert p.evaluate("""async()=> (await Promise.all([...document.querySelectorAll('section')].map(async e=>{
        const i=new Image();i.src=getComputedStyle(e.querySelector('.art'),'::after').backgroundImage.slice(5,-2);
        await i.decode();return i.naturalWidth===1956 && i.naturalHeight===600;
        }))).every(Boolean)""")
        for w,h in [(1280,950),(440,844),(375,812),(768,1024),(320,620)]:
            p.set_viewport_size(dict(width=w,height=h))
            p.emulate_media(color_scheme='dark' if w in [440,768] else 'light')
            assert p.evaluate("document.documentElement.scrollWidth<=innerWidth")
            assert p.evaluate("""()=>[...document.querySelectorAll('.grid')].every(e=>{
            const [a,b]=[...e.children].map(c=>c.getBoundingClientRect());return innerWidth>730?a.right<b.left:a.bottom<=b.top})""")
        for k,n in [(1,12),(2,9),(3,11),(4,10),(5,8),(0,50)]:
            p.locator(f'#f{k}').check()
            assert p.locator('section:visible').count()==n
        p.locator('nav summary').click()
        p.locator('nav a[href="#n50"]').click()
        p.locator('#n50 summary').click()
        assert p.locator('#n50 details p').is_visible()
        p.locator('#n50 .totop').click()
        print(lang,'50 images, 5 screen sizes, filters and details OK')
        p.close()
    b.close()
