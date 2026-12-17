<?php
/**
 * Öğretmen tanıtım videosu seslendirmesi (17 Ara 2026).
 * Site sahibi parolasıyla 16 kısa anlatım parçasını Chirp 3 HD (Charon, sitedeki ses) ile üretir;
 * tarayıcı parçaları tek bir dosyada (ogretmen-tanitim-ses.json) indirir. Hiçbir şey sunucuya kaydedilmez.
 */
declare(strict_types=1);
header('X-Content-Type-Options: nosniff');
header('X-Robots-Tag: noindex, nofollow');
@set_time_limit(60);
$CONFIG = [];
foreach ([dirname(__DIR__, 2) . '/kv_config.php', __DIR__ . '/config.php'] as $f) {
    if (is_file($f)) { $c = include $f; if (is_array($c)) { $CONFIG = $c; break; } }
}
$GKEY = (string)(getenv('GOOGLE_TTS_KEY') ?: ($CONFIG['GOOGLE_TTS_KEY'] ?? ''));
$PAROLALAR = array_values(array_filter(array_map('strval', [$CONFIG['TTS_TOPLU_PAROLA'] ?? '', $CONFIG['YONETIM_PAROLA'] ?? ''])));
$METIN = [
    "Kültür Varlıkları'na hoş geldiniz. Bu kısa videoda öğretmenler için hazırladıklarımızı tanıtıyoruz.",
    "Öğretmenler sayfasında ücretsiz, yazdırılabilir etkinlik kâğıtları sizi bekliyor.",
    "Önce sınıfınızı seçin: ilkokul, ortaokul ya da lise.",
    "Sınıf sayfasında ilinizi seçin; size uygun kâğıtlar hemen listelenir.",
    "Dilerseniz yer, il ya da uygarlık adıyla arayın.",
    "Kâğıdı A4 boyutunda yazdırın. Düzey, süre ve kazanım en üstte yazar.",
    "Cevap anahtarı ikinci sayfadadır.",
    "Kâğıttaki karekodu okutun; yerin sesli rehberi sınıfta dinlenir.",
    "Gideceğiniz yerin kâğıtları, o yerin kendi sayfasında, Eğitim bölümünde.",
    "Haftanın gizemi: her pazartesi yeni bir eser, her gün yeni bir ipucu. Cuma günü cevabı birlikte görün.",
    "Haftanın filmiyle derse kısa bir filmle başlayın, ardından soruları birlikte konuşun.",
    "Sanat ve bilim müzeleri için, her müzede kullanılabilen iki gezi kâğıdı var.",
    "Okul gezisi planla aracında gideceğiniz yeri seçin ve okul bilgilerini yazın.",
    "Resmî yazı, veli izin belgesi ve gezi programı tek dokunuşla hazır.",
    "Uygarlık rehberleriyle Göbeklitepe'den Cumhuriyet'e ders konularını keşfedin.",
    "Kültür Varlıkları: ücretsiz, çok dilli ve sesli bir rehber. Hepsi tek adreste.",
];
function cikis(int $k, array $d): void { http_response_code($k); header('Content-Type: application/json; charset=utf-8'); header('Cache-Control: no-store'); echo json_encode($d, JSON_UNESCAPED_UNICODE); exit; }

if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    $p = (string)($_POST['parola'] ?? ''); $ok = false;
    foreach ($PAROLALAR as $pp) if ($p !== '' && hash_equals($pp, $p)) $ok = true;
    if (!$ok) { usleep(700000); cikis(403, ['hata' => 'Parola yanlış']); }
    if ($GKEY === '') cikis(503, ['hata' => 'Google anahtarı yok']);
    $i = (int)($_POST['i'] ?? -1);
    if (!isset($METIN[$i])) cikis(400, ['hata' => 'parça']);
    require_once __DIR__ . '/_okunus.php';
    $body = ['input' => ['text' => tr_okunus($METIN[$i])], 'voice' => ['languageCode' => 'tr-TR', 'name' => 'tr-TR-Chirp3-HD-Charon'],
             'audioConfig' => ['audioEncoding' => 'MP3', 'speakingRate' => 0.97]];
    $ch = curl_init('https://texttospeech.googleapis.com/v1/text:synthesize');
    curl_setopt_array($ch, [CURLOPT_POST => true, CURLOPT_POSTFIELDS => json_encode($body, JSON_UNESCAPED_UNICODE),
        CURLOPT_HTTPHEADER => ['Content-Type: application/json; charset=utf-8', 'X-Goog-Api-Key: ' . $GKEY],
        CURLOPT_RETURNTRANSFER => true, CURLOPT_TIMEOUT => 45, CURLOPT_CONNECTTIMEOUT => 10]);
    $res = (string)curl_exec($ch); $code = (int)curl_getinfo($ch, CURLINFO_HTTP_CODE); curl_close($ch);
    if ($code !== 200) cikis(502, ['hata' => 'HTTP ' . $code]);
    $a = (string)(json_decode($res, true)['audioContent'] ?? '');
    if ($a === '') cikis(502, ['hata' => 'boş yanıt']);
    cikis(200, ['i' => $i, 'mp3' => $a]);
}
header('Content-Type: text/html; charset=utf-8'); header('Cache-Control: no-store');
?><!doctype html><html lang="tr"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow">
<title>Tanıtım videosu seslendirmesi</title>
<style>body{font:16px/1.5 system-ui,sans-serif;max-width:720px;margin:30px auto;padding:0 16px;color:#1f2b29;background:#f7f2e8}h1{font:600 28px Georgia,serif;color:#0f3b3c}
form{display:flex;gap:8px;flex-wrap:wrap}input{height:40px;border:1px solid #bbb;border-radius:8px;padding:0 10px}button{height:40px;border:0;border-radius:20px;background:#0f3b3c;color:#fff;padding:0 18px;font-weight:600;cursor:pointer}#d{margin-top:14px}</style>
<h1>Öğretmen tanıtım videosu — seslendirme</h1>
<p>16 kısa anlatım parçası sitedeki sesle (Charon) üretilir ve tek dosya olarak indirilir: <b>ogretmen-tanitim-ses.json</b>. Sunucuya hiçbir şey kaydedilmez.</p>
<form id="f"><input type="password" id="p" placeholder="Parola" autocomplete="current-password" required><button>Sesleri üret ve indir</button></form>
<div id="d"></div>
<script>
document.getElementById('f').onsubmit=async function(e){e.preventDefault();var d=document.getElementById('d'),p=document.getElementById('p').value,o={};
for(var i=0;i<<?= count($METIN) ?>;i++){d.textContent='Üretiliyor: '+(i+1)+' / <?= count($METIN) ?>';var fd=new FormData();fd.append('parola',p);fd.append('i',i);
var r=await fetch('',{method:'POST',body:fd}),j=await r.json();if(!r.ok){d.textContent='Hata: '+(j.hata||r.status);return}o[i]=j.mp3}
var b=new Blob([JSON.stringify(o)],{type:'application/json'}),a=document.createElement('a');a.href=URL.createObjectURL(b);a.download='ogretmen-tanitim-ses.json';document.body.appendChild(a);a.click();
d.textContent='Tamam: ogretmen-tanitim-ses.json indirildi (İndirilenler klasörü).'};
</script>
