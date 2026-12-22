---
dastur: umumiy
tur: topshiriq
holat: qoralama
yangilandi: 2026-12-22
---

# Topshiriq: dars yozuvchilar qo'shimchalarini umumiy hujjatlarga kiritish

Dars yozuvchi va tekshiruvchilar umumiy hujjatga tegmaydi: topgan narsasini `holat/qoshimchalar/<KOD>-M<NN>.md` ga yozadi. Siz ularni bir yo'la kiritasiz, shunda keyingi darslar to'g'ri asosga tayanadi. Boshqaruvchi qaysi dastur yoki dasturlar ekanini aytadi.

1. O'qing: `umumiy/ishchi-yoriqnoma.md` 1–2- va 4-bo'limlar; shu dasturning `holat/qoshimchalar/` dagi, boshida «Kiritildi» yozuvi yo'q fayllari; keyin hujjatlarning tegishli joylari (butunini emas).
2. Har qatorni o'z joyiga kiriting:
   - `glossariy:` — `qoshimcha/glossariy.md`, alifbo tartibida, shu jadval ustunlari bo'yicha. Atama boshqa dars atamasi bilan bir ma'noda bo'lsa, ikkinchisi qo'shilmaydi. «Birinchi dars» ustuni to'g'rilanadi.
   - `05:` — jadvalga yangi qator yoki bor qatorning «Qayerda ishlatilgan» ustuniga dars. Raqamni `tools/lexmatn.py` bilan rasmiy matndan bir marta tekshiring.
   - `04:` — manbalar jadvalining oxiriga; eski raqamlar o'zgarmaydi. Bor manbaning bandi qo'shilsa, shu qatorga.
   - `06:` — kelishuvning o'ziga. Bitta joydagi o'zgarish boshqa jadvalga ham tegsa, hammasi moslanadi. `01`, `02`, `03` ga ta'sir qilsa, ular ham.
3. Ikki qo'shimcha bir-biriga zid bo'lsa yoki biri rasmiy matnga to'g'ri kelmasa: to'g'risini tanlang va fayl oxiriga bir gap yozing («Kiritilmadi: …, sababi …»).
4. Yozilgan darslarga ta'sir qiladigan o'zgarish bo'lsa (raqam, nom, tartib), o'sha darslardagi joyini ham moslang va `tekshir.py` ni dars papkasida ishga tushiring. Darsning mazmuni qayta yozilmaydi.
5. Kiritilgan har faylning birinchi qatoridan keyin yozing: `> Kiritildi: <sana>`. Fayl o'chirilmaydi.
6. `python3 tools/tekshir.py dasturlar/<papka>` — XATO qolmasin.

Boshqaruvchiga 80 so'zgacha: nechta qator kiritildi, kiritilmagani va sababi, qaysi darslarga tegildi, `tekshir.py` natijasi.
