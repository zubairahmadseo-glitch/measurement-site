/* MeasureTimes — site behaviour.
   Progressive enhancement: all copy and every link is in the HTML already.
   US audience, so imperial units are listed first in every category. */
(function () {
  'use strict';
  var $ = function (id) { return document.getElementById(id); };
  var all = function (sel) { return Array.prototype.slice.call(document.querySelectorAll(sel)); };

  /* ================= theme ================= */
  var tbtn = $('theme-toggle');
  function applyTheme(t) {
    if (t === 'dark' || t === 'light') document.documentElement.setAttribute('data-theme', t);
    else document.documentElement.removeAttribute('data-theme');
  }
  try { applyTheme(localStorage.getItem('mb-theme')); } catch (e) {}
  if (tbtn) tbtn.addEventListener('click', function () {
    var next = document.documentElement.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
    applyTheme(next);
    try { localStorage.setItem('mb-theme', next); } catch (e) {}
  });

  /* ================= nav ================= */
  var navBtn = $('nav-toggle'), nav = $('primary-nav');
  function desktop() { return window.matchMedia('(min-width: 1001px)').matches; }
  if (navBtn && nav) {
    navBtn.addEventListener('click', function () {
      var open = navBtn.getAttribute('aria-expanded') === 'true';
      navBtn.setAttribute('aria-expanded', String(!open));
      nav.hidden = open;
    });
    var sync = function () { if (desktop()) { nav.hidden = false; navBtn.setAttribute('aria-expanded', 'false'); } else if (navBtn.getAttribute('aria-expanded') !== 'true') nav.hidden = true; };
    window.addEventListener('resize', sync); sync();
  }
  function closeAll(except) {
    all('[data-dd]').forEach(function (b) {
      if (b === except) return;
      b.setAttribute('aria-expanded', 'false');
      var p = $(b.getAttribute('aria-controls')); if (p) p.hidden = true;
    });
  }
  all('[data-dd]').forEach(function (btn) {
    btn.addEventListener('click', function (e) {
      e.stopPropagation();
      var open = btn.getAttribute('aria-expanded') === 'true';
      closeAll(btn);
      btn.setAttribute('aria-expanded', String(!open));
      var panel = $(btn.getAttribute('aria-controls'));
      if (panel) panel.hidden = open;
    });
  });
  document.addEventListener('click', function () { if (desktop()) closeAll(null); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') closeAll(null); });

  /* ================= converter ================= */
  var CATS = {
    length: { units: [['in','Inches',1],['ft','Feet',12],['yd','Yards',36],['mi','Miles',63360],
      ['mm','Millimeters',1/25.4],['cm','Centimeters',1/2.54],['m','Meters',1/0.0254],['km','Kilometers',1/0.0000254]] },
    weight: { units: [['oz','Ounces',1],['lb','Pounds',16],['st','Stone',224],
      ['g','Grams',1/28.349523125],['kg','Kilograms',1000/28.349523125]] },
    volume: { units: [['floz','Fluid ounces (US)',1],['cup','Cups (US)',8],['pt','Pints (US)',16],['gal','Gallons (US)',128],
      ['ml','Milliliters',1/29.5735295625],['l','Liters',1000/29.5735295625],['flozuk','Fluid ounces (UK)',28.4130625/29.5735295625]] }
  };
  var TEMP = {
    units: [['f','Fahrenheit'],['c','Celsius'],['k','Kelvin']],
    toC: { f: function(v){return (v-32)*5/9;}, c: function(v){return v;}, k: function(v){return v-273.15;} },
    fromC: { f: function(v){return v*9/5+32;}, c: function(v){return v;}, k: function(v){return v+273.15;} }
  };
  function fmt(n) {
    if (!isFinite(n)) return '—';
    var a = Math.abs(n), d = a === 0 ? 0 : a < 0.01 ? 6 : a < 1 ? 4 : a < 100 ? 3 : a < 10000 ? 2 : 1;
    var s = n.toFixed(d);
    if (s.indexOf('.') > -1) s = s.replace(/0+$/, '').replace(/\.$/, '');
    var p = s.split('.'); p[0] = p[0].replace(/\B(?=(\d{3})+(?!\d))/g, ','); return p.join('.');
  }
  /* Nearest 64th of an inch — the finest marking on a US rule, and what trade
     readers want instead of 0.3937. */
  function frac(inches) {
    if (!isFinite(inches)) return '';
    var sign = inches < 0 ? '-' : '', v = Math.abs(inches);
    var whole = Math.floor(v), num = Math.round((v - whole) * 64), den = 64;
    if (num === 64) { whole += 1; num = 0; }
    while (num > 0 && num % 2 === 0) { num /= 2; den /= 2; }
    if (num === 0) return sign + whole + '"';
    return sign + (whole ? whole + ' ' : '') + num + '/' + den + '"';
  }
  var form = $('converter');
  if (form) {
    var cat = 'length';
    var amount = $('conv-amount'), from = $('conv-from'), to = $('conv-to');
    var out = $('conv-out'), alt = $('conv-alt'), swap = $('conv-swap');
    var tabs = all('[data-cat]');
    function label(c, code) {
      var list = c === 'temp' ? TEMP.units : CATS[c].units;
      for (var i = 0; i < list.length; i++) if (list[i][0] === code) return list[i][1];
      return code;
    }
    function fac(c, code) { var u = CATS[c].units; for (var i = 0; i < u.length; i++) if (u[i][0] === code) return u[i][2]; return 1; }
    function fill(sel, c, pick) {
      sel.innerHTML = '';
      (c === 'temp' ? TEMP.units : CATS[c].units).forEach(function (u) {
        var o = document.createElement('option'); o.value = u[0]; o.textContent = u[1];
        if (u[0] === pick) o.selected = true; sel.appendChild(o);
      });
    }
    function run() {
      var raw = parseFloat(amount.value);
      if (isNaN(raw)) { out.textContent = '—'; alt.textContent = 'Enter a number to convert.'; return; }
      var f = from.value, t = to.value;
      var res = cat === 'temp' ? TEMP.fromC[t](TEMP.toC[f](raw)) : raw * fac(cat, f) / fac(cat, t);
      out.textContent = fmt(res) + ' ' + (cat === 'temp' ? '°' + t.toUpperCase() : t);
      var notes = [fmt(raw) + ' ' + label(cat, f).toLowerCase() + ' = ' + fmt(res) + ' ' + label(cat, t).toLowerCase()];
      if (cat === 'length' && t === 'in') notes.push('nearest 64th: ' + frac(res));
      alt.textContent = notes.join(' · ');
    }
    function setCat(c) {
      cat = c;
      tabs.forEach(function (b) { b.setAttribute('aria-pressed', String(b.dataset.cat === c)); });
      var d = { length: ['in','cm'], weight: ['oz','g'], volume: ['floz','ml'], temp: ['f','c'] }[c];
      fill(from, c, d[0]); fill(to, c, d[1]); run();
    }
    tabs.forEach(function (b) { b.addEventListener('click', function () { setCat(b.dataset.cat); }); });
    [amount, from, to].forEach(function (n) { n.addEventListener('input', run); n.addEventListener('change', run); });
    if (swap) swap.addEventListener('click', function () { var a = from.value; from.value = to.value; to.value = a; run(); });
    form.addEventListener('submit', function (e) { e.preventDefault(); run(); });
    setCat('length');
  }

  /* ================= actual-size ruler ================= */
  var cv = $('ruler-canvas');
  if (cv) {
    var slider = $('calib-slider'), cardSim = $('card-sim'), ppiOut = $('ppi-out');
    var unitBtns = all('[data-runit]'), lenInput = $('ruler-length');
    var CARD_MM = 85.6;                 /* ISO/IEC 7810 ID-1 long edge */
    var ppi = 96, runit = 'in';
    try { var s = localStorage.getItem('mb-ppi'); if (s) ppi = parseFloat(s); } catch (e) {}

    function draw() {
      var dpr = window.devicePixelRatio || 1;
      var wrapW = cv.parentNode.clientWidth - 2;
      var inches = parseFloat(lenInput ? lenInput.value : 6) || 6;
      var pxPerUnit = runit === 'in' ? ppi : ppi / 2.54;
      var needed = Math.ceil(pxPerUnit * inches) + 2;
      var w = Math.max(needed, wrapW), h = 92;
      cv.width = w * dpr; cv.height = h * dpr;
      cv.style.width = w + 'px'; cv.style.height = h + 'px';
      var x = cv.getContext('2d'); x.scale(dpr, dpr);
      var cs = getComputedStyle(document.body);
      var ink = cs.getPropertyValue('--ink').trim() || '#000';
      var face = cs.getPropertyValue('--surface-2').trim() || '#eee';
      var acc = cs.getPropertyValue('--accent-bg').trim() || '#f2a71b';
      x.fillStyle = face; x.fillRect(0, 0, w, h);
      x.fillStyle = acc; x.fillRect(0, 0, w, 6);
      x.strokeStyle = ink; x.fillStyle = ink;
      x.font = '11px "IBM Plex Mono", monospace'; x.textBaseline = 'top';
      var subs = runit === 'in' ? 16 : 10;
      var total = Math.floor(inches * subs);
      for (var i = 0; i <= total; i++) {
        var px = 1 + (i / subs) * pxPerUnit;
        var major = i % subs === 0;
        var half = runit === 'in' ? (i % (subs / 2) === 0) : (i % 5 === 0);
        var len = major ? 34 : half ? 22 : 13;
        x.lineWidth = major ? 1.6 : 1;
        x.beginPath(); x.moveTo(px, 10); x.lineTo(px, 10 + len); x.stroke();
        if (major) x.fillText(String(i / subs), px + 3, 48);
      }
      x.font = '10px "IBM Plex Mono", monospace';
      x.fillText(runit === 'in' ? 'INCHES' : 'CENTIMETERS', 4, h - 16);
    }
    function setPpi(v) {
      ppi = v;
      if (cardSim) cardSim.style.width = (CARD_MM / 25.4 * ppi) + 'px';
      if (ppiOut) ppiOut.textContent = Math.round(ppi) + ' px/inch';
      try { localStorage.setItem('mb-ppi', String(ppi)); } catch (e) {}
      draw();
    }
    if (slider) {
      slider.value = String(ppi);
      slider.addEventListener('input', function () { setPpi(parseFloat(slider.value)); });
    }
    unitBtns.forEach(function (b) {
      b.addEventListener('click', function () {
        runit = b.dataset.runit;
        unitBtns.forEach(function (o) { o.setAttribute('aria-pressed', String(o === b)); });
        draw();
      });
    });
    if (lenInput) lenInput.addEventListener('input', draw);
    window.addEventListener('resize', draw);
    setPpi(ppi);
  }

  /* ================= countdown ================= */
  var cd = $('countdown');
  if (cd) {
    var tgt = $('cd-target'), dh = $('cd-h'), dm = $('cd-m'), ds = $('cd-s'), msg = $('cd-msg');
    function tick() {
      var v = (tgt && tgt.value) || '14:30';
      var parts = v.split(':');
      var hh = parseInt(parts[0], 10), mm = parseInt(parts[1], 10);
      if (isNaN(hh) || isNaN(mm)) return;
      var now = new Date();
      var t = new Date(now.getFullYear(), now.getMonth(), now.getDate(), hh, mm, 0, 0);
      var tomorrow = false;
      if (t <= now) { t.setDate(t.getDate() + 1); tomorrow = true; }
      var diff = Math.floor((t - now) / 1000);
      var h = Math.floor(diff / 3600), m = Math.floor((diff % 3600) / 60), s = diff % 60;
      var pad = function (n) { return (n < 10 ? '0' : '') + n; };
      if (dh) dh.textContent = pad(h); if (dm) dm.textContent = pad(m); if (ds) ds.textContent = pad(s);
      if (msg) {
        var label12 = (((hh + 11) % 12) + 1) + ':' + pad(mm) + ' ' + (hh < 12 ? 'AM' : 'PM');
        msg.textContent = h + ' hours ' + m + ' minutes until ' + label12 +
          (tomorrow ? ' tomorrow — that time has already passed today.' : ' today.');
      }
    }
    if (tgt) tgt.addEventListener('input', tick);
    tick(); setInterval(tick, 1000);
  }

  /* ================= forms (no backend yet) ================= */
  all('form[data-demo]').forEach(function (f) {
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var n = f.querySelector('[data-demo-msg]');
      if (n) { n.hidden = false; n.textContent = 'This form is not connected yet. Wire it to your form handler or email before launch.'; }
    });
  });
})();
