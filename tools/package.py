"""Build the standalone, bilingual skill. Python 3.10+."""
from pathlib import Path
import argparse
import subprocess
import sys
import zipfile

root=Path(__file__).resolve().parents[1]
subprocess.run([sys.executable, '-B', str(root/'tools/corpus.py')], check=True)
src=root/'.claude/skills/sloposkop'
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--out', type=Path, default=root/'docs/downloads/sloposkop.zip')
target = parser.parse_args().out
target.parent.mkdir(parents=True, exist_ok=True)
with zipfile.ZipFile(target,'w') as archive:
    for p in [root/'LICENSE',*sorted(src.rglob('*'))]:
        if not p.is_file() or p.suffix not in ('','.md','.jsonl','.yaml','.js','.py'):continue
        rel=p.relative_to(src) if p!=root/'LICENSE' else Path('LICENSE')
        info=zipfile.ZipInfo('sloposkop/'+rel.as_posix(),(2026,12,27,0,0,0))
        info.external_attr=0o100644<<16
        archive.writestr(info,p.read_bytes(),compress_type=zipfile.ZIP_DEFLATED)
print(target.name,target.stat().st_size)
