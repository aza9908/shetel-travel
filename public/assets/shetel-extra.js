/* Shetel Travel: новые туры (Китай + Гонконг, Азербайджан и Грузия) и меню для статических страниц */
(function () {
  var CARDS = [{"href": "/countries/china", "img": "/images/china-hongkong-card.webp", "alt": "Карстовые горы Яншо и пагода на берегу реки, вечерние огни и джонка с красными парусами у набережной Гонконга.", "region": "Восточная Азия", "name": "Китай и Гонконг", "kind": "VIP-тур", "caption": "Гуанчжоу, Яншо, Шэньчжэнь и Гонконг", "meta": "8 дней", "price": "749 000 ₸", "thumb": "/images/china-hongkong-card.webp"}, {"href": "/countries/azerbaijan-georgia", "img": "/images/baku-tbilisi-card.webp", "alt": "Пламенные башни и набережная Баку в закатных огнях.", "region": "Кавказ", "name": "Азербайджан и Грузия", "kind": "Групповой тур", "caption": "Баку, Тбилиси и горы Казбеги", "meta": "8 дней", "price": "Цена по запросу", "thumb": "/images/baku-tbilisi-card.webp"}];
  var react = !!document.querySelector('script[src*="/assets/site-"]');

  function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }

  var CAL = '<svg xmlns="http://www.w3.org/2000/svg" width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 2v3"></path><path d="M16 2v3"></path><rect x="3" y="3" width="18" height="18" rx="2"></rect><path d="M3 9h18"></path></svg>';

  function card(c) {
    var a = document.createElement('article');
    a.className = 'journey-card';
    a.setAttribute('data-shetel-extra', '');
    a.innerHTML = '<a class="card-link" href="' + esc(c.href) + '"><div class="card-photo"><img src="' + esc(c.img) + '" alt="' + esc(c.alt) + '" width="760" height="495" loading="lazy"/><span class="photo-label">' + esc(c.region) + '</span></div><div class="card-title"><h3>' + esc(c.name) + '</h3><span>' + esc(c.kind) + '</span></div><p class="card-caption">' + esc(c.caption) + '</p><div class="card-meta"><span>' + CAL + esc(c.meta) + '</span><span>' + esc(c.price) + '</span></div></a>';
    return a;
  }

  function inject() {
    var grid = document.querySelector('.catalog .card-grid');
    if (grid && !grid.querySelector('[data-shetel-extra]')) {
      for (var i = CARDS.length - 1; i >= 0; i--) grid.insertBefore(card(CARDS[i]), grid.firstChild);
    }
    var nav = document.querySelector('.catalog-countries');
    if (nav && !nav.querySelector('[data-shetel-extra]')) {
      CARDS.forEach(function (c) {
        var l = document.createElement('a');
        l.href = c.href; l.textContent = c.name; l.setAttribute('data-shetel-extra', '');
        nav.appendChild(l);
      });
    }
  }

  function menu() {
    var btn = document.querySelector('.menu-toggle');
    var header = document.querySelector('.site-header');
    if (!btn || !header) return;
    btn.addEventListener('click', function () {
      var m = document.getElementById('mobile-menu');
      if (m) { m.remove(); btn.setAttribute('aria-expanded', 'false'); return; }
      m = document.createElement('nav');
      m.id = 'mobile-menu'; m.className = 'mobile-menu'; m.setAttribute('aria-label', 'Мобильное меню');
      [['/countries', 'Страны'], ['/planner', 'Подбор тура'], ['/compare', 'Сравнение'], ['/cruises', 'Круизы'], ['/account', 'Личный кабинет']].forEach(function (x) {
        var l = document.createElement('a'); l.href = x[0]; l.textContent = x[1]; m.appendChild(l);
      });
      header.querySelector('.header-inner').appendChild(m);
      btn.setAttribute('aria-expanded', 'true');
    });
  }

  if (react) {
    // ждём, пока React закончит гидрацию, и затем добавляем карточки; при перерисовке добавляем снова
    var start = function () {
      setTimeout(function () {
        inject();
        var root = document.getElementById('site');
        if (root) new MutationObserver(function () { inject(); }).observe(root, { childList: true, subtree: true });
      }, 400);
    };
    if (document.readyState === 'complete') start(); else window.addEventListener('load', start);
  } else {
    menu();
    inject();
  }
})();
