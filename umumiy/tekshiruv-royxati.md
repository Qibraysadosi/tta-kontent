---
dastur: umumiy
tur: tekshiruv-royxati
holat: qoralama
yangilandi: 2026-12-22
---

# Tekshiruv ro'yxati

Mustaqil tekshiruvchi uchun mezonlar va hukm formati (`TZ.md` 5.8-band). Tekshiruvchi natijani yozgan odamning topshirig'ini ko'rmaydi: faqat natija va shu ro'yxat.

## 1. Qanday tekshiriladi

1. Avval `python3 tools/tekshir.py <papka>` ni ishga tushiring. XATO bo'lsa — 1-band `false`.
2. Fayllarni **o'quvchi va o'qituvchi ko'zi bilan** boshidan oxirigacha o'qing. Sirtdan ko'rib chiqish — tekshiruv emas.
3. Har hisob-kitobni o'zingiz qayta hisoblang. Har test savolini javobiga qaramasdan yeching, keyin solishtiring. `togri` 0 dan sanaladi: 0 — birinchi variant, 1 — ikkinchi, 2 — uchinchi, 3 — to'rtinchi.
4. Shubhali faktni rasmiy manbadan o'zingiz tekshiring (lex.uz uchun `tools/lexmatn.py`).
5. Fayllarni o'zgartirmang. Faqat hukm faylini yozasiz: odatda `tekshiruv.json`, boshqa nomlari 5-, 7- va 8-bo'limlarda. Dars tekshiruvida bitta istisno bor: ildizi umumiy hujjatda (`04`, `05`, `06`, glossariy) bo'lgan xato `holat/qoshimchalar/` ga ham yoziladi (tartibi — `umumiy/topshiriqlar/dars-tekshirish.md`).

**Xolislik.** Maqsad — xato topib berish ham, bekorga to'xtatish ham emas. Kamchilik yozsangiz, u aniq bo'lsin: fayl, joy, nima noto'g'ri, qanday tuzatiladi. «Yaxshiroq yozsa bo'lardi» — kamchilik emas. Hammasi joyida bo'lsa, «otdi» deb yozing; shubhangiz bo'lsa va tekshirib aniqlay olmasangiz, bandni `false` qilib, shubhani yozing.

**Og'irlik darajasi.** Har kamchilikka `ogirlik` qo'yiladi:

- `jiddiy` — o'qituvchi yoki o'quvchiga zarar qiladi: noto'g'ri fakt yoki hisob, xavfsizlik kamchiligi, ikki to'g'ri javobli savol, bajarib bo'lmaydigan topshiriq, ko'chirma, real shaxsiy ma'lumot, yetishmayotgan bo'lim. Bitta jiddiy kamchilik ham shu bandni `false` qiladi.
- `mayda` — tushunishga xalaqit bermaydigan imlo, bitta noqulay gap, atamaning bir joyda boshqacha yozilgani. Bandni `false` qilmaydi, lekin ro'yxatga yoziladi va tuzatiladi. Bitta faylda beshtadan ko'p mayda til xatosi — 7-band `false`.

«O'tdi» hukmi faqat 12 bandning hammasi `true` bo'lganda.

## 2. Dars to'plami uchun 12 band

| № | Band | Nimaga qaraladi | `false` bo'ladi, agar |
|---|---|---|---|
| 1 | Fayllar to'liq | 6 fayl bor, `tekshir.py` xatosiz | fayl yetishmaydi yoki XATO bor |
| 2 | Mavzu rejaga mos | kalendar-rejadagi qator, oldingi va keyingi dars | mavzu boshqa; oldingi dars takrorlangan; keyin kerak bo'ladigan narsa tashlab ketilgan |
| 3 | Natijalar o'lchanadi va o'rgatiladi | «qila oladi» fe'llari; tushuntirish + mashq + tekshiruv bormi | natija e'lon qilingan, lekin darsda mashqi yo'q |
| 4 | Vaqt | daqiqalar yig'indisi 80; amaliyot ulushi; topshiriq shu vaqtga sig'adimi; taqsimot dasturning `06` faylidagi «Dars vaqti» yoki «Vaqt hisobi» jadvalidagidek, u yerda yo'q bo'lsa — `umumiy/shablonlar/README.md` 5-bo'limidagidek, nazorat mashg'ulotida — 8-bo'limidagidek; D da jadval ostida 15 daqiqalik tanaffus aytilgan | yig'indi 80 emas; amaliy yoki aralash darsda amaliyotga 30 daqiqadan kam |
| 5 | Faktlar | manba bor, havola ishlaydi, raqam to'g'ri; `[TEKSHIRILSIN]` o'rinli | manbasiz me'yor yoki raqam; manbada boshqacha yozilgan; hisob xato |
| 6 | Xavfsizlik | bo'lim bor, shu darsning haqiqiy xavflari haqida; 5.4-band qoidalari | bo'lim yo'q, umumiy gap, xavfli ko'rsatma; A5, A6, A9 ning har darsida, A7 va A8 ning kimyoviy vosita yoki sanitariya bo'lgan darsida `mutaxassis_tekshiruvi: shart` yo'q; A6 yoki A9 darsida vakolat chegarasi yoki xavfli belgilar yo'q; A5–A9 da konspekt, uy vazifasi yoki video o'quvchini uyda xavfli ishga chorlaydi |
| 7 | Til | sodda, «siz»lab, imlo, atamalar glossariy va uslub qo'llanmasiga mos | tushunarsiz gaplar, atama har xil, beshtadan ko'p xato |
| 8 | Test | bitta to'g'ri javob, javob konspektdan (ingliz tilida — o'quvchi varag'i yoki tinglash matnidan) topiladi, chalg'ituvchilar ishonarli, ishora yo'q | ikki to'g'ri javob, noto'g'ri kalit, javobi darsda yo'q |
| 9 | Amaliy topshiriq | oddiy sinfda, pasportdagi guruh hajmida (odatda 10–15 kishi, C2–C5 da 10–12), `01-oquv-dasturi.md` 5-bo'limidagi jihoz bilan bajariladi; uy vazifasi uyda bor narsa bilan 30–40 daqiqada bajariladi (D da 20–30) | jihoz yo'q, vaqt yetmaydi, natijasi tekshirib bo'lmaydi |
| 10 | Originallik | darslik yoki sayt matniga o'xshash bo'laklar, tarjima izi | ko'chirma belgisi bor |
| 11 | Shaxsiy ma'lumot | real odam, telefon, manzil, karta, hujjat raqami | bittasi bo'lsa ham bor |
| 12 | Tayyorlik | o'qituvchi qo'shimcha tayyorlanmasdan dars o'ta oladimi: tayanch matn, ko'rsatish qadamlari, javoblar; kamida bitta faol usul bor va qanday o'tkazilishi yozilgan | «o'qituvchi tushuntiradi» deb qoldirilgan joy bor, kerakli namuna yoki javob berilmagan, faol usul yo'q |

**Ingliz tili darslari (C2–C5, D2)** uchun qo'shimcha: inglizcha matn tabiiy va xatosiz; murakkabligi darajaga mos (CEFR); to'rt ko'nikma bor; mashq va erkin nutq birga kamida 35 daqiqa; tinglash skripti savollari javobi bilan; nashr etilgan darslik mashqiga o'xshamaydi. Bular 4-, 5-, 7- va 10-bandlarga kiradi.

**C-dasturlar** uchun: dars ishlanmasida «Moslashtirish» bo'limi aniq (qaysi mashq qanday moslashtiriladi). Umumiy gap bo'lsa — 12-band `false`.

## 3. Hujjatlar to'plami (T1) uchun 12 band

| № | Band | `false` bo'ladi, agar |
|---|---|---|
| 1 | `00`–`06` fayllar va dastlabki glossariy bor, `tekshir.py` xatosiz | fayl yetishmaydi yoki XATO bor |
| 2 | Izchillik: pasport, o'quv dasturi va kalendar-reja bir-biriga mos (modul nomlari, soatlar, natija kodlari) | hujjatlar orasida farq bor |
| 3 | O'qitish natijalari 8–15 ta, o'lchanadigan; har biri kalendar-rejada yakuniy test va imtihondan tashqari kamida ikki mashg'ulotda uchraydi | natija mashg'ulotga bog'lanmagan |
| 4 | Soatlar: kalendar-reja, o'quv-mavzu rejasi va pasport yig'indisi bir xil; nazariya/amaliyot nisbati aytilganidek | yig'indi mos emas |
| 5 | Me'yoriy asos, MMK kodi, standart, manbalar haqiqiy va ochiladi | manba yo'q yoki boshqa narsa haqida; topilmagan narsa «topilmadi» deb yozilmagan; A da sertifikatga yakuniy testdagi 71 balldan boshqa shart qo'yilgan (`umumiy/shablonlar/README.md`, 8-bo'lim) |
| 6 | Xavfsizlik: birinchi modulda; xavfli kasblarda 5.4-band qoidalari va vakolat chegarasi yozilgan | yo'q yoki noto'g'ri |
| 7 | Til rasmiy, sodda, xatosiz; atamalar bir xil | beshtadan ko'p xato |
| 8 | Mavzular ketma-ketligi mantiqiy: oddiydan murakkabga, har mavzu oldingisiga tayanadi; takror yo'q. Modullar 5–8 ta; birinchisi — kirish va xavfsizlik, oxirgisi — yakuniy loyiha, ishga joylashish (D da — kasb tanlash) va imtihon; oxirgisidan boshqa har modul oraliq nazorat bilan tugaydi | keyingi mavzu hali o'rgatilmagan narsaga tayanadi; modul soni yoki o'rni boshqacha, nazorat yo'q |
| 9 | `TZ.md` 3-bo'limdagi majburiy mazmunning har biri kalendar-rejada bor | bittasi ham tushib qolgan |
| 10 | Matn original | ko'chirma belgisi bor |
| 11 | Rekvizitlar `tashkilot.yaml` ga mos; boshqa shaxsiy ma'lumot yo'q | xato yoki qo'shilgan rekvizit |
| 12 | Rahbar chop etib imzolay oladi; dars yozuvchi shu hujjatlar bilan savol bermasdan ish boshlay oladi; C da uch hujjatda (`00`, `01`, `06`) «Moslashtirish» bo'limi bor | bo'sh joylar, noaniq mavzu nomlari, uy vazifasi yo'q; C da «Moslashtirish» yo'q |

## 4. Baholash vositalari (B) uchun 12 band

| № | Band | `false` bo'ladi, agar |
|---|---|---|
| 1 | Fayllar to'liq, `tekshir.py` xatosiz | fayl yetishmaydi yoki XATO bor |
| 2 | Tarkib 369-son qaror 3-ilovasi 17-bandidagi beshta elementga mos | rasmiy element tushib qolgan |
| 3 | Har savol va topshiriq mehnat funksiyasiga bog'langan; hamma funksiya qamralgan | bog'lanmagan yoki qamralmagan funksiya bor |
| 4 | Spetsifikatsiyadagi son, vaqt, ball va qiyinlik taqsimoti bankka mos | farq bor |
| 5 | Talablar manbali (hujjat, band, havola) | taxmin rasmiy talab sifatida yozilgan |
| 6 | Mehnat muhofazasi va xavfsizlik tavsifi bor; amaliy topshiriq xavfsiz | yo'q |
| 7 | Til aniq, bir ma'noli; shakllarda «LOYIHA» belgisi bor | noaniq talab, belgi yo'q |
| 8 | Test savollari: bitta to'g'ri javob, professional daraja, ishora yo'q | xato kalit yoki ikki to'g'ri javob |
| 9 | Amaliy topshiriqni ko'rsatilgan vaqt va jihoz bilan bajarsa bo'ladi; kuzatuv varag'i o'lchanadigan | ekspert bir xil ball qo'ya olmaydi |
| 10 | Matn original | ko'chirma belgisi bor |
| 11 | Shaxsiy ma'lumot yo'q | bor |
| 12 | Ekspert qo'shimcha tushuntirishsiz imtihon o'tkaza oladi | yo'riqnomada bo'shliq bor |

**Bosqichga qarab.** Shu bosqichda yozilishi kerak bo'lmagan narsa bandni `false` qilmaydi. Qo'llanmaydigan bandga `true` qo'yiladi va `tekshiruvchi_izohi` da aytiladi: «8, 9 — T1 da qo'llanmaydi».

| Band | T1 hujjatlari | 1–5-blok | 6-blok va yakun |
|---|---|---|---|
| 1 | `00`, `01`, `02` bor | `bank/blok-<K>.json` va 3 ta topshiriq bor | hamma fayl; jami kamida 300 savol va 15 topshiriq |
| 2 | 17-banddagi 1-, 2-, 4-, 5-elementlar | qo'llanmaydi | beshala element |
| 3 | hamma funksiya rejada bor | blokdagi har savol va topshiriq bog'langan | hamma funksiya qamralgan |
| 4 | spetsifikatsiya yig'indilari to'g'ri | blok `02` dagi songa mos | to'liq bank `02` ga mos |
| 8, 9 | qo'llanmaydi | shu blok bo'yicha | hammasi bo'yicha |
| 12 | blok yozuvchi savol bermasdan ishlay oladi | ekspert topshiriqni izohsiz baholay oladi | ekspert imtihonni o'tkaza oladi |

## 5. Hukm formati

Dars papkasida (yoki dastur, kasb papkasida) `tekshiruv.json`:

```json
{
  "hukm": "otdi",
  "bandlar": {"1": true, "2": true, "3": true, "4": true, "5": true, "6": true, "7": true, "8": true, "9": true, "10": true, "11": true, "12": true},
  "kamchiliklar": [
    {"fayl": "konspekt.md", "joy": "«Qadam-baqadam» bo'limi, 4-qadam", "ogirlik": "mayda", "muammo": "7-band: …", "tuzatish": "…",
     "yamoq": [{"fayl": "konspekt.md", "eski": "fayldagi aynan matn", "yangi": "o'rniga qo'yiladigan tayyor matn"}]}
  ],
  "tekshiruvchi_izohi": "1–2 gap",
  "tekshirildi": "2026-12-22"
}
```

- `hukm` faqat `otdi` yoki `otmadi`. `bandlar` da 12 kalitning hammasi bo'lsin.
- «Otmadi» bo'lsa, `false` bo'lgan har band uchun kamida bitta `jiddiy` kamchilik yoziladi; 7-band uchun beshtadan ko'p `mayda` ham yetadi. `muammo` band raqamidan boshlanadi: «5-band: …». Blok hukmi `bank/tekshiruv-blok-<K>.json` ga yoziladi.
- `joy` — sarlavha nomi, jadval qatori yoki savol `id` si; «butun fayl» deb yozilmaydi.
- `yamoq` — tayyor almashtirish: boshqaruvchi uni skript bilan qo'llaydi (`tools/boshqaruv.py yamoq`). Aniq matn bilan tuzatsa bo'ladigan har kamchilikka yoziladi, jiddiysiga ham; shunda dars tuzatuvchini kutmaydi. Oxirida sinaladi: `python3 tools/boshqaruv.py yamoq <papka> --sinov`, hukm fayli boshqa nomda bo'lsa, `--fayl <nomi>` qo'shiladi.
  - `eski` — fayldan aynan ko'chirilgan bo'lak, faylda bir marta uchraydigan: odatda bitta gap yoki jadval katagi. Qator boshidagi belgilar va qalin yozuv yulduzchalari ham aynan. `yangi` — to'liq tayyor matn. O'chirish kerak bo'lsa, `yangi` bo'sh; qo'shish kerak bo'lsa, `eski` — yonidagi gap, `yangi` — shu gap va davomi.
  - Bitta kamchilik bir necha faylga tegsa, har joyga alohida yamoq. `test.json` da ham shunday, JSON buzilmasin. Ikki kamchilik bitta gapga tegsa, tuzatish bitta yamoqqa yig'iladi.
  - `fayl` — tekshirilgan papka ichidagi yo'l. Papkadan tashqaridagi fayl (darsda — `06-yozuvchi-yoriqnomasi.md`, `qoshimcha/glossariy.md`) yamalmaydi: o'zgarish `tuzatish` da aytiladi, dars tekshiruvida `holat/qoshimchalar/` ga ham yoziladi.
  - `yamaldi` kalitini vosita qo'yadi, tekshiruvchi yozmaydi. U hukmni o'zgartirmaydi: «otmadi» faqat qayta tekshiruvda «otdi» bo'ladi.
  - Katta qayta ishlash kerak bo'lsa (vaqt jadvali, yangi bo'lim, boshqa topshiriq), yamoq yozilmaydi: `tuzatish` da aniq ko'rsatma beriladi, uni yozuvchi bajaradi.

## 6. Qayta tekshiruv

Yamoqlar qo'llanib, qolganini yozuvchi tuzatgach, boshqa tekshiruvchi butun to'plamni qayta ko'radi: avvalgi kamchiliklar tuzatilganini ham, tuzatish yangi xato qo'shmaganini ham. Ikki marta «otmadi» bo'lsa, band `[!]` qilinadi va sababi `JURNAL.md` ga yoziladi.

«Otdi» hukmida qolgan mayda kamchiliklarga avval yamoq qo'llanadi (`tools/boshqaruv.py yamoq`), yamoqsizi `umumiy/topshiriqlar/tuzatish.md` bo'yicha tuzatiladi. Qayta tekshiruv shart emas, faqat `tekshir.py` yana ishga tushiriladi.

## 7. T4 materiallari uchun 12 band

Oraliq nazorat, yakuniy bank va imtihon, baholash mezonlari, `qoshimcha/` va eksport shu jadval bo'yicha tekshiriladi. Faqat bir qismi berilgan bo'lsa (masalan, bitta oraliq nazorat), qo'llanmaydigan bandga `true` qo'yiladi — 4-bo'limdagi «Bosqichga qarab» qoidasi.

| № | Band | `false` bo'ladi, agar |
|---|---|---|
| 1 | Fayllar to'liq, `tekshir.py` xatosiz; bankda kamida 200 savol; eksport maydonlari `TZ.md` 4.9-banddagidek, faqat birinchi ikki dars ochiq | fayl yoki savol yetishmaydi, XATO bor, eksport tuzilmasi boshqacha |
| 2 | Kurs mazmuniga mos: bankda modul ulushi uning soatiga mutanosib, daraja 40/40/20 foiz; glossariy, jihoz va xavfsizlik darslardagi bilan bir xil | ulush yoki daraja mos emas; darsda o'rgatilmagan narsa so'ralgan; ro'yxat darslardan farq qiladi |
| 3 | Har `N` kodi yakuniy test yoki amaliy imtihonda tekshiriladi; modulning har kodi oraliq nazoratda bor | tekshirilmagan kod bor |
| 4 | Ballar yig'indisi 100, vaqt kalendar-rejadagidek va butun guruhga yetadi | yig'indi yoki vaqt mos emas |
| 5 | Faktlar manbali; o'tish sharti `umumiy/shablonlar/README.md` 8-bo'limidagidek | manbasiz me'yor; A da sertifikatga boshqa shart qo'shilgan |
| 6 | Xavfsizlik shu kasbning haqiqiy xavflari haqida, 5.4-band qoidalari bajarilgan | umumiy gap, xavfli topshiriq; A5–A9 da vakolat chegarasi yoki `mutaxassis_tekshiruvi: shart` yo'q |
| 7 | Til sodda, xatosiz; atamalar glossariydagidek | tushunarsiz gaplar, atama har xil, bitta faylda beshtadan ko'p xato |
| 8 | Savollar: bitta to'g'ri javob, chalg'ituvchilar ishonarli; dars testlaridan so'zma-so'z olinmagan | ikki to'g'ri javob, noto'g'ri kalit, ko'chirilgan savol |
| 9 | Topshiriq ko'rsatilgan vaqt va jihoz bilan bajariladi, variantlar teng, ikki baholovchi bir xil ball qo'yadi | vaqt yetmaydi, variantlar qiyinligi har xil, mezonni o'lchab bo'lmaydi |
| 10 | Matn original | ko'chirma belgisi bor |
| 11 | Shaxsiy ma'lumot yo'q, shakllar bo'sh | bor |
| 12 | Komissiya imtihonni qo'shimcha tushuntirishsiz o'tkaza oladi, o'quvchi ish daftarini o'zi to'ldira oladi | javob, namuna yoki tartib yetishmaydi |

Hukm `dasturlar/<papka>/tekshiruv-T4.json` ga, bitta oraliq nazoratniki `dasturlar/<papka>/tekshiruv-oraliq-<N>.json` ga yoziladi (format: 5-bo'lim).

## 8. Ruscha tarjima (T5)

Mazmun o'zbekcha faylda tekshirilgan. Tarjima shu fayl bilan yonma-yon solishtiriladi, qo'llanmaydigan bandlarga `true` qo'yiladi. Band `false` bo'ladi, agar:

- 1 — fayl yetishmaydi yoki sarlavha, jadval qatori, slayd, savol soni o'zbekcha fayldagidan farq qiladi;
- 5 — raqam, sana, band, havola yoki hisob o'zgargan;
- 6 — xavfsizlik yoki vakolat chegarasi haqidagi gap tushib qolgan yoki yumshagan;
- 7 — so'zma-so'z, ruscha tabiiy o'qilmaydigan gaplar ko'p; atama glossariyning «Ruscha» ustunidagidan boshqa;
- 8 — `id`, `togri` yoki variantlar tartibi o'zgargan, tarjimada ikkinchi to'g'ri javob paydo bo'lgan.

Hukm tarjima papkasidagi `tekshiruv.json` ga yoziladi: masalan, `dasturlar/<papka>/ru/darslar/<dars papkasi>/tekshiruv.json`.
