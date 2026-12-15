# 106. grup: Erzurum, Malatya (GPT 2-3. tur; doğrulandı 15.12.2026). Konum: OSM/Nominatim; Girmana: köy noktası (yaklaşık).
# Kaynaklar: dergipark (Caferiye), AA/TRT/A Haber/Kure (Günpınar), AA/NTV/Hürriyet DN/Kure/GoTürkiye (Girmana).
def _n(en, de, es, ar, zh, hi, ja):
    return dict(en=en, de=de, es=es, ar=ar, zh=zh, hi=hi, ja=ja)

K = [
dict(
 sid='Y1703', slug='caferiye-camii-erzurum', name='Caferiye Camii (Erzurum)', city='Erzurum', region='Doğu Anadolu',
 type='Dini Yapı', sub='d_cami', lat=39.90642, lng=41.27542, img=None, kod='IBADET',
 konum='Yakutiye, Cumhuriyet Caddesi', donem='Osmanlı (1648)',
 n=_n('Caferiye Mosque (Erzurum)', 'Caferiye-Moschee (Erzurum)', 'Mezquita Caferiye (Erzurum)', 'جامع جعفرية (أرضروم)', '贾费里耶清真寺（埃尔祖鲁姆）', 'जाफ़रिये मस्जिद (एर्ज़ुरुम)', 'ジャフェリイェ・モスク（エルズルム）'),
 texts=dict(
  tr="Caferiye Camii, Erzurum'un Yakutiye ilçesinde, Cumhuriyet Caddesi üzerinde bulunan 17. yüzyıl Osmanlı camisidir. 17. yüzyıl Erzurum'unun ilmi ve hayırseverliğiyle tanınan önde gelen isimlerinden Cafer Efendi tarafından 1648'de, başlangıçta bir külliye olarak yaptırılmıştır; Evliya Çelebi de Cafer Efendi'den ve onun mektebinden söz eder. Caminin ana kubbesi dört yarım kubbeyle desteklenir, minaresi tek şerefelidir; yapı, Osmanlı mimarisinin tipik bir örneği olarak değerlendirilir. Mahfilin kuzey duvarında, vakfiyesinin Türkçe özeti 14 satır hâlinde nesih yazıyla mermere işlenmiştir; kitabe ve pencere alınlıklarındaki yazılar hat sanatının kayda değer örnekleri arasındadır. Cafer Efendi'nin mezarı son cemaat yerinin doğusundadır. 1978'de tescil edilen cami, Vakıflar mülkiyetindedir ve ibadete açıktır.",
  en="Caferiye Mosque is a 17th-century Ottoman mosque on Cumhuriyet Street in the Yakutiye district of Erzurum. It was built in 1648, originally as a complex, by Cafer Efendi, one of the leading figures of 17th-century Erzurum, known for his learning and philanthropy; Evliya Çelebi mentions Cafer Efendi and his school. The main dome rests on four half-domes and the minaret has a single balcony; the building is regarded as a typical example of Ottoman architecture. On the north wall of the gallery, a 14-line Turkish summary of the endowment deed is carved in naskh script on marble, and the inscriptions and window-pediment texts are notable examples of calligraphy. Cafer Efendi's grave lies east of the porch. Registered in 1978, the mosque belongs to the Foundations and is open for worship.",
  de="Osmanische Moschee von 1648 an der Cumhuriyet-Straße in Erzurum, gestiftet von Cafer Efendi; Hauptkuppel mit vier Halbkuppeln, bedeutende Kalligrafie; aktive Moschee.",
  es="Mezquita otomana de 1648 en la calle Cumhuriyet de Erzurum, fundada por Cafer Efendi; cúpula principal con cuatro semicúpulas y notable caligrafía; en uso.",
  ar="جامع عثماني من عام 1648 في شارع الجمهورية بأرضروم، أسسه جعفر أفندي؛ قبة رئيسية مع أربعة أنصاف قباب وخطوط مميزة؛ مسجد عامل.",
  zh="埃尔祖鲁姆共和大街上的奥斯曼清真寺（1648年），由贾费尔·埃芬迪兴建，主穹顶由四个半穹顶支撑，书法铭文珍贵；仍在使用。",
  hi="एर्ज़ुरुम के जम्हूरियत मार्ग पर 1648 की उस्मानी मस्जिद, जाफ़र एफ़ेंदी द्वारा; चार अर्ध-गुंबदों पर मुख्य गुंबद, उल्लेखनीय सुलेख; सक्रिय मस्जिद।",
  ja="エルズルムのジュムフリイェト通りにある1648年のオスマン朝モスク。ジャフェル・エフェンディ建立、4つの半ドームが主ドームを支え、書の銘文が見事。現役。")),
dict(
 sid='Y1704', slug='gunpinar-selalesi-darende', name='Günpınar Şelalesi ve Kanyonu', city='Malatya', region='Doğu Anadolu',
 type='Şelale', sub='Şelale', lat=38.55609, lng=37.42266, img=None, kod='DOGA',
 konum='Darende, Günpınar Mahallesi', donem='Doğal Alan',
 n=_n('Günpınar Waterfall and Canyon', 'Günpınar-Wasserfall', 'Cascada de Günpınar', 'شلال غونبينار', '贡珀纳尔瀑布', 'ग्युनपिनार झरना', 'ギュンプナル滝'),
 texts=dict(
  tr="Günpınar Şelalesi, Malatya'nın Darende ilçesinde, Günpınar Mahallesi yakınında, aynı adı taşıyan kanyonun bitimindeki sarp kayalıklar arasında bulunan bir şelaledir. Günpınar Deresi'nin kaynağından çıkan sular kayalar arasından hızla akarak yaklaşık 15 metre yükseklikten dökülür. El değmemiş doğası, kanyonu ve bitki örtüsüyle 'Bozkırın yeşil cenneti' olarak anılan alan, Tarım ve Orman Bakanlığı tarafından Türkiye'nin 243. tabiat parkı ilan edilmiştir. Yılın dört mevsimi farklı görünüm sunar: ilkbaharda yeşil, sonbaharda renkli, sert kışlarda ise şelalenin büyük bölümü donar. Alanda seyir platformları, piknik yerleri ve kafe bulunur. Darende'deki Tohma Kanyonu ve tarihi Zengibar Kalesi ile birlikte gezilebilir.",
  en="Günpınar Waterfall lies near the Günpınar neighbourhood of Darende district, Malatya, among the steep cliffs at the end of the canyon of the same name. Water from the source of the Günpınar Stream rushes between the rocks and falls about 15 m. Known as the 'green paradise of the steppe' for its unspoilt nature, canyon and vegetation, the area was declared Turkey's 243rd nature park by the Ministry of Agriculture and Forestry. It looks different in every season: green in spring, colourful in autumn, and in hard winters much of the waterfall freezes. There are viewing platforms, picnic spots and a café. It can be combined with the Tohma Canyon and the historic Zengibar Castle in Darende.",
  de="Rund 15 m hoher Wasserfall am Ende der Günpınar-Schlucht bei Darende (Malatya), Naturpark; Aussichtsplattformen, im Winter teils gefroren.",
  es="Cascada de unos 15 m al final del cañón de Günpınar, cerca de Darende (Malatya), parque natural; miradores y, en invierno, parcialmente helada.",
  ar="شلال بارتفاع نحو 15 م في نهاية وادي غونبينار قرب دارنده (ملاطية)، حديقة طبيعية؛ منصات مشاهدة ويتجمد جزئيًا شتاءً.",
  zh="马拉蒂亚达伦德县贡珀纳尔峡谷尽头约15米高的瀑布，自然公园，设观景台，冬季部分结冰。",
  hi="मलात्या के दारेंदे में ग्युनपिनार घाटी के अंत में लगभग 15 मीटर ऊँचा झरना, प्राकृतिक उद्यान; दर्शन मंच, सर्दियों में आंशिक रूप से जमता है।",
  ja="マラティヤ県ダレンデ、ギュンプナル峡谷の奥にある高さ約15mの滝。自然公園で展望台があり、厳冬期には一部が凍る。")),
dict(
 sid='Y1705', slug='girmana-kanyonu-hekimhan', name='Girmana Kanyonu', city='Malatya', region='Doğu Anadolu',
 type='Kanyon', sub='Kanyon', lat=38.69779, lng=37.96736, img=None, kod='DOGA',
 konum='Hekimhan, Girmana (İpekyolu) Mahallesi (konum yaklaşık)', donem='Doğal Alan',
 n=_n('Girmana Canyon', 'Girmana-Schlucht', 'Cañón de Girmana', 'وادي غيرمانا', '吉尔马纳峡谷', 'गिरमाना घाटी', 'ギルマナ峡谷'),
 texts=dict(
  tr="Girmana Kanyonu, Malatya'nın Hekimhan ilçesine bağlı Girmana (İpekyolu) Mahallesi sınırlarında, Malatya merkezine yaklaşık 60 kilometre, Hekimhan ilçe merkezine yaklaşık 20 kilometre uzaklıkta bulunan bir kanyondur. Uzun süreli akıntılarla şekillenmiş sarp kayalıklardan oluşan kanyonun içinden Kuru Çay geçer; çayın debisi bölgeyi rafting gibi su sporları için elverişli kılar. Yerel yönetim, oluşumun yaklaşık 35 milyon yıllık bir geçmişe dayandığını belirtmektedir. Vadide sarp kayalıklar ve teraslar boyunca uzanan yaklaşık 4 kilometrelik bir yürüyüş yolu ile mesire alanı bulunur; kanyon tarihi unsurları ve doğal güzellikleriyle de dikkat çeker. İşaret noktası Girmana yerleşimini gösterir, yaklaşıktır.",
  en="Girmana Canyon lies within the Girmana (İpekyolu) neighbourhood of Hekimhan district, Malatya, about 60 km from central Malatya and about 20 km from the centre of Hekimhan. Made of steep cliffs shaped by long-term water flow, the canyon is crossed by the Kuru Stream, whose flow makes the area suitable for water sports such as rafting. The local municipality says the formation dates back about 35 million years. The valley has a walking trail of about 4 km along its cliffs and terraces and a picnic area, and the canyon is also noted for its historical features and natural beauty. The map point marks the Girmana settlement and is approximate.",
  de="Schlucht des Kuru-Bachs bei Hekimhan (Malatya), etwa 60 km von Malatya; Steilwände, rund 4 km langer Wanderweg, Picknickplatz und Rafting-Potenzial.",
  es="Cañón del arroyo Kuru cerca de Hekimhan (Malatya), a unos 60 km de Malatya; paredes escarpadas, sendero de unos 4 km, merendero y potencial para rafting.",
  ar="وادي جدول كورو قرب حكيم خان (ملاطية) على بعد نحو 60 كم من ملاطية؛ منحدرات صخرية ومسار مشي نحو 4 كم ومنطقة نزهة وإمكانية للتجديف.",
  zh="马拉蒂亚省海基姆汉附近库鲁溪切割的峡谷，距马拉蒂亚约60公里；峭壁、约4公里步道与野餐区，适合漂流。",
  hi="मलात्या के हेकिमहान के पास कुरु धारा की घाटी, मलात्या से लगभग 60 किमी; खड़ी चट्टानें, लगभग 4 किमी पैदल पथ, पिकनिक स्थल, राफ़्टिंग।",
  ja="マラティヤ県ヘキムハン近郊、クル川が刻んだ峡谷（マラティヤから約60km）。断崖、約4kmの遊歩道、ピクニック場があり、ラフティングにも適する。")),
]
