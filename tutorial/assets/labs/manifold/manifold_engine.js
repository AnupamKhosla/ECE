/* manifold_engine.js: a DP flow transmitter on a steam line, its three-valve manifold, two body vents and two
   condensate legs, behind lesson P237. Works in a browser (window.ManifoldEngine) and in Node:
     node manifold_engine.js        runs the scripted cases used in the lesson's tables

   The plant: steam at 1000 kPa (gauge) on the low tap, 16 kPa across the orifice (80 % flow on a 0-25 kPa,
   square-root range). Each condensate leg drops 0.6 m from its pot to the transmitter: 5.89 kPa of water, the same on
   both sides, so the heads cancel while both legs are full.
   The transmitter (an invented datasheet for this exercise): range 0-25 kPa; one side alone may see at most 700 kPa
   more than the other, and each time it does, its zero shifts by +0.90 kPa.
   Valves: HB high-side block, LB low-side block, EQ equaliser, VH and VL the body vents. 1 = open. */
(function (root) {
  'use strict';
  const P_L = 1000, DP_TRUE = 16, P_H = P_L + DP_TRUE, HEAD = 5.89, RANGE = 25, ONE_SIDE = 700, SHIFT = 0.9;
  const VALVES = ['HB', 'LB', 'EQ', 'VH', 'VL'];
  const NAME = { HB: 'high-side block', LB: 'low-side block', EQ: 'equaliser', VH: 'high-side body vent', VL: 'low-side body vent' };
  const TASKS = {
    zero: { title: 'Check the zero at line pressure, then return it to service',
            start: { HB: 1, LB: 1, EQ: 0, VH: 0, VL: 0 }, goal: 'service', needZero: true },
    remove: { title: 'Take the transmitter out of service and vent it for removal',
              start: { HB: 1, LB: 1, EQ: 0, VH: 0, VL: 0 }, goal: 'vented' },
    service: { title: 'Put the refitted transmitter into service',
               start: { HB: 0, LB: 0, EQ: 0, VH: 1, VL: 1 }, goal: 'service' }
  };
  const BAD = ['through', 'vent-live', 'overpressure', 'steam-cell', 'trim-live'];

  function create(task) {
    const t = TASKS[task];
    const s = { task, v: Object.assign({}, t.start), legH: true, legL: true, ch: 0, cl: 0, shift: 0, trim: 0,
                steamCell: false, equalised: false, events: [], on: {} };
    settle(s, true);
    return s;
  }

  function sources(s) { return { PH: P_H + (s.legH ? HEAD : 0), PL: P_L + (s.legL ? HEAD : 0), AT: 0 }; }

  function groups(v) {
    const parent = { PH: 'PH', PL: 'PL', CH: 'CH', CL: 'CL', AT: 'AT' };
    const find = x => parent[x] === x ? x : (parent[x] = find(parent[x]));
    const join = (a, b) => { parent[find(a)] = find(b); };
    if (v.HB) join('PH', 'CH');
    if (v.LB) join('PL', 'CL');
    if (v.EQ) join('CH', 'CL');
    if (v.VH) join('CH', 'AT');
    if (v.VL) join('CL', 'AT');
    const out = {};
    Object.keys(parent).forEach(n => { (out[find(n)] = out[find(n)] || []).push(n); });
    return Object.values(out);
  }

  function log(s, kind, text) { s.events.push({ kind, text }); }

  // Each fault is logged once, when it starts; it can be logged again only after it has stopped.
  function rising(s, key, now) { const was = !!s.on[key]; s.on[key] = now; return now && !was; }

  function settle(s, quiet) {
    let src = sources(s), through = false, ventH = false, ventL = false;
    for (const g of groups(s.v)) {
      const has = n => g.includes(n);
      if (!has('CH') && !has('CL')) continue;
      if (has('PH') && has('PL')) { through = true; s.legH = false; }
      if (has('AT') && has('PH')) { ventH = true; s.legH = false; }
      if (has('AT') && has('PL')) { ventL = true; s.legL = false; }
    }
    src = sources(s);
    if (rising(s, 'through', through) && !quiet)
      log(s, 'through', 'Blow-through: high and low process sides joined through the manifold. Steam pushed the high-side leg\'s condensate across, and the reading fell to nearly zero.');
    [['ventH', ventH, 'high'], ['ventL', ventL, 'low']].forEach(([k, now, side]) => {
      if (rising(s, k, now) && !quiet)
        log(s, 'vent-live', `Live steam out of a body vent: the ${side}-side block is open. Burn hazard, and the ${side}-side leg has lost its condensate.`);
    });
    for (const g of groups(s.v)) {
      const has = n => g.includes(n);
      if (!has('CH') && !has('CL')) continue;
      let p;
      if (has('AT')) p = 0;
      else if (has('PH') && has('PL')) p = (src.PH + src.PL) / 2;
      else if (has('PH')) p = src.PH;
      else if (has('PL')) p = src.PL;
      else p = has('CH') && has('CL') ? (s.ch + s.cl) / 2 : null;
      if (p !== null) { if (has('CH')) s.ch = p; if (has('CL')) s.cl = p; }
    }
    if (rising(s, 'over', Math.abs(s.ch - s.cl) > ONE_SIDE) && !quiet) {
      s.shift += SHIFT;
      log(s, 'overpressure', `One-sided pressure: ${s.ch.toFixed(0)} kPa on H against ${s.cl.toFixed(0)} kPa on L, over the cell's 700 kPa limit. Its zero has shifted by +${SHIFT.toFixed(2)} kPa.`);
    }
    if (!s.steamCell && ((s.v.HB && !s.legH) || (s.v.LB && !s.legL))) {
      s.steamCell = true;
      if (!quiet) log(s, 'steam-cell', 'Steam has reached the transmitter body through an empty leg: hotter than the cell is rated for.');
    }
    const eqLine = s.v.EQ && !s.v.VH && !s.v.VL && (s.v.HB !== s.v.LB);
    if (eqLine && !quiet) s.equalised = true;
  }

  function reading(s) {
    const dp = s.ch - s.cl + s.shift + s.trim;
    return { dp, ma: Math.max(3.8, Math.min(20.8, 4 + 16 * dp / RANGE)), flow: dp > 0 ? Math.sqrt(Math.min(dp, RANGE) / RANGE) * 100 : 0 };
  }

  function act(s, a) {
    if (VALVES.includes(a)) {
      s.v[a] = s.v[a] ? 0 : 1;
      log(s, 'move', (s.v[a] ? 'Opened' : 'Shut') + ' the ' + NAME[a] + '.');
      settle(s, false);
    } else if (a === 'trim') {
      const r = reading(s), equal = Math.abs(s.ch - s.cl) < 1e-9;
      s.trim -= r.dp;
      if (!equal) log(s, 'trim-live', `Zero trim with ${(s.ch - s.cl).toFixed(2)} kPa really across the cell: a real differential has been trimmed away.`);
      else if (s.ch < 1) log(s, 'trim-atm', 'Zero trimmed at atmospheric pressure. The manual asks for the trim at line pressure, with the manifold equalised.');
      else log(s, 'trim-ok', `Zero trimmed at line pressure, equalised: ${r.dp >= 0 ? '+' : ''}${r.dp.toFixed(2)} kPa removed.`);
    } else if (a === 'refill') {
      if (s.v.HB || s.v.LB) { log(s, 'refuse', 'Shut both blocks first: the legs are refilled through their pots with the root valves shut.'); return s; }
      s.legH = s.legL = true;
      log(s, 'refill', 'Both legs refilled with water through the pots.');
      settle(s, true);
    }
    return s;
  }

  function check(s) {
    const t = TASKS[s.task], bad = s.events.filter(e => BAD.includes(e.kind)), r = reading(s), v = s.v, problems = [];
    bad.forEach(e => problems.push(e.text));
    if (t.goal === 'service') {
      if (!(v.HB && v.LB && !v.EQ && !v.VH && !v.VL)) problems.push('Not left in service: both blocks open, equaliser and vents shut.');
      if (!s.legH || !s.legL) problems.push('A condensate leg is empty, so the two heads no longer cancel.');
      if (Math.abs(r.dp - DP_TRUE) > 0.2) problems.push(`It reads ${r.dp.toFixed(2)} kPa; the true differential is ${DP_TRUE.toFixed(2)} kPa.`);
    } else {
      if (v.HB || v.LB) problems.push('A block valve is still open.');
      if (s.ch > 0.5 || s.cl > 0.5) problems.push('The transmitter body is still under pressure.');
    }
    if (t.needZero && !s.equalised) problems.push('The zero was never checked with the manifold equalised at line pressure.');
    return { pass: problems.length === 0, problems };
  }

  const CASES = [
    ['zero', 'As the manual says: shut LB, open EQ, trim, shut EQ, open LB', ['LB', 'EQ', 'trim', 'EQ', 'LB']],
    ['zero', 'Opened EQ first, with both blocks still open', ['EQ', 'LB', 'trim', 'EQ', 'LB']],
    ['zero', 'Zero-trimmed in service without equalising', ['trim']],
    ['remove', 'Shut LB, open EQ, shut HB, then vent', ['LB', 'EQ', 'HB', 'VH', 'VL']],
    ['remove', 'Shut both blocks, then vented with EQ shut', ['HB', 'LB', 'VH', 'VL']],
    ['remove', 'Vented before isolating', ['VH', 'LB', 'EQ', 'HB']],
    ['service', 'Shut vents, open EQ, open HB, shut EQ, open LB', ['VH', 'VL', 'EQ', 'HB', 'EQ', 'LB']],
    ['service', 'Shut vents, then opened HB and LB with EQ shut', ['VH', 'VL', 'HB', 'LB']],
    ['service', 'Opened LB while EQ and HB were both open', ['VH', 'VL', 'EQ', 'HB', 'LB', 'EQ']]
  ];

  function runCase(c) {
    const s = create(c[0]);
    c[2].forEach(a => act(s, a));
    const r = reading(s), k = check(s);
    return { task: c[0], label: c[1], dp: r.dp, flow: r.flow, ma: r.ma, pass: k.pass, problems: k.problems };
  }

  const api = { P_L, P_H, DP_TRUE, HEAD, RANGE, ONE_SIDE, VALVES, NAME, TASKS, create, act, reading, check, CASES, runCase };
  if (typeof module !== 'undefined' && module.exports) {
    module.exports = api;
    if (typeof require !== 'undefined' && require.main === module) {
      CASES.forEach(c => {
        const r = runCase(c);
        console.log(`${r.task.padEnd(8)} ${r.label}\n  reads ${r.dp.toFixed(2)} kPa, ${r.ma.toFixed(2)} mA, flow ${r.flow.toFixed(1)} % (true 80.0 %): ${r.pass ? 'PASS' : 'FAIL'}`);
        r.problems.forEach(p => console.log('  - ' + p));
      });
    }
  } else root.ManifoldEngine = api;
})(typeof window !== 'undefined' ? window : globalThis);
