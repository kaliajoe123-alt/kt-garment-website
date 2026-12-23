# v19: UX fixes (order form messages, unknown quantity, saved draft, phone bar, menus, logos, one spelling "ເສື້ອຢືດ").
# Run last, after v18.py. Safe to run twice.
import io, sys
from urllib.parse import quote
R = sys.argv[1]
rd = lambda f: io.open(f'{R}/{f}', encoding='utf-8', newline='').read()
def wr(f, t): io.open(f'{R}/{f}', 'w', encoding='utf-8', newline='').write(t)
def sub1(t, a, b, f):
    assert t.count(a) == 1, (f, t.count(a), a[:80]); return t.replace(a, b)
if 'name="qun"' in rd('index.html'): sys.exit('v19 already applied')
OLD, NEW = 'ເສື້ອຍືດ', 'ເສື້ອຢືດ'

# ---------- home ----------
f = 'index.html'; t = rd(f); s = lambda a, b: sub1(t, a, b, f)
t = t.replace(OLD, NEW)
# phone bar: WhatsApp gets the width it needs
t = s('grid-template-columns:1fr 1fr 1.45fr;gap:8px;padding:8px 10px', 'grid-template-columns:.75fr 1.3fr 1.2fr;gap:8px;padding:8px 10px')
t = s(' .mbar svg{width:22px;height:22px;flex:none}', ' .mbar svg{width:22px;height:22px;flex:none}\n @media(max-width:360px){.mbar{gap:6px}.mbar a,.mbar button{font-size:15px;gap:5px}.mbar svg{width:18px;height:18px}}')
# menu link to /guide (phone and tablet menu; the wide bar has no room)
t = s('<a href="#order">ວິທີສັ່ງ</a><a href="#contact">ຕິດຕໍ່</a>', '<a class="mg" href="/guide">ວິທີເລືອກເສື້ອ</a><a href="#order">ວິທີສັ່ງ</a><a href="#contact">ຕິດຕໍ່</a>')
t = s('/* client logos */', '@media(min-width:1141px){.links a.mg{display:none}}\n/* client logos */\n.lgm{display:none;margin:16px 0 0;text-align:center}@media(max-width:600px){.lgrid:not(.all) .lg:nth-child(n+13){display:none}.lgm{display:block}}')
t = s('<div class="lgrid" id="logos"></div>', '<div class="lgrid" id="logos"></div>\n    <p class="lgm"><button type="button" class="btn ghost" id="lgm" aria-expanded="false" aria-controls="logos">ເບິ່ງລູກຄ້າທັງໝົດ</button></p>')
t = s("$('logos').innerHTML=LOGOS", "$('lgm').onclick=e=>{const o=$('logos').classList.toggle('all');e.currentTarget.setAttribute('aria-expanded',o);e.currentTarget.textContent=o?'ສະແດງໜ້ອຍລົງ':'ເບິ່ງລູກຄ້າທັງໝົດ';if(!o)$('clients').scrollIntoView()};\n$('logos').innerHTML=LOGOS")
# order form
HINT = 'ກອກເທົ່າທີ່ຮູ້ ແລ້ວກົດສົ່ງ. ຂໍ້ມູນ'
HINT2 = 'ກອກເທົ່າທີ່ຮູ້, ຊ່ອງທີ່ມີ * ຕ້ອງໃສ່. ຂໍ້ມູນ'
assert t.count(HINT) == 2; t = t.replace(HINT, HINT2)
t = s('"Fill in what you know and press send. Your order', '"Fill in what you know; fields marked * are required. Your order')
t = s('.of .err{color:#d93025;font-weight:700;min-height:1.4em;margin:12px 0 0}', '.of .err{color:#c5221f;font-weight:700;margin:10px 0 0}.of .err:empty{display:none}.of .err:not(:empty){background:#fdecea;border:1px solid #f3b6b1;border-radius:12px;padding:10px 12px}.of .bad{outline:2px solid #d93025;outline-offset:3px;border-radius:14px}')
t = s('<label class="f">ເລືອກໄຊສ໌ ແລະ ຈຳນວນ</label>', '<label class="f">ເລືອກໄຊສ໌ ແລະ ຈຳນວນ *</label>')
t = s('id="of-ql">ຈຳນວນ (ໂຕ)</label>', 'id="of-ql">ຈຳນວນ (ໂຕ) *</label>')
t = s('<p class="tot" id="of-tot"', '<div class="opts" style="margin-top:10px"><label><input type="checkbox" name="qun" value="1">ຍັງບໍ່ຮູ້ຈຳນວນ</label></div>\n    <p class="tot" id="of-tot"')
t = s(":'ຈຳນວນ (ໂຕ)';", ":'ຈຳນວນ (ໂຕ) *';")
t = s("qIn.disabled=!!t;if(t)qIn.value='';", "const un=f.elements.qun;if(t)un.checked=false;qIn.disabled=!!t||un.checked;if(qIn.disabled)qIn.value='';")
t = s("f.addEventListener('change',e=>{if(e.target.name==='type')drawType()});drawType();", r"""f.addEventListener('change',e=>{if(e.target.name==='type')drawType();if(e.target.name==='qun'){if(e.target.checked)for(const k of ['w','m','u'])Q[k]={};drawSz()}});drawType();
// v19: the message sits next to the field that needs it
const clr=()=>{err.textContent='';f.querySelectorAll('.bad').forEach(x=>x.classList.remove('bad'));f.querySelectorAll('[aria-invalid]').forEach(x=>{x.removeAttribute('aria-invalid');x.removeAttribute('aria-describedby')})};
const fail=(m,box,inp)=>{clr();box.after(err);err.textContent=m;box.classList.add('bad');inp.setAttribute('aria-invalid','true');inp.setAttribute('aria-describedby','of-err');inp.focus({preventScroll:true});box.scrollIntoView({block:'center',behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'})};
// v19: keep what was typed if the page reloads (this tab only)
const DK='kt-order',fields=()=>[...f.elements].filter(x=>x.name);
const save=()=>{try{const o={};for(const x of fields())if(/radio|checkbox/.test(x.type)){if(x.checked)(o[x.name]=o[x.name]||[]).push(x.value)}else if(x.value)o[x.name]=x.value;sessionStorage.setItem(DK,JSON.stringify({o,Q}))}catch(e){}};
f.addEventListener('input',()=>{clr();save()});f.addEventListener('change',()=>{clr();save()});szw.addEventListener('click',()=>{clr();save()});
try{const D=JSON.parse(sessionStorage.getItem(DK)||'null');if(D){
 const guide=new URLSearchParams(location.search).has('order'),o=guide?{nm:D.o.nm,ph:D.o.ph}:D.o;
 const put=()=>{for(const x of fields()){const v=o[x.name];if(v==null)continue;if(/radio|checkbox/.test(x.type))x.checked=v.includes(x.value);else x.value=v}};
 put();drawType();if(o.fab){fab.value=o.fab;fab.dataset.p=fab.value;drawSw()}put();
 if(!guide)for(const g of GS())Q[g]=D.Q[g]||{};drawSz()}}catch(e){}""")
t = s("const t=U.get('type'),r=t&&", "const t=(U.get('type')||'').replace('ຍືດ','ຢືດ'),r=t&&")
t = s("const open=()=>{f.hidden=false;done.hidden=true;err.textContent='';", "const open=()=>{f.hidden=false;done.hidden=true;")
t = s("if(!type){err.textContent='ກະລຸນາເລືອກຊະນິດເສື້ອ';return}", "const un=f.elements.qun.checked,tb=f.querySelector('[data-n=type]');\n if(!type){fail('ກະລຸນາເລືອກຊະນິດເສື້ອ',tb,tb.querySelector('input'));return}")
t = s("if(!q&&!job){err.textContent='ກະລຸນາເລືອກໄຊສ໌ ຫຼື ໃສ່ຈຳນວນ';return}", "if(!q&&!un&&!job){fail(GS().length?'ກະລຸນາເລືອກໄຊສ໌, ໃສ່ຈຳນວນ ຫຼື ໝາຍ \"ຍັງບໍ່ຮູ້ຈຳນວນ\"':'ກະລຸນາໃສ່ຈຳນວນ ຫຼື ໝາຍ \"ຍັງບໍ່ຮູ້ຈຳນວນ\"',qIn,qIn);return}")
t = s("if(!q&&!v('nt')){err.textContent='ກະລຸນາບອກຈຳນວນ ຫຼື ຂະໜາດ ໃນຊ່ອງໝາຍເຫດ';return}", "if(!q&&!un&&!v('nt')){fail('ກະລຸນາບອກຈຳນວນ ຫຼື ຂະໜາດ ໃນຊ່ອງໝາຍເຫດ',f.elements.nt,f.elements.nt);return}")
t = s("{err.textContent='ກະລຸນາໃສ່ເບີໂທ';return}\n err.textContent='';", "{fail('ກະລຸນາໃສ່ເບີໂທ',f.elements.ph,f.elements.ph);return}\n clr();")
t = s("(ຍັງບໍ່ຮູ້ໄຊສ໌)'));", "(ຍັງບໍ່ຮູ້ໄຊສ໌)'));else if(un)L.push('• ຈຳນວນ: ຍັງບໍ່ຮູ້');")
import json
EN = {'ວິທີເລືອກເສື້ອ': 'How to choose', 'ເບິ່ງລູກຄ້າທັງໝົດ': 'See all clients', 'ສະແດງໜ້ອຍລົງ': 'Show fewer',
 'ເລືອກໄຊສ໌ ແລະ ຈຳນວນ *': 'Choose sizes and quantities *', 'ຈຳນວນ (ໂຕ) *': 'Quantity (pcs) *', 'ຍັງບໍ່ຮູ້ຈຳນວນ': 'Quantity not known yet',
 'ກະລຸນາເລືອກໄຊສ໌, ໃສ່ຈຳນວນ ຫຼື ໝາຍ "ຍັງບໍ່ຮູ້ຈຳນວນ"': 'Please choose sizes, enter a quantity, or tick "Quantity not known yet"',
 'ກະລຸນາໃສ່ຈຳນວນ ຫຼື ໝາຍ "ຍັງບໍ່ຮູ້ຈຳນວນ"': 'Please enter a quantity or tick "Quantity not known yet"'}
t = s('const EN={', 'const EN={' + json.dumps(EN, ensure_ascii=False)[1:-1] + ', ')
wr(f, t)

# ---------- other pages ----------
f = 'guide.js'; t = rd(f); assert OLD in t; wr(f, t.replace(OLD, NEW))
f = 'tshirt.html'; t = rd(f)
t = sub1(t, '<p class="lead">ເສື້ອຢືດ (ເສື້ອຍືດ) ', '<p class="lead">ເສື້ອຢືດ ', f)  # old spelling stays only in the Google description
t = t.replace('(ເສື້ອຍືດ)', '\0').replace(OLD, NEW).replace('\0', '(ເສື້ອຍືດ)').replace(quote(OLD), quote(NEW)); wr(f, t)
for f in ['polo.html', 'tshirt.html', 'embroidery.html', 'screen-dtf.html', 'guide.html']:  # short menu names on phones
    t = rd(f); a, b = t.index('<nav aria-label="ບໍລິການ">'), t.index('</nav></div></header>'); n = t[a:b]
    for x, y in [('>ເສື້ອໂປໂລ<', '><span class="mh">ເສື້ອ</span>ໂປໂລ<'), ('ປັກ<span class="n">ໂລໂກ້</span>', 'ປັກ<span class="n mh">ໂລໂກ້</span>'),
                 ('>ສະກີນ ແລະ DTF<', '>ສະກີນ<span class="mh"> ແລະ DTF</span><'), ('>ວິທີເລືອກເສື້ອ<', '>ວິທີເລືອກ<span class="mh">ເສື້ອ</span><')]:
        n = sub1(n, x, y, f)
    wr(f, t[:a] + n + t[b:])
f = 'page.css'; t = rd(f)
if '.mh{' not in t:
    wr(f, t.rstrip('\n') + '\n@media(max-width:760px){.nav .mh{display:none}.nav .wrap{gap:8px;padding-inline:12px}.nav nav{flex:1;justify-content:space-between;gap:0}.nav nav a{padding:4px 5px;min-width:40px;justify-content:center}}\n@media(max-width:370px){.nav nav a{font-size:14px;padding:4px 3px}.nav .brand img{width:52px;height:auto}}\n')
