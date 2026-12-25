# KT GARMENT website – versions

| Version | Date | What changed |
|---|---|---|
| v1 | 2026-12-10 | First site: hero, client logos, work gallery, services, colour-block polos, 14 blank colours, fabrics, factory, 4 order steps, size chart, contact |
| v2 | 2026-12-15 | Content and photo fixes |
| v3 | 2026-12-20 | Order form that sends to WhatsApp, yellow "ສັ່ງເສື້ອ" button, ticker band, SEO title/description/OG/LocalBusiness data |
| v4 | 2026-12-20 | Lao/English switch (button in header, `?lang=en` link), Home-screen icon + manifest, VERSIONS.md |
| v5 | 2026-12-22 | Fabrics = name + real shirt photo (no swatches), hero fact tiles removed, 40 selected portfolio photos with "see all" button, company history section, full address, share picture, one floating button |
| v6 | 2026-12-22 | Blank polo colours 14 → 16: dark grey, black with red trim |
| v7 | 2026-12-22 | Hero = 6 cut-out garments (no background), Meow Meow removed; 30 client logos with Lao Skyway and Anousith first; 7 services (+ DTF film, + small embroidery) with new photos; "more than 40 colours" for polo and T-shirt; 9 weaker gallery pictures out, 12 new ones in; order form + 2 job types |
| v8 | 2026-12-22 | Factory map link (contact card, footer address) and coordinates for Google |
| v9 | 2026-12-22 | Size chart section and its menu item removed for now |
| v10 | 2026-12-22 | Own domain ktgarment.com (canonical, share picture and Google data links) |
| v11 | 2026-12-22 | Order form: colour swatches per fabric (multi-pick), embroidery or screen/DTF chosen per logo spot, tap +/− size pickers for women and men (XXS–9XL) with a total-only fallback |
| v12 | 2026-12-22 | Order form: only fabrics that fit the chosen shirt (polo / T-shirt), T-shirt sizes S–5XL not split women/men, quantity only for own-shirt, DTF film and small embroidery jobs |
| v13 | 2026-12-22 | Phone menu button, corrected wording (KT team does it all; production slot after confirming), Lao words no longer split across lines, small WebP pictures for faster loading, sitemap and robots.txt, new T-shirt service photo |
| v14 | 23/12/2026 | Phone-first: bottom bar ໂທ / WhatsApp / ສັ່ງເສື້ອ on phones, order form full screen with fixed title + close and sticky send button, bigger tap targets (+/−, method buttons, language), small text 13→14px. Backup index_v13.bak.html |
| v15 | 2026-12-23 | Google search: new pages /polo, /tshirt, /embroidery, /screen-dtf and English /en (built by src/v15.py), page title and description with "ວຽງຈັນ", business + website data for Google, footer links, sitemap with all pages, llms.txt. Backup index_v14.bak.html |
| v15.1 | 2026-12-23 | Delivery wording removed on all pages (Joe: write only ຜະລິດ). Backup index_v15.bak.html |
| v15.2 | 2026-12-23 | "ວຽງຈັນ" removed from page headings and footer links (kept in the address and the Google title); fabric details added on /polo and /tshirt, linked from the home fabric section. Backup index_v15_1.bak.html |

To go back to an older version: tell Claude "ກັບໄປ vN".

| v16 | 23/12/2026 | New page /guide "ວິທີເລືອກເສື້ອຢູນິຟອມ": tap helper (up to 6 questions) → recommendation + prefilled order form (/?order&type=&fab=&p0..p4=&help=&nt=); fabric texts; emb vs DTF; how to order. Home: hero button + footer link to /guide, opening hours in contact + JSON-LD. Source src/v16guide.py (called from v15.py), guide.css, guide.js. |
| v16 | 23/12/2026 | Joe OK. Home #fabric: polo + T-shirt fabric groups with properties (from src/v16guide.py POLO_F/TEE_F via src/v16home.py); gallery +7 DTF works (img/g_d_*, src/v16dtf.py) and filter chip ສະກີນ/DTF. |
| v17 | 23/12/2026 | Joe OK. Starting prices (#price) on home, /polo, /tshirt, /embroidery, /screen-dtf and /en, from the customer price lists 13/14-11-2026 (row 10–30 pieces); "(ຈາກເວັບ)" in every WhatsApp text so web customers can be counted; Vercel Web Analytics. **Added on the built files by src/v17.py: after rebuilding with v15.py / v16*.py run `python src/v17.py .` again, or prices, mark and counter disappear.** |
| v18 | 2026-12-23 | Search keywords (Joe): new Google titles and descriptions, home headline "ໂຮງງານຕັດຫຍິບ ເສື້ອຢູນິຟອມ", 4 common questions on home, price and minimum-order questions on the service pages. **After a rebuild run `python src/v18.py .` last, after v17.** |
| v19 | 2026-12-23 | UX fixes (Joe OK): order form message next to the missing field, "ຍັງບໍ່ຮູ້ຈຳນວນ" tick box, form kept on reload (same tab), WhatsApp button width, 12 client logos first on phones, /guide in the phone menu, short menu names on phones, "ເສື້ອຢືດ" everywhere (?type= too). **After a rebuild run `python src/v19.py .` last, after v18.** Backup index_v18.bak.html |
| v20 | 2026-12-25 | Review (Joe asked to check and improve): fabric text readable in dark mode, order button (hero and phone bar) on every page with the shirt type filled in, /en menu and footer in English and its order link opens the form in English, "ຢາກໄດ້ແບບນີ້" WhatsApp button and swipe in the photo view, 2 × 2 hero buttons and prices on phones, 8 colours first on phones, tighter logo rows in the form, 5 more print works on /screen-dtf and 1 on /tshirt, T-shirt fabric cards on wide screens. **After a rebuild run `python src/v20.py .` last, after v19.** Backup index_v19.bak.html |
| v21 | 2026-12-25 | Second review pass (Joe asked for a re-check). The phone back button now closes the order form or the photo view instead of leaving the site; the date field refuses past dates; on tablets the logo, price and colour grids no longer leave 1–2 cards alone on the last row; phones no longer download the 2 hidden hero pictures; headline keeps "ຕາມແບບຂອງທ່ານ" together; skip link for keyboard users; friendly 404 page (404.html). **After a rebuild run `python src/v21.py .` last (after v20.py).** Backup `index_v20.bak.html`. |
| v21.1 | 2026-12-25 | Shorter Google title and description for /en so they are not cut (en.html, src/v18.py). |
| v22 | 2026-12-25 | Google visibility (Joe: "ເຮັດທຸກອັນໂລດ"): new pages /portfolio (46 works by type of business) and /price (starting prices already on the site + worked examples), links to both, /en headline names the factory, own share picture per page, large previews in Google, picture sitemap, IndexNow key file (keep it). **After a rebuild run `python src/v22.py .` last, after v21.** Backup index_v21.bak.html |
| v23 | 2026-12-25 | For the searches "ເສື້ອຢູນິຟອມ", "ເສື້ອໂປໂລ ລາວ", "ໂຮງງານຕັດຫຍິບ ວຽງຈັນ" (Joe asked what else can be done): new page /uniform (uniform by type of work), /polo title and text about polos in Laos + 16 colours, factory facts and new Google title on the home page, links and sitemap. **After a rebuild run `python src/v23.py .` last, after v22.** Backup index_v22.bak.html |
