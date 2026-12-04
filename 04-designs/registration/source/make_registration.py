"""Registration pack: posters and stories that send people to the sign-up form.

  python make_registration.py [names]   -> ../../exports/NEW_13-16-dec_v4/4-registration/

Every design carries the QR code of the Google Form (checked with a scanner), the camp facts,
the phone, and the group's Facebook page and Instagram account. Backgrounds are stills taken
from the Reel's footage (_build/stills/<name>.jpg, written by make_reel.py); until those exist
the camp's own photos stand in.
"""
import os, sys
from pathlib import Path
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
BUILD = HERE / '_build'
OUT = ROOT / '04-designs' / 'exports' / 'NEW_13-16-dec_v4' / '4-registration'
TAG = '_13-16dec-v4'
CHROME = os.environ.get('CHROME', '/usr/bin/google-chrome')
sys.path.insert(0, str(ROOT / '04-designs' / 'teaser' / 'source'))
import make_teaser as T            # palette, extruded type, starry ground

C, x3d = T.C, T.x3d
FORM = 'https://docs.google.com/forms/d/e/1FAIpQLSeqvGUF8-jSKILEyUHz2Q5GE-tIob0drvqJNNzsG9LsQK7rUQ/viewform'
IG = '@girlscout.hiboun'
FB = 'فوج كشافة هيبون Scout'   # the page is «صفحة فوج كشافة هيبون Scout»
PHONES = ['22 882 867', '97 711 600']
PHONE = ' · '.join(PHONES)
PHONE_LINES = '<br>'.join(f'<span dir="ltr" style="white-space:nowrap">{n}</span>' for n in PHONES)   # one number per line, never split
L = '../../../../03-identity/logos/'
F = '../../../../03-identity/fonts/'

FALLBACK = {'caravan': 'hero-tent-sunset.jpg', 'dunes': 'hero-tent-sunset.jpg', 'palms': 'palm-tent.jpg',
            'campfire': 'fire-tents.jpg', 'stars': 'night-lights.jpg', 'walk': 'hero-tent-sunset.jpg', 'hiker': 'hero-tent-sunset.jpg'}

def bg(name):
    """Full-resolution frame from the original 4K footage (hires/), else a Reel frame (stills/), else our own photo."""
    for d in ('hires', 'stills'):
        if (BUILD / d / f'{name}.jpg').exists():
            return f'{d}/{name}.jpg'
    return f'../../../../02-photos/graded/{FALLBACK[name]}'

def qr(size):
    svg = (HERE / 'qr-form.svg').read_text()
    return svg.replace('<svg ', f'<svg width="{size}" height="{size}" role="img" aria-label="رمز QR لاستمارة التسجيل" ', 1)

# ---------------------------------------------------------------- pieces

def logos(top, h_seal=150, h_unit=124, gap=40):
    return f'''<div style="position:absolute;top:{top}px;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:{gap}px;direction:rtl">
<img src="{L}unit-scouts-abdelmajid-attia.png" alt="فرقة عبد المجيد عطية للكشافة" style="height:{h_unit}px">
<img src="{L}fawj-hiboun-seal.png" alt="فوج هيبون" style="height:{h_seal}px;width:{h_seal}px;border-radius:50%;box-shadow:0 0 0 5px rgba(246,235,215,.2)">
<img src="{L}unit-guides-bchira-ben-mrad.png" alt="مرشدات بشيرة بن مراد" style="height:{int(h_unit*.93)}px"></div>'''

def photo(name, pos='50% 50%', shade='bottom'):
    grad = {'bottom': 'linear-gradient(180deg,rgba(12,16,41,.55) 0%,rgba(12,16,41,.15) 28%,rgba(12,16,41,.55) 52%,rgba(12,16,41,.94) 74%,#0C1029 100%)',
            'full': 'linear-gradient(180deg,rgba(12,16,41,.7) 0%,rgba(12,16,41,.55) 40%,rgba(12,16,41,.9) 100%)'}[shade]
    return (f'<img src="{bg(name)}" alt="" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:{pos};filter:contrast(1.06) saturate(1.12)">'
            f'<div style="position:absolute;inset:0;background:{grad}"></div>')

def chips(items, top, size=34):
    cells = ''.join(f'<span style="background:rgba(246,235,215,.12);border:2px solid rgba(246,235,215,.35);border-radius:999px;padding:6px 22px 10px;white-space:nowrap">{t}</span>' for t in items)
    return f'<div style="position:absolute;top:{top}px;left:40px;right:40px;display:flex;flex-wrap:wrap;justify-content:center;gap:14px;font-weight:700;font-size:{size}px;color:{C["cream"]};direction:rtl">{cells}</div>'

def qr_card(size, label='امسح وسجّل', sub='أو الرابط في البايو'):
    return f'''<div style="background:#FBF6EC;border-radius:28px;padding:22px 22px 18px;box-shadow:0 18px 40px rgba(0,0,0,.45);text-align:center;color:{C['night']}">
{qr(size)}
<div style="font-family:Lalezar;font-size:{max(34, size//6)}px;line-height:1.1;margin-top:8px">{label}</div>
<div style="font-weight:700;font-size:{max(18, size//14)}px;color:#5A4A3A">{sub}</div></div>'''

def prices(size=1.0):
    p = lambda v: round(v*size)
    st = lambda num, a, b, bgc, fg: (f'<div style="width:{p(168)}px;height:{p(168)}px;border-radius:50%;background:{bgc};color:{fg};display:flex;flex-direction:column;align-items:center;justify-content:center;box-shadow:0 10px 24px rgba(0,0,0,.35);transform:rotate({-6 if num == 100 else 5}deg)">'
                                     f'<div style="font-family:Lalezar;font-size:{p(64)}px;line-height:1">{num}<span style="font-size:{p(34)}px"> د</span></div>'
                                     f'<div style="font-weight:800;font-size:{p(18)}px;line-height:1.15;text-align:center">{a}<br>{b}</div></div>')
    return (f'<div style="display:flex;gap:{p(14)}px;direction:rtl">' + st(100, 'للمنخرطين', '', C['amber'], C['night'])
            + st(120, 'لغير', 'المنخرطين', C['night2'], C['cream']).replace('background:#1A2150', f'background:{C["night2"]};border:{p(4)}px solid {C["amber"]}') + '</div>')

def socials(size=30, color=None, stack=True):
    color = color or C['cream']
    ic_fb = f'<span style="display:inline-flex;align-items:center;justify-content:center;width:{size+16}px;height:{size+16}px;border-radius:50%;background:{C["sea"]};color:{C["night"]};font-family:Alexandria;font-weight:900;font-size:{size-2}px">f</span>'
    ic_ig = f'<span style="display:inline-flex;align-items:center;justify-content:center;width:{size+16}px;height:{size+16}px;border-radius:50%;background:{C["ember"]};color:{C["cream"]};font-family:Alexandria;font-weight:900;font-size:{size-4}px">@</span>'
    ic_ph = f'<span style="display:inline-flex;align-items:center;justify-content:center;width:{size+16}px;height:{size+16}px;border-radius:50%;background:{C["amber"]}"><svg width="{size-4}" height="{size-4}" viewBox="0 0 24 24" fill="none" stroke="{C["night"]}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 3h3l2 5-2.5 1.5a11 11 0 0 0 7 7L16 14l5 2v3a2 2 0 0 1-2 2A16 16 0 0 1 3 5a2 2 0 0 1 2-2z"/></svg></span>'
    row = lambda ic, txt, ltr=False: f'<div style="display:flex;align-items:center;gap:14px">{ic}<span {"dir=ltr" if ltr else ""} style="white-space:nowrap">{txt}</span></div>'
    d = 'column' if stack else 'row'
    return (f'<div style="display:flex;flex-direction:{d};gap:{12 if stack else 34}px;font-weight:700;font-size:{size}px;color:{color};direction:rtl;align-items:{"flex-start" if stack else "center"};justify-content:center">'
            + row(ic_fb, f'فيسبوك · {FB}') + row(ic_ig, f'إنستغرام · <span dir="ltr">{IG}</span>') + row(ic_ph, f'للاستفسار · <span dir="ltr">{PHONE}</span>') + '</div>')

def frieze(h=56):
    return f'<div style="position:absolute;bottom:0;left:0;right:0;height:{h}px;background:url(../../../../03-identity/motifs/brick-frieze.svg) repeat-x;background-size:auto {h}px;border-top:4px solid {C["amber"]}"></div>'

def headline(text, top, size, face=None, side=None, depth=16):
    return f'<div class="big" style="top:{top}px;font-size:{size}px;{x3d(face or C["cream"], side or C["emberdeep"], depth)}">{text}</div>'

def ruqaa(text, top, size, color=None):
    return f'<div class="ruqaa" style="top:{top}px;font-size:{size}px;color:{color or C["amber"]}">{text}</div>'

FACTS = ['13 ← 16 ديسمبر', '4 أيام و3 ليالي', 'دقاش، توزر', 'فتية وفتيات · 12–17 سنة']

# ---------------------------------------------------------------- designs (W, H, html)

def feed():
    return 1080, 1350, f'''{photo('caravan', '50% 62%')}
{logos(40, 130, 108)}
{ruqaa('بلاصتك في الحكاية تستنّى فيك…', 214, 60)}
{headline('التسجيل مفتوح', 300, 158)}
<div style="position:absolute;top:510px;left:0;right:0;text-align:center;font-family:'Reem Kufi';font-weight:700;font-size:44px;color:{C['sand']}">مخيم الشتاء · كشافة ومرشدات فوج هيبون</div>
{chips(FACTS, 590, 32)}
<div style="position:absolute;top:780px;right:60px;width:560px;display:flex;flex-direction:column;gap:34px;align-items:flex-start">{prices(1.0)}{socials(26)}</div>
<div style="position:absolute;top:760px;left:56px">{qr_card(290)}</div>
{frieze(50)}'''

def story():
    return 1080, 1920, f'''{photo('stars', '50% 50%', 'full')}
{logos(170, 150, 124)}
{ruqaa('بلاصتك في الحكاية تستنّى فيك…', 380, 66)}
{headline('سجّل توّا!', 450, 250)}
{chips(FACTS, 760, 34)}
<div style="position:absolute;top:920px;left:0;right:0;display:flex;justify-content:center">{qr_card(400, 'امسح وسجّل', 'أو اضغط على الرابط تحت')}</div>
<div style="position:absolute;top:1530px;left:0;right:0;display:flex;justify-content:center">{socials(30, stack=True)}</div>
{frieze(56)}'''

def a4():
    s = 1  # 794 x 1123, printed as PDF
    return 794, 1123, f'''{photo('caravan', '50% 60%')}
{logos(36, 112, 92, 34)}
{ruqaa('بلاصتك في الحكاية تستنّى فيك…', 178, 46)}
{headline('التسجيل مفتوح', 236, 112, depth=11)}
<div style="position:absolute;top:388px;left:0;right:0;text-align:center;font-family:'Reem Kufi';font-weight:700;font-size:31px;color:{C['sand']}">مخيم الشتاء · كشافة ومرشدات فوج هيبون</div>
{chips(FACTS, 446, 23)}
<div style="position:absolute;top:580px;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:44px;direction:rtl">{prices(.86)}{qr_card(250, 'امسح وسجّل', 'بكاميرا التليفون')}</div>
<div style="position:absolute;top:940px;left:0;right:0;display:flex;justify-content:center">{socials(21)}</div>
{frieze(44)}'''

def carousel():
    pages = {}
    pages['Carousel-1'] = (1080, 1350, f'''{photo('hiker', '50% 30%')}
{logos(40, 120, 100)}
{ruqaa('شنوّة ينتظرك هالشتاء؟', 820, 72)}
{headline('4 أيام في الجريد', 920, 170)}
<div style="position:absolute;top:1160px;left:50%;transform:translateX(-50%);display:flex;align-items:center;gap:16px;background:{C['cream']};color:{C['night']};font-weight:800;font-size:42px;padding:12px 38px 16px;border-radius:999px;white-space:nowrap">كل التفاصيل · اسحبوا
<svg width="42" height="42" viewBox="0 0 24 24" fill="none" stroke="{C['ember']}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M19 12H5M11 6l-6 6 6 6"/></svg></div>''')
    chapters = [('الأحد 13 ديسمبر', 'نرحل', 'من بحر المهدية إلى واحة دقاش', 'caravan'),
                ('الإثنين 14 والثلاثاء 15', 'نكتشف', 'النخيل، الطوب ونجوم الجريد', 'palms'),
                ('الأربعاء 16 ديسمبر', 'نعود', 'بحكايات وأصدقاء جدد', 'campfire')]
    rows = ''.join(f'''<div style="display:flex;align-items:center;gap:28px;background:rgba(246,235,215,.08);border:2px solid rgba(246,235,215,.18);border-radius:28px;padding:18px;direction:rtl">
<img src="{bg(k)}" alt="" style="width:250px;height:250px;object-fit:cover;border-radius:20px;flex:none">
<div><div style="font-family:'Reem Kufi';font-weight:700;font-size:32px;color:{C['amber']}">الفصل {('الأول','الثاني','الثالث')[i]} · {d}</div>
<div style="font-family:Lalezar;font-size:92px;line-height:1.05;color:{C['cream']}">{v}</div>
<div style="font-size:32px;font-weight:600;color:{C['sand']}">{t}</div></div></div>''' for i, (d, v, t, k) in enumerate(chapters))
    pages['Carousel-2'] = (1080, 1350, f'''{T.end_sky('c2')}
{headline('الحكاية في 4 أيام', 60, 120, depth=12)}
<div style="position:absolute;top:250px;left:56px;right:56px;display:flex;flex-direction:column;gap:26px">{rows}</div>
{frieze(46)}''')
    facts = [('المكان', 'دقاش، توزر'), ('التاريخ', '13 ← 16 ديسمبر 2026'), ('المدة', '4 أيام و3 ليالي'),
             ('لمين؟', 'فتية وفتيات من 12 إلى 17 سنة'), ('الجماعة', 'كشافة ومرشدات فوج هيبون'), ('للاستفسار', PHONE_LINES)]
    cells = ''.join(f'''<div style="background:rgba(246,235,215,.08);border:2px solid rgba(246,235,215,.18);border-radius:24px;padding:20px 26px;direction:rtl">
<div style="font-family:'Reem Kufi';font-weight:700;font-size:30px;color:{C['amber']}">{k}</div>
<div style="font-weight:800;font-size:38px;line-height:1.25;color:{C['cream']}">{v}</div></div>''' for k, v in facts)
    pages['Carousel-3'] = (1080, 1350, f'''{T.end_sky('c3')}
{headline('كل المعلومات', 60, 130, depth=12)}
<div style="position:absolute;top:270px;left:56px;right:56px;display:grid;grid-template-columns:1fr 1fr;gap:20px">{cells}</div>
<div style="position:absolute;top:920px;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:40px">
<div style="font-family:'Reem Kufi';font-weight:700;font-size:40px;color:{C['sand']}">المعلوم</div>{prices(1.15)}</div>
{frieze(46)}''')
    steps = [('1', 'امسح الكود', 'أو افتح الرابط في البايو / في الصفحة'),
             ('2', 'عمّر الاستمارة مع وليّك', 'رقم الولي (واتساب) ومعلومات صحية بسيطة'),
             ('3', 'عندك سؤال؟', f'اتصل بـ<br>{PHONE_LINES}')]
    srows = ''.join(f'''<div style="display:flex;align-items:center;gap:24px;direction:rtl">
<div style="flex:none;width:96px;height:96px;border-radius:50%;background:{C['ember']};border:5px solid {C['cream']};color:{C['cream']};font-family:Lalezar;font-size:62px;line-height:100px;text-align:center">{n}</div>
<div><div style="font-family:Lalezar;font-size:58px;line-height:1.1;color:{C['cream']}">{a}</div><div style="font-size:30px;font-weight:600;color:{C['sand']}">{b}</div></div></div>''' for n, a, b in steps)
    pages['Carousel-4'] = (1080, 1350, f'''{T.end_sky('c4')}
{headline('كيفاش تسجّل؟', 56, 130, depth=12)}
<div style="position:absolute;top:270px;right:64px;width:560px;display:flex;flex-direction:column;gap:46px">{srows}</div>
<div style="position:absolute;top:300px;left:56px">{qr_card(290)}</div>
<div style="position:absolute;top:1010px;left:0;right:0;text-align:center" class="ruqaa"><span style="position:relative;font-size:60px;color:{C['amber']}">ما تفوّتش بلاصتك في الحكاية</span></div>
{frieze(46)}''')
    pages['Carousel-5'] = (1080, 1350, f'''{photo('stars', '50% 50%', 'full')}
{logos(56, 140, 116)}
{headline('سجّل توّا!', 240, 190)}
<div style="position:absolute;top:500px;left:0;right:0;display:flex;justify-content:center">{qr_card(330)}</div>
<div style="position:absolute;top:1010px;left:0;right:0;display:flex;justify-content:center">{socials(30)}</div>
{frieze(50)}''')
    return pages

def doc(W, H, inner, title):
    css = (ROOT / '04-designs/teaser/source/teaser.css').read_text(encoding='utf-8').replace('{F}', F)
    return f'''<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><title>{title}</title>
<style>{css}
#stage{{width:{W}px;height:{H}px}}</style></head><body><div id="stage">{inner}
<div id="grain"></div><div id="vig"></div></div></body></html>'''

NAMES = {'Feed': ('Feed-4x5', feed), 'Story': ('Story-9x16', story), 'Print-A4': ('Print-A4', a4)}

def build(only=None):
    import shutil
    BUILD.mkdir(exist_ok=True); OUT.mkdir(parents=True, exist_ok=True)
    shutil.copy(ROOT / '03-identity/motifs/grain.png', BUILD / 'grain.png')
    pages = {}
    for k, (suffix, fn) in NAMES.items():
        W, H, inner = fn(); pages[k] = (suffix, W, H, inner)
    for k, (W, H, inner) in carousel().items():
        pages[k] = (f'{k}-4x5', W, H, inner)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME, args=['--force-color-profile=srgb'])
        for k, (suffix, W, H, inner) in pages.items():
            if only and k not in only: continue
            f = BUILD / f'reg-{k}.html'; f.write_text(doc(W, H, inner, k), encoding='utf-8')
            if k == 'Print-A4':
                pg = b.new_page(viewport={'width': W, 'height': H})
                pg.goto(f.as_uri()); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(400)
                out = OUT / f'WinterCamp-Registration-{suffix}{TAG}.pdf'
                pg.pdf(path=str(out), width=f'{W}px', height=f'{H}px', print_background=True, margin={'top': '0', 'bottom': '0', 'left': '0', 'right': '0'})
                pg.close(); print(out.name)
                pg = b.new_page(viewport={'width': W, 'height': H}, device_scale_factor=2)
                pg.goto(f.as_uri()); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(300)
                pg.locator('#stage').screenshot(path=str(BUILD / 'preview-Print-A4.jpg'), type='jpeg', quality=90); pg.close()
                continue
            pg = b.new_page(viewport={'width': W, 'height': H}, device_scale_factor=2)
            pg.goto(f.as_uri()); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(400)
            out = OUT / f'WinterCamp-Registration-{suffix}{TAG}.jpg'
            pg.locator('#stage').screenshot(path=str(out), type='jpeg', quality=92); pg.close(); print(out.name)
        b.close()

if __name__ == '__main__':
    build(set(sys.argv[1:]) or None)
