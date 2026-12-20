/* ============================================================
   PetLogic v2 — 導覽引擎（Mega Panel / 分類 chips / 分類目錄 Drawer）
   資料驅動、單檔注入；不改動任何既有網址與檔案結構。
   分類架構：大類（100/200/…）→ 主題群（110/120/…）→ 文章
   ============================================================ */
(function () {
  "use strict";
  if (window.__plNavLoaded) return;
  window.__plNavLoaded = true;

  var DATA = /*__DATA__*/;

  /* ---------- 路徑推算（相容 https 與本機 file://） ---------- */
  var self = document.currentScript;
  if (!self) {
    var all = document.getElementsByTagName("script");
    for (var i = 0; i < all.length; i++) {
      if (all[i].src && all[i].src.indexOf("megamenu.js") > -1) { self = all[i]; break; }
    }
  }
  var ROOT = self ? self.src.replace(/js\/megamenu\.js.*$/, "") : "../";
  var current = (location.pathname.split("/").pop() || "index.html").toLowerCase();

  function el(tag, cls, html) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (html != null) e.innerHTML = html;
    return e;
  }
  function esc(s) {
    return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
  }
  function count(cat) {
    var n = 0;
    cat.groups.forEach(function (g) { n += g.posts.length; });
    return n;
  }

  /* ============================================================
     1. Mega Panel
     ============================================================ */
  var mega = document.getElementById("phMega");
  if (mega) {
    var cards = DATA.map(function (cat) {
      var tags = cat.groups.slice(0, 3).map(function (g) {
        return "<span>" + esc(g.name) + "</span>";
      }).join("");
      return '<a class="ph-mega-card" href="' + ROOT + cat.page + '">' +
        '<span class="mc-ic">' + cat.icon + '</span>' +
        '<span class="mc-n">' + esc(cat.name) + '</span>' +
        '<span class="mc-d">' + count(cat) + ' 篇文章 · ' + cat.groups.length + ' 個主題群</span>' +
        '<span class="mc-g">' + tags + '</span>' +
        '</a>';
    }).join("");

    mega.innerHTML =
      '<div class="ph-panel-head"><h3>十大專欄<span>10 CATEGORIES</span></h3>' +
      '<a href="' + ROOT + 'blog.html">文章總覽 →</a></div>' +
      '<div class="ph-mega-grid">' + cards + '</div>' +
      '<div class="ph-mega-foot">' +
        '<a href="' + ROOT + 'blog.html">📚 全部文章</a>' +
        '<a href="' + ROOT + 'blog.html#all-posts">🗂️ 分類索引</a>' +
        '<a href="' + ROOT + 'rss.xml">📡 RSS 訂閱</a>' +
        '<a href="' + ROOT + 'index.html#about">🔬 編輯方法</a>' +
      '</div>';
  }

  /* ============================================================
     2. 分類 chips
     ============================================================ */
  var chips = document.getElementById("phChips");
  if (chips) {
    var html = '<a class="ph-chip" href="' + ROOT + 'blog.html">✨ 全部</a>';
    DATA.forEach(function (cat) {
      var on = current === String(cat.page).toLowerCase() ? " on" : "";
      html += '<a class="ph-chip' + on + '" href="' + ROOT + cat.page + '">' +
        cat.icon + " " + esc(cat.name) + "</a>";
    });
    chips.innerHTML = html;
  }

  /* ============================================================
     3. 熱門面板
     ============================================================ */
  var HOT = [
    { t: "把貓咪單獨留在家 8 小時：攝影機拍到的 6 個意外行為", h: "posts/post-001.html" },
    { t: "市售 10 款貓糧成分實測：標榜無穀卻檢出穀物", h: "posts/post-004.html" },
    { t: "市售 8 款貓砂除臭力對比：活性碳、沸石、酵素誰有效", h: "posts/post-010.html" },
    { t: "響片 vs 口語標記：12 隻狗的學習速度對比實驗", h: "posts/post-003.html" },
    { t: "貓咪呼嚕聲的頻率實測：25-150 Hz 代表什麼", h: "posts/post-002.html" },
    { t: "貓咪不愛喝水怎麼辦：濕食比例、飲水點與流動水實測", h: "posts/post-033.html" },
    { t: "寵物公園設計學：多數狗公園其實對狗不友善", h: "posts/post-008.html" },
    { t: "2026 最值得買的 10 樣寵物好物（不業配版）", h: "posts/post-011.html" },
    { t: "從神廟到沙發：貓咪如何用 4000 年征服人類家庭", h: "posts/post-009.html" },
    { t: "台灣每 3 戶就有 1 戶養寵物，錢花在這 5 個地方", h: "posts/pet-economy-outlook.html" }
  ];
  var hot = document.getElementById("phHot");
  if (hot) {
    hot.innerHTML =
      '<div class="ph-panel-head"><h3>讀者最常點開<span>TOP 10</span></h3>' +
      '<a href="' + ROOT + 'blog.html">看全部 →</a></div>' +
      '<div class="ph-hot-grid">' +
      HOT.map(function (it, i) {
        return '<a class="ph-hot-item" href="' + ROOT + it.h + '">' +
          '<span class="n">' + (i + 1) + '</span><span class="t">' + esc(it.t) + "</span></a>";
      }).join("") +
      "</div>";
  }

  /* ---------- 面板開關 ---------- */
  var panels = [
    { btn: document.getElementById("phMegaBtn"), panel: mega },
    { btn: document.getElementById("phHotBtn"), panel: hot }
  ].filter(function (p) { return p.btn && p.panel; });

  function closeAll(except) {
    panels.forEach(function (p) {
      if (p.panel === except) return;
      p.panel.classList.remove("is-open");
      p.panel.hidden = true;
      p.btn.setAttribute("aria-expanded", "false");
    });
  }
  function openPanel(p) {
    closeAll(p.panel);
    p.panel.hidden = false;
    p.panel.classList.add("is-open");
    p.btn.setAttribute("aria-expanded", "true");
  }
  function togglePanel(p) {
    if (p.panel.classList.contains("is-open")) {
      p.panel.classList.remove("is-open");
      p.btn.setAttribute("aria-expanded", "false");
      window.setTimeout(function () { if (!p.panel.classList.contains("is-open")) p.panel.hidden = true; }, 260);
    } else { openPanel(p); }
  }
  panels.forEach(function (p) {
    p.btn.addEventListener("click", function (e) { e.stopPropagation(); togglePanel(p); });
    if (window.matchMedia("(hover:hover) and (min-width:901px)").matches) {
      p.btn.addEventListener("mouseenter", function () { openPanel(p); });
      p.panel.addEventListener("mouseleave", function () {
        p.panel.classList.remove("is-open");
        p.btn.setAttribute("aria-expanded", "false");
        window.setTimeout(function () { if (!p.panel.classList.contains("is-open")) p.panel.hidden = true; }, 260);
      });
    }
  });
  document.addEventListener("click", function (e) {
    if (!panels.length) return;
    var inBar = e.target.closest(".ph-header");
    if (!inBar) closeAll(null);
  });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape") closeAll(null);
  });

  /* ============================================================
     4. 分類目錄 Drawer
     ============================================================ */
  var toggle = el("button", "pl-nav-toggle", '<span class="pl-ico">☰</span><span>分類目錄</span>');
  toggle.type = "button";
  toggle.setAttribute("aria-controls", "plNav");
  toggle.setAttribute("aria-expanded", "false");

  var overlay = el("div", "pl-nav-overlay");
  var nav = el("nav", "pl-nav");
  nav.id = "plNav";
  nav.setAttribute("aria-label", "文章分類目錄");

  nav.appendChild(el("div", "pl-nav-head",
    '<h2>📚 文章分類目錄</h2>' +
    '<p>十大專欄 · 依主題逐篇展開</p>' +
    '<button class="pl-nav-close" type="button" aria-label="關閉分類目錄">✕</button>'));

  var searchWrap = el("div", "pl-nav-search");
  var input = document.createElement("input");
  input.type = "search";
  input.placeholder = "搜尋文章標題或主題…";
  input.setAttribute("aria-label", "搜尋文章");
  searchWrap.appendChild(input);
  nav.appendChild(searchWrap);

  var body = el("div", "pl-nav-body");
  nav.appendChild(body);

  var foot = el("div", "pl-nav-foot",
    '<a href="' + ROOT + 'blog.html">全部文章</a>' +
    '<a href="' + ROOT + 'sitemap.xml">網站地圖</a>' +
    '<a href="' + ROOT + 'rss.xml">RSS</a>' +
    '<a href="' + ROOT + 'index.html">回首頁</a>');
  nav.appendChild(foot);

  var openState = {};
  try { openState = JSON.parse(sessionStorage.getItem("plNavOpen") || "{}") || {}; } catch (e) { openState = {}; }

  DATA.forEach(function (cat) {
    var grp = el("div", "pl-grp");
    if (openState[cat.code]) grp.classList.add("open");

    var btn = el("button", "pl-grp-btn",
      '<span class="pl-icon">' + cat.icon + '</span>' +
      '<span class="pl-name">' + esc(cat.name) + '</span>' +
      '<span class="pl-caret">▶</span>');
    btn.type = "button";
    btn.setAttribute("aria-expanded", openState[cat.code] ? "true" : "false");

    var sub = el("div", "pl-sub");
    if (String(cat.page).toLowerCase() === current) btn.classList.add("is-current");

    var cl = el("a", "pl-cat-link", "前往分類首頁 →");
    cl.href = ROOT + cat.page;
    sub.appendChild(cl);

    cat.groups.forEach(function (g) {
      var sg = el("div", "pl-sub-grp");
      sg.appendChild(el("div", "pl-sub-title", esc(g.name)));
      var ul = el("ul", "pl-links");
      g.posts.forEach(function (p) {
        var li = document.createElement("li");
        var a = el("a", null, esc(p.t));
        a.href = ROOT + p.h;
        if (p.h.split("/").pop().toLowerCase() === current) a.classList.add("pl-current");
        li.appendChild(a);
        ul.appendChild(li);
      });
      sg.appendChild(ul);
      sub.appendChild(sg);
    });

    btn.addEventListener("click", function () {
      var open = grp.classList.toggle("open");
      btn.setAttribute("aria-expanded", open ? "true" : "false");
      openState[cat.code] = open;
      try { sessionStorage.setItem("plNavOpen", JSON.stringify(openState)); } catch (e) {}
    });

    grp.appendChild(btn);
    grp.appendChild(sub);
    body.appendChild(grp);
  });

  /* ---------- 搜尋 ---------- */
  input.addEventListener("input", function () {
    var q = input.value.trim().toLowerCase();
    var any = false;
    Array.prototype.forEach.call(body.querySelectorAll(".pl-grp"), function (grp) {
      var grpHit = false;
      Array.prototype.forEach.call(grp.querySelectorAll(".pl-links li"), function (li) {
        var hit = !q || li.textContent.toLowerCase().indexOf(q) > -1;
        li.style.display = hit ? "" : "none";
        if (hit) grpHit = true;
      });
      Array.prototype.forEach.call(grp.querySelectorAll(".pl-sub-grp"), function (sg) {
        var visible = sg.querySelectorAll('.pl-links li:not([style*="display: none"])').length;
        sg.style.display = visible ? "" : "none";
      });
      grp.style.display = grpHit || !q ? "" : "none";
      if (q && grpHit) grp.classList.add("open");
      if (grpHit) any = true;
    });
    var empty = document.getElementById("plNavEmpty");
    if (!any && q) {
      if (!empty) {
        empty = el("div", "pl-empty", "找不到符合的文章，換個關鍵字試試。");
        empty.id = "plNavEmpty";
        body.appendChild(empty);
      }
    } else if (empty) { empty.remove(); }
  });

  /* ---------- 開關 ---------- */
  function openNav() {
    document.body.classList.add("pl-nav-open");
    document.body.style.overflow = "hidden";
    toggle.setAttribute("aria-expanded", "true");
    closeAll(null);
    if (nav.querySelector(".pl-current")) {
      var cur = nav.querySelector(".pl-current");
      var grp = cur.closest(".pl-grp");
      if (grp && !grp.classList.contains("open")) {
        grp.classList.add("open");
        grp.querySelector(".pl-grp-btn").setAttribute("aria-expanded", "true");
      }
      setTimeout(function () { cur.scrollIntoView({ block: "center" }); }, 320);
    }
  }
  function closeNav() {
    document.body.classList.remove("pl-nav-open");
    document.body.style.overflow = "";
    toggle.setAttribute("aria-expanded", "false");
  }
  toggle.addEventListener("click", openNav);
  overlay.addEventListener("click", closeNav);
  nav.querySelector(".pl-nav-close").addEventListener("click", closeNav);
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && document.body.classList.contains("pl-nav-open")) closeNav();
  });

  var burger = document.getElementById("phBurger");
  if (burger) burger.addEventListener("click", openNav);

  document.body.appendChild(toggle);
  document.body.appendChild(overlay);
  document.body.appendChild(nav);

  /* 深層連結：#plnav 或 ?plnav=1 直接展開目錄 */
  if (location.hash === "#plnav" || /[?&]plnav=1/.test(location.search)) openNav();
})();
