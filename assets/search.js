(function () {
  var box = document.getElementById("site-search");
  if (!box) return;
  var input = box.querySelector("input"), out = box.querySelector("ul"), status = box.querySelector("[role=status]");
  var index = null;
  function load() {
    if (index) return Promise.resolve(index);
    return fetch("/search-index.json").then(function (r) { return r.json(); }).then(function (j) { index = j; return j; });
  }
  function esc(s) { return s.replace(/[&<>"]/g, function (c) { return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]; }); }
  function snippet(text, terms) {
    var low = text.toLowerCase(), at = -1;
    for (var i = 0; i < terms.length && at < 0; i++) at = low.indexOf(terms[i]);
    if (at < 0) return "";
    var s = Math.max(0, at - 50);
    return (s ? "…" : "") + text.slice(s, s + 150) + "…";
  }
  function run() {
    var q = input.value.toLowerCase().trim();
    out.innerHTML = ""; status.textContent = "";
    if (q.length < 2) return;
    var terms = q.split(/\s+/);
    load().then(function (idx) {
      var hits = [];
      idx.forEach(function (p) {
        var title = p.t.toLowerCase(), desc = p.d.toLowerCase(), body = (p.d + " " + p.x).toLowerCase(), score = 0, ok = true;
        terms.forEach(function (t) {
          var inT = title.indexOf(t) >= 0, inD = desc.indexOf(t) >= 0, n = body.split(t).length - 1;
          if (!inT && !n) ok = false;
          score += (inT ? 20 : 0) + (inD ? 8 : 0) + Math.min(n, 8);
        });
        var phrase = terms.length > 1 ? terms.join(" ") : "";
        if (phrase && body.indexOf(phrase) >= 0) score += 12 + Math.min(body.split(phrase).length - 1, 6);
        if (ok) hits.push({ p: p, s: score });
      });
      hits.sort(function (a, b) { return b.s - a.s; });
      hits = hits.slice(0, 8);
      out.innerHTML = hits.map(function (h) {
        return '<li><a href="' + h.p.u + '">' + esc(h.p.t) + '</a><span>' + esc(snippet(h.p.d + " " + h.p.x, terms)) + '</span></li>';
      }).join("");
      status.textContent = hits.length ? hits.length + " result" + (hits.length > 1 ? "s" : "") : "No results for “" + q + "”";
    });
  }
  input.addEventListener("input", run);
  box.classList.add("on");
})();
