'use strict';
const one = s => document.querySelector(s);
const all = s => Array.from(document.querySelectorAll(s));
const hu = document.documentElement.lang === 'hu';
const menu = one('#menu'), toggle = one('#toggle');
const changeMenu = open => {
  toggle.setAttribute('aria-expanded', String(open));
  menu.classList.toggle('show',open);
};
toggle.addEventListener('click', () => changeMenu(!menu.classList.contains('show')));
document.addEventListener('click', e => {if(!toggle.contains(e.target)) changeMenu(false)});
document.addEventListener('keydown', e => {
  if(e.key==='Escape' && menu.classList.contains('show')){changeMenu(false);toggle.focus()}
});
window.matchMedia('(min-width: 961px)').addEventListener('change',()=>changeMenu(false));
const dialog=one('#player'), video=one('video');
all('[data-video]').forEach(item=>item.addEventListener('click',e=>{
  if (!dialog.showModal || e.ctrlKey||e.metaKey||e.shiftKey||e.altKey) return;
  e.preventDefault();
  one('#player-name').textContent='MOME Open · ' + item.dataset.video + (hu?'':' (HU)');
  video.poster=item.dataset.cover;
  video.src=item.href;
  dialog.showModal();
  video.play().catch(()=>{});
}));
one('.close').addEventListener('click',()=>dialog.close());
dialog.addEventListener('click',e=>{if(e.target===dialog)dialog.close()});
dialog.addEventListener('close',()=>{video.pause();video.removeAttribute('src');video.load()});
const btn=one('.copy'), msg=one('#copy-message');
btn.hidden=false;
let timer;
btn.addEventListener('click',async()=>{
  const link=one('.mail');
  try {
    await navigator.clipboard.writeText(link.textContent.trim());
    msg.textContent=hu?'E-mail-cím másolva.':'Email address copied.';
  }catch{
    const range=document.createRange();range.selectNodeContents(link);
    const selection=window.getSelection();selection.removeAllRanges();selection.addRange(range);
    msg.textContent=hu?'Kijelöltem a címet. Válaszd a Másolás parancsot.':'Address selected. Choose Copy.';
  }
  clearTimeout(timer);timer=setTimeout(()=>msg.textContent='',4000);
});
const langSwitch = one('.langs a:not([aria-current])');
if(langSwitch){
  langSwitch.addEventListener('click',e=>{
    try{sessionStorage.setItem('gosztonyi-read',JSON.stringify({open:[...all('details:not(.industry-list details)'), ...entries].map(d=>d.open),byTask:modes[1].getAttribute('aria-pressed')==='true'}))}catch{}
    const section=all('main section, .cases>article, .festival, .portfolio, footer').filter(s=>s.getBoundingClientRect().top<window.innerHeight*.42).pop();
    langSwitch.hash=section && section.id ? '#'+section.id : '';
  });
}



// The portrait and the three project images share a single elliptical aperture.
// Interpolate the window only. Film stills keep their original proportions.
const reduced = matchMedia('(prefers-reduced-motion: reduce)');
const proof = one('.print');
const frames = all('.print .still');
const pins = all('.pin');
const strip = all('.ribbon a');
const caption = one('.caption');
const jump = one('.jump');
const outline = [one('#window-shape'), one('#window-outline')];
const homeShape = i => [285+129*i,384,166,354,35];
const filmShape = i => [[406,372,328,225,-12],[411,385,337,230,9],[415,379,322,237,-7]][i];
let active = -1, locked = -1, frameId = 0, shape = homeShape(1), opacity=0;
function renderShape() {
  const [cx,cy,rx,ry,angle]=shape;
  for(const ellipse of outline){
    for(const [prop,v] of Object.entries({cx,cy,rx,ry,transform:'rotate('+angle+' '+cx+' '+cy+')'})){
      ellipse.setAttribute(prop, v);
    }
  }
  proof.setAttribute('opacity',opacity);
}
function reveal(index){
  if(active===index) return;
  const hasPicture = index>=0;
  const was = active;
  active=index;
  cancelAnimationFrame(frameId);
  if(hasPicture){
    frames.forEach((img,i)=>{img.style.display=i===index?'inline':'none'});
    if(opacity<.04) shape = homeShape(index);
    jump.href = strip[index].getAttribute('href');
    one('.jump span').textContent=strip[index].dataset.project;
  }
  caption.hidden=!hasPicture;
  proof.classList.toggle('active',hasPicture);
  strip.forEach((a,i)=>a.classList.toggle('chosen',index===i));
  pins.forEach((b,i)=>b.setAttribute('aria-pressed',String(index===i)));
  const from = shape.slice(), to=hasPicture?filmShape(index):homeShape(was);
  const start=performance.now(), alpha=opacity;
  const draw = now=>{
    const t=reduced.matches?1:Math.min(1,Math.max(0,(now-start)/(hasPicture?510:320)));
    const k=1-Math.pow(1-t,4);
    shape=from.map((v,i)=>v+(to[i]-v)*k);
    opacity=alpha+((hasPicture?1:0)-alpha)*Math.min(1,t*2.8);
    renderShape();
    if(t<1)frameId=requestAnimationFrame(draw);
  };
  draw(start);
}
one('.selectors').hidden=false;
pins.forEach((pin,i)=>{
  pin.addEventListener('click',()=>{
    locked=locked===i?-1:i;
    reveal(locked);
  });
});
strip.forEach((link,i)=>{
  link.addEventListener('pointerenter',e=>{if(e.pointerType==='mouse')reveal(i)});
  link.addEventListener('focus',()=>{if(link.matches(':focus-visible'))reveal(i)});
  link.addEventListener('blur',()=>reveal(locked));
  link.addEventListener('click',()=>{locked=-1;reveal(-1)});
});
one('.ribbon').addEventListener('pointerleave',()=>reveal(locked));
function restorePortrait(returnFocus=false){
  if(returnFocus && active>=0) pins[active].focus({preventScroll:true});
  locked=-1;reveal(-1);
}
one('.restore').addEventListener('click',()=>restorePortrait(true));
jump.addEventListener('click',()=>restorePortrait());
document.addEventListener('keydown',e=>{
  if(e.key==='Escape' && active>=0 && !one('dialog[open]'))restorePortrait(caption.contains(document.activeElement));
});

// In-context reading mode, backed by the same sources as the complete notes.
const reader=one('#reading');
all('.sidenote').forEach(ref=>{
  const note=document.querySelector(ref.hash);
  if(!note)return;
  ref.addEventListener('click',e=>{
    if(!reader.showModal || e.metaKey||e.ctrlKey||e.shiftKey||e.altKey){
      note.open=true;return;
    }
    e.preventDefault();
    one('.note-top span').textContent=ref.querySelector('sup').textContent+'  '+ref.dataset.work;
    one('#reading .tag').textContent=note.querySelector('summary span').textContent;
    one('#reading-title').textContent=note.querySelector('strong').textContent;
    const copy=one('#reading-copy');
    copy.replaceChildren(note.querySelector('div').cloneNode(true));
    reader.showModal();reader.scrollTop=0;
  });
});
one('.close-note').addEventListener('click',()=>reader.close());
reader.addEventListener('click',e=>{if(e.target===reader)reader.close()});
function deepLink(){
  const target=document.getElementById(location.hash.slice(1));
  if(target && target.matches('.notesList details,.industry-list details'))target.open=true;
}
deepLink();window.addEventListener('hashchange',deepLink);


// The index can be read in two directions. Keep links, open entries and focus.
const modes = all('.folio-modes button'), entries = all('.industry-list > details');
const collator = new Intl.Collator(hu ? 'hu' : 'en');
function showIndex(byTask) {
  modes.forEach((button,n)=>button.setAttribute('aria-pressed',String((n===1)===byTask)));
  const labels=entry=>entry.querySelectorAll('.index-head strong');
  entries.forEach(entry=>{
    labels(entry)[0].hidden=byTask;
    labels(entry)[1].hidden=!byTask;
  });
  const ordered=entries.slice();
  if(byTask) ordered.sort((a,b)=>collator.compare(labels(a)[1].textContent,labels(b)[1].textContent));
  one('.industry-list').append(...ordered);
}
one('.folio-modes').hidden=false;
modes.forEach((button,n)=>button.addEventListener('click',()=>{
  showIndex(n===1);
  if (matchMedia('(min-width:741px)').matches && one('.industry-list').getBoundingClientRect().top < -55)
     one('#referenciak').scrollIntoView({block:'start'});
}));


// Restore the same semantic entries after a language switch, even if the order changed.
try {
  const state = JSON.parse(sessionStorage.getItem('gosztonyi-read'));
  sessionStorage.removeItem('gosztonyi-read');
  const stable=[...all('details:not(.industry-list details)'),...entries];
  if (state && state.open.length===stable.length) {
    stable.forEach((el,i)=>el.open=!!state.open[i]);
    if(state.byTask)showIndex(true);
  }
} catch {}
