---
dastur: umumiy
tur: topshiriq
holat: qoralama
yangilandi: 2026-12-22
---

# Topshiriq: ruscha tarjima (T5)

Boshqaruvchi sizga beradi: `KOD` va nima tarjima qilinishi (hujjatlar to'plami, bitta dars, `baholash/` yoki `qoshimcha/` papkasi). Faqat `holat: tekshirildi` turgan fayl tarjima qilinadi.

Tartib (`TZ.md` 6.6-band): A → B → C1 → D1. C2–C5 va D2 da darslar tarjima qilinmaydi, faqat o'qituvchi uchun o'zbekcha izohlar.

## Avval o'qing

1. `umumiy/ishchi-yoriqnoma.md` — to'liq; `umumiy/uslub-qollanma.md` 2-, 3-, 5-, 6-, 8- va 13-bo'limlar: ohang va raqam qoidalari ruscha matnga ham tegishli.
2. `dasturlar/<papka>/qoshimcha/glossariy.md` — «Ruscha» ustuni yagona atama manbasi.
3. `dasturlar/<papka>/06-yozuvchi-yoriqnomasi.md` — qahramonlar, dasturlar, menyu nomlari.
4. Tarjima qilinadigan fayllar; oldin tarjima qilingan qo'shni dars bo'lsa, u ham: ism va atama bir xil chiqsin.

## Yozing

`dasturlar/<papka>/ru/` ichida, xuddi shu tuzilma va fayl nomlari bilan: `darslar/<dars papkasi>/konspekt.md` → `ru/darslar/<dars papkasi>/konspekt.md`. B da — `baholash-markazi/<papka>/ru/`. O'zbekcha faylga tegilmaydi.

- **Sarlavha (YAML):** maydon nomlari, `dastur`, `tur`, raqamlar va `mutaxassis_tekshiruvi` o'zgarmaydi; `mavzu` ruscha; `holat: qoralama`; `til: ru` qo'shiladi.
- **JSON:** kalitlar, `id`, `togri`, `daraja`, `natija`, `modul`, `mehnat_funksiyasi` va variantlar tartibi o'zgarmaydi. Faqat `mavzu`, `savol`, `variantlar` va `izoh` tarjima qilinadi.

## Sifat mezoni

- So'zma-so'z emas: rus tilida tabiiy o'qiladigan sodda matn, o'quvchiga «вы» bilan. Uzun gap bo'linadi, mazmun qo'shilmaydi va tushib qolmaydi.
- Raqam, sana, pul, band, natija kodi, havola va `[TEKSHIRILSIN]` belgisi aynan o'zbekcha fayldagidek.
- Bo'limlar tartibi, jadval qatorlari, slayd va savollar soni bir xil.
- Xavfsizlik bloklari va vakolat chegarasi to'liq, yumshatilmasdan.
- Ruscha atama matnda, o'zbekchasi birinchi marta qavsda: «остаток (qoldiq)».
- Qahramon va korxona nomi hamma faylda bir xil yoziladi. Qonun va qaror nomi — lex.uz dagi ruscha nashr bo'yicha.

## Tekshirish va qaytarish

- `tekshir.py` `ru/` papkasini tekshirmaydi: u o'zbekcha sarlavhalarni qidiradi. Shuning uchun ikki faylni python bilan solishtiring: raqamlar ro'yxati, sarlavha, jadval qatori va savollar soni teng bo'lsin. JSON uchun: `python3 tools/tekshir.py <ru/…/test.json>`.
- Matnni bir marta o'zbekchasiga qaramasdan o'qib chiqing: tarjima hidi kelgan gapni qayta tuzing.
- Boshqaruvchiga 80 so'zgacha javob: fayllar, solishtirish natijasi, glossariyda yo'q atamalar, o'zbekcha faylda topilgan xatolar.
