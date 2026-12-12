<?php
/**
 * Formlardan gelen yeni kayıtlar için site sahibine kısa e-posta bildirimi.
 * Alıcı: her zaman iletisim@kulturvarliklari.com.tr (kv_config.php > BILDIRIM_EPOSTA varsa ona da kopya)
 * Gönderen: BULTEN_GONDEREN (yoksa bulten@kulturvarliklari.com.tr)
 * Günde en fazla 60 bildirim (spam ya da saldırı durumunda posta kutusu dolmasın).
 * E-postada parola yer almaz; bağlantıya parolayı siz eklersiniz.
 */
declare(strict_types=1);
require_once __DIR__ . '/_posta.php';
function kv_bildir(array $CONFIG, string $konu, string $govde, string $replyTo = ''): void {
    // Tüm bildirimler her zaman iletisim@ adresine gider; ayarda başka bir adres varsa ona da kopya gider.
    $to = 'iletisim@kulturvarliklari.com.tr';
    $ek = (string)($CONFIG['BILDIRIM_EPOSTA'] ?? ($CONFIG['YONETICI_EPOSTA'] ?? ''));
    if ($ek !== '' && strcasecmp($ek, $to) !== 0 && filter_var($ek, FILTER_VALIDATE_EMAIL)) $to .= ', ' . $ek;
    $from = (string)($CONFIG['BULTEN_GONDEREN'] ?? 'bulten@kulturvarliklari.com.tr');
    $tmp = sys_get_temp_dir() . '/kv_rehber';
    if (!is_dir($tmp)) @mkdir($tmp, 0700, true);
    $cf = $tmp . '/bildirim_' . date('Ymd') . '.txt';
    $n = (int)@file_get_contents($cf);
    if ($n >= 60) return;
    @file_put_contents($cf, (string)($n + 1), LOCK_EX);
    $hd = "From: =?UTF-8?B?" . base64_encode('Kültür Varlıkları') . "?= <$from>\r\nContent-Type: text/plain; charset=UTF-8\r\nContent-Transfer-Encoding: 8bit";
    if ($replyTo !== '' && filter_var($replyTo, FILTER_VALIDATE_EMAIL)) $hd .= "\r\nReply-To: $replyTo";
    $govde .= "\n\n—\nBu e-posta kulturvarliklari.com.tr formlarından otomatik gönderildi. Listeyi açmak için bağlantının sonuna parolanızı ekleyin.";
    kv_posta($to, '=?UTF-8?B?' . base64_encode('[Kültür Varlıkları] ' . $konu) . '?=', $govde, $hd, $from);
}
