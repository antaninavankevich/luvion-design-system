/* Luvion rule checker, runs inside the page. Used by scripts/check.py; can also be pasted into a browser console.
   Checks every .lv-screen against ai/rules.md and returns { screens: [{ name, results: [{ id, status, detail }] }] }.
   status: pass | fail | warn. */
(() => {
  const css = getComputedStyle(document.documentElement);
  const tok = n => css.getPropertyValue(n).trim();
  const parse = c => { const m = c.match(/rgba?\(([^)]+)\)/); if (!m) return null; const p = m[1].split(/[ ,/]+/).filter(Boolean).map(Number); return { r: p[0], g: p[1], b: p[2], a: p.length > 3 ? p[3] : 1 }; };
  const probe = document.createElement('i'); document.body.appendChild(probe);
  const resolve = v => { probe.style.color = ''; probe.style.color = v; const c = getComputedStyle(probe).color; return parse(c); };
  const BASE = resolve('var(--lv-bg-base)');
  const ACC = ['base', 'light'].map(r => resolve(`var(--lv-accent-${r})`));
  const same = (a, b) => a && b && Math.abs(a.r - b.r) < 3 && Math.abs(a.g - b.g) < 3 && Math.abs(a.b - b.b) < 3;
  const isAccent = c => c && c.a > 0.3 && ACC.some(x => same(c, x));
  const lum = c => { const f = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); }; return 0.2126 * f(c.r) + 0.7152 * f(c.g) + 0.0722 * f(c.b); };
  const over = (fg, bg) => ({ r: fg.r * fg.a + bg.r * (1 - fg.a), g: fg.g * fg.a + bg.g * (1 - fg.a), b: fg.b * fg.a + bg.b * (1 - fg.a), a: 1 });
  const contrast = (a, b) => { const x = lum(a), y = lum(b); return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05); };

  function bgBehind(el, screen) {
    let layers = [];
    for (let n = el; n && n !== screen.parentElement; n = n.parentElement) {
      const s = getComputedStyle(n);
      if (s.backgroundImage && s.backgroundImage !== 'none' && !/gradient/.test(s.backgroundImage)) return null; // photo: checked by I2
      const c = parse(s.backgroundColor); if (c && c.a > 0) layers.push(c);
      if (c && c.a >= 0.99) break;
    }
    let bg = BASE; for (const l of layers.reverse()) bg = over(l, bg); return bg;
  }
  const visible = el => { const r = el.getBoundingClientRect(); const s = getComputedStyle(el); return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none' && +s.opacity > 0; };
  const textEls = root => [...root.querySelectorAll('*')].filter(e => visible(e) && [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim()));
  const own = e => [...e.childNodes].filter(n => n.nodeType === 3).map(n => n.textContent).join('').trim();
  const inter = (a, b, pad = 0) => !(a.right <= b.left + pad || b.right <= a.left + pad || a.bottom <= b.top + pad || b.bottom <= a.top + pad);
  const glyphs = t => [...t.replace(/\s(?=\d{3}\b)/g, ' ')].filter(ch => ch !== ' ' || true).length;

  const out = { screens: [] };
  document.querySelectorAll('.lv-screen').forEach((screen, i) => {
    const R = []; const add = (id, status, detail = '') => R.push({ id, status, detail });
    const S = screen.getBoundingClientRect();
    const rel = r => `x ${Math.round(r.left - S.left)} y ${Math.round(r.top - S.top)} ${Math.round(r.width)}×${Math.round(r.height)}`;
    const name = screen.dataset.name || screen.getAttribute('aria-label') || `screen ${i + 1}`;
    const all = [...screen.querySelectorAll('*')].filter(visible);
    const texts = textEls(screen);

    // L1 size, C1 background
    add('L1', Math.round(S.width) === 393 && Math.round(S.height) === 852 ? 'pass' : 'fail', `screen ${Math.round(S.width)}×${Math.round(S.height)}`);
    add('C1', same(parse(getComputedStyle(screen).backgroundColor), BASE) ? 'pass' : 'fail', 'screen fill must be bg/base');

    // K1 status bar and home indicator are components
    const sb = screen.querySelector('.lv-status-bar'), hi = screen.querySelector('.lv-home-indicator');
    add('K1-system', sb && hi ? 'pass' : 'fail', `${sb ? '' : 'no .lv-status-bar '}${hi ? '' : 'no .lv-home-indicator'}`.trim());

    // K1 every visible element belongs to a component, a pattern or a token helper
    const tagged = e => e.closest('[class^="lv-"],[class*=" lv-"],[data-component],[data-pattern]');
    const loose = all.filter(e => e !== screen && !tagged(e) && (own(e) || parseFloat(getComputedStyle(e).borderRadius) > 0 || (parse(getComputedStyle(e).backgroundColor) || { a: 0 }).a > 0));
    add('K1', loose.length ? 'fail' : 'pass', loose.slice(0, 5).map(e => `<${e.tagName.toLowerCase()}> «${own(e).slice(0, 20)}» at ${rel(e.getBoundingClientRect())}`).join('; '));

    // T1 fonts
    const fams = new Set(texts.map(e => getComputedStyle(e).fontFamily.split(',')[0].replace(/["']/g, '').trim()));
    const badF = [...fams].filter(f => !/^(Unbounded|Manrope)$/i.test(f));
    add('T1', badF.length ? 'fail' : 'pass', badF.length ? `other fonts: ${badF.join(', ')}` : [...fams].join(', '));
    if (document.fonts && [...document.fonts].length) {
      const loaded = [...document.fonts].filter(f => f.status === 'loaded').map(f => f.family.replace(/["']/g, ''));
      if (!loaded.some(f => /Unbounded/i.test(f)) || !loaded.some(f => /Manrope/i.test(f))) add('T1-load', 'warn', 'Unbounded or Manrope did not load: link Google Fonts (docs/foundations.md → Fonts)');
    }

    // T2 one main reading, glyph budget
    const big = texts.filter(e => /Unbounded/i.test(getComputedStyle(e).fontFamily) && parseFloat(getComputedStyle(e).fontSize) >= 44);
    const det = [];
    let t2 = big.length <= 1 ? 'pass' : 'fail';
    for (const e of big) {
      const fs = Math.round(parseFloat(getComputedStyle(e).fontSize)); const g = [...own(e)].length; const inGauge = !!e.closest('.lv-gauge');
      const max = fs >= 88 ? 5 : fs >= 72 ? (inGauge ? 3 : 6) : 6; const min = fs <= 48 && inGauge ? 4 : 1;
      if (g > max || g < min) t2 = 'fail';
      det.push(`«${own(e)}» ${fs}px ${g} glyphs${inGauge ? ' in Gauge' : ''}`);
    }
    add('T2', t2, `${big.length} big number(s) ${det.join('; ')}`);
    const numInCard = big.filter(e => e.closest('.lv-card,.lv-stat-tile,.lv-list-row'));
    add('T3', numInCard.length ? 'fail' : 'pass', numInCard.length ? 'Numeric style inside a card or tile' : '');

    // T4 / T6 forbidden characters, truncation
    const dots = texts.filter(e => /·/.test(own(e))); const ell = texts.filter(e => /…|\.\.\./.test(own(e)) && !e.closest('[data-live]'));
    const trunc = texts.filter(e => { const s = getComputedStyle(e); return s.textOverflow === 'ellipsis' && e.scrollWidth > e.clientWidth + 1; });
    add('T6', dots.length ? 'fail' : 'pass', dots.map(e => `«${own(e)}»`).join('; '));
    add('T4', ell.length || trunc.length ? 'fail' : 'pass', [...ell, ...trunc].map(e => `«${own(e).slice(0, 30)}»`).join('; '));

    // Text inside its component and the screen, no text overlaps
    const spill = texts.filter(e => { const r = e.getBoundingClientRect(); const root = e.closest('[class^="lv-"]:not(.lv-icon):not(.lv-screen)'); const p = (root || screen).getBoundingClientRect(); return r.left < p.left - 1 || r.right > p.right + 1 || r.top < p.top - 1 || r.bottom > p.bottom + 1 || e.scrollWidth > e.clientWidth + 2; });
    add('Fit', spill.length ? 'fail' : 'pass', spill.slice(0, 5).map(e => `«${own(e).slice(0, 24)}» at ${rel(e.getBoundingClientRect())}`).join('; '));
    const ov = []; for (let a = 0; a < texts.length; a++) for (let b = a + 1; b < texts.length; b++) {
      if (texts[a].contains(texts[b]) || texts[b].contains(texts[a])) continue;
      const ra = texts[a].getBoundingClientRect(), rb = texts[b].getBoundingClientRect();
      if (inter(ra, rb, 1)) ov.push(`«${own(texts[a]).slice(0, 16)}» × «${own(texts[b]).slice(0, 16)}»`); }
    add('Overlap', ov.length ? 'fail' : 'pass', ov.slice(0, 5).join('; '));

    // L4 nothing under the bottom control
    const bottom = screen.querySelector('.lv-tab-bar, .lv-player-controls, .lv-toolbar, [data-bottom]');
    if (bottom) {
      const B = bottom.getBoundingClientRect();
      const under = [...screen.children].filter(c => c !== bottom && visible(c) && !c.matches('.lv-home-indicator,.lv-fade-bottom,.lv-plasma,.lv-glow,[data-background]') && !c.contains(bottom))
        .flatMap(c => [c, ...c.querySelectorAll('*')]).filter(e => visible(e) && (own(e) || e.matches('[class^="lv-"]')) && !bottom.contains(e) && inter(e.getBoundingClientRect(), B, 0) && !e.contains(bottom) && !e.matches('.lv-plasma *, [data-background] *, img'));
      add('L4', under.length ? 'fail' : 'pass', `bottom control at y ${Math.round(B.top - S.top)}–${Math.round(B.bottom - S.top)}` + (under.length ? `; under it: ${under.slice(0, 3).map(e => (own(e) || e.className).toString().slice(0, 20)).join(', ')}` : ''));
      add('L4-edge', Math.abs(S.bottom - B.bottom - 34) <= 1 ? 'pass' : 'fail', `bottom edge ${Math.round(S.bottom - B.bottom)} above the screen bottom (34)`);
    }

    // L1 margins: full-width cards at x 16
    const cards = [...screen.querySelectorAll('[class^="lv-"]')].filter(e => visible(e) && Math.round(e.getBoundingClientRect().width) === 361 && !e.parentElement.closest('[class^="lv-"]:not(.lv-screen)'));
    const off = cards.filter(e => Math.round(e.getBoundingClientRect().left - S.left) !== 16);
    add('L1-margin', off.length ? 'fail' : 'pass', off.map(e => `${e.className} at ${rel(e.getBoundingClientRect())}`).join('; '));

    // C2 contrast of text
    const low = [];
    for (const e of texts) {
      if (e.closest('[data-state="disabled"],[aria-disabled="true"]')) continue;
      const bg = bgBehind(e, screen); if (!bg) continue;
      const c = parse(getComputedStyle(e).color); if (!c) continue;
      const ratio = contrast(over(c, bg), bg); const fs = parseFloat(getComputedStyle(e).fontSize);
      if (ratio < (fs >= 18 ? 3 : 4.5)) low.push(`«${own(e).slice(0, 20)}» ${ratio.toFixed(2)}:1 at ${fs}px`);
    }
    add('C2', low.length ? 'fail' : 'pass', low.slice(0, 5).join('; '));

    // C7 accent moments per area (a top-level component or pattern)
    const areas = [...screen.children].filter(visible);
    const heavy = [];
    for (const a of areas) {
      const acc = [a, ...a.querySelectorAll('*')].filter(e => visible(e) && !e.closest('.lv-plasma,.lv-glow,[data-background]')).filter(e => { const s = getComputedStyle(e); return isAccent(parse(s.backgroundColor)) || (own(e) && isAccent(parse(s.color))) || isAccent(parse(s.borderTopColor)) && parseFloat(s.borderTopWidth) > 0 || (e.tagName === 'circle' || e.tagName === 'path') && isAccent(parse(s.stroke)); });
      // one moment = one component instance (a chip, a bar, an arc, a button) inside the area
      const moment = e => { let r = e.closest('[class^="lv-"]:not(.lv-icon),[class*=" lv-"]:not(.lv-icon),[data-component]'); return r && r !== a && a.contains(r) ? r : (e.closest('svg') || e); };
      const roots = new Set(acc.filter(e => !e.closest('.lv-list-row [data-slot="icon"], .lv-list-row .lv-icon')).map(moment));
      if (roots.size > 1 && !a.matches('.lv-tab-bar, .lv-status-bar')) heavy.push(`${(a.className.baseVal ?? a.className) || a.tagName}: ${roots.size}`);
    }
    add('C7', heavy.length ? 'warn' : 'pass', heavy.slice(0, 4).join('; '));

    // I2 text on photos needs a shade
    const photos = all.filter(e => e.tagName === 'IMG' || /url\(/.test(getComputedStyle(e).backgroundImage));
    const unshaded = photos.filter(p => { const box = p.closest('[class^="lv-"],[data-pattern]') || p.parentElement; return texts.some(t => box.contains(t) || inter(t.getBoundingClientRect(), p.getBoundingClientRect(), 2)) && !box.querySelector('.lv-shade-hero,.lv-shade-card,.lv-scrim-photo') && !(box.parentElement && box.parentElement.querySelector(':scope > .lv-shade-hero, :scope > .lv-shade-card, :scope > .lv-scrim-photo')); });
    add('I2', unshaded.length ? 'fail' : 'pass', unshaded.length ? `${unshaded.length} photo(s) with text and no .lv-shade-*` : `${photos.length} photo(s)`);

    // K4 icons rendered
    const empty = [...screen.querySelectorAll('.lv-icon')].filter(e => !e.querySelector('svg'));
    add('K4', empty.length ? 'warn' : 'pass', empty.length ? `${empty.length} icon(s) not rendered: load components/luvion.js` : '');

    out.screens.push({ name, results: R });
  });
  probe.remove();
  if (!out.screens.length) out.error = 'no .lv-screen elements found: wrap every screen in <div class="lv-screen" data-name="…">';
  return out;
})()
