# v23: /uniform page, /polo aimed at "ເສື້ອໂປໂລ ລາວ" with a colour section, factory facts on the home page.
# Run last, after v22.py. Stops if already applied.
import io, json, re, sys
from html import escape
from urllib.parse import quote
from PIL import Image
R = sys.argv[1]
rd = lambda f: io.open(f'{R}/{f}', encoding='utf-8', newline='').read()
def wr(f, t): io.open(f'{R}/{f}', 'w', encoding='utf-8', newline='').write(t)
def sub1(t, a, b, f):
    assert t.count(a) == 1, (f, t.count(a), a[:80]); return t.replace(a, b)
if 'href="/uniform"' in rd('index.html'): sys.exit('v23 already applied')
B = 'https://ktgarment.com'
N = '<span class="n">ໂລໂກ້</span>'
home, polo = rd('index.html'), rd('polo.html')
W = {w[0]: w for w in json.loads(re.search(r'const W=(\[\[.*?\]\]);', home, re.S).group(1))}
size = lambda k: Image.open(f'{R}/img/t/{k}.webp').size
def img(k, alt):
    w, h = size(k); return f'<img src="/img/t/{k}.webp" alt="{escape(alt)}" width="{w}" height="{h}" loading="lazy">'
sec = lambda alt, body: f'<section class="band{" alt" if alt else ""}"><div class="wrap">{body}</div></section>\n'

# ---------- /uniform, built from the /portfolio shell ----------
KINDS = [
 ('g_c28_0', 'ຫ້ອງການ, ທະນາຄານ ແລະ ບໍລິສັດ', f'ໂປໂລຜ້າ Cotton Poly ໜ້າຜ້າລຽບ ເບິ່ງເປັນທາງການ. ປັກ{N}ໜ້າເອິກ.', 'ໂປໂລ + ປັກ'),
 ('g_c00_0', 'ຄາເຟ່, ຮ້ານອາຫານ ແລະ ຮ້ານຄ້າ', f'ໂປໂລ ຫຼື ເສື້ອຢືດ ຄູ່ກັບຜ້າກັນເປື້ອນ ທີ່ມີ{N}ຮ້ານ.', 'ເສື້ອ + ຜ້າກັນເປື້ອນ'),
 ('g_c21_0', 'ໂຮງແຮມ ແລະ ທ່ອງທ່ຽວ', 'ໂປໂລແຕ່ງສີຄໍ ແລະ ແຂນ ຕາມສີຂອງອົງກອນ.', 'ໂປໂລແຕ່ງສີ'),
 ('g_r_sps', 'ທີມຊ່າງ ແລະ ບໍລິການ', f'ແຈັກເກັດ ຫຼື ຊຸດຊ່າງ ປັກ{N}ບໍລິສັດ.', 'ແຈັກເກັດ + ປັກ'),
 ('g_r_skp', 'ໂຮງຮຽນ ແລະ ສະຖາບັນ', 'ປັກກາໂຮງຮຽນໃສ່ເສື້ອ, ເສື້ອຮຸ່ນ ແລະ ໂປໂລ.', 'ປັກກາ'),
 ('g_r_toun', 'ທີມ ແລະ ງານກິດຈະກຳ', 'ເສື້ອຢືດ ພິມຊື່, ເບີ ຫຼື ລາຍສີເຕັມ.', 'ເສື້ອຢືດ + DTF'),
]
SHOW = 'g_r_sky g_c05_0 g_c31_0 g_r_vone g_c18_1 g_r_trade g_c07_0 g_c08_1'.split()
steps = re.search(r'<h2>ວິທີສັ່ງ</h2>(<ol class="steps">.*?</ol>)', polo, re.S).group(1)
steps = sub1(steps, '<p>ໂປໂລຕັດຫຍິບໃໝ່ 14–21 ມື້.</p>', '<p>ງານປັກ ແລະ ສະກີນ 3–10 ມື້, ໂປໂລຕັດຫຍິບໃໝ່ 14–21 ມື້.</p>', 'steps')
qa = lambda q, a: f'<div><h3>{q}</h3><p>{a}</p></div>'
kinds = ''.join(f'<article class="fc">{img(k, f"ເສື້ອຢູນິຟອມ {W[k][1]}")}<div><h3>{t}</h3><p>{d}</p><p class="fit"><b>ແນະນຳ:</b> {r}</p></div></article>' for k, t, d, r in KINDS)
wide = lambda k: size(k)[0] / size(k)[1]
gal = ''.join(f'<figure{" class=l" if f"<figure class=l><img src=" + chr(34) + f"/img/t/{k}.webp" in polo else ""}>{img(k, f"ເສື້ອຢູນິຟອມ {W[k][1]}")}<figcaption>{escape(W[k][1])}<small>{W[k][4]}</small></figcaption></figure>' for k in SHOW)
body = (
 sec(0, f'<h2>ຢູນິຟອມແບບໃດ ເໝາະກັບວຽກຂອງທ່ານ?</h2><p class="lead">ເລືອກຕາມວຽກທີ່ພະນັກງານເຮັດ ແລ້ວຈຶ່ງເລືອກຜ້າ ແລະ ສີ.</p><div class="fz t un">{kinds}</div><p class="note">ຍັງບໍ່ແນ່ໃຈ? <a href="/guide">ຕອບບໍ່ເກີນ 6 ຂໍ້ ແລ້ວເຮົາແນະນຳໃຫ້</a></p>')
 + sec(1, f'<h2>ຕົວຢ່າງເສື້ອຢູນິຟອມທີ່ເຮັດໃຫ້ລູກຄ້າ</h2><div class="gal pf">{gal}</div><p class="note">ມີທັງຮູບງານຈິງ ແລະ ຮູບແບບ (Mockup). <a href="/portfolio">ເບິ່ງຜົນງານຕາມປະເພດທຸລະກິດ</a></p>')
 + '<section class="band"><div class="wrap two"><div><h2>ກຽມຫຍັງແດ່ ກ່ອນສັ່ງໃຫ້ທັງທີມ?</h2><ul class="tick">'
 + f'<li>{N}ອົງກອນ ຫຼື ຮູບແບບທີ່ຢາກໄດ້</li><li>ສີເສື້ອ ລວມທັງສີຄໍ ແລະ ແຂນ</li><li>ລາຍການໄຊສ໌ຂອງພະນັກງານ (ໂປໂລ ແຍກ ຍິງ/ຊາຍ)</li><li>ຢາກໃສ່ຊື່ພະນັກງານ ຫຼື ບໍ່</li><li>ວັນທີ່ຕ້ອງການໃຊ້</li></ul></div>'
 + f'<div><h2>ເລືອກຫຍັງໄດ້ແດ່?</h2><ul class="tick"><li><a href="/polo">ເສື້ອໂປໂລ</a> ໄຊສ໌ຜູ້ຍິງ XXS–9XL, ຜູ້ຊາຍ XS–9XL</li><li><a href="/tshirt">ເສື້ອຢືດ</a> ຄໍມົນ</li><li>ຫຼາຍກວ່າ 40 ສີ</li><li><a href="/embroidery">ປັກ{N}</a> ຫຼື <a href="/screen-dtf">ສະກີນ/DTF</a></li><li>ໝວກ, ແຈັກເກັດ ແລະ ຜ້າກັນເປື້ອນ</li></ul></div></div></section>\n'
 + sec(1, f'<h2>ວິທີສັ່ງ</h2>{steps}')
 + sec(0, '<h2>ຄຳຖາມທີ່ຖາມເລື້ອຍ</h2><div class="faq">'
   + qa('ຕັດເສື້ອຢູນິຟອມ ໜ້ອຍສຸດຈັກໂຕ?', 'ບໍ່ມີຂັ້ນຕ່ຳ. ໂຕດຽວກໍຮັບ, ສັ່ງຫຼາຍ ລາຄາຕໍ່ໂຕຖືກລົງ.')
   + qa('ເສື້ອຢູນິຟອມ ລາຄາເທົ່າໃດ?', f'ໂປໂລ ປັກ{N}ໜ້າເອິກ 1 ຈຸດ ເລີ່ມຕົ້ນ 129.000 ກີບ/ໂຕ ຕອນສັ່ງ 10–30 ໂຕ, ຍັງບໍ່ລວມຄ່າຕີລາຍປັກ. <a href="/price">ເບິ່ງລາຄາ</a>')
   + qa('ໃຊ້ເວລາຈັກມື້?', 'ງານປັກ ແລະ ສະກີນ 3–10 ມື້, ໂປໂລຕັດຫຍິບໃໝ່ 14–21 ມື້.')
   + qa('ປັກຊື່ພະນັກງານແຕ່ລະຄົນໄດ້ບໍ?', 'ໄດ້. ສົ່ງລາຍຊື່ ພ້ອມໄຊສ໌ຂອງແຕ່ລະຄົນມາ.')
   + qa('ມີເສື້ອຢູ່ແລ້ວ ໃຫ້ປັກຢ່າງດຽວໄດ້ບໍ?', f'ໄດ້. ເອົາເສື້ອມາ ເຮົາປັກ ຫຼື ພິມ{N}ໃຫ້.')
   + qa('ໄດ້ເບິ່ງແບບກ່ອນຜະລິດບໍ?', 'ໄດ້. ເຮົາເຮັດ Mockup ໃຫ້ເບິ່ງ ແລະ ແກ້ຈົນພໍໃຈ ກ່ອນຜະລິດ.') + '</div>'))
assert '129.000' in rd('price.html')
t = rd('portfolio.html')
title = 'ເສື້ອຢູນິຟອມ ຊຸດຟອມພະນັກງານ ຮັບຕັດ ປັກໂລໂກ້ ໃນລາວ | KT GARMENT'
desc = 'ຮັບຕັດເສື້ອຢູນິຟອມ (ຍູນິຟອມ), ຊຸດຟອມພະນັກງານ ໃຫ້ບໍລິສັດ, ຮ້ານຄ້າ, ໂຮງແຮມ ແລະ ໂຮງຮຽນ. ໂປໂລ, ເສື້ອຢືດ, ປັກ ຫຼື ສະກີນໂລໂກ້. ບໍ່ມີຂັ້ນຕ່ຳ. ໂທ/WhatsApp 020 5446 3757.'
lead = f'ໂຮງງານ KT ຮັບຕັດເສື້ອຢູນິຟອມ ແລະ ຊຸດຟອມພະນັກງານ ຕາມສີ ແລະ {N}ຂອງອົງກອນ. ໂຕດຽວ ຫຼື ທັງບໍລິສັດກໍຮັບ.'
for rx, v in ((r'<title>[^<]*', '<title>' + title), (r'(<meta name="description" content=")[^"]*', r'\g<1>' + desc), (r'(<meta property="og:title" content=")[^"]*', r'\g<1>' + title),
              (r'(<meta property="og:description" content=")[^"]*', r'\g<1>' + desc), (r'(<meta property="og:image" content=")[^"]*', rf'\g<1>{B}/img/g_c05_0.jpg'),
              (r'(<link rel="canonical" href=")[^"]*', rf'\g<1>{B}/uniform'), (r'(<meta property="og:url" content=")[^"]*', rf'\g<1>{B}/uniform'),
              (r'<h1>.*?</h1>', '<h1><span class="n">ເສື້ອຢູນິຟອມ</span> ຕັດຕາມແບບອົງກອນ</h1>'), (r'(</h1>\n<p class="lead">).*?</p>', rf'\g<1>{lead}</p>')):
    t, n = re.subn(rx, v, t, count=1, flags=re.S); assert n == 1, rx
g = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', t, re.S).group(1))
biz = [x for x in g['@graph'] if x['@type'] == 'LocalBusiness'][0]
g['@graph'] = [{'@type': 'Service', '@id': f'{B}/uniform#service', 'name': 'ຮັບຕັດເສື້ອຢູນິຟອມ', 'alternateName': ['ຍູນິຟອມ', 'ຊຸດຟອມພະນັກງານ', 'Staff uniforms'], 'url': f'{B}/uniform', 'areaServed': {'@type': 'Country', 'name': 'Laos'}, 'provider': {'@id': f'{B}/#business'}}, biz,
  {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'KT GARMENT', 'item': f'{B}/'}, {'@type': 'ListItem', 'position': 2, 'name': 'ເສື້ອຢູນິຟອມ', 'item': f'{B}/uniform'}]}]
t = re.sub(r'(<script type="application/ld\+json">).*?(</script>)', lambda m: m.group(1) + json.dumps(g, ensure_ascii=False) + m.group(2), t, count=1, flags=re.S)
w, h = size('g_c05_0')
t = re.sub(r'(<section class="hero">.*?<figure>)<img[^>]*>', lambda m: m.group(1) + f'<img src="/img/t/g_c05_0.webp" alt="ເສື້ອຢູນິຟອມ ANOUSITH EXPRESS ໂດຍ KT GARMENT" width="{w}" height="{h}" fetchpriority="high">', t, count=1, flags=re.S)
a = t.index('</section>', t.index('<section class="hero">')) + 10
t = t[:a] + '\n' + body + t[t.index('<section class="band end">'):]
t = re.sub(r'href="https://wa\.me/8562054463757\?text=[^"]*"', 'href="https://wa.me/8562054463757?text=' + quote('ສະບາຍດີ KT GARMENT (ຈາກເວັບ), ຢາກຕັດເສື້ອຢູນິຟອມ') + '"', t)
wr('uniform.html', t)

# ---------- /polo ----------
f = 'polo.html'; t = polo
ot = re.search(r'<title>([^<]*)', t).group(1); od = re.search(r'<meta name="description" content="([^"]*)', t).group(1)
nt = 'ເສື້ອໂປໂລ ລາວ: ຮັບຕັດ ປັກໂລໂກ້ ຫຼາຍກວ່າ 40 ສີ | KT GARMENT'
nd = 'ສັ່ງເຮັດເສື້ອໂປໂລ ໃນລາວ ຈາກໂຮງງານ KT: ຫຼາຍກວ່າ 40 ສີ, ໂປໂລແຕ່ງສີ, ຜ້າຫຼາຍຊະນິດ, ປັກ ຫຼື ສະກີນໂລໂກ້. ເລີ່ມ 109.000 ກີບ/ໂຕ, ບໍ່ມີຂັ້ນຕ່ຳ. ໂທ/WhatsApp 020 5446 3757.'
t = t.replace(ot, nt).replace(od, nd)
t = sub1(t, '<h1>ສັ່ງເຮັດເສື້ອໂປໂລ</h1>', '<h1>ເສື້ອໂປໂລ ສັ່ງເຮັດຕາມແບບ</h1>', f)
t = re.sub(r'(</h1>\n<p class="lead">).*?</p>', rf'\g<1>ໂຮງງານ KT ຮັບຕັດເສື້ອໂປໂລໃນລາວ ທັງສີດຽວ ແລະ ແຕ່ງສີ. ມີຫຼາຍກວ່າ 40 ສີ, ປັກ ຫຼື ສະກີນ{N}ໄດ້. ສັ່ງໃຫ້ພະນັກງານ? <a href="/uniform">ເບິ່ງເສື້ອຢູນິຟອມ</a></p>', t, count=1, flags=re.S)
BL = json.loads(re.search(r'const BL=(\[\[.*?\]\]),num=', home, re.S).group(1).replace("'", '"'))
cols = ''.join(f'<figure>{img("blank_" + b[0], "ເສື້ອໂປໂລ ສີ" + b[1])}<figcaption>{b[1]}</figcaption></figure>' for b in BL)
mark = '<section class="band"><div class="wrap"><h2>ຕົວຢ່າງເສື້ອໂປໂລທີ່ເຮັດໃຫ້ລູກຄ້າ</h2>'
t = sub1(t, mark, f'<section class="band" id="colours"><div class="wrap"><h2>ສີເສື້ອໂປໂລ</h2><p class="lead">ຕົວຢ່າງ {len(BL)} ສີ ຜ້າ Cotton Poly ຈາກທັງໝົດຫຼາຍກວ່າ 40 ສີ. ທັກມາຂໍເບິ່ງແຜ່ນສີໄດ້.</p><div class="cols">{cols}</div></div></section>' + mark.replace('class="band"', 'class="band alt"'), f)
a = t.index('ຕົວຢ່າງເສື້ອໂປໂລທີ່'); z = t.index('<section class="band end">')   # keep the light/tinted rhythm after the new section
t = t[:a] + re.sub(r'<section class="band( alt)?"', lambda m: '<section class="band"' if m.group(1) else '<section class="band alt"', t[a:z]) + t[z:]
wr(f, t)
t = rd('page.css')
wr('page.css', t.rstrip('\n') + '''
/* v23 */
.un .fc{grid-template-columns:minmax(0,1fr)}.un .fc img{aspect-ratio:4/3}
@media(min-width:601px) and (max-width:900px){.fz.un{grid-template-columns:repeat(2,minmax(0,1fr))}}
.cols{display:grid;grid-template-columns:repeat(8,1fr);gap:14px;margin-top:22px}.cols figure{margin:0;text-align:center}.cols img{width:100%;height:auto;border-radius:12px;display:block}.cols figcaption{font-size:15px;margin-top:6px}
@media(max-width:900px){.cols{grid-template-columns:repeat(4,1fr);gap:10px}.cols figcaption{font-size:14px}}
''')

# ---------- links on every page ----------
for f in 'polo tshirt embroidery screen-dtf guide portfolio price uniform'.split():
    t = rd(f + '.html'); a = t.index('<nav class="fl"')
    wr(f + '.html', t[:a] + sub1(t[a:], '<a href="/polo">', '<a href="/uniform">ເສື້ອຢູນິຟອມ</a><a href="/polo">', f))

# ---------- home ----------
f = 'index.html'; t = home
ot = re.search(r'<title>([^<]*)', t).group(1)
t = t.replace(ot, 'ໂຮງງານຕັດຫຍິບ ວຽງຈັນ ລາວ: ເສື້ອຢູນິຟອມ ໂປໂລ ປັກ ສະກີນ | KT GARMENT')
FACT = 'ຮັບຕັດເສື້ອຢູນິຟອມ, ໂປໂລ ແລະ ເສື້ອຢືດ ໃຫ້ບໍລິສັດ, ໂຮງຮຽນ, ຮ້ານຄ້າ ແລະ ອົງກອນ. ທີ່ຢູ່: ບ້ານໂພນເຄັງ ເມືອງໄຊເສດຖາ ນະຄອນຫຼວງວຽງຈັນ. ເປີດ ຈັນ–ສຸກ 8:00–17:30, ເສົາ 8:00–16:00.'
t = sub1(t, '<h2>ໂຮງງານຂອງເຮົາເອງ</h2>', '<h2>ໂຮງງານຕັດຫຍິບຂອງເຮົາເອງ</h2>', f)
a = t.index('id="factory"'); i = t.index('<div class="fac">', a)
t = t[:i] + f'<p class="facp">{FACT}</p>\n    ' + t[i:]
a = t.index('id="services"'); i = t.index('</section>', a); i = t.rindex('</div>', a, i)
t = t[:i] + '<p class="note fdl"><a href="/uniform">ເລືອກຢູນິຟອມຕາມປະເພດວຽກ</a></p>\n  ' + t[i:]
a = t.index('<nav class="fl"'); t = t[:a] + sub1(t[a:], '<a href="/polo">', '<a href="/uniform">ຮັບຕັດເສື້ອຢູນິຟອມ</a><a href="/polo">', f)
EN = {'ໂຮງງານຕັດຫຍິບຂອງເຮົາເອງ': 'Our own garment factory', FACT: 'We make uniforms, polo shirts and T-shirts for companies, schools, shops and organisations. Address: Ban Phonkheng, Xaysettha District, Vientiane Capital. Open Mon–Fri 8:00–17:30, Sat 8:00–16:00.',
      'ເລືອກຢູນິຟອມຕາມປະເພດວຽກ': 'Choose a uniform by type of work (Lao)', 'ຮັບຕັດເສື້ອຢູນິຟອມ': 'Uniforms (Lao)'}
t = sub1(t, 'const EN={', 'const EN={' + json.dumps(EN, ensure_ascii=False)[1:-1] + ', ', f)
wr(f, t)
t = rd('sitemap.xml')
wr('sitemap.xml', sub1(t, f'  <url><loc>{B}/polo</loc>', f'  <url><loc>{B}/uniform</loc><lastmod>2026-12-25</lastmod></url>\n  <url><loc>{B}/polo</loc>', 'sitemap'))
t = rd('llms.txt')
wr('llms.txt', sub1(t, f'- [Polo shirts]({B}/polo)', f'- [Staff uniforms by type of work (Lao)]({B}/uniform)\n- [Polo shirts]({B}/polo)', 'llms'))
