"""وهم اقتناص الفرص, 16:9 deck in muted colours for TV. Run: python3 build.py -> project/ (Slides files), png/, hook-presentation.pdf"""
import os, sys, re, json, subprocess
D = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(D, '..', '.claude', 'skills', 'shabaka-carousel-ar', 'scripts'))
from kit import hook, fish, play, bob, flag, train, trail, bubbles, _css
BLACK, COAL, MIST, YEL, GOLD = '#121417', '#2B2F35', '#DEDDD8', '#D9C67A', '#B39A58'
def pal(s):
    for a, b in (('#111418', BLACK), ('#C3E66E', YEL), ('#18799A', GOLD), ('#F4F8F9', MIST), ('#BFDCE5', MIST), ('"#fff"', f'"{MIST}"')): s = s.replace(a, b)
    return s
def grid(c, op): return f'<g stroke="{c}" stroke-width="2" opacity="{op}">' + ''.join(f'<path d="M{x} 0V1080"/>' for x in range(0, 1921, 96)) + ''.join(f'<path d="M0 {y}H1920"/>' for y in range(60, 1080, 96)) + '</g>'
def svg(body, w=1920, h=1080, pos='left:0;top:0', label=''):
    a = f'aria-label="{label}"' if label else 'data-alt="decorative"'
    return f'<svg xmlns="http://www.w3.org/2000/svg" {a} width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="position:absolute;{pos};width:{w}px;height:{h}px">{pal(body)}</svg>\n'
def moon(x, y, r, c=YEL): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'
def wave(y): return f'M-10 {y}' + ''.join(f'Q{x+48} {y-15} {x+96} {y}T{x+192} {y}' for x in range(-10, 1920, 192))
def sea(y, y2, f, line): return f'<path d="{wave(y)}V{y2}H-10Z" fill="{f}"/><path d="{wave(y)}" fill="none" stroke="{line}" stroke-width="6"/>'
def line(x, y0, y1, c=MIST, w=5): return f'<path d="M{x} {y0}V{y1}" stroke="{c}" stroke-width="{w}"/>'
glow = lambda i, c: f'<defs><radialGradient id="g{i}" gradientUnits="userSpaceOnUse" cx="1920" cy="0" r="1300"><stop offset="0" stop-color="{c}"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient></defs><rect width="1920" height="1080" fill="url(#g{i})"/>'
def p(cls, txt, pos='', tag='p'): return f'<{tag} class="{cls}"' + (f' style="{pos}"' if pos else '') + f'>{txt}</{tag}>\n'
def slide(id, cls, body, note): return f'<section id="{id}" class="{cls}" dir="rtl" lang="ar" data-transition="fade">\n{body}<p class="handle" dir="ltr" lang="en">@iabdullahamdan</p>\n<aside>{note}</aside>\n</section>\n'

S = {}
S['cover'] = slide('cover', 'night', svg(glow(1, COAL) + grid(MIST, .05) + moon(1300, 1240, 820) + line(931, 0, 490) + hook(931, 506, 2.19, BLACK, 20) + hook(931, 506, 2.19, MIST, 10), label='خطّاف صيد يمسك بكلمة الفرص أمام قمر كبير')
    + p('big light', 'وهم اقتناص', 'left:960px;top:130px;width:832px') + p('huge', 'الفرص', 'left:890px;top:505px;width:860px', 'h1')
    + p('sub light', 'تظن أنك الصياد،<br>وأنت الصيد.', 'left:128px;top:520px;width:500px'),
    'ابدأ بسؤال الحضور: كم مرة حفظت مقطعًا لأنك خفت أن يفوتك؟ ثم اقرأ الجملة: تظن أنك الصياد، وأنت الصيد.')

def small(x, rot, n, a, c): return f'<div class="bait" style="left:{x}px;top:590px;transform:rotate({rot}deg)"><p class="n">{n}</p><p class="a">{a}</p><p class="c">{c}</p></div>\n'
S['baits'] = slide('baits', 'night', svg(glow(2, COAL) + grid(MIST, .05) + moon(330, 415, 170) + sea(430, 1090, COAL, YEL)
        + f'<g stroke="{GOLD}" stroke-width="8" stroke-linecap="round"><path d="M190 474H470M232 500H428M274 526H386"/></g>'
        + ''.join(line(x, 430, y) + hook(x, y+8, s, MIST, 12) for x, y, s in ((310, 478, .8), (682, 478, .8), (1360, 440, 1)))
        + bubbles([(900, 520, 10), (922, 482, 6), (1700, 510, 9), (60, 760, 9), (1850, 800, 8)], '#5A5E63') + fish('translate(650 975) rotate(8) scale(.8)'), label='بحر ليلي تتدلّى فيه بطاقات على خطاطيف')
    + p('t light', 'كم طُعمًا <span class="y">مرّ بك اليوم؟</span>', tag='h2')
    + small(128, -2, '١٠', 'كتب للإنتاجية', 'والأخير هو الأهم') + small(500, 2, '٧', 'بودكاستات لا بد', 'لك من مشاهدتها')
    + '<div class="main">' + svg(train(0, 0).replace('translate(0 0)', 'translate(100 72)'), 230, 150, 'left:44px;top:0px') + p('m1', 'مهارة إن لم تتعلّمها') + p('m2', 'فقد فاتك القطار') + '</div>\n'
    + p('foot light', 'يأتيك من كل جهة، <b class="y">فتظنه فرصة.</b>', 'left:892px;top:938px;width:900px'),
    'اعرض أمثلة من المحتوى المنتشر. الأهم هنا عبارة القطار: اسأل الحضور كم مرة سمعوها هذا الأسبوع.')

cols = [('«لا بد لك»', 'يُشعرك بالنقص،', 'كأنك لن تنجح بدونه.'), ('«الأخير هو الأهم»', 'يحبسك إلى النهاية،', 'ولو لم تحتج إلى شيء منه.'), ('«فاتك القطار»', 'يخيفك من الفوات،', 'لتتبعه قبل أن تفكر.')]
S['read'] = slide('read', 'day', svg(grid(COAL, .06) + f'<rect id="mark" x="@X" y="186" width="@W" height="46" rx="8" fill="{YEL}"/>' + line(0, 0, 0) + f'<path d="M128 320H1792" stroke="{BLACK}" stroke-width="7" stroke-linecap="round"/>'
        + ''.join(line(x, 320, 366, BLACK) + hook(x, 380, 1.15, BLACK, 17) + hook(x, 380, 1.15, GOLD, 9) + play(x-46, 544, 1.15) for x in (1700, 1124, 548)), label='ثلاثة خطاطيف يحمل كل منها مقطع فيديو')
    + p('t', 'اقرأ الطُّعم قبل أن تبلعه.', tag='h2')
    + ''.join(f'<div class="col fragment" style="left:{x}px;top:620px">' + p('chip', q, tag='h3') + p('ca', a) + p('cb', c) + '</div>\n' for x, (q, a, c) in zip((1280, 704, 128), cols)),
    'اضغط لإظهار كل عبارة. اسأل أولًا: ماذا تريد منك هذه العبارة؟ ثم أظهر الجواب.')

def hk(x, y): return line(x, 430, y, MIST, 4) + hook(x, y+10, .8, MIST, 12) + play(x-32, y+126, .8, MIST) + bob(x, 424).replace('#C3E66E', GOLD)
S['leave'] = slide('leave', 'sun', svg(grid(GOLD, .3) + moon(360, 420, 160, GOLD) + sea(430, 770, BLACK, BLACK) + f'<rect y="768" width="1920" height="312" fill="{MIST}"/>'
        + bubbles([(1840, 520, 9), (700, 560, 8), (80, 600, 9)], '#5A5E63') + hk(1640, 466) + hk(1240, 500) + hk(880, 460)
        + trail('M1930 690C1760 640 1600 720 1420 700S1180 690 1090 684') + trail('M810 672C660 640 480 650 330 690') + fish('translate(950 676) rotate(4)') + flag(210, 768), label='سمكة تتجاوز الخطاطيف وتسبح نحو راية')
    + p('t', 'دع الطُّعم، وأتقن مهارتك.', tag='h2')
    + ''.join(f'<div class="step" style="left:{x}px;top:806px">' + p('v', v, tag='h3') + p('vb', z) + '</div>\n' for x, v, z in ((1280, 'أتقن', 'المهارة التي تحسنها.'), (704, 'شاهد', 'ما يخص مهارتك وحدها.'), (128, 'تجاوز', 'الهوك، ولو شدّك.'))),
    'الحل في ثلاثة أفعال. اطلب من كل شخص أن يسمّي المهارة الواحدة التي سيتقنها.')

S['ai'] = slide('ai', 'coal', svg(glow(5, BLACK) + grid(MIST, .05))
    + p('t light', 'اجعل الذكاء الاصطناعي <span class="y">مساعدك للتعلّم.</span>', tag='h2')
    + '<div class="ask">' + p('q', 'تخصصي: التعليم.') + p('q', 'المهارة التي أتعلّمها: تصميم العروض.') + p('q s', 'ضع لي خطة للتعلّم،') + p('q s', 'وأعطني تمرينًا واحدًا كل يوم.') + '</div>\n'
    + '<div class="ans">' + p('q s', 'اليوم الأول:') + p('q', 'كيف تختار عنوانًا للعرض التقديمي؟') + '<div class="field">' + p('f', 'اكتب إجابتك') + '<x-icon name="PaperPlane" class="send"></x-icon></div></div>\n'
    + p('foot light', '<b class="y">مهارة تفيدك في تخصصك،</b> لا مهارة يخوّفونك بفواتها.', 'left:128px;top:870px;width:1664px'),
    'اكتب هذا الطلب أمام الحضور مباشرة، وغيّر التخصص والمهارة حسب أحدهم.')

qs = [('ما المهارة المحددة التي أريد اكتسابها من هذا الفيديو؟', 'حتى لا أتشتت بالمعلومات الجانبية.'), ('هل أستطيع تطبيق ما أشاهده الآن دون الحاجة إلى إكمال الفيديو؟', 'حتى أحوّل المشاهدة إلى ممارسة، لا إلى استهلاك للمحتوى.'), ('ما النتيجة العملية التي سأخرج بها بعد مشاهدة هذا الفيديو؟', 'حتى أقيس قيمة المحتوى بما تعلّمته وطبّقته، لا بطول المشاهدة.')]
S['ask'] = slide('ask', 'sun', svg(grid(GOLD, .3))
    + p('t t2', 'قبل أن تستهلك أي محتوى، اسأل نفسك:', tag='h2')
    + p('intro', 'إذا أردت أن تتعلّم مهارة من فيديو دون أن تقع في فخ الـ Hook<br>وتستمر في مشاهدة المحتوى دون تطبيق، فهذه ثلاثة أسئلة:')
    + ''.join(f'<div class="card fragment" style="left:{x}px;top:400px">' + p('no', n) + p('cq', q, tag='h3') + p('cw', w) + '</div>\n' for x, n, (q, w) in zip((1264, 696, 128), '١٢٣', qs)),
    'اضغط لإظهار كل سؤال. طبّق الأسئلة الثلاثة على فيديو حقيقي يختاره الحضور.')

S['rule'] = slide('rule', 'night', svg(glow(7, COAL) + grid(MIST, .05) + moon(170, 1130, 430, GOLD) + line(330, 0, 210) + hook(330, 224, 1.6, MIST, 11) + fish('translate(270 596) rotate(-16) scale(1.35)'), label='سمكة حرّة تقفز فوق القمر بعيدًا عن الخطّاف')
    + p('chip gold', 'القاعدة الذهبية', 'position:absolute;right:128px;top:128px') + p('steps light', 'اختر من تتابع، انتق ما تشاهد،<br>تعلّم، والأهم', 'left:640px;top:270px;width:1152px')
    + p('giant y', 'طبّق المعرفة،', 'left:560px;top:490px;width:1232px', 'h2') + p('sub light', 'فبذلك ترسخ المعلومة.', 'left:892px;top:830px;width:900px'),
    'اختم بتكليف واحد: طبّق اليوم شيئًا تعلّمته، ولو كان صغيرًا.')

CSS = f'''body {{ font-family:'IBM Plex Sans Arabic', Tahoma, sans-serif; }}
section {{ padding:128px; color:{BLACK}; }}
.night {{ background:{BLACK}; }} .coal {{ background:{COAL}; }} .day {{ background:{MIST}; }} .sun {{ background:{YEL}; }}
p, h1, h2, h3 {{ margin:0; line-height:1.5; }}
.light {{ color:{MIST}; }} .y {{ color:{YEL}; }}
.t {{ position:absolute; left:128px; top:96px; width:1664px; font-size:100px; font-weight:700; }}
.t2 {{ font-size:88px; top:84px; }}
.big {{ position:absolute; font-size:156px; font-weight:700; white-space:nowrap; }}
.huge {{ position:absolute; font-size:340px; font-weight:700; line-height:1.4; transform:rotate(7deg); white-space:nowrap; }}
.giant {{ position:absolute; font-size:224px; font-weight:700; line-height:1.4; white-space:nowrap; }}
.sub {{ position:absolute; font-size:64px; font-weight:500; }}
.steps {{ position:absolute; font-size:76px; font-weight:700; }}
.foot {{ position:absolute; font-size:48px; font-weight:400; }}
.handle {{ position:absolute; left:128px; bottom:48px; width:360px; font-size:28px; font-weight:500; text-align:left; color:{MIST}; }}
.day .handle, .sun .handle {{ color:{COAL}; }} #rule .handle {{ color:{BLACK}; }}
.bait {{ position:absolute; box-sizing:border-box; width:340px; padding:26px 20px 30px; background:{MIST}; border:6px solid {BLACK}; border-radius:30px; }}
.bait p {{ text-align:center; font-size:42px; font-weight:500; white-space:nowrap; }} .bait .n {{ font-size:100px; font-weight:700; line-height:1.2; }} .bait .a {{ font-weight:700; }}
.main {{ position:absolute; box-sizing:border-box; left:892px; top:560px; width:900px; padding:30px 56px 24px; background:{YEL}; border:6px solid {BLACK}; border-radius:42px; box-shadow:0 16px 0 {GOLD}; transform:rotate(-2deg); }}
.m1 {{ font-size:52px; font-weight:700; }} .m2 {{ font-size:122px; font-weight:700; white-space:nowrap; line-height:1.4; margin-top:14px; }}
.col, .step {{ position:absolute; width:512px; }}
.chip {{ display:inline-block; background:{BLACK}; color:{YEL}; font-size:52px; font-weight:700; padding:6px 30px 12px; border-radius:22px; white-space:nowrap; }}
.gold {{ background:{YEL}; color:{BLACK}; }}
.ca {{ font-size:54px; font-weight:700; margin-top:26px; }} .cb {{ font-size:44px; color:{COAL}; }}
.v {{ font-size:64px; font-weight:700; line-height:1.4; }} .vb {{ font-size:46px; color:{COAL}; }}
.ask {{ position:absolute; box-sizing:border-box; left:900px; top:330px; width:892px; padding:44px 52px 50px; background:{YEL}; border-radius:48px 14px 48px 48px; }}
.ans {{ position:absolute; box-sizing:border-box; left:128px; top:420px; width:724px; padding:44px 48px 48px; background:{MIST}; border-radius:14px 48px 48px 48px; box-shadow:0 14px 0 {GOLD}; }}
.q {{ font-size:48px; font-weight:500; line-height:1.6; }} .s {{ font-weight:700; }}
.field {{ display:flex; align-items:center; justify-content:space-between; margin-top:28px; padding:12px 32px; border:3px solid #A9A9A5; border-radius:50px; }}
.f {{ font-size:36px; color:{COAL}; }} .send {{ width:44px; height:44px; color:{COAL}; }}
.intro {{ position:absolute; left:128px; top:236px; width:1664px; font-size:40px; font-weight:500; }}
.card {{ position:absolute; box-sizing:border-box; width:528px; height:540px; padding:36px 40px; background:{BLACK}; border-radius:40px; box-shadow:0 14px 0 {GOLD}; }}
.no {{ width:80px; height:80px; line-height:80px; text-align:center; font-size:52px; font-weight:700; background:{YEL}; border-radius:20px; }}
.cq {{ font-size:44px; font-weight:700; color:{MIST}; margin-top:20px; line-height:1.4; }} .cw {{ font-size:36px; color:#C4C3BE; margin-top:14px; line-height:1.45; }}
.fragment {{ opacity:0; transition:opacity 400ms; }} .fragment.visible {{ opacity:1; }}
'''
P = os.path.join(D, 'project'); os.makedirs(P + '/slides', exist_ok=True); os.makedirs(D + '/png', exist_ok=True)
idx = {"v": 5, "createdOnFiles": {"v": 1, "at": "2026-12-28T08:53:30Z"}, "lists": "css", "format": {"v": 1, "shared": ["project/deck.css"]}, "title": "وهم اقتناص الفرص", "order": list(S), "cover": "cover",
    "sections": {"s1": {"description": "المشكلة: كيف يصطادك المحتوى", "start": "cover"}, "s2": {"description": "الحل: إتقان مهارة واحدة بمساعدة الذكاء الاصطناعي", "start": "leave"}, "s3": {"description": "التطبيق: ثلاثة أسئلة وقاعدة ذهبية", "start": "ask"}},
    "faces": {"ibm-plex-sans-arabic": {"family": "IBM Plex Sans Arabic", "href": "https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&display=swap"}}, "designSystems": []}
def html(): return f'<!DOCTYPE html><html><head><meta charset="utf-8"><title>وهم اقتناص الفرص</title><style>{_css().replace("font-family:Plex", "font-family:IBM Plex Sans Arabic")}@page{{size:1920px 1080px;margin:0}}*{{-webkit-print-color-adjust:exact}}{CSS}body{{margin:0}}section{{position:relative;width:1920px;height:1080px;box-sizing:border-box;overflow:hidden;break-after:page}}section:last-of-type{{break-after:auto}}aside{{display:none}}.fragment{{opacity:1}}</style></head><body>' + ''.join(S.values()).replace('<x-icon name="PaperPlane" class="send"></x-icon>', f'<svg class="send" viewBox="0 0 24 24" fill="none" stroke="{COAL}" stroke-width="2" stroke-linejoin="round"><path d="M22 2L11 13M22 2L15 22L11 13L2 9Z"/></svg>') + '</body></html>'
JS = '''const{chromium}=require('playwright');(async()=>{const[,,d]=process.argv;const b=await chromium.launch(),p=await b.newPage({viewport:{width:1920,height:1080},deviceScaleFactor:2});await p.goto('file://'+d+'/.deck.html');await p.evaluate(()=>document.fonts.ready);
const m=await p.evaluate(()=>{const h=document.querySelector('#read h2').firstChild,r=document.createRange();r.setStart(h,h.data.indexOf('قبل'));r.setEnd(h,h.data.length);const q=r.getBoundingClientRect();return[q.left,q.width]});console.log('MARK '+m.map(Math.round).join(' '));
if(process.argv[3]){const s=await p.$$('section');for(let i=0;i<s.length;i++)await s[i].screenshot({path:d+'/png/slide-'+(i+1)+'.png'});await p.pdf({path:d+'/hook-presentation.pdf',width:'1920px',height:'1080px',printBackground:true,preferCSSPageSize:true})}await b.close()})()'''
def run(*a):
    open(D + '/.deck.html', 'w').write(html())
    return subprocess.run(['node', '-', D, *a], input=JS, text=True, check=True, capture_output=True).stdout
x, w = map(int, re.search(r'MARK (-?\d+) (\d+)', run()).groups())
S['read'] = S['read'].replace('@X', str(x-14)).replace('@W', str(w+28))
run('1'); os.remove(D + '/.deck.html')
json.dump(idx, open(P + '/deck.json', 'w'), ensure_ascii=False, indent=1); open(P + '/deck.css', 'w').write(CSS)
for k, v in S.items(): open(f'{P}/slides/{k}.html', 'w').write(v)
from PIL import Image
o = Image.new('RGB', (1920, 2180), '#777')
for i in range(7): o.paste(Image.open(f'{D}/png/slide-{i+1}.png').convert('RGB').resize((950, 534)), ((i % 2)*970, (i//2)*546))
o.save(D + '/overview.png'); print(x, w)
