# coffeebeansstudio.eu — сайт студии Coffee Beans Studio

**Цель одной фразой:** дать человеку, который нашёл Koselig в магазине (или магазину, который проверяет разработчика), тёплое
первое впечатление о студии и честные ответы — что за игра, что она делает с данными, куда писать.
**Правило отбора текста:** фраза проходит, только если её можно проверить в коде игры (репозиторий игры, папка `game/`) или в магазине.

- Прод: https://coffeebeansstudio.eu (GitHub Pages, ветка `main`, папка `/docs`, файл `docs/CNAME`)
- Репозиторий: https://github.com/truedba/coffeebeansstudio-site · локально `~/coffeebeansstudio-site`
- Обязательные адреса для магазинов: `/privacy/`, `/koselig/privacy/`, `/terms/`, `/support/`, `/koselig/delete-data/`,
  `/app-ads.txt` (строка AdMob `pub-8167533003532456`).
- `/koselig/ads/` — «Реклама в Koselig» (Apple 2.5.18, жалоба на рекламу; ветка `koselig-reklama`, 12.12, не выложена до «да» владельца): открывает ссылка меню игры «Пожаловаться на рекламу» с `?v=<версия>&p=<ios|android>`; `site.js` берёт только годные v и p, показывает строку `a_ver` и дописывает её в письмо. Тексты — `ADS` в конце `content.py`. Те же страницы на `/es/…`, `/de/…`, `/fr/…`, `/it/…`, `/pl/…`, `/ru/…` (переводы, обязывает английская).

- `/koselig/anonsy.json` — анонсы новой версии для игры (с 1.0.18 игра читает его при запуске и раз в час при возврате, фон —
  раз в сутки). **На сайте — урезанный файл без пояснений** (владелец 16.12): сейчас ровно `{"shema":1,"anonsy":[]}`. Источник —
  `site/koselig/anonsy.json` в репозитории игры, сюда копируется байт в байт (`cp`); перед копией `~/tooling/godot-rig/bin/engine.sh
  test test_anonsy.gd` из `game/` (проверяет, что файл годен и урезан; образец записи с пояснениями `_kak`/`_primer` —
  `game/tests/dannye/anonsy_obrazec.json`, на сайт не идёт). Сборка сайта проверяет, что файл читается игрой (строка «ФАЙЛ АНОНСОВ»).
- Магазины: App Store `KOSELIG_APP_STORE`, Google Play `KOSELIG_PLAY` (`build.py`); значки — `src/badges/` (Apple SVG, Google PNG).

## Сборка
```
python3 build.py          # картинки (если их нет) + страницы → docs/, в конце проверка ссылок: 0 цело · 1 битые · 2 нет исходников
python3 build.py --pages  # только страницы
python3 build.py --podlog # самопроверка стража: подлоги в копию docs/ (безопасность + битый koselig/anonsy.json + «ЧТЕНИЕ ФРАГМЕНТА» и «КОПИЯ БЕЗ НАЖАТИЯ» в site.js + битый AASA + просроченный security.txt), каждый назван своей строкой (условие: N из N)
```
Стиль подключается как `assets/site.css?v=<10 знаков sha256 src/site.css>` (`CSS_V` в `build.py`): Cloudflare держит его 4 ч, метка меняется с каждой правкой CSS; проверка ссылок отбрасывает `?…`, битый путь со знаком `?v=` по-прежнему ловит (проверено 17.12).
Неподставленный шаблон вида `{ВЕРХНИЙ_РЕГИСТР}` на любой странице — нарушение («неподставленный шаблон {ADDRESS}»). Почтовый адрес контролёра — `ADDRESS` в `content.py`: словарь «язык → адрес», страна на языке страницы (ровно как на странице разработчика в Play Console); пока он пуст, `{ADDRESS}` в политике держит сборку красной, и заглушка на сайт не уходит.
Проверка после сборки — ссылки И **страж безопасности** (`BEZOPASNOST.md`: CSP без unsafe-inline, Referrer-Policy, нет
style=/встроенных скриптов/голых адресов/внешних ресурсов, security.txt не просрочен). Почта на страницах собирается в `site.js`
из `data-u/data-d/data-t` — в HTML адреса нет. Заголовки живого сайта: `python3 ~/tooling/web-headers/webheaders.py URL`.
Тексты — `content.py` (7 языков, как в игре: en es de fr it pl ru; порядок — `LANGS` в `build.py`), вёрстка — `src/site.css`, `src/site.js`, шаблоны — функции `page_*` в `build.py`.
Картинки-исходники в `src/img/` в git не лежат (сотни МБ): откуда они —
- кадры Nano Banana 4K: `game/assets/sait/*.png` в репозитории игры, промпты — `art/NB_SAIT.tsv`, учёт — `art/GEN-LEDGER.md` там же;
- бонсай и логотип с пурпура: `bash ~/tooling/claude-rig/rig.sh prep_key.py <src> <out> [--no-crop]` (розовые лепестки сохраняются);
- иконка и заставка игры: `game/assets/icon.png`, `nb/zs_fon_a.png` в репозитории игры;
- кадры игры 1170×2084 (англ.): `SHOT_TOLKO=yazyki SHOT_YAZYKI=en … engine.sh run --resolution 1170x2532 --script tools/shot.gd` в папке `game/` репозитория игры.
Сборка картинок пересобирает только недостающие webp/avif; исходник нужен, лишь если чего-то не хватает (копия без `src/img`, но с готовым `docs/` не падает).
**BUGS: Arcade Salon** (`/bugs/`, `/bugs/privacy/`, `/bugs/support/` — только английский; тексты `BUGS` в `content.py`, шаблон `page_bugs`):
- **`/ru/bugs/privacy/`** — русский перевод политики (30.12.2026): этот адрес стоит в App Store Connect у русской локали
  (`docs/выпуск/asc_listing_7lang.json` игры, `privacy_url_ru`), а страница не собиралась — с выпуска 1.0.8 он отвечал 404.
  Тексты — `BUGS_RU` в `content.py`, языки страниц BUGS — `BUGS_LANGS` и `bugs_path()` в `build.py`. Перевёл агент, юрист не
  вычитывал. Правишь английскую политику BUGS — в том же коммите правь `BUGS_RU`. Проверка всех адресов из листинга:
  `for u in $(grep -o 'https://coffeebeansstudio[^"]*' <игра>/docs/выпуск/asc_listing_7lang.json); do curl -s -o /dev/null -w "%{http_code} $u\n" $u; done`.
- **30.12.2026, минимум к 1.1.0** (слово владельца 22:06: «только то, что обязывает закон»): в политике en+ru добавлены
  Android (`eu.coffeebeansstudio.bugs`, рекламный ID), рейтинг рекламы PG на Android, 3D одной строкой в §1
  и §4. У политики своя дата (`bp_date`, `BUGS_PRIVACY_DATE_ISO`): поддержка и страница игры не правились и дату не меняют.
  Сети медиации Meta Audience Network и AppLovin в политике BUGS НЕ названы (30.12, владелец: «Applovin у нас не работает»;
  оба SDK убираются из Android-сборки). Выкладывать только после проверки выпускного AAB без них (`release_check.py sdk`).
- макет страницы — Nano Banana, вариант «C» из трёх (02.12.2026): `~/lotok/art/sait_bugs/maket/bugs_maket_{a,b,c}.png`, референс — один коллаж
  «сайт + игра» `~/lotok/art/sait_bugs/ref/ref_collage.jpg`; учёт трат — `~/lotok/art/GEN-LEDGER.md`;
- `bugs_hero.png` — кадр Nano Banana 4K `~/lotok/art/sait_bugs/maket/bugs_hero_crt.png` (на экране — настоящий босс #001 Hive Mother по вырезке из кадра магазина);
  `bugs_hero_tel.png` — его вырезка `-crop 2900x3072+60+0`; `docs/assets/og-bugs.jpg` — он же 1200×630;
- `bugs_icon.png` — `~/invaders/bugs/assets/app_icon.png`; `bshot1…6.png` — `~/invaders/build/store_media/screenshots_69/en-US/01…06.png`;
- `bboss1…6.png` — карточки Кодекса из `05.png` того же каталога (434×292, без рамки; #001–#005, #010); `bmode_classic.png` — `01.png -crop 800x500+245+1545`,
  `bmode_arena.png` — `03.png -crop 800x500+250+1140`. Тип «ascii» в `IMAGES` — мягче сжатие, чтобы тонкие символы не плыли.
**Главная** (аудит и переделка 02.12.2026, таблица утверждений — в отчёте того дня; правки строк — `IZMENENIYA_TEKSTOV.md`):
- Koselig вышел в App Store 23.11.2026 (живая 1.0.14) — значок ведёт на `KOSELIG_APP_STORE` в `build.py` (без витрины страны);
  в ЕС-27 игры пока нет (DSA) — это сказано под значком (`hk_store_note`); снять, когда игра появится в ЕС. Google Play — не публичный (404), значка нет.
- значки «Download on the App Store» — `src/badges/app-store-<язык>.svg`, официальные файлы Apple Marketing Tools
  (`https://toolbox.marketingtools.apple.com/api/v2/badges/download-on-the-app-store/black/<en-us|ru-ru|de-de|es-es|fr-fr|it-it|pl-pl>`), без правок;
- кадры телефонов `k14_<язык>_{1,3}.png` — кадры App Store 1.0.14 `art/appstore_listing/screens_1014/1206x2622/<локаль>/01.png, 03.png` в репозитории игры;
- список и «Новое в Koselig» (`hk_feats`, `hn_*`) — только то, что есть в карточке App Store живой версии; функции невыпущенной версии не писать.
- подвал главной — ссылки обеих игр группами (`footer(..., "home")`); на остальных страницах подвал прежний.
**Шапка** (02.12.2026, просьба владельца «нет кнопки Bugs»): в каждой шапке обе игры — `Koselig · BUGS · Поддержка · язык` на 7 языках
(BUGS с любого языка ведёт на английскую `/bugs/`, `hreflang="en"` без `lang=` — иначе `fix_lang_links` примет её за пункт переключателя);
у страниц BUGS — `Koselig · BUGS · Privacy · Support` (Koselig — английская `/koselig/`). На 390 px шапка влезает строкой на всех языках
(название студии на ≤ 560 px скрыто), ширина проверена web-shot.
**Страница игры** `/koselig/` (02.12.2026, как главная; строки — `IZMENENIYA_TEKSTOV_2.md`, черновик строк — `work/teksty/novye_koselig.py`):
- первый экран — значок App Store (`store_badge()` в `build.py`, общий с главной) и `hk_store_note` вместо «Скоро в App Store и Google Play»;
- тексты, «Что внутри» и подписи кадров — из карточки App Store 1.0.14 и строк игры сборки 14 (lotok `7c0d1be`, `teksty.csv`); «три сохранения» — `YACHEEK = 3` в `igra.gd`;
  бонсай-помощник убран (в 1.0.14 его нет), Android/Google Play убраны; функции невыпущенной 1.0.15 не писать;
- лента кадров — кадры App Store 1.0.14 `k14_<язык>_1…6` (`screens_1014/1206x2622/<локаль>/01…06.png`); старые `shot1…6` и `bonsaj_*` больше не используются.
**Политика BUGS** (`/bugs/privacy/`, 02.12.2026) — по образцу политики Koselig (ст. 13 GDPR: основания по целям, сроки, право на жалобу в надзорный орган — одной фразой, без адреса и ссылок (владелец 02.12.2026),
почтовый адрес `ADDRESS`); откуда факты — комментарий над `BUGS` в `content.py`. Включили в BUGS Firebase или другую сеть — СНАЧАЛА правка политики.
OG-картинки: `src/og.html` + `work/og.mjs` (Playwright, Chrome) → `docs/assets/og-*.jpg`.

## Языки
Семь — ровно языки игры. Названия кнопок и терминов (Тупик?/Stuck?/¿Atascado?/Verrannt?/Sans issue ?/Bloccato?, «Без рекламы»,
Настройки, Позиции, материалы столов, лотков и фигур) берутся из `tools/teksty_gen.py` репозитория игры — единого источника строк игры:
сайт обязан называть то, что игрок видит на экране. Правовые страницы переводятся без изменения смысла; на каждой — пометка,
что обязывает английская версия. Новый язык: словарь `L["xx"]` в `content.py` с теми же ключами, что `L["en"]` (включая
`lang_label`), + `LANGS` и `og:locale` в `build.py`. Переключатель — `<details class="langs">` (не встаёт строкой в шапку
телефона 390 px); без JS раскрывается сам, `site.js` только закрывает его по клику мимо и Esc.
Кадр с раскрытым меню: `node ~/tooling/web-shot/webshot.mjs shot URL out.png 390 844 --click='.langs summary'`.

## Проверки
Глобальный предмет **web-shot** (`~/tooling/web-shot`, ID `web-shot`, граф: `python3 ~/tooling/graph.py show web-shot`):
- `node ~/tooling/web-shot/webshot.mjs shot URL out.png 390 844 --full` — кадр страницы;
- `… weight URL 390 844` — вес; `… idle URL 1440 900` — страница замирает (код 1 «ЖИВЁТ В ПОКОЕ» — нельзя выкладывать);
- до переключения DNS: `PAGES_IP=185.199.108.153 node … shot http://coffeebeansstudio.eu/ out.png`;
- Lighthouse: `npx lighthouse@12.2.1 URL --only-categories=performance,accessibility,best-practices,seo`.
`work/` (не в git) — черновики, из которых вынесен web-shot; OG-картинки — `work/og.mjs` + `src/og.html`.

## «Друзья»: приглашение `/koselig/friend/` и связь ссылок с игрой (20.12.2026, #101/#102)
- Ссылка из игры: `https://coffeebeansstudio.eu/koselig/friend?k=КОД&d=<открытка>#s=<секрет>` (`game/scripts/druzya_ekran.gd` SSYLKA,
  `druzya_klient.gd ssylka()`). GitHub Pages сам ведёт `/friend` → `/friend/`, строку запроса сохраняет.
- Страница на 7 языках (`page_drug`, тексты `DRUG` в конце `content.py` — слепой UX-редактор), `noindex`, нет в `sitemap.xml`.
  `site.js` берёт ТОЛЬКО годное: `k` — 6 знаков `23456789ABCDEFGHJKLMNPQRSTUVWXYZ` (показ `KX7-4PM`), `d` — `gnom|malchik|volk|kot|zajka|medved`
  (иначе гномик); кнопка Play получает `&referrer=k%3D<КОД>`; английская страница переводит на язык телефона, перенося только
  `k` и `d` (фрагмент отбрасывается); выбранный руками язык помнится в `sessionStorage` вкладки.
- **Фрагмент (`#s=`) — секрет визитки, сайт его не читает.** Страж: `ЧТЕНИЕ ФРАГМЕНТА` (`location.hash`, `.hash`, `hashchange`
  в любом `.html`/`.js` → код 1).
- Открытки: `game/assets/nb/druzya/priglasheniya/pr_<d>.jpg` → `src/img/drug_<d>.jpg` → `drug_<d>-{360,600}.webp/avif` (≈30–80 КБ);
  на странице обрезаны сверху (табличку под надпись заполняет игра).
- `/.well-known/apple-app-site-association` (без расширения; Team ID `757H9385S9`, путь `/koselig/friend*`) и `assetlinks.json`
  (SHA-256 ключа подписи Google Play — Android Publisher API `generatedApks.list`, и ключа загрузки — `keytool` по ключу из
  `tools/android/aab.conf` игры) пишет `build.py` (`AASA`, `ASSETLINKS`); битый JSON — `ФАЙЛ СВЯЗИ ПРИЛОЖЕНИЯ`.
  GitHub Pages отдаёт AASA как `application/octet-stream` — проверка у Apple: `curl https://app-site-association.cdn-apple.com/a/v1/coffeebeansstudio.eu`.

## Движение (правило владельца: живёт, только пока смотрят)
Одно оркестрованное движение — открытие кадра на первом экране (шторки + наезд, конечные). Таймеров нет; параллакс — rAF только по
событию прокрутки; `visibilitychange` ставит CSS на паузу; `prefers-reduced-motion` убирает всё движение.

## Откуда факты политики (сверено 12.11.2026)
- реклама: `game/scripts/reklama.gd`, `reklama_poing.gd` (только rewarded, UMP до запуска SDK, ролик грузится заранее);
  `foundation/ads/ad_service_v2.gd` + `addons/admob/src/utils/AdMobSettings.gd`: `is_for_child_directed_treatment=false`, `max_ad_content_rating=PG`;
- адаптеры медиации Meta/AppLovin есть в Android-сборке (`addons/admob/admob_export_plugin.gd`), в AdMob не включены (BACKLOG P2);
- Firebase: плагины закомментированы (`android/overlay/build.gradle`), аналитика — заглушка `DummyAnalytics`;
- iOS: нет `NSUserTrackingUsageDescription` → ATT не спрашивается; `PrivacyInfo.xcprivacy`: `NSPrivacyTracking=false`;
- покупка: `scripts/pokupka.gd`, товар `koselig.no_ads`, состояние `user://pokupki.json`; сохранения — файл сохранения игры в `user://`.
- удаление данных (18.11, вариант A разбора Radle — `docs/RAZBOR-oblako-i-privacy-2026-11-18.md` в репозитории игры): встроенного удаления в игре нет,
  строка «Настройки → Удалить мои данные» открывает `/koselig/delete-data/`; кода установки нет. iCloud (KVS): проверено владельцем
  на iPhone 18.11 — в «Управлении хранилищем» Koselig НЕТ, поэтому путь «стереть копию» на сайте не пишется (решение владельца впереди);
  пишется только: копия под Apple ID, мы её не читаем, удаление игры её не стирает, копирование выключается в Настройки → [имя] → iCloud → See All
  («Показать все» и т. п. — как в iOS на языке страницы); другое устройство с тем же Apple ID / аккаунтом Google снова зальёт прогресс в облако.
- 22.11 (решения владельца по GDPR-аудиту): Remote Config и идентификатор установки Firebase — только после окна согласия (ЕЭЗ/UK/CH — цель
  TCF 1; отказ — встроенные настройки), §8 — Remote Config на согласии; Analytics без рекламных идентификаторов (Android
  `google_analytics_adid_collection_enabled=false`, iOS `GOOGLE_ANALYTICS_ADID_COLLECTION_ENABLED=NO`, `…IDFV_COLLECTION_ENABLED=NO`);
  Game Center не используется (iCloud KVS работает без него); события `perf_session` (`scripts/perf.gd`, `scripts/ev_game.gd`) и
  `boot_ready` (`foundation/boot/boot.gd`, `_timings()`) названы в §4 с параметрами.
- «Друзья» (1.0.20, §12 `#friends` политики и блок на странице удаления; сверено 20.12.2026 по ветке игры
  `worktree-agent-ae5c0d7a14ffffbae`): клиент `game/foundation/druzya/druzya_klient.gd` (конверт 369 Б: имя, уровни, звёзды,
  герой, время, метка блокировки — звания НЕТ; приглашение 72 ч, продлевается раз в сутки, до 10 ответов — код НЕ одноразовый;
  запись к другу 7 дн, перевыкладывается при заходе, если старше суток; облачный слот «druzya»), экран
  `scripts/druzya_ekran.gd` (Удалить мой профиль / Удалить из друзей / Заблокировать / Пожаловаться на имя письмом / Сменить код),
  `scripts/igra.gd` (страны `FRIENDS_STRANY_NET` = RU,BY по витрине магазина, запасной — регион телефона; Install Referrer;
  «Удалить мои данные» сначала предлагает удалить профиль), App Check `foundation/appcheck/appcheck_klient.gd` (Play Integrity;
  App Attest, запасной DeviceCheck), события `scripts/ev_game.gd` `DRUZYA_SOBYTIYA` (9 событий, §4: +friend_blocked/friend_unblocked, main 21.12.2026; буфер обмена — только по «Вставить», `druzya_ekran.gd` clipboard_get, §12), правила
  `docs/druzya/firestore.rules`, Firestore eur3, TTL Firestore по `istekaet` (удаление обычно ≤ 24 ч после срока). «28 дней» и
  чистильщика больше нет — не писать. Основания: §8 — 6(1)(b) для «Друзей», 6(1)(f) для App Check и жалоб на имена.
  Тексты 7 языков — агент-редактор, вычитка — слепые носители по одному на язык (build-integrity bld.52), 20.12.2026.
**Включили Firebase, медиацию или новую сеть — СНАЧАЛА правка `content.py` (раздел ads/no) и дата, потом сборка игры.**
