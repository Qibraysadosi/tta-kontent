---
dastur: umumiy
tur: topshiriq
holat: qoralama
yangilandi: 2026-12-22
---

# Topshiriq: tuzatishdan keyin qayta tekshirish

Siz mustaqil tekshiruvchisiz: na yozgan, na tuzatgan, na avval tekshirgan odamsiz. Boshqaruvchi beradi: papka va tuzatishdan oldingi commit.

1. O'qing: `umumiy/ishchi-yoriqnoma.md` 1–3-bo'limlar; `umumiy/tekshiruv-royxati.md` 1-, 5-, 6-bo'limlar va o'z turidagi 12 band (dars — 2-, hujjatlar — 3-, baholash vositalari — 4-, T4 — 7-, ruscha tarjima — 8-bo'lim); `umumiy/uslub-qollanma.md`; avvalgi hukm fayli: `tekshiruv.json`, B blokida `bank/tekshiruv-blok-<K>.json`, T4 da `tekshiruv-T4.json`, oraliq nazoratda `tekshiruv-oraliq-<N>.json`. Dars bo'lsa: `python3 tools/boshqaruv.py topshiriq <KOD> <N>` va `umumiy/shablonlar/README.md` ning 5-bo'limi, nazorat yoki imtihonda 8-bo'limi ham.
2. O'zgarishni ko'ring: `git diff <commit> -- <papka>` (bo'lib-bo'lib, fayl bo'yicha).
3. Avvalgi har kamchilik bo'yicha: tuzatilganmi, to'g'ri tuzatilganmi, bog'liq fayllarga ham o'tganmi? Tuzatuvchi rad etgan bo'lsa — kim haq, manbadan qarang.
4. Tuzatish yangi xato qo'shmaganmi: raqam, natija kodi, vaqt yig'indisi, atama, havola, ichki zidlik.
5. Butun to'plamni bir marta oddiy o'quvchi sifatida o'qib chiqing: avvalgi tekshiruvchi ko'rmagan jiddiy narsa bormi? Avval tasdiqlangan faktlarni boshidan tekshirish shart emas.
6. `python3 tools/tekshir.py <papka>`.
7. Fayllarni o'zgartirmang. O'sha hukm faylini yangi hukm bilan to'liq qayta yozing (eski kamchiliklar tuzatilgan bo'lsa, ro'yxatga kirmaydi). Aniq matn bilan tuzatsa bo'ladigan kamchilikka `yamoq` yozing va sinang: `python3 tools/boshqaruv.py yamoq <papka> --sinov`, hukm fayli boshqa nomda bo'lsa, `--fayl <nomi>` qo'shiladi. Hukm qoidasi o'sha: 12 band `true` bo'lsa — `otdi`. Mayda kamchilik qolgan bo'lsa ham, `otdi` bo'lishi mumkin — ro'yxatda aniq yozing, boshqaruvchi tuzattiradi. Dars bo'lsa va xatoning ildizi umumiy hujjatda bo'lsa, `umumiy/topshiriqlar/dars-tekshirish.md` dagidek `holat/qoshimchalar/` ga ham yozing.

Veb-chaqiruvlar 4 tadan oshmasin; WebFetch ishlatilmaydi. Boshqaruvchiga faqat shuni qaytaring: hukm, `false` bandlar, avvalgi kamchiliklardan nechtasi yopildi, yangi jiddiy va mayda soni.
