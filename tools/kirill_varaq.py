#!/usr/bin/env python3
"""Kirill yozuvidagi tarqatma varaqlar: faqat kirillni o'qiydigan o'quvchi uchun.

    python3 tools/kirill_varaq.py A3            # dasturning hamma tayyor darslari
    python3 tools/kirill_varaq.py A3 1 2 3      # faqat shu mashg'ulotlar

Har dars papkasidan `konspekt.md` va `amaliy.md`, `test.json` dan chop etiladigan `test.md` (kaliti alohida betda),
ishlanmadagi «varag'i» nomli ichki bo'limlar (so'rov, imzo) olinadi va `tools/alifbo.py` bilan kirillga o'giriladi.
Natija: `chiqish/kirill/<dastur papkasi>/M01/…`. Menyu tarjimasi varag'i dastur papkasining o'ziga tushadi.
Manba fayllar o'zgarmaydi; dars o'zgarsa, buyruq qayta ishga tushiriladi.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ILDIZ = Path(__file__).resolve().parent.parent
HARFLAR = "ABCD"


def kirillga(matn: str, chiqish: Path) -> None:
    chiqish.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile("w", suffix=".md", encoding="utf-8", delete=False) as f:
        f.write(matn)
        vaqtincha = Path(f.name)
    try:
        subprocess.run(
            [sys.executable, str(ILDIZ / "tools" / "alifbo.py"), "kirill", str(vaqtincha), "-o", str(chiqish)],
            check=True, stdout=subprocess.DEVNULL,
        )
    finally:
        vaqtincha.unlink()


def tanasi(yol: Path) -> str:
    """Front matter olib tashlangan matn: chop etiladigan varaqqa u kerak emas."""
    return re.sub(r"\A---\n.*?\n---\n", "", yol.read_text(encoding="utf-8"), count=1, flags=re.DOTALL).lstrip()


def test_varagi(yol: Path) -> str:
    d = json.loads(yol.read_text(encoding="utf-8"))
    q = [f"# {d['mashgulot']}-mashg'ulot testi. {d['mavzu']}", "", "Ism: ____________________", ""]
    kalit = ["", "---", "", "## O'qituvchi uchun: kalit", "", "| Savol | Javob | Izoh |", "|---|---|---|"]
    for i, s in enumerate(d["savollar"], 1):
        q += [f"**{i}. {s['savol']}**", ""]
        q += [f"- {HARFLAR[j]}) {v}" for j, v in enumerate(s["variantlar"])]
        q.append("")
        kalit.append(f"| {i} | {HARFLAR[s['togri']]} | {s['izoh'].replace('|', '/')} |")
    return "\n".join(q + kalit) + "\n"


def varaqlar(ishlanma: str) -> list[tuple[str, str]]:
    """Ishlanmadagi «### … varag'i» ichki bo'limlari: [(fayl nomi, matn)]."""
    natija = []
    for m in re.finditer(r"^### ([^\n]*varag'i)\n(.*?)(?=^#{2,3} |\Z)", ishlanma, flags=re.MULTILINE | re.DOTALL):
        nom = re.sub(r"[^a-z0-9]+", "-", m.group(1).lower().replace("'", "")).strip("-")
        natija.append((f"{nom}.md", f"# {m.group(1)}\n{m.group(2).rstrip()}\n"))
    return natija


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 1
    kod, raqamlar = sys.argv[1], {int(x) for x in sys.argv[2:]}
    papkalar = sorted((ILDIZ / "dasturlar").glob(f"{kod}-*"))
    if len(papkalar) != 1:
        print(f"«{kod}» dasturi topilmadi")
        return 1
    dastur = papkalar[0]
    joy = ILDIZ / "chiqish" / "kirill" / dastur.name
    soni = 0
    for dars in sorted((dastur / "darslar").glob("M*-*")):
        n = re.match(r"M(\d+)-", dars.name)
        if not n or (raqamlar and int(n.group(1)) not in raqamlar):
            continue
        sarlavha = (dars / "konspekt.md").read_text(encoding="utf-8") if (dars / "konspekt.md").exists() else ""
        if "holat: tekshirildi" not in sarlavha:
            continue
        maqsad = joy / f"M{n.group(1)}"
        for nom in ("konspekt.md", "amaliy.md"):
            kirillga(tanasi(dars / nom), maqsad / nom)
        kirillga(test_varagi(dars / "test.json"), maqsad / "test.md")
        for nom, matn in varaqlar(tanasi(dars / "dars-ishlanma.md")):
            kirillga(matn, maqsad / nom)
        soni += 1
    menyu = dastur / "qoshimcha" / "menyu-tarjimasi.md"
    if menyu.exists():
        kirillga(tanasi(menyu), joy / "menyu-tarjimasi.md")
    print(f"{dastur.name}: {soni} dars varaqlari chiqish/kirill/{dastur.name}/ da")
    return 0


if __name__ == "__main__":
    sys.exit(main())
