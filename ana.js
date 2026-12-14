/* Kültür Varlıkları — Türkçe dışındaki ana sayfalar: slayt, ilham kartları, sesli tur, rehber */
(function () {
  var A = window.KV_ANA; if (!A) return;
  var D = document, ROOT = D.documentElement.getAttribute('data-root') || '../', L = A.lang;
  function $(s, r) { return (r || D).querySelector(s); }
  function $$(s, r) { return [].slice.call((r || D).querySelectorAll(s)); }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }

  /* ---- slayt ---- */
  var sl = $('#slider');
  if (sl) {
    var slides = $$('.slide', sl), dots = $$('.dot', sl), cur = 0, timer = null;
    var RM = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)');
    var load = function (k) { var im = slides[(k + slides.length) % slides.length].querySelector('img[data-src]'); if (im) { if (im.dataset.srcset) { im.srcset = im.dataset.srcset; im.sizes = '100vw'; } im.src = im.dataset.src; im.removeAttribute('data-src'); } };
    var go = function (n) {
      cur = (n + slides.length) % slides.length; load(cur); load(cur + 1);
      slides.forEach(function (s, i) { s.classList.toggle('active', i === cur); s.setAttribute('aria-hidden', i !== cur); s.inert = i !== cur; });
      dots.forEach(function (d, i) { d.classList.remove('active', 'done'); if (i < cur) d.classList.add('done'); });
      void dots[cur].offsetWidth; dots[cur].classList.add('active');
      $('#counter').textContent = String(cur + 1).padStart(2, '0') + ' / ' + String(slides.length).padStart(2, '0');
      restart();
    };
    var restart = function () { clearInterval(timer); if (RM && RM.matches) return; timer = setInterval(function () { if (!sl.classList.contains('paused')) go(cur + 1); }, 7000); };
    // her açılışta farklı bir slaytla başla
    var k0 = Math.floor(Math.random() * slides.length);
    $('#prev').onclick = function () { go(cur - (A.rtl ? -1 : 1)); };
    $('#next').onclick = function () { go(cur + (A.rtl ? -1 : 1)); };
    dots.forEach(function (d) { d.onclick = function () { go(+d.dataset.go); }; });
    sl.addEventListener('mouseenter', function () { sl.classList.add('paused'); });
    sl.addEventListener('mouseleave', function () { sl.classList.remove('paused'); });
    sl.addEventListener('focusin', function () { sl.classList.add('paused'); });
    sl.addEventListener('focusout', function (e) { if (!sl.contains(e.relatedTarget)) sl.classList.remove('paused'); });
    var tx = null;
    sl.addEventListener('touchstart', function (e) { tx = e.touches[0].clientX; }, { passive: true });
    sl.addEventListener('touchend', function (e) { if (tx == null) return; var dx = e.changedTouches[0].clientX - tx; if (Math.abs(dx) > 50) go(cur + ((dx < 0) !== !!A.rtl ? 1 : -1)); tx = null; });
    go(k0);
    $$('[data-tour]', sl).forEach(function (b) { b.addEventListener('click', function () { tourPlay(+b.dataset.tour); }); });
  }

  /* ---- ilham kartları → listede ara ---- */
  $$('.ilham [data-q]').forEach(function (b) {
    b.addEventListener('click', function () {
      var q = $('#xq'); if (!q) return; var r = $('#xregion'); if (r) { r.value = ''; r.dispatchEvent(new Event('change')); }
      $$('[data-xreg]').forEach(function (x) { x.classList.remove('on'); });
      q.value = b.dataset.q; q.dispatchEvent(new Event('input'));
      ($('#xcount') || q).scrollIntoView({ behavior: 'smooth', block: 'center' });
    });
  });
  $$('[data-ask-focus]').forEach(function (a) { a.addEventListener('click', function () { setTimeout(function () { var i = $('#askIn'); if (i) i.focus({ preventScroll: true }); }, 400); }); });

  /* ---- sesli tur (sunucudaki doğal ses kaydı; yoksa cihaz sesi) ---- */
  var T = A.tour || [], ti = 0, ton = false, tok = 0, AUD = null, synth = window.speechSynthesis;
  var bar = D.createElement('div'); bar.className = 'tourbar';
  bar.innerHTML = '<span class="ph"></span><div class="tinfo"><b></b><small></small></div><button type="button" data-t="prev" aria-label="' + esc(A.s.prev) + '">⏮</button><button type="button" class="main" data-t="toggle">❚❚</button><button type="button" data-t="next" aria-label="' + esc(A.s.next) + '">⏭</button><button type="button" data-t="close" aria-label="✕">✕</button>';
  D.body.appendChild(bar);
  function paint(msg) {
    var it = T[ti]; var ph = bar.firstElementChild; var n = D.createElement(it[3] ? 'img' : 'span');
    if (it[3]) { n.src = ROOT + it[3]; n.alt = ''; } else n.className = 'ph';
    bar.replaceChild(n, ph);
    bar.querySelector('b').textContent = it[0];
    bar.querySelector('small').textContent = msg || (A.s.tour + ' · ' + (ti + 1) + '/' + T.length);
    bar.querySelector('.main').textContent = ton ? '❚❚' : '▶';
  }
  function stop() { tok++; ton = false; if (AUD) { try { AUD.pause(); } catch (e) {} } if (synth) try { synth.cancel(); } catch (e) {} }
  function next() { if (ti < T.length - 1) tourPlay(ti + 1); else { ton = false; paint(); } }
  function device(it, my) {
    if (!synth || typeof SpeechSynthesisUtterance === 'undefined') { ton = false; paint(A.s.t_unsup); return; }
    var u = new SpeechSynthesisUtterance(it[0] + '. ' + it[1]); u.lang = A.voice;
    var vs = synth.getVoices().filter(function (v) { return v.lang && v.lang.toLowerCase().indexOf(A.voice.slice(0, 2)) === 0; });
    if (vs.length) u.voice = vs[0]; else if (synth.getVoices().length) { ton = false; paint(A.s.t_novoice); return; }
    u.onend = function () { if (my === tok && ton) next(); };
    synth.speak(u);
  }
  function tourPlay(i) {
    stop(); ti = (i + T.length) % T.length; var my = ++tok, it = T[ti]; ton = true; bar.classList.add('show'); paint();
    fetch(ROOT + 'api/seslendir.php?sid=' + encodeURIComponent(it[4]) + '&lang=' + L, { headers: { 'Accept': 'application/json' } })
      .then(function (r) { return r.json().then(function (j) { return r.ok && j.url ? j.url : null; }); }).catch(function () { return null; })
      .then(function (url) {
        if (my !== tok) return;
        if (!url) { device(it, my); return; }
        AUD = new Audio(url); AUD.setAttribute('playsinline', '');
        AUD.onended = function () { if (my === tok && ton) next(); };
        AUD.onerror = function () { if (my === tok) device(it, my); };
        var p = AUD.play(); if (p && p.catch) p.catch(function () { if (my === tok) { ton = false; paint(); } });
      });
  }
  bar.addEventListener('click', function (e) {
    var b = e.target.closest('[data-t]'); if (!b) return; var t = b.dataset.t;
    if (t === 'prev') tourPlay(ti - 1); else if (t === 'next') tourPlay(ti + 1);
    else if (t === 'close') { stop(); bar.classList.remove('show'); }
    else if (ton) { stop(); paint(); } else tourPlay(ti);
  });
  var ts = $('#tourStart'); if (ts) ts.onclick = function () { tourPlay(0); };

  /* ---- rehbere sor (yapay zekâ; soru hangi dildeyse o dilde yanıtlar) ---- */
  var chat = $('#chat'), hist = [], SL = null;
  function add(h, who) { var d = D.createElement('div'); d.className = 'msg ' + who; d.innerHTML = h; chat.appendChild(d); chat.scrollTop = chat.scrollHeight; return d; }
  function slugs() { return SL ? Promise.resolve(SL) : fetch(ROOT + 'data.json').then(function (r) { return r.json(); }).then(function (a) { SL = {}; a.forEach(function (x) { SL[x.sid] = x.slug; }); return SL; }).catch(function () { return (SL = {}); }); }
  function render(txt) {
    return slugs().then(function (m) {
      add(esc(txt).replace(/\[\[([A-Z0-9]{4,6})\|([^\]]{1,120})\]\]/g, function (x, id, nm) { return m[id] ? '<a class="inl" href="yer/' + m[id] + '.html">' + nm + '</a>' : nm; }).replace(/\n/g, '<br>'), 'bot');
    });
  }
  function ask(q) {
    q = (q || '').trim(); if (!q || !chat) return; add(esc(q), 'user');
    var ty = add('<span class="typing"><i></i><i></i><i></i></span>', 'bot');
    fetch(ROOT + 'api/rehber.php', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ question: q, history: hist, lang: L }) })
      .then(function (r) { return r.json().catch(function () { return null; }).then(function (j) { return [r.status, j]; }); })
      .then(function (x) {
        ty.remove(); var j = x[1];
        if (j && j.answer) { hist.push({ role: 'user', content: q }, { role: 'assistant', content: j.answer }); hist = hist.slice(-6); return render(j.answer); }
        add(esc(x[0] === 429 ? A.s.a_busy : A.s.a_err), 'bot');
      }).catch(function () { ty.remove(); add(esc(A.s.a_err), 'bot'); });
  }
  if (chat) {
    add(esc(A.s.a_hi), 'bot');
    $('#askForm').addEventListener('submit', function (e) { e.preventDefault(); var i = $('#askIn'); ask(i.value); i.value = ''; });
    $$('[data-ask]').forEach(function (b) { b.addEventListener('click', function () { ask(b.dataset.ask); }); });
  }
})();
