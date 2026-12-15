# 102. grup: İstanbul müzeleri (GPT 3. tur; doğrulandı 15.12.2026). Konum: OSM/Nominatim.
# Kaynaklar: Wikipedia, İBB Atatürk Kitaplığı, Time Out, Hürriyet, Bianet, İstanbul Tarihi, Medyascope, CNN Türk, Biletix.
def _n(en, de, es, ar, zh, hi, ja):
    return dict(en=en, de=de, es=es, ar=ar, zh=zh, hi=hi, ja=ja)

K = [
dict(
 sid='Y1689', slug='asiyan-muzesi', name='Aşiyan Müzesi', city='İstanbul', region='Marmara',
 type='Müze', sub='m_etn', lat=41.08266, lng=29.05345, img=None, kod='DIGER',
 konum='Beşiktaş, Bebek, Aşiyan Yokuşu', donem='Osmanlı (1906) – Cumhuriyet',
 n=_n('Aşiyan Museum', 'Aşiyan-Museum', 'Museo Aşiyan', 'متحف آشيان', '阿希扬博物馆', 'आशियान संग्रहालय', 'アシヤン博物館'),
 texts=dict(
  tr="Aşiyan Müzesi, İstanbul'un Beşiktaş ilçesinde, Bebek ile Rumelihisarı arasındaki Aşiyan semtinde, Boğaz'a bakan yamaçta bulunan şair Tevfik Fikret'in (1867–1915) evidir. Fikret, projesini kendi çizdiği ve Farsçada 'yuva' anlamına gelen 'Aşiyan' adını verdiği bu üç katlı ahşap evde 1906–1915 yılları arasında yaşamış; ev, yakınındaki Robert Kolej'de öğretmenlik yaptığı dönemde inşa edilmiştir. İstanbul Belediyesi evi 1940'ta şairin eşi Nazime Hanım'dan satın almış ve 1945'te Türkiye'nin ilk edebiyat müzesi olarak Edebiyat-ı Cedide Müzesi adıyla açmıştır. 1961'de Tevfik Fikret'in naaşı vasiyeti üzerine Eyüp'teki aile mezarlığından evin bahçesine taşınmış ve müzenin adı Aşiyan Müzesi olmuştur. Müzede şairin kişisel eşyaları, kitapları, çizimleri ve natürmortları ile Edebiyat-ı Cedide Odası, Abdülhak Hâmid Tarhan ve şair Nigâr Hanım bölümleri yer alır. İstanbul Büyükşehir Belediyesi'ne bağlı müzeye giriş ücretsizdir.",
  en="The Aşiyan Museum is the house of the poet Tevfik Fikret (1867–1915) in the Aşiyan quarter between Bebek and Rumelihisarı in Beşiktaş, Istanbul, on a slope overlooking the Bosphorus. Fikret designed the three-storey wooden house himself, named it 'Aşiyan', Persian for 'nest', and lived in it from 1906 to 1915, while teaching at the nearby Robert College. Istanbul Municipality bought the house from his widow Nazime Hanım in 1940 and opened it in 1945 as the Edebiyat-ı Cedide Museum, Turkey's first literary museum. In 1961, in line with his will, Fikret's remains were moved from the family cemetery in Eyüp to the garden, and the museum was renamed Aşiyan Museum. It displays the poet's belongings, books, drawings and still lifes, along with an Edebiyat-ı Cedide room and sections on Abdülhak Hâmid Tarhan and the poet Nigâr Hanım. Run by Istanbul Metropolitan Municipality, it is free to enter.",
  de="Wohnhaus des Dichters Tevfik Fikret (1906–1915) über dem Bosporus bei Bebek, von ihm selbst entworfen; seit 1945 erstes Literaturmuseum der Türkei, Eintritt frei.",
  es="Casa del poeta Tevfik Fikret (1906–1915) sobre el Bósforo en Bebek, diseñada por él mismo; desde 1945, primer museo literario de Turquía, entrada gratuita.",
  ar="منزل الشاعر توفيق فكرت (1906–1915) المطل على البوسفور في بيبك، صممه بنفسه؛ منذ 1945 أول متحف أدبي في تركيا، والدخول مجاني.",
  zh="诗人陶菲克·菲克雷特（1906–1915年居住）亲自设计的贝贝克故居，俯瞰博斯普鲁斯海峡；1945年起为土耳其首座文学博物馆，免费参观。",
  hi="बेबेक में बॉस्फ़ोरस के ऊपर कवि तेव्फ़ीक फ़िकरेत का स्वयं डिज़ाइन किया घर (1906–1915); 1945 से तुर्की का पहला साहित्य संग्रहालय, निःशुल्क।",
  ja="ボスポラス海峡を望むベベキの詩人テヴフィク・フィクレトの自邸（1906–1915年居住、本人設計）。1945年からトルコ初の文学博物館、入場無料。")),
dict(
 sid='Y1690', slug='turk-musevileri-muzesi', name='500. Yıl Vakfı Türk Musevileri Müzesi', city='İstanbul', region='Marmara',
 type='Müze', sub='m_etn', lat=41.02679, lng=28.97273, img=None, kod='OZEL',
 konum='Beyoğlu, Şişhane, Büyük Hendek Caddesi No:39 (Neve Şalom Sinagogu)', donem='Cumhuriyet',
 n=_n('Quincentennial Foundation Museum of Turkish Jews', 'Museum der türkischen Juden', 'Museo de los Judíos de Turquía', 'متحف اليهود الأتراك', '土耳其犹太人博物馆', 'तुर्की यहूदी संग्रहालय', 'トルコ・ユダヤ人博物館'),
 texts=dict(
  tr="500. Yıl Vakfı Türk Musevileri Müzesi, Türkiye Yahudilerinin gelenekleri ve tarihini tanıtmak amacıyla kurulmuş bir kültür merkezi ve müzedir. Adını, 1492'de İspanya'dan sürülerek Osmanlı topraklarına gelen Sefaradların gelişinin 500. yılını kutlamak için 1989'da kurulan 500. Yıl Vakfı'ndan alır. Müze ilk olarak 25 Kasım 2001'de Karaköy'deki tarihi Zülfaris Sinagogu'nda açılmış, Ocak 2016'dan itibaren Galata'daki Neve Şalom Sinagogu binasına taşınmıştır. Sergide Osmanlı'da ilk matbaayı kuran Nahmias kardeşlerin 1512'de bastığı ilk kitaplardan biri, Sefarad müziği ve Ladino kayıtları, Yahudi basınından örnekler, doğumdan ölüme yaşam döngüsünü anlatan etnografya bölümü ve İkinci Dünya Savaşı'nda Yahudileri kurtaran Türk diplomatlarına ayrılmış bir onur köşesi bulunur. Ziyaret güvenlik kontrolüyle yapılır; kimlik bulundurulması önerilir.",
  en="The Quincentennial Foundation Museum of Turkish Jews is a cultural centre and museum founded to present the traditions and history of Turkey's Jews. It takes its name from the Quincentennial Foundation, set up in 1989 to mark 500 years since the Sephardic Jews, expelled from Spain in 1492, arrived in Ottoman lands. The museum first opened on 25 November 2001 in the historic Zülfaris Synagogue in Karaköy and moved in January 2016 to the Neve Shalom Synagogue building in Galata. Exhibits include one of the earliest books printed in 1512 by the Nahmias brothers, who founded the first printing press in the Ottoman Empire, Sephardic music and Ladino recordings, samples of the Jewish press, an ethnography section on the life cycle from birth to death, and a corner of honour for Turkish diplomats who saved Jews during the Second World War. Visits involve a security check; carrying ID is advised.",
  de="Museum der türkischen Juden (seit 2001), heute im Gebäude der Neve-Schalom-Synagoge in Galata; sephardische Geschichte, Ladino, Ethnografie und Ehrenecke für türkische Diplomaten.",
  es="Museo de los judíos de Turquía (desde 2001), hoy en la sinagoga Neve Shalom de Gálata; historia sefardí, ladino, etnografía y un rincón de honor a diplomáticos turcos.",
  ar="متحف اليهود الأتراك (منذ 2001)، حاليًا في مبنى كنيس نيفيه شالوم في غلطة؛ تاريخ السفارديم واللادينو والإثنوغرافيا وركن تكريم للدبلوماسيين الأتراك.",
  zh="土耳其犹太人博物馆（2001年开放），现位于加拉塔的内韦沙洛姆会堂内，介绍塞法迪犹太人历史、拉迪诺语、民俗及营救犹太人的土耳其外交官。",
  hi="तुर्की यहूदियों का संग्रहालय (2001 से), अब गलाता के नेवे शालोम सिनेगॉग भवन में; सेफ़र्दी इतिहास, लादीनो, नृवंशविज्ञान और तुर्की राजनयिकों का सम्मान कोना।",
  ja="トルコ・ユダヤ人博物館（2001年開館）。現在はガラタのネヴェ・シャローム・シナゴーグ内にあり、セファルディムの歴史、ラディーノ語、民俗、ユダヤ人を救ったトルコ外交官を紹介。")),
dict(
 sid='Y1691', slug='galatasaray-stadyum-muzesi', name='Galatasaray Stadyum Müzesi', city='İstanbul', region='Marmara',
 type='Müze', sub='m_tem', lat=41.10337, lng=28.99095, img=None, kod='OZEL',
 konum='Sarıyer, Huzur Mahallesi, RAMS Park (Ali Sami Yen Spor Kompleksi)', donem='Cumhuriyet',
 n=_n('Galatasaray Stadium Museum', 'Galatasaray-Stadionmuseum', 'Museo del Estadio del Galatasaray', 'متحف ملعب غلطة سراي', '加拉塔萨雷球场博物馆', 'गलातासराय स्टेडियम संग्रहालय', 'ガラタサライ・スタジアム博物館'),
 texts=dict(
  tr="Galatasaray Stadyum Müzesi, Galatasaray Spor Kulübü'nün iç saha stadı olan Ali Sami Yen Spor Kompleksi'nde (RAMS Park) yer alan kulüp müzesidir. Resmî açılışı Şubat 2018 sonunda yapılan müze, 1 Mart 2018'de ziyaretçilere açılmıştır. Yaklaşık 2.100 metrekarelik alanda farklı branşlarda kazanılmış 768 kupa, tarihi formalar, hatıra eşyaları ve plaketler, kulüp tarihindeki önemli kişilerin balmumu heykelleri sergilenir; başarıların hikâyeleri görüntülü ve sesli anlatımlarla aktarılır ve müze içindeki sinema salonunda kısa film gösterilir. Kupaların çoğu, Beyoğlu'ndaki tarihî Galatasaray Müzesi'nden buraya taşınmıştır. Müze, stadyum turuyla birlikte gezilebilir; pazartesi ve maç günleri kapalıdır, biletlidir.",
  en="The Galatasaray Stadium Museum is the club museum of Galatasaray Sports Club at its home ground, the Ali Sami Yen Sports Complex (RAMS Park). Officially inaugurated in late February 2018, it opened to visitors on 1 March 2018. Its roughly 2,100 m² display 768 trophies won in various sports, historic shirts, memorabilia and plaques, and wax figures of key figures in the club's history; the stories of its successes are told through audio-visual presentations, and a short film is screened in the museum's cinema. Most of the trophies were moved here from the historic Galatasaray Museum in Beyoğlu. The museum can be visited together with a stadium tour; it is closed on Mondays and match days, and admission is ticketed.",
  de="Klubmuseum von Galatasaray im RAMS-Park-Stadion (seit 2018) mit 768 Pokalen, historischen Trikots und Wachsfiguren; mit Stadionführung, montags und an Spieltagen geschlossen.",
  es="Museo del club Galatasaray en el estadio RAMS Park (desde 2018) con 768 trofeos, camisetas históricas y figuras de cera; con visita al estadio, cerrado lunes y días de partido.",
  ar="متحف نادي غلطة سراي في ملعب رامس بارك (منذ 2018) يضم 768 كأسًا وقمصانًا تاريخية وتماثيل شمعية؛ مع جولة في الملعب، مغلق الاثنين وأيام المباريات.",
  zh="加拉塔萨雷俱乐部位于RAMS Park球场的博物馆（2018年开放），陈列768座奖杯、历史球衣与蜡像，可结合球场参观；周一及比赛日闭馆。",
  hi="गलातासराय क्लब का RAMS Park स्टेडियम संग्रहालय (2018 से); 768 ट्रॉफ़ियाँ, ऐतिहासिक जर्सियाँ और मोम की मूर्तियाँ; स्टेडियम टूर सहित, सोमवार व मैच के दिन बंद।",
  ja="ガラタサライのホームRAMS Park内のクラブ博物館（2018年開館）。768のトロフィー、歴代ユニフォーム、蝋人形を展示。スタジアムツアー併設、月曜と試合日は休館。")),
]
