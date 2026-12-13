"""Builds the HELM site into dist/. Shared header, menu and footer live here once.
Edit CONTACT below to replace the contact placeholders everywhere."""
import pathlib, re
ROOT = pathlib.Path(__file__).parent
DIST = ROOT / "dist"

CONTACT = {
    "phone": "(952) 484-1794",
    "phone_href": "tel:+19524841794",
    "email": "ahrenreistad@gmail.com",
    "email_href": "mailto:ahrenreistad@gmail.com",
}

PAGES = [  # (file, nav label)
    ("services.html", "Our Services"),
    ("memberships.html", "Memberships"),
    ("hurricane-preparedness.html", "Hurricane Preparedness"),
    ("service-area.html", "Service Area"),
    ("about.html", "About HELM"),
]

U = "https://images.unsplash.com/photo-"
IMG = {  # Free under the Unsplash License. Replace with your own photography over time.
  "calm":     U + "1780553562886-528452a6b697",  # Nabil Naidu: boat with people on calm water
  "inlet":    U + "1769411596330-d5ea68f07a8f",  # Ruben Gruber: boats running out an inlet
  "sunset":   U + "1782498271011-35dc8e8058b1",  # Mick Kirchman: Key West sunset, small dock
  "naples":   U + "1615779912133-c503e7c3a43a",  # Tamara Malaniy: aerial, Naples beachfront homes
  "helm":     U + "1605050287918-5e2be7797f73",  # Isabela Kronemberger: helm and throttles
  "outboard": U + "1628437450162-53d95e297b0c",  # Drew Taylor: stern rail and outboard
  "lift":     U + "1764030585931-a6504b593acf",  # Ella Wimer: center console at a dock
  "storm":    U + "1584820537082-8e19daff36bd",  # Daniel Lerman: storm over open water
  "marina":   U + "1631655104117-f1cfdf688772",  # Craig Cameron: Panama City dock at sunset
  "gulfdock": U + "1741208625121-b21773b7f035",  # Annie Tray-Gavin: Gulf docks at sunset
  "pier":     U + "1609545402407-399eb6968a0b",  # Richard Sagredo: Naples Pier at sunset, boat heading out
}
def src(key, w=1600, extra=""):
    return f"{IMG[key]}?auto=format&fit=crop&q=72&w={w}{extra}"

def photo(cls, caption, extra="", img=None, w=1600, alt="", pos="50% 50%"):
    if img:
        return f'<figure class="photo has-img {cls}" {extra}><img src="{src(img, w)}" alt="{alt}" loading="lazy" decoding="async" style="object-position:{pos}"></figure>'
    return f'<figure class="photo {cls}" {extra}><figcaption>Photograph to come: {caption}</figcaption></figure>'

def nav(current):
    links = "".join(
        f'<a href="{f}"{" aria-current=\"page\"" if f == current else ""}>{label}</a>' for f, label in PAGES)
    return f'''<nav class="nav" aria-label="Primary">
    <a class="wordmark" href="index.html" aria-label="HELM Marine Management, home"><b>HELM</b><span>Marine Management</span></a>
    <div class="nav-links">{links}</div>
    <a class="btn btn--nav" href="consultation.html">Request a Consultation</a>
    <button class="burger" aria-label="Open menu" aria-expanded="false" aria-controls="menu"><i></i></button>
  </nav>'''

def menu():
    links = "".join(f'<a href="{f}">{label}</a>' for f, label in PAGES)
    return f'''<div class="menu" id="menu" role="dialog" aria-modal="true" aria-label="Menu">
  <div class="menu__top"><a class="wordmark" href="index.html" aria-label="HELM Marine Management, home"><b>HELM</b><span>Marine Management</span></a><button class="menu__close" aria-label="Close menu"></button></div>
  <nav aria-label="Mobile">{links}</nav>
  <div class="menu__foot"><a class="btn btn--primary" href="consultation.html">Request a Consultation</a><p>Serving private docks, lifts and slips in Naples and Southwest Florida.</p></div>
</div>'''

def footer():
    c = CONTACT
    links = "".join(f'<li><a href="{f}">{label}</a></li>' for f, label in PAGES)
    return f'''<footer class="footer">
  <div class="footer__grid">
    <div class="footer__brand"><a class="wordmark" href="index.html" aria-label="HELM Marine Management, home"><b>HELM</b><span>Marine Management</span></a>
      <p class="footer__tag">Boat ownership made easy.</p></div>
    <div><h4>Explore</h4><ul><li><a href="index.html">Home</a></li>{links}</ul></div>
    <div><h4>Members</h4><ul><li><a href="memberships.html#essential">Essential</a></li><li><a href="memberships.html#signature">Signature</a></li><li><a href="memberships.html#reserve">Reserve</a></li><li><a href="memberships.html#additional">Additional services</a></li></ul></div>
    <div><h4>Contact</h4><ul><li><a href="{c['phone_href']}">{c['phone']}</a></li><li><a href="{c['email_href']}">{c['email']}</a></li><li>Naples, Florida</li><li><a href="consultation.html">Request a Consultation</a></li></ul></div>
  </div>
  <div class="footer__base"><span>&copy; 2026 HELM Marine Management. All rights reserved.</span><span>Serving Naples and Southwest Florida</span></div>
</footer>'''

MBAR = '<div class="m-bar" aria-hidden="true"><a class="btn btn--primary" href="consultation.html" tabindex="-1">Request a Consultation</a></div>'

SEARCH = '<meta name="claude:search" content="A multi-page website for a premium private boat management company, with a full-bleed photographic hero, membership pricing, a sample digital service report and a consultation request form. Quiet luxury styling in navy, ivory and champagne with serif headlines. Also called a marketing site or landing page.">'

def page(file, title, desc, body, current=None, mbar=True):
    html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title}</title>
{SEARCH if file=="index.html" else ""}
<meta name="description" content="{desc}">
<link rel="preload" href="fonts/instrument-sans-latin-600-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fonts/instrument-sans-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="css/base.css">
<link rel="stylesheet" href="css/hero.css">
<link rel="stylesheet" href="css/site.css">
<link rel="stylesheet" href="css/brand.css">
</head>
<body>
{body.replace("{{NAV}}", nav(current))}
{footer()}
{MBAR if mbar else ""}
{menu()}
<script src="js/site.js"></script>
</body>
</html>'''
    (DIST / file).write_text(html)

def page_head(current, h1, lede, cap, img=None, pos="50% 50%"):
    return f'''<header class="page-head">
  {photo("", cap, img=img, w=1400, pos=pos)}
  <div class="page-head__fade" aria-hidden="true"></div>
  {{{{NAV}}}}
  <div class="page-head__inner"><h1>{h1}</h1><p>{lede}</p></div>
</header>'''

CLOSING = '''<section class="closing on-navy" aria-labelledby="closing-h">
  ''' + photo("", "", img="pier", w=2400, pos="55% 55%") + '''
  <div class="closing__scrim" aria-hidden="true"></div>
  <div class="closing__inner">
    <h2 id="closing-h">Let’s talk about your boat.</h2>
    <p class="closing__lede">A consultation is a conversation at your dock. We look at your boat, learn how you use it, and recommend the right level of care. There is no obligation.</p>
    <ol class="steps">
      <li>Tell us about your boat and where it’s kept.</li>
      <li>Meet us at your dock for a complimentary walkthrough.</li>
      <li>Receive a recommended membership and start date.</li>
    </ol>
    <div class="closing__actions"><a class="btn btn--primary" href="consultation.html">Request a Consultation</a><a class="link-secondary" href="memberships.html">Explore Memberships</a></div>
  </div>
</section>'''

# ---------------------------------------------------------------- Home
hero = (ROOT / "src/hero.html").read_text()
hero = re.sub(r'<nav class="nav".*?</nav>', "{{NAV}}", hero, flags=re.S)
hero = hero.replace('href="#consultation"', 'href="consultation.html"')

TIERS = [
    ("essential", "Essential", "", "299", "Proactive care and peace of mind while you’re away.",
     ["Two scheduled visits a month", "Light interior care at every visit", "Battery, bilge, engine and electrical checks",
      "Dock and lift inspection", "Photo report after every visit", "Hurricane preparedness plan"]),
    ("signature", "Signature", "Most chosen", "599", "Active management, so your boat is maintained and ready.",
     ["Four scheduled visits a month", "Everything in Essential", "Monthly freshwater rinse", "Maintenance scheduling and vendor coordination",
      "Fueling coordination", "One pre-departure preparation a month", "Priority hurricane scheduling"]),
    ("reserve", "Reserve", "", "999", "A private concierge for your entire boating experience.",
     ["Four scheduled visits a month", "Everything in Signature", "Monthly full exterior wash", "Two pre-departure preparations a month",
      "Two post-trip cleanups a month", "Drinks and ice stocked before departures", "Highest priority scheduling"]),
]

def tiers_html(cta=True, ids=False):
    out = []
    for key, name, note, price, summ, items in TIERS:
        feat = " tier--featured" if key == "signature" else ""
        btn = ("btn--primary" if feat else "btn--navy")
        lis = "".join(f"<li>{i}</li>" for i in items)
        out.append(f'''<article class="tier{feat}"{f' id="{key}"' if ids else ''}>
      <h3 class="tier__name">{name}</h3><p class="tier__note">{note}</p>
      <p class="tier__price"><span class="tier__from">From</span><br>${price}<small>/ month</small></p>
      <p class="tier__sum">{summ}</p><ul>{lis}</ul>
      {f'<div class="tier__cta"><a class="btn {btn}" href="consultation.html?membership={key}">Discuss {name}</a></div>' if cta else ''}
    </article>''')
    return '<div class="tiers">' + "".join(out) + "</div>"

home = hero.replace('href="#memberships"', 'href="#memberships"') + '''
<main>
<section class="section wrap" id="experience" aria-labelledby="week-h">
  <div class="week">
    <div class="week__intro">
      <p class="kicker">The HELM experience</p>
      <h2 class="h2" id="week-h">Your Week, Handled.</h2>
      <p class="intro">Here is what an ordinary week looks like when HELM looks after your boat. You’re in Chicago until Friday night. On Saturday morning, you go boating.</p>
    </div>
    <ol class="week__list">
      <li class="week__day"><p class="week__when">Monday<small>10:00 AM</small></p><div class="week__what"><h3>Scheduled inspection</h3><p>Batteries, bilge, engines, lift and lines checked. The interior is wiped down and your photo report arrives before lunch.</p></div></li>
      <li class="week__day"><p class="week__when">Tuesday<small>2:30 PM</small></p><div class="week__what"><h3>A small issue, caught early</h3><p>The report notes a weak battery charger. We book a marine electrician for Thursday and confirm the details with you by message.</p></div></li>
      <li class="week__day"><p class="week__when">Thursday<small>9:00 AM</small></p><div class="week__what"><h3>Repair, supervised</h3><p>We meet the electrician at your dock, document the work and update your vessel’s service history.</p></div></li>
      <li class="week__day"><p class="week__when">Friday<small>4:00 PM</small></p><div class="week__what"><h3>Departure preparation</h3><p>Fuel is delivered to your dock, the boat is rinsed, and your preferences are noted for the morning.</p></div></li>
      <li class="week__day week__day--finale">
        <div class="week__finale-row"><p class="week__when">Saturday<small>7:12 AM</small></p><div class="week__what"><h3>Ready when you are</h3><p>Covers off, cooler stocked, readiness confirmed. You walk down to the dock and leave.</p></div></div>
        ''' + photo("", "", img="inlet", w=1800, alt="Boats heading out through an inlet on a bright morning", pos="50% 55%") + '''
      </li>
    </ol>
  </div>
</section>

<section class="section wrap on-navy" id="services" aria-labelledby="services-h">
  <div class="services__head">
    <h2 class="h2" id="services-h">One company for everything your boat needs.</h2>
    <p class="intro">HELM brings together the routine care, the coordination and the personal details of boat ownership, with one point of contact who knows your boat.</p>
  </div>
  <div class="service"><h3 class="h3">Vessel Care</h3><p class="service__desc">Scheduled visits that keep your boat clean, checked and protected from the salt, sun and humidity of Southwest Florida.</p>
    <ul class="service__list"><li>System inspections</li><li>Light interior care</li><li>Freshwater rinses and washes</li><li>Engine exercise and flushing</li></ul></div>
  <div class="service"><h3 class="h3">Vessel Management</h3><p class="service__desc">We coordinate the people your boat depends on and keep a complete record of everything done to it.</p>
    <ul class="service__list"><li>Maintenance scheduling</li><li>Vendor coordination</li><li>Fueling coordination</li><li>Service history</li></ul></div>
  <div class="service"><h3 class="h3">Private Concierge</h3><p class="service__desc">Tell us when you want to go out. We prepare the boat, stock it the way you like and reset it when you return.</p>
    <ul class="service__list"><li>Pre-departure preparation</li><li>Provisioning</li><li>Post-trip cleanup</li><li>Appointment management</li></ul></div>
  <p class="services__note">Every membership includes a personalized hurricane preparedness plan. <a class="link-secondary" href="hurricane-preparedness.html">Hurricane Preparedness</a> <a class="link-secondary" href="services.html">All services</a></p>
</section>

<section class="section wrap" id="memberships" aria-labelledby="tiers-h">
  <div class="tiers__head">
    <p class="kicker">Memberships</p>
    <h2 class="h2" id="tiers-h">Choose how much you’d like us to handle.</h2>
    <p class="intro">Essential watches over your boat. Signature manages it. Reserve takes care of the whole experience.</p>
  </div>
  ''' + tiers_html() + '''
  <div class="tiers__foot"><span>Starting prices for boats up to 30 feet. Pricing for larger boats is confirmed at your consultation.</span><a class="textlink" href="memberships.html">Compare memberships in detail</a></div>
</section>

<section class="section wrap on-sand" id="reporting" aria-labelledby="report-h">
  <div class="report-sec">
    <div class="report-sec__copy">
      <p class="kicker">Digital reporting</p>
      <h2 class="h2" id="report-h">Know exactly how your boat is doing.</h2>
      <p class="intro">After every visit, you receive a written report with photographs, readings and anything that needs attention. Wherever you are.</p>
      <ul>
        <li><b>Photographs</b> of the boat as we found it and left it</li>
        <li><b>Completed tasks</b> and system readings</li>
        <li><b>Overall condition</b> at a glance</li>
        <li><b>Recommendations</b> with a clear next step</li>
      </ul>
    </div>
    <article class="report" aria-label="Sample HELM service report">
      <div class="report__top"><span class="wordmark"><b>HELM</b><span>Marine Management</span></span>
        <p class="report__meta">Service report<br>Monday, March 9, 10:00 AM<br>Technician: J. Alvarez</p></div>
      <div class="report__title"><h3>“Second Wind”, 34′ center console</h3><span class="status status--good">Good condition</span></div>
      <div class="report__photos">''' + photo("", "", img="lift", w=700, alt="Boat at its dock") + photo("", "", img="helm", w=400, alt="Helm station") + photo("", "", img="outboard", w=400, alt="Outboard engine") + '''</div>
      <div class="report__grid">
        <div><h4>Readings</h4><div class="readings">
          <div><span>House battery</span><span>12.7 V</span></div><div><span>Start battery</span><span>12.6 V</span></div>
          <div><span>Engine hours</span><span>412.3</span></div><div><span>Bilge</span><span>Dry, pump tested</span></div></div></div>
        <div><h4>Completed</h4><ul class="tasks"><li>Battery and charging check</li><li>Bilge pump and float switch</li><li>Engine visual inspection</li><li>Dock, lift and lines</li><li>Interior wiped down</li></ul></div>
      </div>
      <p class="report__rec"><b>Attention recommended</b>Battery charger shows an intermittent fault light. We recommend a marine electrician inspect it. Reply to approve and we’ll schedule it.</p>
    </article>
    <p class="report__sample">Sample report. Names and readings are illustrative.</p>
  </div>
</section>

<section class="serve" id="who-we-serve" aria-labelledby="serve-h">
  ''' + photo("", "", img="naples", w=1600, alt="Aerial view of waterfront homes along the Naples coast") + '''
  <div class="serve__body">
    <p class="kicker">Who we serve</p>
    <h2 class="h2" id="serve-h">Wherever your boat is kept.</h2>
    <p class="intro">HELM looks after privately owned recreational boats, most often center consoles and express cruisers between 25 and 45 feet.</p>
    <ul class="berths">
      <li><b>Private residential docks</b><span>The heart of what we do, from Port Royal to Vanderbilt Beach.</span></li>
      <li><b>Boat lifts</b><span>Visual lift checks at every visit, and coordination with lift specialists.</span></li>
      <li><b>Deeded boat slips</b><span>Community and condominium slips managed with the same standards.</span></li>
      <li><b>Marinas</b><span>Care and coordination for boats kept in a Southwest Florida marina.</span></li>
    </ul>
    <div class="area"><h3>Service area</h3><p>We currently serve Naples, including Port Royal, Aqualane Shores, Royal Harbor, Old Naples, the Moorings, Park Shore, Vanderbilt Beach, Pelican Bay and Naples Bay, with more of Southwest Florida to follow.</p>
      <a class="textlink" href="service-area.html">View the service area</a></div>
  </div>
</section>

<section class="section wrap" id="about" aria-labelledby="about-h">
  <div class="about">
    <h2 class="about__quote" id="about-h">We started HELM because owning a boat in Southwest Florida should feel like a pleasure, not a second job.</h2>
    ''' + photo("about__portrait", "", img="helm", w=1000, alt="Helm and throttles of a center console", pos="40% 50%") + '''
    <div class="about__body">
      <p>HELM was founded by Ahren Reistad, a Southwest Florida boat owner and fisherman. He previously founded Boats &amp; Buyers, an online boat marketplace that was acquired by Off The Hook Yacht Sales, and has spent years working with dealers, brokers and owners across the marine industry.</p>
      <p>HELM brings that experience to the everyday side of ownership: consistent care, honest reporting and one person who answers when you call.</p>
      <a class="textlink" href="about.html">About HELM</a>
    </div>
    <div class="standards">
      <div><h3>Uniformed and on time</h3><p>Our team arrives presentable, punctual and respectful of your home.</p></div>
      <div><h3>Standardized care</h3><p>Every visit follows a checklist written for your specific boat.</p></div>
      <div><h3>Qualified partners</h3><p>Specialized work goes to qualified marine professionals we supervise.</p></div>
      <div><h3>Clear communication</h3><p>Photo reports, transparent pricing and quick replies.</p></div>
    </div>
  </div>
</section>
''' + CLOSING + '''
</main>'''
page("index.html", "HELM Marine Management | Private boat management in Naples, Florida",
     "Routine vessel inspections, maintenance coordination, fueling and departure preparation for boats kept at private docks in Southwest Florida.",
     home, current="index.html")

# ---------------------------------------------------------------- Our Services
svc_rows = [
  ("Vessel Care", "Scheduled visits that keep your boat clean, checked and protected.",
   ["Battery voltage and charging checks", "Bilge pump and float switch checks", "Visual engine, electrical, hull and canvas inspections",
    "Dock and boat lift inspections", "Water intrusion, mold and mildew checks", "Light interior care at every visit",
    "Freshwater rinse (Signature) or full exterior wash (Reserve)", "Engine exercise and flushing where appropriate and authorized"]),
  ("Vessel Management", "Coordination and records, so nothing about your boat is left to memory.",
   ["Preventative maintenance reminders", "Maintenance scheduling and coordination", "Third-party vendor coordination and supervision",
    "Fueling coordination with dock delivery where available", "Service and maintenance history", "Digital reports with photographs after every visit"]),
  ("Private Concierge", "The personal details that make a day on the water effortless.",
   ["Pre-departure preparation and readiness confirmation", "Drinks, ice and provisioning to your preferences", "Post-trip cleanup and reset",
    "Vendor appointment management", "A preference profile for your family and your boat"]),
]
rows = "".join(f'<li><div><h3>{n}</h3></div><div><p>{d}</p><ul>{"".join(f"<li>{i}</li>" for i in items)}</ul></div></li>' for n, d, items in svc_rows)
services = page_head("services.html", "Our Services", "Routine care, management and personal concierge for privately owned boats, coordinated by one team that knows your boat.",
    "", img="helm", pos="40% 50%") + f'''
<main>
<section class="section wrap"><div class="split">
  <div class="split__side"><h2 class="h2">What we do</h2><p class="intro">Most services are included in a membership. Anything specialized is handled by qualified partners we coordinate and supervise.</p></div>
  <div class="split__main"><ul class="rows">{rows}</ul></div>
</div></section>
<section class="section wrap on-navy"><div class="split">
  <div class="split__side"><h2 class="h2">What we coordinate</h2><p class="intro">We work with qualified, insured specialists for anything beyond routine care. You approve the work and pricing first, and we document it.</p></div>
  <div class="split__main"><ul class="rows">
    <li><h3>Mechanical</h3><p>Annual engine service, outboard repairs and diagnostics.</p></li>
    <li><h3>Electrical and electronics</h3><p>Marine electricians, battery replacement and electronics installation.</p></li>
    <li><h3>Lifts and docks</h3><p>Boat lift maintenance, repair and adjustment.</p></li>
    <li><h3>Detailing and hull</h3><p>Full detailing, waxing, bottom cleaning and diving.</p></li>
    <li><h3>Canvas and upholstery</h3><p>Covers, enclosures and upholstery repair.</p></li>
    <li><h3>Transport and storage</h3><p>Boat relocation, hauling and hurricane storage.</p></li>
  </ul></div>
</div></section>
<section class="section wrap"><div class="split">
  <div class="split__side"><h2 class="h2">What we don’t do</h2></div>
  <div class="split__main prose"><p>We don’t perform mechanical, electrical or transport work beyond our qualifications. Our inspections are routine visual and functional checks, not a marine survey, and they don’t guarantee mechanical condition. When something needs a specialist, we’ll say so and arrange one.</p>
  <p><a class="textlink" href="memberships.html">See what each membership includes</a></p></div>
</div></section>
</main>''' + CLOSING
page("services.html", "Our Services | HELM Marine Management", "Vessel care, vessel management and private concierge services for boats in Naples and Southwest Florida.", services, "services.html")

# ---------------------------------------------------------------- Memberships
feat = [
  ("Scheduled visits per month", "2", "4", "4"), ("Light interior care every visit", 1, 1, 1), ("System inspections and photo reports", 1, 1, 1),
  ("Hurricane preparedness plan", 1, 1, 1), ("Dedicated point of contact", 1, 1, 1), ("Monthly freshwater rinse", 0, 1, "Full wash"),
  ("Engine exercise and flushing", 0, 1, 1), ("Electronics checks", 0, 1, 1), ("Maintenance scheduling and coordination", 0, 1, 1),
  ("Fueling coordination", 0, 1, 1), ("Pre-departure preparations per month", 0, "1", "2"), ("Post-trip cleanups per month", 0, 0, "2"),
  ("Drinks and ice before departures", 0, 0, 1), ("Provisioning and vendor appointments", 0, 0, 1), ("Monthly comprehensive condition report", 0, 0, 1),
  ("Hurricane scheduling", "Standard", "Priority", "Highest priority"),
]
def cell(v, i):
    cls = ' class="col-feat"' if i == 1 else ""
    if v == 1: return f'<td{cls}><span class="yes" role="img" aria-label="Included"></span></td>'
    if v == 0: return f'<td{cls}><span class="no" aria-label="Not included">–</span></td>'
    return f"<td{cls}>{v}</td>"
trs = "".join(f'<tr><th scope="row">{r[0]}</th>{"".join(cell(v, i) for i, v in enumerate(r[1:]))}</tr>' for r in feat)
extras = [("Additional vessel inspection", "$95"), ("Additional pre-departure preparation", "$125"), ("Additional post-trip cleanup", "$150"),
          ("Additional engine flushing", "$65"), ("Routine exterior wash", "$6 per foot"), ("Comprehensive wash", "$10 per foot"),
          ("Seasonal preparation or recommissioning", "$250"), ("Maintenance appointment supervision", "$100 per hour"),
          ("Hurricane preparation", "From $399"), ("Post-storm inspection", "From $149"),
          ("Detailing, repairs, bottom cleaning, relocation", "Quoted individually")]
pl = "".join(f"<li><span>{a}</span><span>{b}</span></li>" for a, b in extras)
faqs = [
  ("What does a membership not include?", "Fuel, parts, repairs, third-party services and major maintenance are billed separately, at the price you approve. We always tell you when work is done by a partner."),
  ("How is pricing set for larger boats?", "Advertised prices apply to boats up to about 30 feet. Larger or more complex boats, such as those with multiple engines, are priced at your consultation based on the time your boat actually needs."),
  ("Do I need to be in Florida?", "No. Many members live elsewhere for part of the year. Reports and messages keep you informed, and we can prepare the boat for your arrival."),
  ("Can I change memberships?", "Yes. If the way you use your boat changes, we’ll recommend the membership that fits."),
  ("Is hurricane preparation included?", "Every membership includes a personalized storm plan. The preparation work itself is billed separately when a storm threatens, with priority scheduling for Signature and Reserve members."),
]
faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faqs)
mem = page_head("memberships.html", "Memberships", "Three levels of care, from watching over your boat to managing your entire boating experience.",
    "", img="lift", pos="40% 50%") + f'''
<main>
<section class="section wrap">{tiers_html(ids=True)}
  <div class="tiers__foot"><span>Starting prices for boats up to 30 feet. Fuel, parts and third-party services are billed separately.</span></div>
</section>
<section class="section wrap on-sand"><h2 class="h2" style="margin-bottom:40px">Compare memberships</h2>
  <div class="compare-wrap"><table class="compare"><thead><tr><th scope="col"><span class="visually-hidden">Feature</span></th>
  <th scope="col">Essential<small>From $299</small></th><th scope="col" class="col-feat">Signature<small>From $599</small></th><th scope="col">Reserve<small>From $999</small></th></tr></thead>
  <tbody>{trs}</tbody></table></div>
</section>
<section class="section wrap" id="additional"><div class="split">
  <div class="split__side"><h2 class="h2">Additional services</h2><p class="intro">Available to members whenever you need a little more.</p></div>
  <div class="split__main"><ul class="pricelist">{pl}</ul></div>
</div></section>
<section class="section wrap on-sand" style="padding-top:0"><div class="split" style="padding-top:clamp(88px,11vw,160px)">
  <div class="split__side"><h2 class="h2">Questions</h2></div>
  <div class="split__main faq">{faq}</div>
</div></section>
</main>''' + CLOSING
page("memberships.html", "Memberships | HELM Marine Management", "HELM Essential, Signature and Reserve memberships for boat owners in Naples, Florida.", mem, "memberships.html")

# ---------------------------------------------------------------- Hurricane
hur = page_head("hurricane-preparedness.html", "Hurricane Preparedness", "A personalized storm plan for your boat, prepared before the season and carried out when it matters.",
    "", img="storm", pos="50% 50%") + '''
<main>
<section class="section wrap"><div class="split">
  <div class="split__side"><h2 class="h2">Your storm plan</h2><p class="intro">Included with every membership. Written with you before the season begins and kept in your vessel profile.</p></div>
  <div class="split__main"><ul class="rows">
    <li><h3>Where the boat goes</h3><p>Your preferred storm location: on the lift, at a storage facility, or hauled by an approved transport provider.</p></li>
    <li><h3>How it’s secured</h3><p>Lift configuration, lines, canvas and cover removal, loose equipment, and battery and electrical considerations.</p></li>
    <li><h3>Who decides</h3><p>Your contact details, emergency contacts, and how you authorize us to act when you can’t be reached.</p></li>
    <li><h3>Insurance</h3><p>Your policy details and any hurricane requirements your insurer sets, so preparations follow them.</p></li>
  </ul></div>
</div></section>
<section class="section wrap on-navy"><div class="split">
  <div class="split__side"><h2 class="h2">When a storm threatens</h2></div>
  <div class="split__main"><ol class="timeline">
    <li><h3>Before the season</h3><p>We review your plan, confirm storage and transport arrangements, and note anything that needs attention.</p></li>
    <li><h3>When a storm is forecast</h3><p>We contact you, confirm your plan and schedule preparation. Signature and Reserve members are scheduled first.</p></li>
    <li><h3>Preparation</h3><p>Canvas and loose items removed, the boat secured or moved according to your plan, and its condition photographed.</p></li>
    <li><h3>After the storm</h3><p>When it’s safe, we inspect the boat and send photographs, visible damage and recommendations for professional evaluation.</p></li>
  </ol></div>
</div></section>
<section class="section wrap"><div class="split">
  <div class="split__side"><h2 class="h2">Pricing</h2></div>
  <div class="split__main"><ul class="pricelist"><li><span>Personalized storm plan</span><span>Included in every membership</span></li><li><span>Hurricane preparation</span><span>From $399</span></li><li><span>Post-storm inspection</span><span>From $149</span></li><li><span>Transport and storage</span><span>Quoted by provider</span></li></ul>
  <p class="note-box">Preparation is always subject to safe conditions, availability, regulations, insurance requirements and your boat’s plan. No preparation can guarantee a boat will be protected from storm damage.</p></div>
</div></section>
</main>''' + CLOSING
page("hurricane-preparedness.html", "Hurricane Preparedness | HELM Marine Management", "Personalized hurricane plans, storm preparation and post-storm inspections for boats in Naples, Florida.", hur, "hurricane-preparedness.html")

# ---------------------------------------------------------------- Service area
hoods = ["Port Royal", "Aqualane Shores", "Royal Harbor", "Old Naples", "The Moorings", "Park Shore", "Vanderbilt Beach", "Pelican Bay", "Naples Bay"]
area = page_head("service-area.html", "Service Area", "We concentrate on Naples so every member gets consistent, unhurried attention, and we’re growing along the Southwest Florida coast.",
    "", img="naples", pos="50% 50%") + f'''
<main>
<section class="section wrap"><p class="kicker">Currently serving</p><h2 class="h2" style="margin-bottom:48px">Naples, Florida</h2>
  <ul class="neighborhoods">{"".join(f"<li>{h}</li>" for h in hoods)}<li>Other waterfront neighborhoods</li></ul>
  <p class="intro" style="margin-top:44px">Not sure if we reach your dock, slip or marina? Ask us. We’ll tell you plainly.</p>
</section>
<section class="section wrap on-sand"><h2 class="h2" style="margin-bottom:40px">Where we’re headed</h2>
  <div class="phases">
    <div><p class="now">Now</p><h3>Naples</h3><p>Private docks, lifts, slips and marinas across Naples.</p></div>
    <div><p class="later">Next</p><h3>Marco Island and Bonita Springs</h3><p>Expanding south and north along the coast.</p></div>
    <div><p class="later">Later</p><h3>Fort Myers, Cape Coral, Sanibel and Captiva</h3><p>Bringing HELM to the rest of Southwest Florida.</p></div>
  </div>
  <p class="intro" style="margin-top:40px">Outside our area today? Request a consultation and we’ll let you know when HELM arrives near you.</p>
</section>
</main>''' + CLOSING
page("service-area.html", "Service Area | HELM Marine Management", "HELM serves Port Royal, Aqualane Shores, Old Naples, Park Shore, Vanderbilt Beach and waterfront Naples.", area, "service-area.html")

# ---------------------------------------------------------------- About
about = page_head("about.html", "About HELM", "A boat management company built by a Southwest Florida boat owner, for owners who would rather be on the water.",
    "", img="marina", pos="50% 50%") + '''
<main>
<section class="section wrap"><div class="split">
  <div class="split__side">''' + photo("about__portrait", "", 'style="height:520px"', img="lift", w=1000, alt="Center console at a private dock", pos="45% 50%") + '''</div>
  <div class="split__main prose">
    <h2 class="h2" style="margin-bottom:28px">Why HELM exists</h2>
    <p>Owning a boat in Southwest Florida is a joy that comes with constant upkeep: salt, sun, storms, batteries, lifts, fuel and a long list of people to coordinate. Many owners are away for months at a time and simply want to know someone trustworthy is looking after things.</p>
    <p>HELM was founded by Ahren Reistad, a local boat owner and fisherman. Before HELM, he founded Boats &amp; Buyers, an online boat marketplace that was acquired by Off The Hook Yacht Sales, and spent years working with dealers, brokers and owners across the marine industry.</p>
    <p>HELM combines that practical boating knowledge with modern tools and the standards you expect from the other people who look after your home.</p>
  </div>
</div></section>
<section class="section wrap on-navy"><div class="split">
  <div class="split__side"><h2 class="h2">How we work</h2></div>
  <div class="split__main"><ul class="rows">
    <li><h3>Professional presentation</h3><p>Uniformed team, clean vehicles and organized equipment. We treat your property as a guest would.</p></li>
    <li><h3>Consistency</h3><p>A vessel profile and checklist for your specific boat, so every visit is done the same way, whoever makes it.</p></li>
    <li><h3>Honest reporting</h3><p>Photographs and plain language after every visit. If something needs a specialist, we say so.</p></li>
    <li><h3>Transparency</h3><p>Clear membership pricing. Third-party work is approved by you first and identified as such.</p></li>
    <li><h3>Respect for your privacy</h3><p>Access instructions, preferences and payment details are kept secure and shared only as needed.</p></li>
  </ul></div>
</div></section>
</main>''' + CLOSING
page("about.html", "About HELM | HELM Marine Management", "HELM Marine Management was founded in Naples by boat owner and marine industry entrepreneur Ahren Reistad.", about, "about.html")

# ---------------------------------------------------------------- Consultation
c = CONTACT
consult = page_head("consultation.html", "Request a Consultation", "Tell us a little about your boat. We’ll call to arrange a complimentary walkthrough at your dock.",
    "", img="gulfdock", pos="50% 50%") + f'''
<main>
<section class="section wrap"><div class="consult">
  <div class="consult__form">
    <form id="consult-form" name="consultation" method="POST" data-netlify="true" netlify-honeypot="bot-field" novalidate>
      <input type="hidden" name="form-name" value="consultation">
      <p hidden><label>Leave this empty <input name="bot-field"></label></p>
      <div class="form-body">
        <div class="fields">
          <div class="field"><label for="f-name">Name</label><input id="f-name" name="name" autocomplete="name" required><p class="err" aria-live="polite"></p></div>
          <div class="field"><label for="f-phone">Phone</label><input id="f-phone" name="phone" type="tel" autocomplete="tel" required><p class="err" aria-live="polite"></p></div>
          <div class="field field--full"><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email" required><p class="err" aria-live="polite"></p></div>
          <div class="field"><label for="f-boat">Boat make and model <small>(optional)</small></label><input id="f-boat" name="boat"></div>
          <div class="field"><label for="f-length">Length</label><select id="f-length" name="length" required><option value="">Select</option><option>Up to 30 feet</option><option>31 to 35 feet</option><option>36 to 40 feet</option><option>41 to 45 feet</option><option>Over 45 feet</option></select><p class="err" aria-live="polite"></p></div>
          <div class="field"><label for="f-kept">Where is it kept?</label><select id="f-kept" name="kept" required><option value="">Select</option><option>Private dock or lift</option><option>Deeded boat slip</option><option>Marina</option><option>Other</option></select><p class="err" aria-live="polite"></p></div>
          <div class="field"><label for="f-area">Neighborhood or marina</label><input id="f-area" name="area" placeholder="e.g. Port Royal"></div>
          <fieldset class="field field--full" style="border:0"><legend style="font-size:13px;font-weight:600;color:var(--navy);margin-bottom:10px">Membership of interest <small style="font-weight:400;color:var(--stone)">(optional)</small></legend>
            <div class="choice">
              <label><input type="radio" name="membership" value="essential"><span>Essential</span></label>
              <label><input type="radio" name="membership" value="signature"><span>Signature</span></label>
              <label><input type="radio" name="membership" value="reserve"><span>Reserve</span></label>
              <label><input type="radio" name="membership" value="unsure"><span>Not sure yet</span></label>
            </div></fieldset>
          <div class="field field--full"><label for="f-notes">Anything we should know? <small>(optional)</small></label><textarea id="f-notes" name="notes" placeholder="How often you use the boat, when you’re in Florida, what you’d like help with."></textarea></div>
        </div>
        <div class="form-actions"><button class="btn btn--navy" type="submit">Request a Consultation</button><p>We use your details only to arrange your consultation.</p></div>
        <p class="form-fail" role="alert" hidden>Your request couldn’t be sent. Please try again, or call {c['phone']} or email {c['email']}.</p>
      </div>
      <div class="form-done" role="status" tabindex="-1"><h2>Thank you. We’ll be in touch.</h2><p>We’ll call you to arrange a time to meet at your dock. If it’s easier, you can also reach us at {c['phone']}.</p></div>
    </form>
  </div>
  <aside class="consult__aside">
    <h2 class="h3" style="margin-bottom:20px">What to expect</h2>
    <ol class="expect">
      <li><b>A personal call</b>We’ll learn about your boat, your property and how you use it.</li>
      <li><b>A dockside walkthrough</b>A complimentary visit to see your boat and answer your questions.</li>
      <li><b>A recommendation</b>The membership that fits, with clear pricing for your boat.</li>
      <li><b>Onboarding</b>Your vessel profile, an initial condition report and your first visit.</li>
    </ol>
    <div class="contact-lines"><p>Prefer to talk now?</p><p><a class="textlink" href="{c['phone_href']}">{c['phone']}</a></p><p><a class="textlink" href="{c['email_href']}">{c['email']}</a></p></div>
  </aside>
</div></section>
</main>'''
page("consultation.html", "Request a Consultation | HELM Marine Management", "Request a complimentary dockside consultation with HELM Marine Management in Naples, Florida.", consult, "consultation.html", mbar=False)
print("built", sorted(p.name for p in DIST.glob("*.html")))
