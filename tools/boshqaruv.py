#!/usr/bin/env python3
"""Boshqaruvchi uchun yordamchi: navbat, ijara, jurnal, holat, dars topshirig'i (faqat standart kutubxona).

    python3 tools/boshqaruv.py keyingi 8                     # navbatdagi bajarilmagan bandlar
    python3 tools/boshqaruv.py topshiriq A1 7                # 7-mashg'ulot yozuvchisi uchun: papka nomi, reja qatori, qo'shnilar, N kodlari;
                                                             # 01, 05 va 06 dan shu darsga tegishli joylar (--qisqa — ularsiz)
    python3 tools/boshqaruv.py qabul dasturlar/A1-…/darslar/M07-…   # tekshir.py + tekshiruv.json; joyida bo'lsa holat: tekshirildi
    python3 tools/boshqaruv.py yamoq dasturlar/A1-…/darslar/M07-…   # tekshiruv.json dagi tayyor yamoqlarni qo'llash;
                                                             # --sinov — yozmasdan ko'rish, --fayl — boshqa hukm fayli
    python3 tools/boshqaruv.py darslar [--filtr A1]          # har dasturda nechta dars tayyor, qaysi biri qaysi bosqichda, keyingisi
    python3 tools/boshqaruv.py yakunla dasturlar/A1-…/darslar/M07-…  # yamoq + tekshir.py + qabul + navbat belgisi + commit va push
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
import contextlib
import datetime as dt
import io
import json
import os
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


# ---------------------------------------------------------------------------
# topshiriq: 01, 05 va 06 dan shu darsga tegishli joylarni yig'ish
# ---------------------------------------------------------------------------
# Hujjatlarda dars raqami har xil yoziladi: «2–4, 9, 50», «15-, 26-darslar», «(52; manba: 13)», «- 5 — …», «- **23, 24.** …»,
# «37 da», «7 dan boshlab». Yonida esa narx, foiz, yil, band va ilova raqamlari turadi — ular dars raqami emas.
OXIRIGACHA = 999
_BANDI = r"\d{1,3}(?:[–—-]\d{1,3})?-?"
RAQAM_GURUHI = re.compile(
    rf"(?<![\w.,:/№+×÷=·–—-]){_BANDI}(?:(?:,\s+(?:va\s+)?|\s+va\s+|\s+yoki\s+|\s+hamda\s+){_BANDI})*(?!\w|[.,:]\d|[–—-]\d)")
RAQAM_EMAS = [re.compile(q) for q in (
    r"`[^`]*`", r"https?://\S+", r"\bmanba(?:lar)?:[^();|]*", r"№\s?\d+", r"(?<![\d,.])\d{1,3}(?:[ \u00a0]\d{3})+(?!\d)", r"\b\d{1,2}:\d{2}\b")]
KELISHIK = r"(?:da|dan|ga|gacha|dagi|dagidek)"
OLCHOV = re.compile(
    r"\s*(?:%|°|foiz|daqiqa|soniya|soat|kun|hafta|oy|yil|yosh|so'm|so'z|gap|ta\b|tadan|tasi|tacha|kishi|marta|ball|bet|band|qator|savol|dona|"
    r"bosh|nusxa|xona|[smk]?m\b|k?g\b|m?l\b|Vt?\b|A\b|Ohm|kadr|mijoz|variant|karta|varaq|qadam|bar[ao]var|o'quvchi|juft|jamoa|navbat|guruh|"
    r"tus\b|xil|tur|ish\b|ibora|o'rin|belgi|nuqta|slayd|ml|ming)", re.IGNORECASE)
JADVAL_CHIZIGI = re.compile(r"^\s*\|[\s:|-]+\|\s*$")
DARS_USTUNI = re.compile(
    r"^(?:qaysi )?(?:dars|darslar|darslarda|darsdan|mashg'ulot|mashg'ulotlar|mashg'ulotda|mashg'ulotlarda)(?: ochiladi)?$|^nazorat$", re.IGNORECASE)
JOY_USTUNI = re.compile(r"^(?:keyin )?qayerda (?:uchraydi|ishlatiladi|ishlatilgan|olinadi|kerak)$", re.IGNORECASE)
HAMMA_DARS = re.compile(
    r"\b(?:hamma|har)\s+(?:(?:bir|amaliy|keyingi)\s+)?(?:dars|mashg'ulot|konspekt|ish(?:da)?\b)|^hammasi\b|\bbor(?: har)? darslar|\bdoim\b", re.IGNORECASE)
KOD_CHEGARASI, JADVAL_CHEGARASI = 45, 14  # shundan uzun kod yoki jadvalning matni emas, qatorlari ko'rsatiladi


def dars_havolalari(matn: str, jami: int) -> list[tuple[list[tuple[int, int]], str, int, int]]:
    """Matndagi dars raqamlari: (oraliqlar, turi, boshi, oxiri).

    Turi: dars — «N-dars», «N-mashg'ulot»; qavs — «(N)», «(N; …)»; bosh — matn shu raqamdan boshlanadi; tire — «…; N — …»;
    nuqta — «…. N: …»; da, ga — «N da», «N ga»; oraliq — «57–60 bitta mavzu»; modul — «N-modul»; yalang — qolgani (faqat dars ustunida ishonchli).
    """
    m0 = matn
    for q in RAQAM_EMAS:
        m0 = q.sub(lambda m: "x" * len(m.group(0)), m0)
    natija, qavs = [], None
    for g in RAQAM_GURUHI.finditer(m0):
        bandlar = [[int(b.group(1)), int(b.group(2) or b.group(1)), bool(b.group(3)), g.start() + b.end()]
                   for b in re.finditer(r"(\d{1,3})(?:[–—-](\d{1,3}))?(-?)", g.group(0))]
        oldin, keyin = m0[:g.start()].rstrip(), m0[g.end():]
        if re.search(r"[×÷=+−≈≤≥<>→/]$", oldin) or re.search(r"\b0\d", g.group(0)) or any(a > b or b > jami or a < 1 for a, b, *_ in bandlar):
            continue
        ketma = re.match(r"\s*…\s*(\d{1,3})\b", keyin)  # «(16, 20, 24 … 56)»
        if ketma and len(bandlar) >= 3 and int(ketma.group(1)) <= jami:
            qadam = bandlar[-1][0] - bandlar[-2][0]
            if qadam > 0 and bandlar[-2][0] - bandlar[-3][0] == qadam:
                bandlar += [[x, x, False, bandlar[-1][3]] for x in range(bandlar[-1][0] + qadam, int(ketma.group(1)) + 1, qadam)]
                keyin = keyin[ketma.end():]
        soz = re.match(r"-([A-Za-z'’ʻʼ‘]+)", keyin)
        ichida = qavs is not None and ")" not in m0[qavs:g.start()]
        turi, modullar = "yalang", []
        if soz:
            s = re.sub(r"[’ʻʼ‘]", "'", soz.group(1).lower())
            if re.match(r"dars(?!lik)|mashg'ulot", s):
                turi = "dars"
                if re.match(r"-\S+dan boshlab\b", keyin):
                    bandlar[-1][1] = OXIRIGACHA
            elif re.fullmatch(KELISHIK, s):
                turi = "da" if s.startswith("da") and s != "dan" else "ga"
            else:  # boshqa narsaning raqami: 5-band, 12-aprel, 2-ilova; «36, 6-modul» — 36-dars va 6-modul, «1, 3 va 4-modullar» — uch modul
                olindi = [bandlar.pop()]
                while bandlar and (bandlar[-1][2] or s.startswith("modullar")):
                    olindi.append(bandlar.pop())
                modullar = [(a, b) for a, b, *_ in olindi] if s.startswith("modul") else []
        elif k := re.match(rf"\s+({KELISHIK})\b", keyin):
            turi = "da" if k.group(1) in ("da", "dagi", "dagidek") else "ga"
            if re.match(r"\s+dan boshlab\b", keyin):
                turi, bandlar[-1][1] = "da", OXIRIGACHA
        elif not re.match(r"\s*(?:$|[,;)\].|:*»]|\(|[—–]\s|va\s|ham\s)", keyin):  # «30 daqiqa», «12 kishidan»
            a, b, _, o = bandlar.pop()
            if a < b and not OLCHOV.match(keyin):
                natija.append(([(a, b)], "oraliq", g.start(), o))
        if modullar:
            natija.append((modullar, "modul", g.start(), g.end()))
        if not bandlar:
            continue
        keyin = m0[bandlar[-1][3]:]
        tugash = re.sub(r"\*+$", "", oldin)
        if turi != "dars":
            if oldin.endswith("("):
                # «12 (30)» — foiz, «N11 (4)» — savollar soni, «(5: XTQ …)» — manba, «(40 dan 30 ga)» — o'zgarish
                if re.search(r"(?:\d|\bN\d{1,2}\*{0,2}|shriftli)$", oldin[:-1].rstrip()) or re.match(r"\s*:", keyin) or turi == "ga":
                    continue
                qavs, turi = len(oldin) - 1, "qavs"
            elif ichida and turi != "ga" and not re.match(r"\s*:", keyin):
                turi = "qavs"
            elif not oldin.strip("*> ") and not re.match(r"\s*\)|\.\s[^*]*\*\*", keyin):  # «**1. Varaq nomi**» — tartib raqami
                turi = "bosh"
            elif turi == "yalang" and re.search(r"[:;,.]$", tugash) and re.match(r"\s*[—–]\s", keyin):
                turi = "tire"
            elif turi == "yalang" and re.search(r"[:;.]$", tugash) and re.match(r":\s+\D", keyin):
                turi = "nuqta"
        natija.append(([(a, b) for a, b, *_ in bandlar], turi, g.start(), bandlar[-1][3]))
    return natija


def bormi(havolalar: list, n: int, turlari: tuple[str, ...]) -> bool:
    return any(t in turlari and any(a <= n <= b for a, b in r) for r, t, *_ in havolalar)


class Hujjat:
    """Markdown fayl: bo'limlar (sarlavha, qator oralig'i) va bloklar (jadval, kod, band, abzas). Qatorlar 1 dan sanaladi."""

    def __init__(self, yol: Path) -> None:
        self.yol = yol
        self.qatorlar = [""] + (yol.read_text(encoding="utf-8").split("\n") if yol.exists() else [])
        self.bolimlar: list[dict] = []
        self.bloklar: list[dict] = []
        self._ajrat()

    def _ajrat(self) -> None:
        q, oxir = self.qatorlar, len(self.qatorlar) - 1
        i = 1
        if oxir and q[1].strip() == "---":  # YAML sarlavha
            i = next((k for k in range(2, oxir + 1) if q[k].strip() == "---"), 1) + 1
        while i <= oxir:
            if q[i].startswith("```"):
                j = next((k for k in range(i + 1, oxir + 1) if q[k].startswith("```")), oxir)
                tur = "kod"
            elif m := re.match(r"^(#{1,6})\s+(.*)$", q[i]):
                self.bolimlar.append({"daraja": len(m.group(1)), "nom": m.group(2).strip(), "boshi": i})
                i += 1
                continue
            elif q[i].strip().startswith("|"):
                j = i
                while j < oxir and q[j + 1].strip().startswith("|"):
                    j += 1
                tur = "jadval" if j >= i + 2 and JADVAL_CHIZIGI.match(q[i + 1]) else "abzas"
            elif not q[i].strip():
                i += 1
                continue
            else:
                tur = "band" if re.match(r"^\s*(?:[-*]|\d+[.)])\s", q[i]) else "abzas"
                j = i
                while j < oxir and q[j + 1].strip() and not re.match(r"^\s*(?:[-*]|\d+[.)])\s|^\s*\||^#{1,6}\s|^```|^>", q[j + 1]):
                    j += 1
            self.bloklar.append({"tur": tur, "boshi": i, "oxiri": j, "bolim": len(self.bolimlar) - 1})
            i = j + 1
        for k, b in enumerate(self.bolimlar):
            keyingi = [x["boshi"] for x in self.bolimlar[k + 1:] if x["daraja"] <= b["daraja"]]
            b["oxiri"] = self._qisqart(b["boshi"], (keyingi[0] if keyingi else oxir + 1) - 1)
            b["ozi"] = self._qisqart(b["boshi"], (self.bolimlar[k + 1]["boshi"] if k + 1 < len(self.bolimlar) else oxir + 1) - 1)
            b["ota"] = next((x for x in range(k - 1, -1, -1) if self.bolimlar[x]["daraja"] < b["daraja"]), None)

    def _qisqart(self, a: int, b: int) -> int:
        while b > a and not self.qatorlar[b].strip():
            b -= 1
        return b

    def matn(self, a: int, b: int | None = None) -> str:
        return "\n".join(self.qatorlar[a:(b or a) + 1])

    def bolim(self, nom: str, ichida: tuple[int, int] | None = None) -> dict | None:
        """Sarlavhasi shu nom bilan boshlanadigan bo'lim."""
        n = nom.lower().strip()
        for b in self.bolimlar:
            if b["daraja"] > 1 and b["nom"].lower().lstrip("«").startswith(n) and (not ichida or ichida[0] <= b["boshi"] <= ichida[1]):
                return b
        return None


def kataklar(qator: str) -> list[str]:
    return [k.strip() for k in re.split(r"(?<!\\)\|", qator.strip().strip("|"))]


def dars_ustunlari(bosh: list[str], qatorlar: list[list[str]], bolim: str, jami: int) -> dict[int, str]:
    """Dars raqamlari turadigan ustunlar: {ustun: "dars" yoki "joy"}. Sarlavhasi aytmasa, mazmuniga qarab topiladi."""
    natija = {}
    for i, k in enumerate(bosh):
        k = k.replace("*", "").strip()
        if DARS_USTUNI.match(k):
            natija[i] = "dars"
        elif JOY_USTUNI.match(k):
            natija[i] = "joy"
    if "dars" in natija.values() and natija.get(0) or re.search(r"\d", bolim) or not re.search(r"dars|mashg'ulot", bolim, re.IGNORECASE):
        return natija
    for i, k in enumerate(bosh):  # «Mashg'ulotlar bo'yicha raqamlar»: № — dars raqami; A7 dagi «Nuqta | O'qish | Yuzda birinchi marta»
        sonlar = [int(m.group(0)) for q in qatorlar if i < len(q) and (m := re.match(r"\d{1,3}(?=$|[,:–\s])", q[i]))]
        if i in natija or len(sonlar) < max(6, 0.9 * len(qatorlar)) or sonlar != sorted(sonlar) or not jami * 0.6 <= sonlar[-1] <= jami:
            continue
        if sum(a < b for a, b in zip(sonlar, sonlar[1:])) >= 0.6 * (len(sonlar) - 1):
            natija[i] = "dars"
    return natija


def gaplar(matn: str, ajratgich: str = "gap") -> list[str]:
    """Matnni gaplarga (yoki «;» bo'yicha bo'laklarga) bo'ladi; qavs, qo'shtirnoq va kod ichida bo'linmaydi."""
    natija, bosh, daraja, kod = [], 0, 0, False
    for i, c in enumerate(matn):
        if c == "`":
            kod = not kod
        elif kod:
            continue
        elif c in "(«“[":
            daraja += 1
        elif c in ")»”]":
            daraja = max(0, daraja - 1)
        elif daraja == 0 and (c == ";" if ajratgich == ";" else c in ".!?"):
            keyin = matn[i + 1:]
            if ajratgich == ";" or (re.match(r"\*{0,2}\s+[A-ZА-ЯЎҚҒҲ«“`*\[\d]", keyin) and not re.fullmatch(r"\s*\*{0,2}\d+\.", matn[bosh:i + 1])):
                if ajratgich != ";" and keyin.startswith("**"):
                    continue  # nuqta qalin yozuv ichida: «**Papka.** …» — sarlavha gapi matni bilan birga qoladi
                natija.append(matn[bosh:i + 1])
                bosh = i + 1
    if matn[bosh:].strip():
        natija.append(matn[bosh:])
    return [x.strip() for x in natija]


def _yorliq(matn: str) -> tuple[str, str, str]:
    """Ro'yxat bandi yoki abzas: (belgi, qalin sarlavha, qolgan matn)."""
    m = re.match(r"^(\s*(?:[-*]|\d+[.)]|>)\s+)?(\*\*[^*]+\*\*[^\s\w]*\s*)?", matn)
    return (m.group(1) or "").strip(), (m.group(2) or "").strip(), matn[m.end():]


def tegishli_gaplar(matn: str, n: int, jami: int, turlari: tuple[str, ...], modul: tuple[int, int] = (0, 0)) -> str:
    """Blokdan N ga tegishli gaplar. Blok butunlay N haqida bo'lsa («**N.** …», «N — …») — hammasi; tegishli joy bo'lmasa — bo'sh.

    modul — o'z modulining birinchi va oxirgi darsi: «57–60 bitta mavzu» kabi yalang oraliq faqat shu chegarada dars raqami.
    """
    matn = re.sub(r"\s*\n\s*", " ", matn)
    belgi, sarlavha, tana = _yorliq(matn)
    if re.search(r"yosh", sarlavha, re.IGNORECASE):  # «Yosh guruhlari: 15–18 — …» — yosh, dars emas
        turlari = ("dars",)
    elif re.search(r"boshqa modul", sarlavha, re.IGNORECASE):  # «kechki yorug'lik — 38 ga; narx — 52»
        turlari += ("ga", "chiziqcha")
    old = (belgi + " " if belgi else "") + (sarlavha + " " if sarlavha else "")
    bosh = ("dars", "qavs", "bosh") + (("nuqta",) if "nuqta" in turlari else ())
    h_sarlavha = dars_havolalari(sarlavha, jami)
    if h_sarlavha and "dars" in turlari and len(turlari) > 1:
        if bormi(h_sarlavha, n, bosh) and not re.match(r"\*\*\d+\.\s[^*]", sarlavha) or bormi([x for x in h_sarlavha if x[1] in ("dars", "qavs")], n, bosh):
            return old + tana
    natija, birinchi = [], True
    for gap in gaplar(tana):
        h = [x for x in _chiziqcha(gap, dars_havolalari(gap, jami)) if x[1] != "oraliq" or modul[0] <= x[0][0][0] and x[0][0][1] <= modul[1]]
        if birinchi and any(t in ("dars", "bosh") and o <= 2 and any(a <= n <= b for a, b in r) for r, t, o, _ in h) and "bosh" in turlari:
            # «Oraliq nazorat: 9-mashg'ulot, 30 daqiqa. …» — band boshidan N haqida; boshqa dars boshlanguncha hammasi olinadi
            if not re.match(r"\s*boshqa modul", sarlavha.strip("* "), re.IGNORECASE):
                qoldi = []
                for g2 in gaplar(tana)[1:]:
                    h2 = dars_havolalari(g2, jami)
                    if any(t in ("dars", "bosh") and o <= 2 for _, t, o, _ in h2) and not bormi(h2, n, ("dars", "bosh")):
                        break
                    qoldi.append(g2)
                bolak = _bolak(gap, h, n, jami, turlari) if not qoldi or len(gaplar(gap, ";")) > 3 else gap
                return old + " ".join([bolak] + qoldi)
        birinchi = False
        if bormi(h, n, turlari):
            natija.append(_bolak(gap, h, n, jami, turlari))
        elif natija and natija[-1] != "…":
            natija.append("…")
    if not natija or not any(x != "…" for x in natija):
        return ""
    while natija[-1] == "…":
        natija.pop()
    bosh_bilan = natija[0].startswith("…") or gaplar(tana)[0][:20] == natija[0][:20]
    return re.sub(r"…(?: …)+", "…", old + ("" if bosh_bilan else "… ") + " ".join(natija))


def _chiziqcha(gap: str, h: list) -> list:
    """«present perfect — 39; majhul nisbat — 50» ko'rinishidagi yalang'och raqamlarga «chiziqcha» turini beradi."""
    return [(r, "chiziqcha", a, b) if t == "yalang" and re.search(r"[—–]\s*$", gap[:a]) and re.match(r"\s*(?:[;.:,]|$)", gap[b:]) else (r, t, a, b)
            for r, t, a, b in h]


def _bolak(gap: str, h: list, n: int, jami: int, turlari: tuple[str, ...]) -> str:
    """Bir gapda bir necha dars «;» bilan sanalgan bo'lsa, faqat N ga tegishli bo'laklar qoladi."""
    bolaklar = gaplar(gap, ";")
    if len(bolaklar) < 2 or not any(t in turlari and not any(a <= n <= b for a, b in r) for r, t, *_ in h):
        return gap
    hs = [_chiziqcha(b, dars_havolalari(b, jami)) for b in bolaklar]
    kerak = set()
    for i, x in enumerate(hs):
        if not bormi(x, n, turlari):
            continue
        kerak.add(i)
        oxirgi = [t for r, t, *_ in x if any(a <= n <= b for a, b in r)]
        j = i - 1
        while "qavs" in oxirgi and j >= 0 and not any(t in turlari for _, t, *_ in hs[j]):  # «a; b (31)» — ikkalasi ham 31-dars
            kerak.add(j)
            j -= 1
        j = i + 1
        while "qavs" not in oxirgi and "dars" not in oxirgi and j < len(hs) and not any(t in turlari for _, t, *_ in hs[j]):  # «31 — a; b; 32 — c»
            kerak.add(j)
            j += 1
    natija, old = [], -1
    for i in sorted(kerak):
        if i != old + 1:
            natija.append("…")
        natija.append(bolaklar[i])
        old = i
    if old != len(bolaklar) - 1:
        natija.append("…")
    return " ".join(natija) if len(kerak) < len(bolaklar) else gap


def hamma_oqiydigan(h: Hujjat) -> tuple[list[tuple[str, int, int]], bool]:
    """06 boshidagi «Hamma yozuvchi o'qiydigan joylar: «A», «B» …» gapidan bo'limlar: (nomi, boshi, oxiri); gap topildimi."""
    birinchi = next((b["boshi"] for b in h.bolimlar if b["daraja"] == 2), len(h.qatorlar))
    kirish = [b for b in h.bloklar if b["boshi"] < birinchi and b["tur"] == "abzas"]
    gap = raqamli = ""
    for b in kirish:
        for g in gaplar(re.sub(r"\s*\n\s*", " ", h.matn(b["boshi"], b["oxiri"]))):
            if not gap and re.search(r"\b(?:hamma|har(?: bir)?) yozuvchi", g, re.IGNORECASE) and "o'qiy" in g and "«" in g:
                gap = g
            elif "raqami" in g and "«" in g:
                raqamli += g
    topildi = bool(gap)
    if not topildi:
        gap = "«Doimiy o'quv misoli», «Yozish qoidalari», «Xavfsizlik chegaralari», «Vakolat chegarasi»"
    natija, ota = [], None
    nomlar = list(re.finditer(r"«([^«»]+)»", gap))
    for i, m in enumerate(nomlar):
        keyin = gap[m.end():nomlar[i + 1].start() if i + 1 < len(nomlar) else len(gap)]
        if re.match(r"\s*(?:dagi|dan|da)?\s*(?:ikki |uch )?(?:jadval\w*\s+)?o'z\b", keyin):
            continue  # «Darslar xaritasi» dagi o'z qatori — yuqorida qatori chiqqan
        b = h.bolim(m.group(1))
        if keyin.strip() in ("boshidagi", "dagi") and b:  # «Bog'liqlik» boshidagi «Papka» va «Nom»
            ota = (b["boshi"], b["oxiri"])
            continue
        if ota and (x := _nomli_abzas(h, m.group(1), ota)):
            natija.append((f"«{m.group(1)}»", *x))
        elif b:
            boshi = re.match(r"\s*(?:ning\s+)?(bosh(?:i|idagi|lanishi)|kirish)\b", keyin)
            oxiri = b["ozi"] if boshi else b["oxiri"]
            if boshi and boshi.group(1) == "kirish":
                oxiri = max((x["oxiri"] for x in h.bloklar if b["boshi"] < x["boshi"] <= b["ozi"] and x["tur"] == "abzas"), default=b["ozi"])
            oxiri = min([oxiri] + [x["boshi"] - 1 for x in h.bolimlar if b["boshi"] < x["boshi"] <= oxiri and x["nom"].lower() in raqamli.lower()])
            natija.append((f"«{m.group(1)}»" + (" boshi" if oxiri < b["oxiri"] else ""), b["boshi"], h._qisqart(b["boshi"], oxiri)))
        elif x := _nomli_abzas(h, m.group(1)):
            natija.append((f"«{m.group(1)}»", *x))
        elif topildi or m.group(1) != "Vakolat chegarasi":
            natija.append((f"«{m.group(1)}» — 06 da topilmadi", 0, 0))
    return natija, topildi


def _nomli_abzas(h: Hujjat, nom: str, ichida: tuple[int, int] | None = None) -> tuple[int, int] | None:
    """«**Papka.** …» yoki «Yozish qoidalari:» abzasi, ortidagi ro'yxati bilan."""
    for k, b in enumerate(h.bloklar):
        if b["tur"] != "abzas" or (ichida and not ichida[0] <= b["boshi"] <= ichida[1]):
            continue
        matn = h.qatorlar[b["boshi"]].lower()
        if re.match(rf"(?:\*\*)?{re.escape(nom.lower())}(?:[.:]|\*\*|$)", matn):
            oxiri = b["oxiri"]
            if h.matn(b["boshi"], b["oxiri"]).rstrip("* ").endswith(":"):
                while k + 1 < len(h.bloklar) and h.bloklar[k + 1]["tur"] in ("band", "jadval") and h.bloklar[k + 1]["bolim"] == b["bolim"]:
                    k += 1
                    oxiri = h.bloklar[k]["oxiri"]
            return b["boshi"], oxiri
    return None


class Chiqish:
    """Yig'ilgan qismlarni bosib chiqaradi; bitta faylning bitta qatori ikki marta chiqmaydi."""

    def __init__(self) -> None:
        self.chiqqan: set[tuple[str, int]] = set()

    def yangi(self, h: Hujjat, boshi: int, oxiri: int | None = None) -> bool:
        kalitlar = {(h.yol.name, i) for i in range(boshi, (oxiri or boshi) + 1)}
        if kalitlar <= self.chiqqan:
            return False
        self.chiqqan |= kalitlar
        return True


def oraliq_matni(a: int, b: int) -> str:
    return f"{a}–{b}-qatorlar" if a != b else f"{a}-qator"


def katakda_bormi(katak: str, n: int, jami: int, modullar: dict[int, tuple[int, int]], turi: str) -> bool:
    """Dars raqamlari ustunidagi katak N ni qamraydimi: «2–4, 9», «15-, 26-darslar», «7 dan boshlab», «3-modul», «har modul oxirida»."""
    h = dars_havolalari(katak, jami)
    if any((t != "modul" and turi != "modul") and any(a <= n <= b for a, b in r) for r, t, *_ in h):
        return True
    if any((t == "modul" or turi == "modul") and any(a <= m <= b and modullar[m][0] <= n <= modullar[m][1] for a, b in r for m in modullar)
           for r, t, *_ in h):
        return not re.search(r"-modul\w*dan (?:boshqa|tashqari)", katak)
    if re.search(r"-modul\w*dan (?:boshqa|tashqari) hamma", katak):  # «3-moduldan boshqa hammasida»
        return True
    if re.search(r"\bhar(?: bir)? modul(?:ning)? (?:oxiri|so'ngi)", katak, re.IGNORECASE) and any(n == b for _, b in modullar.values()):
        return True
    return turi == "dars" and bool(HAMMA_DARS.search(katak))


def jadval_qatorlari(h: Hujjat, b: dict, n: int, jami: int, modullar: dict[int, tuple[int, int]]) -> tuple[list[int], bool]:
    """Jadvaldagi N ga tegishli qatorlar raqami va sarlavha qatorining o'zida N bormi (unda butun jadval shu darsniki)."""
    bosh = kataklar(h.qatorlar[b["boshi"]])
    raqamlar = list(range(b["boshi"] + 2, b["oxiri"] + 1))
    qatorlar = [kataklar(h.qatorlar[i]) for i in raqamlar]
    bolim = h.bolimlar[b["bolim"]]["nom"] if b["bolim"] >= 0 else ""
    ustunlar = dars_ustunlari(bosh, qatorlar, bolim, jami)
    if any(bormi(dars_havolalari(k, jami), n, ("dars", "qavs")) for k in bosh):
        return raqamlar, True
    for u in [u for u, t in ustunlar.items() if t == "joy"]:  # qahramonlar jadvali: «hamma modulda», «1, 2, 3, 5, 6» — bu yerda modul raqamlari
        ustun = [q[u] for q in qatorlar if u < len(q)]
        if any("modul" in k for k in ustun) and all(b <= len(modullar) for k in ustun for r, *_ in dars_havolalari(k, jami) for _, b in r):
            ustunlar[u] = "modul"
    natija = []
    for i, q in zip(raqamlar, qatorlar):
        boshlandi = min((a for r, *_ in dars_havolalari(q[0], jami) for a, _ in r), default=jami) if ustunlar.get(0) else jami
        for u, k in enumerate(q):
            if u in ustunlar and katakda_bormi(k, n, jami, modullar, ustunlar[u]) or \
                    u not in ustunlar and bormi(dars_havolalari(k, jami), n, ("dars", "qavs")) or \
                    ustunlar.get(u) == "joy" and boshlandi < n and HAMMA_DARS.search(k):  # «1 | imzo varag'i | hamma darsda»
                natija.append(i)
                break
    return natija, False


def jadval_chiqar(ch: Chiqish, h: Hujjat, b: dict, raqamlar: list[int], chekinish: str = "  ") -> list[str]:
    yangi = [i for i in raqamlar if ch.yangi(h, i)]
    return [chekinish + h.qatorlar[b["boshi"]].strip()] + [chekinish + h.qatorlar[i].strip() for i in yangi] if yangi else []


def yolakcha(h: Hujjat, k: int) -> str:
    """Bo'lim nomi, kerak bo'lsa otasi bilan: «Doimiy o'quv misoli → Narx hisobi»."""
    b = h.bolimlar[k]
    ota = h.bolimlar[b["ota"]]["nom"] if b["ota"] is not None and h.bolimlar[b["ota"]]["daraja"] > 1 else ""
    return (ota + " → " if ota and not re.match(r"Har modul", ota) else "") + b["nom"]


def dars_konteksti(dp: Path, n: int, qatorlar: list[dict], modul: int) -> None:
    """01, 05 va 06 dan N-mashg'ulotga tegishli hamma joy: matni yoki qator oralig'i."""
    jami, ch = len(qatorlar), Chiqish()
    modullar: dict[int, tuple[int, int]] = {}
    for r in qatorlar:
        a, b = modullar.get(r["modul"], (r["n"], r["n"]))
        modullar[r["modul"]] = (min(a, r["n"]), max(b, r["n"]))
    dastur_matni(Hujjat(dp / "01-oquv-dasturi.md"), n, jami, ch)
    h = Hujjat(dp / "06-yozuvchi-yoriqnomasi.md")
    if len(h.qatorlar) > 1:
        yoriqnoma(h, n, jami, modul, modullar, ch)
    else:
        print("\nYOZUVCHI YO'RIQNOMASI (06): fayl hali yo'q")
    raqamlar_05(Hujjat(dp / "05-yangilanadigan-raqamlar.md"), n, jami)


def dastur_matni(h: Hujjat, n: int, jami: int, ch: Chiqish) -> None:
    print("\nDASTURDAGI MATN (01-oquv-dasturi.md):")
    mazmun = h.bolim("3. Modullar mazmuni") or h.bolim("Modullar mazmuni")
    if not mazmun:
        mazmun = next((b for b in h.bolimlar if re.search(r"modul\w* mazmuni", b["nom"], re.IGNORECASE)), None)
    topildi = False
    for b in h.bloklar if mazmun else []:
        if not mazmun["boshi"] < b["boshi"] <= mazmun["oxiri"] or b["tur"] in ("jadval", "kod"):
            continue
        matn = re.sub(r"\s*\n\s*", " ", h.matn(b["boshi"], b["oxiri"]))
        m = re.match(r"\*\*\d+\.\d+\.[^*]*\*\*\s*\(([^)]*)\)", matn)  # mavzu: raqam faqat sarlavha yonidagi qavsda
        if bormi(dars_havolalari(m.group(1) if m else matn, jami), n, ("dars",)) and ch.yangi(h, b["boshi"], b["oxiri"]):
            print("  " + matn.strip())
            topildi = True
    if not topildi:
        print("  shu raqamli mavzu xatboshisi topilmadi" if len(h.qatorlar) > 1 else "  fayl hali yo'q")


def yoriqnoma(h: Hujjat, n: int, jami: int, modul: int, modullar: dict[int, tuple[int, int]], ch: Chiqish) -> None:
    har_modul = h.bolim("Har modul bo'yicha")
    ichida = (har_modul["boshi"], har_modul["oxiri"]) if har_modul else None
    ozi = h.bolim(f"{modul}-modul.", ichida) or h.bolim(f"{modul}-modul", ichida)
    birinchi = next((b["boshi"] for b in h.bolimlar if b["daraja"] == 2), len(h.qatorlar))
    toliq, gap_bor = hamma_oqiydigan(h)
    oqiladi = [(a, b) for _, a, b in toliq if a] + ([(ozi["boshi"], ozi["oxiri"])] if ozi else [])

    # b) jadval qatorlari
    print("\nYOZUVCHI YO'RIQNOMASI (06) — SHU DARSGA TEGISHLI QATORLAR:")
    korsatkich, oldingi, nechta = [], None, 0
    for b in h.bloklar:
        if b["tur"] != "jadval":
            continue
        raqamlar, butun = jadval_qatorlari(h, b, n, jami, modullar)
        if not raqamlar:
            continue
        if butun and len(raqamlar) > JADVAL_CHEGARASI:
            korsatkich.append((f"«{yolakcha(h, b['bolim'])}» jadvali", b["boshi"], b["oxiri"]))
            continue
        if butun and any(a <= b["boshi"] <= o for a, o in oqiladi):
            continue
        chiqadi = jadval_chiqar(ch, h, b, raqamlar)
        if chiqadi:
            if oldingi != b["bolim"]:
                print(f" «{yolakcha(h, b['bolim'])}»:")
                oldingi = b["bolim"]
            print("\n".join(chiqadi))
            nechta += 1
    if not nechta:
        print("  bunday qator yo'q")

    # c) o'z moduli bo'limi
    print(f"\n06 — SHU MODUL BO'LIMIDA {n} TILGA OLINGAN GAPLAR" + (f" ({oraliq_matni(ozi['boshi'], ozi['oxiri'])}):" if ozi else ":"))
    if not ozi:
        print(f"  {modul}-modul bo'limi topilmadi")
    else:
        turlari = ("dars", "qavs", "bosh", "tire", "nuqta", "da", "ga", "oraliq")
        nechta = bloklar_chiqar(h, ch, n, jami, turlari, (ozi["boshi"], ozi["oxiri"]), modullar[modul])
        if not nechta:
            print("  alohida gap yo'q — bo'limni to'liq o'qing")

    # qo'shimcha: qolgan bo'limlardagi band va abzaslar
    satrlar = []
    for k, bl in enumerate(h.bolimlar):
        if bl["boshi"] < birinchi or (ozi and ozi["boshi"] <= bl["boshi"] <= ozi["oxiri"]):
            continue
        boshqa_modul = bool(ichida and ichida[0] < bl["boshi"] <= ichida[1] and re.match(r"\d-modul", bl["nom"]))
        sarlavhada = bormi(dars_havolalari(bl["nom"], jami), n, ("dars", "qavs"))
        if sarlavhada or any(a <= bl["boshi"] and bl["ozi"] <= o for a, o in oqiladi):
            continue
        satrlar.append((k, boshqa_modul))
    print(f"\n06 — BOSHQA BO'LIMLARDA {n} TILGA OLINGAN BANDLAR:")
    nechta = 0
    for k, boshqa_modul in satrlar:
        bl = h.bolimlar[k]
        turlari = ("dars",) if boshqa_modul else ("dars", "qavs", "bosh", "tire", "nuqta", "da")
        nechta += bloklar_chiqar(h, ch, n, jami, turlari, (bl["boshi"], bl["ozi"]), (0, 0), f" «{yolakcha(h, k)}»:", oqiladi)
    if not nechta:
        print("  yo'q")

    # d) to'liq o'qiladigan bo'limlar
    print("\nTO'LIQ O'QILADIGAN BO'LIMLAR (06; Read: offset — birinchi qator, limit — qatorlar soni):")
    royxat = []
    kirish = [b for b in h.bloklar if b["boshi"] < birinchi and b["bolim"] >= 0]
    if kirish:
        royxat.append(("Fayl boshi", kirish[0]["boshi"], kirish[-1]["oxiri"]))
    royxat += toliq
    if ozi:
        if har_modul["ozi"] > har_modul["boshi"]:
            royxat.append((f"«{har_modul['nom']}» boshi", har_modul["boshi"], har_modul["ozi"]))
        royxat.append((f"«{ozi['nom']}»", ozi["boshi"], ozi["oxiri"]))
    for bl in h.bolimlar:  # sarlavhasida shu dars yoki shu modul raqami turgan bo'limlar
        if bl["daraja"] < 2 or (ozi and bl["boshi"] == ozi["boshi"]) or (ichida and ichida[0] < bl["boshi"] <= ichida[1]):
            continue
        hv = dars_havolalari(bl["nom"], jami)
        if bormi(hv, n, ("dars", "qavs")) or (any(t == "modul" and any(a <= modul <= b for a, b in r) for r, t, *_ in hv) and bl["oxiri"] - bl["boshi"] <= 80):
            royxat.append((f"«{bl['nom']}»", bl["boshi"], bl["oxiri"]))
    royxat += korsatkich
    oxirgi: list[tuple[int, int]] = []
    for nom, a, b in royxat:
        if a and any(x <= a and b <= y for x, y in oxirgi):
            continue
        if a:
            oxirgi.append((a, b))
        print(f"  {nom} — {oraliq_matni(a, b)}" if a else f"  {nom}")
    if not gap_bor:
        print("  (06 boshida «Hamma yozuvchi o'qiydigan joylar» gapi yo'q — ro'yxat odatdagi bo'limlardan tuzildi)")
    if not ozi:
        print(f"  {modul}-modul eslatmasi — 06 da topilmadi")


def bloklar_chiqar(h: Hujjat, ch: Chiqish, n: int, jami: int, turlari: tuple[str, ...], joy: tuple[int, int],
                   modul: tuple[int, int], sarlavha: str = "", oqiladi: list[tuple[int, int]] | None = None) -> int:
    """Berilgan qatorlar orasidagi band va abzaslardan N ga tegishli gaplarni chiqaradi; nechta band chiqqanini qaytaradi."""
    nechta = 0
    bloklar = [b for b in h.bloklar if joy[0] <= b["boshi"] <= joy[1]]
    for i, b in enumerate(bloklar):
        if b["tur"] in ("jadval", "kod") or any(a <= b["boshi"] <= o for a, o in oqiladi or []):
            continue
        matn = h.matn(b["boshi"], b["oxiri"])
        gap = tegishli_gaplar(matn, n, jami, turlari, modul)
        if not gap or not ch.yangi(h, b["boshi"], b["oxiri"]):
            continue
        if sarlavha and not nechta:
            print(sarlavha)
        nechta += 1
        print("  " + gap)
        # band ortidagi kod, jadval yoki ro'yxat: «16-dars, `kitoblar.py`:», «4-dars uchun jurnaldan sahifa:»
        ikki_nuqta = gap.rstrip("* ").endswith(":")
        if not ikki_nuqta and not re.search(r"`[^`]+\.(?:py|html|css|js|csv|json|txt)`", gap):
            continue
        for x in bloklar[i + 1:]:
            if x["tur"] == "band" and ikki_nuqta and b["tur"] == "abzas":
                if ch.yangi(h, x["boshi"], x["oxiri"]):
                    print("    " + h.matn(x["boshi"], x["oxiri"]).strip())
                continue
            if x["tur"] not in ("kod", "jadval") or x["tur"] == "jadval" and not ikki_nuqta:
                break
            if x["tur"] == "jadval" and dars_ustunlari(kataklar(h.qatorlar[x["boshi"]]), [], "", jami):
                break  # qatorlari dars raqami bo'yicha — kerakligi yuqorida chiqqan
            if x["oxiri"] - x["boshi"] + 1 > (KOD_CHEGARASI if x["tur"] == "kod" else JADVAL_CHEGARASI + 2):
                print(f"    → {x['tur']}: {oraliq_matni(x['boshi'], x['oxiri'])}")
            elif ch.yangi(h, x["boshi"], x["oxiri"]):
                print("\n".join("    " + q for q in h.qatorlar[x["boshi"]:x["oxiri"] + 1] if not JADVAL_CHIZIGI.match(q)))
            if x["tur"] == "jadval":
                break
    return nechta


def raqamlar_05(h: Hujjat, n: int, jami: int) -> None:
    print("\nYANGILANADIGAN RAQAMLAR (05):")
    nechta, sarlavha = 0, ""
    for b in h.bloklar:
        if b["tur"] != "jadval":
            continue
        bosh = kataklar(h.qatorlar[b["boshi"]])
        u = next((i for i, k in enumerate(bosh) if re.search(r"qayerda|qaysi dars|mashg'ulot|^dars", k, re.IGNORECASE)), len(bosh) - 1)
        raqamlar, oldingi = [], False
        for i in range(b["boshi"] + 2, b["oxiri"] + 1):
            q = kataklar(h.qatorlar[i])
            joy = q[u] if u < len(q) else ""
            if re.fullmatch(r"(?:o'sha|shu) (?:joy|dars|yer)\w*", joy.strip(". "), re.IGNORECASE):
                bor = oldingi
            else:
                kodlar = [(int(x.group(1)), int(x.group(2) or x.group(1))) for x in re.finditer(r"\bM0*(\d{1,3})(?:\s*[–-]\s*M0*(\d{1,3}))?\b", joy)]
                qolgan = re.sub(r"\([^)]*\)|\bM\d+\S*", " ", joy)
                bor = any(a <= n <= o for a, o in kodlar) or bormi(dars_havolalari(qolgan, jami), n, ("dars",)) or bool(HAMMA_DARS.search(qolgan))
            oldingi = bor
            if bor:
                raqamlar.append(i)
        if raqamlar:
            if sarlavha != h.qatorlar[b["boshi"]].strip():  # bir xil sarlavhali jadvallar ketma-ket kelsa, bir marta yetadi
                sarlavha = h.qatorlar[b["boshi"]].strip()
                print("  " + sarlavha)
            print("\n".join("  " + h.qatorlar[i].strip() for i in raqamlar))
            nechta += len(raqamlar)
    if not nechta:
        print("  bu darsga bog'langan raqam yo'q" if len(h.qatorlar) > 1 else "  fayl hali yo'q")


def topshiriq(kod: str, raqam: int, qisqa: bool = False) -> None:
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
    if not qisqa:
        dars_konteksti(dp, raqam, qatorlar, joriy["modul"])


# ---------------------------------------------------------------------------
# yamoq: tekshiruvchi hukm fayliga yozgan tayyor almashtirishlarni qo'llash
# ---------------------------------------------------------------------------
def yamoq_fayli(papka: Path, nom: object) -> Path | str:
    """Shu papka ichidagi fayl yo'li yoki rad etish sababi (matn)."""
    if not isinstance(nom, str) or not nom.strip():
        return "fayl nomi yozilmagan"
    nom = nom.strip()
    if Path(nom).is_absolute() or re.match(r"[A-Za-z]:|[\\/~]", nom):
        return f"«{nom}»: mutlaq yo'l mumkin emas"
    yol = papka / nom
    if ".." in Path(nom).parts or not yol.resolve().is_relative_to(papka.resolve()):
        return f"«{nom}»: fayl shu papkadan tashqarida"
    if re.fullmatch(r"tekshiruv.*\.json", yol.name, re.IGNORECASE) or re.fullmatch(r"tekshiruv.*\.json", yol.resolve().name, re.IGNORECASE):
        return f"«{nom}»: hukm fayli yamalmaydi"
    if not yol.is_file():
        return f"«{nom}»: fayl topilmadi"
    return yol.resolve()  # «./konspekt.md» va «konspekt.md» — bitta fayl


def boshliqsiz_joylar(matn: str, eski: str) -> list[tuple[int, int]]:
    """eski matnning bo'shliq va qator uzilishlarini hisobga olmagandagi hamma o'rni."""
    joylar = [i for i, c in enumerate(matn) if not c.isspace()]
    toza, qidir, natija = "".join(matn[i] for i in joylar), "".join(eski.split()), []
    k = toza.find(qidir) if qidir else -1
    while k >= 0:
        natija.append((joylar[k], joylar[k + len(qidir) - 1] + 1))
        k = toza.find(qidir, k + 1)
    return natija


def ochir(matn: str, a: int, b: int, md: bool) -> str:
    """Bo'lakni o'chiradi; ortidan qo'sh bo'shliq, bo'sh band yoki ortiqcha bo'sh qator qolmaydi."""
    old, key = matn[:a], matn[b:]
    if old.endswith(" ") and (not key or key[0] in " \r\n"):
        old = old[:-1]
    elif key.startswith(" ") and (not old or old[-1] == "\n"):
        key = key[1:]
    qator = old.rpartition("\n")[2] + re.match(r"[^\r\n]*", key).group(0)
    if md and re.fullmatch(r"\s*(?:[-*>]|\d+[.)])?\s*", qator):
        old = old[:len(old) - len(old.rpartition("\n")[2])]
        key = re.sub(r"^[^\r\n]*(?:\r?\n)?", "", key, count=1)
        if re.search(r"(?:^|\n)\r?\n$", old):
            key = re.sub(r"^(?:[ \t]*\r?\n)+", "", key)
    return old + key


def almashtir(matn: str, eski: str, yangi: str, md: bool = True) -> tuple[str, str, bool]:
    """Bitta yamoq: (matn, izoh, qo'llandimi). Izoh bo'sh bo'lsa — aynan moslik."""
    if eski.strip() == yangi.strip():
        return matn, "«eski» va «yangi» bir xil", False
    soni = matn.count(eski)
    if soni == 1:
        if eski in yangi and yangi in matn:  # «gap» → «gap va davomi»: davomi allaqachon turibdi
            return matn, "oldin qo'llangan", True
        a = matn.index(eski)
        return (matn[:a] + yangi + matn[a + len(eski):] if yangi.strip() else ochir(matn, a, a + len(eski), md)), "", True
    if soni > 1:
        return matn, f"{soni} marta uchraydi", False
    if len(yangi.strip()) >= 20 and matn.count(yangi) == 1:
        return matn, "oldin qo'llangan", True
    joylar = boshliqsiz_joylar(matn, eski)
    if len(joylar) != 1:
        return matn, "faylda topilmadi" if not joylar else f"aynan topilmadi, bo'shliqsiz {len(joylar)} marta uchraydi", False
    a, b = joylar[0]
    if eski[:1].isspace():
        yangi = yangi.lstrip()
    if eski[-1:].isspace():
        yangi = yangi.rstrip()
    return (matn[:a] + yangi + matn[b:] if yangi.strip() else ochir(matn, a, b, md)), "bo'shliq farqi bilan topildi", True


def json_butunmi(matn: str) -> bool:
    try:
        json.loads(matn)
        return True
    except ValueError:
        return False


def json_almashtir(matn: str, eski: str, yangi: str) -> tuple[str, str, bool]:
    """test.json uchun: matn faylda turganidek yoki o'quvchi ko'radigan ko'rinishda (\" va \\n belgilarisiz) yozilgan bo'lishi mumkin."""
    def ichki(s: str) -> str:
        return json.dumps(s, ensure_ascii=False)[1:-1]
    natija = almashtir(matn, eski, yangi, md=False)
    if natija[2] and (json_butunmi(natija[0]) or not json_butunmi(matn)):
        return natija
    boshqa = almashtir(matn, eski if natija[2] else ichki(eski), ichki(yangi), md=False)
    return boshqa if boshqa[2] and json_butunmi(boshqa[0]) else natija


def json_kalitlar(matn: str, i: int) -> dict[str, tuple[int, int]]:
    """i-o'rinda «{» bilan boshlangan obyekt kalitlari va qiymatlarining matndagi o'rni."""
    och, boshliq, natija = json.JSONDecoder(), re.compile(r"[\s,:]*"), {}
    i = boshliq.match(matn, i + 1).end()
    while matn[i] != "}":
        kalit, i = och.raw_decode(matn, i)
        a = boshliq.match(matn, i).end()
        _, b = och.raw_decode(matn, a)
        natija[kalit] = (a, b)
        i = boshliq.match(matn, b).end()
    return natija


def yamaldi_yoz(xom: str, indekslar: set[int]) -> str:
    """Hukm faylida ko'rsatilgan kamchiliklarga "yamaldi": true qo'shadi; faylning qolgan yozilishi o'zgarmaydi."""
    kutilgan = json.loads(xom)
    och, boshliq, qoshish = json.JSONDecoder(), re.compile(r"[\s,]*"), []
    i, oxir = json_kalitlar(xom, xom.index("{"))["kamchiliklar"]
    i, k = boshliq.match(xom, i + 1).end(), 0
    while i < oxir - 1:
        _, b = och.raw_decode(xom, i)
        if k in indekslar:
            kalitlar = json_kalitlar(xom, i)
            if "yamaldi" in kalitlar:
                qoshish.append((*kalitlar["yamaldi"], "true"))
            else:
                oxirgi = max((o for _, o in kalitlar.values()), default=i + 1)
                m = re.match(r"\{(\s*\n[ \t]*)", xom[i:b])  # har kalit alohida qatorda bo'lsa, shu chekinish bilan
                ajratgich = m.group(1) if m and "\n" in xom[oxirgi:b] else " "
                qoshish.append((oxirgi, oxirgi, ("," if kalitlar else "") + ajratgich + '"yamaldi": true'))
            kutilgan["kamchiliklar"][k]["yamaldi"] = True
        i, k = boshliq.match(xom, b).end(), k + 1
    for a, b, matn in reversed(qoshish):
        xom = xom[:a] + matn + xom[b:]
    if json.loads(xom) != kutilgan:
        raise ValueError("hukm faylini yangilab bo'lmadi")
    return xom


def yamoq(yol: str, hukm_nomi: str, sinov: bool) -> int:
    papka = Path(yol) if Path(yol).is_absolute() else ILDIZ / yol
    hukm = papka / hukm_nomi
    if not papka.is_dir() or not hukm.is_file():
        print(f"topilmadi: {hukm if papka.is_dir() else papka}")
        return 1

    def oqi(p: Path) -> str:
        with p.open(encoding="utf-8", newline="") as f:  # qator oxiri (\n yoki \r\n) saqlanadi
            return f.read()

    xom = oqi(hukm)
    try:
        kamchiliklar = [k if isinstance(k, dict) else {"joy": str(k)} for k in json.loads(xom).get("kamchiliklar") or []]
    except (ValueError, AttributeError, TypeError) as e:
        print(f"{hukm.name}: JSON o'qilmadi — {e}")
        return 1
    asl: dict[Path, str] = {}
    matnlar: dict[Path, str] = {}
    natijalar: list[list[dict]] = []
    for k in kamchiliklar:
        royxat = k.get("yamoq") or []
        qatorlar: list[dict] = []
        for y in [] if k.get("yamaldi") is True else royxat if isinstance(royxat, list) else [royxat]:
            x = {"fayl": None, "nom": "", "izoh": "", "boldi": False, "eski": ""}
            qatorlar.append(x)
            if not isinstance(y, dict) or not isinstance(y.get("eski"), str) or not isinstance(y.get("yangi"), str) or not y["eski"].strip():
                x["izoh"] = "«eski» yoki «yangi» matni yozilmagan"
                continue
            x["eski"] = " ".join(y["eski"].split())
            f = yamoq_fayli(papka, y.get("fayl") or k.get("fayl"))
            if isinstance(f, str):
                x["izoh"] = f
                continue
            x["fayl"], x["nom"] = f, str(y.get("fayl") or k.get("fayl"))
            if f not in matnlar:
                try:
                    asl[f] = matnlar[f] = oqi(f)
                except UnicodeDecodeError:
                    x["fayl"], x["izoh"] = None, "matn fayli emas"
                    continue
            if f.suffix == ".json":
                matnlar[f], x["izoh"], x["boldi"] = json_almashtir(matnlar[f], y["eski"], y["yangi"])
            else:
                matnlar[f], x["izoh"], x["boldi"] = almashtir(matnlar[f], y["eski"], y["yangi"])
            if not x["boldi"] and asl[f] != matnlar[f] and boshliqsiz_joylar(asl[f], y["eski"]):
                x["izoh"] += " (oldingi yamoq shu joyni o'zgartirgan)"
        natijalar.append(qatorlar)
    for f in [f for f in matnlar if f.suffix == ".json" and matnlar[f] != asl[f] and not json_butunmi(matnlar[f])]:
        matnlar[f] = asl[f]
        for x in [x for q in natijalar for x in q if x["fayl"] == f and x["boldi"]]:
            x["boldi"], x["izoh"] = False, "JSON buzildi — shu fayldagi hamma yamoq bekor"

    oldin = {i for i, k in enumerate(kamchiliklar) if k.get("yamaldi") is True}
    toliq = {i for i, q in enumerate(natijalar) if q and all(x["boldi"] for x in q)}
    yamoqli = sum(bool(k.get("yamoq")) for k in kamchiliklar)
    for i, q in enumerate(natijalar):
        if i in oldin:
            print(f"  {i + 1}. oldin yamalgan")
        elif q:
            print(f"  {i + 1}. {len(q)} yamoqdan {sum(x['boldi'] for x in q)} tasi qo'llan{'adi' if sinov else 'di'}")
        for j, x in enumerate(q, 1):
            if x["izoh"]:
                print(f"     {'+' if x['boldi'] else '−'} {j}-yamoq, {x['nom'] or '?'}: {x['izoh']}" + ("" if x["boldi"] else f" — «{x['eski'][:90]}»"))
    if not sinov:
        yozuvlar = {f: matnlar[f] for f in matnlar if matnlar[f] != asl[f]}
        if toliq:
            yozuvlar[hukm] = yamaldi_yoz(xom, toliq)
        for f, matn in yozuvlar.items():
            with f.open("w", encoding="utf-8", newline="") as chiq:
                chiq.write(matn)
    fayllar = sorted({x["nom"] for q in natijalar for x in q if x["fayl"] and matnlar[x["fayl"]] != asl[x["fayl"]]})
    print(("SINOV, hech narsa yozilmadi. " if sinov else "") + f"Kamchilik: {len(kamchiliklar)}, yamoqli: {yamoqli}, to'liq qo'llan"
          + ("adi" if sinov else "di") + f": {len(toliq)}" + (f", oldin yamalgan: {len(oldin)}" if oldin else "")
          + (f". O'zgar{'adigan' if sinov else 'gan'} fayllar: {', '.join(fayllar)}" if fayllar else ""))
    qolgan = [i for i in range(len(kamchiliklar)) if i not in toliq | oldin]
    if qolgan:
        print("QO'LLANMAGANLAR:")
        for i in qolgan:
            k = kamchiliklar[i]
            sabab = "yamoq yozilmagan" if not natijalar[i] else f"{sum(not x['boldi'] for x in natijalar[i])} ta yamog'i o'tmadi"
            print(f"  {i + 1}. [{k.get('ogirlik', '?')}] {k.get('fayl', '')} — {k.get('joy', '')} — {sabab}")
    return 1 if qolgan else 0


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


# TZ 6-bo'lim: A — 9 × 60, C — 5 × 120, D — 2 × 72 mashg'ulot; T4 — har dasturga va kasbga bittadan
REJA = {"A": 540, "CD": 744, "T4": 19}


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
    # Navbatga hali qo'shilmagan bosqichlar ham hisobga olinadi, aks holda foiz aldaydi.
    dars_id = re.compile(r"^T[23]-[A-D]\d-M\d+$")
    darslar = [b for b, i in bandlar if dars_id.match(i)]
    t2_dars = sum(1 for _, i in bandlar if re.match(r"^T2-A\d-M\d+$", i))
    t3_dars = sum(1 for _, i in bandlar if re.match(r"^T3-[CD]\d-M\d+$", i))
    t4_soni = sum(1 for _, i in bandlar if i.startswith("T4-"))
    jami = len(bandlar) + (REJA["A"] - t2_dars) + (REJA["CD"] - t3_dars) + max(0, REJA["T4"] - t4_soni)
    foiz = 100 * tayyor / jami if jami else 0
    oxirgi_dars = sum(1 for i in songgi if dars_id.match(i))
    qarash = [
        "## Bir qarashda",
        f"- Bajarildi: {tayyor} / {jami} band ({foiz:.1f}%)".replace(".", ",") + (f", chiqmagani: {chiqmadi}" if chiqmadi else ""),
        f"- Shundan darslar: {sum(b == 'x' for b in darslar)} / {REJA['A'] + REJA['CD']}",
        f"- Oxirgi 12 soatda: {len(songgi)} band, shundan {oxirgi_dars} dars",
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
    print("\n".join(qarash[1:5]))


def band_idsi(dars: Path) -> str:
    """Dars papkasidan navbatdagi band ID si: dasturlar/A1-…/darslar/M05-… → T2-A1-M05."""
    kod = dars.parent.parent.name.split("-")[0]
    return f"{'T2' if kod.startswith('A') else 'T3'}-{kod}-{dars.name.split('-')[0]}"


def dars_holati(dars: Path, belgilar: dict[str, str]) -> str:
    """Bitta dars papkasi navbatning qaysi bosqichida turibdi."""
    if belgilar.get(band_idsi(dars)) == "x":
        return "tayyor"
    if belgilar.get(band_idsi(dars)) == "!":
        return "chiqmadi"
    f = dars / "tekshiruv.json"
    if not f.exists():
        return "tekshiruvga" if len([x for x in dars.iterdir() if x.suffix in (".md", ".json")]) >= 6 else "yozilyapti"
    d = json.loads(f.read_text(encoding="utf-8"))
    ochiq = [k for k in d.get("kamchiliklar", []) if not k.get("yamaldi")]
    if d.get("hukm") == "otdi":
        return "qabulga" if not ochiq else f"qabulga ({len(ochiq)} ochiq kamchilik)"
    return "qayta tekshiruvga" if not ochiq else f"tuzatishga ({len(ochiq)} ochiq kamchilik)"


def darslar(filtr: str | None) -> None:
    """Hamma dasturning darslari: nechtasi tayyor, qaysi biri qaysi bosqichda, keyingi yoziladigani."""
    belgilar = {i: b for b, i in ((m.group(1), m.group(2)) for m in BAND.finditer(NAVBAT.read_text(encoding="utf-8")))}
    for papka in sorted((ILDIZ / "dasturlar").glob("[ACD]*-*")):
        kod = papka.name.split("-")[0]
        if filtr and not kod.startswith(filtr):
            continue
        rejada = reja(kod)
        bor = {p.name.split("-")[0]: p for p in (papka / "darslar").glob("M*-*")} if (papka / "darslar").exists() else {}
        holatlar = {n: dars_holati(p, belgilar) for n, p in sorted(bor.items())}
        tayyor = sum(h == "tayyor" for h in holatlar.values())
        keyingisi = next((r for r in rejada if r["belgi"] not in bor), None)
        qolgan = "; ".join(f"{n}: {h}" for n, h in holatlar.items() if h != "tayyor")
        print(f"{kod}: {tayyor}/{len(rejada)} tayyor · keyingi: {keyingisi['belgi'] + ' (' + str(keyingisi['modul']) + '-modul)' if keyingisi else 'hammasi yozilgan'}" + (f" · {qolgan}" if qolgan else ""))


def yakunla(yollar: list[str], baribir: bool) -> int:
    """Tekshirilgan darslarni bir yo'la yopadi: yamoqlar, tekshir.py, qabul, navbat belgisi, commit va push."""
    kod = 0
    for yol in yollar:
        dars = (ILDIZ / yol).resolve()
        bid, f = band_idsi(dars), dars / "tekshiruv.json"
        print(f"— {bid}")
        if not f.exists():
            print("  hukm fayli yo'q"); kod = 1
            continue
        nisbiy = str(dars.relative_to(ILDIZ))
        with contextlib.redirect_stdout(io.StringIO()):
            yamoq(nisbiy, "tekshiruv.json", False)
        d = json.loads(f.read_text(encoding="utf-8"))
        ochiq = [(i, k) for i, k in enumerate(d.get("kamchiliklar", []), 1) if not k.get("yamaldi")]
        jiddiy = sum(k.get("ogirlik") == "jiddiy" for k in d.get("kamchiliklar", []))
        print(f"  hukm: {d.get('hukm')} · kamchilik: {len(d.get('kamchiliklar', []))} (jiddiy {jiddiy}) · yamalmagani: {len(ochiq)}")
        for i, k in ochiq:
            print(f"    {i}. [{k.get('ogirlik')}] {k.get('fayl')} · {str(k.get('joy'))[:90]} — {str(k.get('tuzatish'))[:260]}")
        mavzu = next((r["mavzu"] for r in reja(bid.split("-")[1]) if r["belgi"] == bid.split("-")[2]), dars.name)
        yollari = [nisbiy]
        if d.get("hukm") == "otdi" and (not ochiq or baribir):
            if qabul(nisbiy):
                kod = 1
                continue
            belgi([bid], "x")
            if bid.startswith("T2-A3-"):
                subprocess.run([sys.executable, str(ILDIZ / "tools/kirill_varaq.py"), "A3", str(int(bid[-2:]))], check=False)
                yollari.append("chiqish")
            xabar, yollari = f"{bid}: {mavzu} (tekshiruvdan o'tdi)", yollari + ["NAVBAT.md", "holat/bajarildi.jsonl"]
        else:
            xabar = f"{bid}: tekshiruv bo'yicha tuzatildi" + (" (qayta tekshiruvga)" if not ochiq else ", davomi yozuvchida")
            print("  → " + ("qayta tekshiruvga" if not ochiq else "yozuvchiga (yuqoridagi ro'yxat)"))
        r = subprocess.run([str(ILDIZ / "tools/yubor.sh"), xabar, *yollari], cwd=ILDIZ, capture_output=True, text=True)
        print("  " + (r.stdout.strip().splitlines() or [r.stderr.strip()[-300:]])[-1])
    return kod


def main() -> int:
    ap = argparse.ArgumentParser(description="TTA kontent: boshqaruv vositasi")
    sp = ap.add_subparsers(dest="buyruq", required=True)
    p = sp.add_parser("keyingi"); p.add_argument("n", type=int, nargs="?", default=8); p.add_argument("--filtr")
    p = sp.add_parser("topshiriq"); p.add_argument("kod"); p.add_argument("raqam", type=int); p.add_argument("--qisqa", action="store_true")
    p = sp.add_parser("qabul"); p.add_argument("yollar", nargs="+")
    p = sp.add_parser("yamoq"); p.add_argument("papka"); p.add_argument("--fayl", default="tekshiruv.json"); p.add_argument("--sinov", action="store_true")
    p = sp.add_parser("belgi"); p.add_argument("idlar", nargs="+"); p.add_argument("belgi", choices=["x", "!", "_"])
    p = sp.add_parser("navbat-toldir"); p.add_argument("bosqich", choices=["T2", "T3"])
    p = sp.add_parser("bank-yig"); p.add_argument("kod")
    p = sp.add_parser("ijara"); p.add_argument("ishchi"); p.add_argument("--tugadi", action="store_true")
    sp.add_parser("ijara-holat")
    p = sp.add_parser("jurnal"); p.add_argument("ishchi"); p.add_argument("matn")
    p = sp.add_parser("holat"); p.add_argument("ishchi"); p.add_argument("--hozir")
    p = sp.add_parser("darslar"); p.add_argument("--filtr")
    p = sp.add_parser("yakunla"); p.add_argument("yollar", nargs="+"); p.add_argument("--baribir", action="store_true")
    a = ap.parse_args()
    if a.buyruq == "keyingi":
        keyingi(a.n, a.filtr)
    elif a.buyruq == "topshiriq":
        try:
            topshiriq(a.kod, a.raqam, a.qisqa)
            sys.stdout.flush()
        except BrokenPipeError:  # «… | head» chiqishni yopib qo'ydi — xato emas
            os.dup2(os.open(os.devnull, os.O_WRONLY), sys.stdout.fileno())
    elif a.buyruq == "qabul":
        return max(qabul(y) for y in a.yollar)
    elif a.buyruq == "yamoq":
        return yamoq(a.papka, a.fayl, a.sinov)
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
    elif a.buyruq == "darslar":
        darslar(a.filtr)
    elif a.buyruq == "yakunla":
        return yakunla(a.yollar, a.baribir)
    return 0


if __name__ == "__main__":
    sys.exit(main())
