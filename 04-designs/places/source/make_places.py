"""Places carousel «وين باش نمشيو؟» — five postcards from the Djerid and a map.

  python make_places.py [1 2 ...]   -> ../../exports/NEW_13-16-dec_v4/6-places/

Photos: 02-photos/places/ (SOURCES.md lists authors and licences; credit them in the caption).
The program is not final, so no slide says which day a place is visited.
7 slides, 1080x1350 (4:5), rendered at 2x.
"""
import sys, shutil
from pathlib import Path
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
BUILD = HERE / '_build'
OUT = ROOT / '04-designs' / 'exports' / 'NEW_13-16-dec_v4' / '6-places'
TAG = '_13-16dec-v4'
CHROME = '/usr/bin/google-chrome'
sys.path.insert(0, str(ROOT / '04-designs' / 'teaser' / 'source'))
sys.path.insert(0, str(ROOT / '04-designs' / 'registration' / 'source'))
import make_teaser as T
import make_registration as R

C, x3d = T.C, T.x3d
INK, PAPER = '#241F3A', '#FBF6EC'
PH = '../../../../02-photos/places/'
MOT = '../../../../03-identity/motifs/'
SEAL = '../../../../03-identity/campaign/WinterCamp-Seal-transparent.png'
N = 7
DATES = '13 ← 16 ديسمبر 2026'
PHONES = '<span dir="ltr" style="white-space:nowrap">22 882 867 · 97 711 600</span>'

PLACES = [  # key, name, where, latin stamp, fact, photo, object-position
    ('sidi', 'سيدي بوهلال', 'دقاش · توزر', 'SIDI BOUHLEL', 'هذا الوادي تصوّرت فيه مشاهد من <b>حرب النجوم</b> و<b>إنديانا جونز</b>... وزيد يحمل اسم الولي اللي مقامو الأبيض يبان من بعيد.', 'sidi-bouhlel.jpg', '50% 60%'),
    ('chebika', 'الشبيكة', 'واحة جبلية · توزر', 'CHEBIKA', 'قرية قديمة مبنية في الجبل، والماء يخرج من بين الصخور ويسقي واحة كاملة في قلب الصحراء.', 'chebika.jpg', '50% 50%'),
    ('tamerza', 'تمغزة', 'واحة جبلية · توزر', 'TAMERZA', '<b>أكبر واحة جبلية في تونس</b>، وفيها شلال يطيح من بين الصخور الذهبية.', 'tamerza.jpg', '30% 50%'),
    ('chakwak', 'شاق واق', 'توزر', 'CHAK WAK', 'حديقة في وسط النخيل تسافر بيك عبر التاريخ: من الديناصورات حتى الحضارات القديمة.', 'chak-wak.jpg', '50% 45%'),
]

# ---------------------------------------------------------------- pieces

def header(i):
    return f'''<div style="position:absolute;top:40px;right:70px;text-align:right">
<div style="font-family:Lalezar;font-size:66px;line-height:1;{x3d(C['cream'], C['emberdeep'], 7, False)}">وين باش نمشيو؟</div>
<div style="font-family:'Reem Kufi';font-weight:700;font-size:28px;color:{C['amber']};margin-top:10px">مخيم الشتاء 2026 · دقاش، توزر</div></div>
<div style="position:absolute;top:56px;left:70px;background:{C['cream']};color:{C['night']};font-family:Lalezar;font-size:44px;line-height:1;padding:14px 26px 10px;border-radius:999px;direction:ltr">{i} / {N}</div>'''

def stamp(text, x, y, rot=-12, size=1.0):
    s = lambda v: round(v*size)
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{s(230)}px;height:{s(230)}px;transform:rotate({rot}deg);border-radius:50%;'
            f'border:{s(6)}px solid {C["ember"]};box-shadow:inset 0 0 0 {s(8)}px rgba(255,250,238,.0),inset 0 0 0 {s(11)}px {C["ember"]};color:{C["ember"]};'
            f'display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;opacity:.92;background:rgba(255,250,238,.5)">'
            f'<div style="font-family:Alexandria;font-weight:900;font-size:{s(26 if len(text) <= 8 else 19)}px;letter-spacing:1px;line-height:1.1;direction:ltr">{text}</div>'
            f'<div style="width:{s(150)}px;border-top:{s(3)}px dashed {C["ember"]};margin:{s(8)}px 0"></div>'
            f'<div style="font-family:Alexandria;font-weight:800;font-size:{s(22)}px;direction:ltr">DEC · 2026</div></div>')

def postage(x, y, rot=6):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:150px;height:176px;transform:rotate({rot}deg);background:#FFFDF7;padding:12px;'
            f'box-shadow:0 6px 14px rgba(60,30,10,.25);outline:4px dashed #FFFDF7;outline-offset:-2px">'
            f'<div style="width:100%;height:100%;background:{C["night"]};display:flex;align-items:center;justify-content:center">'
            f'<img src="{SEAL}" alt="" style="width:112px"></div></div>')

def arch_photo(src, pos, top, side, h):
    w = 1080 - 2*70 - 2*side
    return f'''<div style="position:absolute;top:{top}px;left:{side}px;right:{side}px;height:{h}px;border-radius:{w//2}px {w//2}px 0 0;
background:url({MOT}brick-tile.svg);background-size:60px;padding:16px;box-shadow:0 8px 18px rgba(60,30,10,.25)">
<div style="width:100%;height:100%;border-radius:{w//2-16}px {w//2-16}px 0 0;overflow:hidden;box-shadow:0 0 0 4px {C['cream']}">
<img src="{PH}{src}" alt="" style="width:100%;height:100%;object-fit:cover;object-position:{pos};filter:contrast(1.05) saturate(1.1)"></div></div>'''

def card(inner, rot, top=170, bottom=110):
    return f'''<div style="position:absolute;top:{top}px;left:70px;right:70px;bottom:{bottom}px;transform:rotate({rot}deg);
background:radial-gradient(120% 90% at 50% 30%,{PAPER} 0%,#F3E7CE 80%,#E9D8B4 100%);border-radius:10px;
box-shadow:0 30px 60px rgba(0,0,0,.5),0 6px 14px rgba(0,0,0,.3)">{inner}</div>'''

def name_block(name, where, fact, top):
    return f'''<div style="position:absolute;top:{top}px;right:56px;left:56px;direction:rtl">
<div style="display:flex;align-items:flex-end;justify-content:space-between;gap:20px">
<div style="font-family:Lalezar;font-size:104px;line-height:1.05;white-space:nowrap;{x3d(C['night'], C['ember'], 5, False)}">{name}</div>
<div style="font-family:'Reem Kufi';font-weight:700;font-size:30px;color:{C['mortar']};border:3px dashed {C['brick']};border-radius:999px;padding:4px 22px 8px;margin-bottom:18px;white-space:nowrap">{where}</div></div>
<div style="font-family:'Aref Ruqaa';font-weight:700;font-size:42px;color:{C['ember']};margin-top:6px">تعرف إلّي...</div>
<div style="font-weight:600;font-size:33px;line-height:1.5;color:{INK}">{fact}</div></div>'''

def polaroid(src, pos, x, y, w, h, rot, cap=None, tape=True):
    cap_html = f'<div style="position:absolute;left:0;right:0;bottom:6px;text-align:center;font-family:\'Aref Ruqaa\';font-weight:700;font-size:34px;color:{INK}">{cap}</div>' if cap else ''
    tp = ('<div style="position:absolute;top:-22px;left:50%;margin-left:-70px;width:140px;height:44px;background:rgba(242,181,68,.62);transform:rotate(-4deg);'
          'clip-path:polygon(0 8%,4% 0,8% 10%,12% 0,100% 0,96% 12%,100% 24%,96% 40%,100% 56%,96% 72%,100% 88%,96% 100%,0 100%,4% 86%,0 70%,4% 54%,0 38%,4% 22%)"></div>') if tape else ''
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h + (70 if cap else 22)}px;background:#FFFDF7;padding:11px;transform:rotate({rot}deg);'
            f'box-shadow:0 18px 34px rgba(0,0,0,.45)">{tp}<img src="{PH}{src}" alt="" style="width:100%;height:{h}px;object-fit:cover;object-position:{pos};display:block">{cap_html}</div>')

def swipe(top, text='اسحب واكتشف'):
    return (f'<div style="position:absolute;top:{top}px;left:50%;transform:translateX(-50%);display:flex;align-items:center;gap:16px;background:{C["ember"]};color:{C["cream"]};'
            f'font-weight:800;font-size:42px;padding:12px 38px 16px;border-radius:999px;white-space:nowrap;box-shadow:0 12px 26px rgba(0,0,0,.4)">{text}'
            f'<svg width="42" height="42" viewBox="0 0 24 24" fill="none" stroke="{C["cream"]}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M19 12H5M11 6l-6 6 6 6"/></svg></div>')

# ---------------------------------------------------------------- map (schematic, north up)

POS = {  # schematic, north up: the mountain oases in the north-west, Tozeur south-west of Degache, the chott in the south
    'tamerza': ('تمغزة', 'tamerza.jpg', 240, 430, 170), 'chebika': ('الشبيكة', 'chebika.jpg', 330, 690, 170),
    'sidi': ('سيدي بوهلال', 'sidi-bouhlel.jpg', 820, 570, 170), 'camp': ('فضاء بادي · مخيمنا', 'badi-night.jpg', 690, 880, 220),
    'chakwak': ('شاق واق', 'chak-wak.jpg', 350, 965, 170)}

def map_slide():
    cx, cy = POS['camp'][2:4]
    svg = [f'<svg width="1080" height="1350" viewBox="0 0 1080 1350" style="position:absolute;inset:0">',
           f'<path d="M0 1080 Q180 1030 420 1060 Q640 1092 820 1050 Q960 1020 1080 1040 L1080 1160 L0 1160 Z" fill="#E9E1CF" opacity=".14"/>',
           f'<text x="540" y="1132" text-anchor="middle" font-family="Reem Kufi" font-weight="700" font-size="30" fill="#E9E1CF" opacity=".6">شط الجريد</text>',
           ''.join(f'<path d="M{x} {y} l40 -54 l40 54 Z" fill="none" stroke="{C["sand"]}" stroke-width="3" opacity=".45"/>' for x, y in [(60, 600), (420, 470), (470, 590), (90, 330)])]
    for k in ('tamerza', 'chebika', 'sidi', 'chakwak'):
        x, y = POS[k][2:4]
        svg.append(f'<path d="M{cx} {cy} Q{(cx+x)/2 + 50} {(cy+y)/2 - 60} {x} {y}" fill="none" stroke="{C["amber"]}" stroke-width="5" stroke-dasharray="2 16" stroke-linecap="round"/>')
    svg.append('</svg>')
    badges = ''
    for k, (name, src, x, y, d) in POS.items():
        camp = k == 'camp'
        badges += (f'<div style="position:absolute;left:{x - d//2}px;top:{y - d//2}px;width:{d}px;text-align:center">'
                   f'<img src="{PH}{src}" alt="" style="width:{d}px;height:{d}px;border-radius:50%;object-fit:cover;border:7px solid {C["ember"] if camp else C["cream"]};box-shadow:0 10px 22px rgba(0,0,0,.5)">'
                   f'<div style="font-family:Lalezar;font-size:{42 if camp else 38}px;line-height:1.1;color:{C["amber"] if camp else C["cream"]};white-space:nowrap;margin:2px -90px 0">{name}</div></div>')
    return (1080, 1350, f'''{T.end_sky('s7')}
{''.join(svg)}
{R.logos(30, 96, 80, 30)}
<div class="big" style="top:140px;font-size:92px;{x3d(C['cream'], C['emberdeep'], 9)}">5 بلايص · 4 أيام</div>
{badges}
<div style="position:absolute;top:1168px;left:0;right:0;text-align:center;font-family:'Aref Ruqaa';font-weight:700;font-size:44px;color:{C['amber']}">ابعثها لصاحبك اللي لازمو يجي معاك</div>
<div style="position:absolute;top:1238px;left:0;right:0;text-align:center;font-weight:800;font-size:30px;color:{C['cream']};direction:rtl">{DATES} · للتسجيل {PHONES}</div>
{R.frieze(44)}''')

# ---------------------------------------------------------------- slides

def slides():
    P = {}
    cov = (polaroid('tamerza.jpg', '30% 50%', 100, 520, 400, 250, -6, 'تمغزة')
           + polaroid('sidi-bouhlel.jpg', '50% 60%', 580, 500, 400, 250, 5, 'سيدي بوهلال')
           + polaroid('chak-wak.jpg', '50% 45%', 110, 880, 400, 230, 4, 'شاق واق')
           + polaroid('chebika.jpg', '50% 50%', 580, 860, 400, 230, -4, 'الشبيكة'))
    P[1] = (1080, 1350, f'''{T.end_sky('s1')}
{R.logos(34, 112, 94, 34)}
<div class="big" style="top:180px;font-size:150px;{x3d(C['cream'], C['emberdeep'], 14)}">وين باش نمشيو؟</div>
<div class="ruqaa" style="top:376px;font-size:54px;color:{C['amber']}">شلالات، واحات ووادي حرب النجوم...</div>
{cov}
{swipe(1208)}
{R.frieze(44)}''')
    # 2 · the camp
    camp = (polaroid('badi-night.jpg', '50% 50%', 470, 40, 380, 470, 4, 'الليل بين النخيل')
            + polaroid('badi-fire.jpg', '50% 65%', 70, 70, 360, 440, -5, 'نار المخيم')
            + stamp('ESPACE BADI', 330, 470, -10, .85)
            + name_block('فضاء بادي', 'دقاش · توزر',
                         'هنا مخيمنا: خيام في قلب غابة النخيل، نار في الليل ونجوم الجريد... وهنا باش نباتو 3 ليالي.', 640))
    P[2] = (1080, 1350, f'''{T.end_sky('s2')}{header(2)}{card(camp, -1)}{R.frieze(44)}''')
    for i, (k, name, where, latin, fact, src, pos) in enumerate(PLACES):
        rot = (1, -1)[i % 2]
        body = (arch_photo(src, pos, 34, 34, 620) + postage(40, 26, -6)
                + stamp(latin, 640 if i % 2 else 40, 470, (-12, 10)[i % 2], .9)
                + name_block(name, where, fact, 672))
        P[3 + i] = (1080, 1350, f'''{T.end_sky(f's{3+i}')}{header(3+i)}{card(body, rot)}{R.frieze(44)}''')
    P[7] = map_slide()
    return P

def build(only=None):
    BUILD.mkdir(exist_ok=True); OUT.mkdir(parents=True, exist_ok=True)
    shutil.copy(ROOT / '03-identity/motifs/grain.png', BUILD / 'grain.png')
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME, args=['--force-color-profile=srgb'])
        for i, (W, H, inner) in slides().items():
            if only and str(i) not in only: continue
            f = BUILD / f'places-{i}.html'; f.write_text(R.doc(W, H, inner, f'places {i}'), encoding='utf-8')
            pg = b.new_page(viewport={'width': W, 'height': H}, device_scale_factor=2)
            pg.goto(f.as_uri()); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(500)
            out = OUT / f'WinterCamp-Places-Carousel-{i}-4x5{TAG}.jpg'
            pg.locator('#stage').screenshot(path=str(out), type='jpeg', quality=92); pg.close(); print(out.name)
        b.close()

if __name__ == '__main__':
    build(set(sys.argv[1:]) or None)
