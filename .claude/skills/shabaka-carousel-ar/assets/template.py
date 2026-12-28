"""Blank template: copy next to your output, replace the text and the scenes, then run
   python3 post.py OUT_DIR      (KIT = the skill's scripts folder)"""
import os, sys
KIT = os.environ.get('SHABAKA_KIT') or os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts')
sys.path.insert(0, KIT)
from kit import *

def scene(x, y, w, h, on_navy=True):   # placeholder box: delete it and draw the post's metaphor here
    c = MUTE if on_navy else TEAL
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="30" fill="none" stroke="{c}" stroke-width="4" stroke-dasharray="14 12"/>' + tc(x+w/2, y+h/2+14, 40, 'ارسم الاستعارة هنا', 500, c, w-40)

s1 = navy(t(R, 384, 170, 'عنوان الغلاف', 700, W) + t(R, 700, 264, 'الكلمة', 700, LIME)
    + scene(92, 440, 220, 330) + t(R, 980, 58, 'جملة تقلب المعنى.', 500, W) + swipe(970))
s2 = light(headline('المشكلة', 'في سطرين.') + below(446) + scene(92, 520, 896, 480)
    + t(R, 1098, 46, 'جملة تشرح المشهد،', 400, MUTE) + t(R, 1166, 50, 'وجملة تختمه.', 700, LIME), on_navy=True)
body = ''
for k in range(3):
    y = 396 + k*268
    body += rule(y, 300) + chip(y+82, '«عبارة شائعة»') + t(R, y+166, 48, 'ما وراء العبارة،', 700) + t(R, y+224, 42, 'وتوضيح في سطر واحد.', 400, GREY)
s3 = light(headline('فكّك المشكلة', 'إلى ثلاثة.') + body + scene(60, 420, 200, 750, False))
s4 = light(headline('الحل', 'في صورة واحدة.') + below(440, 850) + scene(92, 510, 896, 290)
    + rows([('فعل', 'وتكملته في سطر.'), ('فعل', 'وتكملته في سطر.'), ('فعل', 'وتكملته في سطر.')]))
s5 = light(headline('التطبيق', 'مع الذكاء الاصطناعي.')
    + bubble(['تخصصي: اكتب تخصصك.', 'هدفي: اكتب هدفك.', 'اكتب الطلب هنا،', 'وحدّد ما تريده كل يوم.'])
    + reply('بداية الرد:', ['سطر أول من الرد،', 'وسطر ثانٍ يكمله.'])
    + t(R, 1124, 45, b('خلاصة الشريحة،')) + t(R, 1186, 45, 'وتكملتها.', 400, GREY))
s6 = lime(t(R, 166, 82, 'قبل أن تبدأ،', 700) + t(R, 272, 82, 'اسأل نفسك:', 700) + t(R, 340, 36, 'مقدمة قصيرة من سطر أو سطرين،', 500) + t(R, 390, 36, 'تمهّد للأسئلة الثلاثة:', 500)
    + questions([([f'السؤال {n} في سطر', 'أو سطرين؟'], ['سبب السؤال، ولماذا يهم القارئ.']) for n in ('الأول', 'الثاني', 'الثالث')]))
s7 = navy(chip(184, 'القاعدة الذهبية', 48, LIME, NAVY) + t(R, 344, 104, 'خطوة أولى،', 700, W) + t(R, 486, 104, 'خطوة ثانية،', 700, W)
    + t(R, 628, 104, 'والأهم', 700, W) + t(R, 838, 178, 'الكلمة الأهم', 700, LIME, maxw=896) + t(R, 1040, 58, 'ختام يخاطب القارئ.', 500, W) + scene(92, 930, 300, 200))

if __name__ == '__main__':
    build([s1, s2, s3, s4, s5, s6, s7], sys.argv[1] if len(sys.argv) > 1 else './out', 'قالب شبكة')
