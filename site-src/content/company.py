from core import *
from blocks import *
from content.data import *

def _tickets():
    fl = [city_ticket(a, b, dark=i % 2 == 1) for i, (a, b) in enumerate([(a, b) for a in FL for b in CA][:6])]
    ca = [city_ticket(a, b, dark=i % 2 == 1) for i, (a, b) in enumerate([(a, b) for a in CA for b in FL][:6])]
    return [('Florida → California', fl), ('California → Florida', ca)]

def build():
    # ---------- HOW IT WORKS ----------
    h = hero([('', 'Home'), (None, 'How it works')], '3 simple steps', 'Quote · pickup · delivery', 'How car shipping works <span class="hl">with Patmos</span>',
             'Get your price, we pick up your car, you get it back at your new address. Here is everything that happens in between — no surprises, no jargon.',
             'how-to-ship-a-car-to-another-state', 'A car being loaded onto an open car carrier on a residential street')
    path = route_path('miami', 'los-angeles')
    side = f'''<div class="mstats"><div><b>60 sec</b><span>to your price</span></div><div><b>$0</b><span>to book</span></div><div><b>1</b><span>coordinator</span></div></div>
{tracking_card("Miami, FL", "Los Angeles, CA", waypoints(path), 2730, days(2730))}'''
    detail = f'''<h2>Step 1: Get your quote and book</h2>
<p>Enter your pickup and delivery ZIP codes, your vehicle and your first available date. Your all-in price appears instantly — it includes door-to-door service, fuel and carrier insurance. Book online or by phone with <strong>$0 down</strong>; nothing is charged until a carrier is assigned. Curious how prices are built? See <a href="@/car-shipping-cost/">car shipping cost</a>.</p>
<ul><li>Pickup and delivery ZIP codes</li><li>Year, make and model, plus any modifications</li><li>Whether the car runs, steers and brakes</li><li>Your first available pickup date</li></ul>
<h2>Step 2: We pick up your car</h2>
<p>We assign your car to a vetted carrier running your route. The driver calls ahead with an arrival time. Together you walk around the car, photograph every side and note any existing marks on the <strong>bill of lading</strong>. You both sign, and the car is loaded and strapped down. Get ready with our <a href="@/guides/how-to-prepare-your-car-for-shipping/">preparation checklist</a>.</p>
<h2>Step 3: Track it and receive it</h2>
<p>Follow your shipment with updates from your coordinator. The driver calls before delivery. Inspect the car together against the pickup photos, note anything new on the bill of lading, pay any balance due to the driver as agreed, and drive away. Transit takes about 1–3 days for short routes and 6–9 days coast to coast — see <a href="@/guides/how-long-does-car-shipping-take/">how long car shipping takes</a>.</p>
<h2>What is included in every shipment</h2>
<ul><li>Door-to-door pickup and delivery (or the nearest safe meeting point)</li><li>Carrier cargo insurance for damage caused in transit</li><li>Fuel, tolls and the driver’s time</li><li>Signed pickup and delivery inspection</li><li>Updates in transit and one named coordinator</li></ul>'''
    body = (h + process('Miami, FL', 'Los Angeles, CA', price(2730), title='Ship your car in <span class="u">3 simple steps</span>')
            + map_section('Follow your car to your door', 'A typical coast-to-coast trip, with the updates you get along the way.', us_map([(path, True)], hi_states={'FL', 'CA'}, aria='Example route from Miami to Los Angeles'), side, kicker='Tracking')
            + prose_layout(detail, aside_cta() + links_box('Plan your shipment', [('guides/how-to-ship-a-car-to-another-state/', 'Ship a car to another state'), ('guides/how-to-prepare-your-car-for-shipping/', 'Prepare your car'), ('guides/car-shipping-insurance/', 'Insurance explained')]))
            + compare() + options(2730, 'Miami, FL', 'Los Angeles, CA') + team('The people behind your shipment', 'One coordinator from quote to keys, backed by dispatch, expediting and carrier relations.')
            + tickets_section(_tickets(), title='Popular routes', kicker='Route tickets'))
    page(slug='how-it-works', title='How Car Shipping Works: Quote, Pickup & Delivery | Patmos',
         desc='How car shipping works with Patmos in 3 steps: get an all-in quote with $0 to book, signed inspection at pickup, tracking and delivery to your door.',
         h1='How car shipping works with Patmos', body=body, crumbs=[('', 'Home'), (None, 'How it works')], priority='0.8', og='how-to-ship-a-car-to-another-state', lcp='how-to-ship-a-car-to-another-state',
         faq=[('How do I book car shipping?', '<p>Get a quote online or by phone, confirm your pickup window and addresses, and you are booked — with $0 due until a carrier is assigned.</p>'),
              ('When do I pay for car shipping?', '<p>Nothing is due at booking. Payment terms are written in your order; any balance to the driver is paid at delivery as agreed.</p>'),
              ('What is a bill of lading?', '<p>The inspection report and receipt signed at pickup and delivery. It records your car’s condition and is the key document for any insurance claim.</p>'),
              ('How long does car shipping take?', '<p>About 1–3 days for short routes and 6–9 days coast to coast after pickup.</p>')])

    # ---------- ABOUT ----------
    h = hero([('', 'Home'), (None, 'About Patmos')], 'About us', 'Honest prices · real people', 'About Patmos: <span class="hl">car shipping without the guesswork</span>',
             'Patmos is a U.S. auto transport company built around one idea: shipping a car should feel as clear as booking a flight. A real price, a confirmed carrier, and one person who answers your calls.',
             'snowbird-car-shipping-florida', 'Car carrier loaded with vehicles on a Florida highway')
    story = f'''<h2>Who we are</h2>
<p>Patmos Car Shipping arranges door-to-door vehicle transport across the continental United States, with a dedicated Florida ⇄ California lane — the route we know best. We work with a network of licensed, insured car carriers and match every shipment to a truck that actually runs your route.</p>
<p>Most bad car shipping stories start the same way: a lowball quote, a deposit charged before any truck is found, and nobody picking up the phone. We built Patmos to fix exactly those problems.</p>
<h2>How we work</h2>
<ul><li><strong>Real prices.</strong> The price in your quote is the price written in your order.</li>
<li><strong>$0 to book.</strong> We charge nothing until a carrier is confirmed for your car.</li>
<li><strong>Checked carriers.</strong> We assign shipments only to carriers with active USDOT/MC operating authority and cargo insurance we have verified.</li>
<li><strong>One coordinator.</strong> One person handles your shipment from quote to keys, 7 days a week.</li>
<li><strong>Documented condition.</strong> Signed, photo-backed inspections at pickup and delivery protect you.</li></ul>
<!-- TODO before launch: add the legal business name, USDOT and MC numbers, and a business address here once verified. -->
<h2>Licensing, carriers and insurance</h2>
<p>Every company that arranges or performs interstate auto transport in the U.S. must be registered with the Federal Motor Carrier Safety Administration (FMCSA). Before a carrier is assigned to your car, we check that its operating authority is active and that cargo insurance is on file. You can verify any carrier yourself on the FMCSA website — our guide to <a href="@/guides/how-to-choose-a-car-shipping-company/">choosing a car shipping company</a> shows how, and <a href="@/guides/car-shipping-insurance/">car shipping insurance explained</a> covers coverage in transit.</p>
<h2>Questions or concerns?</h2>
<p>If anything about your shipment is not right, call your coordinator or our main line at <a href="tel:{TEL}">{PHONE}</a>. We would rather hear about a problem early and fix it than learn about it in a review.</p>'''
    stats = f'''<section class="sec" style="padding:50px 0 0"><div class="wrap"><div class="statgrid"><div><b>$0</b><span>to book — pay nothing until a carrier is assigned</span></div><div><b>7 days</b><span>a week, real people on the phone</span></div><div><b>FL ⇄ CA</b><span>dedicated coast-to-coast lane</span></div><div><b>48</b><span>continental states, door to door</span></div></div></div></section>'''
    body = (h + stats + team() + prose_layout(story, aside_cta() + links_box('Learn more', [('how-it-works/', 'How it works'), ('contact/', 'Contact us'), ('guides/', 'Car shipping guides')]))
            + compare() + brands())
    page(slug='about', title='About Patmos Car Shipping | Our Team & How We Work',
         desc='Meet the Patmos Car Shipping team and learn how we work: real prices, $0 to book, carriers with verified authority and insurance, one coordinator.',
         h1='About Patmos Car Shipping', body=body, crumbs=[('', 'Home'), (None, 'About')], priority='0.5', lcp='snowbird-car-shipping-florida', og='snowbird-car-shipping-florida')

    # ---------- CONTACT ----------
    h = hero([('', 'Home'), (None, 'Contact')], 'Contact', 'Call, text or request a quote', 'Talk to a <span class="hl">car shipping specialist</span>',
             'Real people, 7 days a week. Call for a price on the phone, ask about an existing shipment or start your quote online — it takes about a minute.',
             'choose-car-shipping-company', 'A person comparing car shipping quotes on a laptop',
             extra=f'<div class="hh-chips" style="margin-top:22px"><a href="sms:{TEL}">{di("chat", 18)} Text {PHONE}</a><a href="@/how-it-works/">How it works</a><a href="@/car-shipping-cost/">Prices</a></div>')
    body = h + team('Who you’ll talk to', 'Your coordinator and the team behind your shipment.') + tickets_section(_tickets(), title='Popular routes', kicker='Route tickets')
    page(slug='contact', title='Contact Patmos Car Shipping | Call (839) 866-3909',
         desc='Contact Patmos Car Shipping: call or text (839) 866-3909, 7 days a week, or request a free car shipping quote online in about a minute.',
         h1='Talk to a car shipping specialist', body=body, crumbs=[('', 'Home'), (None, 'Contact')], priority='0.5', lcp='choose-car-shipping-company',
         faq=[('What are your hours?', '<p>Our team answers calls and texts 7 days a week.</p>'),
              ('Can I get a price over the phone?', f'<p>Yes. Call <a href="tel:{TEL}">{PHONE}</a> with your pickup and delivery ZIP codes and vehicle, and we will price it on the call.</p>'),
              ('How do I check on my shipment?', '<p>Contact your coordinator directly or call our main line with your order number.</p>')])
