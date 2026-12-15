<?php
/**
 * kulturvarliklari.com.tr — HTTPS üzerinden yayın paketi alıcısı (15 Ara 2026)
 * Neden: barındırma (paylaşımlı) SFTP/FTPS sunmuyor; düz FTP şifreyi açık metin taşır.
 * Bu uç, GitHub'ın hazırladığı paketi HTTPS ile, imzalı parçalar hâlinde alır ve /home/kulturva/kv_paket/ içine yazar.
 * Paketi açan iş değişmedi: api/_paket_ac.php (cron) — bu dosya yalnızca teslim yolunu değiştirir.
 *
 * Kimlik doğrulama: ECDSA P-256 / SHA-256 imza. Özel anahtar yalnızca GitHub gizli ayarında (KV_YAYIN_ANAHTARI);
 *   sunucuda yalnızca açık anahtar var: api/yayin_anahtar.pub.pem (gizli değil, depoda durur).
 *   İmza metni:  zaman \n işlem \n ad \n konum \n boyut \n sha \n sha256(gövde)
 *   Başlıklar:   X-KV-Zaman (unix saniye, ±300 sn), X-KV-Imza (base64, DER)
 *   Aynı imza ikinci kez kabul edilmez (tekrar saldırısı).
 * İşlemler (?islem=):
 *   nabiz  → paket açıcısının son çalışma zamanı (nabiz.txt)
 *   parca  → ?ad=paket-…zip|json &konum=bayt  gövde: ham parça (≤ 8 MB). Konum mevcut boyuta eşit değilse 409 + mevcut boyut.
 *   bitir  → ?ad=…  &boyut=…  &sha=… : boyut ve SHA-256 tutarsa .part → asıl ad (json en son: "hazır" işareti)
 * Anahtar tanımlı değilse 503 döner; GitHub iş akışı o zaman eski FTP yoluna geçer.
 */
declare(strict_types=1);
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');
header('X-Robots-Tag: noindex');

function cik(int $kod, array $v): void { http_response_code($kod); echo json_encode($v, JSON_UNESCAPED_UNICODE); exit; }
if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') cik(404, ['hata' => 'yok']);
if (empty($_SERVER['HTTPS']) && ($_SERVER['HTTP_X_FORWARDED_PROTO'] ?? '') !== 'https') cik(403, ['hata' => 'yalnizca-https']);

$CONFIG = [];
foreach ([dirname(__DIR__, 2) . '/kv_config.php', __DIR__ . '/config.php'] as $f) {
    if (is_file($f)) { $c = include $f; if (is_array($c)) { $CONFIG = $c; break; } }
}
// Açık anahtar (gizli değil): imzayı yalnızca GitHub'daki özel anahtar (KV_YAYIN_ANAHTARI) üretebilir.
$PUB = @file_get_contents(__DIR__ . '/yayin_anahtar.pub.pem') ?: '';
if (strpos($PUB, 'PUBLIC KEY') === false) cik(503, ['hata' => 'anahtar-tanimli-degil']);

$DIR = dirname(__DIR__, 2) . '/kv_paket';
if (!is_dir($DIR)) @mkdir($DIR, 0700, true);

$islem = (string)($_GET['islem'] ?? '');
$ad    = (string)($_GET['ad'] ?? '');
$konum = (string)($_GET['konum'] ?? '');
$zaman = (string)($_SERVER['HTTP_X_KV_ZAMAN'] ?? '');
$govde = file_get_contents('php://input', false, null, 0, 8 * 1024 * 1024 + 1);
if ($govde === false) $govde = '';
if (strlen($govde) > 8 * 1024 * 1024) cik(413, ['hata' => 'parca-cok-buyuk']);

if (!ctype_digit($zaman) || abs(time() - (int)$zaman) > 300) cik(401, ['hata' => 'zaman']);
$q_boyut = (string)($_GET['boyut'] ?? ''); $q_sha = (string)($_GET['sha'] ?? '');
$metin = $zaman . "\n" . $islem . "\n" . $ad . "\n" . $konum . "\n" . $q_boyut . "\n" . $q_sha . "\n" . hash('sha256', $govde);
$ham = base64_decode((string)($_SERVER['HTTP_X_KV_IMZA'] ?? ''), true);
if ($ham === false || strlen($ham) < 8 || strlen($ham) > 200 || openssl_verify($metin, $ham, $PUB, OPENSSL_ALGO_SHA256) !== 1) { usleep(300000); cik(401, ['hata' => 'imza']); }
$imza = hash('sha256', $metin);   // tekrar denetimi imzalanan metne göre (ECDSA imzası her seferinde farklıdır)

// Tekrar kullanımı engelle: son 10 dakikadaki imzaları sakla
$gor = "$DIR/.imzalar";
$fp = fopen($gor, 'c+');
if ($fp && flock($fp, LOCK_EX)) {
    $liste = json_decode(stream_get_contents($fp) ?: '{}', true) ?: [];
    $liste = array_filter($liste, fn($t) => $t > time() - 600);
    if (isset($liste[$imza])) { flock($fp, LOCK_UN); fclose($fp); cik(409, ['hata' => 'tekrar']); }
    $liste[$imza] = time();
    ftruncate($fp, 0); rewind($fp); fwrite($fp, json_encode($liste)); flock($fp, LOCK_UN);
}
if ($fp) fclose($fp);

if ($islem === 'nabiz') {
    $n = @file_get_contents("$DIR/nabiz.txt");
    cik(200, ['nabiz' => ctype_digit(trim((string)$n)) ? (int)trim((string)$n) : 0, 'simdi' => time()]);
}

if (!preg_match('/^paket-\d{14}-[0-9a-f]{7}\.(zip|json)$/', $ad)) cik(400, ['hata' => 'ad']);
$part = "$DIR/$ad.part";

if ($islem === 'parca') {
    if (!ctype_digit($konum)) cik(400, ['hata' => 'konum']);
    clearstatcache(true, $part);
    $mevcut = is_file($part) ? filesize($part) : 0;
    if ((int)$konum !== $mevcut) cik(409, ['hata' => 'konum-uyusmuyor', 'mevcut' => $mevcut]);
    $h = fopen($part, $mevcut === 0 ? 'wb' : 'ab');
    if (!$h || !flock($h, LOCK_EX)) cik(500, ['hata' => 'yazilamadi']);
    fwrite($h, $govde); fflush($h); flock($h, LOCK_UN); fclose($h);
    clearstatcache(true, $part);
    cik(200, ['mevcut' => filesize($part)]);
}

if ($islem === 'bitir') {
    $boyut = (string)($_GET['boyut'] ?? ''); $sha = strtolower((string)($_GET['sha'] ?? ''));
    if (!ctype_digit($boyut) || !preg_match('/^[0-9a-f]{64}$/', $sha)) cik(400, ['hata' => 'parametre']);
    if (!is_file($part)) cik(404, ['hata' => 'parca-yok']);
    clearstatcache(true, $part);
    if (filesize($part) !== (int)$boyut) cik(409, ['hata' => 'boyut', 'mevcut' => filesize($part)]);
    if (!hash_equals($sha, hash_file('sha256', $part))) { @unlink($part); cik(409, ['hata' => 'sha']); }
    if (!@rename($part, "$DIR/$ad")) cik(500, ['hata' => 'tasinamadi']);
    @chmod("$DIR/$ad", 0600);
    cik(200, ['tamam' => true]);
}

cik(400, ['hata' => 'islem']);
