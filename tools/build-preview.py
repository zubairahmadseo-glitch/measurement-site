#!/usr/bin/env python3
"""Build the single-file design preview from the deployable site files.

The preview exists so the homepage can be published as a Claude Artifact and
reviewed live — colours, dark mode, the working converter — without deploying
anything. It is generated, but it is tracked in git because the artifact is
published from this exact path and republishing from a different path would
create a second artifact with a new URL.

Differences from site/index.html, all preview-only:
  - CSS and JS are inlined (the artifact viewer serves one file)
  - no doctype/head/body wrapper (the viewer supplies its own)
  - the sticky header clears the phone status bar via safe-area insets
  - a banner explains that section links are placeholders
  - clicks on those links are intercepted and show a toast instead of 404ing

Run from the repository root:  python3 tools/build-preview.py
"""
import re
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
OUT = ROOT / ".preview.html"

FONTS = (
    '<link rel="preconnect" href="https://fonts.googleapis.com">\n'
    '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
    '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?'
    "family=IBM+Plex+Sans:wght@400;500;600&"
    "family=IBM+Plex+Sans+Condensed:wght@600;700&"
    'family=IBM+Plex+Mono:wght@400;500;600&display=swap">'
)

PREVIEW_CSS = """
body::before { content:""; position:fixed; inset:0 0 auto; height:env(safe-area-inset-top,0px); z-index:60; background:var(--surface); }
.pv-note{position:fixed;left:50%;transform:translateX(-50%);bottom:calc(16px + env(safe-area-inset-bottom,0px));z-index:200;
  background:var(--ink);color:var(--bg);font-family:var(--f-mono);font-size:.76rem;
  padding:.55rem .8rem;border-radius:var(--radius);box-shadow:0 8px 24px -10px rgba(0,0,0,.6);max-width:90vw}
.pv-note[hidden]{display:none!important}
.pv-banner{background:var(--signal-soft);border-bottom:1px solid var(--signal);color:var(--signal);
  font-size:.8rem;text-align:center;padding:.45rem 16px}
"""

PREVIEW_JS = r"""
(function(){
  var n=document.getElementById('pv-note'),t;
  document.addEventListener('click',function(e){
    var a=e.target.closest && e.target.closest('a[href^="/"]');
    if(!a) return;
    e.preventDefault();
    n.textContent='Not built yet → '+a.getAttribute('href');
    n.hidden=false; clearTimeout(t); t=setTimeout(function(){n.hidden=true;},2200);
  });
})();
"""

STICKY_FROM = "position: sticky; top: 0; z-index: 50;"
STICKY_TO = "position: sticky; top: env(safe-area-inset-top, 0px); z-index: 50;"


def main() -> None:
    html = (SITE / "index.html").read_text(encoding="utf-8")
    css = (SITE / "assets/css/main.css").read_text(encoding="utf-8")
    js = (SITE / "assets/js/site.js").read_text(encoding="utf-8")

    if STICKY_FROM not in css:
        raise SystemExit("sticky header rule not found in main.css — update STICKY_FROM")
    css = css.replace(STICKY_FROM, STICKY_TO)

    body = re.search(r"<body>(.*)</body>", html, re.S)
    if not body:
        raise SystemExit("could not find <body> in index.html")
    content = re.sub(r'<script src="[^"]+"[^>]*></script>', "", body.group(1))

    OUT.write_text(
        "<title>MeasureBase Homepage</title>\n"
        '<meta name="claude:viewport-fit-sides" content="cover">\n'
        f"{FONTS}\n"
        f"<style>{PREVIEW_CSS}{css}</style>\n"
        '<div class="pv-banner">Design preview — section links are placeholders, '
        "those pages are not built yet. The converter and theme toggle are live.</div>\n"
        f"{content}\n"
        '<div class="pv-note" id="pv-note" hidden></div>\n'
        f"<script>{js}{PREVIEW_JS}</script>\n",
        encoding="utf-8",
    )
    print(f"wrote {OUT} ({OUT.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
