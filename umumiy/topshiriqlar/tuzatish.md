---
dastur: umumiy
tur: topshiriq
holat: qoralama
yangilandi: 2026-12-22
---

# Topshiriq: tekshiruvdan keyin tuzatish

Boshqaruvchi sizga papka beradi. Unda hukm fayli bor: `tekshiruv.json` (B blokida `bank/tekshiruv-blok-<K>.json`, T4 da `tekshiruv-T4.json`, oraliq nazoratda `tekshiruv-oraliq-<N>.json`). Hukm «otdi» bo'lsa ham, mayda kamchiliklar tuzatiladi.

1. O'qing: `umumiy/ishchi-yoriqnoma.md`, `umumiy/uslub-qollanma.md`, hukm fayli va kamchilik ko'rsatilgan fayllar. Dars bo'lsa: `python3 tools/boshqaruv.py topshiriq <KOD> <N>` va uning oxirida ko'rsatilgan `06` bo'limlari, `umumiy/shablonlar/README.md` ning 5-, 6-, 8-bo'limlari, tuzatilayotgan faylning shabloni.
2. Har kamchilikni tuzating — jiddiysini ham, maydasini ham. `"yamaldi": true` belgisi bor kamchilik skript bilan tuzatilgan: uni qayta yozmang, faqat matn joyiga tushganini va boshqa fayllarga mosligini ko'ring. Tekshiruvchi adashgan bo'lsa (manba boshqacha desa), tuzatmang va sababini xulosangizda yozing.
3. Bitta joydagi o'zgarish boshqa faylga ta'sir qilsa (raqam, atama, savol javobi), hammasini moslang.
4. Tuzatishda tegilmagan yaxshi joylarni qayta yozmang.
5. `python3 tools/tekshir.py --tuzat <papka>` — XATO qolmasin.
6. Eski hukm faylini o'chirmang va o'zgartirmang: uni qayta tekshiruvchi yangilaydi.

Boshqaruvchiga 80 so'zgacha javob: nechta kamchilik tuzatildi, tuzatilmagani va sababi, `tekshir.py` natijasi.
