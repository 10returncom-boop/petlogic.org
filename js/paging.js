/* 列表分頁：每頁 20 筆，含「下一頁」 */
(function () {
  var PER = 20;

  function initGrid(grid) {
    if (!grid || grid.getAttribute('data-paged') === '1') return;
    var cards = Array.prototype.filter.call(grid.children, function (el) {
      return el.tagName === 'A' && el.getAttribute('href');
    });
    if (cards.length <= PER) return;

    grid.setAttribute('data-paged', '1');
    var pages = Math.ceil(cards.length / PER);
    var page = 1;

    var nav = document.createElement('nav');
    nav.className = 'pg-nav';
    nav.setAttribute('aria-label', '文章分頁');
    grid.parentNode.insertBefore(nav, grid.nextSibling);

    function go() {
      var y = grid.getBoundingClientRect().top + window.pageYOffset - 140;
      window.scrollTo({ top: y < 0 ? 0 : y, behavior: 'smooth' });
    }

    function render() {
      cards.forEach(function (c, i) {
        c.style.display = (Math.floor(i / PER) + 1 === page) ? '' : 'none';
      });

      var start = Math.max(1, page - 2);
      var end = Math.min(pages, start + 4);
      start = Math.max(1, end - 4);

      var h = '<button type="button" class="pg-btn pg-step pg-prev"' + (page === 1 ? ' disabled' : '') + '>← 上一頁</button>';
      for (var i = start; i <= end; i++) {
        h += '<button type="button" class="pg-num' + (i === page ? ' is-active' : '') + '" data-p="' + i + '">' + i + '</button>';
      }
      h += '<span class="pg-info">共 ' + cards.length + ' 篇 · 第 ' + page + ' / ' + pages + ' 頁</span>';
      h += '<button type="button" class="pg-btn pg-step pg-next"' + (page === pages ? ' disabled' : '') + '>下一頁 →</button>';
      nav.innerHTML = h;

      Array.prototype.forEach.call(nav.querySelectorAll('[data-p]'), function (b) {
        b.addEventListener('click', function () { page = parseInt(b.getAttribute('data-p'), 10); render(); go(); });
      });
      var prev = nav.querySelector('.pg-prev');
      var next = nav.querySelector('.pg-next');
      if (prev) prev.addEventListener('click', function () { if (page > 1) { page--; render(); go(); } });
      if (next) next.addEventListener('click', function () { if (page < pages) { page++; render(); go(); } });
    }

    render();
  }

  function boot() {
    Array.prototype.forEach.call(
      document.querySelectorAll('#articleGrid, #all-posts, .cat-grid, .post-grid'),
      initGrid
    );
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', boot);
  } else {
    boot();
  }
})();
