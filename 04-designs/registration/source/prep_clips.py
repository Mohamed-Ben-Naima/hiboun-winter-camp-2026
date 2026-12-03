"""Cut, slow down and frame each clip of the Reel into JPEG frames the page can composite.

  python prep_clips.py           -> _build/frames/<NN>_<slot>/0001.jpg …  and _build/stills/<slot>.jpg

Footage is read from $FOOTAGE (default: 02-photos/footage/work in the repo). A pre-trimmed piece named
<NN>_<slot>.mp4 (made by the trim step on the PC) is used first, from its start. A clip that is missing
is replaced by the caravan clip, and the replacement is printed.
"""
import json, os, shutil, subprocess
from pathlib import Path
from reel_plan import SEGMENTS, FPS, W, H, MARGIN, clip_for

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
FOOT = Path(os.environ.get('FOOTAGE', ROOT / '02-photos' / 'footage' / 'work'))
OUT = HERE / '_build' / 'frames'
STILLS = HERE / '_build' / 'stills'
WM, HM = round(W * MARGIN / 2) * 2, round(H * MARGIN / 2) * 2

def duration(f):
    r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'json', str(f)], capture_output=True, text=True)
    return float(json.loads(r.stdout)['format']['duration'])

def main():
    OUT.mkdir(parents=True, exist_ok=True); STILLS.mkdir(parents=True, exist_ok=True)
    fallback = FOOT / clip_for('caravan')[0]
    for i, (slot, t0, t1, *_rest) in enumerate(SEGMENTS):
        name, src_in, speed, focus = clip_for(slot)
        src = FOOT / name
        cut = FOOT / f'{i:02d}_{slot}.mp4'                # a pre-trimmed piece that already starts at src_in
        if cut.exists(): src, src_in = cut, 0.0
        if not src.exists():
            print(f'  missing {name} -> using the caravan clip'); src = fallback; src_in, speed, focus = 0.5, 0.8, .55
        n = round((t1 - t0) * FPS)
        need = n / FPS * speed
        d = duration(src)
        if src_in + need > d - 0.05:
            src_in = max(0.0, d - need - 0.05)
            if src_in == 0.0 and need > d:               # too short even from the start: slow it further
                speed = (d - 0.1) / (n / FPS)
        dst = OUT / f'{i:02d}_{slot}'
        shutil.rmtree(dst, ignore_errors=True); dst.mkdir(parents=True)
        vf = (f'setpts=PTS/{speed},fps={FPS},scale={WM}:{HM}:force_original_aspect_ratio=increase:flags=lanczos,'
              f'crop={WM}:{HM}:(iw-ow)*{focus}:(ih-oh)/2')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{src_in:.3f}', '-i', str(src), '-vf', vf,
                        '-frames:v', str(n), '-q:v', '3', str(dst / '%04d.jpg')], check=True)
        got = len(list(dst.glob('*.jpg')))
        if got < n:                                        # pad by repeating the last frame
            last = dst / f'{got:04d}.jpg'
            for k in range(got + 1, n + 1): shutil.copy(last, dst / f'{k:04d}.jpg')
        mid = dst / f'{max(1, n // 2):04d}.jpg'
        if slot != 'caravan2': shutil.copy(mid, STILLS / f'{slot}.jpg')
        print(f'{i:02d} {slot:9s} {n:3d} frames from {src.name} @{src_in:.2f}s x{speed:.2f}')

if __name__ == '__main__':
    main()
