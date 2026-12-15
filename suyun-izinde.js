/* Suyun İzinde — Taşın Dili'nin dört haftalık serisi (15 Ara 2026).
   Bölümler her pazartesi 00.00'da (İstanbul) açılır. Damgalar yalnız bu tarayıcıda (localStorage) tutulur;
   depolama kapalıysa oturum belleğinde çalışır. Ölçüm: kimlik taşımayan, tek seferlik toplu sayaçlar (api/sayac.php).
   ?onizleme ile tüm bölümler açılır ve sayaç gönderilmez. */
(function(){
'use strict';
const V=JSON.parse(document.getElementById('su-veri').textContent),B=V.bolumler,N=B.length;
const $=id=>document.getElementById(id);
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const PRE=/[?&]onizleme\b/.test(location.search);
const T=b=>Date.parse(b.acilis),END=Date.parse(V.bitis);
const isOpen=j=>PRE||Date.now()>=T(B[j]);
const day=j=>new Date(T(B[j])+1).toLocaleDateString('tr-TR',{day:'numeric',month:'long',weekday:'long',timeZone:'Europe/Istanbul'});
const KEY='kv_'+V.seri+(PRE?'_onizleme':'');
let S={m:{},f:{},oy:''},stored=true;
try{const r=JSON.parse(localStorage.getItem(KEY)||'null');if(r&&typeof r==='object'&&r.m)S={m:r.m||{},f:r.f||{},oy:r.oy||''}}catch(e){stored=false}
function save(){try{localStorage.setItem(KEY,JSON.stringify(S));stored=true}catch(e){stored=false}}
const has=j=>S.m[j]!=null,count=()=>B.filter((_,j)=>has(j)).length;

/* ---- toplu sayaç (kimliksiz; her olay bu tarayıcıdan en fazla bir kez) ---- */
let K='';try{K=sessionStorage.getItem('kv_o')||'';if(!K){K=Math.random().toString(36).slice(2)+Date.now().toString(36);sessionStorage.setItem('kv_o',K)}}catch(e){K=Math.random().toString(36).slice(2)}
function beacon(o){if(PRE||!navigator.sendBeacon||/^(localhost|127\.)/.test(location.hostname))return;o.k=K;o.p=location.pathname;
 try{navigator.sendBeacon('api/sayac.php',new Blob([JSON.stringify(o)],{type:'application/json'}))}catch(e){}}
function once(e,sid){if(!stored||S.f[e+(sid||'')])return;S.f[e+(sid||'')]=1;save();if(stored)beacon({t:'ev',e:e,s:sid||''})}
beacon({t:'pv',l:'tr',r:(()=>{try{return document.referrer?new URL(document.referrer).hostname:''}catch(e){return ''}})(),m:/Mobi|Android|iPhone|iPad/i.test(navigator.userAgent)?1:0});

let i=0;
function start(){const h=/^#b([1-9])$/.exec(location.hash);if(h&&+h[1]<=N&&isOpen(+h[1]-1))return +h[1]-1;
 const a=B.findIndex((_,j)=>isOpen(j)&&!has(j));if(a>=0)return a;let l=0;B.forEach((_,j)=>{if(isOpen(j))l=j});return l}
function nextOpen(){return B.findIndex((_,j)=>isOpen(j)&&!has(j))}

function show(n,focus){i=n;const b=B[i],open=isOpen(i);
 $('main').className=open?'':'lock';
 $('photo').src=b.foto||('img/'+b.sid+'.jpg');$('photo').alt=open?b.alt:'';
 $('caption').innerHTML='<small>'+esc(b.il)+' · '+(i+1)+'. hafta</small>'+(open?esc(b.ad):'Kilitli bölüm');
 $('nav').innerHTML=B.map((v,j)=>'<button data-b="'+j+'" aria-current="'+(j===i)+'" aria-label="'+(j+1)+'. bölüm, '+esc(v.etiket)+(has(j)?', damga alındı':isOpen(j)?'':', '+day(j)+' açılıyor')+'"><span aria-hidden="true">'+(has(j)?'✓':isOpen(j)?j+1:'🔒')+'</span><span style="border:0;width:auto;height:auto;display:block">'+esc(v.etiket)+'<em>'+(isOpen(j)?esc(v.il):esc(day(j).replace(/ \S+$/,'')))+'</em></span></button>').join('');
 $('count').textContent=count()+' / '+N;
 $('state').textContent=PRE?'Ön izleme: tüm bölümler açık, sayaç kapalı.':stored?'Damgalar yalnızca bu tarayıcıda tutulur.':'Tarayıcı depolaması kapalı: damgalar sayfayı kapatınca silinir.';
 const P=$('panel');let h='<div class="cap red">'+esc(b.etiket)+' · '+esc(b.il)+(open?' · '+esc(b.donem):'')+'</div>';
 if(!open){h+='<h2>Bu bölüm '+esc(day(i))+' açılıyor.</h2><p>Saat 00.00’dan (İstanbul) itibaren buradan yanıtlayabilirsiniz. '+(i>0&&isOpen(i-1)&&!has(i-1)?'O zamana kadar önceki bölümü tamamlayın.':'Sayfayı yer imlerine ekleyip pazartesi yeniden uğrayın.')+'</p>'+(i>0&&isOpen(i-1)?'<button class="next" data-b="'+(i-1)+'">← Önceki bölüm</button>':'')}
 else if(!has(i)){h+='<h2>'+esc(b.soru)+'</h2><p id="hint" class="hint" role="status"></p>'+b.secenek.map((x,j)=>'<button class="answer" data-a="'+j+'"><span class="small" aria-hidden="true">'+(j+1)+' · </span>'+esc(x)+'</button>').join('')+'<p class="small">Klavyede 1, 2 veya 3 tuşuyla da yanıtlayabilirsiniz.</p>'}
 else{const nx=nextOpen(),lockedNext=i+1<N&&!isOpen(i+1);
  h+='<h2>'+esc(b.soru)+'</h2><div class="note"><b>✓ '+esc(b.etiket)+' damgası · '+esc(b.secenek[b.dogru])+'</b><br>'+esc(b.aciklama)+'</div>'+
   '<a class="link" data-rehber="'+b.sid+'" href="yer/'+b.slug+'.html">'+esc(b.ad)+' rehberine git →</a>'+
   (nx>=0?'<button class="next" data-b="'+nx+'">'+(nx===i+1?'Sonraki bölüm →':'Kaçırdığınız bölüme geçin →')+'</button>':
    lockedNext?'<p><b>'+esc(b.kanca)+'</b><br>'+(i+2)+'. bölüm '+esc(day(i+1))+' açılıyor.</p>':(count()<N?'':'<p>Dört damga tamamlandı. Hatıra kartınız aşağıda.</p>'))}
 P.innerHTML=h;
 $('share').hidden=!open;
 renderDone();
 if(focus){const f=P.querySelector('h2');if(f){f.tabIndex=-1;f.focus({preventScroll:false})}}
}
function renderDone(){const d=$('done'),all=count()===N;d.hidden=!all;if(!all){$('card').innerHTML='';return}
 d.innerHTML='<div class="cap red">Seri tamamlandı</div><h2>Suyun İzinde · '+N+' / '+N+'</h2><p>'+B.map(v=>'✓ '+esc(v.ad)).join(' · ')+'</p><button class="pill" id="print">Hatıra kartını yazdır / PDF kaydet</button>'+
  (S.oy?'<p>Gelecek seri için oyunuz alındı: <b>'+esc((V.oylama.find(o=>o[0]===S.oy)||['',''])[1])+'</b>. Teşekkürler!</p><p class="small">Site ücretsizdir ve öyle kalacak. İsterseniz <a href="destek.html">destek olabilirsiniz</a>; damga, kart ve arşiv herkese açık kalır.</p>':
   '<p>Gelecek ay hangi seriyi açalım?</p><div class="vote">'+V.oylama.map(o=>'<button class="pill" data-oy="'+o[0]+'">'+esc(o[1])+'</button>').join('')+'</div>');
 $('card').innerHTML='<div class="cap">Kültür Varlıkları · Taşın Dili</div><h1>Suyun İzinde</h1><p>Dört haftalık keşif serisi tamamlandı.</p><ul>'+B.map((v,j)=>'<li>✓ '+esc(v.ad)+'<small>'+esc(v.il)+' · '+esc(v.etiket)+' damgası · '+new Date(S.m[j]).toLocaleDateString('tr-TR',{timeZone:'Europe/Istanbul'})+'</small></li>').join('')+'</ul><p class="small">kulturvarliklari.com.tr/suyun-izinde.html · Dijital damgalar bir yeri gezdiğinizi göstermez.</p>';
 $('print').onclick=()=>{once('sukart');window.print()};
}
function answer(j){const b=B[i];if(has(i)||!isOpen(i))return;if(i===0)once('subasla');
 if(j!==b.dogru){const x=document.querySelector('[data-a="'+j+'"]');if(x){x.disabled=true;x.style.textDecoration='line-through';x.style.opacity='.55'}$('hint').textContent='Olmadı. İpucu: '+b.ipucu;return}
 const now=Date.now();S.m[i]=now;save();
 once('subolum',b.sid);
 if(i===0&&N>1&&now<T(B[1]))once('suilk');
 if(i===1&&has(0)&&S.m[0]<T(B[1])&&now>=T(B[1])&&(N<3||now<T(B[2])))once('sudonus');
 if(count()===N){once('sutam');if(has(0)&&S.m[0]<T(B[1])&&now<END)once('sutamilk')}
 show(i,true)}
document.addEventListener('click',e=>{const t=e.target.closest('[data-b],[data-a],[data-oy],[data-rehber]');if(!t)return;
 if(t.dataset.a!=null)answer(+t.dataset.a);
 else if(t.dataset.b!=null){show(+t.dataset.b,true);history.replaceState(null,'','#b'+(+t.dataset.b+1)+(PRE?'':''));window.scrollTo({top:$('nav').offsetTop-10,behavior:'smooth'})}
 else if(t.dataset.oy){S.oy=t.dataset.oy;save();once('suoy'+t.dataset.oy);renderDone()}
 else if(t.dataset.rehber)once('surehber',t.dataset.rehber)});
document.addEventListener('keydown',e=>{if(e.altKey||e.ctrlKey||e.metaKey||/INPUT|TEXTAREA|SELECT/.test((e.target.tagName||'')))return;const n=+e.key;if(n>=1&&n<=3&&document.querySelector('[data-a="'+(n-1)+'"]:not(:disabled)')){e.preventDefault();answer(n-1)}});
$('reset').onclick=()=>{if(!count()&&!S.oy)return;if(confirm('Bu serideki damgalarınız silinsin mi? Sitedeki diğer kayıtlarınız (Listem, gezdiklerim) etkilenmez.')){try{localStorage.removeItem(KEY)}catch(e){}S={m:{},f:S.f,oy:''};save();show(start())}};
$('share').onclick=async()=>{const u=location.origin+location.pathname+'#b'+(i+1),txt='Suyun İzinde · '+B[i].soru;
 try{if(navigator.share){await navigator.share({title:'Suyun İzinde',text:txt,url:u});return}await navigator.clipboard.writeText(u);$('share').textContent='Bağlantı kopyalandı ✓';setTimeout(()=>{$('share').textContent='Bu soruyu bir arkadaşa gönder ↗'},2500)}catch(e){}};
function lic(l){const m=/CC (BY(?:-SA)?) ([\d.]+)/.exec(l);return m?'https://creativecommons.org/licenses/'+m[1].toLowerCase()+'/'+m[2]+'/':''}
$('refs').innerHTML=B.map(v=>{const k=v.kunye,u=lic(k.lisans);return '<p><a href="yer/'+v.slug+'.html">'+esc(v.ad)+'</a> · fotoğraf: <a href="'+esc(k.kaynak)+'" target="_blank" rel="noopener">'+esc(k.yazar)+'</a> · '+(u?'<a href="'+u+'" target="_blank" rel="noopener">'+esc(k.lisans)+'</a>':esc(k.lisans))+(k.degisiklik?' · '+esc(k.degisiklik):'')+'</p>'}).join('');
window.addEventListener('hashchange',()=>{const h=/^#b([1-9])$/.exec(location.hash);if(h&&+h[1]<=N)show(+h[1]-1,true)});
show(start());
})();
