# UEE42220 Certificate IV in Instrumentation and Control: units against our chapters (1 Dec 2026)

For the owner's TAFE ask (docs/FEATURES.md, "Australian TAFE courses", Asked: 2×): shape the course on official
Australian units so the work he can show matches what local learners are taught.

**Source.** The unit list was read on 1 Dec 2026 from the TAFE NSW course page
(https://www.tafensw.edu.au/course-areas/electrotechnology/courses/certificate-iv-in-instrumentation-and-control--UEE42220-01):
27 core units and 32 specialty units that TAFE NSW packages. A web search of the same day quoted the national rule as
1280 weighting points, 1080 core and 200 specialty (TAFE NSW listing); the training.gov.au release 3 document
(https://training.gov.au/assets/UEE/UEE42220_R3.pdf) was not opened. Check the current release before quoting a code to a
reader. No prerequisite course is needed (docs/australian-tafe-research.md).

**What "covered" means here.** Our chapters teach the skill and give a home or simulator exercise. They do not assess
competency: a unit is only awarded by a registered training organisation after supervised practical assessment.
Licensed work (anything on 230 V installation wiring) stays licensed work; C11 explains the licences.

Status: **covered** (a chapter teaches it with an exercise), **partial** (theory or a related exercise, a gap remains),
**gap** (nothing yet), **not for this course** (needs a licence, a site or an employer's systems).

## Core units (27)

| Code | Unit (as TAFE NSW lists it) | Our chapters | Status |
| --- | --- | --- | --- |
| UEEIC0023 | Install instrumentation and control cabling and tubing | P22 drawing and cable label, P104 M12 re-termination, P20 Cat6; impulse lines in P78/P115; **P231 tubing board (1 Dec)** | covered (1 Dec): P231 tubing and compression fittings, not built by us |
| UEECD0010 | Compile and produce an energy sector detailed report | P40 fault handover, P196 check sheet, C16 records | partial |
| UEECD0016 | Document and apply measures to control WHS risks associated with electrotechnology work | P01 bench safety, C13 first day on site | partial |
| UEECD0045 | Solve problems in multiple path extra-low voltage (ELV) a.c. circuits | T07 AC, T08 transformers, P06 AC on the bench | covered |
| UEECD0051 | Use drawings, diagrams, schedules, standards, codes and specifications | P22, C10 (P&ID), P196 loop diagram | covered |
| UEECD0007 | Apply work health and safety regulations, codes and practices in the workplace | P01, C13, C11 | covered (theory) |
| UEECD0043 | Solve problems in direct current circuits | Foundation P02–P04, T01–T04 | covered |
| UEECD0027 | Participate in development and follow a personal competency development plan | C12 12-week plan, C25 | covered |
| UEECD0024 | Implement and monitor energy sector WHS policies and procedures | C13 | not for this course (workplace supervision) |
| UEEIC0020 | Fault find and repair analogue circuits and components in electronic control systems | P108, P186, T14, P21, P201 | covered |
| UEECD0019 | Fabricate, assemble and dismantle utilities industry components | P23 DIN-rail panel | partial |
| UEEIC0022 | Install instrumentation and control apparatus and associated equipment | P54 mount a sensor, P23, **P237 (1 Dec)** DP transmitter location, impulse-line slopes, condensate legs, manifold bolting and operation | partly covered (1 Dec): P237 simulated; no transmitter installed |
| UEEIC0021 | Find and rectify faults in process final control elements | P78 valve stroke, P56 pneumatic actuator, T42, **P227 stiction**, **P236 (1 Dec)** positioner set-up, stroke and step tests | covered (1 Dec): positioner set-up simulated (positioner_check.py); no real valve set up |
| UEEIC0030 | Set up and adjust advanced PID process control loops | T31 (cascade and feedforward section); P227; P229 cascade and feedforward on a simulator; **P234 (1 Dec)** ratio and split-range on ratio_split.py | covered (1 Dec): all on simulators, no plant |
| UEEIC0029 | Set up and adjust PID control loops | T31, **P227 (1 Dec)** | covered |
| UEERL0004 | Disconnect - reconnect electrical equipment connected to low voltage (LV) installation wiring | C11 | not for this course (licence: restricted electrical licence) |
| UEERE0015 | Implement and monitor energy sector environmental and sustainable policies and procedures | none | not for this course |
| UEECD0020 | Fix and secure electrotechnology equipment | P23, P54 | partial |
| UEEIC0018 | Diagnose and rectify faults in digital controls systems | P110, T15, T55, P21 | covered |
| UEEIC0013 | Develop, enter and verify discrete control programs for programmable controllers | P39 start-stop sequence, C10 ladder | covered |
| UEEIC0048 | Verify compliance and functionality of instrumentation and control installations | P196 loop check, P124 commissioning | covered |
| UEEIC0047 | Use instrumentation drawings, specifications, standards and equipment manuals | C10, P196, P22; **P233 (1 Dec)** P&ID, instrument index and datasheets cross-check | covered (1 Dec): desk exercise on an invented document set |
| UEEIC0043 | Solve problems in temperature measurement components and systems | T18 (thermocouple, RTD), P68 probe, P193; **P232 (1 Dec)** thermocouple against a Pt100, CJC by hand, four faults | covered (1 Dec): bench exercise written; checker run, probes not tested by us |
| UEEIC0041 | Solve problems in pressure measurement components and systems | P37 4–20 mA pressure input, P77, T52 | covered |
| UEEIC0039 | Solve problems in flow measurement components and systems | C10 mentions; P70 low-flow alarm; T76 how each flowmeter works and fails; P228 DP flow square-root checks | partly covered (1 Dec): calculated, no meter on a bench |
| UEEIC0038 | Solve problems in density/level measurement components and systems | C10 mentions; P227 uses a level loop; T76 level and density instruments; P228 wet-leg LRV/URV, faults and a five-point calibration | partly covered (1 Dec): calculated, no transmitter on a bench |
| UEEIC0031 | Set up and configure human-machine interface (HMI) and industrial networks | P14, P207, P19, P226, P40; **P235 (1 Dec)** HMI tag and alarm configuration on an in-page screen | partly covered (1 Dec): tag, alarms and screen simulated in the browser; no HMI package used (Ignition Maker or FUXA would need an install) |

## TAFE NSW specialty units (32)

Covered or partial: UEEIC0004 calibrate, adjust and test measuring instruments (P37, P51, T35); UEEIC0046
troubleshoot process control systems (P115, P196, P227); UEEEC0069 troubleshoot digital sub-systems (P110, T15);
UEEEC0060 repair basic electronic apparatus faults by replacing components (P201, Foundation); UEEEC0075 troubleshoot
single phase input d.c. power supplies (P10, P107); UEEIC0042 solve problems in single phase electronic power control
circuits (T34 triacs, P197, P208); UEEIC0012 develop structured programs to control external devices (Foundation
P11–P13, P189–P191); UEEIC0014 SCADA programs (P40 reads trends; no program build); UEEIC0026 / UEEIC0027 fluid and
pneumatic-hydraulic operations (T42, P56; no hydraulics); UEEIC0003 assist in commissioning process and
instrumentation control systems (P196, P124, P227); UEECD0011 scheduled and preventative maintenance (C01 mentions).

Gaps: UEEIC0015 word and analogue PLC programs (partly closed 1 Dec by P230: the analogue-input block in Structured
Text with a Python model; not compiled on a PLC, and a PID block in a PLC is still to do); UEEIC0037 set up
weighing instruments (P51 load cell is close); the hazardous-area units UEEHA0025, UEEHA0020, UEEHA0022, UEEHA0004,
UEEHA0038 and UEEIC0044 (explosion protection: theory only is possible; the work itself needs the units and
supervision); UEECD0050 portable gas detection (bump test and calibration of a gas detector).

Not for this course: CPCWHS1001 (the construction White Card, a short accredited course), HLTAID009 (CPR, a first-aid
course), BSBOPS203, ICTICT214, UEECO0002, UEECO0015, UEECD0035, UEECO0017, UEECO0001 (business and supervision units).

## Next, by value to an instrument-technician job

1. Done 1 Dec: flow and level measurement (UEEIC0039, UEEIC0038), T76 theory and P228 DP checks with dp_check.py.
2. Partly done 1 Dec: P230 analogue-input block (UEEIC0015): scaling, filter, alarm deadband and delay, NE 43
   wire-break check, written in Structured Text and modelled in analog_scan.py. Not compiled on a PLC here. Still to
   do: compile it and a PID block in a free runtime (OpenPLC or the CODESYS soft PLC) once one can run on this Mac.
3. Done 1 Dec: advanced loops (UEEIC0030), P229 cascade and feedforward on tank_cascade.py, plus a T31 section.
4. Done 1 Dec: T77 hazardous areas and gas detection (theory only): zones, Ex markings, IS entity check, detectors.
5. Done 1 Dec: P231 instrument tubing (UEEIC0023): a 1/4 in copper test board with ten two-ferrule joints, gap
   gauge, soap test and a temperature-corrected 500 kPa hold; Swagelok part numbers and Australian suppliers. Not built.
6. Done 1 Dec: P232 thermocouple against a Pt100 (UEEIC0043), tc_check.py checked against NIST's type K table.
7. Done 1 Dec: P233 P&ID, instrument index and datasheet cross-check (UEEIC0047): six planted disagreements.
8. Done 1 Dec: P234 ratio and split-range control (UEEIC0030) on ratio_split.py: span scaling, square root, valve
   capacity, split-point mA ranges, fail actions, gap, overlap and unequal gains.
9. Done 1 Dec: P235 HMI tag and alarm configuration (UEEIC0031) on hmi_engine.js: range, deadband, on-delays,
   priorities, bad-signal suppression, counted against ISA-18.2/EEMUA 191 benchmarks. A real HMI package needs an
   install and the owner's yes.
10. Done 1 Dec: P236 positioner set-up (UEEIC0021): nameplates, linkage, supply, auto-calibration, five-point stroke
    test on the yoke scale, small-step test (T86), fail action; five bench valves with linkage, span, packing and
    supply faults.
11. Done 1 Dec: P237 DP transmitter installation and three-valve manifold (UEEIC0022, UEEIC0039) on
    manifold_engine.js, with the Rosemount 3051 manual's zero-at-line-pressure sequence.
12. Still open: compiling P230's block and a PID block in a free PLC runtime (needs an install and the owner's yes).
