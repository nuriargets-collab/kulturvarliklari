<?php
/**
 * kulturvarliklari.com.tr — sesli anlatımların podcast akışı (RSS 2.0 + iTunes etiketleri)
 *  GET /api/podcast.php  → ses/tr/ altındaki üretilmiş MP3'lerden bölüm listesi.
 *  Yeni sesler üretildikçe akışa kendiliğinden eklenir. Çıktı 1 saat önbellekte tutulur.
 *  Spotify, Apple Podcasts, YouTube Music vb. bu adresi bir kez kaydeder, sonra kendileri izler.
 */
declare(strict_types=1);
header('X-Content-Type-Options: nosniff');

$SITE = 'https://kulturvarliklari.com.tr';
$root = dirname(__DIR__);
$cacheDir = dirname(__DIR__, 2) . '/kv_cache';
if (!is_dir($cacheDir)) $cacheDir = __DIR__ . '/cache';
$cache = $cacheDir . '/podcast-tr.xml';

header('Content-Type: application/rss+xml; charset=utf-8');
header('Cache-Control: public, max-age=3600');
if (is_file($cache) && filemtime($cache) > time() - 3600 && !isset($_GET['yenile'])) { readfile($cache); exit; }

function x(string $s): string { return htmlspecialchars($s, ENT_XML1 | ENT_QUOTES, 'UTF-8'); }

$places = [];
foreach (json_decode((string)@file_get_contents($root . '/data.json'), true) ?: [] as $p) {
    if (!empty($p['sid'])) $places[$p['sid']] = $p;
}
$texts = json_decode((string)@file_get_contents(__DIR__ . '/texts.json'), true) ?: [];

$files = glob($root . '/ses/tr/*.mp3') ?: [];
$items = [];
foreach ($files as $f) {
    if (!preg_match('/^([A-Z0-9]+)-([0-9a-f]{8})\.mp3$/', basename($f), $m)) continue;
    $p = $places[$m[1]] ?? null;
    if (!$p) continue;
    $items[] = [$f, $m[1], $p, (int)filemtime($f)];
}
usort($items, fn($a, $b) => $b[3] <=> $a[3]);
$items = array_slice($items, 0, 500);

$o = '<?xml version="1.0" encoding="UTF-8"?>' . "\n";
$o .= '<rss version="2.0" xmlns:itunes="http://www.itunes.com/dtds/podcast-1.0.dtd" xmlns:atom="http://www.w3.org/2005/Atom" xmlns:content="http://purl.org/rss/1.0/modules/content/">' . "\n<channel>\n";
$o .= '<title>Kültür Varlıkları – Sesli Gezi Rehberi</title>' . "\n";
$o .= '<link>' . $SITE . '/</link>' . "\n";
$o .= '<atom:link href="' . $SITE . '/api/podcast.php" rel="self" type="application/rss+xml"/>' . "\n";
$o .= '<language>tr</language>' . "\n";
$desc = "Türkiye'nin ve Kuzey Kıbrıs'ın müzeleri, antik kentleri ve tarihi yapıları için kısa sesli anlatımlar. Her bölüm bir yeri tanıtır; gezmeden önce ya da gezerken dinleyin. Ayrıntılar, harita ve fotoğraflar: kulturvarliklari.com.tr";
$o .= '<description>' . x($desc) . '</description>' . "\n";
$o .= '<itunes:summary>' . x($desc) . '</itunes:summary>' . "\n";
$o .= '<itunes:author>Kültür Varlıkları</itunes:author>' . "\n";
$o .= '<itunes:owner><itunes:name>Kültür Varlıkları</itunes:name><itunes:email>iletisim@kulturvarliklari.com.tr</itunes:email></itunes:owner>' . "\n";
$o .= '<itunes:image href="' . $SITE . '/podcast-kapak.jpg"/>' . "\n";
$o .= '<image><url>' . $SITE . '/podcast-kapak.jpg</url><title>Kültür Varlıkları – Sesli Gezi Rehberi</title><link>' . $SITE . '/</link></image>' . "\n";
$o .= '<itunes:category text="Society &amp; Culture"><itunes:category text="Places &amp; Travel"/></itunes:category>' . "\n";
$o .= '<itunes:category text="History"/>' . "\n";
$o .= '<itunes:explicit>false</itunes:explicit>' . "\n";
$o .= '<itunes:type>episodic</itunes:type>' . "\n";
$o .= '<copyright>© Kültür Varlıkları</copyright>' . "\n";
if ($items) $o .= '<lastBuildDate>' . date(DATE_RSS, $items[0][3]) . '</lastBuildDate>' . "\n";

foreach ($items as [$f, $sid, $p, $t]) {
    $name = (string)($p['name'] ?? $sid);
    $city = (string)($p['city'] ?? '');
    $title = $city !== '' && stripos($name, $city) === false ? "$name ($city)" : $name;
    $page = $SITE . '/yer/' . rawurlencode((string)($p['slug'] ?? '')) . '.html';
    $tx = (string)($texts[$sid]['tr'] ?? '');
    $tx = preg_replace('/\s+/u', ' ', trim($tx));
    if (mb_strlen($tx) > 600) $tx = rtrim(mb_substr($tx, 0, 600)) . '…';
    $d = $tx . "\n\nAyrıntılar, harita ve ziyaret bilgileri: " . $page;
    $url = $SITE . '/ses/tr/' . basename($f);
    $o .= "<item>\n";
    $o .= '<title>' . x($title) . '</title>' . "\n";
    $o .= '<description>' . x($d) . '</description>' . "\n";
    $o .= '<itunes:summary>' . x($d) . '</itunes:summary>' . "\n";
    $o .= '<link>' . x($page) . '</link>' . "\n";
    $o .= '<guid isPermaLink="false">kv-' . x($sid) . '-tr</guid>' . "\n";
    $o .= '<pubDate>' . date(DATE_RSS, $t) . '</pubDate>' . "\n";
    $o .= '<enclosure url="' . x($url) . '" length="' . (int)filesize($f) . '" type="audio/mpeg"/>' . "\n";
    if (!empty($p['img'])) $o .= '<itunes:image href="' . x($SITE . '/' . ltrim((string)$p['img'], '/')) . '"/>' . "\n";
    $o .= '<itunes:explicit>false</itunes:explicit>' . "\n";
    $o .= '<itunes:episodeType>full</itunes:episodeType>' . "\n";
    $o .= "</item>\n";
}
$o .= "</channel>\n</rss>\n";
@file_put_contents($cache, $o, LOCK_EX);
echo $o;
