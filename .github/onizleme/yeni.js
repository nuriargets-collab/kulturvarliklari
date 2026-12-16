(function(){
'use strict';
var $=function(id){return document.getElementById(id)};
var q=$('q'),info=$('info');
function git(){if(info)info.scrollIntoView({behavior:'smooth',block:'start'});}
function tumBolge(){var a=document.querySelector('#regionFilter .chip[data-v="Tümü"]');if(a&&!a.classList.contains('on'))a.click();}
function ara(t){if(!q)return;tumBolge();q.value=t;q.dispatchEvent(new Event('input'));git();}
var hs=$('heroSearch');if(hs)hs.addEventListener('submit',function(ev){ev.preventDefault();ara($('heroQ').value.trim());});
var hn=$('heroNear');if(hn)hn.addEventListener('click',function(){var b=$('nearBtn');if(b)b.click();git();});
document.addEventListener('click',function(ev){
  var b=ev.target.closest('[data-nq],[data-ntype],[data-nreg]');if(!b)return;
  if(b.dataset.nq!=null){ara(b.dataset.nq);return;}
  if(b.dataset.ntype){var c=[].slice.call(document.querySelectorAll('#typeFilter .chip')).find(function(x){return x.dataset.v===b.dataset.ntype;});if(c&&!c.classList.contains('on'))c.click();git();return;}
  if(b.dataset.nreg){var r=document.querySelector('#regionFilter .chip[data-v="'+b.dataset.nreg+'"]');if(r&&!r.classList.contains('on'))r.click();git();}
});
/* Liste ilk açılışta iki sıra; arama, filtre ya da "Daha fazla göster" ile tamamı */
var ana=$('icerik');function ac(){if(ana)ana.classList.add('acik');}
['q'].forEach(function(id){var x=$(id);if(x)x.addEventListener('input',ac);});
var fl=$('filters');if(fl)fl.addEventListener('click',function(ev){if(ev.target.closest('.chip,.fx,.fclear,#nearBtn,#audioOnly'))ac();});
var mo=$('more');if(mo)mo.addEventListener('click',function(ev){if(ana&&!ana.classList.contains('acik')){ev.stopImmediatePropagation();ac();}},true);
document.addEventListener('click',function(ev){if(ev.target.closest('[data-nq],[data-ntype],[data-nreg],#heroNear,.nmore'))ac();},true);
if(hs)hs.addEventListener('submit',ac,true);
/* Altbilgi: masaüstünde açık, mobilde akordeon */
var dar=matchMedia('(max-width:900px)');function alt(){document.querySelectorAll('footer details.fcol').forEach(function(d){d.open=!dar.matches;});}alt();if(dar.addEventListener)dar.addEventListener('change',alt);
/* Bugünün keşifleri: görseli ve ayrıntılı anlatımı olan yerlerden, güne göre değişen üç yer */
try{
  var havuz=FEATURED.map(function(id){return itemBy[id];}).filter(function(p){return p&&p.img;});
  ITEMS.forEach(function(p){if(p.img&&p.rich&&p.rich.unesco&&havuz.indexOf(p)<0)havuz.push(p);});
  var gun=Math.floor((Date.now()+3*3600e3)/864e5),sec=[],h=gun*2654435761>>>0;
  while(sec.length<3&&havuz.length){h=(h*1103515245+12345)>>>0;var p=havuz[h%havuz.length];if(sec.indexOf(p)<0&&!sec.some(function(x){return x.city===p.city;}))sec.push(p);}
  var es=function(t){return String(t).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});};
  $('bugun').innerHTML=sec.map(function(p){return '<button type="button" class="ncard" data-sid="'+es(p.id)+'"><img loading="lazy" src="img/md/'+es(p.sid||p.id)+'.jpg" onerror="this.onerror=null;this.src=\''+es(p.img)+'\'" alt="'+es(p.name)+'"><b>'+es(p.name)+'</b><small>'+es(p.city)+'</small></button>';}).join('');
  $('bugun').addEventListener('click',function(ev){var c=ev.target.closest('[data-sid]');if(c&&typeof openPlace==='function')openPlace(c.dataset.sid);});
}catch(err){var bg=$('bugun');if(bg)bg.closest('section').hidden=true;}
})();

/* rehber paneli: odaklanınca açılır (rehber.acik) */
(function(){var r=document.getElementById('rehber');if(!r)return;function a(){r.classList.add('acik');}r.addEventListener('focusin',a);r.addEventListener('submit',a);})();

/* İç sayfalardan "Ara" (/#ara): sayfa tam yüklendikten sonra ve adres #ara olunca arama alanını aç (16 Ara 2026) */
(function(){function ac(){if(location.hash!=='#ara')return;if(window.kvOpenSearch){try{kvOpenSearch();return;}catch(e){}}var q=document.getElementById('heroQ');if(q){q.scrollIntoView({block:'center'});q.focus();}}
if(document.readyState==='complete')setTimeout(ac,400);else addEventListener('load',function(){setTimeout(ac,400);});
addEventListener('hashchange',ac);})();

/* Başka sayfadan "Rehbere sor" (/#rehber): soru alanını görünür ve yazmaya hazır yap (16 Ara 2026) */
(function(){function ac(){if(location.hash!=='#rehber')return;var r=document.getElementById('rehber'),i=document.getElementById('askIn');if(!r)return;r.scrollIntoView({block:'center'});if(i)setTimeout(function(){i.focus({preventScroll:true});},150);}
if(document.readyState==='complete')setTimeout(ac,400);else addEventListener('load',function(){setTimeout(ac,400);});
addEventListener('hashchange',ac);})();

/* Liste filtreleri adreste (?q=&tur=&alt=&bolge=&il=&ses=1): geri dönüş, yenileme ve paylaşma aynı sonucu verir.
   Açık liste uzunluğu ve kaydırma konumu tarayıcı geçmişinde tutulur (16 Ara 2026) */
(function(){
  if(typeof state==='undefined'||typeof render!=='function')return;
  var K=[['q','q'],['tur','type'],['alt','sub'],['bolge','region'],['il','il']], VARS={type:'Tümü',region:'Tümü'};
  function ui(){var q=document.getElementById('q');if(q)q.value=state.q||'';
    [['typeFilter','type'],['regionFilter','region']].forEach(function(a){document.querySelectorAll('#'+a[0]+' .chip').forEach(function(c){c.classList.toggle('on',c.dataset.v===state[a[1]]);});});
    try{setSubs();}catch(e){}var il=document.getElementById('ilSelect');if(il)il.value=state.il||'';
    var ab=document.getElementById('audioOnly');if(ab)ab.classList.toggle('on',!!state.audio);}
  function url(){var p=new URLSearchParams();K.forEach(function(k){var v=state[k[1]];if(v&&v!==(VARS[k[1]]||''))p.set(k[0],v);});if(state.audio)p.set('ses','1');
    var s=p.toString();return location.pathname+(s?'?'+s:'')+location.hash;}
  var P=new URLSearchParams(location.search),var1=false;
  K.forEach(function(k){var v=P.get(k[0]);if(v!=null&&v!==''){state[k[1]]=v;var1=true;}});
  if(P.get('ses')==='1'){state.audio=true;var1=true;}
  var hs=history.state||{};
  if(var1){if(hs.kvlim)state.limit=hs.kvlim;ui();var ic=document.getElementById('icerik');if(ic)ic.classList.add('acik');render();
    if(hs.kvy!=null)setTimeout(function(){scrollTo(0,hs.kvy);},60);}
  var _r=render;render=function(){var x=_r.apply(this,arguments);try{var u=url();if(u!==location.pathname+location.search+location.hash)history.replaceState(Object.assign({},history.state,{kvlim:state.limit}),'',u);}catch(e){}return x;};
  addEventListener('pagehide',function(){try{history.replaceState(Object.assign({},history.state,{kvy:scrollY,kvlim:state.limit}),'');}catch(e){}});
})();
