# ECE Workbench: how things work now

Short facts with dates. Decisions and the owner's words are in DECISIONS.md; asks in docs/FEATURES.md; bugs in
docs/BUGS.md; the career evidence in docs/career-target-analysis.md.

## Site and deploy (checked 1 Dec 2026)
- A static site: plain HTML pages in `tutorial/`, no build tool. Shared files in `tutorial/assets/`.
- Live at https://anupamkhosla.github.io/ECE/ from the public repo AnupamKhosla/ECE. Every push to `main` runs
  `.github/workflows/pages.yml`, which copies `tutorial/` to the site root, drops `_template.html`, and writes small
  redirect pages so old `/ECE/tutorial/...` addresses still work. GitHub Pages is free for a public repo.
- Free copies since 1 Dec ~19:30 IST (owner's ask, docs/FEATURES.md "Free web address(es)"): https://ecelab.pages.dev
  (Cloudflare Pages project `ecelab`, direct upload, free plan: unlimited bandwidth), https://ecelab.web.app,
  ecelab.firebaseapp.com and https://ecelab-site.web.app (Firebase Hosting, Google Cloud project `ecelab-site`, no
  billing account, so Spark: 10 GB stored, 360 MB a day served, then it stops for the day). They do NOT update on push:
  run `python3 scripts/deploy-mirrors.py` (publishes tutorial/ of origin/main, adds a 404.html; needs the gcloud and
  Wrangler logins on this Mac). The pages use relative links only, so the copies need nothing from github.io. GitHub
  Pages stays the main address until the copies update on every push (owner's yes needed for the credentials).
  New Pages projects: since the evening of 1 Dec, Wrangler hands `pages project create` to Cloudflare's Workers-based
  Pages, which failed; `--force` made a regular one (deploy-mirrors.py --setup).
  State 1 Dec ~20:05 IST: all three live and tested with github.io made unresolvable (tmp/mirror-test.mjs: home,
  chapter search, a chapter with its photos and sidebar mark, 404; nothing fetched from another host). A deploy
  uploads only changed files (seconds). Cloudflare Pages drops ".html" from addresses (/theory/t73-x); app.js handles
  that since 2ff7381 (docs/BUGS.md). Wrangler's Cloudflare login vanished from this Mac between 19:19 and 19:34 on
  1 Dec, cause unknown; the owner signed in again at ~19:58 (`wrangler login --browser=false`, link opened in his
  Chrome: the plain `wrangler login` opened its page where he could not see it). Expired again on 2 Dec at 07:16
  IST ("Your auth token has expired and could not be refreshed"). Signed in again on 2 Dec at about 14:00 IST at the
  owner's request ("have it login in my browser"): `npx wrangler login --browser=false` run in the background, its link
  opened with the browser bridge (`/open`) in the owner's Chrome, where he was already signed in to Cloudflare, and
  "Authorize" clicked there. Wrangler waits only about 2 minutes for that click; two earlier tries timed out. Pages
  deployed again the same minute. GitHub Pages updates on every push.
- Check a deploy with `gh run list --repo AnupamKhosla/ECE --limit 5`. Three times on 1 Dec a run failed at
  deploy-pages with "No artifacts named github-pages" although the upload step had passed (a GitHub-side hiccup), and
  each failure emailed the owner. Since 1 Dec 15:20 IST pages.yml retries the deploy itself, after 20 s and 60 s, so a
  run fails only if all three tries fail (docs/BUGS.md). If one still fails: `gh run rerun <run id> --repo AnupamKhosla/ECE`.
- Live check: `python3 tmp/live-sweep.py` (gitignored) fetches every page and every local image, script and stylesheet
  they use from the live site and lists anything not 200. Last run 1 Dec 14:40 IST: 321 pages, 322 assets, 0 problems. A single
  503 right after a deploy is GitHub Pages settling: fetch that page again, then rerun the sweep.
- Since 1 Dec 12:20 IST the workflow uses checkout@v7, configure-pages@v6, upload-pages-artifact@v5 and
  deploy-pages@v5, all on Node.js 24 (read from each release's action.yml); before that, every run warned about
  Node.js 20. upload-pages-artifact v4 and later leave dotfiles out of the artifact; the site has none, and the old
  `.nojekyll` line was dropped because an Actions deploy runs no Jekyll.
- Local preview: `python3 -m http.server 8765 --bind 127.0.0.1 --directory tutorial`. On localhost the page script
  checks for file changes every 8 s and reloads.

## Course structure (1 Dec 2026; DECISIONS.md, "Build now")
- `tutorial/assets/toc.js` is the whole catalogue: books → parts → chapters `{n, file, title, d, planned?}`. Each
  book also has `group` (the heading it sits under), `title` and `short` (used in each page's eyebrow).
- Books in order: Foundation (start here, about 32 lessons), Pathway (also under "Start here", 2 Dec), Theory (look
  up why), the job books Controls Core, BMS Technician, Fire and Security, Field Service, Automation and
  Instrumentation, then the Library: Practice Library, Job Market and Careers, Welding Equipment, Reference Shelf.
- Chapter IDs and file paths never change when a chapter moves to another book; thousands of in-text references use
  them. Files stay in `practice/`, `theory/`, `career/`, `welding/`, `reference/` whatever book they are in.
- A chapter marked `planned: true` shows as "planned" in the sidebar and is skipped by the tests until written.
  Each job book opens with a "the work and the way in" chapter built from docs/career-target-analysis.md: C22 BMS,
  C23 fire and security, C24 field service, C25 automation (1 Dec). Written on 1 Dec: P193 (five field signal types),
  P194 (BMS service call), P195 (fire detector zone), P196 (instrument loop check). No chapter is planned now.
- C26 (1 Dec, Job Market and Careers Part 1 after C00): Australian electrotechnology courses by national code, the
  occupations they lead to with Jobs and Skills Australia's numbers employed and median pay (ANZSCO basis, no longer
  updated), where BMS fits and the licence line, textbooks and training gear, and evidence to show employers. Sources:
  docs/australian-tafe-research.md.
- Pathway book (`id: "pathway"`, 2 Dec; DECISIONS.md, "Pathway book"): an adult with a technical or IT past getting
  an Australian apprenticeship that leads into HVAC controls and BMS. Part 1 "Choose the route": C27 how an
  apprenticeship works in Victoria, C28 which trade (refrigeration, electrical, instrumentation), C29 inside the
  refrigeration trade (units, the restricted electrical licence), C30 pay and what the four years cost (calculator),
  C31 four routes from a trade into BMS. Part 2 "Get taken on": C32 channels, tickets, resume, interview, trial day
  and an application tracker (localStorage key `ece-c32-apps`); C33 five extra-low-voltage projects and a one-page
  project sheet; C34 a timed aptitude practice test (37 question types); C35 the first year, with a take-home pay estimate
  (ATO 2026-27 rates); C36 where to apply in Melbourne, whose shortlist writes into the C32 tracker's key. Part 3 "Where it
  leads": C37 data centres (construction vs operations, the citizenship/NV1 rule most Melbourne entry routes set, a
  roster-vs-day-job pay calculator). All published 2 Dec. Evidence: docs/career-target-analysis.md, "Pathway research (2 Dec 2026)". Mechanical
  and fitter trades are left out on purpose. Personal details of the owner stay out of the book (public repo).
  C38 (2 Dec, end of Part 1; rewritten the same day after the owner said only licences count): licences close to
  electronics: electrician (rail signalling, lifts), refrigeration, ESV's restricted licence in the Electronics or
  Instrumentation class through a job, CASA B2 avionics, ACMA open cabling, NMI verifier. Jobs with no licence
  (forklift technician, relay tester, instrument technician) are named only as left out. Sources read 2 Dec 2026.
  C39 (2 Dec, after C38): the restricted electrical licence step by step: Class 1/2 scope, Energy Safe's licence
  categories, the six steps through a job (employer letter required), 2027 fees (both classes at VU $3,936.45;
  Class 2 alone $2,688.45), time (no time served; processing time unpublished), overseas degrees, and the 41
  Melbourne SEEK adverts of 2 Dec with applicant counts.
  C40 (2 Dec, after C39): money for an adult apprentice in Victoria: the federal incentive payments (KAP $10,000 to
  the apprentice, AATSP $2,500, employer KAP $4,000 from 2027 for employers under 200 staff, Priority Hiring $2,500),
  the support loan, LAFHA, Free TAFE for new apprentices 2027 (electrician, plumbing and four others; not AC&R),
  Skills First, Apprenticeships Victoria's free services, the SEC Apprenticeship Academy; residency rule (citizen or
  permanent resident at the start date, no waiting period; Centrelink differs); KAP trades from priority list v5.2.
- Official source documents (2 Dec): docs/sources/apprentice-money holds DEWR's incentive guidelines, FAQs, KAP
  factsheet, payments overview, priority list v5.2 and support-loan guidelines, and Victoria's Skills First
  eligibility guidelines, each with a text copy in text/ and a README of the rules most often needed. DEWR refuses
  curl, so its files were fetched inside a Chrome tab through the chess-ai browser bridge (/eval with fetch, base64
  back to a project file). The 2027 guidelines and priority list are still to be saved when published.
- Foundation Part 6 "Heating and cooling on the bench" (2 Dec): P238 measures an air conditioner from the outside
  (four DS18B20 probes on the ESP32, air ΔT, condensate, a plug-in power meter, COP, outdoor-air cross-check); P239
  programs the P189/P190 panel as a cold-room controller (differential, minimum on/off times, defrost, drip, delayed
  alarms), mapped to Danfoss ERC 213 and Dixell parameter names. Both calculated or simulated, not bench-tested; their
  sketches pass a clang syntax check against stub headers (no Arduino toolchain on the Mac). No refrigerant handling.
- Theory T78 (2 Dec, Part 11 after T45): the refrigeration cycle worked with NIST WebBook data for R32 (saturation table,
  P–h diagram drawn from the data, superheat, subcooling, flash gas, COP vs Carnot, dirty condenser and low airflow).
  Calculated, not measured. Linked from P210, P238 and C03; it links back to P238 as its bench exercise.
- Practice Library Part L, "Power tools, household wiring and motor starters" (1 Dec afternoon): P197 corded tools,
  P198 cordless tools and packs, P199 household wiring, P200 contactors and a DOL starter, P204 (1 Dec) the
  electrician's verification tests before switch-on (bench part on a cable drum), P205 (1 Dec) test and tag under
  AS/NZS 3760 (bench part with the plug out), P206 (1 Dec) e-bike and e-rickshaw controller repair (bench part:
  a three-LED hall tester on 5 V), P208 (1 Dec) ceiling fans and their regulators, P209 (1 Dec) home inverters and their batteries. P211 (1 Dec) finding why an RCD or a breaker keeps tripping. P212 (1 Dec) testing a three-phase induction motor. P214 (1 Dec) testing a house earth and its earth pit. P215 (1 Dec) repairing an electric water heater (geyser). P216 (1 Dec) repairing a relay-type voltage stabiliser. P217 (1 Dec) the electrical faults of a household fridge. P218 (1 Dec) repairing a single-phase water pump. P219 (1 Dec) repairing an induction cooktop. P220 (1 Dec) repairing an LED bulb. P221 (1 Dec) a washing machine's electrical faults. P222 (1 Dec) a microwave oven that does not heat. P223 (1 Dec) repairing a mixer grinder. P224 (1 Dec) repairing an electric iron. Their builds run on 24 V
  from the P23 panel; theory pages T09, T19, T28, T34 and T74 link back to them.
- Foundation P201 (1 Dec), after P188: a general board-repair method that the laptop, welding and power-tool
  lessons build on.
- Welding Part E (1 Dec): W13 designs W09's 120 A inverter set stage by stage with numbers (calculated, not built);
  W14 turns it into a small production line (planning example). Part F (1 Dec): W15 repairs MIG and TIG sets, W16 repairs and designs 50 Hz transformer sets, W17 repairs plasma cutters. Part G (1 Dec): W18, the control board and firmware for your own sets (designed and calculated, not built). Part H (1 Dec): W19, spot welders, repairing a transformer machine and designing a battery-tab welder (designed and calculated, not built). W20 (1 Dec) sits in Part A after W01: welding itself and the test welds that prove a set. W21 (1 Dec) sits in Part E after W13: the supply side (input current pulses, I1max and I1eff, a boost PFC stage, generators), simulated and calculated. W22 (1 Dec) follows W21: heatsinks, the duty cycle and the heat run, simulated and calculated. The Welding book now has W00–W22.
- BMS P202 (1 Dec), after P115: a chilled-water plant's start order and flow proof, staging, plant load from flow and
  ΔT, low ΔT, condenser approach and four faults from the trend (example data, not tested on a plant).
- BMS P203 (1 Dec), after P202: wiring and commissioning a fan or pump drive on the BMS, from text sources (NIH, ACHR
  News, control.com) and T19; terminal names and limits are labelled examples, not tested on a drive.
- BMS P207 (1 Dec), after P125: RS-485 field-bus faults (MS/TP and Modbus RTU), from TIA-485 figures, Beckhoff's MS/TP
  bias value and Chipkin's checklist; readings calculated, the bench trunk not built.
- BMS P210 (1 Dec), at the end of Part 2 after P88: split and VRF air conditioners (superheat and subcooling, compressor
  and run-capacitor checks, inverter units, VRF gateway points and integration faults); calculated, refrigerant work left
  to ARC-licensed technicians (C11).
- BMS P213 (1 Dec), after P80: humidity sensor checks and the economy cycle (enthalpy against dry-bulb changeover,
  three-temperature damper proof); calculated.
- BMS Part 5 "A free home lab: the tools the adverts name" (1 Dec): P225 a free BACnet lab, a simulated room
  controller in bacpypes3 and its shell, tested on the Mac (scripts in tmp/bmslab/, copied into the page); P226 a free
  Modbus TCP lab, a simulated power meter and reader in standard-library Python, cross-checked with pymodbus 3.16.2.
  A Node-RED front-end lab to follow.
- Automation Part 4 "Process control loops" (1 Dec): P227 a free PID tuning lab. The simulator is
  `tutorial/assets/labs/tank-pid/tank_pid.py` (standard library only, served for download); its figures come from
  real runs via `tmp/tank_figs.py`, and the page is built by `tmp/build_p227.py` from `tmp/p227_body.html`.
- P230 PLC analogue-input block (1 Dec, Automation Part 2): model `tutorial/assets/labs/analog-plc/analog_scan.py`
  (standard library, served for download), page built by `tmp/build_p230.py` from `tmp/p230_body.html` (the trend is
  drawn from real runs). The Structured Text block was not compiled on a PLC; the page says so.
- P231 instrument tubing (1 Dec, Automation Part 3): hand-written HTML; not built. Supplier facts checked 1 Dec:
  Swagelok part numbers on products.swagelok.com, copper coil at Ricambi and Arncliffe Babylon, gauge RS 231-0191; no
  Australian stockist found for a 1/4 NPT Schrader fill valve (the page says so).
- P232 thermocouple and Pt100 check (1 Dec, Automation Part 3): checker `tutorial/assets/labs/temperature/tc_check.py`
  (NIST type K and J coefficients copied from its90.nist.gov/downloadFiles/type_k.tab.txt and type_j.tab.txt; matches
  NIST's table). Hand-written HTML; the bench check was not done on real probes.
- P233 P&ID and documents cross-check (1 Dec, Automation Part 3): hand-written HTML with an inline SVG P&ID; the plant
  and documents are invented. Letter meanings checked against the Engineering ToolBox ISA code table.
- P234 ratio and split-range control (1 Dec, Automation Part 4): simulator
  `tutorial/assets/labs/ratio-split/ratio_split.py` (standard library; `ratio` and `split` commands write CSVs to the
  working folder). Figure 3 is built by `tmp/build_p234.py` (not in git) from two `split --kc 45` runs; to rebuild it,
  rerun those two commands and redraw from split.csv. Simulated only.
- P235 HMI tag and alarms (1 Dec, Automation Part 2): `tutorial/assets/labs/hmi/hmi_engine.js` is loaded by the page
  with a script tag and also runs under Node (`require`), which is how the page's tables were produced. Fixed-seed
  scenario, so every run gives the same counts. No HMI package installed.
- P236 valve positioner (1 Dec, Automation Part 4): `tutorial/assets/labs/valve/positioner_check.py` (stroke and step
  commands, five faults) and a JavaScript copy of the same model inline in the page; both give identical stroke-test
  figures (checked 1 Dec). Simulated only.
- P237 DP transmitter and manifold (1 Dec, Automation Part 3): `tutorial/assets/labs/manifold/manifold_engine.js`
  (browser and Node; `node manifold_engine.js` prints the page's results table). Invented transmitter limits.
- T77 hazardous areas and gas detection (1 Dec): theory only, hand-written HTML (no build script); photos are
  comparable equipment from the library, labelled as such.
- P229 cascade and feedforward (1 Dec): simulator `tutorial/assets/labs/tank-pid/tank_cascade.py` (P227's tank plus a
  supply pressure, FT-100, FT-102 and FIC-100; tank_pid.py is unchanged), figures from real runs via
  `tmp/cascade_figs.py`, page built by `tmp/build_p229.py` from `tmp/p229_body.html`. Simulated only.
- Flow and level (1 Dec): T76 theory (built by `tmp/build_t76.py` from `tmp/t76_body.html`, which draws the square-law
  figure) and P228, whose numbers come from `tutorial/assets/labs/dp-check/dp_check.py` (standard library, served for
  download). Calculated only; no meter or transmitter was used.
- `docs/uee42220-crosswalk.md` (1 Dec): every UEE42220 Instrumentation and Control unit against our chapters, with
  the gaps in priority order.
- Fixed 1 Dec: 25 pages built on 30 Nov–1 Dec (P206–P226, W20–W22, C26) had `<meta name="description">` without
  `content=`, so the description showed as stray text at the top of the page. Pages and their tmp/build-*.py fixed.
- Bench circuits not yet built for the course say so on the page ("Built or calculated?"), with what was calculated.
- Foundation is read in catalogue order, so a lesson's "Before this" may only name earlier Foundation lessons (Theory
  links are fine). `tests/catalogue.test.mjs` fails otherwise (1 Dec). On 1 Dec P109 and P110, which need the scope,
  moved after P15, and P189 took over the ESP32 board setup that had only been in P183 (Practice Library).
- Each job book assumes Foundation and Controls Core. A job-book lesson's "Before this" may not name a later lesson of
  the same book, nor a lesson in another specialist book (`tests/catalogue.test.mjs`, 1 Dec); BMS and Automation
  were reordered and four prerequisites repointed that day. Pointers into the Library (Practice, Welding) are allowed
  as reference; five remain (docs/FEATURES.md, job books).
- Each page hard-codes its book label: `<body class="book-<id>">`, the breadcrumb line and the eyebrow. After moving
  chapters, run `node scripts/sync-chapter-labels.mjs`; the catalogue test fails if a page's label drifts.
- Shared files carry a cache version in every page: `style.css` `?v=20261201-orange` (1 Dec, fixed orange drawing
  classes; before that `-phone`, drawings scroll sideways on phones); `app.js`, `image-preview.js` and `image-preview.css` `?v=20261201-draw` (1 Dec, drawing enlargement;
  app.js also writes this version when it loads the preview files itself). Change it on
  all pages when toc.js, app.js or style.css change in a way readers must get at once. GitHub Pages lets browsers
  cache files for 10 minutes, so an unchanged version string only delays an update by that long.

## Page features
- `app.js`: sidebar and pager from the catalogue, home-page book cards grouped by `group`, chapter search, the
  light/dark switch, and part cards (below).
- Part cards: P192 "Meet the parts and tools" has one card per part or tool (`id="part-<name>"`). A link in any
  lesson written as `<a href="p192-meet-the-parts-and-tools.html#part-resistor" data-part="resistor">resistor</a>`
  opens that card in a pop-up; without JavaScript it is a plain link. Every Foundation lesson links the first
  teaching mention of each part this way (1 Dec, made with `tmp/link-parts.py`, which is gitignored; rerun it with
  `--apply` on a new page). `tests/catalogue.test.mjs` fails if a link names a card P192 does not have.
- `image-preview.js/.css`: same-page photo enlargement in one dialog. Links with `data-image-preview` open their
  image with a note and a source link. Since 1 Dec every photo in a `<figure>` that is not already a link can also be
  clicked (or focused and Enter) to open wide, with its caption and the caption's credit link. app.js loads the
  script on any page with figure photos or drawings that does not include it. Before this, 505 of 626 inline photos
  on 285 pages could not be enlarged. Inline `<svg>` drawings in figures open the same way on screens wider than
  600 px (a copy with ids removed, so marker references still resolve to the original). Skipped: widget drawings,
  photo annotations and drawings a page script updates (found by their ids in the page's scripts: P16, P17, P20).
  Not covered: the standalone `theory/pn-junction-deep-dive.html`, which does not load app.js.
- Colours: `theme.css` tokens, one accent per book family (`--found` Foundation, `--theory`, `--job` for the five
  job books, `--practice`, `--career`, `--tip` welding, `--ref`). `tests/theme.test.mjs` checks their contrast.
- Widgets (checked 1 Dec 11:10 IST): every published chapter has an inline drawing or an interactive widget except
  P00, P192, W00, W07 and C23 (route maps, a photo gallery, a manuals list and a career page). Each widget is
  inline HTML plus a small script in the page itself, `<div class="widget" id="…">` with `<span class="label">`, no
  shared widget library. Drawings use the stylesheet's SVG classes (`t-small`, `s-line`, `f-panel`, `f-green` …),
  which follow the light/dark theme; text drawn on a coloured fill uses `f-panel` so it stays readable in both.
  `*-accent` takes the book's accent (orange Practice, teal Foundation, blue Theory, magenta job books), so never call
  it by a colour name in a caption; something orange in real life (a Cat6 pair) uses `s-orange`/`f-orange`/`t-orange`.
  On phones (up to 600 px) app.js wraps every figure or widget drawing 500+ viewBox units wide in `.svg-scroll`,
  which keeps it at least 520 px wide and scrolls sideways with edge shadows (1 Dec; docs/BUGS.md).
- Self-check questions (`<details class="quiz">`) and a skills checklist are on every published chapter except C21,
  a job list (scan 1 Dec 10:40 IST).
- The page edits of 1 Dec were made by generator scripts in `tmp/build-*.py` (gitignored): each reads a page from a
  named commit with `git show`, checks its anchor text appears once, inserts the widget and writes the page.

## Photos and videos
- Local photos in `tutorial/assets/photos/` (credits are in each page's caption; `node tmp/photo-credits.mjs <file>`
  finds them, tmp/ is gitignored). P192 also shows eight Wikimedia Commons photos linked from upload.wikimedia.org
  (owner, 30 Nov: pop-up images "would be just links"). All 30 P192 photos loaded on 1 Dec.
- Every published chapter needs a local photo and a named video (AGENTS.md; `tests/catalogue.test.mjs`).
- Videos are YouTube links, 222 distinct videos on 292 pages (1 Dec). `python3 tmp/check-youtube.py` asks YouTube's
  free oEmbed endpoint about each id in `tmp/youtube-ids.txt` (both gitignored; rebuild the list by scanning the
  pages for YouTube ids). 200 means playable; a 403 can be embedding switched off, so open the watch page and read
  `ytInitialPlayerResponse.playabilityStatus` before replacing a video. On 1 Dec all but P129's two Lenovo videos
  played; those two were replaced (docs/BUGS.md).
- Other external links: 1,177 distinct URLs on 405 hosts (1 Dec). `python3 tmp/check-external.py` checks the list in
  `tmp/external-urls.json` with one polite queue per host and stops a host on a 429; it skips SEEK. Many shops and
  government sites answer 403 or time out for any script, so only a 404, 410 or 451 (or a page that also fails in a
  browser) counts as dead.

## Tests
- Run each file on its own: `node --test tests/catalogue.test.mjs tests/theme.test.mjs tests/robotics.test.mjs`.
  `node --test tests/` fails with "Cannot find module".
