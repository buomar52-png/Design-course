"""وهم اقتناص الفرص, Moonlit Golden Glow palette. Run: python3 post.py"""
import os, sys, re
D = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(D, '..', '.claude', 'skills', 'shabaka-carousel-ar', 'scripts'))
import kit
BLACK, COAL, MIST, YEL, GOLD = '#0B0C0C', '#2A2E34', '#E9EAEC', '#FBE134', '#E4B61A'
kit.INK, kit.TEAL, kit.LIME, kit.NAVY, kit.GREY, kit.SKY, kit.W, kit.MUTE, kit.LIME_SH = BLACK, GOLD, YEL, COAL, COAL, MIST, MIST, MIST, GOLD
# highlighter stroke behind a headline line
kit.JS = kit.JS.replace('return notes})', '''document.querySelectorAll('.mark').forEach(e=>{const w=e.getComputedTextLength(),x=+e.getAttribute('x'),y=+e.getAttribute('y'),r=document.createElementNS('http://www.w3.org/2000/svg','rect');for(const[k,v]of Object.entries({x:x-w-14,y:y-34,width:w+28,height:50,rx:8,fill:'#FBE134'}))r.setAttribute(k,v);e.before(r)});return notes})''')
from kit import *
INK = BLACK

def moon(x, y, r, f=YEL): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}"/>'
def dark(body, bg=BLACK, glow=COAL, hc=MIST):
    kit._n[0] += 1; g = f'g{kit._n[0]}'
    return slide(bg, f'<defs><radialGradient id="{g}" gradientUnits="userSpaceOnUse" cx="1080" cy="0" r="900"><stop offset="0" stop-color="{glow}"/><stop offset="1" stop-color="{glow}" stop-opacity="0"/></radialGradient></defs><rect width="1080" height="1350" fill="url(#{g})"/>' + grid(MIST, .06) + body + handle(hc))
def sea(y, y2=1360, f=COAL, line=YEL): return f'<path d="{wave(y)}V{y2}H-10Z" fill="{f}"/><path d="{wave(y)}" fill="none" stroke="{line}" stroke-width="6"/>'
def shine(x, y, ws, c=GOLD): return f'<g stroke="{c}" stroke-width="8" stroke-linecap="round">' + ''.join(f'<path d="M{x-w} {y+k*24}H{x+w}"/>' for k, w in enumerate(ws)) + '</g>'

# 1: the moon rises, and the word stands on it
s1 = dark(moon(640, 1230, 640) + t(R, 295, 196, 'وهم', 700, MIST) + t(R, 520, 196, 'اقتناص', 700, MIST)
    + f'<path d="M360 0V612" stroke="{MIST}" stroke-width="5"/><g transform="rotate(7 262 700)">{t(R, 850, 264, "الفرص", 700, BLACK)}</g>'
    + hook(360, 628, 1.7, BLACK, 20) + hook(360, 628, 1.7, MIST, 10)
    + t(R, 1090, 54, 'تظن أنك الصياد، وأنت الصيد.', 600, BLACK) + swipe(1080).replace(YEL, BLACK), hc=BLACK)

# 2: night sea
def small(x, y, rot, n, ls):
    return f'<path d="M{x} 446V{y-88}" stroke="{MIST}" stroke-width="4"/>' + hook(x, y-84, .62, MIST, 12) + f'<g transform="rotate({rot} {x-25} {y})"><rect x="{x-134}" y="{y}" width="268" height="238" rx="26" fill="{MIST}" stroke="{BLACK}" stroke-width="6"/><circle cx="{x-25}" cy="{y+2}" r="13" fill="{COAL}" stroke="{BLACK}" stroke-width="6"/>' \
        + tc(x, y+104, 84, n, 700, BLACK) + ''.join(tc(x, y+158+k*46, 34, l, 500 if k else 700, BLACK, 240) for k, l in enumerate(ls)) + '</g>'
s2 = dark(t(R, 199, 92, 'كم طُعمًا', 700, MIST) + t(R, 316, 92, 'مرّ بك اليوم؟', 700, YEL) + moon(234, 430, 150) + sea(446)
    + shine(234, 484, [118, 84, 50]) + bubbles([(420, 560, 9), (438, 526, 5), (660, 690, 8), (40, 800, 8), (1040, 840, 7)], '#E9EAEC55')
    + small(846, 566, 3, '٧', ['بودكاستات لا بد', 'لك من مشاهدتها']) + small(234, 566, -3, '١٠', ['كتب للإنتاجية', 'والأخير هو الأهم'])
    + f'<path d="M540 446V704" stroke="{MIST}" stroke-width="5"/>' + hook(540, 712, .95, MIST, 12)
    + f'<g transform="rotate(-2 502 836)"><rect x="104" y="854" width="872" height="292" rx="38" fill="{GOLD}" stroke="{BLACK}" stroke-width="6"/><rect x="104" y="838" width="872" height="292" rx="38" fill="{YEL}" stroke="{BLACK}" stroke-width="6"/><circle cx="502" cy="840" r="19" fill="{COAL}" stroke="{BLACK}" stroke-width="6"/>'
    + t(932, 908, 50, 'مهارة', 700, BLACK) + t(932, 970, 50, 'إن لم تتعلّمها', 700, BLACK) + t(932, 1086, 110, 'فقد فاتك القطار', 700, BLACK) + train(226, 924, MIST).replace(f'stroke="{GOLD}"', f'stroke="{BLACK}"') + '</g>'
    + fish('translate(190 1208) rotate(12) scale(.62)')
    + t(R, 1206, 42, 'يأتيك من كل جهة، ' + b('فتظنه فرصة.', YEL), 400, MIST))

# 3: daylight, everything exposed
def marked(a, c): return t(R, 199, 92, a, 700, BLACK) + t(R, 316, 92, c, 700, BLACK).replace('class="fit"', 'class="fit mark"')
body = f'<path d="M172 0V1068" stroke="{BLACK}" stroke-width="5"/>'
for k, (q, a, c) in enumerate([('«لا بد لك»', 'يُشعرك بالنقص،', 'كأنك لن تنجح بدونه.'), ('«الأخير هو الأهم»', 'يحبسك إلى النهاية،', 'ولو لم تحتج إلى شيء منه.'), ('«فاتك القطار»', 'يخيفك من الفوات،', 'لتتبعه قبل أن تفكر.')]):
    y = 396 + k*268
    body += rule(y, 300) + chip(y+82, q, bg=BLACK, fg=YEL) + t(R, y+166, 48, a, 700, BLACK) + t(R, y+224, 42, c, 400, COAL) + hook(172, y+72, 1.05, BLACK, 16) + hook(172, y+72, 1.05, GOLD, 9) + play(130, y+220, .95)
s3 = light(marked('اقرأ الطُّعم', 'قبل أن تبلعه.') + body)

# 4: golden dawn, dark water, light ground
def hk(x, y): return f'<path d="M{x} 440V{y}" stroke="{MIST}" stroke-width="4"/>' + hook(x, y+10, .72, MIST, 12) + play(x-29, y+114, .72, MIST) + bob(x, 434).replace(YEL, GOLD)
s4 = slide(YEL, grid(GOLD, .45) + moon(190, 430, 135, GOLD) + t(R, 199, 92, 'دع الطُّعم،', 700, BLACK) + t(R, 316, 92, 'وأتقن مهارتك.', 700, BLACK)
    + sea(440, 850, BLACK, BLACK) + f'<rect y="850" width="1080" height="500" fill="{MIST}"/>' + bubbles([(1010, 560, 9), (330, 560, 7), (60, 600, 8)], '#E9EAEC55')
    + hk(900, 476) + hk(650, 540) + hk(420, 470)
    + trail('M1090 742C980 700 900 690 820 720S640 800 560 770') + trail('M340 735C290 725 250 735 200 760')
    + fish('translate(448 748) rotate(6) scale(.92)') + flag(138, 850)
    + rows([('أتقن', 'المهارة التي تحسنها.'), ('شاهد', 'ما يخص مهارتك وحدها.'), ('تجاوز', 'الهوك، ولو شدّك.')]) + handle(COAL))

# 5: a lit conversation in the dark
s5 = dark(t(R, 199, 92, 'اجعل الذكاء الاصطناعي', 700, MIST) + t(R, 316, 92, 'مساعدك للتعلّم.', 700, YEL)
    + bubble(['تخصصي: التعليم.', 'المهارة التي أتعلّمها: تصميم العروض.', 'ضع لي خطة للتعلّم،', 'وأعطني تمرينًا واحدًا كل يوم.']).replace('#fff', BLACK).replace(GOLD, YEL).replace('font-weight="600"', 'font-weight="700"').replace('font-weight="400"', 'font-weight="500"')
    + reply('اليوم الأول:', ['كيف تختار عنوانًا', 'للعرض التقديمي؟']).replace(f'fill="{MIST}" stroke', 'fill="#2A2E3414" stroke').replace('#fff', MIST).replace(f'fill="{GOLD}"', f'fill="{BLACK}"').replace('#D3DEE2', GOLD).replace('#5B6871', COAL)
    + t(R, 1124, 45, b('مهارة تفيدك في تخصصك،', YEL)) + t(R, 1186, 45, 'لا مهارة يخوّفونك بفواتها.', 400, MIST), COAL, BLACK)

# 6: full light, dark card to keep
Q = questions([(['ما المهارة المحددة التي أريد', 'اكتسابها من هذا الفيديو؟'], ['حتى لا أتشتت بالمعلومات الجانبية.']),
    (['هل أستطيع تطبيق ما أشاهده الآن', 'دون الحاجة إلى إكمال الفيديو؟'], ['حتى أحوّل المشاهدة إلى ممارسة،', 'لا إلى استهلاك للمحتوى.']),
    (['ما النتيجة العملية التي سأخرج بها', 'بعد مشاهدة هذا الفيديو؟'], ['حتى أقيس قيمة المحتوى بما تعلّمته وطبّقته،', 'لا بطول المشاهدة.'])])
Q = Q.replace('fill="#111418"', 'fill="@t"').replace(f'fill="{COAL}"', 'fill="@s"').replace(f'height="76" rx="20" fill="{GOLD}"', f'height="76" rx="20" fill="{YEL}"')
Q = re.sub(r'(<text [^>]*)fill="#fff"', rf'\1fill="{BLACK}"', Q).replace('#fff', BLACK).replace('@t', MIST).replace('@s', '#E9EAECCC').replace('#CFDDE0', '#E9EAEC55')
s6 = slide(YEL, grid(GOLD, .45) + t(R, 166, 82, 'قبل أن تستهلك أي محتوى،', 700, BLACK) + t(R, 272, 82, 'اسأل نفسك:', 700, BLACK)
    + t(R, 340, 36, 'إذا أردت أن تتعلّم مهارة من فيديو دون أن تقع في فخ الـ Hook', 500, BLACK) + t(R, 390, 36, 'وتستمر في مشاهدة المحتوى دون تطبيق، فهذه ثلاثة أسئلة:', 500, BLACK) + Q + handle(BLACK))

# 7: the free fish crosses the moon
s7 = dark(f'<path d="M210 0V330" stroke="{MIST}" stroke-width="5"/>' + hook(210, 340, 1.25, MIST, 11) + chip(184, 'القاعدة الذهبية', 48, YEL, BLACK)
    + t(R, 344, 104, 'اختر من تتابع،', 700, MIST, maxw=680) + t(R, 486, 104, 'انتق ما تشاهد،', 700, MIST, maxw=680) + t(R, 628, 104, 'تعلّم، والأهم', 700, MIST) + t(R, 838, 178, 'طبّق المعرفة،', 700, YEL, maxw=950)
    + t(R, 1066, 58, 'فبذلك ترسخ المعلومة.', 500, MIST) + moon(96, 1350, 270, GOLD) + fish('translate(262 1034) rotate(-14) scale(1.05)').replace(f'fill="{GOLD}"', f'fill="{MIST}"'))

# kit defaults were bound to the original palette at import
S = [s.replace('#C3E66E', YEL).replace('#8DB833', GOLD).replace('#111418', BLACK).replace('#D3DBDF', '#2A2E3433').replace('#E4EAED', '#2A2E3412').replace('#fff"', MIST + '"') for s in (s1, s2, s3, s4, s5, s6, s7)]
if __name__ == '__main__': build(S, D, 'وهم اقتناص الفرص')
