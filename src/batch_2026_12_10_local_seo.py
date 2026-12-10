"""Batch 35 (2026-12-10): Local SEO Tools, fifth tool (Review Response Generator).
Search demand: "review response generator" and "google review response generator" are served by Jotform, Podium,
NiceJob, Localo, Famewall, Poper, PostPlanify, Hyperleap, Kontentino and Chrome extensions, so the query is well
established. Nearly all of them send the review to an AI model, most ask for an email, and none checks the reply
against Google's own rules before you post it.
Value: every local business gets reviews every week and is told to reply to them. This reads the review in the
browser, finds the rating band, what was praised and what went wrong, and any staff names, then writes three
different replies that echo the details, follow Google's reply tips and keep health businesses private. The reply
box is checked live for incentives (banned), deals, defensive words, missing apology or contact, length and private
details. AI era fit: owners now paste AI drafted replies, which the checker reviews the same way, and no text is
sent to any AI or server.
Facts checked 2026-12-10:
- Manage customer reviews (support.google.com/business/answer/3474050): reply is posted publicly under the review
  as the business, not your personal name; Google reviews replies against content policies, usually up to 10
  minutes, sometimes up to 30 days; the reviewer is notified and can still change their review; replies can be
  edited or deleted.
- Tips to write better review replies (support.google.com/business/answer/3474122): be nice and stay professional;
  keep it short and simple, long replies may overwhelm; you don't need to thank every reviewer publicly, reply when
  you have new or relevant info; be a friend, not a salesperson, no need to offer deals or promotions; never share
  the reviewer's private info, no personal attacks; apologise if needed; sign your reply with your name or initials;
  respond in a timely manner. Offering incentives, like free or discounted goods or services, for posting,
  changing or removing reviews is fake engagement and strictly prohibited.
- Maps user contributed content policy (support.google.com/contributionpolicy/answer/7400114): merchants may not
  offer incentives such as payment, discounts, free goods or services in exchange for posting any review or the
  revision or removal of a negative review, may not discourage negative reviews or selectively solicit positive ones.
- Business Profile API ReviewReply.comment: plain text, maximum 4096 bytes (developers.google.com/my-business
  reference, accounts.locations.reviews)."""
from batch_2026_11_07_developer_tools import F, BASEJS, th

T = 'https://brandella.in/tools/local-seo-tools/'
B = 'https://brandella.in/'
EXT = 'target="_blank" rel="noopener"'

RV_SAMPLE = ('The food was really tasty and Ravi at the counter was so polite. But we waited 45 minutes for our order '
             'on a Saturday night and our table was not cleaned when we sat down. For the price, we expected better.')


def SB(i, l):
    return f'<div class="stat-box"><b id="{i}">0</b><span>{l}</span></div>'


def add(TOOLS, STOP_JS):
    _n = len(TOOLS)

    TOOLS.append(dict(
        slug='review-response-generator', short='RR', name='Review Response Generator',
        card='Paste a Google review and get three ready replies that mention what the customer said, checked against Google\'s reply rules.',
        title='Review Response Generator for Google Reviews',
        desc='Free review response generator. Paste a Google review and get three personal replies for good or bad reviews, checked against Google\'s rules. No AI, no signup.',
        h1='Review Response Generator',
        lead='Paste a customer review from Google, pick the star rating and add your business details. The generator reads what the customer praised or complained about and writes three different replies you can edit, then checks your final reply against Google\'s own tips and policies before you post it.',
        tool='''<style>
.rvl{list-style:none;margin:0 0 6px;padding:0}
.rvl li{padding:8px 0;border-bottom:1px solid #eee;font-size:14px}
.rvl li:last-child{border-bottom:0}
.rvl b.t{display:inline-block;min-width:58px;font-size:11.5px;font-weight:800;padding:2px 7px;border-radius:5px;margin-right:6px;text-align:center}
.rvl b.ok{background:#e3f4d6;color:#2f6b0c}.rvl b.warn{background:#fff0cf;color:#8a5a00}.rvl b.bad{background:#fbd9d4;color:#a3261a}.rvl b.tip{background:#e6eefc;color:#22468f}
.rvl small{display:block;color:#555;margin:3px 0 0 70px;overflow-wrap:anywhere}
.rvchips{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 14px}
.rvchips span{font-size:12.5px;padding:3px 10px;border-radius:20px;background:#f2f2f2}
.rvchips span.p{background:#e3f4d6;color:#2f6b0c}.rvchips span.n{background:#fbd9d4;color:#a3261a}.rvchips span.s{background:#e6eefc;color:#22468f}
</style>
  <section class="tool" aria-label="Review response generator">
    <div class="card" style="min-width:0">
      <h2>The Review</h2>
      ''' + F('rvText', 'Paste the customer review', RV_SAMPLE, tag='textarea', extra=' style="min-height:170px;font-size:14px" spellcheck="true"') + '''
      <div class="row2">
        ''' + F('rvName', 'Reviewer name', 'Ananya Sharma', em='as shown on Google') + '''
        ''' + F('rvStars', 'Star rating', '2', tag='select', opts=[('auto', 'Guess from the text'), ('5', '5 stars'), ('4', '4 stars'), ('3', '3 stars'), ('2', '2 stars'), ('1', '1 star')]) + '''
      </div>
      <div class="row2">
        ''' + F('rvBiz', 'Business name', 'Spice Route Kitchen') + '''
        ''' + F('rvType', 'Type of business', 'restaurant', tag='select', opts=[('restaurant', 'Restaurant or cafe'), ('clinic', 'Clinic or healthcare'), ('hotel', 'Hotel or homestay'), ('shop', 'Shop or showroom'), ('salon', 'Salon or spa'), ('service', 'Service business'), ('other', 'Other')]) + '''
      </div>
      <div class="row2">
        ''' + F('rvSign', 'Sign off as', 'Meera, Owner', em='your name or initials') + '''
        ''' + F('rvTone', 'Tone', 'warm', tag='select', opts=[('warm', 'Warm and friendly'), ('pro', 'Professional'), ('short', 'Short and simple')]) + '''
      </div>
      ''' + F('rvContact', 'How unhappy customers can reach you', 'call us on 98220 12345 or email hello@spiceroute.in', em='starts with a verb, used for 1 to 3 star replies') + '''
    </div>
    <div class="card" style="min-width:0">
      <h2>Your Reply</h2>
      <div class="stats">''' + SB('rvS1', 'Rating used') + SB('rvS2', 'Praised') + SB('rvS3', 'Complaints') + '''</div>
      <div class="rvchips" id="rvChips"></div>
      <div class="tabs" id="rvTabs" role="tablist"><button type="button" data-v="0" class="on">Version 1</button><button type="button" data-v="1">Version 2</button><button type="button" data-v="2">Version 3</button></div>
      ''' + F('rvOut', 'Edit before you post', '', tag='textarea', extra=' style="min-height:250px;font-size:14px" spellcheck="true"') + '''
      <div class="actions"><button class="btn dark" id="rvCopy" type="button">Copy Reply</button><button class="btn" id="rvMore" type="button">New Wording</button><span class="toast" id="toast">Copied!</span></div>
    </div>
    <div class="card full" style="min-width:0">
      <h2>Reply Check</h2>
      <div class="kw-result" id="rvNote"></div>
      <ul class="rvl" id="rvList"></ul>
    </div>
  </section>''',
        js=STOP_JS + BASEJS + r'''
  var TOPICS = [
    {k:'food', re:/\b(food|tast(?:e|es|ed|y)|dish(?:es)?|meals?|menu|flavou?rs?|delicious|portions?|biryani|pizza|curry|coffee|tea|drinks?|desserts?|starters?|thali|breakfast|lunch|dinner)\b/i, label:'the food', ack:'the food',
      pos:['We are so glad you enjoyed the food.', 'It is great to hear the food hit the spot.', 'Our kitchen will be thrilled you liked the food.'],
      neg:['I am sorry the food was not up to the mark.', 'I am sorry the food let you down.']},
    {k:'staff', re:/\b(staff|team|waiters?|servers?|receptionists?|manager|employees?|doctors?|nurses?|stylists?|technicians?|crew|service|served|behaviou?r|polite|rude|friendly|helpful|attentive|courteous)\b/i, label:'our team', ack:'the service',
      pos:['It is lovely to hear our team looked after you so well.', 'Hearing this means a lot to our whole team.', 'Our team works hard, so this means a lot to them.'],
      neg:['I am sorry our service was not as good as it should have been.', 'I am sorry you did not get the friendly, helpful service we aim for.']},
    {k:'wait', re:/\b(wait(?:ed|ing)?|late|delay(?:ed|s)?|slow(?:ly)?|queue|on time|quick(?:ly)?|fast|prompt(?:ly)?|minutes|hours?)\b/i, label:'the wait', ack:'how quick it was',
      pos:['We are glad everything was quick and on time.', 'Happy to hear you did not have to wait long.'],
      neg:['I am sorry you had to wait so long.', 'A long wait is not what we want for anyone, and I am sorry.']},
    {k:'clean', re:/\b(clean(?:ed|ing|liness)?|dirty|hygien(?:e|ic)|unhygienic|smell(?:y|s)?|washrooms?|toilets?|tidy|untidy|dusty?|spotless|sanit\w*)\b/i, label:'cleanliness', ack:'how clean it was',
      pos:['Thank you for noticing how clean we keep the place.', 'We take cleanliness seriously, so we are glad it showed.'],
      neg:['I am sorry about the cleanliness. That is not the standard we hold ourselves to.', 'Cleanliness matters to us, and I am sorry we fell short.']},
    {k:'price', re:/\b(prices?|priced|pricey|expensive|cheap|value|costly|cost|overpriced|affordable|bill|charged|money|reasonable)\b/i, label:'value for money', ack:'the value',
      pos:['We are glad you felt it was good value.', 'Happy to hear you found our prices fair.'],
      neg:['I am sorry it did not feel like good value for what you paid.', 'I understand you expected more for the price, and that is fair feedback.']},
    {k:'ambience', re:/\b(ambien[cs]e|atmosphere|decor|music|vibe|noisy|loud|crowded|seating|cosy|cozy|comfortable|view)\b/i, label:'the atmosphere', ack:'the atmosphere',
      pos:['We are glad you enjoyed the atmosphere.', 'So happy you liked the feel of the place.'],
      neg:['I am sorry the place did not feel comfortable for you.', 'Thank you for telling us about the noise and seating. We want everyone to feel comfortable.']},
    {k:'booking', re:/\b(book(?:ed|ing)s?|appointments?|reservations?|calls?|called|phone|repl(?:y|ied)|respond(?:ed)?|communication|emails?|messages?|whatsapp)\b/i, label:'booking and communication', ack:'how easy booking was',
      pos:['We are glad booking with us was easy.', 'Thank you for noticing how smooth the booking was.'],
      neg:['I am sorry it was hard to reach us and get clear answers.', 'I am sorry about the trouble with booking and communication.']},
    {k:'quality', re:/\b(quality|broken|defective|damaged|faulty|finish|results?|workmanship|durable|product|products)\b/i, label:'the quality', ack:'the quality',
      pos:['We are proud of the quality, so we are glad it showed.', 'Thank you for noticing the care that goes into our work.'],
      neg:['I am sorry the quality was not what you expected.', 'I am sorry this did not meet the standard you should expect from us.']},
    {k:'room', re:/\b(rooms?|beds?|check ?in|check ?out|pool|housekeeping|towels?|bathroom)\b/i, label:'your room', ack:'your room',
      pos:['We are happy you enjoyed your room.', 'So glad the room was comfortable.'],
      neg:['I am sorry the room was not as comfortable as it should have been.', 'I am sorry your room did not meet your expectations.']},
    {k:'place', re:/\b(parking|location|located|directions|easy to find|hard to find)\b/i, label:'parking and location', ack:'the location',
      pos:['Glad you found us easily.', 'Happy to hear getting here was easy.'],
      neg:['I am sorry finding us and parking was difficult.', 'Thank you for the note on parking and directions. We will look at how to make that easier.']},
    {k:'delivery', re:/\b(deliver(?:y|ed)|packag(?:ing|ed)|courier|shipping|arrived)\b/i, label:'delivery', ack:'the delivery',
      pos:['Glad your order arrived safely and on time.', 'Happy to hear delivery went smoothly.'],
      neg:['I am sorry about the trouble with your delivery.', 'I am sorry your order did not arrive the way it should have.']}
  ];
  var POS = /^(good|great|excellent|amazing|awesome|superb|tasty|delicious|fresh|polite|friendly|helpful|kind|clean|quick|fast|prompt|promptly|love|loved|lovely|nice|best|perfect|wonderful|professional|comfortable|recommend|recommended|happy|pleased|worth|fantastic|smooth|easy|affordable|reasonable|caring|gentle|beautiful|courteous|attentive|spotless|hygienic|cosy|cozy|thanks|thank|brilliant|outstanding|impressed|enjoyed|yummy|clear|patient)$/;
  var NEG = /^(bad|poor|worst|terrible|rude|dirty|slow|late|cold|stale|waited|waiting|overpriced|expensive|pricey|disappointed|disappointing|horrible|awful|unprofessional|noisy|loud|broken|wrong|missing|issue|issues|problem|problems|complaint|complained|smelly|smelled|delay|delayed|unhygienic|untidy|crowded|careless|ignored|difficult|messy|rubbish|pathetic|useless|mediocre|bland|unhappy|refund|cheated|never|avoid|waste|bitter|burnt|raw|unclean|uncleaned|unfriendly|unhelpful)$/;
  var NEGATOR = /^(not|no|never|wasn't|weren't|isn't|didn't|don't|wasnt|didnt|hardly|nor|without)$/;
  var PHRASE_NEG = /expected (?:better|more)|could (?:have been|be) better|not worth|waste of|never again|not come back|won't (?:be back|return|come)|not (?:been )?cleaned/i;
  var SKIPNAME = new Set('The This That It Its Food Service Staff We They She He Our Everything Overall Price Place Table Order Room Everyone Their His Her You Your There Very Also Great Good Best Thank Thanks Monday Tuesday Wednesday Thursday Friday Saturday Sunday But And Will Would Highly Really Totally Nothing Someone Somebody Doctor Manager Owner Team Food Lunch Dinner Breakfast Coffee Pizza Biryani Then When What Who Why How Even Just Only Must Definitely Absolutely Amazing Excellent Super Waiter Chef Receptionist Nurse Google'.split(' '));
  var VISIT = {restaurant:'visit', clinic:'experience', hotel:'stay', shop:'visit', salon:'visit', service:'experience', other:'visit'};
  var CLOSE_POS = {
    restaurant:['We hope to see you again soon!', 'We look forward to cooking for you again!', 'See you again soon!'],
    clinic:['Wishing you good health.', 'Take care, and thank you again.', 'Wishing you and your family good health.'],
    hotel:['We hope to host you again soon!', 'We look forward to welcoming you back!', 'Hope to see you on your next trip!'],
    shop:['We look forward to seeing you again!', 'Hope to see you again soon!', 'Happy shopping, and see you soon!'],
    salon:['We look forward to your next visit!', 'See you next time!', 'Can\'t wait to see you again!'],
    service:['Thank you for choosing us!', 'We are always here when you need us again!', 'Thank you for trusting us with the job!'],
    other:['We hope to see you again soon!', 'Thank you for choosing us!', 'See you again soon!']
  };
  var CLOSE_NEG = ['I hope we get the chance to do better next time.', 'We would love the chance to show you a better experience.', ''];

  var seed = 0, ver = 0, info = null;

  function words(s){ return s.toLowerCase().match(/[a-z']+/g) || []; }
  function clauseScore(c){
    var w = words(c), sc = 0;
    for (var i = 0; i < w.length; i++) {
      var p = POS.test(w[i]), n = NEG.test(w[i]);
      if (!p && !n) continue;
      var flip = (i > 0 && NEGATOR.test(w[i - 1])) || (i > 1 && NEGATOR.test(w[i - 2]) && !/^(and|but|or)$/.test(w[i - 1]));
      if (w[i] === 'never') flip = false;
      sc += (p ? 1 : -1) * (flip ? -1 : 1);
    }
    if (PHRASE_NEG.test(c)) sc -= 1;
    return sc;
  }
  function namesIn(c, skip){
    var out = [], re, m;
    re = /\b(Dr\.?\s+)?([A-Z][a-z]{2,})(?=\s+(?:(?:at|from|in|on) the [a-z]+\s+)?(?:was|is|were|helped|made|explained|took|went|did|handled|served|looked|treated|guided|suggested|recommended)\b)/g;
    while ((m = re.exec(c))) out.push((m[1] ? 'Dr. ' : '') + m[2]);
    re = /\b(?:thanks to|thank you|thanks|kudos to|shout ?out to|special mention to|ask for)\s+(Dr\.?\s+)?([A-Z][a-z]{2,})/g;
    while ((m = re.exec(c))) out.push((m[1] ? 'Dr. ' : '') + m[2]);
    re = /\bDr\.?\s+([A-Z][a-z]{2,})/g;
    while ((m = re.exec(c))) out.push('Dr. ' + m[1]);
    var seen = {};
    return out.filter(function(n){ var b = n.replace('Dr. ', ''); if (SKIPNAME.has(b) || skip[b.toLowerCase()] || seen[n]) return false; seen[n] = 1; return true; })
      .filter(function(n, i, a){ return !(n.indexOf('Dr. ') !== 0 && a.indexOf('Dr. ' + n) >= 0); });
  }

  function analyse(){
    var t = $('rvText').value, skip = {};
    ($('rvName').value + ' ' + $('rvBiz').value).split(/[^A-Za-z]+/).forEach(function(w){ if (w) skip[w.toLowerCase()] = 1; });
    var clauses = t.split(/(?<=[.!?;])(?<!\b(?:Dr|Mr|Mrs|Ms)\.)\s+|\n+|\s*,?\s*\b(?:but|however|though|although|except|yet|whereas)\b\s*/i).filter(function(c){ return c && c.trim(); });
    var tp = {}, total = 0, posN = [], negN = [];
    clauses.forEach(function(c){
      var s = clauseScore(c), sg = s > 0 ? 1 : s < 0 ? -1 : 0;
      total += s;
      TOPICS.forEach(function(T){ if (T.re.test(c)) tp[T.k] = (tp[T.k] || 0) + (sg || 0.001); });
      namesIn(c, skip).forEach(function(n){ (sg < 0 ? negN : posN).push(n); });
    });
    posN = posN.filter(function(n, i){ return posN.indexOf(n) === i && negN.indexOf(n) < 0; });
    var posT = TOPICS.filter(function(T){ return tp[T.k] >= 0.5; }), negT = TOPICS.filter(function(T){ return tp[T.k] <= -0.5; });
    var sel = $('rvStars').value, stars, m = t.match(/\b([1-5])\s*(?:\/\s*5|stars?|out of 5)\b/i);
    if (sel !== 'auto') stars = +sel;
    else if (m) stars = +m[1];
    else if (!t.trim()) stars = 5;
    else stars = total >= 2 ? 5 : total === 1 ? (negT.length ? 4 : 5) : total === 0 ? (negT.length ? 3 : 4) : total === -1 ? (posT.length ? 3 : 2) : (total <= -3 ? 1 : 2);
    return {stars: stars, posT: posT, negT: negT, names: posN, empty: !t.trim()};
  }

  function contr(s){
    return s.replace(/\bI am\b/g, "I'm").replace(/\bWe are\b/g, "We're").replace(/\bwe are\b/g, "we're").replace(/\bIt is\b/g, "It's").replace(/\bThat is\b/g, "That's")
      .replace(/\bdid not\b/g, "didn't").replace(/\bwas not\b/g, "wasn't").replace(/\bdo not\b/g, "don't").replace(/\bis not\b/g, "isn't").replace(/\bwere not\b/g, "weren't")
      .replace(/\bI would\b/g, "I'd").replace(/\bWe will\b/g, "We'll").replace(/\bI have\b/g, "I've").replace(/\bcannot\b/g, "can't");
  }
  function joinL(a){ return a.length < 2 ? a.join('') : a.slice(0, -1).join(', ') + ' and ' + a[a.length - 1]; }

  function build(v, I){
    var tone = $('rvTone').value, type = $('rvType').value, biz = $('rvBiz').value.trim(), sign = $('rvSign').value.trim();
    var contact = $('rvContact').value.trim().replace(/[.\s]+$/, ''), full = $('rvName').value.trim();
    var first = full.split(/\s+/)[0] || '', signer = sign.split(/[,\s]/)[0] || '';
    var k = v + seed;
    function P(a, slot){ return a[(k + (slot || 0)) % a.length]; }
    var band = I.stars >= 4 ? 'pos' : I.stars === 3 ? 'mix' : 'neg', clinic = type === 'clinic', visit = VISIT[type];
    var L = [], body = [];
    var greet = tone === 'pro' ? ['Dear ', 'Hello ', 'Dear '] : ['Hi ', 'Hello ', 'Hi '];
    L.push(first ? P(greet) + first + ',' : (tone === 'pro' ? 'Hello,' : 'Hi there,'));
    var posT = I.posT.slice(0, 2), negT = I.negT.slice(0, 2), names = clinic ? I.names.filter(function(n){ return n.indexOf('Dr. ') === 0; }) : I.names;
    names = names.slice(0, 2);
    if (band === 'pos') {
      body.push(P(tone === 'pro' ? ['Thank you for your review' + (biz ? ' and for choosing ' + biz : '') + '.', 'Thank you for taking the time to share your feedback.', 'We appreciate your kind review.']
        : ['Thank you so much for the lovely review!', 'Thank you for taking the time to leave such a kind review!', 'Thank you for the ' + I.stars + ' star review' + (biz ? ' of ' + biz : '') + '!'], 1));
      posT.forEach(function(T, i){ if (!(tone === 'short' && i)) body.push(P(T.pos, i + 2)); });
      if (names.length && tone !== 'short') body.push(P(tone === 'pro' ? ['We will share your compliments with ' + joinL(names) + '.', 'We will pass your feedback on to ' + joinL(names) + '.']
        : ['We will pass your kind words on to ' + joinL(names) + '.', joinL(names) + (names.length > 1 ? ' will' : ' will') + ' be delighted to read this.', 'We will make sure ' + joinL(names) + ' sees this.'], 3));
      if (I.stars === 4 && negT.length && tone !== 'short') body.push(P(['Thank you also for the note on ' + negT[0].label + '. I have shared it with the team.', 'We have noted what you said about ' + negT[0].label + ' and will keep improving.'], 4));
      if (tone !== 'short') body.push(P(CLOSE_POS[type], 5));
    } else {
      if (clinic) body.push(P(['Thank you for your feedback. To protect everyone\'s privacy we cannot discuss details here, but we take every concern seriously.', 'Thank you for sharing this. We cannot discuss any details in public to protect your privacy, but please know we take this seriously.'], 1));
      else if (band === 'mix') body.push(P(['Thank you for your honest review.', 'Thank you for sharing both what worked and what did not.', 'We appreciate you taking the time to give us balanced feedback.'], 1));
      else body.push(P(['Thank you for your feedback, and I am sorry your ' + visit + ' was not what it should have been.', 'I am really sorry to read about your ' + visit + ', and thank you for telling us.', 'Thank you for letting us know. I am sorry we let you down.'], 1));
      if (posT.length && tone !== 'short') {
        var good = posT.filter(function(T){ return !(names.length && T.k === 'staff'); }).map(function(T){ return T.ack; });
        var nm = names.length ? ' and that ' + joinL(names) + (clinic ? ' looked after you' : ' took good care of you') : '';
        if (good.length) body.push('We are glad you enjoyed ' + joinL(good) + nm + '.');
        else if (names.length) body.push('We are glad ' + joinL(names) + (clinic ? ' looked after you.' : ' took good care of you.'));
      }
      negT.forEach(function(T, i){ if (!(tone === 'short' && i)) body.push(P(T.neg, i + 2)); });
      if (!negT.length && band === 'neg' && !clinic) body.push(P(['I am sorry we did not meet your expectations.', 'This is not the experience we want anyone to have.'], 2));
      if (tone !== 'short') body.push(P(['I have shared your feedback with the team so we can put this right.', 'We are looking into what went wrong so it does not happen again.', 'I have passed this on to our team and we are taking it seriously.'], 3));
      if (contact) body.push(P(band === 'mix' ? ['If you are happy to tell us more, please ' + contact + '.', 'We would love to hear more, so please ' + contact + '.']
        : ['I would like to make this right. Please ' + contact + (signer ? ' and ask for ' + signer : '') + '.', 'Please ' + contact + ' so we can talk this through properly.', 'I would really like to hear more. You can ' + contact + ' any time.'], 4));
      else body.push(P(['Please get in touch with us directly so we can make this right.', 'Please contact us directly so we can talk this through.'], 4));
      if (tone === 'warm' && !clinic) { var cl = P(CLOSE_NEG, 5); if (cl) body.push(cl); }
    }
    var txt = body.join(' ');
    if (tone !== 'pro') txt = contr(txt);
    if (tone === 'pro') txt = txt.replace(/!/g, '.');
    L.push('', txt);
    if (sign) { L.push('', sign); if (biz && sign.toLowerCase().indexOf(biz.toLowerCase()) < 0) L.push(biz); }
    else if (biz) L.push('', 'The ' + biz.replace(/^the\s+/i, '') + ' team');
    return L.join('\n');
  }

  function item(st, txt, sub){ return {st: st, txt: txt, sub: sub || ''}; }
  var PHONE_RE = /(?:\+?\d[\d\s().]{6,}\d)/g, EMAIL_RE = /[a-z0-9._%+]+@[a-z0-9.]+\.[a-z]{2,}/gi;
  function check(){
    var r = $('rvOut').value, items = [], I = info || analyse(), band = I.stars >= 4 ? 'pos' : I.stars === 3 ? 'mix' : 'neg';
    if (!r.trim()) { $('rvList').innerHTML = ''; return say('rvNote', '', 'Paste a review on the left to get a reply.'); }
    var by = bytes(r), wc = (r.match(/\S+/g) || []).length, sents = r.split(/[.!?]+/);
    if (by > 4096) items.push(item('bad', 'Too long for Google', fmtN(by) + ' bytes. Google accepts replies up to 4,096 bytes, so cut it down.'));
    else if (wc > 120) items.push(item('warn', 'Quite long at ' + wc + ' words', 'Google suggests keeping replies short and simple, because long ones can overwhelm readers. Aim for under 100 words.'));
    else items.push(item('ok', 'Length is fine', wc + ' words, ' + fmtN(r.length) + ' characters.'));
    var full = $('rvName').value.trim(), first = full.split(/\s+/)[0];
    if (first) items.push(r.indexOf(first) >= 0 ? item('ok', 'Uses the reviewer\'s name', 'A name makes the reply feel personal, not copied.') : item('tip', 'Use their name', 'Start with "Hi ' + first + '" so the reply feels personal.'));
    var sign = $('rvSign').value.trim(), signer = sign.split(/[,\s]/)[0];
    if (signer && r.indexOf(signer) >= 0) items.push(item('ok', 'Signed by a person', 'Google suggests signing replies with your name or initials.'));
    else items.push(item('tip', 'Sign it', 'Google suggests signing your reply with your name or initials. Replies show as your business, not as you.'));
    if (band !== 'pos') {
      items.push(/\b(sorry|apologi[sz]e|apologies)\b/i.test(r) ? item('ok', 'Includes an apology', 'Google suggests you apologise where needed and show you understand how they feel.') : item('warn', 'No apology', 'For an unhappy customer, a simple "I am sorry" shows empathy. Google suggests you apologise where needed.'));
      items.push(/\b(call|email|e mail|reach|contact|message|get in touch|whatsapp|speak|visit us|ring|dm)\b/i.test(r) ? item('ok', 'Takes it offline', 'You give them a way to reach you, so the details are not argued in public.') : item('warn', 'No way to reach you', 'Give a phone number or email so the customer can talk to you directly.'));
    }
    var DEF = /\b(actually|you should have|not our fault|our policy|as per (?:our )?policy|clearly you|you failed|fake review|never happened|you are lying|liar|competitor|we never|that is false|that's false|untrue|you were (?:rude|wrong|late))\b/gi;
    var df = r.match(DEF) || [];
    if (df.length) items.push(item('warn', 'Sounds defensive', 'Words like ' + df.slice(0, 3).map(function(x){ return '"' + x + '"'; }).join(', ') + ' read as an argument. Google asks you to stay polite and never attack the reviewer. If you think a review is fake, report it instead of replying angrily.'));
    var bad = false;
    sents.forEach(function(s){ if (/\b(discount|free|voucher|coupon|refund|cashback|% off|percent off|complimentary|gift|reward)\b/i.test(s) && /\b(review|rating|stars?|update|change|remove|delete|edit|revise)\b/i.test(s)) bad = true; });
    if (bad) items.push(item('bad', 'Looks like an incentive for the review', 'Google strictly prohibits offering discounts, free items or other rewards in exchange for posting, changing or removing a review. Remove this line.'));
    else if (/\b(\d+\s?% off|discount|coupon|promo code|offer|deal|sale|voucher)\b/i.test(r)) items.push(item('warn', 'Mentions a deal', 'Google says to be a friend, not a salesperson, and that there is no need to offer deals or promotions in replies.'));
    if (!bad && /\b(update|change|remove|delete|edit|revise|increase)\s+(your|the|this)\s+(review|rating|stars?)\b/i.test(r)) items.push(item('warn', 'Asks them to change the review', 'Fix the problem first. The customer is notified of your reply and can update the review on their own if they wish.'));
    if ($('rvType').value === 'clinic') {
      var hp = r.match(/\b(patients?|treatments?|diagnos\w*|procedures?|surgery|operation|prescri\w*|medicines?|medications?|your (?:appointment|teeth|tooth|tests?|reports?|condition|scan|x ?ray|root canal|therapy|session))\b/gi) || [];
      items.push(hp.length ? item('bad', 'May reveal health details', 'Words like ' + hp.slice(0, 3).map(function(x){ return '"' + x + '"'; }).join(', ') + ' can confirm that someone is your patient or what care they had. Keep replies general and move the conversation offline.') : item('ok', 'Keeps health details private', 'The reply does not confirm anyone is a patient or discuss their care.'));
    }
    var priv = (r.match(/\b(?:order|booking|invoice|bill|table|room|ticket)\s*(?:no\.?|number|#)\s*[A-Z0-9]+/gi) || []);
    var reviewText = $('rvText').value, revPh = (reviewText.match(PHONE_RE) || []).concat(reviewText.match(EMAIL_RE) || []).filter(function(x){ return r.indexOf(x) >= 0; });
    if (priv.length || revPh.length) items.push(item('bad', 'Private details', list(priv.concat(revPh)) + '. Google says never to share the reviewer\'s private information in a reply.'));
    if (band === 'pos' && ((r.match(PHONE_RE) || []).length || (r.match(EMAIL_RE) || []).length)) items.push(item('tip', 'Contact details in a happy reply', 'They are not needed here. Keep the reply short and warm.'));
    if (/https?:\/\/|www\./i.test(r)) items.push(item('tip', 'Link in the reply', 'Links make a reply read like an ad. Your website already shows on your profile.'));
    var cp = r.match(/\b[A-Z]{4,}\b/g) || [], ex = r.match(/[!?]{2,}/g) || [];
    if (cp.length || ex.length) items.push(item('warn', 'Shouting', list(cp.concat(ex)) + '. Normal case and one punctuation mark read as calm and professional.'));
    var specific = TOPICS.some(function(T){ return T.re.test(r); }) || (I.names || []).some(function(n){ return r.indexOf(n) >= 0; });
    if (!I.empty) items.push(specific ? item('ok', 'Mentions what they said', 'Echoing a detail from the review shows you actually read it.') : item('tip', 'Too generic', 'Mention one thing from the review, such as the food, the wait or a staff member, so it does not look like a template.'));
    var order = {bad: 0, warn: 1, tip: 2, ok: 3}, lab = {bad: 'Fix', warn: 'Check', tip: 'Tip', ok: 'Good'};
    items.sort(function(a, b){ return order[a.st] - order[b.st]; });
    $('rvList').innerHTML = items.map(function(x){ return '<li><b class="t ' + x.st + '">' + lab[x.st] + '</b>' + esc(x.txt) + (x.sub ? '<small>' + esc(x.sub) + '</small>' : '') + '</li>'; }).join('');
    var nb = items.filter(function(x){ return x.st === 'bad'; }).length, nw = items.filter(function(x){ return x.st === 'warn'; }).length;
    if (nb) say('rvNote', 'bad', '<strong>' + nb + ' problem' + (nb === 1 ? '' : 's') + ' to fix before you post.</strong> Google may hold the reply or it could break its policies.');
    else if (nw) say('rvNote', 'warn', '<strong>Almost ready.</strong> Look at the amber item' + (nw === 1 ? '' : 's') + ' below before you post.');
    else say('rvNote', 'ok', '<strong>Ready to post.</strong> Google checks replies before they go live, usually within 10 minutes, and the reviewer is notified when it appears.');
  }
  function list(a){ var s = {}, o = []; a.forEach(function(x){ if (!s[x]) { s[x] = 1; o.push('"' + x + '"'); } }); return o.slice(0, 4).join(', '); }

  function run(){
    info = analyse();
    $('rvS1').textContent = info.empty ? 'None' : info.stars + ' / 5';
    $('rvS2').textContent = info.posT.length + info.names.length;
    $('rvS3').textContent = info.negT.length;
    var ch = [];
    if (!info.empty) {
      ch.push('<span class="s">' + (info.stars >= 4 ? 'Happy customer' : info.stars === 3 ? 'Mixed review' : 'Unhappy customer') + '</span>');
      info.posT.forEach(function(T){ ch.push('<span class="p">Liked ' + esc(T.label) + '</span>'); });
      info.names.forEach(function(n){ ch.push('<span class="p">Praised ' + esc(n) + '</span>'); });
      info.negT.forEach(function(T){ ch.push('<span class="n">Unhappy with ' + esc(T.label) + '</span>'); });
    }
    $('rvChips').innerHTML = ch.join('');
    $('rvOut').value = info.empty ? '' : build(ver, info);
    check();
  }

  document.querySelectorAll('#rvTabs button').forEach(function(btn){
    btn.addEventListener('click', function(){
      ver = +btn.getAttribute('data-v');
      document.querySelectorAll('#rvTabs button').forEach(function(x){ x.classList.toggle('on', x === btn); });
      run();
    });
  });
  ['rvText', 'rvName', 'rvBiz', 'rvSign', 'rvContact'].forEach(function(i){ $(i).addEventListener('input', run); });
  ['rvStars', 'rvType', 'rvTone'].forEach(function(i){ $(i).addEventListener('change', run); });
  $('rvOut').addEventListener('input', check);
  $('rvMore').onclick = function(){ seed = (seed + 1) % 6; run(); };
  $('rvCopy').onclick = function(){ var v = $('rvOut').value; if (v.trim()) copyText(v, 'toast'); };
  window.__rv = {analyse: analyse, build: build};
  run();
''',
        content=f'''
    <h2>What Is a Review Response Generator?</h2>
    <p>A review response generator writes a reply to a customer review for you. Replying shows future customers that you listen, and Google says helpful, positive replies show you are responsive to your customers. The hard part is finding fresh words for the tenth review this week, and staying calm when a review is unfair.</p>
    <p>This generator reads the review in your browser. It works out whether the customer is happy, unhappy or somewhere in between, what they praised or complained about, and which staff they named. Then it writes three different replies that mention those details, and checks the version you choose against Google's <a href="https://support.google.com/business/answer/3474122?hl=en" {EXT}>tips for review replies</a> and its review policies. No AI model is used and nothing is uploaded.</p>

    <h2>How to Use the Review Response Generator</h2>
    <ol>
      <li><strong>Paste the review</strong> from your Google Business Profile, Maps or any review site.</li>
      <li><strong>Set the star rating</strong>, or let the tool guess it from the words.</li>
      <li><strong>Add your business name, type and sign off.</strong> Clinics get privacy safe wording automatically.</li>
      <li><strong>Add how unhappy customers can reach you,</strong> for example "call us on" and your number. It is used only for 1 to 3 star replies.</li>
      <li><strong>Pick Version 1, 2 or 3,</strong> or press New Wording, then edit the reply in the box.</li>
      <li><strong>Read the Reply Check,</strong> fix anything in red or amber, copy and post.</li>
    </ol>

    <h2>How Each Reply Is Built</h2>
    <div style="overflow-x:auto"><table class="lim">
      {th('Rating', 'What the reply does', 'What to avoid')}
      <tbody>
        <tr><td>4 or 5 stars</td><td>Thanks them by name, echoes what they liked, credits named staff, invites them back</td><td>Sales pitches, links and long paragraphs</td></tr>
        <tr><td>3 stars</td><td>Thanks them for honest feedback, acknowledges the good, owns the problem, invites more detail</td><td>Ignoring the complaint because the rating looks fine</td></tr>
        <tr><td>1 or 2 stars</td><td>Apologises, names the specific problem, says what happens next, gives a way to reach you</td><td>Excuses, blame, arguing facts in public</td></tr>
        <tr><td>Clinics and health</td><td>Stays general, never confirms someone is a patient, moves the talk offline</td><td>Mentioning treatment, appointments or conditions</td></tr>
      </tbody>
    </table></div>

    <h2>Google's Rules for Review Replies</h2>
    <ul>
      <li><strong>Your reply is public.</strong> It appears under the review as your business, and the reviewer is notified. They can still change their review afterwards.</li>
      <li><strong>Google checks it first.</strong> Replies are reviewed against Google's content policies, usually within 10 minutes but sometimes up to 30 days. You can edit or delete a reply later.</li>
      <li><strong>Never offer anything for a review.</strong> Google's <a href="https://support.google.com/contributionpolicy/answer/7400114?hl=en" {EXT}>Maps content policy</a> bans discounts, free goods or payment in exchange for posting, changing or removing a review. The checker flags this in red.</li>
      <li><strong>Keep it short, polite and signed.</strong> Google suggests short replies, a personal sign off with your name or initials, and an apology where needed.</li>
      <li><strong>Protect privacy.</strong> Never share the reviewer's private details, such as an order number, phone number or health information.</li>
      <li><strong>You do not have to reply to every review publicly,</strong> but a reply to every unhappy one shows other customers you care.</li>
    </ul>

    <h2>Tips for Better Replies</h2>
    <ul>
      <li><strong>Reply quickly.</strong> A same day reply to a bad review often turns into a conversation, not a fight.</li>
      <li><strong>Change at least one detail by hand.</strong> A line only you could write, like the dish they ordered, makes the reply feel human.</li>
      <li><strong>Do the fix, not just the reply.</strong> If three reviews mention the wait, the problem is the wait.</li>
    </ul>

    <h2>Turn Reviews Into Growth</h2>
    <p>Replies are one part of your review strategy. Learn how to earn more of them in <a href="{B}how-to-get-more-google-reviews/">how to get more Google reviews</a>, set up the rest of your listing with our <a href="{B}google-my-business-profile-complete-guide-beginners/">Google Business Profile guide for beginners</a>, and see how reviews affect rankings in <a href="{B}how-to-rank-higher-on-google-maps-2026/">how to rank higher on Google Maps</a>. Want to know how many 5 star reviews you need to lift your rating? Try the <a href="{T}google-review-calculator/">Google Review Calculator</a>.</p>
''',
        faqs=[
            ("How do you respond to a negative Google review?", "Thank the customer, apologise for the specific problem, avoid excuses or blame, say what you are doing about it, and give a phone number or email so they can reach you directly. Keep it short and sign it with your name. Pick 1 or 2 stars in the generator to get replies built this way."),
            ("Should I reply to every Google review?", "Google says you do not need to thank every reviewer publicly and should reply when you have something new or relevant to share. In practice, reply to every negative or mixed review, and to as many positive ones as you can keep personal."),
            ("Can I offer a discount if the customer changes their review?", "No. Google's policy bans offering discounts, free goods, services or payment in exchange for posting, changing or removing a review. Fix the problem and let the customer decide. They are notified of your reply and can update the review themselves."),
            ("Does this tool use AI or store my reviews?", "No. Replies are built from tested sentence patterns based on the details found in the review. Everything runs in your browser, so the review, names and contact details you type never leave your device."),
        ],
        related=[("How to Get More Google Reviews", "how-to-get-more-google-reviews"), ("Google Business Profile Complete Guide for Beginners", "google-my-business-profile-complete-guide-beginners"),
                 ("How to Rank Higher on Google Maps in 2026", "how-to-rank-higher-on-google-maps-2026"), ("Local Citations Explained", "local-citations-explained-seo")],
    ))

    for t in TOOLS[_n:]:
        t['cat'] = 'local-seo-tools'; t['updated'] = '2026-12-10'
