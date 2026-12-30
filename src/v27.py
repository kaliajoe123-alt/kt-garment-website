# v27: the site as catalog + portfolio + customers (Joe 30/12/2026, card "ປັບທັງ 5 ຂໍ້").
#  1 home: products and work first, order form less prominent   2 product cards are links + pages /cap /apron /bag /jacket
#  3 /portfolio: tap to enlarge + filter by business (kt.js)     4 "ງານຈິງ" label on camera photos, those first
#  5 client logos open that client's work; 18 new pictures (made by v27img.py)
# Usage: python3 src/v27.py <site folder>; copy the g_n_* pictures into img/ and img/t/ first; run last, after v26.py.
import io, json, os, re, sys
from html import escape
from urllib.parse import quote
from PIL import Image
R = sys.argv[1]; B, DATE = 'https://ktgarment.com', '2026-12-30'
rd = lambda f: io.open(f'{R}/{f}', encoding='utf-8', newline='').read()
def wr(f, t): io.open(f'{R}/{f}', 'w', encoding='utf-8', newline='').write(t)
if os.path.exists(f'{R}/kt.js'): sys.exit('v27 already applied')
loose = lambda s: '\u2060*'.join(re.escape(c) for c in s)          # the pages contain invisible word joiners
def sub(t, a, b, n=1, first=False):
    r, c = re.subn(loose(a), lambda m: b, t, count=1 if first else 0); assert c == n, (c, a[:90]); return r
EN = {}

# ---------- pictures: one list for home, portfolio and product pages ----------
h = rd('index.html'); m = re.search(r'const W=(\[\[.*?\]\]);', h, re.S)
W = {w[0]: w for w in json.loads(m.group(1))}
for k, n, s, c, tag, en in [
 ('customs', 'ກົມພາສີ', 'ປັກໂລໂກ້ໜ້າເອິກ ແລະ ແຂນ', 'polo', 'ໂປໂລ', 'Lao Customs|Embroidered chest and sleeve'),
 ('dao', 'Dao Coffee', 'ຮ້ານກາເຟ', 'apron', 'ຜ້າກັນເປື້ອນ', '|Coffee shop'),
 ('dao2', 'Dao Coffee', 'ໂລໂກ້ 2 ອັນ ແລະ ຊື່ຮ້ານ', 'apron', 'ຜ້າກັນເປື້ອນ', '|Two logos and shop name'),
 ('chef2', 'ສວນອາຫານ', 'ໂລໂກ້ຮ້ານໜ້າເອິກ', 'apron', 'ຜ້າກັນເປື້ອນ', 'Garden restaurant|Restaurant logo on the chest'),
 ('waancap', 'Waan Bakehouse', 'ໝວກໃສ່ໂລໂກ້ຮ້ານ', 'cap', 'ໝວກ', '|Cap with shop logo'),
 ('aicha', 'Ai-Cha', 'ໝວກພິມລາຍສີເຕັມ', 'cap', 'ໝວກ', '|Cap with full-colour print'),
 ('sn', 'SN Wedding', 'ໂລໂກ້ກາງຫຼັງ', 'jacket', 'ແຈັກເກັດ', '|Logo on the back'),
 ('home', 'HOME ໂຮມ', 'ໂລໂກ້ໃຫຍ່ກາງຫຼັງ', 'jacket', 'ແຈັກເກັດ', 'HOME|Large logo on the back'),
 ('phubia', 'Phu Bia Mining', 'ບໍລິສັດບໍ່ແຮ່', 'polo', 'ໂປໂລແຕ່ງສີ', '|Mining company'),
 ('shichida', 'Shichida Laos', 'ໂຮງຮຽນ', 'polo', 'ໂປໂລ', '|School'),
 ('taf', 'The Asia Foundation', 'ອົງການສາກົນ', 'polo', 'ໂປໂລ', '|International organisation'),
 ('gtsez', 'ເຂດເສດຖະກິດພິເສດ ສາມຫຼ່ຽມຄຳ', 'ປັກໂລໂກ້ໜ້າເອິກ', 'polo', 'ໂປໂລ', 'Golden Triangle SEZ|Embroidered chest logo'),
 ('siri', 'Siri Hotel', 'ໂຮງແຮມ', 'tee', 'ເສື້ອຢືດ', '|Hotel'),
 ('hydro', 'Hydropower Services', 'ໂປໂລແຕ່ງຄໍ ແລະ ແຂນ', 'polo', 'ໂປໂລແຕ່ງສີ', '|Polo with coloured collar and sleeves'),
 ('sia', 'ອົງການກວດກາແຫ່ງລັດ', 'ຄະນະສະເພາະກິດ', 'jacket', 'ແຈັກເກັດ', 'State Inspection Authority|Task force'),
 ('waterpia', 'Laos Waterpia', 'ໂລໂກ້ໜ້າ ແລະ ຊື່ບໍລິສັດຫຼັງ', 'polo', 'ໂປໂລ', '|Logo in front, company name on the back'),
 ('richlao', 'Rich Lao Valuation', 'ໂລໂກ້ໜ້າ, ແຂນ ແລະ ຫຼັງ', 'polo', 'ໂປໂລ', '|Logo on chest, sleeve and back'),
 ('svs', 'SVS power engineer', 'ບໍລິສັດໄຟຟ້າ', 'polo', 'ໂປໂລ', '|Electrical company')]:
    k = 'g_n_' + k; assert os.path.exists(f'{R}/img/{k}.jpg') and os.path.exists(f'{R}/img/t/{k}.webp'), k
    W[k] = [k, n, s, c, tag]; a, b = en.split('|')
    if a: EN[n] = a
    EN[s] = b
CAT = {'g_r_sps': 'jacket', 'g_c09_0': 'jacket', 'g_r_vint': 'jacket', 'g_r_kpn': 'cap', 'g_c43_0': 'apron', 'g_c00_0': 'apron', 'g_r_waan': 'bag'}
for k, c in CAT.items(): W[k][3] = c
# camera photos of finished work, judged by eye at full size; anything doubtful is left unlabelled until Joe says
REAL = ('g_n_customs g_d_teach g_r_jdb g_n_dao g_r_vone g_r_kpn g_r_kham g_r_vv g_r_sps g_n_waancap g_d_lawyer g_r_pa g_d_chef g_n_sn g_d_vbm '
        'g_n_dao2 g_r_vint g_d_ny26 g_n_aicha g_n_chef2 g_n_home').split()
NEXT = 'g_r_sky g_c05_0 g_n_phubia g_c18_1 g_c31_0 g_n_taf g_c32_1 g_n_gtsez g_n_siri g_n_hydro'.split()   # then the big names
order = REAL + NEXT; order += [k for k in W if k not in order]
assert len(order) == len(set(order)) == len(W) == 68, (len(order), len(W))
for k in W: W[k] = W[k][:5] + ([1] if k in REAL else [])
h = h[:m.start(1)] + '[' + ',\n '.join(json.dumps(W[k], ensure_ascii=False) for k in order) + ']' + h[m.end(1):]

# ---------- 1 + 2 home ----------
card = lambda href, img, alt, t, d: f'<a class="s" href="{href}"><img src="img/t/{img}.webp" alt="{alt}" loading="lazy"><div><h3>{t}</h3><p>{d}</p></div></a>'
PROD = [('/polo', 's_polo', 'ເສື້ອໂປໂລຫຼາຍສີ', 'ເສື້ອໂປໂລ', 'ສີດຽວ ຫຼື ແຕ່ງສີ, ມີຫຼາຍກວ່າ 40 ສີ.', 'Plain or colour-trimmed, more than 40 colours.'),
        ('/tshirt', 's_tee', 'ເສື້ອຢືດສັ່ງຜະລິດ', 'ເສື້ອຢືດ', 'ຄໍມົນ ສຳລັບທີມ, ງານອີເວັ້ນ ແລະ ຮ້ານຄ້າ.', 'Round neck, for teams, events and shops.'),
        ('/jacket', 'g_r_sps', 'ແຈັກເກັດ SPS', 'ແຈັກເກັດ', 'ຊຸດຊ່າງ ແລະ ແຈັກເກັດທີມງານ.', 'Workwear and staff jackets.'),
        ('/cap', 'g_r_kpn', 'ໝວກ KPN', 'ໝວກ', 'ປັກ ຫຼື ພິມໂລໂກ້ໜ້າໝວກ.', 'Logo embroidered or printed on the front.'),
        ('/apron', 'g_n_dao', 'ຜ້າກັນເປື້ອນ Dao Coffee', 'ຜ້າກັນເປື້ອນ', 'ສຳລັບຄາເຟ່ ແລະ ຮ້ານອາຫານ.', 'For cafes and restaurants.'),
        ('/bag', 'g_r_waan', 'ກະເປົາຜ້າ Waan Bakehouse', 'ກະເປົາຜ້າ', 'ໃສ່ໂລໂກ້ຮ້ານ ຫຼື ງານກິດຈະກຳ.', 'With your shop or event logo.')]
EN.update({'ເສື້ອໂປໂລ': 'Polo shirts', 'ເສື້ອຢືດ': 'T-shirts', 'ແຈັກເກັດ': 'Jacket', 'ໝວກ': 'Cap', 'ຜ້າກັນເປື້ອນ': 'Apron', 'ກະເປົາຜ້າ': 'Tote bag'})
EN.update({p[4]: p[5] for p in PROD})
a = h.index('<section class="band svc" id="services">'); z = h.index('</section>', a) + len('</section>'); S = h[a:z]; h = h[:a] + h[z:].lstrip('\n')
arts = re.findall(r'<article class="s">(.*?)</article>', S, re.S); assert len(arts) == 7
links = [None, None, '/embroidery', '/screen-dtf', '/embroidery', '/screen-dtf', '/embroidery']
serv = ''.join(f'<a class="s" href="{l}">{x}</a>' for l, x in zip(links, arts) if l)
T = [('ສິນຄ້າ', 'Products'), ('ກົດເບິ່ງຮູບ ແລະ ລາຍລະອຽດຂອງແຕ່ລະຢ່າງ.', 'Tap a product to see pictures and details.'), ('ບໍລິການປັກ ແລະ ພິມ', 'Embroidery and printing'),
     ('ເລືອກຢູນິຟອມຕາມປະເພດວຽກ', None), ('ເບິ່ງສິນຄ້າ', 'See products'), ('ກົດໂລໂກ້ ເພື່ອເບິ່ງງານທີ່ເຮັດໃຫ້.', 'Tap a logo to see the work.'), ('ງານຈິງ', 'Real photo')]
EN.update({x: y for x, y in T if y})
S = f'''<section class="band svc" id="services">
  <div class="wrap">
    <h2>{T[0][0]}</h2>
    <p class="lead">{T[1][0]}</p>
    <div class="cat">{''.join(card(p[0], p[1], p[2], p[3], p[4]) for p in PROD)}</div>
    <p class="note fdl"><a href="/uniform">{T[3][0]}</a></p>
    <h2 class="h2b">{T[2][0]}</h2>
    <div class="cat sv">{serv}</div>
  </div>
</section>

'''
k = '<section class="band clients" id="clients">'; assert h.count(k) == 1; h = h.replace(k, S + k)
# hero buttons
a = h.index('<div class="cta">'); z = h.index('</div>', a); C = h[a:z]
wa = re.search(r'<a class="btn wa".*?</a>', C, re.S).group(0).replace('btn wa', 'btn ghost')
wa = re.sub(r'(</svg>).*?(</a>)', r'\1ທັກ WhatsApp\2', wa, flags=re.S)
h = h[:a] + f'''<div class="cta">
          <a class="btn yel" href="#services">ເບິ່ງສິນຄ້າ</a>
          <a class="btn whi" href="#work">ເບິ່ງຜົນງານ</a>
          {wa}
          <a class="btn ghost" href="/guide">ຊ່ວຍເລືອກເສື້ອ</a>
        ''' + h[z:]
h = re.sub(r'<button[^>]*class="ofab".*?</button>\n?', '', h, flags=re.S); assert 'class="ofab"' not in h
h = sub(h, '<a href="#work">ຜົນງານ</a><a href="#services">ບໍລິການ</a>', '<a href="#services">ສິນຄ້າ</a><a href="#work">ຜົນງານ</a><a href="#clients">ລູກຄ້າ</a>'); EN['ລູກຄ້າ'] = 'Customers'
h = sub(h, '<a href="#styles">', '<a class="mg" href="#styles">')   # the desktop bar has no room for a 9th link
h, n = re.subn(r'<button type="button" class="mo" data-order[^>]*>.*?</button>', '<a class="mo" href="#services">ເບິ່ງສິນຄ້າ</a>', h, flags=re.S); assert n == 1
# clients
h = sub(h, 'ສ່ວນໜຶ່ງຂອງລູກຄ້າທີ່ໄວ້ໃຈໃຫ້ເຮົາຜະລິດເສື້ອ.</p>', 'ສ່ວນໜຶ່ງຂອງລູກຄ້າທີ່ໄວ້ໃຈໃຫ້ເຮົາຜະລິດເສື້ອ. <span>ກົດໂລໂກ້ ເພື່ອເບິ່ງງານທີ່ເຮັດໃຫ້.</span></p>')
LM = dict(sky='g_r_sky', anousith='g_c05_0', edl='g_c31_0', c01='g_c18_1', jdb='g_r_jdb', phubia='g_n_phubia', customs='g_n_customs', c06='g_c28_0', c10='g_c32_1', dao='g_n_dao g_n_dao2',
          taf='g_n_taf', gtsez='g_n_gtsez', lalco='g_c15_0', siri='g_n_siri', dc='g_c21_0', uxo='g_r_uxo', c20='g_n_sia', hydro='g_n_hydro', kpn='g_r_kpn', shichida='g_n_shichida', c12='g_c34_0',
          c19='g_c41_0', c00='g_n_waterpia', c08='g_n_svs', n_paksong='g_c08_1', c03='g_n_richlao', n_kapital='g_c07_0', n_gmc='g_c00_1 g_c00_0')
assert all(k in W for v in LM.values() for k in v.split())
a = h.index("$('logos').innerHTML="); z = h.index('\n', a)
h = h[:a] + 'const LM=' + json.dumps({k: v.split() for k, v in LM.items()}) + ''';
$('logos').innerHTML=LOGOS.map(l=>{const w=LM[l[0]],st=typeof l[2]==='string'?` style="background:${l[2]};border-color:${l[2]}"`:'',im=`<img src="img/t/logo_${l[0]}.webp" alt="${esc(l[1])}" loading="lazy">`,c='lg'+(l[2]?' dk':'');return w?`<button type="button" class="${c}" data-l="${l[0]}" title="${esc(l[1])}"${st}>${im}</button>`:`<figure class="${c}" title="${esc(l[1])}"${st}>${im}</figure>`}).join('');
$('logos').onclick=e=>{const b=e.target.closest('[data-l]');if(b)openLB(LM[b.dataset.l].map(k=>W.find(w=>w[0]===k)).map(w=>[w[0],w[1]]),0)};''' + h[z:]
# work grid: label, chips, single picture without arrows
h, n = re.subn(r"\['other','[^']*'\]\]", "['jacket','ແຈັກເກັດ'],['cap','ໝວກ'],['apron','ຜ້າກັນເປື້ອນ'],['bag','ກະເປົາຜ້າ']]", h); assert n == 1
h = sub(h, '''alt="${esc(w[1])}" loading="lazy"></div><figcaption><b>''', '''alt="${esc(w[1])}" loading="lazy">${w[5]?'<span class="real">ງານຈິງ</span>':''}</div><figcaption><b>''')
h = sub(h, 'function openLB(arr,i){list=arr;', "function openLB(arr,i){list=arr;$('lp').style.visibility=$('ln').style.visibility=arr.length>1?'':'hidden';")
h = sub(h, 'ມີທັງຮູບຖ່າຍງານຈິງ ແລະ ຮູບແບບ (Mockup) ທີ່ເຮັດໃຫ້ລູກຄ້າ.', 'ປ້າຍ "ງານຈິງ" ແມ່ນຮູບຖ່າຍເສື້ອ ຫຼື ສິນຄ້າທີ່ເຮັດແລ້ວ. ຮູບອື່ນມີທັງຮູບຖ່າຍ ແລະ ຮູບແບບ (Mockup).', first=True)
EN['ປ້າຍ "ງານຈິງ" ແມ່ນຮູບຖ່າຍເສື້ອ ຫຼື ສິນຄ້າທີ່ເຮັດແລ້ວ. ຮູບອື່ນມີທັງຮູບຖ່າຍ ແລະ ຮູບແບບ (Mockup).'] = '"Real photo" marks photos of finished items. The others are a mix of photos and design mockups.'
REALCSS = '.real{position:absolute;top:8px;left:8px;padding:2px 10px;border-radius:999px;background:#0f7a43;color:#fff;font-size:14px;font-weight:700;line-height:1.6}\n'
h = h.replace('</style>', REALCSS + '''.work .ph{position:relative}
.cat{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin-top:24px}.cat.sv{grid-template-columns:repeat(5,minmax(0,1fr))}.h2b{margin-top:44px}
.cat .s{grid-column:auto!important;color:inherit;text-decoration:none;transition:border-color .2s}.cat .s:hover{border-color:var(--blue)}.cat h3::after{content:" ›";color:var(--link,#2f62ad)}
.btn.whi{background:#fff;color:#0d1b33}.btn.whi:hover{background:#e6eefb}
button.lg{font:inherit;cursor:pointer;width:100%}button.lg:hover{border-color:var(--blue)}
@media(max-width:900px){.cat,.cat.sv{grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}.cat.sv .s:last-child{grid-column:1/-1!important}.cat:not(.sv) .s img{aspect-ratio:4/3!important}}
</style>''', 1)
i = re.search(r'const EN\s*=\s*\{', h).end(); have = set(re.findall(r'^"((?:[^"\\]|\\.)*)":', h[i:].replace('\u2060', ''), re.M))
h = h[:i] + '\n' + ''.join(f'{json.dumps(x, ensure_ascii=False)}:{json.dumps(y, ensure_ascii=False)},\n' for x, y in EN.items() if json.dumps(x, ensure_ascii=False)[1:-1] not in have) + h[i:]
wr('index.html', h)

# ---------- 3 lightbox + filter for the other pages ----------
wr('kt.js', '''// tap a work photo to enlarge it; filter buttons on /portfolio (v27)
(()=>{const F=[...document.querySelectorAll('.gal figure')];if(!F.length)return;
const d=document.createElement('dialog');d.className='klb';d.setAttribute('aria-label','ເບິ່ງຮູບໃຫຍ່');
d.innerHTML='<img alt=""><div><button type="button" aria-label="ຮູບກ່ອນ">‹</button><b></b><button type="button" aria-label="ຮູບຕໍ່ໄປ">›</button></div><div><a class="btn wa" target="_blank" rel="noopener">ຢາກໄດ້ແບບນີ້</a><button type="button">ປິດ ✕</button></div>';
document.body.append(d);const im=d.querySelector('img'),t=d.querySelector('b'),a=d.querySelector('a'),[p,n,x]=d.querySelectorAll('button');let L=[],i=0,x0=null;
const show=k=>{i=(k+L.length)%L.length;const s=L[i].querySelector('img'),c=L[i].querySelector('figcaption'),u=s.getAttribute('src').replace('/t/','/').replace('.webp','.jpg'),name=(c.firstChild.textContent||'').trim();im.src=u;im.alt=s.alt;t.textContent=name;p.style.visibility=n.style.visibility=L.length>1?'':'hidden';
a.href='https://wa.me/8562054463757?text='+encodeURIComponent('ສະບາຍດີ KT GARMENT (ຈາກເວັບ), ຢາກໄດ້ແບບນີ້: '+name+'\\nhttps://ktgarment.com'+u)};
const open=f=>{L=[...f.closest('.gal').querySelectorAll('figure')];show(L.indexOf(f));d.showModal();history.pushState({ktlb:1},'')};
F.forEach(f=>{f.tabIndex=0;f.setAttribute('role','button');f.onclick=()=>open(f);f.onkeydown=e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();open(f)}}});
p.onclick=()=>show(i-1);n.onclick=()=>show(i+1);x.onclick=()=>d.close();d.onclick=e=>{if(e.target===d)d.close()};
d.onkeydown=e=>{if(e.key==='ArrowLeft')show(i-1);if(e.key==='ArrowRight')show(i+1)};
d.addEventListener('close',()=>{if(history.state&&history.state.ktlb)history.back()});addEventListener('popstate',()=>{if(d.open)d.close()});
im.addEventListener('touchstart',e=>{x0=e.touches.length===1?e.touches[0].clientX:null},{passive:true});im.addEventListener('touchend',e=>{if(x0===null)return;const m=e.changedTouches[0].clientX-x0;if(Math.abs(m)>45&&L.length>1)show(i+(m<0?1:-1));x0=null});
const C=document.getElementById('pfc');if(C){const S=[...document.querySelectorAll('[data-g]')];C.hidden=false;C.onclick=e=>{const b=e.target.closest('button');if(!b)return;C.querySelectorAll('button').forEach(q=>q.setAttribute('aria-pressed',q===b));S.forEach(s=>s.hidden=b.dataset.f!=='all'&&s.dataset.g!==b.dataset.f)}}
})();
''')
def fig(k):
    _, name, s, _, tag = W[k][:5]; w, hh = Image.open(f'{R}/img/t/{k}.webp').size
    return (f'<figure><img src="/img/t/{k}.webp" alt="{escape(f"{tag} {name}, {s}: ຜົນງານ KT GARMENT")}" width="{w}" height="{hh}" loading="lazy">'
            + ('<span class="real">ງານຈິງ</span>' if k in REAL else '') + f'<figcaption>{escape(name)}<small>{escape(s)}</small></figcaption></figure>')
first = lambda ks: sorted(ks, key=lambda k: k not in REAL)
p = rd('portfolio.html')
ADD = {'ທະນາຄານ': ('ທະນາຄານ', ''), 'ໂຮງຮຽນ': ('ໂຮງຮຽນ', 'g_n_shichida'), 'ຮ້ານອາຫານ': ('ອາຫານ ແລະ ຄາເຟ່', 'g_n_dao g_n_dao2 g_n_waancap g_n_aicha g_n_chef2'),
       'ຮ້ານຄ້າ': ('ຮ້ານຄ້າ ແລະ ຄວາມງາມ', 'g_d_vbm g_n_sn g_n_home g_r_voneemb g_r_leon'), 'ບໍລິສັດ': ('ບໍລິສັດ ແລະ ໂຮງແຮມ', 'g_n_phubia g_n_siri g_n_hydro g_n_waterpia g_n_richlao g_n_svs g_d_lawyer'),
       'ອົງການ': ('ພາກລັດ ແລະ ອົງການ', 'g_n_customs g_n_taf g_n_gtsez g_n_sia'), 'ເສື້ອທີມ': ('ທີມ ແລະ ພິມລາຍ', 'g_r_vint')}
seen, chips = [], []
def band(mm):
    if 'gal pf' not in mm.group(0): return mm.group(0)
    t = mm.group(0).replace('\u2060', ''); hd = re.search(r'<h2>(.*?)</h2>', t).group(1); key = next((k for k in ADD if hd.startswith(k)), None)
    ks = first(re.findall(r'/img/t/(g_[^".]+)\.webp', t) + ADD[key][1].split()); seen.extend(ks); g = f'g{len(chips) + 1}'; chips.append((g, ADD[key][0], len(ks)))
    t = re.sub(r'(<div class="gal pf">).*?</div>', lambda q: q.group(1) + ''.join(fig(k) for k in ks) + '</div>', t, flags=re.S)
    return t.replace('<section class="band', f'<section data-g="{g}" class="band', 1)
p = re.sub(r'<section class="band(?: alt)?">.*?</section>', band, p, flags=re.S)
assert len(chips) == 7 and sorted(seen) == sorted(W), set(W) ^ set(seen)
bar = f'<section class="band pfb"><div class="wrap"><div class="chips" id="pfc" role="group" aria-label="ເລືອກຕາມທຸລະກິດ" hidden><button type="button" data-f="all" aria-pressed="true">ທັງໝົດ <small>({len(seen)})</small></button>' + ''.join(f'<button type="button" data-f="{g}" aria-pressed="false">{n} <small>({c})</small></button>' for g, n, c in chips) + '</div></div></section>\n'
i = p.index('<section data-g="g1"'); p = p[:i] + bar + p[i:]
p = sub(p, 'ມີທັງຮູບຖ່າຍງານຈິງ ແລະ ຮູບແບບ (Mockup) ທີ່ເຮັດໃຫ້ລູກຄ້າ.', 'ປ້າຍ "ງານຈິງ" ແມ່ນຮູບຖ່າຍເສື້ອ ຫຼື ສິນຄ້າທີ່ເຮັດແລ້ວ. ຮູບອື່ນມີທັງຮູບຖ່າຍ ແລະ ຮູບແບບ (Mockup).')
p = sub(p, 'ເຫັນແບບທີ່ມັກ ສົ່ງຮູບມາທາງ WhatsApp ໄດ້ເລີຍ.', 'ກົດຮູບເພື່ອເບິ່ງໃຫຍ່ ແລະ ສົ່ງແບບທີ່ມັກມາທາງ WhatsApp ໄດ້ເລີຍ.')
OLDQ, NEWQ = 'ຖ່າຍໜ້າຈໍຮູບທີ່ມັກ ແລ້ວສົ່ງມາທາງ WhatsApp', 'ກົດຮູບທີ່ມັກ ແລ້ວກົດ ຢາກໄດ້ແບບນີ້ ເພື່ອສົ່ງມາທາງ WhatsApp'
p = sub(p, OLDQ, NEWQ, 2)   # the visible answer and its FAQPage copy
wr('portfolio.html', p)

# ---------- 2 new product pages, built from /polo ----------
polo = rd('polo.html'); msg = lambda s: 'https://wa.me/8562054463757?text=' + quote('ສະບາຍດີ KT GARMENT (ຈາກເວັບ), ' + s)
nl = lambda s: s.replace('ໂລໂກ້', '<span class="n">ໂລໂກ້</span>')
def page(slug, name, title, desc, h1, lead, img, spots, how, ask, typ, qs):
    t = polo
    for rx, v in ((r'<title>[^<]*</title>', f'<title>{escape(title)}</title>'), (r'(<meta name="description" content=")[^"]*', r'\g<1>' + escape(desc)), (r'(<meta property="og:title" content=")[^"]*', r'\g<1>' + escape(title)),
                  (r'(<meta property="og:description" content=")[^"]*', r'\g<1>' + escape(desc)), (r'(<link rel="canonical" href=")[^"]*', rf'\g<1>{B}/{slug}'), (r'(<meta property="og:url" content=")[^"]*', rf'\g<1>{B}/{slug}'),
                  (r'(<meta property="og:image" content=")[^"]*', rf'\g<1>{B}/img/{img}.jpg'), (r'<h1>.*?</h1>', f'<h1>{nl(h1)}</h1>'), (r'(</h1>\n<p class="lead">).*?</p>', rf'\g<1>{nl(lead)}</p>')):
        t, n = re.subn(rx, v, t, count=1, flags=re.S); assert n == 1, (slug, rx)
    w, hh = Image.open(f'{R}/img/{img}.jpg').size
    t = re.sub(r'(<meta property="og:image:width" content=")\d+', rf'\g<1>{w}', t); t = re.sub(r'(<meta property="og:image:height" content=")\d+', rf'\g<1>{hh}', t)
    t = re.sub(r'(<meta (?:property="og:image:alt"|name="twitter:image:alt") content=")[^"]*', r'\g<1>' + escape(name) + ' KT GARMENT', t)
    t = re.sub(r'(<meta name="twitter:image" content=")[^"]*', rf'\g<1>{B}/img/{img}.jpg', t); t = re.sub(r'(<meta name="twitter:title" content=")[^"]*', r'\g<1>' + escape(title), t); t = re.sub(r'(<meta name="twitter:description" content=")[^"]*', r'\g<1>' + escape(desc), t)
    t = re.sub(r'<link rel="alternate" hreflang[^>]*>\n?', '', t)
    old = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', polo, re.S).group(1))['@graph']; biz = [g for g in old if g['@type'] == 'LocalBusiness'][0]; u = f'{B}/{slug}'
    G = [{'@type': 'WebPage', '@id': u + '#page', 'name': name, 'url': u, 'inLanguage': 'lo', 'about': {'@id': f'{B}/#business'}}, biz,
         {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'KT GARMENT', 'item': f'{B}/'}, {'@type': 'ListItem', 'position': 2, 'name': name, 'item': u}]},
         {'@type': 'FAQPage', '@id': u + '#faq', 'url': u, 'inLanguage': 'lo', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': x}} for q, x in qs]}]
    ld = json.dumps({'@context': 'https://schema.org', '@graph': G}, ensure_ascii=False)
    t = re.sub(r'(<script type="application/ld\+json">).*?(</script>)', lambda q: q.group(1) + ld + q.group(2), t, count=1, flags=re.S)
    w, hh = Image.open(f'{R}/img/t/{img}.webp').size
    t = re.sub(r'(<section class="hero">.*?<figure>)<img[^>]*>', lambda q: q.group(1) + f'<img src="/img/t/{img}.webp" alt="{name} {escape(W[img][1])}" width="{w}" height="{hh}" fetchpriority="high">', t, count=1, flags=re.S)
    ks = first([k for k in order if W[k][3] == slug])
    li = lambda L: '<ul class="tick">' + ''.join(f'<li>{nl(x)}</li>' for x in L) + '</ul>'
    body = f'''<section class="band"><div class="wrap"><h2>ຜົນງານ{name}</h2><p class="lead">ກົດຮູບເພື່ອເບິ່ງໃຫຍ່.</p><div class="gal pf">{''.join(fig(k) for k in ks)}</div><p class="note"><a href="/portfolio">ເບິ່ງຜົນງານທັງໝົດ</a></p></div></section>
<section class="band alt"><div class="wrap two"><div><h2>{nl('ໃສ່ໂລໂກ້ໄດ້ບ່ອນໃດ?')}</h2>{li(spots)}</div><div><h2>ປັກ ຫຼື ພິມ?</h2>{li(how)}</div></div></section>
<section class="band" id="faq"><div class="wrap"><h2>ຄຳຖາມທີ່ຖາມເລື້ອຍ</h2><div class="faq">{''.join(f'<div><h3>{nl(q)}</h3><p>{nl(x)}</p></div>' for q, x in qs)}</div></div></section>
'''
    a = t.index('</section>', t.index('<section class="hero">')) + len('</section>'); t = t[:a] + '\n' + body + t[t.index('<section class="band end">'):]
    t = t.replace(' aria-current="page"', ''); t = re.sub(r'href="https://wa\.me/8562054463757\?text=[^"]*"', f'href="{msg(ask)}"', t)
    t = re.sub(r'href="/\?order[^"]*"', f'href="/?order&amp;type={quote(typ)}"', t); wr(f'{slug}.html', t)
EMB = 'ປັກ: ໃຊ້ດ້າຍ ມີມິຕິ ແລະ ທົນທານ, ເໝາະໂລໂກ້ນ້ອຍ'; DTF = 'ສະກີນ ຫຼື DTF: ເໝາະລາຍຫຼາຍສີ ຫຼື ລາຍໃຫຍ່'
Q0 = lambda n: ('ສັ່ງໜ້ອຍສຸດຈັກອັນ?', 'ບໍ່ມີຂັ້ນຕ່ຳ, ອັນດຽວກໍຮັບ.')
QM = ('ໄດ້ເບິ່ງແບບກ່ອນຜະລິດບໍ?', 'ໄດ້. ເຮົາເຮັດ Mockup ໃຫ້ເບິ່ງ ແລະ ແກ້ຈົນພໍໃຈ ກ່ອນຜະລິດ.')
QT = ('ໃຊ້ເວລາຈັກມື້?', 'ງານປັກ ແລະ ສະກີນ 3–10 ມື້.')
QO = lambda n: (f'ມີ{n}ຢູ່ແລ້ວ ເອົາມາປັກ ຫຼື ພິມໄດ້ບໍ?', f'ໄດ້. ເອົາ{n}ມາທີ່ໂຮງງານບ້ານໂພນເຄັງ.')
D = 'ໂທ/WhatsApp 020 5446 3757.'
page('cap', 'ໝວກ', 'ໝວກປັກໂລໂກ້ ພິມລາຍ ໃນລາວ | KT GARMENT', f'ຮັບເຮັດໝວກໃສ່ໂລໂກ້ ບໍລິສັດ, ຮ້ານ ແລະ ທີມງານ. ປັກ ຫຼື ພິມສີເຕັມ, ບໍ່ມີຂັ້ນຕ່ຳ. {D}', 'ໝວກໃສ່ໂລໂກ້', 'ໝວກສຳລັບພະນັກງານ, ຮ້ານ ແລະ ທີມງານ. ປັກ ຫຼື ພິມໂລໂກ້ຕາມແບບຂອງທ່ານ.',
     'g_r_kpn', ['ໜ້າໝວກ (ນິຍົມທີ່ສຸດ)', 'ດ້ານຊ້າຍ ຫຼື ດ້ານຂວາ', 'ດ້ານຫຼັງ'], [EMB, DTF], 'ສົນໃຈໝວກໃສ່ໂລໂກ້', 'ໝວກ', [Q0('ໝວກ'), QM, QT, QO('ໝວກ')])
page('apron', 'ຜ້າກັນເປື້ອນ', 'ຜ້າກັນເປື້ອນໃສ່ໂລໂກ້ ຄາເຟ່ ຮ້ານອາຫານ ໃນລາວ | KT GARMENT', f'ຮັບເຮັດຜ້າກັນເປື້ອນໃສ່ໂລໂກ້ ສຳລັບຄາເຟ່ ແລະ ຮ້ານອາຫານ. ປັກ ຫຼື ພິມ, ບໍ່ມີຂັ້ນຕ່ຳ. {D}', 'ຜ້າກັນເປື້ອນໃສ່ໂລໂກ້', 'ຜ້າກັນເປື້ອນສຳລັບຄາເຟ່, ຮ້ານກາເຟ ແລະ ຮ້ານອາຫານ ພ້ອມໂລໂກ້ ແລະ ຊື່ຮ້ານ.',
     'g_n_dao', ['ໜ້າເອິກ (ນິຍົມທີ່ສຸດ)', 'ກະເປົ໋າໜ້າ'], [EMB, DTF], 'ສົນໃຈຜ້າກັນເປື້ອນໃສ່ໂລໂກ້', 'ຜ້າກັນເປື້ອນ', [Q0(''), QM, QT, QO('ຜ້າກັນເປື້ອນ')])
page('bag', 'ກະເປົາຜ້າ', 'ກະເປົາຜ້າໃສ່ໂລໂກ້ ພິມລາຍ ໃນລາວ | KT GARMENT', f'ຮັບເຮັດກະເປົາຜ້າໃສ່ໂລໂກ້ ສຳລັບຮ້ານ ແລະ ງານກິດຈະກຳ. ປັກ ຫຼື ພິມ, ບໍ່ມີຂັ້ນຕ່ຳ. {D}', 'ກະເປົາຜ້າໃສ່ໂລໂກ້', 'ກະເປົາຜ້າສຳລັບຮ້ານ, ຂອງທີ່ລະນຶກ ແລະ ງານກິດຈະກຳ. ສົ່ງໂລໂກ້ມາ ເຮົາເຮັດ Mockup ໃຫ້ເບິ່ງກ່ອນ.',
     'g_r_waan', ['ກາງກະເປົາ ດ້ານໜ້າ', 'ດ້ານຫຼັງ'], [EMB, DTF], 'ສົນໃຈກະເປົາຜ້າໃສ່ໂລໂກ້', 'ແຈັກເກັດ / ອື່ນໆ', [Q0(''), QM, QT, QO('ກະເປົາ')])
page('jacket', 'ແຈັກເກັດ', 'ແຈັກເກັດ ຊຸດຊ່າງ ປັກໂລໂກ້ ໃນລາວ | KT GARMENT', f'ຮັບເຮັດແຈັກເກັດ ແລະ ຊຸດຊ່າງໃສ່ໂລໂກ້ບໍລິສັດ. ປັກ ຫຼື ພິມ ໜ້າເອິກ, ແຂນ ແລະ ຫຼັງ. {D}', 'ແຈັກເກັດ ແລະ ຊຸດຊ່າງ', 'ແຈັກເກັດທີມງານ ແລະ ຊຸດຊ່າງ ພ້ອມໂລໂກ້ບໍລິສັດ ທີ່ໜ້າເອິກ, ແຂນ ຫຼື ກາງຫຼັງ.',
     'g_r_sps', ['ໜ້າເອິກຊ້າຍ (ນິຍົມທີ່ສຸດ)', 'ແຂນ', 'ກາງຫຼັງ: ໂລໂກ້ໃຫຍ່ ຫຼື ຊື່ບໍລິສັດ'], [EMB, DTF], 'ສົນໃຈແຈັກເກັດໃສ່ໂລໂກ້', 'ແຈັກເກັດ / ອື່ນໆ', [Q0(''), QM, ('ໃຊ້ເວລາຈັກມື້?', 'ປັກ ແລະ ສະກີນ 3–10 ມື້. ແຈັກເກັດຕັດຫຍິບໃໝ່ ທັກມາຖາມກ່ອນ.'), QO('ແຈັກເກັດ')])

# ---------- every subpage: photo viewer, footer links, phone bar shows the work instead of the form ----------
css = rd('page.css'); v = 27
wr('page.css', css.rstrip('\n') + '\n/* v27 */\n' + REALCSS + '''.gal figure{position:relative;cursor:zoom-in}.gal.pf img{aspect-ratio:5/4}[hidden]{display:none!important}
.chips{display:flex;flex-wrap:wrap;gap:8px}.pfb{padding-top:24px!important;padding-bottom:0!important}.chips button{min-height:44px;padding:8px 16px;border-radius:999px;border:1.5px solid var(--line);background:var(--bg);color:var(--ink);font:inherit;font-size:15px;cursor:pointer}.chips button[aria-pressed=true]{background:var(--blue);border-color:var(--blue);color:#fff}.chips small{font-size:14px}
.klb{width:min(94vw,900px);max-height:94vh;padding:12px;border:0;border-radius:16px;background:var(--bg);color:var(--ink)}.klb::backdrop{background:rgba(5,12,28,.82)}.klb img{display:block;width:100%;max-height:68vh;object-fit:contain;border-radius:10px}
.klb div{display:flex;align-items:center;justify-content:space-between;gap:10px;margin-top:10px}.klb b{text-align:center}.klb button{min-width:52px;min-height:48px;border-radius:12px;border:1.5px solid var(--line);background:var(--card);color:inherit;font:inherit;font-weight:700;cursor:pointer;padding:0 14px}
''')
NEW = [('cap', 'ໝວກ'), ('apron', 'ຜ້າກັນເປື້ອນ'), ('bag', 'ກະເປົາຜ້າ'), ('jacket', 'ແຈັກເກັດ')]; fl = ''.join(f'<a href="/{s}">{n}</a>' for s, n in NEW)
for f in sorted(x for x in os.listdir(R) if x.endswith('.html')):
    t = rd(f)
    if f not in ('en.html', '404.html') and '<nav class="fl"' in t:
        t, n = re.subn(r'(<nav class="fl".*?<a href="/tshirt">.*?</a>)', lambda q: q.group(1) + fl, t, count=1, flags=re.S); assert n == 1, f
    if 'class="gal' in t: t = t.replace('</body>', '<script src="/kt.js" defer></script>\n</body>')
    if f not in ('index.html', 'en.html', '404.html', 'guide.html'):
        t = re.sub(r'<a class="mo" href="[^"]*">.*?</a>', '<a class="mo" href="/#services">ເບິ່ງສິນຄ້າ</a>' if f == 'portfolio.html' else '<a class="mo" href="/portfolio">ເບິ່ງຜົນງານ</a>', t, flags=re.S)
    wr(f, t)
s = rd('sitemap.xml')
s = re.sub(r'(<loc>https://ktgarment\.com/(?:portfolio)?</loc><lastmod>)[^<]*', rf'\g<1>{DATE}', s)
s = re.sub(r'(<loc>https://ktgarment\.com/portfolio</loc><lastmod>[^<]*</lastmod>).*?(</url>)', lambda q: q.group(1) + ''.join(f'\n    <image:image><image:loc>{B}/img/t/{k}.webp</image:loc></image:image>' for k in seen) + '\n  ' + q.group(2), s, flags=re.S)
s = s.replace('</urlset>', ''.join(f'  <url><loc>{B}/{x}</loc><lastmod>{DATE}</lastmod></url>\n' for x, _ in NEW) + '</urlset>'); wr('sitemap.xml', s)
l = rd('llms.txt'); k = '- [Embroidery](https://ktgarment.com/embroidery)'; assert l.count(k) == 1
wr('llms.txt', l.replace(k, ''.join(f'- [{n} (Lao)]({B}/{x})\n' for x, n in (('cap', 'Caps with logo'), ('apron', 'Aprons with logo'), ('bag', 'Tote bags with logo'), ('jacket', 'Jackets and workwear with logo'))) + k))
print('v27 ok', len(W), 'works,', len(REAL), 'real')
