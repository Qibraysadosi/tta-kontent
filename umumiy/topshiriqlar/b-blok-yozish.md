---
dastur: umumiy
tur: topshiriq
holat: qoralama
yangilandi: 2026-12-22
---

# Topshiriq: baholash vositalarining bir blokini yozish (T2, B1–B3)

Boshqaruvchi sizga beradi: `KOD` va blok raqami `K` (1–6).

## Avval o'qing

1. `umumiy/ishchi-yoriqnoma.md` va `umumiy/uslub-qollanma.md` (ayniqsa 11-bo'lim).
2. `umumiy/shablonlar/README.md` 4- va 7-bo'limlar; `umumiy/shablonlar/baholash-markazi/` dagi kerakli shablonlar.
3. `baholash-markazi/<papka>/00`, `01`, `02` — to'liq. Blokka tushadigan funksiyalar va sonlar `02` ning «Bloklar bo'yicha taqsimot» jadvalida. `umumiy/topshiriqlar/dasturga-xos.md` dan — o'z kasbingiz bo'limi.
4. Kasbiy standart matnining shu funksiyalarga oid qismi.
5. Oldingi bloklar yozilgan bo'lsa: ulardagi savol va topshiriq nomlarini ko'zdan kechiring, takrorlamang.

## Nima yoziladi

**1–5-bloklar:**

- 50 test savoli → `baholash-markazi/<papka>/bank/blok-<K>.json` (sxema `03-nazariy-test-banki.json` bilan bir xil; `id`: `<KOD>-NB-` va blok oralig'i: 1-blok 001–050, 2-blok 051–100 …). Umumiy bankni boshqaruvchi skript bilan yig'adi, `03-…json` ga o'zingiz tegmang.
- 3 amaliy topshiriq → `04-amaliy-topshiriqlar/<NN>-<qisqa-nom>.md` (1-blok 01–03, 2-blok 04–06 …), `02` dagi rejaga aynan mos.

**6-blok:** 50 test savoli, `05-baholash-mezonlari.md`, `06-jarayon-hujjatlari/` (4 shakl, hammasida «LOYIHA»), `07-talabgor-qollanmasi.md`, `08-ekspert-qollanmasi.md`.

## Sifat mezoni

- Savollar professional darajada: kamida 60 foizi vaziyatli yoki hisob-kitobli. Yod olingan ta'rif so'raladigan savol 20 foizdan oshmaydi.
- Bitta to'g'ri javob, izohda sababi. To'g'ri variant uzunligi bilan ajralib turmaydi; indekslar teng taqsimlanadi.
- Har yil o'zgaradigan raqamga bog'liq savol yozilmaydi yoki raqam savol shartida beriladi.
- Hisobli savolning javobini python bilan tekshiring.
- Amaliy topshiriq ko'rsatilgan vaqt va jihoz bilan bajariladi; kuzatuv varag'idagi har mezon ko'zga ko'rinadigan harakat yoki natija; ikki ekspert bir xil ball qo'ya oladi; boshlang'ich ma'lumot va to'g'ri natija (kalit) to'liq berilgan.
- Hammasi original: mavjud test to'plamlaridan olinmaydi.
- B3: `umumiy/ishchi-yoriqnoma.md` 3-bo'limi. Tashxis, dori, doza, inyeksiya va boshqa muolajani bajarish so'ralmaydi; vakolat chegarasi va «darhol shifokorga yoki 103» qarori so'raladi.

## Tekshirish va qaytarish

- `python3 tools/tekshir.py baholash-markazi/<papka>` va `python3 tools/tekshir.py baholash-markazi/<papka>/bank/blok-<K>.json` — XATO qolmasin.
- Veb-chaqiruvlar 6 tadan oshmasin.
- Boshqaruvchiga 100 so'zgacha javob: fayllar, `tekshir.py` natijasi, daraja va funksiya bo'yicha taqsimot, `[TEKSHIRILSIN]` lar soni.
