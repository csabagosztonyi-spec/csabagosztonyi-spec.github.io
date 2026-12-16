const ciphertext='uy/NXdjCPlDMfRKygZ2V1+atVSZ6IddjKFYRc3qHjs5DLuhyFf5BzJytVPmnMViMONikDWyYd8tj0ioEsxCkLGTXyyIaKazwMNFJLD6TSOMkOmcpE8MUSMKRx/xdJDkkGllZGvtdxZftGs6P87bq8mfvA/xB4a15d9VyLlFXpzGQHocc+j5KVrYom1X8dtT9YpSNMXLuymLesfyVNlDfmlzo8zrPb9zstcZ8SeC5hRTM6O0en8lv4jG9L/JZnllhUJMg3ylTHMEkQg+w0W3HqkQ38ncOlTFWsK+QAKDLpo8KKCicWYPIyOTMYg2KmoaAErChSkqKl9uv4+mwDrw+zDpwbXqjBue2PxEZS8P4hmzK8+nB80Es7anB2sJ8sqeFE5lI2r4tvmMOBhT+G+pXsmagS0WDQBZPtv9sM1cVL/0nB5F2Bjtu76WMLGc9NzNqkY1mD7G9kaW38UGr87zkdf16zUiFTj3o2riq5fZt+QPjS9ZDrLxY6wE+vq1d7I2cglDAqz5lj3cW09cWHSEmholApa3Qswx9+LCbXGu9WyVZ3qXiBDsgObQlDb2d8KtvtxfLftpPL1jOD65buInnkXpEyd2SIlBo09HQB9YqLNFV8Qxnbt9fDaZuf6fggufo4rzSH9mn9uX4BQEACvAgvg1le9x98BVria3SOTOKeNjgfDGofrE3yFXXBxpbvFhCb4oMObYov7Y0ibTgVfoiJUjqdpW1Xk3N++UVLkGbUlNp2dVCys+HyrZDtsmHxh/0exs1FlOSdo5igI2bzWEryYSFNet5btg/AbDpX6rMF45GrEtq7gdJNkUz5kx6yoYHy8Gh4aeBN6Iu/YTVr2UMyiTWwZSyWfG6WOwhkbsAzbcIrm+oi3gD3/v8XzSWlXouGpLaxhOq89X8WNpePJycmarFjIGypx6QqkUGp5k066AleM5lbRCHxBLxy8roneKanRWZvmtlaIZ6IpaX95czz7Mb78mvd9KhlIA7QWYOsjFppNmG5Fuu6m0PIMXCNR7pu9VaEHXV2eQzwJFxBdNQfzv/mv3oQr0a9AY24jL39XuhMdblasU0T26aDWPqxX4GUUJ0tnzJYxpQSCECEQW7++aL+MYeUOTUmyann7Ak7iq+Nu/+DFr31hkFBGwqLt1p9oT+h8ulTuNI+JQ4rbuFUpoefkFM5Xjv0OTvc2qmew+zYmu6Xgf/2W+RDHJjfksy+AD05ClRMIMxFPxYuioPJP1UtxTLIn0V30tiI2+lNOWxisWebii/QiIiRBh0A0iSXVQrR+GHjm9EQJdq/Ho9ueoArs36k6NcTDRKC+3gpxXAJ2QL2gfm8TM9+sfymPMbFE9fH8lHNvDpIYPGY+OCc6ZbDU2CKe31AqmM0MMy8Tau3qMsd8Ez68K84VBo4jWnKzuVGI8=';
async function decryptSizes(password){
 const bytes=Uint8Array.from(atob(ciphertext),c=>c.charCodeAt(0));
 const src=await crypto.subtle.importKey('raw',new TextEncoder().encode(password),'PBKDF2',false,['deriveKey']);
 const key=await crypto.subtle.deriveKey({name:'PBKDF2',hash:'SHA-256',iterations:600000,salt:bytes.slice(0,16)},src,{name:'AES-GCM',length:256},false,['decrypt']);
 return new TextDecoder().decode(await crypto.subtle.decrypt({name:'AES-GCM',iv:bytes.slice(16,28)},key,bytes.slice(28)));
}
(()=>{
 const panel=document.querySelector('#wardrobe'),form=panel.querySelector('form'),result=panel.querySelector('#protectedData'),list=result.querySelector('dl'),input=form.querySelector('input'),notice=form.querySelector('[role=alert]');
 let timer,revision=0;
 function lock(){
   revision++;clearTimeout(timer);input.value='';notice.textContent='';list.replaceChildren();result.hidden=true;form.hidden=false;
 }
 form.onsubmit=async event=>{
   event.preventDefault();
   const current=++revision;
   const code=input.value.trim();input.value='';notice.textContent='';form.querySelector('button').disabled=true;
   try{
     const data=await decryptSizes(code);
     if(current!==revision||!panel.open)return;
     list.innerHTML=data;
     const inch=t=>t.replace(/(\d+(?:[.,]\d+)?)\s*cm\b/g,(m,v)=>{const i=Math.round(parseFloat(v.replace(',','.'))/2.54*2)/2;return i+' in ('+m+')'});
     list.querySelectorAll('[data-en]').forEach(el=>{el.dataset.hu=el.textContent;el.dataset.en=inch(el.dataset.en)});
     list.querySelectorAll('dt,dd').forEach(el=>{if(!el.dataset.en&&/\d\s*cm\b/.test(el.textContent)){el.dataset.hu=el.textContent;el.dataset.en=inch(el.textContent)}});
     list.querySelectorAll('[data-en]').forEach(el=>{if(document.documentElement.lang==='en')el.textContent=el.dataset.en});
     form.hidden=true;result.hidden=false;timer=setTimeout(lock,300000);
   }catch{
     if(current===revision)notice.textContent=document.documentElement.lang==='en'?'Unable to unlock. Check the password.':'Nem sikerült megnyitni. Ellenőrizd a jelszót.';
   }finally{form.querySelector('button').disabled=false}
 };
 panel.ontoggle=()=>{if(!panel.open)lock()};
 result.querySelector('button').onclick=()=>{lock();panel.open=false};
 window.addEventListener('pagehide',lock);
 document.addEventListener('visibilitychange',()=>{if(document.hidden)lock()});
})();
