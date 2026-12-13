import sys, re, difflib, json
sys.path.insert(0, '/home/claude/kaynak'); sys.path.insert(0, '/home/claude/kaynak/g')
from yer_ekle import Site, DILLER
import g71
S = Site('/home/claude/kulturvarliklari')
sid, ksid = sys.argv[1], sys.argv[2]
x = S.kayit(sid)
p = [q for q in g71.P if q['new'][0] == sid]
if p: x['zs'] = p[0]['z']
diller = sys.argv[3].split(',') if len(sys.argv) > 3 else DILLER
for L in diller:
    yeni = S.sayfa(x, L, ksid)
    eski = open(S.dosya(L, x['slug']), encoding='utf-8').read()
    # SVG ve yarışma seçenekleri karşılaştırma dışı
    def norm(s):
        s = re.sub(r'<svg class="zsvg".*?</svg>', '<svg/>', s, flags=re.S)
        s = re.sub(r'<div class="qopts">.*?</div>', '<div class="qopts"/>', s, flags=re.S)
        s = re.sub(r'<div class="qq" data-a="\d">', '<div class="qq">', s)
        return s
    a, b = norm(eski), norm(yeni)
    ta = re.findall(r'<[^>]+>|[^<]+', a); tb = re.findall(r'<[^>]+>|[^<]+', b)
    ops = [o for o in difflib.SequenceMatcher(None, ta, tb, autojunk=False).get_opcodes() if o[0] != 'equal']
    print(f'== {L}: {len(ops)} fark', len(a), len(b))
    for op, i1, i2, j1, j2 in ops[:12]:
        print('  ', op, 'CANLI=', repr(''.join(ta[i1:i2])[:200]), '\n      YENİ=', repr(''.join(tb[j1:j2])[:200]))
