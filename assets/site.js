/* Patmos Car Shipping — shared behaviour (homepage header + all content pages) */
(function () {
  'use strict';
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

  /* ---------------- Mega menu: hover with a short close delay, click to pin ---------------- */
  var items = $$('.hdr .nav > li');
  var canHover = window.matchMedia('(hover: hover) and (pointer: fine)').matches;
  function setOpen(li, on) {
    li.classList.toggle('open', on);
    var b = li.querySelector('button'); if (b) b.setAttribute('aria-expanded', on ? 'true' : 'false');
    if (!on) delete li.dataset.pinned;
  }
  function closeAll(except) { items.forEach(function (li) { if (li !== except) setOpen(li, false); }); }
  items.forEach(function (li) {
    var btn = li.querySelector('button'); if (!btn) return;
    var t;
    li.addEventListener('mouseenter', function () { if (!canHover) return; clearTimeout(t); closeAll(li); setOpen(li, true); });
    li.addEventListener('mouseleave', function () { if (!canHover || li.dataset.pinned) return; t = setTimeout(function () { setOpen(li, false); }, 260); });
    btn.addEventListener('click', function (e) {
      e.stopPropagation();
      if (li.classList.contains('open') && li.dataset.pinned) { setOpen(li, false); return; }
      closeAll(li); setOpen(li, true); li.dataset.pinned = '1';
    });
  });
  document.addEventListener('click', function (e) { if (!e.target.closest('.hdr .nav')) closeAll(); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') closeAll(); });

  var burger = $('.burger'), mnav = $('#mnav');
  if (burger && mnav) burger.addEventListener('click', function () {
    var open = mnav.classList.toggle('open');
    burger.setAttribute('aria-expanded', open ? 'true' : 'false');
    document.documentElement.style.overflow = open ? 'hidden' : '';
  });
  if (mnav) mnav.addEventListener('click', function (e) {
    if (e.target.closest('a')) { mnav.classList.remove('open'); document.documentElement.style.overflow = ''; }
  });

  /* "#quote" links: scroll to the page's quote form, or go to the quote page if there is none */
  document.addEventListener('click', function (e) {
    var a = e.target.closest('a[href="#quote"]');
    if (!a || document.getElementById('patmos-quote')) return;
    var target = document.getElementById('quote');
    e.preventDefault();
    if (target) {
      target.scrollIntoView({ behavior: 'smooth', block: 'center' });
      var inp = target.querySelector('input[name=from]'); if (inp) setTimeout(function () { inp.focus({ preventScroll: true }); }, 450);
    } else {
      var home = document.querySelector('[data-home]');
      location.href = (home ? home.getAttribute('data-home') : './') + 'car-shipping-quote/';
    }
  });

  /* ---------------- Quote forms: vehicle picker + hand-off to the homepage quote flow ---------------- */
  $$('.vsel').forEach(function (box) {
    var btn = $('.vbtn', box), panel = $('.vpanel', box), hidden = $('input[name=veh]', box);
    btn.addEventListener('click', function () {
      var open = panel.hidden; panel.hidden = !open; btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    $$('.vopt', panel).forEach(function (o) {
      o.addEventListener('click', function () {
        $$('.vopt', panel).forEach(function (x) { x.classList.remove('on'); }); o.classList.add('on');
        hidden.value = o.dataset.veh;
        $('b', btn).textContent = o.dataset.veh;
        $('img', btn).src = $('img', o).src;
        panel.hidden = true; btn.setAttribute('aria-expanded', 'false');
      });
    });
    document.addEventListener('click', function (e) { if (!box.contains(e.target)) { panel.hidden = true; btn.setAttribute('aria-expanded', 'false'); } });
  });
  $$('input[type=date]').forEach(function (i) { i.min = new Date().toISOString().slice(0, 10); });

  $$('form.qform').forEach(function (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var f = form.elements.from, t = form.elements.to;
      if (!f.value.trim()) { f.focus(); return; }
      if (!t.value.trim()) { t.focus(); return; }
      var q = new URLSearchParams();
      q.set('from', f.value.trim()); q.set('to', t.value.trim());
      ['veh', 'date', 'trip', 'carrier'].forEach(function (k) { var el = form.elements[k]; if (el && el.value) q.set(k, el.value); });
      q.set('src', location.pathname);
      if (window.dataLayer) window.dataLayer.push({ event: 'quote_start', quote_page: location.pathname });
      location.href = (form.getAttribute('data-home') || './') + '?' + q.toString() + '#quote';
    });
  });

  /* ---------------- Ticket tabs ---------------- */
  $$('.tks').forEach(function (sec) {
    $$('.tt', sec).forEach(function (b) {
      b.addEventListener('click', function () {
        $$('.tt', sec).forEach(function (x) { x.classList.toggle('on', x === b); });
        $$('.tk-grid', sec).forEach(function (g) { g.classList.toggle('on', g.dataset.tp === b.dataset.t); });
      });
    });
  });

  /* ---------------- Transport options tabs ---------------- */
  $$('[data-opts]').forEach(function (w) {
    $$('.oc', w).forEach(function (b) {
      b.addEventListener('click', function () {
        $$('.oc', w).forEach(function (x) { x.classList.toggle('on', x === b); });
        $$('.opp', w).forEach(function (p) { p.classList.toggle('on', p.dataset.p === b.dataset.o); });
      });
    });
  });

  /* ---------------- Vehicle explorer ---------------- */
  var fmt = function (n) { return n ? '$' + Number(n).toLocaleString('en-US') : 'Custom'; };
  $$('[data-vex]').forEach(function (w) {
    var card = $('.vsel-card', w);
    $$('.vt', w).forEach(function (b) {
      b.addEventListener('click', function () {
        $$('.vt', w).forEach(function (x) { x.classList.toggle('on', x === b); });
        var im = $('.vimg img', card); im.src = im.src.replace(/studio-[a-z]+\.webp/, 'studio-' + b.dataset.k + '.webp'); im.alt = b.dataset.n;
        $('.vg-name', card).textContent = b.dataset.g;
        $('.v-name', card).textContent = b.dataset.n;
        $('.v-n2', card).textContent = b.dataset.n;
        $('.v-o', card).textContent = fmt(b.dataset.o);
        $('.v-e', card).textContent = b.dataset.k === 'moto' || b.dataset.k === 'boat' ? (b.dataset.e && b.dataset.e !== '0' ? fmt(b.dataset.e) : 'Call us') : fmt(b.dataset.e);
        var qf = document.querySelector('#quote .vopt[data-key="' + b.dataset.k + '"]'); if (qf) qf.click();
        if (window.innerWidth < 900) card.scrollIntoView({ behavior: 'smooth', block: 'center' });
      });
    });
  });

  /* ---------------- FAQ: categories + search ---------------- */
  $$('.faqd').forEach(function (sec) {
    var cat = 'All', q = '';
    var none = $('.fnone', sec);
    function apply() {
      var shown = 0;
      $$('.faqd-r details', sec).forEach(function (d) {
        var ok = (cat === 'All' || d.dataset.c === cat) && (!q || d.textContent.toLowerCase().indexOf(q) >= 0);
        d.hidden = !ok; if (ok) shown++;
      });
      if (none) none.hidden = shown > 0;
    }
    $$('.fc', sec).forEach(function (b) { b.addEventListener('click', function () { cat = b.dataset.c; $$('.fc', sec).forEach(function (x) { x.classList.toggle('on', x === b); }); apply(); }); });
    var s = $('.fs input', sec); if (s) s.addEventListener('input', function () { q = s.value.trim().toLowerCase(); apply(); });
  });

  /* ---------------- Sticky route ticket ---------------- */
  var stk = $('.stk');
  if (stk) {
    var dismissed = false;
    try { dismissed = sessionStorage.getItem('pt_stk_' + location.pathname) === '1'; } catch (e) {}
    if (!dismissed) {
      stk.hidden = false;
      var onScroll = function () {
        var y = window.scrollY, h = document.documentElement.scrollHeight - window.innerHeight;
        stk.classList.toggle('show', y > 700 && y < h - 600);
      };
      window.addEventListener('scroll', onScroll, { passive: true }); onScroll();
      $('.stk-x', stk).addEventListener('click', function () {
        stk.classList.remove('show'); setTimeout(function () { stk.hidden = true; }, 400);
        try { sessionStorage.setItem('pt_stk_' + location.pathname, '1'); } catch (e) {}
      });
    }
  }
})();
