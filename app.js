/* IC-BASLA (ic_birlestir.py yazar; elle değiştirmeyin) */
/* Yan menü (menu.js + menu.css, 8 dil): bütün sayfalarda yüklenir */
(function () {
  var d = document; if (d.getElementById('kvm-css')) return;
  var s = d.querySelector('script[src*="app.js"]'), R; try { R = new URL('.', s ? s.src : location.href).href; } catch (x) { R = '/'; }
  var V = '20261216b', l = d.createElement('link'); l.id = 'kvm-css'; l.rel = 'stylesheet'; l.href = R + 'menu.css?v=' + V; d.head.appendChild(l);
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
/* IC-BITIR */
/* kulturvarliklari.com.tr — ortak istemci kodu (listem, sesli anlatım, harita, çevrimdışı) */
(function () {
  'use strict';
  var H = document.documentElement;
  var ROOT = H.getAttribute('data-root') || './';       // site köküne göreli yol
  var LANG = H.getAttribute('data-lang') || H.getAttribute('lang') || 'tr';
  var LBASE = ROOT + (LANG === 'tr' ? '' : LANG + '/'); // dil köküne göreli yol
  var I = window.KV_I18N || {};
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var esc = function (s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); };

  /* ---------- yerel depolama (hata olursa sessizce bellekte tut) ---------- */
  var MEM = {};
  var LS = {
    get: function (k, d) { try { var v = localStorage.getItem(k); return v ? JSON.parse(v) : d; } catch (e) { return MEM[k] || d; } },
    set: function (k, v) { MEM[k] = v; try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  };
  var KV = window.KV = {
    LS: LS,
    list: function (k) { return LS.get(k, []); },
    has: function (k, sid) { return LS.get(k, []).indexOf(sid) >= 0; },
    toggle: function (k, sid) { var a = LS.get(k, []), i = a.indexOf(sid); if (i < 0) a.push(sid); else a.splice(i, 1); LS.set(k, a); return i < 0; }
  };

  /* ---------- veri ---------- */
  var DATA = null, dataP = null;
  function data() {
    if (DATA) return Promise.resolve(DATA);
    if (!dataP) dataP = fetch(ROOT + 'data.json').then(function (r) { return r.json(); }).then(function (d) { var ty = I.types || {}, rg = I.regions || {}; d.forEach(function (p) { p.typeL = ty[p.type] || p.type; p.regionL = rg[p.region] || p.region; }); DATA = d; return d; });
    return dataP;
  }
  KV.data = data;
  function nm(p) { return (p.n && (p.n[LANG] || p.n.tr)) || p.name; }
  function cn(p) { return (p.c && p.c[LANG]) || p.city; }
  function km(a, b) {
    var t = function (x) { return x * Math.PI / 180; }, dl = t(b[0] - a[0]), dn = t(b[1] - a[1]);
    var h = Math.sin(dl / 2) * Math.sin(dl / 2) + Math.cos(t(a[0])) * Math.cos(t(b[0])) * Math.sin(dn / 2) * Math.sin(dn / 2);
    return 2 * 6371 * Math.asin(Math.sqrt(h));
  }
  KV.km = km;
  function placeUrl(p) { return LBASE + 'yer/' + p.slug + '.html'; }
  function card(p, extra) {
    return '<a class="pcard" href="' + placeUrl(p) + '">' +
      (p.img ? '<img loading="lazy" src="' + ROOT + p.img + '" alt="" width="320" height="200">' : '<span class="noimg"></span>') +
      '<span class="pc-b"><b>' + esc(nm(p)) + '</b><span>' + esc(cn(p)) + ' · ' + esc(p.typeL || p.type) + (extra ? ' · ' + extra : '') + '</span></span></a>';
  }
  KV.card = card;

  /* ---------- Listem / Gezdim düğmeleri ---------- */
  function syncBtn(b) {
    var k = b.getAttribute('data-k'), sid = b.getAttribute('data-sid'), on = KV.has(k, sid);
    b.classList.toggle('on', on);
    b.textContent = on ? b.getAttribute('data-on') : b.getAttribute('data-off');
  }
  /* rozetler: [id, ikon, hedef, tür, ad, açıklama] -> ilerleme */
  var PP = I.pp || null;
  function badges(D, vis) {
    var by = {}; D.forEach(function (p) { by[p.sid] = p; });
    var v = vis.map(function (s) { return by[s]; }).filter(Boolean), c = {}, r = {};
    v.forEach(function (p) { c[p.city] = 1; r[p.region] = 1; });
    var cnt = { n: v.length, muze: v.filter(function (p) { return p.type === 'Müze'; }).length, antik: v.filter(function (p) { return p.sub === 'o_kent'; }).length,
      unesco: v.filter(function (p) { return p.u; }).length, quiz: KV.list('kv_quiz').length, il: Object.keys(c).length, bolge: Object.keys(r).filter(function (x) { return x !== 'KKTC'; }).length };
    return ((PP && PP.badges) || []).map(function (B) { var have = Math.min(cnt[B[3]] || 0, B[2]); return { id: B[0], ic: B[1], goal: B[2], have: have, on: have >= B[2], name: B[4], desc: B[5] }; });
  }
  KV.badges = badges;
  var toastT;
  function toast(html) {
    var t = $('.kvtoast'); if (!t) { t = document.createElement('div'); t.className = 'kvtoast'; t.setAttribute('role', 'status'); document.body.appendChild(t); }
    t.innerHTML = html; t.classList.add('show'); clearTimeout(toastT); toastT = setTimeout(function () { t.classList.remove('show'); }, 4200);
  }
  KV.toast = toast;
  $$('[data-k]').forEach(function (b) {
    syncBtn(b);
    b.addEventListener('click', function () {
      var k = b.getAttribute('data-k'), sid = b.getAttribute('data-sid');
      var before = k === 'kv_vis' ? KV.list(k).slice() : null;
      var added = KV.toggle(k, sid); syncBtn(b);
      if (k !== 'kv_vis') return;
      var tm = LS.get('kv_vis_t', {}); if (added) tm[sid] = Date.now(); else delete tm[sid]; LS.set('kv_vis_t', tm);
      if (!added || !PP) return;
      data().then(function (D) {
        var was = {}; badges(D, before).forEach(function (x) { was[x.id] = x.on; });
        var nb = badges(D, KV.list('kv_vis')).filter(function (x) { return x.on && !was[x.id]; });
        var msg = esc(PP.toast_add.replace('{n}', KV.list('kv_vis').length));
        if (nb.length) msg = esc(PP.toast_badge.replace('{b}', nb.map(function (x) { return x.ic + ' ' + x.name; }).join(', '))) + '<br><small>' + msg + '</small>';
        toast('<span>' + msg + '</span><a href="' + LBASE + 'listem.html">' + esc(PP.see) + '</a>');
      });
    });
  });

  /* ---------- Service worker + çevrimdışı kaydet ---------- */
  if ('serviceWorker' in navigator && location.protocol === 'https:' && H.hasAttribute('data-sw')) {
    try { navigator.serviceWorker.register(ROOT + 'sw.js', { scope: ROOT }); } catch (e) {}
  }
  function saveOffline(urls, btn) {
    if (!('caches' in window)) { btn.textContent = '—'; return; }
    btn.disabled = true;
    caches.open('kv-pages').then(function (c) {
      return Promise.all(urls.map(function (u) { return fetch(u).then(function (r) { if (r.ok) return c.put(u, r); }).catch(function () {}); }));
    }).then(function () {
      btn.textContent = btn.getAttribute('data-done'); btn.classList.add('on'); btn.disabled = false;
      var k = location.pathname, a = LS.get('kv_off', []); if (a.indexOf(k) < 0) { a.push(k); LS.set('kv_off', a); }
    }).catch(function () { btn.disabled = false; });
  }
  $$('[data-offline]').forEach(function (b) {
    if (LS.get('kv_off', []).indexOf(location.pathname) >= 0) { b.textContent = b.getAttribute('data-done'); b.classList.add('on'); }
    b.addEventListener('click', function () {
      var urls = [location.href.split('#')[0]].concat((b.getAttribute('data-offline') || '').split('|').filter(Boolean).map(function (u) { return new URL(u, location.href).href; }));
      // sesli anlatım dosyası (varsa) da indirilsin
      $$('[data-mp3]').forEach(function (x) { try { var m = JSON.parse(x.getAttribute('data-mp3') || '{}'); Object.keys(m).forEach(function (l) { urls.push(new URL(ROOT + m[l], location.href).href); }); } catch (e) {} });
      saveOffline(urls, b);
    });
  });

  /* ---------- Sesli anlatım (yer sayfaları) ---------- */
  var story = $('#story');
  if (story && window.KV_TEXT) {
    var T = window.KV_TEXT, SID = H.getAttribute('data-sid');
    var VO = { tr: 'tr-TR', en: 'en-US', de: 'de-DE', zh: 'zh-CN', hi: 'hi-IN', es: 'es-ES', ar: 'ar-SA', ru: 'ru-RU', fr: 'fr-FR', it: 'it-IT', ja: 'ja-JP' };
    var cur = LANG, on = false, tok = 0, s = window.speechSynthesis;
    var btn = $('#listen'), note = $('#note'), aiNote = $('#ainote');
    var isIOS = /iP(hone|ad|od)/.test(navigator.userAgent) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
    if (s) { try { s.getVoices(); } catch (e) {} }
    var player = $('#player'), MP3 = {}, curUrl = null;
    try { MP3 = JSON.parse(btn.getAttribute('data-mp3') || '{}'); } catch (e) {}
    var ttsOff = function () { try { return +localStorage.getItem('kv_tts_off') > Date.now(); } catch (e) { return false; } };
    var stop = function () {
      tok++; try { if (s && (s.speaking || s.pending)) s.cancel(); } catch (e) {}
      if (player && !player.paused) { try { player.pause(); } catch (e) {} }
      on = false; btn.classList.remove('playing'); btn.textContent = I.listen; relockIOS();
    };
    var show = function (lang, txt, ai) {
      cur = lang; story.textContent = txt; story.lang = lang === 'zh' ? 'zh-Hans' : lang; story.dir = lang === 'ar' ? 'rtl' : 'ltr';
      if (aiNote) aiNote.hidden = !ai; note.textContent = '';
      $$('.tab').forEach(function (x) { x.classList.toggle('on', x.getAttribute('data-lang') === lang); });
      var sel = $('#moreLang'); if (sel && !ai) sel.value = '';
    };
    $$('.tab').forEach(function (t) { if (t.tagName === 'A') return; t.addEventListener('click', function () { stop(); var l = t.getAttribute('data-lang'); show(l, T[l], false); }); });
    var sel = $('#moreLang');
    if (sel) sel.addEventListener('change', function () {
      var l = sel.value; if (!l) return; stop();
      var key = 'kv_tr_' + SID + '_' + l, c = null;
      try { c = sessionStorage.getItem(key); } catch (e) {}
      if (c) { show(l, c, true); sel.value = l; return; }
      note.textContent = I.translating;
      fetch(ROOT + 'api/ceviri.php?sid=' + encodeURIComponent(SID) + '&lang=' + l, { headers: { 'Accept': 'application/json' } })
        .then(function (r) { return r.json().then(function (j) { if (!r.ok || !j.text) throw 0; return j.text; }); })
        .then(function (txt) { try { sessionStorage.setItem(key, txt); } catch (e) {} show(l, txt, true); sel.value = l; })
        .catch(function () { note.textContent = I.trans_err; sel.value = ''; });
    });
    var KEEP = [], ANDROID = /Android/i.test(navigator.userAgent);
    /* iOS: tarayıcı sesi (speechSynthesis) sessiz modda hoparlörden çıkmaz; sessiz bir <audio> döngüsü ses oturumunu 'playback'e alır */
    var SIL = null;
    var silentUrl = function () {
      var n = 8000, b = new ArrayBuffer(44 + n), v = new DataView(b), w = function (o, str) { for (var k = 0; k < str.length; k++) v.setUint8(o + k, str.charCodeAt(k)); };
      w(0, 'RIFF'); v.setUint32(4, 36 + n, true); w(8, 'WAVE'); w(12, 'fmt '); v.setUint32(16, 16, true); v.setUint16(20, 1, true); v.setUint16(22, 1, true);
      v.setUint32(24, 8000, true); v.setUint32(28, 8000, true); v.setUint16(32, 1, true); v.setUint16(34, 8, true); w(36, 'data'); v.setUint32(40, n, true);
      for (var k = 0; k < n; k++) v.setUint8(44 + k, 128);
      return URL.createObjectURL(new Blob([b], { type: 'audio/wav' }));
    };
    var unlockIOS = function () {
      if (!isIOS) return;
      try { if (navigator.audioSession) navigator.audioSession.type = 'playback'; } catch (e) {}
      try { if (!SIL) { SIL = new Audio(silentUrl()); SIL.loop = true; SIL.setAttribute('playsinline', ''); } var p = SIL.play(); if (p && p.catch) p.catch(function () {}); } catch (e) {}
    };
    var relockIOS = function () { try { if (SIL && !SIL.paused) SIL.pause(); } catch (e) {} };
    if (s && isIOS) document.addEventListener('touchend', function () { try { var u = new SpeechSynthesisUtterance(' '); u.volume = 0; s.speak(u); } catch (e) {} }, { once: true, capture: true });
    var fail = function (err) {
      stop();
      if (err === 'language-unavailable' || err === 'voice-unavailable') note.textContent = I.no_voice + (ANDROID ? ' ' + I.android_help : isIOS ? ' ' + I.ios_help : '');
      else if (err === 'no-start' || err === 'synthesis-failed' || err === 'synthesis-unavailable' || err === 'audio-busy') note.textContent = ANDROID ? I.android_help : isIOS ? I.ios_help : I.tts_err;
      else note.textContent = I.tts_err;
    };
    /* Gerçek ses kaydı (MP3): varsa onu çal, yoksa arka planda üretilmesini iste ve tarayıcı sesine geç */
    var askServer = function (lang, then) {
      if (ttsOff()) { then(null); return; }
      fetch(ROOT + 'api/seslendir.php?sid=' + encodeURIComponent(SID) + '&lang=' + lang, { headers: { 'Accept': 'application/json' } })
        .then(function (r) { return r.json().then(function (j) { if (r.status === 503) { try { localStorage.setItem('kv_tts_off', Date.now() + 864e5); } catch (e) {} } return r.ok && j.url ? ROOT + j.url : null; }); })
        .catch(function () { return null; }).then(then);
    };
    var playUrl = function (url, my, onFail) {
      if (url !== curUrl) { player.src = url; curUrl = url; }
      player.hidden = false;
      var failed = false, fail1 = function () { if (failed || my !== tok) return; failed = true; player.hidden = true; curUrl = null; onFail(); };
      player.onerror = fail1;
      player.onended = function () { if (my === tok) { on = false; btn.classList.remove('playing'); btn.textContent = I.listen; } };
      player.onplay = function () { if (my !== tok) return; on = true; btn.classList.add('playing'); btn.textContent = I.stop; note.textContent = ''; };
      player.onpause = function () { if (my === tok && !player.ended) { on = false; btn.classList.remove('playing'); btn.textContent = I.listen; } };
      var p = player.play();
      if (p && p.catch) p.catch(function (e) { if (e && e.name === 'NotAllowedError') { note.textContent = I.tap_play || '▶'; } else fail1(); });
    };
    btn.addEventListener('click', function () {
      if (on) { stop(); return; }
      unlockIOS();
      if (player && !(btn.getAttribute('data-nomp3'))) {
        var my = ++tok, lang = cur;
        if (MP3[lang]) {
          playUrl(ROOT + MP3[lang], my, function () {
            if (ttsOff()) { speak(); return; }
            note.textContent = I.loading;          // kayıt henüz yoksa sunucuda üretilmesini bekle, sonra çal
            askServer(lang, function (url) { if (my !== tok) return; if (url) playUrl(url + (url.indexOf('?') < 0 ? '?g=' + Date.now() : ''), my, speak); else speak(); });
          });
          return;
        }
        if (!ttsOff()) {                       // önce sunucudaki doğal ses (MP3); yoksa tarayıcı sesi
          note.textContent = I.loading;
          askServer(lang, function (url) { if (my !== tok) return; if (url) playUrl(url, my, speak); else speak(); });
          return;
        }
      }
      speak();
    });
    if (location.hash === '#dinle') {       // ana sayfadaki "Dinle"den gelindi: düğmeyi göster ve vurgula
      try { history.replaceState(null, '', location.pathname + location.search); } catch (e) {}
      setTimeout(function () {
        btn.scrollIntoView({ behavior: 'smooth', block: 'center' });
        var n = 0, iv = setInterval(function () { btn.style.boxShadow = (n % 2 ? '' : '0 0 0 8px rgba(224,185,90,.55)'); if (++n > 7) { clearInterval(iv); btn.style.boxShadow = ''; } }, 450);
      }, 300);
    }
    function speak() {
      if (!s || typeof SpeechSynthesisUtterance === 'undefined') { note.textContent = I.no_tts; return; }
      unlockIOS(); if (isIOS && I.ios_mute) note.textContent = I.ios_mute;
      var my = ++tok, code = VO[cur] || cur, busy = false;
      try { if (s.speaking || s.pending) { s.cancel(); busy = true; } } catch (e) {}
      var vs = s.getVoices();
      var v = vs.filter(function (x) { return x.lang === code || x.lang === code.replace('-', '_'); })[0] || vs.filter(function (x) { return x.lang && x.lang.toLowerCase().indexOf(cur) === 0; })[0];
      var txt = story.textContent, i = 0, started = false;
      var parts = (txt.match(/[^.!?;。؟]+[.!?;。؟]*/g) || [txt]).map(function (x) { return x.trim(); }).filter(Boolean);
      KEEP = [];
      var next = function () {
        if (my !== tok) return;
        if (i >= parts.length) { KEEP = []; stop(); return; }
        var u = new SpeechSynthesisUtterance(parts[i++]); u.lang = code; if (v) u.voice = v; u.rate = 0.95;
        u.onstart = function () { started = true; };
        u.onend = function () { started = true; next(); };
        u.onerror = function (e) { if (my !== tok || e.error === 'interrupted' || e.error === 'canceled') return; fail(e.error); };
        KEEP.push(u); s.speak(u);
      };
      if (busy) setTimeout(next, 150); else next();
      setTimeout(function () { if (my === tok && !started && !s.speaking) fail('no-start'); }, 4500);
      on = true; btn.classList.add('playing'); btn.textContent = I.stop;
      note.textContent = (v ? '' : I.default_voice + ' ') + (isIOS ? I.ios : '');
    }
    if (/[?&]qr=1/.test(location.search)) { btn.classList.add('pulse'); btn.scrollIntoView({ block: 'center' }); }
  }


  /* ---------- Zamanda yolculuk: kısa sesli hikâye ---------- */
  $$('.zplay').forEach(function (b) {
    var box = b.closest('.zbox'), au = box.querySelector('.zaudio'), lang = b.getAttribute('data-lang'), sid = b.getAttribute('data-zsid');
    var VZ = { tr: 'tr-TR', en: 'en-US', de: 'de-DE', zh: 'zh-CN', hi: 'hi-IN', es: 'es-ES', ar: 'ar-SA', ja: 'ja-JP' };
    var on = false, ss = window.speechSynthesis;
    var reset = function () { on = false; b.textContent = b.getAttribute('data-l'); };
    var stopAll = function () { try { if (!au.paused) au.pause(); } catch (e) {} try { if (ss && ss.speaking) ss.cancel(); } catch (e) {} reset(); };
    var speakZ = function () {
      if (!ss || typeof SpeechSynthesisUtterance === 'undefined') { reset(); return; }
      var parts = Array.prototype.map.call(box.querySelectorAll('.zstory p'), function (p) { return p.textContent; });
      var i = 0, next = function () { if (!on || i >= parts.length) { reset(); return; } var u = new SpeechSynthesisUtterance(parts[i++]); u.lang = VZ[lang] || lang; u.rate = 0.95; u.onend = next; u.onerror = reset; ss.speak(u); };
      next();
    };
    var play = function (url, onFail) {
      au.src = url; au.hidden = false; au.controls = true;
      au.onended = reset; au.onerror = function () { au.hidden = true; onFail(); };
      var p = au.play(); if (p && p.catch) p.catch(function () { au.hidden = true; onFail(); });
    };
    var ask = function () {
      fetch(ROOT + 'api/seslendir.php?sid=' + encodeURIComponent(sid) + '&lang=' + lang, { headers: { 'Accept': 'application/json' } })
        .then(function (r) { return r.json().then(function (j) { return r.ok && j.url ? ROOT + j.url : null; }); })
        .catch(function () { return null; })
        .then(function (u) { if (!on) return; if (u) play(u, speakZ); else speakZ(); });
    };
    b.addEventListener('click', function () {
      if (on) { stopAll(); return; }
      on = true; b.textContent = b.getAttribute('data-s');
      var m = b.getAttribute('data-mp3');
      if (m) play(ROOT + m, ask); else ask();
    });
  });

  /* ---------- Engelsiz erişim bildirimi ---------- */
  var accf = $('#accform');
  if (accf) accf.addEventListener('submit', function (ev) {
    ev.preventDefault();
    var msg = $('#accmsg'), b = accf.querySelector('button[type=submit]');
    if (!accf.onay.checked) { accf.onay.focus(); return; }
    var d = { sid: accf.getAttribute('data-sid'), onay: true };
    Array.prototype.forEach.call(accf.elements, function (el) { if (el.name && el.name !== 'onay' && el.value) d[el.name] = el.value; });
    b.disabled = true; msg.textContent = I.loading || '…';
    fetch(ROOT + 'api/erisim.php', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(d) })
      .then(function (r) { if (!r.ok) throw 0; msg.textContent = accf.getAttribute('data-ok'); accf.reset(); })
      .catch(function () { msg.textContent = accf.getAttribute('data-err'); })
      .then(function () { b.disabled = false; });
  });

  /* ---------- Ziyaretçi notları (ön onaylı) ---------- */
  var nl = $('#notlist');
  if (nl) fetch(ROOT + 'api/notlar.php?sid=' + encodeURIComponent(nl.getAttribute('data-sid')))
    .then(function (r) { return r.ok ? r.json() : { notlar: [] }; })
    .then(function (d) {
      var a = (d && d.notlar) || [];
      if (!a.length) { nl.innerHTML = '<p class="note">' + esc(nl.getAttribute('data-none')) + '</p>'; return; }
      nl.innerHTML = a.map(function (n) {
        return '<div class="vnote"><div class="note"><b>' + esc(n.ad) + '</b> · ' + esc(n.tarih) + (n.tur === 'soru' ? ' · ' + esc(nl.getAttribute('data-q')) : '') + '</div><p>' + esc(n.metin).replace(/\n/g, '<br>') + '</p>' +
          (n.cevap ? '<div class="vans"><b>' + esc(nl.getAttribute('data-ans')) + ':</b> ' + esc(n.cevap) + '</div>' : '') + '</div>';
      }).join('');
    }).catch(function () { nl.innerHTML = '<p class="note">' + esc(nl.getAttribute('data-none')) + '</p>'; });
  $$('[data-fix]').forEach(function (a) { a.addEventListener('click', function () {
    var f = $('#notform'); if (!f) return; var d = f.closest('details'); if (d) d.open = true;
    var r = f.querySelector('input[name=tur][value=duzeltme]'); if (r) r.checked = true;
    setTimeout(function () { var t = f.querySelector('textarea'); if (t) t.focus(); }, 300);
  }); });
  /* ---------- Sınıfta sunum modu (akıllı tahta) ---------- */
  $$('[data-sun]').forEach(function (btn) { btn.addEventListener('click', function () {
    var h1 = $('h1'), hero = $('.hero-place img') || $('.hero img'), st = $$('p.story');
    var imgs = [hero ? (hero.currentSrc || hero.src) : ''].concat($$('.gal img, .gallery img, .phgrid img').map(function (i) { return i.currentSrc || i.src; })).filter(Boolean);
    var txt = st.map(function (p) { return p.textContent; }).join(' ').replace(/\s+/g, ' ').trim();
    var sen = txt.match(/[^.!?。]+[.!?。]+["”’)]*\s*|[^.!?。]+$/g) || [txt], ch = [], cur = '';
    sen.forEach(function (x) { if ((cur + x).length > 260 && cur) { ch.push(cur.trim()); cur = ''; } cur += x; }); if (cur.trim()) ch.push(cur.trim());
    var slides = [{ t: h1 ? h1.textContent : document.title, big: 1 }].concat(ch.map(function (c) { return { t: c }; }));
    if (!$('#sunCss')) { var css = document.createElement('style'); css.id = 'sunCss';
      css.textContent = '#sun{position:fixed;inset:0;z-index:99999;background:#0f0c0a;color:#fff;display:flex;flex-direction:column}#sun .si{flex:1 1 55%;min-height:0;background:#222 center/cover no-repeat;transition:background-image .3s}#sun .st{flex:0 0 auto;padding:3vh 5vw 2vh;font:500 clamp(22px,2.7vw,46px)/1.45 var(--f-b,system-ui);max-height:42vh;overflow:auto}#sun .st.big{font:700 clamp(36px,5vw,84px)/1.15 var(--f-h,Georgia,serif);text-align:center}#sun .sc{display:flex;gap:12px;align-items:center;justify-content:center;padding:1.5vh 0 3vh}#sun button{font:600 clamp(16px,1.6vw,24px) system-ui;border:0;border-radius:999px;padding:.6em 1.2em;background:#2c241e;color:#fff;cursor:pointer}#sun button.p{background:#9a4324}#sun .sn{opacity:.7;font:600 clamp(14px,1.4vw,20px) system-ui;min-width:5em;text-align:center}';
      document.head.appendChild(css); }
    var o = document.createElement('div'); o.id = 'sun'; o.setAttribute('role', 'dialog'); o.setAttribute('aria-modal', 'true');
    o.innerHTML = '<div class="si"></div><div class="st" aria-live="polite"></div><div class="sc"><button type="button" data-a="p" aria-label="Önceki">‹</button><span class="sn"></span><button type="button" data-a="n" class="p" aria-label="Sonraki">›</button><button type="button" data-a="l">▶ / ■</button><button type="button" data-a="x" aria-label="Kapat">✕</button></div>';
    document.body.appendChild(o);
    var i = 0, si = $('.si', o), stx = $('.st', o), sn = $('.sn', o);
    function show() { var sl = slides[i]; si.style.backgroundImage = imgs.length ? 'url("' + imgs[i % imgs.length] + '")' : 'none'; stx.textContent = sl.t; stx.className = 'st' + (sl.big ? ' big' : ''); stx.dir = document.documentElement.dir || 'auto'; sn.textContent = (i + 1) + ' / ' + slides.length; }
    function close() { document.removeEventListener('keydown', key); o.remove(); try { if (document.fullscreenElement) document.exitFullscreen(); } catch (e) {} }
    function key(ev) { if (ev.key === 'ArrowRight' || ev.key === 'PageDown' || ev.key === ' ') { ev.preventDefault(); if (i < slides.length - 1) { i++; show(); } } else if (ev.key === 'ArrowLeft' || ev.key === 'PageUp') { if (i > 0) { i--; show(); } } else if (ev.key === 'Escape') close(); }
    o.addEventListener('click', function (ev) { var a = ev.target.getAttribute && ev.target.getAttribute('data-a'); if (!a) return;
      if (a === 'n' && i < slides.length - 1) { i++; show(); } else if (a === 'p' && i > 0) { i--; show(); } else if (a === 'x') close(); else if (a === 'l') { var lb = $('#listen'); if (lb) lb.click(); } });
    document.addEventListener('keydown', key); show();
    try { if (o.requestFullscreen) o.requestFullscreen().catch(function () {}); } catch (e) {}
    if (KV.track) KV.track('sinifta_sun');
  }); });
  var nf = $('#notform');
  if (nf) nf.addEventListener('submit', function (ev) {
    ev.preventDefault();
    var msg = $('#notmsg'), b = nf.querySelector('button[type=submit]');
    if (nf.metin.value.trim().length < 15) { nf.metin.focus(); msg.textContent = nf.getAttribute('data-err'); return; }
    if (!nf.onay.checked) { nf.onay.focus(); return; }
    var d = { sid: nf.getAttribute('data-sid'), dil: nf.getAttribute('data-lang'), onay: true, metin: nf.metin.value, ad: nf.ad.value, web: nf.web.value, tur: (nf.querySelector('input[name=tur]:checked') || {}).value };
    b.disabled = true; msg.textContent = I.loading || '…';
    fetch(ROOT + 'api/notlar.php', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(d) })
      .then(function (r) { if (!r.ok) throw 0; msg.textContent = nf.getAttribute('data-ok'); nf.reset(); })
      .catch(function () { msg.textContent = nf.getAttribute('data-err'); })
      .then(function () { b.disabled = false; });
  });

  /* ---------- Reklam alanı: yakında konaklama ve yemek ---------- */
  var bizBtn = $('#bizbtn'), bizSec = $('#yakinda');
  function openBiz() {
    if (!bizSec) return;
    bizSec.hidden = false; bizSec.scrollIntoView({ behavior: 'smooth', block: 'start' });
    if (bizSec.getAttribute('data-loaded')) return; bizSec.setAttribute('data-loaded', '1');
    var me = [parseFloat(bizBtn.getAttribute('data-lat')), parseFloat(bizBtn.getAttribute('data-lng'))], sid = H.getAttribute('data-sid');
    var today = new Date().toISOString().slice(0, 10), box = $('#bizlist');
    fetch(ROOT + 'reklamlar.json', { cache: 'no-cache' }).then(function (r) { return r.json(); }).then(function (ads) {
      var list = (ads || []).filter(function (a) {
        if (a.aktif === false || (a.bitis && a.bitis < today) || (a.baslangic && a.baslangic > today)) return false;
        if (a.yerler && a.yerler.indexOf(sid) >= 0) return true;
        if (a.lat && a.lng) { a._d = km(me, [a.lat, a.lng]); return a._d <= (a.mesafe_km || 15); }
        return false;
      }).sort(function (a, b) { return (b.oncelik || 0) - (a.oncelik || 0) || (a._d || 0) - (b._d || 0); }).slice(0, 6);
      if (!list.length) { box.innerHTML = '<p class="note">' + esc(I.no_ads) + '</p>'; return; }
      var go = function (a, kind, url) { return ROOT + 'api/reklam.php?id=' + encodeURIComponent(a.id) + '&t=' + kind + '&sid=' + sid + '&u=' + encodeURIComponent(url); };
      box.innerHTML = list.map(function (a) {
        var dir = a.lat ? 'https://www.google.com/maps/dir/?api=1&destination=' + a.lat + ',' + a.lng : '';
        var desc = (a.aciklama && (a.aciklama[LANG] || a.aciklama.tr)) || '';
        return '<div class="bizc">' + (a.gorsel ? '<img loading="lazy" src="' + esc(/^https?:/.test(a.gorsel) ? a.gorsel : ROOT + a.gorsel) + '" alt="">' : '<span class="noimg"></span>') +
          '<div class="b"><span class="tag">' + esc(I.ad) + '</span><b>' + esc(a.ad) + '</b>' + (a.tur ? ' <small>· ' + esc(a.tur) + '</small>' : '') + (a._d != null ? ' <small>· ~' + Math.max(1, Math.round(a._d)) + ' km</small>' : '') +
          (desc ? '<div>' + esc(desc) + '</div>' : '') + '<div class="lk">' +
          (a.web ? '<a target="_blank" rel="sponsored noopener" href="' + esc(go(a, 'web', a.web)) + '">' + esc(I.website) + ' ↗</a>' : '') +
          (a.telefon ? '<a href="' + esc(go(a, 'tel', 'tel:' + a.telefon.replace(/[^+\d]/g, ''))) + '">📞 ' + esc(I.call) + '</a>' : '') +
          (dir ? '<a target="_blank" rel="sponsored noopener" href="' + esc(go(a, 'yol', dir)) + '">🧭 ' + esc(I.directions) + '</a>' : '') + '</div></div></div>';
      }).join('');
      try { navigator.sendBeacon && navigator.sendBeacon(ROOT + 'api/reklam.php?gor=' + list.map(function (a) { return encodeURIComponent(a.id); }).join(',') + '&sid=' + sid); } catch (e) {}
    }).catch(function () { box.innerHTML = '<p class="note">' + esc(I.no_ads) + '</p>'; });
  }
  if (bizBtn) { bizBtn.addEventListener('click', openBiz); if (location.hash === '#yakinda') openBiz(); }
  /* ---------- Ek fotoğraflar (Wikimedia Commons, isteğe bağlı) ---------- */
  var gbtn = $('#moreph');
  if (gbtn) gbtn.addEventListener('click', function () {
    var cat = gbtn.getAttribute('data-cat'), box = $('#gallery'), own = gbtn.getAttribute('data-own') || '';
    gbtn.disabled = true; gbtn.textContent = I.loading;
    var u = 'https://commons.wikimedia.org/w/api.php?origin=*&format=json&action=query&generator=categorymembers&gcmtype=file&gcmlimit=40&gcmtitle=' +
      encodeURIComponent('Category:' + cat.replace(/_/g, ' ')) + '&prop=imageinfo&iiprop=url|extmetadata|mime&iiurlwidth=480';
    fetch(u).then(function (r) { return r.json(); }).then(function (j) {
      var ps = j.query ? Object.keys(j.query.pages).map(function (k) { return j.query.pages[k]; }) : [];
      ps = ps.filter(function (p) {
        var ii = p.imageinfo && p.imageinfo[0]; if (!ii || ii.mime !== 'image/jpeg') return false;
        var t = p.title.toLowerCase(); if (/map|plan|logo|harita|karte|diagram|svg/.test(t)) return false;
        return p.title.replace(/ /g, '_') !== own;
      }).slice(0, 8);
      if (!ps.length) { box.innerHTML = '<p class="note">' + esc(I.no_photos) + '</p>'; gbtn.remove(); return; }
      box.innerHTML = ps.map(function (p) {
        var ii = p.imageinfo[0], m = ii.extmetadata || {};
        var a = (m.Artist && m.Artist.value || '').replace(/<[^>]+>/g, '').trim().slice(0, 60) || 'Wikimedia Commons';
        var l = m.LicenseShortName ? m.LicenseShortName.value : '';
        return '<figure><a href="' + esc(ii.descriptionurl) + '" target="_blank" rel="noopener"><img loading="lazy" src="' + esc(ii.thumburl) + '" alt=""></a><figcaption>' + esc(a) + (l ? ' · ' + esc(l) : '') + '</figcaption></figure>';
      }).join('');
      gbtn.remove();
    }).catch(function () { gbtn.disabled = false; gbtn.textContent = I.retry; });
  });

  /* ---------- Harita (Leaflet) ---------- */
  function keepSized(map, el, after) {
    var fix = function () { map.invalidateSize(); if (after) after(); };
    setTimeout(fix, 200); setTimeout(fix, 900);
    window.addEventListener('load', fix);
    if (window.ResizeObserver) { var t; new ResizeObserver(function () { clearTimeout(t); t = setTimeout(function () { map.invalidateSize(); }, 120); }).observe(el); }
  }
  function tiles(map) {
    L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', { maxZoom: 18, attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>' }).addTo(map);
  }
  function popup(p) {
    return '<div class="pop">' + (p.img ? '<img src="' + ROOT + p.img + '" alt="">' : '') + '<b>' + esc(nm(p)) + '</b><span>' + esc(cn(p)) + ' · ' + esc(p.typeL) + '</span>' +
      (p.ap ? '<em>' + esc(I.approx) + '</em>' : '') +
      '<a href="' + placeUrl(p) + '">' + esc(I.more) + '</a> · <a target="_blank" rel="noopener" href="https://www.google.com/maps/dir/?api=1&destination=' + p.lat + ',' + p.lng + '">' + esc(I.directions) + '</a></div>';
  }
  var mapEl = $('#bigmap');
  if (mapEl && window.L) data().then(function (D) {
    var map = L.map(mapEl, { scrollWheelZoom: true }).setView([39, 35], 6); tiles(map);
    var TR = L.latLngBounds([35.8, 25.6], [42.1, 44.8]), moved = false;
    map.on('movestart', function () { moved = true; });
    keepSized(map, mapEl, function () { if (!moved && !location.hash) map.fitBounds(TR); });
    var cl = L.markerClusterGroup ? L.markerClusterGroup({ showCoverageOnHover: false, maxClusterRadius: 45 }) : L.layerGroup();
    var mk = {};
    var ic = function (p) { return L.divIcon({ className: 'pin pin-' + (p.type === 'Müze' ? 'm' : p.type === 'Ören Yeri' ? 'o' : 'a'), iconSize: [18, 18] }); };
    function draw(t) {
      cl.clearLayers();
      D.forEach(function (p) { if (t && p.type !== t) return; var m = L.marker([p.lat, p.lng], { icon: ic(p), title: nm(p) }).bindPopup(popup(p)); mk[p.sid] = m; cl.addLayer(m); });
    }
    draw(''); map.addLayer(cl);
    $$('[data-mt]').forEach(function (b) { b.addEventListener('click', function () { $$('[data-mt]').forEach(function (x) { x.classList.toggle('on', x === b); }); draw(b.getAttribute('data-mt')); }); });
    var h = location.hash.slice(1); if (h && mk[h]) { cl.zoomToShowLayer ? cl.zoomToShowLayer(mk[h], function () { mk[h].openPopup(); }) : (map.setView(mk[h].getLatLng(), 13), mk[h].openPopup()); }
    var nb = $('#nearme'), list = $('#nearlist');
    if (nb) nb.addEventListener('click', function () {
      if (!navigator.geolocation) { list.innerHTML = '<p class="note">' + esc(I.near_err) + '</p>'; return; }
      nb.disabled = true;
      navigator.geolocation.getCurrentPosition(function (pos) {
        nb.disabled = false;
        var me = [pos.coords.latitude, pos.coords.longitude];
        L.circleMarker(me, { radius: 8, color: '#b5532f', fillOpacity: .9 }).addTo(map);
        var near = D.map(function (p) { return { p: p, d: km(me, [p.lat, p.lng]) }; }).sort(function (a, b) { return a.d - b.d; }).slice(0, 12);
        map.fitBounds(L.latLngBounds([me].concat(near.slice(0, 6).map(function (x) { return [x.p.lat, x.p.lng]; }))).pad(0.2));
        list.innerHTML = '<div class="cards">' + near.map(function (x) { return card(x.p, '~' + Math.round(x.d) + ' km'); }).join('') + '</div>';
        list.scrollIntoView({ behavior: 'smooth' });
      }, function () { nb.disabled = false; list.innerHTML = '<p class="note">' + esc(I.near_err) + '</p>'; }, { enableHighAccuracy: false, timeout: 15000, maximumAge: 600000 });
    });
    if (nb && /[?&]yakin\b/.test(location.search)) nb.click();
  });

  /* küçük haritalar (yer ve rota sayfaları) */
  $$('.minimap').forEach(function (el) {
    if (!window.L) return;
    var pts = JSON.parse(el.getAttribute('data-pts') || '[]'); if (!pts.length) return;
    var map = L.map(el, { scrollWheelZoom: false, attributionControl: true }); tiles(map);
    var colors = ['#0f3b3c', '#a9772f', '#3d8b4f', '#8b3d84', '#b5532f'];
    var lines = {}, mk = [];
    pts.forEach(function (p, i) {
      var m = L.marker([p[0], p[1]], { icon: L.divIcon({ className: 'num', html: '<span style="background:' + colors[(p[3] || 0) % 5] + '">' + (p[4] || (i + 1)) + '</span>', iconSize: [24, 24] }) }).addTo(map);
      if (p[2]) m.bindPopup(p[2]); mk.push(m);
      (lines[p[3] || 0] = lines[p[3] || 0] || []).push([p[0], p[1]]);
    });
    if (el.hasAttribute('data-route')) Object.keys(lines).forEach(function (k) { L.polyline(lines[k], { color: colors[k % 5], weight: 3, opacity: .7, dashArray: '6 6' }).addTo(map); });
    var fitAll = function () { if (pts.length === 1) map.setView([pts[0][0], pts[0][1]], 13); else map.fitBounds(L.latLngBounds(pts.map(function (p) { return [p[0], p[1]]; })).pad(0.15)); };
    fitAll(); keepSized(map, el, fitAll);
    /* rota sayfası gün sekmeleri (ic.js): seçili günün duraklarına yaklaş */
    if (el.hasAttribute('data-route')) {
      var gun = function (g) {
        var sel = pts.filter(function (p) { return (p[3] || 0) == g; }); if (!sel.length) return;
        mk.forEach(function (m, i) { m.setOpacity((pts[i][3] || 0) == g ? 1 : .35); });
        if (sel.length === 1) map.setView([sel[0][0], sel[0][1]], 14); else map.fitBounds(L.latLngBounds(sel.map(function (p) { return [p[0], p[1]]; })).pad(0.2));
      };
      window.addEventListener('kv-gun', function (e) { setTimeout(function () { map.invalidateSize(); gun(e.detail); }, 30); });
      var g0 = document.body.getAttribute('data-gun'); if (g0 != null) gun(+g0);
    }
  });

  /* ---------- Listem sayfası ---------- */
  var lm = $('#mylist');
  if (lm) data().then(function (D) {
    var by = {}; D.forEach(function (p) { by[p.sid] = p; });
    function render() {
      var fav = KV.list('kv_fav').filter(function (s) { return by[s]; }), vis = KV.list('kv_vis').filter(function (s) { return by[s]; });
      $('#favs').innerHTML = fav.length ? '<div class="cards">' + fav.map(function (s) { return card(by[s]); }).join('') + '</div>' : '<p class="note">' + esc(I.empty_fav) + '</p>';
      $('#viss').innerHTML = vis.length ? '<div class="cards">' + vis.map(function (s) { return card(by[s]); }).join('') + '</div>' : '<p class="note">' + esc(I.empty_vis) + '</p>';
      var cities = {}, allC = {}, reg = {}, regAll = {};
      D.forEach(function (p) { allC[p.city] = 1; regAll[p.regionL] = (regAll[p.regionL] || 0) + 1; });
      vis.forEach(function (s) { cities[by[s].city] = 1; reg[by[s].regionL] = (reg[by[s].regionL] || 0) + 1; });
      var nC = Object.keys(cities).length, tC = Object.keys(allC).length, pct = Math.round(100 * vis.length / D.length);
      if (PP) {
        $$('.trmap path').forEach(function (pa) { var on = !!cities[pa.getAttribute('data-c')]; pa.classList.toggle('v', on); });
        var kk = $('#ppKktc'); if (kk) kk.classList.toggle('v', vis.some(function (s) { return by[s].region === 'KKTC'; }));
        var bl = badges(D, vis), bx = $('#badges');
        if (bx) bx.innerHTML = bl.map(function (x) { return '<div class="bdg' + (x.on ? ' on' : '') + '"><span class="bi" aria-hidden="true">' + x.ic + '</span><b>' + esc(x.name) + '</b><span>' + esc(x.desc) + '</span>' + (x.on ? '' : '<div class="bp" title="' + x.have + '/' + x.goal + '"><i style="width:' + Math.round(100 * x.have / x.goal) + '%"></i></div>') + '</div>'; }).join('');
        var sh = $('#ppShare');
        if (sh) sh.onclick = function () {
          var txt = PP.share_txt.replace('{n}', vis.length).replace('{c}', Object.keys(cities).length).replace('{b}', bl.filter(function (x) { return x.on; }).length), url = location.origin + '/';
          if (navigator.share) navigator.share({ text: txt, url: url }).catch(function () {});
          else { try { navigator.clipboard.writeText(txt + ' ' + url); } catch (e) {} toast(esc(PP.copied)); }
        };
      }
      $('#progress').innerHTML = '<div class="big"><b>' + vis.length + '</b> / ' + D.length + ' <span>' + esc(I.places) + '</span></div>' +
        '<div class="bar"><i style="width:' + pct + '%"></i></div>' +
        '<p>' + esc(I.prov_line.replace('{n}', nC).replace('{t}', tC)) + '</p>' +
        '<div class="regs">' + Object.keys(regAll).sort().map(function (r) { var v = reg[r] || 0; return '<div class="reg"><span>' + esc(r) + '</span><div class="bar sm"><i style="width:' + Math.round(100 * v / regAll[r]) + '%"></i></div><em>' + v + '/' + regAll[r] + '</em></div>'; }).join('') + '</div>';
    }
    render();
    /* --- Listeyi paylaş / paylaşılan listeyi aç --- */
    var shb = $('#lsShare');
    if (shb) shb.onclick = function () {
      var fav = KV.list('kv_fav').filter(function (s) { return by[s]; });
      if (!fav.length) { toast(esc(I.empty_fav)); return; }
      var url = location.origin + location.pathname + '#l=' + fav.join(','), txt = shb.getAttribute('data-t').replace('{n}', fav.length);
      if (navigator.share) navigator.share({ text: txt, url: url }).catch(function () {});
      else { try { navigator.clipboard.writeText(txt + ' ' + url); } catch (e) {} toast(esc((PP && PP.copied) || '✓')); }
      if (KV.track) KV.track('liste_paylas');
    };
    var shm = location.hash.match(/^#l=([A-Za-z0-9,]+)/), sx = $('#shared');
    if (shm && sx) {
      var ids = shm[1].split(',').filter(function (s, i, a) { return by[s] && a.indexOf(s) === i; }).slice(0, 80);
      if (ids.length) {
        sx.hidden = false;
        sx.innerHTML = '<h2>' + esc(sx.getAttribute('data-h').replace('{n}', ids.length)) + '</h2><div class="cards">' + ids.map(function (s) { return card(by[s]); }).join('') + '</div><p style="margin-top:14px"><button type="button" class="act primary" id="shAdd">' + esc(sx.getAttribute('data-add')) + '</button></p>';
        $('#shAdd').onclick = function () {
          var l = KV.list('kv_fav'); ids.forEach(function (s) { if (l.indexOf(s) < 0) l.push(s); }); LS.set('kv_fav', l); render();
          this.textContent = sx.getAttribute('data-ok'); this.disabled = true;
        };
      }
    }
    /* --- Listemden rota --- */
    var RT = I.rt, mk = $('#rtMake'), rmap = null, rlayer = null;
    if (RT && mk) mk.onclick = function () {
      var fav = KV.list('kv_fav').filter(function (s) { return by[s]; }).map(function (s) { return by[s]; });
      var out = $('#rtOut'), mEl = $('#rtMap');
      if (fav.length < 2) { out.innerHTML = '<p class="note">' + esc(RT.need) + '</p>'; mEl.hidden = true; return; }
      var per = +$('#rtPer').value || 4;
      function go(start) {
        var left = fav.slice(), path = [], cur = start;
        if (!cur) { cur = [left[0].lat, left[0].lng]; }
        while (left.length) {
          var bi = 0, bd = 1e12;
          left.forEach(function (p, i) { var d = km(cur, [p.lat, p.lng]); if (d < bd) { bd = d; bi = i; } });
          var p = left.splice(bi, 1)[0]; path.push(p); cur = [p.lat, p.lng];
        }
        // 2-opt iyileştirme
        var pt = function (p) { return [p.lat, p.lng]; }, imp = true, n = path.length, guard = 0;
        while (imp && guard++ < 50) { imp = false;
          for (var i = 0; i < n - 2; i++) for (var j = i + 2; j < n - 1; j++) {
            var a1 = pt(path[i]), a2 = pt(path[i + 1]), b1 = pt(path[j]), b2 = pt(path[j + 1]);
            if (km(a1, b1) + km(a2, b2) < km(a1, a2) + km(b1, b2) - 0.5) { path = path.slice(0, i + 1).concat(path.slice(i + 1, j + 1).reverse(), path.slice(j + 1)); imp = true; }
          } }
        // gün bölme: günde en fazla `per` yer ve ~350 km yol
        var days = [], dcur = [], dkm = 0;
        path.forEach(function (p) {
          var leg = dcur.length ? km([dcur[dcur.length - 1].lat, dcur[dcur.length - 1].lng], [p.lat, p.lng]) * 1.25 : 0;
          if (dcur.length && (dcur.length >= per || dkm + leg > 350)) { days.push(dcur); dcur = []; dkm = 0; leg = 0; }
          dcur.push(p); dkm += leg;
        });
        if (dcur.length) days.push(dcur);
        var col = ['#b5532f', '#2f6db5', '#3d8b4f', '#8b3d84', '#c9a24a', '#2a8a8a', '#7a5c2e'];
        out.innerHTML = days.map(function (d, di) {
          var dist = 0; for (var i = 1; i < d.length; i++) dist += km([d[i - 1].lat, d[i - 1].lng], [d[i].lat, d[i].lng]);
          var ll = function (p) { return p.lat + ',' + p.lng; };
          var g = 'https://www.google.com/maps/dir/?api=1&travelmode=driving&origin=' + ll(d[0]) + '&destination=' + ll(d[d.length - 1]) + (d.length > 2 ? '&waypoints=' + encodeURIComponent(d.slice(1, -1).slice(0, 9).map(ll).join('|')) : '');
          return '<div class="rtday"><h3><span style="color:' + col[di % col.length] + '">●</span> ' + esc(RT.day.replace('{n}', di + 1)) + ' <small>' + d.map(function (p) { return esc(cn(p)); }).filter(function (v, i, a) { return a.indexOf(v) === i; }).join(' · ') + (dist ? ' · ' + esc(RT.km.replace('{k}', Math.round(dist * 1.25))) : '') + '</small></h3><ol>' +
            d.map(function (p) { return '<li><a href="' + placeUrl(p) + '">' + esc(nm(p)) + '</a></li>'; }).join('') + '</ol><div class="actions"><a class="act" target="_blank" rel="noopener" href="' + g + '">🧭 ' + esc(RT.gmaps) + '</a></div></div>';
        }).join('') + '<div class="actions"><button type="button" class="act" onclick="window.print()">' + esc(RT.print) + '</button></div>';
        if (window.L) {
          mEl.hidden = false;
          if (!rmap) { rmap = L.map(mEl, { scrollWheelZoom: false }); tiles(rmap); }
          if (rlayer) rlayer.remove(); rlayer = L.layerGroup().addTo(rmap);
          var all = [];
          days.forEach(function (d, di) {
            var c = col[di % col.length], line = [];
            d.forEach(function (p, i) { line.push([p.lat, p.lng]); all.push([p.lat, p.lng]);
              L.marker([p.lat, p.lng], { icon: L.divIcon({ className: 'num', html: '<span style="background:' + c + '">' + (i + 1) + '</span>', iconSize: [24, 24] }) }).bindPopup(esc(nm(p))).addTo(rlayer); });
            L.polyline(line, { color: c, weight: 3, opacity: .75, dashArray: '6 6' }).addTo(rlayer);
          });
          setTimeout(function () { rmap.invalidateSize(); rmap.fitBounds(L.latLngBounds(all).pad(0.15)); }, 60);
        }
      }
      if ($('#rtStart').value === 'me' && navigator.geolocation) {
        mk.disabled = true;
        navigator.geolocation.getCurrentPosition(function (pos) { mk.disabled = false; go([pos.coords.latitude, pos.coords.longitude]); },
          function () { mk.disabled = false; go(null); out.insertAdjacentHTML('afterbegin', '<p class="note">' + esc(RT.geo_err) + '</p>'); }, { timeout: 10000, maximumAge: 600000 });
      } else go(null);
    };
  });

  /* ---------- Keşfet (EN/DE) ve Zaman çizelgesi filtreleri ---------- */
  var xq = $('#xq');
  if (xq) {
    var cards = $$('.xgrid .pcard'), sr = $('#xregion'), st = $('#xtype'), cnt = $('#xcount');
    var fold = function (s) { return (s || '').toLocaleLowerCase('tr').normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/ı/g, 'i'); };
    var xm = $('#xmore'), grid = $('.xgrid');
    // Fotoğraflı kartlar önce (TR ana sayfa gibi); fotoğrafsızlar sıralarını koruyarak sona
    if (grid) { var nf = cards.filter(function (c) { return c.querySelector('.noimg'); }); nf.forEach(function (c) { grid.appendChild(c); }); cards = $$('.xgrid .pcard'); }
    var page = function () { var k = grid ? getComputedStyle(grid).gridTemplateColumns.split(' ').length : 4; return Math.max(1, k) * 5; };
    var lim = 0;
    var run = function (more) {
      if (more !== true) lim = page();
      var q = fold(xq.value).trim(), r = sr.value, t = st.value, n = 0;
      cards.forEach(function (c) { var ok = (!q || fold(c.getAttribute('data-s')).indexOf(q) >= 0) && (!r || c.getAttribute('data-r') === r) && (!t || (t.slice(0, 2) === 'g:' ? c.getAttribute('data-g') === t.slice(2) : t.slice(0, 2) === 's:' ? c.getAttribute('data-u') === t.slice(2) : c.getAttribute('data-t') === t)); if (ok) n++; c.hidden = !ok || n > lim; });
      cnt.textContent = n;
      if (xm) xm.hidden = n <= lim;
    };
    if (xm) xm.addEventListener('click', function () { lim += page(); run(true); });
    [xq, sr, st].forEach(function (e) { e.addEventListener('input', run); e.addEventListener('change', run); });
    $$('[data-xreg]').forEach(function (b) { b.addEventListener('click', function () { var v = b.getAttribute('data-xreg'); sr.value = sr.value === v ? '' : v; $$('[data-xreg]').forEach(function (x) { x.classList.toggle('on', x.getAttribute('data-xreg') === sr.value); }); run(); cnt.scrollIntoView({ behavior: 'smooth', block: 'start' }); }); });
    run();
  }
  $$('[data-era]').forEach(function (b) {
    b.addEventListener('click', function () { var t = document.getElementById('era-' + b.getAttribute('data-era')); if (t) t.scrollIntoView({ behavior: 'smooth', block: 'start' }); });
  });

  /* ---------- Bilgi yarışması (uygarlık rehberleri) ---------- */
  $$('.quiz').forEach(function (qz) {
    var qs = $$('.qq', qz), res = $('.qres', qz), again = $('.qagain', qz);
    function upd() {
      var done = qs.filter(function (q) { return q.classList.contains('done'); }), ok = qs.filter(function (q) { return q.getAttribute('data-ok') === '1'; }).length;
      if (done.length === qs.length) { res.textContent = (qz.getAttribute('data-score') || '{n}/{m}').replace('{n}', ok).replace('{m}', qs.length) + (ok === qs.length ? ' 🎉' : ''); again.hidden = false;
        if (ok === qs.length && qz.classList.contains('yq')) { var sq = qz.getAttribute('data-sid'), lq = KV.list('kv_quiz'); if (lq.indexOf(sq) < 0) { lq.push(sq); LS.set('kv_quiz', lq); toast(esc(qz.getAttribute('data-full'))); } }
        if (KV.track) KV.track('quiz' + (ok === qs.length ? '_tam' : '')); }
    }
    qs.forEach(function (q) {
      var a = +q.getAttribute('data-a');
      $$('.qo', q).forEach(function (b) {
        b.addEventListener('click', function () {
          if (q.classList.contains('done')) return;
          q.classList.add('done'); var i = +b.getAttribute('data-i');
          q.setAttribute('data-ok', i === a ? '1' : '0');
          b.classList.add(i === a ? 'ok' : 'no'); $$('.qo', q)[a].classList.add('ok');
          upd();
        });
      });
    });
    again.addEventListener('click', function () { qs.forEach(function (q) { q.classList.remove('done'); q.removeAttribute('data-ok'); $$('.qo', q).forEach(function (b) { b.classList.remove('ok', 'no'); }); }); res.textContent = ''; again.hidden = true; });
  });

  /* ---------- Ziyaretçi sayacı (çerezsiz; IP saklanmaz) ---------- */
  (function () {
    if (!navigator.sendBeacon || location.protocol === 'file:' || /^(localhost|127\.)/.test(location.hostname)) return;
    var URL_ = ROOT + 'api/sayac.php', k;
    try { k = sessionStorage.getItem('kv_o'); if (!k) { k = Math.random().toString(36).slice(2) + Date.now().toString(36); sessionStorage.setItem('kv_o', k); } }
    catch (e) { k = Math.random().toString(36).slice(2); }
    var path = location.pathname, sid = H.getAttribute('data-sid') || '';
    function send(o) { o.k = k; o.p = path; if (sid && !o.s) o.s = sid;
      try { navigator.sendBeacon(URL_, new Blob([JSON.stringify(o)], { type: 'application/json' })); } catch (e) {} }
    var ref = ''; try { ref = document.referrer ? new URL(document.referrer).hostname : ''; } catch (e) {}
    send({ t: 'pv', l: LANG, r: ref, m: /Mobi|Android|iPhone|iPad/i.test(navigator.userAgent) ? 1 : 0 });
    var hb = setInterval(function () { if (document.visibilityState === 'visible') send({ t: 'hb' }); }, 15000);
    setTimeout(function () { clearInterval(hb); }, 3600000);
    document.addEventListener('visibilitychange', function () { if (document.visibilityState === 'hidden') send({ t: 'hb' }); });
    KV.track = function (e, s) { send({ t: 'ev', e: e, s: s || sid }); };
    document.addEventListener('click', function (ev) {
      var a = ev.target.closest && ev.target.closest('a,button'); if (!a) return;
      var h = a.getAttribute('href') || '', e = '';
      if (a.id === 'listen' || a.classList.contains('listen')) e = 'dinle';
      else if (/google\.com\/maps\/dir|maps\.apple\.com/.test(h)) e = 'yol';
      else if (/google\.com\/maps\/search/.test(h)) e = 'harita';
      else if (a.getAttribute('data-k') === 'kv_fav') e = 'liste';
      else if (a.getAttribute('data-k') === 'kv_vis') e = 'gezdim';
      else if (/#yakinda$/.test(h)) e = 'konaklama';
      else if (a.classList.contains('ask-btn')) e = 'rehber';
      else if (a.hasAttribute('data-offline')) e = 'cevrim';
      else if (a.closest('.ek-blok')) e = 'ekblok';
      else if (/(^|\/)rotalar\/(?!index|planla)[a-z0-9-]+\.html/.test(h)) e = 'rota';
      else if (a.classList.contains('zplay')) e = 'hikaye';
      if (e) KV.track(e, a.getAttribute('data-sid') || (window._kvCur && window._kvCur.sid) || sid);
    }, true);
  })();



  /* ---------- Ziyaretçi fotoğrafı ---------- */
  document.addEventListener('submit', function (ev) {
    var f = ev.target; if (!f.matches || !f.matches('form.ftform')) return;
    ev.preventDefault();
    var o = f.querySelector('output'), bt = f.querySelector('button'), fl = f.foto.files[0];
    var bad = function (k) { o.className = 'no'; o.textContent = f.getAttribute('data-' + k); };
    if (!fl || f.ad.value.trim().length < 2 || !f.onay.checked) return bad('eksik');
    if (fl.size > 10 * 1024 * 1024) return bad('buyuk');
    bt.disabled = true; o.className = ''; o.textContent = '…';
    var fd = new FormData(f); fd.append('sid', f.getAttribute('data-sid'));
    fetch(ROOT + 'api/foto.php', { method: 'POST', body: fd })
      .then(function (r) { return r.json().catch(function () { return {}; }).then(function (j) { if (!r.ok) throw (j.error || 'x'); }); })
      .then(function () { o.className = 'ok'; o.textContent = f.getAttribute('data-ok'); f.reset(); if (KV.track) KV.track('foto'); })
      .catch(function (er) { if (er === 'kucuk') bad('kucuk'); else if (er === 'buyuk') bad('buyuk'); else bad('err'); })
      .then(function () { bt.disabled = false; });
  });

  /* ---------- Bilgi hatalı mı? ---------- */
  document.addEventListener('submit', function (ev) {
    var f = ev.target; if (!f.matches || !f.matches('form.dzform')) return;
    ev.preventDefault();
    var o = f.querySelector('output'), bt = f.querySelector('button'), m = f.metin.value.trim();
    if (m.length < 10) { o.className = 'no'; o.textContent = f.getAttribute('data-short'); return; }
    bt.disabled = true; o.textContent = '…'; o.className = '';
    fetch(ROOT + 'api/duzelt.php', { method: 'POST', headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ sid: f.getAttribute('data-sid'), dil: f.getAttribute('data-lang'), alan: f.alan.value, metin: m, eposta: f.eposta.value.trim(), web: f.web.value }) })
      .then(function (r) { if (!r.ok) throw 0; o.className = 'ok'; o.textContent = f.getAttribute('data-ok'); f.metin.value = ''; f.eposta.value = ''; if (KV.track) KV.track('duzelt'); })
      .catch(function () { o.className = 'no'; o.textContent = f.getAttribute('data-err'); })
      .then(function () { bt.disabled = false; });
  });

  /* ---------- E-posta bülteni ---------- */
  document.addEventListener('submit', function (ev) {
    var f = ev.target; if (!f.matches || !f.matches('form.nlform')) return;
    ev.preventDefault();
    var o = f.querySelector('output'), b = f.querySelector('button'), m = f.querySelector('input[type=email]').value;
    b.disabled = true;
    fetch(ROOT + 'api/bulten.php', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ e: m, l: f.getAttribute('data-nl'), k: 1 }) })
      .then(function (r) { return r.json(); }).then(function (j) { o.textContent = j.ok ? f.getAttribute('data-ok') : f.getAttribute('data-err'); if (j.ok) f.reset(); })
      .catch(function () { o.textContent = f.getAttribute('data-err'); }).then(function () { b.disabled = false; });
  });
  /* ---------- Google AdSense + çerez onayı ---------- */
  (function () {
    var A = window.KV_ADS; if (!A || !A.pub) return;
    /* Öğretmen ve okul sayfalarında reklam yok (öğretmen sayfaları, müfredat, Benim ilim) */
    if (/\/(ogretmenler|mufredat|teachers|gezi-planla)\.html$|\/(ogretmen|ilim)\//.test(location.pathname)) return;
    var K = 'kv_cerez', st = null;
    try { st = localStorage.getItem(K); } catch (x) {}
    function load(np) {
      if (window._kvAds) return; window._kvAds = 1;
      var q = (window.adsbygoogle = window.adsbygoogle || []);
      if (np) q.requestNonPersonalizedAds = 1;
      var s = document.createElement('script'); s.async = true; s.crossOrigin = 'anonymous';
      s.src = 'https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=' + A.pub;
      document.head.appendChild(s);
    }
    function save(v) { try { localStorage.setItem(K, v); } catch (x) {} }
    /* AB/AEA/İngiltere/İsviçre: onay Google'ın kendi onay penceresiyle (AdSense > Gizlilik ve mesajlaşma) alınır */
    var tz = ''; try { tz = Intl.DateTimeFormat().resolvedOptions().timeZone || ''; } catch (x) {}
    var eu = /^(Europe\/|Atlantic\/(Reykjavik|Canary|Madeira|Azores|Faroe))/.test(tz) && !/Istanbul|Moscow|Kiev|Kyiv|Minsk|Simferopol|Volgograd|Kirov|Samara|Ulyanovsk|Astrakhan|Saratov|Kaliningrad|Chisinau|Belgrade|Sarajevo|Skopje|Tirane|Podgorica/.test(tz);
    document.addEventListener('click', function (e) {
      var a = e.target.closest && e.target.closest('[data-cerez-sifirla]');
      if (a) { e.preventDefault(); try { localStorage.removeItem(K); } catch (x) {} location.reload(); }
    });
    if (st === 'kabul') return load(false);
    if (st === 'red') return load(true);
    if (eu) return load(false);
    var b = A.bar, d = document.createElement('div');
    d.setAttribute('role', 'dialog'); d.setAttribute('aria-live', 'polite');
    d.style.cssText = 'box-sizing:border-box;position:fixed;left:12px;right:12px;bottom:calc(12px + var(--bnav,0px));z-index:9999;max-width:760px;margin:0 auto;background:#0f3b3c;color:#f4ede1;border-radius:14px;padding:14px 16px;box-shadow:0 8px 30px rgba(0,0,0,.35);font:14px/1.45 system-ui,sans-serif;display:flex;flex-wrap:wrap;gap:10px;align-items:center';
    var sm = window.matchMedia && matchMedia('(max-width:700px)').matches;
    /* dar ekranda içeriğin üstüne binmesin: sayfanın en üstünde akışa girer (17 Ara) */
    if (sm) d.style.cssText = 'position:relative;z-index:50;background:rgba(15,59,60,.97);color:#f4ede1;border-top:1px solid #ffffff22;padding:8px 12px;font:12px/1.4 system-ui,sans-serif;display:flex;flex-wrap:wrap;gap:6px 8px;align-items:center;justify-content:flex-end';
    var p = document.createElement('p'); p.style.cssText = (sm ? 'margin:0;flex:1 1 100%' : 'margin:0;flex:1 1 320px') + ';min-width:0;max-width:100%;overflow-wrap:anywhere'; p.textContent = b[0] + ' ';
    var l = document.createElement('a'); l.href = A.cerez; l.textContent = b[3]; l.style.color = '#c9a24a'; p.appendChild(l);
    function btn(t, main, v) {
      var x = document.createElement('button'); x.type = 'button'; x.textContent = t;
      x.style.cssText = 'border:0;border-radius:99px;padding:' + (sm ? '6px 14px;font:600 12.5px' : '9px 16px;font:600 14px') + ' system-ui,sans-serif;cursor:pointer;' + (main ? 'background:#c9a24a;color:#16120f' : 'background:transparent;color:#f4ede1;outline:1px solid #6b5d4c');
      x.onclick = function () { save(v); d.remove(); var cs = document.getElementById('cerezust'); if (cs) cs.remove(); load(v === 'red'); };
      return x;
    }
    var RJ = { tr: 'Kişiselleştirmeyi reddet', en: 'Reject personalisation', de: 'Personalisierung ablehnen', es: 'Rechazar personalización', ar: 'رفض التخصيص', zh: '拒绝个性化', hi: 'वैयक्तिकरण अस्वीकार करें', ja: 'パーソナライズを拒否' };
    d.appendChild(p); d.appendChild(btn(RJ[LANG] || b[2], false, 'red')); d.appendChild(btn(b[1], true, 'kabul'));
    (document.body ? Promise.resolve() : new Promise(function (r) { document.addEventListener('DOMContentLoaded', r); })).then(function () { if (sm) { document.body.insertBefore(d, document.body.firstChild); var cs = document.createElement('style'); cs.id = 'cerezust'; cs.textContent = '.dilone{top:' + (d.offsetHeight + 72) + 'px!important}'; document.head.appendChild(cs); } else document.body.appendChild(d); });
  })();

  /* ---------- İstatistik (yalnızca ayarlandıysa) ---------- */
  var tokn = H.getAttribute('data-cf');
  if (tokn) { var sc = document.createElement('script'); sc.defer = true; sc.src = 'https://static.cloudflareinsights.com/beacon.min.js'; sc.setAttribute('data-cf-beacon', JSON.stringify({ token: tokn })); document.head.appendChild(sc); }
})();

/* ---------- Sesli arama (Web Speech API) ---------- */
(function () {
  var SR = window.SpeechRecognition || window.webkitSpeechRecognition;
  var TOUCH = ('ontouchstart' in window) || navigator.maxTouchPoints > 0;
  if (!SR && !TOUCH) return;
  var LC = {tr:'tr-TR', en:'en-US', de:'de-DE', es:'es-ES', ar:'ar-SA', zh:'zh-CN', hi:'hi-IN', ja:'ja-JP'};
  var TIP = {tr:['Sesle ara','Dinleniyor… konuşun','Ses anlaşılamadı, tekrar deneyin','Mikrofon izni verilmedi','Klavyedeki 🎤 mikrofon tuşuna basıp konuşun'],
    en:['Search by voice','Listening… speak now',"Didn't catch that, try again",'Microphone permission denied','Tap the 🎤 key on your keyboard and speak'],
    de:['Sprachsuche','Ich höre zu… bitte sprechen','Nicht verstanden, bitte erneut versuchen','Mikrofonzugriff verweigert','Tippen Sie auf die 🎤-Taste der Tastatur und sprechen Sie'],
    es:['Buscar por voz','Escuchando… hable ahora','No se entendió, inténtelo de nuevo','Permiso de micrófono denegado','Pulse la tecla 🎤 del teclado y hable'],
    ar:['البحث بالصوت','جارٍ الاستماع… تحدث الآن','لم يُفهم الصوت، حاول مرة أخرى','تم رفض إذن الميكروفون','اضغط زر 🎤 في لوحة المفاتيح وتحدث'],
    ja:['音声で検索','聞き取り中…話してください','聞き取れませんでした。もう一度お試しください','マイクの使用が許可されていません','キーボードの 🎤 キーを押して話してください'],
    zh:['语音搜索','正在聆听…请说话','没有听清，请再试一次','麦克风权限被拒绝','点击键盘上的 🎤 键并说话'],
    hi:['आवाज़ से खोजें','सुन रहे हैं… बोलिए','समझ नहीं आया, फिर कोशिश करें','माइक्रोफ़ोन अनुमति नहीं मिली','कीबोर्ड पर 🎤 बटन दबाकर बोलें']};
  var lang = (document.documentElement.lang || 'tr').slice(0, 2), T = TIP[lang] || TIP.tr;
  var css = document.createElement('style');
  css.textContent = '.search input{min-width:0}.kvmic{flex:0 0 auto;display:inline-flex;align-items:center;justify-content:center;width:40px;height:40px;margin:0 4px;border:0;border-radius:50%;background:transparent;color:inherit;cursor:pointer;opacity:.75}.kvmic:hover{opacity:1;background:rgba(0,0,0,.06)}.kvmic svg{width:20px;height:20px}.kvmic.on{opacity:1;background:#c0392b;color:#fff;animation:kvpulse 1.2s infinite}@keyframes kvpulse{0%{box-shadow:0 0 0 0 rgba(192,57,43,.5)}100%{box-shadow:0 0 0 12px rgba(192,57,43,0)}}.kvmic-msg{position:absolute;left:0;top:100%;margin-top:6px;background:#16120f;color:#fff;font-size:13px;padding:6px 10px;border-radius:8px;z-index:50;max-width:90vw;white-space:normal}';
  document.head.appendChild(css);
  var ICON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="9" y="2" width="6" height="12" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v4M8 22h8"/></svg>';
  function attach(inp) {
    if (!inp || inp.dataset.kvmic) return; inp.dataset.kvmic = '1';
    var b = document.createElement('button'); b.type = 'button'; b.className = 'kvmic'; b.innerHTML = ICON;
    b.title = T[0]; b.setAttribute('aria-label', T[0]);
    inp.insertAdjacentElement('afterend', b);
    var host = inp.parentElement; if (getComputedStyle(host).position === 'static') host.style.position = 'relative';
    var msg = null, rec = null;
    function say(t, ms) { if (!msg) { msg = document.createElement('div'); msg.className = 'kvmic-msg'; host.appendChild(msg); } msg.textContent = t; msg.style.display = ''; clearTimeout(msg._t); if (ms) msg._t = setTimeout(function () { msg.style.display = 'none'; }, ms); }
    function stop() { b.classList.remove('on'); if (msg) msg.style.display = 'none'; }
    b.addEventListener('click', function () {
      if (!SR) { inp.focus(); say(T[4], 4500); return; }
      if (rec) { try { rec.abort(); } catch (e) {} rec = null; stop(); return; }
      rec = new SR(); rec.lang = LC[lang] || 'tr-TR'; rec.interimResults = true; rec.maxAlternatives = 1;
      b.classList.add('on'); say(T[1]);
      var got = '';
      rec.onresult = function (ev) {
        var s = ''; for (var i = ev.resultIndex; i < ev.results.length; i++) s += ev.results[i][0].transcript;
        got = s.replace(/[.?!。]+$/, '').trim(); inp.value = got;
        inp.dispatchEvent(new Event('input', {bubbles: true}));
      };
      rec.onerror = function (ev) { var w = ev.error; rec = null; stop(); say(w === 'not-allowed' || w === 'service-not-allowed' ? T[3] : T[2], 3000); };
      rec.onend = function () {
        rec = null; stop();
        if (!got) return;
        try { window.KV && KV.track && KV.track('sesli-arama'); } catch (e) {}
        var f = inp.form; if (f) { if (f.requestSubmit) f.requestSubmit(); else f.dispatchEvent(new Event('submit', {cancelable: true})); }
        else inp.dispatchEvent(new Event('change', {bubbles: true}));
      };
      try { rec.start(); } catch (e) { rec = null; stop(); }
    });
  }
  function scan() { ['q', 'xq'].forEach(function (id) { attach(document.getElementById(id)); }); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', scan); else scan();
})();

/* ---------- Anlık hava durumu (veri: MET Norway, CC BY 4.0) ---------- */
(function () {
  var els = document.querySelectorAll('.hava[data-lat]');
  if (!els.length || !window.fetch) return;
  var lang = (document.documentElement.lang || 'tr').slice(0, 2);
  var T = {
    tr: ['Anlık hava durumu', 'Rüzgâr', 'km/sa', 'Veri', 'Şimdi', 'Yağış'],
    en: ['Weather now', 'Wind', 'km/h', 'Data', 'Now', 'Rain'],
    de: ['Wetter aktuell', 'Wind', 'km/h', 'Daten', 'Jetzt', 'Regen'],
    es: ['El tiempo ahora', 'Viento', 'km/h', 'Datos', 'Ahora', 'Lluvia'],
    ar: ['الطقس الآن', 'الرياح', 'كم/س', 'البيانات', 'الآن', 'أمطار'],
    zh: ['实时天气', '风速', '公里/时', '数据', '现在', '降水'],
    hi: ['अभी का मौसम', 'हवा', 'किमी/घं', 'डेटा', 'अभी', 'वर्षा'],
    ja: ['現在の天気', '風', 'km/h', 'データ', '現在', '降水']
  }[lang];
  if (!T) T = ['Weather now', 'Wind', 'km/h', 'Data', 'Now', 'Rain'];
  var W = {
    clear: ['☀️', {tr:'Açık', en:'Clear', de:'Klar', es:'Despejado', ar:'صافٍ', zh:'晴', hi:'साफ़', ja:'晴れ'}],
    fair: ['🌤️', {tr:'Az bulutlu', en:'Fair', de:'Heiter', es:'Poco nuboso', ar:'غائم جزئيًا', zh:'晴间少云', hi:'हल्के बादल', ja:'晴れ時々曇り'}],
    partly: ['⛅', {tr:'Parçalı bulutlu', en:'Partly cloudy', de:'Teilweise bewölkt', es:'Parcialmente nuboso', ar:'غائم جزئيًا', zh:'多云', hi:'आंशिक बादल', ja:'所により曇り'}],
    cloudy: ['☁️', {tr:'Bulutlu', en:'Cloudy', de:'Bewölkt', es:'Nublado', ar:'غائم', zh:'阴', hi:'बादल', ja:'曇り'}],
    fog: ['🌫️', {tr:'Sisli', en:'Fog', de:'Nebel', es:'Niebla', ar:'ضباب', zh:'雾', hi:'कोहरा', ja:'霧'}],
    showers: ['🌦️', {tr:'Sağanak', en:'Showers', de:'Schauer', es:'Chubascos', ar:'زخات', zh:'阵雨', hi:'बौछारें', ja:'にわか雨'}],
    rain: ['🌧️', {tr:'Yağmurlu', en:'Rain', de:'Regen', es:'Lluvia', ar:'مطر', zh:'雨', hi:'बारिश', ja:'雨'}],
    sleet: ['🌨️', {tr:'Karla karışık yağmur', en:'Sleet', de:'Schneeregen', es:'Aguanieve', ar:'مطر ثلجي', zh:'雨夹雪', hi:'ओलावृष्टि', ja:'みぞれ'}],
    snow: ['❄️', {tr:'Karlı', en:'Snow', de:'Schnee', es:'Nieve', ar:'ثلج', zh:'雪', hi:'बर्फ़', ja:'雪'}],
    thunder: ['⛈️', {tr:'Gök gürültülü', en:'Thunder', de:'Gewitter', es:'Tormenta', ar:'عاصفة رعدية', zh:'雷雨', hi:'आंधी-तूफ़ान', ja:'雷雨'}]
  };
  function kind(c) {
    c = String(c || '').replace(/_(day|night|polartwilight)$/, '');
    if (/thunder/.test(c)) return 'thunder';
    if (/snow/.test(c)) return 'snow';
    if (/sleet/.test(c)) return 'sleet';
    if (/showers/.test(c)) return 'showers';
    if (/rain/.test(c)) return 'rain';
    return W[c] ? c : (c === 'clearsky' ? 'clear' : c === 'partlycloudy' ? 'partly' : 'cloudy');
  }
  function sym(c) { var k = kind(c), w = W[k]; if (/_night$/.test(c)) { if (k === 'clear' || k === 'fair') return ['🌙', w[1]]; if (k === 'partly') return ['☁️', w[1]]; } return w; }
  var TZ = 'Europe/Istanbul';
  function dkey(t) { try { return new Intl.DateTimeFormat('en-CA', {timeZone: TZ, year: 'numeric', month: '2-digit', day: '2-digit'}).format(new Date(t)); } catch (e) { return t.slice(0, 10); } }
  function hour(t) { try { return +new Intl.DateTimeFormat('en-GB', {timeZone: TZ, hour: '2-digit', hour12: false}).format(new Date(t)); } catch (e) { return +t.slice(11, 13); } }
  function wday(t) { try { return new Intl.DateTimeFormat(lang, {timeZone: TZ, weekday: 'short'}).format(new Date(t)); } catch (e) { return t.slice(5, 10); } }
  function get(lat, lon) {
    var k = 'kv_hava_' + lat + ',' + lon, c = null;
    try { c = JSON.parse(localStorage.getItem(k) || 'null'); } catch (e) {}
    if (c && c.x > Date.now()) return Promise.resolve(c.d);
    return fetch('https://api.met.no/weatherapi/locationforecast/2.0/compact?lat=' + lat + '&lon=' + lon).then(function (r) {
      if (!r.ok) throw r.status;
      var ex = Date.parse(r.headers.get('Expires') || '') || 0;
      return r.json().then(function (j) {
        var ts = (j.properties && j.properties.timeseries) || [];
        var d = ts.slice(0, 80).map(function (s) { var dd = s.data || {}, n = dd.next_1_hours || dd.next_6_hours || {}, i = (dd.instant || {}).details || {};
          return [s.time, i.air_temperature, i.wind_speed, (n.summary || {}).symbol_code, ((dd.next_6_hours || {}).summary || {}).symbol_code, ((dd.next_6_hours || {}).details || {}).precipitation_amount]; });
        try { localStorage.setItem(k, JSON.stringify({x: Math.max(ex, Date.now() + 30 * 60000), d: d})); } catch (e) {}
        return d;
      });
    }).catch(function () { return c ? c.d : null; });
  }
  function draw(el, d) {
    if (!d || !d.length) return;
    var now = Date.now(), cur = d[0];
    for (var i = 0; i < d.length; i++) { if (Date.parse(d[i][0]) <= now) cur = d[i]; else break; }
    var s = sym(cur[3] || cur[4]);
    var days = {}, order = [];
    d.forEach(function (r) { var k = dkey(r[0]); if (!days[k]) { days[k] = {t: r[0], mn: 99, mx: -99, s: null, sh: 99}; order.push(k); }
      var o = days[k]; if (r[1] != null) { o.mn = Math.min(o.mn, r[1]); o.mx = Math.max(o.mx, r[1]); }
      var h = Math.abs(hour(r[0]) - 12); if ((r[4] || r[3]) && h < o.sh) { o.sh = h; o.s = r[4] || r[3]; } });
    var fc = order.slice(1, 6).filter(function (k) { return days[k].mx > -99; }).map(function (k) { var o = days[k], q = sym(o.s);
      return '<span class="hv-d" title="' + q[1][lang] + '"><b>' + wday(o.t) + '</b><i>' + q[0] + '</i>' + Math.round(o.mx) + '° / ' + Math.round(o.mn) + '°</span>'; }).join('');
    el.innerHTML = '<div class="hv-h">' + T[0] + '</div><div class="hv-now"><span class="hv-i" aria-hidden="true">' + s[0] + '</span><span class="hv-t">' + Math.round(cur[1]) + '°C</span><span class="hv-x">' + (s[1][lang] || s[1].en) + '<br>' + T[1] + ' ' + Math.round((cur[2] || 0) * 3.6) + ' ' + T[2] + '</span></div>' +
      (fc ? '<div class="hv-fc">' + fc + '</div>' : '') + '<div class="hv-src">' + T[3] + ': <a href="https://www.met.no/en" target="_blank" rel="noopener">MET Norway</a> · <a href="https://creativecommons.org/licenses/by/4.0/" target="_blank" rel="noopener">CC BY 4.0</a></div>';
    el.hidden = false;
  }
  function go(el) {
    var lat = (+el.getAttribute('data-lat')).toFixed(2), lon = (+el.getAttribute('data-lng')).toFixed(2);
    if (isNaN(lat) || isNaN(lon)) return;
    get(lat, lon).then(function (d) { draw(el, d); });
  }
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { io.unobserve(e.target); go(e.target); } }); }, {rootMargin: '400px'});
    Array.prototype.forEach.call(els, function (el) { el.hidden = false; el.classList.add('hv-wait'); io.observe(el); });
  } else Array.prototype.forEach.call(els, go);
})();

/* ---------- Acil durum: yer sayfası kutusu ve konum paylaşımı ---------- */
(function () {
  'use strict';
  var H = document.documentElement, L = H.getAttribute('data-lang') || 'tr', R = H.getAttribute('data-root') || './';
  var T = {
    tr: { h: 'Acil durumda', p: 'Rahatsızlanma, düşme ya da yaralanmada hemen 112\'yi arayın. Görevliye yerin adını ve konumunuzu söyleyin.', amb: 'Ambulans', pol: 'Polis', itf: 'İtfaiye', all: 'Tüm acil durumlar', loc: '📍 Konumumu göster', place: 'Bu yerin konumu', copy: 'Kopyala', share: 'Paylaş', map: 'Haritada aç', copied: 'Kopyalandı ✓', wait: 'Konum alınıyor…', err: 'Konum alınamadı. Görevliye yerin adını, ilçesini ve ilini söyleyin.', me: 'Konumum', more: 'İlk yardım rehberi ve gösterilecek cümleler →' },
    en: { h: 'In an emergency', p: 'If someone falls ill, falls or is injured, call 112 at once. Tell the operator the name of this place and your location.', amb: 'Ambulance', pol: 'Police', itf: 'Fire', all: 'All emergencies', loc: '📍 Show my location', place: 'Location of this place', copy: 'Copy', share: 'Share', map: 'Open in map', copied: 'Copied ✓', wait: 'Getting location…', err: 'Could not get your location. Tell the operator the name of the place, the district and the province.', me: 'My location', more: 'First-aid guide and phrases to show →' },
    de: { h: 'Im Notfall', p: 'Bei Erkrankung, Sturz oder Verletzung sofort 112 anrufen. Nennen Sie der Leitstelle den Namen dieses Ortes und Ihren Standort.', amb: 'Rettungsdienst', pol: 'Polizei', itf: 'Feuerwehr', all: 'Alle Notfälle', loc: '📍 Meinen Standort zeigen', place: 'Standort dieses Ortes', copy: 'Kopieren', share: 'Teilen', map: 'In Karte öffnen', copied: 'Kopiert ✓', wait: 'Standort wird ermittelt…', err: 'Standort nicht verfügbar. Nennen Sie den Namen des Ortes, Bezirk und Provinz.', me: 'Mein Standort', more: 'Erste-Hilfe-Ratgeber und Sätze zum Zeigen →' },
    es: { h: 'En caso de emergencia', p: 'Si alguien se siente mal, se cae o se lesiona, llame enseguida al 112. Diga al operador el nombre de este lugar y su ubicación.', amb: 'Ambulancia', pol: 'Policía', itf: 'Bomberos', all: 'Todas las emergencias', loc: '📍 Mostrar mi ubicación', place: 'Ubicación de este lugar', copy: 'Copiar', share: 'Compartir', map: 'Abrir en el mapa', copied: 'Copiado ✓', wait: 'Obteniendo ubicación…', err: 'No se pudo obtener la ubicación. Diga el nombre del lugar, el distrito y la provincia.', me: 'Mi ubicación', more: 'Guía de primeros auxilios y frases para mostrar →' },
    ar: { h: 'في حالة الطوارئ', p: 'إذا مرض شخص أو سقط أو أصيب فاتصل فورًا بالرقم 112. أخبر الموظف باسم هذا المكان وموقعك.', amb: 'الإسعاف', pol: 'الشرطة', itf: 'الإطفاء', all: 'جميع حالات الطوارئ', loc: '📍 أظهر موقعي', place: 'موقع هذا المكان', copy: 'نسخ', share: 'مشاركة', map: 'افتح في الخريطة', copied: 'تم النسخ ✓', wait: 'جارٍ تحديد الموقع…', err: 'تعذّر تحديد موقعك. أخبر الموظف باسم المكان والقضاء والولاية.', me: 'موقعي', more: 'دليل الإسعافات الأولية وعبارات للعرض ←' },
    zh: { h: '紧急情况', p: '如有人突发不适、摔倒或受伤，请立即拨打112，并告诉接线员此地名称和您的位置。', amb: '救护车', pol: '警察', itf: '消防', all: '所有紧急情况', loc: '📍 显示我的位置', place: '此地位置', copy: '复制', share: '分享', map: '在地图中打开', copied: '已复制 ✓', wait: '正在获取位置…', err: '无法获取位置。请告诉接线员地点名称、区和省。', me: '我的位置', more: '急救指南和可出示的句子 →' },
    ja: { h: '緊急時には', p: '体調不良・転倒・けがのときはすぐに112へ。オペレーターにこの場所の名前と現在地を伝えてください。', amb: '救急', pol: '警察', itf: '消防', all: 'すべての緊急時', loc: '📍 現在地を表示', place: 'この場所の位置', copy: 'コピー', share: '共有', map: '地図で開く', copied: 'コピーしました ✓', wait: '位置を取得中…', err: '位置を取得できません。場所の名前、郡、県を伝えてください。', me: '現在地', more: '応急手当ガイドと見せる文 →' },
    hi: { h: 'आपात स्थिति में', p: 'कोई बीमार पड़े, गिरे या घायल हो तो तुरंत 112 पर कॉल करें। ऑपरेटर को इस स्थान का नाम और अपना स्थान बताएँ।', amb: 'एम्बुलेंस', pol: 'पुलिस', itf: 'दमकल', all: 'सभी आपात स्थितियाँ', loc: '📍 मेरा स्थान दिखाएँ', place: 'इस स्थान की स्थिति', copy: 'कॉपी करें', share: 'साझा करें', map: 'मानचित्र में खोलें', copied: 'कॉपी हो गया ✓', wait: 'स्थान प्राप्त हो रहा है…', err: 'स्थान प्राप्त नहीं हो सका। स्थान का नाम, ज़िला और प्रांत बताएँ।', me: 'मेरा स्थान', more: 'प्राथमिक चिकित्सा गाइड और दिखाने के वाक्य →' }
  };
  var t = T[L] || T.en;
  var esc = function (s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };
  function kopya(txt, b) {
    var ok = function () { var o = b.textContent; b.textContent = t.copied; setTimeout(function () { b.textContent = o; }, 1800); };
    try { navigator.clipboard.writeText(txt).then(ok, function () { window.prompt('', txt); }); } catch (e) { window.prompt('', txt); }
  }
  function satir(etiket, lat, lng, extra) {
    var ll = lat.toFixed(5) + ', ' + lng.toFixed(5), txt = etiket + ': ' + ll + (extra || '') + ' — https://maps.google.com/?q=' + lat.toFixed(5) + ',' + lng.toFixed(5);
    var d = document.createElement('div');
    d.style.cssText = 'margin:8px 0 4px';
    d.innerHTML = '<div style="display:block;font-size:.9em;color:var(--stone,#6a5d4f)">' + esc(etiket) + (extra ? ' · ' + esc(extra.trim()) : '') + '</div>' +
      '<output style="display:block;font-weight:700;font-size:1.05em;margin:2px 0 6px;word-break:break-all">' + esc(ll) + '</output>' +
      '<div style="display:flex;flex-wrap:wrap;gap:6px">' +
      '<button type="button" class="act" data-a="c">' + esc(t.copy) + '</button>' +
      (navigator.share ? '<button type="button" class="act" data-a="s">' + esc(t.share) + '</button>' : '') +
      '<a class="act" target="_blank" rel="noopener" href="https://maps.google.com/?q=' + lat.toFixed(5) + ',' + lng.toFixed(5) + '">' + esc(t.map) + '</a></div>';
    d.addEventListener('click', function (e) {
      var a = e.target.getAttribute && e.target.getAttribute('data-a');
      if (a === 'c') kopya(txt, e.target);
      if (a === 's') try { navigator.share({ text: txt }); } catch (x) {}
    });
    return d;
  }
  function konumAraci(el, yer) {
    var b = document.createElement('button'); b.type = 'button'; b.className = 'act'; b.textContent = t.loc;
    var out = document.createElement('div'); out.setAttribute('aria-live', 'polite');
    el.appendChild(b); el.appendChild(out);
    if (yer) out.appendChild(satir(t.place + (yer.n ? ' (' + yer.n + ')' : ''), yer.lat, yer.lng));
    b.addEventListener('click', function () {
      if (!navigator.geolocation) { out.insertAdjacentHTML('afterbegin', '<p class="note">' + esc(t.err) + '</p>'); return; }
      b.disabled = true; b.textContent = t.wait;
      navigator.geolocation.getCurrentPosition(function (p) {
        b.disabled = false; b.textContent = t.loc;
        var eski = out.querySelector('[data-me]'); if (eski) eski.remove();
        var s = satir(t.me, p.coords.latitude, p.coords.longitude, ' (±' + Math.round(p.coords.accuracy) + ' m)'); s.setAttribute('data-me', '1');
        out.insertBefore(s, out.firstChild);
      }, function () { b.disabled = false; b.textContent = t.loc; out.insertAdjacentHTML('afterbegin', '<p class="note">' + esc(t.err) + '</p>'); },
      { enableHighAccuracy: true, timeout: 15000, maximumAge: 60000 });
    });
  }
  // acil.html sayfasındaki araç
  var ak = document.getElementById('acilkonum');
  if (ak) konumAraci(ak, null);
  // "Daha fazla" menüsüne Acil durum bağlantısı
  var MN = { tr: 'Acil durum', en: 'Emergencies', de: 'Notfall', es: 'Emergencias', ar: 'الطوارئ', zh: '紧急情况', ja: '緊急時', hi: 'आपात स्थिति' };
  var KN = { tr: 'Katkı yap', en: 'Contribute', de: 'Mitmachen', es: 'Colabora', ar: 'شارك معنا', zh: '参与贡献', ja: '情報をお寄せください', hi: 'योगदान दें' };
  var mi0 = document.querySelector('.more-in');
  if (mi0 && !mi0.querySelector('a[href$="katki.html"]')) {
    var ka = document.createElement('a'); ka.href = R + (L === 'tr' ? '' : L + '/') + 'katki.html'; ka.textContent = '🤝 ' + (KN[L] || KN.en);
    mi0.insertBefore(ka, mi0.firstChild);
  }
  var AB = { en: 'Archaeology & Science', de: 'Archäologie & Wissenschaft', es: 'Arqueología y Ciencia', ar: 'الآثار والعلوم', zh: '考古与科学', ja: '考古学と研究', hi: 'पुरातत्व और विज्ञान' };
  if (mi0 && AB[L] && !mi0.querySelector('a[href$="arkeoloji.html"]')) {
    var ab = document.createElement('a'); ab.href = R + L + '/arkeoloji.html'; ab.textContent = '⛏️ ' + AB[L];
    mi0.appendChild(ab);
  }
  var mi = document.querySelector('.more-in');
  if (mi && !mi.querySelector('a[href$="acil.html"]')) {
    var ma = document.createElement('a'); ma.href = R + (L === 'tr' ? '' : L + '/') + 'acil.html'; ma.textContent = '🚑 ' + (MN[L] || MN.en);
    mi.insertBefore(ma, mi.firstChild);
  }
  // Üst çubuk: 112 düğmesi ve telefonda ☰ menü (16 Ara 2026)
  var top0 = document.querySelector('header.top');
  if (top0 && !top0.querySelector('.n112')) {
    var lg = top0.querySelector('.logo'), p112 = document.createElement('a');
    p112.className = 'n112'; p112.href = R + (L === 'tr' ? '' : L + '/') + 'acil.html'; p112.title = '112';
    p112.innerHTML = '<span aria-hidden="true">🚑</span> 112';
    if (lg) lg.insertAdjacentElement('afterend', p112);
  }
  var mor = top0 && top0.querySelector('details.more'), mn = top0 && top0.querySelector('.mainnav');
  if (mor && mn && !mor.querySelector('.mham')) {
    var sm = mor.querySelector('summary'), mt = sm.textContent;
    sm.innerHTML = '<span class="mtx"></span><span class="mham" aria-hidden="true">☰</span>'; sm.firstChild.textContent = mt; sm.setAttribute('aria-label', mt);
    var mi2 = mor.querySelector('.more-in'), ilk = mi2.firstChild, al = mn.querySelectorAll('a');
    var varHref = {}; Array.prototype.forEach.call(mi2.querySelectorAll('a'), function (x) { varHref[x.getAttribute('href')] = 1; });
    var yeniler = Array.prototype.filter.call(al, function (a) { return !varHref[a.getAttribute('href')]; });
    yeniler.forEach(function (a, i) { var c = a.cloneNode(true); c.className = 'mob' + (i === yeniler.length - 1 ? ' son' : ''); mi2.insertBefore(c, ilk); });
  }
  // yer sayfaları: kenar sütunda kutu
  var sid = H.getAttribute('data-sid'), side = document.querySelector('.pside');
  if (!sid || !side) return;
  var yer = null;
  try {
    Array.prototype.some.call(document.querySelectorAll('script[type="application/ld+json"]'), function (s) {
      var m = s.textContent.match(/"latitude":\s*([\d.-]+),\s*"longitude":\s*([\d.-]+)/);
      if (m) { yer = { lat: +m[1], lng: +m[2], n: (document.querySelector('h1') || {}).textContent || '' }; return true; }
    });
  } catch (e) {}
  var kktc = yer && yer.lat > 34.4 && yer.lat < 35.75 && yer.lng > 32.2 && yer.lng < 34.7;
  var nums = kktc
    ? '<a href="tel:112"><b>📞 112</b> ' + esc(t.amb) + '</a><a href="tel:155">155 ' + esc(t.pol) + '</a><a href="tel:199">199 ' + esc(t.itf) + '</a>'
    : '<a class="acil-tel" href="tel:112">📞 112</a><span>' + esc(t.all) + '</span>';
  var box = document.createElement('section');
  box.className = 'box acilbox'; box.id = 'acil'; box.style.border = '2px solid #b3261e';
  box.innerHTML = '<h2>🚑 ' + esc(t.h) + '</h2><p>' + esc(t.p) + '</p><div class="acil-nums">' + nums + '</div><div class="acil-konum"></div>' +
    '<p><a href="' + R + (L === 'tr' ? '' : L + '/') + 'acil.html">' + esc(t.more) + '</a></p>';
  var vb = side.querySelector('.vbox');
  if (vb && vb.nextSibling) side.insertBefore(box, vb.nextSibling); else side.appendChild(box);
  konumAraci(box.querySelector('.acil-konum'), yer);
})();

/* ---------- "Hatalı ya da eski bilgi" kutusu açık gelsin ---------- */
(function () {
  var b = document.querySelectorAll('details.dzbox');
  if (b.length) b[b.length - 1].open = true;
})();
/* yer sayfaları: "Buradan günübirlik rota" bağlantısı (rotalar/planla.html) */
(function () {
  var H = document.documentElement, sid = H.getAttribute('data-sid'), side = document.querySelector('.pside');
  if (!sid || !side || side.querySelector('.rpbox')) return;
  var L = (H.getAttribute('data-lang') || 'tr').slice(0, 2), R = H.getAttribute('data-root') || '';
  var T = { tr: ['Günübirlik rota', 'Buradan başlayarak yakındaki yerlerle bir günlük rota oluşturun.', 'Rotayı oluştur'],
    en: ['Day trip', 'Build a one-day route to nearby places starting from here.', 'Build route'],
    de: ['Tagesausflug', 'Erstellen Sie von hier aus eine Tagesroute zu nahen Orten.', 'Route erstellen'],
    es: ['Excursión de un día', 'Cree una ruta de un día por lugares cercanos a partir de aquí.', 'Crear ruta'],
    ar: ['رحلة يوم واحد', 'أنشئ مسار يوم واحد إلى أماكن قريبة انطلاقاً من هنا.', 'أنشئ المسار'],
    zh: ['一日游', '从这里出发，生成一条游览附近地点的一日路线。', '生成路线'],
    hi: ['एक-दिवसीय यात्रा', 'यहाँ से शुरू करके पास के स्थानों का एक दिन का मार्ग बनाएँ।', 'मार्ग बनाएँ'],
    ja: ['日帰りルート', 'ここを出発点に、近くの場所を回る日帰りルートを作成します。', 'ルートを作成'] }[L] || null;
  if (!T) return;
  var b = document.createElement('section'); b.className = 'box rpbox';
  b.innerHTML = '<h2>🧭 ' + T[0] + '</h2><p>' + T[1] + '</p><p><a class="act" href="' + R + (L === 'tr' ? '' : L + '/') + 'rotalar/planla.html?b=' + encodeURIComponent(sid) + '">' + T[2] + ' →</a></p>';
  var a = side.querySelector('.acilbox');
  if (a && a.nextSibling) side.insertBefore(b, a.nextSibling); else side.appendChild(b);
})();
/* ana sayfa: "Bugün tarihte" kutusu (bugun.json) */
(function () {
  var H = document.documentElement, L = (H.getAttribute('data-lang') || 'tr').slice(0, 2), R = H.getAttribute('data-root') || '';
  var yer = document.querySelector('section.ilham') || document.querySelector('main#kesfet');
  if (!yer || H.getAttribute('data-sid') || !window.fetch) return;
  var T = { tr: ['Bugün tarihte', 'Takvimde sıradaki', 'Bu ay', 'yıl önce', 'Yerini gör'], en: ['On this day', 'Coming up', 'This month', 'years ago', 'See the place'],
    de: ['Heute vor …', 'Demnächst', 'Diesen Monat', 'Jahren', 'Zum Ort'], es: ['Tal día como hoy', 'Próximamente', 'Este mes', 'años', 'Ver el lugar'],
    ar: ['في مثل هذا اليوم', 'قريباً', 'هذا الشهر', 'سنة', 'شاهد المكان'], zh: ['历史上的今天', '即将到来', '本月', '年前', '查看地点'],
    hi: ['आज के दिन', 'आगे', 'इस महीने', 'वर्ष पहले', 'स्थान देखें'], ja: ['今日は何の日', '次の記念日', '今月', '年前', '場所を見る'] }[L] || null;
  if (!T) return;
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  var now = new Date(), y = now.getFullYear(), md = ('0' + (now.getMonth() + 1)).slice(-2) + '-' + ('0' + now.getDate()).slice(-2);
  var loc = { tr: 'tr-TR', en: 'en-GB', de: 'de-DE', es: 'es-ES', ar: 'ar', zh: 'zh-CN', hi: 'hi-IN', ja: 'ja-JP' }[L];
  function gun(d, long) { var p = d.split('-'); return new Date(2000, +p[0] - 1, +p[1]).toLocaleDateString(loc, long ? { day: 'numeric', month: 'long' } : { month: 'long' }); }
  Promise.all([fetch(R + 'bugun.json').then(function (r) { return r.json(); }), (window.KV && KV.data) ? KV.data() : Promise.resolve([])]).then(function (a) {
    var E = a[0], by = {}; a[1].forEach(function (p) { by[p.sid] = p; });
    E.sort(function (a, b) { return a.d < b.d ? -1 : a.d > b.d ? 1 : a.y - b.y; });
    var bugun = E.filter(function (e) { return e.d === md; });
    var sonraki = E.filter(function (e) { return e.d > md; })[0] || E[0];
    var ay = E.filter(function (e) { return e.d.slice(0, 2) === md.slice(0, 2) && e.d !== md; });
    function satir(e, buyuk) {
      var p = by[e.s], ad = p ? ((p.n && p.n[L]) || p.name) : '', u = p ? R + (L === 'tr' ? '' : L + '/') + 'yer/' + p.slug + '.html' : '#';
      return '<a class="btg' + (buyuk ? ' b' : '') + '" href="' + u + '">' + (buyuk && p && p.img ? '<img loading="lazy" src="' + R + p.img + '" alt="">' : '') +
        '<span><time>' + gun(e.d, 1) + ' ' + e.y + ' · ' + (y - e.y) + ' ' + esc(T[3]) + '</time><b>' + esc(e.t[L] || e.t.en) + '</b>' + (ad ? '<small>📍 ' + esc(ad) + '</small>' : '') + '</span></a>';
    }
    var h = '<h2>📅 ' + esc(T[0]) + ' · ' + gun(md, 1) + '</h2>';
    if (bugun.length) h += bugun.map(function (e) { return satir(e, 1); }).join('');
    else h += '<p class="btk">' + esc(T[1]) + '</p>' + satir(sonraki, 1);
    ay = ay.filter(function (e) { return bugun.length || e !== sonraki; });
    if (ay.length) h += '<p class="btk">' + esc(T[2]) + ' · ' + gun(md, 0) + '</p>' + ay.map(function (e) { return satir(e, 0); }).join('');
    var b = document.createElement('section'); b.className = 'btbox'; b.innerHTML = h;
    var st = document.createElement('style');
    st.textContent = '.btbox{max-width:1100px;margin:22px auto;padding:20px 22px;border:1px solid #e6dccb;border-radius:18px;background:#fffaf2}.btbox h2{font-family:"Cormorant Garamond",Georgia,serif;font-size:26px;margin:0 0 12px}' +
      '.btg{display:flex;gap:14px;align-items:center;text-decoration:none;color:inherit;padding:8px 0;border-top:1px solid #efe6d6}.btg:first-of-type{border-top:0}.btg img{width:120px;height:80px;object-fit:cover;border-radius:10px;flex:none}' +
      '.btg span{display:flex;flex-direction:column;gap:3px}.btg time{font-size:12px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:#b5532f}.btg b{font-weight:600;line-height:1.4}.btg.b b{font-size:17px}.btg small{opacity:.7}' +
      '.btk{font-size:12px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;opacity:.6;margin:12px 0 2px}@media(max-width:600px){.btg img{width:84px;height:60px}}';
    document.head.appendChild(st);
    if (yer.tagName === 'MAIN') yer.insertBefore(b, yer.firstChild); else yer.parentNode.insertBefore(b, yer);
  }).catch(function () {});
})();

/* ---- Uygulamayı indir (ana ekrana / masaüstüne ekle) ---- */
(function () {
  try {
    var H = document.documentElement, L = (H.getAttribute('data-lang') || H.getAttribute('lang') || 'tr').slice(0, 2);
    var T = {
      tr: ['📲 Uygulamayı indir', 'Ana ekrana ekleyin', 'Safari\'de alttaki Paylaş düğmesine (□↑) dokunun, ardından “Ana Ekrana Ekle”yi seçin.', 'Safari\'de Dosya menüsünden “Dock\'a Ekle”yi seçin.', 'Tamam'],
      en: ['📲 Get the app', 'Add to your home screen', 'In Safari, tap the Share button (□↑) at the bottom, then choose “Add to Home Screen”.', 'In Safari, open the File menu and choose “Add to Dock”.', 'OK'],
      de: ['📲 App installieren', 'Zum Home-Bildschirm hinzufügen', 'Tippen Sie in Safari unten auf „Teilen“ (□↑) und wählen Sie „Zum Home-Bildschirm“.', 'Wählen Sie in Safari im Menü „Ablage“ den Befehl „Zum Dock hinzufügen“.', 'OK'],
      es: ['📲 Instalar la app', 'Añadir a la pantalla de inicio', 'En Safari, toca el botón Compartir (□↑) abajo y elige «Añadir a pantalla de inicio».', 'En Safari, abre el menú Archivo y elige «Añadir al Dock».', 'Aceptar'],
      ar: ['📲 ثبّت التطبيق', 'أضِفه إلى الشاشة الرئيسية', 'في Safari اضغط زر المشاركة (□↑) في الأسفل ثم اختر «إضافة إلى الشاشة الرئيسية».', 'في Safari افتح قائمة «ملف» واختر «إضافة إلى Dock».', 'حسناً'],
      zh: ['📲 安装应用', '添加到主屏幕', '在 Safari 中点按底部的“分享”按钮（□↑），然后选择“添加到主屏幕”。', '在 Safari 中打开“文件”菜单，选择“添加到程序坞”。', '好'],
      hi: ['📲 ऐप इंस्टॉल करें', 'होम स्क्रीन पर जोड़ें', 'Safari में नीचे शेयर बटन (□↑) दबाएँ, फिर “Add to Home Screen” चुनें।', 'Safari में File मेनू खोलें और “Add to Dock” चुनें।', 'ठीक है'],
      ja: ['📲 アプリを入手', 'ホーム画面に追加', 'Safari で下部の共有ボタン（□↑）をタップし、「ホーム画面に追加」を選びます。', 'Safari の「ファイル」メニューから「Dock に追加」を選びます。', 'OK']
    }[L] || null;
    if (!T) return;
    var standalone = (window.matchMedia && matchMedia('(display-mode: standalone)').matches) || navigator.standalone === true;
    if (standalone) return;
    var ua = navigator.userAgent, iOS = /iPhone|iPad|iPod/.test(ua) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
    var macSafari = !iOS && /Macintosh/.test(ua) && /Safari\//.test(ua) && !/Chrome|Chromium|Edg|OPR|Firefox/.test(ua);
    var head = document.querySelector('header'); if (!head) return;
    var b = document.createElement('button'); b.type = 'button'; b.className = 'kv-install'; b.hidden = true;
    b.innerHTML = '📲<span class="t"></span>'; b.querySelector('.t').textContent = ' ' + T[0].replace('📲 ', ''); b.setAttribute('aria-label', T[0].replace('📲 ', '')); b.title = T[0].replace('📲 ', '');
    var cs = document.createElement('style'); cs.textContent = '.kv-install[hidden],.kv-instbar[hidden]{display:none!important}.kv-instbar{display:none}@media(max-width:640px){header .kv-install{display:none!important}.kv-instbar{display:flex;align-items:center;gap:10px;background:#16120f;color:#fff;padding:10px 12px;font-size:14px;position:fixed;left:10px;right:10px;bottom:calc(var(--kvbn,0px) + 10px + env(safe-area-inset-bottom));z-index:80;border-radius:14px;box-shadow:0 8px 28px rgba(0,0,0,.35);border:1px solid rgba(201,162,74,.5)}.kv-instbar b{flex:1}.kv-instbar button{font:inherit;border:0;border-radius:999px;padding:6px 12px;font-weight:700;cursor:pointer}.kv-instbar .go{background:#c9a24a;color:#16120f}.kv-instbar .x{background:transparent;color:#fff;opacity:.7;padding:6px 8px}}'; document.head.appendChild(cs);
    b.style.cssText = 'font:inherit;font-size:13.5px;font-weight:700;background:#c9a24a;color:#16120f;border:0;border-radius:999px;padding:7px 12px;cursor:pointer;white-space:nowrap;margin-inline-start:8px';
    var spot = head.querySelector('details.more') || head.querySelector('details'); if (spot) head.insertBefore(b, spot); else head.appendChild(b);
    var bar = null, xk = 'kv_inst_x';
    try { if (+localStorage.getItem(xk) > Date.now()) bar = false; } catch (e) {}
    if (bar !== false) {
      bar = document.createElement('div'); bar.className = 'kv-instbar'; bar.hidden = true;
      bar.innerHTML = '<span aria-hidden="true">📲</span><b></b><button type="button" class="go"></button><button type="button" class="x" aria-label="✕">✕</button>';
      bar.querySelector('b').textContent = T[1]; bar.querySelector('.go').textContent = T[0].replace('📲 ', '');
      document.body.appendChild(bar);
      var bn = document.querySelector('.bnav'); if (bn) document.documentElement.style.setProperty('--kvbn', bn.offsetHeight + 'px');
      bar.querySelector('.x').onclick = function () { bar.hidden = true; try { localStorage.setItem(xk, Date.now() + 30 * 864e5); } catch (e) {} };
      bar.querySelector('.go').onclick = function () { b.click(); };
    }
    var show = function (v) { b.hidden = !v; if (bar) bar.hidden = !v; };
    var ev = null;
    window.addEventListener('beforeinstallprompt', function (e) { e.preventDefault(); ev = e; show(true); });
    window.addEventListener('appinstalled', function () { show(false); ev = null; });
    function help(txt) {
      var w = document.createElement('div'); w.setAttribute('role', 'dialog'); w.setAttribute('aria-modal', 'true');
      w.style.cssText = 'position:fixed;inset:0;z-index:9999;background:rgba(10,8,6,.55);display:flex;align-items:flex-end;justify-content:center;padding:16px';
      w.innerHTML = '<div style="background:#fffdf9;color:#16120f;border-radius:16px;max-width:420px;width:100%;padding:20px 20px 16px;box-shadow:0 10px 40px rgba(0,0,0,.3)"><b style="font-size:18px;display:block;margin-bottom:8px"></b><p style="margin:0 0 14px;line-height:1.5"></p><button type="button" style="font:inherit;font-weight:700;background:#16120f;color:#fff;border:0;border-radius:10px;padding:10px 18px;cursor:pointer"></button></div>';
      w.querySelector('b').textContent = T[1]; w.querySelector('p').textContent = txt; w.querySelector('button').textContent = T[4];
      w.addEventListener('click', function (e) { if (e.target === w || e.target.tagName === 'BUTTON') w.remove(); });
      document.body.appendChild(w); w.querySelector('button').focus();
    }
    b.addEventListener('click', function () {
      if (ev) { ev.prompt(); ev.userChoice.then(function (c) { if (c && c.outcome === 'accepted') show(false); ev = null; }); return; }
      help(iOS ? T[2] : T[3]);
    });
    if (iOS || macSafari) show(true);
  } catch (e) {}
})();
