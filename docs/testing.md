# Testing, security and quality

## 1. Traceability: acceptance criteria → tests → result
Automated tests: `python tests/run_tests.py` (Playwright + Chromium, local server). Result file: `tests/results.json`.
Manual tests M01–M07 are done on the deployed HTTPS site.

| AC | Requirement | Test(s) | Result (local, 04.12.2026) | Result (deployed) |
|---|---|---|---|---|
| AC-01 | FR-08, NFR-03 | T04 switch on every page (text, `lang`, title, description); T15 Kazakh letters | PASS | M02 [fill in] |
| AC-02 | FR-08 | T05 language kept after menu link | PASS | M01 [fill in] |
| AC-03 | FR-02, NFR-02 | T03 pages load with h1 and title; M04 user test | PASS | M04 [fill in] |
| AC-04 | FR-04 | T06 internal links/assets 200; M06 external repo links open | PASS | M06 [fill in] |
| AC-05 | NFR-01 | T10 375 px: no overflow, menu opens; M03 real phone | PASS | M03 [fill in] |
| AC-06 | FR-09 | T08 Kazakh error messages on empty form | PASS | M05 [fill in] |
| AC-07 | FR-09 | T09 valid form prepares email; M05 email app opens on phone | PASS | M05 [fill in] |
| AC-08 | NFR-03 | T07 translated alt text + images load; T11 skip link | PASS | M07 Lighthouse [fill in] |
| AC-09 | NFR-04 | EXIF check (empty), content inventory review | PASS | M01 [fill in] |
| — | FR-01…FR-07 | T01 dictionaries complete; T02 every key used exists | PASS | — |
| — | NFR-08 | T12 English fallback if JSON fails; T14 no console errors | PASS | — |
| — | FR-10 | T13 unknown URL → 404 | PASS | M01 [fill in] |
| — | FR-11 | T16 night mode kept between pages; T17 flip cards; T18 typing roles in Kazakh; T19 lightbox keyboard + focus return; T20 sketch pad draw/clear; T21 piano click + keyboard | PASS | M02 [fill in] |

## 2. Executed automated tests (21/21 passed locally)
| ID | Area | Test |
|---|---|---|
| T01 | Three languages | All language files have the same non-empty keys (117) |
| T02 | Three languages | Every key used in HTML exists in the dictionaries |
| T03 | Navigation | 5 pages: HTTP 200, one h1, a title |
| T04 | Language switching | Text, `html lang`, title, meta description, `aria-pressed` on 5 pages × 3 languages |
| T05 | Language switching | Language kept after following a menu link |
| T06 | Links | All internal links, images, CSS and JS return 200 |
| T07 | Accessibility | Every image has translated alt text and actually loads |
| T08 | Forms | Empty form shows validation errors in Kazakh |
| T09 | Forms | Valid input passes validation and prepares the email |
| T10 | Responsive | 375 px: no horizontal scroll on 15 page/language combinations; menu opens |
| T11 | Accessibility | Keyboard: first Tab = skip link, Enter moves to main |
| T12 | Error handling | Blocked translation files → English fallback text |
| T13 | Error handling | Unknown URL returns 404 |
| T14 | Quality | No JavaScript errors in the console |
| T15 | Encoding | Kazakh letters Қ ә ұ і ғ display, no replacement characters |
| T16 | Interactive | Night mode turns on, is kept on the next page, turns off |
| T17 | Interactive | Flip cards turn over and back; back text translated |
| T18 | Interactive | Typing animation writes a Kazakh role |
| T19 | Interactive / a11y | Lightbox opens, arrow key moves, Escape closes, focus returns to the drawing |
| T20 | Interactive | Sketch pad changes pixels; Clear restores a white sheet |
| T21 | Interactive / a11y | Piano key reacts to click and to its keyboard letter |

## 3. Manual tests on the deployed site (to do by Kamshat)
| ID | Test | Expected | Result |
|---|---|---|---|
| M01 | Open `http://` address | Redirects to `https://`, padlock shown, 404 page for a wrong URL | [fill in] |
| M02 | Switch KK / RU / EN on every page | All text changes, Kazakh letters correct | [fill in] |
| M03 | Open on a real phone (portrait) | No sideways scrolling, menu works, photos sharp | [fill in] |
| M04 | User test with another person: "find Kamshat's school", "switch to Kazakh", "write her a message" | Done without help | [fill in name initials, observations] |
| M05 | Contact form on phone | Errors shown; with valid data the email app opens | [fill in] |
| M06 | Click GitHub and email links | Open correct targets in a new tab | [fill in] |
| M07 | Chrome DevTools → Lighthouse (mobile) | Accessibility ≥ 90, Best practices ≥ 90 | [fill in scores] |
| M08 | Firefox or Safari | Same layout and switching | [fill in] |

## 4. Defects found and corrected
| ID | Defect | Found by | Correction |
|---|---|---|---|
| D-01 | After the first language change, internal links already ended with `?lang=…`, so the selector `a[href$=".html"]` no longer matched and the second change kept the old language in links. | Code review of the generated `i18n.js` | Select all `a[href]` and check the URL path ends with `.html`; T05 covers it |
| D-02 | A strict Content-Security-Policy header could block the InfinityFree browser-check page (inline script). | Review of hosting limits | Header removed; other security headers kept |
| D-03 | One drawing photo contained a social-media mute icon in the corner. | Visual check | Image cropped |
| D-04 | Photos straight from the phone can contain EXIF data (camera, location). | Privacy review | Images re-saved without EXIF; verified empty |
| D-06 | Contact page cards were shifted to the left edge of the window: the class `grid-2` set `margin: 0` and overrode the centring of `.wrap`. | Kamshat, visual check in her browser | Grid moved into an inner `div`; cards aligned to the top |
| D-07 | Owner feedback: Kazakh spelling of the name should be "Камшат", the home photo should be her portrait, emoji and long dashes should be removed, texts should be more personal. | Kamshat (user review) | Content rewritten in all 3 languages, portrait added, emoji and dashes removed, gallery photos no longer tilted |
| D-08 | A decorative floating dot overlapped the end of the heading on the home page in night mode. | Visual check of screenshots | Dots moved to the side of the portrait |
| D-09 | After re-uploading, the deployed site showed the new HTML with the old cached `style.css`, so the flip cards looked like plain buttons. | Kamshat, on the deployed site | `build.py` adds a content hash to CSS/JS links (`style.css?v=…`), so every change gets a new URL and caches are bypassed |
| D-10 | On a 1040 px wide window the night-mode button wrapped to a second header line. | Check of the deployed site in a cloud browser | Menu collapses into the Menu button below 1060 px |
| D-05 | Generated text claimed "helped organise school events" and "stage projects" in the Faces club — not confirmed by Kamshat. | Fact check against my own information | Replaced by neutral, confirmed wording |

## 5. Security and dependability review
| Topic | Status |
|---|---|
| HTTPS | `.htaccess` redirects HTTP → HTTPS; free SSL certificate on InfinityFree [confirm after deployment] |
| Input validation | Name 2–60, message 10–1000 characters; control characters removed; output goes only into a `mailto:` URL with `encodeURIComponent` |
| XSS | Translations are inserted with `textContent`, never `innerHTML` |
| Secrets | None in the repository; no API keys; no passwords in 04_Demo.txt |
| Authentication | Not used (no cosmetic login) |
| Graceful failure | English fallback if JS/JSON fails; `localStorage` errors caught; custom 404 |
| Headers | `X-Content-Type-Options`, `Referrer-Policy`, `X-Frame-Options`; directory listing off |
| Backup | Source on GitHub + release tag; local copy |
