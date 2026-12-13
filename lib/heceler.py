# Türkçe yumuşak tire (U+00AD) ekleyici — eski gen.py çıktısıyla birebir eşleşecek biçimde yeniden yazıldı.
import re
V = set("aeıioöuüâîûAEIİOÖUÜÂÎÛ")
SHY = "­"
def _bol(w, L=3, R=3):
    vs = [i for i, c in enumerate(w) if c in V]
    cuts = []
    for a, b in zip(vs, vs[1:]):
        k = b - a - 1                  # aradaki ünsüz sayısı
        cut = b if k == 0 else b - 1   # son ünsüzden önce böl
        cuts.append(cut)
    out, prev = [], 0
    for c in cuts:
        if c - 0 >= L and len(w) - c >= R and all(ch.isalpha() for ch in w[prev:c]):
            out.append(w[prev:c]); prev = c
    out.append(w[prev:])
    return SHY.join(out)
def hecele(t, MIN=8, L=3, R=3):
    def f(m):
        w = m.group(0)
        if len(w) < MIN: return w
        return _bol(w, L, R)
    return re.sub(r"[A-Za-zÇĞİÖŞÜçğıöşüÂÎÛâîû]+", f, t)
