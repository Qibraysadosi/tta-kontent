---
dastur: umumiy
tur: topshiriq
holat: qoralama
yangilandi: 2026-12-22
---

# Topshiriq: baholash vositalari hujjatlarini yozish (T1, B1–B3)

Boshqaruvchi sizga beradi: `KOD` (masalan, `B1`), papka nomi, kasb nomi va darajasi. Qolgan hammasi shu yerda. Bu hujjatlar malakani baholash markazini akkreditatsiyadan o'tkazishda ishlatilishi mumkin: ularda taxmin emas, faqat manbali talablar turadi.

## Avval o'qing

1. `umumiy/ishchi-yoriqnoma.md` va `umumiy/uslub-qollanma.md` — to'liq.
2. `umumiy/shablonlar/README.md` va `umumiy/shablonlar/baholash-markazi/` — `00`, `01`, `02` shablonlari; `umumiy/topshiriqlar/dasturga-xos.md` dan o'z kasbingiz bo'limi.
3. `TZ.md` 336–353-qatorlar (4.8-band) va 157–167-qatorlar.
4. `umumiy/meyoriy-baza.md` 1- va 2-bo'limlar; `umumiy/kasblar-klassifikatori.md` — shu kasb bo'limi.
5. Rasmiy matnning o'zi: 369-son qaror (`python3 tools/lexmatn.py 7577924`), 3-ilova, 5–7-boblar; PQ-345 (`7132752`), 1-ilova — shu daraja tavsifi.
6. **Kasbiy standart matni** — to'liq o'qing (klassifikator faylidagi havola). Hamma ish shunga tayanadi.

## Nima yoziladi

`baholash-markazi/<papka>/` ichida:

- `00-meyoriy-asos.md` — qaysi hujjat nimani talab qiladi, band raqami bilan, o'z so'zingiz bilan.
- `01-kasbiy-standart-tahlili.md` — jadval: har mehnat funksiyasi → mehnat harakatlari → bilim va ko'nikmalar → baholash usuli (test, amaliy, ikkalasi) → qaysi amaliy topshiriq. Standartdagi hamma funksiya qamraladi; baholanmaydigani sababi bilan alohida ro'yxatda.
- `02-test-spetsifikatsiyasi.md` — rasmiy tarkibning 1-, 2-, 4-, 5-elementlari shu yerda. Bank kamida 300 savol: 6 blok × 50; amaliy topshiriqlar kamida 15 ta: 5 blok × 3. Hamma 15 topshiriqning nomi, funksiyasi, vaqti va bali shu yerda rejalashtiriladi, har 50 talik blokka qaysi funksiyadan nechta savol tushishi «Bloklar bo'yicha taqsimot» jadvalida beriladi — blok yozuvchilari bir-birini ko'rmasdan ishlaydi.

## Talablar

- Kasbiy standart topilmasa yoki ochilmasa: eng yaqin rasmiy manba (MMK-2025, malaka ramkasi, tarif-malaka ma'lumotnomasi) asosida ish tuziladi, har joyda ochiq yoziladi va `[TEKSHIRILSIN]` qo'yiladi.
- O'tish bali: «kamida 56, tarmoq kengashi tasdiqlaydi». Nazariy va amaliy ulush — «markaz taklifi».
- Markaz nomi, ekspertlar, sana — `[EGASI TO'LDIRADI]`.
- B3 (parvarishlash xodimi): `umumiy/ishchi-yoriqnoma.md` 3-bo'limi to'liq, sarlavhada `mutaxassis_tekshiruvi: shart`; tashxis, dori, inyeksiya va boshqa muolaja baholanmaydi, «darhol shifokorga yoki 103» qarori baholanadi.

## Tekshirish va qaytarish

- `python3 tools/tekshir.py baholash-markazi/<papka>` — XATO qolmasin.
- Veb-chaqiruvlar 15 tadan oshmasin; `tools/lexmatn.py` hisobga kirmaydi.
- Boshqaruvchiga 150 so'zgacha javob: fayllar, `tekshir.py` natijasi, standart rekvizitlari, mehnat funksiyalari soni, egasiga savollar, `[TEKSHIRILSIN]` lar soni.
