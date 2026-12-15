# 90. grup: Amasya, Gümüşhane, Artvin, Trabzon (GPT 2. tur; doğrulandı 15.12.2026)
# Konumlar: OpenStreetMap/Nominatim. Kaynaklar: Amasya İKTM, Wikipedia, AA, Kure, GoTürkiye, Trabzonspor.
def _n(en, de, es, ar, zh, hi, ja):
    return dict(en=en, de=de, es=es, ar=ar, zh=zh, hi=hi, ja=ja)

K = [
dict(
 sid='Y1640', slug='boraboy-golu-tabiat-parki', name='Boraboy Gölü Tabiat Parkı', city='Amasya', region='Karadeniz',
 type='Göl', sub='Göl', lat=40.80374, lng=36.15431, img=None, kod='DOGA',
 konum='Taşova, Boraboy köyü', donem='Doğal Alan',
 n=_n('Lake Boraboy Nature Park', 'Naturpark Boraboy-See', 'Parque Natural del Lago Boraboy', 'منتزه بحيرة بورابوي الطبيعي', '博拉博伊湖自然公园', 'बोराबोय झील प्रकृति उद्यान', 'ボラボイ湖自然公園'),
 texts=dict(
  tr="Boraboy Gölü, Amasya'nın Taşova ilçesinde, Boraboy köyünün batısında, ilçe merkezine yaklaşık 21, Amasya'ya yaklaşık 62 kilometre uzaklıkta, deniz seviyesinden yaklaşık 1.050 metre yükseklikte yer alır. Halk arasında krater gölü sanılsa da aslında küçük bir akarsuyun önünün heyelan yıkıntılarıyla tıkanmasıyla oluşmuş bir set gölüdür. Yaklaşık 750 metre uzunluğundaki göl, doğuda 100, batıda 200 metre kadar genişler; en derin noktası 11 metre civarındadır. Çam, kayın ve gürgen ormanlarıyla çevrili göl, 1. ve 3. derece doğal sit alanıdır ve tabiat parkı olarak düzenlenmiştir. Parkta piknik alanları, otopark, restoran ve bungalov konaklama imkânı bulunur. Göl her mevsim ayrı bir görünüme bürünür: sonbaharda ormanın sarı, turuncu ve yeşil tonları suya yansır, kışın yüzeyi donabilir. Ulaşım Amasya–Taşova karayolu ya da Samsun'un Ladik ilçesi yönünden sağlanır.",
  en="Lake Boraboy lies west of Boraboy village in the Taşova district of Amasya, about 21 km from Taşova and 62 km from Amasya, at roughly 1,050 m above sea level. Though often thought to be a crater lake, it is in fact a dam lake formed when a small stream was blocked by landslide debris. About 750 m long, it widens to around 100 m in the east and 200 m in the west, with a maximum depth of about 11 m. Surrounded by pine, beech and hornbeam forest, it is a first- and third-degree natural protected site and is laid out as a nature park with picnic areas, parking, a restaurant and bungalow accommodation. The lake changes with the seasons: in autumn the forest's yellows, oranges and greens are reflected in the water, and in winter its surface can freeze. It is reached via the Amasya–Taşova road or from Ladik in Samsun.",
  de="Durch einen Bergsturz aufgestauter Waldsee (ca. 1050 m) bei Taşova (Amasya); Naturpark mit Picknickplätzen, Restaurant und Bungalows, besonders schön im Herbst.",
  es="Lago de origen por deslizamiento (unos 1050 m) cerca de Taşova (Amasya), rodeado de bosque; parque natural con merenderos, restaurante y bungalós; precioso en otoño.",
  ar="بحيرة سدّية تكوّنت بانهيار أرضي (نحو 1050 م) قرب طاش أوفا (أماسيا)، تحيط بها الغابات؛ منتزه طبيعي بمناطق نزهة ومطعم وأكواخ، وأجمل ما تكون في الخريف.",
  zh="阿马西亚省塔什奥瓦附近由滑坡堵塞形成的森林湖（海拔约1050米），设有自然公园、野餐区、餐厅和小木屋，秋景尤佳。",
  hi="अमास्या के ताशोवा के पास भूस्खलन से बनी वन-झील (लगभग 1050 मी); पिकनिक स्थल, रेस्तराँ और बंगलों वाला प्रकृति उद्यान, पतझड़ में विशेष सुंदर।",
  ja="アマスヤ県タショヴァ近く、地すべりでせき止められてできた森の湖（標高約1050m）。ピクニック場やレストラン、バンガローのある自然公園で、秋の紅葉が美しい。")),
dict(
 sid='Y1641', slug='imera-manastiri', name='İmera Manastırı', city='Gümüşhane', region='Karadeniz',
 type='Dini Yapı', sub='d_kilise', lat=40.53535, lng=39.58683, img=None, kod='ACIK',
 konum='Merkez, Olucak (İmera) köyü', donem='Geç Orta Çağ (1350)',
 n=_n('Imera Monastery', 'Kloster Imera', 'Monasterio de Imera', 'دير إيميرا', '伊梅拉修道院', 'इमेरा मठ', 'イメラ修道院'),
 texts=dict(
  tr="İmera Manastırı, Gümüşhane merkeze bağlı, eski adı İmera olan Olucak köyü sınırlarında, il merkezine yaklaşık 38 kilometre uzaklıkta yer alır. Yazılı kaynaklara göre 1350 yılında inşa edilen manastır, Vaftizci Yahya'ya (Ayios Ioannis Prodromos) adanmış bir Ortodoks yapısıdır. Gotik etkiler taşıyan mimarisi, alışılmışın aksine girişinin doğu yönünde bulunması ve iç mekândaki özgün aydınlatma tekniğiyle Doğu Karadeniz'in önemli inanç yapıları arasında sayılır. Manastır yalnızca ibadet için değil, ruhban eğitimi ve el yazmalarının üretimi ile saklanması için de kullanılmıştır; çevresindeki yardımcı yapıların izleri hâlâ seçilebilir. Uzun yıllar doğal tahribat ve insan müdahaleleriyle harap düşen yapının çatısı, eksik taşları, hasarlı bir sütunu ve kapısı 2020'de tamamlanan kısmi restorasyonla onarılmıştır. Manastır, Krom Vadisi ve Santa Antik Kenti ile birlikte Gümüşhane'nin kültür turizmi rotasında yer alır; Krom'dan İmera'ya uzanan tarihi yol da yürüyüş rotası olarak kullanılmaktadır.",
  en="The Imera Monastery is in Olucak village (formerly Imera), about 38 km from the centre of Gümüşhane. According to written sources it was built in 1350, and it is an Orthodox foundation dedicated to St John the Baptist (Ioannis Prodromos). Its architecture shows Gothic influences, its entrance unusually faces east, and its interior uses a distinctive lighting technique, making it one of the notable religious buildings of the eastern Black Sea. The monastery served not only for worship but also for training clergy and producing and keeping manuscripts, and traces of ancillary buildings can still be seen around it. Long left to natural decay and human damage, it had its roof, missing stones, a damaged column and its door repaired in a partial restoration completed in 2020. Together with the Krom Valley and the ancient settlement of Santa, it is on Gümüşhane's cultural tourism route, and the historic path from Krom to Imera is used as a hiking route.",
  de="Orthodoxes Kloster von 1350 in Olucak (Gümüşhane), Johannes dem Täufer geweiht, mit Ostportal und gotischen Einflüssen; 2020 teilweise restauriert.",
  es="Monasterio ortodoxo de 1350 en Olucak (Gümüşhane), dedicado a San Juan Bautista, con entrada al este e influencias góticas; restaurado parcialmente en 2020.",
  ar="دير أرثوذكسي من عام 1350 في قرية أولوجاك (غوموشهانة) مكرّس للقديس يوحنا المعمدان، بمدخل شرقي وتأثيرات قوطية؛ رُمّم جزئيًا عام 2020.",
  zh="位于居米什哈内奥卢贾克村、建于1350年的东正教修道院，献给施洗约翰，入口朝东并带哥特影响；2020年完成部分修复。",
  hi="गुमुशहाने के ओलुजाक गाँव में 1350 का ऑर्थोडॉक्स मठ, जॉन द बैप्टिस्ट को समर्पित, पूर्वमुखी प्रवेश और गॉथिक प्रभाव; 2020 में आंशिक जीर्णोद्धार।",
  ja="ギュミュシュハネ県オルジャク村にある1350年建立の正教会修道院。洗礼者ヨハネに献げられ、東向きの入口とゴシックの影響が特徴。2020年に部分修復。")),
dict(
 sid='Y1642', slug='atabari-kayak-merkezi', name='Atabarı Kayak Merkezi', city='Artvin', region='Karadeniz',
 type='Kayak Merkezi', sub='Kayak Merkezi', lat=41.14055, lng=41.76814, img=None, kod='KAYAK',
 konum='Merkez, Mersivan Yaylası', donem='Doğal Alan',
 n=_n('Atabarı Ski Centre', 'Skizentrum Atabarı', 'Estación de esquí de Atabarı', 'مركز أتاباري للتزلج', '阿塔巴勒滑雪中心', 'अताबारी स्की केंद्र', 'アタバル・スキーセンター'),
 texts=dict(
  tr="Atabarı Kayak Merkezi, Artvin kent merkezine yaklaşık 18 kilometre uzaklıkta, Mersivan Dağı'nın eteklerindeki Mersivan Yaylası'nda, yaklaşık 1.800–2.200 metre rakımlar arasında yer alır. Köknar ve çam ormanları arasındaki, rüzgâr almayan pistleriyle Doğu Karadeniz'in önemli kış turizmi noktalarından biridir; merkezde telesiyej, teleski ve gondol tesisleri bulunur. Kent merkezine yarım saatlik mesafede olması, günübirlik kayak için büyük kolaylık sağlar. Sezon kar durumuna göre genellikle aralık sonu ya da ocakta açılır ve uygun yıllarda nisan sonuna kadar sürer; tesis Artvin Gençlik ve Spor İl Müdürlüğü tarafından işletilir. Kar festivali, hamsi şenliği ve geleneksel kızak şampiyonası gibi etkinliklere de ev sahipliği yapar. Yaklaşık 10 kilometre ötedeki Kafkasör Turizm Merkezi konaklama ve yeme-içme seçenekleri sunar. Ziyaret öncesinde pistlerin açık olup olmadığının ve yol durumunun kontrol edilmesi önerilir.",
  en="Atabarı Ski Centre is on the Mersivan Plateau below Mount Mersivan, about 18 km from Artvin city centre, at altitudes of roughly 1,800–2,200 m. With sheltered runs among fir and pine forest, it is one of the main winter tourism spots of the eastern Black Sea, equipped with a chairlift, a T-bar and a gondola. Being only half an hour from the city makes it ideal for day skiing. Depending on snow, the season usually opens in late December or January and, in good years, lasts until the end of April; the facility is run by the Artvin Provincial Directorate of Youth and Sports. It also hosts events such as a snow festival, an anchovy festival and a traditional sledging championship. Kafkasör Tourism Centre, about 10 km away, offers accommodation and food. Check that the runs are open and the road conditions before visiting.",
  de="Skigebiet auf dem Mersivan-Plateau, 18 km von Artvin, mit windgeschützten Pisten im Nadelwald, Sessellift und Gondel; Saison meist Dezember/Januar bis April.",
  es="Estación de esquí en la meseta de Mersivan, a 18 km de Artvin, con pistas protegidas entre coníferas, telesilla y telecabina; temporada de diciembre/enero a abril.",
  ar="مركز تزلج على هضبة مرسيفان على بعد 18 كم من أرتفين، بمسارات محمية بين الغابات وتلفريك؛ الموسم عادة من ديسمبر/يناير حتى أبريل.",
  zh="位于阿尔特温以南18公里梅尔西万高原的滑雪场，雪道隐于针叶林间避风，设吊椅和缆车；雪季通常从12月或1月至4月。",
  hi="आर्टविन से 18 किमी दूर मेरसिवान पठार पर स्की केंद्र, शंकुधारी वन में हवा से सुरक्षित ढलानें, चेयरलिफ्ट और गोंडोला; मौसम प्रायः दिसंबर/जनवरी से अप्रैल।",
  ja="アルトヴィンから18kmのメルスィヴァン高原にあるスキー場。針葉樹林に守られたゲレンデにチェアリフトとゴンドラ。シーズンは例年12〜1月から4月。")),
dict(
 sid='Y1643', slug='trabzonspor-samil-ekinci-muzesi', name='Trabzonspor Şamil Ekinci Müzesi', city='Trabzon', region='Karadeniz',
 type='Müze', sub='m_tem', lat=41.00617, lng=39.72784, img=None, kod='OZEL',
 konum='Ortahisar, Kemerkaya Mahallesi', donem='Cumhuriyet',
 n=_n('Trabzonspor Şamil Ekinci Museum', 'Trabzonspor-Museum Şamil Ekinci', 'Museo Şamil Ekinci del Trabzonspor', 'متحف شامل أكينجي لنادي طرابزون سبور', '特拉布宗体育沙米尔·埃金吉博物馆', 'ट्राबज़ोनस्पोर शामिल एकिंजी संग्रहालय', 'トラブゾンスポル・シャミル・エキンジ博物館'),
 texts=dict(
  tr="Trabzonspor Şamil Ekinci Müzesi, Trabzon'un Ortahisar ilçesine bağlı Kemerkaya Mahallesi'nde, kentin futbol kulübü Trabzonspor'un tarihini ve başarılarını anlatan kulüp müzesidir. Adını kulübün eski başkanlarından Mustafa Şamil Ekinci'den alır. Müzede Trabzon'da futbolun geçmişine ve kulübün kuruluşuna ait belgeler, bordo-mavili takımın kazandığı lig ve kupa şampiyonluklarının kupaları ile çok sayıda madalya ve ödül sergilenir. Kulübün kazandığı her yeni kupa törenle müzedeki yerini alır; 2021–22 sezonu Süper Lig şampiyonluk kupası sergilenmeye başladığında müze bir ay içinde on binlerce ziyaretçi ağırlamış, bayram günlerinde günlük ziyaretçi sayısı birkaç bini bulmuştur. Taraftarların yanı sıra Trabzon'a gelen yerli ve yabancı turistler, özellikle de yaz aylarında memleketine dönen gurbetçiler müzeyi sıkça ziyaret eder. Ziyaret saatleri kulüp tarafından belirlendiği için gitmeden önce teyit edilmesi önerilir.",
  en="The Trabzonspor Şamil Ekinci Museum, in the Kemerkaya neighbourhood of Ortahisar, Trabzon, is the club museum of the city's football club, Trabzonspor, telling the story of its history and achievements. It is named after former club president Mustafa Şamil Ekinci. On display are documents on the history of football in Trabzon and the club's founding, the trophies of the claret-and-blue team's league and cup titles, and many medals and awards. Each new trophy is placed in the museum with a ceremony; when the 2021–22 Süper Lig championship trophy went on display, the museum received tens of thousands of visitors within a month, with several thousand a day during the holiday. Besides fans, domestic and foreign tourists — especially expatriates returning home in summer — often visit. Opening hours are set by the club, so check them before going.",
  de="Klubmuseum von Trabzonspor in Trabzon mit Pokalen, Medaillen und Dokumenten zur Fußballgeschichte der Stadt; benannt nach dem früheren Präsidenten Şamil Ekinci.",
  es="Museo del club Trabzonspor en Trabzon, con trofeos, medallas y documentos sobre la historia del fútbol en la ciudad; lleva el nombre del expresidente Şamil Ekinci.",
  ar="متحف نادي طرابزون سبور في طرابزون، يضم الكؤوس والميداليات ووثائق تاريخ كرة القدم في المدينة؛ سُمّي باسم الرئيس السابق شامل أكينجي.",
  zh="特拉布宗体育俱乐部博物馆，展出奖杯、奖牌及城市足球史文献，以前主席沙米尔·埃金吉命名。",
  hi="ट्राबज़ोन में ट्राबज़ोनस्पोर क्लब संग्रहालय; ट्रॉफ़ियाँ, पदक और शहर के फ़ुटबॉल इतिहास के दस्तावेज़; पूर्व अध्यक्ष शामिल एकिंजी के नाम पर।",
  ja="トラブゾンにあるサッカークラブ、トラブゾンスポルの博物館。トロフィーやメダル、町のサッカー史の資料を展示。元会長シャミル・エキンジの名を冠する。")),
]
