"""rotalar/planla.html (8 dil) sayfasını rotalar/index.html şablonundan üretir; rotalar/index.html'e bağlantı kartı ekler."""
import html, json, re, os
KOK = '/home/claude/kulturvarliklari'
DILLER = ['tr', 'en', 'de', 'es', 'ar', 'zh', 'hi', 'ja']
SITE = 'https://kulturvarliklari.com.tr/'

S = {
 'tr': dict(bas='Günübirlik rota planlayıcı', ac='Bir başlangıç noktası seçin; yakındaki müze ve ören yerlerinden zamanınıza göre sıralı bir günlük rota hazırlayalım.',
   l_bas='Nereden başlıyorsunuz?', ph='Yer ya da il adı yazın (ör. Efes, Safranbolu)', konum='📍 Konumumu kullan', l_mod='Nasıl gezeceksiniz?', yaya='Yürüyerek', arac='Araçla',
   l_gun='Ne kadar vaktiniz var?', yarim='Yarım gün (~4 saat)', tam='Tam gün (~7,5 saat)', uzun='Uzun gün (~10 saat)', l_tur='Neleri görmek istersiniz?',
   muze='Müzeler', oren='Ören yerleri', kale='Kale ve tarihi yapılar', dini='Tarihi camiler ve kiliseler', doga='Doğa', olustur='Rotayı oluştur', kart='Kendi rotanı oluştur',
   kart_p='Başlangıç noktanı seç, yakındaki yerlerden günlük sıralı rota ve yol tarifi al.',
   i=dict(konumum='Konumum', konum_yok='Konumunuz alınamadı. Bir yer ya da il adı yazın.', once_bas='Önce bir başlangıç noktası seçin.',
     bos='Bu ayarlarla yakında uygun yer bulunamadı. Araçla gezmeyi ya da daha fazla tür seçmeyi deneyin.', durak='durak', toplam='toplam', saat='saat', bitis='bitiş',
     dk='dk', ziyaret='gezi', yol_tarifi='Google Haritalar’da yol tarifi', paylas='Rotayı paylaş', yazdir='Yazdır', kopyalandi='Bağlantı kopyalandı',
     uyari='Saatler 09:00 başlangıcına göre yaklaşıktır; yol süreleri kuş uçuşu mesafeden tahmin edilir. Gitmeden önce açılış saatlerini ve yol durumunu kontrol edin.')),
 'en': dict(bas='Day trip planner', ac='Pick a starting point and we will build an ordered one-day route through nearby museums and archaeological sites to fit your time.',
   l_bas='Where are you starting from?', ph='Type a place or province (e.g. Ephesus, Safranbolu)', konum='📍 Use my location', l_mod='How will you get around?', yaya='On foot', arac='By car',
   l_gun='How much time do you have?', yarim='Half day (~4 hours)', tam='Full day (~7.5 hours)', uzun='Long day (~10 hours)', l_tur='What would you like to see?',
   muze='Museums', oren='Archaeological sites', kale='Castles & historic buildings', dini='Historic mosques & churches', doga='Nature', olustur='Build my route', kart='Plan your own day trip',
   kart_p='Choose a starting point and get an ordered one-day route with directions.',
   i=dict(konumum='My location', konum_yok='We could not get your location. Type a place or province instead.', once_bas='Choose a starting point first.',
     bos='No suitable places were found nearby with these settings. Try travelling by car or choosing more types.', durak='stops', toplam='total', saat='hours', bitis='finish',
     dk='min', ziyaret='visit', yol_tarifi='Directions in Google Maps', paylas='Share route', yazdir='Print', kopyalandi='Link copied',
     uyari='Times are approximate from a 09:00 start; travel times are estimated from straight-line distance. Check opening hours and road conditions before you go.')),
 'de': dict(bas='Tagesausflug-Planer', ac='Wählen Sie einen Startpunkt, und wir stellen eine geordnete Tagesroute durch nahe Museen und Ausgrabungsstätten zusammen, passend zu Ihrer Zeit.',
   l_bas='Wo starten Sie?', ph='Ort oder Provinz eingeben (z. B. Ephesos, Safranbolu)', konum='📍 Meinen Standort verwenden', l_mod='Wie sind Sie unterwegs?', yaya='Zu Fuß', arac='Mit dem Auto',
   l_gun='Wie viel Zeit haben Sie?', yarim='Halber Tag (~4 Std.)', tam='Ganzer Tag (~7,5 Std.)', uzun='Langer Tag (~10 Std.)', l_tur='Was möchten Sie sehen?',
   muze='Museen', oren='Ausgrabungsstätten', kale='Burgen & historische Bauten', dini='Historische Moscheen & Kirchen', doga='Natur', olustur='Route erstellen', kart='Eigene Tagesroute planen',
   kart_p='Startpunkt wählen und eine geordnete Tagesroute mit Wegbeschreibung erhalten.',
   i=dict(konumum='Mein Standort', konum_yok='Ihr Standort konnte nicht ermittelt werden. Geben Sie einen Ort oder eine Provinz ein.', once_bas='Wählen Sie zuerst einen Startpunkt.',
     bos='Mit diesen Einstellungen wurden in der Nähe keine passenden Orte gefunden. Versuchen Sie es mit dem Auto oder mit mehr Kategorien.', durak='Stationen', toplam='insgesamt', saat='Std.', bitis='Ende',
     dk='Min.', ziyaret='Besuch', yol_tarifi='Route in Google Maps', paylas='Route teilen', yazdir='Drucken', kopyalandi='Link kopiert',
     uyari='Zeiten sind ungefähr ab 9:00 Uhr; Fahrzeiten werden aus der Luftlinie geschätzt. Prüfen Sie vorher Öffnungszeiten und Straßenzustand.')),
 'es': dict(bas='Planificador de excursiones de un día', ac='Elija un punto de partida y le prepararemos una ruta de un día ordenada por museos y yacimientos cercanos, según su tiempo.',
   l_bas='¿Desde dónde sale?', ph='Escriba un lugar o provincia (p. ej. Éfeso, Safranbolu)', konum='📍 Usar mi ubicación', l_mod='¿Cómo se desplazará?', yaya='A pie', arac='En coche',
   l_gun='¿Cuánto tiempo tiene?', yarim='Medio día (~4 h)', tam='Día completo (~7,5 h)', uzun='Día largo (~10 h)', l_tur='¿Qué le gustaría ver?',
   muze='Museos', oren='Yacimientos', kale='Castillos y edificios históricos', dini='Mezquitas e iglesias históricas', doga='Naturaleza', olustur='Crear mi ruta', kart='Planifique su excursión',
   kart_p='Elija un punto de partida y obtenga una ruta de un día ordenada con indicaciones.',
   i=dict(konumum='Mi ubicación', konum_yok='No se pudo obtener su ubicación. Escriba un lugar o una provincia.', once_bas='Elija primero un punto de partida.',
     bos='No se encontraron lugares adecuados cerca con estos ajustes. Pruebe en coche o elija más tipos.', durak='paradas', toplam='total', saat='h', bitis='fin',
     dk='min', ziyaret='visita', yol_tarifi='Cómo llegar en Google Maps', paylas='Compartir ruta', yazdir='Imprimir', kopyalandi='Enlace copiado',
     uyari='Los horarios son aproximados desde las 9:00; los trayectos se estiman por distancia en línea recta. Compruebe horarios y estado de las carreteras antes de ir.')),
 'ar': dict(bas='مخطط رحلة اليوم الواحد', ac='اختر نقطة انطلاق وسنعدّ لك مساراً ليوم واحد مرتباً بين المتاحف والمواقع الأثرية القريبة بحسب وقتك.',
   l_bas='من أين تنطلق؟', ph='اكتب اسم مكان أو ولاية (مثل أفسس، سفرانبولو)', konum='📍 استخدم موقعي', l_mod='كيف ستتنقل؟', yaya='سيراً على الأقدام', arac='بالسيارة',
   l_gun='كم لديك من الوقت؟', yarim='نصف يوم (~4 ساعات)', tam='يوم كامل (~7.5 ساعات)', uzun='يوم طويل (~10 ساعات)', l_tur='ماذا تريد أن ترى؟',
   muze='المتاحف', oren='المواقع الأثرية', kale='القلاع والمباني التاريخية', dini='المساجد والكنائس التاريخية', doga='الطبيعة', olustur='أنشئ مساري', kart='خطط رحلتك ليوم واحد',
   kart_p='اختر نقطة انطلاق واحصل على مسار يوم واحد مرتب مع الاتجاهات.',
   i=dict(konumum='موقعي', konum_yok='تعذّر تحديد موقعك. اكتب اسم مكان أو ولاية.', once_bas='اختر نقطة انطلاق أولاً.',
     bos='لم يُعثر على أماكن مناسبة قريبة بهذه الإعدادات. جرّب التنقل بالسيارة أو اختيار أنواع أكثر.', durak='محطات', toplam='المجموع', saat='ساعة', bitis='الانتهاء',
     dk='د', ziyaret='زيارة', yol_tarifi='الاتجاهات في خرائط Google', paylas='مشاركة المسار', yazdir='طباعة', kopyalandi='تم نسخ الرابط',
     uyari='الأوقات تقريبية بدءاً من الساعة 9:00، وأوقات الطريق مقدّرة من المسافة المستقيمة. تحقّق من مواعيد الفتح وحالة الطرق قبل الذهاب.')),
 'zh': dict(bas='一日游路线规划', ac='选择一个出发点，我们会根据您的时间，把附近的博物馆和考古遗址排成一条有序的一日路线。',
   l_bas='从哪里出发？', ph='输入地点或省份（如以弗所、番红花城）', konum='📍 使用我的位置', l_mod='如何出行？', yaya='步行', arac='驾车',
   l_gun='您有多少时间？', yarim='半天（约4小时）', tam='全天（约7.5小时）', uzun='长日（约10小时）', l_tur='想看什么？',
   muze='博物馆', oren='考古遗址', kale='城堡与历史建筑', dini='历史清真寺与教堂', doga='自然', olustur='生成路线', kart='规划您的一日游',
   kart_p='选择出发点，获取带导航的有序一日路线。',
   i=dict(konumum='我的位置', konum_yok='无法获取您的位置，请输入地点或省份。', once_bas='请先选择出发点。',
     bos='按当前设置在附近没有找到合适的地点。可尝试驾车或选择更多类型。', durak='站', toplam='共', saat='小时', bitis='结束',
     dk='分钟', ziyaret='参观', yol_tarifi='在 Google 地图中导航', paylas='分享路线', yazdir='打印', kopyalandi='链接已复制',
     uyari='时间以9:00出发估算，路程时间按直线距离推算。出发前请查看开放时间和路况。')),
 'hi': dict(bas='एक-दिवसीय यात्रा योजनाकार', ac='एक शुरुआती स्थान चुनें; हम आपके समय के अनुसार पास के संग्रहालयों और पुरातात्विक स्थलों का एक क्रमबद्ध एक-दिन का मार्ग बनाएँगे।',
   l_bas='आप कहाँ से शुरू कर रहे हैं?', ph='स्थान या प्रांत लिखें (जैसे इफ़िसुस, सफ़रानबोलू)', konum='📍 मेरा स्थान इस्तेमाल करें', l_mod='आप कैसे घूमेंगे?', yaya='पैदल', arac='कार से',
   l_gun='आपके पास कितना समय है?', yarim='आधा दिन (~4 घंटे)', tam='पूरा दिन (~7.5 घंटे)', uzun='लंबा दिन (~10 घंटे)', l_tur='आप क्या देखना चाहेंगे?',
   muze='संग्रहालय', oren='पुरातात्विक स्थल', kale='क़िले और ऐतिहासिक इमारतें', dini='ऐतिहासिक मस्जिदें और गिरजाघर', doga='प्रकृति', olustur='मेरा मार्ग बनाएँ', kart='अपनी एक-दिवसीय यात्रा बनाएँ',
   kart_p='शुरुआती स्थान चुनें और दिशा-निर्देशों के साथ क्रमबद्ध एक-दिन का मार्ग पाएँ।',
   i=dict(konumum='मेरा स्थान', konum_yok='आपका स्थान नहीं मिल सका। कोई स्थान या प्रांत लिखें।', once_bas='पहले शुरुआती स्थान चुनें।',
     bos='इन सेटिंग्स के साथ पास में उपयुक्त स्थान नहीं मिले। कार से या अधिक प्रकार चुनकर देखें।', durak='पड़ाव', toplam='कुल', saat='घंटे', bitis='समाप्ति',
     dk='मिनट', ziyaret='भ्रमण', yol_tarifi='Google मैप्स में दिशा-निर्देश', paylas='मार्ग साझा करें', yazdir='प्रिंट करें', kopyalandi='लिंक कॉपी हुआ',
     uyari='समय 9:00 बजे शुरुआत के हिसाब से अनुमानित हैं; यात्रा समय सीधी दूरी से आँका गया है। जाने से पहले खुलने का समय और सड़क की स्थिति जाँच लें।')),
 'ja': dict(bas='日帰りルートプランナー', ac='出発地を選ぶと、近くの博物館や遺跡を時間に合わせて順番に回る日帰りルートを作成します。',
   l_bas='どこから出発しますか？', ph='場所や県名を入力（例：エフェソス、サフランボル）', konum='📍 現在地を使う', l_mod='移動手段は？', yaya='徒歩', arac='車',
   l_gun='時間はどのくらいありますか？', yarim='半日（約4時間）', tam='1日（約7.5時間）', uzun='長めの1日（約10時間）', l_tur='何を見たいですか？',
   muze='博物館', oren='遺跡', kale='城と歴史的建造物', dini='歴史的なモスクと教会', doga='自然', olustur='ルートを作成', kart='日帰りルートを作る',
   kart_p='出発地を選んで、道順付きの日帰りルートを作成。',
   i=dict(konumum='現在地', konum_yok='現在地を取得できませんでした。場所や県名を入力してください。', once_bas='まず出発地を選んでください。',
     bos='この条件では近くに適した場所が見つかりませんでした。車での移動や種類を増やして試してください。', durak='か所', toplam='合計', saat='時間', bitis='終了',
     dk='分', ziyaret='見学', yol_tarifi='Google マップで道順', paylas='ルートを共有', yazdir='印刷', kopyalandi='リンクをコピーしました',
     uyari='時刻は9:00出発の目安です。移動時間は直線距離から推定しています。出発前に開館時間と道路状況をご確認ください。')),
}

CSS = """<style>.rpf{display:grid;gap:18px;background:var(--paper,#fffaf2);border:1px solid #e6dccb;border-radius:16px;padding:22px;margin:0 0 22px}
.rpf label.l,.rpf legend{font-weight:700;font-size:14px;margin-bottom:6px;display:block}.rpf fieldset{border:0;padding:0;margin:0}
.rpb{display:flex;gap:8px;flex-wrap:wrap}.rpb input[type=search]{flex:1 1 260px;padding:11px 14px;border:1px solid #cfc3b0;border-radius:12px;font:inherit}
#rponeri{display:flex;flex-direction:column;gap:2px;margin-top:4px}#rponeri button{text-align:start;background:#fff;border:1px solid #e6dccb;border-radius:10px;padding:8px 12px;cursor:pointer;font:inherit}
#rponeri button:hover{background:#f6efe3}#rponeri small{opacity:.65}
.rpc{display:flex;gap:8px;flex-wrap:wrap}.rpc label{display:inline-flex;gap:6px;align-items:center;border:1px solid #cfc3b0;border-radius:999px;padding:7px 12px;cursor:pointer;font-size:14px;background:#fff}
.rpc input{accent-color:#b5532f}#rpmap{height:380px;border-radius:16px;margin:0 0 18px}
.rpozet{font-size:15px;margin:0 0 10px}.rpol{list-style:none;padding:0;margin:0 0 14px}.rpyol{font-size:13px;opacity:.7;margin:4px 0 4px 40px}
.rpst{display:flex;gap:12px;align-items:flex-start;border:1px solid #e6dccb;border-radius:12px;padding:10px 12px;background:#fff}
.rpno{flex:none;width:28px;height:28px;border-radius:50%;background:#b5532f;color:#fff;display:flex;align-items:center;justify-content:center;font-weight:700}
.rpst time{font-weight:700;color:#8a3a1e;margin-inline-end:6px}.rpst small{display:block;opacity:.75;margin-top:2px}
#rpsonuc .actions{text-align:start}#rpsonuc .actions a,#rpsonuc .actions button{white-space:nowrap}
@media print{header,footer,.rpf,.hero,#rpmap,.actions{display:none!important}}</style>"""


def sayfa(L):
    pre = '' if L == 'tr' else L + '/'
    s = open(os.path.join(KOK, pre + 'rotalar/index.html'), encoding='utf-8').read()
    T = S[L]
    t_eski = re.search(r'<title>(.*?)</title>', s).group(1)
    eski_bas = t_eski.split(' | ')[0]
    yeni_t = f"{T['bas']} | Kültür Varlıkları"
    s = s.replace(f'<title>{t_eski}</title>', f'<title>{html.escape(yeni_t)}</title>')
    s = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + html.escape(yeni_t), s)
    s = re.sub(r'(<meta (?:name="description"|property="og:description") content=")[^"]*', lambda m: m.group(1) + html.escape(T['ac']), s)
    s = re.sub(r'(https://kulturvarliklari\.com\.tr/(?:[a-z]{2}/)?rotalar/)(")', r'\1planla.html\2', s)
    s = re.sub(r'(<a href="(?:\.\./)*(?:[a-z]{2}/)?rotalar/)(" hreflang)', r'\1planla.html\2', s)
    # hero
    s = re.sub(r'(<section class="hero sm"><div class="in"><div class="eyebrow">[^<]*</div><h1>)[^<]*(</h1><p>)[^<]*(</p>)',
               lambda m: m.group(1) + html.escape(T['bas']) + m.group(2) + html.escape(T['ac']) + m.group(3), s, count=1)
    root = '../' if L == 'tr' else '../../'
    rd = lambda k: html.escape(T[k])
    main = (f'<main id="icerik" class="wide"><form class="rpf" id="rpform" autocomplete="off">'
            f'<div><label class="l" for="rpbas">{rd("l_bas")}</label><div class="rpb"><input type="search" id="rpbas" placeholder="{rd("ph")}">'
            f'<button type="button" class="act" id="rpkonum">{rd("konum")}</button></div><div id="rponeri"></div></div>'
            f'<fieldset><legend>{rd("l_mod")}</legend><div class="rpc"><label><input type="radio" name="mod" value="arac" checked> 🚗 {rd("arac")}</label>'
            f'<label><input type="radio" name="mod" value="yaya"> 🚶 {rd("yaya")}</label></div></fieldset>'
            f'<fieldset><legend>{rd("l_gun")}</legend><div class="rpc"><label><input type="radio" name="gun" value="yarim"> {rd("yarim")}</label>'
            f'<label><input type="radio" name="gun" value="tam" checked> {rd("tam")}</label><label><input type="radio" name="gun" value="uzun"> {rd("uzun")}</label></div></fieldset>'
            f'<fieldset><legend>{rd("l_tur")}</legend><div class="rpc">' +
            ''.join(f'<label><input type="checkbox" name="tur" value="{k}"{" checked" if k in ("muze", "oren", "kale") else ""}> {rd(k)}</label>' for k in ('muze', 'oren', 'kale', 'dini', 'doga')) +
            f'</div></fieldset><p><button type="submit" class="btn">{rd("olustur")}</button></p></form>'
            f'<div id="rpmap" hidden></div><div id="rpsonuc" aria-live="polite"></div></main>')
    s = re.sub(r'<main id="icerik" class="wide">.*?</main>', lambda m: main, s, count=1, flags=re.S)
    s = s.replace('</head>', f'<link rel="stylesheet" href="{root}vendor/leaflet/leaflet.css">{CSS}</head>', 1)
    js = (f'<script>window.RP_I18N={json.dumps(T["i"], ensure_ascii=False)};</script><script src="{root}vendor/leaflet/leaflet.js" defer></script>'
          f'<script src="{root}rota-planla.js?v=20261214a" defer></script>')
    s = s.replace('</body>', js + '</body>', 1)
    open(os.path.join(KOK, pre + 'rotalar/planla.html'), 'w', encoding='utf-8').write(s)
    # rotalar/index.html kartı
    p = os.path.join(KOK, pre + 'rotalar/index.html'); ix = open(p, encoding='utf-8').read()
    if 'href="planla.html"' not in ix:
        kart = (f'<a class="rcard" href="planla.html" style="background:#16120f;color:#fff"><div style="font-size:54px;display:flex;align-items:center;justify-content:center;min-height:140px">🧭</div>'
                f'<div><h2>{rd("kart")}</h2><p>{rd("kart_p")}</p></div></a>')
        ix = ix.replace('<main id="icerik" class="wide"><div class="rgrid">', '<main id="icerik" class="wide"><div class="rgrid">' + kart, 1)
        open(p, 'w', encoding='utf-8').write(ix)


def site_haritasi():
    for L in DILLER:
        p = os.path.join(KOK, f'sitemap-{L}.xml'); s = open(p, encoding='utf-8').read()
        if 'rotalar/planla.html' in s:
            continue
        pre = '' if L == 'tr' else L + '/'
        m = re.search(r'<url><loc>https://kulturvarliklari\.com\.tr/' + re.escape(pre) + r'rotalar/</loc>.*?</url>', s, re.S)
        if not m:
            print('sitemap rotalar yok', L); continue
        u = re.sub(r'(rotalar/)(<|")', r'\1planla.html\2', m.group(0))
        s = s[:m.end()] + u + s[m.end():]
        open(p, 'w', encoding='utf-8').write(s)


if __name__ == '__main__':
    for L in DILLER:
        sayfa(L)
    site_haritasi()
    print('tamam')
