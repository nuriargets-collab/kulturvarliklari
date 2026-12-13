import sys, json, copy
sys.path.insert(0, '/home/claude/kaynak'); sys.path.insert(0, '/home/claude/kaynak/lib'); sys.path.insert(0, '/home/claude/kaynak/g')
import g71
from guncelle import Ekle
K = '/home/claude/kulturvarliklari'
d = {x['sid']: x for x in json.load(open(K + '/data.json'))}
p = [q for q in g71.P if q['new'][0] == 'Y1566'][0]
t = p['t']
src = d['Y1566']
x = dict(sid='Y9999', slug='deneme-yeri-konuralp', name='Deneme Camii (Konuralp)', city=src['city'], region=src['region'], type=src['type'], sub=src['sub'],
         lat=src['lat'] + 0.004, lng=src['lng'] + 0.003, img=None, n={L: 'Deneme ' + v for L, v in src['n'].items()},
         konum='Merkez (Konuralp)', donem='Erken Osmanlı (14. yüzyıl)', kod='ACIK',
         texts={'tr': t['tr'], 'en': t['en'], 'de': t['de'], 'es': t['es'][1], 'ar': t['ar'][1], 'zh': t['zh'][1], 'hi': t['hi'][1], 'ja': t['ja'][1]},
         zs=p['z'], cog=json.load(open('/tmp/Y1566.json')) if False else None)
E=Ekle(K, [x]); E.hepsi()
