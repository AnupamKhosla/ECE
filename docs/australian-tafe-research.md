# Australian TAFE training for ECE, HVAC and BMS work (research, 2026-12-01)

Collected for the owner's ask of 1 Dec (docs/FEATURES.md, "Australian TAFE courses"). Web search only; nothing
bought or downloaded. Check each code on training.gov.au before quoting it to a reader: releases change.

## Qualifications (national codes)
- UEE30820 Certificate III in Electrotechnology Electrician: the electrician apprenticeship.
- UEE32220 Certificate III in Air Conditioning and Refrigeration: 27 core + 6 specialist units (TAFE NSW); a newer
  release is listed as UEE32225 (TAFE NSW, CQUniversity). Unit list: https://training.gov.au/assets/UEE/UEE32220_R5.pdf
- UEE30920 Certificate III in Electronics and Communications: already crosswalked in practical-course-crosswalk.md.
- UEE40920 Certificate IV in Industrial Electronics and Control (TAFE NSW): entry needs UEE30820 or an electrician's
  licence.
- UEE42220 Certificate IV in Instrumentation and Control (TAFE NSW): no prerequisite course.
- UEE41011 Certificate IV in Energy Management and Control (Melbourne Polytechnic listing): check if still current.
- No dedicated BMS certificate found. Innotech (Brisbane controls maker) has training pages for Ultimo TAFE (Sydney)
  and TasTAFE: an HVAC and BMS controls module giving a Statement of Attainment (unit UEENEEI157A, an old code).
- Refrigerant: an ARC Refrigerant Handling Licence (ARCtick) is needed to handle refrigerant. RAC01 is the full
  licence; RSS03 covers installing and decommissioning single-head splits only, no servicing. UEE20120 Certificate II
  in Split Air Conditioning and Heat Pump Systems is one accepted qualification (2024 Determination).

## Textbooks found
- Electrical Wiring Practice, 9th edition (McGraw-Hill Australia, 2022; Pethebridge, Neeson and others): written for
  UEE30820.
- Electrical Principles for the Electrical Trades, 8th edition (Jenneson, McGraw-Hill): revised for UEE30820.
- Refrigeration and Air Conditioning Technology (Whitman, Johnson, Tomczyk, Silberstein; Cengage, US): sold in
  Australia; no Australian-authored AC&R unit text found.
- No booklist published by a TAFE was found; campuses give booklists per unit.

## Products and training gear
- BMS trainers: Innotech (its Genesis, Maxim, Omni ranges) at Ultimo TAFE and TasTAFE; Festo/LabVolt HVAC controls
  trainers (Johnson Controls parts, BACnet MS/TP) are sold for colleges.
- Niagara 4 TCP (Tridium's certification) in Australia: Thinktech (classes in major Australian cities and virtual;
  a self-paced Level 1 listing shows $3,000, currency not stated) and Honeywell Australia (TCP N4).

## Free software for practice
- YABE (Yet Another BACnet Explorer): open source; browses BACnet/IP and MS/TP; ships a room-temperature simulator.
- Node-RED with node-red-contrib-bacnet (BACnet/IP) and node-red-contrib-modbus. Seeed Studio's wiki shows YABE's
  simulator read from Node-RED.
- Open BACnet stacks: BACnet Stack (C), bacpypes (Python), BACnet4J (Java).

## Already in the course
P112 Niagara Workbench, P114 Schneider/Metasys/Honeywell/WebCTRL, P38 and P125 BACnet, P14 Modbus, P18 ESP32 and
MQTT, P210 split and VRF air conditioners, C11 licences and pathways.
