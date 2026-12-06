"""Batch 31 (2026-12-06): Local SEO Tools, first tool (Google Review Calculator).
Search demand: "google review calculator" and "how many 5 star reviews do I need" are established queries; Elfsight,
Jotform, SocialPilot, Common Ninja, Growave, WiserReview, Yotpo, ReviewTrackers and RaveCapture all publish one.
Value: Google Business Profile shows the rating but never tells an owner how many reviews it takes to move it.
Why not a review link generator: Google now gives the review link and QR code inside Business Profile
("Get more reviews"), and hand built writereview?placeid= links were reported failing with 400 errors in 2026.
Facts checked 2026-12-06: Google says the review score is the average of all ratings published on Google, on a
1 to 5 scale, and may take up to 2 weeks to update after a new review (support.google.com/business/answer/4801187).
Offering incentives for reviews is strictly prohibited, and customers must be signed in to a Google Account to
review (support.google.com/business/answer/3474122 and answer/16816815). The review link and QR code live under
Read reviews, Get more reviews (answer/16816815). Google shows the score with one decimal; its exact rounding rule
is not published, so the tool states that it assumes normal rounding."""
from batch_2026_11_07_developer_tools import F, BASEJS, th

T = 'https://brandella.in/tools/local-seo-tools/'
SCH = 'https://brandella.in/tools/schema-generators/'
B = 'https://brandella.in/'
EXT = 'target="_blank" rel="noopener"'


def SB(i, l):
    return f'<div class="stat-box"><b id="{i}">0</b><span id="{i}L">{l}</span></div>'


def add(TOOLS, STOP_JS):
    _n = len(TOOLS)

    TOOLS.append(dict(
        slug='google-review-calculator', short='RC', name='Google Review Calculator',
        card='Find out how many 5 star reviews you need to reach your target Google rating, and what one bad review really costs you.',
        title='Google Review Calculator: 5 Star Reviews Needed',
        desc='Free Google review calculator. See how many 5 star reviews you need to reach 4.5 or any rating, what one 1 star review costs, and your rating after new reviews.',
        h1='Google Review Calculator',
        lead='Enter your current Google rating and number of reviews, pick the rating you want, and see exactly how many new 5 star reviews it takes to get there. You also see what a single bad review does, and where your rating lands after your next 10, 25 or 50 reviews.',
        tool='''<div class="tabs" id="rcTabs" role="tablist"><button type="button" data-t="a" class="on">Rating and Count</button><button type="button" data-t="b">Star Breakdown</button></div>
  <section class="tool" aria-label="Google review calculator">
    <div class="card" style="min-width:0">
      <h2>Your Reviews</h2>
      <div id="rcA">
        <div class="row2">
          ''' + F('rcRate', 'Current rating', '4.2', em='as Google shows it', extra=' inputmode="decimal"') + '''
          ''' + F('rcCount', 'Number of reviews', '86', extra=' inputmode="numeric"') + '''
        </div>
      </div>
      <div id="rcB" style="display:none">
        <p style="font-size:13px;margin:0 0 10px;color:#555">Copy the count next to each star bar on your Google profile. This gives your exact average, not the rounded one.</p>
        <div class="row2">
          ''' + F('rc5', '5 star reviews', '58', extra=' inputmode="numeric"') + '''
          ''' + F('rc4', '4 star reviews', '10', extra=' inputmode="numeric"') + '''
        </div>
        <div class="row2">
          ''' + F('rc3', '3 star reviews', '5', extra=' inputmode="numeric"') + '''
          ''' + F('rc2', '2 star reviews', '3', extra=' inputmode="numeric"') + '''
        </div>
        ''' + F('rc1', '1 star reviews', '10', extra=' inputmode="numeric"') + '''
      </div>
      <div class="row2">
        ''' + F('rcTarget', 'Target rating', '4.5', em='1 to 5', extra=' inputmode="decimal"') + '''
        ''' + F('rcMix', 'Your new reviews will be', '5', tag='select', opts=[('5', 'All 5 stars'), ('4.8', 'Mostly 5 stars, average 4.8'), ('4.5', 'A real mix, average 4.5')]) + '''
      </div>
    </div>
    <div class="card" style="min-width:0">
      <h2>Result</h2>
      <div class="stats">''' + SB('rcS1', 'Your exact average') + SB('rcS2', 'New reviews needed') + SB('rcS3', 'Shown on Google after') + '''</div>
      <div class="kw-result" id="rcNote"></div>
      <div style="overflow-x:auto" id="rcOut"></div>
      <div class="actions"><button class="btn dark" id="rcCopy">Copy Summary</button><span class="toast" id="toast">Copied!</span></div>
    </div>
  </section>''',
        js=STOP_JS + BASEJS + r'''
  function num(s){ s = String(s == null ? '' : s).replace(/[,\s★*]/g, ''); if (!/^(\d+\.?\d*|\.\d+)$/.test(s)) return NaN; return parseFloat(s); }
  function shown(x){ return (Math.floor(x * 10 + 0.5 + 1e-9) / 10).toFixed(1); }
  function f2(x){ return (Math.round(x * 100 + 1e-9) / 100).toFixed(2); }
  function fN(n){ return Number(n).toLocaleString('en-IN'); }
  // smallest n >= 0 so that (S + a*n) / (N + n) >= g; Infinity when it can never get there
  function need(S, N, a, g){
    if (N > 0 && S / N >= g - 1e-9) return 0;
    if (a <= g + 1e-9) return Infinity;
    var n = Math.max(0, Math.ceil((g * N - S) / (a - g) - 1e-9));
    if (N === 0 && n < 1) n = 1;
    return n;
  }
  // how many 1 star reviews would pull the average below g
  function buffer(S, N, g){ if (g <= 1) return Infinity; return Math.floor((S - g * N) / (g - 1) + 1e-9) + 1; }
  window.__rc = {need: need, shown: shown, buffer: buffer};

  var mode = 'a', summary = '';
  function stat(i, v, l){ $(i).textContent = v; if (l) $(i + 'L').textContent = l; }
  function bad(m){ ['rcS1', 'rcS2', 'rcS3'].forEach(function(i){ stat(i, '…'); }); $('rcOut').innerHTML = ''; summary = ''; say('rcNote', 'bad', m); }
  function row(l, v, hit){ return '<tr' + (hit ? ' class="hit"' : '') + '><td>' + l + '</td><td class="num">' + v + '</td></tr>'; }
  function head(a, b){ return '<thead><tr style="background:#2b2b2b !important;"><th style="background:#2b2b2b !important; color:#ffffff !important;">' + a + '</th><th style="background:#2b2b2b !important; color:#ffffff !important;text-align:right">' + b + '</th></tr></thead>'; }
  function rev(n){ return fN(n) + ' review' + (n === 1 ? '' : 's'); }

  $('rcTabs').addEventListener('click', function(e){
    var b = e.target.closest('button'); if (!b) return;
    mode = b.getAttribute('data-t');
    $('rcTabs').querySelectorAll('button').forEach(function(x){ x.classList.toggle('on', x === b); });
    $('rcA').style.display = mode === 'a' ? '' : 'none'; $('rcB').style.display = mode === 'b' ? '' : 'none';
    run();
  });

  function run(){
    var S, N, R, rounded = false, oneDec = false;
    if (mode === 'a') {
      var rs = $('rcRate').value.trim(); R = num(rs); N = num($('rcCount').value);
      if (isNaN(N) || N < 0 || N !== Math.floor(N)) return bad('Enter your number of reviews as a whole number, for example 86. Use 0 for a new profile.');
      if (N > 10000000) return bad('That is more reviews than any business has. Check the number.');
      if (N > 0 && (isNaN(R) || R < 1 || R > 5)) return bad('Enter your current rating between 1 and 5, for example 4.2.');
      if (N === 0) R = 0;
      S = R * N; rounded = N > 0; oneDec = N > 0 && /^\d(\.\d)?$/.test(rs.replace(/\s/g, ''));
    } else {
      var c = [1, 2, 3, 4, 5].map(function(k){ var v = $('rc' + k).value.trim(); return v === '' ? 0 : num(v); });
      if (c.some(function(v){ return isNaN(v) || v < 0 || v !== Math.floor(v); })) return bad('Enter each star count as a whole number, or leave it empty for 0.');
      N = c.reduce(function(a, b){ return a + b; }, 0); S = c.reduce(function(a, v, i){ return a + v * (i + 1); }, 0); R = N ? S / N : 0;
    }
    var tg = num($('rcTarget').value), a = parseFloat($('rcMix').value);
    if (isNaN(tg) || tg < 1 || tg > 5) return bad('Enter a target rating between 1 and 5, for example 4.5.');
    var gShow = Math.max(1, tg - 0.05), nShow = need(S, N, a, gShow), nExact = need(S, N, a, tg);
    var mixTxt = a === 5 ? '5 star reviews' : 'new reviews averaging ' + a.toFixed(1) + ' stars';
    stat('rcS1', N ? f2(R) : 'None yet', 'Your exact average');

    var note = '', cls = 'ok', t = '';
    if (N && R >= gShow - 1e-9) {
      var buf = buffer(S, N, gShow);
      stat('rcS2', '0', 'New reviews needed'); stat('rcS3', shown(R), 'Shown on Google now');
      note = 'You are already at your target. Google shows about <strong>' + shown(R) + '</strong>. It would take <strong>' + rev(buf) + ' of 1 star</strong> in a row to pull you below ' + tg.toFixed(1) + ', so keep asking every happy customer.';
    } else if (!isFinite(nShow)) {
      cls = 'warn'; stat('rcS2', 'Not possible', 'New reviews needed'); stat('rcS3', '…', 'Shown on Google after');
      note = 'New reviews that average ' + a.toFixed(1) + ' stars can never lift you to ' + tg.toFixed(1) + '. Your average moves toward the average of your new reviews, so pick <strong>All 5 stars</strong> or a lower target.';
    } else {
      var after = (S + a * nShow) / (N + nShow);
      stat('rcS2', fN(nShow), a === 5 ? '5 star reviews needed' : 'New reviews needed'); stat('rcS3', shown(after), 'Shown on Google after');
      note = 'You need <strong>' + rev(nShow) + '</strong> of ' + (a === 5 ? '5 stars' : 'about ' + a.toFixed(1) + ' stars') + ', with no new bad ones, for Google to show <strong>' + tg.toFixed(1) + '</strong>' + (shown(after) !== tg.toFixed(1) ? ' or higher' : '') + '.';
      if (isFinite(nExact) && nExact > nShow) note += ' To be truly at ' + tg.toFixed(2) + ' or above, not just rounded up to it, you need ' + rev(nExact) + '.';
      if (!isFinite(nExact) && tg >= 5) note += ' A true 5.00 average is only possible with no review below 5 stars, so 4.95 is the realistic goal.';
      if (oneDec) {
        var wc = need((R - 0.05) * N, N, a, gShow);
        if (isFinite(wc) && wc > nShow) note += ' Google rounds the rating you typed, so your real average could be as low as ' + f2(R - 0.05) + '. In that case you need up to <strong>' + rev(wc) + '</strong>. Use the Star Breakdown tab for an exact answer.';
      }
    }
    say('rcNote', cls, note);

    // what one review does
    if (N) {
      var up = (S + 5) / (N + 1), dn = (S + 1) / (N + 1), off = R < 5 ? Math.ceil((R - 1) / (5 - R) - 1e-9) : Infinity;
      t += '<table class="rtable" style="margin-bottom:16px">' + head('What one review does', 'Rating') + '<tbody>' +
        row('Your average now', f2(R)) + row('After one more 5 star review', f2(up)) + row('After one 1 star review', f2(dn)) +
        row('5 star reviews to undo one 1 star review', isFinite(off) ? fN(Math.max(1, off)) : 'n/a', true) + '</tbody></table>';
    }
    // projection
    var steps = [5, 10, 25, 50, 100], body = '';
    steps.forEach(function(k){ var x = (S + a * k) / (N + k); body += row('After ' + fN(k) + ' more ' + (a === 5 ? '5 star' : 'new') + ' reviews', f2(x) + ' (shows ' + shown(x) + ')', isFinite(nShow) && nShow > 0 && k >= nShow && (steps.indexOf(k) === 0 || steps[steps.indexOf(k) - 1] < nShow)); });
    t += '<table class="rtable" style="margin-bottom:16px">' + head('If you add ' + mixTxt, 'New rating') + '<tbody>' + body + '</tbody></table>';
    $('rcOut').innerHTML = t;

    summary = 'Google review plan\nCurrent: ' + (N ? f2(R) + ' from ' + rev(N) : 'no reviews yet') + '\nTarget: ' + tg.toFixed(1) +
      '\nNew reviews needed (' + mixTxt + '): ' + (N && R >= gShow - 1e-9 ? '0, already there' : isFinite(nShow) ? fN(nShow) : 'not possible with this mix') +
      (N ? '\n5 star reviews to undo one 1 star review: ' + (R < 5 ? fN(Math.max(1, Math.ceil((R - 1) / (5 - R) - 1e-9))) : 'n/a') : '');
  }

  ['rcRate', 'rcCount', 'rc1', 'rc2', 'rc3', 'rc4', 'rc5', 'rcTarget'].forEach(function(i){ $(i).addEventListener('input', run); });
  $('rcMix').addEventListener('change', run);
  $('rcCopy').onclick = function(){ if (summary) copyText(summary, 'toast'); };
  run();
''',
        content=f'''
    <h2>What Is a Google Review Calculator?</h2>
    <p>Your Google rating is one of the first things people see on Google Maps and in local results. A 4.2 and a 4.6 can look very different to someone choosing between two shops, clinics or restaurants.</p>
    <p>Google shows your rating, but it never tells you how many reviews it takes to move it. This calculator does. Enter your current rating and review count, choose a target, and it works out how many new 5 star reviews you need, what one bad review costs you, and where you will be after your next batch of reviews.</p>

    <h2>How to Use the Calculator</h2>
    <ol>
      <li><strong>Enter your rating and number of reviews</strong> exactly as your Google profile shows them, for example 4.2 and 86.</li>
      <li><strong>For an exact answer, use the Star Breakdown tab.</strong> Copy the count next to each star bar on your profile. Google rounds the rating it shows, so the breakdown gives your true average.</li>
      <li><strong>Set your target rating,</strong> such as 4.5 or 4.8.</li>
      <li><strong>Choose how your new reviews will look.</strong> All 5 stars is the best case. A mix averaging 4.8 or 4.5 is more realistic for a busy business.</li>
      <li><strong>Read the result and the tables,</strong> then copy the summary into your plan or share it with your team.</li>
    </ol>

    <h2>How Google Calculates Your Rating</h2>
    <p>Google says your <a href="https://support.google.com/business/answer/4801187?hl=en" {EXT}>review score</a> is the average of all ratings published on Google for your business, on a scale of 1 to 5. The calculator uses the same simple average.</p>
    <div style="overflow-x:auto"><table class="lim">
      {th('What you want to know', 'How it is worked out', 'Example')}
      <tbody>
        <tr><td>Your average</td><td>Total stars &divide; number of reviews</td><td>361 stars &divide; 86 reviews = 4.20</td></tr>
        <tr><td>5 star reviews needed</td><td>(Target &times; reviews minus total stars) &divide; (5 minus target)</td><td>(4.45 &times; 86 minus 361) &divide; 0.55 = 39.1, so 40</td></tr>
        <tr><td>Cost of one 1 star review</td><td>(Average minus 1) &divide; (5 minus average) five star reviews to undo it</td><td>(4.2 minus 1) &divide; 0.8 = 4</td></tr>
        <tr><td>Shown on Google</td><td>Your average with one decimal</td><td>4.46 shows as 4.5</td></tr>
      </tbody>
    </table></div>
    <p>Google does not publish how it rounds, so the calculator assumes normal rounding, where 4.45 and above shows as 4.5. It also tells you how many reviews you need to be truly at your target, with no rounding at all.</p>

    <h2>Things to Know Before You Plan</h2>
    <ul>
      <li><strong>Updates are not instant.</strong> Google says a new review may take up to 2 weeks to show in your score.</li>
      <li><strong>The higher you are, the harder it gets.</strong> Going from 4.0 to 4.3 takes far fewer reviews than going from 4.6 to 4.9, because each new 5 star review adds less once you are near the top.</li>
      <li><strong>One bad review costs more at the top.</strong> At 4.8, it takes 19 five star reviews to undo a single 1 star review.</li>
      <li><strong>Never pay or reward people for reviews.</strong> Google strictly prohibits offering discounts, gifts or anything else in exchange for reviews, or for changing or removing a negative one.</li>
      <li><strong>Make asking easy.</strong> In your Business Profile, open Read reviews, then <a href="https://support.google.com/business/answer/16816815?hl=en" {EXT}>Get more reviews</a> to copy your review link or download a QR code for your counter, bills and thank you messages.</li>
      <li><strong>Your numbers stay private.</strong> Everything runs in your browser and nothing is uploaded or saved.</li>
    </ul>

    <h2>Turn the Number Into More Reviews</h2>
    <p>Once you know your target, the work is a steady habit of asking. Our guide on <a href="{B}how-to-get-more-google-reviews/">how to get more Google reviews</a> shows simple ways to ask at the right moment, and <a href="{B}how-to-rank-higher-on-google-maps-2026/">how to rank higher on Google Maps</a> explains how reviews work together with your profile, categories and website. If you have not set up your profile fully yet, start with our <a href="{B}google-my-business-profile-complete-guide-beginners/">Google Business Profile guide</a>. Then help Google read your details correctly with the <a href="{SCH}local-business-schema-generator/">Local Business Schema Generator</a>.</p>
''',
        faqs=[
            ("How many 5 star reviews do I need to get a 4.5 rating?", "It depends on your current rating and how many reviews you already have. With 4.2 from 86 reviews, you need 40 more 5 star reviews for Google to show 4.5, and 52 to be truly at 4.50. Enter your own numbers above for your exact answer."),
            ("How does Google calculate the star rating?", "Google says the review score is the average of all ratings published on Google for the business, on a scale of 1 to 5. Google shows it with one decimal and may take up to 2 weeks to update it after a new review."),
            ("How many 5 star reviews does it take to undo one 1 star review?", "Divide your average minus 1 by 5 minus your average. At 4.0 it takes 3 five star reviews, at 4.5 it takes 7, and at 4.8 it takes 19. The higher your rating, the more a single bad review costs."),
            ("Can I offer a discount in return for a Google review?", "No. Google strictly prohibits offering incentives such as discounts, free products or gifts in exchange for posting, changing or removing reviews. Ask every customer honestly and make it easy with your review link or QR code instead."),
        ],
        related=[("How to Get More Google Reviews", "how-to-get-more-google-reviews"), ("How to Rank Higher on Google Maps in 2026", "how-to-rank-higher-on-google-maps-2026"),
                 ("Google Business Profile Complete Guide for Beginners", "google-my-business-profile-complete-guide-beginners"), ("NAP Consistency: The Hidden Local SEO Ranking Factor", "nap-consistency-hidden-local-seo-ranking-factor")],
    ))

    for t in TOOLS[_n:]:
        t['cat'] = 'local-seo-tools'; t['updated'] = '2026-12-06'
