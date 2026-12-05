# Kamshat Baktygerey — personal website

A three-language (Kazakh, Russian, English) personal website built for **Software Engineering — TSIS #01** at KBTU through a documented vibe-coding workflow.

- **Live site:** https://kamshat18.freedev.app (InfinityFree, HTTPS)
- **Pages:** Home · Education · Projects · Hobbies & clubs · Contact · 404
- **Stack:** HTML5, CSS3, vanilla JavaScript, JSON dictionaries. No frameworks, no backend, no cookies.

## Project structure
```
index.html, education.html, projects.html, hobbies.html, contact.html, 404.html   generated pages
assets/css/style.css        pastel responsive theme
assets/js/i18n.js           language selection and rendering
assets/js/contact.js        contact-form validation + mailto
assets/js/fun.js            night mode, typing roles, flip cards, lightbox, sketch pad, piano
assets/img/                 own drawings and photos (EXIF removed), favicon
lang/kk.json ru.json en.json  all site text (generated)
tools/content.py            single source of all text in 3 languages
tools/build.py              writes lang/*.json and the HTML pages
tests/run_tests.py          21 automated browser tests (Playwright)
docs/                       requirements, content inventory, design, UML, wireframes, testing
.htaccess                   UTF-8, HTTPS redirect, 404, security headers
```

## Commands
```bash
# edit text in tools/content.py, then rebuild pages and dictionaries
python tools/build.py

# preview locally (fetch() does not work from file://)
python -m http.server 8000      # open http://localhost:8000

# run automated tests (local server is started automatically)
pip install playwright && playwright install chromium
python tests/run_tests.py
# test the deployed site
python tests/run_tests.py https://kamshat18.freedev.app
```

## Deployment (InfinityFree)
1. Create a free account and a free subdomain in the InfinityFree client area.
2. Open **File Manager** → `htdocs`, delete the default `index2.html`, upload everything except `tools/`, `tests/`, `docs/` (or upload them too — they are harmless).
3. Install the free SSL certificate for the subdomain (Client area → SSL certificates), then open the `https://` address.
4. Run the checks in `docs/testing.md` on the public URL.

## Licence
Code: MIT (see `LICENSE`). Drawings, photos and personal text: © 2026 Kamshat Baktygerey, all rights reserved.

## AI use
Built with Claude (Anthropic) as the AI coding assistant; prompts, outputs and review decisions are recorded in `03_AI_Evidence.pdf`. All facts about me were checked by me.
