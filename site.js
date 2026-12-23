const m=document.querySelector('.menu'),n=document.getElementById('nav');
m.onclick=()=>m.setAttribute('aria-expanded',n.classList.toggle('open'));
const z=[...document.querySelectorAll('[data-zoom]')];
if(z.length&&window.HTMLDialogElement){
  const d=document.createElement('dialog');d.setAttribute('aria-label','Larger view');
  d.innerHTML='<img alt=""><p></p><div class="ctl"><button data-s="-1">Back</button><button data-s="0">Close</button><button data-s="1">Next</button></div>';
  document.body.append(d);let i=0;const im=d.querySelector('img'),p=d.querySelector('p');
  const show=k=>{i=(k+z.length)%z.length;const a=z[i],s=a.querySelector('img'),t=a.querySelector('.t');im.src=a.href;im.alt=s.alt;
    p.textContent=t?t.textContent:'';if(a.dataset.ask){const l=document.createElement('a');l.href=a.dataset.ask;l.textContent='Ask about this painting';if(t)p.append(' · ');p.append(l)}};
  z.forEach((a,k)=>a.addEventListener('click',e=>{if(e.metaKey||e.ctrlKey)return;e.preventDefault();show(k);d.showModal();document.body.style.overflow='hidden'}));
  d.addEventListener('close',()=>document.body.style.overflow='');
  d.addEventListener('click',e=>{const s=e.target.dataset&&e.target.dataset.s;if(s==='0'||e.target===d)d.close();else if(s)show(i+ +s)});
  d.addEventListener('keydown',e=>{if(e.key==='ArrowRight')show(i+1);if(e.key==='ArrowLeft')show(i-1)});
  let x=0;d.addEventListener('touchstart',e=>x=e.touches[0].clientX,{passive:true});d.addEventListener('touchend',e=>{const q=e.changedTouches[0].clientX-x;if(Math.abs(q)>50)show(i+(q<0?1:-1))});
  if(z.length<2)d.querySelectorAll('[data-s="1"],[data-s="-1"]').forEach(b=>b.remove());
}
