/* 7 dilin yeni ana sayfası (16 Ara 2026) — arama, tür şeridi, bugünün keşifleri, altbilgi akordeonu */
(function(){
'use strict';
var $=function(s){return document.querySelector(s)};
var xq=$('#xq');
function git(){var c=$('#xcount')||xq;if(c)c.scrollIntoView({behavior:'smooth',block:'center'});}
function ara(v){if(!xq)return;var r=$('#xregion');if(r&&r.value){r.value='';r.dispatchEvent(new Event('change'));}xq.value=v;xq.dispatchEvent(new Event('input'));git();}
var hs=$('#heroSearch');if(hs)hs.addEventListener('submit',function(ev){ev.preventDefault();ara(($('#heroQ').value||'').trim());});
document.addEventListener('click',function(ev){
  var b=ev.target.closest('[data-xtype],[data-xq]');if(!b)return;
  if(b.dataset.xq!=null){ara(b.dataset.xq);return;}
  var s=$('#xtype');if(s){s.value=b.dataset.xtype;s.dispatchEvent(new Event('change'));if(xq&&xq.value){xq.value='';xq.dispatchEvent(new Event('input'));}git();}
});
var B=window.KV_BUGUN||[],g=$('#bugun');
if(g&&B.length){
  var gun=Math.floor((Date.now()+3*3600e3)/864e5),h=(gun*2654435761)>>>0,sec=[];
  while(sec.length<3){h=(h*1103515245+12345)>>>0;var p=B[h%B.length];if(sec.indexOf(p)<0&&!sec.some(function(x){return x[1]===p[1];}))sec.push(p);}
  var es=function(t){return String(t).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});};
  g.innerHTML=sec.map(function(p){return '<a class="ncard" href="yer/'+es(p[2])+'.html"><img loading="lazy" src="../img/md/'+es(p[3])+'.jpg" alt=""><b>'+es(p[0])+'</b><small>'+es(p[1])+'</small></a>';}).join('');
}
var dar=matchMedia('(max-width:900px)');function alt(){document.querySelectorAll('footer details.fcol').forEach(function(d){d.open=!dar.matches;});}alt();if(dar.addEventListener)dar.addEventListener('change',alt);
})();

/* rehber paneli: odaklanınca açılır (rehber.acik) */
(function(){var r=document.getElementById('rehber');if(!r)return;function a(){r.classList.add('acik');}r.addEventListener('focusin',a);r.addEventListener('submit',a);})();
