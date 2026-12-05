/* Playful features: night mode, typing roles, flip cards, drawing lightbox,
   sketch pad, mini piano and gentle scroll reveal.
   All text comes from the language files (window.siteDict). No libraries. */
(function () {
  'use strict';
  var reduceMotion = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function t(key, fallback) { return (window.siteDict && window.siteDict[key]) || fallback; }
  function store(key, value) { try { localStorage.setItem(key, value); } catch (e) { /* ignore */ } }

  /* ---------- day / night theme ---------- */
  function initTheme() {
    var btn = document.querySelector('.theme-toggle');
    if (!btn) return;
    function render() {
      var night = document.documentElement.dataset.theme === 'night';
      btn.setAttribute('aria-pressed', String(night));
      var key = night ? 'theme.day' : 'theme.night';
      btn.setAttribute('data-i18n-aria-label', key);
      btn.setAttribute('aria-label', t(key, night ? 'Switch to day mode' : 'Switch to night mode'));
    }
    btn.addEventListener('click', function () {
      var night = document.documentElement.dataset.theme !== 'night';
      if (night) document.documentElement.dataset.theme = 'night';
      else delete document.documentElement.dataset.theme;
      store('site-theme', night ? 'night' : 'day');
      render();
    });
    document.addEventListener('languagechange', render);
    render();
  }

  /* ---------- typing roles on the home page ---------- */
  function initRoles() {
    var el = document.getElementById('role-text');
    if (!el) return;
    var keys = ['home.role1', 'home.role2', 'home.role3', 'home.role4', 'home.role5'];
    var i = 0, pos = 0, deleting = false, timer = null;
    function current() { return t(keys[i], el.textContent); }
    if (reduceMotion) {
      document.addEventListener('languagechange', function () { el.textContent = current(); });
      return;
    }
    function step() {
      var word = current();
      if (!deleting) {
        pos++;
        el.textContent = word.slice(0, pos);
        if (pos >= word.length) { deleting = true; timer = setTimeout(step, 1600); return; }
      } else {
        pos--;
        el.textContent = word.slice(0, pos);
        if (pos <= 0) { deleting = false; i = (i + 1) % keys.length; }
      }
      timer = setTimeout(step, deleting ? 35 : 70);
    }
    document.addEventListener('languagechange', function () {
      clearTimeout(timer); pos = 0; deleting = false; el.textContent = ''; timer = setTimeout(step, 300);
    });
  }

  /* ---------- flip cards ---------- */
  function initFlip() {
    document.querySelectorAll('.flip').forEach(function (card) {
      card.addEventListener('click', function () {
        var on = card.getAttribute('aria-pressed') !== 'true';
        card.setAttribute('aria-pressed', String(on));
      });
    });
  }

  /* ---------- drawing lightbox ---------- */
  function initLightbox() {
    var dlg = document.getElementById('lightbox');
    var buttons = Array.prototype.slice.call(document.querySelectorAll('.zoom'));
    if (!dlg || !buttons.length || typeof dlg.showModal !== 'function') return;
    var img = document.getElementById('lb-img');
    var cap = document.getElementById('lb-cap');
    var index = 0, opener = null;
    function show(n) {
      index = (n + buttons.length) % buttons.length;
      var b = buttons[index];
      img.src = b.getAttribute('data-full');
      var text = t(b.getAttribute('data-caption'), '');
      img.alt = text; cap.textContent = text;
    }
    buttons.forEach(function (b, n) {
      b.addEventListener('click', function () { opener = b; show(n); dlg.showModal(); });
    });
    document.getElementById('lb-prev').addEventListener('click', function () { show(index - 1); });
    document.getElementById('lb-next').addEventListener('click', function () { show(index + 1); });
    document.getElementById('lb-close').addEventListener('click', function () { dlg.close(); });
    dlg.addEventListener('click', function (e) { if (e.target === dlg) dlg.close(); });
    dlg.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowLeft') show(index - 1);
      if (e.key === 'ArrowRight') show(index + 1);
    });
    dlg.addEventListener('close', function () { if (opener) opener.focus(); });
    document.addEventListener('languagechange', function () { if (dlg.open) show(index); });
  }

  /* ---------- sketch pad ---------- */
  function initSketch() {
    var canvas = document.getElementById('sketch-canvas');
    if (!canvas || !canvas.getContext) return;
    var ctx = canvas.getContext('2d');
    var color = '#24324a', drawing = false, last = null;
    var size = document.getElementById('sketch-size');
    function paper() { ctx.fillStyle = '#ffffff'; ctx.fillRect(0, 0, canvas.width, canvas.height); }
    paper();
    function point(e) {
      var r = canvas.getBoundingClientRect();
      return { x: (e.clientX - r.left) * canvas.width / r.width, y: (e.clientY - r.top) * canvas.height / r.height };
    }
    canvas.addEventListener('pointerdown', function (e) {
      drawing = true; last = point(e);
      if (canvas.setPointerCapture) canvas.setPointerCapture(e.pointerId);
      ctx.beginPath(); ctx.fillStyle = color;
      ctx.arc(last.x, last.y, size.value / 2, 0, Math.PI * 2); ctx.fill();
    });
    canvas.addEventListener('pointermove', function (e) {
      if (!drawing) return;
      var p = point(e);
      ctx.strokeStyle = color; ctx.lineWidth = size.value; ctx.lineCap = 'round'; ctx.lineJoin = 'round';
      ctx.beginPath(); ctx.moveTo(last.x, last.y); ctx.lineTo(p.x, p.y); ctx.stroke();
      last = p;
    });
    ['pointerup', 'pointercancel', 'pointerleave'].forEach(function (ev) {
      canvas.addEventListener(ev, function () { drawing = false; });
    });
    document.querySelectorAll('.swatch').forEach(function (s) {
      s.addEventListener('click', function () {
        color = s.getAttribute('data-color');
        document.querySelectorAll('.swatch').forEach(function (o) { o.setAttribute('aria-checked', String(o === s)); });
      });
    });
    document.getElementById('sketch-clear').addEventListener('click', paper);
    document.getElementById('sketch-save').addEventListener('click', function () {
      var a = document.createElement('a');
      a.href = canvas.toDataURL('image/png');
      a.download = 'my-drawing.png';
      document.body.appendChild(a); a.click(); a.remove();
    });
  }

  /* ---------- mini piano (Web Audio, no sound files) ---------- */
  function initPiano() {
    var piano = document.querySelector('.piano');
    if (!piano) return;
    var Ctx = window.AudioContext || window.webkitAudioContext;
    var audio = null;
    function play(freq, when, length) {
      if (!Ctx) return;
      if (!audio) audio = new Ctx();
      if (audio.state === 'suspended') audio.resume();
      var start = audio.currentTime + (when || 0);
      var dur = length || 0.9;
      var osc = audio.createOscillator(), gain = audio.createGain();
      osc.type = 'triangle';
      osc.frequency.value = freq;
      gain.gain.setValueAtTime(0.0001, start);
      gain.gain.exponentialRampToValueAtTime(0.3, start + 0.02);
      gain.gain.exponentialRampToValueAtTime(0.0001, start + dur);
      osc.connect(gain); gain.connect(audio.destination);
      osc.start(start); osc.stop(start + dur + 0.05);
    }
    function press(key) {
      key.classList.add('down');
      setTimeout(function () { key.classList.remove('down'); }, 180);
      play(parseFloat(key.getAttribute('data-freq')));
    }
    piano.querySelectorAll('.key').forEach(function (k) {
      k.addEventListener('pointerdown', function (e) { e.preventDefault(); press(k); });
      k.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); press(k); } });
    });
    document.addEventListener('keydown', function (e) {
      if (e.repeat || e.ctrlKey || e.metaKey || e.altKey) return;
      var tag = (document.activeElement && document.activeElement.tagName) || '';
      if (tag === 'INPUT' || tag === 'TEXTAREA') return;
      var k = piano.querySelector('.key[data-key="' + e.key.toLowerCase() + '"]');
      if (k) press(k);
    });
    // "Twinkle, Twinkle, Little Star" (traditional melody, public domain)
    var tune = ['C', 'C', 'G', 'G', 'A', 'A', 'G', null, 'F', 'F', 'E', 'E', 'D', 'D', 'C'];
    document.getElementById('piano-play').addEventListener('click', function () {
      tune.forEach(function (note, n) {
        if (!note) return;
        var key = piano.querySelector('.key[data-note="' + note + '"]');
        play(parseFloat(key.getAttribute('data-freq')), n * 0.38, 0.5);
        setTimeout(function () { key.classList.add('down'); setTimeout(function () { key.classList.remove('down'); }, 250); }, n * 380);
      });
    });
  }

  /* ---------- scroll reveal ---------- */
  function initReveal() {
    if (reduceMotion || !('IntersectionObserver' in window)) return;
    var items = document.querySelectorAll('main section, .card, .photo');
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } });
    }, { threshold: 0.08 });
    items.forEach(function (el) {
      var r = el.getBoundingClientRect();
      if (r.top < window.innerHeight) return; // already visible: no animation
      el.classList.add('reveal'); io.observe(el);
    });
  }

  document.addEventListener('DOMContentLoaded', function () {
    initTheme(); initRoles(); initFlip(); initLightbox(); initSketch(); initPiano(); initReveal();
  });
})();
