<?php
/**
 * Yönetim oturumu (R17). /api/yonetim.php'den parola formuyla giriş yapılınca açılır.
 * Oturum açıksa yönetim sayfaları (notlar, düzeltmeler, fotoğraflar, tur ilanları, sayaç, reklam, bülten listesi)
 * adres satırında parola olmadan açılır; parola bağlantıları da eskisi gibi çalışmaya devam eder.
 * Çerez: yalnızca /api/ yolunda, HTTPS, HttpOnly, SameSite=Strict (başka sitelerden gelen isteklerde gönderilmez).
 */
declare(strict_types=1);
const KV_OTURUM_AD = 'KVYON';
const KV_OTURUM_SURE = 4 * 3600;  // 4 saat hareketsizlikte oturum kapanır

function kv_oturum_baslat(): void {
    if (session_status() === PHP_SESSION_ACTIVE) return;
    session_name(KV_OTURUM_AD);
    session_set_cookie_params(['lifetime' => 0, 'path' => '/api/', 'secure' => true, 'httponly' => true, 'samesite' => 'Strict']);
    @session_start();
}
function kv_yonetici(): bool {
    if (!isset($_COOKIE[KV_OTURUM_AD])) return false;
    kv_oturum_baslat();
    if (empty($_SESSION['kvy']) || (time() - (int)($_SESSION['son'] ?? 0)) > KV_OTURUM_SURE) return false;
    $_SESSION['son'] = time();
    return true;
}
/** Parola doğruysa ya da yönetim oturumu açıksa true. */
function kv_yetki(string $key, $girilen): bool {
    if ($key !== '' && hash_equals($key, (string)$girilen)) return true;
    return kv_yonetici();
}
