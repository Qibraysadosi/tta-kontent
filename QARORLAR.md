# QARORLAR — TTA o'quv kontenti fabrikasi

Har bir qaror: sana, nima, kim qaror qildi (egasi yoki taxmin), nega. Yangi qaror pastga qo'shiladi.

1. **2026-12-22 · egasi.** Doira — to'rt yo'nalishning hammasi: 9 ta vaucher kursi (A), malakani baholash vositalari (B), sun'iy intellekt va ingliz tili (C), o'quvchilar to'garaklari (D).
2. **2026-12-22 · egasi.** Har bir vaucher kursi 120 soat deb olinadi (vaucher guruhi qoidasi: guruh rosa 120 soat, imtihon uchun kamida 60 soat davomat).
3. **2026-12-22 · taxmin.** 120 soat = 60 mashg'ulot × 2 akademik soat (80 daqiqa).
4. **2026-12-22 · taxmin.** Vizajistlik (A7) va ayollar sartaroshligi (A8) — ikki alohida 120 soatlik dastur.
5. **2026-12-22 · taxmin.** C-dasturlar: 40 hafta × 3 mashg'ulot × 2 soat = 240 soat; 24-haftada mustaqil yakunlanadigan bosqich.
6. **2026-12-22 · taxmin.** D-dasturlar: 9 oy, haftasiga 2 × 2 soat = 144 soat; ikki yosh guruhi (10–13, 14–17).
7. **2026-12-22 · taxmin.** A1 intensiv varianti: 40 mashg'ulot × 3 soat (2 oy, haftada 5 kun).
8. **2026-12-22 · egasi.** Repo hozircha ochiq (public); egasi keyin yopiq qiladi. Shu sababli repoga shaxsiy ma'lumot va sirlar yozilmaydi.
9. **2026-12-22 · taxmin.** Til: o'zbek, lotin yozuvi, `o'` va `g'` uchun oddiy apostrof; ruscha tarjima oxirgi bosqichda.
10. **2026-12-22 · taxmin.** A va D yo'nalishlari TTA nomidan, C yo'nalishi XBBA nomidan, B — TTA nomidan (rekvizitlar: `umumiy/tashkilot.yaml`).
11. **2026-12-22 · ishchi (asosiy).** T1 to'plamiga ikki fayl qo'shildi: `06-yozuvchi-yoriqnomasi.md` (doimiy o'quv misoli, dastur va jihozlar, darslar bog'liqligi) va dastlabki `qoshimcha/glossariy.md`. Nega: 60–120 ta darsni turli subagentlar bir vaqtda yozadi, umumiy kelishuvsiz qahramonlar, raqamlar va atamalar har xil chiqadi. Muqobili — faqat `00`–`05` fayllar, lekin unda izchillikni keyin qo'lda tuzatish kerak bo'lardi.
12. **2026-12-22 · ishchi (asosiy).** T0-04 namuna darsi `T1-A3` dan keyin yoziladi: namunadagi natija kodlari va mavzu haqiqiy A3 rejasiga mos bo'lsin. Shu sababli T0-01…03 bilan bir vaqtda T1-A1…A5 boshlandi (ular bir-biriga bog'liq emas).
13. **2026-12-22 · ishchi (asosiy).** `tools/tekshir.py` ga yangi tekshiruvlar qo'shildi (dars daqiqalari yig'indisi, majburiy bo'limlar, natija kodlari pasportga mosligi, aralash harflar, apostrof, shaxsiy ma'lumotga o'xshash raqamlar, o'quv-mavzu rejasi yig'indisi, takror abzaslar). Mavjud tekshiruvlar yumshatilmadi.
14. **2026-12-22 · ishchi (asosiy).** Subagentlar uchun doimiy topshiriqlar `umumiy/topshiriqlar/` da, hammaga umumiy taqiqlar (TZ 8-bo'lim so'zma-so'z) `umumiy/ishchi-yoriqnoma.md` da turadi. Subagentga faqat band kodi va dasturga xos ko'rsatma beriladi. Nega: hamma ishchi (soatlik ham) bir xil qoida bilan ishlasin.
15. **2026-12-22 · ishchi (asosiy).** Tekshiruvchi kamchilikka og'irlik qo'yadi: `jiddiy` — bandni `false` qiladi, `mayda` — qilmaydi, lekin baribir tuzatiladi. Nega: aks holda bitta imlo xatosi butun darsni qaytarib yuboradi yoki, aksincha, mayda xatolar ko'rsatilmay qoladi.
16. **2026-12-22 · ishchi (asosiy).** Yangi alifbo: O'RQ-1184-son Qonun (2026-yil 21-oktabr, https://lex.uz/uz/docs/-8548754) bo'yicha 2027-yil 22-apreldan `o'`, `g'`, `sh`, `ch` o'rniga `ö`, `ğ`, `ş`, `ç` harflari joriy bo'ladi. Materiallar TZ dagidek hozirgi imloda yoziladi; yangi imloga o'tkazish skript bilan bir yo'la qilinadi (T6 ga band sifatida qo'shiladi). Muqobili — darhol yangi imloda yozish, lekin hozir amaldagi qoida eskisi va o'quvchilar shunga o'rgangan.
17. **2026-12-22 · ishchi (asosiy).** Rasmiy matn TZ taxminlaridan ustun (TZ 3.1), shuning uchun: A-dasturlarda yakuniy test o'tish chegarasi 71 ball va davomat chegarasi 50 foiz (527-son nizom, 25-, 29-bandlar); D-dasturlarning asosiy yoshi 15–18 (365-son nizom, 28-band); C1 va C2–C5 bir-biridan mustaqil dasturlar (341-son, 1-ilova, 3-band); B vositalari tarkibi 369-son nizomning 17-bandidagi besh elementga moslanadi, o'tish bali kamida 56 va tarmoq kengashi tasdiqlaydi. Tafsilot: `umumiy/meyoriy-baza.md`.
