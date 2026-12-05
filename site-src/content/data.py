"""City and route facts used by the route, state and city pages."""
MONTHS = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
# Seasonal multipliers — identical to the homepage "When is it cheapest to ship?" chart
INTO_FL = [1.02, .86, .84, .84, .86, .9, .92, .9, 1.0, 1.2, 1.24, 1.14]
OUT_FL = [.92, 1.02, 1.2, 1.24, 1.14, .98, .9, .88, .86, .86, .86, .9]

CITIES = {
 'miami': dict(name='Miami', st='FL', state='Florida', img='miami-skyline', alt='Downtown Miami Brickell skyline over Biscayne Bay at sunset',
   areas=['Brickell', 'Downtown', 'Miami Beach', 'Coral Gables', 'Doral', 'Kendall', 'Aventura', 'Homestead', 'Fort Lauderdale', 'Hialeah'],
   hwy='I-95, Florida’s Turnpike, the Dolphin Expressway (SR 836) and I-75 across Alligator Alley'),
 'tampa': dict(name='Tampa', st='FL', state='Florida', img='tampa-skyline', alt='Tampa skyline across the Hillsborough River at sunset',
   areas=['Downtown Tampa', 'South Tampa', 'St. Petersburg', 'Clearwater', 'Brandon', 'Wesley Chapel', 'Riverview', 'Sarasota', 'Bradenton', 'Lakeland'],
   hwy='I-275, I-4 and I-75, plus the Howard Frankland, Gandy and Courtney Campbell bridges'),
 'orlando': dict(name='Orlando', st='FL', state='Florida', img='orlando-skyline', alt='Downtown Orlando skyline reflected in Lake Eola',
   areas=['Downtown Orlando', 'Winter Park', 'Lake Nona', 'Kissimmee', 'Sanford', 'Altamonte Springs', 'Clermont', 'The Villages', 'Daytona Beach', 'Melbourne'],
   hwy='I-4, Florida’s Turnpike, SR 417 and SR 528 (the Beachline)'),
 'jacksonville': dict(name='Jacksonville', st='FL', state='Florida', img='jacksonville-skyline', alt='Jacksonville skyline and a steel bridge over the St. Johns River at dusk',
   areas=['Downtown', 'Riverside', 'San Marco', 'Southside', 'Jacksonville Beach', 'Orange Park', 'Fleming Island', 'Ponte Vedra', 'St. Augustine', 'Fernandina Beach'],
   hwy='I-95, I-295 and I-10, which begins right here in Jacksonville'),
 'los-angeles': dict(name='Los Angeles', st='CA', state='California', img='los-angeles-skyline', alt='Downtown Los Angeles skyline at sunset beyond a busy freeway interchange',
   areas=['Downtown LA', 'Santa Monica', 'Hollywood', 'Pasadena', 'Long Beach', 'Burbank', 'San Fernando Valley', 'Torrance', 'Irvine', 'Anaheim'],
   hwy='I-5, I-10, I-405, I-110 and US-101'),
 'san-diego': dict(name='San Diego', st='CA', state='California', img='san-diego-skyline', alt='San Diego skyline and bay with sailboats at golden hour',
   areas=['Downtown', 'La Jolla', 'Pacific Beach', 'Coronado', 'Chula Vista', 'Carlsbad', 'Oceanside', 'Escondido', 'El Cajon', 'Mission Valley'],
   hwy='I-5, I-8, I-15 and I-805'),
 'san-francisco': dict(name='San Francisco', st='CA', state='California', img='san-francisco-street', alt='Steep San Francisco street lined with Victorian houses and parked cars',
   areas=['San Francisco', 'Oakland', 'Berkeley', 'San Jose', 'Palo Alto', 'Fremont', 'Walnut Creek', 'San Mateo', 'Santa Clara', 'Daly City'],
   hwy='I-80 over the Bay Bridge, US-101, I-280 and I-880'),
 'sacramento': dict(name='Sacramento', st='CA', state='California', img='sacramento-skyline', alt='Sacramento skyline and the golden Tower Bridge at sunset',
   areas=['Downtown', 'Midtown', 'Natomas', 'Elk Grove', 'Roseville', 'Folsom', 'Rancho Cordova', 'Davis', 'Citrus Heights', 'West Sacramento'],
   hwy='I-5, I-80, US-50 and CA-99'),
}
FL = ['miami', 'tampa', 'orlando', 'jacksonville']
CA = ['los-angeles', 'san-diego', 'san-francisco', 'sacramento']

# approximate road miles between the main cities
MILES = {
 ('miami', 'los-angeles'): 2730, ('miami', 'san-diego'): 2670, ('miami', 'san-francisco'): 3080, ('miami', 'sacramento'): 3050,
 ('tampa', 'los-angeles'): 2520, ('tampa', 'san-diego'): 2460, ('tampa', 'san-francisco'): 2880, ('tampa', 'sacramento'): 2850,
 ('orlando', 'los-angeles'): 2510, ('orlando', 'san-diego'): 2350, ('orlando', 'san-francisco'): 2910, ('orlando', 'sacramento'): 2880,
 ('jacksonville', 'los-angeles'): 2420, ('jacksonville', 'san-diego'): 2330, ('jacksonville', 'san-francisco'): 2800, ('jacksonville', 'sacramento'): 2780,
}
def miles(a, b):
    return MILES.get((a, b)) or MILES.get((b, a))
def days(m):
    return '6–8 days' if m <= 2450 else '6–9 days' if m <= 2800 else '7–10 days'

# published city-pair pages
PAIRS = [('miami', 'los-angeles'), ('los-angeles', 'miami'), ('orlando', 'san-diego'), ('san-diego', 'orlando'),
         ('tampa', 'los-angeles'), ('los-angeles', 'tampa'), ('jacksonville', 'sacramento'), ('sacramento', 'jacksonville')]
def pair_slug(a, b):
    return f'{a}-to-{b}-car-shipping'
def has_pair(a, b):
    return (a, b) in PAIRS

def city_ticket(a, b, dark=False, cls='', base='@/'):
    """Route ticket between two of our cities; links to the pair page when it exists."""
    from blocks import ticket
    from core import price
    A, B = CITIES[a], CITIES[b]
    m = miles(a, b)
    href = f'{base}{pair_slug(a, b)}/' if has_pair(a, b) else '#quote'
    return ticket(A['st'], B['st'], A['name'], B['name'], m, days(m), price(m), href, dark=dark, cls=cls)

def node(c):
    from blocks import _node
    C = CITIES[c]
    return _node(C['name'], C['st'])

def route_path(a, b):
    from blocks import route_nodes
    return route_nodes(node(a), node(b))
