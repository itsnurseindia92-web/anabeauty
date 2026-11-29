// AnaBeauty — interactions
(function () {
  // Menu mobile
  var burger = document.querySelector('.burger');
  var nav = document.querySelector('.nav');
  if (burger && nav) {
    burger.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      burger.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    nav.querySelectorAll('a').forEach(function (a) {
      a.addEventListener('click', function () { nav.classList.remove('open'); });
    });
  }

  // Onglets Cheveux / Ongles
  document.querySelectorAll('[data-tabs]').forEach(function (wrap) {
    var tabs = wrap.querySelectorAll('.tab');
    var items = document.querySelectorAll(wrap.getAttribute('data-tabs'));
    tabs.forEach(function (t) {
      t.addEventListener('click', function () {
        tabs.forEach(function (x) { x.classList.remove('active'); x.setAttribute('aria-selected', 'false'); });
        t.classList.add('active'); t.setAttribute('aria-selected', 'true');
        var f = t.getAttribute('data-filter');
        items.forEach(function (it) {
          it.style.display = (f === 'all' || it.getAttribute('data-cat') === f) ? '' : 'none';
        });
      });
    });
  });

  // Apparition au scroll
  var els = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
    }, { threshold: 0.12 });
    els.forEach(function (el) { io.observe(el); });
  } else { els.forEach(function (el) { el.classList.add('in'); }); }

  // Bulle WhatsApp après quelques secondes
  var wa = document.querySelector('.wa-float');
  if (wa) {
    setTimeout(function () { wa.classList.add('show-bubble'); }, 4000);
    setTimeout(function () { wa.classList.remove('show-bubble'); }, 12000);
  }

  // Suivi des clics WhatsApp / appel (si Google Analytics / Meta Pixel installés)
  document.addEventListener('click', function (e) {
    var a = e.target.closest('a[href*="wa.me"], a[href^="tel:"]');
    if (!a) return;
    var type = a.href.indexOf('wa.me') > -1 ? 'whatsapp_click' : 'phone_click';
    try { if (window.gtag) gtag('event', type, { link_url: a.href }); } catch (err) {}
    try { if (window.fbq) fbq('track', 'Contact'); } catch (err) {}
  });

  // Année du footer
  var y = document.querySelector('[data-year]');
  if (y) y.textContent = new Date().getFullYear();
})();
