# يضبط تكبير كل صفحة في m8_scale.json بحيث يبقى احتياط أسفلها لاختلاف Word
import json,subprocess,glob,os,re
import m1
from pypdf import PdfReader
K=glob.glob(os.path.expanduser('~/.claude/skills/synced/*/docx/scripts/office/soffice.py'))[0]
sc={}
for it in range(14):
    json.dump(sc,open('m8_scale.json','w'))
    subprocess.run(['python3','m8.py'],check=True,env={**os.environ,'SLACK':'240'})
    subprocess.run(['python3',K,'--headless','--convert-to','pdf','8-manhaj.docx'],cwd='build',capture_output=True)
    r=PdfReader('build/8-manhaj.pdf'); dests={k:r.get_destination_page_number(v) for k,v in r.named_destinations.items()}
    # كل صفحة أصلية تحمل شريط التنقل (٧ روابط داخلية)، وما خلا منه فهو فائض عن التي قبلها
    n=1; bad=[]
    for p in r.pages[1:]:
        A=[x.get_object() for x in p.get('/Annots',[]) or []]
        if sum('/URI' not in x.get('/A',{}) for x in A)>=7: n+=1
        elif n not in bad: bad.append(n)
    print(it,len(r.pages),n,bad,sc)
    if not bad: break
    for n in bad:
        k=m1.P[int(n)-1][0]; sc[k]=round(sc.get(k,1)-.01,2)
