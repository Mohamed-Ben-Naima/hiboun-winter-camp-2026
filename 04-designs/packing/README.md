# Packing list «حضّرت جرابتك؟»

A page from the camp notebook: spiral, lined paper, washi tape, highlighter titles, Aref Ruqaa labels with checkboxes, the camp seal stamped on the paper. Every item is a drawn SVG sticker, so there are no photo licences.

- Items: the group's own 18-item list (the story «جرابة المخيم» and «شنية نحط في حقيبتي»), in its 5 groups: اللباس · النوم · أدوات الأكل · أدوات · نظافة وعناية.
- Slides: 1 cover · 2–3 اللباس · 4 النوم + أدوات الأكل · 5 أدوات · 6 نظافة وعناية · 7 «جاهز للرحلة؟» (all 18 ticked, dates, phones).
- Output: `exports/NEW_13-16-dec_v4/5-packing/` (README there has the caption).

```bash
cd source
python make_packing.py        # all 7 slides
python make_packing.py 1 4    # only some
```

Texts and items are in `ITEMS` and `slides()`; each sticker is one entry of `ICONS`. It reuses the palette and sky from `teaser/source/make_teaser.py` and the logos, frieze and page shell from `registration/source/make_registration.py`. When the dates change, set `OUT`, `TAG` and `DATES` at the top.
