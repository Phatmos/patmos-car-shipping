from core import *
from blocks import *

UPDATED = 'December 5, 2026'

def build():
    toc = [('collect', 'Information we collect'), ('use', 'How we use it'), ('share', 'Who we share it with'), ('cookies', 'Cookies, ads and analytics'),
           ('texts', 'Calls, texts and emails'), ('choices', 'Your choices'), ('ca', 'California and other state rights'), ('keep', 'Retention and security'),
           ('kids', 'Children'), ('changes', 'Changes to this policy'), ('contact', 'Contact us')]
    nav = ''.join(f'<li><a href="#{k}">{t}</a></li>' for k, t in toc)
    prose = f'''<p class="lead-p">This policy explains what information {BRAND} (“Patmos”, “we”) collects when you visit this website, request a car shipping quote or book a shipment, how we use it, and the choices you have. Last updated: <strong>{UPDATED}</strong>.</p>
<h2 id="collect">Information we collect</h2>
<p><strong>Information you give us.</strong> When you request a quote, call, text or book, we collect your name, phone number, email address, pickup and delivery locations, vehicle details (year, make, model, whether it runs), preferred dates and anything else you choose to tell us. For a booked shipment we may also collect pickup and delivery contact names and addresses.</p>
<p><strong>Information collected automatically.</strong> When you use the site we and our service providers collect your IP address, approximate location derived from it, browser and device type, pages viewed, the page that referred you, the date and time of your visit, and advertising click identifiers (such as Google <code>gclid</code> or Meta <code>fbclid</code>) and campaign tags (UTM parameters). We use cookies, local storage and similar technologies for this — see <a href="#cookies">Cookies, ads and analytics</a>.</p>
<p><strong>Information from others.</strong> Carriers and dispatch partners send us updates about your shipment (for example pickup and delivery times and inspection photos). Advertising and analytics partners may give us aggregated reports about our ads.</p>
<h2 id="use">How we use it</h2>
<ul class="tlist"><li>Give you a price estimate and a quote, and answer your questions.</li><li>Arrange your shipment: match it with a carrier, schedule pickup and delivery and send you updates.</li><li>Contact you by phone, text or email about your quote or shipment.</li><li>Keep the site and our forms secure — including spam and bot protection with a CAPTCHA service, which processes your IP address and device signals.</li><li>Understand how the site is used and improve it.</li><li>Measure and improve our advertising, including showing Patmos ads to people who visited our site (remarketing), where you have allowed it.</li><li>Comply with the law and protect our rights and our customers.</li></ul>
<h2 id="share">Who we share it with</h2>
<p>We share information only as needed to run our service:</p>
<ul class="tlist"><li><strong>Carriers and dispatch partners</strong> who transport your vehicle — they receive the pickup and delivery details and contact information needed to do the job.</li><li><strong>Service providers</strong> that host the site, run our forms, CRM, phone and messaging tools and CAPTCHA, under contracts that limit their use of the data.</li><li><strong>Advertising and analytics partners</strong> such as Google and Meta, which receive device and usage information (including IP address and cookie identifiers) through tags on our site when you allow advertising cookies.</li><li><strong>Authorities or others</strong> when the law requires it, or to protect people and property.</li><li><strong>A buyer or successor</strong> if our business is reorganized or sold.</li></ul>
<p>We do not sell your name, phone number or email address. Sharing device and usage data with advertising partners for targeted ads can count as “selling” or “sharing” under some state laws; you can opt out at any time (see <a href="#choices">Your choices</a>).</p>
<h2 id="cookies">Cookies, ads and analytics</h2>
<p>We use three kinds of cookies and similar technologies:</p>
<ul class="tlist"><li><strong>Essential</strong> — needed for the site and quote forms to work, to remember your route between pages and to protect forms from abuse. These are always on.</li><li><strong>Analytics</strong> — help us understand visits and improve pages (for example Google Analytics).</li><li><strong>Advertising</strong> — let ad platforms (for example Google Ads and Meta) measure our ads and show you Patmos ads on other sites and apps.</li></ul>
<p>Analytics and advertising cookies load only after you choose “Accept all” in our cookie banner. You can change your choice any time with the <button type="button" class="linkbtn" data-cookie-settings>Cookie settings</button> link at the bottom of every page. We honor the Global Privacy Control (GPC) browser signal as an opt-out of advertising cookies.</p>
<h2 id="texts">Calls, texts and emails</h2>
<p>If you give us your phone number and ask for a quote, we will call or text you about that quote and your shipment. Message and data rates may apply. Reply <strong>STOP</strong> to any text to stop messages, or <strong>HELP</strong> for help. We do not share your phone number with third parties for their own marketing.</p>
<h2 id="choices">Your choices</h2>
<ul class="tlist"><li>Use <button type="button" class="linkbtn" data-cookie-settings>Cookie settings</button> to turn analytics and advertising cookies on or off.</li><li>Turn on Global Privacy Control in your browser to opt out of targeted advertising.</li><li>Adjust ad personalization in your <a href="https://adssettings.google.com/" rel="noopener" target="_blank">Google</a> and <a href="https://www.facebook.com/adpreferences/" rel="noopener" target="_blank">Meta</a> account settings.</li><li>Ask us to access, correct or delete your information by contacting us (below).</li></ul>
<h2 id="ca">California and other state rights</h2>
<p>Depending on where you live (for example California, Colorado, Connecticut, Virginia, Texas and other states with privacy laws), you may have the right to know what personal information we collect and how we use it, to access, correct or delete it, to opt out of the sale or sharing of personal information and targeted advertising, and to not be discriminated against for using these rights. You can make a request by calling {PHONE} or through our <a href="@/contact/">contact page</a>. We will verify your request before acting on it, and you may use an authorized agent.</p>
<h2 id="keep">Retention and security</h2>
<p>We keep quote and shipment records for as long as needed to provide the service, handle claims and meet legal, tax and accounting requirements, then delete or de-identify them. We use reasonable technical and organizational safeguards, but no method of transmission or storage is completely secure.</p>
<h2 id="kids">Children</h2>
<p>Our services are for adults. We do not knowingly collect personal information from children under 13 (or under 16 for advertising purposes).</p>
<h2 id="changes">Changes to this policy</h2>
<p>We may update this policy. The “last updated” date at the top shows when it last changed; material changes will be highlighted on this page.</p>
<h2 id="contact">Contact us</h2>
<p>Questions or requests about your privacy: call <a href="tel:{TEL}">{PHONE}</a> or use our <a href="@/contact/">contact page</a>.</p>'''
    aside = f'<div class="box toc"><h3>On this page</h3><ol>{nav}</ol></div>' + aside_cta('Get your free quote', 'All-in price in about a minute. $0 to book.')
    h = f'''<section class="ph-hero"><div class="wrap">{crumbs_html([('', 'Home'), (None, 'Privacy policy')])}<span class="kpill">Privacy</span><h1>Privacy policy</h1><p>How Patmos collects, uses and protects your information — in plain English.</p><div class="ph-chips"><span>{di("lock", 18)} We never sell your contact details</span><span>{di("shield", 18)} Forms protected from bots</span><span>{di("eye", 18)} You control ad cookies</span></div></div></section>'''
    page(slug='privacy-policy', title='Privacy Policy | Patmos Car Shipping', desc='How Patmos Car Shipping collects, uses and protects your information, including cookies, advertising, text messages and your privacy choices.',
         h1='Privacy policy', body=h + prose_layout(prose, aside), crumbs=[('', 'Home'), (None, 'Privacy policy')], priority='0.3', cta=False)
