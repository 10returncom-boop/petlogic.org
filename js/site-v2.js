/* ============================================================
   PetLogic v2 — 互動層
   閱讀進度、Header 狀態、本頁目錄側欄、進場動效、回到頂端
   ============================================================ */
(function () {
  "use strict";

  /* ---------- 閱讀進度條 ---------- */
  var bar = document.createElement("div");
  bar.className = "ph-progress";
  document.body.appendChild(bar);

  var header = document.getElementById("phHeader");
  var topBtn = document.createElement("button");
  topBtn.className = "ph-top";
  topBtn.type = "button";
  topBtn.setAttribute("aria-label", "回到頂端");
  topBtn.innerHTML = "↑";
  document.body.appendChild(topBtn);
  topBtn.addEventListener("click", function () {
    window.scrollTo({ top: 0, behavior: "smooth" });
  });

  function onScroll() {
    var h = document.documentElement;
    var max = h.scrollHeight - h.clientHeight;
    var y = window.pageYOffset || h.scrollTop;
    bar.style.width = (max > 0 ? Math.min(100, (y / max) * 100) : 0) + "%";
    if (header) header.classList.toggle("is-stuck", y > 12);
    topBtn.classList.toggle("is-on", y > 640);
    paintRail(y);
  }
  window.addEventListener("scroll", onScroll, { passive: true });

  /* ---------- 本頁目錄側欄 ---------- */
  var scope = document.querySelector(".post-content") || document.querySelector(".article-content");
  var rail = null, heads = [], railLinks = [];

  if (scope) {
    heads = Array.prototype.slice.call(scope.querySelectorAll("h2")).filter(function (h) {
      return h.textContent.trim().length > 1 && !/延伸閱讀|常見問題/.test(h.textContent);
    });
    if (heads.length >= 3) {
      rail = document.createElement("aside");
      rail.className = "ph-rail";
      rail.setAttribute("aria-label", "本頁目錄");
      var t = document.createElement("h4");
      t.textContent = "本篇目錄";
      rail.appendChild(t);

      heads.forEach(function (h, i) {
        if (!h.id) h.id = "sec-" + (i + 1);
        var a = document.createElement("a");
        a.href = "#" + h.id;
        a.textContent = h.textContent.replace(/^[^\u4e00-\u9fa5A-Za-z0-9]+/, "").trim();
        a.addEventListener("click", function (e) {
          e.preventDefault();
          var top = h.getBoundingClientRect().top + window.pageYOffset - 92;
          window.scrollTo({ top: top, behavior: "smooth" });
          history.replaceState(null, "", "#" + h.id);
        });
        rail.appendChild(a);
        railLinks.push(a);
      });

      var f = document.createElement("div");
      f.className = "ph-rail-foot";
      f.innerHTML = "☰ 全站分類在左下角";
      rail.appendChild(f);
      document.body.appendChild(rail);
    }
  }

  function paintRail() {
    if (!rail) return;
    var y = window.pageYOffset;
    var show = y > 420;
    rail.classList.toggle("is-on", show);
    var act = -1;
    for (var i = 0; i < heads.length; i++) {
      if (heads[i].getBoundingClientRect().top <= 130) act = i;
    }
    railLinks.forEach(function (a, i) { a.classList.toggle("is-active", i === act); });
  }

  /* ---------- 進場動效 ---------- */
  var reveal = document.querySelectorAll("[data-reveal]");
  if ("IntersectionObserver" in window && reveal.length) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) {
          en.target.classList.add("in");
          io.unobserve(en.target);
        }
      });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.06 });
    Array.prototype.forEach.call(reveal, function (n) {
      n.classList.add("hp-reveal");
      io.observe(n);
    });
  }

  onScroll();

  /* ---------- 橘色漣漪：每一個可點擊動作都有 ---------- */
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var HIT = 'a,button,[role="button"],.ph-chip,.ph-mega-card,.ph-hot-item,.hp-cat,.hp-row,.hp-feat,.hp-more,input[type="submit"],summary';

  function ripple(e) {
    if (reduce) return;
    var host = e.target && e.target.closest ? e.target.closest(HIT) : null;
    if (!host) return;
    if (host.hasAttribute("disabled") || host.getAttribute("aria-disabled") === "true") return;

    var r = host.getBoundingClientRect();
    if (!r.width || !r.height) return;

    var cs = window.getComputedStyle(host);
    if (cs.position === "static") host.classList.add("rip-host");

    var size = Math.max(r.width, r.height) * 2.1;
    var x = (e.clientX || (r.left + r.width / 2)) - r.left;
    var y = (e.clientY || (r.top + r.height / 2)) - r.top;

    var sp = document.createElement("span");
    sp.className = "rip";
    sp.style.width = sp.style.height = size + "px";
    sp.style.left = (x - size / 2) + "px";
    sp.style.top = (y - size / 2) + "px";
    host.appendChild(sp);
    window.setTimeout(function () {
      if (sp.parentNode) sp.parentNode.removeChild(sp);
    }, 720);
  }

  document.addEventListener("pointerdown", ripple, { passive: true });
  /* 鍵盤操作（Enter/空白）也給一次中央漣漪 */
  document.addEventListener("keydown", function (e) {
    if (e.key !== "Enter" && e.key !== " ") return;
    var host = e.target && e.target.closest ? e.target.closest(HIT) : null;
    if (!host) return;
    ripple({ target: host, clientX: 0, clientY: 0 });
  });
})();

/* ============================================================
   v7：手機 dropdown 選單（≤900px）
   ============================================================ */
(function () {
  var btn = document.getElementById("phMnavBtn");
  var panel = document.getElementById("phMnav");
  if (!btn || !panel) return;

  function setOpen(open) {
    panel.classList.toggle("is-open", open);
    btn.setAttribute("aria-expanded", open ? "true" : "false");
  }
  btn.addEventListener("click", function (e) {
    e.stopPropagation();
    setOpen(!panel.classList.contains("is-open"));
  });
  panel.addEventListener("click", function (e) {
    if (e.target.closest("a")) setOpen(false);
  });
  document.addEventListener("click", function (e) {
    if (!e.target.closest(".ph-header")) setOpen(false);
  });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape") setOpen(false);
  });
  window.addEventListener("resize", function () {
    if (window.innerWidth > 900) setOpen(false);
  });
})();
