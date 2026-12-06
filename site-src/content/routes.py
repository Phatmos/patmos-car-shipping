from core import *
from blocks import *
from content.data import *

def city_table(origins, dests):
    rows = []
    for a in origins:
        for b in dests:
            m = miles(a, b)
            A, B = CITIES[a], CITIES[b]
            name = f'{A["name"]} → {B["name"]}'
            if has_pair(a, b):
                name = f'<a href="@/{pair_slug(a, b)}/">{name}</a>'
            rows.append([name, f'~{m:,} mi', days(m), f'<b>{money(price(m))}</b>', f'<b>{money(price(m, mode="enclosed"))}</b>'])
    return table(['Route', 'Distance', 'Transit', 'Open from', 'Enclosed from'], rows,
                 'Estimated starting prices for a running midsize car, based on our online pricing model. Season and exact ZIP codes change the final price.')


def route_tickets():
    fl = [city_ticket(a, b, dark=i % 2 == 1) for i, (a, b) in enumerate([(a, b) for a in FL for b in CA][:9])]
    ca = [city_ticket(a, b, dark=i % 2 == 1) for i, (a, b) in enumerate([(a, b) for a in CA for b in FL][:9])]
    return fl, ca

def route_page(direction):
    fl_first = direction == 'FL'
    O, D = (FL, CA) if fl_first else (CA, FL)
    a0, b0 = ('miami', 'los-angeles') if fl_first else ('los-angeles', 'miami')
    A, B = CITIES[a0], CITIES[b0]
    m0 = miles(a0, b0)
    slug = 'florida-to-california-car-shipping' if fl_first else 'california-to-florida-car-shipping'
    other_slug = 'california-to-florida-car-shipping' if fl_first else 'florida-to-california-car-shipping'
    name = 'Florida to California' if fl_first else 'California to Florida'
    other_name = 'California to Florida' if fl_first else 'Florida to California'
    big = ticket(A['st'], B['st'], A['name'], B['name'], m0, days(m0), price(m0), f'@/{pair_slug(a0, b0)}/', cls='big hh-ticket')
    if fl_first:
        h = hero([('', 'Home'), ('routes/', 'Routes'), (None, name)], 'FL → CA', 'Our core lane · door to door',
                 'Florida to California <span class="hl">car shipping</span>',
                 'Ship your car 2,300–3,000 miles from the Sunshine State to the Golden State without putting a single mile on it. Door-to-door pickup anywhere in Florida, delivery anywhere in California.',
                 'florida-to-california-interstate', 'Interstate highway crossing the Arizona desert on the Florida to California route', extra=big)
    else:
        h = hero([('', 'Home'), ('routes/', 'Routes'), (None, name)], 'CA → FL', 'West coast → Sunshine State',
                 'California to Florida car shipping, <span class="hl">door to door</span>',
                 'Relocating to Florida, heading south for the winter or sending a car to family? We pick up anywhere from San Diego to Sacramento and deliver anywhere from Jacksonville to Miami — usually within 6–9 days.',
                 'california-to-florida-coastal-highway', 'Florida coastal highway lined with palm trees at golden hour', extra=big)
    fl_t, ca_t = route_tickets()
    groups = [('Florida → California', fl_t), ('California → Florida', ca_t)]
    if not fl_first: groups.reverse()
    tks = tickets_section(groups, title=f'Popular {name} routes', sub='Tap a route to see its price, transit time and local pickup tips.', kicker='Route tickets')
    routes = [(route_path(a, b), (a, b) == (a0, b0)) for a, b in PAIRS if CITIES[a]['st'] == direction]
    svg = us_map(routes, hi_states={'FL', 'CA'}, aria=f'{name} car shipping routes across the southern U.S.')
    side = f'''<div class="mstats"><div><b>~{m0:,} mi</b><span>{A["name"]} → {B["name"]}</span></div><div><b>{days(m0)}</b><span>typical transit</span></div><div><b>{money(price(m0))}</b><span>from, open</span></div></div>
{tracking_card(A["name"] + ", " + A["st"], B["name"] + ", " + B["st"], waypoints(route_path(a0, b0)), m0, days(m0))}'''
    from content.pairs import P as _PP
    _rt = _PP.get((a0, b0), {}).get('route', 'I-10')
    mp = map_section(f'The {name} route, mile by mile', 'Almost every carrier on this lane runs Interstate 10 — the southern coast-to-coast highway that stays open all winter.', svg, side, below=highway_plan(route_path(a0, b0), _rt, m0, A['name'] + ', ' + A['st'], B['name'] + ', ' + B['st']))
    prose = PROSE[direction]
    aside = aside_cta(f'{name} quote') + links_box(f'{name} lanes', [(pair_slug(a, b) + '/', f'{CITIES[a]["name"]} to {CITIES[b]["name"]}') for a, b in PAIRS if CITIES[a]['st'] == direction]) + links_box('Going the other way?', [(other_slug + '/', other_name + ' car shipping')])
    cities_items = [(c + '-car-shipping/', CITIES[c]['name'] + ' car shipping', ', '.join(CITIES[c]['areas'][1:4]), CITIES[c]['img'], CITIES[c]['alt'], ('Pickup · ' if CITIES[c]['st'] == direction else 'Delivery · ') + CITIES[c]['state']) for c in O + D]
    gsec = f'<section class="sec sec-s"><div class="wrap">{section_head("Car shipping guides", "Read before you book")}{guide_cards(["how-to-ship-a-car-to-another-state", "how-long-does-car-shipping-take", "snowbird-car-shipping-florida"])}</div></section>'
    body = (h + brands() + tks + mp + process(A['name'] + ', ' + A['st'], B['name'] + ', ' + B['st'], price(m0)) + trust() + prose_layout(prose, aside)
            + vehicles(m0, f'from {A["name"]} to {B["name"]}') + options(m0, A['name'] + ', ' + A['st'], B['name'] + ', ' + B['st']) + compare()
            + deals_strip() + photo_story() + city_cards(cities_items, f'Pickup and delivery cities', f'Local tips for every city on the {name} lane.') + gsec)
    return slug, name, body, sticky_ticket(ticket(A['st'], B['st'], A['name'], B['name'], m0, days(m0), price(m0), '#quote'))

PROSE = {}
def build():
    PROSE['FL'] = f'''<h2 id="how">How Florida to California auto transport works</h2>
<p>Florida to California is one of the longest single-carrier car shipping routes in the country — and one of the most popular. People ship cars west for new jobs in Los Angeles and the Bay Area, military transfers to San Diego, college in California, and online purchases from Florida dealers. Our dedicated FL → CA lane means we work with carriers who run this corridor week in, week out.</p>
<h3>1. Request a shipping quote</h3>
<p>Enter your Florida pickup ZIP, your California delivery ZIP, your vehicle and your first available date. You get an all-in estimate instantly, and you can book online or by phone with $0 down.</p>
<h3>2. Schedule vehicle pickup</h3>
<p>We assign your car to a vetted carrier heading west. The driver calls ahead, inspects the car with you, records its condition on the bill of lading and loads it. Pickup usually happens within one to five business days of your first available date.</p>
<h3>3. Receive your vehicle in California</h3>
<p>Most cars arrive 6–9 days after pickup. You get text updates on the way, and the driver calls before delivery. Inspect the car against the pickup notes, sign, and drive away.</p>

<h2 id="route">The route your car takes</h2>
<p>Almost every Florida to California carrier uses Interstate 10, the southernmost coast-to-coast interstate. Trucks from South Florida usually head north on Florida’s Turnpike or I-75 to join I-10 near Lake City, while Jacksonville sits right at I-10’s eastern start. From there the route runs west through Tallahassee, Mobile, Baton Rouge, Houston, San Antonio, El Paso, Tucson and Phoenix before reaching Los Angeles. Cars bound for San Diego usually split onto I-8 in Arizona; trucks for San Francisco and Sacramento continue north on I-5 through the Central Valley.</p>
<p>Because I-10 avoids the high mountain passes of I-70 and I-80, it is the most reliable winter route between the coasts — one reason this lane stays busy year-round.</p>

<h2 id="cost">How much does it cost to ship a car from Florida to California?</h2>
<p>For a midsize sedan on an open carrier, expect roughly {money(price(2350))}–{money(price(3080))} depending on the cities, with Orlando → San Diego at the lower end and Miami → San Francisco at the upper end. Enclosed transport typically runs about 40–60% more.</p>
{city_table(FL, CA)}
<h3>Vehicle size and condition</h3>
<p>Compact cars cost slightly less than the midsize baseline; SUVs, pickups and vans cost more because they take more space and weight on the trailer. Non-running cars need winch loading, which adds a fee. Lift kits, oversized tires and roof racks should always be mentioned when you book.</p>
<h3>Open vs. enclosed transport</h3>
<p><a href="@/open-auto-transport/">Open transport</a> is the standard for this route and the best value. <a href="@/enclosed-auto-transport/">Enclosed transport</a> is worth it for exotic, classic or freshly painted cars, especially in summer when the desert stretch of I-10 regularly tops 105°F.</p>
<h3>Seasonal shipping demand</h3>
<p>On this lane, the price is driven by trucks leaving Florida. In spring (March–May), when snowbirds head north and trucks out of Florida fill fast, prices rise. Late summer and fall are usually the cheapest months to ship a car out of Florida.</p>
{season_card(price(2730), OUT_FL, "When is it cheapest to ship from Florida to California?", MONTHS, "Florida → California")}

<h2 id="time">Estimated car shipping time</h2>
<p>Plan on 6–9 days in transit for most FL → CA routes, plus a pickup window of about 1–5 business days. A carrier covers roughly 400–500 miles a day under federal hours-of-service limits. Hurricane-season storms in Florida (June–November) can occasionally delay pickups by a day or two. Need it faster? <a href="@/expedited-car-shipping/">Expedited shipping</a> prioritizes your pickup.</p>

<h2 id="pickup">Popular pickup cities in Florida</h2>
<h3><a href="@/miami-car-shipping/">Miami car shipping</a></h3>
<p>Brickell and Miami Beach high-rises often mean meeting the carrier at a building loading zone or a nearby lot. We pick up across Miami-Dade and Broward. Popular lane: <a href="@/miami-to-los-angeles-car-shipping/">Miami to Los Angeles</a>.</p>
<h3><a href="@/orlando-car-shipping/">Orlando car shipping</a></h3>
<p>Central Florida’s I-4 corridor makes for quick pickups from Kissimmee to Sanford and The Villages. Popular lane: <a href="@/orlando-to-san-diego-car-shipping/">Orlando to San Diego</a>.</p>
<h3><a href="@/tampa-car-shipping/">Tampa car shipping</a></h3>
<p>Tampa Bay pickups cover St. Petersburg, Clearwater, Brandon and down to Sarasota. Popular lane: <a href="@/tampa-to-los-angeles-car-shipping/">Tampa to Los Angeles</a>.</p>
<h3><a href="@/jacksonville-car-shipping/">Jacksonville car shipping</a></h3>
<p>Right at the start of I-10, with frequent military moves from NAS Jacksonville and Naval Station Mayport. Popular lane: <a href="@/jacksonville-to-sacramento-car-shipping/">Jacksonville to Sacramento</a>.</p>

<h2 id="delivery">Popular delivery cities in California</h2>
<h3><a href="@/los-angeles-car-shipping/">Los Angeles auto transport</a></h3>
<p>From Santa Monica to Pasadena and Orange County. Permit-parking streets and hillside roads in LA often mean a nearby meeting point.</p>
<h3><a href="@/san-diego-car-shipping/">San Diego auto transport</a></h3>
<p>Home to major Navy and Marine Corps installations, so we handle many military PCS moves into San Diego County.</p>
<h3><a href="@/san-francisco-car-shipping/">San Francisco auto transport</a> and <a href="@/sacramento-car-shipping/">Sacramento</a></h3>
<p>Steep, narrow San Francisco streets are hard for large carriers, so Bay Area deliveries often use a flat, open lot nearby. Sacramento’s wide suburbs are easier to reach.</p>

<h2 id="arrive">After your car arrives in California</h2>
<p>New California residents are expected to register their vehicle with the California DMV within 20 days of establishing residency. Most out-of-state vehicles need a smog check and a DMV verification of the VIN before registration. Bring your Florida title (or lienholder information), proof of insurance and identification. Check the DMV website for current requirements before your appointment.</p>
'''
    PROSE['CA'] = f'''<h2 id="how">How California to Florida auto transport works</h2>
<p>California to Florida is the mirror image of our core lane, with its own rhythm. Florida has been one of the fastest-growing states for new residents, and California is one of its biggest sources of newcomers — retirees, remote workers and families looking for lower costs. On top of that, every fall brings a wave of seasonal residents shipping cars south for the winter.</p>
<h3>Get your quote</h3>
<p>Tell us your California pickup ZIP, Florida delivery ZIP, vehicle and first available date. Your all-in price appears in about a minute, with $0 due to book.</p>
<h3>Pickup in California</h3>
<p>Your driver calls ahead, inspects the car with you and records its condition on the bill of lading. In dense areas like Los Angeles and San Francisco, a nearby open lot is often easier for an 80-foot carrier than a residential street.</p>
<h3>Delivery in Florida</h3>
<p>Your car heads east on I-10 and arrives in about 6–9 days. In Florida, the driver calls before arrival; many gated communities and condo buildings have a preferred spot for trucks, so check with your HOA ahead of time.</p>

<h2 id="cost">How much does it cost to ship a car from California to Florida?</h2>
<p>For a midsize car on an open carrier, most California to Florida routes cost about {money(price(2330))}–{money(price(3080))}. San Diego to Jacksonville is the shortest pairing; San Francisco or Sacramento to Miami is the longest.</p>
{city_table(CA, FL)}
<h3>The snowbird effect</h3>
<p>The biggest price swing on this lane is seasonal. From October through December, trucks heading into Florida fill quickly as seasonal residents arrive, and prices rise by roughly 20–30% versus the quiet months. February through May is typically the cheapest time to ship a car <em>into</em> Florida.</p>
{season_card(price(2730), INTO_FL, "When is it cheapest to ship from California to Florida?", MONTHS, "California → Florida")}
<h3>Open or enclosed?</h3>
<p>Most customers choose <a href="@/open-auto-transport/">open transport</a>. California has a large population of electric, luxury and collector cars, and owners of those vehicles often choose <a href="@/enclosed-auto-transport/">enclosed shipping</a>. For EVs, see the battery tips in our <a href="@/guides/how-to-prepare-your-car-for-shipping/">preparation checklist</a>.</p>

<h2 id="time">How long does shipping from California to Florida take?</h2>
<p>Transit is usually 6–9 days after pickup. The route runs east on I-10 through Phoenix, Tucson, El Paso, San Antonio, Houston, Baton Rouge and Mobile into Florida’s Panhandle, then south on I-75 or the Turnpike. Bay Area and Sacramento pickups first drive south on I-5 to reach I-10, adding a day. In fall, Gulf Coast storms can briefly pause trucks.</p>

<h2 id="pickup">Popular pickup cities in California</h2>
<p><a href="@/los-angeles-car-shipping/">Los Angeles</a> — the busiest pickup market on the lane, from the Westside to Orange County. Popular: <a href="@/los-angeles-to-miami-car-shipping/">Los Angeles to Miami</a> and <a href="@/los-angeles-to-tampa-car-shipping/">Los Angeles to Tampa</a>.</p>
<p><a href="@/san-diego-car-shipping/">San Diego</a> — military families and retirees heading east. Popular: <a href="@/san-diego-to-orlando-car-shipping/">San Diego to Orlando</a>.</p>
<p><a href="@/sacramento-car-shipping/">Sacramento</a> and the <a href="@/san-francisco-car-shipping/">Bay Area</a> — longer routes via I-5 south. Popular: <a href="@/sacramento-to-jacksonville-car-shipping/">Sacramento to Jacksonville</a>.</p>

<h2 id="delivery">Popular delivery cities in Florida</h2>
<p><a href="@/miami-car-shipping/">Miami</a>, <a href="@/tampa-car-shipping/">Tampa</a>, <a href="@/orlando-car-shipping/">Orlando</a> and <a href="@/jacksonville-car-shipping/">Jacksonville</a> are our main delivery hubs, and we deliver statewide — including Naples, Fort Myers, Sarasota, West Palm Beach, The Villages and the Panhandle.</p>

<h2 id="arrive">Registering your car in Florida</h2>
<p>Florida expects new residents to title and register their vehicles soon after moving — typically within 10 days of establishing residency, such as starting a job or enrolling children in school. Vehicles previously titled in another state need a VIN verification, and you will need Florida insurance before registering. Check the Florida Department of Highway Safety and Motor Vehicles (FLHSMV) website for the current requirements.</p>
'''
    slug, name, body, stk = route_page('FL')
    page(slug=slug, title='Florida to California Car Shipping | Patmos',
         desc=f'Florida to California car shipping: typical price {money(price(2350))}–{money(price(3080))} for a midsize car (open carrier), 6–9 days. Enclosed available. $0 to book.', offers=(price(2350, "small"), price(3080, "lsuv"), 'Estimated starting prices, Florida to California', price(2350, mode='enclosed')),
         h1='Florida to California car shipping', service='Florida to California car shipping',
         area=[{'@type': 'State', 'name': 'Florida'}, {'@type': 'State', 'name': 'California'}], sticky=stk,
         body=body, crumbs=[('', 'Home'), ('routes/', 'Routes'), (None, 'Florida to California')], lcp='florida-to-california-interstate', priority='0.9',
         faq=[('How much does it cost to ship a car from Florida to California?', f'<p>Most midsize cars cost about {money(price(2350))}–{money(price(3080))} on an open carrier depending on the cities and season. Enclosed transport costs roughly 40–60% more.</p>'),
              ('How long does it take to ship a car from Florida to California?', '<p>Usually 6–9 days after pickup, plus a pickup window of about 1–5 business days.</p>'),
              ('What is the cheapest month to ship a car from Florida to California?', '<p>Late summer and fall are usually cheapest. Spring (March–May) is peak season for trucks leaving Florida.</p>'),
              ('Can I ship a non-running car from Florida to California?', '<p>Yes. Non-running vehicles need a carrier with a winch, which adds a fee. Tell us when you book.</p>'),
              ('Do I need to register my car in California after shipping it?', '<p>Yes. New residents should register within 20 days, and most out-of-state vehicles need a smog check and VIN verification.</p>'),
              ('Is my car insured from Florida to California?', '<p>Yes — carriers we assign have cargo insurance we have checked. See <a href="@/guides/car-shipping-insurance/">how car shipping insurance works</a>.</p>')])
    slug, name, body, stk = route_page('CA')
    page(slug=slug, title='California to Florida Car Shipping | Patmos',
         desc=f'California to Florida car shipping: typical price {money(price(2330))}–{money(price(3080))} for a midsize car (open carrier), 6–9 days. Snowbird-season tips. $0 to book.', offers=(price(2330, "small"), price(3080, "lsuv"), 'Estimated starting prices, California to Florida', price(2330, mode='enclosed')),
         h1='California to Florida car shipping, door to door', service='California to Florida car shipping',
         area=[{'@type': 'State', 'name': 'California'}, {'@type': 'State', 'name': 'Florida'}], sticky=stk,
         body=body, crumbs=[('', 'Home'), ('routes/', 'Routes'), (None, 'California to Florida')], lcp='california-to-florida-coastal-highway', og='california-to-florida-coastal-highway', priority='0.9',
         faq=[('How much does it cost to ship a car from California to Florida?', f'<p>Usually about {money(price(2330))}–{money(price(3080))} for a midsize car on an open carrier. Prices into Florida rise October–December.</p>'),
              ('How long does it take to ship a car from California to Florida?', '<p>About 6–9 days in transit after pickup; Bay Area and Sacramento pickups can take a day longer.</p>'),
              ('When is the cheapest time to ship a car to Florida?', '<p>February through May is usually cheapest. October through December is peak snowbird season.</p>'),
              ('Can you deliver to a gated community in Florida?', '<p>Usually yes, if the community allows large trucks. Otherwise the driver meets you at a nearby lot. Check with your HOA ahead of time.</p>'),
              ('Do I need to register my car in Florida after moving?', '<p>Yes. New residents should register promptly — typically within 10 days — and out-of-state vehicles need a VIN verification.</p>')])

    # ============ ROUTES HUB ============
    fl_t, ca_t = route_tickets()
    all_routes = [(route_path(a, b), i == 0) for i, (a, b) in enumerate(PAIRS)]
    h = hero([('', 'Home'), (None, 'Routes')], 'Routes', 'Florida ⇄ California and beyond', 'Car shipping routes: <span class="hl">Florida ⇄ California</span>',
             'We started with the lane we know best — the 2,300–3,000-mile run between Florida and California — and publish a page only for routes we actively serve. Pick your route for prices, transit times and local tips.',
             'how-long-does-car-shipping-take', 'Loaded car carrier on a desert interstate at sunset')
    side = f'''<div class="mstats"><div><b>8</b><span>city-to-city lanes</span></div><div><b>2</b><span>states, coast to coast</span></div><div><b>{money(price(2350))}+</b><span>from, open</span></div></div>
<p style="color:#C9D8EA">Every lane runs the I-10 corridor. San Diego routes use I-8 in Arizona; Sacramento and the Bay Area connect through I-5 and the Central Valley.</p>
<div class="hh-chips"><a href="@/florida-to-california-car-shipping/">Florida → California</a><a href="@/california-to-florida-car-shipping/">California → Florida</a><a href="@/florida-car-shipping/">Florida cities</a><a href="@/california-car-shipping/">California cities</a></div>'''
    body = (h + tickets_section([('Florida → California', fl_t), ('California → Florida', ca_t)], title='Pick your route', sub='Every Florida ⇄ California combination with estimated prices.', kicker='Route tickets')
            + map_section('Eight lanes, one interstate', 'Our published routes connect Florida’s four biggest metros with California’s four biggest metros.', us_map(all_routes, hi_states={'FL', 'CA'}, aria='All Patmos Florida and California routes'), side)
            + f'<section class="sec"><div class="wrap">{section_head("Price table", "All Florida ⇄ California city pairs", "Estimated starting prices for a running midsize car.")}{city_table(FL, CA)}{city_table(CA, FL)}</div></section>'
            + city_cards([(c + '-car-shipping/', CITIES[c]['name'], ', '.join(CITIES[c]['areas'][1:4]), CITIES[c]['img'], CITIES[c]['alt'], CITIES[c]['state']) for c in FL + CA], 'Browse by city')
            + process() + compare())
    page(slug='routes', title='Car Shipping Routes: Florida ⇄ California Lanes | Patmos',
         desc='Browse Patmos car shipping routes between Florida and California: Miami, Tampa, Orlando, Jacksonville, Los Angeles, San Diego, San Francisco and Sacramento.',
         h1='Car shipping routes', body=body, crumbs=[('', 'Home'), (None, 'Routes')], priority='0.8', lcp='how-long-does-car-shipping-take',
         faq=[('Which routes does Patmos serve?', '<p>We publish detailed pages for Florida ⇄ California lanes and arrange shipping across the continental U.S. — use the quote form with any two ZIP codes.</p>'),
              ('How long does a Florida to California shipment take?', '<p>About 6–9 days after pickup on most city pairs.</p>'),
              ('How much does the cheapest Florida–California route cost?', f'<p>Orlando ⇄ San Diego and Jacksonville ⇄ San Diego are the shortest pairings, from about {money(price(2330))} for a midsize car on an open carrier.</p>')])

    # ============ STATE HUBS ============
    for st, key, other, otherslug, img_name, alt in (
        ('FL', 'Florida', 'California', 'california-car-shipping', 'snowbird-car-shipping-florida', 'Car carrier on a Florida highway lined with palm trees'),
        ('CA', 'California', 'Florida', 'florida-car-shipping', 'los-angeles-skyline', 'Los Angeles skyline beyond a freeway at sunset')):
        cities = FL if st == 'FL' else CA
        chips = ''.join(f'<a href="@/{c}-car-shipping/">{CITIES[c]["name"]}</a>' for c in cities)
        main_route = 'florida-to-california-car-shipping' if st == 'FL' else 'california-to-florida-car-shipping'
        if st == 'FL':
            intro = '''<p>Florida is one of the busiest car shipping states in the country. Millions of residents arrived from other states over the past decade, hundreds of thousands of seasonal residents come and go every year, and the state’s ports and military bases add a steady stream of vehicle moves. That means carriers run Florida’s interstates constantly — good news for pickup times.</p>
<p>Patmos ships cars to and from every part of the state, with our deepest coverage on the Florida ⇄ California lane. Whether you are leaving Miami for Los Angeles or retiring from San Diego to The Villages, the process is the same: an all-in quote, $0 to book, door-to-door pickup and live updates.</p>'''
            specifics = '''<h2>What makes shipping a car in Florida different</h2>
<h3>Snowbird season</h3><p>Florida car shipping prices follow the seasons more than anywhere else. Trucks into Florida fill from October to December; trucks out of Florida fill from March to May. Book early in peak months, or ship in the shoulder season to save. See our <a href="@/guides/snowbird-car-shipping-florida/">snowbird shipping guide</a>.</p>
<h3>Hurricane season</h3><p>From June 1 to November 30, tropical storms can briefly halt trucks in the Southeast. Carriers will not drive into a storm, so build a day or two of cushion into fall plans.</p>
<h3>Condos, HOAs and gated communities</h3><p>From Brickell towers to 55+ communities, many Florida addresses restrict large commercial vehicles. Ask your building or HOA where a carrier can stop — a clubhouse lot or nearby shopping center works well.</p>
<h3>SunPass and toll roads</h3><p>Florida has many cashless toll roads. Remove your SunPass, E-PASS or other transponder before pickup so you are not billed for tolls the truck passes.</p>'''
        else:
            intro = '''<p>California is the largest car market in the U.S. and one of the most active states for interstate car shipping. Job relocations, military transfers, college moves and a constant flow of people heading to states like Florida and Texas keep carriers running the major corridors — I-5 north–south and I-10 and I-8 to the east.</p>
<p>Patmos ships to and from every region of the state, with dedicated capacity on the California ⇄ Florida lane. You get an all-in quote, $0 to book, a vetted carrier and door-to-door service from Southern California to the Bay Area and Sacramento Valley.</p>'''
            specifics = '''<h2>What makes shipping a car in California different</h2>
<h3>Dense cities, tight streets</h3><p>Hillside roads in Los Angeles, steep streets in San Francisco and permit-parking zones across the state are hard for an 80-foot carrier. Drivers often meet customers at a nearby open lot — ask your coordinator for suggestions.</p>
<h3>Smog check and DMV rules</h3><p>Cars moving <em>into</em> California generally need a smog check and VIN verification before registration, and new residents are expected to register within 20 days. Cars moving <em>out</em> should be registered in the new state on that state’s timeline.</p>
<h3>Electric vehicles</h3><p>California has the highest share of EVs in the country. Ship EVs at about 30–50% charge and turn off modes that wake the car, such as Sentry Mode. See our <a href="@/guides/how-to-prepare-your-car-for-shipping/">preparation checklist</a>.</p>
<h3>FasTrak</h3><p>Remove your FasTrak transponder before pickup so you are not charged for bridges and express lanes the truck uses.</p>'''
        hero_bg = 'snowbird-car-shipping-florida' if st == 'FL' else 'los-angeles-skyline'
        chips = ''.join(f'<a href="@/{c}-car-shipping/">{CITIES[c]["name"]}</a>' for c in cities)
        h = hero([('', 'Home'), ('routes/', 'Routes'), (None, key + ' car shipping')], key, 'Auto transport to & from ' + key,
                 f'{key} car shipping, <span class="hl">city to city</span>',
                 ('From Miami to Jacksonville, from the Gulf Coast to the Space Coast' if st == 'FL' else 'From San Diego to Sacramento, from LA to the Bay Area') + ' — door-to-door car transport with honest pricing and one coordinator from quote to keys.',
                 hero_bg, alt, extra=f'<div class="hh-chips">{chips}</div>')
        others = CA if st == 'FL' else FL
        tk_out = [city_ticket(a, b, dark=i % 2 == 1) for i, (a, b) in enumerate([(a, b) for a in cities for b in others])][:9]
        tk_in = [city_ticket(a, b, dark=i % 2 == 1) for i, (a, b) in enumerate([(a, b) for a in others for b in cities])][:9]
        routes = [(route_path(a, b), i == 0) for i, (a, b) in enumerate([p for p in PAIRS if CITIES[p[0]]['st'] == st])]
        svg = us_map(routes, hi_states={st}, dots=[(CITIES[c]['name'], CITIES[c]['st']) for c in cities], aria=f'{key} cities and routes')
        side = f'''<div class="mstats"><div><b>{len(cities)}</b><span>main metros</span></div><div><b>{days(2700)}</b><span>to {other}</span></div><div><b>{money(price(2330))}+</b><span>from, open</span></div></div>
<p style="color:#C9D8EA">{"Florida’s four biggest metros sit on I-95, I-75 and I-4 — all a short run from I-10, the main road west." if st == "FL" else "California’s carriers run I-5 north–south and I-10 or I-8 east — the reliable all-season roads to Florida."}</p>
<div class="hh-chips">{chips}</div>'''
        body = h + brands() + city_cards([(c + '-car-shipping/', CITIES[c]['name'] + ' car shipping', ', '.join(CITIES[c]['areas'][1:4]), CITIES[c]['img'], CITIES[c]['alt'], key) for c in cities], f'{key} cities we serve', 'Local pickup and delivery know-how for each metro.') \
            + map_section(f'{key} on the map', f'Our {key} metros and the lanes that connect them to {other}.', svg, side) \
            + tickets_section([(f'From {key}', tk_out), (f'To {key}', tk_in)], title=f'{key} route tickets', kicker='Popular routes') \
            + prose_layout(f'<h2>Car shipping to and from {key}</h2>{intro}{specifics}<h2>{key} to {other}: our main lane</h2><p>Estimated starting prices from {key}’s main metros to {other}:</p>{city_table(cities, others)}<p>See the full <a href="@/{main_route}/">{key} to {other} car shipping</a> guide for routes, timing and registration tips.</p>',
                           aside_cta(f'Ship a car in {key}') + links_box(f'Services in {key}', [('open-auto-transport/', 'Open auto transport'), ('enclosed-auto-transport/', 'Enclosed auto transport'), ('door-to-door-car-shipping/', 'Door-to-door shipping'), ('expedited-car-shipping/', 'Expedited shipping')])) \
            + process() + options(2730 if st == 'FL' else 2730, 'Miami, FL' if st == 'FL' else 'Los Angeles, CA', 'Los Angeles, CA' if st == 'FL' else 'Miami, FL')
        slug = 'florida-car-shipping' if st == 'FL' else 'california-car-shipping'
        page(slug=slug, title=f'{key} Car Shipping & Auto Transport | Patmos',
             desc=(f'Car shipping to and from {key}: door-to-door auto transport in ' + ('Miami, Tampa, Orlando and Jacksonville' if st == 'FL' else 'Los Angeles, San Diego, San Francisco and Sacramento') + '. Prices, timing and tips.'),
             h1=f'{key} car shipping', service=f'{key} car shipping', area={'@type': 'State', 'name': key},
             body=body, crumbs=[('', 'Home'), ('routes/', 'Routes'), (None, key + ' car shipping')], og=img_name, lcp=hero_bg, priority='0.8',
             faq=[(f'How much does it cost to ship a car to {key}?', f'<p>It depends on distance. From {other}, most midsize cars cost about {money(price(2330))}–{money(price(3080))} on an open carrier. Shorter routes cost less; use the quote form for your exact price.</p>'),
                  (f'How long does car shipping to {key} take?', '<p>Coast-to-coast routes take about 6–9 days after pickup; shorter interstate routes take 1–5 days.</p>'),
                  (f'Do you pick up anywhere in {key}?', f'<p>Yes. We arrange door-to-door pickup and delivery across {key}. Remote addresses may need a nearby meeting point.</p>')])
