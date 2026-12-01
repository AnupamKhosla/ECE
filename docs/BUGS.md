# ECE bugs

Each entry keeps the owner's words, a count ("Reported: N×") with dates, and its current status. A higher count means
a higher priority.

## Main reading text is too light (grey) across the site (owner, 2026-11-30) — Reported: 1×
- Owner, 30 Nov, on the home page's opening line "Build a foundation in electronics by working at the bench. Then use
  what you can measure and explain to repair equipment, commission building controls or build your own systems.":
  "Font colour change to same blushes full black like "#1b1d21" and similar places across the site where you have
  lighter text which is main text not tags or lesser imp text make it dark."
- Cause: the opening paragraph of every page (`.lede`) and some other main paragraphs (book and part descriptions on
  the home page) use the secondary-text colour `--muted` (#5b6170 in light mode) instead of the main text colour
  `--ink` (#16181d).
- Fixed and live: committed in c0be6e5 on 1 Dec 00:37 IST and pushed to GitHub Pages. `.lede`, the home page book and
  part descriptions, the chapter-card descriptions and the legacy `.intro` now use `--ink`. Secondary text `--muted` is darker: #5b6170 → #3e434c in light
  mode and #b5bcc6 → #c3c9d1 in dark, so it is only slightly dimmer than the main text (global small-text rule).
  `node --test tests/theme.test.mjs` passes.

## On ecelab.pages.dev chapters lost their sidebar mark, pager and progress (found 2026-12-01) — fixed
- Not reported by the owner; found on 1 Dec ~20:00 IST testing the new free address (docs/FEATURES.md, "Free web
  address(es)"). Cloudflare Pages always serves `/theory/t73-x.html` as `/theory/t73-x` (it redirects the .html form),
  and app.js found the open chapter by the address's file name with ".html", so on that host no chapter was "current":
  no sidebar mark, book colour, previous/next links or progress ticks. GitHub Pages and Firebase keep ".html".
- Fixed 1 Dec: app.js adds ".html" back when the address has none. Tested on ecelab.pages.dev after the deploy.

## The home page's "recent" box on the free copies (found 2026-12-01) — open, small
- The hub's recently-updated list (app.js, `#feed`) sorts chapters by each file's Last-Modified header. Cloudflare
  Pages sends none, so on ecelab.pages.dev the box says "Chapters will appear here as they are written." Firebase and
  GitHub Pages send the deploy time for every file, so there the list is 12 chapters with the same time rather than
  the ones really changed last. A true list needs the dates from git (for example written into toc.js by a script).

## The 95th-percentile cycle time was printed as "P155" (found while reviewing P146, 2026-12-01) — fixed
- Not reported by the owner; found on 1 Dec while adding widgets to P146. Sixteen places in T68, P146, P165 and P137
  wrote "P155" (the stop-and-restart lesson's number) where they meant P95, the 95th-percentile cycle time, for
  example "P155 cycle ≤9.5 s" and "the pooled P155 hides B’s slow cycles". The wrong text was there from the commit
  that added these pages (5ed278b); how it arose is not recorded. Links to the P155 lesson were left unchanged.
- Fixed and live on 1 Dec: every percentile use reads P95 again.

## Most inline photos could not be enlarged (found in an audit, 2026-12-01) — fixed
- Not reported by the owner; found on 1 Dec at 11:10 IST while checking the AGENTS.md rule "Make them enlargeable on
  the same page". 505 of 626 inline photos, on 285 pages, sat in a `<figure>` with no preview link, and most pages
  did not load `image-preview.js`.
- Fixed and live on 1 Dec (7c4b66f): any figure photo that is not already a link opens wide in the same dialog, with
  its caption and credit link; app.js loads the script where a page does not.
- Inline `<svg>` drawings in figures had the same gap. Fixed on 1 Dec at 11:35 IST: on screens wider than 600 px a
  click (or focus and Enter) opens a copy of the drawing wide in the same dialog with its caption. Excluded: widget
  drawings, photo annotations, and drawings a page script updates (P16, P17, P20). On phones the drawings scroll
  sideways instead (entry below).

## Two Lenovo videos on P129 no longer play (found in the video check, 2026-12-01) — fixed
- Not reported by the owner; found on 1 Dec at 11:25 IST by `tmp/check-youtube.py`, which asks YouTube's oEmbed
  endpoint about all 222 videos the pages link. 220 answered 200. Two, both on P129, answered 403, and their watch
  pages say "Video unavailable": `D9whPZge5ws` (Lenovo, Yoga Book 9i on-screen keyboard and gestures) and
  `YSTTPimYgys` (Lenovo, placing the detached keyboard and virtual touchpad).
- Fixed on 1 Dec at 11:35 IST, checked as playing: Lenovo Consumer's own video on calling up and customising the
  on-screen keyboard (`bMEAjGq8Q7Q`, 52 s), and Lon.TV's June 2023 review of the 13IRU8 opened at its Keyboard & Pen
  chapter (`guUK1fbBAl8`, from 5:00), labelled as an independent reviewer.

## Three dead external links: Modbus spec, Sunon fan datasheet, a closed job advert (link check, 2026-12-01) — fixed
- Not reported by the owner; found on 1 Dec at 11:50 IST by `tmp/check-external.py` (895 of 1,177 external links
  checked; SEEK skipped by the standing rule; Wikimedia, de.wikipedia and gomeasure stopped after a 429).
- Dead: P175's Modbus application protocol PDF (404; modbus.org moved it), P190's Sunon MF40100V1-1000U-G99 datasheet
  on vikiwat.com (HTTP 451 in a browser too) and C21's Aussie Broadband LinkedIn advert (404, closed).
- Fixed on 1 Dec: P175 links modbus.org's current V1.1b3 PDF (section 6.3 checked); P190 links Sunon USA's own G99
  datasheet at page 6, the dimension drawing; C21 says the listing has closed (the careers page sits behind a bot
  check, so no unchecked link was put in its place).
- Not defects: 140 answers of 403 and 33 timeouts or certificate errors came from shops and government sites that
  refuse scripted requests; element14, ST and Jobs and Skills Australia pages opened normally in a browser. GitHub
  answered 503 and its "Unicorn" error page during the check.

## Drawings said "orange" for the book's accent colour, which is no longer orange (live check, 2026-12-01) — fixed
- Not reported by the owner; found on 1 Dec at 11:55 IST while checking drawing enlargement live on P02. Drawings use
  `s-accent`/`f-accent`, which take each book's accent: orange in the Practice Library, teal in Foundation, magenta in
  the job books. Pages moved out of the Practice book kept captions and wire colours that assumed orange.
- Found by a scan of every figure and widget that uses the accent and mentions orange: P02 (Figure 1 caption, "Orange
  outlines" drawn teal), P12 (the ADC staircase, labelled orange, drawn teal) and P20 in Controls Core, where the
  orange Cat6 pair was drawn magenta in Figures 1 and 3 and in the wire-map widget.
- Fixed on 1 Dec: style.css has `s-orange`, `f-orange` and `t-orange` (the Practice colour, already contrast-tested in
  both themes) for things that are orange in real life; those pages use them. Checked in the browser on P20.

## Twelve image captions did not say they were drawings or simulations (photo audit, 2026-12-01) — fixed
- Not reported by the owner; found on 1 Dec at 12:15 IST by a scan of every figure image for alt text, a caption and
  a credit (AGENTS.md). All photos passed. Seventeen course-made images carry no photo credit, rightly. Twelve of
  them did not say in the caption what they were: P134's wiring diagram, P158's two SLAM maps (TurtleBot3
  simulator), P166's MoveIt paths, P167's ngspice plot, P176's simulated camera images, P178's synthetic study, three
  breadboard layouts on P182, and the LED layout on P48 and T26.
- Fixed on 1 Dec: each caption now opens with "Drawing." or a plain note such as "Simulation, not a bench
  measurement." or "Synthetic data, not a measured study.", taken from what each page says about how it was made.

## Widget drawings are too small to read on a phone (found while checking W04 and W10, 2026-12-01) — fixed
- Not reported by the owner; found on 1 Dec at 11:10 IST by loading W10 and W04 in a 390 px wide frame. The widget
  drawings shrink with the page, so their 12 px labels show at about 6–7 px. Nothing overflows the screen.
- Scope: 154 of the site's 162 widget drawings, on 142 pages, are 500 or more units wide. The stylesheet has no
  narrow-screen rule for widget drawings (`img,svg{max-width:100%}` only).
- The same applied to 687 wide drawings in figures on 277 pages.
- Fixed on 1 Dec at 11:25 IST, the way `theory/pn-junction-deep-dive.html` already handled its drawings: app.js wraps
  each figure or widget drawing 500+ units wide in `.svg-scroll`. On screens up to 600 px the drawing keeps a 520 px
  minimum width, so labels show at about 10 px, and scrolls sideways with a shadow at the edge that has more.
  Photo annotation overlays are not wrapped. Checked in a 390 px frame on W10, T04 and P02 (light and dark) and
  unchanged on desktop.

## GitHub emails "Run failed: Pages - main" (owner, 2026-12-01) — Reported: 2×
- Owner, 1 Dec 15:15 IST, pasting the email for a061553 ("Pages: All jobs have failed", deploy failed in 16 seconds):
  "i keep gettign this, i dont wanan get these errors".
- Owner, 1 Dec 16:05 IST, pasting the 11:20 email for cefb0dc (failed in 9 seconds): "stop this bulshit". That email
  and the a061553 one were sent before the fix went live at 15:20; no run has failed since.
- Cause, from the run logs: the upload step finishes ("Artifact github-pages successfully finalized"), then less than a
  second later `actions/deploy-pages` asks GitHub for that artifact and gets "Found 0 artifact(s)". GitHub's own error
  says "Please re-run the deployment at a later time", so it is a short delay on GitHub's side, not the site. It hit 3 of
  about 40 deploys on 1 Dec: cefb0dc (11:20 IST, on deploy-pages v4, never re-run; later pushes replaced it), 9f49e5a
  (12:09) and a061553 (12:37), both re-run by hand and deployed. Each failed first try sends the owner an email.
- Fixed and live 1 Dec 15:20 IST (82240cd): `.github/workflows/pages.yml` now retries the deploy by itself, after 20 s
  and again after 60 s. A run then fails, and emails, only if all three tries fail.
- Proved the same day by a real failure: on the push of 26d48f8 the first try asked for `github-pages` and got "Found 0
  artifact(s)" 0.37 s after the upload; the retry 20 s later found it, deployed ("Reported success!") and the run
  passed (run 46619896495). A manual switch (`gh workflow run pages.yml -f test_retry=true`) makes the first try fail
  on purpose, to test the retry again later.

## The "capacitor photo" cap.jpg is a chart, not a photo (found while building P208, 2026-12-01) — fixed
- Not reported by the owner; found on 1 Dec at 16:50 IST in a headless check of P208. `tutorial/assets/photos/cap.jpg` is
  Elcap's chart of electrolytic capacitor families (Commons E-cap-family-14-02-02.jpg), but five lessons caption and
  describe it as a photo of real capacitors: P07, P182, P185, P187 and P192. AGENTS.md wants a real photo for
  photographic evidence.
- Fixed on 1 Dec at 17:00 IST with real photos, no new files saved: P208 uses capfailed.jpg; P07 and P182 show Zhao
  JingC's CC0 Commons photo of Nippon Chemi-Con snap-in, radial and surface-mount electrolytics (hotlinked, credited);
  P185, P187 and P192 use the course's own photo of ceramic, film and electrolytic capacitors
  (foundation/capacitor-package-comparison.jpg, Aka, CC BY-SA 3.0), since the catalogue test needs a local photo.
  No page uses cap.jpg now; the file is left in place.

## C24 makes field service sound like an electrician's apprenticeship (owner, 2026-12-01) — Reported: 1×
- Owner, 1 Dec night, on P101 and a Limitless Recruitment field service advert: "the descriptio you are giving sounds
  like electritian apprentice kinda thing, it is more like going to place and learning from expert senrior guy with
  me", and earlier "one person can't be expert in all machines, it llooks more like on job training or learnign a lot
  of commericially used products".
- Found: C24 lists skills and licences but never says how a newcomer learns the job: riding along with a senior
  technician, then the maker's product courses, on one employer's product range. It also does not separate the
  licensed kind (industrial machinery, A-grade licence asked) from the kind that takes newcomers (extra-low-voltage
  and plug-in equipment).
- Status: open; part of the Field Service book rework proposed 1 Dec, waiting for the owner's go.

