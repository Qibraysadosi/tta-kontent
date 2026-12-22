---
dastur: umumiy
tur: topshiriq
holat: qoralama
yangilandi: 2026-12-22
---

# Topshiriq: nazorat va yakuniy materiallarni yozish (A, C, D)

Boshqaruvchi sizga beradi: `KOD` va qism raqami (1-qismda modul raqami `N` ham). Bitta ishchi — bitta qism: qismlar bir-birining fayliga tegmaydi.

| Qism | Fayllar, `dasturlar/<papka>/` ichida | Qachon |
|---|---|---|
| 1 | `baholash/oraliq-<N>.md` | `N`-modul darslari yozilgach, darhol; oxirgi modulda yo'q |
| 2 | `qoshimcha/xavfsizlik.md` | 1-modul darslari bilan birga, T4 da to'ldiriladi |
| 3 | `baholash/yakuniy-test-banki.json`; C2–C5 da `baholash/joylashtirish-testi.json` ham | T4 |
| 4 | `baholash/yakuniy-amaliy.md`, `baholash/baholash-mezonlari.md` | T4 |
| 5 | `qoshimcha/glossariy.md` (to'liq), `qoshimcha/jihozlar.md` | T4 |
| 6 | `qoshimcha/ish-daftari.md`, `qoshimcha/ishga-joylashish.md` | T4 |
| 7 | `eksport/onlinekurs.json` | T4, oxirida |

## Avval o'qing

1. `umumiy/ishchi-yoriqnoma.md` va `umumiy/uslub-qollanma.md` — to'liq.
2. `umumiy/shablonlar/README.md` 2–8-bo'limlar va o'z qismingiz shabloni (`baholash/`, `qoshimcha/`, `eksport/`).
3. `dasturlar/<papka>/`: `00-pasport.md`, `02-kalendar-reja.md`, `06-yozuvchi-yoriqnomasi.md`, `qoshimcha/glossariy.md`.
4. Darslar: 1- va 2-qismda — shu modulning hammasi; 3-, 4-, 6- va 7-qismda — hamma dars, modul-modul (`konspekt.md`, `amaliy.md`; ingliz tilida `oquvchi-varagi.md`); 5-qismda — «Yangi atamalar» va «Kerakli narsalar» bo'limlari.
5. `TZ.md` 4.9-band — 7-qism uchun.

## Sifat mezoni

- Darsda o'rgatilmagan narsa so'ralmaydi. Qahramon, narx va fayl nomi `06-…` dagidek, natija kodi va matni pasportdagidek.
- **1-qism.** Vaqti kalendar-rejaning «Modullar» jadvalidagidek. Modulning har `N` kodi tekshiriladi. Savol va topshiriq shu mashg'ulotning `amaliy.md` va `test.json` fayllaridagining o'zi emas. Javoblar va ball mezoni to'liq.
- **2-qism.** Xavflar shu kurs mashg'ulotlaridan, raqami bilan. Me'yor va birinchi yordam faqat rasmiy manbadan. O'qituvchi birinchi darsda shu fayl bilan yo'l-yo'riq o'tkaza oladi.
- **3-qism.** Kamida 200 savol. Modul ulushi soatiga mutanosib, daraja 40/40/20 foiz: hisobini xulosada yozing. Har `N` kodiga kamida 5 savol. Savol dars testlaridan so'zma-so'z olinmaydi. 50 tadan yozing, hisobli savolni python bilan tekshiring.
- **4-qism.** Ballar yig'indisi 100, vaqt butun guruhga hisoblangan, kamida 3 ta teng variant. O'tish sharti — shablondagi tayyor matn, boshqa chegara qo'shilmaydi.
- **5-qism.** Darslardagi hamma yangi atama glossariyda bor, bitta tushunchaga bitta atama. Jihoz va sarf materiali amaliy ishlardagi ro'yxatlar yig'indisiga teng.
- **6-qism.** Ish daftarida har mashg'ulotga bir bet, konspekt takrorlanmaydi. Ro'yxatdan o'tish va soliq qoidalari rasmiy manbadan, sanasi bilan.
- **7-qism.** Bo'lim va dars nomlari kalendar-rejadagidek, faqat birinchi ikki dars ochiq. Faylni python bilan yig'ing: qo'shtirnoq va qator belgilari buzilmaydi.
- A5–A9: `umumiy/ishchi-yoriqnoma.md` 3-bo'limi, sarlavhada `mutaxassis_tekshiruvi: shart`.

## Tekshirish va qaytarish

- `python3 tools/tekshir.py dasturlar/<papka>` — o'z fayllaringizda XATO qolmasin.
- Veb-chaqiruvlar 6 tadan oshmasin; `tools/lexmatn.py` hisobga kirmaydi.
- Boshqaruvchiga 100 so'zgacha javob: fayllar, `tekshir.py` natijasi, savollar taqsimoti (3-qism), darslarda topilgan zidliklar, `[TEKSHIRILSIN]` lar soni.
