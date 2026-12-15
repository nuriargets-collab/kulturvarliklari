<?php
/**
 * kulturvarliklari.com.tr — İçerik Güvenliği Politikası (CSP) ihlal toplayıcısı (15 Ara 2026)
 *
 *  POST  (tarayıcı otomatik gönderir; Content-Security-Policy-Report-Only başlığındaki report-uri)
 *        Hiçbir şey engellenmez; yalnızca "politika uygulansaydı neyi engellerdi" kaydedilir.
 *        Saklanan: yönerge + engellenecek kaynağın alan adı + sayfa yolu + sayı. IP, tarayıcı, sorgu dizesi saklanmaz.
 *  GET ?rapor=PAROLA  → özet (sayaç parolasıyla ya da yönetim oturumuyla)
 */
declare(strict_types=1);
require_once __DIR__ . '/_yetki.php';
header('X-Content-Type-Options: nosniff');
header('Cache-Control: no-store');

$CONFIG = [];
foreach ([dirname(__DIR__, 2) . '/kv_config.php', __DIR__ . '/config.php'] as $f) {
    if (is_file($f)) { $c = include $f; if (is_array($c)) { $CONFIG = $c; break; } }
}
$cacheRoot = dirname(__DIR__, 2) . '/kv_cache';
if (!is_dir($cacheRoot) && !@mkdir($cacheRoot, 0755, true)) $cacheRoot = __DIR__ . '/cache';
$DIR = $cacheRoot . '/csp';
if (!is_dir($DIR)) @mkdir($DIR, 0755, true);
$DOSYA = $DIR . '/ihlaller.json';
if (!function_exists('array_is_list')) { function array_is_list(array $a): bool { return $a === [] || array_keys($a) === range(0, count($a) - 1); } }
const KV_CSP_EN_FAZLA = 3000;   // farklı satır sınırı (dosya şişmesin)

function kv_alan(string $u): string {
    if ($u === '' ) return '(boş)';
    if (preg_match('/^(inline|eval|data|blob|self|wasm-eval|trusted-types-sink)$/i', $u)) return strtolower($u);
    if (preg_match('#^(data|blob|about|chrome-extension|moz-extension|safari-extension|safari-web-extension):#i', $u, $m)) return strtolower($m[1]) . ':';
    $h = parse_url($u, PHP_URL_HOST);
    return $h ? strtolower($h) : substr(preg_replace('/[^\w.:-]/', '', $u), 0, 60);
}

if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    $ham = file_get_contents('php://input', false, null, 0, 20000) ?: '';
    $j = json_decode($ham, true);
    $kayitlar = [];
    if (is_array($j)) {
        if (isset($j['csp-report'])) $kayitlar[] = $j['csp-report'];               // report-uri biçimi
        elseif (array_is_list($j)) foreach ($j as $r) if (($r['type'] ?? '') === 'csp-violation') $kayitlar[] = $r['body'] ?? []; // Reporting API
    }
    if ($kayitlar) {
        $fp = @fopen($DOSYA, 'c+');
        if ($fp && flock($fp, LOCK_EX)) {
            $v = json_decode(stream_get_contents($fp) ?: '{}', true) ?: [];
            foreach ($kayitlar as $r) {
                $yon = (string)($r['effective-directive'] ?? $r['effectiveDirective'] ?? $r['violated-directive'] ?? '?');
                $yon = preg_replace('/[^a-z-]/', '', strtolower(explode(' ', $yon)[0])) ?: '?';
                $kay = kv_alan((string)($r['blocked-uri'] ?? $r['blockedURL'] ?? ''));
                $sayfa = (string)parse_url((string)($r['document-uri'] ?? $r['documentURL'] ?? ''), PHP_URL_PATH);
                $sayfa = preg_match('#^/(\w\w/)?yer/#', $sayfa) ? preg_replace('#[^/]+$#', '*', $sayfa) : substr($sayfa, 0, 80);
                $k = $yon . ' | ' . $kay . ' | ' . $sayfa;
                if (!isset($v[$k]) && count($v) >= KV_CSP_EN_FAZLA) continue;
                $v[$k] = [($v[$k][0] ?? 0) + 1, date('Y-m-d')];
            }
            ftruncate($fp, 0); rewind($fp); fwrite($fp, json_encode($v, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES));
            flock($fp, LOCK_UN);
        }
        if ($fp) fclose($fp);
    }
    http_response_code(204); exit;
}

header('Content-Type: text/html; charset=utf-8');
header('X-Robots-Tag: noindex');
$key = (string)($CONFIG['SAYAC_RAPOR_ANAHTARI'] ?? ($CONFIG['ERISIM_RAPOR_ANAHTARI'] ?? ($CONFIG['REKLAM_RAPOR_ANAHTARI'] ?? '')));
$girilen = (string)($_POST['rapor'] ?? ($_GET['rapor'] ?? ''));
if (!kv_yetki($key, $girilen)) {
    if ($girilen !== '') http_response_code(403);
    echo '<!doctype html><meta charset="utf-8"><title>CSP raporu</title><form method="get" style="font:16px system-ui;padding:40px"><label>Rapor parolası <input type="password" name="rapor"></label> <button>Aç</button></form>';
    exit;
}
$v = is_file($DOSYA) ? (json_decode((string)file_get_contents($DOSYA), true) ?: []) : [];
if (isset($_GET['json'])) { header('Content-Type: application/json; charset=utf-8'); echo json_encode($v, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES); exit; }
uasort($v, fn($a, $b) => $b[0] <=> $a[0]);
$e = fn($s) => htmlspecialchars((string)$s, ENT_QUOTES);
echo '<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>CSP raporu</title><body style="font:14px system-ui;padding:20px"><h1 style="font-size:18px">CSP ihlalleri (yalnızca rapor; hiçbir şey engellenmedi)</h1><table border="1" cellpadding="4" style="border-collapse:collapse"><tr><th>Sayı</th><th>Son</th><th>Yönerge | kaynak | sayfa</th></tr>';
foreach ($v as $k => $s) echo '<tr><td>' . (int)$s[0] . '</td><td>' . $e($s[1]) . '</td><td>' . $e($k) . '</td></tr>';
echo '</table>';
