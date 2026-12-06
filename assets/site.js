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
      try { var keep = {}; q.forEach(function (v, k) { if (k !== 'src') keep[k] = v; }); localStorage.setItem('pt_last_quote', JSON.stringify(keep)); } catch (err) {}
      if (window.dataLayer) window.dataLayer.push({ event: 'quote_start', quote_page: location.pathname });
      if (window.patmosEstimate) { var o = {}; q.forEach(function (v, k) { o[k] = v; }); window.patmosEstimate(o); return; }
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
        var im = $('.vimg img', card); im.classList.add('sw');
        setTimeout(function () { im.src = im.src.replace(/studio-[a-z]+\.webp/, 'studio-' + b.dataset.k + '.webp'); im.alt = b.dataset.n; im.onload = function () { im.classList.remove('sw'); }; setTimeout(function () { im.classList.remove('sw'); }, 400); }, 160);
        var cta = $('.v-cta', card); if (cta) cta.setAttribute('data-quote-veh', b.dataset.n);
        $('.vg-name', card).textContent = b.dataset.g;
        $('.v-name', card).textContent = b.dataset.n;
        $('.v-n2', card).textContent = b.dataset.n;
        $('.v-o', card).textContent = fmt(b.dataset.o);
        $('.v-e', card).textContent = b.dataset.k === 'moto' || b.dataset.k === 'boat' ? (b.dataset.e && b.dataset.e !== '0' ? fmt(b.dataset.e) : 'Call us') : fmt(b.dataset.e);
        var qf = document.querySelector('#quote .vopt[data-key="' + b.dataset.k + '"]'); if (qf) qf.click();
        if (window.innerWidth < 900) card.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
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
    try { dismissed = sessionStorage.getItem('pt_stk') === '1'; } catch (e) {}
    if (!dismissed) {
      stk.hidden = false;
      var onScroll = function () {
        var y = window.scrollY, h = document.documentElement.scrollHeight - window.innerHeight;
        stk.classList.toggle('show', y > 900 && y < h - 900 && !document.querySelector('.pdp:not([hidden])'));
      };
      window.addEventListener('scroll', onScroll, { passive: true }); onScroll();
      $('.stk-x', stk).addEventListener('click', function () {
        stk.classList.remove('show'); setTimeout(function () { stk.hidden = true; }, 400);
        try { sessionStorage.setItem('pt_stk', '1'); } catch (e) {}
      });
    }
  }

  /* ---------------- Smart "get a quote": continue where the visitor left off ---------------- */
  function heroForm() { return $('#quote form.qform') || $('form.qform:not(.mini)'); }
  function lastQuote() { try { return JSON.parse(localStorage.getItem('pt_last_quote') || 'null'); } catch (e) { return null; } }
  function pickVehicle(form, name) {
    if (!form || !name) return;
    var o = $$('.vopt', form).filter(function (x) { return x.dataset.veh === name; })[0];
    if (o) o.click();
  }
  // Pre-fill an empty quote form with the visitor's last route, so every CTA can continue the quote.
  (function () {
    var f = heroForm(), lq = lastQuote();
    if (!f || !lq || !f.elements.from || f.elements.from.value || f.elements.to.value) return;
    f.elements.from.value = lq.from || ''; f.elements.to.value = lq.to || '';
    if (lq.veh) pickVehicle(f, lq.veh);
  })();
  function goHomeWith(params) {
    var home = document.querySelector('[data-home]'), logo = document.querySelector('.hdr .logo');
    var q = new URLSearchParams(params); q.set('src', location.pathname);
    location.href = (home ? home.getAttribute('data-home') : logo ? logo.getAttribute('href') : './') + '?' + q.toString() + '#quote';
  }
  document.addEventListener('click', function (e) {
    if (e.defaultPrevented || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    if (document.getElementById('patmos-quote')) return; // homepage: handled by quote.js
    var a = e.target.closest('a[href="#quote"], a[href$="car-shipping-quote/"], [data-quote-veh]');
    if (!a || a.closest('.mnav') && !a.classList.contains('hbtn')) return;
    var f = heroForm(), veh = a.getAttribute('data-quote-veh');
    if (f && veh) pickVehicle(f, veh);
    var mn = $('#mnav'), bg_ = $('.burger');
    if (mn && mn.classList.contains('open')) { mn.classList.remove('open'); if (bg_) bg_.setAttribute('aria-expanded', 'false'); document.documentElement.style.overflow = ''; }
    // Open the estimate pop-up right here: no scrolling, no page change.
    if (window.patmosEstimate) {
      e.preventDefault();
      var q = {};
      if (f) { ['from', 'to', 'veh', 'date', 'trip', 'carrier'].forEach(function (k) { var el = f.elements[k]; if (el && el.value) q[k] = el.value.trim(); }); }
      var lq = lastQuote();
      if ((!q.from || !q.to) && lq && lq.from && lq.to) q = Object.assign({}, lq, q.from && q.to ? q : {});
      if (veh) q.veh = veh;
      window.patmosEstimate(q);
      return;
    }
    if (f && f.elements.from.value.trim() && f.elements.to.value.trim()) { e.preventDefault(); if (f.requestSubmit) f.requestSubmit(); else f.dispatchEvent(new Event('submit', { cancelable: true })); return; }
    var lq2 = lastQuote();
    if (!f && lq2 && lq2.from && lq2.to) { e.preventDefault(); if (veh) lq2.veh = veh; goHomeWith(lq2); return; }
  });

  /* ---------------- Marquees: slow down on hover instead of stopping ---------------- */
  function ramp(row, target) {
    var anim = row.getAnimations ? row.getAnimations()[0] : null; if (!anim) return;
    cancelAnimationFrame(row._rf);
    var from = anim.playbackRate, t0;
    (function tick(now) { t0 = t0 || now; var k = Math.min(1, (now - t0) / 450); anim.updatePlaybackRate(from + (target - from) * (1 - Math.pow(1 - k, 3))); if (k < 1) row._rf = requestAnimationFrame(tick); })(performance.now());
  }
  var MQ = '.mq-row, .pt-marq, .pt-marqr';
  document.addEventListener('pointerover', function (e) { var r = e.target.closest && e.target.closest(MQ); if (r && !r._slow) { r._slow = 1; ramp(r, .28); } });
  document.addEventListener('pointerout', function (e) { var r = e.target.closest && e.target.closest(MQ); if (r && (!e.relatedTarget || !r.contains(e.relatedTarget))) { r._slow = 0; ramp(r, 1); } });

  /* ---------------- Route tickets: show three on phones, expand on demand ---------------- */
  $$('.tks').forEach(function (sec) {
    var grids = $$('.tk-grid', sec);
    if (!grids.some(function (g) { return g.children.length > 3; })) return;
    grids.forEach(function (g) { g.classList.add('clip'); });
    var b = document.createElement('button'); b.type = 'button'; b.className = 'tk-more'; b.textContent = 'Show all routes ↓';
    grids[grids.length - 1].after(b);
    b.addEventListener('click', function () { grids.forEach(function (g) { g.classList.remove('clip'); }); b.remove(); });
  });

  /* ---------------- Date picker (replaces the browser's date input on every form) ---------------- */
  var MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
  var iso = function (d) { return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0'); };
  var pretty = function (v) { if (!v) return ''; var d = new Date(v + 'T12:00:00'); return d.toLocaleDateString('en-US', { weekday: 'short', month: 'short', day: 'numeric' }); };
  var bg = document.createElement('div'); bg.className = 'pdp-bg'; bg.hidden = true; document.body.appendChild(bg);
  var openPdp = null;
  function closePdp() { if (openPdp) { openPdp.hidden = true; openPdp = null; } bg.hidden = true; }
  bg.addEventListener('click', closePdp);
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') closePdp(); });
  document.addEventListener('click', function (e) { if (openPdp && !e.target.closest('.pdp') && !e.target.closest('.pdp-host')) closePdp(); });
  $$('input[type=date]').forEach(function (inp) {
    var host = inp.closest('.pf') || inp.closest('label') || inp.parentNode;
    host.classList.add('pdp-host'); if (getComputedStyle(host).position === 'static') host.style.position = 'relative';
    var hidden = document.createElement('input'); hidden.type = 'hidden'; hidden.name = inp.name; inp.removeAttribute('name');
    inp.type = 'text'; inp.readOnly = true; inp.placeholder = 'Choose a date'; inp.classList.add('pdp-in'); inp.setAttribute('aria-haspopup', 'dialog');
    inp.after(hidden);
    var pop = document.createElement('div'); pop.className = 'pdp'; pop.hidden = true; pop.setAttribute('role', 'dialog'); pop.setAttribute('aria-label', 'Choose a pickup date');
    host.appendChild(pop);
    var today = new Date(); today.setHours(0, 0, 0, 0);
    var view = new Date(today.getFullYear(), today.getMonth(), 1);
    function set(v) { hidden.value = v; inp.value = v ? pretty(v) : ''; }
    function render() {
      var first = new Date(view), start = new Date(view); start.setDate(1 - first.getDay());
      var cells = '';
      for (var i = 0; i < 42; i++) {
        var d = new Date(start); d.setDate(start.getDate() + i);
        var v = iso(d), cls = [d.getMonth() !== view.getMonth() ? 'o' : '', v === iso(today) ? 't' : '', v === hidden.value ? 's' : ''].join(' ');
        cells += '<button type="button" data-v="' + v + '" class="' + cls + '"' + (d < today ? ' disabled' : '') + '>' + d.getDate() + '</button>';
      }
      var prevOk = view > new Date(today.getFullYear(), today.getMonth(), 1);
      pop.innerHTML = '<div class="pdp-k">Pickup date</div><div class="pdp-h"><button type="button" data-m="-1" aria-label="Previous month"' + (prevOk ? '' : ' disabled') + '>‹</button><b>' + MONTHS[view.getMonth()] + ' ' + view.getFullYear() + '</b><button type="button" data-m="1" aria-label="Next month">›</button></div>' +
        '<div class="pdp-q"><button type="button" data-q="0">Today</button><button type="button" data-q="1">Tomorrow</button><button type="button" data-q="7">Next week</button><button type="button" data-q="flex">I’m flexible</button></div>' +
        '<div class="pdp-g">' + ['Su', 'Mo', 'Tu', 'We', 'Th', 'Fr', 'Sa'].map(function (x) { return '<span>' + x + '</span>'; }).join('') + cells + '</div>' +
        '<div class="pdp-f"><span>Flexible dates = better price</span><button type="button" data-clear>Clear</button></div>';
    }
    pop.addEventListener('click', function (e) {
      e.stopPropagation();
      var t = e.target.closest('button'); if (!t || t.disabled) return;
      if (t.dataset.m) { view.setMonth(view.getMonth() + Number(t.dataset.m)); render(); return; }
      if (t.hasAttribute('data-clear')) { set(''); render(); return; }
      if (t.dataset.q) { if (t.dataset.q === 'flex') { set(''); inp.value = 'Flexible'; } else { var d = new Date(today); d.setDate(d.getDate() + Number(t.dataset.q)); set(iso(d)); } closePdp(); return; }
      if (t.dataset.v) { set(t.dataset.v); closePdp(); }
    });
    function open(e) {
      if (e) { e.preventDefault(); e.stopPropagation(); }
      if (openPdp === pop) { closePdp(); return; }
      closePdp();
      if (hidden.value) { var d = new Date(hidden.value + 'T12:00:00'); view = new Date(d.getFullYear(), d.getMonth(), 1); }
      render(); pop.hidden = false; openPdp = pop;
      if (window.innerWidth <= 600) bg.hidden = false;
    }
    host.addEventListener('click', function (e) { if (!e.target.closest('.pdp')) open(e); });
    inp.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ' || e.key === 'ArrowDown') open(e); });
  });

  /* ---------------- Underlines draw themselves when they scroll into view ---------------- */
  if ('IntersectionObserver' in window) {
    var uio = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.remove('u-wait'); uio.unobserve(e.target); } }); }, { rootMargin: '0px 0px -12% 0px' });
    $$('.u').forEach(function (u) { if (u.getBoundingClientRect().top > window.innerHeight) { u.classList.add('u-wait'); uio.observe(u); } });
  }
})();

/* ================= Privacy: consent, ad/analytics tags, click IDs, bot protection ================= */
(function () {
  'use strict';
  var C = window.PATMOS_CONFIG || {};
  var KEY = 'pt_consent';
  var gpc = navigator.globalPrivacyControl === true;
  function get() { try { return localStorage.getItem(KEY); } catch (e) { return null; } }
  function set(v) { try { localStorage.setItem(KEY, v); } catch (e) {} }

  // Remember ad click IDs and UTM tags from the landing URL (sent with the lead, so ads can be attributed).
  try {
    var q = new URLSearchParams(location.search), keep = {};
    ['gclid', 'gbraid', 'wbraid', 'fbclid', 'msclkid', 'utm_source', 'utm_medium', 'utm_campaign', 'utm_term', 'utm_content'].forEach(function (k) { if (q.get(k)) keep[k] = q.get(k); });
    if (Object.keys(keep).length) { keep.landing = location.pathname; keep.ts = Date.now(); localStorage.setItem('pt_attr', JSON.stringify(keep)); }
  } catch (e) {}

  // Google consent mode: everything denied until the visitor accepts.
  window.dataLayer = window.dataLayer || [];
  function gtag() { window.dataLayer.push(arguments); }
  window.gtag = window.gtag || gtag;
  gtag('consent', 'default', { ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied', analytics_storage: 'denied', wait_for_update: 500 });

  var loaded = false;
  function script(src) { var s = document.createElement('script'); s.async = true; s.src = src; document.head.appendChild(s); }
  function loadTags(all) {
    gtag('consent', 'update', { analytics_storage: all ? 'granted' : 'denied', ad_storage: all && !gpc ? 'granted' : 'denied', ad_user_data: all && !gpc ? 'granted' : 'denied', ad_personalization: all && !gpc ? 'granted' : 'denied' });
    if (!all || loaded) return; loaded = true;
    var gid = C.ga4Id || C.googleAdsId;
    if (gid) { script('https://www.googletagmanager.com/gtag/js?id=' + encodeURIComponent(gid)); gtag('js', new Date()); if (C.ga4Id) gtag('config', C.ga4Id); if (C.googleAdsId && !gpc) gtag('config', C.googleAdsId); }
    if (C.metaPixelId && !gpc) {
      !function (f, b, e, v, n, t, s) { if (f.fbq) return; n = f.fbq = function () { n.callMethod ? n.callMethod.apply(n, arguments) : n.queue.push(arguments); }; if (!f._fbq) f._fbq = n; n.push = n; n.loaded = !0; n.version = '2.0'; n.queue = []; t = b.createElement(e); t.async = !0; t.src = v; s = b.getElementsByTagName(e)[0]; s.parentNode.insertBefore(t, s); }(window, document, 'script', 'https://connect.facebook.net/en_US/fbevents.js');
      window.fbq('init', C.metaPixelId); window.fbq('track', 'PageView');
    }
  }

  var bar;
  function banner() {
    if (bar) { bar.classList.add('show'); return; }
    bar = document.createElement('div'); bar.className = 'ckb'; bar.setAttribute('role', 'dialog'); bar.setAttribute('aria-label', 'Cookie preferences');
    var home = (document.querySelector('.hdr .logo') || {}).getAttribute ? document.querySelector('.hdr .logo').getAttribute('href') : './';
    bar.innerHTML = '<div class="ckb-t"><b>We value your privacy</b>We use essential cookies to run the site, and — with your OK — analytics and advertising cookies to improve it and show you relevant ads. <a href="' + home + 'privacy-policy/">Privacy policy</a></div>' +
      '<div class="ckb-a"><button type="button" class="n">Essential only</button><button type="button" class="y">Accept all</button></div>';
    document.body.appendChild(bar);
    bar.querySelector('.y').addEventListener('click', function () { set('all'); loadTags(true); bar.classList.remove('show'); });
    bar.querySelector('.n').addEventListener('click', function () { set('essential'); loadTags(false); bar.classList.remove('show'); });
    requestAnimationFrame(function () { requestAnimationFrame(function () { bar.classList.add('show'); }); });
  }
  document.addEventListener('click', function (e) { if (e.target.closest('[data-cookie-settings]')) { e.preventDefault(); banner(); } });
  var c = get();
  if (c) loadTags(c === 'all');
  else if (gpc) { set('essential'); loadTags(false); }
  else setTimeout(banner, 2500);

  // Bot protection: invisible Cloudflare Turnstile, used when a lead is sent.
  var tsReady;
  function turnstileToken() {
    if (!C.turnstileSiteKey) return Promise.resolve('');
    tsReady = tsReady || new Promise(function (res) { window.ptTsLoad = res; script('https://challenges.cloudflare.com/turnstile/v0/api.js?onload=ptTsLoad&render=explicit'); });
    return tsReady.then(function () { return new Promise(function (res) {
      var box = document.createElement('div'); box.style.display = 'none'; document.body.appendChild(box);
      window.turnstile.render(box, { sitekey: C.turnstileSiteKey, size: 'invisible', callback: function (t) { res(t); setTimeout(function () { box.remove(); }, 0); }, 'error-callback': function () { res(''); } });
    }); });
  }
  // Send a lead to the configured endpoint with consent, attribution and the CAPTCHA token.
  window.patmosSendLead = function (lead) {
    if (!C.leadEndpoint) return Promise.resolve({ ok: false, reason: 'no-endpoint' });
    var attr = {}; try { attr = JSON.parse(localStorage.getItem('pt_attr') || '{}'); } catch (e) {}
    return turnstileToken().then(function (token) {
      var body = Object.assign({}, lead, { attribution: attr, consent: get() || 'none', gpc: gpc, page: location.href, referrer: document.referrer, userAgent: navigator.userAgent, submittedAt: new Date().toISOString(), turnstileToken: token });
      return fetch(C.leadEndpoint, { method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' }, body: JSON.stringify(body) }).then(function (r) {
        if (r.ok) { if (window.gtag) window.gtag('event', 'generate_lead', { value: lead.price || undefined, currency: 'USD' }); if (window.fbq) window.fbq('track', 'Lead'); }
        return { ok: r.ok };
      });
    }).catch(function () { return { ok: false }; });
  };

})();

/* Route tickets and the route pass open the estimate for their route right away */
(function () {
  document.addEventListener('click', function (e) {
    if (e.defaultPrevented || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey || !window.patmosEstimate) return;
    var a = e.target.closest('[data-from][data-to]'); if (!a) return;
    e.preventDefault();
    var q = { from: a.getAttribute('data-from'), to: a.getAttribute('data-to') };
    try { var lq = JSON.parse(localStorage.getItem('pt_last_quote') || 'null'); if (lq && lq.veh) q.veh = lq.veh; } catch (err) {}
    window.patmosEstimate(q);
  });
})();
