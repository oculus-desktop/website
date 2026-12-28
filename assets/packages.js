// Filter each long package list by text.
(() => {
  for (const box of document.querySelectorAll('details.pkgs')) {
    const label = box.querySelector('.pkgfilter');
    if (!label) continue;
    const items = [...box.querySelectorAll('.pkglist > li')];
    label.hidden = false;
    label.querySelector('input').addEventListener('input', e => {
      const words = e.target.value.toLowerCase().split(/\s+/).filter(Boolean);
      for (const li of items) li.hidden = !words.every(w => li.textContent.toLowerCase().includes(w));
    });
  }
})();
