/* Günübirlik rota planlayıcı (rotalar/planla.html, 8 dil). Veri: data.json (KV.data), harita: Leaflet. */
(function () {
  'use strict';
  var T = window.RP_I18N || {};
  var $ = function (s) { return document.querySelector(s); };
  var ROOT = document.documentElement.getAttribute('data-root') || '';
  var LANG = document.documentElement.getAttribute('data-lang') || document.documentElement.lang || 'tr';
  var SURE = { 'Müze': 75, 'Ören Yeri': 90, 'Kale & Tarihi Yapı': 45, 'Dini Yapı': 30, 'Yeraltı Şehri': 60, 'Göl': 45, 'Şelale': 45, 'Kanyon': 90, 'Doğal Alan': 60, 'Koy & Plaj': 60, 'Akarsu': 45 };
  var GRUP = { muze: ['Müze'], oren: ['Ören Yeri', 'Yeraltı Şehri'], kale: ['Kale & Tarihi Yapı'], dini: ['Dini Yapı'], doga: ['Göl', 'Şelale', 'Kanyon', 'Doğal Alan', 'Koy & Plaj', 'Akarsu'] };
  var MOD = { yaya: { r: 4, hiz: 4.2, gm: 'walking' }, arac: { r: 45, hiz: 50, gm: 'driving' } };
  var GUN = { yarim: 240, tam: 450, uzun: 600 };
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function km(a, b) {
    var R = 6371, r = Math.PI / 180, dl = (b[0] - a[0]) * r, dn = (b[1] - a[1]) * r;
    var x = Math.sin(dl / 2) * Math.sin(dl / 2) + Math.cos(a[0] * r) * Math.cos(b[0] * r) * Math.sin(dn / 2) * Math.sin(dn / 2);
    return 2 * R * Math.asin(Math.sqrt(x));
  }
  function nm(p) { return (p.n && p.n[LANG]) || p.name; }
  function cn(p) { return (LANG !== 'tr' && p.c && p.c[LANG]) || p.city; }
  function saat(dk) { var h = Math.floor(dk / 60) % 24, m = Math.round(dk % 60); if (m === 60) { h++; m = 0; } return (h < 10 ? '0' : '') + h + ':' + (m < 10 ? '0' : '') + m; }
  function yol(d, mod) { return Math.max(5, Math.round(d * 1.3 / MOD[mod].hiz * 60)); }

  var D = null, bas = null, map = null, katman = null;
  var f = $('#rpform'); if (!f) return;
  var girdi = $('#rpbas'), liste = $('#rpliste'), oneri = $('#rponeri'), sonuc = $('#rpsonuc');

  function veri() { return (window.KV && KV.data) ? KV.data() : fetch(ROOT + 'data.json').then(function (r) { return r.json(); }); }

  /* başlangıç noktası seçimi: yer adı/il araması ya da konum */
  function ara(q) {
    q = q.trim().toLocaleLowerCase(LANG === 'tr' ? 'tr' : undefined);
    if (q.length < 2) { oneri.innerHTML = ''; return; }
    var s = D.filter(function (p) { return (nm(p) + ' ' + p.name + ' ' + cn(p) + ' ' + p.city).toLocaleLowerCase(LANG === 'tr' ? 'tr' : undefined).indexOf(q) >= 0; }).slice(0, 8);
    oneri.innerHTML = s.map(function (p) { return '<button type="button" data-sid="' + p.sid + '">' + esc(nm(p)) + ' <small>' + esc(cn(p)) + '</small></button>'; }).join('');
  }
  function basSec(nokta) { bas = nokta; girdi.value = nokta.ad; oneri.innerHTML = ''; }

  f.addEventListener('input', function (e) { if (e.target === girdi && D) { bas = null; ara(girdi.value); } });
  oneri.addEventListener('click', function (e) {
    var b = e.target.closest('button[data-sid]'); if (!b) return;
    var p = D.filter(function (x) { return x.sid === b.getAttribute('data-sid'); })[0];
    basSec({ ad: nm(p), ll: [p.lat, p.lng], sid: p.sid });
  });
  $('#rpkonum').addEventListener('click', function () {
    var b = this;
    if (!navigator.geolocation) { sonuc.innerHTML = '<p class="note">' + esc(T.konum_yok) + '</p>'; return; }
    var BK = { tr: ['Konumunuz alınıyor…', 'Konum izni kapalı. Tarayıcının adres çubuğundaki konum simgesinden izin verin ya da bir yer adı yazın.'], en: ['Getting your location…', 'Location permission is off. Allow it from the location icon in your browser, or type a place name.'], de: ['Standort wird ermittelt…', 'Die Standortfreigabe ist aus. Erlauben Sie sie im Browser oder geben Sie einen Ort ein.'], es: ['Obteniendo tu ubicación…', 'El permiso de ubicación está desactivado. Actívalo en el navegador o escribe un lugar.'], ar: ['جارٍ تحديد موقعك…', 'إذن الموقع متوقف. اسمح به من المتصفح أو اكتب اسم مكان.'], zh: ['正在获取您的位置…', '位置权限已关闭。请在浏览器中允许，或输入地名。'], ja: ['現在地を取得しています…', '位置情報の許可がオフです。ブラウザで許可するか、地名を入力してください。'], hi: ['आपका स्थान लिया जा रहा है…', 'स्थान अनुमति बंद है। ब्राउज़र में अनुमति दें या किसी स्थान का नाम लिखें।'] }[LANG] || ['…', T.konum_yok];
    b.disabled = true; oneri.innerHTML = '<p class="note">' + esc(BK[0]) + '</p>';
    var ok = function (pos) {
      b.disabled = false; basSec({ ad: T.konumum, ll: [pos.coords.latitude, pos.coords.longitude] });
      var go = function () { plan(); try { sonuc.scrollIntoView({ behavior: 'smooth', block: 'start' }); } catch (x) {} };
      if (D) go(); else veri().then(function (j) { D = j; go(); });
    };
    var hata = function (e) { b.disabled = false; oneri.innerHTML = '<p class="note">' + esc(e && e.code === 1 ? BK[1] : T.konum_yok) + '</p>'; };
    navigator.geolocation.getCurrentPosition(ok, function (e) {
      if (e && e.code === 1) return hata(e);
      /* zaman aşımı ya da konum bulunamadı: düşük doğrulukla bir kez daha dene */
      navigator.geolocation.getCurrentPosition(ok, hata, { enableHighAccuracy: false, timeout: 20000, maximumAge: Infinity });
    }, { enableHighAccuracy: false, timeout: 12000, maximumAge: 600000 });
  });

  function plan() {
    if (!bas) { sonuc.innerHTML = '<p class="note">' + esc(T.once_bas) + '</p>'; girdi.focus(); return; }
    var mod = f.elements.mod.value, gun = GUN[f.elements.gun.value], tur = [];
    [].forEach.call(f.querySelectorAll('input[name=tur]:checked'), function (c) { tur = tur.concat(GRUP[c.value]); });
    if (!tur.length) tur = [].concat(GRUP.muze, GRUP.oren, GRUP.kale, GRUP.dini);
    var r = MOD[mod].r;
    var aday = D.filter(function (p) { return tur.indexOf(p.type) >= 0 && p.sid !== bas.sid && p.lat; })
      .map(function (p) { return { p: p, d: km(bas.ll, [p.lat, p.lng]) }; })
      .filter(function (x) { return x.d <= r; });
    if (bas.sid) { var bp = D.filter(function (x) { return x.sid === bas.sid; })[0]; if (bp && SURE[bp.type]) aday.unshift({ p: bp, d: 0, ilk: 1 }); }
    // fotoğraflı ve büyük yerleri biraz öne al
    aday.forEach(function (x) { x.puan = x.d - (x.p.img ? r * 0.08 : 0) - (/o_kent|m_il|m_ark/.test(x.p.sub || '') ? r * 0.06 : 0); });
    // en yakın komşu ile, süre dolana dek
    var cur = bas.ll, t = 0, rota = [], kalan = aday.slice();
    while (kalan.length) {
      kalan.forEach(function (x) { x.dd = km(cur, [x.p.lat, x.p.lng]); x.s = x.ilk ? -1e9 : x.dd + (x.puan - x.d) * 0.5; });
      kalan.sort(function (a, b) { return a.s - b.s; });
      var x = kalan.shift(), y = x.ilk ? 0 : yol(x.dd, mod), z = SURE[x.p.type] || 45;
      if (t + y + z > gun) { if (rota.length) break; else continue; }
      rota.push({ p: x.p, yol: y, km: x.dd, sure: z, var: 9 * 60 + t + y }); t += y + z; cur = [x.p.lat, x.p.lng];
      if (rota.length >= 8) break;
    }
    goster(rota, mod, t);
    try { history.replaceState(null, '', '?' + new URLSearchParams({ b: bas.sid || bas.ll.map(function (v) { return v.toFixed(4); }).join(','), m: mod, g: f.elements.gun.value, t: [].map.call(f.querySelectorAll('input[name=tur]:checked'), function (c) { return c.value; }).join('.') }).toString()); } catch (e) {}
  }

  function goster(rota, mod, t) {
    if (!rota.length) { sonuc.innerHTML = '<p class="note">' + esc(T.bos) + '</p>'; if (katman) katman.clearLayers(); return; }
    var mm = MOD[mod].gm;
    var dir = 'https://www.google.com/maps/dir/?api=1&travelmode=' + mm + '&origin=' + bas.ll.join(',') + '&destination=' + rota[rota.length - 1].p.lat + ',' + rota[rota.length - 1].p.lng +
      (rota.length > 1 ? '&waypoints=' + rota.slice(0, -1).slice(0, 9).map(function (x) { return x.p.lat + ',' + x.p.lng; }).join('%7C') : '');
    var h = '<div class="rpozet"><b>' + rota.length + ' ' + esc(T.durak) + '</b> · ' + esc(T.toplam) + ' ~' + Math.round(t / 60 * 10) / 10 + ' ' + esc(T.saat) +
      ' · ' + esc(T.bitis) + ' ~' + saat(9 * 60 + t) + '</div><ol class="rpol">';
    rota.forEach(function (x, i) {
      h += '<li>' + (x.yol ? '<div class="rpyol">' + (mod === 'yaya' ? '🚶' : '🚗') + ' ~' + x.yol + ' ' + esc(T.dk) + ' · ~' + (Math.round(x.km * 1.3 * 10) / 10) + ' km</div>' : '') +
        '<div class="rpst"><span class="rpno">' + (i + 1) + '</span><div><time>' + saat(x.var) + '</time> <a href="' + ROOT + (LANG === 'tr' ? '' : LANG + '/') + 'yer/' + x.p.slug + '.html"><b>' + esc(nm(x.p)) + '</b></a>' +
        '<small>' + esc(x.p.typeL || x.p.type) + ' · ' + esc(cn(x.p)) + ' · ' + esc(T.ziyaret) + ' ~' + x.sure + ' ' + esc(T.dk) + '</small></div></div></li>';
    });
    h += '</ol><p class="actions" style="flex-wrap:wrap"><a class="btn" target="_blank" rel="noopener" href="' + dir + '">🧭 ' + esc(T.yol_tarifi) + '</a>' +
      '<button type="button" class="act" id="rpkopya">🔗 ' + esc(T.paylas) + '</button><button type="button" class="act" onclick="print()">🖨 ' + esc(T.yazdir) + '</button></p>' +
      '<p class="note">' + esc(T.uyari) + '</p>';
    sonuc.innerHTML = h;
    $('#rpkopya').addEventListener('click', function () {
      var u = location.href;
      if (navigator.share) navigator.share({ title: document.title, url: u }).catch(function () {});
      else if (navigator.clipboard) navigator.clipboard.writeText(u).then(function () { if (window.KV && KV.toast) KV.toast(T.kopyalandi); });
    });
    if (window.L) {
      if (!map) {
        map = L.map('rpmap', { scrollWheelZoom: false });
        L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', { maxZoom: 18, attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>' }).addTo(map);
        katman = L.layerGroup().addTo(map);
      }
      katman.clearLayers();
      var pts = [bas.ll].concat(rota.map(function (x) { return [x.p.lat, x.p.lng]; }));
      L.circleMarker(bas.ll, { radius: 8, color: '#16120f', fillColor: '#c9a24a', fillOpacity: 1 }).bindPopup(esc(bas.ad)).addTo(katman);
      rota.forEach(function (x, i) {
        L.marker([x.p.lat, x.p.lng], { icon: L.divIcon({ className: 'num', html: '<span style="background:#b5532f">' + (i + 1) + '</span>', iconSize: [24, 24] }) }).bindPopup(esc(nm(x.p))).addTo(katman);
      });
      L.polyline(pts, { color: '#b5532f', weight: 3, opacity: .7, dashArray: '6 6' }).addTo(katman);
      document.getElementById('rpmap').hidden = false; map.invalidateSize();
      map.fitBounds(L.latLngBounds(pts).pad(0.15));
    }
    sonuc.scrollIntoView({ behavior: 'smooth', block: 'start' });
  }

  f.addEventListener('submit', function (e) { e.preventDefault(); plan(); });

  veri().then(function (d) {
    D = d.filter(function (p) { return p.lat && p.lng; });
    var q = new URLSearchParams(location.search), b = q.get('b');
    if (q.get('m')) f.elements.mod.value = q.get('m');
    if (q.get('g')) f.elements.gun.value = q.get('g');
    if (q.get('t') !== null) [].forEach.call(f.querySelectorAll('input[name=tur]'), function (c) { c.checked = q.get('t').split('.').indexOf(c.value) >= 0; });
    if (b) {
      var p = D.filter(function (x) { return x.sid === b; })[0];
      if (p) basSec({ ad: nm(p), ll: [p.lat, p.lng], sid: p.sid });
      else if (/^-?\d+\.\d+,-?\d+\.\d+$/.test(b)) basSec({ ad: T.konumum, ll: b.split(',').map(Number) });
      if (bas) plan();
    }
  });
})();
