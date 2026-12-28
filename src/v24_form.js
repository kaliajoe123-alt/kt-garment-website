// v24: one order = a list of items; each item keeps its own fabric, colours, logo, sizes per colour
const FILM='ພິມຟີມ DTF',CAP='ໝວກ',APR='ຜ້າກັນເປື້ອນ',OWN=/^(ຮັບປັກ|ພິມຟີມ|ປັກຍ່ອຍ)/,PLAIN=/^(ໝວກ|ຜ້າກັນເປື້ອນ)$/;
const UN=t=>t===CAP?'ໃບ':t===APR?'ຜືນ':t===FILM?'ແຜ່ນ':'ໂຕ';
const $i=x=>document.getElementById(x);
// logo positions, each with its own method
const PL={'':['ໜ້າເອິກຊ້າຍ','ໜ້າເອິກຂວາ','ແຂນຊ້າຍ','ແຂນຂວາ','ຫຼັງ'],[CAP]:['ດ້ານໜ້າ','ດ້ານຊ້າຍ','ດ້ານຂວາ','ດ້ານຫຼັງ'],[APR]:['ໜ້າເອິກ','ກະເປົ໋າ']},MET=[['','ບໍ່ໃສ່'],['ປັກ','ປັກ'],['ສະກີນ/DTF','ສະກີນ/DTF']];
const posL=()=>PL[typeV()]||PL[''];
let posK=null;
function drawPos(){const k=PL[typeV()]?typeV():'';if(k===posK)return;posK=k;
 $i('of-pos').innerHTML=posL().map((p,i)=>`<div class="pr"><span>${p}</span><div class="seg" role="radiogroup" aria-label="${p}">${MET.map(m=>`<label><input type="radio" name="p${i}" value="${m[0]}"${m[0]?'':' checked'}>${m[1]}</label>`).join('')}</div></div>`).join('')}
const posV=i=>(f.querySelector('input[name=p'+i+']:checked')||{}).value||'';
// sizes: Q[colour][w|m|u][size]; QT[colour] = total when sizes are not known. Colour '' = no swatch picked
const SZ={w:['XXS','XS','S','M','L','XL','2XL','3XL','4XL','5XL','6XL','7XL','8XL','9XL'],m:['XS','S','M','L','XL','2XL','3XL','4XL','5XL','6XL','7XL','8XL','9XL']},MAIN=['S','M','L','XL','2XL','3XL'],GN={w:'ຜູ້ຍິງ',m:'ຜູ້ຊາຍ',u:'ໄຊສ໌ເສື້ອຢືດ'};
SZ.u=['S','M','L','XL','2XL','3XL','4XL','5XL']; // T-shirts: one size range, not split women/men (Joe 22-12-2026)
const MAXQ=99999,INT=/^\d{1,5}$/;
let Q={},QT={},ac='',prev=[''];
const szw=$i('of-szw'),tot=$i('of-tot'),qIn=$i('of-q');
const GS=()=>{const t=typeV();return t==='ເສື້ອຢືດ'?['u']:t&&!OWN.test(t)&&!PLAIN.test(t)?['w','m']:[]};
const cols=()=>TF[typeV()]?[...f.querySelectorAll('input[name=cl]:checked')].map(x=>x.value):[];
const keys=()=>{const c=cols();return c.length?c:['']};
const sumG=(k,g)=>Object.values((Q[k]||{})[g]||{}).reduce((a,b)=>a+b,0),sumS=k=>GS().reduce((a,g)=>a+sumG(k,g),0),sumK=k=>sumS(k)||(INT.test(QT[k]||'')?+QT[k]:0),sumAll=()=>keys().reduce((a,k)=>a+sumK(k),0);
const setQ=(k,g,z,n)=>{const o=(Q[k]=Q[k]||{});o[g]=o[g]||{};if(n)o[g][z]=n;else delete o[g][z]};
// one colour swapped for another: its sizes move along
function syncCols(){const nk=keys();
 if(nk.join('|')!==prev.join('|')){
  if(nk[0]===''&&prev.length>1){ // fabric changed: its colours are gone, keep every piece by adding the sizes together
   const a={},ks=prev;let left=0;for(const k of ks){for(const g in Q[k]||{})for(const z in Q[k][g]){(a[g]=a[g]||{})[z]=(a[g][z]||0)+Q[k][g][z]}if(!sumS(k))left+=sumK(k);delete Q[k];delete QT[k]}
   Q['']=a;QT['']=!sumS('')&&left?String(left):'';prev=['']}const mv=(a,b)=>{Q[b]=Q[a]||{};QT[b]=QT[a]||'';delete Q[a];delete QT[a]};
  if(nk.length===1||prev.join()===''){const from=prev.find(k=>!nk.includes(k)&&(sumS(k)||QT[k]));if(from!=null&&!sumS(nk[0])&&!QT[nk[0]])mv(from,nk[0])}
  prev=nk}
 if(!nk.includes(ac))ac=nk[0]}
const swOf=k=>((FC[fab.value]||[]).find(c=>cl(c)===k)||[])[2]||'transparent';
function marks(){ // numbers only, so typing never loses the cursor
 for(const e of szw.querySelectorAll('[data-sum]'))e.textContent=sumG(ac,e.dataset.sum)+' ໂຕ';
 for(const e of szw.querySelectorAll('[data-ct]'))e.textContent=sumK(e.dataset.ct);
 for(const e of szw.querySelectorAll('.sz')){const x=e.querySelector('input');e.classList.toggle('on',!!((Q[ac]||{})[x.dataset.g]||{})[x.dataset.z])}
 const t=sumAll(),un=f.elements.qun.checked;tot.textContent=t&&GS().length?'ລວມ '+t+' ໂຕ':'';
 qIn.disabled=un||!!sumS(ac);qIn.value=qIn.disabled?'':QT[ac]||'';
 for(const n of ['fq','fm'])f.elements[n].disabled=un;
}
function drawSz(){
 syncCols();const ks=keys(),many=ks.length>1&&GS().length>0;
 szw.innerHTML=(many?`<p class="hint">ກົດແຕ່ລະສີ ແລ້ວໃສ່ໄຊສ໌ຂອງສີນັ້ນ.</p><div class="ct" role="group" aria-label="ສີເສື້ອ">${ks.map(k=>`<button type="button" data-c="${esc(k)}" aria-pressed="${k===ac}"><i style="background:${swOf(k)}"></i><span>${esc(k)}</span><em data-ct="${esc(k)}"></em></button>`).join('')}</div>`:'')
 +GS().map(g=>{const all=szw.dataset['x'+g]==='1',q=(Q[ac]||{})[g]||{};return `<div class="szb"><div class="szh">${GN[g]}<span data-sum="${g}"></span></div><div class="szg">${SZ[g].filter(z=>all||MAIN.includes(z)||q[z]).map(z=>`<div class="sz"><button type="button" data-g="${g}" data-z="${z}" data-d="-1" aria-label="${GN[g]} ${z} −">−</button><label><b>${z}</b><input type="text" inputmode="numeric" autocomplete="off" maxlength="5" placeholder="0" data-g="${g}" data-z="${z}" value="${q[z]||''}" aria-label="${GN[g]} ${z}"></label><button type="button" data-g="${g}" data-z="${z}" data-d="1" aria-label="${GN[g]} ${z} +">+</button></div>`).join('')}</div><button type="button" class="more" data-x="${g}">${all?'ສະແດງແຕ່ໄຊສ໌ຫຼັກ':g==='u'?'+ ໄຊສ໌ໃຫຍ່ (4XL–5XL)':'+ ໄຊສ໌ນ້ອຍ / ໃຫຍ່ກວ່ານີ້ (XXS–9XL)'}</button></div>`}).join('');
 $i('of-ql').textContent=many?'ຍັງບໍ່ຮູ້ໄຊສ໌ຂອງສີນີ້? ໃສ່ຈຳນວນລວມ (ໂຕ)':GS().length?'ຍັງບໍ່ຮູ້ໄຊສ໌? ໃສ່ຈຳນວນລວມ (ໂຕ)':PLAIN.test(typeV())?'ຈຳນວນ *':'ຈຳນວນ (ໂຕ) *';
 marks();
}
const NB='ກະລຸນາໃສ່ຈຳນວນເປັນຕົວເລກເຕັມ';
const badSz=()=>[...szw.querySelectorAll('.sz input')].find(x=>x.value.trim()&&!INT.test(x.value.trim()));
szw.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;
 if(b.dataset.x||b.dataset.c!=null){const bad=badSz();if(bad){fail(NB,bad.closest('.szb'),bad);return}
  if(b.dataset.x)szw.dataset['x'+b.dataset.x]=szw.dataset['x'+b.dataset.x]==='1'?'0':'1';else ac=b.dataset.c;
  drawSz();const nb=b.dataset.x?szw.querySelector(`[data-x="${b.dataset.x}"]`):[...szw.querySelectorAll('[data-c]')].find(x=>x.dataset.c===ac);if(nb)nb.focus({preventScroll:true});save();return}
 const {g,z}=b.dataset,n=Math.min(MAXQ,Math.max(0,(((Q[ac]||{})[g]||{})[z]||0)+(+b.dataset.d)));
 f.elements.qun.checked=false;setQ(ac,g,z,n);b.parentNode.querySelector('input').value=n||'';clr();marks();save()});
szw.addEventListener('focusin',e=>{if(e.target.matches('.sz input'))e.target.select()});
szw.addEventListener('input',e=>{const x=e.target;if(!x.dataset.z)return;const v=x.value.trim();setQ(ac,x.dataset.g,x.dataset.z,INT.test(v)?+v:0);if(v)f.elements.qun.checked=false;marks()});
qIn.addEventListener('input',()=>{QT[ac]=qIn.value.trim();const v=qIn.value;marks();if(!qIn.disabled)qIn.value=v});
function drawType(){
 const t=typeV(),own=OWN.test(t),g=GS(),film=t===FILM;
 $i('of-new').hidden=!t||own;$i('of-szs').hidden=!g.length;
 $i('of-slw').hidden=PLAIN.test(t);$i('of-logo').hidden=film;$i('of-film').hidden=!film;$i('of-qw').hidden=film;
 for(const id of ['of-fabw','of-swl','of-sw','of-swh'])$i(id).hidden=!TF[t];
 $i('of-coll').textContent=TF[t]?(t==='ເສື້ອຢືດ'?'ສີອື່ນ ຫຼື ແຕ່ງສີ':'ສີອື່ນ ຫຼື ແຕ່ງສີ ຄໍ / ແຂນ'):'ສີ';
 $i('of-col').placeholder=t==='ເສື້ອຢືດ'||PLAIN.test(t)?'ເຊັ່ນ: ກົມທ່າ':'ເຊັ່ນ: ກົມທ່າ, ຄໍ ແລະ ຂອບແຂນ ຂາວ';
 for(const k in Q)for(const x of ['w','m','u'])if(!g.includes(x))delete Q[k][x];
 drawFab();drawPos();drawSz();
}
// messages sit next to the field that needs them
const clr=()=>{err.textContent='';f.querySelectorAll('.bad').forEach(x=>x.classList.remove('bad'));f.querySelectorAll('[aria-invalid]').forEach(x=>{x.removeAttribute('aria-invalid');x.removeAttribute('aria-describedby')})};
const fail=(m,box,inp)=>{clr();box.after(err);err.textContent=m;box.classList.add('bad');inp.setAttribute('aria-invalid','true');inp.setAttribute('aria-describedby','of-err');inp.focus({preventScroll:true});box.scrollIntoView({block:'center',behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'})};
// ---- items ----
const ORDER=['d','nm','ph','nt'],named=()=>[...f.elements].filter(x=>x.name),itemF=()=>named().filter(x=>!ORDER.includes(x.name));
const val=n=>(f.elements[n]&&f.elements[n].value||'').trim();
let ITEMS=[],ed=-1,sent='';
const raw=()=>{const o={};for(const x of itemF())if(/radio|checkbox/.test(x.type)){if(x.checked)(o[x.name]=o[x.name]||[]).push(x.value)}else if(x.value&&x.name!=='q')o[x.name]=x.value;return JSON.parse(JSON.stringify({o,Q,QT}))};
function put(r){ // empty r = clean form
 const o=r&&r.o||{},set=()=>{for(const x of itemF()){const v=o[x.name];if(/radio|checkbox/.test(x.type))x.checked=v?v.includes(x.value):/^p\d$/.test(x.name)&&!x.value;else if(x!==fab&&x!==qIn)x.value=v||''}};
 Q={};QT={};ac='';prev=[''];set();posK=null;drawType();fab.value=o.fab||'';fab.dataset.p=fab.value;drawSw();set();
 if(r){const c=JSON.parse(JSON.stringify(r));Q=c.Q||{};QT=c.QT||{}}prev=keys();ac=prev[0];drawSz()}
// what is missing? returns [message, box, field] or null
function missing(){
 const t=typeV(),tb=f.querySelector('[data-n=type]'),un=f.elements.qun.checked;
 if(!t)return ['ກະລຸນາເລືອກຊະນິດ',tb,tb.querySelector('input')];
 const bs=badSz();if(bs&&GS().length)return [NB,bs.closest('.szb'),bs];
 if(t===FILM){const a=f.elements.fq,b=f.elements.fm,x=val('fq'),y=val('fm');if(un)return null;
  if(x&&!(INT.test(x)&&+x))return [NB,a,a];if(y&&!(/^\d{1,4}([.,]\d{1,2})?$/.test(y)&&parseFloat(y.replace(',','.'))>0))return ['ກະລຸນາໃສ່ແມັດເປັນຕົວເລກ',b,b];
  return x||y?null:['ກະລຸນາໃສ່ຈຳນວນແຜ່ນ ຫຼື ຈຳນວນແມັດ',b,b]}
 if(un)return null;
 for(const k of keys()){if(sumS(k))continue;const v=QT[k]||'';if(INT.test(v)&&+v)continue;
  if(k!==ac){ac=k;drawSz()}
  return [v?NB:keys().length>1&&GS().length?'ສີນີ້ຍັງບໍ່ມີຈຳນວນ. ໃສ່ໄຊສ໌, ຈຳນວນ ຫຼື ເອົາສີອອກ':GS().length?'ກະລຸນາເລືອກໄຊສ໌, ໃສ່ຈຳນວນ ຫຼື ໝາຍ "ຍັງບໍ່ຮູ້ຈຳນວນ"':'ກະລຸນາໃສ່ຈຳນວນ ຫຼື ໝາຍ "ຍັງບໍ່ຮູ້ຈຳນວນ"',qIn,qIn]}
 return null}
const zs=(k,g)=>SZ[g].filter(z=>((Q[k]||{})[g]||{})[z]).map(z=>z+' '+Q[k][g][z]).join(', ');
function build(){ // the form as plain data: r = to edit again, L = message lines, s = short parts for the list, n = pieces
 const t=typeV(),own=OWN.test(t),un=f.elements.qun.checked,L=[],s=[],ks=GS().length?keys():[''],c=cols(),many=ks.length>1,u=UN(t),n=t===FILM?(un?0:+val('fq')||0):un?0:sumAll();
 if(!own){if(TF[t]){L.push('• ຜ້າ: '+(val('fab')||'ບໍ່ແນ່ໃຈ, ຊ່ວຍແນະນຳ'));if(val('fab'))s.push(val('fab'))}
  const sl=(f.querySelector('input[name=sleeve]:checked')||{}).value;if(sl&&!PLAIN.test(t)){L.push('• ແຂນ: '+sl);s.push(sl)}
  if(c.length){L.push('• ສີເສື້ອ: '+c.join(', '));s.push(...c)}
  if(val('col')){L.push((TF[t]?'• ສີອື່ນ / ແຕ່ງສີ: ':'• ສີ: ')+val('col'));s.push(val('col'))}}
 if(t!==FILM){const pos=posL().map((p,i)=>posV(i)?p+' '+posV(i):'').filter(Boolean).join(', '),help=f.elements.logohelp.checked;
  if(pos)L.push('• ໂລໂກ້: '+pos+(help?' (ຊ່ວຍແນະນຳຕື່ມ)':''));else if(help)L.push('• ໂລໂກ້: ບໍ່ແນ່ໃຈ, ຊ່ວຍແນະນຳ');else if(f.elements.nologo.checked)L.push('• ໂລໂກ້: ບໍ່ໃສ່')}
 else{if(val('fs'))L.push('• ຂະໜາດລາຍ: '+val('fs'));if(!un){if(val('fq'))L.push('• ຈຳນວນ: '+ +val('fq')+' ແຜ່ນ');if(val('fm')){L.push('• ຄວາມຍາວຟີມ: '+val('fm')+' ແມັດ');s.push(val('fm')+' ແມັດ')}}}
 if(un)L.push('• ຈຳນວນ: ຍັງບໍ່ຮູ້');
 else if(t!==FILM){
  if(many)for(const k of ks){const a=GS().filter(g=>sumG(k,g)).map(g=>({w:'ຍິງ ',m:'ຊາຍ ',u:''}[g])+zs(k,g)).join(' / ');L.push('• '+k+' = '+sumK(k)+' ໂຕ ('+(a||'ຍັງບໍ່ຮູ້ໄຊສ໌')+')')}
  else{const k=ks[0];if(sumG(k,'w'))L.push('• ຍິງ '+sumG(k,'w')+' ໂຕ: '+zs(k,'w'));if(sumG(k,'m'))L.push('• ຊາຍ '+sumG(k,'m')+' ໂຕ: '+zs(k,'m'));if(sumG(k,'u'))L.push('• ໄຊສ໌: '+zs(k,'u'))}
  L.push('• ຈຳນວນລວມ: '+n+' '+u+(many||!GS().length||sumS(ks[0])?'':' (ຍັງບໍ່ຮູ້ໄຊສ໌)'))}
 if(val('ino'))L.push('• ລາຍລະອຽດ: '+val('ino').replace(/\s*\n\s*/g,' / '));
 s.push(un?'ຍັງບໍ່ຮູ້ຈຳນວນ':n?n+' '+u:'');
 return {r:raw(),t,L,s:s.filter(Boolean),n,u}}
// several items: shorter lines, so the WhatsApp link stays short
const short=l=>l.replace('• ','- ').replace('- ແຂນ: ','- ').replace('ຈຳນວນລວມ: ','ລວມ: ');
const smooth=()=>matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth';
function drawItems(){
 const n=ITEMS.length,box=$i('of-list');box.hidden=!n;
 box.innerHTML=n?`<b class="lh">ລາຍການທີ່ເພີ່ມແລ້ວ</b><ol>${ITEMS.map((x,i)=>`<li${i===ed?' class="ed"':''}><div><b>${esc(x.t)}</b><p>${x.s.map(p=>`<span>${esc(p)}</span>`).join('')}</p></div>${i===ed?'<em>ກຳລັງແກ້ໄຂ</em>':`<button type="button" data-e="${i}">ແກ້ໄຂ</button><button type="button" data-r="${i}" aria-label="ລຶບລາຍການ">✕</button>`}</li>`).join('')}</ol>`:'';
 const t=typeV();$i('of-cur').hidden=!n;$i('of-cur').textContent=ed>=0?'ແກ້ໄຂລາຍການທີ '+(ed+1):'ລາຍການທີ '+(n+1);
 $i('of-curh').hidden=!n||!!t;$i('of-cancel').hidden=!n||!t;
 $i('of-add').textContent=ed>=0?'ບັນທຶກລາຍການນີ້':'+ ເພີ່ມລາຍການອື່ນ';$i('of-addw').hidden=!t;
 f.querySelectorAll('.nx').forEach(e=>e.hidden=!t);
 const c=n+(t&&ed<0?1:0);$i('of-sn').textContent=c>1?c+' ລາຍການ':''}
function keep(){const x=build();if(ed>=0)ITEMS[ed]=x;else ITEMS.push(x);ed=-1;put();clr();drawItems();save()}
$i('of-add').addEventListener('click',()=>{const m=missing();if(m){fail(...m);return}keep();$i('of-list').scrollIntoView({block:'start',behavior:smooth()});f.querySelector('input[name=type]').focus({preventScroll:true})});
$i('of-cancel').addEventListener('click',()=>{ed=-1;put();clr();drawItems();save();$i('of-list').scrollIntoView({block:'start',behavior:smooth()})});
$i('of-list').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;
 if(b.dataset.r!=null){const i=+b.dataset.r;ITEMS.splice(i,1);if(ed>i)ed--;clr();drawItems();save();return}
 let i=+b.dataset.e;if(typeV()){const m=missing();if(m){fail(...m);return}keep()}
 ed=i;put(ITEMS[i].r);drawItems();save();$i('of-cur').scrollIntoView({block:'start',behavior:smooth()})});
let had=0;
// "no logo" and a chosen spot cannot both be true
f.addEventListener('change',e=>{const n=e.target.name,E=f.elements;
 if(n==='type'){drawType();drawItems()}
 if(n==='fab'&&had)swh.textContent='ປ່ຽນຜ້າແລ້ວ, ກະລຸນາເລືອກສີໃໝ່ ແລະ ກວດຈຳນວນຄືນ.';had=cols().length;
 if(n==='cl'||n==='fab')drawSz();
 if(n==='qun'){if(E.qun.checked){Q={};QT={};E.fq.value=E.fm.value=''}drawSz()}
 if(n==='nologo'&&E.nologo.checked){E.logohelp.checked=false;f.querySelectorAll('#of-pos input[value=""]').forEach(x=>{x.checked=true})}
 if(n==='logohelp'&&E.logohelp.checked||/^p\d$/.test(n)&&e.target.value)E.nologo.checked=false});
// keep the order if the page reloads or another KT page is opened (this tab only)
const DK='kt-order2';
const save=()=>{try{const o={};for(const n of ORDER)o[n]=f.elements[n].value;sessionStorage.setItem(DK,JSON.stringify({o,c:raw(),I:ITEMS,ed,sent}))}catch(e){}};
f.addEventListener('keydown',e=>{if(e.key==='Enter'&&/^(text|tel|date|radio|checkbox)$/.test(e.target.type)){e.preventDefault();e.target.blur()}}); // Enter must not send a half-filled order
f.addEventListener('input',()=>{clr();save()});f.addEventListener('change',()=>{clr();save()});
const WA='https://wa.me/8562054463757?text=';
function showDone(){$i('of-pv').textContent=sent;const u=WA+encodeURIComponent(sent);$i('of-go').href=u;$i('of-long').hidden=u.length<7500;f.hidden=true;done.hidden=false;d.scrollTop=0}
const fresh=()=>{ITEMS=[];ed=-1;sent='';put();f.elements.nt.value='';f.elements.d.value='';clr();drawItems();save()};
put();
try{const D=JSON.parse(sessionStorage.getItem(DK)||'null');if(D){for(const n of ORDER)f.elements[n].value=D.o[n]||'';ITEMS=D.I||[];ed=D.ed<ITEMS.length?D.ed:-1;sent=D.sent||'';put(D.c)}}catch(e){ITEMS=[];ed=-1;sent='';put()}
drawItems();
// prefill from the other pages (?order&type=&fab=&p0..p4=&help=&nt=)
{const U=new URLSearchParams(location.search);if(U.has('order')){
 const t=(U.get('type')||'').replace('ຍືດ','ຢືດ'),r=t&&[...f.querySelectorAll('input[name=type]')].find(x=>x.value===t),more=U.get('fab')||U.get('p0')||U.get('nt')||U.get('help');
 if(r){if(sent)fresh();
  if(more||typeV()!==t){if(typeV()&&!missing())keep();else{ed=-1;put()}clr();r.checked=true;drawType()}
  const fb=U.get('fab');if(fb&&[...fab.options].some(o=>o.value===fb)){fab.value=fb;fab.dataset.p=fb;drawSw();drawSz()}
  posL().forEach((p,i)=>{const x=U.get('p'+i),q=x&&[...f.querySelectorAll('input[name=p'+i+']')].find(y=>y.value===x);if(q)q.checked=true});
  if(U.get('help'))f.elements.logohelp.checked=true;if(U.get('nt'))f.elements.nt.value=U.get('nt');drawItems();save()}
 history.replaceState(null,'',location.pathname+(U.get('lang')==='en'?'?lang=en':'')+location.hash);open()}}
$i('of-back').addEventListener('click',()=>{sent='';save();drawItems();f.hidden=false;done.hidden=true;d.scrollTop=0});
$i('of-again').addEventListener('click',()=>{fresh();f.hidden=false;done.hidden=true;d.scrollTop=0});
$i('of-copy').addEventListener('click',async()=>{const b=$i('of-copy');try{await navigator.clipboard.writeText(sent)}catch(e){const s=getSelection(),r=document.createRange();r.selectNodeContents($i('of-pv'));s.removeAllRanges();s.addRange(r);try{document.execCommand('copy')}catch(e){}}b.textContent='ຄັດລອກແລ້ວ ✓';setTimeout(()=>{b.textContent='ຄັດລອກຂໍ້ຄວາມ'},2500)});
f.addEventListener('submit',e=>{
 e.preventDefault();
 if(typeV()||!ITEMS.length){const m=missing();if(m){fail(...m);return}}
 const ph=val('ph');if(ph.replace(/\D/g,'').length<8){fail('ກະລຸນາໃສ່ເບີໂທ',f.elements.ph,f.elements.ph);return}
 if(typeV())keep();clr();
 const L=['ສະບາຍດີ KT GARMENT (ຈາກເວັບ), ຢາກສັ່ງເຮັດເສື້ອເດີ',''],n=ITEMS.length;
 if(n===1)L.push('• ຊະນິດ: '+ITEMS[0].t,...ITEMS[0].L);
 else{ITEMS.forEach((x,i)=>L.push('ລາຍການ '+(i+1)+': '+x.t,...x.L.map(short),''));
  const by={};for(const x of ITEMS)if(x.n)by[x.u]=(by[x.u]||0)+x.n;
  L.push('ລວມ '+n+' ລາຍການ'+(Object.keys(by).length?': '+Object.entries(by).map(([u,c])=>c+' '+u).join(', '):''))}
 if(val('d')){const [y,mo,da]=val('d').split('-');L.push('• ຕ້ອງການໃຊ້: '+da+'/'+mo+'/'+y)}
 L.push('','• ຊື່: '+(val('nm')||'-'),'• ເບີໂທ: '+ph);
 if(val('nt'))L.push('• ໝາຍເຫດ: '+val('nt'));
 sent=L.join('\n');save();showDone();window.open(WA+encodeURIComponent(sent),'_blank','noopener');
});
}
