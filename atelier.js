(()=>{
const $=s=>document.querySelector(s), en=document.documentElement.lang==='en';
const menu=$('.menuBtn'),drawer=$('.drawer');
function toggle(open){
 menu.setAttribute('aria-expanded',String(open));drawer.hidden=!open;
 if(open) $('.drawer .lang').href=$('#lang').getAttribute('href');
}
menu.onclick=()=>toggle(drawer.hidden);
drawer.onclick=()=>toggle(false);
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&!drawer.hidden){toggle(false);menu.focus()}});
if(!$('.front'))return;
const rooms=[['quarto-estilo-lisboa','Estilo Lisboa','Lisbon style'],['depois','Luz natural','Daylight'],['quarto-estilo-midcentury','Mid-century','Mid-century'],['quarto-estilo-nordico-noite','À noite','At night']];
const frame=$('#viewer'), shots=[...document.querySelectorAll('.spread img')];
let index=0,side=0;
function choose(n){
 index=(n+rooms.length)%rooms.length;
 const room=(index===1?(en?'Study':'Escritório'):(en?'Bedroom':'Quarto'))+', Alvalade';
 const style=rooms[index][en?2:1];
 shots[0].src='img/'+(index===1?'antes':'quarto-0-original')+'.jpg';
 shots[1].src='img/'+rooms[index][0]+'.jpg';
 shots[0].alt=room+', original';shots[1].alt=style+', virtually staged';
 $('#room').textContent=room;$('#style').textContent=style;
 document.querySelectorAll('.mini button').forEach((el,k)=>el.setAttribute('aria-pressed',String(index===k)));
 if(frame.open)show(side)
}
function show(k){
 side=k;const photo=$('#viewer img');photo.src=shots[k].src;photo.alt=shots[k].alt;
 $('#viewer span').textContent=k?'Virtually staged':'Original';
 $('#flip').textContent=k?(en?'See original':'Ver original'):(en?'See staging':'Ver simulação');
 if(!frame.open)frame.showModal();
}
document.querySelectorAll('.mini button').forEach((el,k)=>el.onclick=()=>choose(k));
document.querySelectorAll('.spread button').forEach((el,k)=>el.onclick=()=>show(k));
$('#prev').onclick=()=>choose(index-1);$('#next').onclick=()=>choose(index+1);
$('#flip').onclick=$('#viewer img').onclick=()=>show(1-side);
$('#close').onclick=()=>frame.close();
document.addEventListener('keydown',e=>{if(e.target.matches('input'))return;if(e.key==='ArrowRight')choose(index+1);if(e.key==='ArrowLeft')choose(index-1)});
let x,y;
$('.spread').ontouchstart=e=>{x=e.touches[0].clientX;y=e.touches[0].clientY};
$('.spread').ontouchend=e=>{
 const dx=e.changedTouches[0].clientX-x,dy=e.changedTouches[0].clientY-y;
 if(Math.abs(dx)>Math.max(50,Math.abs(dy))){if(e.cancelable)e.preventDefault();choose(index+(dx<0?1:-1))}
};
document.querySelectorAll('[data-room]').forEach(button=>button.onclick=()=>{choose(Number(button.dataset.room));show(1)});
const stage=$('.spread'),sides=[...document.querySelectorAll('.sides button')];
function turn(k){stage.dataset.side=k;sides.forEach((b,i)=>b.setAttribute('aria-pressed',String(i===k)))}
let intro;
sides.forEach((b,k)=>b.onclick=()=>{clearTimeout(intro);turn(k)});
choose(3);
if(!matchMedia('(prefers-reduced-motion: reduce)').matches){turn(0);intro=setTimeout(()=>turn(1),1600)}
const cut=$('.compare .slider');
const photo=cut.parentElement,tags=photo.querySelectorAll('.tag');
function slide(){
 const v=+cut.value,w=photo.clientWidth,x=w*v/100;
 photo.style.setProperty('--cut',v+'%');
 cut.setAttribute('aria-valuetext',tags[0].textContent+' '+Math.round(v)+'%');
 tags[0].style.opacity=x<tags[0].offsetWidth+40?0:1;
 tags[1].style.opacity=w-x<tags[1].offsetWidth+40?0:1;
}
cut.oninput=slide;slide();addEventListener('resize',slide);
// Uma passagem sozinha quando a fotografia aparece; para ao primeiro toque
if(!matchMedia('(prefers-reduced-motion: reduce)').matches){
 let stop=false;['pointerdown','keydown'].forEach(ev=>cut.addEventListener(ev,()=>stop=true,{once:true}));
 new IntersectionObserver((es,o)=>{if(!es[0].isIntersecting)return;o.disconnect();
  let t0;const step=t=>{if(stop)return;t0??=t;const p=Math.min(1,(t-t0)/3200);cut.value=50+30*Math.sin(p*2*Math.PI);slide();if(p<1)requestAnimationFrame(step)};
  requestAnimationFrame(step)},{threshold:.6}).observe(photo);
}
})();
