
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const drawer=$('#drawer'),menuBtn=$('#menuBtn');
function setDrawer(open){drawer.classList.toggle('open',open);drawer.setAttribute('aria-hidden',!open);menuBtn.setAttribute('aria-expanded',open)}
menuBtn?.addEventListener('click',()=>setDrawer(true));$('#drawerClose')?.addEventListener('click',()=>setDrawer(false));
document.addEventListener('keydown',e=>{if(e.key==='Escape')setDrawer(false)});
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.12});
$$('.reveal').forEach(el=>io.observe(el));
$$('.ba input').forEach(r=>{const box=r.closest('.ba'),before=box.querySelector('.ba-before'),img=before.querySelector('img');
function sync(){before.style.width=r.value+'%';img.style.width=box.clientWidth+'px'}r.addEventListener('input',sync);addEventListener('resize',sync);sync()});
$$('.filter-btn').forEach(b=>b.addEventListener('click',()=>{$$('.filter-btn').forEach(x=>x.classList.remove('active'));b.classList.add('active');
$$('#transGrid .card').forEach(c=>c.style.display=(b.dataset.filter==='all'||c.dataset.cat===b.dataset.filter)?'':'none')}));
const toTop=$('#toTop');addEventListener('scroll',()=>toTop.classList.toggle('show',scrollY>600),{passive:true});
toTop?.addEventListener('click',()=>scrollTo({top:0,behavior:'smooth'}));
$$('form[data-form]').forEach(f=>f.addEventListener('submit',e=>{e.preventDefault();
if(!f.checkValidity()){f.reportValidity();return}
const data=Object.fromEntries(new FormData(f).entries());const msg=f.parentElement.querySelector('.form-msg')||f.querySelector('.form-msg');
const summary=Object.entries(data).filter(([k])=>k!=='consent').map(([k,v])=>k+': '+v).join('\n');
if(msg)msg.textContent='Thank you. Your '+f.dataset.form+' enquiry is prepared and validated. Copy this summary if you need it:\n'+summary;
f.reset()}));
const sf=$('#searchForm');
if(sf){let idx=[];fetch('/assets/search-index.json').then(r=>r.json()).then(d=>{idx=d;render(new URLSearchParams(location.search).get('q')||'')});
function render(q){const box=$('#searchResults');const hits=idx.filter(x=>(x.title+' '+x.desc+' '+x.section).toLowerCase().includes(q.toLowerCase()));
box.innerHTML=hits.length?hits.map(x=>`<a href="${x.url}"><strong>${x.title}</strong><span>${x.section} · ${x.desc}</span></a>`).join(''):'<p>No matches yet. Try kitchen, bathroom, flooring, windows or roof.</p>'}
sf.addEventListener('submit',e=>{e.preventDefault();render($('#q').value)});$('#q').addEventListener('input',e=>render(e.target.value))}
