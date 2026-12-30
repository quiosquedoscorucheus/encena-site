const slider=document.querySelector('.slider'), frame=slider.parentElement;
function compare(){
 const n=+slider.value;
 frame.style.setProperty('--cut',n+'%');
 frame.querySelectorAll('small').forEach((s,i)=>s.hidden=i?n>62:n<23);
}
slider.oninput=compare;
compare();
let current=0;
const en=document.documentElement.lang==='en';
const works=[
 ['quarto-0-original','quarto-estilo-lisboa','Quarto','Bedroom'],
 ['antes','depois','Escritório','Study'],
 ['quarto-0-original','quarto-estilo-midcentury','Quarto · Mid-century','Bedroom · Mid-century'],
 ['quarto-0-original','quarto-estilo-nordico-noite','Quarto · Noite','Bedroom · Night']
];
document.querySelectorAll('.choose button').forEach((button,index)=>button.onclick=()=>{
 current=(current+(index?1:-1)+works.length)%works.length;
 const item=works[current], title=item[en?3:2];
 const a=document.querySelector('#before'), b=document.querySelector('#after');
 a.src='img/'+item[0]+'.jpg';b.src='img/'+item[1]+'.jpg';
 a.alt=title+(en?', original':', original');b.alt=title+(en?', virtually staged':', simulação');
 document.querySelector('#caption').textContent=title+' / Alvalade';
 document.querySelector('#counter').textContent='0'+(current+1)+' / 04';
 slider.value=31;compare();
});
