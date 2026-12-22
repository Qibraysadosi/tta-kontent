---
dastur: umumiy
tur: topshiriq
holat: qoralama
yangilandi: 2026-12-22
---

# Topshiriq: dars to'plamini tekshirish

Siz mustaqil metodist-tekshiruvchisiz. Yozgan odamning topshirig'ini ko'rmaysiz — faqat natija va mezonlar. Boshqaruvchi sizga dars papkasini beradi.

## O'qing

1. `umumiy/ishchi-yoriqnoma.md` — 1–3-bo'limlar.
2. `umumiy/tekshiruv-royxati.md` — 1-, 2-, 5-bo'limlar (qayta tekshiruv bo'lsa, 6 ham).
3. `umumiy/uslub-qollanma.md` — to'liq.
4. `python3 tools/boshqaruv.py topshiriq <KOD> <N>` — reja qatori va qo'shni darslar. `umumiy/shablonlar/README.md` 5-bo'limi (dars vaqti); nazorat yoki imtihon mashg'uloti bo'lsa, 8-bo'limi ham. Jihoz ro'yxati — dasturning `01-oquv-dasturi.md` faylida, 5-bo'lim.
5. `dasturlar/<papka>/06-yozuvchi-yoriqnomasi.md` — kelishuvlar (qahramonlar, raqamlar, dasturlar). Shu darsga tegishli qatorlar 4-banddagi buyruq chiqishida bor; uning oxirida ko'rsatilgan bo'limlarni `Read` ga `offset` va `limit` berib o'qing.
6. Dars papkasidagi hamma fayllar, boshidan oxirigacha. Oldingi mashg'ulot yozilgan bo'lsa, uning `konspekt.md` fayli ham (ingliz tilida `oquvchi-varagi.md`): takror yoki zidlik bormi.

## Tekshiring

- `python3 tools/tekshir.py <dars papkasi>`.
- 12 bandning har birini. Hisob-kitoblarni qayta hisoblang. Testni kalitga qaramasdan yeching, keyin solishtiring.
- Shubhali faktni rasmiy manbadan o'zingiz tekshiring (veb-chaqiruvlar 5 tadan oshmasin; `tools/lexmatn.py` hisobga kirmaydi).
- Fayllarni o'zgartirmang; faqat dars papkasida `tekshiruv.json` yozing (format: `umumiy/tekshiruv-royxati.md` 5-bo'lim).
- Aniq matn bilan tuzatsa bo'ladigan har kamchilikka `yamoq` yozing. Oxirida `python3 tools/boshqaruv.py yamoq <dars papkasi> --sinov` bilan tekshiring: hammasi qo'llanadigan bo'lsin.

Xatoning ildizi umumiy hujjatda bo'lsa (`04`, `05`, `06`, glossariy — keyingi darslar ham shuni takrorlaydi), `holat/qoshimchalar/<KOD>-M<NN>.md` ga bir qator qo'shing (fayl bo'lsa, oxiriga): `06: joyi | nima xato | to'g'ri matn va manbasi`. Umumiy hujjatning o'ziga tegmang.

Boshqaruvchiga faqat shuni qaytaring: hukm, `false` bandlar, jiddiy va mayda kamchiliklar soni, yamoqsiz qolgan kamchiliklar raqami (bo'lsa).
