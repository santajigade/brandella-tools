"""Batch 32 (2026-12-07): Local SEO Tools, second tool (NAP Consistency Checker).
Search demand: "nap checker" and "nap consistency checker" are established queries (Vendasta "NAP checker" guide,
abacktools LocalBusiness NAP Consistency Checker, BrightLocal Citation Tracker, Whitespark). Paid tools crawl
directories; nothing free lets an owner paste the listings they already found and see every mismatch at once.
Value: a business with listings on Google, Justdial, Facebook, Practo, Yelp and its own site has no quick way to
compare them field by field; normalising Rd and Road, 2nd and 2, +91 and 0 by hand is slow and error prone.
AI era fit: consistent entity details help search engines and AI assistants connect every listing to one business.
Facts checked 2026-12-07 against Google's Guidelines for representing your business on Google
(support.google.com/business/answer/3038177): the name should reflect the real world name used consistently on the
storefront, website and stationery; taglines, store codes, phone numbers, URLs, location text and service words are
not allowed in the name, and unnecessary information may get the profile suspended; PO boxes are not acceptable;
suite or floor goes in address line 2; use a local phone number instead of a central call centre number where
possible, and the number must be under the business's direct control; the website must represent the business,
not redirect to a social page. Local ranking factors are relevance, distance and prominence
(support.google.com/business/answer/7091). Google does not list NAP consistency as a named ranking factor, so the
content does not claim it is one."""
from batch_2026_11_07_developer_tools import F, BASEJS, th

T = 'https://brandella.in/tools/local-seo-tools/'
SCH = 'https://brandella.in/tools/schema-generators/'
B = 'https://brandella.in/'
EXT = 'target="_blank" rel="noopener"'

NC_LIST = '''Google Business Profile | Smile Care Dental Clinic | Shop 4, 2nd Floor, Sai Plaza, FC Road, Shivajinagar, Pune, Maharashtra 411005 | +91 20 2553 1234 | https://smilecaredental.in/
Website footer | Smile Care Dental Clinic | Shop No. 4, 2nd Flr, Sai Plaza, F.C. Road, Shivajinagar, Pune, Maharashtra 411005 | 020 2553 1234 | smilecaredental.in
Facebook | Smile Care Dental Clinic | Shop 4, Sai Plaza, FC Road, Shivajinagar, Pune 411005 | 020 2553 1234 | https://smilecaredental.in/?utm_source=facebook
Justdial | Smile Care Dental Clinic and Implant Centre | Shop 4, 2nd Floor, Sai Plaza, Fergusson College Road, Shivajinagar, Pune 411005 | 98220 12345 |
Practo | Smilecare Dental | Shop 4, 2nd Floor, Sai Plaza, FC Road, Shivajinagar, Pune 411004 | +91 20 2553 1234 | http://smilecaredental.in/book'''


def SB(i, l):
    return f'<div class="stat-box"><b id="{i}">0</b><span>{l}</span></div>'


def add(TOOLS, STOP_JS):
    _n = len(TOOLS)

    TOOLS.append(dict(
        slug='nap-consistency-checker', short='NC', name='NAP Consistency Checker',
        card='Paste your business listings and see every name, address, phone and website mismatch across Google, directories and your site.',
        title='NAP Consistency Checker: Compare Business Listings',
        desc='Free NAP consistency checker. Paste your Google, Justdial, Facebook or Yelp listings and see every name, address, phone and website mismatch, with a fix list.',
        h1='NAP Consistency Checker',
        lead='Paste how your business name, address and phone number appear on Google, directories, social pages and your own website. The checker compares every listing with your correct details, ignores harmless differences like Rd and Road, and gives you a clear list of what to fix and where.',
        tool='''<style>
.ncb{display:inline-block;font-size:11.5px;font-weight:800;padding:2px 7px;border-radius:5px;margin-right:4px;white-space:nowrap}
.ncb.ok{background:#e3f4d6;color:#2f6b0c}.ncb.warn{background:#fff0cf;color:#8a5a00}.ncb.bad{background:#fbd9d4;color:#a3261a}.ncb.na{background:#eee;color:#666}
.nct td{vertical-align:top;font-size:13.5px;min-width:120px}
.nct td small{display:block;color:#555;margin-top:3px;overflow-wrap:anywhere}
.nct td:first-child{font-weight:700;min-width:90px}
</style>
  <section class="tool" aria-label="NAP consistency checker">
    <div class="card" style="min-width:0">
      <h2>Your Correct Details</h2>
      <p style="font-size:13px;margin:0 0 10px;color:#555">Usually exactly what your Google Business Profile shows.</p>
      ''' + F('ncName', 'Business name', 'Smile Care Dental Clinic') + '''
      ''' + F('ncAddr', 'Address', 'Shop 4, 2nd Floor, Sai Plaza, FC Road, Shivajinagar, Pune, Maharashtra 411005') + '''
      <div class="row2">
        ''' + F('ncPhone', 'Phone', '+91 20 2553 1234', extra=' inputmode="tel"') + '''
        ''' + F('ncWeb', 'Website', 'https://smilecaredental.in/', em='optional') + '''
      </div>
    </div>
    <div class="card" style="min-width:0">
      <h2>Listings to Check</h2>
      <p style="font-size:13px;margin:0 0 10px;color:#555">One listing per line: <strong>Site | Name | Address | Phone | Website</strong>. Leave a part empty if the site does not show it. You can also paste rows straight from a spreadsheet.</p>
      ''' + F('ncList', 'Listings', NC_LIST, tag='textarea', extra=' style="min-height:230px;font-size:13.5px"') + '''
      <div class="actions"><button class="btn" id="ncClear" type="button">Clear Listings</button></div>
    </div>
    <div class="card full" style="min-width:0">
      <h2>Results</h2>
      <div class="stats">''' + SB('ncS1', 'Listings checked') + SB('ncS2', 'Consistency score') + SB('ncS3', 'Fields to fix') + '''</div>
      <div class="kw-result" id="ncNote"></div>
      <div id="ncRules"></div>
      <div style="overflow-x:auto;margin-bottom:16px" id="ncOut"></div>
      <h3 style="font-size:16px;margin:0 0 8px">Fix List</h3>
      <div class="code-out mono" id="ncFix" style="display:block;margin-top:0;white-space:pre-wrap;word-break:normal;overflow-wrap:anywhere;max-height:360px;overflow:auto"></div>
      <div class="actions"><button class="btn dark" id="ncCopy" type="button">Copy Fix List</button><button class="btn" id="ncCsv" type="button">Download CSV</button><span class="toast" id="toast">Copied!</span></div>
    </div>
  </section>''',
        js=STOP_JS + BASEJS + r'''
  var ABBR = {rd:'road', st:'street', str:'street', ave:'avenue', av:'avenue', blvd:'boulevard', ln:'lane', dr:'drive', hwy:'highway', opp:'opposite', nr:'near',
    bldg:'building', bld:'building', apt:'apartment', apts:'apartments', flr:'floor', fl:'floor', sec:'sector', ph:'phase', mkt:'market', soc:'society', chs:'society',
    sq:'square', pl:'place', ct:'court', ste:'suite', jn:'junction', jct:'junction', ext:'extension', extn:'extension', nagar:'nagar', mg:'mg', govt:'government',
    hosp:'hospital', stn:'station', cplx:'complex', twr:'tower', ind:'industrial', est:'estate', pkwy:'parkway', cir:'circle', mt:'mount', ft:'fort'};
  var ORD = {first:'1', second:'2', third:'3', fourth:'4', fifth:'5', sixth:'6', seventh:'7', eighth:'8', ninth:'9', tenth:'10', ground:'0', gf:'0'};
  var ADDR_SKIP = {no:1, number:1, nos:1, the:1, india:1, usa:1, uk:1, uae:1};
  var NAME_SKIP = {the:1, pvt:1, private:1, ltd:1, limited:1, llp:1, llc:1, inc:1, co:1, company:1, corp:1, corporation:1, plc:1};

  function words(s){
    return String(s).toLowerCase().replace(/&/g, ' and ').replace(/['’.]/g, '').replace(/[^\p{L}\p{N}]+/gu, ' ').trim().split(' ').filter(Boolean);
  }
  // tokens with their original spelling, for friendly messages
  function toks(s, isAddr){
    var raw = String(s).replace(/&/g, ' and ').replace(/['’.]/g, '').split(/[^\p{L}\p{N}]+/u).filter(Boolean), out = [];
    raw.forEach(function(o){
      var n = o.toLowerCase();
      if (isAddr) {
        n = n.replace(/^(\d+)(st|nd|rd|th)$/, '$1'); if (ORD[n]) n = ORD[n]; if (ABBR[n]) n = ABBR[n];
        if (ADDR_SKIP[n]) return;
      } else { if (NAME_SKIP[n]) return; }
      out.push({n: n, o: o});
    });
    return out;
  }
  // words in a but not b, and in b but not a, treating "smilecare" and "smile care" as the same
  function diff(a, b){
    var bs = {}, as = {}; b.forEach(function(t){ bs[t.n] = 1; }); a.forEach(function(t){ as[t.n] = 1; });
    var miss = a.filter(function(t){ return !bs[t.n]; }), extra = b.filter(function(t){ return !as[t.n]; });
    function glue(list, from, rest){
      // remove tokens in rest that equal 2 or 3 consecutive tokens of list, and the matching tokens from from
      var drop = {}, keep = [];
      rest.forEach(function(x){
        var hit = false;
        for (var i = 0; i < list.length && !hit; i++) for (var k = 2; k <= 3 && !hit; k++) {
          if (i + k > list.length) break;
          if (list.slice(i, i + k).map(function(t){ return t.n; }).join('') === x.n) { hit = true; for (var j = i; j < i + k; j++) drop[list[j].n] = 1; }
        }
        if (!hit) keep.push(x);
      });
      return {keep: keep, from: from.filter(function(t){ return !drop[t.n]; })};
    }
    var g1 = glue(a, miss, extra); extra = g1.keep; miss = g1.from;
    var g2 = glue(b, extra, miss); miss = g2.keep; extra = g2.from;
    return {miss: miss, extra: extra};
  }
  function show(list){ var seen = {}; return list.filter(function(t){ if (seen[t.n]) return false; seen[t.n] = 1; return true; }).map(function(t){ return t.o; }).join(' '); }
  function squash(s){ return String(s).replace(/\s+/g, ' ').trim(); }
  function postal(s){
    var m = String(s).match(/\b\d{6}\b/) || String(s).match(/\b\d{3} \d{3}\b(?!\s*\d)/) || String(s).match(/\b\d{5}(?:-\d{4})?\b/) || String(s).match(/\b[A-Z]{1,2}\d[A-Z\d]? ?\d[A-Z]{2}\b/i);
    return m ? {raw: m[0], key: m[0].replace(/\s/g, '').toUpperCase()} : null;
  }
  function R(st, txt, sub){ return {st: st, txt: txt, sub: sub || ''}; }

  function cmpName(m, v){
    if (!squash(v)) return R('warn', 'Missing', 'This listing shows no name.');
    if (squash(v) === squash(m)) return R('ok', 'Match');
    var a = toks(m), b = toks(v), d = diff(a, b);
    if (!d.miss.length && !d.extra.length) return R('ok', 'Match', 'Only capitals, spacing or punctuation differ.');
    if (!d.miss.length) return R('warn', 'Extra words', 'Remove: ' + show(d.extra));
    if (!d.extra.length) return R('warn', 'Missing words', 'Add: ' + show(d.miss));
    return R('bad', 'Different name', 'Should be: ' + squash(m));
  }
  function cmpAddr(m, v){
    if (!squash(v)) return R('warn', 'Missing', 'This listing shows no address.');
    if (squash(v) === squash(m)) return R('ok', 'Match');
    var pm = postal(m), pv = postal(v);
    if (pm && pv && pm.key !== pv.key) return R('bad', 'Wrong postal code', pv.raw + ' should be ' + pm.raw);
    var mm = pm ? m.replace(pm.raw, ' ') : m, vv = pv ? v.replace(pv.raw, ' ') : v;
    var a = toks(mm, true), b = toks(vv, true), d = diff(a, b);
    var parts = [];
    if (pm && !pv) parts.push('Add postal code ' + pm.raw);
    if (d.miss.length) parts.push('Missing: ' + show(d.miss));
    if (d.extra.length) parts.push('Not in yours: ' + show(d.extra));
    if (!parts.length) return R('ok', 'Match', 'Same address, written a little differently.');
    var as = {}; a.forEach(function(t){ as[t.n] = 1; });
    var shared = b.filter(function(t){ return as[t.n]; }).length, sim = a.length ? shared / Math.max(a.length, b.length) : 0;
    if (sim < 0.5) return R('bad', 'Different address', 'Should be: ' + squash(m));
    return R('warn', 'Partly different', parts.join('. ') + '.');
  }
  function pkey(s){
    var d = String(s).replace(/\D/g, ''); if (!d) return '';
    if (d.indexOf('00') === 0) d = d.slice(2);
    return d.length > 10 ? d.slice(-10) : d.replace(/^0+/, '');
  }
  function cmpPhone(m, v){
    if (!squash(v)) return R('warn', 'Missing', 'This listing shows no phone number.');
    var km = pkey(m), parts = String(v).split(/[\/,;]|\bor\b/i).map(squash).filter(Boolean);
    var hits = parts.filter(function(p){ return pkey(p) && pkey(p) === km; });
    if (!hits.length) return R('bad', 'Different number', squash(v) + ' should be ' + squash(m));
    if (parts.length > 1) return R('warn', 'Extra number', 'Shows ' + (parts.length - 1) + ' other number' + (parts.length > 2 ? 's' : '') + ' as well.');
    if (squash(v) === squash(m)) return R('ok', 'Match');
    return R('ok', 'Match', 'Same number, written differently.');
  }
  function url(s){
    s = squash(s).toLowerCase(); if (!s) return null;
    var proto = (s.match(/^([a-z]+):\/\//) || [, ''])[1];
    s = s.replace(/^[a-z]+:\/\//, '');
    var q = /[?#]/.test(s); s = s.replace(/[?#].*$/, '');
    var i = s.indexOf('/'), host = (i < 0 ? s : s.slice(0, i)).replace(/^www\./, ''), path = (i < 0 ? '' : s.slice(i)).replace(/\/+$/, '');
    return {proto: proto, host: host, path: path, q: q};
  }
  function cmpWeb(m, v){
    if (!squash(v)) return R('na', 'Not listed', 'Add your website if the site allows it.');
    var a = url(m), b = url(v);
    if (a.host !== b.host) return R('bad', 'Different website', squash(v) + ' should be ' + squash(m));
    var http = b.proto === 'http' && a.proto !== 'http';
    if (a.path !== b.path) return R('warn', 'Different page', 'Links to ' + (b.path || '/') + ' instead of ' + (a.path || 'your home page') + (http ? ', and uses http instead of https' : '') + '.');
    if (http) return R('warn', 'Uses http', 'Change it to https.');
    if (b.q) return R('ok', 'Match', 'Has tracking tags, which is fine.');
    return R('ok', 'Match');
  }

  function rules(n, a, p){
    var out = [];
    if (/[®™©]/.test(n)) out.push('Your name has a ® or ™ sign. Google does not allow these in the business name.');
    if (/\b(best|top|cheap|cheapest|affordable|no ?1|number one|near me)\b/i.test(n)) out.push('Your name contains a marketing or keyword word. Google says the name must match your real world name, and extra words can get a profile suspended.');
    if ((n.replace(/\D/g, '').length >= 7) || /(https?:|www\.|\.(com|in|net|org|co)\b)/i.test(n)) out.push('Your name contains a phone number or web address. Google does not allow these in the name.');
    if ((n.match(/\b[A-Z]{5,}\b/g) || []).length) out.push('Your name has a word in ALL CAPS. Google asks you not to use capitals for emphasis.');
    if (/\b(p\.?\s?o\.?\s?box|post box)\b/i.test(a)) out.push('Your address is a PO box. Google does not accept PO boxes as a business address.');
    if (/^\s*(\+?91[\s]*)?1800|^\s*1800/.test(p.replace(/[\s\-()]/g, ''))) out.push('Your phone looks like a toll free number. Google asks for a local number instead of a central call centre number where possible.');
    return out;
  }

  var rows = [], fixText = '';
  function badge(r){ return '<span class="ncb ' + r.st + '">' + esc(r.txt) + '</span>' + (r.sub ? '<small>' + esc(r.sub) + '</small>' : ''); }
  function stat(i, v){ $(i).textContent = v; }

  function run(){
    var mn = $('ncName').value, ma = $('ncAddr').value, mp = $('ncPhone').value, mw = $('ncWeb').value.trim();
    rows = []; fixText = '';
    if (!squash(mn) || !squash(ma) || !squash(mp)) {
      ['ncS1', 'ncS2', 'ncS3'].forEach(function(i){ stat(i, '…'); }); $('ncOut').innerHTML = ''; $('ncRules').innerHTML = ''; $('ncFix').textContent = '';
      return say('ncNote', 'bad', 'Enter your correct business name, address and phone first. These are what every listing is compared with.');
    }
    var lines = $('ncList').value.split(/\r?\n/), useWeb = !!mw;
    lines.forEach(function(l){
      if (!l.trim()) return;
      var f = (l.indexOf('\t') >= 0 ? l.split('\t') : l.split('|')).map(function(x){ return x.trim(); });
      if (f.length < 2) return;
      if (/^name$/i.test(f[1] || '') && /^address$/i.test(f[2] || '')) return;
      rows.push({site: f[0] || 'Listing ' + (rows.length + 1), name: f[1] || '', addr: f[2] || '', phone: f[3] || '', web: f[4] || ''});
    });
    var rl = rules(mn, ma, mp);
    $('ncRules').innerHTML = rl.length ? '<div class="kw-result warn"><strong>About your correct details:</strong><ul style="margin:6px 0 0 18px;padding:0">' + rl.map(function(x){ return '<li>' + esc(x) + '</li>'; }).join('') + '</ul></div>' : '';
    if (!rows.length) {
      stat('ncS1', '0'); stat('ncS2', '…'); stat('ncS3', '…'); $('ncOut').innerHTML = ''; $('ncFix').textContent = '';
      return say('ncNote', '', 'Paste your listings, one per line, as <strong>Site | Name | Address | Phone | Website</strong>.');
    }
    var pts = 0, max = 0, fixes = 0, body = '', fx = [];
    rows.forEach(function(r){
      r.c = [cmpName(mn, r.name), cmpAddr(ma, r.addr), cmpPhone(mp, r.phone)];
      if (useWeb) r.c.push(cmpWeb(mw, r.web));
      var lab = ['Name', 'Address', 'Phone', 'Website'], todo = [];
      r.c.forEach(function(x, i){
        if (x.st === 'na') return;
        max++; pts += x.st === 'ok' ? 1 : x.st === 'warn' ? 0.5 : 0;
        if (x.st !== 'ok') { fixes++; todo.push('  ' + lab[i] + ': ' + x.txt + (x.sub ? '. ' + x.sub.replace(/\.$/, '') : '')); }
      });
      if (todo.length) fx.push(r.site + '\n' + todo.join('\n'));
      body += '<tr><td>' + esc(r.site) + '</td>' + r.c.map(function(x){ return '<td>' + badge(x) + '</td>'; }).join('') + '</tr>';
    });
    var score = max ? Math.round(pts / max * 100) : 0;
    stat('ncS1', fmtN(rows.length)); stat('ncS2', score + '%'); stat('ncS3', fmtN(fixes));
    var hd = '<thead><tr style="background:#2b2b2b !important;">' + ['Site', 'Name', 'Address', 'Phone'].concat(useWeb ? ['Website'] : []).map(function(h){ return '<th style="background:#2b2b2b !important; color:#ffffff !important;">' + h + '</th>'; }).join('') + '</tr></thead>';
    $('ncOut').innerHTML = '<table class="rtable nct">' + hd + '<tbody>' + body + '</tbody></table>';
    var bad = rows.filter(function(r){ return r.c.some(function(x){ return x.st === 'bad'; }); }).length;
    if (!fixes) say('ncNote', 'ok', 'Every listing matches your correct details. Check them again whenever you move, change your number or rename your business.');
    else say('ncNote', bad ? 'bad' : 'warn', '<strong>' + fmtN(fixes) + ' field' + (fixes === 1 ? '' : 's') + ' to fix</strong> across ' + fmtN(rows.length) + ' listing' + (rows.length === 1 ? '' : 's') + '. ' + (bad ? 'Start with the red ones: a wrong phone number, postal code or website sends customers to the wrong place.' : 'Nothing is badly wrong, but tidy the amber ones so every listing reads the same.'));
    fixText = fx.length ? 'NAP fix list\nCorrect details:\n  ' + squash(mn) + '\n  ' + squash(ma) + '\n  ' + squash(mp) + (useWeb ? '\n  ' + mw : '') + '\n\n' + fx.join('\n\n') : 'All listings match:\n' + squash(mn) + '\n' + squash(ma) + '\n' + squash(mp);
    $('ncFix').textContent = fixText;
  }

  function csvCell(s){ s = String(s == null ? '' : s); return /[",\n]/.test(s) ? '"' + s.replace(/"/g, '""') + '"' : s; }
  $('ncCsv').onclick = function(){
    if (!rows.length) return;
    var lab = ['Name', 'Address', 'Phone', 'Website'], head = ['Site'], useWeb = rows[0].c.length > 3;
    lab.slice(0, useWeb ? 4 : 3).forEach(function(l){ head.push(l + ' listed', l + ' status', l + ' note'); });
    var out = [head.map(csvCell).join(',')];
    rows.forEach(function(r){
      var v = [r.name, r.addr, r.phone, r.web], line = [r.site];
      r.c.forEach(function(x, i){ line.push(v[i], x.txt, x.sub); });
      out.push(line.map(csvCell).join(','));
    });
    download('nap-consistency-check.csv', out.join('\n'), 'text/csv');
  };
  $('ncCopy').onclick = function(){ if (fixText) copyText(fixText, 'toast'); };
  $('ncClear').onclick = function(){ $('ncList').value = ''; run(); $('ncList').focus(); };
  ['ncName', 'ncAddr', 'ncPhone', 'ncWeb', 'ncList'].forEach(function(i){ $(i).addEventListener('input', run); });
  window.__nc = {cmpName: cmpName, cmpAddr: cmpAddr, cmpPhone: cmpPhone, cmpWeb: cmpWeb};
  run();
''',
        content=f'''
    <h2>What Is NAP Consistency?</h2>
    <p>NAP stands for your business <strong>name, address and phone number</strong>. These details appear in many places: your Google Business Profile, your own website, Facebook, Instagram, Justdial, Practo, Yelp, IndiaMART and dozens of other directories.</p>
    <p>NAP consistency means every one of those places shows the same details. When one directory still has your old number, or a different postal code, customers call the wrong line or walk to the wrong street. Search engines and AI assistants also find it harder to be sure that all those listings describe the same business.</p>
    <p>This checker compares each listing with your correct details, field by field. It understands that Rd and Road, 2nd and Second, or +91 20 and 020 mean the same thing, so you only see the differences that matter.</p>

    <h2>How to Use the NAP Checker</h2>
    <ol>
      <li><strong>Enter your correct details.</strong> Copy your name, address, phone and website exactly as your Google Business Profile shows them.</li>
      <li><strong>Collect your listings.</strong> Search Google for your business name and phone number, and open each directory, social page and your own contact page.</li>
      <li><strong>Paste one listing per line</strong> as <code>Site | Name | Address | Phone | Website</code>. Rows copied from a spreadsheet with one column per field work too.</li>
      <li><strong>Read the results table.</strong> Green means it matches, amber means tidy it up, and red means it is wrong and should be fixed first.</li>
      <li><strong>Copy the fix list or download the CSV,</strong> then log in to each site and update the details.</li>
    </ol>

    <h2>What the Checker Looks For</h2>
    <div style="overflow-x:auto"><table class="lim">
      {th('Field', 'Treated as the same', 'Flagged')}
      <tbody>
        <tr><td>Name</td><td>Capitals, punctuation, &amp; and and, Pvt Ltd or LLC, SmileCare and Smile Care</td><td>Extra keywords, missing words or a different name</td></tr>
        <tr><td>Address</td><td>Rd and Road, St and Street, 2nd and Second, Shop No. 4 and Shop 4, commas and full stops</td><td>A different postal code, missing floor or building, a different street name</td></tr>
        <tr><td>Phone</td><td>Spaces, brackets, +91 and a leading 0, or the country code left out</td><td>A different number, or extra numbers next to yours</td></tr>
        <tr><td>Website</td><td>http or https, www, a trailing slash, tracking tags</td><td>A different domain, a link to an inner page, or an http link</td></tr>
      </tbody>
    </table></div>
    <p>The checker also reads your own details against <a href="https://support.google.com/business/answer/3038177?hl=en" {EXT}>Google's guidelines for representing your business</a>. It warns you about keywords or ™ signs in your name, a PO box address, or a toll free number.</p>

    <h2>Tips for Clean, Consistent Listings</h2>
    <ul>
      <li><strong>Pick one master version and stick to it.</strong> Use your real world name, as it appears on your signboard and bills. Google says extra words in the name can get your profile suspended.</li>
      <li><strong>Fix the red ones first.</strong> A wrong number or postal code costs you real calls and visits. Small style differences matter much less.</li>
      <li><strong>Use a local number you control.</strong> Google asks for a local number instead of a central call centre line where possible.</li>
      <li><strong>Put the suite or floor in address line 2</strong> on Google, and keep the same order everywhere else.</li>
      <li><strong>Moved or changed your number?</strong> Update Google first, then your website, then every directory. Run this check again a month later.</li>
      <li><strong>Your data stays private.</strong> Everything runs in your browser. Nothing you paste is uploaded or saved.</li>
    </ul>

    <h2>Keep Building Your Local Presence</h2>
    <p>Consistent details are the base of good local SEO. Learn why they matter in <a href="{B}nap-consistency-hidden-local-seo-ranking-factor/">NAP consistency: the hidden local SEO ranking factor</a>, find more places to list your business with <a href="{B}local-citations-explained-seo/">local citations explained</a>, and see the full picture in <a href="{B}how-to-rank-higher-on-google-maps-2026/">how to rank higher on Google Maps</a>. Once your details match, plan your next rating goal with the <a href="{T}google-review-calculator/">Google Review Calculator</a>.</p>
''',
        faqs=[
            ("What does NAP stand for in local SEO?", "NAP stands for name, address and phone number. Many people also check the website, which is sometimes called NAPW. These are the details customers and search engines use to find and contact your business."),
            ("Is NAP consistency a Google ranking factor?", "Google does not name it as one. Google says local results are based on relevance, distance and prominence. Matching details across the web help Google and AI assistants trust that every listing is the same business, and they stop customers reaching a wrong number or address."),
            ("Do small differences like Rd and Road matter?", "Very little. Search engines understand common short forms, so this checker treats them as a match. Focus on real differences, such as an old phone number, a wrong postal code or extra keywords in your name."),
            ("Does this tool search the web for my listings?", "No. It never fetches other sites. You paste the listings you find, and the checker compares them in your browser, so your business details are never sent anywhere."),
        ],
        related=[("NAP Consistency: The Hidden Local SEO Ranking Factor", "nap-consistency-hidden-local-seo-ranking-factor"), ("Local Citations Explained", "local-citations-explained-seo"),
                 ("How to Rank Higher on Google Maps in 2026", "how-to-rank-higher-on-google-maps-2026"), ("Google Business Profile Complete Guide for Beginners", "google-my-business-profile-complete-guide-beginners")],
    ))

    for t in TOOLS[_n:]:
        t['cat'] = 'local-seo-tools'; t['updated'] = '2026-12-07'
