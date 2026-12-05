"""Automated checks for the personal website.
Usage:  python tests/run_tests.py [base_url]
Default base_url starts a local server on port 8765 from the site folder.
Needs: pip install playwright && playwright install chromium
"""
import json, os, sys, subprocess, time, re
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
PAGES = ['index.html', 'education.html', 'projects.html', 'hobbies.html', 'contact.html']
LANGS = ['kk', 'ru', 'en']
results = []

def check(test_id, name, ok, detail=''):
    results.append((test_id, name, 'PASS' if ok else 'FAIL', detail))
    print(f"{'PASS' if ok else 'FAIL'}  {test_id}  {name}  {detail}")

def main():
    server = None
    base = sys.argv[1].rstrip('/') if len(sys.argv) > 1 else None
    if not base:
        server = subprocess.Popen([sys.executable, '-m', 'http.server', '8765'], cwd=ROOT,
                                  stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        time.sleep(1)
        base = 'http://127.0.0.1:8765'
    dicts = {lg: json.loads((ROOT / 'lang' / f'{lg}.json').read_text(encoding='utf-8')) for lg in LANGS}
    try:
        # T01 translation files complete
        keys = set(dicts['en'])
        missing = {lg: sorted(keys ^ set(d)) for lg, d in dicts.items() if keys ^ set(d)}
        empty = [(lg, k) for lg, d in dicts.items() for k, v in d.items() if not str(v).strip()]
        check('T01', 'All 3 language files have the same non-empty keys', not missing and not empty,
              f'{len(keys)} keys')
        with sync_playwright() as p:
            browser = p.chromium.launch()
            ctx = browser.new_context(viewport={'width': 1280, 'height': 900})
            page = ctx.new_page()
            errors = []
            page.on('console', lambda m: errors.append(m.text) if m.type == 'error' else None)
            page.on('pageerror', lambda e: errors.append(str(e)))

            # T02 every data-i18n key used in HTML exists in the dictionaries
            used = set()
            for f in PAGES + ['404.html']:
                used |= set(re.findall(r'data-i18n(?:-alt|-content|-aria-label)?="([^"]+)"', (ROOT / f).read_text(encoding='utf-8')))
            check('T02', 'Every text key used in HTML exists in all languages', used <= keys,
                  f'unknown: {sorted(used - keys)}' if not used <= keys else f'{len(used)} keys used')

            # T03 navigation: all pages load, have one h1, title and no console errors
            ok = True; info = []
            for f in PAGES:
                r = page.goto(f'{base}/{f}?lang=en')
                page.wait_for_function("document.documentElement.lang==='en'")
                h1 = page.locator('h1').count()
                if r.status != 200 or h1 != 1 or not page.title(): ok = False; info.append(f)
            check('T03', 'All 5 main pages load (HTTP 200), 1 h1 and a title each', ok, ','.join(info))

            # T04 language switching on every page + html lang + title + meta description
            ok = True; info = []
            for f in PAGES:
                page.goto(f'{base}/{f}?lang=en')
                for lg in LANGS:
                    page.click(f'.lang-btn[data-lang="{lg}"]')
                    page.wait_for_function(f"document.documentElement.lang==='{lg}'")
                    h1 = page.locator('h1').inner_text()
                    title = page.title()
                    desc = page.locator('meta[name=description]').get_attribute('content')
                    pressed = page.locator(f'.lang-btn[data-lang="{lg}"]').get_attribute('aria-pressed')
                    if h1 not in dicts[lg].values() or title not in dicts[lg].values() or desc not in dicts[lg].values() or pressed != 'true':
                        ok = False; info.append(f'{f}:{lg}')
            check('T04', 'Language switch works on every page (text, lang, title, description)', ok, ','.join(info))

            # T05 chosen language persists while navigating
            page.goto(f'{base}/index.html?lang=en')
            page.click('.lang-btn[data-lang="kk"]')
            page.wait_for_function("document.documentElement.lang==='kk'")
            page.click('.site-nav a[href^="education.html"]')
            page.wait_for_function("document.documentElement.lang==='kk'")
            check('T05', 'Language is kept after following a menu link', 'lang=kk' in page.url, page.url.split('/')[-1])

            # T06 internal links and assets return 200
            bad = []
            for f in PAGES + ['404.html']:
                html = (ROOT / f).read_text(encoding='utf-8')
                for ref in set(re.findall(r'(?:href|src)="([^"#:]+?)(?:#[^"]*)?"', html)):
                    if ref.startswith('/') or ref.startswith('assets') or ref.endswith('.html'):
                        r = page.request.get(f'{base}/{ref.lstrip("/")}')
                        if r.status != 200: bad.append(f'{f}->{ref}:{r.status}')
            check('T06', 'All internal links, images, CSS and JS return HTTP 200', not bad, ', '.join(bad))

            # T07 images: alt text present and image actually loaded
            bad = []
            for f in PAGES:
                page.goto(f'{base}/{f}?lang=ru')
                page.wait_for_function("document.documentElement.lang==='ru'")
                page.evaluate("() => Promise.all([...document.images].map(i => { i.loading='eager'; return i.decode().catch(()=>{}); }))")
                for i in page.query_selector_all('img'):
                    alt = i.get_attribute('alt') or ''
                    if not alt.strip() or alt not in dicts['ru'].values() or i.evaluate('e => e.naturalWidth') == 0:
                        bad.append(f'{f}:{i.get_attribute("src")}')
            check('T07', 'Every image has translated alt text and loads', not bad, ', '.join(bad))

            # T08 contact form validation messages in the current language
            page.goto(f'{base}/contact.html?lang=kk')
            page.wait_for_function("document.documentElement.lang==='kk'")
            page.click('#contact-form button[type=submit]')
            e1 = page.locator('#cf-name-err').inner_text(); e2 = page.locator('#cf-msg-err').inner_text()
            check('T08', 'Empty form shows Kazakh validation messages', e1 == dicts['kk']['con.err.name'] and e2 == dicts['kk']['con.err.msg'], e1)

            # T09 valid form builds a mailto link (navigation intercepted)
            page.fill('#cf-name', 'Test User'); page.fill('#cf-msg', 'Hello Kamshat, this is a test message.')
            page.click('#contact-form button[type=submit]')
            ok_text = page.locator('#cf-ok').inner_text()
            check('T09', 'Valid form passes validation and prepares the email', ok_text == dicts['kk']['con.ok'] and page.locator('#cf-name-err').inner_text() == '', ok_text[:40])

            # T10 mobile layout 375px: no horizontal scroll, menu toggle opens nav
            mob = browser.new_context(viewport={'width': 375, 'height': 812}, is_mobile=True, has_touch=True)
            mp = mob.new_page()
            bad = []
            for f in PAGES:
                for lg in LANGS:
                    mp.goto(f'{base}/{f}?lang={lg}')
                    mp.wait_for_function(f"document.documentElement.lang==='{lg}'")
                    if mp.evaluate('document.documentElement.scrollWidth') > 376: bad.append(f'{f}:{lg}')
            mp.goto(f'{base}/index.html?lang=ru')
            hidden = not mp.locator('#site-nav').is_visible()
            mp.click('.menu-toggle')
            opened = mp.locator('#site-nav').is_visible() and mp.locator('.menu-toggle').get_attribute('aria-expanded') == 'true'
            check('T10', 'Mobile 375px: no horizontal overflow; menu button opens navigation', not bad and hidden and opened, ', '.join(bad))

            # T11 keyboard: skip link is first focusable and moves focus to main
            page.goto(f'{base}/index.html?lang=en')
            page.keyboard.press('Tab')
            first = page.evaluate('document.activeElement.className')
            page.keyboard.press('Enter')
            check('T11', 'Keyboard: first Tab reaches the skip link, Enter jumps to main', first == 'skip-link' and page.url.endswith('#main'), first)

            # T12 graceful failure: if language file fails, English text stays
            ctx2 = browser.new_context(); p2 = ctx2.new_page()
            p2.route('**/lang/*.json', lambda r: r.abort())
            p2.goto(f'{base}/index.html?lang=kk')
            p2.wait_for_timeout(500)
            check('T12', 'If translations cannot load, English fallback text is shown', p2.locator('h1').inner_text() == dicts['en']['home.hello'])

            # T13 404 page
            r = page.goto(f'{base}/does-not-exist.html')
            check('T13', 'Unknown URL returns an error status (404 page on hosting via .htaccess)', r.status == 404)


            # T16 night mode toggle persists across pages
            page.goto(f'{base}/index.html?lang=en')
            page.wait_for_function("document.documentElement.lang==='en'")
            page.click('.theme-toggle')
            night = page.evaluate("document.documentElement.dataset.theme") == 'night'
            page.click('.site-nav a[href^="projects.html"]')
            page.wait_for_function("document.documentElement.lang==='en'")
            kept = page.evaluate("document.documentElement.dataset.theme") == 'night'
            pressed = page.locator('.theme-toggle').get_attribute('aria-pressed') == 'true'
            page.click('.theme-toggle')
            check('T16', 'Night mode turns on, is kept on the next page and can be turned off', night and kept and pressed and page.evaluate("document.documentElement.dataset.theme") is None)

            # T17 flip cards toggle
            page.goto(f'{base}/index.html?lang=ru')
            page.wait_for_function("document.documentElement.lang==='ru'")
            c = page.locator('.flip').first
            c.click(); a1 = c.get_attribute('aria-pressed'); c.click(); a2 = c.get_attribute('aria-pressed')
            back = page.locator('.flip-back').first.inner_text()
            check('T17', 'Flip cards turn over and back; back text is translated', a1 == 'true' and a2 == 'false' and back == dicts['ru']['fact1.b'])

            # T18 typing roles show translated roles
            page.goto(f'{base}/index.html?lang=kk')
            page.wait_for_function("document.documentElement.lang==='kk'")
            page.wait_for_timeout(1500)
            typed = page.locator('#role-text').inner_text()
            check('T18', 'Typing animation writes a Kazakh role', len(typed) > 2 and dicts['kk']['home.role1'].startswith(typed), typed)

            # T19 lightbox opens, moves, closes with Escape and returns focus
            page.goto(f'{base}/hobbies.html?lang=en')
            page.wait_for_function("document.documentElement.lang==='en'")
            page.locator('.zoom').nth(1).click()
            opened = page.evaluate("document.getElementById('lightbox').open")
            cap1 = page.locator('#lb-cap').inner_text()
            page.keyboard.press('ArrowRight')
            cap2 = page.locator('#lb-cap').inner_text()
            page.keyboard.press('Escape')
            closed = not page.evaluate("document.getElementById('lightbox').open")
            focus_back = page.evaluate("document.activeElement.classList.contains('zoom')")
            check('T19', 'Drawing lightbox: opens, arrow key shows next drawing, Escape closes, focus returns',
                  opened and cap1 == dicts['en']['hob.a2'] and cap2 == dicts['en']['hob.a3'] and closed and focus_back)

            # T20 sketch pad draws and clears
            page.locator('#sketch-canvas').scroll_into_view_if_needed()
            box = page.locator('#sketch-canvas').bounding_box()
            page.locator('.swatch').nth(1).click()
            page.mouse.move(box['x'] + 50, box['y'] + 50); page.mouse.down()
            page.mouse.move(box['x'] + 250, box['y'] + 120, steps=8); page.mouse.up()
            painted = page.evaluate("""() => { const c=document.getElementById('sketch-canvas'); const d=c.getContext('2d').getImageData(0,0,c.width,c.height).data;
                let n=0; for (let i=0;i<d.length;i+=4) if (d[i]!==255||d[i+1]!==255||d[i+2]!==255) n++; return n; }""")
            page.click('#sketch-clear')
            cleared = page.evaluate("""() => { const c=document.getElementById('sketch-canvas'); const d=c.getContext('2d').getImageData(0,0,c.width,c.height).data;
                for (let i=0;i<d.length;i+=4) if (d[i]!==255) return false; return true; }""")
            check('T20', 'Sketch pad: drawing changes pixels, Clear makes the sheet white again', painted > 100 and cleared, f'{painted} px')

            # T21 piano keys respond to click and keyboard letters
            page.locator('.key[data-note="E"]').click()
            down1 = page.evaluate("document.querySelector('.key[data-note=\"E\"]').classList.contains('down')")
            page.locator('body').click(position={'x': 5, 'y': 5})
            page.keyboard.press('g')
            down2 = page.evaluate("document.querySelector('.key[data-note=\"G\"]').classList.contains('down')")
            check('T21', 'Piano: clicking a key and pressing its letter both play and highlight it', down1 and down2)

            # T14 console errors
            check('T14', 'No JavaScript errors in the console during all tests', not [e for e in errors if 'favicon' not in e and '404' not in e], '; '.join(errors[:3]))

            # T15 Cyrillic and Kazakh letters render from UTF-8
            page.goto(f'{base}/index.html?lang=kk')
            page.wait_for_function("document.documentElement.lang==='kk'")
            txt = page.locator('body').inner_text()
            check('T15', 'Kazakh letters (Қ, ә, ұ, і, ғ) display correctly, no "?" or mojibake', all(c in txt for c in 'Қәұіғ') and '�' not in txt)

            # screenshots
            shots = ROOT / 'tests' / 'screenshots'; shots.mkdir(exist_ok=True)
            for f, lg in [('index.html', 'kk'), ('education.html', 'ru'), ('hobbies.html', 'en'), ('contact.html', 'kk')]:
                page.goto(f'{base}/{f}?lang={lg}'); page.wait_for_function(f"document.documentElement.lang==='{lg}'")
                page.wait_for_timeout(700)
                page.screenshot(path=str(shots / f'desktop_{f[:-5]}_{lg}.png'), full_page=True)
            for f, lg in [('index.html', 'ru'), ('projects.html', 'en')]:
                mp.goto(f'{base}/{f}?lang={lg}'); mp.wait_for_function(f"document.documentElement.lang==='{lg}'")
                mp.wait_for_timeout(700)
                mp.screenshot(path=str(shots / f'mobile_{f[:-5]}_{lg}.png'), full_page=True)
            browser.close()
    finally:
        if server: server.terminate()
    (ROOT / 'tests' / 'results.json').write_text(json.dumps(results, ensure_ascii=False, indent=1), encoding='utf-8')
    failed = [r for r in results if r[2] == 'FAIL']
    print(f'\n{len(results) - len(failed)}/{len(results)} passed')
    sys.exit(1 if failed else 0)

if __name__ == '__main__':
    main()
