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
        ("Actual-size ruler", "/actual-size-ruler/", "Calibrate once, see true 1:1 on your screen", "ruler"),
        ("Countdown timer", "/countdown-timer/", "Live countdown to any clock time", "clock"),
    ]),
    ("About", "about", [
        ("About us", "/about/", "Who runs this and why it exists", "info"),
        ("How we measure", "/how-we-measure/", "The source hierarchy behind every figure", "check"),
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
    return f'''<a class="skip" href="#main">Skip to main content</a>
<header class="site-header">
  <div class="wrap header-in">
    <a class="brand" href="/" aria-label="{BRAND} home">
      <span class="mark">{svg("ruler", 18, 1.8)}</span>
      <span class="wordmark">Measure<b>Times</b></span>
    </a>
    <ul class="nav" id="primary-nav" aria-label="Primary">{nav}</ul>
    <div class="hdr-end">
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
  <div class="wrap">
    <div class="foot-grid">
      <div class="foot-col"><h3>Tools</h3><ul>
        <li><a href="/convert/">Quick converter</a></li>
        <li><a href="/actual-size-ruler/">Actual-size ruler</a></li>
        <li><a href="/countdown-timer/">Countdown timer</a></li>
        <li><a href="/tools/">All tools</a></li></ul></div>
      <div class="foot-col"><h3>About</h3><ul>
        <li><a href="/about/">About us</a></li>
        <li><a href="/how-we-measure/">How we measure</a></li>
        <li><a href="/editorial-policy/">Editorial policy</a></li>
        <li><a href="/corrections/">Corrections</a></li>
        <li><a href="/contact/">Contact</a></li></ul></div>
      <div class="foot-col"><h3>Legal</h3><ul>
        <li><a href="/privacy-policy/">Privacy policy</a></li>
        <li><a href="/cookie-policy/">Cookie policy</a></li>
        <li><a href="/terms/">Terms of use</a></li>
        <li><a href="/disclaimer/">Disclaimer</a></li></ul></div>
    </div>
    <div class="foot-bar">
      <span>© <span class="num">{YEAR}</span> {BRAND}</span>
      <span>Every figure sourced and dated</span>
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
    <a href="/actual-size-ruler/">See it at actual size</a>
    <a href="/convert/">All converters</a>
    <a href="/tools/">All tools</a>
  </div>
</form>'''

# No AdSense account yet, so the placeholder boxes are not rendered. The .ad-slot
# class stays in the CSS: drop the unit inside one of these once AdSense is approved,
# and the reserved height will stop the ad shifting the layout.
AD = '<!-- ad slot: <div class="wrap"><div class="ad-slot" role="complementary" aria-label="Advertisement"></div></div> -->'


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
    <span class="eyebrow">Measurement reference · Every figure sourced</span>
    <h1>Measurements you can actually check</h1>
    <p class="lede">Converters that work, a ruler that shows true size on your own screen, and
      every figure published with its source and the date it was last checked. The number first,
      the explanation underneath it.</p>
    <div class="hero-cta">
      <a class="btn btn-primary" href="/actual-size-ruler/">{svg("ruler", 15, 2)} Try the actual-size ruler</a>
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

<div class="band-surface"><section class="wrap">
  <div class="sec-head"><span class="eyebrow">What makes this different</span>
    <h2>See the measurement, don&rsquo;t read about it</h2>
    <p>Most measurement questions have a one-line answer. These three give it to you straight
      away, and let you check it against something physical rather than take it on trust.</p></div>
  <div class="grid g-3">
    {card("/actual-size-ruler/", "Actual-size ruler", "Lay any bank card flat on the screen and drag until the block matches it. Every card is 85.60 mm wide, so that one step tells us your screen&rsquo;s true scale. Inches, centimeters and millimeters, up to 24 in.", "Accurate to about half a millimeter", "ruler", True, "Open the ruler")}
    {card("/countdown-timer/", "Countdown timer", "Type a time, get hours, minutes and seconds counting down to it. Uses your own time zone, and counts to tomorrow automatically if the time has already gone today.", "Updates every second", "clock", True, "Open the countdown")}
    {card("/convert/", "Quick converter", "Length, weight, volume and temperature. Gives you 3&nbsp;15/16 in as well as 3.937 in, because the fraction is the marking you can find on a rule. US and UK fluid ounces kept separate.", "Four categories", "swap", True, "Start converting")}
  </div>
</section></div>

{AD}

<div class="band-tint"><section class="wrap">
  <div class="grid g-2" style="gap:2.5rem">
    <div>
      <div class="sec-head"><span class="eyebrow">How this works</span>
        <h2>Where every number comes from</h2>
        <p>A published dimension is only as good as its source. Every figure here names where it
          came from and when it was last checked, so you can go and verify it instead of taking
          our word for it.</p></div>
      <p style="font-size:.93rem;color:var(--ink-2);margin-bottom:.7rem">Each specification page
        carries a mark like this one, naming the source and the date the figure was last checked:</p>
      <p><span class="verified">{svg("check", 11, 2.6)} SOURCE: MANUFACTURER SPEC · VERIFIED {TODAY}</span></p>
      <p style="margin-top:1rem"><a class="btn btn-ghost" href="/how-we-measure/">Read the full method</a></p>
    </div>
    <div>
      <h3 style="margin-bottom:.8rem">The order we trust sources in</h3>
      <ol class="steps">
        <li><div><strong>Manufacturer specification</strong><span>The maker\'s own published drawing or data sheet. Used wherever one exists.</span></div></li>
        <li><div><strong>Standards body</strong><span>ISO, ANSI, NATO or a sport\'s governing body, where the product is defined by a standard.</span></div></li>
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

TOOLS_BODY = f'''{pagehead("Tools", "Three working tools. Each one answers a measurement question on the spot rather than describing the answer.", [])}
<section class="wrap">
  <div class="grid g-2">
    {card("/convert/", "Quick converter", "Length, weight, volume and temperature in one place, with the nearest fraction of an inch for trade work.", "Live", "swap", True, "Convert")}
    {card("/actual-size-ruler/", "Actual-size ruler", "Calibrate against a bank card once, then see any measurement at true 1:1 on your own screen.", "Live", "ruler", True, "Open")}
    {card("/countdown-timer/", "Countdown timer", "A ticking countdown to any clock time, with time-zone handling and correct rollover past midnight.", "Live", "clock", True, "Open")}
  </div>
  <div style="margin-top:2rem">{card("/how-we-measure/", "How we measure", "The source hierarchy, the tolerance policy and the correction process behind every figure on this site.", "", "check", False, "Read the method")}</div>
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
          edge. For anything longer than your screen, use a physical tape.</p>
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
    <div class="tool-foot"><a href="/tools/">All tools</a><a href="/convert/">Quick converter</a></div>
  </div>
  <div class="callout" style="margin-top:2rem;max-width:640px">
    <h3>How the rollover and time zones work</h3>
    <p>The countdown reads the clock on your own device, so it is already in your time zone — there
      is nothing to set. If the time you entered has already passed today, it counts to that time
      tomorrow rather than showing a negative number, which is almost always what you meant.</p>
  </div>
</section>
{AD}'''

HOWWE_BODY = f'''{pagehead("How we measure", "The sources we trust, the instruments we use, and what the date on every figure means.", [("Tools", "/tools/")])}
<section class="wrap"><div class="prose">
  <p>Every dimension published here carries a source and the date it was last checked, so you can
    go and confirm it yourself. That matters more than it sounds. Search for the height of a
    standard 8.4 oz energy drink can and the published answers run from 4.3 to 5.3 inches — a full
    inch apart — with nothing to tell you which to believe. This page sets out how we decide.</p>

  <h2>The order we trust sources in</h2>
  <p>Not every source is worth the same. When two disagree, this order decides which one the page
    leads with.</p>
  <ol class="steps">
    <li><div><strong>The manufacturer&rsquo;s own specification</strong><span>A published drawing,
      data sheet or technical page from the company that makes the thing, quoted with the document
      name so you can find it. This is the only tier where the figure is a statement of intent by
      the people who built the product.</span></div></li>
    <li><div><strong>A published standard</strong><span>ISO, IEC, ANSI, ASTM, NATO, BIPM, or a
      sport&rsquo;s governing body — where the item is defined by a standard rather than by one
      company. A4 paper is ISO 216. A bank card is ISO/IEC 7810. A football pitch is defined by the
      Laws of the Game.</span></div></li>
    <li><div><strong>Retailer listings</strong><span>Only where no specification or standard exists,
      and only where several independent retailers agree. Shipping dimensions are never used as
      product dimensions — a box is bigger than what is inside it, and retailer data mixes the two
      constantly.</span></div></li>
    <li><div><strong>Our own measurement</strong><span>Taken with a digital caliper and published
      with a photograph of the reading and the date it was taken. The last resort rather than the
      first, because one object is not the production run.</span></div></li>
  </ol>

  <h2>A worked example: what &ldquo;202&rdquo; on a can means</h2>
  <p>Can specifications are written in a code that looks like a part number and is actually a
    measurement. A drinks can described as <span class="num">202/211</span> has a 202 lid on a 211
    body, and those numbers are inches and sixteenths. <strong>211 is 2&nbsp;11/16 in, about
    66&nbsp;mm.</strong> <strong>202 is 2&nbsp;2/16 in, about 54&nbsp;mm.</strong> The body is
    necked in at the top so the narrower lid can be seamed on, which is why a can is wider at the
    middle than at the rim.</p>
  <div class="callout warn">
    <h3>And this is why the order exists</h3>
    <p>One widely indexed page states that 202 means 2&nbsp;6/16 in, or 60.33&nbsp;mm. That is not
      what the convention produces, and it does not match the can-maker drawings or any other
      reference. A figure like that spreads because it is easy to copy and nobody checks the
      arithmetic — and it is exactly the kind of number that passes unnoticed on a page with no
      sources on it.</p>
  </div>
  <p>Even within one manufacturer, which document you used matters. Two seam specification sheets
    from the same can maker give the height of a 12&nbsp;oz 202/211 can as 4.534&nbsp;in
    (115.16&nbsp;mm) and 4.500&nbsp;in (114.30&nbsp;mm). Both are real; they are different
    revisions. Where that happens, the page names the document it used.</p>

  <h2>The instruments</h2>
  <p>Where we measure something ourselves, it is with a digital caliper reading to
    <span class="num">0.01&nbsp;mm</span>. Resolution is not accuracy. A caliper of that class is
    typically specified at about <span class="num">±0.02&nbsp;mm</span> over a 150–200&nbsp;mm
    range, and nearer <span class="num">±0.03&nbsp;mm</span> on a 300&nbsp;mm instrument. So a
    reading of 66.00&nbsp;mm is honestly a reading of 66.0&nbsp;mm, and that is how it gets
    published.</p>
  <p>Longer dimensions are taken with a steel rule or a tape, which are far coarser than a caliper.
    Those are reported to the precision the instrument supports, not to the precision the
    arithmetic suggests.</p>
  <div class="callout">
    <p><strong>At the time of writing, no figure on this site rests on our own measurement.</strong>
      Everything published so far comes from a standard or a manufacturer specification. When that
      changes, the figure will say so and carry the photograph.</p>
  </div>

  <h2>Tolerance, and why a number is rarely one number</h2>
  <p>Most published dimensions are a target rather than a guarantee. ISO 216 allows an A4 sheet to
    vary by <span class="num">±2&nbsp;mm</span> on any dimension between 150 and 600&nbsp;mm, so a
    sheet sold as 210 × 297&nbsp;mm may legitimately measure anywhere from 208 × 295 to
    212 × 299&nbsp;mm and still meet the standard. The German national version, DIN 476, holds
    tighter limits than ISO does.</p>
  <p>Where a manufacturer publishes a tolerance, we show it with the figure rather than averaging
    it away. A can specified at 66.0&nbsp;mm ±0.3 is not the same claim as a can measured once at
    66.0&nbsp;mm, and treating the two as equal is how a soft number quietly becomes a hard one.</p>

  <h3>Rounding</h3>
  <ul>
    <li>Inches first, with the metric equivalent alongside, every time</li>
    <li>Millimeters to one decimal place; inches to three</li>
    <li>Fractional inches to the nearest 64th, the finest marking on a standard rule</li>
    <li>Conversions always taken from the source value, never from another conversion</li>
  </ul>

  <h2>When sources disagree</h2>
  <p>If two credible sources give different figures, the page shows both, names each one, and says
    which we would use and why. We do not quietly pick one and present it as settled. A reader who
    can see the disagreement is better served than one handed false certainty.</p>

  <h2>What the verification date means</h2>
  <p>Each specification carries a mark like this one:</p>
  <p><span class="verified">{svg("check", 11, 2.6)} SOURCE: MANUFACTURER SPEC · VERIFIED {TODAY}</span></p>
  <p>That date is the day the figure was last checked <em>against its source</em> — not the day the
    page was edited for style, and not the day it was first published. Products change: a can is
    redesigned, a standard is revised, a size is discontinued. A figure with an old date is not
    necessarily wrong, but it is one nobody has looked at recently, and you are entitled to know
    which of the two you are reading.</p>

  <h2>What we will not publish</h2>
  <ul>
    <li>A dimension we cannot attribute to a source. If we cannot cite it, it does not go on the page</li>
    <li>A shipping or packaged dimension presented as a product dimension</li>
    <li>A figure copied from another website. Other sites are not sources; the documents behind them are</li>
    <li>A converted figure carrying more decimal places than the original had</li>
    <li>An AI-generated photograph of an object we claim to have measured</li>
  </ul>

  <h2>Corrections</h2>
  <p>If a number here is wrong we want to know, and we would rather hear it from you than leave it
    standing. Every specification page carries a correction link, and the
    <a href="/corrections/">corrections page</a> sets out what happens next and lists every
    correction already made. That log is public on purpose: a reference site with no corrections
    after a year is a reference site that is not checking itself.</p>

  <h2>Sources used on this page</h2>
  <ul>
    <li>Can diameter designations and the inches-and-sixteenths convention: can-maker technical
      references and published seam specification sheets</li>
    <li>Digital caliper resolution and stated accuracy: manufacturer and distributor specifications
      for 100–300&nbsp;mm instruments</li>
    <li>A-series paper dimensions and tolerance bands: ISO 216, with DIN 476 for the tighter
      national limits</li>
    <li>Card dimensions used by the <a href="/actual-size-ruler/">actual-size ruler</a>:
      ISO/IEC 7810, ID-1 format, nominal 85.60 × 53.98&nbsp;mm. The standard&rsquo;s dimensional
      tolerance sits behind a paywall, so the ruler assumes the nominal figure — and the
      calibration is only ever as good as that assumption</li>
  </ul>
</div></section>'''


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
 "quietly. The <a href=\"/how-we-measure/\">method page</a> explains the hierarchy.",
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
 "Every page in this section is driven by the same live <a href=\"/countdown-timer/\">countdown engine</a>, "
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
        <p>A US fluid ounce is 29.574 ml; a UK fluid ounce is 28.413 ml — a 4% difference, which is
          enough to matter in a recipe. The volume converter lists both separately, and never
          converts one into the other by accident.</p></div>
    </div>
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
  <p>Measurement questions look simple and are answered badly. Ask how tall a standard 8.4 oz
    energy drink can is and the published answers range from 4.3 to 5.3 inches, with nothing to
    tell you which one to believe. Ask how long until 2:30 PM and you get an essay instead of a
    clock.</p>
  <p>The standard here is narrow and specific: show the answer first, show where it came from and
    when it was last checked, and build the tool rather than describe it. If you cannot verify a
    number on this page, we have not finished the page.</p>

  <h2>What we publish</h2>
  <ul>
    <li><strong>Tools</strong> that do the thing — a ruler that renders at true size, a countdown that counts down, converters that convert</li>
    <li><strong>Reference pages</strong> that lead with the number and keep the explanation underneath it</li>
    <li><strong>Specifications</strong> that name their source and the date they were last checked</li>
  </ul>

  <h2>How this site makes money</h2>
  <p>Display advertising, once there is enough here to carry it. Later, a small number of clearly
    labelled sponsored placements and guest contributions — and when that starts, every contributor
    and sponsor link will be marked <span class="num">sponsored nofollow</span> without exception.
    Nothing an advertiser pays for will change what a measurement page says.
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
        <li><strong>Anything else</strong> — the form here.</li>
      </ul>
      <div class="callout warn">
        <h3>Build note — replace before launch</h3>
        <p>The real contact address goes here. AdSense approval requires a working email address,
          so this cannot ship as it is. Delete this box once the address is in.</p>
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
    hierarchy set out on the <a href="/how-we-measure/">how we measure</a> page. A figure we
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
 ("Contributions", "<p>If you submit a contribution you confirm it is your own original work and that you have the right to publish it. You keep the copyright and grant us the right to publish and keep it online.</p>"),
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
  "Unit converters, an actual-size on-screen ruler and measurements that name their source. Answer first, explanation after.", HOME_BODY),
 ("/tools/", "tools.html", f"Measurement Tools — {BRAND}",
  "A working converter, an actual-size screen ruler and a live countdown timer.", TOOLS_BODY),
 ("/actual-size-ruler/", "actual-size-ruler.html", f"Actual Size Ruler Online — {BRAND}",
  "Calibrate against a bank card and read true inches and centimeters straight off your screen. Works on any display.", RULER_BODY),
 ("/countdown-timer/", "countdown-timer.html", f"Countdown Timer to Any Time — {BRAND}",
  "A live countdown to any clock time, in your own time zone, with correct rollover past midnight.", COUNTDOWN_BODY),
 ("/convert/", "convert.html", f"Unit Converter — {BRAND}",
  "Convert length, weight, volume and temperature, with the nearest fraction of an inch and the exact definitions behind each unit.", CONVERT_BODY),
 ("/how-we-measure/", "how-we-measure.html", f"How We Measure and Source Dimensions — {BRAND}",
  "The source hierarchy, tolerance policy and correction process behind every figure on this site.", HOWWE_BODY),
 ("/about/", "about.html", f"About {BRAND}",
  "Why this measurement reference exists, what it publishes, and how it makes money.", ABOUT_BODY),
 ("/contact/", "contact.html", f"Contact — {BRAND}",
  "Reach us about corrections, contributions or anything else.", CONTACT_BODY),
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

BANNER = ('<div class="pv-banner">Clickable preview of the launch site — all 14 pages, the navigation '
          'and all three tools work. Every link on every page goes somewhere.</div>')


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
