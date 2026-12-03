"""The registration Reel's edit decision list, shared by prep_clips.py, make_reel.py and reel_sound.py.

Everything is cut on the beat of the music: 112.5 BPM, one beat = 0.5333 s, one bar of 3 = 1.6 s.
Clips are free-licence Pexels footage (see 02-photos/footage/SOURCES.md), graded and pushed in
so that they read as one film.
"""
BPM = 112.5
BEAT = 60 / BPM            # 0.5333 s
FPS = 30
W, H = 1080, 1920
MARGIN = 1.12              # frames are extracted a little larger than the stage, for push-ins

FOOT = '02-photos/footage/work/'      # 1216x2160 working copies of the originals (see SOURCES.md)

# slot: (file, source in-point s, speed, horizontal focus 0..1)
# 25 fps sources run at 0.833 so every source frame is one Reel frame (smooth slow motion)
CLIPS = {
    'hiker':    ('pexels-36259622_hiker-backpack-dune-sunrise.mp4', 3.0, 1.0, .5),
    'caravan':  ('pexels-34535416_camel-caravan-dunes-sunset.mp4', 2.0, 0.8, .55),
    'girls':    ('pexels-9880954_three-women-walking-up-dune.mp4', 4.0, 0.833, .5),
    'palms':    ('pexels-32018899_palm-fronds-over-dunes.mp4', 0.8, 0.9, .5),
    'ripples':  ('pexels-8865368_sand-ripples.mp4', 2.0, 0.833, .5),
    'campfire': ('pexels-31282038_campfire-flames-closeup.mp4', 4.0, 1.0, .5),
    'stars':    ('pexels-30558817_milky-way-over-rocks.mp4', 1.0, 1.0, .5),
    'sunset':   ('pexels-36619755_camels-walking-at-sunset.mp4', 2.0, 0.6, .5),
    'oasis':    ('pexels-34512306_palm-grove-blue-sky.mp4', 1.0, 0.8, .5),
}

def b(n):
    return round(n * BEAT, 4)

# (slot, start, end, text, kicker)  — times in seconds on the Reel's timeline
SEGMENTS = [
    ('hiker',    0.0,    b(4),  'عطلة الشتاء... في الجريد', 'POV'),
    ('caravan',  b(4),   b(7),  'نرحل...', None),
    ('girls',    b(7),   b(10), 'نمشيو مع بعضنا', None),
    ('palms',    b(10),  b(13), 'نكتشف الجريد', None),
    ('ripples',  b(13),  b(15), '', None),
    ('campfire', b(15),  b(18), 'نسهرو حذا النار', None),
    ('stars',    b(18),  b(21), 'تحت سما ما تتنساش', None),
    ('sunset',   b(21),  b(24), 'ونعود بحكايات جديدة', None),
    ('oasis',    b(24),  b(32), None, 'INFO'),     # the facts, over soft footage
    ('caravan2', b(32),  b(45), None, 'CTA'),      # QR, links, logos
]
END = b(45)                 # 24.0 s

CLIPS['caravan2'] = (CLIPS['caravan'][0], 4.5, 0.55, .5)   # the same caravan, later and slower, under the call to action

def clip_for(slot):
    return CLIPS[slot]
