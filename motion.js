(()=>{
 if(!window.Vimeo)return;
 const box=document.querySelector('#motion'),button=document.querySelector('#motionSwitch'),dialog=document.querySelector('#player');
 const reduced=matchMedia('(prefers-reduced-motion:reduce)');
 // Showreel seconds, horizontal and vertical focal points, crop factor, exposure.
 const shots=[
  [126.38,128.57,69,34,2.16,1.25,377341892],
  [45.95,48.93,72,38,1.35,1.17],
  [194.94,196.065,21,49,1.32,1.14],
  [196.15,199.39,42,40,1.17,1.14],
  [123.02,125.47,27,42,1.49,1.11],
  [9.85,12.46,50,37,1.06,1.28],
  [58.87,60.69,64,37,1.55,1.28,377341892],
  [182.35,185.52,69,34,1.85,1.1],
  [130.1,136.02,51,42,1.55,1.36],
  "brezhnev-still.jpg",
  [140.21,141.78,55,36,1.36,1.48],
  [109,111.85,61,36,1.01,1.05],
  [57,60.43,49,37,1.17,1.35]
 ];
 let paused=reduced.matches||!!window.portraitSelected,visible=false,active=false,epoch=0,index=0,timer;
 const allowed=()=>!paused&&visible&&!document.hidden&&!dialog.open;
 function control(){
  button.hidden=false;
  button.classList.toggle('still',paused);
  button.setAttribute('aria-label',paused?'Mozgókép indítása / Play video':'Mozgókép szüneteltetése / Pause video');
 }
 function stop(){
  epoch++;active=false;clearTimeout(timer);
  box.parentElement.classList.remove('playing');box.classList.remove('live');box.replaceChildren();
 }
 function fail(){stop();paused=true;control()}
 // Cue one muted player ahead. Leave the previous shot still until the next is ready.
 function cue(i,token,front){
  if(typeof shots[i]==='string'){
   const image=document.createElement('img');image.src=shots[i];image.alt='';image.className='montageStill';image.style.opacity='0';box.append(image);
   let shown=false;
   const reveal=()=>{
    if(epoch!==token||shown)return;
    shown=true;
    for(const old of [...box.children])if(old!==image)old.remove();
    image.style.opacity='1';box.parentElement.classList.add('playing');box.classList.add('live');control();
    const next=cue((i+1)%shots.length,token,false);
    clearTimeout(timer);
    timer=setTimeout(()=>{if(epoch!==token)return;index=(i+1)%shots.length;timer=setTimeout(fail,12000);next()},1800);
   };
   if(front)reveal();
   return reveal;
  }
  const [start,end,x,y,zoom,light,source=215658251]=shots[i];
  const frame=document.createElement('iframe');
  frame.title=(document.documentElement.lang==='hu'?'Gosztonyi Csaba':'Csaba Gosztonyi')+' · Showreel';frame.tabIndex=-1;frame.allow='autoplay';
  frame.style.cssText='opacity:0;--x:'+x+'%;--y:'+y+'%;--zoom:'+zoom+';--light:'+light;
  frame.src='https://player.vimeo.com/video/'+source+'?background=1&autopause=0&muted=1&controls=0&playsinline=1&dnt=1#t='+start+'s';
  box.append(frame);
  const p=new Vimeo.Player(frame);
  let requested=front,shown=false,next,done=false,parked=false;
  const valid=()=>epoch===token&&!done;
  function finish(){
   if(!valid())return;
   done=true;p.pause().catch(()=>{});
   index=(i+1)%shots.length;
   clearTimeout(timer);timer=setTimeout(fail,12000);
   next();
  }
  p.on('timeupdate',({seconds})=>{
   if(!valid()||seconds<start-.05)return;
   if(!requested){
    if(!parked){parked=true;p.pause().catch(()=>{})}
    return;
   }
   if(!shown){
    shown=true;
    for(const old of [...box.children])if(old!==frame)old.remove();
    frame.style.opacity='1';box.parentElement.classList.add('playing');box.classList.add('live');control();
    next=cue((i+1)%shots.length,token,false);
   }
   clearTimeout(timer);
   if(seconds>=end-.035){finish();return}
   timer=setTimeout(finish,Math.min(1000,(end-seconds)*1000));
  });
  p.on('error',()=>{if(valid()&&requested)fail()});
  return ()=>{
   requested=true;
   if(parked)p.play().catch(()=>{if(valid())fail()});
  };
 }
 function sync(){
  if(!allowed()){stop();return}
  if(active)return;
  active=true;timer=setTimeout(fail,15000);cue(index,++epoch,true);
 }
 window.stopMotion=()=>{paused=true;control();sync()};
 button.onclick=()=>{paused=!paused;control();sync()};
 if(paused)control();
 new IntersectionObserver(([entry])=>{visible=entry.isIntersecting;sync()}).observe(document.querySelector('#top'));
 new MutationObserver(sync).observe(dialog,{attributes:true,attributeFilter:['open']});
 document.addEventListener('visibilitychange',sync);
 reduced.addEventListener('change',()=>{paused=reduced.matches;control();sync()});
})();
