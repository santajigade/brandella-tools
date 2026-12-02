"""Batch 29 (2026-12-02): Business Calculators, sixth tool (CAGR Calculator).
Search demand: "cagr calculator" is a high volume finance query in India and worldwide; Groww, Bajaj Finserv
Markets, Upstox, Motilal Oswal, Cashfree, Calculator Soup, Omni Calculator and Canva all publish one.
Not a duplicate: no existing tool measures growth over several years.
Value beyond a basic CAGR box: works for revenue, traffic, followers or any metric (not only investments),
handles months, a year by year mode with YoY growth, average vs CAGR, best and worst year, a forward
projection, the matching Excel formula and CSV download.
Facts checked 2026-12-02: CAGR = (ending value / beginning value)^(1 / years) - 1 (Wikipedia, CFI, Wall Street
Prep). Excel RRI(nper, pv, fv) returns the same equivalent growth rate (Microsoft support). CAGR is undefined
when the beginning value is zero or negative."""
from batch_2026_11_07_developer_tools import F, S, BASEJS, th

T = 'https://brandella.in/tools/business-calculators/'
B = 'https://brandella.in/'
EXT = 'target="_blank" rel="noopener"'

SAMPLE = '''2021, 32,00,000
2022, 41,50,000
2023, 46,00,000
2024, 63,80,000
2025, 78,40,000'''


def add(TOOLS, STOP_JS):
    _n = len(TOOLS)

    TOOLS.append(dict(
        slug='cagr-calculator', short='CG', name='CAGR Calculator',
        card='Find the compound annual growth rate of revenue, traffic or any metric, see year by year growth and project the next few years.',
        title='CAGR Calculator: Compound Annual Growth Rate',
        desc='Free CAGR calculator for revenue, sales, traffic or investments. Get the compound annual growth rate, year on year growth, projections and the Excel formula.',
        h1='CAGR Calculator',
        lead='Find the compound annual growth rate of your revenue, sales, website traffic, followers or an investment. Enter a start and end value, or paste a few years of numbers to see growth year by year, the real average and where you will be if the trend holds.',
        tool='''<div class="tabs" id="cgTabs" role="tablist"><button type="button" data-t="a" class="on">Start and End Value</button><button type="button" data-t="b">Year by Year</button></div>
  <section class="tool" aria-label="CAGR calculator">
    <div class="card" style="min-width:0">
      <h2>Your Numbers</h2>
      <div id="cgA">
        ''' + F('cgStart', 'Beginning value', '50,00,000', em='revenue, users, price or any amount', extra=' inputmode="decimal"') + '''
        ''' + F('cgEnd', 'Ending value', '1,20,00,000', extra=' inputmode="decimal"') + '''
        <div class="row2">
          ''' + F('cgYrs', 'Years', '4', extra=' inputmode="decimal"') + '''
          ''' + F('cgMon', 'Extra months', '0', em='optional', extra=' inputmode="decimal"') + '''
        </div>
      </div>
      <div id="cgB" style="display:none">
        ''' + F('cgList', 'One value per period', SAMPLE, em='oldest first, an optional label then the value, one per line', tag='textarea', extra=' rows="7"') + '''
      </div>
      ''' + F('cgProj', 'Project ahead', '3', em='years, optional, 0 to 20', extra=' inputmode="decimal"') + '''
    </div>
    <div class="card" style="min-width:0">
      <h2>Result</h2>
      <div class="stats">''' + S('cgRate', 'CAGR') + S('cgTot', 'Total growth') + S('cgX', 'Times bigger') + '''</div>
      <div class="kw-result" id="cgNote"></div>
      <div style="overflow-x:auto" id="cgOut"></div>
      <p style="font-size:13px;margin:0 0 6px;color:#555">Same result in Excel or Google Sheets:</p>
      <pre class="code-out" id="cgXl" style="margin-top:0;white-space:pre-wrap;overflow-wrap:anywhere"></pre>
      <div class="actions"><button class="btn dark" id="cgCopy">Copy Summary</button><button class="btn" id="cgCsv">Download CSV</button><span class="toast" id="toast">Copied!</span></div>
    </div>
  </section>''',
        js=STOP_JS + BASEJS + r'''
  function num(s){ s = String(s == null ? '' : s).replace(/[₹$€£,\s]/g, '').replace(/^rs\.?/i, ''); if (!/^-?(\d+\.?\d*|\.\d+)$/.test(s)) return NaN; return parseFloat(s); }
  function fmt(x){ var a = Math.abs(x), d = a >= 100 ? 0 : a >= 1 ? 2 : 4; return (x < 0 ? '-' : '') + Number(a.toFixed(d)).toLocaleString('en-IN', {maximumFractionDigits: d}); }
  function pct(x){ return (x >= 0 ? '' : '-') + Math.abs(x * 100).toFixed(2) + '%'; }
  function cagr(a, b, n){ return Math.pow(b / a, 1 / n) - 1; }
  window.__cg = {cagr: cagr, num: num};

  var mode = 'a', rows = [], summary = '', csv = '';
  $('cgTabs').addEventListener('click', function(e){
    var b = e.target.closest('button'); if (!b) return;
    mode = b.getAttribute('data-t');
    $('cgTabs').querySelectorAll('button').forEach(function(x){ x.classList.toggle('on', x === b); });
    $('cgA').style.display = mode === 'a' ? '' : 'none'; $('cgB').style.display = mode === 'b' ? '' : 'none';
    run();
  });
  function clear(){ ['cgRate', 'cgTot', 'cgX'].forEach(function(i){ $(i).textContent = '…'; }); $('cgOut').innerHTML = ''; $('cgXl').textContent = ''; summary = ''; csv = ''; }
  function bad(m){ say('cgNote', 'bad', m); clear(); }
  function th2(){ var a = Array.prototype.slice.call(arguments); return '<thead><tr style="background:#2b2b2b !important;">' + a.map(function(c, i){ return '<th style="background:#2b2b2b !important; color:#ffffff !important;' + (i ? 'text-align:right' : '') + '">' + c + '</th>'; }).join('') + '</tr></thead>'; }
  function yrTxt(n){ var y = Math.floor(n + 1e-9), m = Math.round((n - y) * 12); if (m === 12) { y++; m = 0; } return (y ? y + ' year' + (y === 1 ? '' : 's') : '') + (y && m ? ' ' : '') + (m ? m + ' month' + (m === 1 ? '' : 's') : ''); }

  // Parse "label, value" or "label value" or just "value" lines.
  function parseList(t){
    var out = [], err = '';
    t.split(/\r?\n/).forEach(function(line, i){
      line = line.trim(); if (!line || err) return;
      var parts = line.split(/\t|;|\|/).map(function(x){ return x.trim(); }).filter(Boolean);
      if (parts.length > 1) { var pv = num(parts[parts.length - 1]); if (isNaN(pv)) { err = 'Line ' + (i + 1) + ' has no number at the end: ' + esc(line); return; } out.push({lab: parts.slice(0, -1).join(' '), v: pv}); return; }
      var yr = line.match(/^((?:19|20)\d\d)\s*,\s*(.+)$/);
      if (yr && !isNaN(num(yr[2]))) { out.push({lab: yr[1], v: num(yr[2])}); return; }
      var m = line.match(/^(.*?)[\s,;:=\t]*(-?[₹$€£]?\s*[\d,]*\.?\d+)\s*$/);
      var v = m ? num(m[2]) : NaN;
      if (isNaN(v)) { err = 'Line ' + (i + 1) + ' has no number at the end: ' + esc(line); return; }
      var lab = m[1].replace(/[\s,;:=\t]+$/, '').trim();
      out.push({lab: lab || 'Period ' + (out.length + 1), v: v});
    });
    return err ? {err: err} : {rows: out};
  }

  function projRows(last, g, k, lab){
    var h = '', c = '';
    for (var i = 1; i <= k; i++) { var v = last * Math.pow(1 + g, i); h += '<tr><td>' + lab + ' + ' + i + '</td><td class="num">' + fmt(v) + '</td></tr>'; c += '\n' + lab.replace(/,/g, ' ') + ' + ' + i + ',' + v.toFixed(2) + ',projected'; }
    return {h: h, c: c};
  }

  function run(){
    var pr = $('cgProj').value.trim(), k = pr === '' ? 0 : num(pr);
    if (!(k >= 0 && k <= 20 && Math.floor(k) === k)) return bad('Project ahead must be a whole number of years from 0 to 20.');
    var a, b, n, extra = '', table = '', noteX = '', cls = 'ok', lastLab = 'Year';
    if (mode === 'a') {
      a = num($('cgStart').value); b = num($('cgEnd').value);
      var y = num($('cgYrs').value), mr = $('cgMon').value.trim(), mo = mr === '' ? 0 : num(mr);
      if (isNaN(a)) return bad('Enter the beginning value, for example 50,00,000.');
      if (isNaN(b)) return bad('Enter the ending value, for example 1,20,00,000.');
      if (isNaN(y) || y < 0 || isNaN(mo) || mo < 0 || mo >= 120) return bad('Enter the time period in years, plus extra months if needed, for example 4 years and 6 months.');
      n = y + mo / 12;
      if (!(n > 0) || n > 200) return bad('The period must be more than 0 and at most 200 years.');
      rows = [{lab: 'Start', v: a}, {lab: 'End', v: b}];
    } else {
      var p = parseList($('cgList').value);
      if (p.err) return bad(p.err);
      rows = p.rows;
      if (rows.length < 2) return bad('Enter at least two values, one per line, oldest first.');
      if (rows.length > 201) return bad('Enter at most 200 years of values.');
      a = rows[0].v; b = rows[rows.length - 1].v; n = rows.length - 1; lastLab = rows[rows.length - 1].lab;
    }
    if (a <= 0) return bad('CAGR cannot be worked out when the beginning value is zero or negative, because growth from nothing, or from a loss, has no compound rate. Start from the first period with a positive value, or compare the change in amount instead.');
    if (b < 0) return bad('The ending value is negative, so there is no compound growth rate. Compare the change in amount instead.');

    var g = cagr(a, b, n), tot = b / a - 1;
    $('cgRate').textContent = pct(g); $('cgTot').textContent = pct(tot); var xm = b / a; $('cgX').textContent = (xm > 0 && xm < 0.01 ? Number(xm.toPrecision(2)) : xm.toFixed(2)) + 'x';
    var note = 'Going from <strong>' + fmt(a) + '</strong> to <strong>' + fmt(b) + '</strong> over ' + yrTxt(n) + ' is a compound annual growth rate of <strong>' + pct(g) + '</strong> a year.';
    if (g < 0) { cls = 'warn'; note += ' The value shrank on average each year.'; }
    else if (g > 0) { var dbl = Math.log(2) / Math.log(1 + g); note += ' At this pace it doubles about every <strong>' + (dbl < 100 ? dbl.toFixed(1) : '100+') + ' years</strong>.'; }
    csv = 'Period,Value,Type';

    if (mode === 'b') {
      var body = '', yoy = [], sumY = 0, cnt = 0, best = null, worst = null;
      rows.forEach(function(r, i){
        var gr = '', cell = '';
        if (i > 0) {
          var pv = rows[i - 1].v;
          if (pv > 0) { gr = r.v / pv - 1; sumY += gr; cnt++; yoy.push(gr); if (!best || gr > best.g) best = {g: gr, lab: r.lab}; if (!worst || gr < worst.g) worst = {g: gr, lab: r.lab}; cell = pct(gr); }
          else cell = 'n/a';
        }
        body += '<tr><td>' + esc(r.lab) + '</td><td class="num">' + fmt(r.v) + '</td><td class="num">' + (i ? cell : '') + '</td></tr>';
        csv += '\n' + r.lab.replace(/,/g, ' ') + ',' + r.v + ',actual';
      });
      var pj = projRows(b, g, k, lastLab);
      if (k) body += pj.h.replace(/<\/td><\/tr>/g, '</td><td class="num">' + pct(g) + '</td></tr>').replace(/<tr>/g, '<tr style="color:#777">');
      csv += pj.c;
      table = '<table class="rtable" style="margin-bottom:16px">' + th2('Period', 'Value', 'Growth') + '<tbody>' + body + '</tbody></table>';
      if (cnt) {
        var avg = sumY / cnt;
        extra = '<tr><td>Simple average of yearly growth</td><td class="num">' + pct(avg) + '</td></tr>' +
          '<tr><td>Best period</td><td class="num">' + esc(best.lab) + ', ' + pct(best.g) + '</td></tr>' +
          '<tr><td>Weakest period</td><td class="num">' + esc(worst.lab) + ', ' + pct(worst.g) + '</td></tr>';
        if (Math.abs(avg - g) >= 0.005) noteX = ' The simple average of the yearly rates is ' + pct(avg) + ', which ' + (avg > g ? 'overstates' : 'understates') + ' real growth because ups and downs do not cancel out. Use the CAGR.';
        if (yoy.some(function(x){ return x < 0; })) noteX += ' Growth was not steady: at least one period went down.';
      }
      if (cnt < rows.length - 1) noteX += ' Growth is shown as n/a after a zero or negative value.';
    } else if (k) {
      var pj2 = projRows(b, g, k, 'End');
      table = '<table class="rtable" style="margin-bottom:16px">' + th2('If the trend holds', 'Value') + '<tbody>' + pj2.h + '</tbody></table>';
      csv += '\nStart,' + a + ',actual\nEnd,' + b + ',actual' + pj2.c;
    } else csv += '\nStart,' + a + ',actual\nEnd,' + b + ',actual';

    say('cgNote', cls, note + noteX);
    var sum = '<tr><td>Beginning value</td><td class="num">' + fmt(a) + '</td></tr><tr><td>Ending value</td><td class="num">' + fmt(b) + '</td></tr>' +
      '<tr><td>Period</td><td class="num">' + yrTxt(n) + '</td></tr><tr class="hit"><td>CAGR</td><td class="num">' + pct(g) + '</td></tr>' +
      '<tr><td>Change in amount</td><td class="num">' + fmt(b - a) + '</td></tr>' + extra;
    $('cgOut').innerHTML = '<table class="rtable" style="margin-bottom:16px"><tbody>' + sum + '</tbody></table>' + table;
    var nn = Number(n.toFixed(4));
    $('cgXl').textContent = '=RRI(' + nn + ', ' + a + ', ' + b + ')\n=(' + b + '/' + a + ')^(1/' + nn + ')-1';
    summary = 'CAGR calculation\nBeginning value: ' + fmt(a) + '\nEnding value: ' + fmt(b) + '\nPeriod: ' + yrTxt(n) + '\nCAGR: ' + pct(g) + '\nTotal growth: ' + pct(tot) +
      (k ? '\nProjected in ' + k + ' year' + (k === 1 ? '' : 's') + ': ' + fmt(b * Math.pow(1 + g, k)) : '');
  }

  ['cgStart', 'cgEnd', 'cgYrs', 'cgMon', 'cgList', 'cgProj'].forEach(function(i){ $(i).addEventListener('input', run); });
  $('cgCopy').onclick = function(){ if (summary) copyText(summary, 'toast'); };
  $('cgCsv').onclick = function(){ if (csv) download('cagr.csv', csv, 'text/csv'); };
  run();
''',
        content=f'''
    <h2>What Is CAGR?</h2>
    <p>CAGR stands for compound annual growth rate. It is the steady yearly rate that would take a value from where it started to where it ended, if it had grown by the same percentage every year.</p>
    <p>Real numbers never grow that smoothly. Sales jump one year and stall the next. CAGR smooths those ups and downs into one honest number, so you can compare a business, a channel or an investment over different periods.</p>
    <p>This calculator works for any positive number: revenue, profit, orders, website traffic, followers, email subscribers, a share price or a mutual fund value.</p>

    <h2>How to Use the CAGR Calculator</h2>
    <ol>
      <li><strong>Pick a mode.</strong> Use Start and End Value when you know two numbers. Use Year by Year when you have a value for every year.</li>
      <li><strong>Enter your numbers.</strong> Commas and the rupee sign are fine, so 1,20,00,000 works. In Year by Year mode, put one period per line, oldest first, with an optional label such as the year.</li>
      <li><strong>Enter the time period</strong> in years, plus extra months if the period is not a whole number of years.</li>
      <li><strong>Set how many years to project</strong> to see where the value lands if the same growth continues.</li>
      <li><strong>Copy the summary or download the CSV</strong>, or copy the Excel formula to reuse it in your own sheet.</li>
    </ol>

    <h2>The CAGR Formula</h2>
    <p><strong>CAGR = (Ending value &divide; Beginning value)<sup>1 &divide; years</sup>, minus 1</strong></p>
    <p>For revenue that grew from ₹50,00,000 to ₹1,20,00,000 in 4 years: 1,20,00,000 &divide; 50,00,000 = 2.4, the fourth root of 2.4 is 1.2447, so the CAGR is <strong>24.47%</strong>. In Excel or Google Sheets the <a href="https://support.microsoft.com/en-us/office/rri-function-6f5822d8-7ef1-4233-944c-79e8172930f4" {EXT}>RRI function</a> gives the same answer: <code>=RRI(4, 5000000, 12000000)</code>.</p>
    <div style="overflow-x:auto"><table class="lim">
      {th('Growth', 'Over 3 years', 'Over 5 years')}
      <tbody>
        <tr><td>Value doubles (2x)</td><td>25.99%</td><td>14.87%</td></tr>
        <tr><td>Value triples (3x)</td><td>44.22%</td><td>24.57%</td></tr>
        <tr><td>Value grows 50%</td><td>14.47%</td><td>8.45%</td></tr>
        <tr><td>Value falls 20%</td><td>minus 7.17%</td><td>minus 4.36%</td></tr>
      </tbody>
    </table></div>

    <h2>CAGR vs Average Growth</h2>
    <p>The simple average of yearly growth rates can mislead. If sales rise 50% one year and fall 50% the next, the average is 0%, yet you end with 25% less than you started. CAGR gets this right, showing a fall of about 13.4% a year. Year by Year mode shows both numbers side by side, plus your best and weakest year.</p>

    <h2>Practical Tips</h2>
    <ul>
      <li><strong>Use the same kind of period at both ends.</strong> Compare full financial years with full financial years, or the same month with the same month, so seasonality does not distort the rate.</li>
      <li><strong>Count gaps, not values.</strong> Five yearly values span 4 years of growth. Year by Year mode counts this for you.</li>
      <li><strong>CAGR needs a positive start.</strong> If the first year was zero or a loss, start from the first positive year instead.</li>
      <li><strong>Projections are a guide, not a promise.</strong> Very high early growth usually slows as a business gets bigger.</li>
      <li><strong>Your figures stay private.</strong> Everything runs in your browser and nothing is uploaded or saved.</li>
    </ul>

    <h2>Turning Growth Into a Plan</h2>
    <p>CAGR is a great number for a pitch, a monthly report or a yearly review. Use it to track the channels that matter, with our guides on <a href="{B}how-to-increase-website-traffic/">how to increase website traffic</a>, <a href="{B}social-media-kpis-every-marketer-should-track/">social media KPIs every marketer should track</a> and building a <a href="{B}paid-media-reporting-dashboard/">paid media reporting dashboard</a>. Then use the <a href="{T}customer-lifetime-value-calculator/">customer lifetime value calculator</a> to see how much each new customer is worth to that growth.</p>
''',
        faqs=[
            ("How do you calculate CAGR?", "Divide the ending value by the beginning value, raise the result to the power of 1 divided by the number of years, then subtract 1. For ₹50,00,000 growing to ₹1,20,00,000 in 4 years, that is 2.4 to the power 0.25, minus 1, which is 24.47% a year."),
            ("What is a good CAGR?", "It depends on what you measure and how big it already is. A young business or a new channel can grow 30% a year or more, while a mature company growing revenue at 10% to 15% a year is often doing well. Compare your CAGR with your own past years and with similar businesses, and always against inflation."),
            ("What is the difference between CAGR and average annual growth?", "Average annual growth adds up each year's growth rate and divides by the number of years. CAGR is the single compound rate that links the first and last value. When growth goes up and down, the simple average is higher than reality, so CAGR is the number to report."),
            ("Can CAGR be calculated with a negative or zero starting value?", "No. CAGR needs a positive beginning value, because growth from zero or from a loss has no compound rate. Start from the first year with a positive value, or report the change in amount instead."),
        ],
        related=[("How to Increase Website Traffic", "how-to-increase-website-traffic"), ("Social Media KPIs Every Marketer Should Track", "social-media-kpis-every-marketer-should-track"),
                 ("Paid Media Reporting Dashboard", "paid-media-reporting-dashboard"), ("Digital Marketing Tips for 2026", "digital-marketing-tips-2026")],
    ))

    for t in TOOLS[_n:]:
        t['cat'] = 'business-calculators'; t['updated'] = '2026-12-02'
