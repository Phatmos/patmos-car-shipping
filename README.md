# patmos-car-shipping

Patmos Car Shipping website: the interactive homepage (`index.html`) plus 41 static SEO pages generated from `site-src/`.

## Pages

| Group | URLs |
|---|---|
| Services | `/open-auto-transport/`, `/enclosed-auto-transport/`, `/expedited-car-shipping/`, `/door-to-door-car-shipping/`, `/cross-country-car-shipping/` |
| Pricing & quote | `/car-shipping-cost/`, `/car-shipping-quote/` (ad landing page: minimal header, form, trust) |
| Routes | `/routes/`, `/florida-to-california-car-shipping/`, `/california-to-florida-car-shipping/` + 8 city pairs (`/miami-to-los-angeles-car-shipping/` …) |
| Locations | `/florida-car-shipping/`, `/california-car-shipping/` + Miami, Tampa, Orlando, Jacksonville, Los Angeles, San Diego, San Francisco, Sacramento |
| Guides | `/guides/` + 9 articles |
| Company | `/how-it-works/`, `/about/`, `/contact/` |

## Editing and rebuilding

Content lives in `site-src/content/*.py`; shared layout, menu, footer, quote form and schema live in `site-src/core.py`.

```bash
python3 site-src/build.py
```

The build writes each page to `<slug>/index.html`, regenerates `sitemap.xml` and `robots.txt`, and prints SEO checks (missing or duplicate titles, descriptions and H1s, title and description length).

Inside content, write internal links as `href="@/slug/"`. The build turns them into relative links, so the site works both on GitHub Pages and on a custom domain.

## Before launch

1. **Lead delivery:** set the endpoint in `assets/site.js` (`LEAD_ENDPOINT`) to a form or CRM webhook (for example Formspree, Zapier/Make or Zoho Flow). Until it is set, the forms ask visitors to call.
2. **Domain:** change `SITE_URL` in `site-src/core.py` (and the canonical/OG URLs in `index.html`) to the real domain, then rebuild.
3. **Business details:** add the legal name, USDOT/MC numbers and address on `/about/` (see the TODO comment).
4. **Prices:** route prices are estimates from the same formula as the homepage calculator. Check them against real quotes.

## Images

Blog and city images were generated in Higgsfield. They are listed in `site-src/images.json`. The `Fetch site images` GitHub Action downloads them, converts them to WebP (1344px and 800px) and commits them to `assets/img/`. Run it from the Actions tab if the images are missing.

## Quote flow and shared behaviour (v3)

- Every "Get a quote" button continues the visitor's quote: if the page form already has a route, it goes straight into the quote flow; the last route is remembered (`localStorage: pt_last_quote`) and pre-fills forms on other pages.
- Step 2 of the quote flow asks for the pickup location type (residential, business, street, gated/base) instead of "how soon", because the date is already chosen in the form. The patches live in `assets/handoff-integration.js`.
- All content-page forms use the custom date picker in `assets/site.js`; every location field has city/ZIP suggestions (`assets/quote.js`).
- The homepage loads `assets/extras.css` for the trust and photo-story sections injected by the build.
- Bump `V` in `site-src/core.py` after changing CSS/JS so browsers fetch the new files.

## Privacy, ads and bot protection (v4)

Fill in `assets/config.js` to switch features on:
- `leadEndpoint` — where quote leads are POSTed (JSON). The receiving server sees the visitor's IP. Call `window.patmosSendLead({...})` to send a lead; it adds consent state, ad click IDs/UTM tags (captured on landing) and a Cloudflare Turnstile token.
- `turnstileSiteKey` — invisible CAPTCHA. Verify `turnstileToken` server-side with the Turnstile secret.
- `ga4Id`, `googleAdsId`, `metaPixelId` — loaded only after the visitor clicks "Accept all" (Google Consent Mode v2; Global Privacy Control is honored).
The privacy policy is at `/privacy-policy/` (`site-src/content/legal.py`) — have it reviewed by a lawyer before launch.
