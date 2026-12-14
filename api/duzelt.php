<?php
/**
 * kulturvarliklari.com.tr — "Bilgi hatalı mı?" bildirimleri
 *  POST (JSON) {sid, alan, metin, eposta?, web(boş), dil} → kv_cache/duzelt/bekleyen.jsonl (yayımlanmaz)
 *  GET  ?rapor=PAROLA  → site sahibinin listesi (Çözüldü / Sil)
 *  POST (form) islem=cozuldu|sil, id, parola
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
$dir = $cacheRoot . '/duzelt';
if (!is_dir($dir)) @mkdir($dir, 0755, true);
$file = $dir . '/bekleyen.jsonl';
$texts = json_decode((string)@file_get_contents(__DIR__ . '/texts.json'), true) ?: [];
$clean = fn($s, $n) => mb_substr(trim(preg_replace('/[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]/u', '', (string)$s)), 0, $n);
$read = fn(): array => is_file($file) ? array_values(array_filter(array_map(fn($l) => json_decode($l, true), file($file, FILE_IGNORE_NEW_LINES)))) : [];
$write = function (array $rows) use ($file): void { @file_put_contents($file, implode('', array_map(fn($r) => json_encode($r, JSON_UNESCAPED_UNICODE) . "\n", $rows)), LOCK_EX); };
$h = fn($s) => htmlspecialchars((string)$s, ENT_QUOTES, 'UTF-8');
$ALAN = ['saat' => 'Açılış saati / ücret', 'kapali' => 'Kapandı / restorasyonda', 'konum' => 'Konum / adres', 'bilgi' => 'Tarihî bilgi', 'foto' => 'Fotoğraf', 'diger' => 'Diğer', 'kazi_yayin' => 'Kazı: yayın önerisi (akademik)', 'kazi_duz' => 'Kazı: bilgi düzeltmesi (akademik)', 'oneri' => 'Katkı: yeni yer önerisi', 'hikaye' => 'Katkı: anı / hikâye', 'genel' => 'Katkı: genel öneri'];

if ($_SERVER['REQUEST_METHOD'] === 'GET' && isset($_GET['rapor'])) {
    if (!kv_yetki($KEY, $_GET['rapor'])) { http_response_code(403); exit('Parola hatalı ya da tanımlı değil.'); }
    header('Content-Type: text/html; charset=utf-8'); header('X-Robots-Tag: noindex');
    $rows = $read();
    echo '<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>Bilgi düzeltme bildirimleri</title>';
    echo '<style>body{font:15px/1.5 system-ui,sans-serif;max-width:820px;margin:20px auto;padding:0 14px}.n{border:1px solid #ddd;border-radius:10px;padding:12px 14px;margin:12px 0}.m{color:#666;font-size:13px}.c{opacity:.55}button{margin-right:8px;padding:6px 12px;border-radius:8px;border:1px solid #bbb;background:#fff;cursor:pointer}</style>';
    echo '<h1>Bilgi düzeltme bildirimleri (' . count(array_filter($rows, fn($r) => empty($r['cozuldu']))) . ' açık)</h1>';
    if (!$rows) echo '<p>Bildirim yok.</p>';
    foreach (array_reverse($rows) as $r) {
        $yer = $texts[$r['sid']]['name'] ?? $r['sid'];
        echo '<div class="n' . (!empty($r['cozuldu']) ? ' c' : '') . '"><div class="m">' . $h($r['zaman']) . ' · <b>' . $h($yer) . '</b> (' . $h($r['sid']) . ') · ' . $h($ALAN[$r['alan']] ?? $r['alan']) . ($r['eposta'] ? ' · ' . $h($r['eposta']) : '') . (!empty($r['cozuldu']) ? ' · ✓ çözüldü' : '') . '</div>';
        echo '<p>' . nl2br($h($r['metin'])) . '</p><form method="post"><input type="hidden" name="parola" value="' . $h($_GET['rapor']) . '"><input type="hidden" name="id" value="' . $h($r['id']) . '">';
        if (empty($r['cozuldu'])) echo '<button name="islem" value="cozuldu">✓ Çözüldü</button>';
        echo '<button name="islem" value="sil">Sil</button></form></div>';
    }
    exit;
}
if ($_SERVER['REQUEST_METHOD'] !== 'POST') jout(405, ['error' => 'method']);
if (isset($_POST['islem'])) {
    if (!kv_yetki($KEY, $_POST['parola'] ?? '')) { http_response_code(403); exit('Parola hatalı.'); }
    $id = (string)($_POST['id'] ?? ''); $rows = $read(); $out = [];
    foreach ($rows as $r) {
        if (($r['id'] ?? '') === $id) { if ($_POST['islem'] === 'sil') continue; $r['cozuldu'] = date('c'); $r['eposta'] = ''; }
        $out[] = $r;
    }
    $write($out);
    header('Location: ?rapor=' . rawurlencode((string)$_POST['parola']), true, 303); exit;
}
$host = preg_replace('/:\d+$/', '', $_SERVER['HTTP_HOST'] ?? '');
$origin = $_SERVER['HTTP_ORIGIN'] ?? ($_SERVER['HTTP_REFERER'] ?? '');
if ($origin === '' || parse_url($origin, PHP_URL_HOST) !== $host) jout(403, ['error' => 'origin']);
$in = json_decode((string)file_get_contents('php://input', false, null, 0, 8192), true);
if (!is_array($in)) jout(400, ['error' => 'json']);
if (!empty($in['web'])) jout(200, ['ok' => true]);
$sid = strtoupper(preg_replace('/[^A-Za-z0-9]/', '', (string)($in['sid'] ?? '')));
$GENEL = in_array((string)($in['alan'] ?? ''), ['oneri', 'hikaye', 'genel'], true);
if ($GENEL && ($sid === '' || $sid === 'GENEL')) $sid = 'GENEL';
elseif (!isset($texts[$sid])) jout(400, ['error' => 'sid']);
$alan = isset($ALAN[$in['alan'] ?? '']) ? (string)$in['alan'] : 'diger';
$metin = $clean($in['metin'] ?? '', 1500);
if (mb_strlen($metin) < 10) jout(400, ['error' => 'kisa']);
$ep = $clean($in['eposta'] ?? '', 120);
if ($ep !== '' && !filter_var($ep, FILTER_VALIDATE_EMAIL)) $ep = '';
$tmp = sys_get_temp_dir() . '/kv_rehber';
if (!is_dir($tmp)) @mkdir($tmp, 0700, true);
$ipFile = $tmp . '/dz_' . hash('sha256', kv_client_ip() . 'kv') . '.json';
$hits = is_file($ipFile) ? (json_decode((string)file_get_contents($ipFile), true) ?: []) : [];
$hits = array_values(array_filter($hits, fn($x) => $x > time() - 3600));
if (count($hits) >= 6) jout(429, ['error' => 'rate']);
$hits[] = time(); @file_put_contents($ipFile, json_encode($hits), LOCK_EX);
if (is_file($file) && filesize($file) > 3 * 1024 * 1024) jout(507, ['error' => 'dolu']);
$dil = preg_match('/^[a-z]{2}$/', (string)($in['dil'] ?? '')) ? (string)$in['dil'] : 'tr';
$rec = ['id' => bin2hex(random_bytes(6)), 'zaman' => date('c'), 'sid' => $sid, 'alan' => $alan, 'metin' => $metin, 'eposta' => $ep, 'dil' => $dil];
if (@file_put_contents($file, json_encode($rec, JSON_UNESCAPED_UNICODE) . "\n", FILE_APPEND | LOCK_EX) === false) jout(500, ['error' => 'yazma']);
$yer = $sid === 'GENEL' ? 'Katkı yap sayfası' : ($texts[$sid]['name'] ?? $sid);
$kod = 'K-' . strtoupper(substr($rec['id'], 0, 6));
kv_bildir($CONFIG, "[Katkı $kod] Düzeltme – " . $yer . ' – ' . $ALAN[$alan], "Kod: $kod\nYer: $yer ($sid)\nKonu: {$ALAN[$alan]}\nDil: $dil\n" . ($ep ? "E-posta: $ep\n" : '') . "\n$metin\n\nTüm bildirimler: https://kulturvarliklari.com.tr/api/duzelt.php?rapor=", $ep);
jout(200, ['ok' => true]);
