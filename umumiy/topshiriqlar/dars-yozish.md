---
dastur: umumiy
tur: topshiriq
holat: qoralama
yangilandi: 2026-12-22
---

# Topshiriq: dars to'plamini yozish (A, C1, D1 — 6 fayl)

Boshqaruvchi sizga beradi: `KOD` va mashg'ulot raqami `N`. Qolgan hammasi shu yerda.

## Avval o'qing

1. `umumiy/ishchi-yoriqnoma.md` va `umumiy/uslub-qollanma.md` — to'liq.
2. `python3 tools/boshqaruv.py topshiriq <KOD> <N>` — mavzu, papka nomi, qo'shni darslar, natija kodlari, o'quv dasturidagi shu mavzu matni, `06` dan shu darsga tegishli qatorlar va yangilanadigan raqamlar. **Fayllar aynan shu ko'rsatilgan papkaga yoziladi.**
3. `dasturlar/<papka>/06-yozuvchi-yoriqnomasi.md` ni to'liq o'qish shart emas: 2-banddagi buyruq oxirida «TO'LIQ O'QILADIGAN BO'LIMLAR» qator oralig'i bilan chiqadi — `Read` ga `offset` va `limit` berib, aynan shularni o'qing. Qolgan jadvallardan darsingizga tegishli qatorlar buyruq chiqishida turibdi; biror kelishuv noaniq bo'lsa, faylda qidiring.
4. `dasturlar/<papka>/04-manbalar.md` — «Manbalar jadvali» va mavzuga oid bo'lim; `01-oquv-dasturi.md` ning 5-bo'limi — jihoz va materiallarning to'liq ro'yxati. Fakt faqat shu manbalardan yoki rasmiy saytlardan.
5. `dasturlar/<papka>/qoshimcha/glossariy.md` — faqat shu mavzu atamalari.
6. `umumiy/namuna-dars/` — sifat namunasi. Tuzilmani va chuqurlikni oling, matnni ko'chirmang. Hajmni undan olmang: u 1-mashg'ulot; me'yor — uslub qo'llanmasining 10-bo'limi.
7. `umumiy/shablonlar/README.md` 3–8-bo'limlar (nazorat yoki imtihon mashg'uloti bo'lsa, 8-bo'lim albatta) va `umumiy/shablonlar/dars/` — shu yozayotgan faylingiz shabloni.
8. Oldingi mashg'ulot papkasi yozilgan bo'lsa, uning `konspekt.md` va `amaliy.md` fayllarini ko'zdan kechiring: takrorlamang, unga tayaning. «Takrorlash» uchun `test.json` faylini va ishlanmaning «Uy vazifasi» bo'limini ham oling.

## Yozing

`dars-ishlanma.md`, `konspekt.md`, `amaliy.md`, `test.json`, `slaydlar.md`, `video-ssenariy.md` — aynan shu 6 fayl. Tarqatma uchun alohida fayl ochilmaydi. O'quvchi ish paytida ishlatadigan jadval yoki karta `amaliy.md` ning «Bosqichlar» bo'limida turadi. O'qituvchi tarqatadigan so'rov, imzo varag'i va kartochkalar `dars-ishlanma.md` ning «Kerakli jihoz va tayyorgarlik» bo'limida, `###` sarlavha ostida to'liq matni bilan yoziladi.

Tavsiya tartib: avval amaliy topshiriq va dars natijasini o'ylang (o'quvchi nima qilib ko'rsatadi), keyin konspekt, keyin dars ishlanma, oxirida slaydlar, test va video.

## Sifat mezoni

- **O'qituvchi ishlanmani ochib, qo'shimcha tayyorlanmasdan dars o'ta oladi.** Tayanch matnda sinfda aytiladigan tayyor gaplar turadi; «o'qituvchi tushuntiradi» deb qoldirilmaydi. Savolning javobi, namuna, hisob — hammasi yozilgan.
- **Konspekt darsga kelmagan odamga ham yetadi.** Qadam-baqadam qism birinchi marta qilayotgan odam uchun: qayerni bosadi, nimani ko'radi, noto'g'ri chiqsa nima qiladi.
- Yangi mavzu o'quvchining tajribasidan boshlanadi: «Buni uyda yoki ishda qanday qilasiz?» Yangi ko'nikma shu darsning o'zida qo'llanadi.
- Misollar `06-…` dagi doimiy o'quv misolidan. Raqamlarni qayta hisoblang.
- Bitta fikr ikki faylda bir xil gap bilan takrorlanmasin: konspekt o'quvchiga, ishlanma o'qituvchiga, video tomoshabinga gapiradi.
- Darsda kamida bitta faol usul: juftlikda ish, vaziyat tahlili, rolli mashq, kichik loyiha — qanday o'tkazilishi aniq yozilgan.
- Test: 4 oson, 4 o'rta, 2 qiyin; kamida 4 savol vaziyatli; javob konspektdan topiladi; to'g'ri variant eng uzuni bo'lib qolmasin. Test uyda, o'zini tekshirish uchun; darsdagi 2–3 savol ishlanmaning «Mustahkamlash» qismida.
- Uy vazifasi kalendar-rejadagidan chetlashmaydi, 30–40 daqiqa (D da 20–30), uyda bor narsa bilan.
- Xavfsizlik bo'limi shu darsning haqiqiy xavflari haqida; umumiy gap yozilmaydi. A5, A6, A9 (to'liq), A7, A8 (kimyo va sanitariya) — `umumiy/ishchi-yoriqnoma.md` 3-bo'limi, sarlavhada `mutaxassis_tekshiruvi: shart`. A6 va A9 ning har darsida «Vakolat chegarasi» va «Xavfli belgilar» ham bor.
- A5–A9: konspekt, uy vazifasi va video o'quvchini uyda xavfli ishga chorlamaydi. Konspektda «Xavfsizlik» bloki qadamlardan oldin turadi.
- C-dasturlar: `## Moslashtirish` bo'limida shu darsning har mashqi bo'yicha aniq yechim (bir qo'l, ovoz bilan kiritish, tugmalar birikmasi, sichqoncha o'rnini bosuvchi usul, jihoz joylashuvi). Tanaffus dars jadvalida alohida qator.

## Tekshiruvda ko'p qaytgan xatolar — oldindan ko'ring

- **Olti faylda bitta yo'l.** Qadamlar tartibi, menyu nomi, atama va javob ishlanma, varaq, konspekt, slayd va videoda bir xil. Ekranda chiqishi mumkin bo'lgan oraliq oyna bittasida aytilsa, hammasida aytiladi.
- **Vaqtni bir kishiga hisoblang.** Juftlik almashishi, qurilma yonishi, yuvish, quritish, imzo chekish, yig'ishtirish ham vaqt oladi. Toq son, 13–15 kishilik guruh va bitta qurilma uchun tartib yozilsin. Navbat tugashiga 2 daqiqa qolganda ulgurmagan odam nima qilishi ham.
- **O'qituvchini ichki faylga yubormang** (`04-…`, `06-…`): kerakli jadval shu darsda yoki `qoshimcha/` da tursin.
- **Konspektni yolg'iz o'qigan odam** qahramonni tanimaydi: birinchi marta bir so'z bilan tanishtiring («do'kon rahbari Gulnora opa»). Darsda tarqatiladigan varaqqa tayansangiz, varaqsiz yo'lini ham ayting.
- **Va'da va ogohlantirish urishmasin.** «Hech narsa buzilmaydi», «o'zi saqlaydi» degan gap shu darsdagi taqiqqa zid chiqmasin.
- **Me'yorning yarmini yozmang.** Bandni oxirigacha o'qing: masalan, tanaffus tushlikdan keyin boshqacha.
- **Xato chiqsa nima bo'ladi?** O'quvchi noto'g'ri tugmani bossa, boshqa menyu ochilsa, uyda xavfli narsa topsa — javobi tayyor bo'lsin.
- **Baho darajalari ustma-ust tushmasin**, qaytarib bajarilgan ish qanday belgilanishi yozilsin: ikki o'qituvchi bir xil baho qo'ysin.
- **«Qiyin» savol** ikki faktni birlashtiradi; javobi konspektda tayyor gap bo'lib turgan savol — oson.
- **Uyga beriladigan narsa aytilsin:** yakun matnida ham, oxirgi slaydda ham (konspekt, test, uy vazifasi).

## Tekshirish va qaytarish

- `python3 tools/tekshir.py --tuzat <dars papkasi>` — XATO qolmasin, asosli OGOH lar tuzatilsin.
- Har faylni bir marta boshidan o'qib chiqing: imlo, takror, bo'sh gaplar.
- Yangi qonun raqami yoki stavka kerak bo'lib qolsa va u `04-manbalar.md` da bo'lmasa: rasmiy manbadan tekshiring, bo'lmasa `[TEKSHIRILSIN: …]`. Veb-chaqiruvlar 6 tadan oshmasin.
- Umumiy hujjatlarga qo'shish yoki tuzatish kerak bo'lgan narsa chiqsa, `holat/qoshimchalar/<KOD>-M<NN>.md` ga yozing (masalan, `A1-M05.md`, `C2-M005.md`; hech narsa bo'lmasa, fayl ochilmaydi). `06` da «xulosasida aytadi» deyilgan narsa ham shu yerga yoziladi. Har qatorda bittadan: `glossariy: atama | ruscha | izoh | o'rniga ishlatilmaydi` (C2–C5 va D2 da `glossariy: inglizcha | o'zbekcha | izoh | o'rniga ishlatilmaydi`); `05: ko'rsatkich | qiymat | manba, band, havola`; `04: yangi manba | havola | nima uchun`; `06: qaysi joy | nima xato yoki yetishmaydi`. Umumiy hujjatlarning o'ziga tegmang: ularni boshqaruvchi har modul oxirida yangilaydi.
- Boshqaruvchiga 50 so'zgacha javob: `tekshir.py` natijasi, `[TEKSHIRILSIN]` lar soni va faqat boshqaruvchi hal qiladigan narsa bo'lsa, o'sha.
