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
  var NF = ['Louise', 'Alice', 'Helena', 'Valentina', 'Maria', 'Sofia', 'Laura', 'Isabela', 'Manuela', 'Cecília', 'Lara', 'Júlia', 'Beatriz', 'Luna', 'Aurora'];
  var NM = ['Noah', 'Miguel', 'Theo', 'Arthur', 'Davi', 'Heitor', 'Gael', 'Bernardo', 'Lucas', 'Enzo', 'Pedro', 'Benício', 'Samuel', 'Gabriel', 'Joaquim'];
  function shuf(a) { a = a.slice(); for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  (function () {
    var girls = shuf(NF), boys = shuf(NM), gset = ['Louise', 'Alice', 'Lara', 'Sofia'];
    document.querySelectorAll('.stage .etq .nm').forEach(function (e) {
      var isG = gset.indexOf(e.textContent.trim()) > -1;
      e.textContent = (isG ? girls : boys).pop();
    });
  })();
  var root = document.getElementById('lab'); if (!root) return;
  var T = cfg.themes, st = { tema: T[0].id, nome: '', fonte: 'c' };
  var q = new URLSearchParams(location.search), qt = q.get('tema');
  if (qt && T.some(function (t) { return t.id === qt; })) st.tema = qt;
  var inp = root.querySelector('#nome'), fol = root.querySelector('#folha'), go = root.querySelector('#go'), fol2 = document.getElementById('folha2'), cap2 = document.getElementById('kitcap'), wa2 = document.getElementById('kitwa');
  var exF = NF[Math.floor(Math.random() * NF.length)], exM = NM[Math.floor(Math.random() * NM.length)];
  function exName(t) { return t.cat === 'm' ? exM : t.cat === 'f' ? exF : (exF.length % 2 ? exF : exM); }
  function th() { return T.filter(function (t) { return t.id === st.tema; })[0]; }
  function art(t, i) {
    if (t.arts && t.arts.length) return '<img src="assets/temas/' + t.id + '/' + t.arts[i % t.arts.length] + '" alt="">';
    return '<svg viewBox="0 0 100 100" aria-hidden="true"><use href="#t-' + t.id + '"/></svg>';
  }
  var DECO = ['d-heart', 'd-star', 'd-paw', 'd-heart', 'd-star'];
  function deco(i) { return '<svg class="dc" viewBox="0 0 24 24" aria-hidden="true"><use href="#' + DECO[i % DECO.length] + '"/></svg>'; }
  var PAL = {
    gatinhos: [['#FBCFE8', '#FFF1F7'], ['#FCE7D6', '#FFF8F1'], ['#FDE7C4', '#FFF8EA'], ['#FBD5E8', '#FFF4E6']],
    princesas: [['#E9D5FF', '#FBF5FF'], ['#FBCFE8', '#FFF5FA'], ['#FDE68A', '#FFFBEB'], ['#DDD6FE', '#F5F3FF']],
    fazendinha: [['#F5C6F0', '#FFF1FB'], ['#FDE68A', '#FFFBEB'], ['#E9D5FF', '#FAF5FF'], ['#BAE6FD', '#F0F9FF']],
    escola: [['#93C5FD', '#EFF6FF'], ['#FDBA74', '#FFF7ED'], ['#FDE68A', '#FFFBEB'], ['#BAE6FD', '#F0F9FF']],
    escola2: [['#F9A8D4', '#FDF2F8'], ['#FDE68A', '#FFFBEB'], ['#BBF7D0', '#F0FDF4'], ['#DDD6FE', '#F5F3FF']],
    exploradores: [['#7DD3FC', '#E0F2FE'], ['#FDE047', '#FEFCE8'], ['#86EFAC', '#F0FDF4'], ['#FDBA74', '#FFF7ED']],
    espaco: [['#60A5FA', '#EFF6FF'], ['#FDBA74', '#FFF7ED'], ['#93C5FD', '#F0F9FF'], ['#C4B5FD', '#F5F3FF']],
    futebol: [['#93C5FD', '#EFF6FF'], ['#FDE047', '#FEFCE8'], ['#86EFAC', '#F0FDF4'], ['#7DD3FC', '#F0F9FF']],
    dinossauros: [['#86EFAC', '#F0FDF4'], ['#FDBA74', '#FFF7ED'], ['#93C5FD', '#EFF6FF'], ['#C4B5FD', '#F5F3FF']],
    carros: [['#FCA5A5', '#FEF2F2'], ['#FDE047', '#FEFCE8'], ['#93C5FD', '#EFF6FF'], ['#86EFAC', '#F0FDF4']],
    oceano: [['#7DD3FC', '#F0F9FF'], ['#86EFAC', '#F0FDF4'], ['#FDBA74', '#FFF7ED'], ['#C4B5FD', '#F5F3FF']],
    pandinha: [['#F9A8D4', '#FDF2F8'], ['#FBCFE8', '#FFF1F7'], ['#F5D0FE', '#FDF4FF'], ['#FECDD3', '#FFF1F2']],
    games: [['#A5B4FC', '#EEF2FF'], ['#C4B5FD', '#F5F3FF'], ['#86EFAC', '#F0FDF4'], ['#FDE047', '#FEFCE8']],
    flores: [['#F9A8D4', '#FDF2F8'], ['#FDE68A', '#FFFBEB'], ['#BBF7D0', '#F0FDF4'], ['#FBCFE8', '#FFF1F7']],
    robos: [['#7DD3FC', '#F0F9FF'], ['#FDE047', '#FEFCE8'], ['#A5B4FC', '#EEF2FF'], ['#86EFAC', '#F0FDF4']],
    arcoiris: [['#F9A8D4', '#FDF2F8'], ['#FDE68A', '#FFFBEB'], ['#BAE6FD', '#F0F9FF'], ['#DDD6FE', '#F5F3FF']],
    unicornio: [['#F9A8D4', '#FDF2F8'], ['#FDE68A', '#FFFBEB'], ['#DDD6FE', '#F5F3FF'], ['#BAE6FD', '#F0F9FF']],
    personalizado: [['#DDD6FE', '#F5F3FF'], ['#FBCFE8', '#FFF1F7'], ['#FDE68A', '#FFFBEB'], ['#BAE6FD', '#F0F9FF']],
    pop: [['#7DD3FC', '#E0F2FE'], ['#FDBA74', '#FFEDD5'], ['#BEF264', '#ECFCCB'], ['#C4B5FD', '#FAE8FF']]
  };
  function pal(t, i) { var p = (PAL[t.id] || [[t.a, '#fff'], [t.b, '#fff'], [t.a, t.b], [t.b, '#fff']])[i % 4]; return '--l1:' + p[0] + ';--l2:' + p[1]; }
  function fl(kind, t, i, name) {
    return '<div class="fl ' + kind + ' v' + (i % 4) + '" style="' + pal(t, i) + '"><span class="fa">' + art(t, i) + '</span><span class="nm">' + esc(name) + '</span>' + deco(i) + '</div>';
  }
  function esc(s) { return s.replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function rep(n, f) { var h = ''; for (var i = 0; i < n; i++) h += f(i); return h; }
  function folha(t, n) {
    var photo = t.hero && /\.jpe?g$/i.test(t.hero);
    var hero = t.hero ? '<img src="assets/temas/' + t.id + '/' + t.hero + '" alt="">' : '<svg viewBox="0 0 100 100" aria-hidden="true"><use href="#t-' + t.id + '"/></svg>';
    var rounds = rep(4, function (i) { return '<div class="rd"><span class="fa">' + art(t, i) + '</span></div>'; })
      + '<div class="rd rn"><span class="nm">' + esc(n) + '</span>' + deco(0) + '</div>';
    return '<div class="f-head"><img class="f-logo" src="assets/logo.png" alt=""><span class="f-title">' + esc(t.n) + '</span></div>'
      + '<div class="f-hero' + (photo ? ' ph' : '') + '">' + hero + '</div>'
      + '<div class="f-big">' + rep(4, function (i) { return fl('lg', t, i, n); }) + '</div>'
      + '<div class="f-med">' + rep(3, function (i) { return fl('med', t, i + 1, n); }) + '</div>'
      + '<div class="f-small">' + rep(12, function (i) { return fl('sm', t, i % 4, n); }) + '</div>'
      + '<div class="f-round">' + rounds + '</div>';
  }
  function fit() { fitIn(fol); if (fol2) fitIn(fol2); }
  function fitIn(box) {
    box.querySelectorAll('.fl .nm').forEach(function (e) {
      e.style.fontSize = ''; e.parentNode.classList.remove('noart');
      var s = parseFloat(getComputedStyle(e).fontSize), k = 0;
      var floor = e.parentNode.classList.contains('sm') ? 6.5 : 8;
      while (e.scrollWidth > e.clientWidth + 0.5 && s > floor && k++ < 40) { s *= 0.94; e.style.fontSize = s + 'px'; }
      if (e.scrollWidth > e.clientWidth + 0.5) { e.parentNode.classList.add('noart'); k = 0; s = Math.max(s, floor); while (e.scrollWidth > e.clientWidth + 0.5 && s > 4 && k++ < 40) { s *= 0.94; e.style.fontSize = s + 'px'; } }
    });
  }
  if (window.ResizeObserver) new ResizeObserver(function () { fit(); }).observe(fol); if (fol2 && window.ResizeObserver) new ResizeObserver(function () { fitIn(fol2); }).observe(fol2);
  if (document.fonts) { document.fonts.addEventListener && document.fonts.addEventListener('loadingdone', fit); document.fonts.ready && document.fonts.ready.then(fit); }
  setTimeout(fit, 400); setTimeout(fit, 1200);
  function render() {
    var t = th(), n = (st.nome.trim() || exName(t));
    var nf = Math.min(1, 8 / Math.max(n.length, 1));
    inp.placeholder = 'Ex.: ' + exName(t);
    fol.style.cssText = '--a:' + t.a + ';--b:' + t.b + ';--c:' + t.c + ';--nf:' + nf.toFixed(3);
    fol.style.setProperty('--bgimg', (t.hero && /\.jpe?g$/i.test(t.hero)) ? 'url(' + new URL('assets/temas/' + t.id + '/' + t.hero, location.href).href + ')' : 'none');
    fol.className = 'folha' + (st.fonte === 'l' ? ' fx2' : '') + (st.fonte === 'c' ? ' fxc' : '') + (st.fonte === 'u' ? ' up' : '') + (n.length > 9 ? ' long' : '');
    fol.innerHTML = folha(t, n);
    if (fol2) { fol2.style.cssText = fol.style.cssText; fol2.className = fol.className; fol2.innerHTML = fol.innerHTML; }
    if (cap2) cap2.textContent = 'Sua prévia: ' + t.n + (st.nome.trim() ? ' · ' + st.nome.trim() : '');
    fit();
    root.querySelectorAll('.th, .mini-th button').forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.t === st.tema); });
    var pn = document.getElementById('pers-note'); if (pn) pn.hidden = t.id !== 'personalizado';
    var msg = t.id === 'personalizado' ? 'Oi! Quero etiquetas personalizadas (com uma imagem minha ou com meu filho virando personagem).' + (st.nome.trim() ? ' Nome: ' + st.nome.trim() + '.' : '')
      : 'Oi! Quero o kit de etiquetas escolares. Tema: ' + t.n + '.' + (st.nome.trim() ? ' Nome: ' + st.nome.trim() + '.' : '');
    go.href = 'https://wa.me/' + cfg.wa + '?text=' + encodeURIComponent(msg);
    if (wa2) wa2.href = go.href;
  }
  inp.addEventListener('input', function () { st.nome = inp.value; render(); });
  root.querySelectorAll('.mini-th button').forEach(function (b) { b.addEventListener('click', function () { st.tema = b.dataset.t; render(); track('ViewContent', { content_name: th().n, content_category: 'tema' }); }); });
  root.querySelectorAll('.chips button').forEach(function (b) { b.addEventListener('click', function () { st.fonte = b.dataset.f; root.querySelectorAll('.chips button').forEach(function (x) { x.setAttribute('aria-pressed', x === b); }); render(); }); });
  document.querySelectorAll('a[data-tema]').forEach(function (a) { a.addEventListener('click', function () { st.tema = a.dataset.tema; render(); }); });
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(render);
  render();
})();

(function () {
  document.querySelectorAll('.cat-tabs').forEach(function (tb) {
    var target = tb.nextElementSibling;
    tb.querySelectorAll('button').forEach(function (btn) {
      btn.addEventListener('click', function () {
        var c = btn.dataset.c;
        tb.querySelectorAll('button').forEach(function (x) { x.setAttribute('aria-pressed', x === btn); });
        if (target) Array.prototype.forEach.call(target.children, function (el) { el.hidden = !!c && el.dataset.cat !== c && el.dataset.cat !== 'all'; });
      });
    });
  });
})();
