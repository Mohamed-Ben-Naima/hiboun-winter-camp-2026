# Work log: registration pack (posters, stories, Reel)

What was done for the registration push, step by step, with sources and licences. Times are Tunis time (UTC+1); "≈" marks a time that is approximate to a few minutes.

## The brief (3 December 2026)

- Registration form: http://docs.google.com/forms/d/e/1FAIpQLSeqvGUF8-jSKILEyUHz2Q5GE-tIob0drvqJNNzsG9LsQK7rUQ/viewform
- Facebook: https://www.facebook.com/profile.php?id=61573000452787
- Instagram: https://www.instagram.com/scout_mahdia_hiboun/ (@scout_mahdia_hiboun)
- Asked for: new posters, stories and a Reel built from online footage of the Tozeur/Degache region, with a professional montage and motion editing, ending on the form and social links.
- Permission given (14:41 and 14:44) to do what the task needs, and to download footage for this task and rename it, keeping this log.

## Log

| When (Tunis) | What |
| --- | --- |
| 3 Dec 13:47 | Read the Google Form. Title «مخيم الشتاء». Fields: role (كشاف / مرشدة or قائد), name, phone, date of birth, gender, guardian name, guardian WhatsApp, other contact, food allergy, travel anxiety, regular medication, illness or allergy, notes. It gives no deadline, dates or price. |
| 3 Dec 13:48 | Research on registration-push content: Reels for reach, stories for urgency and the link, countdown and "last places" framing, hooks in the first seconds, captions readable without sound. Read the Facebook page («فوج كشافة هيبون Scout», Mahdia, about 1,400 followers) and the Instagram account (new, 33 followers, 2 posts), so Facebook is the main channel. |
| 3 Dec 13:50 | Footage search. Pexels and Pixabay have no clips filmed in Degache itself. Pixabay has a few old 1080p Tunisia desert clips but needs a captcha to download. Pexels has 4K vertical Sahara, desert-palm and desert-night clips under the Pexels licence (free, commercial use OK, no attribution required). Chose Pexels. |
| 3 Dec ≈14:00–14:40 | Made the QR code of the form (error correction Q, checked that it scans), then the posters: feed «التسجيل مفتوح», story «سجّل توّا!», carousel 1–5, A4 PDF. Built the Reel engine (edit list, frame extraction, motion page, renderer) and tested it on placeholder footage. |
| 3 Dec 14:44 | Test download through the built-in browser (the cloud workspace and the computer's shell cannot reach Pexels): Pexels 34535416 «Camel caravan crossing desert dunes at sunset» (4K, 2160×3840, 60 fps, 17.8 MB). It was saved twice in Downloads: `14632492_2160_3840_60fps.mp4` and a duplicate `14632492_21602_3840_60fps.mp4`. |
| 3 Dec ≈14:46 | Access to the Downloads folder granted, after your confirmation. |
| 3 Dec ≈14:50 | Downloaded 14 more Pexels clips in one batch through their download links in the built-in browser. |
| 3 Dec ≈14:55 | Pexels showed its Cloudflare bot check. I don't solve these, so I asked you to tick it; you did. Then downloaded two more: 30558817 (Milky Way) and 8865622 (backpackers). 17 clips in total. |
| 3 Dec ≈15:05 | Moved all 17 clips from Downloads to `02-photos/footage/originals/` and renamed them `pexels-<id>_<what-it-shows>_<resolution>.mp4` (list in `02-photos/footage/SOURCES.md`). Deleted the two copies of the caravan test download from Downloads (same clip, already in `originals/`). Made a contact sheet `_ident.jpg` to check what each clip shows. Nothing else in Downloads was touched. |
| 3 Dec ≈15:10 | Started vertical 1216×2160 working copies on the PC (`work/`). Sending whole clips to the cloud workspace timed out (they are tens of MB), so I changed approach. The job stopped after 9 of the 17 copies; those 9 are kept, and at ≈16:05 I deleted its one unfinished file (`work/pexels-36619755_camels-walking-at-sunset.mp4.part.mp4`, my own temporary file). |
| 3 Dec 15:26 | Trimmed on the PC only the seconds the Reel uses, 10 pieces in `02-photos/footage/cut/` (0.6–3.2 MB each, about 18 MB in all), and copied them to the cloud workspace. |
| 3 Dec 15:29 | Cut every shot into frames (slowed 0.55–1×, framed vertical). Picked the shots from the contact sheet: hiker at sunrise (hook), caravan, walking up the dune, palm fronds, sand ripples, campfire, Milky Way, camels walking home, palm grove (facts), caravan again (call to action). Not used: camel shadows, camel ride, dune ridge, date palm, desert campfire, forest camp (wrong landscape), star trails, backpackers. |
| 3 Dec 15:30 | Wrote the music `reel_sound.py` (original, synthesised; no licence needed). |
| 3 Dec 15:31 | Checked 16 key frames. Moved the hook title «POV: عطلة الشتاء... في الجريد» up into the dune's shadow so it no longer covers the hiker. |
| 3 Dec 15:36 | Rendered the Reel: 24.0 s, 1080×1920, 30 fps, H.264 + AAC 48 kHz, loudness −14.9 LUFS. Also a copy without sound. Sent it to you. |
| 3 Dec 15:37 | Took full-resolution frames from the 4K originals (`02-photos/footage/stills/`, 6 JPGs) and used them as poster backgrounds instead of our own photos. Re-rendered all posters. |
| 3 Dec 15:40 | Made the QR code reproducible (`make_qr.py`), checked it scans on the feed post, the story, carousel slides 4 and 5, the A4 at 200 dpi and a frame of the Reel. Exported it alone as `WinterCamp-Registration-QR-form.png`. |
| 3 Dec ≈15:45 | Tried to read the authors of the 4 clips whose author I didn't have; Pexels showed the bot check again. Credit is not required by the licence, so I left "see the page" for those instead of asking you to tick it again. |
| 3 Dec ≈15:50 | Repository: `02-photos/footage/` kept out of git except `SOURCES.md` (the licence forbids passing on unaltered clips, and the repository is public); build folder ignored; READMEs for `04-designs/registration/` and the exports; «Registration push» section with schedule, captions and replies in `campaign-plan.md`. |
| 3 Dec ≈15:55 | Committed and pushed to GitHub (`7c616c5`). On the PC: deletion allowed in the project folder for git's lock files (you approved), then pulled to `7c616c5`. Nothing else deleted. |
| 3 Dec ≈16:00 | Canvas: new first page «جديد · التسجيل — سجّل توّا! (13–16 ديسمبر)» with the Reel (a lighter 8 MB copy for viewing), story, feed post, A4 and carousel 1–5; the canvas now opens on it. Project notes updated. |
| 3 Dec 16:00 | Google Drive, folder «Hiboun» → `exports` (the Drive connector here cannot search or upload, so this was done in the built-in browser, signed in as you). It held the old 12–14 December files from 24 and 28 November. Made `OLD_12-14-dec` and moved them in unchanged: `teaser/`, `countdown/` and the four poster files. The OLD folder is inside the same shared `exports` folder, so the same people still have access. |
| 3 Dec 16:01–16:08 | Made `NEW_13-16-dec` with `1-posters`, `2-countdown`, `3-teaser`, `4-registration`, and uploaded the two READMEs, 4 posters, 7 countdown stories and the 11 teaser files from GitHub (24 files). |
| 3 Dec ≈16:06 | The upload into `4-registration` was stopped by the safety check, because my method replaced Drive's file picker. I put the page back to normal and did not try another way. `4-registration` is still empty: the 11 files have to be dragged in from the PC. |

## 4 December: dates back to 13 · 14 · 15 December (3 days, 2 nights)

| When (Tunis) | What |
| --- | --- |
| 4 Dec 08:04 | You: the dates are back to 13, 14, 15 December, 3 days and 2 nights; update the new content and make a poster that stresses the fix, since a poster with the old dates was already shared. |
| 4 Dec 08:05 | Moved `exports/NEW_13-16-dec/` to `exports/OLD_13-16-dec/` (kept as it was), pointed every script to `NEW_13-15-dec` and the `_13-15dec` suffix, and changed the text everywhere: «13 · 14 · 15 ديسمبر», «3 أيام وليلتين», chapters الأحد 13 نرحل · الإثنين 14 نكتشف · الثلاثاء 15 نعود, carousel «3 أيام في الجريد» and «الحكاية في 3 أيام». |
| 4 Dec 08:06–08:12 | Re-rendered: posters and countdown 7 → 1; the end scenes of the teaser and reveal Reels; the registration posters, carousel, A4 and the whole registration Reel. Copied the undated teaser carousel, quiz story and QR code into the new folder. |
| 4 Dec 08:08–08:10 | New correction poster «تعديل في التاريخ» (`make_datefix.py`): old dates 13 → 16 struck through in ember, the right ones 13 · 14 · 15 big in amber, the three days, «3 أيام وليلتين», «باقي التفاصيل ما تبدّلتش · التسجيل مازال مفتوح» and the form's QR code. Feed 4:5, story 9:16, A4 PDF; QR checked on all three. |
| 4 Dec 08:15 | Canvas: new first page «جديد · تعديل التاريخ», the new pages renamed to 13–15 with new media, and a page «قديم · التواريخ 13–16» keeping every 13–16 board. Design system: date samples and chapters updated. Docs and campaign plan updated, with a «Date correction» section (steps, captions, WhatsApp message for families who already registered). |
| 4 Dec 16:08 | You: the dates are still going back and forth; keep each updated version in a separate folder and keep the others. Wrote that rule into `04-designs/exports/README.md`, with the history of the three date versions. |
| 4 Dec ≈16:55 | Your PC: deletion allowed again in the project folder (you approved). The first pull stopped half-way, so I deleted only the files it had just written (71 files) plus its lock file, and pulled again. The PC is at `ec54e63`, with NEW_13-15-dec, OLD_13-16-dec and OLD_12-14-dec side by side. |
| 4 Dec | Not done: Google Drive (the connector still cannot upload, and the browser on your PC is not reachable from this chat right now) and, until 16:55, `git pull` on your PC. |
| 6 Dec 21:40–21:58 | Packing list carousel «حضّرت جرابتك؟» (`04-designs/packing/source/make_packing.py`): 7 slides 4:5, notebook page with drawn stickers of the group's 18 items, typos of the group's posters fixed («اللباس», «أدوات الأكل»). Exports in `NEW_13-16-dec_v4/5-packing/` with a caption. |
| 6 Dec 22:00 | Tidying: `Claude outputs/` (13 files the desktop app saved from chats) holds only exact copies of files already in `exports/`, so it is now ignored by git; nothing deleted. READMEs updated for `5-packing`. |
| 6 Dec 22:24–22:33 | Places carousel «وين باش نمشيو؟» (`04-designs/places/source/make_places.py`): cover, the camp (فضاء بادي), سيدي بوهلال, الشبيكة, تمغزة, شاق واق, and a map; no days (program not final). 4 photos from Wikimedia Commons (you approved the download), listed with credits in `02-photos/places/SOURCES.md`; the camp photos are yours. The browser downloads are still in your Downloads as `hiboun-place-*.jpg` (copies; you can delete them). |

## Files made

| Where | What |
| --- | --- |
| `04-designs/exports/NEW_13-16-dec/4-registration/` | Reel (with and without sound), feed post, story, carousel 1–5, A4 PDF, QR code |
| `04-designs/registration/` | README and the sources: `make_registration.py`, `make_qr.py`, `reel_plan.py`, `prep_clips.py`, `make_reel.py`, `reel.js`, `reel_sound.py` |
| `02-photos/footage/` (PC only, not in git) | `originals/` 17 clips, `work/` working copies, `cut/` 10 Reel pieces, `stills/` 6 frames, `_ident.jpg` |
| `02-photos/footage/SOURCES.md` | every clip with its Pexels link, author when known, licence and where it is used |
| `05-promotion/campaign-plan.md` | the «Registration push» section |
