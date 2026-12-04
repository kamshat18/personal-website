"""Writes lang/{en,ru,kk}.json and the HTML pages from content.py.
English text is placed in the HTML as a no-JavaScript fallback."""
import json, os, html
from content import T

import pathlib
OUT = str(pathlib.Path(__file__).resolve().parent.parent)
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
  <link rel="stylesheet" href="assets/css/style.css">
  <script src="assets/js/i18n.js" defer></script>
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
        {tx("p", "home.lead", "lead")}
        <p class="actions">
          <a class="btn btn-primary" href="projects.html" data-i18n="home.cta1">{e("home.cta1")}</a>
          <a class="btn btn-ghost" href="contact.html" data-i18n="home.cta2">{e("home.cta2")}</a>
        </p>
      </div>
      <figure class="hero-art">
        {img("art-fox-mask.jpg", "home.portrait", 793, 800, loading="eager")}
      </figure>
    </section>
    <section class="wrap" aria-labelledby="quick-h">
      <h2 id="quick-h" data-i18n="home.quick">{e("home.quick")}</h2>
      <ul class="quick-grid">
        <li class="card"><span class="emoji" aria-hidden="true">🎓</span>{tx("h3", "home.q1t")}{tx("p", "home.q1")}</li>
        <li class="card"><span class="emoji" aria-hidden="true">🔍</span>{tx("h3", "home.q2t")}{tx("p", "home.q2")}</li>
        <li class="card"><span class="emoji" aria-hidden="true">🎨</span>{tx("h3", "home.q3t")}{tx("p", "home.q3")}</li>
        <li class="card"><span class="emoji" aria-hidden="true">🏃‍♀️</span>{tx("h3", "home.q4t")}{tx("p", "home.q4")}</li>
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

def fig(src, key, w, h):
    return f'<figure class="photo">{img(src, key, w, h)}<figcaption data-i18n="{key}">{e(key)}</figcaption></figure>'

hobbies = f'''    <section class="wrap page-head">
      {tx("h1", "hob.h1")}
    </section>
    <section class="wrap" aria-labelledby="art-h">
      <h2 id="art-h" data-i18n="hob.art.h">{e("hob.art.h")}</h2>
      {tx("p", "hob.art.p")}
      <div class="gallery">
        {fig("art-fox-mask.jpg", "hob.a1", 793, 800)}
        {fig("art-pastel.jpg", "hob.a2", 796, 800)}
        {fig("art-steampunk.jpg", "hob.a3", 799, 800)}
        {fig("art-flowers.jpg", "hob.a4", 800, 774)}
      </div>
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
      <ul class="grid-3">
        <li class="card"><span class="emoji" aria-hidden="true">🎭</span>{tx("h3", "hob.club1.h")}{tx("p", "hob.club1.p")}</li>
        <li class="card"><span class="emoji" aria-hidden="true">🏔️</span>{tx("h3", "hob.club2.h")}{tx("p", "hob.club2.p")}</li>
        <li class="card"><span class="emoji" aria-hidden="true">👟</span>{tx("h3", "hob.club3.h")}{tx("p", "hob.club3.p")}</li>
      </ul>
    </section>'''

contact = f'''    <section class="wrap page-head">
      {tx("h1", "con.h1")}
      {tx("p", "con.intro", "lead")}
    </section>
    <section class="wrap grid-2 contact">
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
    </section>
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
        out = out.replace('<script src="assets/js/i18n.js" defer></script>',
                          '<script src="assets/js/i18n.js" defer></script>\n  <script src="assets/js/contact.js" defer></script>')
    with open(f'{OUT}/{fname}', 'w', encoding='utf-8') as f:
        f.write(out)
print('built', len(T), 'keys')
