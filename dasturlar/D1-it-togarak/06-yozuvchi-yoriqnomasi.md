---
dastur: D1-it-togarak
tur: yozuvchi-yoriqnomasi
holat: tekshirildi
mutaxassis_tekshiruvi: tavsiya
---

# Yozuvchi yo'riqnomasi: IT to'garagi

72 ta dars bitta jamoa va bitta loyiha atrofida qurilgan. Pastdagi ism, raqam, fayl va kod nomi hamma darsda aynan shunday yoziladi.

Hamma yozuvchi o'qiydigan joylar: «Doimiy o'quv misoli», «Yozish qoidalari», «Dars vaqti», «Darslar o'rtasidagi bog'liqlik» boshidagi «Papka» va «Nom», «Xavfsizlik chegaralari» va o'z modulingiz eslatmasi. Qolgan jadval va kodlarga mashg'ulot raqami bo'yicha qaraysiz. «(manba: 4)» — `04-manbalar.md` jadvalidagi 4-qator.

## Doimiy o'quv misoli

«Chinor» maktabining kutubxonachisi Saodat opa ro'yxatni daftarda yuritadi. To'rt o'quvchi unga «Kitob javoni» degan raqamli yordamchi yasaydi (o'quv misoli). Har oy yordamchining bitta bo'lagi tayyor bo'ladi. O'quvchi darsda jamoaning beshinchi a'zosidek ishlaydi, 6-modulda esa o'z jamoasi bilan yangi buyurtmachi topadi.

| Ko'rsatkich | Qiymati |
|---|---|
| Joy va loyiha | «Chinor» maktabi kutubxonasi; loyiha nomi — «Kitob javoni» (o'quv misoli) |
| Aloqa | Namuna ko'chasi, 1-uy; +998 00 123-45-67; kutubxona@example.com |
| Ish vaqti | dushanba–juma, 09:00–16:00 |
| Qoidalar | kitob 14 kunga beriladi; bir vaqtda ko'pi bilan 2 ta kitob; kitob yo'qolsa, kutubxonachiga aytiladi; pul jarimasi yo'q |
| Fond | 12 nomda 45 nusxa; 22 tasi o'quvchilarda, 23 tasi javonda |
| Tadbir | «Kitob haftaligi»: 2027-yil 12–16-aprel, ochilishi dushanba, soat 14:00, maktab kutubxonasi |

| Qahramon | Roli | Xarakteri | Qayerda uchraydi |
|---|---|---|---|
| Zilola, 16 yosh | loyiha boshlig'i | hamma ishni ro'yxat qiladi, savol berishdan uyalmaydi | hamma modulda |
| Abror, 15 yosh | dasturchi, kodni birinchi marta yozyapti | shoshadi, xato qiladi va buni ochiq aytadi | hamma modulda, ko'pincha «ko'p uchraydigan xato» misolida |
| Ruxshona, 17 yosh | dizayner | chizishni yaxshi ko'radi, kodga avval ishonmay qaraydi | 1–4- va 6-modullar |
| Sanjar, 16 yosh | sinovchi | «bo'sh qoldirsam-chi?» deb hamma narsani buzib ko'radi | hamma modulda |
| Saodat opa, 45 yosh | kutubxonachi, buyurtmachi | shoshmaydi, aniq va sodda natija so'raydi | har oylik ishda |

Familiya yozilmaydi, boshqa doimiy qahramon qo'shilmaydi. Dars yilning qaysi oyida o'tilsa ham, tadbir sanasi o'zgarmaydi.

### Kitoblar jadvali: `kitoblar.csv`

Nomlar o'ylab topilgan. Ustun nomi kichik harfda, birinchi qator — sarlavha, ajratkich — vergul, kodirovka — UTF-8.

| raqam | nomi | janr | bet | nusxa | band |
|---|---|---|---|---|---|
| 1 | Qum ostidagi eshik | sarguzasht | 184 | 4 | 3 |
| 2 | Yettinchi chorraha | sarguzasht | 236 | 3 | 1 |
| 3 | Daryo bo'yidagi iz | sarguzasht | 152 | 5 | 2 |
| 4 | Oydagi bog'bon | fantastika | 208 | 4 | 4 |
| 5 | Soat ichidagi shahar | fantastika | 312 | 2 | 1 |
| 6 | Robotning kundaligi | fantastika | 176 | 6 | 5 |
| 7 | Nega osmon ko'k | ilmiy | 128 | 5 | 2 |
| 8 | Son va sirlar | ilmiy | 160 | 3 | 0 |
| 9 | Chumolilar shahri | ilmiy | 144 | 4 | 1 |
| 10 | Eski qal'a xaritasi | tarix | 264 | 3 | 2 |
| 11 | Ipak yo'lida bir kun | tarix | 192 | 4 | 1 |
| 12 | Tangalar nima deydi | tarix | 124 | 2 | 0 |

- **Jami:** 2 280 bet, o'rtacha 190 bet; 45 nusxa, 22 tasi band, 23 tasi bo'sh.
- **Janrlar (nusxa, band):** sarguzasht 12, 6; fantastika 12, 10; ilmiy 12, 3; tarix 9, 3. Eng talabgir janr — fantastika: 10 ÷ 12 × 100 = 83,3 foiz.
- **Chegaralar:** eng uzuni «Soat ichidagi shahar», 312 bet; eng yupqasi «Tangalar nima deydi», 124 bet. 200 betdan oshmaydigani 8 ta, oshgani 4 ta.
- **Holat:** hamma nusxasi band — faqat «Oydagi bog'bon». Hech kim olmagan — «Son va sirlar», «Tangalar nima deydi».
- **Qidiruv:** «shah» — 2 ta (5, 9); «kun» — 2 ta (6, 11).

### So'rovnoma raqamlari (44-, 45-, 47-darslar)

«Chinor» maktabining 40 o'quvchisidan ismsiz so'ralgan. Janr: sarguzasht 14 (35 foiz), fantastika 12 (30), tarix 8 (20), ilmiy 6 (15). Haftada necha kun o'qiydi: 0 kun — 6 (15 foiz), 1–2 kun — 16 (40), 3–4 kun — 12 (30), 5 kun va ko'p — 6 (15). Guruhning o'z so'rovnomasi ham o'tkaziladi, lekin slayd va testdagi misol shu raqamlarda bo'ladi.

### Nazorat raqamlari

`amaliy.md` ga faqat «mashq» ustuni yoziladi, qolgani `baholash/` uchun. Yonma-yon o'tirganlarga A va B variant beriladi.

| Nazorat | Mashq | Asosiy variantlar | Qayta topshirish |
|---|---|---|---|
| 12: `qolgan.py` — kitob beti, o'qilgani, kunlik bet | 184, 44, 20 → 140 bet, 7 kun | A: 236, 86, 25 → 150 bet, 6 kun; B: 264, 64, 30 → 200 bet, 7 kun | 312, 72, 30 → 240 bet, 8 kun |
| 24: `yordamchi.py` ga 4-buyruq | hali hech kim olmagan kitoblar → 2 ta | A: javonda borlari → 11 ta; B: 200 betdan oshmaydiganlari → 8 ta | oxirgi nusxasi qolganlari (bo'sh = 1) → 4 ta: 1, 5, 6, 10 |
| 36: saytga kartochka va tugma; yopilmagan teg va noto'g'ri `id` | «Ochilish vaqti» | tugma sababini ko'rsatadi. A: «Haftaning kitobi» — «Soat ichidagi shahar», sababi: eng uzun kitob, 312 bet; B: «Hali hech kim olmagan» — «Son va sirlar», sababi: 3 nusxasi ham javonda | «Yangi kelgan kitob»: «Eski qal'a xaritasi» |
| 48: diagrammali plakat | o'qish kunlari: 6, 16, 12, 6 | A: ikkinchi maktab, 50 o'quvchi: sarguzasht 20 (40 foiz), fantastika 15 (30), tarix 10 (20), ilmiy 5 (10); B: uchinchi maktab, 60 o'quvchi: fantastika 24 (40 foiz), ilmiy 18 (30), sarguzasht 12 (20), tarix 6 (10) | kitobni qayerdan oladi, 50 o'quvchi: maktabdan 25 (50 foiz), uydan 15 (30), do'stidan 10 (20) |
| 60: javobdagi gaplar va kod | «23 nusxa javonda» — to'g'ri; «Tarix kitoblari jami 580 bet» — to'g'ri; «Shanba kuni ham ochiq» — xato | A: «22 nusxa o'quvchilarda» — to'g'ri; «Eng yupqasi 124 bet» — to'g'ri; «O'rtacha 200 bet» — xato, 190; «Ilmiy kitobni hech kim olmagan» — xato, 3 nusxa band; «Uchta kitob olish mumkin» — xato, 2 ta. B: «Ilmiy kitoblarning 9 nusxasi javonda» — to'g'ri; «200 betdan oshgan kitob 4 ta» — to'g'ri; «Fantastika kitoblari jami 700 bet» — xato, 696; «Sarguzashtning hamma nusxasi band» — xato, 12 tadan 6 tasi; «Kutubxona 17:00 gacha ochiq» — xato, 16:00 gacha | «Fantastikada 2 ta bo'sh nusxa bor» — to'g'ri; «Sarguzashtlar jami 572 bet» — to'g'ri; «O'quvchilarda 23 nusxa» — xato, 22; «Eng uzuni — “Yettinchi chorraha”» — xato, «Soat ichidagi shahar»; «Kitob 10 kunga beriladi» — xato, 14 |
| 71: tezkor sinov | qo'lida 2 tadan kam kitob bo'lsa — «Yana olsangiz bo'ladi», aks holda «Avval bittasini qaytaring» | necha kun oldin olgan: muddatgacha — qolgan kun, ko'p bo'lsa — kechikkan kun. A: kitob, 14 kun: 10 → 4 kun qoldi; 14 → 0; 20 → 6 kun kechikdi. B: atlas, 5 kun: 2 → 3 kun qoldi; 5 → 0; 9 → 4 kun kechikdi. HTML ikkalasida: sarlavha va uch bandli ro'yxat | 7 kunlik jurnal: 5 → 2 kun qoldi; 9 → 2 kun kechikdi |

## Dastur va jihozlar

| Nima | Aniq nomi, versiyasi | Bepul muqobili | Mashg'ulotlar |
|---|---|---|---|
| Operatsion tizim | Windows 11, menyusi rus tilida; mahalliy foydalanuvchi `Oquvchi`, parolsiz | — | 1–72 |
| Python muhiti | Thonny 5.0.1, ichida Python 3.14; menyusi inglizcha | o'zi bepul | 1–24, 31, 50, 51, 53, 56, 58, 60, 64–71 |
| Kod muharriri | Visual Studio Code, menyusi inglizcha; kengaytma o'rnatilmaydi, akkauntga kirilmaydi | o'zi bepul | 25–36, 41, 43, 59, 64–71 |
| Brauzer | sinfda o'rnatilgani; sahifa kompyuterdagi fayldan ochiladi | Firefox | 9, 25–36, 41, 43, 59, 64–71 |
| Rasm muharriri | GIMP 3.2.8, menyusi ruscha | o'zi bepul | 38–43, 47, 48, 64, 68 |
| Ofis dasturlari | LibreOffice 26.8, menyusi ruscha: Calc (11, 44, 45, 48, 64, 67, 68), Impress (46, 69, 70), Writer (41, 61, 66) | o'zi bepul | qavsda |
| Model o'rgatish | Teachable Machine, faqat o'qituvchi kompyuterida, veb-kamera chizmaga qaratiladi | `qoshni.py` yoki qog'oz namuna | 52 |
| Sun'iy intellekt yordamchisi | markaz akkaunti, faqat o'qituvchi ekranida | chop etilgan so'rov va javob | 54 |
| Fleshka | 8 GB, raqamlangan, o'qituvchida saqlanadi | — | 2, 39, 64, 68, 69 va har modul oxirida |
| USB-kabel | telefonni ulash uchun, 3 dona | qog'ozdagi chizma: o'qituvchi suratga olib, fleshkada beradi | 39 |
| Printer | A4; natija varag'i, plakat, infografika | — | 8, 16, 24, 32, 40, 47, 48, 56, 64, 68, 72 |

Bu ro'yxatda yo'q dastur darsda talab qilinmaydi. Hamma darsni internetsiz o'tsa bo'ladi: 9-dars uchun saqlangan sahifalar, 52- va 54-darslar uchun qog'oz namuna tayyorlab qo'yiladi. [TEKSHIRILSIN: Teachable Machine va markaz tanlagan sun'iy intellekt xizmatining yosh qoidasi] aniqlanmaguncha o'quvchi ularda o'zi ishlamaydi.

### Yozish qoidalari

- Menyu nomi: o'zbekchasi qalin, birinchi marta ekrandagi yozuvi qavsda: **Ishga tushirish** (Run current script), **Saqlash** (Сохранить). Dars yozuvchi menyu nomini dasturning o'zidan yoki rasmiy qo'llanmasidan tekshiradi, topilmasa, «tekshirilsin» belgisini qo'yadi.
- Kodda o'zgaruvchi va funksiya nomi o'zbekcha, kichik harfda, apostrofsiz: `kunlik`, `bosh_nusxa`. Matn faqat qo'sh tirnoqda: `"Oydagi bog'bon"`. Bitta tirnoqda apostrof xato beradi.
- O'quvchi teradigan kodda faqat klaviaturada bor belgi ishlatiladi. Uzun chiziq (–, —) o'rniga `-` yoziladi. «…» o'rniga oddiy tirnoq turadi: Python'da qo'sh tirnoq ichida `'{nom}'` (bu xato bermaydi), sahifa matnida `"Chinor"`. Konspekt va slaydning oddiy matnida tire va «…» qoladi.
- Bir darsda ko'pi bilan ikki yangi tushuncha; bitta tushunchaning buyruqlari (`if` va `else`, `import math` va `math.ceil`, jadval teglari) birga sanaladi. `#` izohi va Python'dan tanish narsaning JavaScript'dagi yozilishi alohida sanalmaydi. Avval taxmin, keyin ishga tushirish, keyin o'zgartirish, oxirida o'zi yozish.
- Konspektda bitta kod bloki 25 qatordan oshmaydi, uzun dastur bo'lib beriladi.
- `=` — «qiymat ber», `==` — «tengmi?». Birinchi uchragan joyda (13-dars) farqi ovoz chiqarib aytiladi.
- Uy vazifasi kompyutersiz bajariladi: kod so'ralsa, varaqda beriladi.
- Pastdagi Python kodlari va xato xabarlari Python 3.13 da, sahifalar Chrome brauzerida ishga tushirib tekshirilgan. Sinfda Python 3.14 turadi: dars yozuvchi o'z darsidagi xabarni Thonny'da bir marta ko'rib chiqadi. `turtle` li ikki kodning faqat chizma mantig'i tekshirilgan: 3- va 17-dars yozuvchisi ularni Thonny'da ko'rib chiqadi.

### Dars vaqti

Ekran vaqti — sanitariya talabi (manba: 4). Har mashg'ulotda o'quvchi kompyuterda jami 30 daqiqagacha ishlaydi: haftasiga 2 × 30 = 60 daqiqa, to'garak uchun chegara ham 1 soat (68-band). Uzluksiz ish 10–11-sinfda 20, 9-sinfda 15 daqiqagacha (61-band). Proyektor yoqilgan vaqt bilan birga mashg'ulotda 60 daqiqadan oshmaydi: haftalik umumiy chegara 2 soat.

Guruhda 9-sinf o'quvchisi bo'lsa, 20 daqiqalik bo'lakning 15 daqiqasida kompyuterda ishlaydi, qolgan 5 daqiqada qog'ozdagi sinov varag'ini to'ldiradi, ekranga qaramaydi. Oraliq nazoratda uning vaqti boshqalarnikiga teng: tanaffusdan keyin 10 daqiqa ishlaydi, 5 daqiqa sinov varag'ini to'ldiradi, yana 10 daqiqa ishlaydi.

Tanaffus 80 daqiqaga kirmaydi va dars jadvaliga qator qilib yozilmaydi: jadval ostida bitta gap bilan aytiladi. 15 daqiqalik tanaffus ichida 3–4 daqiqa jismoniy mashq o'tkaziladi (manba: 4, 73-band), xona shamollatiladi.

| Dars | Birinchi 40 daqiqa | Tanaffus | Ikkinchi 40 daqiqa | Kompyuterda |
|---|---|---|---|---|
| aralash | tashkiliy qism 5, takrorlash 10, yangi mavzu 25 (10 daqiqasi birga terish) | 15 | amaliy ish 30 (kompyuterda 20, qog'ozda yoki juftlikda 10), mustahkamlash 5, yakun 5 | 30 |
| amaliy | tashkiliy qism 5, takrorlash 5, yangi mavzu 15, amaliy ish 15 (qog'ozda 5, kompyuterda 10) | 15 | amaliy ish 30 (kompyuterda 20, sherik sinovi 10), mustahkamlash 5, yakun 5 | 30 |
| nazorat: 12, 24, 36, 48, 60 | tashkiliy qism 5, tayyorlov mashqi 5, savollar 10, qog'ozda reja 10, kompyuterda 10 | 15 | kompyuterda 20, topshirish 5, xatolar tahlili 10, yakun 5 | 30 |
| 71 | tashkiliy qism 5, test 35 (qog'ozda) | 15 | tezkor sinov 25 (1-topshiriq: o'qish 2, kompyuterda 10; 2-topshiriq: o'qish 3, kompyuterda 10), tahlil 10, yakun 5 | 20 |
| 72 | tashkiliy qism 4, uch jamoa 36 | 15 | ikki jamoa 24, ballar va xulosa 10, yakun 6 | — |

Dars jadvalidagi yig'indi: aralash 5 + 10 + 25 + 30 + 5 + 5; amaliy 5 + 5 + 15 + 45 + 5 + 5; nazorat 5 + 5 + 55 + 10 + 5; 71: 5 + 35 + 25 + 10 + 5; 72: 4 + 60 + 10 + 6. Hammasi 80. Nazorat tanaffusida savol varag'i yig'ib olinadi, ekranlar bloklanadi.

**Qog'ozdagi 5 daqiqa (amaliy dars).** O'quvchi kompyuterga o'tirishdan oldin bitta ishni yozib oladi: 2 — papkalar daraxti; 4 — koddagi shubhali joy; 8 — uch sinov soni va kutilgan javob; 11 — ustun nomlari; 14 — qaror daraxti; 16 — urinishlar jadvali; 19 — qidiruv qadamlari; 23 — sinov varag'i; 26 — rasm izohi; 31 — bitta qatorning teglari; 32 — havolalar chizmasi; 35 — ikki tildagi bir xil qatorlar; 40, 42, 43, 47 — eskiz va yozuv matni; 50 — kalit so'zlar; 55 — qaysi gapni qayerdan tekshirish; 56 — ball hisobi; 58 — qiymatlar jadvali; 64, 68 — vazifalar taxtasi; 67 — uch vazifa matni.

**Sherik sinovi.** U ekransiz o'tadi: juftlik sinov varag'idagi javoblarni solishtiradi va bitta maslahat yozadi. Begona dastur yoki o'yinni ishga tushirib ko'rish kerak bo'lsa (8, 16, 23, 32, 64, 67), bu 20 daqiqa ichida bo'ladi.

**Nazoratdagi qog'oz reja, 10 daqiqa:** 12 — amallar va kutilgan javob; 24 — blok-sxema; 36 — chop etilgan koddan ikki xatoni topish, kartochka matni; 48 — foizlar, sarlavha va xulosa; 60 — besh gapni tekshirish, koddagi xatolarni belgilash. Kompyuterda faqat shu reja bajariladi. Fayl 20 daqiqa ichida saqlanadi, topshirishdagi 5 daqiqada o'quvchi ekranga qaramay sinov varag'ini to'ldiradi.

Nazorat 15 kishiga sig'adi: hamma bir vaqtda ishlaydi, o'qituvchi reja va kompyuter vaqtida (10 + 30 = 40 daqiqa) har o'quvchi yonida 2 daqiqadan turadi (15 × 2 = 30), qolganini topshirilgan fayldan baholaydi. Himoya: 5 jamoa × 12 daqiqa = 60; bittasi 6 daqiqa taqdimot, 4 daqiqa savol-javob, 2 daqiqa baholash. 10–12 kishilik guruhda 4 jamoa bo'ladi, ortgan 12 daqiqa savollarga beriladi. Guruh uchga bo'linmasa, bir yoki ikki jamoa ikki kishilik bo'ladi: ish taqsimoti «Yakuniy loyiha bosqichlari» bo'limida.

70-darsdagi amaliy ish, 30 daqiqa: jamoalar juft bo'lib, bir vaqtda, ikki aylanada ko'rsatadi: 2 × 8 = 16 daqiqa (6 taqdimot, 2 maslahat). Beshinchi jamoa birinchi aylanada o'qituvchiga ko'rsatadi, ikkinchisida boshqa jamoani baholaydi. Qolgan 14 daqiqada slayd tuzatiladi.

Oylik ish kuni (8, 16, 24, 32, 40, 48, 56, 64, 72) darsdan keyin 10 daqiqa ochiq: ota-ona kelsa, ishni o'qituvchi kompyuterida ko'radi, o'quvchi yana ekran oldiga o'tirmaydi. Hamma o'quvchi natija varag'i oladi, A4: ish nomi, nima qiladi, ekran tasviri yoki plakatning kichik nusxasi, bir gaplik izoh. Unda surat va familiya bo'lmaydi.

## Atamalar

Yagona ro'yxat — `qoshimcha/glossariy.md`. Yozuvchi atamani o'sha yerdan oladi, yangi atamani xulosasida aytadi.

| Shunday yozamiz | Shunday yozmaymiz |
|---|---|
| o'zgaruvchi | peremennaya, variabl |
| sikl | tsikl, loop |
| lug'at (Python'dagi) | dikt, dictionary |
| xato xabari | error, eror |
| sahifa, sayt | veb-varaq, web-sayt |
| ta'qib (bulling) | travlya |
| sun'iy intellekt yordamchisi | neyroset, chat-bot, AI |
| so'rov (yordamchiga), so'rovnoma (odamlardan) | prompt, anketa |

`print`, `input`, `if` kabi buyruqlar tarjima qilinmaydi, yonida o'zbekcha ma'nosi beriladi.

## Darslar o'rtasidagi bog'liqlik

**Papka.** Har o'quvchida bitta asosiy papka: **Hujjatlar** ichida `Ism_loyiha`, uning ichida `kod`, `sayt`, `rasm`, `hujjat`. Nazoratlar `nazorat_1` … `nazorat_5` papkalarida. Har modul oxirida papka fleshkaga nusxalanadi.

**Nom.** `Ism` o'rnida o'quvchining ismi, lotin harflarida, apostrofsiz: `Zilola_loyiha`. Fayl nomi hamma o'quvchida bir xil va kichik harfda: `reja.py`, `index.html`. Bo'sh joy o'rniga pastki chiziq qo'yiladi. Saytda ko'rinadigan rasm `sayt/rasm` ichiga nusxalanadi.

| Mashg'ulot | Nima yaratiladi, qanday nomlanadi | Keyin qayerda ishlatiladi | Kelmagan o'quvchiga nima beriladi |
|---|---|---|---|
| 1 | imzo varag'i; `salom.py` ish stolida | 2 — papkaga ko'chiriladi | yo'l-yo'riq dars oldidan, imzosiz kompyuter yoqilmaydi |
| 2 | `Ism_loyiha` va to'rt ichki papka | hamma darsda | papkalarni dars boshida 3 daqiqada ochadi |
| 6, 8 | `hisob.py`, `reja.py`: bo'lish va yaxlitlash | 12, 20 (funksiyaga aylanadi) | `reja_namuna.py` |
| 11 | `kitoblar.ods` va `kitoblar.csv`, `kod` papkasida | 22, 23, 56, 58 — shu papkada; 24, 31, 60 — nusxasi o'sha dars papkasiga ko'chiriladi | tayyor `kitoblar.csv` |
| 16 | `sonni_top.py` | 35 — algoritmi saytga ko'chadi | `sonni_top_namuna.py` |
| 19, 20, 21 | qidirish, funksiya va lug'at bo'laklari | 23 — yordamchiga yig'iladi | `yordamchi_qolip.py`: menyu tayyor, funksiyalar bo'sh |
| 23 | `yordamchi.py`, 1-nusxa | 24, 50, 56, 60 | `yordamchi_namuna.py` |
| 24 | `nazorat_2` ga `yordamchi.py` va `kitoblar.csv` birga ko'chiriladi, 4-buyruq shu nusxaga qo'shiladi; dars oxirida `yordamchi.py` `kod` papkasiga ham ko'chiriladi | 56 | 23-darsdagi nusxa, 5-buyruq baribir qo'shiladi |
| 25, 26 | `index.html`, `qoidalar.html`, `sayt` papkasida; 26-dars rasmi — 17-darsdagi javon chizmasining ekran tasviri, `javon.png` | 28–36, 43, 59 | `sayt_namuna` papkasi, shu dars holatida |
| 27 | `katalog.html`, uch qatorli jadval; uning nusxasi `qolip.html`, qatorlari o'rnida `QATORLAR` so'zi | 31 | `qolip.html` |
| 28, 29 | `uslub.css` | 30–36, 41 | `sayt_namuna` |
| 31 | `sayt` papkasida `katalog_yarat.py`, `kitoblar.csv` nusxasi va `katalog.html` | 32, 36 | tayyor `katalog.html` |
| 33–35 | `skript.js`; `test.html`, `test.js`; `oyin.html`, `oyin.js` | 36, 6-modul | `sayt_namuna` |
| 37, 38, 39 | qog'oz eskiz, `plakat.xcf`, `rasm` papkasidagi rasm va `manbalar.txt`. 39-dars boshida surat o'qituvchi ruxsati bilan kabel orqali `rasm` papkasiga ko'chiriladi: telefonni egasi ulaydi, faqat shu surat olinadi. Qog'ozdagi chizmani o'qituvchi suratga olib, fleshkada beradi | 40 | `plakat_qolip.xcf` va o'qituvchi chizgan rasm |
| 41, 42, 43 | `uslub_varagi.odt`, `belgi.png` (512 va 32 nuqta), `banner.gif` | 46, 47, 48, 6-modul | tayyor uslub varag'i va belgi |
| 44, 45 | `sorovnoma.ods`, `diagramma.png` | 46, 47 | `sorovnoma_namuna.ods`, 40 o'quvchi |
| 46 | `taqdimot.odp`: besh slayd | 69 | `taqdimot_qolip.odp` |
| 50 | `savol_javob.py` | 51 (farqi), 6-modul | `savol_javob_namuna.py` |
| 51 | `qoshni.py` | 53 | `qoshni_namuna.py` |
| 55 | tekshiruv jadvali (qog'ozda) | 60 | varaq nusxasi |
| 56 | `yordamchi.py`, 2-nusxa: 5-buyruq — tavsiya | 60, 6-modul | `yordamchi2_namuna.py` |
| 59 | `ai_ishtiroki.txt` | 60; 64–72: har loyihada shu varaq, 68-darsda to'ldiriladi | guruh qoidasi nusxasi |
| 60 | `nazorat_5`: o'qituvchi bergan kod fayli (`kitoblar.csv` ni o'qib, funksiyani chaqiradi), `kitoblar.csv` nusxasi va `ai_ishtiroki.txt` | faqat baholanadi | qayta topshirish varianti |
| 61–63 | `loyiha_varagi.odt`, talablar jadvali, vazifalar taxtasi | 64–72 | jamoasi 5 daqiqada tushuntiradi |
| 64, 67, 68 | `1-nusxa` (ichida `malumot.ods` va `loyiha_plakati.xcf`), `sinov_varagi.ods`, `2-nusxa` (ichida `loyiha_plakati.pdf` va `ai_ishtiroki.txt`) | 69–72 | jamoa papkasidan oladi |
| 66 | `portfolio.odt`; yo'l xaritasi varag'i, 67-darsda topshiriladi | 72 — shaxsiy ballga qo'shiladi | varaq uyda to'ldiriladi |

`…_namuna` va `…_qolip` fayllar o'qituvchining `Kutubxona_mashq` papkasida turadi, matni shu darsning `dars-ishlanma.md` faylida, «Kerakli jihoz va tayyorgarlik» bo'limida to'liq beriladi. Uyga beriladigan varaqlar «Uy vazifasi» bo'limida: 4 — xatoli olti qator, 18 — olti savol, 22 — CSV qatorlari, 35 — ikki kod, 39 — oltita vaziyat, 55 va 58 — javob va kod, 70 — 20 savol.

### Xato xabarlari

Python chiqaradigan oxirgi qator, aynan shunday ko'rinadi:

| Xabar | Sababi | Dars |
|---|---|---|
| `NameError: name 'prnt' is not defined. Did you mean: 'print'?` | buyruq nomi noto'g'ri yozilgan | 4 |
| `SyntaxError: unterminated string literal (detected at line 2)` | qo'shtirnoq yopilmagan yoki bitta tirnoq ichida apostrof bor; oxirgi son — xato qator raqami | 4 |
| `SyntaxError: '(' was never closed` | qavs yopilmagan | 4 |
| `TypeError: unsupported operand type(s) for //: 'str' and 'str'` | `input` javobi matn bo'lib qolgan, `int()` qo'yilmagan | 6 |
| `TypeError: can only concatenate str (not "int") to str` | matnga `+` bilan son qo'shilgan, masalan, `"Betlar: " + 184` | 6 |
| `ValueError: invalid literal for int() with base 10: 'yuz'` | son o'rniga harf kiritilgan | 6, 8 |
| `IndentationError: expected an indented block after 'if' statement on line 2` | shartdan keyingi qator ichkariga surilmagan | 13 |
| `IndexError: list index out of range` | ro'yxatda bunday raqamli element yo'q | 18 |
| `KeyError: 'betlar'` | lug'atda bunday kalit yo'q | 21 |
| `FileNotFoundError: [Errno 2] No such file or directory: 'kitoblar.csv'` | fayl dastur bilan bir papkada emas | 22 |

### Kod namunalari: 1- va 2-modullar

1-dars, `salom.py`:

```python
print("Salom! Men kutubxona yordamchisiman.")
print("Bugun qaysi kitobni o'qiysiz?")
print("Yaxshi kitob topishingizga yordam beraman.")
```

3-dars, `chizma.py` — ochiq kitob, eni 120, bo'yi 80 qadam:

```python
import turtle

turtle.forward(60)
turtle.left(90)
turtle.forward(80)
turtle.left(90)
turtle.forward(120)
turtle.left(90)
turtle.forward(80)
turtle.left(90)
turtle.forward(60)
turtle.left(90)
turtle.forward(80)
turtle.done()
```

4-dars, `elon.py` (buzilgan nusxasida 1-qatorda `prnt`, 2-qatorda yopilmagan qo'shtirnoq, 4-qatorda yopilmagan qavs). Xabarlar bittadan chiqadi: avval 2-, keyin 4-, oxirida 1-qatorniki.

```python
print("KITOB HAFTALIGI")
print("Qachon: 12-16-aprel, soat 14:00")
print("Qayerda: maktab kutubxonasi")
print("Kelsangiz, bitta kitob tavsiya qiling!")
```

5-dars, `tanishuv.py`:

```python
ism = input("Ismingiz nima? ")
janr = input("Qaysi janrni yoqtirasiz? ")
print("Salom,", ism)
print("Tanlangan janr:", janr)
```

6-dars, `hisob.py`. 184 va 20 kiritilsa: 9 to'liq kun, 4 bet qoladi.

```python
bet = int(input("Kitob necha bet? "))
kunlik = int(input("Kuniga necha bet o'qiysiz? "))
print("To'liq kunlar:", bet // kunlik)
print("Oxirgi kunga qoladi:", bet % kunlik)
```

7-dars, buyruq oynasida: `10 ** 6` = 1 000 000 (olti raqamli kod), `26 ** 8` = 208 827 064 576 (sakkiz kichik harf), `2000 ** 4` = 16 000 000 000 000 (2 000 so'zli ro'yxatdan to'rt so'z). `94 ** 8` = 6 095 689 385 410 816 (sakkizta aralash belgi; 94 — katta-kichik lotin harflari, raqamlar va tinish belgilari soni), `2000 ** 5` = 32 000 000 000 000 000 (besh so'z). Xulosa: to'rt so'zli ibora sakkizta kichik harfdan qariyb 77 baravar ko'p variant beradi va esda qoladi. Beshinchi so'z yana 2 000 baravar qo'shadi: `2000 ** 5` sakkizta aralash belgidan (`94 ** 8`) ham ko'p. «Necha yilda buziladi» degan gap yozilmaydi.

8-dars, `reja.py`. 176 bet, kuniga 20 bet: 9 kun, har kuni 40 daqiqa (bir betga 2 daqiqa — o'quv raqami, o'quvchi 6-darsdagi o'lchovini qo'yadi).

```python
import math

print("=== O'QISH REJASI ===")
ism = input("Ismingiz: ")
nom = input("Kitob nomi: ")
bet = int(input("Necha bet: "))
kunlik = int(input("Kuniga necha bet: "))

kun = math.ceil(bet / kunlik)
daqiqa = kunlik * 2

print()
print(f"{ism}, siz '{nom}' kitobini {kun} kunda tugatasiz.")
print(f"Har kuni {kunlik} bet, taxminan {daqiqa} daqiqa.")
```

13-dars, `hajm.py`. 208 — katta, 200 — ixcham: chegara tekshiriladi.

```python
bet = int(input("Kitob necha bet? "))
if bet > 200:
    print("Katta kitob: ta'tilga rejalang.")
else:
    print("Ixcham kitob: ikki haftada ulgurasiz.")
```

14-dars, `janr.py`:

```python
print("1 - sarguzasht, 2 - fantastika, 3 - ilmiy, 4 - tarix")
tanlov = input("Raqamni tanlang: ")
vaqt = int(input("Kuniga necha daqiqa o'qiysiz? "))

if tanlov == "1":
    print("Tavsiya: Yettinchi chorraha")
elif tanlov == "2" and vaqt >= 30:
    print("Tavsiya: Soat ichidagi shahar")
elif tanlov == "2":
    print("Tavsiya: Robotning kundaligi")
elif tanlov == "3" or tanlov == "4":
    print("Tavsiya: kutubxonachidan so'rang, yangi kitoblar kelgan")
else:
    print("Bunday raqam yo'q.")
```

15-dars, `zar.py`:

```python
import random

zar = random.randint(1, 6)
javob = 0
while javob != zar:
    javob = int(input("Zar nechchi tushdi? "))
print("Topdingiz!")
```

16-dars, `sonni_top.py`. Oraliqni teng ikkiga bo'lsa, ko'pi bilan 7 urinish.

```python
import random

yashirin = random.randint(1, 100)
javob = 0
urinish = 0

print("Xatcho'p 1 dan 100 gacha betlardan birida. Toping!")
while javob != yashirin:
    javob = int(input("Qaysi betda? "))
    urinish = urinish + 1
    if javob < yashirin:
        print("Kattaroq son ayting.")
    elif javob > yashirin:
        print("Kichikroq son ayting.")
print(f"Topdingiz! Urinishlar: {urinish}")
```

17-dars, `javon.py` — olti kitob, eni 180, bo'yi 100 qadam:

```python
import turtle

turtle.speed(0)
for kitob in range(6):
    turtle.forward(30)
    turtle.left(90)
    turtle.forward(100)
    turtle.left(90)
    turtle.forward(30)
    turtle.left(90)
    turtle.forward(100)
    turtle.left(90)
    turtle.forward(30)
turtle.done()
```

18-dars, `royxat.py`:

```python
kitoblar = ["Qum ostidagi eshik", "Oydagi bog'bon", "Nega osmon ko'k"]
kitoblar.append("Eski qal'a xaritasi")

print("Kitoblar soni:", len(kitoblar))
print("Birinchisi:", kitoblar[0])
for nom in kitoblar:
    print("-", nom)
```

19-dars, `qidiruv.py` (12 nom ro'yxatda to'liq turadi):

```python
kitoblar = ["Qum ostidagi eshik", "Yettinchi chorraha", "Daryo bo'yidagi iz",
            "Oydagi bog'bon", "Soat ichidagi shahar", "Robotning kundaligi",
            "Nega osmon ko'k", "Son va sirlar", "Chumolilar shahri",
            "Eski qal'a xaritasi", "Ipak yo'lida bir kun", "Tangalar nima deydi"]

soz = input("Qidirilayotgan so'z: ").lower()
topildi = 0
for nom in kitoblar:
    if soz in nom.lower():
        print("-", nom)
        topildi = topildi + 1
print(f"{topildi} ta kitob topildi.")
```

20-dars, `funksiya.py`. Natija: 10 kun va 21 kun.

```python
import math


def kun_hisobla(bet, kunlik):
    return math.ceil(bet / kunlik)


def chiziq():
    print("-" * 30)


chiziq()
print("184 bet, kuniga 20 bet:", kun_hisobla(184, 20), "kun")
print("312 bet, kuniga 15 bet:", kun_hisobla(312, 15), "kun")
chiziq()
```

21-dars, `kartochka.py`:

```python
kitob = {"nomi": "Oydagi bog'bon", "janr": "fantastika", "bet": 208, "nusxa": 4, "band": 4}

bosh = kitob["nusxa"] - kitob["band"]
print(kitob["nomi"], "-", kitob["janr"])
if bosh > 0:
    print("Javonda bor:", bosh)
else:
    print("Hozir hamma nusxasi band.")
```

22-dars, `fayldan.py`. Natija: 190.0 bet.

```python
import csv

with open("kitoblar.csv", encoding="utf-8") as fayl:
    kitoblar = list(csv.DictReader(fayl))

jami = 0
for kitob in kitoblar:
    print(kitob["nomi"], "-", kitob["bet"], "bet")
    jami = jami + int(kitob["bet"])
print("O'rtacha:", jami / len(kitoblar), "bet")
```

23-dars, `yordamchi.py`, 1-nusxa. 24-darsda 4-buyruq, 56-darsda 5-buyruq qo'shiladi: har safar uning nomi menyu satriga ham yoziladi, aks holda foydalanuvchi yangi buyruqni ko'rmaydi.

```python
import csv


def kitoblarni_oqi():
    with open("kitoblar.csv", encoding="utf-8") as fayl:
        return list(csv.DictReader(fayl))


def bosh_nusxa(kitob):
    return int(kitob["nusxa"]) - int(kitob["band"])


def royxatni_korsat(natija):
    for kitob in natija:
        print("-", kitob["nomi"], "|", kitob["janr"], "|", kitob["bet"], "bet | bo'sh:", bosh_nusxa(kitob))
    print("Topildi:", len(natija))


def nomidan_qidir(kitoblar, soz):
    natija = []
    for kitob in kitoblar:
        if soz.lower() in kitob["nomi"].lower():
            natija.append(kitob)
    return natija


def janrdan_qidir(kitoblar, janr):
    natija = []
    for kitob in kitoblar:
        if kitob["janr"] == janr:
            natija.append(kitob)
    return natija


kitoblar = kitoblarni_oqi()
tanlov = ""
while tanlov != "0":
    print()
    print("1 - hamma kitoblar, 2 - nomidan, 3 - janrdan, 0 - chiqish")
    tanlov = input("Tanlang: ")
    if tanlov == "1":
        royxatni_korsat(kitoblar)
    elif tanlov == "2":
        royxatni_korsat(nomidan_qidir(kitoblar, input("So'z: ")))
    elif tanlov == "3":
        royxatni_korsat(janrdan_qidir(kitoblar, input("Janr: ")))
    elif tanlov != "0":
        print("Bunday buyruq yo'q.")
```

### Kod namunalari: 3-modul

`index.html` ning oxirgi holati (36-darsgacha). 25-darsda faqat `h1` va ikki `p`, 26-da havolalar, 27-da `header`, `nav`, `main`, `footer`, 29-da kartochkalar, 33-da tugma qo'shiladi.

```html
<!DOCTYPE html>
<html lang="uz">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Kitob javoni</title>
  <link rel="stylesheet" href="uslub.css">
</head>
<body>
  <header>
    <h1>Kitob javoni</h1>
    <nav>
      <a href="index.html">Bosh sahifa</a>
      <a href="katalog.html">Katalog</a>
      <a href="qoidalar.html">Qoidalar</a>
    </nav>
  </header>
  <main>
    <h2>Shu hafta tavsiya qilamiz</h2>
    <div class="kartochkalar">
      <article class="kartochka">
        <h3>Yettinchi chorraha</h3>
        <p>Sarguzasht, 236 bet</p>
      </article>
      <article class="kartochka">
        <h3>Robotning kundaligi</h3>
        <p>Fantastika, 176 bet</p>
      </article>
      <article class="kartochka">
        <h3>Nega osmon ko'k</h3>
        <p>Ilmiy, 128 bet</p>
      </article>
      <article class="kartochka">
        <h3>Ipak yo'lida bir kun</h3>
        <p>Tarix, 192 bet</p>
      </article>
    </div>
    <h2>Bugun nima o'qiyman?</h2>
    <button id="maslahat-tugma">Maslahat bering</button>
    <p id="maslahat">Tugmani bosing.</p>
  </main>
  <footer>"Chinor" maktabi kutubxonasi</footer>
  <script src="skript.js"></script>
</body>
</html>
```

`uslub.css` dagi nomlar: `--asosiy: #1f4e79`, `--urgu: #b45309`, `--fon: #f7f4ee`, `--matn: #222222`; `.kartochkalar` (`display: flex`, `flex-wrap: wrap`, `gap: 16px`), `.kartochka` (`flex: 1 1 160px`, `padding: 16px`, `border: 1px solid #cccccc`, `border-radius: 8px`): keng ekranda to'rt kartochka yonma-yon turadi, tor ekranda ostma-ost tushadi; `@media (max-width: 600px)` da `nav a` ustma-ust turadi. 28-darsda ranglar kodi bilan yoziladi, `--asosiy` kabi nomlar (`:root` da) 41-darsda kiritiladi va har kim o'z rangini tanlaydi.

31-dars, `katalog_yarat.py`. `qolip.html` dagi jadval ichida `QATORLAR` so'zi turadi, dastur uni 12 qatorga almashtiradi.

```python
import csv

with open("kitoblar.csv", encoding="utf-8") as fayl:
    kitoblar = list(csv.DictReader(fayl))

qatorlar = ""
for kitob in kitoblar:
    nomi = kitob["nomi"]
    janr = kitob["janr"]
    bet = kitob["bet"]
    bosh = int(kitob["nusxa"]) - int(kitob["band"])
    qatorlar = qatorlar + f"<tr><td>{nomi}</td><td>{janr}</td><td>{bet}</td><td>{bosh}</td></tr>\n"

with open("qolip.html", encoding="utf-8") as fayl:
    qolip = fayl.read()

with open("katalog.html", "w", encoding="utf-8") as fayl:
    fayl.write(qolip.replace("QATORLAR", qatorlar))

print("Tayyor:", len(kitoblar), "ta kitob katalog.html ga yozildi.")
```

33-dars, `skript.js`:

```javascript
const kitoblar = ["Yettinchi chorraha", "Robotning kundaligi", "Nega osmon ko'k", "Ipak yo'lida bir kun"];
const tugma = document.querySelector("#maslahat-tugma");
const joy = document.querySelector("#maslahat");

tugma.addEventListener("click", function () {
  const n = Math.floor(Math.random() * kitoblar.length);
  joy.textContent = "Bugun: " + kitoblar[n];
});
```

34-dars, `test.js`. Sahifada `savol`, `ha`, `yoq`, `natija` nomli to'rt element bor. To'g'ri javoblar: ha, yo'q, ha. O'quvchi `test_qolip.html` va `test_qolip.js` dan boshlaydi: unda `savollar = []` va `if (false)` turadi, sahifa xatosiz ochiladi, lekin ball sanamaydi. O'quvchi savollar ro'yxatini va `javob === savollar[raqam][1]` shartini yozadi, qolgani tayyor.

```javascript
const savollar = [
  ["Kitob 14 kunga beriladimi?", "ha"],
  ["Bir vaqtda 5 ta kitob olsa bo'ladimi?", "yoq"],
  ["Kitob yo'qolsa, kutubxonachiga aytasizmi?", "ha"]
];
let raqam = 0;
let togri = 0;

const savolJoyi = document.querySelector("#savol");
const natijaJoyi = document.querySelector("#natija");

function korsat() {
  if (raqam < savollar.length) {
    savolJoyi.textContent = savollar[raqam][0];
  } else {
    savolJoyi.textContent = "Test tugadi.";
    natijaJoyi.textContent = "To'g'ri javoblar: " + togri + " / " + savollar.length;
  }
}

function tekshir(javob) {
  if (raqam === savollar.length) {
    return;
  }
  if (javob === savollar[raqam][1]) {
    togri = togri + 1;
    natijaJoyi.textContent = "To'g'ri!";
  } else {
    natijaJoyi.textContent = "Qoidalar sahifasini qayta o'qing.";
  }
  raqam = raqam + 1;
  korsat();
}

document.querySelector("#ha").addEventListener("click", function () { tekshir("ha"); });
document.querySelector("#yoq").addEventListener("click", function () { tekshir("yoq"); });
korsat();
```

35-dars, `oyin.js`. Sahifada `javob` nomli son maydoni, `tekshir` tugmasi va `xabar` abzasi bor.

```javascript
const yashirin = Math.floor(Math.random() * 100) + 1;
let urinish = 0;

const xabar = document.querySelector("#xabar");

document.querySelector("#tekshir").addEventListener("click", function () {
  const javob = Number(document.querySelector("#javob").value);
  urinish = urinish + 1;
  if (javob < yashirin) {
    xabar.textContent = "Kattaroq son ayting.";
  } else if (javob > yashirin) {
    xabar.textContent = "Kichikroq son ayting.";
  } else {
    xabar.textContent = "Topdingiz! Urinishlar: " + urinish;
  }
});
```

### Kod namunalari: 5-modul

50-dars, `savol_javob.py`. Ojiz joylari: «Kutubxona soat nechada ochiladi?» — ikki javob chiqadi (`soat` va `necha`); «Kitobni yo'qotib qo'ydim» — javob yo'q, chunki kalit `yo'qol`.

```python
javoblar = {
    "soat": "Kutubxona dushanba-juma, 09:00-16:00 ochiq.",
    "muddat": "Kitob 14 kunga beriladi.",
    "necha": "Bir vaqtda 2 ta kitob olish mumkin.",
    "yo'qol": "Kitob yo'qolsa, kutubxonachiga ayting.",
}

savol = input("Savolingiz: ").lower()
topildi = 0
for kalit in javoblar:
    if kalit in savol:
        print(javoblar[kalit])
        topildi = topildi + 1
if topildi == 0:
    print("Bunga javobim yo'q. Kutubxonachidan so'rang.")
```

51-dars, `qoshni.py`. 96 bet, 90 so'z → «kichik sinf», masofa 36. 150 bet, 160 so'z → «katta sinf», masofa 90. 53-darsda rasmli qalin kitob: 320 bet, 120 so'z → «katta sinf», masofa 220 — xato. Namunaga `[300, 100, "kichik sinf"]` qo'shilsa → «kichik sinf», masofa 40.

```python
# har namuna: [bet, bir betdagi so'z, kimga]
namunalar = [
    [48, 40, "kichik sinf"],
    [64, 60, "kichik sinf"],
    [80, 70, "kichik sinf"],
    [180, 220, "katta sinf"],
    [200, 240, "katta sinf"],
    [240, 260, "katta sinf"],
]


def masofa(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


yangi = [int(input("Necha bet: ")), int(input("Bir betda necha so'z: "))]
eng_yaqin = namunalar[0]
for namuna in namunalar:
    if masofa(namuna, yangi) < masofa(eng_yaqin, yangi):
        eng_yaqin = namuna
print("Taxmin:", eng_yaqin[2], "| masofa:", masofa(eng_yaqin, yangi))
```

56-dars, `yordamchi.py` ga qo'shiladigan uch funksiya va 5-buyruq. Menyu satriga 4- va 5-buyruq nomi ham yoziladi: `"1 - hamma kitoblar, 2 - nomidan, 3 - janrdan, 4 - (24-darsdagi buyruq), 5 - tavsiya, 0 - chiqish"`.

```python
def ball(kitob, janr, eng_kop_bet):
    if bosh_nusxa(kitob) == 0:
        return 0
    natija = 0
    if kitob["janr"] == janr:
        natija = natija + 2
    if int(kitob["bet"]) <= eng_kop_bet:
        natija = natija + 1
    return natija


def tavsiya(kitoblar, janr, eng_kop_bet):
    eng_yaxshi = kitoblar[0]
    for kitob in kitoblar:
        if ball(kitob, janr, eng_kop_bet) > ball(eng_yaxshi, janr, eng_kop_bet):
            eng_yaxshi = kitob
    return eng_yaxshi


def sababini_ayt(kitob, janr, eng_kop_bet):
    print("Tavsiya:", kitob["nomi"], "| ball:", ball(kitob, janr, eng_kop_bet))
    if kitob["janr"] == janr:
        print("- janri mos")
    if int(kitob["bet"]) <= eng_kop_bet:
        print("- hajmi mos:", kitob["bet"], "bet")
    print("- bo'sh nusxa:", bosh_nusxa(kitob))
```

```python
    elif tanlov == "5":
        janr = input("Janr: ")
        eng_kop_bet = int(input("Ko'pi bilan necha bet: "))
        sababini_ayt(tavsiya(kitoblar, janr, eng_kop_bet), janr, eng_kop_bet)
```

Tavsiya natijalari: fantastika, 200 bet → «Robotning kundaligi», 3 ball; tarix, 200 → «Ipak yo'lida bir kun», 3 ball («Tangalar nima deydi» ham 3 ball, ro'yxatda birinchi turgani chiqadi); ilmiy, 150 → «Nega osmon ko'k», 3 ball. Qoida adashadigan holat: fantastika, 150 → «Soat ichidagi shahar», 2 ball, lekin u 312 bet.

58-dars, `ortacha.py` — tayyor koddagi ikki xato: son o'rniga matn va siklning ichida turgan `return`. Birinchisi `TypeError` beradi. Faqat u tuzatilsa, dastur 15.333… chiqaradi (184 ÷ 12): xato xabari yo'q, natija noto'g'ri. To'g'ri javob — 190.0.

```python
def ortacha_bet(kitoblar):
    jami = 0
    for kitob in kitoblar:
        jami = jami + kitob["bet"]
        return jami / len(kitoblar)
```

60-dars, nazoratdagi kod, A variant: bo'sh nusxalar jami. Ikki xato — boshlang'ich 1 va `int()` siz qolgan `kitob["band"]`. To'g'ri javob — 23, faqat `int()` qo'yilsa — 24. B variant — `bet_jami`: xuddi shu ikki xato, siklda `jami = jami + kitob["bet"]`. To'g'ri javob — 2 280, faqat `int()` qo'yilsa — 2 281.

```python
def bosh_jami(kitoblar):
    jami = 1
    for kitob in kitoblar:
        jami = jami + int(kitob["nusxa"]) - kitob["band"]
    return jami
```

## Yakuniy loyiha bosqichlari

Uch kishilik jamoa maktab yoki mahalladagi bitta foydali ish uchun kichik mahsulot yasaydi. Tarkibi: ishlaydigan dastur yoki sayt; kamida 10 qatorli ma'lumot jadvali; diagrammali plakat; sinov varag'i; sun'iy intellekt ishtiroki varag'i; besh slayd. Ma'lumotda real odam ismi, surati va telefoni bo'lmaydi.

| Mashg'ulot | Loyihaning qaysi qismi tayyorlanadi | Natija qanday ko'rinadi |
|---|---|---|
| 8, 16, 24 | dastur namunalari: so'rash, o'yin, menyu va qidiruv | `reja.py`, `sonni_top.py`, `yordamchi.py` |
| 32, 35 | sayt namunasi | uch sahifa, uslub fayli, test va o'yin |
| 40–48 | plakat, belgi, diagramma va slayd namunasi | `plakat.pdf`, `belgi.png`, `infografika.png`, `taqdimot.odp` |
| 56, 59 | sababi aytiladigan tavsiya, halollik varag'i | `yordamchi.py` 2-nusxa, `ai_ishtiroki.txt` |
| 60 | muammolar ro'yxati (uy vazifasi) | uch muammo: kimga, hozir qanday |
| 61, 62 | muammo, rollar, talablar | bir gap; beshta talab, uch daraja |
| 63 | reja va qog'oz maket; jadval va plakat ham alohida vazifa | 8–12 vazifa, egasi bilan; sinovchi uyda jadval uchun 10 qator yig'adi |
| 64 | dasturchi — asosiy ish; sinovchi — ma'lumot jadvali (Calc); dizayner — diagramma va plakat qoralamasi | bitta asosiy ish boshidan oxirigacha ishlaydi; `malumot.ods`, 10 qator; `loyiha_plakati.xcf` |
| 67 | foydalanuvchi sinovi | `sinov_varagi.ods`, beshta kamchilik |
| 68 | ikkinchi nusxa; dizayner diagrammali plakatni tugatadi, sinovchi sun'iy intellekt ishtiroki varag'ini to'ldiradi | uchta kamchilik tuzatilgan; `loyiha_plakati.pdf`, `ai_ishtiroki.txt` |
| 69, 70 | taqdimot va sinov himoyasi | besh slayd, 6 daqiqa, zaxira reja |
| 72 | himoya | 12 daqiqa, har a'zo gapiradi |

Mavzu topolmagan jamoaga: mahalla sport maydonining bo'sh soatlari; maktab to'garaklaridan menga mosi; topilgan buyumlar javoni; maktab bog'ini sug'orish navbati; «Kitob javoni»ning davomi. Bir guruhda mavzu takrorlanmaydi.

Rollar: dasturchi, dizayner, sinovchi. Kompyuterdagi 10 + 20 daqiqa shunday bo'linadi:

| Dars | Rol | Tanaffusgacha, 10 daqiqa | Tanaffusdan keyin, 20 daqiqa |
|---|---|---|---|
| 64 | dasturchi | asosiy ishni avvalgi fayllardan yig'adi | asosiy ishni oxirigacha ishlatadi |
| 64 | sinovchi | uyda yig'ilgan 10 qatorni `malumot.ods` ga kiritadi, fleshkada dizaynerga beradi | asosiy ishni uch qiymatda sinaydi, xatoni dasturchi bilan tuzatadi |
| 64 | dizayner | plakat foni va sarlavhasini qo'yadi | jadvaldan diagramma chizadi va qoralamaga joylaydi |
| 67 | uchalasi | 1-aylana: biri keyingi jamoa mahsulotini sinaydi, biri o'z mahsuloti yonida jim kuzatib yozadi, biri yozuvlarni `sinov_varagi.ods` ga kiritadi | 2- va 3-aylana, 10 daqiqadan, vazifalar almashadi: har mahsulotni boshqa jamoaning uch a'zosi sinaydi |
| 68 | uchalasi | har kim bitta kamchilikni o'zi tuzatadi | dasturchi fleshka orqali `2-nusxa` ni yig'adi; sinovchi qayta sinaydi, o'zgarishlar ro'yxati bilan birga `ai_ishtiroki.txt` ni to'ldiradi (yordam olinmagan bo'lsa, shunday yoziladi), fayl `2-nusxa` ichida turadi; dizayner plakatni tugatib, PDF qiladi |

**Ikki kishilik jamoa.** Guruh uchga bo'linmasa, bir yoki ikki jamoa ikki kishilik bo'ladi: 10 = 3 + 3 + 2 + 2; 11 = 3 + 3 + 3 + 2; 13 = 3 + 3 + 3 + 2 + 2; 14 = 3 + 3 + 3 + 3 + 2. Unda dasturchi va dizayner bor, sinovchi ishi bo'linadi. Loyiha tarkibi va ballar hamma jamoada bir xil.

- **63- va 64-darslar:** 10 qatorni uyda dizayner yig'adi va 64-darsning birinchi 10 daqiqasida `malumot.ods` ga o'zi kiritadi. Plakat fonini tayyor `plakat_qolip.xcf` dan oladi. Asosiy ishni uch qiymatda dasturchi sinaydi.
- **67-dars:** kuzatuvchi yozuvni `sinov_varagi.ods` ga o'zi kiritadi. Uchinchi sinovchi o'rnida o'qituvchi bo'ladi, 3-aylanada. Guruhda ikki kishilik jamoa ikkita bo'lsa, o'qituvchi biri uchun 2-, ikkinchisi uchun 3-aylanada sinaydi: bir vaqtda ikki joyda turolmaydi.
- **68-dars:** tanaffusgacha har kim bittadan kamchilikni tuzatadi. Tanaffusdan keyin dasturchi uchinchisini tuzatadi, `2-nusxa` ni yig'adi va qayta sinaydi. Dizayner plakatni tugatadi, o'zgarishlar ro'yxati va `ai_ishtiroki.txt` ni to'ldiradi.

Himoya bahosi: jamoa — 60 ball (ishlashi 20, ma'lumot va plakat 15, sinov va tuzatish 15, taqdimot 10), shaxsiy — 40 ball (o'z qismini tushuntirish 15, savolga javob 10, jamoadagi hissasi 5, yo'l xaritasi va kasbni asoslash 10). Yo'l xaritasi 67-darsda yozma topshiriladi va himoyagacha baholanadi: kasb tanlovi o'z ishi bilan asoslangan — 5, olti oyning har biriga aniq ish yozilgan — 5. Himoyadagi 4 daqiqada har a'zoga o'z qismi bo'yicha bittadan savol beriladi.

## Xavfsizlik chegaralari

| O'rgatiladi | O'rgatilmaydi | Shunday holat chiqsa |
|---|---|---|
| kompyuterni yoqish va menyudan o'chirish, fleshka va telefonni o'qituvchi ruxsati bilan ulash | ulash, uzish, blokni ochish (manba: 5, 157-band) | kuyindi hidi yoki uchqun chiqsa, hech kim tegmaydi, o'qituvchi tokni uzadi; yong'inda — 112 (manba: 34) |
| parol iborasini o'ylab topilgan namunada tuzish | haqiqiy parolni yozish, aytish, begona akkauntni ochishga urinish | varaq yirtiladi, o'quvchiga parolini uyda almashtirish aytiladi |
| firibgar xabar va ta'qibni tanish | havolani «sinab ko'rish», javob yozish, soxta xabar yasash | havola ochilmaydi, dalil saqlanadi, kattaga aytiladi |
| ta'qib haqida ishonchli kattaga aytish | sinfda birovning voqeasini ismi bilan muhokama qilish | o'qituvchi alohida gaplashadi, markaz rahbariga aytadi; zo'ravonlik holati bo'yicha Ijtimoiy himoya milliy agentligiga va ichki ishlar organiga darhol xabar beriladi (manba: 7, 11- va 27-moddalar) |
| ismsiz so'rovnoma o'tkazish | ism, telefon, manzil, sog'liq, oila daromadini so'rash | savol o'chiriladi, varaq yo'q qilinadi |
| rasmni o'zi chizish, buyumni suratga olish | odam surati, birovning rasmini manbasiz olish | rasm almashtiriladi, `manbalar.txt` tuzatiladi |
| sun'iy intellekt javobini tekshirish, belgi rasmlaridan model o'rgatish | o'zi akkaunt ochish, yuz yoki ovozdan model o'rgatish, soxta surat va ovoz yasash | ish to'xtatiladi, namunalar o'chiriladi |
| o'z dasturini sinash | birovning dasturi yoki saytiga ruxsatsiz kirish, zararli kod | dars to'xtatilib, sababi tushuntiriladi |

Tayyor ogohlantirishlar — «Xavfsizlik» blokida aynan shu matn turadi:

| Matn | Qaysi darslarda |
|---|---|
| Simlarga va ulanish joylariga tegmang, ho'l qo'l bilan ishlamang. Kuyindi hidi chiqsa, hech narsani ushlamang, o'qituvchini chaqiring. | 1, 2, 12 |
| Ekran ko'zdan 60–70 sm uzoqda tursin. O'qituvchi belgi bersa, terishni to'xtating: uzoqqa qarang, ko'zingizni yumib oching, yelkangizni bo'shating. | hamma darsda |
| Haqiqiy parol, telefon va manzilni yozmang. Mashqda faqat o'ylab topilgan ma'lumot ishlatiladi. | 5, 7, 10, 12, 54 |
| Sizga yomon xabar yozishsa, bu sizning aybingiz emas. Javob yozmang, ekranni saqlab qo'ying va o'zingiz ishongan kattaga ayting yoki 1246 ga qo'ng'iroq qiling. | 10, 57 |
| Odam surati, ismi va ovozini plakat, sahifa yoki modelga qo'ymang: o'zingizniki bo'lsa ham. | 26, 38–40, 43, 52, 61–72 |
| Sun'iy intellekt ishonch bilan xato aytishi mumkin. Har gapga dalil toping, shaxsiy ma'lumot yozmang, yordam olganingizni ochiq ayting. | 49–60, 64, 68 |

Ota-ona bilan: rozilik varag'i 1-darsgacha imzolanadi (manba: 6, 21-modda), 18 yoshga to'lgan o'quvchi uni o'zi imzolaydi. Unda davomat, dars videosi va natija varag'i alohida belgilanadi. O'qituvchi o'quvchi bilan faqat guruhda yoki ota-ona ishtirokida yozishadi. Darsda telefon o'chiq va sumkada turadi, faqat 39-darsda ulanadi (markaz qoidasi). Dars videosi kamerasi ekran va yuzlarni yaqindan olmaydi. 72-darsdan keyin o'quvchi papkasini fleshkadan o'ziga oladi, sinf kompyuteridagi nusxa Savat bilan birga o'chiriladi.

10-darsdagi sakkiz kartochka. Har biriga bir yoki ikki belgi qo'yiladi: «javob beraman», «javob bermayman», «kattaga aytaman». Jadval — javoblar kaliti; «tarqatmayman» va «javob yozmayman» uchun ham «javob bermayman» belgisi qo'yiladi.

| Vaziyat | To'g'ri qaror |
|---|---|
| Sinfdoshi kitob nomini so'radi | javob beraman |
| O'qituvchi guruhda dars vaqtini yozdi | javob beraman |
| «Planshet yutdingiz, havolani bosing» | javob bermayman |
| Do'stining akkauntidan: «Kodni ayt» | javob bermayman, do'stimga qo'ng'iroq qilaman |
| «Men Saodat opaman, parolingni yubor» | javob bermayman, kattaga aytaman |
| O'yinda notanish odam maktabi va uydan chiqish vaqtini so'radi | javob bermayman, kattaga aytaman |
| Guruhda bir bolaning suratiga laqab yozib tarqatishdi | tarqatmayman, kattaga aytaman |
| O'zi haqida yolg'on yozishdi | javob yozmayman, dalilni saqlayman, kattaga aytaman |

Bolalar uchun ishonch telefoni — 1246, tunu kun (manba: 35). Raqam 10-darsda aytiladi, uydagi «besh internet qoidasi» varag'iga yoziladi va 57-darsda takrorlanadi. Hayotga xavf bo'lsa — 112 (manba: 34).

## Har modul bo'yicha eslatma

### 1-modul. Kirish, raqamli xavfsizlik va birinchi dasturlar (1–12-mashg'ulotlar)

| Dars | «Kitob javoni»dagi vaziyat | Faol usul | Fayl yoki natija |
|---|---|---|---|
| 1 | Saodat opa kutubxonaga raqamli yordamchi so'radi, Abror birinchi uch qatorni ishga tushiradi | juftlikda: biri bajaradi, biri qadam varag'ini belgilaydi | `salom.py` |
| 2 | to'rt kishining fayllari bitta ish stolida aralashib ketdi | vaziyat tahlili: «oxirgi_yangi2» qaysi fayl | `Ism_loyiha` papkasi |
| 3 | Ruxshona kitob belgisini chizadi, lekin kompyuter «taxminan»ni tushunmaydi | o'yin: bir o'quvchi «robot», sherigi buyruq beradi | `chizma.py` |
| 4 | Abror «Kitob haftaligi» e'lonini terdi, uch qatori ishlamadi | xato ovi: juftlik uch xatoni navbat bilan topadi | `elon.py` |
| 5 | yordamchi kelgan o'quvchidan ism va janrni so'raydi | rolli o'yin: «dastur» va «foydalanuvchi» | `tanishuv.py` |
| 6 | Zilola 184 betlik kitobni kuniga 20 betdan o'qimoqchi | juftlikda: biri daftarda, biri dasturda hisoblaydi | `hisob.py` |
| 7 | kutubxona kompyuterining paroli monitorga yopishtirilgan ekan | guruhda oltita namuna parolni kuchiga qarab terish | buyruq oynasidagi hisob |
| 8 | Saodat opaning birinchi buyurtmasi: har o'quvchiga o'qish rejasi | kichik loyiha; sherigi uch kitobda sinaydi | `reja.py` |
| 9 | guruhga xabar keldi: «Ertadan hamma maktab kutubxonasi yopiladi» | tergov: guruh to'rt savolga dalil yig'adi | manba varag'i |
| 10 | Sanjarga «Saodat opa» nomidan parol so'ragan xabar keldi | uch kishilik guruhda sakkiz kartochkaga qaror belgisini qo'yish | vaziyat kartochkalari |
| 11 | kutubxona ro'yxati shu paytgacha daftarda turgan | juftlikda: biri o'qiydi, biri kiritadi, keyin o'zaro tekshiruv | `kitoblar.ods`, `kitoblar.csv` |
| 12 | Saodat opa so'raydi: boshlangan kitob qachon tugaydi | yakka nazorat | `nazorat_1/qolgan.py` |

- **Albatta kiradi:** yo'l-yo'riq va imzo, tanishuv, ikki savolli so'rovnoma (kod yozganmisiz, nimani yasamoqchisiz), yo'l-yo'riq 10 daqiqa (12 kishidan katta guruhda yarmi so'rovnoma to'ldiradi, keyin almashadi), tanaffusgacha har kimning dasturi ishlagan bo'ladi (1); nomlash qoidasi, `Ctrl+S`, fleshkani menyudan chiqarish (2); `forward`, `left`, `right` (3); xato xabarining oxirgi qatorini o'qish; 2027-yil 22-apreldan o'zbek lotin yozuvida to'rt harf almashadi (manba: 33), hozircha amaldagi imloda yozamiz (4); `input`, `print` da vergul (5); `int`, `//`, `%` (6); ikki bosqichli himoya qayerda yoqilishi (7); `math.ceil`, `f"..."`, `#` bilan izoh (8); to'rt savol (9); ishonchli katta va 1246 (10); saralash, avtofiltr, CSV saqlash: UTF-8, vergul (11).
- **Boshqa modulga qoldiriladi:** shart va sikl — 13–17-darslarga, shuning uchun `reja.py` da ular yo'q; `random` — 15-darsga; formula va diagramma — 45-darsga; soxta surat va ovoz — 57-darsga.
- **Ko'p qiynaladigan joy:** bosh va kichik harf farqi (`Print` ishlamaydi) — xabardagi so'z birga o'qiladi. Matn bilan son qo'shilishi — `int()` qayerga qo'yilishi rang bilan ko'rsatiladi. Fayl qayerga saqlangani esdan chiqadi — saqlashdan oldin papka nomi aytiladi. Toshbaqa oynasi yopilmaguncha dastur tugamaydi.
- **Oraliq nazorat:** 12-mashg'ulot, 55 daqiqa. 10 savol: xavfsizlik va shaxsiy ma'lumot — 5, ish joyi va fayl — 2, kod o'qish — 3. Topshiriq: `nazorat_1` papkasi va `qolgan.py`, `reja.py` ga qarash mumkin.
- **Yosh guruhlari:** 15 yoshlilarga misol o'yin va sportdan, 17–18 yoshlilarga ish hujjati va kelgusi o'qishdan. Tez tugatganlar natijani haftada ham chiqaradi. 10–14 yosh — pastdagi jadval.

### 2-modul. Python: o'yin va kutubxona yordamchisi (13–24-mashg'ulotlar)

| Dars | «Kitob javoni»dagi vaziyat | Faol usul | Fayl yoki natija |
|---|---|---|---|
| 13 | katta kitob ta'tilga, ixchami hozirga tavsiya qilinadi | jonli shart: sinf ikki tomonga bo'linadi | `hajm.py` |
| 14 | o'quvchi janrni ham, vaqtini ham aytadi | juftlikda qaror daraxti, keyin kod | `janr.py` |
| 15 | Sanjar o'yin o'ylab topdi, lekin dastur bir marta so'rab to'xtaydi | sinfda qog'oz zar bilan siklni «o'ynash» | `zar.py` |
| 16 | «Kitob haftaligi»ga kelganlar yashirin xatcho'pni topadi | kichik loyiha; stollar almashib, begona o'yinni sinash | `sonni_top.py` |
| 17 | Ruxshona javon rasmini 54 qator buyruq bilan yozib charchadi | taxmin qiling: ekranda nima chiqadi | `javon.py` |
| 18 | o'n ikki kitobga o'n ikki o'zgaruvchi ochib bo'lmaydi | raqamli kartochkalar bilan jonli ro'yxat | `royxat.py` |
| 19 | o'quvchi nomini to'liq eslamaydi: «shah… degan kitob» | juftlikda qatorma-qator izlash jadvali | `qidiruv.py` |
| 20 | bir xil hisob uch joyda yozilgan, bittasini tuzatish esdan chiqdi | kartochka o'yini: kirish va natijani juftlash | `funksiya.py` |
| 21 | Saodat opa «javonda bormi?» degan savolga javob kutyapti | qog'oz kartochkani kodga aylantirish | `kartochka.py` |
| 22 | 11-darsdagi jadval endi dasturga kerak | juftlikda: fayldagi qatorni lug'atga «tarjima» qilish | `fayldan.py` |
| 23 | to'rt bo'lak kod bitta yordamchiga birlashadi | sinov varag'i bilan o'zaro tekshiruv | `yordamchi.py`, 1-nusxa |
| 24 | Saodat opa to'rtinchi buyruqni so'radi | yakka nazorat | `nazorat_2` papkasi: `yordamchi.py`, `kitoblar.csv` |

- **Albatta kiradi:** `if`, `else`, `>`, `==`, ichkariga surish; blok-sxema: romb — savol, to'rtburchak — ish (13); `elif`, `and`, `or` (14); `while`, `random.randint`, cheksiz siklni to'xtatish (15); `for … in range()` (17); `append`, `len`, 0 dan sanash (18); `in`, `lower()` (19); `def`, `return` (20); lug'at (21); `import csv`, `with open`, `DictReader` — tayyor uch qator sifatida, har so'zi tushuntiriladi (22); sinov varag'i: oddiy, bo'sh va noto'g'ri javob (23).
- **Boshqa modulga qoldiriladi:** klass, `try`, grafik oyna kursga kirmaydi; faylga yozish — 31-darsga; ball berish — 56-darsga; Telegram bot yasalmaydi: akkaunt kerak.
- **Ko'p qiynaladigan joy:** ichkariga surish yo'qolsa — xatboshi chizig'i qog'ozda qalam bilan chiziladi. `=` va `==` — «ber» va «tengmi?» deb o'qiladi. Fayldan kelgan son aslida matn — `int()` eslatiladi. 23-darsda kod uzun: qolip beriladi, o'quvchi har safar bitta funksiyani to'ldirib, darrov ishga tushiradi.
- **Oraliq nazorat:** 24-mashg'ulot, 55 daqiqa. 10 savol: natijani aytish — 5, xatoni topish — 3, blok-sxema — 2. Topshiriq: 4-buyruqning blok-sxemasi va kodi; natija soni «Nazorat raqamlari»dagidek chiqadi.
- **Yosh guruhlari:** 15 yoshlilar 24-darsda tayyor funksiya sarlavhasidan boshlaydi, 17–18 yoshlilar o'zi yozadi va natijani saralab chiqaradi.

### 3-modul. Veb-sahifa: HTML, CSS va JavaScript (25–36-mashg'ulotlar)

| Dars | «Kitob javoni»dagi vaziyat | Faol usul | Fayl yoki natija |
|---|---|---|---|
| 25 | yordamchi faqat Python bor kompyuterda ishlaydi, sahifa esa har qanday brauzerda ochiladi | taxmin qiling: qaysi teg nimani o'zgartiradi | `index.html` |
| 26 | kutubxona qoidalari devordagi varaqdan saytga ko'chadi | juftlikda: izohni o'qib, rasmni topish | `qoidalar.html` |
| 27 | Zilola katalog sahifasining qolipini tayyorlaydi | qirqma qog'oz: sahifa bo'laklarini joyiga qo'yish | `qolip.html` |
| 28 | uch sahifa uch xil ko'rinyapti | bitta qiymatni o'zgartir va farqni ayt | `uslub.css` |
| 29 | Ruxshona hafta tavsiyalarini kartochkada ko'rsatmoqchi | juftlikda: maketdan o'lchamni o'qib, kodga yozish | `index.html`, `uslub.css` |
| 30 | Saodat opa sahifani telefonida ko'rmoqchi, yozuv esa mayda | uch bekatli sinov: har bekatda bitta tekshiruv | `uslub.css` |
| 31 | 12 kitobni HTML'da qo'lda terish zerikarli, xato ham ko'p chiqadi | bashorat: jadvaldan bitta qator o'chirilsa, sahifada nima bo'ladi | `katalog_yarat.py`, `katalog.html` |
| 32 | Saodat opa saytni o'qituvchilar yig'ilishida ko'rsatadi | ko'rgazma: har ishga bitta aniq maslahat | `sayt` papkasi |
| 33 | sahifaga «Bugun nima o'qiyman?» tugmasi kerak | jonli model: tugma, tinglovchi va ekran rollari | `skript.js` |
| 34 | yangi o'quvchi qoidalarni bilishini o'zi tekshiradi | kodni satrma-satr o'qib, qiymatlar jadvalini to'ldirish | `test.html`, `test.js` |
| 35 | ikkinchi oydagi o'yin endi saytda o'ynaladi | bitta algoritm, ikki til: juftlikda moslash | `oyin.html`, `oyin.js` |
| 36 | Saodat opa «Haftaning kitobi» bo'limini so'radi | yakka nazorat | `nazorat_3` papkasi |

- **Albatta kiradi:** papkani ochish (Open Folder), faylni brauzerda ochish, `lang="uz"`, `charset`; 2027-yil 22-apreldan o'zbek lotin yozuvida to'rt harf almashadi (manba: 33), hozircha amaldagi imloda yozamiz (25); ro'yxat teglari, nisbiy manzil bilan havola va rasm, `alt` (26); `table`, `tr`, `th`, `td`, sahifa qismlari (27); tanlagich, xossa, qiymat, `#` li rang (28); `padding`, `margin`, `border`, `flex` (29); `viewport`, `@media`; uch sinov: telefon kengligi, `Tab` bilan yurish, `Ctrl` va `+` bilan 200 foizga kattalashtirilganda matn kesilmaydi (30); faylga yozish, `replace` (31); `const`, `querySelector`, `addEventListener`, `Math.random()`, `Math.floor()` (33); `let`, `if`, `===`, ichma-ich ro'yxat (34); `Number()` (35).
- **Boshqa modulga qoldiriladi:** saytni internetga joylash kursga kirmaydi: akkaunt kerak va bolaning ishi e'lon qilinmaydi; loyiha ranglari — 41-darsga; harakatli banner — 43-darsga.
- **Ko'p qiynaladigan joy:** saqlanmagan fayl yangilanmaydi — «saqla, yangila» birga aytiladi. Uslub ulanmagan — fayl nomi va papkasi tekshiriladi. JavaScript jim turadi, xabari brauzer konsolida — `F12` ko'rsatiladi. `id` nomi HTML va JavaScript'da bir xil bo'lishi kerak. 34-darsda kod uzun: `test_qolip.html` va `test_qolip.js` beriladi: sahifa, `korsat` va tugma ulanishlari tayyor; o'quvchi `savollar` ro'yxatini va `tekshir` ichidagi shartni yozadi.
- **Oraliq nazorat:** 36-mashg'ulot, 55 daqiqa. 10 savol: teglar — 4, CSS — 3, JavaScript — 3. Topshiriq: kartochka, tugma, ikki xato, tor oynada tekshirish. `test.js` va `skript.js` ga qarash mumkin.
- **Yosh guruhlari:** 15 yoshlilar tayyor kartochkani nusxalab o'zgartiradi; 17–18 yoshlilar kartochkaga saralash yoki qorong'i rang tugmasini qo'shadi.

### 4-modul. Dizayn, media va ma'lumot (37–48-mashg'ulotlar)

| Dars | «Kitob javoni»dagi vaziyat | Faol usul | Fayl yoki natija |
|---|---|---|---|
| 37 | Kitob haftaligiga plakat kerak, eski e'lonni hech kim o'qimagan | besh soniyalik sinov: nima esda qoldi | qog'oz eskiz |
| 38 | Ruxshona matnni surganda fon ham surilib ketdi | shaffof varaqlar bilan qatlam o'yini | `plakat.xcf` |
| 39 | Abror plakatga internetdan rasm olib qo'ydi, muallifi noma'lum | vaziyat tahlili: olti rasm, uch qaror | `rasm` papkasi, `manbalar.txt` |
| 40 | plakat dushanba kuni maktab yo'lagiga ilinadi | kichik loyiha, oxirida ko'rgazma | `plakat.pdf` |
| 41 | sayt ko'k, plakat yashil: bitta loyihaga o'xshamaydi | guruhda rang kartalaridan uslub tanlash | `uslub_varagi.odt` |
| 42 | «Kitob javoni»ga kichik joyda ham taniladigan belgi kerak | uzoqdan tanish: belgi uch metrdan ko'rsatiladi | `belgi.png` |
| 43 | bosh sahifada kitob varaqlanib turadi | juftlikda kadrlar tartibini topish | `banner.gif` |
| 44 | Saodat opa qaysi janrdan kitob olishni bilmoqchi | yomon savolni topib, qayta yozish | `sorovnoma.ods` |
| 45 | 40 o'quvchining javobi jadvalda ko'zga tashlanmaydi | ikki diagrammadan qaysi biri aldayapti | `diagramma.png` |
| 46 | Zilola loyihani maktab direktoriga ko'rsatadi | «oldin va keyin» slaydlarini solishtirish | `taqdimot.odp` |
| 47 | infografika kutubxona eshigiga ilinadi | juftlikda 30 soniyalik o'qish sinovi | `infografika.png` |
| 48 | yana ikki maktab so'rovnoma natijasini plakat qilib so'radi | yakka nazorat, keyin ko'rgazma | `nazorat_4` papkasi |

- **Albatta kiradi:** to'rt tamoyil: e'tibor markazi, kontrast, tekislash, bo'sh joy; 2027-yil 22-apreldan o'zbek lotin yozuvida to'rt harf almashadi (manba: 33), hozircha amaldagi imloda yozamiz (37); XCF — ish fayli, PNG — tayyor rasm (38); manba yozuvi: muallif, nomi, manzil, sana, ruxsat turi (39; manba: 10, 26-modda); A4, chetidan 10 mm bo'sh joy, PDF (40); uch rangning vazifasi: asosiy, urg'u, fon (41); kadr — alohida qatlam, kadr vaqti (43); yo'naltiruvchi savol (44); foiz = qism ÷ jami × 100, ustunli va doiraviy diagramma, noldan boshlanmagan o'q (45); bitta slayd — bitta fikr (46).
- **Boshqa modulga qoldiriladi:** video montaj va ovoz yozish kursga kirmaydi: bolaning yuzi va ovozi yozilmaydi; sun'iy intellekt chizgan rasm — 54- va 57-darslarga; taqdimot nutqi — 69-darsga.
- **Ko'p qiynaladigan joy:** noto'g'ri qatlamda ishlash — har safar tanlangan qatlam nomi aytiladi. Matn ko'payib ketishi — «uch metrdan o'qiladimi?» sinovi. Kompyuter vaqti tugab qolishi — eskiz qog'ozda tayyor bo'lmaguncha dastur ochilmaydi. 43-darsda kadrlar foni tayyor `banner_qolip.xcf` dan olinadi.
- **Oraliq nazorat:** 48-mashg'ulot, 55 daqiqa. 10 savol: muallif huquqi — 4, diagramma — 3, tamoyillar — 3. Topshiriq: fon va uslub tayyor qolipda, o'quvchi diagramma quradi, sarlavha va xulosa yozadi, manba qo'shadi, PNG va PDF qiladi.
- **Yosh guruhlari:** 15 yoshlilar tayyor rang to'plamidan tanlaydi; 17–18 yoshlilar uslubini asoslab beradi va plakatning telefon uchun nusxasini ham tayyorlaydi.

### 5-modul. Sun'iy intellekt: tushunish va tekshirish (49–60-mashg'ulotlar)

| Dars | «Kitob javoni»dagi vaziyat | Faol usul | Fayl yoki natija |
|---|---|---|---|
| 49 | Abror: «Yordamchimizni sun'iy intellekt qilaylik!» Zilola: «U nima o'zi?» | o'nta kartochkani saralash | tushuncha varag'i |
| 50 | Saodat opaga kuniga yigirma marta «Qachon ochiq?» deb qo'ng'iroq qilishadi | «yordamchini adashtir» musobaqasi | `savol_javob.py` |
| 51 | yangi kitob keldi: kichik sinfgami, katta sinfgami | polda chizma: o'quvchilar nuqta bo'lib turadi | `qoshni.py` |
| 52 | model kitob belgisini yulduzdan ajratishi kerak | har juftlik oldindan javobni taxmin qiladi, keyin solishtiradi | sinov jadvali |
| 53 | rasmli qalin kitob kichik sinfga mo'ljallangan, dastur esa «katta sinf» dedi | guruhda «kim tushib qoldi?» tahlili | `qoshni.py`, 2-nusxa |
| 54 | Ruxshona plakat uchun shior variantlarini so'ramoqchi | so'rovni qog'ozda yozish, sherigi maxfiy ma'lumotni qidiradi | so'rov varag'i |
| 55 | yordamchi kutubxona haqida ishonch bilan javob berdi, uch joyida adashdi | tergov: har gapga dalil topish | tekshiruv jadvali |
| 56 | yordamchi endi kitobni o'zi tavsiya qiladi | juftlikda ballni qo'lda hisoblab, dastur bilan solishtirish | `yordamchi.py`, 2-nusxa |
| 57 | Sanjarga «direktor ovozi»da topshiriq keldi | rolli mashq: shoshiltirgan qo'ng'iroqqa javob | namuna kartochkalari |
| 58 | Abror o'rtacha bet hisoblaydigan tayyor kodni tekshirmasdan qo'shib qo'ydi | juftlikda: biri qatorni o'qiydi, biri qiymatni yozadi | `ortacha.py` |
| 59 | jamoa saytga «Nimada yordam oldik» degan bo'lim qo'shadi | qarama-qarshi burchaklar: rozi yoki rozi emas | `ai_ishtiroki.txt` |
| 60 | Saodat opa tekshirilmagan narsani saytga qo'ymaydi | yakka nazorat | `nazorat_5` papkasi: kod fayli, `kitoblar.csv`, `ai_ishtiroki.txt` |

- **Albatta kiradi:** uch guruh: «qoidani odam yozgan» — kalkulyator; «namunadan o'rgangan» — suratdagi yozuvni tanish; «ikkalasi ham bor» — xarita, yo'l hisobi qoida bilan, tirbandlik taxmini namunadan (49); masofa — ikki farq yig'indisi, avval qog'ozda (51); o'rgatish va sinash namunasi alohida bo'lishi, 10 tadan nechtasi to'g'ri (52); namunada yo'q guruh (53); so'rovning to'rt qismi (54); har gapga dalil (55); tavsiya sababi (56); uch belgi: manbasi yo'q, shoshiltiradi, boshqa yo'l bilan tasdiqlanmaydi (57); kod natijasini oldindan aytish (58); halollik varag'i: nimada, qanday, nimani o'zim tekshirdim (59).
- **Boshqa modulga qoldiriladi:** neyron tarmoq hisobi kursga kirmaydi; loyihada yordamchidan foydalanish tartibi — 64-darsga.
- **Ko'p qiynaladigan joy:** «sun'iy intellekt o'ylaydi» degan tasavvur — «namunaga o'xshatadi» deb tuzatiladi. Ishonchli ohang — faktga dalil bo'lmaydi. 51-darsda masofa kodi og'ir tuyuladi: avval polda qadam bilan o'lchanadi.
- **Oraliq nazorat:** 60-mashg'ulot, 55 daqiqa. 10 savol: tushuncha — 4, halollik va maxfiylik — 3, kod o'qish — 3. Topshiriq: besh gapni tekshirish, `bosh_jami` (B variantda `bet_jami`) funksiyasidagi ikki xato, uch qatorli `ai_ishtiroki.txt`.
- **Yosh guruhlari:** 15 yoshlilar 51-darsda tayyor funksiyaga faqat namuna qo'shadi; 17–18 yoshlilar uchinchi belgini (rasm soni) qo'shib ko'radi.

55-darsdagi javob namunasi: «Kutubxonada 12 nomda 45 nusxa kitob bor. Eng uzun kitob — “Eski qal'a xaritasi”, 264 bet. Fantastika kitoblarining yarmi band. Kitob 14 kunga beriladi. Python ro'yxatida birinchi elementning raqami 1». Birinchi va to'rtinchi gap to'g'ri. Xatolar: eng uzuni «Soat ichidagi shahar», 312 bet; fantastikaning 12 nusxasidan 10 tasi band, bu 83,3 foiz; birinchi element raqami 0.

57-darsdagi oltita namuna matn bilan beriladi, soxta surat yoki ovoz yasalmaydi: ikkitasi haqiqiy (maktab saytidagi e'lon; o'qituvchining guruhdagi xabari, telefon orqali tasdiqlandi), to'rttasi soxta («direktor ovozi» kod so'raydi; suratda bo'lmagan voqea; tanish nomidan qarz; «faqat bugun» chegirma).

### 6-modul. Jamoaviy loyiha, kasb tanlash va taqdimot (61–72-mashg'ulotlar)

| Dars | «Kitob javoni»dagi vaziyat | Faol usul | Fayl yoki natija |
|---|---|---|---|
| 61 | har jamoa o'ziga yangi buyurtmachi topadi | muammolar bozori: ovoz berib tanlash | `loyiha_varagi.odt` |
| 62 | Zilola Saodat opadan «Qanday dastur kerak?» emas, «Hozir qanday qilasiz?» deb so'raydi | rolli suhbat: buyurtmachi va jamoa | talablar jadvali |
| 63 | Sanjar qog'oz maketda «ortga» tugmasi yo'qligini topdi | qog'oz maketni «kompyuter» rolida sinash | vazifalar taxtasi |
| 64 | bitta tugma ishlasa ham, foydalanuvchi sinay oladi | rollar bo'yicha bir vaqtda: asosiy ish, jadval, plakat qoralamasi | `1-nusxa` papkasi, `malumot.ods` |
| 65 | to'rt o'quvchiga to'rt xil ish yoqib qoldi | kasb bekatlari: har bekatda bitta vazifa | kasblar jadvali |
| 66 | Ruxshona to'qqiz oylik ishidan uchtasini tanlaydi | juftlikda suhbat: «Bu ishda sen nima qilding?» | `portfolio.odt`, yo'l xaritasi varag'i |
| 67 | sinovda yordam berilmaydi, faqat kuzatiladi | jim kuzatuv: sinovchi ovoz chiqarib o'ylaydi | `sinov_varagi.ods` |
| 68 | hammasini emas, eng muhim uchtasini tuzatamiz | jamoada «tuzatildi — tekshirildi» taxtasi | `2-nusxa` papkasi: `loyiha_plakati.pdf`, `ai_ishtiroki.txt` |
| 69 | internet yo'q, printer band: zaxira rejasi kerak | juftlikda nutq, sherigi vaqtni o'lchaydi | jamoa `taqdimot.odp` fayli |
| 70 | himoyadan oldin har jamoa bir marta «yiqilib» ko'radi | sinov himoyasi: jamoalar juft bo'lib, ikki aylanada | mezon varag'i |
| 71 | to'qqiz oylik ish bo'yicha yakka tekshiruv | yakka test va sinov | `yakuniy_sinov` papkasi |
| 72 | Saodat opa komissiyada mehmon bo'lib o'tiradi | jamoa himoyasi va savol-javob | `Loyiha` papkasi |

- **Albatta kiradi:** muammo gapi «… uchun … qiyin, chunki …» (61); «Hozir qanday qilasiz?» savoli (62); vazifalar taxtasi: qilinadi, qilinyapti, tayyor (63); asosiy ish avval, bezak keyin; 10 qatorli jadval va plakat qoralamasi (64); kasblar jadvali — `04-manbalar.md`, 1-bo'lim, o'qish yo'llari — 6-bo'lim (65); yo'l xaritasida tanlangan kasb va sababi (66); uch vazifali sinov, yordam berilmaydi (67); o'zgarishlar ro'yxati, `ai_ishtiroki.txt`, diagrammali plakat PDF (68); zaxira reja: fleshkadagi nusxa va ekran tasvirlari (69).
- **Boshqa modulga qoldiriladi:** yangi til yoki dastur o'rgatilmaydi, jamoa avvalgi fayllaridan foydalanadi. Daromad va ish va'dasi yozilmaydi.
- **Ko'p qiynaladigan joy:** juda katta g'oya — «uch darsda bitta tugma ishlasin» qoidasi. Bitta odam hamma ishni qilishi — taxtada har kimning ismi bo'lgan kamida uch vazifa turadi. Sinovda yordam berib yuborish — kuzatuvchi faqat yozadi.
- **Oraliq nazorat:** alohida oraliq nazorat yo'q. 71-mashg'ulot — test (40 savol, 60 ball) va tezkor sinov (40 ball); 72-mashg'ulot — himoya. Haqiqiy topshiriqlar `baholash/` papkasida, darsda sinov varianti beriladi.
- **Yosh guruhlari:** 15 yoshlilar menyuli dastur yoki uch sahifali saytdan birini tanlaydi; 17–18 yoshlilar ikkalasini bog'laydi: Python jadvaldan sahifa yaratadi.

### 10–14 yosh guruhiga moslashtirish

Bu yosh 365-son qaror to'garagiga kirmaydi (manba: 1, 28-band), guruh pullik bo'ladi, oxirida guvohnoma beriladi (manba: 3, 9-band, «l»). Kompyuterda 5–9-sinf o'quvchisi uzluksiz 15, jami 30 daqiqa, 4-sinf o'quvchisi 10 va 25 daqiqa ishlaydi (manba: 4, 61- va 62-bandlar), haftasiga 1 soatdan oshmaydi (68-band). 2–5-sinf uchun butun mashg'ulot 60 daqiqadan oshmaydi (manba: 4, 66-band): 10–11 yoshlilar alohida guruh bo'ladi va soat hisobi ular uchun qayta tuziladi. [TEKSHIRILSIN: Scratch'ning internetsiz ilovasi va versiyasi]

| Darslar | 15–18 yosh | 10–14 yosh |
|---|---|---|
| 1–6, 8 | Python'da matn, savol, hisob | Scratch: qahramon gapiradi, «so'ra va kut» bloki, o'zgaruvchi; 8-dars ishi — savol beradigan qahramon |
| 7, 9, 10 | parol, manba, sakkiz vaziyat | o'sha mavzu, to'rt vaziyat, ota-ona bilan bajariladigan uy vazifasi |
| 13–17 | shart, sikl, «Sonni top» | Scratch'da «agar», «takrorla» bloklari; o'sha o'yin 1–20 oralig'ida |
| 18–24 | ro'yxat, funksiya, CSV, yordamchi | Scratch ro'yxati: beshta kitobli maslahatchi; 20–22-darslar o'rniga o'z o'yinini yaxshilash va sinash |
| 25–30, 32 | HTML va CSS | HTML qoladi, CSS faqat rang va o'lcham; bitta sahifa |
| 31, 33–35 | Python katalogi, JavaScript | Scratch'da uch savollik test; JavaScript o'tilmaydi |
| 37–48 | GIMP, so'rovnoma, diagramma | plakat va belgi qoladi; diagramma qog'ozda, so'ng jadval dasturida; infografika uch raqamli |
| 50, 51, 53, 56, 58 | Python'da qoida, eng yaqin qo'shni, tavsiya, kod tekshirish | kartochka va pol o'yini; Scratch'da ikki savolli maslahatchi; kod o'rniga buzilgan bloklarni tuzatish |
| 49, 52, 54, 55, 57, 59 | sun'iy intellekt | o'sha mavzu, qisqa matn, faqat o'qituvchi ekrani va qog'oz |
| 61–72 | sayt yoki dastur, 6 daqiqalik himoya | Scratch loyihasi, juftlikda, 3 daqiqalik ko'rsatish; test 20 savol |

Misollar o'yin, uy hayvoni va multfilmdan olinadi, tushuntirish 7 daqiqadan oshmaydi, har 15 daqiqada harakatli tanaffus bo'ladi. Kasblar darsida malaka darajasi o'rniga «bu odam kuni bilan nima qiladi» hikoyasi beriladi.
