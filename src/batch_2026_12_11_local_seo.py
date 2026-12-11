"""Batch 36 (2026-12-11): Local SEO Tools, sixth tool (Review Request Generator).
Search demand: "review request template", "google review request sms template" and "how to ask for google reviews"
are served by Whitespark, BrightLocal, Birdeye, Synup, Broadly, Textline, Text Request, Mailmodo and Grade.us, so the
need is well established. Those pages are static template lists. None personalises a whole customer list, builds one
tap send links, counts SMS parts or checks the message against Google's review policy.
Value test: Google's own "Get more reviews" button gives a link and QR code, so this tool does not rebuild the link.
It does the next job: turns that link into a ready message per customer for SMS, WhatsApp or email, with wa.me, sms:
and mailto: links, a CSV export, SMS encoding and part count, and a live check for incentives, review gating and
5 star asks. Nothing is uploaded and no AI is used.
Facts checked 2026-12-11:
- Maps user contributed content policy (support.google.com/contributionpolicy/answer/7400114): merchants may not
  "offer incentives such as payment, discounts, free goods and/or services"; may not "discourage or prohibit negative
  reviews, or selectively solicit positive reviews from customers"; may not request staff to solicit a set number of
  reviews; employees reviewing is a conflict of interest. Asking for genuine reviews without incentives is allowed.
- Tips to get more Google reviews (support.google.com/business/answer/7035772): remind customers to leave reviews via a
  Google link or QR code; customers must be signed in to a Google Account; incentives strictly prohibited; a mix of
  positive and negative feedback feels more trustworthy.
- Create a Google link or QR code to request reviews (support.google.com/business/answer/16816815): Business Profile,
  Read reviews, Get more reviews, Copy link or save QR code; QR codes only on a computer browser; share in receipts,
  thank you emails, chats, WhatsApp, email.
- Twilio SMS character limit glossary: GSM-7 160 per single SMS, 153 per segment when split; UCS-2 (any emoji or
  non GSM character) 70 single, 67 per segment; GSM extension characters count as two (GSM 03.38: ^ { } \\ [ ~ ] | and the euro sign).
- WhatsApp click to chat: wa.me/<full international number, no plus, zeros, brackets or dashes>?text=<URL encoded>."""
from batch_2026_11_07_developer_tools import F, BASEJS, th

T = 'https://brandella.in/tools/local-seo-tools/'
B = 'https://brandella.in/'
EXT = 'target="_blank" rel="noopener"'

RQ_LIST = 'Ananya Sharma, 98220 12345\nRahul Verma, rahul.verma@example.com\nPriya Nair, +91 99300 55511\nKabir'


def SB(i, l):
    return f'<div class="stat-box"><b id="{i}">0</b><span>{l}</span></div>'


def add(TOOLS, STOP_JS):
    _n = len(TOOLS)

    TOOLS.append(dict(
        slug='review-request-generator', short='RQ', name='Review Request Generator',
        card='Turn your Google review link into personal SMS, WhatsApp and email requests for every customer, checked against Google\'s review rules.',
        title='Review Request Generator: SMS, WhatsApp and Email',
        desc='Free review request generator. Paste your Google review link and customer list to get personal SMS, WhatsApp and email asks with one tap send links.',
        h1='Review Request Generator',
        lead='Paste the review link from your Google Business Profile and a list of today\'s customers. You get a personal review request for each one by SMS, WhatsApp or email, with a send link for every customer, an SMS part count and a check against Google\'s review rules.',
        tool='''<style>
.rql{list-style:none;margin:0 0 6px;padding:0}
.rql li{padding:8px 0;border-bottom:1px solid #eee;font-size:14px}
.rql li:last-child{border-bottom:0}
.rql b.t{display:inline-block;min-width:58px;font-size:11.5px;font-weight:800;padding:2px 7px;border-radius:5px;margin-right:6px;text-align:center}
.rql b.ok{background:#e3f4d6;color:#2f6b0c}.rql b.warn{background:#fff0cf;color:#8a5a00}.rql b.bad{background:#fbd9d4;color:#a3261a}.rql b.tip{background:#e6eefc;color:#22468f}
.rql small{display:block;color:#555;margin:3px 0 0 70px;overflow-wrap:anywhere}
.rqt td{vertical-align:top;font-size:13.5px}
.rqt td.m{white-space:pre-wrap;overflow-wrap:anywhere;min-width:220px;color:#333}
.rqt td.c{overflow-wrap:anywhere}
.rqt a.btn,.rqt button.btn{padding:5px 12px;font-size:12.5px;margin:0 4px 4px 0;text-decoration:none;display:inline-block}
.rqph{font-size:12.5px;color:#555;margin:-6px 0 12px}
</style>
  <section class="tool" aria-label="Review request generator">
    <div class="card" style="min-width:0">
      <h2>Your Details</h2>
      <div class="row2">
        ''' + F('rqBiz', 'Business name', 'Spice Route Kitchen') + '''
        ''' + F('rqType', 'Type of business', 'restaurant', tag='select', opts=[('restaurant', 'Restaurant or cafe'), ('clinic', 'Clinic or healthcare'), ('hotel', 'Hotel or homestay'), ('shop', 'Shop or showroom'), ('online', 'Online store'), ('salon', 'Salon or spa'), ('service', 'Service business'), ('other', 'Other')]) + '''
      </div>
      ''' + F('rqLink', 'Your Google review link', 'https://g.page/r/CbA1x2Y3z4AbEBM/review', em='from Get more reviews on your profile', extra=' inputmode="url"') + '''
      <div class="row2">
        ''' + F('rqSender', 'Sign off as', 'Meera', em='your name') + '''
        ''' + F('rqCC', 'Country code for phones', '91', em='used when a number has no +', extra=' inputmode="numeric" maxlength="4"') + '''
      </div>
      ''' + F('rqList', 'Customers, one per line', RQ_LIST, tag='textarea', em='name, then phone or email', extra=' style="min-height:130px;font-size:14px"') + '''
    </div>
    <div class="card" style="min-width:0">
      <h2>Your Message</h2>
      <div class="tabs" id="rqTabs" role="tablist"><button type="button" data-c="sms" class="on">SMS</button><button type="button" data-c="wa">WhatsApp</button><button type="button" data-c="email">Email</button></div>
      <div class="row2">
        ''' + F('rqTone', 'Tone', 'warm', tag='select', opts=[('warm', 'Warm and friendly'), ('short', 'Short and simple'), ('pro', 'Professional')]) + '''
        ''' + F('rqVer', 'Wording', '0', tag='select', opts=[('0', 'Version 1'), ('1', 'Version 2'), ('2', 'Version 3')]) + '''
      </div>
      <div id="rqSubWrap">''' + F('rqSub', 'Email subject', '') + '''</div>
      ''' + F('rqMsg', 'Message template, edit freely', '', tag='textarea', extra=' style="min-height:170px;font-size:14px" spellcheck="true"') + '''
      <p class="rqph">Placeholders: <code>{name}</code> <code>{business}</code> <code>{link}</code> <code>{sender}</code> are filled in for each customer.</p>
      <div class="stats">''' + SB('rqS1', 'Characters') + SB('rqS2', 'SMS parts') + SB('rqS3', 'Customers') + '''</div>
      <div class="actions"><button class="btn dark" id="rqCopy" type="button">Copy First Message</button><button class="btn" id="rqReset" type="button">Reset Wording</button><span class="toast" id="toast">Copied!</span></div>
    </div>
    <div class="card full" style="min-width:0">
      <h2>Message Check</h2>
      <div class="kw-result" id="rqNote"></div>
      <ul class="rql" id="rqChk"></ul>
    </div>
    <div class="card full" style="min-width:0">
      <h2>Ready to Send</h2>
      <div style="overflow-x:auto"><table class="rtable rqt"><thead><tr><th>Customer</th><th>Contact</th><th>Message</th><th>Send</th></tr></thead><tbody id="rqRows"></tbody></table></div>
      <div class="actions"><button class="btn dark" id="rqCsv" type="button">Download CSV</button><button class="btn" id="rqAll" type="button">Copy All Messages</button></div>
    </div>
  </section>''',
        js=STOP_JS + BASEJS + r'''
  var NOUN = {restaurant:'visit', clinic:'visit', hotel:'stay', shop:'visit', online:'order', salon:'appointment', service:'experience with us', other:'visit'};
  var TPL = {
    sms: {
      warm: [
        'Hi {name}, thanks for choosing {business}! Would you leave us an honest Google review? {link} Thanks, {sender}',
        'Hi {name}, lovely to see you at {business}! Could you review your {noun} on Google? It helps a lot: {link}',
        'Hi {name}, thanks for your {noun} with {business}! How did we do? Tell us on Google: {link} {sender}'
      ],
      short: [
        'Hi {name}, thanks for choosing {business}! Would you leave us a quick Google review? {link}',
        'Hi {name}, how was your {noun} at {business}? Review us on Google: {link} Thanks!',
        '{business}: Hi {name}, we would love your honest Google review: {link} Thank you!'
      ],
      pro: [
        'Hello {name}, thank you for choosing {business}. We would appreciate an honest Google review: {link} Regards, {sender}',
        'Hello {name}, thank you for your {noun} with {business}. Your feedback helps us improve: {link} Regards, {sender}',
        'Dear {name}, thank you for choosing {business}. Please share your experience in a Google review: {link} {sender}'
      ]
    },
    wa: {
      warm: [
        'Hi {name}, thank you so much for choosing {business} today!\n\nIf you have a minute, we would really value an honest review on Google. It helps other people find us and helps us keep improving.\n\n{link}\n\nThanks again,\n{sender}',
        'Hi {name}, it was lovely having you at {business}.\n\nCould you tell others about your {noun} in a quick Google review? Every review means a lot to a local business like ours.\n\n{link}\n\n{sender}',
        'Hi {name}, thanks for your {noun} with {business}!\n\nHow did we do? We read every review, good or bad, so your honest words help a lot:\n{link}\n\nThank you,\n{sender}'
      ],
      short: [
        'Hi {name}, thanks for choosing {business}! Would you leave us a quick Google review?\n{link}',
        'Hi {name}, how was your {noun} at {business}? You can review us on Google here:\n{link}\nThanks!',
        'Hi {name}, we would love your honest Google review of {business}:\n{link}\nThank you, {sender}'
      ],
      pro: [
        'Hello {name},\n\nThank you for choosing {business}. We would appreciate your honest feedback in a Google review:\n{link}\n\nKind regards,\n{sender}',
        'Hello {name},\n\nThank you for your recent {noun} with {business}. Your feedback helps us improve and helps others choose with confidence.\n\nYou can leave a review here:\n{link}\n\nRegards,\n{sender}',
        'Dear {name},\n\nThank you for choosing {business}. If you have a moment, please share your experience in a short Google review:\n{link}\n\nWith thanks,\n{sender}, {business}'
      ]
    },
    email: {
      warm: [
        'Hi {name},\n\nThank you for choosing {business}! We hope you enjoyed your {noun}.\n\nWould you spare a minute to leave an honest review on Google? Reviews help other people find us, and we read every one to keep getting better.\n\nLeave your review here:\n{link}\n\nYou just need to be signed in to your Google account.\n\nThanks so much,\n{sender}\n{business}',
        'Hi {name},\n\nIt was lovely to have you with us at {business}.\n\nWe are a local business, so every Google review makes a real difference. If you have a moment, we would love to hear how your {noun} went, good or bad.\n\n{link}\n\nThank you,\n{sender}\n{business}',
        'Hi {name},\n\nHow did we do?\n\nYour honest feedback helps us improve and helps others decide if {business} is right for them. It only takes a moment to leave a Google review:\n\n{link}\n\nThanks for being our customer,\n{sender}'
      ],
      short: [
        'Hi {name},\n\nThanks for choosing {business}! Would you leave us a quick Google review?\n\n{link}\n\nThank you,\n{sender}',
        'Hi {name},\n\nHow was your {noun}? Tell us in a Google review:\n{link}\n\nThanks,\n{sender}, {business}',
        'Hi {name},\n\nWe would love your honest Google review of {business}:\n{link}\n\nThank you!\n{sender}'
      ],
      pro: [
        'Dear {name},\n\nThank you for choosing {business}.\n\nWe would be grateful if you could share your honest feedback in a Google review. Your comments help us improve our service and help other customers make informed choices.\n\nLeave a review:\n{link}\n\nKind regards,\n{sender}\n{business}',
        'Hello {name},\n\nThank you for your recent {noun} with {business}.\n\nWe value your opinion and would appreciate a short review on Google. Please note you need to be signed in to a Google account to post it.\n\n{link}\n\nRegards,\n{sender}\n{business}',
        'Dear {name},\n\nThank you for your trust in {business}. If you have a moment, we would appreciate a brief Google review describing your experience.\n\n{link}\n\nWith thanks,\n{sender}\n{business}'
      ]
    }
  };
  var SUBJ = {warm: ['How was your {noun} at {business}?', 'A quick favour from {business}', 'How did we do, {name}?'],
    short: ['Quick review for {business}?', 'How was your {noun}?', 'Your review of {business}'],
    pro: ['Your feedback on {business}', 'Share your experience with {business}', 'Thank you from {business}']};

  var ch = 'sms', edited = false, people = [];
  var GSM = '@£$¥èéùìòÇ\nØø\rÅåΔ_ΦΓΛΩΠΨΣΘΞÆæßÉ !"#¤%&\'()*+,-./0123456789:;<=>?¡ABCDEFGHIJKLMNOPQRSTUVWXYZÄÖÑÜ§¿abcdefghijklmnopqrstuvwxyzäöñüà';
  var GSMX = '^{}\\[~]|€\f';
  function smsInfo(s){
    var units = 0, uni = false, n = 0;
    for (var ch2 of s) { n++; if (GSM.indexOf(ch2) >= 0) units++; else if (GSMX.indexOf(ch2) >= 0) units += 2; else uni = true; }
    if (uni) { var u = s.length; return {enc: 'Unicode', len: u, parts: u <= 70 ? 1 : Math.ceil(u / 67)}; }
    return {enc: 'GSM', len: units, parts: units <= 160 ? 1 : Math.ceil(units / 153)};
  }

  function tplFor(){
    var v = +$('rqVer').value, tone = $('rqTone').value, noun = NOUN[$('rqType').value];
    return {msg: TPL[ch][tone][v].replace(/\{noun\}/g, noun), sub: SUBJ[tone][v].replace(/\{noun\}/g, noun)};
  }
  function setTpl(){ var t = tplFor(); $('rqMsg').value = t.msg; $('rqSub').value = t.sub; edited = false; }

  function parseList(){
    var cc = $('rqCC').value.replace(/\D/g, ''), seen = {}, out = [], dup = 0;
    $('rqList').value.split(/\n/).forEach(function(line){
      line = line.trim(); if (!line) return;
      var em = line.match(/[^\s,;<>]+@[^\s,;<>]+\.[a-z]{2,}/i), ph = line.match(/(?:\+|00)?\d[\d\s().]{5,}\d/);
      var name = line.replace(em ? em[0] : '\u0000', '').replace(ph ? ph[0] : '\u0000', '').replace(/[,;|\t<>]+/g, ' ').replace(/\s+/g, ' ').trim();
      var p = {name: name, first: name.split(' ')[0] || '', email: em ? em[0] : '', phone: '', wa: '', bad: ''};
      if (ph) {
        var raw = ph[0], intl = /^(\+|00)/.test(raw), d = raw.replace(/\D/g, '');
        if (/^00/.test(raw)) d = d.slice(2);
        if (!intl) { d = d.replace(/^0+/, ''); if (cc && !(d.length > 10 && d.indexOf(cc) === 0)) d = cc + d; }
        if (d.length < 8 || d.length > 15) p.bad = 'Number looks too ' + (d.length < 8 ? 'short' : 'long');
        else { p.wa = d; p.phone = '+' + d; }
      }
      var key = (p.email || p.wa || p.name).toLowerCase();
      if (seen[key]) { dup++; return; }
      seen[key] = 1; out.push(p);
    });
    out.dup = dup;
    return out;
  }

  function fill(t, p){
    var biz = $('rqBiz').value.trim(), sender = $('rqSender').value.trim(), link = $('rqLink').value.trim();
    var s = t;
    if (!p.first) s = s.replace(/^(Hi|Hello) \{name\},/m, '$1,').replace(/^Dear \{name\},/m, 'Hello,').replace(/, \{name\}\?/g, '?');
    s = s.replace(/\{name\}/g, p.first || 'there').replace(/\{business\}/g, biz || 'our business').replace(/\{link\}/g, link || '[your review link]');
    s = s.replace(/[ ,]*\{sender\}/g, function(m){ return sender ? m.replace('{sender}', sender) : ''; });
    return s.replace(/\n{3,}/g, '\n\n').replace(/[ \t]+\n/g, '\n').trim();
  }

  function sendLink(p, msg, sub){
    if (ch === 'email') return p.email ? 'mailto:' + p.email + '?subject=' + encodeURIComponent(sub) + '&body=' + encodeURIComponent(msg) : '';
    if (!p.wa) return '';
    if (ch === 'wa') return 'https://wa.me/' + p.wa + '?text=' + encodeURIComponent(msg);
    return 'sms:' + p.phone + '?body=' + encodeURIComponent(msg);
  }

  function item(st, txt, sub){ return {st: st, txt: txt, sub: sub || ''}; }
  function check(msgs){
    var t = $('rqMsg').value, s = $('rqSub').value, all = (ch === 'email' ? s + '\n' : '') + t, items = [];
    var link = $('rqLink').value.trim(), low = all.toLowerCase().replace(/feel free|free to|hassle free|stress free|free of|free time/g, ' ');
    var inc = low.match(/\b(discount|discounts|free|voucher|coupon|cashback|cash back|\d+\s?% off|percent off|gift|gifts|reward|rewards|prize|lucky draw|giveaway|contest|loyalty points|bonus points|in exchange|in return|complimentary)\b/g);
    if (inc) items.push(item('bad', 'Offers something for the review', 'Words like ' + qlist(inc) + ' look like an incentive. Google bans offering payment, discounts, free goods or services for reviews. Remove the offer, even if it is small.'));
    var gate = /\b(?:not happy|unhappy|not satisfied|dissatisfied|less than (?:5|five|happy|perfect)|anything (?:was )?(?:wrong|not right)|any (?:issues?|problems?|complaints?)|did ?n[o']t (?:enjoy|like|love))\b[^.\n]*\b(instead|rather than|first|before (?:you |leaving|posting|reviewing|writing))\b/i.test(all)
      || /\b(?:only|just)\s+(?:review|leave a review|rate)\b[^.\n]*\bif\b/i.test(all) || /\breview\b[^.\n]*\bonly if\b/i.test(all);
    if (gate) items.push(item('bad', 'Steers unhappy customers away from Google', 'Asking unhappy customers to contact you instead of reviewing is called review gating. Google bans discouraging negative reviews or asking only happy customers. Ask everyone the same way.'));
    else if (/\bif you (?:were |are |'re )?(?:happy|satisfied|pleased|delighted|loved|liked|enjoyed)\b/i.test(all)) items.push(item('warn', 'Asks only happy customers', '"If you enjoyed" or "if you were happy" sounds like you want only good reviews. Google bans selectively asking for positive reviews, so ask for an honest review instead.'));
    var five = all.match(/\b(?:5|five)[ ]?stars?\b|\b(?:positive|good|great|glowing|nice|excellent|5 star|five star) (?:review|rating|feedback)s?\b/gi);
    if (five) items.push(item('warn', 'Asks for a good rating', qlist(five) + '. Ask for an honest review, not a rating. Google says a mix of positive and negative feedback feels more trustworthy.'));
    if (!/\{link\}/.test(t) && !/https?:\/\//.test(t)) items.push(item('bad', 'No review link', 'Add ' + '{link}' + ' so customers can tap straight to your review form.'));
    else if (!link) items.push(item('bad', 'Review link is empty', 'Paste your link from Business Profile, Read reviews, then Get more reviews.'));
    else if (!/^https?:\/\/[^\s]+$/i.test(link)) items.push(item('warn', 'Link looks broken', 'It should start with https:// and have no spaces.'));
    else if (!/^https?:\/\/([a-z0-9-]+\.)*(g\.page|google\.[a-z.]+|goo\.gl|app\.goo\.gl)(\/|$)/i.test(link)) items.push(item('tip', 'Not a Google link', 'Fine if it is your own short link, but open it once to make sure it goes to your Google review form.'));
    else items.push(item('ok', 'Google review link added', 'Customers tap it and the review form opens. They must be signed in to a Google account to post.'));
    items.push(/\{name\}/.test(t) ? item('ok', 'Personal greeting', 'Each customer sees their own first name.') : item('tip', 'Add {name}', 'A message with the customer\'s name feels personal, not like a mass blast.'));
    if (!/\{business\}/.test(all) && $('rqBiz').value.trim() && all.toLowerCase().indexOf($('rqBiz').value.trim().toLowerCase()) < 0) items.push(item('warn', 'Business name missing', 'People ignore messages from numbers they do not recognise. Say who you are.'));
    var longest = msgs.reduce(function(a, b){ return b.length > a.length ? b : a; }, '');
    if (ch === 'sms') {
      var si = smsInfo(longest);
      if (si.enc === 'Unicode') items.push(item('warn', 'Uses Unicode', 'An emoji or special character switches SMS to Unicode, which fits only 70 characters per message instead of 160.'));
      items.push(si.parts > 2 ? item('warn', 'Long for an SMS', si.parts + ' parts. Each part may be billed on its own. Try Short and simple.') : si.parts === 2 ? item('tip', 'Sends as 2 SMS parts', 'It arrives as one message, but most senders bill 2 parts. Cut ' + (si.len - (si.enc === 'GSM' ? 160 : 70)) + ' characters to fit one.') : item('ok', 'Fits in one SMS', si.len + ' of ' + (si.enc === 'GSM' ? 160 : 70) + ' characters.'));
    } else if (ch === 'wa' && longest.length > 600) items.push(item('tip', 'Quite long for WhatsApp', 'Short chats get more replies. Aim for under 400 characters.'));
    if (ch === 'email' && !s.trim()) items.push(item('warn', 'No subject', 'Emails without a subject are often skipped or filtered.'));
    if (/\b(staff|employees?|team members?)\b[^.\n]*\breview\b/i.test(all)) items.push(item('tip', 'About staff reviews', 'Your own staff should not review your business. Google treats that as a conflict of interest.'));
    if ($('rqType').value === 'clinic' && /\b(treatment|procedure|surgery|diagnos\w*|therapy|prescri\w*|medicines?|teeth|tooth|root canal|scan|test results?)\b/i.test(all)) items.push(item('bad', 'May reveal health details', 'Messages can be seen by others on a shared phone. Keep them general and do not name the care they had.'));
    var cp = all.replace(/\{[a-z]+\}/g, '').match(/\b[A-Z]{4,}\b/g) || [], ex = all.match(/[!?]{2,}/g) || [];
    if (cp.length || ex.length) items.push(item('tip', 'Shouting', qlist(cp.concat(ex)) + '. Calm, normal text reads as more trustworthy.'));
    var miss = people.filter(function(p){ return ch === 'email' ? !p.email : !p.wa; }).length;
    if (people.length && miss) items.push(item('tip', miss + ' customer' + (miss === 1 ? ' has' : 's have') + ' no ' + (ch === 'email' ? 'email' : 'phone number'), 'Their message is still ready to copy, but there is no one tap send link.'));
    var bp = people.filter(function(p){ return p.bad; });
    if (bp.length) items.push(item('warn', 'Check ' + bp.length + ' phone number' + (bp.length === 1 ? '' : 's'), bp.map(function(p){ return (p.name || 'No name') + ': ' + p.bad; }).join('. ')));
    if (people.dup) items.push(item('tip', people.dup + ' duplicate' + (people.dup === 1 ? '' : 's') + ' removed', 'Ask each customer once. Repeated messages feel like spam.'));
    var order = {bad: 0, warn: 1, tip: 2, ok: 3}, lab = {bad: 'Fix', warn: 'Check', tip: 'Tip', ok: 'Good'};
    items.sort(function(a, b){ return order[a.st] - order[b.st]; });
    $('rqChk').innerHTML = items.map(function(x){ return '<li><b class="t ' + x.st + '">' + lab[x.st] + '</b>' + esc(x.txt) + (x.sub ? '<small>' + esc(x.sub) + '</small>' : '') + '</li>'; }).join('');
    var nb = items.filter(function(x){ return x.st === 'bad'; }).length, nw = items.filter(function(x){ return x.st === 'warn'; }).length;
    if (nb) say('rqNote', 'bad', '<strong>' + nb + ' problem' + (nb === 1 ? '' : 's') + ' to fix before you send.</strong> Requests that break Google\'s rules can get reviews removed.');
    else if (nw) say('rqNote', 'warn', '<strong>Almost ready.</strong> Look at the amber item' + (nw === 1 ? '' : 's') + ' below.');
    else say('rqNote', 'ok', '<strong>Ready to send.</strong> Your request asks for honest reviews, offers nothing in return and has a working link.');
  }
  function qlist(a){ var s = {}, o = []; a.forEach(function(x){ x = x.trim(); if (!s[x.toLowerCase()]) { s[x.toLowerCase()] = 1; o.push('"' + x + '"'); } }); return o.slice(0, 4).join(', '); }

  var rows = [];
  function run(){
    people = parseList();
    var t = $('rqMsg').value, sub = $('rqSub').value;
    var list = people.length ? people : [{name: '', first: '', email: '', phone: '', wa: ''}];
    rows = list.map(function(p){ var m = fill(t, p), sj = fill(sub, p); return {p: p, msg: m, sub: sj, link: sendLink(p, m, sj)}; });
    var msgs = rows.map(function(r){ return r.msg; });
    var first = msgs[0] || '', si = smsInfo(msgs.reduce(function(a, b){ return b.length > a.length ? b : a; }, ''));
    $('rqS1').textContent = fmtN([...first].length);
    $('rqS2').textContent = ch === 'sms' ? si.parts + (si.enc === 'Unicode' ? ' (Unicode)' : '') : 'n/a';
    $('rqS3').textContent = people.length;
    var lab = ch === 'email' ? 'Open Email' : ch === 'wa' ? 'Open WhatsApp' : 'Open SMS';
    $('rqRows').innerHTML = people.length ? rows.map(function(r, i){
      var p = r.p, contact = ch === 'email' ? (p.email || (p.phone ? p.phone + ' (no email)' : '')) : (p.phone || (p.email ? p.email + ' (no phone)' : '')) || (p.bad || 'None');
      return '<tr><td>' + esc(p.name || 'No name') + '</td><td class="c">' + esc(contact) + '</td><td class="m">' + esc((ch === 'email' ? 'Subject: ' + r.sub + '\n\n' : '') + r.msg) + '</td><td>'
        + (r.link ? '<a class="btn dark" href="' + esc(r.link) + '"' + (ch === 'wa' ? ' target="_blank" rel="noopener"' : '') + '>' + lab + '</a>' : '')
        + '<button class="btn" type="button" data-i="' + i + '">Copy</button></td></tr>';
    }).join('') : '<tr><td colspan="4">Add customers on the left, one per line, to get a message and send link for each.</td></tr>';
    check(msgs);
  }

  document.querySelectorAll('#rqTabs button').forEach(function(btn){
    btn.addEventListener('click', function(){
      ch = btn.getAttribute('data-c');
      document.querySelectorAll('#rqTabs button').forEach(function(x){ x.classList.toggle('on', x === btn); });
      $('rqSubWrap').style.display = ch === 'email' ? '' : 'none';
      setTpl(); run();
    });
  });
  ['rqTone', 'rqVer', 'rqType'].forEach(function(i){ $(i).addEventListener('change', function(){ setTpl(); run(); }); });
  ['rqBiz', 'rqLink', 'rqSender', 'rqCC', 'rqList', 'rqSub'].forEach(function(i){ $(i).addEventListener('input', run); });
  $('rqMsg').addEventListener('input', function(){ edited = true; run(); });
  $('rqReset').onclick = function(){ setTpl(); run(); };
  $('rqCopy').onclick = function(){ if (rows[0]) copyText((ch === 'email' ? 'Subject: ' + rows[0].sub + '\n\n' : '') + rows[0].msg, 'toast'); };
  $('rqRows').addEventListener('click', function(e){
    var b = e.target.closest('button[data-i]'); if (!b) return;
    var r = rows[+b.getAttribute('data-i')]; copyText((ch === 'email' ? 'Subject: ' + r.sub + '\n\n' : '') + r.msg, 'toast');
  });
  $('rqAll').onclick = function(){ if (!people.length) return; copyText(rows.map(function(r){ return (r.p.name || 'No name') + '\n' + (ch === 'email' ? 'Subject: ' + r.sub + '\n' : '') + r.msg; }).join('\n\n\n'), 'toast'); };
  function cq(s){ return '"' + String(s).replace(/"/g, '""') + '"'; }
  $('rqCsv').onclick = function(){
    if (!people.length) return;
    var head = ['Name', 'Phone', 'Email', 'Channel'].concat(ch === 'email' ? ['Subject'] : []).concat(['Message', 'Send link']);
    var lines = [head.join(',')].concat(rows.map(function(r){
      return [r.p.name, r.p.phone, r.p.email, ch === 'wa' ? 'WhatsApp' : ch === 'sms' ? 'SMS' : 'Email'].concat(ch === 'email' ? [r.sub] : []).concat([r.msg, r.link]).map(cq).join(',');
    }));
    download('review-requests.csv', '﻿' + lines.join('\r\n'), 'text/csv');
  };
  $('rqSubWrap').style.display = 'none';
  setTpl();
  window.__rq = {smsInfo: smsInfo, parseList: parseList, rows: function(){ return rows; }};
  run();
''',
        content=f'''
    <h2>What Is a Review Request Generator?</h2>
    <p>Most happy customers never leave a review because nobody asked them. A review request generator writes that ask for you. This one takes the review link from your Google Business Profile and a list of customers, then writes a short, personal message for each person by SMS, WhatsApp or email.</p>
    <p>Every message gets its own send link, so you tap once and your phone or email app opens with the text ready. The tool also checks your wording against Google's <a href="https://support.google.com/contributionpolicy/answer/7400114?hl=en" {EXT}>Maps content policy</a>, which bans incentives and asking only happy customers. Everything runs in your browser, so customer names and numbers never leave your device.</p>

    <h2>How to Use the Review Request Generator</h2>
    <ol>
      <li><strong>Copy your review link.</strong> In your Business Profile, choose Read reviews, then Get more reviews, then Copy. Google explains this in <a href="https://support.google.com/business/answer/16816815?hl=en" {EXT}>create a link or QR code to request reviews</a>.</li>
      <li><strong>Add your business name and sign off,</strong> and pick your type of business so the wording fits, such as "stay" for a hotel or "order" for an online store.</li>
      <li><strong>Paste today's customers,</strong> one per line, with a phone number or email after the name. Spaces, a leading 0 and duplicates are cleaned up for you.</li>
      <li><strong>Choose SMS, WhatsApp or Email,</strong> then a tone and one of three wordings. Edit the template freely. The placeholders are filled in for every customer.</li>
      <li><strong>Fix anything in red or amber</strong> in the Message Check.</li>
      <li><strong>Tap Open SMS, Open WhatsApp or Open Email</strong> for each customer, or download the CSV for a bulk sending tool.</li>
    </ol>

    <h2>Which Channel Should You Use?</h2>
    <div style="overflow-x:auto"><table class="lim">
      {th('Channel', 'Best for', 'Length to aim for')}
      <tbody>
        <tr><td>SMS</td><td>Salons, clinics, repairs and any visit where you take a phone number</td><td>One part: 160 characters, or 70 if it has an emoji or a non Latin letter. Longer texts split into 153 or 67 character parts</td></tr>
        <tr><td>WhatsApp</td><td>Indian and many international customers who reply faster on chat</td><td>Under 400 characters, with the link on its own line</td></tr>
        <tr><td>Email</td><td>Online stores, hotels, B2B and booking based businesses</td><td>A clear subject and 3 to 5 short lines</td></tr>
      </tbody>
    </table></div>

    <h2>Google's Rules for Asking for Reviews</h2>
    <ul>
      <li><strong>Asking is allowed.</strong> Google itself suggests sharing your review link on receipts, in thank you emails, at the end of a chat and on WhatsApp.</li>
      <li><strong>No incentives, ever.</strong> Payment, discounts, free items, gifts or contest entries in return for a review are banned, even small ones.</li>
      <li><strong>No review gating.</strong> You may not discourage negative reviews or ask only happy customers. Sending unhappy customers to a private form "instead" breaks this rule.</li>
      <li><strong>No quotas or staff reviews.</strong> Do not ask staff to collect a set number of reviews, and do not let employees review your business.</li>
      <li><strong>Customers need a Google account.</strong> They must be signed in to post, which is why the email wording mentions it.</li>
    </ul>

    <h2>Tips to Get More Replies</h2>
    <ul>
      <li><strong>Send it the same day.</strong> The visit is fresh and the request feels natural.</li>
      <li><strong>Ask once, maybe remind once.</strong> A second message a few days later is fine. More than that feels like spam.</li>
      <li><strong>Only message people who gave you their number or email,</strong> and follow your local rules for business messages.</li>
      <li><strong>Reply to every review that comes in.</strong> It shows the next customer that their words are read.</li>
    </ul>

    <h2>Build a Steady Flow of Reviews</h2>
    <p>For the full strategy, read <a href="{B}how-to-get-more-google-reviews/">how to get more Google reviews</a>, then see how reviews fit into rankings in <a href="{B}how-to-rank-higher-on-google-maps-2026/">how to rank higher on Google Maps</a> and our <a href="{B}google-my-business-profile-complete-guide-beginners/">Google Business Profile guide for beginners</a>. When the reviews arrive, answer them quickly with the <a href="{T}review-response-generator/">Review Response Generator</a>.</p>
''',
        faqs=[
            ("How do I get my Google review link?", "Open your Business Profile on a computer or phone, choose Read reviews, then Get more reviews, and press Copy. Paste that link into the tool. Google also offers a QR code there, but only in a computer browser."),
            ("Is it allowed to ask customers for Google reviews?", "Yes. Google encourages businesses to remind customers to leave reviews. What is banned is offering anything in return, asking only happy customers, discouraging negative reviews, and setting review quotas for staff."),
            ("Can I send unhappy customers to a feedback form instead?", "No. Steering unhappy customers away from Google while sending happy ones to your review link is review gating, and Google's policy bans selectively asking for positive reviews. Ask every customer the same way and handle complaints in your reply."),
            ("Does this tool send the messages or store my customer list?", "No. It only builds the messages and send links in your browser. Your phone, WhatsApp or email app does the sending, and the names, numbers and emails you paste never leave your device."),
        ],
        related=[("How to Get More Google Reviews", "how-to-get-more-google-reviews"), ("How to Rank Higher on Google Maps in 2026", "how-to-rank-higher-on-google-maps-2026"),
                 ("Google Business Profile Complete Guide for Beginners", "google-my-business-profile-complete-guide-beginners"), ("NAP Consistency: The Hidden Local SEO Ranking Factor", "nap-consistency-hidden-local-seo-ranking-factor")],
    ))

    for t in TOOLS[_n:]:
        t['cat'] = 'local-seo-tools'; t['updated'] = '2026-12-11'
