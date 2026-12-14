/* data-kvsay öğelerini api/sayi.php'deki güncel kültür varlığı sayısıyla doldurur (tek kaynak: data.json) */
(function(){var e=document.querySelectorAll('[data-kvsay]');if(!e.length||!window.fetch)return;
fetch('/api/sayi.php').then(function(r){return r.json()}).then(function(j){if(!j||!j.n)return;
var L=(document.documentElement.lang||'tr').slice(0,2),s;
if(L==='tr'||L==='de')s=String(j.n).replace(/\B(?=(\d{3})+(?!\d))/g,'.');else if(L==='es'&&j.n<1e4)s=String(j.n);else s=String(j.n).replace(/\B(?=(\d{3})+(?!\d))/g,',');
[].forEach.call(e,function(x){x.textContent=s})}).catch(function(){})})();
