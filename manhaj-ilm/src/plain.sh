set -e
# نسخة Word البسيطة: تُبنى مرتين ليأخذ الفهرس أرقام الصفحات الفعلية
K=$(ls -d ~/.claude/skills/synced/*/docx/scripts/office)
for i in 1 2; do python3 m9.py; (cd build; zip -d 9-manhaj.docx '*/' >/dev/null || true; python3 $K/soffice.py --headless --convert-to pdf 9-manhaj.docx >/dev/null 2>&1)
python3 -c "
from pypdf import PdfReader;import json
r=PdfReader('build/9-manhaj.pdf');L=[a.get_object() for p in r.pages[:1] for a in p.get('/Annots',[])]
D=r.named_destinations;ids=['goals','salaf','d1','d2','d3'];P={}
import re
import m1
from docx import Document
T={p.style.name=='Heading 1' and p.text for p in Document('build/9-manhaj.docx').paragraphs}
def pg(o): return r.get_destination_page_number(o) if o else None
V=[]
for a in L:
    x=a.get('/Dest') or a.get('/A',{}).get('/D'); x=x.get_object() if hasattr(x,'get_object') else x
    if x is None: continue
    n=next(i for i,p in enumerate(r.pages) if p.indirect_reference==(D[x].page if isinstance(x,str) else x[0]))+1
    if n not in V: V.append(n)
print(V); assert len(V)==5; json.dump(dict(zip(ids,sorted(V))),open('build/m9_pages.json','w'))"
done
python3 $K/validate.py build/9-manhaj.docx
python3 - <<'P'
import m1,re,collections
from docx import Document
from docx.oxml.ns import qn
from lxml import html as LH
d=Document('build/9-manhaj.docx'); W=qn('w:t'); n=lambda s:re.sub(r'\s+','',s)
full=n(''.join(t.text or '' for t in d.element.body.iter(W))); miss=[]
for i,p in enumerate(m1.P):
    for t in LH.fragment_fromstring(p[2],create_parent='div').itertext():
        if n(t) and n(t) not in full: miss.append((p[0],t))
print('غير موجود:',miss)
s=collections.Counter(re.findall(r'href="(https[^"]+)"',''.join(p[2] for p in m1.P).replace('&amp;','&')))
print('روابط',s==collections.Counter(d.part.rels[h.get(qn('r:id'))].target_ref for h in d.element.body.iter(qn('w:hyperlink')) if h.get(qn('r:id'))),sum(s.values()))
print('عريض مباشر:',len(list(d.element.body.iter(qn('w:b')))),'صور:',len(list(d.element.body.iter(qn('w:drawing')))),'جداول:',len(d.tables))
P
cp build/9-manhaj.docx "../١- المنهج التربوي - علم يثمر عملا (نص بسيط).docx"
