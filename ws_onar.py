import os, sys, json, re
sys.path.insert(0, '/home/claude/kaynak')
import ws_zaman as w
K = '/home/claude/kulturvarliklari'
O = K + '/ogretmen'
liste = []
for f in sorted(os.listdir(O)):
    m = re.match(r'(.+)-zaman(-en)?\.pdf$', f)
    if not m or os.path.getsize(f'{O}/{f}') > 150000:
        continue
    L = 'en' if m.group(2) else 'tr'
    slug = m.group(1)
    liste.append((slug, L, f))
hata = []; tamam = []
for slug, L, f in liste:
    try:
        r = w.pdf_oku(f'{O}/{f}')
        z = w.sayfa_zaman(K, L, slug)
        if not z or len(z['svg']) != 3:
            hata.append((f, 'çizim yok')); continue
        if len(z['tablo']) != 3:
            hata.append((f, 'tablo')); continue
        tamam.append((slug, L, f, r))
    except Exception as e:
        hata.append((f, str(e)[:80]))
print(len(liste), len(tamam), len(hata)); print(hata[:20])
json.dump(tamam, open('/tmp/onar.json', 'w'), ensure_ascii=False)
