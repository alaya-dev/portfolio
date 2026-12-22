const rtl=document.documentElement.dir==='rtl'?-1:1,smooth=matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth';
document.querySelectorAll('.reel').forEach(r=>{const s=r.querySelector('.strip'),c=r.querySelector('.ctl'),[a,b]=c.children;
const u=()=>{const m=s.scrollWidth-s.clientWidth,x=Math.abs(s.scrollLeft);c.hidden=m<8;a.disabled=x<8;b.disabled=x>m-8};
c.addEventListener('click',e=>{const t=e.target.closest('button');if(t)s.scrollBy({left:t.dataset.d*rtl*s.clientWidth*.7,behavior:smooth})});s.addEventListener('scroll',u,{passive:true});new ResizeObserver(u).observe(s);addEventListener('load',u);u()});
const d=document.querySelector('dialog'),im=d.querySelector('img'),cap=d.querySelector('p');let L=[],n=0;
const show=k=>{n=(k+L.length)%L.length;const t=L[n].querySelector('img');im.src=L[n].href;im.alt=t.alt;cap.textContent=L[n].nextElementSibling.textContent};
document.addEventListener('click',e=>{const a=e.target.closest('.zoom');if(a&&!e.ctrlKey&&!e.metaKey){e.preventDefault();L=[...a.closest('article').querySelectorAll('.zoom')];show(L.indexOf(a));d.showModal()}});
d.addEventListener('click',e=>{const b=e.target.closest('button');if(b&&b.dataset.d)show(n+ +b.dataset.d);else if(b||e.target===d)d.close()});
d.addEventListener('keydown',e=>{if(e.key==='ArrowRight')show(n+rtl);if(e.key==='ArrowLeft')show(n-rtl)});
