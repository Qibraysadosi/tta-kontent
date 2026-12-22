#!/usr/bin/env python3
"""Boshqaruvchi uchun yordamchi: navbat, ijara, jurnal, holat, dars topshirig'i (faqat standart kutubxona).

    python3 tools/boshqaruv.py keyingi 8                     # navbatdagi bajarilmagan bandlar
    python3 tools/boshqaruv.py topshiriq A1 7                # 7-mashg'ulot yozuvchisi uchun kontekst (papka nomi, reja qatori, qo'shnilar, N kodlari)
    python3 tools/boshqaruv.py qabul dasturlar/A1-…/darslar/M07-…   # tekshir.py + tekshiruv.json; joyida bo'lsa holat: tekshirildi
    python3 tools/boshqaruv.py belgi T2-A1-M07 x             # navbatda belgilash: x — tayyor, ! — chiqmadi, _ — qaytarish
    python3 tools/boshqaruv.py navbat-toldir T2              # kalendar-rejalardan T2 (yoki T3) bandlarini aylanma tartibda qo'shish
    python3 tools/boshqaruv.py bank-yig B1                   # bank/blok-*.json larni 03-nazariy-test-banki.json ga yig'ish
    python3 tools/boshqaruv.py ijara asosiy                  # ijarani olish yoki yangilash; --tugadi — bo'shatish
    python3 tools/boshqaruv.py ijara-holat                   # hozir kim ishlayapti, faolmi
    python3 tools/boshqaruv.py jurnal asosiy "matn"          # JURNAL.md ga yozuv
    python3 tools/boshqaruv.py holat asosiy --hozir "…"      # HOLAT.md dagi raqamlar va jadvalni yangilash (matnli bo'limlar saqlanadi)

Boshqa sessiya (soatlik davomchi) ham shu vositalardan foydalanadi: TZ.md 7.4-sikl.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import subprocess
import sys
from pathlib import Path

ILDIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ILDIZ / "tools"))
import tekshir  # noqa: E402

NAVBAT, HOLAT, JURNAL = ILDIZ / "NAVBAT.md", ILDIZ / "HOLAT.md", ILDIZ / "JURNAL.md"
IJARA, BAJARILDI = ILDIZ / "holat" / "ijara.json", ILDIZ / "holat" / "bajarildi.jsonl"
BAND = re.compile(r"^- \[([ x!])\] (T\d-[A-Z0-9\-]+|T0-\d+)(.*)$", re.MULTILINE)
BOSQICHLAR = [
    ("T0", "tayyorgarlik"), ("T1", "hujjatlar to'plami"), ("T2", "A darslari va B vositalari"),
    ("T3", "C va D darslari"), ("T4", "yakuniy materiallar"), ("T5", "ruscha tarjima"), ("T6", "chuqurlashtirish"),
]
FAOL_DAQIQA = 90


def hozir() -> dt.datetime:
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0)


def iso(v: dt.datetime) -> str:
    return v.strftime("%Y-%m-%dT%H:%M:%SZ")


def dastur_yoli(kod: str) -> Path:
    for ota in ("dasturlar", "baholash-markazi"):
        for p in sorted((ILDIZ / ota).glob(f"{kod}-*")) if (ILDIZ / ota).is_dir() else []:
            if p.is_dir():
                return p
    sys.exit(f"{kod} papkasi topilmadi")


def qisqa_nom(mavzu: str, chegara: int = 38) -> str:
    """Papka nomi uchun: kichik lotin harf, raqam, tire."""
    s = mavzu.lower()
    for a, b in (("o'", "o"), ("g'", "g"), ("'", ""), ("«", ""), ("»", ""), ("²", "2")):
        s = s.replace(a, b)
    sozlar = [q for q in re.split(r"[^a-z0-9]+", s) if q]
    tashla = {"va", "bilan", "uchun", "yoki", "ham", "esa", "bir", "bu", "the", "and", "of", "a", "an", "to", "in"}
    nom = ""
    for q in [x for x in sozlar if x not in tashla] or sozlar:
        yangi = f"{nom}-{q}" if nom else q
        if len(yangi) > chegara:
            break
        nom = yangi
    return nom or "mavzu"


def reja(kod: str) -> list[dict]:
    """Kalendar-reja qatorlari: №, Modul (raqam), Mavzu, Turi, Soat, natija, uy vazifasi, kodlar, papka."""
    f = dastur_yoli(kod) / "02-kalendar-reja.md"
    if not f.exists():
        return []
    for bosh, qatorlar in tekshir.jadvallar(tekshir.sarlavha_va_matn(f.read_text(encoding="utf-8"))[1]):
        if tekshir.ustun_raqami(bosh, "Soat") is None or tekshir.ustun_raqami(bosh, "Mavzu") is None:
            continue
        u = {n: tekshir.ustun_raqami(bosh, n) for n in ("№", "Modul", "Mavzu", "Turi", "Soat", "Uy vazifasi", "Natijalar")}
        qila = next((i for i, k in enumerate(bosh) if "qila oladi" in k.lower()), None)
        natija = []
        jami = [q for q in qatorlar if q and tekshir.son(q[0]) is not None and len(q) >= len(bosh)]
        eni = max(2, len(str(len(jami))))
        for q in jami:
            n = int(tekshir.son(q[u["№"]]))
            m = re.search(r"\d+", q[u["Modul"]])
            mavzu = q[u["Mavzu"]].replace("*", "").strip()
            natija.append({
                "n": n, "modul": int(m.group(0)) if m else 0, "mavzu": mavzu, "turi": q[u["Turi"]], "soat": q[u["Soat"]],
                "qila": q[qila] if qila is not None else "", "uy": q[u["Uy vazifasi"]] if u["Uy vazifasi"] is not None else "",
                "kodlar": q[u["Natijalar"]] if u["Natijalar"] is not None else "",
                "papka": f"M{n:0{eni}d}-{qisqa_nom(mavzu)}", "belgi": f"M{n:0{eni}d}",
            })
        return natija
    return []


def topshiriq(kod: str, raqam: int) -> None:
    dp = dastur_yoli(kod)
    qatorlar = reja(kod)
    joriy = next((r for r in qatorlar if r["n"] == raqam), None)
    if not joriy:
        sys.exit(f"{kod} rejasida {raqam}-mashg'ulot topilmadi")
    bor = {p.name[:len(joriy["belgi"])]: p for p in (dp / "darslar").iterdir() if p.is_dir()} if (dp / "darslar").is_dir() else {}
    papka = bor.get(joriy["belgi"], dp / "darslar" / joriy["papka"])
    print(f"BAND: {kod}, {raqam}-mashg'ulot ({len(qatorlar)} dan) · {joriy['modul']}-modul · turi: {joriy['turi']} · {joriy['soat']} soat")
    print(f"PAPKA: {papka.relative_to(ILDIZ)}/")
    print(f"MAVZU: {joriy['mavzu']}\nNATIJA: {joriy['qila']}\nUY VAZIFASI: {joriy['uy']}\nKODLAR: {joriy['kodlar']}")
    print("\nSHU MODULDAGI MASHG'ULOTLAR (o'zingizniki ▶; oldingisi takrorlanmaydi, keyingisining mazmuni olib qo'yilmaydi):")
    for r in qatorlar:
        if r["modul"] == joriy["modul"] or abs(r["n"] - raqam) <= 1:
            tayyor = " [yozilgan: " + bor[r["belgi"]].name + "]" if r["belgi"] in bor and r["n"] != raqam else ""
            print(f"{'▶' if r['n'] == raqam else ' '} {r['n']}. ({r['modul']}-modul, {r['turi']}) {r['mavzu']} → {r['qila']}{tayyor}")
    ps = dp / "00-pasport.md"
    if ps.exists():
        kerak = set(tekshir.NATIJA_KODI.findall(joriy["kodlar"]))
        print("\nO'QITISH NATIJALARI (pasportdan, shu darsga tegishlisi):")
        for q in ps.read_text(encoding="utf-8").split("\n"):
            if set(tekshir.NATIJA_KODI.findall(q)) & kerak and len(q) < 600:
                print("  " + q.strip())
    print(f"\nTEST ID: {kod}-{joriy['belgi']}-Q01 … Q10")


def qabul(yol: str) -> int:
    p = (ILDIZ / yol).resolve() if not Path(yol).is_absolute() else Path(yol)
    h = tekshir.Hisobot()
    if re.match(r"^M\d{2,3}-", p.name):
        hukm = tekshir.dars_tekshir(p, h)["hukm"]
        fayllar = sorted(p.glob("*.md"))
    elif p.parent.name == "dasturlar":
        hukm = tekshir.dastur_tekshir(p, h)["hukm"]
        fayllar = sorted(p.glob("*.md")) + [f for f in [p / "qoshimcha" / "glossariy.md"] if f.exists()]
    else:
        hukm = tekshir.markaz_tekshir(p, h)["hukm"]
        fayllar = sorted(p.rglob("*.md"))
    for x in h.xatolar + h.ogohlantirishlar:
        print(x)
    if h.xatolar or hukm != "otdi":
        print(f"QABUL QILINMADI: {len(h.xatolar)} xato, hukm: {hukm}")
        return 1
    n = 0
    for f in fayllar:
        eski = f.read_text(encoding="utf-8")
        yangi = re.sub(r"^holat:\s*qoralama\b", "holat: tekshirildi", eski, count=1, flags=re.MULTILINE)
        if yangi != eski:
            f.write_text(yangi, encoding="utf-8")
            n += 1
    print(f"QABUL QILINDI: {p.name}, {n} faylda holat: tekshirildi, {len(h.ogohlantirishlar)} ogohlantirish, {h.tekshirilsin} [TEKSHIRILSIN]")
    return 0


def belgi(idlar: list[str], b: str) -> int:
    b = " " if b == "_" else b
    matn = NAVBAT.read_text(encoding="utf-8")
    xato = 0
    for i in idlar:
        yangi, n = re.subn(rf"^- \[[ x!]\] {re.escape(i)}(?=\s)", f"- [{b}] {i}", matn, count=1, flags=re.MULTILINE)
        if not n:
            print(f"topilmadi: {i}")
            xato = 1
            continue
        matn = yangi
        if b == "x":
            BAJARILDI.parent.mkdir(exist_ok=True)
            with BAJARILDI.open("a", encoding="utf-8") as f:
                f.write(json.dumps({"id": i, "vaqt": iso(hozir())}) + "\n")
    NAVBAT.write_text(matn, encoding="utf-8")
    return xato


def keyingi(n: int, filtr: str | None) -> None:
    for m in BAND.finditer(NAVBAT.read_text(encoding="utf-8")):
        if m.group(1) == " " and (not filtr or re.search(filtr, m.group(2))):
            print(m.group(2) + m.group(3))
            n -= 1
            if n <= 0:
                return


def navbat_toldir(bosqich: str) -> None:
    kodlar = [f"A{i}" for i in range(1, 10)] if bosqich == "T2" else ["C1", "C2", "C3", "C4", "C5", "D1", "D2"]
    matn = NAVBAT.read_text(encoding="utf-8")
    mavjud = {m.group(2) for m in BAND.finditer(matn)}
    rejalar = {k: reja(k) for k in kodlar if any((ILDIZ / "dasturlar").glob(f"{k}-*"))}
    qatorlar = []
    eng_kop = max((r["modul"] for q in rejalar.values() for r in q), default=0)
    for modul in range(1, eng_kop + 1):
        for k in kodlar:
            for r in rejalar.get(k, []):
                bid = f"{bosqich}-{k}-{r['belgi']}"
                if r["modul"] == modul and bid not in mavjud:
                    qatorlar.append(f"- [ ] {bid} — {r['mavzu']}: dars to'plami")
            oxirgi = max((r["modul"] for r in rejalar.get(k, [])), default=0)
            bid = f"{bosqich}-{k}-OR{modul}"
            if modul < oxirgi and bid not in mavjud:
                qatorlar.append(f"- [ ] {bid} — {modul}-modul: oraliq nazorat" + (" va xavfsizlik qo'llanmasi" if modul == 1 else ""))
        if bosqich == "T2":
            for b in ("B1", "B2", "B3"):
                bid = f"T2-{b}-{modul:02d}"
                if modul <= 6 and bid not in mavjud:
                    qatorlar.append(f"- [ ] {bid} — {b}: 50 test savoli" + (" va 3 amaliy topshiriq" if modul <= 5 else ", mezonlar, jarayon hujjatlari va qo'llanmalar"))
    m = re.search(rf"^## {bosqich} — .*?(?=^## |\Z)", matn, flags=re.MULTILINE | re.DOTALL)
    if not m or not qatorlar:
        print("qo'shiladigan band yo'q")
        return
    blok = m.group(0).rstrip() + "\n" + "\n".join(qatorlar) + "\n\n"
    NAVBAT.write_text(matn[:m.start()] + blok + matn[m.end():], encoding="utf-8")
    print(f"{bosqich}: {len(qatorlar)} band qo'shildi")


def bank_yig(kod: str) -> int:
    dp = dastur_yoli(kod)
    savollar, idlar = [], set()
    for f in sorted((dp / "bank").glob("blok-*.json"), key=lambda x: int(re.search(r"(\d+)", x.stem).group(1))):
        for q in json.loads(f.read_text(encoding="utf-8"))["savollar"]:
            if q["id"] in idlar:
                print(f"takror id: {q['id']} ({f.name})")
                return 1
            idlar.add(q["id"])
            savollar.append(q)
    if not savollar:
        print("blok topilmadi")
        return 1
    (dp / "03-nazariy-test-banki.json").write_text(
        json.dumps({"dastur": dp.name, "savollar": savollar}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{dp.name}: {len(savollar)} savol yig'ildi")
    return 0


def ijara(ishchi: str, tugadi: bool) -> int:
    d = json.loads(IJARA.read_text(encoding="utf-8")) if IJARA.exists() else {}
    if d.get("ishchi") not in (None, ishchi) and faolmi(d):
        print(f"BAND: hozir «{d['ishchi']}» ishlayapti (yangilandi {d['yangilandi']}) — ishga qo'l urmang")
        return 1
    boshlandi = d.get("boshlandi") if d.get("ishchi") == ishchi and not d.get("tugadi") else None
    d = {"ishchi": ishchi, "boshlandi": boshlandi or iso(hozir()), "yangilandi": iso(hozir()), "tugadi": tugadi}
    IJARA.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(d, ensure_ascii=False))
    return 0


def faolmi(d: dict) -> bool:
    if d.get("tugadi") or not d.get("yangilandi"):
        return False
    y = dt.datetime.strptime(d["yangilandi"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=dt.timezone.utc)
    return hozir() - y < dt.timedelta(minutes=FAOL_DAQIQA)


def jurnal(ishchi: str, matn: str) -> None:
    eski = JURNAL.read_text(encoding="utf-8").rstrip()
    qatorlar = "\n".join(f"- {q.strip()}" for q in matn.split("|") if q.strip())
    JURNAL.write_text(f"{eski}\n\n## {hozir():%Y-%m-%d %H:%M} UTC · {ishchi}\n{qatorlar}\n", encoding="utf-8")


def holat(ishchi: str, joriy: str | None) -> None:
    bandlar = [(m.group(1), m.group(2)) for m in BAND.finditer(NAVBAT.read_text(encoding="utf-8"))]
    tayyor = sum(b == "x" for b, _ in bandlar)
    chiqmadi = sum(b == "!" for b, _ in bandlar)
    chegara = hozir() - dt.timedelta(hours=12)
    songgi = set()
    if BAJARILDI.exists():
        for q in BAJARILDI.read_text(encoding="utf-8").splitlines():
            d = json.loads(q)
            if dt.datetime.strptime(d["vaqt"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=dt.timezone.utc) >= chegara:
                songgi.add(d["id"])
    matn = HOLAT.read_text(encoding="utf-8")
    toshkent = hozir() + dt.timedelta(hours=5)
    if joriy is None:
        m = re.search(r"^- Hozir: (.*)$", matn, flags=re.MULTILINE)
        joriy = m.group(1) if m else "—"
    foiz = round(100 * tayyor / len(bandlar)) if bandlar else 0
    qarash = [
        "## Bir qarashda",
        f"- Bajarildi: {tayyor} / {len(bandlar)} band ({foiz}%)" + (f", chiqmagani: {chiqmadi}" if chiqmadi else ""),
        f"- Oxirgi 12 soatda: {len(songgi)} band",
        f"- Hozir: {joriy}", "",
    ]
    jadval = ["## Bosqichlar", "| Bosqich | Jami | Tayyor |", "|---|---|---|"]
    for kod, nom in BOSQICHLAR:
        q = [b for b, i in bandlar if i.startswith(kod + "-")]
        jadval.append(f"| {kod} — {nom} | {len(q) if q else 'keyin qo`shiladi'.replace('`', chr(39))} | {sum(b == 'x' for b in q)} |")
    matn = re.sub(r"^Yangilandi: .*$", f"Yangilandi: {toshkent:%Y-%m-%d %H:%M} (Toshkent) · Ishchi: {ishchi}", matn, count=1, flags=re.MULTILINE)
    matn = re.sub(r"^## Bir qarashda\n.*?(?=^## )", lambda _: "\n".join(qarash) + "\n", matn, count=1, flags=re.MULTILINE | re.DOTALL)
    matn = re.sub(r"^## Bosqichlar\n.*\Z", lambda _: "\n".join(jadval) + "\n", matn, count=1, flags=re.MULTILINE | re.DOTALL)
    HOLAT.write_text(matn, encoding="utf-8")
    print("\n".join(qarash[1:4]))


def main() -> int:
    ap = argparse.ArgumentParser(description="TTA kontent: boshqaruv vositasi")
    sp = ap.add_subparsers(dest="buyruq", required=True)
    p = sp.add_parser("keyingi"); p.add_argument("n", type=int, nargs="?", default=8); p.add_argument("--filtr")
    p = sp.add_parser("topshiriq"); p.add_argument("kod"); p.add_argument("raqam", type=int)
    p = sp.add_parser("qabul"); p.add_argument("yollar", nargs="+")
    p = sp.add_parser("belgi"); p.add_argument("idlar", nargs="+"); p.add_argument("belgi", choices=["x", "!", "_"])
    p = sp.add_parser("navbat-toldir"); p.add_argument("bosqich", choices=["T2", "T3"])
    p = sp.add_parser("bank-yig"); p.add_argument("kod")
    p = sp.add_parser("ijara"); p.add_argument("ishchi"); p.add_argument("--tugadi", action="store_true")
    sp.add_parser("ijara-holat")
    p = sp.add_parser("jurnal"); p.add_argument("ishchi"); p.add_argument("matn")
    p = sp.add_parser("holat"); p.add_argument("ishchi"); p.add_argument("--hozir")
    a = ap.parse_args()
    if a.buyruq == "keyingi":
        keyingi(a.n, a.filtr)
    elif a.buyruq == "topshiriq":
        topshiriq(a.kod, a.raqam)
    elif a.buyruq == "qabul":
        return max(qabul(y) for y in a.yollar)
    elif a.buyruq == "belgi":
        return belgi(a.idlar, a.belgi)
    elif a.buyruq == "navbat-toldir":
        navbat_toldir(a.bosqich)
    elif a.buyruq == "bank-yig":
        return bank_yig(a.kod)
    elif a.buyruq == "ijara":
        return ijara(a.ishchi, a.tugadi)
    elif a.buyruq == "ijara-holat":
        d = json.loads(IJARA.read_text(encoding="utf-8"))
        print(json.dumps(d, ensure_ascii=False), "· FAOL" if faolmi(d) else "· bo'sh")
    elif a.buyruq == "jurnal":
        jurnal(a.ishchi, a.matn)
    elif a.buyruq == "holat":
        holat(a.ishchi, a.hozir)
    return 0


if __name__ == "__main__":
    sys.exit(main())
