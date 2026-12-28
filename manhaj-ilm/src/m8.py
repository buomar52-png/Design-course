# تحويل الملف الأول (m1.py) إلى Word قابل للتحرير بنفس الصفحات والتصميم.
# يحتاج: python-docx وlxml وfonttools، وصور docx_assets.js، وخط IBM Plex Sans Arabic في ttf/
import m1, copy, re, sys, uuid, json, os
from engine import ar
from lxml import html as LH, etree
import docx
from docx.shared import Emu
from docx.opc.part import Part
from docx.opc.packuri import PackURI
NS='xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing" xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture"'
F='IBM Plex Sans Arabic'
N,G,GD,GL,T,LG='0B1F3F','C9A24B','80590B','F7EFDC','1C2B45','EBD9AD'
CW=6030                       # عرض المتن (تويب)
SC=json.load(open('m8_scale.json')) if os.path.exists('m8_scale.json') else {}
esc=lambda s:s.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;').replace('"','&quot;')
d=docx.Document(); body=d.element.body
for e in list(body):
    if not e.tag.endswith('sectPr'): body.remove(e)
part=d.part; Z=1.0; _id=[100]
def nid(): _id[0]+=1; return _id[0]
tw=lambda px:round(px*15)
# ── النص
def rpr(sz,color=T,b=False,shd=None,u=False):
    s=max(2,round(sz*1.5*Z))
    return (f'<w:rPr><w:rFonts w:ascii="{F}" w:hAnsi="{F}" w:cs="{F}" w:eastAsia="{F}"/>'+('<w:b/><w:bCs/>' if b else '<w:b w:val="0"/><w:bCs w:val="0"/>')
     +f'<w:color w:val="{color}"/><w:sz w:val="{s}"/><w:szCs w:val="{s}"/>'+(f'<w:u w:val="single" w:color="{G}"/>' if u else '')
     +(f'<w:shd w:val="clear" w:color="auto" w:fill="{shd}"/>' if shd else '')+'<w:rtl/></w:rPr>')
def R(t,sz,color=T,b=False,**k): return f'<w:r>{rpr(sz,color,b,**k)}<w:t xml:space="preserve">{esc(t)}</w:t></w:r>' if t else ''
def link(inner,href):
    if href[0]=='#': return f'<w:hyperlink w:anchor="{href[1:]}" w:history="1">{inner}</w:hyperlink>'
    i=part.relate_to(href,'http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink',is_external=True)
    return f'<w:hyperlink r:id="{i}" w:history="1">{inner}</w:hyperlink>'
def para(runs,sz=15.5,lh=1.55,jc='',before=0,after=0,ind='',style='',extra='',exact=True):
    L=round(sz*lh*15*Z)
    return (f'<w:p><w:pPr>'+(f'<w:pStyle w:val="{style}"/>' if style else '')+extra+'<w:bidi/>'
     +f'<w:spacing w:before="{tw(before)}" w:after="{tw(after)}" w:line="{L}" w:lineRule="{"exact" if exact else "atLeast"}"/>'
     +ind+(f'<w:jc w:val="{jc}"/>' if jc else '')+f'</w:pPr>{runs}</w:p>')
def gap(px): return f'<w:p><w:pPr><w:bidi/><w:spacing w:before="0" w:after="0" w:line="{max(20,tw(px))}" w:lineRule="exact"/><w:rPr><w:sz w:val="2"/><w:szCs w:val="2"/></w:rPr></w:pPr></w:p>'
def inl(el,sz,color=T,b=False,qc=N,qb=True,pc=GD):
    "عناصر السطر الواحد"
    o=R(el.text or '',sz,color,b)
    for x in el:
        cl=x.get('class') or ''; t=x.tag
        if t=='svg': pass
        elif t=='br': o+='<w:r><w:br/></w:r>'
        elif t=='a': o+=link(R(x.text.replace(' ','\u00a0'),12,pc,True,u=True),x.get('href'))
        elif cl=='q': o+=inl(x,sz,qc,qb,qc)
        elif cl=='aya': o+=inl(x,sz,qc,True,qc)
        elif cl=='ref': o+=inl(x,12.5,'4B5B77')
        elif t=='b': o+=inl(x,sz,(GD if el.getparent() is not None and (el.getparent().get('class') or '')=='rk' else color),True,qc)
        else: o+=inl(x,sz,color,b,qc)
        o+=R(x.tail or '',sz,color,b)
    return o
# ── الصور
def rid(f,p=None):
    i,_=(p or part).get_or_add_image(f'build/dx/{f}.png'); return i
def picx(r,w,hh,anchor=False):
    n=nid(); cx,cy=round(w*9525),round(hh*9525)
    g=f'<a:graphic><a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture"><pic:pic><pic:nvPicPr><pic:cNvPr id="{n}" name="img{n}"/><pic:cNvPicPr/></pic:nvPicPr><pic:blipFill><a:blip r:embed="{r}"/><a:stretch><a:fillRect/></a:stretch></pic:blipFill><pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr></pic:pic></a:graphicData></a:graphic>'
    dp=f'<wp:docPr id="{n}" name="زخرفة {n}" descr=""/>'
    if anchor: return f'<w:r><w:drawing><wp:anchor distT="0" distB="0" distL="0" distR="0" simplePos="0" relativeHeight="1" behindDoc="1" locked="1" layoutInCell="1" allowOverlap="1"><wp:simplePos x="0" y="0"/><wp:positionH relativeFrom="page"><wp:posOffset>0</wp:posOffset></wp:positionH><wp:positionV relativeFrom="page"><wp:posOffset>0</wp:posOffset></wp:positionV><wp:extent cx="{cx}" cy="{cy}"/><wp:effectExtent l="0" t="0" r="0" b="0"/><wp:wrapNone/>{dp}<wp:cNvGraphicFramePr/>{g}</wp:anchor></w:drawing></w:r>'
    return f'<w:r><w:drawing><wp:inline distT="0" distB="0" distL="0" distR="0"><wp:extent cx="{cx}" cy="{cy}"/>{dp}<wp:cNvGraphicFramePr/>{g}</wp:inline></w:drawing></w:r>'
def icon(name,px,col='g',jc='center'): return para(picx(rid(f'{name}-{col}'),px,px),px*.6,1,jc,exact=False)
def ico(el): return el.find('.//use').get('href')[1:]
# ── الجداول: cell=(عرض، محتوى، تعبئة، هوامش(أعلى،يمين،أسفل،يسار)، محاذاة رأسية، حدود)
def bd(**k): return '<w:tcBorders>'+''.join(f'<w:{s} w:val="single" w:sz="{k[s][0]}" w:space="0" w:color="{k[s][1]}"/>' for s in('top','left','bottom','right') if s in k)+'</w:tcBorders>'
def cell(w,content,fill='',m=(5,12,5,12),va='center',b='',span=1):
    return (f'<w:tc><w:tcPr><w:tcW w:w="{w}" w:type="dxa"/>'+(f'<w:gridSpan w:val="{span}"/>' if span>1 else '')+(b or (bd(left=(4,fill),right=(4,fill)) if fill else ''))+(f'<w:shd w:val="clear" w:color="auto" w:fill="{fill}"/>' if fill else '')
     +f'<w:tcMar><w:top w:w="{tw(m[0])}" w:type="dxa"/><w:left w:w="{tw(m[3])}" w:type="dxa"/><w:bottom w:w="{tw(m[2])}" w:type="dxa"/><w:right w:w="{tw(m[1])}" w:type="dxa"/></w:tcMar><w:vAlign w:val="{va}"/></w:tcPr>{content}</w:tc>')
def table(grid,rows,ind=0,pos='',height=0,borders='',keep=True):
    W=sum(grid)
    return (f'<w:tbl><w:tblPr>{pos}<w:bidiVisual/><w:tblW w:w="{W}" w:type="dxa"/>'+('' if pos else f'<w:tblInd w:w="{ind}" w:type="dxa"/>')+borders+'<w:tblLayout w:type="fixed"/><w:tblCellMar><w:left w:w="0" w:type="dxa"/><w:right w:w="0" w:type="dxa"/></w:tblCellMar></w:tblPr><w:tblGrid>'
     +''.join(f'<w:gridCol w:w="{g}"/>' for g in grid)+'</w:tblGrid>'
     +''.join('<w:tr><w:trPr>'+('<w:cantSplit/>' if keep else '')+(f'<w:trHeight w:val="{height}" w:hRule="exact"/>' if height else '')+f'</w:trPr>{r}</w:tr>' for r in rows)+'</w:tbl>')
BAR=75
def bar(fill=G): return cell(BAR,gap(1),fill,(0,0,0,0))
# ── العناصر
def lis(ul,sz,color=T,pc=GD,qc=N):
    return ''.join(para(inl(x,sz,color,qc=qc,pc=pc),sz,after=4 if x is not ul[-1] else 0,extra='<w:numPr><w:ilvl w:val="0"/><w:numId w:val="77"/></w:numPr>') for x in ul)
def inner(els,sz,color=T,qc=N,pc=GD,g=4):
    o=[]
    for x in els:
        if x.tag=='p': o.append(para(inl(x,sz,color,qc=qc,pc=pc),sz,after=g))
        elif x.tag=='ul': o.append(lis(x,sz,color,pc,qc))
    return ''.join(o)
def idx(el):
    o=[]
    for a in el:
        h=a.get('href'); s,b=a.find('div'); 
        txt=para(link(R(s.text,12.5,LG),h),12.5,1.4)+para(link(R(b.text,17,'FFFFFF',True),h),17,1.45)
        o.append(table([BAR+15,700,CW-BAR-15-1300,600],[bar().replace(f'w:w="{BAR}"',f'w:w="{BAR+15}"',1)+cell(700,icon(ico(a),24),N,(8,6,8,6))+cell(CW-BAR-15-1300,txt,N,(9,4,9,4))+cell(600,para(link(R(a.find('em').text,17,G,True),h),17,1.4,'center'),N,(4,2,4,2))]))
    return gap(9).join(o)
def block(el):
    cl=(el.get('class') or '').split(); t=el.tag; k=cl[0] if cl else ''
    if t=='h1': return para(R(el.text,28,N,True),28,1.4,style='Heading1',extra=f'<w:keepNext/><w:pBdr><w:bottom w:val="single" w:sz="18" w:space="2" w:color="{G}"/></w:pBdr>',after=2)
    if t=='h2':
        n,s=el; return para(R(f'\u00a0{n.text}\u00a0',17.5,G,True,shd=N)+R(f'\u00a0{s.text}\u00a0',17.5,N,True,shd='F1E3BF'),17.5,1.6,style='Heading2',extra='<w:keepNext/>')
    if t=='p': return para(inl(el,15.5),15.5)
    if t=='ul': return lis(el,15.5)
    if k=='idx': return idx(el)
    if k=='hint': return para(picx(rid(ico(el)+'-d'),17,17)+R('  '+''.join(el.itertext()).strip(),13.5,GD,True),13.5,1.7,'center',exact=False)
    if k in('act','ask'):
        A=k=='act'; b=el.find('.//b'); dv=el.find('div'); col='FFFFFF' if A else T
        c1=para(R(b.text,15.5,'EBC977' if A else GD,True),15.5)
        ps=dv.findall('p'); c1+=inner(ps,15,col,'FFFFFF' if A else N,LG if A else GD,0) if ps else para(R((b.tail or '').strip(),15.5,col),15.5)
        f=N if A else GL
        return table([660,CW-660],[cell(660,icon(ico(el),27,'l' if A else 'd'),f,(9,10,6,3),'top')+cell(CW-660,c1,f,(7,3,8,13))])
    if k=='ayab':
        r=el.find('span')
        c1=para(R(el.text,18,'FFFFFF',True),18,1.75,'center')+para(R(r.text,12.5,LG),12.5,1.5,'center')
        return table([BAR,CW-BAR],[bar()+cell(CW-BAR,c1,N,(8,14,7,14))])
    if k=='qb':
        c1=''
        for x in el:
            y=x.get('class')
            if y=='who': c1+=para(R(x.text,14,GD,True),14)
            elif y=='qt': c1+=para(inl(x,15.5,N),15.5)
            elif y=='note': c1+=para(inl(x,12.5,'4B5B77'),12.5)
            elif y=='srcs': c1+=para(inl(x,12),12,1.6)
        e=(4,'DCCB9C'); return table([BAR,CW-BAR],[bar()+cell(CW-BAR,c1,'FFFFFF',(6,12,7,12),b=bd(top=e,left=e,bottom=e,right=e))])
    if k=='model':
        mh=el[0]; s,b=mh.find('div'); em=mh.find('em'); w3=1900; w1=560
        hd=cell(w1,icon('person',23),N,(4,8,4,2))+cell(CW-w1-w3,para(R(s.text,12,LG),12,1.35)+para(R(b.text,16.5,'FFFFFF',True),16.5,1.45),N,(4,3,4,2))+cell(w3,para(R('\u00a0'+em.text+'\u00a0\u200f',12,N,True,shd=G),12,1.6,'right'),N,(4,2,4,10))
        e=(8,N); return table([w1,CW-w1-w3,w3],[hd,cell(CW,inner(el[1:],15),'FFFFFF',(6,13,3,13),b=bd(left=e,bottom=e,right=e),span=3)])
    if k=='day':
        s,h1,p=el
        c1=para(R(s.text,15,G,True),15,1.5)+para(R(h1.text,30,'FFFFFF',True),30,1.4,style='Heading1')+para(R(p.text,14.5,'DCE4F1'),14.5,1.5)
        return table([6750],[cell(6750,c1,N,(12,24,12,24),b=bd(bottom=(24,G)))],ind=-360)
    if k=='time':
        w=CW//5; return table([w]*5,[''.join(cell(w,para(R(x[0].text,15,'FFFFFF',True),15,1.35,'center')+para(R(x[0].tail,12,'FFFFFF'),12,1.4,'center'),N if i%2==0 else '8A6416',(4,1,4,1),b=bd(left=(12,'FFFFFF'),right=(12,'FFFFFF'))) for i,x in enumerate(el))])
    if k=='goals':
        w=(CW-120)//2; e=(24,G); f=(4,'DCCB9C'); B=bd(top=e,bottom=f)
        c=[cell(w,para(R(x[0].text,15.5,N,True),15.5)+para(R(x[0].tail,14),14,1.5),'FFFFFF',(5,10,6,10),'top',B) for x in el]; sp=cell(120,gap(1),'',(0,0,0,0))
        return table([w,120,w],[c[0]+sp+c[1]])+gap(7)+table([w,120,w],[c[2]+sp+c[3]])
    if k=='six':
        w=CW//2; e=(10,N); B=bd(top=e,left=e,bottom=e,right=e); o=[]
        for i,x in enumerate(el):
            L=i==5; o.append(cell(w,para(R(x[0].text,14,G if L else GD,True),14,1.45,'center')+para(R(x[0].tail,14,'FFFFFF' if L else N,True),14,1.45,'center'),N if L else 'FFFFFF',(3,3,3,3),b=B))
        return table([w,w],[o[0]+o[1],o[2]+o[3],o[4]+o[5]])
    if k=='ranks':
        o=[]
        for x in el:
            n,dv=x; ls=[etree.Element('div')]   # تفصل <br> إلى فقرات
            o.append(cell(450,para(R(n.text,15,G,True,shd=N).replace('<w:t xml:space="preserve">','<w:t xml:space="preserve">\u00a0').replace('</w:t>','\u00a0</w:t>'),15,1.6),'',(0,0,6,0),'top')+cell(CW-450,para(inl(dv,15,qb=False),15,1.55),'',(0,2,6,0),'top'))
        return table([450,CW-450],o)
    raise SystemExit(f'عنصر غير معروف {t}.{k}')
NAVW=[964]*7; NAVW[3]=966
def nav(i):
    pid,kind,_,_,key=m1.P[i]; n=len(m1.P)
    items=[('#'+m1.P[i-1][0],'right','','السابق',False)]+[('#'+t,ic,l,s,k==key) for k,t,ic,l,s in m1.NAV]+[('#'+(m1.P[i+1][0] if i+1<n else 'cover'),'left','','التالي' if i+1<n else 'البداية',False)]
    o=''
    for j,(h,ic,l,s,on) in enumerate(items):
        c='0B1F3F' if on else 'DCE4F1'
        top=para(link(R(l,18,c,True),h),18,1.25,'center') if l else para(link(picx(rid(f'{ic}-{"n" if on else "w"}'),19,19),h),18,1.25,'center',exact=False)
        o+=cell(NAVW[j],top+para(link(R(s,10.5,c,on),h),10.5,1.5,'center'),G if on else N,(5,0,3,0),b=bd(top=(18,G)))
    return table(NAVW,[o],pos=f'<w:tblpPr w:leftFromText="0" w:rightFromText="0" w:vertAnchor="page" w:horzAnchor="page" w:tblpX="1" w:tblpY="{12000-900}"/><w:tblOverlap w:val="never"/>',height=900)
def push(x):
    for e in etree.fromstring(f'<x {NS}>{x}</x>'): body.insert(len(body)-1,e)
def bm(i): n=nid(); return f'<w:bookmarkStart w:id="{n}" w:name="{i}"/><w:bookmarkEnd w:id="{n}"/>'
def tiny(x='',px=1,brk=False,sect=''): return f'<w:p><w:pPr>{"<w:pageBreakBefore/>" if brk else ""}<w:bidi/><w:spacing w:before="0" w:after="0" w:line="{tw(px)}" w:lineRule="exact"/><w:rPr><w:sz w:val="2"/></w:rPr>{sect}</w:pPr>{x}</w:p>'
# ── أقسام المستند ورؤوس الصفحات
def header_part(sec,dark,i):
    from docx.opc.constants import RELATIONSHIP_TYPE as RT
    hp,rel=part.add_header_part()
    e=hp.element
    for x in list(e): e.remove(x)
    c=LG if dark else GD
    r=picx(rid('page-dark' if dark else 'page',hp),450,800,True)+R(sec,12,c,True)+'<w:r><w:tab/></w:r>'+R(f'{ar(i+1)} / {ar(len(m1.P))}',12,c,True)
    x=para(r,12,1.6,extra=f'<w:tabs><w:tab w:val="right" w:pos="{CW}"/></w:tabs>')
    for y in etree.fromstring(f'<x {NS}>{x}</x>'): e.append(y)
    return rel
def sect(sec=None,dark=False,i=0):
    ref=f'<w:headerReference w:type="default" r:id="{header_part(sec,dark,i)}"/>' if sec else f'<w:headerReference w:type="default" r:id="{EMPTY}"/>'
    SL=int(os.environ.get('SLACK',0)); m=(570,360,900+SL,360)
    return f'<w:sectPr>{ref}<w:type w:val="nextPage"/><w:pgSz w:w="6750" w:h="12000"/><w:pgMar w:top="{m[0]}" w:right="{m[1]}" w:bottom="{m[2]}" w:left="{m[3]}" w:header="180" w:footer="0" w:gutter="0"/><w:pgNumType w:fmt="hindiNumbers"/><w:bidi/></w:sectPr>'
hp,EMPTY=part.add_header_part()
# الغلاف
st=lambda r,sz,lh,**k:para(r,sz,lh,'center',**k)
push(tiny(bm('cover')+picx(rid('cover'),450,800,True),318)
 +st(R('علمٌ',84,G,True),84,1.3,style='Title')+st(R('يثمر عملًا',66,'FFFFFF',True),66,1.4,style='Title')+gap(16)
 +table([3300],[cell(3300,st(R('المنهج التربوي',22,N,True),22,1.5),G,(3,6,6,6))],ind=(CW-3300)//2)+gap(12)
 +st(R('ثلاثة أيام مع السلف في طلب العلم والعمل به',16,'E9EEF7'),16,1.75)+st(R('مخيم الشباب · ١٦ – ١٨ سنة',16,'E9EEF7'),16,1.75)+tiny(sect=sect()))
pages=m1.P[1:]
for i,(pid,kind,h,sec,key) in enumerate(pages,1):
    Z=SC.get(pid,1.0); els=LH.fragment_fromstring(h,create_parent='div')
    dark=kind=='dayp'
    o=tiny(bm(pid))+nav(i)+tiny()
    prev=''
    for j,el in enumerate(els):
        o+=block(el)+(gap(8*Z) if j<len(els)-1 else '')
    if i<len(pages): o+=tiny(sect=sect(sec,dark,i))
    else:
        o+=tiny(); last=sect(sec,dark,i)
    push(o)
body.remove(body[-1]); body.append(etree.fromstring(f'<x {NS}>{last}</x>')[0])
# ── الأنماط والترقيم والخط المضمّن
W='{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
st=d.styles.element
for sid,sz,col in(('Heading1',42,N),('Heading2',26,N),('Title',72,G),('Normal',23,T)):
    s=[x for x in st if x.get(W+'styleId')==sid][0]
    for t in('pPr','rPr'):
        for x in s.findall(W+t): s.remove(x)
    out={'Heading1':0,'Heading2':1}.get(sid)
    ppr='<w:pPr>'+('<w:keepNext/>' if out is not None else '')+'<w:bidi/><w:spacing w:before="0" w:after="0"/>'+(f'<w:outlineLvl w:val="{out}"/>' if out is not None else '')+'</w:pPr>'
    b='<w:b/><w:bCs/>' if sid!='Normal' else ''
    for x in etree.fromstring(f'<x {NS}>{ppr}<w:rPr><w:rFonts w:ascii="{F}" w:hAnsi="{F}" w:cs="{F}" w:eastAsia="{F}"/>{b}<w:color w:val="{col}"/><w:sz w:val="{sz}"/><w:szCs w:val="{sz}"/><w:lang w:val="ar-SA" w:bidi="ar-SA"/></w:rPr></x>'): s.append(x)
nm=part.numbering_part.element
for x in etree.fromstring(f'<x {NS}><w:abstractNum w:abstractNumId="77"><w:multiLevelType w:val="hybridMultilevel"/><w:lvl w:ilvl="0"><w:start w:val="1"/><w:numFmt w:val="bullet"/><w:lvlText w:val="◆"/><w:lvlJc w:val="left"/><w:pPr><w:ind w:left="330" w:hanging="240"/></w:pPr><w:rPr><w:rFonts w:ascii="Segoe UI Symbol" w:hAnsi="Segoe UI Symbol" w:cs="Segoe UI Symbol" w:hint="default"/><w:color w:val="{G}"/><w:sz w:val="16"/><w:szCs w:val="16"/></w:rPr></w:lvl></w:abstractNum></x>'): nm.insert(0,x)
nm.append(etree.fromstring(f'<x {NS}><w:num w:numId="77"><w:abstractNumId w:val="77"/></w:num></x>')[0])
ftp=[r.target_part for r in part.rels.values() if r.reltype.endswith('/fontTable')][0]
emb=''
for w,t in(('Regular','embedRegular'),('Bold','embedBold')):
    g=str(uuid.uuid5(uuid.NAMESPACE_DNS,'plex-'+w)).upper(); key=bytes.fromhex(g.replace('-',''))[::-1]
    raw=bytearray(open(f'ttf/IBMPlexSansArabic-{w}.ttf','rb').read())
    for i in range(32): raw[i]^=key[i%16]
    fp=Part(PackURI(f'/word/fonts/plex{w}.odttf'),'application/vnd.openxmlformats-officedocument.obfuscatedFont',bytes(raw),part.package)
    r=ftp.relate_to(fp,'http://schemas.openxmlformats.org/officeDocument/2006/relationships/font')
    emb+=f'<w:{t} r:id="{r}" w:fontKey="{{{g}}}"/>'
root=etree.fromstring(ftp.blob)
root.append(etree.fromstring(f'<x {NS}><w:font w:name="{F}"><w:charset w:val="B2"/><w:family w:val="swiss"/><w:pitch w:val="variable"/>{emb}</w:font></x>')[0])
ftp._blob=etree.tostring(root,xml_declaration=True,encoding='UTF-8',standalone=True)
se=d.settings.element; z=etree.fromstring(f'<x {NS}><w:embedTrueTypeFonts/></x>')[0]
zoom=se.find(W+'zoom'); se.insert(list(se).index(zoom)+1 if zoom is not None else 0,z)
if zoom is not None: zoom.set(W+'percent','100')
cp=d.core_properties; cp.title='المنهج التربوي – علمٌ يثمر عملًا'; cp.author=''; cp.comments=''; cp.language='ar'
d.save('build/8-manhaj.docx')
