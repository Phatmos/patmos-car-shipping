from core import *
from content.data import *
from blocks import *

def build():
    calc_rows = []
    for d in (300, 500, 750, 1000, 1500, 2000, 2500, 2730):
        calc_rows.append([f'{d:,} miles', f'<b>{money(price(d, "small"))}</b>', f'<b>{money(price(d))}</b>', f'<b>{money(price(d, "suv"))}</b>', f'<b>{money(price(d, "pickup"))}</b>', f'<b>{money(price(d, mode="enclosed"))}</b>', f'${price(d)/d:.2f}'])
    pcards = f'''<div class="hh-chips" style="margin-top:22px"><span>~500 mi · from {money(price(500))}</span><span>~1,000 mi · from {money(price(1000))}</span><span>FL → CA · from {money(price(2730))}</span></div>'''
    hero_html = hero([("", "Home"), (None, "Car shipping cost")], "2026 price guide", "Real numbers, no teaser prices", 'How much does it cost to <span class="hl">ship a car?</span>',
        f"Most people pay about $500–$1,000 to ship a car a few hundred miles and {money(price(2350))}–{money(price(3080))} coast to coast on an open carrier. Here is exactly what moves the price — and how to get yours.",
        "cheapest-way-to-ship-a-car", "Car keys, a U.S. road map and a calculator on a table", extra=pcards)
    body = f'''<section class="sec"><div class="wrap layout"><div class="prose">
<h2 id="table">Car shipping cost by distance and vehicle</h2>
<p>The table below uses the same pricing model as our online calculator. It shows estimated starting prices for running vehicles on open carriers, plus enclosed for a midsize car. The last column shows the cost per mile — notice how it falls as distance grows.</p>
{table(["Distance", "Small car", "Midsize", "SUV", "Pickup", "Enclosed (midsize)", "Per mile"], calc_rows, "Estimates for running vehicles with flexible pickup dates. Peak season, remote ZIP codes, non-running vehicles and fixed dates increase the price. Your quote confirms the exact cost.")}

<h2 id="factors">7 factors that determine your price</h2>
<h3>1. Distance</h3>
<p>Distance is the biggest factor, but the relationship is not linear. Short trips carry a high fixed cost — the driver’s time to load, unload and detour — so the cost per mile is high. On long routes, that fixed cost is spread over thousands of miles: a coast-to-coast shipment often works out to around 55–60 cents a mile, while a 300-mile trip can be more than $1.50 a mile.</p>
<h3>2. Vehicle size and weight</h3>
<p>Car carriers have limits on space and weight. A compact sedan is the cheapest to ship; midsize SUVs and pickups cost roughly 5–15% more; full-size vans and dually trucks more still. Motorcycles cost less than cars.</p>
<h3>3. Open vs. enclosed transport</h3>
<p><a href="@/enclosed-auto-transport/">Enclosed</a> shipping typically costs 40–60% more than <a href="@/open-auto-transport/">open</a> because enclosed trucks carry fewer cars. Compare both in our <a href="@/guides/open-vs-enclosed-car-transport/">open vs. enclosed guide</a>.</p>
<h3>4. Season and demand</h3>
<p>Car shipping prices follow demand. Snowbird season drives prices into Florida up from October to December and out of Florida from March to May — by roughly 20–30% on affected routes. Summer is also busy nationwide because of moving season. See <a href="@/guides/snowbird-car-shipping-florida/">seasonal timing</a>.</p>
<h3>5. Route and location</h3>
<p>Major interstate corridors have many trucks and competitive prices. Rural pickups, mountain towns and islands cost more because the driver must leave the main route. Meeting near a highway can lower your price.</p>
<h3>6. Vehicle condition</h3>
<p>A car that does not run, steer or brake needs a winch and extra handling, which typically adds $100–$200.</p>
<h3>7. Pickup flexibility and speed</h3>
<p>Flexible dates let us match your car to a truck already on your route. A fixed, urgent date requires <a href="@/expedited-car-shipping/">expedited service</a>, usually about 20–30% more.</p>

<h2 id="routes">Florida ⇄ California price examples</h2>
<p>Estimated starting prices for a midsize car on our main lane:</p>
{table(["Route", "Distance", "Open", "Enclosed"], [[f'<a href="@/{pair_slug(a, b)}/">{CITIES[a]["name"]} → {CITIES[b]["name"]}</a>', f'~{miles(a, b):,} mi', f'<b>{money(price(miles(a, b)))}</b>', f'<b>{money(price(miles(a, b), mode="enclosed"))}</b>'] for a, b in PAIRS])}

<h2 id="included">What is included in a Patmos quote</h2>
<ul><li>Door-to-door pickup and delivery (or the nearest safe meeting point)</li><li>Carrier cargo insurance for damage caused in transit</li><li>Fuel, tolls and the driver’s time</li><li>A signed pickup and delivery inspection (bill of lading)</li><li>Updates in transit and one coordinator from quote to keys</li></ul>
<p>You pay <strong>$0 to book</strong>. Nothing is charged until a carrier is assigned to your car.</p>

<h2 id="hidden">Are there hidden fees?</h2>
<p>There should not be. Ask any company whether its price is all-in. The fees that legitimately change a price are disclosed up front: non-running vehicles, oversized or modified vehicles, and expedited pickup. Be wary of quotes far below the market — they often fail to attract a carrier and come back higher later. Read <a href="@/guides/cheapest-way-to-ship-a-car/">how to ship a car cheaply without lowball traps</a>.</p>

<h2 id="vs-drive">Is it cheaper to ship or drive?</h2>
<p>For trips under 500 miles, driving yourself is often cheaper. For cross-country moves, add up 2,500+ miles of fuel, 4–5 nights in hotels, meals, time off work and the wear of a quarter-year’s mileage in one week — shipping usually comes out close, and it saves you the trip.</p>
</div><aside class="aside">{aside_cta("Get your exact price")}<div class="box toc"><h3>On this page</h3><ol><li><a href="#table">Cost by distance</a></li><li><a href="#factors">7 price factors</a></li><li><a href="#routes">FL ⇄ CA examples</a></li><li><a href="#included">What is included</a></li><li><a href="#hidden">Hidden fees</a></li><li><a href="#vs-drive">Ship vs. drive</a></li></ol></div>
<div class="box"><h3>Price a specific route</h3><ul><li><a href="@/florida-to-california-car-shipping/">Florida to California</a></li><li><a href="@/california-to-florida-car-shipping/">California to Florida</a></li><li><a href="@/cross-country-car-shipping/">Cross-country shipping</a></li></ul></div></aside></div></section>'''
    page(slug='car-shipping-cost', title='Car Shipping Cost 2026: How Much to Ship a Car? | Patmos',
         desc='How much does it cost to ship a car? See 2026 prices by distance and vehicle, cost per mile, the 7 factors that change your quote and route examples.',
         h1='How much does it cost to ship a car?', body=hero_html + brands() + body.replace('</aside></div></section>', '</aside></div></section>', 1) + deals_strip(picks=('online', 'multi-car', 'senior')) + vehicles(2730, 'from Florida to California') + options(2730, 'Miami, FL', 'Los Angeles, CA') + f'<section class="sec"><div class="wrap">{season_card(price(2730), OUT_FL, "Seasonal prices: Florida → California", MONTHS, "midsize car, open carrier")}</div></section>' + tickets_section([('Florida → California', [city_ticket(a, b, dark=i % 2 == 1) for i, (a, b) in enumerate([(a, b) for a in FL for b in CA][:6])]), ('California → Florida', [city_ticket(a, b, dark=i % 2 == 1) for i, (a, b) in enumerate([(a, b) for a in CA for b in FL][:6])])], title='Price examples by route', kicker='Route tickets') + compare(), service='Car shipping', crumbs=[('', 'Home'), (None, 'Car shipping cost')], priority='0.9',
         faq=[('How much does it cost to ship a car?', f'<p>Roughly $500–$1,000 for routes of a few hundred miles and about {money(price(2350))}–{money(price(3080))} coast to coast for a midsize car on an open carrier.</p>'),
              ('What is the average cost to ship a car per mile?', '<p>It falls with distance: often more than $1 per mile on short routes and about $0.55–$0.65 per mile on cross-country routes.</p>'),
              ('How much does it cost to ship a car to another state?', '<p>Most interstate shipments cost $520–$1,290 depending on distance; coast-to-coast routes cost more.</p>'),
              ('Is enclosed car shipping more expensive?', '<p>Yes, typically 40–60% more than open transport.</p>'),
              ('Do I have to pay upfront?', '<p>Not with Patmos — you pay $0 to book, and nothing is charged until a carrier is assigned.</p>')])
