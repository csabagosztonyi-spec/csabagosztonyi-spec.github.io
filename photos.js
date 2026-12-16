(()=>{
 const buttons=[...document.querySelectorAll('.castGrid button')],dialog=document.getElementById('portraits'),box=dialog.querySelector('.picture'),count=dialog.querySelector('output');
 const [previous,next,close]=dialog.querySelectorAll('button');
 let active=0,start;
 function show(i){
  active=(i+buttons.length)%buttons.length;
  const b=buttons[active],image=b.querySelector('img').cloneNode();
  image.loading='eager';
  box.className='picture '+b.classList[1];box.replaceChildren(image);
  count.value=(active+1)+' / '+buttons.length;
 }
 buttons.forEach((button,i)=>button.onclick=()=>{show(i);dialog.showModal()});
 document.querySelector(".fullLength").onclick=()=>{show(buttons.findIndex(b=>b.classList.contains("shot1")));dialog.showModal()};
 previous.onclick=()=>show(active-1);next.onclick=()=>show(active+1);close.onclick=()=>dialog.close();
 dialog.onkeydown=e=>{if(e.key==='ArrowLeft')previous.click();if(e.key==='ArrowRight')next.click()};
 dialog.onclick=e=>{if(e.target===dialog)dialog.close()};
 box.ontouchstart=e=>start=e.touches[0].clientX;
 box.ontouchend=e=>{const dx=e.changedTouches[0].clientX-start;if(Math.abs(dx)>55)show(active+(dx<0?1:-1))};
})();
