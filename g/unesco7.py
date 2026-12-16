"""16 Ara 2026: 7 UNESCO bileşenine yıl + ortak kayıt adı (WHC kaynaklı), data.json u=1, derleme-unesco satırları (8 dil)."""
import re, json, html, os
os.chdir('/home/claude/kulturvarliklari')
LS = ['tr', 'en', 'de', 'es', 'ar', 'zh', 'hi', 'ja']
P = lambda L: '' if L == 'tr' else L + '/'
AD = {
 'ahsap': {'tr': "Orta Çağ Anadolu'sunun Ahşap Hipostil Camileri (5 cami, ortak kayıt)", 'en': 'Wooden Hypostyle Mosques of Medieval Anatolia (5 mosques, serial listing)',
   'de': 'Hölzerne Säulenhallenmoscheen des mittelalterlichen Anatolien (5 Moscheen, serielle Eintragung)', 'es': 'Mezquitas hipóstilas de madera de la Anatolia medieval (5 mezquitas, bien en serie)',
   'ar': 'جوامع ذات أعمدة خشبية من العصور الوسطى في الأناضول (5 جوامع، تسجيل متسلسل)', 'zh': '中世纪安纳托利亚的木柱式清真寺（5座，系列遗产）',
   'hi': 'मध्यकालीन अनातोलिया की लकड़ी के स्तंभों वाली मस्जिदें (5 मस्जिदें, क्रमिक सूचीकरण)', 'ja': '中世アナトリアの木造多柱式モスク（5件、シリアル登録）'},
 'sardes': {'tr': 'Sardes ve Bin Tepe Lidya Tümülüsleri (ortak kayıt)', 'en': 'Sardis and the Lydian Tumuli of Bin Tepe (joint listing)', 'de': 'Sardes und die lydischen Grabhügel von Bin Tepe (gemeinsame Eintragung)',
   'es': 'Sardis y los túmulos lidios de Bin Tepe (inscripción conjunta)', 'ar': 'سارديس والتلال الجنائزية الليدية في بين تبه (تسجيل مشترك)', 'zh': '萨迪斯与宾泰佩的吕底亚古墓群（联合列入）',
   'hi': 'सार्डिस और बिन तेपे के लिडियाई टीले (संयुक्त सूचीकरण)', 'ja': 'サルディスとビン・テペのリュディア墳墓群（共同登録）'},
 'letoon': {'tr': 'Ksanthos-Letoon (ortak kayıt)', 'en': 'Xanthos-Letoon (joint listing)', 'de': 'Xanthos-Letoon (gemeinsame Eintragung)', 'es': 'Janto-Letoon (inscripción conjunta)',
   'ar': 'كسانثوس-ليتون (تسجيل مشترك)', 'zh': '克桑索斯-莱顿（联合列入）', 'hi': 'ज़ैंथोस-लेटून (संयुक्त सूचीकरण)', 'ja': 'クサントス-レトーン（共同登録）'},
}
YER = {'sardes-orenyeri': ('sardes', 2025, 1731), 'fethiye-letoon-orenyeri': ('letoon', 1988, 484),
       **{s: ('ahsap', 2023, 1694) for s in ['mahmut-bey-camii', 'aslanhane-camii-ahi-serafettin', 'esrefoglu-camii', 'afyonkarahisar-ulu-camii', 'sivrihisar-ulu-camii']}}
data = json.load(open('data.json', encoding='utf-8')); D = {d['slug']: d for d in data}
for sl in YER: D[sl]['u'] = 1
open('data.json', 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
rows = {L: '' for L in LS}
for sl, (k, yil, wid) in YER.items():
    for L in LS:
        f = f'{P(L)}yer/{sl}.html'; t = open(f, encoding='utf-8').read()
        if '<b>UNESCO</b>' not in t:
            fact = f'<span class="fact"><b>UNESCO</b> {yil} · <a href="https://whc.unesco.org/en/list/{wid}" target="_blank" rel="noopener">{html.escape(AD[k][L], quote=False)}</a></span>'
            t, n = re.subn(r'(<div class="facts">(?:<span class="fact">.*?</span>){4})</div>', lambda m: m.group(1) + fact + '</div>', t, count=1)
            assert n == 1, f
            open(f, 'w', encoding='utf-8').write(t)
        fs = re.findall(r'<span class="fact"><b>[^<]*</b> (.*?)</span>', re.search(r'<div class="facts">.*?</div>', t).group(0))
        ilce = re.sub(r'<[^>]+>', '', fs[0]).split(',')[0].strip()
        city = D[sl]['city'] if L == 'tr' else D[sl]['c'].get(L, D[sl]['city'])
        donem = fs[3]
        m = re.search(r'window\.KV_TEXT=\{"' + L + r'": "(.*?)"\}', t)
        txt = json.loads('"' + m.group(1) + '"') if m else ''
        s1 = re.match(r'(.+?[.!?。।])(\s|$)', txt); s1 = s1.group(1) if s1 else txt
        if len(s1) > 150: s1 = s1[:148].rsplit(' ', 1)[0] + '…'
        ad = D[sl]['name'] if L == 'tr' else D[sl]['n'].get(L, D[sl]['name'])
        rows[L] += f'<tr><td><a href="yer/{sl}.html"><b>{html.escape(ad, quote=False)}</b></a></td><td>{html.escape(city)} / {html.escape(ilce)}</td><td>{donem} · UNESCO {yil}</td><td>{html.escape(s1)}</td></tr>'
for L in LS:
    f = f'{P(L)}derleme-unesco.html'; t = open(f, encoding='utf-8').read()
    if 'yer/sardes-orenyeri.html' in t: continue
    i = t.index('</tbody>', t.index('derleme') if False else t.index('<tbody>')); t = t[:i] + rows[L] + t[i:]
    n = t.count('<tr><td><a href="yer/')
    open(f, 'w', encoding='utf-8').write(t); print(L, 'satır', n)
