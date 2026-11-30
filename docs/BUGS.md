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
- Fixed locally on 30 Nov, not yet committed or live. `.lede`, the home page book and part descriptions, the chapter-card
  descriptions and the legacy `.intro` now use `--ink`. Secondary text `--muted` is darker: #5b6170 → #3e434c in light
  mode and #b5bcc6 → #c3c9d1 in dark, so it is only slightly dimmer than the main text (global small-text rule).
  `node --test tests/theme.test.mjs` passes.
