/* MeasureBase — homepage behaviour.
   Progressive enhancement only: every link and every number on the page is in
   the HTML already. If this file fails to load, nothing is lost but the
   converter, the theme toggle and the mobile nav.
   US audience: imperial units are listed first in every category. */
(function () {
  'use strict';

  /* ---------- units ---------------------------------------------------- */
  /* factor = how many base units in one of this unit.
     base: length = inch, weight = ounce, volume = US fluid ounce. */
  var CATS = {
    length: {
      base: 'in',
      units: [
        ['in', 'Inches', 1],
        ['ft', 'Feet', 12],
        ['yd', 'Yards', 36],
        ['mi', 'Miles', 63360],
        ['mm', 'Millimetres', 1 / 25.4],
        ['cm', 'Centimetres', 1 / 2.54],
        ['m', 'Metres', 1 / 0.0254],
        ['km', 'Kilometres', 1 / 0.0000254]
      ]
    },
    weight: {
      base: 'oz',
      units: [
        ['oz', 'Ounces', 1],
        ['lb', 'Pounds', 16],
        ['st', 'Stone', 224],
        ['g', 'Grams', 1 / 28.349523125],
        ['kg', 'Kilograms', 1000 / 28.349523125]
      ]
    },
    volume: {
      base: 'floz',
      units: [
        ['floz', 'Fluid ounces (US)', 1],
        ['cup', 'Cups (US)', 8],
        ['pt', 'Pints (US)', 16],
        ['gal', 'Gallons (US)', 128],
        ['ml', 'Millilitres', 1 / 29.5735295625],
        ['l', 'Litres', 1000 / 29.5735295625],
        ['flozuk', 'Fluid ounces (UK)', 28.4130625 / 29.5735295625]
      ]
    }
  };

  /* Temperature is not a ratio scale, so it is handled separately. */
  var TEMP = {
    units: [['f', 'Fahrenheit'], ['c', 'Celsius'], ['k', 'Kelvin']],
    toC: { f: function (v) { return (v - 32) * 5 / 9; }, c: function (v) { return v; }, k: function (v) { return v - 273.15; } },
    fromC: { f: function (v) { return v * 9 / 5 + 32; }, c: function (v) { return v; }, k: function (v) { return v + 273.15; } }
  };

  var el = function (id) { return document.getElementById(id); };
  var form = el('converter');
  if (!form) return;

  var catBtns = Array.prototype.slice.call(document.querySelectorAll('[data-cat]'));
  var amount = el('conv-amount');
  var from = el('conv-from');
  var to = el('conv-to');
  var out = el('conv-out');
  var alt = el('conv-alt');
  var swap = el('conv-swap');
  var cat = 'length';

  function label(c, code) {
    if (c === 'temp') {
      for (var i = 0; i < TEMP.units.length; i++) if (TEMP.units[i][0] === code) return TEMP.units[i][1];
      return code;
    }
    var u = CATS[c].units;
    for (var j = 0; j < u.length; j++) if (u[j][0] === code) return u[j][1];
    return code;
  }

  function fill(sel, c, selected) {
    sel.innerHTML = '';
    var list = c === 'temp' ? TEMP.units : CATS[c].units.map(function (u) { return [u[0], u[1]]; });
    list.forEach(function (u) {
      var o = document.createElement('option');
      o.value = u[0];
      o.textContent = u[1];
      if (u[0] === selected) o.selected = true;
      sel.appendChild(o);
    });
  }

  /* Round to a sensible number of significant figures rather than a fixed
     number of decimals, so 0.0394 and 1234.5 both read correctly. */
  function fmt(n) {
    if (!isFinite(n)) return '—';
    var a = Math.abs(n);
    var d = a === 0 ? 0 : a < 0.01 ? 6 : a < 1 ? 4 : a < 100 ? 3 : a < 10000 ? 2 : 1;
    var s = n.toFixed(d);
    if (s.indexOf('.') > -1) s = s.replace(/0+$/, '').replace(/\.$/, '');
    var parts = s.split('.');
    parts[0] = parts[0].replace(/\B(?=(\d{3})+(?!\d))/g, ',');
    return parts.join('.');
  }

  /* Nearest practical fraction of an inch — what trade and DIY readers want
     instead of 0.3937. Denominator 64 is the finest marking on a US rule. */
  function toFraction(inches) {
    if (!isFinite(inches)) return '';
    var sign = inches < 0 ? '-' : '';
    var v = Math.abs(inches);
    var whole = Math.floor(v);
    var num = Math.round((v - whole) * 64);
    var den = 64;
    if (num === 64) { whole += 1; num = 0; }
    while (num > 0 && num % 2 === 0) { num /= 2; den /= 2; }
    if (num === 0) return sign + whole + '"';
    return sign + (whole ? whole + ' ' : '') + num + '/' + den + '"';
  }

  function factor(c, code) {
    var u = CATS[c].units;
    for (var i = 0; i < u.length; i++) if (u[i][0] === code) return u[i][2];
    return 1;
  }

  function convert() {
    var raw = parseFloat(amount.value);
    if (isNaN(raw)) { out.textContent = '—'; alt.textContent = 'Enter a number to convert.'; return; }
    var f = from.value, t = to.value, result;

    if (cat === 'temp') {
      result = TEMP.fromC[t](TEMP.toC[f](raw));
    } else {
      result = raw * factor(cat, f) / factor(cat, t);
    }

    out.textContent = fmt(result) + ' ' + (cat === 'temp' ? '°' + t.toUpperCase() : t);
    var notes = [];
    notes.push(fmt(raw) + ' ' + label(cat, f).toLowerCase() + ' = ' + fmt(result) + ' ' + label(cat, t).toLowerCase());
    if (cat === 'length' && t === 'in') notes.push('nearest 64th: ' + toFraction(result));
    if (cat === 'length' && f === 'in') notes.push('entered as ' + toFraction(raw));
    alt.textContent = notes.join(' · ');
  }

  function setCat(c) {
    cat = c;
    catBtns.forEach(function (b) { b.setAttribute('aria-pressed', String(b.dataset.cat === c)); });
    var defaults = { length: ['in', 'cm'], weight: ['oz', 'g'], volume: ['floz', 'ml'], temp: ['f', 'c'] };
    fill(from, c, defaults[c][0]);
    fill(to, c, defaults[c][1]);
    convert();
  }

  catBtns.forEach(function (b) { b.addEventListener('click', function () { setCat(b.dataset.cat); }); });
  [amount, from, to].forEach(function (n) {
    n.addEventListener('input', convert);
    n.addEventListener('change', convert);
  });
  if (swap) swap.addEventListener('click', function () {
    var a = from.value; from.value = to.value; to.value = a; convert();
  });
  form.addEventListener('submit', function (e) { e.preventDefault(); convert(); });

  setCat('length');

  /* ---------- theme ---------------------------------------------------- */
  var tbtn = el('theme-toggle');
  function applyTheme(t) {
    if (t === 'dark' || t === 'light') document.documentElement.setAttribute('data-theme', t);
    else document.documentElement.removeAttribute('data-theme');
    if (tbtn) tbtn.setAttribute('aria-label', 'Switch colour theme (currently ' + (t || 'system') + ')');
  }
  var saved = null;
  try { saved = localStorage.getItem('mb-theme'); } catch (e) { /* private mode */ }
  applyTheme(saved);
  if (tbtn) tbtn.addEventListener('click', function () {
    var cur = document.documentElement.getAttribute('data-theme');
    var next = cur === 'dark' ? 'light' : 'dark';
    applyTheme(next);
    try { localStorage.setItem('mb-theme', next); } catch (e) { /* ignore */ }
  });

  /* ---------- mobile nav ------------------------------------------------ */
  var navBtn = el('nav-toggle'), nav = el('primary-nav');
  function syncNav() {
    if (!nav || !navBtn) return;
    if (window.matchMedia('(min-width: 901px)').matches) { nav.hidden = false; navBtn.setAttribute('aria-expanded', 'false'); }
    else if (navBtn.getAttribute('aria-expanded') !== 'true') { nav.hidden = true; }
  }
  if (navBtn && nav) {
    navBtn.addEventListener('click', function () {
      var open = navBtn.getAttribute('aria-expanded') === 'true';
      navBtn.setAttribute('aria-expanded', String(!open));
      nav.hidden = open;
    });
    window.addEventListener('resize', syncNav);
    syncNav();
  }
})();
