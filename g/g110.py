# 110. grup: Ağrı, Bingöl, Hakkari, Kars, Konya (GPT 2-3. tur; doğrulandı 15.12.2026). Konum: OSM/Nominatim, Wikipedia (Aygır); Hamur ve Ava Ore yaklaşık.
# Kaynaklar: Yeni Birlik/İHA, Kure, GoTürkiye, Timeturk (Hamur), TRT Haber/Kure (Çır), Yeniçağ/GoTürkiye (Ava Ore), CNN Türk/Milliyet (Kaval), Wikipedia/Haber7 (Aygır), The Konya News/Wikipedia (Vasada), NTV/TRT Haber/İstiklal (Zaman Müzesi).
def _n(en, de, es, ar, zh, hi, ja):
    return dict(en=en, de=de, es=es, ar=ar, zh=zh, hi=hi, ja=ja)

K = [
dict(
 sid='Y1721', slug='hamur-kumbeti', name='Hamur Kümbeti', city='Ağrı', region='Doğu Anadolu',
 type='Dini Yapı', sub='d_turbe', lat=39.60932, lng=42.99124, img=None, kod='ACIK',
 konum='Hamur ilçe merkezi girişi, mezarlık içi (konum yaklaşık)', donem='Osmanlı (19. yüzyıl başı)',
 n=_n('Hamur Tomb', 'Grabmal von Hamur', 'Mausoleo de Hamur', 'ضريح حامور', '哈穆尔陵墓', 'हामुर मक़बरा', 'ハムル廟'),
 texts=dict(
  tr="Hamur Kümbeti, Ağrı'nın Hamur ilçesinde, ilçe merkezinin girişinde vadiye hâkim bir noktada, eski bir mezarlığın ortasında yer alan Osmanlı dönemi anıt mezarıdır. Kaynaklarda 19. yüzyılın başına (1802 ya da 1812) tarihlenir ve İbrahim Paşa tarafından yaptırıldığı, giriş avlusundaki mezarın ise kardeşi Yusuf Bey'e ait olduğu belirtilir. Yaklaşık 11,50 x 4,70 metre ölçülerindeki dikdörtgen yapı, giriş avlusu ve asıl mezar odası olmak üzere iki bölümden oluşur; uzaktan büyük bir sandukayı andırır. Düzgün kesme taş ve bazalt kuşaklarla bezeli cepheleri, Doğubayazıt'taki İshak Paşa Sarayı ile malzeme ve üslup benzerliği gösterir. Kapsamlı bir restorasyonun ardından yeniden ziyarete açılmıştır. Ağrı–Van yolundan da görülebilir; haritadaki konum yaklaşıktır.",
  en="Hamur Tomb is an Ottoman-period monumental tomb standing in the middle of an old cemetery at a point overlooking the valley at the entrance to the town of Hamur, in Ağrı. Sources date it to the early 19th century (1802 or 1812) and say it was built by İbrahim Pasha, with the grave in the entrance courtyard belonging to his brother Yusuf Bey. The rectangular building, about 11.50 by 4.70 m, has two parts – an entrance courtyard and the main burial chamber – and from afar resembles a large sarcophagus. Its facades of fine ashlar with basalt bands share materials and style with the İshak Pasha Palace in Doğubayazıt. It reopened to visitors after a comprehensive restoration. It can also be seen from the Ağrı–Van road; the map location is approximate.",
  de="Osmanisches Grabmal (Anfang 19. Jh.) inmitten eines Friedhofs am Ortseingang von Hamur (Ağrı); sarkophagartiger Quaderbau mit Basaltbändern, stilistisch dem İshak-Pascha-Palast verwandt; restauriert. Lage ungefähr.",
  es="Mausoleo otomano (principios del s. XIX) en un cementerio a la entrada de Hamur (Ağrı); edificio de sillería con bandas de basalto en forma de sarcófago, afín al Palacio de İshak Pasha; restaurado. Ubicación aproximada.",
  ar="ضريح عثماني (مطلع القرن التاسع عشر) وسط مقبرة عند مدخل حامور (آغري)؛ بناء حجري على هيئة تابوت بأحزمة بازلتية يشبه قصر إسحاق باشا؛ مُرمَّم. الموقع تقريبي.",
  zh="阿勒省哈穆尔镇入口墓地中的奥斯曼陵墓（19世纪初），形似巨大石棺，饰玄武岩带，风格近似伊沙克帕夏宫；已修复开放。位置为近似。",
  hi="आग्री के हामुर नगर के प्रवेश पर क़ब्रिस्तान में उस्मानी मक़बरा (19वीं सदी की शुरुआत); ताबूत जैसा, बेसाल्ट पट्टियों वाला, इसहाक पाशा महल जैसी शैली; जीर्णोद्धार के बाद खुला। स्थान अनुमानित।",
  ja="アール県ハムルの町の入口、墓地の中に建つオスマン時代の廟（19世紀初頭）。石棺のような切石造で玄武岩の帯をもち、イスハク・パシャ宮殿と共通する様式。修復後公開。位置は概略。")),
dict(
 sid='Y1722', slug='cir-selalesi-bingol', name='Çır Şelalesi', city='Bingöl', region='Doğu Anadolu',
 type='Şelale', sub='Şelale', lat=39.04866, lng=40.66248, img=None, kod='DOGA',
 konum='Ilıcalar beldesi, Uzundere köyü (Deşt Yaylası)', donem='Doğal Alan',
 n=_n('Çır Waterfall', 'Çır-Wasserfall', 'Cascada de Çır', 'شلال تشير', '恰尔瀑布', 'चिर जलप्रपात', 'チュルの滝'),
 texts=dict(
  tr="Çır Şelalesi, Bingöl merkeze bağlı Ilıcalar beldesinin Uzundere köyü sınırlarında, Deşt Yaylası'nda bulunan yaklaşık 50 metre yüksekliğinde bir şelaledir. Adını Zazacada “yüksekten düşen su” anlamına gelen “çır” sözcüğünden alır. Bingöl merkezine yaklaşık 28, Ilıcalar'a 11 kilometre uzaklıktadır ve Ilıcalar üzerinden araçla ulaşılabilir. Karların eridiği ilkbaharda en gür hâline ulaşan şelale temmuz–ağustosta kurur, kışın ise donar; donduğunda buz tırmanışı yapılır. Kayalık ve mağaralı çevresi yırtıcı kuşlara ev sahipliği yaptığından kuş gözlemcileri ve fotoğrafçılar için de ilgi çekicidir. En iyi ziyaret zamanı nisan–haziran arasıdır; yağıştan sonra kayalıklarda dikkatli olun.",
  en="Çır Waterfall is a roughly 50 m waterfall on the Deşt plateau, within Uzundere village in the Ilıcalar township of central Bingöl. Its name comes from the Zaza word “çır”, meaning water falling from a height. It is about 28 km from Bingöl and 11 km from Ilıcalar, and can be reached by car via Ilıcalar. At its fullest in spring when the snow melts, it dries up in July–August and freezes in winter, when it is used for ice climbing. Its rocky, cave-dotted surroundings host birds of prey, attracting birdwatchers and photographers. The best time to visit is April to June; take care on the rocks after rain.",
  de="Rund 50 m hoher Wasserfall bei Uzundere (Ilıcalar), 28 km von Bingöl; im Frühjahr am stärksten, im Sommer trocken, im Winter gefroren (Eisklettern). Beste Zeit April–Juni.",
  es="Cascada de unos 50 m cerca de Uzundere (Ilıcalar), a 28 km de Bingöl; máxima en primavera, seca en verano y helada en invierno (escalada en hielo). Mejor de abril a junio.",
  ar="شلال بارتفاع نحو 50 م قرب أوزونديره (إيليجالار) على بعد 28 كم من بينغول؛ يبلغ ذروته في الربيع ويجف صيفًا ويتجمد شتاءً لتسلق الجليد. أفضل وقت أبريل–يونيو.",
  zh="宾格尔伊勒贾拉尔镇乌尊德雷村附近约50米高的瀑布，距市区28公里；春季水量最大，夏季干涸，冬季结冰可攀冰。最佳时节4–6月。",
  hi="बिंगोल के इलिजालार में उज़ुंदेरे गाँव के पास लगभग 50 मीटर ऊँचा जलप्रपात, शहर से 28 किमी; वसंत में सबसे भरा, गर्मी में सूखा, सर्दी में जमा (आइस क्लाइम्बिंग)। सर्वोत्तम समय अप्रैल–जून।",
  ja="ビンギョル県ウルジャラル町ウズンデレ村近くの高さ約50mの滝。市街から28km。春の雪解け期に最盛、夏は涸れ、冬は凍結しアイスクライミングに利用。見頃は4～6月。")),
dict(
 sid='Y1723', slug='ava-ore-selalesi', name='Ava Ore Şelalesi', city='Hakkari', region='Doğu Anadolu',
 type='Şelale', sub='Şelale', lat=37.50731, lng=43.72828, img=None, kod='DOGA',
 konum='Hakkari Merkez, Ağaçdibi köyü yakınları (konum yaklaşık)', donem='Doğal Alan',
 n=_n('Ava Ore Waterfall', 'Ava-Ore-Wasserfall', 'Cascada de Ava Ore', 'شلال آفا أوره', '阿瓦奥雷瀑布', 'आवा ओरे जलप्रपात', 'アヴァ・オレの滝'),
 texts=dict(
  tr="Ava Ore Şelalesi (Ore Şelalesi), Hakkari merkeze bağlı Ağaçdibi köyü yakınlarında, dağlık bir vadide bulunan bir şelaledir. Her mevsim farklı bir görünüm sunan şelale, özellikle karların eridiği ilkbahar ve yaz başında gürleşir; çevresi doğa yürüyüşü, kamp ve piknik için tercih edilir. Kültür ve Turizm Bakanlığı'nın tanıtım sitesi GoTürkiye'de Hakkari'nin doğal güzellikleri arasında yer alır. Bölgedeki doğa grupları Ore ve Kaval şelalelerini sıklıkla aynı gezide ziyaret eder. Haritadaki konum yaklaşıktır; yol ve arazi koşulları değişken olduğundan yerel rehberle gitmeniz ve kayalıklarda dikkatli olmanız önerilir.",
  en="Ava Ore Waterfall (Ore Waterfall) is in a mountain valley near Ağaçdibi village in central Hakkari. It looks different in every season and is at its fullest in spring and early summer when the snow melts; its surroundings are popular for hiking, camping and picnics. It is listed among Hakkari's natural attractions on GoTürkiye, the Ministry of Culture and Tourism's promotional site. Local outdoor groups often visit the Ore and Kaval waterfalls on the same trip. The map location is approximate; as road and terrain conditions vary, go with a local guide and take care on the rocks.",
  de="Wasserfall in einem Bergtal bei Ağaçdibi (Hakkari); zur Schneeschmelze am kräftigsten, beliebt zum Wandern und Zelten. Lage ungefähr; mit lokalem Führer besuchen.",
  es="Cascada en un valle de montaña cerca de Ağaçdibi (Hakkari); más caudalosa con el deshielo, popular para senderismo y acampada. Ubicación aproximada; mejor con guía local.",
  ar="شلال في وادٍ جبلي قرب قرية آغاجديبي (هكاري)؛ يزداد تدفقه مع ذوبان الثلوج ومقصد للمشي والتخييم. الموقع تقريبي ويُنصح بمرشد محلي.",
  zh="哈卡里市阿阿奇迪比村附近山谷中的瀑布，融雪季水量最大，适合徒步露营。位置为近似，建议请当地向导。",
  hi="हक्कारी के अआचदिबी गाँव के पास पहाड़ी घाटी में जलप्रपात; बर्फ़ पिघलने पर सबसे भरा, ट्रेकिंग और कैंपिंग के लिए लोकप्रिय। स्थान अनुमानित; स्थानीय गाइड के साथ जाएँ।",
  ja="ハッキャリ中心部アアチディビ村近くの山間の滝。雪解け期に水量が増し、ハイキングやキャンプに人気。位置は概略、地元ガイド同行推奨。")),
dict(
 sid='Y1724', slug='kaval-selalesi-hakkari', name='Kaval Şelalesi', city='Hakkari', region='Doğu Anadolu',
 type='Şelale', sub='Şelale', lat=37.52741, lng=43.49812, img=None, kod='DOGA',
 konum='Hakkari Merkez, Kaval köyü (Kato Dağı etekleri)', donem='Doğal Alan',
 n=_n('Kaval Waterfall', 'Kaval-Wasserfall', 'Cascada de Kaval', 'شلال كافال', '卡瓦尔瀑布', 'कावल जलप्रपात', 'カヴァルの滝'),
 texts=dict(
  tr="Kaval Şelalesi, Hakkari'nin yaklaşık 50 kilometre uzağında, Kato Dağı eteklerindeki Kaval köyü sınırlarında, Kaval Deresi üzerinde bulunan bir şelaledir. Uzun yıllar güvenlik nedeniyle ulaşılamayan bölge, son yıllarda doğaseverlerin yoğun ilgisini çekmeye başlamış ve yerel halk tarafından “saklı cennet” olarak anılır. Yüksekten dökülen şelalenin altındaki göletler yaz sıcaklarında serinlemek isteyen ziyaretçilerin uğrak noktasıdır; vadide doğa yürüyüşü, kamp ve kanyoning yapılır. Yakındaki Ore Şelalesi ile birlikte gezilebilir. Suyun soğuk ve akıntılı olduğu yerlerde boğulma vakaları yaşandığından yüzerken çok dikkatli olunmalı; ulaşım ve güvenlik durumu için önceden bilgi alınması önerilir.",
  en="Kaval Waterfall is on Kaval Creek in Kaval village, on the slopes of Mount Kato about 50 km from Hakkari. Long inaccessible for security reasons, the area has in recent years drawn growing numbers of nature lovers and is called a “hidden paradise” by locals. The pools beneath the falls are a favourite spot for cooling off in summer, and the valley is used for hiking, camping and canyoning. It can be combined with the nearby Ore Waterfall. Drownings have occurred where the water is cold and fast-flowing, so take great care when swimming, and check access and safety conditions in advance.",
  de="Wasserfall am Kaval-Bach am Fuß des Kato-Bergs, etwa 50 km von Hakkari; beliebt zum Baden, Wandern und Canyoning. Vorsicht beim Schwimmen; Zugang vorher erfragen.",
  es="Cascada en el arroyo Kaval, a los pies del monte Kato, a unos 50 km de Hakkari; popular para bañarse, caminar y barranquismo. Precaución al nadar; informarse antes sobre el acceso.",
  ar="شلال على جدول كافال عند سفح جبل كاتو على بعد نحو 50 كم من هكاري؛ مقصد للسباحة والمشي ورياضة الأودية. الحذر عند السباحة والاستعلام مسبقًا عن الوصول.",
  zh="哈卡里约50公里外卡托山麓卡瓦尔溪上的瀑布，适合戏水、徒步和溪降。游泳需格外小心，出行前了解通行情况。",
  hi="हक्कारी से लगभग 50 किमी दूर काटो पर्वत की तलहटी में कावल धारा पर जलप्रपात; तैराकी, ट्रेकिंग और कैन्यनिंग के लिए लोकप्रिय। तैरते समय सावधानी; पहुँच की जानकारी पहले लें।",
  ja="ハッキャリから約50km、カト山麓のカヴァル川にある滝。水遊び、ハイキング、キャニオニングに人気。遊泳は十分注意し、事前にアクセス状況を確認。")),
dict(
 sid='Y1725', slug='aygir-golu-kars', name='Aygır Gölü (Kars)', city='Kars', region='Doğu Anadolu',
 type='Göl', sub='Göl', lat=40.76358, lng=43.00668, img=None, kod='DOGA',
 konum='Susuz, Gölbaşı köyü (Kars–Göle yolu)', donem='Doğal Alan',
 n=_n('Lake Aygır (Kars)', 'Aygır-See (Kars)', 'Lago Aygır (Kars)', 'بحيرة آيغير (قارص)', '艾格尔湖（卡尔斯）', 'आयगिर झील (कार्स)', 'アユグル湖（カルス）'),
 texts=dict(
  tr="Aygır Gölü, Kars'ın Susuz ilçesinde, Kars–Göle karayolu üzerinde, Gölbaşı köyünün yanında yer alan volkanik bir set gölüdür. Volkanik kayaçlar üzerinde lav akıntısının vadiyi kapatmasıyla oluşmuş küçük bir tatlı su gölüdür ve yüksek rakımlı bir platoda bulunur. Doğal sit alanı ve tescilli sulak alanlardan biridir. Kışın tamamen buz tutar ve yöre halkı buzu delerek balık avlar; baharda buzların çözülmesi ve çevredeki karlı dağlarla birlikte fotoğrafçıların ilgisini çeker. Yazın piknik ve kuş gözlemi için uygundur. Kars kent merkezine yakın olduğundan günübirlik gezilebilir; kış aylarında yol durumunu kontrol etmeniz önerilir.",
  en="Lake Aygır is a volcanic dam lake beside Gölbaşı village on the Kars–Göle road, in the Susuz district of Kars. A small freshwater lake formed when lava blocked a valley on volcanic rock, it lies on a high plateau. It is a protected natural site and a registered wetland. In winter it freezes over completely and locals fish through holes in the ice; in spring the thawing ice and surrounding snowy peaks draw photographers. In summer it is good for picnics and birdwatching. Close to Kars city centre, it makes an easy day trip; check road conditions in winter.",
  de="Vulkanischer Stausee bei Gölbaşı an der Straße Kars–Göle (Susuz); Naturschutzgebiet, im Winter zugefroren mit Eisfischerei, im Sommer Picknick und Vogelbeobachtung.",
  es="Lago volcánico de represamiento junto a Gölbaşı, en la carretera Kars–Göle (Susuz); espacio natural protegido, helado en invierno con pesca bajo el hielo; pícnic y aves en verano.",
  ar="بحيرة بركانية قرب قرية غولباشي على طريق قارص–غولة (سوسوز)؛ محمية طبيعية تتجمد شتاءً ويُصطاد السمك عبر الجليد، ومكان للنزهة ومراقبة الطيور صيفًا.",
  zh="卡尔斯省苏苏兹县卡尔斯–格莱公路旁的火山堰塞湖，自然保护地；冬季全湖封冻可冰钓，夏季宜野餐观鸟。",
  hi="कार्स के सुसुज़ में कार्स–ग्योले सड़क पर ज्वालामुखीय बाँध-झील; संरक्षित प्राकृतिक स्थल, सर्दी में जमकर बर्फ़ के नीचे मछली पकड़ी जाती है, गर्मी में पिकनिक और पक्षी दर्शन।",
  ja="カルス県ススズ郡、カルス–ギョレ道沿いの溶岩堰止湖。自然保護地で、冬は全面結氷し氷上釣り、夏はピクニックや野鳥観察に適する。")),
dict(
 sid='Y1726', slug='vasada-antik-kenti', name='Vasada Antik Kenti', city='Konya', region='İç Anadolu',
 type='Ören Yeri', sub='o_kent', lat=37.48508, lng=31.92892, img=None, kod='ACIK',
 konum='Seydişehir, Bostandere Mahallesi (Kestel Dağı eteği)', donem='Roma – Bizans',
 n=_n('Ancient City of Vasada', 'Antike Stadt Vasada', 'Ciudad antigua de Vasada', 'مدينة فاسادا القديمة', '瓦萨达古城', 'वसाडा प्राचीन नगर', 'ワサダ古代都市'),
 texts=dict(
  tr="Vasada, Konya'nın Seydişehir ilçesine bağlı Bostandere Mahallesi'nde, Beyşehir Gölü'nün güneydoğusunda, Kestel Dağı eteklerinde yer alan Roma ve Bizans dönemi antik kentidir. Konya'ya yaklaşık 80 kilometre uzaklıktadır. Antik Likaonya bölgesinin kentlerinden biri olan Vasada, Geç Antik Çağ'da Konya (İkonion) metropolitliğine bağlı bir piskoposluk merkeziydi ve ana yollarla Amblada ve Mistheia kentlerine bağlanıyordu. Kalıntılar 1969'da Bostandere'ye su getirmek için kanal kazılırken fark edilmiş; son yıllarda yapılan kazılarda yaklaşık 2.000 yıllık bir tiyatro gün ışığına çıkarılmıştır. Konya–Seydişehir yolundan Seydişehir'e 10 kilometre kala sola sapan yolla ulaşılır; açık alanda olduğundan her zaman görülebilir, kazı dönemlerinde bazı bölümlere giriş kısıtlanabilir.",
  en="Vasada is a Roman and Byzantine ancient city at the foot of Mount Kestel in the Bostandere neighbourhood of Seydişehir, Konya, south-east of Lake Beyşehir and about 80 km from Konya. One of the cities of ancient Lycaonia, in Late Antiquity it was a bishopric under the metropolis of Iconium and was linked by main roads to Amblada and Mistheia. The remains were noticed in 1969 when a channel was dug to bring water to Bostandere, and recent excavations have uncovered a theatre about 2,000 years old. It is reached by turning left off the Konya–Seydişehir road 10 km before Seydişehir; being in the open it can be seen at any time, though access to some areas may be restricted during excavation seasons.",
  de="Römisch-byzantinische Stadt am Kestel Dağ bei Bostandere (Seydişehir, Konya), ehemaliger Bischofssitz in Lykaonien; Ausgrabungen legten ein rund 2.000 Jahre altes Theater frei.",
  es="Ciudad romano-bizantina al pie del Kestel Dağ en Bostandere (Seydişehir, Konya), antigua sede episcopal de Licaonia; las excavaciones han sacado a la luz un teatro de unos 2.000 años.",
  ar="مدينة رومانية بيزنطية عند سفح جبل كستل في بوستانديره (سيدي شهير، قونية)، كانت مقرًا أسقفيًا في ليكاونيا؛ كشفت الحفريات عن مسرح عمره نحو 2000 عام.",
  zh="科尼亚省塞伊迪谢希尔县博斯坦德雷附近凯斯特尔山麓的罗马–拜占庭古城，曾为吕卡奥尼亚主教区；发掘出约2000年历史的剧场。",
  hi="कोन्या के सेयदिशेहिर में बोस्तानदेरे के पास केस्तेल पर्वत की तलहटी में रोमन–बीजान्टिन प्राचीन नगर, लाइकाओनिया का पूर्व धर्मप्रांत; खुदाई में लगभग 2,000 वर्ष पुराना रंगमंच मिला।",
  ja="コンヤ県セイディシェヒル郡ボスタンデレ近く、ケステル山麓のローマ・ビザンツ期の古代都市。リュカオニアの司教座で、約2,000年前の劇場が発掘された。")),
dict(
 sid='Y1727', slug='sille-zaman-muzesi', name='Zaman Müzesi (Sille)', city='Konya', region='İç Anadolu',
 type='Müze', sub='m_tem', lat=37.92714, lng=32.41246, img=None, kod='DIGER',
 konum='Selçuklu, Sille Mahallesi (Küçük Kilise / Sille Şapeli)', donem='Müze (2012)',
 n=_n('Time Museum (Sille)', 'Zeitmuseum (Sille)', 'Museo del Tiempo (Sille)', 'متحف الزمن (سيلّه)', '时间博物馆（西莱）', 'समय संग्रहालय (सिल्ले)', '時の博物館（シッレ）'),
 texts=dict(
  tr="Zaman Müzesi, Konya'nın tarihi Sille Mahallesi'nin kuzeyindeki tepede yer alan küçük bir şapelde (Küçük Kilise) kurulmuş, Türkiye'nin ilk zaman konseptli müzesi olarak tanıtılan bir müzedir. Nüfus mübadelesinden sonra cemaatsiz kalarak uzun yıllar kapalı kalan şapel, Selçuklu Belediyesi tarafından restore edilmiş ve 2012'de müze olarak açılmıştır. Müzede usturlap, ruzname, güneş saati reprodüksiyonları, köstekli cep saatleri, yaklaşık 170 yıllık bir saat ve 200 yıllık bir takvim gibi Osmanlı ve Cumhuriyet dönemine ait zamanı ölçen araçlar sergilenir. Müslüman ve Hristiyan mezarlıklarıyla iç içe konumu Sille'nin çok kültürlü geçmişini yansıtır; terasından köyün manzarası izlenebilir. Tarihi Kentler Birliği'nin “Süreklilik Ödülü”nü almıştır. Pazartesi hariç 10.00–18.00 arası açık olduğu belirtilir; gitmeden önce teyit edin.",
  en="The Time Museum occupies a small chapel (the Little Church) on the hill north of the historic Sille quarter of Konya and is presented as Türkiye's first time-themed museum. Left without a congregation after the population exchange and closed for many years, the chapel was restored by Selçuklu Municipality and opened as a museum in 2012. It displays Ottoman and Republican-era timekeeping instruments such as astrolabes, almanacs, sundial reproductions, pocket watches, a clock about 170 years old and a 200-year-old calendar. Its setting among Muslim and Christian cemeteries reflects Sille's multicultural past, and its terrace offers views over the village. It received the Historic Towns Union's Continuity Award. It is reported to open 10:00–18:00 except Mondays; confirm before visiting.",
  de="Zeitmuseum in einer kleinen restaurierten Kapelle über Sille (Konya), 2012 eröffnet; historische Zeitmessinstrumente aus osmanischer und republikanischer Zeit, Aussichtsterrasse.",
  es="Museo del Tiempo en una pequeña capilla restaurada sobre Sille (Konya), abierto en 2012; instrumentos históricos de medición del tiempo otomanos y republicanos, con terraza panorámica.",
  ar="متحف الزمن في كنيسة صغيرة مرممة فوق سيلّه (قونية) افتُتح عام 2012؛ يعرض أدوات قياس الوقت العثمانية والجمهورية مع شرفة مطلة على القرية.",
  zh="位于科尼亚西莱村北山丘一座修复小教堂内的时间博物馆，2012年开放；展出奥斯曼及共和国时期计时器具，露台可俯瞰村落。",
  hi="कोन्या के सिल्ले के ऊपर एक छोटे जीर्णोद्धारित चैपल में समय संग्रहालय, 2012 में खुला; उस्मानी व गणतंत्र काल के समय मापक उपकरण, गाँव का दृश्य दिखाने वाली छत।",
  ja="コンヤ・シッレ地区北の丘に建つ小礼拝堂を修復し2012年に開館した時の博物館。オスマン・共和国時代の計時器具を展示し、テラスから村を一望。")),
]
