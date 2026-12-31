(()=>{
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)],C=JSON.parse($('#cfg').textContent),calmo=matchMedia('(prefers-reduced-motion: reduce)').matches;
// Um valor que persegue outro, com a mesma inércia a 60 ou 120 Hz
function segue(v,pinta){
 let a=v,b=v,f=0,l=0;
 const passo=t=>{const d=Math.min(50,t-(l||t-16));l=t;a+=(b-a)*(1-Math.exp(-d/75));if(Math.abs(b-a)<.0008*Math.max(1,Math.abs(b))){a=b;f=0;l=0}else f=requestAnimationFrame(passo);pinta(a)};
 return{ir(n){b=n;if(calmo){a=n;pinta(a)}else if(!f)f=requestAnimationFrame(passo)},ja(n){a=b=n;pinta(a)},pinta(){pinta(a)}};
}
// Topo: as horas mudam o quarto
{
 const fotos=$$('.quarto>img'),li=$$('.horas li'),fio=$('.fio'),bola=$('.fio i'),inp=$('.fio input'),estado=$('.estado');
 const diz=n=>inp.setAttribute('aria-valuetext',li[n].textContent+(n?', virtually staged':''));
 const s=segue(2,v=>{
  // só se desenham as duas fotografias que estão a fundir
  fotos.forEach((f,i)=>{if(i)f.style.opacity=Math.min(1,Math.max(0,v-i+1));f.style.visibility=v>i-1&&v<i+1.001?'visible':'hidden'});
  bola.style.transform=`translate3d(${(fio.clientWidth-bola.offsetWidth)*v/3}px,0,0)`;
  const m=Math.round(v);li.forEach((l,n)=>l.classList.toggle('on',n===m));estado.textContent=v<.5?'Original':'Virtually staged';
 });
 let livre=true;
 inp.onpointerdown=()=>livre=false;
 inp.oninput=()=>{livre=false;s.ir(+inp.value);diz(Math.round(inp.value))};
 inp.onchange=()=>{const n=Math.round(inp.value);inp.value=n;s.ir(n);diz(n)};
 inp.onkeydown=e=>{const d={ArrowRight:1,ArrowUp:1,ArrowLeft:-1,ArrowDown:-1}[e.key];if(!d)return;e.preventDefault();livre=false;inp.value=Math.min(3,Math.max(0,Math.round(+inp.value)+d));s.ir(+inp.value);diz(+inp.value)};
 new ResizeObserver(()=>s.pinta()).observe(fio);diz(2);
 if(calmo)s.ja(2);
 else{s.ja(0);inp.value=0;Promise.all(fotos.map(f=>f.decode().catch(()=>{}))).then(()=>{
  let t0;const p=t=>{if(!livre)return;t0??=t+700;const k=Math.min(1,Math.max(0,(t-t0)/4600)),e=k*k*(3-2*k);s.ja(e*2);inp.value=e*2;if(k<1)requestAnimationFrame(p)};
  requestAnimationFrame(p)})}
}
// Comparadores
$$('.comp').forEach(q=>{
 const inp=q.querySelector('input'),r=q.querySelector('.risca'),et=[...q.querySelectorAll('span')];let w=1,parar=calmo;
 const s=segue(50,v=>{const x=w*v/100;q.style.setProperty('--cut',v+'%');r.style.transform=`translate3d(${x-1}px,0,0)`;
  et[0].style.opacity=x<et[0].offsetLeft+et[0].offsetWidth+16?0:1;et[1].style.opacity=x>et[1].offsetLeft-16?0:1});
 const diz=()=>inp.setAttribute('aria-valuetext','Original '+Math.round(inp.value)+'%');diz();
 inp.onpointerdown=()=>parar=true;
 inp.oninput=()=>{parar=true;s.ir(+inp.value);diz()};
 inp.onkeydown=e=>{const d={ArrowRight:5,ArrowUp:5,ArrowLeft:-5,ArrowDown:-5}[e.key];if(!d)return;e.preventDefault();parar=true;inp.value=+inp.value+d;s.ir(+inp.value);diz()};
 new ResizeObserver(()=>{w=q.clientWidth;s.pinta()}).observe(q);
 if(!calmo)new IntersectionObserver((es,o)=>{if(!es[0].isIntersecting)return;o.disconnect();
  Promise.all([...q.querySelectorAll('img')].map(i=>i.decode().catch(()=>{}))).then(()=>{let t0;const p=t=>{if(parar)return;t0??=t;const k=Math.min(1,(t-t0)/5000),e=k*k*k*(k*(k*6-15)+10),v=50+24*Math.sin(e*2*Math.PI);s.ja(v);inp.value=v;if(k<1)requestAnimationFrame(p)};requestAnimationFrame(p)})},{threshold:.55}).observe(q);
});
// Preço: cada divisão é uma janela acesa
{
 const casa=$('.janelas'),reel=$('#reel'),minhas=$('#minhas'),eur=$('#eur'),pedir=$('#pedir');let n=3,preco=149;
 const bt=Array.from({length:6},(_,i)=>{const b=document.createElement('button');b.type='button';b.textContent=i+1;b.setAttribute('aria-label',i?`${i+1} ${C.many}`:C.one);b.onclick=()=>{n=i+1;ver()};casa.append(b);return b});
 const conta=segue(149,v=>eur.textContent=Math.round(v));
 function ver(){
  const m=minhas.checked;if(m){n=Math.min(5,n);reel.checked=false}
  reel.disabled=m;bt[5].disabled=m;
  const k=m?2:n>3||reel.checked?1:0,p=[149,199,39][k];
  bt.forEach((b,i)=>{b.style.setProperty('--d',Math.abs(i-n+1)*.04+'s');b.classList.toggle('on',i<n);b.setAttribute('aria-pressed',String(i===n-1))});
  $('#nome').textContent=C.n[k];$('#diz').textContent=C.d[k];$$('.tabela li').forEach((l,i)=>l.classList.toggle('on',i===k));
  pedir.textContent=m?C.send:C.shoot;pedir.href=m?C.e:C.s+'?pack='+(k?'completo':'essencial');
  if(p!==preco){preco=p;conta.ir(p)}
 }
 reel.onchange=minhas.onchange=ver;ver();
}
const fig=$('#predio');
new IntersectionObserver((es,o)=>{if(!es[0].isIntersecting)return;o.disconnect();import('./js/hairline.js').then(({elevator})=>elevator(fig,{theme:'dark',play:!calmo,label:C.fig})).catch(()=>fig.remove())},{rootMargin:'400px'}).observe(fig);
})();
