(()=>{
const en=document.documentElement.lang==='en', $=id=>document.getElementById(id);
const form=$('f'), pack=$('pack'), send=$('enviar'), label=send.textContent;
pack.value=new URLSearchParams(location.search).get('pack')==='completo'?'completo':'essencial';
function refresh(){
 const full=pack.value==='completo';
 $('info').textContent=(en?'20 photographs and up to ':'20 fotografias e até ')+(full?6:3)+(en?' virtually staged rooms.':' divisões com staging.')+(full?(en?' Includes a 20–30 second vertical reel.':' Inclui um reel vertical de 20 a 30 segundos.'):'');
 $('lang').href=(en?'sessao.html':'sessao-en.html')+'?pack='+pack.value;
}
pack.onchange=refresh; refresh();
form.onsubmit=async e=>{
 e.preventDefault();if(send.disabled)return;
 const data=Object.fromEntries(new FormData(form));
 for(const k in data)data[k]=data[k].trim();
 if(!data.nome){$('nome').focus();return}
 data.notas='['+(pack.value==='completo'?'Completo 199':'Essencial 149')+' € + IVA] '+data.notas;
 data.concelho='Lisboa';
 send.disabled=true;send.textContent=en?'Sending…':'A enviar…';$('erro').hidden=true;
 try{
 const res=await fetch('https://xquqgdrpincqehafuekz.supabase.co/functions/v1/encena-sessao',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(data)});
 const r=await res.json();
 if(!res.ok||!r.ok)throw Error();
 form.hidden=true;$('done').hidden=false;$('done').focus()
 }catch{
 $('erro').hidden=false;send.disabled=false;send.textContent=label
 }
};
})();
