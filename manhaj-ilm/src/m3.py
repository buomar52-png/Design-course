import m1,m2,engine as E
from engine import *
from sources import S,T,FULL,url
import m5
N=7
P=[('cover','cover',tree()+'<h1><i>علمٌ</i>يثمر عملًا</h1><div class="k">ملف المراجع</div><div class="s">رأس الفائدة والرابط المباشر<br>من منصة تراث</div>','','')]
groups=[]
for g in range(4):
    ids=[i for i in S if S[i][4]==g and i in E.USED]
    n=-(-len(ids)//N); a,b=divmod(len(ids),n); z=[a+(k<b) for k in range(n)]; groups.append([ids[sum(z[:k]):sum(z[:k+1])] for k in range(n)])
unused=[i for i in S if i not in E.USED]
print('غير مستعمل:',unused)
pgno=3; start=[]
for gr in groups: start.append(pgno); pgno+=len(gr)
tot=sum(len(x) for gr in groups for x in gr)
P.append(('index','',head('فهرس المراجع')+'<div class="idx">'+''.join(f'<a href="#g{g}p0">{ic("person" if g==0 else "book")}<div><small>{(lambda n: ar(n)+(' مراجع' if n<11 else ' مرجعًا'))(sum(map(len,groups[g])))}</small><b>{T[g]}</b></div><em>{ar(start[g])}</em></a>' for g in range(4))+f'<a href="#ath">{ic("star")}<div><small>{ar(len(m5.R))} مثالًا بنصّها الكامل</small><b>أمثلة من سير أعلام النبلاء</b></div><em>{ar(pgno)}</em></a>'+f'</div><div class="hint">{ic("tap")}اضغط على المحور للانتقال إليه مباشرة</div>'
 +h(1,'كيف تستعمل هذا الملف؟')+ul('العنوان العريض هو <b>رأس الفائدة</b>، وتحته الكتاب وموضعه.','زر «تراث» يفتح الصفحة نفسها في المنصة.','«المنهج» و«الاستزادة» يدلّان على الملف الذي وردت فيه الفائدة.')
 +p('أرقام الأحاديث بحسب الطبعة المذكورة في تراث، وقد تختلف عن ترقيم فتح الباري المشهور في صحيح البخاري.'),'علمٌ يثمر عملًا','index'))
for g,gr in enumerate(groups):
    for k,ids in enumerate(gr):
        cards=''
        for i in ids:
            u=E.USED[i]; tg=' · '.join(x for x,y in (('المنهج','m'),('الاستزادة','z')) if y in u)
            cards+=f'<div class="rc"><div><b>{S[i][3]}</b><small>{FULL[S[i][0]]}<br>{S[i][1]} · <span class="tags">{tg}</span></small></div><a href="{url(i)}">تراث{ic("ext")}</a></div>'
        P.append((f'g{g}p{k}','',f'<div class="tt">{T[g]}</div>'+cards,'المراجع',f'g{g}'))
NAV=[('index','index','list','','الفهرس')]+[(f'g{g}',f'g{g}p0','person' if g==0 else '',ar(g),['السلف','الأول','الثاني','الثالث'][g]) for g in range(4)]+[('ath','ath','star','','أمثلة')]
assert len(P)+1==pgno; P+=m5.pages(pgno)
print('مراجع',tot,'صفحات',len(P))
build(P,NAV,'ملف المراجع – علمٌ يثمر عملًا','3-maraji','')
