<?php
/**
 * kulturvarliklari.com.tr — ziyaretçi fotoğrafı gönderimi (fotoğrafı olmayan yerler için)
 *  POST (multipart) sid, ad, onay=1, web(boş), foto(JPEG/PNG/WebP ≤ 10 MB) → kv_cache/foto/bekleyen/<id>.<uzantı> + kayit.jsonl
 *  GET  ?rapor=PAROLA            → site sahibinin listesi (önizleme, indir, sil)
 *  GET  ?rapor=PAROLA&dosya=ID   → dosyayı göster
 *  POST (form) islem=sil, id, parola
 *  Parola: NOTLAR_ANAHTARI (yoksa ERISIM_RAPOR_ANAHTARI, o da yoksa REKLAM_RAPOR_ANAHTARI)
 */
declare(strict_types=1);
require_once __DIR__ . '/_ip.php';
require_once __DIR__ . '/_yetki.php';
require_once __DIR__ . '/_bildir.php';
header('X-Content-Type-Options: nosniff');
header('Cache-Control: no-store');
function jout(int $code, array $data): void { http_response_code($code); header('Content-Type: application/json; charset=utf-8'); echo json_encode($data, JSON_UNESCAPED_UNICODE); exit; }
$CONFIG = [];
foreach ([dirname(__DIR__, 2) . '/kv_config.php', __DIR__ . '/config.php'] as $f) {
    if (is_file($f)) { $c = include $f; if (is_array($c)) { $CONFIG = $c; break; } }
}
$KEY = (string)($CONFIG['NOTLAR_ANAHTARI'] ?? ($CONFIG['ERISIM_RAPOR_ANAHTARI'] ?? ($CONFIG['REKLAM_RAPOR_ANAHTARI'] ?? '')));
$cacheRoot = dirname(__DIR__, 2) . '/kv_cache';
if (!is_dir($cacheRoot) && !@mkdir($cacheRoot, 0755, true)) $cacheRoot = __DIR__ . '/cache';
$dir = $cacheRoot . '/foto';
if (!is_dir($dir)) @mkdir($dir, 0755, true);
@file_put_contents($dir . '/.htaccess', "Require all denied\nDeny from all\n");
$log = $dir . '/kayit.jsonl';
$texts = json_decode((string)@file_get_contents(__DIR__ . '/texts.json'), true) ?: [];
$clean = fn($s, $n) => mb_substr(trim(preg_replace('/[\x00-\x1F\x7F]/u', '', (string)$s)), 0, $n);
$read = fn(): array => is_file($log) ? array_values(array_filter(array_map(fn($l) => json_decode($l, true), file($log, FILE_IGNORE_NEW_LINES)))) : [];
$h = fn($s) => htmlspecialchars((string)$s, ENT_QUOTES, 'UTF-8');
$auth = fn($p) => kv_yetki($KEY, $p);

if ($_SERVER['REQUEST_METHOD'] === 'GET' && isset($_GET['rapor'])) {
    if (!$auth($_GET['rapor'])) { http_response_code(403); exit('Parola hatalı ya da tanımlı değil.'); }
    if (isset($_GET['dosya'])) {
        $id = preg_replace('/[^a-f0-9]/', '', (string)$_GET['dosya']);
        foreach ($read() as $r) if ($r['id'] === $id && is_file($dir . '/' . $r['dosya'])) {
            header('Content-Type: ' . $r['tip']); header('Content-Disposition: inline; filename="' . $r['sid'] . '-' . $id . '.' . pathinfo($r['dosya'], PATHINFO_EXTENSION) . '"');
            readfile($dir . '/' . $r['dosya']); exit;
        }
        http_response_code(404); exit('Yok');
    }
    header('Content-Type: text/html; charset=utf-8'); header('X-Robots-Tag: noindex');
    $rows = array_reverse($read());
    echo '<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>Ziyaretçi fotoğrafları</title>';
    echo '<style>body{font:15px/1.5 system-ui,sans-serif;max-width:900px;margin:20px auto;padding:0 14px}.n{border:1px solid #ddd;border-radius:10px;padding:12px;margin:12px 0;display:flex;gap:14px;flex-wrap:wrap}.n img{width:280px;max-width:100%;border-radius:8px}.m{color:#666;font-size:13px}button{padding:6px 12px;border-radius:8px;border:1px solid #bbb;background:#fff;cursor:pointer}</style>';
    echo '<h1>Ziyaretçi fotoğrafları (' . count($rows) . ')</h1><p class="m">Uygun fotoğrafları indirip siteye eklenmek üzere iletin. Gönderen, fotoğrafı kendisinin çektiğini ve CC BY-SA 4.0 lisansıyla yayımlanmasına izin verdiğini onayladı. Yüz seçilebilen kişiler, çocuklar ya da plaka görünen fotoğrafları kullanmayın.</p>';
    if (!$rows) echo '<p>Gönderim yok.</p>';
    foreach ($rows as $r) {
        $yer = $texts[$r['sid']]['name'] ?? $r['sid'];
        $u = '?rapor=' . rawurlencode((string)$_GET['rapor']) . '&dosya=' . $r['id'];
        echo '<div class="n"><a href="' . $h($u) . '" target="_blank"><img src="' . $h($u) . '" alt=""></a><div><div class="m">' . $h($r['zaman']) . '</div><b>' . $h($yer) . '</b> (' . $h($r['sid']) . ')<br>Çeken: ' . $h($r['ad']) . '<br>' . (int)$r['en'] . '×' . (int)$r['boy'] . ' px<br><br>';
        echo '<form method="post"><input type="hidden" name="parola" value="' . $h($_GET['rapor']) . '"><input type="hidden" name="id" value="' . $h($r['id']) . '"><button name="islem" value="sil">Sil</button></form></div></div>';
    }
    exit;
}
if ($_SERVER['REQUEST_METHOD'] !== 'POST') jout(405, ['error' => 'method']);
if (isset($_POST['islem'])) {
    if (!$auth($_POST['parola'] ?? '')) { http_response_code(403); exit('Parola hatalı.'); }
    $id = (string)($_POST['id'] ?? ''); $keep = [];
    foreach ($read() as $r) { if ($r['id'] === $id) { @unlink($dir . '/' . $r['dosya']); continue; } $keep[] = $r; }
    @file_put_contents($log, implode('', array_map(fn($r) => json_encode($r, JSON_UNESCAPED_UNICODE) . "\n", $keep)), LOCK_EX);
    header('Location: ?rapor=' . rawurlencode((string)$_POST['parola']), true, 303); exit;
}
$host = preg_replace('/:\d+$/', '', $_SERVER['HTTP_HOST'] ?? '');
$origin = $_SERVER['HTTP_ORIGIN'] ?? ($_SERVER['HTTP_REFERER'] ?? '');
if ($origin === '' || parse_url($origin, PHP_URL_HOST) !== $host) jout(403, ['error' => 'origin']);
if (!empty($_POST['web'])) jout(200, ['ok' => true]);
if (empty($_POST['onay'])) jout(400, ['error' => 'onay']);
$sid = strtoupper(preg_replace('/[^A-Za-z0-9]/', '', (string)($_POST['sid'] ?? '')));
if (!isset($texts[$sid])) jout(400, ['error' => 'sid']);
$ad = $clean($_POST['ad'] ?? '', 60);
if (mb_strlen($ad) < 2) jout(400, ['error' => 'ad']);
$f = $_FILES['foto'] ?? null;
if (!$f || ($f['error'] ?? 1) !== UPLOAD_ERR_OK) jout(400, ['error' => 'dosya']);
if ($f['size'] > 10 * 1024 * 1024) jout(413, ['error' => 'buyuk']);
$info = @getimagesize($f['tmp_name']);
$tips = ['image/jpeg' => 'jpg', 'image/png' => 'png', 'image/webp' => 'webp'];
if (!$info || !isset($tips[$info['mime']])) jout(400, ['error' => 'tur']);
if ($info[0] < 800 || $info[1] < 500) jout(400, ['error' => 'kucuk']);
$tmp = sys_get_temp_dir() . '/kv_rehber';
if (!is_dir($tmp)) @mkdir($tmp, 0700, true);
$ipFile = $tmp . '/ft_' . hash('sha256', kv_client_ip() . 'kv') . '.json';
$hits = is_file($ipFile) ? (json_decode((string)file_get_contents($ipFile), true) ?: []) : [];
$hits = array_values(array_filter($hits, fn($x) => $x > time() - 86400));
if (count($hits) >= 10) jout(429, ['error' => 'rate']);
$hits[] = time(); @file_put_contents($ipFile, json_encode($hits), LOCK_EX);
/* 60 günden eski gönderiler (yayımlanan ya da reddedilen) sunucudan silinir */
$keep = []; $deg = false;
foreach ($read() as $r) { if (strtotime((string)($r['zaman'] ?? '')) < time() - 60 * 86400) { @unlink($dir . '/' . $r['dosya']); $deg = true; continue; } $keep[] = $r; }
if ($deg) @file_put_contents($log, implode('', array_map(fn($r) => json_encode($r, JSON_UNESCAPED_UNICODE) . "\n", $keep)), LOCK_EX);
$used = 0; foreach (glob($dir . '/*.{jpg,png,webp}', GLOB_BRACE) ?: [] as $x) $used += filesize($x);
if ($used > 500 * 1024 * 1024) jout(507, ['error' => 'dolu']);
$id = bin2hex(random_bytes(6)); $fn = $id . '.' . $tips[$info['mime']];
if (!move_uploaded_file($f['tmp_name'], $dir . '/' . $fn)) jout(500, ['error' => 'yazma']);
/* Üstveriyi (EXIF: GPS konumu, cihaz, tarih) sil: görüntüyü yeniden kodla. GD yoksa dosya olduğu gibi kalır. */
if (function_exists('imagecreatefromstring')) {
    $yol = $dir . '/' . $fn; $im = @imagecreatefromstring((string)@file_get_contents($yol));
    if ($im) {
        if ($info['mime'] === 'image/jpeg' && function_exists('exif_read_data')) {
            $o = (int)((@exif_read_data($yol) ?: [])['Orientation'] ?? 1);
            if (in_array($o, [3, 6, 8], true)) { $r = @imagerotate($im, [3 => 180, 6 => -90, 8 => 90][$o], 0); if ($r) { imagedestroy($im); $im = $r; } }
        }
        $ok = $info['mime'] === 'image/png' ? @imagepng($im, $yol . '.t', 6) : ($info['mime'] === 'image/webp' && function_exists('imagewebp') ? @imagewebp($im, $yol . '.t', 92) : @imagejpeg($im, $yol . '.t', 92));
        if ($ok) @rename($yol . '.t', $yol); else @unlink($yol . '.t');
        imagedestroy($im);
    }
}
$rec = ['id' => $id, 'zaman' => date('c'), 'sid' => $sid, 'ad' => $ad, 'dosya' => $fn, 'tip' => $info['mime'], 'en' => $info[0], 'boy' => $info[1], 'lisans' => 'CC BY-SA 4.0'];
@file_put_contents($log, json_encode($rec, JSON_UNESCAPED_UNICODE) . "\n", FILE_APPEND | LOCK_EX);
$yer = $texts[$sid]['name'] ?? $sid;
$kod = 'K-' . strtoupper(substr($id, 0, 6));
kv_bildir($CONFIG, "[Katkı $kod] Fotoğraf – " . $yer, "Kod: $kod\nYer: $yer ($sid)\nÇeken: $ad\nBoyut: {$info[0]}×{$info[1]} px\n\nÖnizleme ve indirme: https://kulturvarliklari.com.tr/api/foto.php?rapor=");
jout(200, ['ok' => true]);
