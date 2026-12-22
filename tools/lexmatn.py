#!/usr/bin/env python3
"""lex.uz dagi rasmiy hujjat matnini toza matn ko'rinishida o'qish (faqat standart kutubxona).

Nega kerak: me'yoriy hujjatlar uzun, ularni qayta hikoya emas, aynan rasmiy matndan o'qish kerak (TZ.md 2.5, 5.1).

Ishlatish:
    python3 tools/lexmatn.py 7577924                              # yuklab oladi, fayl yo'li va qisqa ma'lumotni chiqaradi
    python3 tools/lexmatn.py 7577924 --qidir "baholash vosita"    # mos qatorlar (regex, katta-kichik harf farqsiz)
    python3 tools/lexmatn.py 7577924 --qidir "16\\." --kontekst 4 # atrofidagi qatorlar bilan
    python3 tools/lexmatn.py 7577924 --qatorlar 120-180           # berilgan qatorlarni chiqarish
    python3 tools/lexmatn.py 7577924 --kirill                     # kirill yozuvidagi nashr (lotin nashri bo'sh chiqsa)
    python3 tools/lexmatn.py 4674902 --sana 01.01.2027            # shu sanadagi tahrir (kelgusi o'zgarishlarni ko'rish uchun)

Matn repodan tashqarida saqlanadi (/tmp/lexmatn/), repoga tushmaydi. Apostroflar oddiy ' belgisiga keltiriladi.
Hujjat raqami — lex.uz havolasidagi son: https://lex.uz/uz/docs/-7577924 → 7577924.
"""
from __future__ import annotations

import argparse
import html
import re
import sys
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

KESH = Path("/tmp/lexmatn")
SHOVQIN = re.compile(
    r"(Hujjatga taklif yuborish|Audioni tinglash|Hujjat elementidan havola olish|"
    r"Ҳужжатга таклиф юбориш|Аудиони тинглаш|Ҳужжат элементидан ҳавола олиш)"
)
BLOK = {"p", "div", "br", "tr", "li", "h1", "h2", "h3", "h4", "h5", "table", "section", "article"}
TASHLA = {"script", "style", "noscript", "svg", "head"}


class MatnOl(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.qismlar: list[str] = []
        self.tashla = 0

    def handle_starttag(self, teg, attrs):
        if teg in TASHLA:
            self.tashla += 1
        elif teg in BLOK:
            self.qismlar.append("\n")
        elif teg in ("td", "th"):
            self.qismlar.append(" | ")

    def handle_endtag(self, teg):
        if teg in TASHLA and self.tashla:
            self.tashla -= 1
        elif teg in BLOK:
            self.qismlar.append("\n")

    def handle_data(self, data):
        if not self.tashla:
            self.qismlar.append(data)


def tozala(matn: str) -> str:
    matn = html.unescape(matn)
    matn = SHOVQIN.sub(" ", matn)
    for belgi in "ʻʼ‘’`´":
        matn = matn.replace(belgi, "'")
    qatorlar = []
    for q in matn.split("\n"):
        q = re.sub(r"[ \t\u00a0]+", " ", q).strip(" |\t")
        if q and not re.fullmatch(r"[\W_]*", q):
            qatorlar.append(q)
    return "\n".join(qatorlar)


def yukla(raqam: str, kirill: bool, yangidan: bool, sana: str | None = None) -> Path:
    KESH.mkdir(parents=True, exist_ok=True)
    fayl = KESH / f"{raqam}{'-kirill' if kirill else ''}{'-' + sana if sana else ''}.txt"
    if fayl.exists() and not yangidan:
        return fayl
    manzil = f"https://lex.uz/docs/{raqam}" if kirill else f"https://lex.uz/uz/docs/-{raqam}"
    if sana:
        manzil += f"?ONDATE={sana}"
    sorov = urllib.request.Request(manzil, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(sorov, timeout=90) as javob:
        xom = javob.read().decode("utf-8", errors="replace")
    oluvchi = MatnOl()
    oluvchi.feed(xom)
    fayl.write_text(f"MANBA: {manzil}\n" + tozala("".join(oluvchi.qismlar)), encoding="utf-8")
    return fayl


def main() -> int:
    ap = argparse.ArgumentParser(description="lex.uz hujjatini toza matnda o'qish")
    ap.add_argument("raqam", help="hujjat raqami, masalan 7577924")
    ap.add_argument("--qidir", help="regex bo'yicha qatorlarni topish")
    ap.add_argument("--kontekst", type=int, default=0, help="topilgan qator atrofida nechta qator")
    ap.add_argument("--qatorlar", help="oraliq, masalan 120-180")
    ap.add_argument("--kirill", action="store_true")
    ap.add_argument("--yangidan", action="store_true", help="keshga qaramay qayta yuklash")
    ap.add_argument("--sana", help="shu sanadagi tahrir, KK.OO.YYYY")
    a = ap.parse_args()
    raqam = re.sub(r"\D", "", a.raqam.split("?")[0])
    if not raqam:
        print("Hujjat raqami noto'g'ri", file=sys.stderr)
        return 2
    try:
        fayl = yukla(raqam, a.kirill, a.yangidan, a.sana)
    except Exception as e:  # noqa: BLE001
        print(f"Yuklab bo'lmadi: {e}. WebFetch bilan urinib ko'ring.", file=sys.stderr)
        return 1
    qatorlar = fayl.read_text(encoding="utf-8").split("\n")
    if sum(map(len, qatorlar)) < 5000 and not a.kirill:
        print("DIQQAT: matn juda qisqa — bu hujjatning lotin nashri yo'q bo'lishi mumkin, --kirill bilan urinib ko'ring", file=sys.stderr)
    if a.qatorlar:
        bosh, _, oxir = a.qatorlar.partition("-")
        for i in range(max(1, int(bosh)), min(len(qatorlar), int(oxir or bosh)) + 1):
            print(f"{i}: {qatorlar[i - 1]}")
        return 0
    if a.qidir:
        andoza = re.compile(a.qidir, re.IGNORECASE)
        chiqqan: set[int] = set()
        topildi = 0
        for i, q in enumerate(qatorlar):
            if andoza.search(q):
                topildi += 1
                for j in range(max(0, i - a.kontekst), min(len(qatorlar), i + a.kontekst + 1)):
                    if j not in chiqqan:
                        chiqqan.add(j)
                        print(f"{j + 1}: {qatorlar[j]}")
                if a.kontekst:
                    print("--")
        print(f"[{topildi} ta mos qator · {fayl}]")
        return 0
    print(f"{fayl} · {len(qatorlar)} qator")
    for q in qatorlar[:12]:
        print("  " + q[:160])
    return 0


if __name__ == "__main__":
    sys.exit(main())
