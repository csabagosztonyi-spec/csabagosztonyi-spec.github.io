const cinema = document.querySelector('#player');
const screenBox = cinema.querySelector('.screenBox');
const caption = cinema.querySelector('h2');
const external = cinema.querySelector('a');
const backup = cinema.querySelector('.backup');
const format = link => {
  const u = new URL(link.href);
  if (u.hostname === 'www.youtube.com') {
    const offset = parseInt(u.searchParams.get('t'),10)||0;
    return ['YouTube','https://www.youtube.com/embed/'+u.searchParams.get('v')+'?playsinline=1&autoplay=1&rel=0&start='+offset];
  }
  if (u.hostname === 'www.tiktok.com')
    return ['TikTok','https://www.tiktok.com/player/v1/'+u.pathname.split('/').pop()+'?autoplay=1&rel=0'];
  if (u.hostname==='www.instagram.com' && /^\/(tv|p|reel)\/[\w-]+/.test(u.pathname))
    return ['Instagram','https://www.instagram.com/p/'+u.pathname.split('/')[2]+'/embed/'];
  if(u.hostname==='vimeo.com'){
    const [,id,hash]=u.pathname.split('/');
    return ['Vimeo','https://player.vimeo.com/video/'+id+'?'+(hash?'h='+hash+'&':'')+'autoplay=1&playsinline=1&dnt=1'];
  }
};
const entries = Array.from(document.querySelectorAll('.watch,.frame,.play')).filter(a=>format(a));
entries.forEach(link=>{
  link.removeAttribute('target');
  link.setAttribute('aria-haspopup','dialog');
  link.addEventListener('click',evt=>{
    if(evt.metaKey||evt.ctrlKey||evt.shiftKey||evt.altKey)return;
    evt.preventDefault();
    const [platform,url] = format(link);
    const title = link.closest('article')?.querySelector('h3')?.textContent || link.querySelector('b')?.textContent || 'Showreel · 2017';
    caption.textContent=title;
    external.href=link.href;
    external.textContent=platform==='TikTok'?(document.documentElement.lang==='hu'?'Megnyitás a TikTokon ↗':'Watch on TikTok ↗'):platform==='Instagram'?(document.documentElement.lang==='hu'?'Megnyitás az Instagramon ↗':'Watch on Instagram ↗'):platform+' ↗';
    backup.hidden=!link.href.includes('/215658251');
    cinema.classList.toggle('vertical',platform==='TikTok');
    cinema.classList.toggle('instagram',platform==='Instagram');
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
cinema.addEventListener('close',()=>screenBox.replaceChildren());
