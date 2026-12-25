# v20: review fixes (dark-mode contrast, order button on every page, "want one like this" in the photo view, shorter phone page, /en in English).
# Run last, after v19.py. Safe to run twice.
import io, re, sys, json
from urllib.parse import quote
R = sys.argv[1]
rd = lambda f: io.open(f'{R}/{f}', encoding='utf-8', newline='').read()
def wr(f, t): io.open(f'{R}/{f}', 'w', encoding='utf-8', newline='').write(t)
def sub1(t, a, b, f):
    assert t.count(a) == 1, (f, t.count(a), a[:80]); return t.replace(a, b)
if '/* v20 */' in rd('index.html'): sys.exit('v20 already applied')

# ---------- home ----------
f = 'index.html'; t = rd(f); s = lambda a, b: sub1(t, a, b, f)
CSS = '''/* v20 */
.fd .f .sp{color:light-dark(#2f62ad,#8fc3f2);font-size:14px}
.of .pr{margin:0}
.of .pos{margin-top:10px}.brand b{color:light-dark(#2f62ad,#8fc3f2)}
.bgm{display:none;margin:16px 0 0;text-align:center}
.lbbar .want{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:48px;padding:0 20px;border-radius:999px;background:#25d366;color:#06301a;font-weight:800;text-decoration:none}.lbbar .want svg{width:22px;height:22px}
.lb img{max-height:74vh;max-height:74dvh}
@media(min-width:801px){.fgrid.fd:not(.fd4){grid-template-columns:minmax(0,1.7fr) minmax(0,1fr) minmax(0,1fr);align-items:stretch}.fd:not(.fd4) .f:not(.nt){display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.15fr)}.fd:not(.fd4) .f:not(.nt) .ph{aspect-ratio:auto;height:100%;max-height:270px}}
@media(max-width:600px){
 .hero .cta{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}.hero .cta .btn{justify-content:center;text-align:center;white-space:normal;line-height:1.3;padding:8px 10px;gap:8px;min-height:52px}
 #price .pr{grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}#price .pr article{padding:14px 12px}#price .pr .v{column-gap:6px}#price .pr .v b{font-size:21px}#price .pr .v small{flex-basis:100%}
 .bgrid:not(.all) .bl:not(.k){display:none}.bgm{display:block}
}
@media(max-width:760px){body{padding-bottom:0}footer{padding-bottom:calc(100px + env(safe-area-inset-bottom))}}
'''
# the last style block of the page must win, so append there
i = t.rindex('</style>', 0, t.index('</head>') if '</head>' in t else t.index('<body'))
t = t[:i] + CSS + t[i:]
t = s('href="/guide">ບໍ່ຮູ້ຈະເລືອກແນວໃດ? ໃຫ້ເຮົາຊ່ວຍ</a>', 'href="/guide">ຊ່ວຍເລືອກເສື້ອ</a>')
t = s('<div class="bgrid" id="blanks"></div>', '<div class="bgrid" id="blanks"></div>\n    <p class="bgm"><button type="button" class="btn ghost" id="bgm" aria-expanded="false" aria-controls="blanks">ເບິ່ງທັງ 16 ສີ</button></p>')
t = s('<figure class="bl" tabindex="0" data-i="${i}">', '''<figure class="bl${['01','03','15','25','28','32','35','40'].includes(b[0])?' k':''}" tabindex="0" role="button" data-i="${i}">''')
t = s("const bll=BL.map(", "$('bgm').onclick=e=>{const o=$('blanks').classList.toggle('all');e.currentTarget.setAttribute('aria-expanded',o);e.currentTarget.textContent=o?'ສະແດງໜ້ອຍລົງ':'ເບິ່ງທັງ 16 ສີ';if(!o)$('colours').scrollIntoView()};\nconst bll=BL.map(")
# photo cards are buttons: Enter and Space both work
t = s('<figure class="work" tabindex="0" data-i', '<figure class="work" tabindex="0" role="button" data-i')
t = t.replace('<figure class="f" tabindex="0" data-i', '<figure class="f" tabindex="0" role="button" data-i')
for k in ('.bl', '.f'):
    a = f"closest('{k}');if(f&&e.key==='Enter')openLB("
    t = s(a, f"closest('{k}');if(f&&(e.key==='Enter'||e.key===' '))e.preventDefault(),openLB(")
# photo view: ask for the same design, swipe left and right
t = s('<button type="button" id="lx">ປິດ ✕</button></div>', '</div>\n    <div class="lbbar"><a class="want" id="lw" target="_blank" rel="noopener"><svg viewBox="0 0 32 32" aria-hidden="true"><use href="#i-wa"/></svg>ຢາກໄດ້ແບບນີ້</a><button type="button" id="lx">ປິດ ✕</button></div>')
t = s("lbt.textContent=list[idx][1]}", "lbt.textContent=list[idx][1];$('lw').href='https://wa.me/8562054463757?text='+encodeURIComponent('ສະບາຍດີ KT GARMENT (ຈາກເວັບ), ຢາກໄດ້ແບບນີ້: '+list[idx][1]+'\\nhttps://ktgarment.com/img/'+list[idx][0]+'.jpg')}")
t = s("dlg.addEventListener('keydown',", "{let x0=null,y0=0;lbimg.addEventListener('touchstart',e=>{x0=e.touches.length===1?e.touches[0].clientX:null;y0=e.touches[0].clientY},{passive:true});lbimg.addEventListener('touchend',e=>{if(x0===null)return;const c=e.changedTouches[0],d=c.clientX-x0;if(Math.abs(d)>45&&Math.abs(d)>1.5*Math.abs(c.clientY-y0))show(idx+(d<0?1:-1));x0=null})}\ndlg.addEventListener('keydown',")
# a plain ?order link keeps the saved draft; only a link that sets the shirt type starts fresh
t = s("const guide=new URLSearchParams(location.search).has('order')", "const guide=new URLSearchParams(location.search).has('type')")
# opening the form from a link must not drop ?lang=en (the language is read later)
t = s("open();history.replaceState(null,'',location.pathname+location.hash)", "open();history.replaceState(null,'',location.pathname+(U.get('lang')==='en'?'?lang=en':'')+location.hash)")
EN = {'ຊ່ວຍເລືອກເສື້ອ': 'Help me choose', 'ເບິ່ງທັງ 16 ສີ': 'See all 16 colours', 'ຢາກໄດ້ແບບນີ້': 'I want one like this'}
t = s('const EN={', 'const EN={' + json.dumps(EN, ensure_ascii=False)[1:-1] + ', ')
wr(f, t)

# ---------- other pages ----------
ORD = {'polo': '/?order&amp;type=' + quote('ເສື້ອໂປໂລ'), 'tshirt': '/?order&amp;type=' + quote('ເສື້ອຢືດ'), 'embroidery': '/?order', 'screen-dtf': '/?order', 'guide': '/?order', 'en': '/?lang=en&amp;order'}
for p, u in ORD.items():
    f = p + '.html'; t = rd(f); en = p == 'en'
    form, short = ('Order form', 'Order') if en else ('ກອກຟອມສັ່ງເສື້ອ', 'ສັ່ງເສື້ອ')
    if p != 'guide':  # /guide has its own yellow button in the hero
        i = t.index('<p class="cta">'); j = t.index('<a class="btn ghost"', i)
        t = t[:j] + f'<a class="btn yel" href="{u}">{form}</a>' + t[j:]
    i = t.index('<nav class="mbar"'); j = t.index('</nav>', i)
    t = t[:j] + f'<a class="mo" href="{u}">{short}</a>' + t[j:]
    if en:
        t = sub1(t, '<a href="/?lang=en">Full site</a></nav>', '<a href="#price">Prices</a><a href="/?lang=en#work">Our work</a><a href="/?lang=en">Full site</a><a href="/" lang="lo">ລາວ</a></nav>', f)
        i = t.index('<nav class="fl"'); j = t.index('</nav>', i)
        t = t[:i] + '<nav class="fl" aria-label="More pages"><a href="/?lang=en">Full site</a><a href="/?lang=en#work">Our work</a><a href="/?lang=en#fabric">Fabrics and colours</a><a href="/?lang=en#price">Prices</a><a href="/?lang=en&amp;order">Order form</a><a href="/" lang="lo">ພາສາລາວ</a>' + t[j:]
    if p in ('screen-dtf', 'tshirt'):  # more print work
        pics = [('g_d_teach', 'ໂຮງຮຽນໄຊສົມພອນ')] if p == 'tshirt' else [('g_d_teach', 'ໂຮງຮຽນໄຊສົມພອນ'), ('g_d_chef', 'ຂະໜົມຈີບ by Lita'), ('g_d_vbm', 'VBM'), ('g_d_bou9', 'Tosakanth'), ('g_d_lawyer', 'Lawyer of the People')]
        h = ''.join(f'<figure class=l><img src="/img/t/{k}.webp" alt="{"ງານພິມ" if p != "tshirt" else "ເສື້ອຢືດ"} {c}" width="640" height="512" loading="lazy"><figcaption>{c}</figcaption></figure>' for k, c in pics)
        i = t.index('<div class="gal">'); j = t.index('</div><p class="note">', i); t = t[:j] + h + t[j:]
    wr(f, t)
f = 'page.css'; t = rd(f).rstrip('\n')
t += '''
/* v20 */
.yel{background:var(--acc);color:#0d1b33}
@media(max-width:760px){.mbar{grid-template-columns:.75fr 1.3fr 1.2fr}.mo{background:var(--acc);color:#0d1b33}}
@media(max-width:600px){.hero .cta{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}.hero .cta .btn{justify-content:center;text-align:center;line-height:1.3;padding:8px 10px}.hero .cta .btn:nth-child(3){grid-column:1/-1}
.pr{grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}.pr article{padding:14px 12px}.pr .v{column-gap:6px}.pr .v b{font-size:21px}.pr .v small{flex-basis:100%}.pr article:last-child:nth-child(odd){grid-column:1/-1}}
'''
wr(f, t)
f = 'guide.css'; t = rd(f).rstrip('\n'); wr(f, t + '\nh2+.two{margin-top:22px}.two h3{margin-top:4px}\n')
f = 'sitemap.xml'; t = rd(f); wr(f, re.sub(r'<lastmod>[^<]*</lastmod>', '<lastmod>2026-12-25</lastmod>', t))
