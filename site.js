/* Green Legacy Enterprises: hides switched-off services and runs the text-a-quote form. */
(function () {
  "use strict";
  var G = window.GL || {};
  var off = {};
  (G.services || []).forEach(function (s) { if (s.show === false) off[s.slug] = true; });
  function all(sel) { return Array.prototype.slice.call(document.querySelectorAll(sel)); }

  // Hide switched-off services everywhere
  all("[data-svc]").forEach(function (n) { if (off[n.getAttribute("data-svc")]) n.remove(); });
  all(".season").forEach(function (col) { if (!col.querySelector("li")) col.hidden = true; });
  var pageSvc = document.querySelector("[data-page-svc]");
  if (pageSvc && off[pageSvc.getAttribute("data-page-svc")]) {
    pageSvc.hidden = true;
    var o = document.querySelector("[data-off]"); if (o) o.hidden = false;
  }

  // Quote form: opens the visitor's messages app with the request typed out
  var form = document.querySelector("form[data-quote]");
  if (!form) return;
  var msg = form.querySelector(".form-msg");
  var pre = new URLSearchParams(location.search).get("service");
  if (pre) {
    var opt = form.querySelector('option[data-svc="' + pre + '"]');
    if (opt) opt.selected = true;
  }
  form.addEventListener("submit", function (e) {
    e.preventDefault();
    var bad = all("[required]").filter(function (f) { return !String(f.value).trim(); });
    all("[aria-invalid]").forEach(function (f) { f.removeAttribute("aria-invalid"); });
    if (bad.length) {
      bad.forEach(function (f) { f.setAttribute("aria-invalid", "true"); });
      msg.textContent = "Fill in the highlighted fields, then press the button again.";
      bad[0].focus();
      return;
    }
    var lines = ["Quote request from the website"];
    new FormData(form).forEach(function (v, k) { if (String(v).trim()) lines.push(k + ": " + v); });
    var num = String(G.phone || "").replace(/[^0-9]/g, "");
    var body = encodeURIComponent(lines.join("\n"));
    var sep = /iPhone|iPad|iPod|Mac/.test(navigator.userAgent) ? "&" : "?";
    location.href = "sms:" + num + sep + "body=" + body;
    msg.textContent = "Your messages app should open with the request typed out. Press Send there to finish. If nothing opened, call or text " + G.phone + ".";
  });
})();
