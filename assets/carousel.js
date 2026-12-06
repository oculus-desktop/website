(function () {
  var root = document.getElementById("apps");
  if (!root) return;
  var slides = Array.prototype.slice.call(root.querySelectorAll(".slide"));
  if (slides.length < 2) return;
  var list = document.createElement("div");
  list.className = "tabs"; list.setAttribute("role", "tablist"); list.setAttribute("aria-label", "Default apps");
  var tabs = slides.map(function (s, i) {
    var b = document.createElement("button");
    b.type = "button"; b.setAttribute("role", "tab"); b.id = "tab-" + s.id;
    b.setAttribute("aria-controls", s.id);
    var im = document.createElement("img"); im.src = s.getAttribute("data-icon"); im.alt = ""; im.width = 48; im.height = 48;
    var t = document.createElement("span"); t.textContent = s.getAttribute("data-name");
    b.appendChild(im); b.appendChild(t);
    b.addEventListener("click", function () { show(i, false); });
    b.addEventListener("keydown", function (e) {
      var n = { ArrowRight: i + 1, ArrowLeft: i - 1, Home: 0, End: slides.length - 1 }[e.key];
      if (n === undefined) return;
      e.preventDefault(); show((n + slides.length) % slides.length, true);
    });
    s.setAttribute("role", "tabpanel"); s.setAttribute("aria-labelledby", b.id);
    list.appendChild(b); return b;
  });
  root.querySelector(".slides").before(list);
  root.classList.add("js");
  function show(n, focus) {
    slides.forEach(function (s, i) {
      s.hidden = i !== n;
      tabs[i].setAttribute("aria-selected", i === n ? "true" : "false");
      tabs[i].tabIndex = i === n ? 0 : -1;
    });
    if (focus) tabs[n].focus();
  }
  var start = 0;
  if (location.hash) slides.forEach(function (s, i) { if ("#" + s.id === location.hash) start = i; });
  show(start, false);
})();
