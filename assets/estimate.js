/* Instant estimate on any page: opens the quote pop-up right here, no scrolling, no page change.
   Uses the same distance and price formula as the homepage calculator. */
(function () {
  'use strict';
  var PT_C = {AL:[672,432],AK:[101,521],AZ:[208,382],CO:[332,290],FL:[775,516],GA:[736,428],IN:[665,269],KS:[456,309],ME:[919,94],MA:[897,172],MN:[525,132],NJ:[862,230],NC:[801,351],ND:[429,104],OK:[471,376],PA:[806,226],SD:[430,172],TX:[434,469],WY:[308,195],CT:[886,190],MO:[560,312],WV:[767,285],IL:[615,270],NM:[311,393],AR:[564,391],CA:[82,288],DE:[854,260],HI:[317,588],IA:[540,227],KY:[688,321],MD:[832,264],MI:[684,185],MS:[618,438],MT:[287,100],NH:[893,140],NY:[834,172],OH:[724,253],OR:[103,134],TN:[673,361],UT:[227,269],VA:[801,305],WA:[124,59],WI:[595,167],NE:[434,239],SC:[779,392],ID:[199,147],NV:[142,252],VT:[873,136],LA:[576,478],RI:[904,184]};
  var VMULT = {small:0.93,mid:1,large:1.06,ssuv:1.04,msuv:1.08,lsuv:1.15,mpick:1.14,lpick:1.2,dually:1.35,minivan:1.12,fvan:1.4,sports:1.05,exotic:1.12,moto:0.62,golf:0.7,boat:0};
  var NAMES = {AL:'Alabama',AZ:'Arizona',AR:'Arkansas',CA:'California',CO:'Colorado',CT:'Connecticut',DE:'Delaware',FL:'Florida',GA:'Georgia',ID:'Idaho',IL:'Illinois',IN:'Indiana',IA:'Iowa',KS:'Kansas',KY:'Kentucky',LA:'Louisiana',ME:'Maine',MD:'Maryland',MA:'Massachusetts',MI:'Michigan',MN:'Minnesota',MS:'Mississippi',MO:'Missouri',MT:'Montana',NE:'Nebraska',NV:'Nevada',NH:'New Hampshire',NJ:'New Jersey',NM:'New Mexico',NY:'New York',NC:'North Carolina',ND:'North Dakota',OH:'Ohio',OK:'Oklahoma',OR:'Oregon',PA:'Pennsylvania',RI:'Rhode Island',SC:'South Carolina',SD:'South Dakota',TN:'Tennessee',TX:'Texas',UT:'Utah',VT:'Vermont',VA:'Virginia',WA:'Washington',WV:'West Virginia',WI:'Wisconsin',WY:'Wyoming',DC:'Washington DC'};
  var VEH = [['small','Small car'],['mid','Midsize car'],['large','Large car'],['ssuv','Small SUV'],['msuv','Midsize SUV'],['lsuv','Large SUV'],['mpick','Medium pickup'],['lpick','Large pickup'],['dually','Dually pickup'],['minivan','Minivan'],['fvan','Full-size van'],['sports','Sports car'],['exotic','Hypercar'],['moto','Motorcycle'],['golf','Golf cart'],['boat','Boat']];
  function miles(a, b) { var p = PT_C[a], q = PT_C[b]; return a === b ? 250 : Math.max(180, Math.round(Math.hypot(p[0] - q[0], p[1] - q[1]) * 3.55 / 10) * 10); }
  function price(m, mult) { var rate = m < 400 ? 1.25 : m < 900 ? 0.85 : m < 1600 ? 0.62 : 0.5; return Math.round((190 + m * rate) * mult * 0.86 / 5) * 5; }
  function stateOf(v) {
    var s = (v || '').toUpperCase().trim(), m = s.match(/(?:^|[, ]+)([A-Z]{2})(?:\s+\d{5}(?:-\d{4})?)?$/);
    if (m && NAMES[m[1]]) return Promise.resolve(m[1]);
    var full = Object.keys(NAMES).find(function (k) { return NAMES[k].toUpperCase() === s; });
    if (full) return Promise.resolve(full);
    return (window.patmosResolvePlace ? window.patmosResolvePlace(v) : Promise.resolve(null)).then(function (r) { return r && r.state; });
  }
  function vehKey(name) { var f = VEH.filter(function (v) { return v[1] === name; })[0]; return f ? f[0] : 'mid'; }

  /* Start the quote pop-up. q: {from, to, veh (name), date, trip, carrier} */
  function start(q) {
    return Promise.all([stateOf(q.from), stateOf(q.to)]).then(function (st) {
      var a = st[0], b = st[1], key = vehKey(q.veh || 'Midsize car'), mult = VMULT[key];
      if (!a || !b) return modal(q, 'Choose a city from the list or enter a 5-digit ZIP code.');
      if (!mult || a === b || a === 'AK' || a === 'HI' || b === 'AK' || b === 'HI') return modal(q, 'This shipment needs custom pricing — call us at (839) 866-3909 and we’ll price it in a minute.');
      try { localStorage.setItem('pt_last_quote', JSON.stringify({ from: q.from, to: q.to, veh: q.veh || 'Midsize car', date: q.date || '', carrier: q.carrier || 'open', trip: q.trip || 'one' })); } catch (e) {}
      var m = miles(a, b), round = q.trip === 'round', leg = price(m, mult);
      closeModal();
      if (window.dataLayer) window.dataLayer.push({ event: 'quote_start', quote_page: location.pathname });
      if (!window.patmosStartFlow) return modal(q, 'The estimate is loading — try again in a second.');
      window.patmosStartFlow({ from: q.from, to: q.to, vehicle: q.veh || 'Midsize car', vehKey: key, carrier: q.carrier || 'open', pickup: q.date || '', returnDate: '', roundTrip: round,
        miles: m, price: round ? leg * 2 : leg, origin: a, destination: b });
    });
  }

  /* Quick pop-up for when we don't know the route yet */
  var box;
  function closeModal() { if (box) { box.remove(); box = null; document.documentElement.style.overflow = ''; } }
  function modal(q, msg) {
    closeModal(); q = q || {};
    box = document.createElement('div'); box.className = 'qe'; box.setAttribute('role', 'dialog'); box.setAttribute('aria-modal', 'true'); box.setAttribute('aria-label', 'Get your instant estimate');
    var opts = VEH.map(function (v) { return '<option' + ((q.veh || 'Midsize car') === v[1] ? ' selected' : '') + '>' + v[1] + '</option>'; }).join('');
    var esc = function (s) { return String(s || '').replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };
    box.innerHTML = '<div class="qe-card"><button type="button" class="qe-x" aria-label="Close">×</button><div class="qe-k">Instant estimate</div><h2>Where are we shipping?</h2><p class="qe-s">Price in about a minute. $0 to book.</p>' +
      '<form class="qe-f" novalidate><div class="pf"><label class="qe-l"><span>From</span><input name="from" required data-quote-location autocomplete="off" role="combobox" aria-autocomplete="list" aria-expanded="false" aria-controls="qe-pf" placeholder="City, state or ZIP" value="' + esc(q.from) + '"></label><div class="patmos-place-list" id="qe-pf" role="listbox" hidden></div></div>' +
      '<div class="pf"><label class="qe-l"><span>To</span><input name="to" required data-quote-location autocomplete="off" role="combobox" aria-autocomplete="list" aria-expanded="false" aria-controls="qe-pt" placeholder="City, state or ZIP" value="' + esc(q.to) + '"></label><div class="patmos-place-list" id="qe-pt" role="listbox" hidden></div></div>' +
      '<label class="qe-l"><span>Vehicle</span><select name="veh">' + opts + '</select></label>' + (msg ? '<p class="qe-msg">' + esc(msg) + '</p>' : '') +
      '<button class="qbtn" type="submit">Start my estimate →</button><p class="consent-note">✓ No credit card · ✓ $0 to book</p></form></div>';
    document.body.appendChild(box); document.documentElement.style.overflow = 'hidden';
    var f = box.querySelector('form');
    box.addEventListener('click', function (e) { if (e.target === box || e.target.closest('.qe-x')) closeModal(); });
    f.addEventListener('submit', function (e) { e.preventDefault(); if (!f.from.value.trim()) return f.from.focus(); if (!f.to.value.trim()) return f.to.focus(); start({ from: f.from.value.trim(), to: f.to.value.trim(), veh: f.veh.value, date: q.date, trip: q.trip, carrier: q.carrier }); });
    setTimeout(function () { (f.from.value ? (f.to.value ? f.querySelector('button[type=submit]') : f.to) : f.from).focus({ preventScroll: true }); }, 30);
  }
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') closeModal(); });

  window.patmosEstimate = function (q) { q = q || {}; if (q.from && q.to) return start(q); modal(q); };
})();
