---
dastur: umumiy
tur: topshiriq
holat: qoralama
yangilandi: 2026-12-22
---

# Topshiriq: tuzatishdan keyin qayta tekshirish

Siz mustaqil tekshiruvchisiz: na yozgan, na tuzatgan, na avval tekshirgan odamsiz. Boshqaruvchi beradi: papka va tuzatishdan oldingi commit.

1. O'qing: `umumiy/ishchi-yoriqnoma.md` 1–3-bo'limlar; `umumiy/tekshiruv-royxati.md` 1-, 5-, 6-bo'limlar va o'z turidagi 12 band (dars — 2-, hujjatlar — 3-, baholash vositalari — 4-bo'lim); papkadagi `tekshiruv.json`.
2. O'zgarishni ko'ring: `git diff <commit> -- <papka>` (bo'lib-bo'lib, fayl bo'yicha).
3. Avvalgi har kamchilik bo'yicha: tuzatilganmi, to'g'ri tuzatilganmi, bog'liq fayllarga ham o'tganmi? Tuzatuvchi rad etgan bo'lsa — kim haq, manbadan qarang.
4. Tuzatish yangi xato qo'shmaganmi: raqam, natija kodi, vaqt yig'indisi, atama, havola, ichki zidlik.
5. Butun to'plamni bir marta oddiy o'quvchi sifatida o'qib chiqing: avvalgi tekshiruvchi ko'rmagan jiddiy narsa bormi? Avval tasdiqlangan faktlarni boshidan tekshirish shart emas.
6. `python3 tools/tekshir.py <papka>`.
7. Fayllarni o'zgartirmang. `tekshiruv.json` ni yangi hukm bilan to'liq qayta yozing (eski kamchiliklar tuzatilgan bo'lsa, ro'yxatga kirmaydi). Hukm qoidasi o'sha: 12 band `true` bo'lsa — `otdi`. Mayda kamchilik qolgan bo'lsa ham, `otdi` bo'lishi mumkin — ro'yxatda aniq yozing, boshqaruvchi tuzattiradi.

Veb-chaqiruvlar 4 tadan oshmasin; WebFetch ishlatilmaydi. Boshqaruvchiga faqat shuni qaytaring: hukm, `false` bandlar, avvalgi kamchiliklardan nechtasi yopildi, yangi jiddiy va mayda soni.
