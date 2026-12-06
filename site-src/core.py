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
PHONE_SVG = '<svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg>'
V = '6'  # bump to refresh cached CSS/JS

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
    r = rel(slug)
    return re.sub(r'(?<=[\s"\'(,=])@/', lambda m: r, s)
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
      ('florida-car-shipping/', 'All Florida', ''),
      ('california-car-shipping/', 'All California', ''),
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

def header(slug, home=False):
    cta = '#quote' if home else '@/car-shipping-quote/'
    lis, mob = [], []
    for i, (label, cols, groups) in enumerate(MENU):
        pid = f'mega{i}'
        g_html, m_html = [], []
        for gname, items in groups:
            if gname == 'cta':
                g_html.append(f'<div class="mega-cta"><h3 style="color:#B7CBE2">Free quote</h3><p class="big">Get your price in 60 seconds</p><p>$0 to book · Insured carriers · Door to door</p><a class="hbtn" href="{cta}">Get a free quote</a><br><a class="mtel" href="tel:{TEL}"><svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg>{PHONE}</a><img src="@/assets/dax-mascot.webp" alt="" width="480" height="474" loading="lazy"></div>')
                continue
            two = ' class="two"' if len(items) > 6 else ''
            links = ''.join(f'<li><a href="@/{s_}"><b>{esc(t)}</b>{"<span>"+esc(d)+"</span>" if d else ""}</a></li>' for s_, t, d in items)
            g_html.append(f'<div><h3>{esc(gname)}</h3><ul{two}>{links}</ul></div>')
            m_html.extend(f'<li><a href="@/{s_}">{esc(t)}</a></li>' for s_, t, d in items)
        lis.append(f'<li><button type="button" aria-expanded="false" aria-controls="{pid}">{label}</button><div class="mega" id="{pid}"><div class="mega-in" style="--cols:{cols}">{"".join(g_html)}</div></div></li>')
        mob.append(f'<details><summary>{label}</summary><ul>{"".join(m_html)}</ul></details>')
    phone_svg = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><path d="M3 18v-6a9 9 0 0 1 18 0v6"/><path d="M21 19a2 2 0 0 1-2 2h-1v-6h3zM3 19a2 2 0 0 0 2 2h1v-6H3z"/></svg>'
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="hdr"><div class="wrap hdr-in">
<a class="logo" href="@/" aria-label="{BRAND} home"><img src="@/assets/patmos-logo.webp" alt="Patmos" width="750" height="217"></a>
<nav class="main" aria-label="Main"><ul class="nav">{"".join(lis)}</ul></nav>
<div class="hdr-r"><a class="tel" href="tel:{TEL}">{phone_svg} {PHONE}</a><a class="hbtn" href="{cta}">Get a free quote</a>
<button class="burger" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="mnav"><span></span><span></span><span></span></button></div>
</div></header>
{mobile_nav(cta)}'''

def mobile_nav(cta):
    from icons import di
    quick = [(cta, 'bolt', 'Free quote', 'Price in 60 sec', ' q'), ('@/how-it-works/', 'route', 'How it works', '3 simple steps', ''),
             ('@/car-shipping-cost/', 'dollar', 'Prices', 'What it costs', ''), ('@/contact/', 'chat', 'Contact', 'Call or text us', '')]
    q = ''.join(f'<a class="mq-t{c}" href="{h}">{di(i, 24)}<b>{t}</b><small>{d}</small></a>' for h, i, t, d, c in quick)
    services = [('open-auto-transport/', 'truck', 'Open transport', 'Best value'), ('enclosed-auto-transport/', 'shield', 'Enclosed transport', 'Full protection'),
                ('expedited-car-shipping/', 'clock', 'Expedited shipping', 'Priority pickup'), ('door-to-door-car-shipping/', 'home', 'Door to door', 'Your address to theirs'),
                ('cross-country-car-shipping/', 'pin', 'Cross-country', 'Coast to coast')]
    sv = ''.join(f'<a href="@/{h}"><span class="mi">{di(i, 22)}</span><span><b>{t}</b><small>{d}</small></span><i>›</i></a>' for h, i, t, d in services)
    routes = [('florida-to-california-car-shipping/', 'FL → CA', 'Florida to California'), ('california-to-florida-car-shipping/', 'CA → FL', 'California to Florida')]
    rt = ''.join(f'<a class="mr" href="@/{h}"><b>{a}</b><small>{t}</small></a>' for h, a, t in routes) + '<a class="mr all" href="@/routes/"><b>All routes</b><small>Every lane we publish</small></a>'
    help_ = [('guides/', 'All guides'), ('guides/open-vs-enclosed-car-transport/', 'Open vs. enclosed'), ('guides/car-shipping-insurance/', 'Insurance'),
             ('guides/how-long-does-car-shipping-take/', 'Transit times'), ('guides/how-to-prepare-your-car-for-shipping/', 'Prepare your car'), ('about/', 'About Patmos')]
    hp = ''.join(f'<a href="@/{h}">{t}</a>' for h, t in help_)
    return f'''<div class="mnav" id="mnav" aria-label="Menu"><div class="mn-in">
<div class="mn-q">{q}</div>
<div class="mn-s"><h3>Services</h3><div class="mn-list">{sv}</div></div>
<div class="mn-s"><h3>Popular routes</h3><div class="mn-routes">{rt}</div></div>
<div class="mn-s"><h3>Help &amp; guides</h3><div class="mn-help">{hp}</div></div>
<div class="mn-cta"><a class="hbtn" href="{cta}">Get a free quote</a><a class="hbtn n" href="tel:{TEL}">{PHONE_SVG} Call {PHONE}</a><p>Real people, 7 days a week · $0 to book</p></div>
</div></div>'''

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
<div class="ftr-b"><span>© {TODAY[:4]} {BRAND}. All rights reserved. · <a href="@/privacy-policy/">Privacy policy</a> · <button type="button" class="linkbtn" data-cookie-settings>Cookie settings</button></span><span>Prices shown on this site are estimates; your quote confirms the final price.</span></div></div></footer>
<div class="mbar"><a class="btn btn-n" href="tel:{TEL}">Call now</a><a class="btn btn-o" href="@/car-shipping-quote/">Free quote</a></div>'''

# ---- Reusable blocks -----------------------------------------------------
def qform(title='Get your instant<br>car shipping quote', sub='', frm='', to='', heading_tag='p', btn=''):
    from blocks import hform
    return hform(title=title, frm=frm, to=to)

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
    lbl = [re.sub('<[^>]+>', '', h) for h in head]
    tr = ''.join('<tr>' + ''.join(f'<td data-l="{esc(lbl[i]) if i < len(lbl) else ""}">{c}</td>' for i, c in enumerate(r)) + '</tr>' for r in rows)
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
    return {'@type': 'Organization', '@id': SITE_URL + '/#org', 'name': BRAND, 'alternateName': 'Patmos', 'url': SITE_URL + '/',
            'logo': {'@type': 'ImageObject', 'url': SITE_URL + '/assets/logo.png'}, 'image': SITE_URL + '/assets/hero.webp',
            'description': 'Door-to-door car shipping across the U.S. on open and enclosed carriers. $0 to book, insured carriers, live updates.',
            'slogan': 'Your car, your door.', 'areaServed': {'@type': 'Country', 'name': 'United States'},
            'knowsAbout': ['Car shipping', 'Auto transport', 'Open car transport', 'Enclosed car transport', 'Expedited car shipping', 'Cross-country car shipping'],
            'hasOfferCatalog': {'@type': 'OfferCatalog', 'name': 'Car shipping services', 'itemListElement': [
                {'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': n, 'url': SITE_URL + '/' + u}} for n, u in
                [('Open auto transport', 'open-auto-transport/'), ('Enclosed auto transport', 'enclosed-auto-transport/'), ('Expedited car shipping', 'expedited-car-shipping/'),
                 ('Door-to-door car shipping', 'door-to-door-car-shipping/'), ('Cross-country car shipping', 'cross-country-car-shipping/')]]},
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
        sv = {'@type': 'Service', '@id': url(p['slug']) + '#service', 'name': p['service'], 'serviceType': 'Car shipping (auto transport)', 'category': 'Vehicle transport',
              'provider': {'@id': SITE_URL + '/#org'}, 'brand': {'@id': SITE_URL + '/#org'},
              'areaServed': p.get('area', {'@type': 'Country', 'name': 'United States'}), 'url': url(p['slug']),
              'description': p['desc'], 'termsOfService': SITE_URL + '/privacy-policy/'}
        if p.get('route'):
            a, b = p['route']
            sv['serviceArea'] = [{'@type': 'City', 'name': a}, {'@type': 'City', 'name': b}]
        if p.get('offers'):
            lo, hi, note = p['offers'][:3]
            sv['offers'] = {'@type': 'AggregateOffer', 'priceCurrency': 'USD', 'lowPrice': lo, 'highPrice': hi, 'offerCount': 2,
                            'availability': 'https://schema.org/InStock', 'description': note,
                            'offers': [{'@type': 'Offer', 'name': 'Open carrier', 'priceCurrency': 'USD', 'price': lo,
                                        'priceSpecification': {'@type': 'PriceSpecification', 'minPrice': lo, 'priceCurrency': 'USD'}},
                                       {'@type': 'Offer', 'name': 'Enclosed carrier', 'priceCurrency': 'USD', 'price': p['offers'][3] if len(p['offers']) > 3 else hi,
                                        'priceSpecification': {'@type': 'PriceSpecification', 'minPrice': p['offers'][3] if len(p['offers']) > 3 else hi, 'priceCurrency': 'USD'}}]}
        graph.append(sv)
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
    from blocks import faq_dark, closing
    if p.get('faq') and p.get('faq_auto', True):
        body += faq_dark(p['faq'])
    if p.get('cta', True):
        body += closing()
    body += p.get('sticky', '')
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
<link rel="icon" href="@/favicon.ico" sizes="any">\n<link rel="icon" type="image/png" sizes="32x32" href="@/assets/favicon-32.png">\n<link rel="icon" type="image/png" sizes="192x192" href="@/assets/favicon-192.png">\n<link rel="apple-touch-icon" href="@/assets/apple-touch-icon.png">
<link rel="preload" href="@/assets/jakarta.woff2" as="font" type="font/woff2" crossorigin>
{preload}
<link rel="stylesheet" href="@/assets/header.css?v={V}">
<link rel="stylesheet" href="@/assets/site.css?v={V}">
<script type="application/ld+json">{ld_for(p)}</script>
</head>
<body>
{hdr}
<main id="main">
{body}
</main>
{p.get("footer_html") or footer()}
<script src="@/assets/config.js?v={V}"></script>
<script src="@/assets/quote.js?v={V}" defer></script>
<script src="@/assets/site.js?v={V}" defer></script>
</body>
</html>
'''
    return fix_links(doc, slug)

# ---- Build ---------------------------------------------------------------
HOME_HANDOFF = r'''<script>
/* Quote hand-off: content pages send ?from=&to=&veh=&date=&carrier=&trip= here; fill the hero form and start the quote flow.
   Without parameters, the hero form is pre-filled with the visitor's last route so every "Get a quote" button continues it. */
(function(){var p=new URLSearchParams(location.search);
var tries=0;function byText(sel,txt){return Array.prototype.find.call(document.querySelectorAll(sel),function(e){return e.textContent.replace(/\s+/g,' ').trim().indexOf(txt)>=0;});}
if(!p.get('from')||!p.get('to')){var lq=null;try{lq=JSON.parse(localStorage.getItem('pt_last_quote')||'null')}catch(e){}
if(!lq||!lq.from||!lq.to)return;(function fill(){var f=document.getElementById('patmos-quote');if(!f||!f.elements.origin){if(tries++<100)setTimeout(fill,120);return;}
if(!f.elements.origin.value&&!f.elements.destination.value){f.elements.origin.value=lq.from;f.elements.destination.value=lq.to;}})();return;}
if(p.get('date'))window.__ptPending={date:p.get('date')};
function go(){var f=document.getElementById('patmos-quote');if(!f||!f.elements.origin||!window.patmosResolvePlace){if(tries++<100)setTimeout(go,100);return;}
setTimeout(function(){var steps=[];
if(p.get('carrier')==='enclosed')steps.push(function(){var b=byText('#patmos-quote button','Enclosed carrier');if(b)b.click();});
if(p.get('trip')==='round')steps.push(function(){var b=byText('#patmos-quote button','Round trip');if(b)b.click();});
var veh=p.get('veh');if(veh&&veh!=='Midsize car'){steps.push(function(){var t=document.querySelector('#patmos-quote button[aria-expanded]');if(t)t.click();});steps.push(function(){var v=byText('#patmos-quote .pt-veh',veh);if(v)v.click();});}
steps.push(function(){var f=document.getElementById('patmos-quote');f.elements.origin.value=p.get('from');f.elements.destination.value=p.get('to');
history.replaceState(null,'',location.pathname);document.getElementById('quote').scrollIntoView({block:'start'});if(f.requestSubmit)f.requestSubmit();else f.querySelector('button[type=submit]').click();});
(function run(i){if(i>=steps.length)return;steps[i]();setTimeout(function(){run(i+1);},160);})(0);},500);}
go();})();
</script>'''

def patch_home():
    path = os.path.join(ROOT, 'index.html')
    h = open(path).read()
    def put(h, tag, content, anchor_before=None, anchor_after=None):
        a, b = f'<!--PT:{tag}-->', f'<!--/PT:{tag}-->'
        block = a + content + b
        if a in h:
            i, j = h.index(a), h.index(b) + len(b)
            return h[:i] + block + h[j:]
        if anchor_after:
            i = h.index(anchor_after) + len(anchor_after); return h[:i] + block + h[i:]
        i = h.index(anchor_before); return h[:i] + block + h[i:]
    head = (f'<link rel="stylesheet" href="assets/header.css?v={V}"><link rel="stylesheet" href="assets/extras.css?v={V}">'
            '<style>header:not(.hdr){display:none!important}[id]{scroll-margin-top:90px}.patmos-mobile-menu,.pt-mobile-menu{display:none!important}</style>')
    h = put(h, 'HEAD', head, anchor_before='</head>')
    h = put(h, 'HEADER', fix_links(header('', home=True), ''), anchor_after='<body>')
    from blocks import trust, photo_story
    m_ = re.search(r'<script type="application/ld\+json">(.*?)</script>', h, re.S)
    if m_:
        home = {'slug': '', 'title': 'Car Shipping Across the U.S. | Patmos Car Shipping', 'desc': 'Door-to-door car shipping across the U.S. on open and enclosed carriers. Instant price, $0 to book.',
                'service': 'Car shipping across the U.S.', 'offers': (price(500, 'small'), price(3080, 'lsuv'), 'Estimated starting prices from ~500-mile interstate moves to coast to coast, open carrier', price(500, mode='enclosed'))}
        h = h[:m_.start(1)] + ld_for(home) + h[m_.end(1):]
    h = put(h, 'TRUST', '<div class="ptx">' + fix_links(trust(), '') + '</div>', anchor_before='<!-- ROUTES -->')
    h = put(h, 'PHOTOS', '<div class="ptx">' + fix_links(photo_story(), '') + '</div>', anchor_before='<!-- GUIDES -->')
    h = put(h, 'JS', f'<script src="assets/config.js?v={V}"></script><script src="assets/site.js?v={V}" defer></script><script src="assets/mapguide.js?v={V}" defer></script>' + HOME_HANDOFF, anchor_before='</body>')
    open(path, 'w').write(h)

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
    patch_home()
    print(f'Built {len(PAGES)} pages.')
    if problems:
        print('SEO checks:'); [print('  -', x) for x in problems]

