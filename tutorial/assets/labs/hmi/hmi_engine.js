/* hmi_engine.js: the plant hour and alarm engine behind lesson P235 (configure an HMI tag and its alarms).

   One hour of TK-101 level, one value a second, the same every run (fixed-seed noise):
     0-15 min   steady at 1.50 m, with +/-0.012 m of surface noise on the reading; at 8 min a pump start sends a
                3 s surge up the stilling well and the reading jumps by 0.17 m
     15-25 min  outlet partly blocked: the level creeps up and hovers around 1.60 m
     35-40 min  LT-101's cable is broken: the card sees 3.2 mA (below NAMUR NE 43's 3.6 mA failure limit)
     45-52 min  the inlet valve sticks open: the level ramps to 1.88 m; the operator closes the hand valve and it
                falls back to 1.50 m by 55 min
   LT-101 is ranged 0-2.000 m = 4-20 mA. The HMI tag's own range, alarm limits, deadband, on-delays, priorities and
   bad-signal handling come from the configuration passed to run(). Works in a browser (window.HMIEngine) and in Node
   (require). */
(function (root) {
  'use strict';
  const DUR = 3600, KEYS = ['HH', 'H', 'L', 'LL'];

  function lcg(seed) {
    let x = seed >>> 0;
    return () => { x = ((Math.imul(1103515245, x) + 12345) >>> 0) & 0x7fffffff; return x / 0x80000000; };
  }

  function blocked(t) {
    return 1.5 + 0.105 * (1 - Math.exp(-(t - 900) / 60)) + 0.012 * Math.sin(2 * Math.PI * (t - 900) / 97);
  }

  function scenario() {
    const rnd = lcg(20261201), level = new Float64Array(DUR + 1), ma = new Float64Array(DUR + 1);
    const end = blocked(1500);
    for (let t = 0; t <= DUR; t++) {
      let L = 1.5;
      if (t >= 900 && t < 1500) L = blocked(t);
      else if (t >= 1500 && t < 1800) L = 1.5 + (end - 1.5) * Math.exp(-(t - 1500) / 60);
      else if (t >= 2700 && t < 3120) L = 1.5 + 0.38 * (t - 2700) / 420;
      else if (t >= 3120 && t < 3300) L = 1.88 - 0.38 * (t - 3120) / 180;
      if (t >= 480 && t < 483) L += 0.17;
      L += 0.024 * (rnd() - 0.5);
      level[t] = L;
      ma[t] = t >= 2100 && t < 2400 ? 3.2 : 4 + 16 * L / 2.0;
    }
    return { level, ma };
  }

  const HANDOVER = {
    lrv: 0, urv: 2, db: 0, delayHL: 0, delayHHLL: 0, suppress: false, bad: true, badPri: 'High',
    HH: { on: true, lim: 1.8, pri: 'High' }, H: { on: true, lim: 1.6, pri: 'High' },
    L: { on: true, lim: 0.4, pri: 'High' }, LL: { on: true, lim: 0.2, pri: 'High' }
  };

  function run(cfg) {
    const { ma } = scenario();
    const pv = new Float64Array(DUR + 1), bad = new Uint8Array(DUR + 1), active = new Uint8Array(DUR + 1);
    const st = {}, events = [];
    KEYS.forEach(k => { st[k] = { on: false, timer: 0, ev: null }; });
    let badEv = null;
    for (let t = 0; t <= DUR; t++) {
      const v = cfg.lrv + (ma[t] - 4) / 16 * (cfg.urv - cfg.lrv), b = ma[t] < 3.6 || ma[t] > 21;
      pv[t] = v; bad[t] = b ? 1 : 0;
      let mask = 0;
      KEYS.forEach((k, i) => {
        const a = cfg[k], s = st[k], high = k[0] === 'H', delay = k.length === 2 ? cfg.delayHHLL : cfg.delayHL;
        const hidden = !a.on || (b && cfg.suppress);
        if (hidden) {
          if (s.on) { s.on = false; s.ev.end = t; s.ev.note = a.on ? 'suppressed (bad PV)' : ''; }
          s.timer = 0;
          return;
        }
        if (!s.on) {
          const cond = high ? v > a.lim : v < a.lim;
          s.timer = cond ? s.timer + 1 : 0;
          if (cond && s.timer >= delay) {
            s.on = true; s.timer = 0;
            s.ev = { t, tag: 'LT-101', alarm: k, pri: a.pri, pv: v, end: null, note: '' };
            events.push(s.ev);
          }
        } else {
          const clear = high ? v < a.lim - cfg.db : v > a.lim + cfg.db;
          if (clear) { s.on = false; s.ev.end = t; }
        }
        if (s.on) mask |= 1 << i;
      });
      if (cfg.bad) {
        if (b && !badEv) { badEv = { t, tag: 'LT-101', alarm: 'BAD PV', pri: cfg.badPri, pv: v, end: null, note: '' }; events.push(badEv); }
        if (!b && badEv) { badEv.end = t; badEv = null; }
        if (badEv) mask |= 16;
      }
      active[t] = mask;
    }
    const blocks = [0, 0, 0, 0, 0, 0];
    events.forEach(e => { blocks[Math.min(5, Math.floor(e.t / 600))]++; });
    const byAlarm = {};
    events.forEach(e => { (byAlarm[e.alarm] = byAlarm[e.alarm] || []).push(e.t); });
    const chattering = Object.keys(byAlarm).filter(k => byAlarm[k].some((t, i, a) => i >= 2 && t - a[i - 2] <= 60));
    const mix = { High: 0, Medium: 0, Low: 0 };
    events.forEach(e => { mix[e.pri]++; });
    const duringBad = events.filter(e => e.alarm !== 'BAD PV' && bad[e.t]).length;
    return { events, blocks, chattering, mix, duringBad, pv, bad, active, total: events.length,
             peak: Math.max(...blocks), average: events.length / 6, floods: blocks.filter(n => n > 10).length };
  }

  const api = { DUR, KEYS, HANDOVER, scenario, run };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  else root.HMIEngine = api;
})(typeof window !== 'undefined' ? window : globalThis);
