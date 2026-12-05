from core import *
from content.data import *
from content.routes import month_chart

P = {
('miami', 'los-angeles'): dict(
  kicker='Coast to coast · I-10 end to end', hero='route',
  h1html='Miami to Los Angeles car shipping',
  lead='About 2,730 miles from Biscayne Bay to the Pacific — one of the longest and most popular single-truck car shipping routes in the U.S. We pick up anywhere in Miami-Dade and deliver anywhere in LA County.',
  title='Miami to Los Angeles Car Shipping: Cost & Transit Time',
  desc='Ship a car from Miami to Los Angeles: about 2,730 miles and 6–9 days. See prices by vehicle, the best months to ship and how pickup works in Miami.',
  route='''<p>Trucks leaving Miami usually take Florida’s Turnpike or I-75 north to reach I-10, then follow it almost the entire way west: through the Florida Panhandle, along the Gulf Coast past Mobile and Baton Rouge, across Texas through Houston, San Antonio and El Paso, then through Tucson and Phoenix into Southern California. The final stretch into Los Angeles comes through the Inland Empire, and the driver sequences LA-area deliveries to avoid the worst of rush-hour traffic.</p>''',
  pickup='''<p><strong>Picking up in Miami:</strong> many Brickell and Miami Beach buildings cannot receive an 80-foot truck, so the driver typically meets you at a loading zone or a nearby surface lot. In Kendall, Doral and Coral Gables, curbside pickup is more often possible. Remove your SunPass before handing over the keys. See <a href="@/miami-car-shipping/">Miami car shipping</a> for more local tips.</p>''',
  delivery='''<p><strong>Delivering in Los Angeles:</strong> hillside streets and permit-parking blocks are common, so the driver may call to arrange a nearby open lot — easy in most of the Valley, the South Bay and Orange County. More on <a href="@/los-angeles-car-shipping/">Los Angeles car shipping</a>.</p>''',
  extra='''<h2>Who ships from Miami to Los Angeles?</h2><p>This lane carries a lot of career moves — entertainment, tech, healthcare and hospitality — as well as students heading to Southern California universities and buyers of luxury and exotic cars sold by Miami dealers. Exotic cars on this route frequently go <a href="@/enclosed-auto-transport/">enclosed</a>, especially in summer when the desert leg of I-10 is extremely hot.</p>''',
  faq=[('How long does it take to ship a car from Miami to Los Angeles?', '<p>About 6–9 days on the road after pickup, plus a pickup window of 1–5 business days.</p>'),
       ('What is the cheapest month to ship a car from Miami to LA?', '<p>Usually late summer and fall (August–November). Spring is peak season for trucks leaving Florida.</p>'),
       ('Is it worth shipping instead of driving from Miami to LA?', '<p>Driving takes 4–5 long days plus fuel, hotels and meals. For most people, shipping costs about the same and saves a week and 2,700 miles of wear.</p>')]),
('los-angeles', 'miami'): dict(
  kicker='West coast → South Florida', hero='photo',
  h1html='Los Angeles to Miami car shipping, <span class="hl">Pacific to Atlantic</span>',
  lead='Moving from LA to Miami — or sending a car ahead for the winter? We pick up anywhere in Los Angeles and Orange County and deliver to your Miami address, typically 6–9 days later.',
  title='Los Angeles to Miami Car Shipping | Price & Timeline',
  desc='Shipping a car from Los Angeles to Miami? Get estimated prices, the snowbird-season effect on cost, transit time and tips for LA pickup and Miami delivery.',
  route='''<p>From Los Angeles, carriers head east on I-10 through Palm Springs and the desert to Phoenix and Tucson, then across New Mexico and Texas via El Paso, San Antonio and Houston. After Louisiana and the Gulf Coast, the truck enters Florida’s Panhandle and turns south on I-75 or Florida’s Turnpike for the final 400 or so miles to Miami.</p>''',
  pickup='''<p><strong>Picking up in Los Angeles:</strong> pick a pickup spot a large truck can reach — a wide street or an open lot near a freeway. Avoid rush hour where possible, and take your FasTrak out of the car. More in <a href="@/los-angeles-car-shipping/">Los Angeles car shipping</a>.</p>''',
  delivery='''<p><strong>Delivering in Miami:</strong> condo towers and gated communities often have a preferred truck spot; ask your building ahead of time. In hurricane season (June–November), a storm can delay delivery by a day or two. See <a href="@/miami-car-shipping/">Miami car shipping</a>.</p>''',
  extra='''<h2>Shipping into Miami during snowbird season</h2><p>From October to December, South Florida fills with seasonal residents and trucks into Miami book up fast. Prices on this lane can be roughly 20–30% higher than in spring, and pickup windows stretch. If your dates are flexible, February through May is usually the best value. Read our <a href="@/guides/snowbird-car-shipping-florida/">snowbird shipping guide</a>.</p>''',
  faq=[('How much does it cost to ship a car from Los Angeles to Miami?', f'<p>About {money(price(2730))} for a midsize car on an open carrier and {money(price(2730, mode="enclosed"))} enclosed (estimates). Fall prices are higher.</p>'),
       ('How long does car shipping from LA to Miami take?', '<p>Typically 6–9 days after pickup.</p>'),
       ('Can I ship my car to a Miami condo building?', '<p>Yes. The driver meets you at the building’s loading zone or a nearby lot if the truck cannot enter.</p>')]),
('orlando', 'san-diego'): dict(
  kicker='Central Florida → San Diego Bay', hero='split',
  h1html='Orlando to San Diego car shipping',
  lead='At about 2,350 miles, Orlando to San Diego is the shortest pairing on our Florida–California lane. Quick pickups off I-4, a direct run on I-10 and I-8, and delivery anywhere in San Diego County.',
  title='Orlando to San Diego Car Shipping | Patmos',
  desc='Ship a car from Orlando to San Diego: about 2,350 miles and 6–8 days. Prices by vehicle, military PCS tips and how pickup works in Central Florida.',
  route='''<p>From Orlando, carriers head northwest on the Turnpike or I-75 to join I-10 near Lake City, then run west across the South. In Arizona, San Diego-bound trucks leave I-10 at Casa Grande and take I-8 west through Gila Bend, Yuma and the mountains east of San Diego. Skipping the Los Angeles basin is one reason this route is a bit shorter and often faster than Orlando to LA.</p>''',
  pickup='''<p><strong>Picking up in Orlando:</strong> Central Florida’s highways make pickup fast. If you live near the theme-park corridor, a spot just off I-4 or SR 417 saves time. Retirement communities like The Villages may ask trucks to stop at a designated lot. More on <a href="@/orlando-car-shipping/">Orlando car shipping</a>.</p>''',
  delivery='''<p><strong>Delivering in San Diego:</strong> beach neighborhoods such as Pacific Beach and Ocean Beach have narrow streets, so a nearby lot is often easier; inland suburbs are usually straightforward. See <a href="@/san-diego-car-shipping/">San Diego car shipping</a>.</p>''',
  extra='''<h2>Military moves from Orlando to San Diego</h2><p>San Diego is home to Naval Base San Diego, NAS North Island, MCAS Miramar and nearby Camp Pendleton, so this lane carries many PCS moves — including from Central Florida training commands. Tell us your report date when booking; for short-notice orders, <a href="@/expedited-car-shipping/">expedited shipping</a> prioritizes pickup.</p>''',
  faq=[('How much does it cost to ship a car from Orlando to San Diego?', f'<p>About {money(price(2350))} for a midsize car on an open carrier (estimate).</p>'),
       ('How long does it take to ship a car from Orlando to San Diego?', '<p>Usually 6–8 days after pickup.</p>'),
       ('Do you handle PCS moves to San Diego?', '<p>Yes. We schedule around your report date and can expedite pickup.</p>')]),
('san-diego', 'orlando'): dict(
  kicker='San Diego → Central Florida', hero='light',
  h1html='San Diego to Orlando car shipping, <span class="hlb">the short way east</span>',
  lead='Leaving San Diego for Central Florida? This 2,350-mile lane skips Los Angeles entirely — I-8 to I-10, straight across the South to Orlando.',
  title='San Diego to Orlando Car Shipping | Patmos',
  desc='San Diego to Orlando car shipping: about 2,350 miles and 6–8 days. Estimated prices, best months to ship into Florida and pickup tips for San Diego.',
  route='''<p>Eastbound trucks leave San Diego on I-8, climbing through the Laguna Mountains and crossing the desert past El Centro and Yuma before joining I-10 at Casa Grande, Arizona. From there it is I-10 across New Mexico, Texas and the Gulf Coast into Florida, then southeast on I-75 and the Turnpike to Orlando.</p>''',
  pickup='''<p><strong>Picking up in San Diego:</strong> military housing, beach streets and Coronado can be tricky for large trucks; the driver will suggest a nearby open lot when needed. See <a href="@/san-diego-car-shipping/">San Diego car shipping</a>.</p>''',
  delivery='''<p><strong>Delivering in Orlando:</strong> most Central Florida suburbs are easy for carriers. Gated and 55+ communities may require meeting at the entrance or clubhouse lot. More on <a href="@/orlando-car-shipping/">Orlando car shipping</a>.</p>''',
  extra='''<h2>Timing your move into Florida</h2><p>Prices for trucks into Central Florida climb from October through December as seasonal residents arrive. If you can ship between February and May, you will usually pay less and get a shorter pickup window. Planning a family move? Our <a href="@/guides/how-to-ship-a-car-to-another-state/">step-by-step guide</a> covers registration in your new state too.</p>''',
  faq=[('How much does it cost to ship a car from San Diego to Orlando?', f'<p>About {money(price(2350))} for a midsize car on an open carrier (estimate); more in fall.</p>'),
       ('How long does car shipping from San Diego to Orlando take?', '<p>About 6–8 days after pickup.</p>'),
       ('Can you deliver to The Villages or other 55+ communities?', '<p>Yes. If large trucks are restricted, the driver meets you at a nearby lot or the community entrance.</p>')]),
('tampa', 'los-angeles'): dict(
  kicker='Gulf Coast → Pacific Coast', hero='state',
  h1html='Tampa to Los Angeles car shipping',
  lead='From Tampa Bay to the City of Angels, about 2,520 miles door to door. Tampa sits on I-75, minutes from the cross-country I-10 corridor, so westbound pickups move fast.',
  title='Tampa to Los Angeles Car Shipping | Patmos',
  desc='Ship a car from Tampa to Los Angeles: about 2,520 miles, 6–9 days. Estimated prices by vehicle, seasonal timing and pickup tips for Tampa Bay.',
  route='''<p>Carriers leaving Tampa Bay head north on I-75 to I-10, then west across the Panhandle, the Gulf Coast and Texas. After El Paso, Tucson and Phoenix, the truck crosses into California at Blythe and continues through Palm Springs and the Inland Empire into Los Angeles.</p>''',
  pickup='''<p><strong>Picking up in Tampa Bay:</strong> St. Petersburg and Clearwater pickups are routine, but the driver may group Pinellas stops to avoid crossing the bay twice. Sarasota and Bradenton retirement communities often have a designated truck spot. More on <a href="@/tampa-car-shipping/">Tampa car shipping</a>.</p>''',
  delivery='''<p><strong>Delivering in Los Angeles:</strong> plan for a nearby open lot if you live on a hillside or permit-parking street. Deliveries in the Valley, South Bay and Orange County are usually easy. See <a href="@/los-angeles-car-shipping/">Los Angeles car shipping</a>.</p>''',
  extra='''<h2>Snowbirds and seasonal residents on the Gulf Coast</h2><p>Tampa Bay and the Sarasota area are major snowbird destinations. In spring, when seasonal residents head home, trucks leaving the Gulf Coast fill quickly and prices rise. Booking two to three weeks ahead from March to May — or shipping in late summer — keeps costs down.</p>''',
  faq=[('How much does it cost to ship a car from Tampa to Los Angeles?', f'<p>About {money(price(2520))} for a midsize car on an open carrier (estimate).</p>'),
       ('How long does shipping from Tampa to LA take?', '<p>About 6–9 days after pickup.</p>'),
       ('Do you pick up in St. Pete, Clearwater and Sarasota?', '<p>Yes — all of Tampa Bay and the Sarasota–Bradenton area.</p>')]),
('los-angeles', 'tampa'): dict(
  kicker='Southern California → Tampa Bay', hero='light-rev',
  h1html='Los Angeles to Tampa car shipping for <span class="hl">your Gulf Coast move</span>',
  lead='Trading LA traffic for Tampa Bay sunsets? We pick up your car in Los Angeles or Orange County and deliver it anywhere from St. Petersburg to Sarasota, about a week later.',
  title='Los Angeles to Tampa Car Shipping | Price & Timeline',
  desc='Los Angeles to Tampa car shipping: about 2,520 miles and 6–9 days. Estimated prices, fall peak-season tips and delivery advice for Tampa Bay.',
  route='''<p>The route runs east on I-10 from Los Angeles through the desert Southwest and Texas, along the Gulf Coast into Florida, then south on I-75 to Tampa Bay. For deliveries in Pinellas County, the driver crosses one of the bay bridges at the end of the trip.</p>''',
  pickup='''<p><strong>Picking up in Los Angeles:</strong> choose a spot a big truck can reach, ideally near a freeway, and remove your FasTrak. EV owners should ship at 30–50% charge. See <a href="@/los-angeles-car-shipping/">Los Angeles car shipping</a>.</p>''',
  delivery='''<p><strong>Delivering in Tampa Bay:</strong> condo buildings on the beaches and 55+ communities often have truck rules, so check with your HOA. Tropical storms between June and November can delay delivery briefly. More on <a href="@/tampa-car-shipping/">Tampa car shipping</a>.</p>''',
  extra='''<h2>Why this lane is busy</h2><p>Tampa Bay has been one of Florida’s fastest-growing metros, and Californians are a meaningful share of its new residents — remote workers, families and retirees looking for lower costs and no state income tax. Combined with fall snowbird traffic, that keeps eastbound trucks into Tampa busy from September to December.</p>''',
  faq=[('How much does it cost to ship a car from Los Angeles to Tampa?', f'<p>About {money(price(2520))} for a midsize car on an open carrier (estimate). Prices into Florida rise October–December.</p>'),
       ('How long does it take to ship a car from LA to Tampa?', '<p>About 6–9 days after pickup.</p>'),
       ('Do you deliver to St. Petersburg and Clearwater?', '<p>Yes, all of Pinellas County and the rest of Tampa Bay.</p>')]),
('jacksonville', 'sacramento'): dict(
  kicker='First Coast → California’s capital', hero='route2',
  h1html='Jacksonville to Sacramento car shipping',
  lead='From mile zero of I-10 to the capital of California — roughly 2,780 miles. We pick up anywhere in Northeast Florida and deliver across the Sacramento region.',
  title='Jacksonville to Sacramento Car Shipping | Patmos',
  desc='Ship a car from Jacksonville to Sacramento: about 2,780 miles, 7–9 days. Prices by vehicle, the route via I-10 and I-5, and tips for military moves.',
  route='''<p>This route starts at the very beginning of Interstate 10 in Jacksonville. Carriers follow I-10 west across the South to Southern California, then turn north on I-5 through the Central Valley — past Bakersfield and Fresno — to Sacramento. Some summer loads instead cross the country on I-40 and come in from the east, but I-10 to I-5 is the most dependable year-round path because it avoids snow on the Sierra Nevada passes.</p>''',
  pickup='''<p><strong>Picking up in Jacksonville:</strong> the city is huge, so a flexible window helps the driver route between the Beaches, Orange Park and the Southside. Navy families at NAS Jacksonville and Mayport should share report dates. See <a href="@/jacksonville-car-shipping/">Jacksonville car shipping</a>.</p>''',
  delivery='''<p><strong>Delivering in Sacramento:</strong> suburbs like Roseville, Folsom and Elk Grove are easy for carriers, so door-step delivery is often possible. In summer, expect triple-digit heat on the last leg. More on <a href="@/sacramento-car-shipping/">Sacramento car shipping</a>.</p>''',
  extra='''<h2>Military and government moves</h2><p>Jacksonville’s Navy bases and Sacramento’s proximity to Travis and Beale Air Force Bases — plus California state agencies — make this lane popular for service members and government employees. If your orders come with a short window, <a href="@/expedited-car-shipping/">expedited shipping</a> can lock in an early pickup.</p>''',
  faq=[('How much does it cost to ship a car from Jacksonville to Sacramento?', f'<p>About {money(price(2780))} for a midsize car on an open carrier (estimate).</p>'),
       ('How long does car shipping from Jacksonville to Sacramento take?', '<p>About 7–9 days after pickup.</p>'),
       ('Which route do carriers take from Jacksonville to Sacramento?', '<p>Usually I-10 west to Southern California, then I-5 north through the Central Valley.</p>')]),
('sacramento', 'jacksonville'): dict(
  kicker='Sacramento → Northeast Florida', hero='photo2',
  h1html='Sacramento to Jacksonville car shipping, <span class="hl">door to door</span>',
  lead='About 2,780 miles from the Sacramento Valley to the St. Johns River. We pick up across the capital region and deliver anywhere in Jacksonville, the Beaches or St. Augustine.',
  title='Sacramento to Jacksonville Car Shipping | Patmos',
  desc='Sacramento to Jacksonville car shipping: about 2,780 miles and 7–9 days. Estimated prices, winter routing, fall peak pricing and delivery tips for Jax.',
  route='''<p>Most carriers leave Sacramento southbound on I-5 through the Central Valley, join I-10 in Southern California and follow it all the way east — the full length of the interstate — ending in Jacksonville. In winter, this southern routing avoids snow on I-80 over Donner Pass and the Rockies.</p>''',
  pickup='''<p><strong>Picking up in Sacramento:</strong> wide suburban streets make door-step pickup common. In summer heat, check coolant and tire pressure first. See <a href="@/sacramento-car-shipping/">Sacramento car shipping</a>.</p>''',
  delivery='''<p><strong>Delivering in Jacksonville:</strong> tree-lined historic districts like Riverside and San Marco, and narrow streets in St. Augustine, can mean a nearby meeting point. Military housing may have gate procedures; share them with your coordinator. More on <a href="@/jacksonville-car-shipping/">Jacksonville car shipping</a>.</p>''',
  extra='''<h2>Moving to Jacksonville</h2><p>Jacksonville attracts newcomers with a large job market, Navy bases, beaches and comparatively affordable housing. Once your car arrives, Florida expects you to register it promptly — typically within 10 days of establishing residency — and out-of-state vehicles need a VIN verification. Our <a href="@/california-to-florida-car-shipping/">California to Florida guide</a> covers the details.</p>''',
  faq=[('How much does it cost to ship a car from Sacramento to Jacksonville?', f'<p>About {money(price(2780))} for a midsize car on an open carrier (estimate); prices into Florida rise in fall.</p>'),
       ('How long does shipping from Sacramento to Jacksonville take?', '<p>About 7–9 days after pickup.</p>'),
       ('Will winter weather delay my car from Sacramento?', '<p>Carriers usually route south on I-5 to I-10 in winter to avoid mountain snow, which keeps delays to a minimum.</p>')]),
}

def hero(a, b, X, m):
    A, B = CITIES[a], CITIES[b]
    st_route = 'florida-to-california-car-shipping/' if A['st'] == 'FL' else 'california-to-florida-car-shipping/'
    st_name = 'Florida to California' if A['st'] == 'FL' else 'California to Florida'
    bc = crumbs_html([('', 'Home'), (st_route, st_name), (None, f'{A["name"]} to {B["name"]}')])
    k = f'<span class="kicker">{X["kicker"]}</span>'
    h1 = f'<h1 style="margin-top:16px">{X["h1html"]}</h1>'
    lead = f'<p class="lead">{X["lead"]}</p>'
    o, e = price(m), price(m, mode='enclosed')
    stats = f'<div class="statrow"><div><b>~{m:,} mi</b><span>distance</span></div><div><b>{days(m)}</b><span>transit</span></div><div><b>{money(o)}</b><span>from, open</span></div></div>'
    rb = f'<div class="routebar"><div class="pt">{A["name"]}<small>{A["state"]}</small></div><div class="line"></div><div class="pt" style="text-align:right">{B["name"]}<small>{B["state"]}</small></div></div>'
    calls = f'<div class="hero-actions"><a class="btn btn-o btn-lg" href="#quote">Get my exact price</a><a class="btn btn-g btn-lg" href="tel:{TEL}">{PHONE}</a></div>'
    form = qform(f'{A["name"]} → {B["name"]} quote', 'All-in price · $0 to book', frm=f'{A["name"]}, {A["st"]}', to=f'{B["name"]}, {B["st"]}')
    pic = lambda name, alt: img(name, alt, eager=True, sizes='(max-width:900px) 100vw, 600px')
    h = X['hero']
    if h == 'route':
        return f'<section class="hero h-route on-dark"><div class="wrap">{bc}<div class="grid"><div>{k}{h1}{lead}{rb}{stats}{calls}</div><div class="pic">{pic(B["img"], B["alt"])}</div></div></div></section>'
    if h == 'route2':
        return f'<section class="hero h-route on-dark" style="background:linear-gradient(135deg,#0A2342,#123E6E)"><div class="wrap">{bc}<div class="grid"><div class="pic">{pic(B["img"], B["alt"])}</div><div>{k}{h1}{lead}{rb}{stats}{calls}</div></div></div></section>'
    if h in ('photo', 'photo2'):
        card = f'<div class="card" style="background:rgba(10,35,66,.85);border-color:rgba(255,255,255,.2);color:#fff"><p style="margin:0 0 6px;font-weight:800">{A["name"]} → {B["name"]}</p><div style="font-size:40px;font-weight:800;line-height:1">{money(o)}</div><p class="fine" style="color:#B7CBE2;margin:8px 0 14px">Estimated open-carrier price, midsize car · enclosed from {money(e)}</p><div class="statrow" style="grid-template-columns:1fr 1fr"><div><b>~{m:,} mi</b><span>distance</span></div><div><b>{days(m)}</b><span>transit</span></div></div><a class="btn btn-o" style="width:100%;margin-top:14px" href="#quote">Get my exact price</a></div>'
        return f'<section class="hero h-photo on-dark">{img(B["img"], B["alt"], cls="bg", eager=True, sizes="100vw")}<div class="wrap">{bc}<div class="grid"><div>{k}{h1}{lead}</div>{card}</div></div></section>'
    if h == 'split':
        return f'<section class="hero h-split on-dark"><div class="wrap">{bc}<div class="grid"><div>{k}{h1}{lead}{stats}<div style="margin-top:24px;border-radius:20px;overflow:hidden;max-width:600px">{pic(B["img"], B["alt"])}</div></div><div id="quote">{form}</div></div></div></section>'
    if h in ('light', 'light-rev'):
        rev = ' style="direction:rtl"' if h == 'light-rev' else ''
        return f'<section class="hero h-light hero-light"><div class="wrap">{bc}<div class="grid"{rev}><div style="direction:ltr">{k}{h1}{lead}<ul class="hero-pills"><li>~{m:,} miles</li><li>{days(m)} transit</li><li>Open from {money(o)}</li></ul>{calls}</div><div class="ph" style="direction:ltr">{pic(B["img"], B["alt"])}</div></div></div></section>'
    # state
    return f'<section class="hero h-state on-dark"><div class="wrap">{bc}<div class="grid"><div>{k}{h1}{lead}{rb}{calls}</div><div class="pic" style="border-radius:24px;overflow:hidden">{pic("how-long-does-car-shipping-take", "Loaded car carrier on a desert interstate at sunset")}</div></div></div></section>'

def build():
    for (a, b), X in P.items():
        A, B = CITIES[a], CITIES[b]
        m = miles(a, b)
        veh = [['Small car', 'small'], ['Midsize car', 'mid'], ['SUV / crossover', 'suv'], ['Large SUV', 'lsuv'], ['Pickup truck', 'pickup'], ['Minivan', 'van'], ['Motorcycle', 'moto']]
        rows = [[n, f'<b>{money(price(m, v))}</b>', f'<b>{money(price(m, v, "enclosed"))}</b>' if v != 'moto' else '—'] for n, v in veh]
        mult = OUT_FL if A['st'] == 'FL' else INTO_FL
        rev = (b, a)
        st_route = 'florida-to-california-car-shipping' if A['st'] == 'FL' else 'california-to-florida-car-shipping'
        st_name = 'Florida to California' if A['st'] == 'FL' else 'California to Florida'
        others = [(pair_slug(x, y) + '/', f'{CITIES[x]["name"]} to {CITIES[y]["name"]}', f'~{miles(x, y):,} mi') for x, y in PAIRS if (x, y) not in ((a, b), rev) and CITIES[x]['st'] == A['st']]
        has_form_in_hero = X['hero'] == 'split'
        side_form = '' if has_form_in_hero else f'<div id="quote">{qform(f"{A["name"]} → {B["name"]} quote", "All-in price · $0 to book", frm=f"{A["name"]}, {A["st"]}", to=f"{B["name"]}, {B["st"]}", heading_tag="p")}</div>'
        body = f'''<section class="sec"><div class="wrap layout"><div class="prose">
<h2>{A["name"]} to {B["name"]} auto transport, step by step</h2>
<p>Shipping a car from {A["name"]} to {B["name"]} follows three simple steps: get your all-in price, hand your car to a vetted carrier after a joint inspection, and meet the truck at your {B["name"]} address roughly {days(m).replace(" days", "")} days later. You pay $0 to book, and your coordinator keeps you updated the whole way.</p>
<h2>How much does it cost to ship a car from {A["name"]} to {B["name"]}?</h2>
<p>For a midsize car on an open carrier, the estimated starting price is about <strong>{money(price(m))}</strong>; enclosed transport starts around <strong>{money(price(m, mode="enclosed"))}</strong>. Larger vehicles cost more because they take more space and weight on the trailer.</p>
{table(["Vehicle", "Open carrier", "Enclosed carrier"], rows, f"Estimated starting prices for running vehicles, ~{m:,} miles. Season, exact ZIP codes and pickup flexibility change the final price; your quote confirms it.")}
{month_chart(price(m), mult, f"Best months to ship from {A['name']} to {B['name']}")}
<h2>The route from {A["name"]} to {B["name"]}</h2>{X["route"]}
<h2>Estimated shipping time</h2>
<p>Plan on <strong>{days(m)}</strong> in transit after pickup, plus a pickup window of about 1–5 business days from your first available date. Truck drivers are limited by federal hours-of-service rules to 11 hours of driving per shift, and they load and unload other cars along the way, so a realistic pace is roughly 400–500 miles per day. Read more about <a href="@/guides/how-long-does-car-shipping-take/">car shipping transit times</a>.</p>
<h2>Pickup and delivery tips</h2>{X["pickup"]}{X["delivery"]}
{X["extra"]}
<h2>Before your pickup</h2>
<p>Wash the car, take dated photos, leave about a quarter tank, remove toll transponders and personal items, and have one set of keys ready. Our <a href="@/guides/how-to-prepare-your-car-for-shipping/">preparation checklist</a> has the full list, and <a href="@/guides/car-shipping-insurance/">car shipping insurance explained</a> covers what the bill of lading means for you.</p>
</div><aside class="aside">{side_form}
<div class="box"><h3>Return trip</h3><ul><li><a href="@/{pair_slug(*rev)}/">{B["name"]} to {A["name"]}</a></li></ul></div>
<div class="box"><h3>More {st_name} routes</h3><ul>{"".join(f'<li><a href="@/{s}">{t}</a></li>' for s, t, d in others)}<li><a href="@/{st_route}/">All {st_name}</a></li></ul></div></aside></div></section>
<section class="sec sec-s"><div class="wrap"><div class="sec-head"><h2>Related pages</h2></div>{linkgrid([(a + "-car-shipping/", A["name"] + " car shipping", "Local pickup tips"), (b + "-car-shipping/", B["name"] + " car shipping", "Local delivery tips"), (st_route + "/", st_name, "State-to-state guide"), (pair_slug(*rev) + "/", f'{B["name"]} to {A["name"]}', "Reverse route"), ("open-auto-transport/", "Open auto transport", "Best value"), ("enclosed-auto-transport/", "Enclosed auto transport", "Maximum protection")])}</div></section>'''
        page(slug=pair_slug(a, b), title=X['title'], desc=X['desc'], h1=f'{A["name"]} to {B["name"]} car shipping', body=hero(a, b, X, m) + body, faq=X['faq'],
             service=f'{A["name"]} to {B["name"]} car shipping', area=[{'@type': 'City', 'name': f'{A["name"]}, {A["st"]}'}, {'@type': 'City', 'name': f'{B["name"]}, {B["st"]}'}],
             crumbs=[('', 'Home'), (st_route + '/', st_name), (None, f'{A["name"]} to {B["name"]}')], lcp=(B['img'] if X['hero'] != 'state' else 'how-long-does-car-shipping-take'), og=B['img'], priority='0.8')
