# Places «وين باش نمشيو؟»

Travel-journal postcards: each place in the Djerid arch (brick frame, cream rule), a postage stamp with the camp seal, a round passport stamp, the name in Lalezar, where it is, and one fact «تعرف إلّي...». The camp slide uses two polaroids of the group's own photos (they are too small for the arch). The last slide is a schematic map (north up, not to scale) with dotted trails from the camp to each place, and no order or days.

```bash
cd source
python make_places.py        # all 7 slides
python make_places.py 1 7    # only some
```

Texts are in `PLACES` (name, where, stamp, fact, photo, crop) and `slides()`; the map is `POS` and `map_slide()`. It reuses the palette and sky from `teaser/source/make_teaser.py` and the logos, frieze and page shell from `registration/source/make_registration.py`. When the dates change, set `OUT`, `TAG` and `DATES` at the top.
