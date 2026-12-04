/* Language switching for kk / ru / en.
   Order of choice: ?lang= in the URL -> saved choice -> browser language -> Kazakh.
   Text lives in lang/*.json; the HTML keeps English as a fallback if loading fails. */
(function () {
  'use strict';
  var SUPPORTED = ['kk', 'ru', 'en'];
  var STORAGE_KEY = 'site-lang';

  function readSaved() {
    try { return localStorage.getItem(STORAGE_KEY); } catch (e) { return null; }
  }
  function save(lang) {
    try { localStorage.setItem(STORAGE_KEY, lang); } catch (e) { /* storage may be blocked */ }
  }
  function pickLanguage() {
    var fromUrl = new URLSearchParams(window.location.search).get('lang');
    if (SUPPORTED.indexOf(fromUrl) !== -1) return fromUrl;
    var saved = readSaved();
    if (SUPPORTED.indexOf(saved) !== -1) return saved;
    var browser = (navigator.language || '').slice(0, 2).toLowerCase();
    return SUPPORTED.indexOf(browser) !== -1 ? browser : 'kk';
  }

  var cache = {};
  function load(lang) {
    if (cache[lang]) return Promise.resolve(cache[lang]);
    return fetch('lang/' + lang + '.json', { cache: 'no-cache' })
      .then(function (r) { if (!r.ok) throw new Error('HTTP ' + r.status); return r.json(); })
      .then(function (data) { cache[lang] = data; return data; });
  }

  function apply(dict, lang) {
    document.documentElement.lang = lang;
    document.querySelectorAll('[data-i18n]').forEach(function (el) {
      var v = dict[el.getAttribute('data-i18n')];
      if (v) el.textContent = v;
    });
    [['data-i18n-alt', 'alt'], ['data-i18n-content', 'content'], ['data-i18n-aria-label', 'aria-label']].forEach(function (pair) {
      document.querySelectorAll('[' + pair[0] + ']').forEach(function (el) {
        var v = dict[el.getAttribute(pair[0])];
        if (v) el.setAttribute(pair[1], v);
      });
    });
    document.querySelectorAll('.lang-btn').forEach(function (b) {
      b.setAttribute('aria-pressed', String(b.getAttribute('data-lang') === lang));
    });
    // keep the language when the visitor follows an internal link
    document.querySelectorAll('a[href]').forEach(function (a) {
      var url = new URL(a.getAttribute('href'), document.baseURI);
      if (url.origin !== window.location.origin || !/\.html$/.test(url.pathname)) return;
      url.searchParams.set('lang', lang);
      a.setAttribute('href', url.pathname.split('/').pop() + url.search + url.hash);
    });
    window.siteDict = dict;
    document.dispatchEvent(new CustomEvent('languagechange', { detail: { lang: lang, dict: dict } }));
  }

  function setLanguage(lang, push) {
    return load(lang).then(function (dict) {
      apply(dict, lang);
      save(lang);
      if (push) {
        var url = new URL(window.location.href);
        url.searchParams.set('lang', lang);
        history.replaceState(null, '', url);
      }
    }).catch(function () {
      // Graceful failure: English text from the HTML stays visible.
      document.documentElement.lang = 'en';
    });
  }

  document.addEventListener('DOMContentLoaded', function () {
    document.querySelectorAll('.lang-btn').forEach(function (b) {
      b.addEventListener('click', function () { setLanguage(b.getAttribute('data-lang'), true); });
    });
    var toggle = document.querySelector('.menu-toggle');
    var nav = document.getElementById('site-nav');
    if (toggle && nav) {
      toggle.addEventListener('click', function () {
        var open = toggle.getAttribute('aria-expanded') === 'true';
        toggle.setAttribute('aria-expanded', String(!open));
        nav.classList.toggle('open', !open);
      });
    }
    setLanguage(pickLanguage(), false);
  });
})();
