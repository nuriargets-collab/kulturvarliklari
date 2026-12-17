"""Zamanda yolculuk kısa hikâyelerini (ZY...) günceller (17 Ara 2026).
Kullanım: python3 zaman_guncelle.py zamNNN    (g/zamNNN.py içinde U = {'ZY123': {'tr': [cümleler], 'en': [cümleler]}})
Hikâye kutusu yalnız TR ve EN yer sayfalarında görünür; ses yalnız TR/EN üretilir.
Güncellenir: api/texts.json (tr, en), yer/<slug>.html ve en/yer/<slug>.html içindeki .zstory paragrafları ve
.zplay data-mp3 dosya adı. Başlık/meta/JSON-LD'ye dokunulmaz. Diğer diller (texts.json) olduğu gibi kalır.
Ses dosyası ilk dinlemede yeni adla sunucuda üretilir.
"""
import html, importlib, json, os, re, sys
sys.path.insert(0, '/home/claude/kaynak'); sys.path.insert(0, '/home/claude/kaynak/lib'); sys.path.insert(0, '/home/claude/kaynak/g')
from yer_ekle import mp3ad
from heceler import hecele

KOK = '/home/claude/kulturvarliklari'


def esc(s):
    return html.escape(s, quote=True)


def main(modul):
    U = importlib.import_module(modul).U
    data = {x['sid']: x for x in json.load(open(os.path.join(KOK, 'data.json')))}
    texts = json.load(open(os.path.join(KOK, 'api/texts.json'), encoding='utf-8'))
    for zid, M in U.items():
        sid = zid[1:] if zid.startswith('Z') else None
        x = data.get(sid)
        if not x or zid not in texts:
            print(zid, 'YOK'); continue
        rapor = []
        for L in ('tr', 'en'):
            cumleler = [c.strip() for c in M[L] if c.strip()]
            metin = ' '.join(cumleler)
            yol = os.path.join(KOK, ('' if L == 'tr' else 'en/') + f'yer/{x["slug"]}.html')
            s = open(yol, encoding='utf-8').read(); o = s
            h = (lambda z: esc(hecele(z))) if L == 'tr' else esc
            s, k1 = re.subn(r'(<div class="zstory">).*?(</div>)', lambda m: m.group(1) + ''.join(f'<p class="story">{h(c)}</p>' for c in cumleler) + m.group(2), s, count=1, flags=re.S)
            s, k2 = re.subn(r'(data-zsid="' + zid + r'" data-lang="' + L + r'" data-mp3=")ses/' + L + '/' + zid + r'-[0-9a-f]{8}\.mp3"',
                            lambda m: m.group(1) + 'ses/' + L + '/' + mp3ad(zid, metin) + '"', s, count=1)
            if s != o:
                open(yol, 'w', encoding='utf-8').write(s)
            texts[zid][L] = metin
            rapor.append(f'{L}:{k1}{k2} ({len(metin.split())} kelime)')
        print(zid, x['name'], ' '.join(rapor))
    open(os.path.join(KOK, 'api/texts.json'), 'w', encoding='utf-8').write(json.dumps(texts, ensure_ascii=False))


if __name__ == '__main__':
    main(sys.argv[1])
