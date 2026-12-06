"""Packing list carousel «حضّرت جرابتك؟» — a page from the camp notebook with drawn stickers.

  python make_packing.py [1 2 ...]   -> ../../exports/NEW_13-16-dec_v4/5-packing/

The 18 items and their 5 groups are the group's own list (story «جرابة المخيم» and «شنية نحط في حقيبتي»).
Every item is drawn here as an SVG sticker (no photos, no licences). 7 slides, 1080x1350 (4:5), rendered at 2x.
"""
import sys, shutil, random
from pathlib import Path
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
BUILD = HERE / '_build'
OUT = ROOT / '04-designs' / 'exports' / 'NEW_13-16-dec_v4' / '5-packing'
TAG = '_13-16dec-v4'
CHROME = '/usr/bin/google-chrome'
sys.path.insert(0, str(ROOT / '04-designs' / 'teaser' / 'source'))
sys.path.insert(0, str(ROOT / '04-designs' / 'registration' / 'source'))
import make_teaser as T
import make_registration as R

C, x3d = T.C, T.x3d
INK, PAPER = '#241F3A', '#FBF6EC'
CAMP = '../../../../03-identity/campaign/'
N = 7                                    # slides
DATES = '13 ← 16 ديسمبر 2026'
PHONES = '<span dir="ltr" style="white-space:nowrap">22 882 867 · 97 711 600</span>'

# ---------------------------------------------------------------- stickers (viewBox 0 0 200 200)

S = f'stroke="{INK}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"'
s4 = f'stroke="{INK}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round" fill="none"'

def star4(x, y, r, col):
    return f'<path d="M{x} {y-r} Q{x+r*.18} {y-r*.18} {x+r} {y} Q{x+r*.18} {y+r*.18} {x} {y+r} Q{x-r*.18} {y+r*.18} {x-r} {y} Q{x-r*.18} {y-r*.18} {x} {y-r}Z" fill="{col}"/>'

ICONS = {
 'uniform': f'''<path d="M64 38 L40 50 L16 92 L40 106 L54 84 L54 182 L146 182 L146 84 L160 106 L184 92 L160 50 L136 38 Z" fill="{C['brickhi']}" {S}/>
<rect x="62" y="104" width="28" height="30" rx="4" fill="{C['brickhi']}" {S}/><path d="M62 114 H90" {s4}/>
<rect x="110" y="104" width="28" height="30" rx="4" fill="{C['brickhi']}" {S}/><path d="M110 114 H138" {s4}/>
<circle cx="100" cy="150" r="3.5" fill="{INK}"/><circle cx="100" cy="168" r="3.5" fill="{INK}"/>
<path d="M64 38 Q100 50 136 38 L100 126 Z" fill="{C['ember']}" {S}/><path d="M76 42 L100 98 L124 42" {s4} stroke="{C['amber']}"/>
<rect x="88" y="54" width="24" height="18" rx="7" fill="{C['amber']}" {S}/>
<circle cx="30" cy="84" r="7" fill="{C['sea']}" {S}/>''',
 'jacket': f'''<rect x="20" y="58" width="36" height="116" rx="17" fill="{C['emberdeep']}" {S}/><rect x="144" y="58" width="36" height="116" rx="17" fill="{C['emberdeep']}" {S}/>
<path d="M22 100 Q38 106 54 100 M22 136 Q38 142 54 136 M146 100 Q162 106 178 100 M146 136 Q162 142 178 136" {s4}/>
<rect x="46" y="44" width="108" height="142" rx="20" fill="{C['ember']}" {S}/>
<path d="M46 78 Q100 90 154 78 M46 112 Q100 124 154 112 M46 146 Q100 158 154 146" {s4}/>
<path d="M64 46 Q100 18 136 46 Q100 62 64 46 Z" fill="{C['emberdeep']}" {S}/>
<path d="M100 54 V186" {s4}/><rect x="93" y="62" width="14" height="22" rx="4" fill="{C['amber']}" {S}/>''',
 'sport': f'''<path d="M96 88 L172 88 L180 188 L148 188 L136 124 L124 188 L92 188 Z" fill="{C['palm']}" {S}/>
<path d="M104 96 L100 180 M166 96 L172 180" stroke="{C['cream']}" stroke-width="5" stroke-linecap="round"/>
<path d="M70 26 L44 38 L24 68 L46 80 L56 68 L56 126 L126 126 L126 68 L136 80 L158 68 L138 38 L112 26 Q91 42 70 26 Z" fill="{C['sea']}" {S}/>
<path d="M56 98 H126" stroke="{C['cream']}" stroke-width="7"/>''',
 'boot': f'''<path d="M56 34 L112 34 L114 102 Q152 106 172 126 Q182 136 180 150 L180 160 L40 160 L40 122 Q52 100 54 62 Z" fill="{C['brick']}" {S}/>
<path d="M118 130 Q150 122 178 142" {s4}/>
<rect x="52" y="22" width="64" height="18" rx="7" fill="{C['mortar']}" {S}/>
<path d="M72 54 L104 70 M104 54 L72 70 M72 76 L104 92 M104 76 L72 92" stroke="{C['cream']}" stroke-width="5" stroke-linecap="round"/>
<rect x="32" y="156" width="154" height="24" rx="9" fill="{INK}" {S}/>
<path d="M52 180 v-8 M76 180 v-8 M100 180 v-8 M124 180 v-8 M148 180 v-8 M170 180 v-8" stroke="{C['cream']}" stroke-width="4" stroke-linecap="round"/>''',
 'beanie': f'''<path d="M22 118 Q22 40 88 40 Q154 40 154 118 Z" fill="{C['ember']}" {S}/>
<path d="M60 52 Q52 80 54 112 M88 44 V112 M116 52 Q124 80 122 112" {s4}/>
<rect x="16" y="106" width="144" height="34" rx="12" fill="{C['amber']}" {S}/>
<path d="M36 112 v22 M56 112 v22 M76 112 v22 M96 112 v22 M116 112 v22 M136 112 v22" {s4}/>
<circle cx="88" cy="32" r="17" fill="{C['cream']}" {S}/>
<path d="M140 156 Q120 152 120 136 Q120 124 132 124 Q140 126 142 138" fill="{C['sea']}" {S}/>
<path d="M138 194 L138 132 Q138 106 160 106 Q184 106 184 132 L184 194 Z" fill="{C['sea']}" {S}/>
<rect x="134" y="174" width="54" height="22" rx="6" fill="{C['cream']}" {S}/>''',
 'socks': f'''<g transform="translate(-34,8)"><path d="M70 24 L116 24 L116 118 Q116 132 130 140 L156 154 Q176 166 166 182 Q156 196 138 188 L84 164 Q70 158 70 142 Z" fill="{C['amber']}" {S}/>
<rect x="70" y="24" width="46" height="22" fill="{C['seadeep']}" {S}/></g>
<path d="M76 18 L122 18 L122 112 Q122 126 136 134 L162 148 Q182 160 172 176 Q162 190 144 182 L90 158 Q76 152 76 136 Z" fill="{C['cream']}" {S}/>
<rect x="76" y="18" width="46" height="24" fill="{C['ember']}" {S}/>
<path d="M78 62 H120 M78 78 H120" stroke="{C['ember']}" stroke-width="7"/>
<path d="M150 154 Q168 160 166 176" stroke="{C['ember']}" stroke-width="9" fill="none" stroke-linecap="round"/>''',
 'sleepbag': f'''<path d="M50 62 L150 62 A22 50 0 0 1 150 162 L50 162 A22 50 0 0 1 50 62 Z" fill="{C['seadeep']}" {S}/>
<ellipse cx="150" cy="112" rx="22" ry="50" fill="{C['sea']}" {S}/>
<path d="M150 112 m0 -6 a6 10 0 1 1 -2 18 a12 22 0 1 1 6 -36 a16 34 0 1 1 -8 60" {s4}/>
<rect x="70" y="56" width="14" height="112" rx="4" fill="{C['amber']}" {S}/><rect x="108" y="56" width="14" height="112" rx="4" fill="{C['amber']}" {S}/>
<rect x="66" y="104" width="22" height="16" rx="3" fill="{C['cream']}" {S}/><rect x="104" y="104" width="22" height="16" rx="3" fill="{C['cream']}" {S}/>''',
 'pyjama': f'''<path d="M62 30 L36 42 L14 86 L38 100 L52 78 L52 184 L148 184 L148 78 L162 100 L186 86 L164 42 L138 30 Q100 44 62 30 Z" fill="{C['palm']}" {S}/>
<path d="M62 30 L86 66 L100 52 L114 66 L138 30" fill="{C['sky']}" {S}/><path d="M100 52 V184" {s4}/>
<circle cx="100" cy="96" r="4" fill="{C['cream']}"/><circle cx="100" cy="126" r="4" fill="{C['cream']}"/><circle cx="100" cy="156" r="4" fill="{C['cream']}"/>
{star4(72,112,9,C['amber'])}{star4(128,150,8,C['amber'])}{star4(74,164,6,C['amber'])}{star4(130,98,6,C['amber'])}
<path d="M44 66 a10 10 0 1 0 10 12 a8 8 0 1 1 -10 -12 Z" fill="{C['amber']}"/>''',
 'torch': f'''<path d="M126 92 L196 50 L196 150 Z" fill="{C['amber']}" opacity=".45"/>
<g transform="rotate(-8 100 100)"><rect x="18" y="82" width="98" height="38" rx="10" fill="{C['seadeep']}" {S}/>
<path d="M38 82 v38 M52 82 v38" {s4} stroke="{C['sea']}"/>
<rect x="72" y="72" width="22" height="12" rx="4" fill="{C['ember']}" {S}/>
<path d="M114 72 L146 62 L146 140 L114 130 Z" fill="{C['amber']}" {S}/>
<rect x="144" y="58" width="12" height="86" rx="5" fill="{C['cream']}" {S}/></g>''',
 'bottle': f'''<rect x="80" y="18" width="40" height="30" rx="7" fill="{C['ember']}" {S}/>
<path d="M120 26 Q146 26 146 44 Q146 60 124 58" fill="none" {S}/>
<path d="M84 46 L116 46 Q138 58 138 82 L138 172 Q138 186 124 186 L76 186 Q62 186 62 172 L62 82 Q62 58 84 46 Z" fill="{C['sea']}" {S}/>
<rect x="62" y="104" width="76" height="38" fill="{C['cream']}" {S}/>
<path d="M72 124 q7 -8 14 0 t14 0 t14 0 t14 0" stroke="{C['seadeep']}" stroke-width="4" fill="none" stroke-linecap="round"/>
<path d="M76 72 V94 M76 156 V172" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round" opacity=".8"/>''',
 'mess': f'''<circle cx="118" cy="98" r="74" fill="{C['cream']}" {S}/><circle cx="118" cy="98" r="54" fill="none" stroke="{C['sea']}" stroke-width="6"/>
<path d="M150 40 L176 160" stroke="{INK}" stroke-width="14" stroke-linecap="round"/><path d="M150 40 L176 160" stroke="#C9CCD8" stroke-width="7" stroke-linecap="round"/>
<ellipse cx="146" cy="30" rx="12" ry="18" transform="rotate(-12 146 30)" fill="#C9CCD8" {S}/>
<path d="M96 120 Q130 122 128 146 Q126 168 96 166" fill="none" {S} stroke-width="12"/><path d="M96 120 Q130 122 128 146 Q126 168 96 166" fill="none" stroke="{C['cream']}" stroke-width="4"/>
<path d="M22 108 L100 108 L96 186 Q96 192 88 192 L34 192 Q26 192 26 186 Z" fill="{C['cream']}" {S}/>
<ellipse cx="61" cy="108" rx="39" ry="9" fill="{C['seadeep']}" {S}/>
<circle cx="48" cy="150" r="3" fill="{C['sea']}"/><circle cx="74" cy="164" r="3" fill="{C['sea']}"/><circle cx="64" cy="136" r="2.5" fill="{C['sea']}"/>''',
 'notebook': f'''<rect x="34" y="24" width="112" height="152" rx="10" fill="{C['brick']}" {S}/>
<path d="M126 24 V176" stroke="{C['ember']}" stroke-width="8"/>
<rect x="52" y="50" width="58" height="34" rx="4" fill="{C['cream']}" {S}/><path d="M60 62 H100 M60 72 H90" stroke="{C['mortar']}" stroke-width="3" stroke-linecap="round"/>
{star4(80,128,14,C['amber'])}
<g transform="rotate(-38 150 120)"><rect x="70" y="112" width="110" height="20" fill="{C['amber']}" {S}/>
<rect x="166" y="112" width="18" height="20" fill="{C['ember']}" {S}/><path d="M70 112 L46 122 L70 132 Z" fill="{C['brickhi']}" {S}/><path d="M53 119 L46 122 L53 125Z" fill="{INK}"/></g>''',
 'rope': f'''<ellipse cx="96" cy="104" rx="76" ry="64" fill="{C['brickhi']}" {S}/>
<ellipse cx="96" cy="104" rx="58" ry="48" fill="none" {s4}/><ellipse cx="96" cy="104" rx="40" ry="32" fill="none" {s4}/>
<ellipse cx="96" cy="104" rx="22" ry="17" fill="{C['mortar']}" {S}/>
<path d="M30 92 l8 -6 M44 66 l8 -4 M70 46 l7 -2 M122 46 l7 2 M150 64 l7 5 M166 92 l6 6 M160 132 l-6 6 M128 160 l-7 4 M64 160 l-7 -3 M36 136 l-6 -5" stroke="{C['mortar']}" stroke-width="4" stroke-linecap="round"/>
<path d="M164 128 Q190 150 172 176 Q164 188 178 194" fill="none" stroke="{INK}" stroke-width="16" stroke-linecap="round"/>
<path d="M164 128 Q190 150 172 176 Q164 188 178 194" fill="none" stroke="{C['brickhi']}" stroke-width="8" stroke-linecap="round"/>
<circle cx="180" cy="158" r="11" fill="{C['brickhi']}" {S}/>''',
 'backpack': f'''<rect x="28" y="70" width="22" height="90" rx="10" fill="{C['emberdeep']}" {S}/><rect x="150" y="70" width="22" height="90" rx="10" fill="{C['emberdeep']}" {S}/>
<path d="M80 40 Q80 16 100 16 Q120 16 120 40" fill="none" {S} stroke-width="8"/>
<rect x="44" y="34" width="112" height="154" rx="32" fill="{C['ember']}" {S}/>
<path d="M44 82 Q44 34 100 34 Q156 34 156 82 Q100 100 44 82 Z" fill="{C['emberdeep']}" {S}/>
<rect x="74" y="84" width="12" height="36" rx="3" fill="{C['cream']}" {S}/><rect x="114" y="84" width="12" height="36" rx="3" fill="{C['cream']}" {S}/>
<rect x="62" y="122" width="76" height="54" rx="14" fill="{C['amber']}" {S}/><path d="M72 138 H128" {s4}/>''',
 'towel': f'''<rect x="22" y="112" width="156" height="62" rx="14" fill="{C['sea']}" {S}/>
<path d="M22 134 H178 M22 150 H178" stroke="{C['cream']}" stroke-width="7"/>
<rect x="36" y="58" width="128" height="58" rx="14" fill="{C['ember']}" {S}/>
<path d="M36 80 H164 M36 94 H164" stroke="{C['amber']}" stroke-width="7"/>
<path d="M46 174 v12 M62 174 v12 M78 174 v12 M94 174 v12 M110 174 v12 M126 174 v12 M142 174 v12 M158 174 v12" {s4}/>
<path d="M58 40 q6 -10 0 -20 M78 44 q6 -10 0 -20" stroke="{C['sea']}" stroke-width="4" fill="none" stroke-linecap="round" opacity=".9"/>''',
 'teeth': f'''<path d="M36 38 L112 38 L102 156 L46 156 Z" fill="{C['cream']}" {S}/>
<rect x="32" y="24" width="84" height="16" rx="3" fill="{C['seadeep']}" {S}/>
<path d="M40 78 L108 78 L105 112 L43 112 Z" fill="{C['sea']}" {S}/>
<rect x="60" y="156" width="28" height="26" rx="5" fill="{C['seadeep']}" {S}/>
<rect x="142" y="58" width="20" height="134" rx="10" fill="{C['ember']}" {S}/>
<rect x="140" y="18" width="24" height="52" rx="9" fill="{C['ember']}" {S}/>
<rect x="118" y="22" width="24" height="40" rx="3" fill="#FFFFFF" {S}/>
<path d="M118 32 H142 M118 42 H142 M118 52 H142" stroke="{C['sea']}" stroke-width="3"/>''',
 'balm': f'''<rect x="50" y="34" width="32" height="44" rx="14" fill="{C['ember']}" {S}/>
<rect x="42" y="72" width="48" height="110" rx="10" fill="{C['amber']}" {S}/><path d="M42 96 H90" {s4}/>
<path d="M54 120 q12 -10 24 0" stroke="{C['emberdeep']}" stroke-width="5" fill="none" stroke-linecap="round"/>
<rect x="104" y="118" width="80" height="62" rx="12" fill="{C['sea']}" {S}/>
<rect x="98" y="96" width="92" height="28" rx="9" fill="{C['cream']}" {S}/>
<path d="M120 146 H168" stroke="{C['cream']}" stroke-width="6" stroke-linecap="round"/>
{star4(146,58,14,C['amber'])}{star4(178,78,8,C['amber'])}''',
 'meds': f'''<rect x="52" y="34" width="92" height="36" rx="9" fill="{C['cream']}" {S}/>
<path d="M66 40 v24 M80 40 v24 M94 40 v24 M108 40 v24 M122 40 v24" {s4}/>
<rect x="58" y="66" width="80" height="116" rx="12" fill="{C['amber']}" {S}/>
<rect x="58" y="96" width="80" height="50" fill="{C['cream']}" {S}/><path d="M70 112 H124 M70 128 H108" stroke="{C['mortar']}" stroke-width="4" stroke-linecap="round"/>
<g transform="rotate(-30 160 160)"><rect x="132" y="146" width="58" height="28" rx="14" fill="{C['cream']}" {S}/>
<path d="M161 146 V174" {s4}/><path d="M161 146 L176 146 A14 14 0 0 1 176 174 L161 174 Z" fill="{C['ember']}" {S}/></g>
<circle cx="34" cy="170" r="14" fill="#FFFFFF" {S}/><path d="M24 170 H44" {s4}/>''',
}

def sticker(key, size, rot=0, num=None):
    badge = (f'<div style="position:absolute;top:{-size*.02:.0f}px;right:{-size*.02:.0f}px;width:{size*.22:.0f}px;height:{size*.22:.0f}px;border-radius:50%;background:{C["ember"]};'
             f'border:4px solid {C["cream"]};color:{C["cream"]};font-family:Lalezar;font-size:{size*.14:.0f}px;line-height:{size*.22-6:.0f}px;text-align:center;box-shadow:0 6px 12px rgba(60,20,10,.3)">{num}</div>') if num else ''
    return (f'<div style="position:relative;width:{size}px;height:{size}px;transform:rotate({rot}deg);flex:none">'
            f'<svg width="{size}" height="{size}" viewBox="-22 -22 244 244" aria-hidden="true"><g filter="url(#stk)">{ICONS[key]}</g></svg>{badge}</div>')

DEFS = f'''<svg width="0" height="0" style="position:absolute"><defs>
<filter id="stk" x="-25%" y="-25%" width="150%" height="150%">
<feMorphology in="SourceAlpha" operator="dilate" radius="9" result="d"/>
<feFlood flood-color="#FFFDF7"/><feComposite in2="d" operator="in" result="w"/>
<feGaussianBlur in="d" stdDeviation="5"/><feOffset dx="3" dy="7" result="b"/>
<feFlood flood-color="#3A2410" flood-opacity=".32"/><feComposite in2="b" operator="in" result="sh"/>
<feMerge><feMergeNode in="sh"/><feMergeNode in="w"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs></svg>'''

# ---------------------------------------------------------------- notebook pieces

def box(checked=False, s=46):
    tick = f'<path d="M10 24 L21 37 L46 2" stroke="{C["ember"]}" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' if checked else ''
    return (f'<svg width="{s}" height="{s}" viewBox="0 0 48 48" style="flex:none;overflow:visible" aria-hidden="true">'
            f'<path d="M6 8 Q22 4 41 7 Q44 24 41 41 Q22 44 7 41 Q4 22 6 8 Z" stroke="{INK}" stroke-width="3.5" fill="rgba(255,255,255,.5)"/>{tick}</svg>')

def paper(top, left, right, bottom, rot, inner, rings=True):
    w = 1080 - left - right
    ring = ''
    if rings:
        n = 13; step = (w - 120) / (n - 1)
        ring = ('<svg style="position:absolute;top:-30px;left:0" width="%d" height="80" aria-hidden="true">' % w
                + ''.join(f'<circle cx="{60+i*step:.0f}" cy="52" r="9" fill="#0C1029"/><rect x="{52+i*step:.0f}" y="2" width="16" height="54" rx="8" fill="none" stroke="#C4C7D4" stroke-width="6"/>' for i in range(n))
                + '</svg>')
    return f'''<div style="position:absolute;top:{top}px;left:{left}px;right:{right}px;bottom:{bottom}px;transform:rotate({rot}deg);
background:linear-gradient(270deg,transparent 92px,rgba(226,85,45,.42) 92px 95px,transparent 95px),
repeating-linear-gradient(180deg,transparent 0 62px,rgba(60,80,140,.17) 62px 64px),
radial-gradient(130% 90% at 50% 35%,{PAPER} 0%,#F1E4C8 75%,#E4D0A8 100%);
box-shadow:0 30px 60px rgba(0,0,0,.5),0 6px 14px rgba(0,0,0,.3);border-radius:6px">{ring}{inner}</div>'''

def tape(x, y, rot, col='rgba(242,181,68,.62)', w=170):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:52px;background:{col};transform:rotate({rot}deg);'
            'clip-path:polygon(0 8%,4% 0,8% 10%,12% 0,100% 0,96% 12%,100% 24%,96% 40%,100% 56%,96% 72%,100% 88%,96% 100%,0 100%,4% 86%,0 70%,4% 54%,0 38%,4% 22%)"></div>')

def mark(text, size):
    """Category title in Lalezar with a highlighter stroke behind."""
    return (f'<span style="font-family:Lalezar;font-size:{size}px;line-height:1.1;color:{INK};'
            f'background:linear-gradient(180deg,transparent 52%,rgba(242,181,68,.7) 52% 88%,transparent 88%);padding:0 14px">{text}</span>')

def seal(x, y, s=150, rot=-10, op=.9):
    return f'<img src="{CAMP}WinterCamp-Seal-transparent.png" alt="" style="position:absolute;left:{x}px;top:{y}px;width:{s}px;transform:rotate({rot}deg);opacity:{op}">'

def doodles(items):
    """Little pen doodles in the margins: (kind, x, y, size)."""
    out = []
    for k, x, y, s in items:
        if k == 'star':
            out.append(f'<svg style="position:absolute;left:{x}px;top:{y}px" width="{s}" height="{s}" viewBox="0 0 40 40"><path d="M20 3 L24 16 L37 16 L27 24 L31 37 L20 29 L9 37 L13 24 L3 16 L16 16 Z" fill="none" stroke="{C["mortar"]}" stroke-width="2.5" stroke-linejoin="round"/></svg>')
        elif k == 'arrow':
            out.append(f'<svg style="position:absolute;left:{x}px;top:{y}px" width="{s}" height="{s*.6:.0f}" viewBox="0 0 100 60"><path d="M95 10 Q50 0 12 40 M12 40 L14 20 M12 40 L32 38" fill="none" stroke="{C["mortar"]}" stroke-width="4" stroke-linecap="round"/></svg>')
        elif k == 'palm':
            out.append(f'<svg style="position:absolute;left:{x}px;top:{y}px" width="{s}" height="{s}" viewBox="0 0 60 60"><path d="M30 58 Q32 40 30 22 M30 22 Q18 12 6 20 M30 22 Q22 6 10 6 M30 22 Q40 6 52 8 M30 22 Q44 14 56 24 M30 22 Q30 10 34 2" fill="none" stroke="{C["mortar"]}" stroke-width="2.6" stroke-linecap="round"/></svg>')
        elif k == 'moon':
            out.append(f'<svg style="position:absolute;left:{x}px;top:{y}px" width="{s}" height="{s}" viewBox="0 0 40 40"><path d="M26 4 A16 16 0 1 0 36 28 A13 13 0 1 1 26 4 Z" fill="none" stroke="{C["mortar"]}" stroke-width="2.6"/></svg>')
    return ''.join(out)

def item(key, num, name, sub, size, rot):
    sub_html = f'<div style="font-weight:700;font-size:24px;color:{C["mortar"]};margin-top:-6px">{sub}</div>' if sub else ''
    return f'''<div style="display:flex;flex-direction:column;align-items:center;width:400px">
{sticker(key, size, rot, num)}
<div style="display:flex;align-items:center;gap:14px;margin-top:4px;direction:rtl">{box()}
<div style="font-family:'Aref Ruqaa';font-weight:700;font-size:48px;line-height:1.25;color:{INK};white-space:nowrap">{name}</div></div>{sub_html}</div>'''

def header(i):
    return f'''<div style="position:absolute;top:40px;right:70px;text-align:right">
<div style="font-family:Lalezar;font-size:70px;line-height:1;{x3d(C['cream'], C['emberdeep'], 7, False)}">جرابة المخيم</div>
<div style="font-family:'Reem Kufi';font-weight:700;font-size:28px;color:{C['amber']};margin-top:10px">مخيم الشتاء 2026 · دقاش، توزر</div></div>
<div style="position:absolute;top:58px;left:70px;background:{C['cream']};color:{C['night']};font-family:Lalezar;font-size:44px;line-height:1;padding:14px 26px 10px;border-radius:999px;direction:ltr">{i} / {N}</div>'''

# ---------------------------------------------------------------- slides

ITEMS = [  # key, label, sub   (numbering follows the order of the slides)
    ('uniform', 'الزي الكشفي', 'إن وُجد'), ('jacket', 'سترة للبرد', ''), ('sport', 'لباس رياضة / تغيير', ''),
    ('boot', 'حذاء مشي مغلق', ''), ('beanie', 'قبعة وقفازات', ''), ('socks', 'جوارب سميكة', ''),
    ('sleepbag', 'كيس نوم / غطاء', ''), ('pyjama', 'لباس النوم', ''),
    ('bottle', 'قارورة ماء', ''), ('mess', 'كأس / صحن / ملعقة', ''),
    ('backpack', 'حقيبة ظهر', ''), ('torch', 'كشاف / مصباح', ''), ('notebook', 'كراس وقلم', ''), ('rope', 'حبل', ''),
    ('towel', 'منشفة', ''), ('teeth', 'فرشاة ومعجون أسنان', ''), ('balm', 'مرطب للبرد', 'للوجه والشفاه'), ('meds', 'أدوية شخصية', ''),
]
ROT = [-4, 3, -2, 4, -3, 2, -5, 3, 4, -3, -2, 5, -4, 3, 3, -4, 2, -3]

def cells(a, b, size):
    return ''.join(item(ITEMS[k][0], k+1, ITEMS[k][1], ITEMS[k][2], size, ROT[k]) for k in range(a, b))

def grid(a, b, size, top, gap=26):
    return f'<div style="position:absolute;top:{top}px;left:14px;right:104px;display:flex;flex-wrap:wrap;justify-content:center;row-gap:{gap}px;column-gap:14px">{cells(a, b, size)}</div>'

def title_block(text, note, top=78):
    nt = f'<div style="font-family:\'Aref Ruqaa\';font-weight:700;font-size:40px;color:{C["mortar"]};margin-top:2px">{note}</div>' if note else ''
    return f'<div style="position:absolute;top:{top}px;right:118px;left:40px;text-align:right">{mark(text, 92)}{nt}</div>'

def inner_slide(i, body):
    return (1080, 1350, f'''{T.end_sky(f's{i}')}{DEFS}{header(i)}
{paper(200, 56, 56, 88, -0.7, body)}
{R.frieze(44)}''')

def slides():
    P = {}
    # 1 · cover
    scatter = [('backpack', 300, 330, 120, -6), ('beanie', 190, 90, 60, -10), ('torch', 190, 700, 60, 8),
               ('bottle', 180, 80, 380, 6), ('boot', 190, 690, 360, -6), ('sleepbag', 170, 400, 455, 4)]
    st = ''.join(f'<div style="position:absolute;left:{x}px;top:{y}px">{sticker(k, s, r)}</div>' for k, s, x, y, r in scatter)
    stamp = (f'<div style="position:absolute;left:400px;top:34px;transform:rotate(-8deg);font-family:Lalezar;font-size:56px;line-height:1.2;color:{C["ember"]};'
             f'border:5px dashed {C["ember"]};border-radius:22px;padding:2px 22px;background:rgba(255,250,238,.6)">18 حاجة</div>')
    P[1] = (1080, 1350, f'''{T.end_sky('s1')}{DEFS}
{R.logos(34, 112, 94, 34)}
<div class="big" style="top:178px;font-size:150px;{x3d(C['cream'], C['emberdeep'], 14)}">حضّرت جرابتك؟</div>
<div class="ruqaa" style="top:372px;font-size:52px;color:{C['amber']}">قبل ما نرحلو... هاذي جرابة المخيم</div>
{paper(500, 96, 96, 150, -2, st + stamp + doodles([('star', 690, 120, 44), ('palm', 40, 560, 70), ('star', 360, 40, 30)]), rings=True)}
{tape(150, 1150, -8)}{tape(770, 1146, 7, 'rgba(127,179,224,.6)')}
<div style="position:absolute;top:1172px;left:50%;transform:translateX(-50%);display:flex;align-items:center;gap:16px;background:{C['ember']};color:{C['cream']};font-weight:800;font-size:42px;padding:12px 38px 16px;border-radius:999px;white-space:nowrap;box-shadow:0 12px 26px rgba(0,0,0,.4)">اسحب وحضّر معانا
<svg width="42" height="42" viewBox="0 0 24 24" fill="none" stroke="{C['cream']}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M19 12H5M11 6l-6 6 6 6"/></svg></div>
{R.frieze(44)}''')
    # 2-3 · clothes
    P[2] = inner_slide(2, title_block('اللباس', 'ليالي الجريد باردة... البس طبقات') + grid(0, 3, 300, 270)
                       + doodles([('star', 60, 70, 46), ('arrow', 40, 640, 110)]) + seal(40, 860, 140))
    P[3] = inner_slide(3, title_block('اللباس', 'رجليك ويديك وراسك... دافيين') + grid(3, 6, 300, 270)
                       + doodles([('star', 70, 60, 40), ('palm', 60, 640, 80)]) + seal(40, 860, 140))
    # 4 · sleep + eating
    sec = lambda t, a, b, top: (f'<div style="position:absolute;top:{top}px;right:118px;left:40px;text-align:right">{mark(t, 76)}</div>'
                                + grid(a, b, 230, top + 96, 0))
    P[4] = inner_slide(4, sec('النوم', 6, 8, 70) + sec('أدوات الأكل', 8, 10, 530)
                       + doodles([('moon', 80, 60, 50), ('star', 140, 50, 26)]) + seal(30, 935, 112))
    # 5 · gear
    P[5] = inner_slide(5, title_block('أدوات', 'الحاجات الصغيرة اللي تفرق') + grid(10, 14, 250, 250, 14)
                       + doodles([('star', 60, 60, 42)]))
    # 6 · hygiene
    P[6] = inner_slide(6, title_block('نظافة وعناية', 'والأدوية؟ اكتبها زادة في الاستمارة') + grid(14, 18, 250, 250, 14)
                       + doodles([('star', 60, 64, 40)]))
    # 7 · ready
    rows = ''.join(f'<div style="display:flex;align-items:center;gap:14px;direction:rtl;height:62px">{box(True, 40)}'
                   f'<span style="font-family:\'Aref Ruqaa\';font-weight:700;font-size:38px;color:{INK};white-space:nowrap">{ITEMS[k][1]}</span></div>' for k in range(18))
    ready = (f'<div style="position:absolute;left:250px;top:690px;transform:rotate(-10deg);font-family:Lalezar;font-size:88px;line-height:1.15;color:{C["ember"]};'
             f'border:7px solid {C["ember"]};border-radius:24px;padding:0 30px;background:rgba(255,250,238,.55);box-shadow:inset 0 0 0 4px rgba(255,250,238,.6)">جاهز ✓</div>')
    P[7] = (1080, 1350, f'''{T.end_sky('s7')}{DEFS}
{R.logos(30, 96, 80, 30)}
<div class="big" style="top:142px;font-size:108px;{x3d(C['cream'], C['emberdeep'], 10)}">جاهز للرحلة؟</div>
{paper(300, 56, 56, 212, -0.8, f'<div style="position:absolute;top:62px;right:120px;display:grid;grid-template-columns:auto auto;grid-auto-flow:column;grid-template-rows:repeat(9,62px);column-gap:56px">{rows}</div>'
      + f'<div style="position:absolute;left:50px;top:630px">{sticker("backpack", 190, 8)}</div>' + ready)}
<div class="ruqaa" style="top:1150px;font-size:44px;color:{C['amber']}">احفظها وابعثها لصاحبك اللي ماشي معاك</div>
<div style="position:absolute;top:1226px;left:0;right:0;text-align:center;font-weight:800;font-size:30px;color:{C['cream']};direction:rtl">{DATES} · دقاش، توزر · {PHONES}</div>
{R.frieze(44)}''')
    return P

def build(only=None):
    BUILD.mkdir(exist_ok=True); OUT.mkdir(parents=True, exist_ok=True)
    shutil.copy(ROOT / '03-identity/motifs/grain.png', BUILD / 'grain.png')
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME, args=['--force-color-profile=srgb'])
        for i, (W, H, inner) in slides().items():
            if only and str(i) not in only: continue
            f = BUILD / f'packing-{i}.html'; f.write_text(R.doc(W, H, inner, f'packing {i}'), encoding='utf-8')
            pg = b.new_page(viewport={'width': W, 'height': H}, device_scale_factor=2)
            pg.goto(f.as_uri()); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(400)
            out = OUT / f'WinterCamp-Packing-Carousel-{i}-4x5{TAG}.jpg'
            pg.locator('#stage').screenshot(path=str(out), type='jpeg', quality=92); pg.close(); print(out.name)
        b.close()

if __name__ == '__main__':
    build(set(sys.argv[1:]) or None)
