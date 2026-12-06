# Lessons learned (read this first in a new session)

Mistakes and traps from the sessions of 27 Nov – 6 Dec 2026, and what to do instead.

## Facts and dates
- **The camp facts change often** (dates went 12–14 → 13–16 → 13–15 → 13–16 final). When the user changes a fact, update the **project notes** (`claude/hiboun-identity-winter-camp-v1.md`) and `01-brief/camp-info.md` **first**, before any rendering. Once a session ran out of usage before updating the notes, and another chat then told the user the trip home was on the 15th.
- Current facts: 13 → 16 December 2026, home Wednesday 16; phones 22 882 867 · 97 711 600; Instagram @girlscout.hiboun (not @scout_mahdia_hiboun). Check the project notes, which win over this line.
- **Versioning rule (from the user):** every change gets a new folder, and nothing is ever deleted or overwritten.
  - The current version is the one `NEW_` folder; the previous one is renamed `OLD_<dates>` with its files untouched.
  - If a date set comes back, number the new folder (`NEW_13-16-dec_v4`, files `_13-16dec-v4`).
  - The canvas works the same way: «جديد» pages for the current version, a «قديم» page for each older one.
  - The history table is in `04-designs/exports/README.md`.
- Don't put claims on a poster that nobody confirmed. For example, «باقي التفاصيل ما تبدّلتش» implies the prices are unchanged, so ask first or flag it. When it's unclear which old version people saw, ask before striking dates through.
- If a request is ambiguous, say how you read it in your reply. For example, "remove the instagram … this is the insta page" was read as replacing the old account with the new one.

## Order of work (usage runs out)
- Do the cheap, important updates first: notes, READMEs, file names. Do the heavy renders after.
- Commit and push after each stage, so a cut-off session loses nothing.
- When the user says usage is low, stop at once: commit, push, and list what's left in 3–5 lines.
- The user wants **short replies**.

## Where a date change has to be made
- Release folder and suffix:
  - `04-designs/source/export.py` (RELEASE, TAG);
  - `teaser/source/render.py` and `make_stills.py`;
  - `registration/source/make_registration.py` and `make_reel.py`.
- Date text:
  - `source/build.py` (CHAPTERS, facts, countdown lines);
  - `teaser/source/make_teaser.py` (end cards, stamp);
  - `make_registration.py` (FACTS, chapters, carousel);
  - `make_reel.py` (info rows).
- Teaser: only `render.py redo teaser s8-end` and `render.py redo reveal r7-stamp r8-end` need re-rendering.
- `make_datefix.py` is pinned to version 3 (13–15). Don't re-run it for other versions.
- After a change, grep the sources for the old dates, and copy the undated files (teaser carousel, quiz story, QR png) into the new folder.
- Then update every README (`exports/`, the `NEW_` folder, each `OLD_` folder, `registration/`, `teaser/`, `04-designs/`, root), the campaign plan's captions and replies, the canvas, the design system's samples and the project notes.

## Arabic layout
- Phone numbers: set them `dir="ltr"`, grouped 2-3-3, each with `white-space:nowrap`. With two numbers, put one per line in narrow boxes (`PHONE_LINES`); otherwise they break in the middle (carousel slides 3 and 4 did).
- Lalezar has no proper "…", so write "...".
- Look at every changed image at full size, including the small text in the boxes, and zoom on phone numbers to check the digit order.
- Scan the QR on every file that shows it with pyzbar; for the PDF, render it at 200 dpi first.

## The user's PC (device bridge)
- `git pull` there needs the user to approve deletion in the project folder, and that approval resets after a pause. First test with `touch .git/_t && rm .git/_t`: if it fails, request deletion **before** pulling.
- A pull that fails half-way leaves `.git/index.lock` and untracked copies of the new files. Remove only the lock and the files that pull just wrote (check their time), then pull again.
- `pkill -f <pattern>` and `pgrep -f <pattern>` match their own command line when it contains the pattern. That once killed the shell, and once reported "still running" falsely. Split the pattern (`P="wor""k.sh"`).
- `device_stage_files` times out on files of tens of MB. Trim on the PC with ffmpeg to the seconds you need (a few MB each), then stage.
- `device_bash` has no internet access for Pexels and similar sites.

## Footage and the web
- Pexels: only the built-in browser can download. If a Cloudflare check appears, **never solve it**: ask the user, or skip it (credit isn't required).
- Raw Pexels clips must not go into git (public repo; the licence forbids passing on unaltered copies). They're gitignored under `02-photos/footage/` and listed in `SOURCES.md`.
- No free footage of Degache itself exists; say so honestly.
- Access to the Downloads folder was refused until the user gave explicit permission for downloads and renames. Ask for that clearly at the start.

## Google Drive
- The Drive connector here has only 4 tools (no search, no upload).
- Uploading through drive.google.com by replacing the file picker with JS was **blocked by the safety check. Don't try it again.**
- Options: the user turns on the Drive connector's file tools in claude.ai settings, or drags the files in themselves. Drive's «Hiboun» → exports folder is behind; see the project notes.

## Rendering and canvas
- Wait for background renders to finish before replying; they get stopped soon after a reply ends.
- A full Reel render takes about 5 minutes. Check key frames first with `make_reel.py check <times>`.
- Canvas assets are capped at 32 MB. Upload a CRF 23 web copy of the Reel (about 8 MB).
- A canvas update means: read `canvas.json` and the boards with `read_file` → copy each old board to `old<ver>-*.dc.html` on a «قديم» page → swap in the new blobs → publish in patch mode.

## Log
- The user asked for a log of everything: `05-promotion/registration-pack-log.md`. Add each action with its Tunis time (UTC+1).
