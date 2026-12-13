<?php
/**
 * Ortak e-posta gönderimi. Hosting PHP mail() işlevini kapattığı için, kv_config.php'de SMTP ayarları
 * varsa e-posta bir e-posta hesabı üzerinden (SMTP) gönderilir; yoksa mail() denenir.
 *
 * kv_config.php'ye eklenecek satırlar (değerleri yalnızca sunucudaki dosyaya yazın):
 *   'SMTP_HOST' => 'mail.kulturvarliklari.com.tr',   // cPanel > E-posta Hesapları > Bağlan cihazlar bölümünde yazar
 *   'SMTP_PORT' => 465,                               // 465 (SSL) ya da 587 (STARTTLS)
 *   'SMTP_USER' => 'bulten@kulturvarliklari.com.tr',
 *   'SMTP_PASS' => '...',
 * Gönderen adresi SMTP_USER olur. Hata olursa nedeni $GLOBALS['kv_posta_hata']'ya yazılır.
 */
declare(strict_types=1);

function kv_posta_config(): array {
    static $C = null;
    if ($C !== null) return $C;
    $C = [];
    foreach ([dirname(__DIR__, 2) . '/kv_config.php', __DIR__ . '/config.php'] as $f) {
        if (is_file($f)) { $c = include $f; if (is_array($c)) { $C = $c; break; } }
    }
    // GitHub'daki SMTP_PASS gizli ayarından "SMTP ayarını sunucuya yaz" iş akışıyla oluşturulan dosya
    $s = dirname(__DIR__, 2) . '/kv_smtp.php';
    if (is_file($s)) { $c = include $s; if (is_array($c)) $C = array_merge($C, array_filter($c, fn($v) => $v !== '' && $v !== null)); }
    $C += ['SMTP_HOST' => 'mail.kulturvarliklari.com.tr', 'SMTP_PORT' => 465, 'SMTP_USER' => 'bulten@kulturvarliklari.com.tr'];
    return $C;
}

/** $headers: "Ad: değer" satırları (\r\n ile). Konu zaten kodlanmış olabilir. */
function kv_posta(string $to, string $subject, string $body, string $headers = '', string $from = ''): bool {
    $C = kv_posta_config();
    $host = (string)($C['SMTP_HOST'] ?? '');
    if ($host === '' || (string)($C['SMTP_PASS'] ?? '') === '') {
        if (!function_exists('mail') || stripos((string)ini_get('disable_functions'), 'mail') !== false) { $GLOBALS['kv_posta_hata'] = 'kapali'; return false; }
        $ok = $from !== '' ? @mail($to, $subject, $body, $headers, '-f' . $from) : @mail($to, $subject, $body, $headers);
        if (!$ok) $GLOBALS['kv_posta_hata'] = 'gonderilemedi';
        return $ok;
    }
    $ok = true;
    foreach (array_filter(array_map('trim', explode(',', $to))) as $t) $ok = kv_smtp($C, $t, $subject, $body, $headers) && $ok;
    return $ok;
}

function kv_smtp(array $C, string $to, string $subject, string $body, string $headers): bool {
    $host = (string)$C['SMTP_HOST']; $port = (int)($C['SMTP_PORT'] ?? 465);
    $user = (string)($C['SMTP_USER'] ?? ''); $pass = (string)$C['SMTP_PASS'];
    $from = $user;
    $guv = (string)($C['SMTP_SECURE'] ?? ($port === 465 ? 'ssl' : 'tls'));   // ssl | tls | yok
    $hata = function (string $n) { $GLOBALS['kv_posta_hata'] = $n; return false; };
    $ctx = stream_context_create(['ssl' => ['verify_peer' => true, 'verify_peer_name' => true, 'SNI_enabled' => true, 'peer_name' => $host]]);
    $s = @stream_socket_client(($guv === 'ssl' ? 'ssl://' : 'tcp://') . $host . ':' . $port, $en, $es, 20, STREAM_CLIENT_CONNECT, $ctx);
    if (!$s) return $hata('smtp_baglanti');
    stream_set_timeout($s, 20);
    $oku = function () use ($s): string { $r = ''; while (($l = fgets($s, 1024)) !== false) { $r .= $l; if (strlen($l) < 4 || $l[3] === ' ') break; } return $r; };
    $yaz = function (string $c) use ($s, $oku): string { fwrite($s, $c . "\r\n"); return $oku(); };
    $kod = fn(string $r): int => (int)substr($r, 0, 3);
    if ($kod($oku()) !== 220) { fclose($s); return $hata('smtp_karsilama'); }
    $ad = 'kulturvarliklari.com.tr';
    if ($kod($yaz('EHLO ' . $ad)) !== 250) { fclose($s); return $hata('smtp_ehlo'); }
    if ($guv === 'tls') {
        if ($kod($yaz('STARTTLS')) !== 220 || !@stream_socket_enable_crypto($s, true, STREAM_CRYPTO_METHOD_TLS_CLIENT)) { fclose($s); return $hata('smtp_tls'); }
        $yaz('EHLO ' . $ad);
    }
    if ($kod($yaz('AUTH LOGIN')) !== 334 || $kod($yaz(base64_encode($user))) !== 334 || $kod($yaz(base64_encode($pass))) !== 235) { $yaz('QUIT'); fclose($s); return $hata('smtp_giris'); }
    if ($kod($yaz('MAIL FROM:<' . $from . '>')) !== 250 || !in_array($kod($yaz('RCPT TO:<' . $to . '>')), [250, 251], true)) { $yaz('QUIT'); fclose($s); return $hata('smtp_alici'); }
    if ($kod($yaz('DATA')) !== 354) { $yaz('QUIT'); fclose($s); return $hata('smtp_data'); }
    // Başlıklar: From'u hesap adresine çevir (sunucular başka göndereni reddedebilir), To/Subject/Date/Message-ID ekle
    $hd = preg_replace('/^From:.*$/mi', '', $headers);
    $hd = trim(preg_replace("/(\r?\n)+/", "\r\n", (string)$hd));
    $msg = 'From: =?UTF-8?B?' . base64_encode('Kültür Varlıkları') . '?= <' . $from . ">\r\n"
         . 'To: <' . $to . ">\r\n" . 'Subject: ' . $subject . "\r\n" . 'Date: ' . date('r') . "\r\n"
         . 'Message-ID: <' . bin2hex(random_bytes(12)) . '@' . $ad . ">\r\n"
         . ($hd !== '' ? $hd . "\r\n" : '') . (stripos($hd, 'MIME-Version') === false ? "MIME-Version: 1.0\r\n" : '')
         . (stripos($hd, 'Content-Type') === false ? "Content-Type: text/plain; charset=UTF-8\r\nContent-Transfer-Encoding: 8bit\r\n" : '')
         . "\r\n" . preg_replace('/^\./m', '..', str_replace(["\r\n", "\r"], "\n", $body));
    $msg = str_replace("\n", "\r\n", str_replace("\r\n", "\n", $msg));
    fwrite($s, $msg . "\r\n.\r\n");
    $ok = $kod($oku()) === 250;
    $yaz('QUIT'); fclose($s);
    return $ok ?: $hata('smtp_gonderim');
}
