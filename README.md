# Green Legacy Enterprises website

Built by **SAP Development Solutions, LLC**. Static site: HTML, CSS, JavaScript, plus a Python page builder. No database, no logins.

## Pages
- `index.html`: home. Services grouped by season (growing season, fall, winter, all year), then one card per service.
- One page per service: `grass-cutting.html`, `leaf-removal.html`, `snow-removal.html`, `appliance-delivery-installation.html`, `furniture-assembly.html`, `handyman.html`, `basic-plumbing.html`, `basic-electrical.html`
- `contact.html`: quote form. Pressing the button opens the visitor's messages app with the request typed out to (616) 634-5738.
- `404.html`

Every service description is word-for-word from Green Legacy's flyer. Nothing else is claimed: no reviews, prices, licenses or years in business.

## Basic Plumbing and Basic Electrical are switched OFF
Their pages are built but hidden (`show: false` in `data.js`). In Michigan, electrical and plumbing work for pay generally needs a state trade license, and home repair jobs of $600 or more generally need a LARA contractor license. Turn them on only after Green Legacy confirms the right license (or that this work goes to a licensed tradesperson):
1. Open `data.js`, find the service, change `show: false` to `show: true`.

## Change a service, phone or area
Edit `data.js`, then rebuild the pages: `python3 tools/build.py` (needs Node). Or ask Claude to do it.

## Before launch
- [ ] Confirm the owner's name (is "Will" in the tagline the owner?)
- [ ] Real photos of their work (the flyer's photos look like stock or AI images, so they're not used as "our work")
- [ ] License question above
- [ ] At launch: delete `robots.txt` and the `noindex` line on each page (ask Claude)

## Put it online (GitHub Pages)
1. New public repo, e.g. `green-legacy`. 2. Add file → Upload files → drag everything in → Commit.
3. Settings → Pages → Deploy from a branch → main → / (root) → Save.
