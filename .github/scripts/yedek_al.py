"""Gecelik yedek: sunucudaki kv_cache, public_html/ses ve kv_config.php'yi HTTPS ile indirir (api/yedek_ver.php).
Kullanım: KV_YAYIN_ANAHTARI=... python3 yedek_al.py HEDEF_KLASOR   → HEDEF/kv_cache, HEDEF/ses, HEDEF/kv_config.php
Çıkış: 0 tamam · 3 anahtar yok/sunucuda tanımlı değil (iş akışı FTP'ye geçer) · 1 hata"""
import hashlib, hmac, json, os, sys, time, urllib.request, urllib.parse, urllib.error
URL = os.environ.get('KV_YEDEK_URL', 'https://kulturvarliklari.com.tr/api/yedek_ver.php')
KEY = os.environ.get('KV_YAYIN_ANAHTARI', '').strip().encode()
if len(KEY) < 32: print('Yayın anahtarı yok'); sys.exit(3)
H = sys.argv[1]
def istek(islem, kok='', yol=''):
    for d in range(6):
        z = str(int(time.time()))
        imza = hmac.new(KEY, '\n'.join([z, islem, kok, yol, '', '', hashlib.sha256(b'').hexdigest()]).encode(), hashlib.sha256).hexdigest()
        q = {'islem': islem}
        if kok: q['kok'] = kok
        if yol: q['yol'] = yol
        r = urllib.request.Request(URL + '?' + urllib.parse.urlencode(q), data=b'', method='POST', headers={'X-KV-Zaman': z, 'X-KV-Imza': imza, 'User-Agent': 'kv-yedek'})
        try:
            with urllib.request.urlopen(r, timeout=300) as y: return y.read()
        except urllib.error.HTTPError as e:
            if e.code == 503: print('Sunucuda anahtar tanımlı değil'); sys.exit(3)
            if e.code in (400, 401, 403, 404): print('Reddedildi:', e.code, islem, kok); sys.exit(1)
        except Exception as e: print('Bağlantı hatası, yeniden:', type(e).__name__)
        time.sleep(15 * (d + 1))
    print('Sunucuya ulaşılamadı'); sys.exit(1)
L = json.loads(istek('liste'))
n = 0; bayt = 0
for kok, dosyalar in L.items():
    for yol, boyut in dosyalar:
        veri = istek('dosya', kok, yol if kok != 'config' else '')
        if len(veri) != boyut: veri = istek('dosya', kok, yol if kok != 'config' else '')   # dosya o an değişmiş olabilir
        hedef = os.path.join(H, 'kv_config.php') if kok == 'config' else os.path.join(H, kok, yol)
        os.makedirs(os.path.dirname(hedef), exist_ok=True)
        open(hedef, 'wb').write(veri); n += 1; bayt += len(veri)
print(f'HTTPS ile indirildi: {n} dosya, {bayt // 1024} KB')
