<?php
/**
 * Türkçe seslendirme için okunuş metni (17 Ara 2026).
 * Ekranda görünen metin değişmez; yalnız sese gönderilen metinde sayılar, sıra sayıları,
 * MÖ/MS ve UNESCO gibi kısaltmalar yazıya çevrilir. Dosya adı ekran metninden üretildiği için
 * mevcut ses dosyaları etkilenmez; yalnız yeni üretilen sesler bu kurallarla okunur.
 */
declare(strict_types=1);

function tr_sayi(int $n): string {
    if ($n === 0) return 'sıfır';
    $b = ['', 'bir', 'iki', 'üç', 'dört', 'beş', 'altı', 'yedi', 'sekiz', 'dokuz'];
    $o = ['', 'on', 'yirmi', 'otuz', 'kırk', 'elli', 'altmış', 'yetmiş', 'seksen', 'doksan'];
    $uc = function (int $x) use ($b, $o): string {
        $y = intdiv($x, 100); $r = $x % 100; $s = [];
        if ($y) $s[] = ($y > 1 ? $b[$y] . ' ' : '') . 'yüz';
        if (intdiv($r, 10)) $s[] = $o[intdiv($r, 10)];
        if ($r % 10) $s[] = $b[$r % 10];
        return implode(' ', $s);
    };
    $parcalar = []; $adlar = ['', 'bin', 'milyon', 'milyar'];
    for ($i = 0; $n > 0 && $i < 4; $i++, $n = intdiv($n, 1000)) {
        $g = $n % 1000; if (!$g) continue;
        $parcalar[] = ($i === 1 && $g === 1) ? 'bin' : trim($uc($g) . ' ' . $adlar[$i]);
    }
    return implode(' ', array_reverse($parcalar));
}

function tr_sira(int $n): string {
    $s = tr_sayi($n);
    $son = mb_substr($s, -1);
    $ek = ['bir' => 'birinci', 'iki' => 'ikinci', 'üç' => 'üçüncü', 'dört' => 'dördüncü', 'beş' => 'beşinci', 'altı' => 'altıncı',
        'yedi' => 'yedinci', 'sekiz' => 'sekizinci', 'dokuz' => 'dokuzuncu', 'on' => 'onuncu', 'yirmi' => 'yirminci', 'otuz' => 'otuzuncu',
        'kırk' => 'kırkıncı', 'elli' => 'ellinci', 'altmış' => 'altmışıncı', 'yetmiş' => 'yetmişinci', 'seksen' => 'sekseninci',
        'doksan' => 'doksanıncı', 'yüz' => 'yüzüncü', 'bin' => 'bininci'];
    $p = explode(' ', $s); $l = array_pop($p);
    $p[] = $ek[$l] ?? $l . 'inci';
    return implode(' ', $p);
}

function tr_buyuk(string $s): string {
    $ilk = mb_substr($s, 0, 1);
    return ($ilk === 'i' ? 'İ' : mb_strtoupper($ilk)) . mb_substr($s, 1);
}

function tr_okunus(string $t): string {
    $roma = ['I' => 1, 'II' => 2, 'III' => 3, 'IV' => 4, 'V' => 5, 'VI' => 6, 'VII' => 7, 'VIII' => 8, 'IX' => 9, 'X' => 10,
        'XI' => 11, 'XII' => 12, 'XIII' => 13, 'XIV' => 14, 'XV' => 15, 'XVI' => 16, 'XVII' => 17, 'XVIII' => 18, 'XIX' => 19, 'XX' => 20];
    $M = "\x01";   // dönüştürülen sayının sonu (kesme işareti ve büyük harf için)
    $sayi = fn(int $n) => tr_sayi($n) . $M;
    $sira = fn(int $n) => tr_sira($n) . $M;
    // Roma rakamlı sıra: "I. Antiokhos", "XIV. yüzyıl"
    $t = preg_replace_callback('/\b(X{0,2}(?:IX|IV|V?I{0,3}))\.\s+(?=(\p{L}))/u', function ($m) use ($roma, $sira) {
        if (!isset($roma[$m[1]])) return $m[0];
        $s = $sira($roma[$m[1]]);
        return (preg_match('/\p{Lu}/u', $m[2]) ? tr_buyuk($s) : $s) . ' ';
    }, $t);
    // katman adları: Troya VI
    $t = preg_replace_callback('/\b(Troya|Troia|Truva)\s+(X{0,2}(?:IX|IV|V?I{0,3}))\b(?!\.)/u',
        fn($m) => isset($roma[$m[2]]) ? $m[1] . ' ' . $sayi($roma[$m[2]]) : $m[0], $t);
    $t = preg_replace('/\bMÖ\b/u', 'milattan önce', $t);
    $t = preg_replace('/\bMS\b/u', 'milattan sonra', $t);
    $t = preg_replace('/\bUNESCO\b/u', 'Unesko', $t);
    $t = preg_replace('/(\d)\s*km\b/u', '$1 kilometre', $t);
    $t = preg_replace('/\bkm\b/u', 'kilometre', $t);
    $t = preg_replace('/(\d)\s*m\b(?![²³])/u', '$1 metre', $t);
    // sıra aralığı: "11.–12. yüzyıl"
    $t = preg_replace_callback('/\b(\d{1,4})\.\s*[-–]\s*(\d{1,4})\./u', fn($m) => $sira((int)$m[1]) . ' ile ' . $sira((int)$m[2]), $t);
    // sıra sayısı: ardından küçük harfli sözcük gelen "sayı."
    $t = preg_replace_callback('/\b(\d{1,4})\.(?=\s+\p{Ll})/u', fn($m) => $sira((int)$m[1]), $t);
    // ondalık: 5,5
    $t = preg_replace_callback('/\b(\d+),(\d+)\b/u', fn($m) => tr_sayi((int)$m[1]) . ' virgül ' . $sayi((int)$m[2]), $t);
    // binlik ayırıcılı sayı: 11.500
    $t = preg_replace_callback('/\b\d{1,3}(?:\.\d{3})+\b/u', fn($m) => $sayi((int)str_replace('.', '', $m[0])), $t);
    // aralık: 3-4, 1932–1938
    $t = preg_replace_callback('/\b(\d+)\s*[-–]\s*(\d+)\b/u', fn($m) => tr_sayi((int)$m[1]) . ' ile ' . $sayi((int)$m[2]), $t);
    $t = preg_replace_callback('/\b\d{1,9}\b/u', fn($m) => $sayi((int)$m[0]), $t);
    // sayıdan sonraki kesme işareti: "1998'de" -> "doksan sekizde"
    $t = preg_replace("/\x01['’]/u", '', $t);
    $t = str_replace($M, '', $t);
    // cümle başında küçük harfle kalan sayı sözcükleri
    $t = preg_replace_callback('/(^|[.!?]\s+)(\p{Ll})/u', fn($m) => $m[1] . tr_buyuk($m[2]), $t);
    return $t;
}
