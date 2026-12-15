# 112. grup (son): Şırnak, Uşak, Amasya (GPT 2-3. tur; doğrulandı 15.12.2026). Konum: OSM/Nominatim.
# Kaynaklar: Wikipedia (Haberli), Kure (Mor Dodo); Uşak İKTM/Habertürk/Sözcü/Kure (Taşyaran); Archnet/TÜBA-KED/SALT (Amasya Bedesteni).
def _n(en, de, es, ar, zh, hi, ja):
    return dict(en=en, de=de, es=es, ar=ar, zh=zh, hi=hi, ja=ja)

def _k(sid, slug, name, city, region, type, sub, lat, lng, kod, konum, donem, n, tr, en, de, es, ar, zh, hi, ja):
    return dict(sid=sid, slug=slug, name=name, city=city, region=region, type=type, sub=sub, lat=lat, lng=lng, img=None, kod=kod,
                konum=konum, donem=donem, n=n, texts=dict(tr=tr, en=en, de=de, es=es, ar=ar, zh=zh, hi=hi, ja=ja))

K = [
_k('Y1738', 'mor-dodo-kilisesi-haberli', 'Mor Dodo Kilisesi (Haberli)', 'Şırnak', 'Güneydoğu Anadolu', 'Dini Yapı', 'd_kilise', 37.31046, 41.62017, 'ACIK',
 'İdil, Haberli (Bsorino) köyü', 'Süryani (Geç Antik Çağ kökenli; 1936 onarımı)',
 _n('Mor Dodo Church (Haberli)', 'Kirche Mor Dodo (Haberli)', 'Iglesia de Mor Dodo (Haberli)', 'كنيسة مار دودو (حابرلي)', '圣多多教堂（哈贝尔利）', 'मोर दोदो गिरजा (हाबेरली)', 'モル・ドド教会（ハベルリ）'),
 "Mor Dodo Kilisesi, Şırnak'ın İdil ilçesine bağlı, Süryanice adı Bsorino (Beth Sbirino) olan Haberli köyünde bulunan Süryani kilisesidir. Tarihi Tur Abdin bölgesinde yer alan köy, Mor Barsavmo Manastırı ile Mor Dodo, Mor Eseyo, Mor Kavmi, Mor Tuma ve Mor Salito kiliselerine ev sahipliği yapan ve Süryani eğitim geleneğiyle tanınan bir yerleşimdir. Kesme taştan, bazilikal planlı ve doğu–batı doğrultusundaki kilise, köyün tarihî merkezine yakın konumdadır ve 1936'da onarım görmüştür. Yakınındaki Mor Gabriel Manastırı ile birlikte Tur Abdin'in Süryani mirasını gezmek isteyenlerin rotasında yer alır. Köy halkı tarafından kullanılan bir yapı olduğundan ziyaret öncesinde köyden bilgi alınması ve ibadet saatlerine saygı gösterilmesi önerilir.",
 "Mor Dodo Church is a Syriac church in Haberli village, known in Syriac as Bsorino (Beth Sbirino), in the İdil district of Şırnak. In the historic Tur Abdin region, the village is home to the Mor Barsaumo Monastery and the churches of Mor Dodo, Mor Eseyo, Mor Kavmi, Mor Tuma and Mor Salito, and is known for its tradition of Syriac learning. Built of cut stone on a basilical plan oriented east–west, the church stands near the historic centre of the village and was repaired in 1936. Together with the nearby Mor Gabriel Monastery it lies on the route of visitors exploring Tur Abdin's Syriac heritage. As it is used by the villagers, ask locally before visiting and respect service times.",
 "Syrische Kirche im Dorf Haberli (Bsorino) bei İdil (Şırnak) im Tur Abdin; Basilika aus Haustein, 1936 renoviert; nahe Kloster Mor Gabriel.",
 "Iglesia siríaca en Haberli (Bsorino), İdil (Şırnak), en Tur Abdin; basílica de sillería restaurada en 1936, cerca del monasterio de Mor Gabriel.",
 "كنيسة سريانية في قرية حابرلي (بصورينو) بإيديل (شرناق) في طور عابدين؛ بازيليكا من الحجر المنحوت رُممت عام 1936 قرب دير مار غبرائيل.",
 "舍尔纳克省伊迪尔县哈贝尔利村（叙利亚语名布索里诺）的叙利亚教堂，位于图尔阿卜丁，石砌巴西利卡，1936年修缮，邻近圣加布里埃尔修道院。",
 "शिरनाक के इदिल में हाबेरली (ब्सोरिनो) गाँव का सीरियाई गिरजा, तूर अब्दीन में; तराशे पत्थर की बासिलिका, 1936 में मरम्मत, मोर गेब्रियल मठ के पास।",
 "シュルナク県イディル郡ハベルリ村（シリア語名ブソリノ）のシリア教会。トゥル・アブディン地方の石造バシリカで1936年に修復。モル・ガブリエル修道院に近い。"),
_k('Y1739', 'tasyaran-vadisi-tabiat-parki', 'Taşyaran Vadisi Tabiat Parkı', 'Uşak', 'Ege', 'Kanyon', 'Kanyon', 38.62632, 28.95063, 'DOGA',
 'Uşak–İzmir yolu, Yenişehir köyü yakınları', 'Doğal Alan',
 _n('Taşyaran Valley Nature Park', 'Naturpark Taşyaran-Tal', 'Parque Natural del Valle de Taşyaran', 'حديقة وادي طاشياران الطبيعية', '塔什亚兰谷自然公园', 'ताश्यारान घाटी प्राकृतिक उद्यान', 'タシュヤラン渓谷自然公園'),
 "Taşyaran Vadisi, Uşak–İzmir karayolu üzerinde, kent merkezine yaklaşık 45 kilometre uzaklıkta, Yenişehir köyü yakınlarında bulunan ve Gediz Nehri'ne bağlanan İmren Deresi'nin binlerce yıl boyunca ana kayayı oymasıyla oluşan bir vadidir. Su, rüzgâr ve tektonik hareketlerin şekillendirdiği girintili çıkıntılı, beyaza ve turuncuya çalan kayalıkları ve Türkiye'de ender görülen dev kazan (yatak çukuru) oluşumlarıyla dikkat çeker. 2016'da tabiat parkı ilan edilen alanda piknik alanları, seyir terasları, kuş gözlem kulesi, kamelyalar ve büfe bulunur; yaklaşık 2.500 metrelik bir yürüyüş güzergâhı vardır. Karayolundaki tabeladan yaklaşık 1,5 kilometrelik bir yolla ulaşılır. Yağışlı dönemlerde dere debisi hızla yükselebildiğinden dere yatağında yürürken dikkatli olunmalıdır.",
 "Taşyaran Valley lies near Yenişehir village on the Uşak–İzmir highway, about 45 km from Uşak, carved over thousands of years by the İmren Creek, a tributary of the Gediz River. Shaped by water, wind and tectonic movement, it is notable for its jagged white and orange rocks and for potholes that are rare in Türkiye. Declared a nature park in 2016, it has picnic areas, viewing terraces, a birdwatching tower, gazebos and a kiosk, along with a walking route of about 2,500 m. It is reached by a road of about 1.5 km from the signpost on the highway. As the creek can rise quickly after rain, take care when walking in the stream bed.",
 "Vom İmren-Bach geformtes Tal mit bizarren Felsen und Strudeltöpfen an der Straße Uşak–İzmir, 45 km von Uşak; seit 2016 Naturpark mit 2,5 km Wanderweg und Aussichtsterrassen.",
 "Valle tallado por el arroyo İmren, con rocas recortadas y marmitas de gigante, en la carretera Uşak–İzmir, a 45 km de Uşak; parque natural desde 2016 con sendero de 2,5 km.",
 "وادٍ نحته جدول إمرين بصخور مسننة وحفر دوامية على طريق أوشاك–إزمير على بعد 45 كم من أوشاك؛ حديقة طبيعية منذ 2016 بمسار مشي طوله 2.5 كم.",
 "乌沙克–伊兹密尔公路旁、距乌沙克约45公里的峡谷，由伊姆伦溪冲刷而成，岩石嶙峋并有罕见壶穴；2016年设为自然公园，有2.5公里步道。",
 "उशाक–इज़मिर सड़क पर उशाक से 45 किमी दूर इमरेन धारा से बनी घाटी, ऊबड़-खाबड़ चट्टानें और दुर्लभ जल-गर्त; 2016 से प्राकृतिक उद्यान, 2.5 किमी पैदल मार्ग।",
 "ウシャク–イズミル道沿い、ウシャクから約45kmの渓谷。イムレン川が削った奇岩と珍しいポットホールが見られる。2016年に自然公園となり、2.5kmの遊歩道がある。"),
_k('Y1740', 'amasya-bedesteni', 'Amasya Bedesteni', 'Amasya', 'Karadeniz', 'Kale & Tarihi Yapı', 'k_han', 40.65111, 35.83174, 'ACIK',
 'Amasya Merkez, Dere Mahallesi, Mustafa Kemal Paşa Caddesi', 'Osmanlı (1483)',
 _n('Amasya Bedesten', 'Bedesten von Amasya', 'Bedestén de Amasya', 'بدستان أماسيا', '阿马西亚有顶市场', 'अमास्या बेदेस्तेन', 'アマスヤのベデステン'),
 "Amasya Bedesteni, Amasya kent merkezinde, Bayezid Paşa Camii'nin yakınında bulunan 15. yüzyıl Osmanlı kapalı çarşısıdır. 1483'e tarihlenen yapı, sekizgen kasnaklara oturan dört kubbeyle örtülü, kare planlı kâgir bir bedestendir; yuvarlak kemerli giriş cephesi taş ve tuğlanın almaşık örgüsüyle dikkat çeker. Şehzadeler kenti Amasya'nın ticaret hayatının merkezinde yer alan bedesten, çevresindeki çarşı dokusuyla birlikte bölgenin geleneksel ticaret kültürünü temsil eder ve bugün de dükkânlarıyla kullanılmaya devam eder. Yeşilırmak kıyısındaki Hazeranlar Konağı, Kral Kaya Mezarları ve tarihi camilerle birlikte yürüyerek gezilebilir.",
 "Amasya Bedesten is a 15th-century Ottoman covered market in the centre of Amasya, near the Bayezid Pasha Mosque. Dated to 1483, it is a square masonry bedesten covered by four domes on octagonal drums, with a round-arched entrance facade notable for its alternating courses of stone and brick. At the heart of the commercial life of Amasya, the city of princes, the bedesten and the surrounding bazaar represent the region's traditional trading culture, and it remains in use with its shops today. It can be visited on foot together with the Hazeranlar Mansion, the Rock Tombs of the Kings and the historic mosques along the Yeşilırmak.",
 "Osmanischer Bedesten von 1483 im Zentrum von Amasya, quadratisch mit vier Kuppeln und Eingangsfassade aus Stein-Ziegel-Wechsel; bis heute mit Läden genutzt.",
 "Bedestén otomano de 1483 en el centro de Amasya, de planta cuadrada con cuatro cúpulas y fachada de piedra y ladrillo alternos; sigue en uso con tiendas.",
 "بدستان عثماني (1483) وسط أماسيا، مربع بأربع قباب وواجهة من صفوف الحجر والآجر المتناوبة؛ لا يزال مستخدمًا بمتاجره.",
 "阿马西亚市中心1483年的奥斯曼有顶市场，方形四圆顶，入口立面为石砖交替砌筑，至今仍有商铺营业。",
 "अमास्या के केंद्र में 1483 का उस्मानी बेदेस्तेन, चार गुंबदों वाला वर्गाकार भवन, पत्थर-ईंट की बारी-बारी चिनाई वाला प्रवेश मुख; आज भी दुकानों सहित उपयोग में।",
 "アマスヤ中心部にある1483年のオスマン期ベデステン（屋根付き市場）。正方形に4つのドーム、石と煉瓦を交互に積んだ入口。現在も店舗が営業。"),
]
