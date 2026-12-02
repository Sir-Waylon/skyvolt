(function(){
function ok(el,good,msg){var f=el.querySelector('.fb');f.textContent=(good?'✔ Correct. ':'✖ Not quite. ')+msg;f.className='fb '+(good?'good':'bad');el.setAttribute('data-done',good?'1':'0');sum(el)}
function sum(el){var q=el.closest('.qs');if(!q)return;var all=q.querySelectorAll('.qc'),g=0;for(var i=0;i<all.length;i++)if(all[i].getAttribute('data-done')==='1')g++;q.querySelector('.qsum').textContent=g+' of '+all.length+' correct'}
function init(){
var qcs=document.querySelectorAll('.qc');
for(var i=0;i<qcs.length;i++)(function(el){
 var e=el.getAttribute('data-e')||'';
 if(el.getAttribute('data-k')==='n'){var inp=el.querySelector('input'),b=el.querySelector('button');
  function go(){var v=parseFloat(String(inp.value).replace(',','.'));if(isNaN(v)){var f=el.querySelector('.fb');f.textContent='Type a number first.';f.className='fb';return}
   var a=parseFloat(el.getAttribute('data-a')),t=parseFloat(el.getAttribute('data-t'));var good=Math.abs(v-a)<=Math.max(Math.abs(a)*t,1e-9);ok(el,good,e)}
  b.addEventListener('click',go);inp.addEventListener('keydown',function(ev){if(ev.key==='Enter')go()})}
 else{var box=el.querySelector('.opts'),bs=[].slice.call(box.children);for(var k=bs.length-1;k>0;k--){var j=Math.floor(Math.random()*(k+1));var t2=bs[k];bs[k]=bs[j];bs[j]=t2}
  bs.forEach(function(x){box.appendChild(x);x.addEventListener('click',function(){var good=x.hasAttribute('data-ok');bs.forEach(function(y){y.disabled=true;if(y.hasAttribute('data-ok'))y.classList.add('right')});if(!good)x.classList.add('wrong');ok(el,good,e)})})}
})(qcs[i]);
var cls=document.querySelectorAll('.cl');
for(var c=0;c<cls.length;c++)(function(el){var id='cc-chk-'+el.getAttribute('data-cid'),boxes=el.querySelectorAll('input[type=checkbox]'),st={};
 try{st=JSON.parse(localStorage.getItem(id)||'{}')}catch(x){st={}}
 function prog(){var n=0;for(var i=0;i<boxes.length;i++)if(boxes[i].checked)n++;el.querySelector('.prog').textContent=n+' of '+boxes.length+' packed'+(n===boxes.length?' ✔ All done':'')}
 for(var i=0;i<boxes.length;i++)(function(b){b.checked=!!st[b.getAttribute('data-i')];b.addEventListener('change',function(){st[b.getAttribute('data-i')]=b.checked?1:0;try{localStorage.setItem(id,JSON.stringify(st))}catch(x){}prog()})})(boxes[i]);
 el.querySelector('.clr').addEventListener('click',function(){for(var i=0;i<boxes.length;i++)boxes[i].checked=false;st={};try{localStorage.removeItem(id)}catch(x){}prog()});prog()})(cls[c]);
var pr=document.getElementById('pr');if(pr)pr.addEventListener('click',function(){window.print()})}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init()})();