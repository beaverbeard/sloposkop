from pathlib import Path
import subprocess as sp,json
P=Path(__file__).resolve().parent
C=P.parent/'.claude/skills/sloposkop/scripts/compare.py'
T=P/'file-cases'
T.mkdir(exist_ok=True)
for name,amount,r in [('draft','42%',40),('fixed','24%',28.28427)]:
 (T/(name+'.svg')).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="360" height="160"><circle cx="70" cy="68" r="20" fill="#346"/><circle cx="210" cy="68" r="{r}" fill="#346"/><text x="60" y="130">20</text><text x="200" y="130">40</text></svg>')
 (T/(name+'.fodp')).write_text(f"""<?xml version="1.0" encoding="UTF-8"?>
<office:document xmlns:office="urn:oasis:names:tc:opendocument:xmlns:office:1.0" xmlns:style="urn:oasis:names:tc:opendocument:xmlns:style:1.0" xmlns:draw="urn:oasis:names:tc:opendocument:xmlns:drawing:1.0" xmlns:svg="urn:oasis:names:tc:opendocument:xmlns:svg-compatible:1.0" xmlns:text="urn:oasis:names:tc:opendocument:xmlns:text:1.0" office:version="1.2" office:mimetype="application/vnd.oasis.opendocument.presentation"><office:body><office:presentation><draw:page draw:name="A"><draw:frame svg:x="2cm" svg:y="2cm" svg:width="18cm" svg:height="3cm"><draw:text-box><text:p>Апрель — {amount}</text:p></draw:text-box></draw:frame></draw:page><draw:page draw:name="B"><draw:frame svg:x="2cm" svg:y="2cm" svg:width="18cm" svg:height="3cm"><draw:text-box><text:p>Май — 15%</text:p></draw:text-box></draw:frame></draw:page></office:presentation></office:body></office:document>""")
for ext,src in [('pptx','fodp'),('pdf','pptx')]:
 sp.run(['libreoffice','-env:UserInstallation='+(T/'lo').as_uri(),'--headless','--convert-to',ext,'--outdir',str(T),*[str(T/(n+'.'+src)) for n in ('draft','fixed')]],check=True,timeout=45)
for ext in ('svg','pptx','pdf'):
 r=json.loads(sp.check_output(['python3','-B',str(C),str(T/('draft.'+ext)),str(T/('fixed.'+ext))]))
 (T/(ext+'.json')).write_text(json.dumps(r,ensure_ascii=False,indent=2))
 print(ext,str(r['differences'])[:310])
 assert len(r['differences'])==1
 if ext!='svg':
  assert '42%' in str(r['differences']) and '24%' in str(r['differences']) and r['differences'][0]['where'].startswith('1/')
 else:assert '28.28427' in str(r['differences'])
