# v25: answers (AEO) and citable facts (GEO). Run last, after v24.py. Stops if already applied.
#  - FAQPage data on every page, built from the questions people can SEE there (never edit it by hand)
#  - new short questions on /guide and /portfolio, first-line answers that make sense on their own
#  - "KT facts" table on the home page and /en, fuller llms.txt
#  - web fonts no longer hold back the first paint; name for the WhatsApp icon link
# Only facts already on the site. No reviews are written here: they must come from real customers.
import io, json, re, sys
from html import unescape
R = sys.argv[1]
rd = lambda f: io.open(f'{R}/{f}', encoding='utf-8', newline='').read()
def wr(f, t): io.open(f'{R}/{f}', 'w', encoding='utf-8', newline='').write(t)
def sub1(t, a, b, f):
    assert t.count(a) == 1, (f, t.count(a), a[:80]); return t.replace(a, b)
if 'FAQPage' in rd('index.html'): sys.exit('v25 already applied')
B = 'https://ktgarment.com'
PAGES = 'index uniform polo tshirt embroidery screen-dtf portfolio price guide en'.split()
qa = lambda q, a: f'<div><h3>{q}</h3><p>{a}</p></div>'
faq = lambda alt, h, items: f'<section class="band{" alt" if alt else ""}" id="faq"><div class="wrap"><h2>{h}</h2><div class="faq">{"".join(qa(*i) for i in items)}</div></div></section>\n'
T = {p: rd(p + '.html') for p in PAGES}
END = '<section class="band end">'

# ---------- questions ----------
GUIDE = [
 ('ເສື້ອຢູນິຟອມ ໃຊ້ຜ້າຫຍັງດີ?', 'ຢູນິຟອມຫ້ອງການ ແນະນຳໂປໂລຜ້າ Cotton Poly: ໜ້າຜ້າລຽບ ລະບາຍອາກາດ ແລະ ງາມທັງປັກ ແລະ ສະກີນ. ງົບປະຢັດ ເລືອກ Polyester.'),
 ('ເສື້ອທີມ ໃຊ້ຜ້າຫຍັງດີ?', 'ເສື້ອທີມ ແລະ ງານກິດຈະກຳ ແນະນຳເສື້ອຢືດ Semi-Comb 32: ຄອດຕ້ອນ 100% ໃສ່ສະບາຍ ແລະ ມີສີໃຫ້ເລືອກຫຼາຍ. ຖ້າຊັກເລື້ອຍ ເລືອກ TC ທີ່ທົນ ແລະ ແຫ້ງໄວ.'),
 ('ປັກ ກັບ ສະກີນ/DTF ຕ່າງກັນແນວໃດ?', 'ປັກ ແມ່ນໃຊ້ດ້າຍ ມີມິຕິ ແລະ ທົນທານ, ເໝາະໂລໂກ້ນ້ອຍເທິງໂປໂລ. ສະກີນ/DTF ແມ່ນພິມສີເຕັມ, ເໝາະລາຍໃຫຍ່, ສີໄລ່ລະດັບ ແລະ ເສື້ອຢືດ.'),
 ('Semi-Comb 32 ກັບ Comb 32 ຕ່າງກັນແນວໃດ?', 'ທັງສອງເປັນຄອດຕ້ອນ 100%. Comb 32 ຜ່ານການຫວີເອົາເສັ້ນໃຍສັ້ນອອກ ຈຶ່ງນຸ້ມ ແລະ ລຽບກວ່າ. Semi-Comb 32 ມີສີໃຫ້ເລືອກຫຼາຍກວ່າ.'),
 ('ໂລໂກ້ໃສ່ບ່ອນໃດດີ?', 'ໜ້າເອິກຊ້າຍ ນິຍົມທີ່ສຸດສຳລັບໂລໂກ້ອົງກອນ. ແຂນໃສ່ທຸງ ຫຼື ໂລໂກ້ນ້ອຍ, ຫຼັງໃສ່ຊື່ອົງກອນ ຫຼື ລາຍໃຫຍ່.'),
 ('ເສື້ອໂປໂລ ມີໄຊສ໌ໃດແດ່?', 'ໂປໂລ ຍິງ XXS–9XL ແລະ ຊາຍ XS–9XL. ເສື້ອຢືດໃຊ້ໄຊສ໌ດຽວກັນ ບໍ່ແຍກຍິງ/ຊາຍ.'),
]
T['guide'] = sub1(T['guide'], END, faq(0, 'ຄຳຖາມທີ່ຖາມເລື້ອຍ', GUIDE) + END, 'guide')
WORK = [
 ('KT GARMENT ເຄີຍເຮັດເສື້ອໃຫ້ໃຜແດ່?', 'ມີທັງທະນາຄານ, ໂຮງຮຽນ, ຄາເຟ່, ໂຮງແຮມ, ບໍລິສັດ ແລະ ອົງການ ເຊັ່ນ Lao Skyway, ANOUSITH EXPRESS, ທະນາຄານຮ່ວມພັດທະນາ (JDB) ແລະ ທະນາຄານພັດທະນາລາວ (LDB).'),
 ('ຢາກໄດ້ແບບຄືໃນຮູບ ຕ້ອງເຮັດແນວໃດ?', 'ຖ່າຍໜ້າຈໍຮູບທີ່ມັກ ແລ້ວສົ່ງມາທາງ WhatsApp 020 5446 3757 ພ້ອມໂລໂກ້ ແລະ ຈຳນວນ. ເຮົາເຮັດ Mockup ໃຫ້ເບິ່ງກ່ອນຜະລິດ.'),
]
T['portfolio'] = sub1(T['portfolio'], END, faq(1, 'ຄຳຖາມກ່ຽວກັບຜົນງານ', WORK) + END, 'portfolio')
# the old question asked about cost but the answer never gave one
T['price'] = sub1(T['price'], 'ເຮັດ Mockup ເສຍເງິນບໍ?', 'ໄດ້ເບິ່ງແບບກ່ອນຜະລິດບໍ?', 'price')
T['price'] = sub1(T['price'], '<p>ເຮົາເຮັດ Mockup ໃຫ້ເບິ່ງກ່ອນຜະລິດ.</p>', '<p>ໄດ້. ເຮົາເຮັດ Mockup ໃຫ້ເບິ່ງ ແລະ ແກ້ຈົນພໍໃຈ ກ່ອນຜະລິດ.</p>', 'price')

T['price'] = sub1(T['price'], 'ລາຄາຕໍ່ໂຕສູງກວ່າລາຄາຂ້າງເທິງ', 'ລາຄາຕໍ່ໂຕສູງກວ່າຕອນສັ່ງ 10–30 ໂຕ', 'price')

# ---------- facts ----------
FACTS = [
 ('ເຮັດຫຍັງ', 'ຕັດຫຍິບເສື້ອໂປໂລ, ເສື້ອຢືດ ແລະ ເສື້ອຢູນິຟອມ; ຮັບປັກ, ສະກີນ ແລະ ພິມ DTF'),
 ('ສັ່ງໜ້ອຍສຸດ', 'ບໍ່ມີຂັ້ນຕ່ຳ, ໂຕດຽວກໍຮັບ'),
 ('ເວລາຜະລິດ', 'ປັກ ແລະ ສະກີນ 3–10 ມື້; ໂປໂລຕັດຫຍິບໃໝ່ 14–21 ມື້'),
 ('ລາຄາເລີ່ມຕົ້ນ', 'ໂປໂລ 109.000 ກີບ/ໂຕ, ເສື້ອຢືດ 63.000 ກີບ/ໂຕ, ປັກ 20.000 ກີບ/ຈຸດ, ສະກີນ/DTF 5.000 ກີບ/ຈຸດ (ຕອນສັ່ງ 10–30 ໂຕ, ເສື້ອເປົ່າ S–L)'),
 ('ສີ ແລະ ໄຊສ໌', 'ຫຼາຍກວ່າ 40 ສີ; ໂປໂລ ຍິງ XXS–9XL, ຊາຍ XS–9XL'),
 ('ຕັ້ງແຕ່', 'ຈົດທະບຽນວິສາຫະກິດ ເດືອນ 10/2024'),
]
FACTS_EN = [
 ('What we do', 'Sew polo shirts, T-shirts and staff uniforms; logo embroidery, screen and DTF printing'),
 ('Minimum order', 'None, a single piece is accepted'),
 ('Production time', 'Embroidery and printing 3–10 days; newly sewn polo shirts 14–21 days'),
 ('Starting prices', 'Polo 109,000 kip, T-shirt 63,000 kip, embroidery 20,000 kip per spot, screen/DTF print 5,000 kip per spot (for 10–30 pieces, blank shirts S–L)'),
 ('Colours and sizes', 'More than 40 colours; polo women XXS–9XL, men XS–9XL'),
 ('Since', 'Registered as an enterprise in October 2024'),
 ('Opening hours', 'Monday–Friday 8:00–17:30, Saturday 8:00–16:00, closed on Sunday'),
]
dl = lambda rows: '<dl class="kf">' + ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in rows) + '</dl>'
CSS = '.kf{margin:22px 0 0;border-top:1px solid var(--line)}.kf div{display:grid;grid-template-columns:minmax(0,220px) minmax(0,1fr);gap:4px 24px;padding:12px 0;border-bottom:1px solid var(--line)}.kf dt{font-weight:700}.kf dd{margin:0}@media(max-width:600px){.kf div{grid-template-columns:minmax(0,1fr)}}'
h = T['index']
m = re.search(r'<section class="band[^"]*" id="faq"><div class="wrap">.*?</div></section>', h, re.S); s = m.group(0)
h = h.replace(s, s[:-len('</div></section>')] + '<h2 class="kfh">ຂໍ້ມູນ KT GARMENT ໂດຍຫຍໍ້</h2>' + dl(FACTS) + '</div></section>')
h = h.replace('</style>', CSS + '.kfh{margin-top:48px}\n</style>', 1)
# English texts for the language switch
en = [('ຂໍ້ມູນ KT GARMENT ໂດຍຫຍໍ້', 'KT GARMENT at a glance')] + [x for a, b in zip(FACTS, FACTS_EN) for x in zip(a, b)]
i = re.search(r'const EN\s*=\s*\{', h).end()
have = lambda k: json.dumps(k, ensure_ascii=False) + ':' in h
h = h[:i] + '\n' + ''.join(f'{json.dumps(k, ensure_ascii=False)}:{json.dumps(v, ensure_ascii=False)},\n' for k, v in en if not have(k)) + h[i:]
h = re.sub(r'(<header class="nav">.*?<a class="btn wa")', r'\1 aria-label="WhatsApp"', h, count=1, flags=re.S)
T['index'] = h
T['en'] = sub1(T['en'], END, f'<section class="band" id="facts"><div class="wrap"><h2>KT GARMENT at a glance</h2>{dl(FACTS_EN)}</div></section>\n' + END, 'en')
wr('page.css', rd('page.css').rstrip('\n') + '\n/* v25 */\n' + CSS + '\n')

# ---------- fonts load without blocking, FAQPage from the visible questions ----------
clean = lambda x: re.sub(r'\s+', ' ', unescape(re.sub(r'<[^>]+>', '', x)).replace('\u2060', '')).strip()
LD = re.compile(r'(<script type="application/ld\+json">\s*)(\{.*?\})(\s*</script>)', re.S)
ALL = {}
for p, t in T.items():
    f = re.search(r'<link href="(https://fonts\.googleapis\.com/css2[^"]*)" rel="stylesheet">', t)
    t = t.replace(f.group(0), f'<link rel="preload" as="style" href="{f.group(1)}"><link href="{f.group(1)}" rel="stylesheet" media="print" onload="this.media=\'all\'"><noscript>{f.group(0)}</noscript>')
    pairs = [(clean(a), clean(b)) for a, b in re.findall(r'<div><h3>([^<]*\?)</h3><p>(.*?)</p></div>', t, re.S)]
    assert pairs, p
    ALL[p] = pairs
    g = LD.search(t); d = json.loads(g.group(2))
    url = f'{B}/' if p == 'index' else f'{B}/{p}'
    d['@graph'].append({'@type': 'FAQPage', '@id': url + '#faq', 'url': url, 'inLanguage': 'en' if p == 'en' else 'lo',
        'about': {'@id': f'{B}/#business'},
        'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in pairs]})
    t = t[:g.start(2)] + json.dumps(d, ensure_ascii=False).replace('</', '<\\/') + t[g.end(2):]
    T[p] = t
for p, t in T.items(): wr(p + '.html', t)

# ---------- llms.txt ----------
l = rd('llms.txt')
l = sub1(l, '- Colours: more than 40\n', '''- Colours: more than 40
- Sizes: polo women XXS–9XL, men XS–9XL
- Opening hours: Monday–Friday 8:00–17:30, Saturday 8:00–16:00, closed on Sunday
- Registered as an enterprise in October 2024
- Customers bring their own shirts too: embroidery and printing on customer items is accepted
- Customers include Lao Skyway, ANOUSITH EXPRESS, Joint Development Bank (JDB) and Lao Development Bank (LDB)
''', 'llms')
if '/guide)' not in l: l = sub1(l, '- [English]', f'- [How to choose shirt, fabric and logo method (Lao)]({B}/guide)\n- [English]', 'llms')
l = l.rstrip('\n') + '\n\n## Questions and answers\n'
seen = set()
for p in ('en', 'index', 'guide', 'price', 'portfolio'):
    for q, a in ALL[p]:
        if q not in seen: seen.add(q); l += f'- {q} {a}\n'
wr('llms.txt', l)
print({p: len(v) for p, v in ALL.items()}, len(seen))
