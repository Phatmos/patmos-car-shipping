#!/usr/bin/env python3
"""Patmos Car Shipping — static page generator.

Run:  python3 site-src/build.py
Writes every content page as <slug>/index.html at the repo root, plus
sitemap.xml and robots.txt. The homepage (index.html) is maintained
separately and is not touched by this script.

Content lives in site-src/content/*.py. Inside content HTML, write links as
href="@/slug/" — the build turns "@/" into the right relative path, so the
site works on GitHub Pages sub-paths and on a custom domain alike.
"""
import json, os, re, sys, html, datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# ---- Site settings -------------------------------------------------------
SITE_URL = 'https://phatmos.github.io/patmos-car-shipping'   # change to the real domain before launch (no trailing slash)
BRAND = 'Patmos Car Shipping'
PHONE = '(839) 866-3909'
TEL = '+18398663909'
TODAY = datetime.date.today().isoformat()

IMG_W, IMG_H = 1344, 752

def esc(s):
    return html.escape(s, quote=True)

# ---- Pricing model (same formula the homepage calculator uses) ------------
VEH = {'small': .93, 'mid': 1, 'suv': 1.08, 'pickup': 1.14, 'lsuv': 1.15, 'van': 1.12, 'moto': .62}
def _raw(m):
    rate = 1.25 if m < 400 else .85 if m < 900 else .62 if m < 1600 else .5
    return 190 + m * rate
def price(miles, veh='mid', mode='open'):
    # Homepage formula, made monotonic: a longer route never shows a lower price
    # than a shorter one (the raw formula drops at the 400/900/1600-mile tier edges).
    # Routes over ~2,000 miles are identical to the homepage calculator.
    base = max([_raw(miles)] + [_raw(b - 1) for b in (400, 900, 1600) if miles >= b]) * VEH[veh]
    base *= {'open': 1, 'enclosed': 1.45, 'expedited': 1.25}[mode]
    return int(round(base / 5) * 5)
def money(n):
    return '${:,}'.format(n)

# ---- Page registry -------------------------------------------------------
PAGES = []      # filled by content modules: dicts with slug, title, desc, ...
def page(**kw):
    PAGES.append(kw)
    return kw

def depth(slug):
    return 0 if slug == '' else slug.strip('/').count('/') + 1
def rel(slug):
    d = depth(slug)
    return '../' * d if d else './'
def url(slug):
    return SITE_URL + '/' + (slug.strip('/') + '/' if slug else '')
def fix_links(s, slug):
    return s.replace('"@/', '"' + rel(slug)).replace("'@/", "'" + rel(slug))
def img(name, alt, cls='', eager=False, sizes='(max-width: 900px) 100vw, 1240px', w=IMG_W, h=IMG_H):
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return (f'<img src="@/assets/img/{name}.webp" srcset="@/assets/img/{name}-800.webp 800w, @/assets/img/{name}.webp {w}w" '
            f'sizes="{sizes}" width="{w}" height="{h}" alt="{esc(alt)}" {load}{" class=%s" % chr(34)+cls+chr(34) if cls else ""}>')

# ---- Navigation (mega menu) ---------------------------------------------
MENU = [
  ('How it works', 3, [
    ('Get started', [
      ('how-it-works/', 'How car shipping works', 'Quote, pickup and delivery, step by step'),
      ('car-shipping-cost/', 'Car shipping cost', 'What moves the price, with route examples'),
      ('car-shipping-quote/', 'Get a free quote', 'Your price, no deposit to book'),
    ]),
    ('Plan your shipment', [
      ('guides/how-to-ship-a-car-to-another-state/', 'Ship a car to another state', 'The complete checklist'),
      ('guides/how-long-does-car-shipping-take/', 'Transit times', 'How long shipping really takes'),
      ('guides/how-to-prepare-your-car-for-shipping/', 'Prepare your car', 'The day-before routine'),
    ]),
    ('cta', None),
  ]),
  ('Services', 3, [
    ('Transport options', [
      ('open-auto-transport/', 'Open auto transport', 'The everyday, most affordable option'),
      ('enclosed-auto-transport/', 'Enclosed auto transport', 'Protection for luxury and classic cars'),
      ('expedited-car-shipping/', 'Expedited car shipping', 'Priority pickup when time matters'),
    ]),
    ('How we ship', [
      ('door-to-door-car-shipping/', 'Door-to-door shipping', 'Pickup and delivery at your address'),
      ('cross-country-car-shipping/', 'Cross-country car shipping', 'Coast to coast, state to state'),
      ('guides/snowbird-car-shipping-florida/', 'Snowbird car shipping', 'Seasonal moves to and from Florida'),
    ]),
    ('cta', None),
  ]),
  ('Routes', 4, [
    ('Main routes', [
      ('florida-to-california-car-shipping/', 'Florida to California', 'Our core cross-country lane'),
      ('california-to-florida-car-shipping/', 'California to Florida', 'West coast to the Sunshine State'),
      ('routes/', 'All routes', 'Every lane we publish'),
    ]),
    ('Florida → California', [
      ('miami-to-los-angeles-car-shipping/', 'Miami to Los Angeles', ''),
      ('orlando-to-san-diego-car-shipping/', 'Orlando to San Diego', ''),
      ('tampa-to-los-angeles-car-shipping/', 'Tampa to Los Angeles', ''),
      ('jacksonville-to-sacramento-car-shipping/', 'Jacksonville to Sacramento', ''),
    ]),
    ('California → Florida', [
      ('los-angeles-to-miami-car-shipping/', 'Los Angeles to Miami', ''),
      ('san-diego-to-orlando-car-shipping/', 'San Diego to Orlando', ''),
      ('los-angeles-to-tampa-car-shipping/', 'Los Angeles to Tampa', ''),
      ('sacramento-to-jacksonville-car-shipping/', 'Sacramento to Jacksonville', ''),
    ]),
    ('Locations', [
      ('florida-car-shipping/', 'Florida car shipping', 'Miami, Tampa, Orlando, Jacksonville'),
      ('california-car-shipping/', 'California car shipping', 'LA, San Diego, SF, Sacramento'),
      ('miami-car-shipping/', 'Miami', ''), ('tampa-car-shipping/', 'Tampa', ''), ('orlando-car-shipping/', 'Orlando', ''), ('jacksonville-car-shipping/', 'Jacksonville', ''),
      ('los-angeles-car-shipping/', 'Los Angeles', ''), ('san-diego-car-shipping/', 'San Diego', ''), ('san-francisco-car-shipping/', 'San Francisco', ''), ('sacramento-car-shipping/', 'Sacramento', ''),
    ]),
  ]),
  ('Resources', 3, [
    ('Guides', [
      ('guides/', 'All car shipping guides', 'Straight answers before you book'),
      ('guides/open-vs-enclosed-car-transport/', 'Open vs. enclosed transport', ''),
      ('guides/car-shipping-insurance/', 'Car shipping insurance', ''),
      ('guides/cheapest-way-to-ship-a-car/', 'Cheapest way to ship a car', ''),
    ]),
    ('More guides', [
      ('guides/ship-a-car-by-train-vs-truck/', 'Train vs. truck', ''),
      ('guides/how-to-choose-a-car-shipping-company/', 'Choosing a shipping company', ''),
      ('guides/how-long-does-car-shipping-take/', 'How long shipping takes', ''),
    ]),
    ('Company', [
      ('about/', 'About Patmos', 'Who we are and how we work'),
      ('contact/', 'Contact us', 'Call, text or request a quote'),
      ('', 'Homepage', 'Instant quote and price map'),
    ]),
  ]),
]

def header(slug):
    lis, mob = [], []
    for i, (label, cols, groups) in enumerate(MENU):
        pid = f'mega{i}'
        g_html, m_html = [], []
        for gname, items in groups:
            if gname == 'cta':
                g_html.append(f'<div class="mega-cta"><h3 style="color:#B7CBE2">Free quote</h3><p style="font-size:20px;color:#fff;font-weight:800;margin:0 0 6px;line-height:1.25">Get your price in 60 seconds</p><p>$0 to book. Insured carriers. Door to door.</p><a class="btn btn-o" href="@/car-shipping-quote/">Get a free quote</a><p style="margin:14px 0 0"><a href="tel:{TEL}" style="color:#fff;font-weight:800;text-decoration:none">{PHONE}</a></p></div>')
                continue
            links = ''.join(f'<li><a href="@/{s}"><b>{esc(t)}</b>{"<span>"+esc(d)+"</span>" if d else ""}</a></li>' for s, t, d in items)
            g_html.append(f'<div><h3>{esc(gname)}</h3><ul>{links}</ul></div>')
            m_html.extend(f'<li><a href="@/{s}">{esc(t)}</a></li>' for s, t, d in items)
        lis.append(f'<li><button type="button" aria-expanded="false" aria-controls="{pid}">{label}</button><div class="mega" id="{pid}"><div class="wrap mega-in" style="--cols:{cols}">{"".join(g_html)}</div></div></li>')
        mob.append(f'<details><summary>{label}</summary><ul>{"".join(m_html)}</ul></details>')
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="hdr"><div class="wrap hdr-in">
<a class="logo" href="@/" aria-label="{BRAND} home"><img src="@/assets/patmos-logo.webp" alt="Patmos" width="750" height="217"></a>
<nav aria-label="Main"><ul class="nav">{"".join(lis)}</ul></nav>
<div class="hdr-r"><a class="tel" href="tel:{TEL}">📞 {PHONE}</a><a class="btn btn-o" href="@/car-shipping-quote/">Get a free quote</a>
<button class="burger" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="mnav"><span></span><span></span><span></span></button></div>
</div>
<div class="mnav" id="mnav">{"".join(mob)}<a class="btn btn-o" href="@/car-shipping-quote/">Get a free quote</a><a class="btn btn-n" href="tel:{TEL}">Call {PHONE}</a></div>
</header>'''

def footer():
    cols = [
      ('Popular routes', [('florida-to-california-car-shipping/', 'Florida to California'), ('california-to-florida-car-shipping/', 'California to Florida'), ('miami-to-los-angeles-car-shipping/', 'Miami to Los Angeles'), ('los-angeles-to-miami-car-shipping/', 'Los Angeles to Miami'), ('orlando-to-san-diego-car-shipping/', 'Orlando to San Diego'), ('tampa-to-los-angeles-car-shipping/', 'Tampa to Los Angeles'), ('routes/', 'All routes')]),
      ('Services', [('open-auto-transport/', 'Open auto transport'), ('enclosed-auto-transport/', 'Enclosed car transport'), ('expedited-car-shipping/', 'Expedited car shipping'), ('door-to-door-car-shipping/', 'Door-to-door shipping'), ('cross-country-car-shipping/', 'Cross-country car shipping'), ('car-shipping-cost/', 'Car shipping cost'), ('car-shipping-quote/', 'Car shipping quote')]),
      ('Locations', [('florida-car-shipping/', 'Florida car shipping'), ('miami-car-shipping/', 'Miami'), ('tampa-car-shipping/', 'Tampa'), ('orlando-car-shipping/', 'Orlando'), ('jacksonville-car-shipping/', 'Jacksonville'), ('california-car-shipping/', 'California car shipping'), ('los-angeles-car-shipping/', 'Los Angeles'), ('san-diego-car-shipping/', 'San Diego'), ('san-francisco-car-shipping/', 'San Francisco'), ('sacramento-car-shipping/', 'Sacramento')]),
      ('Company', [('how-it-works/', 'How it works'), ('about/', 'About Patmos'), ('contact/', 'Contact'), ('guides/', 'Car shipping guides'), ('', 'Homepage')]),
    ]
    c = ''.join(f'<div><h3>{h}</h3><ul>' + ''.join(f'<li><a href="@/{s}">{t}</a></li>' for s, t in items) + '</ul></div>' for h, items in cols)
    return f'''<footer class="ftr"><div class="wrap"><div class="ftr-g">
<div><a class="flogo" href="@/"><img src="@/assets/patmos-logo.webp" alt="Patmos Car Shipping" width="750" height="217" loading="lazy"></a>
<p>Door-to-door auto transport across the U.S., with a dedicated Florida ⇄ California lane.</p>
<a class="ftel" href="tel:{TEL}">{PHONE}</a><p style="font-size:14px">Real people, 7 days a week.</p></div>{c}</div>
<div class="ftr-b"><span>© {TODAY[:4]} {BRAND}. All rights reserved.</span><span>Prices shown on this site are estimates; your quote confirms the final price.</span></div></div></footer>
<div class="mbar"><a class="btn btn-n" href="tel:{TEL}">Call now</a><a class="btn btn-o" href="@/car-shipping-quote/">Free quote</a></div>'''

# ---- Reusable blocks -----------------------------------------------------
VEH_OPTIONS = ['Sedan / small car', 'Midsize car', 'SUV / crossover', 'Pickup truck', 'Minivan / van', 'Luxury / exotic', 'Classic car', 'Motorcycle', 'Other']
_qid = [0]
def qform(title='Get your free quote', sub='Price in 60 seconds. No credit card.', frm='', to='', heading_tag='p', btn='See my price'):
    _qid[0] += 1
    n = _qid[0]
    vopts = ''.join(f'<option{" selected" if v == "Midsize car" else ""}>{v}</option>' for v in VEH_OPTIONS)
    ht = f'<{heading_tag} class="qt">{title}</{heading_tag}>'
    return f'''<div class="qcard">{ht}<p class="qs">{sub}</p>
<form class="qform" novalidate>
<div class="step1"><div class="qgrid">
<div class="fld full"><label for="f{n}">Pickup city or ZIP</label><input id="f{n}" name="from" required autocomplete="off" placeholder="e.g. Miami, FL or 33101" value="{esc(frm)}"></div>
<div class="fld full"><label for="t{n}">Delivery city or ZIP</label><input id="t{n}" name="to" required autocomplete="off" placeholder="e.g. Los Angeles, CA or 90001" value="{esc(to)}"></div>
<div class="fld"><label for="v{n}">Vehicle</label><select id="v{n}" name="vehicle">{vopts}</select></div>
<div class="fld"><label for="d{n}">First pickup date</label><input id="d{n}" name="pickup_date" type="date" required></div>
<div class="full"><div class="seg" role="radiogroup" aria-label="Carrier type"><input type="radio" id="o{n}" name="carrier" value="Open" checked><label for="o{n}">Open carrier</label><input type="radio" id="e{n}" name="carrier" value="Enclosed"><label for="e{n}">Enclosed</label></div></div>
</div><button class="btn btn-o btn-lg qnext" type="button">{btn} →</button></div>
<div class="step2"><button class="qback" type="button">← Edit route</button><div class="qgrid">
<div class="fld full"><label for="n{n}">Your name</label><input id="n{n}" name="name" required autocomplete="name"></div>
<div class="fld"><label for="p{n}">Phone</label><input id="p{n}" name="phone" type="tel" required autocomplete="tel" inputmode="tel" pattern="[0-9()+\\-. ]{{10,}}"></div>
<div class="fld"><label for="m{n}">Email</label><input id="m{n}" name="email" type="email" required autocomplete="email"></div>
</div><button class="btn btn-o btn-lg" type="submit">Get my price</button>
<p class="qconsent">By submitting, you agree that Patmos may contact you by phone, text or email about your shipment. No spam, no sharing your details with lead sellers.</p></div>
<div class="qmsg" role="status" aria-live="polite"></div>
</form>
<ul class="qtrust"><li>$0 to book</li><li>No credit card</li><li>Free to compare</li></ul></div>'''

def faq_block(items, dark=False, title='Frequently asked questions', sid='faq'):
    d = ''.join(f'<details><summary>{esc(q)}</summary><div class="a">{a}</div></details>' for q, a in items)
    return f'<section class="sec{" sec-n" if dark else " sec-s"}" id="{sid}"><div class="wrap"><div class="sec-head"><h2>{title}</h2></div><div class="faq">{d}</div></div></section>'

def cta_band(title='Ready to ship your car?', text='Get an all-in price in about a minute. $0 to book — you pay nothing until a carrier is assigned.'):
    return f'''<section class="sec"><div class="wrap"><div class="cta"><div style="position:relative;z-index:1"><h2 style="margin-bottom:10px">{title}</h2><p>{text}</p></div>
<div class="acts"><a class="btn btn-o btn-lg" href="@/car-shipping-quote/">Get my free quote</a><a class="btn btn-w btn-lg" href="tel:{TEL}">{PHONE}</a></div>
<img class="mascot" src="@/assets/dax-mascot.webp" alt="" width="480" height="474" loading="lazy"></div></div></section>'''

def linkgrid(items):
    return '<div class="linkgrid">' + ''.join(f'<a href="@/{s}"><span>{esc(t)}{"<small>"+esc(d)+"</small>" if d else ""}</span></a>' for s, t, d in items) + '</div>'

def table(head, rows, note=''):
    th = ''.join(f'<th scope="col">{h}</th>' for h in head)
    tr = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows)
    return f'<div class="tbl-wrap"><table class="tbl"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>' + (f'<p class="fine">{note}</p>' if note else '')

def crumbs_html(trail):
    lis = ''.join(f'<li><a href="@/{s}">{esc(t)}</a></li>' if s is not None else f'<li aria-current="page">{esc(t)}</li>' for s, t in trail)
    return f'<nav class="bc" aria-label="Breadcrumb"><ol>{lis}</ol></nav>'

def guide_cards(slugs):
    from content.guides import GUIDES
    out = []
    for s in slugs:
        g = GUIDES[s]
        out.append(f'<a class="gcard" href="@/guides/{s}/">{img(g["img"], g["alt"], sizes="(max-width:600px) 100vw, 400px")}<div class="b"><span class="tag">{g["tag"]}</span><h3>{esc(g["card"])}</h3><p>{esc(g["blurb"])}</p><span class="more">Read the guide →</span></div></a>')
    return '<div class="cols" style="--c:3">' + ''.join(out) + '</div>'

# ---- Structured data -----------------------------------------------------
def org_ld():
    return {'@type': 'Organization', '@id': SITE_URL + '/#org', 'name': BRAND, 'url': SITE_URL + '/',
            'logo': SITE_URL + '/assets/logo.png',
            'contactPoint': {'@type': 'ContactPoint', 'telephone': '+1-839-866-3909', 'contactType': 'customer service', 'areaServed': 'US', 'availableLanguage': 'English'}}

def ld_for(p):
    graph = [org_ld(), {'@type': 'WebSite', '@id': SITE_URL + '/#site', 'url': SITE_URL + '/', 'name': BRAND, 'publisher': {'@id': SITE_URL + '/#org'}}]
    wp = {'@type': 'WebPage', '@id': url(p['slug']) + '#page', 'url': url(p['slug']), 'name': p['title'], 'description': p['desc'], 'isPartOf': {'@id': SITE_URL + '/#site'}, 'inLanguage': 'en-US'}
    graph.append(wp)
    if p.get('crumbs'):
        items = []
        for i, (s, t) in enumerate(p['crumbs']):
            it = {'@type': 'ListItem', 'position': i + 1, 'name': t}
            it['item'] = url(s if s is not None else p['slug'])
            items.append(it)
        graph.append({'@type': 'BreadcrumbList', 'itemListElement': items})
    if p.get('service'):
        graph.append({'@type': 'Service', 'name': p['service'], 'serviceType': 'Auto transport', 'provider': {'@id': SITE_URL + '/#org'},
                      'areaServed': p.get('area', {'@type': 'Country', 'name': 'United States'}), 'url': url(p['slug'])})
    if p.get('article'):
        a = p['article']
        graph.append({'@type': 'Article', 'headline': a['headline'], 'description': p['desc'], 'image': SITE_URL + '/assets/img/' + a['img'] + '.webp',
                      'datePublished': a.get('date', TODAY), 'dateModified': TODAY, 'author': {'@type': 'Organization', 'name': BRAND + ' editorial team'},
                      'publisher': {'@id': SITE_URL + '/#org'}, 'mainEntityOfPage': url(p['slug'])})
    if p.get('faq'):
        graph.append({'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': re.sub('<[^>]+>', '', a)}} for q, a in p['faq']]})
    return json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False).replace('</', '<\\/')

# ---- Page shell ----------------------------------------------------------
def render(p):
    slug = p['slug']
    og = p.get('og', 'florida-to-california-interstate')
    robots = '<meta name="robots" content="noindex,follow">' if p.get('noindex') else '<meta name="robots" content="index,follow,max-image-preview:large">'
    hdr = p.get('header_html') or header(slug)
    body = p['body']
    if p.get('faq') and p.get('faq_auto', True):
        body += faq_block(p['faq'], dark=p.get('faq_dark', False))
    if p.get('cta', True):
        body += cta_band(*p.get('cta_text', ()))
    preload = f'<link rel="preload" as="image" href="@/assets/img/{p["lcp"]}.webp" imagesrcset="@/assets/img/{p["lcp"]}-800.webp 800w, @/assets/img/{p["lcp"]}.webp {IMG_W}w" imagesizes="100vw" fetchpriority="high">' if p.get('lcp') else ''
    doc = f'''<!DOCTYPE html>
<html lang="en-US">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(p["title"])}</title>
<meta name="description" content="{esc(p["desc"])}">
{robots}
<link rel="canonical" href="{url(slug)}">
<meta property="og:type" content="{"article" if p.get("article") else "website"}">
<meta property="og:site_name" content="{BRAND}">
<meta property="og:title" content="{esc(p["title"])}">
<meta property="og:description" content="{esc(p["desc"])}">
<meta property="og:url" content="{url(slug)}">
<meta property="og:image" content="{SITE_URL}/assets/img/{og}.webp">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0A2342">
<link rel="icon" href="@/assets/logo.png">
<link rel="preload" href="@/assets/jakarta.woff2" as="font" type="font/woff2" crossorigin>
{preload}
<link rel="stylesheet" href="@/assets/site.css">
<script type="application/ld+json">{ld_for(p)}</script>
</head>
<body>
{hdr}
<main id="main">
{body}
</main>
{p.get("footer_html") or footer()}
<script src="@/assets/site.js" defer></script>
</body>
</html>
'''
    return fix_links(doc, slug)

# ---- Build ---------------------------------------------------------------
def main():
    from content import load_all
    load_all()
    seen_t, seen_d, seen_h1 = {}, {}, {}
    problems = []
    for p in PAGES:
        for key, seen in (('title', seen_t), ('desc', seen_d), ('h1', seen_h1)):
            v = p.get(key)
            if not v:
                problems.append(f'{p["slug"]}: missing {key}')
            elif v in seen:
                problems.append(f'{p["slug"]}: duplicate {key} with {seen[v]}')
            else:
                seen[v] = p['slug']
        if len(p['title']) > 65: problems.append(f'{p["slug"]}: title {len(p["title"])} chars')
        if not (70 <= len(p['desc']) <= 165): problems.append(f'{p["slug"]}: description {len(p["desc"])} chars')
        out = os.path.join(ROOT, p['slug'], 'index.html')
        os.makedirs(os.path.dirname(out), exist_ok=True)
        doc = render(p)
        if doc.count('<h1') != 1: problems.append(f'{p["slug"]}: {doc.count("<h1")} h1 tags')
        with open(out, 'w') as f:
            f.write(doc)
    # sitemap + robots
    urls = [('', '1.0')] + [(p['slug'], p.get('priority', '0.7')) for p in PAGES if not p.get('noindex')]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(
        f'  <url><loc>{url(s)}</loc><lastmod>{TODAY}</lastmod><priority>{pr}</priority></url>\n' for s, pr in urls) + '</urlset>\n'
    open(os.path.join(ROOT, 'sitemap.xml'), 'w').write(sm)
    open(os.path.join(ROOT, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n')
    print(f'Built {len(PAGES)} pages.')
    if problems:
        print('SEO checks:'); [print('  -', x) for x in problems]

