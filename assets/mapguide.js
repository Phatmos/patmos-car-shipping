/* Price map guide: step hints, a live preview line while hovering, and a short "how it works" demo. */
(function () {
  'use strict';
  var NS = 'http://www.w3.org/2000/svg';
  var sec, svg, wrap, layer, preview, cursor, tip, steps, demoTimer = null, demoOn = false, hoverAb = null;

  function el(tag, attrs, parent) { var e = document.createElementNS(NS, tag); for (var k in attrs) e.setAttribute(k, attrs[k]); if (parent) parent.appendChild(e); return e; }
  function selects() { return sec.querySelectorAll('select'); }
  function origin() { return selects()[0] ? selects()[0].value : ''; }
  function dest() { return selects()[1] ? selects()[1].value : ''; }
  function stateName(p) { var t = p.querySelector('title'); return t ? t.textContent : ''; }
  function stateByName(n) { return Array.prototype.find.call(svg.querySelectorAll('path.pt-st'), function (p) { return stateName(p) === n; }); }
  function center(p) { var b = p.getBBox(); return [b.x + b.width / 2, b.y + b.height / 2]; }
  function originPoint() {
    var c = svg.querySelector('circle.pt-pulse');
    if (c && origin()) return [parseFloat(c.getAttribute('cx')), parseFloat(c.getAttribute('cy'))];
    return null;
  }
  function arc(a, b) {
    var mx = (a[0] + b[0]) / 2, my = Math.min(a[1], b[1]) - Math.max(40, Math.abs(a[0] - b[0]) * 0.22);
    return 'M' + a[0] + ' ' + a[1] + ' Q' + mx + ' ' + my + ' ' + b[0] + ' ' + b[1];
  }
  function toPx(pt) {
    var m = svg.getScreenCTM(), r = wrap.getBoundingClientRect();
    if (!m) return [0, 0];
    var p = svg.createSVGPoint(); p.x = pt[0]; p.y = pt[1]; p = p.matrixTransform(m);
    return [p.x - r.left, p.y - r.top];
  }
  function showTip(pt, html) { var p = toPx(pt); tip.innerHTML = html; tip.style.left = p[0] + 'px'; tip.style.top = p[1] + 'px'; tip.classList.add('on'); }
  function hideTip() { tip.classList.remove('on'); }
  function clearPreview() { preview.setAttribute('d', ''); preview.classList.remove('on'); }

  function syncSteps() {
    var o = origin(), d = dest(), s = !o ? 1 : !d ? 2 : 3;
    Array.prototype.forEach.call(steps.children, function (c, i) { c.classList.toggle('on', i + 1 === s); c.classList.toggle('done', i + 1 < s); });
    sec.classList.toggle('mg-has-o', !!o);
  }

  function onOver(e) {
    if (demoOn) return;
    var p = e.target.closest && e.target.closest('path.pt-st'); if (!p) return;
    var name = stateName(p), o = origin(), op = originPoint();
    hoverAb = name;
    if (!o) { showTip(center(p), '<b>' + name + '</b><span>Click to set as pickup</span>'); clearPreview(); return; }
    var sp = svg.createSVGPoint(); if (op) { sp.x = op[0]; sp.y = op[1]; }
    if (!op || (p.isPointInFill && p.isPointInFill(sp))) { hideTip(); clearPreview(); return; }
    var c = center(p);
    preview.setAttribute('d', arc(op, c)); preview.classList.add('on');
    showTip(c, '<b>' + name + '</b><span>Click to see the price</span>');
  }
  function onOut(e) {
    if (demoOn) return;
    if (e.relatedTarget && e.relatedTarget.closest && e.relatedTarget.closest('path.pt-st')) return;
    hoverAb = null; hideTip(); clearPreview();
  }

  /* After the first tap on a phone, tell the visitor what to do next */
  function afterChange() {
    setTimeout(function () {
      syncSteps(); clearPreview();
      var op = originPoint();
      if (origin() && !dest() && op && !matchMedia('(hover:hover)').matches) showTip(op, '<b>Pickup set</b><span>Now tap where it’s going</span>');
      else if (!hoverAb) hideTip();
    }, 60);
  }

  /* Demo: a ghost cursor taps Florida, then glides to California while the line follows */
  function demo() {
    if (demoOn || origin()) return;
    var A = stateByName('Florida'), B = stateByName('California'); if (!A || !B) return;
    demoOn = true; sec.classList.add('mg-demo');
    var a = center(A), b = center(B), hl = A.cloneNode(false); hl.removeAttribute('class'); hl.setAttribute('class', 'mg-hl'); layer.insertBefore(hl, layer.firstChild);
    var start = [a[0] + 120, a[1] + 120], t0 = null, phase = 0;
    cursor.classList.add('on');
    function place(p) { cursor.setAttribute('transform', 'translate(' + p[0] + ' ' + p[1] + ')'); }
    function lerp(p, q, k) { return [p[0] + (q[0] - p[0]) * k, p[1] + (q[1] - p[1]) * k]; }
    function ease(k) { return k < .5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2; }
    function qpt(p, q, k) { var mx = (p[0] + q[0]) / 2, my = Math.min(p[1], q[1]) - Math.max(40, Math.abs(p[0] - q[0]) * 0.22); var u = 1 - k; return [u * u * p[0] + 2 * u * k * mx + k * k * q[0], u * u * p[1] + 2 * u * k * my + k * k * q[1]]; }
    function frame(now) {
      if (!demoOn) return;
      t0 = t0 || now; var t = now - t0;
      if (t < 1100) { place(lerp(start, a, ease(t / 1100))); if (phase === 0) { phase = 1; showTip(a, '<b>1 · Tap your pickup state</b><span>Any of the 48 states</span>'); } }
      else if (t < 1700) { place(a); if (phase === 1) { phase = 2; cursor.classList.add('tap'); hl.classList.add('on'); } }
      else if (t < 4300) {
        cursor.classList.remove('tap');
        var k = ease((t - 1700) / 2600), p = qpt(a, b, k); place(p);
        preview.setAttribute('d', arc(a, p)); preview.classList.add('on');
        if (phase === 2) { phase = 3; showTip(b, '<b>2 · Tap where it’s going</b><span>Price and transit time appear instantly</span>'); }
      } else if (t < 5600) { place(b); if (phase === 3) { phase = 4; cursor.classList.add('tap'); } }
      else { stop(); return; }
      requestAnimationFrame(frame);
    }
    function stop() { demoOn = false; sec.classList.remove('mg-demo'); cursor.classList.remove('on', 'tap'); hl.remove(); clearPreview(); hideTip(); }
    demo.stop = stop;
    requestAnimationFrame(frame);
    try { sessionStorage.setItem('pt_map_demo', '1'); } catch (e) {}
  }

  function init() {
    sec = document.getElementById('prices');
    svg = sec && sec.querySelector('svg[role=img]');
    var picker = sec && sec.querySelector('.pt-route-picker-header');
    if (!svg || !picker || selects().length < 2) return false;
    wrap = svg.parentNode;
    layer = el('g', { 'class': 'mg-layer', 'pointer-events': 'none' }, svg);
    preview = el('path', { 'class': 'mg-prev', fill: 'none' }, layer);
    cursor = el('g', { 'class': 'mg-cur' }, layer);
    el('circle', { r: 20, 'class': 'mg-ring' }, cursor);
    el('path', { d: 'M0 0 L0 26 L7 20 L12 31 L17 29 L12 18 L21 18 Z', 'class': 'mg-ptr' }, cursor);
    tip = document.createElement('div'); tip.className = 'mg-tip'; tip.setAttribute('aria-hidden', 'true'); wrap.appendChild(tip);
    steps = document.createElement('div'); steps.className = 'mg-steps';
    steps.innerHTML = '<span><i>1</i>Pickup</span><span><i>2</i>Delivery</span><span><i>3</i>Your price</span>';
    picker.after(steps);
    var how = document.createElement('button'); how.type = 'button'; how.className = 'mg-how'; how.textContent = '▶ Show me how';
    picker.querySelector('button').before(how);
    how.addEventListener('click', function () { if (origin()) { picker.querySelector('button:last-child').click(); setTimeout(demo, 150); } else demo(); });
    svg.addEventListener('pointerover', onOver);
    svg.addEventListener('pointerout', onOut);
    svg.addEventListener('click', function () { if (demoOn && demo.stop) demo.stop(); afterChange(); }, true);
    sec.addEventListener('change', afterChange, true);
    sec.addEventListener('click', function (e) { if (e.target.closest('.pt-route-picker-header button:not(.mg-how)')) afterChange(); });
    syncSteps();
    var seen = false; try { seen = !!sessionStorage.getItem('pt_map_demo'); } catch (e) {}
    if (!seen && 'IntersectionObserver' in window) {
      var io = new IntersectionObserver(function (es) { if (es[0].isIntersecting) { io.disconnect(); setTimeout(demo, 600); } }, { threshold: 0.45 });
      io.observe(svg);
    }
    return true;
  }
  (function wait(n) { if (!init() && n < 80) setTimeout(function () { wait(n + 1); }, 150); })(0);
})();
