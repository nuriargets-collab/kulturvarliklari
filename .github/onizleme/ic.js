/* Yan menü (menu.js + menu.css, 8 dil): bütün sayfalarda yüklenir */
(function () {
  var d = document; if (d.getElementById('kvm-css')) return;
  var s = d.querySelector('script[src*="app.js"]'), R; try { R = new URL('.', s ? s.src : location.href).href; } catch (x) { R = '/'; }
  var V = '20261216a', l = d.createElement('link'); l.id = 'kvm-css'; l.rel = 'stylesheet'; l.href = R + 'menu.css?v=' + V; d.head.appendChild(l);
  var go = function () { var j = d.createElement('script'); j.src = R + 'menu.js?v=' + V; j.defer = true; d.body.appendChild(j); };
  if (d.body) go(); else d.addEventListener('DOMContentLoaded', go);
})();
/* Kültür Varlıkları — iç sayfa tasarımı (16 Ara 2026)
   Sayfa HTML'ine dokunmadan yer sayfalarını sekmeli düzene, il ve rota sayfalarını yeni görünüme taşır.
   İçerik DOM'da kalır (gizli sekmeler yalnızca CSS ile gizlenir); JS yoksa sayfa eskisi gibi tek sütun okunur. */
(function () {
  'use strict';
  var d = document, B = d.body; if (!B) return; var YENI = B.classList.contains('yeni');
  var $ = function (s, c) { return (c || d).querySelector(s); }, $$ = function (s, c) { return Array.prototype.slice.call((c || d).querySelectorAll(s)); };
  var lang = (d.documentElement.lang || 'tr').slice(0, 2);
  var T = {
    tr: ['Genel bakış', 'Tarih', 'Eserler', 'Ziyaret', 'Eğitim', 'Ziyaret rehberi', 'Nasıl gidilir?', 'Engelsiz erişim', 'Yakındaki yerler', 'Sık sorulan sorular', 'Fotoğraflar', 'Listeme ekle', 'Sayfa bölümleri', 'Ara', 'Gün'],
    en: ['Overview', 'History', 'Artefacts', 'Visit', 'Learn', 'Visitor guide', 'Getting there', 'Accessibility', 'Nearby places', 'FAQ', 'Photos', 'Add to my list', 'Page sections', 'Search', 'Day'],
    de: ['Überblick', 'Geschichte', 'Funde', 'Besuch', 'Lernen', 'Besucherleitfaden', 'Anreise', 'Barrierefreiheit', 'In der Nähe', 'Häufige Fragen', 'Fotos', 'Auf meine Liste', 'Seitenbereiche', 'Suche', 'Tag'],
    es: ['Resumen', 'Historia', 'Piezas', 'Visita', 'Aprende', 'Guía de visita', 'Cómo llegar', 'Accesibilidad', 'Lugares cercanos', 'Preguntas frecuentes', 'Fotos', 'Añadir a mi lista', 'Secciones', 'Buscar', 'Día'],
    ar: ['نظرة عامة', 'التاريخ', 'القطع الأثرية', 'الزيارة', 'التعلّم', 'دليل الزيارة', 'كيفية الوصول', 'إمكانية الوصول', 'أماكن قريبة', 'الأسئلة الشائعة', 'صور', 'أضف إلى قائمتي', 'أقسام الصفحة', 'بحث', 'اليوم'],
    zh: ['概览', '历史', '文物', '参观', '学习', '参观指南', '交通', '无障碍', '附近地点', '常见问题', '照片', '加入我的清单', '页面栏目', '搜索', '第'],
    ja: ['概要', '歴史', '出土品', '見学', '学ぶ', '見学ガイド', 'アクセス', 'バリアフリー', '周辺スポット', 'よくある質問', '写真', 'リストに追加', 'ページの項目', '検索', '日目'],
    hi: ['अवलोकन', 'इतिहास', 'कलाकृतियाँ', 'भ्रमण', 'सीखें', 'भ्रमण गाइड', 'कैसे पहुँचें', 'सुगम्यता', 'आस-पास के स्थान', 'अक्सर पूछे जाने वाले प्रश्न', 'तस्वीरें', 'मेरी सूची में जोड़ें', 'पृष्ठ के भाग', 'खोजें', 'दिन']
  }[lang] || null;
  if (!T) T = ['Overview', 'History', 'Artefacts', 'Visit', 'Learn', 'Visitor guide', 'Getting there', 'Accessibility', 'Nearby places', 'FAQ', 'Photos', 'Add to my list', 'Page sections', 'Search', 'Day'];
  var RD = { tr: ['Hikâyeyi oku', 'Hikâyeyi kapat'], en: ['Read the story', 'Close the story'], de: ['Geschichte lesen', 'Geschichte schließen'], es: ['Leer la historia', 'Cerrar la historia'], ar: ['اقرأ القصة', 'إغلاق القصة'], zh: ['阅读故事', '收起故事'], ja: ['物語を読む', '物語を閉じる'], hi: ['कहानी पढ़ें', 'कहानी बंद करें'] };
  var MAPL = { tr: 'Haritada gör', en: 'View on map', de: 'Auf der Karte', es: 'Ver en el mapa', ar: 'عرض على الخريطة', zh: '在地图上查看', ja: '地図で見る', hi: 'मानचित्र पर देखें' };
  var TYP = { tr: 'Tür', en: 'Type', de: 'Art', es: 'Tipo', ar: 'النوع', zh: '类型', ja: '種類', hi: 'प्रकार' };
  var logo = $('header.top .logo'), HOME = logo ? logo.getAttribute('href') : './';
  if (!YENI) B.classList.add('ic');

  /* Üst menü: ana sayfadaki sıra — Keşfet, Harita, Tarih, Rotalar, Akademi, Listem; diğerleri "Daha fazla"ya */
  var AK = { tr: 'Akademi', en: 'Academy', de: 'Akademie', es: 'Academia', ar: 'الأكاديمية', zh: '学院', ja: 'アカデミー', hi: 'अकादमी' }[lang] || 'Academy';
  var mn = $('header.top .mainnav'), mi = $('header.top .more-in'), bn0 = $('.bnav');
  if (mn && mi && !mn.hasAttribute('data-ic')) {
    var find = function (re) { var a = $$('a', mn).concat($$('a', mi), bn0 ? $$('a', bn0) : []).filter(function (x) { return re.test(x.getAttribute('href') || ''); })[0]; return a; };
    var lab = function (a, def) { return a ? (a.textContent || '').trim() || def : def; };
    var ha = find(/harita\.html$/), ro = find(/rotalar\/$/), li = find(/listem\.html$/), ke = bn0 && bn0.children[0];
    var items = [[HOME, lab(ke, 'Keşfet')], [ha && ha.getAttribute('href'), lab(ha, 'Harita')], [HOME + '#tarih', T[1]], [ro && ro.getAttribute('href'), lab(ro, 'Rotalar')], [HOME + '#akademi', AK], [li && li.getAttribute('href'), lab(li, 'Listem')]].filter(function (x) { return x[0]; });
    var olds = $$('a', mn), first = mi.firstChild;
    olds.forEach(function (a) { if (!/harita\.html$|rotalar\/$|listem\.html$/.test(a.getAttribute('href')) && a.getAttribute('href') !== HOME && !$$('a', mi).some(function (x) { return x.getAttribute('href') === a.getAttribute('href'); })) mi.insertBefore(a, first); });
    mn.innerHTML = '';
    /* masaüstünde de tek tıkla arama: ana sayfadaki gibi menünün başında "Ara" */
    var sa = d.createElement('a'); sa.href = HOME + '#ara'; sa.className = 'ic-ara'; sa.setAttribute('data-ksrch', '');
    sa.innerHTML = '<svg viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="6.5"/><path d="m16 16 4 4"/></svg>' + T[13];
    mn.appendChild(sa);
    items.forEach(function (x) { var a = d.createElement('a'); a.href = x[0]; a.textContent = x[1]; if (location.pathname.slice(-x[0].length) === x[0] && x[0].length > 3) a.className = 'on'; mn.appendChild(a); });
    mn.setAttribute('data-ic', '');
  }

  /* Alt bilgi: bülten formu ana sayfadaki gibi alt bilginin üstünde tam genişlik açık bantta (sol sütun kısalır, boşluk kalmaz) */
  (function () {
    var f = $('footer .fside .nlform'); if (!f || $('section.nbulten')) return;
    var ft = f.closest('footer'), s = d.createElement('section'); s.className = 'nbulten kvb'; s.setAttribute('aria-label', (($('b', f) || {}).textContent || '').trim());
    var w = d.createElement('div'); w.className = 'nbulten-in'; w.appendChild(f); s.appendChild(w); ft.parentNode.insertBefore(s, ft);
  })();

  /* sayfada karşılığı olmayan #rehber bağlantıları ana sayfadaki rehbere gitsin (ör. harita menüsü "Rehbere Sor") */
  $$('a[href="#rehber"]').forEach(function (a) { if (!d.getElementById('rehber')) a.setAttribute('href', HOME + '#rehber'); });
  if (YENI) return;

  /* Mobil alt menü: Ara kısayolu (ana sayfadaki gibi 5 simge) */
  var bn = $('.bnav');
  if (bn && !$('[data-ksrch]', bn) && bn.children.length === 4) {
    var ara = d.createElement('a'); ara.href = HOME + '#ara'; ara.setAttribute('data-ksrch', '');
    ara.innerHTML = '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="11" r="6.5"/><path d="m16 16 4 4"/></svg>' + T[13];
    bn.insertBefore(ara, bn.children[1]); bn.classList.add('b5');
  }

  /* Ekmek kırıntısı hero'nun üstüne */
  function crumbUp(hero, crumb) {
    if (!hero || !crumb) return;
    var w = d.createElement('div'); w.className = 'ic-crumb'; w.appendChild(crumb); hero.parentNode.insertBefore(w, hero);
  }

  function tabs(holder, names, panels, after) {
    var nav = d.createElement('div'); nav.className = 'ic-tabs'; nav.setAttribute('role', 'tablist'); nav.setAttribute('aria-label', T[12]);
    var btns = [];
    names.forEach(function (n, i) {
      if (!panels[i]) return;
      var b = d.createElement('button'); b.type = 'button'; b.setAttribute('role', 'tab'); b.id = 'ict-' + i; b.textContent = n;
      b.setAttribute('aria-controls', panels[i].id); panels[i].setAttribute('role', 'tabpanel'); panels[i].setAttribute('aria-labelledby', b.id);
      b.addEventListener('click', function () { show(i, true); });
      b.addEventListener('keydown', function (e) {
        var k = e.key, j = btns.indexOf(b), rtl = d.documentElement.dir === 'rtl';
        if (k === 'ArrowRight' || k === 'ArrowLeft') { e.preventDefault(); var dir = (k === 'ArrowRight') !== rtl ? 1 : -1; var nb = btns[(j + dir + btns.length) % btns.length]; nb.focus(); nb.click(); }
      });
      btns.push(b); nav.appendChild(b);
    });
    after.parentNode.insertBefore(nav, after.nextSibling);
    function show(i, user) {
      panels.forEach(function (p, j) { if (!p) return; var on = j === i; p.classList.toggle('on', on); p.hidden = false; });
      btns.forEach(function (b) { var on = b.getAttribute('aria-controls') === (panels[i] && panels[i].id); b.setAttribute('aria-selected', on); b.tabIndex = on ? 0 : -1; b.classList.toggle('on', on); });
      try { window.dispatchEvent(new Event('resize')); } catch (x) {}
      if (user) { var y = nav.getBoundingClientRect().top + window.scrollY - 70; if (window.scrollY > y) window.scrollTo(0, y); }
    }
    function forHash(h) {
      if (!h || h.length < 2) return false;
      var el; try { el = d.getElementById(decodeURIComponent(h.slice(1))); } catch (x) { return false; }
      if (!el) return false;
      for (var i = 0; i < panels.length; i++) if (panels[i] && panels[i].contains(el)) { show(i); setTimeout(function () { el.scrollIntoView(); }, 0); return true; }
      return false;
    }
    show(0); forHash(location.hash);
    window.addEventListener('hashchange', function () { forHash(location.hash); });
    d.addEventListener('click', function (e) {
      var a = e.target.closest && e.target.closest('a[href^="#"]'); if (!a) return;
      var h = a.getAttribute('href'); if (h.length > 1 && forHash(h)) { e.preventDefault(); history.replaceState(null, '', h); }
    });
    holder.classList.add('ic-tabbed');
    return show;
  }

  var IK = {
    pin: '<path d="M12 21s-6.5-5.6-6.5-11a6.5 6.5 0 0 1 13 0c0 5.4-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.3"/>',
    bus: '<rect x="4" y="4" width="16" height="13" rx="3"/><path d="M4 11h16M8 20v-3M16 20v-3"/><circle cx="8" cy="14" r=".8"/><circle cx="16" cy="14" r=".8"/>',
    acc: '<circle cx="12" cy="4.5" r="1.8"/><path d="M12 8v6h5l2 5"/><path d="M9 10.5a6 6 0 1 0 6.5 8"/>',
    faq: '<circle cx="12" cy="12" r="9"/><path d="M9.6 9.5a2.5 2.5 0 1 1 3.4 2.3c-.6.3-1 .8-1 1.5v.7"/><circle cx="12" cy="17" r=".6"/>',
    img: '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 16 5-5 4 4 3-3 6 6"/><circle cx="15.5" cy="9" r="1.5"/>',
    bm: '<path d="M6 3h12v18l-6-4.5L6 21z"/>',
    ok: '<path d="M5 12h14M13 6l6 6-6 6"/>'
  };
  function svg(k, w) { return '<svg viewBox="0 0 24 24" width="' + (w || 22) + '" height="' + (w || 22) + '" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + IK[k] + '</svg>'; }

  /* ---------- YER SAYFASI ---------- */
  function yer() {
    var main = $('main.pmain'), hero = $('.hero-place'), side = $('aside.pside');
    if (!main || !hero) return;
    B.classList.add('ic-yer');
    if (!$('img', hero)) hero.classList.add('ic-noimg');
    var crumb = $('.crumb', main); crumbUp(hero, crumb);
    /* hero üst yazısı: il · ilçe */
    var konum = $('.facts .fact'), eb = $('.in .eyebrow', hero);
    if (konum && eb) {
      var t = konum.cloneNode(true); var bb = $('b', t); if (bb) bb.remove();
      var parts = t.textContent.trim().split(/\s*,\s*/).filter(Boolean).reverse();
      if (parts.length) { eb.setAttribute('data-tur', eb.textContent); eb.textContent = parts.join(' · '); }
    }
    /* hero: kaydet işareti ve fotoğraflar */
    var fav = $('.actions [data-k="kv_fav"]', main);
    if (fav) {
      var bm = d.createElement('button'); bm.type = 'button'; bm.className = 'ic-bm'; bm.setAttribute('aria-label', T[11]); bm.innerHTML = svg('bm', 26);
      var sync = function () { bm.classList.toggle('on', fav.classList.contains('on')); bm.setAttribute('aria-pressed', fav.classList.contains('on')); };
      bm.addEventListener('click', function () { fav.click(); sync(); }); fav.addEventListener('click', function () { setTimeout(sync, 0); });
      hero.appendChild(bm); setTimeout(sync, 0);
    }
    var gal = d.getElementById('gallery');
    if (gal) {
      var fb = d.createElement('button'); fb.type = 'button'; fb.className = 'ic-photos'; fb.innerHTML = svg('img', 18) + '<span>' + T[10] + '</span>';
      fb.addEventListener('click', function () { var sec = gal.closest('section'); showTab && showTab(0); sec.scrollIntoView({ behavior: 'smooth' }); var m = d.getElementById('moreph'); if (m && !gal.children.length) m.click(); });
      hero.appendChild(fb);
    }
    /* araç çubuğu: Dinle + dalga + simgeli eylemler */
    var acts = $('.actions', main), lb = $('.langbar', main), listen = d.getElementById('listen');
    var bar = d.createElement('div'); bar.className = 'ic-bar';
    var play = d.createElement('div'); play.className = 'ic-play';
    if (listen) { play.appendChild(listen); var wv = d.createElement('span'); wv.className = 'ic-wave'; wv.setAttribute('aria-hidden', 'true'); for (var i = 0; i < 26; i++) wv.appendChild(d.createElement('i')); play.appendChild(wv); }
    bar.appendChild(play);
    var keep = d.createElement('div'); keep.className = 'ic-acts';
    var rest = [];
    if (acts) $$(':scope > *', acts).forEach(function (a) {
      if (a.matches('a.primary')) { a.classList.add('ic-a', 'ic-yol'); keep.appendChild(a); }
      else if (a.matches('[data-k="kv_fav"]')) { a.classList.add('ic-a', 'ic-fav'); keep.appendChild(a); }
      else if (a.matches('[data-k="kv_vis"]')) { a.classList.add('ic-a', 'ic-vis'); keep.appendChild(a); }
      else if (a.matches('[data-offline]')) { a.classList.add('ic-a', 'ic-off'); if (a.firstChild && a.firstChild.nodeType === 3) a.firstChild.nodeValue = a.firstChild.nodeValue.replace(/^\s*⤓\s*/, ''); keep.appendChild(a); }
      else rest.push(a);
    });
    bar.appendChild(keep);
    var top = acts || lb || $('#story', main);
    if (top) top.parentNode.insertBefore(bar, top);
    if (lb) bar.parentNode.insertBefore(lb, bar.nextSibling);
    /* kapalı/durum uyarısı sekmelerin üstünde */
    var anchor = lb || bar;
    $$('.kapali, [data-durum]', main).forEach(function (k) { if (!k.closest('.ic-bar')) anchor.parentNode.insertBefore(k, anchor.nextSibling), anchor = k; });

    /* sekme panelleri */
    var P = [0, 1, 2, 3, 4].map(function (i) { var p = d.createElement('div'); p.className = 'ic-panel'; p.id = 'icp-' + ['genel', 'tarih', 'eserler', 'ziyaret', 'egitim'][i]; return p; });
    var G = P[0], TA = P[1], E = P[2], Z = P[3], EG = P[4];
    /* genel bakış başlığı: olgular + tanıtım */
    var facts = $('.facts', main);
    if (facts) G.appendChild(facts);
    if (rest.length) { var ra = d.createElement('div'); ra.className = 'actions ic-rest'; rest.forEach(function (a) { ra.appendChild(a); }); Z.appendChild(ra); }
    var guideH3 = { 'Nasıl gidilir': 3, 'İpuçları': 3, 'Getting there': 3, 'Tips': 3, 'Kaçırmayın': 2, 'Eserler ve buluntular': 2, "Don't miss": 2, 'Finds and artworks': 2, 'Önemli kişiler': 1, 'Notable people': 1 };
    var nodes = $$(':scope > *', main).filter(function (n) { return n !== bar && n !== lb && !n.classList.contains('crumb') && !n.matches('.kapali,[data-durum],audio,style,script'); });
    nodes.forEach(function (n) {
      var to = G;
      if (n.id === 'zaman') {
        /* hikâye kısmı genel bakışa, zaman çizelgesi tarihe */
        /* hikâye başlığı: ardından Dinle/hikâye gelen h3 (coğrafya haritası gibi başka h3'ler tarihte kalır) */
        var h3s = $$(':scope > h3', n), h3 = h3s.filter(function (h) { var x = h.nextElementSibling; return x && x.matches('.zplay, .zstory, p.story'); }).pop() || (h3s.length === 1 ? h3s[0] : null);
        if (h3) {
          var feat = d.createElement('section'); feat.className = 'box zbox ic-feat';
          var cur = h3; var mv = [];
          while (cur) { mv.push(cur); cur = cur.nextElementSibling; }
          mv.forEach(function (m) { if (!m.matches('p.note')) feat.appendChild(m); });
          var zs = $('.zstory', feat);
          if (zs) {
            feat.classList.add('ic-kapali');
            var rb = d.createElement('button'); rb.type = 'button'; rb.className = 'ic-read'; rb.setAttribute('aria-expanded', 'false');
            rb.innerHTML = '<span>' + (RD[lang] || RD.en)[0] + '</span> ' + svg('ok', 18);
            rb.addEventListener('click', function () { var k = feat.classList.toggle('ic-kapali'); rb.setAttribute('aria-expanded', !k); rb.firstChild.textContent = (RD[lang] || RD.en)[k ? 0 : 1]; });
            zs.parentNode.insertBefore(rb, zs);
          }
          G.appendChild(feat);
        }
        to = TA;
      } else if (n.id === 'kazi' || n.classList.contains('planbox')) to = TA;
      else if (n.classList.contains('guidebox')) {
        var h2 = $('h2', n), grp = {};
        $$('h3', n).forEach(function (h) {
          var k = guideH3[h.textContent.trim().replace(/&#x27;|’/g, "'")]; if (k == null) k = 3;
          var box = grp[k]; if (!box) { box = grp[k] = d.createElement('section'); box.className = 'box ic-gbox'; if (k === 3) { box.id = 'rehber'; n.removeAttribute('id'); box.appendChild(h2.cloneNode(true)); } [G, TA, E, Z, EG][k].appendChild(box); }
          var cur = h, mv = [h]; cur = h.nextElementSibling; while (cur && cur.tagName !== 'H3') { mv.push(cur); cur = cur.nextElementSibling; }
          mv.forEach(function (m) { box.appendChild(m); });
        });
        n.remove(); return;
      }
      else if ($('a[href*="eserler/"]', n) && $('.glinks', n)) to = E;
      else if (n.classList.contains('whenbox') || n.id === 'erisim' || $('a[rel~="sponsored"]', n)) to = Z;
      else if (n.id === 'odev' || n.classList.contains('quiz') || $('[data-sun], a[href*="ogretmen"]', n)) to = EG;
      to.appendChild(n);
    });
    var wide = $('.pwide'); if (wide) G.appendChild(wide);
    /* ziyaret bilgisi ve ne zaman gidilir ziyaret sekmesine de görünür olsun diye kenar sütunda kalır */
    var when = side && $('.whenbox', side); if (when) Z.insertBefore(when, Z.firstChild);
    P.forEach(function (p) { main.appendChild(p); });
    var names = T.slice(0, 5), used = P.map(function (p) { return p.children.length ? p : null; });
    var lastTop = $$('.kapali,[data-durum]', main).pop() || lb || bar;
    var showTab = tabs(main, names, used, lastTop);
    /* kenar sütun: ziyaret rehberi bağlantıları */
    if (side) {
      var gp = d.createElement('section'); gp.className = 'box ic-guide';
      var L = [['#icp-ziyaret', 'bus', T[6]], ['#erisim', 'acc', T[7]], ['#yakinlar', 'pin', T[8]], ['#sss', 'faq', T[9]]];
      var rel = $('.rel'); if (rel && !rel.id) rel.id = 'yakinlar';
      gp.innerHTML = '<h2>' + T[5] + '</h2><ul>' + L.filter(function (x) { return d.querySelector(x[0]); }).map(function (x) { return '<li><a href="' + x[0] + '">' + svg(x[1]) + '<span>' + x[2] + '</span><i>›</i></a></li>'; }).join('') + '</ul>';
      side.insertBefore(gp, side.firstChild);
      gp.addEventListener('click', function (e) { var a = e.target.closest('a'); if (!a) return; var h = a.getAttribute('href'); if (h === '#icp-ziyaret') { e.preventDefault(); showTab(3, true); } });
    }
  }

  /* ---------- ROTA SAYFASI: gün sekmeleri ---------- */
  function rota() {
    var main = $('main#icerik'), days = $$('section.day', main); if (!main || !days.length) return;
    B.classList.add('ic-rota');
    var hero = $('.hero'); crumbUp(hero, $('.crumb', main));
    var map = $('.minimap[data-route]', main), acts = $('.actions', main);
    var wrap = d.createElement('div'); wrap.className = 'ic-rwrap';
    var list = d.createElement('div'); list.className = 'ic-rlist';
    days.forEach(function (s) { list.appendChild(s); });
    wrap.appendChild(list); if (map) wrap.appendChild(map);
    var head = d.createElement('div'); head.className = 'ic-rhead';
    var after = acts || $('.story', main);
    if (after) after.parentNode.insertBefore(head, after.nextSibling); else main.insertBefore(head, main.firstChild);
    if (acts) head.appendChild(acts);
    head.parentNode.insertBefore(wrap, head.nextSibling);
    if (days.length < 2) return;
    var nav = d.createElement('div'); nav.className = 'ic-tabs ic-days'; nav.setAttribute('role', 'tablist');
    days.forEach(function (s, i) {
      var h = $('h2', s), b = d.createElement('button'); b.type = 'button'; b.setAttribute('role', 'tab'); b.textContent = h ? h.textContent : (i + 1);
      b.addEventListener('click', function () { sel(i); }); nav.appendChild(b);
    });
    head.insertBefore(nav, head.firstChild);
    function sel(i) {
      days.forEach(function (s, j) { s.classList.toggle('on', j === i); });
      $$('button', nav).forEach(function (b, j) { b.classList.toggle('on', j === i); b.setAttribute('aria-selected', j === i); });
      B.setAttribute('data-gun', i);
      try { window.dispatchEvent(new CustomEvent('kv-gun', { detail: i })); window.dispatchEvent(new Event('resize')); } catch (x) {}
    }
    sel(0);
  }

  /* ---------- İL REHBERİ (gezilecek) ---------- */
  function il() {
    var main = $('main#icerik'), hero = $('.hero'); if (!main || !hero) return;
    B.classList.add('ic-il'); crumbUp(hero, $('.crumb', main));
    var map = $('.minimap', main), all = null;
    $$('section.box', main).forEach(function (s) { if (!all && $$('.cards .pcard', s).length > 3) all = s; });
    if (map) { var hm = d.createElement('a'); hm.className = 'ic-photos ic-onmap'; hm.href = '#' + (map.closest('section').id || (map.closest('section').id = 'haritada')); hm.innerHTML = svg('pin', 18) + '<span>' + (MAPL[lang] || MAPL.en) + '</span>'; hero.appendChild(hm); }
    /* rota bandı: "Bu ili içeren rotalar" listesindeki ilk rota */
    var ra = $$('a[href*="rotalar/"]', main).filter(function (a) { return a.closest('.glinks'); })[0];
    if (ra && !$('.ic-rband', main)) {
      var RB = { tr: ['Rota', 'Rotayı incele'], en: ['Route', 'View the route'], de: ['Route', 'Route ansehen'], es: ['Ruta', 'Ver la ruta'], ar: ['مسار', 'اطّلع على المسار'], zh: ['路线', '查看路线'], ja: ['ルート', 'ルートを見る'], hi: ['मार्ग', 'मार्ग देखें'] }[lang] || ['Route', 'View the route'];
      var rb = d.createElement('a'); rb.className = 'ic-rband'; rb.href = ra.getAttribute('href');
      var hi = $('img', hero), sp = $('span', ra), bt = $('b', ra);
      rb.innerHTML = '<svg class="ic-rmap" viewBox="0 0 160 120" aria-hidden="true"><path d="M14 96c18-6 22-30 44-34s30 18 50 8 22-40 40-46" fill="none" stroke="#dcb76d" stroke-width="2.5" stroke-dasharray="2 7" stroke-linecap="round"/><circle cx="14" cy="96" r="5" fill="#dcb76d"/><circle cx="58" cy="62" r="5" fill="#dcb76d"/><circle cx="108" cy="70" r="5" fill="#dcb76d"/><circle cx="148" cy="24" r="5" fill="#dcb76d"/></svg>' +
        '<span class="ic-rt"><small>' + (sp ? sp.textContent + ' · ' : '') + RB[0] + '</small><b></b><i>' + RB[1] + ' ' + svg('ok', 18) + '</i></span>' + (hi ? '<span class="ic-rimg" style="background-image:url(&quot;' + (hi.currentSrc || hi.src) + '&quot;)"></span>' : '');
      $('b', rb).textContent = bt ? bt.textContent : ra.textContent;
      var hl = $$('section.box', main).filter(function (s) { return $('.stops', s); })[0];
      if (hl) hl.parentNode.insertBefore(rb, hl.nextSibling); else main.insertBefore(rb, main.firstChild);
    }
    if (!all) return;
    all.id = all.id || 'tum';
    var groups = $$('h3', all), cards = $$('.pcard', all);
    var fb = d.createElement('div'); fb.className = 'ic-filter';
    var opts = groups.map(function (h, i) { var c = h.cloneNode(true); var sm = $('small', c); if (sm) sm.remove(); return '<option value="' + i + '">' + c.textContent.trim() + '</option>'; }).join('');
    fb.innerHTML = '<label class="ic-q">' + svg('faq', 0).replace('width="0" height="0"', 'width="20" height="20"').replace(IK.faq, '<circle cx="11" cy="11" r="6.5"/><path d="m16 16 4 4"/>') + '<input type="search" placeholder="' + hero.querySelector('h1').textContent.replace(/'.*$|’.*$/, '') + ' · ' + T[13] + '" aria-label="' + T[13] + '"></label>' +
      (groups.length > 1 ? '<select aria-label="' + (TYP[lang] || TYP.en) + '"><option value="">' + (TYP[lang] || TYP.en) + '</option>' + opts + '</select>' : '') + '<output></output>';
    var first = $('.box', main); main.insertBefore(fb, first);
    var q = $('input', fb), sel = $('select', fb), out = $('output', fb), dsel = null, DON = null;
    /* dönem filtresi: donem.json (yer sayfalarındaki Dönem bilgisinden üretilir) */
    var DK = ['pre', 'hitit', 'demir', 'klasik', 'roma', 'biz', 'selc', 'osm', 'cum'];
    var DL = {
      tr: ['Dönem', 'Tarih öncesi', 'Hitit', 'Demir Çağı (Urartu, Frig, Lidya…)', 'Antik Yunan ve Helenistik', 'Roma', 'Bizans ve Orta Çağ', 'Selçuklu ve beylikler', 'Osmanlı', 'Cumhuriyet ve günümüz'],
      en: ['Period', 'Prehistory', 'Hittite', 'Iron Age (Urartu, Phrygia, Lydia…)', 'Greek and Hellenistic', 'Roman', 'Byzantine and medieval', 'Seljuk and beyliks', 'Ottoman', 'Republic and today'],
      de: ['Epoche', 'Vorgeschichte', 'Hethiter', 'Eisenzeit (Urartu, Phrygien, Lydien…)', 'Griechisch und hellenistisch', 'Römisch', 'Byzantinisch und mittelalterlich', 'Seldschuken und Beyliks', 'Osmanisch', 'Republik und Gegenwart'],
      es: ['Período', 'Prehistoria', 'Hitita', 'Edad del Hierro (Urartu, Frigia, Lidia…)', 'Griego y helenístico', 'Romano', 'Bizantino y medieval', 'Selyúcida y beylicatos', 'Otomano', 'República y actualidad'],
      ar: ['الحقبة', 'ما قبل التاريخ', 'الحثيون', 'العصر الحديدي (أورارتو، فريجيا، ليديا…)', 'اليوناني والهلنستي', 'الروماني', 'البيزنطي والعصور الوسطى', 'السلاجقة والإمارات', 'العثماني', 'الجمهورية واليوم'],
      zh: ['时期', '史前', '赫梯', '铁器时代（乌拉尔图、弗里吉亚、吕底亚…）', '希腊与希腊化', '罗马', '拜占庭与中世纪', '塞尔柱与诸侯国', '奥斯曼', '共和国与当代'],
      ja: ['時代', '先史時代', 'ヒッタイト', '鉄器時代（ウラルトゥ、フリュギア、リュディア…）', 'ギリシア・ヘレニズム', 'ローマ', 'ビザンツ・中世', 'セルジューク・君侯国', 'オスマン', '共和国・現代'],
      hi: ['काल', 'प्रागैतिहासिक', 'हित्ती', 'लौह युग (उरार्तु, फ़्रिगिया, लीडिया…)', 'यूनानी और हेलेनिस्टिक', 'रोमन', 'बीजान्टिन और मध्यकाल', 'सेल्जूक और बेयलिक', 'उस्मानी', 'गणराज्य और आज']
    }[lang];
    var slugOf = function (c) { var m = (c.getAttribute('href') || '').match(/yer\/([^\/]+)\.html/); return m ? m[1] : ''; };
    var css = $('link[href*="site.css"]'), ROOT = css ? css.getAttribute('href').replace(/site\.css.*$/, '') : '../';
    if (DL && window.fetch) fetch(ROOT + 'donem.json').then(function (r) { return r.ok ? r.json() : null; }).then(function (j) {
      if (!j) return; DON = j;
      var have = {}; cards.forEach(function (c) { (j[slugOf(c)] || []).forEach(function (k) { have[k] = (have[k] || 0) + 1; }); });
      var ks = DK.filter(function (k) { return have[k]; }); if (ks.length < 2) return;
      dsel = d.createElement('select'); dsel.setAttribute('aria-label', DL[0]);
      dsel.innerHTML = '<option value="">' + DL[0] + '</option>' + ks.map(function (k) { return '<option value="' + k + '">' + DL[DK.indexOf(k) + 1] + ' (' + have[k] + ')</option>'; }).join('');
      fb.insertBefore(dsel, out);
      dsel.addEventListener('change', function () { run(); all.scrollIntoView({ behavior: 'smooth' }); });
      try { var st = JSON.parse(sessionStorage.getItem('ic-f:' + location.pathname) || 'null'); if (st && st[2]) { dsel.value = st[2]; run(); } } catch (x) {}
    }).catch(function () {});
    /* ilçe filtresi: ilce.json (yer sayfalarındaki Konum bilgisinden; '' = merkez) */
    var isel = null, ILC = null, MRK = { tr: 'Merkez', en: 'Centre', de: 'Zentrum', es: 'Centro', ar: 'المركز', zh: '市中心', ja: '中心部', hi: 'केंद्र' }[lang] || 'Centre';
    var ILL = { tr: 'İlçe', en: 'District', de: 'Bezirk', es: 'Distrito', ar: 'القضاء', zh: '区县', ja: '地区', hi: 'ज़िला' }[lang] || 'District';
    if (window.fetch) fetch(ROOT + 'ilce.json').then(function (r) { return r.ok ? r.json() : null; }).then(function (j) {
      if (!j) return; ILC = j;
      var have = {}; cards.forEach(function (c) { var s = slugOf(c); if (s in j) have[j[s]] = (have[j[s]] || 0) + 1; });
      var ks = Object.keys(have); if (ks.length < 2) return;
      ks.sort(function (a, b) { return a === '' ? -1 : b === '' ? 1 : a.localeCompare(b, 'tr'); });
      isel = d.createElement('select'); isel.setAttribute('aria-label', ILL);
      isel.innerHTML = '<option value="*">' + ILL + '</option>' + ks.map(function (k) { return '<option value="' + k.replace(/"/g, '&quot;') + '">' + (k || MRK) + ' (' + have[k] + ')</option>'; }).join('');
      fb.insertBefore(isel, sel ? sel : out);
      isel.addEventListener('change', function () { run(); all.scrollIntoView({ behavior: 'smooth' }); });
      try { var st = JSON.parse(sessionStorage.getItem('ic-f:' + location.pathname) || 'null'); if (st && st[3] != null && st[3] !== '*') { isel.value = st[3]; run(); } } catch (x) {}
    }).catch(function () {});
    var norm = function (s) { return (s || '').toLocaleLowerCase(lang === 'tr' ? 'tr' : undefined).normalize('NFD').replace(/[\u0300-\u036f]/g, ''); };
    function run() {
      var v = norm(q.value.trim()), g = sel ? sel.value : '', dv = dsel ? dsel.value : '', n = 0;
      var iv = isel ? isel.value : '*';
      var dok = function (c) { return (!dv || (DON && (DON[slugOf(c)] || []).indexOf(dv) >= 0)) && (iv === '*' || (ILC && ILC[slugOf(c)] === iv)); };
      groups.forEach(function (h, i) {
        var grid = h.nextElementSibling, vis = 0;
        $$('.pcard', grid).forEach(function (c) { var ok = (!v || norm(c.textContent).indexOf(v) >= 0) && (g === '' || +g === i) && dok(c); c.hidden = !ok; if (ok) vis++; });
        h.hidden = grid.hidden = !vis; n += vis;
      });
      if (!groups.length) cards.forEach(function (c) { var ok = (!v || norm(c.textContent).indexOf(v) >= 0) && dok(c); c.hidden = !ok; if (ok) n++; });
      out.textContent = (v || g !== '' || dv || iv !== '*') ? n + ' / ' + cards.length : '';
      try { sessionStorage.setItem('ic-f:' + location.pathname, JSON.stringify([q.value, g, dv, iv])); } catch (x) {}
    }
    q.addEventListener('input', run); if (sel) sel.addEventListener('change', function () { run(); all.scrollIntoView({ behavior: 'smooth' }); });
    q.addEventListener('keydown', function (e) { if (e.key === 'Enter') { e.preventDefault(); all.scrollIntoView({ behavior: 'smooth' }); } });
    try { var st = JSON.parse(sessionStorage.getItem('ic-f:' + location.pathname) || 'null'); if (st) { q.value = st[0]; if (sel) sel.value = st[1]; if (st[0] || st[1]) run(); } } catch (x) {}
  }

  /* ---------- yer sayfası: yan sütun ana metinden çok uzunsa (kısa açıklamalı yerler) alttaki kutular ana sütunun altına iki sütun hâlinde iner; sol taraf boş kalmaz ---------- */
  function denge() {
    var a = $('aside.pside'), m = a && a.parentNode && $(':scope > main', a.parentNode); if (!a || !m) return;
    var alt = $('.ic-alt', m);
    if (!alt) { alt = d.createElement('div'); alt.className = 'ic-alt'; m.appendChild(alt); }
    /* önce hepsini yerine geri koy (sekme değişince yükseklikler değişir) */
    $$(':scope > .box', alt).forEach(function (b) { a.appendChild(b); });
    var sira = ['tourbox', 'nlbox', 'dzbox', 'ftbox', 'rpbox'];
    if (window.innerWidth >= 1000) {
      for (var i = 0; i < sira.length && a.offsetHeight > m.offsetHeight + 120; i++) {
        var b = $(':scope > .box.' + sira[i], a); if (b) alt.insertBefore(b, alt.firstChild);
      }
    }
    alt.hidden = !alt.children.length;
  }
  if (B.classList.contains('p-place')) {
    var dz; var dzr = function () { clearTimeout(dz); dz = setTimeout(denge, 120); };
    if (d.readyState === 'complete') dzr(); else window.addEventListener('load', dzr);
    window.addEventListener('resize', dzr);
  }

  /* ---------- diğer iç sayfalar: kırıntı hero'nun üstüne ---------- */
  if (B.classList.contains('p-place')) yer();
  else if (B.classList.contains('p-routes')) rota();
  else if (B.classList.contains('p-explore')) il();
  else { var h = $('.hero'), c = $('main .crumb'); if (h && c && c.parentNode && c.parentNode.firstElementChild === c) crumbUp(h, c); }
})();
