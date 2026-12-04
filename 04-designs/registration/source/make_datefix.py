"""Date correction poster «تعديل في التاريخ»: the camp is 13 · 14 · 15 December (3 days, 2 nights),
not 13 → 16 as on the posters already shared.

  python make_datefix.py   -> ../../exports/OLD_13-15-dec/5-date-fix/  (version 3; dates are now 13–16 again)
                              WinterCamp-DateFix-Feed-4x5_13-15dec.jpg, -Story-9x16_13-15dec.jpg, -Print-A4_13-15dec.pdf

The old dates are shown struck through in ember, the right ones big in amber, then the three days,
the facts, and "the rest has not changed, registration is still open" with the form's QR code.
To strike a different set of old dates, change OLD.
"""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import make_registration as R                       # noqa: E402  (palette, logos, QR, frieze, page wrapper)

C, x3d = R.C, R.x3d
# Version 3 only (13–15 December, 4 Dec). Pinned so it reproduces those files and never writes into a later version.
OUT = R.ROOT / '04-designs' / 'exports' / 'OLD_13-15-dec' / '5-date-fix'
TAG = '_13-15dec'
PHONE = '22 882 867'
M = '../../../../03-identity/motifs/'
OLD = '13 · 14 · 15 · 16 ديسمبر'
NEW = '13 · 14 · 15'
DAYS = [('الأحد 13', 'نرحل'), ('الإثنين 14', 'نكتشف'), ('الثلاثاء 15', 'نعود')]

ICON_X = ('<svg width="{s}" height="{s}" viewBox="0 0 24 24" aria-hidden="true" style="flex:none"><circle cx="12" cy="12" r="11" fill="#E2552D"/>'
          '<path d="M8 8l8 8M16 8l-8 8" stroke="#F6EBD7" stroke-width="2.8" stroke-linecap="round"/></svg>')
ICON_OK = ('<svg width="{s}" height="{s}" viewBox="0 0 24 24" aria-hidden="true" style="flex:none"><circle cx="12" cy="12" r="11" fill="#F2B544"/>'
           '<path d="M7 12.5l3.2 3.2L17 9" stroke="#141833" stroke-width="2.8" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>')

def ground(W, H):
    return f'''<div style="position:absolute;inset:0;background:radial-gradient(120% 70% at 50% 38%,#232C6A 0%,#141833 55%,#0B0E28 100%)"></div>
<div style="position:absolute;inset:0;background:url({M}stars-tall.svg) top center/cover no-repeat;opacity:.9"></div>
<img src="{M}palm-a.svg" alt="" style="position:absolute;bottom:{round(H*.02)}px;right:-{round(W*.12)}px;height:{round(H*.42)}px;opacity:.55">
<img src="{M}palm-b.svg" alt="" style="position:absolute;bottom:{round(H*.02)}px;left:-{round(W*.14)}px;height:{round(H*.34)}px;opacity:.45;transform:scaleX(-1)">'''

def tag(top, s):
    """The ember «تنبيه» label, slightly tilted like a sticker."""
    return (f'<div style="position:absolute;top:{top}px;left:0;right:0;display:flex;justify-content:center">'
            f'<div style="background:{C["ember"]};color:{C["cream"]};font-family:Lalezar;font-size:{round(40*s)}px;line-height:1;padding:{round(10*s)}px {round(34*s)}px {round(16*s)}px;'
            f'border-radius:{round(14*s)}px;transform:rotate(-3deg);box-shadow:0 {round(8*s)}px 0 {C["emberdeep"]},0 {round(14*s)}px {round(26*s)}px rgba(0,0,0,.4)">تنبيه</div></div>')

def old_row(top, s):
    """The previous dates, faded and struck through twice by hand."""
    return f'''<div style="position:absolute;top:{top}px;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:{round(18*s)}px;direction:rtl">
{ICON_X.format(s=round(52*s))}
<span style="position:relative;display:inline-block;font-family:Lalezar;font-size:{round(62*s)}px;line-height:1.1;color:rgba(246,235,215,.68);white-space:nowrap;padding:0 {round(8*s)}px">{OLD}
<svg viewBox="0 0 100 40" preserveAspectRatio="none" aria-hidden="true" style="position:absolute;left:-4%;top:8%;width:108%;height:84%;overflow:visible">
<path d="M1,27 C25,22 55,19 99,12" stroke="{C['ember']}" stroke-width="{round(7*s)}" vector-effect="non-scaling-stroke" fill="none" stroke-linecap="round"/>
<path d="M3,33 C30,28 62,24 97,19" stroke="{C['ember']}" stroke-width="{round(4*s)}" vector-effect="non-scaling-stroke" fill="none" stroke-linecap="round" opacity=".8"/></svg></span></div>'''

def arrow(top, s):
    w = round(54*s)
    return (f'<div style="position:absolute;top:{top}px;left:0;right:0;display:flex;justify-content:center">'
            f'<svg width="{w}" height="{w}" viewBox="0 0 24 24" fill="none" stroke="{C["amber"]}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3v17M5 13l7 7 7-7"/></svg></div>')

def ok_label(top, s):
    return (f'<div style="position:absolute;top:{top}px;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:{round(14*s)}px;direction:rtl;'
            f'font-family:\'Reem Kufi\';font-weight:700;font-size:{round(42*s)}px;color:{C["amber"]}">{ICON_OK.format(s=round(46*s))}التواريخ الصحيحة</div>')

def days(top, s, W):
    cards = ''.join(f'''<div style="flex:1;background:rgba(246,235,215,.08);border:{max(2, round(2*s))}px solid rgba(246,235,215,.25);border-radius:{round(24*s)}px;padding:{round(12*s)}px {round(10*s)}px {round(16*s)}px;text-align:center">
<div style="font-family:'Reem Kufi';font-weight:700;font-size:{round(30*s)}px;color:{C['amber']}">{d}</div>
<div style="font-family:Lalezar;font-size:{round(58*s)}px;line-height:1.05;color:{C['cream']}">{v}</div></div>''' for d, v in DAYS)
    pad = round(70*s)
    return f'<div style="position:absolute;top:{top}px;left:{pad}px;right:{pad}px;display:flex;gap:{round(20*s)}px;direction:rtl">{cards}</div>'

def facts(top, s, fs=None):
    fs = fs or s
    chip = lambda t, hi=False: (f'<span style="background:{C["ember"] if hi else "rgba(246,235,215,.12)"};border:{max(2, round(2*s))}px solid {C["ember"] if hi else "rgba(246,235,215,.35)"};'
                                f'border-radius:999px;padding:{round(6*s)}px {round(24*s)}px {round(10*s)}px;white-space:nowrap">{t}</span>')
    return (f'<div style="position:absolute;top:{top}px;left:30px;right:30px;display:flex;flex-wrap:wrap;justify-content:center;gap:{round(14*s)}px;'
            f'font-weight:800;font-size:{round(33*fs)}px;color:{C["cream"]};direction:rtl">'
            + chip('3 أيام وليلتين', True) + chip('دقاش، توزر') + chip('فتية وفتيات · 12–17 سنة') + '</div>')

def qr_tile(px):
    return f'<div style="background:#FBF6EC;border-radius:{round(px*.12)}px;padding:{round(px*.07)}px;box-shadow:0 12px 30px rgba(0,0,0,.45);flex:none;line-height:0">{R.qr(px)}</div>'

def still_open(top, s, qr_px, left_pad):
    """Bottom row: QR + «the rest has not changed, registration is still open»."""
    return f'''<div style="position:absolute;top:{top}px;left:{left_pad}px;right:{left_pad}px;display:flex;align-items:center;gap:{round(30*s)}px;direction:rtl">
<div style="flex:1;text-align:right">
<div style="font-family:'Reem Kufi';font-weight:700;font-size:{round(32*s)}px;color:{C['sand']}">باقي التفاصيل ما تبدّلتش</div>
<div style="font-family:Lalezar;font-size:{round(56*s)}px;line-height:1.15;{x3d(C['cream'], C['emberdeep'], max(4, round(6*s)), blur=False)}">التسجيل مازال مفتوح</div>
<div style="font-weight:700;font-size:{round(27*s)}px;color:{C['cream']};margin-top:{round(6*s)}px">امسح الرمز ولا الرابط في البايو · <span dir="ltr">{PHONE}</span></div></div>
{qr_tile(qr_px)}</div>'''

def design(W, H, s, y, qr_px):
    """One layout for every size: s scales type, y gives the top of each block."""
    return f'''{ground(W, H)}
{R.logos(y['logos'], round(124*s), round(102*s), round(36*s))}
{tag(y['tag'], s)}
<div class="big" style="top:{y['head']}px;font-size:{round(118*s)}px;{x3d(C['cream'], C['emberdeep'], max(6, round(13*s)))}">تعديل في التاريخ</div>
{old_row(y['old'], s)}
{arrow(y['arrow'], s)}
{ok_label(y['ok'], s)}
<div class="big" style="top:{y['new']}px;font-size:{round(236*s)}px;line-height:1;{x3d(C['amber'], C['emberdeep'], max(8, round(18*s)))}">{NEW}</div>
<div class="big" style="top:{y['month']}px;font-size:{round(92*s)}px;{x3d(C['cream'], C['emberdeep'], max(5, round(9*s)))}">ديسمبر 2026</div>
{days(y['days'], s, W)}
{facts(y['facts'], s, y.get('fs'))}
{still_open(y['open'], s, qr_px, round(60*s))}
{R.frieze(round(48*s))}'''

LAYOUTS = {
    'Feed-4x5': (1080, 1350, 1.0, dict(logos=30, tag=160, head=232, old=370, arrow=452, ok=504, new=550, month=772, days=890, facts=1040, open=1112), 150),
    'Story-9x16': (1080, 1920, 1.1, dict(logos=190, tag=344, head=416, old=574, arrow=662, ok=732, new=784, month=1046, days=1180, facts=1350, open=1432, fs=1.0), 190),
    'Print-A4': (794, 1123, .74, dict(logos=28, tag=144, head=198, old=300, arrow=360, ok=400, new=436, month=600, days=696, facts=808, open=874), 150),
}

def main(only=None):
    OUT.mkdir(parents=True, exist_ok=True); R.BUILD.mkdir(exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=R.CHROME, args=['--force-color-profile=srgb'])
        for k, (W, H, s, y, qr_px) in LAYOUTS.items():
            if only and k not in only: continue
            f = R.BUILD / f'datefix-{k}.html'
            f.write_text(R.doc(W, H, design(W, H, s, y, qr_px), 'تعديل في التاريخ — مخيم الشتاء'), encoding='utf-8')
            pg = b.new_page(viewport={'width': W, 'height': H}, device_scale_factor=2)
            pg.goto(f.as_uri()); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(500)
            if k == 'Print-A4':
                pg.locator('#stage').screenshot(path=str(R.BUILD / 'preview-DateFix-A4.jpg'), type='jpeg', quality=90)
                out = OUT / f'WinterCamp-DateFix-{k}{TAG}.pdf'
                pg.pdf(path=str(out), width=f'{W}px', height=f'{H}px', print_background=True, margin={'top': '0', 'bottom': '0', 'left': '0', 'right': '0'})
            else:
                out = OUT / f'WinterCamp-DateFix-{k}{TAG}.jpg'
                pg.locator('#stage').screenshot(path=str(out), type='jpeg', quality=92)
            pg.close(); print(out.name)
        b.close()

if __name__ == '__main__':
    main(set(sys.argv[1:]) or None)
