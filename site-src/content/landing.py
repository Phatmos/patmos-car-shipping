from core import *
from content.data import *

def build():
    hdr = f'''<header class="hdr lp-hdr"><div class="wrap hdr-in"><a class="logo" href="@/" aria-label="{BRAND} home"><img src="@/assets/patmos-logo.webp" alt="Patmos" width="750" height="217"></a>
<div class="hdr-r" style="margin-left:0"><span class="fine" style="margin:0;display:none" id="lp-hours">7 days a week</span><a class="btn btn-n" href="tel:{TEL}">📞 {PHONE}</a></div></div></header>'''
    ftr = f'''<footer class="ftr" style="padding:36px 0 24px"><div class="wrap"><div style="display:flex;flex-wrap:wrap;gap:20px;justify-content:space-between;align-items:center">
<a class="flogo" href="@/" style="margin:0"><img src="@/assets/patmos-logo.webp" alt="Patmos Car Shipping" width="750" height="217" loading="lazy"></a>
<a class="ftel" href="tel:{TEL}">{PHONE}</a></div>
<div class="ftr-b"><span>© {TODAY[:4]} {BRAND}. Prices shown are estimates; your quote confirms the final price.</span><span><a href="@/about/">About</a> · <a href="@/how-it-works/">How it works</a> · <a href="@/contact/">Contact</a></span></div></div></footer>
<div class="mbar"><a class="btn btn-n" href="tel:{TEL}">Call now</a><a class="btn btn-o" href="#form">Get my price</a></div>'''
    body = f'''<section class="lp-hero on-dark"><div class="wrap"><div class="grid"><div>
<span class="kicker">Free car shipping quote</span>
<h1 style="margin-top:16px">Ship your car door to door. <span class="hl">Get your price in 60 seconds.</span></h1>
<p class="lead">Licensed, insured carriers. $0 to book — you pay nothing until a carrier is assigned. One real person handles your shipment from quote to keys.</p>
<ul class="tlist"><li>All-in price — no surprise fees after you book</li><li>Door-to-door pickup and delivery across the U.S.</li><li>Carriers with active USDOT/MC authority and cargo insurance we check</li><li>Signed photo inspection at pickup and delivery</li><li>Real people, 7 days a week: <a href="tel:{TEL}" style="color:#fff">{PHONE}</a></li></ul></div>
<div id="form">{qform("Get your free quote", "Takes about a minute · No credit card", heading_tag="h2", btn="Get my price")}</div></div></div></section>
<section class="sec" style="padding:40px 0"><div class="wrap"><div class="trustbar">
<div><b>$0</b><span>to book</span></div><div><b>Door to door</b><span>all 50 states*</span></div><div><b>Insured</b><span>vetted carriers</span></div><div><b>7 days</b><span>a week support</span></div></div>
<p class="fine" style="text-align:center;margin-top:10px">*Continental U.S. door to door; call for Alaska and Hawaii.</p></div></section>
<section class="sec sec-s"><div class="wrap"><div class="sec-head"><h2>How it works</h2><p>Three steps. No deposit, no guesswork.</p></div><ol class="steps">
<li><h3>Get your price</h3><p>Tell us where, when and what you are shipping. Your all-in price comes back fast — book online or by phone with $0 down.</p></li>
<li><h3>We pick up your car</h3><p>The driver calls ahead, you inspect the car together and sign the bill of lading, and it is loaded onto a licensed, insured carrier.</p></li>
<li><h3>Delivered to your door</h3><p>Get updates on the way. At delivery, check the car against the pickup photos, sign off and drive away.</p></li></ol></div></section>
<section class="sec"><div class="wrap split"><div class="prose"><h2>Who we are</h2>
<p><strong>Patmos Car Shipping</strong> is a U.S. auto transport company. We arrange door-to-door car shipping with licensed, insured carriers across the continental United States, and we run a dedicated Florida ⇄ California lane.</p>
<p>We built Patmos to fix what goes wrong in car shipping: lowball quotes that grow after you book, deposits charged before any truck is found, and nobody answering the phone. With us, the price in your quote is the price in your order, and you talk to one coordinator the whole way.</p>
<p><a href="@/about/">More about Patmos →</a></p></div>
<div class="prose"><h2>What is included</h2><ul class="tlist" style="margin-top:0"><li>Door-to-door pickup and delivery</li><li>Carrier cargo insurance in transit</li><li>Fuel, tolls and driver time</li><li>Signed pickup and delivery inspection</li><li>Updates in transit</li><li>Open or enclosed carrier — your choice</li></ul></div></div></section>
<section class="sec sec-n"><div class="wrap"><div class="sec-head"><h2>Where we ship</h2><p>Anywhere in the continental U.S. Our most popular lane runs between Florida and California.</p></div>
<div class="cols" style="--c:4">{"".join(f'<div class="card"><h3 style="margin-bottom:4px">{CITIES[a]["name"]} → {CITIES[b]["name"]}</h3><p style="margin:0">~{miles(a, b):,} mi · {days(miles(a, b))}<br><b style="color:#fff;font-size:20px">from {money(price(miles(a, b)))}</b></p></div>' for a, b in PAIRS[:4])}</div>
<p class="fine" style="color:#B7CBE2;margin-top:14px">Estimated starting prices for a midsize car on an open carrier. Your quote confirms the exact price.</p></div></section>'''
    faq = [('How much does it cost to ship a car?', f'<p>It depends on distance, vehicle and season. Shorter interstate routes often cost $500–$1,000; coast to coast is typically {money(price(2350))}–{money(price(3080))} for a midsize car on an open carrier.</p>'),
           ('Do I pay anything to book?', '<p>No. You pay $0 to book, and nothing is charged until a carrier is assigned to your car.</p>'),
           ('Is my car insured during shipping?', '<p>Yes. Carriers we assign have cargo insurance we have checked, covering damage caused in transit.</p>'),
           ('How long does car shipping take?', '<p>About 1–3 days for short routes and 6–9 days coast to coast, after a pickup window of about 1–5 business days.</p>'),
           ('Do I need to be there for pickup and delivery?', '<p>Someone you trust who is 18 or older can hand over or receive the car and sign the inspection report.</p>')]
    body += faq_block(faq, title='Common questions') + f'''<section class="sec"><div class="wrap"><div class="cta"><div style="position:relative;z-index:1"><h2 style="margin-bottom:10px">Get your price now</h2><p>All-in price, $0 to book. Or call and get a price on the phone.</p></div>
<div class="acts"><a class="btn btn-o btn-lg" href="#form">Get my free quote</a><a class="btn btn-w btn-lg" href="tel:{TEL}">{PHONE}</a></div></div></div></section>'''
    page(slug='car-shipping-quote', title='Free Car Shipping Quote: Price in 60 Seconds | Patmos',
         desc='Get a free car shipping quote from Patmos. All-in price, $0 to book, licensed and insured carriers, door-to-door pickup and delivery across the U.S.',
         h1='Ship your car door to door. Get your price in 60 seconds.', body=body, faq=faq, faq_auto=False, cta=False,
         header_html=hdr, footer_html=ftr, service='Car shipping quote', priority='0.9', og='how-to-ship-a-car-to-another-state')
