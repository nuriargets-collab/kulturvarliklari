<?php
/**
 * R18 — Hızlı yayın: GitHub'ın FTP ile tek dosya olarak gönderdiği paketi sunucuda açar.
 * YALNIZCA sunucu zamanlanmış görevi (cPanel > Cron Jobs) çalıştırır; tarayıcıdan açılamaz.
 *   Cron komutu (5 dakikada bir):  php /home/kulturva/public_html/api/_paket_ac.php
 * Klasör: /home/kulturva/kv_paket/ (web kökünün dışında)
 *   paket-<ID>.zip + paket-<ID>.json (açıklama; zip'ten SONRA yüklenir, "hazır" işaretidir)
 *   nabiz.txt   → her çalışmada güncellenir; GitHub bunu okuyup bu yolun çalıştığını anlar
 *   son.json    → son açılan paketin sonucu
 * Bir çalışmada en fazla ~600 saniye çalışır; büyük paketler birkaç çalışmada, kaldığı yerden açılır.
 */
declare(strict_types=1);
// PHP 7 uyumluluğu (sunucunun komut satırı PHP'si eski olabilir)
if (!function_exists('str_contains')) { function str_contains(string $h, string $n): bool { return $n === '' || strpos($h, $n) !== false; } }
if (!function_exists('str_starts_with')) { function str_starts_with(string $h, string $n): bool { return strncmp($h, $n, strlen($n)) === 0; } }
if (!function_exists('str_ends_with')) { function str_ends_with(string $h, string $n): bool { return $n === '' || substr($h, -strlen($n)) === $n; } }
@ini_set('memory_limit', '512M');
if (PHP_SAPI !== 'cli') { http_response_code(404); exit; }

$HOME = dirname(__DIR__, 2);
$WEB = dirname(__DIR__);
$DIR = $HOME . '/kv_paket';
if (!is_dir($DIR)) @mkdir($DIR, 0700, true);
@file_put_contents("$DIR/nabiz.txt", (string)time());

$lock = fopen("$DIR/.kilit", 'c');
if (!$lock || !flock($lock, LOCK_EX | LOCK_NB)) exit(0);   // önceki çalışma sürüyor
$bas = time();
// Kazılardan haberler bültenini (yeni sayı varsa) bu çalışmanın sonunda abonelere gönder
register_shutdown_function(function () use ($WEB) {
    $f = $WEB . '/api/bulten.php';
    if (!is_file($f)) return;
    global $DB, $FROM, $DIR, $T, $CONFIG, $SITE, $cacheRoot;   // bulten.php işlevleri bunları global olarak okur
    try { if (!defined('KV_BULTEN_OTO')) define('KV_BULTEN_OTO', 1); ob_start(function () { return ''; }); include $f; @ob_end_clean(); } catch (\Throwable $e) { @ob_end_clean(); }
});
$BUTCE = 600;   // cron 15 dakikada bir: her çalışmada en fazla 10 dakika aç

// Korunacak yollar: paket bunlara asla yazamaz ve silemez
$yasak = fn(string $p) => $p === '' || str_contains($p, '..') || str_starts_with($p, '/') || str_starts_with($p, '.git')
    || in_array($p, ['api/config.php', '.htaccess.bak'], true) || str_starts_with($p, 'ses/') || str_starts_with($p, '.well-known/');

if (!class_exists('ZipArchive')) { @file_put_contents("$DIR/son.json", json_encode(['hata' => 'Sunucuda PHP zip eklentisi yok', 'zaman' => date('c')])); exit(1); }
$jsonlar = glob("$DIR/paket-*.json") ?: [];
sort($jsonlar);
// Eski paketler yeni pakete dahil; uygulanmaz, silinmeden .eski olarak kenara alınır
while (count($jsonlar) > 1) { $e = array_shift($jsonlar); @rename($e, $e . '.eski'); $ez = substr($e, 0, -5) . '.zip'; if (is_file($ez)) @rename($ez, $ez . '.eski'); }
foreach ($jsonlar as $jf) {
    $m = json_decode((string)@file_get_contents($jf), true);
    if (!is_array($m) || empty($m['id'])) { @rename($jf, $jf . '.bozuk'); continue; }
    $id = preg_replace('/[^0-9A-Za-z_-]/', '', (string)$m['id']);
    $zf = "$DIR/paket-$id.zip";
    if (!is_file($zf)) continue;
    if (isset($m['boyut']) && filesize($zf) !== (int)$m['boyut']) continue;      // yükleme henüz bitmemiş
    $ilerle = "$DIR/paket-$id.ilerleme";
    $i = (int)@file_get_contents($ilerle);
    $z = new ZipArchive();
    if ($z->open($zf) !== true) { @file_put_contents("$DIR/son.json", json_encode(['id' => $id, 'hata' => 'zip açılamadı', 'zaman' => date('c')])); @rename($jf, $jf . '.bozuk'); continue; }
    $n = $z->numFiles; $hata = 0;
    for (; $i < $n; $i++) {
        if ($i % 200 === 0) { @file_put_contents($ilerle, (string)$i); if (time() - $bas > $BUTCE) { $z->close(); exit(0); } }
        $ad = (string)$z->getNameIndex($i);
        if (str_ends_with($ad, '/') || $yasak($ad)) continue;
        $hedef = "$WEB/$ad";
        $kl = dirname($hedef);
        if (!is_dir($kl) && !@mkdir($kl, 0755, true)) { $hata++; continue; }
        $gecici = $hedef . '.kvtmp';
        $oku = $z->getStream($ad); $yaz = $oku ? @fopen($gecici, 'wb') : false;
        if (!$oku || !$yaz) { if ($oku) fclose($oku); $hata++; continue; }
        $ok = stream_copy_to_stream($oku, $yaz) !== false; fclose($oku); fclose($yaz);
        if (!$ok || !@rename($gecici, $hedef)) { @unlink($gecici); $hata++; }
    }
    $z->close();
    $sil = 0;
    foreach (($m['sil'] ?? []) as $p) {
        $p = (string)$p;
        if ($yasak($p)) continue;
        if (is_file("$WEB/$p") && @unlink("$WEB/$p")) $sil++;
    }
    @file_put_contents("$WEB/api/_surum.json", json_encode(['sha' => $m['sha'] ?? '', 'zaman' => date('c')]));
    @file_put_contents("$DIR/son.json", json_encode(['id' => $id, 'sha' => $m['sha'] ?? '', 'dosya' => $n, 'silinen' => $sil, 'hata' => $hata, 'sure' => time() - $bas, 'zaman' => date('c')], JSON_UNESCAPED_UNICODE));
    @unlink($zf); @unlink($jf); @unlink($ilerle);
    if (time() - $bas > $BUTCE) break;
}
flock($lock, LOCK_UN);
