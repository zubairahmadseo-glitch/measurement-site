NEW = '''HOWWE_BODY = f\'\'\'{pagehead("How we measure", "The sources we trust, the instruments we use, and what the date on every figure means.", [("Tools", "/tools/")])}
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
      data sheet or technical page from the company that makes the thing. Quoted with the document
      name so you can find it. This is the only tier where a figure is a statement of intent by the
      people who built the product.</span></div></li>
    <li><div><strong>A published standard</strong><span>ISO, IEC, ANSI, ASTM, NATO, BIPM, or a
      sport&rsquo;s governing body — where the item is defined by a standard rather than by one
      company. A4 paper is ISO 216. A bank card is ISO/IEC 7810. A football pitch is defined by the
      Laws of the Game.</span></div></li>
    <li><div><strong>Retailer listings</strong><span>Only when no specification or standard exists,
      and only where several independent retailers agree. Shipping dimensions are never used as
      product dimensions — a box is bigger than what is in it, and retailer data mixes the two
      constantly.</span></div></li>
    <li><div><strong>Our own measurement</strong><span>Taken with a digital caliper and published
      with a photograph of the reading and the date it was taken. The last resort, not the first,
      because one object is not the production run.</span></div></li>
  </ol>

  <h2>A worked example: what &ldquo;202&rdquo; on a can means</h2>
  <p>Can specifications are written in a code that looks like a part number and is actually a
    measurement. A drinks can described as <span class="num">202/211</span> has a 202 lid on a 211
    body. Those numbers are inches and sixteenths: <strong>211 is 2&nbsp;<sup>11</sup>⁄<sub>16</sub>
    in, about 66&nbsp;mm</strong>, and <strong>202 is 2&nbsp;<sup>2</sup>⁄<sub>16</sub> in, about
    54&nbsp;mm</strong>. The body is necked in at the top so a narrower lid can be seamed on, which
    is why a can is wider at the middle than at the rim.</p>
  <div class="callout warn">
    <h3>And here is why the tier order exists</h3>
    <p>One widely indexed page states that 202 means 2&nbsp;<sup>6</sup>⁄<sub>16</sub> in, or
      60.33&nbsp;mm. That is not what the convention produces, and it does not match the can-maker
      drawings or the other references. A figure like that spreads because it is easy to copy and
      nobody checks the arithmetic. It is also exactly the kind of number that would pass unnoticed
      on a page with no sources on it.</p>
  </div>
  <p>Even inside one manufacturer, the current document matters. Two seam specification sheets from
    the same can maker give the filled height of a 12&nbsp;oz 202/211 can as 4.534&nbsp;in
    (115.16&nbsp;mm) and 4.500&nbsp;in (114.30&nbsp;mm). Both are real; they are different revisions.
    Where that happens, the page says which document it used and when.</p>

  <h2>The instruments</h2>
  <p>Where we measure something ourselves, it is with a digital caliper reading to
    <span class="num">0.01&nbsp;mm</span>. Resolution is not accuracy: a caliper of that class is
    typically specified at about <span class="num">±0.02&nbsp;mm</span> over a 150–200&nbsp;mm range
    and nearer <span class="num">±0.03&nbsp;mm</span> on a 300&nbsp;mm instrument. So a reading of
    66.00&nbsp;mm is honestly a reading of 66.0&nbsp;mm, and we publish it that way.</p>
  <p>Longer dimensions are taken with a steel rule or a tape, which are far coarser than a caliper,
    and are reported to the precision the instrument actually supports rather than to the precision
    the arithmetic suggests.</p>
  <div class="callout">
    <p><strong>At the time of writing, no figure on this site rests on our own measurement.</strong>
      Everything published so far comes from a standard or a manufacturer specification. When that
      changes, the figure will say so and carry the photograph.</p>
  </div>

  <h2>Tolerance, and why a number is rarely one number</h2>
  <p>Most published dimensions are a target, not a guarantee. ISO 216 allows an A4 sheet to vary by
    <span class="num">±2&nbsp;mm</span> on any dimension between 150 and 600&nbsp;mm, so a sheet
    sold as 210 × 297&nbsp;mm may legitimately measure anywhere from 208 × 295 to
    212 × 299&nbsp;mm and still meet the standard. The German national version, DIN 476, holds
    tighter limits than ISO does.</p>
  <p>Where a manufacturer publishes a tolerance, we show it with the figure rather than averaging it
    away. A can specified at 66.0&nbsp;mm ±0.3 is not the same claim as a can measured once at
    66.0&nbsp;mm, and treating them as the same is how a soft number becomes a hard one.</p>

  <h3>Rounding</h3>
  <ul>
    <li>Inches first, with the metric equivalent alongside, every time</li>
    <li>Millimetres to one decimal place; inches to three</li>
    <li>Fractional inches to the nearest 64th, the finest marking on a standard rule</li>
    <li>Conversions are always taken from the source value, never from another conversion</li>
  </ul>

  <h2>When sources disagree</h2>
  <p>If two credible sources give different figures, the page shows both, names each one, and says
    which we would use and why. We do not quietly pick one and present it as settled. A reader who
    can see the disagreement is better served than one who is handed false certainty.</p>

  <h2>What the verification date means</h2>
  <p>Each specification carries a mark like this one:</p>
  <p><span class="verified">{svg("check", 11, 2.6)} SOURCE: MANUFACTURER SPEC · VERIFIED {TODAY}</span></p>
  <p>That date is the day the figure was last checked <em>against its source</em> — not the day the
    page was edited for style, and not the day it was published. Products change. A can is
    redesigned, a standard is revised, a size is discontinued. A figure with an old date is not
    necessarily wrong, but it is a figure nobody has looked at recently, and you are entitled to
    know which you are reading.</p>

  <h2>What we will not publish</h2>
  <ul>
    <li>A dimension we cannot attribute to a source. If we cannot cite it, it does not go on the page</li>
    <li>A shipping or packaged dimension presented as a product dimension</li>
    <li>A figure copied from another website. Other sites are not sources; the documents behind them are</li>
    <li>A converted figure dressed up with more decimal places than the original had</li>
    <li>An AI-generated photograph of an object we claim to have measured</li>
  </ul>

  <h2>Corrections</h2>
  <p>If a number here is wrong, we want to know, and we would rather hear it from you than leave it
    standing. Every specification page carries a correction link, and the
    <a href="/corrections/">corrections page</a> sets out what happens next and lists every
    correction already made. The log is public on purpose: a reference site with no corrections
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
      tolerance sits behind a paywall, so the ruler uses the nominal figure and the calibration is
      only as good as that assumption</li>
  </ul>
</div></section>
\'\'\''''
