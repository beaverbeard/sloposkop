"""Recount the data and verify the release without a network connection."""
from pathlib import Path
from collections import Counter, defaultdict
from urllib.parse import unquote,urlsplit
import argparse,zipfile,json,re,csv,subprocess,sys

root=Path(__file__).resolve().parents[1]
subprocess.run([sys.executable, '-B', str(root/'tools/corpus.py')], check=True)
skill=root/'.claude/skills/sloposkop'
docs=root/'docs'
def readrows(path):return list(map(json.loads,path.read_text().splitlines()))
with (root/'research/sources.csv').open() as f: rows=list(csv.DictReader(f))
assert len(rows)==len({r['id'] for r in rows})==1924
freq=Counter(r['work'] for r in rows)
assert len(freq)==1566 and sum(n>1 for n in freq.values())==209
assert Counter(r['role'] for r in rows)=={'core':939,'context':985}
assert sum(r['lang']=='ru' for r in rows)==13
groups=defaultdict(set)
for x in rows:
    assert x['work'] not in groups[x['group']] and urlsplit(x['url']).scheme in ['http','https']
    groups[x['group']].add(x['work'])
assert len(groups)==17 and min(map(len,groups.values()))>=100
print('Group / works / core / RU / cards')
cards=readrows(skill/'references/cards.jsonl')
assert len(cards)==len({x['id'] for x in cards})==576
assert Counter(x['level'] for x in cards)==dict(D=326,P=36,S=171,H=43)
for g in sorted(groups):
    part=[x for x in rows if x['group']==g]
    print(g,len(part),sum(x['role']=='core' for x in part),sum(x['lang']=='ru' for x in part),sum(x['id'].startswith(g+':') for x in cards))
codes={r for x in cards for r in x['rules']}
def codes_in(pattern):
    return set(re.findall(pattern,'\n'.join(p.read_text() for p in (skill/'references').glob('*.md'))))
assert len(codes)==40 and codes==codes_in(r'### ([A-Z]\d+) ·')==codes_in(r'- \*\*([A-Z]\d+)\*\*')
assert all(c['sources'] and c['rules'] for c in cards)
queries=[sys.executable,str(skill/'scripts/lookup.py'),'D1','--limit','2']
assert len(json.loads(subprocess.check_output(queries))['cards'])==2
ex=docs/'examples'
data=json.loads((ex/'cases.json').read_text())
assert len(data)==len({x['file'] for x in data})==50
for f in ['index.html','en.html']:
    html=(docs/f).read_text()
    assert html.count('<section ')==50 and html.count('<figure>')==100
    for x in data:
        assert set(x['rule'].split(' · '))<=codes
        assert 'id="'+x['id']+'"' in html
        assert (ex/x['file']).exists() and (ex/'previews'/Path(x['file']).with_suffix('.webp')).exists()
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--archive', type=Path, default=docs/'downloads/sloposkop.zip')
with zipfile.ZipFile(parser.parse_args().archive) as z:
    expected={'sloposkop/LICENSE'} | {'sloposkop/'+p.relative_to(skill).as_posix()
        for p in skill.rglob('*') if p.is_file() and p.suffix in ('','.md','.jsonl','.yaml','.js','.py')}
    assert set(z.namelist()) == expected and len(z.namelist()) == len(expected)
    assert z.testzip() is None
    for f in z.namelist():
        path=Path(f).relative_to('sloposkop')
        assert z.read(f)==((root if str(path)=='LICENSE' else skill)/path).read_bytes()
for p in root.rglob('*.md'):
    if '.git' in p.parts:continue
    for href in re.findall(r'\]\(([^)]+)\)|(?:src|srcset)="([^"]+)"',p.read_text()):
        u=urlsplit(''.join(href))
        if not u.scheme and u.path:assert (p.parent/unquote(u.path)).exists(),(p,href)
print('First review: 1,924 entries, 1,566 works, 576 cards. 40 checks, 50 original pairs, ZIP and local links OK')
