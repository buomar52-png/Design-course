# مطابقة كل اقتباس بنص صفحته في تراث، وكل آية بنص المصحف
import sys,glob,json,re,importlib
sys.path.insert(0,'.')
import corpus,engine
from sources import S
c=corpus.load(sys.argv[1]); qj=json.load(open(sys.argv[2]))
for m in sys.argv[3:]: importlib.import_module(m)
bad=0
for i,t in engine.QUOTES:
    pages=c.get(S[i][2],set())
    for part in re.split('…',t):
        n=corpus.norm(part)
        if not any(n in x for x in pages): bad+=1; print('X',i,part)
names={s['name'].replace('سبإ','سبأ'):s for s in qj}
sk=lambda s:re.sub('ل+','ل',re.sub('[اويىءئؤأإآٱىه ة]','',re.sub('[^\u0621-\u064a]','',s.replace('ـ','').replace('\u0670',''))))
D=str.maketrans('٠١٢٣٤٥٦٧٨٩','0123456789')
for t,ref in engine.AYAT:
    s,a=ref.split(': '); a=[int(x) for x in a.translate(D).split('–')]; r=range(a[0],a[-1]+1)
    full=' '.join(names[s]['verses'][x-1]['text'] for x in r)
    if sk(t) not in sk(full): bad+=1; print('AYA',ref,sk(t),'|',sk(full))
print('quotes',len(engine.QUOTES),'ayat',len(engine.AYAT),'bad',bad,'sources used',len(engine.USED))
