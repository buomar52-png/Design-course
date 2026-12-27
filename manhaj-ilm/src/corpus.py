# يستخرج نصوص صفحات تراث التي قُرئت فعلًا في الجلسة لمطابقة الاقتباسات
import json,re,glob,sys
def norm(s):
    s=re.sub(r'<[^>]+>','',s); s=s.replace('&quot;','')
    s=re.sub(r'\(\^?[٠-٩]+\)','',s)
    s=re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u06d6-\u06ed\u0640]','',s)
    s=re.sub('[إأآٱ]','ا',s).replace('ى','ي').replace('ﷺ','').replace('ة','ه')
    return re.sub('[^\u0621-\u064a]','',s)
def load(path):
    c={}
    def walk(o):
        if isinstance(o,dict):
            if 'link' in o and 'text' in o and isinstance(o['link'],str):
                m=re.search(r'book/(\d+)\?page=(\d+)',o['link'])
                if m: c.setdefault(m[1]+':'+m[2],set()).add(norm(o['text']))
            for v in o.values(): walk(v)
        elif isinstance(o,list):
            for v in o: walk(v)
        elif isinstance(o,str) and 'turath.io' in o and o.lstrip()[:1] in '{[':
            try: walk(json.loads(o))
            except Exception: pass
    for l in open(path):
        try: walk(json.loads(l))
        except Exception: pass
    return c
if __name__=='__main__':
    c=load(sys.argv[1]); print(len(c)); print(sorted(c))
