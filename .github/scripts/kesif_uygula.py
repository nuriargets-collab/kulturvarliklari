"""Taşın Dili ve Suyun İzinde bağlantıları (15 Ara 2026) — yayın iş akışı her yayında çalıştırır; tekrar çalıştırmak güvenlidir.
  • TR ana sayfaya (index.html) "Bir ayrıntı seç" bandını ekler (Benim ilim bandından sonra)
  • Taşın Dili duraklarının TR yer sayfalarına, SSS'den önce küçük bir keşif kutusu ekler
  • sitemap-tr.xml'e iki sayfayı ekler
Şimdilik yalnız Türkçe; diğer diller Türkçe yapıya göre sonra eklenecek.
Kaynak: tasin-dili.html (#tasin-veri) ve suyun-izinde.html (#su-veri)."""
import json, os, re, html
KOK = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')); os.chdir(KOK)
oku = lambda p: open(p, encoding='utf-8').read()
def yaz(p, s):
    with open(p, 'w', encoding='utf-8') as f: f.write(s)
veri = lambda p, i: json.loads(re.search(r'<script type="application/json" id="' + i + r'">(.*?)</script>', oku(p), re.S).group(1))
T = veri('tasin-dili.html', 'tasin-veri'); S = veri('suyun-izinde.html', 'su-veri')
su = {b['sid']: (n, b) for n, b in enumerate(S['bolumler'])}
e = html.escape

# ---- ana sayfa bandı
BANT = ('<section class="kesifband" data-kesif style="max-width:1440px;margin:14px auto 0;padding:0 clamp(16px,4vw,48px)">'
        '<div style="background:#193b36;color:#fff;border-radius:18px;padding:20px 24px;display:flex;gap:16px 22px;align-items:center;flex-wrap:wrap">'
        '<div style="flex:1;min-width:240px"><div style="color:#f0b58f;font-size:12px;font-weight:800;letter-spacing:.12em">YENİ · TAŞIN DİLİ</div>'
        '<b style="font-family:Cormorant Garamond,Georgia,serif;font-size:28px;line-height:1.1;display:block;margin-top:4px">Bir ayrıntı seç, taşın izini sür</b>'
        '<span style="opacity:.85;font-size:14.5px">Bir fotoğraftaki ayrıntıdan başlayıp on tarihî yapı arasında görsel bir keşfe çıkın. '
        'Dört haftalık <b>Suyun İzinde</b> serisinin ilk bölümü 21 Aralık pazartesi açılıyor.</span></div>'
        '<a href="../tasin-dili.html" style="background:#ac4823;color:#fff;font-weight:700;padding:12px 18px;border-radius:10px;text-decoration:none">Keşfe başla →</a>'
        '<a href="../suyun-izinde.html" style="color:#f0b58f;font-weight:700">Suyun İzinde ▸</a></div></section>')
p = 'index.html'; s = oku(p)
s = re.sub(r'<section class="kesifband" data-kesif.*?</section>', '', s, flags=re.S)
i = s.find('<section class="ilimband"')
if '<body class="yeni"' in s:
    print('ana sayfa: yeni tasarım; Taşın Dili ve Suyun İzinde kartları sayfada, bant eklenmedi')
elif i >= 0:
    j = s.find('</section>', i) + len('</section>'); s = s[:j] + BANT + s[j:]; yaz(p, s); print('ana sayfa bandı: tamam')
else:
    print('::warning::ana sayfada Benim ilim bandı bulunamadı; keşif bandı eklenmedi')

# ---- yer sayfaları
KUTU = re.compile(r'<section class="box kesif" data-kesif>.*?</section>', re.S)
n = 0
for k, v in enumerate(T):
    p = f"yer/{v['slug']}.html"
    if not os.path.exists(p): print('::warning::yok', p); continue
    s = KUTU.sub('', oku(p))
    ek = ''
    if v['sid'] in su:
        b, x = su[v['sid']]
        ek = (f'<p style="margin:8px 0 0">Bu yapı dört haftalık <a href="../suyun-izinde.html#b{b+1}"><b>Suyun İzinde</b></a> serisinin '
              f'{b+1}. bölümü ({e(x["etiket"])}). Her pazartesi yeni bir soru açılır.</p>')
    kutu = (f'<section class="box kesif" data-kesif><h2>Taşın Dili</h2><p style="margin:0">{e(v["ad"])}, fotoğraftaki ayrıntılardan yola çıkan '
            f'görsel keşfimizin bir durağı: <i>{e(v["soru"])}</i> &nbsp;<a href="../tasin-dili.html#{v["sid"]}"><b>Keşfe buradan başla →</b></a></p>{ek}</section>')
    m = s.find('<section class="box faq"')
    if m < 0: m = s.find('<section class="rel">')
    if m < 0: print('::warning::yer bulunamadı', p); continue
    s = s[:m] + kutu + s[m:]; yaz(p, s); n += 1
print('yer sayfası kutusu:', n)

# ---- site haritası
p = 'sitemap-tr.xml'
if os.path.exists(p):
    s = oku(p)
    for u in ['tasin-dili.html', 'suyun-izinde.html']:
        loc = f'https://kulturvarliklari.com.tr/{u}'
        if f'<loc>{loc}</loc>' not in s:
            s = s.replace('</urlset>', f'<url><loc>{loc}</loc><lastmod>2026-12-15</lastmod></url>\n</urlset>')
    yaz(p, s); print('site haritası: tamam')
