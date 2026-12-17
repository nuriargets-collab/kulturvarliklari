import sys
sys.path.insert(0, '/home/claude/kaynak'); sys.path.insert(0, '/home/claude/kaynak/lib'); sys.path.insert(0, '/home/claude/kaynak/g')
import importlib
from guncelle import Ekle
g = importlib.import_module(sys.argv[1] if len(sys.argv) > 1 else 'g76')

# Kurallar (kullanıcı, 17 Ara 2026): açıklama en çok 200 kelime (hedef 100–160, az belgelenmiş yerde en az 60);
# zamanda yolculuk hikâyesi 50–200 kelime. Kurala uymayan kayıt eklenmez.
hata = []
for x in g.K:
    n = len(x['texts']['tr'].split())
    if not 60 <= n <= 200:
        hata.append(f"{x['sid']} {x['name']}: açıklama {n} kelime (60–200 olmalı)")
    zs = x.get('zs')
    if zs:
        for L, oyku in (('tr', zs[4]), ('en', zs[5])):
            m = len(' '.join(oyku).split())
            if not 50 <= m <= 200 and L == 'tr':
                hata.append(f"{x['sid']} {x['name']}: hikâye {m} kelime (50–200 olmalı)")
if hata:
    sys.exit('KURAL DIŞI, eklenmedi:\n' + '\n'.join(hata))
Ekle('/home/claude/kulturvarliklari', [dict(x) for x in g.K]).hepsi()
