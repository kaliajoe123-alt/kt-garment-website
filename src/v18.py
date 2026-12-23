# v18: search keywords (titles, descriptions, headline, questions). Run last, after v15.py / v16*.py / v17.py. Safe to run twice.
import io, json, re, sys
from html import escape
R = sys.argv[1]
rd = lambda f: io.open(f'{R}/{f}', encoding='utf-8', newline='').read()
def wr(f, t): io.open(f'{R}/{f}', 'w', encoding='utf-8', newline='').write(t)
def sub1(t, a, b, f):
    assert t.count(a) == 1, (f, t.count(a), a[:70]); return t.replace(a, b)
if 'id="faq"' in rd('index.html'): sys.exit('v18 already applied')
TEL = 'ໂທ/WhatsApp 020 5446 3757.'
HEAD = {  # page: (title, description)
 'index.html': ('ໂຮງງານຕັດຫຍິບເສື້ອຢູນິຟອມ ໂປໂລ ປັກ ສະກີນ ວຽງຈັນ ລາວ | KT GARMENT',
   'ໂຮງງານຕັດຫຍິບເສື້ອ ໃນວຽງຈັນ ລາວ: ຮັບຕັດເສື້ອຢູນິຟອມ, ຊຸດຟອມພະນັກງານ, ໂປໂລ, ເສື້ອຢືດ, ປັກໂລໂກ້, ສະກີນ ແລະ DTF. ບໍ່ມີຂັ້ນຕ່ຳ. ' + TEL),
 'polo.html': ('ຮັບຕັດເສື້ອໂປໂລ ເສື້ອຟອມພະນັກງານ ປັກໂລໂກ້ ວຽງຈັນ | KT GARMENT',
   'ໂຮງງານຮັບຕັດເສື້ອໂປໂລ, ເສື້ອຟອມ ແລະ ຊຸດພະນັກງານ (ຍູນິຟອມ) ໃນວຽງຈັນ ຫຼາຍກວ່າ 40 ສີ. ປັກ ຫຼື ສະກີນໂລໂກ້, ບໍ່ມີຂັ້ນຕ່ຳ. ' + TEL),
 'tshirt.html': ('ຮັບເຮັດເສື້ອທີມ ເສື້ອຢືດ ເສື້ອຮຸ່ນ ພິມລາຍ ວຽງຈັນ | KT GARMENT',
   'ຮັບເຮັດເສື້ອຢືດ (ເສື້ອຍືດ), ເສື້ອທີມ, ເສື້ອຮຸ່ນ ແລະ ເສື້ອກິດຈະກຳ ໃນວຽງຈັນ ພ້ອມພິມລາຍ, ຊື່ ແລະ ເບີ. ຫຼາຍກວ່າ 40 ສີ, ບໍ່ມີຂັ້ນຕ່ຳ. ' + TEL),
 'embroidery.html': ('ຮັບປັກໂລໂກ້ ປັກເສື້ອ ປັກໝວກ ວຽງຈັນ ບໍ່ມີຂັ້ນຕ່ຳ | KT GARMENT',
   'ໂຮງງານຮັບປັກໂລໂກ້ ໃນວຽງຈັນ: ປັກເສື້ອ, ປັກຊື່, ປັກອາມ, ປັກໝວກ, ກະເປົາ ແລະ ຜ້າກັນເປື້ອນ. ເອົາເສື້ອມາເອງກໍໄດ້, ໂຕດຽວກໍຮັບ. ' + TEL),
 'screen-dtf.html': ('ຮັບສະກີນເສື້ອ ພິມເສື້ອ ພິມຟີມ DTF ວຽງຈັນ | KT GARMENT',
   'ຮັບສະກີນເສື້ອ (ສະກຣີນເສື້ອ), ພິມເສື້ອ ແລະ ພິມຟີມ DTF ສີເຕັມ ໃນວຽງຈັນ. ເອົາເສື້ອມາເອງກໍໄດ້, ບໍ່ມີຂັ້ນຕ່ຳ. ' + TEL),
 'en.html': ('Garment Factory in Vientiane, Laos: Uniforms, Polo Shirts, Embroidery | KT GARMENT',
   'KT GARMENT is a garment factory in Vientiane, Laos. Custom uniforms, polo shirts and T-shirts with logo embroidery, screen and DTF printing. No minimum order. Call or WhatsApp +856 20 5446 3757.'),
}
MINQ = '<h3>ສັ່ງໜ້ອຍສຸດຈັກໂຕ?</h3><p>ບໍ່ມີຂັ້ນຕ່ຳ. ໂຕດຽວກໍຮັບ.</p>'
qa = lambda q, a: f'<div><h3>{q}</h3><p>{a}</p></div>'
PRICE = 'ຕອນສັ່ງ 10–30 ໂຕ. <a href="#price">ເບິ່ງລາຄາ</a>'
LEAD = {
 'polo.html': ('ໂຮງງານ KT ຕັດຫຍິບເສື້ອໂປໂລ ແລະ ເສື້ອຢູນິຟອມພະນັກງານ ຕາມແບບຂອງອົງກອນ.', 'ໂຮງງານ KT ຮັບຕັດເສື້ອໂປໂລ, ເສື້ອຟອມ ແລະ ຊຸດພະນັກງານ ຕາມແບບຂອງອົງກອນ.'),
 'tshirt.html': ('ສຳລັບທີມ, ງານກິດຈະກຳ, ຮ້ານຄ້າ ແລະ ບໍລິສັດ.', 'ສຳລັບເສື້ອທີມ, ເສື້ອຮຸ່ນ, ງານກິດຈະກຳ, ຮ້ານຄ້າ ແລະ ບໍລິສັດ.'),
 'screen-dtf.html': ('ພິມລາຍສີເຕັມໃສ່ເສື້ອ ຊັດ ຕິດແໜ້ນ', 'ຮັບພິມເສື້ອ ແລະ ສະກີນເສື້ອ ລາຍສີເຕັມ ຊັດ ຕິດແໜ້ນ'),
}
ASKED = {
 'polo.html': [qa('ຮັບຕັດເສື້ອຟອມພະນັກງານ ໜ້ອຍສຸດຈັກໂຕ?', 'ບໍ່ມີຂັ້ນຕ່ຳ. ໂຕດຽວກໍຮັບ.'),
   qa('ຕັດເສື້ອໂປໂລ ລາຄາເທົ່າໃດ?', 'ເສື້ອເປົ່າຜ້າ Polyester ເລີ່ມຕົ້ນ 109.000 ກີບ/ໂຕ ' + PRICE)],
 'tshirt.html': [qa('ສັ່ງເຮັດເສື້ອທີມ ຫຼື ເສື້ອຮຸ່ນ ໜ້ອຍສຸດຈັກໂຕ?', 'ບໍ່ມີຂັ້ນຕ່ຳ. ໂຕດຽວກໍຮັບ.'),
   qa('ເຮັດເສື້ອທີມ ລາຄາເທົ່າໃດ?', 'ເສື້ອຢືດເປົ່າຜ້າ TC ເລີ່ມຕົ້ນ 63.000 ກີບ/ໂຕ ' + PRICE)],
 'embroidery.html': [qa('ປັກໂລໂກ້ ລາຄາເທົ່າໃດ?', 'ໜ້າເອິກ ຫຼື ແຂນ ບໍ່ເກີນ 10 cm ເລີ່ມຕົ້ນ 20.000 ກີບ/ຈຸດ ' + PRICE)],
 'screen-dtf.html': [qa('ຮັບສະກີນເສື້ອ ໜ້ອຍສຸດຈັກໂຕ?', 'ບໍ່ມີຂັ້ນຕ່ຳ. ໂຕດຽວກໍຮັບ.'),
   qa('ພິມເສື້ອ ລາຄາເທົ່າໃດ?', 'ໂລໂກ້ນ້ອຍ 5 × 5 cm ເລີ່ມຕົ້ນ 5.000 ກີບ/ຈຸດ ' + PRICE)],
}
nw = lambda s: re.sub(r'>[^<]+<', lambda m: m[0].replace('ໂລໂກ້', '<span class="n">ໂລໂກ້</span>'), s)
out = {}
for f, (ti, de) in HEAD.items():
    t = rd(f)
    for rx, v in ((r'<title>[^<]*</title>', f'<title>{escape(ti)}</title>'), (r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{escape(de)}">'),
                  (r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{escape(ti)}">'), (r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{escape(de)}">')):
        t, n = re.subn(rx, lambda m: v, t); assert n == 1, (f, rx, n)
    if f in LEAD: t = sub1(t, *LEAD[f], f)
    if f in ASKED:
        new = nw(''.join(ASKED[f]))
        t = sub1(t, f'<div class="faq"><div>{MINQ}</div>', '<div class="faq">' + new, f) if MINQ in t else sub1(t, '<div class="faq">', '<div class="faq">' + new, f)
    out[f] = t

# --- home: headline, lead, common questions, English texts
t = out['index.html']
H = ('ເສື້ອຢູນິຟອມ ສັ່ງຜະລິດ ຕາມແບບຂອງທ່ານ', 'ໂຮງງານຕັດຫຍິບ ເສື້ອຢູນິຟອມ ຕາມແບບຂອງທ່ານ')
t = sub1(t, f'<h1>{H[0]}</h1>', f'<h1>{H[1]}</h1>', 'h1')
F = ('ຕັດ ຫຍິບ ປັກ ແລະ ພິມ ໂດຍທີມງານ KT ເອງ ຈຶ່ງຄຸມຄຸນນະພາບ ແລະ ເວລາສົ່ງໄດ້.', 'ຕັດ ຫຍິບ ປັກ ແລະ ພິມ ໂດຍທີມງານ KT ເອງ ຈຶ່ງຄຸມຄຸນນະພາບ ແລະ ເວລາໄດ້.')
assert t.count(F[0]) == 2; t = t.replace(*F)
Q = [('ໂຮງງານ KT ຮັບຕັດເສື້ອຫຍັງແດ່?', 'ຮັບຕັດເສື້ອຢູນິຟອມ, ຊຸດຟອມພະນັກງານ, ເສື້ອໂປໂລ, ເສື້ອຢືດ, ເສື້ອທີມ ແລະ ເສື້ອຮຸ່ນ ພ້ອມປັກ ຫຼື ສະກີນໂລໂກ້.',
      'What does the KT factory make?', 'Uniforms, staff shirts, polo shirts, T-shirts, team shirts and class shirts, with embroidered or printed logos.'),
     ('ສັ່ງຕັດເສື້ອ ໜ້ອຍສຸດຈັກໂຕ?', 'ບໍ່ມີຂັ້ນຕ່ຳ. ໂຕດຽວກໍຮັບ, ສັ່ງຫຼາຍ ລາຄາຕໍ່ໂຕຖືກລົງ.', 'What is the minimum order?', 'There is no minimum. We accept a single piece, and larger orders cost less per piece.'),
     ('ສັ່ງເຮັດເສື້ອ ໃຊ້ເວລາຈັກມື້?', 'ງານປັກ ແລະ ສະກີນເສື້ອ 3–10 ມື້, ໂປໂລຕັດຫຍິບໃໝ່ 14–21 ມື້.', 'How long does an order take?', 'Embroidery and printing take 3–10 days, newly sewn polo shirts 14–21 days.'),
     ('ເອົາເສື້ອມາປັກ ຫຼື ພິມເອງໄດ້ບໍ?', 'ໄດ້. ເອົາເສື້ອ, ໝວກ ຫຼື ກະເປົາ ມາທີ່ໂຮງງານບ້ານໂພນເຄັງ.', 'Can I bring my own shirts for embroidery or printing?', 'Yes. Bring your shirts, caps or bags to the factory in Ban Phonkheng.')]
T = 'ຄຳຖາມທີ່ຖາມເລື້ອຍ'
sec = f'<section class="band" id="faq"><div class="wrap"><h2>{T}</h2><div class="faqg">' + ''.join(qa(a, b) for a, b, _, _ in Q) + '</div></div></section>\n\n'
t = sub1(t, '<section class="band contact" id="contact">', sec + '<section class="band contact" id="contact">', 'faq')
t = sub1(t, '/* work gallery */', '/* common questions (v18) */\n.faqg{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,420px),1fr));gap:24px 48px;margin-top:24px}.faqg h3{font-size:19px;margin:0 0 6px}.faqg p{margin:0;color:var(--mut)}\n/* work gallery */', 'css')
k = t.index('const EN={') + len('const EN='); d, n = json.JSONDecoder().raw_decode(t[k:])
new = {H[1]: 'Garment factory for custom uniforms, made to your design', T: 'Common questions'}
for a, b, c, e in Q: new[a] = c; new[b] = e
new = {a: b for a, b in new.items() if a not in d}
t = t[:k + 1] + json.dumps(new, ensure_ascii=False)[1:-1] + ', ' + t[k + 1:]
t = sub1(t, "const KEEP=['ເສື້ອ|ຍືດ'", "const KEEP=['ເສື້ອ|ຢູ|ນິ|ຟອມ','ເສື້ອ|ຢືດ','ເສື້ອ|ຍືດ'", 'keep')
out['index.html'] = t
v = rd('VERSIONS.md').rstrip('\n')
out['VERSIONS.md'] = v + '\n| v18 | 2026-12-23 | Search keywords (Joe): new Google titles and descriptions, home headline "ໂຮງງານຕັດຫຍິບ ເສື້ອຢູນິຟອມ", 4 common questions on home, price and minimum-order questions on the service pages. **After a rebuild run `python src/v18.py .` last, after v17.** |\n'
for f, x in out.items(): wr(f, x)
print('written', len(out), 'new EN', len(new))
