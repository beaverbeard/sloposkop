"""Build the English gallery from the Russian layout. Requires Beautiful Soup."""
from pathlib import Path
import json,re
from bs4 import BeautifulSoup
root=Path(__file__).resolve().parents[1]
docs=root/'docs'
s=BeautifulSoup((docs/'index.html').read_text(),'html.parser')
s.html['lang']='en'
s.title.string='Sloposkop · 50 before-and-after examples'
s.select_one('[property="og:title"]')['content']=s.title.string
s.select_one('[property="og:url"]')['content']+='en.html'
s.select_one('[property="og:image"]')['content']='https://beaverbeard.github.io/sloposkop/social-en.png'
s.select_one('[property="og:image:alt"]')['content']='Sloposkop'
s.find('meta',attrs={'name':'description'})['content']='Review websites, graphics, packaging and slides with 50 illustrated design corrections.'
s.select_one('.brand').contents[-1].replace_with('Sloposkop')
toggle=s.select_one('a[href="en.html"]')
toggle.string='Русский'
toggle['href']='index.html'
s.h1.contents[0].replace_with('Before ')
s.h1.contents[-1].replace_with(' After')
s.header.p.string='50 design examples. Compare the two versions and expand “How to fix it” to see what to change and what to keep. The original artwork uses Russian text.'
newsletter = s.select_one('.newsletter')
newsletter.h2.string = 'The riidaktor newsletter'
newsletter.p.string = 'In riidaktor, our Russian-language newsletter, we explore how to write and edit with AI. Learn to give agents clearer briefs, retain your own voice, and check facts.'
newsletter.a.string = 'Subscribe to the newsletter →'
s.select_one('.filters')['aria-label']='Category'
for l,v in zip(s.select('label'),['All','Web & apps','Illustrations','Data & diagrams','Type & branding','Slides'],strict=True):
    l.contents[1].replace_with(v+' ')
s.nav.summary.string='Jump to an example'
s.footer.p.string='Fictional projects and data. Both versions were created to demonstrate the checks. Controls inside the images are static.'
s.footer.a.string='Back to top ↑'
md=['[Русский](README.md) · [English](README.en.md)','# Sloposkop · 50 examples',s.header.p.string,s.footer.p.string]
cases=json.loads((docs/'examples/cases.json').read_text())
for i,(section,item,row,link) in enumerate(zip(s.select('section'),cases,(root/'tools/captions.txt').read_text().splitlines(),s.select('nav a'),strict=True),1):
    title,brief,before,after,fix=row.split('|')
    link.string=f'{i:02}　{title}'
    section.h2.contents[-1].replace_with(title)
    section.a['aria-label']=f'Link to example {i}'
    section.p.string=brief
    for fig,key,desc in zip(section.select('figure'),['Before','After'],[before,after],strict=True):
        fig.span.string=key
        fig.div['aria-label']=desc
        fig.figcaption.string=desc
    section.summary.string='How to fix it'
    section.details.p.string=fix
    section.select_one('.big').string='Open PNG ↗'
    section.select_one('.totop').string='Categories ↑'
    md.extend([f'## {i:02} · {title}',brief,f'![{before} {after}]({item["file"]})',f'**Before** · {before}<br>\n**After** · {after}',f'<details>\n<summary>How to fix it · {item["rule"]}</summary>\n\n{fix}\n\n</details>'])
assert not re.search('[а-яА-Я]', s.header.get_text().replace('Русский',''))
(docs/'en.html').write_text(str(s))
(docs/'examples/README.en.md').write_text('\n\n'.join(md)+'\n')
