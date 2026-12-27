from pathlib import Path
from playwright.sync_api import sync_playwright
import json,random,os
P=Path(__file__).resolve().parent
Q=P/'pilot'
Q.mkdir(exist_ok=True)
sk=P.parent/'.claude/skills/sloposkop'
probe=(sk/'scripts/probe.js').read_text()
cases=[]
for i,(w,h,name) in enumerate([(320,700,'Архив за апрель'),(375,810,'Книги из издательства'),(440,844,'Счёт № 709 за март'),(956,440,'История заказов'),(1032,1376,'Рукописи из отдела'),(1366,910,'Личный кабинет')]):
 for test,bad,good,want in [
  ('clip-x','width:48px;white-space:nowrap;overflow:hidden','width:auto;white-space:normal;overflow:hidden','clip-x'),
  ('clip-y','height:15px;overflow:hidden','min-height:44px;overflow:hidden','clip-y'),
  ('cover','pointer-events:auto','pointer-events:none','center-covered'),
  ('contrast','color:#b4b4b4','color:#222222','contrast-below-target'),
  ('name','aria-hidden="false"','aria-label="Выбрать документ"','name-review'),
  ('route','data-go="1"','data-go="2"','wrong-object'),
  ('no-effect','data-effect="noop"','data-effect="open"','no-effect'),
  ('reset','data-reset="yes"','data-reset="no"','state-lost')]:
  for faulty in [True,False]:
   token=bad if faulty else good
   html='''<!doctype html><html lang="ru"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Библиотека</title>
<style>body{margin:16px;background:#fff;color:#222;font:16px/1.5 Arial}main{max-width:530px}h1{font-size:24px}button{position:relative;font:inherit;min-height:44px;border:1px solid #444;color:#222;background:#fff;padding:6px 12px;border-radius:10px}#row{position:relative;display:inline-block}#note{line-height:24px}#layer{position:absolute;inset:0;background:transparent}#meta{color:#43238d}</style>
<main><h1>'''+name+'''</h1><p id="meta">Издание № 8 · 2026</p>'''
   if test in ['clip-x','clip-y','contrast']:html+=f'<p id="note" data-vs-check data-vs-min-contrast="4.5" style="{token}">Подписка до 31 декабря</p>'
   if test=='name':html+='<button id="pick" '+token+'><svg width="20" height="20" aria-hidden="true"><circle cx="10" cy="10" r="8"/></svg></button>'
   if test=='cover':html+='<div id="row"><button id="next">Подтвердить</button><div id="layer" style="'+token+'"></div></div>'
   if test in ['route','no-effect','reset']:html+='''<label>Фильтр <input id="query" value="маяк"></label><button id="open" '''+token+'''>Открыть № 2</button><output id="out"></output><button hidden id="back">Назад</button>
<script>const el=id=>document.getElementById(id);el('open').onclick=e=>{if(e.target.dataset.effect==='noop')return;el('out').textContent='Документ '+(e.target.dataset.go||'2');el('back').hidden=false};el('back').onclick=()=>{el('out').textContent='';el('back').hidden=true;if(el('open').dataset.reset==='yes')el('query').value=''}</script>'''
   html+='</main></html>'
   cases.append((test,faulty,w,h,want,bad,good,html))
random.Random(2712).shuffle(cases)
results=[]
with sync_playwright() as pw:
 br=pw.chromium.launch(executable_path=os.environ.get('CHROME'))
 page=br.new_page()
 def observe(path,w,h):
  page.set_viewport_size(dict(width=w,height=h));page.goto(path.as_uri());page.evaluate("document.fonts.ready")
  out=page.evaluate(probe)
  flags=[f['kind'] for f in out['issues']]
  if page.locator('#open').count():
   page.locator('#open').click()
   effect=page.locator('#out').text_content()
   if not effect:flags.append('no-effect')
   elif effect!='Документ 2':flags.append('wrong-object')
   if effect:
    page.locator('#back').click()
    if page.locator('#query').input_value()!='маяк':flags.append('state-lost')
  return flags,page.locator('#meta').inner_text(),page.locator('h1').inner_text(),page.evaluate('document.documentElement.scrollWidth <= innerWidth')
 for n,(test,faulty,w,h,want,bad,good,html) in enumerate(cases):
  a=Q/f'{n:03}.html';a.write_text(html)
  before=observe(a,w,h)
  row=dict(id=a.name,width=w,test=test,expected=[want] if faulty else [],found=before[0],source_unchanged=a.read_text()==html)
  if want in before[0] and faulty:
   assert html.count(bad)==1
   b=Q/f'{n:03}-fix.html';b.write_text(html.replace(bad,good))
   after=observe(b,w,h)
   row.update(after=after[0],preserved=before[1:3]==after[1:3],fits=after[3])
  results.append(row)
 br.close()
(Q/'results.json').write_text(json.dumps(results,indent=2))
badrows=[x for x in results if x['expected']!=x['found'] or not x['source_unchanged'] or x.get('after') or not x.get('preserved',True) or not x.get('fits',True)]
print(len(results),sum('after' in x for x in results),len(badrows),badrows[:2])
assert not badrows
