# 100. grup: Ankara müzeleri (GPT 2-3. tur; doğrulandı 15.12.2026)
# Konumlar: OSM/Nominatim; Evliyagil: aroundus noktası (yaklaşık).
# Kaynaklar: Wikipedia, Kure Ansiklopedi, AA/TRT, Hürriyet, Cumhuriyet, Habertürk, T24, turkishmuseums.
def _n(en, de, es, ar, zh, hi, ja):
    return dict(en=en, de=de, es=es, ar=ar, zh=zh, hi=hi, ja=ja)

K = [
dict(
 sid='Y1682', slug='ankara-vakif-eserleri-muzesi', name='Ankara Vakıf Eserleri Müzesi', city='Ankara', region='İç Anadolu',
 type='Müze', sub='m_etn', lat=39.93565, lng=32.85495, img=None, kod='DIGER',
 konum='Altındağ, Atatürk Bulvarı No:23 (Opera)', donem='Cumhuriyet',
 n=_n('Ankara Vakıf (Foundation Works) Museum', 'Museum der Stiftungswerke Ankara', 'Museo de Obras de Fundaciones de Ankara', 'متحف آثار الأوقاف في أنقرة', '安卡拉宗教基金文物博物馆', 'अंकारा वक़्फ़ कृति संग्रहालय', 'アンカラ・ワクフ作品博物館'),
 texts=dict(
  tr="Ankara Vakıf Eserleri Müzesi, Altındağ'da Atatürk Bulvarı üzerinde, Melike Hatun Camii'nin güneyinde ve Gençlik Parkı'nın doğusunda yer alan bir etnografya müzesidir. Vakıflar Genel Müdürlüğü'ne bağlı müze, 2004'te restore edilen tarihi binada 7 Mayıs 2007'de açılmıştır. Koleksiyonda, yüzyıllar boyunca Türkiye'nin dört bir yanındaki camilere vakfedilmiş halı ve kilimler başta olmak üzere çiniler, el yazması kitaplar, maden ve ahşap eserler bulunur; camilere halı bağışlama geleneği, en değerli halı örneklerinin bir kısmının günümüze ulaşmasını sağlamıştır. Koleksiyonda saatler ve 19. yüzyıl fotoğraf makineleri gibi daha yakın döneme ait eserler de yer alır; Kâbe'nin eski örtüleri de sergilenen eserler arasındadır. Etnografya Müzesi, Resim ve Heykel Müzesi ve PTT Pul Müzesi yürüme mesafesindedir.",
  en="The Ankara Vakıf (Foundation Works) Museum is an ethnography museum on Atatürk Boulevard in Altındağ, south of the Melike Hatun Mosque and east of Gençlik Park. Run by the General Directorate of Foundations, it opened on 7 May 2007 in a historic building restored in 2004. Its collection centres on rugs and carpets endowed over the centuries to mosques across Turkey, together with tiles, manuscripts and metal and wooden objects; the tradition of donating carpets to mosques has preserved some of the finest surviving examples. More recent items such as clocks and 19th-century cameras are also on display, as are old covers of the Kaaba. The Ethnography Museum, the State Art and Sculpture Museum and the PTT Stamp Museum are within walking distance.",
  de="Museum der Generaldirektion für Stiftungen an der Atatürk-Allee (seit 2007) mit an Moscheen gestifteten Teppichen, Fliesen, Handschriften sowie Metall- und Holzarbeiten.",
  es="Museo de la Dirección General de Fundaciones en el bulevar Atatürk (desde 2007), con alfombras donadas a mezquitas, azulejos, manuscritos y objetos de metal y madera.",
  ar="متحف المديرية العامة للأوقاف في جادة أتاتورك (منذ 2007) يضم سجادًا موقوفًا على المساجد وبلاطًا ومخطوطات وتحفًا معدنية وخشبية.",
  zh="位于阿塔图尔克大道的宗教基金总局博物馆（2007年开放），收藏历代捐赠给清真寺的地毯、瓷砖、手抄本及金属木器。",
  hi="अतातुर्क बुलेवार्ड पर वक़्फ़ महानिदेशालय का संग्रहालय (2007 से); मस्जिदों को दान किए गए क़ालीन, टाइलें, पांडुलिपियाँ और धातु-काष्ठ वस्तुएँ।",
  ja="アタテュルク大通りにあるワクフ総局の博物館（2007年開館）。モスクに寄進された絨毯、タイル、写本、金属・木工品を展示。")),
dict(
 sid='Y1683', slug='cin-ali-muzesi', name='Cin Ali Müzesi', city='Ankara', region='İç Anadolu',
 type='Müze', sub='m_tem', lat=39.90568, lng=32.86264, img=None, kod='OZEL',
 konum='Çankaya, Kavaklıdere, Bülten Sokak No:32', donem='Cumhuriyet',
 n=_n('Cin Ali Museum', 'Cin-Ali-Museum', 'Museo Cin Ali', 'متحف جين علي', '津阿里博物馆', 'जिन अली संग्रहालय', 'ジン・アリ博物館'),
 texts=dict(
  tr="Cin Ali Müzesi, Ankara'nın Kavaklıdere semtinde, Bülten Sokak'ta bulunan özel bir eğitim müzesidir. Hasanoğlan Köy Enstitüsü mezunu öğretmen Rasim Kaygusuz'un 1968'de çocuklara okumayı öğretmek ve sevdirmek için yazdığı, çöp adam karakter Cin Ali'nin kahramanı olduğu on kitaplık serinin mirasını yaşatmak amacıyla kurulmuştur. Kaygusuz'un kızları Nevin Kaygusuz Apaydın ve Nesrin Kalaycıoğlu, aynı binada 2016'da Cin Ali Vakfı'nı, 2019'da da müzeyi açmıştır. Müzede Cin Ali karakterinin doğuş hikâyesi, Kaygusuz'un tasarladığı oyunla okuma-yazma öğretim gereçleri, özgün çizimler ve kişisel eşyalar sergilenir; Cin Ali'nin Ankara ile bağı da anlatılır. Görme engelli çocuklar için Braille alfabesiyle basılmış Cin Ali kitapları ve dokunarak tanınabilen çizimler de müzenin çalışmaları arasındadır.",
  en="The Cin Ali Museum is a private education museum on Bülten Street in Ankara's Kavaklıdere district. It was founded to preserve the legacy of the ten-book series written in 1968 by teacher Rasim Kaygusuz, a graduate of the Hasanoğlan Village Institute, to teach children to read and to love reading, with the stick-figure character Cin Ali as its hero. Kaygusuz's daughters, Nevin Kaygusuz Apaydın and Nesrin Kalaycıoğlu, set up the Cin Ali Foundation in the same building in 2016 and opened the museum in 2019. It shows how the character came to be, the play-based reading and writing materials Kaygusuz designed, original drawings and personal belongings, and Cin Ali's ties with Ankara. Its work also includes Cin Ali books in Braille and tactile drawings for visually impaired children.",
  de="Privates Museum in Kavaklıdere (seit 2019) zur Lesefibel-Figur Cin Ali des Lehrers Rasim Kaygusuz (1968), mit Originalzeichnungen und Lehrmaterialien.",
  es="Museo privado en Kavaklıdere (desde 2019) dedicado a Cin Ali, el personaje de los libros de lectura del maestro Rasim Kaygusuz (1968), con dibujos y material didáctico.",
  ar="متحف خاص في كاواكلي ديره (منذ 2019) مخصص لشخصية جين علي في كتب تعليم القراءة للمعلم رسيم كايغوسوز (1968)، برسوم أصلية ومواد تعليمية.",
  zh="位于卡瓦克勒德雷的私人博物馆（2019年开放），纪念教师拉西姆·凯古苏兹1968年识字读本中的火柴人角色“津阿里”，展出原画与教具。",
  hi="कवाक्लिदेरे में निजी संग्रहालय (2019 से), शिक्षक रासिम कायगुसुज़ (1968) की पठन पुस्तकों के पात्र जिन अली को समर्पित; मूल चित्र और शिक्षण सामग्री।",
  ja="カヴァクルデレの私立博物館（2019年開館）。教師ラスィム・カイグスズが1968年に書いた読本の棒人間キャラクター「ジン・アリ」の原画や教材を展示。")),
dict(
 sid='Y1684', slug='muze-evliyagil', name='Müze Evliyagil', city='Ankara', region='İç Anadolu',
 type='Müze', sub='m_san', lat=39.79253, lng=32.69786, img=None, kod='OZEL',
 konum='Çankaya, İncek, Şevket Evliyagil Sokak No:1 (konum yaklaşık)', donem='Cumhuriyet',
 n=_n('Müze Evliyagil', 'Museum Evliyagil', 'Museo Evliyagil', 'متحف إفلياغيل', '埃夫利亚吉尔博物馆', 'म्यूज़े एवलियागिल', 'エヴリヤギル美術館'),
 texts=dict(
  tr="Müze Evliyagil, Ankara'nın İncek semtinde, Şevket Evliyagil Sokak'ta bulunan ve kentin ilk modern ve çağdaş sanat koleksiyonu müzesi olarak tanıtılan özel bir sanat müzesidir. İş insanı Sarp Evliyagil'in yirmi yılı aşkın sürede oluşturduğu koleksiyonu sergileyen müze, Ekim 2016'da açılmıştır. Yaklaşık 1.200 metrekarelik alanda dört kattan oluşan yapıda en üst kat sanat kütüphanesi, en alt kat ise küçük bir sinema salonu olarak düzenlenmiştir; bahçesinde üç boyutlu yapıtlar sergilenir. Müze, sürekli koleksiyonun yanı sıra Burhan Doğançay, Semiha Berksoy ve İnci Furni gibi sanatçıların kişisel sergilerine ev sahipliği yapmış; her yıl genç Ankaralı sanatçılara yönelik ArtOda ve Alfa projelerini düzenler. İşaret noktası yaklaşıktır.",
  en="Müze Evliyagil is a private art museum on Şevket Evliyagil Street in Ankara's İncek district, promoted as the city's first museum of a modern and contemporary art collection. It shows the collection built over more than two decades by businessman Sarp Evliyagil and opened in October 2016. The four-storey building covers about 1,200 m², with an art library on the top floor and a small cinema on the lowest; three-dimensional works are displayed in the garden. Besides the permanent collection, it has hosted solo exhibitions of artists such as Burhan Doğançay, Semiha Berksoy and İnci Furni, and each year runs the ArtOda and Alfa projects for young Ankara artists. The map point is approximate.",
  de="Privates Kunstmuseum in İncek (seit 2016) mit der Sammlung moderner und zeitgenössischer türkischer Kunst von Sarp Evliyagil; Bibliothek, Kino und Skulpturengarten.",
  es="Museo de arte privado en İncek (desde 2016) con la colección de arte turco moderno y contemporáneo de Sarp Evliyagil; biblioteca, cine y jardín de esculturas.",
  ar="متحف فني خاص في إنجك (منذ 2016) يضم مجموعة سارب إفلياغيل للفن التركي الحديث والمعاصر؛ مكتبة وسينما وحديقة منحوتات.",
  zh="因杰克的私人美术馆（2016年开放），展出萨普·埃夫利亚吉尔收藏的土耳其现当代艺术，设图书馆、小影院与雕塑花园。",
  hi="इनजेक में निजी कला संग्रहालय (2016 से), सर्प एवलियागिल का आधुनिक व समकालीन तुर्की कला संग्रह; पुस्तकालय, सिनेमा और मूर्ति उद्यान।",
  ja="インジェクの私立美術館（2016年開館）。サルプ・エヴリヤギルが収集したトルコ近現代美術を展示し、図書室、小映画館、彫刻庭園がある。")),
dict(
 sid='Y1685', slug='ptt-pul-muzesi', name='PTT Pul Müzesi', city='Ankara', region='İç Anadolu',
 type='Müze', sub='m_tem', lat=39.93816, lng=32.85471, img=None, kod='DIGER',
 konum='Altındağ, Ulus, Atatürk Bulvarı No:13', donem='Cumhuriyet',
 n=_n('PTT Stamp Museum', 'PTT-Briefmarkenmuseum', 'Museo del Sello PTT', 'متحف الطوابع البريدية', 'PTT邮票博物馆', 'पीटीटी डाक टिकट संग्रहालय', 'PTT切手博物館'),
 texts=dict(
  tr="PTT Pul Müzesi, Ankara'nın Ulus semtinde, Atatürk Bulvarı üzerinde yer alan ve Türk pul tarihini sergileyen bir müzedir. Müze, Avusturyalı mimar Clemens Holzmeister'in tasarladığı ve 1934'te tamamlanan eski Emlak ve Eytam Bankası binasının PTT tarafından restore edilmesiyle oluşturulmuş ve 23 Ekim 2013'te açılmıştır. Yaklaşık 6.500 metrekarelik kapalı alanda, 1863'ten günümüze tedavüle çıkarılan binlerce pul kronolojik olarak sergilenir; eski posta kutuları, posta giysileri ve Osmanlı dönemine ait canlandırılmış bir posta arabası da görülebilir. Müze ücretsizdir ve hafta içi ziyarete açıktır. Vakıf Eserleri Müzesi ve Cumhuriyet dönemi Ulus yapıları yakınındadır.",
  en="The PTT Stamp Museum, on Atatürk Boulevard in Ankara's Ulus district, presents the history of Turkish stamps. It was created when PTT restored the former Emlak ve Eytam Bank building, designed by Austrian architect Clemens Holzmeister and completed in 1934, and it opened on 23 October 2013. Across about 6,500 m² of indoor space, thousands of stamps issued since 1863 are displayed in chronological order, along with old postboxes, postal uniforms and a reconstructed Ottoman post carriage. Entry is free and the museum is open on weekdays. It is close to the Vakıf Museum and other Republican-era buildings of Ulus.",
  de="Briefmarkenmuseum der PTT in Ulus im 1934 von Clemens Holzmeister entworfenen Bankgebäude (seit 2013); Tausende Marken seit 1863, Eintritt frei.",
  es="Museo del sello de PTT en Ulus, en un edificio bancario de Clemens Holzmeister (1934), abierto en 2013; miles de sellos desde 1863, entrada gratuita.",
  ar="متحف الطوابع التابع للبريد التركي في أولوس داخل مبنى مصرفي صممه كليمنس هولتسمايستر (1934)، افتُتح 2013؛ آلاف الطوابع منذ 1863 والدخول مجاني.",
  zh="位于乌卢斯、由克莱门斯·霍尔茨迈斯特设计的银行旧楼（1934年）中的PTT邮票博物馆，2013年开放，按年代展出1863年以来的数千枚邮票，免费参观。",
  hi="उलुस में क्लेमेंस होल्ज़माइस्टर द्वारा डिज़ाइन बैंक भवन (1934) में पीटीटी डाक टिकट संग्रहालय, 2013 से; 1863 से हज़ारों टिकट, निःशुल्क।",
  ja="ウルスにあるクレメンス・ホルツマイスター設計の旧銀行（1934年）を利用したPTT切手博物館（2013年開館）。1863年以降の切手を年代順に展示、入場無料。")),
dict(
 sid='Y1686', slug='abidinpasa-kosku-milli-mucadele-muzesi', name='Abidin Paşa Köşkü Milli Mücadele Müzesi', city='Ankara', region='İç Anadolu',
 type='Müze', sub='m_ata', lat=39.92762, lng=32.88257, img=None, kod='DIGER',
 konum='Çankaya, Cebeci, Ertuğrulgazi Mahallesi, Münzeviler Caddesi', donem='Osmanlı – Cumhuriyet',
 n=_n('Abidin Pasha Mansion National Struggle Museum', 'Abidin-Pascha-Villa, Museum des Befreiungskampfes', 'Museo de la Lucha Nacional, Mansión Abidin Paşa', 'متحف النضال الوطني في قصر عابدين باشا', '阿比丁帕夏宅邸民族斗争博物馆', 'आबिदीन पाशा हवेली राष्ट्रीय संघर्ष संग्रहालय', 'アビディン・パシャ邸 国民闘争博物館'),
 texts=dict(
  tr="Abidin Paşa Köşkü, 1886–1894 yılları arasında Ankara valisi olarak kentin imarında önemli hizmetler veren Abidin Paşa tarafından yaptırılmış tarihi bir köşktür. Millî Mücadele döneminde, orduya subay yetiştirmek amacıyla 1 Temmuz 1920'de açılan Sınıf-ı Muhtelife Zabit Namzetleri Talimgâhı'na ev sahipliği yapmış; Mustafa Kemal Atatürk burayı ziyaret edip konuşma yapmıştır. Talimgâh 1923'te Harp Okulu adını almıştır. Çankaya Belediyesi tarafından restore edilen köşk, 20 Ocak 2024'te Milli Mücadele Müzesi olarak açılmıştır. İki katlı müzede kongre kararlarının özgün metinleri, harbiyelilere ilişkin bilgiler, dönem gazete ve karikatürlerinden oluşan basın odası, kahramanların fotoğraflarının yer aldığı aynalı oda, Kurtuluş Savaşı'nda kullanılan silahlardan örnekler ile etkileşimli duvarlar ve üç boyutlu vitrinler bulunur.",
  en="Abidin Pasha Mansion was built by Abidin Pasha, who as governor of Ankara from 1886 to 1894 did important work on the city's development. During the National Struggle it housed the officer-candidate training school opened on 1 July 1920 to supply officers to the army, and Mustafa Kemal Atatürk visited and spoke there; the school became the War Academy in 1923. Restored by Çankaya Municipality, the mansion opened on 20 January 2024 as the National Struggle Museum. Its two floors display original texts of the congress decisions, information on the cadets, a press room of period newspapers and cartoons, a mirrored room with photographs of the war's heroes, examples of weapons used in the War of Independence, and interactive walls and three-dimensional showcases.",
  de="Villa des Gouverneurs Abidin Pascha (Ende 19. Jh.), 1920 Offiziersschule im Befreiungskrieg; seit 2024 interaktives Museum des Befreiungskampfes der Gemeinde Çankaya.",
  es="Mansión del gobernador Abidin Paşa (fines del siglo XIX), escuela de oficiales en 1920; desde 2024 museo interactivo de la Lucha Nacional del municipio de Çankaya.",
  ar="قصر الوالي عابدين باشا (أواخر القرن التاسع عشر)، كان مدرسة للضباط عام 1920؛ ومنذ 2024 متحف تفاعلي للنضال الوطني تابع لبلدية تشانكايا.",
  zh="安卡拉总督阿比丁帕夏的宅邸（19世纪末），1920年曾为独立战争军官学校；2024年起为琴卡亚市政府的民族斗争互动博物馆。",
  hi="गवर्नर आबिदीन पाशा की हवेली (19वीं सदी के अंत), 1920 में स्वतंत्रता संग्राम का अधिकारी प्रशिक्षण केंद्र; 2024 से चांकाया नगरपालिका का संवादात्मक संग्रहालय।",
  ja="アンカラ総督アビディン・パシャの邸宅（19世紀末）。1920年に士官養成所となり、2024年からチャンカヤ区の体験型「国民闘争博物館」。")),
dict(
 sid='Y1687', slug='hacettepe-sanat-muzesi', name='Hacettepe Sanat Müzesi', city='Ankara', region='İç Anadolu',
 type='Müze', sub='m_san', lat=39.9316, lng=32.862, img=None, kod='DIGER',
 konum='Altındağ, Hamamönü, Hacettepe Üniversitesi Sıhhiye Yerleşkesi', donem='Cumhuriyet',
 n=_n('Hacettepe Art Museum', 'Kunstmuseum Hacettepe', 'Museo de Arte de Hacettepe', 'متحف حجتبه للفنون', '哈杰泰佩艺术博物馆', 'हाजेत्तेपे कला संग्रहालय', 'ハジェテペ美術館'),
 texts=dict(
  tr="Hacettepe Sanat Müzesi, Hacettepe Üniversitesi'nin Sıhhiye Yerleşkesi'nde, Hamamönü yakınında bulunan bir üniversite sanat müzesidir. Çağdaş bir üniversite müzesi modeli oluşturmak amacıyla 2005'te kurulan müze, Eczacılık Fakültesi'ne ait eski depoların dönüştürülmesiyle oluşturulmuş ve Ankara'nın ilk sanat müzesi olarak tanıtılmıştır. Yaklaşık 855 metrekarelik alanda resim, heykel, özgün baskı, seramik, cam, fotoğraf ve yerleştirme alanlarında, 20. yüzyıldan günümüze Türkiye sanat tarihini yansıtan yapıtlar sergilenir. Müze, Güzel Sanatlar Fakültesi ile bağlantılı olarak geçici sergiler de düzenler. Giriş ücretsizdir; Hamamönü'nün restore edilmiş tarihi sokakları yürüme mesafesindedir.",
  en="The Hacettepe Art Museum is a university art museum on Hacettepe University's Sıhhiye Campus, near the Hamamönü district. Founded in 2005 to create a contemporary university museum model, it was made by converting former storage buildings of the Faculty of Pharmacy and is promoted as Ankara's first art museum. Its roughly 855 m² of space shows works in painting, sculpture, original print, ceramics, glass, photography and installation that trace Turkish art from the 20th century to the present. Linked with the Faculty of Fine Arts, it also stages temporary exhibitions. Entry is free, and the restored historic streets of Hamamönü are within walking distance.",
  de="Kunstmuseum der Hacettepe-Universität am Campus Sıhhiye (seit 2005) mit türkischer Kunst des 20. und 21. Jh. – Malerei, Skulptur, Grafik, Keramik; Eintritt frei.",
  es="Museo de arte de la Universidad Hacettepe en el campus de Sıhhiye (desde 2005), con arte turco de los siglos XX y XXI: pintura, escultura, grabado y cerámica; gratuito.",
  ar="متحف الفنون التابع لجامعة حجتبه في حرم صحية (منذ 2005) يعرض الفن التركي في القرنين العشرين والحادي والعشرين؛ الدخول مجاني.",
  zh="哈杰泰佩大学瑟赫希耶校区的艺术博物馆（2005年设立），展出20世纪至今的土耳其绘画、雕塑、版画与陶瓷，免费参观。",
  hi="हाजेत्तेपे विश्वविद्यालय के सिह्हिये परिसर में कला संग्रहालय (2005 से); 20वीं–21वीं सदी की तुर्की कला—चित्र, मूर्ति, छापा, सिरेमिक; निःशुल्क।",
  ja="ハジェテペ大学スヒイェ・キャンパスの美術館（2005年設立）。20世紀から現代までのトルコの絵画・彫刻・版画・陶芸を展示、入場無料。")),
]
