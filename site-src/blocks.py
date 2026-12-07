"""Homepage-style building blocks for the content pages."""
import json, os, heapq, math, re
from core import *
from icons import *

_GEO = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'geo.json')))
RN, RE_ = _GEO['rn'], _GEO['re']
STATE_NAMES = {'FL': 'Florida', 'CA': 'California'}

# ---- vehicles (same list and multipliers as the homepage calculator) ----
VGROUPS = [
 ('CARS', [('small', 'Small car', .93), ('mid', 'Midsize car', 1), ('large', 'Large car', 1.06)]),
 ('SUVS', [('ssuv', 'Small SUV', 1.04), ('msuv', 'Midsize SUV', 1.08), ('lsuv', 'Large SUV', 1.15)]),
 ('PICKUP TRUCKS', [('mpick', 'Medium pickup', 1.14), ('lpick', 'Large pickup', 1.2), ('dually', 'Dually pickup', 1.35)]),
 ('VANS', [('minivan', 'Minivan', 1.12), ('fvan', 'Full-size van', 1.4)]),
 ('PERFORMANCE', [('sports', 'Sports car', 1.05), ('exotic', 'Hypercar', 1.12)]),
 ('OTHERS', [('moto', 'Motorcycle', .62), ('golf', 'Golf cart', .7), ('boat', 'Boat', 0)]),
]
VLIST = [v for g in VGROUPS for v in g[1]]
VGROUP_OF = {v[0]: g[0] for g in VGROUPS for v in g[1]}

def vprice(miles, mult, mode='open'):
    if not mult: return 0
    return int(round(price(miles) * mult * (1.45 if mode == 'enclosed' else 1) / 5) * 5)

ICON = {
 'pin': '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><path d="M12 21s7-6 7-11a7 7 0 0 0-14 0c0 5 7 11 7 11zM12 12a2 2 0 1 0 0-4 2 2 0 0 0 0 4z"/></svg>',
 'cal': '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="5" width="18" height="16" rx="3"/><path d="M3 10h18M8 3v4M16 3v4"/></svg>',
 'chev': '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>',
 'phone': '<svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg>',
 'bolt': '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><path d="M13 2 4 14h7l-1 8 9-12h-7z"/></svg>',
 'card': '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><rect x="2" y="5" width="20" height="14" rx="2"/><path d="M2 10h20"/></svg>',
 'shield': '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><path d="M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6z"/><path d="m9 12 2 2 4-4"/></svg>',
 'gps': '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><path d="M12 21s7-6 7-11a7 7 0 0 0-14 0c0 5 7 11 7 11z"/><circle cx="12" cy="10" r="2.5"/></svg>',
 'truck': '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><path d="M2 7h11v9H2zM13 10h4l3 3v3h-7z"/><circle cx="6" cy="17.5" r="1.8"/><circle cx="16.5" cy="17.5" r="1.8"/></svg>',
}

# ---- quote form (mirrors the homepage hero form) --------------------------
_fid = [0]
def hform(title='Get your instant<br>car shipping quote', frm='', to='', duck=True, compact=False, cid=None):
    _fid[0] += 1
    n = _fid[0]
    groups = ''.join(f'<div class="vg"><span class="vgn">{g}</span><div class="vgi">' + ''.join(
        f'<button type="button" class="vopt{" on" if k == "mid" else ""}" data-veh="{name}" data-key="{k}"><img src="@/assets/cutout-{k}.webp" alt="" width="137" height="57" loading="lazy">{name}</button>' for k, name, m in items) + '</div></div>' for g, items in VGROUPS)
    duck_html = '<img class="duck-perch dax-bob" src="@/assets/dax-mascot.webp" alt="Dax, the Patmos mascot" width="480" height="474">' if duck else ''
    return f'''<div class="hq{" hq-c" if compact else ""}"{f' id="{cid}"' if cid else ''}>{duck_html}
<form class="qform hq-card" data-home="@/" novalidate>
<div class="hq-title">{title}</div>
<div class="pf"><label class="fi"><span class="ic b">{ICON["pin"]}</span><span class="fl"><span>From</span><input inputmode="search" name="from" required data-quote-location autocomplete="off" role="combobox" aria-autocomplete="list" aria-expanded="false" aria-controls="pl-f{n}" placeholder="City or state, e.g. Miami, FL" value="{esc(frm)}"></span></label><div class="patmos-place-list" id="pl-f{n}" role="listbox" aria-label="Suggested locations" hidden></div></div>
<div class="pf"><label class="fi"><span class="ic o">{ICON["pin"]}</span><span class="fl"><span>To</span><input inputmode="search" name="to" required data-quote-location autocomplete="off" role="combobox" aria-autocomplete="list" aria-expanded="false" aria-controls="pl-t{n}" placeholder="City or state, e.g. Los Angeles, CA" value="{esc(to)}"></span></label><div class="patmos-place-list" id="pl-t{n}" role="listbox" aria-label="Suggested locations" hidden></div></div>
<div class="pf vsel"><button type="button" class="fi vbtn" aria-expanded="false"><img src="@/assets/cutout-mid.webp" alt="" width="64" height="34"><span class="fl"><span>Vehicle</span><b>Midsize car</b></span><span class="chev">{ICON["chev"]}</span></button>
<input type="hidden" name="veh" value="Midsize car"><div class="vpanel" hidden>{groups}</div></div>
<label class="fi pf"><span class="ic n">{ICON["cal"]}</span><span class="fl"><span>Pickup date</span><input type="date" name="date" aria-label="Pickup date"></span></label>
<div class="seg2"><input type="radio" id="ow{n}" name="trip" value="one" checked><label for="ow{n}">One way</label><input type="radio" id="rt{n}" name="trip" value="round"><label for="rt{n}">Round trip</label></div>
<div class="seg2"><input type="radio" id="oc{n}" name="carrier" value="open" checked><label for="oc{n}">Open carrier</label><input type="radio" id="ec{n}" name="carrier" value="enclosed"><label for="ec{n}">Enclosed carrier</label></div>
<button class="qbtn" type="submit">Get My Instant Quote →</button>
<p class="qtl">✓ No credit card &nbsp; ✓ No spam calls &nbsp; ✓ Free to compare</p>
<p class="consent-note">By continuing you agree to our <a href="@/privacy-policy/">Privacy policy</a>.</p>
</form></div>'''

# ---- homepage-style hero ----------------------------------------------------
FEATURES = [('bolt', 'Price in 60 sec', 'No credit card'), ('card', '$0 to book', 'Nothing upfront'), ('shield', 'Insured carriers', 'Fully vetted'), ('gps', 'Live GPS', 'Door to door')]
def hero(crumbs, pill, pill2, h1, lead, bg, bg_alt, form_html=None, extra='', feats=FEATURES, bg_is_asset=False, tone=''):
    if bg_is_asset:
        bgimg = f'<img class="hh-bg" src="@/assets/{bg}" alt="{esc(bg_alt)}" fetchpriority="high">'
    else:
        bgimg = img(bg, bg_alt, cls='hh-bg', eager=True, sizes='100vw')
    _m = {'bolt': 'bolt', 'card': 'card', 'shield': 'shield', 'gps': 'pin'}
    fe = ''.join(f'<li><span class="fic">{di(_m.get(i, i), 22, "di dl")}</span><span><b>{a}</b><small>{b}</small></span></li>' for i, a, b in feats)
    return f'''<section class="hh {tone}">{bgimg}<div class="wrap hh-in">{crumbs_html(crumbs) if crumbs else '<div style="height:22px"></div>'}
<div class="hh-grid"><div class="hh-copy">
<div class="hh-pill"><span class="p1">{ICON["pin"]} {pill}</span><span class="p2">{pill2}</span></div>
<h1>{h1}</h1>
<p class="hh-lead">{lead}</p>
<div class="hh-call"><a class="hh-tel" href="tel:{TEL}">{ICON["phone"]} {PHONE}</a><span>Talk to a shipping specialist —<br>real people, 7 days a week.</span></div>
<ul class="hh-feats">{fe}</ul>{extra}</div>
<div class="hh-form" id="quote">{form_html if form_html is not None else hform()}</div></div></div></section>'''

# ---- route ticket (homepage "Where are you shipping from?" style) ------------
def ticket(a_ab, b_ab, a_city, b_city, miles_, days_, price_, href, dark=False, cls=''):
    return f'''<a class="tk{" dk" if dark else ""} {cls}" href="{href}" data-from="{esc(a_city)}, {a_ab}" data-to="{esc(b_city)}, {b_ab}"><div class="tk-l"><div class="tk-r"><span>From</span><span>To</span></div>
<div class="tk-c"><b>{a_ab}</b><i><span>{ICON["truck"]}</span></i><b class="to">{b_ab}</b></div>
<div class="tk-r tk-n"><span>{esc(a_city)}</span><span>{esc(b_city)}</span></div>
<div class="tk-chips"><span>~{miles_:,} mi</span><span>{days_}</span></div></div>
<div class="tk-s"><small>From</small><b>{money(price_)}</b><em>Estimate this route →</em></div></a>'''

# ---- US map with route --------------------------------------------------------
def _node(city, st):
    for i, n in enumerate(RN):
        if n[2] == city and n[3] == st: return i
    raise KeyError(city)
_ADJ = None
def route_nodes(a, b):
    global _ADJ
    if _ADJ is None:
        _ADJ = [[] for _ in RN]
        for i, j in RE_:
            w = math.hypot(RN[i][0] - RN[j][0], RN[i][1] - RN[j][1]); _ADJ[i].append((j, w)); _ADJ[j].append((i, w))
    dist = {a: 0}; prev = {}; pq = [(0, a)]
    while pq:
        d, u = heapq.heappop(pq)
        if u == b: break
        if d > dist.get(u, 1e18): continue
        for v, w in _ADJ[u]:
            if d + w < dist.get(v, 1e18): dist[v] = d + w; prev[v] = u; heapq.heappush(pq, (d + w, v))
    path = [b]
    while path[-1] != a: path.append(prev[path[-1]])
    return path[::-1]

def route_for(a_city, a_st, b_city, b_st):
    return route_nodes(_node(a_city, a_st), _node(b_city, b_st))

def waypoints(path, k=4):
    mids = path[1:-1]
    if len(mids) <= k: return [RN[i] for i in mids]
    return [RN[mids[round(i * (len(mids) - 1) / (k - 1))]] for i in range(k)]

CONTEXT_CITIES = [('Seattle', 'WA'), ('San Francisco', 'CA'), ('Denver', 'CO'), ('Salt Lake City', 'UT'), ('Minneapolis', 'MN'), ('Chicago', 'IL'), ('Dallas', 'TX'),
                  ('Atlanta', 'GA'), ('Washington', 'DC'), ('New York', 'NY'), ('Boston', 'MA'), ('Kansas City', 'MO'), ('Nashville', 'TN'), ('Las Vegas', 'NV')]
def us_map(routes, hi_states=(), dots=(), aria='Route map', show_roads=True, checkpoints=True):
    """routes: list of (path_node_indexes, primary_bool)."""
    states = ''.join(f'<path d="{d}" class="{"hi" if ab in hi_states else ""}"><title>{ab}</title></path>' for ab, d in _GEO['geo'] if ab not in ('AK', 'HI'))
    roads = ''
    if show_roads:
        roads = '<g class="roads">' + ''.join(f'<line x1="{RN[i][0]}" y1="{RN[i][1]}" x2="{RN[j][0]}" y2="{RN[j][1]}"/>' for i, j in RE_) + '</g>'
    rt, pins, labels = '', '', ''
    seen = set(); used = set()
    for idx, (path, primary) in enumerate(routes):
        d = 'M' + ' L'.join(f'{RN[i][0]} {RN[i][1]}' for i in path)
        cls = 'rt p' if primary else 'rt s'
        rt += f'<path d="{d}" class="{cls}-c"/><path d="{d}" class="{cls}"/>'
        if primary:
            rt += f'<g class="truckdot"><circle r="9"/><path class="in" d="M-5 2.5v-5h5.5v5zM.5 2.5V-1h3l2 1.8v1.7z"/><animateMotion dur="12s" repeatCount="indefinite" path="{d}" rotate="0"/></g>'
            if checkpoints and len(routes) == 1:
                for w in waypoints(path):
                    x, y, name, st = w
                    used.add(name)
                    pins += f'<g class="pin w" transform="translate({x} {y})"><circle r="4.5"/></g>'
                    labels += f'<text class="lbl sm" x="{x}" y="{y + 20}" text-anchor="middle">{name}</text>'
        for end, kind in ((path[0], 'a'), (path[-1], 'b')):
            if (end, kind) in seen: continue
            seen.add((end, kind))
            x, y, name, st = RN[end]
            used.add(name)
            pins += f'<g class="pin {kind}" transform="translate({x} {y})"><circle r="{10 if primary else 6}"/><text y="4">{"A" if kind == "a" and primary else "B" if primary else ""}</text></g>'
            if primary or idx < 8:
                dx = -13 if x > 480 else 13
                anchor = 'end' if x > 480 else 'start'
                labels += f'<text class="lbl" x="{x + dx}" y="{y - 12}" text-anchor="{anchor}">{name}</text>'
    for name, st in dots:
        i = _node(name, st); x, y = RN[i][0], RN[i][1]
        used.add(name)
        pins += f'<g class="pin c" transform="translate({x} {y})"><circle r="6"/></g>'
        labels += f'<text class="lbl" x="{x + 10}" y="{y + 4}">{name}</text>'
    ctx = ''
    for name, st in CONTEXT_CITIES:
        if name in used: continue
        try: i = _node(name, st)
        except KeyError: continue
        x, y = RN[i][0], RN[i][1]
        ctx += f'<g class="ctx"><circle cx="{x}" cy="{y}" r="3"/><text x="{x + 6}" y="{y - 5}">{name}</text></g>'
    return f'<svg class="usmap" viewBox="10 20 940 575" role="img" aria-label="{esc(aria)}"><g class="st">{states}</g>{roads}<g class="ctxg">{ctx}</g>{rt}{pins}{labels}</svg>'

# ---- highway plan ("трасса"): interstates, checkpoints with mileage, states crossed
SHIELD = lambda n: (f'<span class="shield{" us" if n.startswith("US") else ""}" title="{n}"><svg viewBox="0 0 40 42" aria-hidden="true"><path d="M3 4c6 2 11 2 17-2 6 4 11 4 17 2 2 10 1 22-3 28-4 5-9 7-14 9-5-2-10-4-14-9C2 26 1 14 3 4z"/></svg><b>{n.split("-")[1]}</b></span>')
def highway_plan(path, route_html, miles_, a_label, b_label):
    hw = []
    for h in re.findall(r'\b((?:I|US)-\d+)\b', route_html):
        if h not in hw: hw.append(h)
    hw = hw[:5]
    sts = []
    for i in path:
        if RN[i][3] not in sts: sts.append(RN[i][3])
    pts = [RN[i] for i in path]
    seg = [0.0]
    for p0, p1 in zip(pts, pts[1:]): seg.append(seg[-1] + math.hypot(p1[0] - p0[0], p1[1] - p0[1]))
    tot = seg[-1] or 1
    wps = waypoints(path)
    stops = [(a_label, 0)]
    for w in wps:
        k = next(j for j, p in enumerate(pts) if p is w)
        stops.append((f'{w[2]}, {w[3]}', int(round(seg[k] / tot * miles_ / 10) * 10)))
    stops.append((b_label, miles_))
    from content.data import days as _days
    lo, hi = [int(x) for x in re.findall(r'\d+', _days(miles_))[:2]]
    lis = ''
    for n, (name, mi) in enumerate(stops):
        cls = 'a' if n == 0 else 'b' if n == len(stops) - 1 else ''
        when = 'Pickup · day 1' if n == 0 else f'Mile {mi:,} · day {lo}–{hi}' if cls == 'b' else f'Mile {mi:,} · day {1 + round(mi / miles_ * (lo - 1))}'
        lis += f'<li class="{cls}"><i></i><b>{esc(name)}</b><small>{when}</small></li>'
    shields = ''.join(SHIELD(h) for h in hw)
    stc = ''.join(f'<span>{s_}</span>' for s_ in sts)
    return f'''<div class="hwy"><div class="hwy-h"><div><small>Highway plan</small><b>{esc(a_label)} → {esc(b_label)}</b></div><div class="shields">{shields}</div></div>
<ol class="hwy-line">{lis}</ol><div class="hwy-st"><small>States crossed</small>{stc}<span class="hwy-n">{len(sts)} states · ~{miles_:,} mi</span></div></div>'''

# ---- sections -----------------------------------------------------------------
BRANDS_A = ['Tesla', 'BMW', 'Mercedes-Benz', 'Jeep', 'Ram', 'Nissan', 'Hyundai', 'Kia', 'Toyota']
BRANDS_B = ['Honda', 'Ford', 'Chevrolet', 'Audi', 'Lexus', 'Porsche', 'Subaru', 'Volkswagen', 'GMC']
def brands(title='We ship <span class="u">every</span> make and model', sub='From a family Honda to a Lamborghini — door to door, on open or enclosed carriers.'):
    row = lambda L: ''.join(f'<span class="br"><img src="@/assets/brand-{b.lower()}.webp" alt="" loading="lazy" width="74" height="29">{b}</span>' for b in L * 6)  # 3 copies per half: no gap even on very wide screens
    kinds = ['Sedans', 'SUVs', 'Pickups', 'EVs', 'Classics', 'Exotics', 'Motorcycles', 'Non-runners']
    chips = ''.join(f'<span>{k}</span>' for k in kinds)
    return f'''<section class="brands"><div class="wrap"><div class="brands-h"><span class="kpill">Every make · every model</span><h2>{title}</h2><p>{sub}</p><div class="bkinds">{chips}</div></div></div>
<div class="mq" data-mq><div class="mq-row">{row(BRANDS_A)}</div></div><div class="mq" data-mq><div class="mq-row r">{row(BRANDS_B)}</div></div></section>'''

def section_head(kicker, title, sub='', center=False, dark=False):
    k = f'<span class="kpill">{kicker}</span>' if kicker else ''
    return f'<div class="sh{" c" if center else ""}">{k}<h2>{title}</h2>{f"<p>{sub}</p>" if sub else ""}</div>'

def process(a='Chicago, IL', b='Phoenix, AZ', p=1120, title='Ship your car in <span class="u">3 simple steps</span>'):
    return f'''<section class="sec proc"><div class="wrap">{section_head("Our process", title, "From your price to your keys — here is exactly what happens.")}
<div class="proc-g">
<div class="pc"><div class="pc-m m1"><div class="mr"><span>● {esc(a)}</span><span>{esc(b)} ●</span></div><div class="chips"><span>Midsize car</span><span>Open carrier</span></div><small>YOUR PRICE</small><div class="pp">{money(p)} <em>All-in</em></div><div class="pb">Book now · $0 today</div></div>
<span class="pn">1</span><small class="ps">STEP 01</small><h3>Get your quote &amp; book</h3><p>Enter pickup and delivery ZIP codes, your vehicle and date. Your all-in price appears instantly — book online or by phone with $0 down.</p><div class="tags"><span>Instant price</span><span>No credit card</span><span>$0 to book</span></div></div>
<div class="pc"><div class="pc-m m2"><div class="mr"><b>Pickup inspection</b><span class="ok">6/6 photos</span></div><div class="grid6">{"".join(f'<span>{x}</span>' for x in ["Front", "Rear", "Left", "Right", "Roof", "Odometer"])}</div><div class="sig">✍ Signed by you &amp; the driver</div></div>
<span class="pn">2</span><small class="ps">STEP 02</small><h3>We pick up your car</h3><p>Your driver photographs every side of the car with you, both sign the bill of lading, and the car is loaded and strapped down.</p><div class="tags"><span>6-angle photos</span><span>Signed inspection</span><span>Secured on deck</span></div></div>
<div class="pc"><div class="pc-m m3"><div class="mr"><b>Order #PT-48291</b><span class="ok">Delivered</span></div><ul><li>Picked up · {esc(a)}</li><li>GPS · on route</li><li>GPS · halfway</li><li class="last">Delivered · {esc(b)}</li></ul><div class="pb g">Final inspection passed</div></div>
<span class="pn">3</span><small class="ps">STEP 03</small><h3>Track it to your door</h3><p>Follow the truck with live updates, then check the car together at delivery against the pickup photos, sign off and drive away.</p><div class="tags"><span>Live GPS</span><span>Text alerts</span><span>Door to door</span></div></div>
</div></div></section>'''

def map_section(title, sub, svg, side_html, kicker='Route map', tone='n', below=''):
    return f'''<section class="sec mapsec {tone}"><div class="wrap">{section_head(kicker, title, sub)}
<div class="map-g"><div class="map-card">{svg}<div class="legend"><span><i class="l1"></i>Your route</span><span><i class="l2"></i>Interstates</span><span><i class="l3"></i>Pickup / delivery</span><span><i class="l4"></i>GPS checkpoint</span></div></div><div class="map-side">{side_html}</div></div>{below}</div></section>'''

def tracking_card(a_name, b_name, wps, miles_, days_):
    rows = [f'<li class="done"><b>Picked up · {esc(a_name)}</b><span>Day 1 · signed inspection, 6 photos</span></li>']
    n = len(wps)
    for i, w in enumerate(wps):
        day = 1 + round((i + 1) * (int(days_.split("–")[0]) - 1) / (n + 1)) if n else 2
        rows.append(f'<li class="done"><b>GPS · {w[2]}, {w[3]}</b><span>Day {max(2, day)} · on schedule</span></li>')
    rows.append(f'<li class="end"><b>Delivered · {esc(b_name)}</b><span>Day {days_.split("–")[1].replace(" days", "")} or sooner · final inspection</span></li>')
    return f'''<div class="trk"><div class="trk-h"><div><small>Sample order · {esc(a_name)} → {esc(b_name)}</small><b>~{miles_:,} miles · {days_}</b></div><span class="live">● Live GPS</span></div><ul>{"".join(rows)}</ul>
<p class="fine">Illustration of a typical trip on this route. Actual checkpoints depend on the carrier’s load.</p></div>'''

def vehicles(miles_, route_label, quote_href='#quote'):
    tiles = ''.join(f'<button type="button" class="vt{" on" if k == "mpick" else ""}" data-k="{k}" data-n="{n}" data-g="{VGROUP_OF[k]}" data-o="{vprice(miles_, m)}" data-e="{vprice(miles_, m, "enclosed")}"><img src="@/assets/cutout-{k}.webp" alt="" loading="lazy" width="137" height="57"><span>{n}</span></button>' for k, n, m in VLIST)
    o, e = vprice(miles_, 1.14), vprice(miles_, 1.14, 'enclosed')
    return f'''<section class="sec vex"><div class="wrap">{section_head("", 'From a daily driver to a <span class="hlb u">hypercar</span>', f"Tap your vehicle — we'll show what it costs to ship {route_label}.")}
<div class="vex-g" data-vex><div class="vt-grid">{tiles}</div>
<div class="vsel-card"><div class="vimg"><img src="@/assets/studio-mpick.webp" alt="Medium pickup truck" loading="lazy" width="1435" height="736"></div>
<small class="vg-name">PICKUP TRUCKS</small><h3 class="v-name">Medium pickup</h3>
<div class="vp"><div><small>Open carrier</small><b class="v-o">{money(o)}</b></div><div><small>Enclosed carrier</small><b class="v-e">{money(e)}</b></div></div>
<p class="v-tip">Ships on open or enclosed carriers, door to door. Prices are estimates for this route; your quote confirms the exact price.</p>
<a class="qbtn sm v-cta" href="{quote_href}" data-quote-veh="Medium pickup">Quote my <span class="v-n2">Medium pickup</span></a></div></div></div></section>'''

OPTS = [
 ('open', 'Open', 'Best value', 'open-carrier', 'Open auto transport', 'The most affordable, everyday option for standard vehicles. Your car rides on a multi-car carrier — a reliable, cost-effective way to ship your car anywhere in the U.S.', [('Affordability', 95), ('Protection', 60), ('Pickup speed', 80)], ['Lower cost', 'Trusted & safe', 'Nationwide'], 'open-auto-transport/', 'MOST POPULAR'),
 ('enclosed', 'Enclosed', 'Full protection', 'enclosed-gt3rs', 'Enclosed auto transport', 'A fully covered trailer shields your car from weather, sun and road debris. Lift-gate loading and soft straps for luxury, classic and low-clearance cars.', [('Affordability', 60), ('Protection', 98), ('Pickup speed', 70)], ['Weather-proof', 'Lift gate', 'Higher coverage'], 'enclosed-auto-transport/', 'PREMIUM'),
 ('expedited', 'Expedited', 'Fastest pickup', 'how-long-does-car-shipping-take', 'Expedited car shipping', 'Priority pickup planned around your date — typically within 1–2 days where carriers are available. For closings, job starts and short-notice orders.', [('Affordability', 72), ('Protection', 65), ('Pickup speed', 98)], ['Priority pickup', 'Locked date', 'One coordinator'], 'expedited-car-shipping/', 'FASTEST'),
]
def options(miles_, a_label, b_label, active='open'):
    cards, panels = '', ''
    for k, nm, sub, im, title, desc, bars, chips, href, badge in OPTS:
        pr = price(miles_, mode=k)
        on = ' on' if k == active else ''
        cards += f'<button type="button" class="oc{on}" data-o="{k}"><span class="oi oi-{k}"></span><span class="on"><b>{nm}</b><small>{sub}</small></span><span class="op"><small>From</small><b>{money(pr)}</b></span></button>'
        pic = f'<img src="@/assets/open-carrier.webp" alt="Open car carrier loaded with cars" loading="lazy" width="1376" height="768">' if im == 'open-carrier' else img(im, title, sizes='(max-width:900px) 100vw, 800px')
        bh = ''.join(f'<div class="bar"><span>{l}</span><i><em style="width:{v}%"></em></i><b>{v}%</b></div>' for l, v in bars)
        ch = ''.join(f'<span>{c}</span>' for c in chips)
        panels += f'''<div class="opp{on}" data-p="{k}"><div class="opp-img">{pic}</div><div class="opp-b"><div><span class="badge">{badge}</span><h3>{title}</h3><p>{desc}</p><div class="ochips">{ch}</div><a class="olink" href="@/{href}">Learn about {nm.lower()} transport →</a></div>
<div><div class="bars">{bh}</div><div class="omini"><div class="mr">{ICON["pin"]} {esc(a_label)} → {esc(b_label)}</div><div class="mr2"><span><small>From</small><b>{money(pr)}</b></span><a class="hbtn" href="#quote">Book Now →</a></div></div></div></div></div>'''
    return f'''<section class="sec opts"><div class="wrap">{section_head("Transport options", 'Open, <span class="u">enclosed</span> or expedited?', center=True)}
<div class="opts-g" data-opts><div class="oc-list">{cards}</div><div class="opp-wrap">{panels}</div></div></div></section>'''

def compare():
    rows = [('dollar', 'Your price', 'Lowball quote that grows by $200–400 after you book', 'Price in your quote is final — written in your order'),
            ('card', 'Deposit', 'Card charged the day you book, truck or not', '$0 until a carrier is confirmed for your car'),
            ('shield', 'Who hauls it', 'Load posted to any truck on a load board', 'Carrier with active USDOT/MC and cargo insurance we checked'),
            ('cal', 'Pickup day', '“Sometime next week” — wait at home', 'A pickup window you approve, driver calls 1 hour ahead'),
            ('pin', 'Where is my car?', 'Call and wait on hold to find out', 'GPS on your phone + text at pickup, en route and delivery'),
            ('camera', 'If there is damage', 'Your word against the driver', 'Dated photos at pickup and delivery, signed by both sides'),
            ('user', 'Who you talk to', 'A new agent on every call', 'One named coordinator, 7 days a week')]
    tr = ''.join(f'<div class="cr"><div class="ck"><span>{di(i, 20)}</span>{k}</div><div class="cb">✕ {b}</div><div class="cg">✓ {g}</div></div>' for i, k, b, g in rows)
    return f'''<section class="sec cmp"><div class="wrap"><div class="cmp-h"><h2>Car shipping<br><span class="u">without the guesswork</span></h2><p>Most bad car shipping stories start the same way. Here is what changes when you book with Patmos.</p></div>
<div class="cmp-g"><div class="ctab"><div class="cr ch"><div>What matters</div><div>The usual way</div><div class="cg"><img src="@/assets/patmos-logo.webp" alt="Patmos" width="750" height="217" loading="lazy"></div></div>{tr}</div>
<div class="chat"><div class="chat-h"><span class="av">JR</span><span><b>Your coordinator</b><small>● Online now</small></span></div><h3>One person, from quote to keys</h3>
<p class="b l">Hi! Your carrier is confirmed for Tuesday morning.</p><p class="b r">Can the driver come after 9?</p><p class="b l">Done — pickup window 9–11 AM. He’ll call 1 hour ahead.</p>
<img class="chat-duck" src="@/assets/dax-mascot.webp" alt="" width="480" height="474" loading="lazy"></div></div></div></section>'''

def tickets_section(groups, title='Where are you shipping from?', sub='', kicker=''):
    """groups: list of (tab_label, [ticket_html,...])"""
    tabs = ''.join(f'<button type="button" class="tt{" on" if i == 0 else ""}" data-t="{i}">{esc(lbl)}</button>' for i, (lbl, _) in enumerate(groups))
    panes = ''.join(f'<div class="tk-grid{" on" if i == 0 else ""}" data-tp="{i}">{"".join(t)}</div>' for i, (_, t) in enumerate(groups))
    return f'''<section class="sec tks"><div class="wrap"><div class="tks-h">{section_head(kicker, title, sub)}{f'<div class="tabs" role="tablist">{tabs}</div>' if len(groups) > 1 else ''}</div>{panes}</div></section>'''

def city_cards(items, title, sub=''):
    cards = ''.join(f'<a class="cc" href="@/{s}">{img(im, alt, sizes="(max-width:600px) 100vw, 300px")}<div class="cc-o"><small>{esc(tag)}</small><b>{esc(t)}</b><span>{esc(d)}</span></div></a>' for s, t, d, im, alt, tag in items)
    return f'<section class="sec ccs"><div class="wrap">{section_head("", title, sub)}<div class="cc-g">{cards}</div></div></section>'

def _faq_cat(q):
    ql = q.lower()
    if any(w in ql for w in ('cost', 'price', 'cheap', 'pay', 'fee', 'deposit', 'worth')): return 'Pricing'
    if any(w in ql for w in ('long', 'fast', 'time', 'when', 'month', 'date', 'delay', 'season')): return 'Timing'
    if any(w in ql for w in ('insur', 'damage', 'safe', 'legit', 'broker', 'carrier', 'military', 'register')): return 'Insurance & safety'
    return 'Vehicles & prep'

def faq_dark(items, title='Car shipping questions, <span class="hl">answered</span>'):
    cats = ['All'] + sorted({_faq_cat(q) for q, a in items}, key=['Pricing', 'Timing', 'Insurance & safety', 'Vehicles & prep'].index)
    chips = ''.join(f'<button type="button" class="fc{" on" if c == "All" else ""}" data-c="{c}">{c}</button>' for c in cats)
    qs = ''.join(f'<details data-c="{_faq_cat(q)}"{" open" if i == 0 else ""}><summary><span class="fn">{i + 1:02d}</span><span class="fq">{esc(q)}</span><span class="fx">+</span></summary><div class="a">{a}</div></details>' for i, (q, a) in enumerate(items))
    return f'''<section class="sec faqd" id="faq"><div class="wrap faqd-g"><div class="faqd-l"><h2>{title}</h2><div class="fcs">{chips}</div>
<label class="fs"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg><input type="search" placeholder="Search: insurance, price, motorcycle…" aria-label="Search questions"></label>
<div class="fhelp"><span>{ICON["phone"]}</span><p>Need a route price? <a href="#quote">Shipping estimate</a><br><a href="tel:{TEL}">{PHONE}</a></p></div></div>
<div class="faqd-r">{qs}<p class="fnone" hidden>No questions match. Call us — we answer that one live.</p></div></div></section>'''

def closing(title='Your car, your door.'):
    return f'''<section class="close" id="quote-close"><img class="close-bg" src="@/assets/original-cta.jpg" alt="Car carrier loaded with vehicles on a mountain highway" loading="lazy" width="1252" height="293"><div class="wrap close-in">
<div><h2>{title}</h2><form class="qform mini" data-home="@/"><label><span>From</span><input name="from" required data-quote-location autocomplete="off" role="combobox" aria-autocomplete="list" aria-expanded="false" aria-controls="pl-cf" placeholder="City or state"></label><div class="patmos-place-list" id="pl-cf" role="listbox" hidden></div>
<label><span>To</span><input name="to" required data-quote-location autocomplete="off" role="combobox" aria-autocomplete="list" aria-expanded="false" aria-controls="pl-ct" placeholder="City or state"></label><div class="patmos-place-list pr" id="pl-ct" role="listbox" hidden></div>
<button class="qbtn" type="submit">Get pricing →</button></form>
<p class="c60">Price in 60 seconds.</p><p class="cchk">✓ $0 to book &nbsp; ✓ Door to door &nbsp; ✓ Live GPS tracking</p></div>
<img class="close-duck dax-bob" src="@/assets/dax-mascot.webp" alt="" width="480" height="474" loading="lazy"></div></section>'''

def sticky_ticket(t_html):
    """Route coupon that slides in on scroll. Built from a ticket() so every page keeps its own route."""
    g = lambda pat: (re.search(pat, t_html, re.S) or [None, ''])[1]
    href = g(r'<a class="tk[^"]*" href="([^"]*)"')
    route_attrs = f'data-from="{g(r'data-from="([^"]*)"')}" data-to="{g(r'data-to="([^"]*)"')}"'
    a_ab, b_ab = g(r'<div class="tk-c"><b>([^<]*)</b>'), g(r'<b class="to">([^<]*)</b>')
    cities = re.findall(r'<div class="tk-r tk-n"><span>([^<]*)</span><span>([^<]*)</span>', t_html)
    a_c, b_c = cities[0] if cities else ('', '')
    chips = re.findall(r'<div class="tk-chips"><span>([^<]*)</span><span>([^<]*)</span>', t_html)
    mi, dy = chips[0] if chips else ('', '')
    pr = g(r'<div class="tk-s"><small>From</small><b>([^<]*)</b>')
    bars = ''.join(f'<i style="width:{w}px"></i>' for w in (2, 1, 3, 1, 2, 2, 1, 3, 1, 1, 2, 3, 1, 2, 1, 2))
    return f'''<div class="stk" hidden><div class="cp"><a class="cp-main" href="{href}" {route_attrs}><span class="cp-k">Your route pass</span>
<span class="cp-r"><b>{a_ab}</b><em>{ICON["truck"]}</em><b>{b_ab}</b></span><span class="cp-c">{a_c} → {b_c}</span><span class="cp-m">{mi} · {dy}</span></a>
<a class="cp-stub" href="{href}" {route_attrs}><small>From</small><b>{pr}</b><span>Get my quote →</span><span class="cp-bar">{bars}</span></a></div>
<button type="button" class="stk-x" aria-label="Close route pass">×</button></div>'''

def season_card(base, mult, label, months, dir_label):
    vals = [int(round(base * m / 5) * 5) for m in mult]
    lo, hi = min(vals), max(vals)
    bars = ''
    best = [months[i] for i, m in enumerate(mult) if m <= sorted(mult)[2]]
    for mo, v, m in zip(months, vals, mult):
        cls = 'pk' if m >= 1.1 else 'bz' if m >= .95 else 'qt'
        h = int(30 + 120 * (v - lo) / max(1, hi - lo))
        bars += f'<div class="sb"><small>${v/1000:.1f}k</small><i class="{cls}" style="height:{h}px"></i><span>{mo}</span></div>'
    return f'''<div class="seas"><div class="seas-h"><span class="sic">{ICON["cal"]}</span><div><b>{label}</b><small>Estimated price by month · {dir_label}</small></div><span class="best">Best: {", ".join(best[:3])}</span></div>
<div class="sbars" role="img" aria-label="Monthly price estimates">{bars}</div>
<div class="seas-l"><span><i class="qt"></i>Quiet — best prices</span><span><i class="bz"></i>Busy — book 1–2 weeks ahead</span><span><i class="pk"></i>Peak — book 2–3 weeks ahead</span></div></div>'''

def prose_layout(prose, aside):
    return f'<section class="sec prose-sec"><div class="wrap layout"><article class="prose">{prose}</article><aside class="aside">{aside}</aside></div></section>'

def aside_cta(title='Price your route', sub='All-in price in about a minute. $0 to book.'):
    return f'''<div class="acta"><img src="@/assets/dax-mascot.webp" alt="" width="480" height="474" loading="lazy"><h3>{title}</h3><p>{sub}</p><a class="hbtn" href="#quote">Get my free quote</a><a class="atel" href="tel:{TEL}">{ICON["phone"]} {PHONE}</a></div>'''

def links_box(title, items):
    return f'<div class="box"><h3>{title}</h3><ul>' + ''.join(f'<li><a href="@/{s}">{esc(t)}</a></li>' for s, t in items) + '</ul></div>'

TEAM = [
 ('peter', 'Peter', 'CEO & Founder', 'Sets the standard for every shipment: real prices, checked carriers and answering the phone.'),
 ('andrei', 'Andrei', 'General Manager', 'Runs day-to-day operations and makes sure every order moves from quote to keys on schedule.'),
 ('alan', 'Alan', 'Expediting Lead', 'Handles priority pickups and short-notice orders — the person who finds a truck when the date can’t move.'),
 ('jessica', 'Jessica', 'Customer Coordinator', 'Your single point of contact from booking to delivery, with updates at every step.'),
 ('diana', 'Diana', 'Dispatch Coordinator', 'Matches each car with a vetted carrier running your route and confirms the pickup window.'),
 ('william', 'William', 'Carrier Relations', 'Checks carrier authority and insurance and builds our network of reliable drivers.'),
]
def team(title='Meet the Patmos team', sub='Real people who answer the phone — 7 days a week.'):
    cards = ''.join(f'''<div class="tm"><div class="tm-ph"><span class="tm-in">{n[0]}</span><img src="@/assets/team/{k}.webp" alt="{n}, {r} at Patmos Car Shipping" loading="lazy" width="400" height="400" onerror="this.remove()"></div><b>{n}</b><small>{r}</small><p>{d}</p></div>''' for k, n, r, d in TEAM)
    return f'<section class="sec team"><div class="wrap">{section_head("Our people", title, sub)}<div class="tm-g">{cards}</div></div></section>'

# ---- trust: verifiable commitments, not invented numbers ------------------------------
TRUST = [
 ('card', '$0 to book', 'Nothing is charged when you book. You pay only once a carrier is assigned to your car.'),
 ('shield', 'Carrier checked first', 'Before dispatch we confirm the carrier’s active USDOT/MC authority and cargo insurance.'),
 ('doc', 'Price in writing', 'The price in your quote is the price written into your order — no surprise add-ons.'),
 ('camera', 'Photos at both ends', 'Six-angle photos at pickup and delivery, on a bill of lading you both sign.'),
 ('user', 'One coordinator', 'A named person from quote to keys — reachable by call or text, 7 days a week.'),
 ('pin', 'Live updates', 'Texts at pickup, en route and at delivery, plus GPS updates where the carrier offers them.'),
]
def trust(title='Why people trust Patmos <span class="u">with their car</span>', sub='Clear rules you can check — before, during and after the trip.'):
    cards = ''.join(f'<div class="tr-c"><span class="tr-n">{n + 1:02d}</span><span class="tr-i">{di(i, 26)}</span><b>{t}</b><p>{d}</p></div>' for n, (i, t, d) in enumerate(TRUST))
    return f'''<section class="sec trust"><div class="wrap">{section_head("Trust & safety", title, sub)}
<div class="tr-g"><div class="tr-cards">{cards}</div>
<div class="tr-side"><span class="tr-k">How we vet a carrier</span><h3>Every carrier passes the same check</h3>
<div class="tr-chk" aria-label="Example of the checks we run on a carrier"><div class="tr-chk-h"><span>{di("truck", 22, "di dl")}</span><div><b>Carrier check</b><small>Example of what we verify</small></div></div>
<ul><li><span>USDOT number</span><em>Verified</em></li><li><span>Operating authority (MC)</span><em>Active</em></li><li><span>Cargo insurance</span><em>On file</em></li><li><span>Safety record</span><em>Reviewed</em></li></ul></div>
<p class="tr-own">Want to check yourself? Ask your coordinator for the carrier’s USDOT number and look it up on the FMCSA <a href="https://safer.fmcsa.dot.gov/CompanySnapshot.aspx" rel="noopener" target="_blank">Company Snapshot</a>.</p>
<a class="olink" href="@/guides/car-shipping-insurance/">How car shipping insurance works →</a></div></div></div></section>'''

# ---- photo story: real-world look at the trip ---------------------------------------------
STORY = [
 ('img', 'how-to-ship-a-car-to-another-state', 'Loading at your door', 'The driver backs the ramp down on your street and loads the car with you there.', 'big'),
 ('img', 'car-shipping-insurance', 'Inspection & signatures', 'Every panel is checked and photographed before the bill of lading is signed.', ''),
 ('asset', 'open-carrier.webp', 'Mountain passes', 'Multi-car carriers stay on the interstates that are open all year.', ''),
 ('img', 'how-long-does-car-shipping-take', 'Sunset on I-10', 'About 400–500 miles a day under federal hours-of-service rules.', 'wide'),
 ('img', 'snowbird-car-shipping-florida', 'Into the Sunshine State', 'Snowbird season fills Florida-bound trucks from October to December.', 'wide'),
 ('img', 'enclosed-gt3rs', 'Enclosed for exotics', 'Lift-gate ramps and soft straps for sports, luxury and classic cars.', 'wide'),
]
def photo_story(title='On the road <span class="u">with your car</span>', sub='What the trip looks like, from your driveway to your new address.'):
    tiles = ''
    for kind, src, t, d, cls in STORY:
        pic = img(src, t, sizes='(max-width:700px) 100vw, 600px') if kind == 'img' else f'<img src="@/assets/{src}" alt="{esc(t)}" loading="lazy" decoding="async" width="1376" height="768">'
        tiles += f'<figure class="pht {cls}">{pic}<figcaption><b>{t}</b><span>{d}</span></figcaption></figure>'
    return f'<section class="sec pstory"><div class="wrap">{section_head("Photo story", title, sub)}<div class="pht-g">{tiles}</div></div></section>'

# ---- door-to-door coverage chips (unique per city pair) ---------------------------------------
def coverage(A, B):
    col = lambda C, lbl: f'<div class="cov-c"><small>{lbl}</small><b>{esc(C["name"])} area</b><div class="cov-ch">' + ''.join(f'<span>{esc(x)}</span>' for x in C['areas']) + f'</div><p><strong>Main roads:</strong> {C["hwy"]}.</p></div>'
    return f'<div class="cov">{col(A, "Pickup coverage")}{col(B, "Delivery coverage")}</div>'

# ---- deals & discounts --------------------------------------------------------------------
DEALS = [
 ('multi-car', 'cars', 'Multi-vehicle discount', 'Save up to 20%', ('asset', 'open-carrier.webp'),
  'Moving two or more vehicles? Every additional car ships at a lower rate — on the same truck when the route allows.',
  ['Lower rate for each extra vehicle', 'One coordinator, one schedule', 'For families, dealers and collectors', 'Open or enclosed, mix and match']),
 ('online', 'bolt', 'Book online & save', 'Save up to 20%', ('img', 'choose-car-shipping-company'),
  'Get your price and book right here on the site — the online rate is lower than booking by phone.',
  ['Instant online savings', 'Book any time, 24/7', 'Faster replies for online bookings']),
 ('guaranteed', 'cal', 'Guaranteed pickup date', 'Date locked in', ('img', 'how-long-does-car-shipping-take'),
  'Closing on a house or starting a job? We lock your pickup to the date you choose and plan the truck around it.',
  ['Pickup on the date you pick', 'Priority dispatch', 'No waiting, no rescheduling', 'Plan your move with confidence']),
 ('military', 'medal', 'Military discount', 'Save up to 20%', ('asset', 'mountain-volvo.webp'),
  'Thank you for your service. Active duty, reserve, veterans and military families get reduced rates — PCS moves included.',
  ['Reduced rates for all branches', 'Scheduled around your report date', 'Ship to or from any base in the U.S.']),
 ('student', 'cap', 'Student discount', 'Save up to 20%', ('img', 'how-to-ship-a-car-to-another-state'),
  'Heading to college or coming home for summer? Students get special rates timed to the academic calendar.',
  ['Special student rates', 'Pickups around move-in and move-out', 'Easy online booking']),
 ('senior', 'user', 'Senior discount', 'Save up to 20%', ('img', 'snowbird-car-shipping-florida'),
  'For our customers 60 and over — including snowbirds heading south for the winter and back north in spring.',
  ['Reduced rates for seniors', 'Snowbird season scheduling', 'One person to call, start to finish']),
]
def _deal_pic(kind, src, alt):
    return img(src, alt, sizes='(max-width:700px) 100vw, 420px') if kind == 'img' else f'<img src="@/assets/{src}" alt="{esc(alt)}" loading="lazy" decoding="async" width="1376" height="768">'
def deal_card(d, full=True):
    k, ic, t, badge, (kind, src), desc, bullets = d
    lis = ''.join(f'<li>{esc(b)}</li>' for b in bullets) if full else ''
    return f'''<article class="deal{"" if full else " sm"}" id="deal-{k}"><div class="deal-ph">{_deal_pic(kind, src, t)}<span class="deal-badge">{badge}</span></div>
<div class="deal-b"><span class="deal-ic">{di(ic, 24, "di dl")}</span><h3>{t}</h3><p>{desc}</p>{f'<ul class="deal-l">{lis}</ul>' if full else ''}
<a class="deal-cta" href="#quote" data-deal="{k}">{"Claim this discount" if k != "guaranteed" else "Lock in my date"} →</a></div></article>'''
def deals_grid():
    return '<div class="deals-g">' + ''.join(deal_card(d) for d in DEALS) + '</div>'
def deals_strip(title='Ways to <span class="u">save</span> on your shipment', picks=('multi-car', 'military', 'senior')):
    cards = ''.join(deal_card(d, full=False) for d in DEALS if d[0] in picks)
    return f'''<section class="sec dealsec"><div class="wrap"><div class="deals-h">{section_head("Deals & discounts", title, "Discounts for families, dealers, the military, students and seniors.")}<a class="deals-all" href="@/car-shipping-discounts/">See all 6 deals →</a></div>
<div class="deals-g s3">{cards}</div></div></section>'''
