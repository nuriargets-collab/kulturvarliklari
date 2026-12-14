<?php
/**
 * Ziyaretçinin gerçek IP adresi. Site Cloudflare arkasındayken sunucu yalnızca Cloudflare'in
 * adresini görür; bu durumda Cloudflare'in eklediği CF-Connecting-IP başlığı kullanılır.
 * Başlığa yalnızca istek gerçekten Cloudflare adreslerinden geldiyse güvenilir (taklit edilemez).
 */
declare(strict_types=1);
function kv_client_ip(): string {
    $remote = $_SERVER['REMOTE_ADDR'] ?? '0';
    $cf = $_SERVER['HTTP_CF_CONNECTING_IP'] ?? '';
    if ($cf === '' || !filter_var($cf, FILTER_VALIDATE_IP)) return $remote;
    static $ranges = [
        '173.245.48.0/20', '103.21.244.0/22', '103.22.200.0/22', '103.31.4.0/22', '141.101.64.0/18',
        '108.162.192.0/18', '190.93.240.0/20', '188.114.96.0/20', '197.234.240.0/22', '198.41.128.0/17',
        '162.158.0.0/15', '104.16.0.0/13', '104.24.0.0/14', '172.64.0.0/13', '131.0.72.0/22',
        '2400:cb00::/32', '2606:4700::/32', '2803:f800::/32', '2405:b500::/32', '2405:8100::/32',
        '2a06:98c0::/29', '2c0f:f248::/32',
    ];
    $bin = @inet_pton($remote);
    if ($bin === false) return $remote;
    foreach ($ranges as $r) {
        [$net, $bits] = explode('/', $r);
        $nb = @inet_pton($net);
        if ($nb === false || strlen($nb) !== strlen($bin)) continue;
        $bits = (int)$bits; $bytes = intdiv($bits, 8); $rem = $bits % 8;
        if (substr($bin, 0, $bytes) !== substr($nb, 0, $bytes)) continue;
        if ($rem && ((ord($bin[$bytes]) ^ ord($nb[$bytes])) & (0xFF << (8 - $rem)) & 0xFF)) continue;
        return $cf;
    }
    return $remote;
}

/**
 * Geçici hız sınırı dosyalarını temizler (KVKK: IP özetleri en fazla 1 saat tutulur).
 * Ziyaretçi başına dosyalar (ip_, not_, dz_, acc_, tr_, tts_, yon_) son yazımdan 1 saat, fotoğraf sınırı (ft_) 24 saat sonra,
 * günlük sayaçlar (*day_*, bildirim_*) 2 gün sonra silinir. Her ~20 istekte bir çalışır.
 */
function kv_gecici_temizle(bool $zorla = false): int {
    if (!$zorla && mt_rand(1, 20) !== 1) return 0;
    $dir = sys_get_temp_dir() . '/kv_rehber';
    if (!is_dir($dir)) return 0;
    $n = 0; $now = time();
    foreach (glob($dir . '/*') ?: [] as $f) {
        if (!is_file($f)) continue;
        $b = basename($f);
        $sure = preg_match('/^ft_[0-9a-f]{64}\.json$/', $b) ? 86400
              : (preg_match('/^(ip|not|dz|acc|tr|tts|yon)_[0-9a-f]{64}\.json$/', $b) ? 3600
              : (preg_match('/(day_|bildirim_)\d{8}\.txt$/', $b) ? 2 * 86400 : 0));
        if ($sure && @filemtime($f) < $now - $sure && @unlink($f)) $n++;
    }
    return $n;
}
kv_gecici_temizle();
