import base64,re,os
from sources import S,B,url
AR=str.maketrans('0123456789','٠١٢٣٤٥٦٧٨٩')
ar=lambda n:str(n).translate(AR)
QUOTES=[]   # (معرّف، نص) للمطابقة الآلية
AYAT=[]     # (نص، موضع)
USED={}
_T='خيرا علما طريقا شرفا قلوبا تكلفا صغيرا شيخا خالصا طلبا شرا أحدا مبادرة سبعا حديثا خشوعا كثيرا بحرا شهرا بيانا إيمانا جهلا يوما فضلا شيئا أرضا عملا سجدا كثيبا رجلا مالا مهانا بعيدا ضلالا سبقا وسيلة نصيحة يمينا خصوصا أربعا ليلا وضوءا حرصا عاملا عالما متعلما حجة إماما زادا نفعا صوابا وقائدا ميراثا شمالا مستنا أثلاثا أثرا كائنا مقتديا ثقة فقيها جميعا سببا'.split()
def tn(t):
    for w in _T:
        if not w.endswith('ا'): continue
        t=re.sub(r'(?<![\u0621-\u064a])((?:[وفبلك]|ال)?'+w[:-1]+r')ا(?![\u0621-\u064a\u064b])',r'\1ًا',t)
    return t
CUR='m'
def use(i): USED.setdefault(i,set()).add(CUR)
def ic(n): return f'<svg class="i" viewBox="0 0 24 24"><use href="#{n}"/></svg>'
def c(i,short=False):
    use(i); k,loc=S[i][0],S[i][1]
    return f'<a class="src" href="{url(i)}">{B[k]}، {loc}{ic("ext")}</a>'
def cs(*ids): return '<div class="srcs">'+''.join(c(i) for i in ids)+'</div>'
def q(i,t):
    "اقتباس داخل السطر"
    QUOTES.append((i,t)); return f'<span class="q">«{tn(t)}»</span>'
def aya(t,ref):
    AYAT.append((t,ref)); return f'<span class="aya">﴿{t}﴾</span> <span class="ref">[{ref}]</span>'
def ayab(t,ref):
    AYAT.append((t,ref)); return f'<div class="ayab">﴿{t}﴾<span class="ref">{ref}</span></div>'
def qb(i,who,t,note=''):
    "بطاقة اقتباس"
    QUOTES.append((i,t))
    return f'<div class="qb"><div class="who">{who}</div><div class="qt">«{tn(t)}»</div>{f"<div class=note>{note}</div>" if note else ""}{cs(i)}</div>'
def h(n,t): return f'<h2><b>{ar(n)}</b><span>{t}</span></h2>'
def p(*t): return ''.join(f'<p>{x}</p>' for x in t)
def ul(*t): return '<ul>'+''.join(f'<li>{x}</li>' for x in t)+'</ul>'
def ask(t,label='سؤال تفاعلي'): return f'<div class="ask">{ic("ask")}<div><b>{label}</b>{t}</div></div>'
def act(title,t,icon='act'): return f'<div class="act">{ic(icon)}<div><b>{title}</b>{t}</div></div>'
def model(kind,name,tag,body): return f'<div class="model"><div class="mh">{ic("person")}<div><small>{kind}</small><b>{name}</b></div><em>{tag}</em></div>{body}</div>'
def day(n,title,sub): return f'<div class="day"><small>{n}</small><h1>{title}</h1><p>{sub}</p></div>'
def head(t): return f'<h1 class="pt">{t}</h1>'
ICONS='''<svg width="0" height="0" style="position:absolute"><defs>
<symbol id="ext" viewBox="0 0 24 24"><path d="M14 4h6v6M20 4l-9 9M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"/></symbol>
<symbol id="home" viewBox="0 0 24 24"><path d="M4 11l8-7 8 7v8a1 1 0 0 1-1 1h-4v-6H9v6H5a1 1 0 0 1-1-1z"/></symbol>
<symbol id="list" viewBox="0 0 24 24"><path d="M9 6h11M9 12h11M9 18h11M4.5 6h.01M4.5 12h.01M4.5 18h.01"/></symbol>
<symbol id="right" viewBox="0 0 24 24"><path d="M9 5l7 7-7 7"/></symbol>
<symbol id="left" viewBox="0 0 24 24"><path d="M15 5l-7 7 7 7"/></symbol>
<symbol id="ask" viewBox="0 0 24 24"><path d="M4 5h16v11H11l-4 4v-4H4zM10 9a2 2 0 1 1 2.6 1.9c-.4.2-.6.5-.6 1M12 13.6h.01"/></symbol>
<symbol id="act" viewBox="0 0 24 24"><path d="M9 7a3 3 0 1 0 .01 0M17 8a2.4 2.4 0 1 0 .01 0M3 20c0-4 2.5-6 6-6s6 2 6 6M16 14c3 0 5 2 5 5"/></symbol>
<symbol id="task" viewBox="0 0 24 24"><path d="M5 4h14v16H5zM8.5 12l2.5 2.5 4.5-5"/></symbol>
<symbol id="person" viewBox="0 0 24 24"><path d="M12 6c2-3 7-3 9-2v14c-3-1-7-1-9 2-2-3-6-3-9-2V4c2-1 7-1 9 2zM12 6v14"/></symbol>
<symbol id="star" viewBox="0 0 24 24"><path d="M12 3l2.6 6.4L21 12l-6.4 2.6L12 21l-2.6-6.4L3 12l6.4-2.6z"/></symbol>
<symbol id="clock" viewBox="0 0 24 24"><path d="M12 3a9 9 0 1 0 .01 0M12 7v5l3 2"/></symbol>
<symbol id="book" viewBox="0 0 24 24"><path d="M5 4h12a2 2 0 0 1 2 2v14H7a2 2 0 0 1-2-2zM5 18a2 2 0 0 1 2-2h12M9 8h6"/></symbol>
<symbol id="tap" viewBox="0 0 24 24"><path d="M9 12V5a1.5 1.5 0 0 1 3 0v6l5 1.2c1.2.3 2 1.3 1.8 2.6L18 20h-7l-4-5c-.8-1 .6-2.400 1.600-1.600z"/></symbol>
</defs></svg>'''
# الشجرة: كتاب مفتوح تخرج منه شجرة مثمرة
def tree():
    import math,random; random.seed(7)
    s='<svg class="tree" viewBox="0 0 300 300"><g fill="none" stroke="#C9A24B" stroke-linecap="round">'
    s+='<path stroke-width="7" d="M150 252C150 215 146 190 150 150"/><path stroke-width="4.500" d="M149 200C128 184 108 176 92 150M150 186C172 172 190 162 206 138M150 160C140 136 132 116 128 84M150 156C160 132 168 112 176 78"/>'
    s+='<path stroke-width="3" d="M112 172C94 172 78 168 62 156M186 160C206 160 222 154 238 142M135 118C122 108 110 100 98 98M167 112C182 104 194 96 206 94"/></g>'
    leaves=[]
    for bx,by,r in [(92,146,30),(62,152,22),(206,134,30),(238,138,22),(128,82,30),(176,76,30),(98,96,24),(206,92,24),(150,56,26),(150,110,22)]:
        for k in range(9):
            a=random.uniform(0,2*math.pi); d=r*math.sqrt(random.uniform(.08,1)); leaves.append((bx+d*math.cos(a),by+d*math.sin(a),random.uniform(0,360)))
    for x,y,a in leaves:
        s+=f'<path transform="translate({x:.0f} {y:.0f}) rotate({a:.0f})" d="M0 0C4 -8 14 -9 19 -4C14 4 6 6 0 0Z" fill="{random.choice(["#fff","#E7D3A0","#C9A24B","#DDBE76"])}" opacity="{random.choice([.95,.85,.7])}"/>'
    for x,y in [(80,140),(118,74),(186,70),(214,132),(150,92),(236,150),(98,112),(202,104)]:
        s+=f'<circle cx="{x}" cy="{y}" r="7.500" fill="#C9A24B" stroke="#0B1F3F" stroke-width="2"/>'
    s+='<path d="M150 262C122 240 78 240 44 250V276C78 266 122 266 150 288C178 266 222 266 256 276V250C222 240 178 240 150 262Z" fill="#fff"/><path d="M150 262V288" stroke="#0B1F3F" stroke-width="2.500"/><path d="M60 257C90 250 118 252 140 266M240 257C210 250 182 252 160 266" stroke="#C9A24B" stroke-width="2" fill="none"/></svg>'
    return s
def pat(col,op):
    d=''.join(f"<circle cx='{x}' cy='{y}' r='30'/>" for x in(0,30,60) for y in(0,30,60))
    svg=f"<svg xmlns='http://www.w3.org/2000/svg' width='60' height='60' viewBox='0 0 60 60'><g fill='none' stroke='{col}' stroke-opacity='{op}'>{d}</g></svg>"
    return 'url("data:image/svg+xml;base64,'+base64.b64encode(svg.encode()).decode()+'")'
def css():
    f=''
    for w in (400,500,600,700):
        for sub,rng in (('arabic','U+0600-06FF,U+0750-077F,U+200C-200E,U+FB50-FDFF,U+FE70-FEFC'),('latin','U+0000-00FF,U+2013-201E,U+2026')):
            b=base64.b64encode(open(f'fonts/ibm-plex-sans-arabic-{sub}-{w}-normal.woff2','rb').read()).decode()
            f+=f'@font-face{{font-family:Plex;font-weight:{w};src:url(data:font/woff2;base64,{b}) format("woff2");unicode-range:{rng}}}'
    return f+open('style.css').read().replace('PATLIGHT',pat('#0B1F3F','.055')).replace('PATDARK',pat('#ffffff','.06'))
def build(pages,nav,title,out,badge,index_id='index'):
    "pages: قائمة (id, نوع, html, عنوان القسم, مفتاح القسم)"
    n=len(pages); body=''
    for k,(pid,kind,html,sec,key) in enumerate(pages):
        if out[0]=='2':
            cnt=iter(range(1,99)); html=re.sub(r'<h2><b>[^<]*</b>',lambda m:f'<h2><b>{ar(next(cnt))}</b>',html)
        if kind=='cover': body+=f'<section id="{pid}" class="pg cover">{html}</section>'; continue
        nx=pages[k+1][0] if k+1<n else pages[0][0]; pv=pages[k-1][0]
        items=''.join(f'<a href="#{t}" class="{"on" if key==kk else ""}">{ic(i) if i else f"<b>{l}</b>"}<small>{s}</small></a>' for kk,t,i,l,s in nav)
        body+=f'<section id="{pid}" class="pg {kind}"><div class="top"><span>{sec}</span><span>{ar(k+1)} / {ar(n)}</span></div><div class="body">{html}</div><nav><a href="#{pv}">{ic("right")}<small>السابق</small></a>{items}<a href="#{nx}">{ic("left")}<small>{"التالي" if k+1<n else "البداية"}</small></a></nav></section>'
    doc=f'<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><title>{title}</title><style>{css()}</style></head><body>{ICONS}{body}</body></html>'
    os.makedirs('build',exist_ok=True); open(f'build/{out}.html','w').write(doc)
