/* Taşın Dili — görsel tematik keşif (15 Ara 2026). Veri: sayfadaki #tasin-veri; görseller ve künyeler sitenin kendi kataloğundan.
   Pasaport yalnızca sayfa belleğinde tutulur: çerez, depolama, hesap veya konum kullanılmaz. */
(function(){
'use strict';
const D=JSON.parse(document.getElementById('tasin-veri').textContent);
const $=id=>document.getElementById(id),box=$('box'),pane=$('pane'),N=D.length;
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const img=(v,hd)=>'img/'+(hd?'hd/':'')+v.sid+'.jpg';
let trail=[0],seen=new Set([0]),now=0;
function show(i,push){if(push!==false)trail.push(i);now=i;seen.add(i);if(box.open)box.close();const v=D[i];
 $('photo').src=img(v);$('photo').alt=v.ad+' · '+v.il;$('city').textContent=v.il+'  /  '+v.zaman;$('name').textContent=v.ad;
 $('question').textContent=v.soru;$('story').textContent=v.metin;$('count').textContent=seen.size+' / '+N;
 $('step').textContent='Durak '+String(i+1).padStart(2,'0')+' / '+N;$('back').disabled=trail.length===1;$('detail').href='yer/'+v.slug+'.html';
 $('options').innerHTML=v.git.map((j,k)=>'<button class="choice" data-i="'+j+'"><img alt="" loading="lazy" src="'+img(D[j])+'"><span>'+esc(v.secenek[k])+'<em>'+esc(D[j].ad+' · '+D[j].il)+(seen.has(j)?' ✓':'')+'</em></span><i>→</i></button>').join('');
 if(push!==false) window.scrollTo(0,0);}
document.addEventListener('click',e=>{const b=e.target.closest('[data-i]');if(b)show(+b.dataset.i)});
function modal(t,h){$('heading').textContent=t;pane.innerHTML=h;box.showModal();box.scrollTop=0}
$('close').onclick=()=>box.close();
$('back').onclick=()=>{trail.pop();show(trail[trail.length-1],false)};
$('random').onclick=()=>{const a=D.map((_,j)=>j).filter(j=>!seen.has(j));show(a.length?a[Math.floor(Math.random()*a.length)]:(now+1+Math.floor(Math.random()*(N-1)))%N)};
function gallery(pass){const ids=pass?[...seen]:D.map((_,j)=>j);
 modal(pass?'Keşif pasaportum':'Tüm duraklar','<div class="line"><div style="width:'+Math.round(seen.size*100/N)+'%"></div></div><p>'+
 (pass?(seen.size===N?'On durağın hepsini keşfettiniz.':'Bu oturumda '+seen.size+' farklı yapı keşfettiniz.')+' Sayfayı kapatmadan önce pasaportunuzu yazdırabilirsiniz.':'Bir fotoğrafa dokunarak keşfe başlayın.')+
 '</p><div class="grid">'+ids.map(j=>'<button data-i="'+j+'"><img alt="" loading="lazy" src="'+img(D[j])+'"><small>'+esc(D[j].il)+(seen.has(j)?' ✓':'')+'</small>'+esc(D[j].ad)+'</button>').join('')+'</div>'+
 (pass?'<div class="tools row"><button class="pass" id="print">Yazdır / PDF kaydet</button><button id="fresh">Yeni keşif başlat</button></div>':''));
 if(pass){$('print').onclick=()=>window.print();$('fresh').onclick=()=>{trail=[0];seen.clear();show(0,false)}}}
$('passport').onclick=()=>gallery(true);$('all').onclick=()=>gallery(false);
function lic(l){const m=/CC (BY(?:-SA)?) ([\d.]+)/.exec(l);return m?'https://creativecommons.org/licenses/'+m[1].toLowerCase()+'/'+m[2]+'/':''}
function source(v){const f=v.foto,u=lic(f.lisans);return '<p><a href="yer/'+v.slug+'.html">'+esc(v.ad)+'</a> · <a href="'+esc(f.kaynak)+'" target="_blank" rel="noopener">'+esc(f.yazar)+'</a> · '+(u?'<a href="'+u+'" target="_blank" rel="noopener">'+esc(f.lisans)+'</a>':esc(f.lisans))+'</p>'}
$('zoom').onclick=()=>modal(D[now].ad,'<img alt="'+esc(D[now].ad)+'" class="big" src="'+img(D[now],true)+'">'+source(D[now]));
$('credits').onclick=()=>modal('Fotoğraflar ve kaynaklar','<p>Metinler Kültür Varlıkları yer rehberlerinden uyarlandı. Fotoğraflar Wikimedia Commons’tan, yazar ve lisans bilgileriyle gösteriliyor. Kartlarda kadraj ekran boyutuna göre değişir.</p>'+D.map(source).join(''));
const h=decodeURIComponent(location.hash.slice(1)),hi=D.findIndex(v=>v.sid===h);
if(hi>0){trail=[hi];seen=new Set([hi]);show(hi,false)}else show(0,false);
})();
