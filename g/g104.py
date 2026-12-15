# 104. grup: Adana, Antalya (GPT 2-3. tur; doğrulandı 15.12.2026). Konum: OSM/Nominatim (Dim Çayı: dere noktası, yaklaşık).
# Kaynaklar: TDV İA, AA/Daily Sabah, Lonely Planet, Wikipedia, showcaves, CNN Türk, TRT, Kure, Yeni Ankara.
def _n(en, de, es, ar, zh, hi, ja):
    return dict(en=en, de=de, es=es, ar=ar, zh=zh, hi=hi, ja=ja)

K = [
dict(
 sid='Y1693', slug='akca-mescit-adana', name='Akça Mescit (Adana)', city='Adana', region='Akdeniz',
 type='Dini Yapı', sub='d_cami', lat=36.98542, lng=35.33035, img=None, kod='ACIK',
 konum='Seyhan, Ulucamii Mahallesi, Kızılay Caddesi', donem='Ramazanoğulları (15. yüzyıl)',
 n=_n('Akça Masjid (Adana)', 'Akça-Mescit (Adana)', 'Mezquita Akça (Adana)', 'مسجد آقجه (أضنة)', '阿克恰小清真寺（阿达纳）', 'अक्चा मस्जिद (अदाना)', 'アクチャ・メスジト（アダナ）'),
 texts=dict(
  tr="Akça Mescit, Adana'nın Seyhan ilçesinde, Ulu Camii'nin yaklaşık 50 metre kuzeyinde bulunan, Ramazanoğulları döneminden kalma küçük bir mesciddir. Pîrî Paşa'nın 1540–41 tarihli vakfiyesinde asıl adı Akça Ahmed Mescidi olarak geçer; kitabesine göre 1409 yılında, Ramazanoğullarından Şehâbeddin Ahmed Bey zamanında yapıldığı kabul edilir ve kentin en eski dini yapılarından biri sayılır. Dıştan 9,60 x 9,60 metre ölçülerindeki kubbeli harim, kuzey ve batıdan 3,20 metre genişliğinde sundurmalı bir son cemaat yeriyle çevrilidir. Geç bir tarihte Selçuklu süsleme anlayışını sürdürmesi ve son cemaat yerinin binanın batısında yer alması ile dikkat çeker; taç kapısı ve mihrabı özgün süslemeleriyle bilinir. Ulu Camii, Yağ Camii ve Büyük Saat Kulesi ile aynı tarihi çarşı dokusu içindedir.",
  en="Akça Masjid is a small mosque from the Ramazanid period in the Seyhan district of Adana, about 50 m north of the Great Mosque. Pîrî Pasha's endowment deed of 1540–41 records its original name as the Akça Ahmed Masjid; according to its inscription it is dated to 1409, in the time of the Ramazanid ruler Şehâbeddin Ahmed Bey, and it is counted among the city's oldest religious buildings. Its domed prayer hall, 9.60 by 9.60 m outside, is wrapped on the north and west by a porch 3.20 m wide. It is notable for continuing Seljuk decorative tradition at a late date and for placing its porch on the west side; its portal and mihrab are known for their original ornament. It stands in the same historic bazaar quarter as the Great Mosque, the Yağ Mosque and the Great Clock Tower.",
  de="Kleine Moschee der Ramazaniden (1409) nördlich der Großen Moschee von Adana; Kuppelraum mit seldschukisch geprägtem Portal und Mihrab, eines der ältesten Gotteshäuser der Stadt.",
  es="Pequeña mezquita ramazánida (1409) al norte de la Gran Mezquita de Adana; sala con cúpula, portada y mihrab de tradición selyúcida, de los templos más antiguos de la ciudad.",
  ar="مسجد صغير من عهد بني رمضان (1409) شمال الجامع الكبير في أضنة؛ قاعة مقببة وبوابة ومحراب بزخارف سلجوقية الطابع، من أقدم المباني الدينية في المدينة.",
  zh="阿达纳大清真寺以北的拉马赞王朝小清真寺（1409年），圆顶礼拜殿，门楼与米哈拉布延续塞尔柱装饰，是城中最古老的宗教建筑之一。",
  hi="अदाना की बड़ी मस्जिद के उत्तर में रमज़ानोग्लू काल की छोटी मस्जिद (1409); गुंबददार कक्ष, सेल्जुक शैली का द्वार और मिहराब, शहर के सबसे पुराने धार्मिक भवनों में।",
  ja="アダナ大モスクの北にあるラマザン侯国時代の小モスク（1409年）。ドームの礼拝室とセルジューク風の門・ミフラーブを持つ、市内最古級の宗教建築。")),
dict(
 sid='Y1694', slug='kup-selaleleri-aladag', name='Küp Şelaleleri', city='Adana', region='Akdeniz',
 type='Şelale', sub='Şelale', lat=37.68996, lng=35.50294, img=None, kod='DOGA',
 konum='Aladağ, Küp Mahallesi', donem='Doğal Alan',
 n=_n('Küp Waterfalls', 'Küp-Wasserfälle', 'Cascadas de Küp', 'شلالات كوب', '屈普瀑布群', 'क्युप झरने', 'キュプ滝群'),
 texts=dict(
  tr="Küp Şelaleleri, Adana'nın Aladağ ilçesine bağlı Küp Mahallesi sınırlarında, Toros Dağları'nın güney yamaçlarında yer alan bir şelale dizisidir. İlçe merkezine yaklaşık 37 kilometre uzaklıktaki alanda, Toros zirvelerinden gelen buz gibi sularla beslenen 10 şelale ve aralarında oluşan küçük göletler bulunur. Yaz aylarında Çukurova'nın sıcak ve nemli havasından kaçmak isteyenlerin uğrak noktasıdır; çevresi yaban hayatı ve orman dokusuyla da dikkat çeker. Aladağ'ın Yedigöze Orman Parkı ve Meydan Kalesi gibi diğer doğal ve tarihi alanlarıyla birlikte gezilebilir. Göletlerde suyun derin ve çok soğuk olması nedeniyle geçmişte boğulma olayları yaşanmıştır; suya girerken dikkatli olunmalı, uyarı levhalarına uyulmalıdır.",
  en="The Küp Waterfalls are a chain of falls in the Küp neighbourhood of Aladağ district, Adana, on the southern slopes of the Taurus Mountains. About 37 km from the district centre, the site has 10 waterfalls fed by ice-cold water from the Taurus peaks, with small pools between them. In summer it is a favourite escape from the hot, humid Çukurova plain, and its surroundings are noted for wildlife and forest. It can be combined with other natural and historic sites of Aladağ such as the Yedigöze Forest Park and Meydan Castle. Drownings have occurred in the past because the pools are deep and very cold, so take care when entering the water and follow the warning signs.",
  de="Kette von zehn Wasserfällen im Taurus bei Aladağ (Adana), gespeist von eiskaltem Schmelzwasser; beliebte Sommerfrische – Vorsicht beim Baden in den tiefen Becken.",
  es="Cadena de diez cascadas en los Tauro, en Aladağ (Adana), alimentadas por agua helada; refugio estival popular; precaución al bañarse en las pozas profundas.",
  ar="سلسلة من عشرة شلالات في جبال طوروس في علاداغ (أضنة) تغذيها مياه جليدية؛ مقصد صيفي شائع، مع الحذر عند السباحة في البرك العميقة.",
  zh="阿达纳省阿拉达厄县托罗斯山中由冰冷雪水汇成的十级瀑布群，夏季避暑胜地；深潭水冷，下水需谨慎。",
  hi="अदाना के अलादाग़ में टॉरस पर्वत पर बर्फ़ीले पानी से बने दस झरनों की शृंखला; गर्मियों का लोकप्रिय स्थल, गहरे कुंडों में सावधानी रखें।",
  ja="アダナ県アラダー郡、タウルス山脈の冷たい雪解け水がつくる10段の滝。夏の避暑地として人気だが、深い滝つぼでの水遊びは要注意。")),
dict(
 sid='Y1695', slug='sapadere-kanyonu', name='Sapadere Kanyonu', city='Antalya', region='Akdeniz',
 type='Kanyon', sub='Kanyon', lat=36.53021, lng=32.31448, img=None, kod='DOGA',
 konum='Alanya, Sapadere Mahallesi', donem='Doğal Alan',
 n=_n('Sapadere Canyon', 'Sapadere-Schlucht', 'Cañón de Sapadere', 'وادي سابادره', '萨帕德雷峡谷', 'सापादेरे घाटी', 'サパデレ峡谷'),
 texts=dict(
  tr="Sapadere Kanyonu, Antalya'nın Alanya ilçesinde, Sapadere Mahallesi yakınında, Alanya merkezine yaklaşık 40–45 kilometre uzaklıkta bulunan bir kanyondur. Alanya–Gazipaşa karayolundan Demirtaş'a ayrılan asfalt yolla ulaşılan kanyon, 2008'de Alanya Kaymakamlığı tarafından, çevreye etkisi en aza indirilmeye çalışılan ahşap bir yürüyüş yolu yapılarak ziyarete açılmıştır. Yaklaşık 750 metre boyunca kaya duvarları arasında ilerleyen yürüyüş yolu, yol boyunca sıralanan küçük şelaleler ve göletlerle sonda büyük bir şelaleye ulaşır; kanyon duvarlarının yüksekliği yaklaşık 400 metreye çıkar. Suyu yaz aylarında bile çok soğuktur. Giriş ücretlidir; girişte ve yol üzerinde yöre halkının işlettiği gözlemeci ve lokantalar bulunur. Alanya'dan Dim Çayı ve Dim Mağarası ile birlikte günübirlik gezilere sıkça dahil edilir.",
  en="Sapadere Canyon lies near the village of Sapadere in Alanya, Antalya, about 40–45 km from the centre of Alanya. Reached by the paved road that leaves the Alanya–Gazipaşa highway for Demirtaş, it was opened to visitors in 2008 by the Alanya District Governorship, with a wooden walkway built to keep its impact on the environment low. The walkway runs about 750 m between rock walls, past small cascades and pools, to a large waterfall at the end; the canyon walls rise to around 400 m. The water stays very cold even in summer. Admission is charged, and there are village-run gözleme stands and restaurants at the entrance and along the road. It is often combined with the Dim River and Dim Cave on day trips from Alanya.",
  de="Schlucht bei Alanya mit 750 m langem Holzsteg (seit 2008) zwischen bis zu 400 m hohen Felswänden zu einem Wasserfall; eiskaltes Wasser, Eintritt.",
  es="Cañón cerca de Alanya con una pasarela de madera de 750 m (desde 2008) entre paredes de hasta 400 m hasta una cascada; agua helada, con entrada.",
  ar="وادٍ قرب ألانيا بممر خشبي طوله 750 م (منذ 2008) بين جدران صخرية حتى 400 م يصل إلى شلال؛ مياه باردة جدًا والدخول برسوم.",
  zh="阿兰亚附近的峡谷，2008年起开放750米木栈道，穿行于高约400米的岩壁间直达瀑布，水极冰凉，收费入园。",
  hi="अलान्या के पास घाटी; 2008 से 750 मीटर लंबा लकड़ी का पथ लगभग 400 मीटर ऊँची चट्टानों के बीच झरने तक; बहुत ठंडा पानी, प्रवेश शुल्क।",
  ja="アランヤ近郊の峡谷。2008年整備の750mの木道が高さ約400mの岩壁の間を滝まで続く。水は非常に冷たく、入場は有料。")),
dict(
 sid='Y1696', slug='ucansu-selalesi-gundogmus', name='Uçansu Şelalesi (Gündoğmuş)', city='Antalya', region='Akdeniz',
 type='Şelale', sub='Şelale', lat=36.75749, lng=32.15328, img=None, kod='DOGA',
 konum='Gündoğmuş, Kayabükü', donem='Doğal Alan',
 n=_n('Uçansu Waterfall (Gündoğmuş)', 'Uçansu-Wasserfall', 'Cascada de Uçansu', 'شلال أوتشانسو', '乌昌苏瀑布', 'उचानसु झरना', 'ウチャンス滝'),
 texts=dict(
  tr="Uçansu Şelalesi, Antalya'nın Gündoğmuş ilçesinde, Kayabükü yakınında, Toros Dağları'nın yükseklerinde bulunan bir şelaledir. Akdağ ve Geyik dağlarından gelen kar sularıyla beslenen şelale, yaklaşık 50 metre yükseklikten üç kol hâlinde dökülür; dik bir düşüşten çok kaya yüzeyleri boyunca süzülerek akması nedeniyle 'Uçansu' adıyla anılır. Bölgede yaz aylarında bile hava sıcaklığının 15 dereceyi pek geçmediği belirtilir; bu yüzden sıcaktan kaçmak isteyenlerin uğrak yeridir. Şelalenin suları Alara Çayı'nı oluşturarak çevredeki kırsal alanları besler ve Akdeniz'e ulaşır. Debisi mevsime göre değişir; kurak dönemlerde su çok azalabilir, en gösterişli olduğu dönem karların eridiği ilkbahardır. Antalya'da aynı adı taşıyan başka şelaleler de bulunduğundan (Serik'teki Yukarı ve Aşağı Uçansu gibi) yol tarifinde ilçe adına dikkat edilmelidir.",
  en="Uçansu Waterfall is high in the Taurus Mountains near Kayabükü in the Gündoğmuş district of Antalya. Fed by snowmelt from the Akdağ and Geyik mountains, it falls about 50 m in three branches; because the water glides down the rock faces rather than plunging, it is called Uçansu, 'flying water'. Air temperatures there are said to rarely exceed 15°C even in summer, making it a popular escape from the heat. Its waters form the Alara Stream, which feeds the surrounding countryside on its way to the Mediterranean. Flow varies by season and can drop very low in dry spells; it is most impressive in spring when the snow melts. Other waterfalls in Antalya share the name, such as the Upper and Lower Uçansu in Serik, so check the district when looking up directions.",
  de="Rund 50 m hoher, dreiarmiger Wasserfall im Taurus bei Gündoğmuş, gespeist von Schmelzwasser; Quelle des Alara-Bachs, im Sommer kühl, im Frühjahr am wasserreichsten.",
  es="Cascada de unos 50 m en tres brazos en los Tauro, cerca de Gündoğmuş, alimentada por el deshielo; origen del arroyo Alara, fresca en verano y más caudalosa en primavera.",
  ar="شلال بارتفاع نحو 50 م بثلاثة أفرع في جبال طوروس قرب غوندوغموش تغذيه مياه الثلوج؛ منبع جدول ألارا، بارد صيفًا وأغزر في الربيع.",
  zh="安塔利亚贡多乌穆什托罗斯山中约50米高、分三股飞泻的瀑布，雪水补给，为阿拉拉溪源头，夏季凉爽，春季水量最盛。",
  hi="गुंदोग़मुश के पास टॉरस पर्वत पर लगभग 50 मीटर ऊँचा तीन धाराओं वाला झरना, बर्फ़ के पानी से; अलारा धारा का स्रोत, गर्मियों में ठंडा।",
  ja="アンタルヤ県ギュンドームシュのタウルス山中にある高さ約50mの三筋の滝。雪解け水が源でアラーラ川となり、夏も涼しく春が最も水量豊富。")),
dict(
 sid='Y1697', slug='dim-cayi-alanya', name='Dim Çayı', city='Antalya', region='Akdeniz',
 type='Akarsu', sub='Akarsu', lat=36.55604, lng=32.19412, img=None, kod='DOGA',
 konum='Alanya, Dim Vadisi (konum yaklaşık)', donem='Doğal Alan',
 n=_n('Dim River', 'Fluss Dim', 'Río Dim', 'نهر ديم', '迪姆河', 'दिम नदी', 'ディム川'),
 texts=dict(
  tr="Dim Çayı, Antalya'nın Alanya ilçesinde, Toros Dağları'nın eteklerinden doğup yaklaşık 60 kilometrelik bir yolculuğun ardından Alanya'nın doğusunda Tosmur–Kestel arasında Akdeniz'e dökülen bir akarsudur. Adını da veren Dim Alacami köyü yakınlarındaki kaynaktan beslenen çay, ormanlık bir vadi boyunca akar. Vadinin alt kesiminde, buz gibi suyun içine kurulan masalarıyla ünlü çok sayıda lokanta ve mesire alanı bulunur; yaz aylarında serinlemek, yüzmek ve kahvaltı etmek isteyenlerin gözde yeridir, çayda rafting de yapılır. 2007'de tamamlanan Dim Barajı Alanya'ya içme suyu ve elektrik sağlar; vadide ayrıca ziyarete açık Dim Mağarası bulunur. Alanya merkezine kısa mesafede olan vadi, Sapadere Kanyonu ile birlikte günübirlik gezilere sıkça dahil edilir. İşaret noktası vadideki dere yatağını gösterir, yaklaşıktır.",
  en="The Dim River rises in the foothills of the Taurus Mountains in the Alanya district of Antalya and, after a journey of about 60 km, reaches the Mediterranean east of Alanya between Tosmur and Kestel. Fed by a spring near the village of Dim Alacami, which gives it its name, it flows through a wooded valley. The lower valley is lined with restaurants and picnic spots known for tables set right in the ice-cold water; in summer it is a favourite place to cool off, swim and have breakfast, and rafting is also offered. The Dim Dam, completed in 2007, supplies Alanya with drinking water and electricity, and the valley also has the show cave of Dim Cave. Close to central Alanya, the valley is often combined with Sapadere Canyon on day trips. The map point marks the riverbed in the valley and is approximate.",
  de="Rund 60 km langer Fluss bei Alanya mit kühlem Wasser; im Tal Restaurants mit Tischen im Fluss, Baden und Rafting; Dim-Talsperre (2007) und Dim-Höhle in der Nähe.",
  es="Río de unos 60 km cerca de Alanya de aguas frías; restaurantes con mesas en el agua, baño y rafting; presa de Dim (2007) y cueva de Dim cercanas.",
  ar="نهر بطول نحو 60 كم قرب ألانيا بمياه باردة؛ مطاعم بطاولات داخل الماء وسباحة وتجديف؛ وقربه سد ديم (2007) ومغارة ديم.",
  zh="阿兰亚附近长约60公里的冰凉河流，河谷餐馆把餐桌摆在水中，可游泳、漂流；附近有迪姆水坝（2007年）与迪姆洞。",
  hi="अलान्या के पास लगभग 60 किमी लंबी ठंडे पानी की नदी; पानी में रखी मेज़ों वाले भोजनालय, तैराकी और राफ़्टिंग; पास में दिम बाँध (2007) और दिम गुफा।",
  ja="アランヤ近郊を流れる全長約60kmの冷たい川。水中にテーブルを置く食堂が並び、水遊びやラフティングも。近くにディム・ダム（2007年）とディム洞窟。")),
dict(
 sid='Y1698', slug='bahri-pasa-cesmesi-adana', name='Bahri Paşa Çeşmesi', city='Adana', region='Akdeniz',
 type='Kale & Tarihi Yapı', sub='k_anit', lat=36.99612, lng=35.3243, img=None, kod='ACIK',
 konum='Seyhan, Kurtuluş Mahallesi, Atatürk Parkı (Cumhuriyet Caddesi)', donem='Osmanlı (1901)',
 n=_n('Bahri Pasha Fountain', 'Bahri-Pascha-Brunnen', 'Fuente de Bahri Pasha', 'سبيل بحري باشا', '巴赫里帕夏喷泉', 'बहरी पाशा फ़व्वारा', 'バフリ・パシャの泉'),
 texts=dict(
  tr="Bahri Paşa Çeşmesi, Adana'nın Seyhan ilçesinde, Atatürk Parkı'nda bulunan anıtsal bir Osmanlı çeşmesidir. 1901 yılında, Sultan II. Abdülhamid'in tahta çıkışının 25. yılı anısına, dönemin Adana Valisi Bahri Paşa'nın girişimiyle yaptırılmış ve onun adıyla anılmaya başlanmıştır. Geç Osmanlı döneminin eklektik sanat anlayışını yansıtan yapı, kentin bu dönemdeki imar faaliyetlerinin simgelerinden biridir; Bahri Paşa'nın valiliği (1899–1908) sırasında Taşköprü'nün kaldırım taşları da döşenmiştir. Çeşme, 20. yüzyıl başına ait kartpostallarda eski Kuruköprü Meydanı'nda görülür. Kent merkezinde, açık alanda olduğundan serbestçe görülebilir; Kuruköprü Anıt Müzesi ve tarihi Adana evleri yakınındadır.",
  en="The Bahri Pasha Fountain is a monumental Ottoman fountain in Atatürk Park in the Seyhan district of Adana. It was built in 1901 to mark the 25th anniversary of Sultan Abdülhamid II's accession, on the initiative of the governor of Adana, Bahri Pasha, after whom it is named. Reflecting the eclectic style of the late Ottoman period, it is one of the landmarks of the city's building works of that era; during Bahri Pasha's governorship (1899–1908) the cobblestone paving of the Stone Bridge was also laid. Early 20th-century postcards show the fountain on the old Kuruköprü Square. Standing in the open in the city centre, it can be viewed freely and is close to the Kuruköprü Memorial Museum and historic Adana houses.",
  de="Monumentaler spätosmanischer Brunnen von 1901 im Atatürk-Park von Adana, errichtet zum 25. Thronjubiläum Abdülhamids II. auf Initiative von Gouverneur Bahri Pascha.",
  es="Fuente monumental otomana tardía de 1901 en el parque Atatürk de Adana, erigida por el 25.º aniversario de Abdülhamid II por iniciativa del gobernador Bahri Pasha.",
  ar="سبيل عثماني متأخر ضخم من عام 1901 في حديقة أتاتورك بأضنة، شُيّد في اليوبيل الفضي لجلوس عبد الحميد الثاني بمبادرة الوالي بحري باشا.",
  zh="阿达纳阿塔图尔克公园内的晚期奥斯曼纪念性喷泉（1901年），由总督巴赫里帕夏为纪念阿卜杜勒哈米德二世登基25周年而建。",
  hi="अदाना के अतातुर्क पार्क में 1901 का स्मारकीय उत्तर-उस्मानी फ़व्वारा, अब्दुलहमीद द्वितीय की गद्दी की 25वीं वर्षगाँठ पर गवर्नर बहरी पाशा द्वारा।",
  ja="アダナのアタテュルク公園にある1901年の後期オスマン様式の記念泉。アブデュルハミト2世即位25周年に総督バフリ・パシャが建立。")),
dict(
 sid='Y1699', slug='adana-sinema-muzesi', name='Adana Sinema Müzesi', city='Adana', region='Akdeniz',
 type='Müze', sub='m_tem', lat=36.98846, lng=35.33193, img=None, kod='DIGER',
 konum='Seyhan, Kayalıbağ Mahallesi, Seyhan Caddesi No:35', donem='Cumhuriyet',
 n=_n('Adana Cinema Museum', 'Kinomuseum Adana', 'Museo del Cine de Adana', 'متحف السينما في أضنة', '阿达纳电影博物馆', 'अदाना सिनेमा संग्रहालय', 'アダナ映画博物館'),
 texts=dict(
  tr="Adana Sinema Müzesi, Seyhan Nehri'nin batı yakasında, Seyhan Caddesi üzerinde restore edilmiş tarihi bir Adana evinde, Adana Büyükşehir Belediyesi tarafından kurulan bir müzedir. 23 Eylül 2011'de açılan müze, Türk sinemasına katkı veren Adanalı oyuncu, yönetmen, yapımcı ve yazarları tanıtmayı ve Çukurova'nın sinema tarihini yaşatmayı amaçlar. İki katlı müzenin zemin katında sinema afişleri, üst katında ise Yılmaz Güney'e ayrılmış, fotoğraflarının, film afişlerinin ve kişisel eşyalarının sergilendiği bir oda bulunur; Yılmaz Güney, ressam Abidin Dino ve yazar Orhan Kemal'in gerçek boyutlu figürleri de yer alır. Altın Koza Odası'nda belediyenin düzenlediği Altın Koza Film Festivali'nin geçmişi anlatılır; Çukurova'da çekilmiş filmlerin gösterildiği bir oda da vardır. Taşköprü ve Kuruköprü yakınındadır.",
  en="The Adana Cinema Museum was set up by Adana Metropolitan Municipality in a restored historic Adana house on Seyhan Street, on the west bank of the Seyhan River. Opened on 23 September 2011, it introduces the actors, directors, producers and writers from Adana who contributed to Turkish cinema and keeps alive the film history of Çukurova. On the ground floor of the two-storey house are film posters; upstairs a room is devoted to Yılmaz Güney, with his photographs, film posters and personal belongings, and there are life-size figures of Yılmaz Güney, the painter Abidin Dino and the writer Orhan Kemal. The Golden Boll Room tells the history of the municipality's Golden Boll Film Festival, and another room screens films shot in Çukurova. It is close to the Stone Bridge and Kuruköprü.",
  de="Kinomuseum der Stadt Adana in einem restaurierten Adana-Haus (seit 2011); Filmplakate, Raum für Yılmaz Güney, lebensgroße Figuren und Geschichte des Altın-Koza-Festivals.",
  es="Museo del cine de Adana en una casa tradicional restaurada (desde 2011); carteles, sala de Yılmaz Güney, figuras a tamaño real e historia del festival Altın Koza.",
  ar="متحف السينما في أضنة داخل بيت تقليدي مرمم (منذ 2011)؛ ملصقات أفلام وغرفة يلماز غوناي وتماثيل بالحجم الطبيعي وتاريخ مهرجان القطنة الذهبية.",
  zh="阿达纳市政府在修复老宅中开设的电影博物馆（2011年），展出电影海报、伊尔马兹·居内伊专室、真人大小塑像及金棉花电影节历史。",
  hi="पुनर्स्थापित पारंपरिक अदाना घर में सिनेमा संग्रहालय (2011 से); फ़िल्म पोस्टर, यिलमाज़ ग्युने कक्ष, आदमक़द आकृतियाँ और अल्तिन कोज़ा महोत्सव का इतिहास।",
  ja="修復された伝統家屋を使ったアダナ市の映画博物館（2011年開館）。映画ポスター、ユルマズ・ギュネイの部屋、等身大像、黄金の繭映画祭の歴史を展示。")),
]
