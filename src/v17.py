# v17: starting prices, "from website" mark in WhatsApp texts, Vercel Web Analytics.
# Run on the built files (after v15.py / v16*.py). Safe to run twice: it stops if v17 is already in.
import io, json, re, sys
from urllib.parse import quote
R = sys.argv[1]
rd = lambda f: io.open(f'{R}/{f}', encoding='utf-8', newline='').read()
def wr(f, t): io.open(f'{R}/{f}', 'w', encoding='utf-8', newline='').write(t)
def sub1(t, a, b, f):
    assert t.count(a) == 1, (f, t.count(a), a[:60]); return t.replace(a, b)

if 'id="price"' in rd('index.html'): sys.exit('v17 already applied')

# Source: KT price lists for customers, 13/14-11-2026 (Joe). Row 10-30 pieces, cheapest fabric shown on the site.
ALL = ('ບໍ່ມີຂັ້ນຕ່ຳ. ລາຄານີ້ແມ່ນຕອນສັ່ງ 10–30 ໂຕ: ສັ່ງຫຼາຍກວ່ານີ້ ລາຄາຕໍ່ໂຕຖືກລົງ, ສັ່ງ 1–9 ໂຕ ລາຄາຕໍ່ໂຕສູງກວ່າ.')
NOTE = ('ລາຄາເສື້ອແມ່ນເສື້ອເປົ່າ ໄຊສ໌ S–L, ຍັງບໍ່ລວມຄ່າປັກ ຫຼື ພິມ. ໄຊສ໌ໃຫຍ່ບວກເພີ່ມ. '
        'ຄ່າອອກແບບ ຫຼື ຕີລາຍປັກ ເລີ່ມຕົ້ນ 150.000 ກີບ/ລາຍ. ລາຄາຈິງຂຶ້ນກັບຜ້າ, ລາຍ ແລະ ຈຳນວນ.')
NOTE_D = ('ລາຄານີ້ແມ່ນຄ່າປັກ ຫຼື ພິມຕໍ່ຈຸດ ຍັງບໍ່ລວມຄ່າເສື້ອ. ຄ່າອອກແບບ ຫຼື ຕີລາຍປັກ ເລີ່ມຕົ້ນ 150.000 ກີບ/ລາຍ. ລາຄາຈິງຂຶ້ນກັບຂະໜາດລາຍ ແລະ ຈຳນວນ.')
C = {
 'tee':  ('ເສື້ອຍືດ', '63.000', 'ກີບ/ໂຕ', 'ຜ້າ TC, ເສື້ອເປົ່າ'),
 'polo': ('ເສື້ອໂປໂລ', '109.000', 'ກີບ/ໂຕ', 'ຜ້າ Polyester, ເສື້ອເປົ່າ'),
 'emb':  ('ປັກໂລໂກ້', '20.000', 'ກີບ/ຈຸດ', 'ໜ້າເອິກ ຫຼື ແຂນ ບໍ່ເກີນ 10 cm'),
 'dtf':  ('ສະກີນ / DTF', '5.000', 'ກີບ/ຈຸດ', 'ໂລໂກ້ນ້ອຍ 5 × 5 cm'),
}
EN = {
 'ລາຄາເລີ່ມຕົ້ນ': 'Starting prices', 'ເລີ່ມຕົ້ນ': 'From', 'ກີບ/ໂຕ': 'kip each', 'ກີບ/ຈຸດ': 'kip per spot',
 'ເສື້ອໂປໂລ': 'Polo shirt', 'ເສື້ອຍືດ': 'T-shirt', 'ປັກໂລໂກ້': 'Logo embroidery', 'ສະກີນ / DTF': 'Screen / DTF print',
 C['tee'][3]: 'TC fabric, blank shirt', C['polo'][3]: 'Polyester fabric, blank shirt',
 C['emb'][3]: 'Chest or sleeve, up to 10 cm', C['dtf'][3]: 'Small logo, 5 × 5 cm',
 ALL: 'No minimum order. These prices are for 10–30 pieces: larger orders cost less per piece, 1–9 pieces cost more per piece.',
 NOTE: 'Shirt prices are for blank shirts in sizes S–L, without embroidery or print. Larger sizes cost more. Design or embroidery file setup starts at 150,000 kip per design. The final price depends on fabric, artwork and quantity.',
 'ຂໍໃບສະເໜີລາຄາ': 'Ask for a quotation',
}
LO_MARK, EN_MARK = ' (ຈາກເວັບ)', ' (from website)'
WA = 'https://wa.me/8562054463757?text='
def cards(keys, en=False):
    e = (lambda s: EN[s]) if en else (lambda s: s)
    num = (lambda s: s.replace('.', ',')) if en else (lambda s: s)
    return '<div class="pr">' + ''.join(
        f'<article><h3>{e(C[k][0])}</h3><p class="v"><small>{e("ເລີ່ມຕົ້ນ")}</small> <b>{num(C[k][1])}</b> <span>{e(C[k][2])}</span></p><p>{e(C[k][3])}</p></article>'
        for k in keys) + '</div>'
def band(keys, cls, ask, en=False, lead='lead'):
    e = (lambda s: EN[s]) if en else (lambda s: s)
    return (f'<section class="{cls}" id="price"><div class="wrap"><h2>{e("ລາຄາເລີ່ມຕົ້ນ")}</h2><p class="{lead}">{e(ALL)}</p>{cards(keys, en)}'
            f'<p class="prn">{e(NOTE if {"tee", "polo"} & set(keys) else NOTE_D)}</p><p class="cta"><a class="btn wa" href="{WA}{quote(ask)}" target="_blank" rel="noopener">{e("ຂໍໃບສະເໜີລາຄາ")}</a></p></div></section>')
ASK = 'ສະບາຍດີ KT GARMENT (ຈາກເວັບ), ຂໍໃບສະເໜີລາຄາ'
CSS = ('#price{scroll-margin-top:72px}.pr{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,230px),1fr));gap:14px;margin-top:24px}'
       '.pr article{background:var(--bg);border:1px solid var(--line);border-radius:16px;padding:18px 20px}'
       '.pr .v{margin:8px 0 2px;display:flex;flex-wrap:wrap;align-items:baseline;gap:2px 8px}.pr .v b{font:800 30px/1.2 Montserrat,"Noto Sans Lao",sans-serif}'
       '.pr p{margin:0;color:var(--mut);font-size:15px}.pr .v small,.pr .v span{font-size:15px}.pr .v b{color:var(--ink)}'
       '.prn{color:var(--mut);font-size:15px;max-width:75ch;margin:16px 0 0}')
STAT = ('<script>window.va=window.va||function(){(window.vaq=window.vaq||[]).push(arguments)}</script>'
        '<script defer src="/_vercel/insights/script.js"></script>\n')

# --- service pages
ORDER = {'polo.html': ['polo', 'emb', 'dtf'], 'tshirt.html': ['tee', 'dtf', 'emb'], 'embroidery.html': ['emb'],
         'screen-dtf.html': ['dtf'], 'en.html': ['polo', 'tee', 'emb', 'dtf']}
out = {}
for f, keys in ORDER.items():
    t, en = rd(f), f == 'en.html'
    ask = 'Hello KT GARMENT (from website), please send me a quotation' if en else ASK
    i = t.index('<section class="band end">')
    # keep the alternating band colours: opposite of the band just before the closing one
    prev = re.findall(r'<section class="(band[^"]*)"', t[:i])[-1]
    t = t[:i] + band(keys, 'band' if 'alt' in prev else 'band alt', ask, en) + '\n' + t[i:]
    out[f] = t
for f in ('guide.html', 'index.html'): out[f] = rd(f)

# --- home page
t = out['index.html']
home = band(['tee', 'polo', 'emb', 'dtf'], 'band', ASK)
t = sub1(t, '<section class="band rack" id="styles">', home + '\n\n<section class="band rack" id="styles">', 'index')
t = sub1(t, '/* work gallery */', '/* starting prices (v17) */\n' + CSS + '\n/* work gallery */', 'index')
m = re.search(r'<a href="#order">ວິທີສັ່ງ</a>', t); t = t[:m.start()] + '<a href="#price">ລາຄາ</a>' + t[m.start():]
EN['ລາຄາ'] = 'Prices'
for c in C.values(): EN[c[1]] = c[1].replace('.', ',')
k = t.index('const EN={') + len('const EN=')
d, n = json.JSONDecoder().raw_decode(t[k:])
new = {a: b for a, b in EN.items() if a not in d}
t = t[:k + 1] + json.dumps(new, ensure_ascii=False)[1:-1] + ', ' + t[k + 1:]
t = sub1(t, "'ສະບາຍດີ KT GARMENT, ຢາກສັ່ງເຮັດເສື້ອເດີ'", "'ສະບາຍດີ KT GARMENT (ຈາກເວັບ), ຢາກສັ່ງເຮັດເສື້ອເດີ'", 'index')
out['index.html'] = t
print('new translations', len(new), '| kept existing', [a for a in EN if a in d])

# --- WhatsApp links and visitor counter on every page
lo_old, en_old = quote('ສະບາຍດີ KT GARMENT'), quote('Hello KT GARMENT')
for f, t in out.items():
    a = t.count('text=' + lo_old) + t.count('text=' + en_old)
    for old, mark in ((lo_old, LO_MARK), (en_old, EN_MARK)):
        t = re.sub('text=' + re.escape(old) + r'(?!%20%28)', lambda m: 'text=' + old + quote(mark), t)
    left = [x for x in re.findall(r'wa\.me/8562054463757\?text=([^"\']+)', t) if quote('(')[0:3] not in x]
    assert not left, (f, left)
    out[f] = sub1(t, '</head>', STAT + '</head>', f)
    print(f, 'WhatsApp links', a)
g = rd('guide.js')
out['guide.js'] = sub1(g, "'ສະບາຍດີ KT GARMENT, ຢາກໄດ້ເສື້ອຕາມທີ່ໜ້າແນະນຳ:'", "'ສະບາຍດີ KT GARMENT (ຈາກເວັບ), ຢາກໄດ້ເສື້ອຕາມທີ່ໜ້າແນະນຳ:'", 'guide.js')
out['page.css'] = rd('page.css').rstrip('\n') + '\n/* starting prices (v17) */\n' + CSS + '\n'
v = rd('VERSIONS.md').rstrip('\n')
out['VERSIONS.md'] = v + ('\n| v17 | 23/12/2026 | Joe OK. Starting prices (#price) on home, /polo, /tshirt, /embroidery, /screen-dtf and /en, from the customer price lists 13/14-11-2026 (row 10–30 pieces); '
  '"(ຈາກເວັບ)" in every WhatsApp text so web customers can be counted; Vercel Web Analytics. **Added on the built files by src/v17.py: after rebuilding with v15.py / v16*.py run `python src/v17.py .` again, or prices, mark and counter disappear.** |\n')
for f, t in out.items(): wr(f, t)
print('written', len(out))
