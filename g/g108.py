# 108. grup: Elazığ, Isparta, Kahramanmaraş (GPT 2-3. tur; doğrulandı 15.12.2026). Konum: OSM/Nominatim, Wikipedia (Yedikuyular); Hoyran: Kumdanlı noktası (yaklaşık).
# Kaynaklar: TRT Haber/Sözcü/NTV/Timeturk (Kahve Fincanı), Kure/SDÜ/Adalya (Hoyran), Kültür Portalı/Komoot (Cirimbolu), Wikipedia/TRT Haber/Habertürk (Yedikuyular).
def _n(en, de, es, ar, zh, hi, ja):
    return dict(en=en, de=de, es=es, ar=ar, zh=zh, hi=hi, ja=ja)

K = [
dict(
 sid='Y1712', slug='kahve-fincani-muzesi-harput', name='Kahve Fincanı Müzesi (Harput)', city='Elazığ', region='Doğu Anadolu',
 type='Müze', sub='m_tem', lat=38.70383, lng=39.25442, img=None, kod='OZEL',
 konum='Harput Mahallesi, Ahmet Kabaklı Sokak', donem='Müze (2023)',
 n=_n('Coffee Cup Museum (Harput)', 'Kaffeetassenmuseum (Harput)', 'Museo de la Taza de Café (Harput)', 'متحف فناجين القهوة (خربوط)', '咖啡杯博物馆（哈尔普特）', 'कॉफ़ी कप संग्रहालय (हरपुत)', 'コーヒーカップ博物館（ハルプト）'),
 texts=dict(
  tr="Kahve Fincanı Müzesi, Elazığ'ın tarihi Harput Mahallesi'nde, Elazığ Turizm, Kültür ve Tanıtma Derneği (ETUDER) tarafından kurulan ve Cumhuriyet'in 100. yılına ithafen 29 Ekim 2023'te açılan bir tematik müzedir. Türkiye'de kahve fincanına adanmış tek müze olarak tanıtılır. Açılışta 2023 fincanla başlayan koleksiyon, bağışlarla hızla büyüyerek binlerce fincana ulaşmıştır; aralarında 100–150 yıllık tarihi örnekler, 1737'de İngiltere'den Osmanlı'ya gönderildiği belirtilen bir fincan, Harput kazılarında bulunan on iki hayvanlı Türk takvimi süslemeli bir fincan ve Atatürk'ün 17 Kasım 1937'deki Elazığ ziyaretinde kendisine kahve ikram edilen fincan bulunur. Harput Kalesi ve tarihi camilerle birlikte gezilebilir; ziyaret günleri ve saatleri için önceden bilgi almanız önerilir.",
  en="The Coffee Cup Museum is a themed museum in the historic Harput quarter of Elazığ, founded by the Elazığ Tourism, Culture and Promotion Association (ETUDER) and opened on 29 October 2023 to mark the centenary of the Republic. It is presented as the only museum in Türkiye devoted to the coffee cup. Starting with 2,023 cups at its opening, the collection has grown through donations to several thousand pieces, including 100–150-year-old cups, a cup said to have been sent from England to the Ottoman court in 1737, a cup decorated with the twelve-animal Turkic calendar found in the Harput excavations, and the cup in which coffee was served to Atatürk during his visit to Elazığ on 17 November 1937. It can be combined with Harput Castle and the historic mosques nearby; check opening days and hours before visiting.",
  de="Themenmuseum im historischen Viertel Harput (Elazığ), 2023 von einem Tourismusverein eröffnet; Tausende Kaffeetassen, darunter historische Stücke und die Tasse, aus der Atatürk 1937 Kaffee trank.",
  es="Museo temático en el barrio histórico de Harput (Elazığ), abierto en 2023 por una asociación local; miles de tazas de café, entre ellas piezas históricas y la taza usada por Atatürk en 1937.",
  ar="متحف موضوعي في حي خربوط التاريخي (إلازيغ) افتتحته جمعية سياحية عام 2023؛ يضم آلاف فناجين القهوة منها قطع تاريخية والفنجان الذي شرب منه أتاتورك عام 1937.",
  zh="位于埃拉泽哈尔普特历史街区的主题博物馆，2023年由当地旅游协会开设；收藏数千只咖啡杯，包括历史藏品及1937年阿塔图尔克用过的杯子。",
  hi="एलाज़ीग के ऐतिहासिक हरपुत मोहल्ले में 2023 में खुला विषयगत संग्रहालय; हज़ारों कॉफ़ी कप, जिनमें ऐतिहासिक नमूने और 1937 में अतातुर्क को कॉफ़ी परोसा गया कप शामिल है।",
  ja="エラズー県ハルプト歴史地区に2023年開館したテーマ博物館。数千点のコーヒーカップを収蔵し、歴史的な品や1937年にアタテュルクが使ったカップも展示。")),
dict(
 sid='Y1713', slug='hoyran-kaya-mezarlari', name='Hoyran Kaya Mezarları', city='Isparta', region='Akdeniz',
 type='Ören Yeri', sub='o_mezar', lat=38.32498, lng=30.97745, img=None, kod='ACIK',
 konum='Yalvaç, Hoyran Gölü doğu kıyısı (konum yaklaşık)', donem='Frig – Bizans',
 n=_n('Hoyran Rock Tombs', 'Felsgräber von Hoyran', 'Tumbas rupestres de Hoyran', 'مقابر هويران الصخرية', '霍伊兰岩墓', 'होयरान शैल मकबरे', 'ホイラン岩窟墓'),
 texts=dict(
  tr="Hoyran Kaya Mezarları, Isparta'nın Yalvaç ilçesinin yaklaşık 25 kilometre batısında, Eğirdir Gölü'nün kuzey uzantısı olan Hoyran Gölü'ne doğudan dik inen kayalıklarda yer alan antik mezar yapılarıdır. Pisidia ile Frigya sınırındaki bu bölgede kayalara oyulmuş anıtsal mezarlar bulunur; bunlardan üçgen alınlıklı, yalın bir tapınak cephesini andıran mezar, bölgedeki anıtsal kaya mezarları arasında ahşap mimariyi taklit eden kabartmalara sahip tek örnek olarak öne çıkar. Bazı mezarların sonraki dönemlerde kaya kilisesi olarak kullanıldığı belirtilir. Kaynaklar yapıları Frig etkili erken dönemlerden Bizans'a uzanan bir zaman aralığına yerleştirir. Haritadaki konum yaklaşıktır; alan korunaksız ve dik bir yamaçta olduğundan yerel rehberle ve uygun ayakkabıyla gidilmesi önerilir.",
  en="The Hoyran Rock Tombs are ancient tombs carved into the cliffs that drop steeply on the east side of Lake Hoyran, the northern arm of Lake Eğirdir, about 25 km west of Yalvaç in Isparta. In this area on the border of Pisidia and Phrygia, monumental tombs were cut into the rock; one with a triangular pediment resembling a plain temple facade stands out as the only monumental rock tomb in the region with reliefs imitating wooden architecture. Some tombs are said to have later been used as rock churches. Sources date the group from early, Phrygian-influenced periods to Byzantine times. The map location is approximate; as the site is unguarded and on a steep slope, go with a local guide and suitable footwear.",
  de="Antike Felsgräber an den steilen Ostklippen des Hoyran-Sees bei Yalvaç (Isparta), an der Grenze von Pisidien und Phrygien; ein Grab mit Giebelfassade imitiert Holzarchitektur. Lage ungefähr.",
  es="Tumbas antiguas talladas en los acantilados orientales del lago Hoyran, cerca de Yalvaç (Isparta), entre Pisidia y Frigia; una con frontón imita la arquitectura de madera. Ubicación aproximada.",
  ar="مقابر قديمة منحوتة في المنحدرات الشرقية لبحيرة هويران قرب يالفاتش (إسبرطة) على حدود بيسيديا وفريجيا؛ إحداها بواجهة مثلثة تحاكي العمارة الخشبية. الموقع تقريبي.",
  zh="伊斯帕尔塔省亚尔瓦奇附近霍伊兰湖东岸峭壁上的古代岩墓，位于皮西迪亚与弗里吉亚交界；其中一座三角山花墓仿木构建筑。位置为近似。",
  hi="इस्पार्टा के यालवाच के पास होयरान झील की पूर्वी चट्टानों में तराशे प्राचीन मकबरे (पिसिदिया–फ़्रीगिया सीमा); एक त्रिकोणीय मुखौटे वाला मकबरा लकड़ी की वास्तुकला की नकल करता है। स्थान अनुमानित।",
  ja="イスパルタ県ヤルヴァチ近く、ホイラン湖東岸の断崖に彫られた古代の岩窟墓群。三角破風の墓は木造建築を模した浮彫をもつ。位置は概略。")),
dict(
 sid='Y1714', slug='cirimbolu-koprusu-ve-su-kemeri', name='Cirimbolu Köprüsü ve Su Kemeri', city='Isparta', region='Akdeniz',
 type='Kale & Tarihi Yapı', sub='k_kopru', lat=38.07087, lng=30.47149, img=None, kod='ACIK',
 konum='Uluborlu, eski yerleşim', donem='Osmanlı (1869–1872)',
 n=_n('Cirimbolu Bridge and Aqueduct', 'Brücke und Aquädukt Cirimbolu', 'Puente y acueducto de Cirimbolu', 'جسر وقناة جيريمبولو', '吉林博卢桥与渡槽', 'सिरिम्बोलु पुल और जलसेतु', 'ジリムボル橋と水道橋'),
 texts=dict(
  tr="Cirimbolu Köprüsü ve Su Kemeri, Isparta'nın Uluborlu ilçesinin eski yerleşim alanında bulunan Osmanlı dönemi bir su yapısıdır. 1869–1872 yılları arasında, Kapı Dağı'ndaki Kavil Pınarı'nın suyunu kaleye ulaştırmak amacıyla inşa edilmiştir. Köprü olarak da kullanılan kemer, üst üste iki yuvarlak kemer üzerine oturur; yaklaşık 4,5 metre uzunluğa, 2,5 metre genişliğe ve 20 metre yüksekliğe sahiptir. Uluborlu Kalesi ve tarihi mahallelerle birlikte kısa bir yürüyüşle gezilebilir; açık alanda olduğundan her zaman görülebilir.",
  en="The Cirimbolu Bridge and Aqueduct is an Ottoman-era water structure in the old quarter of Uluborlu, Isparta. It was built between 1869 and 1872 to carry the water of the Kavil spring on Kapı Mountain to the castle. Also used as a bridge, it rests on two round arches set one above the other and is about 4.5 m long, 2.5 m wide and 20 m high. It can be seen on a short walk together with Uluborlu Castle and the historic streets; being in the open, it is accessible at any time.",
  de="Osmanischer Aquädukt (1869–1872) in der Altstadt von Uluborlu (Isparta), der Quellwasser zur Burg leitete; zwei übereinanderliegende Bögen, etwa 20 m hoch, zugleich als Brücke genutzt.",
  es="Acueducto otomano (1869–1872) en el casco antiguo de Uluborlu (Isparta) que llevaba agua de manantial al castillo; dos arcos superpuestos de unos 20 m de alto, usado también como puente.",
  ar="قناة مياه عثمانية (1869–1872) في البلدة القديمة بأولوبورلو (إسبرطة) كانت تنقل مياه النبع إلى القلعة؛ قوسان متراكبان بارتفاع نحو 20 م وتستخدم جسرًا أيضًا.",
  zh="伊斯帕尔塔省乌卢博尔卢老城的奥斯曼渡槽（1869–1872年），将泉水引至城堡；双层圆拱，高约20米，兼作桥梁。",
  hi="इस्पार्टा के उलुबोरलू पुराने नगर में उस्मानी जलसेतु (1869–1872), जो झरने का पानी क़िले तक ले जाता था; दो परतों वाले मेहराब, लगभग 20 मीटर ऊँचा, पुल के रूप में भी प्रयुक्त।",
  ja="イスパルタ県ウルボルル旧市街にあるオスマン時代の水道橋（1869～72年）。泉の水を城へ運んだ。二段の半円アーチで高さ約20m、橋としても使われた。")),
dict(
 sid='Y1715', slug='yedikuyular-kayak-merkezi', name='Yedikuyular Kayak Merkezi', city='Kahramanmaraş', region='Akdeniz',
 type='Kayak Merkezi', sub='Kayak Merkezi', lat=37.64806, lng=37.04168, img=None, kod='KAYAK',
 konum='Dulkadiroğlu, Ahır Dağı (Ulutaş)', donem='Kayak Merkezi',
 n=_n('Yedikuyular Ski Resort', 'Skigebiet Yedikuyular', 'Estación de esquí de Yedikuyular', 'منتجع يدي كويولار للتزلج', '耶迪库尤拉尔滑雪场', 'येदिकुयुलर स्की रिज़ॉर्ट', 'イェディクユラル・スキー場'),
 texts=dict(
  tr="Yedikuyular Kayak Merkezi, Kahramanmaraş'ın Dulkadiroğlu ilçesinde, Ahır Dağı üzerinde, kent merkezine yaklaşık 16 kilometre uzaklıkta bulunan kış sporları merkezidir. Kahramanmaraş Büyükşehir Belediyesi tarafından 2018'de hizmete açılmıştır ve kentin tek kayak merkezi olarak Akdeniz ile Güneydoğu Anadolu bölgelerinin kesişim noktasında yakın illerden de ziyaretçi çeker. Tesiste 2017 yapımı, yaklaşık 770 metre uzunluğunda bir telesiyej bulunur; kayak ve snowboardın yanı sıra kızakla kaymak isteyen aileler için de popülerdir ve bungalov evlerle konaklama imkânı sunulmuştur. Kar durumuna bağlı olarak sezon genellikle aralık–mart arasındadır; gitmeden önce yol ve kar durumunu kontrol etmeniz önerilir.",
  en="Yedikuyular Ski Resort is a winter sports centre on Mount Ahır in the Dulkadiroğlu district of Kahramanmaraş, about 16 km from the city centre. Opened by Kahramanmaraş Metropolitan Municipality in 2018, it is the city's only ski resort and, at the meeting point of the Mediterranean and Southeastern Anatolia regions, also draws visitors from neighbouring provinces. It has a roughly 770 m chairlift built in 2017; besides skiing and snowboarding it is popular with families for sledging, and bungalow accommodation has been added. Depending on snow, the season usually runs from December to March; check road and snow conditions before going.",
  de="Skigebiet am Ahır-Berg, etwa 16 km von Kahramanmaraş; 2018 eröffnet, mit Sessellift, Rodelhängen und Bungalows. Saison je nach Schnee etwa Dezember bis März.",
  es="Estación de esquí en el monte Ahır, a unos 16 km de Kahramanmaraş; abierta en 2018, con telesilla, zonas de trineo y bungalós. Temporada aprox. de diciembre a marzo según la nieve.",
  ar="منتجع تزلج على جبل آهر على بعد نحو 16 كم من قهرمان مرعش؛ افتُتح عام 2018 ويضم مصعدًا كرسيًا ومنحدرات للزلاجات وأكواخًا. الموسم تقريبًا من ديسمبر إلى مارس حسب الثلوج.",
  zh="位于卡赫拉曼马拉什市约16公里外阿赫尔山的滑雪场，2018年开放，设吊椅缆车、雪橇区和木屋。雪季视降雪约为12月至3月。",
  hi="कहरमनमरश शहर से लगभग 16 किमी दूर अहिर पर्वत पर स्की रिज़ॉर्ट; 2018 में खुला, चेयरलिफ्ट, स्लेज ढलान और बंगले उपलब्ध। बर्फ़ के अनुसार मौसम लगभग दिसंबर–मार्च।",
  ja="カフラマンマラシュ市中心から約16kmのアフル山にあるスキー場。2018年開業、チェアリフト、そり場、バンガローがある。シーズンは積雪次第でおおむね12～3月。")),
]
