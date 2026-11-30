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