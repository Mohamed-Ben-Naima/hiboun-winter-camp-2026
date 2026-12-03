# مخيم الشتاء — دقاش، توزر 2026

Winter camp of **فوج هيبون** (Tunisian Scouts, Mahdia region) — its scouts unit **فرقة عبد المجيد عطية** and its guides **مرشدات بشيرة بن مراد**: brief, photos, logos, visual identity, posters and promotion, in one place.

Poster version 2 tells the camp as a story: «كان يا مكان… في شتاء 2026», a trail from the sea of Mahdia to the palms of Degache, and three chapters — نرحل · نكتشف · نعود.

| | |
| --- | --- |
| **When** | 13 · 14 · 15 · 16 ديسمبر 2026 (Sunday → Wednesday) · 4 days, 3 nights; day 4 is the trip home |
| **Where** | دقاش، توزر — Camping / Espace Badi, Degache oasis |
| **Who** | فتية وفتيات, 12 to 17 years old |
| **Price** | 100 د for members (المنخرطين) · 120 د for non-members (لغير المنخرطين) |
| **Contact** | 22 882 867 |

## Folders

```
01-brief/          the camp information as received, corrections, and the group profile (scouts, units, namesakes)
02-photos/         campsite photos renamed by content: venue/, tents/, night-and-fire/,
                   graded/ (used in the designs), rejected/, private/ (local only)
03-identity/       the visual identity: brand book, tokens.json, logos/ (group seal + unit badges),
                   motifs (brick, palms, stars), campaign marks (seal, title lockup), fonts with their licences
04-designs/        exports/NEW_13-16-dec/  POST THESE: 1-posters, 2-countdown, 3-teaser (Reels, carousel, quiz story)
                   exports/OLD_12-14-dec/  do not post: the same with the first dates, plus v1-first-design/
                   source/ scripts that rebuild the posters · teaser/ the teaser's story and scripts
05-promotion/      campaign calendar 24 Nov → 16 Dec, the teaser plan, posting checklist, Djerid content ideas
```

Ready to use now: `04-designs/exports/NEW_13-16-dec/`, with posters in `1-posters/`, the countdown 7 → 1 in `2-countdown/`, and the teaser in `3-teaser/`. Every file name ends with its dates (`_13-16dec`). Older versions are in `04-designs/exports/OLD_12-14-dec/`; `04-designs/exports/README.md` maps both.

## Online versions

- Poster canvas (editable, exports PDF/PNG): https://claude.ai/artifact/HXtLywx8sxpdkWcysJ8byD
- Design system «هوية فوج هيبون»: https://claude.ai/artifact/W88aSm1ZaNbKNpw8j7pDQv

## Versions and rollback

- **Version 2** (current, `main`): logos, story layout, and the teaser «من البحر… لوين؟».
- **Version 1** (first posters, no logos): branch `archive/poster-v1` on GitHub and tag `poster-v1` locally. To look at it: `git switch archive/poster-v1`; to bring one file back: `git restore --source poster-v1 -- <path>`.

## Still to do

- [ ] Add the group's Facebook or Instagram link to the posts once confirmed.
- [ ] Decide whether a registration deadline goes on the posts.
- [ ] Collect photo consent before posting any picture of a child from the camp.

## Rebuilding the designs

See `04-designs/source/README.md`. In short: `pip install -r requirements.txt`, `playwright install chromium`, then `python build.py local && python export.py`.

This repository is public. Photos where people can be recognised live in `02-photos/private/`, which is ignored by git and exists only on the group's PC.
