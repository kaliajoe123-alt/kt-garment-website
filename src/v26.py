# v26: customer reviews on the home page, right after the gallery (#work).
# Joe confirmed on 28/12/2026 that the customers and the people in the photo agree.
# Joe: do not use the video (or stills from it).
# Quotes are word for word from the chats Joe sent on 28/12/2026. No names, no stars, no Review
# markup (Google does not accept a business's own reviews of itself as rating data).
# Usage: python3 src/v26.py <site folder> ; run last, after v25.py.
import io, json, os, re, sys
from PIL import Image
R = sys.argv[1]; H = '/mnt/project-files/website/reviews-draft'  # original pictures stay out of the public repo
t = io.open(f'{R}/index.html', encoding='utf-8', newline='').read()
if 'id="reviews"' in t: sys.exit('v26 already applied')
def pic(src, box, name):
    im = Image.open(f'{H}/{src}').convert('RGB').crop(box); im.thumbnail((900, 900)); im.save(f'{R}/img/t/{name}.webp', quality=80); return im.size
a = pic('photo_polo_blue_white.png', (60, 490, 1600, 1568), 'rv_polo')
Q = [('ເສື້ອໄດ້ຮັບແລ້ວ ງາມແລະຄຸນນະພາບດີຫລາຍ ໄວ້ມື້ຫນ້າສັ່ງນຳໃຫມ່ເດີ', 'I have received the shirts. Beautiful and very good quality. I will order from you again.'),
     ('ໂດຍຂອບໃຈ ເສື້ອງາມຫຼາຍ👍🏻', 'Thank you, the shirts are very beautiful 👍🏻')]
UI = [('ລູກຄ້າເວົ້າແນວໃດ', 'What customers say'), ('ຂໍ້ຄວາມຈາກລູກຄ້າທາງ WhatsApp', 'Customer message on WhatsApp'),
      ('ໂປໂລຕັດຕໍ່ສີ ຂາວ ແລະ ນ້ຳເງິນ', 'Colour-block polo, white and blue')]
fig = lambda n, s, c: f'<figure><img src="img/t/{n}.webp" alt="{c}" width="{s[0]}" height="{s[1]}" loading="lazy"><figcaption>{c}</figcaption></figure>'
sec = (f'<section class="band" id="reviews"><div class="wrap"><h2>{UI[0][0]}</h2><div class="rv">'
       + ''.join(f'<blockquote><p>{q}</p><cite>{UI[1][0]}</cite></blockquote>' for q, _ in Q)
       + fig('rv_polo', a, UI[2][0]) + '</div></div></section>\n\n')
k = '<section class="band svc" id="services">'
assert t.count(k) == 1; t = t.replace(k, sec + k)
css = '''.rv{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px;margin-top:24px}.rv blockquote{margin:0;padding:24px;border-radius:16px;background:var(--card);display:flex;flex-direction:column;justify-content:center;gap:12px}.rv blockquote p{margin:0;font-size:20px;font-weight:700;line-height:1.6}.rv cite{font-style:normal;color:var(--mut);font-size:15px}.rv figure{margin:0;grid-column:1;grid-row:1/3}.rv img{width:100%;height:auto;aspect-ratio:10/7;object-fit:cover;border-radius:16px}.rv figcaption{margin-top:8px;font-size:15px}@media(max-width:600px){.rv{grid-template-columns:minmax(0,1fr)}.rv figure{grid-column:auto;grid-row:auto}}
'''
t = t.replace('</style>', css + '</style>', 1)
i = re.search(r'const EN\s*=\s*\{', t).end()
t = t[:i] + '\n' + ''.join(f'{json.dumps(x, ensure_ascii=False)}:{json.dumps(y, ensure_ascii=False)},\n' for x, y in Q + UI) + t[i:]
io.open(f'{R}/index.html', 'w', encoding='utf-8', newline='').write(t)
