import json, sys, os
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, '/home/claude/kaynak')
import ws_zaman as w
K = '/home/claude/kulturvarliklari'
T = json.load(open('/tmp/onar.json'))
bitti = set(open('/tmp/onar.bitti').read().split()) if os.path.exists('/tmp/onar.bitti') else set()
def is_(a):
    slug, L, f, r = a
    if f in bitti: return
    try:
        w.uret(K, slug, L, r)
        with open('/tmp/onar.bitti', 'a') as o: o.write(f + '\n')
    except Exception as e:
        print('HATA', f, e)
with ThreadPoolExecutor(3) as ex:
    list(ex.map(is_, T))
print('tamam', len(open('/tmp/onar.bitti').read().split()))
