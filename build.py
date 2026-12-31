#!/usr/bin/env python3
"""build.py — собирает статический сайт coffeebeansstudio.eu в docs/ (GitHub Pages: main, /docs).

  python3 build.py            страницы + картинки (картинки пересобираются, только если их нет)
  python3 build.py --pages    только страницы
  python3 build.py --podlog   самопроверка стража: подложить 11 нарушений в копию docs/ и убедиться, что каждое названо своей строкой
  python3 build.py -h         справка (код 0)

Коды: 0 собрано · 1 собрано, но проверка нашла нарушение · 2 не состоялось (нет исходников, неизвестный ключ).
Проверка после сборки — ссылки целы И страж безопасности (BEZOPASNOST.md): на каждой странице CSP без unsafe-inline и
Referrer-Policy; ни одного style=/on*=/встроенного <script> (кроме ld+json); ни одного голого адреса почты; ни одного
внешнего ресурса (всё self-hosted); security.txt по RFC 9116 и не просрочен.
Все ссылки относительные — сайт работает и на truedba.github.io/coffeebeansstudio-site/, и на домене.
Исключение — 404.html: GitHub отдаёт его на любой глубине, поэтому там ссылки от корня домена.
"""
import html, json, os, re, shutil, subprocess, sys, urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "docs"
SRC = ROOT / "src"
DOMAIN = "https://coffeebeansstudio.eu"
SECURITY_EXPIRES = "2027-11-01T00:00:00.000Z"  # security.txt; продлевать раз в год
sys.path.insert(0, str(ROOT))
from content import L, EMAIL, DATE_ISO, BUGS, BUGS_RU, BUGS_DATE_ISO, BUGS_PRIVACY_DATE_ISO  # noqa: E402
import content as _content  # noqa: E402
import hashlib  # noqa: E402
# метка версии стиля: Cloudflare держит assets/site.css 4 ч (max-age=14400), без метки правка CSS доходит до телефона не сразу
CSS_V = hashlib.sha256((Path(__file__).resolve().parent / "src" / "site.css").read_bytes()).hexdigest()[:10]
ADDRESS = getattr(_content, "ADDRESS", "")  # пусто → {ADDRESS} остаётся в тексте и check() падает

ARGS = sys.argv[1:]
for a in ARGS:
    if a in ("-h", "--help"):
        print(__doc__); sys.exit(0)
    if a not in ("--pages", "--podlog"):
        print(f"неизвестный ключ: {a}\n{__doc__}"); sys.exit(2)
ONLY_PAGES = "--pages" in ARGS or "--podlog" in ARGS

# ───────────────────────────── картинки ─────────────────────────────
# имя → (исходник в src/img, ширины, формат «фото» или «альфа»)
IMAGES = {
    "hero_okno":     ("hero_okno.png",     [960, 1600, 2400, 3200], "photo"),
    "hero_okno_tel": ("hero_okno_tel.png", [480, 828, 1242],        "photo"),
    "studio_kofe":   ("studio_kofe.png",   [800, 1400, 2200],       "photo"),
    "len_lavanda":   ("len_lavanda.png",   [800, 1400, 2200],       "photo"),
    "skoro":         ("skoro.png",         [800, 1400, 2200],       "photo"),
    "svecha_dym":    ("svecha_dym.png",    [800, 1400, 2200],       "photo"),
    "koselig_okno":  ("koselig_okno.png",  [480, 768],              "photo"),
    "koselig_icon":  ("koselig_icon.png",  [160, 320],              "photo"),
    "bonsaj_cvet":   ("bonsaj_cvet.png",   [280, 560],              "alpha"),
    "bonsaj_zel":    ("bonsaj_zel.png",    [280, 560],              "alpha"),
    "logo_zerno":    ("logo_zerno.png",    [64, 128],               "alpha"),
}
for i in range(1, 7):
    IMAGES[f"shot{i}"] = (f"shot{i}.png", [300, 600, 900], "photo")
# Кадры App Store Koselig 1.0.14 на языке страницы (01 — зимняя тропа, 02–06 — лотки): главная берёт 01 и 03, страница игры — все шесть.
# Откуда — README «Главная» и «Страница игры».
for _l in ("en", "es", "de", "fr", "it", "pl", "ru"):
    for _n in range(1, 7):
        IMAGES[f"k14_{_l}_{_n}"] = (f"k14_{_l}_{_n}.png", [300, 600, 900], "photo")
# BUGS: Arcade Salon — исходники (откуда каждый — README, раздел «BUGS»): кадр Nano Banana 4K, иконка, кадры App Store, вырезки Кодекса.
# «ascii» — мелкие символы на чёрном: сжатие мягче, иначе тонкие штрихи букв плывут.
IMAGES.update({
    "bugs_hero":     ("bugs_hero.png",     [960, 1600, 2400, 3200], "photo"),
    "bugs_hero_tel": ("bugs_hero_tel.png", [480, 828, 1242],        "photo"),
    "bugs_icon":     ("bugs_icon.png",     [160, 320],              "photo"),
    "bmode_classic": ("bmode_classic.png", [400, 800],              "ascii"),
    "bmode_arena":   ("bmode_arena.png",   [400, 800],              "ascii"),
})
for i in range(1, 7):
    IMAGES[f"bshot{i}"] = (f"bshot{i}.png", [300, 600, 900], "ascii")
    IMAGES[f"bboss{i}"] = (f"bboss{i}.png", [434], "ascii")
# «Друзья» (#101/#102): открытки-приглашения игры — game/assets/nb/druzya/priglasheniya/pr_<d>.jpg (600×1067) в репозитории
# игры → src/img/drug_<d>.jpg. На странице кадр обрезан сверху (табличку под надпись игра заполняет сама, здесь она пустая).
DRUG_CARDS = ["gnom", "malchik", "volk", "kot", "zajka", "medved"]   # параметр ссылки &d=; без d или чужое — гномик
for _d in DRUG_CARDS:
    IMAGES[f"drug_{_d}"] = (f"drug_{_d}.jpg", [360, 600], "photo")


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print("ОШИБКА:", " ".join(map(str, cmd)), r.stderr[-400:]); sys.exit(1)


def convert(name, out, tmp):
    """Одна картинка → webp+avif всех ширин. Готовые не пересобираются; исходник нужен, только если чего-то не хватает
    (src/img не в git: в чужой копии без исходника, но с готовыми файлами сборка не падает)."""
    src, widths, kind = IMAGES[name]
    s = SRC / "img" / src
    todo = [w for w in widths if not ((out / f"{name}-{w}.webp").exists() and (out / f"{name}-{w}.avif").exists())]
    if not todo:
        return
    if not s.exists():
        print(f"нет исходника {s} (исходники: assets/sait, nb, en3x в репозитории игры — см. README)"); sys.exit(2)
    for w in todo:
        webp, avif = out / f"{name}-{w}.webp", out / f"{name}-{w}.avif"
        png = tmp / f"{name}-{w}.png"
        run(["magick", str(s), "-resize", f"{w}x", "-strip", str(png)])
        q = {"alpha": "82", "ascii": "88"}.get(kind, "74")
        run(["cwebp", "-quiet", "-q", q, "-m", "6"] + (["-exact", "-alpha_q", "90"] if kind == "alpha" else []) + [str(png), "-o", str(webp)])
        run(["avifenc", "-q", {"photo": "58", "ascii": "72"}.get(kind, "70"), "-s", "6", str(png), str(avif)])


def build_images():
    out = OUT / "assets" / "img"; out.mkdir(parents=True, exist_ok=True)
    tmp = ROOT / "work"; tmp.mkdir(exist_ok=True)
    for name in IMAGES:
        convert(name, out, tmp)
    # favicon и иконки
    logo = SRC / "img" / "logo_zerno.png"
    sq = tmp / "logo_sq.png"
    run(["magick", str(logo), "-resize", "880x880", "-gravity", "center", "-background", "none", "-extent", "1024x1024", str(sq)])
    run(["magick", str(sq), "-resize", "32x32", str(OUT / "favicon-32.png")])
    run(["magick", str(sq), "-define", "icon:auto-resize=16,32,48", str(OUT / "favicon.ico")])
    tile = tmp / "apple.png"
    run(["magick", "-size", "180x180", "xc:#1b2530", "(", str(sq), "-resize", "150x150", ")", "-gravity", "center", "-composite", str(OUT / "apple-touch-icon.png")])
    run(["magick", "-size", "512x512", "xc:#1b2530", "(", str(sq), "-resize", "420x420", ")", "-gravity", "center", "-composite", str(OUT / "icon-512.png")])


def dims(name, w):
    p = OUT / "assets" / "img" / f"{name}-{w}.webp"
    r = subprocess.run(["magick", "identify", "-format", "%w %h", str(p)], capture_output=True, text=True)
    a, b = r.stdout.split()
    return int(a), int(b)


def picture(R, name, alt, sizes, cls="", eager=False, mobile=None):
    """<picture> с avif/webp; mobile=(имя, медиа) — другой кадр для узкого экрана."""
    _, widths, _ = IMAGES[name]
    def srcset(n, ext):
        return ", ".join(f"{R}assets/img/{n}-{w}.{ext} {w}w" for w in IMAGES[n][1])
    parts = ["<picture>"]
    if mobile:
        mn, media = mobile
        parts.append(f'<source type="image/avif" media="{media}" srcset="{srcset(mn, "avif")}" sizes="100vw">')
        parts.append(f'<source type="image/webp" media="{media}" srcset="{srcset(mn, "webp")}" sizes="100vw">')
    parts.append(f'<source type="image/avif" srcset="{srcset(name, "avif")}" sizes="{sizes}">')
    parts.append(f'<source type="image/webp" srcset="{srcset(name, "webp")}" sizes="{sizes}">')
    w, h = dims(name, widths[-1])
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    parts.append(f'<img src="{R}assets/img/{name}-{widths[1] if len(widths) > 1 else widths[0]}.webp" alt="{html.escape(alt)}" width="{w}" height="{h}" {load}{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}>')
    parts.append("</picture>")
    return "".join(parts)


# ───────────────────────────── страницы ─────────────────────────────
LANGS = ["en", "es", "de", "fr", "it", "pl", "ru"]  # порядок — как список языков игры (k_platforms)
PAGES = {  # ключ → путь без префикса языка
    "home": "", "koselig": "koselig/", "privacy": "privacy/", "kprivacy": "koselig/privacy/",
    "terms": "terms/", "support": "support/", "delete": "koselig/delete-data/",
    "ads": "koselig/ads/",   # «Реклама в Koselig» — жалоба на рекламу (Apple 2.5.18), открывает меню игры (#86)
    "drug": "koselig/friend/",  # приглашение «Друзья» (#101/#102): ссылка из игры …/koselig/friend?k=КОД&d=<открытка>#s=<секрет>
}
# Страницы, которых нет в sitemap и которые закрыты от поиска (noindex): личные ссылки с кодом друга
NOINDEX = {"drug"}
# Страницы второй игры, BUGS: Arcade Salon (com.dikur.bugs) — только английский (интерфейс игры английский): без переключателя
# языков, hreflang только en; своя шапка и подвал (ссылки на страницы BUGS, о другой игре — ни слова).
BUGS_PAGES = {"bugs": "bugs/", "bprivacy": "bugs/privacy/", "bsupport": "bugs/support/", "bdata": "bugs/data/"}
# bdata (31.12.2026): лицензии данных карт 3D — OSM/ODbL, swisstopo, Copernicus 6(b)+6(c), Natural Earth — и архив нашей
# производной базы OSM (ODbL 4.6, docs/bugs/data/bugs_map_data_odbl.zip; собирается в репозитории игры). Ссылка DATA LICENCES — с титула игры.
BUGS_KEYS = set(BUGS_PAGES)
# Политика BUGS есть и по-русски: её адрес https://coffeebeansstudio.eu/ru/bugs/privacy/ стоит в App Store Connect у русской
# локали (docs/выпуск/asc_listing_7lang.json игры, privacy_url_ru), а страница не собиралась — 404 (замер curl 30.12.2026).
# Остальные страницы BUGS — только английские. Ключ → языки, на которых страница есть (английская — всегда).
BUGS_LANGS = {"bprivacy": ["en", "ru"]}


def bugs_path(lang, key):
    """Адрес страницы BUGS на языке lang; нет такого перевода — английский адрес."""
    return ("" if lang == "en" or lang not in BUGS_LANGS.get(key, ["en"]) else f"{lang}/") + BUGS_PAGES[key]


def lp(lang, key):
    if key in BUGS_KEYS:
        return BUGS_PAGES[key]  # только английский
    return ("" if lang == "en" else f"{lang}/") + PAGES[key]


def rel_root(path):
    return "../" * path.count("/")


# фигуры-«поли­мино» игры для маркеров списка: клетки (x, y) и цвет
POLY = [  # цвет — классом (CSP: style-атрибуты запрещены)
    ([(0, 0), (0, 1), (0, 2), (1, 2)], "cream"),
    ([(0, 0), (1, 0), (2, 0), (1, 1)], "sage"),
    ([(0, 0), (1, 0), (1, 1), (2, 1)], "blue"),
    ([(0, 0), (1, 0), (0, 1), (1, 1)], "cream"),
    ([(0, 0), (0, 1), (1, 1), (2, 1)], "blue"),
    ([(0, 0), (1, 0), (2, 0), (3, 0)], "sage"),
]


def poly_svg(i):
    cells, col = POLY[i % len(POLY)]
    mx = max(x for x, _ in cells) + 1; my = max(y for _, y in cells) + 1
    r = "".join(f'<rect x="{x*10+.6}" y="{y*10+.6}" width="8.8" height="8.8" rx="1.6"/>' for x, y in cells)
    return f'<svg class="poly poly-{col}" viewBox="0 0 {mx*10} {my*10}" width="{mx*10}" height="{my*10}" aria-hidden="true">{r}</svg>'


LOGO_SVG = None

# Koselig в App Store (вышел 23.11.2026). Ссылка без витрины: Apple сам ведёт в магазин страны посетителя.
# С 03.12.2026 (1.0.15) игра доступна и в ЕС-27 (DSA активен). Android — в Google Play (eu.coffeebeansstudio.koselig; та же
# ссылка, что в игре: game/scripts/anonsy.gd MAGAZIN.android); значок Play стоит рядом с App Store с 1.0.18 (16.12.2026).
KOSELIG_APP_STORE = "https://apps.apple.com/app/koselig/id6834856185"
KOSELIG_PLAY = "https://play.google.com/store/apps/details?id=eu.coffeebeansstudio.koselig"
# Официальные значки «Get it on Google Play» (Google Play badges, play.google.com/intl/en_us/badges, 16.12.2026) —
# src/badges/google-play-<язык>.png: PNG Google, обрезаны прозрачные поля (magick -trim) и уменьшены до высоты 144 (3× от 48).
# Ширина при высоте 48 — из файла. Подпись alt — gp_store_alt (ровно надпись значка на языке).
GP_W48 = {"en": 161}
# BUGS вышел в App Store 20.12.2026 — значок вместо «Coming soon». В Google Play его ещё нет:
# закрытый тест, публичной карточки не будет до выхода в рабочую версию, поэтому значка Play у BUGS нет.
BUGS_APP_STORE = "https://apps.apple.com/app/bugs-arcade-salon/id6841664160"
# Официальные значки «Download on the App Store» (Apple Marketing Tools, 02.12.2026) — src/badges/app-store-<язык>.svg,
# файлы Apple без правок; ширина при высоте 40 — из viewBox каждого файла (французский шире).
BADGE_W40 = {"fr": 126.50751}

# Почта без голого адреса в HTML: части в data-атрибутах, собирает site.js; без JS видна подпись «support [at] … [dot] eu»
# (читается человеком и читалкой), а ссылка ведёт на страницу поддержки. Сборщики адресов ищут «x@y.z» регуляркой — здесь его нет.
MAIL_U, MAIL_D, MAIL_T = EMAIL.split("@")[0], EMAIL.split("@")[1].rsplit(".", 1)[0], EMAIL.rsplit(".", 1)[1]
MAIL_TEXT = f"{MAIL_U} [at] {MAIL_D} [dot] {MAIL_T}"


def store_badge(R, lang, T, app_store=None, play=KOSELIG_PLAY):
    """Официальные значки «Download on the App Store» (SVG Apple) и «Get it on Google Play» (PNG Google) высотой 48 px
    (Apple: не меньше 40) — главная и страница игры. По умолчанию ведут на Koselig; BUGS передаёт свой адрес
    App Store и play=None: в Google Play его пока нет."""
    bw = BADGE_W40.get(lang, 119.66407) * 1.2
    gw = GP_W48.get(lang, 162)
    znachki = (f'<a class="badge" href="{app_store or KOSELIG_APP_STORE}" rel="noopener">'
               f'<img src="{R}assets/badges/app-store-{lang}.svg" alt="{html.escape(T["hk_store_alt"])}" width="{bw:.0f}" height="48"></a>')
    if play:
        znachki += (f'<a class="badge" href="{play}" rel="noopener">'
                    f'<img src="{R}assets/badges/google-play-{lang}.png" alt="{html.escape(T["gp_store_alt"])}" width="{gw}" height="48"></a>')
    return znachki


def mail_link(R, lang, cls="", subject="", sup="support"):
    s = f' data-s="{subject}"' if subject else ""
    c = f' class="{cls}"' if cls else ""
    return f'<a{c} href="{R}{lp(lang, sup)}" data-u="{MAIL_U}" data-d="{MAIL_D}" data-t="{MAIL_T}"{s}>{MAIL_TEXT}</a>'


CSP = ("default-src 'none'; script-src 'self'; style-src 'self'; img-src 'self'; font-src 'self'; connect-src 'self'; manifest-src 'self'; "
       "base-uri 'none'; form-action 'none'")  # frame-ancestors в <meta> не действует — он в заголовке Cloudflare (BEZOPASNOST.md)


def head(lang, key, title, desc, R, path, og="og-studio", extra_css=""):
    if key in BUGS_KEYS:
        alts = "".join(f'<link rel="alternate" hreflang="{l}" href="{DOMAIN}/{bugs_path(l, key)}">' for l in BUGS_LANGS.get(key, ["en"]))
    else:
        alts = "".join(f'<link rel="alternate" hreflang="{l}" href="{DOMAIN}/{lp(l, key)}">' for l in LANGS)
    alts += f'<link rel="alternate" hreflang="x-default" href="{DOMAIN}/{lp("en", key)}">'
    canon_key = "kprivacy" if key == "privacy" else key
    canonical = f"{DOMAIN}/{bugs_path(lang, key) if key in BUGS_KEYS else lp(lang, canon_key)}"
    loc = {"en": "en_GB", "es": "es_ES", "de": "de_DE", "fr": "fr_FR", "it": "it_IT", "pl": "pl_PL", "ru": "ru_RU"}[lang]
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="referrer" content="no-referrer">
<link rel="canonical" href="{canonical}">
{alts}
<meta name="theme-color" content="#1b2530">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Coffee Beans Studio">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:locale" content="{loc}">
<meta property="og:image" content="{DOMAIN}/assets/{og}.jpg">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{R}favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="{R}favicon-32.png">
<link rel="apple-touch-icon" href="{R}apple-touch-icon.png">
<link rel="preload" href="{R}assets/fonts/CormorantGaramond-500-{'cyrillic' if lang == 'ru' else 'latin'}.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{R}assets/site.css?v={CSS_V}">
{extra_css}
</head>
"""


GLOBE_SVG = ('<svg viewBox="0 0 16 16" width="14" height="14" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.2">'
             '<circle cx="8" cy="8" r="6.4"/><path d="M1.6 8h12.8M8 1.6c1.9 1.9 2.8 4 2.8 6.4S9.9 12.5 8 14.4M8 1.6C6.1 3.5 5.2 5.6 5.2 8s.9 4.5 2.8 6.4"/></svg>')


def header(lang, key, R, T, solid=False):
    # Две игры — две ссылки в каждой шапке (владелец 02.12.2026): Koselig и BUGS. Страницы BUGS — только английские, поэтому ссылка BUGS
    # с любого языка ведёт на /bugs/; из шапки BUGS ссылка Koselig ведёт на английскую /koselig/.
    # Переключатель языков — <details>: 7 языков не встают строкой в шапку телефона 390 px. Без JS раскрывается сам,
    # site.js только закрывает его по клику мимо и Esc. Ссылки — полными именами языков на них самих (как в меню игры).
    items = "".join(
        f'<li><a href="{R}{lp(l, key)}" hreflang="{l}" lang="{l}"{" aria-current=" + chr(34) + "true" + chr(34) if l == lang else ""}>{L[l]["name"]}</a></li>'
        for l in LANGS)
    langs = (f'<details class="langs" data-langs><summary aria-label="{T["lang_label"]}: {L[lang]["name"]}">{GLOBE_SVG}'
             f'<span>{T["short"]}</span></summary><ul>{items}</ul></details>')
    home = R + lp(lang, "home")
    if key in BUGS_KEYS:  # BUGS: свои пункты, без переключателя языков (страницы только на английском)
        return f"""<a class="skip" href="#main">{T['skip']}</a>
<header class="top{' solid' if solid else ''}" data-top>
  <a class="brand" href="{home}" aria-label="Coffee Beans Studio"><img src="{R}assets/img/logo_zerno-64.webp" alt="" width="22" height="28"><span>Coffee Beans Studio</span></a>
  <nav aria-label="Main">
    <a href="{R}{lp(lang, 'koselig')}">{T['nav_koselig']}</a>
    <a href="{R}{lp(lang, 'bugs')}"{' aria-current="page"' if key == 'bugs' else ''}>{T['b_nav_game']}</a>
    <a href="{R}{bugs_path(lang, 'bprivacy')}"{' aria-current="page"' if key == 'bprivacy' else ''}>{T['b_nav_privacy']}</a>
    <a href="{R}{lp(lang, 'bsupport')}"{' aria-current="page"' if key == 'bsupport' else ''}>{T['b_nav_support']}</a>
  </nav>
</header>
"""
    return f"""<a class="skip" href="#main">{T['skip']}</a>
<header class="top{' solid' if solid else ''}" data-top>
  <a class="brand" href="{home}" aria-label="Coffee Beans Studio"><img src="{R}assets/img/logo_zerno-64.webp" alt="" width="22" height="28"><span>Coffee Beans Studio</span></a>
  <nav aria-label="Main">
    <a href="{R}{lp(lang, 'koselig')}"{' aria-current="page"' if key == 'koselig' else ''}>{T['nav_koselig']}</a>
    <a href="{R}{lp(lang, 'bugs')}" hreflang="en">BUGS</a>
    <a href="{R}{lp(lang, 'support')}"{' aria-current="page"' if key == 'support' else ''}>{T['nav_support']}</a>
    {langs}
  </nav>
</header>
"""


def footer(lang, R, T, key=""):
    if key == "home":  # главная студии: ссылки обеих игр группами (страницы BUGS — только английские)
        k = [f'<a href="{R}{lp(lang, "kprivacy")}">{T["foot_legal"]}</a>',
             f'<a href="{R}{lp(lang, "terms")}">{T["foot_terms"]}</a>',
             f'<a href="{R}{lp(lang, "support")}">{T["foot_support"]}</a>',
             f'<a href="{R}{lp(lang, "delete")}">{T["foot_delete"]}</a>']
        b = [f'<a href="{R}{lp(lang, "bprivacy")}" hreflang="en">{T["foot_legal"]}</a>',
             f'<a href="{R}{lp(lang, "bsupport")}" hreflang="en">{T["foot_support"]}</a>']
        grp = lambda name, href, items, hl="": (f'\n    <div class="foot-game"><p><a href="{href}"{hl}>{name}</a></p><ul class="foot-links">'
                                                 + "".join(f"<li>{a}</li>" for a in items) + "</ul></div>")
        return f"""<footer class="foot">
  <div class="foot-in">
    <p class="foot-brand"><img src="{R}assets/img/logo_zerno-64.webp" alt="" width="22" height="28" loading="lazy"> Coffee Beans Studio</p>
    <div class="foot-games">{grp("Koselig", R + lp(lang, "koselig"), k)}{grp("BUGS: Arcade Salon", R + lp(lang, "bugs"), b, ' hreflang="en"')}
    </div>
    <p class="foot-mail">{mail_link(R, lang)}</p>
    <p class="foot-note">© 2026 Coffee Beans Studio</p>
  </div>
</footer>
<script src="{R}assets/site.js" defer></script>
</body>
</html>
"""
    if key in BUGS_KEYS:  # BUGS: только его страницы и почта
        links = [f'<a href="{R}{lp(lang, "bugs")}">{T["b_name"]}</a>',
                 f'<a href="{R}{bugs_path(lang, "bprivacy")}">{T["b_nav_privacy"]}</a>',
                 f'<a href="{R}{lp(lang, "bsupport")}">{T["b_nav_support"]}</a>',
                 f'<a href="{R}{lp(lang, "bdata")}">{T["b_nav_data"]}</a>',
                 mail_link(R, lang, sup="bsupport")]
    else:
        links = [f'<a href="{R}{lp(lang, "kprivacy")}">{T["foot_legal"]}</a>',
                 f'<a href="{R}{lp(lang, "terms")}">{T["foot_terms"]}</a>',
                 f'<a href="{R}{lp(lang, "support")}">{T["foot_support"]}</a>',
                 f'<a href="{R}{lp(lang, "delete")}">{T["foot_delete"]}</a>',
                 mail_link(R, lang)]
    links = "".join(f"\n      <li>{a}</li>" for a in links) + "\n    "
    return f"""<footer class="foot">
  <div class="foot-in">
    <p class="foot-brand"><img src="{R}assets/img/logo_zerno-64.webp" alt="" width="22" height="28" loading="lazy"> Coffee Beans Studio</p>
    <ul class="foot-links">{links}</ul>
    <p class="foot-note">© 2026 Coffee Beans Studio</p>
  </div>
</footer>
<script src="{R}assets/site.js" defer></script>
</body>
</html>
"""


def page_home(lang, R, T):
    k = R + lp(lang, "koselig")
    feats = "".join(f"<li>{poly_svg(i)}<span>{t}</span></li>" for i, t in enumerate(T["hk_feats"]))
    badge = store_badge(R, lang, T)
    return f"""<body class="home">
{header(lang, 'home', R, T)}
<main id="main">
<section class="hero" data-scene="blue">
  <div class="hero-img">{picture(R, 'hero_okno', '', '100vw', eager=True, mobile=('hero_okno_tel', '(max-aspect-ratio: 4/5)'))}</div>
  <div class="letterbox" aria-hidden="true"><i></i><i></i></div>
  <div class="hero-text">
    <h1>{T['hero_h1']}</h1>
    <p class="lead">{T['hero_p']}</p>
    <div class="hero-btns"><a class="btn" href="{k}">{T['hero_cta']}</a> <a class="btn" href="{R}{lp('en', 'bugs')}" hreflang="en">{T['hero_cta_bugs']}</a></div>
  </div>
</section>

<section class="scene scene-left" data-scene="brown">
  <div class="scene-img">{picture(R, 'studio_kofe', '', '100vw')}</div>
  <div class="scene-text">
    <h2>{T['ch1_h']}</h2>
    <p>{T['ch1_p']}</p>
  </div>
</section>

<section class="game" data-scene="walnut" aria-labelledby="g-h">
  <div class="game-grid">
    <div class="game-copy">
      <img class="game-icon" src="{R}assets/img/koselig_icon-160.webp" srcset="{R}assets/img/koselig_icon-320.webp 2x" alt="" width="80" height="80" loading="lazy">
      <h2 id="g-h" class="game-title">{T['ch2_h']}</h2>
      <p class="game-sub">{T['ch2_sub']}</p>
      <p>{T['ch2_p']}</p>
      <ul class="polys">{feats}</ul>
      <p class="stores">{badge}</p>
      <p class="stores-sub">{T['hk_store_note']}</p>
      <a class="btn" href="{k}">{T['ch2_cta']}</a>
    </div>
    <div class="game-phones" aria-hidden="true">
      <figure class="phone p1">{picture(R, f'k14_{lang}_1', '', '(max-width: 700px) 46vw, 300px')}</figure>
      <figure class="phone p2">{picture(R, f'k14_{lang}_3', '', '(max-width: 700px) 46vw, 300px')}</figure>
    </div>
  </div>
</section>

<section class="game game-bugs" data-scene="walnut" aria-labelledby="gb-h">
  <div class="game-grid">
    <div class="game-phones" aria-hidden="true">
      <figure class="phone p1">{picture(R, 'bshot1', '', '(max-width: 700px) 46vw, 300px')}</figure>
      <figure class="phone p2">{picture(R, 'bshot5', '', '(max-width: 700px) 46vw, 300px')}</figure>
    </div>
    <div class="game-copy">
      <img class="game-icon" src="{R}assets/img/bugs_icon-160.webp" srcset="{R}assets/img/bugs_icon-320.webp 2x" alt="" width="80" height="80" loading="lazy">
      <h2 id="gb-h" class="game-title" lang="en">BUGS</h2>
      <p class="game-sub">{T['hb_sub']}</p>
      <p>{T['hb_p']}</p>
      <p class="stores">{store_badge(R, lang, T, BUGS_APP_STORE, play=None)}</p>
      <p class="stores-sub">{T['hb_note']}</p>
      <a class="btn" href="{R}{lp(lang, 'bugs')}" hreflang="en">{T['ch2_cta']}</a>
    </div>
  </div>
</section>

<section class="word" data-scene="linen">
  <div class="word-img">{picture(R, 'len_lavanda', '', '100vw')}</div>
  <blockquote class="word-text"><p class="word-q" lang="no">{T['word_q']}</p><p>{T['word_def']}</p></blockquote>
</section>

<section class="scene scene-right" data-scene="night">
  <div class="scene-img">{picture(R, 'skoro', '', '100vw')}</div>
  <div class="scene-text">
    <h2>{T['hn_h']}</h2>
    <p>{T['hn_p']}</p>
  </div>
</section>

<section class="finale" data-scene="ember">
  <div class="finale-img">{picture(R, 'svecha_dym', '', '100vw')}</div>
  <div class="finale-text">
    <h2>{T['end_h']}</h2>
    <p>{T['end_p']}</p>
    {mail_link(R, lang, "mail")}
  </div>
</section>
</main>
{footer(lang, R, T, 'home')}"""


def page_koselig(lang, R, T):
    # кадры App Store 1.0.14 на языке страницы (k14_<язык>_1…6); подписи — k_shot_alts по порядку кадров
    shots = "".join(
        f'<li><figure class="phone">{picture(R, f"k14_{lang}_{i+1}", alt, "(max-width: 700px) 62vw, 260px")}</figure></li>'
        for i, alt in enumerate(T["k_shot_alts"]))
    feats = "".join(f"<li>{poly_svg(i)}<div><h3>{t}</h3><p>{d}</p></div></li>" for i, (t, d) in enumerate(T["k_feats"]))
    about = "".join(f"<p>{p}</p>" for p in T["k_about_p"])
    links = [("kprivacy", T["foot_legal"]), ("support", T["foot_support"]), ("delete", T["foot_delete"]), ("terms", T["foot_terms"])]
    lk = "".join(f'<li><a href="{R}{lp(lang, k)}">{n}</a></li>' for k, n in links)
    ld = {
        "@context": "https://schema.org", "@type": "VideoGame", "name": "Koselig",
        "description": T["k_desc"], "gamePlatform": ["iOS", "iPadOS", "Android"], "genre": "Puzzle",
        "inLanguage": ["en", "es", "de", "fr", "it", "pl", "ru"],
        "publisher": {"@type": "Organization", "name": "Coffee Beans Studio", "url": DOMAIN},
        "url": f"{DOMAIN}/koselig/",
    }
    return f"""<body class="koselig">
{header(lang, 'koselig', R, T)}
<main id="main">
<section class="k-hero" data-scene="blue">
  <div class="k-hero-art">{picture(R, 'koselig_okno', '', '(max-width: 800px) 100vw, 46vw', eager=True)}</div>
  <div class="k-hero-text">
    <img class="game-icon" src="{R}assets/img/koselig_icon-160.webp" srcset="{R}assets/img/koselig_icon-320.webp 2x" alt="" width="96" height="96">
    <p class="kicker">{T['k_eyebrow']}</p>
    <h1 class="game-title">{T['k_h1']}</h1>
    <p class="lead">{T['k_lead']}</p>
    <p class="stores">{store_badge(R, lang, T)}</p>
    <p class="stores-sub">{T['hk_store_note']}</p>
  </div>
</section>

<section class="k-about" data-scene="brown">
  <div class="prose wide">
    <h2>{T['k_about_h']}</h2>
    {about}
  </div>
</section>

<section class="k-shots" data-scene="walnut" aria-labelledby="s-h">
  <h2 id="s-h" class="sr">{T['k_shots_h']}</h2>
  <ul class="strip" tabindex="0" aria-label="{T['k_shots_h']}">{shots}</ul>
</section>

<section class="k-feats" data-scene="linen-dark">
  <div class="prose wide">
    <h2>{T['k_feat_h']}</h2>
    <ul class="feats">{feats}</ul>
  </div>
</section>

<section class="k-ads" data-scene="night">
  <div class="prose">
    <h2>{T['k_ads_h']}</h2>
    <p>{T['k_ads_p']}</p>
    <p class="platforms">{T['k_platforms']}</p>
    <h3>{T['k_links_h']}</h3>
    <ul class="links">{lk}</ul>
  </div>
</section>
</main>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
{footer(lang, R, T)}"""


def page_bugs(lang, R, T):
    """Страница игры BUGS: Arcade Salon — по макету Nano Banana «C» (02.12.2026): ЭЛТ-монитор светит, как свеча; два режима;
    кадры App Store; Кодекс боссов (вырезки настоящих карточек игры); что внутри; честно о рекламе. Только английский."""
    modes = "".join(
        f'<li class="b-mode"><figure class="b-crt">{picture(R, img, alt, "(max-width: 760px) 40vw, 260px")}</figure>'
        f'<div><h3>{t}</h3><p>{d}</p></div></li>' for img, t, d, alt in T["b_modes"])
    shots = "".join(
        f'<li><figure class="phone">{picture(R, f"bshot{i+1}", alt, "(max-width: 700px) 62vw, 260px")}</figure></li>'
        for i, alt in enumerate(T["b_shot_alts"]))
    bosses = "".join(
        f'<li><figure class="b-crt">{picture(R, f"bboss{i+1}", name, "(max-width: 600px) 92vw, 360px")}</figure></li>'
        for i, name in enumerate(T["b_bosses"]))
    feats = "".join(f'<li><span class="b-glyph" aria-hidden="true">{g}</span><div><h3>{t}</h3><p>{d}</p></div></li>' for g, t, d in T["b_feats"])
    lk = "".join(f'<li><a href="{R}{lp(lang, k)}">{n}</a></li>' for k, n in (("bprivacy", T["b_nav_privacy"]), ("bsupport", T["b_nav_support"])))
    ld = {
        "@context": "https://schema.org", "@type": "VideoGame", "name": T["b_name"],
        "description": T["b_desc"], "gamePlatform": ["iOS", "iPadOS"], "genre": ["Shooter", "Arcade"],
        "inLanguage": ["en"], "publisher": {"@type": "Organization", "name": "Coffee Beans Studio", "url": DOMAIN},
        "url": f"{DOMAIN}/bugs/",
    }
    return f"""<body class="bugs">
{header(lang, 'bugs', R, T)}
<main id="main">
<section class="hero b-hero" data-scene="night">
  <div class="hero-img">{picture(R, 'bugs_hero', '', '100vw', eager=True, mobile=('bugs_hero_tel', '(max-width: 760px)'))}</div>
  <div class="letterbox" aria-hidden="true"><i></i><i></i></div>
  <div class="hero-text">
    <img class="game-icon" src="{R}assets/img/bugs_icon-160.webp" srcset="{R}assets/img/bugs_icon-320.webp 2x" alt="" width="80" height="80">
    <p class="kicker">{T['b_kicker']}</p>
    <h1>{T['b_h1']} <span>{T['b_h1_sub']}</span></h1>
    <p class="lead">{T['b_lead']}</p>
    <p class="stores">{store_badge(R, lang, T, BUGS_APP_STORE, play=None)}</p>
    <p class="stores-sub">{T['b_soon']}</p>
  </div>
</section>

<section class="b-modes" data-scene="brown" aria-labelledby="m-h">
  <h2 id="m-h">{T['b_modes_h']}</h2>
  <ul>{modes}</ul>
</section>

<section class="k-shots b-shots" data-scene="walnut" aria-labelledby="s-h">
  <h2 id="s-h" class="sr">{T['b_shots_h']}</h2>
  <ul class="strip" tabindex="0" aria-label="{T['b_shots_h']}">{shots}</ul>
</section>

<section class="b-codex" data-scene="ember" aria-labelledby="c-h">
  <div class="prose wide">
    <h2 id="c-h">{T['b_codex_h']}</h2>
    <p>{T['b_codex_p']}</p>
  </div>
  <ul class="b-bosses">{bosses}</ul>
  <p class="b-codex-note">{T['b_codex_note']}</p>
</section>

<section class="k-feats b-feats" data-scene="linen-dark">
  <div class="prose wide">
    <h2>{T['b_feat_h']}</h2>
    <ul class="feats">{feats}</ul>
  </div>
</section>

<section class="k-ads" data-scene="night">
  <div class="prose">
    <h2>{T['b_ads_h']}</h2>
    <p>{T['b_ads_p']}</p>
    <p class="platforms">{T['b_platforms']}</p>
    <h3>{T['b_links_h']}</h3>
    <ul class="links">{lk}</ul>
  </div>
</section>
</main>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
{footer(lang, R, T, 'bugs')}"""


def page_legal(lang, R, T, h1, sub, body, key, date_iso=DATE_ISO):
    sup = "bsupport" if key in BUGS_KEYS else "support"
    body = (body.replace('<a href="mailto:{EMAIL}?subject=Delete%20my%20data">{EMAIL}</a>', mail_link(R, lang, subject="Delete%20my%20data"))
            .replace('<a href="mailto:{EMAIL}">{EMAIL}</a>', mail_link(R, lang, sup=sup)).replace("{R}", R))
    addr = ADDRESS.get(lang, "") if isinstance(ADDRESS, dict) else ADDRESS   # dict: страна на языке страницы
    if addr:
        body = body.replace("{ADDRESS}", html.escape(addr))
    return f"""<body class="legal">
{header(lang, key, R, T, solid=True)}
<main id="main" class="legal-main">
  <header class="legal-head">
    <h1>{h1}</h1>
    <p class="legal-sub">{sub}</p>
    <p class="legal-date">{T['legal_updated']}: <time datetime="{date_iso}">{T['date']}</time></p>
  </header>
  <article class="prose legal-body">
{body}
  <p class="legal-date end">{T['legal_updated']}: <time datetime="{date_iso}">{T['date']}</time> · {mail_link(R, lang, sup=sup)}</p>
  </article>
</main>
{footer(lang, R, T, key)}"""


def page_support(lang, R, T):
    faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in T["faq"])
    body = f"""<section class="mailbox"><h2>{T['s_mail_h']}</h2><p>{mail_link(R, lang, "mail")}</p><p>{T['s_mail_p']}</p></section>
<h2>{T['s_faq_h']}</h2>
<div class="faq">{faq}</div>
<h2 id="delete">{T['s_del_h']}</h2>
<p>{T['s_del_p']}</p>"""
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": re.sub("<[^>]+>", "", q), "acceptedAnswer": {"@type": "Answer", "text": re.sub("<[^>]+>", "", a)}}
        for q, a in T["faq"]]}
    out = page_legal(lang, R, T, T["s_h1"], T["s_sub"], body, "support")
    return out.replace("</main>", f'</main>\n<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>', 1)


def page_bsupport(lang, R, T):
    """Поддержка BUGS: короткие факты, почта, вопросы, ссылка на политику BUGS."""
    facts = "".join(f"<li>{t}</li>" for t in T["bs_facts"])
    faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in T["bfaq"])
    body = f"""<section class="mailbox"><h2>{T['bs_mail_h']}</h2><p>{mail_link(R, lang, "mail", subject="BUGS", sup="bsupport")}</p><p>{T['bs_mail_p']}</p></section>
<h2>{T['bs_facts_h']}</h2>
<ul>{facts}</ul>
<h2>{T['bs_faq_h']}</h2>
<div class="faq">{faq}</div>
<h2 id="privacy">{T['bs_priv_h']}</h2>
<p>{T['bs_priv_p']}</p>"""
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": re.sub("<[^>]+>", "", q), "acceptedAnswer": {"@type": "Answer", "text": re.sub("<[^>]+>", "", a)}}
        for q, a in T["bfaq"]]}
    out = page_legal(lang, R, T, T["bs_h1"], T["bs_sub"], body, "bsupport", date_iso=BUGS_DATE_ISO)
    return out.replace("</main>", f'</main>\n<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>', 1)

def page_ads(lang, R, T):
    """«Реклама в Koselig» (koselig/ads/): как пожаловаться на рекламу и что мы делаем с жалобой. Даты «Обновлено» нет —
    страница не правовая. Строка версии [data-ver] скрыта; site.js показывает её и дописывает в письмо, только если адрес
    пришёл из игры с годными ?v=<цифры через точку>&p=<ios|android> (любое другое — молча не берётся)."""
    subj = urllib.parse.quote(T["a_subject"], safe="")
    body = T["ads_html"].replace("{MAIL}", mail_link(R, lang, subject=subj)).replace("{R}", R)
    ver = html.escape(T["a_ver"], quote=True)
    return f"""<body class="legal">
{header(lang, "ads", R, T, solid=True)}
<main id="main" class="legal-main">
  <header class="legal-head">
    <h1>{T['a_h1']}</h1>
    <p class="legal-sub">{T['a_sub']}</p>
    <p class="legal-date" data-ver="{ver}" hidden></p>
  </header>
  <article class="prose legal-body">
{body}
  </article>
</main>
{footer(lang, R, T)}"""


def page_drug(lang, R, T):
    """Приглашение «Друзья» (koselig/friend/, #101/#102). Статичная: имени пригласившего сайт не знает (в базу не ходит).
    site.js берёт из адреса ТОЛЬКО годное: k — 6 знаков алфавита кода игры (показ «KX7-4PM»), d — одна из DRUG_CARDS.
    Фрагмент адреса (#s=<секрет>) НЕ читается никем на сайте — страж сборки «ЧТЕНИЕ ФРАГМЕНТА» держит это машиной.
    Две ветки (владелец 23.12): «Игры ещё нет?» — скачать, «Игра уже есть?» — только код.
    iPhone (владелец 20.12, «друзья — приглашение без игры»): «Скачать и скопировать приглашение» — по НАЖАТИЮ друга в
    буфер уходит ссылка-приглашение из годных k и d (БЕЗ фрагмента: его сайт не читает), затем открывается App Store; в
    игре на карте — «Вставить приглашение». Не скопировалось — App Store не открывается, остаются код и значки. На
    Android блок скрыт (код доносит Install Referrer). Страж «КОПИЯ БЕЗ НАЖАТИЯ»: буфер пишется только в click.
    Ссылка Play — с Install Referrer только из кода: …&referrer=k%3D<КОД>. На /koselig/friend/ (английская) site.js
    переводит на язык телефона, перенося только k и d (фрагмент при этом отбрасывается)."""
    cards = "".join(
        f'<figure class="drug-card{" on" if d == "gnom" else ""}" data-card="{d}">'
        f'{picture(R, f"drug_{d}", T["inv_card_alt"], "(max-width: 760px) 80vw, 360px")}</figure>'
        for d in DRUG_CARDS)
    return f"""<body class="legal drug" data-drug="{lang}">
{header(lang, "drug", R, T, solid=True)}
<main id="main" class="drug-main">
  <div class="drug-cards">{cards}</div>
  <div class="drug-text">
    <h1>{T['inv_h1']}</h1>
    <p class="drug-lead">{T['inv_lead']}</p>
    <section class="drug-code" data-code-box hidden>
      <h2>{T['inv_code_h']}</h2>
      <p class="drug-kod" data-code-text></p>
      <p class="drug-play" data-play-msg hidden aria-live="polite">{T['inv_android_go']}</p>
      <div class="drug-ios" data-ios-box>
        <h3>{T['inv_net_h']}</h3>
        <p><button class="btn btn-ios" type="button" data-copy-go>{T['inv_ios_btn']}</button></p>
        <p class="drug-note">{T['inv_ios_note']}</p>
        <p class="drug-msg" data-go-msg data-ok="{html.escape(T['inv_ios_copied'], quote=True)}" data-fail="{html.escape(T['inv_ios_fail'], quote=True)}" aria-live="polite"></p>
      </div>
      <div class="drug-est">
      <h3>{T['inv_est_h']}</h3>
      <p><button class="btn btn-quiet" type="button" data-copy>{T['inv_copy']}</button></p>
      <p class="drug-note">{T['inv_est_note']}</p>
      <p class="drug-msg" data-copy-msg data-ok="{html.escape(T['inv_copied'], quote=True)}" data-fail="{html.escape(T['inv_copy_fail'], quote=True)}" aria-live="polite"></p>
      </div>
    </section>
    <p class="drug-nocode" data-nocode hidden>{T['inv_nocode']}</p>
    <h2>{T['inv_stores_h']}</h2>
    <p class="stores">{store_badge(R, lang, T)}</p>
    <p class="drug-hint">{T['inv_ios']}</p>
    <p class="drug-hint">{T['inv_android']}</p>
  </div>
</main>
{footer(lang, R, T)}"""


# Связь ссылок с приложением (#101/#102): /.well-known/ — iOS Universal Links и Android App Links для /koselig/friend*.
# Team ID — game/export_presets.cfg (application/app_store_team_id). Отпечатки SHA-256 (20.12.2026, только чтение):
# ключ подписи Google Play — Android Publisher API generatedApks.list (versionCode 21); ключ загрузки — keytool по
# ключу из tools/android/aab.conf игры. Отпечатки публичны по своей природе (их отдаёт сам assetlinks.json).
APPLE_TEAM_ID = "757H9385S9"
KOSELIG_BUNDLE = "eu.coffeebeansstudio.koselig"
SHA_PLAY_SIGN = "D7:22:46:27:84:F1:6D:73:18:A2:AE:BA:81:7C:C0:91:AD:7A:46:88:E9:26:11:00:E1:F1:89:C2:E0:87:70:9D"
SHA_UPLOAD = "5C:39:84:75:10:87:A8:FE:5F:82:53:CC:95:98:81:22:9D:05:6E:48:54:7D:F2:2D:77:9F:FA:A5:DD:73:28:87"
AASA = {"applinks": {"details": [{"appIDs": [f"{APPLE_TEAM_ID}.{KOSELIG_BUNDLE}"],
                                  "components": [{"/": "/koselig/friend*", "comment": "Koselig friend invite"}]}]}}
ASSETLINKS = [{"relation": ["delegate_permission/common.handle_all_urls"],
               "target": {"namespace": "android_app", "package_name": KOSELIG_BUNDLE,
                          "sha256_cert_fingerprints": [SHA_PLAY_SIGN, SHA_UPLOAD]}}]


def page_404(R, T):
    return f"""<body class="nf">
<main id="main" class="nf-main">
  <div class="nf-img">{picture(R, 'svecha_dym', '', '100vw')}</div>
  <div class="nf-text">
    <h1>{T['nf_h1']}</h1>
    <p>{T['nf_p']}</p>
    <p><a class="btn" href="/">{T['nf_cta']}</a></p>
    <p class="nf-langs">{" ".join(f'<a href="/{l}/" hreflang="{l}" lang="{l}">{L[l]["name"]}</a>' for l in LANGS if l != "en")}</p>
  </div>
</main>
</body>
</html>
"""


def write(path, text):
    p = OUT / path / "index.html" if not path.endswith(".html") else OUT / path
    p.parent.mkdir(parents=True, exist_ok=True)
    text = re.sub(r"\n\s*\n+", "\n", text)
    p.write_text(text, encoding="utf-8")


def build_pages():
    urls = []
    for lang in LANGS:
        T = L[lang]
        for key in PAGES:
            path = lp(lang, key)
            R = rel_root(path)
            if key == "home":
                h = head(lang, key, T["home_title"], T["home_desc"], R, path) + page_home(lang, R, T)
            elif key == "koselig":
                h = head(lang, key, T["k_title"], T["k_desc"], R, path, og="og-koselig") + page_koselig(lang, R, T)
            elif key in ("privacy", "kprivacy"):
                h = head(lang, key, T["p_title"], T["p_desc"], R, path, og="og-koselig") + page_legal(lang, R, T, T["p_h1"], T["p_sub"], T["privacy_html"], key)
            elif key == "terms":
                h = head(lang, key, T["t_title"], T["t_desc"], R, path) + page_legal(lang, R, T, T["t_h1"], T["t_sub"], T["terms_html"], key)
            elif key == "support":
                h = head(lang, key, T["s_title"], T["s_desc"], R, path) + page_support(lang, R, T)
            elif key == "ads":
                h = head(lang, key, T["a_title"], T["a_desc"], R, path, og="og-koselig") + page_ads(lang, R, T)
            elif key == "drug":
                h = head(lang, key, T["inv_title"], T["inv_desc"], R, path, og="og-koselig") + page_drug(lang, R, T)
            elif key == "delete":
                h = head(lang, key, T["d_title"], T["d_desc"], R, path, og="og-koselig") + page_legal(lang, R, T, T["d_h1"], T["d_sub"], T["delete_html"], key)
            # header() для правовых страниц получил ключ-заглушку: переписываем ссылки языков на верную страницу
            h = fix_lang_links(h, lang, key, R)
            if key in NOINDEX:
                h = h.replace('<link rel="canonical"', '<meta name="robots" content="noindex"><link rel="canonical"', 1)
            write(path, h)
            if key != "privacy" and key not in NOINDEX:
                urls.append(f"{DOMAIN}/{path}")
    # BUGS: Arcade Salon — только английский; тексты L["en"] + BUGS (BUGS перекрывает дату)
    T = {**L["en"], **BUGS}
    for key, path in BUGS_PAGES.items():
        R = rel_root(path)
        if key == "bugs":
            h = head("en", key, T["b_title"], T["b_desc"], R, path, og="og-bugs") + page_bugs("en", R, T)
        elif key == "bprivacy":
            h = head("en", key, T["bp_title"], T["bp_desc"], R, path) + page_legal("en", R, {**T, "date": T["bp_date"]}, T["bp_h1"], T["bp_sub"], T["bprivacy_html"], key, date_iso=BUGS_PRIVACY_DATE_ISO)
        elif key == "bdata":
            h = head("en", key, T["bd_title"], T["bd_desc"], R, path) + page_legal("en", R, {**T, "date": T["bd_date"]}, T["bd_h1"], T["bd_sub"], T["bdata_html"], key, date_iso="2026-12-31")
        else:
            h = head("en", key, T["bs_title"], T["bs_desc"], R, path) + page_bsupport("en", R, T)
        write(path, h)
        urls.append(f"{DOMAIN}/{path}")
    # Русская политика BUGS (адрес из App Store Connect): тексты L["ru"] + BUGS_RU; обязывает английская — сказано на странице
    T = {**L["ru"], **BUGS_RU}
    path = bugs_path("ru", "bprivacy")
    R = rel_root(path)
    h = head("ru", "bprivacy", T["bp_title"], T["bp_desc"], R, path) + page_legal("ru", R, {**T, "date": T["bp_date"]}, T["bp_h1"], T["bp_sub"], T["bprivacy_html"], "bprivacy", date_iso=BUGS_PRIVACY_DATE_ISO)
    write(path, h)
    urls.append(f"{DOMAIN}/{path}")
    # 404 — ссылки от корня
    T = L["en"]
    h = head("en", "home", T["nf_title"], T["nf_p"], "/", "") + page_404("/", T)
    h = h.replace('<link rel="canonical"', '<meta name="robots" content="noindex"><link rel="canonical"')
    write("404.html", h)
    # служебные файлы
    (OUT / "app-ads.txt").write_text("google.com, pub-8167533003532456, DIRECT, f08c47fec0942fa0\n", encoding="utf-8")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n", encoding="utf-8")
    sm = "".join(f"<url><loc>{u}</loc><lastmod>{(BUGS_PRIVACY_DATE_ISO if u.endswith('/bugs/privacy/') else BUGS_DATE_ISO) if '/bugs/' in u else DATE_ISO}</lastmod></url>\n" for u in urls)
    (OUT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{sm}</urlset>\n', encoding="utf-8")
    (OUT / "CNAME").write_text("coffeebeansstudio.eu\n", encoding="utf-8")
    # RFC 9116: куда писать о дыре. Срок — меньше года; просрочен → check() код 1 (обновить SECURITY_EXPIRES).
    sec = (f"Contact: mailto:{EMAIL}\nContact: {DOMAIN}/support/\nExpires: {SECURITY_EXPIRES}\n"
           f"Preferred-Languages: en, ru, pl\nCanonical: {DOMAIN}/.well-known/security.txt\n")
    (OUT / ".well-known").mkdir(exist_ok=True)
    (OUT / ".well-known" / "security.txt").write_text(sec, encoding="utf-8")
    (OUT / "security.txt").write_text(sec, encoding="utf-8")
    # Universal Links / App Links: без расширения у AASA (так требует Apple); .nojekyll ниже — Jekyll не трогает .well-known
    (OUT / ".well-known" / "apple-app-site-association").write_text(json.dumps(AASA, indent=2) + "\n", encoding="utf-8")
    (OUT / ".well-known" / "assetlinks.json").write_text(json.dumps(ASSETLINKS, indent=2) + "\n", encoding="utf-8")
    (OUT / ".nojekyll").write_text("", encoding="utf-8")
    (OUT / "site.webmanifest").write_text(json.dumps({"name": "Coffee Beans Studio", "short_name": "Coffee Beans", "icons": [{"src": "/icon-512.png", "sizes": "512x512", "type": "image/png"}], "theme_color": "#1b2530", "background_color": "#1b2530", "display": "browser"}), encoding="utf-8")
    # css/js/шрифты
    (OUT / "assets" / "fonts").mkdir(parents=True, exist_ok=True)
    for f in (SRC / "fonts").iterdir():
        if f.suffix == ".woff2":
            shutil.copy(f, OUT / "assets" / "fonts" / f.name)
    fonts = (SRC / "fonts" / "fonts.css").read_text().replace("/assets/fonts/", "fonts/")
    (OUT / "assets" / "site.css").write_text(fonts + "\n" + (SRC / "site.css").read_text(), encoding="utf-8")
    shutil.copy(SRC / "site.js", OUT / "assets" / "site.js")
    (OUT / "assets" / "badges").mkdir(parents=True, exist_ok=True)
    for f in [*(SRC / "badges").glob("*.svg"), *(SRC / "badges").glob("*.png")]:
        shutil.copy(f, OUT / "assets" / "badges" / f.name)
    # стиль «Друзей» игры (владелец 21.12 выбрал «Грифель и мел», Nano Banana): рамка открытки и доска блока кода на
    # /koselig/friend/ — те же детали, что в игре (game/assets/nb/druzya_stil/b, уменьшены до 600 px, webp с альфой)
    (OUT / "assets" / "stil").mkdir(parents=True, exist_ok=True)
    for f in (SRC / "stil").glob("*.webp"):
        shutil.copy(f, OUT / "assets" / "stil" / f.name)


def fix_lang_links(h, lang, key, R):
    for l in LANGS:
        h = re.sub(rf'href="[^"]*" hreflang="{l}" lang="{l}"', f'href="{R}{lp(l, key)}" hreflang="{l}" lang="{l}"', h)
    return h


def check(out=None):
    """Проверка собранного: каждая относительная ссылка и картинка ведёт на файл; страж безопасности. Нарушение → код 1 с перечнем."""
    out = out or OUT
    bad = []
    for p in out.rglob("*.html"):
        if p.name == "404.html":
            continue
        t = p.read_text(encoding="utf-8")
        for m in re.finditer(r'(?:href|src)="([^"#:]+?)"|(?:srcset)="([^"]+)"', t):
            refs = [m.group(1)] if m.group(1) else [s.strip().split(" ")[0] for s in m.group(2).split(",")]
            for ref in refs:
                if not ref or ref.startswith(("mailto", "http", "/")):
                    continue
                tgt = (p.parent / ref.split("?", 1)[0]).resolve()   # метка ?v= (site.css) — не часть пути
                if tgt.is_dir():
                    tgt = tgt / "index.html"
                if not tgt.exists():
                    bad.append(f"{p.relative_to(OUT)} → {ref}")
        for ph in sorted(set(re.findall(r"\{[A-Z][A-Z_]*\}", t))):   # {EMAIL}, {R}, {ADDRESS} (пустой ADDRESS в content.py) …
            bad.append(f"{p.relative_to(out)}: неподставленный шаблон {ph}")
    if (out / "app-ads.txt").read_text() != "google.com, pub-8167533003532456, DIRECT, f08c47fec0942fa0\n":
        bad.append("app-ads.txt: строка не та")
    bad += check_security(out)
    if bad:
        print("НАРУШЕНИЯ:\n  " + "\n  ".join(sorted(set(bad))[:60])); return 1
    n = len(list(out.rglob("*.html")))
    print(f"ссылки целы, страж безопасности чист: {n} страниц")
    return 0


EMAIL_RE = re.compile(r"[\w.+-]+@[\w-]+\.[a-z]{2,}", re.I)


def check_security(out):
    """Страж безопасности собранного сайта. Каждое нарушение — строка с ИМЕНЕМ класса нарушения (по ней узнаётся подлог)."""
    bad = []
    for p in sorted(out.rglob("*.html")):
        rel, t = p.relative_to(out), p.read_text(encoding="utf-8")
        m = re.search(r'<meta http-equiv="Content-Security-Policy" content="([^"]*)"', t)
        if not m:
            bad.append(f"НЕТ CSP: {rel}")
        elif "unsafe-inline" in m.group(1) or "default-src 'none'" not in m.group(1):
            bad.append(f"СЛАБЫЙ CSP: {rel}: {m.group(1)[:60]}")
        if '<meta name="referrer"' not in t:
            bad.append(f"НЕТ REFERRER-POLICY: {rel}")
        for s in re.findall(r'\sstyle="[^"]*"', t):
            bad.append(f"ВСТРОЕННЫЙ СТИЛЬ: {rel}: {s.strip()[:50]}")
        for s in re.findall(r'\son[a-z]+="[^"]*"', t):
            bad.append(f"ОБРАБОТЧИК В АТРИБУТЕ: {rel}: {s.strip()[:50]}")
        for s in re.findall(r"<script\b[^>]*>", t):
            if "src=" not in s and 'type="application/ld+json"' not in s:
                bad.append(f"ВСТРОЕННЫЙ СКРИПТ: {rel}: {s[:50]}")
        for s in set(EMAIL_RE.findall(t)):
            bad.append(f"ГОЛЫЙ АДРЕС ПОЧТЫ: {rel}: {s}")
        # ресурсы — src= и <link href=; обычные ссылки <a href> наружу (политики Google/Apple) — не загрузка, их не трогаем
        for s in re.findall(r'\ssrc="(https?://[^"]+)"', t) + re.findall(r'<link\b[^>]*\shref="(https?://[^"]+)"', t):
            if not s.startswith(DOMAIN + "/"):
                bad.append(f"ВНЕШНИЙ РЕСУРС: {rel}: {s[:60]}")
    css = out / "assets" / "site.css"
    if css.exists():
        for s in re.findall(r"url\(\s*['\"]?(https?:|//)[^)]*\)", css.read_text(encoding="utf-8")):
            bad.append(f"ВНЕШНИЙ РЕСУРС: assets/site.css: {s}")
    # Файл анонсов игры (koselig/anonsy.json, с 1.0.18; игра: scripts/anonsy.gd — shema 1, список anonsy, ≤ 64 КБ). Источник —
    # site/koselig/anonsy.json в репозитории игры (его проверяет тест игры test_anonsy.gd); здесь — что на сайт не уйдёт
    # файл, который игра отбросит целиком. Битый файл игра молча игнорирует — поэтому ловим его в сборке, а не на телефоне.
    an = out / "koselig" / "anonsy.json"
    if an.exists():
        why = ""
        raw = an.read_bytes()
        if len(raw) > 65536:
            why = f"больше 64 КБ ({len(raw)} байт)"
        else:
            try:
                d = json.loads(raw.decode("utf-8"))
                if not isinstance(d, dict):
                    why = "не объект"
                elif d.get("shema") != 1:
                    why = f"shema не 1 ({d.get('shema')!r})"
                elif not isinstance(d.get("anonsy"), list):
                    why = "нет списка anonsy"
            except (ValueError, UnicodeDecodeError) as e:
                why = f"не JSON ({str(e)[:40]})"
        if why:
            bad.append(f"ФАЙЛ АНОНСОВ: koselig/anonsy.json: {why}")
    # Фрагмент адреса приглашения (#s=<секрет> «Друзей») — секрет визитки друга: ни скрипт сайта, ни страницы его не читают
    # (не location.hash, не .hash, не hashchange) — иначе его можно увезти в Referer, адрес Play или куда угодно (20.12.2026)
    for p in sorted([*out.rglob("*.html"), *out.rglob("*.js")]):
        for s in sorted(set(re.findall(r"location\.hash|\.hash\b|hashchange", p.read_text(encoding="utf-8")))):
            bad.append(f"ЧТЕНИЕ ФРАГМЕНТА: {p.relative_to(out)}: {s}")
    # Буфер обмена пишется ТОЛЬКО по нажатию (владелец 20.12: «без молчаливого копирования»): каждый writeText( в скрипте
    # сайта лежит внутри обработчика addEventListener('click', …), который к этому месту ещё не закрыт
    for p in sorted(out.rglob("*.js")):
        js = p.read_text(encoding="utf-8")
        for m in re.finditer(r"writeText\(", js):
            i = js.rfind("addEventListener(", 0, m.start())
            seg = js[i:m.start()] if i >= 0 else ""
            if i < 0 or not re.match(r"addEventListener\(\s*['\"]click['\"]", seg) or seg.count("{") <= seg.count("}"):
                bad.append(f"КОПИЯ БЕЗ НАЖАТИЯ: {p.relative_to(out)}: строка {js.count(chr(10), 0, m.start()) + 1}")
    # Переход в Google Play без нажатия — ТОЛЬКО на Android (владелец 21.12): переход на play (location.href/assign/replace)
    # ровно один и лежит внутри ещё открытого блока if (android…), где android — признак по navigator.userAgent
    js_put = out / "assets" / "site.js"
    js = js_put.read_text(encoding="utf-8") if js_put.exists() else ""
    perehody = list(re.finditer(r"location\.(?:href\s*=|assign\(|replace\()\s*play\b", js))
    if len(perehody) != 1:
        bad.append(f"РЕДИРЕКТ В PLAY ПРОПАЛ ИЛИ ЗАДВОЕН: assets/site.js: переходов {len(perehody)}, ждали 1")
    for m in perehody:
        j = js.rfind("if (android", 0, m.start())
        seg = js[j:m.start()] if j >= 0 else ""
        if j < 0 or seg.count("{") <= seg.count("}") or "const android = /Android/i.test(navigator.userAgent)" not in js:
            bad.append(f"РЕДИРЕКТ В PLAY НЕ ТОЛЬКО ДЛЯ ANDROID: assets/site.js: строка {js.count(chr(10), 0, m.start()) + 1}")
    # Файлы связи приложения (Universal Links / App Links): битый JSON — ссылки молча открывают сайт вместо игры
    for name, need in (("apple-app-site-association", f"{APPLE_TEAM_ID}.{KOSELIG_BUNDLE}"), ("assetlinks.json", KOSELIG_BUNDLE)):
        fp = out / ".well-known" / name
        try:
            raw = fp.read_text(encoding="utf-8"); json.loads(raw)
            why = "" if need in raw and "__" not in raw else "нет приложения или незаполненный отпечаток"
        except FileNotFoundError:
            why = "нет файла"
        except ValueError as e:
            why = f"не JSON ({str(e)[:40]})"
        if why:
            bad.append(f"ФАЙЛ СВЯЗИ ПРИЛОЖЕНИЯ: .well-known/{name}: {why}")
    for sp in (out / ".well-known" / "security.txt", out / "security.txt"):
        if not sp.exists():
            bad.append(f"НЕТ SECURITY.TXT: {sp.relative_to(out)}"); continue
        st = sp.read_text(encoding="utf-8")
        for f in ("Contact:", "Expires:", "Preferred-Languages:", "Canonical:"):
            if f not in st:
                bad.append(f"SECURITY.TXT БЕЗ ПОЛЯ {f[:-1]}: {sp.relative_to(out)}")
        m = re.search(r"Expires: (\S+)", st)
        if m and m.group(1)[:10] <= DATE_ISO:
            bad.append(f"SECURITY.TXT ПРОСРОЧЕН: {sp.relative_to(out)}: {m.group(1)}")
    return bad


def podlog():
    """Самопроверка стража: 9 подлогов в копию docs/ (6 безопасности + битый файл анонсов + чтение фрагмента + битый AASA), каждый обязан быть назван СВОЕЙ строкой. Код 0 — все пойманы, 1 — нет."""
    import tempfile
    cases = [  # (имя, правка файла → текст, ожидаемая строка причины)
        ("голый адрес",     "index.html", lambda s: s.replace("</main>", f"<p>{EMAIL}</p></main>", 1), "ГОЛЫЙ АДРЕС ПОЧТЫ: index.html: " + EMAIL),
        ("style-атрибут",   "index.html", lambda s: s.replace("<h1>", '<h1 style="color:red">', 1),       "ВСТРОЕННЫЙ СТИЛЬ: index.html: style=\"color:red\""),
        ("внешний скрипт",  "koselig/index.html", lambda s: s.replace("</body>", '<script src="https://cdn.example.com/x.js"></script></body>', 1), "ВНЕШНИЙ РЕСУРС: koselig/index.html: https://cdn.example.com/x.js"),
        ("снят CSP",        "support/index.html", lambda s: re.sub(r'<meta http-equiv="Content-Security-Policy"[^>]*>', "", s), "НЕТ CSP: support/index.html"),
        ("встроенный скрипт", "ru/index.html", lambda s: s.replace("</body>", "<script>alert(1)</script></body>", 1), "ВСТРОЕННЫЙ СКРИПТ: ru/index.html: <script>"),
        ("битый файл анонсов", "koselig/anonsy.json", lambda s: s[: len(s) // 2], "ФАЙЛ АНОНСОВ: koselig/anonsy.json: не JSON"),
        ("скрипт читает фрагмент", "assets/site.js", lambda s: s + "\nconst s = location.hash;\n", "ЧТЕНИЕ ФРАГМЕНТА: assets/site.js: location.hash"),
        ("копия без нажатия", "assets/site.js", lambda s: s.replace("    if (kod) {\n", "    if (kod) {\n      navigator.clipboard.writeText(kod);\n", 1), "КОПИЯ БЕЗ НАЖАТИЯ: assets/site.js"),
        ("переход в Play всем", "assets/site.js", lambda s: s.replace("if (android && play) {", "if (play) {", 1), "РЕДИРЕКТ В PLAY НЕ ТОЛЬКО ДЛЯ ANDROID: assets/site.js"),
        ("битый AASA", ".well-known/apple-app-site-association", lambda s: s[: len(s) // 2], "ФАЙЛ СВЯЗИ ПРИЛОЖЕНИЯ: .well-known/apple-app-site-association: не JSON"),
        ("security.txt просрочен", ".well-known/security.txt", lambda s: re.sub(r"Expires: \S+", "Expires: 2020-01-01T00:00:00.000Z", s), "SECURITY.TXT ПРОСРОЧЕН: .well-known/security.txt: 2020-01-01T00:00:00.000Z"),
    ]
    missed = 0
    for name, f, mut, want in cases:
        with tempfile.TemporaryDirectory() as d:
            cp = Path(d) / "docs"; shutil.copytree(OUT, cp)
            p = cp / f; p.write_text(mut(p.read_text(encoding="utf-8")), encoding="utf-8")
            got = check_security(cp)
            hit = any(g.startswith(want) for g in got)
            print(f"{'пойман ' if hit else 'ПРОПУЩЕН'} подлог «{name}» → {want if hit else 'ждали: ' + want + '; получили: ' + '; '.join(got[:3])}")
            missed += not hit
    clean = check_security(OUT)
    if clean:
        print("ПРОВАЛ: страж ругается на чистую сборку: " + "; ".join(clean[:3]))
    print(f"самопроверка стража: {len(cases) - missed} из {len(cases)} подлогов пойманы, чистая сборка {'чиста' if not clean else 'НЕ ЧИСТА'}")
    return 1 if (missed or clean) else 0


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    if not ONLY_PAGES:
        build_images()
    build_pages()
    if "--podlog" in ARGS:
        sys.exit(podlog())
    sys.exit(check())
