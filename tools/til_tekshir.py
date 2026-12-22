#!/usr/bin/env python3
"""Ingliz tili dasturlari (C2–C5, D2) uchun qo'shimcha tekshiruv (faqat standart kutubxona).

`tekshir.py` umumiy qoidalarni tekshiradi; bu skript `umumiy/ingliz-tili-xaritasi.md` dagi kelishuvlarni:
taqvim, nazorat kodlari, «Darslar xaritasi» so'zlari (soni, takrori), asosiy ko'nikmalar navbati, kodlarning
`00`, `01`, `02`, `03` da bir xilligi, darajalararo takror so'zlar.

    python3 tools/til_tekshir.py C2            # bitta dastur
    python3 tools/til_tekshir.py --hammasi     # beshala dastur va ular orasidagi takror so'zlar
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ILDIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ILDIZ / "tools"))
import tekshir as T  # noqa: E402

C_TAQVIM = {"soni": 120, "modul": [(1, 14, 9, 5), (15, 28, 9, 5), (29, 42, 9, 5), (43, 56, 9, 5),
                                   (57, 72, 9, 7), (73, 88, 9, 7), (89, 104, 9, 7), (105, 120, 9, 7)],
            "nazorat": {14: "N1 N5 N10", 28: "N2 N4 N11", 42: "N3 N5 N8", 56: "N7 N9 N12", 72: "N2 N3 N6 N9 N10 N11",
                        88: "N1 N7 N12", 104: "N4 N6 N8", 118: "N2 N3 N4 N9 N10 N11",
                        119: "N1 N5 N6 N7 N8 N12", 120: "N1 N5 N6 N7 N8 N12"}}
D_TAQVIM = {"soni": 72, "modul": [(1 + 12 * i, 12 + 12 * i, 7, 5) for i in range(6)],
            "nazorat": {12: "N1 N5 N10", 24: "N2 N4 N11", 36: "N3 N7 N8", 48: "N6 N9 N10", 60: "N1 N11 N12",
                        71: "N2 N3 N4 N9 N10 N11", 72: "N1 N5 N6 N7 N8 N12"}}
DASTURLAR = {"C2": C_TAQVIM, "C3": C_TAQVIM, "C4": C_TAQVIM, "C5": C_TAQVIM, "D2": D_TAQVIM}
SOZ = {"C2": (8, 10), "C3": (8, 12), "C4": (10, 12), "C5": (12, 15)}
MATN = {"C2": (40, 150), "C3": (80, 220), "C4": (140, 300), "C5": (200, 400)}
KONIKMA = {"gapirish", "tinglash", "o'qish", "yozish", "nazorat"}
YOMON_NOM = re.compile(r"(^review\b|\b(unit|module|grammar|vocabulary)\b.*\breview\b|\brevision\b|\bpart\s+\d|\bcontinued\b)", re.IGNORECASE)


def soz_oraligi(kod: str, n: int, jadval: dict) -> tuple[int, int]:
    if kod != "D2":
        return jadval[kod]
    return jadval["C2"] if n <= 36 else jadval["C3"]


def sonlar(matn: str, eng_kop: int) -> set[int]:
    """Katakdagi mashg'ulot raqamlari; «119–120» oralig'i ochiladi, «N5» kabi kodlar hisobga olinmaydi."""
    toza = re.sub(r"\bN\d+\b", " ", matn)
    natija: set[int] = set()
    for a, b in re.findall(r"(\d+)(?:\s*[–-]\s*(\d+))?", toza):
        natija |= set(range(int(a), int(b) + 1)) if b and int(b) >= int(a) else {int(a)}
    return {x for x in natija if 1 <= x <= eng_kop}


def normal(soz: str) -> str:
    s = re.sub(r"\([^)]*\)", "", soz.lower()).strip(" .;*`«»\"")
    return re.sub(r"^(to|a|an|the)\s+", "", s).strip()


def jadval_top(fayl: Path, kerakli: list[str]) -> tuple[list[str], list[list[str]]] | None:
    if not fayl.exists():
        return None
    for bosh, qatorlar in T.jadvallar(T.sarlavha_va_matn(fayl.read_text(encoding="utf-8"))[1]):
        if all(any(k.lower() in b.lower() for b in bosh) for k in kerakli):
            return bosh, qatorlar
    return None


def ustun(bosh: list[str], nom: str) -> int:
    return next(i for i, b in enumerate(bosh) if nom.lower() in b.lower())


def dastur(kod: str) -> tuple[list[str], list[str], dict[str, int]]:
    xato, ogoh, lugat = [], [], {}
    papka = next(iter(sorted((ILDIZ / "dasturlar").glob(f"{kod}-*"))), None)
    if papka is None:
        return [f"{kod}: papka topilmadi"], [], {}
    taqvim = DASTURLAR[kod]
    eng, nazorat = taqvim["soni"], {n: set(k.split()) for n, k in taqvim["nazorat"].items()}

    reja = jadval_top(papka / "02-kalendar-reja.md", ["Mavzu", "Turi", "Soat", "Natijalar"])
    kod_dars: dict[str, set[int]] = {}
    if reja is None:
        xato.append("02: kalendar jadvali topilmadi")
    else:
        bosh, qatorlar = reja
        i_m, i_mv, i_t, i_n = ustun(bosh, "Modul"), ustun(bosh, "Mavzu"), ustun(bosh, "Turi"), ustun(bosh, "Natijalar")
        darslar = {int(T.son(q[0])): q for q in qatorlar if q and T.son(q[0]) is not None and len(q) >= len(bosh)}
        if sorted(darslar) != list(range(1, eng + 1)):
            xato.append(f"02: {len(darslar)} mashg'ulot, {eng} bo'lishi kerak")
        for m, (a, b, ar, am) in enumerate(taqvim["modul"], 1):
            blok = [darslar[n] for n in range(a, b + 1) if n in darslar]
            if any(str(int(T.son(q[i_m]) or 0)) != str(m) for q in blok):
                xato.append(f"02: {m}-modul {a}–{b}-mashg'ulotlar bo'lishi kerak")
            sanoq = (sum(q[i_t] == "aralash" for q in blok), sum(q[i_t] == "amaliy" for q in blok))
            if sanoq != (ar, am):
                xato.append(f"02: {m}-modulda aralash/amaliy {sanoq[0]}/{sanoq[1]}, {ar}/{am} bo'lishi kerak")
        for n, q in darslar.items():
            kodlar = set(re.findall(r"\bN\d+\b", q[i_n]))
            for k in kodlar:
                kod_dars.setdefault(k, set()).add(n)
            if n in nazorat and kodlar != nazorat[n]:
                xato.append(f"02: {n}-mashg'ulot kodlari {sorted(kodlar)}, xaritada {sorted(nazorat[n])}")
            mavzu = q[i_mv].replace("*", "").strip()
            sozlar = len(re.findall(r"[A-Za-z0-9'’\-]+", mavzu))
            if not 3 <= sozlar <= 8:
                ogoh.append(f"02: {n}-mashg'ulot mavzusi {sozlar} so'z — 3–7 bo'lsin: «{mavzu}»")
            if YOMON_NOM.search(mavzu):
                xato.append(f"02: {n}-mashg'ulot nomi mazmunsiz: «{mavzu}»")
            if n in nazorat and not re.search(r"\b(test|exam)\b", mavzu, re.IGNORECASE):
                xato.append(f"02: {n}-mashg'ulot — nazorat, nomida test yoki exam bo'lsin: «{mavzu}»")

    for fayl, kerakli, ust in (("00-pasport.md", ["Kod", "Qanday tekshiriladi"], "Qanday tekshiriladi"),
                               ("01-oquv-dasturi.md", ["Kod", "Qaysi nazoratda"], "Qaysi nazoratda"),
                               ("03-kompetensiya-matritsasi.md", ["Natija", "Qayerda tekshiriladi"], "Qayerda tekshiriladi")):
        t = jadval_top(papka / fayl, kerakli)
        if t is None:
            xato.append(f"{fayl[:2]}: «{ust}» ustuni bor jadval topilmadi")
            continue
        bosh, qatorlar = t
        for q in qatorlar:
            m = re.search(r"\bN\d+\b", q[0]) if q else None
            if not m or len(q) < len(bosh):
                continue
            kutilgan = {n for n in kod_dars.get(m.group(0), set()) if n in nazorat}
            bor = sonlar(q[ustun(bosh, ust)], eng)
            if bor != kutilgan:
                xato.append(f"{fayl[:2]}: {m.group(0)} — {sorted(bor)} yozilgan, 02 bo'yicha {sorted(kutilgan)}")
            if fayl.startswith("03"):
                dars_u = next((i for i, b in enumerate(bosh) if "o'rgatiladi" in b.lower()), None)
                if dars_u is not None:
                    orgatadi = {n for n in kod_dars.get(m.group(0), set()) if n not in nazorat}
                    yozilgan = sonlar(q[dars_u], eng) - set(nazorat)
                    if yozilgan != orgatadi:
                        xato.append(f"03: {m.group(0)} o'rgatiladigan mashg'ulotlar 02 bilan mos emas: "
                                    f"ortiqcha {sorted(yozilgan - orgatadi)[:8]}, yetishmaydi {sorted(orgatadi - yozilgan)[:8]}")

    xar = jadval_top(papka / "06-yozuvchi-yoriqnomasi.md", ["Mashg'ulot", "Grammatika", "Leksik mavzu", "Asosiy ko'nikma"])
    if xar is None:
        xato.append("06: «Darslar xaritasi» jadvali topilmadi")
        return xato, ogoh, lugat
    bosh, qatorlar = xar
    i_l, i_k, i_mt, i_g = ustun(bosh, "Leksik mavzu"), ustun(bosh, "Asosiy ko'nikma"), len(bosh) - 1, ustun(bosh, "Grammatika")
    raqamlar, sanoq = [], {}
    for q in qatorlar:
        if not q or T.son(q[0]) is None or len(q) < len(bosh):
            continue
        n = int(T.son(q[0]))
        raqamlar.append(n)
        kon = q[i_k].strip().lower()
        if kon not in KONIKMA:
            xato.append(f"06 xarita: {n} — asosiy ko'nikma «{q[i_k]}» ({', '.join(sorted(KONIKMA))} dan biri bo'lsin)")
        if n in nazorat:
            if kon != "nazorat":
                xato.append(f"06 xarita: {n} — nazorat mashg'uloti")
            if "takror" not in q[i_l].lower():
                xato.append(f"06 xarita: {n} — nazoratda yangi so'z bo'lmaydi («takror: …»)")
            continue
        sanoq[kon] = sanoq.get(kon, 0) + 1
        if not q[i_g].strip(" —-"):
            ogoh.append(f"06 xarita: {n} — grammatika katagi bo'sh")
        qism = q[i_l].split(":", 1)
        sozlar = [normal(x) for x in (qism[1] if len(qism) == 2 else qism[0]).split(",") if normal(x)]
        a, b = soz_oraligi(kod, n, SOZ)
        if len(qism) != 2:
            xato.append(f"06 xarita: {n} — leksik katak «mavzu: so'z, so'z» ko'rinishida emas")
        if not a <= len(sozlar) <= b:
            xato.append(f"06 xarita: {n} — {len(sozlar)} so'z, {a}–{b} bo'lishi kerak")
        for w in sozlar:
            if w in lugat:
                xato.append(f"06 xarita: «{w}» takror — {lugat[w]} va {n}")
            lugat.setdefault(w, n)
        a, b = soz_oraligi(kod, n, MATN)
        hajm = [int(x) for x in re.findall(r"(\d{2,3})\s*so'z", q[i_mt])]
        if not hajm:
            ogoh.append(f"06 xarita: {n} — matn uzunligi («120 so'z») yo'q")
        elif any(not a <= x <= b for x in hajm):
            ogoh.append(f"06 xarita: {n} — matn {hajm} so'z, {a}–{b} oralig'ida bo'lsin")
    if raqamlar != list(range(1, eng + 1)):
        xato.append(f"06 xarita: {len(raqamlar)} qator, 1–{eng} uzluksiz bo'lishi kerak")
    jami = sum(sanoq.values()) or 1
    for k in ("gapirish", "tinglash", "o'qish", "yozish"):
        ulush = sanoq.get(k, 0) / jami
        if not 0.18 <= ulush <= 0.34:
            ogoh.append(f"06 xarita: asosiy ko'nikma «{k}» — {sanoq.get(k, 0)} ta ({ulush:.0%}), taxminan teng bo'lsin")
    return xato, ogoh, lugat


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("kod", nargs="?", choices=sorted(DASTURLAR))
    ap.add_argument("--hammasi", action="store_true")
    a = ap.parse_args()
    if not a.kod and not a.hammasi:
        ap.error("dastur kodi yoki --hammasi kerak")
    kodlar = [k for k in DASTURLAR if any((ILDIZ / "dasturlar").glob(f"{k}-*"))] if a.hammasi else [a.kod]
    lugatlar, xatolar = {}, 0
    for k in kodlar:
        x, o, lugatlar[k] = dastur(k)
        for q in x:
            print(f"XATO   {k} {q}")
        for q in o:
            print(f"OGOH   {k} {q}")
        print(f"{k}: {len(x)} xato, {len(o)} ogohlantirish, {len(lugatlar[k])} yangi so'z. {'OTMADI' if x else 'OTDI'}")
        xatolar += len(x)
    tartib = [k for k in ("C2", "C3", "C4", "C5") if k in lugatlar]
    for i, yuqori in enumerate(tartib):
        for quyi in tartib[:i]:
            umumiy = sorted(set(lugatlar[yuqori]) & set(lugatlar[quyi]))
            if umumiy:
                print(f"OGOH   {yuqori}: {len(umumiy)} so'z {quyi} da ham «yangi»: "
                      + ", ".join(f"{w} ({quyi} {lugatlar[quyi][w]}, {yuqori} {lugatlar[yuqori][w]})" for w in umumiy[:40]))
    return 1 if xatolar else 0


if __name__ == "__main__":
    sys.exit(main())
