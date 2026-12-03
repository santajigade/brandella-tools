"""Batch 30 (2026-12-03): Business Calculators, seventh and last tool (ROI Calculator).
Search demand: "roi calculator" is a very high volume query; calculator.net, Omni, Inch Calculator, Search Engine
Land, SE Ranking, ClickUp and Mailmodo all publish one, and "marketing roi calculator" has its own SERP.
Not a duplicate: the ROAS calculator only looks at ad spend. This tool annualizes ROI over any period, measures
campaign ROI on gross profit with every cost (agency, tools, content), and ranks several projects of different
lengths by annualized ROI.
Facts checked 2026-12-03: ROI = (return - cost) / cost (Britannica, Investopedia). Annualized ROI =
(1 + ROI)^(1 / years) - 1 (Corporate Finance Institute, annualized rate of return). Marketing ROI (ROMI) uses the
gross profit the marketing produced, minus the marketing cost, divided by the marketing cost (Wikipedia,
Return on marketing investment; Shopify)."""
from batch_2026_11_07_developer_tools import F, BASEJS, th

T = 'https://brandella.in/tools/business-calculators/'
PPC = 'https://brandella.in/tools/ppc-calculators/'
B = 'https://brandella.in/'
EXT = 'target="_blank" rel="noopener"'

SAMPLE = '''SEO content project | 1,50,000 | 2,70,000 | 12
Google Ads campaign | 80,000 | 1,04,000 | 3
New CRM software | 3,00,000 | 4,80,000 | 24
Fixed deposit | 1,00,000 | 1,07,000 | 12'''


def SB(i):
    return f'<div class="stat-box"><b id="{i}">0</b><span id="{i}L"></span></div>'


def add(TOOLS, STOP_JS):
    _n = len(TOOLS)

    TOOLS.append(dict(
        slug='roi-calculator', short='RI', name='ROI Calculator',
        card='Work out return on investment and annualized ROI, measure campaign ROI on real profit, and compare several projects side by side.',
        title='ROI Calculator: Return on Investment and Annualized ROI',
        desc='Free ROI calculator. Get return on investment, net gain and annualized ROI, check marketing ROI on real profit, and compare projects of different lengths.',
        h1='ROI Calculator',
        lead='Find the return on investment of anything you spend money on: a marketing campaign, new software, a hire, equipment or an investment. See the annualized ROI so short and long projects compare fairly, and check campaign ROI on real profit, not just revenue.',
        tool='''<div class="tabs" id="riTabs" role="tablist"><button type="button" data-t="a" class="on">Single Investment</button><button type="button" data-t="b">Marketing Campaign</button><button type="button" data-t="c">Compare Projects</button></div>
  <section class="tool" aria-label="ROI calculator">
    <div class="card" style="min-width:0">
      <h2>Your Numbers</h2>
      <div id="riA">
        ''' + F('riCost', 'Amount invested', '2,00,000', em='everything you spent', extra=' inputmode="decimal"') + '''
        ''' + F('riRet', 'Amount returned', '2,90,000', em='total you got back, or what it is worth now', extra=' inputmode="decimal"') + '''
        <div class="row2">
          ''' + F('riYrs', 'Years', '2', em='optional', extra=' inputmode="decimal"') + '''
          ''' + F('riMon', 'Extra months', '6', em='optional', extra=' inputmode="decimal"') + '''
        </div>
      </div>
      <div id="riB" style="display:none">
        ''' + F('riRev', 'Revenue from the campaign', '6,00,000', extra=' inputmode="decimal"') + '''
        ''' + F('riMar', 'Gross margin %', '40', em='what you keep after product or service cost', extra=' inputmode="decimal"') + '''
        <div class="row2">
          ''' + F('riAd', 'Ad spend', '1,20,000', extra=' inputmode="decimal"') + '''
          ''' + F('riOth', 'Other costs', '30,000', em='agency, tools, content', extra=' inputmode="decimal"') + '''
        </div>
        ''' + F('riTgt', 'Target ROI %', '100', em='optional', extra=' inputmode="decimal"') + '''
      </div>
      <div id="riC" style="display:none">
        ''' + F('riList', 'One project per line', SAMPLE, em='name | invested | returned | months', tag='textarea', extra=' rows="7"') + '''
        <p style="font-size:13px;margin:0;color:#555">Separate the parts with <code>|</code>, a tab or <code>;</code>. Commas work too when your numbers have no commas in them.</p>
      </div>
    </div>
    <div class="card" style="min-width:0">
      <h2>Result</h2>
      <div class="stats">''' + SB('riS1') + SB('riS2') + SB('riS3') + '''</div>
      <div class="kw-result" id="riNote"></div>
      <div style="overflow-x:auto" id="riOut"></div>
      <div class="actions"><button class="btn dark" id="riCopy">Copy Summary</button><button class="btn" id="riCsv">Download CSV</button><span class="toast" id="toast">Copied!</span></div>
    </div>
  </section>''',
        js=STOP_JS + BASEJS + r'''
  function num(s){ s = String(s == null ? '' : s).replace(/[₹$€£,\s%]/g, '').replace(/^rs\.?/i, ''); if (!/^-?(\d+\.?\d*|\.\d+)$/.test(s)) return NaN; return parseFloat(s); }
  function fmt(x){ var a = Math.abs(x), d = a >= 100 ? 0 : 2; return (x < 0 ? '-' : '') + Number(a.toFixed(d)).toLocaleString('en-IN', {maximumFractionDigits: d}); }
  function pct(x){ if (!isFinite(x)) return 'n/a'; return (x < 0 ? '-' : '') + Math.abs(x * 100).toFixed(2) + '%'; }
  function roi(c, r){ return (r - c) / c; }
  function ann(c, r, n){ return Math.pow(r / c, 1 / n) - 1; }
  function yrTxt(n){ var y = Math.floor(n + 1e-9), m = Math.round((n - y) * 12); if (m === 12) { y++; m = 0; } return (y ? y + ' year' + (y === 1 ? '' : 's') : '') + (y && m ? ' ' : '') + (m ? m + ' month' + (m === 1 ? '' : 's') : ''); }
  function row(l, v, hit){ return '<tr' + (hit ? ' class="hit"' : '') + '><td>' + l + '</td><td class="num">' + v + '</td></tr>'; }
  function th2(){ var a = Array.prototype.slice.call(arguments); return '<thead><tr style="background:#2b2b2b !important;">' + a.map(function(c, i){ return '<th style="background:#2b2b2b !important; color:#ffffff !important;' + (i ? 'text-align:right' : '') + '">' + c + '</th>'; }).join('') + '</tr></thead>'; }
  window.__ri = {roi: roi, ann: ann, num: num};

  var mode = 'a', summary = '', csv = '';
  function stat(i, v, l){ $(i).textContent = v; $(i + 'L').textContent = l; }
  function labels(){
    if (mode === 'a') return ['ROI', 'Net gain', 'Annualized ROI'];
    if (mode === 'b') return ['Marketing ROI', 'Net profit', 'ROAS'];
    return ['Projects', 'Best annualized', 'Total net gain'];
  }
  function clear(){ var l = labels(); ['riS1', 'riS2', 'riS3'].forEach(function(i, k){ stat(i, '…', l[k]); }); $('riOut').innerHTML = ''; summary = ''; csv = ''; }
  function bad(m){ clear(); say('riNote', 'bad', m); }

  $('riTabs').addEventListener('click', function(e){
    var b = e.target.closest('button'); if (!b) return;
    mode = b.getAttribute('data-t');
    $('riTabs').querySelectorAll('button').forEach(function(x){ x.classList.toggle('on', x === b); });
    $('riA').style.display = mode === 'a' ? '' : 'none'; $('riB').style.display = mode === 'b' ? '' : 'none'; $('riC').style.display = mode === 'c' ? '' : 'none';
    run();
  });

  function period(){
    var yr = $('riYrs').value.trim(), mr = $('riMon').value.trim();
    var y = yr === '' ? 0 : num(yr), m = mr === '' ? 0 : num(mr);
    if (isNaN(y) || y < 0 || isNaN(m) || m < 0 || m >= 120) return NaN;
    return y + m / 12;
  }

  function runA(){
    var c = num($('riCost').value), r = num($('riRet').value), n = period();
    if (isNaN(c) || c <= 0) return bad('Enter the amount invested. It must be more than zero, for example 2,00,000.');
    if (isNaN(r) || r < 0) return bad('Enter the amount returned, for example 2,90,000. Use 0 if you got nothing back.');
    if (isNaN(n) || n > 100) return bad('Enter the period in years, plus extra months if needed, for example 2 years and 6 months. Leave both blank to skip the annualized ROI.');
    var g = roi(c, r), a = n > 0 ? ann(c, r, n) : NaN;
    stat('riS1', pct(g), 'ROI'); stat('riS2', fmt(r - c), 'Net gain'); stat('riS3', n > 0 ? pct(a) : 'Add period', 'Annualized ROI');
    var note = 'You put in <strong>' + fmt(c) + '</strong> and got back <strong>' + fmt(r) + '</strong>, a ' + (r >= c ? 'gain' : 'loss') + ' of <strong>' + fmt(Math.abs(r - c)) + '</strong> and an ROI of <strong>' + pct(g) + '</strong>.', cls = r >= c ? 'ok' : 'warn';
    if (n > 0) {
      note += ' Over ' + yrTxt(n) + ' that works out to <strong>' + pct(a) + ' a year</strong>.';
      if (n < 1) note += ' The period is under a year, so the annualized figure assumes you could repeat the same result all year. Treat it as a rough guide.';
    } else note += ' Add the period to see the annualized ROI.';
    say('riNote', cls, note);
    var t = row('Amount invested', fmt(c)) + row('Amount returned', fmt(r)) + row('Net gain', fmt(r - c)) + row('ROI', pct(g), true) + row('Return multiple', (r / c).toFixed(2) + 'x');
    if (n > 0) t += row('Period', yrTxt(n)) + row('Annualized ROI', pct(a), true) + row('Simple ROI per year', pct(g / n));
    $('riOut').innerHTML = '<table class="rtable" style="margin-bottom:16px"><tbody>' + t + '</tbody></table>';
    summary = 'ROI calculation\nAmount invested: ' + fmt(c) + '\nAmount returned: ' + fmt(r) + '\nNet gain: ' + fmt(r - c) + '\nROI: ' + pct(g) + (n > 0 ? '\nPeriod: ' + yrTxt(n) + '\nAnnualized ROI: ' + pct(a) : '');
    csv = 'Item,Value\nAmount invested,' + c + '\nAmount returned,' + r + '\nNet gain,' + (r - c) + '\nROI %,' + (g * 100).toFixed(2) + (n > 0 ? '\nPeriod in years,' + Number(n.toFixed(4)) + '\nAnnualized ROI %,' + (a * 100).toFixed(2) : '');
  }

  function runB(){
    var rev = num($('riRev').value), m = num($('riMar').value), ad = num($('riAd').value), oth = $('riOth').value.trim() === '' ? 0 : num($('riOth').value), tr = $('riTgt').value.trim(), tg = tr === '' ? NaN : num(tr);
    if (isNaN(rev) || rev < 0) return bad('Enter the revenue the campaign brought in, for example 6,00,000.');
    if (isNaN(m) || m <= 0 || m > 100) return bad('Enter your gross margin as a percent between 1 and 100, for example 40. It is the share of each sale you keep after the cost of the product or service.');
    if (isNaN(ad) || ad < 0 || isNaN(oth) || oth < 0) return bad('Enter the ad spend and other costs as amounts of zero or more.');
    var cost = ad + oth; if (cost <= 0) return bad('Enter the ad spend or other costs. ROI needs a cost to measure against.');
    if (tr !== '' && (isNaN(tg) || tg < -100)) return bad('Enter the target ROI as a percent, for example 100, or leave it blank.');
    var mg = m / 100, gp = rev * mg, net = gp - cost, g = net / cost, rr = (rev - cost) / cost, be = cost / mg;
    stat('riS1', pct(g), 'Marketing ROI'); stat('riS2', fmt(net), 'Net profit'); stat('riS3', ad > 0 ? (rev / ad).toFixed(2) + 'x' : 'n/a', 'ROAS');
    var note = net >= 0 ? 'The campaign made <strong>' + fmt(net) + '</strong> of real profit after every cost, a marketing ROI of <strong>' + pct(g) + '</strong>. Every ₹1 spent came back as ₹' + (1 + g).toFixed(2) + ' of gross profit.'
      : 'The campaign <strong>lost ' + fmt(-net) + '</strong> after every cost, a marketing ROI of <strong>' + pct(g) + '</strong>. You need <strong>' + fmt(be) + '</strong> of revenue just to break even.';
    note += ' Counting revenue instead of profit would show ' + pct(rr) + ', which looks ' + (rr > g ? 'far better' : 'different') + ' but ignores what the products cost you.';
    say('riNote', net >= 0 ? 'ok' : 'warn', note);
    var t = row('Revenue', fmt(rev)) + row('Gross profit at ' + m + '% margin', fmt(gp)) + row('Ad spend', fmt(ad)) + row('Other costs', fmt(oth)) + row('Total marketing cost', fmt(cost)) +
      row('Net profit', fmt(net)) + row('Marketing ROI, on profit', pct(g), true) + row('Revenue based ROI, misleading', pct(rr)) + row('Break even revenue', fmt(be));
    if (!isNaN(tg)) t += row('Revenue needed for ' + tg + '% ROI', fmt(cost * (1 + tg / 100) / mg));
    $('riOut').innerHTML = '<table class="rtable" style="margin-bottom:16px"><tbody>' + t + '</tbody></table>';
    summary = 'Marketing ROI\nRevenue: ' + fmt(rev) + '\nGross margin: ' + m + '%\nTotal marketing cost: ' + fmt(cost) + '\nNet profit: ' + fmt(net) + '\nMarketing ROI: ' + pct(g) + '\nBreak even revenue: ' + fmt(be) + (!isNaN(tg) ? '\nRevenue needed for ' + tg + '% ROI: ' + fmt(cost * (1 + tg / 100) / mg) : '');
    csv = 'Item,Value\nRevenue,' + rev + '\nGross margin %,' + m + '\nGross profit,' + gp.toFixed(2) + '\nAd spend,' + ad + '\nOther costs,' + oth + '\nNet profit,' + net.toFixed(2) + '\nMarketing ROI %,' + (g * 100).toFixed(2) + '\nBreak even revenue,' + be.toFixed(2);
  }

  var NUMRE = /[₹$€£]?\s*(?:\d{1,3}(?:,\d{3})+|\d{1,2}(?:,\d{2})+,\d{3}|\d+)(?:\.\d+)?(?!\d)/g;
  function parseList(t){
    var out = [], err = '';
    t.split(/\r?\n/).forEach(function(line, i){
      line = line.trim(); if (!line || err) return;
      var name, v;
      if (/[|\t;]/.test(line)) {
        var p = line.split(/\s*[|\t;]\s*/).filter(function(x){ return x !== ''; });
        if (p.length < 4) { err = 'Line ' + (i + 1) + ' needs a name, the amount invested, the amount returned and the months: ' + esc(line); return; }
        v = p.slice(-3).map(num); name = p.slice(0, -3).join(' ');
      } else {
        var toks = [], m; NUMRE.lastIndex = 0;
        while ((m = NUMRE.exec(line))) toks.push({s: m.index, v: num(m[0])});
        if (toks.length < 3) { err = 'Line ' + (i + 1) + ' needs a name, the amount invested, the amount returned and the months: ' + esc(line); return; }
        var last = toks.slice(-3); v = last.map(function(x){ return x.v; }); name = line.slice(0, last[0].s).replace(/[\s,:=]+$/, '').trim();
      }
      if (v.some(isNaN)) { err = 'Line ' + (i + 1) + ' has something that is not a number: ' + esc(line); return; }
      if (!(v[0] > 0)) { err = 'Line ' + (i + 1) + ': the amount invested must be more than zero.'; return; }
      if (v[1] < 0) { err = 'Line ' + (i + 1) + ': the amount returned cannot be negative.'; return; }
      if (!(v[2] > 0) || v[2] > 1200) { err = 'Line ' + (i + 1) + ': enter the months as a number from 1 to 1200.'; return; }
      out.push({name: name || 'Project ' + (out.length + 1), c: v[0], r: v[1], mo: v[2]});
    });
    return err ? {err: err} : {rows: out};
  }

  function runC(){
    var p = parseList($('riList').value);
    if (p.err) return bad(p.err);
    var rows = p.rows;
    if (!rows.length) return bad('Enter at least one project, for example: SEO project | 1,50,000 | 2,70,000 | 12');
    if (rows.length > 200) return bad('Enter at most 200 projects.');
    var tot = 0;
    rows.forEach(function(x){ x.g = roi(x.c, x.r); x.a = ann(x.c, x.r, x.mo / 12); tot += x.r - x.c; });
    var byA = rows.slice().sort(function(a, b){ return b.a - a.a; });
    var byR = rows.slice().sort(function(a, b){ return b.g - a.g; });
    stat('riS1', String(rows.length), 'Projects'); stat('riS2', pct(byA[0].a), 'Best annualized'); stat('riS3', fmt(tot), 'Total net gain');
    var note = '<strong>' + esc(byA[0].name) + '</strong> gives the best yearly return, at <strong>' + pct(byA[0].a) + '</strong> annualized.';
    if (rows.length > 1 && byR[0].g > byA[0].g) note += ' <strong>' + esc(byR[0].name) + '</strong> has the highest plain ROI (' + pct(byR[0].g) + '), but it took longer, so it earns less per year.';
    if (rows.some(function(x){ return x.mo < 12; })) note += ' Projects shorter than a year are annualized as if repeated all year, so check you could really repeat them.';
    say('riNote', 'ok', note);
    var body = byA.map(function(x, k){ return '<tr' + (k === 0 ? ' class="hit"' : '') + '><td>' + (k + 1) + '. ' + esc(x.name) + '</td><td class="num">' + fmt(x.c) + '</td><td class="num">' + fmt(x.r) + '</td><td class="num">' + pct(x.g) + '</td><td class="num">' + fmt(x.mo) + '</td><td class="num">' + pct(x.a) + '</td></tr>'; }).join('');
    $('riOut').innerHTML = '<table class="rtable" style="margin-bottom:16px">' + th2('Project', 'Invested', 'Returned', 'ROI', 'Months', 'Annualized') + '<tbody>' + body + '</tbody></table>';
    summary = 'ROI comparison, best annualized first\n' + byA.map(function(x, k){ return (k + 1) + '. ' + x.name + ': ROI ' + pct(x.g) + ' over ' + fmt(x.mo) + ' months, annualized ' + pct(x.a); }).join('\n');
    csv = 'Project,Invested,Returned,Net gain,ROI %,Months,Annualized ROI %\n' + byA.map(function(x){ return '"' + x.name.replace(/"/g, '""') + '",' + x.c + ',' + x.r + ',' + (x.r - x.c) + ',' + (x.g * 100).toFixed(2) + ',' + x.mo + ',' + (x.a * 100).toFixed(2); }).join('\n');
  }

  function run(){ if (mode === 'a') runA(); else if (mode === 'b') runB(); else runC(); }
  ['riCost', 'riRet', 'riYrs', 'riMon', 'riRev', 'riMar', 'riAd', 'riOth', 'riTgt', 'riList'].forEach(function(i){ $(i).addEventListener('input', run); });
  $('riCopy').onclick = function(){ if (summary) copyText(summary, 'toast'); };
  $('riCsv').onclick = function(){ if (csv) download('roi.csv', csv, 'text/csv'); };
  run();
''',
        content=f'''
    <h2>What Is ROI?</h2>
    <p>ROI stands for return on investment. It tells you how much you gained, or lost, for every rupee you put in, shown as a percent of what you spent. An ROI of 45% means you got your money back plus 45% more.</p>
    <p>ROI works for almost any spend: a Google Ads campaign, an SEO project, new software, a hire, a machine or a fixed deposit. That makes it the simplest way to compare very different choices with one number.</p>

    <h2>How to Use the ROI Calculator</h2>
    <ol>
      <li><strong>Pick a mode.</strong> Single Investment for one spend, Marketing Campaign to measure ROI on real profit, or Compare Projects to rank several options.</li>
      <li><strong>Enter what you spent and what came back.</strong> Commas and the rupee sign are fine, so 2,90,000 works.</li>
      <li><strong>Add the period</strong> in years and months to see the annualized ROI, the yearly rate that makes short and long projects comparable.</li>
      <li><strong>For a campaign, add your gross margin</strong> and every cost, including the agency, tools and content, not only the ad spend.</li>
      <li><strong>Copy the summary or download the CSV</strong> for your report or sheet.</li>
    </ol>

    <h2>The ROI Formulas</h2>
    <div style="overflow-x:auto"><table class="lim">
      {th('Measure', 'Formula', 'Example')}
      <tbody>
        <tr><td>ROI</td><td>(Returned minus invested) &divide; invested</td><td>(2,90,000 minus 2,00,000) &divide; 2,00,000 = 45%</td></tr>
        <tr><td>Annualized ROI</td><td>(Returned &divide; invested)<sup>1 &divide; years</sup>, minus 1</td><td>1.45 to the power 1 &divide; 2.5, minus 1 = 16.02% a year</td></tr>
        <tr><td>Marketing ROI</td><td>(Gross profit minus marketing cost) &divide; marketing cost</td><td>(2,40,000 minus 1,50,000) &divide; 1,50,000 = 60%</td></tr>
        <tr><td>Break even revenue</td><td>Marketing cost &divide; gross margin</td><td>1,50,000 &divide; 40% = 3,75,000</td></tr>
      </tbody>
    </table></div>
    <p>Annualized ROI is the same compound rate used for the <a href="https://corporatefinanceinstitute.com/resources/valuation/annualized-rate-of-return/" {EXT}>annualized rate of return</a>. Marketing ROI follows the usual <a href="https://en.wikipedia.org/wiki/Return_on_marketing_investment" {EXT}>return on marketing investment</a> approach, which counts the profit a campaign creates rather than its revenue.</p>

    <h2>Why Annualized ROI Matters</h2>
    <p>A 60% return sounds better than a 30% return. But if the 60% took two years and the 30% took three months, the second one makes far more money per year. Plain ROI ignores time. Annualized ROI fixes that, and the Compare Projects mode ranks your options by it.</p>

    <h2>Practical Tips</h2>
    <ul>
      <li><strong>Count every cost.</strong> Agency fees, software, content, staff time and discounts all belong in the investment, or ROI looks better than it is.</li>
      <li><strong>Use profit, not revenue, for campaigns.</strong> A campaign that returns ₹4 of sales for every ₹1 spent can still lose money when margins are thin.</li>
      <li><strong>Be careful with short periods.</strong> A great one month result annualizes to a huge number only if you could repeat it every month.</li>
      <li><strong>Compare like with like.</strong> Use the same attribution and the same time window for every project you compare.</li>
      <li><strong>Your numbers stay private.</strong> Everything runs in your browser and nothing is uploaded or saved.</li>
    </ul>

    <h2>Putting ROI to Work</h2>
    <p>ROI is only as good as the revenue you can credit to each spend. Learn how to do that in our guides to <a href="{B}marketing-attribution-first-last-data-driven/">marketing attribution models</a> and building a <a href="{B}paid-media-reporting-dashboard/">paid media reporting dashboard</a>, then use <a href="{B}value-based-bidding-google-ads-explained/">value based bidding in Google Ads</a> to push spend toward profit. For ad spend alone, the <a href="{PPC}roas-calculator/">ROAS calculator</a> shows your return on ad spend, and the <a href="{T}cagr-calculator/">CAGR calculator</a> measures growth over several years.</p>
''',
        faqs=[
            ("How do you calculate ROI?", "Subtract the amount invested from the amount returned, divide by the amount invested, and multiply by 100. If you spend ₹2,00,000 and get back ₹2,90,000, the gain is ₹90,000 and the ROI is 45%."),
            ("What is annualized ROI?", "It is the yearly compound rate that turns your investment into what you got back over the full period. Divide the amount returned by the amount invested, raise it to the power of 1 divided by the years, and subtract 1. It lets you compare projects that ran for different lengths of time."),
            ("What is the difference between ROI and ROAS?", "ROAS divides revenue by ad spend only. ROI looks at profit after all costs, including product cost, agency fees and tools. A campaign can show a ROAS of 4 and still have a negative ROI when margins are thin."),
            ("What is a good marketing ROI?", "Any ROI above 0% means the campaign made more gross profit than it cost. Many businesses aim for 100% or more, meaning each rupee spent returns two rupees of gross profit, but the right target depends on your margins, repeat purchases and how long a customer stays."),
        ],
        related=[("Marketing Attribution: First, Last and Data Driven", "marketing-attribution-first-last-data-driven"), ("Paid Media Reporting Dashboard", "paid-media-reporting-dashboard"),
                 ("Value Based Bidding in Google Ads Explained", "value-based-bidding-google-ads-explained"), ("How to Generate High Quality Leads in 2026", "how-to-generate-high-quality-leads-2026")],
    ))

    for t in TOOLS[_n:]:
        t['cat'] = 'business-calculators'; t['updated'] = '2026-12-03'
