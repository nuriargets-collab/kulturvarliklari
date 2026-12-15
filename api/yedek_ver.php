<?php
/**
 * kulturvarliklari.com.tr — gecelik yedek için HTTPS indirme ucu (15 Ara 2026)
 * Neden: düz FTP ile yedek alınırken kv_config.php dahil tüm dosyalar ağda açık metin gidiyordu.
 * GitHub "Gecelik yedek" iş akışı bu uçtan imzalı isteklerle dosya listesini ve dosyaları HTTPS ile alır,
 * kendi tarafında YEDEK_SIFRE ile şifreler. Sunucuda hiçbir şey değişmez; yalnızca okunur.
 *
 * Kimlik doğrulama: paket_al.php ile aynı (ECDSA imza, açık anahtar api/yayin_anahtar.pub.pem, ±300 sn).
 *   İmza metni: zaman \n işlem \n kok \n yol \n \n \n sha256("")   (okuma; tekrar kaydı tutulmaz)
 * İşlemler (?islem=):
 *   liste → {kok: [[göreli_yol, boyut], …]}   kökler: kv_cache, ses (public_html/ses), config (kv_config.php)
 *   dosya → ?kok=…&yol=… : dosyanın kendisi (yalnızca bu köklerin içinden; .. ve sembolik bağ yok)
 */
declare(strict_types=1);
if (!function_exists('str_contains')) { function str_contains(string $h, string $n): bool { return $n === '' || strpos($h, $n) !== false; } }
if (!function_exists('str_starts_with')) { function str_starts_with(string $h, string $n): bool { return strncmp($h, $n, strlen($n)) === 0; } }
header('Cache-Control: no-store');
header('X-Robots-Tag: noindex');
@set_time_limit(300);

function cik(int $kod, array $v): void { http_response_code($kod); header('Content-Type: application/json; charset=utf-8'); echo json_encode($v, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES); exit; }
if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') cik(404, ['hata' => 'yok']);
if (empty($_SERVER['HTTPS']) && ($_SERVER['HTTP_X_FORWARDED_PROTO'] ?? '') !== 'https') cik(403, ['hata' => 'yalnizca-https']);

$HOME = dirname(__DIR__, 2);
$CONFIG = [];
foreach ([$HOME . '/kv_config.php', __DIR__ . '/config.php'] as $f) {
    if (is_file($f)) { $c = include $f; if (is_array($c)) { $CONFIG = $c; break; } }
}
// Açık anahtar (gizli değil): imzayı yalnızca GitHub'daki özel anahtar (KV_YAYIN_ANAHTARI) üretebilir.
$PUB = @file_get_contents(__DIR__ . '/yayin_anahtar.pub.pem') ?: '';
if (strpos($PUB, 'PUBLIC KEY') === false) cik(503, ['hata' => 'anahtar-tanimli-degil']);

$islem = (string)($_GET['islem'] ?? ''); $kok = (string)($_GET['kok'] ?? ''); $yol = (string)($_GET['yol'] ?? '');
$zaman = (string)($_SERVER['HTTP_X_KV_ZAMAN'] ?? '');
if (!ctype_digit($zaman) || abs(time() - (int)$zaman) > 300) cik(401, ['hata' => 'zaman']);
$metin = $zaman . "\n" . $islem . "\n" . $kok . "\n" . $yol . "\n\n\n" . hash('sha256', '');
$ham = base64_decode((string)($_SERVER['HTTP_X_KV_IMZA'] ?? ''), true);
if ($ham === false || strlen($ham) < 8 || strlen($ham) > 200 || openssl_verify($metin, $ham, $PUB, OPENSSL_ALGO_SHA256) !== 1) { usleep(300000); cik(401, ['hata' => 'imza']); }
$imza = hash('sha256', $metin);   // tekrar denetimi imzalanan metne göre (ECDSA imzası her seferinde farklıdır)

// Okuma işlemi: tekrar kaydı tutulmaz (istek HTTPS içinde, imza 5 dakika geçerli).


$KOKLER = ['kv_cache' => $HOME . '/kv_cache', 'ses' => dirname(__DIR__) . '/ses'];

if ($islem === 'liste') {
    $out = [];
    foreach ($KOKLER as $ad => $k) {
        $out[$ad] = [];
        if (!is_dir($k)) continue;
        $it = new RecursiveIteratorIterator(new RecursiveDirectoryIterator($k, FilesystemIterator::SKIP_DOTS));
        foreach ($it as $f) {
            if ($f->isLink() || !$f->isFile()) continue;
            $out[$ad][] = [substr($f->getPathname(), strlen($k) + 1), $f->getSize()];
        }
    }
    $out['config'] = is_file($HOME . '/kv_config.php') ? [['kv_config.php', filesize($HOME . '/kv_config.php')]] : [];
    cik(200, $out);
}

if ($islem === 'dosya') {
    if ($kok === 'config') { $tam = $HOME . '/kv_config.php'; }
    else {
        if (!isset($KOKLER[$kok]) || $yol === '' || str_contains($yol, '..') || str_starts_with($yol, '/') || str_contains($yol, "\0")) cik(400, ['hata' => 'yol']);
        $tam = $KOKLER[$kok] . '/' . $yol;
        $gercek = realpath($tam); $kgercek = realpath($KOKLER[$kok]);
        if ($gercek === false || $kgercek === false || !str_starts_with($gercek, $kgercek . '/') || is_link($tam)) cik(404, ['hata' => 'yok']);
    }
    if (!is_file($tam)) cik(404, ['hata' => 'yok']);
    header('Content-Type: application/octet-stream');
    header('Content-Length: ' . filesize($tam));
    readfile($tam);
    exit;
}
cik(400, ['hata' => 'islem']);
