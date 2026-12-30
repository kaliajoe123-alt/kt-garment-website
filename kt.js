// tap a work photo to enlarge it; filter buttons on /portfolio (v27)
(()=>{const F=[...document.querySelectorAll('.gal figure')];if(!F.length)return;
const d=document.createElement('dialog');d.className='klb';d.setAttribute('aria-label','ເບິ່ງຮູບໃຫຍ່');
d.innerHTML='<img alt=""><div><button type="button" aria-label="ຮູບກ່ອນ">‹</button><b></b><button type="button" aria-label="ຮູບຕໍ່ໄປ">›</button></div><div><a class="btn wa" target="_blank" rel="noopener">ຢາກໄດ້ແບບນີ້</a><button type="button">ປິດ ✕</button></div>';
document.body.append(d);const im=d.querySelector('img'),t=d.querySelector('b'),a=d.querySelector('a'),[p,n,x]=d.querySelectorAll('button');let L=[],i=0,x0=null;
const show=k=>{i=(k+L.length)%L.length;const s=L[i].querySelector('img'),c=L[i].querySelector('figcaption'),u=s.getAttribute('src').replace('/t/','/').replace('.webp','.jpg'),name=(c.firstChild.textContent||'').trim();im.src=u;im.alt=s.alt;t.textContent=name;p.style.visibility=n.style.visibility=L.length>1?'':'hidden';
a.href='https://wa.me/8562054463757?text='+encodeURIComponent('ສະບາຍດີ KT GARMENT (ຈາກເວັບ), ຢາກໄດ້ແບບນີ້: '+name+'\nhttps://ktgarment.com'+u)};
const open=f=>{L=[...f.closest('.gal').querySelectorAll('figure')];show(L.indexOf(f));d.showModal();history.pushState({ktlb:1},'')};
F.forEach(f=>{f.tabIndex=0;f.setAttribute('role','button');f.onclick=()=>open(f);f.onkeydown=e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();open(f)}}});
p.onclick=()=>show(i-1);n.onclick=()=>show(i+1);x.onclick=()=>d.close();d.onclick=e=>{if(e.target===d)d.close()};
d.onkeydown=e=>{if(e.key==='ArrowLeft')show(i-1);if(e.key==='ArrowRight')show(i+1)};
d.addEventListener('close',()=>{if(history.state&&history.state.ktlb)history.back()});addEventListener('popstate',()=>{if(d.open)d.close()});
im.addEventListener('touchstart',e=>{x0=e.touches.length===1?e.touches[0].clientX:null},{passive:true});im.addEventListener('touchend',e=>{if(x0===null)return;const m=e.changedTouches[0].clientX-x0;if(Math.abs(m)>45&&L.length>1)show(i+(m<0?1:-1));x0=null});
const C=document.getElementById('pfc');if(C){const S=[...document.querySelectorAll('[data-g]')];C.hidden=false;C.onclick=e=>{const b=e.target.closest('button');if(!b)return;C.querySelectorAll('button').forEach(q=>q.setAttribute('aria-pressed',q===b));S.forEach(s=>s.hidden=b.dataset.f!=='all'&&s.dataset.g!==b.dataset.f)}}
})();
