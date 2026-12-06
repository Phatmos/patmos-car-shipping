/* Patmos site settings — fill these in to switch features on. Empty = off. */
window.PATMOS_CONFIG = {
  leadEndpoint: '',      // HTTPS form/CRM webhook that receives quote leads (Formspree, Zapier, Make, HubSpot...). The server sees the visitor's IP.
  turnstileSiteKey: '',  // Cloudflare Turnstile site key (free, invisible CAPTCHA). Verify the token on the server with the secret key.
  ga4Id: '',             // Google Analytics 4, e.g. 'G-XXXXXXX'
  googleAdsId: '',       // Google Ads conversion/remarketing tag, e.g. 'AW-XXXXXXXXX'
  metaPixelId: ''        // Meta (Facebook/Instagram) Pixel ID
};
