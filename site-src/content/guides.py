from core import *
import re

GUIDES = {
 'how-to-ship-a-car-to-another-state': dict(
   img='how-to-ship-a-car-to-another-state', tag='Getting started',
   alt='A sedan being driven up the ramp of an open car carrier on a suburban street',
   card='How to ship a car to another state', blurb='The complete step-by-step checklist, from quote to keys — and the mistakes that cost people money.',
   title='How to Ship a Car to Another State: Step-by-Step Guide', h1='How to ship a car to another state',
   desc='A step-by-step guide to shipping your car to another state: getting quotes, booking, preparing the car, pickup, tracking and delivery inspection.',
   kw='how to ship my car to another state, ship car to another state, transport car to another state'),
 'open-vs-enclosed-car-transport': dict(
   img='open-vs-enclosed-car-transport', tag='Transport options',
   alt='An open car carrier loaded with cars parked beside an enclosed car trailer with a sports car inside',
   card='Open vs. enclosed car transport', blurb='Which one your car actually needs, what each costs and when enclosed is worth paying for.',
   title='Open vs. Enclosed Car Transport: Cost, Safety & Which to Choose', h1='Open vs. enclosed car transport: which one does your car need?',
   desc='Open or enclosed car shipping? Compare protection, price, availability and timing, and see which vehicles really need an enclosed trailer.',
   kw='open vs enclosed car transport, enclosed car shipping, open auto transport'),
 'how-to-prepare-your-car-for-shipping': dict(
   img='prepare-car-for-shipping', tag='Before pickup',
   alt='A person photographing the front bumper of a clean SUV with a phone before shipping',
   card='How to prepare your car for shipping', blurb='Wash it, photograph it, leave a quarter tank and remove toll tags — the day-before routine.',
   title='How to Prepare Your Car for Shipping: 12-Point Checklist', h1='How to prepare your car for shipping',
   desc='Get your car ready for auto transport with this 12-point checklist: cleaning, photos, fuel level, personal items, toll tags, keys and more.',
   kw='prepare car for shipping, car shipping checklist'),
 'how-long-does-car-shipping-take': dict(
   img='how-long-does-car-shipping-take', tag='Timing',
   alt='A loaded car carrier driving along a desert interstate at sunset',
   card='How long does car shipping take?', blurb='Pickup windows, transit days by distance and the five things that speed it up or slow it down.',
   title='How Long Does Car Shipping Take? Transit Times by Distance', h1='How long does car shipping take?',
   desc='Typical car shipping times by distance, how pickup windows work, and what speeds up or slows down auto transport — including coast-to-coast routes.',
   kw='how long does car shipping take, car shipping time'),
 'snowbird-car-shipping-florida': dict(
   img='snowbird-car-shipping-florida', tag='Seasonal',
   alt='An open car carrier loaded with vehicles on a Florida highway lined with palm trees',
   card='Snowbird season: shipping a car to Florida', blurb='When prices peak, when to book and how to save on fall and spring routes.',
   title='Snowbird Car Shipping to & from Florida: Prices and Timing', h1='Snowbird car shipping: moving your car to and from Florida',
   desc='Snowbird car shipping explained: when fall and spring prices peak, how far ahead to book, and how to save shipping a car to or from Florida.',
   kw='snowbird car shipping, ship car to florida'),
 'car-shipping-insurance': dict(
   img='car-shipping-insurance', tag='Insurance & safety',
   alt='Hands signing a vehicle inspection report on a clipboard on the hood of a car',
   card='Car shipping insurance, explained', blurb='Who covers what, how the bill of lading protects you and what to do if there is damage.',
   title='Car Shipping Insurance Explained: Who Covers Damage?', h1='Car shipping insurance: who covers your car in transit?',
   desc='How auto transport insurance works: carrier cargo coverage, your own policy, the bill of lading, and exactly what to do if your car arrives damaged.',
   kw='car shipping insurance, is my car insured during shipping'),
 'cheapest-way-to-ship-a-car': dict(
   img='cheapest-way-to-ship-a-car', tag='Pricing',
   alt='Car keys, a U.S. road map, a calculator and a toy car on a wooden table',
   card='The cheapest way to ship a car', blurb='Seven honest ways to lower your price — and the lowball quotes to walk away from.',
   title='Cheapest Way to Ship a Car: 7 Ways to Pay Less', h1='The cheapest way to ship a car (without regretting it)',
   desc='How to ship a car cheaply: flexible dates, open transport, off-season timing, terminal-friendly pickup and how to spot lowball quotes that cost more later.',
   kw='cheapest way to ship a car, cheap car shipping, cheap auto transport'),
 'ship-a-car-by-train-vs-truck': dict(
   img='ship-car-by-train-vs-truck', tag='Transport options',
   alt='An autorack freight train running beside a highway with a car carrier truck',
   card='Shipping a car by train vs. truck', blurb='When rail makes sense, why most people end up on a truck, and how the costs compare.',
   title='Ship a Car by Train vs. Truck: Cost, Speed & Convenience', h1='Shipping a car by train vs. truck',
   desc='Can you ship your car by train? Compare rail and truck car transport on cost, routes, door-to-door convenience and timing before you book.',
   kw='ship car by train, transport car by train, vehicle transport by train'),
 'how-to-choose-a-car-shipping-company': dict(
   img='choose-car-shipping-company', tag='Choosing a company',
   alt='A person comparing car shipping quotes on a laptop at a kitchen table',
   card='How to choose a car shipping company', blurb='Brokers vs. carriers, the FMCSA check that takes two minutes and the red flags in a quote.',
   title='How to Choose a Car Shipping Company: Broker vs. Carrier', h1='How to choose a car shipping company you can trust',
   desc='How to compare auto transport companies: broker vs. carrier, verifying USDOT and MC numbers, reading quotes and the red flags to avoid.',
   kw='best car shipping companies, auto transport companies, auto transport brokers'),
}

ORDER = list(GUIDES.keys())

def toc(body):
    heads = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', body)
    return '<div class="box toc"><h3>In this guide</h3><ol>' + ''.join(f'<li><a href="#{i}">{re.sub("<[^>]+>", "", t)}</a></li>' for i, t in heads) + '</ol></div>'

BODIES = {}
FAQS = {}
RELATED = {}

BODIES['how-to-ship-a-car-to-another-state'] = '''
<p>Shipping a car to another state sounds complicated the first time you do it, but the process is the same whether you are moving 300 miles or 3,000. You request a price, book a pickup window, hand the car to a driver after a joint inspection, and meet the truck at your new address. What separates a smooth shipment from a stressful one is mostly preparation: knowing what the price includes, what the paperwork means and what to do on pickup and delivery day.</p>
<p>This guide walks through every step in order, with the details most people only learn after their first shipment.</p>

<h2 id="options">Step 1: Decide how the car should travel</h2>
<p>Most interstate car shipments travel by truck on a multi-car carrier. You have two main choices:</p>
<ul>
<li><strong>Open transport</strong> — your car rides on an open two-level trailer with 7–10 other vehicles. It is the most common and most affordable way to ship a car, and it is what dealerships use to move new inventory.</li>
<li><strong>Enclosed transport</strong> — the car travels inside a covered trailer, shielded from weather and road debris. It costs more (roughly 40–60% on most routes) and is usually chosen for luxury, classic, exotic or freshly restored vehicles.</li>
</ul>
<p>If you are unsure, our <a href="@/guides/open-vs-enclosed-car-transport/">open vs. enclosed comparison</a> covers which cars genuinely benefit from a closed trailer. You can also ask for <a href="@/expedited-car-shipping/">expedited shipping</a> if you need a guaranteed early pickup.</p>

<h2 id="quote">Step 2: Get an accurate quote</h2>
<p>A car shipping quote is built from a handful of facts. Have them ready and your price will be accurate the first time:</p>
<ul>
<li>Pickup and delivery ZIP codes (not just the city — a rural ZIP can price differently than downtown)</li>
<li>Year, make and model, plus any modifications such as lift kits, oversized tires or roof racks</li>
<li>Whether the car runs, steers and brakes (non-running vehicles need a winch)</li>
<li>Your first available pickup date and how flexible you can be</li>
<li>Open or enclosed carrier</li>
</ul>
<p>Be careful with quotes that are far below everyone else's. In auto transport, a price that is too low often means no driver accepts the job, and the price "grows" a week later. Our <a href="@/car-shipping-cost/">car shipping cost guide</a> shows realistic ranges so you can sanity-check what you are offered.</p>

<h2 id="book">Step 3: Book and choose a pickup window</h2>
<p>Carriers plan routes several days ahead, so pickup is usually scheduled as a window rather than a single hour — typically one to five business days from your first available date. The more notice you give, the more likely you get the exact day you want. With Patmos you book with <strong>$0 down</strong>; nothing is charged until a carrier is assigned to your car.</p>
<div class="tip"><p><strong>Tip:</strong> book 1–2 weeks ahead in normal months and 2–3 weeks ahead during snowbird season (October–December heading south, March–May heading north).</p></div>

<h2 id="prepare">Step 4: Prepare the car</h2>
<p>The day before pickup, wash the car so the inspection can actually see the paint, take your own dated photos of every side, remove personal items and toll tags, and leave about a quarter tank of fuel. Our <a href="@/guides/how-to-prepare-your-car-for-shipping/">12-point preparation checklist</a> covers everything, including what to do with keys, alarms and convertible tops.</p>

<h2 id="pickup">Step 5: Pickup day and the bill of lading</h2>
<p>The driver will call ahead as they get close. Large carriers can be up to 80 feet long, so if your street is narrow, has low trees or bans commercial trucks, the driver may ask to meet at a nearby open lot. That is normal and keeps everyone safe.</p>
<p>Before loading, you and the driver walk around the car together and note every existing scratch or dent on the <strong>bill of lading (BOL)</strong>. Both of you sign it, and you keep a copy. The BOL is the single most important document in your shipment — it is the reference point for the delivery inspection and for any insurance claim.</p>

<h2 id="transit">Step 6: Transit and tracking</h2>
<p>Cross-country trips such as <a href="@/florida-to-california-car-shipping/">Florida to California</a> usually take about 6–9 days after pickup; shorter interstate moves take 2–5 days. Drivers are limited by federal hours-of-service rules, weather and the other stops on their load, so delivery dates are estimates. Your Patmos coordinator keeps you updated with GPS check-ins and text alerts.</p>

<h2 id="delivery">Step 7: Delivery inspection</h2>
<p>When the car arrives, inspect it before you sign — ideally in daylight. Compare it against the pickup notes and your own photos. If you find new damage, write it on the bill of lading <em>before</em> signing and photograph it with the driver present. Then pay any remaining balance as agreed (many carriers accept cash, certified check or Zelle at delivery) and drive away.</p>

<h2 id="paperwork">After delivery: registration in your new state</h2>
<p>Shipping the car is only half of an interstate move. Most states expect new residents to transfer their registration and driver's license within roughly 30 to 90 days, and some require a VIN inspection or emissions test. California, for example, requires out-of-state vehicles to pass a smog check before registration, while Florida requires a VIN verification for vehicles previously titled elsewhere. Check your new state's DMV website for the exact deadline.</p>

<h2 id="mistakes">Common mistakes to avoid</h2>
<ul>
<li>Choosing the lowest quote without asking whether it is a firm, all-in price</li>
<li>Leaving valuables or a full trunk of belongings in the car (they are not covered by cargo insurance)</li>
<li>Signing the delivery receipt before inspecting the car</li>
<li>Giving only a single fixed pickup day in peak season</li>
<li>Forgetting to remove toll transponders, which can be charged for every toll the truck passes</li>
</ul>
'''
FAQS['how-to-ship-a-car-to-another-state'] = [
 ('How do I ship my car to another state?', '<p>Request a quote with your pickup and delivery ZIP codes, vehicle and date, book a pickup window, prepare the car, sign the bill of lading at pickup, and inspect the car at delivery before signing off.</p>'),
 ('How much does it cost to ship a car to another state?', '<p>Most interstate shipments cost roughly $500–$1,000 for shorter routes and about $1,200–$2,000 for coast-to-coast open transport of a midsize car. See our <a href="@/car-shipping-cost/">cost guide</a> for examples.</p>'),
 ('Can I ship my car with stuff in it?', '<p>Carriers generally ask for an empty car, apart from standard equipment like a spare tire and jack. Personal items are not covered by cargo insurance and add weight, so pack them separately.</p>'),
 ('Do I need to be there for pickup and delivery?', '<p>Someone over 18 must be present to hand over the keys and sign the inspection report. It can be a friend or family member you authorize.</p>'),
]
RELATED['how-to-ship-a-car-to-another-state'] = ['how-to-prepare-your-car-for-shipping', 'how-long-does-car-shipping-take', 'car-shipping-insurance']

BODIES['open-vs-enclosed-car-transport'] = '''
<p>Every car shipping quote starts with one question: open or enclosed? The answer changes your price more than almost anything except distance, so it is worth understanding what you actually get for the difference.</p>

<h2 id="open">What is open car transport?</h2>
<p><a href="@/open-auto-transport/">Open auto transport</a> uses the double-deck trailers you see on every interstate. Cars are secured with wheel straps or chains on two levels, and the trailer has no walls or roof. A typical open carrier holds 7 to 10 vehicles, which is exactly why it is affordable: the cost of the truck, fuel and driver is shared across many customers.</p>
<p>Open transport is safe for the vast majority of vehicles. It is how manufacturers deliver brand-new cars to dealerships across the country. The trade-off is exposure: your car experiences the same weather and road conditions as it would if you drove it, minus the miles and wear.</p>

<h2 id="enclosed">What is enclosed car transport?</h2>
<p><a href="@/enclosed-auto-transport/">Enclosed auto transport</a> puts your car inside a fully covered trailer — either a hard-sided box or a heavy-duty soft-sided trailer. Enclosed carriers usually haul fewer cars (often 2 to 7), many use hydraulic lift gates instead of steep ramps, and drivers tend to specialize in high-value vehicles. Some offer soft tie-downs that strap the wheels rather than the frame.</p>

<h2 id="compare">Side-by-side comparison</h2>
''' + table(['', 'Open transport', 'Enclosed transport'], [
  ['Protection', 'Exposed to weather and road debris', 'Fully shielded from weather, dust and debris'],
  ['Typical price difference', 'Baseline', 'About 40–60% more on most routes'],
  ['Carrier availability', 'Very high — most trucks on the road', 'Lower — fewer trucks, may need more lead time'],
  ['Loading', 'Ramps; standard tie-downs', 'Often lift gates; soft straps available'],
  ['Best for', 'Daily drivers, SUVs, pickups, leases', 'Luxury, exotic, classic, show and low-clearance cars'],
], 'Price difference is an estimate based on typical cross-country quotes; your exact quote depends on route, vehicle and date.') + '''

<h2 id="cost">How much more does enclosed cost?</h2>
<p>On a coast-to-coast route like <a href="@/florida-to-california-car-shipping/">Florida to California</a>, a midsize sedan that costs around ''' + money(price(2730)) + ''' on an open carrier would typically run about ''' + money(price(2730, mode='enclosed')) + ''' enclosed. On shorter routes the percentage gap is similar, but the dollar difference is smaller. Season matters too: enclosed capacity is tight during snowbird season, so prices for both options rise from October to December on routes into Florida.</p>

<h2 id="who-needs">Which cars should go enclosed?</h2>
<ul>
<li><strong>Exotic and supercars</strong> — low ground clearance makes lift-gate loading and soft straps worth the cost.</li>
<li><strong>Classic and collector cars</strong> — original paint and chrome are hard to replace, and many owners' agreed-value policies expect enclosed transport.</li>
<li><strong>Newly restored or freshly painted cars</strong> — fresh paint is softer for weeks after it is applied.</li>
<li><strong>Convertibles with soft tops</strong> on very long routes, where sun and rain exposure add up.</li>
<li><strong>Cars headed to auctions or shows</strong> that need to arrive spotless.</li>
</ul>
<p>For a typical sedan, SUV, minivan or pickup, open transport is the sensible choice. A quick wash at delivery is usually all it needs.</p>

<h2 id="decide">A quick way to decide</h2>
<p>Ask yourself two questions. First: would a rock chip or a layer of road dust genuinely upset you or cost you money? Second: is the price difference a small fraction of the car's value? If you answer yes to both, enclosed is worth it. If not, save the money and choose open. Either way, the <a href="@/car-shipping-quote/">quote form</a> lets you compare both prices for your exact route.</p>
'''
FAQS['open-vs-enclosed-car-transport'] = [
 ('Is open car transport safe?', '<p>Yes. Open carriers move most cars in the U.S., including new cars for dealerships. Your car is secured on the trailer and covered by the carrier’s cargo insurance against damage caused during transport.</p>'),
 ('Is enclosed transport faster?', '<p>Not usually. Transit time depends on distance and the driver’s route. Because there are fewer enclosed trucks, pickup can sometimes take a little longer to schedule.</p>'),
 ('Can I ship a regular car enclosed?', '<p>Absolutely. Any vehicle can ship enclosed if you prefer the extra protection; you simply pay the enclosed rate.</p>'),
]
RELATED['open-vs-enclosed-car-transport'] = ['car-shipping-insurance', 'cheapest-way-to-ship-a-car', 'how-to-choose-a-car-shipping-company']

BODIES['how-to-prepare-your-car-for-shipping'] = '''
<p>Fifteen minutes of preparation the day before pickup makes the inspection faster, protects you if anything goes wrong and avoids surprise fees. Here is the checklist our coordinators send to every customer.</p>

<h2 id="checklist">The 12-point checklist</h2>
<ol>
<li><strong>Wash the car.</strong> Dirt hides scratches. A clean car means the pickup inspection records its true condition, which protects you at delivery.</li>
<li><strong>Take dated photos and a video.</strong> Photograph all four sides, the roof, the bumpers, each wheel and the odometer, in good light. Keep the files until well after delivery.</li>
<li><strong>Remove personal items.</strong> Cargo insurance does not cover belongings, and loose items can shift. Leave the spare tire, jack and any child seats that are installed only if your coordinator agrees.</li>
<li><strong>Leave about a quarter tank.</strong> Enough to load, unload and drive to a gas station — but not a full tank, which adds weight.</li>
<li><strong>Remove toll tags and parking passes.</strong> E-ZPass, SunPass, FasTrak and similar transponders can be charged for every toll plaza the truck passes.</li>
<li><strong>Disable or note the alarm.</strong> Tell the driver how to turn it off. An alarm that goes off at 2 a.m. at a truck stop helps nobody.</li>
<li><strong>Check for leaks.</strong> Carriers may refuse a car leaking fluid onto vehicles below it. Fix active leaks or tell your coordinator in advance.</li>
<li><strong>Check tire pressure and battery.</strong> The car will be driven on and off the trailer, so it needs inflated tires and a charged battery.</li>
<li><strong>Secure or remove loose parts.</strong> Fold mirrors, retract antennas, remove bike and roof racks, and make sure spoilers and body kits are firmly attached.</li>
<li><strong>Close convertible tops securely</strong> and check for tears that could worsen at highway speed.</li>
<li><strong>Prepare one set of keys.</strong> The driver needs the ignition key and any keys for the trunk, gas cap or locking wheel nuts.</li>
<li><strong>Tell us about modifications.</strong> Lifted trucks, lowered cars, oversized tires and roof cargo boxes affect which trailer space fits your vehicle.</li>
</ol>

<h2 id="ev">Extra steps for electric vehicles</h2>
<p>Charge an EV to roughly 30–50%, not 100%. That leaves enough range to load and unload without adding unnecessary weight. Turn off features that wake the car repeatedly, such as Tesla Sentry Mode, which can drain the battery in transit. Leave the key card or fob plus any instructions for transport or tow mode.</p>

<h2 id="classic">Extra steps for classic and non-running cars</h2>
<p>For classics, note any parts that are fragile or hard to replace and consider <a href="@/enclosed-auto-transport/">enclosed transport</a>. For non-running cars, confirm that the wheels roll, the car steers and the brakes work — inoperable vehicles need a carrier with a winch, which must be arranged ahead of time.</p>

<h2 id="paperwork">Documents to have ready</h2>
<p>You generally do not need to hand over the title or registration for domestic shipping. Have your booking confirmation, a photo ID and the contact details of whoever will meet the truck at the other end. If someone else is releasing or receiving the car, let your coordinator know their name and phone number.</p>

<h2 id="pickup-day">On pickup day</h2>
<p>Be reachable by phone, walk around the car with the driver and make sure every existing mark is on the bill of lading before you sign. Ask for a copy — paper or digital. Then read <a href="@/guides/car-shipping-insurance/">what the bill of lading means for insurance</a> so you know exactly what to check at delivery.</p>
'''
FAQS['how-to-prepare-your-car-for-shipping'] = [
 ('How much gas should I leave in my car for shipping?', '<p>About a quarter tank. It is enough to drive the car on and off the trailer and to the nearest gas station at delivery.</p>'),
 ('Should I wash my car before shipping it?', '<p>Yes. A clean car allows an accurate inspection, which is your best protection if a damage question comes up at delivery.</p>'),
 ('Can I leave things in the trunk?', '<p>It is best to ship the car empty. Personal belongings are not covered by the carrier’s cargo insurance.</p>'),
]
RELATED['how-to-prepare-your-car-for-shipping'] = ['how-to-ship-a-car-to-another-state', 'car-shipping-insurance', 'how-long-does-car-shipping-take']

BODIES['how-long-does-car-shipping-take'] = '''
<p>Car shipping time has two parts: the <strong>pickup window</strong> (how long until a truck arrives for your car) and <strong>transit time</strong> (how long the car spends on the road). Knowing both helps you plan flights, rentals and move-in dates.</p>

<h2 id="table">Typical transit times by distance</h2>
''' + table(['Distance', 'Typical transit after pickup', 'Example routes'], [
  ['Under 500 miles', '1–3 days', 'Miami to Orlando, Los Angeles to San Francisco'],
  ['500–1,000 miles', '2–4 days', 'Miami to Atlanta, San Diego to Phoenix'],
  ['1,000–1,500 miles', '3–5 days', 'Orlando to Dallas'],
  ['1,500–2,200 miles', '4–7 days', 'Tampa to Denver'],
  ['2,200+ miles (coast to coast)', '6–9 days', '<a href="@/miami-to-los-angeles-car-shipping/">Miami to Los Angeles</a>, <a href="@/sacramento-to-jacksonville-car-shipping/">Sacramento to Jacksonville</a>'],
], 'Estimates based on typical carrier schedules. Weather, other stops on the load and hours-of-service limits can change actual times.') + '''

<h2 id="pickup">How the pickup window works</h2>
<p>Most carriers schedule pickups as a window of one to five business days from your first available date. A truck is filling 7–10 spots along a route, so your car has to fit the driver's plan. Booking early, being flexible by a day or two and living near a major highway all shorten the wait. If you need a fixed early date, <a href="@/expedited-car-shipping/">expedited shipping</a> prioritizes your car for a higher price.</p>

<h2 id="why">Why coast-to-coast takes about a week</h2>
<p>A Florida to California trip is roughly 2,400–2,800 miles depending on the cities. Federal hours-of-service rules limit truck drivers to 11 hours of driving within a 14-hour window, followed by a mandatory rest period. With loading and unloading other cars along the way, a realistic pace is 400–500 miles a day. That is why cross-country car shipping usually takes 6–9 days after pickup, not three.</p>

<h2 id="factors">Five things that change your timeline</h2>
<ol>
<li><strong>Route popularity.</strong> Busy interstate corridors like I-10 and I-75 have more trucks, so pickups happen faster.</li>
<li><strong>Season.</strong> Snowbird peaks and summer moving season fill trucks quickly; book earlier.</li>
<li><strong>Location.</strong> Rural and mountain addresses can add a day or two for the detour.</li>
<li><strong>Vehicle type.</strong> Oversized, lifted or non-running vehicles need specific trailer space.</li>
<li><strong>Weather.</strong> Hurricanes in the Southeast and winter storms across the Southwest mountains can pause trucks for safety.</li>
</ol>

<h2 id="plan">How to plan around it</h2>
<p>If you are flying to your new home, schedule pickup a few days before you leave and plan for the car to arrive a week or so after you land on a coast-to-coast move. Many people book a short rental car for the gap. Your coordinator will share an estimated delivery window and update it as the driver progresses.</p>
'''
FAQS['how-long-does-car-shipping-take'] = [
 ('How long does it take to ship a car across the country?', '<p>Usually 6–9 days after pickup for coast-to-coast routes such as Florida to California, plus a pickup window of about 1–5 business days.</p>'),
 ('Can I get a guaranteed delivery date?', '<p>Delivery dates are estimates because of traffic, weather and federal driving limits. Expedited service can lock in a pickup date and shorten waiting time.</p>'),
 ('What is the fastest way to ship a car?', '<p>Expedited truck transport with a flexible-but-early pickup date. For very short distances, some customers choose a dedicated single-car hauler.</p>'),
]
RELATED['how-long-does-car-shipping-take'] = ['how-to-ship-a-car-to-another-state', 'snowbird-car-shipping-florida', 'cheapest-way-to-ship-a-car']

BODIES['snowbird-car-shipping-florida'] = '''
<p>Every fall, hundreds of thousands of seasonal residents head to Florida for the winter, and every spring they head home. Many of them ship their cars instead of driving 1,000 miles or more. That seasonal wave is predictable — and if you understand it, you can save real money.</p>

<h2 id="season">When is snowbird season?</h2>
<ul>
<li><strong>Heading south (into Florida):</strong> demand climbs in October, peaks in November and stays high through December.</li>
<li><strong>Heading north (out of Florida):</strong> demand rises in March, peaks in April and continues into May.</li>
</ul>
<p>During those windows, trucks into Florida fill up fast in the fall and trucks leaving Florida fill up fast in the spring. Prices rise and pickup windows stretch. On the opposite direction, trucks often have spare space, which can mean lower prices.</p>

<h2 id="prices">How much do snowbird prices change?</h2>
<p>Based on the seasonal pattern our price estimates use, shipping into Florida in November can cost roughly 20–30% more than the same route in spring. Leaving Florida in April shows the same pattern in reverse. Shipping a few weeks before or after the peak is the single easiest way to save.</p>

<h2 id="book">How far ahead to book</h2>
<p>For peak weeks, book 2–3 weeks in advance. Outside peak, 1–2 weeks is usually enough. Give your coordinator a pickup window rather than a single day — snowbird trucks run full, and flexibility gets you on the right one.</p>

<h2 id="popular">Popular snowbird destinations and routes</h2>
<p>Florida's snowbird hubs include Naples, Fort Myers, Sarasota, Tampa–St. Petersburg, Orlando and The Villages, Palm Beach and Miami. The heaviest lanes run from the Northeast and Midwest down I-95 and I-75, but west-coast snowbirds use the I-10 corridor too — see our <a href="@/california-to-florida-car-shipping/">California to Florida</a> page for that lane.</p>
<p>Shipping into a specific Florida city? See <a href="@/miami-car-shipping/">Miami</a>, <a href="@/tampa-car-shipping/">Tampa</a>, <a href="@/orlando-car-shipping/">Orlando</a> or <a href="@/jacksonville-car-shipping/">Jacksonville</a>.</p>

<h2 id="tips">Snowbird shipping tips</h2>
<ul>
<li>Gated communities and condo garages often restrict large trucks — ask your HOA where a carrier can stop, and share that with your coordinator.</li>
<li>If you leave a car in Florida over the summer, consider a battery tender and check your insurance for storage coverage.</li>
<li>Hurricane season runs June 1 to November 30. Fall shipments can be delayed briefly by storms; build a cushion into your plans.</li>
<li>Book the return trip early — spring pickup slots go quickly.</li>
</ul>
'''
FAQS['snowbird-car-shipping-florida'] = [
 ('When is the cheapest time to ship a car to Florida?', '<p>Generally late spring and summer, when demand into Florida is lowest. Prices into Florida are highest from October through December.</p>'),
 ('How far in advance should snowbirds book car shipping?', '<p>Two to three weeks ahead for peak weeks, and one to two weeks otherwise.</p>'),
 ('Can I ship my car to Florida and fly down?', '<p>Yes — that is the most common snowbird plan. Schedule pickup a few days before your flight so the car arrives soon after you do.</p>'),
]
RELATED['snowbird-car-shipping-florida'] = ['how-long-does-car-shipping-take', 'cheapest-way-to-ship-a-car', 'how-to-prepare-your-car-for-shipping']

BODIES['car-shipping-insurance'] = '''
<p>"Is my car insured while it's being shipped?" is one of the first questions people ask — and the honest answer has a few layers. Here is how coverage works in auto transport and what you should do to stay protected.</p>

<h2 id="carrier">Carrier cargo insurance</h2>
<p>Licensed motor carriers that haul vehicles for hire carry cargo insurance that covers damage caused by the carrier during transport — for example, damage during loading or a strap failure. Coverage limits vary by carrier and trailer type; enclosed carriers often carry higher limits. Before your car is loaded, you can ask for the carrier's certificate of insurance to confirm it is current.</p>
<p>Patmos only assigns shipments to carriers with active operating authority and cargo insurance that we have checked. You can verify any carrier yourself in the FMCSA's public database using its USDOT number — see <a href="@/guides/how-to-choose-a-car-shipping-company/">how to vet a shipping company</a>.</p>

<h2 id="own">Your own auto insurance</h2>
<p>Your personal policy usually stays in force while the car is shipped, and comprehensive coverage may apply to events outside the carrier's responsibility, such as some weather or theft scenarios. Policies differ, so a two-minute call to your insurer before pickup is worth it. Do not cancel your policy just because the car is on a truck.</p>

<h2 id="not-covered">What is usually not covered</h2>
<ul>
<li>Personal items left inside the car</li>
<li>Pre-existing damage recorded on the bill of lading</li>
<li>Mechanical or electrical failures not caused by the carrier</li>
<li>Damage not noted at delivery before you sign the receipt</li>
</ul>

<h2 id="bol">Why the bill of lading matters</h2>
<p>The bill of lading (BOL) is both your receipt and your inspection report. At pickup it records the car's existing condition; at delivery it is where you note anything new. If damage is not written on the BOL at delivery, it becomes very hard to prove it happened in transit. That is why we recommend your own dated photos too, as described in our <a href="@/guides/how-to-prepare-your-car-for-shipping/">preparation checklist</a>.</p>

<h2 id="claim">What to do if your car arrives damaged</h2>
<ol>
<li>Inspect the car fully before signing, using a flashlight if it is dark.</li>
<li>Write every new mark on the bill of lading and have the driver acknowledge it.</li>
<li>Take clear photos and video with the driver present.</li>
<li>Contact your Patmos coordinator the same day — we help you open the claim with the carrier's insurer and gather the documents.</li>
<li>Get a repair estimate from a reputable body shop.</li>
</ol>
<p>Claims are rare, and most shipments arrive exactly as they left. But knowing the process takes the anxiety out of delivery day.</p>
'''
FAQS['car-shipping-insurance'] = [
 ('Is my car insured during shipping?', '<p>The carrier’s cargo insurance covers damage the carrier causes in transit. Your own auto policy usually stays active too. Ask your insurer how your coverage applies.</p>'),
 ('Do I need extra insurance to ship my car?', '<p>Most people do not. Owners of high-value or classic cars sometimes add agreed-value coverage or choose enclosed transport with higher carrier limits.</p>'),
 ('Who pays if the carrier damages my car?', '<p>Damage the carrier causes is claimed against the carrier’s cargo insurance, provided it is noted on the bill of lading at delivery.</p>'),
]
RELATED['car-shipping-insurance'] = ['how-to-choose-a-car-shipping-company', 'how-to-prepare-your-car-for-shipping', 'open-vs-enclosed-car-transport']

BODIES['cheapest-way-to-ship-a-car'] = '''
<p>Everyone wants the cheapest car shipping quote. The trick is lowering the real price — the one you actually pay on delivery day — rather than chasing the lowest number on a website. These seven tactics genuinely reduce cost.</p>

<h2 id="tactics">7 ways to pay less</h2>
<h3>1. Choose open transport</h3>
<p><a href="@/open-auto-transport/">Open carriers</a> share the cost of the truck across 7–10 cars. For a typical vehicle, it is 30–40% cheaper than enclosed with very little practical difference.</p>
<h3>2. Be flexible on dates</h3>
<p>A pickup window of several days lets the coordinator match your car to a truck already running your route. A fixed same-day pickup is the most expensive way to ship.</p>
<h3>3. Ship outside peak season</h3>
<p>Prices into Florida peak October–December and out of Florida March–May. Summer moving season also raises prices nationwide. Moving your date by a few weeks can save 20% or more — see our <a href="@/guides/snowbird-car-shipping-florida/">snowbird timing guide</a>.</p>
<h3>4. Meet near a major highway</h3>
<p>Carriers price detours. If you live far off the interstate or on a street trucks cannot enter, meeting at a large parking lot near the highway can lower the price and speed up pickup.</p>
<h3>5. Book ahead</h3>
<p>Last-minute bookings compete for the remaining space on trucks. One to two weeks of notice gives you the best rates.</p>
<h3>6. Ship a running, unmodified car</h3>
<p>Non-running vehicles need a winch, and lifted or oversized vehicles take extra space. Both add cost.</p>
<h3>7. Compare all-in prices, not teaser prices</h3>
<p>Ask every company: is this the final price, including fuel and insurance? Is there a deposit, and when is it charged? The <a href="@/car-shipping-cost/">cost guide</a> shows realistic ranges by route.</p>

<h2 id="lowball">Beware of lowball quotes</h2>
<p>Auto transport is a marketplace: brokers post jobs and carriers accept the ones that pay enough. A quote far below market will often sit unaccepted for days, and then you are asked to pay more — after you have already planned around a date. A fair price that gets picked up quickly is cheaper than a "cheap" price that never moves.</p>

<h2 id="alternatives">What about driving it yourself or rail?</h2>
<p>Driving a car coast to coast costs fuel, 4–5 nights of hotels, meals, a week of your time and 2,500+ miles of wear. When you add it up, professional shipping is often similar in cost and far less hassle. Rail transport exists only on limited routes and usually requires terminal drop-off — our <a href="@/guides/ship-a-car-by-train-vs-truck/">train vs. truck guide</a> compares them honestly.</p>
'''
FAQS['cheapest-way-to-ship-a-car'] = [
 ('What is the cheapest way to ship a car?', '<p>Open truck transport with a flexible pickup window, booked one to two weeks ahead and outside peak season.</p>'),
 ('Is it cheaper to drive or ship a car across the country?', '<p>Once you add fuel, hotels, meals and time off work, shipping is often similar in cost to driving for coast-to-coast moves, without the wear on your car.</p>'),
 ('Why are some car shipping quotes so cheap?', '<p>Very low quotes are often below what carriers will accept. They can lead to long delays or a higher price later. Always ask whether a quote is all-in and firm.</p>'),
]
RELATED['cheapest-way-to-ship-a-car'] = ['open-vs-enclosed-car-transport', 'snowbird-car-shipping-florida', 'how-to-choose-a-car-shipping-company']

BODIES['ship-a-car-by-train-vs-truck'] = '''
<p>"Can I just put my car on a train?" It is a fair question — rail moves huge numbers of new vehicles from factories and ports. For individual car owners, though, the options are narrower than most people expect.</p>

<h2 id="rail">How car shipping by train works</h2>
<p>For private customers in the U.S., the best-known rail option is Amtrak's Auto Train, which runs a single route between Lorton, Virginia (near Washington, D.C.) and Sanford, Florida (near Orlando). You travel on the same train as your car and must drop it off and pick it up at those two stations. Freight railroads also move cars in autorack rail cars, but they mainly serve manufacturers and dealers, not individuals.</p>

<h2 id="truck">How truck transport works</h2>
<p>Truck carriers reach virtually any address in the continental U.S. Your car is picked up at or near your home and delivered to or near your destination. That is why truck transport handles the vast majority of private vehicle moves — including every route we serve between <a href="@/florida-car-shipping/">Florida</a> and <a href="@/california-car-shipping/">California</a>.</p>

<h2 id="compare">Train vs. truck at a glance</h2>
''' + table(['', 'Train (Auto Train)', 'Truck (open or enclosed)'], [
  ['Routes', 'One route: Virginia ⇄ central Florida', 'Anywhere in the continental U.S.'],
  ['Pickup / delivery', 'Station to station only', 'Door to door or nearby meeting point'],
  ['Do you travel too?', 'Yes, you ride the same train', 'No, you travel separately'],
  ['Timing', 'Fixed overnight schedule', 'Pickup window, then 1–9 days transit'],
  ['Best for', 'East-coast snowbirds driving to Florida anyway', 'Moves, purchases, cross-country and one-way trips'],
]) + '''

<h2 id="cost">Which costs less?</h2>
<p>Rail can look competitive on its one route, especially for two travelers who would otherwise drive. But you still have to drive to the station, and for any trip that is not Virginia–Florida, rail simply is not available to private customers. For a cross-country route such as <a href="@/florida-to-california-car-shipping/">Florida to California</a>, truck transport is the practical option, with open carriers being the most economical.</p>

<h2 id="verdict">The bottom line</h2>
<p>If you are an East Coast snowbird going to the Orlando area and want to travel with your car, the Auto Train is worth a look. For everyone else — and for every West Coast route — a truck is faster to arrange, reaches your door and costs less overall. <a href="@/car-shipping-quote/">Get a truck quote</a> to compare.</p>
'''
FAQS['ship-a-car-by-train-vs-truck'] = [
 ('Can I ship my car by train without riding along?', '<p>For private customers, rail options generally require you to travel with the car on the Auto Train. Freight rail mostly serves manufacturers and dealers.</p>'),
 ('Is shipping a car by train cheaper than by truck?', '<p>Only on the single Virginia–Florida Auto Train route, and only in some situations. On other routes, truck transport is the available and more economical choice.</p>'),
]
RELATED['ship-a-car-by-train-vs-truck'] = ['cheapest-way-to-ship-a-car', 'how-to-ship-a-car-to-another-state', 'snowbird-car-shipping-florida']

BODIES['how-to-choose-a-car-shipping-company'] = '''
<p>Search for "car shipping companies" and you will find hundreds of names offering prices that differ by hundreds of dollars. A few minutes of checking separates the professionals from the rest.</p>

<h2 id="broker-carrier">Broker vs. carrier: what's the difference?</h2>
<p>A <strong>carrier</strong> owns trucks and physically moves cars. A <strong>broker</strong> arranges the shipment: it takes your booking, finds a vetted carrier running your route, and coordinates pickup, tracking and delivery. Most carriers are small fleets that focus on driving, not customer service, so the majority of private shipments in the U.S. are arranged through brokers.</p>
<p>Neither is automatically better. A good broker gives you access to thousands of trucks and a single point of contact; a carrier can be a good fit if it happens to run your exact route on your dates. What matters is honesty about which one you are dealing with and who will actually haul your car.</p>

<h2 id="verify">Verify the company in two minutes</h2>
<p>Every interstate auto transport company — broker or carrier — must be registered with the Federal Motor Carrier Safety Administration (FMCSA). Ask for the company's USDOT and MC numbers and look them up on the FMCSA's public website. Check that:</p>
<ul>
<li>The operating status is <em>authorized</em> (active), not inactive or revoked</li>
<li>The name matches the company you are talking to</li>
<li>For brokers, a broker authority is listed; for carriers, insurance is on file</li>
</ul>

<h2 id="quote">How to read a quote</h2>
<ul>
<li><strong>Is the price all-in?</strong> It should include fuel, tolls and insurance.</li>
<li><strong>When do you pay?</strong> Be cautious with large upfront deposits charged before a carrier is assigned. At Patmos you pay $0 to book.</li>
<li><strong>What is the pickup window?</strong> A realistic company tells you it is a window, not a promise of an exact hour.</li>
<li><strong>Open or enclosed, and is it door to door?</strong></li>
</ul>

<h2 id="red-flags">Red flags</h2>
<ul>
<li>A price far below every other quote</li>
<li>Pressure to pay a large non-refundable deposit immediately</li>
<li>No USDOT or MC number, or numbers that don't match the company name</li>
<li>Guaranteed exact delivery dates on cross-country routes</li>
<li>No written confirmation of what you are paying for</li>
</ul>

<h2 id="reviews">Using reviews well</h2>
<p>Read recent reviews on independent platforms and look for patterns: price increases after booking, communication gaps, damage claims and how they were resolved. One negative review is normal; the same complaint ten times is a pattern.</p>

<h2 id="patmos">How Patmos works</h2>
<p>We price your route up front, book with $0 down, assign your car only to carriers with active authority and cargo insurance we have checked, and give you one coordinator from quote to keys. Learn more <a href="@/about/">about Patmos</a> or <a href="@/how-it-works/">how our process works</a>.</p>
'''
FAQS['how-to-choose-a-car-shipping-company'] = [
 ('Should I use a broker or a carrier to ship my car?', '<p>Either can work. Brokers offer wider truck access and coordination; carriers suit you when they run your exact route and dates. Verify either one with the FMCSA.</p>'),
 ('How do I check if a car shipping company is legit?', '<p>Ask for its USDOT and MC numbers and look them up on the FMCSA website. The status should be authorized and the name should match.</p>'),
 ('Should I pay a deposit to book car shipping?', '<p>Be cautious with large upfront deposits. Many reputable companies, including Patmos, charge nothing until a carrier is assigned.</p>'),
]
RELATED['how-to-choose-a-car-shipping-company'] = ['car-shipping-insurance', 'cheapest-way-to-ship-a-car', 'how-to-ship-a-car-to-another-state']

EXTRA = {
'snowbird-car-shipping-florida': """
<h2 id="drive-or-ship">Should snowbirds drive or ship?</h2>
<p>Driving from the Northeast or Midwest to Florida usually takes two to three days each way. That is two hotel nights, meals, fuel and roughly 1,200–1,500 miles of wear — twice a year. Many seasonal residents find that shipping the car and flying is similar in total cost, far less tiring and much safer for older drivers. Couples with two cars often drive one and ship the other.</p>
<h2 id="leaving">Leaving your car in Florida for the summer?</h2>
<ul><li>Connect a battery tender or disconnect the battery if the car will sit for months.</li>
<li>Inflate tires to the upper end of the recommended range to reduce flat spots.</li>
<li>Use a breathable car cover; Florida humidity can trap moisture under plastic covers.</li>
<li>Check that your insurance covers a stored vehicle, and consider hurricane protection for garages.</li>
<li>When you return, have the brakes and A/C checked before the first long drive.</li></ul>
<h2 id="west">Snowbirds from the West Coast</h2>
<p>Not every snowbird comes from New York or Ohio. Retirees from California and the Southwest increasingly winter in Florida too, and the I-10 corridor carries their cars both ways. Prices on our <a href="@/california-to-florida-car-shipping/">California to Florida</a> lane follow the same fall peak, and the <a href="@/florida-to-california-car-shipping/">return trip</a> peaks in spring.</p>
""",
'ship-a-car-by-train-vs-truck': """
<h2 id="freight">Why you usually can't book freight rail</h2>
<p>Freight railroads move vehicles in large blocks for automakers, importers and big fleets. Cars are loaded at rail yards and ports, often hundreds at a time, and then taken by truck for the "last mile" to dealerships. A private customer shipping one car simply does not fit that system, which is why truck carriers handle almost all personal vehicle moves.</p>
<h2 id="hidden-costs">The hidden costs of rail</h2>
<ul><li>Driving to and from the departure and arrival stations, which may be hundreds of miles from your home</li>
<li>Passenger fares for everyone traveling with the car</li>
<li>Fixed departure schedules that may not match your move</li>
<li>Vehicle size limits for oversized trucks and modified vehicles</li></ul>
<h2 id="when-truck">When a truck is clearly better</h2>
<p>A truck is better whenever you are moving one-way across the country, buying a car in another state, sending a car to family or a student, or shipping to anywhere other than the Virginia–Florida corridor. With door-to-door service, the truck also saves the two extra drives a rail trip requires. See our <a href="@/cross-country-car-shipping/">cross-country car shipping</a> page for coast-to-coast prices.</p>
""",
'cheapest-way-to-ship-a-car': """
<h2 id="examples">What "cheap" looks like on real routes</h2>
<p>Here are estimated starting prices for a midsize car on an open carrier with a flexible pickup window — the cheapest realistic way to ship:</p>
""" + table(['Route', 'Distance', 'Open (flexible dates)'], [['Miami → Orlando', '~235 mi', '<b>' + money(price(235)) + '</b>'], ['Orlando → Atlanta', '~440 mi', '<b>' + money(price(440)) + '</b>'], ['Miami → New York', '~1,280 mi', '<b>' + money(price(1280)) + '</b>'], ['<a href="@/orlando-to-san-diego-car-shipping/">Orlando → San Diego</a>', '~2,350 mi', '<b>' + money(price(2350)) + '</b>'], ['<a href="@/miami-to-los-angeles-car-shipping/">Miami → Los Angeles</a>', '~2,730 mi', '<b>' + money(price(2730)) + '</b>']], 'Estimates from our pricing model; season and exact ZIP codes change the final price.') + """
<h2 id="dont-cut">Where not to cut corners</h2>
<p>Saving $100 is not worth it if it means an uninsured carrier, a broken pickup promise or a damage claim with no documentation. Always confirm the carrier has active operating authority and cargo insurance, and never skip the signed inspection at pickup and delivery.</p>
""",
'how-long-does-car-shipping-take': """
<h2 id="season">Pickup times by season</h2>
""" + table(['Season', 'Typical pickup window', 'Tip'], [['Winter (Jan–Feb)', '1–4 business days', 'Mountain storms can affect northern routes'], ['Spring (Mar–May)', '2–6 days leaving Florida', 'Book 2–3 weeks ahead out of Florida'], ['Summer (Jun–Aug)', '2–5 days', 'Moving season; hurricanes possible in the Southeast'], ['Fall (Sep–Dec)', '2–6 days into Florida', 'Book 2–3 weeks ahead into Florida']]) + """
<h2 id="track">How you know where your car is</h2>
<p>Your coordinator shares updates at pickup, in transit and before delivery, and the driver calls ahead on both ends. If a delay happens — a breakdown, weather or a slow stop earlier on the load — you hear about it from us, not by waiting on hold.</p>
""",
'car-shipping-insurance': """
<h2 id="ask">Questions to ask before you book</h2>
<ul><li>Will the carrier assigned to my car have active cargo insurance, and can I see the certificate?</li>
<li>What is the coverage limit, and is there a deductible?</li>
<li>How do I report damage, and who helps me with the claim?</li>
<li>Is enclosed transport recommended for my car’s value?</li></ul>
<h2 id="timeline">What a damage claim looks like</h2>
<p>A typical claim follows a simple path: damage noted on the bill of lading at delivery, photos and a repair estimate gathered within a few days, a claim submitted to the carrier’s insurer, and a review by the insurer. Clear pickup and delivery documentation is what makes this process quick. Without a note on the bill of lading, most claims are denied.</p>
""",
'how-to-choose-a-car-shipping-company': """
<h2 id="phone">Questions to ask on the phone</h2>
<ol><li>Are you a broker or a carrier, and what are your USDOT and MC numbers?</li>
<li>Is this price all-in, and will it be written in my order?</li>
<li>When do I pay, and how much is due before pickup?</li>
<li>What happens if no carrier picks up my car in the expected window?</li>
<li>Who will be my contact during transit?</li>
<li>How are damage claims handled?</li></ol>
<p>A trustworthy company answers all six clearly and puts the important parts in writing.</p>
<h2 id="best">What "best car shipping company" really means</h2>
<p>Rankings of the "best auto transport companies" change constantly and are often paid placements. For you, the best company is the one that gives you an honest price for your route, gets a qualified carrier to your door on time and answers the phone when you call. Compare two or three quotes, verify each company with the FMCSA, and choose the one that is clearest about what you are paying for.</p>
""",
}

def build():
    # hub
    cards = guide_cards(ORDER)
    body = f'''<section class="hero h-guide"><div class="wrap">{crumbs_html([("", "Home"), (None, "Guides")])}
<span class="kicker">Car shipping guides</span><h1 style="margin-top:14px">Car shipping guides: <span class="hlb">straight answers</span> before you book</h1>
<p class="lead">Practical, plain-English guides written by our route specialists — how pricing works, how long shipping takes, how to prepare your car and how to choose a company you can trust.</p></div></section>
<section class="sec" style="padding-top:30px"><div class="wrap">{cards}</div></section>
<section class="sec sec-s"><div class="wrap"><div class="sec-head"><h2>Popular pages</h2><p>Ready to price a route? Start here.</p></div>
{linkgrid([("car-shipping-cost/", "Car shipping cost", "Price factors and route examples"), ("florida-to-california-car-shipping/", "Florida to California", "Our core lane"), ("california-to-florida-car-shipping/", "California to Florida", "West coast to Florida"), ("open-auto-transport/", "Open auto transport", "Most affordable"), ("enclosed-auto-transport/", "Enclosed auto transport", "Maximum protection"), ("car-shipping-quote/", "Get a free quote", "$0 to book")])}</div></section>'''
    page(slug='guides', title='Car Shipping Guides & Auto Transport Tips | Patmos',
         desc='Plain-English car shipping guides: costs, transit times, open vs. enclosed, insurance, preparing your car and choosing an auto transport company.',
         h1='Car shipping guides', body=body, crumbs=[('', 'Home'), (None, 'Guides')], priority='0.6', og='how-to-ship-a-car-to-another-state')
    for s in ORDER:
        g = GUIDES[s]
        b = BODIES[s] + EXTRA.get(s, '')
        rel_cards = guide_cards(RELATED[s])
        aside = toc(b) + f'''<div class="box" style="background:var(--navy);color:#fff"><h3 style="color:#fff">Price your route</h3><p style="font-size:15px;color:#C9D8EA">All-in price in about a minute. $0 to book.</p><a class="btn btn-o" style="width:100%" href="@/car-shipping-quote/">Get a free quote</a><p style="margin:12px 0 0;font-size:15px"><a href="tel:{TEL}" style="color:#fff;font-weight:800">{PHONE}</a></p></div>
<div class="box"><h3>Popular routes</h3><ul><li><a href="@/florida-to-california-car-shipping/">Florida to California</a></li><li><a href="@/california-to-florida-car-shipping/">California to Florida</a></li><li><a href="@/miami-to-los-angeles-car-shipping/">Miami to Los Angeles</a></li><li><a href="@/los-angeles-to-miami-car-shipping/">Los Angeles to Miami</a></li></ul></div>'''
        body = f'''<section class="hero h-guide"><div class="wrap narrow" style="max-width:980px">{crumbs_html([("", "Home"), ("guides/", "Guides"), (None, g["card"])])}
<span class="kicker">{g["tag"]}</span><h1 style="margin-top:14px">{g["h1"]}</h1>
<div class="meta"><span>By the Patmos route team</span><span>Updated {TODAY}</span><span>{max(4, len(re.sub("<[^>]+>", " ", b).split()) // 220)} min read</span></div>
<div class="cover">{img(g["img"], g["alt"], eager=True, sizes="(max-width:1000px) 100vw, 980px")}</div></div></section>
<section class="sec" style="padding-top:40px"><div class="wrap layout"><article class="prose">{b}</article><aside class="aside">{aside}</aside></div></section>
<section class="sec sec-s"><div class="wrap"><div class="sec-head"><h2>Keep reading</h2></div>{rel_cards}</div></section>'''
        page(slug='guides/' + s, title=g['title'], desc=g['desc'], h1=g['h1'], body=body, faq=FAQS[s],
             crumbs=[('', 'Home'), ('guides/', 'Guides'), (None, g['card'])], lcp=g['img'], og=g['img'], priority='0.6',
             article={'headline': g['h1'], 'img': g['img'], 'date': '2026-12-05'})
