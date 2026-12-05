from core import *

def build():
    # ---------- HOW IT WORKS ----------
    hero = f'''<section class="hero h-split on-dark"><div class="wrap">{crumbs_html([("", "Home"), (None, "How it works")])}
<div class="grid"><div><span class="kicker">3 simple steps</span>
<h1 style="margin-top:16px">How car shipping works with Patmos</h1>
<p class="lead">Get your price, we pick up your car, you get it back at your new address. Here is everything that happens in between — no surprises, no jargon.</p>
<ol class="tlist" style="counter-reset:x"><li>Get your price online in about 60 seconds — book with $0 down</li><li>We pick up at your door with a signed photo inspection</li><li>Track it to your door and inspect it together at delivery</li></ol>
<div class="hero-actions"><a class="btn btn-o btn-lg" href="@/car-shipping-quote/">Start step 1 →</a></div></div>
<div class="pic" style="border-radius:24px;overflow:hidden;box-shadow:0 30px 60px rgba(0,0,0,.3)">{img("how-to-ship-a-car-to-another-state", "A car being loaded onto an open car carrier", eager=True, sizes="(max-width:900px) 100vw, 520px")}</div></div></div></section>'''
    body = f'''<section class="sec"><div class="wrap"><div class="sec-head"><h2>The Patmos process, step by step</h2></div>
<div class="split" style="margin-bottom:56px"><div class="prose"><span class="badge">Step 01</span><h3 style="margin-top:12px;font-size:28px">Get your quote and book</h3>
<p>Enter your pickup and delivery ZIP codes, your vehicle and your first available date. Your all-in price appears instantly — it includes door-to-door service, fuel and carrier insurance. Book online or by phone with <strong>$0 down</strong>; nothing is charged until a carrier is assigned.</p>
<p>Questions first? Call <a href="tel:{TEL}">{PHONE}</a> — real people, 7 days a week. Curious how prices are built? See <a href="@/car-shipping-cost/">car shipping cost</a>.</p></div>
<div class="card"><h3>What you’ll need</h3><ul class="tlist" style="margin-top:6px"><li>Pickup and delivery ZIP codes</li><li>Year, make and model</li><li>Whether it runs</li><li>First available pickup date</li></ul></div></div>
<div class="split rev" style="margin-bottom:56px"><div class="prose"><span class="badge">Step 02</span><h3 style="margin-top:12px;font-size:28px">We pick up your car</h3>
<p>We assign your car to a vetted carrier running your route. The driver calls ahead with an arrival time. Together you walk around the car, photograph every side and note any existing marks on the <strong>bill of lading</strong>. You both sign, and the car is loaded and strapped down.</p>
<p>Get ready with our <a href="@/guides/how-to-prepare-your-car-for-shipping/">preparation checklist</a>.</p></div>
<div class="ph">{img("prepare-car-for-shipping", "A person photographing an SUV before it is shipped", sizes="(max-width:900px) 100vw, 600px")}</div></div>
<div class="split"><div class="prose"><span class="badge">Step 03</span><h3 style="margin-top:12px;font-size:28px">Track it and receive it</h3>
<p>Follow your shipment with updates from your coordinator. The driver calls before delivery. Inspect the car together against the pickup photos, note anything new on the bill of lading, pay any balance due to the driver as agreed, and drive away.</p>
<p>Transit times: about 1–3 days for short routes and 6–9 days coast to coast — see <a href="@/guides/how-long-does-car-shipping-take/">how long car shipping takes</a>.</p></div>
<div class="ph">{img("car-shipping-insurance", "Signing the vehicle inspection report at delivery", sizes="(max-width:900px) 100vw, 600px")}</div></div></div></section>
<section class="sec sec-s"><div class="wrap"><div class="sec-head"><h2>Car shipping without the guesswork</h2><p>What changes when you book with Patmos.</p></div>
{table(["What matters", "The usual way", "With Patmos"], [["Your price", "Lowball quote that grows $200–400 after you book", "Price in your quote is final — written in your order"], ["Deposit", "Card charged the day you book, truck or not", "$0 until a carrier is confirmed for your car"], ["Who hauls it", "Load posted to any truck on a load board", "Carrier with active USDOT/MC and cargo insurance we checked"], ["Pickup day", "“Sometime next week” — wait at home", "A pickup window you approve; driver calls ahead"], ["Where is my car?", "Call and wait on hold", "Updates at pickup, en route and delivery"], ["If there is damage", "Your word against the driver", "Dated photos at pickup and delivery, signed by both sides"], ["Who you talk to", "A new agent on every call", "One named coordinator, 7 days a week"]])}</div></section>
<section class="sec"><div class="wrap"><div class="sec-head"><h2>Choose how your car travels</h2></div>{linkgrid([("open-auto-transport/", "Open auto transport", "Best value"), ("enclosed-auto-transport/", "Enclosed auto transport", "Maximum protection"), ("expedited-car-shipping/", "Expedited shipping", "Priority pickup"), ("door-to-door-car-shipping/", "Door-to-door", "Included with every order"), ("cross-country-car-shipping/", "Cross-country", "Coast to coast"), ("routes/", "Routes", "Florida ⇄ California")])}</div></section>'''
    page(slug='how-it-works', title='How Car Shipping Works: Quote, Pickup & Delivery | Patmos',
         desc='How car shipping works with Patmos in 3 steps: get an all-in quote with $0 to book, signed inspection at pickup, tracking and delivery to your door.',
         h1='How car shipping works with Patmos', body=hero + body, crumbs=[('', 'Home'), (None, 'How it works')], priority='0.8', og='how-to-ship-a-car-to-another-state',
         faq=[('How do I book car shipping?', '<p>Get a quote online or by phone, confirm your pickup window and addresses, and you are booked — with $0 due until a carrier is assigned.</p>'),
              ('When do I pay for car shipping?', '<p>Nothing is due at booking. Payment terms are written in your order; any balance to the driver is paid at delivery as agreed.</p>'),
              ('What is a bill of lading?', '<p>The inspection report and receipt signed at pickup and delivery. It records your car’s condition and is the key document for any insurance claim.</p>')])

    # ---------- ABOUT ----------
    hero = f'''<section class="hero h-state on-dark"><div class="wrap">{crumbs_html([("", "Home"), (None, "About Patmos")])}
<div class="grid"><div><span class="kicker">About Patmos</span><h1 style="margin-top:16px">About Patmos Car Shipping: <span class="hl">honest prices, real people</span></h1>
<p class="lead">Patmos is a U.S. auto transport company built around one idea: shipping a car should feel as clear as booking a flight. A real price, a confirmed carrier, and one person who answers your calls.</p>
<div class="hero-actions"><a class="btn btn-o btn-lg" href="@/car-shipping-quote/">Get a free quote</a><a class="btn btn-g btn-lg" href="tel:{TEL}">{PHONE}</a></div></div>
<div style="display:flex;justify-content:center"><img src="@/assets/dax-mascot.webp" alt="Dax, the Patmos duck mascot, giving a thumbs-up" width="480" height="474" style="max-width:340px" fetchpriority="high"></div></div></div></section>'''
    body = f'''<section class="sec"><div class="wrap split"><div class="prose">
<h2>Who we are</h2>
<p>Patmos Car Shipping arranges door-to-door vehicle transport across the continental United States, with a dedicated Florida ⇄ California lane — the route we know best. We work with a network of licensed, insured car carriers and match every shipment to a truck that actually runs your route.</p>
<p>Most bad car shipping stories start the same way: a lowball quote, a deposit charged before any truck is found, and nobody picking up the phone. We built Patmos to fix exactly those problems.</p>
<h2>How we work</h2>
<ul><li><strong>Real prices.</strong> The price in your quote is the price written in your order.</li>
<li><strong>$0 to book.</strong> We charge nothing until a carrier is confirmed for your car.</li>
<li><strong>Checked carriers.</strong> We assign shipments only to carriers with active USDOT/MC operating authority and cargo insurance we have verified.</li>
<li><strong>One coordinator.</strong> One person handles your shipment from quote to keys, 7 days a week.</li>
<li><strong>Documented condition.</strong> Signed, photo-backed inspections at pickup and delivery protect you.</li></ul>
</div><div><div class="cols" style="--c:2;gap:14px">
<div class="card"><div class="ic">🗺</div><h3>Where we ship</h3><p>All of the continental U.S., with a dedicated Florida ⇄ California lane.</p></div>
<div class="card"><div class="ic">🚚</div><h3>How we ship</h3><p>Open, enclosed and expedited, always door to door.</p></div>
<div class="card"><div class="ic">📞</div><h3>When we answer</h3><p>7 days a week at {PHONE}.</p></div>
<div class="card"><div class="ic">💳</div><h3>When you pay</h3><p>$0 to book. Nothing until a carrier is assigned.</p></div></div></div></div></section>
<!-- TODO before launch: add the legal business name, USDOT and MC numbers, and a business address here once verified. -->
<section class="sec sec-s"><div class="wrap split"><div class="prose"><h2>Licensing, carriers and insurance</h2>
<p>Every company that arranges or performs interstate auto transport in the U.S. must be registered with the Federal Motor Carrier Safety Administration (FMCSA). Before a carrier is assigned to your car, we check that its operating authority is active and that cargo insurance is on file. You can verify any carrier yourself on the FMCSA website — our guide to <a href="@/guides/how-to-choose-a-car-shipping-company/">choosing a car shipping company</a> shows how.</p>
<p>For how coverage works in transit, read <a href="@/guides/car-shipping-insurance/">car shipping insurance explained</a>.</p></div>
<div class="prose"><h2>Questions or concerns?</h2><p>If anything about your shipment is not right, call your coordinator or our main line at <a href="tel:{TEL}">{PHONE}</a>. We would rather hear about a problem early and fix it than learn about it in a review.</p><p><a class="btn btn-n" href="@/contact/">Contact Patmos</a></p></div></div></section>'''
    page(slug='about', title='About Patmos Car Shipping | Honest Auto Transport',
         desc='Learn about Patmos Car Shipping: real prices, $0 to book, carriers with verified authority and insurance, and one coordinator from quote to keys.',
         h1='About Patmos Car Shipping', body=hero + body, crumbs=[('', 'Home'), (None, 'About')], priority='0.5')

    # ---------- CONTACT ----------
    body = f'''<section class="hero h-light hero-light"><div class="wrap">{crumbs_html([("", "Home"), (None, "Contact")])}
<div class="grid"><div><span class="kicker">Contact Patmos</span><h1 style="margin-top:16px">Talk to a car shipping specialist</h1>
<p class="lead">Real people, 7 days a week. Call for a price on the phone, ask about an existing shipment or request a quote online and we will get back to you.</p>
<div class="cols" style="--c:2;gap:14px;margin-top:26px;max-width:620px">
<a class="card" href="tel:{TEL}"><div class="ic">📞</div><h3>Call us</h3><p style="font-size:22px;font-weight:800;color:var(--blue);margin:0">{PHONE}</p><span class="more">Tap to call →</span></a>
<a class="card" href="sms:{TEL}"><div class="ic">💬</div><h3>Text us</h3><p style="font-size:22px;font-weight:800;color:var(--blue);margin:0">{PHONE}</p><span class="more">Send a text →</span></a></div>
<p class="fine" style="margin-top:16px">Prefer to start online? Use the form — it takes about a minute.</p></div>
{qform("Request a quote", "We reply with your all-in price")}</div></div></section>
<section class="sec"><div class="wrap"><div class="sec-head"><h2>Helpful before you call</h2></div>{linkgrid([("how-it-works/", "How it works", "The 3-step process"), ("car-shipping-cost/", "Car shipping cost", "Price factors"), ("guides/how-to-prepare-your-car-for-shipping/", "Prepare your car", "Checklist"), ("guides/car-shipping-insurance/", "Insurance", "Who covers what")])}</div></section>'''
    page(slug='contact', title='Contact Patmos Car Shipping | Call (839) 866-3909',
         desc='Contact Patmos Car Shipping: call or text (839) 866-3909, 7 days a week, or request a free car shipping quote online in about a minute.',
         h1='Talk to a car shipping specialist', body=body, crumbs=[('', 'Home'), (None, 'Contact')], priority='0.5', cta=False)
