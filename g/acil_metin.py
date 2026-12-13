# Acil durum ve ilk yardım sayfası metinleri (8 dil)
# Kaynaklar: 112 Acil Çağrı Merkezi kılavuzu (112.gov.tr), Sağlık Bakanlığı (sıcak çarpması),
# Türk Kızılay okul ilk yardım rehberi 2025 (bayılma, kırık), MEB İlk Yardım (yılan ısırığı),
# KKTC Dışişleri Bakanlığı (KKTC numaraları), İçişleri Bakanlığı (112 yabancı dil desteği).

# Gösterilecek Türkçe cümleler (her dilde karşılığıyla)
CUMLE_TR = [
    "Lütfen yardım edin!",
    "Lütfen 112'yi arayın, ambulans gerekiyor.",
    "Türkçe bilmiyorum.",
    "Bu kişi düştü ve yaralandı.",
    "Bu kişi bayıldı.",
    "Bu kişi nefes alamıyor.",
    "Alerjim var.",
    "Burası neresi? Adresi söyler misiniz?",
]

M = {}

M['tr'] = dict(
title="Acil durum ve ilk yardım",
desc="Müze, ören yeri veya kent gezisinde biri rahatsızlanır, düşer ya da yaralanırsa: 112'yi arayın, konumunuzu paylaşın, ambulans gelene kadar yapılacaklar.",
body="""
<div class="acil-ust"><p class="acil-big">Türkiye'de tüm acil durumlar için tek numara: <a class="acil-tel" href="tel:112">📞 112</a></p>
<p>Ambulans, itfaiye, polis, jandarma, AFAD ve sahil güvenlik hepsi <b>112</b> altında toplanmıştır. Arama ücretsizdir. 112 çağrı merkezleri Türkçenin yanında <b>İngilizce, Arapça, Almanca ve Rusça</b> çağrıları da karşılayabilir.</p></div>
<div id="acilkonum" class="acil-konum"></div>
<h2>112'yi aradığınızda</h2>
<ol><li>Sakin olun. Panik içindeyseniz telefonu yanınızdaki sakin birine verin.</li>
<li>Ne olduğunu kısaca söyleyin: "Biri düştü", "Biri bayıldı", "Nefes alamıyor".</li>
<li>Nerede olduğunuzu net söyleyin: ören yerinin ya da müzenin adı, ilçe ve il. Bu sayfadaki <b>Konumumu göster</b> düğmesi koordinatlarınızı da verir.</li>
<li>Kaç kişi etkilendiğini ve durumlarını anlatın.</li>
<li>Görevli söylemeden telefonu kapatmayın, verilen talimatları uygulayın.</li>
<li>Görevli varsa (gişe, bekçi, müze personeli) hemen haber verin; yerin girişini ve en kolay ulaşım yolunu bilirler.</li></ol>
<h2>Ambulans gelene kadar</h2>
<div class="acil-kart"><h3>Tepki vermiyor, normal nefes almıyor</h3><p>Hemen 112'yi arayın ve telefonun hoparlörünü açın. Görevli size göğüs basısını adım adım tarif eder. Yakında bir otomatik şok cihazı (OED/AED) varsa birine getirtin.</p></div>
<div class="acil-kart"><h3>Sıcak çarpması</h3><p>Ateş, aşırı halsizlik, baş dönmesi, bilinç bulanıklığı görülebilir. Kişiyi hemen serin, gölge ve havadar bir yere alın, sıkı giysilerini gevşetin, ıslak bezle serinletin. <b>Bilinci kapalıysa ağzından su vermeyin.</b></p></div>
<div class="acil-kart"><h3>Bayılma</h3><p>Kişiyi sırtüstü yatırın, ayaklarını yaklaşık 30 cm kaldırın, başını yana çevirin ve 112'yi arayın. Kalabalığı uzaklaştırın. Su içirmeye ya da kolonya koklatmaya çalışmayın.</p></div>
<div class="acil-kart"><h3>Düşme, olası kırık</h3><p>Yaralıyı gereksiz yere hareket ettirmeyin; baş, boyun veya sırt yaralanmasından şüpheleniyorsanız asla kaldırmayın. Kırık olabilecek bölgeyi oynatmayın, kişiyi örtüp sıcak tutun ve 112'yi bekleyin.</p></div>
<div class="acil-kart"><h3>Kanama</h3><p>Yaranın üzerine temiz bir bezle doğrudan ve sürekli bastırın. Bez kana bulanırsa kaldırmayın, üstüne yenisini koyup bastırmaya devam edin.</p></div>
<div class="acil-kart"><h3>Yılan veya akrep</h3><p>Hemen o bölgeden uzaklaşın. Kişiyi sakinleştirin ve ısırılan yeri hareketsiz tutun. Yarayı <b>emmeyin, kesmeyin, turnike uygulamayın</b>; en kısa sürede sağlık kuruluşuna ulaşın.</p></div>
<div class="acil-kart"><h3>Arı sokması ve alerji</h3><p>Nefes darlığı, yüzde, dudakta ya da dilde şişme, yaygın kaşıntı varsa vakit kaybetmeden 112'yi arayın. Hafif durumlarda iğne görünüyorsa çıkarın ve soğuk uygulayın.</p></div>
<h2>Önlem</h2>
<ul><li>Ören yerlerinde gölge azdır: yanınıza su, şapka alın; yazın öğle saatlerinden kaçının.</li>
<li>Taş zemin, merdiven ve surlarda kaymaz ayakkabı giyin; korkuluksuz kenarlara yaklaşmayın.</li>
<li>Telefonunuzun şarjı dolu olsun, kronik hastalığınız ve ilaçlarınız yanınızdaki kişi tarafından bilinsin.</li></ul>
<h2>Türkçe bilmeyenler için gösterilecek cümleler</h2>
<p>Ekranı yanınızdaki kişiye gösterin.</p>
{CUMLELER}
<h2>Kuzey Kıbrıs Türk Cumhuriyeti (KKTC)</h2>
<p>KKTC'de numaralar ayrıdır: <a href="tel:112"><b>112</b></a> ambulans / ilk yardım, <a href="tel:155"><b>155</b></a> polis, <a href="tel:199"><b>199</b></a> itfaiye, <a href="tel:177"><b>177</b></a> orman yangını, <a href="tel:101"><b>101</b></a> sivil savunma.</p>
<h2>Türkiye'de yaşayanlar için</h2>
<p>İçişleri Bakanlığının <b>HAYAT 112 Acil</b> uygulamasıyla konum, fotoğraf ve video ekleyerek ihbar yapılabilir. Uygulamaya e-Devlet bilgileriyle giriş yapılır.</p>
<p class="note">Bu sayfa genel bilgi verir, tıbbi yardımın yerine geçmez. Her durumda önce 112'yi arayın ve görevlinin talimatlarına uyun. Kaynaklar: 112 Acil Çağrı Merkezi, Sağlık Bakanlığı, Türk Kızılay, MEB İlk Yardım, KKTC Dışişleri Bakanlığı.</p>
""")

M['en'] = dict(
title="Emergencies and first aid",
desc="If someone falls ill, falls or is injured at a museum, archaeological site or in town: call 112, share your location, and what to do until the ambulance arrives.",
body="""
<div class="acil-ust"><p class="acil-big">One number for every emergency in Türkiye: <a class="acil-tel" href="tel:112">📞 112</a></p>
<p>Ambulance, fire brigade, police, gendarmerie, AFAD (disaster response) and coast guard are all reached on <b>112</b>. The call is free. Besides Turkish, 112 call centres can take calls in <b>English, Arabic, German and Russian</b>.</p></div>
<div id="acilkonum" class="acil-konum"></div>
<h2>When you call 112</h2>
<ol><li>Stay calm. If you are panicking, hand the phone to someone calmer.</li>
<li>Say briefly what happened: "Someone fell", "Someone fainted", "He/She can't breathe".</li>
<li>Say clearly where you are: the name of the site or museum, the district and the province. The <b>Show my location</b> button on this page also gives your coordinates.</li>
<li>Say how many people are affected and how they are.</li>
<li>Do not hang up until the operator tells you to, and follow their instructions.</li>
<li>Tell any staff on site (ticket office, guard, museum staff) at once; they know the entrance and the easiest access route.</li></ol>
<h2>Until the ambulance arrives</h2>
<div class="acil-kart"><h3>Unresponsive, not breathing normally</h3><p>Call 112 immediately and put the phone on speaker. The operator will guide you through chest compressions step by step. If there is an automated external defibrillator (AED) nearby, send someone to fetch it.</p></div>
<div class="acil-kart"><h3>Heatstroke</h3><p>Signs can include fever, extreme weakness, dizziness and confusion. Move the person at once to a cool, shaded, airy place, loosen tight clothing and cool them with a wet cloth. <b>If they are not fully conscious, give nothing to drink.</b></p></div>
<div class="acil-kart"><h3>Fainting</h3><p>Lay the person on their back, raise their legs about 30 cm, turn their head to the side and call 112. Keep the crowd back. Do not try to make them drink or sniff cologne.</p></div>
<div class="acil-kart"><h3>A fall, possible fracture</h3><p>Do not move the injured person unnecessarily; if you suspect a head, neck or back injury, never lift them. Do not move a limb that may be broken; cover the person to keep them warm and wait for 112.</p></div>
<div class="acil-kart"><h3>Bleeding</h3><p>Press directly and firmly on the wound with a clean cloth. If the cloth soaks through, do not remove it; put another on top and keep pressing.</p></div>
<div class="acil-kart"><h3>Snake or scorpion</h3><p>Move away from the spot at once. Keep the person calm and the bitten part still. <b>Do not suck or cut the wound and do not apply a tourniquet</b>; get to a health facility as soon as possible.</p></div>
<div class="acil-kart"><h3>Bee sting and allergy</h3><p>If there is shortness of breath, swelling of the face, lips or tongue, or widespread itching, call 112 without delay. In mild cases, remove the sting if visible and apply something cold.</p></div>
<h2>Prevention</h2>
<ul><li>Archaeological sites have little shade: carry water and a hat, and avoid the midday hours in summer.</li>
<li>Wear non-slip shoes on stone paving, stairs and city walls; keep away from unfenced edges.</li>
<li>Keep your phone charged, and make sure your companions know about any chronic illness and medication.</li></ul>
<h2>Phrases to show if you don't speak Turkish</h2>
<p>Show the screen to someone nearby.</p>
{CUMLELER}
<h2>Northern Cyprus (TRNC)</h2>
<p>Numbers differ in the TRNC: <a href="tel:112"><b>112</b></a> ambulance / first aid, <a href="tel:155"><b>155</b></a> police, <a href="tel:199"><b>199</b></a> fire, <a href="tel:177"><b>177</b></a> forest fire, <a href="tel:101"><b>101</b></a> civil defence.</p>
<p class="note">This page gives general information and does not replace medical help. Always call 112 first and follow the operator's instructions. Sources: 112 Emergency Call Centre, Turkish Ministry of Health, Turkish Red Crescent, Ministry of National Education first-aid materials, TRNC Ministry of Foreign Affairs.</p>
""",
cum=["Please help!","Please call 112, we need an ambulance.","I don't speak Turkish.","This person fell and is injured.","This person has fainted.","This person can't breathe.","I have an allergy.","Where are we? Can you tell me the address?"])

M['de'] = dict(
title="Notfall und Erste Hilfe",
desc="Wenn jemand in einem Museum, einer Ausgrabungsstätte oder in der Stadt erkrankt, stürzt oder sich verletzt: 112 anrufen, Standort teilen und was bis zum Eintreffen des Rettungswagens zu tun ist.",
body="""
<div class="acil-ust"><p class="acil-big">Eine Nummer für alle Notfälle in der Türkei: <a class="acil-tel" href="tel:112">📞 112</a></p>
<p>Rettungsdienst, Feuerwehr, Polizei, Gendarmerie, Katastrophenschutz (AFAD) und Küstenwache sind alle unter <b>112</b> erreichbar. Der Anruf ist kostenlos. Die 112-Leitstellen nehmen neben Türkisch auch Anrufe auf <b>Englisch, Arabisch, Deutsch und Russisch</b> an.</p></div>
<div id="acilkonum" class="acil-konum"></div>
<h2>Wenn Sie 112 anrufen</h2>
<ol><li>Bleiben Sie ruhig. Wenn Sie in Panik sind, geben Sie das Telefon einer ruhigeren Person.</li>
<li>Sagen Sie kurz, was passiert ist: „Jemand ist gestürzt“, „Jemand ist ohnmächtig“, „Er/Sie bekommt keine Luft“.</li>
<li>Sagen Sie deutlich, wo Sie sind: Name der Stätte oder des Museums, Bezirk und Provinz. Die Schaltfläche <b>Meinen Standort zeigen</b> auf dieser Seite liefert auch Ihre Koordinaten.</li>
<li>Sagen Sie, wie viele Personen betroffen sind und in welchem Zustand.</li>
<li>Legen Sie erst auf, wenn die Leitstelle es sagt, und folgen Sie den Anweisungen.</li>
<li>Informieren Sie sofort das Personal vor Ort (Kasse, Wächter, Museumspersonal); es kennt den Eingang und den schnellsten Zufahrtsweg.</li></ol>
<h2>Bis der Rettungswagen kommt</h2>
<div class="acil-kart"><h3>Reagiert nicht, atmet nicht normal</h3><p>Rufen Sie sofort 112 an und schalten Sie den Lautsprecher ein. Die Leitstelle leitet Sie Schritt für Schritt bei der Herzdruckmassage an. Ist ein Defibrillator (AED) in der Nähe, lassen Sie ihn holen.</p></div>
<div class="acil-kart"><h3>Hitzschlag</h3><p>Anzeichen können Fieber, starke Schwäche, Schwindel und Verwirrtheit sein. Bringen Sie die Person sofort an einen kühlen, schattigen, luftigen Ort, lockern Sie enge Kleidung und kühlen Sie sie mit einem nassen Tuch. <b>Ist sie nicht voll bei Bewusstsein, nichts zu trinken geben.</b></p></div>
<div class="acil-kart"><h3>Ohnmacht</h3><p>Legen Sie die Person auf den Rücken, heben Sie die Beine etwa 30 cm an, drehen Sie den Kopf zur Seite und rufen Sie 112 an. Halten Sie Schaulustige fern. Versuchen Sie nicht, ihr etwas zu trinken zu geben oder Kölnisch Wasser riechen zu lassen.</p></div>
<div class="acil-kart"><h3>Sturz, möglicher Knochenbruch</h3><p>Bewegen Sie die verletzte Person nicht unnötig; bei Verdacht auf Kopf-, Hals- oder Rückenverletzung niemals anheben. Bewegen Sie eine möglicherweise gebrochene Gliedmaße nicht, decken Sie die Person zu und warten Sie auf die 112.</p></div>
<div class="acil-kart"><h3>Blutung</h3><p>Drücken Sie mit einem sauberen Tuch direkt und fest auf die Wunde. Wenn das Tuch durchblutet, nicht abnehmen, sondern ein weiteres darauflegen und weiter drücken.</p></div>
<div class="acil-kart"><h3>Schlange oder Skorpion</h3><p>Entfernen Sie sich sofort von der Stelle. Beruhigen Sie die Person und halten Sie den gebissenen Körperteil ruhig. Die Wunde <b>nicht aussaugen, nicht einschneiden, nicht abbinden</b>; so schnell wie möglich eine Gesundheitseinrichtung aufsuchen.</p></div>
<div class="acil-kart"><h3>Bienenstich und Allergie</h3><p>Bei Atemnot, Schwellung von Gesicht, Lippen oder Zunge oder starkem Juckreiz am ganzen Körper sofort 112 anrufen. In leichten Fällen einen sichtbaren Stachel entfernen und kühlen.</p></div>
<h2>Vorbeugung</h2>
<ul><li>Ausgrabungsstätten bieten wenig Schatten: Wasser und Hut mitnehmen, im Sommer die Mittagsstunden meiden.</li>
<li>Auf Steinpflaster, Treppen und Stadtmauern rutschfeste Schuhe tragen; ungesicherten Kanten fernbleiben.</li>
<li>Handy geladen halten; Begleiter sollten von chronischen Krankheiten und Medikamenten wissen.</li></ul>
<h2>Sätze zum Zeigen, wenn Sie kein Türkisch sprechen</h2>
<p>Zeigen Sie den Bildschirm einer Person in Ihrer Nähe.</p>
{CUMLELER}
<h2>Nordzypern (TRNC)</h2>
<p>In Nordzypern gelten eigene Nummern: <a href="tel:112"><b>112</b></a> Rettungsdienst / Erste Hilfe, <a href="tel:155"><b>155</b></a> Polizei, <a href="tel:199"><b>199</b></a> Feuerwehr, <a href="tel:177"><b>177</b></a> Waldbrand, <a href="tel:101"><b>101</b></a> Zivilschutz.</p>
<p class="note">Diese Seite bietet allgemeine Informationen und ersetzt keine ärztliche Hilfe. Rufen Sie immer zuerst 112 an und folgen Sie den Anweisungen der Leitstelle. Quellen: 112-Notrufzentrale, türkisches Gesundheitsministerium, Türkischer Roter Halbmond, Erste-Hilfe-Material des Bildungsministeriums, Außenministerium der TRNC.</p>
""",
cum=["Bitte helfen Sie!","Bitte rufen Sie 112 an, wir brauchen einen Krankenwagen.","Ich spreche kein Türkisch.","Diese Person ist gestürzt und verletzt.","Diese Person ist ohnmächtig.","Diese Person bekommt keine Luft.","Ich habe eine Allergie.","Wo sind wir? Können Sie mir die Adresse sagen?"])

M['es'] = dict(
title="Emergencias y primeros auxilios",
desc="Si alguien se siente mal, se cae o se lesiona en un museo, un yacimiento arqueológico o en la ciudad: llame al 112, comparta su ubicación y qué hacer hasta que llegue la ambulancia.",
body="""
<div class="acil-ust"><p class="acil-big">Un solo número para todas las emergencias en Turquía: <a class="acil-tel" href="tel:112">📞 112</a></p>
<p>Ambulancia, bomberos, policía, gendarmería, AFAD (gestión de desastres) y guardacostas se contactan en el <b>112</b>. La llamada es gratuita. Además del turco, los centros 112 pueden atender llamadas en <b>inglés, árabe, alemán y ruso</b>.</p></div>
<div id="acilkonum" class="acil-konum"></div>
<h2>Al llamar al 112</h2>
<ol><li>Mantenga la calma. Si está nervioso, pase el teléfono a alguien más tranquilo.</li>
<li>Diga brevemente qué ha pasado: «Alguien se ha caído», «Alguien se ha desmayado», «No puede respirar».</li>
<li>Diga claramente dónde está: el nombre del yacimiento o museo, el distrito y la provincia. El botón <b>Mostrar mi ubicación</b> de esta página también le da sus coordenadas.</li>
<li>Indique cuántas personas están afectadas y cómo están.</li>
<li>No cuelgue hasta que el operador se lo indique y siga sus instrucciones.</li>
<li>Avise enseguida al personal del lugar (taquilla, vigilante, personal del museo); conocen la entrada y el acceso más fácil.</li></ol>
<h2>Hasta que llegue la ambulancia</h2>
<div class="acil-kart"><h3>No responde, no respira con normalidad</h3><p>Llame al 112 de inmediato y ponga el altavoz. El operador le guiará paso a paso en las compresiones torácicas. Si hay un desfibrilador (DEA) cerca, pida a alguien que lo traiga.</p></div>
<div class="acil-kart"><h3>Golpe de calor</h3><p>Puede haber fiebre, debilidad extrema, mareo y confusión. Lleve a la persona enseguida a un lugar fresco, a la sombra y ventilado, afloje la ropa ajustada y refrésquela con un paño húmedo. <b>Si no está plenamente consciente, no le dé de beber.</b></p></div>
<div class="acil-kart"><h3>Desmayo</h3><p>Tumbe a la persona boca arriba, eleve sus piernas unos 30 cm, gire su cabeza hacia un lado y llame al 112. Aparte a los curiosos. No intente darle de beber ni hacerle oler colonia.</p></div>
<div class="acil-kart"><h3>Caída, posible fractura</h3><p>No mueva al herido sin necesidad; si sospecha una lesión de cabeza, cuello o espalda, nunca lo levante. No mueva una extremidad que pueda estar rota; abríguelo y espere al 112.</p></div>
<div class="acil-kart"><h3>Hemorragia</h3><p>Presione directa y firmemente sobre la herida con un paño limpio. Si el paño se empapa, no lo retire: ponga otro encima y siga presionando.</p></div>
<div class="acil-kart"><h3>Serpiente o escorpión</h3><p>Aléjese del lugar enseguida. Calme a la persona y mantenga inmóvil la zona mordida. <b>No succione ni corte la herida y no aplique torniquete</b>; acuda cuanto antes a un centro sanitario.</p></div>
<div class="acil-kart"><h3>Picadura de abeja y alergia</h3><p>Si hay dificultad para respirar, hinchazón de cara, labios o lengua, o picor generalizado, llame al 112 sin demora. En casos leves, retire el aguijón si se ve y aplique frío.</p></div>
<h2>Prevención</h2>
<ul><li>Los yacimientos tienen poca sombra: lleve agua y sombrero y evite las horas centrales del día en verano.</li>
<li>Use calzado antideslizante en suelos de piedra, escaleras y murallas; no se acerque a bordes sin barandilla.</li>
<li>Lleve el móvil cargado y que sus acompañantes conozcan sus enfermedades crónicas y medicamentos.</li></ul>
<h2>Frases para mostrar si no habla turco</h2>
<p>Muestre la pantalla a alguien cercano.</p>
{CUMLELER}
<h2>Chipre del Norte (RTNC)</h2>
<p>En la RTNC los números son distintos: <a href="tel:112"><b>112</b></a> ambulancia / primeros auxilios, <a href="tel:155"><b>155</b></a> policía, <a href="tel:199"><b>199</b></a> bomberos, <a href="tel:177"><b>177</b></a> incendios forestales, <a href="tel:101"><b>101</b></a> protección civil.</p>
<p class="note">Esta página ofrece información general y no sustituye la ayuda médica. Llame siempre primero al 112 y siga las instrucciones del operador. Fuentes: Centro de Llamadas de Emergencia 112, Ministerio de Sanidad de Turquía, Media Luna Roja Turca, material de primeros auxilios del Ministerio de Educación, Ministerio de Asuntos Exteriores de la RTNC.</p>
""",
cum=["¡Ayúdeme, por favor!","Por favor, llame al 112, necesitamos una ambulancia.","No hablo turco.","Esta persona se ha caído y está herida.","Esta persona se ha desmayado.","Esta persona no puede respirar.","Tengo una alergia.","¿Dónde estamos? ¿Puede decirme la dirección?"])

M['ar'] = dict(
title="الطوارئ والإسعافات الأولية",
desc="إذا مرض شخص أو سقط أو أصيب في متحف أو موقع أثري أو في المدينة: اتصل بالرقم 112، وشارك موقعك، وما يجب فعله حتى وصول الإسعاف.",
body="""
<div class="acil-ust"><p class="acil-big">رقم واحد لجميع حالات الطوارئ في تركيا: <a class="acil-tel" href="tel:112">📞 112</a></p>
<p>الإسعاف والإطفاء والشرطة والدرك وإدارة الكوارث (AFAD) وخفر السواحل كلها على الرقم <b>112</b>. الاتصال مجاني. وإلى جانب التركية، يمكن لمراكز 112 استقبال المكالمات <b>بالإنجليزية والعربية والألمانية والروسية</b>.</p></div>
<div id="acilkonum" class="acil-konum"></div>
<h2>عند الاتصال بالرقم 112</h2>
<ol><li>حافظ على هدوئك. إن كنت مرتبكًا فأعطِ الهاتف لشخص أهدأ.</li>
<li>قل باختصار ما حدث: «سقط شخص»، «أُغمي على شخص»، «لا يستطيع التنفس».</li>
<li>حدّد مكانك بوضوح: اسم الموقع أو المتحف، والقضاء والولاية. يعطيك زر <b>أظهر موقعي</b> في هذه الصفحة إحداثياتك أيضًا.</li>
<li>اذكر عدد المصابين وحالتهم.</li>
<li>لا تُنهِ المكالمة حتى يطلب منك الموظف ذلك، واتبع تعليماته.</li>
<li>أبلغ العاملين في المكان فورًا (شباك التذاكر، الحارس، موظفي المتحف)؛ فهم يعرفون المدخل وأسهل طريق للوصول.</li></ol>
<h2>حتى وصول الإسعاف</h2>
<div class="acil-kart"><h3>لا يستجيب ولا يتنفس بشكل طبيعي</h3><p>اتصل بالرقم 112 فورًا وشغّل مكبر الصوت. سيرشدك الموظف خطوة بخطوة إلى الضغط على الصدر. إن كان هناك جهاز صدمات كهربائية آلي (AED) قريب فاطلب من أحدهم إحضاره.</p></div>
<div class="acil-kart"><h3>ضربة الحر</h3><p>قد تظهر حمى وضعف شديد ودوار وتشوش. انقل الشخص فورًا إلى مكان بارد مظلل جيد التهوية، وفكّ الملابس الضيقة، وبرّده بقطعة قماش مبللة. <b>إن لم يكن واعيًا تمامًا فلا تعطه شيئًا ليشربه.</b></p></div>
<div class="acil-kart"><h3>الإغماء</h3><p>مدّد الشخص على ظهره، وارفع ساقيه نحو 30 سم، وأدر رأسه إلى الجانب، واتصل بالرقم 112. أبعد المتجمهرين. لا تحاول أن تسقيه أو تجعله يشمّ الكولونيا.</p></div>
<div class="acil-kart"><h3>السقوط واحتمال الكسر</h3><p>لا تحرّك المصاب دون داعٍ؛ وإن اشتبهت في إصابة الرأس أو الرقبة أو الظهر فلا ترفعه أبدًا. لا تحرّك الطرف الذي قد يكون مكسورًا، وغطِّ المصاب ليبقى دافئًا، وانتظر فريق 112.</p></div>
<div class="acil-kart"><h3>النزيف</h3><p>اضغط مباشرة وبقوة على الجرح بقطعة قماش نظيفة. إذا تشبّعت بالدم فلا ترفعها، بل ضع فوقها قطعة أخرى وواصل الضغط.</p></div>
<div class="acil-kart"><h3>ثعبان أو عقرب</h3><p>ابتعد عن المكان فورًا. هدّئ الشخص وأبقِ الجزء الملدوغ ساكنًا. <b>لا تمصّ الجرح ولا تجرحه ولا تربط رباطًا ضاغطًا</b>؛ واذهب إلى مرفق صحي في أسرع وقت.</p></div>
<div class="acil-kart"><h3>لسعة النحل والحساسية</h3><p>إذا ظهر ضيق في التنفس أو تورم في الوجه أو الشفتين أو اللسان أو حكة منتشرة فاتصل بالرقم 112 فورًا. في الحالات الخفيفة أزل الإبرة إن كانت ظاهرة وضع شيئًا باردًا.</p></div>
<h2>الوقاية</h2>
<ul><li>الظل قليل في المواقع الأثرية: احمل الماء وقبعة، وتجنّب ساعات الظهيرة صيفًا.</li>
<li>البس حذاءً غير زلق على الأرضيات الحجرية والدرج والأسوار، وابتعد عن الحواف غير المسيّجة.</li>
<li>أبقِ هاتفك مشحونًا، وليعرف مرافقوك بأمراضك المزمنة وأدويتك.</li></ul>
<h2>عبارات تعرضها إذا كنت لا تتحدث التركية</h2>
<p>اعرض الشاشة على شخص قريب منك.</p>
{CUMLELER}
<h2>شمال قبرص (جمهورية شمال قبرص التركية)</h2>
<p>الأرقام مختلفة في شمال قبرص: <a href="tel:112"><b>112</b></a> الإسعاف / الإسعافات الأولية، <a href="tel:155"><b>155</b></a> الشرطة، <a href="tel:199"><b>199</b></a> الإطفاء، <a href="tel:177"><b>177</b></a> حرائق الغابات، <a href="tel:101"><b>101</b></a> الدفاع المدني.</p>
<p class="note">تقدّم هذه الصفحة معلومات عامة ولا تغني عن المساعدة الطبية. اتصل دائمًا بالرقم 112 أولًا واتبع تعليمات الموظف. المصادر: مركز اتصالات الطوارئ 112، وزارة الصحة التركية، الهلال الأحمر التركي، مواد الإسعافات الأولية لوزارة التربية الوطنية، وزارة خارجية جمهورية شمال قبرص التركية.</p>
""",
cum=["ساعدوني من فضلكم!","من فضلك اتصل بالرقم 112، نحتاج إلى سيارة إسعاف.","لا أتحدث التركية.","سقط هذا الشخص وأصيب.","أُغمي على هذا الشخص.","هذا الشخص لا يستطيع التنفس.","لديّ حساسية.","أين نحن؟ هل يمكنك أن تخبرني بالعنوان؟"])

M['zh'] = dict(
title="紧急情况与急救",
desc="在博物馆、考古遗址或城市中有人突发不适、摔倒或受伤时：拨打112，分享您的位置，以及救护车到达前应做的事。",
body="""
<div class="acil-ust"><p class="acil-big">在土耳其，所有紧急情况只需拨打一个号码：<a class="acil-tel" href="tel:112">📞 112</a></p>
<p>救护车、消防、警察、宪兵、灾害应急管理署（AFAD）和海岸警卫队均可通过 <b>112</b> 联系，拨打免费。除土耳其语外，112呼叫中心还可接听<b>英语、阿拉伯语、德语和俄语</b>来电。</p></div>
<div id="acilkonum" class="acil-konum"></div>
<h2>拨打112时</h2>
<ol><li>保持冷静。如果您很慌乱，请把电话交给身边较冷静的人。</li>
<li>简要说明发生了什么：“有人摔倒了”“有人晕倒了”“他/她无法呼吸”。</li>
<li>清楚说明您的位置：遗址或博物馆名称、所在区和省。本页的<b>显示我的位置</b>按钮也能给出您的坐标。</li>
<li>说明有几人受影响及其状况。</li>
<li>在接线员让您挂断之前不要挂电话，并按其指示操作。</li>
<li>立即告知现场工作人员（售票处、警卫、博物馆员工），他们熟悉入口和最便捷的通道。</li></ol>
<h2>救护车到达之前</h2>
<div class="acil-kart"><h3>没有反应、呼吸不正常</h3><p>立即拨打112并打开免提。接线员会一步步指导您进行胸外按压。如附近有自动体外除颤器（AED），请人去取来。</p></div>
<div class="acil-kart"><h3>中暑</h3><p>可能出现发热、极度乏力、头晕和意识模糊。立即将其移到凉爽、阴凉、通风处，松开紧身衣物，用湿布为其降温。<b>如其意识不清，不要喂水。</b></p></div>
<div class="acil-kart"><h3>晕厥</h3><p>让其仰卧，将双腿抬高约30厘米，头偏向一侧，并拨打112。疏散围观人群。不要试图喂水或让其闻古龙水。</p></div>
<div class="acil-kart"><h3>摔倒、可能骨折</h3><p>不要随意搬动伤者；如怀疑头部、颈部或背部受伤，切勿抬起。不要移动可能骨折的肢体，为伤者保暖并等待112。</p></div>
<div class="acil-kart"><h3>出血</h3><p>用干净的布直接用力按压伤口。布被血浸透时不要拿开，在上面再加一块并继续按压。</p></div>
<div class="acil-kart"><h3>蛇或蝎子</h3><p>立即离开该处。安抚伤者，保持被咬部位不动。<b>不要吸吮或切开伤口，不要使用止血带</b>，尽快前往医疗机构。</p></div>
<div class="acil-kart"><h3>蜂蜇与过敏</h3><p>如出现呼吸困难、面部、嘴唇或舌头肿胀或全身瘙痒，请立即拨打112。轻微情况下，如能看到蜂刺请取出，并进行冷敷。</p></div>
<h2>预防</h2>
<ul><li>考古遗址遮阴少：请带水和帽子，夏季避开正午时段。</li>
<li>在石板路、台阶和城墙上请穿防滑鞋，远离无护栏的边缘。</li>
<li>保持手机电量充足，并让同伴了解您的慢性病和用药情况。</li></ul>
<h2>不会土耳其语时可出示的句子</h2>
<p>把屏幕给身边的人看。</p>
{CUMLELER}
<h2>北塞浦路斯</h2>
<p>北塞浦路斯的号码不同：<a href="tel:112"><b>112</b></a> 救护车／急救，<a href="tel:155"><b>155</b></a> 警察，<a href="tel:199"><b>199</b></a> 消防，<a href="tel:177"><b>177</b></a> 森林火灾，<a href="tel:101"><b>101</b></a> 民防。</p>
<p class="note">本页仅提供一般信息，不能替代医疗救助。请始终先拨打112并听从接线员的指示。资料来源：112紧急呼叫中心、土耳其卫生部、土耳其红新月会、土耳其国民教育部急救资料、北塞浦路斯外交部。</p>
""",
cum=["请帮帮我！","请拨打112，我们需要救护车。","我不会说土耳其语。","这个人摔倒受伤了。","这个人晕倒了。","这个人无法呼吸。","我有过敏症。","我们在哪里？能告诉我地址吗？"])

M['ja'] = dict(
title="緊急時と応急手当",
desc="博物館や遺跡、街中で誰かが体調を崩したり、転倒・けがをしたりしたとき：112に電話し、現在地を伝え、救急車が来るまでにすべきこと。",
body="""
<div class="acil-ust"><p class="acil-big">トルコではすべての緊急時に一つの番号：<a class="acil-tel" href="tel:112">📞 112</a></p>
<p>救急、消防、警察、憲兵、災害緊急事態対策庁（AFAD）、沿岸警備隊はすべて <b>112</b> でつながります。通話は無料です。112のコールセンターはトルコ語のほか<b>英語・アラビア語・ドイツ語・ロシア語</b>にも対応しています。</p></div>
<div id="acilkonum" class="acil-konum"></div>
<h2>112に電話するとき</h2>
<ol><li>落ち着いてください。動揺しているときは、近くの落ち着いた人に電話を渡しましょう。</li>
<li>何が起きたかを短く伝えます：「人が転んだ」「人が倒れた（失神した）」「息ができない」。</li>
<li>場所をはっきり伝えます：遺跡や博物館の名前、郡と県。このページの<b>現在地を表示</b>ボタンで座標もわかります。</li>
<li>何人が、どんな状態かを伝えます。</li>
<li>オペレーターに言われるまで電話を切らず、指示に従ってください。</li>
<li>現地のスタッフ（チケット売り場、警備員、博物館職員）にすぐ知らせましょう。入口や最も近い進入路を知っています。</li></ol>
<h2>救急車が来るまで</h2>
<div class="acil-kart"><h3>反応がなく、普段どおりの呼吸がない</h3><p>すぐに112に電話し、スピーカーにしてください。オペレーターが胸骨圧迫を一つずつ案内します。近くにAED（自動体外式除細動器）があれば、誰かに持ってきてもらいましょう。</p></div>
<div class="acil-kart"><h3>熱中症</h3><p>発熱、強いだるさ、めまい、意識の混濁が見られることがあります。すぐに涼しく日陰で風通しのよい場所へ移し、きつい衣服をゆるめ、濡れた布で体を冷やします。<b>意識がはっきりしない場合は水を飲ませないでください。</b></p></div>
<div class="acil-kart"><h3>失神</h3><p>あお向けに寝かせ、足を約30cm上げ、顔を横に向けて112に電話します。人だかりを遠ざけてください。水を飲ませたり、オーデコロンをかがせたりしないでください。</p></div>
<div class="acil-kart"><h3>転倒・骨折の疑い</h3><p>けが人を不必要に動かさないでください。頭・首・背中のけがが疑われるときは決して持ち上げないこと。骨折の可能性がある部分は動かさず、体を覆って保温し、112を待ちます。</p></div>
<div class="acil-kart"><h3>出血</h3><p>清潔な布で傷口を直接しっかり押さえます。布に血がしみても外さず、上に別の布を重ねて押さえ続けてください。</p></div>
<div class="acil-kart"><h3>ヘビ・サソリ</h3><p>すぐにその場から離れます。本人を落ち着かせ、かまれた部分を動かさないようにします。<b>傷口を吸ったり切ったりせず、止血帯も使わないでください。</b>できるだけ早く医療機関へ。</p></div>
<div class="acil-kart"><h3>ハチ刺されとアレルギー</h3><p>息苦しさ、顔・唇・舌の腫れ、全身のかゆみがあれば、ためらわず112に電話してください。軽い場合は、見える針を取り除き冷やします。</p></div>
<h2>予防</h2>
<ul><li>遺跡には日陰が少ないので、水と帽子を持ち、夏は昼の時間帯を避けましょう。</li>
<li>石畳や階段、城壁では滑りにくい靴を履き、柵のない縁に近づかないでください。</li>
<li>スマートフォンは充電しておき、持病や服用中の薬を同行者に伝えておきましょう。</li></ul>
<h2>トルコ語が話せないときに見せる文</h2>
<p>近くの人に画面を見せてください。</p>
{CUMLELER}
<h2>北キプロス</h2>
<p>北キプロスでは番号が異なります：<a href="tel:112"><b>112</b></a> 救急、<a href="tel:155"><b>155</b></a> 警察、<a href="tel:199"><b>199</b></a> 消防、<a href="tel:177"><b>177</b></a> 森林火災、<a href="tel:101"><b>101</b></a> 民間防衛。</p>
<p class="note">このページは一般的な情報であり、医療の代わりにはなりません。必ずまず112に電話し、オペレーターの指示に従ってください。出典：112緊急通報センター、トルコ保健省、トルコ赤新月社、国民教育省の応急手当資料、北キプロス外務省。</p>
""",
cum=["助けてください！","112に電話してください。救急車が必要です。","トルコ語が話せません。","この人が転んでけがをしました。","この人が気を失いました。","この人が息をできません。","私はアレルギーがあります。","ここはどこですか？住所を教えてもらえますか？"])

M['hi'] = dict(
title="आपात स्थिति और प्राथमिक चिकित्सा",
desc="संग्रहालय, पुरातात्विक स्थल या शहर में कोई बीमार पड़ जाए, गिर जाए या घायल हो जाए तो: 112 पर कॉल करें, अपना स्थान साझा करें, और एम्बुलेंस आने तक क्या करें।",
body="""
<div class="acil-ust"><p class="acil-big">तुर्किये में हर आपात स्थिति के लिए एक ही नंबर: <a class="acil-tel" href="tel:112">📞 112</a></p>
<p>एम्बुलेंस, दमकल, पुलिस, जेंडरमेरी, आपदा प्रबंधन (AFAD) और तटरक्षक — सभी <b>112</b> पर उपलब्ध हैं। कॉल निःशुल्क है। तुर्की के अलावा 112 केंद्र <b>अंग्रेज़ी, अरबी, जर्मन और रूसी</b> में भी कॉल ले सकते हैं।</p></div>
<div id="acilkonum" class="acil-konum"></div>
<h2>112 पर कॉल करते समय</h2>
<ol><li>शांत रहें। घबराहट हो तो फ़ोन पास के किसी शांत व्यक्ति को दे दें।</li>
<li>संक्षेप में बताएँ क्या हुआ: "कोई गिर गया", "कोई बेहोश हो गया", "साँस नहीं ले पा रहा"।</li>
<li>साफ़ बताएँ कि आप कहाँ हैं: स्थल या संग्रहालय का नाम, ज़िला और प्रांत। इस पृष्ठ का <b>मेरा स्थान दिखाएँ</b> बटन आपके निर्देशांक भी देता है।</li>
<li>बताएँ कि कितने लोग प्रभावित हैं और उनकी हालत कैसी है।</li>
<li>जब तक ऑपरेटर न कहे, फ़ोन न काटें और उनके निर्देशों का पालन करें।</li>
<li>स्थल के कर्मचारियों (टिकट खिड़की, चौकीदार, संग्रहालय कर्मी) को तुरंत बताएँ; वे प्रवेश द्वार और सबसे आसान रास्ता जानते हैं।</li></ol>
<h2>एम्बुलेंस आने तक</h2>
<div class="acil-kart"><h3>प्रतिक्रिया नहीं दे रहा, सामान्य रूप से साँस नहीं ले रहा</h3><p>तुरंत 112 पर कॉल करें और स्पीकर चालू करें। ऑपरेटर आपको छाती दबाने (CPR) के बारे में कदम-दर-कदम बताएगा। पास में AED (स्वचालित डिफ़िब्रिलेटर) हो तो किसी से मँगवाएँ।</p></div>
<div class="acil-kart"><h3>लू लगना (हीटस्ट्रोक)</h3><p>बुखार, अत्यधिक कमज़ोरी, चक्कर और भ्रम हो सकता है। व्यक्ति को तुरंत ठंडी, छायादार, हवादार जगह ले जाएँ, तंग कपड़े ढीले करें और गीले कपड़े से ठंडा करें। <b>यदि वह पूरी तरह होश में नहीं है तो कुछ भी पीने को न दें।</b></p></div>
<div class="acil-kart"><h3>बेहोशी</h3><p>व्यक्ति को पीठ के बल लिटाएँ, पैर लगभग 30 सेमी ऊपर उठाएँ, सिर एक ओर घुमाएँ और 112 पर कॉल करें। भीड़ को दूर रखें। पानी पिलाने या कोलोन सुँघाने की कोशिश न करें।</p></div>
<div class="acil-kart"><h3>गिरना, संभावित हड्डी टूटना</h3><p>घायल को बिना ज़रूरत न हिलाएँ; सिर, गर्दन या पीठ की चोट का संदेह हो तो कभी न उठाएँ। टूटे हो सकने वाले अंग को न हिलाएँ, व्यक्ति को ढककर गर्म रखें और 112 की प्रतीक्षा करें।</p></div>
<div class="acil-kart"><h3>रक्तस्राव</h3><p>साफ़ कपड़े से घाव पर सीधे और ज़ोर से दबाएँ। कपड़ा खून से भीग जाए तो उसे न हटाएँ; ऊपर दूसरा कपड़ा रखकर दबाते रहें।</p></div>
<div class="acil-kart"><h3>साँप या बिच्छू</h3><p>तुरंत उस जगह से दूर हटें। व्यक्ति को शांत करें और काटे गए हिस्से को स्थिर रखें। <b>घाव को न चूसें, न काटें और टूर्निकेट न बाँधें</b>; जितनी जल्दी हो सके स्वास्थ्य केंद्र पहुँचें।</p></div>
<div class="acil-kart"><h3>मधुमक्खी का डंक और एलर्जी</h3><p>साँस लेने में कठिनाई, चेहरे, होंठों या जीभ में सूजन या पूरे शरीर में खुजली हो तो बिना देर किए 112 पर कॉल करें। हल्के मामलों में दिखाई देने वाला डंक निकालें और ठंडा सेंक करें।</p></div>
<h2>बचाव</h2>
<ul><li>पुरातात्विक स्थलों पर छाया कम होती है: पानी और टोपी साथ रखें, गर्मियों में दोपहर के समय से बचें।</li>
<li>पत्थर के फ़र्श, सीढ़ियों और प्राचीरों पर फिसलन-रोधी जूते पहनें; बिना रेलिंग वाले किनारों से दूर रहें।</li>
<li>फ़ोन चार्ज रखें, और साथियों को अपनी पुरानी बीमारी और दवाओं के बारे में बताएँ।</li></ul>
<h2>तुर्की न आने पर दिखाने के लिए वाक्य</h2>
<p>स्क्रीन पास के किसी व्यक्ति को दिखाएँ।</p>
{CUMLELER}
<h2>उत्तरी साइप्रस</h2>
<p>उत्तरी साइप्रस में नंबर अलग हैं: <a href="tel:112"><b>112</b></a> एम्बुलेंस / प्राथमिक चिकित्सा, <a href="tel:155"><b>155</b></a> पुलिस, <a href="tel:199"><b>199</b></a> दमकल, <a href="tel:177"><b>177</b></a> जंगल की आग, <a href="tel:101"><b>101</b></a> नागरिक सुरक्षा।</p>
<p class="note">यह पृष्ठ सामान्य जानकारी देता है और चिकित्सा सहायता का विकल्प नहीं है। हमेशा पहले 112 पर कॉल करें और ऑपरेटर के निर्देशों का पालन करें। स्रोत: 112 आपात कॉल केंद्र, तुर्किये स्वास्थ्य मंत्रालय, तुर्की रेड क्रेसेंट, राष्ट्रीय शिक्षा मंत्रालय की प्राथमिक चिकित्सा सामग्री, उत्तरी साइप्रस विदेश मंत्रालय।</p>
""",
cum=["कृपया मदद कीजिए!","कृपया 112 पर कॉल करें, हमें एम्बुलेंस चाहिए।","मुझे तुर्की नहीं आती।","यह व्यक्ति गिर गया है और घायल है।","यह व्यक्ति बेहोश हो गया है।","यह व्यक्ति साँस नहीं ले पा रहा है।","मुझे एलर्जी है।","हम कहाँ हैं? क्या आप मुझे पता बता सकते हैं?"])

M['tr']['cum'] = ["Please help!","Please call 112, we need an ambulance.","I don't speak Turkish.","This person fell and is injured.","This person has fainted.","This person can't breathe.","I have an allergy.","Where are we? Can you tell me the address?"]
