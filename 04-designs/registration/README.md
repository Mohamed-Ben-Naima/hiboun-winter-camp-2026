# Registration pack «سجّل توّا!»

Posters, stories and a Reel that send people to the registration form. Each one ends on the same three things: the form (a QR code + "link in bio"), the Facebook page and Instagram, and the phone number.

- Form: https://docs.google.com/forms/d/e/1FAIpQLSeqvGUF8-jSKILEyUHz2Q5GE-tIob0drvqJNNzsG9LsQK7rUQ/viewform
- Facebook: «فوج كشافة هيبون Scout» https://www.facebook.com/profile.php?id=61573000452787
- Instagram: @girlscout.hiboun https://www.instagram.com/girlscout.hiboun/ (replaced @scout_mahdia_hiboun on 4 December)
- Phones: 22 882 867 · 97 711 600

Ready-to-post files are in `../exports/NEW_13-16-dec_v4/4-registration/`:

| File | What it is | Use it for |
| --- | --- | --- |
| `WinterCamp-Registration-Reel-9x16_13-16dec-v4.mp4` | 24 s Reel with its own music: desert footage cut on the beat, then the facts, then QR + links | Facebook and Instagram Reel (same post on both), TikTok, WhatsApp status |
| `WinterCamp-Registration-Reel-9x16-silent_13-16dec-v4.mp4` | the same, no sound | when you add a trending song inside Instagram |
| `WinterCamp-Registration-Feed-4x5_13-16dec-v4.jpg` | «التسجيل مفتوح»: facts, prices, QR, links | the main feed post, pinned |
| `WinterCamp-Registration-Story-9x16_13-16dec-v4.jpg` | «سجّل توّا!» with a big QR; put the link sticker in the empty band under the phone number | Instagram/Facebook story, WhatsApp status |
| `WinterCamp-Registration-Carousel-1…5-4x5_13-16dec-v4.jpg` | 1 hook «4 أيام في الجريد» · 2 the story in 4 days · 3 all the info · 4 how to register in 3 steps · 5 «سجّل توّا!» | feed carousel |
| `WinterCamp-Registration-Print-A4_13-16dec-v4.pdf` | A4 poster with QR (scans from print) | the local, schools, the mosque and shop notice boards |
| `WinterCamp-Registration-QR-form.png` | the QR code alone, 1140 px | anywhere else: WhatsApp, other posters, banners |

The QR code was checked: it scans on every file that shows it, on the A4 rendered at 200 dpi, and on the Reel.

## The Reel, second by second

112.5 beats per minute; every cut falls on the beat.

| Time | Shot | On screen |
| --- | --- | --- |
| 0.0 | a hiker climbing a dune at sunrise | **«POV: عطلة الشتاء... في الجريد»**: the hook, readable without sound |
| 2.1 | camel caravan at sunset | «نرحل...» (the music drops here) |
| 3.7 | walking up the dune together | «نمشيو مع بعضنا» |
| 5.3 | palm fronds over the dunes | «نكتشف الجريد» |
| 6.9 | sand ripples | (the drums stop, a darbouka roll) |
| 8.0 | campfire | «نسهرو حذا النار» |
| 9.6 | the Milky Way | «تحت سما ما تتنساش» |
| 11.2 | camels walking home | «ونعود بحكايات جديدة» |
| 12.8 | palm grove, blurred | «مخيم الشتاء»: dates, 4 days 3 nights, Degache · Tozeur, 12–17 years, prices |
| 17.1 | the caravan again, blurred | logos, **«سجّل توّا!»**, the QR code, Facebook · Instagram · phone |

A dotted scout trail runs along the bottom and fills up as the Reel plays. Every shot is graded warm, pushes in slowly and punches in on the cut; the cuts are whip-pans with a short flash on the big ones.

Why this shape: the "POV" opening and burned-in captions are what short travel Reels use now to hold people in the first two seconds, and most people watch without sound. A 24 s video is short enough to be watched to the end, which is what Instagram and Facebook reward. The registration details come only after the viewer has "lived" the trip, and the last 7 seconds hold the QR still long enough to scan it from another phone.

The footage is free stock video from Pexels, not filmed in Degache: see `02-photos/footage/SOURCES.md`.

## Sound

Original, synthesised in `source/reel_sound.py` from the teaser's instruments, so there is no licence problem: desert wind and footsteps for the hook, a riser and a drop on the first cut, a darbouka groove in 6/8 with an oud-like melody in the Hijaz mode, a whoosh on every cut, the fire crackling at night, a tick for each fact, a chord when the prices land, a big hit on «سجّل توّا!», and the wind again at the end so the Reel loops. Loudness about −15 LUFS, right for Instagram and Facebook.

To use a trending song instead, post the `-silent` copy; a track around 112 BPM fits the cuts.

## Rebuilding

From `source/`, after `pip install -r requirements.txt` and `playwright install chromium`:

```
python make_qr.py            # qr-form.svg / qr-form.png (only if the form link changes)
python make_registration.py  # posters, story, carousel, A4 PDF
python make_datefix.py       # version 3 only: the 13–15 correction poster «تعديل في التاريخ» -> exports/OLD_13-15-dec/5-date-fix/
# the Reel needs the footage, which is not in git (see 02-photos/footage/SOURCES.md):
FOOTAGE=<folder with the clips> python prep_clips.py   # cuts each shot into frames in _build/frames/
python make_reel.py check 1.2 8.6 14.9 19.5            # key frames as JPGs in _build/reel-check/
python make_reel.py          # renders the Reel, writes the music, adds it (with and without sound)
```

- Words, dates and prices: `make_registration.py` (`FACTS`, `prices()`, `socials()`); the Reel reuses them.
- Shots and captions: `SEGMENTS` and `CLIPS` in `reel_plan.py` (which clip, from which second, how slow).
- Motion: `reel.js`. Music: `reel_sound.py` (same times).
- Poster backgrounds are full-resolution frames from the 4K clips (`02-photos/footage/stills/`, copied to `source/_build/hires/`). Without them the posters fall back to Reel frames, then to our own photos.
