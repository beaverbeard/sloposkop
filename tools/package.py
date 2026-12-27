"""Build the standalone, bilingual skill. Python 3.10+."""
from pathlib import Path
import zipfile

root=Path(__file__).resolve().parents[1]
src=root/'.claude/skills/sloposkop'
target=root/'docs/downloads/sloposkop.zip'
target.parent.mkdir(exist_ok=True)
with zipfile.ZipFile(target,'w') as archive:
    for p in [root/'LICENSE',*sorted(src.rglob('*'))]:
        if not p.is_file() or p.suffix not in ('','.md','.jsonl','.yaml','.js','.py'):continue
        rel=p.relative_to(src) if p!=root/'LICENSE' else Path('LICENSE')
        info=zipfile.ZipInfo('sloposkop/'+rel.as_posix(),(2026,12,27,0,0,0))
        info.external_attr=0o100644<<16
        archive.writestr(info,p.read_bytes(),compress_type=zipfile.ZIP_DEFLATED)
print(target.name,target.stat().st_size)
