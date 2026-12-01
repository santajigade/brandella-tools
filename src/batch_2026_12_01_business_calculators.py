"""Batch 28 (2026-12-01): Business Calculators, fifth tool (EMI Calculator).
Search demand: "emi calculator" and "business loan emi calculator" are among the most searched finance
queries in India; Bajaj Finserv, Tata Capital, IDFC First, ClearTax, Razorpay, PayU, Petpooja and VasyERP all
publish one, many of them as free business tools. Not a duplicate: no existing tool handles loans.
Value beyond a bank calculator: flat rate to reducing rate conversion, true annual cost including the
processing fee, prepayment savings, a yearly or monthly schedule and CSV download, all in one place.
Facts checked 2026-12-01: EMI = P x r x (1+r)^n / ((1+r)^n - 1), r = annual rate / 12 (standard reducing
balance formula used by Indian banks and NBFCs). RBI Key Facts Statement (KFS) circular of 15 April 2024:
lenders must give a KFS with the Annual Percentage Rate, including fees, for retail and MSME term loans from
1 October 2024. RBI (Pre-payment Charges on Loans) Directions, 2025: for floating rate loans sanctioned or
renewed on or after 1 January 2026, no prepayment charges on loans to individuals for non business purposes,
and none on business loans to individuals and MSEs from commercial banks (some smaller lenders only up to
Rs 50 lakh)."""
from batch_2026_11_07_developer_tools import F, S, BASEJS, th

T = 'https://brandella.in/tools/business-calculators/'
PP = 'https://brandella.in/tools/ppc-calculators/'
B = 'https://brandella.in/'
EXT = 'target="_blank" rel="noopener"'


def add(TOOLS, STOP_JS):
    _n = len(TOOLS)

    TOOLS.append(dict(
        slug='emi-calculator', short='EMI', name='EMI Calculator',
        card='Work out the monthly EMI on any business or personal loan, total interest, the true rate behind flat rate offers and what prepaying saves.',
        title='EMI Calculator: Business Loan EMI and Schedule',
        desc='Free EMI calculator for business and personal loans. See your EMI, total interest, the real rate behind flat rates, prepayment savings and a full schedule.',
        h1='EMI Calculator',
        lead='Find the monthly EMI on a business loan, car loan or personal loan in seconds. See the total interest, the real rate behind a flat rate offer, what a processing fee adds and how much you save by paying a little extra each month.',
        tool='''<section class="tool" aria-label="EMI calculator" id="emiForm">
    <div class="card" style="min-width:0">
      <h2>Your Loan</h2>
      ''' + F('emiAmt', 'Loan amount', '10,00,000', em='in rupees', extra=' inputmode="decimal"') + '''
      <div class="row2">
        ''' + F('emiRate', 'Interest rate', '14', em='percent a year', extra=' inputmode="decimal"') + '''
        ''' + F('emiType', 'Rate type', 'red', tag='select', opts=[('red', 'Reducing balance'), ('flat', 'Flat rate')]) + '''
      </div>
      <div class="row2">
        ''' + F('emiTen', 'Tenure', '3', extra=' inputmode="decimal"') + '''
        ''' + F('emiUnit', 'Tenure in', 'y', tag='select', opts=[('y', 'Years'), ('m', 'Months')]) + '''
      </div>
      ''' + F('emiFee', 'Processing fee', '2', em='optional, percent of the loan', extra=' inputmode="decimal"') + '''
      ''' + F('emiExtra', 'Extra payment each month', '', em='optional, in rupees, to see prepayment savings', ph='for example 5000', extra=' inputmode="decimal"') + '''
    </div>
    <div class="card" style="min-width:0">
      <h2>Result</h2>
      <div class="stats">''' + S('emiEmi', 'Monthly EMI') + S('emiInt', 'Total interest') + S('emiTot', 'Total payment') + '''</div>
      <div id="emiBar" aria-hidden="true" style="display:flex;height:12px;border-radius:6px;overflow:hidden;margin:4px 0 6px;background:#eee"><span id="emiBarP" style="background:#2b2b2b"></span><span id="emiBarI" style="background:#e0a100"></span></div>
      <p id="emiBarTxt" style="font-size:13px;margin:0 0 12px;color:#555"></p>
      <div class="kw-result" id="emiNote"></div>
      <div style="overflow-x:auto" id="emiBreak"></div>
      <div class="actions"><button class="btn dark" id="emiCopy">Copy Summary</button><button class="btn" id="emiCsv">Download Schedule (CSV)</button><span class="toast" id="toast">Copied!</span></div>
    </div>
  </section>
  <section class="card" aria-label="Repayment schedule" style="min-width:0;margin-top:20px">
    <h2>Repayment Schedule</h2>
    <div class="tabs" id="emiTabs" role="tablist"><button type="button" data-t="y" class="on">By Year</button><button type="button" data-t="m">By Month</button></div>
    <div id="emiSched" style="overflow-x:auto;max-height:460px;overflow-y:auto;border:1px solid #e6e6e6;border-radius:10px"></div>
  </section>''',
        js=STOP_JS + BASEJS + r'''
  function num(s){ s = String(s == null ? '' : s).replace(/[₹,%\s]/g, '').replace(/^rs\.?/i, ''); if (s === '' || !/^\d*\.?\d+$|^\d+\.$/.test(s)) return NaN; return parseFloat(s); }
  function inr(x){ return '₹' + Math.abs(Math.round(x)).toLocaleString('en-IN'); }
  function r2(x){ return Math.round(x * 100) / 100; }
  // Reducing balance EMI. r = monthly rate as a fraction, n = months.
  function emiOf(p, r, n){ if (r === 0) return p / n; var f = Math.pow(1 + r, n); return p * r * f / (f - 1); }
  // Monthly rate at which n payments of pmt are worth pv today (bisection). Used for flat rate and fee conversions.
  function rateFor(pv, pmt, n){
    if (pmt * n <= pv + 1e-9) return 0;
    var lo = 1e-12, hi = 1;
    for (var k = 0; k < 200; k++) { var m = (lo + hi) / 2, v = pmt * (1 - Math.pow(1 + m, -n)) / m; if (v > pv) lo = m; else hi = m; }
    return (lo + hi) / 2;
  }
  // Build the month by month plan. flat: equal interest each month. extra: added to every reducing balance payment.
  function plan(p, annual, n, flat, extra){
    var rows = [], bal = p, r = annual / 1200, e, k;
    if (flat) {
      var mi = p * annual / 100 * (n / 12) / n, mp = p / n; e = mp + mi;
      for (k = 1; k <= n; k++) { bal -= mp; rows.push([k, e, mp, mi, Math.max(bal, 0)]); }
      return {emi: e, rows: rows};
    }
    e = emiOf(p, r, n);
    for (k = 1; k <= 1200 && bal > 0.005; k++) {
      var i = bal * r, pay = Math.min(e + (extra || 0), bal + i), pr = pay - i;
      bal -= pr; if (bal < 0.005) bal = 0; rows.push([k, pay, pr, i, bal]);
    }
    return {emi: e, rows: rows};
  }
  function sum(rows, c){ var s = 0; rows.forEach(function(x){ s += x[c]; }); return s; }
  window.__emi = {emiOf: emiOf, rateFor: rateFor, plan: plan};

  var view = 'y', cur = null, summary = '';
  $('emiTabs').addEventListener('click', function(e){
    var b = e.target.closest('button'); if (!b) return;
    view = b.getAttribute('data-t');
    $('emiTabs').querySelectorAll('button').forEach(function(x){ x.classList.toggle('on', x === b); });
    sched();
  });
  function clear(){ ['emiEmi', 'emiInt', 'emiTot'].forEach(function(i){ $(i).textContent = '…'; }); $('emiBreak').innerHTML = ''; $('emiSched').innerHTML = ''; $('emiBarTxt').textContent = ''; $('emiBarP').style.width = '0'; $('emiBarI').style.width = '0'; cur = null; summary = ''; }
  function bad(msg){ say('emiNote', 'bad', msg); clear(); }
  function yrs(m){ var y = Math.floor(m / 12), mo = m % 12; return (y ? y + ' year' + (y === 1 ? '' : 's') : '') + (y && mo ? ' ' : '') + (mo ? mo + ' month' + (mo === 1 ? '' : 's') : ''); }

  function sched(){
    if (!cur) { $('emiSched').innerHTML = ''; return; }
    var rows = cur.rows, h, body = '';
    if (view === 'm') {
      h = th('Month', 'Payment', 'Principal', 'Interest', 'Balance');
      rows.forEach(function(x){ body += '<tr><td>' + x[0] + '</td><td class="num">' + inr(x[1]) + '</td><td class="num">' + inr(x[2]) + '</td><td class="num">' + inr(x[3]) + '</td><td class="num">' + inr(x[4]) + '</td></tr>'; });
    } else {
      h = th('Year', 'Paid', 'Principal', 'Interest', 'Balance');
      for (var s = 0; s < rows.length; s += 12) {
        var g = rows.slice(s, s + 12);
        body += '<tr><td>' + (s / 12 + 1) + '</td><td class="num">' + inr(sum(g, 1)) + '</td><td class="num">' + inr(sum(g, 2)) + '</td><td class="num">' + inr(sum(g, 3)) + '</td><td class="num">' + inr(g[g.length - 1][4]) + '</td></tr>';
      }
    }
    $('emiSched').innerHTML = '<table class="rtable" style="margin:0">' + h + '<tbody>' + body + '</tbody></table>';
  }
  function th(){ var a = Array.prototype.slice.call(arguments); return '<thead><tr style="background:#2b2b2b !important;">' + a.map(function(c, i){ return '<th style="background:#2b2b2b !important; color:#ffffff !important;' + (i ? 'text-align:right' : '') + '">' + c + '</th>'; }).join('') + '</tr></thead>'; }

  function run(){
    var p = num($('emiAmt').value), a = num($('emiRate').value), t = num($('emiTen').value), unit = $('emiUnit').value, flat = $('emiType').value === 'flat';
    var fr = $('emiFee').value.trim(), fee = fr ? num(fr) : 0, xr = $('emiExtra').value.trim(), extra = xr ? num(xr) : 0;
    if (!(p > 0)) return bad('Enter the loan amount in rupees, for example 10,00,000.');
    if (!(a >= 0 && a <= 60)) return bad('Enter the yearly interest rate as a percent between 0 and 60, for example 14.');
    if (!(t > 0)) return bad('Enter the tenure, for example 3 years or 36 months.');
    var n = Math.round(unit === 'y' ? t * 12 : t);
    if (n < 1 || n > 480) return bad('Tenure must be between 1 month and 40 years.');
    if (!(fee >= 0 && fee < 20)) return bad('Enter the processing fee as a percent of the loan, for example 2. Leave it empty if there is none.');
    if (!(extra >= 0)) return bad('Extra payment must be an amount in rupees, for example 5000. Leave it empty to skip it.');
    if (flat && a === 0) flat = false;

    var base = plan(p, a, n, flat, 0), e = base.emi, totI = e * n - p, tot = e * n;
    cur = (!flat && extra > 0) ? plan(p, a, n, false, extra) : base;
    $('emiEmi').innerHTML = inr(e);
    $('emiInt').innerHTML = inr(totI);
    $('emiTot').innerHTML = inr(tot);
    var ps = p / tot * 100;
    $('emiBarP').style.width = ps + '%'; $('emiBarI').style.width = (100 - ps) + '%';
    $('emiBarTxt').textContent = 'Principal ' + Math.round(ps) + '% and interest ' + Math.round(100 - ps) + '% of everything you repay.';

    var effM = flat ? rateFor(p, e, n) : a / 1200, eff = effM * 1200;
    var feeAmt = p * fee / 100, apr = fee > 0 ? rateFor(p - feeAmt, e, n) * 1200 : eff;
    var rows = '<tr><td>Loan amount</td><td class="num">' + inr(p) + '</td></tr>' +
      '<tr><td>Interest rate</td><td class="num">' + r2(a) + '% ' + (flat ? 'flat' : 'reducing') + '</td></tr>' +
      '<tr><td>Tenure</td><td class="num">' + n + ' months</td></tr>' +
      '<tr class="hit"><td>Monthly EMI</td><td class="num">' + inr(e) + '</td></tr>' +
      '<tr><td>Total interest</td><td class="num">' + inr(totI) + '</td></tr>' +
      '<tr><td>Total payment</td><td class="num">' + inr(tot) + '</td></tr>';
    if (flat) rows += '<tr class="hit"><td>Same loan as a reducing rate</td><td class="num">' + r2(eff) + '%</td></tr>';
    if (fee > 0) rows += '<tr><td>Processing fee</td><td class="num">' + inr(feeAmt) + '</td></tr>' +
      '<tr><td>Cash you actually receive</td><td class="num">' + inr(p - feeAmt) + '</td></tr>' +
      '<tr class="hit"><td>True yearly cost with the fee</td><td class="num">' + r2(apr) + '%</td></tr>';

    var note = 'You pay <strong>' + inr(e) + '</strong> a month for ' + yrs(n) + '. Interest adds <strong>' + inr(totI) + '</strong>, which is ' + Math.round(totI / p * 100) + '% on top of the ' + inr(p) + ' you borrow.', cls = 'ok';
    if (flat) { cls = 'warn'; note += ' A ' + r2(a) + '% flat rate charges interest on the full amount for the whole term, even as you repay it. It costs the same as <strong>' + r2(eff) + '% on a reducing balance</strong>, so compare that number with other offers.'; }
    if (fee > 0) note += ' With the ' + r2(fee) + '% processing fee, the real yearly cost is about <strong>' + r2(apr) + '%</strong>. Check it against the APR on your Key Facts Statement.';

    var extraTxt = '';
    if (extra > 0 && flat) note += ' Prepayment savings are shown for reducing balance loans only, because flat rate lenders set their own foreclosure terms.';
    else if (extra > 0) {
      var m2 = cur.rows.length, i2 = sum(cur.rows, 3), saved = totI - i2;
      rows += '<tr><td>With ' + inr(extra) + ' extra each month</td><td class="num">' + m2 + ' months</td></tr>' +
        '<tr class="hit"><td>Interest saved</td><td class="num">' + inr(saved) + '</td></tr>' +
        '<tr><td>Loan closes early by</td><td class="num">' + (n - m2) + ' months</td></tr>';
      note += ' Paying <strong>' + inr(extra) + '</strong> extra each month closes the loan in ' + yrs(m2) + ' and <strong>saves ' + inr(saved) + '</strong> in interest.';
      extraTxt = '\nExtra each month: ' + inr(extra) + '\nCloses in: ' + m2 + ' months\nInterest saved: ' + inr(saved);
    }
    say('emiNote', cls, note);
    $('emiBreak').innerHTML = '<table class="rtable" style="margin-bottom:16px"><tbody>' + rows + '</tbody></table>';
    sched();

    summary = 'EMI calculation\nLoan amount: ' + inr(p) + '\nInterest rate: ' + r2(a) + '% ' + (flat ? 'flat' : 'reducing balance') + '\nTenure: ' + n + ' months\nMonthly EMI: ' + inr(e) +
      '\nTotal interest: ' + inr(totI) + '\nTotal payment: ' + inr(tot) + (flat ? '\nEquivalent reducing rate: ' + r2(eff) + '%' : '') +
      (fee > 0 ? '\nProcessing fee: ' + inr(feeAmt) + '\nTrue yearly cost with fee: ' + r2(apr) + '%' : '') + extraTxt;
  }

  ['emiAmt', 'emiRate', 'emiTen', 'emiFee', 'emiExtra'].forEach(function(i){ $(i).addEventListener('input', run); });
  ['emiType', 'emiUnit'].forEach(function(i){ $(i).addEventListener('change', run); });
  $('emiCopy').onclick = function(){ if (summary) copyText(summary, 'toast'); };
  $('emiCsv').onclick = function(){
    if (!cur) return;
    var csv = 'Month,Payment,Principal,Interest,Balance\n' + cur.rows.map(function(x){ return [x[0], x[1].toFixed(2), x[2].toFixed(2), x[3].toFixed(2), x[4].toFixed(2)].join(','); }).join('\n');
    download('emi-schedule.csv', csv, 'text/csv');
  };
  run();
''',
        content=f'''
    <h2>What Is an EMI?</h2>
    <p>EMI stands for equated monthly instalment. It is the fixed amount you pay your lender every month until a loan is fully repaid. Each EMI has two parts: interest on the amount you still owe, and a slice of the principal.</p>
    <p>In the early months most of your EMI goes to interest. As the balance falls, the interest part shrinks and more of each payment clears the loan. The schedule below the calculator shows this month by month.</p>
    <p>This calculator works for business loans, machinery and vehicle loans, personal loans and home loans. It also shows things a lender's calculator usually leaves out: the real rate behind a flat rate quote, the cost of the processing fee and what you save by paying a little extra.</p>

    <h2>How to Use the EMI Calculator</h2>
    <ol>
      <li><strong>Enter the loan amount</strong> in rupees. Commas are fine, so 10,00,000 works.</li>
      <li><strong>Enter the yearly interest rate</strong> and pick the rate type. Banks quote most loans on a reducing balance. Some NBFCs, dealers and microfinance lenders quote a flat rate.</li>
      <li><strong>Enter the tenure</strong> in years or months.</li>
      <li><strong>Add the processing fee</strong> to see the true yearly cost of the loan. Leave it empty if there is none.</li>
      <li><strong>Try an extra monthly payment</strong> to see how much sooner the loan closes and how much interest you save.</li>
      <li><strong>Copy the summary or download the schedule</strong> as a CSV file for Excel or Google Sheets.</li>
    </ol>

    <h2>The EMI Formula</h2>
    <p>Lenders in India use the standard reducing balance formula: <strong>EMI = P &times; r &times; (1 + r)<sup>n</sup> &divide; ((1 + r)<sup>n</sup> &minus; 1)</strong>, where P is the loan amount, r is the yearly rate divided by 12 and then by 100, and n is the number of months.</p>
    <p>Here is how tenure changes the EMI on a ₹10,00,000 loan at 14% a year:</p>
    <div style="overflow-x:auto"><table class="lim">
      {th('Tenure', 'Monthly EMI', 'Total interest')}
      <tbody>
        <tr><td>1 year</td><td>₹89,787</td><td>₹77,445</td></tr>
        <tr><td>2 years</td><td>₹48,013</td><td>₹1,52,309</td></tr>
        <tr><td>3 years</td><td>₹34,178</td><td>₹2,30,395</td></tr>
        <tr><td>4 years</td><td>₹27,326</td><td>₹3,11,671</td></tr>
        <tr><td>5 years</td><td>₹23,268</td><td>₹3,96,095</td></tr>
      </tbody>
    </table></div>
    <p>A longer tenure lowers the EMI but raises the total interest. Pick the shortest tenure your monthly cash flow can carry comfortably.</p>

    <h2>Flat Rate vs Reducing Balance</h2>
    <p>A flat rate charges interest on the full loan amount for the whole term, even though you repay part of it every month. That makes a flat rate look much cheaper than it is. A 9% flat rate on ₹10,00,000 for 3 years gives an EMI of ₹35,278, the same as about <strong>16.2% on a reducing balance</strong>. Switch the rate type to Flat rate and the calculator shows this conversion for any loan.</p>

    <h2>Fees, APR and Prepayment Rules</h2>
    <ul>
      <li><strong>Processing fee.</strong> A fee is taken out of the money you receive, but you still repay the full amount. A 2% fee on a 3 year loan at 14% lifts the true yearly cost to about 15.4%.</li>
      <li><strong>Key Facts Statement.</strong> Under the <a href="https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12663" {EXT}>RBI circular on Key Facts Statements</a>, lenders must give you a KFS with the Annual Percentage Rate, fees included, for retail and MSME term loans. Compare offers on that APR, not on the headline rate.</li>
      <li><strong>Prepayment charges.</strong> Under the <a href="https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12878" {EXT}>RBI Pre payment Charges on Loans Directions, 2025</a>, floating rate loans sanctioned or renewed from 1 January 2026 carry no prepayment charge for individuals, and banks cannot charge one on business loans to individuals and micro and small enterprises. Some smaller lenders follow this only up to ₹50 lakh, and fixed rate loans follow the lender's policy, so check your loan terms.</li>
    </ul>

    <h2>Practical Tips</h2>
    <ul>
      <li><strong>Keep total EMIs within your cash flow.</strong> Many lenders look at what share of monthly income or business cash goes to EMIs. Leave room for slow months.</li>
      <li><strong>Small extra payments add up.</strong> On the sample loan, ₹5,000 extra a month closes it 5 months early and saves about ₹36,000 in interest.</li>
      <li><strong>Always convert flat rates.</strong> Never compare a flat rate with a reducing rate directly.</li>
      <li><strong>Your figures stay private.</strong> Everything runs in your browser and nothing is uploaded or saved.</li>
    </ul>

    <h2>Borrowing to Grow Your Business</h2>
    <p>A loan should pay for growth that earns more than it costs. Before you borrow for marketing, read our <a href="{B}digital-marketing-tips-2026/">digital marketing tips for 2026</a> and <a href="{B}how-to-generate-high-quality-leads-2026/">how to generate high quality leads</a>, and see where <a href="{B}ai-automation-workflows-every-business/">AI automation workflows</a> can cut costs instead. Then use the <a href="{T}break-even-calculator/">break even calculator</a> to check that the extra sales will cover your new EMI.</p>
''',
        faqs=[
            ("How is EMI calculated?", "EMI is P times r times (1 + r) to the power n, divided by ((1 + r) to the power n minus 1). P is the loan amount, r is the monthly interest rate (yearly rate divided by 12 and by 100) and n is the number of months. For ₹10,00,000 at 14% for 3 years, the EMI is ₹34,178."),
            ("What is the difference between a flat rate and a reducing rate?", "A flat rate charges interest on the full loan amount for the whole term. A reducing rate charges interest only on what you still owe, so it falls as you repay. A flat rate of 9% for 3 years costs about the same as 16.2% on a reducing balance, so always convert before you compare offers."),
            ("Does prepaying a loan reduce the EMI or the tenure?", "It depends on your lender. Most keep the EMI the same and shorten the tenure, which saves the most interest. This calculator shows that case: enter an extra monthly amount to see how many months you save and how much interest you avoid."),
            ("Does the processing fee change the real interest rate?", "Yes. The fee is taken from the money you receive, but you repay the full loan, so the real cost is higher than the quoted rate. Enter the fee to see the true yearly cost, then compare it with the APR on the lender's Key Facts Statement."),
        ],
        related=[("Digital Marketing Tips for 2026", "digital-marketing-tips-2026"), ("How to Generate High Quality Leads", "how-to-generate-high-quality-leads-2026"),
                 ("AI Automation Workflows Every Business Needs", "ai-automation-workflows-every-business"), ("Google Ads Budget Pacing Update 2026", "google-ads-budget-pacing-update-2026")],
    ))

    for t in TOOLS[_n:]:
        t['cat'] = 'business-calculators'; t['updated'] = '2026-12-01'
