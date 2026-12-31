(()=>{
const $=s=>document.querySelector(s), en=document.documentElement.lang==='en';
const menu=$('.menuBtn'),drawer=$('.drawer');
const mast=$('.mast'),rest=[...document.body.children].filter(e=>!/^(SCRIPT|STYLE|LINK)$/.test(e.tagName)&&e!==mast&&e!==drawer);
const isOpen=()=>document.documentElement.classList.contains('menu');
drawer.hidden=false;drawer.inert=true;
[...drawer.children].forEach((a,i)=>a.style.setProperty('--i',i));
function toggle(open){
 if(open===isOpen())return;
 if(open){
  $('.drawer .lang').href=$('#lang').getAttribute('href');
  drawer.style.setProperty('--top',Math.max(0,mast.getBoundingClientRect().bottom)+'px');
 }
 menu.setAttribute('aria-expanded',String(open));
 document.documentElement.classList.toggle('menu',open);
 drawer.inert=!open;rest.forEach(e=>e.inert=open);
}
menu.onclick=()=>toggle(!isOpen());
drawer.onclick=e=>{if(e.target.closest('a'))toggle(false)};
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&isOpen()){toggle(false);menu.focus()}});
matchMedia('(min-width:801px)').addEventListener('change',e=>{if(e.matches)toggle(false)});
addEventListener('pageshow',()=>toggle(false));
// Contagem de visitas sem cookies, sem IP e sem identificar ninguém. Só no site público.
const gpc=navigator.globalPrivacyControl||navigator.doNotTrack==='1';
if(location.hostname==='quiosquedoscorucheus.github.io'&&!gpc){
 const feito=new Set(),pagina=location.pathname.split('/').pop()||'index.html';
 let origem='';try{origem=document.referrer?new URL(document.referrer).hostname:''}catch{}
 const conta=evento=>{if(feito.has(evento))return;feito.add(evento);navigator.sendBeacon('https://xquqgdrpincqehafuekz.supabase.co/functions/v1/encena-visita',JSON.stringify({evento,pagina,origem:origem===location.hostname?'interna':origem,ecra:innerWidth<=800?'telemovel':'computador'}))};
 conta('visita');
 document.addEventListener('input',e=>{if(e.target.closest('.fio'))conta('horas');else if(e.target.closest('.comp'))conta('comparador')});
 document.addEventListener('click',e=>{const a=e.target.closest('a,button');if(!a)return;const h=a.getAttribute('href')||'';if(a.closest('.janelas'))conta('preco');else if(h.startsWith('sessao'))conta('pedir_sessao');else if(h.startsWith('enviar'))conta('enviar_fotos');else if(h.startsWith('proposta'))conta('pedir_proposta')});
 document.addEventListener('submit',()=>conta('formulario'),true);
}
})();
