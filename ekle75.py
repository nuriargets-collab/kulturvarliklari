import sys, json
sys.path.insert(0, '/home/claude/kaynak'); sys.path.insert(0, '/home/claude/kaynak/lib'); sys.path.insert(0, '/home/claude/kaynak/g')
import g75
from guncelle import Ekle
K = []
for x in g75.K:
    x = dict(x); x['cog'] = json.load(open(f'/home/claude/kaynak/cog/{x["sid"]}.json')); K.append(x)
Ekle('/home/claude/kulturvarliklari', K).hepsi()
