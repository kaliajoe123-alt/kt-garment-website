# v21: second review pass (25-12-2026). Phone back button closes the form / photo view, no past dates,
# tablet grids without leftover cards, hidden hero pictures not downloaded on phones, skip link, 404 page.
# Run last, after v20.py. Safe to run twice.
import io, re, sys
from urllib.parse import quote
R = sys.argv[1]
rd = lambda f: io.open(f'{R}/{f}', encoding='utf-8', newline='').read()
def wr(f, t): io.open(f'{R}/{f}', 'w', encoding='utf-8', newline='').write(t)
def sub1(t, a, b, f):
    assert t.count(a) == 1, (f, t.count(a), a[:80]); return t.replace(a, b)

WA = 'https://wa.me/8562054463757?text=' + quote('ສະບາຍດີ KT GARMENT (ຈາກເວັບ), ສົນໃຈສັ່ງເສື້ອ')
# ---------- 404 page (Vercel serves /404.html for any address that does not exist) ----------
wr('404.html', f'''<!DOCTYPE html>
<html lang="lo">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ບໍ່ພົບໜ້ານີ້ | KT GARMENT</title>
<meta name="robots" content="noindex">
<meta name="theme-color" content="#2f62ad">
<link rel="icon" href="/img/icon-32.png" sizes="32x32">
<link rel="apple-touch-icon" href="/img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+Lao:wght@400;500;700;800&family=Montserrat:wght@600;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/page.css">
<style>body{{min-height:100vh;min-height:100dvh;display:flex;flex-direction:column}}main{{flex:1;display:flex;flex-direction:column}}main .hero{{flex:1}}</style>
</head>
<body>
<header class="nav"><div class="wrap"><a class="brand" href="/"><img src="/img/t/kt_logo.webp" alt="KT GARMENT" width="200" height="113"><b>KT GARMENT</b></a><nav aria-label="ບໍລິການ"><a href="/polo"><span class="mh">ເສື້ອ</span>ໂປໂລ</a><a href="/tshirt">ເສື້ອຢືດ</a><a href="/embroidery">ປັກ<span class="n mh">ໂລໂກ້</span></a><a href="/screen-dtf">ສະກີນ<span class="mh"> ແລະ DTF</span></a><a href="/guide">ວິທີເລືອກ<span class="mh">ເສື້ອ</span></a></nav></div></header>
<main>
<section class="hero"><div class="wrap"><div>
<h1>ບໍ່ພົບໜ້ານີ້</h1>
<p class="lead">ລິ້ງນີ້ອາດຖືກປ່ຽນ ຫຼື ພິມຜິດ. ກັບໄປໜ້າຫຼັກ ຫຼື ທັກຫາເຮົາໄດ້ເລີຍ.</p>
<p class="lead" lang="en">Page not found. Go to the home page or message us.</p>
<p class="cta"><a class="btn yel" href="/">ໄປໜ້າຫຼັກ</a><a class="btn wa" href="{WA}" target="_blank" rel="noopener">ທັກ WhatsApp</a><a class="btn ghost" href="tel:+8562054463757">ໂທ 020 5446 3757</a></p>
</div></div></section>
</main>
<footer><div class="wrap"><nav class="fl" aria-label="ໜ້າອື່ນ"><a href="/">ໜ້າຫຼັກ</a><a href="/polo">ເສື້ອໂປໂລ</a><a href="/tshirt">ເສື້ອຢືດ</a><a href="/embroidery">ປັກ<span class="n">ໂລໂກ້</span></a><a href="/screen-dtf">ສະກີນ ແລະ DTF</a><a href="/guide">ວິທີເລືອກເສື້ອ</a><a href="/en">English</a></nav><span>© KT GARMENT · KT Uniform &amp; Fashion</span></div></footer>
<nav class="mbar" aria-label="ຕິດຕໍ່ດ່ວນ"><a class="mt" href="tel:+8562054463757">ໂທ</a><a class="mw" href="{WA}" target="_blank" rel="noopener">WhatsApp</a><a class="mo" href="/?order">ສັ່ງເສື້ອ</a></nav>
</body>
</html>
''')

if '/* v21 */' in rd('index.html'): sys.exit('v21 already applied (404.html rewritten)')

# ---------- home ----------
f = 'index.html'; t = rd(f); s = lambda a, b: sub1(t, a, b, f)
CSS = '''/* v21 */
.hero h1{text-wrap:balance}
.fdl{display:flex;flex-wrap:wrap;gap:0 22px}
.skip{position:absolute;left:8px;top:-80px;z-index:100;padding:12px 18px;border-radius:10px;background:var(--acc);color:#0d1b33;font-weight:800;text-decoration:none}.skip:focus{top:8px}
@media(min-width:601px) and (max-width:1099px){.lgrid{grid-template-columns:repeat(5,minmax(0,1fr))}.lg{height:124px;padding:12px}.lg img{max-height:92px}}
@media(min-width:601px) and (max-width:1199px){#price .pr{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(min-width:1001px) and (max-width:1099px){.bgrid{grid-template-columns:repeat(8,minmax(0,1fr))}.bl figcaption{font-size:12px}}
'''
i = t.rindex('</style>', 0, t.index('</head>'))
t = t[:i] + CSS + t[i:]
t = s('<body>\n', '<body>\n<a class="skip" href="#top">ຂ້າມໄປເນື້ອຫາ</a>\n')
t = s('<a href="/polo#fabric">ລາຍລະອຽດຜ້າໂປໂລ</a> &nbsp;·&nbsp; <a href="/tshirt#fabric">', '<a href="/polo#fabric">ລາຍລະອຽດຜ້າໂປໂລ</a><a href="/tshirt#fabric">')
# hero: the 2 shirts that phones hide are not downloaded there; the first ones load first
t = s('''return `<figure><img src="img/t/h_${k}.webp" alt="${esc(w[1])}"></figure>`}).join('')''',
      '''return `<figure><img src="img/t/h_${k}.webp" alt="${esc(w[1])}" ${i>3?'loading="lazy"':i<2?'fetchpriority="high"':''}></figure>`}).join('')''')
t = s("$('wall').innerHTML=['vone','sky','trade','pa','vv','sps'].map(k=>{", "$('wall').innerHTML=['vone','sky','trade','pa','vv','sps'].map((k,i)=>{")
# headline: "ຕາມແບບຂອງທ່ານ" stays together
t = s("const KEEP=['ເສື້ອ|ຢູ|ນິ|ຟອມ',", "const KEEP=['ຕາມ|ແບບ|ຂອງ|ທ່ານ','ເສື້ອ|ຢູ|ນິ|ຟອມ',")
# order form: no past dates
t = s("document.getElementById('of-x').addEventListener('click',()=>d.close());",
      "document.getElementById('of-x').addEventListener('click',()=>d.close());\ntry{document.getElementById('of-d').min=new Date(Date.now()-new Date().getTimezoneOffset()*6e4).toISOString().slice(0,10)}catch(e){}")
# the phone's back button closes the order form / photo view instead of leaving the site
t = s("open();history.replaceState(null,'',location.pathname+(U.get('lang')==='en'?'?lang=en':'')+location.hash)}}",
      "history.replaceState(null,'',location.pathname+(U.get('lang')==='en'?'?lang=en':'')+location.hash);open()}}")
t = s("const open=()=>{f.hidden=false;done.hidden=true;d.showModal?d.showModal():d.setAttribute('open','')};",
      "for(const x of [d,document.getElementById('dlg')]){if(!x.showModal)continue;const sm=x.showModal.bind(x);x.showModal=()=>{sm();try{history.pushState({ktdlg:1},'')}catch(e){}};x.addEventListener('close',()=>{if(history.state&&history.state.ktdlg)history.back()})}\naddEventListener('popstate',()=>{for(const x of document.querySelectorAll('dialog[open]'))x.close()});\nconst open=()=>{f.hidden=false;done.hidden=true;d.showModal?d.showModal():d.setAttribute('open','')};")
t = s('const EN={', 'const EN={"ຂ້າມໄປເນື້ອຫາ": "Skip to content", ')
wr(f, t)

# ---------- VERSIONS.md + sitemap ----------
f = 'VERSIONS.md'; t = rd(f)
if '| v21 |' not in t:
    wr(f, t.rstrip('\n') + '\n| v21 | 2026-12-25 | Second review pass (Joe asked for a re-check). The phone back button now closes the order form or the photo view instead of leaving the site; the date field refuses past dates; on tablets the logo, price and colour grids no longer leave 1–2 cards alone on the last row; phones no longer download the 2 hidden hero pictures; headline keeps "ຕາມແບບຂອງທ່ານ" together; skip link for keyboard users; friendly 404 page (404.html). **After a rebuild run `python src/v21.py .` last (after v20.py).** Backup `index_v20.bak.html`. |\n')
