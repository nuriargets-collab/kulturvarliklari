#!/usr/bin/env python3
"""'Zamanda yolculuk' kutusunun üç coğrafya çizimi (yükselti ve su / Kent neden burada? / Bugün).
Girdi: cografya.yml iş akışının ürettiği out/<SID>.json (28x28 yükselti ızgarası + OSM öğeleri).
Biçim canlı sayfalardaki çizimlerle aynı: 340x300 görünüm, 332x252 harita alanı, yer merkezde (170,130)."""
import math, html
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

BANT = ['#E3EDC8', '#E9E3BE', '#DECBA0', '#CDB48C', '#B89C78']
DENIZ = '#85B7EB'
YAZI = {
    'tr': dict(t1='Coğrafya: yükselti ve su', t2='Kent neden burada?', t3='Bugün', K='K', tepe='Yüksek tepe', su='Su kaynağı',
               ova='Düz ova', kiyi='Kıyı', oren='Ören yeri', km='2 km'),
    'en': dict(t1='Geography: height and water', t2='Why here?', t3='Today', K='N', tepe='High ground', su='Water source',
               ova='Flat plain', kiyi='Coast', oren='Archaeological site', km='2 km'),
}


def e(s):
    return html.escape(str(s), quote=True)


def f1(v):
    return f'{v:.1f}'


class Harita:
    def __init__(self, d):
        self.d = d
        s, w, n, ea = d['bbox']
        self.s, self.w, self.n, self.e = s, w, n, ea
        self.lat0, self.lon0 = d['lat'], d['lon']
        N = d['N']
        z = np.array([v if v is not None else np.nan for v in d['elev']], dtype=float).reshape(N, N)
        if np.isnan(z).all():
            z = np.zeros((N, N))
        z = np.where(np.isnan(z), np.nanmean(z), z)
        self.z = z  # z[i, j]: i enlem (güneyden kuzeye), j boylam (batıdan doğuya)

    def xy(self, lat, lon):
        x = 4 + (lon - self.w) / (self.e - self.w) * 332
        y = 130 - (lat - self.lat0) / (self.n - self.s) * 332
        return x, y

    def ici(self, x, y, pay=8):
        return 4 + pay <= x <= 336 - pay and 4 + pay <= y <= 256 - pay

    # ---- yükselti kuşakları ----
    def kusaklar(self):
        N = self.d['N']; z = self.z
        k = 4
        ii = np.linspace(0, N - 1, (N - 1) * k + 1)
        # çift doğrusal büyütme
        zi = np.array([np.interp(ii, np.arange(N), z[:, j]) for j in range(N)]).T
        zz = np.array([np.interp(ii, np.arange(N), zi[r, :]) for r in range(zi.shape[0])])
        lats = self.s + (self.n - self.s) * ii / (N - 1)
        lons = self.w + (self.e - self.w) * ii / (N - 1)
        X = np.array([self.xy(self.lat0, lo)[0] for lo in lons])
        Y = np.array([self.xy(la, self.lon0)[1] for la in lats])
        kara = zz[zz > 0.5]
        lo = float(kara.min()) if kara.size else 0.0
        hi = float(zz.max())
        self.lo, self.hi = lo, hi
        out = []
        fig = plt.figure()
        ax = fig.add_subplot(111)
        deniz = (zz <= 0.5).any()
        if deniz:
            cs = ax.contourf(X, Y, zz, levels=[-1e9, 0.5])
            out.append(('fill', DENIZ, self._yol(cs, 0)))
        esik = [lo + (hi - lo) * t / 5 for t in range(1, 5)] if hi - lo > 1 else []
        sev = [max(0.5, lo - 1)] + esik + [hi + 1]
        if len(sev) == 6:
            cs = ax.contourf(X, Y, zz, levels=sev)
            for b in range(5):
                out.append(('fill', BANT[b], self._yol(cs, b)))
            cl = ax.contour(X, Y, zz, levels=esik)
            for b in range(len(esik)):
                out.append(('line', None, self._yol(cl, b, kapali=False)))
        plt.close(fig)
        self.zz, self.X, self.Y = zz, X, Y
        return out

    def _yol(self, cs, i, kapali=True):
        try:
            p = cs.get_paths()[i]
        except IndexError:
            return ''
        v, c = p.vertices, p.codes
        if c is None:
            c = [1] + [2] * (len(v) - 1)
        par = []
        for (x, y), kod in zip(v, c):
            if kod == 1:
                par.append(f'M{f1(x)} {f1(y)}')
            elif kod == 79:
                par.append('Z')
            else:
                par.append(f'L{f1(x)} {f1(y)}')
        return ''.join(par)

    # ---- OSM öğeleri ----
    def hat(self, pts):
        return 'M' + 'L'.join(f'{f1(x)} {f1(y)}' for x, y in (self.xy(a, b) for a, b in pts))

    def ogeler(self, k):
        return [f for f in self.d.get('feats', []) if f['k'] == k]


def svg_panel(H, sid, ad, L, panel, temel, tur=None):
    Y = YAZI.get(L, YAZI['en'])
    p = [f'<svg class="zsvg" viewBox="0 0 340 300" role="img" aria-label="{e(Y["t" + str(panel)])}">',
         '<rect x="4" y="4" width="332" height="252" rx="12" fill="#E3EDC8" stroke="#D9CFBB" stroke-width=".8"/>',
         f'<defs><clipPath id="c{sid}"><rect x="4" y="4" width="332" height="252" rx="12"/></clipPath></defs>',
         f'<g clip-path="url(#c{sid})"><rect x="4" y="4" width="332" height="252" fill="#E3EDC8"/>']
    for tur, renk, d in temel:
        if not d:
            continue
        if tur == 'fill':
            p.append(f'<path d="{d}" fill="{renk}" fill-rule="evenodd"/>')
        else:
            p.append(f'<path d="{d}" fill="none" stroke="#8A7556" stroke-width=".5" opacity=".45"/>')
    for f in H.ogeler('water') + H.ogeler('wetland'):
        if len(f.get('pts', [])) > 2:
            p.append(f'<path d="{H.hat(f["pts"])}Z" fill="{DENIZ}" opacity="0.95"/>')
    for f in H.ogeler('river'):
        if len(f.get('pts', [])) < 2:
            continue
        g = {'river': '1.8', 'canal': '1.2'}.get(f.get('sub'), '1')
        ek = ' stroke-linecap="round" opacity=".9"' if f.get('sub') != 'canal' else ' opacity=".7"'
        p.append(f'<path d="{H.hat(f["pts"])}" fill="none" stroke="#185FA5" stroke-width="{g}"{ek}/>')
    if panel == 3:
        yollar = [f for f in H.ogeler('road') if len(f.get('pts', [])) > 1]
        for f in yollar:  # beyaz kenar
            ana = f.get('sub') in ('motorway', 'trunk', 'primary')
            p.append(f'<path d="{H.hat(f["pts"])}" fill="none" stroke="#FFFDF7" stroke-width="{"3.6" if ana else "2.4"}" stroke-linecap="round" stroke-linejoin="round"/>')
        for f in yollar:
            ana = f.get('sub') in ('motorway', 'trunk', 'primary')
            p.append(f'<path d="{H.hat(f["pts"])}" fill="none" stroke="#8C8C88" stroke-width="{"2.2" if ana else "1"}" stroke-linecap="round" stroke-linejoin="round"/>')
    if panel == 2:
        p.append('<circle cx="170.0" cy="130.0" r="26.5" fill="#B5532F" opacity=".18"/>')
    p.append('</g>')
    etiket = []  # (x, y) dolu etiket konumları
    def bos(x, y, gen=60):
        return all(abs(x - a) > (gen + b) / 2 or abs(y - c) > 13 for a, c, b in etiket) and abs(y - 102.5) > 12 or abs(x - 170) > 70
    def yaz(x, y, t, boy='10', kal='500', renk='#4A3B26'):
        w = len(t) * float(boy) * 0.56
        x = min(max(x, 10 + w / 2), 330 - w / 2)
        etiket.append((x, y, len(t) * 6))
        return (f'<text x="{f1(x)}" y="{f1(y)}" text-anchor="middle" font-size="{boy}" font-weight="{kal}" fill="{renk}" '
                f'stroke="#FFFDF7" stroke-width="3" paint-order="stroke" font-family="inherit">{e(t)}</text>')
    if panel == 1:
        tepeler = []
        for f in H.ogeler('peak'):
            x, y = H.xy(*f['pt'])
            if not H.ici(x, y, 14) or math.hypot(x - 170, y - 130) < 30:
                continue
            try:
                ele = int(float(str(f.get('ele') or '').replace(',', '.').split()[0]))
            except (ValueError, IndexError):
                ele = None
            tepeler.append((ele or 0, x, y, (f.get('name_tr') if L == 'tr' else None) or f['name'], ele))
        for _, x, y, ad_, ele in sorted(tepeler, reverse=True)[:3]:
            t = f'{ad_} {ele} m' if ele else ad_
            if not bos(x, y - 13, len(t) * 6):
                continue
            p.append(f'<path d="M{f1(x - 6)} {f1(y + 5)}L{f1(x)} {f1(y - 5)}L{f1(x + 6)} {f1(y + 5)}Z" fill="#6E5A3E"/>')
            p.append(yaz(x, y - 8, t))
        adli = {}
        for f in H.ogeler('river'):
            if f.get('name') and len(f.get('pts', [])) > 2:
                adli.setdefault(f['name'], []).extend(f['pts'])
        for ad_, pts in list(adli.items())[:3]:
            ic = [H.xy(a, b) for a, b in pts]
            ic = [q for q in ic if H.ici(*q, pay=30)]
            if not ic:
                continue
            x, y = ic[len(ic) // 2]
            if bos(x, y - 6, len(ad_) * 6):
                p.append(yaz(x, y - 6, ad_, kal='600', renk='#185FA5'))
    if panel == 2:
        zz, X, Yk = H.zz, H.X, H.Y
        ins = (X[None, :] > 30) & (X[None, :] < 310) & (Yk[:, None] > 30) & (Yk[:, None] < 230)
        if H.hi - H.lo > 80:
            zt = np.where(ins, zz, -1e9); r, c = np.unravel_index(np.argmax(zt), zt.shape)
            x, y = float(X[c]), float(Yk[r])
            p.append(f'<path d="M{f1(x - 9)} {f1(y + 7.5)}L{f1(x)} {f1(y - 7.5)}L{f1(x + 9)} {f1(y + 7.5)}Z" fill="#7A5C3A" stroke="#fff" stroke-width="1.5"/>')
            ty = y + 24.5 if y < 200 else y - 14
            p.append(yaz(x, ty, Y['tepe'], '11', '700', '#5A3F22'))
        su = None; su_et = None
        for f in [r for r in H.ogeler('river') if r.get('sub') != 'stream'] + H.ogeler('water') + H.ogeler('coast'):
            for a, b in f.get('pts', []):
                x, y = H.xy(a, b)
                if H.ici(x, y, 20):
                    dd = math.hypot(x - 170, y - 130)
                    if 30 < dd < 110 and (su is None or dd < su[0]):
                        su = (dd, x, y, f['k'])
        if su:
            _, x, y, kk = su
            p.append(f'<circle cx="{f1(x)}" cy="{f1(y)}" r="7" fill="#185FA5" stroke="#fff" stroke-width="1.5"/>')
            ty = y + 30.5 if y < 200 else y - 14
            su_et = (x + (20 if x < 290 else -20), ty)
            p.append(yaz(su_et[0], ty, Y['kiyi'] if kk == 'coast' else Y['su'], '11', '700', '#185FA5'))
        gy = np.hypot(*np.gradient(zz))
        dus = np.where(ins & (zz > 0.5) & (zz < H.lo + (H.hi - H.lo) * 0.3 + 1), gy, 1e9)
        if dus.min() < 1e8 and (H.hi - H.lo < 80 or dus.min() < (H.hi - H.lo) / 60):
            r, c = np.unravel_index(np.argmin(dus + np.hypot(X[None, :] - 170, Yk[:, None] - 130) * 0.02), dus.shape)
            x, y = float(X[c]), float(Yk[r])
            if math.hypot(x - 170, y - 130) < 40:
                x, y = 200.0, 175.0
            p.append(f'<path d="M{f1(x - 8)} {f1(y)}V{f1(y - 8)}M{f1(x)} {f1(y)}V{f1(y - 11)}M{f1(x + 8)} {f1(y)}V{f1(y - 8)}" stroke="#4E7A2A" stroke-width="2.4" stroke-linecap="round"/>')
            ox, oy = (x + 35 if x < 280 else x - 35), (y - 12 if y > 40 else y + 20)
            if su_et and abs(su_et[0] - ox) < 60 and abs(su_et[1] - oy) < 16:
                oy = y + 20 if oy < y else y - 12
                if abs(su_et[1] - oy) < 16:
                    oy = su_et[1] + 16
            p.append(yaz(ox, oy, Y['ova'], '11', '700', '#3D6B1F'))
    if panel == 3:
        yer = []
        for f in H.ogeler('place'):
            x, y = H.xy(*f['pt'])
            if H.ici(x, y, 12) and math.hypot(x - 170, y - 130) > 22:
                rank = {'city': 0, 'town': 1, 'village': 2}.get(f.get('sub'), 3)
                yer.append((rank, math.hypot(x - 170, y - 130), x, y, (f.get('name_tr') if L == 'tr' else None) or f['name']))
        for _, _, x, y, ad_ in sorted(yer)[:5]:
            if not bos(x, y - 3.5, len(ad_) * 6):
                continue
            p.append(f'<rect x="{f1(x - 3.5)}" y="{f1(y - 3.5)}" width="7" height="7" fill="#3B3B38" stroke="#fff" stroke-width="1.2"/>')
            tx = x if x < 300 else x - 27.6
            p.append(yaz(tx, y - 7, ad_, '10.5', '500', '#3B3B38'))
    merkez = Y['oren'] if panel == 3 and tur in (None, 'Ören Yeri') else ad
    p.append('<circle cx="170.0" cy="130.0" r="7" fill="#B5532F" stroke="#fff" stroke-width="2"/>')
    p.append(f'<text x="170.0" y="102.5" text-anchor="middle" font-size="12.5" font-weight="700" fill="#2C2C2A" stroke="#FFFDF7" stroke-width="3" paint-order="stroke" font-family="inherit">{e(merkez)}</text>')
    if panel == 1:
        p.append(f'<text x="326" y="20" text-anchor="end" font-size="10" font-weight="400" fill="#4A3B26" font-family="inherit">{int(round(H.lo))}–{int(round(H.hi))} m</text>')
    olc = 332 / ((H.e - H.w) * 111.0 * math.cos(math.radians(H.lat0))) * 2
    x0 = 322 - olc
    p.append(f'<path d="M{f1(x0)} 244H322" stroke="#2C2C2A" stroke-width="2"/><path d="M{f1(x0)} 240V246M322 240V246" stroke="#2C2C2A" stroke-width="1.4"/>'
             f'<text x="{f1((x0 + 322) / 2)}" y="238" text-anchor="middle" font-size="10" fill="#2C2C2A" stroke="#FFFDF7" stroke-width="3" paint-order="stroke" font-family="inherit">{Y["km"]}</text>')
    p.append(f'<path d="M22 34L28 18L34 34L28 29Z" fill="#2C2C2A"/><text x="28" y="46" text-anchor="middle" font-size="10" font-weight="700" fill="#2C2C2A" font-family="inherit">{Y["K"]}</text>')
    p.append(f'<text x="170" y="282" text-anchor="middle" font-size="15" font-weight="600" fill="#2C2C2A" font-family="inherit">{e(Y["t" + str(panel)])}</text></svg>')
    return ''.join(p)


def cizimler(cog, sid, ad, L, tur=None):
    """Üç çizim, art arda (zgrid içeriği)."""
    H = Harita(cog)
    temel = H.kusaklar()
    return ''.join(svg_panel(H, sid, ad, L, i, temel, tur) for i in (1, 2, 3))
