from core import *
from content.data import *

COPY = {
'miami': dict(
 title='Miami Car Shipping: Auto Transport To & From Miami | Patmos',
 desc='Miami car shipping with door-to-door pickup in Brickell, Miami Beach, Doral, Kendall and across South Florida. See prices to California and get a quote.',
 h1='Miami car shipping', kicker='South Florida auto transport',
 h1html='Miami car shipping, <span class="hl">from Brickell to the West Coast</span>',
 lead='High-rise loading docks, gated communities and snowbird crowds — we know how car pickup works in Miami. Door-to-door auto transport across Miami-Dade and Broward, with our busiest lane running straight to Los Angeles.',
 intro='''<p>Miami is one of the most active car shipping markets in the country. New residents arrive from every state, seasonal residents fly in each winter, and the city’s appetite for luxury and exotic cars means a steady flow of high-value vehicles moving in and out. On top of that, Miami is the eastern anchor of our Florida ⇄ California lane, so carriers we work with pass through South Florida every week.</p>
<p>We pick up and deliver across Miami-Dade and southern Broward County — {areas}. Whether you are shipping a daily driver to a new job in LA or sending a convertible north for the summer, you get one all-in price, $0 to book and one coordinator from quote to keys.</p>''',
 local='''<h2>Car pickup in Miami: what to expect</h2>
<h3>High-rise condos and valet garages</h3>
<p>Many Brickell, Downtown, Edgewater and Sunny Isles towers do not allow large trucks in their driveways, and car carriers cannot enter low-clearance garages. The easiest solution is usually the building’s loading zone or a nearby surface lot. Let your concierge know the pickup window and we will coordinate the meeting point with the driver.</p>
<h3>Miami Beach and the islands</h3>
<p>Causeways, narrow streets and residential parking rules on Miami Beach, Key Biscayne and the Venetian Islands often make a mainland meeting point the faster option. Your driver will suggest a spot a short drive away.</p>
<h3>Hurricane season and summer storms</h3>
<p>From June to November, a tropical storm can delay a pickup by a day or two. Afternoon thunderstorms are common in summer; drivers simply wait them out. If you are shipping a car with a soft top, consider <a href="@/enclosed-auto-transport/">enclosed transport</a>.</p>
<h3>Remove your SunPass</h3>
<p>South Florida’s expressways are cashless. Take the SunPass transponder out of the car so the truck’s tolls do not end up on your account.</p>''',
 who=['Relocations from Miami to Los Angeles, San Diego and the Bay Area', 'Exotic and luxury cars — many go <a href="@/enclosed-auto-transport/">enclosed</a>', 'Snowbirds shipping north in spring and south in fall', 'Cars bought from Miami-area dealers by out-of-state buyers', 'Students heading to California universities'],
 faq=[('How much does it cost to ship a car from Miami to Los Angeles?', f'<p>About {money(price(2730))} for a midsize car on an open carrier (estimate), and roughly {money(price(2730, mode="enclosed"))} enclosed. See the <a href="@/miami-to-los-angeles-car-shipping/">Miami to Los Angeles</a> page for details.</p>'),
      ('Can a car carrier pick up from my Brickell condo?', '<p>Usually at the building’s loading zone or a nearby lot rather than the garage. We coordinate the exact spot with your building and the driver.</p>'),
      ('Do you ship cars from Miami to other states besides California?', '<p>Yes. California is our dedicated lane, and we also arrange shipping from Miami to the rest of the continental U.S. Get a quote with any destination ZIP.</p>')]),
'tampa': dict(
 title='Tampa Car Shipping: Tampa Bay Auto Transport | Patmos',
 desc='Car shipping in Tampa, St. Petersburg, Clearwater, Brandon and Sarasota. Door-to-door auto transport from Tampa Bay to California and nationwide.',
 h1='Tampa car shipping', kicker='Tampa Bay auto transport',
 h1html='Tampa car shipping for <span class="hl">the whole Bay area</span>',
 lead='From South Tampa bungalows to St. Pete condos and Sarasota retirement communities, we pick up your car at the door and ship it west — most often to Los Angeles, about a week away.',
 intro='''<p>Tampa Bay has become one of Florida’s fastest-growing regions, drawing new residents for its job market, beaches and lower costs than many coastal metros. That growth runs both ways: people move in from the Northeast and Midwest, and people move out to the West Coast for work, family and the military.</p>
<p>We arrange door-to-door pickup and delivery across Hillsborough, Pinellas, Pasco and Manatee counties — {areas}. Tampa sits on I-75, a short run from I-10, so westbound trucks reach the main cross-country corridor quickly.</p>''',
 local='''<h2>Shipping a car in Tampa Bay: local tips</h2>
<h3>Crossing the bay</h3>
<p>The Howard Frankland, Gandy and Courtney Campbell bridges link Tampa with Pinellas County. Pickups in St. Petersburg and Clearwater are routine, but your driver may group Pinellas stops to avoid crossing the bay twice — which is why a flexible pickup window helps.</p>
<h3>MacDill Air Force Base</h3>
<p>MacDill brings regular military moves in and out of South Tampa. Service members with PCS orders should share their report date when booking so we can plan around it; <a href="@/expedited-car-shipping/">expedited pickup</a> helps when orders come with short notice.</p>
<h3>Retirement and 55+ communities</h3>
<p>Communities around Sun City Center, Sarasota and Bradenton often restrict large trucks. A clubhouse parking lot or nearby shopping center is usually the best meeting point.</p>
<h3>Gulf Coast weather</h3>
<p>Tropical storms occasionally affect Tampa Bay between June and November. Carriers pause for safety, so allow a little extra time for fall shipments.</p>''',
 who=['Snowbirds in Sarasota, Bradenton and Clearwater', 'Military families at MacDill AFB', 'Job relocations from Tampa to Los Angeles', 'Online car purchases from Tampa Bay dealers', 'Seasonal moves to and from Gulf Coast homes'],
 faq=[('How much does it cost to ship a car from Tampa to Los Angeles?', f'<p>About {money(price(2520))} for a midsize car on an open carrier (estimate). See <a href="@/tampa-to-los-angeles-car-shipping/">Tampa to Los Angeles</a>.</p>'),
      ('Do you pick up in St. Petersburg and Clearwater?', '<p>Yes — all of Pinellas County, plus Pasco, Hillsborough and Manatee counties.</p>'),
      ('Can you ship a car for a military move from MacDill?', '<p>Yes. Share your report date and we will plan pickup around your orders.</p>')]),
'orlando': dict(
 title='Orlando Car Shipping: Central Florida Auto Transport | Patmos',
 desc='Orlando car shipping with door-to-door pickup in Winter Park, Lake Nona, Kissimmee, Sanford and The Villages. Prices to San Diego, Los Angeles and more.',
 h1='Orlando car shipping', kicker='Central Florida auto transport',
 h1html='Orlando car shipping, <span class="hlb">right off I-4</span>',
 lead='Central Florida is the crossroads of the state, and that makes Orlando one of the easiest places to ship a car. Fast pickups from Kissimmee to Sanford and The Villages, with direct lanes to San Diego and Los Angeles.',
 intro='''<p>Orlando sits in the middle of Florida where I-4 meets Florida’s Turnpike, so carriers heading in every direction pass through. For you, that usually means shorter pickup windows and more scheduling options than in more remote parts of the state.</p>
<p>We pick up and deliver throughout Orange, Seminole, Osceola, Lake and Volusia counties — {areas}. Many of our Orlando customers are families relocating for work, retirees moving between Florida and the West Coast, and buyers picking up vehicles from Central Florida’s large dealership network.</p>''',
 local='''<h2>Car shipping in Orlando: what to know</h2>
<h3>Tourist corridors and traffic</h3>
<p>International Drive and the theme-park areas around Lake Buena Vista get heavy traffic. If you are near the parks, a meeting point just off I-4 or SR 417 can save the driver an hour — and get your car loaded sooner.</p>
<h3>The Villages and 55+ communities</h3>
<p>The Villages and similar communities northwest of Orlando have their own rules for commercial vehicles. Seasonal residents shipping in for winter should book early — October and November are peak months for trucks into Central Florida.</p>
<h3>Auto Train vs. truck</h3>
<p>Amtrak’s Auto Train ends in Sanford, just north of Orlando, but it only runs to and from northern Virginia. For California and most other routes, truck transport is the option — compare them in our <a href="@/guides/ship-a-car-by-train-vs-truck/">train vs. truck guide</a>.</p>
<h3>Space Coast and Daytona</h3>
<p>We also cover Melbourne, Cocoa Beach, Titusville and Daytona Beach, often with the same Orlando-area carriers.</p>''',
 who=['Families relocating between Orlando and Southern California', 'Retirees moving to or from The Villages', 'Buyers of cars from Central Florida dealerships', 'Students and young professionals heading west', 'Seasonal residents shipping south each fall'],
 faq=[('How much does it cost to ship a car from Orlando to San Diego?', f'<p>About {money(price(2350))} for a midsize car on an open carrier (estimate). See <a href="@/orlando-to-san-diego-car-shipping/">Orlando to San Diego</a>.</p>'),
      ('Do you pick up in The Villages?', '<p>Yes. If the community restricts large trucks, the driver will meet you at a nearby lot.</p>'),
      ('Is it faster to ship from Orlando than other Florida cities?', '<p>Often slightly, because many carriers pass through Central Florida on I-4 and the Turnpike.</p>')]),
'jacksonville': dict(
 title='Jacksonville Car Shipping: Auto Transport in Jax | Patmos',
 desc='Jacksonville car shipping from the starting point of I-10: door-to-door pickup in Jax, Orange Park, the Beaches and St. Augustine. Military moves welcome.',
 h1='Jacksonville car shipping', kicker='Northeast Florida auto transport',
 h1html='Jacksonville car shipping <span class="hl">where I-10 begins</span>',
 lead='Interstate 10 starts in Jacksonville and runs all the way to Santa Monica. That makes Jax a natural starting point for cross-country car shipping — and a city where military moves are part of everyday life.',
 intro='''<p>Jacksonville is the largest city by land area in the continental United States, and it sits at the junction of I-95 and I-10. Carriers running the East Coast and the southern cross-country route both pass through, which keeps pickup options plentiful. The city is also home to JAXPORT, one of the busiest vehicle-handling ports in the country, so car carriers are a familiar sight here.</p>
<p>We cover Duval, Clay, St. Johns and Nassau counties — {areas}. Because Jacksonville is where I-10 begins, a car picked up here can be heading west within the hour.</p>''',
 local='''<h2>Shipping a car from Jacksonville: local know-how</h2>
<h3>Military moves: NAS Jacksonville and Naval Station Mayport</h3>
<p>Jacksonville has a large Navy presence, and PCS moves to San Diego and other West Coast bases are common. Share your orders’ report date and we will plan pickup to match. For short-notice orders, <a href="@/expedited-car-shipping/">expedited shipping</a> puts your car first in line.</p>
<h3>A big city to cross</h3>
<p>Jacksonville’s size means a pickup on the Beaches and another in Orange Park can be an hour apart. A flexible window helps the driver route efficiently, especially across the St. Johns River bridges.</p>
<h3>Historic districts</h3>
<p>Tree-lined streets in Riverside, Avondale and San Marco — and narrow streets in St. Augustine — can be tough for an 80-foot carrier. A nearby open lot is often easier.</p>
<h3>Atlantic weather</h3>
<p>Northeast Florida sees occasional tropical storms and nor’easters. Drivers pause when roads are unsafe; your coordinator will keep you updated.</p>''',
 who=['Navy and Marine families moving between Jacksonville and California', 'Relocations from Jax to Sacramento and the Bay Area', 'Buyers of cars from Jacksonville dealers', 'Snowbirds heading to Florida’s First Coast', 'Students heading to California campuses'],
 faq=[('How much does it cost to ship a car from Jacksonville to Sacramento?', f'<p>About {money(price(2780))} for a midsize car on an open carrier (estimate). See <a href="@/jacksonville-to-sacramento-car-shipping/">Jacksonville to Sacramento</a>.</p>'),
      ('Do you handle military car shipping from NAS Jacksonville or Mayport?', '<p>Yes. We plan around your report date and can expedite pickup for short-notice orders.</p>'),
      ('Do you pick up in St. Augustine and the Beaches?', '<p>Yes — St. Johns County, Jacksonville Beach, Neptune Beach, Atlantic Beach and Ponte Vedra.</p>')]),
'los-angeles': dict(
 title='Los Angeles Car Shipping: LA Auto Transport | Patmos',
 desc='Los Angeles car shipping with door-to-door pickup from Santa Monica to Pasadena and Orange County. Prices from LA to Miami and Tampa, and a fast quote.',
 h1='Los Angeles car shipping', kicker='Southern California auto transport',
 h1html='Los Angeles car shipping that <span class="hl">beats the 405</span>',
 lead='Skip the 2,700-mile drive. We pick up your car anywhere from the Westside to the Valley and Orange County and deliver it door to door — with our busiest eastbound lanes running to Miami and Tampa.',
 intro='''<p>Los Angeles is the largest car market in the country and the western end of Interstate 10. Entertainment-industry moves, tech relocations, college students and a steady flow of Californians heading to Florida keep LA’s car shipping market busy year-round.</p>
<p>We pick up and deliver across Los Angeles and Orange counties — {areas}. Most of our LA shipments travel the full length of I-10 to Florida, about 2,400–2,700 miles.</p>''',
 local='''<h2>Car pickup in Los Angeles: how it works</h2>
<h3>Hillsides, permit parking and street-cleaning days</h3>
<p>Hollywood Hills switchbacks, Silver Lake staircases and narrow canyon roads are off-limits to large carriers, and many flatland streets have permit-only parking. The driver will often suggest a nearby open lot. Check street-cleaning signs if you plan to leave the car on the street before pickup.</p>
<h3>Plan around traffic</h3>
<p>LA traffic affects pickup timing more than anything else. Early-morning and midday windows are easiest for drivers; avoid rush hour if you can.</p>
<h3>Electric and luxury cars</h3>
<p>Southern California has more EVs and exotics than almost anywhere. Charge EVs to about 30–50% and disable Sentry Mode or similar features. For high-value cars, compare <a href="@/enclosed-auto-transport/">enclosed shipping</a>.</p>
<h3>Remove your FasTrak</h3>
<p>Take FasTrak transponders out of the car so express-lane and toll-road charges do not follow the truck.</p>''',
 who=['Relocations from LA to Miami, Tampa and Orlando', 'Entertainment and tech professionals on the move', 'EV and luxury car owners', 'Retirees moving to Florida', 'Students heading east for school'],
 faq=[('How much does it cost to ship a car from Los Angeles to Miami?', f'<p>About {money(price(2730))} for a midsize car on an open carrier (estimate). See <a href="@/los-angeles-to-miami-car-shipping/">Los Angeles to Miami</a>.</p>'),
      ('Can the carrier come to my street in LA?', '<p>If your street is wide and has no truck restrictions, yes. Otherwise the driver will meet you at a nearby open lot.</p>'),
      ('Do you pick up in Orange County?', '<p>Yes — Irvine, Anaheim, Newport Beach, Huntington Beach and the rest of Orange County.</p>')]),
'san-diego': dict(
 title='San Diego Car Shipping: Auto Transport & Military Moves',
 desc='San Diego car shipping for military PCS moves, relocations and snowbirds. Door-to-door pickup from La Jolla to Chula Vista, with lanes to Orlando and Florida.',
 h1='San Diego car shipping', kicker='San Diego County auto transport',
 h1html='San Diego car shipping, <span class="hl">built for military moves</span>',
 lead='Navy, Marine Corps, retirees and new arrivals — San Diego ships a lot of cars. Door-to-door pickup from Oceanside to Chula Vista, with a direct eastbound lane to Orlando.',
 intro='''<p>San Diego County has one of the largest concentrations of military personnel in the U.S., including Naval Base San Diego, Naval Air Station North Island in Coronado, Marine Corps Air Station Miramar and Marine Corps Base Camp Pendleton. That means PCS moves — to and from Florida’s Navy bases and everywhere else — are a big share of San Diego car shipping.</p>
<p>We pick up and deliver across San Diego County — {areas}. Most eastbound San Diego shipments use I-8 to reach I-10 in Arizona, the most direct path to Florida.</p>''',
 local='''<h2>San Diego car shipping: local tips</h2>
<h3>Military PCS moves</h3>
<p>Share your report date and current base when you book, and tell us if you are shipping a second vehicle. Coordinating pickup before your household goods move keeps things simple. Short-notice orders? <a href="@/expedited-car-shipping/">Expedited pickup</a> helps.</p>
<h3>Beach neighborhoods</h3>
<p>Pacific Beach, Ocean Beach and Mission Beach have narrow streets and limited parking. Coronado is reached by bridge or ferry. In these areas a nearby open lot is usually the easiest place to meet the truck.</p>
<h3>Mountain and desert crossing</h3>
<p>Eastbound trucks climb through the mountains east of San Diego and cross the desert near Yuma. Extreme summer heat is normal; make sure coolant levels are correct and tell us about any overheating history.</p>''',
 who=['Navy and Marine Corps PCS moves', 'Retirees relocating to Florida', 'Families moving from San Diego to Orlando and Tampa', 'Students and young professionals', 'Seasonal residents heading east for winter'],
 faq=[('How much does it cost to ship a car from San Diego to Orlando?', f'<p>About {money(price(2350))} for a midsize car on an open carrier (estimate). See <a href="@/san-diego-to-orlando-car-shipping/">San Diego to Orlando</a>.</p>'),
      ('Do you ship cars for military PCS moves in San Diego?', '<p>Yes. We plan pickup around your report date and can expedite for short-notice orders.</p>'),
      ('Can you pick up in Coronado?', '<p>Yes. Depending on access, the driver may meet you on the island or just across the bridge.</p>')]),
'san-francisco': dict(
 title='San Francisco Car Shipping: Bay Area Auto Transport',
 desc='San Francisco and Bay Area car shipping: door-to-door pickup in SF, Oakland, San Jose and Palo Alto. How hills affect pickup, prices to Florida and more.',
 h1='San Francisco car shipping', kicker='Bay Area auto transport',
 h1html='San Francisco car shipping, <span class="hlb">hills and all</span>',
 lead='Steep streets and tight parking make the Bay Area a special case for car carriers. We plan pickups that work — in the city, the East Bay or the South Bay — and ship your car door to door to Florida and beyond.',
 intro='''<p>The Bay Area sends cars all over the country: tech professionals relocating, families looking for more space, and retirees moving to Florida. It is also one of the trickiest places in the U.S. for a large car carrier to operate, which is why local planning matters.</p>
<p>We pick up and deliver across San Francisco, the East Bay, the Peninsula and Silicon Valley — {areas}. From the Bay Area, eastbound trucks usually head south on I-5 to join I-10, or take I-80 east, depending on the season and destination.</p>''',
 local='''<h2>Car shipping in San Francisco: how pickup works</h2>
<h3>Why carriers avoid SF’s hills</h3>
<p>A loaded car carrier can be close to 80 feet long. Many San Francisco streets are steep, narrow and lined with parked cars, and the city restricts large commercial vehicles on many residential blocks. Instead, drivers usually meet customers at a flat, open lot — often a large retail parking area near a freeway. In the East and South Bay, door-step pickup is more often possible.</p>
<h3>Parking and street cleaning</h3>
<p>If your car is parked on the street before pickup, watch street-cleaning schedules and residential permit limits so it is not ticketed or towed.</p>
<h3>Bridges and tolls</h3>
<p>Bay Area bridges use cashless tolling. Remove your FasTrak transponder before pickup.</p>
<h3>Winter routing</h3>
<p>In winter, snow over the Sierra Nevada can close I-80 at Donner Pass. Carriers often route south via I-5 to I-10 instead, which can add a day.</p>''',
 who=['Tech and professional relocations', 'Families moving from the Bay Area to Florida', 'EV owners — very common in the Bay Area', 'Students at Bay Area universities', 'Collectors shipping classic cars enclosed'],
 faq=[('How much does it cost to ship a car from San Francisco to Florida?', f'<p>About {money(price(2800))}–{money(price(3080))} for a midsize car on an open carrier depending on the Florida city (estimate).</p>'),
      ('Can a car carrier pick up on my street in San Francisco?', '<p>Often not, because of steep, narrow streets and truck restrictions. The driver will arrange a nearby flat, open meeting point.</p>'),
      ('Do you pick up in San Jose and Oakland?', '<p>Yes — the whole Bay Area, including the East Bay, Peninsula and Silicon Valley.</p>')]),
'sacramento': dict(
 title='Sacramento Car Shipping: Auto Transport in Sacramento',
 desc='Sacramento car shipping with door-to-door pickup in Roseville, Folsom, Elk Grove and Davis. Prices to Jacksonville and Florida, transit times and tips.',
 h1='Sacramento car shipping', kicker='Sacramento Valley auto transport',
 h1html='Sacramento car shipping <span class="hl">from the capital to the coast</span>',
 lead='Wide suburban streets, two major interstates and easy truck access make Sacramento one of California’s simplest places to ship a car. Door-to-door pickup across the region, with a direct lane to Jacksonville.',
 intro='''<p>Sacramento is California’s capital and one of its fastest-growing regions, drawing residents from the Bay Area with more space and lower housing costs. State government transfers, military moves from nearby air force bases and relocations to Florida and the Southeast all keep car carriers busy here.</p>
<p>We cover Sacramento, Placer, Yolo and El Dorado counties — {areas}. Sacramento sits where I-5 meets I-80, giving carriers easy access in every direction.</p>''',
 local='''<h2>Shipping a car from Sacramento: what to know</h2>
<h3>Easy suburban pickups</h3>
<p>Compared with San Francisco or Los Angeles, Sacramento’s suburbs — Roseville, Folsom, Elk Grove, Natomas — are relatively easy for large carriers to reach, so true door-step pickup is often possible.</p>
<h3>Summer heat</h3>
<p>Sacramento summers regularly top 100°F, and eastbound routes cross desert country where temperatures are even higher. Check coolant and tire pressure before pickup, and keep EVs at a moderate charge.</p>
<h3>Military and government moves</h3>
<p>Travis AFB and Beale AFB are within driving distance, and state agency transfers are common. Share report dates when booking.</p>
<h3>Winter routing</h3>
<p>Snow over Donner Pass can close I-80 in winter. Carriers headed to Florida often take I-5 south to I-10 — the most reliable all-season route.</p>''',
 who=['Relocations from Sacramento to Jacksonville and Florida', 'State government and military transfers', 'Bay Area transplants moving cars between homes', 'Students at UC Davis and Sacramento State', 'Retirees heading to Florida'],
 faq=[('How much does it cost to ship a car from Sacramento to Jacksonville?', f'<p>About {money(price(2780))} for a midsize car on an open carrier (estimate). See <a href="@/sacramento-to-jacksonville-car-shipping/">Sacramento to Jacksonville</a>.</p>'),
      ('Do you pick up in Roseville and Folsom?', '<p>Yes, plus Elk Grove, Davis, Rancho Cordova and the rest of the Sacramento region.</p>'),
      ('How long does it take to ship a car from Sacramento to Florida?', '<p>Usually about 7–9 days after pickup, depending on the Florida city.</p>')]),
}

def hero_for(c, C, X):
    bc = crumbs_html([('', 'Home'), (('florida' if C['st'] == 'FL' else 'california') + '-car-shipping/', C['state']), (None, C['name'])])
    h1 = f'<h1 style="margin-top:16px">{X["h1html"]}</h1>'
    k = f'<span class="kicker">{X["kicker"]}</span>'
    lead = f'<p class="lead">{X["lead"]}</p>'
    pic = img(C['img'], C['alt'], eager=True, sizes='(max-width:900px) 100vw, 600px')
    other = CA if C['st'] == 'FL' else FL
    partners = [y for x, y in PAIRS if x == c]
    best = partners[0] if partners else min(other, key=lambda o: miles(c, o))
    m = miles(c, best)
    B = CITIES[best]
    calls = f'<div class="hero-actions"><a class="btn btn-o btn-lg" href="@/car-shipping-quote/">Get a {C["name"]} quote</a><a class="btn btn-g btn-lg" href="tel:{TEL}">{PHONE}</a></div>'
    form = qform(f'Ship a car from {C["name"]}', 'Price in 60 seconds · $0 to book', frm=f'{C["name"]}, {C["st"]}')
    if c in ('miami', 'los-angeles'):
        return f'''<section class="hero h-photo on-dark">{img(C["img"], C["alt"], cls="bg", eager=True, sizes="100vw")}<div class="wrap">{bc}<div class="grid"><div>{k}{h1}{lead}<ul class="hero-pills"><li>{C["name"]} → {B["name"]} from {money(price(m))}</li><li>Door to door</li><li>$0 to book</li></ul></div>{form}</div></div></section>'''
    if c in ('tampa', 'sacramento'):
        return f'''<section class="hero h-route on-dark"><div class="wrap">{bc}<div class="grid"><div>{k}{h1}{lead}
<div class="routebar"><div class="pt">{C["name"]}<small>{C["state"]}</small></div><div class="line"></div><div class="pt" style="text-align:right">{B["name"]}<small>{B["state"]}</small></div></div>
<div class="statrow"><div><b>~{m:,} mi</b><span>distance</span></div><div><b>{days(m)}</b><span>transit</span></div><div><b>{money(price(m))}</b><span>from, open</span></div></div>{calls}</div><div class="pic">{pic}</div></div></div></section>'''
    if c in ('orlando', 'san-francisco'):
        rev = ' style="direction:rtl"' if c == 'san-francisco' else ''
        return f'''<section class="hero h-light hero-light"><div class="wrap">{bc}<div class="grid"{rev}><div style="direction:ltr">{k}{h1}{lead}{calls}
<ul class="hero-pills"><li>Serving {", ".join(C["areas"][1:4])}</li><li>Insured carriers</li></ul></div><div class="ph" style="direction:ltr">{pic}</div></div></div></section>'''
    if c == 'jacksonville':
        return f'''<section class="hero h-state on-dark"><div class="wrap">{bc}<div class="grid"><div>{k}{h1}{lead}
<div style="display:inline-flex;align-items:center;gap:14px;margin-top:22px;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.18);border-radius:18px;padding:14px 18px"><span style="background:#fff;color:var(--navy);font-weight:800;border-radius:10px;padding:8px 12px;font-size:22px">I-10</span><span><b>Mile 0 → Santa Monica</b><br><span style="color:#B7CBE2;font-size:14px">2,460 miles of interstate, starting in Jax</span></span></div>{calls}</div>
<div class="pic" style="border-radius:24px;overflow:hidden">{pic}</div></div></div></section>'''
    # san-diego
    return f'''<section class="hero h-split on-dark"><div class="wrap">{bc}<div class="grid"><div>{k}{h1}{lead}
<ul class="hero-pills"><li>PCS-friendly scheduling</li><li>San Diego → Orlando from {money(price(miles("san-diego", "orlando")))}</li><li>$0 to book</li></ul>
<div style="margin-top:26px;border-radius:20px;overflow:hidden;max-width:600px">{pic}</div></div>{form}</div></div></section>'''

def build():
    for c, X in COPY.items():
        C = CITIES[c]
        other = CA if C['st'] == 'FL' else FL
        areas = ', '.join(C['areas'][:-1]) + ' and ' + C['areas'][-1]
        rows = []
        for o in other:
            m = miles(c, o)
            name = f'{C["name"]} → {CITIES[o]["name"]}'
            if has_pair(c, o): name = f'<a href="@/{pair_slug(c, o)}/">{name}</a>'
            rows.append([name, f'~{m:,} mi', days(m), f'<b>{money(price(m))}</b>', f'<b>{money(price(m, "suv"))}</b>', f'<b>{money(price(m, mode="enclosed"))}</b>'])
        state_slug = ('florida' if C['st'] == 'FL' else 'california') + '-car-shipping'
        main_route = 'florida-to-california-car-shipping' if C['st'] == 'FL' else 'california-to-florida-car-shipping'
        other_state = 'California' if C['st'] == 'FL' else 'Florida'
        pairs_here = [(a, b) for a, b in PAIRS if a == c or b == c]
        pair_links = [(pair_slug(a, b) + '/', f'{CITIES[a]["name"]} to {CITIES[b]["name"]}', f'~{miles(a, b):,} mi') for a, b in pairs_here]
        neighbors = [(n + '-car-shipping/', CITIES[n]['name'] + ' car shipping', CITIES[n]['state']) for n in (FL if C['st'] == 'FL' else CA) if n != c]
        who = ''.join(f'<li>{w}</li>' for w in X['who'])
        body = f'''<section class="sec"><div class="wrap layout"><div class="prose">
<h2>Car shipping in {C["name"]}</h2>{X["intro"].format(areas=areas)}
{X["local"]}
<h2>{C["name"]} to {other_state}: estimated prices</h2>
{table(["Route", "Distance", "Transit", "Car (open)", "SUV (open)", "Car (enclosed)"], rows, "Estimated starting prices for running vehicles from our online pricing model. Your quote confirms the final price.")}
<p>See the full <a href="@/{main_route}/">{C["state"]} to {other_state} car shipping</a> guide for routes, seasonal pricing and registration tips.</p>
<h2>Who ships cars with us in {C["name"]}</h2><ul>{who}</ul>
<h2>Main roads our carriers use</h2><p>Carriers serving {C["name"]} rely on {C["hwy"]}. Addresses close to these corridors usually get the shortest pickup windows.</p>
</div><aside class="aside">{qform(f"{C['name']} car shipping quote", "All-in price · $0 to book", frm=f"{C['name']}, {C['st']}", heading_tag="p") if c not in ('miami', 'los-angeles', 'san-diego') else ''}
<div class="box"><h3>Routes from {C["name"]}</h3><ul>{"".join(f'<li><a href="@/{s}">{t}</a></li>' for s, t, d in pair_links)}<li><a href="@/{main_route}/">All {C["state"]} → {other_state}</a></li></ul></div>
<div class="box"><h3>Services</h3><ul><li><a href="@/open-auto-transport/">Open auto transport</a></li><li><a href="@/enclosed-auto-transport/">Enclosed auto transport</a></li><li><a href="@/door-to-door-car-shipping/">Door-to-door shipping</a></li><li><a href="@/expedited-car-shipping/">Expedited shipping</a></li></ul></div></aside></div></section>
<section class="sec sec-s"><div class="wrap"><div class="sec-head"><h2>Nearby {C["state"]} cities</h2></div>{linkgrid(neighbors + [(state_slug + "/", C["state"] + " car shipping", "All of " + C["state"])])}</div></section>'''
        page(slug=f'{c}-car-shipping', title=X['title'], desc=X['desc'], h1=X['h1'], body=hero_for(c, C, X) + body, faq=X['faq'],
             service=f'{C["name"]} car shipping', area={'@type': 'City', 'name': f'{C["name"]}, {C["st"]}'},
             crumbs=[('', 'Home'), (state_slug + '/', C['state']), (None, C['name'])], lcp=C['img'], og=C['img'], priority='0.7')
