---
dastur: umumiy
tur: tekshiruv-royxati
holat: qoralama
yangilandi: 2026-12-22
---

# Tekshiruv ro'yxati

Mustaqil tekshiruvchi uchun mezonlar va hukm formati (`TZ.md` 5.8-band). Tekshiruvchi natijani yozgan odamning topshirig'ini ko'rmaydi: faqat natija va shu ro'yxat.

## 1. Qanday tekshiriladi

1. Avval `python3 tools/tekshir.py <papka>` ni ishga tushiring. XATO bo'lsa — 1-band `false`.
2. Fayllarni **o'quvchi va o'qituvchi ko'zi bilan** boshidan oxirigacha o'qing. Sirtdan ko'rib chiqish — tekshiruv emas.
3. Har hisob-kitobni o'zingiz qayta hisoblang. Har test savolini javobiga qaramasdan yeching, keyin solishtiring.
4. Shubhali faktni rasmiy manbadan o'zingiz tekshiring (lex.uz uchun `tools/lexmatn.py`).
5. Fayllarni o'zgartirmang. Faqat `tekshiruv.json` yozasiz.

**Xolislik.** Maqsad — xato topib berish ham, bekorga to'xtatish ham emas. Kamchilik yozsangiz, u aniq bo'lsin: fayl, joy, nima noto'g'ri, qanday tuzatiladi. «Yaxshiroq yozsa bo'lardi» — kamchilik emas. Hammasi joyida bo'lsa, «otdi» deb yozing; shubhangiz bo'lsa va tekshirib aniqlay olmasangiz, bandni `false` qilib, shubhani yozing.

**Og'irlik darajasi.** Har kamchilikka `ogirlik` qo'yiladi:

- `jiddiy` — o'qituvchi yoki o'quvchiga zarar qiladi: noto'g'ri fakt yoki hisob, xavfsizlik kamchiligi, ikki to'g'ri javobli savol, bajarib bo'lmaydigan topshiriq, ko'chirma, real shaxsiy ma'lumot, yetishmayotgan bo'lim. Bitta jiddiy kamchilik ham shu bandni `false` qiladi.
- `mayda` — tushunishga xalaqit bermaydigan imlo, bitta noqulay gap, atamaning bir joyda boshqacha yozilgani. Bandni `false` qilmaydi, lekin ro'yxatga yoziladi va tuzatiladi. Bitta faylda beshtadan ko'p mayda til xatosi — 7-band `false`.

«O'tdi» hukmi faqat 12 bandning hammasi `true` bo'lganda.

## 2. Dars to'plami uchun 12 band

| № | Band | Nimaga qaraladi | `false` bo'ladi, agar |
|---|---|---|---|
| 1 | Fayllar to'liq | 6 fayl bor, `tekshir.py` xatosiz | fayl yetishmaydi yoki XATO bor |
| 2 | Mavzu rejaga mos | kalendar-rejadagi qator, oldingi va keyingi dars | mavzu boshqa; oldingi dars takrorlangan; keyin kerak bo'ladigan narsa tashlab ketilgan |
| 3 | Natijalar o'lchanadi va o'rgatiladi | «qila oladi» fe'llari; tushuntirish + mashq + tekshiruv bormi | natija e'lon qilingan, lekin darsda mashqi yo'q |
| 4 | Vaqt | daqiqalar yig'indisi 80; amaliyot ulushi; topshiriq shu vaqtga sig'adimi | yig'indi 80 emas; amaliy yoki aralash darsda amaliyotga 30 daqiqadan kam |
| 5 | Faktlar | manba bor, havola ishlaydi, raqam to'g'ri; `[TEKSHIRILSIN]` o'rinli | manbasiz me'yor yoki raqam; manbada boshqacha yozilgan; hisob xato |
| 6 | Xavfsizlik | bo'lim bor, shu darsning haqiqiy xavflari haqida; 5.4-band qoidalari | bo'lim yo'q, umumiy gap, xavfli ko'rsatma; 5.4-dagi dasturda `mutaxassis_tekshiruvi: shart` yo'q |
| 7 | Til | sodda, «siz»lab, imlo, atamalar glossariy va uslub qo'llanmasiga mos | tushunarsiz gaplar, atama har xil, beshtadan ko'p xato |
| 8 | Test | bitta to'g'ri javob, javob konspektdan topiladi, chalg'ituvchilar ishonarli, ishora yo'q | ikki to'g'ri javob, noto'g'ri kalit, javobi darsda yo'q |
| 9 | Amaliy topshiriq | oddiy sinfda, 10–15 kishilik guruhda, pasportdagi jihoz bilan bajariladi | jihoz yo'q, vaqt yetmaydi, natijasi tekshirib bo'lmaydi |
| 10 | Originallik | darslik yoki sayt matniga o'xshash bo'laklar, tarjima izi | ko'chirma belgisi bor |
| 11 | Shaxsiy ma'lumot | real odam, telefon, manzil, karta, hujjat raqami | bittasi bo'lsa ham bor |
| 12 | Tayyorlik | o'qituvchi qo'shimcha tayyorlanmasdan dars o'ta oladimi: tayanch matn, ko'rsatish qadamlari, javoblar | «o'qituvchi tushuntiradi» deb qoldirilgan joy bor, kerakli namuna yoki javob berilmagan |

**Ingliz tili darslari (C2–C5, D2)** uchun qo'shimcha: inglizcha matn tabiiy va xatosiz; murakkabligi darajaga mos (CEFR); to'rt ko'nikma bor; tinglash skripti savollari javobi bilan; nashr etilgan darslik mashqiga o'xshamaydi. Bular 5-, 7- va 10-bandlarga kiradi.

**C-dasturlar** uchun: dars ishlanmasida «Moslashtirish» bo'limi aniq (qaysi mashq qanday moslashtiriladi). Umumiy gap bo'lsa — 12-band `false`.

## 3. Hujjatlar to'plami (T1) uchun 12 band

| № | Band | `false` bo'ladi, agar |
|---|---|---|
| 1 | `00`–`06` fayllar va dastlabki glossariy bor, `tekshir.py` xatosiz | fayl yetishmaydi yoki XATO bor |
| 2 | Izchillik: pasport, o'quv dasturi va kalendar-reja bir-biriga mos (modul nomlari, soatlar, natija kodlari) | hujjatlar orasida farq bor |
| 3 | O'qitish natijalari 8–15 ta, o'lchanadigan; har biri kalendar-rejada kamida ikki mashg'ulotda uchraydi | natija mashg'ulotga bog'lanmagan |
| 4 | Soatlar: kalendar-reja, o'quv-mavzu rejasi va pasport yig'indisi bir xil; nazariya/amaliyot nisbati aytilganidek | yig'indi mos emas |
| 5 | Me'yoriy asos, MMK kodi, standart, manbalar haqiqiy va ochiladi | manba yo'q yoki boshqa narsa haqida; topilmagan narsa «topilmadi» deb yozilmagan |
| 6 | Xavfsizlik: birinchi modulda; xavfli kasblarda 5.4-band qoidalari va vakolat chegarasi yozilgan | yo'q yoki noto'g'ri |
| 7 | Til rasmiy, sodda, xatosiz; atamalar bir xil | beshtadan ko'p xato |
| 8 | Mavzular ketma-ketligi mantiqiy: oddiydan murakkabga, har mavzu oldingisiga tayanadi; takror yo'q | keyingi mavzu hali o'rgatilmagan narsaga tayanadi |
| 9 | `TZ.md` 3-bo'limdagi majburiy mazmunning har biri kalendar-rejada bor | bittasi ham tushib qolgan |
| 10 | Matn original | ko'chirma belgisi bor |
| 11 | Rekvizitlar `tashkilot.yaml` ga mos; boshqa shaxsiy ma'lumot yo'q | xato yoki qo'shilgan rekvizit |
| 12 | Rahbar chop etib imzolay oladi; dars yozuvchi shu hujjatlar bilan savol bermasdan ish boshlay oladi | bo'sh joylar, noaniq mavzu nomlari, uy vazifasi yo'q |

## 4. Baholash vositalari (B) uchun 12 band

| № | Band | `false` bo'ladi, agar |
|---|---|---|
| 1 | Fayllar to'liq, `tekshir.py` xatosiz | fayl yetishmaydi yoki XATO bor |
| 2 | Tarkib 369-son qaror 3-ilovasi 17-bandidagi beshta elementga mos | rasmiy element tushib qolgan |
| 3 | Har savol va topshiriq mehnat funksiyasiga bog'langan; hamma funksiya qamralgan | bog'lanmagan yoki qamralmagan funksiya bor |
| 4 | Spetsifikatsiyadagi son, vaqt, ball va qiyinlik taqsimoti bankka mos | farq bor |
| 5 | Talablar manbali (hujjat, band, havola) | taxmin rasmiy talab sifatida yozilgan |
| 6 | Mehnat muhofazasi va xavfsizlik tavsifi bor; amaliy topshiriq xavfsiz | yo'q |
| 7 | Til aniq, bir ma'noli; shakllarda «LOYIHA» belgisi bor | noaniq talab, belgi yo'q |
| 8 | Test savollari: bitta to'g'ri javob, professional daraja, ishora yo'q | xato kalit yoki ikki to'g'ri javob |
| 9 | Amaliy topshiriqni ko'rsatilgan vaqt va jihoz bilan bajarsa bo'ladi; kuzatuv varag'i o'lchanadigan | ekspert bir xil ball qo'ya olmaydi |
| 10 | Matn original | ko'chirma belgisi bor |
| 11 | Shaxsiy ma'lumot yo'q | bor |
| 12 | Ekspert qo'shimcha tushuntirishsiz imtihon o'tkaza oladi | yo'riqnomada bo'shliq bor |

## 5. Hukm formati

Dars papkasida (yoki dastur, kasb papkasida) `tekshiruv.json`:

```json
{
  "hukm": "otdi",
  "bandlar": {"1": true, "2": true, "3": true, "4": true, "5": true, "6": true, "7": true, "8": true, "9": true, "10": true, "11": true, "12": true},
  "kamchiliklar": [
    {"fayl": "konspekt.md", "joy": "«Qadam-baqadam» bo'limi, 4-qadam", "ogirlik": "mayda", "muammo": "…", "tuzatish": "…"}
  ],
  "tekshiruvchi_izohi": "1–2 gap",
  "tekshirildi": "2026-12-22"
}
```

- `hukm` faqat `otdi` yoki `otmadi`. `bandlar` da 12 kalitning hammasi bo'lsin.
- «Otmadi» bo'lsa, `false` bo'lgan har band uchun kamida bitta `jiddiy` kamchilik yoziladi.
- `joy` — sarlavha nomi, jadval qatori yoki savol `id` si; «butun fayl» deb yozilmaydi.

## 6. Qayta tekshiruv

Yozuvchi tuzatgach, boshqa tekshiruvchi butun to'plamni qayta ko'radi: avvalgi kamchiliklar tuzatilganini ham, tuzatish yangi xato qo'shmaganini ham. Ikki marta «otmadi» bo'lsa, band `[!]` qilinadi va sababi `JURNAL.md` ga yoziladi.
