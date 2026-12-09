// NextFrame Studio website. No dependencies. Everything here is progressive: the site works without it.
(function () {
  "use strict";
  var root = document.documentElement;
  root.classList.remove("no-js");
  root.classList.add("js");
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)");
  var coarse = window.matchMedia("(pointer: coarse)").matches;

  // Owner review aid: ?ad-preview=1 shows where the advertising slot sits before AdSense is configured.
  if (/[?&]ad-preview=1\b/.test(location.search)) root.classList.add("ad-preview");

  // ---------------------------------------------------------------- mobile navigation
  var toggle = document.querySelector(".nav-toggle");
  var nav = document.getElementById("site-nav");
  if (toggle && nav) {
    var label = toggle.querySelector(".nav-toggle-text");
    var setOpen = function (open, focusToggle) {
      nav.classList.toggle("open", open);
      toggle.setAttribute("aria-expanded", String(open));
      document.body.classList.toggle("menu-open", open);
      if (label) label.textContent = open ? toggle.dataset.close : toggle.dataset.open;
      if (open) { var first = nav.querySelector("a"); if (first) first.focus({ preventScroll: true }); }
      else if (focusToggle) toggle.focus();
    };
    toggle.addEventListener("click", function () { setOpen(toggle.getAttribute("aria-expanded") !== "true"); });
    nav.addEventListener("click", function (e) { if (e.target.closest("a")) setOpen(false); });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && toggle.getAttribute("aria-expanded") === "true") setOpen(false, true);
      if (e.key === "Tab" && nav.classList.contains("open")) {
        var items = [toggle].concat([].slice.call(nav.querySelectorAll("a")));
        var i = items.indexOf(document.activeElement);
        if (e.shiftKey && i <= 0) { e.preventDefault(); items[items.length - 1].focus(); }
        else if (!e.shiftKey && i === items.length - 1) { e.preventDefault(); items[0].focus(); }
      }
    });
    window.matchMedia("(min-width: 1100px)").addEventListener("change", function (m) { if (m.matches) setOpen(false); });
  }

  // ---------------------------------------------------------------- reveal + lazy backgrounds
  var reveal = [].slice.call(document.querySelectorAll("[data-reveal]"));
  var lazyBgs = [].slice.call(document.querySelectorAll(".bg[data-lazy]"));
  if ("IntersectionObserver" in window) {
    var rio = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add("is-in"); rio.unobserve(en.target); } });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.08 });
    reveal.forEach(function (el) { rio.observe(el); });
    // Below-the-fold backgrounds load when their section comes within about one screen. The section is observed
    // (the .bg layer itself has no layout box of its own worth watching) and its .bg is flagged.
    var bio = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { en.target._bg.classList.add("is-near"); bio.unobserve(en.target); } });
    }, { rootMargin: "900px 0px" });
    lazyBgs.forEach(function (el) { var s = el.parentElement; s._bg = el; bio.observe(s); });
  } else {
    reveal.forEach(function (el) { el.classList.add("is-in"); });
    lazyBgs.forEach(function (el) { el.classList.add("is-near"); });
  }

  // ---------------------------------------------------------------- hero parallax (subtle, transform only)
  var heroBg = document.querySelector(".hero .bg, .page-hero .bg");
  if (heroBg && !reduce.matches) {
    var photo = heroBg.querySelector(".bg-photo"), scene = heroBg.querySelector(".bg-scene"), ticking = false;
    var onScroll = function () {
      if (ticking) return;
      ticking = true;
      requestAnimationFrame(function () {
        var y = Math.min(window.scrollY, 900);
        if (photo) photo.style.transform = "translate3d(0," + (y * 0.12).toFixed(1) + "px,0)";
        if (scene) scene.style.transform = "translate3d(0," + (y * 0.06).toFixed(1) + "px,0)";
        ticking = false;
      });
    };
    window.addEventListener("scroll", onScroll, { passive: true });
  }

  // ---------------------------------------------------------------- particles: slow drifting light motes
  [].forEach.call(document.querySelectorAll("canvas.particles"), function (canvas) {
    if (reduce.matches) return;
    var ctx = canvas.getContext("2d");
    if (!ctx) return;
    var dpr = Math.min(window.devicePixelRatio || 1, 1.5), w = 0, h = 0, motes = [], running = false, visible = true, raf;
    var colors = ["240,162,58", "154,242,255", "246,231,193", "59,214,240"];
    function size() {
      var r = canvas.getBoundingClientRect();
      w = r.width; h = r.height;
      canvas.width = Math.round(w * dpr); canvas.height = Math.round(h * dpr);
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      var n = Math.round(Math.min(70, (w * h) / (coarse ? 26000 : 17000)));
      motes = [];
      for (var i = 0; i < n; i++) motes.push({
        x: Math.random() * w, y: Math.random() * h, r: Math.random() * 1.6 + 0.4,
        vx: (Math.random() - 0.5) * 0.12, vy: -(Math.random() * 0.18 + 0.04),
        a: Math.random() * 0.5 + 0.2, c: colors[i % colors.length], t: Math.random() * 6.28
      });
    }
    function frame() {
      ctx.clearRect(0, 0, w, h);
      for (var i = 0; i < motes.length; i++) {
        var m = motes[i];
        m.x += m.vx; m.y += m.vy; m.t += 0.012;
        if (m.y < -6) { m.y = h + 6; m.x = Math.random() * w; }
        if (m.x < -6) m.x = w + 6; else if (m.x > w + 6) m.x = -6;
        var a = m.a * (0.65 + 0.35 * Math.sin(m.t));
        ctx.beginPath();
        ctx.fillStyle = "rgba(" + m.c + "," + a.toFixed(3) + ")";
        ctx.arc(m.x, m.y, m.r, 0, 6.2832);
        ctx.fill();
      }
      raf = requestAnimationFrame(frame);
    }
    function sync() {
      var should = visible && !document.hidden;
      if (should && !running) { running = true; raf = requestAnimationFrame(frame); }
      else if (!should && running) { running = false; cancelAnimationFrame(raf); }
    }
    size();
    var rt;
    window.addEventListener("resize", function () { clearTimeout(rt); rt = setTimeout(size, 150); });
    document.addEventListener("visibilitychange", sync);
    if ("IntersectionObserver" in window) {
      new IntersectionObserver(function (en) { visible = en[0].isIntersecting; sync(); }).observe(canvas);
    }
    sync();
  });

  // ---------------------------------------------------------------- glass sheen follows the pointer
  if (!coarse) {
    document.addEventListener("pointermove", function (e) {
      var g = e.target.closest && e.target.closest("[data-sheen]");
      if (!g) return;
      var r = g.getBoundingClientRect();
      g.style.setProperty("--mx", (e.clientX - r.left) + "px");
      g.style.setProperty("--my", (e.clientY - r.top) + "px");
    }, { passive: true });
  }

  // ---------------------------------------------------------------- AdSense (only when the Owner has configured it)
  var bands = document.querySelectorAll('.ad-band[data-ad-state="on"] ins.adsbygoogle');
  [].forEach.call(bands, function (slot) { try { (window.adsbygoogle = window.adsbygoogle || []).push({}); } catch (e) { /* ad blocked: the band hides itself */ } });

  // ---------------------------------------------------------------- contact form: composes an email, sends nothing itself
  var form = document.getElementById("enquiry");
  if (form) {
    var status = form.querySelector(".form-status");
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (!form.reportValidity()) return;
      var v = function (n) { var f = form.elements[n]; return f ? f.value.trim() : ""; };
      var lines = [
        form.dataset.lName + ": " + v("name"),
        form.dataset.lEmail + ": " + v("email"),
        v("company") ? form.dataset.lCompany + ": " + v("company") : "",
        form.dataset.lTopic + ": " + (form.elements.topic.options[form.elements.topic.selectedIndex] || {}).text,
        "",
        v("message")
      ].filter(function (l, i) { return l !== "" || i === 4; });
      var subject = form.dataset.subject + " — " + (v("company") || v("name"));
      var href = "mailto:" + form.dataset.to + "?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(lines.join("\n"));
      if (status) { status.classList.remove("error"); status.textContent = form.dataset.opening; }
      window.location.href = href;
    });
  }
})();
