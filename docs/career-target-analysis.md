# Which job to aim for: what the saved SEEK adverts say

Analysed 30 November 2026 for the owner's question "tell me if BMS is our final target or what should be my ultimater
goal" (docs/FEATURES.md). Source: the SEEK tracker database `seek_flutter/data/seek_jobs.db`, 26,869 adverts at the
time. Script: `tmp/seek_career.py <database> BMS` (tables 1 and 2) and `... BMS entry` (table 3); it only reads.

## Method and limits

- Each advert gets one kind from its **title** (first matching rule). 11,063 adverts matched an ECE or IT kind; the
  other 15,806 are other work (nursing, mining, research and so on) or titles the rules miss.
- Applicant numbers exist only for captures before 15 November 2026, when SEEK stopped showing them. A number is the
  applications to one advert through SEEK. It is not people, not qualified people and not a chance of being hired.
- "Experienced" and "entry" split by title: entry = junior, graduate, trainee, apprentice, assistant, intern, cadet.
  Medians use adverts at least 5 days old when counted. Entry samples are small (often 2 to 15 adverts per kind).
- "Asks for" columns are text matches in the advert. A match means the advert mentions it, not that it is required.
- Coverage differs: ICT, Engineering and Trades technicians were swept fully on 2–5 Nov; some keyword kinds (fire,
  telecom, audio-visual, data centre) only partly. Compare medians and shares, not raw advert totals, across kinds.

## Finding 1: low competition belongs to experience, not to a field

| Kind | Adverts | Experienced: median applicants | Entry adverts | Entry: median applicants |
| --- | ---: | ---: | ---: | ---: |
| BMS / building automation | 132 | 14 | 4 (3%) | 218 (n 2: 404 and 31) |
| Fire systems | 234 | 14 | 11 | 51 |
| Electrician (licensed) | 1,113 | 17 | 60 | 72 |
| HVAC / refrigeration | 474 | 18 | 27 | 54 |
| Field / service technician (other) | 1,297 | 20 | 67 | 80 |
| Electronic security / CCTV | 253 | 20 | 25 | 202 |
| Electronics technician / repair | 98 | 30 | 7 | 144 |
| Data centre | 194 | 39 | 4 | 814 (n 2) |
| PLC / SCADA / automation | 442 | 46 | 14 | 566 (n 2) |
| Embedded / firmware | 36 | 60 | 0 | – |
| Software engineer / developer (general) | 646 | 59 | 27 | 774 |
| Mobile (React Native, Flutter, iOS, Android) | 34 | 79 | 0 | – |
| Front end | 66 | 132 | 0 | – |
| Full stack | 107 | 189 | 4 | 665 (n 1) |
| IT support / help desk | 665 | 162 | 10 | 216 |

- In every kind with data, entry adverts draw several times the applicants of experienced adverts. The gap inside one
  field (BMS: 14 against 218) is larger than the gap between fields (BMS 14 against software 59).
- So the average over all BMS adverts describes the market for people who already have BMS experience. It does not
  describe how hard it is to get the first BMS job. The first job is the hard step: 4 of 132 BMS adverts are entry
  adverts, and the graduate one drew 404 applicants in 14 days.

## Finding 2: what BMS adverts ask for

- 132 adverts from 48 employers. Johnson Controls 15, Honeywell 15, Siemens 7, Schneider 5; much of the rest is
  recruiters. Sydney 31, Melbourne 20 (plus Scoresby 5, Abbotsford 3), Brisbane 12, Perth 8.
- By title: technician / service / commissioning 72; engineer / programmer / integrator 43; project, manager, sales 16.
- Electrical licence mentioned: 51% of technician adverts, 9% of engineer adverts. Programming or software mentioned:
  35% and 44%. Degree: 6% and 42%. Years of experience where stated (about a quarter of adverts): median 3 and 5.
- Pay where stated: median about A$125k (31 adverts). Citizenship or clearance mentioned in 19%; driver's licence 39%.
- Terms: HVAC 80%, commissioning 75%, energy 49%, BACnet 37%, Modbus 34%, programming 34%, Niagara 33%, drawings 25%,
  data centre 22%.
- Re-advertised titles: Honeywell "Senior Field Service Technician - BMS" 5×, Innotech "BMS/HVAC Controls Technician"
  3× (asks 1 year), Airmaster "BMS Service Technician" 3×, Arena 3× and 3×. This suggests seats that stay open; it does
  not prove it.

## Finding 3: the neighbours of BMS

| Kind | Adverts | Employers | Software mentioned | Degree | Electrical licence | Pay median (stated) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| BMS / building automation | 132 | 48 | 37% | 23% | 32% | A$125k |
| PLC / SCADA / automation | 442 | 304 | 54% | 46% | 13% | A$125k |
| Data centre | 194 | 87 | 12% | 34% | 9% | A$110k |
| Fire systems | 234 | 138 | 16% | 7% | 22% | A$109k |
| Electronic security / CCTV | 253 | 149 | 24% | 4% | 9% | A$108k |
| Field / service technician (other) | 1,297 | 765 | 4% | 9% | 18% | A$95k |
| Embedded / firmware | 36 | 27 | 75% | 64% | 0% | A$132k (n 6) |

- BMS and PLC/SCADA are the two hands-on kinds where software is asked for most. Together with data centres they share
  one skill set (controllers, sensors and actuators, field buses, IP networks, drawings, commissioning).
- Embedded and firmware is a very small market by title (36 adverts nationally) with 60 applicants per advert.
- Visa sponsorship offered: 0–3% of adverts in every kind.

## The owner's doubt about applicant counts

- He is right that a total is wrong: adding the counts of all BMS adverts counts applications, and the same people apply
  to many adverts. The tracker's own note (`seek_flutter/docs/skill_market_metric_design.md`) gives the only bound that
  follows from counts: the number of people lies between the largest single count and the sum.
- Overlap cannot be measured from this data. The split by experience can, and it changes the answer more.
- Measures to use together: (1) median applicants per advert at a similar advert age, entry and experienced
  separately; (2) adverts per month in his city; (3) share of adverts whose stated gates he passes (licence,
  citizenship, years); (4) repeated adverts from one employer.

## What "programming" and "electrical licence" mean (added 30 Nov; corrects findings 2 and 3)

Script: `tmp/seek_terms.py <database>`. Share of adverts in each kind that mention a term:

| Term | Embedded (36) | PLC / SCADA (455) | Data centre (203) | BMS (132) |
| --- | ---: | ---: | ---: | ---: |
| Python | 44% | 13% | 0% | 0% |
| C / C++ | 61% | 1% | 0% | 0% |
| SQL | 2% | 9% | 0% | 0% |
| APIs | 8% | 20% | 0% | 0% |
| JavaScript, Java, C#, HTML | 0–2% | 0–7% | 0% | 0% |
| Linux | 55% | 2% | 8% | 0% |
| Microcontroller / RTOS / firmware | 38% / 38% / 52% | 0% | 0–3% | 0% |
| SCADA / HMI | 2% / 0% | 37% / 20% | 4% / 0% | 3% / 0% |
| Siemens / Rockwell / Schneider | 0% | 20% / 16% / 11% | 1% | 24% / 0% / 27% |
| BACnet / Modbus / Niagara | 0% / 5% / 0% | 0% / 5% / 0% | 0% | 37% / 34% / 37% |
| IP networking | 30% | 34% | 37% | 59% |
| Commissioning | 2% | 43% | 32% | 77% |
| HVAC | 0% | 1% | 13% | 79% |
| Degree | 58% | 37% | 26% | 13% |

- **BMS has a lot of programming and almost no typed code.** Programming is named as a duty in 59% of the 44 BMS
  engineer adverts and 43% of the 71 technician adverts (words "programming" or "program"); graphics in 25% and 7%;
  logic, strategy or sequence in 43% and 16%. A coding language (Python, JavaScript, Java, C#, SQL) is named in 0 of
  132. The programming is graphical: the course's own chapter C02 describes Niagara wire sheets as "graphical logic.
  You drag function blocks (math, logic, PID loops, timers) onto a sheet and wire them together." Adverts word it as
  "designing, programming, testing, commissioning", "develop control strategies, software configurations" and "points
  lists, ddc software and graphics". The "software mentioned 37%" figure in finding 3 is mostly this.
- The owner had been told "BMS job is 50% programming" (30 Nov). The adverts support programming as a main duty of
  engineer roles; they list duties, not hours, so the share of the working day is not confirmed. The session's earlier
  wording ("No", "not what gets you hired there") was wrong in emphasis and confused him.
- The other main asks are HVAC knowledge (79%) and commissioning (77%); those are what a software engineer lacks.
- General-purpose code is asked for in PLC/SCADA by a minority (APIs 20%, Python 13%, SQL 9%) and in embedded work by
  most (C/C++ 61%), but embedded is 36 adverts.
- Controls and automation is not microcontroller work: PLC/SCADA adverts mention microcontrollers and firmware in 0%.
  They name finished industrial controllers (Siemens, Rockwell, Schneider), SCADA and HMI screens, and commissioning.
- Electrical licence in the 72 BMS technician adverts: 39 do not mention one, 12 word it as required, 16 as preferred
  or as one of several accepted backgrounds, 5 unclear. In the 60 other BMS adverts, 55 do not mention one. So "51%
  mention it" in finding 2 overstates the barrier; about one technician advert in six clearly requires it. The wording
  check is rough (sentence keywords).
- Entry adverts that take people without BMS experience exist but are few. Oztech's: "hvac, controls or programming
  experience is a bonus, but not essential", with a driver's licence and full working rights.

## Reading (the session's interpretation, 30 Nov; the owner decides)

- BMS is a strong destination and a weak first job. As a destination: fewest applicants per experienced advert, pay
  about A$125k, and most adverts do not need an electrical licence. As a first job: almost no entry adverts, and the
  ones that exist are crowded. His coding is not what BMS adverts ask for; it helps him learn the tools fast and
  with networks and integration.
- Recommended goal: controls and automation engineer, meaning the person who programs and commissions real equipment.
  Buildings first, with industrial automation and data centres as the same skills. It keeps his software years and
  his ECE qualification in play, which "BMS technician from zero" does not, and it has 768 adverts across the three
  kinds against 132.
- Not yet checked: how many BMS and PLC/SCADA adverts accept software experience in place of controls experience.
  That needs a read of the roughly 290 adverts that mention programming.
- Facts that decide it and are not in any document: where he lives and his right to work in Australia; whether a
  trade licence or apprenticeship is acceptable; whether the end goal is a job or his own business.

## Programming jobs and the golden ratio (30 Nov, second version)

The first version of this section was wrong and the owner caught it ("no way this data has to be wrong"). The faults:

- Job counts in this database are not market totals. Adverts came in through about 137 searches of uneven depth: BMS
  through four searches (bms, building management, building automation, building controls), trades through whole
  SEEK categories, software through a few samples. "Jobs in 4 weeks" is a floor. It is near complete only for kinds
  the tracker searched by name. Checked against SEEK's own totals on 30 Nov (section below): the ICT categories are
  within about 10% of SEEK's count of open adverts; electricians are undercounted about threefold.
- "React Native anywhere in the advert" (27 adverts, 196 applicants) counted every advert that mentions it. By title
  there were 5 in 4 weeks (2 in Victoria), which matches his "2-5 jobs in react native a month". Counts: 135 at
  12 days, 122 at 6 days, 57 at 25 days, 79 at 30 days.
- The niches matched on words in the advert (IoT, embedded, "with a coding language") mix seniorities and roles. They
  are too rough to rank, and the recommendation built on them ("software for devices") is withdrawn.

Applicants per advert is the part that holds. Median for adverts 10–25 days old when counted (4 weeks listed
5 Oct–2 Nov 2026 for the job counts), entry-level titles left out, grouped by SEEK's own category unless marked:

| Group | Applicants: median (middle half) | Adverts measured |
| --- | ---: | ---: |
| Building Services Engineering | 12 (7–17) | 29 |
| BMS, by title | 14 (10–31) | 26 |
| Electricians | 16 (8–26) | 162 |
| Air Conditioning & Refrigeration | 18 (10–29) | 81 |
| Technicians (Trades & Services) | 20 (11–39) | 371 |
| Engineering - Network (ICT) | 35 (24–58) | 46 |
| Electrical/Electronic Engineering | 40 (19–65) | 159 |
| Security (ICT) | 46 (23–88) | 108 |
| Networks & Systems Administration (ICT) | 64 (26–121) | 114 |
| Developers/Programmers (ICT) | 80 (34–169); senior 54, others 96 | 155 |
| Engineering - Software (ICT) | 87 (33–162); senior 69, others 119 | 204 |
| Testing & Quality Assurance (ICT) | 156 (97–255) | 44 |
| Help Desk & IT Support (ICT) | 199 (92–329) | 177 |
| Full stack, by title, not senior | 210 | 30 |
| Front end, by title, not senior | 251 | 9 |
| React Native, by title | 57–135 | 4 |

Golden ratio: withdrawn (30 Nov, third check). A table of jobs in 4 weeks ÷ median applicants ranked cyber security
(8) and network/systems administration (6) above BMS (5.6). The owner: "no way cycber secuirty and network and sys
admins have less competition and more opportuinities". He was right. Three faults:

- Mixed seniority. The low cyber and network medians came from senior titles (31–48 applicants). At the same level
  and gate as a BMS advert they draw five to six times as many applicants (table below).
- Job count multiplied in. Dividing by one median assumes the same people apply to every advert in the group. That
  holds for a narrow kind like BMS, not for a category of many specialities (cyber: governance, SOC, penetration
  testing, cloud security, identity), so broad categories always scored high. The tracker's own design note
  (seek_flutter `docs/skill_market_metric_design.md`) warns against a headline golden ratio for this reason.
- No count for 40% of adverts. Adverts that take applications on the employer's own site (apply_type "external")
  never have a count: 0 of 5,648 listed 5 Oct–2 Nov. All medians come from adverts that take applications through
  SEEK.

Comparable slices: adverts listed 5 Oct–2 Nov 2026 (Australia; a floor, see the first fault above), median applicants
at 10–25 days. Level from the title (entry: junior, graduate, trainee...; senior: senior, lead, principal,
manager...; mid: neither). "Gated" = the advert asks for citizenship or a security clearance. Script:
`tmp/seek_levels.py <database>`.

| Group | Mid, not gated: adverts / applicants (n) | Senior, not gated | Entry, any |
| --- | --- | --- | --- |
| BMS, by title | 41 / 17 (18) | 19 / 14 (6) | 3 / 404 (2) |
| Security (ICT category) | 111 / 88 (27) | 156 / 31 (45) | 5 / 402 (1) |
| Networks & Systems Administration (ICT) | 195 / 95 (62) | 95 / 48 (26) | 6 / 226 (2) |
| Developers/Programmers (ICT) | 247 / 110 (90) | 165 / 57 (29) | 14 / 910 and 81 (5) |
| Engineering - Software (ICT) | 211 / 132 (69) | 259 / 91 (88) | 14 / 833 and 226 (6) |

- At the same level and gate, BMS adverts draw 5–8 times fewer applicants than cyber, network or software ones.
- In every group, senior titles draw fewer applicants than mid ones, and entry adverts draw hundreds.
- The comparison that decides his choice is level by level: in software he applies as an experienced developer; in
  BMS, cyber or networks he starts as a newcomer, and BMS has very few entry adverts (finding 1).
- Ratios are not used any more. Applicants per advert, at the level and gate he would apply at, and the number of
  such adverts per month are reported separately.

## SEEK's own totals of open adverts (30 Nov 2026, 15:05–15:12 UTC)

Read from SEEK's search in the tracker's signed-in tab (34 requests, one page each). Open adverts at that moment;
SEEK adverts run up to 30 days, so this is close to "listed in the last month".

| Search | Australia | Melbourne | Tracker, listed 5 Oct–2 Nov (Australia) |
| --- | ---: | ---: | ---: |
| ICT: Security | 414 | 88 | 398 |
| ICT: Networks & Systems Administration | 384 | 83 | 410 |
| ICT: Engineering - Network | 221 | 52 | – |
| ICT: Engineering - Software | 671 | 163 | 602 |
| ICT: Developers/Programmers | 559 | 126 | 552 |
| ICT: Help Desk & IT Support | 550 | 108 | 473 |
| ICT: Web Development & Production | 20 | 7 | 29 |
| Eng: Electrical/Electronic Engineering | 687 | 153 | 583 |
| Trades: Technicians | 1,686 | 250 | 1,081 |
| Trades: Electricians | 1,963 | 246 | 712 |
| BMS in the title | 19 in the newest 100 of 439 "bms" results | 17 (all 84 results read) | 78 |
| React Native in the title | 1 in the newest 100 of 160 | 0 (all 55 results read) | 5 |

- SEEK's keyword search matches loosely, so keyword totals are not job counts: "building management system" returned
  8,865 adverts in Australia, "plc" 2,980, "cyber security" 2,225, "react native" 160 with one React Native title among
  the newest 100. Count titles, as in the last two rows.
- Melbourne right now: 17 open BMS adverts and no React Native adverts.

## What a BMS job is, and whether ECE counts (30 Nov)

From the 132 adverts with BMS words in the title (`tmp/seek_bms_role.py <database> show`): 60 technician, 45 engineer
or programmer, 27 manager, sales or project titles. Shares are of each role's adverts; the term patterns are rough.

| | Technician | Engineer / programmer |
| --- | ---: | ---: |
| Names a degree | 5% | 33% |
| Names a trade certificate (Cert III/IV) or apprenticeship | 26% | 4% |
| Fault-finding | 85% | 64% |
| HVAC | 75% | 82% |
| IP networking | 45% | 48% |
| BACnet MS/TP, Modbus, RS-485 | 33% | 40% |
| Programming as a duty | 33% | 42% |
| Graphics / front ends | 10% | 22% |
| Niagara / Tridium | 25% | 55% |
| A typed language (Python, C#, Java, JavaScript, SQL) | 0% | 0% |
| Driver's licence or company vehicle | 71% | 51% |
| Client sites named | 48% | 44% |
| On-call or after hours | 28% | 24% |
| Heights, roofs, ceilings, plant rooms named | 6% | 13% |
| Office, hybrid or remote named | 18% | 37% |

- Qualification fields named: electrical, mechanical/HVAC, controls/mechatronics/instrumentation, electronics, IT or
  computer science. Examples: Johnson Controls "Degree qualification in Engineering or a related technical
  discipline"; Honeywell names "Electrical, Electronics, Communications"; Innotech accepts a Cert III in "Electronics
  and Communications"; PROFOUND accepts Computer Science.
- Melbourne adverts open to newcomers (read 30 Nov): Oztech "Graduate Engineer, BMS" (listed 19 Oct; degree in
  Electrical, Mechatronics, Mechanical, Computer Systems or related; "HVAC, controls or programming experience is a
  bonus, but not essential"; 404 applicants); PROFOUND "Service Engineer - BMS" (listed 8 Nov, A$130–160k, field
  experience "helpful, but not essential", "willing to learn", Medium band); Oberix via Prospex "BMS Service Engineer"
  (listed 19 Nov, A$80–95k, Medium band). All ask for a driver's licence.

## BMS and its neighbours, and why their counts are low (30 Nov)

Owner's direction the same day: field jobs that need willing people, software dropped (DECISIONS.md). Script:
`tmp/seek_similar.py <database>`. Listed 5 Oct–2 Nov 2026; "mid" = title neither entry nor senior; applicants =
median at 10–25 days, citizenship/clearance adverts left out; "newcomer wording" = training provided, willing to learn,
experience not essential and similar; "licence required" = a sentence that names an electrical or refrigerant licence
with must/required/current and no softening word (rough).

| Kind | Adverts (Victoria) | Mid applicants (n) | Newcomer wording | Licence required | Driving | Degree | Stated pay |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| BMS / building automation | 78 (25) | 14 (18) | 16% | 11% | 51% | 21% | A$128k |
| Solar / battery / EV | 64 (14) | 16 (12) | 31% | 14% | 57% | 28% | A$119k |
| Fire systems | 150 (24) | 17 (55) | 28% | 6% | 70% | 9% | A$109k |
| Electrician | 450 (77) | 18 (83) | 27% | 33% | 61% | 0% | A$109k |
| HVAC / refrigeration trade | 235 (43) | 19 (69) | 19% | 28% | 81% | 8% | A$109k |
| Electronic security / CCTV | 130 (32) | 20 (26) | 26% | 1% | 77% | 5% | A$105k |
| Field / service technician | 789 (135) | 22 (243) | 34% | 5% | 72% | 7% | A$94k |
| Electronics technician / repair | 48 (6) | 32 (18) | 31% | 2% | 22% | 4% | A$80k |
| Instrumentation / E&I | 90 (8) | 40 (17) | 10% | 11% | 32% | 33% | A$151k |
| Electrical engineer (power) | 290 (58) | 48 (49) | 13% | 2% | 21% | 75% | A$133k |
| Telecom / cabling / NBN | 121 (12) | 60 (38) | 28% | 0% | 66% | 7% | A$92k |
| Test / calibration / commissioning | 93 (20) | 62 (23) | 20% | 5% | 31% | 39% | A$101k |
| PLC / SCADA / automation | 234 (58) | 66 (54) | 16% | 2% | 16% | 50% | A$130k |
| Data centre | 101 (45) | 174 (12) | 9% | 2% | 31% | 25% | A$110k |

- Mid-level adverts that take newcomers: field service technician 24 applicants (78 adverts), fire 42 (12), security
  49 (9), BMS 25 (2 only).
- Why counts are low, all these kinds together (mid level): adverts naming a driver's licence or vehicle (a stand-in
  for site work) 22 applicants (389 adverts) against 41 without (259); a required licence 17–18 either way. Site work
  roughly halves the count, a licence lowers it further, and BMS is low (14) although only half its adverts name
  driving, so niche knowledge (HVAC plus vendor platforms) is the other gate. PLC/automation, mostly not site work
  (16% driving), draws 66.

Outside sources, read 30 Nov:
- Energy Safe Victoria: "A licensed electrician must install any electrical equipment that normally operates at a
  voltage greater than extra low voltage (ELV), that is, 50V ac or 120V ripple free dc" (large-scale solar farms
  guidance). BMS controls at 24 V are below that line; 230 V supplies, motors and panels are not.
- ARC: the refrigerant handling licence (RAC01) is "To work on air conditioning and refrigeration equipment and handle
  refrigerant"; BMS work on controls does not handle refrigerant.
- Jobs and Skills Australia, 2026 Occupation Shortage List: Technicians and Trades Workers have the highest share of
  occupations in shortage (48%). Its Dec 2025 shortage report gives about 20 applicants per vacancy for that group,
  close to the SEEK medians above. Per-occupation ratings are only in the downloadable spreadsheet
  (2026_occupation_shortage_list_-_6_digit_anzsco_and_osca.xlsx), not yet read.
- Industry: HVAC&R News (2025) says instrumentation and control "is struggling to attract the next generation";
  Johnson Controls adverts say it is "regularly looking to add new technicians from various backgrounds".

## The fresher problem, and an outlier checked (30 Nov)

- Owner: "freshers too much compettition". Field and technical adverts in Australia, counted at 10–25 days, senior
  titles and citizenship adverts left out: adverts with an entry title (graduate, junior, trainee, apprentice,
  assistant) median 70 applicants (25 adverts, middle half 42–183); adverts without an entry title whose text says
  they take newcomers ("training provided", "willing to learn", "not essential") median 29 (154 adverts, middle half
  14–57); the rest (experienced) median 20 (459 adverts). A fresher does better applying to the second group than to
  graduate adverts.
- Owner doubted that a licensed-electrician BMS advert drew more than the BMS engineer adverts: "no way licenced
  electriovican get more applicants". Spectrol "A-Grade Electrician – BMS & Mech-Elec (EBA)" (95276547) has one reading,
  109 on 5 Nov at day 21. It is the highest of 21 Melbourne electrician adverts counted at 10–25 days; their median is
  10. The two electrician adverts with BMS in the title drew 41 and 109. Why is not known (the count includes anyone who
  applied, licensed or not). The owner's view holds for electrician adverts in general.

## Search keywords and the backup plan (1 Dec)

Owner, 1 Dec: "give me some keywords to search for like BMS, what if we dont hit bms job, I need some escap hatch or
contigency plan". Search SEEK in Melbourne. The keyword search matches loosely, so read each title.

| Plan | Keywords |
| --- | --- |
| A: BMS and building controls | BMS technician, BMS engineer, building management system, building automation, building controls, BMCS, controls technician, HVAC controls, DDC, Niagara, Tridium, BACnet, energy management system, building services technician |
| B: neighbours that train newcomers | fire technician, fire alarm technician, fire detection, fire systems technician, EWIS; security technician, CCTV technician, access control technician, electronic security, intercom; field service technician, service technician, maintenance technician, equipment technician, electronics technician, test and tag |
| C: automation and testing | PLC technician, automation technician, instrument technician, electrical technician, SCADA, commissioning technician, test technician, calibration technician; added 1 Dec from the owner's example advert (95774068, "Control Systems Technician"): control systems technician, controls technician, SCADA technician, E&I technician, electrical and instrumentation, OT technician, industrial automation, Ignition, Citect |
| D: energy | solar technician, battery technician, EV charger technician, metering technician |

Add "trainee", "training provided" or "no experience" to any of them to find the adverts that take newcomers.

Backup plan, in order (the session's reading of the data above; the owner decides):
1. Plan A from day one: BMS service and engineer adverts that say they take newcomers (about 2 a month in Melbourne:
   14 Victorian BMS adverts listed 1–30 Nov, 16% with newcomer wording).
2. Plan B at the same time: fire, electronic security and field service adverts that train newcomers (about six times
   as many, 20–42 applicants). They build the BMS skills (fault-finding on site, panels, 24 V field devices,
   networks), and BMS adverts accept that experience (PROFOUND names fire, security and CCTV; Safetyline names fire and
   smoke systems). Move to BMS after one or two years. Electronic security in Victoria may need a Victoria Police
   private security licence (to check before applying).
3. Plan C if A and B are slow: bench and test work (electronics technician, test and commissioning): less site work,
   32–62 applicants.
4. Plan D, the long route: a traineeship or adult apprenticeship (electrical, or refrigeration and air conditioning).
   Licensed trades have the fewest applicants (Melbourne electrician adverts: median 10) but it takes years.

## BMS without an electrical licence: what people in the trade say (Reddit, read 1 Dec)

The owner, 1 Dec: "Check redsit etc spefici of aussie companies allow bms without locense get me anecdotal evidence".
Read 1 Dec on old.reddit.com through the chess-ai DevTools bridge (one background tab, closed after): 17 threads
from r/AusElectricians and r/BuildingAutomation, chosen by searching "BMS", "controls tech licence", "instrumentation
no licence" and "Australia". Anonymous posts, paraphrased here; none can be checked, scores were small (1–22), and
r/AusElectricians is mostly electricians, so it leans towards the licence. Scripts: `tmp/reddit_search.py`,
`tmp/reddit_read.py`; texts in `tmp/reddit/` (gitignored).

People working in Australian BMS without an electrical licence (first-hand):
- A 23-year-old with 2.5 years in BMS on a Certificate III in Electronics and Communications apprenticeship, not
  electrical (r/AusElectricians, Sep 2026, "2.5 years of experience in BMS Industry change over to electrical"). A
  reply says BMS firms usually put apprentices through Certificate III Instrumentation and Control, that Honeywell is
  the tier-1 firm it knows offering the electronics Certificate III, and that tier-2 firms usually use
  electrotechnology. The same reply claims $100–150k base plus car under tier-1 agreements and growth from data centres.
- A former BMS technician who did it for two years with only an instrumentation Certificate III, then started an
  electrician apprenticeship because there was little else open to him with that certificate alone (r/AusElectricians,
  Jul 2024, "BMS vs Fire panel tech/electrician").
- A second-year BMS/HVAC apprentice who came from two years of residential work says firms will train newcomers, and
  that knowing HVAC parts, sensors, DDC controllers, BACnet and Modbus sets an applicant apart (same thread).
- Someone half a year into BMS in Australia (Niagara, Schneider EBO, Distech, BACnet, Modbus) asking which Engineers
  Australia occupation fits for a migration skills assessment; the one reply says there is none specific, and
  mechanical engineers do building services (r/BuildingAutomation, May 2026).
- A Melbourne BMS technician who came from instrumentation and industrial control with no BMS experience
  (r/BuildingAutomation, Oct 2024, "Can an electrician transition into becoming a BMS technician").

What the same people say about who gets hired:
- Most BMS technicians are electricians or refrigeration mechanics, some with both trades; commercial HVAC and
  function-block programming are the wanted skills; Niagara N4 training videos are suggested (r/AusElectricians,
  Sep 2024, "BMS technician career change", Melbourne). One BMS employee says entry-level jobs are rare: firms take a
  strong apprentice or tradesperson and see how they go. Suggested self-study: an Arduino starter kit and function
  blocks.
- Others: a refrigeration mechanic can learn BMS; "anyone can do BMS" (r/AusElectricians, Dec 2024, "BMS vs
  Industrial"). BMS signals are mostly 0/2–10 V rather than 4–20 mA, and the logic is function blocks (same thread).
- A downvoted comment says automation pay is a race to the bottom because anyone can legally do it; others say PLC
  programming has no formal qualification (r/AusElectricians, Jul 2024).

Against, mostly industrial and PLC work rather than BMS:
- Opening PLC cabinets means exposure to 230 V, so most firms want a licence; a commenter says Queensland rules from
  2025 stop unlicensed people working near open live panels (not checked). Certificate IV or diploma courses alone
  rarely get a controls job; without a licence you compete with engineers and electricians and must sell yourself well,
  though several electronics technicians made the move (r/AusElectricians, Jul 2025, "Best options for starting in
  PLCs/Automation").
- An American instrument technician in Perth found oil and gas adverts all wanting an electrical licence; replies say
  Australia licenses electrical work rather than electricians, that HVAC, communications and security trades hold
  restricted licences for disconnect and reconnect, and that his best bets were electronics, workshop repair and
  calibration jobs (r/AusElectricians, Oct 2023).
- A Queensland firm wanted its commissioning engineers to get restricted licences for disconnect, reconnect and panel
  access (r/AusElectricians, Sep 2024).
- Regional control-systems pay: an immigrant engineer said to be under $100k; a Perth control technician on $100k plus
  car, later $140k as an engineer, who says new graduates and new migrants push entry pay down (r/AusElectricians, May
  2026).

Whirlpool (web search summary, older posts): extra-low-voltage work generally needs no licence; building management is
named among specialist service fields where you need not be an electrician; more service jobs are asking for a
licence. Threads: https://forums.whirlpool.net.au/archive/3pxj78j1, https://forums.whirlpool.net.au/archive/2535373,
https://forums.whirlpool.net.au/archive/36yz72y8.

Reading (session's, 1 Dec): the accounts agree with the advert counts above. Unlicensed people do work in Australian
BMS, mostly as apprentices on instrumentation or electronics certificates, programmers and engineers. The usual
service technician is an electrician or refrigeration mechanic, and people without a licence say their options feel
narrower. For the owner, the engineer, programming, commissioning and integration roles fit better than a pure
service technician role; the 230 V work is not his to do.

## Field service and BMS entry (1 Dec, night)

For the owner's second ask on what to choose (docs/FEATURES.md, "Is BMS the final target", Asked: 2×).

- Reddit could not be read this time: web search refuses reddit.com, a direct read returned 403 "Blocked", and the
  chess-ai bridge used in the morning was not running. The morning's 17 threads (section above) stand.
- The owner's example advert, SEEK 95968050 (Limitless Recruitment, field service technician on automated glass
  machinery, Beckhoff/TwinCAT): asks for an A-grade electrician licence (Certificate III Electrotechnology), pneumatics
  and hydraulics, 30–50% interstate travel; base plus ute, over A$150k; 71 applicants when checked 1 Dec 22:57. Field
  service on industrial machinery is electrician and fitter work; it is not the kind that takes newcomers.
- Newcomer field service adverts found by web search are on plug-in and extra-low-voltage products: Toshiba trainee
  customer service technician, multifunction printers, "servicing experience not essential", driver's licence
  (https://au.jooble.org/jdp/-3383177902103441341); a Konica Minolta-linked office print technician, full training
  provided; nbn trainee customer field technician, 12 months
  (https://work180.com/en-au/for-women/employer/nbn/job/483301/trainee-customer-field-technician-adelaide); Hitachi
  Energy junior field service technician with mentoring by senior HV specialists
  (https://www.themuse.com/jobs/hitachienergy/junior-field-service-technician-b78291).
- How newcomers learn: ride-alongs with senior technicians through the first year, then supervised parts of jobs, then
  whole jobs (https://www.smartservice.com/blog/develop-field-service-technicians,
  https://www.servicefusion.com/blog/how-to-onboard-new-field-technicians); Caterpillar's engine field service trainee
  works under an assigned senior technician (https://dealertechjobs.caterpillar.com/job/379/engine_field_service_trainee_epg).
  Vendor and trade-press sources, not first-hand accounts.
- BMS entry seen in adverts: a Johnson Controls BMS trainee program in Sydney for qualified HVAC technicians, three
  months of maker training (https://apply.johnsoncontrols.com/johnsoncontrols/johnson-controls/job-bms-trainee/518471);
  EC Controls asks for a trade or an engineering degree plus 2 years
  (https://applynow.net.au/jobs/ECG6-bms-service-technicians); job boards show Siemens and Johnson Controls service
  roles asking for an electrical licence.
- Graduate and integrator adverts in the owner's 1 Dec "plc scada" Melbourne search (132 results): Mescada "Control
  System/OT Engineer - New Graduate"; Macquarrie Corporation graduate mechatronics engineer, A$80–90k; Independent
  Automation "BMS Project Engineer" (Platinum Tridium integrator, in-house and third-party training); Johnson Controls
  "Project Engineer - BMS" (on-the-job and cross-training). SEEK's search matches loosely, which is why a PLC or field
  technician search also returns BMS adverts.
- Software developers moving into controls: the usual entry point named is a systems integrator
  (https://industrialmonitordirect.com/blogs/knowledgebase/software-developer-to-industrial-control-engineer-career-transition,
  a low-authority source).

## Live check on SEEK and Reddit (1 Dec, night, about 30 minutes)

The owner, 1 Dec night: "you need to visit seek.com.au reddit and other places and do peorper resaerch first ... don't
rely on our seek racker spend some 20-30 mins in fresh browser". His background: IT work and an older electronics
degree, strong school science, physically fit. He found a graduate
mechatronics advert at about 500 applicants.

Method: SEEK in Claude in Chrome, All Melbourne VIC; applicant counts from the owner's own Chrome extension on each
advert page (read only; nothing applied for or saved). Reddit through the chess-ai bridge, 12 threads saved in
tmp/reddit/ (gitignored). Notes: tmp/seek_live_1dec.md.

Searches (results; how many on page 1 were real matches): field service technician 917 (32 of 32 service titles);
trainee technician 104 (about 12 of 30 technical trainee roles, the rest pest control, mechanics and so on); BMS
technician 115 (about 12 of 30 BMS, the rest HVAC, field service, data centre); fire technician 68 (about 15 of 30);
security technician 279; IT field technician 317.

| Advert (Melbourne) | Newcomers? | Age | Applicants |
| --- | --- | --- | ---: |
| Macquarrie graduate mechatronics engineer (owner's check) | graduate | 23d | ~500 |
| Choice Metering graduate / junior technical systems engineer | yes | 15d | 418 |
| Invotec L1 field services IT technician | some IT experience | 26d | 322 |
| Fire extinguisher technician (private) | yes | 21d | 289 |
| AWS data centre network installation technician | 2 yrs hardware/cabling | 15d | 263 |
| TFS IT technicians (POS, EFTPOS) | IT field experience | 7d | 257 |
| Diebold Nixdorf field service technician (ATMs), structured training | yes | 28d | 212 |
| Restart The Heart AED field service rep, 3 days training | yes | 11d | 156 |
| MEGT printer technician traineeship, 24 months, Cert IV IT | yes | 27d | 79 |
| PROFOUND service engineer – BMS, "experience helpful but not essential" | yes | 22d | 76 |
| Limitless field service technician, glass machinery | A-grade licence | 13d | 71 |
| ASI Solutions field service technician (desktop hardware) | IT hardware experience | 15d | 61 |
| Inject field service technician | CNC regarded | 4d | 56 |
| Scent Australia field service technician, full training | yes | 1d | 53 |
| Shimadzu X-ray field service technician | medical equipment experience | 15d | 48 |
| Willach pharmacy automation field service technician | 3 yrs | 5d | 40 |
| Vicom RF calibration trainee (NATA lab) | recent electronics graduate | 7d | 37 |
| ADT security technician (commercial) | commercial security experience | 21d | 30 |
| United Safety fire technician | electrical trade desired | 8d | 29 |
| Spot On warehouse field service technician | 2 yrs, forklifts | 25d | 29 |
| Workforce Extensions pump field service technicians | trade or substantial hands-on | 25d | 22 |
| Fire service technician (Narre Warren) | Cert III fire protection, 2 yrs | 19d | 21 |
| Cortrols BMS service and small projects technician | Victorian restricted electrical licence | 6d | 10 |
| Arena BMS controls technician, A$120–130k | 5 yrs, restricted licence minimum | 20d | 7 |

Reading: the owner's view holds. An advert open to newcomers draws 50–500 applicants in every field, graduate and IT
ones the most. An advert behind a ticket (licence, Certificate III, 1–5 years) draws 7–70. The few newcomer adverts
under 80 were a printer traineeship, a BMS service engineer, a scent-equipment technician on its first day and an RF
calibration trainee.

Reddit, read 1 Dec night (anonymous posts, paraphrased):
- Electrical apprenticeships are very hard to get, worse for mature age; the market is "flooded with applications",
  and "who you know" matters (r/AusElectricians, Apr–Nov 2026: "I am 39 and want to be an electrical apprentice", "How
  hard is it really to get an apprenticeship after 21", "Women mature age apprenticeship Victoria - no offers").
- Advice given there: do a Certificate II pre-apprenticeship and the White Card; use group training organisations
  (AGA, NECA, Ai Group, MEGT); phone or walk in after applying, small firms often don't advertise; one says to leave
  the university degree off the CV; take solar or any electrical start, then move after a year; large companies
  (Western Power named) take older apprentices; consider refrigeration (fridgie), lineworker or cable jointer.
- An employer: a mature apprentice with trade experience is worth the extra ~$10 an hour; one just turned 21 with no
  trade experience is hard to place.
- Someone who did a refrigeration apprenticeship at about 30: good work on the BMS and controls side, good job
  security ("Changing Fields", Oct 2026).
- An Australian EE student asking about field service without a licence was told: a Certificate III in electronics
  and communications, or a graduate job then a sideways move; Siemens healthcare hires often; a construction recruiter
  says raw graduates get site engineer roles (r/AskAnAustralian, Jun 2026).
- OEM field service (UPS, Siemens): pay above standard, OEM training valued everywhere, much travel
  ("How is it working for an OEM?", Jun 2026). Industrial service is easier on the body than construction.
- New field service engineers often come from the users of the equipment (for example lab staff), and connections
  help (r/FieldService, May 2026; mostly US).

Official sources checked the same night for the owner's Gemini answer:
- Adult apprentice (21 or over) in electrical contracting, from 1 July 2026: A$25.87 an hour in the first year, per a
  third-party award guide (https://www.rosterelf.com/guides/award-rates/electrical); the award is MA000025
  (https://awards.fairwork.gov.au/MA000025.html). Not confirmed from Fair Work's own pay guide.
- Extra-low voltage in Victoria is 50 V AC or 120 V ripple-free DC; ESV requires a licensed electrician above it
  (https://www.energysafe.vic.gov.au/industry-guidance/electrical/installations-and-infrastructure/large-scale-solar-farms).
- The restricted electrical worker's licence covers disconnect and reconnect only; ESV names a Certificate III, VBA
  registration or a refrigerant handling licence as the basis, plus an RTO course and an assessment
  (https://www.energysafe.vic.gov.au/licensing-coes/electrical-licences/restricted-electrical-workers-licence).
- Apprenticeship incentives: citizenship or residency status is a primary eligibility requirement (DEWR Australian
  Apprenticeships Incentive System FAQs, April 2026, on dewr.gov.au).

## Apprenticeship adverts on SEEK (1 Dec, night)

For the owner's ask (docs/FEATURES.md, "Find apprenticeship adverts that pay at least minimum wage"). His work
rights allow an apprenticeship and he accepts an adult one (DECISIONS.md, "Career direction").

SEEK "adult apprentice", All Melbourne VIC: 104 results; on page 1 (32) about 13 electrical, 5 air-conditioning or
refrigeration, the rest carpentry, cabinet making, plumbing and others. Applicant counts from the owner's extension:

| Advert | Year taken | Age | Applicants | Pay shown |
| --- | --- | --- | ---: | --- |
| Positive Control Electrics, first-year electrical apprentice | 1st | 8d | 698 | |
| Evolution Electrical, security technician + electrical apprenticeship (needs a Victorian security licence) | 1st | 21d | 704 | from $28/h |
| P&R A/C Services, 1st-year air-conditioning apprentice (Hallam) | 1st | 12d | 256 | |
| Protector Air, 1st or 2nd year air-conditioning and refrigeration ("pre-apprenticeship highly recommended") | 1st–2nd | 19d | 179 | |
| United Refrigeration, apprentice refrigeration mechanic | 1st | 6d | 108 | |
| Lord Energy, electrical apprentice, solar and batteries | 1st–3rd | 3d | 94 | $25–35/h (card) |
| Celik Group, air-conditioning/refrigeration apprentice (needs 1+ year domestic installs) | | 1d | 31 | $24–30/h (card) |
| Otis, electrical apprentices, January 2027 intake (must already be in 1st–3rd year) | 2nd+ | 25d | not shown | |

Reading: first-year air-conditioning and refrigeration adverts drew 108–256 applicants, first-year electrical ones about
700: refrigeration is roughly three to six times less crowded, and it leads to BMS.

Pay rules checked the same night: national minimum wage A$26.44 an hour from 1 July 2026
(https://www.fairwork.gov.au/about-us/workplace-laws/annual-wage-review/annual-wage-review-2026). Adult apprentice
first year in electrical contracting A$25.87 (third-party guide, https://www.rosterelf.com/guides/award-rates/electrical),
a little under it; apprentices are paid award apprentice rates, so "minimum wage" is not guaranteed unless the advert
or agreement pays more. GTO job boards also list first-year air-conditioning and refrigeration apprenticeships (MEGT
40914 and 41668, https://www.megt.com.au/job-board/40914-first-year-air-conditioning-and-refrigeration-apprentice). The
Air conditioning and Refrigeration Industry Board says refrigeration apprentices can get government support payments
(https://www.arctick.org/media/42396/arc-media-release-20260202-financial-support-for-rac-apprentices-and-employers.pdf;
amounts not checked).

First-year electrical adverts, checked the same night (SEEK "apprentice electrician", All Melbourne VIC: 361 results;
24 of 32 on page 1 were apprentice titles, many for 2nd–4th years only):

| Advert | Age | Applicants | Notes |
| --- | --- | ---: | --- |
| Lord Energy, 1st–3rd year, residential solar and batteries, $25–35/h | 3d | 94 | same pace as the others; it is new |
| Eventpower Solutions, 1st year, temporary power for events | 4d | 363 | wants Cert II pre-apprenticeship, forklift licence |
| Pro FX, 1st–3rd year, solar and batteries | 18d | 776 | pre-apprenticeship preferred |
| Electrico Group, 1st–2nd year, commercial | 27d | 1,563 | pre-apprenticeship not required |

People do get in: NCVER counted 2,675 electrician apprentice commencements in Australia in the December quarter 2025
alone, up 18.2% (https://ncver.edu.au/news-and-events/media-releases/trade-commencements-rise-in-the-december-quarter,-as-non-trade-declines-continue).
SEEK counts applications, not people, and many apprenticeships are filled through group training organisations,
pre-apprenticeship courses and direct calls without an advert.

How an apprenticeship starts in Victoria (VRQA and Apprenticeships Victoria): find an employer or a group training
organisation; the employer contacts an Apprentice Connect Australia Provider (free), who arranges the training contract
naming the qualification and the training provider; the VRQA registers it; the training provider then contacts the
apprentice. No TAFE approval is needed first. A pre-apprenticeship is unpaid and can shorten the apprenticeship by 3–12
months (https://www2.vrqa.vic.gov.au/start-apprenticeship-or-traineeship,
https://www.apprenticeships.vic.gov.au/how-get-started).

### Which trade is easiest to enter (1 Dec, night, second pass)

Owner: "find the trade which gives me best cahnces to get apprenticepship. resaerch online if adults are gotten into
electrical aprenticeships easily what does reddit etc say", and "doesnt it mean bms can give apprenticship too?"

First-year adverts in Melbourne, applicants from the owner's extension (a small sample; counts grow with age):

| Trade | Adverts (age, applicants) |
| --- | --- |
| Mechanical fitter / maintenance | MEGT 1st-year mechanical fitter (11d, 87); Nu-Pure apprentice maintenance technician (18d, 96); Nestlé 1st-year mechanical (26d, not shown) |
| Refrigeration and air conditioning | United Refrigeration (6d, 108); Protector Air (19d, 179); P&R A/C (12d, 256) |
| HVAC and electrical at a large firm | AE Smith, 2 HVAC + 1 electrical 1st-year places (4d, 384) |
| Electrical | Lord Energy (3d, 94); Eventpower (4d, 363); Positive Control (8d, 698); Pro FX (18d, 776); Electrico (27d, 1,563) |
| BMS or instrumentation | SEEK "BMS apprentice": no adverts; "instrumentation apprentice": no instrumentation apprenticeships, only the electrical and fitter adverts above |

Reddit (24 threads read that night through the chess-ai bridge, texts in tmp/reddit/):
- An engineer with a master's in electrical and electronics asked about a mature-age electrical apprenticeship: "Electrical
  is the most competitive apprenticeship there is right now ... Your degree means nothing ... If you're not set on
  electrical, choose something else" (r/auscorp, Apr 2026). Another: "Sparky market is over saturated", become a
  fitter (r/ausjobs, Oct 2026).
- Mature-age people who got electrical apprenticeships: one after 60 applications, 5 interviews and 2 trials (fire
  industry); one after 12 months, rejected by a tier-1 firm for lacking the pre-apprenticeship, hired halfway through
  it (r/AusElectricians mega thread). "Every 1st Year Apprentice position getting over 100 applicants" on SEEK.
- What worked for them: the Certificate II pre-apprenticeship; tickets (White Card, EWP under 11 m, working at heights,
  first aid); a photo portfolio; walk-ins and phone calls; Facebook pages of small firms; group training organisations
  (gforce, NECA, AGA, MEGT); the ETU's list of contractors on big projects; big firms recruit in a few intakes a year.
- Other trades named: fire sprinkler fitter ("highest paid trade ... including apprentices", one mature first-year on
  $36/h); commercial refrigeration ("underrated", avoid residential); councils hire apprentices on criteria, not age;
  plumbing first-year about $25–26/h unless on an enterprise agreement.
- BMS apprenticeships: BMS firms do train apprentices (Certificate III Instrumentation and Control, electronics, or
  electrotechnology; section "BMS without an electrical licence" above) but none were advertised on SEEK that night.

Routes that are not a single employer's choice: group training organisations employ the apprentice and place them with
host firms; Victoria's Big Build apprenticeships take registrations of interest
(https://www.vic.gov.au/apprenticeships; capped places, older pages). Nursing is different: the Diploma of Nursing
(enrolled nurse, 18 months to 2 years) or a Bachelor of Nursing is enrolled in directly, unpaid; the diploma is on
Victoria's Free TAFE list, open to permanent residents living in Victoria
(https://www.vu.edu.au/courses/HLT54121, https://www.vic.gov.au/sites/default/files/2026-04/Free_TAFE_v5.pdf).

## Pathway research (2 Dec 2026, for the Pathway book)

Sources read on 2 Dec; the Pathway book (C27–C35) is built from these.

- Trade content, from training.gov.au: UEE32225 Certificate III in Air Conditioning and Refrigeration (current;
  UEE32220 has the same core) is 1,210 weighting points, 1,070 of them core. Core electrical units: UEECD0042 ELV
  circuits 40, UEERA0031 control-system faults 60, UEERA0044 single-phase motors and controls 40, UEERA0045
  three-phase motors 30, UEERA0092 LV RAC circuits 40, UEERL0001/0002 cords and plugs 20+20, UEERL0004 disconnect
  and reconnect 60, UEERL0005 LV equipment faults 20: 330 points, 27% of the qualification. UEEIC0013 (PLC programs,
  60) is an elective. The qualification states it meets the requirement for restricted electrical work in most states.
- UEE31225 Certificate III in Instrumentation and Control (current, 30 Jul 2025): 1,060 points, 920 core: DC and ELV
  circuits, PLC programs, PID loops, HMI set-up, pressure/flow/level/temperature measurement, UEERL0004. "No
  licensing ... requirements apply". Johnson Controls hosts I&C apprentices (UEE31220) for BMS work (SEEK listing in
  SA; Reddit 2024: a JCI I&C apprenticeship offer, "they mostly work with air condition").
- Victoria: refrigerated air-conditioning work is a plumbing class registered and licensed by the Building and Plumbing
  Commission (bpc.vic.gov.au; apprentice form PRS-APP-007), alongside the national ARC refrigerant handling licence.
  Electrical work on RAC equipment needs Energy Safe Victoria's Restricted Electrical Worker licence: class 2
  disconnect/reconnect, class 1 adds fault finding; RAC Cert III/IV holders are among the eligible trades
  (energysafe.vic.gov.au).
- Pre-apprenticeship: 22682VIC Certificate II in Electrotechnology (Pre-vocational), RMIT, a Free TAFE priority course,
  introduces electrical and RAC work; Victoria University runs 22499VIC/22682VIC with credit into RAC and electrical.
- Pay: JSA (ANZSCO, Feb 2026 LFS): AC&R mechanics 29,700 employed, median $2,100 a week, median age 31; electricians
  197,300, $2,191, 33. MA000025 (covers a refrigeration/air-conditioning stream): adult apprentice first year 80% of
  electrical worker grade 5, $25.87/h from 1 Jul 2026 (pay-calculator-australia.com; official pay guide not read).
  SEEK, All Melbourne, 2 Dec: refrigeration mechanic 193 adverts, 20 with pay: mostly $50–65/h, $90–120k + vehicle;
  A-grade electrician 301 adverts: mostly $50–65/h, $95–150k; BMS technician 115 adverts: $120–130k + vehicle,
  service engineer $130–160k, one BMS service engineer $80–95k.
- Incentives (DEWR, July 2026): Priority Hiring Incentive to employers up to $2,500 in year one ($1,000 + $1,500);
  KAP employer incentive $2,000 + $3,000; from 1 Jan 2027 employers with 200+ staff lose the Priority Hiring Incentive
  (GTOs excepted). UEE32225 and UEE30820 are on the priority list (GOTAFE). Honeywell's Pacific apprenticeships need
  citizenship or permanent residency.
- Victorian recognised GTOs (VRQA list, updated 23 Oct 2026) include AI Group, G-Force Employment Solutions, MEGT,
  NECA, Programmed Skilled Workforce, Skillinvest, ECB Group Training, Apprenticeship Careers Australia, ATEL, ATEP,
  The Apprenticeship Factory, Victorian Group Training.
- Reddit, 2 Dec (26 more threads, tmp/reddit/): RAC is short of tradespeople ("employers are fighting over us with
  sign on bonuses"); a 41-year-old was "the best apprentice i ever had"; fridgie licence covers fault finding and
  like-for-like replacement on refrigeration equipment, not installation wiring; sparky to fridgie gets more credit
  than fridgie to sparky (NSW); commercial HVAC to BMS is a common move ("very hard to hire experienced people",
  "$50/hr matched pay", "put yourself through Niagara training"); IT background earns no credit in an electrical
  apprenticeship ("There are no shortcuts"; "you will likely know less than an 18 year old kid who had done a
  pre-ap"); commercial security (access control, CCTV) uses IT skills without a full apprenticeship; the body and the
  four years at about $25/h are the main warnings for people in their 40s.
- Added 2 Dec (later): Key Apprenticeship Program apprentice payment, up to $10,000 full time ($5,000 part time) at
  6/12/24/36 months and completion, for New Energy or Housing Construction occupations on the priority list, starts
  from 1 Jan 2026 (DEWR KAP factsheet); the ARC's release of 2 Feb 2026 says RAC apprenticeships are included (employer
  $5,000 too). Electrical: not confirmed; check the priority list explorer. Niagara 4 TCP: five days, run in Australia
  by Honeywell's training services; US providers list US$3,000-3,400. Ai Group: many Victorian employers prefer I&C
  apprentices who also do the electrician's certificate (dual trade). ARC trainee licence: apply online with the
  supervisor's licence number, a supervisor declaration and proof of enrolment (arctick.org).
- Checked 2 Dec (night): Big Build Apprenticeships' pages no longer load. www.vic.gov.au/apprenticeships returns 404
  and apprenticeships.vic.gov.au/big-build-apprenticeships redirects to the general getting-started page, which now
  points to the Apprenticeship Employment Network (AEN, Victoria's not-for-profit GTOs, 6,000+ apprentices and
  trainees; https://aen.org.au/find-an-apprenticeship-employer/). The Pathway book says so instead of "register
  interest". pay-calculator-australia.com's apprentice page is 404; the $25.87 source is RosterElf's award guide.
- Aptitude tests: the Electrical Apprentice Readiness Assessment (Exemplar Systems; literacy ACSF level 3, numeracy in
  15 subtopics; used by NECA's GTO in SA/NT); Tasmania's practice quiz (about 1 h 45 min, Year 10, calculator); a
  Victorian prep course lists literacy, numeracy, electrical and mechanical reasoning (Powerlogic).
- Tax for C35's estimate (ATO, 2026-27): nil to $18,200; 15% to $45,000; $4,020 + 30% to $135,000; then 37% and 45%;
  LITO $700 to $37,500, less 5c/$ to $45,000, then $325 less 1.5c/$ to $66,667; Medicare levy 2%. 38 h at $25.87 is
  about $855 a week take-home. VRQA: after probation both parties must agree to cancel a training contract; the VRQA
  can make a binding decision, asked within 30 days of employment ending.
- Open on 2 Dec 2026 (night), read in the browser:
  - SEC Apprenticeship Academy: the SEC's workforce page says the pilot, run by NECA Education & Careers, "has opened
    an expression of interest to recruit up to 40 prospective electrical apprentices in early 2027"; the register-
    interest form (name, email, "interested in becoming an SEC apprentice") is at
    https://secapprenticeshipacademy.necaeducation.com.au/ (Electrical Connection, 23 Oct 2026: academy launches in
    the first quarter of 2027; 2,000 apprentices over four years planned). The owner fills the form himself.
  - NECA Education & Careers (GTO, Carlton North; 1500 electrical apprentices in Victoria per NECA) job board
    https://necaeducation.jobreadygateway.com.au/vacancies: "1st Year Electrical Apprenticeship - Expression of
    Interest" (no. 1361, Carlton North, closes 31 Dec 2026): pre-apprenticeship ideally, driver's licence and
    reliable transport, travel all over Melbourne; commercial and domestic work including air conditioning, fire and
    smoke alarms and control boards. Tasmanian EOIs mention pre-employment aptitude assessments, medicals and drug and
    alcohol screening. Phone (03) 9381 1922.
  - MEGT places apprentices at Honeywell (Cert III Electronics and Communications, Electrician, Instrumentation and
    Control), but the TAFEs it names are NSW, QLD, ACT, Tas and Perth, not Victoria.
  - Johnson Controls hosts I&C apprentices (2nd-4th year, UEE31220) in Melrose Park SA through a GTO; JCI's BMS trainee
    adverts are for qualified HVAC technicians. A.G. Coombs (Melbourne) runs its own apprenticeship program (about 50
    internal placements; RAC, mechanical plumbing, drafting; a Moorabbin RAC apprentice advert closed 31 Jul 2026).
    Grosvenor runs yearly HVAC apprentice cohorts (2026 adverts in Darwin and Tamworth; a Melbourne employee went from
    HVAC apprentice to BMS technician). AE Smith (Amplius Group) advertised HVAC and electrical apprentices in Sydney
    and North Queensland, not Melbourne. Ai Group: Victorian employers recruit dual electrical apprentices (with an
    electrical engineering degree, six years); AGA advertised a five-year dual electrical and instrumentation
    apprenticeship at the Wonthaggi desalination plant (Watersure).
- Pay checked against official sources, 2 Dec (night): the Fair Work Ombudsman's MA000025 pay guide (published
  7 Aug 2026, the .docx in the project root) and the award (clause B.4.1): adult apprentice who started after
  1 Jan 2014, 1st year $25.87/h ($982.95/week), 2nd-4th year $28.90/h ($1,098.29/week); overtime Mon-Sat first two
  hours $38.81, after that $51.74. Award coverage for refrigeration mechanics depends on the employer (FWO K600597):
  electrical contractors MA000025; air-conditioning plumbing contractors the Plumbing and Fire Sprinklers Award
  MA000036 (adult apprentice, plumbing and mechanical services, clause E.3.1: $27.53/h in years 1-3, $28.93 in year 4,
  allowances included); otherwise the Manufacturing award or, on a construction site, the Building and Construction
  award. C27, C30 and C35 now cite the awards instead of RosterElf.
- NECA Education & Careers, read 2 Dec (night): "Electro-start" pre-apprenticeship, UEE22025 Certificate II in
  Electrotechnology (Career Start), 11 weeks full time (4 days a week), Carlton North, subsidised by the industry,
  includes CPCWHS1001 (the White Card unit); graduates may apply for a NECA apprenticeship; entry by a mandatory
  four-hour pre-training review (ACSF literacy and numeracy plus a maths aptitude test), BYO laptop; no upcoming
  intakes listed on 2 Dec (https://necaeducation.com.au/course/uee22025/). 22682VIC is still current (to 31 Dec 2029).
  NECA's pre-selection assessment sample topics: squares and roots, fractions, order of operations, percentages,
  ratios, transposition, Pythagoras, trigonometry (https://necaeducation.com.au/neca-pre-selection-resources/). C27
  and C34 updated. Still open: whether Electrician (General) is a New Energy occupation for the KAP payment; the
  answer is in DEWR's priority list, which is published only as a PDF/DOCX download (not fetched without the owner's
  yes).
- Reddit, 2 Dec (night), 8 NECA threads saved in tmp/reddit/: a mature-age applicant (May 2026) was told by Frontline,
  NECA and gforce they were "only looking at Junior Apprentices because its cheaper for the Client"; NECA's emailed
  reply (Sep 2026): "We take mature age students for our courses", 2027 pre-apprenticeship classes not yet set; NECA's
  pre-app about $700 vs free at RMIT (Mar 2026); pre-selection assessment $70; NECA pre-training review maths test
  (2024 account): about 40 written questions in about 30 min, scientific calculator, no phone, pass 40%, no trig, areas
  or electrical formulas; "apply for jobs in November December with an end date on your resume"; GTO apprentices must
  ask to be moved if a host gives no variety. Used in C27, C34, C35 and C36.
- Data centres, 2 Dec (night), for C37. Operators' own adverts: CDC Critical Environment Technician, Brooklyn and
  Laverton (posted 25 Nov, AUD 115-145k, business hours, trade or technical background "highly desirable", BMS/EMS/SCADA
  exposure desirable, CDC Academy training; Australian citizenship + NV1 essential). NEXTDC 24/7 Data Centre Technician,
  West Footscray M3 (22 Nov; trades or technical, full on-the-job training, 12 h day/night roster, "not focused on IT";
  citizenship required). CBRE Data Center Solutions: year 2-3 electrical apprentices, Melbourne (22 Oct; Cert III
  Electrotechnology in progress, 2D/2N/4 off; citizen, NV1 vetting or background check) and an ongoing EOI for year 1-4
  refrigeration/AC and electrical apprentices (school leavers up; citizen, NV1, driver's licence, transcript). Equinix
  Critical Facilities Engineer, Port Melbourne (HVAC) and Derrimut (electrical): trade or degree + critical-facility
  experience; no citizenship line in the advert. VU Datacentre Academy (Microsoft + DJSIR, free, 50 places): Critical
  Environment Technician THACR and Datacentre Essentials THACS, Footscray Nicholson Tue-Thu, start 15 Feb 2027, close
  17 Jan 2027, citizenship required, certificate of participation only. NECA (11 Aug 2026): AEMO counts 162 operating
  data centres; NECA wants a national framework so projects create new first-year apprenticeships. Reddit (7 threads in
  tmp/reddit/): NEXTDC Melbourne about $140k on 2D/2N/4 off; construction pay high with overtime but repetitive (tray
  and cable); a first-year GTO apprentice on a data-centre build hauled cable for 8 months (Nov 2026, 109 comments).
  SEEK sweep: data-centre adverts median stated pay A$110k; entry adverts median 814 applicants (n 2).
- KAP and electrical, 2 Dec (night): the priority list itself is PDF/DOCX only (download needs the owner's yes), but the
  Minister for Skills' joint media release of 19 July 2026 (HTML, ministers.dewr.gov.au) names a 32-year-old electrical
  apprentice who started with Ausgrid in January 2026 as receiving the $10,000 KAP incentive; 26,826 New Energy
  apprentices since 2023. So electrical apprenticeships can qualify; the exact qualification still needs the list.
  Added to C27 and C35.
- SEEK first-year HVAC adverts, 2 Dec 2026 (SEEK loaded in Claude in Chrome this time, no challenge): seven Melbourne
  adverts open to first-years, 52-386 applicants; Victorian Projects (Carrum Downs, commercial mechanical services,
  high-rise service) welcomes career changers, needs licence, white card and full working rights only; AE Smith wants
  two first-year HVAC and one first-year electrical apprentice; Protector Air Care asks for "a young candidate". A
  first-year electrical advert on the same search had 698. Added to C36 #seek-now.
- Reddit, 2 Dec: a UK-born adult's Feb 2025 post on landing a union-agreement apprenticeship (binder with tickets, work
  photos, tailored cover letter, NECA 100% pre-selection result; cover letter to every contractor on the ETU list).
  Added to C32, C33, C34.
- BMS/controls/instrumentation apprenticeships on SEEK Melbourne, 2 Dec 2026: none. Nearest: Hitec Security electronic
  security apprentice (Bayswater, "interest in electronics, networking", 106 applicants); Otis lift electrical apprentice
  Jan 2027 intake (closed 27 Nov; pre-apprenticeship holders accepted; full working rights); Evolution Electrical takes
  licensed security installers as electrical apprentices ($28-35/h, Hillside, 704 applicants). Reddit: security
  qualification gave RPL for much of electrotechnology; senior security techs ~$60+/h; VIC installer licence needs two
  referees of 12 months. A 15-year IT worker's AI-polished pitch was torn apart (Mar 2026): generic strengths and the
  employer incentive are not selling points. Added to C23, C31, C32.
- SEEK 2 Dec, continued: Ai Group GTO advertises Schneider Electric apprenticeships (Knoxfield, Notting Hill) for 2nd-4th
  year electrical apprentices: UPS, switchgear, power quality, EcoStruxure; Year 12, Cert II, citizen or PR; 138 and 198
  applicants. First-year electrical counts: 698, 556, 386, 94 (3 days old). Added to C31 and C36.
- Pre-apprenticeship 2027 intakes (read 2 Dec on the providers' pages): RMIT 22682VIC, Free TAFE, 16 weeks full time;
  City starts 1 Feb 2027 (apply by 20 Jan), Bundoora 8 Feb (apply by 27 Jan), more intakes Apr-Sep. VU: Werribee
  15 Mar (apply by 19 Feb), Sunshine 12 Apr (apply by 29 Mar). Added to C36 #open-now.
- Reddit (2023, 2025): code-heavy projects (Arduino, Python, KNX) read as "might quit and get into IT"; an EE graduate with
  Arduino projects was ignored and told to drop the degree. Added to C33 as a caution. No HVAC trades-assistant adverts
  on SEEK Melbourne on 2 Dec.
- Free TAFE eligibility (vic.gov.au/free-tafe-eligibility, read 2 Dec): citizens, PRs, NZ citizens; first Free TAFE course
  "no matter what qualifications you already have"; usually only one Free TAFE course; priority pathways exclude
  pre-apprenticeships; Skills First limit of two subsidised qualifications started per calendar year. Added to C27, C36.
- Apprentice support loan (DEWR page, read 2 Dec): up to $27,048 total (2026-27), monthly in arrears, priority-list
  qualifications only; repay above $69,528; indexation capped at lower of WPI/CPI; 20% off on completion. r/tradies
  (Apr 2026): "NOT free". r/tradies (Nov 2025): a six-person refrigeration firm hires only mature-age apprentices;
  domestic contractors avoid the adult rate. Added to C30, C32, C35.
