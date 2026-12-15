"""metinler.json'dan tarayıcı için küçük dosyalar üretir (15 Ara 2026, mobil yük azaltma).
  ara.json        {sid: "tr+en+de metinlerindeki benzersiz, normalize edilmiş kelimeler"}  → arama dizini
  metin/<dil>.json {sid: tam metin}  → yer kartı açılınca yalnızca o dil yüklenir
Kaynak tek: metinler.json. Yayın iş akışı bu betiği her yayında çalıştırır; elle de çalıştırılabilir.
Kullanım: python3 .github/scripts/metin_bol.py  (depo kökünden)"""
import json, os, re, unicodedata
KOK = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')); os.chdir(KOK)
DILLER = ['tr', 'en', 'de', 'zh', 'hi', 'es', 'ar', 'ja']   # metinler.json sırası (index.html SPA_ORDER ile aynı)
M = json.load(open('metinler.json', encoding='utf-8'))
def norm(s):  # index.html'deki norm() ile aynı mantık
    s = s.replace('İ', 'i').lower().replace('ı', 'i')
    s = ''.join(c for c in unicodedata.normalize('NFD', s) if not unicodedata.combining(c))
    return s.replace('’', '').replace("'", '')
SK = (',', ':')
def yaz(p, v):
    t = json.dumps(v, ensure_ascii=False, separators=SK)
    if not os.path.exists(p) or open(p, encoding='utf-8').read() != t: open(p, 'w', encoding='utf-8').write(t); return 1
    return 0
os.makedirs('metin', exist_ok=True)
n = yaz('ara.json', {k: ' '.join(sorted(set(re.findall(r'\w{2,}', norm(' '.join(m[i] for i in (0, 1, 2) if i < len(m))))))) for k, m in M.items()})
for i, L in enumerate(DILLER):
    n += yaz(f'metin/{L}.json', {k: (m[i] if i < len(m) and m[i] else (m[1] if len(m) > 1 else m[0])) for k, m in M.items()})
print('metin_bol:', len(M), 'yer ·', n, 'dosya güncellendi')
