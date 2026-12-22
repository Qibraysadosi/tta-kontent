#!/usr/bin/env python3
"""TTA o'quv kontenti — tekshiruv skripti (faqat standart kutubxona).

Ishlatish:
    python3 tools/tekshir.py dasturlar/A1-buxgalteriya
    python3 tools/tekshir.py dasturlar/A1-buxgalteriya/darslar/M07-kassa
    python3 tools/tekshir.py baholash-markazi/B1-buxgalter
    python3 tools/tekshir.py --hammasi
    python3 tools/tekshir.py --hammasi --readme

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
    "amaliy.md": (250, None),
    "oquvchi-varagi.md": (400, None),
    "tinglash-matni.md": (200, None),
    "gapirish-kartochkalari.md": (150, None),
}
DARS_SARLAVHA_MAYDONLARI = [
    "dastur", "tur", "mashgulot", "modul", "mavzu", "soat",
    "mashgulot_turi", "holat", "mutaxassis_tekshiruvi", "manbalar",
]
HUJJAT_SARLAVHA_MAYDONLARI = ["dastur", "tur", "holat"]
DARAJALAR = {"oson", "orta", "qiyin"}
TAQIQLANGAN_VARIANTLAR = re.compile(
    r"(hammasi\s+to.?g.?ri|barchasi\s+to.?g.?ri|hech\s+biri|yuqoridagilarning\s+(hammasi|barchasi))",
    re.IGNORECASE,
)
# +998 dan keyin 9 raqam; "00" bilan boshlanadigan operator kodi mavjud emas — sintetik deb qabul qilinadi
TELEFON = re.compile(r"\+?998[\s\-()]*(\d{2})[\s\-()]*\d{3}[\s\-]*\d{2}[\s\-]*\d{2}")
TEKSHIRILSIN = re.compile(r"\[TEKSHIRILSIN")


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
    chegara = SOZ_CHEGARALARI.get(fayl.name)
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
        if not dars_testi and not (s.get("modul") or s.get("mehnat_funksiyasi") or s.get("natija")):
            h.xato(joy, "bank savolida «modul», «mehnat_funksiyasi» yoki «natija» bo'lishi kerak")
        umumiy_matn_tekshiruvi(fayl, json.dumps(s, ensure_ascii=False), h)
    n = len(savollar)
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
    hukm = None
    tj = papka / "tekshiruv.json"
    if tj.exists():
        try:
            hukm = json.loads(tj.read_text(encoding="utf-8")).get("hukm")
        except Exception as e:  # noqa: BLE001
            h.xato(tj, f"JSON o'qilmadi: {e}")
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
    natija = {"kod": papka.name, "hujjatlar": 0, "darslar": 0, "toliq": 0, "otdi": 0, "reja": None}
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
    darslar = papka / "darslar"
    if darslar.is_dir():
        for d in sorted(p for p in darslar.iterdir() if p.is_dir()):
            natija["darslar"] += 1
            r = dars_tekshir(d, h)
            natija["toliq"] += 1 if r["toliq"] else 0
            natija["otdi"] += 1 if r["hukm"] == "otdi" else 0
    for bank in sorted((papka / "baholash").glob("*.json")) if (papka / "baholash").is_dir() else []:
        test_tekshir(bank, h, dars_testi=False)
    for boshqa in sorted(papka.rglob("*.md")):
        if "darslar" in boshqa.parts or boshqa.name in DASTUR_HUJJATLARI or "ru" in boshqa.relative_to(papka).parts:
            continue
        md_tekshir(boshqa, HUJJAT_SARLAVHA_MAYDONLARI, h)
    return natija


def markaz_tekshir(papka: Path, h: Hisobot) -> dict:
    natija = {"kod": papka.name, "savollar": 0, "amaliy": 0, "hujjatlar": 0}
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
            f"| [{d['kod']}](dasturlar/{d['kod']}/) | {d['hujjatlar']}/{len(DASTUR_HUJJATLARI)} | "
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
