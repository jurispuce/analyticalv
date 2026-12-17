#!/usr/bin/env python3
"""Builds the Netlify site (Latvian at /, English at /en/, four service pages per language)
and preview/analytica-site.html, one file holding every page as a switchable view."""
import re, json, pathlib, sys
root = pathlib.Path(__file__).parent
sys.path.insert(0, str(root/'src'))
from pages import PAGES, ORDER, UI, PRIVACY
from mk397 import MK, PATHS as MK_PATHS
PRICING = json.loads((root/'src/mk397_pricing.json').read_text())

SITE = 'https://analytica.lv'  # the domain the site will be served from; used for canonical links, sitemap and structured data
LANGS = ['lv', 'en']
css = (root/'src/style.css').read_text()
fonts = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;500;600&family=Source+Sans+3:wght@400;600&display=swap">'

def inner(name, ink_class=True):
    s = (root/'assets'/name).read_text()
    m = re.search(r'<svg[^>]*viewBox="([^"]+)"[^>]*>(.*)</svg>', s, re.S)
    content = re.sub(r'<title>.*?</title>', '', m.group(2))
    if ink_class: content = content.replace('fill="#58595b"', 'class="logo-ink"')
    return m.group(1), content
vb, logo = inner('analytica-logo.svg')
_, icon_rev = inner('analytica-icon-reversed.svg', False)

HOME = {
 'lv': dict(title='ISO 27001 ieviešana, drošības auditi, MK 397 atbilstība | Analytica', locale='lv_LV',
   desc='Analytica kopš 2006. gada: drošības auditi, ISO 27001 ieviešana, MK 397 atbilstība un kiberdrošības pārvaldnieks kā pakalpojums. Iekļauta Aizsardzības ministrijas kiberdrošības auditoru sarakstā.'),
 'en': dict(title='Analytica | Security audits, ISO 27001 and cybersecurity compliance in Latvia', locale='en_GB',
   desc='Analytica is a Latvian cybersecurity firm, working since 2006: security audits, ISO 27001 implementation, compliance with Cabinet Regulation 397 and cybersecurity manager as a service.'),
}
SWITCH = {'lv': ('en', 'EN', 'In English'), 'en': ('lv', 'LV', 'Latviešu valodā')}

THANKS = {'lv': dict(path='/paldies/', title='Paldies | Analytica', h1='Paldies, ziņa ir saņemta.', p='Atbildēsim, cik drīz vien iespējams.', back='Uz sākumlapu'),
          'en': dict(path='/en/thank-you/', title='Thank you | Analytica', h1='Thank you, we have your message.', p='We will reply as soon as we can.', back='Back to the home page')}

def path(page, lang):
    if page == 'thanks': return THANKS[lang]['path']
    if page == 'privacy': return PRIVACY['path'][lang]
    if page in MK_PATHS: return MK_PATHS[page][lang]
    return ('/' if lang == 'lv' else '/en/') if page == 'home' else PAGES[page]['path'][lang]

def home_body(lang):
    f = 'src/body.lv.html' if lang == 'lv' else 'src/body.html'
    return (root/f).read_text().replace('@@LOGO@@', f'<svg viewBox="{vb}" role="img" aria-label="Analytica LV">{logo}</svg>').replace('@@ICON_REVERSED@@', icon_rev)

def service_body(page, lang):
    """Header, contact block and footer are taken from the home page so they stay identical."""
    h = home_body(lang); c = PAGES[page][lang]; ui = UI[lang]
    header = h[:h.index('<main')]
    header = re.sub(r'href="#top"', 'href="@@P:home@@"', header)
    header = re.sub(r'href="#(services|expertise|experience|partners)"', r'href="@@P:home@@#\1"', header)
    tail = h[h.index('  <section class="contact"'):]
    li = lambda xs: '\n'.join(f'          <li>{x}</li>' for x in xs)
    st_title, numbered, st = c['steps']
    others = '\n'.join(f'        <li><a href="@@P:{k}@@">{PAGES[k][lang]["name"]}</a></li>' for k in ORDER if k != page)
    return header + f'''<main id="top">
  <section class="page-hero">
    <div class="wrap">
      <a class="back" href="@@P:home@@#services">← {ui['back']}</a>
      <p class="eyebrow">{ui['eyebrow']}</p>
      <h1>{c['h1']}</h1>
      <p class="lead">{c['lead']}</p>
      <div class="cta"><a class="btn btn-primary" href="#contact">{ui['cta']}</a></div>
    </div>
  </section>
  <section class="section">
    <div class="wrap">
      <div class="two">
        <div class="block"><h2>{c['who'][0]}</h2><ul class="plain">
{li(c['who'][1])}
        </ul></div>
        <div class="block"><h2>{c['get'][0]}</h2><ul class="plain">
{li(c['get'][1])}
        </ul></div>
      </div>
    </div>
  </section>
  <section class="section raised">
    <div class="wrap">
      <div class="section-head"><h2>{st_title}</h2></div>
      <ol class="steps{' numbered' if numbered else ''}">
''' + '\n'.join(f'        <li><h3>{t}</h3><p>{d}</p></li>' for t, d in st) + f'''
      </ol>
    </div>
  </section>
  <section class="section">
    <div class="wrap">
      <p class="proof">{c['proof']}</p>
      <div class="section-head"><h2>{ui['faq']}</h2></div>
      <div class="faq">
''' + '\n'.join(f'        <div><h3>{q}</h3><p>{a}</p></div>' for q, a in c['faq']) + f'''
      </div>
      <div class="block"><h2>{ui['other']}</h2><ul class="others">
{others}
      </ul></div>
    </div>
  </section>
''' + tail

def thanks_body(lang):
    h = home_body(lang); t = THANKS[lang]
    header = h[:h.index('<main')]
    header = re.sub(r'href="#top"', 'href="@@P:home@@"', header)
    header = re.sub(r'href="#(services|expertise|experience|partners|contact)"', r'href="@@P:home@@#\1"', header)
    footer = h[h.index('<footer'):]
    return header + f'''<main id="top">
  <section class="thanks">
    <div class="wrap">
      <h1>{t['h1']}</h1>
      <p class="lead">{t['p']}</p>
      <a class="btn btn-quiet" href="@@P:home@@">{t['back']}</a>
    </div>
  </section>
</main>

''' + footer

def privacy_body(lang):
    h = home_body(lang); c = PRIVACY[lang]
    header = h[:h.index('<main')]
    header = re.sub(r'href="#top"', 'href="@@P:home@@"', header)
    header = re.sub(r'href="#(services|expertise|experience|partners|contact)"', r'href="@@P:home@@#\1"', header)
    footer = h[h.index('<footer'):]
    def block(b): return '<ul>' + ''.join(f'<li>{x}</li>' for x in b) + '</ul>' if isinstance(b, list) else f'<p>{b}</p>'
    secs = '\n'.join(f'        <section><h2>{t}</h2>' + ''.join(block(b) for b in bs) + '</section>' for t, bs in c['sections'])
    return header + f'''<main id="top">
  <section class="page-hero">
    <div class="wrap">
      <h1>{c['h1']}</h1>
      <p class="lead">{c['lead']}</p>
      <p class="updated">{c['updated']}</p>
    </div>
  </section>
  <section class="section">
    <div class="wrap">
      <div class="doc">
{secs}
      </div>
    </div>
  </section>
</main>

''' + footer

MK_KIND = {'mk397': 'overview', 'mk397process': 'process', 'mk397offer': 'offer'}

def chrome(lang, with_contact):
    """Header and page end taken from the home page, with section links pointing back to it."""
    h = home_body(lang)
    header = h[:h.index('<main')]
    header = re.sub(r'href="#top"', 'href="@@P:home@@"', header)
    keep = 'services|expertise|experience|partners' + ('' if with_contact else '|contact')
    header = re.sub(r'href="#(' + keep + ')"', r'href="@@P:home@@#\1"', header)
    tail = h[h.index('  <section class="contact"'):] if with_contact else '</main>\n\n' + h[h.index('<footer'):]
    return header, tail

def mk_body(page, lang, preview=False):
    kind = MK_KIND[page]; c = MK[lang][kind]; t = MK[lang]['tabs']; o = MK[lang]['offer']
    header, tail = chrome(lang, with_contact=(kind != 'offer'))
    tab = lambda k, label: f'<a href="@@P:{k}@@"' + (' aria-current="page"' if k == page else '') + f'>{label}</a>'
    sub = f'''<nav class="subnav" aria-label="{t[0]}">
  <div class="wrap"><span class="label">{t[0]}</span>{tab('mk397', t[1])}{tab('mk397process', t[2])}{tab('mk397offer', t[3])}</div>
</nav>
'''
    li = lambda xs: ''.join(f'<li>{x}</li>' for x in xs)
    if kind == 'overview':
        faq = PAGES['mk397'][lang]['faq']; ui = UI[lang]
        main = f'''  <section class="page-hero">
    <div class="wrap">
      <p class="eyebrow">{c['eyebrow']}</p>
      <h1>{c['h1']}</h1>
      <p class="lead">{c['lead']}</p>
      <div class="cta"><a class="btn btn-primary" href="@@P:mk397offer@@">{c['cta1']}</a><a class="btn btn-quiet" href="@@P:mk397process@@">{c['cta2']}</a></div>
    </div>
  </section>
  <section class="section">
    <div class="wrap">
      <div class="section-head"><h2>{c['parts_h2']}</h2><p>{c['parts_p']}</p></div>
      <div class="parts">
''' + '\n'.join(f'        <article class="part"><div><h3>{n}</h3><p class="by">{by}</p></div><p>{d}</p></article>' for n, by, d in c['parts']) + f'''
      </div>
    </div>
  </section>
  <section class="section raised">
    <div class="wrap">
      <div class="section-head"><h2>{c['req_h2']}</h2></div>
      <div class="table-wrap"><table class="req">
        <thead><tr>{''.join(f'<th>{x}</th>' for x in c['req_head'])}</tr></thead>
        <tbody>
''' + '\n'.join(f'          <tr><td>{a}</td><td>{b}</td><td>{w}</td></tr>' for a, b, w in c['req']) + f'''
        </tbody>
      </table></div>
      <p class="note-box">{c['indep']}</p>
    </div>
  </section>
  <section class="section">
    <div class="wrap">
      <p class="proof">{c['proof']}</p>
      <div class="cta"><a class="btn btn-primary" href="@@P:mk397offer@@">{c['cta1']}</a><a class="btn btn-quiet" href="@@P:mk397process@@">{c['cta2']}</a></div>
      <div class="section-head"><h2>{ui['faq']}</h2></div>
      <div class="faq">
''' + '\n'.join(f'        <div><h3>{q}</h3><p>{a}</p></div>' for q, a in faq) + '''
      </div>
    </div>
  </section>
'''
    elif kind == 'process':
        main = f'''  <section class="page-hero">
    <div class="wrap">
      <h1>{c['h1']}</h1>
      <p class="lead">{c['lead']}</p>
    </div>
  </section>
  <section class="section">
    <div class="wrap">
      <div class="section-head"><h2>{c['onboard_h2']}</h2></div>
      <ol class="steps numbered">
''' + '\n'.join(f'        <li><h3>{a}</h3><p>{b}</p></li>' for a, b in c['onboard']) + f'''
      </ol>
    </div>
  </section>
  <section class="section raised">
    <div class="wrap">
      <div class="section-head"><h2>{c['cycle_h2']}</h2></div>
      <div class="cycle">
''' + '\n'.join(f'        <div><h3>{a}</h3><ul class="plain">{li(xs)}</ul></div>' for a, xs in c['cycle']) + f'''
      </div>
    </div>
  </section>
  <section class="section">
    <div class="wrap">
      <div class="section-head"><h2>{c['roles_h2']}</h2></div>
      <div class="table-wrap"><table class="req roles">
        <thead><tr>{''.join(f'<th>{x}</th>' for x in c['roles_head'])}</tr></thead>
        <tbody>
''' + '\n'.join('          <tr>' + ''.join(f'<td>{x}</td>' for x in r) + '</tr>' for r in c['roles']) + f'''
        </tbody>
      </table></div>
      <div class="section-head"><h2>{c['auto_h2']}</h2></div>
      <div class="two">
''' + '\n'.join(f'        <div class="block"><h2>{a}</h2><ul class="plain">{li(xs)}</ul></div>' for a, xs in c['auto']) + f'''
      </div>
      <div class="cta"><a class="btn btn-primary" href="@@P:mk397offer@@">{c['next']}</a></div>
    </div>
  </section>
'''
    else:
        f = c['f']; P = dict(PRICING) if PRICING['published'] else None
        show_pt = bool(P) and (PRICING['pentest']['published'] or preview)
        if P and not show_pt: P.pop('pentest')
        if P and show_pt: P['pentest'] = dict(PRICING['pentest'], sample=not PRICING['pentest']['published'])
        cfg = {'lines': c['lines'], 'selfdetail': c['selfdetail'], 'price': c['price'], 'pt': c['pentest'], 'lang': lang, 'unit': c['hours'][2], 'pricing': P}
        st = c['status']
        status = f'<fieldset><legend>{st[0]}</legend><div class="opts">' + ''.join(f'<label class="opt"><input type="radio" name="status" value="{v}"{" checked" if i == 0 else ""}><span>{l}</span></label>' for i, (v, l) in enumerate(st[2])) + f'</div><p class="hint">{st[1]}</p></fieldset>'
        comp = f'<fieldset><legend>{c["comp"][0]}</legend><div class="checks">' + ''.join(f'<label class="check"><input type="checkbox" name="{n}" value="yes"{" checked" if on else ""}><span><strong>{l}</strong><span class="hint">{h.replace("{mh}", str(PRICING["manager_hours"]))}</span></span></label>' for n, l, h, on in c['comp'][1]) + '</div></fieldset>'
        hr = PRICING['hours']
        hours = f'<fieldset><legend>{c["hours"][0]}</legend><div class="slider"><input type="range" name="hours" min="{hr["min"]}" max="{hr["max"]}" step="1" value="{hr["default"]}" aria-label="{c["hours"][0]}"><output class="hours-out">{hr["default"]} {c["hours"][2]}</output></div><p class="hint">{c["hours"][1]}</p></fieldset>'
        pt = c['pentest']
        def eur(n): return f'{n:,.0f}'.replace(',', '\u00a0') + '\u00a0EUR'
        ay = PRICING['audit_yearly']
        fill = lambda h: h.replace('{aw}', eur(ay['with_wingman'])).replace('{ao}', eur(ay['without_wingman'])).replace('{tr}', eur(PRICING['training_yearly']))
        extra_checks = ''.join(f'<label class="check"><input type="checkbox" name="{n}" value="yes"{" checked" if on else ""}><span><strong>{l}</strong><span class="hint">{fill(h)}</span></span></label>' for n, l, h, on in c['extra'][1])
        pentest = f'<fieldset><legend>{c["extra"][0]}</legend><div class="checks">{extra_checks}</div></fieldset>'
        if show_pt:
            X = PRICING['pentest']; pct = int(X['retest_share'] * 100)
            rows = ''.join((f'<label class="count"><span>{pt["items"][i["key"]]}</span><input type="number" name="pt_{i["key"]}" min="0" max="50" step="1" value="{i["default"]}" inputmode="numeric"></label>' if i['count'] else f'<label class="count"><span>{pt["items"][i["key"]]}</span><input type="checkbox" name="pt_{i["key"]}" value="yes"></label>') for i in X['items'])
            mrows = ''.join(f'<tr><td>{pt["items"][i["key"]]}</td><td>{i["credits"]}' + (f' {pt["m_each"]}' if i['count'] else '') + '</td></tr>' for i in X['items'])
            price_txt = (f'{X["credit_price"]:.2f}'.replace('.', ',' if lang == 'lv' else '.')) + ' EUR'
            badge = '' if X['published'] else f'<span class="sample">{pt["sample"]}</span>'
            pentest = f'''<fieldset><legend>{c['extra'][0]}</legend>
              <div class="checks">{extra_checks}<label class="check"><input type="checkbox" name="pentest" value="yes"><span><strong>{pt['enable']}</strong><span class="hint">{pt['enable_hint']}</span></span></label></div>
              <div class="pt-scope" hidden>
                {badge}
                <p class="pt-h">{pt['scope']}</p>
                <div class="counts">{rows}</div>
                <p class="pt-rec"></p>
                <label class="count credits"><span>{pt['credits']}</span><input type="number" name="pt_credits" min="0" max="2000" step="1" value="0" inputmode="numeric"></label>
                <button type="button" class="linklike pt-reset">{pt['reset']}</button>
                <details class="method"><summary>{pt['method']}</summary>
                  <div class="table-wrap"><table class="req"><thead><tr><th>{pt['m_item']}</th><th>{pt['m_credits']}</th></tr></thead><tbody>{mrows}<tr><td>{pt['m_retest']}</td><td>+{pct}%</td></tr></tbody></table></div>
                  <p class="hint">{pt['m_unit']}. {pt['m_price']}: {price_txt}.</p>
                </details>
              </div>
            </fieldset>'''
        L = c['lines']
        fallback = ''.join(f'<li><strong>{L[k][0]}</strong></li>' for k in ('wingman', 'friendlyflare', 'hours', 'self', 'risk'))
        main = f'''  <section class="page-hero">
    <div class="wrap">
      <h1>{c['h1']}</h1>
      <p class="lead">{c['lead']}</p>
    </div>
  </section>
  <section class="section">
    <div class="wrap">
      <form class="offer" name="mk397-offer" method="POST" action="@@P:thanks@@" data-netlify="true" netlify-honeypot="bot-field" data-preview-note="{f['preview']}" data-configurator>
        <script type="application/json">{json.dumps(cfg, ensure_ascii=False)}</script>
        <input type="hidden" name="form-name" value="mk397-offer">
        <input type="hidden" name="language" value="{lang}">
        <input type="hidden" name="package" value="">
        <input type="hidden" name="estimate" value="">
        <div class="cfg">
          <div class="cfg-inputs">
            {status}
            {comp}
            {hours}
            {pentest}
          </div>
          <aside class="cfg-summary" aria-live="polite">
            <h2>{c['sum_h2']}</h2>
            <ul class="cfg-list">{fallback}</ul>
            <div class="price"><p class="hint">{c['price']['vat']}</p></div>
          </aside>
        </div>
        <div class="offer-form">
          <div class="section-head"><h2>{c['form_h2']}</h2><p>{c['form_p']}</p></div>
          <p class="trap"><label>{f['trap']} <input name="bot-field" tabindex="-1" autocomplete="off"></label></p>
          <label>{f['org']}<input type="text" name="organisation" autocomplete="organization" required></label>
          <label>{f['name']}<input type="text" name="name" autocomplete="name" required></label>
          <label>{f['email']}<input type="email" name="email" autocomplete="email" required></label>
          <label>{f['phone']}<input type="tel" name="phone" autocomplete="tel"></label>
          <label>{f['msg']}<textarea name="message" rows="4"></textarea></label>
          <button class="btn btn-primary" type="submit">{f['send']}</button>
          <p class="hint">{f['note']} <a href="@@P:privacy@@">{f['privacy']}</a></p>
          <p class="form-status" role="status" hidden></p>
        </div>
      </form>
    </div>
  </section>
'''
    return header + sub + '<main id="top">\n' + main + tail

def body(page, lang, preview=False):  # preview=True also shows parts whose prices are not confirmed yet
    if page == 'home': return home_body(lang)
    if page == 'thanks': return thanks_body(lang)
    if page == 'privacy': return privacy_body(lang)
    if page in MK_KIND: return mk_body(page, lang, preview)
    return service_body(page, lang)
def meta(page, lang):
    if page == 'home': return HOME[lang]
    if page == 'thanks': return dict(THANKS[lang], desc='')
    if page == 'privacy': return PRIVACY[lang]
    if page == 'mk397': return dict(PAGES['mk397'][lang], title=MK[lang]['overview']['title'], desc=MK[lang]['overview']['desc'])
    if page in MK_KIND: return MK[lang][MK_KIND[page]]
    return PAGES[page][lang]
strip = lambda s: re.sub(r'<[^>]+>', '', s)

def jsonld(page, lang):
    m = meta(page, lang)
    org = {"@type": "ProfessionalService", "@id": SITE + "/#organization", "name": "Analytica", "legalName": "SIA Analytica",
        "url": SITE + path('home', lang), "logo": SITE + "/assets/analytica-logo.svg", "foundingDate": "2006", "telephone": "+37167471283",
        "address": {"@type": "PostalAddress", "streetAddress": "Dzeņu iela 3", "addressLocality": "Sigulda", "postalCode": "LV-2150", "addressCountry": "LV"},
        "areaServed": [{"@type": "Country", "name": "Latvia"}, "Europe"],
        "knowsAbout": ["ISO/IEC 27001", "MK noteikumi Nr. 397", "Nacionālās kiberdrošības likums", "NIS 2", "DORA", "penetration testing"]}
    if page == 'home':
        org.update({"description": m['desc'], "inLanguage": lang, "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Services", "itemListElement": [
            {"@type": "Offer", "itemOffered": {"@type": "Service", "name": PAGES[k][lang]['name'], "url": SITE + path(k, lang)}} for k in ORDER]}})
        graph = [org]
    elif page in ('privacy', 'mk397process', 'mk397offer'):
        graph = [org]
    else:
        graph = [org,
          {"@type": "Service", "name": m['name'], "description": m['desc'], "url": SITE + path(page, lang), "inLanguage": lang, "provider": {"@id": SITE + "/#organization"}, "areaServed": {"@type": "Country", "name": "Latvia"}},
          {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in m['faq']]}]
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)

MENU_JS = """<script>
/* Phone menu: close it after a link is chosen, on a tap outside, or on Escape. */
(function () {
  function closeAll(except) { document.querySelectorAll('details.menu[open]').forEach(function (d) { if (d !== except) d.open = false; }); }
  document.addEventListener('click', function (e) {
    var inside = e.target.closest('details.menu');
    if (inside && e.target.closest('.menu-panel a')) inside.open = false;
    closeAll(inside);
  });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') closeAll(); });
})();
</script>
"""
CFG_JS = """<script>
/* MK 397 offer configurator: composes the package and the approximate cost from the choices. */
(function () {
  document.querySelectorAll('form[data-configurator]').forEach(function (form) {
    var cfg = JSON.parse(form.querySelector('script[type="application/json"]').textContent), P = cfg.pricing, L = cfg.lines, PT = P && P.pentest;
    var list = form.querySelector('.cfg-list'), price = form.querySelector('.price'), range = form.querySelector('input[name="hours"]'), out = form.querySelector('.hours-out');
    var scope = form.querySelector('.pt-scope'), credits = form.querySelector('input[name="pt_credits"]'), rec = form.querySelector('.pt-rec'), manual = false;
    function q(n) { return form.querySelector('input[name="' + n + '"]'); }
    function on(n) { var el = q(n); return !!(el && el.checked); }
    function money(n) {
      var s = (Math.round(n * 100) % 100 === 0) ? String(Math.round(n)) : n.toFixed(2);
      var parts = s.split('.'); parts[0] = parts[0].replace(/\\B(?=(\\d{3})+(?!\\d))/g, '\\u00a0');
      return parts.join(cfg.lang === 'lv' ? ',' : '.') + '\\u00a0' + P.currency;
    }
    function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; e.textContent = text; return e; }
    function recommended() {
      var sum = 0;
      PT.items.forEach(function (i) { var f = q('pt_' + i.key); if (!f) return; sum += i.count ? Math.max(0, Math.floor(Number(f.value) || 0)) * i.credits : (f.checked ? i.credits : 0); });
      return Math.ceil(sum * (1 + PT.retest_share));
    }
    function update(ev) {
      var t = ev && ev.target;
      if (t && t.name === 'manager' && t.checked && P && Number(range.value) < P.manager_hours) range.value = P.manager_hours;
      if (t && t.name === 'pt_credits') manual = true;
      var st = form.querySelector('input[name="status"]:checked'), status = st ? st.value : 'unknown';
      var w = on('wingman'), ff = on('friendlyflare'), au = on('audit'), tr = on('training'), mg = on('manager'), pt = !!PT && on('pentest'), h = Number(range.value);
      var n = 0;
      if (PT && scope) {
        scope.hidden = !pt;
        var r = recommended();
        if (!manual) credits.value = r;
        n = Math.max(0, Math.floor(Number(credits.value) || 0));
        rec.textContent = cfg.pt.rec + ': ' + r + ' ' + cfg.pt.unit;
      }
      var items = [];
      if (w) items.push(L.wingman);
      if (ff) items.push(L.friendlyflare);
      if (h > 0) items.push([L.hours[0], L.hours[1].replace('{h}', h)]);
      if (mg) items.push(L.manager);
      items.push([L.self[0], cfg.selfdetail[status] + '.' + (w ? L.self[1] : L.self[2])]);
      items.push([L.risk[0], w ? L.risk[1] : L.risk[2]]);
      if (au) items.push([L.audit[0], w ? L.audit[1] : L.audit[2]]);
      if (tr) items.push(L.training);
      if (pt && n > 0) items.push([L.pentest[0], L.pentest[1].replace('{n}', n)]);
      list.textContent = '';
      items.forEach(function (it) { var li = document.createElement('li'); li.appendChild(el('strong', '', it[0])); li.appendChild(el('span', '', it[1])); list.appendChild(li); });
      out.textContent = h + ' ' + cfg.unit + (P ? ' · ' + money(h * P.hour_rate) : '');
      var est = '';
      price.textContent = '';
      if (P) {
        var monthly = (w ? P.wingman_monthly : 0) + (ff ? P.friendlyflare_monthly : 0) + h * P.hour_rate;
        var audit = au ? (w ? P.audit_yearly.with_wingman : P.audit_yearly.without_wingman) : 0, training = tr ? P.training_yearly : 0, pentest = pt ? n * PT.credit_price : 0;
        var yearly = monthly * 12 + audit + training + pentest, perMonth = yearly / 12;
        var mo = ' / ' + cfg.price.per_month, yr = ' / ' + cfg.price.per_year;
        price.appendChild(el('span', 'sample', cfg.price.approx));
        price.appendChild(el('p', 'amount', money(Math.round(perMonth * 100) / 100) + ' ' + cfg.price.monthly));
        var br = document.createElement('ul'); br.className = 'breakdown';
        function row(a, b) { var li = document.createElement('li'); li.appendChild(el('span', '', a)); li.appendChild(el('span', '', b)); br.appendChild(li); }
        if (w) row(L.wingman[0], money(P.wingman_monthly) + mo);
        if (ff) row(L.friendlyflare[0], money(P.friendlyflare_monthly) + mo);
        if (h > 0) row(L.hours[0] + ', ' + h + ' h', money(h * P.hour_rate) + mo);
        if (au) row(cfg.price.audit, money(audit) + yr);
        if (tr) row(cfg.price.training, money(training) + yr);
        if (pt && n > 0) row(cfg.price.pentest + ', ' + n, money(pentest) + yr);
        row(cfg.price.total, money(yearly));
        price.appendChild(br);
        price.appendChild(el('p', 'hint', cfg.price.spread + ' ' + cfg.price.vat));
        est = money(Math.round(perMonth * 100) / 100) + ' ' + cfg.price.monthly + '; ' + cfg.price.total + ' ' + money(yearly)
          + ' (' + [w && 'Wingman', ff && 'FriendlyFlare', h + ' h', au && cfg.price.audit + ' ' + money(audit), tr && cfg.price.training + ' ' + money(training), pt && n > 0 && cfg.price.pentest + ' ' + n + ' = ' + money(pentest)].filter(Boolean).join(', ') + ')';
      } else {
        price.appendChild(el('p', 'hint', cfg.price.vat));
      }
      form.querySelector('input[name="package"]').value = (st ? st.nextElementSibling.textContent : '') + ' || ' + items.map(function (i) { return i[0] + ': ' + i[1]; }).join(' | ');
      form.querySelector('input[name="estimate"]').value = est;
    }
    var reset = form.querySelector('.pt-reset');
    if (reset) reset.addEventListener('click', function () { manual = false; update(); });
    form.addEventListener('change', update); form.addEventListener('input', update); update();
  });
})();
</script>
"""
ALL = ['home'] + ORDER + ['mk397process', 'mk397offer', 'privacy']
LINK = re.compile(r'(href|action)="@@P:(\w+)@@(?:#(\w+))?"')

# --- Netlify pages ---
for page in ALL + ['thanks']:
    for lang in LANGS:
        m = meta(page, lang); other, label, aria = SWITCH[lang]
        b = body(page, lang).replace('@@LANG@@', f'<a class="lang" href="{path(page, other)}" lang="{other}" hreflang="{other}" aria-label="{aria}">{label}</a>')
        b = LINK.sub(lambda x: f'{x.group(1)}="{path(x.group(2), lang)}{"#" + x.group(3) if x.group(3) else ""}"', b)
        if page == 'thanks': head_extra = '<meta name="robots" content="noindex">'
        else: head_extra = f'<script type="application/ld+json">{jsonld(page, lang)}</script>'
        out = root/path(page, lang).strip('/')/'index.html'
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{m['title']}</title>
<meta name="description" content="{m['desc']}">
<link rel="canonical" href="{SITE}{path(page, lang)}">
<link rel="alternate" hreflang="lv" href="{SITE}{path(page, 'lv')}">
<link rel="alternate" hreflang="en" href="{SITE}{path(page, 'en')}">
<link rel="alternate" hreflang="x-default" href="{SITE}{path(page, 'lv')}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Analytica">
<meta property="og:title" content="{m['title']}">
<meta property="og:description" content="{m['desc']}">
<meta property="og:url" content="{SITE}{path(page, lang)}">
<meta property="og:locale" content="{HOME[lang]['locale']}">
{head_extra}
<link rel="icon" type="image/svg+xml" href="/assets/analytica-icon.svg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
{fonts}
<style>
{css}</style>
</head>
<body>
{b}{MENU_JS}{CFG_JS if page == 'mk397offer' else ''}</body>
</html>
''')

(root/'robots.txt').write_text(f'User-agent: *\nAllow: /\nDisallow: /preview/\nDisallow: /src/\n\nSitemap: {SITE}/sitemap.xml\n')
(root/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
    + ''.join(f'<url><loc>{SITE}{path(p, l)}</loc>' + ''.join(f'<xhtml:link rel="alternate" hreflang="{a}" href="{SITE}{path(p, a)}"/>' for a in LANGS) + '</url>\n' for p in ALL for l in LANGS) + '</urlset>\n')

# --- Preview: every page as a view in one file, switched in place ---
def aid(view, name): return name if view == 'lv-home' else f'{view}-{name}'
views = []
for lang in LANGS:
    for page in ALL:
        view = f'{lang}-{page}'; other, label, aria = SWITCH[lang]
        b = body(page, lang, preview=True).replace('@@LANG@@', f'<a class="lang" href="#" data-go="{other}-{page}" aria-label="{aria}">{label}</a>')
        if view != 'lv-home':
            b = re.sub(r'id="([a-z]+)"', lambda x: f'id="{view}-{x.group(1)}"', b)
            b = re.sub(r'href="#([a-z]+)"', lambda x: f'href="#{view}-{x.group(1)}"', b)
        def go(x):
            if x.group(1) == 'action': return 'action="#"'
            t = f'{lang}-{x.group(2)}'
            return f'href="#" data-go="{t}"' + (f' data-anchor="{aid(t, x.group(3))}"' if x.group(3) else '')
        b = LINK.sub(go, b)
        views.append(f'<div data-view="{view}" lang="{lang}"{"" if view == "lv-home" else " hidden"}>\n{b}</div>\n')
(root/'preview').mkdir(exist_ok=True)
(root/'preview/analytica-site.html').write_text(f'''<title>Analytica Website Draft</title>
<meta name="claude:viewport-fit-sides" content="cover">
{fonts}
<style>
{css}</style>
{''.join(views)}{MENU_JS}{CFG_JS}<script>
(function () {{
  function show(view, anchor) {{
    var found = false;
    document.querySelectorAll('[data-view]').forEach(function (el) {{ var on = el.dataset.view === view; el.hidden = !on; found = found || on; }});
    if (!found) return show('lv-home');
    try {{ localStorage.setItem('view', view); }} catch (e) {{}}
    var t = anchor && document.getElementById(anchor);
    if (t) t.scrollIntoView(); else window.scrollTo(0, 0);
  }}
  document.addEventListener('click', function (e) {{
    var a = e.target.closest('a[data-go]'); if (!a) return;
    e.preventDefault(); show(a.dataset.go, a.dataset.anchor);
  }});
  document.addEventListener('submit', function (e) {{
    var f = e.target.closest('form[data-preview-note]'); if (!f) return;
    e.preventDefault(); var s = f.querySelector('.form-status'); s.textContent = f.dataset.previewNote; s.hidden = false;
  }});
  var saved = null; try {{ saved = localStorage.getItem('view'); }} catch (e) {{}}
  if (saved && saved !== 'lv-home') show(saved);
}})();
</script>
''')
print('built', len(ALL) * len(LANGS), 'pages')
