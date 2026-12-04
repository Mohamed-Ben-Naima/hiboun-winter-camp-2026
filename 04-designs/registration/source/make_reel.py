"""The registration Reel: footage montage + motion graphics, filmed frame by frame.

  python prep_clips.py              # footage -> graded-ready frames (once, or when clips change)
  python make_reel.py check [t…]    # key frames -> _build/reel-check/
  python make_reel.py               # -> ../../exports/NEW_13-16-dec_v4/4-registration/WinterCamp-Registration-Reel-9x16_13-16dec-v4.mp4 (+ -silent)

The page (_build/reel.html) draws any moment from its time alone: seek(t) picks the clip and the
frame, applies the grade and the push-in, the cut transitions (whip and flash), and the titles.
"""
import json, os, subprocess, sys
from pathlib import Path
from playwright.sync_api import sync_playwright
from reel_plan import SEGMENTS, FPS, W, H, MARGIN, END, BEAT
import make_registration as R

HERE = Path(__file__).resolve().parent
BUILD = HERE / '_build'
OUT = R.OUT
TAG = R.TAG
C, x3d = R.C, R.x3d

NIGHT = {'campfire', 'stars'}

def page():
    segs = [dict(slot=s, t0=a, t1=b, text=tx, kind=k, dir=f'frames/{i:02d}_{s}', n=round((b - a) * FPS)) for i, (s, a, b, tx, k) in enumerate(SEGMENTS)]
    css = (R.ROOT / '04-designs/teaser/source/teaser.css').read_text(encoding='utf-8').replace('{F}', R.F)
    WM, HM = round(W * MARGIN / 2) * 2, round(H * MARGIN / 2) * 2
    info = [('cal', 'من 13 إلى 16 ديسمبر'), ('moon', '4 أيام و3 ليالي'), ('pin', 'دقاش، توزر'), ('people', 'فتية وفتيات · 12–17 سنة')]
    ICON = {'cal': '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
            'moon': '<path d="M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5z"/>',
            'pin': '<path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
            'people': '<circle cx="9" cy="8" r="3.2"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6"/><circle cx="17" cy="9" r="2.6"/><path d="M15.5 14.2A5 5 0 0 1 21 19"/>'}
    rows = ''.join(f'''<div class="irow" id="ir{i}"><span class="iic"><svg width="44" height="44" viewBox="0 0 24 24" fill="none" stroke="{C['night']}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICON[ic]}</svg></span><span>{t}</span></div>''' for i, (ic, t) in enumerate(info))
    html = f'''<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><title>Registration Reel</title>
<style>{css}
#stage{{width:{W}px;height:{H}px;background:#000}}
.foot{{position:absolute;left:{(W - WM) // 2}px;top:{(H - HM) // 2}px;width:{WM}px;height:{HM}px;transform-origin:50% 50%;will-change:transform,filter}}
#warm{{position:absolute;inset:0;mix-blend-mode:soft-light;background:linear-gradient(180deg,rgba(255,176,96,.28),rgba(255,120,60,.10) 50%,rgba(40,30,110,.30))}}
#shadeT{{position:absolute;left:0;right:0;top:0;height:520px;background:linear-gradient(rgba(8,10,30,.6),rgba(8,10,30,0))}}
#shadeB{{position:absolute;left:0;right:0;bottom:0;height:1000px;background:linear-gradient(rgba(8,10,30,0),rgba(8,10,30,.55) 45%,rgba(8,10,30,.85))}}
#dim{{position:absolute;inset:0;background:#0C1029;opacity:0}}
#seal{{position:absolute;top:170px;left:{W // 2 - 50}px;width:100px;height:100px;border-radius:50%;box-shadow:0 0 0 4px rgba(246,235,215,.2)}}
.cap{{position:absolute;left:0;right:0;top:1150px;text-align:center;font-family:Lalezar;font-size:126px;line-height:1.12;white-space:nowrap}}
#pov{{position:absolute;left:0;right:0;top:470px;text-align:center;font-family:Alexandria;font-weight:900;font-size:86px;color:{C['amber']};letter-spacing:4px;direction:ltr}}
#trail{{position:absolute;left:90px;right:90px;top:1600px;height:14px}}
#info,#cta{{position:absolute;inset:0;opacity:0}}
.irow{{display:flex;align-items:center;gap:26px;font-weight:800;font-size:58px;color:{C['cream']};direction:rtl;opacity:0}}
.iic{{width:84px;height:84px;border-radius:50%;background:{C['amber']};display:flex;align-items:center;justify-content:center;flex:none}}
#flash{{position:absolute;inset:0;background:#FFF4D6;opacity:0}}
</style></head><body><div id="stage">
<img id="fA" class="foot" alt=""><img id="fB" class="foot" alt="" style="opacity:0">
<div id="warm"></div><div id="shadeT"></div><div id="shadeB"></div><div id="dim"></div>
<img id="seal" src="{R.L}fawj-hiboun-seal.png" alt="فوج هيبون">
<div id="pov">POV:</div>
<div id="cap0" class="cap" style="{x3d(C['cream'], C['emberdeep'], 14)}"></div>
<svg id="trail" viewBox="0 0 900 14" preserveAspectRatio="none"><defs><linearGradient id="tg" x1="1" x2="0"><stop offset="0" stop-color="{C['sea']}"/><stop offset="1" stop-color="{C['amber']}"/></linearGradient></defs>
<line x1="900" y1="7" x2="0" y2="7" stroke="rgba(246,235,215,.25)" stroke-width="4" stroke-dasharray="2 12" stroke-linecap="round"/>
<line id="trailOn" x1="900" y1="7" x2="900" y2="7" stroke="url(#tg)" stroke-width="7" stroke-dasharray="2 12" stroke-linecap="round"/>
<circle id="trailHead" cx="900" cy="7" r="7" fill="{C['amber']}"/></svg>
<div id="info">
  <div class="big" id="iTitle" style="top:300px;font-size:176px;{x3d(C['cream'], C['emberdeep'], 16)}">مخيم الشتاء</div>
  <div class="ruqaa" id="iKick" style="top:540px;font-size:66px;color:{C['amber']}">كشافة ومرشدات فوج هيبون</div>
  <div style="position:absolute;top:720px;right:150px;display:flex;flex-direction:column;gap:38px">{rows}</div>
  <div id="iPrice" style="position:absolute;top:1230px;left:0;right:0;display:flex;justify-content:center;opacity:0">{R.prices(1.35)}</div>
</div>
<div id="cta">
  <div id="cLogos" style="position:absolute;inset:0;opacity:0">{R.logos(150, 150, 124)}</div>
  <div class="big" id="cTitle" style="top:330px;font-size:210px;{x3d(C['cream'], C['emberdeep'], 18)}">سجّل توّا!</div>
  <div class="ruqaa" id="cKick" style="top:600px;font-size:62px;color:{C['amber']}">بلاصتك في الحكاية تستنّى فيك…</div>
  <div id="cQR" style="position:absolute;top:720px;left:0;right:0;display:flex;justify-content:center">{R.qr_card(370, 'امسح وسجّل', 'أو الرابط في البايو')}</div>
  <div id="cSoc" style="position:absolute;top:1330px;left:0;right:0;display:flex;justify-content:center;opacity:0">{R.socials(36)}</div>
</div>
<div id="flash"></div><div id="grain"></div><div id="vig"></div>
</div>
<script>window.REEL={json.dumps({'segs': segs, 'end': END, 'beat': BEAT, 'fps': FPS, 'night': sorted(NIGHT)})};</script>
<script>{(HERE / 'reel.js').read_text(encoding='utf-8')}</script></body></html>'''
    (BUILD / 'reel.html').write_text(html, encoding='utf-8')
    return BUILD / 'reel.html'

def open_page(p):
    b = p.chromium.launch(executable_path=R.CHROME, args=['--force-color-profile=srgb', '--allow-file-access-from-files'])
    pg = b.new_page(viewport={'width': W, 'height': H}, device_scale_factor=1)
    pg.goto(page().as_uri()); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(300)
    return b, pg

def check(times):
    d = BUILD / 'reel-check'; d.mkdir(exist_ok=True)
    with sync_playwright() as p:
        b, pg = open_page(p)
        for t in times:
            pg.evaluate(f'seek({float(t)})')
            pg.locator('#stage').screenshot(path=str(d / f'{float(t):05.2f}.jpg'), type='jpeg', quality=85)
        b.close()
    print('checked', len(times))

def render():
    OUT.mkdir(parents=True, exist_ok=True)
    silent = OUT / f'WinterCamp-Registration-Reel-9x16-silent{TAG}.mp4'
    part = silent.with_suffix('.part.mp4')
    n = round(END * FPS)
    with sync_playwright() as p:
        b, pg = open_page(p)
        ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(FPS), '-c:v', 'mjpeg', '-i', '-',
                               '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', str(FPS), '-movflags', '+faststart', str(part)],
                              stdin=subprocess.PIPE)
        for f in range(n):
            pg.evaluate(f'seek({f / FPS:.5f})')
            ff.stdin.write(pg.locator('#stage').screenshot(type='jpeg', quality=92))
            if f % 60 == 0: print('frame', f, '/', n, flush=True)
        ff.stdin.close()
        if ff.wait() != 0: raise SystemExit('ffmpeg failed')
        b.close()
    part.rename(silent)
    wav = BUILD / 'reel-sound.wav'
    subprocess.run([sys.executable, str(HERE / 'reel_sound.py')], check=True)
    final = OUT / f'WinterCamp-Registration-Reel-9x16{TAG}.mp4'
    part = final.with_suffix('.part.mp4')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', str(silent), '-i', str(wav), '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                    '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', str(part)], check=True)
    part.rename(final); print('wrote', final.name)

if __name__ == '__main__':
    a = sys.argv[1:]
    if a and a[0] == 'check':
        check(a[1:] or [0.3, 1.2, 2.3, 3.0, 4.5, 6.0, 7.4, 8.8, 10.4, 12.0, 13.3, 14.6, 16.5, 17.4, 18.6, 21.0, 23.9])
    else:
        render()
