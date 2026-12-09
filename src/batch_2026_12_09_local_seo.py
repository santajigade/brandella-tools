"""Batch 34 (2026-12-09): Local SEO Tools, fourth tool (Lat Long Converter).
Search demand: "lat long converter", "dms to decimal" and "latitude longitude converter" are served by Omni Calculator,
Engineering Toolbox, OpenCage, Miniwebtool, FCC style converters and many university GIS pages, so the query is well
established. Most convert one format, one point at a time.
Value: local businesses and SEOs need exact decimal coordinates for LocalBusiness schema (geo), store locators,
citation sites and Maps links, but coordinates arrive in every format (DMS from a survey or GPS, DMM from a phone,
a Google Maps URL, decimal commas from European tools). This reads all of them, fixes swapped or comma style values,
converts lists in bulk, and outputs the schema geo block and Maps links ready to paste.
Rejected first idea: a Google review link generator. Google Business Profile now gives the review link and QR code
itself (support.google.com/business/answer/16816815), and the placeid writereview URL gave 400 errors for some users
in 2026, so it fails the value test.
Facts checked 2026-12-09:
- Google Maps help (support.google.com/maps/answer/18539): accepted examples DD 41.40338, 2.17403;
  DMS 41°24'12.2"N 2°10'26.5"E; DMM 41 24.2028, 2 10.4418. Use a period for decimals, not a comma; latitude first;
  latitude between -90 and 90, longitude between -180 and 180.
- Google LocalBusiness structured data: geo.latitude and geo.longitude, precision at least 5 decimal places.
- schema.org GeoCoordinates: latitude and longitude in WGS 84, e.g. 37.42242 and -122.08585.
- Maps URLs: https://www.google.com/maps/search/?api=1&query=lat%2Clng and /maps/dir/?api=1&destination=...
- Math: 1 degree = 60 minutes = 3600 seconds; 1 degree of latitude is about 111 km, so 5 decimals is about 1.1 m."""
from batch_2026_11_07_developer_tools import F, BASEJS, th

T = 'https://brandella.in/tools/local-seo-tools/'
S = 'https://brandella.in/tools/schema-generators/'
B = 'https://brandella.in/'
EXT = 'target="_blank" rel="noopener"'

LL_ONE = '18°55\'19.2"N 72°50\'04.9"E'
LL_BULK = '''18°55'19.2"N 72°50'04.9"E
28.6129, 77.2295
N 12° 58.3560' E 77° 35.7600'
https://www.google.com/maps/place/Charminar/@17.3615636,78.4720579,17z/data=!3m1!4b1!4m6!3m5!1s0x3bcb978!8m2!3d17.3615636!4d78.4746328
91.7362 26.1445
22,5726 88,3639
95.1, 190.2'''


def SB(i, l):
    return f'<div class="stat-box"><b id="{i}">0</b><span id="{i}L">{l}</span></div>'


def add(TOOLS, STOP_JS):
    _n = len(TOOLS)

    TOOLS.append(dict(
        slug='lat-long-converter', short='LL', name='Lat Long Converter',
        card='Convert latitude and longitude between DMS, DMM and decimal degrees, one point or a whole list, with schema and Maps links ready.',
        title='Lat Long Converter: DMS to Decimal and Back',
        desc='Free lat long converter. Turn DMS, DMM, decimal or Google Maps URLs into clean coordinates, fix swapped values, convert lists and copy the schema geo code.',
        h1='Lat Long Converter',
        lead='Paste coordinates in any format: degrees minutes seconds, decimal minutes, decimal degrees or a Google Maps link. The converter reads them, fixes common mistakes, and gives you every format plus the schema geo code and Maps links, ready to copy.',
        tool='''<style>
.llo{list-style:none;margin:0 0 16px;padding:0}
.llo li{display:flex;gap:10px;align-items:center;padding:9px 0;border-bottom:1px solid #eee;font-size:14px;min-width:0}
.llo li:last-child{border-bottom:0}
.llo span{flex:0 0 118px;font-weight:700;color:#444;font-size:13px}
.llo code{white-space:pre-wrap;flex:1 1 auto;min-width:0;overflow-wrap:anywhere;word-break:break-all;background:#f6f6f6;padding:4px 7px;border-radius:6px;font-size:13px}
.llo button{flex:0 0 auto;font-size:12px;padding:5px 10px;border:1px solid #ccc;background:#fff;border-radius:6px;cursor:pointer}
.llo button:hover{background:#f0f0f0}
.llw{list-style:none;margin:0 0 14px;padding:0;font-size:13.5px}
.llw li{padding:6px 10px;border-radius:7px;margin-bottom:6px;background:#fff0cf;color:#6b4600}
.llw li.i{background:#e6eefc;color:#22468f}
.lltb{overflow:auto;max-height:420px;border:1px solid #e3e3e3;border-radius:10px}
.lltb table{width:100%;border-collapse:collapse;font-size:13px}
.lltb th,.lltb td{padding:7px 9px;border-bottom:1px solid #eee;text-align:left;vertical-align:top}
.lltb td.src{max-width:220px;overflow-wrap:anywhere;word-break:break-all;color:#555}
.lltb tr.er td{background:#fdeceb}
.lltb td.n{color:#a3261a}
@media (max-width:560px){.llo li{flex-wrap:wrap}.llo span{flex-basis:100%}}
</style>
  <div class="tabs" id="llTabs" role="tablist"><button type="button" data-m="one" class="on">Convert One</button><button type="button" data-m="bulk">Bulk Convert</button></div>
  <section class="tool" aria-label="Latitude longitude converter">
    <div class="card" style="min-width:0">
      <h2 id="llHead">Your Coordinates</h2>
      <div id="llOneIn">''' + F('llIn', 'Coordinates or Google Maps link', LL_ONE, ph='18.922, 72.8347') + '''</div>
      <div id="llBulkIn" style="display:none">''' + F('llList', 'One point per line', LL_BULK, tag='textarea', extra=' style="min-height:230px;font-size:13.5px"') + '''</div>
      <div class="row2">
        ''' + F('llDec', 'Decimal places', '6', tag='select', opts=[('4', '4 (about 11 m)'), ('5', '5 (about 1.1 m)'), ('6', '6 (about 11 cm)'), ('7', '7 (about 1 cm)')]) + '''
        ''' + F('llSec', 'Seconds decimals', '1', tag='select', opts=[('0', '0'), ('1', '1'), ('2', '2')]) + '''
      </div>
      <p style="font-size:13px;color:#555;margin:4px 0 0">Works with <code>41°24'12.2"N 2°10'26.5"E</code>, <code>41 24.2028, 2 10.4418</code>, <code>41.40338, 2.17403</code>, <code>N41 24 12 E2 10 26</code> and links copied from Google Maps.</p>
      <div class="actions"><button class="btn" id="llClear" type="button">Clear</button><button class="btn" id="llSwap" type="button">Swap Lat and Long</button></div>
    </div>
    <div class="card" style="min-width:0" id="llOneOut">
      <h2>Converted</h2>
      <div class="kw-result" id="llNote"></div>
      <ul class="llw" id="llWarn"></ul>
      <ul class="llo" id="llRes"></ul>
      <div class="actions" id="llLinks"></div>
    </div>
    <div class="card" style="min-width:0;display:none" id="llBulkOut">
      <h2>Results</h2>
      <div class="stats">''' + SB('llS1', 'Points') + SB('llS2', 'Converted') + SB('llS3', 'Need a look') + '''</div>
      <div class="kw-result" id="llBNote"></div>
      <div class="lltb"><table><thead><tr><th>#</th><th>Latitude</th><th>Longitude</th><th>Notes</th></tr></thead><tbody id="llRows"></tbody></table></div>
      <div class="actions"><button class="btn dark" id="llCsv" type="button">Copy CSV</button><button class="btn" id="llDl" type="button">Download CSV</button><button class="btn" id="llDec2" type="button">Copy Decimal List</button><span class="toast" id="toast">Copied!</span></div>
    </div>
  </section>''',
        js=STOP_JS + BASEJS + r'''
  var mode = 'one', last = null, rows = [];
  function norm(s){
    return String(s).replace(/[′’‘´`]/g, "'").replace(/[″“”]/g, '"').replace(/''/g, '"')
      .replace(/[º˚⁰]/g, '°').replace(/−|–|—/g, '-').replace(/ /g, ' ').trim();
  }
  function fromUrl(s){
    if (!/(google\.[a-z.]+\/maps|maps\.google|goo\.gl|maps\.app)/i.test(s) && !/^https?:/i.test(s)) return null;
    var m = s.match(/!3d(-?\d+(?:\.\d+)?)!4d(-?\d+(?:\.\d+)?)/) || s.match(/[?&](?:query|q|ll|destination|center|daddr)=(-?\d+(?:\.\d+)?)(?:,|%2C)\s*(-?\d+(?:\.\d+)?)/i) || s.match(/@(-?\d+(?:\.\d+)?),(-?\d+(?:\.\d+)?)/);
    if (m) return {lat: +m[1], lng: +m[2], dec: Math.min(dp(m[1]), dp(m[2])), notes: [], src: 'url'};
    if (/maps\.app\.goo\.gl|goo\.gl\/maps/i.test(s)) return {err: 'Short Maps links hide the coordinates. Open the link, then copy the full address bar URL, or right click the pin in Google Maps and copy the numbers.'};
    return {err: 'No coordinates found in this link. Copy the URL after the map has moved to the place, or right click the pin and copy the numbers.'};
  }
  function dp(x){ var m = String(x).match(/[.,](\d+)/); return m ? m[1].length : 0; }
  var ONE = /^([NSEW])?\s*([-+])?\s*(\d+(?:\.\d+)?)\s*(?:°|deg(?:rees?)?\b|:)?\s*(?:(\d+(?:\.\d+)?)\s*(?:'|min(?:utes?)?\b|:)?\s*(?:(\d+(?:\.\d+)?)\s*(?:"|sec(?:onds?)?\b)?)?)?\s*([NSEW])?$/i;
  function one(h){
    var t = h.trim().replace(/^(?:lat(?:itude)?|lon(?:g(?:itude)?)?|lng)\s*[:=]?\s*/i, '').replace(/^[\s,;]+|[\s,;]+$/g, ''), note = [];
    if (/^-?\d+,\d+$/.test(t.replace(/\s/g, '')) || /\d,\d/.test(t)) { t = t.replace(/(\d),(\d)/g, '$1.$2'); note.push('comma'); }
    var m = t.match(ONE);
    if (!m) return {err: 'Could not read "' + h.trim() + '".'};
    if (m[1] && m[6]) return {err: 'Two direction letters in "' + h.trim() + '".'};
    var L = (m[1] || m[6] || '').toUpperCase(), d = m[3], mi = m[4], se = m[5];
    if (mi !== undefined && /\./.test(d)) return {err: 'Degrees have decimals and minutes too in "' + h.trim() + '". Use only one.'};
    if (se !== undefined && /\./.test(mi)) return {err: 'Minutes have decimals and seconds too in "' + h.trim() + '".'};
    if (mi !== undefined && +mi >= 60) return {err: 'Minutes must be under 60 in "' + h.trim() + '".'};
    if (se !== undefined && +se >= 60) return {err: 'Seconds must be under 60 in "' + h.trim() + '".'};
    var v = +d + (mi ? +mi / 60 : 0) + (se ? +se / 3600 : 0);
    if (m[2] === '-' && (L === 'S' || L === 'W')) note.push('double');
    var neg = m[2] === '-' || L === 'S' || L === 'W';
    if (m[2] === '-' && (L === 'N' || L === 'E')) return {err: 'Minus sign with ' + L + ' in "' + h.trim() + '". Use one or the other.'};
    var fmt = se !== undefined ? 'dms' : mi !== undefined ? 'dmm' : 'dd';
    return {v: neg ? -v : v, axis: L === 'N' || L === 'S' ? 'lat' : L === 'E' || L === 'W' ? 'lng' : '', fmt: fmt, dec: fmt === 'dd' ? dp(d) : 9, note: note};
  }
  function split(s){
    var p;
    if (/[;|\t]/.test(s)) { p = s.split(/\s*[;|\t]\s*/).filter(Boolean); return p.length === 2 ? p : null; }
    var L = s.match(/(?<![a-z])[NSEW](?![a-z])/gi);
    if (L && L.length === 2) {
      if (/^[NSEW]/i.test(s)) { var i = s.slice(1).search(/(?<![a-z])[NSEW](?![a-z])/i) + 1; return [s.slice(0, i), s.slice(i)]; }
      var j = s.search(/(?<![a-z])[NSEW](?![a-z])/i) + 1; return [s.slice(0, j), s.slice(j)];
    }
    if (/^\s*[-+]?\d+,\d+\s+[-+]?\d+,\d+\s*$/.test(s)) return s.trim().split(/\s+/);
    if (/,\s/.test(s)) { p = s.split(/,\s+/); if (p.length === 2) return p; }
    var c = (s.match(/,/g) || []).length;
    if (c === 1) return s.split(',');
    var tk = [], re = /[-+]?\d+(?:[.,]\d+)?/g, m;
    while ((m = re.exec(s))) tk.push(m.index);
    if (c === 0 && (tk.length === 2 || tk.length === 4 || tk.length === 6)) { var k = tk[tk.length / 2]; return [s.slice(0, k), s.slice(k)]; }
    return null;
  }
  function parse(raw){
    var s = norm(raw);
    if (!s) return {err: 'Empty line.'};
    if (/https?:|www\.|google\./i.test(s)) return fromUrl(s);
    s = s.replace(/(?<![a-z])(?:lat(?:itude)?|lon(?:g(?:itude)?)?|lng)(?![a-z])\s*[:=]?/gi, ' ').replace(/^[\s,;]+|[\s,;]+$/g, '');
    var p = split(s);
    if (!p) return {err: 'Could not find two values. Put a comma between latitude and longitude.'};
    var a = one(p[0]), b = one(p[1]), notes = [];
    if (a.err) return a; if (b.err) return b;
    if (a.axis && a.axis === b.axis) return {err: 'Both values are marked as ' + (a.axis === 'lat' ? 'latitude (N or S)' : 'longitude (E or W)') + '.'};
    var lat = a, lng = b;
    if (a.axis === 'lng' || b.axis === 'lat') { lat = b; lng = a; notes.push('Longitude came first, so the two were swapped. Google Maps wants latitude first.'); }
    else if (!a.axis && !b.axis && Math.abs(a.v) > 90 && Math.abs(b.v) <= 90) { lat = b; lng = a; notes.push('The first value is above 90, so it must be longitude. The two were swapped.'); }
    if (Math.abs(lat.v) > 90) return {err: 'Latitude must be between -90 and 90.'};
    if (Math.abs(lng.v) > 180) return {err: 'Longitude must be between -180 and 180.'};
    if (a.note.concat(b.note).indexOf('comma') >= 0) notes.push('Decimal commas were changed to points. Google Maps needs a point, as in 41.40338.');
    if (a.note.concat(b.note).indexOf('double') >= 0) notes.push('A minus sign and S or W were both used. Read as south or west.');
    if (!a.axis && !b.axis && a.fmt !== 'dd' && (a.v < 0 || b.v < 0)) notes.push('No N, S, E or W letters, so a minus sign is read as south or west.');
    return {lat: lat.v, lng: lng.v, dec: Math.min(lat.dec, lng.dec), notes: notes, fmt: a.fmt};
  }
  function places(){ return +$('llDec').value; }
  function fx(v, n){ var s = v.toFixed(n); return /^-0\.?0*$/.test(s) ? s.slice(1) : s; }
  function dms(v, axis, sd){
    var L = axis === 'lat' ? (v < 0 ? 'S' : 'N') : (v < 0 ? 'W' : 'E'), f = Math.pow(10, sd);
    var t = Math.round(Math.abs(v) * 3600 * f) / f, d = Math.floor(t / 3600), m = Math.floor((t - d * 3600) / 60), s = t - d * 3600 - m * 60;
    var ss = s.toFixed(sd); if (+ss < 10) ss = '0' + ss;
    return d + '°' + (m < 10 ? '0' : '') + m + "'" + ss + '"' + L;
  }
  function dmm(v, axis){
    var L = axis === 'lat' ? (v < 0 ? 'S' : 'N') : (v < 0 ? 'W' : 'E');
    var t = Math.round(Math.abs(v) * 60 * 10000) / 10000, d = Math.floor(t / 60), m = (t - d * 60).toFixed(4);
    return d + '°' + (+m < 10 ? '0' : '') + m + "'" + L;
  }
  function out(r){
    var n = places(), sd = +$('llSec').value, la = fx(r.lat, n), lo = fx(r.lng, n), q = encodeURIComponent(la + ',' + lo);
    return {
      dd: la + ', ' + lo, la: la, lo: lo,
      dms: dms(r.lat, 'lat', sd) + ' ' + dms(r.lng, 'lng', sd),
      dmm: dmm(r.lat, 'lat') + ' ' + dmm(r.lng, 'lng'),
      map: 'https://www.google.com/maps/search/?api=1&query=' + q,
      dir: 'https://www.google.com/maps/dir/?api=1&destination=' + q,
      geo: '"geo": {\n  "@type": "GeoCoordinates",\n  "latitude": ' + la + ',\n  "longitude": ' + lo + '\n}'
    };
  }
  function row(lab, val, id){ return '<li><span>' + lab + '</span><code id="' + id + '">' + esc(val) + '</code><button type="button" data-c="' + id + '">Copy</button></li>'; }
  function runOne(){
    var v = $('llIn').value; last = null;
    $('llWarn').innerHTML = ''; $('llRes').innerHTML = ''; $('llLinks').innerHTML = '';
    if (!v.trim()) return say('llNote', '', 'Paste coordinates or a Google Maps link to convert them.');
    var r = parse(v);
    if (r.err) return say('llNote', 'bad', esc(r.err));
    last = r; var o = out(r), w = r.notes.slice();
    if (r.dec < 5 && (r.fmt === 'dd' || r.src === 'url')) w.push('The input has only ' + r.dec + ' decimal place' + (r.dec === 1 ? '' : 's') + ', which is about ' + ['111 km', '11 km', '1.1 km', '110 m', '11 m'][r.dec] + ' of accuracy. Google asks for at least 5 in LocalBusiness schema, so take a more exact reading.');
    $('llWarn').innerHTML = w.map(function(x){ return '<li>' + esc(x) + '</li>'; }).join('');
    say('llNote', 'ok', '<strong>' + esc(o.dd) + '</strong> &nbsp;' + (r.lat >= 0 ? 'North' : 'South') + ' of the equator, ' + (r.lng >= 0 ? 'east' : 'west') + ' of Greenwich.');
    $('llRes').innerHTML = row('Decimal degrees', o.dd, 'llO1') + row('Latitude', o.la, 'llO2') + row('Longitude', o.lo, 'llO3') + row('DMS', o.dms, 'llO4') + row('Decimal minutes', o.dmm, 'llO5') + row('Schema geo', o.geo, 'llO6') + row('Maps link', o.map, 'llO7') + row('Directions link', o.dir, 'llO8');
    $('llLinks').innerHTML = '<a class="btn dark" href="' + esc(o.map) + '" target="_blank" rel="noopener">Check on Google Maps</a><span class="toast" id="toast2">Copied!</span>';
  }
  function csvq(s){ s = String(s); return /[",\n]/.test(s) ? '"' + s.replace(/"/g, '""') + '"' : s; }
  function runBulk(){
    var lines = $('llList').value.split(/\r?\n/).filter(function(x){ return x.trim(); }).slice(0, 5000), ok = 0, look = 0, html = [];
    rows = lines.map(function(l, i){
      var r = parse(l), o = r.err ? null : out(r), notes = r.err ? [r.err] : r.notes.slice();
      if (!r.err && r.dec < 5 && (r.fmt === 'dd' || r.src === 'url')) notes.push('Only ' + r.dec + ' decimals, under the 5 Google asks for in schema.');
      if (o) ok++; if (notes.length) look++;
      if (i < 300) html.push('<tr' + (r.err ? ' class="er"' : '') + '><td>' + (i + 1) + '</td>' + (o ? '<td>' + esc(o.la) + '</td><td>' + esc(o.lo) + '</td>' : '<td colspan="2" class="src">' + esc(l.trim().slice(0, 120)) + '</td>') + '<td' + (r.err ? ' class="n"' : '') + '>' + esc(notes.join(' ')) + '</td></tr>');
      return {src: l.trim(), o: o, note: notes.join(' ')};
    });
    $('llS1').textContent = fmtN(rows.length); $('llS2').textContent = fmtN(ok); $('llS3').textContent = fmtN(look);
    $('llRows').innerHTML = html.join('') + (rows.length > 300 ? '<tr><td colspan="4">Showing the first 300 rows. Copy or download the CSV for all ' + fmtN(rows.length) + '.</td></tr>' : '');
    if (!rows.length) say('llBNote', '', 'Paste one point per line.');
    else if (ok === rows.length && !look) say('llBNote', 'ok', 'All ' + fmtN(ok) + ' points converted cleanly.');
    else say('llBNote', ok === rows.length ? 'warn' : 'bad', fmtN(ok) + ' of ' + fmtN(rows.length) + ' converted. Check the rows with notes' + (ok < rows.length ? ', and fix the red ones by hand.' : '.'));
  }
  function csv(){
    return ['input,latitude,longitude,dms,decimal_minutes,notes'].concat(rows.map(function(r){
      return [r.src, r.o ? r.o.la : '', r.o ? r.o.lo : '', r.o ? r.o.dms : '', r.o ? r.o.dmm : '', r.note].map(csvq).join(',');
    })).join('\n');
  }
  function run(){ if (mode === 'one') runOne(); else runBulk(); }
  document.querySelectorAll('#llTabs button').forEach(function(btn){
    btn.addEventListener('click', function(){
      mode = btn.getAttribute('data-m');
      document.querySelectorAll('#llTabs button').forEach(function(x){ x.classList.toggle('on', x === btn); });
      var b = mode === 'bulk';
      $('llOneIn').style.display = b ? 'none' : ''; $('llBulkIn').style.display = b ? '' : 'none';
      $('llOneOut').style.display = b ? 'none' : ''; $('llBulkOut').style.display = b ? '' : 'none';
      $('llSwap').style.display = b ? 'none' : '';
      run();
    });
  });
  $('llRes').addEventListener('click', function(e){ var id = e.target.getAttribute && e.target.getAttribute('data-c'); if (id) copyText($(id).textContent, 'toast2'); });
  ['llIn', 'llList'].forEach(function(i){ $(i).addEventListener('input', run); });
  ['llDec', 'llSec'].forEach(function(i){ $(i).addEventListener('change', run); });
  $('llClear').onclick = function(){ if (mode === 'one') { $('llIn').value = ''; $('llIn').focus(); } else { $('llList').value = ''; $('llList').focus(); } run(); };
  $('llSwap').onclick = function(){ if (!last) return; var n = places(); $('llIn').value = fx(last.lng, n) + ', ' + fx(last.lat, n); run(); };
  $('llCsv').onclick = function(){ if (rows.length) copyText(csv(), 'toast'); };
  $('llDl').onclick = function(){ if (rows.length) download('coordinates.csv', csv(), 'text/csv'); };
  $('llDec2').onclick = function(){ if (rows.length) copyText(rows.map(function(r){ return r.o ? r.o.dd : ''; }).join('\n'), 'toast'); };
  window.__ll = {parse: parse, out: out, dms: dms};
  run();
''',
        content=f'''
    <h2>What Is a Lat Long Converter?</h2>
    <p>Every place on Earth has two numbers: <strong>latitude</strong>, how far north or south of the equator it is, and <strong>longitude</strong>, how far east or west of Greenwich it is. The trouble is that those numbers come in several formats. A GPS or survey gives degrees, minutes and seconds. A phone may show decimal minutes. Google Maps and schema markup want decimal degrees.</p>
    <p>This converter reads all of them, plus links copied from Google Maps, and turns them into every format at once. It also catches the mistakes that put a pin in the wrong country, such as swapped values, a decimal comma or a missing minus sign, and it converts a whole list of locations in one go.</p>

    <h2>How to Use the Converter</h2>
    <ol>
      <li><strong>Paste your coordinates</strong> in any format, or a Google Maps URL. The result updates as you type.</li>
      <li><strong>Pick how many decimal places</strong> you want. Six is a good default for business locations.</li>
      <li><strong>Read the notes.</strong> Amber notes tell you if values were swapped, commas were fixed or the input is not precise enough.</li>
      <li><strong>Copy what you need:</strong> decimal degrees, DMS, the schema <code>geo</code> block, or a Maps link to share.</li>
      <li><strong>For many locations,</strong> switch to Bulk Convert, paste one point per line and download the CSV.</li>
    </ol>

    <h2>Coordinate Formats Explained</h2>
    <div style="overflow-x:auto"><table class="lim">
      {th('Format', 'Example', 'Where you see it')}
      <tbody>
        <tr><td>Decimal degrees (DD)</td><td><code>41.40338, 2.17403</code></td><td>Google Maps, schema markup, spreadsheets, store locators</td></tr>
        <tr><td>Degrees, minutes, seconds (DMS)</td><td><code>41°24'12.2"N 2°10'26.5"E</code></td><td>Survey documents, property papers, GPS devices, Wikipedia</td></tr>
        <tr><td>Degrees and decimal minutes (DMM)</td><td><code>41 24.2028, 2 10.4418</code></td><td>Marine and aviation GPS, some phone apps</td></tr>
      </tbody>
    </table></div>
    <p>The examples come from <a href="https://support.google.com/maps/answer/18539?hl=en" {EXT}>Google's own help page on coordinates</a>, which also sets the rules the converter follows: latitude first, a point for decimals, latitude between minus 90 and 90, and longitude between minus 180 and 180. One degree equals 60 minutes, and one minute equals 60 seconds. South and west are written as negative numbers in decimal degrees.</p>

    <h2>How Many Decimal Places Do You Need?</h2>
    <div style="overflow-x:auto"><table class="lim">
      {th('Decimals', 'Accuracy, roughly', 'Good for')}
      <tbody>
        <tr><td>3</td><td>110 m</td><td>A neighbourhood</td></tr>
        <tr><td>4</td><td>11 m</td><td>A street block</td></tr>
        <tr><td>5</td><td>1.1 m</td><td>A shop entrance, the minimum Google asks for in LocalBusiness schema</td></tr>
        <tr><td>6</td><td>11 cm</td><td>A precise pin, the best default for business locations</td></tr>
      </tbody>
    </table></div>
    <p>These figures are for latitude. Longitude steps shrink as you move away from the equator, so they are a little smaller still in India or Europe.</p>

    <h2>Tips for Local Businesses</h2>
    <ul>
      <li><strong>Take coordinates from the real door.</strong> In Google Maps, right click your entrance and click the numbers at the top of the menu to copy them, then paste them here.</li>
      <li><strong>Use the same pin everywhere.</strong> Your schema, website map, store locator and citation sites should all point to one spot. Matching location data is part of good NAP consistency.</li>
      <li><strong>Watch for swapped values.</strong> Many tools and CSV exports put longitude first. The converter flags it, but check your source too.</li>
      <li><strong>Never round to 2 or 3 decimals.</strong> That can move your pin by hundreds of metres, onto a competitor's street.</li>
      <li><strong>Your data stays private.</strong> Everything runs in your browser. No location you paste is uploaded or saved.</li>
    </ul>

    <h2>Put Your Coordinates to Work</h2>
    <p>The most common use for exact coordinates is the <code>geo</code> property in your markup, which <a href="https://schema.org/GeoCoordinates" {EXT}>schema.org defines</a> in WGS 84, the same system GPS and Google Maps use. Learn how to add it in our guide to <a href="{B}localbusiness-schema-markup/">LocalBusiness schema markup</a>, see why location signals matter in <a href="{B}how-to-rank-higher-on-google-maps-2026/">how to rank higher on Google Maps</a>, and keep listings in line with <a href="{B}local-citations-explained-seo/">local citations explained</a>. Then paste your decimal coordinates into the <a href="{S}local-business-schema-generator/">Local Business Schema Generator</a> to build the full markup.</p>
''',
        faqs=[
            ("How do I convert DMS to decimal degrees?", "Divide the minutes by 60 and the seconds by 3,600, then add both to the degrees. Make the result negative for south or west. For example, 41°24'12.2\" N is 41 + 24/60 + 12.2/3600, which is 41.403389. The converter does this for you and handles both values at once."),
            ("Which comes first, latitude or longitude?", "Latitude comes first in Google Maps and in most place formats, as in 41.40338, 2.17403. Some files, such as GeoJSON and many CSV exports, put longitude first. If the first value is above 90 or carries an E or W, the converter swaps them for you and says so."),
            ("How many decimal places should my business coordinates have?", "Use at least 5, which is about 1 metre of accuracy. Google asks for at least 5 decimal places in LocalBusiness structured data. Six decimals is a safe default and pins the exact entrance."),
            ("How do I get coordinates from Google Maps?", "On a computer, right click the place on the map and click the numbers at the top of the menu to copy them. You can also paste the full Google Maps URL of a place into this converter, and it reads the pin from the link."),
        ],
        related=[("LocalBusiness Schema Markup", "localbusiness-schema-markup"), ("How to Rank Higher on Google Maps in 2026", "how-to-rank-higher-on-google-maps-2026"),
                 ("Local Citations Explained", "local-citations-explained-seo"), ("NAP Consistency: The Hidden Local SEO Ranking Factor", "nap-consistency-hidden-local-seo-ranking-factor")],
    ))

    for t in TOOLS[_n:]:
        t['cat'] = 'local-seo-tools'; t['updated'] = '2026-12-09'
