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
// A nova fotografia só entra depois de pronta, e funde por cima da anterior
function swap(img,src){
 if(img.dataset.next===src||(!img.dataset.next&&img.getAttribute('src')===src))return;
 img.dataset.next=src;const next=new Image();next.src=src;
 next.decode().catch(()=>{}).then(()=>{
  if(img.dataset.next!==src)return;
  const old=img.cloneNode();old.removeAttribute('id');old.alt='';old.className='leaving';img.after(old);img.src=src;
  const done=()=>old.remove();
  if(matchMedia('(prefers-reduced-motion: reduce)').matches)done();else old.animate([{opacity:1},{opacity:0}],{duration:650,easing:'cubic-bezier(.4,0,.2,1)',fill:'forwards'}).finished.then(done,done);
 });
}
function choose(n){
 index=(n+rooms.length)%rooms.length;
 const room=(index===1?(en?'Study':'Escritório'):(en?'Bedroom':'Quarto'))+', Alvalade';
 const style=rooms[index][en?2:1];
 swap(shots[0],'img/'+(index===1?'antes':'quarto-0-original')+'.jpg');
 swap(shots[1],'img/'+rooms[index][0]+'.jpg');
 shots[0].alt=room+', original';shots[1].alt=style+', virtually staged';
 $('#room').textContent=room;$('#style').textContent=style;
 document.querySelectorAll('.mini button').forEach((el,k)=>el.setAttribute('aria-pressed',String(index===k)));
 if(frame.open)show(side)
}
function show(k){
 side=k;const photo=$('#viewer img');photo.src=shots[k].dataset.next||shots[k].src;photo.alt=shots[k].alt;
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
const cut=$('.compare .slider'),photo=cut.parentElement,tags=photo.querySelectorAll('.tag'),line=photo.querySelector('.handle');
const calm=matchMedia('(prefers-reduced-motion: reduce)').matches;
let at=50,goal=50,w=photo.clientWidth,sizes=[...tags].map(t=>t.offsetWidth+40),frame0=0,last=0;
function paint(){
 const x=w*at/100;
 photo.style.setProperty('--cut',at+'%');line.style.transform='translate3d('+(x-1)+'px,0,0)';
 tags[0].style.opacity=x<sizes[0]?0:1;tags[1].style.opacity=w-x<sizes[1]?0:1;
}
// A linha persegue o dedo com uma ligeira inércia, igual em ecrãs de 60 e 120 Hz
function chase(t){
 const dt=Math.min(50,t-(last||t-16));last=t;
 at+=(goal-at)*(1-Math.exp(-dt/55));
 if(Math.abs(goal-at)<.02){at=goal;frame0=0;last=0}else frame0=requestAnimationFrame(chase);
 paint();
}
function go(v){
 goal=v;cut.setAttribute('aria-valuetext',tags[0].textContent+' '+Math.round(v)+'%');
 if(calm){at=v;paint()}else if(!frame0)frame0=requestAnimationFrame(chase);
}
let stop=false;
cut.oninput=()=>{stop=true;go(+cut.value)};
cut.onkeydown=e=>{
 const d={ArrowRight:4,ArrowUp:4,ArrowLeft:-4,ArrowDown:-4}[e.key];
 if(d){e.preventDefault();stop=true;cut.value=Math.min(100,Math.max(0,+cut.value+d));go(+cut.value)}
};
cut.addEventListener('pointerdown',()=>stop=true);
new ResizeObserver(()=>{w=photo.clientWidth;sizes=[...tags].map(t=>t.offsetWidth+40);paint()}).observe(photo);
paint();
// Uma passagem sozinha quando a fotografia aparece; para ao primeiro toque
if(!calm)new IntersectionObserver((es,o)=>{if(!es[0].isIntersecting)return;o.disconnect();
 Promise.all([...photo.querySelectorAll('img')].map(i=>i.decode().catch(()=>{}))).then(()=>{
  let t0;const step=t=>{if(stop)return;t0??=t;const p=Math.min(1,(t-t0)/5000),e=p*p*p*(p*(p*6-15)+10);
   goal=at=50+24*Math.sin(e*2*Math.PI);cut.value=at;paint();if(p<1)requestAnimationFrame(step)};
  requestAnimationFrame(step)})},{threshold:.6}).observe(photo);
})();
