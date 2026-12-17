"""Rota sayfalarında ziyaret durumu (17 Ara 2026) — tek kaynak: durum.json (durum_uygula.py ile aynı veri).
Her dildeki rotalar/*.html için:
  • durum.json'da "kapali" olan durak kartına etiket ekler (class="stop durak-kapali")
  • rota girişine (kırıntının altına) kapalı durakları sayan uyarı kutusu yazar
  • "Yol tarifi al" bağlantısından kapalı durakların koordinatlarını çıkarır (özgün bağlantı data-tum-yol'da saklanır)
  • "~0 km" mesafe yazısını "<1 km" yapar
Kayıt silinince betik eski hâline döndürür. Kullanım: python3 .github/scripts/rota_durum.py"""
import json, os, re, glob, html
KOK = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')); os.chdir(KOK)
D = json.load(open('durum.json', encoding='utf-8'))
data = json.load(open('data.json', encoding='utf-8'))
SLUG = {x['slug']: x for x in data}
KAPALI = {x['slug'] for x in data if D.get(x['sid'], {}).get('d') == 'kapali'}
ET = {'tr': 'Ziyarete kapalı', 'en': 'Closed to visitors', 'de': 'Geschlossen', 'es': 'Cerrado', 'ar': 'مغلق', 'zh': '暂停开放', 'hi': 'बंद', 'ja': '見学不可'}
UY = {'tr': 'Bu rotadaki şu durak şu anda ziyarete kapalı: {}. Sayfasından tarihçesini okuyabilirsiniz; yol tarifine dahil edilmedi. Planınızı diğer duraklara göre yapın.',
      'en': 'This stop on the route is currently closed to visitors: {}. You can still read about it on its page; it is left out of the directions. Plan your day around the other stops.',
      'de': 'Diese Station der Route ist derzeit für Besucher geschlossen: {}. Ihre Seite bleibt lesbar; in der Wegbeschreibung ist sie nicht enthalten. Planen Sie mit den übrigen Stationen.',
      'es': 'Esta parada de la ruta está cerrada a las visitas: {}. Puede leer sobre ella en su página; no se incluye en las indicaciones. Planifique el día con las demás paradas.',
      'ar': 'هذه المحطة في المسار مغلقة حاليًا أمام الزوار: {}. يمكنك القراءة عنها في صفحتها، ولم تُدرج في الاتجاهات. خطّط يومك حول بقية المحطات.',
      'zh': '本路线中的以下站点目前暂停开放：{}。您仍可在其页面了解相关内容；导航路线中已将其排除。请按其他站点安排行程。',
      'hi': 'इस मार्ग का यह पड़ाव अभी आगंतुकों के लिए बंद है: {}। इसके पेज पर जानकारी पढ़ सकते हैं; इसे दिशा-निर्देशों में शामिल नहीं किया गया है। बाकी पड़ावों के अनुसार योजना बनाएँ।',
      'ja': 'このコースの次の立ち寄り先は現在見学できません：{}。ページで解説は読めますが、経路案内からは除外しています。ほかの立ち寄り先で計画してください。'}
YAKIN = {'km': '&lt;1 km', 'كم': '&lt;1 كم', 'किमी': '&lt;1 किमी', '公里': '&lt;1 公里'}
KUTU = re.compile(r'\n?<div class="kapali durum-rota"[^>]*>.*?</div>', re.S)
STOP = re.compile(r'<a class="stop( durak-kapali)?"(?: style="opacity:\.72")? href="([^"]*?)([a-z0-9-]+)\.html">(.*?)</a>', re.S)
ROZ = re.compile(r'<em class="durak-rozet"[^>]*>[^<]*</em>')

degisen = 0
for p in sorted(glob.glob('rotalar/*.html') + glob.glob('*/rotalar/*.html')):
    L = p.split('/')[0] if p.count('/') == 2 else 'tr'
    if L not in ET: continue
    s = open(p, encoding='utf-8').read(); s0 = s
    s = KUTU.sub('', s)
    kapananlar, koord = [], []
    def stop(m):
        slug, ic = m.group(3), ROZ.sub('', m.group(4))
        if '/yer/' not in m.group(2) + '/' and not m.group(2).endswith('yer/'): return m.group(0)
        if slug in KAPALI:
            ad = re.search(r'<b>(.*?)</b>', ic)
            kapananlar.append(ad.group(1) if ad else slug)
            x = SLUG.get(slug); koord.append((x['lat'], x['lng']) if x else None)
            ic = ic.replace('</small>', f'</small><em class="durak-rozet" style="display:inline-block;margin:2px 0 4px;font-style:normal;font-weight:700;color:#a32b1f">⚠️ {ET[L]}</em>', 1)
            return f'<a class="stop durak-kapali" style="opacity:.72" href="{m.group(2)}{slug}.html">{ic}</a>'
        return f'<a class="stop" href="{m.group(2)}{slug}.html">{ic}</a>'
    s = STOP.sub(stop, s)
    # yol tarifi: kapalı durakların koordinatlarını çıkar
    def yol(m):
        tum = m.group(1) or m.group(2)
        if not kapananlar: return f'href="{tum}"'
        on, _, arka = tum.partition('/maps/dir/')
        def kapali_mi(n):
            try: a, b = map(float, n.split(','))
            except ValueError: return False
            return any(k and abs(a - k[0]) < 1e-3 and abs(b - k[1]) < 1e-3 for k in koord)
        yeni = on + '/maps/dir/' + '/'.join(n for n in arka.split('/') if not kapali_mi(n))
        return f'data-tum-yol="{tum}" href="{yeni}"'
    s = re.sub(r'data-tum-yol="([^"]+)" href="[^"]+"|href="(https://www\.google\.com/maps/dir/[^"]+)"', yol, s)
    if kapananlar:
        s = re.sub(r'(<main id="icerik"><div class="crumb">.*?</div>)',
                   lambda m: m.group(1) + f'\n<div class="kapali durum-rota" role="note">⚠️ {html.escape(UY[L].format(", ".join(html.unescape(k) for k in kapananlar)))}</div>', s, count=1, flags=re.S)
    s = re.sub(r'(<div class="leg">↓ )(?:~0|<1|&lt;1) (km|كم|किमी|公里)', lambda m: m.group(1) + YAKIN[m.group(2)], s)
    if s != s0: open(p, 'w', encoding='utf-8').write(s); degisen += 1
print('rota_durum:', len(KAPALI), 'kapalı yer ·', degisen, 'rota sayfası güncellendi')
