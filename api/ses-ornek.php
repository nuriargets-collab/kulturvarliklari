<?php
/**
 * Hikâye seslendirmesi — ses örnekleri (17 Ara 2026).
 * Site sahibi parolasıyla (TTS_TOPLU_PAROLA) birkaç hikâyeyi farklı seslerle üretir; mevcut seslere dokunmaz.
 * Örnekler /ses/ornek/ altına yazılır. Sayfa: /api/ses-ornek.php (noindex). Bir sesi seçince
 * kv_config.php'de GOOGLE_TTS_VOICE_HIKAYE (ve gerekirse model) ayarlanıp yalnız hikâyeler yeniden üretilir.
 */
declare(strict_types=1);
require_once __DIR__ . '/_ip.php';
header('X-Content-Type-Options: nosniff');
header('X-Robots-Tag: noindex, nofollow');
@set_time_limit(100);

$CONFIG = [];
foreach ([dirname(__DIR__, 2) . '/kv_config.php', __DIR__ . '/config.php'] as $f) {
    if (is_file($f)) { $c = include $f; if (is_array($c)) { $CONFIG = $c; break; } }
}
$GKEY = (string)(getenv('GOOGLE_TTS_KEY') ?: ($CONFIG['GOOGLE_TTS_KEY'] ?? ''));
/* kabul edilen parolalar: toplu seslendirme parolası ve yönetim paneli parolası (hangisi tanımlıysa) */
$PAROLALAR = array_values(array_filter(array_map('strval', [$CONFIG['TTS_TOPLU_PAROLA'] ?? '', $CONFIG['YONETIM_PAROLA'] ?? '',
    $CONFIG['NOTLAR_ANAHTARI'] ?? '', $CONFIG['SAYAC_RAPOR_ANAHTARI'] ?? ''])));
$texts = json_decode((string)@file_get_contents(__DIR__ . '/texts.json'), true) ?: [];
/* uzatılmış örnek metinler (onaydan sonra texts.json'a geçer) */
foreach ((json_decode((string)@file_get_contents(__DIR__ . '/ornek-metin.json'), true) ?: []) as $k => $v) foreach ($v as $l => $t) $texts[$k][$l] = $t;
$dir = dirname(__DIR__) . '/ses/ornek';

$HIKAYELER = ['ZTRV01' => 'Troya’da bir gün', 'ZEFS01' => 'Efes’te bir gün'];
$PROMPT = [
    'tr' => 'Sıcak, sakin ve güven veren bir belgesel anlatıcısı gibi oku. Cümlelerin arasında doğal duraklar ver, tarih ve yer adlarını özenle vurgula, acele etme.',
    'en' => 'Read like a warm, calm documentary narrator at a slow, relaxed pace. Leave natural pauses between sentences, give place names and dates gentle emphasis, never rush.',
];
/* ad => [tür, ses, hız, açıklama] */
$SESLER = [
    'chirp-charon' => ['chirp', 'Charon', 0.97, 'Şu anki ses (Chirp 3 HD · Charon, erkek)'],
    'chirp-orus'   => ['chirp', 'Orus', 0.92, 'Chirp 3 HD · Orus (erkek, daha tok), biraz daha yavaş'],
    'chirp-sulafat'=> ['chirp', 'Sulafat', 0.93, 'Chirp 3 HD · Sulafat (kadın, sıcak)'],
    'gemini-charon'=> ['gemini', 'Charon', 1.0, 'Gemini TTS · Charon + "belgesel anlatıcısı" yönergesi (erkek)'],
    'gemini-sulafat'=> ['gemini', 'Sulafat', 1.0, 'Gemini TTS · Sulafat + "belgesel anlatıcısı" yönergesi (kadın)'],
];
$LC = ['tr' => 'tr-TR', 'en' => 'en-US'];
$DIL_HIZ = ['tr' => 1.0, 'en' => 0.88];   // İngilizce daha yavaş okunsun

function parcalar(string $t, int $max): array {
    $ps = preg_split('/(?<=[.!?;])\s*/u', trim($t), -1, PREG_SPLIT_NO_EMPTY) ?: [$t];
    $o = []; $c = '';
    foreach ($ps as $p) { if ($c !== '' && strlen($c) + 1 + strlen($p) > $max) { $o[] = $c; $c = $p; } else $c = $c === '' ? $p : "$c $p"; }
    if ($c !== '') $o[] = $c; return $o;
}
function sentez(string $c, string $lang, array $s): array {
    global $GKEY, $LC, $PROMPT, $DIL_HIZ;
    [$tur, $ses, $hiz] = $s; $lc = $LC[$lang]; $hiz = round($hiz * ($DIL_HIZ[$lang] ?? 1.0), 2);
    $body = $tur === 'gemini'
        ? ['input' => ['prompt' => $PROMPT[$lang], 'text' => $c], 'voice' => ['languageCode' => $lc, 'name' => $ses, 'modelName' => 'gemini-2.5-flash-tts'], 'audioConfig' => ['audioEncoding' => 'MP3']]
        : ['input' => ['text' => $c], 'voice' => ['languageCode' => $lc, 'name' => "$lc-Chirp3-HD-$ses"], 'audioConfig' => ['audioEncoding' => 'MP3', 'speakingRate' => $hiz]];
    $ch = curl_init('https://texttospeech.googleapis.com/v1/text:synthesize');
    curl_setopt_array($ch, [CURLOPT_POST => true, CURLOPT_POSTFIELDS => json_encode($body, JSON_UNESCAPED_UNICODE),
        CURLOPT_HTTPHEADER => ['Content-Type: application/json; charset=utf-8', 'X-Goog-Api-Key: ' . $GKEY],
        CURLOPT_RETURNTRANSFER => true, CURLOPT_TIMEOUT => 85, CURLOPT_CONNECTTIMEOUT => 10]);
    $res = (string)curl_exec($ch); $code = (int)curl_getinfo($ch, CURLINFO_HTTP_CODE); curl_close($ch);
    if ($code !== 200) { $j = json_decode($res, true); return [null, 'HTTP ' . $code . ': ' . substr((string)($j['error']['message'] ?? $res), 0, 200)]; }
    $bin = base64_decode((string)(json_decode($res, true)['audioContent'] ?? ''), true);
    return $bin ? [$bin, ''] : [null, 'boş yanıt'];
}
function json_out(int $code, array $d): void { http_response_code($code); header('Content-Type: application/json; charset=utf-8'); header('Cache-Control: no-store'); echo json_encode($d, JSON_UNESCAPED_UNICODE); exit; }

if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    $p = (string)($_POST['parola'] ?? '');
    $ok = false; foreach ($PAROLALAR as $pp) if ($p !== '' && hash_equals($pp, $p)) $ok = true;
    if (!$PAROLALAR) json_out(403, ['hata' => 'Sunucuda parola tanımlı değil (kv_config.php)']);
    if (!$ok) { usleep(700000); json_out(403, ['hata' => 'Parola yanlış']); }
    if ($GKEY === '') json_out(503, ['hata' => 'Google anahtarı yok']);
    $sid = (string)($_POST['sid'] ?? ''); $lang = (string)($_POST['lang'] ?? ''); $v = (string)($_POST['ses'] ?? '');
    if (!isset($HIKAYELER[$sid], $LC[$lang], $SESLER[$v])) json_out(400, ['hata' => 'param']);
    $text = (string)($texts[$sid][$lang] ?? ''); if ($text === '') json_out(404, ['hata' => 'metin yok']);
    $name = "$sid-$lang-$v-" . substr(sha1($text . ($lang === 'tr' ? '' : '|' . $DIL_HIZ[$lang])), 0, 6) . '.mp3';
    if (!is_dir($dir)) @mkdir($dir, 0755, true);
    /* her istekte tek parça üretilir (uzun Gemini sentezleri sunucu/Cloudflare süre sınırına takılmasın) */
    if (!is_file("$dir/$name")) {
        $ps = parcalar($text, $SESLER[$v][0] === 'gemini' ? 1500 : 3800); $n = count($ps);
        $i = max(0, min($n - 1, (int)($_POST['parca'] ?? 0)));
        $part = "$dir/.$name.$i.part";
        if (!is_file($part)) {
            [$mp3, $err] = sentez($ps[$i], $lang, $SESLER[$v]);
            if (!$mp3) json_out(502, ['hata' => $err]);
            file_put_contents($part, $mp3);
        }
        for ($k = 0; $k < $n; $k++) if (!is_file("$dir/.$name.$k.part")) json_out(200, ['devam' => $k, 'toplam' => $n]);
        $all = ''; for ($k = 0; $k < $n; $k++) $all .= (string)file_get_contents("$dir/.$name.$k.part");
        file_put_contents("$dir/$name", $all);
        for ($k = 0; $k < $n; $k++) @unlink("$dir/.$name.$k.part");
    }
    json_out(200, ['url' => '../ses/ornek/' . $name]);
}

/* ---------- sayfa ---------- */
header('Content-Type: text/html; charset=utf-8'); header('Cache-Control: no-store');
$var = [];
foreach (glob($dir . '/*.mp3') ?: [] as $f) { $b = basename($f);
    if (!preg_match('/^(Z\w+)-(tr|en)-([a-z-]+)-(\w+)\.mp3$/', $b, $m)) continue;
    $tx = (string)($texts[$m[1]][$m[2]] ?? '');   // yalnız güncel ayarla (hız dahil) üretilmiş dosyayı göster
    if ($tx === '' || $m[4] !== substr(sha1($tx . ($m[2] === 'tr' ? '' : '|' . $DIL_HIZ[$m[2]])), 0, 6)) continue;
    $var[$m[1]][$m[2]][$m[3]] = '../ses/ornek/' . $b; }
?><!doctype html><html lang="tr"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow">
<title>Hikâye seslendirmesi — ses örnekleri</title>
<style>body{font:16px/1.5 system-ui,sans-serif;max-width:860px;margin:30px auto;padding:0 16px;color:#1f2b29;background:#f7f2e8}h1{font:600 30px Georgia,serif;color:#0f3b3c}
.k{background:#fffdf8;border:1px solid #e3dccb;border-radius:12px;padding:14px 18px;margin:14px 0}.k h2{margin:0 0 6px;font:600 20px Georgia,serif}
.s{display:grid;grid-template-columns:minmax(0,1fr) 300px;gap:10px;align-items:center;border-top:1px solid #eee6d6;padding:8px 0}.s:first-of-type{border-top:0}
audio{width:300px;height:36px}.d{color:#6b665a;font-size:13px}.h{color:#a32b1f;font-size:13px}form{display:flex;gap:8px;flex-wrap:wrap;align-items:center}
input{height:40px;border:1px solid #bbb;border-radius:8px;padding:0 10px}button{height:40px;border:0;border-radius:20px;background:#0f3b3c;color:#fff;padding:0 18px;font-weight:600;cursor:pointer}
@media(max-width:640px){.s{grid-template-columns:1fr}audio{width:100%}}</style>
<h1>Hikâye seslendirmesi — ses örnekleri</h1>
<p>Aynı hikâye farklı seslerle. Dinleyip beğendiğinizi söyleyin; seçilen sesle yalnız “Bir gün” hikâyeleri yeniden kaydedilir. Mevcut seslere dokunulmaz.</p>
<div class="k"><form id="f"><input type="password" id="p" placeholder="Yönetim paneli parolası" autocomplete="current-password" required><button>Örnekleri üret</button><span id="st" class="d"></span></form>
<p class="d">Parola yalnız sunucuda kontrol edilir. Üretilen örnekler kaydedilir; sonra parolasız dinlenebilir. Toplam ~10 örnek, maliyeti birkaç kuruş.</p></div>
<?php foreach ($HIKAYELER as $sid => $ad) foreach (['tr', 'en'] as $l): ?>
<div class="k"><h2><?= htmlspecialchars($ad) ?> · <?= strtoupper($l) ?></h2>
<?php foreach ($SESLER as $v => $s): ?>
<div class="s" data-sid="<?= $sid ?>" data-lang="<?= $l ?>" data-ses="<?= $v ?>"><div><b><?= htmlspecialchars($s[3]) ?></b><div class="h"></div></div>
<div><?php if (!empty($var[$sid][$l][$v])): ?><audio controls preload="none" src="<?= htmlspecialchars($var[$sid][$l][$v]) ?>"></audio><?php else: ?><span class="d">henüz üretilmedi</span><?php endif; ?></div></div>
<?php endforeach; ?></div>
<?php endforeach; ?>
<script>
document.getElementById('f').addEventListener('submit', async function (e) {
  e.preventDefault(); var p = document.getElementById('p').value, st = document.getElementById('st');
  var rows = [].slice.call(document.querySelectorAll('.s')), n = 0;
  for (var r of rows) {
    if (r.querySelector('audio')) continue;
    st.textContent = 'Üretiliyor… ' + (++n);
    try {
      var parca = 0, res, j;
      for (var tur = 0; tur < 40; tur++) {
        var fd = new FormData(); fd.append('parola', p); fd.append('sid', r.dataset.sid); fd.append('lang', r.dataset.lang); fd.append('ses', r.dataset.ses); fd.append('parca', parca);
        res = await fetch(location.pathname, { method: 'POST', body: fd }); j = await res.json();
        if (j.devam === undefined) break;
        parca = j.devam; r.querySelector('.h').textContent = 'parça ' + (parca + 1) + '/' + j.toplam;
      }
      if (j.url) { r.lastElementChild.innerHTML = '<audio controls preload="none" src="' + j.url + '"></audio>'; r.querySelector('.h').textContent = ''; }
      else { r.querySelector('.h').textContent = j.hata || 'hata'; if (res.status === 403) { st.textContent = j.hata || 'Parola yanlış'; return; } }
    } catch (x) { r.querySelector('.h').textContent = 'bağlantı hatası'; }
  }
  st.textContent = 'Bitti.';
});
</script>
</html>
