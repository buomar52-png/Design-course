# يقارن نص Word وروابطه بمصدر الملف الأول
import m1,re,zipfile,collections
from lxml import html as LH, etree
W='{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'; RI='{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id'
z=zipfile.ZipFile('build/8-manhaj.docx'); D=etree.fromstring(z.read('word/document.xml'))
rel={r.get('Id'):r.get('Target') for r in etree.fromstring(z.read('word/_rels/document.xml.rels'))}
n=lambda s:re.sub(r'[\s\u200f]+','',s)
def txt(e):
    o=[]
    def go(x):
        if x.tag==W+'tbl' and x.find(f'{W}tblPr/{W}tblpPr') is not None: return   # شريط التنقل
        if x.tag==W+'t': o.append(x.text or '')
        for c in x: go(c)
    go(e); return ''.join(o)
full=n(txt(D)); pos=0; miss=0
for p in m1.P:
    e=LH.fragment_fromstring(p[2],create_parent='div')
    for t in e.itertext():
        t=n(t)
        if not t: continue
        k=full.find(t,pos)
        if k<0 or k>pos+3: print('مفقود/مزاح:',p[0],t[:60],k-pos); miss+=1
        if k>=0: pos=k+len(t)
print('miss',miss,'remaining',repr(full[pos:][:80]),'len',len(full))
src=collections.Counter(re.findall(r'href="(https[^"]+)"',''.join(p[2] for p in m1.P).replace('&amp;','&')))
H=list(D.iter(W+'hyperlink')); ext=collections.Counter(rel[h.get(RI)] for h in H if h.get(RI)); an=[h.get(W+'anchor') for h in H if h.get(W+'anchor')]
bms={b.get(W+'name') for b in D.iter(W+'bookmarkStart')}
print('ext same',ext==src,sum(ext.values()),'internal',len(an),'broken',set(an)-bms)
ids=[x.get('id') for x in D.iter('{http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing}docPr')]; print('dup ids',len(ids)-len(set(ids)))
print([x for x in z.namelist() if 'font' in x])
