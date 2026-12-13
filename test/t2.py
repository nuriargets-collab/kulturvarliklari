import sys, re, difflib, random
sys.path.insert(0, '/home/claude/kaynak')
from yer_ekle import Site, DILLER
S = Site('/home/claude/kulturvarliklari')
def norm(s):
    s = re.sub(r'<section class="box zbox".*?</section>', '<zbox/>', s, flags=re.S)
    s = re.sub(r'<div class="qopts">.*?</div>', '<div class="qopts"/>', s, flags=re.S)
    s = re.sub(r'<div class="qq" data-a="\d">', '<div class="qq">', s)
    return s
sids = sys.argv[1:] or random.Random(5).sample([x['sid'] for x in S.data], 8)
for sid in sids:
    x = S.kayit(sid); k = S.kalip_sec(x)
    top = 0; ornek = []
    for L in DILLER:
        try:
            yeni = S.sayfa(x, L, k)
        except Exception as e:
            print(sid, L, 'HATA', e); continue
        a, b = norm(open(S.dosya(L, x['slug']), encoding='utf-8').read()), norm(yeni)
        ta = re.findall(r'<[^>]+>|[^<]+', a); tb = re.findall(r'<[^>]+>|[^<]+', b)
        ops = [o for o in difflib.SequenceMatcher(None, ta, tb, autojunk=False).get_opcodes() if o[0] != 'equal']
        top += len(ops)
        for op, i1, i2, j1, j2 in ops[:3]:
            ornek.append(f'   {L} {op} CANLI={"".join(ta[i1:i2])[:160]!r}\n        YENİ={"".join(tb[j1:j2])[:160]!r}')
    print(f'{sid} ({x["type"]}/{x["sub"]}, img={bool(x.get("img"))}, {x["region"]}) kalıp={k}: {top} fark')
    print('\n'.join(ornek[:6]))
