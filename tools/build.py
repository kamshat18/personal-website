"""Writes lang/{en,ru,kk}.json and the HTML pages from content.py.
English text is placed in the HTML as a no-JavaScript fallback."""
import json, os, html, hashlib
from content import T

import pathlib
OUT = str(pathlib.Path(__file__).resolve().parent.parent)

def ver(path):
    """Short content hash so browsers and the host never serve an old CSS/JS file."""
    with open(f'{OUT}/{path}', 'rb') as f:
        return hashlib.md5(f.read()).hexdigest()[:8]

LANGS = ['kk', 'ru', 'en']
os.makedirs(f'{OUT}/lang', exist_ok=True)
for lg in LANGS:
    with open(f'{OUT}/lang/{lg}.json', 'w', encoding='utf-8') as f:
        json.dump({k: v[lg] for k, v in T.items()}, f, ensure_ascii=False, indent=2)

def e(k):  # English fallback, escaped
    return html.escape(T[k]['en'])

def tx(tag, key, cls='', extra=''):
    c = f' class="{cls}"' if cls else ''
    return f'<{tag}{c} data-i18n="{key}"{extra}>{e(key)}</{tag}>'

def img(src, key, w, h, cls='', loading='lazy'):
    c = f' class="{cls}"' if cls else ''
    return (f'<img{c} src="assets/img/{src}" width="{w}" height="{h}" loading="{loading}" decoding="async" '
            f'alt="{e(key)}" data-i18n-alt="{key}">')

NAV = [('index.html', 'nav.home'), ('education.html', 'nav.education'), ('projects.html', 'nav.projects'),
       ('hobbies.html', 'nav.hobbies'), ('contact.html', 'nav.contact')]

def page(fname, title_key, desc_key, body, page_id):
    nav = '\n'.join(
        f'        <li><a href="{href}" data-i18n="{k}"{" aria-current=\"page\"" if href == fname else ""}>{e(k)}</a></li>'
        for href, k in NAV)
    langs = '\n'.join(
        f'        <button type="button" class="lang-btn" data-lang="{lg}" lang="{lg}" aria-pressed="false">{lg.upper()}</button>'
        for lg in LANGS)
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title data-i18n="{title_key}">{e(title_key)}</title>
  <meta name="description" content="{e(desc_key)}" data-i18n-content="{desc_key}">
  <meta name="theme-color" content="#bfe3fb">
  <link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="assets/css/style.css?v={ver('assets/css/style.css')}">
  <script>try{{if(localStorage.getItem('site-theme')==='night')document.documentElement.dataset.theme='night'}}catch(e){{}}</script>
  <script src="assets/js/i18n.js?v={ver('assets/js/i18n.js')}" defer></script>
  <script src="assets/js/fun.js?v={ver('assets/js/fun.js')}" defer></script>
</head>
<body data-page="{page_id}">
  <a class="skip-link" href="#main" data-i18n="skip">{e("skip")}</a>
  <header class="site-header">
    <div class="wrap header-inner">
      <a class="brand" href="index.html"><span class="brand-mark" aria-hidden="true">K</span><span data-i18n="brand">{e("brand")}</span></a>
      <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="site-nav" data-i18n="nav.menu">{e("nav.menu")}</button>
      <nav id="site-nav" class="site-nav" aria-label="{e("nav.label")}" data-i18n-aria-label="nav.label">
        <ul>
{nav}
        </ul>
      </nav>
      <div class="lang-switch" role="group" aria-label="{e("lang.label")}" data-i18n-aria-label="lang.label">
{langs}
      </div>
      <button type="button" class="theme-toggle" aria-pressed="false" aria-label="{e("theme.night")}" data-i18n-aria-label="theme.night">
        <svg class="icon-moon" viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z" fill="currentColor"/></svg>
        <svg class="icon-sun" viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><circle cx="12" cy="12" r="4.5" fill="currentColor"/><g stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M12 2v2.5M12 19.5V22M2 12h2.5M19.5 12H22M4.9 4.9l1.8 1.8M17.3 17.3l1.8 1.8M4.9 19.1l1.8-1.8M17.3 6.7l1.8-1.8"/></g></svg>
      </button>
    </div>
  </header>
  <main id="main" tabindex="-1">
{body}
  </main>
  <footer class="site-footer">
    <div class="wrap">
      <p data-i18n="footer.text">{e("footer.text")}</p>
      <p><a href="contact.html#privacy" data-i18n="footer.privacy">{e("footer.privacy")}</a></p>
    </div>
  </footer>
</body>
</html>
'''

home = f'''    <section class="hero wrap">
      <div class="hero-text">
        {tx("h1", "home.hello")}
        <p class="roles"><span class="sr-only" data-i18n="home.rolesr">{e("home.rolesr")}</span><span aria-hidden="true"><span data-i18n="home.iam">{e("home.iam")}</span> <span class="role-text" id="role-text">{e("home.role1")}</span><span class="caret"></span></span></p>
        {tx("p", "home.lead", "lead")}
        {tx("p", "home.lead2")}
        <p class="actions">
          <a class="btn btn-primary" href="projects.html" data-i18n="home.cta1">{e("home.cta1")}</a>
          <a class="btn btn-ghost" href="contact.html" data-i18n="home.cta2">{e("home.cta2")}</a>
        </p>
      </div>
      <figure class="hero-art">
        {img("kamshat-portrait.jpg", "home.portrait", 600, 600, loading="eager")}
      </figure>
    </section>
    <section class="wrap" aria-labelledby="quick-h">
      <h2 id="quick-h" data-i18n="home.quick">{e("home.quick")}</h2>
      <ul class="quick-grid">
        <li class="card">{tx("h3", "home.q1t")}{tx("p", "home.q1")}</li>
        <li class="card">{tx("h3", "home.q2t")}{tx("p", "home.q2")}</li>
        <li class="card">{tx("h3", "home.q3t")}{tx("p", "home.q3")}</li>
        <li class="card">{tx("h3", "home.q4t")}{tx("p", "home.q4")}</li>
      </ul>
    </section>
    <section class="wrap" aria-labelledby="fact-h">
      <h2 id="fact-h" data-i18n="fact.h">{e("fact.h")}</h2>
      {tx("p", "fact.hint", "muted")}
      <ul class="flip-grid">
        <li><button type="button" class="flip" aria-pressed="false">
          <span class="flip-inner">
            <span class="flip-front"><span class="flip-num" data-i18n="fact1.n">{e("fact1.n")}</span><span data-i18n="fact1.f">{e("fact1.f")}</span></span>
            <span class="flip-back" data-i18n="fact1.b">{e("fact1.b")}</span>
          </span>
        </button></li>
        <li><button type="button" class="flip" aria-pressed="false">
          <span class="flip-inner">
            <span class="flip-front"><span class="flip-num" data-i18n="fact2.n">{e("fact2.n")}</span><span data-i18n="fact2.f">{e("fact2.f")}</span></span>
            <span class="flip-back" data-i18n="fact2.b">{e("fact2.b")}</span>
          </span>
        </button></li>
        <li><button type="button" class="flip" aria-pressed="false">
          <span class="flip-inner">
            <span class="flip-front"><span class="flip-num" data-i18n="fact3.n">{e("fact3.n")}</span><span data-i18n="fact3.f">{e("fact3.f")}</span></span>
            <span class="flip-back" data-i18n="fact3.b">{e("fact3.b")}</span>
          </span>
        </button></li>
        <li><button type="button" class="flip" aria-pressed="false">
          <span class="flip-inner">
            <span class="flip-front"><span class="flip-num" data-i18n="fact4.n">{e("fact4.n")}</span><span data-i18n="fact4.f">{e("fact4.f")}</span></span>
            <span class="flip-back" data-i18n="fact4.b">{e("fact4.b")}</span>
          </span>
        </button></li>
      </ul>
    </section>
    <section class="wrap plans card card-yellow" aria-labelledby="plans-h">
      <h2 id="plans-h" data-i18n="home.plans.h">{e("home.plans.h")}</h2>
      {tx("p", "home.plans.p1")}
      {tx("p", "home.plans.p2")}
    </section>'''

def course(n):
    return f'<li class="card">{tx("h3", f"edu.c{n}.h")}{tx("p", f"edu.c{n}.p")}</li>'

edu = f'''    <section class="wrap page-head">
      {tx("h1", "edu.h1")}
    </section>
    <section class="wrap timeline">
      <article class="card">
        <h2 data-i18n="edu.kbtu.h">{e("edu.kbtu.h")}</h2>
        {tx("p", "edu.kbtu.when", "meta")}
        {tx("p", "edu.kbtu.p")}
      </article>
      <article class="card">
        <h2 data-i18n="edu.school.h">{e("edu.school.h")}</h2>
        {tx("p", "edu.school.when", "meta")}
        {tx("p", "edu.school.p")}
      </article>
    </section>
    <section class="wrap" aria-labelledby="port-h">
      <h2 id="port-h" data-i18n="edu.port.h">{e("edu.port.h")}</h2>
      {tx("p", "edu.port.intro")}
      <ul class="grid-2">
        {course(1)}
        {course(2)}
        {course(3)}
        {course(4)}
      </ul>
    </section>'''

def proj(n, link=None):
    l = (f'<a class="btn btn-small" href="{link}" rel="noopener" target="_blank" data-i18n="proj.repo">{e("proj.repo")}</a>'
         if link else f'<p class="muted" data-i18n="proj.private">{e("proj.private")}</p>')
    return (f'<li class="card project">{tx("h2", f"proj.p{n}.h")}{tx("p", f"proj.p{n}.p")}'
            f'{tx("p", f"proj.p{n}.tags", "tags")}{l}</li>')

projects = f'''    <section class="wrap page-head">
      {tx("h1", "proj.h1")}
      {tx("p", "proj.intro", "lead")}
    </section>
    <section class="wrap">
      <ul class="grid-2">
        {proj(1, "https://github.com/kamshat18/Smart_Campus_se")}
        {proj(2, "https://github.com/bekksr/jedel-group-database")}
        {proj(3)}
        {proj(4, "https://github.com/kamshat18/personal-website")}
      </ul>
    </section>'''

def fig(src, key, w, h, zoom=False):
    im = img(src, key, w, h)
    if zoom:
        im = (f'<button type="button" class="zoom" data-full="assets/img/{src}" data-caption="{key}" '
              f'aria-label="{e("gal.open")}" data-i18n-aria-label="gal.open">{im}</button>')
    return f'<figure class="photo">{im}<figcaption data-i18n="{key}">{e(key)}</figcaption></figure>'

hobbies = f'''    <section class="wrap page-head">
      {tx("h1", "hob.h1")}
    </section>
    <section class="wrap" aria-labelledby="art-h">
      <h2 id="art-h" data-i18n="hob.art.h">{e("hob.art.h")}</h2>
      {tx("p", "hob.art.p")}
      <div class="gallery">
        {fig("art-fox-mask.jpg", "hob.a1", 793, 800, zoom=True)}
        {fig("art-pastel.jpg", "hob.a2", 796, 800, zoom=True)}
        {fig("art-steampunk.jpg", "hob.a3", 799, 800, zoom=True)}
        {fig("art-flowers.jpg", "hob.a4", 800, 774, zoom=True)}
      </div>
    </section>
    <section class="wrap card sketch" aria-labelledby="sketch-h">
      <h2 id="sketch-h" data-i18n="sketch.h">{e("sketch.h")}</h2>
      {tx("p", "sketch.p")}
      <div class="sketch-tools">
        <div class="swatches" role="radiogroup" aria-label="{e("sketch.colors")}" data-i18n-aria-label="sketch.colors">
          <button type="button" class="swatch" role="radio" aria-checked="true" data-color="#24324a" aria-label="{e("sketch.c1")}" data-i18n-aria-label="sketch.c1" style="--c:#24324a"></button>
          <button type="button" class="swatch" role="radio" aria-checked="false" data-color="#5aa9e0" aria-label="{e("sketch.c2")}" data-i18n-aria-label="sketch.c2" style="--c:#5aa9e0"></button>
          <button type="button" class="swatch" role="radio" aria-checked="false" data-color="#f5cf4a" aria-label="{e("sketch.c3")}" data-i18n-aria-label="sketch.c3" style="--c:#f5cf4a"></button>
          <button type="button" class="swatch" role="radio" aria-checked="false" data-color="#f2a7c3" aria-label="{e("sketch.c4")}" data-i18n-aria-label="sketch.c4" style="--c:#f2a7c3"></button>
        </div>
        <label class="size-label"><span data-i18n="sketch.size">{e("sketch.size")}</span> <input type="range" id="sketch-size" min="2" max="24" value="5"></label>
        <button type="button" class="btn btn-small" id="sketch-clear" data-i18n="sketch.clear">{e("sketch.clear")}</button>
        <button type="button" class="btn btn-small" id="sketch-save" data-i18n="sketch.save">{e("sketch.save")}</button>
      </div>
      <canvas id="sketch-canvas" width="1000" height="460" role="img" aria-label="{e("sketch.canvas")}" data-i18n-aria-label="sketch.canvas"></canvas>
    </section>
    <section class="wrap split" aria-labelledby="music-h">
      <div>
        <h2 id="music-h" data-i18n="hob.music.h">{e("hob.music.h")}</h2>
        {tx("p", "hob.music.p")}
      </div>
      <div class="gallery gallery-2">
        {fig("guitar.jpg", "hob.m1", 600, 800)}
        {fig("piano.jpg", "hob.m2", 600, 800)}
      </div>
    </section>
    <section class="wrap card piano-card" aria-labelledby="piano-h">
      <h2 id="piano-h" data-i18n="piano.h">{e("piano.h")}</h2>
      {tx("p", "piano.p")}
      <div class="piano" role="group" aria-label="{e("piano.label")}" data-i18n-aria-label="piano.label">
        <button type="button" class="key white" data-note="C" data-freq="261.63" data-key="a" aria-label="C (A)"><span>A</span></button><button type="button" class="key white" data-note="D" data-freq="293.66" data-key="s" aria-label="D (S)"><span>S</span></button><button type="button" class="key white" data-note="E" data-freq="329.63" data-key="d" aria-label="E (D)"><span>D</span></button><button type="button" class="key white" data-note="F" data-freq="349.23" data-key="f" aria-label="F (F)"><span>F</span></button><button type="button" class="key white" data-note="G" data-freq="392.0" data-key="g" aria-label="G (G)"><span>G</span></button><button type="button" class="key white" data-note="A" data-freq="440.0" data-key="h" aria-label="A (H)"><span>H</span></button><button type="button" class="key white" data-note="B" data-freq="493.88" data-key="j" aria-label="B (J)"><span>J</span></button><button type="button" class="key white" data-note="C2" data-freq="523.25" data-key="k" aria-label="C (K)"><span>K</span></button><button type="button" class="key black b1" data-note="C#" data-freq="277.18" aria-label="C#" tabindex="-1"></button><button type="button" class="key black b2" data-note="D#" data-freq="311.13" aria-label="D#" tabindex="-1"></button><button type="button" class="key black b4" data-note="F#" data-freq="369.99" aria-label="F#" tabindex="-1"></button><button type="button" class="key black b5" data-note="G#" data-freq="415.3" aria-label="G#" tabindex="-1"></button><button type="button" class="key black b6" data-note="A#" data-freq="466.16" aria-label="A#" tabindex="-1"></button>
      </div>
      <p><button type="button" class="btn btn-primary" id="piano-play" data-i18n="piano.play">{e("piano.play")}</button></p>
    </section>
    <section class="wrap split" aria-labelledby="cook-h">
      <div>
        <h2 id="cook-h" data-i18n="hob.cook.h">{e("hob.cook.h")}</h2>
        {tx("p", "hob.cook.p")}
      </div>
      <div class="gallery gallery-1">
        {fig("cooking.jpg", "hob.c1", 600, 800)}
      </div>
    </section>
    <section class="wrap card card-yellow" aria-labelledby="ach-h">
      <h2 id="ach-h" data-i18n="hob.ach.h">{e("hob.ach.h")}</h2>
      <ul class="checklist">
        {tx("li", "hob.ach1")}
        {tx("li", "hob.ach2")}
        {tx("li", "hob.ach3")}
        {tx("li", "hob.ach4")}
      </ul>
    </section>
    <section class="wrap" aria-labelledby="club-h">
      <h2 id="club-h" data-i18n="hob.club.h">{e("hob.club.h")}</h2>
      {tx("p", "hob.club.intro")}
      <ul class="grid-3">
        <li class="card">{tx("h3", "hob.club1.h")}{tx("p", "hob.club1.p")}</li>
        <li class="card">{tx("h3", "hob.club2.h")}{tx("p", "hob.club2.p")}</li>
        <li class="card">{tx("h3", "hob.club3.h")}{tx("p", "hob.club3.p")}</li>
      </ul>
    </section>
    <dialog class="lightbox" id="lightbox" aria-labelledby="lb-cap">
      <figure>
        <img id="lb-img" src="assets/img/art-fox-mask.jpg" alt="{e("hob.a1")}" data-i18n-alt="hob.a1" width="800" height="800">
        <figcaption id="lb-cap"></figcaption>
      </figure>
      <div class="lb-controls">
        <button type="button" class="btn btn-small" id="lb-prev" data-i18n="gal.prev">{e("gal.prev")}</button>
        <button type="button" class="btn btn-small" id="lb-close" data-i18n="gal.close">{e("gal.close")}</button>
        <button type="button" class="btn btn-small" id="lb-next" data-i18n="gal.next">{e("gal.next")}</button>
      </div>
    </dialog>'''

contact = f'''    <section class="wrap page-head">
      {tx("h1", "con.h1")}
      {tx("p", "con.intro", "lead")}
    </section>
    <section class="wrap contact"><div class="grid-2">
      <div class="card">
        <h2 data-i18n="con.email">{e("con.email")}</h2>
        <p><a class="big-link" href="mailto:kbaktygerey18@gmail.com">kbaktygerey18@gmail.com</a></p>
        <h2>GitHub</h2>
        <p><a class="big-link" href="https://github.com/kamshat18" rel="noopener" target="_blank">github.com/kamshat18</a></p>
      </div>
      <form class="card" id="contact-form" novalidate>
        <h2 data-i18n="con.form.h">{e("con.form.h")}</h2>
        {tx("p", "con.form.note", "muted")}
        <label for="cf-name" data-i18n="con.name">{e("con.name")}</label>
        <input id="cf-name" name="name" type="text" autocomplete="name" maxlength="60" aria-describedby="cf-name-err">
        <p class="error" id="cf-name-err" aria-live="polite"></p>
        <label for="cf-msg" data-i18n="con.msg">{e("con.msg")}</label>
        <textarea id="cf-msg" name="message" rows="5" maxlength="1000" aria-describedby="cf-msg-err"></textarea>
        <p class="error" id="cf-msg-err" aria-live="polite"></p>
        <button class="btn btn-primary" type="submit" data-i18n="con.send">{e("con.send")}</button>
        <p class="ok" id="cf-ok" role="status" aria-live="polite"></p>
      </form>
    </div></section>
    <section class="wrap card card-yellow" id="privacy" aria-labelledby="priv-h">
      <h2 id="priv-h" data-i18n="priv.h">{e("priv.h")}</h2>
      {tx("p", "priv.p1")}
      {tx("p", "priv.p2")}
    </section>'''

nf = f'''    <section class="wrap page-head center">
      {tx("h1", "nf.h1")}
      {tx("p", "nf.p", "lead")}
      <p><a class="btn btn-primary" href="index.html" data-i18n="nav.home">{e("nav.home")}</a></p>
    </section>'''

pages = [('index.html', 'home.title', 'home.desc', home, 'home'),
         ('education.html', 'edu.title', 'edu.desc', edu, 'education'),
         ('projects.html', 'proj.title', 'proj.desc', projects, 'projects'),
         ('hobbies.html', 'hob.title', 'hob.desc', hobbies, 'hobbies'),
         ('contact.html', 'con.title', 'con.desc', contact, 'contact'),
         ('404.html', 'nf.title', 'nf.desc', nf, 'notfound')]
for fname, tk, dk, body, pid in pages:
    out = page(fname, tk, dk, body, pid)
    if pid == 'notfound':
        out = out.replace('<meta charset="UTF-8">', '<meta charset="UTF-8">\n  <base href="/">')
    if pid == 'contact':
        i18n_tag = f'<script src="assets/js/i18n.js?v={ver("assets/js/i18n.js")}" defer></script>'
        out = out.replace(i18n_tag, i18n_tag + f'\n  <script src="assets/js/contact.js?v={ver("assets/js/contact.js")}" defer></script>')
    with open(f'{OUT}/{fname}', 'w', encoding='utf-8') as f:
        f.write(out)
print('built', len(T), 'keys')
