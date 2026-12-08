"""Batch 33 (2026-12-08): Local SEO Tools, third tool (Google Business Description Checker).
Search demand: "google business profile character counter" and "google business description" tools are published by
Publer, bundle.social, PostPlanify, SocialKit, Nuelink and RecurPost, and BrightLocal, Vendasta and Whitespark rank
with description guides. Those tools only count characters; none checks the text against Google's rules.
Value: owners rewrite their description and post updates every week; Google rejects edits and posts that break its
rules, and the editor itself only counts. AI era fit: Business Profile now offers AI written descriptions that Google
says you should review, and many owners paste text from ChatGPT, so the tool flags AI sounding filler too.
Facts checked 2026-12-08:
- Edit your Business Profile (support.google.com/business/answer/3039617): "Do not exceed 750 characters in the
  description field." "Do not include URLs or HTML code."
- Guidelines for representing your business (answer/3038177): the description should give useful information on
  services, products, mission and history; it must not display low quality, irrelevant or distracting content
  (misspellings, gimmicky character use), must not focus on special promotions, prices and sales
  ("Everything on sale, -50%", "Best bagels in town for $5!"), and "No links of any type are allowed."
- Manage your description (answer/13682007): it can be written by hand or generated with AI, which you should review.
- Posts (answer/7342169 and answer/7213077): post types are Update, Offer and Event; an Update can carry an action
  button with a link; posts with a phone number may be rejected or removed if it cannot be verified, so use the
  Call now button, which uses the verified profile number; avoid misspelled words, extra characters and text that
  adds no value; posts older than 6 months are archived unless a date range is set.
- Post text limit of 1,500 characters: not on a Google help page; stated by Zoho's Business Profile guide and
  enforced by the post editor, so the content words it as the post box limit, not a Google policy.
- First 250 characters: BrightLocal advice ("descriptions are often cut off after this"), worded as advice only."""
import json
from batch_2026_11_07_developer_tools import F, BASEJS, th

T = 'https://brandella.in/tools/local-seo-tools/'
CWT = 'https://brandella.in/tools/content-writing-tools/'
B = 'https://brandella.in/'
EXT = 'target="_blank" rel="noopener"'

BD_DESC = ('Nestled in the heart of Shivajinagar, SMILE CARE DENTAL CLINIC is your one stop shop for all dental needs!!! '
           'Since 2009, Dr. Meera Kulkarni and our team have treated over 15,000 patients in Pune with gentle, painless care. '
           'We offer root canal treatment, dental implants, braces and clear aligners, teeth whitening and kids dentistry under one roof. '
           'FLAT 20% OFF on teeth whitening this month! Book online at www.smilecaredental.in or call 98220 12345. '
           'Our clinic on FC Road has digital X rays, a sterilisation room you can see, and evening hours until 9 pm for working families.')

BD_POST = ('Monsoon smile check up camp this Saturday! \U0001F9B7\n\n'
           'Get a full dental check up, cleaning advice and a digital X ray review at our FC Road clinic, Pune. '
           'Kids under 12 come free with a parent.\n\n'
           'Slots fill fast, so call 98220 12345 or book at https://smilecaredental.in/camp to save your spot.')


def SB(i, l):
    return f'<div class="stat-box"><b id="{i}">0</b><span id="{i}L">{l}</span></div>'


def add(TOOLS, STOP_JS):
    _n = len(TOOLS)

    TOOLS.append(dict(
        slug='google-business-description-checker', short='BD', name='Google Business Description Checker',
        card='Count characters and check your Google Business Profile description or post against Google\'s rules before you publish.',
        title='Google Business Description Checker and Counter',
        desc='Free Google Business Profile description checker. Count characters to the 750 limit and catch links, promotions, caps and AI filler that get edits rejected.',
        h1='Google Business Description Checker',
        lead='Paste your Google Business Profile description or a post update. The checker counts characters against the limit, shows what people see before the text is cut off, flags anything that breaks Google\'s rules, and gives you a cleaned up copy you can paste straight back in.',
        tool='''<style>
.bdp{white-space:pre-wrap;overflow-wrap:anywhere;font-size:14.5px;line-height:1.6;border:1px solid #e3e3e3;border-radius:10px;padding:12px 14px;background:#fff;margin-bottom:16px}
.bdp .v{background:#e3f4d6}.bdp .m{color:#666}.bdp .x{background:#fbd9d4;color:#a3261a;text-decoration:line-through}
.bdl{list-style:none;margin:0 0 16px;padding:0}
.bdl li{padding:8px 0;border-bottom:1px solid #eee;font-size:14px}
.bdl li:last-child{border-bottom:0}
.bdl b.t{display:inline-block;min-width:58px;font-size:11.5px;font-weight:800;padding:2px 7px;border-radius:5px;margin-right:6px;text-align:center}
.bdl b.ok{background:#e3f4d6;color:#2f6b0c}.bdl b.warn{background:#fff0cf;color:#8a5a00}.bdl b.bad{background:#fbd9d4;color:#a3261a}.bdl b.tip{background:#e6eefc;color:#22468f}
.bdl small{display:block;color:#555;margin:3px 0 0 70px;overflow-wrap:anywhere}
</style>
  <div class="tabs" id="bdTabs" role="tablist"><button type="button" data-m="d" class="on">Business Description</button><button type="button" data-m="p">Post Update</button></div>
  <section class="tool" aria-label="Google Business description checker">
    <div class="card" style="min-width:0">
      <h2 id="bdHead">Your Description</h2>
      ''' + F('bdText', 'Text', BD_DESC, tag='textarea', extra=' style="min-height:250px;font-size:14px" spellcheck="true"') + '''
      <div class="row2">
        ''' + F('bdName', 'Business name', 'Smile Care Dental Clinic', em='optional') + '''
        ''' + F('bdCity', 'City or area', 'Pune', em='optional') + '''
      </div>
      <div id="bdSvcWrap">''' + F('bdSvc', 'Main services', 'root canal, dental implants, braces, teeth whitening', em='comma separated, optional') + '''</div>
      <div class="actions"><button class="btn" id="bdClear" type="button">Clear Text</button></div>
    </div>
    <div class="card" style="min-width:0">
      <h2>Results</h2>
      <div class="stats">''' + SB('bdS1', 'Characters') + SB('bdS2', 'Left') + SB('bdS3', 'Issues to fix') + '''</div>
      <div class="kw-result" id="bdNote"></div>
      <h3 style="font-size:16px;margin:0 0 8px" id="bdPrevH">What People See First</h3>
      <div class="bdp" id="bdPrev"></div>
      <h3 style="font-size:16px;margin:0 0 8px">Checks</h3>
      <ul class="bdl" id="bdList"></ul>
    </div>
    <div class="card full" style="min-width:0">
      <h2>Cleaned Up Copy</h2>
      <p style="font-size:13px;margin:0 0 10px;color:#555">Links, HTML, shouting capitals and repeated punctuation are fixed for you. Promotions, phone numbers and filler phrases are left for you to rewrite, because only you know what to say instead.</p>
      <div class="code-out" id="bdClean" style="display:block;margin-top:0;white-space:pre-wrap;word-break:normal;overflow-wrap:anywhere;max-height:360px;overflow:auto"></div>
      <div class="actions"><button class="btn dark" id="bdCopy" type="button">Copy Cleaned Text</button><span class="toast" id="toast">Copied!</span></div>
    </div>
  </section>''',
        js=STOP_JS + BASEJS + r'''
  var MODES = {
    d: {limit: 750, first: 250, head: 'Your Description', prev: 'What People See First', what: 'description'},
    p: {limit: 1500, first: 100, head: 'Your Post', prev: 'What Shows in the Preview', what: 'post'}
  };
  var mode = 'd', saved = {d: $('bdText').value, p: ''' + json.dumps(BD_POST) + r'''};
  var URL_RE = /\b(?:https?:\/\/|www\.)[^\s<>()]+|\b[a-z0-9][a-z0-9-]*(?:\.[a-z0-9-]+)*\.(?:com|in|net|org|co|io|info|biz|us|uk|ca|au|shop|store|online|site|app)(?:\/[^\s<>()]*)?(?=[\s.,!?;:)]|$)/gi;
  var HTML_RE = /<\/?[a-z][a-z0-9]*(?:\s[^<>]*)?>/gi;
  var EMAIL_RE = /[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}/gi;
  var PHONE_RE = /(?:\+?\d[\d\s().-]{6,}\d)/g;
  var PROMO_RE = /\b\d+\s?%\s?(?:off|discount)\b|\b(?:flat|upto|up to)\s+\d+\s?%|\bon sale\b|\bsale\b|\bdiscounts?\b|\bcoupons?\b|\bpromo(?: code)?\b|\blimited (?:time|period) offer\b|\bspecial offer\b|\bbuy \w+ get\b|\bbest price\b|\bcheapest\b|(?:₹|\brs\.?|\binr\b|\$|£|€)\s?\d[\d,.]*(?:\s?\/\s?\w+)?/gi;
  var AI_RE = /\bnestled\b|\blook no further\b|\bin the heart of\b|\bone stop (?:shop|solution|destination)\b|\bunparalleled\b|\belevate\b|\bstate of the art\b|\bsecond to none\b|\btrusted partner\b|\bcutting edge\b|\bseamless(?:ly)?\b|\bworld class\b|\btop notch\b|\bwe pride ourselves\b|\btailored to your (?:unique )?needs\b|\bwhether you(?:'|’)re\b|\bembark\b|\bdelve\b|\bboasts?\b|\btapestry\b|\bunlock\b|\bbespoke\b/gi;
  var TRUST_RE = /\b(?:since \d{4}|founded|established|est\.? \d{4}|\d+\+? years?|years of|experience[d]?|certified|licensed|qualified|registered|award)\b/i;
  var CTA_RE = /\b(?:book|call|visit|order|shop|buy|register|sign up|learn more|reserve|enquire|inquire|get in touch|message|whatsapp|come in|drop by|join)\b/i;
  var EMO_RE = /\p{Extended_Pictographic}/gu;

  function uniq(a){ var s = {}, o = []; a.forEach(function(x){ var k = x.toLowerCase().trim(); if (k && !s[k]) { s[k] = 1; o.push(x.trim()); } }); return o; }
  function list(a, n){ a = uniq(a); return a.slice(0, n || 4).map(function(x){ return '"' + x + '"'; }).join(', ') + (a.length > (n || 4) ? ' and ' + (a.length - (n || 4)) + ' more' : ''); }
  function phones(t){ return (t.replace(URL_RE, ' ').match(PHONE_RE) || []).filter(function(p){ var d = p.replace(/\D/g, ''); return d.length >= 8 && !/^(19|20)\d\d$/.test(d); }); }
  var SHOUT = {OFF:1, NOW:1, NEW:1, BIG:1, HOT:1, WOW:1, YES:1, ALL:1, GET:1, BUY:1, TOP:1, THE:1, FOR:1, OUR:1, YOU:1, AND:1};
  function caps(t){
    var out = [], re = /\b[A-Z][A-Z']+(?:\s+[A-Z][A-Z']+)*\b/g, m;
    while ((m = re.exec(t))) {
      var w = m[0].split(/\s+/);
      if (w.length >= 2 || m[0].replace(/'/g, '').length >= 4 || SHOUT[m[0]]) out.push(m[0]);
    }
    return out;
  }
  function tcase(s){ return s.toLowerCase().replace(/(^|\s)(\p{L})/gu, function(a, b, c){ return b + c.toUpperCase(); }); }
  function count(t, w){ if (!w) return 0; var re = new RegExp('(^|[^\\p{L}\\p{N}])' + w.replace(/[.*+?^${}()|[\]\\]/g, '\\$&').replace(/\s+/g, '\\s+') + '(?=$|[^\\p{L}\\p{N}])', 'giu'); return (t.match(re) || []).length; }
  function has(t, w){ return count(t, w) > 0; }

  function clean(t){
    var mails = [], s = t.replace(HTML_RE, ' ');
    s = s.replace(EMAIL_RE, function(m){ mails.push(m); return '\u0000' + (mails.length - 1) + '\u0000'; });
    s = s.replace(/(?:,?\s*\b(?:or|and)\s+)?\b(?:visit|see|check out|go to|book online at|book at|order online at|order at|find us at|log on to)\s+(?:us\s+)?(?:at\s+|on\s+)?(?=(?:https?:\/\/|www\.))/gi, ' ');
    s = s.replace(URL_RE, '');
    s = s.replace(/\u0000(\d+)\u0000/g, function(a, i){ return mails[+i]; });
    s = s.replace(/\b(?:or|and)\s+(?=[.,!?]|$)/gim, '');
    caps(s).forEach(function(c){ s = s.split(c).join(tcase(c)); });
    s = s.replace(/([!?])\1+/g, '$1').replace(/\.{4,}/g, '...').replace(/[ \t]+/g, ' ').replace(/ +([.,!?;:])/g, '$1');
    s = s.replace(/([.!?])\s*[.,]+/g, '$1').replace(/,\s*([.!?])/g, '$1');
    s = s.replace(/(^|[.!?]\s+)(?:or|and)\s+(\p{L})/gmu, function(m, a, c){ return a + c.toUpperCase(); });
    s = s.replace(/(^|[.!?]\s+)(\p{Ll})/gmu, function(m, a, c){ return a + c.toUpperCase(); });
    s = s.replace(/^[ \t]+|[ \t]+$/gm, '').replace(/\n{3,}/g, '\n\n').trim();
    return s;
  }

  function item(st, txt, sub){ return {st: st, txt: txt, sub: sub || ''}; }
  var cleaned = '';

  function run(){
    var M = MODES[mode], t = $('bdText').value, len = t.length, name = $('bdName').value.trim(), city = $('bdCity').value.trim();
    var items = [];
    $('bdS1').textContent = fmtN(len) + ' / ' + fmtN(M.limit);
    $('bdS2').textContent = fmtN(M.limit - len);
    if (!t.trim()) {
      $('bdS3').textContent = '0'; $('bdPrev').innerHTML = ''; $('bdList').innerHTML = ''; $('bdClean').textContent = ''; cleaned = '';
      return say('bdNote', '', 'Paste your ' + M.what + ' to check it.');
    }
    // limit
    if (len > M.limit) items.push(item('bad', 'Too long by ' + fmtN(len - M.limit) + ' characters', mode === 'd' ? 'Google allows up to 750 characters in the description. Cut the part shown in red.' : 'The post box stops at 1,500 characters. Cut the part shown in red.'));
    else items.push(item('ok', 'Length is fine', fmtN(len) + ' of ' + fmtN(M.limit) + ' characters used.' + (mode === 'd' && len < 250 ? ' You have room to say more about your services, area and experience.' : '')));
    // links and html
    var urls = t.replace(EMAIL_RE, ' ').match(URL_RE) || [], tags = t.match(HTML_RE) || [];
    if (mode === 'd') {
      if (urls.length) items.push(item('bad', 'Contains a link', 'Google allows no links of any type in the description: ' + list(urls) + '. Your website already has its own field.'));
      if (tags.length) items.push(item('bad', 'Contains HTML code', 'Google says not to include HTML in the description: ' + list(tags) + '.'));
    } else {
      if (urls.length) items.push(item('tip', 'Link in the text', list(urls) + '. Put the link on the post button instead, such as Book, Order online or Learn more, so people can tap it.'));
      if (tags.length) items.push(item('warn', 'Contains HTML code', 'Posts show plain text, so ' + list(tags) + ' will appear as it is. Remove it.'));
    }
    // contact details
    var ph = phones(t), em = t.match(EMAIL_RE) || [];
    if (mode === 'p' && ph.length) items.push(item('warn', 'Phone number in the post', list(ph) + '. Google may remove posts with contact details it cannot verify. Add a Call now button instead, which uses your verified profile number.'));
    if (mode === 'p' && em.length) items.push(item('warn', 'Email in the post', list(em) + '. Google may remove posts with unverified contact details. Use a button instead.'));
    if (mode === 'd' && (ph.length || em.length)) items.push(item('tip', 'Contact details in the text', list(ph.concat(em)) + '. Your phone and website already show on your profile, so these characters are better spent on your services.'));
    // promotions
    var pr = t.match(PROMO_RE) || [];
    if (mode === 'd' && pr.length) items.push(item('warn', 'Prices or promotions', list(pr) + '. Google says the description must not focus on prices, sales or special offers. Share deals in an Offer post instead.'));
    // caps, punctuation, emoji
    var cp = caps(t), rp = t.match(/([!?])\1+|\.{4,}/g) || [], emo = t.match(EMO_RE) || [];
    if (cp.length) items.push(item('warn', 'Shouting capitals', list(cp) + '. Write words in normal case. Google treats gimmicky text as low quality.'));
    if (rp.length) items.push(item('warn', 'Repeated punctuation', list(rp) + '. One mark is enough. Google asks you to avoid extra characters.'));
    if (emo.length > (mode === 'd' ? 0 : 3)) items.push(item(mode === 'd' ? 'tip' : 'warn', 'Emoji', fmtN(emo.length) + ' found. ' + (mode === 'd' ? 'Keep the description plain and factual. Emoji can read as gimmicky.' : 'One or two is plenty. More can look like spam.')));
    // stuffing
    var wordsAll = (t.toLowerCase().match(/[\p{L}\p{N}']+/gu) || []), wc = wordsAll.length, freq = {};
    var nameW = {}; name.toLowerCase().split(/[^\p{L}\p{N}]+/u).forEach(function(w){ if (w) nameW[w] = 1; });
    wordsAll.forEach(function(w){ if (w.length >= 3 && !STOP.has(w) && !nameW[w] && !/^\d+$/.test(w)) freq[w] = (freq[w] || 0) + 1; });
    var stuffed = Object.keys(freq).filter(function(w){ return freq[w] >= 5 && freq[w] / wc >= 0.04; });
    if (stuffed.length) items.push(item('warn', 'Repeated keyword', stuffed.map(function(w){ return '"' + w + '" ' + freq[w] + ' times'; }).join(', ') + '. Say it once or twice and describe the service instead. Stuffed text reads badly to people and to Google.'));
    var cc = count(t, city); if (city && cc > 3) items.push(item('warn', 'Area named ' + cc + ' times', 'Your address already tells Google where you are. Once or twice is enough.'));
    var nc = count(t, name); if (name && nc > 2) items.push(item('warn', 'Business name used ' + nc + ' times', 'Your name already shows at the top of your profile. Once is enough.'));
    // AI filler
    var ai = t.match(AI_RE) || [];
    if (ai.length) items.push(item('tip', 'AI sounding filler', list(ai, 5) + '. These phrases appear in countless AI written profiles and say nothing about you. Replace them with a real fact.'));
    // coverage
    if (mode === 'd') {
      var svc = $('bdSvc').value.split(/[,\n]/).map(function(x){ return x.trim(); }).filter(Boolean);
      var first = t.slice(0, M.first);
      if (svc.length) {
        var got = svc.filter(function(s){ return has(t, s); });
        items.push(got.length ? item('ok', 'Mentions your services', got.length + ' of ' + svc.length + ' listed services: ' + list(got, 6) + '.') : item('warn', 'No main service mentioned', 'Say plainly what you do, for example ' + list(svc, 3) + '.'));
        if (got.length && !svc.some(function(s){ return has(first, s); })) items.push(item('tip', 'Services come late', 'None of your main services appear in the first 250 characters. Lead with what you do.'));
      }
      if (city) items.push(cc ? item('ok', 'Mentions your area', '"' + city + '" appears ' + cc + ' time' + (cc === 1 ? '' : 's') + '.') : item('tip', 'Area not mentioned', 'Name the city or neighbourhood you serve once, so the text reads naturally to local searchers.'));
      items.push(TRUST_RE.test(t) ? item('ok', 'Shows experience', 'Your history or qualifications are in there. Google suggests sharing your mission and history.') : item('tip', 'Add your history', 'Add a fact like when you started, years of experience or a qualification. Google suggests the description cover your history.'));
    } else {
      if (!CTA_RE.test(t)) items.push(item('tip', 'No clear next step', 'Tell people what to do, such as book, call or visit, and add the matching button.'));
      else items.push(item('ok', 'Has a next step', 'Pair it with the matching post button.'));
    }
    // render
    var bad = items.filter(function(x){ return x.st === 'bad'; }).length, warn = items.filter(function(x){ return x.st === 'warn'; }).length;
    $('bdS3').textContent = fmtN(bad + warn);
    var order = {bad: 0, warn: 1, tip: 2, ok: 3}, lab = {bad: 'Fix', warn: 'Check', tip: 'Tip', ok: 'Good'};
    items.sort(function(a, b){ return order[a.st] - order[b.st]; });
    $('bdList').innerHTML = items.map(function(x){ return '<li><b class="t ' + x.st + '">' + lab[x.st] + '</b>' + esc(x.txt) + (x.sub ? '<small>' + esc(x.sub) + '</small>' : '') + '</li>'; }).join('');
    var a = t.slice(0, Math.min(M.first, len)), b = t.slice(a.length, Math.min(M.limit, len)), x = t.slice(Math.max(M.limit, a.length));
    $('bdPrev').innerHTML = '<span class="v">' + esc(a) + '</span>' + (b ? '<span class="m">' + esc(b) + '</span>' : '') + (x ? '<span class="x">' + esc(x) + '</span>' : '');
    if (bad) say('bdNote', 'bad', '<strong>' + bad + ' problem' + (bad === 1 ? '' : 's') + ' Google may reject.</strong> Fix the red items first, then the amber ones.');
    else if (warn) say('bdNote', 'warn', '<strong>Nothing breaks the rules outright</strong>, but ' + warn + ' item' + (warn === 1 ? '' : 's') + ' could get the text rejected or make it read badly.');
    else say('bdNote', 'ok', 'Your ' + M.what + ' follows Google\'s rules. The green part below is what people see before the text is cut off.');
    cleaned = clean(t);
    $('bdClean').textContent = cleaned;
  }

  document.querySelectorAll('#bdTabs button').forEach(function(btn){
    btn.addEventListener('click', function(){
      var m = btn.getAttribute('data-m'); if (m === mode) return;
      saved[mode] = $('bdText').value; mode = m;
      document.querySelectorAll('#bdTabs button').forEach(function(x){ x.classList.toggle('on', x === btn); });
      $('bdText').value = saved[mode]; $('bdHead').textContent = MODES[mode].head; $('bdPrevH').textContent = MODES[mode].prev;
      $('bdSvcWrap').style.display = mode === 'd' ? '' : 'none';
      run();
    });
  });
  ['bdText', 'bdName', 'bdCity', 'bdSvc'].forEach(function(i){ $(i).addEventListener('input', run); });
  $('bdClear').onclick = function(){ $('bdText').value = ''; run(); $('bdText').focus(); };
  $('bdCopy').onclick = function(){ if (cleaned) copyText(cleaned, 'toast'); };
  window.__bd = {clean: clean, caps: caps, phones: phones};
  run();
''',
        content=f'''
    <h2>What Is the Google Business Profile Description?</h2>
    <p>Your business description is the short text in the <strong>From the business</strong> section of your Google Business Profile. It tells people what you do, who you serve and why they should pick you. Google allows up to <strong>750 characters</strong>, and it reviews every edit before it goes live.</p>
    <p>Most counters only tell you how long your text is. This checker also reads it against <a href="https://support.google.com/business/answer/3038177?hl=en" {EXT}>Google's guidelines for representing your business</a>, so you can fix links, promotions and gimmicky text before Google rejects the edit. It works for post updates too, which you probably write every week.</p>

    <h2>How to Use the Description Checker</h2>
    <ol>
      <li><strong>Pick a mode.</strong> Choose Business Description or Post Update at the top.</li>
      <li><strong>Paste your text.</strong> Copy it from your profile, from a draft, or from the AI suggestion Google offers in Business Profile.</li>
      <li><strong>Add your name, area and main services</strong> if you like. The checker uses them to spot repeated keywords and to see if you explain what you do.</li>
      <li><strong>Read the checks.</strong> Red items break Google's rules, amber items may get the text rejected or read badly, and blue items are tips.</li>
      <li><strong>Copy the cleaned text,</strong> rewrite anything still flagged, and paste it back into your profile.</li>
    </ol>

    <h2>Google's Rules the Checker Looks For</h2>
    <div style="overflow-x:auto"><table class="lim">
      {th('Rule', 'Description', 'Post update')}
      <tbody>
        <tr><td>Length</td><td>Up to 750 characters</td><td>The post box takes up to 1,500 characters</td></tr>
        <tr><td>Links and HTML</td><td>Not allowed at all</td><td>Use the post button for links</td></tr>
        <tr><td>Prices, sales and offers</td><td>Must not be the focus</td><td>Fine, or use an Offer post</td></tr>
        <tr><td>Phone numbers and emails</td><td>Not needed, they show on your profile</td><td>May be removed if Google cannot verify them, so use the Call now button</td></tr>
        <tr><td>Capitals, extra punctuation, emoji</td><td>Seen as gimmicky, low quality text</td><td>Keep it professional and readable</td></tr>
        <tr><td>Repeated keywords and city names</td><td>Reads as stuffing</td><td>Reads as spam</td></tr>
      </tbody>
    </table></div>
    <p>The 750 character limit and the ban on links and HTML come from Google's help page on <a href="https://support.google.com/business/answer/3039617?hl=en" {EXT}>editing your Business Profile</a>. The checker counts characters the way your browser's text box does, so an emoji may count as 2.</p>

    <h2>Tips for a Description That Works</h2>
    <ul>
      <li><strong>Lead with what you do and where.</strong> Descriptions are often cut off after about 250 characters, so put your main services and area first. The green part of the preview shows that opening.</li>
      <li><strong>Add real facts.</strong> When you started, how many customers you serve, your qualifications, your hours for working families. Facts beat adjectives.</li>
      <li><strong>Cut the AI filler.</strong> Phrases like "nestled in the heart of" or "one stop shop" appear in thousands of profiles. Google's own AI suggestion should be reviewed too, as Google itself advises.</li>
      <li><strong>Keep deals for posts.</strong> Put offers in an Offer post, where they belong, and keep the description timeless.</li>
      <li><strong>Write posts with one clear next step</strong> and add the matching button, such as Book or Call now.</li>
      <li><strong>Your text stays private.</strong> Everything runs in your browser. Nothing you paste is uploaded or saved.</li>
    </ul>

    <h2>Keep Improving Your Profile</h2>
    <p>A clear description is one part of a strong profile. See every other section in our <a href="{B}google-my-business-profile-complete-guide-beginners/">Google Business Profile guide for beginners</a>, learn what moves your position in <a href="{B}how-to-rank-higher-on-google-maps-2026/">how to rank higher on Google Maps</a>, and turn happy customers into ratings with <a href="{B}how-to-get-more-google-reviews/">how to get more Google reviews</a>. Then make sure your name, address and phone match everywhere with the <a href="{T}nap-consistency-checker/">NAP Consistency Checker</a>, or scan other AI written text with the <a href="{CWT}ai-words-checker/">AI Words Checker</a>.</p>
''',
        faqs=[
            ("What is the character limit for a Google Business Profile description?", "750 characters, including spaces and line breaks. Google's help page says not to exceed 750 characters in the description field. Only the first part shows before the text is cut off, so put your most important details early."),
            ("Can I put my website link in my Google Business description?", "No. Google allows no links of any type in the description, and no HTML. Add your website in the website field of your profile instead, and use the button on posts for other links."),
            ("Why was my Google Business description rejected?", "Common reasons are a link, prices or sale offers, words in all capitals, repeated punctuation or emoji, keyword stuffing, or content that has nothing to do with your business. Run your text through this checker, fix the red and amber items, and submit it again."),
            ("Can I use AI to write my description?", "Yes. Google even offers an AI suggestion inside Business Profile, but it says you should review it for accuracy. Check that every fact is true, remove filler phrases, and make sure it follows the rules above."),
        ],
        related=[("Google Business Profile Complete Guide for Beginners", "google-my-business-profile-complete-guide-beginners"), ("How to Rank Higher on Google Maps in 2026", "how-to-rank-higher-on-google-maps-2026"),
                 ("How to Get More Google Reviews", "how-to-get-more-google-reviews"), ("NAP Consistency: The Hidden Local SEO Ranking Factor", "nap-consistency-hidden-local-seo-ranking-factor")],
    ))

    for t in TOOLS[_n:]:
        t['cat'] = 'local-seo-tools'; t['updated'] = '2026-12-08'
