// Filter the App Catalog list by text and category.
(() => {
  const form = document.querySelector('.catalog .filter');
  const q = document.getElementById('q');
  const cat = document.getElementById('cat');
  const items = [...document.querySelectorAll('.catgrid > li')];
  const count = document.getElementById('count');
  const none = document.getElementById('none');
  const apply = () => {
    const words = q.value.toLowerCase().split(/\s+/).filter(Boolean);
    let shown = 0;
    for (const li of items) {
      const text = li.dataset.text.toLowerCase();
      li.hidden = (cat.value && li.dataset.cat !== cat.value) || !words.every(w => text.includes(w));
      if (!li.hidden) shown++;
    }
    count.textContent = shown + (shown === 1 ? ' app' : ' apps');
    none.hidden = shown > 0;
  };
  form.hidden = false;
  form.addEventListener('submit', e => e.preventDefault());
  q.addEventListener('input', apply);
  cat.addEventListener('change', apply);
  apply();
})();
