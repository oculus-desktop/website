// Show "Open in Software" on desktop Linux only. Browsers don't say which distribution they run on,
// so the button also says it requires Oculus Desktop. Nothing is sent or stored.
(() => {
  const ua = navigator.userAgent;
  if (!/\bLinux\b/.test(ua) || /Android/.test(ua)) return;
  for (const el of document.querySelectorAll('.open-software')) el.hidden = false;
  for (const el of document.querySelectorAll('.needs-oculus')) el.hidden = true;
})();
