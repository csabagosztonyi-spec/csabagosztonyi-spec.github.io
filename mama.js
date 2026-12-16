(()=>{
 const items=[...document.querySelectorAll('#mama button')],dialog=document.querySelector('#filmPhotos'),image=dialog.querySelector('img'),count=dialog.querySelector('output');
 const ids=[5,2,4,1,3];
 const series=[...document.querySelectorAll('#stills button')];
 let current=0,tv=false;
 function set(n){
  const len=tv?series.length:ids.length;
  current=(n+len)%len;
  const shot=tv?series[current].querySelector('img'):null;
  const title=tv?shot.alt:document.querySelector('#mama h3').textContent;
  dialog.querySelector('strong').textContent=title;
  dialog.setAttribute('aria-label',title);
  dialog.classList.toggle('serial',tv);
  dialog.classList.toggle('hangar',tv&&title==='Fapad');
  image.src=tv?shot.src:'mama-'+ids[current]+'.jpg';
  image.alt=title+' · '+(current+1);
  count.value=(current+1)+' / '+len;
 }
 [items,series].forEach(group=>group.forEach((item,i)=>item.onclick=()=>{tv=group===series;set(i);dialog.showModal()}));
 const [prev,next,close]=dialog.querySelectorAll('button');
 prev.onclick=()=>set(current-1);
 next.onclick=()=>set(current+1);
 close.onclick=()=>dialog.close();
 dialog.onkeydown=e=>{if(e.key==='ArrowRight')next.click();if(e.key==='ArrowLeft')prev.click()};
 dialog.onclick=e=>{if(e.target===dialog)dialog.close()};
 let x;
 image.ontouchstart=e=>x=e.touches[0].clientX;
 image.ontouchend=e=>{let dx=e.changedTouches[0].clientX-x;if(Math.abs(dx)>45)set(current+(dx<0?1:-1))};
})();
