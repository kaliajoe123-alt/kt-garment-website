# v24: order form with a list of items (one WhatsApp message), sizes per colour, typed sizes, caps, aprons, DTF film fields.
# Run last, after v23.py. Stops if already applied. The form's script is src/v24_form.js.
import io, json, os, re, sys
R = sys.argv[1]
rd = lambda f: io.open(f, encoding='utf-8', newline='').read()
def sub1(t, a, b):
    assert t.count(a) == 1, (t.count(a), a[:90]); return t.replace(a, b)
P = f'{R}/index.html'; t = rd(P)
if 'id="of-list"' in t: sys.exit('v24 already applied')
# ---- form HTML ----
t = sub1(t, '   <fieldset><legend>1. ເສື້ອ</legend>', '   <div id="of-list" hidden></div>\n   <h3 id="of-cur" hidden></h3>\n   <p class="hint" id="of-curh" hidden>ບໍ່ສັ່ງເພີ່ມແລ້ວ? ໃສ່ຂໍ້ມູນຕິດຕໍ່ດ້ານລຸ່ມ ແລ້ວກົດສົ່ງ.</p>\n   <fieldset><legend>ຊະນິດ ແລະ ສີ</legend>')
t = sub1(t, '<label><input type="radio" name="type" value="ຮັບປັກ/ພິມ ໃສ່', '<label><input type="radio" name="type" value="ໝວກ">ໝວກ</label><label><input type="radio" name="type" value="ຜ້າກັນເປື້ອນ">ຜ້າກັນເປື້ອນ</label><label><input type="radio" name="type" value="ຮັບປັກ/ພິມ ໃສ່')
t = sub1(t, '     <label class="f">ແຂນ</label>\n', '     <div id="of-slw"><label class="f">ແຂນ</label>\n')
t = sub1(t, 'value="ແຂນຍາວ">ແຂນຍາວ</label></div>', 'value="ແຂນຍາວ">ແຂນຍາວ</label></div></div>')
t = sub1(t, '   <fieldset><legend>2. ໂລໂກ້</legend>', '   <fieldset class="nx" hidden><div id="of-logo"><b class="shd">ໂລໂກ້</b>')
t = sub1(t, 'value="1">ບໍ່ໃສ່ໂລໂກ້</label></div>\n   </fieldset>', 'value="1">ບໍ່ໃສ່ໂລໂກ້</label></div></div>')
t = sub1(t, '   <fieldset><legend>3. ຈຳນວນ ແລະ ວັນທີ</legend>\n    <div id="of-szs" hidden>', '    <b class="shd">ຈຳນວນ</b>\n    <div id="of-szs" hidden>')
t = sub1(t, '>ກົດ + ຕາມຈຳນວນຂອງແຕ່ລະໄຊສ໌.', '>ພິມຕົວເລກ ຫຼື ກົດ + ຂອງແຕ່ລະໄຊສ໌.')
t = sub1(t, '    <label class="f" for="of-q" id="of-ql">ຈຳນວນ (ໂຕ) *</label>\n    <input type="number" id="of-q" name="q" min="0" inputmode="numeric">',
 '    <div id="of-film" hidden><label class="f" for="of-fs">ຂະໜາດລາຍ (ກວ້າງ × ສູງ, cm)</label><input type="text" id="of-fs" name="fs" placeholder="ເຊັ່ນ: 10 × 8 cm">\n    <div class="g2"><div><label class="f" for="of-fq">ຈຳນວນແຜ່ນ</label><input type="text" id="of-fq" name="fq" inputmode="numeric" autocomplete="off"></div><div><label class="f" for="of-fm">ຫຼື ຄວາມຍາວຟີມ (ແມັດ)</label><input type="text" id="of-fm" name="fm" inputmode="decimal" autocomplete="off"></div></div></div>\n'
 '    <div id="of-qw"><label class="f" for="of-q" id="of-ql">ຈຳນວນ (ໂຕ) *</label>\n    <input type="text" id="of-q" name="q" inputmode="numeric" autocomplete="off"></div>')
a = t.index('    <label class="f" for="of-d">'); b = t.index('   </fieldset>', a); date = t[a:b]
t = t[:a] + '    <label class="f" for="of-ino">ລາຍລະອຽດຂອງລາຍການນີ້</label>\n    <input type="text" id="of-ino" name="ino" placeholder="ເຊັ່ນ: ແບບ, ຂະໜາດລາຍ, ຊື່ທີ່ຢາກປັກ">\n' + t[b:]
t = sub1(t, '   <fieldset><legend>4. ຂໍ້ມູນຕິດຕໍ່</legend>\n', '   <div id="of-addw" hidden><button type="button" class="btn ghost send" id="of-add">+ ເພີ່ມລາຍການອື່ນ</button><button type="button" class="more" id="of-cancel" hidden>ຍົກເລີກລາຍການນີ້</button></div>\n   <fieldset><legend>ວັນທີ ແລະ ຂໍ້ມູນຕິດຕໍ່</legend>\n' + date)
t = sub1(t, '</svg>ສົ່ງທາງ WhatsApp</button>\n  </form>', '</svg>ສົ່ງທາງ WhatsApp<span id="of-sn"></span></button>\n  </form>')
t = sub1(t, '   <pre id="of-pv"></pre>', '   <p class="hint" id="of-long" hidden>ອໍເດີນີ້ຍາວ: ຖ້າຂໍ້ຄວາມໃນ WhatsApp ບໍ່ຄົບ, ກົດ "ຄັດລອກຂໍ້ຄວາມ" ແລ້ວວາງໃສ່ແຊັດ.</p>\n   <pre id="of-pv"></pre>')
t = sub1(t, '<button type="button" class="btn ghost send" id="of-back">ແກ້ໄຂ</button>', '<button type="button" class="btn ghost send" id="of-copy">ຄັດລອກຂໍ້ຄວາມ</button><button type="button" class="btn ghost send" id="of-back">ແກ້ໄຂອໍເດີນີ້</button><button type="button" class="btn ghost send" id="of-again">ເລີ່ມອໍເດີໃໝ່</button>')
# ---- script ----
t = sub1(t, "const open=()=>{f.hidden=false;done.hidden=true;d.showModal", "const open=()=>{if(sent)showDone();else{f.hidden=false;done.hidden=true}d.showModal")
a = t.index('// logo positions, each with its own method'); b = t.index('\n{\nconst EN=', a)
t = t[:a] + rd(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'v24_form.js')) + t[b:]
# ---- style ----
css = '''.of .shd{display:block;font-weight:800;color:light-dark(var(--blue),#8fc3f2);margin:18px 0 6px}
.of #of-cur{margin:20px 0 0;font-size:20px;scroll-margin-top:76px}
.of #of-list{margin:14px 0 0;padding:12px 14px;border:1px solid var(--line);border-radius:14px;background:var(--card);scroll-margin-top:76px}
.of #of-list ol{margin:6px 0 0;padding:0;list-style:none;counter-reset:i}
.of #of-list li{counter-increment:i;display:flex;align-items:center;gap:6px;padding:8px 0;border-top:1px solid var(--line)}
.of #of-list li>div{flex:1;min-width:0}
.of #of-list li>div>b::before{content:counter(i) ". "}
.of #of-list p{margin:2px 0 0;color:var(--mut);font-size:14px;overflow-wrap:anywhere}
.of #of-list p span+span::before{content:" · "}
.of #of-list em{font-style:normal;font-weight:700;font-size:14px;color:light-dark(var(--blue),#8fc3f2)}
.of #of-list button{min-width:44px;min-height:44px;padding:0 10px;border:1px solid var(--line);border-radius:12px;background:var(--bg);color:var(--ink);font:inherit;font-size:14px;font-weight:700;cursor:pointer}
.of #of-addw{margin-top:16px;text-align:center}.of #of-addw .more{margin:6px 0 0}
.of #of-sn:not(:empty){margin-left:4px}.of #of-sn:not(:empty)::before{content:"· "}
.of .ct{display:flex;flex-wrap:wrap;gap:8px;margin-top:8px}
.of .ct button{display:inline-flex;align-items:center;gap:8px;min-height:44px;padding:4px 12px 4px 6px;border:1.5px solid var(--line);border-radius:12px;background:var(--card);color:var(--ink);font:inherit;font-size:14px;cursor:pointer}
.of .ct button[aria-pressed=true]{border-color:var(--blue);background:color-mix(in srgb,var(--blue) 16%,var(--card));font-weight:700}
.of .ct i{width:26px;height:26px;border-radius:50%;border:1px solid rgba(0,0,0,.25)}
.of .ct em{font-style:normal;font-weight:800;color:light-dark(var(--blue),#8fc3f2)}
.of .sz label{display:block;text-align:center;cursor:text;padding:5px 0 3px}
.of .sz button{height:100%;min-height:58px}
.of .sz input[type=text]{width:100%;min-height:30px;padding:0;border:0;border-radius:6px;background:transparent;text-align:center;font-weight:700;font-size:16px;color:light-dark(var(--blue),#8fc3f2)}
.of input:disabled{opacity:.5}
.of #of-done{padding-top:14px}
.of #of-done .send{margin-top:10px}
'''
t = sub1(t, '@media(max-width:520px){.of .szg{', css + '@media(max-width:520px){.of .szg{')
t = sub1(t, '.of .seg label{min-width:0;padding:0 9px;', '.of .seg label{min-width:44px;padding:0 8px;')
# ---- English ----
EN = {'ປ່ຽນຜ້າແລ້ວ, ກະລຸນາເລືອກສີໃໝ່ ແລະ ກວດຈຳນວນຄືນ.': 'Fabric changed, please pick the colours again and check the quantity.', 'ຊະນິດ ແລະ ສີ': 'Type and colour', 'ວັນທີ ແລະ ຂໍ້ມູນຕິດຕໍ່': 'Date and your details', 'ໂລໂກ້': 'Logo', 'ຈຳນວນ': 'Quantity', 'ໝວກ': 'Caps', 'ຜ້າກັນເປື້ອນ': 'Aprons',
 'ບໍ່ສັ່ງເພີ່ມແລ້ວ? ໃສ່ຂໍ້ມູນຕິດຕໍ່ດ້ານລຸ່ມ ແລ້ວກົດສົ່ງ.': 'Nothing more to add? Fill in your details below and send.', 'ພິມຕົວເລກ ຫຼື ກົດ + ຂອງແຕ່ລະໄຊສ໌.': 'Type a number or tap + for each size.',
 'ຂະໜາດລາຍ (ກວ້າງ × ສູງ, cm)': 'Design size (width × height, cm)', 'ເຊັ່ນ: 10 × 8 cm': 'e.g. 10 × 8 cm', 'ຈຳນວນແຜ່ນ': 'Number of prints', 'ຫຼື ຄວາມຍາວຟີມ (ແມັດ)': 'or film length (metres)',
 'ລາຍລະອຽດຂອງລາຍການນີ້': 'Details for this item', 'ເຊັ່ນ: ແບບ, ຂະໜາດລາຍ, ຊື່ທີ່ຢາກປັກ': 'e.g. style, design size, names to embroider', '+ ເພີ່ມລາຍການອື່ນ': '+ Add another item', 'ບັນທຶກລາຍການນີ້': 'Save this item', 'ຍົກເລີກລາຍການນີ້': 'Cancel this item',
 'ອໍເດີນີ້ຍາວ: ຖ້າຂໍ້ຄວາມໃນ WhatsApp ບໍ່ຄົບ, ກົດ "ຄັດລອກຂໍ້ຄວາມ" ແລ້ວວາງໃສ່ແຊັດ.': 'This is a long order: if the WhatsApp message is cut short, press "Copy message" and paste it into the chat.', 'ຄັດລອກຂໍ້ຄວາມ': 'Copy message', 'ຄັດລອກແລ້ວ ✓': 'Copied ✓', 'ແກ້ໄຂອໍເດີນີ້': 'Edit this order', 'ເລີ່ມອໍເດີໃໝ່': 'Start a new order',
 'ລາຍການທີ່ເພີ່ມແລ້ວ': 'Items added', 'ກຳລັງແກ້ໄຂ': 'Editing', 'ລຶບລາຍການ': 'Remove item', 'ດ້ານໜ້າ': 'Front', 'ດ້ານຊ້າຍ': 'Left side', 'ດ້ານຂວາ': 'Right side', 'ດ້ານຫຼັງ': 'Back', 'ໜ້າເອິກ': 'Chest', 'ກະເປົ໋າ': 'Pocket',
 'ກົດແຕ່ລະສີ ແລ້ວໃສ່ໄຊສ໌ຂອງສີນັ້ນ.': 'Tap each colour, then enter its sizes.', 'ຍັງບໍ່ຮູ້ໄຊສ໌ຂອງສີນີ້? ໃສ່ຈຳນວນລວມ (ໂຕ)': 'Sizes for this colour not known yet? Enter the total (pcs)', 'ຈຳນວນ *': 'Quantity *', 'ສີເສື້ອ': 'Shirt colour',
 'ກະລຸນາເລືອກຊະນິດ': 'Please choose a type', 'ກະລຸນາໃສ່ຈຳນວນເປັນຕົວເລກເຕັມ': 'Please enter a whole number', 'ກະລຸນາໃສ່ແມັດເປັນຕົວເລກ': 'Please enter the metres as a number', 'ກະລຸນາໃສ່ຈຳນວນແຜ່ນ ຫຼື ຈຳນວນແມັດ': 'Please enter the number of prints or metres', 'ສີນີ້ຍັງບໍ່ມີຈຳນວນ. ໃສ່ໄຊສ໌, ຈຳນວນ ຫຼື ເອົາສີອອກ': 'This colour has no quantity yet. Enter sizes or a total, or remove the colour'}
a = t.index('const EN={'); b = t.index('};', a); old = json.loads('{' + t[a + 10:b] + '}')
print('already in EN:', [k for k in EN if k in old])
t = sub1(t, 'const EN={', 'const EN={' + json.dumps({k: v for k, v in EN.items() if k not in old}, ensure_ascii=False)[1:-1] + ', ')
t = sub1(t, 'const RX=[', "const RX=[[/^(ແກ້ໄຂ)?ລາຍການທີ (\\d+)$/,m=>(m[1]?'Edit item ':'Item ')+m[2]],[/^(\\d+) ລາຍການ$/,m=>m[1]+' items'],[/^(\\d+) (?:ໃບ|ຜືນ|ແຜ່ນ)$/,m=>m[1]+' pcs'],[/^([\\d.,]+) ແມັດ$/,m=>m[1]+' m'],[/^(ຜູ້ຍິງ|ຜູ້ຊາຍ|ໄຊສ໌ເສື້ອຢືດ) (\\d?X*[SML])$/,m=>({'ຜູ້ຍິງ':'Women','ຜູ້ຊາຍ':'Men'}[m[1]]||'T-shirt')+' '+m[2]],")
t = sub1(t, "!/^(OPTION|PRE)$/.test(n.parentNode.nodeName)", "n.parentNode&&!/^(OPTION|PRE)$/.test(n.parentNode.nodeName)")
io.open(P, 'w', encoding='utf-8', newline='').write(t)
