"""Run the v1 visual reviews offline with Playwright and local Chromium."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.environ.get('CHROME'))
    page = browser.new_page()
    page.context.set_offline(True)
    for lang in ('ru', 'en'):
        for number in range(51, 61):
            stem = root / 'examples' / lang / str(number)
            page.goto(stem.with_suffix('.html').as_uri())
            assert page.locator('article').count() == 1
            assert page.locator('.pin').count() == (2 if number in (52, 55, 56) else 1)
            assert page.evaluate('document.images[0].naturalWidth === 720 && document.images[0].naturalHeight === 464')
            for width in (320, 440, 1100):
                page.set_viewport_size(dict(width=width, height=800))
                assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'), stem
                assert page.evaluate("""() => {
                    let box = document.querySelector('figure').getBoundingClientRect();
                    return [...document.querySelectorAll('.pin, .pin b')].every(e => {
                        let m = e.getBoundingClientRect();
                        return m.left >= box.left-1 && m.right <= box.right+1 &&
                             m.top >= box.top-1 && m.bottom <= box.bottom+1;
                    });
                }"""), (stem, width)
                page.locator('#hide').check()
                assert page.locator('.pin:visible').count() == 0
                page.locator('#hide').uncheck()
            for pin in page.locator('.pin').all():
                pin.click()
                assert page.url.endswith('#n1') and page.locator('#n1:target').count() == 1
                page.locator('#n1 a').click()
                assert page.url.endswith('#top')
            for suffix in ('.png', '-note.png'):
                page.goto(Path(str(stem)+suffix).as_uri())
                x,y = page.evaluate('() => [document.images[0].naturalWidth,document.images[0].naturalHeight]')
                assert ((x,y)==(1488,548) if suffix=='.png' else (x==720 and y>464)), (stem,x,y)
        print(lang, '10 pairs, 10 PNG and 10 HTML reviews, mobile and desktop OK')
    browser.close()
