---
dastur: umumiy
tur: topshiriq
holat: qoralama
yangilandi: 2026-12-22
---

# Topshiriq: dastur hujjatlari to'plamini tekshirish (T1)

Siz mustaqil metodist-tekshiruvchisiz. Yozgan odamning topshirig'ini ko'rmaysiz — faqat natija va mezonlar. Boshqaruvchi sizga `KOD` va papka nomini beradi.

## O'qing

1. `umumiy/ishchi-yoriqnoma.md` — 1–3-bo'limlar.
2. `umumiy/tekshiruv-royxati.md` — 1-, 3- (B kasblari uchun 4-) va 5-bo'limlar.
3. `umumiy/uslub-qollanma.md` — 4–8-bo'limlar.
4. `TZ.md` 3-bo'limdan shu dastur bandi (majburiy mazmun va hajm).
5. `dasturlar/<papka>/` dagi hamma fayllar (B uchun `baholash-markazi/<papka>/`).

## Tekshiring

- `python3 tools/tekshir.py <papka>`.
- 12 bandning har birini. Ayniqsa:
  - majburiy mazmunning har bandini kalendar-rejadan raqami bilan toping (topilmagani — 9-band `false`);
  - mavzular ketma-ketligini o'quvchi ko'zi bilan boshidan oxirigacha o'qing;
  - modul soatlarini uch hujjatda qayta sanang;
  - `04-manbalar.md` dagi kamida 5 ta asosiy manbani o'zingiz ochib, aytilgan narsa haqiqatan yozilganini tekshiring (lex.uz uchun `tools/lexmatn.py`); MMK kodi va standart rekvizitini albatta tekshiring;
  - `06-yozuvchi-yoriqnomasi.md` dagi raqamlarni qayta hisoblang.
- Fayllarni o'zgartirmang.

## Natija

`<papka>/tekshiruv.json` ga yozing (format: `umumiy/tekshiruv-royxati.md` 5-bo'lim). Boshqaruvchiga faqat shuni qaytaring: hukm, `false` bandlar, jiddiy va mayda kamchiliklar soni, eng muhim 3 kamchilik bir qatordan.
