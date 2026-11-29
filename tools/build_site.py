#!/usr/bin/env python3
"""Generate the MeasureTimes static site, and a flat-file copy for artifact preview.

Every page shares one header and footer defined here, so navigation, internal
linking and legal links stay consistent across the whole site. Edit the PAGES
list, then run:

    python3 tools/build_site.py

Outputs
  site/<path>/index.html   deployable, pretty URLs (/length/)
  preview/<flat>.html      same pages with links rewritten to flat filenames,
                           so the set is clickable as an artifact
"""
import pathlib
import re
import shutil

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
PREVIEW = ROOT / "preview"

BRAND = "MeasureTimes"
DOMAIN = "https://measuretimes.com"
YEAR = "2026"
TODAY = "2026-11-29"

# --------------------------------------------------------------------------
# navigation — the grouping answers "is this a page or a tool?"
# --------------------------------------------------------------------------
NAV = [
    ("Tools", "tools", [
        ("Quick converter", "/convert/", "Length, weight, volume and temperature", "swap"),
        ("Actual-size ruler", "/tools/actual-size-ruler/", "Calibrate once, see true 1:1 on your screen", "ruler"),
        ("Countdown timer", "/tools/countdown/", "Live countdown to any clock time", "clock"),
        ("Printable rulers", "/tools/printable-rulers/", "Free 1:1 PDFs for Letter and A4", "file"),
    ]),
    ("Measurements", "meas", [
        ("Length", "/length/", "How long or how big a measurement really is", "ruler"),
        ("Weight", "/weight/", "What a weight is, with objects actually weighed", "scale"),
        ("Area &amp; land", "/area/", "Acres, hectares and pitch sizes", "map"),
        ("Time countdowns", "/time/", "How long until, and what time it was", "clock"),
    ]),
    ("Product sizes", "prod", [
        ("Product specs", "/specs/", "Cans, cards and packaging, each with its source", "box"),
        ("Home sizes", "/home-sizes/", "Beds, bedding and household dimensions", "home"),
        ("Will it fit", "/fit/", "Clearance checks between an object and a space", "check"),
    ]),
    ("About", "about", [
        ("About us", "/about/", "Who runs this and why it exists", "info"),
        ("How we measure", "/tools/how-we-measure/", "The source hierarchy behind every figure", "check"),
        ("Editorial policy", "/editorial-policy/", "Standards every page is held to", "file"),
        ("Corrections", "/corrections/", "Report a figure that looks wrong", "alert"),
        ("Contact", "/contact/", "Reach the team", "mail"),
    ]),
]

ICONS = {
 "swap":  '<path d="M3 8h13l-3-3M21 16H8l3 3"/>',
 "ruler": '<rect x="1.5" y="7" width="21" height="10" rx="1"/><path d="M5.5 7v3.5M9 7v5M12.5 7v3.5M16 7v5M19.5 7v3.5"/>',
 "clock": '<circle cx="12" cy="13" r="8"/><path d="M12 9v4l2.5 2M9 2h6"/>',
 "file":  '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M8 13h8M8 17h5"/>',
 "scale": '<path d="M12 3v18M7 21h10M5 7h14M5 7 2 14h6zM19 7l-3 7h6z"/>',
 "map":   '<path d="m9 4-6 2v14l6-2 6 2 6-2V4l-6 2z"/><path d="M9 4v14M15 6v14"/>',
 "box":   '<path d="M21 8 12 3 3 8v8l9 5 9-5z"/><path d="m3 8 9 5 9-5M12 13v8"/>',
 "home":  '<path d="m3 10 9-7 9 7v10a1 1 0 0 1-1 1h-5v-7H9v7H4a1 1 0 0 1-1-1z"/>',
 "check": '<path d="M20 6 9 17l-5-5"/>',
 "info":  '<circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/>',
 "alert": '<path d="M12 3 2 20h20z"/><path d="M12 9v5M12 17h.01"/>',
 "mail":  '<rect x="2.5" y="5" width="19" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
 "pen":   '<path d="M12 20h9M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4z"/>',
}


def svg(name, size=16, sw=1.7):
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>')


def header(active):
    items = []
    for label, key, kids in NAV:
        links = "".join(
            f'<a href="{href}"><span class="di">{svg(ic, 15)}</span><span><strong>{name}</strong>'
            f'<span>{desc}</span></span></a>'
            for name, href, desc, ic in kids)
        cur = ' aria-current="page"' if any(h == active for _, h, _, _ in kids) else ""
        items.append(
            f'<li><button class="navlink" type="button" data-dd aria-expanded="false" '
            f'aria-controls="dd-{key}"{cur}>{label}'
            f'<svg class="caret" width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="2.6" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg></button>'
            f'<div class="dropdown" id="dd-{key}" hidden>{links}</div></li>')
    nav = "".join(items)
    wfu_cur = ' aria-current="page"' if active == "/write-for-us/" else ""
    return f'''<a class="skip" href="#main">Skip to main content</a>
<header class="site-header">
  <div class="wrap header-in">
    <a class="brand" href="/" aria-label="{BRAND} home">
      <span class="mark">{svg("ruler", 18, 1.8)}</span>
      <span class="wordmark">Measure<b>Times</b></span>
    </a>
    <ul class="nav" id="primary-nav" aria-label="Primary">{nav}
      <li><a class="navlink" href="/advertise/">Advertise</a></li>
    </ul>
    <div class="hdr-end">
      <a class="btn btn-primary btn-sm" href="/write-for-us/"{wfu_cur}>{svg("pen", 14, 2)} Write for us</a>
      <button class="icon-btn" id="theme-toggle" type="button" aria-label="Switch color theme">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>
      </button>
      <button class="icon-btn nav-toggle" id="nav-toggle" type="button" aria-expanded="false" aria-controls="primary-nav" aria-label="Open menu">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M3 6h18M3 12h18M3 18h18"/></svg>
      </button>
    </div>
  </div>
</header>'''


FOOTER = f'''<footer class="site-footer">
  <div class="foot-cta">
    <div class="wrap foot-cta-in">
      <div>
        <h2>Want to publish on {BRAND}?</h2>
        <p>We accept a small number of guest contributions each month, and we sell display placements. Both are reviewed by a human before anything goes live.</p>
      </div>
      <div style="display:flex;gap:.6rem;flex-wrap:wrap">
        <a class="btn btn-primary" href="/write-for-us/">Write for us</a>
        <a class="btn btn-onbrand" href="/advertise/">Advertise</a>
      </div>
    </div>
  </div>
  <div class="wrap">
    <div class="foot-grid">
      <div class="foot-col"><h3>Tools</h3><ul>
        <li><a href="/convert/">Quick converter</a></li>
        <li><a href="/tools/actual-size-ruler/">Actual-size ruler</a></li>
        <li><a href="/tools/countdown/">Countdown timer</a></li>
        <li><a href="/tools/printable-rulers/">Printable rulers</a></li>
        <li><a href="/tools/">All tools</a></li></ul></div>
      <div class="foot-col"><h3>Measurements</h3><ul>
        <li><a href="/length/">Length</a></li>
        <li><a href="/weight/">Weight</a></li>
        <li><a href="/area/">Area &amp; land</a></li>
        <li><a href="/time/">Time countdowns</a></li></ul></div>
      <div class="foot-col"><h3>Product sizes</h3><ul>
        <li><a href="/specs/">Product specs</a></li>
        <li><a href="/home-sizes/">Home sizes</a></li>
        <li><a href="/fit/">Will it fit</a></li></ul></div>
      <div class="foot-col"><h3>Work with us</h3><ul>
        <li><a href="/write-for-us/">Write for us</a></li>
        <li><a href="/advertise/">Advertise</a></li>
        <li><a href="/contact/">Contact</a></li></ul></div>
      <div class="foot-col"><h3>About</h3><ul>
        <li><a href="/about/">About us</a></li>
        <li><a href="/tools/how-we-measure/">How we measure</a></li>
        <li><a href="/editorial-policy/">Editorial policy</a></li>
        <li><a href="/corrections/">Corrections</a></li></ul></div>
    </div>
    <div class="foot-bar">
      <span>© <span class="num">{YEAR}</span> {BRAND}</span>
      <nav aria-label="Legal">
        <a href="/privacy-policy/">Privacy</a>
        <a href="/cookie-policy/">Cookies</a>
        <a href="/terms/">Terms</a>
        <a href="/disclaimer/">Disclaimer</a>
      </nav>
    </div>
  </div>
</footer>'''


def pagehead(title, sub, crumbs):
    c = ""
    if crumbs:
        parts = ['<a href="/">Home</a>']
        for name, href in crumbs:
            parts.append('<span>/</span>')
            parts.append(f'<a href="{href}">{name}</a>' if href else f"{name}")
        c = f'<div class="crumbs">{"".join(parts)}</div>'
    return (f'<div class="pagehead"><div class="wrap pagehead-in">{c}'
            f'<h1>{title}</h1><p>{sub}</p></div></div>')


def shell(path, title, desc, body, schema=""):
    url = DOMAIN + path
    ld = schema or f'''{{"@context":"https://schema.org","@type":"WebPage","url":"{url}",
"name":"{title}","description":"{desc}","inLanguage":"en-US",
"isPartOf":{{"@type":"WebSite","name":"{BRAND}","url":"{DOMAIN}/"}}}}'''
    return f'''<!doctype html>
<html lang="en-US">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{BRAND}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,600;12..96,700;12..96,800&family=IBM+Plex+Sans:wght@400;500;600;700&family=IBM+Plex+Mono:wght@400;500;600&display=swap">
<link rel="stylesheet" href="/assets/css/main.css">
<script type="application/ld+json">{ld}</script>
</head>
<body>
{header(path)}
<main id="main">
{body}
</main>
{FOOTER}
<script src="/assets/js/site.js" defer></script>
</body>
</html>
'''


# --------------------------------------------------------------------------
# shared fragments
# --------------------------------------------------------------------------
CONVERTER = f'''<form class="tool-card" id="converter" novalidate>
  <div class="tool-head">{svg("swap")}<h2>Quick converter</h2></div>
  <div class="tool-body">
    <div class="cat-tabs" role="group" aria-label="Measurement category">
      <button type="button" data-cat="length" aria-pressed="true">Length</button>
      <button type="button" data-cat="weight" aria-pressed="false">Weight</button>
      <button type="button" data-cat="volume" aria-pressed="false">Volume</button>
      <button type="button" data-cat="temp" aria-pressed="false">Temperature</button>
    </div>
    <div class="conv-row">
      <div class="field"><label for="conv-amount">Amount</label>
        <input type="number" id="conv-amount" value="12" step="any" inputmode="decimal" autocomplete="off"></div>
      <button type="button" class="swap-btn" id="conv-swap" aria-label="Swap the two units">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" aria-hidden="true"><path d="M7 4v16M7 4 4 7M7 4l3 3M17 20V4M17 20l-3-3M17 20l3-3"/></svg>
      </button>
      <div class="field"><label for="conv-from">From</label><select id="conv-from"></select></div>
    </div>
    <div class="field"><label for="conv-to">To</label><select id="conv-to"></select></div>
    <output class="conv-out" for="conv-amount conv-from conv-to" aria-live="polite">
      <span class="big" id="conv-out">30.48 cm</span>
      <span class="alt" id="conv-alt">12 inches = 30.48 centimeters</span>
    </output>
  </div>
  <div class="tool-foot">
    <a href="/tools/actual-size-ruler/">See it at actual size</a>
    <a href="/convert/">All converters</a>
    <a href="/tools/printable-rulers/">Printable rulers</a>
  </div>
</form>'''

AD = '<div class="wrap"><div class="ad-slot" role="complementary" aria-label="Advertisement">Ad slot — responsive</div></div>'


def card(href, title, desc, meta="", icon="ruler", accent=False, go="Open"):
    return (f'<a class="card{" accent" if accent else ""}" href="{href}">'
            f'<span class="ico">{svg(icon, 18)}</span>'
            f'<h3>{title}</h3><p>{desc}</p>'
            f'{f"<span class=meta>{meta}</span>" if meta else ""}'
            f'<span class="go">{go} →</span></a>')


def hub(intro_cards, extra=""):
    return f'<section class="wrap"><div class="grid g-3">{intro_cards}</div>{extra}</section>'


def notready(what):
    return (f'<div class="callout warn"><h3>Not published yet</h3>'
            f'<p>{what} These pages are planned in the content roadmap and are not written yet, '
            f'so the links below are the planned URLs rather than live pages.</p></div>')


# --------------------------------------------------------------------------
# pages
# --------------------------------------------------------------------------
HOME_BODY = f'''<div class="hero"><div class="wrap hero-in">
  <div class="hero-copy">
    <span class="eyebrow eyebrow-light">Measurement reference · United States</span>
    <h1>Measurements you can actually check</h1>
    <p class="lede">Converters that work, a ruler that shows true size on your screen, and product
      dimensions that name their source. Built because most measurement pages are a thousand words
      of guessing wrapped around one number.</p>
    <div class="hero-cta">
      <a class="btn btn-primary" href="/tools/actual-size-ruler/">{svg("ruler", 15, 2)} Try the actual-size ruler</a>
      <a class="btn btn-onbrand" href="/tools/">Browse all tools</a>
    </div>
    <div class="ticks">
      <span class="tick">{svg("check", 13, 2.6)} Every figure cites its source</span>
      <span class="tick">{svg("check", 13, 2.6)} Answer first, explanation after</span>
      <span class="tick">{svg("check", 13, 2.6)} Inches and metric side by side</span>
    </div>
  </div>
  {CONVERTER}
</div></div>

<section class="wrap">
  <div class="sec-head"><span class="eyebrow">Start here</span><h2>Most looked up</h2>
    <p>The questions people ask most often, each answered on one page with the number first.</p></div>
  <div class="chips">
    <a class="chip" href="/weight/2-ounces/">How much is 2 oz? <span class="v">weight vs fluid</span></a>
    <a class="chip" href="/length/2mm/">How big is 2mm? <span class="v">0.079 in</span></a>
    <a class="chip" href="/time/until/2-pm/">How long until 2 PM? <span class="v">live</span></a>
    <a class="chip" href="/length/500-feet/">How far is 500 feet? <span class="v">152.4 m</span></a>
    <a class="chip" href="/length/4cm/">4cm to inches <span class="v">1.575 in</span></a>
    <a class="chip" href="/weight/500-grams/">How heavy is 500 g? <span class="v">1.10 lb</span></a>
    <a class="chip" href="/specs/coke-can/">Coke can dimensions</a>
    <a class="chip" href="/length/6-inches/">How long is 6 inches? <span class="v">15.24 cm</span></a>
    <a class="chip" href="/specs/pokemon-card/">Pokémon card size <span class="v">63 × 88 mm</span></a>
    <a class="chip" href="/home-sizes/queen-bed/">Queen bed dimensions</a>
    <a class="chip" href="/specs/paper-sizes/">A4 vs US Letter</a>
    <a class="chip" href="/length/12-inches/">How long is 12 inches? <span class="v">1 ft</span></a>
  </div>
</section>

{AD}

<div class="band-surface"><section class="wrap">
  <div class="sec-head"><span class="eyebrow">What makes this different</span>
    <h2>Three tools no other measurement site has</h2>
    <p>Six competing sites were checked page by page. Not one of them has a working calculator —
      they describe a measurement in three thousand words instead. These show it to you.</p></div>
  <div class="grid g-3">
    {card("/tools/actual-size-ruler/", "Actual-size ruler", "Line a bank card up against your screen once, and every length renders at true 1:1 on your own display. Inches, centimeters and millimeters.", "Calibrates in 10 seconds", "ruler", True, "Open the ruler")}
    {card("/tools/countdown/", "Live countdown", "Ask how long until 2:30 PM and get a ticking clock, not an article. Handles your time zone and rolls over to tomorrow once the time has passed.", "Updates every second", "clock", True, "Open the countdown")}
    {card("/tools/printable-rulers/", "Printable rulers", "Inch, centimeter and millimeter rules for Letter and A4, plus a drill and bolt gauge. Every sheet carries a check square so you can confirm it printed to scale.", "Free PDFs", "file", True, "Get the PDFs")}
  </div>
</section></div>

<section class="wrap">
  <div class="sec-head"><span class="eyebrow">Browse</span><h2>Every section</h2>
    <p>Each section owns one kind of question, so you land on the page that answers yours
      rather than a near-miss.</p></div>
  <div class="grid g-3">
    {card("/length/", "Length", "How long or how big a measurement actually is, shown against objects you already know.", "inches · feet · cm · mm", "ruler", False, "Browse")}
    {card("/convert/", "Converters", "Working converters with full reference charts, including the nearest fraction of an inch.", "length · weight · volume · temp", "swap", False, "Convert")}
    {card("/specs/", "Product specs", "Heights, diameters and circumferences for everyday products, each with its source.", "cans · cards · bottles", "box", False, "Browse")}
    {card("/time/", "Time countdowns", "How long until a given time, and what time it was a given number of hours ago.", "live clocks · time zones", "clock", False, "Browse")}
    {card("/weight/", "Weight", "What a weight feels like in the hand, with objects weighed on a scale rather than guessed.", "ounces · pounds · grams", "scale", False, "Browse")}
    {card("/home-sizes/", "Home sizes", "Mattress, bedding and household dimensions, with the room clearance each one needs.", "beds · bedding · bins", "home", False, "Browse")}
    {card("/area/", "Area and land", "Acres, hectares and pitch sizes, set against places and distances you can picture.", "acres · hectares · sq ft", "map", False, "Browse")}
    {card("/fit/", "Will it fit", "Whether a thing fits a space — cup holder, carry-on, shelf — with the clearance in millimeters.", "clearance checks", "check", False, "Check")}
    {card("/tools/", "Tools and printables", "The ruler, the countdown, the printable sheets, and how every measurement here is taken.", "rulers · PDFs · method", "file", False, "Browse")}
  </div>
</section>

<div class="band-tint"><section class="wrap">
  <div class="grid g-2" style="gap:2.5rem">
    <div>
      <div class="sec-head"><span class="eyebrow">How this works</span>
        <h2>Where every number comes from</h2>
        <p>Search for the height of a Red Bull can today and you will find three different answers
          on three different sites, none of which says where it got the figure. That is the problem
          this site exists to fix.</p></div>
      <p style="margin-bottom:.8rem"><span class="verified">{svg("check", 11, 2.6)} SOURCE: MANUFACTURER SPEC · VERIFIED {TODAY}</span></p>
      <p style="font-size:.93rem;color:var(--ink-2)">Each specification page carries a mark like that,
        naming the source and the date the figure was last checked.</p>
      <p style="margin-top:1rem"><a class="btn btn-ghost" href="/tools/how-we-measure/">Read the full method</a></p>
    </div>
    <div>
      <h3 style="margin-bottom:.8rem">The order we trust sources in</h3>
      <ol class="steps">
        <li><div><strong>Manufacturer specification</strong><span>The maker's own published drawing or data sheet. Used wherever one exists.</span></div></li>
        <li><div><strong>Standards body</strong><span>ISO, ANSI, NATO or a sport's governing body, where the product is defined by a standard.</span></div></li>
        <li><div><strong>Retailer listing</strong><span>Only when no specification exists, and only where several retailers agree.</span></div></li>
        <li><div><strong>Our own measurement</strong><span>Taken with a digital caliper and published with a photograph of the reading.</span></div></li>
      </ol>
      <p style="margin-top:.9rem;font-size:.9rem;color:var(--ink-2)">Where sources disagree, the page
        says so and shows both figures rather than quietly picking one.</p>
    </div>
  </div>
</section></div>

{AD}
'''

TOOLS_BODY = f'''{pagehead("Tools", "Working calculators and printable sheets. Everything here does something — none of it is an article pretending to be a tool.", [])}
<section class="wrap">
  <div class="grid g-2">
    {card("/convert/", "Quick converter", "Length, weight, volume and temperature in one place, with the nearest fraction of an inch for trade work.", "Live", "swap", True, "Convert")}
    {card("/tools/actual-size-ruler/", "Actual-size ruler", "Calibrate against a bank card once, then see any measurement at true 1:1 on your own screen.", "Live", "ruler", True, "Open")}
    {card("/tools/countdown/", "Countdown timer", "A ticking countdown to any clock time, with time-zone handling and correct rollover past midnight.", "Live", "clock", True, "Open")}
    {card("/tools/printable-rulers/", "Printable rulers", "1:1 inch, centimeter and millimeter rules for Letter and A4, with a print-scale check square.", "Planned", "file", False, "View")}
  </div>
  <div style="margin-top:2rem">{card("/tools/how-we-measure/", "How we measure", "The source hierarchy, the tolerance policy and the correction process behind every figure on this site.", "", "check", False, "Read the method")}</div>
</section>
{AD}'''

RULER_BODY = f'''{pagehead("Actual-size ruler", "Calibrate once against a bank card, then read real inches and centimeters straight off your screen.", [("Tools", "/tools/")])}
<section class="wrap">
  <div class="grid g-2" style="gap:2rem;align-items:start">
    <div class="tool-card">
      <div class="tool-head">{svg("ruler")}<h2>Step 1 — calibrate</h2></div>
      <div class="tool-body">
        <p style="font-size:.93rem;color:var(--ink-2)">Hold any bank, credit or ID card flat against
          your screen and drag the slider until the blue block is exactly the same width as the card.
          Every card in the world is the same size — 85.60 × 53.98 mm, set by ISO/IEC 7810 ID-1 — which
          is what makes this work on any display.</p>
        <div class="calib-row">
          <div class="card-sim" id="card-sim" style="width:324px"></div>
        </div>
        <label for="calib-slider" style="font-size:.78rem;font-weight:700;text-transform:uppercase;letter-spacing:.08em;color:var(--ink-3)">Match the card width</label>
        <input type="range" id="calib-slider" min="60" max="220" step="0.5" value="96" aria-describedby="ppi-out">
        <p class="num" id="ppi-out" style="font-size:.85rem;color:var(--ink-2)">96 px/inch</p>
        <p style="font-size:.84rem;color:var(--ink-3)">Your setting is stored in this browser only.
          It is never sent anywhere.</p>
      </div>
    </div>
    <div class="tool-card">
      <div class="tool-head">{svg("swap")}<h2>Step 2 — read the ruler</h2></div>
      <div class="tool-body">
        <div class="cat-tabs" role="group" aria-label="Ruler units">
          <button type="button" data-runit="in" aria-pressed="true">Inches</button>
          <button type="button" data-runit="cm" aria-pressed="false">Centimeters</button>
        </div>
        <div class="field" style="max-width:160px">
          <label for="ruler-length">Length to show</label>
          <input type="number" id="ruler-length" value="6" min="1" max="24" step="1">
        </div>
        <div class="ruler-stage"><canvas id="ruler-canvas" class="ruler-canvas" width="600" height="92" role="img" aria-label="On-screen ruler drawn to your calibrated scale"></canvas></div>
        <p style="font-size:.84rem;color:var(--ink-3)">Scroll the ruler sideways if it runs past the
          edge. For anything longer than your screen, print a <a href="/tools/printable-rulers/">paper ruler</a> instead.</p>
      </div>
    </div>
  </div>
  <div class="callout" style="margin-top:2rem">
    <h3>What this can and cannot do</h3>
    <p>Calibration makes the ruler accurate to roughly the width of one screen pixel, which is well
      under half a millimeter on most displays. It cannot correct for a screen that is scaled by the
      operating system after calibration, so if you change your display scaling, calibrate again.
      For anything where a fraction of a millimeter matters, use a physical rule.</p>
  </div>
</section>
{AD}'''

COUNTDOWN_BODY = f'''{pagehead("Countdown timer", "A live countdown to any clock time, in your own time zone.", [("Tools", "/tools/")])}
<section class="wrap">
  <div class="tool-card" id="countdown" style="max-width:640px">
    <div class="tool-head">{svg("clock")}<h2>Countdown</h2></div>
    <div class="tool-body">
      <div class="field" style="max-width:200px">
        <label for="cd-target">Count down to</label>
        <input type="time" id="cd-target" value="14:30">
      </div>
      <div class="cd-display">
        <div class="cd-unit"><b class="num" id="cd-h">00</b><span>Hours</span></div>
        <div class="cd-unit"><b class="num" id="cd-m">00</b><span>Minutes</span></div>
        <div class="cd-unit"><b class="num" id="cd-s">00</b><span>Seconds</span></div>
      </div>
      <p id="cd-msg" style="font-size:.95rem;color:var(--ink-2)"></p>
    </div>
    <div class="tool-foot"><a href="/time/">All countdown pages</a><a href="/convert/">Quick converter</a></div>
  </div>
  <div class="callout" style="margin-top:2rem;max-width:640px">
    <h3>Why this is a tool and not an article</h3>
    <p>The leading page for this question on a competing site runs to 3,830 words and contains no
      countdown at all — it cannot answer its own headline. A question about the time needs the time.</p>
  </div>
</section>
{AD}'''

HOWWE_BODY = f'''{pagehead("How we measure", "The source hierarchy, tolerance policy and correction process behind every figure on this site.", [("Tools", "/tools/")])}
<section class="wrap"><div class="prose">
  <p>Every dimension published here carries a source and the date it was last checked. That is
    unusual in this niche, and it is the main reason this site exists. Search for the height of a
    standard 8.4 oz energy drink can and you will find published answers ranging from 4.3 to 5.3
    inches, none of which cites anything.</p>

  <h2>The order we trust sources in</h2>
  <ol class="steps">
    <li><div><strong>Manufacturer specification</strong><span>The maker's own drawing, data sheet or technical page. Used wherever one exists, and quoted with the document name.</span></div></li>
    <li><div><strong>Standards body</strong><span>ISO, ANSI, NATO, BIPM or a sport's governing body, where the item is defined by a published standard.</span></div></li>
    <li><div><strong>Retailer listing</strong><span>Only when no specification exists, and only where several independent retailers agree. Shipping dimensions are never used as product dimensions.</span></div></li>
    <li><div><strong>Our own measurement</strong><span>Taken with a digital caliper, published with a photograph of the reading and the date it was taken.</span></div></li>
  </ol>

  <h2>Tolerance and rounding</h2>
  <p>Figures are given in US customary units first with the metric equivalent alongside, because
    this site is written for a US audience. Millimeters are reported to one decimal place, inches
    to three, and fractional inches to the nearest 64th, which is the finest marking on a standard
    US rule. Where a manufacturer publishes a tolerance, the tolerance is shown with the figure
    rather than averaged away.</p>

  <h2>When sources disagree</h2>
  <div class="callout"><p>If two credible sources give different figures, the page shows both,
    names each source, and says which one we would use and why. We do not silently pick one and
    present it as settled.</p></div>

  <h2>Verification dates</h2>
  <p>Each specification carries a mark like this one:</p>
  <p><span class="verified">{svg("check", 11, 2.6)} SOURCE: MANUFACTURER SPEC · VERIFIED {TODAY}</span></p>
  <p>Products change. A can is redesigned, a standard is revised, a size is discontinued. The date
    tells you how recently the figure was confirmed against its source, not when the page was last
    edited for style.</p>

  <h2>Corrections</h2>
  <p>If a number here is wrong, we want to know. Every specification page has a correction link,
    and the <a href="/corrections/">corrections page</a> explains what happens next and lists any
    corrections already made.</p>
</div></section>
{AD}'''


def hub_page(title, sub, crumb, intro, items, note):
    """Cluster hub: intro, planned-page grid, and the roadmap honesty note."""
    cards = "".join(card(h, t, d, m, i, False, "View") for h, t, d, m, i in items)
    return f'''{pagehead(title, sub, crumb)}
<section class="wrap">
  <div class="prose" style="margin-bottom:1.8rem"><p>{intro}</p></div>
  {notready(note)}
  <div class="grid g-3" style="margin-top:1.5rem">{cards}</div>
</section>
{AD}'''


LENGTH_BODY = hub_page(
 "Length", "How long or how big a measurement really is, shown against objects you already know.",
 [], 
 "Every page in this section opens with the number, then shows the measurement at actual size on your "
 "screen, then lists objects that match it — each one measured rather than guessed. One page per "
 "measurement: there is no separate page for &ldquo;6 inches&rdquo; and &ldquo;6 inches long&rdquo;, because that is one question.",
 [("/length/2mm/","How big is 2mm?","0.079 in. With a magnified inset, plus jewelry, diamond and tire-tread context.","4,300 searches/mo","ruler"),
  ("/length/4cm/","4cm to inches","1.575 in, about 1 9/16 in. Objects at 4 cm and the nearest fraction for trade use.","2,000 searches/mo","ruler"),
  ("/length/500-feet/","How far is 500 feet?","152.4 m. In city blocks, in walking minutes, and how to pace it out.","3,950 searches/mo","map"),
  ("/length/6-inches/","How long is 6 inches?","15.24 cm. Fourteen objects, including why the dollar-bill comparison is slightly wrong.","","ruler"),
  ("/length/12-inches/","How long is 12 inches?","One foot, 30.48 cm. Objects at exactly 12 in versus those that merely look it.","","ruler"),
  ("/length/100-feet/","How far is 100 feet?","30.48 m, against a tennis court, a hose and a cable reel.","1,100 searches/mo","map")],
 "Length pages are the largest group in the plan, at 17 pages.")

WEIGHT_BODY = hub_page(
 "Weight", "What a weight actually is, with the objects weighed on a scale rather than guessed.",
 [],
 "The biggest problem in this subject is that &ldquo;2 oz&rdquo; means two different things — two ounces of "
 "weight and two fluid ounces of volume — and nearly every competing page answers only one of them "
 "without saying which. Every page here separates the two up front.",
 [("/weight/2-ounces/","How much is 2 oz?","56.7 g by weight, 59.1 ml by volume. The disambiguation first, then objects and food portions.","~8,500 searches/mo","scale"),
  ("/weight/500-grams/","How heavy is 500 grams?","1.102 lb. Objects weighed on a scale, plus 500 g as a calibration test weight.","3,550 searches/mo","scale"),
  ("/weight/1-gram/","What weighs 1 gram?","0.035 oz. Objects weighed on a 0.01 g jeweler's scale.","500 searches/mo","scale"),
  ("/weight/10-grams/","What weighs 10 grams?","0.353 oz, with an international coin-weight reference table.","200 searches/mo","scale")],
 "Weight is a five-page group in the plan.")

SPECS_BODY = hub_page(
 "Product specs", "Heights, diameters and circumferences for everyday products — each one sourced and dated.",
 [],
 "This is the part of the site that is hardest to copy. Every figure names its source and the date it "
 "was last checked, and where published sources disagree the page shows both rather than picking one "
 "quietly. The <a href=\"/tools/how-we-measure/\">method page</a> explains the hierarchy.",
 [("/specs/coke-can/","Coke can dimensions","US 12 oz, EU 330 ml, slim and mini — height, diameter and circumference.","3,150 searches/mo","box"),
  ("/specs/red-bull-can/","Red Bull can dimensions","Every market size, with the contradictory published figures named and resolved.","","box"),
  ("/specs/pringles-can/","Pringles can dimensions","All four tube sizes, including the internal usable depth nobody else publishes.","","box"),
  ("/specs/pokemon-card/","Pokémon card dimensions","63 × 88 mm, plus sleeve, toploader and grading-slab sizes that actually fit.","","box"),
  ("/specs/dollar-bill/","Dollar bill dimensions","156 × 66.3 mm per the BEP specification — 6.14 in, not the 6 in everyone repeats.","","box"),
  ("/specs/paper-sizes/","Paper sizes: A4 and Letter","The full ISO 216 series against the US ANSI sizes, and why they are not interchangeable.","","file")],
 "Product specs is the second-largest group in the plan, at 17 pages.")

TIME_BODY = hub_page(
 "Time countdowns", "How long until a given time, and what time it was a given number of hours ago.",
 [],
 "Every page in this section is driven by the same live <a href=\"/tools/countdown/\">countdown engine</a>, "
 "so it answers with a ticking clock instead of an article. The leading competing page for this "
 "question runs to 3,830 words and contains no countdown at all.",
 [("/time/until/2-pm/","How long until 2 PM?","Live countdown, time zones, and the &ldquo;from 9am&rdquo; variants people actually type.","5,850 searches/mo","clock"),
  ("/time/until/2-30-pm/","How long until 2:30 PM?","Live countdown with a seconds counter.","4,950 searches/mo","clock"),
  ("/time/until/3-pm/","How long until 3 PM?","Live countdown with school-finish and shift-end context.","2,450 searches/mo","clock"),
  ("/time/minutes-until/","Minutes until any time","One calculator instead of hundreds of pages that are stale the day they publish.","2,250 searches/mo","clock"),
  ("/time/time-ago/","What time was it X hours ago?","Handles rollback across midnight.","","clock")],
 "Time is a nine-page group in the plan and the single largest by search volume.")

HOMESIZES_BODY = hub_page(
 "Home sizes", "Mattress, bedding and household dimensions — with the room clearance each one needs.",
 [],
 "Competing pages give the mattress size and stop. The decision people are actually making is whether "
 "the bed fits the room and which bedding fits the bed, so every page here carries clearance diagrams "
 "and a bedding match table.",
 [("/home-sizes/queen-bed/","Queen bed dimensions","60 × 80 in, with the minimum room size and walking clearance each side.","","home"),
  ("/home-sizes/king-bed/","King bed dimensions","US King, Cal King and UK King to scale — three different beds with one name.","","home"),
  ("/home-sizes/kitchen-bin/","Kitchen bin dimensions","Capacity-to-size chart with cabinet clearance and liner matching.","","home")],
 "Home sizes is a four-page group in the plan.")

AREA_BODY = hub_page(
 "Area and land", "Acres, hectares and pitch sizes, set against places and distances you can picture.",
 [],
 "&ldquo;About the size of a football field&rdquo; is the most repeated comparison in this subject and almost "
 "everyone gets it wrong. These pages use the governing bodies' own published dimensions.",
 [("/area/100-acres/","How big is 100 acres?","40.47 ha. With the perimeter walk and why shape changes everything.","","map"),
  ("/area/football-field/","Football field dimensions","360 × 160 ft total against 300 ft of playing field — and the soccer pitch ranges.","","map")],
 "Area is a three-page group in the plan.")

FIT_BODY = hub_page(
 "Will it fit", "Whether a thing fits a space, with the clearance in millimeters.",
 [],
 "No competing site covers this at all. Every one of them publishes can dimensions and cup-holder "
 "sizes separately, and never puts the two together to answer the actual question.",
 [("/fit/cup-holder/","Will it fit a car cup holder?","Every can and bottle against standard holder diameters, with clearance.","","check"),
  ("/fit/carry-on/","Carry-on size limits by airline","Sourced limits for major US carriers, wheels and handles included.","","check"),
  ("/fit/letterbox/","What fits through a mail slot?","Thickness and size limits, with a printable gauge.","","check")],
 "Will-it-fit is a four-page group in the plan and depends on the product specs being built first.")

CONVERT_BODY = f'''{pagehead("Converters", "Working converters with full reference charts — including the nearest fraction of an inch.", [])}
<section class="wrap">
  <div class="grid g-2" style="gap:2rem;align-items:start">
    {CONVERTER}
    <div class="prose">
      <h2>Why fractions matter</h2>
      <p>Most converters answer &ldquo;10 cm&rdquo; with 3.937 inches. Nobody measures in thousandths of an inch.
        The useful answer is 3&nbsp;15/16&nbsp;in, because that is a marking you can find on a rule, so this
        converter gives both.</p>
      <h2>Exact definitions</h2>
      <p>One inch is exactly 2.54 cm, fixed by international agreement in 1959. One pound is exactly
        0.45359237 kg. These are definitions rather than measurements, so the conversions here are
        exact and then rounded for display, never approximated twice.</p>
      <div class="callout"><h3>US and UK fluid ounces are not the same</h3>
        <p>A US fluid ounce is 29.574 ml; a UK fluid ounce is 28.413 ml. The volume converter lists
          both, because recipes cross the Atlantic constantly and a competing page in this niche
          gets this wrong.</p></div>
    </div>
  </div>
  {notready("Individual converter pages — inches to cm, mm to inches, feet to cm and the rest — each with a full reference chart.")}
  <div class="grid g-4" style="margin-top:1.5rem">
    {card("/convert/inches-to-cm/","Inches to cm","With fractional inches and a 1–100 chart.","","swap",False,"View")}
    {card("/convert/cm-to-inches/","cm to inches","With a nearest-fraction column.","","swap",False,"View")}
    {card("/convert/mm-to-inches/","mm to inches","Plus a drill and bolt size cross-reference.","","swap",False,"View")}
    {card("/convert/ml-to-oz/","ml to oz","With the US and UK fluid ounce switch.","","swap",False,"View")}
  </div>
</section>
{AD}'''


WFU_BODY = f'''{pagehead("Write for us", "We accept a small number of guest contributions each month. Here is exactly what we take, what we do not, and how links are handled.", [])}
<section class="wrap">
  <div class="grid g-2" style="gap:2.5rem;align-items:start">
    <div class="prose">
      <h2>What we publish</h2>
      <p>This is a measurement reference. A contribution has to teach a reader something about size,
        dimension, weight, area or conversion that they could not get from a search result snippet.
        Pieces that fit:</p>
      <ul>
        <li>Trade and industry sizing that is hard to find in one place — packaging standards, fastener gauges, textile or print dimensions</li>
        <li>How a measurement is taken properly in a given field, by someone who takes it</li>
        <li>Original measurement data, where you have measured something and can show the method</li>
        <li>Regional size differences that catch people out between the US, UK and EU</li>
      </ul>

      <h2>What we turn down</h2>
      <ul>
        <li>Anything outside measurement. Casino, crypto, CBD, loans, essay writing and local trade services are declined without exception, whatever the offer</li>
        <li>Spun, reused or AI-drafted copy submitted as original work</li>
        <li>Pieces written around a link rather than around a subject</li>
        <li>Unsourced numbers. Every figure needs a citation, exactly as on our own pages</li>
      </ul>

      <h2>How links work</h2>
      <div class="callout warn">
        <h3>All contributor links are <span class="num">rel=&quot;sponsored nofollow&quot;</span></h3>
        <p>Passing ranking signals in exchange for payment or publication breaches Google's spam
          policies, and sites that do it lose their rankings sooner or later. Every outbound link in a
          contributed piece is marked sponsored and nofollow, and the post carries a visible
          contributor disclosure. If a do-follow link is what you are shopping for, this is not the
          right site and we will save you the email.</p>
      </div>
      <p>One link to a genuinely relevant page is normal. Two is possible if both earn their place.
        Links to a homepage with commercial anchor text are not.</p>

      <h2>Specifications</h2>
      <ul>
        <li><strong>Length:</strong> 900–1,600 words. Shorter is fine if the subject is finished in fewer</li>
        <li><strong>Sources:</strong> every figure cited, manufacturer specifications and standards preferred</li>
        <li><strong>Images:</strong> your own photographs, with a scale object in frame. No stock</li>
        <li><strong>Format:</strong> a Google Doc or Markdown file, headings in order, no embedded tracking</li>
        <li><strong>Rights:</strong> original and unpublished. We ask for first publication, you keep the copyright</li>
      </ul>

      <h2>How to pitch</h2>
      <ol class="steps">
        <li><div><strong>Send the idea, not the article</strong><span>One paragraph on the subject, the angle, and which figures you will source. Drafts sent unsolicited are not read.</span></div></li>
        <li><div><strong>We reply either way</strong><span>Usually within five working days. If it is a fit we will send the brief and the deadline.</span></div></li>
        <li><div><strong>Edit and publish</strong><span>We fact-check every figure against its source. Anything we cannot verify comes out before publication.</span></div></li>
      </ol>
    </div>

    <div style="display:flex;flex-direction:column;gap:1.2rem">
      <div class="tool-card">
        <div class="tool-head">{svg("pen")}<h2>Pitch an idea</h2></div>
        <form class="tool-body" data-demo>
          <div class="form-grid">
            <div class="field"><label for="wfu-name">Your name</label><input type="text" id="wfu-name" required></div>
            <div class="field"><label for="wfu-email">Email</label><input type="email" id="wfu-email" required></div>
            <div class="field full"><label for="wfu-site">Site you would link to</label><input type="url" id="wfu-site" placeholder="https://"></div>
            <div class="field full"><label for="wfu-idea">Your idea</label><textarea id="wfu-idea" required placeholder="Subject, angle, and where the figures will come from."></textarea></div>
          </div>
          <button class="btn btn-primary" type="submit">Send pitch</button>
          <p data-demo-msg hidden style="font-size:.85rem;color:var(--accent)"></p>
        </form>
      </div>
      <div class="card accent">
        <span class="ico">{svg("info", 18)}</span>
        <h3>Looking for display placement instead?</h3>
        <p>Banner and in-content placements are handled separately from editorial.</p>
        <span class="go"><a href="/advertise/">See advertising →</a></span>
      </div>
    </div>
  </div>
</section>
{AD}'''

ADVERTISE_BODY = f'''{pagehead("Advertise", "Display placements and sponsored sections on a measurement reference with a clearly defined, high-intent audience.", [])}
<section class="wrap">
  <div class="grid g-2" style="gap:2.5rem;align-items:start">
    <div class="prose">
      <h2>Who reads this site</h2>
      <p>People checking a dimension before they buy, build, pack or print something. That is a
        narrow, practical audience: trade and DIY, makers, collectors, people furnishing a room,
        people packing a bag. The traffic is largely US and almost entirely from search.</p>
      <div class="callout">
        <h3>No traffic numbers yet</h3>
        <p>This site is new and we are not going to invent an audience figure to put on a rate card.
          Once there is a meaningful number of months of analytics, this page will carry real
          sessions, pageviews and demographics, and we will say which month the data covers. Until
          then, get in touch and we will share whatever we actually have.</p>
      </div>

      <h2>What is available</h2>
      <ul>
        <li><strong>Display placements</strong> — responsive units in the header area, in-content and in the sidebar on tool pages</li>
        <li><strong>Tool sponsorship</strong> — a single clearly-marked sponsor on the actual-size ruler, countdown or printable sheets</li>
        <li><strong>Printable sheet branding</strong> — your logo on the downloadable PDF rulers, which get saved and reused</li>
      </ul>

      <h2>What we will not do</h2>
      <ul>
        <li>Pop-ups, interstitials or anything that moves the page while someone is reading a measurement</li>
        <li>Ads disguised as editorial. Sponsored content is labelled, every time</li>
        <li>Do-follow links in paid placements, for the same reason set out on the <a href="/write-for-us/">write for us</a> page</li>
      </ul>

      <h2>Rates</h2>
      <p>Set by placement and term. Ask and we will send the current rate card.</p>
    </div>

    <div class="tool-card">
      <div class="tool-head">{svg("mail")}<h2>Request the rate card</h2></div>
      <form class="tool-body" data-demo>
        <div class="form-grid">
          <div class="field"><label for="ad-name">Name</label><input type="text" id="ad-name" required></div>
          <div class="field"><label for="ad-email">Email</label><input type="email" id="ad-email" required></div>
          <div class="field full"><label for="ad-co">Company</label><input type="text" id="ad-co"></div>
          <div class="field full"><label for="ad-msg">What are you looking for?</label><textarea id="ad-msg" required></textarea></div>
        </div>
        <button class="btn btn-primary" type="submit">Send request</button>
        <p data-demo-msg hidden style="font-size:.85rem;color:var(--accent)"></p>
      </form>
    </div>
  </div>
</section>
{AD}'''

ABOUT_BODY = f'''{pagehead("About", "What this site is for, and the standard every page on it is held to.", [])}
<section class="wrap"><div class="prose">
  <h2>Why this exists</h2>
  <p>Measurement questions are among the most-searched things on the internet and among the
    worst-served. Six of the sites currently ranking for these queries were checked page by page
    before this one was built. Across them, roughly three quarters of their pages were not about
    measurement at all — they were paid guest posts on unrelated subjects. Not one of the six had a
    working calculator. Their published figures for the same product contradicted each other by more
    than an inch, and none cited a source.</p>
  <p>So the standard here is narrow and specific: show the answer first, show where it came from,
    and build the tool instead of describing it.</p>

  <h2>What we publish</h2>
  <ul>
    <li><strong>Tools</strong> that do the thing — a ruler that renders at true size, a countdown that counts down, converters that convert</li>
    <li><strong>Reference pages</strong> that lead with the number and keep the explanation underneath it</li>
    <li><strong>Specifications</strong> that name their source and the date they were last checked</li>
  </ul>

  <h2>How this site makes money</h2>
  <p>Display advertising, and a small number of clearly labelled sponsored placements and guest
    contributions. Contributor and sponsor links are marked <span class="num">sponsored nofollow</span>
    without exception. Advertising never decides what gets covered or what a measurement page says.
    The <a href="/editorial-policy/">editorial policy</a> sets out where that line sits.</p>

  <h2>Who writes it</h2>
  <div class="callout">
    <p>This section will carry real names, backgrounds and contact details before launch. We are not
      going to fill it with invented credentials in the meantime — the whole point of the site is
      that it does not make things up.</p>
  </div>

  <h2>Getting in touch</h2>
  <p>Corrections go to the <a href="/corrections/">corrections page</a>, which is the fastest route
    and the one we check first. Everything else is on the <a href="/contact/">contact page</a>.</p>
</div></section>
{AD}'''

CONTACT_BODY = f'''{pagehead("Contact", "Corrections, contributions, advertising, or anything else.", [])}
<section class="wrap">
  <div class="grid g-2" style="gap:2.5rem;align-items:start">
    <div class="prose">
      <h2>Pick the fastest route</h2>
      <ul>
        <li><strong>A number looks wrong</strong> — use the <a href="/corrections/">corrections page</a>. It goes straight to whoever can check it against the source.</li>
        <li><strong>You want to contribute</strong> — read <a href="/write-for-us/">write for us</a> first, then pitch from there. It tells you what we take and what we decline.</li>
        <li><strong>Advertising or sponsorship</strong> — the <a href="/advertise/">advertise page</a> has the form and what is available.</li>
        <li><strong>Anything else</strong> — the form here.</li>
      </ul>
      <div class="callout">
        <h3>Email address goes here</h3>
        <p>Add the real contact address before launch. An email address is required for AdSense
          approval and for most advertisers, so it cannot stay a placeholder.</p>
      </div>
    </div>
    <div class="tool-card">
      <div class="tool-head">{svg("mail")}<h2>Send a message</h2></div>
      <form class="tool-body" data-demo>
        <div class="form-grid">
          <div class="field"><label for="c-name">Name</label><input type="text" id="c-name" required></div>
          <div class="field"><label for="c-email">Email</label><input type="email" id="c-email" required></div>
          <div class="field full"><label for="c-msg">Message</label><textarea id="c-msg" required></textarea></div>
        </div>
        <button class="btn btn-primary" type="submit">Send</button>
        <p data-demo-msg hidden style="font-size:.85rem;color:var(--accent)"></p>
      </form>
    </div>
  </div>
</section>
{AD}'''

EDITORIAL_BODY = f'''{pagehead("Editorial policy", "The standards every page here is held to, and what happens when we fall short.", [])}
<section class="wrap"><div class="prose">
  <h2>Accuracy</h2>
  <p>Every dimension, weight and conversion published here is traceable to a source, following the
    hierarchy set out on the <a href="/tools/how-we-measure/">how we measure</a> page. A figure we
    cannot source does not go on the page. Where credible sources disagree, we show both and say
    which we would use.</p>

  <h2>Independence</h2>
  <p>Advertisers and contributors have no influence over measurement content. No sponsor sees a
    reference page before it publishes, and no placement is sold on the condition that a page says
    something in particular.</p>

  <h2>Disclosure</h2>
  <ul>
    <li>Sponsored and contributed posts carry a visible label at the top of the page</li>
    <li>All contributor and sponsor links are marked <span class="num">rel=&quot;sponsored nofollow&quot;</span></li>
    <li>If we ever use affiliate links, they will be disclosed on the page that carries them</li>
  </ul>

  <h2>Use of AI</h2>
  <div class="callout">
    <p>AI tools are used for drafting, research assistance and code. They are not used to generate
      measurement figures. Every number is checked against its cited source by a person before
      publication, and the verification date on the page is the date that check happened.</p>
  </div>

  <h2>Corrections</h2>
  <p>Mistakes get fixed and logged rather than quietly edited. Substantive corrections to a figure
    are noted on the page and listed on the <a href="/corrections/">corrections page</a>.</p>

  <h2>Updating</h2>
  <p>Products are redesigned and standards are revised. Specification pages are re-checked against
    their sources on a schedule, and the verification date is updated only when that check actually
    happens — never as a cosmetic freshness signal.</p>
</div></section>
{AD}'''

CORRECTIONS_BODY = f'''{pagehead("Corrections", "Found a number that looks wrong? Tell us and we will check it against the source.", [])}
<section class="wrap">
  <div class="grid g-2" style="gap:2.5rem;align-items:start">
    <div class="prose">
      <h2>What happens when you report something</h2>
      <ol class="steps">
        <li><div><strong>We re-check the source</strong><span>Against the manufacturer specification or standard the page cites, not against another website.</span></div></li>
        <li><div><strong>The page is fixed and dated</strong><span>If the figure is wrong it is corrected, the verification date is updated, and a correction note is added to the page.</span></div></li>
        <li><div><strong>It is logged here</strong><span>Substantive corrections to a published figure are listed below, permanently.</span></div></li>
      </ol>
      <h2>Correction log</h2>
      <div class="callout"><p>No corrections yet — the site has not launched. This log will fill up,
        and that is intended. A reference site with no corrections after a year is a reference site
        that is not checking itself.</p></div>
    </div>
    <div class="tool-card">
      <div class="tool-head">{svg("alert")}<h2>Report a figure</h2></div>
      <form class="tool-body" data-demo>
        <div class="form-grid">
          <div class="field full"><label for="cor-url">Page address</label><input type="url" id="cor-url" placeholder="https://" required></div>
          <div class="field full"><label for="cor-what">What is wrong</label><textarea id="cor-what" required placeholder="The figure as published, what it should be, and your source if you have one."></textarea></div>
          <div class="field full"><label for="cor-email">Email (optional)</label><input type="email" id="cor-email"></div>
        </div>
        <button class="btn btn-primary" type="submit">Send report</button>
        <p data-demo-msg hidden style="font-size:.85rem;color:var(--accent)"></p>
      </form>
    </div>
  </div>
</section>
{AD}'''


LEGAL_NOTE = ('<div class="callout warn"><h3>Review this before launch</h3><p>This is a plain-English '
              'starting draft written for a US-facing advertising-supported reference site. It is not '
              'legal advice. Fill in the operator name, address and contact email, and have it reviewed '
              'against your jurisdiction and your actual ad and analytics stack before the site goes live.</p></div>')


def legal(title, sub, sections):
    body = "".join(f"<h2>{h}</h2>{t}" for h, t in sections)
    return f'''{pagehead(title, sub, [])}
<section class="wrap"><div class="prose">{LEGAL_NOTE}{body}
<p style="font-size:.88rem;color:var(--ink-3)">Last updated: {TODAY}</p></div></section>'''


PRIVACY_BODY = legal("Privacy policy", "What is collected when you use this site, and what is done with it.", [
 ("Who we are", "<p>This site is operated by the publisher named on the <a href=\"/contact/\">contact page</a>. That is the data controller for anything described here.</p>"),
 ("What we collect", "<ul><li><strong>Analytics data</strong> — pages visited, approximate location from IP, device and browser type, and how you arrived. Used to understand which measurements people need.</li><li><strong>Anything you send us</strong> — the name, email and message you type into a form on this site.</li><li><strong>Advertising data</strong> — our advertising partners may set cookies and collect usage data to select and measure ads. See the <a href=\"/cookie-policy/\">cookie policy</a>.</li></ul>"),
 ("What we do not collect", "<p>We do not ask for or store payment details, and we do not sell personal data. The actual-size ruler stores your screen calibration in your own browser only; that value never reaches our servers.</p>"),
 ("Legal basis", "<p>Analytics and advertising rely on your consent where the law requires it, which you give or refuse through the cookie banner. Messages you send us are processed so that we can reply to you.</p>"),
 ("How long we keep it", "<p>Form messages are kept while the matter is open and for a reasonable period afterwards. Analytics data is retained according to the retention period set in the analytics tool, which is stated in the cookie policy.</p>"),
 ("Your rights", "<p>Depending on where you live you may have the right to see the data we hold about you, correct it, delete it, or object to how it is used. US state privacy laws may also give you the right to opt out of sale or sharing of personal information for targeted advertising. Contact us to exercise any of these and we will respond within the period the law allows.</p>"),
 ("Children", "<p>This site is not directed at children under 13 and we do not knowingly collect their personal information.</p>"),
 ("Changes", "<p>If this policy changes materially, the date below changes and the change is noted on this page.</p>"),
])

COOKIE_BODY = legal("Cookie policy", "Which cookies this site sets, what each one is for, and how to refuse them.", [
 ("Strictly necessary", "<p>A small number of cookies are needed for the site to work — remembering your cookie choice, for example. These cannot be switched off.</p>"),
 ("Preferences", "<p>Your color theme and your ruler calibration are stored in your browser's local storage, not in a cookie, and are never sent to us. Clearing site data resets both.</p>"),
 ("Analytics", "<p>Analytics cookies tell us which pages are used and where people arrive from, in aggregate. They are only set if you accept them.</p>"),
 ("Advertising", "<p>Advertising partners may set cookies to choose which ads you see and to measure whether they worked. They are only set if you accept them. Each partner's own policy governs what it does with that data, and the partners in use will be listed here once they are live.</p>"),
 ("Managing cookies", "<p>Use the cookie banner to change your choice at any time. Every major browser also lets you block or delete cookies in its settings, though blocking all cookies will break the cookie banner's ability to remember that you blocked them.</p>"),
])

TERMS_BODY = legal("Terms of use", "The terms you accept by using this site.", [
 ("Using the site", "<p>You may read, print and link to anything here for your own use. You may not copy the content onto another site, republish it, or scrape it at scale for redistribution.</p>"),
 ("Our content", "<p>Text, diagrams, photographs and printable sheets on this site are ours or licensed to us. The measurements themselves are facts and belong to nobody; the way they are presented, checked and written up is the part that is protected.</p>"),
 ("Contributions", "<p>If you submit a contribution you confirm it is your own original work and that you have the right to publish it. You keep the copyright and grant us the right to publish and keep it online. Terms for contributions are on the <a href=\"/write-for-us/\">write for us</a> page.</p>"),
 ("Accuracy and liability", "<p>We go to considerable lengths to publish correct figures and to cite them, and we fix mistakes when they are reported. Even so, measurements here are provided for general reference. Check a physical measurement yourself before cutting, buying, building or shipping anything where being wrong would cost you. We are not liable for loss arising from reliance on a figure published here, to the extent the law allows us to say so.</p>"),
 ("Links out", "<p>Links to other sites are for reference. We do not control them and are not responsible for what they contain.</p>"),
 ("Changes", "<p>These terms may change. Continuing to use the site after a change means you accept the current version.</p>"),
])

DISCLAIMER_BODY = legal("Disclaimer", "What this site is, and what it is not.", [
 ("General reference only", "<p>Everything here is published for general information. It is not professional, engineering, medical, legal or financial advice, and it is not a substitute for taking the measurement yourself.</p>"),
 ("Check before you cut", "<p>Figures are sourced and dated, but products get redesigned and standards get revised. Where the cost of being wrong is high — cutting material, ordering to size, shipping to a dimension limit, fitting something into a space — measure the actual item.</p>"),
 ("Medical and safety contexts", "<p>Some measurement questions arrive from a medical context, such as the size of something a doctor has mentioned. Comparisons here are there to help you picture a size. They are not a diagnosis and not medical advice. Speak to a clinician.</p>"),
 ("Trademarks", "<p>Product and brand names are used to identify the item being measured. Those names belong to their owners, and their use here does not imply any endorsement or affiliation.</p>"),
 ("Advertising", "<p>This site carries advertising and a small amount of clearly labelled sponsored content. That is disclosed on the page and in the <a href=\"/editorial-policy/\">editorial policy</a>, and it does not influence what measurement pages say.</p>"),
])


# --------------------------------------------------------------------------
# page registry:  path, flat preview filename, <title>, meta description, body
# --------------------------------------------------------------------------
PAGES = [
 ("/", "index.html", f"{BRAND} — Measurements You Can Check",
  "Unit converters, an actual-size on-screen ruler and product dimensions that name their source. Answer first, explanation after.", HOME_BODY),
 ("/tools/", "tools.html", f"Measurement Tools — {BRAND}",
  "Working converters, an actual-size screen ruler, a live countdown timer and printable 1:1 rulers.", TOOLS_BODY),
 ("/tools/actual-size-ruler/", "tools-actual-size-ruler.html", f"Actual Size Ruler Online — {BRAND}",
  "Calibrate against a bank card and read true inches and centimeters straight off your screen. Works on any display.", RULER_BODY),
 ("/tools/countdown/", "tools-countdown.html", f"Countdown Timer to Any Time — {BRAND}",
  "A live countdown to any clock time, in your own time zone, with correct rollover past midnight.", COUNTDOWN_BODY),
 ("/tools/how-we-measure/", "tools-how-we-measure.html", f"How We Measure and Source Dimensions — {BRAND}",
  "The source hierarchy, tolerance policy and correction process behind every figure on this site.", HOWWE_BODY),
 ("/convert/", "convert.html", f"Unit Converters — {BRAND}",
  "Convert length, weight, volume and temperature, with the nearest fraction of an inch and exact definitions.", CONVERT_BODY),
 ("/length/", "length.html", f"Length Guide: Inches, Feet and Metric — {BRAND}",
  "How long or how big a measurement really is, shown at actual size and against objects you already know.", LENGTH_BODY),
 ("/weight/", "weight.html", f"Weight Reference: How Heavy Is It — {BRAND}",
  "What a weight actually is, with objects weighed on a scale and weight ounces kept separate from fluid ounces.", WEIGHT_BODY),
 ("/specs/", "specs.html", f"Product Dimensions and Specs — {BRAND}",
  "Heights, diameters and circumferences for everyday products, each one sourced and dated.", SPECS_BODY),
 ("/time/", "time.html", f"Time Countdowns: How Long Until — {BRAND}",
  "Live countdowns to any clock time, and what time it was a given number of hours ago.", TIME_BODY),
 ("/home-sizes/", "home-sizes.html", f"Bed and Home Size Charts — {BRAND}",
  "Mattress, bedding and household dimensions, with the room clearance each one needs.", HOMESIZES_BODY),
 ("/area/", "area.html", f"Area and Land Size Guide — {BRAND}",
  "Acres, hectares and pitch sizes set against places and distances you can picture.", AREA_BODY),
 ("/fit/", "fit.html", f"Will It Fit? Size and Clearance Checks — {BRAND}",
  "Whether a thing fits a space — cup holder, carry-on, mail slot — with the clearance in millimeters.", FIT_BODY),
 ("/write-for-us/", "write-for-us.html", f"Write for Us — {BRAND}",
  "Guest contribution guidelines for a measurement reference. What we publish, what we decline, and how links are handled.", WFU_BODY),
 ("/advertise/", "advertise.html", f"Advertise — {BRAND}",
  "Display placements and tool sponsorship on a measurement reference with a high-intent US audience.", ADVERTISE_BODY),
 ("/about/", "about.html", f"About {BRAND}",
  "Why this measurement reference exists, what it publishes, and how it makes money.", ABOUT_BODY),
 ("/contact/", "contact.html", f"Contact — {BRAND}",
  "Reach us about corrections, contributions, advertising or anything else.", CONTACT_BODY),
 ("/editorial-policy/", "editorial-policy.html", f"Editorial Policy — {BRAND}",
  "Accuracy, independence, disclosure, use of AI and corrections — the standards every page is held to.", EDITORIAL_BODY),
 ("/corrections/", "corrections.html", f"Corrections — {BRAND}",
  "Report a figure that looks wrong, and see every correction we have made.", CORRECTIONS_BODY),
 ("/privacy-policy/", "privacy-policy.html", f"Privacy Policy — {BRAND}",
  "What this site collects, why, how long it is kept and what rights you have over it.", PRIVACY_BODY),
 ("/cookie-policy/", "cookie-policy.html", f"Cookie Policy — {BRAND}",
  "Which cookies this site sets, what each is for, and how to refuse them.", COOKIE_BODY),
 ("/terms/", "terms.html", f"Terms of Use — {BRAND}",
  "The terms you accept by using this site, including accuracy and liability.", TERMS_BODY),
 ("/disclaimer/", "disclaimer.html", f"Disclaimer — {BRAND}",
  "What this site is and is not: general reference, not professional advice.", DISCLAIMER_BODY),
]

FLAT = {p: f for p, f, _, _, _ in PAGES}
FLAT["/"] = "home.html"   # artifact root is a separate stripped page


def to_preview(html):
    """Rewrite absolute site paths to flat filenames so the set is clickable offline."""
    # assets first — otherwise the generic rewrite below swallows them
    html = html.replace('href="/assets/', 'href="assets/').replace('src="/assets/', 'src="assets/')

    def rep(m):
        href = m.group(2)
        if href in FLAT:
            return f'{m.group(1)}="{FLAT[href]}"'
        return f'{m.group(1)}="#not-built" data-planned="{href}"'

    return re.sub(r'\b(href)="(/[^"#]*)"', rep, html)


PREVIEW_EXTRA = '''
<style>
.pv-banner{background:var(--accent-soft);border-bottom:1px solid var(--accent-line);color:var(--accent);
  font-size:.82rem;text-align:center;padding:.5rem 16px}
.pv-note{position:fixed;left:50%;transform:translateX(-50%);bottom:18px;z-index:300;background:var(--ink);
  color:var(--bg);font-family:var(--f-mono);font-size:.76rem;padding:.55rem .85rem;border-radius:6px;
  box-shadow:0 10px 30px -12px rgba(0,0,0,.7);max-width:90vw}
.pv-note[hidden]{display:none!important}
</style>
<script>
(function(){
  var n=document.createElement('div'); n.className='pv-note'; n.hidden=true; n.id='pv-note';
  document.body.appendChild(n); var t;
  document.addEventListener('click',function(e){
    var a=e.target.closest&&e.target.closest('a[data-planned]');
    if(!a) return; e.preventDefault();
    n.textContent='Planned page, not written yet \\u2192 '+a.getAttribute('data-planned');
    n.hidden=false; clearTimeout(t); t=setTimeout(function(){n.hidden=true;},2400);
  });
})();
</script>'''

BANNER = ('<div class="pv-banner">Clickable design preview — navigation, tools and all 23 built pages work. '
          'Links to individual measurement pages are planned URLs from the roadmap.</div>')


def main():
    for d in (PREVIEW,):
        if d.exists():
            shutil.rmtree(d)
    PREVIEW.mkdir(parents=True, exist_ok=True)
    (PREVIEW / "assets").mkdir(exist_ok=True)
    shutil.copytree(SITE / "assets/css", PREVIEW / "assets/css")
    shutil.copytree(SITE / "assets/js", PREVIEW / "assets/js")

    urls = []
    for path, flat, title, desc, body in PAGES:
        html = shell(path, title, desc, body)

        out = SITE / "index.html" if path == "/" else SITE / path.strip("/") / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(html, encoding="utf-8")
        urls.append(DOMAIN + path)

        pv = to_preview(html).replace("<body>", "<body>\n" + BANNER, 1)
        pv = pv.replace("</body>", PREVIEW_EXTRA + "\n</body>")
        (PREVIEW / flat).write_text(pv, encoding="utf-8")
        if path == "/":
            (PREVIEW / "home.html").write_text(pv, encoding="utf-8")
            # artifact root: no doctype/head/body — the viewer supplies those
            inner = re.search(r"<body>(.*)</body>", pv, re.S).group(1)
            inner = inner.replace('<script src="assets/js/site.js" defer></script>', "")
            (ROOT / ".artifact-root.html").write_text(
                "<title>MeasureTimes Website</title>\n"
                '<meta name="claude:viewport-fit-sides" content="cover">\n'
                '<link rel="preconnect" href="https://fonts.googleapis.com">\n'
                '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
                '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?'
                "family=Bricolage+Grotesque:opsz,wght@12..96,600;12..96,700;12..96,800&"
                "family=IBM+Plex+Sans:wght@400;500;600;700&"
                'family=IBM+Plex+Mono:wght@400;500;600&display=swap">\n'
                '<link rel="stylesheet" href="assets/css/main.css">\n'
                "<style>.site-header{top:env(safe-area-inset-top,0px)}"
                'body::before{content:"";position:fixed;inset:0 0 auto;'
                "height:env(safe-area-inset-top,0px);z-index:100;background:var(--brand-deep)}</style>\n"
                + inner + '\n<script src="assets/js/site.js" defer></script>\n',
                encoding="utf-8")

    sm = ('<?xml version="1.0" encoding="UTF-8"?>\n'
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
          + "".join(f"  <url><loc>{u}</loc><lastmod>{TODAY}</lastmod></url>\n" for u in urls)
          + "</urlset>\n")
    (SITE / "sitemap.xml").write_text(sm, encoding="utf-8")

    print(f"{len(PAGES)} pages → site/ and preview/")


if __name__ == "__main__":
    main()
