<?php
/**
 * kulturvarliklari.com.tr — e-posta bülteni aboneliği (çift onaylı)
 *
 *  POST {e: e-posta, l: dil, k: 1 (KVKK onayı)}  → onay e-postası gönderir
 *  GET  ?onay=JETON                              → aboneliği etkinleştirir
 *  GET  ?cik=JETON                               → abonelikten çıkarır
 *  GET  ?gonder=PAROLA&sayi=2026-11-30        → haftalık sayıyı etkin abonelere gönderir (30'ar 30'ar; &oto=1 ile otomatik)
 *  GET  ?liste=PAROLA                            → etkin aboneleri CSV olarak verir (parola: kv_config.php > SAYAC_RAPOR_ANAHTARI)
 *  Veriler web kökünün dışında, kv_cache/bulten/aboneler.json dosyasında tutulur.
 */
declare(strict_types=1);
require_once __DIR__ . '/_ip.php';
require_once __DIR__ . '/_posta.php';
require_once __DIR__ . '/_yetki.php';
header('X-Content-Type-Options: nosniff');
header('Cache-Control: no-store');
date_default_timezone_set('Europe/Istanbul');

$CONFIG = [];
foreach ([dirname(__DIR__, 2) . '/kv_config.php', __DIR__ . '/config.php'] as $f) {
    if (is_file($f)) { $c = include $f; if (is_array($c)) { $CONFIG = $c; break; } }
}
$cacheRoot = dirname(__DIR__, 2) . '/kv_cache';
if (!is_dir($cacheRoot) && !@mkdir($cacheRoot, 0755, true)) $cacheRoot = __DIR__ . '/cache';
$DIR = $cacheRoot . '/bulten';
if (!is_dir($DIR)) @mkdir($DIR, 0755, true);
$DB = $DIR . '/aboneler.json';
$SITE = 'https://kulturvarliklari.com.tr';
$FROM = (string)($CONFIG['BULTEN_GONDEREN'] ?? 'bulten@kulturvarliklari.com.tr');

/* Otomatik gönderim: sunucu zamanlanmış görevi (_paket_ac.php) her çalışmada "php bulten.php oto" yerine bu dosyayı
   KV_BULTEN_OTO sabitiyle içeri alır. En yeni "Kazılardan haberler" sayısı henüz gönderilmediyse 09:00–21:00 arasında
   etkin abonelere 30'ar 30'ar gönderir. 2026-12-05'ten eski sayılar otomatik gönderilmez. */
if (PHP_SAPI === 'cli' && defined('KV_BULTEN_OTO')) {
    $h = (int)date('G');
    if ($h < 9 || $h >= 21) return;
    $son = '';
    foreach (glob(dirname(__DIR__) . '/haberler/20*.html') ?: [] as $f) { $b = basename($f, '.html'); if (preg_match('/^\d{4}-\d{2}-\d{2}$/', $b) && $b > $son) $son = $b; }
    if ($son === '' || $son < '2026-12-05') return;
    if (is_file($DIR . '/bitti-' . $son)) return;
    $_GET['sayi'] = $son;
    $_GET['gonder'] = (string)($CONFIG['SAYAC_RAPOR_ANAHTARI'] ?? '');
    if ($_GET['gonder'] === '') return;
    $GLOBALS['kv_bulten_oto'] = $son;
}

/* E-posta gönderimi: _posta.php (SMTP ayarı varsa SMTP, yoksa mail()); hata nedeni posta-hata.log'a yazılır */
function kv_mail(string $to, string $sub, string $body, string $hd): bool {
    global $FROM, $DIR;
    if (kv_posta($to, $sub, $body, $hd, $FROM)) return true;
    $GLOBALS['kv_mail_neden'] = (string)($GLOBALS['kv_posta_hata'] ?? '');
    @file_put_contents($DIR . '/posta-hata.log', date('c') . ' | ' . $GLOBALS['kv_mail_neden'] . "\n", FILE_APPEND | LOCK_EX);
    return false;
}
function load_db(): array { global $DB; $d = json_decode((string)@file_get_contents($DB), true); return is_array($d) ? $d : []; }
function save_db(array $d): void { global $DB; @file_put_contents($DB, json_encode($d, JSON_UNESCAPED_UNICODE | JSON_PRETTY_PRINT), LOCK_EX); }
function page(string $title, string $msg): void {
    header('Content-Type: text/html; charset=utf-8');
    echo '<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>' . htmlspecialchars($title) . '</title>'
       . '<body style="font:17px/1.5 system-ui,sans-serif;background:#f4ede1;color:#16120f;padding:48px 20px;text-align:center">'
       . '<h1 style="font-size:24px">' . htmlspecialchars($title) . '</h1><p>' . $msg . '</p><p><a href="/" style="color:#b5532f">kulturvarliklari.com.tr</a></p></body>';
    exit;
}

$T = [
 'tr' => ['Bültene kaydınızı onaylayın', "Kültür Varlıkları bültenine kaydolmak için aşağıdaki bağlantıya tıklayın:\n\n%s\n\nBu isteği siz yapmadıysanız bu e-postayı yok sayın; kaydınız oluşturulmaz.", 'Aboneliğiniz onaylandı', 'Teşekkürler! Haftalık "Kazılardan haberler" bültenimiz artık e-postanıza gelecek.', 'Abonelikten çıktınız', 'E-posta adresiniz listemizden silindi.', 'Bağlantı geçersiz', 'Bu bağlantı geçersiz ya da süresi dolmuş.'],
 'en' => ['Confirm your newsletter subscription', "To subscribe to the Kültür Varlıkları newsletter, click the link below:\n\n%s\n\nIf you did not request this, ignore this e-mail; no subscription will be created.", 'Subscription confirmed', 'Thank you! Our weekly "News from the digs" will now reach your inbox.', 'Unsubscribed', 'Your e-mail address has been removed from our list.', 'Invalid link', 'This link is invalid or has expired.'],
];
function tx(string $l, int $i): string { global $T; return ($T[$l] ?? $T['en'])[$i]; }

/* ---------- posta hata kaydı (site sahibi) ---------- */
if (isset($_GET['postahata'])) {
    $pw = (string)($CONFIG['SAYAC_RAPOR_ANAHTARI'] ?? '');
    if (!kv_yetki($pw, $_GET['postahata'])) { http_response_code(403); page('Yetkisiz', 'Parola gerekli.'); }
    header('Content-Type: text/plain; charset=utf-8'); echo (string)@file_get_contents($DIR . '/posta-hata.log'); exit;
}

/* ---------- abone listesi (site sahibi) ---------- */
if (isset($_GET['liste'])) {
    $pw = (string)($CONFIG['SAYAC_RAPOR_ANAHTARI'] ?? '');
    if (!kv_yetki($pw, $_GET['liste'])) { http_response_code(403); page('Yetkisiz', 'Parola gerekli.'); }
    header('Content-Type: text/csv; charset=utf-8');
    header('Content-Disposition: attachment; filename="bulten-aboneler.csv"');
    echo "eposta,dil,tarih\n";
    foreach (load_db() as $r) if (($r['d'] ?? '') === 'etkin') echo $r['e'] . ',' . $r['l'] . ',' . $r['t'] . "\n";
    exit;
}

/* ---------- haftalık sayıyı gönder (site sahibi) ----------
 *  GET ?gonder=PAROLA&sayi=2026-11-30[&oto=1]
 *  /haberler/<sayi>.html sayfasından başlık, özet ve haber başlıklarını alır; etkin abonelere
 *  her çağrıda en fazla 30 e-posta gönderir (barındırma sınırları için). oto=1 ile sayfa bitene kadar kendini yeniler.
 *  Aynı sayı aynı kişiye iki kez gitmez (kv_cache/bulten/gonderildi-<sayi>.json).
 */
if (isset($_GET['gonder'])) {
    $pw = (string)($CONFIG['SAYAC_RAPOR_ANAHTARI'] ?? '');
    if ($pw === '' || !hash_equals($pw, (string)$_GET['gonder'])) { http_response_code(403); page('Yetkisiz', 'Parola gerekli.'); }
    $sayi = preg_replace('/[^0-9-]/', '', (string)($_GET['sayi'] ?? ''));
    $src = dirname(__DIR__) . '/haberler/' . $sayi . '.html';
    if ($sayi === '' || !is_file($src)) page('Sayı bulunamadı', 'haberler/' . htmlspecialchars($sayi) . '.html yok. Örnek: ?gonder=PAROLA&amp;sayi=2026-11-30');
    $h = (string)file_get_contents($src);
    $dec = fn($x) => trim(html_entity_decode(strip_tags($x), ENT_QUOTES | ENT_HTML5, 'UTF-8'));
    preg_match('~<title>(.*?)</title>~s', $h, $m); $baslik = $dec(preg_replace('~\s*\|.*$~', '', $m[1] ?? 'Kazılardan haberler'));
    preg_match('~<meta name="description" content="([^"]*)"~', $h, $m); $ozet = $dec($m[1] ?? '');
    preg_match_all('~<h2[^>]*>(.*?)</h2>~s', $h, $m); $hab = array_slice(array_map($dec, $m[1] ?? []), 0, 12);
    $url = $SITE . '/haberler/' . $sayi . '.html';
    $logf = $DIR . '/gonderildi-' . $sayi . '.json';
    $sent = json_decode((string)@file_get_contents($logf), true) ?: [];
    $hedef = array_values(array_filter(load_db(), fn($r) => ($r['d'] ?? '') === 'etkin' && !isset($sent[$r['e']])));
    $LIM = 30; $n = 0; $hata = 0;
    foreach (array_slice($hedef, 0, $LIM) as $r) {
        $cik = $SITE . '/api/bulten.php?cik=' . $r['ck'];
        $txt = $baslik . "\n\n" . $ozet . "\n\n" . implode("\n", array_map(fn($x) => '• ' . $x, $hab)) . "\n\nTamamını okuyun: $url\n\n—\nKültür Varlıkları · kulturvarliklari.com.tr\nAbonelikten çıkmak için: $cik";
        $li = implode('', array_map(fn($x) => '<li style="margin:0 0 8px">' . htmlspecialchars($x) . '</li>', $hab));
        $html = '<!doctype html><html lang="tr"><meta charset="utf-8"><body style="margin:0;background:#f4ede1;font:16px/1.55 Arial,sans-serif;color:#16120f">'
              . '<div style="max-width:600px;margin:0 auto;background:#fff;padding:28px 26px">'
              . '<div style="font-size:12px;letter-spacing:3px;text-transform:uppercase;color:#b5532f;font-weight:bold">Kültür Varlıkları bülteni</div>'
              . '<h1 style="font:bold 26px/1.2 Georgia,serif;margin:10px 0 12px">' . htmlspecialchars($baslik) . '</h1>'
              . '<p style="color:#4a3f33">' . htmlspecialchars($ozet) . '</p><ol style="padding-left:22px">' . $li . '</ol>'
              . '<p style="margin:24px 0"><a href="' . $url . '" style="background:#b5532f;color:#fff;text-decoration:none;padding:12px 22px;border-radius:8px;font-weight:bold;display:inline-block">Haberlerin tamamını okuyun</a></p>'
              . '<p style="font-size:13px;color:#6b5d4c;border-top:1px solid #e8dcc6;padding-top:14px">Bu e-postayı kulturvarliklari.com.tr bültenine kaydolduğunuz için aldınız. '
              . '<a href="' . $cik . '" style="color:#6b5d4c">Abonelikten çıkın</a></p></div></body></html>';
        $b = 'kv' . bin2hex(random_bytes(8));
        $body = "--$b\r\nContent-Type: text/plain; charset=UTF-8\r\nContent-Transfer-Encoding: base64\r\n\r\n" . chunk_split(base64_encode($txt))
              . "--$b\r\nContent-Type: text/html; charset=UTF-8\r\nContent-Transfer-Encoding: base64\r\n\r\n" . chunk_split(base64_encode($html)) . "--$b--";
        $hd = "From: =?UTF-8?B?" . base64_encode('Kültür Varlıkları') . "?= <$FROM>\r\nMIME-Version: 1.0\r\nContent-Type: multipart/alternative; boundary=\"$b\"\r\n"
            . "List-Unsubscribe: <$cik>\r\nList-Unsubscribe-Post: List-Unsubscribe=One-Click";
        $ok = kv_mail($r['e'], '=?UTF-8?B?' . base64_encode($baslik) . '?=', $body, $hd);
        $sent[$r['e']] = $ok ? date('c') : 'hata'; $ok ? $n++ : $hata++;
    }
    @file_put_contents($logf, json_encode($sent, JSON_PRETTY_PRINT), LOCK_EX);
    $kalan = max(0, count($hedef) - $LIM);
    $toplam = count(array_filter($sent, fn($v) => $v !== 'hata'));
    if ($kalan === 0 && !empty($GLOBALS['kv_bulten_oto'])) @touch($DIR . '/bitti-' . $sayi);
    if (!empty($_GET['oto']) && $kalan > 0) header('Refresh: 5');
    page('Bülten: ' . $baslik, "Bu turda gönderilen: $n · hata: $hata · bu sayı için toplam gönderilen: $toplam · kalan: $kalan"
        . ($kalan > 0 ? (empty($_GET['oto']) ? '<br>Devam etmek için sayfayı yenileyin.' : '<br>Sayfa 5 sn sonra kendini yenileyecek…') : '<br>Bitti.'));
}

/* ---------- onay / çıkış ---------- */
foreach (['onay', 'cik'] as $act) {
    if (!isset($_GET[$act])) continue;
    $tok = preg_replace('/[^a-f0-9]/', '', (string)$_GET[$act]);
    $db = load_db(); $found = null;
    foreach ($db as $i => $r) if (hash_equals((string)($r[$act === 'onay' ? 'on' : 'ck'] ?? ''), $tok) && $tok !== '') { $found = $i; break; }
    $l = $found !== null ? (string)$db[$found]['l'] : 'tr';
    if ($found === null) page(tx($l, 6), tx($l, 7));
    if ($act === 'onay') { $db[$found]['d'] = 'etkin'; $db[$found]['ot'] = date('c'); save_db($db); page(tx($l, 2), tx($l, 3)); }
    unset($db[$found]); save_db(array_values($db)); page(tx($l, 4), tx($l, 5));
}

/* ---------- kayıt isteği ---------- */
if ($_SERVER['REQUEST_METHOD'] !== 'POST') { http_response_code(405); header('Content-Type: application/json'); echo '{"error":"method"}'; exit; }
header('Content-Type: application/json; charset=utf-8');
$host = preg_replace('/:\d+$/', '', $_SERVER['HTTP_HOST'] ?? '');
$origin = $_SERVER['HTTP_ORIGIN'] ?? ($_SERVER['HTTP_REFERER'] ?? '');
if ($origin === '' || parse_url($origin, PHP_URL_HOST) !== $host) { http_response_code(403); echo '{"error":"origin"}'; exit; }
$in = json_decode((string)file_get_contents('php://input'), true) ?: $_POST;
$email = strtolower(trim((string)($in['e'] ?? '')));
$lang = preg_replace('/[^a-z]/', '', (string)($in['l'] ?? 'tr'));
if (empty($in['k'])) { http_response_code(400); echo '{"error":"onay"}'; exit; }
if (!filter_var($email, FILTER_VALIDATE_EMAIL) || strlen($email) > 120) { http_response_code(400); echo '{"error":"eposta"}'; exit; }

/* kötüye kullanım sınırı: IP başına günde 5 istek (IP özetlenerek tutulur) */
$ipf = $DIR . '/ip-' . date('Ymd') . '.json';
$ips = json_decode((string)@file_get_contents($ipf), true) ?: [];
$h = substr(hash('sha256', kv_client_ip() . date('Ymd')), 0, 16);
if (($ips[$h] ?? 0) >= 5) { http_response_code(429); echo '{"error":"sinir"}'; exit; }
$ips[$h] = ($ips[$h] ?? 0) + 1; @file_put_contents($ipf, json_encode($ips), LOCK_EX);
foreach (glob($DIR . '/ip-*.json') ?: [] as $old) if ($old !== $ipf) @unlink($old);

$db = load_db();
/* 7 günde onaylanmayan kayıtlar silinir */
$db = array_values(array_filter($db, fn($r) => ($r['d'] ?? '') !== 'bekliyor' || strtotime((string)($r['t'] ?? '')) > time() - 7 * 86400));
foreach ($db as $r) if ($r['e'] === $email && ($r['d'] ?? '') === 'etkin') { echo '{"ok":1}'; exit; }
$db = array_values(array_filter($db, function ($r) use ($email) { return $r['e'] !== $email; }));
$on = bin2hex(random_bytes(16)); $ck = bin2hex(random_bytes(16));
$db[] = ['e' => $email, 'l' => $lang, 't' => date('c'), 'd' => 'bekliyor', 'on' => $on, 'ck' => $ck];
save_db($db);
$link = $SITE . '/api/bulten.php?onay=' . $on;
$sub = '=?UTF-8?B?' . base64_encode(tx($lang, 0)) . '?=';
$headers = "From: =?UTF-8?B?" . base64_encode('Kültür Varlıkları') . "?= <$FROM>\r\nContent-Type: text/plain; charset=UTF-8\r\nContent-Transfer-Encoding: 8bit\r\nList-Unsubscribe: <$SITE/api/bulten.php?cik=$ck>";
$ok = kv_mail($email, $sub, sprintf(tx($lang, 1), $link), $headers);
echo $ok ? '{"ok":1}' : json_encode(['error' => 'posta', 'neden' => $GLOBALS['kv_mail_neden'] ?? '']);
