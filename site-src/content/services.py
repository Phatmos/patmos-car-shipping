from core import *
from blocks import *
from content.data import *

def price_rows(mode):
    rows = []
    for label, miles in (('Short interstate (~500 mi)', 500), ('Regional (~1,000 mi)', 1000), ('Half-country (~1,500 mi)', 1500), ('Florida → California (~2,730 mi)', 2730)):
        rows.append([label, f'<b>{money(price(miles, "small", mode))}</b>', f'<b>{money(price(miles, "mid", mode))}</b>', f'<b>{money(price(miles, "suv", mode))}</b>', f'<b>{money(price(miles, "pickup", mode))}</b>'])
    return table(['Route distance', 'Small car', 'Midsize car', 'SUV', 'Pickup'], rows,
                 'Estimated starting prices for operable vehicles, based on the same pricing model as our online calculator. Season, exact ZIP codes and pickup flexibility change the final price; your quote confirms it.')

ROUTE_LINKS = [('florida-to-california-car-shipping/', 'Florida to California', 'Our core lane'), ('california-to-florida-car-shipping/', 'California to Florida', 'West to east'),
               ('miami-to-los-angeles-car-shipping/', 'Miami to Los Angeles', '~2,730 mi'), ('los-angeles-to-miami-car-shipping/', 'Los Angeles to Miami', '~2,730 mi')]

def service_page(slug, title, desc, h1, service, hero_html, body, faq, crumb, lcp=None, og=None, active='open'):
    fl = [city_ticket(a, b, dark=i % 2 == 1) for i, (a, b) in enumerate([(a, b) for a in FL for b in CA][:6])]
    ca = [city_ticket(a, b, dark=i % 2 == 1) for i, (a, b) in enumerate([(a, b) for a in CA for b in FL][:6])]
    tks = tickets_section([('Florida → California', fl), ('California → Florida', ca)], title='Popular routes for ' + crumb.lower(), kicker='Route tickets')
    full = (hero_html + brands() + options(2730, 'Miami, FL', 'Los Angeles, CA', active=active) + body
            + vehicles(2730, 'from Miami to Los Angeles') + process('Miami, FL', 'Los Angeles, CA', price(2730)) + trust() + deals_strip(picks=('multi-car', 'online', 'military')) + tks + photo_story() + compare())
    mode = {'enclosed-auto-transport': 'enclosed', 'expedited-car-shipping': 'expedited'}.get(slug, 'open')
    if mode == 'enclosed':  # enclosed page: the quote form starts on "Enclosed carrier"
        full = full.replace('name="carrier" value="open" checked>', 'name="carrier" value="open">', 1).replace('name="carrier" value="enclosed">', 'name="carrier" value="enclosed" checked>', 1)
    page(slug=slug, title=title, desc=desc, h1=h1, service=service, body=full, faq=faq, offers=(price(500, 'small', mode), price(3080, 'lsuv', mode), 'Estimated starting prices from ~500-mile interstate moves to coast to coast', price(500, mode='enclosed')),
         crumbs=[('', 'Home'), (None, crumb)], lcp=lcp, og=og or 'florida-to-california-interstate', priority='0.8')

def build():
    # ---------------- OPEN ----------------
    _old_hero = f'''<section class="hero h-split on-dark"><div class="wrap">{crumbs_html([("", "Home"), (None, "Open auto transport")])}
<div class="grid"><div><span class="kicker">Most popular · best value</span>
<h1 style="margin-top:16px">Open auto transport — <span class="hl">the smart, affordable</span> way to ship a car</h1>
<p class="lead">Your car rides on the same double-deck carriers dealerships use to deliver new cars. Insured, door to door, and typically 30–40% less than enclosed shipping.</p>
<ul class="hero-pills"><li>From {money(price(500, "small"))} on short routes</li><li>Insured carriers</li><li>$0 to book</li></ul>
<div style="margin-top:28px;border-radius:20px;overflow:hidden;max-width:620px"><img src="@/assets/open-carrier.webp" alt="Open car carrier loaded with vehicles on two decks" width="1376" height="768" fetchpriority="high"></div></div>
{qform("Price your open-carrier shipment", "Instant estimate · no credit card")}</div></div></section>'''
    body = f'''<section class="sec"><div class="wrap split"><div class="prose">
<h2>What is open car shipping?</h2>
<p>Open car shipping means your vehicle travels on an open trailer — the two-level car carriers you see on every interstate. Each truck typically carries 7 to 10 vehicles, secured with wheel straps or chains. Because the cost of the truck, fuel and driver is shared by everyone on board, open transport is the most economical way to move a car between states.</p>
<p>It is also the most widely available. The majority of car carriers on U.S. highways are open, which means more trucks on more routes, faster pickup windows and more flexibility on dates. That is why roughly nine out of ten private customers choose open transport.</p>
<h2>Is open transport safe for my car?</h2>
<p>Yes. Your car is exposed to the same conditions it would face if you drove it — sun, rain and road dust — but without adding miles, tire wear or the risk of a breakdown along the way. Licensed carriers carry cargo insurance for damage they cause in transit, and every car is inspected and documented on the bill of lading before it is loaded.</p>
</div><div class="ph">{img("open-vs-enclosed-car-transport", "Open car carrier next to an enclosed car trailer at a truck stop", sizes="(max-width:900px) 100vw, 600px")}</div></div></section>
<section class="sec sec-s"><div class="wrap"><div class="sec-head"><h2>Open auto transport prices</h2><p>Typical starting prices by distance and vehicle size. Larger vehicles take more deck space and weight capacity, so they cost a little more.</p></div>{price_rows("open")}
<p style="margin-top:20px">Want the details behind these numbers? Read <a href="@/car-shipping-cost/">how car shipping prices are calculated</a>.</p></div></section>
<section class="sec"><div class="wrap"><div class="sec-head"><h2>Who open transport is right for</h2></div><div class="cols" style="--c:3">
<div class="card"><div class="ic">{di("car")}</div><h3>Daily drivers</h3><p>Sedans, hatchbacks, crossovers and EVs that you would happily park on the street.</p></div>
<div class="card"><div class="ic">{di("pickup")}</div><h3>SUVs and pickups</h3><p>Standard and mid-size trucks and SUVs fit open decks easily. Tell us about lift kits or oversized tires.</p></div>
<div class="card"><div class="ic">{di("home")}</div><h3>Relocations</h3><p>Moving for work, the military or school? Open transport is the budget-friendly way to get your car there.</p></div>
<div class="card"><div class="ic">{di("palm")}</div><h3>Snowbirds</h3><p>Seasonal moves to and from Florida — see <a href="@/guides/snowbird-car-shipping-florida/">snowbird timing tips</a>.</p></div>
<div class="card"><div class="ic">{di("cart")}</div><h3>Online purchases</h3><p>Bought a car from a dealer or private seller in another state? We pick it up and deliver it to you.</p></div>
<div class="card"><div class="ic">{di("key")}</div><h3>Leases and returns</h3><p>Ship a leased car to your new city or back for turn-in without adding miles.</p></div>
</div></div></section>
<section class="sec sec-s"><div class="wrap split"><div class="prose">
<h2>Open vs. enclosed in one minute</h2>
<p><strong>Choose open</strong> if you want the best price, the fastest pickup and your car is a typical everyday vehicle.</p>
<p><strong>Choose <a href="@/enclosed-auto-transport/">enclosed</a></strong> if your car is exotic, classic, freshly painted or has very low ground clearance — anything where a rock chip or road grime would be a real problem.</p>
<p>Still deciding? Our full <a href="@/guides/open-vs-enclosed-car-transport/">open vs. enclosed comparison</a> covers cost, protection and availability side by side.</p>
</div><div class="prose"><h2>How it works</h2><ol class="steps" style="grid-template-columns:1fr">
<li><h3>Get your price</h3><p>Online or by phone — all-in, $0 to book.</p></li>
<li><h3>Pickup and inspection</h3><p>The driver documents your car on the bill of lading with you, then loads it.</p></li>
<li><h3>Delivered to your door</h3><p>Track the truck, inspect the car together and drive away.</p></li></ol></div></div></section>
<section class="sec"><div class="wrap"><div class="sec-head"><h2>Popular open-carrier routes</h2></div>{linkgrid(ROUTE_LINKS)}</div></section>'''
    hero_html = hero([("", "Home"), (None, "Open auto transport")], "Open carrier", "Most popular · best value", 'Open auto transport — <span class="hl">the smart, affordable</span> way to ship a car', "Your car rides on the same double-deck carriers dealerships use to deliver new cars. Insured, door to door, and typically 30–40% less than enclosed shipping.", "open-carrier.webp", "Open car carrier loaded with vehicles on two decks", bg_is_asset=True)
    service_page('open-auto-transport', 'Open Auto Transport: Affordable Open Car Shipping | Patmos',
        'Ship your car on an open carrier — the most affordable, widely available way to move a vehicle between states. Insured carriers, door to door, $0 to book.',
        'Open auto transport', 'Open auto transport', hero_html, body, [
        ('What is open auto transport?', '<p>Shipping your car on an open, multi-car trailer. It is the most common and most affordable car shipping method in the U.S.</p>'),
        ('How much does open car shipping cost?', f'<p>Roughly {money(price(500, "small"))}–{money(price(500, "suv"))} for a ~500-mile route and about {money(price(2730))} for a midsize car from Florida to California. Your exact price depends on the route, vehicle and season.</p>'),
        ('Will my car get dirty on an open carrier?', '<p>It may arrive with some road dust, just as if you had driven it. A quick wash fixes it. If that is a concern, choose enclosed transport.</p>'),
        ('Can I put personal items in the car?', '<p>Carriers ask that the car be empty except for standard equipment. Personal items are not covered by cargo insurance.</p>'),
        ('Is my car insured on an open carrier?', '<p>Yes. We use carriers with active authority and cargo insurance we have checked. See <a href="@/guides/car-shipping-insurance/">car shipping insurance explained</a>.</p>'),
        ], 'Open auto transport', og='open-vs-enclosed-car-transport')

    # ---------------- ENCLOSED ----------------
    o, e = price(2730), price(2730, mode='enclosed')
    _old_hero = f'''<section class="hero h-light hero-light"><div class="wrap">{crumbs_html([("", "Home"), (None, "Enclosed auto transport")])}
<div class="grid"><div><span class="kicker">White-glove protection</span>
<h1 style="margin-top:16px">Enclosed car shipping for cars that <span class="hlb">deserve a roof</span></h1>
<p class="lead">Fully covered trailers, soft tie-downs and lift-gate loading for exotic, luxury, classic and low-clearance vehicles. Shielded from weather, sun and road debris from pickup to delivery.</p>
<div class="hero-actions"><a class="btn btn-o btn-lg" href="#quote">Get an enclosed quote</a><a class="btn btn-g btn-lg" href="tel:{TEL}" style="color:var(--navy)">{PHONE}</a></div>
<ul class="hero-pills"><li>Hard- and soft-sided trailers</li><li>Lift gates for low cars</li><li>Higher cargo limits</li></ul></div>
<div class="ph" style="position:relative">{img("enclosed-gt3rs", "Porsche sports car on the lift-gate ramp of an enclosed trailer", eager=True, sizes="(max-width:900px) 100vw, 560px")}
<div style="position:absolute;left:16px;bottom:16px;background:#fff;border-radius:16px;padding:14px 18px;box-shadow:var(--shadow)"><span class="fine" style="margin:0">FL → CA, midsize, enclosed</span><div style="font-size:26px;font-weight:800;color:var(--blue)">from {money(e)}</div></div></div></div></div></section>'''
    body = f'''<section class="sec"><div class="wrap split"><div class="prose">
<h2>What is enclosed auto transport?</h2>
<p>Enclosed auto transport moves your vehicle inside a covered trailer instead of on an open deck. Hard-sided trailers are fully walled metal boxes; soft-sided trailers use heavy-duty curtains on a rigid frame. Both keep out rain, hail, sun, dust and the small stones kicked up on highways.</p>
<p>Enclosed carriers usually haul fewer vehicles — often between two and seven — and many are operated by drivers who specialize in high-value cars. Lift gates replace steep ramps, so low-clearance cars load without scraping, and soft straps secure the wheels without touching the frame or suspension.</p>
<h2>Which vehicles should ship enclosed?</h2>
<ul><li><strong>Exotic and supercars</strong> — Lamborghini, Ferrari, McLaren, Porsche GT models</li>
<li><strong>Luxury cars</strong> — high-end Mercedes-Benz, BMW, Bentley, Rolls-Royce, Tesla Model S Plaid</li>
<li><strong>Classic and collector cars</strong> — original paint, chrome and trim that are hard to replace</li>
<li><strong>Restored and custom builds</strong> — fresh paint stays soft for weeks</li>
<li><strong>Show and auction cars</strong> that must arrive spotless</li></ul>
</div><div><div class="card" style="background:var(--navy);color:#fff;border:0"><h3 style="color:#fff">Open vs. enclosed — Florida to California</h3>
<p style="color:#C9D8EA">Midsize car, estimated starting price</p>
<div class="cols" style="--c:2;gap:12px"><div class="pcard"><span class="fine">Open carrier</span><div class="p">{money(o)}</div></div><div class="pcard" style="border:2px solid var(--orange)"><span class="badge">Enclosed</span><div class="p">{money(e)}</div></div></div>
<p style="color:#C9D8EA;margin:14px 0 0;font-size:14px">Enclosed typically costs about 40–60% more. For a high-value car, that difference is often a fraction of one paint repair.</p></div></div></div></section>
<section class="sec sec-s"><div class="wrap"><div class="sec-head"><h2>Enclosed car transport prices</h2><p>Estimated starting prices for enclosed shipping by distance and vehicle size.</p></div>{price_rows("enclosed")}</div></section>
<section class="sec"><div class="wrap"><div class="sec-head"><h2>What you get with enclosed shipping</h2></div><div class="cols" style="--c:4">
<div class="card"><div class="ic">{di("umbrella")}</div><h3>Weather-proof</h3><p>No rain, hail, salt spray or sun exposure.</p></div>
<div class="card"><div class="ic">{di("lift")}</div><h3>Lift-gate loading</h3><p>No steep ramps for low splitters and side skirts.</p></div>
<div class="card"><div class="ic">{di("shield")}</div><h3>Higher coverage</h3><p>Enclosed carriers often carry higher cargo insurance limits.</p></div>
<div class="card"><div class="ic">{di("eye")}</div><h3>Discreet</h3><p>Your car is out of sight for the whole trip.</p></div></div></div></section>
<section class="sec sec-s"><div class="wrap split"><div class="prose"><h2>Booking tips for enclosed transport</h2>
<p>Enclosed trucks are fewer than open ones, so book a little earlier — ideally two to three weeks ahead, more during the fall <a href="@/guides/snowbird-car-shipping-florida/">snowbird season</a> when demand for Florida routes peaks. Tell us the car's ground clearance and any aero parts so we match it to a trailer with the right loading equipment.</p>
<p>If you have agreed-value insurance on a classic, check whether your policy requires enclosed transport. Our <a href="@/guides/car-shipping-insurance/">insurance guide</a> explains how carrier coverage and your own policy work together.</p></div>
{aside_cta("Get your enclosed price", "Tell us about your car — we match the right trailer.")}</div></section>
<section class="sec"><div class="wrap"><div class="sec-head"><h2>Enclosed shipping on our main lanes</h2></div>{linkgrid(ROUTE_LINKS)}</div></section>'''
    hero_html = hero([("", "Home"), (None, "Enclosed auto transport")], "Enclosed", "White-glove protection", 'Enclosed car shipping for cars that <span class="hl">deserve a roof</span>', "Fully covered trailers, soft tie-downs and lift-gate loading for exotic, luxury, classic and low-clearance vehicles — shielded from weather, sun and road debris.", "enclosed-gt3rs", "Porsche 911 GT3 RS being loaded onto the ramp of an enclosed car trailer")
    service_page('enclosed-auto-transport', 'Enclosed Auto Transport & Enclosed Car Shipping | Patmos',
        'Enclosed car shipping for exotic, luxury and classic vehicles: covered trailers, lift-gate loading and soft tie-downs. See prices and get a quote.',
        'Enclosed car shipping', 'Enclosed auto transport', hero_html, body, [
        ('How much does enclosed car shipping cost?', f'<p>Usually about 40–60% more than open transport. A midsize car from Florida to California runs around {money(e)} enclosed versus {money(o)} open (estimates).</p>'),
        ('Is enclosed car transport worth it?', '<p>For exotic, classic, restored or very low cars, yes. For a typical daily driver, open transport is usually the better value.</p>'),
        ('What is the difference between hard-sided and soft-sided enclosed trailers?', '<p>Hard-sided trailers have solid metal walls; soft-sided trailers use heavy curtains on a frame. Both protect from weather and debris; hard-sided offers the most protection.</p>'),
        ('Do enclosed carriers take longer?', '<p>Transit time is similar. Pickup can take a little longer to schedule because there are fewer enclosed trucks, so book early.</p>'),
        ], 'Enclosed auto transport', lcp='enclosed-gt3rs', og='enclosed-gt3rs', active='enclosed')

    # ---------------- EXPEDITED ----------------
    _old_hero = f'''<section class="hero h-split on-dark" style="background:linear-gradient(160deg,#0A2342 0%,#08386E 55%,#E86F0C 140%)"><div class="wrap">{crumbs_html([("", "Home"), (None, "Expedited car shipping")])}
<div class="grid"><div><span class="kicker">Priority pickup</span>
<h1 style="margin-top:16px">Expedited car shipping when <span class="hl">the date can't move</span></h1>
<p class="lead">Closing on a house, starting a new job or flying out on Friday? Expedited service puts your car at the front of the line with a priority pickup date and a dedicated coordinator.</p>
<div class="statrow"><div><b>1–2 days</b><span>typical priority pickup*</span></div><div><b>Locked</b><span>first-available date</span></div><div><b>1</b><span>coordinator, start to finish</span></div></div>
<p class="fine" style="color:#B7CBE2;margin-top:10px">*Subject to carrier availability on your route; confirmed when you book.</p></div>
{qform("Get an expedited price", "Tell us your must-have pickup date", btn="Check priority pickup")}</div></div></section>'''
    body = f'''<section class="sec"><div class="wrap split"><div class="prose">
<h2>What is expedited car shipping?</h2>
<p>Standard car shipping schedules your pickup within a window — usually one to five business days — so your car can join a truck already running your route. Expedited shipping reverses that: we pay the carrier a premium to plan around <em>your</em> date, so your car is picked up first, typically within one to two days of booking where capacity exists.</p>
<p>Once your car is on the truck, transit follows the same safety rules as any shipment: federal hours-of-service limits mean a coast-to-coast trip still takes several days. What expedited saves is the waiting time before pickup, plus a tighter, more predictable schedule.</p>
<h2>When expedited makes sense</h2>
<ul><li>You are flying out and the car must leave before you do</li><li>A closing date, lease end or job start that will not move</li><li>Military PCS orders with short notice</li><li>A dealer or buyer deadline on a car you sold or bought</li><li>Peak season, when standard pickup windows stretch longer</li></ul>
</div><div class="ph">{img("how-long-does-car-shipping-take", "Car carrier driving on a desert interstate at sunset", sizes="(max-width:900px) 100vw, 600px")}</div></div></section>
<section class="sec sec-s"><div class="wrap"><div class="sec-head"><h2>Expedited shipping prices</h2><p>Expedited service usually adds about 20–30% to the standard open-carrier price.</p></div>{price_rows("expedited")}</div></section>
<section class="sec"><div class="wrap"><div class="sec-head"><h2>Standard vs. expedited</h2></div>
{table(["", "Standard", "Expedited"], [["Pickup window", "1–5 business days", "Priority, typically 1–2 days"], ["Price", "Baseline", "About 20–30% more"], ["Transit time", "Same", "Same, with a tighter schedule"], ["Best for", "Flexible dates, best price", "Fixed deadlines"]])}
<h3 style="margin-top:34px">How we make expedited work</h3>
<p>When you book expedited, your coordinator offers the shipment to carriers already near your pickup address at a premium rate, so it becomes the most attractive load on the board. Once a driver accepts, you get a confirmed pickup day and the driver’s ETA. If capacity on your route is tight, we tell you that up front instead of promising a date we cannot keep.</p>
<h3>Tips for the fastest possible shipment</h3>
<ul><li>Book as soon as your dates are known — even expedited is easier with a day or two of notice.</li><li>Have the car ready to go: clean, keys available, someone on site.</li><li>Choose a pickup spot near a major highway.</li><li>Choose open transport — there are far more open trucks than enclosed ones.</li></ul>
<p>Not in a rush? <a href="@/open-auto-transport/">Standard open transport</a> is the best value, and our guide to <a href="@/guides/how-long-does-car-shipping-take/">car shipping transit times</a> helps you plan.</p></div></section>'''
    hero_html = hero([("", "Home"), (None, "Expedited car shipping")], "Expedited", "Priority pickup", 'Expedited car shipping when <span class="hl">the date can’t move</span>', "Closing on a house, starting a new job or flying out on Friday? Expedited service puts your car at the front of the line with a priority pickup date and a dedicated coordinator.", "how-long-does-car-shipping-take", "Loaded car carrier on a desert interstate at sunset")
    service_page('expedited-car-shipping', 'Expedited Car Shipping: Fast, Priority Pickup | Patmos',
        'Need your car shipped fast? Expedited car shipping gives you a priority pickup date and a dedicated coordinator. See prices and how fast it really is.',
        'Expedited car shipping', 'Expedited car shipping', hero_html, body, [
        ('How fast is expedited car shipping?', '<p>Pickup is prioritized, typically within 1–2 days of booking where carriers are available. Transit time on the road is similar to standard shipping.</p>'),
        ('How much more does expedited shipping cost?', '<p>Usually about 20–30% more than the standard open-carrier price for the same route.</p>'),
        ('Can I get same-day car shipping?', '<p>Sometimes on popular routes, but it cannot be promised. Call us and we will check live carrier availability.</p>'),
        ], 'Expedited car shipping', og='how-long-does-car-shipping-take', lcp='how-long-does-car-shipping-take', active='expedited')

    # ---------------- DOOR TO DOOR ----------------
    _old_hero = f'''<section class="hero h-photo on-dark">{img("how-to-ship-a-car-to-another-state", "A sedan being driven up the ramp of an open car carrier on a residential street", cls="bg", eager=True, sizes="100vw")}
<div class="wrap">{crumbs_html([("", "Home"), (None, "Door-to-door car shipping")])}<div class="grid"><div>
<span class="kicker">From your driveway to theirs</span>
<h1 style="margin-top:16px">Door-to-door car shipping, <span class="hl">no terminals</span></h1>
<p class="lead">We pick up your car at your home, office or dealership and deliver it to your new address — or the closest safe spot a big truck can reach. No drop-off lots, no extra rides.</p>
<div class="hero-actions"><a class="btn btn-o btn-lg" href="@/car-shipping-quote/">Get a door-to-door quote</a><a class="btn btn-g btn-lg" href="tel:{TEL}">{PHONE}</a></div></div>
<div class="card" style="background:rgba(255,255,255,.95);color:var(--ink);border:0"><h2 style="font-size:20px">Included with every shipment</h2><ul class="tlist" style="margin-top:6px"><li>Pickup at your address</li><li>Signed photo inspection</li><li>Text updates in transit</li><li>Delivery to your door</li></ul></div></div></div></section>'''
    body = f'''<section class="sec"><div class="wrap split"><div class="prose">
<h2>How door-to-door auto transport works</h2>
<p>Door-to-door car shipping means the carrier comes to you. You give us a pickup address and a delivery address, and the driver coordinates exact timing by phone as they approach. There is no terminal drop-off, no storage fee and no second trip to collect your car.</p>
<p>It is the default for every Patmos shipment, whether it is a sedan going from <a href="@/miami-car-shipping/">Miami</a> to <a href="@/los-angeles-car-shipping/">Los Angeles</a> or an SUV moving across a single state line.</p>
<h2>"As close as safely possible" — what that means</h2>
<p>A fully loaded car carrier can be 75–80 feet long and over 13 feet tall. Many neighborhoods have narrow streets, low branches, tight cul-de-sacs, gated entries or local rules against large commercial vehicles. When a truck cannot legally or safely reach your door, the driver will suggest a nearby meeting point — usually a large shopping center or big-box store parking lot a few minutes away.</p>
<div class="tip"><p><strong>Tip for condos and HOAs:</strong> ask your building or HOA in advance where large trucks may stop, and share it with your coordinator. Downtown high-rises in places like Brickell, Miami and downtown Los Angeles often have a loading zone that works well.</p></div>
</div><div class="prose"><h2>Door-to-door vs. terminal-to-terminal</h2>
{table(["", "Door to door", "Terminal to terminal"], [["Pickup", "Your address or nearby", "You drive to a lot"], ["Delivery", "Your address or nearby", "You collect from a lot"], ["Storage fees", "None", "Possible after a few days"], ["Convenience", "Highest", "Lower"]])}
<p>Terminal shipping can occasionally save a little money, but with storage fees and extra trips it is rarely worth it for private customers. That is why we focus on door-to-door service.</p></div></div></section>
<section class="sec sec-s"><div class="wrap"><div class="sec-head"><h2>Your door-to-door timeline</h2></div><ol class="steps">
<li><h3>Book online or by phone</h3><p>Share both addresses and any access notes — gates, parking rules, building loading zones.</p></li>
<li><h3>Driver calls ahead</h3><p>You get a call when the truck is close. Walk around the car together and sign the bill of lading.</p></li>
<li><h3>Delivered to your door</h3><p>Same call-ahead at delivery, a final inspection against the pickup notes and you are done.</p></li></ol></div></section>
<section class="sec"><div class="wrap split"><div class="prose"><h2>Door-to-door for car buyers and sellers</h2>
<p>Bought a car from a dealer or private seller in another state? Door-to-door shipping lets the carrier pick it up straight from the seller — a dealership lot, an auction yard or a private driveway — and bring it to your home. Give us the seller’s contact details and hours; we coordinate the release so you do not have to fly out. Selling to an out-of-state buyer works the same way in reverse.</p>
<h2>What to have ready on pickup day</h2>
<ul><li>One set of keys, including any trunk or wheel-lock keys</li><li>A person 18+ to sign the inspection report (it does not have to be you)</li><li>Access instructions: gate codes, building contacts, parking rules</li><li>A clean car with personal items removed — see the <a href="@/guides/how-to-prepare-your-car-for-shipping/">preparation checklist</a></li></ul></div>
<div class="prose"><h2>Delivering to an apartment or office</h2>
<p>For apartments, campuses and offices, the receiving person can meet the driver at the curb or a nearby lot during the delivery window. If nobody can be there, tell your coordinator early — we can arrange delivery to a trusted friend or family member instead. Rescheduling at the last minute can add cost, because the truck has other cars to deliver on the same run.</p>
<div class="tip"><p><strong>Good to know:</strong> drivers call ahead, usually 12–24 hours before arrival and again when they are close. Keep your phone on during the window.</p></div></div></div></section>
<section class="sec"><div class="wrap"><div class="sec-head"><h2>Door-to-door in our main cities</h2></div>
{linkgrid([("miami-car-shipping/", "Miami", "Florida"), ("tampa-car-shipping/", "Tampa", "Florida"), ("orlando-car-shipping/", "Orlando", "Florida"), ("jacksonville-car-shipping/", "Jacksonville", "Florida"), ("los-angeles-car-shipping/", "Los Angeles", "California"), ("san-diego-car-shipping/", "San Diego", "California"), ("san-francisco-car-shipping/", "San Francisco", "California"), ("sacramento-car-shipping/", "Sacramento", "California")])}</div></section>'''
    hero_html = hero([("", "Home"), (None, "Door-to-door car shipping")], "Door to door", "From your driveway to theirs", 'Door-to-door car shipping, <span class="hl">no terminals</span>', "We pick up your car at your home, office or dealership and deliver it to your new address — or the closest safe spot a big truck can reach. No drop-off lots, no extra rides.", "how-to-ship-a-car-to-another-state", "A sedan being driven onto a car carrier on a residential street")
    service_page('door-to-door-car-shipping', 'Door-to-Door Car Shipping & Auto Transport | Patmos',
        'Door-to-door car shipping: we pick up at your home or office and deliver to your new address — no terminals or storage fees. Learn how it works.',
        'Door-to-door car shipping, no terminals', 'Door-to-door auto transport', hero_html, body, [
        ('What does door-to-door car shipping mean?', '<p>The carrier picks up and delivers at your addresses, or at the closest safe and legal spot a large truck can reach.</p>'),
        ('Does door-to-door shipping cost more?', '<p>No — it is included in every Patmos quote. Very remote addresses may add a small detour cost, which we show up front.</p>'),
        ('What if the truck cannot reach my street?', '<p>The driver will call and arrange a nearby meeting point, such as a large parking lot a few minutes away.</p>'),
        ], 'Door-to-door shipping', lcp='how-to-ship-a-car-to-another-state', og='how-to-ship-a-car-to-another-state')

    # ---------------- CROSS COUNTRY ----------------
    _old_hero = f'''<section class="hero h-route on-dark"><div class="wrap">{crumbs_html([("", "Home"), (None, "Cross-country car shipping")])}
<div class="grid"><div><span class="kicker">State to state · coast to coast</span>
<h1 style="margin-top:16px">Cross-country car shipping: <span class="hl">ship your car to another state</span></h1>
<p class="lead">Moving across the country? Skip the 40-hour drive, the motels and the 2,500 miles of wear. We ship your car state to state, door to door, while you fly.</p>
<div class="routebar"><div class="pt">East<small>Florida &amp; East Coast</small></div><div class="line"></div><div class="pt" style="text-align:right">West<small>California &amp; West Coast</small></div></div>
<div class="statrow"><div><b>~2,700 mi</b><span>Miami → LA</span></div><div><b>6–9 days</b><span>typical transit</span></div><div><b>{money(price(2730))}</b><span>from, midsize open</span></div></div>
<div class="hero-actions"><a class="btn btn-o btn-lg" href="@/car-shipping-quote/">Get my cross-country quote</a></div></div>
<div class="pic">{img("florida-to-california-interstate", "Interstate highway crossing the Arizona desert toward distant mountains", eager=True, sizes="(max-width:900px) 100vw, 600px")}</div></div></div></section>'''
    rows = [[f'<a href="@/{s}/">{a} → {b}</a>', f'~{m:,} mi', d, f'<b>{money(price(m))}</b>', f'<b>{money(price(m, mode="enclosed"))}</b>'] for s, a, b, m, d in (
        ('miami-to-los-angeles-car-shipping', 'Miami', 'Los Angeles', 2730, '6–9 days'), ('orlando-to-san-diego-car-shipping', 'Orlando', 'San Diego', 2350, '6–8 days'),
        ('tampa-to-los-angeles-car-shipping', 'Tampa', 'Los Angeles', 2520, '6–8 days'), ('jacksonville-to-sacramento-car-shipping', 'Jacksonville', 'Sacramento', 2780, '7–9 days'))]
    body = f'''<section class="sec"><div class="wrap layout"><div class="prose">
<h2>How to ship a car across the country</h2>
<p>Cross-country car shipping works the same way as any interstate shipment, just over a longer distance. You request a quote, choose a pickup window, and a licensed carrier picks the car up at your door. Your car then joins a multi-car truck heading along a major interstate corridor — on our main lane that is usually I-10 across the southern U.S. — and is delivered to your new address about a week later.</p>
<p>For a full walk-through, read <a href="@/guides/how-to-ship-a-car-to-another-state/">how to ship a car to another state</a>.</p>
<h2>Is it cheaper to ship or drive a car across the country?</h2>
<p>Driving coast to coast typically takes 4–5 days of 8–10 hour driving. Add fuel for 2,500–2,800 miles, four or more nights of hotels, meals, possible time off work and the depreciation of adding a quarter of a year's mileage in one week. For many people the total is close to — or more than — the cost of shipping, and shipping costs you none of the time or risk.</p>
<h2>How long does cross-country car shipping take?</h2>
<p>Most coast-to-coast shipments take 6–9 days on the road after pickup, plus a pickup window of about one to five business days. Federal hours-of-service rules limit how far a truck driver may drive each day, and carriers stop to load and unload other vehicles along the route. See <a href="@/guides/how-long-does-car-shipping-take/">transit times by distance</a>.</p>
<h2>Cross-country route examples</h2>
{table(["Route", "Distance", "Transit", "Open from", "Enclosed from"], rows, "Estimated starting prices for a midsize, running car. Your quote confirms the exact price.")}
<h2>What affects the price of long-distance auto transport</h2>
<ul><li><strong>Distance and route</strong> — long routes cost more in total but less per mile; busy interstate corridors are cheaper than remote ones.</li>
<li><strong>Vehicle size and weight</strong> — SUVs and pickups take more space and weight capacity.</li>
<li><strong>Open or enclosed</strong> — <a href="@/enclosed-auto-transport/">enclosed</a> typically adds 40–60%.</li>
<li><strong>Season</strong> — snowbird and summer peaks raise prices; see <a href="@/guides/snowbird-car-shipping-florida/">seasonal timing</a>.</li>
<li><strong>Running condition</strong> — non-running vehicles need winch loading.</li></ul>
<h2>Moving to a new state? Don't forget the DMV</h2>
<p>Once your car arrives, most states expect new residents to register their vehicle within a set period — often 30 to 90 days. California requires a smog check for most out-of-state vehicles; Florida requires a VIN verification for cars titled in another state. Check your new state's DMV site for exact rules.</p>
</div><aside class="aside">{aside_cta("Ship your car across the country")}</aside></div></section>
<section class="sec sec-s"><div class="wrap"><div class="sec-head"><h2>Main cross-country lanes</h2></div>{linkgrid(ROUTE_LINKS + [("routes/", "All routes", "Every lane we publish"), ("car-shipping-cost/", "Car shipping cost", "Price guide")])}</div></section>'''
    hero_html = hero([("", "Home"), (None, "Cross-country car shipping")], "Coast to coast", "State to state", 'Cross-country car shipping: <span class="hl">ship your car to another state</span>', "Moving across the country? Skip the 40-hour drive, the motels and the 2,500 miles of wear. We ship your car state to state, door to door, while you fly.", "florida-to-california-interstate", "Interstate highway crossing the Arizona desert")
    service_page('cross-country-car-shipping', 'Cross-Country Car Shipping: Ship a Car to Another State',
        'Ship your car across the country or to another state, door to door. See coast-to-coast prices, transit times and how long-distance auto transport works.',
        'Cross-country car shipping', 'Cross-country car shipping', hero_html, body, [
        ('How much does it cost to ship a car across the country?', f'<p>A midsize car on an open carrier typically costs around {money(price(2350))}–{money(price(2780))} coast to coast, depending on the cities and season. Enclosed transport costs more.</p>'),
        ('How do I ship my car to another state?', '<p>Get a quote, book a pickup window, prepare the car, sign the inspection at pickup and inspect the car at delivery. Our <a href="@/guides/how-to-ship-a-car-to-another-state/">step-by-step guide</a> covers each step.</p>'),
        ('Can I ship my car and fly?', '<p>Yes — that is how most cross-country customers do it. Schedule pickup a few days before your flight.</p>'),
        ('Do you ship to all 50 states?', '<p>We arrange shipping across the continental U.S., with a dedicated Florida ⇄ California lane. Call us for Alaska and Hawaii.</p>'),
        ], 'Cross-country car shipping', lcp='florida-to-california-interstate')
