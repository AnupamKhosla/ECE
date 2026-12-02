# Decisions

Dated decisions, newest topics at the end. A later decision updates the old entry ("superseded …") instead of
contradicting it. Goals are in [GOALS.md](GOALS.md).

## Fable 5.2 runs this project as a trial (owner, 2026-11-30)

- The owner switched the ECE session to Fable 5.2 himself (`/model`, effort xhigh) and said: "I have interntionally
  put fable in charge here. I am lifting my own global ban on fable for a reason. I wanan see if fable is more
  suitedfor this non coding tech sci based work."
- Scope as stated: this project ("here"), to compare Fable 5.2 with Opus 5.5 on the course rewrite. Background and
  the benchmark and Reddit notes are in docs/FEATURES.md (30 Nov, first entry).
- Not changed: `~/.claude/CLAUDE.md` still says Fable 5.2 is banned in every project, and `/model` saved Fable 5.2 as
  the default for new sessions. A new session in any project will therefore start on Fable 5.2 and refuse to work
  until the owner either changes that file or switches the model. Raised with the owner on 30 Nov; his call.

## Course scope: foundation in depth, the rest of ECE by name, one job in depth (owner, 2026-11-30)

- Decided by the owner (his words are in GOALS.md, goal 2): a strong foundation, "having know the names of all ece
  things", "then dedicate full on BMS job". Ruled out by him: deep study of "things i am never gonna touch", for
  example the different types of commercial antenna.
- What it means for the course, which today has about 300 chapters spread over many routes (welding sets, robotics,
  laptop and phone repair, RF, telecom, BMS and more):
  1. one foundation course in a fixed order is the main path;
  2. the other ECE fields and equipment are covered by name, with a short description each;
  3. only the target job's route goes deep.
- The target job is not chosen (corrected by the owner, 30 Nov). A session told him "The working target is BMS
  technician"; he answered "not truely. think again why i said bms might not be the target". BMS was his example
  ("if e.g. we gonan eventually work as a bms technican"), and in the same message he asked the SEEK tracker for
  10–20 kinds of ECE job and 10–20 kinds of IT job "to see my career options". So levels 1 and 2 are built first and
  for any job; level 3 is filled in after the SEEK comparison.
- Not decided yet: what happens to the chapters outside those three (kept as an optional library, or removed). The
  owner has not said; nothing is deleted without his yes.
- Status: plan put to the owner on 30 Nov; no restructuring done yet.

## Course architecture: two books with links, or a third foundation book (owner's question, 2026-11-30)

- The same session wrote that the tutorial would have "nothing used before it's explained". The owner: "no things
  can be linked to theory pages. or you come up with ta third book? foundation book. thats the whole questi onwhat
  archetecture to have?"
- Corrected rule: a lesson may use a part or term before explaining it, as long as the name is a link that shows its
  photo and a short explanation and leads to its theory. This is what he asked for on 30 Nov ("make those names
  links", "an image which shows in pop up"). It also lets a reader who knows a topic skip it.
- Recommendation given to the owner on 30 Nov (his decision is open): a third book, the Foundation course, as the
  front door. It holds about 20 lessons in textbook order; each one has the theory in short, the parts as linked
  cards, one bench experiment and check questions. The Theory book becomes the place for derivations and detail, the
  Practice book the place for job skills, and the Reference shelf the breadth level (every ECE field and kind of
  equipment by name). Links answer "what is this word"; only a single ordered book answers "what do I read next".
- Owner's answer, 30 Nov: "i thnk we can have a theory book separate, it will be proper book with correct undergrad
  level explanaitons. foundation book is good. but the confusiuon is theory and practicle then will have same topics
  repeated? like in foundation book you goona explain same say led with battery circuit. i am confuesd. that is the
  whole point the fundmanetal archetecture of this tutorial."
  - Decided by him: the Foundation book is wanted. The Theory book stays a separate, complete book at undergraduate
    level. The earlier idea that theory chapters "drop the duplicated basics and point back" is withdrawn.
  - Open, his question: how one topic is divided between the books so nothing is repeated.
- Division proposed to him on 30 Nov, and built on 1 Dec after his "Build now" go (below): one home for each level.
  - Foundation: how to use it. The rule, a worked number and one bench experiment. No derivations.
  - Theory: why it is so, at undergraduate level. Physics, derivations, limits. No bench builds or parts lists.
  - Practice: doing a job with it. Procedures, products, fault-finding. It never teaches a rule; it links.
  - Reference cards: the name, photo and symbol, shown as the pop-up in every book.
  - Foundation and Theory have the same topic list in the same order, on purpose, at two levels. The beginner bench
    chapters (Practice parts A, B and R) move into Foundation, so a circuit such as the LED on a battery exists once.
- Role (owner, 30 Nov): "you are rushing into implementing things wihtou answer my questions., your task is not
  implement yet. you are a planner here". Planning only; no course pages are built or changed until he says so.
- Accepted by the owner, 30 Nov: "I like most of your points especially the three books approach." So: Foundation
  (new, the basics of ECE for any job), Theory (separate, undergraduate level) and Practice (job skills), one home for
  each level.
- Status: architecture accepted 30 Nov and built 1 Dec (PROJECT_STATE.md, "Course structure"). The Practice role is
  split: job skills went into the five job books, the other bench chapters into the Practice Library.
- Owner, 1 Dec about 01:25 IST: "remember the archetecture of our tutroial books need realist ic for a human like me. you
  should have training data on teaching, you should know what to do." So the books are planned the way a good course is
  taught: a reading load one person can finish, a clear order, each lesson building on the last, practice and checks
  in every lesson, and nothing in the main path that the target job does not need. The ~300 current chapters are not a
  realistic path; the main path is chosen from them and the rest is an optional library.

## Job books: a shared controls core plus short job books (owner's question, 2026-11-30)

- Owner, 30 Nov: "shall we have 4-5 books on bms, automation, plc etc multiple things, because I have you only for 2-3
  days, later if i find bms job is dead and i need to study somethign else at least i would have the book ready made."
- Constraint: Fable 5.2 is his for 2–3 days (to about 2–3 Dec 2026). The other job routes are insurance.
- Proposed to him 30 Nov (waiting for his answer):
  - Not 4–5 separate full books, because BMS, industrial automation, data centres and fire or security work share
    most of their content. Write the shared part once as a **Controls core** book: sensors and signals (4–20 mA,
    0–10 V), actuators, controllers and their inputs and outputs, control loops and sequences, Modbus, BACnet and IP
    networks, drawings, 24 V panels, commissioning and fault-finding.
  - On top of it, short **job books** that hold only what is specific: BMS (HVAC plant, sequences, Niagara and the
    makers' platforms) and Industrial automation (PLCs, SCADA and HMI, drives, safety) first; a third chosen from the
    SEEK comparison.
  - If the BMS route fails, Foundation and the Controls core still apply and only one short job book is new.
  - Raw material that exists (catalogue, 30 Nov): about 25 chapters on BMS and building controls (Practice parts I, N
    and S, P29, C01–C03, C17, T45, T56) and about 11 on industrial automation (P37, P39–P41, P56, P82, P83, P89, C10,
    T19, T46). Fire has one chapter (C04); data centres have none.
  - Order of work for the 2–3 days, so that what gets cut is worth least: (0) the lesson template, the chapter list
    of every book and the automatic checks, so that another model can continue to the same standard; (1) Foundation;
    (2) Controls core; (3) BMS job book; (4) Industrial automation job book; (5) the third job book and the breadth
    cards as far as the plan's usage allows, otherwise as chapter lists with scope.
- Status: waiting for the owner's answer. Planning only; nothing built.

## How ECE and the SEEK tracker fit together (recorded 2026-11-30)

- The SEEK tracker is a separate project: folder `~/Desktop/Projects/seek_flutter`, repo AnupamKhosla/seek, live at
  https://anupamkhosla.github.io/seek/ ("Opportunity Radar"). Its goal 1 is "Find where the owner can get hired"
  (seek_flutter/GOALS.md). It held 26,820 SEEK adverts on 28 Nov 2026 (seek_flutter/docs/FEATURES.md).
- The tracker supplies the evidence and the course supplies the learning. The tracker shows which jobs exist, how many
  people apply and what each advert asks for. The course teaches the foundation and the skills those adverts name.
- What the course uses from it today: career chapter C00 is built from the tracker's 1–2 Nov 2026 capture of 2,764
  adverts (BMS and controls: 51 adverts, median 19 applicants, against 38 for all adverts; most-named BMS skills:
  drawings, IP networking, BACnet, Modbus, Niagara). The tracker now holds about ten times that capture, so C00 is
  behind the data.
- The tracker's own comparison of 28 Nov: BMS jobs asking 1–2 years had a median of 12.5 applicants; React Native
  jobs asking 5+ years had a median of 83 (seek_flutter/docs/FEATURES.md).
- Collection rules belong to the tracker (seek_flutter/DECISIONS.md and docs/COLLECT_JOBS.md): it runs in the
  owner's signed-in SEEK tab, at most 1,300 requests an hour and 3,000 a day, and stops on any "too many requests".

## Career direction: field jobs that need willing people, not software (owner, 2026-11-30)

- The owner, on the PROFOUND "Service Engineer - BMS" advert (field experience "helpful, but not essential", "willing
  to learn"): "i was looksing for things like this if hthiere is a field where they need a person willing to do job and
  not many people wanana do labour of that kind. forget software. what about other similar jobs? like automation
  instrumentation that kinda of stuff?"
- So the target is ECE field and service work that takes newcomers who are willing to learn and that few people want
  to do. Software is dropped from the comparison. Earlier the same day he said "I dont wanan do labour job"; site and
  service work of this kind is what he now asks about.
- The job is still to be chosen among BMS and its neighbours (automation, instrumentation and similar), from the SEEK
  data and outside sources (docs/career-target-analysis.md).
- 1 Dec night, after the live SEEK and Reddit check: the owner's work rights allow an Australian apprenticeship, and he
  accepts an adult apprenticeship at about A$51k a year: "i dont mind any apprenticship if it is easier to get into
  say hvac than electrician". So a licensed trade through an adult apprenticeship (refrigeration and air conditioning,
  electrical or another that leads to BMS) is now in the plan, alongside newcomer service jobs. Which trade: the one
  that is easiest to get into, from live adverts.

## Build now: three books, a BMS book and 2–3 more job books, 12 hours non-stop, deployed live (owner, 2026-12-01)

- The owner, 1 Dec 00:30 IST: "with all this later tonight i would want you to improvise whole tutorial and books we
  have, your target will be three books then BMS book and 2-3 more branches of jobs i can get like plc autoamtion or
  somethign next after bms least cmopetetive. you will have to keep working no stop for 12 hopurs. this is a hard
  condition ... you will keep improving and uplaoding deploying live to git branch ... i will leave computer on and you
  HAVE TO keep working".
- This ends the planner-only role of 30 Nov: build and deploy. Books: Foundation, Theory, Practice (DECISIONS.md,
  "Course architecture"), then a BMS job book, then 2–3 job books chosen by the SEEK comparison
  (docs/career-target-analysis.md). "plc autoamtion" is his example; the data ranks the next least competitive
  branches.
- Each finished piece is committed and pushed to main (GitHub Pages serves the site), with the catalogue test passing.

## Second run: until 18:30 IST on 1 Dec, deployed every hour (owner, 2026-12-01)

- The owner, 1 Dec 14:20 IST: "we have at least till 6:30PM today, so you are instructed to work non stop and keep
  deploying every hour or so, so if I lose claude memebership, your latest work must have been already deployed."
- So: work without stopping until 18:30 IST, and push finished work to main (live) at least once an hour; nothing
  half-done is left unpushed for long. The asks for this run are in docs/FEATURES.md (1 Dec: power tools, household
  electricity and relays, HVAC for BMS, board repair, welding to production).

## Pathway book: the apprenticeship route into BMS, researched in depth (owner, 2026-12-02)

- The owner, 2 Dec (night): "record all ofthis info ionour codebase, then start working non stop. what you will do is
  create a new book on pathway. you will research deeply on reddit other websites aussie data, companies website places
  where you get info about apprenticship. our idea is still making my previous career useful, like in hvac I heard it
  is technical knowledge and ninvolevs electrician too yeah? find out if i can truly make a living out of these. and
  then after you finish this, write books or info whatever can help me get these apprenticships, like if I showcase
  hands on work and projects in hvac or bms related stuff may be they get impressed and let me in in electrcican or
  some similar trade? mechnical and fitter would be the completly opposite of what i am."
- So: a new book, "Pathway", in two halves. First the research: which apprenticeship (HVAC and refrigeration,
  electrical, a BMS or instrumentation apprenticeship), how each works, how much electrical and technical work each has,
  whether it pays a real living, and whether an electrical licence or a BMS apprenticeship leads into BMS. Then the
  help: how to get taken on, and hands-on projects in HVAC and BMS to show employers.
- Ruled out by the owner: mechanical fitter and similar mechanical trades ("completly opposite of what i am"), even
  though they were the least crowded first-year adverts on 1 Dec.
- The route should use his IT and electronics background, and its pay has to be weighed against his long-term
  goals (kept in private notes, not in this public repo).
- Work rule, same as before: work without stopping, deploy to the live sites about every hour.
- Privacy: the repository is public, so personal details (work-rights status, age, personal goals beyond what the
  book needs) are kept out of the repo and the book; the book is written for any adult career changer with an IT or
  engineering background.

## Official sources saved in the repo; apprentice money in Pathway C40 (owner, 2026-12-02)

- The owner, 2 Dec: "https://www.dewr.gov.au/skills-support-individuals/resources/australian-apprenticeships-incentive-system-guidelines
  things liek this etc downlaod in our repo", after asking for all Victorian grants and subsidies to be documented in
  the Pathway book, with the best route to "full time job plus apprenticeship plus grants ... all in one go".
- So official documents behind the book's money and eligibility claims are kept in `docs/sources/<topic>/`: the
  original PDF, a plain-text copy in `text/`, and a README listing version dates, source pages, licence and the rules
  most often needed. First set: `docs/sources/apprentice-money` (DEWR guidelines, FAQs, KAP factsheet, payments
  overview, priority list v5.2, support-loan guidelines; Victoria's Skills First eligibility guidelines).
- Not committed: documents that print a named person's direct phone or email (the Premier's SEC Apprenticeship Academy
  release lists a staffer's mobile); those stay in the gitignored tmp/ and are cited by link.
- DEWR content is CC BY 4.0 (© Commonwealth of Australia) except logos, the Coat of Arms and images.
- The money chapter is Pathway C40, after C39 in Part 1; C27 and C35 link to it.

