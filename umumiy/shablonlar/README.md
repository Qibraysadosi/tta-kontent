---
dastur: umumiy
tur: shablonlar
holat: qoralama
yangilandi: 2026-12-22
---

# Shablonlar

Har bir fayl turi uchun tayyor skelet. Til va format qoidalari — `umumiy/uslub-qollanma.md`, qabul mezonlari — `umumiy/tekshiruv-royxati.md`; ular bu yerda takrorlanmaydi.

## 1. Qanday ishlatiladi

1. Shablonni 2-bo'limda ko'rsatilgan joyga nusxalang.
2. Front matter qiymatlarini o'z dasturingizga almashtiring (3-bo'lim). `tur` o'zgarmaydi.
3. Burchakli qavs ichidagi matn — `<...>` — ko'rsatma. O'rniga mazmun yoziladi, ko'rsatma faylda qolmaydi: `tekshir.py` qolganini XATO deb belgilaydi.
4. Jadval, ro'yxat va JSON dagi to'ldirilgan qatorlar — namuna. Ular qanchalik aniq yozish kerakligini ko'rsatadi; o'zingizniki bilan almashtiring.
5. Sarlavhalar, jadval ustunlari va qolgan matn tayyor: nomi ham, tartibi ham o'zgarmaydi. Bo'lim faqat shablonning o'zida «o'chiriladi» deyilgan bo'lsa olib tashlanadi.

## 2. Qaysi shablon qaysi faylga

Natija yo'llari dastur papkasi (`dasturlar/<kod>/`) yoki kasb papkasi (`baholash-markazi/<kod>/`) ichida.

### Dastur hujjatlari — `hujjatlar/`

Yozish tartibi jadvaldagidek, yuqoridan pastga.

| Shablon | Natija fayli | Qachon ishlatiladi |
|---|---|---|
| `04-manbalar.md` | `04-manbalar.md` | T1, birinchi: qolgan hujjatlar shunga tayanadi |
| `00-pasport.md` | `00-pasport.md` | T1, manbalardan keyin |
| `02-kalendar-reja.md` | `02-kalendar-reja.md` | T1, asosiy hujjat: dars to'plamlari navbati shundan olinadi |
| `01-oquv-dasturi.md` | `01-oquv-dasturi.md` | T1, reja tayyor bo'lgach; rahbar imzolaydi |
| `03-kompetensiya-matritsasi.md` | `03-kompetensiya-matritsasi.md` | T1, rejadan keyin |
| `05-yangilanadigan-raqamlar.md` | `05-yangilanadigan-raqamlar.md` | T1 da ochiladi, darslar yozilgan sari to'ldiriladi |
| `06-yozuvchi-yoriqnomasi.md` | `06-yozuvchi-yoriqnomasi.md` | T1 oxirida; dars yozuvchi birinchi o'qiydigan fayl |
| `02b-kalendar-reja-intensiv.md` | `02b-kalendar-reja-intensiv.md` | faqat A1 (T2-A1-INT) |
| `metodist-xulosasi.md` | `metodist-xulosasi.md` | T4, hamma dars tayyor bo'lgach (`TZ.md` 5.9-band) |

### Dars to'plami — `dars/` (A1–A9, C1, D1)

Natija: `darslar/M07-<qisqa-nom>/` ichida shu 6 fayl. Qachon: T2 va T3, har mashg'ulotga bitta to'plam.

| Shablon | Kim uchun | Nimaga xizmat qiladi |
|---|---|---|
| `dars-ishlanma.md` | o'qituvchi | 80 daqiqalik darsni qo'shimcha tayyorlanmasdan o'tish |
| `konspekt.md` | o'quvchi | mavzuni uyda mustaqil takrorlash |
| `amaliy.md` | o'quvchi | darsdagi amaliy topshiriq |
| `test.json` | o'quvchi | o'zini tekshirish, 10 savol |
| `slaydlar.md` | o'qituvchi, ekran | 10–15 slayd rejasi |
| `video-ssenariy.md` | kadrdagi o'qituvchi | 5–8 daqiqalik video dars |

### Ingliz tili darsi — `til-darsi/` (C2–C5, D2)

Natija: `darslar/M007-<qisqa-nom>/` (D2 da `M07-…`) ichida shu 6 fayl. Qachon: T3.

| Shablon | Kim uchun | Tili |
|---|---|---|
| `dars-ishlanma.md` | o'qituvchi | o'zbekcha; hamma mashqlarning javoblari ham shu yerda |
| `oquvchi-varagi.md` | o'quvchi | inglizcha mashqlar varag'i |
| `tinglash-matni.md` | o'quvchi, o'qituvchi | inglizcha skript, savol va javoblar |
| `test.json` | o'quvchi | savol inglizcha, `izoh` o'zbekcha |
| `slaydlar.md` | o'qituvchi, ekran | slayd inglizcha, izoh o'zbekcha |
| `gapirish-kartochkalari.md` | o'quvchi | inglizcha, juftlik va guruh uchun |

### Baholash — `baholash/`

| Shablon | Natija fayli | Qachon ishlatiladi |
|---|---|---|
| `oraliq.md` | `baholash/oraliq-1.md`, `oraliq-2.md` … | T4, har modulga bitta. Ingliz tilida bo'lim testi, C-dasturlarda 24-hafta nazorati (`oraliq-24-hafta.md`) ham shundan |
| `yakuniy-test-banki.json` | `baholash/yakuniy-test-banki.json` | T4, kamida 200 savol. C2–C5 dagi `joylashtirish-testi.json` ham shundan |
| `yakuniy-amaliy.md` | `baholash/yakuniy-amaliy.md` | T4, yakuniy loyiha va imtihon |
| `baholash-mezonlari.md` | `baholash/baholash-mezonlari.md` | T4, ballar va o'tish chegarasi |

### Qo'shimcha materiallar — `qoshimcha/`

| Shablon | Natija fayli | Qachon ishlatiladi |
|---|---|---|
| `glossariy.md` | `qoshimcha/glossariy.md` | T1 da 50–90 atama, T4 da to'liq |
| `xavfsizlik.md` | `qoshimcha/xavfsizlik.md` | T4 |
| `jihozlar.md` | `qoshimcha/jihozlar.md` | T4 |
| `ish-daftari.md` | `qoshimcha/ish-daftari.md` | T4, chop etiladi |
| `ishga-joylashish.md` | `qoshimcha/ishga-joylashish.md` | T4, oxirgi modul uchun |

### Eksport va tekshiruv

| Shablon | Natija fayli | Qachon ishlatiladi |
|---|---|---|
| `eksport/onlinekurs.json` | `eksport/onlinekurs.json` | T4, dasturga bitta (`TZ.md` 4.9-band) |
| `tekshiruv.json` | dars, dastur yoki kasb papkasida `tekshiruv.json` | har tekshiruvda, faqat tekshiruvchi yozadi |

### Malakani baholash vositalari — `baholash-markazi/` (B1–B3)

| Shablon | Natija fayli | Qachon ishlatiladi |
|---|---|---|
| `00-meyoriy-asos.md` | `00-meyoriy-asos.md` | T1 |
| `01-kasbiy-standart-tahlili.md` | `01-kasbiy-standart-tahlili.md` | T1 |
| `02-test-spetsifikatsiyasi.md` | `02-test-spetsifikatsiyasi.md` | T1 |
| `03-nazariy-test-banki.json` | `03-nazariy-test-banki.json` | T2, har blokda 50 savol, jami kamida 300 |
| `04-amaliy-topshiriq.md` | `04-amaliy-topshiriqlar/01-<qisqa-nom>.md` … | T2, har blokda 3 ta, jami kamida 15 |
| `05-baholash-mezonlari.md` | `05-baholash-mezonlari.md` | T2, oxirgi blok |
| `06-jarayon-hujjatlari/` (4 shakl) | `06-jarayon-hujjatlari/` | T2, oxirgi blok; hammasida «LOYIHA» belgisi |
| `07-talabgor-qollanmasi.md` | `07-talabgor-qollanmasi.md` | T2, oxirgi blok |
| `08-ekspert-qollanmasi.md` | `08-ekspert-qollanmasi.md` | T2, oxirgi blok |

## 3. Front matter maydonlari

| Maydon | Qiymati | Qayerda |
|---|---|---|
| `dastur` | papka nomi bilan aynan bir xil: `A3-kompyuter-savodxonligi` | hamma faylda |
| `tur` | shablonda yozilgani | hamma faylda |
| `mashgulot` | papka raqami: `M07-…` da `7` | dars fayllari |
| `modul` | modul raqami | dars fayllari, oraliq nazorat |
| `mavzu` | kalendar-rejadagi nom, so'zma-so'z, qo'shtirnoqda | dars fayllari |
| `soat` | `2` | dars fayllari |
| `mashgulot_turi` | `nazariy`, `amaliy` yoki `aralash` — rejadagidek | dars fayllari |
| `jami_soat`, `mashgulotlar_soni` | A: 120 va 60; C: 240 va 120; D: 144 va 72 | pasport, o'quv dasturi, kalendar-reja |
| `holat` | `qoralama`; `tekshirildi` ni boshqaruvchi qo'yadi | hamma faylda |
| `mutaxassis_tekshiruvi` | `shart`: A5, A6, A9, B3 — hamma fayl; A7, A8 — hujjatlar hamda kimyoviy vosita yoki sanitariya bo'lgan darslar. Qolganida `tavsiya` | hamma faylda |
| `manbalar` | kamida bitta havola, yonida `(tekshirilgan: 2026-12-22)`; ro'yxat `04-manbalar.md` dan | dars fayllari, B fayllari |

## 4. Kodlar

| Nima | Ko'rinishi | Izoh |
|---|---|---|
| O'qitish natijasi | `N1`, `N2` … | pasportda beriladi, boshqa joyda matni ham, raqami ham o'zgarmaydi |
| Dars papkasi | `M07-…`, C-dasturlarda `M007-…` | nomini `tools/boshqaruv.py topshiriq` beradi |
| Dars testi savoli | `A3-M01-Q01`, `C2-M001-Q01` | raqam papkadagidek |
| Yakuniy bank savoli | `A3-YB-001` | dastur bo'yicha uzluksiz |
| Joylashtirish testi savoli | `C2-JT-001` | |
| Markaz banki savoli | `B1-NB-001` | 1-blok — 001–050, 2-blok — 051–100 va hokazo: parallel yozilganda takror chiqmaydi |
| Markaz amaliy topshirig'i | `B1-AT-01` | fayl nomi shu raqamdan boshlanadi |

## 5. Dars turi va vaqt

2 akademik soat = 80 daqiqa. Ingliz tili darsining taqsimoti boshqacha — `til-darsi/dars-ishlanma.md` da.

| Turi | Nazariy + amaliy soat | Tashkiliy qism | Takrorlash | Yangi mavzu | Amaliy ish | Mustahkamlash | Yakun |
|---|---|---|---|---|---|---|---|
| nazariy | 2 + 0 | 5 | 10 | 40 | 15 | 5 | 5 |
| aralash | 1 + 1 | 5 | 10 | 20–25 | 30–35 | 5 | 5 |
| amaliy | 0 + 2 | 5 | 5 | 10–15 | 45–50 | 5 | 5 |

- Aralash dars taqsimoti `TZ.md` 4.7-banddan; qolgan ikki tur 30/70 nisbatni ushlash uchun shundan chiqarilgan.
- 120 soatda 36 + 84 nisbat, masalan, shunday chiqadi: 4 nazariy, 28 aralash, 28 amaliy mashg'ulot.
- Nazariy darsda 40 daqiqa ikki bo'lakka bo'linadi, orada mashq yoki savol-javob turadi.

## 6. To'plam ichidagi moslik

| Nima | Asl joyi | Qayerda aynan shunday bo'ladi |
|---|---|---|
| Mavzu, turi, natija kodlari, uy vazifasi | `02-kalendar-reja.md` | darsning 6 fayli |
| Modul nomi va soati | `02-kalendar-reja.md` | pasport, o'quv dasturi, eksport |
| Amaliy topshiriq, uning vaqti va jihozi | `amaliy.md` | `dars-ishlanma.md` dagi «Amaliy ish», slayd |
| Harakatlar tartibi | `dars-ishlanma.md`, «Ko'rsatib berish qadamlari» | konspektdagi «Qadam-baqadam», video: yo'l bir xil, gaplar boshqa |
| Atamalar | `qoshimcha/glossariy.md` | konspektdagi «Yangi atamalar» va hamma matn |
| Qahramon va raqamlar | `06-yozuvchi-yoriqnomasi.md` | hamma misol |
| Test javoblari | konspekt matni | `test.json`; konspektdagi 5 savol unda takrorlanmaydi |

## 7. JSON shablonlar

JSON da izoh yozib bo'lmaydi, shuning uchun ko'rsatma shu yerda. Savol yozish qoidalari — uslub qo'llanmasining 11-bo'limi va `TZ.md` B-ilovasi.

- Kalitlar nomi va tartibi o'zgarmaydi, yangi kalit qo'shilmaydi. Savollarning hammasi yangisiga almashtiriladi.
- `test.json`: `natija` — shu darsning kodlaridan biri; har kodga kamida 2 savol.
- `yakuniy-test-banki.json`: har savolda `modul` va `natija`; modul ulushi uning soatiga mutanosib.
- `03-nazariy-test-banki.json`: `mehnat_funksiyasi` — kasbiy standartdagi kod; son va daraja taqsimoti `02-test-spetsifikatsiyasi.md` dagidek.
- `onlinekurs.json`: `title` — 200, `short_description` — 300 belgigacha; `position` 1 dan boshlanadi; faqat birinchi ikki darsda `is_free_preview: true`.
- `tekshiruv.json`: namunada `otmadi` hukmi. `otdi` namunasi `umumiy/tekshiruv-royxati.md` 5-bo'limida; unda 12 bandning hammasi `true`.

## 8. Nazorat va imtihon mashg'ulotlari

**Oraliq nazorat bor mashg'ulot** — oddiy to'plam. Nazorat «Amaliy ish» bosqichida o'tadi (30 daqiqa), ishlanmada uni o'tkazish tartibi yoziladi, `amaliy.md` da shunga o'xshash mashq topshirig'i turadi. Haqiqiy nazorat varag'i — `baholash/oraliq-1.md` va keyingilari.

**Yakuniy imtihon mashg'uloti** uchun ham 6 fayl yoziladi:

| Fayl | Shu mashg'ulotda nima bo'ladi |
|---|---|
| `dars-ishlanma.md` | imtihonni o'tkazish tartibi, daqiqama-daqiqa |
| `konspekt.md` | takrorlash rejasi: nimani, qaysi darsdan, qanday |
| `amaliy.md` | sinov topshirig'i (haqiqiy variantning o'zi emas) |
| `test.json` | sinov testi |
| `slaydlar.md` | tartib-qoidalar va vaqt |
| `video-ssenariy.md` | imtihonga qanday tayyorlaniladi |

Ingliz tilida ham shunday: o'quvchi varag'i — takrorlash mashqlari, tinglash matni va kartochkalar — sinov namunasi. Haqiqiy topshiriq va kalitlar `baholash/` papkasida turadi.
