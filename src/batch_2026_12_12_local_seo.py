"""Batch 37 (2026-12-12): Local SEO Tools, seventh tool (Local Keyword Generator). Category is now full (7 tools).
Search demand (Semrush US, 2026-12-12): "local keyword research" 1,600, "local keywords" 1,300, "local seo keywords" 1,000,
"near me keywords" 590, "local keyword tool" 480, "local keyword research tool" 320, "local seo keyword generator" 260,
"local keyword generator" 210. Ranking tool pages: Local SEO Guide, Wiremo, HigherVisibility, Local Falcon.
Value test: Google Keyword Planner gives volumes but not the full service x area x modifier list, page map or AI prompt
set. The generic Keyword Combiner has no near me, price, urgency or question patterns, no city and area logic and no page
map. AI era: builds the conversational prompts locals type into ChatGPT, Gemini and AI Mode, to test AI visibility.
Facts checked 2026-12-12:
- How to improve your local ranking on Google (support.google.com/business/answer/7091): local results are mainly
  based on relevance, distance and prominence; "provide complete and detailed business info"; "There's no way to
  request or pay for a better local ranking on Google."
- Spam policies for Google web search (developers.google.com/search/docs/essentials/spam-policies), doorway abuse:
  "Having multiple domain names or pages targeted at specific regions or cities that funnel users to one page" and
  "Creating substantially similar pages that are closer to search results than a clearly defined, browseable hierarchy"."""
from batch_2026_11_07_developer_tools import F, BASEJS, th

T = 'https://brandella.in/tools/local-seo-tools/'
B = 'https://brandella.in/'
EXT = 'target="_blank" rel="noopener"'


def SB(i, l):
    return f'<div class="stat-box"><b id="{i}">0</b><span>{l}</span></div>'


def CK(i, label, on=True):
    return f'<label class="check"><input id="{i}" type="checkbox"{" checked" if on else ""}> {label}</label>'


def add(TOOLS, STOP_JS):
    _n = len(TOOLS)

    TOOLS.append(dict(
        slug='local-keyword-generator', short='LK', name='Local Keyword Generator',
        card='Turn your services and areas into every near me, best, price and urgent local keyword, with a page plan and AI prompts.',
        title='Local Keyword Generator: Near Me and City Keywords',
        desc='Free local keyword generator. Mix your services with your city, areas and PIN codes to get near me, best, price and urgent keywords, a page plan and AI prompts.',
        h1='Local Keyword Generator',
        lead='Type the services you offer and the places you serve. You get every local keyword pattern people search, grouped by intent, a plan of which page should target which keywords, and the questions locals ask AI assistants.',
        tool='''<style>
.lkg{display:flex;flex-wrap:wrap;gap:4px 16px;margin:2px 0 12px}
.lkg .check{margin:0}
.lkt td{font-size:13.5px;vertical-align:top}
.lkt td.k{font-weight:600;overflow-wrap:anywhere}
.lkt td.s{color:#555;font-size:12.5px}
.lkn{font-size:12.5px;color:#555;margin:8px 0 0}
#lkChips .chip{cursor:pointer}
#lkChips .chip.on{background:#2b2b2b;color:#fff;border-color:#2b2b2b}
</style>
  <section class="tool" aria-label="Local keyword generator">
    <div class="card" style="min-width:0">
      <h2>What You Offer</h2>
      ''' + F('lkSvc', 'Services, one per line', 'AC repair\nAC service\nAC installation', tag='textarea', em='as customers would say them', extra=' style="min-height:96px;font-size:14px"') + '''
      ''' + F('lkCity', 'Main city or town', 'Pune') + '''
      ''' + F('lkArea', 'Areas you serve, one per line', 'Baner\nKothrud\nViman Nagar\nHinjewadi', tag='textarea', em='neighbourhoods, suburbs or PIN codes', extra=' style="min-height:96px;font-size:14px"') + '''
      ''' + CK('lkAddCity', 'Also add the city after each area, like "baner pune"') + '''
    </div>
    <div class="card" style="min-width:0">
      <h2>Keyword Types</h2>
      <div class="lkg">
        ''' + CK('lkG_core', 'Service + place') + CK('lkG_near', 'Near me') + CK('lkG_qual', 'Best and top rated') + CK('lkG_price', 'Price and cost') + CK('lkG_urg', 'Urgent and open now') + CK('lkG_q', 'Questions') + '''
      </div>
      ''' + F('lkCustom', 'Your own modifiers, one per line', 'for home\n{service} for office in {location}', tag='textarea', em='optional', extra=' style="min-height:70px;font-size:14px"') + '''
      <p class="lkn">A plain word or phrase is added after the service, like <code>ac repair for home in baner</code>. Write your own pattern with <code>{service}</code> and <code>{location}</code>.</p>
      <div class="stats">''' + SB('lkS1', 'Keywords') + SB('lkS2', 'Pages') + SB('lkS3', 'AI prompts') + '''</div>
    </div>
    <div class="card full" style="min-width:0">
      <div class="tabs" id="lkTabs" role="tablist"><button type="button" data-v="kw" class="on">Keywords</button><button type="button" data-v="pg">Page Plan</button><button type="button" data-v="ai">AI Prompts</button></div>
      <div class="kw-result" id="lkNote"></div>
      <div id="lkChips" class="chips"></div>
      <div id="lkFind">''' + F('lkFilter', 'Filter keywords', '', ph='type a word, like price or baner') + '''</div>
      <div style="overflow-x:auto"><table class="rtable lkt"><thead id="lkHead"></thead><tbody id="lkRows"></tbody></table></div>
      <p class="lkn" id="lkMore"></p>
      <div class="actions"><button class="btn dark" id="lkCopy" type="button">Copy List</button><button class="btn" id="lkCsv" type="button">Download CSV</button><span class="toast" id="toast">Copied!</span></div>
    </div>
  </section>''',
        js=STOP_JS + BASEJS + r'''
  var GROUPS = [
    {id: 'core', name: 'Service + place', loc: ['{s} {l}', '{s} in {l}', '{l} {s}']},
    {id: 'near', name: 'Near me', none: ['{s} near me', 'best {s} near me', '{s} near me open now', '{s} nearby'], loc: ['{s} near {l}']},
    {id: 'qual', name: 'Best and top rated', loc: ['best {s} in {l}', 'top {s} in {l}', 'top rated {s} in {l}', 'affordable {s} in {l}', 'trusted {s} in {l}']},
    {id: 'price', name: 'Price and cost', loc: ['{s} cost in {l}', '{s} price in {l}', '{s} charges in {l}', 'cheap {s} in {l}']},
    {id: 'urg', name: 'Urgent and open now', none: ['24 hour {s} near me', 'emergency {s} near me'], loc: ['24 hour {s} in {l}', 'emergency {s} in {l}', 'same day {s} in {l}', '{s} open now in {l}']},
    {id: 'q', name: 'Questions', loc: ['how much does {s} cost in {l}', 'who is the best {s} in {l}', 'where can i find {s} in {l}']}
  ];
  var AIP = ['Who is the best {S} in {L}?', 'Recommend a reliable {S} in {L} with good Google reviews.', 'Which {S} in {L} is open on Sunday?',
    'How much does {S} cost in {L}?', 'I need {S} in {L} today. Who can come quickly?', 'Compare the top 3 {S} options in {L}.'];
  var MAX = 25000, SHOW = 300, view = 'kw', only = '', data = {kw: [], pg: [], ai: []};

  function lines(id){ var s = {}, o = []; $(id).value.split(/\n|,(?![^{]*\})/).forEach(function(x){ x = x.replace(/\s+/g, ' ').trim(); if (x && !s[x.toLowerCase()]) { s[x.toLowerCase()] = 1; o.push(x); } }); return o; }
  function norm(s){ return s.toLowerCase().replace(/[^\p{L}\p{N}&'+ ]+/gu, ' ').replace(/\s+/g, ' ').trim(); }
  function slug(s){ return s.toLowerCase().replace(/&/g, ' and ').replace(/[^\p{L}\p{N}]+/gu, '-').replace(/^-+|-+$/g, ''); }
  function tcase(s){ return s.split(' ').map(function(w){ return w === w.toUpperCase() ? w : w.charAt(0).toUpperCase() + w.slice(1); }).join(' '); }
  function lead(s){ return s.split(' ').map(function(w, i){ return (w === w.toUpperCase() && /\p{L}/u.test(w)) ? w : w.toLowerCase(); }).join(' '); }

  function build(){
    var svcs = lines('lkSvc'), city = $('lkCity').value.replace(/\s+/g, ' ').trim(), areas = lines('lkArea').filter(function(a){ return a.toLowerCase() !== city.toLowerCase(); });
    var addCity = $('lkAddCity').checked && city, on = {}, seen = {}, kw = [], pg = [], ai = [], capped = false;
    GROUPS.forEach(function(g){ on[g.id] = $('lkG_' + g.id).checked; });
    var locs = [];
    if (city) locs.push({name: city, key: city, full: city, area: false, pin: /^\d{3,}$/.test(city)});
    areas.forEach(function(a){ var pin = /^\d[\d ]{2,}$/.test(a); locs.push({name: a, key: a, full: (city && !pin) ? a + ', ' + city : a, area: true, pin: pin}); });
    function push(k, g, s, l){
      k = norm(k); if (!k || seen[k]) return; if (kw.length >= MAX) { capped = true; return; }
      seen[k] = 1; kw.push({k: k, g: g, s: s, l: l ? l.full : '', p: l && !l.pin ? '/' + slug(s + ' ' + l.name) + '/' : (l ? '/' + slug(s + ' ' + (city || l.name)) + '/' : '/' + slug(s) + '/')});
    }
    var custom = lines('lkCustom');
    svcs.forEach(function(s){
      GROUPS.forEach(function(g){
        if (!on[g.id]) return;
        (g.none || []).forEach(function(t){ push(t.replace('{s}', s), g.name, s, null); });
        locs.forEach(function(l){
          var pats = l.pin ? g.loc.filter(function(t){ return t === '{s} {l}' || t === '{s} near {l}' || t === 'best {s} in {l}'; }) : g.loc;
          pats.forEach(function(t){ push(t.replace('{s}', s).replace('{l}', l.name), g.name, s, l); });
          if (addCity && l.area && !l.pin && (g.id === 'core' || g.id === 'qual' || g.id === 'near')) pats.slice(0, g.id === 'core' ? 2 : 1).forEach(function(t){ push(t.replace('{s}', s).replace('{l}', l.name + ' ' + city), g.name, s, l); });
        });
      });
      custom.forEach(function(m){
        if (/\{service\}/i.test(m)) {
          if (/\{location\}/i.test(m)) locs.forEach(function(l){ push(m.replace(/\{service\}/gi, s).replace(/\{location\}/gi, l.name), 'Your modifiers', s, l); });
          else push(m.replace(/\{service\}/gi, s), 'Your modifiers', s, null);
        } else locs.forEach(function(l){ push(s + ' ' + m + ' in ' + l.name, 'Your modifiers', s, l); });
      });
      locs.forEach(function(l){
        if (l.pin) return;
        var url = '/' + slug(s + ' ' + l.name) + '/', n = kw.filter(function(x){ return x.p === url; }).length;
        pg.push({url: url, title: tcase(s) + ' in ' + l.full, main: norm(s + ' in ' + l.name), n: n, type: l.area ? 'Area page' : 'City page'});
        AIP.forEach(function(t){ ai.push({q: t.replace('{S}', lead(s)).replace('{L}', l.full), s: s, l: l.full}); });
      });
    });
    data = {kw: kw, pg: pg, ai: ai, svcs: svcs, locs: locs, capped: capped, pins: locs.filter(function(l){ return l.pin; }).length};
  }

  function head(cols){ $('lkHead').innerHTML = '<tr>' + cols.map(function(c){ return '<th>' + c + '</th>'; }).join('') + '</tr>'; }
  function rowsFor(){
    if (view === 'pg') return data.pg;
    if (view === 'ai') return data.ai;
    var f = norm($('lkFilter').value);
    return data.kw.filter(function(x){ return (!only || x.g === only) && (!f || x.k.indexOf(f) >= 0); });
  }
  function render(){
    $('lkS1').textContent = fmtN(data.kw.length); $('lkS2').textContent = fmtN(data.pg.length); $('lkS3').textContent = fmtN(data.ai.length);
    $('lkFind').style.display = view === 'kw' ? '' : 'none';
    if (!data.svcs.length) { say('lkNote', 'warn', '<strong>Add at least one service</strong> on the left, like "plumber" or "dental clinic".'); $('lkChips').innerHTML = ''; $('lkHead').innerHTML = ''; $('lkRows').innerHTML = ''; $('lkMore').textContent = ''; return; }
    if (!data.locs.length) say('lkNote', 'warn', '<strong>Add your city or at least one area</strong> to get local keywords. Only near me keywords can be made without a place.');
    else if (view === 'kw') say('lkNote', data.capped ? 'warn' : 'ok', data.capped ? '<strong>Stopped at ' + fmtN(MAX) + ' keywords.</strong> Use fewer services, areas or keyword types.' : '<strong>' + fmtN(data.kw.length) + ' local keywords</strong> from ' + data.svcs.length + ' service' + (data.svcs.length === 1 ? '' : 's') + ' and ' + data.locs.length + ' place' + (data.locs.length === 1 ? '' : 's') + '. Check the real search volume in Google Keyword Planner before you build pages.');
    else if (view === 'pg') say('lkNote', 'ok', '<strong>One page per service and place, at most.</strong> Build an area page only if you really serve that area and can add something unique, such as local jobs done, prices, photos or reviews. Near copies of the same page count as doorway pages under Google\'s spam policies.' + (data.pins ? ' PIN codes are kept as keywords but get no page of their own.' : ''));
    else say('lkNote', 'ok', '<strong>Ask these in ChatGPT, Gemini, Google AI Mode and Perplexity.</strong> Note whether your business is named and which sources are cited. Repeat every month to track your AI visibility.');
    var counts = {}; data.kw.forEach(function(x){ counts[x.g] = (counts[x.g] || 0) + 1; });
    $('lkChips').innerHTML = view !== 'kw' ? '' : '<button type="button" class="chip' + (only ? '' : ' on') + '" data-g="">All ' + fmtN(data.kw.length) + '</button>' + Object.keys(counts).map(function(g){ return '<button type="button" class="chip' + (only === g ? ' on' : '') + '" data-g="' + esc(g) + '">' + esc(g) + ' ' + fmtN(counts[g]) + '</button>'; }).join('');
    var r = rowsFor(), html;
    if (view === 'kw') { head(['Keyword', 'Type', 'Target page']); html = r.slice(0, SHOW).map(function(x){ return '<tr><td class="k">' + esc(x.k) + '</td><td class="s">' + esc(x.g) + '</td><td class="s">' + esc(x.p) + '</td></tr>'; }); }
    else if (view === 'pg') { head(['Page URL', 'Title idea', 'Main keyword', 'Keywords', 'Type']); html = r.slice(0, SHOW).map(function(x){ return '<tr><td class="k">' + esc(x.url) + '</td><td>' + esc(x.title) + '</td><td class="s">' + esc(x.main) + '</td><td class="s">' + x.n + '</td><td class="s">' + x.type + '</td></tr>'; }); }
    else { head(['Prompt to test', 'Service', 'Place']); html = r.slice(0, SHOW).map(function(x){ return '<tr><td class="k">' + esc(x.q) + '</td><td class="s">' + esc(x.s) + '</td><td class="s">' + esc(x.l) + '</td></tr>'; }); }
    $('lkRows').innerHTML = html.join('') || '<tr><td colspan="5">Nothing matches this filter.</td></tr>';
    $('lkMore').textContent = r.length > SHOW ? 'Showing the first ' + SHOW + ' of ' + fmtN(r.length) + '. Copy or download to get them all.' : '';
  }
  function run(){ build(); if (only && !data.kw.some(function(x){ return x.g === only; })) only = ''; render(); }

  document.querySelectorAll('#lkTabs button').forEach(function(b){
    b.addEventListener('click', function(){ view = b.getAttribute('data-v'); document.querySelectorAll('#lkTabs button').forEach(function(x){ x.classList.toggle('on', x === b); }); render(); });
  });
  $('lkChips').addEventListener('click', function(e){ var b = e.target.closest('button[data-g]'); if (!b) return; only = b.getAttribute('data-g'); render(); });
  ['lkSvc', 'lkCity', 'lkArea', 'lkCustom'].forEach(function(i){ $(i).addEventListener('input', run); });
  ['lkAddCity', 'lkG_core', 'lkG_near', 'lkG_qual', 'lkG_price', 'lkG_urg', 'lkG_q'].forEach(function(i){ $(i).addEventListener('change', run); });
  $('lkFilter').addEventListener('input', render);
  $('lkCopy').onclick = function(){
    var r = rowsFor(); if (!r.length) return;
    copyText(r.map(function(x){ return view === 'kw' ? x.k : view === 'ai' ? x.q : x.url + '\t' + x.title + '\t' + x.main; }).join('\n'), 'toast');
  };
  function cq(s){ return '"' + String(s).replace(/"/g, '""') + '"'; }
  $('lkCsv').onclick = function(){
    var r = rowsFor(); if (!r.length) return;
    var h = view === 'kw' ? ['Keyword', 'Type', 'Service', 'Location', 'Target page'] : view === 'pg' ? ['Page URL', 'Title idea', 'Main keyword', 'Keywords', 'Type'] : ['Prompt', 'Service', 'Place'];
    var out = [h.join(',')].concat(r.map(function(x){ return (view === 'kw' ? [x.k, x.g, x.s, x.l, x.p] : view === 'pg' ? [x.url, x.title, x.main, x.n, x.type] : [x.q, x.s, x.l]).map(cq).join(','); }));
    download(view === 'kw' ? 'local-keywords.csv' : view === 'pg' ? 'local-page-plan.csv' : 'local-ai-prompts.csv', '﻿' + out.join('\r\n'), 'text/csv');
  };
  window.__lk = {data: function(){ return data; }};
  run();
''',
        content=f'''
    <h2>What Is a Local Keyword Generator?</h2>
    <p>Local keywords are the searches people type when they want a business close to them, such as "ac repair in baner", "plumber near me" or "best dentist in kothrud". They mix a service with a place, or with words like near me, best, price and open now.</p>
    <p>Writing these by hand for every service and every area takes hours, and you always miss some. This local keyword generator does it in a second. It mixes each service with your city, your areas and your PIN codes, adds the modifiers people really use, groups the result by search intent and shows which page on your site should target each keyword. It also writes the questions locals now ask AI assistants, so you can check whether ChatGPT or Google AI Mode names your business. Everything runs in your browser.</p>

    <h2>How to Use the Local Keyword Generator</h2>
    <ol>
      <li><strong>List your services</strong> the way customers say them, one per line. "AC repair" beats "HVAC maintenance solutions".</li>
      <li><strong>Add your main city</strong> and every area, suburb or PIN code you really serve.</li>
      <li><strong>Pick the keyword types</strong> you want, and add your own modifiers such as "for home" or a full pattern with <code>{{service}}</code> and <code>{{location}}</code>.</li>
      <li><strong>Filter by type</strong> using the chips, then copy the list or download a CSV.</li>
      <li><strong>Paste the list into Google Keyword Planner</strong> to see real monthly volumes, and keep the ones people search.</li>
      <li><strong>Open the Page Plan</strong> to see which page each group belongs to, and the AI Prompts tab to test your AI visibility.</li>
    </ol>

    <h2>Local Keyword Types and When to Use Them</h2>
    <div style="overflow-x:auto"><table class="lim">
      {th('Type', 'Example', 'What the searcher wants', 'Where to use it')}
      <tbody>
        <tr><td>Service + place</td><td>ac repair in baner</td><td>A provider in that area</td><td>Page title, H1 and URL of the area or city page</td></tr>
        <tr><td>Near me</td><td>ac repair near me</td><td>The closest option, now</td><td>Your Google Business Profile. Do not stuff "near me" into page text</td></tr>
        <tr><td>Best and top rated</td><td>best ac repair in pune</td><td>Comparing options</td><td>Reviews, ratings and proof on the page</td></tr>
        <tr><td>Price and cost</td><td>ac service cost in pune</td><td>Budget before calling</td><td>A clear price section or price list</td></tr>
        <tr><td>Urgent and open now</td><td>emergency ac repair in kothrud</td><td>Help today</td><td>Opening hours, call button, same day promise</td></tr>
        <tr><td>Questions</td><td>how much does ac repair cost in pune</td><td>A direct answer</td><td>FAQ section, which also helps AI answers</td></tr>
      </tbody>
    </table></div>

    <h2>Tips for Using Local Keywords Well</h2>
    <ul>
      <li><strong>Near me keywords are won by your profile, not your text.</strong> Google says local results mainly depend on relevance, distance and prominence, and asks you to provide complete and detailed business info. See <a href="https://support.google.com/business/answer/7091?hl=en" {EXT}>how to improve your local ranking</a>.</li>
      <li><strong>Group, do not multiply.</strong> Twenty keywords about AC repair in Baner belong on one strong page, not twenty thin ones.</li>
      <li><strong>Avoid doorway pages.</strong> Google's <a href="https://developers.google.com/search/docs/essentials/spam-policies" {EXT}>spam policies</a> list pages targeted at specific regions or cities that funnel users to one page. Each area page needs real local content.</li>
      <li><strong>Keep your business name clean.</strong> Put keywords in your services, description and website, not in the name on your profile.</li>
      <li><strong>Test the AI prompts monthly.</strong> AI answers change often, and reviews, citations and clear FAQs tend to decide who gets named.</li>
    </ul>

    <h2>Turn Keywords Into Rankings</h2>
    <p>Once you have your list, read <a href="{B}how-to-rank-higher-on-google-maps-2026/">how to rank higher on Google Maps</a>, compare paid options in <a href="{B}best-keyword-research-tools-compared/">best keyword research tools compared</a>, and learn which terms to chase first in <a href="{B}search-volume-vs-keyword-difficulty/">search volume vs keyword difficulty</a>. Then help Google read your area pages with the <a href="https://brandella.in/tools/schema-generators/local-business-schema-generator/">Local Business Schema Generator</a>.</p>
''',
        faqs=[
            ("What are local keywords?", "Local keywords are searches that include a place or a local intent, such as a city, an area, a PIN code or the words near me. People who search them usually want to visit, call or book soon, so they convert better than broad keywords."),
            ("Should I put near me in my page titles?", "Usually not. Google works out the searcher's location for near me searches and ranks nearby businesses based on relevance, distance and prominence. A complete Business Profile, reviews and pages that name your real areas help far more than repeating near me."),
            ("How many area pages should I create?", "Only as many as you can make genuinely useful. Build a page for an area you truly serve when you can add local details such as jobs done there, prices, photos or reviews. Many near identical city pages can be treated as doorway pages."),
            ("Does this tool show search volume?", "No. It builds the full list of local keyword ideas in your browser without any API. Paste the list into Google Keyword Planner or your SEO tool to see monthly volumes, then keep the keywords people actually search."),
        ],
        related=[("How to Rank Higher on Google Maps in 2026", "how-to-rank-higher-on-google-maps-2026"), ("Best Keyword Research Tools Compared", "best-keyword-research-tools-compared"),
                 ("Search Volume vs Keyword Difficulty", "search-volume-vs-keyword-difficulty"), ("Google Business Profile Complete Guide for Beginners", "google-my-business-profile-complete-guide-beginners")],
    ))

    for t in TOOLS[_n:]:
        t['cat'] = 'local-seo-tools'; t['updated'] = '2026-12-12'
