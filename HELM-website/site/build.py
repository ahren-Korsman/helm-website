"""Builds the Marine Only site into dist/. Header, menu and footer live here once.
Edit CONTACT, PLANS or AREA below and run: python3 build.py"""
import pathlib
ROOT = pathlib.Path(__file__).parent
DIST = ROOT / "dist"

CONTACT = {"phone": "(952) 484-1794", "phone_href": "tel:+19524841794",
           "email": "ahren@marineonly.com", "email_href": "mailto:ahren@marineonly.com"}
AREA = "Southwest Florida"
CTA = "Book a free boat check"

NAV = [("pricing.html", "Memberships"), ("hurricane-preparedness.html", "Hurricane prep"), ("about.html", "About")]

U = "https://images.unsplash.com/photo-"
IMG = {  # Free under the Unsplash License. Swap for your own photos over time.
    "hero": U + "1777812834236-794897f2c90c",    # Jesse Paul: center console past waterfront homes at sunset
    "lift": U + "1764030585931-a6504b593acf",    # Ella Wimer: center console at a dock
    "helm": U + "1605050287918-5e2be7797f73",    # Isabela Kronemberger: helm and throttles
    "outboard": U + "1628437450162-53d95e297b0c",  # Drew Taylor: stern rail and outboard
    "pier": U + "1609545402407-399eb6968a0b",    # Richard Sagredo: Naples Pier at sunset
}
def img(key, w=1600, q=72, extra=""):
    return f"{IMG[key]}?auto=format&fit=crop&q={q}&w={w}{extra}"

def nav(current, cta=True):
    links = "".join(f'<a href="{f}"{" aria-current=\"page\"" if f == current else ""}>{l}</a>' for f, l in NAV)
    return f'''<nav class="nav" aria-label="Primary">
  <a class="mark" href="index.html"><img src="images/marineonly-logo-ivory.svg" alt="Marine Only" width="152" height="30"></a>
  <div class="nav__links">{links}</div>
  {f'<a class="btn btn--ghost" href="free-boat-check.html">{CTA}</a>' if cta else ''}
  <button class="burger" aria-label="Open menu" aria-expanded="false" aria-controls="menu"><i></i></button>
</nav>'''

def menu():
    links = '<a href="index.html">Home</a>' + "".join(f'<a href="{f}">{l}</a>' for f, l in NAV)
    return f'''<div class="menu" id="menu" role="dialog" aria-modal="true" aria-label="Menu">
  <div class="menu__top"><a class="mark" href="index.html"><img src="images/marineonly-logo-ivory.svg" alt="Marine Only" width="152" height="30"></a><button class="menu__close" aria-label="Close menu"></button></div>
  <nav aria-label="Mobile">{links}</nav>
  <div class="menu__foot"><a class="btn btn--light" href="free-boat-check.html">{CTA}</a><p>Call or text {CONTACT['phone']}</p></div>
</div>'''

def footer():
    c = CONTACT
    return f'''<footer class="footer"><div class="wrap">
  <div class="footer__top">
    <div><span class="mark"><img src="images/marineonly-logo-ivory.svg" alt="Marine Only" width="152" height="30"></span><p class="footer__tag">Boat care in {AREA}.</p></div>
    <div class="footer__cols">
      <div><h4>Pages</h4><ul><li><a href="index.html">Home</a></li>{"".join(f'<li><a href="{f}">{l}</a></li>' for f, l in NAV)}</ul></div>
      <div><h4>Contact</h4><ul><li><a href="{c['phone_href']}">{c['phone']}</a></li><li><a href="{c['email_href']}">{c['email']}</a></li><li><a href="free-boat-check.html">{CTA}</a></li></ul></div>
    </div>
  </div>
  <p class="footer__base">&copy; 2026 Marine Only. {AREA}, Florida. <a href="privacy.html" style="margin-left:12px;border-bottom:1px solid currentColor">Privacy</a></p>
</div></footer>'''

LD = '<script type="application/ld+json">{"@context": "https://schema.org", "@type": "LocalBusiness", "@id": "https://marineonly.com/#business", "name": "Marine Only", "description": "Boat care and management across Southwest Florida: cleaning, checks, maintenance coordination, trip prep and hurricane prep, with a photo report after every visit.", "url": "https://marineonly.com/", "telephone": "+1-952-484-1794", "email": "ahren@marineonly.com", "logo": "https://marineonly.com/images/og-image.png", "image": "https://marineonly.com/images/og-image.png", "priceRange": "$299-$999", "founder": {"@type": "Person", "name": "Ahren Reistad"}, "address": {"@type": "PostalAddress", "addressRegion": "FL", "addressCountry": "US"}, "areaServed": [{"@type": "City", "name": "Naples, FL"}, {"@type": "City", "name": "Marco Island, FL"}, {"@type": "City", "name": "Bonita Springs, FL"}, {"@type": "City", "name": "Estero, FL"}, {"@type": "City", "name": "Fort Myers, FL"}, {"@type": "City", "name": "Fort Myers Beach, FL"}, {"@type": "City", "name": "Cape Coral, FL"}, {"@type": "City", "name": "Sanibel, FL"}, {"@type": "City", "name": "Punta Gorda, FL"}], "sameAs": ["https://www.instagram.com/marineonly.swfl/"], "makesOffer": [{"@type": "Offer", "name": "Essential membership", "price": "299", "priceCurrency": "USD", "description": "2 visits a month with checks and a photo report."}, {"@type": "Offer", "name": "Signature membership", "price": "499", "priceCurrency": "USD", "description": "4 visits a month, monthly rinse, repairs and fuel booked, trip prep. Launch price."}, {"@type": "Offer", "name": "Reserve membership", "price": "999", "priceCurrency": "USD", "description": "4 visits a month, monthly full wash, trip preps and cleanups."}]}</script>'
MBAR = f'<div class="m-bar"><a class="btn btn--dark" href="free-boat-check.html">{CTA}</a></div>'

def page(file, title, desc, body, mbar=True):
    (DIST / file).write_text(f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="https://marineonly.com/{'' if file=='index.html' else file.replace('.html','')}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Marine Only">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="https://marineonly.com/{'' if file=='index.html' else file.replace('.html','')}">
<meta property="og:image" content="https://marineonly.com/images/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Marine Only. Boat ownership made easy.">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#142B39">
<link rel="icon" href="favicon.ico" sizes="any">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preload" href="fonts/instrument-sans-latin-600-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fonts/instrument-sans-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="css/mo.css">
{LD if file == "index.html" else ""}{'<meta name="robots" content="noindex">' if file == "thanks.html" else ""}
</head>
<body>
{body}
{footer()}
{MBAR if mbar else ""}
{menu()}
<script src="js/site.js"></script>
</body>
</html>''')

def head(current, h1, p):
    return f'<header class="head">{nav(current)}<div class="wrap"><h1>{h1}</h1><p>{p}</p></div></header>'

CLOSING = f'''<section class="closing" aria-labelledby="closing-h">
  <div class="closing__img"><img src="{img('pier', 2400)}" alt="" loading="lazy"></div>
  <div class="wrap">
    <h2 id="closing-h" data-reveal>Let’s take a look at your boat.</h2>
    <p>We’ll come to your dock, check your boat over for free and send you a photo report. No pressure, no contract.</p>
    <div class="closing__cta"><a class="btn btn--light" href="free-boat-check.html">{CTA}</a><a class="tlink tlink--light" href="{CONTACT['phone_href']}">Call or text {CONTACT['phone']}</a></div>
  </div>
</section>'''

CHECK = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m5 12.5 4.5 4.5L19 7.5"/></svg>'


# ---------------------------------------------------------------- Service area map
def _xy(lon, lat, W=560, H=640):
    return ((lon + 82.45) / 1.2 * W, (27.05 - lat) / 1.25 * H)
COAST = [(-82.30,27.05),(-82.22,26.90),(-82.12,26.75),(-82.05,26.62),(-82.00,26.52),(-81.93,26.42),(-81.86,26.30),
 (-81.82,26.18),(-81.80,26.08),(-81.76,25.98),(-81.70,25.90),(-81.55,25.86),(-81.35,25.82),(-81.25,25.81)]
SANIBEL = [(-82.17,26.485),(-82.10,26.455),(-82.02,26.438),(-82.03,26.452),(-82.11,26.472)]
TOWNS = [("Punta Gorda",-82.05,26.93,"r"),("Cape Coral",-81.96,26.60,"r"),("Fort Myers",-81.87,26.66,"r"),
 ("Sanibel",-82.10,26.47,"l"),("Fort Myers Beach",-81.93,26.43,"r"),("Estero",-81.81,26.48,"r"),
 ("Bonita Springs",-81.78,26.34,"r"),("Naples",-81.78,26.14,"r"),("Marco Island",-81.72,25.94,"r")]
def _smooth(pts, closed=False):
    P=[_xy(*q) for q in pts]
    P = (P[-1:]+P+P[:2]) if closed else ([P[0]]+P+[P[-1]])
    d=f"M{P[1][0]:.1f},{P[1][1]:.1f}"
    for i in range(1,len(P)-2):
        p0,p1,p2,p3=P[i-1],P[i],P[i+1],P[i+2]
        c1=(p1[0]+(p2[0]-p0[0])/6, p1[1]+(p2[1]-p0[1])/6); c2=(p2[0]-(p3[0]-p1[0])/6, p2[1]-(p3[1]-p1[1])/6)
        d+=f" C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}"
    return d
def service_map():
    coast=_smooth(COAST)
    dots = []
    for name,lon,lat,side in TOWNS:
        x,y = _xy(lon,lat)
        tx = x + 14 if side == "r" else x - 14
        anchor = "start" if side == "r" else "end"
        dots.append(f'<g class="town"><circle class="town__glow" cx="{x:.1f}" cy="{y:.1f}" r="14"></circle><circle class="town__dot" cx="{x:.1f}" cy="{y:.1f}" r="5"></circle>'
                    f'<text x="{tx:.1f}" y="{y+5:.1f}" text-anchor="{anchor}">{name}</text></g>')
    return f"""<svg class="areamap" viewBox="0 0 560 640" role="img" aria-label="Map of Southwest Florida showing our service area from Punta Gorda to Marco Island">
<rect width="560" height="640" class="areamap__water"></rect>
<path d="{coast} L560,640 L560,0 Z" class="areamap__land"></path>
<path d="{coast}" class="areamap__coast"></path>
<path d="{_smooth(SANIBEL, closed=True)} Z" class="areamap__land areamap__isle"></path>
<text x="60" y="560" class="areamap__gulf">Gulf of Mexico</text>
{"".join(dots)}
</svg>"""

# ---------------------------------------------------------------- Plans
# SALE: plan key -> sale price. The regular price is shown crossed out. Remove an entry to end the sale.
SALE = {"signature": "499"}
SALE_LABEL = "Launch price"
def now_price(key, price): return SALE.get(key, price)
PLANS = [
    ("essential", "Essential", "", "299", "We keep an eye on it.",
     ["2 visits a month", "Checks and a photo report every visit", "Light interior clean", "Hurricane plan"]),
    ("signature", "Signature", "Most popular", "599", "We keep it ready.",
     ["4 visits a month", "Everything in Essential", "Monthly freshwater rinse", "We book repairs and fuel for you", "1 trip prep a month"]),
    ("reserve", "Reserve", "", "999", "We handle everything.",
     ["4 visits a month", "Everything in Signature", "Monthly full wash", "2 trip preps and 2 cleanups a month", "Drinks and ice stocked before trips"]),
]
def plans_html():
    out = []
    for key, name, tag, price, line, items in PLANS:
        pick = key == "signature"
        out.append(f'''<article class="plan{' plan--pick' if pick else ''}" id="{key}">
  <div class="plan__top"><h3>{name}</h3><span class="plan__tag">{tag}</span></div>
  <p class="plan__for">{line}</p>
  {f'<p class="plan__price plan__price--sale"><span class="was" aria-label="Regular price ${price}">${price}</span><span class="now">${SALE[key]}</span><small>/ month</small></p><p class="sale-tag">{SALE_LABEL}</p>' if key in SALE else f'<p class="plan__price">${price}<small>/ month</small></p>'}
  <ul>{"".join(f"<li>{i}</li>" for i in items)}</ul>
  <a class="btn {'btn--light' if pick else 'btn--dark'}" href="free-boat-check.html?plan={key}">Start with a free check</a>
</article>''')
    return '<div class="plans" data-reveal="plans">' + "".join(out) + "</div>"

# ---------------------------------------------------------------- Home
hero = f'''<header class="hero">
  <div class="hero__img"><picture>
    <source media="(max-width:900px)" srcset="{IMG['hero']}?auto=format&fit=crop&q=72&w=900&h=1950&crop=focalpoint&fp-x=0.56&fp-y=0.62&fp-z=1.1">
    <img src="{IMG['hero']}?auto=format&fit=crop&q=75&w=2600&h=1625&crop=focalpoint&fp-x=0.33&fp-y=0.5&fp-z=1.25" fetchpriority="high" alt="A center console running past waterfront homes at sunset">
  </picture></div>
  <div class="hero__scrim" aria-hidden="true"></div>
  {nav("index.html")}
  <div class="hero__body">
    <div class="hero__copy">
      <h1 aria-label="Boat ownership made easy."><span aria-hidden="true"><span class="w"><span style="--i:0">Boat</span></span> <span class="w"><span style="--i:1">ownership</span></span> <span class="w"><span style="--i:2">made</span></span> <span class="w"><span style="--i:3">easy.</span></span></span></h1>
      <p class="hero__lede">Cleaning, checks, maintenance and trip prep in {AREA}. You just show up and go boating.</p>
      <div class="hero__cta"><a class="btn btn--light" href="free-boat-check.html">{CTA}</a><a class="tlink tlink--light" href="#pricing">Explore memberships</a></div>
      <p class="hero__trust">Free boat check. No contracts. Photos after every visit.</p>
    </div>
    <aside class="notice" aria-label="Example text from Marine Only">
      <div class="notice__card">
        <div class="notice__head"><span class="notice__app" aria-hidden="true"><img src="images/marineonly-mark-ivory.svg" alt=""></span><span class="notice__from">Marine Only</span><span class="notice__dot" aria-hidden="true"></span><time class="notice__time">Sat 7:12 AM</time></div>
        <div class="notice__body">
          <span class="notice__typing" aria-hidden="true"><i></i><i></i><i></i></span>
          <div class="notice__reveal"><p class="notice__msg">Morning! Fuel’s topped off, drinks are on ice and the covers are off. She’s ready when you are.</p>
          <ul class="notice__checks"><li>{CHECK}Fueled</li><li>{CHECK}Iced</li><li>{CHECK}Covers off</li></ul></div>
        </div>
      </div>
      <p class="notice__label">Example text before a trip</p>
    </aside>
  </div>
</header>'''

DO = [("Keep it clean", "Washes, rinses and interior wipe-downs."),
      ("Keep it running", "Batteries, bilge, engines and lift checked every visit."),
      ("Handle the hassle", "We book mechanics, detailers and fuel, and meet them at your dock."),
      ("Get it ready", "Fueled, iced and uncovered before you go. Cleaned up after.")]

HOME_FAQ = [("Is there a contract?", "No. Memberships are month to month. Switch plans or cancel anytime."),
 ("Is the boat check really free?", "Yes. We come to your dock or slip, look the boat over and send you a photo report. No obligation."),
 ("What if I'm not in Florida?", "That's who we're built for. You get a photo report after every visit and a text when something needs you, and we'll have the boat ready when you're back."),
 ("What size boats do you take?", "Membership prices are for boats up to 30 feet. Bigger boats get a price at the free check, based on the time they need."),
 ("What isn't included?", "Fuel, parts, repairs and outside services. We always tell you the price first and only go ahead with your OK."),
 ("What areas do you cover?", "Southwest Florida, from Punta Gorda and Cape Coral down through Fort Myers, Bonita, Naples and Marco Island. Not sure? Just ask.")]
home = hero + f'''
<main>
<section class="sec" id="what-we-do" aria-labelledby="do-h"><div class="wrap do">
  <div class="do__photo" data-reveal="zoom"><img src="{img('lift', 1000)}" alt="Center console tied up at a private dock" loading="lazy"></div>
  <div>
    <h2 class="h2" data-reveal id="do-h">Everything your boat needs, one call.</h2>
    <p class="lead">Whether you’re out every weekend or gone for the summer.</p>
    <ul class="do__list" data-reveal="stagger">{"".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in DO)}</ul>
  </div>
</div></section>

<section class="sec navy" id="how" aria-labelledby="how-h"><div class="wrap">
  <h2 class="h2" data-reveal id="how-h">How it works</h2>
  <ol class="steps" data-reveal="steps">
    <li><span class="steps__n">1</span><h3>Free boat check</h3><p>We come to your dock and look your boat over. You get a photo report.</p></li>
    <li><span class="steps__n">2</span><h3>Pick a plan</h3><p>Choose how often we visit and how much we handle.</p></li>
    <li><span class="steps__n">3</span><h3>We take it from there</h3><p>Regular visits, a report after each one, and a text when something needs you.</p></li>
  </ol>
</div></section>

<section class="sec" id="pricing" aria-labelledby="price-h"><div class="wrap">
  <div class="price-head" data-reveal><div><h2 class="h2" id="price-h">Simple monthly memberships</h2><p class="lead">No contracts. Change or cancel anytime.</p></div>
    <a class="tlink" href="pricing.html">Compare memberships and add-ons</a></div>
  {plans_html()}
  <p class="fine" data-reveal>Prices are for boats up to 30 feet. Bigger boats are quoted at your free check. Fuel, parts and outside repairs are billed separately, only with your OK.</p>
</div></section>

<section class="sec paper" id="reports" aria-labelledby="rep-h"><div class="wrap rep">
  <div>
    <h2 class="h2" data-reveal id="rep-h">See your boat from anywhere.</h2>
    <p class="lead">After every visit you get a short report with photos, so you always know how it’s doing.</p>
    <ul class="rep__points" data-reveal="stagger"><li>Photos of your boat</li><li>What we checked and did</li><li>Anything that needs attention</li></ul>
  </div>
  <div>
    <article class="report" data-reveal="report" aria-label="Sample visit report">
      <div class="report__top"><img class="report__logo" src="images/marineonly-logo-navy.svg" alt="Marine Only" width="112" height="22"><p class="report__meta">Visit report<br>Mon, Mar 9 · 10:00 AM</p></div>
      <div class="report__title"><h3>34′ center console</h3><span class="ok">All good</span></div>
      <div class="report__photos"><span class="scan" aria-hidden="true"></span><img src="{img('lift', 600)}" alt="Boat at its dock" loading="lazy"><img src="{img('helm', 300)}" alt="Helm" loading="lazy"><img src="{img('outboard', 300)}" alt="Outboard engine" loading="lazy"></div>
      <div class="report__rows"><div><span>Batteries</span><span>12.7 V</span></div><div><span>Bilge</span><span>Dry, pump tested</span></div><div><span>Engine hours</span><span>412.3</span></div><div><span>Lift and lines</span><span>Good</span></div></div>
      <p class="report__note"><b>One thing to look at</b>The battery charger shows a fault light. Want us to book an electrician?</p>
    </article>
    <p class="report__sample">Sample report.</p>
  </div>
</div></section>

<section class="sec navy" id="area" aria-labelledby="area-h"><div class="wrap area">
  <div>
    <h2 class="h2" id="area-h" data-reveal>Across Southwest Florida.</h2>
    <p class="lead">Private docks, lifts, community slips and marinas, from Punta Gorda down to Marco Island.</p>
    <ul class="area__towns" data-reveal="stagger">{"".join(f"<li>{t[0]}</li>" for t in TOWNS)}</ul>
    <p class="area__ask">Not sure we cover you? <a class="tlink tlink--light" href="{CONTACT['phone_href']}">Call or text {CONTACT['phone']}</a></p>
  </div>
  <div class="area__map" data-reveal="zoom">{service_map()}</div>
</div></section>

<section class="sec" id="faq" aria-labelledby="faq-h"><div class="wrap split">
  <div><h2 class="h2" id="faq-h" data-reveal>Questions</h2><p class="lead">Anything else, just ask.</p></div>
  <div class="faq" data-reveal="stagger">{"".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in HOME_FAQ)}</div>
</div></section>
''' + CLOSING + "\n</main>"
page("index.html", f"Marine Only | Boat care and management in {AREA}, FL",
     f"Boat cleaning, checks, maintenance and trip prep in {AREA}, Florida. Simple monthly plans from $299. Book a free boat check.", home)

# ---------------------------------------------------------------- Pricing
rows = [("Visits a month", "2", "4", "4"), ("Checks and photo report", 1, 1, 1), ("Light interior clean", 1, 1, 1),
        ("Hurricane plan", 1, 1, 1), ("Freshwater rinse", 0, "Monthly", 0), ("Full exterior wash", 0, 0, "Monthly"),
        ("Engine run and flush", 0, 1, 1), ("We book repairs and fuel", 0, 1, 1), ("Trip prep", 0, "1 a month", "2 a month"),
        ("Cleanup after trips", 0, 0, "2 a month"), ("Drinks and ice stocked", 0, 0, 1), ("Storm scheduling", "Standard", "Priority", "First")]
def cell(v):
    if v == 1: return '<td><span class="yes" aria-label="Included">✓</span></td>'
    if v == 0: return '<td><span class="no" aria-label="Not included">–</span></td>'
    return f"<td>{v}</td>"
table = "".join(f'<tr><th scope="row">{r[0]}</th>{"".join(cell(v) for v in r[1:])}</tr>' for r in rows)
addons = [("Extra visit", "$95"), ("Trip prep", "$125"), ("Cleanup after a trip", "$150"), ("Engine flush", "$65"),
          ("Exterior wash", "$6 / ft"), ("Full wash", "$10 / ft"), ("Hurricane prep", "From $399"),
          ("Post-storm check", "From $149"), ("Detailing, repairs, bottom cleaning", "Quoted")]
faqs = [("What isn’t included?", "Fuel, parts, repairs and outside services. We always tell you the price first and only go ahead with your OK."),
        ("My boat is over 30 feet.", "No problem. We’ll give you a price at your free boat check, based on the time your boat actually needs."),
        ("Do I need to be in Florida?", "No. Lots of owners are away for months. You get reports and texts, and we’ll have the boat ready when you’re back."),
        ("Is there a contract?", "No. Plans are month to month. Switch or cancel anytime.")]
pricing = head("pricing.html", "Memberships", "Pick how much you want us to handle. No contracts.") + f'''
<main>
<section class="sec"><div class="wrap">{plans_html()}
  <p class="fine">Prices are for boats up to 30 feet. Fuel, parts and outside repairs are billed separately, only with your OK.</p></div></section>
<section class="sec paper"><div class="wrap">
  <h2 class="h2" data-reveal>Compare memberships</h2>
  <div class="compare-wrap"><table class="compare"><thead><tr><th scope="col"><span class="vh">Feature</span></th><th scope="col">Essential<small>$299</small></th><th scope="col" class="pick">Signature<small>${now_price("signature","599")}</small></th><th scope="col">Reserve<small>$999</small></th></tr></thead><tbody>{table}</tbody></table></div>
</div></section>
<section class="sec"><div class="wrap split">
  <div><h2 class="h2">Add-ons</h2><p class="lead">Need a little extra? Add it anytime.</p></div>
  <ul class="list" data-reveal="stagger">{"".join(f"<li><span>{a}</span><span>{b}</span></li>" for a, b in addons)}</ul>
</div></section>
<section class="sec paper"><div class="wrap split">
  <div><h2 class="h2">Questions</h2></div>
  <div class="faq" data-reveal="stagger">{"".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faqs)}</div>
</div></section>
</main>''' + CLOSING
page("pricing.html", "Memberships | Marine Only", f"Marine Only boat care plans from $299 a month in {AREA}, Florida.", pricing)

# ---------------------------------------------------------------- Hurricane
hur = head("hurricane-preparedness.html", "Hurricane prep", "Every plan comes with a storm plan for your boat. When a storm is coming, we carry it out.") + f'''
<main>
<section class="sec"><div class="wrap split">
  <div><h2 class="h2">Your storm plan</h2><p class="lead">Made with you before the season starts.</p></div>
  <ul class="rows" data-reveal="stagger">
    <li><h3>Where the boat goes</h3><p>On the lift, into storage, or hauled out.</p></li>
    <li><h3>How it’s secured</h3><p>Lines, canvas, loose gear, batteries.</p></li>
    <li><h3>Who to call</h3><p>Your contacts, and what we can do if we can’t reach you.</p></li>
    <li><h3>Your insurance</h3><p>Any rules your insurer has, so we follow them.</p></li>
  </ul>
</div></section>
<section class="sec navy"><div class="wrap split">
  <div><h2 class="h2">When a storm is coming</h2></div>
  <ul class="rows" data-reveal="stagger">
    <li><h3>We call you</h3><p>We confirm the plan and get you on the schedule. Signature and Reserve go first.</p></li>
    <li><h3>We prep the boat</h3><p>Canvas off, gear stowed, boat secured or moved. Photos before and after.</p></li>
    <li><h3>We check it after</h3><p>Once it’s safe, we inspect the boat and send you photos.</p></li>
  </ul>
</div></section>
<section class="sec"><div class="wrap split">
  <div><h2 class="h2">Pricing</h2></div>
  <div><ul class="list" data-reveal="stagger"><li><span>Storm plan</span><span>Included in every plan</span></li><li><span>Hurricane prep</span><span>From $399</span></li><li><span>Post-storm check</span><span>From $149</span></li><li><span>Hauling and storage</span><span>Quoted</span></li></ul>
  <p class="note">Prep depends on safe conditions and availability. No prep can guarantee a boat won’t be damaged.</p></div>
</div></section>
</main>''' + CLOSING
page("hurricane-preparedness.html", "Hurricane prep | Marine Only", f"Hurricane plans, storm prep and post-storm checks for boats in {AREA}, Florida.", hur)

# ---------------------------------------------------------------- About
about = head("about.html", "Local boaters, looking after your boat.", "Marine Only was started by a Southwest Florida boat owner who knows how much work a boat really is.") + f'''
<main>
<section class="sec"><div class="wrap split">
  <div class="portrait"><img src="{img('helm', 1000)}" alt="Helm and throttles of a center console" loading="lazy"></div>
  <div class="prose">
    <h2 class="h2" style="margin-bottom:28px">Why we started</h2>
    <p>Salt, sun, storms, batteries, lifts, fuel, mechanics. Owning a boat here is great, but keeping up with it is a second job. And a lot of owners are gone half the year.</p>
    <p>Marine Only was founded by Ahren Reistad, a local boat owner and fisherman. Before this, he founded Boats &amp; Buyers, an online boat marketplace acquired by Off The Hook Yacht Sales.</p>
    <p>The idea is simple: one person to call for your boat, who shows up when we say we will and tells you straight.</p>
  </div>
</div></section>
<section class="sec navy"><div class="wrap split">
  <div><h2 class="h2">How we work</h2></div>
  <ul class="rows" data-reveal="stagger">
    <li><h3>We show up</h3><p>On time, every time, and we treat your dock like it’s our own.</p></li>
    <li><h3>We tell you straight</h3><p>Photos after every visit. If something needs a specialist, we say so.</p></li>
    <li><h3>No surprise bills</h3><p>Clear monthly pricing. Anything extra gets your OK first.</p></li>
  </ul>
</div></section>
<section class="sec"><div class="wrap split">
  <div><h2 class="h2">Where we work</h2></div>
  <div class="prose"><p>Across {AREA}, from Punta Gorda to Marco Island: private docks, lifts, community slips and marinas. Not sure we cover you? Call or text {CONTACT['phone']}.</p></div>
</div></section>
</main>''' + CLOSING
page("about.html", "About | Marine Only", f"Marine Only is a local boat care company in {AREA}, founded by Ahren Reistad.", about)

# ---------------------------------------------------------------- Free boat check (form)
c = CONTACT
form = head("free-boat-check.html", "Book a free boat check", "Tell us about your boat. We’ll call to set up a time at your dock.").replace(
    '<a class="btn btn--ghost" href="free-boat-check.html">Book a free boat check</a>', "") + f'''
<main>
<section class="sec"><div class="wrap form-wrap">
  <form id="check-form" name="consultation" method="POST" action="/thanks" data-netlify="true" netlify-honeypot="bot-field" novalidate>
    <input type="hidden" name="form-name" value="consultation">
    <p hidden><label>Leave this empty <input name="bot-field"></label></p>
    <div class="form-body">
      <div class="fields">
        <div class="field"><label for="f-name">Name</label><input id="f-name" name="name" autocomplete="name" required><p class="err" aria-live="polite"></p></div>
        <div class="field"><label for="f-phone">Phone</label><input id="f-phone" name="phone" type="tel" autocomplete="tel" required><p class="err" aria-live="polite"></p></div>
        <div class="field field--full"><label for="f-email">Email <small>(optional)</small></label><input id="f-email" name="email" type="email" autocomplete="email"></div>
        <div class="field"><label for="f-boat">Boat <small>(optional)</small></label><input id="f-boat" name="boat" placeholder="Make and length, e.g. 28′ Grady-White"></div>
        <div class="field"><label for="f-kept">Where is it kept? <small>(optional)</small></label><select id="f-kept" name="kept"><option value="">Select</option><option>Dock or lift at home</option><option>Community or condo slip</option><option>Marina</option><option>Trailer or dry storage</option><option>Other</option></select></div>
        <div class="field field--full"><label for="f-plan">Membership you’re interested in <small>(optional)</small></label><select id="f-plan" name="membership"><option value="unsure">Not sure yet</option><option value="essential">Essential, $299</option><option value="signature">Signature, ${now_price("signature","599")}</option><option value="reserve">Reserve, $999</option></select></div>
        <div class="field field--full"><label for="f-notes">Anything else? <small>(optional)</small></label><textarea id="f-notes" name="notes" placeholder="Neighborhood or marina, when you’re in town, what you need help with."></textarea></div>
      </div>
      <div class="form-actions"><button class="btn btn--dark" type="submit">{CTA}</button><p>We’ll only use this to contact you.</p></div>
      <p class="form-fail" role="alert" hidden>That didn’t send. Please try again, or call {c['phone']}.</p>
    </div>
    <div class="form-done" role="status" tabindex="-1"><h2>Got it. Talk soon.</h2><p>We’ll call you to set up a time. You can also reach us at {c['phone']}.</p></div>
  </form>
  <aside class="aside">
    <h2>What happens next</h2>
    <ol><li><b>We call you</b>Usually the same day.</li><li><b>We check your boat</b>Free, at your dock or slip.</li><li><b>You get a report</b>Photos, notes and a plan recommendation.</li></ol>
    <div class="aside__contact"><p>Rather talk now? Call or text.</p><a class="tlink" href="{c['phone_href']}">{c['phone']}</a><a class="tlink" href="{c['email_href']}">{c['email']}</a></div>
  </aside>
</div></section>
</main>'''
page("free-boat-check.html", "Book a free boat check | Marine Only", f"Book a free boat check at your dock in {AREA}, Florida.", form, mbar=False)

# ---------------------------------------------------------------- Privacy
privacy = head("privacy.html", "Privacy policy", "Last updated December 14, 2026.") + f'''
<main>
<section class="sec"><div class="wrap prose" style="max-width:760px">
<p>Marine Only ("we") respects your privacy. This page explains what we collect and how we use it.</p>
<h2 class="h2" style="font-size:28px;margin-top:40px">What we collect</h2>
<p>When you fill out a form on this website or on Facebook or Instagram, we collect what you enter: your name, phone number, email, and details about your boat, such as its make, length, where it is kept and your area.</p>
<h2 class="h2" style="font-size:28px;margin-top:40px">How we use it</h2>
<p>Only to contact you about your request, set up a free boat check, and provide and bill the services you choose. We may send occasional updates about our services, and you can ask us to stop at any time.</p>
<h2 class="h2" style="font-size:28px;margin-top:40px">What we don't do</h2>
<p>We do not sell or rent your information. We share it only with services that help us run the business, such as our website and form host, and only as needed to do that.</p>
<h2 class="h2" style="font-size:28px;margin-top:40px">Your choices</h2>
<p>Ask us to update or delete your information anytime by emailing {CONTACT['email']} or calling {CONTACT['phone']}.</p>
</div></section>
</main>'''
page("privacy.html", "Privacy policy | Marine Only", "How Marine Only collects and uses your information.", privacy)

# ---------------------------------------------------------------- Thanks
thanks = head("thanks.html", "Got it. Talk soon.", "Ahren will call you, usually the same day, to set up your free boat check.") + f'''
<main>
<section class="sec"><div class="wrap split">
  <div><h2 class="h2">What happens next</h2></div>
  <div>
    <ul class="rows">
      <li><h3>We call you</h3><p>Usually the same day, from {CONTACT['phone']}. Save the number so you know it's us.</p></li>
      <li><h3>We check your boat</h3><p>Free, at your dock or slip. About 20 minutes.</p></li>
      <li><h3>You get a photo report</h3><p>Photos, what we found and which membership we'd recommend. No pressure.</p></li>
    </ul>
    <div class="closing__cta" style="margin-top:36px"><a class="btn btn--dark" href="{CONTACT['phone_href']}">Call or text {CONTACT['phone']}</a><a class="tlink" href="index.html">Back to home</a></div>
  </div>
</div></section>
</main>'''
page("thanks.html", "Thanks | Marine Only", "Your free boat check request is in.", thanks, mbar=False)

pages_public = ["", "pricing", "hurricane-preparedness", "about", "free-boat-check", "privacy"]
(DIST / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
  "".join(f"  <url><loc>https://marineonly.com/{u}</loc><lastmod>2026-12-15</lastmod></url>\n" for u in pages_public) + "</urlset>\n")
(DIST / "robots.txt").write_text("User-agent: *\nAllow: /\nDisallow: /thanks\n\nSitemap: https://marineonly.com/sitemap.xml\n")

# Old HELM addresses point to the new pages
(DIST / "_redirects").write_text("""/memberships.html   /pricing.html   301
/memberships        /pricing        301
/services.html      /#what-we-do    301
/services           /#what-we-do    301
/service-area.html  /about.html     301
/service-area       /about          301
/consultation.html  /free-boat-check.html 301
/consultation       /free-boat-check 301
""")
print("built", sorted(p.name for p in DIST.glob("*.html")))
