/* Kültür Varlıkları — 8 dilli yan menü (16 Ara 2026, GPT prototipi "Menu.html" uyarlaması).
   app.js tarafından yüklenir. Sayfa HTML'ine dokunmaz: üstteki "Daha fazla" menüsünün yerine bir Menü düğmesi koyar,
   eski bağlantıların hepsini menüde korur. Açılışta kapalıdır. */
(function () {
  'use strict';
  var d = document, H = d.documentElement;
  if (d.getElementById('kvm')) return;
  var $ = function (s, c) { return (c || d).querySelector(s); }, $$ = function (s, c) { return Array.prototype.slice.call((c || d).querySelectorAll(s)); };
  var lang = (H.lang || 'tr').slice(0, 2).toLowerCase();
  var TX = {
    tr: 'Menü|Menüde ara|Kapat|Dil seçin|Keşfet|Harita|Tarih|Rotalar|Akademi|Listem|Ara|Acil durum|Katkı yap|Uygarlıklar|Tanıtım filmleri|Arkeoloji ve Bilim|Yıldız eserler|Doğa|Zaman Çizelgesi|Rehbere Sor|Öğretmenler için|MüzeKart|Bugünün keşifleri|Tarihte yolculuk|Diğer sayfalar|Sonuç bulunamadı|Ana sayfa',
    en: 'Menu|Search the menu|Close|Choose a language|Explore|Map|History|Routes|Academy|My list|Search|Emergency|Contribute|Civilizations|Short films|Archaeology and Science|Masterpieces|Nature|Timeline|Ask the guide|For teachers|Museum Pass|Today’s discoveries|Journey through history|More pages|No results|Home',
    de: 'Menü|Menü durchsuchen|Schließen|Sprache wählen|Entdecken|Karte|Geschichte|Routen|Akademie|Meine Liste|Suche|Notfall|Mitmachen|Kulturen|Kurzfilme|Archäologie und Wissenschaft|Meisterwerke|Natur|Zeitleiste|Reiseführer fragen|Für Lehrkräfte|Museumspass|Heute entdecken|Reise durch die Geschichte|Weitere Seiten|Keine Treffer|Startseite',
    es: 'Menú|Buscar en el menú|Cerrar|Elegir idioma|Explorar|Mapa|Historia|Rutas|Academia|Mi lista|Buscar|Emergencias|Colabora|Civilizaciones|Cortometrajes|Arqueología y ciencia|Obras maestras|Naturaleza|Cronología|Preguntar al guía|Para docentes|Pase de museos|Descubrimientos de hoy|Viaje por la historia|Más páginas|Sin resultados|Inicio',
    ar: 'القائمة|ابحث في القائمة|إغلاق|اختر اللغة|استكشف|الخريطة|التاريخ|المسارات|الأكاديمية|قائمتي|بحث|الطوارئ|ساهم معنا|الحضارات|أفلام قصيرة|الآثار والعلوم|روائع المتاحف|الطبيعة|الخط الزمني|اسأل المرشد|للمعلمين|بطاقة المتاحف|اكتشافات اليوم|رحلة عبر التاريخ|صفحات أخرى|لا توجد نتائج|الرئيسية',
    hi: 'मेन्यू|मेन्यू में खोजें|बंद करें|भाषा चुनें|खोजबीन|मानचित्र|इतिहास|मार्ग|अकादमी|मेरी सूची|खोजें|आपातकाल|योगदान दें|सभ्यताएँ|लघु फ़िल्में|पुरातत्व और विज्ञान|प्रमुख कृतियाँ|प्रकृति|समयरेखा|गाइड से पूछें|शिक्षकों के लिए|संग्रहालय पास|आज की खोजें|इतिहास की यात्रा|अन्य पृष्ठ|कोई परिणाम नहीं|मुखपृष्ठ',
    zh: '菜单|搜索菜单|关闭|选择语言|探索|地图|历史|路线|学院|我的清单|搜索|紧急求助|参与贡献|文明|短片|考古与科学|镇馆之宝|自然|时间线|询问导游|教师专区|博物馆通票|今日发现|历史之旅|更多页面|未找到结果|首页',
    ja: 'メニュー|メニュー内を検索|閉じる|言語を選択|探す|地図|歴史|モデルコース|アカデミー|マイリスト|検索|緊急時|情報を寄せる|文明と時代|紹介動画|考古学と科学|名品|自然|年表|ガイドに質問|教員向け|ミュージアムパス|今日の発見|歴史を巡る旅|その他のページ|該当なし|ホーム'
  };
  if (!TX[lang]) lang = 'en';
  var t = TX[lang].split('|');
  var NAMES = { tr: 'Türkçe', en: 'English', de: 'Deutsch', es: 'Español', ar: 'العربية', hi: 'हिन्दी', zh: '简体中文', ja: '日本語' };
  var P = { logo: 'M2 8V6L12 2L22 6V8H2 M4 10H20 M5 12V19 M9 12V19 M15 12V19 M19 12V19 M3 21H21', menu: 'M3 5H21M3 12H21M3 19H21', x: 'M5 5L19 19M19 5L5 19', down: 'M5 9L12 16L19 9', arrow: 'M4 12H20M14 6L20 12L14 18', globe: 'M2 12a10 10 0 1 0 20 0a10 10 0 1 0 -20 0M2 12H22M12 2C6 6 6 18 12 22C18 18 18 6 12 2', kesfet: 'M2 12a10 10 0 1 0 20 0a10 10 0 1 0 -20 0 M16 7L10 10L8 17L14 14Z', harita: 'M2 5L9 2L15 5L22 2V19L15 22L9 19L2 22ZM9 2V19M15 5V22', tarih: 'M3 11A9 9 0 1 1 5 18M2 6L3 12L8 10M12 7V12L16 15', rota: 'M6 18H17A3 3 0 0 0 17 12H7A3 3 0 0 1 7 6H17M6 18a2 2 0 1 1 -4 0a2 2 0 1 1 4 0M21 6a2 2 0 1 1 -4 0a2 2 0 1 1 4 0', akademi: 'M12 3L1 9L12 15L23 9ZM5 12V17Q12 22 19 17V12M22 10V17', liste: 'M5 3H19V21L12 16L5 21Z', ara: 'M18 10a8 8 0 1 1 -16 0a8 8 0 1 1 16 0M16 16L22 22', acil: 'M2 12a10 10 0 1 0 20 0a10 10 0 1 0 -20 0M12 7V17M7 12H17', katki: 'M12 20L3 11C-1 4 8 1 12 7C16 1 25 4 21 11Z', kart: 'M2 5H22V19H2ZM2 10H22M6 15H10', link: 'M4 12H20', tick: 'M3 12L9 18L21 6' };
  function ic(k, cl) { return '<svg aria-hidden="true" viewBox="0 0 24 24"' + (cl ? ' class="' + cl + '"' : '') + '><path d="' + P[k] + '"/></svg>'; }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }

  /* kök ve dil ana sayfası: app.js'nin adresinden */
  var sc = $$('script[src*="app.js"]')[0], ROOT;
  try { ROOT = new URL('.', sc ? sc.src : location.href).href; } catch (x) { ROOT = '/'; }
  var BASE = ROOT + (lang === 'tr' ? '' : lang + '/');
  var path = location.pathname, onHome = /\/(index\.html)?$/.test(path) && (lang === 'tr' ? new URL(ROOT).pathname === path.replace(/index\.html$/, '') : /\/[a-z]{2}\/(index\.html)?$/.test(path));
  function sec(id) { return onHome && d.getElementById(id) ? '#' + id : BASE + '#' + id; }
  var teach = lang === 'tr' ? ROOT + 'ogretmenler.html' : ROOT + 'en/teachers.html';
  var U = {
    kesfet: sec('kesfet'), harita: BASE + 'harita.html', tarih: sec('tarih'), rota: BASE + 'rotalar/', akademi: sec('akademi'), liste: BASE + 'listem.html',
    ara: sec('ara'), acil: BASE + 'acil.html', katki: BASE + 'katki.html', uyg: BASE + 'uygarliklar/', film: BASE + 'tanitim/', ark: BASE + 'arkeoloji.html',
    eser: BASE + 'eserler/', doga: BASE + 'doga/', zaman: BASE + 'zaman-cizelgesi.html', rehber: sec('rehber'), ogr: teach, kart: 'https://muze.gov.tr/MuseumPass'
  };
  var L = { kesfet: 4, harita: 5, tarih: 6, rota: 7, akademi: 8, liste: 9, ara: 10, acil: 11, katki: 12, uyg: 13, film: 14, ark: 15, eser: 16, doga: 17, zaman: 18, rehber: 19, ogr: 20, kart: 21 };
  function lab(k) { return t[L[k]] + (k === 'ogr' && lang !== 'tr' && lang !== 'en' ? ' (EN)' : ''); }
  /* fotoğraflı başlık kartları: sitedeki onaylı Commons görselleri (künyesi altında) */
  var FT = {
    kesfet: ['Y1571', 'AHMET2528', 'https://commons.wikimedia.org/wiki/File:Yerk%C3%B6pr%C3%BC_%C5%9Eelalesi.jpg', 22],
    tarih: ['Y1677', 'Dosseman', 'https://commons.wikimedia.org/wiki/File:Cambazl%C4%B1_Kilisesi_7110.jpg', 23],
    akademi: ['Y1625', 'Kocaeligönüllüsü', 'https://commons.wikimedia.org/wiki/File:Hereke_kalesi_(1)_01.jpg', 8]
  };
  var GR = { kesfet: ['doga', 'rehber'], tarih: ['uyg', 'zaman', 'eser'], akademi: ['ark', 'ogr', 'film'] };
  var ICON = { harita: 'harita', rota: 'rota', liste: 'liste', ara: 'ara', kart: 'kart', katki: 'katki', acil: 'acil' };
  function a(k, mode) {
    var u = U[k], ext = /^https?:/.test(u) && u.indexOf(ROOT) !== 0;
    return '<a href="' + esc(u) + '" data-k="' + k + '"' + (k === 'ara' ? ' data-ksrch' : '') + (ext ? ' target="_blank" rel="noopener"' : '') + '>' + (mode === 'icon' ? ic(ICON[k]) : '') + '<span>' + esc(lab(k)) + (ext ? ' ↗' : '') + '</span>' + (mode === 'arrow' ? ic('arrow', 'kvm-ar') : '') + '</a>';
  }

  /* eski "Daha fazla" bağlantılarından menüde karşılığı olmayanlar ("Diğer sayfalar") */
  var more = $('header details.more'), extra = [];
  var bilinen = /(harita\.html|rotalar\/|listem\.html|uygarliklar\/|tanitim\/|arkeoloji\.html|eserler\/|doga\/|zaman-cizelgesi\.html|ogretmenler\.html|teachers\.html|MuseumPass|katki\.html|acil\.html|#rehber|#kesfet|#tarih|#akademi|#ara)$/;
  if (more) $$('.more-in a', more).forEach(function (x) {
    var h = x.getAttribute('href') || ''; if (!h || bilinen.test(h) || x.classList.contains('mob')) return;
    var href = x.href; if (/(^|\/)(index\.html)?$/.test(h) && !/^https?:/.test(h)) return;
    if (extra.some(function (e) { return e[0] === href; })) return;
    extra.push([href, (x.textContent || '').replace('↗', '').trim(), x.target === '_blank']);
  });

  /* dil karşılıkları: üst menüdeki dil seçicisi aynı sayfanın diğer dillerini gösterir */
  var LANGS = {};
  $$('header details.langs a[hreflang], header details.hlangs a[hreflang]').concat($$('link[rel=alternate][hreflang]')).forEach(function (x) {
    var hl = (x.getAttribute('hreflang') || '').slice(0, 2); if (NAMES[hl] && !LANGS[hl]) LANGS[hl] = x.href;
  });
  Object.keys(NAMES).forEach(function (l) { if (!LANGS[l]) LANGS[l] = ROOT + (l === 'tr' ? '' : l + '/'); });

  /* panel */
  var dlg = d.createElement('dialog'); dlg.id = 'kvm'; dlg.className = 'kvm'; dlg.setAttribute('aria-label', t[0]);
  var group = 'kesfet';
  function head(withSearch) {
    return '<div class="kvm-head"><div class="kvm-row"><a class="kvm-brand" href="' + esc(BASE) + '">' + ic('logo') + 'Kültür Varlıkları</a><button type="button" class="kvm-close" data-close aria-label="' + esc(t[2]) + '">' + ic('x') + '</button></div>' +
      (withSearch ? '<label class="kvm-field">' + ic('ara') + '<input type="search" aria-label="' + esc(t[1]) + '" placeholder="' + esc(t[1]) + '" autocomplete="off"></label>' : '') + '</div>';
  }
  function foot(langs) {
    return '<div class="kvm-foot"><a class="kvm-sos" href="' + esc(U.acil) + '">' + ic('acil') + '112 · ' + esc(t[11]) + '</a><button type="button" class="kvm-tool" ' + (langs ? 'data-menu' : 'data-langs') + '>' + ic(langs ? 'menu' : 'globe') + '<span>' + esc(langs ? t[0] : NAMES[lang]) + '</span></button></div>';
  }
  function feature(g) {
    var f = FT[g];
    return '<a class="kvm-feat" href="' + esc(U[g]) + '" data-k="' + g + '" style="background-image:linear-gradient(0deg,#031e1dd9,transparent 95%),url(' + ROOT + 'img/md/' + f[0] + '.jpg)"><span>' + esc(t[f[3]]) + '</span>' + ic('arrow', 'kvm-ar') + '</a>' +
      '<a class="kvm-cr" href="' + esc(f[2]) + '" target="_blank" rel="noopener">📷 ' + esc(f[1]) + ' · CC BY-SA 4.0 · Wikimedia Commons</a>';
  }
  function menu() {
    var h = head(true) + '<div class="kvm-scroll"><div class="kvm-normal"><nav class="kvm-quick">' + ['harita', 'rota', 'liste'].map(function (k) { return a(k, 'icon'); }).join('') + '</nav>' +
      ['kesfet', 'tarih', 'akademi'].map(function (g) {
        return '<div class="kvm-det' + (group === g ? ' open' : '') + '" data-g="' + g + '"><button type="button" class="kvm-sum" aria-expanded="' + (group === g) + '">' + ic(g) + '<span>' + esc(t[L[g]]) + '</span>' + ic('down', 'kvm-dn') + '</button><div class="kvm-grp"' + (group === g ? '' : ' hidden') + '>' + feature(g) + GR[g].map(function (k) { return a(k, 'arrow'); }).join('') + '</div></div>';
      }).join('') +
      '<div class="kvm-links">' + ['ara', 'kart', 'katki'].map(function (k) { return a(k, 'icon'); }).join('') + '</div>' +
      (extra.length ? '<div class="kvm-extra"><h2>' + esc(t[24]) + '</h2>' + extra.map(function (e) { return '<a href="' + esc(e[0]) + '"' + (e[2] ? ' target="_blank" rel="noopener"' : '') + '><span>' + esc(e[1]) + '</span>' + ic('arrow', 'kvm-ar') + '</a>'; }).join('') + '</div>' : '') +
      '</div><div class="kvm-results" aria-live="polite"></div></div>' + foot(false);
    dlg.innerHTML = '<div class="kvm-panel">' + h + '</div>';
    var inp = $('.kvm-field input', dlg), all = Object.keys(L).filter(function (k) { return k !== 'kesfet' || true; });
    inp.addEventListener('input', function () {
      var q = inp.value.trim().toLocaleLowerCase(lang), res = $('.kvm-results', dlg);
      $('.kvm-normal', dlg).hidden = !!q;
      if (!q) { res.innerHTML = ''; return; }
      var hit = all.filter(function (k) { return (lab(k) + (k === 'acil' ? ' 112' : '')).toLocaleLowerCase(lang).indexOf(q) >= 0; }).map(function (k) { return a(k, 'arrow'); });
      extra.forEach(function (e) { if (e[1].toLocaleLowerCase(lang).indexOf(q) >= 0) hit.push('<a href="' + esc(e[0]) + '"><span>' + esc(e[1]) + '</span>' + ic('arrow', 'kvm-ar') + '</a>'); });
      res.innerHTML = hit.join('') || '<p>' + esc(t[25]) + '</p>';
      $('.kvm-scroll', dlg).scrollTop = 0;
    });
  }
  function langs() {
    dlg.innerHTML = '<div class="kvm-panel">' + head(false) + '<div class="kvm-scroll"><div class="kvm-langs"><h2>' + esc(t[3]) + '</h2>' +
      Object.keys(NAMES).map(function (l) { return '<a href="' + esc(LANGS[l]) + '" lang="' + l + '" hreflang="' + l + '"' + (l === lang ? ' aria-current="true"' : '') + '><strong>' + l.toUpperCase() + '</strong><span>' + NAMES[l] + '</span>' + (l === lang ? ic('tick') : '') + '</a>'; }).join('') + '</div></div>' + foot(true) + '</div>';
  }
  var opener = null, jumped = false;
  function open(which) {
    if (which === 'langs') langs(); else menu();
    if (!dlg.open) { opener = d.activeElement; try { dlg.showModal(); } catch (x) { dlg.setAttribute('open', ''); } H.classList.add('kvm-on'); }
    var c = $('[data-close]', dlg); if (c) c.focus({ preventScroll: true });
  }
  function close() { if (dlg.open) { try { dlg.close(); } catch (x) { dlg.removeAttribute('open'); } } }
  dlg.addEventListener('close', function () { H.classList.remove('kvm-on'); if (jumped) { jumped = false; return; } if (opener && opener.focus && d.contains(opener)) try { opener.focus({ preventScroll: true }); } catch (x) {} });
  dlg.addEventListener('click', function (e) {
    if (e.target === dlg) { close(); return; }
    var b = e.target.closest('button, a'); if (!b) return;
    if (b.hasAttribute('data-close')) { close(); return; }
    if (b.hasAttribute('data-langs')) { open('langs'); return; }
    if (b.hasAttribute('data-menu')) { open('menu'); return; }
    if (b.classList.contains('kvm-sum')) {
      var g = b.parentNode.getAttribute('data-g'); group = group === g ? '' : g;
      $$('.kvm-det', dlg).forEach(function (x) { var on = x.getAttribute('data-g') === group; x.classList.toggle('open', on); $('.kvm-grp', x).hidden = !on; $('.kvm-sum', x).setAttribute('aria-expanded', on); });
      if (group) b.parentNode.scrollIntoView({ block: 'nearest' });
      return;
    }
    if (b.tagName === 'A') {
      var h = b.getAttribute('href') || '';
      if (h.charAt(0) === '#') {
        /* aynı sayfadaki bölüm: paneli kapat, kaydırmayı serbest bırak, odağı bölüme taşı */
        e.preventDefault(); jumped = true; close();
        if (h === '#ara' || h === '#rehber') { if (location.hash === h) history.replaceState(null, '', location.pathname + location.search); location.hash = h; return; }
        var s = d.getElementById(h.slice(1));
        if (s) { if (!s.hasAttribute('tabindex')) s.setAttribute('tabindex', '-1'); s.scrollIntoView({ block: 'start' }); try { s.focus({ preventScroll: true }); } catch (x) {} history.replaceState(null, '', h); }
      } else if (b.target !== '_blank') close();
    }
  });
  dlg.addEventListener('keydown', function (e) { if (e.key === 'Escape') { e.preventDefault(); close(); } });
  dlg.addEventListener('pointerdown', function (e) { if (e.target !== dlg) return; var r = dlg.getBoundingClientRect(); if (e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom) close(); });
  B();
  function B() { d.body.appendChild(dlg); }

  /* üst menüdeki "Daha fazla" yerine Menü düğmesi */
  var btn = d.createElement('button'); btn.type = 'button'; btn.className = 'kvm-open'; btn.setAttribute('aria-haspopup', 'dialog'); btn.setAttribute('aria-controls', 'kvm');
  btn.innerHTML = ic('menu') + '<span class="kvm-t">' + esc(t[0]) + '</span>';
  btn.addEventListener('click', function () { open('menu'); });
  if (more) { more.parentNode.insertBefore(btn, more); more.classList.add('kvm-eski'); more.removeAttribute('open'); }
  else { var hd = $('header'); if (hd) hd.appendChild(btn); }

  /* mobil alt menü: Keşfet, Ara, Harita, Rotalar, Listem */
  var bn = $('.bnav');
  if (bn && !$('[data-ksrch]', bn) && !$('a[href$="#ara"]', bn) && bn.children.length === 4) {
    var ar = d.createElement('a'); ar.href = U.ara; ar.setAttribute('data-ksrch', '');
    ar.innerHTML = '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="11" r="6.5"/><path d="m16 16 4 4"/></svg>' + esc(t[10]);
    bn.insertBefore(ar, bn.children[1]); bn.classList.add('b5');
  }
  window.kvMenu = { open: open, close: close };
})();
