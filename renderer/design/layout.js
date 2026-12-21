(() => {
  const menu = document.getElementById('chapter-menu');
  const desktop = matchMedia('(min-width: 960px)');
  const syncMenu = () => {menu.open = desktop.matches;};
  syncMenu();
  desktop.addEventListener('change', syncMenu);
  const links = [...menu.querySelectorAll('.toc a')];
  const byChapter = new Map(links.map(link => [link.hash.slice(1),link]));
  let selected;
  function select(id) {
    if (selected) selected.removeAttribute('aria-current');
    selected = byChapter.get(id);
    if (selected) selected.setAttribute('aria-current','location');
  }
  menu.addEventListener('click', event => {
    const link = event.target.closest('a');
    if (!link) return;
    select(link.hash.slice(1));
    if (!desktop.matches) menu.open = false;
  });
  if ('IntersectionObserver' in window) {
    const observer = new IntersectionObserver(entries => {
      for (const entry of entries) {
        if (entry.isIntersecting) select(entry.target.parentElement.id);
      }
    }, {rootMargin:'0px 0px -60% 0px'});
    document.querySelectorAll('section.chapter > h2').forEach(h => observer.observe(h));
  }
})();


// Reading checkpoint: independent of review marks and generated question archives.
(() => {
  const questions = Array.from(document.querySelectorAll('.question[data-review-key]'));
  if (!questions.length || document.getElementById('reading-navigation')) return;
  const key = 'goodnotes.MJbDtYQRseZYpHrdMvT74z.position.v1';
  const number = card => Number(card.querySelector('.number')?.textContent.trim());
  const byKey = saved => {
    if (!saved || typeof saved.key !== 'string' || !saved.key) return null;
    const exact = questions.filter(card => card.dataset.reviewKey === saved.key);
    if (exact.length) return exact.length === 1 ? exact[0] : null;
    const former = questions.filter(card => card.dataset.formerKey === saved.key);
    return former.length === 1 ? former[0] : null;
  };
  let saved = null, storageAvailable = true;
  try {
    saved = JSON.parse(localStorage.getItem(key) || 'null');
  } catch { storageAvailable = false; }
  const style = document.createElement('style');
  style.textContent = '#reading-navigation{position:fixed;right:max(12px,env(safe-area-inset-right));bottom:calc(12px + env(safe-area-inset-bottom,0px));z-index:8;max-width:calc(100vw - 24px);font-family:var(--sans);font-size:13px;line-height:1.5;color:var(--ink)}#reading-navigation .reading-actions{display:flex;justify-content:flex-end;gap:6px}#reading-navigation button{min-height:44px;padding:8px 12px;border:1px solid #aebebd;border-radius:8px;background:#fffefa;color:#243c50;box-shadow:0 3px 12px #172b441c;font-weight:600}#reading-navigation #reading-resume{background:var(--night,#172b44);color:white;border-color:var(--night,#172b44)}#reading-navigation #reading-resume:disabled{background:#edf0ec;color:#60717a;border-color:#c4ceca;box-shadow:none;cursor:default}#reading-jump-panel{width:min(300px,calc(100vw - 24px));margin-bottom:8px;margin-left:auto;padding:13px;border:1px solid #c4ceca;border-radius:10px;background:#fffefa;box-shadow:0 5px 22px #172b4420}#reading-jump-panel label{display:block;font-weight:650;margin-bottom:8px}#reading-jump-panel .jump-fields{display:flex;gap:6px;align-items:center}#reading-jump-panel select,#reading-jump-panel input{min-width:0;width:auto;min-height:44px;padding:7px 8px}#reading-jump-panel input{flex:1;width:64px;font-size:16px}#reading-jump-panel button{box-shadow:none}#reading-jump-panel p{margin:8px 0 0;color:#53657a;font-size:12px}#reading-navigation .reading-status{max-width:280px;margin:0 0 6px auto;padding:7px 10px;border-radius:7px;background:#fffefa;border:1px solid #c4ceca;color:#53657a}#reading-navigation [hidden]{display:none!important}footer.wrap{padding-bottom:62px}@media print{#reading-navigation{display:none!important}footer.wrap{padding-bottom:0}}';
  style.textContent += `@media screen and (max-width:959px){
    html{overflow:hidden;height:100%}
    body{height:calc(100vh - 64px - env(safe-area-inset-bottom,0px));height:calc(100dvh - 64px - env(safe-area-inset-bottom,0px));overflow-y:auto;scroll-padding-block:16px}
    #reading-navigation{bottom:calc(10px + env(safe-area-inset-bottom,0px));font-size:14px}
    #reading-navigation button{padding-inline:10px}
    #reading-jump-panel{max-height:calc(100dvh - 90px);overflow:auto}
    footer.wrap{padding-bottom:20px}
  }`;
  document.head.append(style);
  const nav = document.createElement('nav');
  nav.id = 'reading-navigation';
  nav.setAttribute('aria-label','阅读位置与快速跳转');
  nav.innerHTML = '<p class="reading-status" role="status" hidden></p><form id="reading-jump-panel" hidden><label for="reading-jump-value">快速跳转</label><div class="jump-fields"><select id="reading-jump-type" aria-label="跳转类型"><option value="question">题号</option><option value="page">笔记页码</option></select><input id="reading-jump-value" type="number" inputmode="numeric" min="1" step="1" required placeholder="题号" aria-label="题号或笔记页码"><button type="submit">前往</button></div><p id="reading-jump-hint">输入当前题库的题号。</p></form><div class="reading-actions"><button id="reading-resume" type="button">上次看到</button><button id="reading-jump" type="button" aria-expanded="false" aria-controls="reading-jump-panel">跳转</button></div>';
  document.body.append(nav);
  const resume = nav.querySelector('#reading-resume');
  const jump = nav.querySelector('#reading-jump');
  const panel = nav.querySelector('#reading-jump-panel');
  const type = nav.querySelector('#reading-jump-type');
  const input = nav.querySelector('#reading-jump-value');
  const hint = nav.querySelector('#reading-jump-hint');
  const status = nav.querySelector('.reading-status');
  let statusTimer, captureTimer, alignmentTimers = [], locked = false, ready = false, dirty = false;
  const active = new Set();
  const announce = message => {
    status.textContent = message;
    status.hidden = false;
    clearTimeout(statusTimer);
    statusTimer = setTimeout(() => { status.hidden = true; }, 4600);
  };
  function paint() {
    const card = byKey(saved);
    resume.textContent = card ? '上次看到 · 第' + number(card) + '题' : '上次看到';
    resume.disabled = !saved;
    resume.title = card ? '返回上次阅读的第 ' + number(card) + ' 题' :
      saved ? '上次题目可能已调整' : '开始阅读后自动保存位置';
  }
  function save(card) {
    if (!card || !card.dataset.reviewKey) return;
    const next = {key:card.dataset.reviewKey, number:number(card), page:Number(card.dataset.page)};
    if (saved?.key === next.key && saved.number === next.number && saved.page === next.page) return;
    saved = next;
    try { localStorage.setItem(key, JSON.stringify(saved)); }
    catch {
      if (storageAvailable) announce('浏览器禁止保存阅读位置，本次会话仍可跳转。');
      storageAvailable = false;
    }
    paint();
  }
  function visibleCard() {
    const reading = document.querySelector('.reading');
    if (!reading) return null;
    const bounds = reading.getBoundingClientRect();
    const x = Math.max(1, Math.min(innerWidth - 2, (bounds.left + bounds.right) / 2));
    for (const fraction of [.24,.36,.5,.65,.78,.12]) {
      const hit = document.elementFromPoint(x, Math.round(innerHeight * fraction))?.closest('.question');
      if (hit && !hit.hidden) return hit;
    }
    const line = innerHeight * .24;
    let best = null, distance = Infinity;
    for (const card of active) {
      if (card.hidden || card.parentElement.hidden) continue;
      const rect = card.getBoundingClientRect();
      if (rect.bottom <= 0 || rect.top >= innerHeight) continue;
      const d = Math.max(rect.top - line, line - rect.bottom, 0);
      if (d < distance) { best = card; distance = d; }
    }
    return best;
  }
  if ('IntersectionObserver' in window) {
    const observer = new IntersectionObserver(entries => {
      for (const entry of entries) {
        if (entry.isIntersecting) active.add(entry.target);
        else active.delete(entry.target);
      }
    });
    questions.forEach(card => observer.observe(card));
  }
  function flush() {
    if (!ready || locked || !dirty || !panel.hidden) return;
    dirty = false;
    save(visibleCard());
  }
  function trackScroll() {
    if (!ready || locked || !panel.hidden) return;
    dirty = true;
    clearTimeout(captureTimer);
    captureTimer = setTimeout(flush, 160);
  }
  window.addEventListener('scroll', trackScroll, {passive:true});
  document.body.addEventListener('scroll', trackScroll, {passive:true});
  window.addEventListener('pagehide', flush);
  document.addEventListener('visibilitychange', () => { if (document.hidden) flush(); });
  function cancelAlignment() {
    alignmentTimers.forEach(clearTimeout);
    alignmentTimers = [];
    locked = false;
  }
  // Don't let a programmatic scroll or lazy-loading intermediate position overwrite the checkpoint.
  window.addEventListener('wheel', cancelAlignment, {passive:true});
  window.addEventListener('touchstart', cancelAlignment, {passive:true});
  document.addEventListener('keydown', e => {
    if (['ArrowUp','ArrowDown','PageUp','PageDown','Home','End',' '].includes(e.key)) cancelAlignment();
  });
  document.addEventListener('pointerdown', e => {
    if (nav.contains(e.target)) return;
    cancelAlignment();
    const card = e.target.closest('.question');
    if (card && !card.hidden) save(card);
  });
  function reveal(card, manual = false) {
    if (!card) return;
    cancelAlignment();
    clearTimeout(captureTimer);
    dirty = false;
    locked = true;
    if (card.hidden || card.parentElement.hidden) {
      reviewMode.value = 'all';
      arrangeReview();
      resetFilters();
    }
    // Remove stale anchors so a subsequent ordinary reload resumes the new position.
    if (manual && location.hash) {
      try { history.replaceState(history.state, '', location.pathname + location.search); } catch {}
    }
    function align() { card.scrollIntoView({block:'start',behavior:'instant'}); }
    align();
    if (manual) {
      card.tabIndex = -1;
      card.focus({preventScroll:true});
    }
    save(card);
    // Give the lazy question packs and initial layout a chance to settle.
    alignmentTimers = [
      setTimeout(align, 180),
      setTimeout(align, 650),
      setTimeout(() => { locked = false; alignmentTimers = []; }, 950)
    ];
  }
  function togglePanel(open) {
    panel.hidden = !open;
    jump.setAttribute('aria-expanded',String(open));
    if (open) input.focus();
  }
  function updateHint() {
    const isPage = type.value === 'page';
    const maximum = isPage ? Number(document.querySelector('#page-filter')?.max) :
      Math.max(...questions.map(number).filter(Number.isFinite));
    if (Number.isFinite(maximum) && maximum > 0) input.max = String(maximum);
    else input.removeAttribute('max');
    input.placeholder = isPage ? '页码' : '题号';
    hint.textContent = isPage ? '定位到该原笔记页的第一道题。' : '输入当前题库的题号。';
  }
  jump.addEventListener('click', () => togglePanel(panel.hidden));
  resume.addEventListener('click', () => {
    togglePanel(false);
    const card = byKey(saved);
    if (card) reveal(card, true);
    else announce('上次题目已调整或删除，请按题号或原笔记页码重新定位。');
  });
  type.addEventListener('change', () => {input.value = ''; updateHint();});
  panel.addEventListener('submit', event => {
    event.preventDefault();
    const n = Number(input.value);
    if (!Number.isSafeInteger(n) || n < 1) return;
    const card = type.value === 'question' ?
      questions.find(q => number(q) === n) :
      questions.find(q => (q.dataset.pages || '').split(/\s+/).includes(String(n)));
    if (!card) {
      hint.textContent = type.value === 'page' ? '该笔记页没有对应题目，请试试其他页码。' : '没有找到该题号。';
      return;
    }
    togglePanel(false);
    reveal(card, true);
  });
  document.addEventListener('keydown', e => {
    if (e.key === 'Escape' && !panel.hidden) { togglePanel(false); jump.focus(); }
  });
  document.addEventListener('pointerdown', e => {
    if (!panel.hidden && !nav.contains(e.target)) togglePanel(false);
  });
  document.addEventListener('click', e => {
    const link = e.target.closest?.('a[href="#top"]');
    if (!link) return;
    clearTimeout(captureTimer);
    dirty = false;
    alignmentTimers.forEach(clearTimeout);
    alignmentTimers = [];
    locked = true;
  }, true);
  window.addEventListener('hashchange', () => {
    cancelAlignment();
    clearTimeout(captureTimer);
    dirty = false;
    const target = document.getElementById(location.hash.slice(1));
    if (target?.matches('.question')) {
      locked = false;
      save(target);
    } else if (location.hash === '#top') {
      const card = byKey(saved);
      if (card) reveal(card, true);
      else locked = true;
    } else {
      // Non-question anchors such as #top are temporary view changes. Keep capture
      // paused until the reader deliberately scrolls, taps, or presses a navigation key.
      locked = true;
      alignmentTimers = [];
    }
  });
  updateHint();
  paint();
  // Reload resumes the latest checkpoint. A deliberate new deep link takes precedence.
  if ('scrollRestoration' in history) history.scrollRestoration = 'manual';
  requestAnimationFrame(() => requestAnimationFrame(() => {
    ready = true;
    const reload = performance.getEntriesByType?.('navigation')?.[0]?.type === 'reload';
    const card = byKey(saved);
    if (location.hash === '#top' && card) reveal(card, true);
    else if ((!location.hash || reload) && card) reveal(card);
    else if (location.hash) {
      const linked = document.getElementById(location.hash.slice(1));
      if (linked?.matches('.question')) save(linked);
    } else if (saved && !card) announce('上次题目可能已调整，请使用快速跳转重新定位。');
    if (!storageAvailable) announce('浏览器可能不允许保存阅读位置。');
  }));
})();
