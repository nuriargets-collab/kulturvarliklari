#!/usr/bin/env python3
"""Fotoğrafı olmayan yerler için paylaşım kartı (img/og/<SID>.jpg, 1200x630).
Harita zemini: mevcut kartların piksel ortancasından (işaretsiz Türkiye haritası); işaret yeri doğrusal ölçekle."""
import os, json
from PIL import Image, ImageDraw, ImageFont

KOK = os.path.dirname(os.path.abspath(__file__))
F = os.path.join(KOK, 'fontlar')
# boylam/enlem -> piksel (mevcut 298 karttan en küçük kareler; ortanca hata < 0.3 px)
OLCEK = {'x': (24.35071107, 66.15623591), 'y': (-31.11564866, 1462.60240696)}
ZEMIN = (244, 238, 226)
TERRA = (163, 68, 40)
KOYU = (28, 23, 20)
GRI = (106, 93, 79)
ALTIN = (201, 162, 74)


def font(ad, boy):
    return ImageFont.truetype(os.path.join(F, f'{ad}.ttf'), boy)


def harita_zemin(site, dosya=os.path.join(KOK, 'fontlar', 'harita_zemin.png')):
    if os.path.exists(dosya):
        return Image.open(dosya).convert('RGB')
    import numpy as np
    d = json.load(open(os.path.join(site, 'data.json'), encoding='utf-8'))
    og = [x for x in d if os.path.exists(os.path.join(site, 'img/og', x['sid'] + '.jpg'))]
    ims = [np.asarray(Image.open(os.path.join(site, 'img/og', x['sid'] + '.jpg')).convert('RGB'))[100:420, 640:1200] for x in og[::4][:80]]
    med = np.median(np.stack(ims), axis=0).astype('uint8')
    Image.fromarray(med).save(dosya)
    return Image.fromarray(med)


def sar(dr, metin, f, gen):
    s, satir = [], ''
    for k in metin.split():
        t = (satir + ' ' + k).strip()
        if dr.textlength(t, font=f) <= gen or not satir:
            satir = t
        else:
            s.append(satir); satir = k
    if satir:
        s.append(satir)
    return s


def kart(site, x, cikis):
    """x: {sid, name, city, konum, type, donem, lat, lng}"""
    W, H = 1200, 630
    im = Image.new('RGB', (W, H), ZEMIN)
    im.paste(harita_zemin(site), (640, 100))
    # işaret (4x örnekleme ile yumuşak)
    px = OLCEK['x'][0] * x['lng'] + OLCEK['x'][1]
    py = OLCEK['y'][0] * x['lat'] + OLCEK['y'][1]
    S = 4; r = 24
    m = Image.new('RGBA', (2 * r * S, 2 * r * S), (0, 0, 0, 0)); md = ImageDraw.Draw(m)
    c = r * S
    md.ellipse((c - 21 * S, c - 21 * S, c + 21 * S, c + 21 * S), fill=ALTIN + (255,))
    md.ellipse((c - 8.5 * S, c - 8.5 * S, c + 8.5 * S, c + 8.5 * S), fill=(255, 251, 248, 255))
    md.ellipse((c - 5.5 * S, c - 5.5 * S, c + 5.5 * S, c + 5.5 * S), fill=(154, 67, 36, 255))
    m = m.resize((2 * r, 2 * r), Image.LANCZOS)
    im.paste(m, (round(px) - r, round(py) - r), m)
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, 14, H), fill=TERRA)
    d.text((70, 72), 'KÜLTÜR VARLIKLARI', font=font('manrope-700', 23), fill=TERRA)
    ft = font('cormorant-garamond-600', 76)
    y = 120
    for s in sar(d, x['name'], ft, 560)[:3]:
        d.text((68, y), s, font=ft, fill=KOYU); y += 82
    y += 12
    f2 = font('manrope-500', 28)
    alt = f"{x['city']} · {x.get('konum') or ''}".rstrip(' ·')
    while d.textlength(alt, font=f2) > 548 and len(alt) > 5:
        alt = alt[:-1]
    d.text((70, y), alt, font=f2, fill=KOYU); y += 42
    f3 = font('manrope-400', 25)
    ust = ' · '.join(z for z in [x.get('type'), x.get('donem')] if z)
    while d.textlength(ust, font=f3) > 560 and len(ust) > 5:
        ust = ust[:-1]
    d.text((70, y), ust, font=f3, fill=GRI)
    d.rectangle((70, 546, 330, 548), fill=ALTIN)
    d.text((70, 564), 'kulturvarliklari.com.tr', font=font('manrope-500', 25), fill=GRI)
    im.save(cikis, quality=88, optimize=True)
    return cikis
