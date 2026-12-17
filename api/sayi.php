<?php
/** Kültür varlığı sayısı — tek kaynak: data.json. GET /api/sayi.php → {"n":1936,"muze":..,"oren":..,"il":..} */
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: public, max-age=600');
$f = __DIR__ . '/../data.json';
$c = sys_get_temp_dir() . '/kv_sayi2_' . md5($f) . '.json';
if (is_file($c) && filemtime($c) >= filemtime($f)) { readfile($c); exit; }
$d = json_decode(@file_get_contents($f), true);
if (!is_array($d)) { http_response_code(500); echo '{"n":null}'; exit; }
$m = 0; $o = 0; $il = [];
foreach ($d as $x) { if (($x['type'] ?? '') === 'Müze') $m++; if (($x['type'] ?? '') === 'Ören Yeri') $o++; if (($x['region'] ?? '') !== 'KKTC') $il[$x['city'] ?? ''] = 1; }
$j = json_encode(['n' => count($d), 'muze' => $m, 'oren' => $o, 'il' => count($il)]);
@file_put_contents($c, $j);
echo $j;
