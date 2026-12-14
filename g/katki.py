#!/usr/bin/env python3
"""katki.html ("Katkı yap") sayfasını 8 dilde engelsiz.html şablonundan üretir.
Form, mevcut "Bilgi hatalı mı?" altyapısını kullanır (form.dzform → api/duzelt.php, sid=GENEL).
Kullanım: python3 katki.py /home/claude/kulturvarliklari"""
import sys, os, re, html
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'lib'))
from heceler import hecele

SITE = sys.argv[1]
E = lambda s: html.escape(s, quote=True)

M = {
'tr': dict(t='Katkı yap', d="Bildiğiniz bir yeri önerin, bir bilgiyi düzeltin, fotoğrafınızı ya da anınızı paylaşın: Kültür Varlıkları'nı birlikte büyütelim.",
  giris="Kültür Varlıkları, Türkiye ve Kuzey Kıbrıs'taki müze, ören yeri ve tarihi yapıları herkes için ücretsiz tanıtan bağımsız bir rehberdir. Bu rehberi en iyi, oraları gezen, orada yaşayan ve orada çalışan insanlar geliştirebilir.",
  h1='Nasıl katkı verebilirsiniz?',
  li=["<b>Bilgi düzeltme:</b> Bir yer sayfasında hatalı ya da eski bir bilgi gördüyseniz, sayfanın altındaki “Bu sayfada hatalı ya da eski bir bilgi mi var?” kutusunu kullanın.",
      "<b>Fotoğraf:</b> Fotoğrafı henüz olmayan yerlerin sayfasında “fotoğraf gönder” kutusu bulunur. Kendi çektiğiniz, tanınabilir kişi içermeyen fotoğrafları özgür lisansla gönderebilirsiniz.",
      "<b>Akademisyenler:</b> Kazı yapılan yerlerin sayfasındaki akademik kutudan yayın önerisi ya da düzeltme gönderebilirsiniz.",
      "<b>Yeni yer, anı ya da öneri:</b> Aşağıdaki formu kullanın."],
  h2='Formu doldurun', sec=[('oneri', 'Yeni bir yer önerisi'), ('hikaye', 'Bir yerle ilgili anı ya da hikâye'), ('genel', 'Site için genel öneri')],
  ph='Yer önerisiyse: yerin adı, ili ve neden önemli olduğu; mümkünse bir kaynak bağlantısı. Anı ya da öneriyse kısaca anlatın.',
  ep='E-posta (isteğe bağlı; size dönebilmemiz için)', gon='Gönder', ok='Teşekkürler! Katkınız editörlerimize ulaştı.', err='Gönderilemedi; lütfen biraz sonra yeniden deneyin.', kisa='Lütfen biraz daha ayrıntı yazın.',
  not_='Gönderiler olduğu gibi yayımlanmaz. E-posta adresiniz yalnızca size dönmek için kullanılır; ayrıntılar için KVKK metnine bakabilirsiniz.',
  h3='Sonra ne olur?', son='Her gönderiyi editörlerimiz okur. Önerilen yerler ve bilgiler güvenilir kaynaklarla doğrulandıktan sonra siteye eklenir; doğrulanamayan bilgiler yayımlanmaz. Fotoğraflar, lisans ve gizlilik açısından uygunsa adınızla yayımlanır.'),
'en': dict(t='Contribute', d='Suggest a place you know, correct a fact, share your photo or a memory: help us grow Kültür Varlıkları together.',
  giris='Kültür Varlıkları is an independent, free guide to the museums, archaeological sites and historic buildings of Türkiye and Northern Cyprus. The people who visit, live and work in these places are the ones who can make it better.',
  h1='How you can help',
  li=['<b>Corrections:</b> If you spot something wrong or out of date on a place page, use the “Is something on this page wrong or out of date?” box at the bottom of the page.',
      '<b>Photos:</b> Pages of places without a photo have a “send a photo” box. You can send photos you took yourself, without recognisable people, under a free licence.',
      '<b>Researchers:</b> On the pages of excavated sites you can suggest a publication or a correction in the box for academics.',
      '<b>A new place, a memory or an idea:</b> use the form below.'],
  h2='Fill in the form', sec=[('oneri', 'Suggest a new place'), ('hikaye', 'A memory or story about a place'), ('genel', 'A general suggestion for the site')],
  ph='For a new place: its name, province and why it matters, with a source link if possible. For a memory or idea, tell us briefly.',
  ep='Email (optional, so we can reply)', gon='Send', ok='Thank you! Your contribution has reached our editors.', err='Could not send; please try again later.', kisa='Please add a little more detail.',
  not_='Submissions are not published as they are. Your email is used only to reply to you; see our privacy notice for details.',
  h3='What happens next?', son='Our editors read every submission. Suggested places and facts are added after they have been checked against reliable sources; anything that cannot be verified is not published. Photos are published under your name if the licence and privacy are in order.'),
'de': dict(t='Mitmachen', d='Schlagen Sie einen Ort vor, korrigieren Sie eine Angabe, teilen Sie Ihr Foto oder eine Erinnerung: Lassen Sie uns Kültür Varlıkları gemeinsam erweitern.',
  giris='Kültür Varlıkları ist ein unabhängiger, kostenloser Führer zu Museen, Ausgrabungsstätten und historischen Bauten in der Türkei und in Nordzypern. Am besten verbessern können ihn die Menschen, die diese Orte besuchen, dort leben und arbeiten.',
  h1='So können Sie helfen',
  li=['<b>Korrekturen:</b> Wenn Ihnen auf einer Ortsseite etwas Falsches oder Veraltetes auffällt, nutzen Sie das Feld „Ist auf dieser Seite etwas falsch oder veraltet?“ unten auf der Seite.',
      '<b>Fotos:</b> Seiten von Orten ohne Foto haben ein Feld „Foto senden“. Sie können selbst aufgenommene Fotos ohne erkennbare Personen unter freier Lizenz senden.',
      '<b>Forschende:</b> Auf den Seiten von Grabungsorten können Sie im Feld für Wissenschaftler eine Publikation oder Korrektur vorschlagen.',
      '<b>Ein neuer Ort, eine Erinnerung oder eine Idee:</b> Nutzen Sie das Formular unten.'],
  h2='Formular ausfüllen', sec=[('oneri', 'Einen neuen Ort vorschlagen'), ('hikaye', 'Eine Erinnerung oder Geschichte zu einem Ort'), ('genel', 'Allgemeiner Vorschlag für die Website')],
  ph='Für einen neuen Ort: Name, Provinz und warum er wichtig ist, wenn möglich mit Quellenlink. Für eine Erinnerung oder Idee: kurz beschreiben.',
  ep='E-Mail (optional, damit wir antworten können)', gon='Senden', ok='Danke! Ihr Beitrag ist bei unserer Redaktion angekommen.', err='Senden nicht möglich; bitte später erneut versuchen.', kisa='Bitte etwas ausführlicher schreiben.',
  not_='Beiträge werden nicht unverändert veröffentlicht. Ihre E-Mail dient nur der Antwort; Einzelheiten im Datenschutzhinweis.',
  h3='Was passiert dann?', son='Unsere Redaktion liest jeden Beitrag. Vorgeschlagene Orte und Angaben werden nach Prüfung anhand verlässlicher Quellen aufgenommen; Unbelegtes wird nicht veröffentlicht. Fotos erscheinen unter Ihrem Namen, wenn Lizenz und Datenschutz stimmen.'),
'es': dict(t='Colabora', d='Propón un lugar que conozcas, corrige un dato, comparte tu foto o un recuerdo: hagamos crecer juntos Kültür Varlıkları.',
  giris='Kültür Varlıkları es una guía independiente y gratuita de los museos, yacimientos y edificios históricos de Turquía y el norte de Chipre. Quienes visitan, viven y trabajan en esos lugares son quienes mejor pueden mejorarla.',
  h1='Cómo puedes ayudar',
  li=['<b>Correcciones:</b> Si ves algo erróneo o desactualizado en la página de un lugar, usa el recuadro «¿Hay algún dato erróneo o desactualizado?» al final de la página.',
      '<b>Fotos:</b> Las páginas de lugares sin foto tienen un recuadro para enviar una. Puedes mandar fotos propias, sin personas reconocibles, con licencia libre.',
      '<b>Investigadores:</b> En las páginas de yacimientos excavados puedes proponer una publicación o una corrección en el recuadro académico.',
      '<b>Un lugar nuevo, un recuerdo o una idea:</b> usa el formulario de abajo.'],
  h2='Rellena el formulario', sec=[('oneri', 'Proponer un lugar nuevo'), ('hikaye', 'Un recuerdo o historia sobre un lugar'), ('genel', 'Una sugerencia general para el sitio')],
  ph='Si es un lugar nuevo: nombre, provincia y por qué es importante, con un enlace a una fuente si es posible. Si es un recuerdo o idea, cuéntalo brevemente.',
  ep='Correo (opcional, para poder responderte)', gon='Enviar', ok='¡Gracias! Tu aportación ha llegado a nuestros editores.', err='No se pudo enviar; inténtalo más tarde.', kisa='Añade algo más de detalle, por favor.',
  not_='Las aportaciones no se publican tal cual. Tu correo solo se usa para responderte; consulta el aviso de privacidad.',
  h3='¿Qué pasa después?', son='Nuestros editores leen cada aportación. Los lugares y datos propuestos se añaden tras comprobarlos con fuentes fiables; lo que no se puede verificar no se publica. Las fotos se publican con tu nombre si la licencia y la privacidad son correctas.'),
'ar': dict(t='شارك معنا', d='اقترح مكاناً تعرفه، أو صحّح معلومة، أو شارك صورتك أو ذكرى: لنُثرِ «كولتور فارليكلاري» معاً.',
  giris='«كولتور فارليكلاري» دليل مستقل ومجاني للمتاحف والمواقع الأثرية والمباني التاريخية في تركيا وشمال قبرص. وأفضل من يطوّره هم الذين يزورون هذه الأماكن أو يعيشون أو يعملون فيها.',
  h1='كيف يمكنك المساعدة',
  li=['<b>التصحيحات:</b> إذا رأيت معلومة خاطئة أو قديمة في صفحة مكان، فاستخدم مربع «هل في هذه الصفحة معلومة خاطئة أو قديمة؟» أسفل الصفحة.',
      '<b>الصور:</b> في صفحات الأماكن التي ليست لها صورة مربع لإرسال صورة. يمكنك إرسال صور التقطتها بنفسك، دون أشخاص يمكن التعرف عليهم، بترخيص حر.',
      '<b>الباحثون:</b> في صفحات مواقع التنقيب يمكنك اقتراح منشور أو تصحيح عبر المربع الأكاديمي.',
      '<b>مكان جديد أو ذكرى أو فكرة:</b> استخدم النموذج أدناه.'],
  h2='املأ النموذج', sec=[('oneri', 'اقتراح مكان جديد'), ('hikaye', 'ذكرى أو قصة عن مكان'), ('genel', 'اقتراح عام للموقع')],
  ph='للمكان الجديد: اسمه وولايته وسبب أهميته، مع رابط لمصدر إن أمكن. للذكرى أو الفكرة: اكتبها باختصار.',
  ep='البريد الإلكتروني (اختياري، لنتمكن من الرد)', gon='إرسال', ok='شكراً! وصلت مشاركتك إلى محررينا.', err='تعذّر الإرسال؛ يرجى المحاولة لاحقاً.', kisa='يرجى إضافة مزيد من التفاصيل.',
  not_='لا تُنشر المشاركات كما هي. يُستخدم بريدك فقط للرد عليك؛ راجع إشعار الخصوصية للتفاصيل.',
  h3='ماذا يحدث بعد ذلك؟', son='يقرأ محررونا كل مشاركة. تُضاف الأماكن والمعلومات المقترحة بعد التحقق منها في مصادر موثوقة، ولا يُنشر ما لا يمكن التحقق منه. وتُنشر الصور باسمك إذا كان الترخيص والخصوصية سليمين.'),
'zh': dict(t='参与贡献', d='推荐您知道的地点、更正信息、分享您的照片或回忆：一起让“文化遗产”网站更丰富。',
  giris='“文化遗产”（Kültür Varlıkları）是一个独立、免费的指南，介绍土耳其和北塞浦路斯的博物馆、考古遗址和历史建筑。最能让它变得更好的，是到访、居住和工作在这些地方的人们。',
  h1='您可以这样帮忙',
  li=['<b>更正：</b>如果在地点页面上发现错误或过时的信息，请使用页面底部的“本页信息有误或已过时？”框。',
      '<b>照片：</b>尚无照片的地点页面设有“发送照片”框。您可以以自由许可发送自己拍摄、不含可识别人物的照片。',
      '<b>研究人员：</b>在发掘遗址页面的学术框中，可以推荐出版物或提出更正。',
      '<b>新地点、回忆或想法：</b>请使用下面的表格。'],
  h2='填写表格', sec=[('oneri', '推荐新地点'), ('hikaye', '关于某地的回忆或故事'), ('genel', '对网站的一般建议')],
  ph='推荐新地点：请写明名称、所在省份及其重要性，尽量附上资料来源链接。回忆或想法：请简要说明。',
  ep='电子邮箱（选填，便于我们回复）', gon='发送', ok='谢谢！您的贡献已送达编辑。', err='发送失败，请稍后再试。', kisa='请再多写一些细节。',
  not_='投稿不会原样发布。您的邮箱仅用于回复您；详情请见隐私声明。',
  h3='之后会怎样？', son='编辑会阅读每一份投稿。推荐的地点和信息经可靠来源核实后才会加入网站；无法核实的内容不会发布。照片如符合许可与隐私要求，将以您的名字发布。'),
'hi': dict(t='योगदान दें', d='किसी जगह का सुझाव दें, कोई जानकारी सुधारें, अपनी फ़ोटो या याद साझा करें: आइए मिलकर कुल्तुर वार्लिक्लारी को आगे बढ़ाएँ।',
  giris='कुल्तुर वार्लिक्लारी तुर्किये और उत्तरी साइप्रस के संग्रहालयों, पुरातात्विक स्थलों और ऐतिहासिक इमारतों की एक स्वतंत्र, निःशुल्क मार्गदर्शिका है। इसे सबसे अच्छी तरह वही लोग बेहतर बना सकते हैं जो इन जगहों पर जाते, रहते और काम करते हैं।',
  h1='आप कैसे मदद कर सकते हैं',
  li=['<b>सुधार:</b> अगर किसी स्थान के पृष्ठ पर कोई ग़लत या पुरानी जानकारी दिखे, तो पृष्ठ के नीचे “क्या इस पृष्ठ पर कुछ ग़लत या पुराना है?” बॉक्स का उपयोग करें।',
      '<b>फ़ोटो:</b> जिन स्थानों की फ़ोटो नहीं है, उनके पृष्ठ पर “फ़ोटो भेजें” बॉक्स है। आप स्वयं खींची, पहचाने जा सकने वाले लोगों के बिना, मुक्त लाइसेंस वाली फ़ोटो भेज सकते हैं।',
      '<b>शोधकर्ता:</b> खुदाई वाले स्थलों के पृष्ठों पर शैक्षणिक बॉक्स से प्रकाशन या सुधार सुझा सकते हैं।',
      '<b>नई जगह, कोई याद या विचार:</b> नीचे दिया फ़ॉर्म भरें।'],
  h2='फ़ॉर्म भरें', sec=[('oneri', 'नई जगह का सुझाव'), ('hikaye', 'किसी जगह से जुड़ी याद या कहानी'), ('genel', 'साइट के लिए सामान्य सुझाव')],
  ph='नई जगह के लिए: नाम, प्रांत और वह क्यों महत्वपूर्ण है, संभव हो तो स्रोत का लिंक। याद या विचार हो तो संक्षेप में लिखें।',
  ep='ईमेल (वैकल्पिक, ताकि हम जवाब दे सकें)', gon='भेजें', ok='धन्यवाद! आपका योगदान हमारे संपादकों तक पहुँच गया।', err='भेजा नहीं जा सका; कृपया बाद में फिर कोशिश करें।', kisa='कृपया थोड़ा और विवरण लिखें।',
  not_='योगदान जैसे के तैसे प्रकाशित नहीं होते। आपका ईमेल केवल जवाब देने के लिए उपयोग होता है; विवरण के लिए गोपनीयता सूचना देखें।',
  h3='इसके बाद क्या होता है?', son='हमारे संपादक हर योगदान पढ़ते हैं। सुझाए गए स्थान और जानकारी विश्वसनीय स्रोतों से जाँच के बाद ही जोड़े जाते हैं; जिसकी पुष्टि न हो सके वह प्रकाशित नहीं होता। लाइसेंस और गोपनीयता ठीक हों तो फ़ोटो आपके नाम से प्रकाशित होती हैं।'),
'ja': dict(t='情報をお寄せください', d='ご存じの場所の推薦、情報の訂正、写真や思い出の共有で、Kültür Varlıkları を一緒に育ててください。',
  giris='Kültür Varlıkları は、トルコと北キプロスの博物館・遺跡・歴史的建造物を無料で紹介する独立したガイドです。このガイドを一番よくできるのは、そこを訪れ、暮らし、働く人たちです。',
  h1='ご協力の方法',
  li=['<b>訂正：</b>場所のページで誤りや古い情報を見つけたら、ページ下部の「このページに誤りや古い情報はありますか？」欄をご利用ください。',
      '<b>写真：</b>写真のない場所のページには「写真を送る」欄があります。ご自身で撮影し、人物が特定できない写真を自由ライセンスでお送りいただけます。',
      '<b>研究者の方：</b>発掘調査地のページにある研究者向けの欄から、文献の推薦や訂正を送れます。',
      '<b>新しい場所・思い出・アイデア：</b>下のフォームをご利用ください。'],
  h2='フォームに記入', sec=[('oneri', '新しい場所の推薦'), ('hikaye', '場所にまつわる思い出や話'), ('genel', 'サイトへの一般的な提案')],
  ph='新しい場所の場合：名称、県、その重要性を、できれば出典リンクとともに。思い出やアイデアは簡単にお書きください。',
  ep='メールアドレス（任意・返信用）', gon='送信', ok='ありがとうございます！編集部に届きました。', err='送信できませんでした。しばらくしてから再度お試しください。', kisa='もう少し詳しくお書きください。',
  not_='お寄せいただいた内容はそのまま公開されません。メールアドレスは返信にのみ使用します。詳しくはプライバシー通知をご覧ください。',
  h3='その後の流れ', son='編集部がすべての投稿を読みます。推薦された場所や情報は、信頼できる資料で確認したうえで掲載します。確認できない情報は掲載しません。写真はライセンスとプライバシーに問題がなければ、お名前とともに掲載します。'),
}

for L, d in M.items():
    yol = os.path.join(SITE, '' if L == 'tr' else L, 'engelsiz.html')
    s = open(yol, encoding='utf-8').read()
    bas, gov = s.split('</header>', 1)
    bas = bas.replace('engelsiz.html', 'katki.html')
    eski_t = re.search(r'<title>(.*?) \| ', bas).group(1)
    bas = bas.replace(eski_t + ' | Kültür Varlıkları', E(d['t']) + ' | Kültür Varlıkları')
    bas = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m.group(1) + E(d['d']), bas)
    bas = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + E(d['d']), bas)
    kvkk = 'kvkk.html'
    tx = (lambda x: hecele(x)) if L == 'tr' else (lambda x: x)
    form = (f'<form class="dzform katkiform" data-sid="GENEL" data-lang="{L}" data-ok="{E(d["ok"])}" data-err="{E(d["err"])}" data-short="{E(d["kisa"])}">'
            f'<select name="alan" aria-label="{E(d["h2"])}">' + ''.join(f'<option value="{v}">{E(k)}</option>' for v, k in d['sec']) + '</select>'
            f'<textarea name="metin" rows="6" maxlength="1500" required aria-label="{E(d["h2"])}" placeholder="{E(d["ph"])}"></textarea>'
            f'<input name="eposta" type="email" maxlength="120" aria-label="{E(d["ep"])}" placeholder="{E(d["ep"])}" autocomplete="email">'
            f'<input name="web" tabindex="-1" autocomplete="off" class="hp" aria-hidden="true"><button class="act primary" type="submit">{E(d["gon"])}</button><output></output>'
            f'<p class="note">{E(tx(d["not_"]))} <a href="{kvkk}">KVKK</a></p></form>')
    govde = (f'<p>{E(tx(d["giris"]))}</p><h2>{E(d["h1"])}</h2><ul>' + ''.join(f'<li>{tx(x) if L == "tr" else x}</li>' for x in d['li']) + '</ul>'
             f'<h2>{E(d["h2"])}</h2><section class="box">{form}</section><h2>{E(d["h3"])}</h2><p>{E(tx(d["son"]))}</p>')
    main_eski = re.search(r'<section class="hero sm">.*?</main>', gov, re.S).group(0)
    yeni = (f'<section class="hero sm"><div class="in"><div class="eyebrow">Kültür Varlıkları</div><h1>🤝 {E(d["t"])}</h1><p>{E(d["d"])}</p></div></section>'
            f'<main id="icerik" class="prose">{govde}</main>')
    gov = gov.replace(main_eski, yeni)
    open(os.path.join(SITE, '' if L == 'tr' else L, 'katki.html'), 'w', encoding='utf-8').write(bas + '</header>' + gov)
    print('yazıldı', L)
