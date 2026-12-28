"""Shabaka design kit: SVG slides (1080x1350, RTL) -> PNG (2160x2700) + PDF.
Coordinates are canvas pixels. For Arabic text x is the RIGHT edge and y the baseline."""
import base64, os, re, shutil, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTS = os.path.join(ROOT, 'assets', 'fonts')
INK, TEAL, LIME, NAVY, GREY = '#111418', '#18799A', '#C3E66E', '#082A37', '#4A5660'
SKY, W, MUTE, LIME_SH = '#F3F5F5', '#F4F8F9', '#BFDCE5', '#8DB833'
R, L = 988, 92            # right / left margins
HANDLE = '@iabdullahamdan'
HD = 'style="font-family:Hand,Plex"'   # pass as extra= for handwriting

# ---------- primitives ----------
def t(x, y, s, txt, w=600, f=INK, extra='', maxw=None):
    """Right-aligned text. Shrinks automatically if wider than maxw (default: up to the left margin)."""
    return f'<text class="fit" data-max="{maxw or max(60, x - L)}" x="{x}" y="{y}" font-size="{s}" font-weight="{w}" fill="{f}" {extra}>{txt}</text>'
def tc(x, y, s, txt, w=700, f=INK, maxw=900):
    return f'<text class="fit" data-max="{maxw}" x="{x}" y="{y}" font-size="{s}" font-weight="{w}" fill="{f}" style="text-anchor:middle">{txt}</text>'
def b(s, f=INK): return f'<tspan font-weight="700" fill="{f}">{s}</tspan>'
def chip(y, txt, s=46, bg=NAVY, fg=LIME, x=R): return f'<text class="chip" data-bg="{bg}" x="{x-26}" y="{y}" font-size="{s}" font-weight="700" fill="{fg}">{txt}</text>'
def grid(c, op=1): return f'<g stroke="{c}" stroke-width="2" opacity="{op}">' + ''.join(f'<path d="M{x} 0V1350"/>' for x in range(0, 1081, 72)) + ''.join(f'<path d="M0 {y}H1080"/>' for y in range(54, 1350, 72)) + '</g>'
def handle(c): return f'<text x="540" y="1279" font-size="32" font-weight="500" fill="{c}" style="direction:ltr;text-anchor:middle">{HANDLE}</text>'
def rule(y, x0=L, x1=R): return f'<path d="M{x0} {y}H{x1}" stroke="#D3DBDF" stroke-width="2"/>'
def dash(y, x0=144, x1=936): return f'<path d="M{x0} {y}H{x1}" stroke="#CFDDE0" stroke-width="3" stroke-dasharray="8 8"/>'
def slide(bg, body): return f'<svg width="1080" height="1350" viewBox="0 0 1080 1350"><rect width="1080" height="1350" fill="{bg}"/>{body}</svg>'

# ---------- backgrounds: each returns a finished slide ----------
_n = [0]
def navy(body):
    _n[0] += 1; g = f'g{_n[0]}'
    return slide(NAVY, f'<defs><radialGradient id="{g}" gradientUnits="userSpaceOnUse" cx="1080" cy="0" r="1" gradientTransform="translate(1080 0) scale(690 530) translate(-1080 0)"><stop offset="0" stop-color="#17708F"/><stop offset="1" stop-color="#17708F" stop-opacity="0"/></radialGradient></defs><rect width="1080" height="1350" fill="url(#{g})"/>' + grid('#9FD0DD', .09) + body + handle(MUTE))
def light(body, on_navy=False): return slide(SKY, grid('#E4EAED') + body + handle(MUTE if on_navy else GREY))
def lime(body): return slide(LIME, grid('#A9CF58', .5) + body + handle(INK))

# ---------- text blocks ----------
def headline(a, c): return t(R, 199, 92, a, 700) + t(R, 316, 92, c, 700, TEAL)
def swipe(y): return t(272, y, 39, 'اسحب', 500, LIME) + f'<path transform="translate(0 {y-1062})" d="M153 1051H97M111 1036L96 1051L111 1066" fill="none" stroke="{LIME}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
def rows(items, y0=895, step=100, s=46):
    return ''.join(rule(y0+k*step) + t(R, y0+k*step+67, s, b(x) + ' ' + z, 400, GREY) for k, (x, z) in enumerate(items))

# ---------- containers ----------
def bubble(lines, y=396, bold_from=2):
    h = 48 + 62*len(lines)
    p = f'M232 {y}H976Q988 {y} 988 {y+12}V{y+h-44}Q988 {y+h} 944 {y+h}H232Q188 {y+h} 188 {y+h-44}V{y+44}Q188 {y} 232 {y}Z'
    return f'<path d="{p}" fill="{TEAL}"/>' + ''.join(t(944, y+66+k*62, 43, x, 600 if k >= bold_from else 400, '#fff', maxw=712) for k, x in enumerate(lines))
def reply(title, lines, y=728, field='اكتب إجابتك'):
    h = 200 + 60*len(lines)
    def p(o): return f'M104 {y+o}H848Q892 {y+o} 892 {y+44+o}V{y+h-44+o}Q892 {y+h+o} 848 {y+h+o}H136Q92 {y+h+o} 92 {y+h-44+o}V{y+12+o}Q92 {y+o} 104 {y+o}Z'
    f = y + 110 + 60*len(lines)
    return f'<path d="{p(10)}" fill="#D3DEE2"/><path d="{p(0)}" fill="#fff"/>' + t(848, y+66, 42, title, 700, TEAL, maxw=712) + ''.join(t(848, y+132+k*60, 43, x, 500, maxw=712) for k, x in enumerate(lines)) \
        + f'<rect x="136" y="{f}" width="712" height="60" rx="30" fill="{SKY}" stroke="#D3DBDF" stroke-width="3"/>' + t(818, f+42, 34, field, 400, '#5B6871') + f'<g transform="translate(168 {f+30})"><circle r="22" fill="{LIME}" stroke="{INK}" stroke-width="4"/><path d="M0 10V-9M-8 -2L0 -10L8 -2" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></g>'
def card(y, h, inner='', sh=LIME_SH): return f'<rect x="92" y="{y+12}" width="896" height="{h}" rx="40" fill="{sh}"/><rect x="92" y="{y}" width="896" height="{h}" rx="40" fill="#fff"/>' + inner
def questions(items, y=420):
    """items: [([question lines], [reason lines])]. Three of them fill a slide."""
    o, yy = '', y + 16
    for k, (q, why) in enumerate(items):
        h = 68 + 54*len(q) + 46*len(why)
        o += dash(yy) if k else ''
        o += f'<rect x="864" y="{yy+34}" width="76" height="76" rx="20" fill="{TEAL}"/>' + tc(902, yy+89, 48, '١٢٣٤٥'[k], 700, '#fff')
        o += ''.join(t(836, yy+68+j*54, 43, l, 700, maxw=692) for j, l in enumerate(q)) + ''.join(t(836, yy+72+54*len(q)+j*46, 35, l, 400, GREY, maxw=692) for j, l in enumerate(why))
        yy += h
    return card(y, yy - y + 2, o)

# ---------- illustration parts: flat fill + 6px ink outline, never a face ----------
def _g(tr, body, extra=''): return f'<g transform="{tr}" stroke="{INK}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round" {extra}>{body}</g>'
def hook(x, y, s=1, c=INK, sw=11): return f'<g transform="translate({x} {y}) scale({s})" fill="none" stroke="{c}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"><circle r="11"/><path d="M0 12V104A40 40 0 0 1 -80 104V70L-60 92"/></g>'
def fish(tr, f=LIME): return _g(tr, f'<path d="M-26 -36Q-4 -76 40 -70Q30 -52 44 -30Z" fill="{TEAL}"/><path d="M-10 40Q0 66 28 66Q22 50 34 38Z" fill="{TEAL}"/><path d="M-92 4C-62 -58 30 -64 72 -14L118 -50Q104 0 118 50L72 14C30 64 -62 60 -92 4Z" fill="{f}"/><path d="M88 -8L104 -20M92 4H106M88 16L104 28" fill="none" stroke-width="5"/>')
def play(x, y, k=1, f=LIME, rot=-6): return _g(f'translate({x} {y}) rotate({rot}) scale({k})', f'<rect x="-44" y="-31" width="88" height="62" rx="16" fill="{f}"/><path d="M-10 -14L16 0L-10 14Z" fill="{INK}"/>')
def bob(x, y): return _g(f'translate({x} {y})', f'<path d="M0 -62V-34"/><circle r="34" fill="#fff"/><path d="M-34 0A34 34 0 0 1 34 0Z" fill="{LIME}"/>')
def flag(x, y): return _g(f'translate({x} {y})', f'<path d="M-78 0Q-58 -44 2 -44Q62 -44 86 0Z" fill="{TEAL}"/><path d="M0 -44V-230" stroke="{W}" stroke-width="8"/><path d="M4 -228H98L76 -196L98 -164H4Z" fill="{LIME}"/>')
def pencil(tr): return _g(tr, f'<path d="M42 -21H196Q216 -21 216 0Q216 21 196 21H42Z" fill="{LIME}"/><path d="M172 -21V21"/><path d="M0 0L42 -21V21Z" fill="{INK}"/>')
def shovel(tr): return _g(tr, f'<rect x="-8" y="-262" width="16" height="170" fill="#fff"/><path d="M-32 -300H32V-284Q32 -258 8 -258H-8Q-32 -258 -32 -284Z" fill="{TEAL}"/><path d="M-38 -104H38V-50Q38 -20 0 0Q-38 -20 -38 -50Z" fill="{LIME}"/><path d="M0 -104V-58"/>')
def train(x, y, f='#fff'): return _g(f'translate({x} {y})', f'<path d="M-62 34V-14Q-62 -44 -30 -44H62V34Z" fill="{f}"/><rect x="-44" y="-26" width="34" height="26" rx="5" fill="#fff"/><rect x="6" y="-26" width="38" height="26" rx="5" fill="#fff"/><circle cx="-32" cy="38" r="12" fill="#fff"/><circle cx="32" cy="38" r="12" fill="#fff"/><path d="M-86 54H86M-60 54V64M-20 54V64M20 54V64M60 54V64M-30 -44V-60H-10V-44"/><path d="M80 -22H100M80 0H112M80 22H96" stroke="{TEAL}"/>')
def bubbles(pts, c='#2B6A80'): return f'<g fill="none" stroke="{c}" stroke-width="4">' + ''.join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x, y, r in pts) + '</g>'
def wave(y, amp=14): return f'M-10 {y}' + ''.join(f'Q{x+45} {y-amp} {x+90} {y}T{x+180} {y}' for x in range(-10, 1090, 180))
def below(y, y2=1360, f=NAVY):
    """Full-bleed band under a wavy line: water, ground, or a second scene layer."""
    return f'<path d="{wave(y)}V{y2}H-10Z" fill="{f}"/><path d="{wave(y)}" fill="none" stroke="{INK}" stroke-width="6"/>' + (f'<path d="M-10 {y2}H1090" stroke="{INK}" stroke-width="6"/>' if y2 < 1350 else '')
def trail(d): return f'<path d="{d}" fill="none" stroke="{LIME}" stroke-width="7" stroke-dasharray="4 20" stroke-linecap="round"/>'

# ---------- export ----------
JS = '''window.ready=(async()=>{await Promise.all([...document.fonts].map(f=>f.load()));const notes=[];
document.querySelectorAll('.fit').forEach(e=>{const m=+e.dataset.max,w=e.getComputedTextLength();if(w>m+6){const s=+e.getAttribute('font-size'),n=s*m/w;e.setAttribute('font-size',n.toFixed(1));notes.push('shrunk '+s+' -> '+n.toFixed(0)+': '+e.textContent)}});
document.querySelectorAll('.chip').forEach(e=>{const w=e.getComputedTextLength(),s=+e.getAttribute('font-size'),x=+e.getAttribute('x'),y=+e.getAttribute('y'),r=document.createElementNS('http://www.w3.org/2000/svg','rect');for(const[k,v]of Object.entries({x:x-w-26,y:y-s*1.13,width:w+52,height:s*1.65,rx:22,fill:e.dataset.bg}))r.setAttribute(k,v);e.before(r)});
return notes})();'''
NODE = '''const{chromium}=require('playwright');(async()=>{const[,,dir,n]=process.argv;const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:2});await p.goto('file://'+dir+'/index.html');(await p.evaluate(()=>window.ready)).forEach(x=>console.log(x));for(let i=1;i<=n;i++)await p.locator('#s'+i).screenshot({path:dir+'/png/slide-'+i+'.png'});await p.pdf({path:dir+'/carousel.pdf',width:'1080px',height:'1350px',printBackground:true,preferCSSPageSize:true});await b.close()})().catch(e=>{console.error(e);process.exit(1)})'''

def _css():
    o = ''
    def face(fam, w, file, rng=''):
        d = base64.b64encode(open(os.path.join(FONTS, file), 'rb').read()).decode()
        return f"@font-face{{font-family:{fam};font-weight:{w};src:url(data:font/woff2;base64,{d}){';unicode-range:'+rng if rng else ''}}}\n"
    for w in (400, 500, 600, 700):
        o += face('Plex', w, f'ibm-plex-sans-arabic-arabic-{w}-normal.woff2', 'U+0600-06FF,U+200C-200E,U+FE70-FEFF')
        o += face('Plex', w, f'ibm-plex-sans-arabic-latin-{w}-normal.woff2', 'U+0000-00FF,U+2000-206F')
    for w in (500, 700): o += face('Hand', w, f'playpen-sans-arabic-arabic-{w}-normal.woff2')
    return o

def _render(out, n):
    try:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as pw:
            br = pw.chromium.launch(); p = br.new_page(viewport={'width': 1080, 'height': 1350}, device_scale_factor=2)
            p.goto('file://' + out + '/index.html')
            for x in p.evaluate('() => window.ready'): print(x)
            for i in range(1, n+1): p.locator(f'#s{i}').screenshot(path=f'{out}/png/slide-{i}.png')
            p.pdf(path=f'{out}/carousel.pdf', width='1080px', height='1350px', print_background=True, prefer_css_page_size=True); br.close()
        return
    except Exception as e: first = e
    if not shutil.which('node'): raise SystemExit(f'Playwright with Chromium is needed (pip install playwright): {first}')
    env = dict(os.environ)
    if 'NODE_PATH' not in env and shutil.which('npm'): env['NODE_PATH'] = subprocess.run(['npm', 'root', '-g'], capture_output=True, text=True).stdout.strip()
    subprocess.run(['node', '-', out, str(n)], input=NODE, text=True, check=True, env=env)

def build(slides, out, title):
    out = os.path.abspath(out); png = os.path.join(out, 'png'); os.makedirs(png, exist_ok=True)
    for f in os.listdir(png):
        if re.fullmatch(r'slide-\d+\.png', f): os.remove(os.path.join(png, f))
    html = ''.join(f'<section id="s{i}">{s}</section>' for i, s in enumerate(slides, 1))
    for m in re.findall(r'[^<>]*[\u0600-\u06ff»]\s*(?:\.\.|…)[^<>]*', html): print('REPLACE DOTS WITH A COMMA:', m)
    open(os.path.join(out, 'index.html'), 'w', encoding='utf-8').write(f'''<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><title>{title}</title><style>
{_css()}@page{{size:1080px 1350px;margin:0}}*{{-webkit-print-color-adjust:exact;print-color-adjust:exact}}body{{margin:0}}section{{width:1080px;height:1350px;overflow:hidden;break-after:page}}section:last-of-type{{break-after:auto}}svg{{display:block}}text{{font-family:Plex;direction:rtl;text-anchor:start}}</style></head><body>{html}<script>{JS}</script></body></html>''')
    _render(out, len(slides))
    pdf = os.path.join(out, 'carousel.pdf')
    try:  # Chromium rounds the page height up; trim the hairline
        from pypdf import PdfWriter; from pypdf.generic import RectangleObject as Q
        w = PdfWriter(clone_from=pdf)
        for p in w.pages:
            h = float(p.mediabox.height); q = Q([0, h-1012.5, 810, h]); p.mediabox = q; p.cropbox = q; p.trimbox = q; p.bleedbox = q; p.artbox = q
        w.add_metadata({'/Title': title}); w.write(pdf)
    except ImportError: print('pypdf missing: PDF kept untrimmed')
    try:
        from PIL import Image
        c = 4; r = -(-len(slides)//c); o = Image.new('RGB', (c*560-20, r*695-20), '#fff')
        for i in range(len(slides)): o.paste(Image.open(f'{png}/slide-{i+1}.png').convert('RGB').resize((540, 675)), ((i % c)*560, (i//c)*695))
        o.save(os.path.join(out, 'overview.png'))
    except ImportError: pass
    print(f'{len(slides)} slides -> {out}')
