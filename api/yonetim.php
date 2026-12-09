<?php
/**
 * kulturvarliklari.com.tr — Yönetim paneli (R17)
 *  Tek parolayla giriş (form; parola adres satırında görünmez), tüm form gönderileri tek ekranda,
 *  ilgili yönetim sayfalarına parolasız geçiş (oturum çerezi, yalnızca /api/ yolunda).
 *  Parola: kv_config.php > YONETIM_PAROLA; tanımlı değilse NOTLAR / SAYAC_RAPOR / ERISIM_RAPOR / REKLAM_RAPOR anahtarlarından herhangi biri.
 *  Yanlış parola: aynı IP'den 15 dakikada en fazla 5 deneme.
 */
declare(strict_types=1);
require_once __DIR__ . '/_ip.php';
require_once __DIR__ . '/_yetki.php';
header('Content-Type: text/html; charset=utf-8');
header('Cache-Control: no-store');
header('X-Robots-Tag: noindex, nofollow');
header('X-Frame-Options: DENY');
header('X-Content-Type-Options: nosniff');
header('Referrer-Policy: no-referrer');
header("Content-Security-Policy: default-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; form-action 'self'; frame-ancestors 'none'");

$CONFIG = [];
foreach ([dirname(__DIR__, 2) . '/kv_config.php', __DIR__ . '/config.php'] as $f) {
    if (is_file($f)) { $c = include $f; if (is_array($c)) { $CONFIG = $c; break; } }
}
// YONETIM_PAROLA tanımlıysa yalnız o geçerli; tanımlı değilse mevcut yönetim parolalarından herhangi biri kabul edilir.
$PAROLALAR = [];
if (!empty($CONFIG['YONETIM_PAROLA'])) $PAROLALAR = [(string)$CONFIG['YONETIM_PAROLA']];
else foreach (['NOTLAR_ANAHTARI', 'SAYAC_RAPOR_ANAHTARI', 'ERISIM_RAPOR_ANAHTARI', 'REKLAM_RAPOR_ANAHTARI'] as $k) if (!empty($CONFIG[$k])) $PAROLALAR[] = (string)$CONFIG[$k];
$PAROLA = $PAROLALAR ? 'var' : '';
$dogru = function (string $g) use ($PAROLALAR): bool { $ok = false; foreach ($PAROLALAR as $p) if (hash_equals($p, $g)) $ok = true; return $ok; };
$cacheRoot = dirname(__DIR__, 2) . '/kv_cache';
if (!is_dir($cacheRoot)) $cacheRoot = __DIR__ . '/cache';
$texts = json_decode((string)@file_get_contents(__DIR__ . '/texts.json'), true) ?: [];
$h = fn($s) => htmlspecialchars((string)$s, ENT_QUOTES, 'UTF-8');
$yer = fn($sid) => $texts[$sid]['name'] ?? (string)$sid;

function sayfa(string $baslik, string $govde): void {
    echo '<!doctype html><html lang="tr"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>' . htmlspecialchars($baslik) . '</title>'
       . '<style>body{font:15px/1.5 system-ui,sans-serif;max-width:1000px;margin:0 auto;padding:18px 14px;color:#222;background:#faf7f0}h1{font-size:22px;margin:4px 0 14px}h2{font-size:17px;margin:22px 0 8px}'
       . '.ust{display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap}.kart{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:10px}'
       . '.k{background:#fff;border:1px solid #e2dccd;border-radius:12px;padding:12px 14px;text-decoration:none;color:inherit;display:block}.k:hover,.k:focus-visible{border-color:#a04626}.k b{font-size:26px;display:block;color:#a04626}.k.sifir b{color:#888}'
       . '.k small{color:#666}table{width:100%;border-collapse:collapse;background:#fff;border:1px solid #e2dccd;border-radius:12px;overflow:hidden}td,th{padding:8px 10px;border-bottom:1px solid #eee;text-align:left;vertical-align:top;font-size:14px}th{background:#f2ebdd}'
       . '.e{display:inline-block;font-size:12px;padding:1px 8px;border-radius:10px;background:#f2ebdd;white-space:nowrap}.yeni{background:#fde9c8}.m{color:#666;font-size:13px}button,.b{font:inherit;padding:7px 14px;border-radius:8px;border:1px solid #bbb;background:#fff;cursor:pointer;text-decoration:none;color:inherit}'
       . 'input[type=password]{font:inherit;padding:9px;width:100%;box-sizing:border-box;margin:8px 0;border:1px solid #bbb;border-radius:8px}.hata{color:#b3261e}:focus-visible{outline:3px solid #a04626;outline-offset:2px}</style>'
       . '<body>' . $govde . '</body></html>';
    exit;
}

/* ---------- çıkış ---------- */
if ($_SERVER['REQUEST_METHOD'] === 'POST' && isset($_POST['cik'])) {
    if (isset($_COOKIE[KV_OTURUM_AD])) { kv_oturum_baslat(); $_SESSION = []; session_destroy(); }
    setcookie(KV_OTURUM_AD, '', ['expires' => time() - 3600, 'path' => '/api/', 'secure' => true, 'httponly' => true, 'samesite' => 'Strict']);
    header('Location: yonetim.php', true, 303); exit;
}

/* ---------- giriş ---------- */
if (!kv_yonetici()) {
    $hata = '';
    if ($_SERVER['REQUEST_METHOD'] === 'POST' && isset($_POST['parola'])) {
        $tmp = sys_get_temp_dir() . '/kv_rehber';
        if (!is_dir($tmp)) @mkdir($tmp, 0700, true);
        $ipf = $tmp . '/yon_' . hash('sha256', kv_client_ip() . 'kvy') . '.json';
        $den = array_values(array_filter(json_decode((string)@file_get_contents($ipf), true) ?: [], fn($t) => $t > time() - 900));
        if (count($den) >= 5) {
            $hata = 'Çok fazla yanlış deneme. 15 dakika sonra yeniden deneyin.';
        } elseif ($PAROLA !== '' && $dogru((string)$_POST['parola'])) {
            @unlink($ipf);
            kv_oturum_baslat(); session_regenerate_id(true);
            $_SESSION['kvy'] = 1; $_SESSION['son'] = time();
            header('Location: yonetim.php', true, 303); exit;
        } else {
            $den[] = time(); @file_put_contents($ipf, json_encode($den), LOCK_EX);
            usleep(700000);
            $hata = $PAROLA === '' ? 'Sunucuda yönetim parolası tanımlı değil (kv_config.php > YONETIM_PAROLA).' : 'Parola yanlış.';
        }
    }
    sayfa('Yönetim — giriş', '<form method="post" style="max-width:380px;margin:60px auto;background:#fff;border:1px solid #e2dccd;border-radius:14px;padding:22px">'
        . '<h1>Kültür Varlıkları · Yönetim</h1>' . ($hata ? '<p class="hata" role="alert">' . htmlspecialchars($hata) . '</p>' : '')
        . '<label>Parola<input type="password" name="parola" autocomplete="current-password" required autofocus></label>'
        . '<button type="submit">Giriş</button><p class="m">Oturum 4 saat hareketsiz kalınca kapanır.</p></form>');
}

/* ---------- veriler ---------- */
$jsonl = function (string $f): array {
    if (!is_file($f)) return [];
    return array_values(array_filter(array_map(fn($l) => json_decode($l, true), file($f, FILE_IGNORE_NEW_LINES))));
};
$duz = $jsonl("$cacheRoot/duzelt/bekleyen.jsonl");
$duzAcik = array_filter($duz, fn($r) => empty($r['cozuldu']));
$akad = array_filter($duzAcik, fn($r) => in_array($r['alan'] ?? '', ['kazi_yayin', 'kazi_duz'], true));
$duzNormal = array_filter($duzAcik, fn($r) => !in_array($r['alan'] ?? '', ['kazi_yayin', 'kazi_duz'], true));
$not = $jsonl("$cacheRoot/notlar/bekleyen.jsonl");
$foto = $jsonl("$cacheRoot/foto/kayit.jsonl");
$eri = $jsonl("$cacheRoot/erisim/bildirimler.jsonl");
$tur = json_decode((string)@file_get_contents("$cacheRoot/turlar/ilanlar.json"), true) ?: [];
$turBek = array_filter($tur, fn($r) => ($r['d'] ?? '') === 'bekliyor');
$turOn = array_filter($tur, fn($r) => ($r['d'] ?? '') === 'onayli');
$abone = json_decode((string)@file_get_contents("$cacheRoot/bulten/aboneler.json"), true) ?: [];
$aboneEt = count(array_filter($abone, fn($r) => ($r['d'] ?? '') === 'etkin'));
$pv = function (string $gun) use ($cacheRoot): int {
    $f = "$cacheRoot/sayac/$gun.jsonl"; if (!is_file($f)) return 0;
    $n = 0; $fh = @fopen($f, 'r'); if (!$fh) return 0;
    while (($l = fgets($fh)) !== false) if (strpos($l, '"t":"pv"') !== false) $n++;
    fclose($fh); return $n;
};
$bugun = $pv(date('Y-m-d')); $dun = $pv(date('Y-m-d', time() - 86400));

/* ---------- erişilebilirlik bildirimlerini panelde göster ---------- */
if (isset($_GET['bolum']) && $_GET['bolum'] === 'erisim') {
    $rows = '';
    foreach (array_reverse($eri) as $r) {
        $al = [];
        foreach ($r as $k => $v) if (!in_array($k, ['zaman', 'sid', 'yer', 'not', 'eposta'], true) && is_string($v)) $al[] = $h($k) . ': ' . $h($v);
        $rows .= '<tr><td class="m">' . $h(substr((string)($r['zaman'] ?? ''), 0, 16)) . '</td><td><b>' . $h($r['yer'] ?? $yer($r['sid'] ?? '')) . '</b><br><span class="m">' . $h($r['sid'] ?? '') . '</span></td><td>' . implode('<br>', $al) . (!empty($r['not']) ? '<br><i>' . nl2br($h($r['not'])) . '</i>' : '') . '</td></tr>';
    }
    sayfa('Erişilebilirlik bildirimleri', '<p><a class="b" href="yonetim.php">← Panele dön</a></p><h1>Erişilebilirlik bildirimleri (' . count($eri) . ')</h1>'
        . ($rows ? '<table><tr><th>Tarih</th><th>Yer</th><th>Bilgi</th></tr>' . $rows . '</table>' : '<p>Bildirim yok.</p>'));
}

/* ---------- son gelenler (hepsi bir arada) ---------- */
$akis = [];
foreach ($turBek as $r) $akis[] = ['t' => $r['t'] ?? '', 'tur' => 'Tur ilanı', 'yer' => ($r['il'] ?? ''), 'ozet' => ($r['baslik'] ?? '') . ' — ' . ($r['firma'] ?? ''), 'u' => 'turlar.php?yonet=oturum', 'yeni' => 1];
foreach ($duzAcik as $r) { $a = in_array($r['alan'] ?? '', ['kazi_yayin', 'kazi_duz'], true); $akis[] = ['t' => $r['zaman'] ?? '', 'tur' => $a ? 'Akademik katkı' : 'Bilgi düzeltme', 'yer' => $yer($r['sid'] ?? ''), 'ozet' => mb_substr((string)($r['metin'] ?? ''), 0, 140), 'u' => 'duzelt.php?rapor=oturum', 'yeni' => 1, 'kod' => $r['id'] ?? '']; }
foreach ($not as $r) $akis[] = ['t' => $r['zaman'] ?? '', 'tur' => ($r['tur'] ?? '') === 'soru' ? 'Ziyaretçi sorusu' : 'Ziyaretçi notu', 'yer' => $yer($r['sid'] ?? ''), 'ozet' => mb_substr((string)($r['metin'] ?? ''), 0, 140), 'u' => 'notlar.php?yonet=oturum', 'yeni' => 1, 'kod' => $r['id'] ?? ''];
foreach ($foto as $r) $akis[] = ['t' => $r['zaman'] ?? '', 'tur' => 'Fotoğraf', 'yer' => $yer($r['sid'] ?? ''), 'ozet' => 'Çeken: ' . ($r['ad'] ?? ''), 'u' => 'foto.php?rapor=oturum', 'yeni' => 1, 'kod' => $r['id'] ?? ''];
foreach ($eri as $r) $akis[] = ['t' => $r['zaman'] ?? '', 'tur' => 'Erişilebilirlik', 'yer' => $r['yer'] ?? $yer($r['sid'] ?? ''), 'ozet' => mb_substr((string)($r['not'] ?? ''), 0, 140), 'u' => 'yonetim.php?bolum=erisim', 'yeni' => 0];
usort($akis, fn($a, $b) => strcmp((string)$b['t'], (string)$a['t']));
$akis = array_slice($akis, 0, 40);

$kart = function (int $n, string $ad, string $u, string $alt) use ($h) {
    return '<a class="k' . ($n ? '' : ' sifir') . '" href="' . $h($u) . '"><b>' . $n . '</b>' . $h($ad) . '<br><small>' . $h($alt) . '</small></a>';
};
$g = '<div class="ust"><h1>Kültür Varlıkları · Yönetim</h1><form method="post"><button name="cik" value="1">Çıkış</button></form></div>'
   . '<p class="m">Yeni gönderiler ayrıca iletisim@kulturvarliklari.com.tr adresine e-postayla bildirilir. Kartlara tıklayınca ilgili sayfada onaylayabilir, gizleyebilir ya da silebilirsiniz.</p>'
   . '<h2>Bekleyenler</h2><div class="kart">'
   . $kart(count($turBek), 'Tur ilanı onay bekliyor', 'turlar.php?yonet=oturum', count($turOn) . ' ilan yayında')
   . $kart(count($akad), 'Akademik katkı', 'duzelt.php?rapor=oturum', 'Kazı kutusundaki form')
   . $kart(count($duzNormal), 'Bilgi düzeltme', 'duzelt.php?rapor=oturum', '"Bilgi hatalı mı?" formu')
   . $kart(count($not), 'Ziyaretçi notu / sorusu', 'notlar.php?yonet=oturum', 'Onaylanınca yer sayfasında görünür')
   . $kart(count($foto), 'Gönderilen fotoğraf', 'foto.php?rapor=oturum', 'CC BY-SA 4.0 onaylı')
   . $kart(count($eri), 'Erişilebilirlik bildirimi', 'yonetim.php?bolum=erisim', 'Rampa, asansör, otopark…')
   . '</div><h2>Genel</h2><div class="kart">'
   . $kart($bugun, 'Bugünkü sayfa görüntüleme', 'sayac.php?rapor=oturum', 'Dün: ' . $dun . ' · ayrıntılı rapor')
   . $kart($aboneEt, 'Bülten abonesi', 'bulten.php?liste=oturum', 'Listeyi indir (CSV)')
   . '<a class="k" href="reklam.php?rapor=oturum"><b>📊</b>Reklam istatistikleri<br><small>Görüntülenme ve tıklama</small></a>'
   . '<a class="k" href="https://github.com/nuriargets-collab/kulturvarliklari/actions" rel="noopener" target="_blank"><b>🚀</b>Yayın durumu<br><small>Siteye son yüklemeler (GitHub)</small></a>'
   . '</div><h2>Son gelenler</h2>';
if (!$akis) $g .= '<p>Henüz gönderi yok.</p>';
else {
    $g .= '<table><tr><th>Tarih</th><th>Tür</th><th>Yer</th><th>Özet</th></tr>';
    foreach ($akis as $a) $g .= '<tr><td class="m">' . $h(str_replace('T', ' ', substr((string)$a['t'], 0, 16))) . '</td><td><span class="e' . ($a['yeni'] ? ' yeni' : '') . '">' . $h($a['tur']) . '</span>' . (!empty($a['kod']) ? '<br><small>K-' . $h(strtoupper(substr((string)$a['kod'], 0, 6))) . '</small>' : '') . '</td><td>' . $h($a['yer']) . '</td><td><a href="' . $h($a['u']) . '">' . ($h($a['ozet']) ?: '—') . '</a></td></tr>';
    $g .= '</table>';
}
sayfa('Yönetim paneli', $g);
