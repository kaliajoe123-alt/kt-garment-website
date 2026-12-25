# v22: two new search pages (/portfolio, /price), share picture per page, large previews in Google, picture sitemap, IndexNow key.
# Run last, after v21.py. Safe to run twice.
import io, json, os, re, sys
from html import escape
from urllib.parse import quote
from PIL import Image
R = sys.argv[1]
rd = lambda f: io.open(f'{R}/{f}', encoding='utf-8', newline='').read()
def wr(f, t): io.open(f'{R}/{f}', 'w', encoding='utf-8', newline='').write(t)
def sub1(t, a, b, f):
    assert t.count(a) == 1, (f, t.count(a), a[:80]); return t.replace(a, b)
if 'href="/portfolio"' in rd('index.html'): sys.exit('v22 already applied')
B, DATE, KEY = 'https://ktgarment.com', '2026-12-25', '7c1f0a94d2e84b6fb35a6e0c9d17428e'
WA = 'https://wa.me/8562054463757?text='
wa = lambda s: WA + quote('ສະບາຍດີ KT GARMENT (ຈາກເວັບ), ' + s)

# ---------- pictures come from the home gallery list, so names stay in one place ----------
home = rd('index.html')
W = {w[0]: w for w in json.loads(re.search(r'const W=(\[\[.*?\]\]);', home, re.S).group(1))}
GROUPS = [
 ('ທະນາຄານ ແລະ ການເງິນ', 'ໂປໂລ ແລະ ເສື້ອຢືດພະນັກງານ, ໂລໂກ້ປັກ ຫຼື ພິມຕາມສີຂອງອົງກອນ.', 'g_c18_1 g_r_jdb g_c28_0 g_c15_0'),
 ('ໂຮງຮຽນ ແລະ ນັກສຶກສາ', 'ເສື້ອຮຸ່ນ, ເສື້ອພິມລາຍ ແລະ ງານປັກກາໂຮງຮຽນ.', 'g_c17_0 g_c12_0 g_c34_0 g_d_teach g_r_skp g_r_simsav'),
 ('ຮ້ານອາຫານ, ຄາເຟ່ ແລະ ເຄື່ອງດື່ມ', 'ເສື້ອພະນັກງານ, ຜ້າກັນເປື້ອນ ແລະ ກະເປົາຜ້າ ທີ່ມີໂລໂກ້ຮ້ານ.', 'g_c00_1 g_c00_0 g_c08_1 g_c43_0 g_r_waan g_d_chef g_c32_1 g_r_vv'),
 ('ຮ້ານຄ້າ ແລະ ຄວາມງາມ', 'ໂປໂລ, ເສື້ອພິມລາຍ ແລະ ງານປັກໂລໂກ້ຮ້ານ.', 'g_r_vone g_c13_1 g_r_viisa g_d_ny26 g_r_kham g_r_pa'),
 ('ບໍລິສັດ, ໂຮງແຮມ ແລະ ທ່ອງທ່ຽວ', 'ເສື້ອຢູນິຟອມບໍລິສັດ, ໂປໂລແຕ່ງສີ, ແຈັກເກັດ ແລະ ໝວກ.', 'g_r_sky g_c05_0 g_cST_0 g_c07_0 g_c10_0 g_c21_0 g_c27_1 g_c01_2 g_r_sps g_c09_0 g_r_kpn g_r_all'),
 ('ອົງການ ແລະ ພາກລັດ', 'ໂປໂລ ແລະ ງານປັກກາອົງກອນ.', 'g_r_trade g_r_tradeemb g_c31_0 g_r_uxo g_c41_0'),
 ('ເສື້ອທີມ ແລະ ພິມລາຍ', 'ພິມຊື່, ເບີ ແລະ ລາຍສີເຕັມ.', 'g_r_toun g_d_bou9 g_r_phita g_d_tosa'),
]
nl = lambda s: s.replace('ໂລໂກ້', '<span class="n">ໂລໂກ້</span>')
used = []
def fig(k):
    _, name, sub, _, tag = W[k]; w, h = Image.open(f'{R}/img/t/{k}.webp').size
    alt = f'{tag} {name}, {sub}: ຜົນງານ KT GARMENT'; used.append((k, alt))
    left = ' class="l"' if f'{k}.webp' in rd('polo.html') and f'<figure class=l><img src="/img/t/{k}.webp"' in rd('polo.html') + rd('tshirt.html') + rd('screen-dtf.html') else ''
    return f'<figure{left}><img src="/img/t/{k}.webp" alt="{escape(alt)}" width="{w}" height="{h}" loading="lazy"><figcaption>{escape(name)}<small>{escape(sub)}</small></figcaption></figure>'
def pbody():
    o = ''
    for i, (t, d, ks) in enumerate(GROUPS):
        o += f'<section class="band{" alt" if i % 2 else ""}"><div class="wrap"><h2>{t}</h2><p class="lead">{nl(d)}</p><div class="gal pf">{"".join(fig(k) for k in ks.split())}</div></div></section>\n'
    return o + '<section class="band"><div class="wrap"><p class="note">ມີທັງຮູບຖ່າຍງານຈິງ ແລະ ຮູບແບບ (Mockup) ທີ່ເຮັດໃຫ້ລູກຄ້າ. ເບິ່ງເພີ່ມ: <a href="/polo">ເສື້ອໂປໂລ</a> · <a href="/tshirt">ເສື້ອຢືດ</a> · <a href="/embroidery">ງານປັກ</a> · <a href="/screen-dtf">ສະກີນ ແລະ DTF</a> · <a href="/price">ລາຄາ</a></p></div></section>\n'

# ---------- price page: only the starting prices already on the site (v17, customer price lists 13/14-11-2026) ----------
polo = rd('polo.html')
CARDS = {f: re.search(r'<div class="pr">(.*?)</div><p class="prn">', rd(f), re.S).group(1) for f in ('polo.html', 'tshirt.html')}
arts = lambda s: re.findall(r'<article>.*?</article>', s, re.S)
P = arts(CARDS['polo.html']); T = [a for a in arts(CARDS['tshirt.html']) if 'ເສື້ອຢືດ' in a or 'ເສື້ອຍືດ' in a]
num = lambda a: int(re.search(r'<b>([\d.]+)</b>', a).group(1).replace('.', ''))
pp, pe, pd_, pt = num(P[0]), num(P[1]), num(P[2]), num(T[0])
k = lambda n: f'{n:,}'.replace(',', '.')
prn = re.search(r'<p class="prn">(.*?)</p>', polo, re.S).group(1)
plead = re.search(r'id="price">.*?<p class="lead">(.*?)</p>', polo, re.S).group(1)
row = lambda a, b, c: f'<tr><td>{a}</td><td>{b}</td><td><b>{c}</b> ກີບ/ໂຕ</td></tr>'
qa = lambda q, a: f'<div><h3>{q}</h3><p>{a}</p></div>'
def prbody():
    return f'''<section class="band" id="price"><div class="wrap"><h2>ລາຄາເລີ່ມຕົ້ນ</h2><p class="lead">{plead}</p><div class="pr">{P[0]}{T[0]}{P[1]}{P[2]}</div><p class="prn">{prn}</p></div></section>
<section class="band alt"><div class="wrap"><h2>ຕົວຢ່າງການຄິດລາຄາ</h2><p class="lead">ຄິດຈາກລາຄາເລີ່ມຕົ້ນຂ້າງເທິງ, ສັ່ງ 10–30 ໂຕ. ຍັງບໍ່ລວມຄ່າອອກແບບ ຫຼື ຕີລາຍປັກ.</p><div class="tw"><table><thead><tr><th>ແບບ</th><th>ວິທີຄິດ</th><th>ເລີ່ມຕົ້ນ</th></tr></thead><tbody>{row('ໂປໂລ ປັກ<span class="n">ໂລໂກ້</span>ໜ້າເອິກ 1 ຈຸດ', f'{k(pp)} + {k(pe)}', k(pp + pe))}{row('ໂປໂລ ປັກໜ້າເອິກ ແລະ ແຂນ 2 ຈຸດ', f'{k(pp)} + {k(pe)} + {k(pe)}', k(pp + 2 * pe))}{row('ເສື້ອຢືດ ພິມ<span class="n">ໂລໂກ້</span>ນ້ອຍ 1 ຈຸດ', f'{k(pt)} + {k(pd_)}', k(pt + pd_))}</tbody></table></div></div></section>
<section class="band"><div class="wrap two"><div><h2>ລາຄາຂຶ້ນກັບຫຍັງ?</h2><ul class="tick"><li>ຊະນິດເສື້ອ ແລະ ຜ້າ (<a href="/guide">ວິທີເລືອກຜ້າ</a>)</li><li>ຈຳນວນ: ສັ່ງຫຼາຍ ລາຄາຕໍ່ໂຕຖືກລົງ</li><li>ຂະໜາດລາຍ ແລະ ຈຳນວນຈຸດທີ່ປັກ ຫຼື ພິມ</li><li>ໄຊສ໌ໃຫຍ່</li></ul></div><div><h2>ສົ່ງຫຍັງມາ ເພື່ອຮູ້ລາຄາຈິງ?</h2><ul class="tick"><li>ຊະນິດເສື້ອ ແລະ ສີ</li><li>ຈຳນວນໂດຍປະມານ</li><li>ຮູບ<span class="n">ໂລໂກ້</span> ຫຼື ແບບທີ່ຢາກໄດ້</li><li>ວັນທີ່ຕ້ອງການໃຊ້</li></ul></div></div></section>
<section class="band alt"><div class="wrap"><h2>ຄຳຖາມທີ່ຖາມເລື້ອຍ</h2><div class="faq">{qa('ຕັດເສື້ອໂຕດຽວໄດ້ບໍ?', 'ໄດ້, ບໍ່ມີຂັ້ນຕ່ຳ. ສັ່ງ 1–9 ໂຕ ລາຄາຕໍ່ໂຕສູງກວ່າລາຄາຂ້າງເທິງ.')}{qa('ເອົາເສື້ອມາເອງ ໃຫ້ປັກ ຫຼື ພິມໄດ້ບໍ?', 'ໄດ້. ຄິດແຕ່ຄ່າປັກ ຫຼື ພິມ ແລະ ຄ່າລາຍ (ຖ້າມີ).')}{qa('ເຮັດ Mockup ເສຍເງິນບໍ?', 'ເຮົາເຮັດ Mockup ໃຫ້ເບິ່ງກ່ອນຜະລິດ.')}{qa('ໃຊ້ເວລາຈັກມື້?', 'ງານປັກ ແລະ ສະກີນ 3–10 ມື້, ໂປໂລຕັດຫຍິບໃໝ່ 14–21 ມື້.')}</div></div></section>
'''
# ---------- build both pages from /polo ----------
def page(slug, title, desc, name, h1, lead, img, alt, body, ask, extra=None):
    t = polo; f = slug
    for rx, v in ((r'<title>[^<]*</title>', f'<title>{escape(title)}</title>'), (r'(<meta name="description" content=")[^"]*', r'\g<1>' + escape(desc)),
                  (r'(<meta property="og:title" content=")[^"]*', r'\g<1>' + escape(title)), (r'(<meta property="og:description" content=")[^"]*', r'\g<1>' + escape(desc)),
                  (r'(<link rel="canonical" href=")[^"]*', rf'\g<1>{B}/{slug}'), (r'(<meta property="og:url" content=")[^"]*', rf'\g<1>{B}/{slug}'),
                  (r'<h1>.*?</h1>', f'<h1>{h1}</h1>'), (r'(</h1>\n<p class="lead">).*?</p>', rf'\g<1>{lead}</p>')):
        t, n = re.subn(rx, v, t, count=1, flags=re.S); assert n == 1, (f, rx)
    t = re.sub(r'<link rel="alternate" hreflang[^>]*>\n?', '', t)
    biz = [g for g in json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', polo, re.S).group(1))['@graph'] if g['@type'] == 'LocalBusiness'][0]
    G = [{'@type': 'WebPage', '@id': f'{B}/{slug}#page', 'name': name, 'url': f'{B}/{slug}', 'inLanguage': 'lo', 'about': {'@id': f'{B}/#business'}}, biz,
         {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'KT GARMENT', 'item': f'{B}/'}, {'@type': 'ListItem', 'position': 2, 'name': name, 'item': f'{B}/{slug}'}]}] + (extra or [])
    ld = json.dumps({'@context': 'https://schema.org', '@graph': G}, ensure_ascii=False)
    t = re.sub(r'(<script type="application/ld\+json">).*?(</script>)', lambda m: m.group(1) + ld + m.group(2), t, count=1, flags=re.S)
    w, h = Image.open(f'{R}/img/t/{img}.webp').size
    t = re.sub(r'(<section class="hero">.*?<figure>)<img[^>]*>', lambda m: m.group(1) + f'<img src="/img/t/{img}.webp" alt="{alt}" width="{w}" height="{h}" fetchpriority="high">', t, count=1, flags=re.S)
    a = t.index('</section>', t.index('<section class="hero">')) + len('</section>'); z = t.index('<section class="band end">')
    t = t[:a] + '\n' + body + t[z:]
    t = t.replace(' aria-current="page"', '')
    t = re.sub(r'href="https://wa\.me/8562054463757\?text=[^"]*"', f'href="{wa(ask)}"', t)
    t = re.sub(r'href="/\?order[^"]*"', 'href="/?order"', t)
    wr(f'{slug}.html', t)
page('portfolio', 'ຜົນງານຕັດເສື້ອຢູນິຟອມ ປັກໂລໂກ້ ໃຫ້ອົງກອນໃນລາວ | KT GARMENT',
     'ເບິ່ງຜົນງານເສື້ອຢູນິຟອມ, ໂປໂລ, ເສື້ອຮຸ່ນ ແລະ ງານປັກ ທີ່ KT ເຮັດໃຫ້ທະນາຄານ, ໂຮງຮຽນ, ຄາເຟ່, ໂຮງແຮມ ແລະ ບໍລິສັດໃນລາວ. ໂທ/WhatsApp 020 5446 3757.',
     'ຜົນງານ', 'ຜົນງານ<span class="n">ເສື້ອຢູນິຟອມ</span> ແລະ ງານປັກ', 'ຕົວຢ່າງເສື້ອທີ່ KT ເຮັດໃຫ້ລູກຄ້າ ແຍກຕາມປະເພດທຸລະກິດ. ເຫັນແບບທີ່ມັກ ສົ່ງຮູບມາທາງ WhatsApp ໄດ້ເລີຍ.',
     'g_c05_0', 'ໂປໂລ ANOUSITH EXPRESS ຜົນງານ KT GARMENT', pbody(), 'ເຫັນຜົນງານໃນເວັບ ຢາກສັ່ງເຮັດເສື້ອ')
off = lambda n, v, u: {'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': n}, 'priceSpecification': {'@type': 'UnitPriceSpecification', 'minPrice': v, 'priceCurrency': 'LAK', 'unitText': u}}
page('price', 'ຕັດເສື້ອ ລາຄາເທົ່າໃດ? ໂປໂລ ເສື້ອທີມ ປັກ ສະກີນ ໃນລາວ | KT GARMENT',
     f'ລາຄາຕັດເສື້ອຢູນິຟອມ: ໂປໂລ ເລີ່ມ {k(pp)} ກີບ, ເສື້ອຢືດ {k(pt)} ກີບ, ປັກໂລໂກ້ {k(pe)} ກີບ/ຈຸດ, ສະກີນ {k(pd_)} ກີບ/ຈຸດ. ບໍ່ມີຂັ້ນຕ່ຳ. ໂທ/WhatsApp 020 5446 3757.',
     'ລາຄາ', 'ຕັດເສື້ອ ລາຄາເທົ່າໃດ?', 'ລາຄາເລີ່ມຕົ້ນຂອງເສື້ອໂປໂລ, ເສື້ອຢືດ, ງານປັກ ແລະ ສະກີນ ພ້ອມຕົວຢ່າງການຄິດລາຄາ.',
     's_polo', 'ເສື້ອໂປໂລຫຼາຍສີ', prbody(), 'ຂໍໃບສະເໜີລາຄາ',
     [{'@type': 'OfferCatalog', 'name': 'ລາຄາເລີ່ມຕົ້ນ', 'itemListElement': [off('ເສື້ອໂປໂລ', pp, 'ໂຕ'), off('ເສື້ອຢືດ', pt, 'ໂຕ'), off('ປັກໂລໂກ້', pe, 'ຈຸດ'), off('ສະກີນ / DTF', pd_, 'ຈຸດ')]}])
t = rd('page.css')
wr('page.css', t.rstrip('\n') + '''
/* v22 */
.pf figcaption small{display:block;font-weight:400;font-size:14px;color:var(--mut)}
.tw{overflow-x:auto;margin-top:22px;border:1px solid var(--line);border-radius:16px;background:var(--bg)}.tw table{width:100%;border-collapse:collapse;font-size:16px}.tw th,.tw td{text-align:left;padding:12px 16px;border-bottom:1px solid var(--line);vertical-align:top}.tw tr:last-child td{border-bottom:0}.tw th{font-size:15px;color:var(--mut)}.tick a{color:var(--link);font-weight:700}
@media(max-width:600px){.tw thead{display:none}.tw tr{display:block;padding:12px 14px;border-bottom:1px solid var(--line)}.tw tbody tr:last-child{border-bottom:0}.tw td{display:block;border:0;padding:0}.tw td:first-child{font-weight:700}.tw td:nth-child(2){color:var(--mut);font-size:15px}}
''')

# ---------- links, share pictures, previews ----------
FOOT = '<a href="/guide">ວິທີເລືອກເສື້ອ</a>'
OG = {'polo.html': 's_polo', 'tshirt.html': 's_tee', 'embroidery.html': 's_emb', 'screen-dtf.html': 's_print', 'portfolio.html': 'og', 'price.html': 's_polo', 'guide.html': 'og', 'en.html': 'og'}
for f, img in OG.items():
    t = rd(f)
    t = sub1(t, f'<meta property="og:image" content="{B}/img/og.jpg">', f'<meta property="og:image" content="{B}/img/{img}.jpg">\n<meta name="robots" content="max-image-preview:large">', f)
    if f != 'en.html':
        a = t.index('<nav class="fl"'); t = t[:a] + sub1(t[a:], FOOT, '<a href="/portfolio">ຜົນງານ</a><a href="/price">ລາຄາ</a>' + FOOT, f)
    if f in ('polo.html', 'tshirt.html', 'embroidery.html', 'screen-dtf.html'):
        t = sub1(t, '<p class="prn">', '<p class="note"><a href="/price">ເບິ່ງຕົວຢ່າງການຄິດລາຄາ</a> · <a href="/portfolio">ເບິ່ງຜົນງານຕາມປະເພດທຸລະກິດ</a></p><p class="prn">', f)
    if f == 'en.html':
        t = re.sub(r'<h1>.*?</h1>', '<h1>Garment factory in Laos for uniforms and polo shirts</h1>', t, count=1)
    wr(f, t)
f = 'index.html'; t = home
t = sub1(t, '<link rel="canonical"', '<meta name="robots" content="max-image-preview:large">\n<link rel="canonical"', f)
t = sub1(t, '<button type="button" class="btn ghost" id="more">ເບິ່ງຜົນງານທັງໝົດ</button></p>', '<button type="button" class="btn ghost" id="more">ເບິ່ງຜົນງານທັງໝົດ</button></p>\n    <p class="note fdl" style="text-align:center"><a href="/portfolio">ເບິ່ງຜົນງານຕາມປະເພດທຸລະກິດ</a></p>', f)
a = t.index('id="price"'); b = t.index('</section>', a); seg = t[a:b]; i = seg.index('<p class="cta">') if '<p class="cta">' in seg else seg.rindex('<p>')
t = t[:a] + seg[:i] + '<p class="note fdl"><a href="/price">ເບິ່ງຕົວຢ່າງການຄິດລາຄາ</a></p>' + seg[i:] + t[b:]
a = t.index('<nav class="fl"'); t = t[:a] + sub1(t[a:], '<a href="/guide">', '<a href="/portfolio">ຜົນງານຕາມປະເພດທຸລະກິດ</a><a href="/price">ລາຄາຕັດເສື້ອ</a><a href="/guide">', f)
EN = {'ເບິ່ງຜົນງານຕາມປະເພດທຸລະກິດ': 'See work by type of business (Lao)', 'ເບິ່ງຕົວຢ່າງການຄິດລາຄາ': 'See price examples (Lao)', 'ຜົນງານຕາມປະເພດທຸລະກິດ': 'Work by business (Lao)', 'ລາຄາຕັດເສື້ອ': 'Prices (Lao)'}
t = sub1(t, 'const EN={', 'const EN={' + json.dumps(EN, ensure_ascii=False)[1:-1] + ', ', f)
wr(f, t)

# ---------- sitemap with pictures, llms.txt, IndexNow key ----------
t = rd('sitemap.xml')
t = sub1(t, 'xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">', 'xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">', 'sitemap')
im = ''.join(f'\n    <image:image><image:loc>{B}/img/t/{x}.webp</image:loc></image:image>' for x, _ in used)
t = re.sub(r'<lastmod>[^<]*', f'<lastmod>{DATE}', t).replace('</urlset>', f'  <url><loc>{B}/portfolio</loc><lastmod>{DATE}</lastmod>{im}\n  </url>\n  <url><loc>{B}/price</loc><lastmod>{DATE}</lastmod></url>\n</urlset>')
wr('sitemap.xml', t)
t = rd('llms.txt')
wr('llms.txt', sub1(t, f'- [English]({B}/en)', f'- [Customer work by type of business (Lao)]({B}/portfolio)\n- [Starting prices and examples (Lao)]({B}/price): polo from {pp:,} kip, T-shirt from {pt:,} kip, embroidery from {pe:,} kip per spot, print from {pd_:,} kip per spot (10–30 pieces, blank shirts S–L)\n- [English]({B}/en)', 'llms'))
wr(f'{KEY}.txt', KEY)
