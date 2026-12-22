#!/usr/bin/env python3
"""O'zbek lotin matnini (amaldagi imlo, o' va g' oddiy apostrof bilan) boshqa yozuvga o'girish (faqat standart kutubxona).

    python3 tools/alifbo.py kirill <fayl.md|json> [-o <chiqish>]   # kirill yozuvi
    python3 tools/alifbo.py yangi  <fayl.md|json> [-o <chiqish>]   # 2027-yil 22-apreldan kuchga kiradigan imlo: o'→ö, g'→ğ, sh→ş, ch→ç (O'RQ-1184)
    python3 tools/alifbo.py --sinov                                # ichki sinovlar

-o berilmasa, natija ekranga chiqadi. Manba fayl hech qachon o'zgarmaydi.

Tegilmaydi: teskari apostrofdagi kod, kod bloklari, havola va fayl nomlari, front matter (mavzu va kasb qiymatidan tashqari), JSON kalitlari va texnik
maydonlari (id, daraja, natija …), «N1», «M05», «7P» kabi kodlar, rim raqamlari, dastur va brend nomlari, inglizcha gaplar, kirillcha (ruscha) matn.
Qo'shimcha brenddan keyin ham o'giriladi: Word'da → Word'да.

So'z noto'g'ri chiqsa: brend yoki xorijiy so'z bo'lsa — BRENDLAR yoki XORIJIY ga, ruscha o'zlashma bo'lsa — OZAKLAR ga (ь bilan tugasa — YUMSHOQ ga)
qo'shing va oxiridagi SINOVLAR ga bitta juftlik yozing. ц, ь, ъ, йо, э — kirillchada alohida belgi, lotinchada ko'rinmaydi, shuning uchun lug'at kerak.
"""
from __future__ import annotations

import argparse
import functools
import json
import os
import re
import sys
from pathlib import Path

# ---------------------------------------------------------------------------
# Lotincha qoladigan nomlar. Bosh harfi shu yerdagidek yozilganda taniladi; qo'shimchasi alohida o'giriladi.
# ---------------------------------------------------------------------------
BRENDLAR = """
Windows Word Excel PowerPoint Outlook OneDrive OneNote Office Access Teams Edge Paint Copilot Bing Microsoft Defender Azure Skype Xbox
Google Gmail Chrome Drive Docs Sheets Slides Forms Meet Maps Translate Gemini Android YouTube Shorts Analytics Looker Pixel Lens Keep
Telegram Instagram Facebook WhatsApp Meta Messenger Threads TikTok Twitter LinkedIn Pinterest Viber Snapchat Reels Stories Direct Ads Manager Suite Business
Canva CapCut InShot DaVinci Resolve Shotcut Premiere Photoshop Illustrator Lightroom Figma Adobe Acrobat Audacity Blender GIMP Inkscape OBS Unsplash Pexels
LibreOffice OpenOffice Writer Calc Impress Draw Base Firefox Mozilla Opera Safari Linux Ubuntu macOS iOS iPhone iPad iPadOS MacBook Mac Apple Samsung Galaxy
Xiaomi Redmi Honor Huawei Lenovo Acer Asus Dell Canon Epson Logitech Intel Nvidia GeForce Ryzen Bluetooth Python JavaScript TypeScript Thonny Scratch
Fusion Fairlight GitHub Git React Node Django FastAPI Notion Trello Asana Slack Zoom Discord Tilda WordPress ChatGPT Claude Anthropic OpenAI Midjourney Suno HeyGen
Payme Click Uzcard Humo Visa Mastercard PayPal Upwork Fiverr Behance Amazon Wildberries Ozon Trendyol Spotify Netflix Wikipedia Hootsuite Pantone
Montserrat Roboto Arial Calibri Times Roman Verdana Tahoma Cambridge Oxford WorldSkills DigComp MediaInfo Tableau
Shift Enter Ctrl Alt Esc Tab Backspace Delete Insert Home End PageUp PageDown CapsLock NumLock Win Fn PrintScreen Wi-Fi
""".split()
# Lotin harfli qisqartmalar, birliklar va kod prefikslari. Bu yerda yo'q qisqartma o'zbekcha deb o'giriladi: BHM → БҲМ, MCHJ → МЧЖ.
QISQARTMALAR = """
SMM SMS PDF IT AI HTML CSS JS PHP SQL XML JSON YAML CSV SRT PNG JPG JPEG GIF SVG WEBP RAW MOV AVI WAV AAC ZIP RAR DOCX XLSX PPTX TXT ODT ODS XCF ISO USB HDMI
LAN WLAN VPN IP DNS URL HTTP HTTPS QR ID PIN SIM NFC GPS LED LCD OLED HD UHD HDR RGB CMYK HEX DPI PPI FPS SSD HDD RAM ROM CPU GPU BIOS OS PC UI UX API CRM ERP
KPI ROI ROAS CPA CPC CPM CPL CTR CR LTV AOV ER SEO SEM UTM CTA USP SWOT AIDA PR HR CV FAQ FIFO LIFO AVECO CEFR IELTS TOEFL ISCO ICDL ESCO AED PPE SPF PPD PE
PEN TN TT CAT FDA WHO CDC NHS NICE MHRA HSE OSHA ILO UK EU USA UTC UTF GMT IN SUM IF SUMIF AVERAGE MAX MIN COUNT ROUND VLOOKUP pH README SPSS UZS USD EUR RUB
""".split()
# Ko'p uchraydigan xorijiy so'zlar (kichik harf bilan ham): boshqacha yozilishi yo'q, lotincha qoladi.
XORIJIY = "reels stories story shorts feed live highlights insights followers follower leads lead email online offline smart sans dpi px fps kbps mbps".split()

# ---------------------------------------------------------------------------
# Kirill uchun istisnolar: o'zak va uning kirillchasi. O'zakdan keyin istalgan davomi kelishi mumkin; «*» bo'lsa — faqat ot qo'shimchalari
# (sirk* — sirkda → циркда, lekin sirka → сирка). Kirillchada ь bilan tugaydigan so'zlar — YUMSHOQ da: qo'shimcha qo'shilsa, ь tushadi (роль — ролни).
# ---------------------------------------------------------------------------
OZAKLAR = """
# ц so'z boshida
sirk* цирк; sirkul циркул; sirkulya циркуля; shtangensirkul штангенциркул; sikl* цикл; siklon циклон; sikloid циклоид; sement цемент; sex* цех
senzura цензура; silindr цилиндр; sink* цинк; sitrus цитрус; sitrat цитрат; sitramon цитрамон; sitata цитата; sitoplazma цитоплазма; sitolog цитолог
sisterna цистерна; siviliza цивилиза; sianid цианид; sirroz цирроз; sistit цистит; selsiy цельсий; sellyuloz целлюлоз; sellofan целлофан; sentner центнер
sentrifuga центрифуга; sentraliza централиза; seytnot цейтнот; sunami цунами; tsokol цокол; tsex* цех; tsirk* цирк; tsunami цунами
# ц so'z ichida
litsenz лиценз; litsey лицей; retsept рецепт; resept рецепт; protsess процесс; protsent процент; protsedura процедура; matritsa матрица; tablitsa таблица
shprits шприц; blits блиц; kvarts кварц; kvars* кварц; abzats абзац; abzas абзац; pitsa* пицца; pitstsa пицца; motsarella моцарелла; natsional национал
natsenka наценка; spets спец; spesifik специфик; spesial специал; sotsial социал; sosial социал; farmatsevt фармацевт; glitsin глицин; glitserin глицерин
kalsi кальци; medisina медицина; vaksin вакцин; aksiz* акциз; aksent акцент; aksept акцепт; insident инцидент; konsep концеп; konsert концерт; konsern концерн
konsentr концентр; konsessi концесси; kanselyar канцеляр; kansler канцлер; prinsip принцип; provinsi провинци; ensiklopedi энциклопеди; pinset пинцет
lanset ланцет; narsiss нарцисс; assosia ассоциа; dissiplin дисциплин; ssenari сценари; ssenograf сценограф; abssess абсцесс; fassi фасци
lyuminessent люминесцент; pasiyent пациент; porsi порци; proporsi пропорци; kommersi коммерци; resepsi рецепци; streptotsid стрептоцид
koeffitsiyent коэффициент; konditsioner кондиционер; ofitsiant официант; ofitser офицер; defitsit дефицит; mototsikl мотоцикл; velotsikl велоцикл
# «-ksiya, -psiya, -nsiya» dagi с: qolganida ц (funksiya, opsiya, stansiya)
vakansi ваканси; pensi пенси; ekspansi экспанси; anafilaksi анафилакси; epilepsi эпилепси; biopsi биопси; refleksi рефлекси; asfiksi асфикси
dispepsi диспепси; eklampsi эклампси; apopleksi апоплекси; avtopsi аутопси
# ь so'z ichida
albom альбом; albatros альбатрос; alfa* альфа; alpin альпин; altern альтерн; alt* альт; almanax альманах; alveol альвеол; alginat альгинат; aldegid альдегид
formaldegid формальдегид; apelsin апельсин; balzam бальзам; balneo бальнео; belgiya* бельгия; bilyard бильярд; budilnik будильник; bulvar бульвар
buldozer бульдозер; bulldozer бульдозер; dalton дальтон; delta* дельта; deltasimon дельтасимон; delfin дельфин; devalva девальва; fakult факульт
feldsher фельдшер; film фильм; filtr фильтр; infiltr инфильтр; folga* фольга; folklor фольклор; galvan гальван; gelmint гельминт; gilza гильза
gilotina гильотина; gildiya гильдия; golf* гольф; impuls импульс; insult инсульт; kalka* калька; kalkul калькул; katapult катапульт; kilka* килька
konsult консульт; kulmina кульмина; kult* культ; kultur культур; fizkultur физкультур; kultiv культив; kastryulka кастрюлька; losyon лосьон; malva* мальва
maltoza мальтоза; melxior мельхиор; molbert мольберт; multfilm мультфильм; multi мульти; multidissiplin мультидисциплин; multik* мультик; mulcha мульча
olxa* ольха; palto* пальто; palma* пальма; palpa пальпа; polsha* польша; pulmono пульмоно; puls* пульс; pulsa пульса; pulsoksimetr пульсоксиметр; pult* пульт
pulver пульвер; rezultat результат; rels* рельс; salto* сальто; saldo сальдо; salmonell сальмонелл; selderey сельдерей; shpilka шпилька; skalp* скальп
skalpel скальпел; skulpt скульпт; sulfat сульфат; persulfat персульфат; sulfid сульфид; talk* тальк; tilda* тильда; tyulpan тюльпан; ultra ультра
ultimat ультимат; vals* вальс; volt* вольт; voltmetr вольтметр; volfram вольфрам; vulgar вульгар; rezba* резьба; konki* коньки; xolodilnik холодильник
svetilnik светильник; kipyatilnik кипятильник; payalnik паяльник; rubilnik рубильник; valsovka вальцовка; valtsovka вальцовка
# ь yoki ъ dan keyin ю, я, е, ё
kompyuter компьютер; intervyu интервью; prevyu превью; penyuar пеньюар; tyutor тьютор; konyak коньяк; italyan итальян; brilyant бриллиант; inyeksi инъекци
konyunkt конъюнкт; adyutant адъютант; syomk съёмк; razyom разъём; obyom объём; podyom подъём; obyekt объект; subyekt субъект; podyezd подъезд; syezd съезд
razyezd разъезд; premyer премьер; karyer карьер; atelye ателье
# йо, э, ю, я va boshqa farqlar
rayon* район; mayonez майонез; mayor* майор; yogurt йогурт; yoga* йога; yodoform йодоформ; yodli йодли; york йорк; nyu* нью; dielektr диэлектр
polietilen полиэтилен; poliester полиэстер; poliefir полиэфир; influenser инфлюенсер; proekt проект; reestr реестр; budjet бюджет; broshura брошюра
parashut парашют; juri* жюри; primer* праймер; sentabr сентябр; oktabr октябр; bulleten бюллетен; ohm* ом; mo'jiza мўъжиза; mo'tadil мўътадил
mo'tabar мўътабар; mo'min мўъмин; mo'tod мўътод; no'mon нўъмон
"""
# Kirillchada ь bilan tugaydi; qo'shimcha olganda ь yozilmaydi (апрель — апрелда). «-el, -tel, -yul» bilan tugagan o'zlashmalar qoidadan topiladi.
YUMSHOQ = set("""
yanvar fevral aprel iyun iyul sentabr oktabr noyabr dekabr rol parol nol modul gel duel otel detal medal pedal emal moral festival gospital magistral diagonal
spiral vanil profil avtomobil stil gril fitil tekstil aerozol alkogol kontrol konsol tsokol rubl dubl ansambl spektakl kalendar inventar lager yakor bukvar
fonar sekretar shampun krovat tetrad pech neft rul sirkul shtangensirkul bulleten byulleten kreml kokteyl
""".split())
YUMSHOQ_EMAS = {"parallel", "detsibel", "fakel", "probel", "samuel"}
BIRLIKLAR = {"Hz": "Гц", "kHz": "кГц", "MHz": "МГц", "GHz": "ГГц", "kOhm": "кОм", "MOhm": "МОм", "kWh": "кВт·соат"}
YOD_FELI = re.compile(r"\s+(?:ol|bo'l|et|qil|ayt)")  # «yod oling» — ёд (xotira); boshqa joyda йод (dori)

# Inglizcha matnni tanish: bu so'zlar o'zbekchada yo'q
INGLIZ = set("""
the are was were been being and with for you your yours they them their theirs this that these those what when where which who whose whom why how have having
does doing done will would could should shall can can't cannot don't doesn't didn't isn't aren't wasn't weren't won't wouldn't couldn't shouldn't haven't
hasn't hadn't i'm i've i'll i'd you're you've you'll we're we've we'll they're they've it's that's there's here's what's let's he's she's she her hers its my
mine we ours from into onto about above below after before between during without within through because although though while until unless than then there
here some any many much more most less least few every each other another both either neither very too also just only even still yet already always never
often sometimes usually really please thank thanks hello goodbye sorry yes maybe good better best nice great right wrong left long short new young same
different first second third next last early late ready sure free busy happy easy hard say says said tell tells told ask asks asked answer speak speaking
talks talking listen read reads reading write writes writing wrote written know knows knew think thinks thought want wants wanted need needs needed like likes
liked love look looks looked see seen saw find finds found give gives gave given take takes took taken make makes made get gets got go goes going went gone
come comes coming came keep keeps kept let put turn turns starts started work works worked working help helps use uses used using try show shows shown send
sent buy bought paid meet meets meeting live lives living feel feels felt leave leaves open close wait change changes changed check checks choose teach
teacher teaching learn learning search reach touch catch watch switch launch lunch kitchen church beach speech french spanish english british danish irish
turkish polish finnish finished finishes wish wishes fresh fish dish brush push rush crash cash flash wash wished washing shop shops shopping shoes shoe shirt
share shared sharing sharp shape shipping shore shower shout shut shy sheet shelf shell shine shade shadow shake shame she'd she'll chance chair chain charge
charged charger charity charming chase cheap cheaper cheapest cheat cheer cheerful cheese chemistry chess chest chicken chief child children childhood
chocolate choice choir chose chosen branch bench breach coach march niche ouch rich richer such stretch stretched stitched sandwich scheme school schools
schedule scholarship headache technician technical technique tech architect archive chaos character chemical chronic chronological mechanic mechanical
orchestra stomach toothache achieve achievement achievable attach attached approach research researched researcher purchase exchange teachers beaches matches
pitches watches searches speeches branches publish published publisher establish established accomplish distinguish refurbished furnished punish vanish
rubbish selfish foolish fashion fashioned fashionable cushion bishop cashier usher ushered friendship leadership membership ownership partnership relationship
internship sponsorship township hardship workshop workshops threshold shareholder stakeholder household shortage shortlist shortly shoulder shoulders shouted
shoot shot shots showcase shuttle shrink dishes brushes crashes flashcard photograph photographer photography geography graph paragraph phone phones phrase
phrases alphabet emphasis physical physician physics pharmacy pharmacist friend friends people person woman women family house home room table street town
city country world water food money week weeks month months year years morning evening began begin beginning similar regular popular particular familiar
splash slash clash question questions sentence sentences word words verb verbs noun nouns tense tenses grammar vocabulary listening simple continuous perfect
present passive conditional massage massages visual engagement hand hands provide provides machine machines rate rates library european keyboard business
sales burns standards pain treatment treatments aid beauty falls guideline guidelines pressure average message messages exposure frame frames range light
portable number numbers response instant spend strength strengths opportunity opportunities else loop folder teachable learners learner student students match
sketch charter champion champions echo choke cherry hunch tranche upshot vouch glitch nutshell makeshift punchline shifts recharge purchasing changing
finishing distinguished dichotomy inasmuch tashkent uzbekistan finish training opening obtaining running meaning turning planning explaining donning signing
irregular lightning raining returning reasoning bargaining burning yearning sluggish relish happening warning winning cleaning gardening joining designing
complaining remaining containing maintaining questioning mentioning strengthening shortening agenda reported report reports might mustn't future unit units
team teams floor language languages relative example examples hedging letter letters gerund one's page pages small someone somebody something nothing
everything everyone anyone anything guided type types typing due volume instead remember run offer offers under lose lost miss missed night step steps safe
stay stayed update updates self life line lines level levels high higher full hold held mark note notes rise play played fast faster five four three six seven
eight nine ten text texts reason reasons opinion opinions payment payments date dates key desk terms side remote error errors problem problems probably
despite enjoy enjoyed break survey stage honest mixed dog cat summary summaries booking invoice invoices skill skills exam exams volunteer volunteers rather
quite almost enough around against
""".split())
# Bular o'zbekchada ham uchraydi (on, it, may, set …): faqat boshqa belgi bilan birga hisobga olinadi
INGLIZ_KUCHSIZ = set("a an i is it in on at to of or as am he me his him us our do did had has not no so if but by up be may must all old one two out off over down "
                     "too man men day time big set end hot cold red blue black white green air car bed".split())
# O'zbekcha matnning ishonchli belgisi: o', g', «q» (qu- dan boshqa), ko'p uchraydigan qo'shimcha yoki so'z
OZBEK_BELGISI = re.compile(
    r"o'(?!clock)|g'|'(?!(?:ll|re|ve|s|t|d|m|em)\b)[a-z]{2,}|q(?!u[aeio])|iy$|^(?!(?:mini|taxi|semi|multi|panda|soda)$)[a-z]{3,}(?:lar|ning|ni|ga|da|dan|ish|i)$|"
    r"^[a-z]{2,}(?:gan|moq|siz|lik|gacha|roq|lash|sang|mang|dim|dik|yapman|yapsan)$")
OZBEK = set("""
va bilan uchun bir har bu shu keyin yoki emas kerak bor ham esa uni unga undan ular siz sizga men menga biz bizga kim nima qayer qachon nega necha agar lekin
faqat yana avval endi hozir bugun kecha ertaga mumkin deb degan dars matn savol javob gap uy ish so'z ona ota bola aka opa kun oy yil soat daqiqa hafta jami
metr kitob daftar varaq stol xona doska rasm ovoz vaqt til misol mashq qoida shakl zamon ega kesim ot sifat son artikl ibora suhbat xabar xat elon ism odam
mijoz jamoa sana joy narx pul ming foiz ikki uch besh sakkiz oldin orqa yon tomon bosh oxir yaxshi yomon katta kichik eski uzun qisqa tez sekin oson erkin
aniq tayyor bepul tibbiyot nazorat test modul mavzu natija band qator jadval ustun belgi raqam tartib usul holat sabab maqsad reja loyiha hujjat manba umumiy
maxsus kuchli zaif juft guruh sinf tarjima takror yakun xulosa izoh eslatma diqqat masalan demak aks hamma boshqa bitta ikkita uchta beshta kabi orqali haqida
uchratish dastur imtihon ilova himoya kurs markaz marta yordam yozma kompyuter shart kasb xil talab daraja reklama standart malaka hisob xizmat tavsiya
telefon mehnat uyda sinov fayl taklif mutaxassis elektr namuna kod yosh mos davlat nizom ingliz xato hisobot uning grammatika tur yozib vaziyat ekran rezyume
hikoya yuz dalil kadr soch elektron yozuv mahsulot imzo vaucher intellekt olib fikr rang shunday montaj asbob vazifa dona kuzatuv vosita toza faol sahifa
tanaffus talaffuz ruxsat tajriba buyurtma bemor surat juma dushanba seshanba chorshanba payshanba shanba yakshanba maktab darhol akademik muddat sertifikat
yakka shifokor hech ishlab maslahat nusxa jihoz soniya davom slayd albatta zaxira leksika guvohnoma narsa murojaat texnik suv kam tok korxona shaxs navbat
shartnoma sodda papka aytib asos harakat daromad ariza nafas mezon chegara tekshiruv onlayn rad kassa biznes kontent havola taxmin muloyim uslub butun karta
yozing amal sherik sarf yechim kelishuv vakolat nom bosim tahlil kartochka tezkor avtomat turmak tasvir ofis sayt menyu yarim sharh faoliyat amaliyot unda
tinglab tugma tashkilot safar kamera teng yagona kalit budjet axborot muammo muhim ohang talabgor diagramma xarajat topib bilim summa klaviatura intervyu
ochib soxta yengil sarlavha brend kiyim buyum xavf iborat variant seans chap tana xarid chet pasport lotin kirill doir bunday atama hajm bahs sxema sotuv oid
manzil shahar shrift tahrir mato oila cheklov taxminan aylanma davomat chegirma uzr halol tarjimon ishonch yozishma hal muallif savdo tadbir xotira tavsif
muhokama boshlab tizim tik mazmun iltimos soha baho nisbat yasash hamkor yonma nechta rahbar havo tekshiring shikoyat harf chizma yashirin oyna ayting masofa
murakkab mehmon begona yirik hurmat ikkala keng bozor kutubxona yuk mahalla hamkasb eshitib tashrif xaridor ijara jarayon doim tanlov muzokara sof hukm jim
deraza davr mashina xarita berib odat uchrashuv yevropa britaniya nozik satr och tomir hozircha istisno sayohat dan gacha dagi ning tashkil maydon imlo tushib
tushuncha arzon pauza bayram ertalab payt sharoit zarur sotib umuman ulush tovush paydo bekat kelin majhul oltita yettita sakkizta konspekt brauzer mikrofon
""".split())
XORIJIY_NAQSH = re.compile(r"w|c(?!h)|^th|th$|the[a-z]|ph|hy(?![aeou])|ee|ou(?=[bdglnrs]|ts)|(?<!^n)oo(?!['prl])|tion|ngs?hip|"
                           r"(?:sh|ch)(?:ed|es|ments?|ly)$|tch(?:ing|y)|(?<!e)tcher|ingly$")
BOSH_HARFI_ARALASH = re.compile(r"(?!SanQva)\w*[a-z]{2}[A-Z]")  # YouTube, ToolSearch; o'zbekcha SanQvaN — emas


def xorijiymi(w: str) -> bool:
    """O'zbekcha so'zda uchramaydigan harf birikmasi bormi (w, yolg'iz c, th, ph, ee …)."""
    return bool(XORIJIY_NAQSH.search(w.lower()) or BOSH_HARFI_ARALASH.match(w))


# ---------------------------------------------------------------------------
# So'zni o'girish
# ---------------------------------------------------------------------------
APOSTROF = str.maketrans("ʻʼ‘’`´", "''''''")
OT_QOSHIMCHASI = re.compile(
    r"(?:lar|larim|laring|im|ing|imiz|ingiz|i|si|m|miz|ng|ngiz|ni|ning|ga|ka|qa|da|dan|dagi|gacha|cha|dek|day|niki|li|lik|ligi|siz|sizlik|chi|chilik|mi|ku|yu|u|dir|"
    r"simon|la|lash|lashgan|lan|langan)*")
OLD_QOSHIMCHA = r"(?:foto|video|audio|avto|mikro|makro|mega|giga|kilo|milli|mini|mono|stereo|tele|radio|elektro|gidro|termo|bio|geo|neyro|psixo|kino|super|" \
                r"trans|anti|dez|de|re|multi|poli|giper|gipo|infra|sub|inter|kontr|avia|moto|velo|agro)?"
UNLI = set("aeiouаеёиоуўэюя")
HARF = dict(zip("abdefghijklmnopqrstuvxyzcw", "абдефгҳижклмнопқрстувхйзцв"))


def _lugat() -> dict[str, list[tuple[re.Pattern, str]]]:
    """O'zaklar lug'ati: birinchi ikki harf bo'yicha guruhlangan qoliplar, uzuni oldin."""
    natija: dict[str, list[tuple[re.Pattern, str]]] = {}
    matn = "\n".join(q for q in OZAKLAR.split("\n") if not q.startswith("#"))
    juftlar = [j.split() for j in re.split(r"[;\n]", matn) if j.strip()]
    for ozak, kirill in sorted(juftlar, key=lambda j: -len(j[0])):
        toza = ozak.rstrip("*")
        natija.setdefault(toza[:2], []).append((re.compile(re.escape(toza) + (f"(?=(?:{OT_QOSHIMCHASI.pattern})$)" if ozak.endswith("*") else "")), kirill))
    return natija


LUGAT = _lugat()
OLD = re.compile(OLD_QOSHIMCHA)


def ozakni_qoy(s: str) -> str:
    """Istisno o'zakni kirillchasiga almashtiradi (qolgan qismi lotincha qoladi)."""
    orinlar = {0} | ({m.end()} if (m := OLD.match(s)) and m.end() else set())
    for i in sorted(orinlar):
        for qolip, kirill in LUGAT.get(s[i:i + 2], []):
            if m := qolip.match(s, i):
                return s[:i] + kirill + s[m.end():]
    return s


QOIDALAR = [(re.compile(a), b) for a, b in (
    (r"tsi(?=ya|on)", "ци"), (r"(?<=[kpnкпн])si(?=ya|on)", "ци"),
    (r"ts(?=e)|ts(?=i(?!z|n(?:lar|gi|mi)?$))", "ц"),          # retsept, detsibel; ruxsatsiz va ketsin — тс
    (r"([ln])yon", r"\1ьон"),                                  # batalyon, medalyon
    (r"^(ob|sub|ad|in|kon|pod|raz|s|iz|pred)ye", r"\1ъе"), (r"(?<=[bdfghjklmnpqrstvxz])ye", "ье"),  # obyekt; premyera, kuryer
    (r"(?<=i)e", "е"),                                         # klient, gradient
)]


@functools.lru_cache(maxsize=None)
def _kichik(s: str) -> str:
    """Kichik harfli bitta so'z: lotin → kirill."""
    yumshoq = s in YUMSHOQ or (len(s) >= 5 and s.endswith("el") and s not in YUMSHOQ_EMAS) or (len(s) >= 4 and s.endswith("yul"))
    s = ozakni_qoy(s)
    for qolip, orniga in QOIDALAR:
        s = qolip.sub(orniga, s)
    return harfma_harf(s) + ("ь" if yumshoq and not s.endswith("ь") else "")


def harfma_harf(s: str) -> str:
    """Harf va harf birikmalari qoidasi; bosh harf saqlanadi, kirill harflari o'zgarmaydi."""
    natija, i, k = "", 0, s.lower()

    def qosh(kirill: str, uzunlik: int) -> None:
        nonlocal natija, i
        natija += kirill.upper() if s[i].isupper() else kirill
        i += uzunlik

    while i < len(s):
        ikki, oldingi = k[i:i + 2], natija[-1:].lower()
        if ikki in ("o'", "g'"):
            qosh("ў" if ikki == "o'" else "ғ", 2)
        elif k[i:i + 3] == "s'h":  # Is'hoq: s va h alohida
            qosh("с", 2)
        elif ikki in ("sh", "ch"):
            qosh("ш" if ikki == "sh" else "ч", 2)
        elif ikki in ("yo", "yu", "ya", "ye") and k[i:i + 3] != "yo'":
            qosh({"yo": "ё", "yu": "ю", "ya": "я", "ye": "е"}[ikki], 2)
        elif k[i] == "e":
            qosh("э" if not oldingi or oldingi in UNLI or not oldingi.isalpha() else "е", 1)
        elif k[i] == "'":
            qosh("ъ", 1)
        else:
            qosh(HARF.get(k[i], s[i].lower()), 1)
    return natija


def soz_kirill(w: str) -> str:
    """Bitta o'zbekcha so'z yoki qisqartma: lotin → kirill, bosh harflari bilan."""
    if w in BIRLIKLAR:
        return BIRLIKLAR[w]
    if len(w) > 1 and w.isupper():
        return _kichik(w.lower()).upper()
    if w[1:] == w[1:].lower():
        n = _kichik(w.lower())
        return n[0].upper() + n[1:] if w[0].isupper() else n
    return harfma_harf(w)  # YaTT, JShShIR, kVt, BHMning


def soz_yangi(w: str) -> str:
    """Bitta o'zbekcha so'z: amaldagi lotin → yangi lotin imlosi. s'h dagi apostrof tushadi: sh endi bitta harf emas."""
    w = re.sub(r"(?<=[sS])'(?=[hH])", "\0", w)
    for a, b in (("o'", "ö"), ("g'", "ğ"), ("sh", "ş"), ("ch", "ç")):
        w = re.sub(a, lambda m, b=b: b.upper() if m.group(0)[0].isupper() else b, w, flags=re.IGNORECASE)
    return w.replace("\0", "")


# ---------------------------------------------------------------------------
# Matn: nimaga tegilmaydi, nima o'giriladi
# ---------------------------------------------------------------------------
HIMOYA = re.compile(
    r"^[ \t]*(?:```|~~~).*?^[ \t]*(?:```|~~~)[^\n]*$"                    # kod bloki
    r"|``.+?``|`[^`\n]*`"                                                  # kod
    r"|<!--.*?-->|</?[A-Za-z][^<>\n]*>|&#?\w+;"                            # HTML
    r"|(?<=\])\([^()\s]*(?:\([^()\s]*\)[^()\s]*)*(?:\s+\"[^\"]*\")?\)"     # [matn](havola)
    r"|\bhttps?://[^\s|)>\]»]+|\bwww\.[^\s|)>\]»]+"
    r"|[\w.+-]+@[\w-]+(?:\.[\w-]+)+|(?<![\w&])[@#][A-Za-z_][\w.]*\w"       # pochta, @nom, #heshteg
    r"|\b(?:[\w-]+\.)+(?:uz|com|org|net|ru|gov|edu|io|ai|app|me|info|dev|eu|int|tv)\b(?:/[^\s|)»]*)?"
    r"|(?<![\w/])(?:[\w….-]+/)*[\w…-]+\.(?:md|json|py|html|css|js|docx?|xlsx?|pptx?|pdf|csv|txt|png|jpe?g|gif|svg|webp|mp[34]|mov|wav|zip|od[spt]|xcf|srt|ya?ml|sh)\b"
    r"|\b[A-Za-z0-9]+(?:_[A-Za-z0-9]+)+\b"                                 # Ism_ish, oxirgi_yangi2
    rf"|\[TEKSHIRILSIN\b|\b(?:{'|'.join(n for n in BRENDLAR if '-' in n)})", re.MULTILINE | re.DOTALL)
SOZ = re.compile(r"[A-Za-z0-9\u00c0-\u024f]+(?:['ʻʼ‘’`´][A-Za-z]+)*(?:(?<=[oOgG])['ʻʼ‘’`´])?")
TOLIQ_SOZ = re.compile(r"[A-Za-z]{2,}'?|[A-Za-z]+(?:'[A-Za-z]+)+'?|[aI]")  # yakka harf va raqamli kod til belgisi emas
RIM = re.compile(r"(?=[IVX])X{0,3}(?:IX|IV|V?I{0,3})")
RAQAMLI = re.compile(r"(\d+)(ta|tasi|tadan|tacha|chi|marta|kun|kunda|yil|yilda|yildan|oy|soat|daqiqa|min|sek|so'm|ming|mln|mlrd|foiz|kg|g|mg|sm|mm|m|km|ml|l)")
KOD_QOSHIMCHA = re.compile(rf"([A-Z]*\d+[A-Z]*'?)((?=[a-z])(?:{OT_QOSHIMCHASI.pattern}))")
_NOMLAR = sorted({n for n in BRENDLAR if '-' not in n} | set(QISQARTMALAR), key=len, reverse=True)
NOM = re.compile(rf"({'|'.join(map(re.escape, _NOMLAR))})('?)({OT_QOSHIMCHASI.pattern})")
XORIJIY_SOZ = re.compile(rf"({'|'.join(sorted(XORIJIY, key=len, reverse=True))})('?)({OT_QOSHIMCHASI.pattern})", re.IGNORECASE)
BOLAK = re.compile(r"[^.,;:!?()«»“”\"|/\n—]+")   # gap ichidagi bo'lak
JUMLA = re.compile(r"[^:()«»“”\"|\n—]+")          # katak, qavs, qo'shtirnoq yoki ikki nuqta orasidagi matn: tili odatda bitta


def til_belgilari(bolak: str) -> tuple[int, int, int, int]:
    """So'zlar soni va belgilari: (jami, inglizcha, uchrashi mumkin bo'lgan inglizcha, o'zbekcha). Nomlar sanalmaydi."""
    sozlar = [w.lower() for w in SOZ.findall(bolak.translate(APOSTROF)) if TOLIQ_SOZ.fullmatch(w) and not NOM.fullmatch(w)]
    ozbek = sum(w in OZBEK or (w not in INGLIZ and not xorijiymi(w) and bool(OZBEK_BELGISI.search(w))) for w in sozlar)
    ingliz = sum(w in INGLIZ or (w not in OZBEK and xorijiymi(w)) for w in sozlar)
    return len(sozlar), ingliz, sum(w in INGLIZ_KUCHSIZ for w in sozlar), ozbek


def inglizchami(bolak: str, oldingi: bool) -> bool:
    """Bo'lak inglizchami; o'zida belgi bo'lmasa («turn left»), oldingi bo'lakka qarab."""
    jami, ingliz, kuchsiz, ozbek = til_belgilari(bolak)
    if not jami:
        return oldingi
    return not ozbek and (oldingi or ingliz >= 2 or ingliz == jami or ingliz + kuchsiz >= 2 and (ingliz > 0 or kuchsiz == jami))


def soz(m: re.Match, matn: str, ogir) -> str:
    """Matndagi bitta so'z: nom va kod tegilmaydi, qolgani o'giriladi."""
    w = m.group(0).translate(APOSTROF)
    if re.search(r"\d", w):
        if r := RAQAMLI.fullmatch(w) or KOD_QOSHIMCHA.fullmatch(w):  # 5ta, 1Cda, N1'ni
            return r.group(1) + ogir(r.group(2))
        return m.group(0)
    if not w.isascii():
        return m.group(0)
    keyin = matn[m.end():m.end() + 24]
    if len(w) == 1 and w.isupper():
        # A, B, C — variant yoki klaviatura harfi; «12 V», «16 A» — birlik; «U keldi» — olmosh
        birlik = w in "VA" and re.search(r"\d\s?$", matn[max(0, m.start() - 4):m.start()])
        olmosh = w == "U" and re.match(r"(?:,|\s+—)?\s+[a-z]", keyin)
        return ogir(w) if birlik or olmosh else w
    if RIM.fullmatch(w):
        return w
    for qolip in (NOM, XORIJIY_SOZ):
        if w.startswith("Endi"):  # «Endi», «Endilikda» — o'zbekcha so'z, End tugmasi emas
            break
        if n := qolip.fullmatch(w):
            return n.group(1) + n.group(2) + (ogir(n.group(3)) if n.group(3) else "")
    if w.lower() in INGLIZ:
        return m.group(0)
    asos, belgi, qoshimcha = w.partition("'")
    if xorijiymi(asos if belgi and OT_QOSHIMCHASI.fullmatch(qoshimcha) else w):  # Trello'da: nomi qoladi, qo'shimchasi o'giriladi
        return asos + belgi + ogir(qoshimcha) if belgi and OT_QOSHIMCHASI.fullmatch(qoshimcha) else m.group(0)
    if w.lower() == "yod" and not YOD_FELI.match(keyin):
        return ogir("Yod" if w[0].isupper() else "yod", True)
    return ogir(w)


def bolak_ogir(matn: str, ogir) -> str:
    """Himoyalangan joyi yo'q matn: inglizcha jumla va bo'laklar qoladi, qolgani so'zma-so'z o'giriladi."""
    natija, oxiri, ingliz = [], 0, False
    for j in JUMLA.finditer(matn):
        orasi = matn[oxiri:j.start()]
        natija.append(orasi)
        oxiri = j.end()
        ingliz = ingliz and not re.search(r"[\n|()—]", orasi)  # yangi qator, katak, qavs yoki tarjimadan keyin til almashishi mumkin
        jami, soni, _, ozbek = til_belgilari(j.group(0))
        if jami and not ozbek and soni and soni * 5 >= jami:  # «snack, dried fruit, nuts»: o'zbekcha belgi umuman yo'q
            natija.append(j.group(0))
            ingliz = True
            continue
        ichki = j.start()
        for b in BOLAK.finditer(matn, j.start(), j.end()):
            ingliz = inglizchami(b.group(0), ingliz)
            natija.append(matn[ichki:b.start()])
            natija.append(b.group(0) if ingliz else SOZ.sub(lambda m: soz(m, matn[b.start():b.end() + 24], ogir), b.group(0)))
            ichki = b.end()
        natija.append(matn[ichki:j.end()])
    return "".join(natija) + matn[oxiri:]


def _kirill(w: str, yod: bool = False) -> str:
    return ("Йод" if w[0].isupper() else "йод") if yod else soz_kirill(w)


def _yangi(w: str, yod: bool = False) -> str:
    return soz_yangi(w)


OGIRISH = {"kirill": _kirill, "yangi": _yangi}


def matn_ogir(matn: str, tur: str) -> str:
    """Oddiy matn yoki Markdown bo'lagi (front mattersiz)."""
    ogir, natija, oxiri = OGIRISH[tur], [], 0
    for h in HIMOYA.finditer(matn):
        natija += [bolak_ogir(matn[oxiri:h.start()], ogir), h.group(0)]
        oxiri = h.end()
    tayyor = "".join(natija) + bolak_ogir(matn[oxiri:], ogir)
    # «F.I.Sh.» — lotin kodi emas, qisqartma: to'liq kirillchada yoziladi
    return tayyor.replace("F.I.Ш.", "Ф.И.Ш.") if tur == "kirill" else tayyor


def md_ogir(matn: str, tur: str) -> str:
    """Markdown fayl: front matterda faqat o'qiladigan qiymatlar (mavzu, kasb) o'giriladi."""
    m = re.match(r"\ufeff?---\r?\n.*?\n---[ \t]*(?:\r?\n|$)", matn, flags=re.DOTALL)
    bosh = m.group(0) if m else ""
    bosh = re.sub(r"^((?:mavzu|kasb|sarlavha|nomi):[ \t]*)(.+)$", lambda x: x.group(1) + matn_ogir(x.group(2), tur), bosh, flags=re.MULTILINE)
    return bosh + matn_ogir(matn[m.end():] if m else matn, tur)


TEXNIK_MAYDON = set("id dastur kod tur turi daraja natija holat hukm ogirlik fayl level language mehnat_funksiyasi mashgulot_turi mutaxassis_tekshiruvi tekshirildi ishchi "
                    "slug url havola video audio rasm".split())


def json_ogir(matn: str, tur: str) -> str:
    """JSON: kalitlar, texnik maydonlar va faylning yozilishi (chekinish, tartib) o'zgarmaydi, matnli qiymatlar o'giriladi."""
    json.loads(matn)  # buzuq fayl shu yerda to'xtaydi
    natija, oxiri, kalit, ustma = [], 0, "", []
    for t in re.finditer(r'"(?:[^"\\]|\\.)*"|[{}]', matn):
        if t.group(0) == "{":
            ustma.append(kalit)
        elif t.group(0) == "}":
            kalit = ustma.pop()
        elif re.match(r"\s*:", matn[t.end():]):
            kalit = json.loads(t.group(0))
        elif kalit not in TEXNIK_MAYDON:
            asl = json.loads(t.group(0))
            yangi = matn_ogir(asl, tur)
            if yangi != asl:
                natija += [matn[oxiri:t.start()], json.dumps(yangi, ensure_ascii=False)]
                oxiri = t.end()
    natija = "".join(natija) + matn[oxiri:]
    json.loads(natija)
    return natija


# ---------------------------------------------------------------------------
# Ichki sinovlar: (tur, lotincha, kutilgan)
# ---------------------------------------------------------------------------
SINOVLAR = [
    ("kirill", "Endi yoqing. End tugmasi", "Энди ёқинг. End тугмаси"),
    # harflar va birikmalar
    ("kirill", "O'zbekiston", "Ўзбекистон"), ("kirill", "g'isht va to'g'ri", "ғишт ва тўғри"), ("kirill", "Shahar, choy, singil", "Шаҳар, чой, сингил"),
    ("kirill", "yo'l, yo'q, yo'riqnoma", "йўл, йўқ, йўриқнома"), ("kirill", "yozuv, dunyo, tayyor", "ёзув, дунё, тайёр"), ("kirill", "yil, kiyim, choyi", "йил, кийим, чойи"),
    ("kirill", "yuz, quyosh, uyali", "юз, қуёш, уяли"), ("kirill", "yer, yetti, poyezd, deyiladi", "ер, етти, поезд, дейилади"), ("kirill", "eski ekran", "эски экран"),
    ("kirill", "aerozol, poeziya, duet", "аэрозоль, поэзия, дуэт"), ("kirill", "ma'lumot, e'lon, san'at, sun'iy", "маълумот, эълон, санъат, сунъий"),
    ("kirill", "Is'hoq va mus'haf", "Исҳоқ ва мусҳаф"), ("kirill", "SHOSHILMANG, Shoshilmang", "ШОШИЛМАНГ, Шошилманг"), ("kirill", "YO'L, YUZ, YANGI, YETTI", "ЙЎЛ, ЮЗ, ЯНГИ, ЕТТИ"),
    ("kirill", "asta-sekin, 5-etap", "аста-секин, 5-этап"), ("kirill", "ishlayapti, qilyapti", "ишлаяпти, қиляпти"), ("kirill", "mo'jiza, mo'tadil", "мўъжиза, мўътадил"),
    ("kirill", "hamma va xalat", "ҳамма ва халат"), ("kirill", "jurnal, menejer", "журнал, менежер"), ("kirill", "o‘quvchi, gʻisht", "ўқувчи, ғишт"),
    # oylar va ь bilan tugaydigan so'zlar
    ("kirill", "yanvar, fevral, aprel, iyun, iyul", "январь, февраль, апрель, июнь, июль"), ("kirill", "sentabr, oktabr, noyabr, dekabr", "сентябрь, октябрь, ноябрь, декабрь"),
    ("kirill", "1-sentabrdan 12-yanvargacha", "1-сентябрдан 12-январгача"), ("kirill", "parol, model, kabel, dvigatel", "пароль, модель, кабель, двигатель"),
    ("kirill", "parolni, modelda, kabellar", "паролни, моделда, кабеллар"), ("kirill", "parallel ulash, bel va kel", "параллел улаш, бел ва кел"),
    # o'zlashmalar
    ("kirill", "sirk, sirkda, sirka", "цирк, циркда, сирка"), ("kirill", "aksiya, funksiya, stansiya", "акция, функция, станция"), ("kirill", "litsenziya, litsey, retsept", "лицензия, лицей, рецепт"),
    ("kirill", "vakansiya, pensiya, komissiya, versiya", "вакансия, пенсия, комиссия, версия"), ("kirill", "anafilaksiya va dezinfeksiya", "анафилаксия ва дезинфекция"),
    ("kirill", "operatsiya, amortizatsiya, konditsioner", "операция, амортизация, кондиционер"), ("kirill", "protsent, protsessor, matritsasi", "процент, процессор, матрицаси"),
    ("kirill", "ruxsatsiz, ketsin, aytsa", "рухсатсиз, кетсин, айтса"), ("kirill", "kompyuter, kompyuterlarga", "компьютер, компьютерларга"), ("kirill", "albom, filtr, film, insult", "альбом, фильтр, фильм, инсульт"),
    ("kirill", "kalkulyator, multimetr, saldo", "калькулятор, мультиметр, сальдо"), ("kirill", "pulsi, pulsiz", "пульси, пулсиз"), ("kirill", "obyekt, inyeksiya, podyezd", "объект, инъекция, подъезд"),
    ("kirill", "intervyu, premyera, kuryer, atelye", "интервью, премьера, курьер, ателье"), ("kirill", "syomka, shurupovyort, aktyor", "съёмка, шуруповёрт, актёр"),
    ("kirill", "medalyon, batalyon, million", "медальон, батальон, миллион"), ("kirill", "rayon, mayonez, yogurt", "район, майонез, йогурт"), ("kirill", "yod eritmasi, yod oling, yoddan", "йод эритмаси, ёд олинг, ёддан"),
    ("kirill", "budjet, byudjet, parashut", "бюджет, бюджет, парашют"), ("kirill", "ssenariy, fassiya, pinset", "сценарий, фасция, пинцет"), ("kirill", "klient, dielektrik", "клиент, диэлектрик"),
    ("kirill", "fotoalbom, videosyomka", "фотоальбом, видеосъёмка"), ("kirill", "sex, sement, balzam, talk", "цех, цемент, бальзам, тальк"),
    # qisqartma, birlik, kod
    ("kirill", "BHM, QQS, MCHJ, YaTT, JShShIR, O'RQ-1184", "БҲМ, ҚҚС, МЧЖ, ЯТТ, ЖШШИР, ЎРҚ-1184"), ("kirill", "BHMning, QQSsiz", "БҲМнинг, ҚҚСсиз"), ("kirill", "12 V, 8,18 A, 5 kVt, 50 Hz", "12 В, 8,18 А, 5 кВт, 50 Гц"),
    ("kirill", "N1, M05, H1–H6, 7P, 1C, 1Cda", "N1, M05, H1–H6, 7P, 1C, 1Cда"), ("kirill", "II guruh, XX asr, A javob, U keldi", "II гуруҳ, XX аср, A жавоб, У келди"), ("kirill", "5ta, 1080p", "5та, 1080p"), ("kirill", "vakolatli organ, 5 dollar, ikkala order", "ваколатли орган, 5 доллар, иккала ордер"),
    # tegilmaydigan joylar
    ("kirill", "Word'da, Excel'ni, Telegramda", "Word'да, Excel'ни, Telegramда"), ("kirill", "Microsoft Office va LibreOffice Calc", "Microsoft Office ва LibreOffice Calc"),
    ("kirill", "Meta, metall, PDFni, Wi-Fi", "Meta, металл, PDFни, Wi-Fi"), ("kirill", "`Ism_ish` papkasi, konspekt.md fayli", "`Ism_ish` папкаси, konspekt.md файли"),
    ("kirill", "[qonun matni](https://lex.uz/uz/docs/-1) va my.gov.uz", "[қонун матни](https://lex.uz/uz/docs/-1) ва my.gov.uz"), ("kirill", "Savat (Корзина) belgisi", "Сават (Корзина) белгиси"),
    ("kirill", "Doskada: She goes to school. Turn left. Keyin takrorlaymiz.", "Доскада: She goes to school. Turn left. Кейин такрорлаймиз."),
    ("kirill", "```\nprint('salom')\n```\nSalom", "```\nprint('salom')\n```\nСалом"), ("kirill", "[TEKSHIRILSIN: narx]", "[TEKSHIRILSIN: нарх]"),
    ("kirill", "1C:Buxgalteriya, isitma 38 °C, toshma", "1C:Бухгалтерия, иситма 38 °C, тошма"), ("kirill", "noutbuk, noodatiy, dispetcher", "ноутбук, ноодатий, диспетчер"),
    ("kirill", "tushlik: snack, dried fruit, nuts", "тушлик: snack, dried fruit, nuts"), ("kirill", "«oxirgi_yangi2» qaysi fayl", "«oxirgi_yangi2» қайси файл"),
    ("kirill", "«social media manager» e'loni, «truth or trick» o'yini", "«social media manager» эълони, «truth or trick» ўйини"),
    # yangi imlo
    ("yangi", "O'zbekiston, g'isht, to'g'ri", "Özbekiston, ğişt, töğri"), ("yangi", "Shahar, choy, SHOSHILMANG", "Şahar, çoy, ŞOŞILMANG"), ("yangi", "singil, ma'lumot, sentabr", "singil, ma'lumot, sentabr"),
    ("yangi", "Is'hoq, MCHJ, JShShIR", "Ishoq, MÇJ, JŞŞIR"), ("yangi", "She teaches English at school. O'quvchi yozadi.", "She teaches English at school. Öquvçi yozadi."),
    ("yangi", "ChatGPT va Photoshop'da ishlash", "ChatGPT va Photoshop'da işlaş"), ("yangi", "`tools/tekshir.py` skripti, tools/boshqaruv.py, chat", "`tools/tekshir.py` skripti, tools/boshqaruv.py, çat"), ("yangi", "yo'l-yo'riq, bog', cho'l", "yöl-yöriq, boğ, çöl"),
]
JSON_SINOVI = (
    '{\n  "dastur": "A3-kompyuter",\n  "mavzu": "Fayl va papka",\n  "savollar": [{"id": "A3-M01-Q01", "variantlar": ["Ish stoli", "`Ctrl+S`"], "togri": 1, "daraja": "oson"}]\n}\n',
    '{\n  "dastur": "A3-kompyuter",\n  "mavzu": "Файл ва папка",\n  "savollar": [{"id": "A3-M01-Q01", "variantlar": ["Иш столи", "`Ctrl+S`"], "togri": 1, "daraja": "oson"}]\n}\n')
MD_SINOVI = ("---\ndastur: A3-kompyuter\nmavzu: \"Fayl nomi\"\nholat: qoralama\n---\n\n# Fayl\n", "---\ndastur: A3-kompyuter\nmavzu: \"Файл номи\"\nholat: qoralama\n---\n\n# Файл\n")


def sinov() -> int:
    juftlar = [(matn_ogir(a, tur), kutilgan, a) for tur, a, kutilgan in SINOVLAR]
    juftlar += [(json_ogir(JSON_SINOVI[0], "kirill"), JSON_SINOVI[1], "JSON"), (md_ogir(MD_SINOVI[0], "kirill"), MD_SINOVI[1], "front matter")]
    xatolar = [(a, chiqdi, kutilgan) for chiqdi, kutilgan, a in juftlar if chiqdi != kutilgan]
    for a, chiqdi, kutilgan in xatolar:
        print(f"XATO: {a!r}\n  chiqdi:   {chiqdi!r}\n  kutilgan: {kutilgan!r}")
    print(f"{len(juftlar)} sinovdan {len(juftlar) - len(xatolar)} tasi o'tdi; lug'atda {sum(map(len, LUGAT.values()))} o'zak va ь bilan tugaydigan {len(YUMSHOQ)} so'z")
    return 1 if xatolar else 0


def main() -> int:
    ap = argparse.ArgumentParser(description="O'zbek lotin matnini kirillga yoki yangi lotin imlosiga o'girish")
    ap.add_argument("tur", nargs="?", choices=["kirill", "yangi"])
    ap.add_argument("fayl", nargs="?", help=".md yoki .json")
    ap.add_argument("-o", "--chiqish", help="natija fayli; berilmasa — ekranga")
    ap.add_argument("--sinov", action="store_true", help="ichki sinovlar")
    a = ap.parse_args()
    if a.sinov:
        return sinov()
    if not a.tur or not a.fayl:
        ap.error("tur (kirill yoki yangi) va fayl kerak")
    manba = Path(a.fayl)
    if not manba.is_file():
        ap.error(f"fayl topilmadi: {manba}")
    if a.chiqish and Path(a.chiqish).resolve() == manba.resolve():
        ap.error("manba fayl ustiga yozilmaydi: -o ga boshqa nom bering")
    with manba.open(encoding="utf-8", newline="") as f:
        matn = f.read()
    try:
        natija = json_ogir(matn, a.tur) if manba.suffix.lower() == ".json" else md_ogir(matn, a.tur)
    except ValueError as e:
        print(f"{manba.name}: JSON o'qilmadi — {e}", file=sys.stderr)
        return 1
    if a.chiqish:
        Path(a.chiqish).parent.mkdir(parents=True, exist_ok=True)
        with open(a.chiqish, "w", encoding="utf-8", newline="") as f:
            f.write(natija)
        print(f"{a.chiqish}: yozildi")
    else:
        try:
            sys.stdout.write(natija)
            sys.stdout.flush()
        except BrokenPipeError:  # «… | head» chiqishni yopib qo'ydi — xato emas
            os.dup2(os.open(os.devnull, os.O_WRONLY), sys.stdout.fileno())
    return 0


if __name__ == "__main__":
    sys.exit(main())
