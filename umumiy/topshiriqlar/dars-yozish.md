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
2. `python3 tools/boshqaruv.py topshiriq <KOD> <N>` — mavzu, papka nomi, qo'shni darslar, natija kodlari. **Fayllar aynan shu ko'rsatilgan papkaga yoziladi.**
3. `dasturlar/<papka>/06-yozuvchi-yoriqnomasi.md` — to'liq (doimiy o'quv misoli, dastur va jihozlar, bog'liqlik, chegaralar).
4. `dasturlar/<papka>/00-pasport.md` (jihozlar, baholash) va `04-manbalar.md`. Fakt faqat shu manbalardan yoki rasmiy saytlardan.
5. `dasturlar/<papka>/qoshimcha/glossariy.md` — atamalar.
6. `umumiy/namuna-dars/` — sifat va hajm namunasi. Tuzilmani va chuqurlikni oling, matnni ko'chirmang.
7. `umumiy/shablonlar/dars/` — shu yozayotgan faylingiz shabloni.
8. Oldingi mashg'ulot papkasi yozilgan bo'lsa, uning `konspekt.md` va `amaliy.md` fayllarini ko'zdan kechiring: takrorlamang, unga tayaning.

## Yozing

`dars-ishlanma.md`, `konspekt.md`, `amaliy.md`, `test.json`, `slaydlar.md`, `video-ssenariy.md` — aynan shu 6 fayl.

Tavsiya tartib: avval amaliy topshiriq va dars natijasini o'ylang (o'quvchi nima qilib ko'rsatadi), keyin konspekt, keyin dars ishlanma, oxirida slaydlar, test va video.

## Sifat mezoni

- **O'qituvchi ishlanmani ochib, qo'shimcha tayyorlanmasdan dars o'ta oladi.** Tayanch matnda sinfda aytiladigan tayyor gaplar turadi; «o'qituvchi tushuntiradi» deb qoldirilmaydi. Savolning javobi, namuna, hisob — hammasi yozilgan.
- **Konspekt darsga kelmagan odamga ham yetadi.** Qadam-baqadam qism birinchi marta qilayotgan odam uchun: qayerni bosadi, nimani ko'radi, noto'g'ri chiqsa nima qiladi.
- Misollar `06-…` dagi doimiy o'quv misolidan. Raqamlarni qayta hisoblang.
- Bitta fikr ikki faylda bir xil gap bilan takrorlanmasin: konspekt o'quvchiga, ishlanma o'qituvchiga, video tomoshabinga gapiradi.
- Darsda kamida bitta faol usul: juftlikda ish, vaziyat tahlili, rolli mashq, kichik loyiha — qanday o'tkazilishi aniq yozilgan.
- Test: 4 oson, 4 o'rta, 2 qiyin; kamida 4 savol vaziyatli; javob konspektdan topiladi; to'g'ri variant eng uzuni bo'lib qolmasin.
- Uy vazifasi kalendar-rejadagidan chetlashmaydi, 30–40 daqiqa, uyda bor narsa bilan.
- Xavfsizlik bo'limi shu darsning haqiqiy xavflari haqida; umumiy gap yozilmaydi. A5, A6, A9 (to'liq), A7, A8 (kimyo va sanitariya) — `umumiy/ishchi-yoriqnoma.md` 3-bo'limi, sarlavhada `mutaxassis_tekshiruvi: shart`.
- C-dasturlar: `## Moslashtirish` bo'limida shu darsning har mashqi bo'yicha aniq yechim (bir qo'l, ovoz bilan kiritish, klaviatura yorliqlari, sichqoncha o'rnini bosuvchi usul, tanaffus, jihoz joylashuvi).

## Tekshirish va qaytarish

- `python3 tools/tekshir.py --tuzat <dars papkasi>` — XATO qolmasin, asosli OGOH lar tuzatilsin.
- Har faylni bir marta boshidan o'qib chiqing: imlo, takror, bo'sh gaplar.
- Yangi qonun raqami yoki stavka kerak bo'lib qolsa va u `04-manbalar.md` da bo'lmasa: rasmiy manbadan tekshiring, bo'lmasa `[TEKSHIRILSIN: …]`. Veb-chaqiruvlar 6 tadan oshmasin.
- Boshqaruvchiga 100 so'zgacha javob: papka yo'li, `tekshir.py` natijasi, `[TEKSHIRILSIN]` lar soni, glossariyga qo'shish kerak bo'lgan yangi atamalar, `05-yangilanadigan-raqamlar.md` ga kiritiladigan yangi raqamlar (bo'lsa).
