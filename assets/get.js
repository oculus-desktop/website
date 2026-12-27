// A /get/ page is a link to an app in Software: on desktop Linux, follow it straight away. Browsers don't say which
// distribution they run on, so the page stays, with its button and what it requires. Nothing is sent or stored.
(() => {
  const ua = navigator.userAgent;
  if (!/\bLinux\b/.test(ua) || /Android/.test(ua)) return;
  const link = document.getElementById('open');
  if (link) location.href = link.href;
})();
