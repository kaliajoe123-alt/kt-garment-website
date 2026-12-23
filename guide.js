// v16 /guide: 5-question helper. Rules: polo fabrics from KT polo fabric guide (13-11-2026, Joe 14-11: budget -> Polyester);
// T-shirt fabrics from KT colour cards. No prices. Sends to the order form on / (?order&type=&fab=&p0..p4=&help=&nt=).
(()=>{
const el=document.getElementById('pick');if(!el)return;
const POLO='ເສື້ອໂປໂລ',TEE='ເສື້ອຢືດ',OWN='ຮັບປັກ/ພິມ ໃສ່ເສື້ອຂອງລູກຄ້າເອງ',EMB='ປັກ',DTF='ສະກີນ/DTF';
const esc=t=>String(t).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const A={};let i=0;
const Q=[
 {k:'use',q:'ເອົາເສື້ອໄປໃຊ້ເຮັດຫຍັງ?',o:[
  ['staff','ພະນັກງານ / ຢູນິຟອມ','ຫ້ອງການ, ທະນາຄານ, ອົງກອນ'],
  ['event','ງານກິດຈະກຳ / ງານລ້ຽງ','ງານບຸນ, ສຳມະນາ, ງານລ້ຽງທ້າຍປີ'],
  ['team','ທີມກິລາ / ກຸ່ມ','ທີມບານ, ຊົມລົມ, ລຸ້ນ'],
  ['shop','ຮ້ານຄ້າ / ຄາເຟ່','ພະນັກງານຮ້ານ, ແບຣນຂອງຮ້ານ'],
  ['own','ມີເສື້ອແລ້ວ ຢາກໃຫ້ປັກ/ພິມ','ເອົາເສື້ອ ຫຼື ສິນຄ້າມາເອງ']]},
 {k:'type',q:'ຢາກໄດ້ເສື້ອແບບໃດ?',skip:()=>A.use==='own',o:[
  [POLO,'ເສື້ອໂປໂລ','ມີຄໍປົກ ເບິ່ງສຸພາບ'],
  [TEE,'ເສື້ອຢືດ','ຄໍມົນ ໃສ່ສະບາຍ'],
  ['?','ບໍ່ແນ່ໃຈ','ໃຫ້ເຮົາເລືອກໃຫ້']]},
 {k:'fab',q:()=>shirt()===TEE?'ຢາກໄດ້ເນື້ອຜ້າແບບໃດ?':'ຢາກໄດ້ເນື້ອຜ້າແບບໃດ?',skip:()=>A.use==='own',o:()=>shirt()===TEE?[
  ['Semi-Comb 32','ນຸ້ມ ສະບາຍ ສີໃຫ້ເລືອກຫຼາຍ','Semi-Comb 32'],
  ['Comb 32','ນຸ້ມທີ່ສຸດ ເກຣດສູງ','Comb 32'],
  ['TC','ທົນ ບໍ່ຍັບ ຊັກເລື້ອຍ','TC'],
  ['?','ບໍ່ແນ່ໃຈ','ໃຫ້ເຮົາເລືອກໃຫ້']]:[
  ['Cotton Poly','ໜາພໍດີ ຊັບເຫື່ອ ເບິ່ງທາງການ','Cotton Poly'],
  ['Polyester','ບາງ ເບົາ ແຫ້ງໄວ ຫຼື ງົບປະຢັດ','Polyester'],
  ['TC Lacoste','ຄອດຕ້ອນ ໜ້າຜ້າມີລາຍ','TC Lacoste'],
  ['?','ບໍ່ແນ່ໃຈ','ໃຫ້ເຮົາເລືອກໃຫ້']]},
 {k:'how',q:'ຢາກໃຫ້ໂລໂກ້ອອກມາແບບໃດ?',o:[
  [EMB,'ປັກ','ເບິ່ງຫຼູຫຼາ ທົນ, ໂລໂກ້ນ້ອຍ'],
  [DTF,'ສະກີນ/DTF','ຫຼາຍສີ, ລາຍໃຫຍ່, ຮູບຖ່າຍ'],
  ['?','ບໍ່ແນ່ໃຈ','ໃຫ້ເຮົາແນະນຳ']]},
 {k:'where',q:'ໃສ່ໂລໂກ້ຈັກຈຸດ?',o:[
  ['c','ໜ້າເອິກຢ່າງດຽວ','ໜ້າເອິກຊ້າຍ'],
  ['cb','ໜ້າເອິກ + ຫຼັງ','ໂລໂກ້ໜ້າ, ຊື່ ຫຼື ລາຍໃຫຍ່ຫຼັງ'],
  ['csb','ໜ້າເອິກ + ແຂນ + ຫຼັງ','ຄົບທຸກຈຸດ'],
  ['?','ບໍ່ແນ່ໃຈ','ໃຫ້ເຮົາແນະນຳ']]},
 {k:'qty',q:'ປະມານຈັກໂຕ?',o:[['1–9','1–9 ໂຕ',''],['10–30','10–30 ໂຕ',''],['31–100','31–100 ໂຕ',''],['100+','ຫຼາຍກວ່າ 100 ໂຕ','']]}
];
const steps=()=>Q.filter(s=>!(s.skip&&s.skip()));
function shirt(){if(A.use==='own')return OWN;if(A.type&&A.type!=='?')return A.type;return A.use==='event'||A.use==='team'?TEE:POLO}
function fabric(){const s=shirt();if(s===OWN)return '';if(A.fab&&A.fab!=='?'&&((s===TEE)===['Semi-Comb 32','Comb 32','TC'].includes(A.fab)))return A.fab;return s===TEE?'Semi-Comb 32':'Cotton Poly'}
function method(){if(A.how&&A.how!=='?')return A.how;const s=shirt();return s===TEE?DTF:s===POLO?EMB:''}
function spots(){const w=A.where&&A.where!=='?'?A.where:(shirt()===TEE?'cb':'c'),m=method()||EMB,back=shirt()===TEE&&A.how!==EMB?DTF:m;
 const o={0:m};if(w.includes('s'))o[2]=m;if(w.includes('b'))o[4]=back;return o}
const PN=['ໜ້າເອິກຊ້າຍ','ໜ້າເອິກຂວາ','ແຂນຊ້າຍ','ແຂນຂວາ','ຫຼັງ'];
const WHY={'Cotton Poly':'ນຸ້ມ ຊັບເຫື່ອ ເບິ່ງທາງການ, ງາມທັງປັກ ແລະ ສະກີນ','Polyester':'ບາງ ເບົາ ແຫ້ງໄວ, ເໝາະງົບປະຢັດ','TC Lacoste':'ຄອດຕ້ອນ ໜ້າຜ້າມີລາຍແບບຄລາສສິກ',
 'Semi-Comb 32':'ນຸ້ມ ສະບາຍ ສີໃຫ້ເລືອກຫຼາຍ','Comb 32':'ນຸ້ມທີ່ສຸດ ເນື້ອລຽບ','TC':'ທົນ ບໍ່ຍັບ ຊັກເລື້ອຍໄດ້'};
const PH={[POLO]:[['g_cST_0','ST'],['g_r_vone','Vone Home Mart'],['g_c05_0','ANOUSITH EXPRESS']],[TEE]:[['g_r_toun','ເສື້ອທີມ TOUN'],['g_r_sky','Lao Skyway'],['g_r_phita','ຜີຕາໂຂນ']],
 [OWN]:[['g_r_tradeemb','ງານປັກ'],['g_r_jdb','JDB'],['s_print','ງານພິມ']]};
function q(){const s=steps()[i];return s}
function draw(){
 const S=steps();if(i>=S.length)return result();
 const s=S[i],o=typeof s.o==='function'?s.o():s.o,t=typeof s.q==='function'?s.q():s.q;
 el.innerHTML=`<p class="pg">ຂໍ້ ${i+1} / ${S.length}<span class="bar"><i style="width:${(i)/S.length*100}%"></i></span></p><h3 tabindex="-1">${esc(t)}</h3><div class="ch">${o.map(c=>`<button type="button" data-v="${esc(c[0])}" aria-pressed="${A[s.k]===c[0]}">${esc(c[1])}${c[2]&&c[2]!==c[1]?`<small>${esc(c[2])}</small>`:''}</button>`).join('')}</div>`+(i?`<div class="nv"><button type="button" data-b>← ກັບຄືນ</button></div>`:'');
}
function line(a,b,c){return `<li><b>${a}</b><span><strong>${esc(b)}</strong>${c?`<small>${esc(c)}</small>`:''}</span></li>`}
function result(){
 const s=shirt(),f=fabric(),m=method(),sp=spots(),own=s===OWN;
 const logo=Object.entries(sp).map(([k,v])=>PN[k]+' '+v).join(', ');
 const unsure=A.how==='?'||A.where==='?';
 const time=own?'ປະມານ 3–10 ມື້':s===POLO?'ໂປໂລຕັດຫຍິບໃໝ່ 14–21 ມື້':'ບອກວັນທີ່ຕ້ອງການ ເຮົາຈະກວດຄິວໃຫ້';
 const warn=f==='Polyester'&&Object.values(sp).includes(EMB)?'ຖ້າໂລໂກ້ມີລາຍລະອຽດຫຼາຍ ເຮົາອາດແນະນຳ DTF ແທນປັກ ເພາະຜ້າບາງ.':'';
 const nt=['ຈາກໜ້າແນະນຳ: '+({staff:'ພະນັກງານ/ຢູນິຟອມ',event:'ງານກິດຈະກຳ',team:'ທີມ',shop:'ຮ້ານຄ້າ/ຄາເຟ່',own:'ມີເສື້ອແລ້ວ'}[A.use]),'ຈຳນວນປະມານ '+A.qty+' ໂຕ'].join(' · ');
 const P=new URLSearchParams();P.set('order','');P.set('type',s);if(f)P.set('fab',f);for(const [k,v] of Object.entries(sp))P.set('p'+k,v);if(unsure)P.set('help','1');P.set('nt',nt);
 const msg=['ສະບາຍດີ KT GARMENT (ຈາກເວັບ), ຢາກໄດ້ເສື້ອຕາມທີ່ໜ້າແນະນຳ:','• '+(own?'ປັກ/ພິມ ໃສ່ເສື້ອຂອງຂ້ອຍເອງ':s+(f?' ຜ້າ '+f:'')),'• ໂລໂກ້: '+logo,'• ຈຳນວນປະມານ '+A.qty+' ໂຕ'].join('\n');
 el.innerHTML=`<p class="pg">ສຳເລັດ<span class="bar"><i style="width:100%"></i></span></p><h3 tabindex="-1">ແນະນຳສຳລັບທ່ານ</h3><ul class="rs">`
  +(own?line('ງານ','ປັກ/ພິມ ໃສ່ເສື້ອຂອງທ່ານ','ເອົາເສື້ອ ຫຼື ສິນຄ້າມາທີ່ໂຮງງານບ້ານໂພນເຄັງ'):line('ເສື້ອ',s,'')+line('ຜ້າ',f,WHY[f]||''))
  +line('ໂລໂກ້',logo,unsure?'ເຮົາຈະແນະນຳຈຸດ ແລະ ວິທີທີ່ເໝາະກັບໂລໂກ້ຂອງທ່ານ':warn)
  +line('ເວລາ',time,'ນັບຈາກຢືນຢັນແບບ')
  +`</ul><div class="ph">${(PH[s]||[]).map(p=>`<img src="/img/t/${p[0]}.webp" alt="${esc(p[1])}" loading="lazy">`).join('')}</div>`
  +`<p class="note">ທຸກງານ ເຮົາເຮັດ Mockup ໃຫ້ເບິ່ງກ່ອນ ແກ້ໄດ້ຈົນພໍໃຈ.</p>`
  +`<div class="nv"><a class="go" href="/?${P.toString().replace(/^order=&/,'order&')}">ສັ່ງແບບນີ້</a><a class="wa" href="https://wa.me/8562054463757?text=${encodeURIComponent(msg)}" target="_blank" rel="noopener">ຖາມທາງ WhatsApp</a><button type="button" data-r>ເລີ່ມໃໝ່</button></div>`;
 el.querySelector('h3').focus({preventScroll:true});
}
el.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;
 if(b.hasAttribute('data-r')){for(const k in A)delete A[k];i=0;draw();el.querySelector('h3').focus({preventScroll:true});return}
 if(b.hasAttribute('data-b')){i=Math.max(0,i-1);draw();el.querySelector('h3').focus({preventScroll:true});return}
 const s=steps()[i];A[s.k]=b.dataset.v;
 if(s.k==='type'&&A.fab){const t=shirt()===TEE;if(t!==['Semi-Comb 32','Comb 32','TC'].includes(A.fab))delete A.fab}
 i++;draw();const h=el.querySelector('h3');h.focus({preventScroll:true});
 const r=el.getBoundingClientRect();if(r.top<0||r.top>innerHeight*.4)el.scrollIntoView({behavior:'smooth',block:'start'});
});
draw();
})();
