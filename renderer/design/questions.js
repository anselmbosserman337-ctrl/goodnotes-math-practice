(() => {
  const packs = new Map();
  const nearby = new Set();
  const openDetails = new WeakMap();

  function readPack(url) {
    if (!packs.has(url)) {
      const request = new Promise((resolve, reject) => {
        const script = document.createElement('script');
        script.src = url;
        script.onload = () => {
          const questions = script.questions;
          script.remove();
          if (questions) resolve(questions);
          else reject(new Error('Missing question data'));
        };
        script.onerror = () => {
          script.remove();
          reject(new Error('Question download failed'));
        };
        document.head.appendChild(script);
      }).catch(error => {
        packs.delete(url);
        throw error;
      });
      packs.set(url, request);
    }
    return packs.get(url);
  }

  async function show(card, manual = false) {
    const body = card.querySelector('.question-body');
    if (body.dataset.state === 'ready' || body.dataset.state === 'loading') return;
    body.dataset.state = 'loading';
    const button = body.querySelector('button');
    button.textContent = '正在加载题目…';
    try {
      const pack = await readPack(body.dataset.pack);
      if (!manual && !nearby.has(card)) {
        body.dataset.state = '';
        button.textContent = '加载题目';
        return;
      }
      if (!pack[card.id]) throw new Error('Missing question');
      body.innerHTML = pack[card.id];
      for (const index of openDetails.get(card) || []) {
        body.querySelectorAll('details')[index].open = true;
      }
      body.style.minHeight = '';
      body.dataset.state = 'ready';
    } catch {
      body.dataset.state = 'error';
      button.textContent = '题目加载失败，点此重试';
    }
  }

  function release(card) {
    const body = card.querySelector('.question-body');
    if (body.dataset.state !== 'ready' || body.contains(document.activeElement)) return;
    const height = body.getBoundingClientRect().height;
    if (height) body.style.minHeight = height + 'px';
    openDetails.set(card, Array.from(body.querySelectorAll('details')).flatMap((d, i) => d.open ? [i] : []));
    body.innerHTML = '<button type="button" class="load-question">加载题目</button>';
    body.dataset.state = '';
  }

  document.addEventListener('click', event => {
    const button = event.target.closest('.load-question');
    if (button) show(button.closest('.question'), true);
  });
  if ('IntersectionObserver' in window) {
    const observer = new IntersectionObserver(entries => {
      for (const entry of entries) {
        const card = entry.target;
        if (entry.isIntersecting) {
          nearby.add(card);
          show(card);
        } else {
          nearby.delete(card);
          release(card);
        }
      }
    }, {rootMargin: '1000px 0px'});
    document.querySelectorAll('.question-body').forEach(body => observer.observe(body.parentElement));
  }
})();
