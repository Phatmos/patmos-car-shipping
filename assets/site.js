/* Patmos Car Shipping — shared behaviour for content pages */
(function () {
  'use strict';

  /* ------------------------------------------------------------------
     LEAD DELIVERY — set this to your form/CRM endpoint to receive leads.
     Works with any endpoint that accepts a JSON POST, for example a
     Formspree form URL, a Zapier/Make webhook or a Zoho Flow webhook.
     Until it is set, the form asks visitors to call instead and no
     request data leaves the browser.
     ------------------------------------------------------------------ */
  var LEAD_ENDPOINT = window.PATMOS_LEAD_ENDPOINT || '';
  var PHONE = '(839) 866-3909';
  var TEL = 'tel:+18398663909';

  /* Mobile menu */
  var burger = document.querySelector('.burger');
  var mnav = document.getElementById('mnav');
  if (burger && mnav) {
    burger.addEventListener('click', function () {
      var open = mnav.classList.toggle('open');
      burger.setAttribute('aria-expanded', open ? 'true' : 'false');
      document.body.style.overflow = open ? 'hidden' : '';
    });
  }

  /* Mega menu: click/keyboard support (hover handled in CSS) */
  document.querySelectorAll('.nav > li > button').forEach(function (btn) {
    var panel = document.getElementById(btn.getAttribute('aria-controls'));
    btn.addEventListener('click', function () {
      var isOpen = btn.getAttribute('aria-expanded') === 'true';
      document.querySelectorAll('.nav > li > button').forEach(function (b) {
        b.setAttribute('aria-expanded', 'false');
        var p = document.getElementById(b.getAttribute('aria-controls'));
        if (p) p.classList.remove('open');
      });
      if (!isOpen && panel) { btn.setAttribute('aria-expanded', 'true'); panel.classList.add('open'); }
    });
  });
  document.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape') return;
    document.querySelectorAll('.mega.open').forEach(function (p) { p.classList.remove('open'); });
    document.querySelectorAll('.nav > li > button').forEach(function (b) { b.setAttribute('aria-expanded', 'false'); });
  });
  document.addEventListener('click', function (e) {
    if (e.target.closest('.nav')) return;
    document.querySelectorAll('.mega.open').forEach(function (p) { p.classList.remove('open'); });
    document.querySelectorAll('.nav > li > button').forEach(function (b) { b.setAttribute('aria-expanded', 'false'); });
  });

  /* Remember ad click parameters for the lead record */
  var params = new URLSearchParams(location.search);
  var keys = ['utm_source', 'utm_medium', 'utm_campaign', 'utm_term', 'utm_content', 'gclid', 'fbclid', 'msclkid'];
  try {
    keys.forEach(function (k) { if (params.get(k)) sessionStorage.setItem('pt_' + k, params.get(k)); });
  } catch (e) {}
  function attribution() {
    var out = {};
    keys.forEach(function (k) { try { var v = sessionStorage.getItem('pt_' + k); if (v) out[k] = v; } catch (e) {} });
    return out;
  }

  /* Earliest pickup date = today */
  document.querySelectorAll('input[type=date]').forEach(function (i) {
    var d = new Date(); i.min = d.toISOString().slice(0, 10);
  });

  /* Two-step quote form */
  document.querySelectorAll('form.qform').forEach(function (form) {
    var card = form.closest('.qcard');
    var msg = form.querySelector('.qmsg');
    function show(type, html) { msg.className = 'qmsg ' + type; msg.innerHTML = html; }
    function step1Valid() {
      var ok = true;
      form.querySelectorAll('.step1 [required]').forEach(function (el) { if (!el.checkValidity()) { ok = false; } });
      if (!ok) { var first = form.querySelector('.step1 :invalid'); if (first) first.reportValidity(); }
      return ok;
    }
    var next = form.querySelector('.qnext');
    if (next) next.addEventListener('click', function () {
      if (!step1Valid()) return;
      card.classList.add('s2');
      var f = form.querySelector('.step2 input'); if (f) f.focus();
    });
    var back = form.querySelector('.qback');
    if (back) back.addEventListener('click', function () { card.classList.remove('s2'); });

    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (card && !card.classList.contains('s2') && next) { next.click(); return; }
      if (!form.checkValidity()) { form.reportValidity(); return; }
      var data = {};
      new FormData(form).forEach(function (v, k) { data[k] = v; });
      data.page = location.pathname;
      data.submitted_at = new Date().toISOString();
      Object.assign(data, attribution());
      var btn = form.querySelector('button[type=submit]');
      if (!LEAD_ENDPOINT) {
        show('err', 'Online requests are being connected right now. Please call <a href="' + TEL + '"><b>' + PHONE + '</b></a> and a shipping specialist will price your route on the phone.');
        if (window.console) console.warn('PATMOS_LEAD_ENDPOINT is not set — lead was not sent.');
        return;
      }
      btn.disabled = true; btn.textContent = 'Sending…';
      fetch(LEAD_ENDPOINT, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' },
        body: JSON.stringify(data)
      }).then(function (r) {
        if (!r.ok) throw new Error('bad status');
        show('ok', 'Thank you! Your request is in. A Patmos specialist will contact you shortly with your price. Need it faster? Call <a href="' + TEL + '"><b>' + PHONE + '</b></a>.');
        form.querySelectorAll('.step1,.step2,.qback').forEach(function (el) { el.style.display = 'none'; });
        if (window.dataLayer) window.dataLayer.push({ event: 'quote_submitted', quote_page: location.pathname });
      }).catch(function () {
        show('err', 'Something went wrong sending your request. Please call <a href="' + TEL + '"><b>' + PHONE + '</b></a>.');
      }).finally(function () { btn.disabled = false; btn.textContent = 'Get my price'; });
    });
  });
})();
