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

## The 95th-percentile cycle time was printed as "P155" (found while reviewing P146, 2026-12-01) — fixed
- Not reported by the owner; found on 1 Dec while adding widgets to P146. Sixteen places in T68, P146, P165 and P137
  wrote "P155" (the stop-and-restart lesson's number) where they meant P95, the 95th-percentile cycle time, for
  example "P155 cycle ≤9.5 s" and "the pooled P155 hides B’s slow cycles". The wrong text was there from the commit
  that added these pages (5ed278b); how it arose is not recorded. Links to the P155 lesson were left unchanged.
- Fixed and live on 1 Dec: every percentile use reads P95 again.

## Widget drawings are too small to read on a phone (found while checking W04 and W10, 2026-12-01) — open
- Not reported by the owner; found on 1 Dec at 11:10 IST by loading W10 and W04 in a 390 px wide frame. The widget
  drawings shrink with the page, so their 12 px labels show at about 6–7 px. Nothing overflows the screen.
- Scope: 154 of the site's 162 widget drawings, on 142 pages, are 500 or more units wide. The stylesheet has no
  narrow-screen rule for widget drawings (`img,svg{max-width:100%}` only).
- To do: fix it once in `tutorial/assets/style.css` (for example a minimum drawing width inside a sideways-scrolling
  widget, or larger label text on narrow screens), then check a sample of pages at phone width before deploying.
