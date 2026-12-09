// Barsaat (Banjaare): generates index.html. Every timed element is written as markup; every tween is a fromTo or to on a paused timeline.
// The type changes with the song:
//   intro      0.0-1.2   title, rain-textured Anton
//   verse A    1.2-8.0   "don't walk away / don't break": DM Serif italic, words drift in and walk away; TOD cracks (Anton) + screen shake
//   verse B    8.0-14.9  "black night falls / you'll remember me": words rise out of the dark, ink-black outlined; "yaad aavegi" neon script switching on
//   build      14.9-22.3 "love like this / who will love you like me": Dancing Script "pyaar" with a beating heart; Anton words stamp in with shockwaves
//   chorus     22.3-43.1 beat-locked: Anton slams, every beat bumps the block, neon script, lightning on each line, echoes; letters fall with the rain at the end
import fs from 'node:fs';
const ROOT = new URL('../', import.meta.url);
const { beats } = JSON.parse(fs.readFileSync(new URL('data/beats.json', ROOT)));
const DUR = 43.09;
const r2 = (n) => Math.round(n * 100) / 100;
let seed = 20240917;
const rnd = () => ((seed = (seed * 1664525 + 1013904223) % 4294967296) / 4294967296);

// ---------------------------------------------------------------- lyrics
// row: font class, size, words [text, sung time, extra classes]
const L = [
  { id: 'l1', style: 'drift', th: 'th-blue', dev: 'छोड़ के ना चल पड़िया तू', rows: [
    { f: 'f-si', s: 100, w: [['Chhod', 1.22], ['ke', 1.36], ['na', 1.48]] },
    { f: 'f-si', s: 100, w: [['chal', 1.62], ['padiya', 2.34], ['tu', 3.24, 'w-glow']] }] },
  { id: 'l2', style: 'drift', th: 'th-blue', dev: 'तोड़ के ना चल पड़िया तू', rows: [
    { f: 'f-anton', s: 170, w: [['TOD', 4.62, 'w-crack']] },
    { f: 'f-si', s: 86, w: [['ke', 4.85], ['na', 5.11], ['chal', 5.55]] },
    { f: 'f-si', s: 86, w: [['padiya', 6.46], ['tu', 7.37, 'w-glow']] }] },
  { id: 'l3', style: 'rise', th: 'th-night', dev: 'बन काली रात छावेगी', rows: [
    { f: 'f-serif', s: 104, w: [['Ban', 8.07], ['kaali', 8.47, 'w-ink']] },
    { f: 'f-serif', s: 104, w: [['raat', 9.25, 'w-ink']] },
    { f: 'f-si', s: 108, w: [['chhaavegi', 9.87]] }] },
  { id: 'l4', style: 'memory', th: 'th-night', dev: 'तन्ने मेरी याद आवेगी', rows: [
    { f: 'f-serif', s: 76, w: [['Tanne', 11.73], ['meri', 12.21]] },
    { f: 'f-script', s: 176, w: [['yaad', 12.98, 'w-neon']] },
    { f: 'f-script', s: 110, w: [['aavegi', 13.71, 'w-neon2']] }] },
  { id: 'l5', style: 'heart', th: 'th-rose', dev: 'के प्यार इसा मिलना नहीं', rows: [
    { f: 'f-serif', s: 72, w: [['Ke', 14.92]] },
    { f: 'f-dance', s: 190, w: [['pyaar', 15.25, 'w-pink']] },
    { f: 'f-serif', s: 80, w: [['isa', 16.07], ['milna', 16.73], ['nahi', 17.56, 'w-shake']] }] },
  { id: 'l6', style: 'stamp', th: 'th-rose', dev: 'कौन मेरे जिसा चावेगी', rows: [
    { f: 'f-anton', s: 124, w: [['KAUN', 18.77]] },
    { f: 'f-anton', s: 124, w: [['MERE', 19.55], ['JISA', 19.88]] },
    { f: 'f-anton', s: 124, w: [['CHAAVEGI?', 20.54, 'w-mag']] }] },
  { id: 'l7', style: 'slam', th: 'th-storm', dev: 'छोड़ के ना चल पड़िया तू', rows: [
    { f: 'f-anton', s: 120, w: [['CHHOD', 22.34], ['KE', 22.53], ['NA', 22.86]] },
    { f: 'f-anton', s: 120, w: [['CHAAL', 23.21], ['PADIYA', 24.11]] },
    { f: 'f-anton', s: 160, w: [['TU', 25.02, 'w-cy']] }] },
  { id: 'l8', style: 'chorus-mem', th: 'th-storm', dev: 'तन्ने मेरी याद आवेगी', rows: [
    { f: 'f-anton', s: 92, w: [['TANNE', 25.84], ['MERI', 26.51]] },
    { f: 'f-script', s: 176, w: [['yaad', 27.17, 'w-neon']] },
    { f: 'f-script', s: 110, w: [['aavegi', 27.83, 'w-neon2']] }] },
  { id: 'l9', style: 'echo', th: 'th-storm', dev: 'के तन्ने मेरी याद आवेगी', rows: [
    { f: 'f-anton', s: 88, w: [['KE', 28.70], ['TANNE', 29.16], ['MERI', 30.00]] },
    { f: 'f-script', s: 176, w: [['yaad', 30.74, 'w-neon w-echo']] },
    { f: 'f-script', s: 110, w: [['aavegi', 31.48, 'w-neon2']] }] },
  { id: 'l10', style: 'chorus-mem', th: 'th-warm', dev: 'तन्ने मेरी याद आवेगी', rows: [
    { f: 'f-anton', s: 92, w: [['TANNE', 32.85], ['MERI', 33.56]] },
    { f: 'f-script', s: 176, w: [['yaad', 34.28, 'w-neon']] },
    { f: 'f-script', s: 110, w: [['aavegi', 35.00, 'w-neon2']] }] },
  { id: 'l11', style: 'slam', th: 'th-red', dev: 'छोड़ के ना चल पड़िया तू', rows: [
    { f: 'f-anton', s: 120, w: [['CHHOD', 36.48], ['KE', 36.73], ['NA', 37.06]] },
    { f: 'f-anton', s: 120, w: [['CHAAL', 37.39], ['PADIYA', 38.24]] },
    { f: 'f-anton', s: 160, w: [['TU', 39.22, 'w-cy']] }] },
  { id: 'l12', style: 'final', th: 'th-storm', dev: 'तन्ने मेरी याद आवेगी', rows: [
    { f: 'f-anton', s: 92, w: [['TANNE', 40.00], ['MERI', 40.71]] },
    { f: 'f-script', s: 176, w: [['yaad', 41.37, 'w-neon']] },
    { f: 'f-script', s: 110, w: [['aavegi', 42.03, 'w-neon2']] }] },
];
L.forEach((l) => { l.start = l.rows[0].w[0][1]; });
const CHORUS = 22.3;
const beatsIn = (a, b) => beats.filter((t) => t >= a && t < b);

let html = '', js = '';
const T = (s) => { js += '      ' + s + '\n'; };

// ---------------------------------------------------------------- lyric markup + motion
L.forEach((l, li) => {
  const next = L[li + 1];
  const clipStart = r2(l.start - 0.12);
  const clipEnd = next ? r2(next.start - 0.12) : DUR;
  let rows = '', wi = 0;
  const words = [];
  for (const row of l.rows) {
    rows += `<div class="row ${row.f}" style="font-size:${row.s}px">` + row.w.map(([w, t, cls = '']) => {
      const id = `${l.id}-w${wi++}`;
      words.push({ id, w, t, cls, f: row.f });
      if (cls.includes('w-crack'))
        return `<span id="${id}" class="w ${cls}" data-layout-allow-occlusion data-layout-allow-overlap><span id="${id}a" class="half half-a">${w}</span><span id="${id}b" class="half half-b">${w}</span></span>`;
      if (cls.includes('w-echo'))
        return `<span id="${id}" class="w ${cls}" data-layout-allow-occlusion data-layout-allow-overlap><span id="${id}e1" class="echo" aria-hidden="true">${w}</span><span id="${id}e2" class="echo" aria-hidden="true">${w}</span><span class="core">${w}</span></span>`;
      return `<span id="${id}" class="w ${cls}">${w}</span>`;
    }).join(' ') + `</div>`;
  }
  html += `
      <div id="${l.id}" class="clip grp ${l.th} st-${l.style}" data-start="${clipStart}" data-duration="${r2(clipEnd - clipStart)}" data-track-index="3" data-track-kind="captions">
        <div id="${l.id}-bump" class="bump"><div id="${l.id}-in" class="inner">${rows}<div id="${l.id}-dev" class="dev" lang="hi">${l.dev}</div></div></div>
      </div>`;

  T(`// ${l.id} ${l.style}: ${words.map((w) => w.w).join(' ')}`);
  // group enters on a quick blur (it holds the outgoing group's place) and leaves straddling the next start
  T(`tl.fromTo("#${l.id}-in", { opacity: 0, filter: "blur(10px)" }, { opacity: 1, filter: "blur(0px)", duration: 0.12, ease: "power4.out" }, ${clipStart});`);
  // the Devanagari line is written left to right as the line begins
  T(`tl.fromTo("#${l.id}-dev", { clipPath: "inset(-30% 100% -30% -5%)", opacity: 0.3 }, { clipPath: "inset(-30% -5% -30% -5%)", opacity: 1, duration: 0.5, ease: "power2.out" }, ${r2(clipStart + 0.04)});`);

  for (const w of words) {
    const at = r2(Math.max(clipStart + 0.02, w.t - 0.12));
    const sel = `#${w.id}`;
    const script = w.f === 'f-script' || w.f === 'f-dance';
    if (w.cls.includes('w-crack')) {
      // TOD: slams in whole, then breaks along a jagged line
      T(`tl.fromTo("${sel}", { opacity: 0, scale: 1.5 }, { opacity: 1, scale: 1, duration: 0.14, ease: "power4.out" }, ${r2(w.t - 0.1)});`);
      T(`tl.fromTo("${sel}a", { x: 0, y: 0, rotation: 0 }, { x: -10, y: -8, rotation: -4, duration: 0.5, ease: "expo.out" }, ${r2(w.t + 0.12)});`);
      T(`tl.fromTo("${sel}b", { x: 0, y: 0, rotation: 0 }, { x: 10, y: 10, rotation: 3, duration: 0.5, ease: "expo.out" }, ${r2(w.t + 0.12)});`);
      continue;
    }
    if (script) {
      // handwriting: the word is written left to right, then the neon switches on (two flickers)
      T(`tl.fromTo("${sel}", { clipPath: "inset(-40% 100% -40% -10%)", opacity: 1 }, { clipPath: "inset(-40% -10% -40% -10%)", opacity: 1, duration: 0.42, ease: "power2.out" }, ${r2(w.t - 0.15)});`);
      if (w.cls.includes('w-neon')) {
        T(`tl.fromTo("${sel}", { opacity: 0.55 }, { opacity: 1, duration: 0.06, ease: "none", immediateRender: false }, ${r2(w.t + 0.3)});`);
        T(`tl.fromTo("${sel}", { opacity: 0.6 }, { opacity: 1, duration: 0.08, ease: "none", immediateRender: false }, ${r2(w.t + 0.46)});`);
      }
      if (w.cls.includes('w-echo')) {
        T(`tl.fromTo("${sel}e1", { scale: 1, opacity: 0.7 }, { scale: 1.35, opacity: 0, duration: 0.9, ease: "power2.out" }, ${r2(w.t + 0.2)});`);
        T(`tl.fromTo("${sel}e2", { scale: 1, opacity: 0.7 }, { scale: 1.7, opacity: 0, duration: 1.3, ease: "power2.out" }, ${r2(w.t + 0.4)});`);
        T(`tl.fromTo("${sel}e1", { scale: 1, opacity: 0.7 }, { scale: 1.35, opacity: 0, duration: 0.9, ease: "power2.out", immediateRender: false }, ${r2(w.t + 1.1)});`);
      }
      if (l.style === 'heart') for (const b of beatsIn(w.t + 0.4, 18.6))
        T(`tl.fromTo("${sel}", { scale: 1.12 }, { scale: 1, duration: 0.32, ease: "power2.out", immediateRender: false }, ${r2(b - 0.02)});`);
      continue;
    }
    switch (l.style) {
      case 'drift': // arrives from the right, as if walking in
        T(`tl.fromTo("${sel}", { opacity: 0, x: 70, filter: "blur(10px)" }, { opacity: 1, x: 0, filter: "blur(0px)", duration: 0.36, ease: "power3.out" }, ${at});`); break;
      case 'rise': case 'memory': case 'heart': // lifts out of the dark
        T(`tl.fromTo("${sel}", { opacity: 0, y: 46, filter: "blur(14px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.5, ease: "power2.out" }, ${at});`); break;
      case 'stamp': // rubber stamp with a tilt
        T(`tl.fromTo("${sel}", { opacity: 0, scale: 1.8, rotation: ${wi % 2 ? -6 : 5} }, { opacity: 1, scale: 1, rotation: 0, duration: 0.2, ease: "power4.out" }, ${r2(w.t - 0.1)});`); break;
      default: // chorus: slams down on the sung syllable
        T(`tl.fromTo("${sel}", { opacity: 0, y: -110, scale: 1.45 }, { opacity: 1, y: 0, scale: 1, duration: 0.18, ease: "power4.out" }, ${r2(w.t - 0.1)});`);
    }
    if (w.cls.includes('w-shake'))
      [[-14, 0.0], [12, 0.08], [-8, 0.16], [0, 0.24]].reduce((px, [x, d]) => { T(`tl.fromTo("${sel}", { x: ${px} }, { x: ${x}, duration: 0.08, ease: "sine.inOut", immediateRender: false }, ${r2(w.t + 0.3 + d)});`); return x; }, 0);
    if (w.cls.includes('w-glow'))
      T(`tl.fromTo("${sel}", { textShadow: "0 0 0px rgba(160,200,255,0)" }, { textShadow: "0 0 30px rgba(160,200,255,0.95)", duration: 0.5, ease: "power2.out", immediateRender: false }, ${r2(w.t)});`);
  }
  // verse A: before the next line the words walk off to the left, one after another
  if (l.style === 'drift' && next) words.filter((w) => !w.cls.includes('w-crack') && w.t < next.start - 1.3).forEach((w, i) =>
    T(`tl.to("#${w.id}", { x: -60, opacity: 0.45, duration: 0.7, ease: "power1.in" }, ${r2(next.start - 0.85 + i * 0.05)});`));
  // chorus: every beat bumps the whole block
  if (l.start >= CHORUS) for (const b of beatsIn(l.start, next ? next.start - 0.15 : DUR - 0.8))
    T(`tl.fromTo("#${l.id}-bump", { scale: 1.045 }, { scale: 1, duration: 0.3, ease: "power2.out", immediateRender: false }, ${r2(b - 0.02)});`);
  if (l.style === 'final') // the last words fall with the rain
    words.forEach((w, i) => T(`tl.to("#${w.id}", { y: 260, rotation: ${i % 2 ? 9 : -7}, opacity: 0, filter: "blur(6px)", duration: 0.55, ease: "power2.in" }, ${r2(42.45 + i * 0.05)});`));
  if (next) T(`tl.to("#${l.id}-in", { opacity: 0, filter: "blur(10px)", duration: 0.1, ease: "power3.in" }, ${r2(next.start - 0.22)});`);
});

const lyricsHtml = html; html = '';
// ---------------------------------------------------------------- world
// rain sheets: two identical 1920 tiles stacked, slid down one tile per period
const rainLayer = (id, n, w, len, op, period) => {
  let lines = '';
  for (let i = 0; i < n; i++) {
    const x = rnd() * 1180 - 50, y = rnd() * 1920, l = len[0] + rnd() * (len[1] - len[0]);
    for (const dy of [0, 1920]) lines += `<line x1="${r2(x)}" y1="${r2(y + dy)}" x2="${r2(x - l * 0.16)}" y2="${r2(y + dy + l)}"/>`;
  }
  html += `
      <svg id="${id}" class="rain" width="1080" height="3840" viewBox="0 0 1080 3840" style="opacity:${op}"><g stroke="url(#rain-grad)" stroke-width="${w}" stroke-linecap="round">${lines}</g></svg>`;
  for (let t = 0; t < DUR; t += period) T(`tl.fromTo("#${id}", { y: -1920 }, { y: 0, duration: ${period}, ease: "none"${t > 0 ? ', immediateRender: false' : ''} }, ${r2(t)});`);
};

// skyline with lit windows
let bld = '', win = '';
for (let x = -20; x < 1100;) {
  const w = 70 + rnd() * 120, h = 120 + rnd() * 300;
  bld += `<rect x="${r2(x)}" y="${r2(1640 - h)}" width="${r2(w)}" height="${r2(h + 2)}"/>`;
  for (let wy = 1640 - h + 22; wy < 1620; wy += 34) for (let wx = x + 14; wx < x + w - 18; wx += 26)
    if (rnd() < 0.22) win += `<rect x="${r2(wx)}" y="${r2(wy)}" width="12" height="16"/>`;
  x += w + 4 + rnd() * 10;
}
// one window kept for the memory (l4): it glows warm when "yaad" is sung
const heart = 'M150 270 C 40 190, 0 120, 20 70 C 40 20, 110 10, 150 70 C 190 10, 260 20, 280 70 C 300 120, 260 190, 150 270 Z';

html = `
      <div id="sky" class="layer sky-base"></div>
      <div id="sky-night" class="layer sky-night"></div>
      <div id="sky-rose" class="layer sky-rose"></div>
      <div id="sky-storm" class="layer sky-storm"></div>
      <div id="moon" class="moon"></div>
      <svg id="clouds" class="layer" width="1080" height="1920" viewBox="0 0 1080 1920">
        <g id="cloud-a" fill="#0a1022" opacity="0.85"><circle cx="200" cy="260" r="120"/><circle cx="340" cy="220" r="150"/><circle cx="500" cy="270" r="120"/><rect x="200" y="260" width="300" height="130"/></g>
        <g id="cloud-b" fill="#121a33" opacity="0.7"><circle cx="760" cy="420" r="100"/><circle cx="880" cy="380" r="130"/><circle cx="1010" cy="430" r="100"/><rect x="760" y="420" width="250" height="110"/></g>
        <g id="cloud-c" fill="#05070f" opacity="0.95"><circle cx="1300" cy="380" r="150"/><circle cx="1480" cy="320" r="190"/><circle cx="1680" cy="390" r="150"/><rect x="1300" y="380" width="380" height="160"/></g>
      </svg>
      <svg id="bolt" class="layer" width="1080" height="1920" viewBox="0 0 1080 1920"><path id="bolt-p" d="M640 0 L585 180 L640 190 L560 380 L615 390 L520 640" fill="none" stroke="#E9F2FF" stroke-width="7" stroke-linejoin="round" filter="url(#glow)"/></svg>
      <svg id="hearts" class="layer" width="1080" height="1920" viewBox="0 0 1080 1920">
        <defs>
          <linearGradient id="rain-grad" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#cfe0ff" stop-opacity="0"/><stop offset="1" stop-color="#cfe0ff" stop-opacity="0.9"/></linearGradient>
          <linearGradient id="love" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ff7ab0"/><stop offset="1" stop-color="#ff2e63"/></linearGradient>
          <filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="8" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
          <clipPath id="half-l"><polygon points="-20,-20 150,-20 135,70 165,120 130,170 160,220 150,300 -20,300"/></clipPath>
          <clipPath id="half-r"><polygon points="150,-20 320,-20 320,300 150,300 160,220 130,170 165,120 135,70"/></clipPath>
        </defs>
        <!-- verse A: the heart that breaks on TOD -->
        <g id="bh" transform="translate(390 300)">
          <g id="bh-l"><path id="bh-lp" d="${heart}" clip-path="url(#half-l)" pathLength="100" fill="none" stroke="#9ec5ff" stroke-width="6" filter="url(#glow)"/></g>
          <g id="bh-r"><path id="bh-rp" d="${heart}" clip-path="url(#half-r)" pathLength="100" fill="none" stroke="#9ec5ff" stroke-width="6" filter="url(#glow)"/></g>
        </g>
        <!-- build: the heart that beats on "pyaar" -->
        <g id="lh" transform="translate(390 290)"><g id="lh-s"><path id="lh-fill" d="${heart}" fill="url(#love)" opacity="0"/><path id="lh-p" d="${heart}" pathLength="100" fill="none" stroke="#ffc2d8" stroke-width="6" filter="url(#glow)"/></g></g>
      </svg>
      <div id="ring-a" class="ring"></div><div id="ring-b" class="ring"></div><div id="ring-c" class="ring"></div>
      <div id="neon-ring" class="neon-ring"></div>
      <svg id="city" class="layer" width="1080" height="1920" viewBox="0 0 1080 1920">
        <g fill="#04060d">${bld}</g><g id="windows" fill="#ffcf7a" opacity="0.75">${win}</g>
        <rect id="mem-window" x="836" y="1480" width="26" height="34" fill="#ffd27a" opacity="0"/>
        <rect x="0" y="1640" width="1080" height="280" fill="url(#street)"/>
        <defs><linearGradient id="street" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#101a33"/><stop offset="1" stop-color="#02030a"/></linearGradient></defs>
      </svg>
      <div id="bokeh" class="layer">${Array.from({ length: 16 }, (_, i) => {
        const s = 30 + rnd() * 90, c = ['255,210,122', '255,120,170', '140,200,255'][i % 3];
        return `<i style="left:${r2(60 + rnd() * 900)}px;top:${r2(120 + rnd() * 560)}px;width:${r2(s)}px;height:${r2(s)}px;background:radial-gradient(circle, rgba(${c},0.75), rgba(${c},0) 70%)"></i>`;
      }).join('')}</div>
      <svg id="walker" width="240" height="440" viewBox="0 0 240 440">
        <g id="walker-bob" fill="#03050b" stroke="#7fa6e6" stroke-width="2">
          <path d="M20 120 Q120 10 220 120 Q170 105 120 120 Q70 105 20 120 Z"/>
          <line x1="120" y1="40" x2="120" y2="210" stroke="#03050b" stroke-width="6"/>
          <circle cx="120" cy="160" r="26"/>
          <path d="M84 196 L156 196 L170 330 L70 330 Z"/>
          <path d="M88 330 L80 430 L100 430 L112 330 Z"/><path d="M128 330 L140 430 L160 430 L150 330 Z"/>
        </g>
      </svg>
      <div id="ripples" class="layer">${Array.from({ length: 10 }, (_, i) => `<i id="rp${i}" style="left:${r2(120 + rnd() * 760)}px;top:${r2(1690 + rnd() * 190)}px"></i>`).join('')}</div>
`;

const world = html; html = '';
rainLayer('rain-far', 120, 1.4, [40, 80], 0.45, 1.6);
rainLayer('rain-mid', 80, 2.0, [70, 130], 0.6, 1.1);
rainLayer('rain-near', 34, 3.0, [120, 200], 0.0, 0.75);
const rain = html;

// world motion
T('// ---- world');
T('tl.fromTo("#cloud-a", { x: -120 }, { x: 260, duration: ' + DUR + ', ease: "none" }, 0);');
T('tl.fromTo("#cloud-b", { x: 80 }, { x: -260, duration: ' + DUR + ', ease: "none" }, 0);');
// moods: dusk blue -> black night (verse B) -> rose (build) -> electric storm (chorus)
T('tl.fromTo("#sky-night", { opacity: 0 }, { opacity: 1, duration: 1.4, ease: "power2.inOut" }, 8.0);');
T('tl.fromTo("#sky-rose", { opacity: 0 }, { opacity: 1, duration: 0.8, ease: "power2.out" }, 14.8);');
T('tl.to("#sky-night", { opacity: 0, duration: 0.8, ease: "power2.out" }, 14.9);');
T('tl.fromTo("#sky-storm", { opacity: 0 }, { opacity: 1, duration: 0.35, ease: "power3.out" }, 22.15);');
// rain: light in the verses, heavy from the chorus
T('tl.fromTo("#rain-near", { opacity: 0 }, { opacity: 0.55, duration: 1.0, ease: "power1.out" }, 14.9);');
T('tl.to("#rain-near", { opacity: 0.85, duration: 0.3, ease: "power2.out" }, 22.2);');
T('tl.to("#rain-mid", { opacity: 0.85, duration: 0.3, ease: "power2.out" }, 22.2);');
// walker: walks away into the rain during verse A
T('tl.fromTo("#walker", { x: 0, y: 0, scale: 1, opacity: 1 }, { x: 120, y: -150, scale: 0.42, duration: 6.6, ease: "none" }, 0);');
T('tl.to("#walker", { opacity: 0, duration: 0.8, ease: "power1.in" }, 7.2);');
for (const b of beatsIn(0, 8)) T(`tl.fromTo("#walker-bob", { y: 0 }, { y: -10, duration: 0.2, ease: "sine.out", yoyo: true, repeat: 1, immediateRender: false }, ${r2(b)});`);
// the broken heart: drawn whole on "chhod", splits on TOD
T('tl.fromTo(["#bh-lp", "#bh-rp"], { strokeDasharray: "100 120", strokeDashoffset: 110, opacity: 1 }, { strokeDashoffset: 0, opacity: 1, duration: 1.4, ease: "power2.inOut" }, 1.15);');
T('tl.fromTo("#bh-l", { x: 0, y: 0, rotation: 0 }, { x: -46, y: 24, rotation: -14, duration: 0.7, ease: "expo.out", svgOrigin: "540 570" }, 4.62);');
T('tl.fromTo("#bh-r", { x: 0, y: 0, rotation: 0 }, { x: 46, y: 30, rotation: 12, duration: 0.7, ease: "expo.out", svgOrigin: "540 570" }, 4.62);');
T('tl.to("#bh", { opacity: 0, duration: 0.6, ease: "power1.in" }, 7.3);');
// TOD shakes the whole frame
[[-16, 8], [14, -6], [-9, 5], [6, -3], [0, 0]].reduce(([px, py], [x, y], i) => { T(`tl.fromTo("#stage", { x: ${px}, y: ${py} }, { x: ${x}, y: ${y}, duration: 0.05, ease: "none", immediateRender: false }, ${r2(4.58 + i * 0.05)});`); return [x, y]; }, [0, 0]);
// verse B: the moon is swallowed by a black cloud ("kaali raat chhaavegi"), then memories glow
T('tl.fromTo("#moon", { opacity: 0, scale: 0.8 }, { opacity: 1, scale: 1, duration: 0.8, ease: "power2.out" }, 7.9);');
T('tl.fromTo("#cloud-c", { x: 0 }, { x: -1080, duration: 2.6, ease: "power2.inOut" }, 8.4);');
T('tl.to("#moon", { opacity: 0.18, duration: 1.4, ease: "power2.in" }, 9.3);');
T('tl.to("#windows", { opacity: 0.25, duration: 1.0, ease: "power2.in" }, 9.3);');
T('tl.fromTo("#mem-window", { opacity: 0 }, { opacity: 1, duration: 0.4, ease: "power2.out" }, 12.9);');
T('tl.fromTo("#bokeh", { opacity: 0, y: 0 }, { opacity: 1, y: 70, duration: 2.0, ease: "power1.out" }, 12.85);');
T('tl.to("#bokeh", { opacity: 0, y: 110, duration: 0.5, ease: "power1.in" }, 14.86);');
T('tl.to("#moon", { opacity: 0, duration: 0.6, ease: "power1.in" }, 14.7);');
T('tl.to("#cloud-c", { x: -1900, opacity: 0, duration: 1.4, ease: "power2.in" }, 14.6);');
T('tl.to("#windows", { opacity: 0.75, duration: 0.6, ease: "power1.out" }, 14.9);');
T('tl.to("#mem-window", { opacity: 0, duration: 0.6, ease: "power1.out" }, 14.9);');
// build: the love heart draws on "pyaar", fills, beats, shakes on "nahi", fades at "kaun"
T('tl.fromTo("#lh-p", { strokeDasharray: "100 120", strokeDashoffset: 110 }, { strokeDashoffset: 0, duration: 0.6, ease: "power2.inOut" }, 15.1);');
T('tl.fromTo("#lh-fill", { opacity: 0 }, { opacity: 0.85, duration: 0.4, ease: "power2.out" }, 15.6);');
for (const b of beatsIn(15.7, 18.6)) T(`tl.fromTo("#lh-s", { scale: 1.1 }, { scale: 1, duration: 0.3, ease: "power2.out", svgOrigin: "540 440", immediateRender: false }, ${r2(b - 0.02)});`);
[[-12, 0], [10, 0.07], [-6, 0.14], [0, 0.21]].reduce((p, [x, d]) => { T(`tl.fromTo("#lh", { x: ${390 + p} }, { x: ${390 + x}, duration: 0.07, ease: "none", immediateRender: false }, ${r2(17.86 + d)});`); return x; }, 0);
T('tl.to("#lh", { opacity: 0, duration: 0.5, ease: "power1.in" }, 18.6);');
// "kaun mere jisa chaavegi": every stamp sends a shockwave
[18.77, 19.55, 19.88, 20.54].forEach((t, i) => { const r = ['#ring-a', '#ring-b', '#ring-c', '#ring-a'][i];
  T(`tl.fromTo("${r}", { scale: 0.4, opacity: 0.9 }, { scale: 2.4, opacity: 0, duration: 0.8, ease: "power2.out", immediateRender: false }, ${r2(t - 0.02)});`); });
// chorus: neon ring pulses on every beat; lightning cracks on every line
T('tl.fromTo("#neon-ring", { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.4, ease: "back.out(1.6)" }, 22.2);');
for (const b of beatsIn(22.3, 42.25)) T(`tl.fromTo("#neon-ring", { scale: 1.07 }, { scale: 1, duration: 0.3, ease: "power2.out", immediateRender: false }, ${r2(b - 0.02)});`);
T('tl.fromTo("#neon-ring", { borderColor: "#38e1ff" }, { borderColor: "#ff3fa4", duration: 0.4, ease: "none" }, 25.7);');
T('tl.to("#neon-ring", { borderColor: "#ffb347", duration: 0.4, ease: "none" }, 32.7);');
T('tl.to("#neon-ring", { borderColor: "#ff3b3b", duration: 0.4, ease: "none" }, 36.3);');
T('tl.to("#neon-ring", { borderColor: "#38e1ff", duration: 0.4, ease: "none" }, 39.85);');
T('tl.to("#neon-ring", { opacity: 0, scale: 1.4, duration: 0.5, ease: "power2.in" }, 42.5);');
[22.3, 25.8, 28.66, 32.81, 36.44, 39.96].forEach((t, i) => {
  T(`tl.fromTo("#flash", { opacity: 0.8 }, { opacity: 0, duration: 0.35, ease: "power2.out", immediateRender: false }, ${t});`);
  T(`tl.fromTo("#bolt", { opacity: 1, x: ${[0, -260, 220, -140, 180, -60][i]}, scaleX: ${i % 2 ? -1 : 1} }, { opacity: 0, duration: 0.3, ease: "power2.in", immediateRender: false }, ${r2(t + 0.04)});`);
});
// ripples on the street, one per beat
beatsIn(1.0, DUR - 0.9).forEach((b, i) => T(`tl.fromTo("#rp${i % 10}", { scale: 0.15, opacity: 0.85 }, { scale: 1, opacity: 0, duration: 1.1, ease: "power2.out", immediateRender: false }, ${r2(b)});`));
// the title, on screen at frame 0 for the thumbnail, returns at the end
T('tl.fromTo("#title-in", { opacity: 1 }, { opacity: 1, duration: 0.01 }, 0);');
[...'BARSAAT'].forEach((c, i) => T(`tl.fromTo("#tc${i}", { y: 0 }, { y: -14, duration: 0.22, ease: "sine.inOut", yoyo: true, repeat: 1 }, ${r2(0.08 + i * 0.07)});`));
T('tl.to("#title-in", { opacity: 0, y: -60, filter: "blur(10px)", duration: 0.25, ease: "power3.in" }, 0.98);');
T('tl.fromTo("#end-in", { opacity: 0, y: 40, filter: "blur(10px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.45, ease: "power3.out" }, 39.9);');

const page = `<!doctype html>
<html lang="en" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="assets/gsap.min.js"></script>
    <style>
      @font-face { font-family: "Anton"; src: url("assets/fonts/Anton-Regular.ttf"); }
      @font-face { font-family: "DM Serif Display"; src: url("assets/fonts/DMSerifDisplay-Regular.ttf"); font-style: normal; }
      @font-face { font-family: "DM Serif Display"; src: url("assets/fonts/DMSerifDisplay-Italic.ttf"); font-style: italic; }
      @font-face { font-family: "Yellowtail"; src: url("assets/fonts/Yellowtail-Regular.ttf"); }
      @font-face { font-family: "Dancing Script"; src: url("assets/fonts/DancingScript-VF.ttf"); font-weight: 400 700; }
      @font-face { font-family: "Tiro Devanagari Hindi"; src: url("assets/fonts/TiroDevanagariHindi-Regular.ttf"); }
      * { margin: 0; padding: 0; box-sizing: border-box; }
      html, body { margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: #050814; }
      #root { position: relative; width: 100%; height: 100%; overflow: hidden; }
      #stage { position: absolute; inset: -30px; }
      #stage > * { position: absolute; }
      .layer { left: 30px; top: 30px; width: 1080px; height: 1920px; }
      .sky-base { background: linear-gradient(180deg, #0b1630 0%, #1d2f57 55%, #34497a 100%); }
      .sky-night { background: linear-gradient(180deg, #010207 0%, #060914 60%, #0d1328 100%); opacity: 0; }
      .sky-rose { background: linear-gradient(180deg, #16041f 0%, #4a1037 55%, #8a2b55 100%); opacity: 0; }
      .sky-storm { background: radial-gradient(120% 70% at 50% 35%, #2a0f63 0%, #120733 45%, #04020f 100%); opacity: 0; }
      .moon { left: 690px; top: 300px; width: 220px; height: 220px; border-radius: 50%; background: radial-gradient(circle at 40% 40%, #fffbe9, #e8e0c0 60%, #c9c0a0); box-shadow: 0 0 80px 20px rgba(255,245,210,0.35); opacity: 0; }
      .rain { left: 30px; top: 30px; }
      #bolt { opacity: 0; }
      #bokeh i { position: absolute; border-radius: 50%; filter: blur(3px); }
      #bokeh { opacity: 0; }
      #walker { left: 610px; top: 1300px; transform-origin: 50% 100%; }
      #ripples i { position: absolute; width: 170px; height: 34px; margin: -17px 0 0 -85px; border-radius: 50%; border: 2px solid rgba(180,205,255,0.7); opacity: 0; }
      .ring { left: 300px; top: 830px; width: 360px; height: 360px; margin: 0; border-radius: 50%; border: 5px solid rgba(255,90,160,0.85); box-shadow: 0 0 30px rgba(255,90,160,0.6); opacity: 0; }
      .neon-ring { left: 200px; top: 730px; width: 560px; height: 560px; border-radius: 50%; border: 7px solid #38e1ff; box-shadow: 0 0 40px rgba(120,220,255,0.55), inset 0 0 40px rgba(120,220,255,0.35); opacity: 0; }
      #flash { position: absolute; inset: 0; background: #e8efff; opacity: 0; z-index: 6; pointer-events: none; }

      /* lyrics: one block per line inside the safe area (x 120-780 below y 840) */
      .grp { position: absolute; left: 120px; top: 730px; width: 660px; height: 510px; z-index: 5; }
      .bump { position: absolute; inset: 0; }
      .inner { position: absolute; inset: 0; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center; }
      .row { white-space: nowrap; line-height: 1.08; }
      .w { display: inline-block; }
      .f-si { font-family: "DM Serif Display", serif; font-style: italic; }
      .f-serif { font-family: "DM Serif Display", serif; }
      .f-anton { font-family: "Anton", sans-serif; line-height: 1.02; letter-spacing: 0.01em; }
      .f-script { font-family: "Yellowtail", cursive; line-height: 0.9; }
      .f-dance { font-family: "Dancing Script", cursive; font-weight: 700; line-height: 1; }
      .f-script .w, .f-dance .w { padding: 0.08em 0.18em 0.14em; }
      .dev { font-family: "Tiro Devanagari Hindi", serif; font-size: 46px; line-height: 1.5; color: #ffd27a; text-shadow: 0 2px 10px rgba(0,0,0,0.8); white-space: nowrap; margin-top: 10px; }
      /* moods */
      .th-blue { color: #e6f0ff; text-shadow: 0 4px 24px rgba(40,80,160,0.8); }
      .th-night { color: #f2f4ff; text-shadow: 0 4px 24px rgba(0,0,0,0.9); }
      .th-rose { color: #fff0f5; text-shadow: 0 4px 24px rgba(120,0,50,0.7); }
      .th-storm, .th-warm, .th-red { color: #ffffff; text-shadow: 0 6px 0 rgba(20,0,60,0.85), 0 0 30px rgba(120,80,255,0.6); }
      .th-red .f-anton .w { color: #ffece6; text-shadow: 0 6px 0 rgba(90,0,10,0.9), 0 0 30px rgba(255,60,60,0.7); }
      .th-red .f-anton { font-style: italic; transform: skewX(-8deg); }
      .w-ink { color: #05060c; -webkit-text-stroke: 2px #a9bcff; text-shadow: 0 0 24px rgba(140,170,255,0.6); }
      .w-neon, .w-neon .core, .w-neon .echo { color: #fff; text-shadow: 0 0 10px #fff, 0 0 26px #38e1ff, 0 0 60px #38e1ff; }
      .w-neon2 { color: #fff; text-shadow: 0 0 10px #fff, 0 0 26px #ff3fa4, 0 0 60px #ff3fa4; }
      .th-warm .w-neon { text-shadow: 0 0 10px #fff, 0 0 26px #ffb347, 0 0 60px #ff8a00; }
      .w-pink { background: linear-gradient(100deg, #ff8fc0, #ff2e63); -webkit-background-clip: text; background-clip: text; color: transparent; filter: drop-shadow(0 0 18px rgba(255,60,120,0.7)); }
      .w-mag { color: #ff5cc8; text-shadow: 0 6px 0 rgba(60,0,40,0.9), 0 0 30px rgba(255,60,200,0.7); }
      .w-cy { color: #6ff0ff; }
      .w-crack { display: inline-grid; color: #dfe9ff; }
      .half { grid-area: 1 / 1; }
      .half-a { clip-path: polygon(-10% -20%, 110% -20%, 110% 38%, 62% 52%, 40% 44%, -10% 60%); }
      .half-b { clip-path: polygon(-10% 60%, 40% 44%, 62% 52%, 110% 38%, 110% 120%, -10% 120%); }
      .w-echo { display: inline-grid; }
      .w-echo > span { grid-area: 1 / 1; }
      .echo { opacity: 0; }
      /* title */
      .title { position: absolute; left: 120px; width: 768px; text-align: center; z-index: 5; }
      #title { top: 560px; }
      #end { top: 300px; }
      .t-big { font-family: "Anton", sans-serif; font-size: 190px; line-height: 1; letter-spacing: 0.02em; background: repeating-linear-gradient(100deg, #ffffff 0 10px, #bcd6ff 10px 14px, #ffffff 14px 26px); -webkit-background-clip: text; background-clip: text; color: transparent; filter: drop-shadow(0 0 26px rgba(120,180,255,0.7)) drop-shadow(0 8px 0 rgba(10,20,60,0.9)); }
      .t-big span { display: inline-block; background: inherit; -webkit-background-clip: text; background-clip: text; }
      .t-band { font-family: "Dancing Script", cursive; font-weight: 700; font-size: 76px; color: #ffd27a; text-shadow: 0 0 20px rgba(255,200,100,0.6); margin-top: -6px; }
      #end .t-big { font-size: 130px; }
      #end .t-band { font-size: 58px; }
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="${DUR}" data-width="1080" data-height="1920">
      <div id="stage">${world}${rain}
      </div>
      <div id="flash"></div>
      <div id="title" class="clip title" data-start="0" data-duration="1.3" data-track-index="1">
        <div id="title-in"><div class="t-big">${[...'BARSAAT'].map((c, i) => `<span id="tc${i}">${c}</span>`).join('')}</div><div class="t-band">Banjaare</div></div>
      </div>
      <div id="end" class="clip title" data-start="39.8" data-duration="${r2(DUR - 39.8)}" data-track-index="2">
        <div id="end-in"><div class="t-big">BARSAAT</div><div class="t-band">Banjaare</div></div>
      </div>${lyricsHtml}
      <audio id="song" class="clip" src="assets/audio/song.mp3" data-start="0" data-duration="${DUR}" data-track-index="9" data-volume="1"></audio>
    </div>
    <script>
      const tl = gsap.timeline({ paused: true });
${js}
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
`;
fs.writeFileSync(new URL('index.html', ROOT), page);
console.log('index.html', page.length, 'tweens', js.split('\n').filter((s) => s.includes('tl.')).length);
