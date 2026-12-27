# صفحات «أمثلة من سير أعلام النبلاء»: ١٢٠ أثرًا كاملًا، تُقاس ارتفاعاتها ثم تُوزّع على الصفحات
import json,os,re,subprocess
from engine import *
from engine import ICONS
from sources import T
R=json.load(open('athar.json')); W=['الصحابة','التابعون']; W2=['الصحابة','التابعين']; TS=['','أهمية العلم','الحرص على العلم','ثمرة العلم العمل']; O=['','الأول','الثاني','الثالث']
KEYS=[(t,g) for t in (1,2,3) for g in (0,1)]
def hl(s): return re.sub(r'(﴿[^﴾]*﴾)',r'<span class="aya">\1</span>',s)
def blocks(r,n):
    pg=f"{ar(r['vol'])} / {ar(r['pp'][0])}"+(f"–{ar(r['pp'][1])}" if r['pp'][1]!=r['pp'][0] else '')
    b=[f'<div class="ah"><b>{ar(n)}</b><div><h3>{r["title"]}</h3><small>{r["name"]}</small></div></div>']
    b+=[f'<p>{hl(x)}</p>' for x in r['text']]
    b+=[f'<div class="an"><b>حاشية المحقق:</b> {x}</div>' for x in r['notes']]
    b.append(f'<a class="src" href="https://app.turath.io/book/10906?page={r["page"]}">سير أعلام النبلاء، {pg} – افتحه في تراث{ic("ext")}</a>')
    return b
def tt(t,g): return f'<div class="tt">{TS[t]} <span class="tw">{W[g]}</span></div>'
def cont(n): return f'<div class="ac">تتمة المثال {ar(n)}</div>'
def card(bl,g,cid=''): return f'<div class="ath g{g}"{f" id={cid}" if cid else ""}>{"".join(bl)}</div>'
def measure(H):
    os.makedirs('build',exist_ok=True)
    open('build/m5.html','w').write(f'<!doctype html><html lang="ar" dir="rtl"><meta charset="utf-8"><style>{css()}</style>{ICONS}<div class="body" style="width:450px;display:block">{"".join(H)}</div></html>')
    js="const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:450,height:800}});await p.goto('file://'+process.cwd()+'/build/m5.html');await p.evaluate(()=>document.fonts.ready);console.log(JSON.stringify(await p.evaluate(()=>[...document.querySelectorAll('.ath')].map(a=>[...a.children].map(c=>c.getBoundingClientRect().height+parseFloat(getComputedStyle(c).marginTop)+parseFloat(getComputedStyle(c).marginBottom))))));await b.close()})()"
    return json.loads(subprocess.run(['node','-e',js],capture_output=True,text=True,check=True).stdout)
def pages(first):
    "يعيد الصفحات، ورقم صفحة كل باب"
    L=[(k,[r for r in R if (r['t'],r['g'])==k]) for k in KEYS]
    BL={k:[blocks(r,i+1) for i,r in enumerate(rs)] for k,rs in L}
    HT=measure([card(b,k[1]) for k in KEYS for b in BL[k]]); it=iter(HT); HT={k:[next(it) for _ in BL[k]] for k in KEYS}
    ROOM=700-36; PAD=16; GAP=9; CONT=26
    out=[]; sec={}; no=first+1
    for t,g in KEYS:
        pid=f'a{t}{g}'; sec[(t,g)]=no; pgs=[[]]; used=0; at={}
        for i,(b,hh) in enumerate(zip(BL[(t,g)],HT[(t,g)])):
            tot=sum(hh)+PAD; free=ROOM-used
            if tot<=free: pgs[-1].append(card(b,g,f'{pid}n{i+1}')); used+=tot+GAP; at[i]=len(pgs); continue
            # لا تتسع: تُقسم عند حدود الفقرات إن بقي متسع كافٍ، وإلا فصفحة جديدة
            if free<260 or tot<=300: 
                pgs.append([]); used=0; free=ROOM
                if tot<=free: pgs[-1].append(card(b,g,f'{pid}n{i+1}')); used=tot+GAP; at[i]=len(pgs); continue
            cur=[]; h0=PAD; k0=0
            for k,(x,y) in enumerate(zip(b,hh)):
                last=k==len(b)-1
                need=y+(hh[-1] if k==len(b)-2 else 0)   # الرابط لا ينفرد في صفحة
                if cur and h0+need>ROOM-used and not (k==1) and not last:
                    pgs[-1].append(card(cur,g,f'{pid}n{i+1}' if i not in at else '')); at.setdefault(i,len(pgs))
                    pgs.append([]); used=0; cur=[cont(i+1)]; h0=PAD+CONT
                cur.append(x); h0+=y
            pgs[-1].append(card(cur,g,f'{pid}n{i+1}' if i not in at else '')); at.setdefault(i,len(pgs)); used+=h0+GAP
        rs=dict(L)[(t,g)]
        lst=f'<div class="al g{g}">'+''.join(f'<a href="#{pid}n{i+1}"><b>{ar(i+1)}</b><span>{r["title"]} <small>{r["name"]}</small></span><em>{ar(no+at[i])}</em></a>' for i,r in enumerate(rs))+'</div>'
        out.append((pid,'',tt(t,g)+lst,'أمثلة من السير','ath'))
        for k,x in enumerate(pgs): out.append((f'{pid}p{k}','',tt(t,g)+''.join(x),'أمثلة من السير','ath'))
        no+=1+len(pgs)
    intro=head('أمثلة من سير أعلام النبلاء')+p('عشرون مثالًا من الصحابة وعشرون من التابعين على كل محور، بنصّها الكامل من الكتاب.')+'<div class="idx sm">'+''.join((f'<div class="ig">المحور {O[t]}: {TS[t]}</div>' if g==0 else '')+f'<a href="#a{t}{g}" class="{"lt" if g else ""}">{ic("person")}<div><b>{W[g]}</b><small>٢٠ مثالًا</small></div><em>{ar(sec[(t,g)])}</em></a>' for t,g in KEYS)+'</div>'
    intro+=ul('النص منقول كما هو بإسناده، من طبعة مؤسسة الرسالة. والعنوان فوق كل مثال من وضعنا للتقريب، وليس من الكتاب.','«حاشية المحقق» منقولة من هامش الطبعة، وفيها التخريج، وأحيانًا الحكم على السند. راجعها قبل الاستشهاد.','الأمثلة متفاوتة في الصحة، وفيها ما نُبّه على ضعفه.')
    return [('ath','',intro,'أمثلة من السير','ath')]+out
