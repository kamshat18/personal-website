/* Contact form: validates input, then opens the visitor's own email app (mailto).
   Nothing is sent to or stored on the server. */
(function () {
  'use strict';
  var TO = 'kbaktygerey18@gmail.com';

  function t(key, fallback) {
    return (window.siteDict && window.siteDict[key]) || fallback;
  }
  // strip control characters that could break the mailto header
  function clean(s) { return s.replace(/[\u0000-\u001F\u007F]/g, ' ').trim(); }

  document.addEventListener('DOMContentLoaded', function () {
    var form = document.getElementById('contact-form');
    if (!form) return;
    var name = document.getElementById('cf-name');
    var msg = document.getElementById('cf-msg');
    var nameErr = document.getElementById('cf-name-err');
    var msgErr = document.getElementById('cf-msg-err');
    var ok = document.getElementById('cf-ok');

    function setError(input, box, text) {
      box.textContent = text || '';
      if (text) input.setAttribute('aria-invalid', 'true'); else input.removeAttribute('aria-invalid');
    }

    form.addEventListener('submit', function (ev) {
      ev.preventDefault();
      ok.textContent = '';
      var n = clean(name.value);
      var m = msg.value.trim();
      var valid = true;
      if (n.length < 2 || n.length > 60) {
        setError(name, nameErr, t('con.err.name', 'Please enter your name (from 2 to 60 characters).')); valid = false;
      } else setError(name, nameErr, '');
      if (m.length < 10 || m.length > 1000) {
        setError(msg, msgErr, t('con.err.msg', 'Please write a message (from 10 to 1000 characters).')); valid = false;
      } else setError(msg, msgErr, '');
      if (!valid) { (nameErr.textContent ? name : msg).focus(); return; }

      var subject = t('con.subject', 'Message from your website') + ': ' + n;
      var href = 'mailto:' + TO + '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(m);
      ok.textContent = t('con.ok', 'Your email app should open now.');
      window.location.href = href;
    });

    // re-translate visible error messages when the language changes
    document.addEventListener('languagechange', function () {
      if (nameErr.textContent) nameErr.textContent = t('con.err.name', nameErr.textContent);
      if (msgErr.textContent) msgErr.textContent = t('con.err.msg', msgErr.textContent);
      if (ok.textContent) ok.textContent = t('con.ok', ok.textContent);
    });
  });
})();
