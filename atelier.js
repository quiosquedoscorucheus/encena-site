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
})();
