from core import *
from blocks import *

def build():
    h = f'''<section class="dl-hero"><div class="wrap">{crumbs_html([('', 'Home'), (None, 'Deals & discounts')])}
<div class="dl-hg"><div><span class="kpill">Deals &amp; discounts</span><h1>Car shipping discounts that <span class="u">actually add up</span></h1>
<p>Multi-car, military, student and senior discounts, a lower rate for booking online, and a pickup date we lock in for you. Tell us which one fits — your coordinator applies the best discount you qualify for.</p>
<div class="dl-acts"><a class="btn btn-o btn-lg" href="#quote">Get my discounted quote</a><a class="btn btn-w btn-lg" href="tel:{TEL}">{PHONE}</a></div></div>
<div class="dl-coupon" aria-hidden="true"><div class="dl-c1"><small>Patmos deal pass</small><b>Up to 20% off</b><span>Multi-car · Military · Student · Senior · Online</span></div><div class="dl-c2"><img src="@/assets/dax-mascot.webp" alt="" width="480" height="474"></div></div></div></div></section>'''
    how = '''<section class="sec sec-s"><div class="wrap"><div class="sec-head"><h2>How to claim a discount</h2></div><ol class="steps">
<li><h3>Get your price</h3><p>Start a quote online or call us. Your all-in estimate appears in about a minute.</p></li>
<li><h3>Tell us your deal</h3><p>Mention multi-car, military, student or senior, or book online — we confirm eligibility in a minute.</p></li>
<li><h3>Your quote reflects it</h3><p>The discount is written into your quote and your order. $0 to book.</p></li></ol>
<p class="fine" style="margin-top:22px">“Up to” savings are compared with our standard rate for the same route, vehicle and dates and depend on route, vehicle and season. One discount per shipment; we apply the largest one you qualify for. Proof of eligibility (military or student ID, age) may be requested.</p></div></section>'''
    faq = [('Can I combine discounts?', '<p>One discount applies per shipment, and your coordinator always applies the largest one you qualify for.</p>'),
           ('Who qualifies for the military discount?', '<p>Active duty, National Guard, reserve, veterans and their spouses. PCS moves are welcome — tell us your report date.</p>'),
           ('How many vehicles count as multi-car?', '<p>Two or more vehicles shipped on the same booking. Each additional vehicle gets the reduced rate.</p>'),
           ('What does guaranteed pickup mean?', '<p>We commit to picking up your car on the date you choose and plan dispatch around it. It is a priority service, so it is priced separately from the standard pickup window.</p>'),
           ('Who qualifies for the senior and student discounts?', '<p>Seniors aged 60 and over, and students enrolled at a college or university. We may ask for an ID.</p>')]
    body = h + f'<section class="sec dealsec"><div class="wrap">{deals_grid()}</div></section>' + how + trust()
    page(slug='car-shipping-discounts', title='Car Shipping Discounts: Military, Senior, Multi-Car | Patmos',
         desc='Save up to 20% on car shipping with Patmos: multi-vehicle, military, student and senior discounts, online booking savings and guaranteed pickup dates.',
         h1='Car shipping discounts that actually add up', body=body, faq=faq, service='Car shipping discounts',
         crumbs=[('', 'Home'), (None, 'Deals & discounts')], priority='0.7', og='how-to-ship-a-car-to-another-state')
