"""Builds every page from data.js. Run from the site folder: python3 tools/build.py
Needs Node (to read data.js). Re-run after changing services in data.js."""
import json, pathlib, subprocess, html
ROOT = pathlib.Path(__file__).resolve().parent.parent
D = json.loads(subprocess.check_output(["node", "-e",
    "global.window={};require('" + str(ROOT / "data.js") + "');process.stdout.write(JSON.stringify(window.GL))"]))
E = html.escape
SV = D["services"]
TEL = "tel:" + "".join(c for c in D["phone"] if c.isdigit() or c == "+")
SMS = "sms:" + "".join(c for c in D["phone"] if c.isdigit())

ICONS = {
 "mower": '<path d="M6 34h30l4-12H14l-2 6H6z"/><circle cx="13" cy="38" r="4"/><circle cx="33" cy="38" r="4"/><path d="M40 22l6-14"/>',
 "leaf": '<path d="M24 44V22"/><path d="M24 6l4 9 8-3-3 9 9 4-9 5 3 7-12-4-12 4 3-7-9-5 9-4-3-9 8 3z"/>',
 "snow": '<path d="M24 4v40M7 14l34 20M41 14L7 34"/><path d="M19 7l5 5 5-5M19 41l5-5 5 5M6 21l7 3-2 7M42 27l-7-3 2-7M6 27l7-3-2-7M42 21l-7 3 2 7"/>',
 "truck": '<path d="M4 12h24v22H4zM28 20h9l7 8v6H28z"/><circle cx="12" cy="37" r="4"/><circle cx="36" cy="37" r="4"/>',
 "tools": '<path d="M8 40l18-18M30 18l10-10M34 6l8 8-6 6-8-8z"/><path d="M8 8l12 12-4 4L4 12z"/><path d="M26 30l10 10"/>',
 "faucet": '<path d="M6 18h20a8 8 0 0 1 8 8v4"/><path d="M6 12v12M16 18v-8h-6M16 10h6"/><path d="M34 36c0 3-2 5-4 5s-4-2-4-5 4-7 4-7 4 4 4 7z"/>',
 "outlet": '<rect x="8" y="6" width="26" height="36" rx="4"/><path d="M17 16v6M25 16v6M18 32h6"/><path d="M42 10l-6 12h7l-7 14"/>',
 "hammer": '<path d="M22 20l18 20-4 4-20-18"/><path d="M8 14l10-8 12 6-4 6-6-2-6 6z"/>',
}
def icon(name, cls="ico"):
    return f'<svg class="{cls}" viewBox="0 0 48 48" aria-hidden="true" focusable="false"><g fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</g></svg>'

def page(fname, title, desc, body, current=""):
    foot_svcs = "".join(f'<li data-svc="{s["slug"]}"><a href="{s["slug"]}.html">{E(s["name"])}</a></li>' for s in SV)
    doc = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="robots" content="noindex">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:image" content="logo-badge.jpg">
<meta name="theme-color" content="#123524">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Marcellus&amp;family=Figtree:wght@400;500;600;700;800&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css?v=1">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top">
  <div class="wrap top-in">
    <a class="brand" href="index.html"><span class="roof" aria-hidden="true"></span>Green Legacy <span>Enterprises</span></a>
    <nav aria-label="Main">
      <a href="index.html#services"{' aria-current="page"' if current=="services" else ""}>Services</a>
      <a href="contact.html"{' aria-current="page"' if current=="contact" else ""}>Get a quote</a>
      <a class="call" href="{TEL}">Call {E(D["phone"])}</a>
    </nav>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="foot">
  <div class="wrap foot-in">
    <div>
      <p class="foot-name">{E(D["businessName"])}</p>
      <p class="foot-tag">{E(D["tagline"])}</p>
      <p><a href="{TEL}">Call {E(D["phone"])}</a> or <a href="{SMS}">text us</a></p>
      <p>Proudly serving {E(D["serviceArea"])}</p>
    </div>
    <div>
      <p class="foot-h">Services</p>
      <ul class="foot-list">{foot_svcs}</ul>
    </div>
  </div>
  <div class="credit"><div class="wrap credit-in"><img src="sap-logo-sm.jpg" alt="" width="32" height="32"><span>{E(D["developerCredit"])}</span></div></div>
</footer>
<script src="data.js?v=1"></script>
<script src="site.js?v=1"></script>
</body>
</html>
"""
    (ROOT / fname).write_text(doc)

# Home
seasons = ["Growing season", "Fall", "Winter", "All year"]
cols = ""
for se in seasons:
    items = "".join(f'<li data-svc="{s["slug"]}"><a href="{s["slug"]}.html">{icon(s["icon"])}<span>{E(s["name"])}</span></a></li>' for s in SV if s["season"] == se)
    cols += f'<div class="season s-{se.split()[0].lower()}"><h3>{se}</h3><ul>{items}</ul></div>'
cards = "".join(f'''<li class="card" data-svc="{s["slug"]}"><a href="{s["slug"]}.html">{icon(s["icon"])}<h3>{E(s["name"])}</h3><p>{E(s["blurb"])}</p><span class="more">See {E(s["name"].lower())}</span></a></li>''' for s in SV)
promises = "".join(f"<li>{E(p)}</li>" for p in D["promises"])
page("index.html", f'{D["businessName"]} | Home and property services in Grand Rapids, Wyoming and Kentwood',
     f'Grass cutting, leaf removal, snow removal, appliance delivery, furniture assembly and handyman services. Serving {D["serviceArea"]}. Call or text {D["phone"]}.',
f"""
<section class="hero">
  <div class="wrap hero-in">
    <div>
      <h1>Your home and property, taken care of every season.</h1>
      <p class="lede">Lawns in summer, leaves in fall, snow in winter, and repairs and installs all year. One number for all of it.</p>
      <div class="ctas"><a class="btn btn-gold" href="{TEL}">Call {E(D["phone"])}</a><a class="btn btn-line" href="contact.html">Get a quote by text</a></div>
      <p class="area">Proudly serving {E(D["serviceArea"])}</p>
    </div>
    <img class="badge" src="logo-badge.jpg" alt="Green Legacy Enterprises. Built by Will. Carried by Generations." width="816" height="392">
  </div>
  <div class="wrap"><div class="seasons" aria-label="Services by season">{cols}</div></div>
</section>
<section class="svc-sec" id="services">
  <div class="wrap">
    <h2>Complete home and property services</h2>
    <ul class="cards">{cards}</ul>
    <ul class="promises">{promises}</ul>
  </div>
</section>
""")

# Service pages
for s in SV:
    others = "".join(f'<li data-svc="{o["slug"]}"><a href="{o["slug"]}.html">{icon(o["icon"], "ico sm")}{E(o["name"])}</a></li>' for o in SV if o["slug"] != s["slug"])
    asks = "".join(f"<li>{E(a)}</li>" for a in s["ask"])
    page(f'{s["slug"]}.html', f'{s["name"]} | {D["businessName"]}',
         f'{s["blurb"]} {s["name"]} from {D["businessName"]}, serving {D["serviceArea"]}. Call or text {D["phone"]}.',
f"""
<div data-page-svc="{s["slug"]}">
<section class="svc-head">
  <div class="wrap svc-head-in">
    {icon(s["icon"], "ico big")}
    <div>
      <p class="crumb"><a href="index.html#services">Services</a> <span aria-hidden="true">/</span> {E(s["season"])}</p>
      <h1>{E(s["name"])}</h1>
      <p class="lede">{E(s["blurb"])}</p>
      <div class="ctas"><a class="btn btn-gold" href="{TEL}">Call {E(D["phone"])}</a><a class="btn btn-line" href="contact.html?service={s["slug"]}">Get a quote by text</a></div>
    </div>
  </div>
</section>
<section class="svc-body">
  <div class="wrap two">
    <div>
      <h2>For a fast quote, tell us</h2>
      <ul class="checks">{asks}</ul>
      <p>Serving {E(D["serviceArea"])}.</p>
    </div>
    <div>
      <h2>Other services</h2>
      <ul class="others">{others}</ul>
    </div>
  </div>
</section>
</div>
<section class="svc-off" data-off hidden>
  <div class="wrap"><h1>{E(s["name"])}</h1><p class="lede">This service isn&rsquo;t listed right now. Call or text {E(D["phone"])} to ask, or <a href="index.html#services">see all services</a>.</p></div>
</section>
""", current="services")

# Contact
opts = "".join(f'<option value="{E(s["name"])}" data-svc="{s["slug"]}">{E(s["name"])}</option>' for s in SV)
page("contact.html", f'Get a quote | {D["businessName"]}', f'Request a quote from {D["businessName"]} by text or phone.',
f"""
<section class="svc-head">
  <div class="wrap">
    <h1>Get a quote</h1>
    <p class="lede">Fill this in and press the button. Your phone&rsquo;s messages app opens with everything typed out, ready to send to {E(D["phone"])}.</p>
  </div>
</section>
<section class="svc-body">
  <div class="wrap two">
    <form class="form" data-quote novalidate>
      <div class="field"><label for="svc">Service</label><select id="svc" name="Service" required><option value="">Choose a service</option>{opts}</select></div>
      <div class="field"><label for="nm">Your name</label><input id="nm" name="Name" autocomplete="name" required></div>
      <div class="field"><label for="ad">Address or city</label><input id="ad" name="Address" autocomplete="street-address"></div>
      <div class="field"><label for="dt">Details</label><textarea id="dt" name="Details" rows="4" placeholder="What you need, and when works for you"></textarea></div>
      <button class="btn btn-gold" type="submit">Text my quote request</button>
      <p class="form-msg" role="status" aria-live="polite"></p>
    </form>
    <div class="side">
      <h2>Rather talk?</h2>
      <p><a class="btn btn-line dark" href="{TEL}">Call {E(D["phone"])}</a></p>
      <p>On a computer? Text your request from your phone to {E(D["phone"])}, or call.</p>
    </div>
  </div>
</section>
""", current="contact")

page("404.html", f'Page not found | {D["businessName"]}', "This page doesn't exist.",
f"""<section class="svc-head"><div class="wrap"><h1>That page isn&rsquo;t here</h1><p class="lede">The link may be old or mistyped.</p><div class="ctas"><a class="btn btn-gold" href="index.html">Go to the home page</a><a class="btn btn-line" href="{TEL}">Call {E(D["phone"])}</a></div></div></section>""")

print("built", 3 + len(SV), "pages")
