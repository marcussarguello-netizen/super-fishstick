# OneLaser store mockup (US Conversion Rate Optimized)

Design mockup of the new OneLaser Shopify storefront: home, 9 machine pages, finder, support, engineer panel,
cart, compare, financing, search, collections, 31 accessory/material pages, policy pages, thank-you page.
Every page has a phone (390 px) twin named `M-<Page>.dc.html`.

Source of truth for copy and prices: https://www.1laser.com (placeholders in [brackets] are facts & numbers still to confirm).

## Layout
- `mockup/`      the pages (`*.dc.html`) and `canvas.json` (board positions). Open them in a Claude Design canvas.
- `generators/`  Python scripts that generate the pages (machine template + data, accessory pages, shared header/footer/cart drawer, phone layer).
- `tools/`       local renderer (`mk.js`, `shot.sh`) to screenshot a page at phone width with headless Chrome.
- `docs/`        audit and OKR documents (add here).

## Rules
- Desktop and phone pages are one design: change the desktop page or generator, then rebuild the `M-` copy (`generators/build_phone.py`).
- Phone layout lives in `generators/mobile.py` and `generators/phone2.py` (class hooks `k-*`, media query max-width 760px).
- Fonts: Archivo (headings, 900, uppercase) and Inter. Brand red #E7310E (icons), #D92D0C (buttons with white text).
- Returns: 30 days, 25% restocking fee, shipping not refunded.
- Generators still contain absolute paths (`/home/claude/design/...`); change them to repo-relative paths first.
- Images are `/_blob/<id>` references from the Claude Design artifact and are NOT in this repo. Export real images to `assets/` and swap the references.

## Next steps
Port to Shopify (Online Store 2.0 theme or Hydrogen): sections for header, footer, cart drawer, product template (machine), product template (accessory), collection, policy pages.
