#!/usr/bin/env python3
# Grup boru hattı yardımcısı. Kullanım:
#  gp.py gc N        -> /home/claude/q{N}.json'dan geocode; /tmp/geo{N}.txt yazdırır
#  gp.py tara N [9]  -> /tmp/b{N}coords.json ile tara (9: metin araması, /home/claude/t{N}.json listesi); /tmp/cs{N}_SID.jpg
#  gp.py dlt N       -> /home/claude/pick{N}.json {sid:[kaynak 'a'|'b', i]} ; indir + kur + credits
import sys, json, subprocess, os, time
R = "nuriargets-collab/kulturvarliklari"; U = f"https://github.com/{R}.git"
def sh(c, **k): return subprocess.run(c, shell=True, text=True, capture_output=True, **k)
def wf(branch):
    sh(f"gh workflow run cografya.yml -R {R} --ref {branch}"); time.sleep(12)
    i = sh(f"gh run list -R {R} -b {branch} -L 1 --json databaseId -q '.[0].databaseId'").stdout.strip()
    while 'completed' not in sh(f"gh run view {i} -R {R} --json status -q .status").stdout: time.sleep(12)
    return sh(f"gh run view {i} -R {R} --json conclusion -q .conclusion").stdout.strip()
def newbranch(src, dst, d, setup):
    sh(f"rm -rf {d}; git clone -q --depth 1 -b {src} {U} {d}")
    setup(d)
    sh(f"cd {d} && (git checkout -q -b {dst} || git checkout -q {dst}) && git add -A && git commit -qm {dst} && git push -q -f origin {dst}")
def clone(b, d): sh(f"rm -rf {d}; git clone -q --depth 1 -b {b} {U} {d}")
cmd, N = sys.argv[1], int(sys.argv[2]); P = N - 1
if cmd == 'gc':
    def st(d):
        sh(f"sed -i 's/gorsel-veri-gc[0-9]*/gorsel-veri-gc{N}/; s/commit -qm gc[0-9]*/commit -qm gc{N}/' {d}/.github/workflows/cografya.yml")
        sh(f"cp /home/claude/q{N}.json {d}/q.json")
    newbranch(f"gorsel-gc{P}", f"gorsel-gc{N}", f"/tmp/gc{N}", st); print(wf(f"gorsel-gc{N}"))
    clone(f"gorsel-veri-gc{N}", f"/tmp/gc{N}o")
    g = json.load(open(f"/tmp/gc{N}o/out/geo.json"))
    for s, v in sorted(g.items()):
        print(s)
        for q, res in v['nom']:
            for r in res[:2]: print('   N', q, '->', r[0][:70], r[1], r[2])
        for w in v['wd']: print('   W', str(w)[:150])
elif cmd == 'tara':
    flag9 = len(sys.argv) > 3
    sys.path.insert(0, '/home/claude/kulturvarliklari/sitegen')
    def st(d):
        if flag9: L = json.load(open(f"/home/claude/t{N}.json"))
        else:
            c = json.load(open(f"/tmp/b{N}coords.json"))
            m = __import__(f"yeni_yerler{N}"); t = __import__(f"yeni_yerler{N}_metin").T
            L = [dict(sid=x[0], name=x[6], city=x[2], en=t[x[0]]['en_n'], lat=c[x[0]][0], lng=c[x[0]][1], flag=0,
                      qid=(c[x[0]][2] if c[x[0]][2] != '-' else ''), cat='') for x in m.NEW]
        json.dump(L, open(f"{d}/liste.json", 'w'), ensure_ascii=False)
    newbranch("gorsel-tara60", f"gorsel-tara{N}", f"/tmp/tara{N}", st); print(wf(f"gorsel-tara{N}"))
    tag = 'b' if flag9 else 'a'
    clone("gorsel-veri-tara0", f"/tmp/tara{N}{tag}")
    from PIL import Image, ImageDraw
    a = json.load(open(f"/tmp/tara{N}{tag}/aday0.json"))
    for s in sorted(a):
        c = a[s]['c']; ims = []
        for i, x in enumerate(c[:12]):
            try:
                im = Image.open(f"/tmp/tara{N}{tag}/t/{s}_{i}.jpg").convert('RGB'); im.thumbnail((300, 220)); ims.append((im, i, x))
            except Exception: pass
        print(s, len(c))
        if not ims: continue
        W = Image.new('RGB', (4 * 305, ((len(ims) + 3) // 4) * 240), 'white'); dr = ImageDraw.Draw(W)
        for k, (im, i, x) in enumerate(ims):
            X, Y = (k % 4) * 305, (k // 4) * 240; W.paste(im, (X, Y)); dr.text((X + 3, Y + 222), f"{i} {x['title'][5:48]}", fill='black')
        W.save(f"/tmp/cs{N}{tag}_{s}.jpg", quality=80)
elif cmd == 'dlt':
    pk = json.load(open(f"/home/claude/pick{N}.json")); L = {}; M = {}
    for s, (t, i) in pk.items():
        x = json.load(open(f"/tmp/tara{N}{t}/aday0.json"))[s]['c'][i]
        L[s] = x['title']; M[s] = dict(a=x['artist'], l=x['lic'], p=x['page']); print(s, x['title'][:60], x['lic'], x['artist'][:40])
    def st(d): json.dump(L, open(f"{d}/liste.json", 'w'), ensure_ascii=False)
    newbranch("gorsel-dlt60", f"gorsel-dlt{N}", f"/tmp/dlt{N}", st); print(wf(f"gorsel-dlt{N}"))
    clone("gorsel-veri-dlt", f"/tmp/dlt{N}o")
    from PIL import Image, ImageOps
    os.chdir('/home/claude/kulturvarliklari'); C = json.load(open('credits.json'))
    for s, m in M.items():
        im = Image.open(f"/tmp/dlt{N}o/full/{s}.jpg").convert('RGB')
        for d, sz in [('img', (640, 400)), ('img/md', (1280, 853)), ('img/hd', (1920, 1280))]:
            ImageOps.fit(im, sz, Image.LANCZOS).save(f"{d}/{s}.jpg", quality=82)
        C[s] = m
    json.dump(C, open('credits.json', 'w'), ensure_ascii=False); print('kuruldu', len(M))
