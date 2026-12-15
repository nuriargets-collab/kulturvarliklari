# 107. grup: Batman, Bilecik, Çorum (GPT 2-3. tur; doğrulandı 15.12.2026). Konum: OSM/Nominatim; Harmankaya: Wikipedia; İncesu: köy noktası (yaklaşık).
# Kaynaklar: DHA/NTV/Habertürk/CNN Türk/Daily Sabah (Mor Aho), Tarım-Orman 2. Bölge, Wikipedia, Kure (Harmankaya), dergipark (Kozluk), Timeturk/Sabah (Bilecik), AA/Daily Sabah/Kure/Çorum Bld. (Veli Paşa), İHA/NTV/GoTürkiye/Çorum İKTM (İncesu).
def _n(en, de, es, ar, zh, hi, ja):
    return dict(en=en, de=de, es=es, ar=ar, zh=zh, hi=hi, ja=ja)

K = [
dict(
 sid='Y1706', slug='mor-aho-manastiri-arica', name='Mor Aho Manastırı (Arıca)', city='Batman', region='Güneydoğu Anadolu',
 type='Dini Yapı', sub='d_kilise', lat=37.50963, lng=41.44489, img=None, kod='IBADET',
 konum='Gercüş, Arıca köyü', donem='Bizans (6. yüzyıl)',
 n=_n('Mor Aho Monastery (Arıca)', 'Kloster Mor Aho', 'Monasterio de Mor Aho', 'دير مار آحو', '圣阿霍修道院', 'मोर आहो मठ', 'モル・アホ修道院'),
 texts=dict(
  tr="Mor Aho Manastırı, Batman'ın Gercüş ilçesine bağlı, Süryanice adı Kafro Elayto olan Arıca köyünün yaklaşık 1,5 kilometre kuzeybatısında, yüksek bir tepenin üzerinde bulunan 6. yüzyıldan kalma bir Süryani manastırıdır. Tarihi Tur Abdin bölgesinde yer alan ve ilçe merkezine yaklaşık 9 kilometre uzaklıktaki manastır, dikdörtgen bir alana oturur; naos, bema ve pastoforion hücrelerinden oluşur ve taş işçiliğiyle dikkat çeker. Yaklaşık bir yüzyıl boyunca harabe hâlde kalan yapı onarılarak Nisan 2018'de yeniden ibadete açılmış; restorasyon sırasında iki katlı bir konuk evi eklenmiştir. Süryani Hristiyanlarca kutsal kabul edilen manastır, başta yurt dışında yaşayan Süryaniler olmak üzere pek çok ziyaretçiyi ağırlar; manastırın yortu günü nisan ayındadır. Ziyaret sırasında ibadet yerine uygun davranılmalıdır.",
  en="Mor Aho Monastery is a 6th-century Syriac monastery on a high hill about 1.5 km northwest of Arıca village (Syriac: Kafro Elayto) in the Gercüş district of Batman. In the historic Tur Abdin region, about 9 km from the district centre, it sits on a rectangular plot and consists of a naos, bema and pastophorion cells, noted for their stonework. Left in ruins for about a century, it was repaired and reopened for worship in April 2018, with a two-storey guesthouse added during the restoration. Held sacred by Syriac Christians, it welcomes many visitors, especially Syriacs living abroad, and its feast day falls in April. Visitors should behave as befits a place of worship.",
  de="Syrisch-orthodoxes Kloster des 6. Jh. auf einem Hügel bei Arıca (Gercüş, Batman) im Tur Abdin; nach einem Jahrhundert Verfall 2018 restauriert und wieder geweiht.",
  es="Monasterio siríaco del siglo VI sobre una colina cerca de Arıca (Gercüş, Batman), en Tur Abdin; en ruinas durante un siglo, restaurado y reabierto al culto en 2018.",
  ar="دير سرياني من القرن السادس على تلة قرب أريجا (غرجوش، باطمان) في طور عابدين؛ ظل مهجورًا قرنًا ثم رُمم وأُعيد للعبادة عام 2018.",
  zh="巴特曼省盖尔居什县阿勒贾村附近山顶上的6世纪叙利亚修道院，位于图尔阿卜丁地区；荒废约百年后于2018年修复并重新开放礼拜。",
  hi="बतमान के गेरज्युश में अरिजा गाँव के पास पहाड़ी पर छठी सदी का सीरियाई मठ (तूर अब्दीन); लगभग सौ वर्ष खंडहर रहने के बाद 2018 में पुनः उपासना हेतु खुला।",
  ja="バトマン県ゲルジュシュ郡アルジャ村近くの丘に建つ6世紀のシリア正教修道院（トゥル・アブディン地方）。約1世紀廃墟だったが2018年に修復され礼拝が再開。")),
dict(
 sid='Y1707', slug='harmankaya-kanyonu-tabiat-parki', name='Harmankaya Kanyonu Tabiat Parkı', city='Bilecik', region='Marmara',
 type='Kanyon', sub='Kanyon', lat=40.14861, lng=30.44083, img=None, kod='DOGA',
 konum='Yenipazar–İnhisar arası (Karahasanlar – Harmanköy)', donem='Doğal Alan',
 n=_n('Harmankaya Canyon Nature Park', 'Naturpark Harmankaya-Schlucht', 'Parque Natural del Cañón de Harmankaya', 'حديقة وادي هارمانكايا الطبيعية', '哈尔曼卡亚峡谷自然公园', 'हरमनकाया घाटी प्राकृतिक उद्यान', 'ハルマンカヤ峡谷自然公園'),
 texts=dict(
  tr="Harmankaya Kanyonu, Bilecik'in Yenipazar ve İnhisar ilçeleri arasında, girişi Yenipazar'ın Karahasanlar köyü tarafında, çıkışı İnhisar'ın Harmanköy tarafında bulunan bir kanyondur. 26 Aralık 2012'de yaklaşık 397 hektarlık alanıyla tabiat parkı ilan edilmiştir. İnhisar'a yaklaşık 11, Yenipazar'a 8, Bilecik merkezine ise yaklaşık 60–75 kilometre uzaklıktadır. Yer yer yalnızca birkaç metre genişliğe inen dar koridorları, yüksekliği yüzlerce metreyi bulan kanyon duvarları, 20 metreyi aşan şelaleleri ve derin göletleriyle özellikle kanyoning ve doğa sporları tutkunlarının gözde rotalarından biridir. Son yıllarda karanlık gökyüzü gözlem etkinliklerine de ev sahipliği yapmaktadır. Kanyonun iç kesimleri teknik donanım ve deneyim gerektirir; rehbersiz girilmemesi önerilir.",
  en="Harmankaya Canyon lies between the Yenipazar and İnhisar districts of Bilecik, with its entrance on the Karahasanlar village side in Yenipazar and its exit at Harmanköy in İnhisar. It was declared a nature park on 26 December 2012, covering about 397 hectares. It is about 11 km from İnhisar, 8 km from Yenipazar and about 60–75 km from the centre of Bilecik. With narrow corridors that shrink to a few metres in places, walls hundreds of metres high, waterfalls of over 20 m and deep pools, it is a favourite route for canyoning and outdoor sports enthusiasts. In recent years it has also hosted dark-sky observation events. The inner sections require technical gear and experience, so entering without a guide is not advised.",
  de="Naturpark (seit 2012) um eine enge Schlucht zwischen Yenipazar und İnhisar (Bilecik) mit hohen Wänden, über 20 m hohen Wasserfällen und tiefen Becken; beliebt beim Canyoning.",
  es="Parque natural (desde 2012) en un estrecho cañón entre Yenipazar e İnhisar (Bilecik), con altas paredes, cascadas de más de 20 m y pozas; popular para barranquismo.",
  ar="حديقة طبيعية (منذ 2012) حول وادٍ ضيق بين ينيبازار وإنحصار (بيلجيك) بجدران عالية وشلالات تتجاوز 20 م وبرك عميقة؛ مقصد لرياضة الأودية.",
  zh="比莱吉克省耶尼帕扎尔与因希萨尔之间的峡谷自然公园（2012年设立），崖壁高耸，瀑布逾20米，深潭众多，是溯溪胜地。",
  hi="बिलेजिक के येनिपाज़ार और इनहिसार के बीच संकरी घाटी, 2012 से प्राकृतिक उद्यान; ऊँची दीवारें, 20 मीटर से ऊँचे झरने और गहरे कुंड; कैन्यनिंग के लिए लोकप्रिय।",
  ja="ビレジク県イェニパザルとインヒサルの間の峡谷で、2012年に自然公園に指定。高い岩壁、20m超の滝、深い淵があり、キャニオニングの人気ルート。")),
dict(
 sid='Y1708', slug='kozluk-hezo-kalesi', name='Kozluk (Hezo) Kalesi', city='Batman', region='Güneydoğu Anadolu',
 type='Kale & Tarihi Yapı', sub='k_kale', lat=38.19553, lng=41.48953, img=None, kod='ACIK',
 konum='Kozluk ilçe merkezi, kuzeydeki kayalık tepe', donem='Ortaçağ',
 n=_n('Kozluk (Hezo) Castle', 'Burg Kozluk (Hezo)', 'Castillo de Kozluk (Hezo)', 'قلعة كوزلوك (هزو)', '科兹卢克（赫佐）城堡', 'कोज़लुक (हेज़ो) क़िला', 'コズルク（ヘゾ）城'),
 texts=dict(
  tr="Kozluk Kalesi, Batman'ın Kozluk ilçe merkezinin kuzeyinde, doğal bir kayalıktan oluşan tepe üzerinde kurulmuş bir iç kaledir. İlçenin eski adı Hazo ya da Hezo olduğundan yapı halk arasında Hezo Kalesi olarak da anılır. Topografyaya uygun biçimde inşa edilen kale, Kozluk çevresindeki Rabat ve Yıldızlı kaleleriyle birlikte bölgedeki savunma yapıları arasında incelenmiştir; yörenin çok eski dönemlerden beri sürekli iskân gördüğü belirtilir. Kalıntılar kent merkezinden görülebilir; tepeye çıkarken zeminin kayalık ve dik olduğu unutulmamalıdır. Kozluk'ta tarihi Pisyar Köprüsü ve İbrahim Bey Camii de gezilebilecek yerler arasındadır.",
  en="Kozluk Castle is a citadel built on a rocky hill north of the centre of Kozluk district, Batman. Because the town's old name was Hazo or Hezo, it is also known locally as Hezo Castle. Built to follow the topography, it has been studied together with the nearby Rabat and Yıldızlı castles among the defensive works of the area, which is said to have been continuously inhabited since very early times. The ruins can be seen from the town centre; the ground on the way up is rocky and steep. The historic Pisyar Bridge and İbrahim Bey Mosque are among other sights in Kozluk.",
  de="Zitadelle auf einem Felshügel nördlich von Kozluk (Batman), nach dem alten Ortsnamen auch Hezo-Burg genannt; Ruinen vom Ort aus sichtbar.",
  es="Ciudadela sobre una colina rocosa al norte de Kozluk (Batman), también llamada castillo de Hezo por el antiguo nombre del pueblo; ruinas visibles desde el centro.",
  ar="قلعة داخلية على تلة صخرية شمال كوزلوك (باطمان)، تُعرف أيضًا بقلعة هزو نسبة لاسم البلدة القديم؛ أطلالها مرئية من المركز.",
  zh="巴特曼省科兹卢克镇北岩丘上的内城堡，因旧地名亦称赫佐城堡，遗迹可从镇中心望见。",
  hi="बतमान के कोज़लुक के उत्तर में चट्टानी पहाड़ी पर भीतरी क़िला, पुराने नाम पर हेज़ो क़िला भी; अवशेष शहर से दिखते हैं।",
  ja="バトマン県コズルク町北の岩山に築かれた内城。旧地名からヘゾ城とも呼ばれ、遺構は町の中心から見える。")),
dict(
 sid='Y1709', slug='bilecik-saat-kulesi', name='Bilecik Saat Kulesi', city='Bilecik', region='Marmara',
 type='Kale & Tarihi Yapı', sub='k_anit', lat=40.13785, lng=29.98371, img=None, kod='ACIK',
 konum='Merkez, İstiklal Mahallesi (İstasyon Caddesi yakını)', donem='Osmanlı (1907)',
 n=_n('Bilecik Clock Tower', 'Uhrturm Bilecik', 'Torre del Reloj de Bilecik', 'برج ساعة بيلجيك', '比莱吉克钟楼', 'बिलेजिक घंटाघर', 'ビレジク時計塔'),
 texts=dict(
  tr="Bilecik Saat Kulesi, Bilecik kent merkezinde, şehre hâkim bir yamaçta yükselen, dört cephesinde saat kadranı bulunan Osmanlı dönemi saat kulesidir. 1907 yılında Ertuğrul Sancağı Mutasarrıfı Musa Kâzım Bey tarafından, Sultan II. Abdülhamid döneminde Anadolu'nun pek çok kentinde yapılan saat kuleleri geleneği içinde yaptırılmıştır. Yaklaşık 15 metre yüksekliğindeki kule, bugün belediye binası olarak kullanılan eski idadi mektebinin yakınında, İstasyon Caddesi çevresinde yer alır. Kentin simge yapılarından biri olan kule, açık alanda olduğundan serbestçe görülebilir; Bilecik Müzesi, Mihal Bey Hanı ve tarihi Orhangazi Camii ile birlikte gezilebilir.",
  en="Bilecik Clock Tower is an Ottoman-era clock tower on a slope overlooking the centre of Bilecik, with clock faces on all four sides. It was built in 1907 by Musa Kâzım Bey, governor of the Ertuğrul sanjak, in the tradition of clock towers raised in many Anatolian towns under Sultan Abdülhamid II. About 15 m high, it stands near the former idadi school, now used as the municipal building, around İstasyon Street. One of the town's landmarks, it stands in the open and can be viewed freely, and can be combined with the Bilecik Museum, Mihal Bey Han and the historic Orhangazi Mosque.",
  de="Osmanischer Uhrturm von 1907 in Bilecik, rund 15 m hoch, vierseitiges Zifferblatt; errichtet vom Gouverneur Musa Kâzım Bey, Wahrzeichen der Stadt.",
  es="Torre del reloj otomana de 1907 en Bilecik, de unos 15 m y cuatro esferas; erigida por el gobernador Musa Kâzım Bey, emblema de la ciudad.",
  ar="برج ساعة عثماني من عام 1907 في بيلجيك بارتفاع نحو 15 م وأربعة ميناءات، شيده المتصرف موسى كاظم بك؛ من معالم المدينة.",
  zh="比莱吉克1907年的奥斯曼钟楼，高约15米，四面钟盘，由穆萨·卡兹姆贝伊兴建，是城市地标。",
  hi="बिलेजिक में 1907 का उस्मानी घंटाघर, लगभग 15 मीटर ऊँचा, चारों ओर घड़ी; मूसा काज़िम बे द्वारा निर्मित, शहर का प्रतीक।",
  ja="ビレジクにある1907年のオスマン朝の時計塔。高さ約15m、四面に文字盤。県知事ムサ・カズム・ベイが建設した町のシンボル。")),
dict(
 sid='Y1710', slug='veli-pasa-hani-corum', name='Veli Paşa Hanı (Anadolu Oteli)', city='Çorum', region='Karadeniz',
 type='Kale & Tarihi Yapı', sub='k_han', lat=40.54956, lng=34.95288, img=None, kod='ACIK',
 konum='Merkez, Çepni Mahallesi', donem='Osmanlı (19. yüzyıl)',
 n=_n('Veli Pasha Han (Anadolu Hotel)', 'Veli-Pascha-Han', 'Han de Veli Pasha', 'خان ولي باشا', '韦利帕夏商馆', 'वेली पाशा सराय', 'ヴェリ・パシャ・ハン'),
 texts=dict(
  tr="Veli Paşa Hanı, Çorum kent merkezinde, Çepni Mahallesi'nde bulunan ve ahşap karkas sistemle yapılmış geç dönem Osmanlı şehir içi hanıdır. Yozgat Beylerbeyi Veli Paşa (Veliyyüddin Paşa) tarafından 19. yüzyılda yaptırılmıştır; yapım tarihi kaynaklarda genellikle 1865 olarak verilse de tarihlendirme tartışmalıdır. Bünyesindeki köşk bölümü nedeniyle uzun süre 'Anadolu Oteli' olarak da kullanılan iki katlı han, yaklaşık bin metrekarelik bir alana kuruludur; 1914'teki yangında büyük hasar görmüş, sonraki dönemlerde Tekâlif-i Milliye deposu, terminal, çarşı ve market gibi farklı işlevler üstlenmiştir. Kentte günümüze özgün mimari kimliğiyle ulaşan tek tarihi han olarak gösterilen yapı, Çorum Belediyesi tarafından Orta Karadeniz Kalkınma Ajansı desteğiyle restore edilmiştir. Bugün üst katında Çorum Şehir Müzesi, alt katında yöresel Çorum mutfağı sunan mekânlar ve kahvehane bulunur.",
  en="Veli Pasha Han is a late Ottoman urban han built with a timber frame in the Çepni neighbourhood of central Çorum. It was commissioned in the 19th century by Veli Pasha (Veliyyüddin Pasha), governor of Yozgat; sources usually give 1865, though the dating is debated. The two-storey han, on a plot of about 1,000 m², was long used as the 'Anadolu Hotel' because of its kiosk wing; it was badly damaged by fire in 1914 and later served as a National Obligations depot, bus terminal, bazaar and supermarket. Described as the only historic han in the city to survive with its original architecture, it was restored by Çorum Municipality with support from the Central Black Sea Development Agency. Today its upper floor houses the Çorum City Museum and the ground floor has venues serving local Çorum cuisine and a coffeehouse.",
  de="Spätosmanischer Holzrahmen-Han (19. Jh.) in Çorum, lange „Anadolu Oteli“; restauriert, heute oben Stadtmuseum, unten Lokale mit regionaler Küche.",
  es="Han otomano tardío de entramado de madera (siglo XIX) en Çorum, antiguo «Hotel Anatolia»; restaurado, hoy con el Museo de la Ciudad arriba y cocina local abajo.",
  ar="خان عثماني متأخر بهيكل خشبي (القرن 19) في تشوروم، عُرف بفندق الأناضول؛ رُمم ويضم اليوم متحف المدينة في الأعلى ومطاعم محلية في الأسفل.",
  zh="乔鲁姆19世纪晚期奥斯曼木构城市商馆，曾称“安纳托利亚旅馆”；修复后楼上为城市博物馆，楼下为地方风味餐馆。",
  hi="चोरुम में 19वीं सदी की लकड़ी के ढाँचे वाली उत्तर-उस्मानी सराय, कभी 'अनादोलु होटल'; पुनर्स्थापित, ऊपर नगर संग्रहालय, नीचे स्थानीय भोजन।",
  ja="チョルムの19世紀後期オスマン朝の木骨造の市内ハン。かつて「アナドル・ホテル」。修復後、上階は市立博物館、下階は郷土料理店。")),
dict(
 sid='Y1711', slug='incesu-kanyonu-ortakoy', name='İncesu (Kazankaya) Kanyonu', city='Çorum', region='Karadeniz',
 type='Kanyon', sub='Kanyon', lat=40.2702, lng=35.334, img=None, kod='DOGA',
 konum='Ortaköy, İncesu köyü (konum yaklaşık)', donem='Doğal Alan',
 n=_n('İncesu (Kazankaya) Canyon', 'İncesu-Schlucht', 'Cañón de İncesu', 'وادي إنجه سو', '因杰苏峡谷', 'इनजेसु घाटी', 'インジェス峡谷'),
 texts=dict(
  tr="İncesu Kanyonu, Yozgat'ın Aydıncık ilçesine bağlı Kazankaya köyünden başlayıp Çorum'un Ortaköy ilçesine bağlı İncesu köyüne kadar uzanan yaklaşık 12 kilometrelik bir kanyondur; Çorum'da İncesu, Yozgat'ta Kazankaya Kanyonu olarak anılır. Antik adı Skylax olan Çekerek Irmağı'nın aşındırmasıyla oluşan yarma vadide, iki yandaki kayalıklarda Helenistik döneme ait sur kalıntıları, halkın mağara dediği basamaklı su sarnıçları ve ahşap kiriş yuvaları görülür. İncesu tarafında 1.700 metre uzunluğunda bir yürüyüş platformu yapılmıştır; kanyon, Hitit başkenti Şapinuva ile birlikte gezilebilir ve Hitit Yolu yürüyüş rotası üzerindedir. Suyun yüksek olduğu dönemlerde rafting yapılabilir; aynı dönemde taşkın nedeniyle girişler geçici olarak kapatılabildiğinden ziyaret öncesi bilgi almak önerilir. İşaret noktası İncesu köyünü gösterir, yaklaşıktır.",
  en="İncesu Canyon runs for about 12 km from Kazankaya village in Aydıncık, Yozgat, to İncesu village in Ortaköy, Çorum; it is called İncesu in Çorum and Kazankaya Canyon in Yozgat. In this gorge cut by the Çekerek River, known in antiquity as the Skylax, the cliffs on either side show Hellenistic wall ruins, stepped water cisterns locally called caves, and sockets for wooden beams. A 1,700 m walking platform has been built on the İncesu side; the canyon can be combined with the Hittite capital Šapinuwa and lies on the Hittite Trail hiking route. Rafting is possible when the water is high, but entrances may be temporarily closed because of flooding at such times, so check before visiting. The map point marks İncesu village and is approximate.",
  de="Rund 12 km lange Schlucht des Çekerek zwischen Kazankaya (Yozgat) und İncesu (Çorum) mit hellenistischen Mauerresten und Zisternen; 1,7 km Steg, nahe Hethiterstadt Šapinuwa.",
  es="Cañón de unos 12 km del río Çekerek entre Kazankaya (Yozgat) e İncesu (Çorum), con murallas helenísticas y cisternas; pasarela de 1,7 km, cerca de la hitita Šapinuwa.",
  ar="وادٍ بطول نحو 12 كم لنهر تشكرك بين قازانقايا (يوزغات) وإنجه سو (تشوروم) بأطلال أسوار هلنستية وصهاريج؛ ممر مشاة 1.7 كم قرب شابينوا الحثية.",
  zh="约12公里长的切凯雷克河峡谷，连接约兹加特卡赞卡亚与乔鲁姆因杰苏，崖上有希腊化城墙与蓄水池遗迹；设1.7公里步道，近赫梯古都沙皮努瓦。",
  hi="कज़ानकाया (योज़गात) से इनजेसु (चोरुम) तक चेकेरेक नदी की लगभग 12 किमी घाटी; हेलेनिस्टिक दीवारें व कुंड, 1.7 किमी पैदल मंच, हित्ती नगर शापिनुवा पास।",
  ja="ヨズガトのカザンカヤからチョルムのインジェスへ続くチェケレク川の約12kmの峡谷。ヘレニズム期の城壁や貯水槽が残り、1.7kmの遊歩道、ヒッタイトの都シャピヌワも近い。")),
]
