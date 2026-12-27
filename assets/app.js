(function () {
  var cfg = window.SITE || {};
  var burger = document.querySelector('.burger'), nav = document.querySelector('.nav');
  if (burger && nav) burger.addEventListener('click', function () { var o = nav.classList.toggle('open'); burger.setAttribute('aria-expanded', o); });

  /* ---- Pixel da Meta (só com consentimento) ---- */
  var PIX = cfg.pixel, KEY = 'etq-consent', ck = document.getElementById('ck');
  function getC() { try { return localStorage.getItem(KEY); } catch (e) { return null; } }
  function setC(v) { try { localStorage.setItem(KEY, v); } catch (e) {} }
  function loadPixel() {
    if (!PIX || window.fbq) return;
    !function (f, b, e, v, n, t, s) { if (f.fbq) return; n = f.fbq = function () { n.callMethod ? n.callMethod.apply(n, arguments) : n.queue.push(arguments); }; if (!f._fbq) f._fbq = n; n.push = n; n.loaded = !0; n.version = '2.0'; n.queue = []; t = b.createElement(e); t.async = !0; t.src = v; s = b.getElementsByTagName(e)[0]; s.parentNode.insertBefore(t, s); }(window, document, 'script', 'https://connect.facebook.net/en_US/fbevents.js');
    fbq('init', PIX); fbq('track', 'PageView');
  }
  function track(ev, data) { if (window.fbq && getC() === 'yes') fbq('track', ev, data || {}); }
  window.etqTrack = track;
  if (PIX) {
    var c = getC();
    if (c === 'yes') loadPixel(); else if (!c && ck) ck.hidden = false;
    var yes = document.getElementById('ck-yes'), no = document.getElementById('ck-no'), op = document.getElementById('ck-open');
    if (yes) yes.addEventListener('click', function () { setC('yes'); ck.hidden = true; loadPixel(); });
    if (no) no.addEventListener('click', function () { setC('no'); ck.hidden = true; if (window.fbq) { try { fbq('consent', 'revoke'); } catch (e) {} } });
    if (op) op.addEventListener('click', function (e) { e.preventDefault(); ck.hidden = false; });
    document.addEventListener('click', function (e) {
      var a = e.target.closest && e.target.closest('a[href^="https://wa.me"]');
      if (a) track('Contact', { content_name: document.title });
    });
  }
  var root = document.getElementById('lab'); if (!root) return;
  var T = cfg.themes, st = { tema: T[0].id, nome: '', fonte: 'r' };
  var q = new URLSearchParams(location.search), qt = q.get('tema');
  if (qt && T.some(function (t) { return t.id === qt; })) st.tema = qt;
  var inp = root.querySelector('#nome'), big = root.querySelector('.big'), sheet = root.querySelector('.sheet'), go = root.querySelector('#go');
  function th() { return T.filter(function (t) { return t.id === st.tema; })[0]; }
  function lbl(cls, name, t) {
    return '<div class="etq ' + cls + ' ' + (st.fonte === 'l' ? 'fx2' : '') + (st.fonte === 'u' ? ' up' : '') + '" style="--a:' + t.a + ';--b:' + t.b + ';--c:' + t.c + '"><svg class="ic" viewBox="0 0 100 100" aria-hidden="true"><use href="#t-' + t.id + '"/></svg><span class="nm"></span></div>';
  }
  function esc(s) { return s.replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function render() {
    var t = th(), n = st.nome.trim() || 'Nome', big_html = lbl('', n, t);
    big.innerHTML = big_html;
    var h = '';
    h += lbl('', n, t) + lbl('sq', n, t) + lbl('mini', n, t) + lbl('mini sq', n, t) + lbl('tiny', n, t) + lbl('tiny', n, t) + lbl('dot', n, t) + lbl('mini', n, t) + lbl('tiny', n, t) + lbl('dot', n, t);
    sheet.innerHTML = h;
    root.querySelectorAll('.nm').forEach(function (e, i) { e.textContent = n; });
    root.querySelectorAll('.etq.dot .nm').forEach(function (e) { e.style.display = 'none'; });
    var bl = big.firstChild, max = big.clientWidth - 8; bl.style.fontSize = '';
    var fs = parseFloat(getComputedStyle(bl).fontSize);
    while (bl.scrollWidth > max && fs > 14) { fs -= 2; bl.style.fontSize = fs + 'px'; }
    root.querySelectorAll('.th, .mini-th button').forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.t === st.tema); });
    var msg = 'Oi! Quero o kit de etiquetas escolares. Tema: ' + t.n + '.' + (st.nome.trim() ? ' Nome: ' + st.nome.trim() + '.' : '');
    go.href = 'https://wa.me/' + cfg.wa + '?text=' + encodeURIComponent(msg);
  }
  inp.addEventListener('input', function () { st.nome = inp.value; render(); });
  root.querySelectorAll('.mini-th button').forEach(function (b) { b.addEventListener('click', function () { st.tema = b.dataset.t; render(); track('ViewContent', { content_name: th().n, content_category: 'tema' }); }); });
  root.querySelectorAll('.chips button').forEach(function (b) { b.addEventListener('click', function () { st.fonte = b.dataset.f; root.querySelectorAll('.chips button').forEach(function (x) { x.setAttribute('aria-pressed', x === b); }); render(); }); });
  document.querySelectorAll('a[data-tema]').forEach(function (a) { a.addEventListener('click', function () { st.tema = a.dataset.tema; render(); }); });
  window.addEventListener('resize', render);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(render);
  render();
})();
