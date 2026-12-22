#!/usr/bin/env python3
"""TTA o'quv kontenti — tekshiruv skripti (faqat standart kutubxona).

Ishlatish:
    python3 tools/tekshir.py dasturlar/A1-buxgalteriya
    python3 tools/tekshir.py dasturlar/A1-buxgalteriya/darslar/M07-kassa
    python3 tools/tekshir.py baholash-markazi/B1-buxgalter
    python3 tools/tekshir.py --hammasi
    python3 tools/tekshir.py --hammasi --readme
    python3 tools/tekshir.py --tuzat dasturlar/A1-buxgalteriya/darslar/M07-kassa   # apostroflarni ' ga keltiradi

Chiqish kodi: 0 — xato yo'q; 1 — kamida bitta XATO bor (ogohlantirishlar kodga ta'sir qilmaydi).
Qoidalar manbasi: TZ.md 4- va 5-bo'limlar, 10-bo'lim B-ilova.
Bu skriptni kengaytirish mumkin; mavjud tekshiruvni olib tashlash yoki yumshatish mumkin emas.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ILDIZ = Path(__file__).resolve().parent.parent

DASTUR_HUJJATLARI = [
    "00-pasport.md",
    "01-oquv-dasturi.md",
    "02-kalendar-reja.md",
    "03-kompetensiya-matritsasi.md",
    "04-manbalar.md",
    "05-yangilanadigan-raqamlar.md",
]
ODDIY_TOPLAM = [
    "dars-ishlanma.md",
    "konspekt.md",
    "amaliy.md",
    "test.json",
    "slaydlar.md",
    "video-ssenariy.md",
]
TIL_TOPLAMI = [
    "dars-ishlanma.md",
    "oquvchi-varagi.md",
    "tinglash-matni.md",
    "test.json",
    "slaydlar.md",
    "gapirish-kartochkalari.md",
]
# Ingliz tili dasturlari (TZ 4.7): C2–C5 va D2
TIL_DASTURLARI = ("C2", "C3", "C4", "C5", "D2")

# fayl -> (eng kam so'z, ogohlantirish chegarasi yoki None)
SOZ_CHEGARALARI = {
    "dars-ishlanma.md": (900, None),
    "konspekt.md": (800, 1800),
    "video-ssenariy.md": (600, 1100),
    "amaliy.md": (250, 900),
    "oquvchi-varagi.md": (400, 1350),
    "tinglash-matni.md": (200, 600),
    "gapirish-kartochkalari.md": (150, 500),
}
DARS_SARLAVHA_MAYDONLARI = [
    "dastur", "tur", "mashgulot", "modul", "mavzu", "soat",
    "mashgulot_turi", "holat", "mutaxassis_tekshiruvi", "manbalar",
]
HUJJAT_SARLAVHA_MAYDONLARI = ["dastur", "tur", "holat"]
DARAJALAR = {"oson", "orta", "qiyin"}
TAQIQLANGAN_VARIANTLAR = re.compile(
    r"(hammasi\s+to.?g.?ri|barchasi\s+to.?g.?ri|hech\s+biri|yuqoridagilarning\s+(hammasi|barchasi)"
    r"|^\s*[abcd]\s+va\s+[abcd](\s+(javob|variant)\w*)?(\s+to.?g.?ri)?\W*$"
    r"|\b(all|none)\s+of\s+the\s+above\b|^\s*(both\s+)?[abcd]\s+and\s+[abcd]\W*$)",
    re.IGNORECASE,
)
# +998 dan keyin 9 raqam; "00" bilan boshlanadigan operator kodi mavjud emas — sintetik deb qabul qilinadi
TELEFON = re.compile(r"\+?998[\s\-()]*(\d{2})[\s\-()]*\d{3}[\s\-]*\d{2}[\s\-]*\d{2}")
TEKSHIRILSIN = re.compile(r"\[TEKSHIRILSIN")

# --- Qo'shimcha tekshiruvlar (2026-12-22): shablon sarlavhalari, vaqt, kodlar, belgilar, shaxsiy ma'lumot ---
DAQIQA_BIR_SOATDA = 40  # akademik soat
MAJBURIY_SARLAVHALAR = {
    "dars-ishlanma.md": [
        "Maqsad va kutilgan natijalar", "Kerakli jihoz va tayyorgarlik", "Darsning borishi", "Tayanch matn",
        "Ko'rsatib berish qadamlari", "Ko'p uchraydigan xatolar", "Orqada qolayotgan va ilg'or o'quvchilar",
        "Xavfsizlik", "Baholash", "Uy vazifasi", "Keyingi darsga ko'prik",
    ],
    "konspekt.md": [
        "Bu darsda nimani o'rganasiz", "Qadam-baqadam", "Hayotdan misol", "O'zingizni tekshiring",
        "Javoblar", "Yangi atamalar",
    ],
    "amaliy.md": [
        "Vazifa sharti", "Kerakli narsalar", "Bosqichlar", "Vaqt", "Tayyor natija", "Baholash mezoni",
        "Xavfsizlik", "Murakkabroq variant",
    ],
    "video-ssenariy.md": ["Kirish", "Reja", "Kadrlar jadvali", "Yakun va amaliy chaqiriq"],
    "oquvchi-varagi.md": [
        "Today you will", "1. Warm-up", "2. New words", "3. Reading", "4. Grammar", "5. Listening", "6. Speaking",
        "7. Writing", "8. Check yourself",
    ],
    "tinglash-matni.md": ["Before you listen", "Script", "Questions", "Answers", "O'qituvchi uchun eslatma"],
    "gapirish-kartochkalari.md": ["Useful phrases", "Card 1", "Card 6"],
}
# 5.4-band: hamma darsida mutaxassis ko'rib chiqishi shart bo'lgan dastur va kasblar
MUTAXASSIS_SHART = ("A5", "A6", "A9", "B3")
MASHGULOT_TURLARI = {"nazariy", "amaliy", "aralash"}
BOSHQA_APOSTROF = re.compile(r"[\u02bb\u02bc\u2018\u2019\u00b4]")
LOTIN, KIRILL = re.compile(r"[A-Za-z]"), re.compile(r"[\u0400-\u04ff]")
SHABLON_IZOHI = re.compile(r"<(?!https?:|!--|/?br\b)(?:[A-Za-z\u0400-\u04ff«]|\d+(?:[–-]\d+)?(?:-|\s+)[A-Za-z])[^<>\n]{2,}>")
NATIJA_KODI = re.compile(r"\bN\d{1,2}\b")
KARTA = re.compile(r"(?<!\d)(?:\d{4}[ \-]){3}\d{4}(?!\d)")
PASPORT = re.compile(r"\b[A-Z]{2} ?\d{7}\b")
POCHTA = re.compile(r"[\w.+\-]+@([\w\-]+(?:\.[\w\-]+)+)")
TAQIQLANGAN_IBORALAR = re.compile(
    r"(kafolatlangan\s+(ish|daromad|natija)|100\s*(%|foiz)\s+(natija|kafolat)|daromad\w*\s+kafolat)", re.IGNORECASE
)
IMLO_XATOLARI = re.compile(
    r"\b(xisob\w*|xujjat\w*|xafta\w*|xarakat\w*|muxim\w*|maxsulot\w*|baxola\w*|taxlil\w*|raxmat\w*|saxifa\w*|suxbat\w*|"
    r"haridor\w*|harajat\w*|hizmat\w*|hodim\w*|havfsiz\w*|hulosa\w*|hatolik\w*|xech|"
    r"\w*(?:funktsiya|aktsiya|stantsiya|spektsiya|fektsiya|struktsiya|lektsiya)\w*)\b",
    re.IGNORECASE,
)

# --- Qo'shimcha tekshiruvlar, 2-to'plam (2026-12-22): xavfsizlik, B to'plami, pasport, C-dasturlar, eksport ---
PASPORT_KODI = re.compile(r"\bN(?:[1-9]|1\d)\b")  # pasportda 8–15 natija bo'ladi: «N95 niqob» natija kodi emas
UY_XAVFI = ("A5", "A6", "A9")  # konspektda «Xavfsizlik» bloki shart; A7, A8 da — kimyo yoki sanitariya bo'lsa
HUJJATI_SHART = ("A7", "A8")  # bularda darslarning bir qismi, hujjatlarning hammasi mutaxassisga ko'rsatiladi
YAKUNIY_MASHGULOT = re.compile(r"\b(?:yakuniy\s+(?:test|imtihon|sinov)|final\s+(?:exam|test))", re.IGNORECASE)
MARKAZ_FAYLLARI = (
    "00-meyoriy-asos.md", "01-kasbiy-standart-tahlili.md", "02-test-spetsifikatsiyasi.md", "03-nazariy-test-banki.json",
    "05-baholash-mezonlari.md", "06-jarayon-hujjatlari/ariza.md", "06-jarayon-hujjatlari/baholash-varagi.md",
    "06-jarayon-hujjatlari/bayonnoma.md", "06-jarayon-hujjatlari/ekspert-yoriqnomasi.md",
    "07-talabgor-qollanmasi.md", "08-ekspert-qollanmasi.md",
)
KURS_DARAJALARI = {"beginner", "intermediate", "advanced"}


class Hisobot:
    def __init__(self) -> None:
        self.xatolar: list[str] = []
        self.ogohlantirishlar: list[str] = []
        self.tekshirilsin = 0
        self.savol_idlari: dict[str, str] = {}

    def xato(self, joy: Path | str, matn: str) -> None:
        self.xatolar.append(f"XATO  {_nisbiy(joy)}: {matn}")

    def ogoh(self, joy: Path | str, matn: str) -> None:
        self.ogohlantirishlar.append(f"OGOH  {_nisbiy(joy)}: {matn}")


def _nisbiy(joy: Path | str) -> str:
    try:
        return str(Path(joy).resolve().relative_to(ILDIZ))
    except Exception:
        return str(joy)


def sarlavha_va_matn(matn: str) -> tuple[dict | None, str]:
    """YAML sarlavhaning sodda ko'rinishini o'qiydi: `kalit: qiymat` va `- band` ro'yxatlari."""
    if not matn.startswith("---"):
        return None, matn
    qismlar = matn.split("\n")
    oxiri = None
    for i in range(1, len(qismlar)):
        if qismlar[i].strip() == "---":
            oxiri = i
            break
    if oxiri is None:
        return None, matn
    sarlavha: dict = {}
    joriy = None
    for qator in qismlar[1:oxiri]:
        if not qator.strip() or qator.lstrip().startswith("#"):
            continue
        if re.match(r"^\s+-\s+", qator) or (qator.startswith("- ") and joriy):
            if joriy is not None:
                sarlavha.setdefault(joriy, [])
                if isinstance(sarlavha[joriy], list):
                    sarlavha[joriy].append(_tozala(re.sub(r"^\s*-\s+", "", qator)))
            continue
        m = re.match(r"^([A-Za-z_][\w\-]*)\s*:\s*(.*)$", qator)
        if not m:
            continue
        kalit, qiymat = m.group(1), m.group(2).strip()
        qiymat = re.sub(r"\s+#.*$", "", qiymat) if not qiymat.startswith(('"', "'")) else qiymat
        joriy = kalit
        if qiymat == "":
            sarlavha[kalit] = []
        elif qiymat.startswith("[") and qiymat.endswith("]"):
            ichi = qiymat[1:-1].strip()
            sarlavha[kalit] = [_tozala(x) for x in ichi.split(",")] if ichi else []
        else:
            sarlavha[kalit] = _tozala(qiymat)
    return sarlavha, "\n".join(qismlar[oxiri + 1:])


def _tozala(q: str) -> str:
    q = q.strip()
    if len(q) >= 2 and q[0] == q[-1] and q[0] in "\"'":
        q = q[1:-1]
    return q


def soz_soni(matn: str) -> int:
    matn = re.sub(r"```.*?```", " ", matn, flags=re.DOTALL)
    return len(re.findall(r"[^\W\d_][\w'’ʻ\-]*", matn, flags=re.UNICODE))


def dastur_kodi(yol: Path) -> str:
    for qism in yol.resolve().parts:
        m = re.match(r"^([A-D]\d)-", qism)
        if m:
            return m.group(1)
    return ""


def umumiy_matn_tekshiruvi(fayl: Path, matn: str, h: Hisobot) -> None:
    h.tekshirilsin += len(TEKSHIRILSIN.findall(matn))
    for m in TELEFON.finditer(matn):
        if m.group(1) != "00":
            h.ogoh(fayl, f"real telefon raqamiga o'xshaydi: «{m.group(0)}» — misollarda +998 00 … ishlating")
    belgi_tekshiruvi(fayl, matn, h)


# ---------------------------------------------------------------------------
# Qo'shimcha tekshiruvlar
# ---------------------------------------------------------------------------

def kodsiz(matn: str) -> str:
    matn = re.sub(r"```.*?```", " ", matn, flags=re.DOTALL)
    return re.sub(r"`[^`\n]*`", " ", matn)


def jadvallar(matn: str) -> list[tuple[list[str], list[list[str]]]]:
    """Matndagi Markdown jadvallar: (sarlavha kataklari, qatorlar)."""
    natija, joriy = [], []
    for qator in matn.split("\n") + [""]:
        q = qator.strip()
        if q.startswith("|"):
            joriy.append([k.strip() for k in re.split(r"(?<!\\)\|", q.strip("|"))])
            continue
        if len(joriy) >= 2 and all(re.match(r"^:?-+:?$", k) for k in joriy[1] if k):
            natija.append((joriy[0], joriy[2:]))
        joriy = []
    return natija


def ustun_raqami(sarlavha: list[str], nom: str) -> int | None:
    for i, k in enumerate(sarlavha):
        if k.replace("*", "").strip().lower() == nom.lower():
            return i
    return None


def son(katak: str) -> float | None:
    m = re.match(r"^\**\s*(\d+(?:[.,]\d+)?)\s*\**$", katak.strip())
    return float(m.group(1).replace(",", ".")) if m else None


def dastur_papkasi(fayl: Path) -> Path | None:
    """dasturlar/<X> yoki baholash-markazi/<X> papkasi (fayl shu papka ichida bo'lsa)."""
    f = fayl.resolve()
    for ota in [f, *f.parents]:
        if ota.parent.name in ("dasturlar", "baholash-markazi") and re.match(r"^[A-D]\d-", ota.name):
            return ota
    return None


_KOD_KESHI: dict[Path, set[str]] = {}


def pasport_kodlari(papka: Path | None) -> set[str]:
    if papka is None:
        return set()
    if papka not in _KOD_KESHI:
        f = papka / "00-pasport.md"
        _KOD_KESHI[papka] = set(PASPORT_KODI.findall(f.read_text(encoding="utf-8"))) if f.exists() else set()
    return _KOD_KESHI[papka]


_REJA_KESHI: dict[Path, dict[int, dict[str, str]]] = {}


def reja_qatori(fayl: Path) -> dict[str, str]:
    """Dars faylining kalendar-rejadagi qatori (ustun nomi -> katak). Namuna dars va ruscha tarjimada bo'sh lug'at."""
    papka = dastur_papkasi(fayl)
    m = re.match(r"^M(\d{2,3})-", fayl.parent.name)
    if papka is None or m is None or "ru" in fayl.resolve().relative_to(papka).parts:
        return {}
    if papka not in _REJA_KESHI:
        _REJA_KESHI[papka] = {}
        f = papka / "02-kalendar-reja.md"
        for bosh, qatorlar in jadvallar(sarlavha_va_matn(f.read_text(encoding="utf-8"))[1]) if f.exists() else []:
            u = {n: ustun_raqami(bosh, n) for n in ("№", "Modul", "Mavzu", "Turi", "Soat", "Natijalar")}
            if None in u.values():
                continue
            for q in qatorlar:
                n = son(q[u["№"]]) if len(q) >= len(bosh) else None
                if n is not None:
                    _REJA_KESHI[papka][int(n)] = {k: q[i] for k, i in u.items()}
            break
    return _REJA_KESHI[papka].get(int(m.group(1)), {})


def sodda(matn: object) -> str:
    """Solishtirish uchun: belgilash va qo'shtirnoqlarsiz, kichik harfda, bitta bo'sh joy bilan."""
    return re.sub(r"\s+", " ", re.sub(r"[*`\"«»“”]", "", str(matn or ""))).strip().lower()


def belgi_tekshiruvi(fayl: Path | str, matn: str, h: Hisobot) -> None:
    """Apostrof, kirill-lotin aralash so'z, karta, pasport, pochta, taqiqlangan ibora, ko'p uchraydigan imlo xatosi."""
    toza = kodsiz(matn)
    n = len(BOSHQA_APOSTROF.findall(toza))
    if n:
        h.xato(fayl, f"{n} ta oddiy bo'lmagan apostrof — faqat ' ishlating (tekshir.py --tuzat <yo'l> o'zi tuzatadi)")
    aralash = sorted({t for t in re.findall(r"[A-Za-z\u0400-\u04ff]+", toza) if LOTIN.search(t) and KIRILL.search(t)})
    if aralash:
        h.xato(fayl, f"lotin va kirill harflari aralash so'z: {', '.join(aralash[:5])}")
    for m in KARTA.finditer(toza):
        if set(re.sub(r"\D", "", m.group(0))) != {"0"}:
            h.ogoh(fayl, f"karta raqamiga o'xshaydi: «{m.group(0)}» — 0000 0000 0000 0000 ishlating")
    for m in PASPORT.finditer(toza):
        if set(re.sub(r"\D", "", m.group(0))) != {"0"}:
            h.ogoh(fayl, f"hujjat raqamiga o'xshaydi: «{m.group(0)}» — AA0000000 ishlating")
    for m in POCHTA.finditer(toza):
        if not re.search(r"(^|\.)example\.(com|org|net|uz)$", m.group(1).lower()):
            h.ogoh(fayl, f"pochta manzili «{m.group(0)}» — misolda faqat @example.com ishlating")
    for m in TAQIQLANGAN_IBORALAR.finditer(toza):
        h.ogoh(fayl, f"va'da ohangidagi ibora: «{m.group(0)}»")
    imlo = sorted({m.group(0) for m in IMLO_XATOLARI.finditer(toza)})
    if imlo:
        h.ogoh(fayl, f"imlo: {', '.join(imlo[:6])}")


def bolim_matni(tanasi: str, nom: str) -> str:
    m = re.search(rf"^##\s+{re.escape(nom)}[^\n]*\n(.*?)(?=^##\s|\Z)", tanasi, flags=re.MULTILINE | re.DOTALL | re.IGNORECASE)
    return m.group(1) if m else ""


def dars_fayli_tekshiruvi(fayl: Path, sarlavha: dict, tanasi: str, h: Hisobot) -> None:
    """Dars to'plamidagi .md fayllar uchun qo'shimcha qoidalar (shablon sarlavhalari, daqiqalar, kodlar)."""
    kod = dastur_kodi(fayl)
    bolimlar = [b.strip().rstrip(":").lower() for b in re.findall(r"^##\s+(.+)$", tanasi, flags=re.MULTILINE)]
    kerakli = list(MAJBURIY_SARLAVHALAR.get(fayl.name, []))
    if fayl.name == "dars-ishlanma.md" and kod.startswith("C"):
        kerakli.append("Moslashtirish")
    yoq = [k for k in kerakli if not any(b.startswith(k.lower()) for b in bolimlar)]
    if yoq:
        h.xato(fayl, f"majburiy bo'lim yo'q: {'; '.join(yoq)}")
    if fayl.name == "konspekt.md" and kod in (*UY_XAVFI, *HUJJATI_SHART):
        blok = tanasi.find("**Xavfsizlik")
        qadam = re.search(r"^##\s+Qadam-baqadam[^\n]*\n(?:(?!^##\s).*\n)*?\s*1[.)]\s", tanasi, flags=re.MULTILINE | re.IGNORECASE)
        if blok < 0 and kod in UY_XAVFI:
            h.xato(fayl, "«Xavfsizlik» bloki yo'q (5.4-band)")
        elif blok < 0:
            h.ogoh(fayl, "«Xavfsizlik» bloki yo'q: kimyoviy vosita yoki sanitariya bo'lsa, shart (5.4-band)")
        elif qadam and blok > qadam.end():
            h.ogoh(fayl, "«Xavfsizlik» bloki qadamlardan keyin turibdi — «Qadam-baqadam» boshiga qo'ying")
    if fayl.name == "dars-ishlanma.md" and kod in ("A6", "A9"):
        for ibora in ("Vakolat chegarasi", "Xavfli belgilar"):
            if ibora.lower() not in tanasi.lower():
                h.ogoh(fayl, f"«{ibora}» topilmadi (5.4-band: A6 va A9 ning har darsida bo'ladi)")
    tur = sarlavha.get("mashgulot_turi")
    if tur and tur not in MASHGULOT_TURLARI:
        h.xato(fayl, f"mashgulot_turi «{tur}» — faqat {sorted(MASHGULOT_TURLARI)}")
    for maydon, ustun in (("mavzu", "Mavzu"), ("modul", "Modul"), ("mashgulot_turi", "Turi")):
        rejada = sodda(reja_qatori(fayl).get(ustun))
        rejada = (re.findall(r"\d+", rejada) or [""])[0] if maydon == "modul" else rejada
        if rejada and sarlavha.get(maydon) and sodda(sarlavha[maydon]) != rejada:
            h.xato(fayl, f"sarlavhada {maydon} «{str(sarlavha[maydon])[:60]}» — kalendar-rejada «{rejada[:60]}»")
    if kod in MUTAXASSIS_SHART and sarlavha.get("mutaxassis_tekshiruvi") != "shart":
        h.xato(fayl, "bu dasturda mutaxassis_tekshiruvi: shart bo'lishi kerak (5.4-band)")
    for m in sarlavha.get("manbalar") or []:
        if "http" in m and "tekshirilgan" not in m:
            h.ogoh(fayl, f"manbada tekshirilgan sana yo'q: {m[:70]}")
        elif "http" not in m and ".md" not in m:
            h.ogoh(fayl, f"manba havolasiz: {m[:70]}")
    if fayl.name == "dars-ishlanma.md":
        kutilgan = int(sarlavha["soat"]) * DAQIQA_BIR_SOATDA if str(sarlavha.get("soat", "")).isdigit() else 80
        topildi = False
        for bosh, qatorlar in jadvallar(tanasi):
            u = ustun_raqami(bosh, "Daqiqa")
            if u is None:
                continue
            topildi = True
            jami = amaliy = 0.0
            for q in qatorlar:
                if u >= len(q) or any(k.replace("*", "").strip().lower().startswith("jami") for k in q):
                    continue
                d = son(q[u])
                if d is None:
                    h.xato(fayl, f"«Daqiqa» katagida son yo'q: «{q[u][:30]}»")
                    continue
                jami += d
                if re.search(r"amaliy|mashq|loyiha|qo'llash|nutq", " ".join(q[:3]), flags=re.IGNORECASE):
                    amaliy += d
            if abs(jami - kutilgan) > 0.01:
                h.xato(fayl, f"dars borishi {jami:g} daqiqa — {kutilgan} bo'lishi kerak")
            if tur in ("amaliy", "aralash") and amaliy < 30:
                h.ogoh(fayl, f"amaliy bosqichlarga {amaliy:g} daqiqa ajratilgan — kamida 30 kerak")
            if kod.startswith("C") and not any("tanaffus" in " ".join(q).lower() for q in qatorlar):
                h.ogoh(fayl, "«Darsning borishi» jadvalida «Tanaffus» qatori yo'q (C-dasturlarda dars vaqtining ichida)")
            break
        if not topildi:
            h.xato(fayl, "«Darsning borishi» jadvalida «Daqiqa» ustuni topilmadi")
    elif fayl.name == "konspekt.md":
        if len(re.findall(r"esda tuting", tanasi, flags=re.IGNORECASE)) < 2:
            h.ogoh(fayl, "«Esda tuting» bloki ikkitadan kam")
        savollar = re.findall(r"^\s*\d+[.)]\s", bolim_matni(tanasi, "O'zingizni tekshiring"), flags=re.MULTILINE)
        if len(savollar) < 5:
            h.xato(fayl, f"«O'zingizni tekshiring» bo'limida {len(savollar)} savol — 5 ta bo'lishi kerak")
    elif fayl.name == "video-ssenariy.md":
        if not any(ustun_raqami(b, "Ovoz matni") is not None for b, _ in jadvallar(tanasi)):
            h.xato(fayl, "kadrlar jadvalida «Ovoz matni» ustuni topilmadi")
        for bosh, qatorlar in jadvallar(tanasi):
            u = ustun_raqami(bosh, "Ovoz matni")
            if u is not None:
                ovoz = sum(soz_soni(q[u]) for q in qatorlar if u < len(q))
                if not 600 <= ovoz <= 900:
                    h.ogoh(fayl, f"«Ovoz matni» ustunida {ovoz} so'z — 600–900 bo'lishi kerak")
                break
    elif fayl.name == "slaydlar.md":
        for i, slayd in enumerate(re.split(r"^##\s+Slayd\b", tanasi, flags=re.MULTILINE | re.IGNORECASE)[1:], 1):
            if not re.search(r"tasvir", slayd, re.IGNORECASE) or not re.search(r"izoh", slayd, re.IGNORECASE):
                h.ogoh(fayl, f"{i}-slaydda tasvir g'oyasi yoki o'qituvchi izohi yo'q")


def nazorat_vaqti_tekshiruvi(kr: Path, h: Hisobot) -> None:
    """«Modullar» jadvalidagi oraliq nazorat 30–60 daqiqa (ingliz tilida va 24-haftada — butun mashg'ulot)."""
    if dastur_kodi(kr) in TIL_DASTURLARI:
        return
    for bosh, qatorlar in jadvallar(sarlavha_va_matn(kr.read_text(encoding="utf-8"))[1]):
        u = ustun_raqami(bosh, "Oraliq nazorat")
        for q in qatorlar if u is not None else []:
            m = re.search(r"(\d+)\s*daqiqa", q[u]) if u < len(q) else None
            if m and not 30 <= int(m.group(1)) <= 60 and not re.search(r"24-hafta|yakuniy", q[u], flags=re.IGNORECASE):
                h.ogoh(kr, f"{q[0]}-modul: oraliq nazorat {m.group(1)} daqiqa — 30–60 bo'lishi kerak")


def reja_tekshiruvi(papka: Path, h: Hisobot) -> None:
    """Kalendar-reja va o'quv dasturi jadvallarining ichki izchilligi."""
    kodlar = pasport_kodlari(papka)
    if (papka / "00-pasport.md").exists() and not 8 <= len(kodlar) <= 15:
        h.xato(papka / "00-pasport.md", f"{len(kodlar)} ta natija kodi (N1, N2 …) — 8 dan 15 gacha bo'lishi kerak (TZ 4.3)")
    kr = papka / "02-kalendar-reja.md"
    if kr.exists():
        for bosh, qatorlar in jadvallar(sarlavha_va_matn(kr.read_text(encoding="utf-8"))[1]):
            if ustun_raqami(bosh, "Soat") is None:
                continue
            u = {n: ustun_raqami(bosh, n) for n in ("№", "Modul", "Mavzu", "Turi", "Uy vazifasi", "Natijalar")}
            yoq = [n for n, i in u.items() if i is None]
            if yoq:
                h.xato(kr, f"kalendar jadvalida ustun yo'q: {', '.join(yoq)}")
                break
            raqam, mavzular, uchradi, oddiy = 0, {}, {}, {}
            for q in qatorlar:
                if not q or q[0].replace("*", "").strip().lower().startswith("jami") or len(q) < len(bosh):
                    continue
                raqam += 1
                n = son(q[u["№"]])
                if n is None or int(n) != raqam:
                    h.xato(kr, f"tartib raqami buzilgan: {raqam}-qatorda «{q[u['№']]}»")
                    break
                if q[u["Turi"]].lower() not in MASHGULOT_TURLARI:
                    h.xato(kr, f"{raqam}-mashg'ulot turi «{q[u['Turi']]}» — faqat {sorted(MASHGULOT_TURLARI)}")
                mz = q[u["Mavzu"]].lower()
                if mz in mavzular:
                    h.ogoh(kr, f"{raqam}-mashg'ulot mavzusi {mavzular[mz]}-mashg'ulot bilan bir xil")
                mavzular.setdefault(mz, raqam)
                if not q[u["Uy vazifasi"]].strip(" —-"):
                    h.ogoh(kr, f"{raqam}-mashg'ulotda uy vazifasi yo'q")
                topilgan = set(NATIJA_KODI.findall(q[u["Natijalar"]]))
                if not topilgan:
                    h.xato(kr, f"{raqam}-mashg'ulotda natija kodi (N…) yo'q")
                yakuniy = bool(YAKUNIY_MASHGULOT.search(q[u["Mavzu"]]))
                if len(topilgan) > (6 if yakuniy else 3):
                    h.ogoh(kr, f"{raqam}-mashg'ulotda {len(topilgan)} ta natija kodi — {'yakuniy nazoratda 3–6' if yakuniy else '1–3'} ta bo'lishi kerak")
                for k in topilgan:
                    oddiy[k] = oddiy.get(k, 0) + (0 if yakuniy else 1)
                    uchradi[k] = uchradi.get(k, 0) + 1
                    if kodlar and k not in kodlar:
                        h.xato(kr, f"{raqam}-mashg'ulotdagi {k} kodi pasportda yo'q")
            for k in sorted(kodlar, key=lambda x: int(x[1:])):
                if uchradi.get(k, 0) == 0:
                    h.xato(kr, f"pasportdagi {k} natijasi hech bir mashg'ulotda yo'q")
                elif uchradi[k] == 1:
                    h.ogoh(kr, f"{k} natijasi faqat bitta mashg'ulotda uchraydi")
                elif oddiy.get(k, 0) < 2:
                    h.ogoh(kr, f"{k} natijasi yakuniy test va imtihondan tashqari {oddiy.get(k, 0)} ta mashg'ulotda uchraydi — kamida ikkita kerak")
            break
        nazorat_vaqti_tekshiruvi(kr, h)
    od = papka / "01-oquv-dasturi.md"
    ps = papka / "00-pasport.md"
    if od.exists():
        jami_soat = None
        if ps.exists():
            jami_soat = (sarlavha_va_matn(ps.read_text(encoding="utf-8"))[0] or {}).get("jami_soat")
        for bosh, qatorlar in jadvallar(sarlavha_va_matn(od.read_text(encoding="utf-8"))[1]):
            uj, un, ua = (ustun_raqami(bosh, x) for x in ("Jami soat", "Nazariy", "Amaliy"))
            if None in (uj, un, ua):
                continue
            for q in qatorlar:
                if len(q) < len(bosh):
                    continue
                j, n, a = son(q[uj]), son(q[un]) or 0.0, son(q[ua]) or 0.0
                if j is None:
                    continue
                if abs(j - n - a) > 0.01:
                    h.xato(od, f"«{' '.join(q[:2])[:60]}»: jami {j:g} ≠ nazariy {n:g} + amaliy {a:g}")
                if any(k.replace("*", "").strip().lower().startswith("jami") for k in q[:2]) and str(jami_soat or "").isdigit():
                    if abs(j - int(jami_soat)) > 0.01:
                        h.xato(od, f"jami qatorida {j:g} soat — pasportdagi jami_soat={jami_soat} ga teng bo'lishi kerak")
            break


def hukm_tekshiruvi(fayl: Path, h: Hisobot) -> str | None:
    if not fayl.exists():
        return None
    try:
        d = json.loads(fayl.read_text(encoding="utf-8"))
    except Exception as e:  # noqa: BLE001
        h.xato(fayl, f"JSON o'qilmadi: {e}")
        return None
    hukm, bandlar = d.get("hukm"), d.get("bandlar")
    if hukm not in ("otdi", "otmadi"):
        h.xato(fayl, f"hukm «{hukm}» — faqat otdi yoki otmadi")
    if not isinstance(bandlar, dict) or set(bandlar) != {str(i) for i in range(1, 13)}:
        h.xato(fayl, "bandlar da 1 dan 12 gacha hamma band bo'lishi kerak")
    elif hukm == "otdi" and not all(v is True for v in bandlar.values()):
        h.xato(fayl, "hukm «otdi», lekin false band bor")
    elif hukm == "otmadi" and all(v is True for v in bandlar.values()):
        h.ogoh(fayl, "hukm «otmadi», lekin hamma band true — o'tmagan bandni false qiling")
    kamchiliklar = d.get("kamchiliklar")
    if not isinstance(kamchiliklar, list):
        h.xato(fayl, "«kamchiliklar» ro'yxati yo'q (kamchilik bo'lmasa, bo'sh ro'yxat)")
        kamchiliklar = []
    for i, k in enumerate(kamchiliklar, 1):
        if not isinstance(k, dict):
            h.ogoh(fayl, f"{i}-kamchilik obyekt emas (format: umumiy/tekshiruv-royxati.md, 5-bo'lim)")
            continue
        yoq = [x for x in ("joy", "muammo", "tuzatish") if not str(k.get(x) or "").strip()]
        yamoqlar = k.get("yamoq") or []
        if yoq:
            h.ogoh(fayl, f"{i}-kamchilikda bo'sh: {', '.join(yoq)}")
        if k.get("ogirlik") not in ("jiddiy", "mayda"):
            h.ogoh(fayl, f"{i}-kamchilik ogirlik «{k.get('ogirlik')}» — faqat jiddiy yoki mayda")
        elif k["ogirlik"] == "jiddiy" and hukm == "otdi":
            h.ogoh(fayl, f"hukm «otdi», lekin {i}-kamchilik jiddiy")
        if not isinstance(yamoqlar, list) or not all(isinstance(y, dict) and {"eski", "yangi"} <= set(y) for y in yamoqlar):
            h.ogoh(fayl, f"{i}-kamchilikdagi yamoq shakli noto'g'ri: [{{fayl, eski, yangi}}] bo'lishi kerak")
    return hukm


def takror_tekshiruvi(papka: Path, h: Hisobot) -> None:
    """Darslar orasida so'zma-so'z takrorlangan uzun abzaslar."""
    korilgan: dict[str, Path] = {}
    topildi = 0
    for f in sorted((papka / "darslar").rglob("*.md")) if (papka / "darslar").is_dir() else []:
        for abzas in re.split(r"\n\s*\n", sarlavha_va_matn(f.read_text(encoding="utf-8"))[1]):
            a = re.sub(r"\s+", " ", abzas).strip()
            if len(a) < 220 or a.startswith("|"):
                continue
            if a in korilgan and korilgan[a].parent != f.parent:
                topildi += 1
                if topildi <= 10:
                    h.ogoh(f, f"abzas {korilgan[a].parent.name}/{korilgan[a].name} dagi bilan bir xil: «{a[:60]}…»")
            korilgan.setdefault(a, f)


def tuzat(yol: Path) -> int:
    """Apostroflarni oddiy ' ga keltiradi (kod bloklaridan tashqarida ham, ichida ham — mazmun o'zgarmaydi)."""
    fayllar = [yol] if yol.is_file() else [f for f in yol.rglob("*") if f.suffix in (".md", ".json")]
    n = 0
    for f in fayllar:
        eski = f.read_text(encoding="utf-8")
        yangi = BOSHQA_APOSTROF.sub("'", eski)
        if yangi != eski:
            f.write_text(yangi, encoding="utf-8")
            n += 1
    return n


def md_tekshir(fayl: Path, kerakli: list[str], h: Hisobot) -> dict:
    try:
        matn = fayl.read_text(encoding="utf-8")
    except Exception as e:  # noqa: BLE001
        h.xato(fayl, f"o'qib bo'lmadi: {e}")
        return {}
    sarlavha, tanasi = sarlavha_va_matn(matn)
    if sarlavha is None:
        h.xato(fayl, "YAML sarlavha (front matter) yo'q yoki yopilmagan")
        sarlavha = {}
    for k in kerakli:
        if k not in sarlavha or sarlavha[k] in ("", []):
            h.xato(fayl, f"sarlavhada «{k}» maydoni yo'q yoki bo'sh")
    holat = sarlavha.get("holat")
    if holat and holat not in ("qoralama", "tekshirildi"):
        h.xato(fayl, f"holat «{holat}» — faqat qoralama yoki tekshirildi bo'lishi mumkin")
    mt = sarlavha.get("mutaxassis_tekshiruvi")
    if mt and mt not in ("shart", "tavsiya"):
        h.xato(fayl, f"mutaxassis_tekshiruvi «{mt}» — faqat shart yoki tavsiya")
    kod = dastur_kodi(fayl)
    if mt != "shart" and not re.match(r"^M\d{2,3}-", fayl.parent.name):
        if kod in MUTAXASSIS_SHART or (kod in HUJJATI_SHART and fayl.name in (*DASTUR_HUJJATLARI, "06-yozuvchi-yoriqnomasi.md")):
            h.xato(fayl, "bu dasturda mutaxassis_tekshiruvi: shart bo'lishi kerak (5.4-band)")
    chegara = SOZ_CHEGARALARI.get(fayl.name)
    if chegara and fayl.name == "dars-ishlanma.md":
        # uslub qo'llanmasi 10-bo'lim: 1 800, C va ingliz tilida 2 200, 1-mashg'ulotda +400; 10 foizcha zaxira bilan
        yuqori = 2400 if (kod or "").startswith(("C", "D2")) else 2000
        if re.match(r"^M0{1,2}1-", fayl.parent.name):
            yuqori += 400
        chegara = (chegara[0], yuqori)
    if chegara:
        n = soz_soni(tanasi)
        if n < chegara[0]:
            h.xato(fayl, f"{n} so'z — kamida {chegara[0]} bo'lishi kerak")
        elif chegara[1] and n > chegara[1]:
            h.ogoh(fayl, f"{n} so'z — {chegara[1]} dan oshib ketgan, qisqartirish kerak bo'lishi mumkin")
    if fayl.name == "slaydlar.md":
        slaydlar = len(re.findall(r"^##\s+Slayd\b", tanasi, flags=re.MULTILINE | re.IGNORECASE))
        if not 10 <= slaydlar <= 15:
            h.xato(fayl, f"{slaydlar} ta slayd topildi («## Slayd N» sarlavhalari) — 10 dan 15 gacha bo'lishi kerak")
    if fayl.name == "amaliy.md" and not re.search(r"baholash", tanasi, flags=re.IGNORECASE):
        h.xato(fayl, "baholash mezoni bo'limi topilmadi")
    if fayl.name == "dars-ishlanma.md" and not re.search(r"xavfsizlik", tanasi, flags=re.IGNORECASE):
        h.ogoh(fayl, "xavfsizlik eslatmalari bo'limi topilmadi")
    izohlar = SHABLON_IZOHI.findall(kodsiz(tanasi))
    if izohlar and "shablonlar" not in fayl.parts:
        h.xato(fayl, f"shablon izohi qolib ketgan ({len(izohlar)} ta): {izohlar[0][:60]}")
    dp = dastur_papkasi(fayl)
    if dp is not None and sarlavha.get("dastur") and sarlavha["dastur"] != dp.name:
        h.xato(fayl, f"sarlavhada dastur «{sarlavha['dastur']}» — papka nomi «{dp.name}»")
    if re.match(r"^M\d{2,3}-", fayl.parent.name):
        dars_fayli_tekshiruvi(fayl, sarlavha, tanasi, h)
    umumiy_matn_tekshiruvi(fayl, matn, h)
    return sarlavha


def test_tekshir(fayl: Path, h: Hisobot, dars_testi: bool) -> int:
    try:
        d = json.loads(fayl.read_text(encoding="utf-8"))
    except Exception as e:  # noqa: BLE001
        h.xato(fayl, f"JSON o'qilmadi: {e}")
        return 0
    savollar = d.get("savollar") if isinstance(d, dict) else None
    if not isinstance(savollar, list):
        h.xato(fayl, "«savollar» ro'yxati yo'q")
        return 0
    for k in ("dastur", "mavzu") if dars_testi else ("dastur",):
        if not d.get(k):
            h.xato(fayl, f"«{k}» maydoni yo'q")
    if dars_testi and len(savollar) != 10:
        h.xato(fayl, f"{len(savollar)} ta savol — dars testida aniq 10 ta bo'lishi kerak")
    dp = dastur_papkasi(fayl)
    kodlar = pasport_kodlari(dp)
    kod = dastur_kodi(fayl)
    if dp is not None and isinstance(d.get("dastur"), str) and d["dastur"] != dp.name:
        h.xato(fayl, f"dastur «{d['dastur']}» — papka nomi «{dp.name}»")
    mp = re.match(r"^M(\d{2,3})-", fayl.parent.name)
    if dars_testi and mp and str(d.get("mashgulot")) != str(int(mp.group(1))):
        h.xato(fayl, f"mashgulot={d.get('mashgulot')} papka raqamiga ({int(mp.group(1))}) mos emas")
    indekslar = [0, 0, 0, 0]
    darajalar = {"oson": 0, "orta": 0, "qiyin": 0}
    eng_uzun_togri = 0
    for i, s in enumerate(savollar, 1):
        joy = f"{_nisbiy(fayl)} #{i}"
        if not isinstance(s, dict):
            h.xato(joy, "savol obyekt emas")
            continue
        sid = s.get("id")
        if not sid:
            h.xato(joy, "«id» yo'q")
        elif sid in h.savol_idlari:
            h.xato(joy, f"id «{sid}» takrorlangan (birinchi marta: {h.savol_idlari[sid]})")
        else:
            h.savol_idlari[sid] = _nisbiy(fayl)
        if dars_testi and mp and dp is not None and sid and not re.match(rf"^{kod}-M{mp.group(1)}-Q\d{{2}}$", str(sid)):
            h.xato(joy, f"id «{sid}» — «{kod}-M{mp.group(1)}-Q01» ko'rinishida bo'lishi kerak")
        if kodlar and s.get("natija") and not set(NATIJA_KODI.findall(str(s["natija"]))) <= kodlar:
            h.xato(joy, f"natija «{s['natija']}» pasportdagi kodlarda yo'q")
        if not str(s.get("savol", "")).strip():
            h.xato(joy, "savol matni bo'sh")
        v = s.get("variantlar")
        if not (isinstance(v, list) and len(v) == 4 and all(isinstance(x, str) and x.strip() for x in v)):
            h.xato(joy, "aniq 4 ta bo'sh bo'lmagan variant bo'lishi kerak")
            continue
        if len({x.strip().lower() for x in v}) != 4:
            h.xato(joy, "variantlar takrorlangan")
        for x in v:
            if TAQIQLANGAN_VARIANTLAR.search(x):
                h.xato(joy, f"taqiqlangan variant: «{x}»")
        t = s.get("togri")
        if not (isinstance(t, int) and not isinstance(t, bool) and 0 <= t <= 3):
            h.xato(joy, "«togri» 0 dan 3 gacha butun son bo'lishi kerak")
        else:
            indekslar[t] += 1
            if len(v[t]) == max(len(x) for x in v) and sum(len(x) == len(v[t]) for x in v) == 1:
                eng_uzun_togri += 1
        if not str(s.get("izoh", "")).strip():
            h.xato(joy, "«izoh» bo'sh")
        dr = s.get("daraja")
        if dr not in DARAJALAR:
            h.xato(joy, f"«daraja» {sorted(DARAJALAR)} dan biri bo'lishi kerak")
        else:
            darajalar[dr] += 1
        if dars_testi and not s.get("natija"):
            h.xato(joy, "«natija» (o'qitish natijasi kodi) yo'q")
        elif s.get("natija") and not NATIJA_KODI.search(str(s["natija"])):
            h.xato(joy, f"natija «{s['natija']}» — N1, N2 … ko'rinishida bo'lishi kerak")
        if not dars_testi and not (s.get("modul") or s.get("mehnat_funksiyasi") or s.get("natija")):
            h.xato(joy, "bank savolida «modul», «mehnat_funksiyasi» yoki «natija» bo'lishi kerak")
        umumiy_matn_tekshiruvi(fayl, json.dumps(s, ensure_ascii=False), h)
    n = len(savollar)
    rejada = reja_qatori(fayl) if dars_testi else {}
    if rejada:
        if sodda(d.get("mavzu")) != sodda(rejada["Mavzu"]):
            h.xato(fayl, f"mavzu «{str(d.get('mavzu'))[:60]}» — kalendar-rejada «{rejada['Mavzu'][:60]}»")
        sanoq = {k: 0 for k in NATIJA_KODI.findall(rejada["Natijalar"])}
        begona = set()
        for s in (x for x in savollar if isinstance(x, dict)):
            for k in NATIJA_KODI.findall(str(s.get("natija"))):
                if k in sanoq:
                    sanoq[k] += 1
                else:
                    begona.add(k)
        if begona:
            h.ogoh(fayl, f"savoldagi {', '.join(sorted(begona))} rejada shu darsga yozilmagan (rejada: {', '.join(sanoq)})")
        kam = [k for k, soni in sanoq.items() if soni < (2 if len(sanoq) < 5 else 1)]
        if kam:
            h.ogoh(fayl, f"{', '.join(kam)} bo'yicha savol kam — har kodga kamida {2 if len(sanoq) < 5 else 1} ta")
    if dars_testi and n == 10:
        if max(indekslar) > 4:
            h.xato(fayl, f"to'g'ri javoblar bir indeksda to'plangan {indekslar} — bitta indeks 4 martadan ko'p bo'lmasin")
        if (darajalar["oson"], darajalar["orta"], darajalar["qiyin"]) != (4, 4, 2):
            h.xato(fayl, f"qiyinlik taqsimoti {darajalar} — 4 oson, 4 o'rta, 2 qiyin bo'lishi kerak")
    elif n >= 20 and max(indekslar) > n * 0.4:
        h.xato(fayl, f"to'g'ri javoblar notekis taqsimlangan {indekslar}")
    if n >= 10 and eng_uzun_togri > n * 0.6:
        h.ogoh(fayl, f"{eng_uzun_togri}/{n} savolda to'g'ri javob eng uzun variant — chalg'ituvchilarni uzaytiring")
    return n


def dars_tekshir(papka: Path, h: Hisobot) -> dict:
    kod = dastur_kodi(papka)
    toplam = TIL_TOPLAMI if kod in TIL_DASTURLARI else ODDIY_TOPLAM
    if not re.match(r"^M\d{2,3}-[a-z0-9\-]+$", papka.name):
        h.xato(papka, "papka nomi «M07-qisqa-nom» ko'rinishida bo'lishi kerak (kichik lotin harf, raqam, tire)")
    mavjud = 0
    for nom in toplam:
        f = papka / nom
        if not f.exists():
            h.xato(papka, f"«{nom}» fayli yo'q")
            continue
        mavjud += 1
        if nom.endswith(".md"):
            s = md_tekshir(f, DARS_SARLAVHA_MAYDONLARI, h)
            m = re.match(r"^M(\d{2,3})-", papka.name)
            if m and s.get("mashgulot") and str(s["mashgulot"]).isdigit() and int(s["mashgulot"]) != int(m.group(1)):
                h.xato(f, f"sarlavhadagi mashgulot={s['mashgulot']} papka raqamiga ({int(m.group(1))}) mos emas")
        else:
            test_tekshir(f, h, dars_testi=True)
    hukm = hukm_tekshiruvi(papka / "tekshiruv.json", h)
    return {"toliq": mavjud == len(toplam), "hukm": hukm}


def kalendar_soatlari(fayl: Path) -> tuple[float | None, int]:
    """Kalendar-reja jadvalidagi «Soat» ustuni yig'indisi va qatorlar soni."""
    _, tanasi = sarlavha_va_matn(fayl.read_text(encoding="utf-8"))
    ustun = None
    jami = 0.0
    qatorlar = 0
    for qator in tanasi.split("\n"):
        if not qator.strip().startswith("|"):
            ustun = None if not qator.strip() else ustun
            continue
        kataklar = [k.strip() for k in qator.strip().strip("|").split("|")]
        if ustun is None:
            for i, k in enumerate(kataklar):
                if k.lower() in ("soat", "soatlar"):
                    ustun = i
            continue
        if all(re.match(r"^:?-{2,}:?$", k) for k in kataklar if k):
            continue
        if ustun < len(kataklar):
            birinchi = kataklar[0].lower()
            if birinchi.startswith("jami"):
                continue
            m = re.match(r"^(\d+(?:[.,]\d+)?)$", kataklar[ustun])
            if m:
                jami += float(m.group(1).replace(",", "."))
                qatorlar += 1
    return (jami if qatorlar else None), qatorlar


def dastur_tekshir(papka: Path, h: Hisobot) -> dict:
    natija = {"kod": papka.name, "hujjatlar": 0, "darslar": 0, "toliq": 0, "otdi": 0, "reja": None, "hukm": None}
    sarlavhalar = {}
    for nom in DASTUR_HUJJATLARI:
        f = papka / nom
        if not f.exists():
            h.xato(papka, f"«{nom}» yo'q")
            continue
        natija["hujjatlar"] += 1
        sarlavhalar[nom] = md_tekshir(f, HUJJAT_SARLAVHA_MAYDONLARI, h)
    kr = papka / "02-kalendar-reja.md"
    if kr.exists():
        s = sarlavhalar.get("02-kalendar-reja.md", {})
        jami_soat = s.get("jami_soat")
        mash = s.get("mashgulotlar_soni")
        if not jami_soat or not str(jami_soat).isdigit():
            h.xato(kr, "sarlavhada «jami_soat» (butun son) yo'q")
        if not mash or not str(mash).isdigit():
            h.xato(kr, "sarlavhada «mashgulotlar_soni» (butun son) yo'q")
        else:
            natija["reja"] = int(mash)
        yigindi, qatorlar = kalendar_soatlari(kr)
        if yigindi is None:
            h.xato(kr, "jadvalda «Soat» ustuni topilmadi yoki qatorlar yo'q")
        else:
            if jami_soat and str(jami_soat).isdigit() and abs(yigindi - int(jami_soat)) > 0.01:
                h.xato(kr, f"soatlar yig'indisi {yigindi:g} — jami_soat={jami_soat} ga teng bo'lishi kerak")
            if mash and str(mash).isdigit() and qatorlar != int(mash):
                h.xato(kr, f"jadvalda {qatorlar} ta mashg'ulot qatori — mashgulotlar_soni={mash} ga teng bo'lishi kerak")
    for qoshimcha in ("06-yozuvchi-yoriqnomasi.md", "qoshimcha/glossariy.md"):
        if not (papka / qoshimcha).exists():
            h.ogoh(papka, f"«{qoshimcha}» yo'q (dars yozuvchilar uchun kerak)")
    reja_tekshiruvi(papka, h)
    natija["hukm"] = hukm_tekshiruvi(papka / "tekshiruv.json", h)
    for f in sorted(papka.glob("tekshiruv-*.json")):
        hukm_tekshiruvi(f, h)
    hujjat_tekshiruvi(papka, h)
    eksport_tekshiruvi(papka, natija["reja"], h)
    takror_tekshiruvi(papka, h)
    darslar = papka / "darslar"
    if darslar.is_dir():
        for d in sorted(p for p in darslar.iterdir() if p.is_dir()):
            natija["darslar"] += 1
            r = dars_tekshir(d, h)
            natija["toliq"] += 1 if r["toliq"] else 0
            natija["otdi"] += 1 if r["hukm"] == "otdi" else 0
    for bank in sorted((papka / "baholash").glob("*.json")) if (papka / "baholash").is_dir() else []:
        n = test_tekshir(bank, h, dars_testi=False)
        if bank.name == "yakuniy-test-banki.json" and n < 200:
            h.ogoh(bank, f"to'liq emas: {n}/200 savol")
    for boshqa in sorted(papka.rglob("*.md")):
        if "darslar" in boshqa.parts or boshqa.name in DASTUR_HUJJATLARI or "ru" in boshqa.relative_to(papka).parts:
            continue
        md_tekshir(boshqa, HUJJAT_SARLAVHA_MAYDONLARI, h)
    return natija


def hujjat_tekshiruvi(papka: Path, h: Hisobot) -> None:
    """Pasport hajmi; C-dasturlarda «Moslashtirish», ingliz tilida «Darslar xaritasi» bo'limi."""
    kod = dastur_kodi(papka)
    matnlar = {n: (papka / n).read_text(encoding="utf-8") for n in ("00-pasport.md", "01-oquv-dasturi.md", "06-yozuvchi-yoriqnomasi.md") if (papka / n).exists()}
    if "00-pasport.md" in matnlar:
        n = soz_soni(sarlavha_va_matn(matnlar["00-pasport.md"])[1])
        chegara = 1200 if kod in (*MUTAXASSIS_SHART, *HUJJATI_SHART) else 900
        if n > chegara * 1.2:  # so'z sanog'i taxminiy, shuning uchun 20 foiz zaxira bilan
            h.ogoh(papka / "00-pasport.md", f"{n} so'z — {chegara} gacha bo'lishi kerak (1–2 bet)")
    for nom, matn in matnlar.items():
        if kod.startswith("C") and not re.search(r"^#{2,3}\s.*moslashtirish", matn, flags=re.MULTILINE | re.IGNORECASE):
            h.xato(papka / nom, "«Moslashtirish» bo'limi yo'q (C-dasturlarda shart)")
        if kod in TIL_DASTURLARI and nom.startswith("06") and not re.search(r"^##\s+Darslar xaritasi", matn, flags=re.MULTILINE | re.IGNORECASE):
            h.xato(papka / nom, "«Darslar xaritasi» bo'limi yo'q (ingliz tili dasturlarida shart)")


def eksport_tekshiruvi(papka: Path, reja: int | None, h: Hisobot) -> None:
    """eksport/onlinekurs.json: TZ 4.9-banddagi maydonlar, tartib va ochiq darslar."""
    f = papka / "eksport" / "onlinekurs.json"
    if not f.exists():
        return
    try:
        d = json.loads(f.read_text(encoding="utf-8"))
        kurs, bolimlar = d["course"], d["sections"]
        darslar = [(b, dars) for b in bolimlar for dars in b["lessons"]]
    except Exception as e:  # noqa: BLE001
        h.xato(f, f"tuzilma o'qilmadi (course, sections, lessons): {e!r}")
        return
    for k, chegara in (("title", 200), ("short_description", 300)):
        if not 0 < len(str(kurs.get(k) or "")) <= chegara:
            h.xato(f, f"course.{k} bo'sh yoki {chegara} belgidan uzun")
    for k in ("description", "what_you_learn", "requirements", "language"):
        if not kurs.get(k):
            h.xato(f, f"course.{k} yo'q yoki bo'sh")
    if kurs.get("level") not in KURS_DARAJALARI:
        h.xato(f, f"course.level «{kurs.get('level')}» — faqat {sorted(KURS_DARAJALARI)}")
    if not isinstance(kurs.get("price"), (int, float)):
        h.xato(f, "course.price son bo'lishi kerak")
    if [b.get("position") for b in bolimlar] != list(range(1, len(bolimlar) + 1)):
        h.xato(f, "bo'limlarning position qiymati 1 dan boshlab uzluksiz emas")
    for b in bolimlar:
        if [x.get("position") for x in b["lessons"]] != list(range(1, len(b["lessons"]) + 1)):
            h.xato(f, f"«{b.get('title')}»: darslarning position qiymati 1 dan boshlab uzluksiz emas")
    for _, dars in darslar:
        if not 0 < len(str(dars.get("title") or "")) <= 200 or not dars.get("description") or not dars.get("duration_minutes"):
            h.xato(f, f"dars «{str(dars.get('title'))[:50]}»: title, description yoki duration_minutes to'liq emas")
    if [i for i, (_, dars) in enumerate(darslar, 1) if dars.get("is_free_preview") is True] != [1, 2]:
        h.xato(f, "is_free_preview: true faqat birinchi ikki darsda bo'lishi kerak")
    if reja and len(darslar) != reja:
        h.xato(f, f"{len(darslar)} ta dars — rejada {reja} ta")


def savollar_lugati(fayl: Path) -> dict:
    """id -> savol. O'qib bo'lmasa, bo'sh lug'at: xatoning o'zini test_tekshir aytadi."""
    try:
        return {str(s.get("id")): s for s in json.loads(fayl.read_text(encoding="utf-8"))["savollar"]}
    except Exception:  # noqa: BLE001
        return {}


def markaz_tekshir(papka: Path, h: Hisobot) -> dict:
    natija = {"kod": papka.name, "savollar": 0, "amaliy": 0, "hujjatlar": 0}
    natija["hukm"] = hukm_tekshiruvi(papka / "tekshiruv.json", h)
    for f in sorted((papka / "bank").glob("tekshiruv-blok-*.json")):
        hukm_tekshiruvi(f, h)
    bloklar = sorted((papka / "bank").glob("blok-*.json"))
    yakun = {f"blok-{k}.json" for k in range(1, 7)} <= {b.name for b in bloklar}  # olti blok ham yozilgan
    keyin = []
    for nom in MARKAZ_FAYLLARI:
        if (papka / nom).exists():
            continue
        if nom[:2] in ("00", "01", "02") or (yakun and nom[:2] != "03"):
            h.xato(papka, f"«{nom}» yo'q")
        else:
            keyin.append(nom)
    if keyin:
        h.ogoh(papka, f"hali yo'q (T2 da yoziladi): {', '.join(keyin)}")
    for f in sorted((papka / "06-jarayon-hujjatlari").glob("*.md")):
        md_tekshir(f, HUJJAT_SARLAVHA_MAYDONLARI, h)
        if "LOYIHA" not in f.read_text(encoding="utf-8"):
            h.xato(f, "«LOYIHA» belgisi yo'q")
    for f in sorted(papka.glob("*.md")):
        natija["hujjatlar"] += 1
        md_tekshir(f, HUJJAT_SARLAVHA_MAYDONLARI, h)
    bank = papka / "03-nazariy-test-banki.json"
    if bank.exists():
        natija["savollar"] = test_tekshir(bank, h, dars_testi=False)
    amaliy = papka / "04-amaliy-topshiriqlar"
    if amaliy.is_dir():
        fayllar = sorted(amaliy.glob("*.md"))
        natija["amaliy"] = len(fayllar)
        for f in fayllar:
            md_tekshir(f, HUJJAT_SARLAVHA_MAYDONLARI, h)
    yigma = savollar_lugati(bank)
    yangi = [b for b in bloklar if not savollar_lugati(b) or any(yigma.get(i) != s for i, s in savollar_lugati(b).items())]
    if yangi:  # yig'ma bankka hali tushmagan bloklar; id lari undagi bilan takror sanalmasin
        eski, h.savol_idlari = h.savol_idlari, {}
        for b in yangi:
            test_tekshir(b, h, dars_testi=False)
        h.savol_idlari = {**h.savol_idlari, **eski}
        if bank.exists():
            h.ogoh(bank, f"{', '.join(b.name for b in yangi)} yig'ma bankda yo'q yoki o'zgargan — tools/boshqaruv.py bank-yig {dastur_kodi(papka)}")
        natija["savollar"] = len(set(yigma).union(*(savollar_lugati(b) for b in bloklar)))
    if natija["savollar"] < 300 or natija["amaliy"] < 15:
        matn = f"to'liq emas: {natija['savollar']}/300 savol, {natija['amaliy']}/15 amaliy topshiriq"
        (h.xato if yakun else h.ogoh)(papka, matn)
    return natija


BOSHI, OXIRI = "<!-- JADVAL:BOSHI -->", "<!-- JADVAL:OXIRI -->"


def readme_yangila(dasturlar: list[dict], markazlar: list[dict], h: Hisobot) -> None:
    qatorlar = [
        BOSHI,
        "",
        "### Dasturlar",
        "",
        "| Dastur | Hujjatlar | Darslar (to'liq / reja) | Tekshiruvdan o'tgan |",
        "|---|---|---|---|",
    ]
    for d in dasturlar:
        reja = d["reja"] if d["reja"] is not None else "?"
        qatorlar.append(
            f"| [{d['kod']}](dasturlar/{d['kod']}/) | {d['hujjatlar']}/{len(DASTUR_HUJJATLARI)}"
            f"{' · tekshiruvdan o`tgan'.replace('`', chr(39)) if d.get('hukm') == 'otdi' else ''} | "
            f"{d['toliq']} / {reja} | {d['otdi']} |"
        )
    if markazlar:
        qatorlar += ["", "### Malakani baholash vositalari", "", "| Kasb | Hujjatlar | Test savollari | Amaliy topshiriqlar |", "|---|---|---|---|"]
        for m in markazlar:
            qatorlar.append(f"| [{m['kod']}](baholash-markazi/{m['kod']}/) | {m['hujjatlar']} | {m['savollar']} | {m['amaliy']} |")
    qatorlar += [
        "",
        f"`[TEKSHIRILSIN]` belgilari: **{h.tekshirilsin}** · tekshiruv xatolari: **{len(h.xatolar)}** · ogohlantirishlar: **{len(h.ogohlantirishlar)}**",
        "",
        OXIRI,
    ]
    blok = "\n".join(qatorlar)
    readme = ILDIZ / "README.md"
    matn = readme.read_text(encoding="utf-8") if readme.exists() else "# tta-kontent\n"
    if BOSHI in matn and OXIRI in matn:
        matn = re.sub(re.escape(BOSHI) + r".*?" + re.escape(OXIRI), lambda _: blok, matn, flags=re.DOTALL)
    else:
        matn = matn.rstrip() + "\n\n## Holat jadvali\n\n" + blok + "\n"
    readme.write_text(matn, encoding="utf-8")


def main() -> int:
    ap = argparse.ArgumentParser(description="TTA o'quv kontenti tekshiruvi")
    ap.add_argument("yollar", nargs="*", help="dastur, dars yoki baholash-markazi papkasi")
    ap.add_argument("--hammasi", action="store_true", help="hamma dastur va baholash markazi papkalarini tekshirish")
    ap.add_argument("--readme", action="store_true", help="README.md dagi holat jadvalini yangilash (--hammasi bilan)")
    ap.add_argument("--jim", action="store_true", help="faqat yakuniy xulosani chiqarish")
    ap.add_argument("--tuzat", action="store_true", help="tekshirishdan oldin apostroflarni ' ga keltirish")
    a = ap.parse_args()

    h = Hisobot()
    dasturlar: list[dict] = []
    markazlar: list[dict] = []

    if a.hammasi:
        dp = ILDIZ / "dasturlar"
        if dp.is_dir():
            for p in sorted(x for x in dp.iterdir() if x.is_dir()):
                dasturlar.append(dastur_tekshir(p, h))
        mp = ILDIZ / "baholash-markazi"
        if mp.is_dir():
            for p in sorted(x for x in mp.iterdir() if x.is_dir()):
                markazlar.append(markaz_tekshir(p, h))
    for y in a.yollar:
        p = Path(y)
        if not p.is_absolute():
            p = (Path.cwd() / p).resolve()
        if a.tuzat and p.exists():
            print(f"tuzatildi: {tuzat(p)} fayl")
        if not p.exists():
            h.xato(p, "bunday yo'l yo'q")
        elif p.is_file():
            if p.suffix == ".json":
                test_tekshir(p, h, dars_testi=p.name == "test.json")
            else:
                md_tekshir(p, HUJJAT_SARLAVHA_MAYDONLARI, h)
        elif re.match(r"^M\d{2,3}-", p.name):
            dars_tekshir(p, h)
        elif p.parent.name == "baholash-markazi":
            markazlar.append(markaz_tekshir(p, h))
        elif p.parent.name == "dasturlar":
            dasturlar.append(dastur_tekshir(p, h))
        else:
            h.xato(p, "bu papka turini tanimadim: dasturlar/<kod>, dasturlar/<kod>/darslar/M..-.. yoki baholash-markazi/<kod> kutilgan")

    if not a.hammasi and not a.yollar:
        ap.print_help()
        return 2

    if a.readme:
        if not a.hammasi:
            print("--readme faqat --hammasi bilan ishlaydi", file=sys.stderr)
            return 2
        readme_yangila(dasturlar, markazlar, h)

    if not a.jim:
        for q in h.xatolar + h.ogohlantirishlar:
            print(q)
    print(
        f"\nXULOSA: {len(h.xatolar)} xato, {len(h.ogohlantirishlar)} ogohlantirish, "
        f"{h.tekshirilsin} ta [TEKSHIRILSIN]. " + ("O'TMADI" if h.xatolar else "O'TDI")
    )
    return 1 if h.xatolar else 0


if __name__ == "__main__":
    sys.exit(main())
