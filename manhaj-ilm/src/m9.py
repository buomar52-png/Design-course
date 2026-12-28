# نسخة Word بسيطة من الملف الأول: بلا تصميم، العناوين الرئيسة عريضة وما سواها عادي
import m1, uuid, sys, json, os
from lxml import html as LH, etree
import docx
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH as AL, WD_TAB_ALIGNMENT as TA, WD_TAB_LEADER as TL
from docx.oxml import OxmlElement as E
from docx.oxml.ns import qn
from docx.opc.part import Part
from docx.opc.packuri import PackURI
F='IBM Plex Sans Arabic'; PG=json.load(open('build/m9_pages.json')) if os.path.exists('build/m9_pages.json') else {}
d=docx.Document(); s=d.sections[0]
s.page_width,s.page_height=Cm(21),Cm(29.7); s.left_margin=s.right_margin=s.top_margin=s.bottom_margin=Cm(2.2)
s._sectPr.find(qn('w:docGrid')).addprevious(E('w:bidi'))
def el(t,**k):
    e=E(t)
    for a,v in k.items(): e.set(qn('w:'+a),v)
    return e
def style(n,sz,bold,before,after,line=1.2):
    st=d.styles[n]; r=st.element.get_or_add_rPr()
    for x in list(r): r.remove(x)
    st.font.size=Pt(sz); st.font.color.rgb=RGBColor(0,0,0)
    r.insert(0,el('w:rFonts',ascii=F,hAnsi=F,cs=F,eastAsia=F))
    st.font.bold=bold; r.find(qn('w:b')).addnext(el('w:bCs',val='1' if bold else '0'))
    r.find(qn('w:sz')).addnext(el('w:szCs',val=str(sz*2)))
    r.append(el('w:lang',val='ar-SA',bidi='ar-SA'))
    p=st.paragraph_format; p.space_before,p.space_after,p.line_spacing=Pt(before),Pt(after),line
    pp=st.element.get_or_add_pPr()
    for x in pp.findall(qn('w:pBdr'))+pp.findall(qn('w:contextualSpacing')): pp.remove(x)
    pp.find(qn('w:spacing')).addprevious(el('w:bidi'))
    if bold: p.keep_with_next=True
style('Normal',12,False,0,6); style('Title',22,True,0,6); style('Heading 1',18,True,0,8); style('Heading 2',14,True,14,6); style('List Bullet',12,False,0,4)
n=[100]
def run(p,t,parent=None,u=False):
    if not t: return
    r=p.add_run(t); r._r.get_or_add_rPr().append(E('w:rtl'))
    if u: r.underline=True
    if parent is not None: parent.append(r._r)
def link(p,t,href):
    h=E('w:hyperlink')
    if href[0]=='#': h.set(qn('w:anchor'),href[1:])
    else: h.set(qn('r:id'),d.part.relate_to(href,'http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink',is_external=True))
    h.set(qn('w:history'),'1'); p._p.append(h); run(p,t,h,href[0]!='#')
def para(st='Normal'): return d.add_paragraph(style=st)
def inl(p,e,first=''):
    run(p,first+(e.text or ''))
    for x in e:
        if x.tag=='a': link(p,x.text.replace(' ','\u00a0'),x.get('href'))
        elif x.tag=='br': p.add_run().add_break()
        elif x.tag!='svg': inl(p,x)
        run(p,x.tail)
    return p
def line(*t,st='Normal'):
    p=para(st)
    for x in t: run(p,x)
    if t[-1]==':' or t[0][-1] in '؟:' and st=='Normal' and t[-1]=='': p.paragraph_format.keep_with_next=True
    return p
def mark(p,name):
    n[0]+=1; p._p.insert(1,el('w:bookmarkStart',id=str(n[0]),name=name)); p._p.append(el('w:bookmarkEnd',id=str(n[0])))
def field(p,code,val,parent=None):
    for k in ('begin',code,'separate',None,'end'):
        r=p.add_run(val if k is None else ''); r._r.get_or_add_rPr().append(E('w:rtl'))
        if k==code: i=E('w:instrText'); i.text=f' {code} '; i.set(qn('xml:space'),'preserve'); r._r.append(i)
        elif k: r._r.append(el('w:fldChar',fldCharType=k))
        if parent is not None: parent.append(r._r)
def block(e,pid):
    t=e.tag; k=(e.get('class') or '').split(' ')[0]; g=lambda q:e.find('.//'+q)
    if t=='h1':
        top=pid in('goals','salaf'); p=line(e.text,st='Heading 1' if top else 'Heading 2'); return p
    if t=='h2': return line(e[0].text,'. ',e[1].text,st='Heading 2')
    if t=='p': return inl(para(),e)
    if t=='ul':
        for x in e: inl(para('List Bullet'),x)
    elif k=='day':
        p=line(e[0].text,': ',e[1].text,st='Heading 1'); line(e[2].text); return p
    elif k=='time': line('، '.join(f'{x[0].text} {x[0].tail}' for x in e))
    elif k in('act','ask'):
        b=g('b'); ps=e.findall('.//p')
        line(b.text,'' if b.text[-1] in '؟:' else ':')
        if ps: [inl(para(),x) for x in ps]
        else: line(b.tail.strip())
    elif k=='ayab':
        p=para(); run(p,e.text.strip()+' '); run(p,'['+e[0].text.strip()+']')
    elif k=='qb':
        for x in e:
            if x.get('class')=='who': line(x.text,'' if x.text[-1] in '؟:' else ':')
            elif x.get('class')=='srcs': run(q,' '); inl(q,x)   # المصدر بعد النص المنقول لا بعد الشرح
            elif x.get('class')=='qt': q=inl(para(),x)
            else: inl(para(),x)
    elif k=='model':
        sm,b=e[0].find('div'); line(f'{b.text} ({sm.text}): {e[0].find("em").text}')._p.get_or_add_pPr(); d.paragraphs[-1].paragraph_format.space_before=Pt(8); d.paragraphs[-1].paragraph_format.keep_with_next=True
        for x in e[1:]: inl(para(),x)
    elif k in('goals','six'):
        for x in e: line(x[0].text,': ',x[0].tail,st='List Bullet')
    elif k=='ranks':
        for x in e: inl(para(),x[1],x[0].text+'. ')
    else: raise SystemExit(f'؟ {t}.{k}')
# صفحة العنوان والفهرس
for t in LH.fragment_fromstring(m1.P[0][2],create_parent='div').iter('h1'): line(' '.join(' '.join(t.itertext()).split()),st='Title')
line('المنهج التربوي'); line('ثلاثة أيام مع السلف في طلب العلم والعمل به'); line('مخيم الشباب · ١٦ – ١٨ سنة')
line('فهرس الموضوعات',st='Heading 2')
for a in LH.fragment_fromstring(m1.P[1][2],create_parent='div').find_class('idx')[0]:
    sm,b=a.find('div'); h=a.get('href'); p=para(); p.paragraph_format.tab_stops.add_tab_stop(Cm(16.6),TA.RIGHT,TL.DOTS)
    link(p,f'{sm.text}: {b.text}',h); hl=p._p[-1]; r=p.add_run('\t'); hl.append(r._r); field(p,f'PAGEREF {h[1:]} \\h',str(PG.get(h[1:],'1')),hl)
for pid,_,h,_,_ in m1.P[2:]:
    first=True
    for e in LH.fragment_fromstring(h,create_parent='div'):
        a=len(d.paragraphs); block(e,pid)
        if first:
            p=d.paragraphs[a]; mark(p,pid); first=False
            if pid in('goals','salaf','d1','d2','d2r','d3'): p.paragraph_format.page_break_before=True
p=s.footer.paragraphs[0]; p.style=d.styles['Normal']; p.alignment=AL.CENTER; field(p,'PAGE','1')
# تضمين الخط
part=d.part; ft=[r.target_part for r in part.rels.values() if r.reltype.endswith('/fontTable')][0]; root=etree.fromstring(ft.blob); fo=el('w:font',name=F)
for t,v in(('charset','B2'),('family','swiss'),('pitch','variable')): fo.append(el('w:'+t,val=v))
for w in('Regular','Bold'):
    g=str(uuid.uuid5(uuid.NAMESPACE_DNS,'plex-'+w)).upper(); key=bytes.fromhex(g.replace('-',''))[::-1]; raw=bytearray(open(f'ttf/IBMPlexSansArabic-{w}.ttf','rb').read())
    for i in range(32): raw[i]^=key[i%16]
    x=el('w:embed'+w,fontKey='{'+g+'}'); x.set(qn('r:id'),ft.relate_to(Part(PackURI(f'/word/fonts/plex{w}.odttf'),'application/vnd.openxmlformats-officedocument.obfuscatedFont',bytes(raw),part.package),'http://schemas.openxmlformats.org/officeDocument/2006/relationships/font')); fo.append(x)
root.append(fo); ft._blob=etree.tostring(root,xml_declaration=True,encoding='UTF-8',standalone=True)
z=d.settings.element.find(qn('w:zoom')); z.set(qn('w:percent'),'100'); z.addnext(E('w:embedTrueTypeFonts'))
c=d.core_properties; c.title='المنهج التربوي – علمٌ يثمر عملًا'; c.author=c.comments=''
d.save('build/9-manhaj.docx')
