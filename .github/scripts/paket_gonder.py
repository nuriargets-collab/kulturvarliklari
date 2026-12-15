"""Yayın paketini HTTPS ile sunucuya gönderir (api/paket_al.php). Düz FTP'nin yerine geçer.
Kullanım:
  KV_YAYIN_ANAHTARI=... python3 paket_gonder.py nabiz              → paket açıcısının son çalışma zamanını yazar (yoksa çıkış 2)
  KV_YAYIN_ANAHTARI=... python3 paket_gonder.py gonder DOSYA [...]  → dosyaları sırayla gönderir (json'u en sona koyun)
Çıkış kodu 0 = başarılı; 3 = anahtar sunucuda tanımlı değil (iş akışı FTP'ye geçer); diğer = hata."""
import hashlib, hmac, json, os, sys, time, urllib.request, urllib.parse, urllib.error
URL = os.environ.get('KV_PAKET_URL', 'https://kulturvarliklari.com.tr/api/paket_al.php')
KEY = os.environ.get('KV_YAYIN_ANAHTARI', '').strip().encode()
PARCA = 4 * 1024 * 1024
if len(KEY) < 32: print('Yayın anahtarı yok veya kısa'); sys.exit(3)

def istek(islem, ad='', konum='', govde=b'', boyut='', sha=''):
    for deneme in range(6):
        z = str(int(time.time()))
        imza = hmac.new(KEY, '\n'.join([z, islem, ad, konum, boyut, sha, hashlib.sha256(govde).hexdigest()]).encode(), hashlib.sha256).hexdigest()
        q = {'islem': islem}
        for k, v in (('ad', ad), ('konum', konum), ('boyut', boyut), ('sha', sha)):
            if v != '': q[k] = v
        r = urllib.request.Request(URL + '?' + urllib.parse.urlencode(q), data=govde, method='POST',
                                   headers={'X-KV-Zaman': z, 'X-KV-Imza': imza, 'Content-Type': 'application/octet-stream', 'User-Agent': 'kv-yayin'})
        try:
            with urllib.request.urlopen(r, timeout=180) as y: return y.status, json.loads(y.read() or b'{}')
        except urllib.error.HTTPError as e:
            try: v = json.loads(e.read() or b'{}')
            except Exception: v = {}
            if e.code == 503 and v.get('hata') == 'anahtar-tanimli-degil': print('Sunucuda yayın anahtarı tanımlı değil.'); sys.exit(3)
            if e.code in (400, 401, 403, 404, 409, 413): return e.code, v
            print(f'HTTP {e.code}, yeniden denenecek')
        except Exception as e:
            print('Bağlantı hatası, yeniden denenecek:', type(e).__name__)
        time.sleep(10 * (deneme + 1))
    print('Sunucuya ulaşılamadı'); sys.exit(1)

def gonder(yol):
    ad = os.path.basename(yol); veri = open(yol, 'rb').read(); n = len(veri); sha = hashlib.sha256(veri).hexdigest()
    k = 0
    while k < n or n == 0:
        kod, v = istek('parca', ad, str(k), veri[k:k + PARCA])
        if kod == 409 and 'mevcut' in v: k = int(v['mevcut']); continue
        if kod != 200: print('Parça reddedildi:', kod, v.get('hata')); sys.exit(1)
        k = int(v['mevcut'])
        if n == 0: break
    kod, v = istek('bitir', ad, '', b'', str(n), sha)
    if kod != 200: print('Tamamlanamadı:', kod, v.get('hata')); sys.exit(1)
    print(f'{ad}: {n} bayt HTTPS ile gönderildi')

if sys.argv[1] == 'nabiz':
    kod, v = istek('nabiz')
    if kod != 200: print('Nabız alınamadı:', kod, v.get('hata')); sys.exit(2)
    print(v.get('nabiz', 0))
elif sys.argv[1] == 'gonder':
    for f in sys.argv[2:]: gonder(f)
