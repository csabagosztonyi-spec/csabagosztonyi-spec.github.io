const cinema = document.querySelector('#player');
const screenBox = cinema.querySelector('.screenBox');
const caption = cinema.querySelector('h2');
const external = cinema.querySelector('a');
const backup = cinema.querySelector('.backup');
const format = link => {
  const u = new URL(link.href);
  if (/\.mp4$/i.test(u.pathname)) return ['Video', u.href];
  if (u.hostname === 'www.youtube.com') {
    const offset = parseInt(u.searchParams.get('t'),10)||0;
    return ['YouTube','https://www.youtube-nocookie.com/embed/'+u.searchParams.get('v')+'?playsinline=1&autoplay=1&rel=0&start='+offset];
  }
  if (u.hostname === 'www.tiktok.com')
    return ['TikTok','https://www.tiktok.com/player/v1/'+u.pathname.split('/').pop()+'?autoplay=1&rel=0'];
  if(u.hostname==='vimeo.com'){
    const [,id,hash]=u.pathname.split('/');
    return ['Vimeo','https://player.vimeo.com/video/'+id+'?'+(hash?'h='+hash+'&':'')+'autoplay=1&playsinline=1&dnt=1&title=0&byline=0&portrait=0'];
  }
};
let instagramScript;
function showInstagram(url){
 const block=document.createElement('blockquote');
 block.className='instagram-media';
 block.dataset.instgrmPermalink=url;
 block.dataset.instgrmVersion='14';
 const link=document.createElement('a');
 link.href=url;link.target='_blank';link.rel='noopener';
 link.textContent=document.documentElement.lang==='hu'?'Megtekintés az Instagramon':'View on Instagram';
 block.append(link);
 screenBox.replaceChildren(block);
 if(window.instgrm?.Embeds){window.instgrm.Embeds.process();return}
 if(!instagramScript){
  instagramScript=document.createElement('script');
  instagramScript.async=true;instagramScript.src='https://www.instagram.com/embed.js';
  instagramScript.onload=()=>window.instgrm?.Embeds?.process();
  instagramScript.onerror=()=>{instagramScript.remove();instagramScript=null};
  document.head.append(instagramScript);
 }
}
const entries = Array.from(document.querySelectorAll('.watch,.frame,.play,.clip')).filter(a=>format(a));
entries.forEach(link=>{
  link.removeAttribute('target');
  link.setAttribute('aria-haspopup','dialog');
  link.addEventListener('click',evt=>{
    if(evt.metaKey||evt.ctrlKey||evt.shiftKey||evt.altKey)return;
    evt.preventDefault();
    const [platform,url] = format(link);
    const title = (link.classList.contains('clip')&&link.querySelector('b')?.textContent) || link.closest('article')?.querySelector('h3')?.textContent || link.querySelector('b')?.textContent || 'Showreel';
    caption.textContent=title;
    external.href=link.href;
    external.textContent=platform==='TikTok'?(document.documentElement.lang==='hu'?'Megnyitás a TikTokon ↗':'Watch on TikTok ↗'):platform==='Instagram'?(document.documentElement.lang==='hu'?'Megnyitás az Instagramon ↗':'Watch on Instagram ↗'):platform+' ↗';
    backup.hidden=!link.href.includes('/215658251');
    cinema.classList.toggle('vertical',platform==='TikTok');
    cinema.classList.toggle('instagram',platform==='Instagram');
    if(platform==='Instagram'){cinema.showModal();showInstagram(url);return}
    external.hidden=platform==='Video';
    if(platform==='Video'){const v=document.createElement('video');v.src=url;v.controls=true;v.autoplay=true;v.playsInline=true;screenBox.replaceChildren(v);cinema.showModal();return}
    const frame=document.createElement('iframe');
    frame.title=title;
    frame.allow='autoplay; fullscreen; picture-in-picture; encrypted-media';
    frame.allowFullscreen=true;
    frame.referrerPolicy='strict-origin-when-cross-origin';
    frame.src=url;
    screenBox.replaceChildren(frame);
    cinema.showModal();
  });
});
cinema.querySelector('button').onclick=()=>cinema.close();
cinema.addEventListener('click',e=>{if(e.target===cinema)cinema.close()});
cinema.addEventListener('close',()=>{if(!cinema.open)screenBox.replaceChildren()});
