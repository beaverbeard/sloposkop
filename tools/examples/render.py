"""Render the bilingual 1.0 examples and use the distributed markup tool for both outputs."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SKILL = ROOT / ".claude/skills/sloposkop"
OUT = ROOT / "examples"
shell = """<!doctype html><meta charset="utf-8"><style>
*{box-sizing:border-box}body{margin:0;font:600 27px/1 Onest, sans-serif;color:#0b1730}
main{width:1488px;padding:0 16px 16px;display:flex;gap:16px;background:#fbf3e8}
section{position:relative;width:720px;height:464px;overflow:hidden}
header{height:68px;display:flex;align-items:center;gap:11px;letter-spacing:-.04em}
header:before{content:'';width:16px;height:16px;border-radius:50%;background:#ff6245}
article+article header:before{background:#0745df}
</style><main></main>"""
source = (HERE / 'scenes.js').read_text()
lines = (HERE / 'copy.txt').read_text().splitlines()


def run(p, lang, dst):
    en = lang == 'en'
    out = OUT / lang
    out.mkdir(exist_ok=True, parents=True)
    titles = ['Before', 'After'] if en else ['Было', 'Стало']
    md = [
        '[Русский](README.md) · [English](README.en.md)',
        '# Ten fixes, annotated' if en else '# Десять правок с пометками',
        ('[Sloposkop](../README.en.md) · [Examples 01–50](../docs/examples/README.en.md)' if en
         else '[Слопоскоп](../README.md) · [Примеры 01–50](../docs/examples/README.md)'),
        ('Each fictional case pairs a brief with an edit. Open PNG for a short note. Download HTML and open it locally to hide markers or jump to the full explanation. Screens are mockups. Test interactions on the running product.'
         if en else 'В каждой паре есть задача, точечная правка и способ её проверить. PNG удобно переслать. Скачайте HTML и откройте в браузере, чтобы скрыть метки или перейти к пояснению. Данные вымышлены. На макете виден результат действия, само действие проверяют в работающем продукте.')]
    cases, index = [], []
    for line in range(0, len(lines), 3):
        num, codes, anchor = lines[line].split('|')
        title, brief, issue, why, keep, test, short = lines[line+1+int(en)].split('|')
        index.append(f'[{num}　{title}](#case-{num})')
        finding = issue if issue.endswith('?') else issue + '.'
        paths = {k: out / f'{num}{suffix}' for k, suffix in
                 [('pair', '.png'), ('short', '-note.png'), ('full', '.html')]}
        cases.append(dict(id=num, title=title, rules=codes.split(), brief=brief))
        prefix = f'{lang}/{num}'
        links = (f'[Short PNG]({prefix}-note.png) · [Interactive HTML]({prefix}.html)' if en else
                 f'[Короткий PNG]({prefix}-note.png) · [Разбор в HTML]({prefix}.html)')
        md.extend([f'<a id="case-{num}"></a>\n\n## {num} · {title}',brief,
                   f'![{finding} {short}]({prefix}.png)',f'**{finding}** {why}',
                   ('**Keep** · ' if en else '**Сохранить** · ') + keep,
                   ('**Test** · ' if en else '**Как проверить** · ') + test,
                   f'{links} · \`{codes}\`'])
        if sys.argv[1:] and num not in sys.argv[1:]:
            continue
        p.set_content(shell)
        p.add_script_tag(content=source)
        p.evaluate("""([num,en,titles])=>{
          document.querySelector('main').innerHTML=titles.map((label,j)=>
          '<article><header>'+label+'</header>'+scene(num,en,j===1)+'</article>').join('')
        }""", [int(num), en, titles])
        p.evaluate("document.fonts.ready")
        spills = p.evaluate("""()=>[...document.querySelectorAll('section div')].filter(el=>{
           const a=el.getBoundingClientRect(),b=el.parentElement.getBoundingClientRect();
           return el.innerText && (a.right>b.right||a.bottom>b.bottom||el.scrollWidth>el.clientWidth+1)
        }).map(el=>el.innerText)""")
        assert not spills, (lang, num, spills)
        loc = p.locator('section').first
        boxes = loc.evaluate("""s=>[...s.querySelectorAll('[data-pin]')].map(e=>[
            e.offsetLeft/7.2,e.offsetTop/4.64,e.offsetWidth/7.2,e.offsetHeight/4.64
        ].map(v=>Math.round(v*1000)/1000))""")
        p.locator('main').screenshot(path=paths['pair'])
        original = dst / f'{lang}-{num}.png'
        loc.screenshot(path=original)
        if num == "52":
            (out / "52-before.png").write_bytes(original.read_bytes())
        before = hashlib.sha256(original.read_bytes()).digest()
        notes = dst / f'{lang}-{num}.json'
        notes.write_text(json.dumps([dict(kind='issue',box=boxes[0],also=boxes[1:],anchor=anchor,
                                          title=issue,why=why,keep=keep,test=test,short=short)], ensure_ascii=False))
        for mode in ('short', 'full'):
            target = dst / paths[mode].name
            subprocess.run([sys.executable,'-B',SKILL/'scripts/mark.py',original,notes,target,'--lang',lang],
                           check=True,timeout=60)
            paths[mode].write_bytes(target.read_bytes())
            target.unlink()
        assert hashlib.sha256(original.read_bytes()).digest() == before
        print(lang,num,title,flush=True)
    md.insert(4,'<br>\n'.join(index))
    (OUT / ('README.en.md' if en else 'README.md')).write_text('\n\n'.join(md)+'\n')
    if not en:
        (OUT / 'cases.json').write_text(json.dumps(cases, ensure_ascii=False,indent=2)+'\n')


with tempfile.TemporaryDirectory() as tmp, sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.environ.get('CHROME'))
    page = browser.new_page(viewport=dict(width=1488, height=550))
    for language in ['ru','en']:
        run(page, language, Path(tmp))
    browser.close()
