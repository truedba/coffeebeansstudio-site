# Тексты сайта coffeebeansstudio.eu на семи языках (как в игре). Факты об игре — только из кода игры (см. README.md, раздел «Откуда факты»).
# Правило отбора: фраза проходит, если её можно проверить в коде игры или в магазине; «красивое, но непроверяемое» — нет.

DATE_ISO = "2026-12-26"
EMAIL = "support@coffeebeansstudio.eu"
# Почтовый адрес контролёра (GDPR ст. 13: личность и контакты) — ровно как на публичной странице разработчика в Play Console.
# Пусто — в тексте остаётся {ADDRESS}, и сборка падает «неподставленный шаблон {ADDRESS}»: заглушка на сайт не уходит.
ADDRESS = {  # язык страницы → адрес (страна на языке страницы); сверено с Play Console, заказчик 18.11
    "en": "Złota 83/90, 00-819 Warszawa, Poland",
    "ru": "Złota 83/90, 00-819 Warszawa, Польша",
    "pl": "Złota 83/90, 00-819 Warszawa, Polska",
    "es": "Złota 83/90, 00-819 Warszawa, Polonia",
    "de": "Złota 83/90, 00-819 Warszawa, Polen",
    "fr": "Złota 83/90, 00-819 Warszawa, Pologne",
    "it": "Złota 83/90, 00-819 Warszawa, Polonia",
}

L = {}

# ─────────────────────────────── ENGLISH ───────────────────────────────
L["en"] = dict(
    name="English", short="EN", date="26 December 2026",
    nav_koselig="Koselig", nav_support="Support", skip="Skip to content", lang_label="Language",
    foot_legal="Privacy", foot_terms="Terms", foot_support="Support", foot_delete="Delete data",
    home_title="Coffee Beans Studio — independent mobile games",
    home_desc='Coffee Beans Studio is a small independent studio. Koselig, a cozy wooden tray puzzle, is out on the App Store and Google Play. Next: BUGS: Arcade Salon, a retro CRT space shooter.',
    hero_eyebrow="Coffee Beans Studio",
    hero_h1="Small games,<br>made with care",
    hero_p='We are Coffee Beans Studio. Our first game, Koselig, is out on the App Store and Google Play; the second, BUGS, is on its way.',
    hero_cta="Meet Koselig",
    hero_cta_bugs="Meet BUGS",
    ch1_h="Brewed slowly",
    ch1_p="Coffee Beans Studio is a small independent studio. We care about rules you can learn in a minute and honest design. Koselig is a calm puzzle of wood, linen and candlelight; BUGS is a bright arcade shooter drawn in glowing characters.",
    ch2_h="Koselig",
    ch2_sub="A wooden tray puzzle",
    ch2_p="Fit every piece into the wooden tray. A winter path of 24 levels leads from small 4×4 trays to 8×8, and a boy carries a little fir tree home: every level you solve hangs a new ornament on it.",
    ch2_cta="About the game",
    hb_sub="A retro CRT space shooter",  # блок BUGS на главной (игра на английском; страница /bugs/ — только английская)
    hb_p="Two space shooters in one glowing terminal: 300 waves and 100 bosses drawn in ASCII characters.",
    hb_note="iPhone and iPad · in English",
    # главная 02.12.2026: Koselig вышел (App Store 1.0.14), список и «Новое» — из карточки App Store 1.0.14
    hk_feats=[
        'Up to three stars on every tray',
        'Hints only when you ask: check the tray, fix a near miss or place one piece',
        'Seven trays, four tables, five piece materials',
        'No banners and no pop-up ads',
    ],
    hk_store_alt="Download on the App Store",
    gp_store_alt='Get it on Google Play',
    hk_store_note='iPhone, iPad and Android',
    hn_h="New in Koselig",
    hn_p='After level 24, a little house lights up on the map, and a new <em>Daily level</em> waits there every day. A fourth table, <em>Forest</em>, with a campfire in the evening and the moon at night. A new hint, <em>Puzzle</em>: bits of a picture on the pieces show where each one goes. And levels 1–19 are now open right away.',
    word_q="koselig",
    word_def="<em>Norwegian</em> — cozy, warm, pleasantly intimate. The feeling of a candle, a blanket and good company.",
    end_h="Say hello",
    end_p="Questions, ideas or a bug in one of our games? We read every letter.",
    # Koselig
    k_title='Koselig — a cozy wooden tray puzzle for iPhone, iPad and Android',
    k_desc='Koselig is a calm wooden tray puzzle: 24 levels on a winter path, up to three stars on every tray, hints only when you ask and, once the path is done, a new Daily level every day. On the App Store and Google Play.',
    k_eyebrow="A game by Coffee Beans Studio",
    k_h1="Koselig",
    k_lead="A cozy wooden tray puzzle. Fit every piece into the tray and help a boy carry his little tree home.",
    k_about_h="Puzzle, unhurried",
    k_about_p=[
        'Koselig is a quiet wooden puzzle that feels as if it lies on the table in front of you. Drag a piece with your finger, tap to turn it, double-tap to flip it — and fill every cell of the tray. Any filled tray wins, and some trays hide a perfect solution where no two pieces of the same colour touch.',
        'A lantern-lit winter path of 24 levels leads from small 4×4 trays to 8×8. Each chapter first teaches one trick on a small tray, then gives you a level where you use it on your own. A boy carries a little fir tree home along the path, and every level you solve hangs a new ornament on it.',
        'The game never shows a solution on its own. When you feel stuck, tap <em>Stuck?</em> and the hints open one by one, lightest first: <em>Still solvable?</em> only tells you whether your position can still be completed, <em>Fix layout</em> turns a near miss into a layout you can finish, and <em>Next move</em> puts one piece in its place. From level 7 there is also <em>Puzzle</em>: bits of a picture on the pieces show where each one goes. From level 8 you can skip a level and come back for its ornament later.',
    ],
    k_feat_h="What is inside",
    k_feats=[
        ('At your pace', 'Levels 1–19 are open right away. Levels 20–24 are the <em>Final chapter</em>: one new level a day, or the next one right away for a short video. The <em>Full version, no ads</em> opens all levels and the finale at once.'),
        ('A winter path', '24 levels, from 4×4 trays to 8×8. At the end, the little tree waits by the fireplace with the ornaments you collected.'),
        ('Daily level', 'Solved all 24? A little house lights up on the map, and every day a new level waits inside on the big 8×8 tray. Its difficulty follows how you played the path, and it is never easier than the end of it. Not solved today? The same level waits tomorrow.'),
        ('Stars', 'Up to three stars on every tray. Checking whether the tray can still be filled never costs a star; the stronger hints cost one.'),
        ('Daily gift', 'Every day a gift box waits on the map. Tap <em>i</em> to see every prize and its chance. Two tries a day, each for a short video, or no videos at all with the <em>Full version, no ads</em>. Inside: an ornament for the tree, a magic piece, a level rule, a mistake finder, a <em>Puzzle for a level</em>, a star charm or the rare <em>Golden clover</em> sticker. Reminders come only if you allow them.'),
        ('Stickers and album', 'A new sticker arrives with <em>Ta-da!</em> on the victory screen. The <em>Album</em> on the map is a sticker book with 28 stickers, and each one tells you how to earn it.'),
        ('Four tables', 'Oak, linen and walnut, each with its own quiet life: a candle, steam over tea, lavender in the breeze. And <em>Forest</em>: a campfire glows in the evening and the moon shines at night. Your third <em>Daily gift</em> brings it (the days don’t have to be in a row); with the <em>Full version, no ads</em>, it is yours right away.'),
        ('Trays and pieces', 'Trays in pine, walnut, stone, steel, brass, olive and cherry. Pieces in paint, wood, stone, metal and terrazzo — and the knock of the pieces changes with the material.'),
        ('The cat', 'Sit idle for a while and a cat’s paw may steal a piece from the table. It always comes back, and you can switch the cat off in Settings.'),
        ('Saves', 'Three saves for layouts you want to come back to later.'),
        ('Seven languages', 'English, Español, Deutsch, Français, Italiano, Polski and Русский.'),
    ],
    k_ads_h="Fair about ads",
    k_ads_p="No banners and no pop-up ads. A short video plays only when you choose one: for a hint or the <em>Stuck?</em> check, to skip a level, for the gift of the day or to open the next level right away. One optional purchase, <em>Full version, no ads</em>, opens all levels and the finale at once and removes the videos.",
    k_shots_h="Screenshots",
    k_shot_alts=[
        "The winter map: a boy carries a fir tree along a snowy, lantern-lit path",
        "A walnut tray on the linen table, with a painted piece beside it",
        "A stone tray on the walnut table, with wooden pieces",
        "An olive-wood tray on the oak table, with stone pieces",
        "A brass tray on the linen table, with metal pieces",
        "A steel tray on the walnut table, with terrazzo pieces",
    ],
    k_platforms='iPhone, iPad and Android · English, Español, Deutsch, Français, Italiano, Polski, Русский',
    k_links_h="Good to know",
    # legal common
    legal_updated="Last updated",
    # privacy
    p_title="Privacy Policy — Koselig",
    p_desc="How the Koselig game and coffeebeansstudio.eu handle your data: no accounts, progress on your device, Google AdMob for optional rewarded videos, purchases via Apple and Google.",
    p_h1="Privacy Policy",
    p_sub="Koselig and coffeebeansstudio.eu",
    # ИМЯ ПОКУПКИ: решено владельцем 23.12 — «Коллекционное издание» с 1.0.20. Пока в магазинах живёт 1.0.19, главным стоит
    # прежнее имя, а новое названо в §5, условиях §3 и поддержке. Когда 1.0.20 выйдет в обоих магазинах — поменять местами всюду.
    privacy_html="""
<p>This policy explains what happens to your data when you play <strong>Koselig</strong> on iPhone or Android and when you visit <strong>coffeebeansstudio.eu</strong>.</p>

<h2 id="who">Who we are</h2>
<p>Koselig is published by <strong>Coffee Beans Studio</strong>. The controller of your personal data under the GDPR is <strong>Dzmitry Kurtsikau</strong>, a private individual in Poland (“we”, “us”). Postal address: {ADDRESS}. For any question about privacy, write to <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>

<h2 id="short">In short</h2>
<ul>
<li><strong>No Koselig accounts</strong>; we never ask for your name, email or phone number.</li>
<li>Ads are only <strong>videos you choose to watch</strong> (Google AdMob).</li>
<li>Statistics and crash reports (Google Firebase) can be switched off in <em>Settings → Statistics</em>.</li>
<li><strong>Friends</strong> is optional, end-to-end encrypted and stored in the EU. We do not sell your data.</li>
</ul>

<h2 id="device">1. Your phone and your cloud copy</h2>
<p>The game saves your progress, settings, the purchase status and your ad consent choice on your phone; if you use <em>Friends</em>, also your profile, your friend list and what your friends sent you last. Deleting the app deletes all of this.</p>
<p>So that you can continue on another device, the game copies this data (except the consent choice) to your own account: on iPhone to <strong>iCloud</strong> (Koselig does not use Game Center), on Android to <strong>Google Play Games</strong> if you sign in when the game asks; Google then also receives your Play Games profile (gamer name and avatar). Apple and Google keep the copy under their own privacy policies; we cannot read it.</p>

<h2 id="ads">2. Ads: Google AdMob</h2>
<p>Koselig shows only rewarded videos that you choose to watch, from <strong>Google AdMob</strong>, with no other ad networks and no mediation. (Android versions up to 1.0.16 also contained the Meta Audience Network and AppLovin SDKs, which could contact their servers at start; updating removes them.)</p>
<p>After the consent step, the game starts Google’s ad SDK and loads one video in advance, so Google may receive data even if you never watch an ad: the Advertising ID on Android (on iPhone the IDFA, only if you allow tracking), other device identifiers, your IP address (approximate location), device and app information, and your interactions with ads. Google, as an independent controller, and the ad partners listed in Google’s consent form use this data to show and measure ads and prevent fraud, and to personalise ads only with your consent where consent is required. Google and its partners may collect information about your activity in other apps and on other websites over time. On Android, Google may also use the Privacy Sandbox ad features, which you can turn off in your phone’s ad privacy settings. See <a href="https://policies.google.com/technologies/partner-sites" rel="noopener">how Google uses information from apps that use its services</a> and the <a href="https://policies.google.com/privacy" rel="noopener">Google Privacy Policy</a>.</p>

<h2 id="consent">3. Your choices</h2>
<p>In the EEA, the UK and Switzerland, Google’s consent form (User Messaging Platform) appears before any ads or statistics; you can change your answer at any time in <em>Settings → Ads &amp; data</em>. On iPhone the game asks once for permission to track (App Tracking Transparency); you can change it in iOS <em>Settings → Privacy &amp; Security → Tracking</em>. On Android you can reset or delete your Advertising ID in <em>Settings → Google → Ads</em>.</p>

<h2 id="firebase">4. Game statistics and crash reports: Google Firebase</h2>
<p>We use <strong>Google Analytics for Firebase</strong>, <strong>Firebase Crashlytics</strong> and <strong>Firebase Remote Config</strong>. Google runs them on our behalf, as our processor, and keeps a copy of the statistics for our reports in <strong>Google BigQuery</strong>. We use them to see which levels are too hard or too easy, to fix crashes and slow starts, and to change game settings without an update.</p>
<p><strong>What is sent:</strong> events about the game (levels started, won, left or skipped, moves and time, hints, reward videos and the ad revenue AdMob reports for them, the purchase, windows, tips and reminders, <em>Friends</em> actions without nicknames); start-up and loading times and errors; a random app identifier created by Firebase; device model, graphics chip, operating system, app version, language, country and time zone; after a crash, a crash report. Statistics never contain your name, email, nickname or advertising identifiers (collection of the Advertising ID, IDFA and IDFV is switched off for them).</p>
<p><strong>When:</strong> nothing is sent to Firebase before the consent step is over. In the EEA, the UK and Switzerland, statistics and crash reports are on only if you agree in the consent form; elsewhere they are on by default, based on our legitimate interest. Everywhere, <em>Settings → Statistics</em> switches them off, and this choice comes first. <em>Reset my statistics</em> next to it erases what is still waiting on your phone, and new statistics are no longer tied to the old ones.</p>

<h2 id="purchases">5. The purchase</h2>
<p>The optional “Full version, no ads” purchase (“Collector’s Edition” from version 1.0.20) is processed entirely by Apple or Google. We never see your name or payment details; the game only learns from the store that you own it.</p>

<h2 id="website">6. Reminders, our website and what we do not do</h2>
<p><strong>Reminders</strong> are set by the game on your phone, only if you allow them; no push token is created. When the game starts or you return to it, it asks <strong>our website</strong> for the current date and time and whether a new version is out; with reminders on, your phone may also check for a new version about once a day. These requests contain no game data and no identifiers, but, like any website visit, they show your IP address to our hosting providers.</p>
<p><strong>This website</strong> has no cookies, no analytics and no third-party fonts or scripts. It is hosted on GitHub Pages (GitHub, Inc.) and delivered through Cloudflare, which may keep your IP address and technical request data in server logs for delivery and security (<a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement" rel="noopener">GitHub Privacy Statement</a>, <a href="https://www.cloudflare.com/privacypolicy/" rel="noopener">Cloudflare Privacy Policy</a>).</p>
<p><strong>We do not</strong> track you across other companies’ apps or websites, access your contacts, photos, camera, microphone or precise location, or sell your personal data.</p>

<h2 id="friends">7. Friends</h2>
<p><em>Friends</em> stays off until you create a profile with a nickname you make up yourself. Friends are added by invitation, so send it only to the person you want to invite. The game reads the clipboard only when you tap the paste button.</p>
<p><strong>What your friends see and the server stores:</strong> your nickname and hero (in the Firefly outfit if you own the full version), completed levels, stars, stickers (including missing ones, so friends can gift them), the date of your last win, and the gifts and pranks you send. This is <strong>end-to-end encrypted</strong> and stored on Google servers in the EU: only your friends can read it, not we and not Google.</p>
<p><strong>Technical data.</strong> To run <em>Friends</em> and keep it safe, Google, as our processor, also handles your IP address, a random technical identifier with no name or email attached, and app and device information, including in the USA; on iPhone, Apple receives part of it. It is not used for ads or statistics.</p>
<p><strong>How long.</strong> Your encrypted records are deleted no later than 30 days after you last opened the game. The random technical identifier stays at Google until you tap <em>Delete my profile</em>, even if you only delete the app; nothing else is attached to it then. A friend’s phone keeps what it received until they remove you, and from version 1.0.21 no longer than 30 days without news from you.</p>
<p><em>Delete my profile</em> (in <em>Friends</em>, or first in <em>Settings → Delete my data</em>) deletes your data on the server, the technical identifier, and your profile on your phone and in your cloud copy; Google clears its backup copies later, on its own schedule. <em>Report nickname</em> opens an email to us.</p>

<h2 id="children">8. Children</h2>
<p>Koselig is a general-audience game for players aged 16 and over; it is not meant for children under 16, and its ads are not set up as child-directed. We do not knowingly collect data from children under 16. If you believe a child has given us personal data, write to us and we will delete it.</p>

<h2 id="legal">9. Legal bases</h2>
<ul>
<li><strong>Consent</strong> (Art. 6(1)(a) GDPR) — personalised ads and storing or reading information on your device for ads where the law requires consent; in the EEA, the UK and Switzerland also statistics, crash reports and Remote Config.</li>
<li><strong>Contract</strong> (Art. 6(1)(b)) — delivering and restoring the purchase; running <em>Friends</em>, which you turn on yourself.</li>
<li><strong>Legitimate interests</strong> (Art. 6(1)(f)) — non-personalised ads that pay for the game, ad measurement and fraud prevention; outside the EEA, the UK and Switzerland, statistics, crash reports and Remote Config to fix and improve the game; keeping <em>Friends</em> safe and handling nickname reports; delivering our website and the game’s requests to it; answering your emails.</li>
</ul>
<p>You never have to give us data: if you refuse consent or switch off Statistics, the game works the same; only <em>Friends</em> cannot work without its data.</p>

<h2 id="transfers">10. Who receives data, and transfers outside the EEA</h2>
<p>Data goes only to the providers named here: Google, Apple, GitHub, Cloudflare and, for ads, the partners listed in Google’s consent form. Their contracts with us and their own policies require them to protect your data at least as well as this policy describes. All data the game sends travels over encrypted connections.</p>
<p>These providers may process data in the <strong>USA</strong>. For Google LLC, GitHub, Inc. and Cloudflare, Inc. this relies on the EU–US Data Privacy Framework, with its UK Extension and the Swiss–US Data Privacy Framework (<a href="https://www.dataprivacyframework.gov/list" rel="noopener">dataprivacyframework.gov</a>); for Apple, on the EU standard contractual clauses. Write to us for a copy.</p>

<h2 id="retention">11. How long data is kept</h2>
<ul>
<li>On your phone — until you delete the app; in iCloud or Google Play Games — until you delete the copy.</li>
<li>Statistics and crash reports — while the version of the game they measure is supported and we compare it with newer versions; after that we delete them.</li>
<li><em>Friends</em> — as described in section 7.</li>
<li>Ad data — Google keeps it under its own policies.</li>
<li>Your emails — as long as we need them to answer you; if you ask, we delete them within 30 days.</li>
</ul>

<h2 id="rights">12. Your rights</h2>
<p>Under the GDPR you can ask us for access to your data, correction, deletion (Art. 17 GDPR), restriction of processing and a portable copy. You can withdraw consent at any time in <em>Settings → Ads &amp; data</em> or <em>Settings → Statistics</em>; this does not affect what was done before. Write to <a href="mailto:{EMAIL}">{EMAIL}</a>; we answer within one month.</p>
<p><strong>Right to object: where we rely on legitimate interests, you can object at any time. For statistics and crash reports, switching off Settings → Statistics is your objection and works at once; for anything else, write to us.</strong></p>
<p>Statistics and <em>Friends</em> data are not linked to your name, email, Apple ID or Google account, so we usually cannot find them from an email request (Art. 11 GDPR). That is why the game has its own tools: <em>Delete my profile</em>, <em>Reset my statistics</em> and the steps on the <a href="{R}koselig/delete-data/">data deletion page</a>. For ad data, use Google’s tools linked in section 2.</p>
<p>You can also complain to a supervisory authority: in Poland the <a href="https://uodo.gov.pl/" rel="noopener">President of the Personal Data Protection Office (UODO)</a>, or the authority in your country.</p>

<h2 id="changes">13. Changes and “Do Not Track”</h2>
<p>If the game starts doing something new with data, we will update this page and its date before the change reaches the app. Our website does not track visitors and the game is not a browser, so neither responds to “Do Not Track” signals; your choices are the consent form, the Statistics switch and your phone’s settings.</p>
""",
    # terms
    t_title="Terms of Use — Coffee Beans Studio",
    t_desc="Short and honest terms for Koselig and other games by Coffee Beans Studio.",
    t_h1="Terms of Use",
    t_sub="Koselig and other games by Coffee Beans Studio",
    terms_html="""
<p>These terms apply when you use <strong>Koselig</strong> or another game by <strong>Coffee Beans Studio</strong> (Dzmitry Kurtsikau, Poland). By playing, you agree to them. They are short on purpose.</p>

<h2>1. Playing the game</h2>
<p>We give you a personal, non-exclusive, non-transferable right to install and play our games on devices you own or control, for your own non-commercial use. Please do not copy, resell, reverse engineer or redistribute the game or its art, except where the law allows it.</p>

<h2>2. The stores</h2>
<p>You download our games from the Apple App Store or Google Play, and their terms apply too. For apps downloaded from the App Store, Apple’s <a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/" rel="noopener">Standard End User License Agreement</a> applies in addition to these terms. Apple and Google are not responsible for the game or for support.</p>

<h2>3. Ads and the “Full version, no ads” purchase</h2>
<p>Downloading Koselig costs nothing. It shows a short rewarded video only when you choose one: for a hint or the <em>Stuck?</em> check, to skip a level, for the gift of the day or to open the next level right away. Without the purchase, after the first levels one new level opens each day, or right away after a video. The ads are provided by Google AdMob; we do not control their content and are not responsible for third-party products advertised in them.</p>
<p>“Full version, no ads” (called “Collector’s Edition” from version 1.0.20 and “No ads” in earlier versions) is a one-time, non-consumable purchase. It opens all levels and the finale at once and lets hints, the <em>Stuck?</em> check and the gift of the day work without videos; the number of hints and checks per level stays the same. The price is shown by the store before you pay. Payment, refunds and cancellations are handled by Apple or Google under their policies. The purchase is tied to your Apple ID or Google account and can be restored after reinstalling (Settings → <em>Restore</em>).</p>

<h2>4. Your progress</h2>
<p>Progress is stored on your device and, on iPhone, also in your own iCloud account; on Android, also in Google Play Games if you are signed in. If you delete the app or lose the device, we cannot recover progress for you; it can come back from iCloud on iPhone or from Google Play Games on Android.</p>

<h2>5. Friends</h2>
<p><em>Friends</em> is optional and is not available in every country. Your nickname is shown to your friends, so choose one that does not insult, threaten or impersonate anyone; the game does not accept links, email addresses or long numbers in a nickname and filters out offensive words. Do not use nicknames, gifts or pranks to bully or harass anyone. Each friend’s card has <em>Block</em> (no more gifts or pranks between you), <em>Remove friend</em> and <em>Report nickname</em>, which opens an email to us with your report about that nickname. We may change or switch off <em>Friends</em>.</p>

<h2>6. Changes and availability</h2>
<p>We may update the game — add, change or remove levels and features — and may stop offering it. We will try to keep it working, but we cannot promise it will always be available or free of bugs.</p>

<h2>7. Liability</h2>
<p>The game is provided “as is”. To the extent the law allows, we are not liable for indirect damages or loss of data. Nothing in these terms limits liability that cannot be limited by law, or your rights as a consumer under the laws of your country.</p>

<h2>8. Law</h2>
<p>These terms are governed by the law of Poland. If you are a consumer, you also keep the protection of the mandatory laws of the country where you live.</p>

<h2>9. Contact</h2>
<p>Questions or complaints: <a href="mailto:{EMAIL}">{EMAIL}</a>. Our privacy practices are described in the <a href="{R}privacy/">Privacy Policy</a>.</p>
""",
    # support
    s_title="Support — Coffee Beans Studio",
    s_desc="Help with Koselig: restore the Full version, no ads purchase, start a level over, change the language, ad consent and deleting your data.",
    s_h1="Support",
    s_sub="We read every letter",
    s_mail_h="Write to us",
    s_mail_p="Tell us your phone model, the game version and what happened. A screenshot helps a lot.",
    s_faq_h="Questions",
    faq=[
        ('How do I restore the “Full version, no ads” purchase?', 'Tap ☰ in the top right corner to open Settings, then tap <em>Restore</em> next to <em>Full version, no ads</em> (<em>Collector’s Edition</em> from version 1.0.20). Use the same Apple ID or Google account you bought it with. The purchase is checked with the store every time the game starts, so it also comes back by itself after a reinstall once the store answers.'),
        ('How do I start a level over?', 'Open Settings and tap <em>Restart level</em>, then tap <em>Sure? Tap again</em> to confirm. This resets the current level. To erase everything — all progress and settings — delete the app.'),
        ('How do I change the language?', 'Settings → <em>Language</em>. Koselig speaks English, Español, Deutsch, Français, Italiano, Polski and Русский. <em>System</em> follows the language of your phone.'),
        ('When does the game show ads?', 'Only when you choose to watch a short video: for a hint or the <em>Stuck?</em> check, to skip a level, for the gift of the day or to open the next level right away. There are no banners and no pop-up ads. With <em>Full version, no ads</em> there are no videos at all.'),
        ('How do I change my ad consent?', 'In Settings, tap <em>Change</em> next to <em>Ads &amp; data</em> — Google’s consent form opens again. The item appears in regions where consent rules apply.'),
        ('Can I keep a position and come back to it?', 'Yes. Settings → <em>Saves</em> has three slots: <em>Save</em> stores the current position, <em>Load</em> brings it back.'),
        ('What is the Daily level?', 'When you have solved all 24 levels of the winter path, a little house lights up on the map. Inside, a new level waits every day on the big 8×8 tray. Its difficulty follows how you played the path, and it is never easier than the end of it. If you don’t solve it today, the same level waits for you tomorrow.'),
        ('How do I get the Forest table?', 'Open the <em>Daily gift</em> on three different days — they don’t have to be in a row. On the third day the box holds the <em>Forest</em> table, and your tray is already on it. With the <em>Full version, no ads</em>, the table is yours right away.'),
        ('How do I turn off the notification about a new version?', 'It comes only if you allowed reminders. To turn it off, open Settings (☰) in the game and switch off <em>Reminders</em> — this also turns off the game’s other reminders. Or turn off notifications for Koselig in your phone’s settings.'),
    ],
    s_del_h="Deleting your data",
    s_del_p="Koselig has no accounts. Progress is kept on your phone and in your own iCloud (iPhone) or Google Play Games (Android) account. To delete it, delete the app and the cloud copy; if you use <em>Friends</em>, first tap <em>Delete my profile</em> there. <em>Settings → Delete my data</em> in the game opens the <a href=\"{R}koselig/delete-data/\">data deletion page</a> with all the steps. <em>Statistics</em> in Settings switches statistics off, and <em>Reset my statistics</em> next to it erases what is still on your phone; statistics already sent are deleted as described in the <a href=\"{R}koselig/privacy/#retention\">privacy policy</a>.",
    # delete data
    d_title="Delete your data — Koselig",
    d_desc="How to delete data related to the Koselig game: the app on your phone, the iCloud and Google Play Games copies, Friends, statistics and crash reports, ad data.",
    d_h1="Delete your data",
    d_sub="Koselig by Coffee Beans Studio",
    delete_html="""
<p><strong>Koselig</strong> has no accounts, so there is no account to delete, and we do not keep your progress on our servers. Below is where each kind of data is kept and how to delete it. In the game, <em>Settings → Delete my data</em> opens this page.</p>

<h2>On your phone</h2>
<p>Progress, saves, settings, the purchase status and your ad consent choice are stored on your phone. <strong>To delete all of it, delete the app</strong>:</p>
<ul>
<li><strong>iPhone:</strong> touch and hold the Koselig icon → <em>Remove App</em> → <em>Delete App</em>.</li>
<li><strong>Android:</strong> touch and hold the Koselig icon → <em>App info</em> → <em>Uninstall</em> (or <em>Storage → Clear storage</em> to keep the app but erase its data).</li>
</ul>
<p>This does not cancel the “Full version, no ads” purchase: it belongs to your Apple ID or Google account and can be restored.</p>
<h2>iCloud copy (iPhone)</h2>
<p>On iPhone the game copies your progress to your own iCloud. Deleting the app does not delete this copy, and we cannot delete it for you. To stop the copying, turn off Koselig in <em>Settings → [your name] → iCloud → See All</em>. You can manage your Apple ID data and ask Apple to delete it at <a href="https://privacy.apple.com/" rel="noopener">privacy.apple.com</a>.</p>
<h2>Google Play Games copy (Android)</h2>
<p>If you are signed in to Google Play Games, your progress is also copied to Saved Games in your Google account. We cannot delete it for you. You can:</p>
<ul>
<li>delete Koselig’s data in your Play Games profile: <a href="https://play.google.com/games/profile" rel="noopener">play.google.com/games/profile</a>;</li>
<li>manage your data in your <a href="https://myaccount.google.com" rel="noopener">Google Account</a>;</li>
<li>stop the copying: sign out of Google Play Games on your phone, or do not sign in.</li>
</ul>
<p>If Koselig is still installed on this or another device with the same Apple ID or Google account, that device copies its progress to the cloud again: delete the app there too, or stop the copying on it.</p>
<h2 id="friends">Friends</h2>
<p>Tap <em>Delete my profile</em> in <em>Friends</em> (if you have a profile, <em>Settings → Delete my data</em> offers it first). It deletes at once your <em>Friends</em> data on the server, the technical data created for <em>Friends</em>, your profile and friend list on your phone, and your friends in the cloud copy, so your other device forgets them too. Google removes the data from its backup copies later, on its own schedule. Your game progress stays, including stickers from friends. If you are offline, the deletion finishes the next time you open the game with an internet connection.</p>
<p><strong>Tap Delete my profile before you delete the game.</strong> If you have already deleted it, you do not need to reinstall it: your encrypted <em>Friends</em> records are deleted no later than 30 days after you last opened the game. Only a random technical identifier with nothing else attached stays at Google. We cannot find it from your email, because it is not linked to your email, Apple ID or Google account (Article 11 GDPR).</p>
<p>To remove one person, use <em>Remove friend</em>. What their phone has already received stays there until they remove you, and from version 1.0.21 no longer than 30 days without news from you. We have no access to anyone else’s phone.</p>
<h2>Statistics and crash reports</h2>
<p>Statistics and crash reports (Google Firebase: Analytics and Crashlytics) are not linked to your name or email. To stop them, switch off <em>Statistics</em> in the game’s settings (or refuse in the consent form, where it is shown). <em>Reset my statistics</em> next to it erases the statistics and unsent crash reports on your phone, and new statistics are no longer tied to the old ones. Statistics already sent are deleted as described in the <a href="{R}koselig/privacy/#retention">privacy policy</a>.</p>
<p>You can also write to <a href="mailto:{EMAIL}?subject=Delete%20my%20data">{EMAIL}</a>; we answer within one month. Since statistics are not linked to you, we usually cannot tell which data is yours (Article 11 GDPR); if so, we will tell you.</p>
<h2>Ad data</h2>
<p>Ads in Koselig come from Google AdMob, and ad data is controlled by Google. You can change your consent in the game (<em>Settings → Ads &amp; data</em>), reset or delete your Android Advertising ID (<em>Settings → Google → Ads</em>), and manage your data in <a href="https://myadcenter.google.com/" rel="noopener">My Ad Center</a> and <a href="https://myaccount.google.com/data-and-privacy" rel="noopener">Google Data &amp; privacy</a>.</p>
<h2>Emails to us</h2>
<p>To have your messages deleted, write to <a href="mailto:{EMAIL}?subject=Delete%20my%20data">{EMAIL}</a> from the same address. We will delete them within 30 days and confirm.</p>
<p>More details: <a href="{R}koselig/privacy/">Privacy Policy</a>.</p>
""",
    nf_title="Page not found — Coffee Beans Studio",
    nf_h1="This page blew out like a candle",
    nf_p="The address may be wrong or the page has moved.",
    nf_cta="Back to the studio",
)

# ─────────────────────────────── РУССКИЙ ───────────────────────────────
L["ru"] = dict(
    name="Русский", short="RU", date="26 декабря 2026",
    nav_koselig="Koselig", nav_support="Поддержка", skip="К содержанию", lang_label="Язык",
    foot_legal="Конфиденциальность", foot_terms="Условия", foot_support="Поддержка", foot_delete="Удаление данных",
    home_title="Coffee Beans Studio — независимые мобильные игры",
    home_desc='Coffee Beans Studio — маленькая независимая студия. Koselig, уютная головоломка с деревянным лотком, уже в App Store и Google Play. Следующая — BUGS: Arcade Salon, космический ретро-шутер в стиле старого кинескопа.',
    hero_eyebrow="Coffee Beans Studio",
    hero_h1="Маленькие игры,<br>сделанные с любовью",
    hero_p='Мы — Coffee Beans Studio. Наша первая игра, Koselig, уже в App Store и Google Play; вторая, BUGS, на подходе.',
    hero_cta="Знакомься: Koselig",
    hero_cta_bugs="Знакомься: BUGS",
    ch1_h="Завариваем не спеша",
    ch1_p="Coffee Beans Studio — маленькая независимая студия. Нам важны правила, понятные за минуту, и честный дизайн. Koselig — спокойная головоломка из дерева, льна и света свечи; BUGS — яркий аркадный шутер, нарисованный светящимися символами.",
    ch2_h="Koselig",
    ch2_sub="Деревянный лоток-головоломка",
    ch2_p="Уложи все фигуры в деревянный лоток. Зимняя тропа из 24 уровней ведёт от маленьких лотков 4×4 к 8×8, а мальчик несёт домой ёлку: за каждый пройденный уровень на ней появляется новая игрушка.",
    ch2_cta="Об игре",
    hb_sub="Ретро-космический шутер на экране ЭЛТ",  # блок BUGS на главной (игра на английском; страница /bugs/ — только английская)
    hb_p="Два космических шутера в одном светящемся терминале: 300 волн и 100 боссов, нарисованных символами ASCII.",
    hb_note="iPhone и iPad · на английском",
    # главная 02.12.2026: Koselig вышел (App Store 1.0.14), список и «Новое» — из карточки App Store 1.0.14
    hk_feats=[
        'До трёх звёзд за каждый лоток',
        'Подсказки — только когда просишь: проверить лоток, поправить раскладку или поставить одну фигуру',
        'Семь лотков, четыре стола, пять материалов фигур',
        'Без баннеров и всплывающей рекламы',
    ],
    hk_store_alt="Загрузите в App Store",
    gp_store_alt='Скачать из Google Play',
    hk_store_note='iPhone, iPad и Android',
    hn_h="Новое в Koselig",
    hn_p='После 24-го уровня на карте засветится домик: в нём каждый день ждёт новый <em>«Уровень дня»</em>. Четвёртый стол — <em>«Лес»</em>: вечером на нём горит костёр, ночью светит луна. Новая подсказка — <em>«Пазл»</em>: кусочки картинки на фигурах подскажут, куда какая ложится. А уровни 1–19 теперь открыты сразу.',
    word_q="koselig",
    word_def="<em>норв.</em> — уютный, тёплый, душевный. Чувство свечи, пледа и хорошей компании.",
    end_h="Напиши нам",
    end_p="Вопрос, идея или ошибка в одной из наших игр? Мы читаем каждое письмо.",
    k_title='Koselig — уютная деревянная головоломка для iPhone, iPad и Android',
    k_desc='Koselig — спокойная головоломка с деревянным лотком: 24 уровня на зимней тропе, до трёх звёзд за каждый лоток, подсказки — только когда просишь, а после тропы — новый «Уровень дня» каждый день. В App Store и Google Play.',
    k_eyebrow="Игра Coffee Beans Studio",
    k_h1="Koselig",
    k_lead="Уютная деревянная головоломка. Уложи все фигуры в лоток и помоги мальчику донести ёлку домой.",
    k_about_h="Головоломка без спешки",
    k_about_p=[
        'Koselig — тихая деревянная головоломка, которая будто лежит на столе перед тобой. Тяни фигуру пальцем, касанием поворачивай, двойным касанием переворачивай — и заполни каждую клетку лотка. Победа — любой заполненный лоток, а в некоторых лотках спрятано идеальное решение, где фигуры одного цвета нигде не касаются друг друга.',
        'Зимняя тропа с фонарями — это 24 уровня, от маленьких лотков 4×4 до 8×8. Каждая глава сначала учит одному приёму на маленьком лотке, а потом даёт уровень, где его нужно применить самостоятельно. Мальчик несёт по тропе домой ёлку, и за каждый пройденный уровень на ней появляется новая игрушка.',
        'Игра никогда сама не показывает решение. Когда кажется, что выхода нет, нажми <em>«Застрял?»</em> — подсказки открываются по очереди, от лёгкой к сильной: <em>«Можно ли собрать?»</em> только скажет, сходится ли ещё твоя позиция, <em>«Поправить»</em> превратит почти верную раскладку в такую, которую можно закончить, а <em>«Следующий ход»</em> поставит на место одну фигуру. С 7-го уровня есть и <em>«Пазл»</em>: кусочки картинки на фигурах подскажут, куда какая ложится. С 8-го уровня уровень можно пропустить и вернуться за его игрушкой позже.',
    ],
    k_feat_h="Что внутри",
    k_feats=[
        ('В своём темпе', 'Уровни 1–19 открыты сразу. Уровни 20–24 — <em>«Финальная глава»</em>: новый уровень каждый день или следующий сразу — за короткий ролик. <em>«Полная версия без рекламы»</em> сразу открывает все уровни и финал.'),
        ('Зимняя тропа', '24 уровня, от лотков 4×4 до 8×8. В конце ёлка ждёт у камина — с игрушками, собранными по пути.'),
        ('Уровень дня', 'Прошёл все 24? На карте засветится домик: в нём каждый день новый уровень на большом лотке 8×8. Сложность — по тому, как ты шёл по тропе, и не ниже, чем в её конце. Не собрал сегодня — завтра будет тот же.'),
        ('Звёзды', 'До трёх звёзд за каждый лоток. Проверка «Можно ли собрать?» звезду не отнимает никогда, подсказки посильнее отнимают одну.'),
        ('Подарок дня', 'Каждый день на карте ждёт коробка. Под <em>«i»</em> видны все призы и их шансы. Две попытки в день, каждая — за короткий ролик, а с покупкой <em>«Полная версия без рекламы»</em> — без роликов. Внутри: игрушка на ёлку, волшебная фигура, правило уровня, поиск ошибки, <em>«Пазл на уровень»</em>, оберег звезды или редкая наклейка <em>«Золотой клевер»</em>. Напоминание — только с твоего разрешения.'),
        ('Наклейки и альбом', 'Новую наклейку на победе покажет <em>«Та-дам!»</em>. <em>«Альбом»</em> на карте — книга на 28 наклеек, и у каждой написано, как её получить.'),
        ('Четыре стола', 'Дуб, лён и орех — у каждого своя тихая жизнь: горит свеча, пар над чаем, лаванда на ветру. И <em>«Лес»</em>: вечером на нём горит костёр, ночью светит луна. Его принесёт третий <em>«Подарок дня»</em> — дни не обязательно подряд, а с покупкой <em>«Полная версия без рекламы»</em> он твой сразу.'),
        ('Лотки и фигуры', 'Лотки из сосны, ореха, камня, стали, латуни, оливы и вишни. Фигуры — краска, дерево, камень, металл и терраццо, и у каждого материала свой стук.'),
        ('Кот', 'Если долго не трогать экран, кошачья лапа может утащить фигуру со стола. Фигура всегда возвращается, а кота можно выключить в Настройках.'),
        ('Сохранения', 'Три ячейки, чтобы сохранить раскладку и вернуться к ней позже.'),
        ('Семь языков', 'Русский, English, Español, Deutsch, Français, Italiano и Polski.'),
    ],
    k_ads_h="Честно о рекламе",
    k_ads_p="Ни баннеров, ни всплывающей рекламы. Короткий ролик идёт, только когда ты сам его выбираешь: за подсказку или проверку <em>«Застрял?»</em>, за пропуск уровня, за подарок дня или чтобы сразу открыть следующий уровень. Одна необязательная покупка, <em>«Полная версия без рекламы»</em>, сразу открывает все уровни и финал и убирает ролики.",
    k_shots_h="Кадры из игры",
    k_shot_alts=[
        "Зимняя карта: мальчик несёт ёлку по заснеженной тропе с фонарями",
        "Ореховый лоток на льняном столе, рядом крашеная фигура",
        "Каменный лоток на ореховом столе, фигуры из дерева",
        "Лоток из оливы на дубовом столе, фигуры из камня",
        "Латунный лоток на льняном столе, фигуры из металла",
        "Стальной лоток на ореховом столе, фигуры из терраццо",
    ],
    k_platforms='iPhone, iPad и Android · русский, English, Español, Deutsch, Français, Italiano, Polski',
    k_links_h="Полезно знать",
    legal_updated="Обновлено",
    p_title="Политика конфиденциальности — Koselig",
    p_desc="Как игра Koselig и сайт coffeebeansstudio.eu обращаются с данными: без аккаунтов, прогресс на устройстве, Google AdMob для роликов по желанию, покупки через Apple и Google.",
    p_h1="Политика конфиденциальности",
    p_sub="Koselig и coffeebeansstudio.eu",
    # ИМЯ ПОКУПКИ: решено владельцем 23.12 — «Коллекционное издание» с 1.0.20. Пока в магазинах живёт 1.0.19, главным стоит
    # прежнее имя, а новое названо в §5, условиях §3 и поддержке. Когда 1.0.20 выйдет в обоих магазинах — поменять местами всюду.
    privacy_html="""
<p class="note">Юридически обязывающая версия — <a href="{R}koselig/privacy/">английская</a>. Это её точный перевод для удобства.</p>
<p>Здесь написано, что происходит с вашими данными, когда вы играете в <strong>Koselig</strong> на iPhone или Android и когда заходите на <strong>coffeebeansstudio.eu</strong>.</p>

<h2 id="who">Кто мы</h2>
<p>Koselig выпускает <strong>Coffee Beans Studio</strong>. За ваши персональные данные отвечает (по GDPR — контролёр) <strong>Dzmitry Kurtsikau</strong>, частное лицо в Польше («мы»). Почтовый адрес: {ADDRESS}. С любым вопросом о данных пишите на <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>

<h2 id="short">Коротко</h2>
<ul>
<li><strong>Аккаунтов Koselig нет</strong>; мы не спрашиваем ни имени, ни почты, ни телефона.</li>
<li>Реклама — только <strong>ролики, которые вы сами решили посмотреть</strong> (Google AdMob).</li>
<li>Статистику и отчёты о сбоях (Google Firebase) выключает <em>Настройки → Статистика</em>.</li>
<li><strong>«Друзья»</strong> — по желанию, со сквозным шифрованием и хранением в ЕС. Мы не продаём ваши данные.</li>
</ul>

<h2 id="device">1. Телефон и облачная копия</h2>
<p>Игра хранит на телефоне прогресс, настройки, отметку о покупке и ваш ответ в окне согласия на рекламу; если вы пользуетесь «Друзьями» — ещё профиль, список друзей и то, что друзья прислали последним. Удалите приложение — исчезнет и всё это.</p>
<p>Чтобы можно было продолжить на другом устройстве, игра копирует эти данные (кроме ответа по рекламе) в ваш собственный аккаунт: на iPhone — в <strong>iCloud</strong> (Game Center Koselig не использует), на Android — в <strong>Google Play Games</strong>, если вы вошли туда, когда игра предложила; тогда Google получает и ваш профиль Play Games (игровое имя и аватар). Apple и Google хранят эту копию по своим правилам конфиденциальности, прочитать её мы не можем.</p>

<h2 id="ads">2. Реклама: Google AdMob</h2>
<p>В Koselig есть только ролики за награду, которые вы сами решили посмотреть, их показывает <strong>Google AdMob</strong>; других рекламных сетей и медиации нет. (В версиях для Android до 1.0.16 включительно были ещё SDK Meta Audience Network и AppLovin: при запуске они могли связываться со своими серверами. После обновления игры их нет.)</p>
<p>После окна согласия игра запускает рекламный SDK Google и заранее загружает один ролик, поэтому Google может получать данные, даже если вы рекламу не смотрите: рекламный идентификатор Android (на iPhone — IDFA, и только если вы разрешили отслеживание), другие идентификаторы устройства, IP-адрес (по нему видно, где вы примерно находитесь), сведения об устройстве и приложении и то, как вы обращаетесь с рекламой. Google как самостоятельный контролёр и рекламные партнёры из списка в форме согласия Google используют эти данные, чтобы показывать и измерять рекламу и бороться с мошенничеством, а подбирать рекламу под вас — только с вашего согласия там, где оно требуется. Google и его партнёры могут со временем собирать сведения о том, что вы делаете в других приложениях и на других сайтах. На Android Google может пользоваться и рекламными функциями Privacy Sandbox — их можно выключить в настройках конфиденциальности рекламы на телефоне. Подробнее: <a href="https://policies.google.com/technologies/partner-sites" rel="noopener">как Google использует данные из приложений, где работают его сервисы</a> и <a href="https://policies.google.com/privacy" rel="noopener">политика конфиденциальности Google</a>.</p>

<h2 id="consent">3. Ваш выбор</h2>
<p>В ЕЭЗ, Великобритании и Швейцарии форма согласия Google (User Messaging Platform) появляется раньше любой рекламы и статистики; поменять ответ можно когда угодно: <em>Настройки → Реклама и данные</em>. На iPhone игра один раз спрашивает разрешение на отслеживание (App Tracking Transparency); изменить его можно в iOS: <em>Настройки → Конфиденциальность и безопасность → Отслеживание</em>. На Android рекламный идентификатор можно сбросить или удалить: <em>Настройки → Google → Реклама</em>.</p>

<h2 id="firebase">4. Статистика и отчёты о сбоях: Google Firebase</h2>
<p>Мы пользуемся <strong>Google Analytics for Firebase</strong>, <strong>Firebase Crashlytics</strong> и <strong>Firebase Remote Config</strong>. Google обрабатывает эти данные по нашему поручению (как обработчик) и хранит копию статистики для наших отчётов в <strong>Google BigQuery</strong>. Нам это нужно, чтобы видеть, какие уровни слишком трудные или слишком лёгкие, чинить сбои и медленный запуск и менять настройки игры без обновления.</p>
<p><strong>Что отправляется:</strong> события в игре (начатые, пройденные, брошенные и пропущенные уровни, ходы и время, подсказки, ролики за награду и доход, который AdMob за них сообщает, покупка, окна, советы и напоминания, действия в «Друзьях» без никнеймов); время запуска и загрузки и ошибки; случайный идентификатор приложения, который создаёт Firebase; модель телефона, графический чип, система, версия игры, язык, страна и часовой пояс; после сбоя — отчёт о сбое. Вашего имени, почты, никнейма и рекламных идентификаторов в статистике нет (сбор рекламного идентификатора Android, IDFA и IDFV для неё выключен).</p>
<p><strong>Когда:</strong> пока окно согласия не пройдено, в Firebase ничего не уходит. В ЕЭЗ, Великобритании и Швейцарии статистика и отчёты о сбоях включаются, только если вы согласились в форме; в остальных странах они включены по умолчанию — на основании нашего законного интереса. Везде их выключает <em>Настройки → Статистика</em>, и этот выбор главнее формы. <em>Сбросить мою статистику</em> рядом стирает то, что ещё ждёт отправки на телефоне, и новая статистика уже не связана со старой.</p>

<h2 id="purchases">5. Покупка</h2>
<p>Необязательную покупку «Полная версия без рекламы» (с версии 1.0.20 — «Коллекционное издание») целиком проводят Apple или Google. Вашего имени и платёжных данных мы не видим; игра только узнаёт от магазина, что покупка у вас есть.</p>

<h2 id="website">6. Напоминания, наш сайт и чего мы не делаем</h2>
<p><strong>Напоминания</strong> игра ставит сама у вас на телефоне и только с вашего разрешения; push-токен не создаётся. При запуске и когда вы возвращаетесь в игру, она спрашивает у <strong>нашего сайта</strong> текущие дату и время и не вышла ли новая версия; если напоминания включены, телефон может проверять новую версию и примерно раз в день. В этих запросах нет ни игровых данных, ни идентификаторов, но, как при любом заходе на сайт, ваш IP-адрес видят компании, на которых работает сайт.</p>
<p><strong>На этом сайте</strong> нет cookie, аналитики, сторонних шрифтов и скриптов. Он размещён на GitHub Pages (GitHub, Inc.), а до вас доходит через Cloudflare; они могут хранить ваш IP-адрес и технические данные запросов в журналах серверов — для доставки и безопасности (<a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement" rel="noopener">заявление GitHub о конфиденциальности</a>, <a href="https://www.cloudflare.com/privacypolicy/" rel="noopener">политика Cloudflare</a>).</p>
<p><strong>Чего мы не делаем:</strong> не следим за вами в чужих приложениях и на чужих сайтах, не трогаем контакты, фото, камеру, микрофон и точное местоположение и не продаём ваши персональные данные.</p>

<h2 id="friends">7. Друзья</h2>
<p>«Друзья» выключены, пока вы сами не создадите профиль с никнеймом, который придумаете. Друзей добавляют по приглашению — отправляйте его только тому, кого зовёте. Буфер обмена игра читает, только когда вы нажимаете кнопку вставки.</p>
<p><strong>Что видят друзья и что хранится на сервере:</strong> никнейм и герой (в наряде «Светлячок», если у вас полная версия), пройденные уровни, звёзды, наклейки (и каких не хватает — чтобы друзья могли их подарить), дата последней победы, подарки и шалости, которые вы отправляете. Всё это защищено <strong>сквозным шифрованием</strong> и хранится на серверах Google в ЕС: прочитать это могут только ваши друзья — ни мы, ни Google.</p>
<p><strong>Технические данные.</strong> Чтобы «Друзья» работали и были защищены, Google по нашему поручению обрабатывает ещё ваш IP-адрес, случайный технический идентификатор, к которому не привязаны ни имя, ни почта, и сведения о приложении и устройстве — в том числе в США; на iPhone часть этих данных получает Apple. Для рекламы и статистики они не используются.</p>
<p><strong>Сколько хранится.</strong> Зашифрованные записи удаляются не позже чем через 30 дней после того, как вы последний раз открывали игру. Случайный технический идентификатор остаётся у Google, пока вы не нажмёте <em>Удалить мой профиль</em>, — даже если вы просто удалили игру; ничего другого к нему тогда уже не привязано. Телефон друга хранит то, что получил, пока друг вас не удалит, а с версии 1.0.21 — не дольше 30 дней без вестей от вас.</p>
<p><em>Удалить мой профиль</em> (в «Друзьях» или сначала в <em>Настройки → Удалить мои данные</em>) стирает ваши данные на сервере, технический идентификатор, профиль на телефоне и в облачной копии; из своих резервных копий Google убирает их позже, по своему графику. <em>Пожаловаться на никнейм</em> открывает письмо нам.</p>

<h2 id="children">8. Дети</h2>
<p>Koselig — игра для широкой аудитории от 16 лет; она не предназначена для детей младше 16, а реклама в ней не настроена как детская. Мы сознательно не собираем данные детей младше 16 лет. Если вы думаете, что ребёнок передал нам свои данные, напишите нам — мы их удалим.</p>

<h2 id="legal">9. Правовые основания</h2>
<ul>
<li><strong>Согласие</strong> (ст. 6(1)(a) GDPR) — реклама, подобранная под вас, а также запись и чтение данных на устройстве для рекламы там, где закон требует согласия; в ЕЭЗ, Великобритании и Швейцарии — ещё статистика, отчёты о сбоях и Remote Config.</li>
<li><strong>Договор</strong> (ст. 6(1)(b)) — выдать и восстановить покупку; работа «Друзей», которых вы включаете сами.</li>
<li><strong>Законный интерес</strong> (ст. 6(1)(f)) — обычная реклама, на которую живёт игра, измерение рекламы и защита от мошенничества; за пределами ЕЭЗ, Великобритании и Швейцарии — статистика, отчёты о сбоях и Remote Config, чтобы чинить и улучшать игру; безопасность «Друзей» и разбор жалоб на никнеймы; работа нашего сайта и запросов игры к нему; ответы на ваши письма.</li>
</ul>
<p>Давать нам данные вы не обязаны: откажетесь от согласия или выключите статистику — игра будет работать так же; только «Друзья» без своих данных работать не могут.</p>

<h2 id="transfers">10. Кто получает данные и передача за пределы ЕЭЗ</h2>
<p>Данные получают только компании, названные здесь: Google, Apple, GitHub, Cloudflare, а для рекламы — ещё партнёры из списка в форме согласия Google. Договоры с нами и их собственные правила обязывают их защищать ваши данные не хуже, чем описано в этой политике. Всё, что отправляет игра, идёт по зашифрованным соединениям.</p>
<p>Эти компании могут обрабатывать данные в <strong>США</strong>. Для Google LLC, GitHub, Inc. и Cloudflare, Inc. передача основана на EU–US Data Privacy Framework вместе с его расширением для Великобритании и Swiss–US Data Privacy Framework для Швейцарии (<a href="https://www.dataprivacyframework.gov/list" rel="noopener">dataprivacyframework.gov</a>); для Apple — на стандартных договорных условиях ЕС. Напишите нам, и мы пришлём копию.</p>

<h2 id="retention">11. Сколько хранятся данные</h2>
<ul>
<li>На телефоне — пока вы не удалите приложение; в iCloud и Google Play Games — пока вы не удалите копию.</li>
<li>Статистика и отчёты о сбоях — пока версия игры, которую они описывают, поддерживается и мы сравниваем её с новыми; потом мы их удаляем.</li>
<li>«Друзья» — как написано в разделе 7.</li>
<li>Рекламные данные — Google хранит их по своим правилам.</li>
<li>Ваши письма — пока они нужны, чтобы вам ответить; по вашей просьбе удалим их в течение 30 дней.</li>
</ul>

<h2 id="rights">12. Ваши права</h2>
<p>По GDPR вы можете попросить у нас доступ к своим данным, исправление, удаление (ст. 17 GDPR), ограничение обработки и копию в переносимом виде. Согласие можно отозвать в любой момент: <em>Настройки → Реклама и данные</em> или <em>Настройки → Статистика</em>; то, что было сделано до отзыва, остаётся законным. Пишите на <a href="mailto:{EMAIL}">{EMAIL}</a>; мы отвечаем в течение месяца.</p>
<p><strong>Право возразить: там, где мы опираемся на законный интерес, вы можете возразить в любой момент. Для статистики и отчётов о сбоях достаточно выключить Настройки → Статистика — это и есть возражение, и действует оно сразу; в остальных случаях напишите нам.</strong></p>
<p>Статистика и данные «Друзей» не связаны ни с вашим именем, ни с почтой, ни с Apple ID или аккаунтом Google, поэтому по письму мы, как правило, не можем их найти (ст. 11 GDPR). Для этого в игре есть свои кнопки — <em>Удалить мой профиль</em> и <em>Сбросить мою статистику</em>, а все шаги собраны на <a href="{R}ru/koselig/delete-data/">странице об удалении данных</a>. Рекламными данными управляют инструменты Google по ссылкам в разделе 2.</p>
<p>Вы также вправе подать жалобу в надзорный орган: в Польше это <a href="https://uodo.gov.pl/" rel="noopener">Председатель Управления по защите персональных данных (UODO)</a>, или в орган своей страны.</p>

<h2 id="changes">13. Изменения и «Do Not Track»</h2>
<p>Если игра начнёт делать с данными что-то новое, мы обновим эту страницу и её дату раньше, чем изменение попадёт в приложение. Наш сайт за посетителями не следит, а игра — не браузер, поэтому на сигнал «Do Not Track» ни сайт, ни игра не реагируют; ваш выбор — форма согласия, переключатель «Статистика» и настройки телефона.</p>
""",
    t_title="Условия использования — Coffee Beans Studio",
    t_desc="Короткие и честные условия для Koselig и других игр Coffee Beans Studio.",
    t_h1="Условия использования",
    t_sub="Koselig и другие игры Coffee Beans Studio",
    terms_html="""
<p class="note">Юридически обязывающая версия — <a href="{R}terms/">английская</a>. Это перевод для удобства.</p>
<p>Эти условия действуют, когда вы пользуетесь <strong>Koselig</strong> или другой игрой <strong>Coffee Beans Studio</strong> (Dzmitry Kurtsikau, Польша). Играя, вы с ними соглашаетесь. Они короткие нарочно.</p>
<h2>1. Игра</h2>
<p>Мы даём вам личное, неисключительное и непередаваемое право устанавливать наши игры на свои устройства и играть в них для некоммерческих целей. Пожалуйста, не копируйте, не перепродавайте, не декомпилируйте и не распространяйте игру и её графику, кроме случаев, разрешённых законом.</p>
<h2>2. Магазины</h2>
<p>Игры скачиваются из Apple App Store или Google Play, и их условия тоже действуют. Для приложений из App Store дополнительно действует <a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/" rel="noopener">стандартное лицензионное соглашение Apple</a>. Apple и Google не отвечают за игру и её поддержку.</p>
<h2>3. Реклама и покупка «Полная версия без рекламы»</h2>
<p>Скачать Koselig можно без оплаты. Короткий ролик за награду игра показывает только по вашему выбору: за подсказку или проверку «Застрял?», за пропуск уровня, за подарок дня или чтобы сразу открыть следующий уровень. Без покупки после первых уровней каждый день открывается один новый уровень, а за ролик — сразу. Рекламу показывает Google AdMob; мы не управляем её содержанием и не отвечаем за рекламируемые товары третьих лиц.</p>
<p>«Полная версия без рекламы» (с версии 1.0.20 — «Коллекционное издание», в прежних версиях — «Без рекламы») — разовая покупка, которая не расходуется. Она сразу открывает все уровни и финал, а подсказки, проверка «Застрял?» и подарок дня работают с ней без роликов; число подсказок и проверок на уровне не меняется. Цену показывает магазин до оплаты. Оплату, возвраты и отмены проводят Apple или Google по своим правилам. Покупка привязана к вашему Apple ID или аккаунту Google и восстанавливается после переустановки (Настройки → <em>Восстановить</em>).</p>
<h2>4. Прогресс</h2>
<p>Прогресс хранится на вашем устройстве, а на iPhone ещё и в вашем собственном iCloud; на Android — ещё и в Google Play Games, если вы в него вошли. Если удалить приложение или потерять устройство, мы восстановить прогресс не сможем; он может вернуться из iCloud на iPhone или из Google Play Games на Android.</p>
<h2>5. «Друзья»</h2>
<p>«Друзья» — по желанию и доступны не во всех странах. Ваш никнейм видят ваши друзья, поэтому он не должен никого оскорблять, никому угрожать и выдавать вас за другого человека; ссылки, адреса почты и длинные числа игра в никнейме не принимает, а грубые слова отсеивает. Не используйте никнеймы, подарки и шалости, чтобы травить или обижать других. В карточке каждого друга есть <em>Заблокировать</em> (подарки и шалости между вами выключатся), <em>Удалить из друзей</em> и <em>Жалоба на никнейм</em> — она открывает письмо нам с жалобой на этот никнейм. Мы можем изменить функцию «Друзья» или отключить её.</p>

<h2>6. Изменения и доступность</h2>
<p>Мы можем обновлять игру — добавлять, менять и убирать уровни и функции — и можем прекратить её распространение. Мы стараемся, чтобы всё работало, но не обещаем, что игра всегда будет доступна и без ошибок.</p>
<h2>7. Ответственность</h2>
<p>Игра предоставляется «как есть». В пределах, разрешённых законом, мы не отвечаем за косвенный ущерб и потерю данных. Ничто здесь не ограничивает ответственность, которую нельзя ограничить по закону, и ваши права потребителя по законам вашей страны.</p>
<h2>8. Право</h2>
<p>Условия регулируются правом Польши. Если вы потребитель, за вами сохраняется защита обязательных норм страны, где вы живёте.</p>
<h2>9. Связь</h2>
<p>Вопросы и жалобы: <a href="mailto:{EMAIL}">{EMAIL}</a>. Как мы обращаемся с данными — в <a href="{R}ru/privacy/">политике конфиденциальности</a>.</p>
""",
    s_title="Поддержка — Coffee Beans Studio",
    s_desc="Помощь по Koselig: восстановить покупку «Полная версия без рекламы», начать уровень сначала, сменить язык, согласие на рекламу и удаление данных.",
    s_h1="Поддержка",
    s_sub="Мы читаем каждое письмо",
    s_mail_h="Напишите нам",
    s_mail_p="Укажите модель телефона, версию игры и что случилось. Скриншот очень помогает.",
    s_faq_h="Вопросы",
    faq=[
        ('Как восстановить покупку «Полная версия без рекламы»?', 'Нажмите ☰ в правом верхнем углу, чтобы открыть Настройки, затем — <em>«Восстановить»</em> рядом с <em>«Полная версия без рекламы»</em> (с версии 1.0.20 — <em>«Коллекционное издание»</em>). Нужен тот же Apple ID или аккаунт Google, с которого была покупка. Игра сверяется с магазином при каждом запуске, так что после переустановки покупка вернётся и сама, как только магазин ответит.'),
        ('Как начать уровень сначала?', 'В настройках нажмите <em>«Уровень заново»</em>, а для подтверждения — <em>«Точно? Нажмите ещё раз»</em>. Сбросится текущий уровень. Чтобы стереть всё — прогресс и настройки — удалите приложение.'),
        ('Как сменить язык?', 'Настройки → <em>«Язык»</em>. Koselig говорит по-русски, по-английски, по-испански, по-немецки, по-французски, по-итальянски и по-польски. <em>«Как в системе»</em> — язык телефона.'),
        ('Когда игра показывает рекламу?', 'Только когда вы сами выбираете короткий ролик: за подсказку или проверку <em>«Застрял?»</em>, за пропуск уровня, за подарок дня или чтобы сразу открыть следующий уровень. Баннеров и всплывающей рекламы нет. С покупкой <em>«Полная версия без рекламы»</em> роликов нет совсем.'),
        ('Как изменить согласие на рекламу?', 'В Настройках нажмите <em>«Изменить»</em> рядом с <em>«Реклама и данные»</em> — снова откроется форма согласия Google. Пункт виден там, где действуют правила о согласии.'),
        ('Можно сохранить позицию и вернуться к ней?', 'Да. В настройках, в разделе <em>«Позиции»</em>, три ячейки: <em>«Записать»</em> сохраняет текущую позицию, <em>«Открыть»</em> возвращает её.'),
        ('Что такое «Уровень дня»?', 'Когда все 24 уровня зимней тропы пройдены, на карте засветится домик. В нём каждый день ждёт новый уровень на большом лотке 8×8. Сложность — по тому, как вы шли по тропе, и не ниже, чем в её конце. Не собрали сегодня — завтра будет тот же уровень.'),
        ('Как получить стол «Лес»?', 'Откройте <em>«Подарок дня»</em> в три разных дня — не обязательно подряд. На третий день в коробке будет стол <em>«Лес»</em>, и ваш лоток сразу окажется на нём. С покупкой <em>«Полная версия без рекламы»</em> стол ваш сразу.'),
        ('Как выключить уведомление о новой версии?', 'Оно приходит, только если вы разрешили напоминания. Выключите переключатель <em>«Напоминания»</em> в настройках игры (☰) — вместе с ним выключатся и другие напоминания игры. Или выключите уведомления Koselig в настройках телефона.'),
    ],
    s_del_h="Удаление данных",
    s_del_p="В Koselig нет аккаунтов. Прогресс хранится на телефоне и в вашем собственном iCloud (iPhone) или Google Play Games (Android). Чтобы удалить его, удалите приложение и облачную копию; если вы пользуетесь «Друзьями», сначала нажмите там <em>Удалить мой профиль</em>. Пункт <em>Настройки → Удалить мои данные</em> в игре открывает <a href=\"{R}ru/koselig/delete-data/\">страницу об удалении данных</a> со всеми шагами. Статистику выключает пункт <em>Статистика</em> в настройках, а <em>Сбросить мою статистику</em> рядом стирает то, что ещё лежит на телефоне; уже отправленная удаляется так, как написано в <a href=\"{R}ru/koselig/privacy/#retention\">политике конфиденциальности</a>.",
    d_title="Удаление данных — Koselig",
    d_desc="Как удалить данные игры Koselig: приложение на телефоне, копии в iCloud и Google Play Games, «Друзья», статистика и отчёты о сбоях, рекламные данные.",
    d_h1="Удаление данных",
    d_sub="Koselig, Coffee Beans Studio",
    delete_html="""
<p>В <strong>Koselig</strong> нет аккаунтов, поэтому и удалять аккаунт не нужно, а прогресс на наших серверах мы не храним. Ниже — где лежит каждый вид данных и как его удалить. В игре эту страницу открывает пункт <em>Настройки → Удалить мои данные</em>.</p>

<h2>На телефоне</h2>
<p>Прогресс, сохранения, настройки, отметка о покупке и ваш ответ по рекламе хранятся на телефоне. <strong>Чтобы удалить всё это, удалите приложение</strong>:</p>
<ul>
<li><strong>iPhone:</strong> нажмите и удерживайте значок Koselig → <em>Удалить приложение</em> → <em>Удалить приложение</em>.</li>
<li><strong>Android:</strong> нажмите и удерживайте значок Koselig → <em>О приложении</em> → <em>Удалить</em> (или <em>Хранилище → Очистить хранилище</em>, чтобы оставить приложение, но стереть его данные).</li>
</ul>
<p>Покупка «Полная версия без рекламы» при этом не пропадает: она привязана к вашему Apple ID или аккаунту Google и восстанавливается.</p>
<h2>Копия в iCloud (iPhone)</h2>
<p>На iPhone игра копирует прогресс в ваш собственный iCloud. Удаление приложения эту копию не удаляет, а мы удалить её за вас не можем. Чтобы остановить копирование, выключите Koselig в <em>Настройки → [ваше имя] → iCloud → Показать все</em>. Управлять данными своего Apple ID и попросить Apple их удалить можно на <a href="https://privacy.apple.com/" rel="noopener">privacy.apple.com</a>.</p>
<h2>Копия в Google Play Games (Android)</h2>
<p>Если вы вошли в Google Play Games, прогресс копируется ещё и в облачные сохранения вашего аккаунта Google. Удалить их за вас мы не можем. Вы можете:</p>
<ul>
<li>удалить данные Koselig в профиле Play Games: <a href="https://play.google.com/games/profile" rel="noopener">play.google.com/games/profile</a>;</li>
<li>управлять своими данными в <a href="https://myaccount.google.com" rel="noopener">аккаунте Google</a>;</li>
<li>остановить копирование: выйти из Google Play Games на телефоне или не входить в него.</li>
</ul>
<p>Если Koselig ещё стоит на этом или другом устройстве с тем же Apple ID или аккаунтом Google, оно снова отправит свой прогресс в облако — удалите игру и там или выключите на нём копирование.</p>
<h2 id="friends">Друзья</h2>
<p>Нажмите <em>Удалить мой профиль</em> в «Друзьях» (если профиль есть, пункт <em>Настройки → Удалить мои данные</em> сначала предложит именно это). Сразу удалятся ваши данные «Друзей» на сервере, технические данные, созданные для «Друзей», профиль и список друзей на телефоне и друзья в облачной копии — так их забудет и ваше второе устройство. Из своих резервных копий Google убирает данные позже, по своему графику. Прогресс игры остаётся, в том числе наклейки от друзей. Если интернета нет, удаление закончится при следующем запуске игры с интернетом.</p>
<p><strong>Нажмите «Удалить мой профиль» до того, как удалять игру.</strong> Если игра уже удалена, ставить её заново не нужно: зашифрованные записи «Друзей» удалятся не позже чем через 30 дней после того, как вы последний раз её открывали. У Google останется только случайный технический идентификатор, к которому больше ничего не привязано. По письму мы его найти не можем: он не связан ни с почтой, ни с Apple ID или аккаунтом Google (ст. 11 GDPR).</p>
<p>Чтобы убрать одного человека, нажмите <em>Удалить из друзей</em>. То, что его телефон уже получил, остаётся там, пока он сам вас не удалит, а с версии 1.0.21 — не дольше 30 дней без вестей от вас. Доступа к чужим телефонам у нас нет.</p>
<h2>Статистика и отчёты о сбоях</h2>
<p>Статистика и отчёты о сбоях (Google Firebase: Analytics и Crashlytics) не связаны с вашим именем или почтой. Чтобы остановить сбор, выключите <em>Статистика</em> в настройках игры (или откажитесь в окне согласия, где оно показывается). <em>Сбросить мою статистику</em> рядом стирает статистику и неотправленные отчёты о сбоях на телефоне, и новая статистика уже не связана со старой. Уже отправленная удаляется так, как написано в <a href="{R}ru/koselig/privacy/#retention">политике конфиденциальности</a>.</p>
<p>Можно и написать нам на <a href="mailto:{EMAIL}?subject=Delete%20my%20data">{EMAIL}</a> — ответим в течение месяца. Но статистика с вами не связана, поэтому понять, какая из неё ваша, мы, как правило, не можем (ст. 11 GDPR); тогда так и ответим.</p>
<h2>Рекламные данные</h2>
<p>Рекламу в Koselig показывает Google AdMob, и рекламными данными распоряжается Google. Согласие меняется в игре (<em>Настройки → Реклама и данные</em>), рекламный идентификатор Android сбрасывается или удаляется в <em>Настройки → Google → Реклама</em>, а своими данными можно управлять в <a href="https://myadcenter.google.com/" rel="noopener">Моём рекламном центре</a> и в разделе <a href="https://myaccount.google.com/data-and-privacy" rel="noopener">Данные и конфиденциальность</a> аккаунта Google.</p>
<h2>Письма нам</h2>
<p>Чтобы мы удалили вашу переписку, напишите на <a href="mailto:{EMAIL}?subject=Delete%20my%20data">{EMAIL}</a> с того же адреса. Удалим в течение 30 дней и подтвердим.</p>
<p>Подробнее — в <a href="{R}ru/koselig/privacy/">политике конфиденциальности</a>.</p>
""",
    nf_title="Страница не найдена — Coffee Beans Studio",
    nf_h1="Эта страница погасла, как свеча",
    nf_p="Возможно, адрес набран с ошибкой или страница переехала.",
    nf_cta="Вернуться в студию",
)

# ─────────────────────────────── POLSKI ───────────────────────────────
L["pl"] = dict(
    name="Polski", short="PL", date="25 grudnia 2026",
    nav_koselig="Koselig", nav_support="Pomoc", skip="Przejdź do treści", lang_label="Język",
    foot_legal="Prywatność", foot_terms="Warunki", foot_support="Pomoc", foot_delete="Usuwanie danych",
    home_title="Coffee Beans Studio — niezależne gry mobilne",
    home_desc='Coffee Beans Studio to małe niezależne studio. Koselig, przytulna łamigłówka z drewnianą tacką, jest już w App Store i Google Play. Następna gra: BUGS: Arcade Salon, kosmiczna strzelanka retro w stylu ekranów CRT.',
    hero_eyebrow="Coffee Beans Studio",
    hero_h1="Małe gry,<br>robione z sercem",
    hero_p='Jesteśmy Coffee Beans Studio. Nasza pierwsza gra, Koselig, jest już w App Store i Google Play; druga, BUGS, jest w drodze.',
    hero_cta="Poznaj Koselig",
    hero_cta_bugs="Poznaj BUGS",
    ch1_h="Parzone powoli",
    ch1_p="Coffee Beans Studio to małe niezależne studio. Zależy nam na zasadach, które da się zrozumieć w minutę, i na uczciwym projektowaniu. Koselig to spokojna łamigłówka z drewna, lnu i światła świecy; BUGS to jaskrawa strzelanka zręcznościowa narysowana świecącymi znakami.",
    ch2_h="Koselig",
    ch2_sub="Drewniana łamigłówka z tacką",
    ch2_p="Ułóż wszystkie klocki w drewnianej tacce. Zimowa ścieżka z 24 poziomami prowadzi od małych tacek 4×4 do 8×8, a chłopiec niesie do domu choinkę: za każdy ułożony poziom pojawia się na niej nowa ozdoba.",
    ch2_cta="O grze",
    hb_sub="Retro kosmiczna strzelanka w stylu CRT",  # блок BUGS на главной (игра на английском; страница /bugs/ — только английская)
    hb_p="Dwie kosmiczne strzelanki w jednym świecącym terminalu: 300 fal i 100 bossów narysowanych znakami ASCII.",
    hb_note="iPhone i iPad · po angielsku",
    # главная 02.12.2026: Koselig вышел (App Store 1.0.14), список и «Новое» — из карточки App Store 1.0.14
    hk_feats=[
        'Do trzech gwiazdek za każdą tackę',
        'Podpowiedzi tylko na prośbę: sprawdzić tackę, poprawić układ albo położyć jeden klocek',
        'Siedem tacek, cztery stoły, pięć materiałów klocków',
        'Bez banerów i wyskakujących reklam',
    ],
    hk_store_alt="Pobierz w App Store",
    gp_store_alt='Pobierz z Google Play',
    hk_store_note='iPhone, iPad i Android',
    hn_h="Nowości w Koselig",
    hn_p='Po 24. poziomie na mapie zapala się domek: co dzień czeka w nim nowy <em>Poziom dnia</em>. Czwarty stół, <em>Las</em>, z ogniskiem wieczorem i księżycem nocą. Nowa podpowiedź, <em>Puzzle</em>: kawałki obrazka na klockach pokazują, gdzie który pasuje. A poziomy 1–19 są teraz otwarte od razu.',
    word_q="koselig",
    word_def="<em>norw.</em> — przytulny, ciepły, swojski. Uczucie świecy, koca i dobrego towarzystwa.",
    end_h="Napisz do nas",
    end_p="Pytanie, pomysł albo błąd w jednej z naszych gier? Czytamy każdą wiadomość.",
    k_title='Koselig — przytulna drewniana łamigłówka na iPhone’a, iPada i Androida',
    k_desc='Koselig to spokojna łamigłówka z drewnianą tacką: 24 poziomy na zimowej ścieżce, do trzech gwiazdek za każdą tackę, podpowiedzi tylko na prośbę, a po przejściu ścieżki — co dzień nowy Poziom dnia. W App Store i Google Play.',
    k_eyebrow="Gra Coffee Beans Studio",
    k_h1="Koselig",
    k_lead="Przytulna drewniana łamigłówka. Ułóż wszystkie klocki w tacce i pomóż chłopcu donieść choinkę do domu.",
    k_about_h="Łamigłówka bez pośpiechu",
    k_about_p=[
        'Koselig to spokojna drewniana łamigłówka, która wygląda, jakby leżała na stole tuż przed tobą. Przeciągnij klocek palcem, dotknij, by go obrócić, dotknij dwa razy, by go odwrócić — i wypełnij każde pole tacki. Wygrywa każda pełna tacka, a niektóre kryją idealne rozwiązanie, w którym klocki tego samego koloru nigdzie się nie stykają.',
        'Zimowa ścieżka oświetlona latarniami to 24 poziomy, od małych tacek 4×4 do 8×8. Każdy rozdział najpierw uczy jednej sztuczki na małej tacce, a potem daje poziom, na którym używasz jej samodzielnie. Chłopiec niesie ścieżką choinkę do domu, a za każdy ułożony poziom pojawia się na niej nowa ozdoba.',
        'Gra nigdy sama nie pokazuje rozwiązania. Gdy utkniesz, dotknij <em>Impas?</em> — podpowiedzi otwierają się po kolei, od najlżejszej do najmocniejszej: <em>Da się ułożyć?</em> powie tylko, czy twój układ da się jeszcze dokończyć, <em>Poprawić</em> zamieni prawie dobry układ w taki, który da się skończyć, a <em>Następny ruch</em> położy jeden klocek na właściwym miejscu. Od 7. poziomu jest też <em>Puzzle</em>: kawałki obrazka na klockach pokazują, gdzie który pasuje. Od 8. poziomu możesz pominąć poziom i wrócić później po jego ozdobę.',
    ],
    k_feat_h="Co w środku",
    k_feats=[
        ('W swoim tempie', 'Poziomy 1–19 są otwarte od razu. Poziomy 20–24 to <em>Finałowy rozdział</em>: co dzień nowy poziom albo następny od razu za krótki filmik. <em>Pełna wersja bez reklam</em> od razu otwiera wszystkie poziomy i finał.'),
        ('Zimowa ścieżka', '24 poziomy, od tacek 4×4 do 8×8. Na końcu choinka czeka przy kominku, ubrana w ozdoby zebrane po drodze.'),
        ('Poziom dnia', 'Wszystkie 24 ułożone? Na mapie zapala się domek: co dzień czeka w nim nowy poziom na dużej tacce 8×8. Jego trudność zależy od tego, jak szła ci ścieżka, i nigdy nie jest niższa niż na jej końcu. Nie udało się dziś? Ten sam poziom poczeka do jutra.'),
        ('Gwiazdki', 'Do trzech gwiazdek za każdą tackę. Sprawdzenie, czy tackę da się jeszcze ułożyć, nigdy nie kosztuje gwiazdki; mocniejsze podpowiedzi kosztują jedną.'),
        ('Prezent dnia', 'Co dzień na mapie czeka pudełko z prezentem. Pod <em>i</em> widać wszystkie nagrody i ich szanse. Dwie próby dziennie, każda za krótki filmik, a po zakupie <em>Pełna wersja bez reklam</em> — bez filmików. W środku: ozdoba na choinkę, magiczny klocek, reguła poziomu, szukanie błędu, <em>Puzzle na poziom</em>, amulet gwiazdki albo rzadka naklejka <em>Złota koniczyna</em>. Przypomnienia — tylko jeśli na nie pozwolisz.'),
        ('Naklejki i album', 'Nową naklejkę pokaże <em>Ta-dam!</em> po wygranej. <em>Album</em> na mapie to księga na 28 naklejek, a przy każdej jest napisane, jak ją zdobyć.'),
        ('Cztery stoły', 'Dąb, len i orzech — każdy z własnym cichym życiem: płonie świeca, nad herbatą unosi się para, lawenda kołysze się na wietrze. I <em>Las</em>: wieczorem pali się na nim ognisko, nocą świeci księżyc. Przyniesie go trzeci <em>Prezent dnia</em> (dni nie muszą być pod rząd), a po zakupie <em>Pełna wersja bez reklam</em> masz go od razu.'),
        ('Tacki i klocki', 'Tacki z sosny, orzecha, kamienia, stali, mosiądzu, oliwki i wiśni. Klocki: farba, drewno, kamień, metal i lastryko — a ich stukot zależy od materiału.'),
        ('Kot', 'Jeśli przez chwilę nie dotykasz ekranu, kocia łapa może podkraść klocek ze stołu. Klocek zawsze wraca, a kota można wyłączyć w Ustawieniach.'),
        ('Zapisy', 'Trzy miejsca na układy, do których chcesz później wrócić.'),
        ('Siedem języków', 'Polski, English, Español, Deutsch, Français, Italiano i Русский.'),
    ],
    k_ads_h="Uczciwie o reklamach",
    k_ads_p="Bez banerów i wyskakujących reklam. Krótki filmik pojawia się tylko wtedy, gdy sam go wybierzesz: za podpowiedź lub sprawdzenie <em>Impas?</em>, za pominięcie poziomu, za prezent dnia albo żeby od razu otworzyć następny poziom. Jeden opcjonalny zakup, <em>Pełna wersja bez reklam</em>, od razu otwiera wszystkie poziomy i finał oraz usuwa filmiki.",
    k_shots_h="Zrzuty ekranu",
    k_shot_alts=[
        "Zimowa mapa: chłopiec niesie choinkę zaśnieżoną ścieżką z latarniami",
        "Orzechowa tacka na lnianym stole, obok malowany klocek",
        "Kamienna tacka na orzechowym stole, klocki z drewna",
        "Tacka z oliwki na dębowym stole, klocki z kamienia",
        "Mosiężna tacka na lnianym stole, klocki z metalu",
        "Stalowa tacka na orzechowym stole, klocki z lastryko",
    ],
    k_platforms='iPhone, iPad i Android · polski, English, Español, Deutsch, Français, Italiano, Русский',
    k_links_h="Warto wiedzieć",
    legal_updated="Ostatnia aktualizacja",
    p_title="Polityka prywatności — Koselig",
    p_desc="Jak gra Koselig i strona coffeebeansstudio.eu traktują Twoje dane: bez kont, postęp na urządzeniu, Google AdMob dla filmów na życzenie, zakupy przez Apple i Google.",
    p_h1="Polityka prywatności",
    p_sub="Koselig i coffeebeansstudio.eu",
    # ИМЯ ПОКУПКИ: решено владельцем 23.12 — «Коллекционное издание» с 1.0.20. Пока в магазинах живёт 1.0.19, главным стоит
    # прежнее имя, а новое названо в §5, условиях §3 и поддержке. Когда 1.0.20 выйдет в обоих магазинах — поменять местами всюду.
    privacy_html="""
<p class="note">Wiążąca jest wersja <a href="{R}koselig/privacy/">angielska</a>. To jej tłumaczenie dla wygody.</p>
<p>Ta polityka wyjaśnia, co dzieje się z Twoimi danymi, gdy grasz w <strong>Koselig</strong> na iPhonie lub Androidzie i gdy odwiedzasz <strong>coffeebeansstudio.eu</strong>. Opisuje to, co aplikacja faktycznie robi.</p>

<h2 id="who">Kim jesteśmy</h2>
<p>Koselig wydaje <strong>Coffee Beans Studio</strong>. Administratorem Twoich danych osobowych w rozumieniu RODO jest <strong>Dzmitry Kurtsikau</strong>, osoba prywatna z Polski („my”). Adres pocztowy: {ADDRESS}. W sprawach prywatności pisz na <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>

<h2 id="short">W skrócie</h2>
<ul>
<li><strong>Nie ma kont Koselig</strong> ani logowania u nas. Wyłącznie na potrzeby zapisów w chmurze gra przy uruchomieniu proponuje zalogowanie do Google Play Games na Androidzie; na iPhonie zapisuje postęp w Twoim iCloud i nie korzysta z Game Center. Nie pytamy o e-mail, numer telefonu ani prawdziwe imię; nick wymyślasz samodzielnie i tylko wtedy, gdy korzystasz ze „Znajomych”.</li>
<li>Postęp i ustawienia <strong>są zapisywane na Twoim urządzeniu</strong>; na iPhonie są też kopiowane do Twojego własnego iCloud, a na Androidzie — do Twojego konta Google Play Games, jeśli zalogowano się do niego na telefonie. Nie otrzymujemy ich.</li>
<li>Reklamy pojawiają się <strong>tylko wtedy, gdy sam wybierzesz</strong> krótki film z nagrodą: za podpowiedź lub sprawdzenie „Impas?”, za pominięcie poziomu, za prezent dnia albo żeby od razu otworzyć następny poziom. Nie ma banerów ani reklam pełnoekranowych. Reklamy dostarcza <strong>Google AdMob</strong>, który przetwarza dane urządzenia i identyfikatory.</li>
<li>Tam, gdzie wymaga tego prawo (np. w EOG, Wielkiej Brytanii i Szwajcarii), przed reklamami spersonalizowanymi prosimy o <strong>zgodę</strong> w formularzu Google.</li>
<li>Opcjonalny zakup <strong>„Pełna wersja bez reklam”</strong> obsługuje Apple lub Google. Nie widzimy Twoich danych płatniczych.</li>
<li>Koselig korzysta z <strong>Google Firebase</strong> do statystyk gry, raportów awarii i ustawień gry. Dopóki krok zgody się nie zakończy, gra nic nie wysyła do Firebase. W EOG, Wielkiej Brytanii i Szwajcarii Firebase działa tylko za Twoją zgodą, w pozostałych krajach statystyki i raporty awarii możesz wyłączyć. Osobny przełącznik <em>Statystyki</em> w <em>Ustawieniach</em> działa wszędzie, a Twój wybór ma tam pierwszeństwo. Statystyki nie zawierają Twojego imienia, e-maila ani kontaktów. Nie sprzedajemy danych osobowych.</li>
<li><strong>„Znajomi”</strong> to funkcja dobrowolna: jest wyłączona, dopóki nie utworzysz profilu, i nie wymaga zakładania konta. To, co udostępniasz znajomym, jest szyfrowane end-to-end i przechowywane w UE. Twoje wpisy są usuwane najpóźniej 30 dni po ostatnim uruchomieniu gry. Szczegóły w <a href="#friends">sekcji 12</a>.</li>
</ul>

<h2 id="device">1. Dane na Twoim urządzeniu</h2>
<p>Aby można było kontynuować grę, Koselig zapisuje na telefonie:</p>
<ul>
<li>postęp: odblokowane poziomy, bieżący układ klocków i trzy miejsca zapisu;</li>
<li>ustawienia: dźwięk, język, wybrany stół, tackę i klocki;</li>
<li>postęp w lesie (od wersji 1.0.20): doświadczenie, szyszki (waluta gry) i Twoja ranga; wyniki prób mistrza; rzeczy kupione w sklepiku Lisicy i to, co ma na sobie chłopiec; ile filmików za szyszki zostało obejrzanych danego dnia; czy wyświetlono już prezent od Lisicy dla graczy wcześniejszych wersji; oraz które wskazówki o nowościach w grze były już pokazane;</li>
<li>na potrzeby naklejek: daty dni gry i wygranych, a także strefa czasowa telefonu i moment jej ostatniej zmiany — aby naklejki za grę w różne dni lub o określonych porach dnia (np. w porze obiadu albo wieczorem) były liczone prawidłowo i nie dało się ich zdobyć samym przestawieniem zegara;</li>
<li>informację, czy masz zakup „Pełna wersja bez reklam”;</li>
<li>Twój wybór dotyczący zgody na reklamy, zapisywany na urządzeniu przez SDK zgody Google;</li>
<li>jeśli korzystasz ze „Znajomych”: Twój profil, listę znajomych oraz ostatnio otrzymane od każdego znajomego nick, poziomy, gwiazdki i bohatera; wysłane i otrzymane prezenty i psikusy oraz zapis naklejek podarowanych znajomym i od nich otrzymanych (zob. <a href="#friends">sekcję 12</a>).</li>
</ul>
<p>Te dane zostają na urządzeniu i nie są do nas wysyłane. Usuwasz je razem z aplikacją. <strong>Na iPhonie</strong> postęp i zapisy są też kopiowane do <strong>Twojego własnego iCloud</strong> (magazyn klucz–wartość iCloud), aby można było grać dalej na innym urządzeniu lub po ponownej instalacji. Tę kopię przechowuje Apple w ramach Twojego Apple ID; nie możemy jej odczytać. Jeśli korzystasz ze „Znajomych”, w tej samej kopii są też dane „Znajomych”: Twój profil i lista znajomych. Możesz to wyłączyć w Ustawieniach iOS → [Twoje imię] → iCloud → <em>Pokaż wszystko</em> → Koselig. Koselig nie korzysta z <strong>Game Center</strong>: do zapisów w iCloud wystarczy Twój Apple ID. Zakup „Pełna wersja bez reklam” zawsze można przywrócić z Apple lub Google (Ustawienia → <em>Przywróć</em>).</p>
<p><strong>Na Androidzie</strong> gra przy uruchomieniu proponuje zalogowanie do <strong>Google Play Games</strong>. Po zalogowaniu postęp i zapisy są też kopiowane na Twoje konto Google (zapisane gry w Google Play Games Services), aby można było grać dalej na innym urządzeniu lub po ponownej instalacji. Koselig nie ma własnych kont. Tę kopię przechowuje Google na Twoim koncie; nie możemy jej odczytać i nie trafia ona na nasze serwery. Jeśli korzystasz ze „Znajomych”, w tej samej kopii są też dane „Znajomych”: Twój profil i lista znajomych. Przez SDK Play Games Google otrzymuje Twój profil gracza (nazwę gracza i awatar) oraz dane zapisu, a także zbiera dane analityczne i diagnostyczne o działaniu swojego SDK. Szczegóły: <a href="https://policies.google.com/privacy" rel="noopener">Polityka prywatności Google</a>. Jeśli nie zalogujesz się do Google Play Games albo się z niego wylogujesz, postęp zostanie tylko na telefonie.</p>
<p><strong>Co zawiera kopia w chmurze.</strong> Kopia w iCloud lub w Google Play Games zawiera wszystko z powyższej listy z wyjątkiem Twojego wyboru dotyczącego zgody na reklamy. Od wersji 1.0.20 zawiera także Twój postęp w lesie, strefę czasową telefonu używaną na potrzeby naklejek oraz informację, że masz zakup. Tak jak dotąd kopię przechowuje Apple lub Google na Twoim własnym koncie; nie możemy jej odczytać.</p>

<h2 id="ads">2. Reklamy: Google AdMob</h2>
<p>Koselig korzysta z <strong>Google Mobile Ads SDK</strong> (Google AdMob), aby wyświetlać filmy z nagrodą. Żeby film był gotowy, gdy o niego poprosisz, aplikacja uruchamia SDK przy starcie i wczytuje jeden film w tle. Dlatego Google może otrzymywać dane z urządzenia <strong>nawet wtedy, gdy nie obejrzysz żadnego filmu</strong>.</p>
<p>Google może zbierać i przetwarzać przez SDK m.in.:</p>
<ul>
<li>identyfikatory urządzenia: na Androidzie <strong>identyfikator wyświetlania reklam</strong>; na iPhonie identyfikator dostawcy (IDFV) i inne sygnały urządzenia;</li>
<li><strong>adres IP</strong>, na podstawie którego można określić przybliżoną lokalizację (kraj lub miasto);</li>
<li>informacje o urządzeniu i aplikacji: model, system i jego wersja, język, rozmiar ekranu, wersja aplikacji;</li>
<li>interakcje z reklamami: które reklamy zostały wczytane, wyświetlone, obejrzane do końca lub kliknięte.</li>
</ul>
<p>Google używa tych danych do wyświetlania i pomiaru reklam, zapobiegania oszustwom oraz — <strong>wyłącznie za Twoją zgodą tam, gdzie jest wymagana</strong> — do personalizacji reklam. Bez zgody Google może wyświetlać reklamy niespersonalizowane lub ograniczone, które również wykorzystują część danych urządzenia do limitu wyświetleń, pomiaru i ochrony przed oszustwami.</p>
<p><strong>Na iPhonie</strong> Koselig raz prosi o zgodę na śledzenie (App Tracking Transparency) przed wczytaniem reklam. Jeśli się zgodzisz, Google może używać identyfikatora reklamowego Apple (IDFA) do personalizacji i pomiaru reklam. Jeśli odmówisz, IDFA nie jest dostępny ani dla aplikacji, ani dla Google, a gra działa tak samo. Możesz to zmienić w każdej chwili: Ustawienia iOS → Prywatność i ochrona → Śledzenie.</p>
<p><strong>Na Androidzie</strong> SDK Google Mobile Ads deklaruje uprawnienia Privacy Sandbox dla interfejsów <strong>Topics</strong> i <strong>Attribution Reporting</strong> oraz dla identyfikatora reklamowego Privacy Sandbox. Jeśli telefon je obsługuje, Google może z nich korzystać do wyświetlania i pomiaru reklam; możesz je wyłączyć w ustawieniach prywatności reklam w telefonie.</p>
<p><strong>Inne sieci reklamowe.</strong> Reklamy w Koselig pochodzą wyłącznie z Google AdMob; nie korzystamy z mediacji z innymi sieciami reklamowymi, a od wersji 1.0.17 aplikacja (na Androidzie i iPhonie) nie zawiera SDK innych sieci reklamowych. Wersje na Androida do 1.0.16 włącznie zawierały SDK <strong>Meta Audience Network</strong> i <strong>AppLovin</strong>: nie wyświetlały one reklam w Koselig, ale przy uruchomieniu aplikacji mogły łączyć się ze swoimi serwerami i otrzymywać dane techniczne urządzenia. Jeśli nadal masz taką wersję, zobacz <a href="https://www.facebook.com/privacy/policy/" rel="noopener">Politykę prywatności Meta</a> i <a href="https://www.applovin.com/privacy/" rel="noopener">Politykę prywatności AppLovin</a>; aktualizacja gry usuwa te SDK. Jeśli kiedykolwiek dodamy inną sieć reklamową, najpierw zaktualizujemy tę politykę.</p>
<p>Więcej u Google:</p>
<ul>
<li><a href="https://policies.google.com/technologies/partner-sites" rel="noopener">Jak Google wykorzystuje informacje z witryn i aplikacji korzystających z jego usług</a></li>
<li><a href="https://policies.google.com/privacy" rel="noopener">Polityka prywatności Google</a></li>
<li><a href="https://www.google.com/about/company/user-consent-policy/" rel="noopener">Polityka Google dotycząca zgody użytkowników z UE</a></li>
<li><a href="https://support.google.com/admob/answer/10113207" rel="noopener">Narzędzia zgody Google dla aplikacji (UMP)</a></li>
<li><a href="https://myadcenter.google.com/" rel="noopener">Moje centrum reklam — personalizacja reklam na koncie Google</a></li>
</ul>

<h2 id="consent">3. Zgoda i jak ją zmienić</h2>
<p>W regionach, w których zgoda jest wymagana, Koselig pokazuje formularz zgody Google (User Messaging Platform) przed pobraniem reklam. Możesz się zgodzić, odmówić lub wybrać cele. Wybór zmienisz w każdej chwili w grze: <strong>Ustawienia → Reklamy i dane</strong> (pozycja jest widoczna tam, gdzie obowiązują zasady zgody). Tuż pod nią osobna pozycja <em>Statystyki</em>, widoczna dla wszystkich, włącza i wyłącza statystyki gry i raporty awarii (zob. sekcja 4). Usunięcie i ponowna instalacja aplikacji również resetuje wybór.</p>
<p>Reklamy możesz też ograniczyć w telefonie: na Androidzie w <em>Ustawienia → Google → Reklamy</em> (zresetuj lub usuń identyfikator); na iPhonie w <em>Ustawienia → Prywatność i ochrona → Reklamy Apple</em>.</p>

<h2 id="firebase">4. Analityka gry i raporty awarii: Google Firebase</h2>
<p>Koselig korzysta z <strong>Google Analytics for Firebase</strong>, <strong>Firebase Crashlytics</strong> i <strong>Firebase Remote Config</strong> (Google). Dzięki nim widzimy, które poziomy są za trudne, znajdujemy i naprawiamy awarie oraz zmieniamy ustawienia gry bez aktualizacji aplikacji.</p>
<p><strong>Kiedy są włączone.</strong> Tam, gdzie obowiązują zasady zgody RODO (EOG, Wielka Brytania i Szwajcaria), analityka włącza się tylko wtedy, gdy w formularzu zgody Google zgodzisz się na cele 1, 7, 8, 9 i 10 standardu IAB TCF (przechowywanie informacji na urządzeniu, pomiar skuteczności reklam i treści, poznawanie odbiorców, ulepszanie usług), a raporty awarii — tylko na cele 1 i 10. W pozostałych krajach są domyślnie włączone na podstawie naszego prawnie uzasadnionego interesu (sekcja 8). Wszędzie przełącznik <em>Statystyki</em> w <em>Ustawieniach</em> je włącza i wyłącza, a Twój wybór ma pierwszeństwo przed formularzem zgody.</p>
<p><strong>Nic przed krokiem zgody.</strong> Dopóki krok zgody się nie zakończy (tam, gdzie formularz jest wyświetlany — dopóki w nim nie odpowiesz), gra nic nie wysyła do Firebase. W szczególności nie uruchamia Remote Config i nie tworzy identyfikatora instalacji Firebase (Firebase Installation ID). W EOG, Wielkiej Brytanii i Szwajcarii Remote Config uruchamia się tylko wtedy, gdy zgodzisz się na cel 1 TCF („przechowywanie informacji na urządzeniu lub dostęp do nich”); w pozostałych krajach — gdy krok zgody się zakończy. Jeśli odmówisz, Remote Config w ogóle się nie uruchamia, a gra działa na wbudowanych ustawieniach — tych samych wartościach, które ustawiamy w Firebase. Dopóki krok zgody się nie zakończy, zdarzenia o grze — także te z ekranu startowego i z samego formularza zgody — czekają tylko w pamięci operacyjnej telefonu: nie są zapisywane na dysku i nie są przekazywane do Firebase. Jeśli w wyniku kroku zgody statystyki zostaną włączone, zostaną wtedy wysłane. Jeśli odmówisz, jeśli kroku zgody nie da się dokończyć (np. bez internetu) albo jeśli zamkniesz grę wcześniej, zostaną usunięte i nigdy nie zostaną wysłane; wyłączenie przełącznika <em>Statystyki</em> również je usuwa. Jeśli przełącznik <em>Statystyki</em> został wcześniej włączony przez Ciebie, statystyki są wysyłane od początku gry, zgodnie z Twoim wyborem.</p>
<ul>
<li><strong>Analityka</strong> otrzymuje identyfikator instancji aplikacji utworzony przez Firebase i zdarzenia o grze: wyświetlona mapa i powód; wejście do poziomu i skąd, poziom ukończony (z oceną w gwiazdkach), zresetowany, opuszczony, wznowiony lub pominięty; kroki samouczka gestów (podpowiedź gestu wyświetlona, gest wykonany lub podpowiedź pominięta); Twój pierwszy ruch po uruchomieniu; przejście gry w tło (na jakim ekranie, ile sekund po uruchomieniu, na którym poziomie i po ilu ruchach); historia chłopca na mapie wyświetlona lub zamknięta; podpowiedzi i sprawdzenie <em>Impas?</em>; podpowiedź, która pojawia się, gdy na poziomie przez dłuższy czas nie ma postępu, wyświetlona lub zamknięta; filmik za podpowiedź zaproponowany, zamówiony, obejrzany, zamknięty przed zakończeniem, niewyświetlony z powodu błędu lub niedostępny, a także przychód, który AdMob podaje za wyświetloną reklamę; prezent dnia na mapie wyświetlony lub odebrany oraz jak wykorzystano nagrodę z niego; karta przypominająca o czekającym prezencie wyświetlona lub zamknięta; karta z dwiema drogami dalej po pierwszych poziomach wyświetlona oraz jak otwarto następny poziom (zakupem, jako poziom dnia lub za film); podpowiedź, której nie dało się udzielić w tej chwili, i dlaczego; jak zakończyły się formularz zgody, prośba o zgodę na śledzenie, zakup lub filmik; wybrany materiał stołu; postęp połączony z kopią w chmurze; prośba o ocenę gry; otwarte ustawienia; zakup „Pełna wersja bez reklam” rozpoczęty, zakończony, oczekujący lub nieudany; a także techniczne zdarzenia o szybkości ładowania i problemach przy starcie (poniżej). <strong>Analityka nie zbiera identyfikatorów reklamowych</strong>: na Androidzie zbieranie identyfikatora wyświetlania reklam jest dla niej wyłączone, a na iPhonie — zbieranie IDFA i identyfikatora dostawcy (IDFV). Nie łączymy statystyk z Twoim imieniem ani e-mailem. (Reklamy AdMob nadal mogą korzystać z identyfikatora reklamowego zgodnie z Twoją zgodą — zob. sekcje 2 i 3).</li>
<li>Od wersji 1.0.17 <strong>Analityka</strong> otrzymuje także zdarzenia dotyczące: <strong>naklejek i albumu</strong> — zdobyta naklejka (która, jej poziom od 1 do 3, na którym poziomie gry albo poza poziomem, np. z prezentu dnia lub za wilka); okno „Nowa naklejka” po wygranej wyświetlone oraz jak je zamknięto (do albumu, dalej, dotknięciem poza oknem lub przyciskiem Wstecz na Androidzie); album otwarty (skąd i ile masz naklejek), przewrócona strona, otwarta karta naklejki (która, zdobyta czy jeszcze pusta, na której stronie), album zamknięty (ile sekund był otwarty, ile kart otwarto i ile stron przewrócono); <strong>wilka i maski niedźwiedzia</strong> — karta wilka wyświetlona (jak się otworzyła, ile masz amuletów i czy masz pełną wersję); każdy wybór na karcie (przechytrzyć wilka maską niedźwiedzia, obejrzeć filmik, użyć amuletu, wrócić jutro, pominąć, „nie teraz”, dotknięcie poza kartą); wilk ominięty i w jaki sposób; łamigłówka z maską niedźwiedzia rozpoczęta, użyta w niej podpowiedź (jak opłacona i ile elementów było już na miejscu), łamigłówka zaczęta od nowa, porzucona bez rozwiązania lub rozwiązana (sekundy, ruchy, podpowiedzi, ponowne starty); <strong>pudełka prezentu dnia</strong> — pudełko otwarte (poziom, numer dnia, czy masz pełną wersję, pierwsza czy druga próba — drugą można dostać za drugi filmik); otwarta tablica z szansami każdej nagrody (z wyświetlonymi szansami); pudełko zamknięte bez odebrania nagrody (jak i czy oglądano szanse); nagroda odebrana (w której próbie i jak); rzadka naklejka „Złota koniczyna” z prezentu liczy się jak każda inna zdobyta naklejka; <strong>otwarcia menu <em>Impas?</em></strong> — poziom, sekundy spędzone na poziomie (w krokach po 10 sekund), wykonane ruchy, pozostałe podpowiedzi i sposób zapłaty (filmik, zakup, ładunek z prezentu dnia); <strong>przypomnień</strong> — kroki prośby o zgodę (wyświetlone nasze okno, Twoja odpowiedź w naszym oknie i w systemowym oknie telefonu, przypomnienia włączone lub wyłączone w <em>Ustawieniach</em>, co wywołało prośbę); przypomnienia zaplanowane przy wyjściu z gry (ile, jakie przyjdzie pierwsze i za ile godzin albo dlaczego nie zaplanowano żadnego); gra otwarta po przypomnieniu (po którym, ile minut po jego wyświetleniu — w krokach po 10 minut, czy gra została uruchomiona, czy wróciła z tła, oraz czy rozpoznano to po dotknięciu przypomnienia, czy tylko oszacowano po czasie — otwarcie w ciągu 3 godzin po przypomnieniu); <strong>podsumowania każdej próby przejścia poziomu</strong>, wysyłanego raz, na jej końcu — jak się zakończyła (wygrana, wyjście, restart, pominięcie); pierwszy element położony na tacy (który, jego rozmiar, ile czasu minęło do jego położenia, gdzie i w jakim ułożeniu); ile elementów położono, zdjęto, obrócono i odwrócono oraz ile upuszczeń nie pasowało; aktywny czas próby; skrócony zapis ruchów (który element trafił na które pole i w jakim ułożeniu albo został zdjęty; najwyżej 100 znaków); dzięki tym podsumowaniom mierzymy, jak trudne są naprawdę poziomy; <strong>wyboru ścieżki poziomów</strong> — po poziomach 2–6 gra wybiera jedną z kilku przygotowanych wcześniej ścieżek z poziomami o różnej trudności według Twojego tempa (czas na każdym poziomie w porównaniu z jego zwykłym czasem oraz użyte podpowiedzi i sprawdzenia <em>Impas?</em>); zdarzenia: ścieżka przydzielona (na którym etapie, wskaźniki tempa dla każdego poziomu i dlaczego); ścieżka później zmieniona (z której na którą, w którym momencie, bo poziomy okazały się za trudne lub za łatwe albo wyszedłeś, i co to wywołało: wygrana, utknięcie, pominięcie, wyjście, przejście gry w tło); odrzucone błędne ustawienie ścieżek z Remote Config; dla porównania część graczy pozostaje na standardowej ścieżce jako grupa testowa; <strong>niewydanej nagrody</strong> — filmik za nagrodę (poza podpowiedziami) nie dał nagrody i zobaczyłeś o tym komunikat: gdzie (prezent dnia, przypomnienie o czekającym prezencie, ominięcie wilka, maska niedźwiedzia, karta z dwiema drogami dalej) i dlaczego (brak internetu, brak dostępnego filmiku, filmik zamknięty przed końcem lub się nie otworzył, reklamy jeszcze się uruchamiają, usługa reklamowa nie uruchomiła się w ciągu 20 sekund); <strong>czasów poziomów i rekordów</strong> — czas wygranego poziomu i Twoje miejsce wśród wszystkich graczy na tym poziomie (rekord, najlepsze 10 %, najlepsze 25 %, brak, za mało danych) wraz z liczbą porównanych graczy. Te zdarzenia nie zawierają imienia, e-maila ani identyfikatora reklamowego — tylko to, co wydarzyło się w grze: która naklejka, który przycisk, jakie ruchy na planszy.</li>
<li>Od wersji 1.0.18 <strong>Analityka</strong> otrzymuje także zdarzenia dotyczące: <strong><em>Poziomu dnia</em></strong> — wyświetlona wskazówka na mapie, która przedstawia go przy domku, oraz czy potem dotknąłeś domku i po ilu milisekundach; Poziom dnia rozpoczęty (numer dnia, z której ścieżki trudności i z którego zestawu poziomów pochodzi oraz ile dni minęło od Twojej ostatniej wygranej w Poziomie dnia) i rozwiązany (to samo oraz sekundy, podpowiedzi i gwiazdki); <strong>myśliwego i zajączka</strong> między poziomami 12 i 13 — karta wyświetlona (jak się otworzyła, ile masz łomów i czy masz pełną wersję); każdy wybór na karcie i w poziomie z klatką (rozkręcić klatkę, obejrzeć filmik, użyć łomu, wrócić jutro, pominąć, „nie teraz”, dotknięcie poza kartą); poziom z klatką otwarty; zajączek ominięty i w jaki sposób; niewydana nagroda może teraz pochodzić także z tej karty; <strong>stołów</strong> — zamknięty stół, np. <em>Las</em>, odblokowany (który i dlaczego: zakup albo trzeci dzień, w którym odebrałeś prezent dnia) oraz stół wybrany (który i gdzie: w menu, automatycznie, gdy dostajesz go w prezencie, albo przyciskiem, który przywraca poprzedni stół); <strong>podpowiedzi <em>Puzzle</em></strong> — kroki samouczka, które ją przedstawiają (wyświetlony, wykonany lub pominięty i po ilu milisekundach), oraz kiedy to przedstawienie wyświetlono i zamknięto; <strong>zapowiedzi nowej wersji</strong> — zapowiedź wyświetlona (która; jako baner na mapie, jako okno „Co nowego” albo jako lista nowości otwarta z banera; który to raz; na którym poziomie), dotknięte <em>Aktualizuj</em> oraz jak zapowiedź zamknięto; <strong>otwarcia menu <em>Impas?</em></strong> — teraz także, czy filmik za nagrodę był gotowy, a jeśli nie, to dlaczego (np. reklamy jeszcze się uruchamiają, filmik jeszcze się wczytuje albo nie udało się go wczytać), oraz skąd otwarto menu (przycisk <em>Impas?</em>, żarówka podpowiedzi, samouczek albo wskazówka, która pojawia się, gdy przez dłuższy czas nie robisz postępów na poziomie); <strong>żarówki podpowiedzi</strong> — zapalenie się żarówki w prawym dolnym rogu poziomu (raz na poziom: na którym poziomie, po ilu aktywnych sekundach na nim i ile sekund po tym, jak przycisk <em>Impas?</em> zaczął iskrzyć); <strong>przygotowania filmików za nagrodę</strong> — pierwszy filmik po uruchomieniu gry gotowy do wyświetlenia (ile sekund po uruchomieniu, ile nieudanych wczytań było przed nim i jak zakończył się krok zgody); wczytany filmik, który przez około godzinę pozostał niewykorzystany i został zastąpiony nowym (ile minut czekał i czy poproszono o nowy); ekran czekający na filmik, który jeszcze się wczytywał, gdy zdecydowałeś się go obejrzeć (gdzie, ile milisekund czekał i jak się to skończyło: filmik się rozpoczął, trwało to za długo, nie udało się go wczytać, zrezygnowałeś z czekania albo wyszedłeś z gry lub z ekranu); <strong>karty „Pełna wersja bez reklam” po filmiku za nagrodę</strong> — karta wyświetlona (po ilu filmikach obejrzanych do końca w tej sesji gry, po którym filmiku i który z dwóch obrazków pokazała) oraz Twoja odpowiedź (zakup albo <em>Nie teraz</em>); <strong>dotknięć filmiku za nagrodę</strong> — gdzie wyświetlono filmik i po ilu milisekundach od jego początku go dotknąłeś, abyśmy mogli odróżnić przypadkowe dotknięcia od zamierzonych; <strong>przywróconego zakupu</strong> — który produkt i jak wrócił (sprawdzenie w App Store lub Google Play, np. po ponownej instalacji gry, albo przycisk <em>Przywróć</em>). Te zdarzenia również nie zawierają imienia, e-maila ani identyfikatora reklamowego.</li>
<li>Od wersji 1.0.19 <strong>Analityka</strong> otrzymuje także zdarzenia dotyczące: <strong>pomocy kota</strong> — kot wykonał za Ciebie ruch na poziomie (położył klocek albo, gdy układ utknął w ślepym zaułku, zdjął najmniejszą przeszkadzającą grupę klocków, i ile ich było), czy układ był w ślepym zaułku, w ile milisekund gra znalazła ruch i czy szukanie doszło do swojego limitu oraz czym opłacono pomoc (np. filmikiem, zakupem, ładunkiem z prezentu dnia albo w samouczku); lekcja kota wyświetlona i ukończona (i po ilu milisekundach); dymek kota obok planszy wyświetlony (bo od dłuższego czasu nie robiłeś postępów albo w krótkim czasie zdjąłeś wiele klocków, i po ilu sekundach na poziomie) oraz Twoja odpowiedź (zobaczyć ruch za filmik albo grać dalej samodzielnie); <strong>znaków uwagi</strong> — znaki, które pojawiają się jeden po drugim, gdy nie robisz postępów na poziomie (który krok, który znak, ile sekund bez postępu i czy układ był w ślepym zaułku); zdarzenie otwarcia menu <em>Impas?</em> zawiera teraz także informację, po którym z tych kroków je otwarto; <strong>ponownego przechodzenia wygranego już poziomu</strong> — powtórka rozpoczęta (z mapy, przez kontynuację albo przyciskiem <em>Jeszcze raz</em> w oknie wygranej) i wygrana (Twój najlepszy wynik w gwiazdkach przed tą próbą, gwiazdki za tę wygraną i użyte podpowiedzi); <strong>świątecznych zestawów</strong> — zablokowane świąteczne zestawy tacek i klocków wyświetlone w menu graczowi, który ich nie ma, dotknięcie zablokowanego zestawu, zestaw założony lub zdjęty (w menu albo na próbę) oraz otwarty ekran zakupu (skąd); <strong>samouczka gestów</strong> — wykonany krok zawiera teraz także informację, czym wykonano gest (podwójnym dotknięciem, dotknięciem albo przyciskiem); <strong>karty „Pełna wersja bez reklam” po filmiku za nagrodę</strong> — filmiki obejrzane do końca są teraz liczone przez cały czas na tym telefonie, a nie tylko w bieżącej sesji gry, a zdarzenie zawiera informację, według której zasady liczono. Te zdarzenia również nie zawierają imienia, e-maila ani identyfikatora reklamowego.</li>
<li>Od wersji 1.0.20 <strong>Analityka</strong> otrzymuje także zdarzenia dotyczące: <strong>trzeciego dnia gry</strong> — jednorazowo, gdy otworzysz grę trzeciego różnego dnia (dni nie muszą następować po sobie), z liczbą dni; gracze, którzy przed tą wersją grali już w trzy różne dni lub więcej, go nie wysyłają; <strong>wskazówek o nowościach w grze</strong> — krótka wskazówka przedstawiająca coś nowego (np. sklepik Lisicy, prezent dnia, próby mistrza, album albo książeczkę <em>Notatki przy ognisku</em>) wyświetlona (która, ile poziomów szlaku przeszedłeś i czy zaktualizowałeś grę z wcześniejszej wersji), wykonana (czy dotknąłeś tego, co wskazywała, albo przeczytałeś ją do końca) lub zamknięta bez wykonania (jak: dotknięciem obok, zamknięciem, wyjściem z ekranu, przez inne okno albo początek poziomu lub dlatego, że nie było czego wskazać) oraz ile milisekund była na ekranie; <strong>prób mistrza</strong> — próba rozpoczęta z wieńca na mapie (do którego miejsca na mapie należy, czy jest tam pierwszą czy drugą próbą, na której ścieżce poziomów i z którym zestawem klocków oraz Twój najlepszy wynik przed tą próbą) i wygrana (to samo oraz sekundy, podpowiedzi i gwiazdki); <strong>końca szlaku</strong> — jednorazowo, pierwsza wygrana na ostatnim poziomie szlaku (ciągu poziomów na mapie): która ścieżka, ile dni minęło od instalacji gry (jeśli to wiadomo), ile poziomów pominąłeś za filmik i od tamtej pory nie rozwiązałeś, suma Twoich najlepszych gwiazdek na szlaku, czy masz pełną wersję i ile prób mistrza przeszedłeś; <strong>przejścia na nową mapę z 30 poziomami</strong> — jednorazowo, gdy gra przenosi Twój postęp z wcześniejszej mapy z 24 poziomami: liczba poziomów przed i po, ile nowych poziomów zaliczono jako przebyte, Twoje miejsce na mapie przed przeniesieniem i po nim oraz doświadczenie i szyszki otrzymane w prezencie (jeśli były); <strong>ukończonego rozdziału albumu</strong> — który, raz na rozdział; <strong>prośby o ocenę gry</strong> — prośby nie wyświetlono, choć wygrałeś już wystarczająco wiele poziomów, i dlaczego (np. wygrana była z podpowiedziami, na ekranie był samouczek albo inne okno lub poprzednim razem gra zakończyła się awarią); prośba przekazana do okna oceny w sklepie: czy moduł oceny sklepu był dostępny, czy gra zaraz potem straciła fokus i mniej więcej na jak długo (w przedziałach). Ani Apple, ani Google nie informują aplikacji, czy okno oceny rzeczywiście się pojawiło ani jaką ocenę wystawiłeś, więc my też tego nie wiemy; dotknięcie pozycji menu <em>Oceń grę</em> (App Store lub Google Play); <strong>karty z dwiema drogami dalej</strong> — teraz także, ile poziomów można w tym momencie przejść bez zakupu; <strong>miejsca na mapie</strong> — zdarzenia dotyczące poziomu, karty z dwiema drogami dalej i końca szlaku zawierają informację, do którego zestawu klocków, do której wersji mapy (24 czy 30 poziomów), do którego miejsca na mapie i do której ścieżki poziomów się odnoszą; <strong>sklepiku Lisicy</strong> — jeśli nie masz pełnej wersji, w sklepiku Lisicy możesz obejrzeć filmik za nagrodę, aby dostać szyszki (najwyżej dwa razy dziennie); opisane wyżej zdarzenia dotyczące filmików za nagrodę, w tym niewydanej nagrody, zapisują teraz także to miejsce. Te zdarzenia również nie zawierają imienia, e-maila ani identyfikatora reklamowego. Oprócz tego <strong>Analityka</strong> otrzymuje dwie właściwości zainstalowanej gry: numer kompilacji aplikacji i rodzaj kompilacji (wersja z App Store lub Google Play albo jedna z naszych wewnętrznych kompilacji testowych), abyśmy wiedzieli, z której kompilacji pochodzi zdarzenie.</li>
<li>Od wersji 1.0.20 <strong>Analityka</strong> otrzymuje także zdarzenia dotyczące <strong>„Znajomych”</strong> (zob. sekcję 12): otwarcie ekranu „Znajomi” (czy masz profil i ilu masz znajomych); wysłanie i przyjęcie zaproszenia (w jaki sposób, ilu masz znajomych i czy nick znajomego był od razu widoczny); usunięcie znajomego (ilu znajomych zostało); zablokowanie i odblokowanie znajomego (ilu masz znajomych); utworzenie profilu; usunięcie profilu. <strong>Prezenty i psikusy między znajomymi</strong>: wysłanie prezentu (Słoneczko czy Chmurka i czy był odpowiedzią na przesyłkę od tej osoby); otwarcie prezentu (jaki i ile godzin czekał); wysłanie psikusa (jaki, o ile poziomów jesteś przed znajomym albo za nim i czy był odpowiedzią); pojawienie się psikusa na Twojej mapie (jaki, ile godzin czekał i na którym poziomie); zdjęcie psikusa (jaki; jak: rozwiązaną łamigłówką, talizmanem, po upływie czasu czy przez blokadę; po ilu minutach i ile etapów łamigłówki było już ukończonych); przesyłka, która nie dotarła do znajomego (prezent czy psikus i dlaczego: blokada, starsza wersja gry, upływ terminu albo inny powód). <strong>Naklejki</strong>: naklejka podarowana znajomemu przyciskiem <em>Podaruj naklejkę</em> i naklejka przyjęta od znajomego (która). Te zdarzenia nie zawierają nicków.</li>
<li><strong>Crashlytics</strong> po awarii otrzymuje raport: stan techniczny aplikacji, ślad stosu, model urządzenia i wersję systemu oraz identyfikator instalacji Crashlytics.</li>
<li><strong>Remote Config</strong> pobiera ustawienia gry i wysyła kraj, język, strefę czasową, wersję aplikacji i systemu oraz identyfikator instalacji Firebase.</li>
<li><strong>Rekordy poziomów bez nazwisk.</strong> Raz dziennie na podstawie statystyk wszystkich graczy obliczamy dla każdego poziomu najlepszy czas oraz czasy wyznaczające najlepsze 10 % i najlepsze 25 %. Liczą się tylko pierwsze wygrane bez podpowiedzi, niemożliwie szybkie czasy są odrzucane, a gracze z Polski i USA (twórca i testerzy) nie są uwzględniani. Do gry przez Remote Config trafiają tylko te wartości dla każdego poziomu i liczba graczy — bez imion i bez danych poszczególnych graczy. Gra porównuje z nimi Twój własny czas na Twoim telefonie.</li>
</ul>
<p>Zdarzenia techniczne pokazują, jak szybko gra uruchamia się i ładuje na różnych telefonach i czy start się nie zawiesza. Pierwsze trzy są wysyłane raz na uruchomienie, ostatnie dwa — tylko gdy coś pójdzie nie tak; jak wszystkie statystyki, tylko wtedy, gdy statystyki są włączone:</p>
<ul>
<li><code>boot_ready</code> — gra jest gotowa po uruchomieniu: <code>total_ms</code> i <code>process_ms</code> (czas do gotowości liczony od różnych punktów startu), <code>consent</code> (jak zakończył się krok zgody), <code>att</code> (status zgody na śledzenie na iPhonie), <code>first_launch</code> (czy to pierwsze uruchomienie po instalacji), <code>renderer</code>, <code>renderer_reason</code> i <code>renderer_boot_failed</code> (jakiego sposobu renderowania grafiki używa gra, dlaczego właśnie tego i czy jego uruchomienie się nie powiodło), a także jak długo poszczególne etapy startu, np. okno zgody, zatrzymały ekran startowy.</li>
<li><code>perf_session</code> — szybkość ładowania: <code>ready_ms</code> (do pierwszej klatki gry), <code>cold_ms</code> (aż ekran startowy zniknie i można grać), <code>load_n</code>, <code>load_max_ms</code> i <code>load_med_ms</code> (liczba ładowań poziomów, najdłuższe i medianowe ładowanie), <code>hitch_ms</code> i <code>hitch_n</code> (najdłuższa klatka i liczba bardzo długich klatek), <code>dur_s</code> (ile sekund gra była aktywna), <code>held</code> (czy start zatrzymało okno, np. formularz zgody), <code>first</code> (pierwsze uruchomienie), <code>model</code> (model telefonu), <code>gpu</code> (układ graficzny), <code>api</code> (graficzne API), <code>reason</code> (dlaczego raport został wysłany) i <code>pm_v</code> (wersja formatu raportu). Czasy są zaokrąglane w dół do stałych progów, więc są przybliżone; −1 oznacza, że do danego etapu nie doszło.</li>
<li><code>startup_revealed</code> — ekran startowy zniknął i gra jest w Twoich rękach: <code>cold_ms</code> i <code>ready_ms</code> (czas od startu silnika gry do zniknięcia ekranu startowego i do przygotowania gry), <code>held_consent_ms</code>, <code>held_att_ms</code> i <code>progrev_ms</code> (jak długo ekran startowy zatrzymały formularz zgody, prośba o zgodę na śledzenie i przygotowanie grafiki; 0 — nie zatrzymały), <code>first_launch</code> (czy to pierwsze uruchomienie po instalacji), <code>consent</code> (jak zakończył się krok zgody), <code>att</code> (status zgody na śledzenie na iPhonie) i <code>gpu</code> (układ graficzny). Czasy są zaokrąglane w dół do tych samych stałych progów co w <code>perf_session</code>, więc są przybliżone. Od wersji 1.0.18 zawiera też <code>net</code> i <code>net_ms</code>: czy nasza strona odpowiedziała na zapytanie gry o czas (zob. sekcja 6) i po ilu milisekundach; te same dwie wartości dodajemy do zdarzenia informującego, że filmik za nagrodę się nie wczytał. Opisują one tylko to zapytanie, a nie Ciebie, i pomagają nam odróżnić telefon bez internetu od braku dostępnej reklamy.</li>
<li><code>boot_stuck</code> — ekran startowy się zawiesił: <code>gates</code> (które etapy startu, np. formularz zgody, się nie zakończyły).</li>
<li><code>remote_config_fetch_failed</code> — nie udało się pobrać ustawień gry z Remote Config: <code>code</code> i <code>reason</code> (błąd) oraz <code>since_start_ms</code> (milisekundy od uruchomienia).</li>
</ul>
<p>Google przetwarza te dane w naszym imieniu. Dane analityczne i raporty awarii są przechowywane tylko tak długo, jak to potrzebne, aby zrozumieć, jak gra jest używana, i naprawiać błędy, a następnie są automatycznie usuwane zgodnie z art. 5 ust. 1 lit. e RODO. Zobacz <a href="https://firebase.google.com/support/privacy" rel="noopener">Prywatność i bezpieczeństwo w Firebase</a>.</p>
<h2 id="purchases">5. Zakup „Pełna wersja bez reklam”</h2>
<p>Koselig oferuje jeden opcjonalny zakup w aplikacji — <strong>„Pełna wersja bez reklam”</strong> (produkt <code>koselig.no_ads</code>; od wersji 1.0.20 nazywa się „Edycja Kolekcjonerska”, a we wcześniejszych wersjach gry — „Bez reklam”). Od razu otwiera wszystkie poziomy i finał, a podpowiedzi, sprawdzanie „Impas?” i prezent dnia działają z nim bez filmów. Obsługuje go w całości <strong>Apple App Store</strong> lub <strong>Google Play</strong>. Nie otrzymujemy Twojego imienia, karty ani danych płatniczych. Aplikacja dostaje od sklepu tylko potwierdzenie, że zakup jest Twój, i zapisuje to na urządzeniu. Od wersji 1.0.20 informacja, że masz zakup, jest zapisywana także razem z Twoim postępem w grze, dlatego trafia do Twojej kopii w iCloud lub Google Play Games, jeśli z niej korzystasz (sekcja 1). Jeśli korzystasz ze „Znajomych”, znajomi też widzą, że masz ten zakup: Twój bohater nosi strój „Świetlik” (sekcja 12). Zobacz <a href="https://www.apple.com/legal/privacy/" rel="noopener">politykę prywatności Apple</a> i <a href="https://policies.google.com/privacy" rel="noopener">politykę prywatności Google</a>.</p>

<h2 id="no">6. Czego nie robimy</h2>
<ul>
<li>Nie ma kont Koselig ani logowania u nas; jedyną funkcją społecznościową są „Znajomi” (sekcja 12), bez kont, czatu i publicznych rankingów; Google Play Games na Androidzie służy wyłącznie do zapisów w chmurze, a na iPhonie zapisy w chmurze trafiają do iCloud, bez Game Center.</li>
<li>Nie śledzimy Cię w aplikacjach ani na stronach innych firm.</li>
<li>Gra nie ma dostępu do kontaktów, zdjęć, aparatu, mikrofonu ani dokładnej lokalizacji.</li>
<li>Nie sprzedajemy danych osobowych i nie używamy ich do niczego poza tym, co tu opisano.</li>
</ul>
<p>Aplikacja korzysta z internetu do reklam, statystyk i raportów awarii, zakupu, zapisów w chmurze (na iPhonie iCloud, na Androidzie Google Play Games) oraz — jeśli je włączysz — „Znajomych” (zob. sekcję 12). Na Androidzie deklaruje tylko te uprawnienia: internet i stan sieci; wibracje jako informację dotykową; zakupy w Google Play i weryfikację licencji; identyfikator reklamowy (Google i Privacy Sandbox); powiadomienia oraz ponowne ustawienie zaplanowanego przypomnienia po ponownym uruchomieniu telefonu. Pozostałe to techniczne uprawnienia SDK: zadania w tle (WorkManager: blokada uśpienia i usługa pierwszoplanowa), podstawowy stan telefonu oraz źródło instalacji dla Google Play i reklam.</p>
<p><strong>Przypomnienia.</strong> Jeśli się zgodzisz, Koselig pokaże przypomnienie o 18:00 według czasu Twojego telefonu: że na mapie czeka nowy poziom, że czeka na Ciebie prezent dnia albo, gdy przejdziesz wszystkie 24 poziomy, że czeka nowy poziom dnia. Najpierw gra pyta Cię we własnym oknie i dopiero potem prosi telefon o zgodę na powiadomienia; jeśli odmówisz, nie pyta ponownie. Przypomnienia możesz w każdej chwili wyłączyć w grze (<em>Ustawienia → Przypomnienia</em>) lub w ustawieniach telefonu. Przypomnienie ustawia na telefonie sama gra: nic nie jest wysyłane z naszych serwerów ani z Firebase, nie powstaje token push, a Twój wybór jest zapisany tylko na telefonie.</p>
<p>Aby nowy poziom dnia i prezent dnia liczyły się według prawdziwego dnia kalendarzowego, gra przy uruchomieniu i po powrocie do niej pyta naszą stronę coffeebeansstudio.eu o aktualny czas. Z odpowiedzi brana jest tylko data i godzina; zapytanie nie zawiera danych z gry ani identyfikatorów. Jak każde wejście na stronę, ujawnia ono Twój adres IP dostawcom naszej strony (GitHub Pages i Cloudflare, zob. sekcję 11).</p>
<p><strong>Zapowiedzi nowej wersji.</strong> Od wersji 1.0.18 gra przy uruchomieniu i po powrocie do niej pobiera też z naszej strony plik <code>coffeebeansstudio.eu/koselig/anonsy.json</code>, nie częściej niż raz na godzinę. Plik mówi grze, czy wyszła nowa wersja i co w niej nowego; wtedy gra może raz pokazać na mapie baner z przyciskiem <em>Aktualizuj</em>, który otwiera stronę gry w App Store lub Google Play, a po aktualizacji — raz okno „Co nowego”. Zapytanie nie zawiera danych z gry ani identyfikatorów. Jak każde wejście na stronę, ujawnia ono Twój adres IP dostawcom naszej strony (GitHub Pages i Cloudflare, zob. sekcję 11).</p><p><strong>Powiadomienie o nowej wersji.</strong> Jeśli zezwoliłeś na przypomnienia, telefon może mniej więcej raz na dobę sprawdzać ten sam plik w tle, gdy gra nie jest otwarta: na Androidzie przez WorkManager, gdy jest połączenie z siecią, na iPhonie przez Odświeżanie w tle, gdy pozwala na to iOS. Jeśli wyszła nowa wersja, dostaniesz o niej powiadomienie, tylko w ciągu dnia (od 10:00 do 17:00 według czasu Twojego telefonu); tego dnia nie dostaniesz wieczornego przypomnienia. Poza tym, gdy wychodzisz z gry, może ona sama ustawić na telefonie to powiadomienie na 18:00 następnego dnia, zamiast przypomnienia z tego wieczoru. O każdej nowej wersji dostaniesz najwyżej jedno powiadomienie i najwyżej jedno takie powiadomienie dziennie. Sprawdzenie nie wysyła nic poza zapytaniem o plik, a powiadomienie ustawia się na telefonie i nie przychodzi z naszych serwerów. Wyłączysz je w grze (<em>Ustawienia → Przypomnienia</em>) lub w ustawieniach powiadomień telefonu (na Androidzie możesz też wyłączyć tylko kategorię „Nowe wersje”); na iPhonie możesz też wyłączyć Odświeżanie w tle dla Koselig.</p><p><strong>Przechylanie telefonu.</strong> Od wersji 1.0.18 mapa reaguje na przechylanie telefonu: choinki lekko się przesuwają, co daje wrażenie głębi. W tym celu, gdy mapa jest na ekranie, gra korzysta z czujnika ruchu telefonu (czujnika grawitacji). Jego odczyty służą tylko na telefonie do przesuwania obrazu; nie są zapisywane ani nigdzie wysyłane, także do Analityki.</p>
<p>Jeśli gra poprosi o ocenę, korzysta z <strong>Google Play In-App Review</strong> albo okna oceny Apple <strong>StoreKit</strong>. Okno wyświetlają i obsługują Google lub Apple; nie dowiadujemy się, czy gra została oceniona ani na ile.</p>

<h2 id="children">7. Dzieci</h2>
<p>Koselig to łamigłówka dla ogólnej publiczności. Nie jest przeznaczona dla dzieci poniżej 16 lat (w Polsce zgodę na przetwarzanie swoich danych można wyrazić samodzielnie od 16. roku życia) i nie należy do kategorii dziecięcych. Reklamy w Koselig nie są skonfigurowane jako skierowane do dzieci. Świadomie nie zbieramy danych osobowych dzieci poniżej 16 lat. Jeśli uważasz, że dziecko przekazało nam takie dane, napisz — usuniemy je.</p>

<h2 id="legal">8. Podstawy prawne (RODO)</h2>
<ul>
<li><strong>Zgoda</strong> (art. 6 ust. 1 lit. a RODO; przy przechowywaniu i odczycie informacji na urządzeniu — także art. 5 ust. 3 dyrektywy ePrivacy) — reklamy spersonalizowane oraz przechowywanie i odczyt informacji na urządzeniu tam, gdzie wymagana jest zgoda; w EOG, Wielkiej Brytanii i Szwajcarii także statystyki gry (analityka), raporty awarii i ustawienia gry przez Remote Config.</li>
<li><strong>Prawnie uzasadniony interes</strong> (art. 6 ust. 1 lit. f) — reklamy niespersonalizowane finansujące rozwój gry, pomiar reklam i zapobieganie oszustwom.</li>
<li><strong>Prawnie uzasadniony interes</strong> (art. 6 ust. 1 lit. f) — poza EOG, Wielką Brytanią i Szwajcarią statystyki gry, raporty awarii i ustawienia gry przez Remote Config, aby naprawiać i ulepszać grę. Sprzeciw wobec statystyk i raportów awarii możesz wyrazić w każdej chwili przełącznikiem <em>Statystyki</em>.</li>
<li><strong>Umowa</strong> (art. 6 ust. 1 lit. b) — dostarczenie i przywrócenie zakupu „Pełna wersja bez reklam”.</li>
<li><strong>Umowa</strong> (art. 6 ust. 1 lit. b) — „Znajomi”: Twój profil oraz to, co pokazujesz i wysyłasz znajomym. Bez tych danych nie moglibyśmy udostępnić Ci funkcji, którą sam(a) włączasz. To, co jest w tym celu zapisane na telefonie, jest ściśle niezbędne do działania funkcji, dlatego nie wymaga zgody (wyjątek z art. 5 ust. 3 dyrektywy ePrivacy).</li>
<li><strong>Prawnie uzasadniony interes</strong> (art. 6 ust. 1 lit. f) — bezpieczeństwo „Znajomych”, ochrona przed nadużyciami i rozpatrywanie zgłoszeń dotyczących nicków.</li>
</ul>
<p>Google jest niezależnym administratorem danych zbieranych przez swój SDK reklamowy. Google przetwarza dane „Znajomych” w naszym imieniu, jako podmiot przetwarzający; to, co pokazujesz znajomym, jest przechowywane w UE, a dane techniczne Google może przetwarzać także w USA. Google Play Games (Android) i iCloud (iPhone) to usługi Google i Apple; Twój profil Play Games i zapisy przetwarzają one zgodnie z własnymi politykami prywatności. Google i Apple mogą przetwarzać dane poza Europejskim Obszarem Gospodarczym; takie przekazywanie opiera się na ramach EU–US Data Privacy Framework oraz standardowych klauzulach umownych Google i Apple.</p>

<h2 id="retention">9. Jak długo przechowujemy dane</h2>
<p>Dane na urządzeniu pozostają tam do usunięcia aplikacji. Kopia postępu w iCloud pozostaje na Twoim koncie iCloud. Kopia w Google Play Games pozostaje na Twoim koncie Google, dopóki jej nie usuniesz. Dane „Znajomych” są przechowywane na serwerze najwyżej 30 dni od ostatniego uruchomienia gry, a potem usuwane. Dane techniczne, bez których „Znajomi” nie działają, są przechowywane, dopóki nie użyjesz <em>Usuń mój profil</em>. Na telefonie dane „Znajomych” pozostają, dopóki nie użyjesz <em>Usuń mój profil</em> lub nie usuniesz aplikacji, a w kopii w chmurze — dopóki nie użyjesz <em>Usuń mój profil</em>. Dane analityczne i raporty awarii są przechowywane tylko tak długo, jak to potrzebne, aby zrozumieć, jak gra jest używana, i naprawiać błędy, a następnie są automatycznie usuwane zgodnie z art. 5 ust. 1 lit. e RODO. Dane reklamowe zebrane przez Google są przechowywane zgodnie z zasadami Google. Jeśli do nas napiszesz, przechowujemy Twój e-mail tak długo, jak to potrzebne do odpowiedzi i rozwiązania sprawy.</p>

<h2 id="rights">10. Twoje prawa</h2>
<p>Masz prawo dostępu do swoich danych, ich sprostowania i usunięcia, ograniczenia przetwarzania, sprzeciwu, przenoszenia danych oraz wycofania zgody w dowolnym momencie. Prawa te określają art. 15–21 RODO (prawo do usunięcia danych — <a href="https://eur-lex.europa.eu/legal-content/PL/TXT/?uri=CELEX:32016R0679" rel="noopener">art. 17</a>), a prawo do wycofania zgody — art. 7 ust. 3 RODO. Poza zaszyfrowanymi wpisami „Znajomych” (sekcja 12), których nie możemy odczytać, nie przechowujemy danych gry na serwerach. Aby usunąć swoje dane, skorzystaj z kroków na <a href="{R}pl/koselig/delete-data/">stronie o usuwaniu danych</a> (w grze otwiera ją pozycja <strong>Ustawienia → Usuń moje dane</strong>): usuń aplikację, usuń kopię w profilu Google Play Games, a na iPhonie zatrzymaj kopiowanie do iCloud w ustawieniach iOS. Jeśli korzystasz ze „Znajomych”, usuń te dane przyciskiem <em>Usuń mój profil</em> w „Znajomych”; pozycja <strong>Ustawienia → Usuń moje dane</strong> najpierw zaproponuje właśnie to. Po adresie e-mail nie znajdziemy danych „Znajomych”: nie są powiązane z Twoim e-mailem, Apple ID ani kontem Google (art. 11 RODO). Są też usuwane same, najpóźniej 30 dni po ostatnim uruchomieniu gry (sekcja 12). W grze pozycja <strong>Ustawienia → Zresetuj moje statystyki</strong> usuwa statystyki i niewysłane raporty awarii zapisane na urządzeniu, a nowe statystyki nie są już powiązane z poprzednimi. Już wysłane statystyki nie są powiązane z Tobą i są usuwane automatycznie, jak opisano w sekcji 9; możesz też poprosić nas e-mailem o ich usunięcie, ale skoro nie są powiązane z Tobą, zwykle nie jesteśmy w stanie ustalić, które dane są Twoje (art. 11 RODO). Żądania dotyczące danych reklamowych kieruj do Google przez powyższe linki. Zawsze możesz napisać do nas: <a href="mailto:{EMAIL}">{EMAIL}</a>; odpowiadamy w ciągu miesiąca. Masz też prawo wnieść skargę do <a href="https://uodo.gov.pl/" rel="noopener">Prezesa Urzędu Ochrony Danych Osobowych (UODO)</a> lub do organu nadzorczego w swoim kraju.</p>

<h2 id="website">11. Ta strona</h2>
<p>coffeebeansstudio.eu to strona statyczna. Nie używa <strong>plików cookie, analityki ani zewnętrznych czcionek i skryptów</strong>. Jest hostowana w <strong>GitHub Pages</strong> (GitHub, Inc.), a do Ciebie trafia przez <strong>Cloudflare</strong>, który obsługuje DNS domeny i dostarcza strony. Ci dostawcy mogą przetwarzać Twój adres IP i dane techniczne żądań w logach serwerów w celach bezpieczeństwa i dostarczania strony. Zobacz <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement" rel="noopener">oświadczenie GitHub o prywatności</a> i <a href="https://www.cloudflare.com/privacypolicy/" rel="noopener">politykę prywatności Cloudflare</a>.</p>

<h2 id="friends">12. Znajomi</h2>
<p><strong>Co to jest.</strong> Od wersji 1.0.20 możesz dodać do 20 znajomych przez zaproszenie i widzieć, jak daleko zaszli. Nie zakładasz konta, nie ma czatu, publicznych rankingów ani wyszukiwania obcych osób. „Znajomi” są wyłączeni, dopóki sam nie utworzysz profilu: wybierasz nick i bohatera. Nick wymyślasz samodzielnie: nie musisz podawać prawdziwego imienia i nie prosimy o nie.</p>
<p><strong>Co widzą znajomi.</strong> Twój nick, bohatera, liczbę ukończonych poziomów i gwiazdki. Twój bohater jest ubrany tak jak Twój chłopiec, a jeśli masz zakup „Pełna wersja bez reklam” — w strój „Świetlik”. Znajomy widzi też, których naklejek jeszcze nie masz (żeby mógł Ci którąś podarować), oraz prezenty, psikusy i naklejki, które mu wysyłasz. Nic więcej. Nick ma od 1 do 16 znaków; gra nie przyjmuje w nim adresów e-mail, linków ani numerów telefonów.</p>
<p><strong>Co jest przechowywane na serwerze.</strong> To, co widzą znajomi: nick, bohater i jego strój, ukończone poziomy i gwiazdki, informacja, czy masz pełną wersję, naklejki, data ostatniej wygranej oraz prezenty i psikusy, które wysyłasz. Wszystko to jest chronione szyfrowaniem end-to-end i przechowywane w UE na serwerach Google: mogą to odczytać tylko Twoi znajomi — ani my, ani Google. Aby funkcja działała i była bezpieczna, Google przetwarza w naszym imieniu także dane techniczne: adres IP, identyfikatory techniczne oraz informacje o aplikacji i urządzeniu, również w USA; na iPhonie część tych informacji otrzymuje Apple. Nie służą one do reklam ani statystyk.</p>
<p><strong>O co nie prosimy.</strong> O prawdziwe imię i nazwisko, e-mail, numer telefonu, adres ani lokalizację.</p>
<p><strong>Zaproszenia.</strong> Wysyłaj zaproszenie tylko osobie, którą chcesz zaprosić: kto je dostanie, zobaczy Twój nick, poziomy, gwiazdki i bohatera i może dołączyć do Twoich znajomych. Gra odczytuje schowek tylko wtedy, gdy sam(a) naciśniesz przycisk wklejania, i bierze z niego tylko zaproszenie.</p>
<p><strong>Gdzie jeszcze są przechowywane dane.</strong> Na telefonie i w kopii gry w chmurze (na iPhonie iCloud, na Androidzie Google Play Games) są Twój profil, lista znajomych, to, co ostatnio od nich przyszło, lista zablokowanych oraz prezenty, psikusy i naklejki — żeby znajomi wrócili po ponownej instalacji i na nowym telefonie. Tę kopię przechowuje Apple lub Google na Twoim koncie; my jej nie odczytujemy. Jeśli nadasz znajomemu własny podpis, widzisz go tylko Ty.</p>
<p><strong>Terminy.</strong> Dane „Znajomych” są przechowywane na serwerze najwyżej 30 dni od ostatniego uruchomienia gry, a potem usuwane. Dane techniczne, bez których „Znajomi” nie działają, są przechowywane, dopóki nie użyjesz <em>Usuń mój profil</em>. Jeśli od znajomego przez 30 dni nic nie przyjdzie, zniknie on z Twojej listy; gdy wróci, dodajcie się ponownie. Jeśli usuwasz grę na dobre, najpierw naciśnij w „Znajomych” <em>Usuń mój profil</em>.</p>
<p><strong>Co możesz zrobić.</strong></p>
<ul>
<li><em>Usuń mój profil</em> (w „Znajomych”; pozycja <em>Ustawienia → Usuń moje dane</em> też najpierw to proponuje): usuwa Twoje dane „Znajomych” z serwera, z telefonu i z kopii w chmurze; pozostałości techniczne, których nie da się już odczytać, są usuwane w ciągu 30 dni. Bez internetu usuwanie dokończy się przy następnym uruchomieniu gry z siecią. Znajomi przestaną Cię widzieć. Postęp w grze i otrzymane naklejki zostają.</li>
<li><em>Usuń ze znajomych</em>: ta osoba nie dostaje już wieści od Ciebie. Pozostali znajomi zostają.</li>
<li><em>Zablokuj</em>: prezenty, psikusy i naklejki między Wami są wyłączone po obu stronach; nadal widzicie swoje postępy. <em>Odblokuj</em> znajdziesz w tym samym miejscu.</li>
<li><em>Zgłoś nick</em>: otwiera e-mail do nas z nickiem znajomego i danymi, których potrzebujemy, by rozpatrzyć zgłoszenie. Taki e-mail traktujemy jak każdą wiadomość do nas: widzimy Twój adres, odpowiadamy, a na prośbę usuwamy wiadomość.</li>
<li><em>Zmień kod</em>: stare zaproszenia od razu przestają działać; znajomi zostają.</li>
</ul>
<p>Ważne: to, co telefon znajomego już otrzymał, zostaje na nim, dopóki znajomy Cię nie usunie, a od wersji 1.0.21 najwyżej 30 dni bez wieści od Ciebie. Nie mamy dostępu do cudzego telefonu.</p>
<p><strong>Kraje.</strong> W niektórych krajach „Znajomych” nie ma: gra nie pokazuje przycisku i nie wysyła zapytań. Kraj jest ustalany na podstawie kraju Twojego konta App Store lub Google Play, a jeśli to niemożliwe — na podstawie regionu ustawionego w telefonie. Adres IP nie jest do tego używany.</p>

<h2 id="changes">13. Zmiany</h2>
<p>Jeśli aplikacja zacznie robić z danymi coś nowego — np. pojawi się inna sieć reklamowa lub analityka — zaktualizujemy tę stronę, zanim zmiana trafi do aplikacji, i zmienimy datę poniżej.</p>
""",
    t_title="Warunki korzystania — Coffee Beans Studio",
    t_desc="Krótkie i uczciwe warunki dla Koselig i innych gier Coffee Beans Studio.",
    t_h1="Warunki korzystania",
    t_sub="Koselig i inne gry Coffee Beans Studio",
    terms_html="""
<p class="note">Wiążąca jest wersja <a href="{R}terms/">angielska</a>. To tłumaczenie dla wygody.</p>
<p>Te warunki obowiązują, gdy korzystasz z <strong>Koselig</strong> lub innej gry <strong>Coffee Beans Studio</strong> (Dzmitry Kurtsikau, Polska). Grając, akceptujesz je. Są krótkie celowo.</p>
<h2>1. Gra</h2>
<p>Udzielamy Ci osobistego, niewyłącznego i nieprzenoszalnego prawa do instalowania naszych gier na swoich urządzeniach i grania w nie do celów niekomercyjnych. Prosimy nie kopiować, nie odsprzedawać, nie dekompilować i nie rozpowszechniać gry ani jej grafiki, poza przypadkami dozwolonymi przez prawo.</p>
<h2>2. Sklepy</h2>
<p>Gry pobierasz z Apple App Store lub Google Play i obowiązują też ich warunki. Dla aplikacji z App Store dodatkowo obowiązuje <a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/" rel="noopener">standardowa umowa licencyjna Apple</a>. Apple i Google nie odpowiadają za grę ani jej wsparcie.</p>
<h2>3. Reklamy i zakup „Pełna wersja bez reklam”</h2>
<p>Pobranie Koselig nic nie kosztuje. Krótki film z nagrodą gra pokazuje tylko wtedy, gdy sam go wybierzesz: za podpowiedź lub sprawdzenie „Impas?”, za pominięcie poziomu, za prezent dnia albo żeby od razu otworzyć następny poziom. Bez zakupu po pierwszych poziomach każdego dnia otwiera się jeden nowy poziom, a za film — od razu. Reklamy dostarcza Google AdMob; nie kontrolujemy ich treści i nie odpowiadamy za reklamowane produkty osób trzecich.</p>
<p>„Pełna wersja bez reklam” (od wersji 1.0.20 „Edycja Kolekcjonerska”, we wcześniejszych wersjach „Bez reklam”) to jednorazowy, trwały zakup. Od razu otwiera wszystkie poziomy i finał, a podpowiedzi, sprawdzanie „Impas?” i prezent dnia działają z nim bez filmów; liczba podpowiedzi i sprawdzeń na poziom się nie zmienia. Cenę pokazuje sklep przed zapłatą. Płatności, zwroty i anulowania obsługuje Apple lub Google na swoich zasadach. Zakup jest przypisany do Twojego Apple ID lub konta Google i można go przywrócić po ponownej instalacji (Ustawienia → <em>Przywróć</em>).</p>
<h2>4. Postęp</h2>
<p>Postęp jest zapisywany na Twoim urządzeniu, a na iPhonie także w Twoim własnym iCloud; na Androidzie także w Google Play Games, jeśli zalogowano się do tej usługi. Jeśli usuniesz aplikację lub stracisz urządzenie, nie odzyskamy go; może wrócić z iCloud na iPhonie lub z Google Play Games na Androidzie.</p>
<h2>5. Znajomi</h2>
<p>„Znajomi” to funkcja dobrowolna i nie jest dostępna we wszystkich krajach. Twój nick widzą Twoi znajomi, więc wybierz taki, który nikogo nie obraża, nikomu nie grozi i nie służy do podszywania się pod innych; gra nie przyjmuje w nicku linków, adresów e-mail ani długich liczb i odfiltrowuje obraźliwe słowa. Nie używaj nicków, prezentów ani psikusów, aby kogokolwiek nękać lub zastraszać. Na wizytówce każdego znajomego są <em>Zablokuj</em> (koniec prezentów i psikusów między Wami), <em>Usuń ze znajomych</em> i <em>Zgłoś nick</em> — ta opcja otwiera e-mail do nas ze zgłoszeniem tego nicku. Możemy zmienić lub wyłączyć funkcję „Znajomi”.</p>

<h2>6. Zmiany i dostępność</h2>
<p>Możemy aktualizować grę — dodawać, zmieniać i usuwać poziomy i funkcje — i możemy przestać ją oferować. Staramy się, żeby wszystko działało, ale nie obiecujemy, że gra zawsze będzie dostępna i wolna od błędów.</p>
<h2>7. Odpowiedzialność</h2>
<p>Gra jest udostępniana „tak jak jest”. W granicach dozwolonych przez prawo nie odpowiadamy za szkody pośrednie ani utratę danych. Nic tutaj nie ogranicza odpowiedzialności, której prawo nie pozwala ograniczyć, ani Twoich praw konsumenta wynikających z prawa Twojego kraju.</p>
<h2>8. Prawo</h2>
<p>Warunki podlegają prawu polskiemu. Jeśli jesteś konsumentem, zachowujesz ochronę bezwzględnie obowiązujących przepisów kraju, w którym mieszkasz.</p>
<h2>9. Kontakt</h2>
<p>Pytania i reklamacje: <a href="mailto:{EMAIL}">{EMAIL}</a>. Jak traktujemy dane — w <a href="{R}pl/privacy/">polityce prywatności</a>.</p>
""",
    s_title="Pomoc — Coffee Beans Studio",
    s_desc="Pomoc w Koselig: przywracanie zakupu „Pełna wersja bez reklam”, zaczynanie poziomu od nowa, zmiana języka, zgoda na reklamy i usuwanie danych.",
    s_h1="Pomoc",
    s_sub="Czytamy każdą wiadomość",
    s_mail_h="Napisz do nas",
    s_mail_p="Podaj model telefonu, wersję gry i co się stało. Zrzut ekranu bardzo pomaga.",
    s_faq_h="Pytania",
    faq=[
        ('Jak przywrócić zakup „Pełna wersja bez reklam”?', 'Stuknij ☰ w prawym górnym rogu, aby otworzyć Ustawienia, a potem stuknij <em>„Przywróć”</em> przy <em>„Pełna wersja bez reklam”</em> (od wersji 1.0.20 — <em>„Edycja Kolekcjonerska”</em>). Użyj tego samego Apple ID lub konta Google, na którym kupiłeś. Gra sprawdza zakup w sklepie przy każdym uruchomieniu, więc po ponownej instalacji wraca on sam, gdy tylko sklep odpowie.'),
        ('Jak zacząć poziom od nowa?', 'W Ustawieniach stuknij <em>„Zagraj poziom od nowa”</em>, a potem <em>„Na pewno? Dotknij ponownie”</em>, aby potwierdzić. Zresetuje to bieżący poziom. Aby skasować wszystko — postęp i ustawienia — usuń aplikację.'),
        ('Jak zmienić język?', 'Ustawienia → <em>„Język”</em>. Koselig mówi po polsku, angielsku, hiszpańsku, niemiecku, francusku, włosku i rosyjsku. <em>„Systemowy”</em> to język telefonu.'),
        ('Kiedy gra pokazuje reklamy?', 'Tylko gdy sam wybierzesz krótki film: za podpowiedź lub sprawdzenie <em>„Impas?”</em>, za pominięcie poziomu, za prezent dnia albo żeby od razu otworzyć następny poziom. Nie ma banerów ani wyskakujących reklam. Po zakupie <em>„Pełna wersja bez reklam”</em> filmów nie ma wcale.'),
        ('Jak zmienić zgodę na reklamy?', 'W Ustawieniach dotknij <em>„Zmień”</em> obok <em>„Reklamy i dane”</em> — formularz zgody Google otworzy się ponownie. Pozycja jest widoczna tam, gdzie obowiązują zasady zgody.'),
        ('Czy mogę zapisać układ i do niego wrócić?', 'Tak. W Ustawieniach, w sekcji <em>„Zapisy”</em>, są trzy miejsca: <em>„Zapisz”</em> zachowuje bieżący układ, <em>„Wczytaj”</em> go przywraca.'),
        ('Czym jest „Poziom dnia”?', 'Gdy ułożysz wszystkie 24 poziomy zimowej ścieżki, na mapie zapali się domek. Co dzień czeka w nim nowy poziom na dużej tacce 8×8. Jego trudność zależy od tego, jak szła ci ścieżka, i nigdy nie jest niższa niż na jej końcu. Jeśli nie ułożysz go dziś, ten sam poziom poczeka do jutra.'),
        ('Jak zdobyć stół „Las”?', 'Otwórz <em>„Prezent dnia”</em> w trzech różnych dniach — niekoniecznie pod rząd. Trzeciego dnia w pudełku będzie stół <em>„Las”</em>, a twoja tacka od razu się na nim znajdzie. Po zakupie <em>„Pełna wersja bez reklam”</em> stół jest twój od razu.'),
        ('Jak wyłączyć powiadomienie o nowej wersji?', 'Przychodzi tylko wtedy, gdy pozwolisz na przypomnienia. Otwórz Ustawienia gry (☰) i wyłącz <em>„Przypomnienia”</em> — wyłączą się wtedy też inne przypomnienia gry. Możesz też wyłączyć powiadomienia Koselig w ustawieniach telefonu.'),
    ],
    s_del_h="Usuwanie danych",
    s_del_p="Koselig nie ma kont. Postęp jest zapisany na urządzeniu, a na iPhonie także w Twoim iCloud, na Androidzie — w Google Play Games, jeśli zalogowano się do tej usługi. Aby go usunąć, usuń aplikację, a na Androidzie także dane Koselig w profilu Play Games; pozycja <em>Ustawienia → Usuń moje dane</em> w grze otwiera <a href=\"{R}pl/koselig/delete-data/\">stronę o usuwaniu danych</a> ze wszystkimi krokami, także dla iCloud. Statystyki wyłącza pozycja <em>Statystyki</em> w ustawieniach. Obok przełącznika <em>Statystyki</em> jest <em>Zresetuj moje statystyki</em>: usuwa statystyki i niewysłane raporty awarii zapisane na urządzeniu, a nowe statystyki nie są już powiązane z poprzednimi. Już wysłane statystyki nie są powiązane z Tobą i są usuwane automatycznie po upływie <a href=\"{R}pl/koselig/privacy/#retention\">okresu przechowywania</a>.",
    d_title="Usuwanie danych — Koselig",
    d_desc="Jak usunąć dane gry Koselig: aplikacja na telefonie, kopie w iCloud i Google Play Games, statystyki i raporty awarii, dane reklamowe.",
    d_h1="Usuwanie danych",
    d_sub="Koselig, Coffee Beans Studio",
    delete_html="""
<p><strong>Koselig</strong> nie ma kont, więc nie ma konta do usunięcia. Nie przechowujemy Twojego postępu na naszych serwerach. Jeśli korzystasz ze „Znajomych”, na naszym serwerze są Twoje zaszyfrowane dane „Znajomych” — jak je usunąć, opisujemy niżej.</p>
<p>W grze pozycja <em>Ustawienia → Usuń moje dane</em> otwiera tę stronę. Poniżej opisujemy, gdzie są przechowywane poszczególne dane i jak je usunąć.</p>

<h2>Dane na urządzeniu</h2>
<p>Postęp, zapisy, ustawienia, status zakupu „Pełna wersja bez reklam” i wybór dotyczący zgody na reklamy są zapisane na telefonie. <strong>Aby usunąć wszystko, usuń aplikację</strong>:</p>
<ul>
<li><strong>iPhone:</strong> przytrzymaj ikonę Koselig → <em>Usuń aplikację</em> → <em>Usuń aplikację</em>.</li>
<li><strong>Android:</strong> przytrzymaj ikonę Koselig → <em>Informacje o aplikacji</em> → <em>Odinstaluj</em> (albo <em>Pamięć → Wyczyść pamięć</em>, aby zostawić aplikację, ale skasować jej dane).</li>
</ul>
<p>Usunięcie aplikacji nie anuluje zakupu „Pełna wersja bez reklam” — należy on do Twojego Apple ID lub konta Google i można go później przywrócić.</p>
<h2>Kopia w iCloud (iPhone)</h2>
<p>Na iPhonie postęp i zapisy są też kopiowane do Twojego własnego iCloud. Tę kopię przechowuje Apple w ramach Twojego Apple ID; nie odczytujemy jej i nie możemy jej usunąć, a usunięcie aplikacji jej nie usuwa. Aby zatrzymać kopiowanie, wyłącz przełącznik Koselig w <em>Ustawienia → [Twoje imię] → iCloud → Pokaż wszystko</em>. Danymi swojego Apple ID możesz zarządzać i zażądać ich usunięcia u Apple na <a href="https://privacy.apple.com/" rel="noopener">privacy.apple.com</a>.</p>
<p>Koselig nie korzysta z Game Center: do zapisów w iCloud wystarczy Twój Apple ID.</p>
<h2>Kopia w Google Play Games (Android)</h2>
<p>Na Androidzie, jeśli zalogowano się do Google Play Games, postęp i zapisy są też kopiowane do zapisanych gier na Twoim koncie Google. Tę kopię przechowuje Google; nie możemy jej odczytać ani usunąć za Ciebie. Możesz:</p>
<ul>
<li>usunąć dane Koselig w profilu Play Games — można tam usunąć dane pojedynczej gry: <a href="https://play.google.com/games/profile" rel="noopener">play.google.com/games/profile</a>;</li>
<li>zarządzać swoimi danymi i usuwać je na <a href="https://myaccount.google.com" rel="noopener">koncie Google</a>;</li>
<li>wyłączyć kopiowanie: wyloguj się z Google Play Games na telefonie albo się nie loguj — wtedy postęp zostaje tylko na telefonie.</li>
</ul>
<p>Jeśli gra jest nadal zainstalowana, a telefon wciąż jest zalogowany do Google Play Games, przy następnej grze postęp znów zostanie skopiowany.</p>
<p>Zapisami na Twoim koncie Google lub Apple zarządzasz Ty, przez usługi Google i Apple; nie mamy do nich dostępu.</p>
<p>Jeśli Koselig jest zainstalowana także na innym urządzeniu z tym samym Apple ID lub kontem Google, to urządzenie ponownie wyśle swój postęp do chmury — usuń aplikację również tam albo wyłącz na nim kopiowanie.</p>
<h2>Znajomi</h2>
<p>Jeśli korzystasz ze „Znajomych”, usuń ich dane przyciskiem <em>Usuń mój profil</em> w „Znajomych”. Jeśli masz profil, pozycja <em>Ustawienia → Usuń moje dane</em> też najpierw to proponuje, a potem otwiera tę stronę. Od razu znikają:</p>
<ul>
<li>Twoje dane „Znajomych” na serwerze;</li>
<li>dane techniczne utworzone dla „Znajomych”; pozostałości techniczne, których nie da się już odczytać, są usuwane w ciągu 30 dni;</li>
<li>profil i listę znajomych na telefonie;</li>
<li>znajomi w kopii w chmurze (iCloud lub Google Play Games): trafia tam znacznik usunięcia, więc znajomi znikają też z drugiego urządzenia.</li>
</ul>
<p>Postęp w grze zostaje, w tym naklejki otrzymane od znajomych i zapis prezentów i psikusów (bez nicków). Jeśli nie ma internetu, usuwanie zakończy się przy następnym uruchomieniu gry z dostępem do sieci. Znajomi przestaną Cię widzieć.</p>
<p>Aby usunąć tylko jedną osobę, użyj <em>Usuń ze znajomych</em>: nie dostanie już wieści od Ciebie. To, co jej telefon już otrzymał, zostaje na nim, dopóki ta osoba Cię nie usunie, a od wersji 1.0.21 najwyżej 30 dni bez wieści od Ciebie. Nie mamy dostępu do cudzego telefonu.</p>
<p><strong>Samo usunięcie aplikacji nie kasuje od razu danych na serwerze.</strong> Dane „Znajomych” są przechowywane na serwerze najwyżej 30 dni od ostatniego uruchomienia gry, a potem usuwane. Dane techniczne, bez których „Znajomi” nie działają, są przechowywane, dopóki nie użyjesz <em>Usuń mój profil</em>. Dlatego najpierw użyj <em>Usuń mój profil</em>, a dopiero potem usuń grę.</p>
<p>Po adresie e-mail nie znajdziemy danych „Znajomych”: nie są powiązane z Twoim e-mailem, Apple ID ani kontem Google (art. 11 RODO). Dlatego może je usunąć tylko <em>Usuń mój profil</em> w grze. W razie pytań napisz do nas: <a href="mailto:{EMAIL}">{EMAIL}</a>. Więcej w sekcji 12 <a href="{R}pl/koselig/privacy/#friends">polityki prywatności</a>.</p>
<h2>Analityka i raporty awarii</h2>
<p>Statystyki i raporty awarii (Google Firebase) nie są powiązane z Twoim imieniem ani e-mailem. Aby zatrzymać ich zbieranie, wyłącz <em>Statystyki</em> w <em>Ustawieniach</em> gry (albo odmów w oknie zgody, tam gdzie jest wyświetlane). Obok przełącznika <em>Statystyki</em> jest <em>Zresetuj moje statystyki</em>: usuwa statystyki i niewysłane raporty awarii zapisane na urządzeniu, a nowe statystyki nie są już powiązane z poprzednimi. Już wysłane statystyki nie są powiązane z Tobą i są usuwane automatycznie po upływie okresu przechowywania opisanego w sekcji 9 naszej <a href="{R}pl/koselig/privacy/#retention">polityki prywatności</a>.</p>
<p>Możesz też napisać na <a href="mailto:{EMAIL}?subject=Delete%20my%20data">{EMAIL}</a> — odpowiemy w ciągu miesiąca. Statystyki nie są powiązane z Tobą, dlatego zwykle nie jesteśmy w stanie ustalić, które dane są Twoje (art. 11 RODO); wtedy napiszemy to wprost, a dane i tak zostaną usunięte automatycznie.</p>
<h2>Dane reklamowe</h2>
<p>Reklamy w Koselig dostarcza Google AdMob, a zebranymi danymi zarządza Google. Możesz:</p>
<ul>
<li>zresetować lub usunąć identyfikator wyświetlania reklam na Androidzie: <em>Ustawienia → Google → Reklamy</em>;</li>
<li>zmienić zgodę w grze: <em>Ustawienia → Reklamy i dane</em>;</li>
<li>zarządzać danymi na koncie Google: <a href="https://myadcenter.google.com/" rel="noopener">Moje centrum reklam</a> i <a href="https://myaccount.google.com/data-and-privacy" rel="noopener">Dane i prywatność</a>;</li>
<li>przeczytać, jak Google wykorzystuje dane z aplikacji: <a href="https://policies.google.com/technologies/partner-sites" rel="noopener">policies.google.com</a>.</li>
</ul>
<h2>Wiadomości do nas</h2>
<p>Jeśli do nas pisałeś i chcesz, abyśmy usunęli korespondencję, wyślij prośbę na <a href="mailto:{EMAIL}?subject=Delete%20my%20data">{EMAIL}</a> z tego samego adresu. Usuniemy ją w ciągu 30 dni i potwierdzimy.</p>
<p>Więcej: <a href="{R}pl/koselig/privacy/">polityka prywatności</a>.</p>
""",
    nf_title="Nie znaleziono strony — Coffee Beans Studio",
    nf_h1="Ta strona zgasła jak świeca",
    nf_p="Adres może być błędny albo strona została przeniesiona.",
    nf_cta="Wróć do studia",
)

# ─────────────────────────────── ESPAÑOL ───────────────────────────────
# Термины игры — колонка «es» единого источника строк игры (teksty_gen.py в репозитории игры); правовые тексты — смысл английских без изменений.
L["es"] = dict(
    name="Español", short="ES", date="25 de diciembre de 2026",
    nav_koselig="Koselig", nav_support="Soporte", skip="Saltar al contenido", lang_label="Idioma",
    foot_legal="Privacidad", foot_terms="Condiciones", foot_support="Soporte", foot_delete="Eliminar datos",
    home_title="Coffee Beans Studio — juegos independientes para móvil",
    home_desc='Coffee Beans Studio es un pequeño estudio independiente. Koselig, un acogedor rompecabezas con bandeja de madera, ya está en el App Store y en Google Play. Próximamente: BUGS: Arcade Salon, un shooter espacial retro en pantalla CRT.',
    hero_eyebrow="Coffee Beans Studio",
    hero_h1="Juegos pequeños,<br>hechos con cariño",
    hero_p='Somos Coffee Beans Studio. Nuestro primer juego, Koselig, ya está en el App Store y en Google Play; el segundo, BUGS, está en camino.',
    hero_cta="Conoce Koselig",
    hero_cta_bugs="Conoce BUGS",
    ch1_h="A fuego lento",
    ch1_p="Coffee Beans Studio es un pequeño estudio independiente. Nos importan las reglas que se aprenden en un minuto y el diseño honesto. Koselig es un rompecabezas tranquilo de madera, lino y luz de vela; BUGS es un shooter arcade luminoso dibujado con caracteres que brillan.",
    ch2_h="Koselig",
    ch2_sub="Un rompecabezas con bandeja de madera",
    ch2_p="Encaja todas las piezas en la bandeja de madera. Un camino invernal de 24 niveles va de bandejas pequeñas de 4×4 a 8×8, y un niño lleva a casa un pequeño abeto: cada nivel que resuelves le cuelga un adorno nuevo.",
    ch2_cta="Sobre el juego",
    hb_sub="Un shooter espacial retro en pantalla CRT",  # блок BUGS на главной (игра на английском; страница /bugs/ — только английская)
    hb_p="Dos shooters espaciales en un mismo terminal luminoso: 300 oleadas y 100 jefes dibujados con caracteres ASCII.",
    hb_note="iPhone y iPad · en inglés",
    # главная 02.12.2026: Koselig вышел (App Store 1.0.14), список и «Новое» — из карточки App Store 1.0.14
    hk_feats=[
        'Hasta tres estrellas en cada bandeja',
        'Pistas solo cuando las pides: comprobar la bandeja, arreglar una disposición casi correcta o colocar una pieza',
        'Siete bandejas, cuatro mesas, cinco materiales de piezas',
        'Sin banners ni anuncios emergentes',
    ],
    hk_store_alt="Consíguelo en el App Store",
    gp_store_alt='Disponible en Google Play',
    hk_store_note='iPhone, iPad y Android',
    hn_h="Novedades de Koselig",
    hn_p='Tras el nivel 24 se ilumina en el mapa una casita, y cada día te espera allí un nuevo <em>Nivel del día</em>. Una cuarta mesa, <em>Bosque</em>, con una hoguera al caer la tarde y la luna de noche. Una pista nueva, <em>Puzle</em>: trozos de una imagen en las piezas indican dónde va cada una. Y los niveles 1 a 19 ya están abiertos desde el principio.',
    word_q="koselig",
    word_def="<em>noruego</em> — acogedor, cálido, entrañable. La sensación de una vela, una manta y buena compañía.",
    end_h="Escríbenos",
    end_p="¿Preguntas, ideas o un fallo en alguno de nuestros juegos? Leemos todos los mensajes.",
    # Koselig
    k_title='Koselig — un acogedor rompecabezas con bandeja de madera para iPhone, iPad y Android',
    k_desc='Koselig es un rompecabezas tranquilo con bandeja de madera: 24 niveles en un camino invernal, hasta tres estrellas en cada bandeja, pistas solo cuando las pides y, al terminar el camino, un Nivel del día nuevo cada jornada. En el App Store y en Google Play.',
    k_eyebrow="Un juego de Coffee Beans Studio",
    k_h1="Koselig",
    k_lead="Un acogedor rompecabezas con bandeja de madera. Encaja todas las piezas en la bandeja y ayuda a un niño a llevar su arbolito a casa.",
    k_about_h="Un rompecabezas sin prisas",
    k_about_p=[
        'Koselig es un rompecabezas de madera tranquilo que parece estar sobre la mesa, delante de ti. Arrastra una pieza con el dedo, tócala para girarla, tócala dos veces para darle la vuelta y llena todas las casillas de la bandeja. Cualquier bandeja llena cuenta como victoria, y algunas esconden una solución perfecta en la que no se tocan dos piezas del mismo color.',
        'Un camino invernal iluminado por faroles recorre 24 niveles, desde bandejas pequeñas de 4×4 hasta las de 8×8. Cada capítulo primero te enseña un truco en una bandeja pequeña y luego te da un nivel para usarlo por tu cuenta. Un niño lleva a casa un pequeño abeto por el camino, y cada nivel que resuelves le cuelga un adorno nuevo.',
        'El juego nunca muestra la solución por su cuenta. Cuando te atasques, toca <em>¿Atascado?</em> y las pistas se abren una a una, de la más suave a la más fuerte: <em>¿Hay solución?</em> solo te dice si tu posición todavía puede completarse, <em>Arreglar</em> convierte una disposición casi correcta en una que puedes terminar y <em>Siguiente jugada</em> coloca una pieza en su sitio. Desde el nivel 7 también está <em>Puzle</em>: trozos de una imagen en las piezas indican dónde va cada una. Desde el nivel 8 puedes saltar un nivel y volver más tarde por su adorno.',
    ],
    k_feat_h="Qué hay dentro",
    k_feats=[
        ('A tu ritmo', 'Los niveles 1 a 19 están abiertos desde el principio. Del 20 al 24 va el <em>Capítulo final</em>: un nivel nuevo cada día, o el siguiente al momento con un video corto. La <em>Versión completa sin anuncios</em> abre de una vez todos los niveles y el final.'),
        ('Un camino invernal', '24 niveles, de bandejas de 4×4 a 8×8. Al final, el arbolito te espera junto a la chimenea con los adornos que has reunido.'),
        ('Nivel del día', '¿Has superado los 24? En el mapa se ilumina una casita, y dentro te espera cada día un nivel nuevo en la bandeja grande de 8×8. Su dificultad se ajusta a cómo recorriste el camino y nunca baja de la del final. ¿Hoy no sale? Mañana te espera el mismo nivel.'),
        ('Estrellas', 'Hasta tres estrellas en cada bandeja. Comprobar si la bandeja aún tiene solución nunca cuesta una estrella; las pistas más potentes cuestan una.'),
        ('Regalo del día', 'Cada día te espera en el mapa una caja de regalo. Toca la <em>i</em> para ver todos los premios y sus probabilidades. Dos intentos al día, cada uno con un video corto, o sin videos con la <em>Versión completa sin anuncios</em>. Dentro: un adorno para el árbol, una pieza mágica, una regla del nivel, un buscaerrores, un <em>Puzle para un nivel</em>, un talismán estrella o la rara pegatina <em>Trébol dorado</em>. Los avisos solo llegan si los permites.'),
        ('Pegatinas y álbum', 'Al ganar, <em>¡Tachán!</em> te muestra cada pegatina nueva. El <em>Álbum</em> del mapa es un libro de 28 pegatinas, y en cada una se explica cómo conseguirla.'),
        ('Cuatro mesas', 'Roble, lino y nogal, cada una con su propia vida tranquila: una vela, el vapor sobre el té, lavanda mecida por la brisa. Y <em>Bosque</em>: al caer la tarde arde una hoguera y de noche brilla la luna. Te la trae el tercer <em>Regalo del día</em> (los días no tienen que ser seguidos); con la <em>Versión completa sin anuncios</em>, es tuya desde el principio.'),
        ('Bandejas y piezas', 'Bandejas de pino, nogal, piedra, acero, latón, olivo y cerezo. Piezas pintadas, de madera, piedra, metal y terrazo, y su sonido cambia según el material.'),
        ('El gato', 'Si dejas el juego quieto un rato, una pata de gato puede llevarse una pieza de la mesa. Siempre la devuelve, y puedes desactivar el gato en Ajustes.'),
        ('Partidas', 'Tres espacios para guardar una disposición y volver a ella más tarde.'),
        ('Siete idiomas', 'Español, English, Deutsch, Français, Italiano, Polski y Русский.'),
    ],
    k_ads_h="Juego limpio con los anuncios",
    k_ads_p="Ni banners ni anuncios emergentes. Un video corto solo se reproduce cuando tú lo eliges: para una pista o la comprobación <em>¿Atascado?</em>, para saltar un nivel, para el regalo del día o para abrir ya el siguiente nivel. Una compra opcional, <em>Versión completa sin anuncios</em>, abre de inmediato todos los niveles y el final y quita los videos.",
    k_shots_h="Capturas de pantalla",
    k_shot_alts=[
        "El mapa de invierno: un niño lleva un abeto por un camino nevado con faroles",
        "Una bandeja de nogal sobre la mesa de lino, con una pieza pintada al lado",
        "Una bandeja de piedra sobre la mesa de nogal, con piezas de madera",
        "Una bandeja de olivo sobre la mesa de roble, con piezas de piedra",
        "Una bandeja de latón sobre la mesa de lino, con piezas de metal",
        "Una bandeja de acero sobre la mesa de nogal, con piezas de terrazo",
    ],
    k_platforms='iPhone, iPad y Android · español, English, Deutsch, Français, Italiano, Polski, Русский',
    k_links_h="Conviene saber",
    # legal common
    legal_updated="Última actualización",
    # privacy
    p_title="Política de privacidad — Koselig",
    p_desc="Cómo tratan tus datos el juego Koselig y coffeebeansstudio.eu: sin cuentas, el progreso en tu dispositivo, Google AdMob para videos con recompensa opcionales y compras a través de Apple y Google.",
    p_h1="Política de privacidad",
    p_sub="Koselig y coffeebeansstudio.eu",
    # ИМЯ ПОКУПКИ: решено владельцем 23.12 — «Коллекционное издание» с 1.0.20. Пока в магазинах живёт 1.0.19, главным стоит
    # прежнее имя, а новое названо в §5, условиях §3 и поддержке. Когда 1.0.20 выйдет в обоих магазинах — поменять местами всюду.
    privacy_html="""
<p class="note">La versión jurídicamente vinculante es la <a href="{R}koselig/privacy/">inglesa</a>. Esta es su traducción fiel, para tu comodidad.</p>
<p>Esta política explica qué ocurre con tus datos cuando juegas a <strong>Koselig</strong> en iPhone o Android y cuando visitas <strong>coffeebeansstudio.eu</strong>. La redactamos para que se ajuste a lo que la aplicación hace realmente.</p>

<h2 id="who">Quiénes somos</h2>
<p>Koselig lo publica <strong>Coffee Beans Studio</strong>. El responsable del tratamiento de tus datos personales según el RGPD es <strong>Dzmitry Kurtsikau</strong>, persona física establecida en Polonia («nosotros»). Dirección postal: {ADDRESS}. Para cualquier pregunta sobre privacidad, escríbenos a <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>

<h2 id="short">En resumen</h2>
<ul>
<li><strong>No hay cuentas de Koselig</strong> ni inicio de sesión con nosotros. Solo para el guardado en la nube, al iniciarse el juego te pide iniciar sesión en Google Play Games en Android; en iPhone guarda en tu cuenta de iCloud y no usa Game Center. Nunca te pedimos tu correo electrónico ni tu número de teléfono; si usas <em>Amigos</em>, eliges un apodo que te inventas tú, y nunca te pedimos tu nombre real.</li>
<li>Tu progreso y tus ajustes <strong>se guardan en tu dispositivo</strong>; en iPhone también se copian a tu propia cuenta de iCloud y, en Android, a tu cuenta de Google Play Games si has iniciado sesión en ella. Nosotros no los recibimos.</li>
<li>El juego muestra anuncios <strong>solo cuando tú decides</strong> ver un video corto con recompensa: para una pista o la comprobación <em>¿Atascado?</em>, para saltar un nivel, para el regalo del día o para abrir ya el siguiente nivel; no hay banners ni anuncios intersticiales. Los anuncios los proporciona <strong>Google AdMob</strong>, que trata datos e identificadores del dispositivo.</li>
<li>Donde la ley lo exige (por ejemplo, en el EEE, el Reino Unido y Suiza), se te pide el <strong>consentimiento</strong> mediante el formulario de consentimiento de Google antes de mostrarte anuncios personalizados.</li>
<li>La compra opcional <strong>«Versión completa sin anuncios»</strong> la gestionan Apple o Google. Nunca vemos tus datos de pago.</li>
<li>Koselig usa <strong>Google Firebase</strong> para las estadísticas del juego, los informes de fallos y los ajustes del juego. Hasta que termina el paso de consentimiento, el juego no envía nada a Firebase. En el EEE, el Reino Unido y Suiza, Firebase solo se usa con tu consentimiento; en el resto del mundo puedes desactivar las estadísticas y los informes de fallos. El interruptor independiente <em>Estadísticas</em> de <em>Ajustes</em> funciona en todas partes, y tu elección ahí tiene prioridad. Las estadísticas no incluyen tu nombre, tu correo electrónico ni tus contactos. No vendemos datos personales.</li>
<li><strong>Amigos</strong> es opcional: está desactivado hasta que crees un perfil, y sigue sin haber cuentas. Lo que compartes con tus amigos va cifrado de extremo a extremo y se guarda en la UE. Tus registros se borran como mucho 30 días después de la última vez que abriste el juego. Tienes los detalles en la <a href="#friends">sección 12</a>.</li>
</ul>

<h2 id="device">1. Datos guardados en tu dispositivo</h2>
<p>Koselig guarda lo siguiente en tu teléfono para que puedas seguir donde lo dejaste:</p>
<ul>
<li>el progreso del juego: los niveles desbloqueados, la posición actual de las piezas y tus tres espacios de guardado;</li>
<li>los ajustes: sonido, idioma y la mesa, la bandeja y las piezas que hayas elegido;</li>
<li>el progreso en el bosque (desde la versión 1.0.20): la experiencia, las piñas (la moneda del juego) y tu rango; los resultados de las pruebas de maestro; las prendas compradas en la tienda del Zorro y lo que lleva puesto el niño; cuántos vídeos por piñas viste cada día; si ya se mostró el regalo del Zorro para quienes jugaban con versiones anteriores; y qué indicaciones sobre novedades del juego ya has visto;</li>
<li>para las pegatinas: las fechas de los días en que jugaste y ganaste, y la zona horaria del teléfono y cuándo cambió por última vez, para que las pegatinas por jugar en días distintos o a ciertas horas (por ejemplo, a mediodía o por la tarde) se cuenten bien y no se puedan conseguir solo cambiando la hora;</li>
<li>si tienes la compra «Versión completa sin anuncios»;</li>
<li>tu elección sobre el consentimiento publicitario, que el SDK de consentimiento de Google guarda en el dispositivo;</li>
<li>si usas <em>Amigos</em>: tu perfil, tu lista de amigos y el último apodo, niveles, estrellas y héroe recibidos de cada amigo; los regalos y las bromas enviados y recibidos, y el registro de pegatinas regaladas a tus amigos o recibidas de ellos (consulta la <a href="#friends">sección 12</a>).</li>
</ul>
<p>Estos datos permanecen en tu dispositivo y no se nos envían. Se borran al eliminar la aplicación. <strong>En iPhone</strong>, el progreso y las partidas guardadas también se copian a <strong>tu propia cuenta de iCloud</strong> (almacenamiento clave-valor de iCloud), para que puedas seguir en otro dispositivo o tras reinstalar. Esa copia la guarda Apple con tu Apple ID; nosotros no podemos leerla. Si usas <em>Amigos</em>, esa misma copia guarda también los datos de <em>Amigos</em>: tu perfil y tu lista de amigos. Puedes desactivarla en Ajustes de iOS → [tu nombre] → iCloud → <em>Ver todo</em> → Koselig. Koselig no usa <strong>Game Center</strong>: para el guardado en iCloud basta con tu Apple ID. La compra «Versión completa sin anuncios» siempre se puede restaurar desde Apple o Google (Ajustes → <em>Restaurar</em>).</p>
<p><strong>En Android</strong>, al iniciarse, el juego te pide iniciar sesión en <strong>Google Play Games</strong>. Si has iniciado sesión, el progreso y las partidas guardadas también se copian a tu cuenta de Google (guardado en la nube de Google Play Games Services), para que puedas seguir en otro dispositivo o tras reinstalar. Koselig no tiene cuentas propias. Esa copia la guarda Google en tu cuenta; nosotros no podemos leerla y no llega a nuestros servidores. Si usas <em>Amigos</em>, esa misma copia guarda también los datos de <em>Amigos</em>: tu perfil y tu lista de amigos. A través del SDK de Play Games, Google recibe tu perfil de jugador (nombre de jugador y avatar) y los datos guardados, y además recopila datos de analítica y diagnóstico sobre el funcionamiento de su SDK. Consulta la <a href="https://policies.google.com/privacy" rel="noopener">Política de privacidad de Google</a>. Si no inicias sesión en Google Play Games o cierras la sesión, el progreso se queda solo en el teléfono.</p>
<p><strong>Qué contiene la copia en la nube.</strong> La copia en iCloud o en Google Play Games contiene todo lo que figura en la lista anterior, salvo tu elección sobre el consentimiento publicitario. Desde la versión 1.0.20 también incluye tu progreso en el bosque, la zona horaria del teléfono que se usa para las pegatinas y una marca de que tienes la compra. Como antes, Apple o Google guardan esta copia en tu propia cuenta; nosotros no podemos leerla.</p>

<h2 id="ads">2. Publicidad: Google AdMob</h2>
<p>Koselig usa el <strong>Google Mobile Ads SDK</strong> (Google AdMob) para mostrar videos con recompensa. Para tener un video listo cuando lo pidas, la aplicación inicia el SDK al abrirse y carga un video en segundo plano. Esto significa que Google puede recibir datos de tu dispositivo <strong>aunque nunca llegues a ver un video</strong>.</p>
<p>Entre los datos que Google puede recopilar y tratar a través del SDK están:</p>
<ul>
<li>identificadores del dispositivo: en Android, el <strong>ID de publicidad</strong>; en iPhone, el identificador del proveedor (IDFV) y otras señales del dispositivo;</li>
<li>tu <strong>dirección IP</strong>, que puede usarse para estimar una ubicación aproximada (país o ciudad);</li>
<li>información del dispositivo y de la aplicación: modelo, sistema operativo y su versión, idioma, tamaño de pantalla y versión de la aplicación;</li>
<li>interacciones con los anuncios: qué anuncios se cargaron, se mostraron, se vieron hasta el final o se tocaron.</li>
</ul>
<p>Google usa estos datos para publicar y medir anuncios, prevenir el fraude y el abuso y —<strong>solo con tu consentimiento, donde este sea obligatorio</strong>— personalizar los anuncios. Sin consentimiento, Google puede seguir mostrando anuncios no personalizados o limitados, que aun así usan algunos datos del dispositivo para la limitación de frecuencia, la medición y la prevención del fraude.</p>
<p><strong>En iPhone</strong>, Koselig te pide una vez permiso para rastrearte (App Tracking Transparency) antes de cargar anuncios. Si lo permites, Google puede usar el identificador publicitario de Apple (IDFA) para personalizar y medir los anuncios. Si lo rechazas, el IDFA no está disponible ni para la aplicación ni para Google, y el juego funciona igual. Puedes cambiarlo cuando quieras en Ajustes de iOS → Privacidad y seguridad → Rastreo.</p>
<p><strong>En Android</strong>, el SDK de Google Mobile Ads declara los permisos de Privacy Sandbox para las API <strong>Topics</strong> y <strong>Attribution Reporting</strong> y para el ID de publicidad de Privacy Sandbox. Si tu teléfono las admite, Google puede usarlas para mostrar y medir anuncios; puedes desactivarlas en los ajustes de privacidad de anuncios del teléfono.</p>
<p><strong>Otras redes publicitarias.</strong> Los anuncios de Koselig proceden solo de Google AdMob; no usamos la mediación con otras redes publicitarias y, desde la versión 1.0.17, la aplicación (en Android y en iPhone) no incluye SDK de otras redes publicitarias. Las versiones para Android hasta la 1.0.16 incluida contenían los SDK de <strong>Meta Audience Network</strong> y <strong>AppLovin</strong>: no mostraban anuncios en Koselig, pero al iniciarse la aplicación podían conectarse a sus propios servidores y recibir datos técnicos del dispositivo. Si todavía tienes una de esas versiones, consulta la <a href="https://www.facebook.com/privacy/policy/" rel="noopener">Política de privacidad de Meta</a> y la <a href="https://www.applovin.com/privacy/" rel="noopener">Política de privacidad de AppLovin</a>; al actualizar el juego, esos SDK se eliminan. Si algún día añadimos otra red publicitaria, primero actualizaremos esta política.</p>
<p>Más información en los sitios de Google:</p>
<ul>
<li><a href="https://policies.google.com/technologies/partner-sites" rel="noopener">Cómo utiliza Google la información de sitios web o aplicaciones que utilizan sus servicios</a></li>
<li><a href="https://policies.google.com/privacy" rel="noopener">Política de privacidad de Google</a></li>
<li><a href="https://www.google.com/about/company/user-consent-policy/" rel="noopener">Política de consentimiento de usuarios de la UE de Google</a></li>
<li><a href="https://support.google.com/admob/answer/10113207" rel="noopener">Herramientas de consentimiento de Google para aplicaciones (UMP)</a></li>
<li><a href="https://myadcenter.google.com/" rel="noopener">Mi Centro de Anuncios: gestiona la personalización de anuncios en tu cuenta de Google</a></li>
</ul>

<h2 id="consent">3. Tu consentimiento y cómo cambiarlo</h2>
<p>En las regiones donde se requiere consentimiento, Koselig muestra el formulario de consentimiento de Google (User Messaging Platform) antes de solicitar anuncios. Puedes aceptar, rechazar o elegir finalidades, y cambiar tu elección en cualquier momento dentro del juego: <strong>Ajustes → Anuncios y datos</strong> (esta opción aparece donde se aplican las normas de consentimiento). Justo debajo, la opción independiente <em>Estadísticas</em>, visible para todos, activa o desactiva las estadísticas del juego y los informes de fallos (consulta la sección 4). Eliminar y volver a instalar la aplicación también restablece tu elección.</p>
<p>También puedes limitar los anuncios en tu dispositivo: en Android, en <em>Ajustes → Google → Anuncios</em> (restablecer o eliminar el ID de publicidad); en iPhone, en <em>Ajustes → Privacidad y seguridad → Publicidad de Apple</em>.</p>

<h2 id="firebase">4. Analítica del juego e informes de fallos: Google Firebase</h2>
<p>Koselig usa <strong>Google Analytics for Firebase</strong>, <strong>Firebase Crashlytics</strong> y <strong>Firebase Remote Config</strong> (Google). Con ellos vemos qué niveles son demasiado difíciles, encontramos y corregimos fallos y ajustamos el juego sin actualizar la aplicación.</p>
<p><strong>Cuándo están activados.</strong> Donde se aplican las normas de consentimiento del RGPD (el EEE, el Reino Unido y Suiza), la analítica solo se activa si en el formulario de consentimiento de Google aceptas los propósitos 1, 7, 8, 9 y 10 del marco IAB TCF (almacenar información en el dispositivo, medir el rendimiento de los anuncios y del contenido, conocer a la audiencia, mejorar los servicios), y los informes de fallos solo con los propósitos 1 y 10. En el resto del mundo están activados por defecto en virtud de nuestro interés legítimo (sección 8). En todas partes, el interruptor <em>Estadísticas</em> de <em>Ajustes</em> los activa o desactiva, y tu elección ahí tiene prioridad sobre el formulario de consentimiento.</p>
<p><strong>Nada antes del consentimiento.</strong> Hasta que termina el paso de consentimiento (donde se muestra el formulario, hasta que respondes), el juego no envía nada a Firebase. En concreto, no inicia Remote Config ni crea el identificador de instalación de Firebase (Firebase Installation ID). En el EEE, el Reino Unido y Suiza, Remote Config solo se inicia si aceptas el propósito 1 del TCF («almacenar información en el dispositivo y/o acceder a ella»); en el resto del mundo, cuando ha terminado el paso de consentimiento. Si lo rechazas, Remote Config no se inicia en absoluto y el juego funciona con sus ajustes integrados, que son los mismos valores que configuramos en Firebase. Hasta que termina el paso de consentimiento, los eventos sobre el uso del juego (también los de la pantalla de inicio y los del propio formulario de consentimiento) esperan solo en la memoria del teléfono: no se escriben en su almacenamiento ni se pasan a Firebase. Si el paso de consentimiento activa las estadísticas, se envían entonces. Si lo rechazas, si el paso de consentimiento no puede completarse (por ejemplo, sin conexión a internet) o si cierras el juego antes, se borran y no se envían nunca; desactivar el interruptor <em>Estadísticas</em> también los borra. Si antes activaste el interruptor <em>Estadísticas</em> por tu cuenta, las estadísticas se envían desde el inicio del juego, como elegiste.</p>
<ul>
<li><strong>Analytics</strong> recibe un identificador de instancia de la aplicación generado por Firebase y eventos sobre el uso del juego: el mapa mostrado y por qué; la entrada en un nivel y desde dónde, nivel completado (con su valoración en estrellas), reiniciado, abandonado, retomado u omitido; pasos del tutorial de gestos (pista de gesto mostrada, gesto hecho o pista omitida); tu primer movimiento tras iniciar el juego; el paso del juego a segundo plano (en qué pantalla, cuántos segundos después del inicio, en qué nivel y tras cuántos movimientos); la historia del niño en el mapa mostrada o cerrada; pistas y la comprobación <em>¿Atascado?</em>; la pista que aparece cuando no hay avance en un nivel durante un rato, mostrada o cerrada; el vídeo a cambio de una pista ofrecido, solicitado, visto, cerrado antes del final, no mostrado por un error o no disponible, y los ingresos que AdMob indica por un anuncio mostrado; el regalo del día en el mapa mostrado o recogido, y cómo se usó su recompensa; la tarjeta que te recuerda un regalo pendiente, mostrada o cerrada; la tarjeta con dos formas de seguir tras los primeros niveles, mostrada, y cómo se abrió el siguiente nivel (con la compra, como nivel del día o con un video); una pista que no se pudo dar en ese momento, y por qué; cómo terminaron el formulario de consentimiento, la solicitud de permiso de rastreo, una compra o un vídeo; el material de mesa que eliges; el progreso combinado con la copia en la nube; la solicitud de valorar el juego; ajustes abiertos; compra «Versión completa sin anuncios» iniciada, completada, pendiente o fallida; y eventos técnicos sobre la velocidad de carga y los problemas al iniciar (ver más abajo). Analytics <strong>no recopila identificadores publicitarios</strong>: en Android tiene desactivada la recopilación del ID de publicidad, y en iPhone, la del IDFA y la del identificador del proveedor (IDFV). No vinculamos las estadísticas con tu nombre ni tu correo. (Los anuncios de AdMob pueden seguir usando el identificador publicitario según tu consentimiento; consulta las secciones 2 y 3).</li>
<li>Desde la versión 1.0.17, <strong>Analytics</strong> también recibe eventos sobre: <strong>las pegatinas y el álbum</strong>: pegatina conseguida (cuál, su nivel del 1 al 3, en qué nivel del juego o fuera de un nivel, por ejemplo con el regalo del día o el lobo); la ventana «Pegatina nueva» tras una victoria mostrada y cómo se cerró (al álbum, siguiente, tocando fuera de ella o con el botón Atrás en Android); el álbum abierto (desde dónde y cuántas pegatinas tienes), una página pasada, la ficha de una pegatina abierta (cuál, si ya la tienes o sigue vacía, en qué página) y el álbum cerrado (cuántos segundos estuvo abierto, cuántas fichas se abrieron y cuántas páginas se pasaron); <strong>el lobo y la máscara de oso</strong>: la tarjeta del lobo mostrada (cómo se abrió, cuántos amuletos tienes y si tienes la versión completa); cada elección en la tarjeta (engañar al lobo con la máscara de oso, ver un vídeo, usar un amuleto, volver mañana, saltar, «ahora no» o tocar fuera de la tarjeta); el lobo superado y cómo; el puzle de la máscara de oso empezado, una pista usada en él (cómo se pagó y cuántas piezas estaban ya en su sitio), el puzle empezado de nuevo, abandonado sin resolver o resuelto (segundos, movimientos, pistas y reinicios); <strong>la caja del regalo del día</strong>: la caja abierta (nivel, número de día, si tienes la versión completa y si es el primer o el segundo intento; el segundo se puede conseguir con un segundo vídeo); el tablero con las probabilidades de cada premio abierto (con las probabilidades mostradas); la caja cerrada sin recoger el premio (cómo y si habías mirado las probabilidades); el premio recogido (en qué intento y cómo); la pegatina rara «Trébol dorado» del regalo se cuenta como cualquier otra pegatina conseguida; <strong>el menú <em>¿Atascado?</em> abierto</strong>: el nivel, los segundos pasados en él (en pasos de 10 segundos), los movimientos hechos, las pistas que quedan y cómo se pagó (vídeo, compra o una carga del regalo del día); <strong>los recordatorios</strong>: pasos de la solicitud de permiso (nuestra ventana mostrada, tu respuesta en nuestra ventana y en el diálogo del sistema del teléfono, recordatorios activados o desactivados en <em>Ajustes</em> y qué motivó la solicitud); recordatorios programados al salir del juego (cuántos, cuál llega primero y dentro de cuántas horas, o por qué no se programó ninguno); el juego abierto después de un recordatorio (qué recordatorio, cuántos minutos después de que saltara, en pasos de 10 minutos, si el juego se inició o volvió de segundo plano, y si se detectó por tu toque en el recordatorio o solo se estimó por la hora, es decir, el juego se abrió en las 3 horas siguientes al recordatorio); <strong>un resumen de cada intento de un nivel</strong>, enviado una sola vez al final: cómo terminó (victoria, salida, reinicio u omisión); la primera pieza colocada en la bandeja (cuál, su tamaño, cuánto tardó en colocarse, dónde y en qué orientación); cuántas piezas se colocaron, quitaron, giraron y voltearon, y cuántas veces una pieza soltada no encajó; el tiempo activo del intento; y un registro abreviado de los movimientos (qué pieza fue a qué casilla y en qué orientación, o se retiró; como máximo 100 caracteres); con estos resúmenes medimos lo difíciles que son de verdad los niveles; <strong>la elección del camino de niveles</strong>: después de los niveles 2–6, el juego elige uno de varios caminos de niveles preparados de antemano, con distinta dificultad, según tu ritmo (el tiempo en cada nivel comparado con su tiempo habitual, más las pistas y las comprobaciones <em>¿Atascado?</em> usadas); los eventos son: camino asignado (en qué paso, las cifras de ritmo de cada nivel y por qué); camino cambiado más tarde (de cuál a cuál, en qué momento, porque los niveles resultaban demasiado difíciles o demasiado fáciles o porque lo dejaste, y qué lo provocó: una victoria, un atasco, una omisión, la salida o el paso del juego a segundo plano); un ajuste de caminos erróneo de Remote Config rechazado; para comparar, algunos jugadores se quedan en el camino estándar como grupo de prueba; <strong>una recompensa no entregada</strong>: un vídeo con recompensa fuera de las pistas no dio su recompensa y viste un aviso: dónde (regalo del día, recordatorio de un regalo pendiente, saltar al lobo, máscara de oso o la tarjeta con dos formas de seguir) y por qué (sin internet, ningún vídeo disponible, vídeo cerrado antes del final o que no se abrió, anuncios todavía iniciándose o el servicio de anuncios no se inició en 20 segundos); <strong>tiempos de nivel y récords</strong>: el tiempo de un nivel ganado y tu puesto entre todos los jugadores de ese nivel (récord, el 10 % mejor, el 25 % mejor, ninguno o datos insuficientes), con el número de jugadores comparados. Estos eventos no contienen nombre, correo ni identificador publicitario, solo lo que pasó en el juego: qué pegatina, qué botón, qué movimientos en el tablero.</li>
<li>Desde la versión 1.0.18, <strong>Analytics</strong> también recibe eventos sobre: <strong>el <em>Nivel del día</em></strong>: la indicación en el mapa que lo presenta junto a la casita mostrada, y si después tocaste la casita y cuántos milisegundos después; un Nivel del día empezado (el número de día, de qué camino de dificultad y de qué conjunto de niveles sale, y cuántos días han pasado desde tu última victoria en un Nivel del día) y resuelto (lo mismo, más segundos, pistas y estrellas); <strong>el cazador y el conejito</strong> entre los niveles 12 y 13: la tarjeta mostrada (cómo se abrió, cuántas patas de cabra tienes y si tienes la versión completa); cada elección en la tarjeta y en el nivel de la jaula (desarmar la jaula, ver un vídeo, usar una pata de cabra, volver mañana, saltar, «ahora no» o tocar fuera de la tarjeta); el nivel de la jaula abierto; el conejito superado y cómo; una recompensa no entregada ahora también puede venir de esta tarjeta; <strong>las mesas</strong>: una mesa cerrada, como <em>Bosque</em>, desbloqueada (cuál y por qué: la compra o el tercer día en que recogiste el regalo del día) y una mesa elegida (cuál y dónde: en el menú, automáticamente al recibirla de regalo o con el botón que vuelve a poner tu mesa anterior); <strong>la pista <em>Puzle</em></strong>: los pasos del tutorial que la presentan (mostrado, hecho u omitido, y cuántos milisegundos después) y cuándo se mostró y se cerró esa presentación; <strong>los avisos de nueva versión</strong>: un aviso mostrado (cuál; como banner en el mapa, como ventana «Novedades» o como lista de novedades abierta desde el banner; cuántas veces se ha mostrado; en qué nivel), <em>Actualizar</em> tocado y cómo se cerró el aviso; <strong>el menú <em>¿Atascado?</em> abierto</strong>: ahora también si había un vídeo con recompensa listo y, si no, por qué (por ejemplo, los anuncios aún se están iniciando, el vídeo aún se está cargando o no se pudo cargar), y desde dónde se abrió el menú (el botón <em>¿Atascado?</em>, la bombilla de pistas, el tutorial o el consejo que aparece cuando llevas un rato sin avanzar en un nivel); <strong>la bombilla de pistas</strong>: el encendido de la bombilla de la esquina inferior derecha de un nivel (una vez por nivel: en qué nivel, tras cuántos segundos activos en él y cuántos segundos después de que el botón <em>¿Atascado?</em> empezara a destellar); <strong>la preparación de los vídeos con recompensa</strong>: el primer vídeo tras abrir el juego, listo para mostrarse (cuántos segundos después de abrirlo, cuántas cargas fallaron antes y cómo terminó el paso de consentimiento); un vídeo cargado que pasó cerca de una hora sin usarse y se sustituyó por otro nuevo (cuántos minutos esperó y si se pidió uno nuevo); y la pantalla de espera de un vídeo que aún se estaba cargando cuando elegiste verlo (dónde, cuántos milisegundos duró la espera y cómo terminó: el vídeo empezó, tardó demasiado, no se pudo cargar, decidiste no esperar o saliste del juego o de la pantalla); <strong>la tarjeta «Versión completa sin anuncios» tras un vídeo con recompensa</strong>: la tarjeta mostrada (después de cuántos vídeos vistos hasta el final en esta sesión de juego, después de qué vídeo y cuál de sus dos imágenes mostró) y tu respuesta (comprar o <em>Ahora no</em>); <strong>los toques en un vídeo con recompensa</strong>: dónde se mostró el vídeo y cuántos milisegundos después de empezar lo tocaste, para distinguir los toques accidentales de los intencionados; <strong>una compra restaurada</strong>: qué producto y cómo volvió (una comprobación con App Store o Google Play, por ejemplo tras reinstalar el juego, o el botón <em>Restaurar</em>). Estos eventos tampoco contienen nombre, correo ni identificador publicitario.</li>
<li>Desde la versión 1.0.19, <strong>Analytics</strong> también recibe eventos sobre: <strong>la ayuda del gato</strong>: el gato hizo un movimiento por ti en un nivel (colocó una pieza o, si el tablero había llegado a un callejón sin salida, retiró el grupo de piezas más pequeño que estorbaba, y cuántas eran), si el tablero estaba en un callejón sin salida, cuántos milisegundos tardó el juego en encontrar el movimiento y si esa búsqueda llegó a su límite, y cómo se pagó la ayuda (por ejemplo, con un vídeo, con la compra, con una carga del regalo del día o dentro del tutorial); la lección del gato mostrada y completada (y cuántos milisegundos después); la burbuja del gato junto al tablero mostrada (porque llevabas un rato sin avanzar o habías retirado muchas piezas en poco tiempo, y tras cuántos segundos en el nivel) y tu respuesta (ver un movimiento a cambio de un vídeo o seguir por tu cuenta); <strong>las señales de atención</strong>: las señales que aparecen una tras otra cuando no avanzas en un nivel (qué paso, qué señal, cuántos segundos sin avanzar y si el tablero estaba en un callejón sin salida); el evento de apertura del menú <em>¿Atascado?</em> ahora también indica después de cuál de estos pasos se abrió; <strong>volver a jugar un nivel ya superado</strong>: la repetición empezada (desde el mapa, al continuar o con <em>Otra vez</em> en la ventana de victoria) y ganada (tu mejor resultado en estrellas antes de este intento, las estrellas de esta victoria y las pistas usadas); <strong>los conjuntos festivos</strong>: conjuntos festivos de bandejas y piezas cerrados mostrados en el menú a quien no los tiene, un toque en un conjunto cerrado, un conjunto puesto o quitado (en el menú o como prueba) y la pantalla de compra abierta (desde dónde); <strong>el tutorial de gestos</strong>: un paso completado ahora también indica cómo se hizo el gesto (doble toque, toque o botón); <strong>la tarjeta «Versión completa sin anuncios» tras un vídeo con recompensa</strong>: los vídeos vistos hasta el final ahora se cuentan desde siempre en este teléfono, no solo en la sesión de juego actual, y el evento indica qué regla de recuento se aplicó. Estos eventos tampoco contienen nombre, correo ni identificador publicitario.</li>
<li>Desde la versión 1.0.20, <strong>Analytics</strong> también recibe eventos sobre: <strong>el tercer día de juego</strong>: una sola vez, cuando abres el juego en un tercer día distinto (no tienen que ser días seguidos), con el número de días; quienes ya habían jugado tres días distintos o más antes de esta versión no lo envían; <strong>las indicaciones sobre novedades del juego</strong>: una breve indicación que presenta algo nuevo (por ejemplo, la tienda del Zorro, el regalo del día, las pruebas de maestro, el álbum o el libro <em>Notas junto al fuego</em>) mostrada (cuál, cuántos niveles del sendero habías superado y si habías actualizado desde una versión anterior), seguida (si tocaste lo que señalaba o la leíste hasta el final) o cerrada sin seguirla (cómo: tocando fuera, cerrándola, saliendo de la pantalla, por otra ventana o por el inicio de un nivel, o porque no había nada que señalar) y cuántos milisegundos estuvo en pantalla; <strong>las pruebas de maestro</strong>: una prueba empezada desde la corona del mapa (a qué punto del mapa pertenece, si es la primera o la segunda prueba de ese punto, en qué camino de niveles y con qué conjunto de piezas, y tu mejor resultado antes de este intento) y ganada (lo mismo, más segundos, pistas y estrellas); <strong>el final del sendero</strong>: una sola vez, la primera victoria en el último nivel del sendero (el recorrido de niveles por el mapa): qué camino, cuántos días han pasado desde que instalaste el juego (si se sabe), cuántos niveles saltaste con un vídeo y no has resuelto después, la suma de tus mejores estrellas en el sendero, si tienes la versión completa y cuántas pruebas de maestro has superado; <strong>el paso al nuevo mapa de 30 niveles</strong>: una sola vez, cuando el juego traslada tu progreso desde el mapa anterior de 24 niveles: el número de niveles antes y después, cuántos de los niveles nuevos se contaron como superados, tu lugar en el mapa antes y después del traslado, y la experiencia y las piñas que recibiste de regalo (si las hubo); <strong>un capítulo del álbum completado</strong>: cuál, una vez por capítulo; <strong>la petición de valorar el juego</strong>: la petición no se mostró aunque ya habías ganado suficientes niveles, y por qué (por ejemplo, la victoria fue con pistas, en pantalla había un tutorial u otra ventana, o la vez anterior el juego se cerró por un fallo); la petición pasó a la ventana de valoración de la tienda: si el módulo de valoración de la tienda estaba disponible, si el juego perdió el foco justo después y durante cuánto tiempo aproximadamente (por tramos). Ni Apple ni Google comunican a la aplicación si la ventana de valoración apareció de verdad ni qué puntuación diste, así que nosotros tampoco lo sabemos; la opción <em>Valorar el juego</em> del menú tocada (App Store o Google Play); <strong>la tarjeta con dos formas de seguir</strong>: ahora también cuántos niveles se pueden jugar en ese momento sin la compra; <strong>el lugar en el mapa</strong>: los eventos de un nivel, de la tarjeta con dos formas de seguir y del final del sendero indican a qué conjunto de piezas, a qué versión del mapa (24 o 30 niveles), a qué punto del mapa y a qué camino de niveles pertenecen; <strong>la tienda del Zorro</strong>: si no tienes la versión completa, en la tienda del Zorro puedes ver un vídeo con recompensa para conseguir piñas (como máximo dos veces al día); los eventos de vídeos con recompensa descritos arriba, incluida una recompensa no entregada, ahora también registran este lugar. Estos eventos tampoco contienen nombre, correo ni identificador publicitario. Además, <strong>Analytics</strong> recibe dos propiedades del juego instalado: el número de compilación de la aplicación y el tipo de compilación (una versión de App Store o Google Play, o una de nuestras compilaciones internas de prueba), para que sepamos de qué compilación viene cada evento.</li>
<li>Desde la versión 1.0.20, <strong>Analytics</strong> también recibe eventos sobre <strong><em>Amigos</em></strong> (consulta la sección 12): la apertura de la pantalla <em>Amigos</em> (si tienes perfil y amigos, y cuántos amigos); una invitación enviada y una invitación aceptada (de qué manera y cuántos amigos tienes); un amigo añadido (cuántos amigos tienes y si su apodo se veía desde el principio); un amigo quitado (cuántos amigos quedan); un amigo bloqueado y un amigo desbloqueado (cuántos amigos tienes); un perfil creado; un perfil borrado. <strong>Regalos y bromas entre amigos</strong>: un regalo enviado (Solecito o Nubecita, y si respondía a un envío de ese amigo); un regalo abierto (cuál y cuántas horas esperó); una broma enviada (cuál, cuántos niveles le llevas de ventaja a tu amigo o él a ti, y si era una respuesta); una broma que aparece en tu mapa (cuál, cuántas horas esperó y en qué nivel); una broma retirada (cuál; cómo: resolviendo el rompecabezas, con un talismán, al acabarse el tiempo o por un bloqueo; al cabo de cuántos minutos y cuántas etapas del rompecabezas se habían completado); un envío que no llegó a tu amigo (regalo o broma, y por qué: un bloqueo, una versión antigua del juego, caducó u otro motivo). <strong>Pegatinas</strong>: una pegatina regalada a un amigo con <em>Regalar pegatina</em> y una pegatina aceptada de un amigo (cuál). Estos eventos no contienen apodos.</li>
<li><strong>Crashlytics</strong>, tras un fallo, recibe un informe: el estado técnico de la aplicación, el seguimiento de la pila, el modelo del dispositivo y la versión del sistema, y un identificador de instalación de Crashlytics.</li>
<li><strong>Remote Config</strong> descarga los ajustes del juego y envía tu país, idioma, zona horaria y versiones de la aplicación y del sistema, junto con el identificador de instalación de Firebase.</li>
<li><strong>Récords de nivel sin nombres.</strong> Una vez al día calculamos, a partir de las estadísticas de todos los jugadores, el mejor tiempo de cada nivel y los tiempos que marcan el 10 % y el 25 % mejores. Solo cuentan las primeras victorias sin pistas, los tiempos imposiblemente rápidos se descartan y no se incluyen los jugadores de Polonia y EE. UU. (el desarrollador y los testers). Al juego solo llegan, a través de Remote Config, estos tiempos de cada nivel y el número de jugadores: sin nombres ni datos de jugadores concretos. El juego compara tu propio tiempo con ellos en tu teléfono.</li>
</ul>
<p>Los eventos técnicos nos muestran lo rápido que se inicia y carga el juego en distintos teléfonos y si el arranque falla. Los tres primeros se envían una vez por inicio y los dos últimos solo cuando algo sale mal; como todas las estadísticas, solo cuando las estadísticas están activadas:</p>
<ul>
<li><code>boot_ready</code>: el juego está listo tras iniciarse. <code>total_ms</code> y <code>process_ms</code> (tiempo hasta estar listo, contado desde distintos puntos de arranque), <code>consent</code> (cómo terminó el paso de consentimiento), <code>att</code> (estado del permiso de rastreo en iPhone), <code>first_launch</code> (si es el primer inicio tras la instalación), <code>renderer</code>, <code>renderer_reason</code> y <code>renderer_boot_failed</code> (qué sistema de renderizado gráfico usa el juego, por qué se eligió y si falló su arranque), y cuánto tiempo retuvieron la pantalla de inicio pasos concretos del arranque, como el formulario de consentimiento.</li>
<li><code>perf_session</code>: velocidad de carga. <code>ready_ms</code> (hasta el primer fotograma del juego), <code>cold_ms</code> (hasta que se desvanece la pantalla de inicio y puedes jugar), <code>load_n</code>, <code>load_max_ms</code> y <code>load_med_ms</code> (número de cargas de nivel, la carga más larga y la mediana), <code>hitch_ms</code> y <code>hitch_n</code> (el fotograma más largo y el número de fotogramas muy largos), <code>dur_s</code> (cuántos segundos estuvo activo el juego), <code>held</code> (si una ventana, como el formulario de consentimiento, retuvo el arranque), <code>first</code> (primer inicio), <code>model</code> (modelo del teléfono), <code>gpu</code> (chip gráfico), <code>api</code> (API gráfica), <code>reason</code> (por qué se envió el informe) y <code>pm_v</code> (versión del formato del informe). Los tiempos se redondean hacia abajo a límites fijos, así que son aproximados; −1 significa que no se llegó a ese paso.</li>
<li><code>startup_revealed</code>: la pantalla de inicio se ha desvanecido y el juego está en tus manos. <code>cold_ms</code> y <code>ready_ms</code> (tiempo desde el arranque del motor del juego hasta que se desvanece la pantalla de inicio y hasta que el juego está preparado), <code>held_consent_ms</code>, <code>held_att_ms</code> y <code>progrev_ms</code> (cuánto tiempo retuvieron la pantalla de inicio el formulario de consentimiento, la solicitud de permiso de rastreo y la preparación de los gráficos; 0 significa que no la retuvieron), <code>first_launch</code> (si es el primer inicio tras la instalación), <code>consent</code> (cómo terminó el paso de consentimiento), <code>att</code> (estado del permiso de rastreo en iPhone) y <code>gpu</code> (chip gráfico). Los tiempos se redondean hacia abajo a los mismos límites fijos que en <code>perf_session</code>, así que son aproximados. Desde la versión 1.0.18, incluye también <code>net</code> y <code>net_ms</code>: si nuestro sitio web respondió a la consulta de la hora que hace el juego (ver sección 6) y en cuántos milisegundos; esos mismos dos valores se añaden al evento que indica que un video con recompensa no se pudo cargar. Solo describen esa consulta, no a ti, y nos ayudan a distinguir un teléfono sin conexión de que no haya ningún anuncio disponible.</li>
<li><code>boot_stuck</code>: la pantalla de inicio se ha quedado atascada. <code>gates</code> (qué pasos del arranque, como el formulario de consentimiento, no terminaron).</li>
<li><code>remote_config_fetch_failed</code>: no se pudieron descargar los ajustes del juego de Remote Config. <code>code</code> y <code>reason</code> (el error) y <code>since_start_ms</code> (milisegundos desde el inicio).</li>
</ul>
<p>Google trata estos datos por encargo nuestro. Los datos de analítica y los informes de fallos se conservan solo el tiempo necesario para entender cómo se juega y corregir errores, y después se borran automáticamente, de conformidad con el artículo 5.1.e) del RGPD. Consulta <a href="https://firebase.google.com/support/privacy" rel="noopener">Privacidad y seguridad en Firebase</a>.</p>
<h2 id="purchases">5. La compra «Versión completa sin anuncios»</h2>
<p>Koselig ofrece una única compra opcional dentro de la aplicación, <strong>«Versión completa sin anuncios»</strong> (producto <code>koselig.no_ads</code>; desde la versión 1.0.20 se llama «Edición de Coleccionista»; en versiones anteriores del juego, «Sin anuncios»). Abre de inmediato todos los niveles y el final, y hace que las pistas, la comprobación <em>¿Atascado?</em> y el regalo del día funcionen sin videos. La procesan íntegramente el <strong>Apple App Store</strong> o <strong>Google Play</strong>. No recibimos tu nombre, tu tarjeta ni tus datos de pago. La aplicación solo recibe de la tienda la confirmación de que tienes la compra y guarda ese dato en tu dispositivo. Desde la versión 1.0.20, una marca de que tienes la compra se guarda también junto con tu progreso en el juego, así que forma parte de tu copia en iCloud o Google Play Games, si la usas (sección 1). Si usas <em>Amigos</em>, tus amigos también ven que tienes la compra: tu héroe lleva el traje «Luciérnaga» (sección 12). Consulta la <a href="https://www.apple.com/legal/privacy/" rel="noopener">Política de privacidad de Apple</a> y la <a href="https://policies.google.com/privacy" rel="noopener">Política de privacidad de Google</a>.</p>

<h2 id="no">6. Lo que no hacemos</h2>
<ul>
<li>Sin cuentas de Koselig, sin inicio de sesión con nosotros; la única función social es <em>Amigos</em> (sección 12), sin cuentas, sin chat y sin clasificaciones públicas; Google Play Games en Android solo se usa para el guardado en la nube, y en iPhone el guardado en la nube va por iCloud, sin Game Center.</li>
<li>No te rastreamos en aplicaciones ni sitios web de otras empresas.</li>
<li>Sin acceso a tus contactos, fotos, cámara, micrófono ni ubicación precisa.</li>
<li>No vendemos datos personales ni los usamos para nada más que lo descrito aquí.</li>
</ul>
<p>La aplicación usa el acceso a internet para los anuncios, las estadísticas y los informes de fallos, la compra, el guardado en la nube (iCloud en iPhone, Google Play Games en Android) y, si lo activas, <em>Amigos</em> (consulta la sección 12). En Android solo declara estos permisos: internet y estado de la red; vibración para la respuesta háptica; compras de Google Play y verificación de licencia; el ID de publicidad (de Google y de Privacy Sandbox); las notificaciones y volver a programar un recordatorio pendiente después de reiniciar el teléfono. El resto son permisos técnicos de los SDK: tareas en segundo plano (WorkManager: mantener el dispositivo activo y servicio en primer plano), el estado básico del teléfono y la fuente de instalación para Google Play y los anuncios.</p>
<p><strong>Recordatorios.</strong> Si aceptas, Koselig te muestra un recordatorio a las 18:00 según la hora de tu teléfono: que te espera un nivel nuevo en el mapa, que te espera el regalo del día o, cuando hayas completado los 24 niveles, que te espera un nuevo nivel del día. Primero el juego te lo pregunta en su propia ventana y solo después pide a tu teléfono permiso para mostrar notificaciones; si dices que no, no vuelve a preguntar. Puedes desactivar los recordatorios cuando quieras en el juego (<em>Ajustes → Recordatorios</em>) o en los ajustes del teléfono. El recordatorio lo programa el propio juego en tu teléfono: no se envía nada desde nuestros servidores ni desde Firebase, no se crea ningún token push y tu elección se guarda solo en tu teléfono.</p>
<p>Para que el nivel nuevo de cada día y el regalo del día se cuenten por el día real del calendario, el juego pregunta la hora actual a nuestro sitio web coffeebeansstudio.eu al iniciarse y cuando vuelves a él. De la respuesta solo se usan la fecha y la hora; la solicitud no contiene datos del juego ni identificadores. Como cualquier visita a un sitio web, muestra tu dirección IP a los proveedores de nuestro sitio (GitHub Pages y Cloudflare, ver sección 11).</p>
<p><strong>Avisos de nueva versión.</strong> Desde la versión 1.0.18, el juego también descarga de nuestro sitio web el archivo <code>coffeebeansstudio.eu/koselig/anonsy.json</code> al iniciarse y cuando vuelves a él, como máximo una vez por hora. El archivo le dice al juego si ha salido una versión nueva y qué trae de nuevo; entonces el juego puede mostrar una vez en el mapa un banner con el botón <em>Actualizar</em>, que abre la página del juego en App Store o Google Play, y, después de actualizar, una vez la ventana «Novedades». La solicitud no contiene datos del juego ni identificadores. Como cualquier visita a un sitio web, muestra tu dirección IP a los proveedores de nuestro sitio (GitHub Pages y Cloudflare, ver sección 11).</p><p><strong>Notificación de nueva versión.</strong> Si has permitido los recordatorios, tu teléfono puede comprobar ese mismo archivo en segundo plano más o menos una vez al día, sin que el juego esté abierto: en Android con WorkManager cuando hay conexión a la red, en iPhone con Actualización en segundo plano cuando iOS lo permite. Si ha salido una versión nueva, recibes una notificación sobre ella, solo de día (de 10:00 a 17:00 según la hora de tu teléfono); ese día no recibes el recordatorio de la tarde. Además, cuando sales del juego, este puede programar por sí mismo esa notificación en tu teléfono para las 18:00 del día siguiente, en lugar del recordatorio de esa tarde. Recibes como máximo una notificación por cada versión nueva y como máximo una de este tipo al día. La comprobación no envía nada salvo la solicitud del archivo, y la notificación se programa en tu teléfono, no se envía desde nuestros servidores. Para desactivarla, usa <em>Ajustes → Recordatorios</em> en el juego o los ajustes de notificaciones del teléfono (en Android también puedes desactivar solo la categoría «Nuevas versiones»); en iPhone también puedes desactivar Actualización en segundo plano para Koselig.</p><p><strong>Inclinar el teléfono.</strong> Desde la versión 1.0.18, el mapa responde cuando inclinas el teléfono: los abetos se desplazan un poco y dan sensación de profundidad. Para ello, mientras el mapa está en pantalla, el juego usa el sensor de movimiento del teléfono (el sensor de gravedad). Sus lecturas se usan solo en tu teléfono para mover la imagen; no se guardan ni se envían a ningún sitio, tampoco a Analytics.</p>
<p>Si el juego te pide que lo valores, lo hace mediante <strong>Google Play In-App Review</strong> o la ventana de valoración de Apple <strong>StoreKit</strong>. La ventana la muestran y gestionan Google o Apple; no sabemos si has valorado el juego ni con qué nota.</p>

<h2 id="children">7. Niños</h2>
<p>Koselig es un juego de rompecabezas para el público general. No está dirigido a menores de 16 años (en Polonia, 16 años es la edad a partir de la cual uno mismo puede consentir el tratamiento de sus datos) ni forma parte de ninguna categoría infantil. Los anuncios de Koselig no están configurados como dirigidos a niños. No recopilamos a sabiendas información personal de menores de 16 años. Si crees que un niño nos ha facilitado datos personales, contáctanos y los eliminaremos.</p>

<h2 id="legal">8. Bases jurídicas (RGPD)</h2>
<ul>
<li><strong>Consentimiento</strong> (art. 6.1.a) del RGPD; para almacenar información en tu dispositivo o acceder a ella, también el art. 5.3 de la Directiva ePrivacy): publicidad personalizada y almacenamiento de información en tu dispositivo o acceso a ella, cuando se requiera consentimiento; en el EEE, el Reino Unido y Suiza, también las estadísticas del juego (analítica), los informes de fallos y los ajustes del juego mediante Remote Config.</li>
<li><strong>Interés legítimo</strong> (art. 6.1.f) del RGPD): mostrar anuncios no personalizados para financiar el desarrollo del juego, medir los anuncios y prevenir el fraude.</li>
<li><strong>Interés legítimo</strong> (art. 6.1.f) del RGPD): fuera del EEE, el Reino Unido y Suiza, las estadísticas del juego, los informes de fallos y los ajustes del juego mediante Remote Config para corregir y mejorar el juego. Puedes oponerte a las estadísticas y a los informes de fallos en cualquier momento con el interruptor <em>Estadísticas</em>.</li>
<li><strong>Contrato</strong> (art. 6.1.b) del RGPD): proporcionar y restaurar la compra «Versión completa sin anuncios».</li>
<li><strong>Contrato</strong> (art. 6.1.b del RGPD): la función <em>Amigos</em>, es decir, tu perfil y lo que muestras y envías a tus amigos. Sin estos datos no podríamos ofrecerte una función que activas tú. Lo que se guarda para ello en tu teléfono es estrictamente necesario para que funcione, así que no requiere consentimiento (excepción del art. 5.3 de la Directiva ePrivacy).</li>
<li><strong>Interés legítimo</strong> (art. 6.1.f del RGPD): la seguridad de <em>Amigos</em>, la prevención de abusos y la gestión de las denuncias de apodos.</li>
</ul>
<p>Google actúa como responsable del tratamiento independiente respecto de los datos que recopila a través de su SDK de anuncios. Google trata los datos de <em>Amigos</em> por cuenta nuestra, como encargado del tratamiento; lo que muestras a tus amigos se guarda en la UE, y Google puede tratar datos técnicos también en EE. UU. Google Play Games (Android) e iCloud (iPhone) son servicios de Google y Apple; tratan tu perfil de Play Games y tus partidas guardadas según sus propias políticas de privacidad. Google y Apple pueden tratar datos fuera del Espacio Económico Europeo; estas transferencias se basan en el Marco de Privacidad de Datos UE-EE. UU. (EU–US Data Privacy Framework) y en las cláusulas contractuales tipo de Google y Apple.</p>

<h2 id="retention">9. Cuánto tiempo se conservan los datos</h2>
<p>Los datos de tu dispositivo permanecen allí hasta que eliminas la aplicación. La copia del progreso en iCloud permanece en tu cuenta de iCloud. La copia en Google Play Games permanece en tu cuenta de Google hasta que la elimines. Los datos de <em>Amigos</em> se guardan en el servidor como mucho 30 días desde la última vez que abriste el juego y después se borran. Los datos técnicos que <em>Amigos</em> necesita para funcionar se guardan hasta que uses <em>Borrar mi perfil</em>. Tu teléfono guarda los datos de <em>Amigos</em> hasta que uses <em>Borrar mi perfil</em> o elimines la aplicación, y tu copia en la nube, hasta que uses <em>Borrar mi perfil</em>. Los datos de analítica y los informes de fallos se conservan solo el tiempo necesario para entender cómo se juega y corregir errores, y después se borran automáticamente, de conformidad con el artículo 5.1.e) del RGPD. Los datos publicitarios recopilados por Google se conservan según las políticas de Google. Si nos escribes, conservamos tu correo electrónico solo el tiempo necesario para responderte y resolver tu solicitud.</p>

<h2 id="rights">10. Tus derechos</h2>
<p>Tienes derecho a acceder a tus datos personales, rectificarlos y suprimirlos, a limitar su tratamiento u oponerte a él, a la portabilidad de los datos y a retirar tu consentimiento en cualquier momento. Estos derechos figuran en los artículos 15 a 21 del RGPD (el derecho de supresión de tus datos, en el <a href="https://eur-lex.europa.eu/legal-content/ES/TXT/?uri=CELEX:32016R0679" rel="noopener">artículo 17</a>), y el derecho a retirar el consentimiento, en el artículo 7.3 del RGPD. Salvo los registros cifrados de <em>Amigos</em> (sección 12), que no podemos leer, no guardamos datos del juego en nuestros servidores. Para borrar tus datos, sigue los pasos de la <a href="{R}es/koselig/delete-data/">página sobre la eliminación de datos</a> (en el juego la abre <strong>Ajustes → Borrar mis datos</strong>): elimina la aplicación, borra la copia en tu perfil de Google Play Games y, en iPhone, detén la copia en iCloud en los ajustes de iOS. Si usas <em>Amigos</em>, borra esos datos con <em>Borrar mi perfil</em> en <em>Amigos</em>; <strong>Ajustes → Borrar mis datos</strong> te lo ofrece primero. No podemos encontrar los datos de <em>Amigos</em> a partir de tu correo: no están vinculados a tu correo, a tu Apple ID ni a tu cuenta de Google (artículo 11 del RGPD). Además, se borran solos como mucho 30 días después de la última vez que abriste el juego (sección 12). En el juego, <strong>Ajustes → Restablecer mis estadísticas</strong> borra las estadísticas y los informes de fallos sin enviar guardados en tu dispositivo, y las nuevas estadísticas ya no se vinculan con las anteriores. Las estadísticas ya enviadas no están vinculadas a ti y se eliminan automáticamente como se describe en la sección 9; también puedes pedirnos por correo que las eliminemos, aunque, como no están vinculadas a ti, normalmente no podemos saber qué datos son tuyos (artículo 11 del RGPD). Las solicitudes sobre datos publicitarios pueden dirigirse a Google a través de los enlaces anteriores. Siempre puedes escribirnos a <a href="mailto:{EMAIL}">{EMAIL}</a>; respondemos en el plazo de un mes. También tienes derecho a presentar una reclamación ante una autoridad de control —en Polonia, el <a href="https://uodo.gov.pl/" rel="noopener">Presidente de la Oficina de Protección de Datos Personales (UODO)</a>— o ante la autoridad de tu país.</p>

<h2 id="website">11. Este sitio web</h2>
<p>coffeebeansstudio.eu es un sitio web estático. No usa <strong>cookies, analítica ni fuentes o scripts de terceros</strong>. Está alojado en <strong>GitHub Pages</strong> (GitHub, Inc.), y te llega a través de <strong>Cloudflare</strong>, que presta el servicio de nombres de dominio y entrega las páginas. Estos proveedores pueden tratar tu dirección IP y datos técnicos de las solicitudes en los registros de sus servidores, por motivos de seguridad y para servir el sitio. Consulta la <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement" rel="noopener">Declaración de privacidad de GitHub</a> y la <a href="https://www.cloudflare.com/privacypolicy/" rel="noopener">Política de privacidad de Cloudflare</a>.</p>

<h2 id="friends">12. Amigos</h2>
<p><strong>Qué es.</strong> Desde la versión 1.0.20 puedes añadir hasta 20 amigos por invitación y ver hasta dónde han llegado. No creas ninguna cuenta, y no hay chat, ni clasificaciones públicas, ni búsqueda de desconocidos. <em>Amigos</em> está desactivado hasta que tú mismo crees un perfil: eliges un apodo y un héroe. El apodo te lo inventas tú: no hace falta poner tu nombre real, y no te lo pedimos.</p>
<p><strong>Qué ven tus amigos.</strong> Tu apodo, tu héroe, cuántos niveles llevas completados y tus estrellas. Tu héroe va vestido como tu niño y, si tienes la compra «Versión completa sin anuncios», lleva el traje «Luciérnaga». Tu amigo también ve qué pegatinas te faltan (para poder regalarte una) y los regalos, bromas y pegatinas que le envías. Nada más. El apodo tiene de 1 a 16 caracteres; el juego no acepta en él direcciones de correo, enlaces ni números de teléfono.</p>
<p><strong>Qué se guarda en el servidor.</strong> Lo que ven tus amigos: tu apodo, tu héroe y su ropa, los niveles completados y las estrellas, si tienes la versión completa, tus pegatinas, la fecha de tu última victoria y los regalos y las travesuras que envías. Todo ello está protegido con cifrado de extremo a extremo y se guarda en la UE, en servidores de Google: solo pueden leerlo tus amigos, ni nosotros ni Google. Para que la función sea segura y funcione, Google trata también por cuenta nuestra datos técnicos: tu dirección IP, identificadores técnicos e información sobre la aplicación y el dispositivo, también en EE. UU.; en iPhone, Apple recibe parte de esa información. No se usan para anuncios ni estadísticas.</p>
<p><strong>Qué no te pedimos.</strong> Tu nombre real, correo, teléfono, dirección ni ubicación.</p>
<p><strong>Invitaciones.</strong> Envía la invitación solo a la persona a la que quieras invitar: quien la recibe ve tu apodo, tus niveles, tus estrellas y tu héroe, y puede hacerse amigo tuyo. El juego lee el portapapeles solo cuando pulsas tú el botón de pegar, y de ahí toma solo la invitación.</p>
<p><strong>Dónde más se guardan los datos.</strong> En tu teléfono y en la copia del juego en la nube (iCloud en iPhone, Google Play Games en Android) están tu perfil, tu lista de amigos, lo último que llegó de ellos, la lista de bloqueados y los regalos, las travesuras y las pegatinas, para que tus amigos vuelvan cuando reinstales el juego o cambies de teléfono. Esa copia la guardan Apple o Google en tu cuenta; nosotros no la leemos. Si le pones a un amigo tu propia etiqueta, solo la ves tú.</p>
<p><strong>Plazos.</strong> Los datos de <em>Amigos</em> se guardan en el servidor como mucho 30 días desde la última vez que abriste el juego y después se borran. Los datos técnicos que <em>Amigos</em> necesita para funcionar se guardan hasta que uses <em>Borrar mi perfil</em>. Si no llega nada de un amigo durante 30 días, desaparece de tu lista; si vuelve, basta con añadiros de nuevo. Si vas a eliminar el juego para siempre, pulsa antes <em>Borrar mi perfil</em> en <em>Amigos</em>.</p>
<p><strong>Lo que puedes hacer.</strong></p>
<ul>
<li><em>Borrar mi perfil</em> (en <em>Amigos</em>; <em>Ajustes → Borrar mis datos</em> también te lo ofrece primero): borra tus datos de <em>Amigos</em> del servidor, del teléfono y de la copia en la nube; los restos técnicos que ya no se pueden leer se borran en un plazo de 30 días. Sin conexión, el borrado termina la próxima vez que abras el juego con internet. Tus amigos dejarán de verte. Tu progreso y las pegatinas recibidas se quedan.</li>
<li><em>Quitar de amigos</em>: esa persona deja de recibir tus novedades. Los demás amigos se quedan.</li>
<li><em>Bloquear</em>: los regalos, las travesuras y las pegatinas entre vosotros quedan desactivados por ambas partes; seguís viendo vuestro progreso. <em>Desbloquear</em> está en el mismo sitio.</li>
<li><em>Denunciar el apodo</em>: abre un correo para nosotros con el apodo de ese amigo y los datos que necesitamos para revisar la denuncia. Tratamos ese correo como cualquier otro que nos envíes: vemos tu dirección, te respondemos y lo borramos si nos lo pides.</li>
<li><em>Cambiar mi código</em>: las invitaciones antiguas dejan de funcionar al instante; tus amigos se quedan.</li>
</ul>
<p>Ten en cuenta: lo que el teléfono de un amigo ya ha recibido se queda en él hasta que te quite de amigos y, desde la versión 1.0.21, como mucho 30 días sin noticias tuyas. No tenemos acceso al teléfono de nadie.</p>
<p><strong>Países.</strong> <em>Amigos</em> no está disponible en algunos países: allí no aparece el botón ni se envía ninguna solicitud. El juego se guía por el país de tu cuenta de App Store o Google Play y, si no puede saberlo, por la región de tu teléfono. Tu dirección IP no se usa para esto.</p>

<h2 id="changes">13. Cambios</h2>
<p>Si la aplicación empieza a hacer algo nuevo con los datos —por ejemplo, una nueva red publicitaria o analítica—, actualizaremos esta página antes de que el cambio llegue a la aplicación y cambiaremos la fecha que figura abajo.</p>
""",
    # terms
    t_title="Condiciones de uso — Coffee Beans Studio",
    t_desc="Condiciones breves y honestas para Koselig y otros juegos de Coffee Beans Studio.",
    t_h1="Condiciones de uso",
    t_sub="Koselig y otros juegos de Coffee Beans Studio",
    terms_html="""
<p class="note">La versión jurídicamente vinculante es la <a href="{R}terms/">inglesa</a>. Esta traducción se ofrece para tu comodidad.</p>
<p>Estas condiciones se aplican cuando usas <strong>Koselig</strong> u otro juego de <strong>Coffee Beans Studio</strong> (Dzmitry Kurtsikau, Polonia). Al jugar, las aceptas. Son breves a propósito.</p>

<h2>1. Jugar</h2>
<p>Te concedemos un derecho personal, no exclusivo e intransferible a instalar nuestros juegos y jugar a ellos en dispositivos de tu propiedad o bajo tu control, para tu propio uso no comercial. Te pedimos que no copies, revendas, apliques ingeniería inversa ni redistribuyas el juego o sus gráficos, salvo en la medida en que la ley lo permita.</p>

<h2>2. Las tiendas</h2>
<p>Descargas nuestros juegos del Apple App Store o de Google Play, y sus condiciones también se aplican. A las aplicaciones descargadas del App Store se les aplica, además de estas condiciones, el <a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/" rel="noopener">Contrato de licencia de usuario final estándar</a> de Apple. Apple y Google no son responsables del juego ni de su soporte.</p>

<h2>3. Anuncios y la compra «Versión completa sin anuncios»</h2>
<p>Descargar Koselig no cuesta nada. El juego solo muestra un video corto con recompensa cuando tú lo eliges: para una pista o la comprobación <em>¿Atascado?</em>, para saltar un nivel, para el regalo del día o para abrir ya el siguiente nivel. Sin la compra, después de los primeros niveles se abre un nivel nuevo cada día, o al momento con un video. Los anuncios los proporciona Google AdMob; no controlamos su contenido ni somos responsables de los productos de terceros que se anuncian en ellos.</p>
<p>«Versión completa sin anuncios» (desde la versión 1.0.20, «Edición de Coleccionista»; en versiones anteriores, «Sin anuncios») es una compra no consumible de pago único. Abre de inmediato todos los niveles y el final, y hace que las pistas, la comprobación <em>¿Atascado?</em> y el regalo del día funcionen sin videos; el número de pistas y comprobaciones por nivel no cambia. La tienda muestra el precio antes del pago. Los pagos, reembolsos y cancelaciones los gestionan Apple o Google según sus políticas. La compra está vinculada a tu ID de Apple o a tu cuenta de Google y puede restaurarse después de reinstalar el juego (Ajustes → <em>Restaurar</em>).</p>

<h2>4. Tu progreso</h2>
<p>El progreso se guarda en tu dispositivo y, en iPhone, también en tu propia cuenta de iCloud; en Android, también en Google Play Games si has iniciado sesión. Si eliminas la aplicación o pierdes el dispositivo, no podremos recuperarlo; puede volver desde iCloud en iPhone o desde Google Play Games en Android.</p>

<h2>5. Amigos</h2>
<p><em>Amigos</em> es opcional y no está disponible en todos los países. Tus amigos ven tu apodo, así que elige uno que no insulte ni amenace a nadie y con el que no te hagas pasar por otra persona; el juego no acepta enlaces, direcciones de correo ni números largos en el apodo y filtra las palabras ofensivas. No uses apodos, regalos ni travesuras para acosar o intimidar a nadie. La tarjeta de cada amigo tiene <em>Bloquear</em> (ya no os enviaréis regalos ni travesuras), <em>Quitar de amigos</em> y <em>Denunciar el apodo</em>, que abre un correo para nosotros con tu denuncia de ese apodo. Podemos cambiar o desactivar <em>Amigos</em>.</p>

<h2>6. Cambios y disponibilidad</h2>
<p>Podemos actualizar el juego —añadir, cambiar o quitar niveles y funciones— y podemos dejar de ofrecerlo. Haremos lo posible por que siga funcionando, pero no podemos prometer que esté siempre disponible ni libre de errores.</p>

<h2>7. Responsabilidad</h2>
<p>El juego se ofrece «tal cual». En la medida en que la ley lo permita, no somos responsables de daños indirectos ni de la pérdida de datos. Nada de lo dispuesto en estas condiciones limita la responsabilidad que la ley no permite limitar, ni tus derechos como consumidor conforme a las leyes de tu país.</p>

<h2>8. Legislación aplicable</h2>
<p>Estas condiciones se rigen por la legislación de Polonia. Si eres consumidor, conservas además la protección de las normas imperativas del país donde vives.</p>

<h2>9. Contacto</h2>
<p>Preguntas o reclamaciones: <a href="mailto:{EMAIL}">{EMAIL}</a>. Cómo tratamos los datos se explica en la <a href="{R}es/privacy/">Política de privacidad</a>.</p>
""",
    # support
    s_title="Soporte — Coffee Beans Studio",
    s_desc="Ayuda con Koselig: restaurar la compra «Versión completa sin anuncios», empezar de nuevo un nivel, cambiar el idioma o el consentimiento para los anuncios, y eliminar tus datos.",
    s_h1="Soporte",
    s_sub="Leemos todos los mensajes",
    s_mail_h="Escríbenos",
    s_mail_p="Cuéntanos el modelo de tu teléfono, la versión del juego y qué ocurrió. Una captura de pantalla ayuda mucho.",
    s_faq_h="Preguntas",
    faq=[
        ('¿Cómo restauro la compra «Versión completa sin anuncios»?', 'Toca ☰ en la esquina superior derecha para abrir los Ajustes y luego toca <em>Restaurar</em> junto a <em>Versión completa sin anuncios</em> (desde la versión 1.0.20, <em>Edición de Coleccionista</em>). Usa el mismo ID de Apple o la misma cuenta de Google con los que la compraste. Cada vez que se inicia, el juego comprueba la compra con la tienda, así que tras una reinstalación también vuelve sola en cuanto la tienda responde.'),
        ('¿Cómo vuelvo a empezar un nivel?', 'Abre Ajustes y toca <em>Reiniciar nivel</em>; luego toca <em>¿Seguro? Toca otra vez</em> para confirmar. Así se reinicia el nivel actual. Para borrarlo todo —todo el progreso y los ajustes—, elimina la aplicación.'),
        ('¿Cómo cambio el idioma?', 'Ajustes → <em>Idioma</em>. Koselig está disponible en español, English, Deutsch, Français, Italiano, Polski y Русский. <em>Del sistema</em> sigue el idioma de tu teléfono.'),
        ('¿Cuándo muestra anuncios el juego?', 'Solo cuando tú eliges ver un video corto: para una pista o la comprobación <em>¿Atascado?</em>, para saltar un nivel, para el regalo del día o para abrir ya el siguiente nivel. No hay banners ni anuncios emergentes. Con <em>Versión completa sin anuncios</em> no hay ningún video.'),
        ('¿Cómo cambio mi consentimiento para los anuncios?', 'En Ajustes, toca <em>Cambiar</em> junto a <em>Anuncios y datos</em>: se vuelve a abrir el formulario de consentimiento de Google. Esta opción aparece en las regiones donde se aplican las normas de consentimiento.'),
        ('¿Puedo guardar una posición y volver a ella?', 'Sí. En Ajustes → <em>Partidas</em> hay tres espacios: <em>Guardar</em> almacena la posición actual y <em>Cargar</em> la recupera.'),
        ('¿Qué es el «Nivel del día»?', 'Cuando superas los 24 niveles del camino invernal, en el mapa se ilumina una casita. Dentro te espera cada día un nivel nuevo en la bandeja grande de 8×8. Su dificultad se ajusta a cómo recorriste el camino y nunca baja de la del final. Si hoy no lo resuelves, mañana te espera el mismo nivel.'),
        ('¿Cómo consigo la mesa «Bosque»?', 'Abre el <em>Regalo del día</em> en tres días distintos; no hace falta que sean seguidos. El tercer día, la caja trae la mesa <em>Bosque</em>, y tu bandeja ya estará encima. Con la <em>Versión completa sin anuncios</em>, la mesa es tuya desde el principio.'),
        ('¿Cómo desactivo el aviso de nueva versión?', 'Solo llega si permitiste los recordatorios. Para quitarlo, abre los Ajustes del juego (☰) y desactiva <em>Recordatorios</em>; así se desactivan también los demás recordatorios del juego. También puedes desactivar las notificaciones de Koselig en los ajustes del teléfono.'),
    ],
    s_del_h="Eliminar tus datos",
    s_del_p="Koselig no tiene cuentas. El progreso se guarda en tu dispositivo y, en iPhone, también en tu iCloud; en Android, en Google Play Games si has iniciado sesión. Para borrarlo, elimina la aplicación y, en Android, también los datos de Koselig en tu perfil de Play Games; <em>Ajustes → Borrar mis datos</em> en el juego abre la <a href=\"{R}es/koselig/delete-data/\">página sobre la eliminación de datos</a> con todos los pasos, también para iCloud. Las estadísticas se desactivan con <em>Estadísticas</em> en los ajustes. Junto al interruptor <em>Estadísticas</em>, <em>Restablecer mis estadísticas</em> borra las estadísticas y los informes de fallos sin enviar guardados en tu dispositivo, y las nuevas estadísticas ya no se vinculan con las anteriores. Las estadísticas ya enviadas no están vinculadas a ti y se eliminan solas al terminar el <a href=\"{R}es/koselig/privacy/#retention\">plazo de conservación</a>.",
    # delete data
    d_title="Eliminar tus datos — Koselig",
    d_desc="Cómo eliminar los datos del juego Koselig: la aplicación en el teléfono, las copias en iCloud y Google Play Games, las estadísticas y los informes de fallos, los datos publicitarios.",
    d_h1="Eliminar tus datos",
    d_sub="Koselig, de Coffee Beans Studio",
    delete_html="""
<p><strong>Koselig</strong> no tiene cuentas, así que no hay ninguna cuenta que eliminar. No guardamos tu progreso en nuestros servidores. Si usas <em>Amigos</em>, nuestro servidor guarda tus datos de <em>Amigos</em> cifrados; más abajo te explicamos cómo borrarlos.</p>

<p>En el juego, <em>Ajustes → Borrar mis datos</em> abre esta página. A continuación te explicamos dónde se guarda cada tipo de datos y cómo eliminarlo.</p>

<h2>Datos en tu dispositivo</h2>
<p>El progreso, las partidas guardadas, los ajustes, el estado de la compra «Versión completa sin anuncios» y tu elección sobre el consentimiento publicitario se guardan en tu teléfono. <strong>Para borrarlo todo, elimina la aplicación</strong>:</p>
<ul>
<li><strong>iPhone:</strong> mantén el dedo sobre el icono de Koselig → <em>Eliminar app</em> → <em>Eliminar app</em>.</li>
<li><strong>Android:</strong> mantén el dedo sobre el icono de Koselig → <em>Información de la app</em> → <em>Desinstalar</em> (o <em>Almacenamiento → Borrar almacenamiento</em> para conservar la aplicación y borrar sus datos).</li>
</ul>
<p>Eliminar la aplicación no cancela ni elimina la compra «Versión completa sin anuncios»: está vinculada a tu ID de Apple o a tu cuenta de Google y puedes restaurarla más adelante.</p>

<h2>Copia en iCloud (iPhone)</h2>
<p>En iPhone, el progreso y las partidas guardadas también se copian a tu propia cuenta de iCloud. Esa copia la guarda Apple con tu Apple ID; nosotros no la leemos ni podemos eliminarla, y eliminar la aplicación no la borra. Para detener la copia, desactiva el interruptor de Koselig en <em>Ajustes → [tu nombre] → iCloud → Ver todo</em>. Puedes gestionar los datos de tu Apple ID y solicitar su eliminación a Apple en <a href="https://privacy.apple.com/" rel="noopener">privacy.apple.com</a>.</p>
<p>Koselig no usa Game Center: para el guardado en iCloud basta con tu Apple ID.</p>
<h2>Copia en Google Play Games (Android)</h2>
<p>En Android, si has iniciado sesión en Google Play Games, el progreso y las partidas guardadas también se copian a tu cuenta de Google. Esa copia la guarda Google; nosotros no podemos leerla ni eliminarla por ti. Puedes:</p>
<ul>
<li>eliminar los datos de Koselig en tu perfil de Play Games, donde se pueden borrar los datos de un solo juego: <a href="https://play.google.com/games/profile" rel="noopener">play.google.com/games/profile</a>;</li>
<li>gestionar o eliminar tus datos en tu <a href="https://myaccount.google.com" rel="noopener">cuenta de Google</a>;</li>
<li>detener la copia: cierra la sesión de Google Play Games en el teléfono o no la inicies; así el progreso se queda solo en el teléfono.</li>
</ul>
<p>Si el juego sigue instalado y la sesión sigue iniciada, el progreso se volverá a copiar la próxima vez que juegues.</p>
<p>Las partidas guardadas dentro de tu cuenta de Google o de Apple las gestionas tú a través de los servicios de Google y Apple; nosotros no tenemos acceso a ellas.</p>
<p>Si Koselig también está instalado en otro dispositivo con el mismo Apple ID o la misma cuenta de Google, ese dispositivo volverá a subir su progreso a la nube: elimina la aplicación también allí o desactiva en él la copia.</p>
<h2>Amigos</h2>
<p>Si usas <em>Amigos</em>, borra sus datos con <em>Borrar mi perfil</em> en <em>Amigos</em>. Si tienes perfil, <em>Ajustes → Borrar mis datos</em> también te lo ofrece primero y después abre esta página. Al borrarlo se elimina al instante:</p>
<ul>
<li>tus datos de <em>Amigos</em> en el servidor;</li>
<li>los datos técnicos creados para <em>Amigos</em>; los restos técnicos que ya no se pueden leer se borran en un plazo de 30 días;</li>
<li>el perfil y la lista de amigos de tu teléfono;</li>
<li>tus amigos en la copia en la nube (iCloud o Google Play Games): allí queda una marca de borrado, y tu otro dispositivo también borra a tus amigos.</li>
</ul>
<p>Tu progreso en el juego se queda, incluidas las pegatinas recibidas de amigos y el registro de regalos y bromas (sin apodos). Si no tienes internet, el borrado se completa la próxima vez que abras el juego con conexión. Tus amigos dejarán de verte.</p>
<p>Para quitar solo a una persona, usa <em>Quitar de amigos</em>: dejará de recibir tus novedades. Lo que su teléfono ya ha recibido se queda en él hasta que te quite de amigos y, desde la versión 1.0.21, como mucho 30 días sin noticias tuyas. No tenemos acceso al teléfono de nadie.</p>
<p><strong>Eliminar solo la aplicación no borra al instante los datos del servidor.</strong> Los datos de <em>Amigos</em> se guardan en el servidor como mucho 30 días desde la última vez que abriste el juego y después se borran. Los datos técnicos que <em>Amigos</em> necesita para funcionar se guardan hasta que uses <em>Borrar mi perfil</em>. Por eso, usa primero <em>Borrar mi perfil</em> y después elimina el juego.</p>
<p>No podemos encontrar los datos de <em>Amigos</em> a partir de tu correo: no están vinculados a tu correo, a tu Apple ID ni a tu cuenta de Google (artículo 11 del RGPD). Por eso solo puede borrarlos <em>Borrar mi perfil</em>, en el juego. Si tienes preguntas, escríbenos a <a href="mailto:{EMAIL}">{EMAIL}</a>. Más detalles en la sección 12 de la <a href="{R}es/koselig/privacy/#friends">política de privacidad</a>.</p>
<h2>Analítica e informes de fallos</h2>
<p>Las estadísticas y los informes de fallos (Google Firebase) no están vinculados a tu nombre ni a tu correo. Para dejar de recopilarlos, desactiva <em>Estadísticas</em> en los <em>Ajustes</em> del juego (o recházalo en el formulario de consentimiento, donde se muestre). Junto al interruptor <em>Estadísticas</em>, <em>Restablecer mis estadísticas</em> borra las estadísticas y los informes de fallos sin enviar guardados en tu dispositivo, y las nuevas estadísticas ya no se vinculan con las anteriores. Las estadísticas ya enviadas no están vinculadas a ti y se eliminan automáticamente al terminar el plazo de conservación descrito en la sección 9 de nuestra <a href="{R}es/koselig/privacy/#retention">política de privacidad</a>.</p>
<p>También puedes escribir a <a href="mailto:{EMAIL}?subject=Delete%20my%20data">{EMAIL}</a>: te responderemos en el plazo de un mes. Como las estadísticas no están vinculadas a ti, normalmente no podemos saber qué datos son tuyos (artículo 11 del RGPD); en ese caso te lo diremos, y los datos se eliminarán igualmente de forma automática.</p>
<h2>Datos publicitarios</h2>
<p>Los anuncios de Koselig los proporciona Google AdMob. Los datos que recopila Google están bajo el control de Google. Puedes:</p>
<ul>
<li>restablecer o eliminar el ID de publicidad de Android: <em>Ajustes → Google → Anuncios</em>;</li>
<li>cambiar tu consentimiento en el juego: <em>Ajustes → Anuncios y datos</em>;</li>
<li>gestionar o eliminar los datos de tu cuenta de Google: <a href="https://myadcenter.google.com/" rel="noopener">Mi Centro de Anuncios</a> y <a href="https://myaccount.google.com/data-and-privacy" rel="noopener">Datos y privacidad de Google</a>;</li>
<li>leer cómo usa Google los datos de las aplicaciones: <a href="https://policies.google.com/technologies/partner-sites" rel="noopener">policies.google.com</a>.</li>
</ul>

<h2>Correos que nos enviaste</h2>
<p>Si nos escribiste y quieres que borremos tus mensajes, envía una solicitud a <a href="mailto:{EMAIL}?subject=Delete%20my%20data">{EMAIL}</a> desde la misma dirección. Los borraremos en un plazo de 30 días y te lo confirmaremos.</p>
<p>Más información: <a href="{R}es/koselig/privacy/">Política de privacidad</a>.</p>
""",
    nf_title="Página no encontrada — Coffee Beans Studio",
    nf_h1="Esta página se apagó como una vela",
    nf_p="Puede que la dirección esté mal escrita o que la página se haya movido.",
    nf_cta="Volver al estudio",
)

# ─────────────────────────────── DEUTSCH ───────────────────────────────
# Термины игры — колонка «de» единого источника строк игры (teksty_gen.py в репозитории игры); правовые тексты — смысл английских без изменений.
L["de"] = dict(
    name="Deutsch", short="DE", date="25. Dezember 2026",
    nav_koselig="Koselig", nav_support="Hilfe", skip="Zum Inhalt springen", lang_label="Sprache",
    foot_legal="Datenschutz", foot_terms="Nutzungsbedingungen", foot_support="Hilfe", foot_delete="Daten löschen",
    home_title="Coffee Beans Studio – unabhängige Spiele fürs Handy",
    home_desc='Coffee Beans Studio ist ein kleines unabhängiges Studio. Koselig, ein gemütliches Legespiel im Holzrahmen, ist im App Store und bei Google Play erschienen. Als Nächstes: BUGS: Arcade Salon, ein Retro-Weltraumshooter im CRT-Look.',
    hero_eyebrow="Coffee Beans Studio",
    hero_h1="Kleine Spiele,<br>mit Sorgfalt gemacht",
    hero_p='Wir sind Coffee Beans Studio. Unser erstes Spiel, Koselig, ist im App Store und bei Google Play erschienen; das zweite, BUGS, ist in Arbeit.',
    hero_cta="Koselig kennenlernen",
    hero_cta_bugs="BUGS kennenlernen",
    ch1_h="In Ruhe aufgebrüht",
    ch1_p="Coffee Beans Studio ist ein kleines unabhängiges Studio. Uns liegen Regeln, die man in einer Minute versteht, und ehrliches Design am Herzen. Koselig ist ein ruhiges Rätsel aus Holz, Leinen und Kerzenschein; BUGS ist ein leuchtender Arcade-Shooter aus glühenden Zeichen.",
    ch2_h="Koselig",
    ch2_sub="Ein Legespiel im Holzrahmen",
    ch2_p="Lege jedes Teil in den Holzrahmen. Ein Winterweg mit 24 Levels führt von kleinen 4×4-Rahmen bis zu 8×8, und ein Junge trägt einen kleinen Tannenbaum nach Hause: Für jedes gelöste Level hängt ein neues Schmuckstück daran.",
    ch2_cta="Mehr zum Spiel",
    hb_sub="Ein Retro-Weltraumshooter im CRT-Look",  # блок BUGS на главной (игра на английском; страница /bugs/ — только английская)
    hb_p="Zwei Weltraumshooter in einem leuchtenden Terminal: 300 Wellen und 100 Bossgegner aus ASCII-Zeichen.",
    hb_note="iPhone und iPad · auf Englisch",
    # главная 02.12.2026: Koselig вышел (App Store 1.0.14), список и «Новое» — из карточки App Store 1.0.14
    hk_feats=[
        'Bis zu drei Sterne für jeden Rahmen',
        'Tipps nur, wenn du fragst: Rahmen prüfen, eine fast richtige Anordnung korrigieren oder ein Teil legen',
        'Sieben Rahmen, vier Tische, fünf Materialien für die Teile',
        'Keine Banner und keine Pop-up-Werbung',
    ],
    hk_store_alt="Laden im App Store",
    gp_store_alt='Jetzt bei Google Play',
    hk_store_note='iPhone, iPad und Android',
    hn_h="Neu in Koselig",
    hn_p='Nach Level 24 leuchtet auf der Karte ein Häuschen auf, und darin wartet jeden Tag ein neues <em>Level des Tages</em>. Ein vierter Tisch, <em>Wald</em>, mit Lagerfeuer am Abend und Mond in der Nacht. Ein neuer Tipp, <em>Puzzle</em>: Bildstücke auf den Teilen zeigen, wohin jedes gehört. Und Level 1 bis 19 sind jetzt sofort offen.',
    word_q="koselig",
    word_def="<em>Norwegisch</em> – gemütlich, warm, angenehm vertraut. Das Gefühl von Kerzenlicht, einer Wolldecke und guter Gesellschaft.",
    end_h="Schreib uns",
    end_p="Fragen, Ideen oder ein Fehler in einem unserer Spiele? Wir lesen jede Nachricht.",
    # Koselig
    k_title='Koselig – ein gemütliches Legespiel im Holzrahmen für iPhone, iPad und Android',
    k_desc='Koselig ist ein ruhiges Legespiel im Holzrahmen: 24 Level auf einem Winterweg, bis zu drei Sterne für jeden Rahmen, Tipps nur, wenn du danach fragst, und am Ende des Wegs jeden Tag ein neues Level des Tages. Im App Store und bei Google Play.',
    k_eyebrow="Ein Spiel von Coffee Beans Studio",
    k_h1="Koselig",
    k_lead="Ein gemütliches Legespiel im Holzrahmen. Lege jedes Teil in den Rahmen und hilf einem Jungen, seinen kleinen Baum nach Hause zu tragen.",
    k_about_h="Rätseln ohne Eile",
    k_about_p=[
        'Koselig ist ein ruhiges Holzpuzzle, das wirkt, als läge es vor dir auf dem Tisch. Zieh ein Teil mit dem Finger, tippe, um es zu drehen, tippe doppelt, um es zu wenden – und fülle jedes Feld des Rahmens. Jeder volle Rahmen gilt als gelöst, und manche Rahmen verbergen eine perfekte Lösung, bei der sich keine zwei gleichfarbigen Teile berühren.',
        'Ein Winterweg im Laternenlicht führt durch 24 Level, von kleinen 4×4-Rahmen bis zu 8×8. Jedes Kapitel bringt dir zuerst in einem kleinen Rahmen einen Kniff bei und gibt dir dann ein Level, in dem du ihn selbst anwendest. Ein Junge trägt einen kleinen Tannenbaum den Weg entlang nach Hause, und für jedes gelöste Level hängt ein neues Schmuckstück daran.',
        'Das Spiel zeigt dir nie von sich aus eine Lösung. Wenn du nicht weiterkommst, tippe auf <em>Verrannt?</em> – die Tipps öffnen sich nacheinander, vom leichtesten an: <em>Noch lösbar?</em> sagt dir nur, ob deine Stellung noch lösbar ist, <em>Korrigieren</em> macht aus einer fast richtigen Anordnung eine, die du zu Ende legen kannst, und <em>Nächster Zug</em> legt ein Teil an seinen Platz. Ab Level 7 gibt es außerdem <em>Puzzle</em>: Bildstücke auf den Teilen zeigen, wohin jedes gehört. Ab Level 8 kannst du ein Level überspringen und später für sein Schmuckstück zurückkommen.',
    ],
    k_feat_h="Was drinsteckt",
    k_feats=[
        ('In deinem Tempo', 'Level 1 bis 19 sind sofort offen. Level 20 bis 24 heißen <em>Letztes Kapitel</em>: jeden Tag ein neues Level oder das nächste sofort mit einem kurzen Video. Die <em>Vollversion ohne Werbung</em> öffnet sofort alle Level und das Finale.'),
        ('Ein Winterweg', '24 Level, von 4×4-Rahmen bis zu 8×8. Am Ende wartet der kleine Baum am Kamin – mit dem Schmuck, den du gesammelt hast.'),
        ('Level des Tages', 'Alle 24 gelöst? Dann leuchtet auf der Karte ein Häuschen auf, und darin wartet jeden Tag ein neues Level im großen 8×8-Rahmen. Es richtet sich danach, wie du den Weg gespielt hast, und ist nie leichter als dessen Ende. Heute nicht gelöst? Morgen wartet dasselbe Level.'),
        ('Sterne', 'Bis zu drei Sterne für jeden Rahmen. Zu prüfen, ob der Rahmen noch lösbar ist, kostet nie einen Stern; die stärkeren Tipps kosten einen.'),
        ('Geschenk des Tages', 'Jeden Tag wartet auf der Karte eine Geschenkschachtel. Unter <em>i</em> siehst du alle Preise und ihre Chancen. Zwei Versuche am Tag, jeder für ein kurzes Video – mit der <em>Vollversion ohne Werbung</em> ganz ohne Videos. Darin: Schmuck für den Baum, ein magisches Teil, eine Levelregel, die Fehlersuche, <em>Puzzle für ein Level</em>, ein Sternamulett oder der seltene Sticker <em>Goldkleeblatt</em>. Erinnerungen gibt es nur, wenn du sie erlaubst.'),
        ('Sticker und Album', 'Neue Sticker zeigt dir <em>Tadaa!</em> im Siegfenster. Das <em>Album</em> auf der Karte ist ein Stickerbuch mit 28 Stickern, und bei jedem steht, wie du ihn bekommst.'),
        ('Vier Tische', 'Eiche, Leinen und Nuss – auf jedem regt sich leise etwas: eine Kerze, Dampf über dem Tee, Lavendel im Wind. Und <em>Wald</em>: Abends brennt ein Lagerfeuer, nachts scheint der Mond. Ihn bringt dein drittes <em>Geschenk des Tages</em> (die Tage müssen nicht aufeinanderfolgen); mit der <em>Vollversion ohne Werbung</em> gehört er dir sofort.'),
        ('Rahmen und Teile', 'Rahmen aus Kiefer, Nuss, Stein, Stahl, Messing, Olive und Kirsche. Teile in Lack, Holz, Stein, Metall und Terrazzo – und ihr Klacken klingt je nach Material anders.'),
        ('Die Katze', 'Lässt du das Spiel eine Weile liegen, stibitzt vielleicht eine Katzenpfote ein Teil vom Tisch. Es kommt immer zurück, und die Katze lässt sich in den Einstellungen abschalten.'),
        ('Spielstände', 'Drei Speicherplätze für Anordnungen, zu denen du später zurückkehren willst.'),
        ('Sieben Sprachen', 'Deutsch, English, Español, Français, Italiano, Polski und Русский.'),
    ],
    k_ads_h="Fair in Sachen Werbung",
    k_ads_p="Keine Banner und keine Pop-up-Werbung. Ein kurzes Video läuft nur, wenn du es selbst wählst: für einen Tipp oder die Prüfung mit <em>Verrannt?</em>, um ein Level zu überspringen, für das Geschenk des Tages oder um das nächste Level sofort zu öffnen. Ein optionaler Kauf, <em>Vollversion ohne Werbung</em>, öffnet sofort alle Level und das Finale und entfernt die Videos.",
    k_shots_h="Screenshots",
    k_shot_alts=[
        "Die Winterkarte: Ein Junge trägt einen Tannenbaum über einen verschneiten Weg mit Laternen",
        "Ein Nussholzrahmen auf dem Leinentisch, daneben ein lackiertes Teil",
        "Ein Steinrahmen auf dem Nusstisch, mit Teilen aus Holz",
        "Ein Rahmen aus Olivenholz auf dem Eichentisch, mit Teilen aus Stein",
        "Ein Messingrahmen auf dem Leinentisch, mit Teilen aus Metall",
        "Ein Stahlrahmen auf dem Nusstisch, mit Teilen aus Terrazzo",
    ],
    k_platforms='iPhone, iPad und Android · Deutsch, English, Español, Français, Italiano, Polski, Русский',
    k_links_h="Gut zu wissen",
    # legal common
    legal_updated="Stand",
    # privacy
    p_title="Datenschutzerklärung – Koselig",
    p_desc="Wie das Spiel Koselig und coffeebeansstudio.eu mit deinen Daten umgehen: keine Konten, Fortschritt auf deinem Gerät, Google AdMob für freiwillige Belohnungsvideos, Käufe über Apple und Google.",
    p_h1="Datenschutzerklärung",
    p_sub="Koselig und coffeebeansstudio.eu",
    # ИМЯ ПОКУПКИ: решено владельцем 23.12 — «Коллекционное издание» с 1.0.20. Пока в магазинах живёт 1.0.19, главным стоит
    # прежнее имя, а новое названо в §5, условиях §3 и поддержке. Когда 1.0.20 выйдет в обоих магазинах — поменять местами всюду.
    privacy_html="""
<p class="note">Rechtlich verbindlich ist die <a href="{R}koselig/privacy/">englische Fassung</a>. Dies ist eine genaue Übersetzung zur leichteren Orientierung.</p>
<p>Diese Erklärung beschreibt, was mit deinen Daten passiert, wenn du <strong>Koselig</strong> auf dem iPhone oder unter Android spielst und wenn du <strong>coffeebeansstudio.eu</strong> besuchst. Wir haben sie so geschrieben, dass sie dem entspricht, was die App tatsächlich tut.</p>

<h2 id="who">Wer wir sind</h2>
<p>Koselig wird von <strong>Coffee Beans Studio</strong> veröffentlicht. Verantwortlicher für deine personenbezogenen Daten im Sinne der DSGVO ist <strong>Dzmitry Kurtsikau</strong>, eine in Polen ansässige Privatperson („wir“, „uns“). Postanschrift: {ADDRESS}. Wenn du Fragen zum Datenschutz hast, schreib an <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>

<h2 id="short">Das Wichtigste in Kürze</h2>
<ul>
<li>Es gibt <strong>keine Koselig-Konten</strong> und keine Anmeldung bei uns. Nur für Cloud-Spielstände bittet dich das Spiel beim Start unter Android, dich bei Google Play Games anzumelden; auf dem iPhone speichert es in deinem iCloud und nutzt Game Center nicht. Wir fragen nie nach deiner E-Mail-Adresse, deiner Telefonnummer oder deinem echten Namen; nur wenn du „Freunde“ nutzt, denkst du dir selbst einen Spitznamen aus.</li>
<li>Dein Fortschritt und deine Einstellungen werden <strong>auf deinem Gerät gespeichert</strong>; auf dem iPhone zusätzlich in deinem eigenen iCloud, unter Android in deinem Konto bei Google Play Games, wenn du dort angemeldet bist. Wir erhalten sie nicht.</li>
<li>Das Spiel zeigt Werbung <strong>nur, wenn du dich dafür entscheidest</strong>, ein kurzes Belohnungsvideo anzusehen: für einen Tipp oder die Prüfung mit <em>Verrannt?</em>, um ein Level zu überspringen, für das Geschenk des Tages oder um das nächste Level sofort zu öffnen. Es gibt keine Banner und keine Interstitial-Anzeigen. Die Werbung stammt von <strong>Google AdMob</strong>; Google verarbeitet dabei Gerätedaten und Kennungen.</li>
<li>Wo das Gesetz es verlangt (zum Beispiel im EWR, im Vereinigten Königreich und in der Schweiz), wirst du über das Einwilligungsformular von Google um deine <strong>Einwilligung</strong> gebeten, bevor personalisierte Werbung angezeigt wird.</li>
<li>Den optionalen Kauf <strong>„Vollversion ohne Werbung“</strong> wickeln Apple oder Google ab. Deine Zahlungsdaten sehen wir nie.</li>
<li>Koselig nutzt <strong>Google Firebase</strong> für Spielstatistik, Absturzberichte und Spieleinstellungen. Bis der Einwilligungsschritt abgeschlossen ist, sendet das Spiel nichts an Firebase. Im EWR, im Vereinigten Königreich und in der Schweiz wird Firebase nur mit deiner Einwilligung genutzt; anderswo kannst du Statistik und Absturzberichte ausschalten. Der eigene Schalter <em>Statistik</em> in den <em>Einstellungen</em> funktioniert überall, und deine Wahl dort hat Vorrang. Die Statistik enthält weder deinen Namen noch deine E-Mail-Adresse oder Kontakte. Wir verkaufen keine personenbezogenen Daten.</li>
<li>Die Funktion <strong>„Freunde“</strong> ist freiwillig und bleibt aus, bis du ein Profil anlegst; Konten gibt es weiterhin nicht. Was du mit deinen Freunden teilst, ist Ende-zu-Ende-verschlüsselt und liegt in der EU. Deine Einträge werden spätestens 30 Tage, nachdem du das Spiel zuletzt geöffnet hast, gelöscht. Mehr dazu in <a href="#friends">Abschnitt 12</a>.</li>
</ul>

<h2 id="device">1. Daten auf deinem Gerät</h2>
<p>Damit du dort weitermachen kannst, wo du aufgehört hast, speichert Koselig auf deinem Smartphone:</p>
<ul>
<li>Spielfortschritt: freigeschaltete Level, die aktuelle Position der Teile und deine drei Speicherplätze;</li>
<li>Einstellungen: Ton, Sprache sowie die Wahl von Tisch, Rahmen und Teilen;</li>
<li>Fortschritt im Wald (seit Version 1.0.20): Erfahrung, Zapfen (die Spielwährung) und dein Rang; die Ergebnisse der Meisterprüfungen; die im Laden der Füchsin gekauften Sachen und was der Junge gerade trägt; wie viele Videos für Zapfen du an welchem Tag angesehen hast; ob das Geschenk der Füchsin für Spieler früherer Versionen schon angezeigt wurde; und welche Hinweise auf Neues im Spiel du schon gesehen hast;</li>
<li>für Sticker: die Daten der Tage, an denen du gespielt und gewonnen hast, sowie die Zeitzone deines Smartphones und wann sie sich zuletzt geändert hat – damit Sticker fürs Spielen an verschiedenen Tagen oder zu bestimmten Tageszeiten (zum Beispiel mittags oder abends) richtig gezählt werden und sich nicht einfach durch Verstellen der Uhr verdienen lassen;</li>
<li>ob du den Kauf „Vollversion ohne Werbung“ besitzt;</li>
<li>deine Entscheidung zur Werbeeinwilligung, die das Einwilligungs-SDK von Google auf dem Gerät speichert;</li>
<li>wenn du „Freunde“ nutzt: dein Profil, deine Freundesliste sowie Spitzname, Level, Sterne und Held, die du zuletzt von jedem Freund erhalten hast; verschickte und erhaltene Geschenke und Streiche sowie die Liste der Sticker, die du Freunden geschenkt oder von ihnen bekommen hast (siehe <a href="#friends">Abschnitt 12</a>).</li>
</ul>
<p>Diese Daten bleiben auf deinem Gerät und werden nicht an uns gesendet. Sie werden gelöscht, wenn du die App löschst. <strong>Auf dem iPhone</strong> werden Fortschritt und Spielstände zusätzlich in <strong>dein eigenes iCloud</strong> kopiert (iCloud-Schlüssel-Wert-Speicher), damit du auf einem anderen Gerät oder nach einer Neuinstallation weiterspielen kannst. Diese Kopie speichert Apple unter deiner Apple-ID; wir können sie nicht lesen. Wenn du „Freunde“ nutzt, enthält dieselbe Kopie auch die Daten von „Freunde“: dein Profil und deine Freundesliste. Du kannst das in den iOS-Einstellungen → [dein Name] → iCloud → <em>Alle anzeigen</em> → Koselig ausschalten. <strong>Game Center</strong> nutzt Koselig nicht: Für die iCloud-Spielstände genügt deine Apple-ID. Der Kauf „Vollversion ohne Werbung“ lässt sich jederzeit über Apple oder Google wiederherstellen (Einstellungen → <em>Wiederherstellen</em>).</p>
<p><strong>Unter Android</strong> bittet dich das Spiel beim Start, dich bei <strong>Google Play Games</strong> anzumelden. Bist du angemeldet, werden Fortschritt und Spielstände zusätzlich in deinem Google-Konto gespeichert (gespeicherte Spiele der Google Play Games Services) – so kannst du auf einem anderen Gerät oder nach einer Neuinstallation weiterspielen. Eigene Konten hat Koselig nicht. Diese Kopie speichert Google in deinem Konto; wir können sie nicht lesen, und sie gelangt nicht auf unsere Server. Wenn du „Freunde“ nutzt, enthält dieselbe Kopie auch die Daten von „Freunde“: dein Profil und deine Freundesliste. Über das Play-Games-SDK erhält Google dein Spielerprofil (Spielername und Avatar) und die Spielstanddaten und erhebt außerdem Analyse- und Diagnosedaten dazu, wie sein SDK funktioniert. Mehr dazu in der <a href="https://policies.google.com/privacy" rel="noopener">Datenschutzerklärung von Google</a>. Wenn du dich nicht bei Google Play Games anmeldest oder dich abmeldest, bleibt der Fortschritt nur auf dem Handy.</p>
<p><strong>Was die Cloud-Kopie enthält.</strong> Die Kopie in iCloud oder in Google Play Games enthält alles aus der Liste oben außer deiner Entscheidung zur Werbeeinwilligung. Seit Version 1.0.20 enthält sie außerdem deinen Fortschritt im Wald, die für Sticker verwendete Zeitzone deines Smartphones und einen Vermerk, dass du den Kauf besitzt. Wie bisher speichern Apple oder Google diese Kopie in deinem eigenen Konto; wir können sie nicht lesen.</p>

<h2 id="ads">2. Werbung: Google AdMob</h2>
<p>Koselig nutzt das <strong>Google Mobile Ads SDK</strong> (Google AdMob), um Belohnungsvideos anzuzeigen. Damit ein Video bereitsteht, wenn du eines anforderst, startet die App das SDK gleich beim Öffnen und lädt im Hintergrund ein Video vor. Google kann daher Daten von deinem Gerät erhalten, <strong>auch wenn du nie ein Video ansiehst</strong>.</p>
<p>Zu den Daten, die Google über das SDK erheben und verarbeiten kann, gehören:</p>
<ul>
<li>Gerätekennungen: unter Android die <strong>Werbe-ID</strong>; auf dem iPhone die Anbieter-Kennung (IDFV) und weitere Gerätesignale;</li>
<li>deine <strong>IP-Adresse</strong>, aus der sich ein ungefährer Standort (Land oder Stadt) ableiten lässt;</li>
<li>Geräte- und App-Informationen: Modell, Betriebssystem und Version, Sprache, Bildschirmgröße, App-Version;</li>
<li>Interaktionen mit Anzeigen: welche Anzeigen geladen, angezeigt, bis zum Ende angesehen oder angetippt wurden.</li>
</ul>
<p>Google nutzt diese Daten, um Werbung auszuliefern und zu messen, um Betrug und Missbrauch zu verhindern und – <strong>nur mit deiner Einwilligung, wo diese erforderlich ist</strong> – um Werbung zu personalisieren. Ohne Einwilligung kann Google weiterhin nicht personalisierte oder eingeschränkte Anzeigen ausliefern; auch diese nutzen einige Gerätedaten, um die Häufigkeit zu begrenzen, Anzeigen zu messen und Betrug vorzubeugen.</p>
<p><strong>Auf dem iPhone</strong> bittet Koselig einmal um die Erlaubnis zum Tracking (App Tracking Transparency), bevor Werbung geladen wird. Erlaubst du es, kann Google die Werbekennung von Apple (IDFA) nutzen, um Werbung zu personalisieren und zu messen. Lehnst du ab, steht die IDFA weder der App noch Google zur Verfügung, und das Spiel funktioniert genauso. Du kannst das jederzeit ändern: iOS-Einstellungen → Datenschutz &amp; Sicherheit → Tracking.</p>
<p><strong>Unter Android</strong> deklariert das Google Mobile Ads SDK die Privacy-Sandbox-Berechtigungen für die APIs <strong>Topics</strong> und <strong>Attribution Reporting</strong> sowie für die Werbe-ID der Privacy Sandbox. Unterstützt dein Handy sie, kann Google sie nutzen, um Werbung auszuspielen und zu messen; ausschalten kannst du sie in den Datenschutzeinstellungen für Werbung auf dem Handy.</p>
<p><strong>Weitere Werbenetzwerke.</strong> Werbung in Koselig kommt nur von Google AdMob; Mediation mit anderen Werbenetzwerken nutzen wir nicht, und seit Version 1.0.17 enthält die App (unter Android und auf dem iPhone) keine SDKs anderer Werbenetzwerke. Android-Versionen bis einschließlich 1.0.16 enthielten die SDKs von <strong>Meta Audience Network</strong> und <strong>AppLovin</strong>: Sie zeigten in Koselig keine Werbung, konnten aber beim Start der App ihre eigenen Server kontaktieren und technische Gerätedaten erhalten. Wenn du noch eine solche Version hast, siehe die <a href="https://www.facebook.com/privacy/policy/" rel="noopener">Datenschutzrichtlinie von Meta</a> und die <a href="https://www.applovin.com/privacy/" rel="noopener">Datenschutzerklärung von AppLovin</a>; ein Update des Spiels entfernt diese SDKs. Nehmen wir jemals ein anderes Werbenetzwerk hinzu, aktualisieren wir zuerst diese Erklärung.</p>
<p>Mehr dazu bei Google:</p>
<ul>
<li><a href="https://policies.google.com/technologies/partner-sites" rel="noopener">Wie Google Daten von Websites und Apps verwendet, die Google-Dienste nutzen</a></li>
<li><a href="https://policies.google.com/privacy" rel="noopener">Datenschutzerklärung von Google</a></li>
<li><a href="https://www.google.com/about/company/user-consent-policy/" rel="noopener">Google-Richtlinie zur Einwilligung der Nutzer in der EU</a></li>
<li><a href="https://support.google.com/admob/answer/10113207" rel="noopener">Einwilligungstools von Google für Apps (UMP)</a></li>
<li><a href="https://myadcenter.google.com/" rel="noopener">Mein Werbecenter – Personalisierung von Werbung in deinem Google-Konto verwalten</a></li>
</ul>

<h2 id="consent">3. Deine Einwilligung und wie du sie änderst</h2>
<p>In Regionen, in denen eine Einwilligung erforderlich ist, zeigt Koselig das Einwilligungsformular von Google (User Messaging Platform), bevor Anzeigen angefordert werden. Du kannst zustimmen, ablehnen oder Zwecke auswählen. Deine Entscheidung kannst du im Spiel jederzeit ändern: <strong>Einstellungen → Werbung &amp; Daten</strong> (dieser Punkt erscheint dort, wo die Einwilligungsregeln gelten). Direkt darunter schaltet der eigene, für alle sichtbare Punkt <em>Statistik</em> Spielstatistik und Absturzberichte ein oder aus (siehe Abschnitt 4). Löschst du die App und installierst sie neu, wird deine Entscheidung ebenfalls zurückgesetzt.</p>
<p>Du kannst Werbung auch auf deinem Gerät einschränken: unter Android in <em>Einstellungen → Google → Anzeigen</em> (Werbe-ID zurücksetzen oder löschen); auf dem iPhone in <em>Einstellungen → Datenschutz &amp; Sicherheit → Apple-Werbung</em>.</p>

<h2 id="firebase">4. Spielanalyse und Absturzberichte: Google Firebase</h2>
<p>Koselig nutzt <strong>Google Analytics for Firebase</strong>, <strong>Firebase Crashlytics</strong> und <strong>Firebase Remote Config</strong> (Google). Damit sehen wir, welche Level zu schwer sind, finden und beheben Abstürze und passen Spieleinstellungen ohne App-Update an.</p>
<p><strong>Wann sie aktiv sind.</strong> Wo die Einwilligungsregeln der DSGVO gelten (EWR, Vereinigtes Königreich und Schweiz), wird die Analyse nur eingeschaltet, wenn du im Einwilligungsformular von Google den Zwecken 1, 7, 8, 9 und 10 des IAB TCF zustimmst (Informationen auf dem Gerät speichern, Leistung von Werbung und Inhalten messen, Zielgruppen verstehen, Dienste verbessern), Absturzberichte nur mit den Zwecken 1 und 10. Anderswo sind sie aufgrund unseres berechtigten Interesses (Abschnitt 8) standardmäßig aktiv. Überall schaltet der Schalter <em>Statistik</em> in den <em>Einstellungen</em> sie ein oder aus, und deine Wahl dort hat Vorrang vor dem Einwilligungsformular.</p>
<p><strong>Nichts vor dem Einwilligungsschritt.</strong> Bis der Einwilligungsschritt abgeschlossen ist (wo das Formular angezeigt wird: bis du es beantwortet hast), sendet das Spiel nichts an Firebase. Insbesondere startet es Remote Config nicht und erzeugt keine Firebase-Installations-ID (Firebase Installation ID). Im EWR, im Vereinigten Königreich und in der Schweiz startet Remote Config nur, wenn du Zweck 1 des TCF zustimmst („Informationen auf einem Gerät speichern und/oder abrufen“); anderswo, sobald der Einwilligungsschritt abgeschlossen ist. Lehnst du ab, startet Remote Config überhaupt nicht, und das Spiel läuft mit seinen eingebauten Einstellungen – denselben Werten, die wir in Firebase festlegen. Bis der Einwilligungsschritt abgeschlossen ist, warten Ereignisse zur Nutzung des Spiels – auch die vom Startbildschirm und aus dem Einwilligungsformular selbst – nur im Arbeitsspeicher des Telefons: Sie werden nicht in seinen Speicher geschrieben und nicht an Firebase übergeben. Schaltet der Einwilligungsschritt die Statistik ein, werden sie dann gesendet. Lehnst du ab, lässt sich der Einwilligungsschritt nicht abschließen (zum Beispiel ohne Internetverbindung) oder schließt du das Spiel vorher, werden sie gelöscht und nie gesendet; das Ausschalten des Schalters <em>Statistik</em> löscht sie ebenfalls. Hast du den Schalter <em>Statistik</em> früher selbst eingeschaltet, wird die Statistik ab dem Start des Spiels gesendet – so, wie du es gewählt hast.</p>
<ul>
<li><strong>Analytics</strong> erhält eine von Firebase erzeugte App-Instanz-ID und Ereignisse zur Nutzung des Spiels: Karte angezeigt und warum; Level betreten und von wo aus, geschafft (mit Sternebewertung), zurückgesetzt, verlassen, fortgesetzt oder übersprungen; Schritte der Gesten-Anleitung (Gestenhinweis angezeigt, Geste ausgeführt oder Hinweis übersprungen); dein erster Zug nach dem Start; das Spiel geht in den Hintergrund (auf welchem Bildschirm, wie viele Sekunden nach dem Start, auf welchem Level und nach wie vielen Zügen); die Geschichte des Jungen auf der Karte angezeigt oder geschlossen; Hinweise und die Prüfung <em>Verrannt?</em>; der Hinweis, der erscheint, wenn es auf einem Level eine Weile nicht vorangeht, angezeigt oder geschlossen; Video für einen Hinweis angeboten, angefordert, angesehen, vorzeitig geschlossen, wegen eines Fehlers nicht angezeigt oder nicht verfügbar, sowie der Werbeumsatz, den AdMob für eine angezeigte Anzeige meldet; das Geschenk des Tages auf der Karte angezeigt oder abgeholt und wie seine Belohnung genutzt wurde; die Karte, die dich an ein wartendes Geschenk erinnert, angezeigt oder geschlossen; die Karte mit zwei Wegen zum Weiterspielen nach den ersten Levels angezeigt und wie das nächste Level geöffnet wurde (mit dem Kauf, als Level des Tages oder per Video); ein Tipp, der in diesem Moment nicht gegeben werden konnte, und warum; wie das Einwilligungsformular, die Anfrage nach der Tracking-Erlaubnis, ein Kauf oder ein Video ausgegangen sind; das gewählte Tischmaterial; Fortschritt mit der Kopie in der Cloud zusammengeführt; die Bitte, das Spiel zu bewerten; Einstellungen geöffnet; Kauf „Vollversion ohne Werbung“ gestartet, abgeschlossen, ausstehend oder fehlgeschlagen; dazu technische Ereignisse zur Ladegeschwindigkeit und zu Problemen beim Start (siehe unten). Analytics <strong>erhebt keine Werbekennungen</strong>: Unter Android ist für Analytics die Erfassung der Werbe-ID ausgeschaltet, auf dem iPhone die Erfassung der IDFA und der Anbieter-Kennung (IDFV). Wir verknüpfen die Statistik nicht mit deinem Namen oder deiner E-Mail. (Werbung über AdMob kann die Werbekennung weiterhin entsprechend deiner Einwilligung nutzen – siehe Abschnitte 2 und 3.)</li>
<li>Seit Version 1.0.17 erhält <strong>Analytics</strong> außerdem Ereignisse zu: <strong>Stickern und dem Album</strong> – Sticker erhalten (welcher, seine Stufe von 1 bis 3, auf welchem Level oder außerhalb eines Levels, etwa aus dem Geschenk des Tages oder beim Wolf); Fenster „Neuer Sticker“ nach einem Sieg angezeigt und wie es geschlossen wurde (zum Album, weiter, Tippen daneben oder Zurück-Taste unter Android); Album geöffnet (von wo aus und wie viele Sticker du hast), Seite umgeblättert, Stickerkarte geöffnet (welcher Sticker, schon erhalten oder noch leer, auf welcher Seite), Album geschlossen (wie viele Sekunden es offen war, wie viele Karten geöffnet und wie viele Seiten umgeblättert wurden); <strong>dem Wolf und der Bärenmaske</strong> – Wolfskarte angezeigt (wie sie sich geöffnet hat, wie viele Amulette du hast und ob du die Vollversion besitzt); jede Wahl auf der Karte (den Wolf mit der Bärenmaske überlisten, ein Video ansehen, ein Amulett nutzen, morgen wiederkommen, überspringen, „Jetzt nicht“ oder Tippen neben die Karte); Wolf passiert und wie; Bärenmasken-Rätsel gestartet, ein Tipp darin genutzt (wie er bezahlt wurde und wie viele Teile schon an ihrem Platz lagen), Rätsel neu begonnen, ungelöst verlassen oder gelöst (Sekunden, Züge, Tipps und Neustarts); <strong>der Box des Geschenks des Tages</strong> – Box geöffnet (Level, Tagesnummer, ob du die Vollversion besitzt und ob es der erste oder zweite Versuch ist; einen zweiten Versuch gibt es für ein zweites Video); Tafel mit den Chancen jedes Preises geöffnet (mit den angezeigten Chancen); Box geschlossen, ohne den Preis zu nehmen (wie und ob du dir die Chancen angesehen hattest); Preis abgeholt (bei welchem Versuch und wie); der seltene Sticker „Goldkleeblatt“ aus dem Geschenk zählt wie jeder andere erhaltene Sticker; <strong>dem geöffneten Menü <em>Verrannt?</em></strong> – Level, Sekunden auf dem Level (in Schritten von 10 Sekunden), gemachte Züge, verbleibende Tipps und wie bezahlt wurde (Video, Kauf oder eine Ladung aus dem Geschenk des Tages); <strong>Erinnerungen</strong> – Schritte der Berechtigungsanfrage (unser Fenster angezeigt, deine Antwort in unserem Fenster und im Systemdialog des Telefons, Erinnerungen in den <em>Einstellungen</em> ein- oder ausgeschaltet und was die Anfrage ausgelöst hat); beim Verlassen des Spiels geplante Erinnerungen (wie viele, welche Art zuerst kommt und in wie vielen Stunden, oder warum keine geplant wurde); Spiel nach einer Erinnerung geöffnet (welche Erinnerung, wie viele Minuten nach ihrem Auslösen in Schritten von 10 Minuten, ob das Spiel gestartet wurde oder aus dem Hintergrund zurückkam und ob das am Tippen auf die Erinnerung erkannt oder nur anhand der Zeit geschätzt wurde, also Öffnen innerhalb von 3 Stunden nach der Erinnerung); <strong>einer Zusammenfassung jedes Versuchs auf einem Level</strong>, einmal an seinem Ende gesendet – wie er endete (Sieg, verlassen, Neustart oder übersprungen); das erste auf das Tablett gelegte Teil (welches, seine Größe, wie lange es bis zum Ablegen dauerte, wo und in welcher Ausrichtung); wie viele Teile abgelegt, entfernt, gedreht und gespiegelt wurden und wie oft ein Teil nicht passte; die aktive Zeit des Versuchs; eine gekürzte Aufzeichnung der Züge (welches Teil auf welches Feld in welcher Ausrichtung kam oder zurückgenommen wurde; höchstens 100 Zeichen); damit messen wir, wie schwer die Level wirklich sind; <strong>der Wahl des Levelpfads</strong> – nach den Levels 2–6 wählt das Spiel nach deinem Tempo einen von mehreren vorbereiteten Pfaden mit Levels unterschiedlicher Schwierigkeit (die Zeit auf jedem Level im Vergleich zu seiner üblichen Zeit, dazu genutzte Tipps und Prüfungen <em>Verrannt?</em>); die Ereignisse sind: Pfad zugewiesen (bei welchem Schritt, die Tempowerte pro Level und warum); Pfad später gewechselt (von welchem zu welchem, an welcher Stelle, weil die Levels zu schwer oder zu leicht waren oder du aufgehört hast, und was es ausgelöst hat: ein Sieg, Feststecken, Überspringen, Verlassen oder das Spiel geht in den Hintergrund); fehlerhafte Pfadeinstellung aus Remote Config verworfen; zum Vergleich bleibt ein Teil der Spieler als Testgruppe auf dem Standardpfad; <strong>einer verweigerten Belohnung</strong> – ein Belohnungsvideo außerhalb der Tipps hat seine Belohnung nicht gegeben, und du hast einen Hinweis gesehen: wo (Geschenk des Tages, Erinnerung an ein wartendes Geschenk, Wolf überspringen, Bärenmaske oder die Karte mit zwei Wegen zum Weiterspielen) und warum (kein Internet, kein Video verfügbar, Video vor dem Ende geschlossen oder nicht geöffnet, Werbung startet noch oder der Werbedienst ist nicht innerhalb von 20 Sekunden gestartet); <strong>Levelzeiten und Rekorden</strong> – die Zeit eines geschafften Levels und dein Platz unter allen Spielern dieses Levels (Rekord, beste 10 %, beste 25 %, keiner oder zu wenige Daten) mit der Zahl der verglichenen Spieler. Diese Ereignisse enthalten keinen Namen, keine E-Mail und keine Werbekennung, nur, was im Spiel passiert ist: welcher Sticker, welche Taste, welche Züge auf dem Brett.</li>
<li>Seit Version 1.0.18 erhält <strong>Analytics</strong> außerdem Ereignisse zu: <strong>dem <em>Level des Tages</em></strong> – Hinweis auf der Karte, der es am Häuschen vorstellt, angezeigt, und ob du danach auf das Häuschen getippt hast und nach wie vielen Millisekunden; Level des Tages gestartet (die Tagesnummer, aus welchem Schwierigkeitspfad und welchem Levelsatz es stammt und wie viele Tage seit deinem letzten Sieg in einem Level des Tages vergangen sind) und gelöst (dasselbe, dazu Sekunden, Tipps und Sterne); <strong>dem Jäger und dem Häschen</strong> zwischen Level 12 und 13 – Karte angezeigt (wie sie sich geöffnet hat, wie viele Brecheisen du hast und ob du die Vollversion besitzt); jede Wahl auf der Karte und im Käfig-Level (Käfig zerlegen, ein Video ansehen, ein Brecheisen nutzen, morgen wiederkommen, überspringen, „Jetzt nicht“ oder Tippen neben die Karte); Käfig-Level geöffnet; Häschen passiert und wie; eine verweigerte Belohnung kann jetzt auch von dieser Karte kommen; <strong>den Tischen</strong> – ein gesperrter Tisch wie <em>Wald</em> freigeschaltet (welcher und warum: der Kauf oder der dritte Tag, an dem du das Geschenk des Tages abgeholt hast) und ein Tisch gewählt (welcher und wo: im Menü, automatisch, wenn er dir geschenkt wird, oder mit der Taste, die deinen vorherigen Tisch zurückholt); <strong>dem Tipp <em>Puzzle</em></strong> – die Tutorial-Schritte, die ihn vorstellen (angezeigt, ausgeführt oder übersprungen und nach wie vielen Millisekunden), und wann diese Vorstellung angezeigt und geschlossen wurde; <strong>Ankündigungen neuer Versionen</strong> – Ankündigung angezeigt (welche; als Banner auf der Karte, als Fenster „Neuigkeiten“ oder als vom Banner aus geöffnete Liste der Neuerungen; zum wievielten Mal; auf welchem Level), <em>Update</em> angetippt und wie die Ankündigung geschlossen wurde; <strong>dem geöffneten Menü <em>Verrannt?</em></strong> – jetzt auch, ob ein Belohnungsvideo bereit war und, falls nicht, warum (zum Beispiel startet die Werbung noch, das Video lädt noch oder ließ sich nicht laden), und von wo aus das Menü geöffnet wurde (über die Taste <em>Verrannt?</em>, die Tipp-Glühbirne, das Tutorial oder den Hinweis, der erscheint, wenn du auf einem Level eine Weile nicht weiterkommst); <strong>der Tipp-Glühbirne</strong> – die Glühbirne unten rechts im Level aufgeleuchtet (einmal pro Level: auf welchem Level, nach wie vielen aktiven Sekunden auf diesem Level und wie viele Sekunden, nachdem die Taste <em>Verrannt?</em> zu funkeln begonnen hatte); <strong>der Vorbereitung von Belohnungsvideos</strong> – das erste Video eines Spielstarts abspielbereit (wie viele Sekunden nach dem Start, wie viele Ladeversuche davor fehlschlugen und wie der Einwilligungsschritt ausging); ein geladenes Video, das etwa eine Stunde ungenutzt blieb, durch ein neues ersetzt (wie viele Minuten es gewartet hatte und ob ein neues angefordert wurde); und der Bildschirm wartete auf ein noch ladendes Video, nachdem du dich entschieden hattest, eines anzusehen (wo, wie viele Millisekunden er wartete und wie es ausging: Das Video startete, es dauerte zu lange, es ließ sich nicht laden, du wolltest nicht warten oder du hast das Spiel oder den Bildschirm verlassen); <strong>der Karte „Vollversion ohne Werbung“ nach einem Belohnungsvideo</strong> – Karte angezeigt (nach wie vielen bis zum Ende angesehenen Videos in dieser Spielsitzung, nach welchem Video und welches ihrer beiden Bilder sie zeigte) und deine Antwort (kaufen oder <em>Jetzt nicht</em>); <strong>dem Tippen auf ein Belohnungsvideo</strong> – wo das Video gezeigt wurde und wie viele Millisekunden nach seinem Start du darauf getippt hast, damit wir versehentliches von absichtlichem Tippen unterscheiden können; <strong>einem wiederhergestellten Kauf</strong> – welches Produkt und wie er zurückkam (eine Prüfung über den App Store oder Google Play, etwa nach einer Neuinstallation des Spiels, oder die Taste <em>Wiederherstellen</em>). Auch diese Ereignisse enthalten keinen Namen, keine E-Mail und keine Werbekennung.</li>
<li>Seit Version 1.0.19 erhält <strong>Analytics</strong> außerdem Ereignisse zu: <strong>der Katzenhilfe</strong> – die Katze hat auf einem Level einen Zug für dich gemacht (ein Teil gelegt oder, wenn das Brett in eine Sackgasse geraten war, die kleinste störende Gruppe von Teilen weggenommen, und wie viele), ob das Brett in einer Sackgasse war, wie viele Millisekunden das Spiel brauchte, um den Zug zu finden, und ob diese Suche an ihre Grenze stieß, und wie die Hilfe bezahlt wurde (zum Beispiel mit einem Video, mit dem Kauf, mit einer Ladung aus dem Geschenk des Tages oder im Tutorial); die Lektion der Katze angezeigt und abgeschlossen (und nach wie vielen Millisekunden); die Sprechblase der Katze neben dem Brett angezeigt (weil du eine Weile nicht weitergekommen warst oder in kurzer Zeit viele Teile zurückgenommen hattest, und nach wie vielen Sekunden auf dem Level) und deine Antwort (einen Zug gegen ein Video ansehen oder selbst weiterspielen); <strong>Aufmerksamkeitszeichen</strong> – die Zeichen, die nacheinander erscheinen, wenn du auf einem Level nicht weiterkommst (welche Stufe, welches Zeichen, wie viele Sekunden ohne Fortschritt und ob das Brett in einer Sackgasse war); das Ereignis zum Öffnen des Menüs <em>Verrannt?</em> vermerkt jetzt auch, nach welcher dieser Stufen es geöffnet wurde; <strong>dem erneuten Spielen eines bereits gewonnenen Levels</strong> – Wiederholung gestartet (von der Karte, beim Fortsetzen oder mit <em>Nochmal</em> im Siegfenster) und gewonnen (deine besten Sterne vor diesem Versuch, die Sterne dieses Siegs und die genutzten Tipps); <strong>Festtagssets</strong> – gesperrte Festtagssets aus Rahmen und Teilen, die im Menü jemandem ohne Kauf angezeigt werden, Tippen auf ein gesperrtes Set, ein Set angelegt oder abgelegt (im Menü oder zum Ausprobieren) und der Kaufbildschirm geöffnet (von wo aus); <strong>dem Gesten-Tutorial</strong> – ein abgeschlossener Schritt vermerkt jetzt auch, womit die Geste gemacht wurde (Doppeltippen, Tippen oder Taste); <strong>der Karte „Vollversion ohne Werbung“ nach einem Belohnungsvideo</strong> – bis zum Ende angesehene Videos werden jetzt über die gesamte Zeit auf diesem Smartphone gezählt, nicht nur in der aktuellen Spielsitzung, und das Ereignis vermerkt, nach welcher Zählregel gezählt wurde. Auch diese Ereignisse enthalten keinen Namen, keine E-Mail und keine Werbekennung.</li>
<li>Seit Version 1.0.20 erhält <strong>Analytics</strong> außerdem Ereignisse zu: <strong>dem dritten Spieltag</strong> – einmalig, wenn du das Spiel an einem dritten verschiedenen Tag öffnest (die Tage müssen nicht aufeinanderfolgen), mit der Zahl der Tage; wer schon vor dieser Version an drei oder mehr verschiedenen Tagen gespielt hat, sendet es nicht; <strong>Hinweisen auf Neues im Spiel</strong> – ein kurzer Hinweis, der etwas Neues vorstellt (zum Beispiel den Laden der Füchsin, das Geschenk des Tages, die Meisterprüfungen, das Album oder das Buch <em>Lagerfeuer-Notizen</em>), angezeigt (welcher, wie viele Level der Route du geschafft hattest und ob du von einer früheren Version aktualisiert hattest), befolgt (ob du angetippt hast, worauf er zeigte, oder ihn bis zum Ende gelesen hast) oder ohne Befolgen geschlossen (wie: Tippen daneben, Schließen, Verlassen des Bildschirms, ein anderes Fenster oder der Start eines Levels, oder es gab nichts, worauf er zeigen konnte), und wie viele Millisekunden er zu sehen war; <strong>Meisterprüfungen</strong> – eine Prüfung über den Kranz auf der Karte gestartet (zu welcher Stelle der Karte sie gehört, ob es dort die erste oder die zweite Prüfung ist, auf welchem Levelpfad und mit welchem Satz von Teilen, und dein bestes Ergebnis vor diesem Versuch) und gewonnen (dasselbe, dazu Sekunden, Tipps und Sterne); <strong>dem Ende der Route</strong> – einmalig, der erste Sieg auf dem letzten Level der Route (der Abfolge von Levels über die Karte): welcher Pfad, wie viele Tage seit der Installation des Spiels vergangen sind (sofern bekannt), wie viele Level du mit einem Video übersprungen und seitdem nicht gelöst hast, die Summe deiner besten Sterne auf der Route, ob du die Vollversion besitzt und wie viele Meisterprüfungen du geschafft hast; <strong>dem Wechsel auf die neue Karte mit 30 Levels</strong> – einmalig, wenn das Spiel deinen Fortschritt von der früheren Karte mit 24 Levels überträgt: die Zahl der Level vorher und nachher, wie viele der neuen Level als geschafft gezählt wurden, deine Stelle auf der Karte vor und nach der Übertragung sowie die Erfahrung und die Zapfen, die du als Geschenk erhalten hast (falls ja); <strong>einem vollständigen Albumkapitel</strong> – welches, einmal pro Kapitel; <strong>der Bitte, das Spiel zu bewerten</strong> – die Bitte wurde nicht gezeigt, obwohl du schon genug Level gewonnen hattest, und warum (zum Beispiel war der Sieg mit Tipps, ein Tutorial oder ein anderes Fenster war zu sehen, oder das Spiel war beim letzten Mal abgestürzt); die Anfrage wurde an das Bewertungsfenster des Stores übergeben: ob das Bewertungsmodul des Stores verfügbar war, ob das Spiel direkt danach den Fokus verlor und ungefähr wie lange (in Stufen). Weder Apple noch Google teilen der App mit, ob das Bewertungsfenster wirklich erschienen ist oder welche Bewertung du abgegeben hast; deshalb wissen auch wir es nicht; der Menüpunkt <em>Spiel bewerten</em> angetippt (App Store oder Google Play); <strong>der Karte mit zwei Wegen zum Weiterspielen</strong> – jetzt auch, wie viele Level in diesem Moment ohne den Kauf spielbar sind; <strong>der Stelle auf der Karte</strong> – Ereignisse zu einem Level, zur Karte mit zwei Wegen zum Weiterspielen und zum Ende der Route enthalten, zu welchem Satz von Teilen, zu welcher Version der Karte (24 oder 30 Level), zu welcher Stelle der Karte und zu welchem Levelpfad sie gehören; <strong>dem Laden der Füchsin</strong> – wenn du die Vollversion nicht besitzt, kannst du im Laden der Füchsin ein Belohnungsvideo ansehen, um Zapfen zu bekommen (höchstens zweimal am Tag); die oben beschriebenen Ereignisse zu Belohnungsvideos, einschließlich einer verweigerten Belohnung, vermerken jetzt auch diesen Ort. Auch diese Ereignisse enthalten keinen Namen, keine E-Mail und keine Werbekennung. Außerdem erhält <strong>Analytics</strong> zwei Eigenschaften des installierten Spiels: die Build-Nummer der App und die Art des Builds (eine Version aus dem App Store oder von Google Play oder einer unserer internen Test-Builds), damit wir erkennen, aus welchem Build ein Ereignis stammt.</li>
<li>Seit Version 1.0.20 erhält <strong>Analytics</strong> außerdem Ereignisse zu <strong>„Freunde“</strong> (siehe Abschnitt 12): Bildschirm „Freunde“ geöffnet (ob du ein Profil und Freunde hast und wie viele Freunde); Einladung verschickt und Einladung angenommen (auf welchem Weg und wie viele Freunde du hast); Freund hinzugefügt (wie viele Freunde du hast und ob sein Spitzname sofort zu sehen war); Freundschaft beendet (wie viele Freunde übrig bleiben); Freund blockiert und Blockierung aufgehoben (wie viele Freunde du hast); Profil angelegt; Profil gelöscht. <strong>Geschenke und Streiche unter Freunden</strong>: Geschenk verschickt (Sonnenschein oder Schneewolke und ob es eine Antwort auf ein Päckchen dieses Freundes war); Geschenk geöffnet (welches und wie viele Stunden es gewartet hat); Streich verschickt (welcher, wie viele Level du vor oder hinter deinem Freund liegst und ob er eine Antwort war); Streich auf deiner Karte erschienen (welcher, wie viele Stunden er gewartet hat und auf welchem Level); Streich aufgehoben (welcher; wie: Rätsel gelöst, Streichschutz, Zeit abgelaufen oder Blockierung; nach wie vielen Minuten und wie viele Etappen des Rätsels geschafft waren); Päckchen, das deinen Freund nicht erreicht hat (Geschenk oder Streich und warum: Blockierung, ältere Spielversion, abgelaufen oder ein anderer Grund). <strong>Sticker</strong>: Sticker mit <em>Sticker schenken</em> an einen Freund verschenkt und Sticker von einem Freund angenommen (welcher). Diese Ereignisse enthalten keine Spitznamen.</li>
<li><strong>Crashlytics</strong> erhält nach einem Absturz einen Bericht: den technischen Zustand der App, den Stacktrace, Gerätemodell und Systemversion sowie eine Crashlytics-Installations-ID.</li>
<li><strong>Remote Config</strong> lädt Spieleinstellungen herunter und übermittelt Land, Sprache, Zeitzone, App- und Systemversion sowie die Firebase-Installations-ID.</li>
<li><strong>Level-Rekorde ohne Namen.</strong> Einmal am Tag berechnen wir aus der Statistik aller Spieler für jedes Level die Bestzeit und die Zeiten, die die besten 10 % und die besten 25 % markieren. Gezählt werden nur erste Siege ohne Tipps, unmöglich schnelle Zeiten werden verworfen, und Spieler in Polen und den USA (der Entwickler und die Tester) werden nicht berücksichtigt. Über Remote Config gelangen nur diese Zeiten pro Level und die Zahl der Spieler ins Spiel – keine Namen und keine Daten einzelner Spieler. Das Spiel vergleicht deine eigene Zeit damit auf deinem Telefon.</li>
</ul>
<p>Die technischen Ereignisse zeigen uns, wie schnell das Spiel auf verschiedenen Telefonen startet und lädt und ob der Start scheitert. Die ersten drei werden einmal pro Start gesendet, die letzten beiden nur, wenn etwas schiefgeht; wie die gesamte Statistik nur bei eingeschalteter Statistik:</p>
<ul>
<li><code>boot_ready</code> – das Spiel ist nach dem Start bereit: <code>total_ms</code> und <code>process_ms</code> (Zeit bis zur Bereitschaft, von verschiedenen Startpunkten aus gemessen), <code>consent</code> (wie der Einwilligungsschritt ausgegangen ist), <code>att</code> (Status der Tracking-Erlaubnis auf dem iPhone), <code>first_launch</code> (erster Start nach der Installation), <code>renderer</code>, <code>renderer_reason</code> und <code>renderer_boot_failed</code> (mit welchem Grafik-Renderer das Spiel zeichnet, warum er gewählt wurde und ob sein Start fehlgeschlagen ist) sowie wie lange einzelne Startschritte, etwa das Einwilligungsformular, den Startbildschirm aufgehalten haben.</li>
<li><code>perf_session</code> – Ladegeschwindigkeit: <code>ready_ms</code> (bis zum ersten Bild des Spiels), <code>cold_ms</code> (bis der Startbildschirm ausgeblendet ist und du spielen kannst), <code>load_n</code>, <code>load_max_ms</code> und <code>load_med_ms</code> (Anzahl der Level-Ladevorgänge, längster und mittlerer (Median-)Ladevorgang), <code>hitch_ms</code> und <code>hitch_n</code> (längstes Einzelbild und Anzahl sehr langer Bilder), <code>dur_s</code> (wie viele Sekunden das Spiel aktiv war), <code>held</code> (ob ein Fenster wie das Einwilligungsformular den Start aufgehalten hat), <code>first</code> (erster Start), <code>model</code> (Telefonmodell), <code>gpu</code> (Grafikchip), <code>api</code> (Grafik-API), <code>reason</code> (warum der Bericht gesendet wurde) und <code>pm_v</code> (Version des Berichtsformats). Zeiten werden auf feste Stufen abgerundet und sind daher ungefähr; −1 bedeutet, dass dieser Schritt nicht erreicht wurde.</li>
<li><code>startup_revealed</code> – der Startbildschirm ist ausgeblendet und das Spiel liegt in deinen Händen: <code>cold_ms</code> und <code>ready_ms</code> (Zeit vom Start der Spiel-Engine, bis der Startbildschirm ausgeblendet ist und bis das Spiel aufgebaut ist), <code>held_consent_ms</code>, <code>held_att_ms</code> und <code>progrev_ms</code> (wie lange das Einwilligungsformular, die Anfrage nach der Tracking-Erlaubnis und die Vorbereitung der Grafik den Startbildschirm aufgehalten haben; 0 bedeutet: gar nicht), <code>first_launch</code> (erster Start nach der Installation), <code>consent</code> (wie der Einwilligungsschritt ausgegangen ist), <code>att</code> (Status der Tracking-Erlaubnis auf dem iPhone) und <code>gpu</code> (Grafikchip). Zeiten werden auf dieselben festen Stufen abgerundet wie bei <code>perf_session</code> und sind daher ungefähr. Seit Version 1.0.18 enthält es außerdem <code>net</code> und <code>net_ms</code>: ob unsere Website auf die Uhrzeitabfrage des Spiels geantwortet hat (siehe Abschnitt 6) und nach wie vielen Millisekunden; dieselben zwei Werte kommen auch zu dem Ereignis hinzu, das meldet, dass ein Belohnungsvideo nicht geladen wurde. Sie beschreiben nur diese Abfrage, nicht dich, und helfen uns zu erkennen, ob dein Telefon offline war oder einfach keine Werbung verfügbar war.</li>
<li><code>boot_stuck</code> – der Startbildschirm hängt: <code>gates</code> (welche Startschritte, etwa das Einwilligungsformular, nicht fertig wurden).</li>
<li><code>remote_config_fetch_failed</code> – die Spieleinstellungen konnten nicht aus Remote Config geladen werden: <code>code</code> und <code>reason</code> (der Fehler) sowie <code>since_start_ms</code> (Millisekunden seit dem Start).</li>
</ul>
<p>Google verarbeitet diese Daten in unserem Auftrag. Analysedaten und Absturzberichte werden nur so lange aufbewahrt, wie es nötig ist, um zu verstehen, wie das Spiel gespielt wird, und Fehler zu beheben, und danach automatisch gelöscht – gemäß Art. 5 Abs. 1 lit. e DSGVO. Siehe <a href="https://firebase.google.com/support/privacy" rel="noopener">Datenschutz und Sicherheit in Firebase</a>.</p>
<h2 id="purchases">5. Der Kauf „Vollversion ohne Werbung“</h2>
<p>Koselig bietet einen optionalen In-App-Kauf an: <strong>„Vollversion ohne Werbung“</strong> (Produkt <code>koselig.no_ads</code>; ab Version 1.0.20 heißt er „Sammleredition“, in früheren Versionen des Spiels „Werbefrei“). Er öffnet sofort alle Levels und das Finale, und Tipps, die Prüfung mit <em>Verrannt?</em> und das Geschenk des Tages funktionieren damit ohne Videos. Er wird vollständig über den <strong>Apple App Store</strong> oder <strong>Google Play</strong> abgewickelt. Wir erhalten weder deinen Namen noch deine Karten- oder Zahlungsdaten. Die App erhält vom Store nur die Bestätigung, dass du den Kauf besitzt, und speichert diese Information auf deinem Gerät. Seit Version 1.0.20 wird ein Vermerk, dass du den Kauf besitzt, außerdem zusammen mit deinem Spielfortschritt gespeichert und ist damit Teil deiner Kopie in iCloud oder Google Play Games, falls du eine nutzt (Abschnitt 1). Wenn du „Freunde“ nutzt, sehen auch deine Freunde, dass du den Kauf hast: Dein Held trägt das Outfit „Glühwürmchen“ (Abschnitt 12). Siehe die <a href="https://www.apple.com/legal/privacy/" rel="noopener">Datenschutzrichtlinie von Apple</a> und die <a href="https://policies.google.com/privacy" rel="noopener">Datenschutzerklärung von Google</a>.</p>

<h2 id="no">6. Was wir nicht tun</h2>
<ul>
<li>Keine Koselig-Konten, keine Anmeldung bei uns; die einzige soziale Funktion ist „Freunde“ (Abschnitt 12), ohne Konten, Chat oder öffentliche Ranglisten; Google Play Games unter Android dient nur den Cloud-Spielständen, und auf dem iPhone laufen Cloud-Spielstände über iCloud, ohne Game Center.</li>
<li>Kein Tracking durch uns über Apps oder Websites anderer Unternehmen hinweg.</li>
<li>Kein Zugriff auf Kontakte, Fotos, Kamera, Mikrofon oder deinen genauen Standort.</li>
<li>Wir verkaufen keine personenbezogenen Daten und verwenden sie für nichts anderes als das hier Beschriebene.</li>
</ul>
<p>Die App nutzt den Internetzugang für Werbung, Statistik und Absturzberichte, den Kauf, Cloud-Spielstände (auf dem iPhone iCloud, unter Android Google Play Games) und, wenn du sie einschaltest, die Funktion „Freunde“ (siehe Abschnitt 12). Unter Android deklariert sie nur diese Berechtigungen: Internet und Netzwerkstatus; Vibration für haptisches Feedback; Käufe über Google Play und Lizenzprüfung; die Werbe-ID (von Google und der Privacy Sandbox); Benachrichtigungen und das erneute Einplanen einer geplanten Erinnerung nach einem Neustart des Telefons. Der Rest sind technische Berechtigungen der SDKs: Hintergrundaufgaben (WorkManager: Aktivhalten des Geräts und Vordergrunddienst), der grundlegende Telefonstatus und die Installationsquelle für Google Play und Werbung.</p>
<p><strong>Erinnerungen.</strong> Wenn du zustimmst, zeigt dir Koselig um 18:00 Uhr nach der Uhrzeit deines Telefons eine Erinnerung: dass auf der Karte ein neues Level wartet, dass das Geschenk des Tages auf dich wartet oder, wenn du alle 24 Level geschafft hast, dass ein neues Level des Tages wartet. Zuerst fragt dich das Spiel in einem eigenen Fenster und bittet erst danach dein Telefon um die Erlaubnis für Benachrichtigungen; sagst du Nein, fragt es nicht noch einmal. Du kannst die Erinnerungen jederzeit im Spiel (<em>Einstellungen → Erinnerungen</em>) oder in den Einstellungen deines Telefons ausschalten. Die Erinnerung plant das Spiel selbst auf deinem Telefon: Von unseren Servern oder von Firebase wird nichts gesendet, es wird kein Push-Token erstellt, und deine Wahl wird nur auf deinem Telefon gespeichert.</p>
<p>Damit das neue Level des Tages und das Geschenk des Tages nach dem echten Kalendertag zählen, fragt das Spiel beim Start und bei deiner Rückkehr unsere Website coffeebeansstudio.eu nach der aktuellen Uhrzeit. Aus der Antwort werden nur Datum und Uhrzeit verwendet; die Anfrage enthält keine Spieldaten und keine Kennungen. Wie jeder Website-Besuch zeigt sie deine IP-Adresse den Anbietern unserer Website (GitHub Pages und Cloudflare, siehe Abschnitt 11).</p>
<p><strong>Ankündigungen neuer Versionen.</strong> Seit Version 1.0.18 lädt das Spiel beim Start und bei deiner Rückkehr außerdem die Datei <code>coffeebeansstudio.eu/koselig/anonsy.json</code> von unserer Website, höchstens einmal pro Stunde. Die Datei sagt dem Spiel, ob eine neue Version erschienen ist und was sie Neues bringt; dann kann das Spiel einmal ein Banner auf der Karte zeigen, mit der Taste <em>Update</em>, die die Seite des Spiels im App Store oder bei Google Play öffnet, und nach dem Update einmal das Fenster „Neuigkeiten“. Die Anfrage enthält keine Spieldaten und keine Kennungen. Wie jeder Website-Besuch zeigt sie deine IP-Adresse den Anbietern unserer Website (GitHub Pages und Cloudflare, siehe Abschnitt 11).</p><p><strong>Benachrichtigung über eine neue Version.</strong> Wenn du Erinnerungen erlaubt hast, kann dein Telefon dieselbe Datei etwa einmal am Tag im Hintergrund prüfen, ohne dass das Spiel geöffnet ist: unter Android mit WorkManager, wenn eine Netzwerkverbindung besteht, auf dem iPhone mit der Hintergrundaktualisierung, wenn iOS es zulässt. Ist eine neue Version erschienen, bekommst du dazu eine Benachrichtigung, nur tagsüber (zwischen 10:00 und 17:00 Uhr nach der Uhrzeit deines Telefons); an diesem Tag bekommst du keine Erinnerung am Abend. Außerdem kann das Spiel, wenn du es verlässt, diese Benachrichtigung selbst auf deinem Telefon für 18:00 Uhr am nächsten Tag einplanen, anstelle der Erinnerung an jenem Abend. Du bekommst höchstens eine Benachrichtigung pro neuer Version und höchstens eine solche Benachrichtigung am Tag. Die Prüfung sendet nichts außer der Anfrage nach der Datei, und die Benachrichtigung wird auf deinem Telefon eingeplant, nicht von unseren Servern gesendet. Ausschalten kannst du sie im Spiel (<em>Einstellungen → Erinnerungen</em>) oder in den Benachrichtigungseinstellungen deines Telefons (unter Android auch nur die Kategorie „Neue Versionen“); auf dem iPhone kannst du außerdem die Hintergrundaktualisierung für Koselig ausschalten.</p><p><strong>Das Telefon neigen.</strong> Seit Version 1.0.18 reagiert die Karte, wenn du dein Telefon neigst: Die Tannen verschieben sich leicht, und es entsteht ein Eindruck von Tiefe. Dafür nutzt das Spiel, solange die Karte zu sehen ist, den Bewegungssensor des Telefons (den Schwerkraftsensor). Seine Messwerte werden nur auf deinem Telefon verwendet, um das Bild zu bewegen; sie werden weder gespeichert noch irgendwohin gesendet, auch nicht an Analytics.</p>
<p>Bittet dich das Spiel um eine Bewertung, nutzt es dafür <strong>Google Play In-App Review</strong> oder das Bewertungsfenster von Apple <strong>StoreKit</strong>. Das Fenster zeigen und verarbeiten Google oder Apple; wir erfahren nicht, ob und wie du bewertet hast.</p>

<h2 id="children">7. Kinder</h2>
<p>Koselig ist ein Rätselspiel für ein allgemeines Publikum. Es ist nicht für Kinder unter 16 Jahren bestimmt – in Polen kann man ab 16 Jahren selbst in die Verarbeitung seiner Daten einwilligen – und gehört keiner Kinderkategorie an. Die Werbung in Koselig ist nicht als kindgerichtet konfiguriert. Wir erheben nicht wissentlich personenbezogene Daten von Kindern unter 16 Jahren. Wenn du glaubst, dass ein Kind uns personenbezogene Daten übermittelt hat, melde dich bei uns – wir löschen sie dann.</p>

<h2 id="legal">8. Rechtsgrundlagen (DSGVO)</h2>
<ul>
<li><strong>Einwilligung</strong> (Art. 6 Abs. 1 lit. a DSGVO; für das Speichern von Informationen auf deinem Gerät oder den Zugriff darauf auch Art. 5 Abs. 3 der ePrivacy-Richtlinie) – personalisierte Werbung sowie das Speichern von Informationen auf deinem Gerät oder der Zugriff darauf, wo eine Einwilligung erforderlich ist; im EWR, im Vereinigten Königreich und in der Schweiz auch Spielstatistik (Analyse), Absturzberichte und Spieleinstellungen über Remote Config.</li>
<li><strong>Berechtigte Interessen</strong> (Art. 6 Abs. 1 lit. f) – das Ausspielen nicht personalisierter Werbung zur Finanzierung der Entwicklung des Spiels, Anzeigenmessung und Betrugsprävention.</li>
<li><strong>Berechtigte Interessen</strong> (Art. 6 Abs. 1 lit. f) – außerhalb des EWR, des Vereinigten Königreichs und der Schweiz Spielstatistik, Absturzberichte und Spieleinstellungen über Remote Config, um das Spiel zu reparieren und zu verbessern. Der Statistik und den Absturzberichten kannst du jederzeit mit dem Schalter <em>Statistik</em> widersprechen.</li>
<li><strong>Vertrag</strong> (Art. 6 Abs. 1 lit. b) – Bereitstellung und Wiederherstellung des Kaufs „Vollversion ohne Werbung“.</li>
<li><strong>Vertrag</strong> (Art. 6 Abs. 1 lit. b) – „Freunde“: dein Profil und das, was du deinen Freunden zeigst und schickst. Ohne diese Daten könnten wir dir eine Funktion, die du selbst einschaltest, nicht bieten. Was dafür auf deinem Telefon gespeichert wird, ist für die Funktion unbedingt erforderlich und braucht deshalb keine Einwilligung (Ausnahme nach Art. 5 Abs. 3 der ePrivacy-Richtlinie).</li>
<li><strong>Berechtigte Interessen</strong> (Art. 6 Abs. 1 lit. f) – die Sicherheit von „Freunde“, der Schutz vor Missbrauch und die Bearbeitung gemeldeter Spitznamen.</li>
</ul>
<p>Für die Daten, die Google über sein Werbe-SDK erhebt, ist Google eigenständiger Verantwortlicher. Google verarbeitet die Daten von „Freunde“ in unserem Auftrag als Auftragsverarbeiter; was du deinen Freunden zeigst, liegt in der EU, technische Daten kann Google auch in den USA verarbeiten. Google Play Games (Android) und iCloud (iPhone) sind Dienste von Google und Apple; sie verarbeiten dein Play-Games-Profil und deine Spielstände nach ihren eigenen Datenschutzerklärungen. Google und Apple können Daten außerhalb des Europäischen Wirtschaftsraums verarbeiten; diese Übermittlungen stützen sich auf das EU-US Data Privacy Framework und auf die Standardvertragsklauseln von Google und Apple.</p>

<h2 id="retention">9. Speicherdauer</h2>
<p>Daten auf deinem Gerät bleiben dort, bis du die App löschst. Die iCloud-Kopie deines Fortschritts bleibt in deinem iCloud. Die Kopie in Google Play Games bleibt in deinem Google-Konto, bis du sie löschst. Daten von „Freunde“ bleiben höchstens 30 Tage auf dem Server, nachdem du das Spiel zuletzt geöffnet hast, und werden dann gelöscht. Technische Daten, ohne die „Freunde“ nicht funktioniert, werden gespeichert, bis du <em>Mein Profil löschen</em> nutzt. Auf deinem Telefon bleiben die Daten von „Freunde“, bis du <em>Mein Profil löschen</em> nutzt oder die App löschst; in deiner Cloud-Kopie bleiben sie, bis du <em>Mein Profil löschen</em> nutzt. Analysedaten und Absturzberichte werden nur so lange aufbewahrt, wie es nötig ist, um zu verstehen, wie das Spiel gespielt wird, und Fehler zu beheben, und danach automatisch gelöscht – gemäß Art. 5 Abs. 1 lit. e DSGVO. Von Google für Werbung erhobene Daten werden nach den Richtlinien von Google aufbewahrt. Wenn du uns schreibst, bewahren wir deine E-Mail nur so lange auf, wie es nötig ist, um dir zu antworten und dein Anliegen zu klären.</p>

<h2 id="rights">10. Deine Rechte</h2>
<p>Du hast das Recht auf Auskunft über deine personenbezogenen Daten, auf ihre Berichtigung und Löschung, auf Einschränkung der Verarbeitung und Widerspruch gegen sie, auf Datenübertragbarkeit sowie das Recht, deine Einwilligung jederzeit zu widerrufen. Diese Rechte ergeben sich aus Art. 15 bis 21 DSGVO (das Recht auf Löschung deiner Daten aus <a href="https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32016R0679" rel="noopener">Art. 17</a>); das Recht auf Widerruf der Einwilligung ergibt sich aus Art. 7 Abs. 3 DSGVO. Außer den verschlüsselten Einträgen von „Freunde“ (Abschnitt 12), die wir nicht lesen können, speichern wir keine Spieldaten auf unseren Servern. Um deine Daten zu löschen, folge den Schritten auf der <a href="{R}de/koselig/delete-data/">Seite zum Löschen von Daten</a> (im Spiel öffnet sie <strong>Einstellungen → Meine Daten löschen</strong>): Lösche die App, lösche die Kopie in deinem Google-Play-Games-Profil und beende auf dem iPhone das Kopieren in iCloud in den iOS-Einstellungen. Wenn du „Freunde“ nutzt, löschst du diese Daten mit <em>Mein Profil löschen</em> unter „Freunde“; <strong>Einstellungen → Meine Daten löschen</strong> bietet dir das zuerst an. Anhand deiner E-Mail-Adresse können wir die Daten von „Freunde“ nicht finden: Sie sind weder mit deiner E-Mail-Adresse noch mit deiner Apple-ID oder deinem Google-Konto verknüpft (Art. 11 DSGVO). Außerdem werden sie von selbst gelöscht, spätestens 30 Tage nachdem du das Spiel zuletzt geöffnet hast (Abschnitt 12). Im Spiel löscht <strong>Einstellungen → Meine Statistik zurücksetzen</strong> die Statistik und noch nicht gesendete Absturzberichte auf deinem Gerät; neue Statistik ist danach nicht mehr mit der bisherigen verknüpft. Bereits gesendete Statistik ist nicht mit dir verknüpft und wird automatisch gelöscht, wie in Abschnitt 9 beschrieben; du kannst uns auch per E-Mail bitten, sie zu löschen, doch da sie nicht mit dir verknüpft ist, können wir in der Regel nicht erkennen, welche Daten deine sind (Art. 11 DSGVO). Anfragen zu Werbedaten kannst du über die oben genannten Links an Google richten. Du kannst uns jederzeit unter <a href="mailto:{EMAIL}">{EMAIL}</a> schreiben; wir antworten innerhalb eines Monats. Außerdem hast du das Recht, dich bei einer Aufsichtsbehörde zu beschweren – in Polen beim <a href="https://uodo.gov.pl/" rel="noopener">Präsidenten des Amtes für den Schutz personenbezogener Daten (UODO)</a> – oder bei der Behörde in deinem Land.</p>

<h2 id="website">11. Diese Website</h2>
<p>coffeebeansstudio.eu ist eine statische Website. Sie verwendet <strong>keine Cookies, keine Analysedienste und keine Schriften oder Skripte von Dritten</strong>. Sie wird bei <strong>GitHub Pages</strong> (GitHub, Inc.) gehostet und erreicht dich über <strong>Cloudflare</strong>, das den DNS-Dienst der Domain bereitstellt und die Seiten ausliefert. Diese Anbieter können deine IP-Adresse und technische Daten deiner Anfragen zu Sicherheits- und Auslieferungszwecken in Serverprotokollen verarbeiten. Siehe die <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement" rel="noopener">Datenschutzerklärung von GitHub</a> und die <a href="https://www.cloudflare.com/privacypolicy/" rel="noopener">Datenschutzrichtlinie von Cloudflare</a>.</p>

<h2 id="friends">12. Freunde</h2>
<p><strong>Was das ist.</strong> Seit Version 1.0.20 kannst du bis zu 20 Freunde per Einladung hinzufügen und sehen, wie weit sie schon sind. Du legst kein Konto an, und es gibt keinen Chat, keine öffentliche Rangliste und keine Suche nach Fremden. „Freunde“ bleibt aus, bis du selbst ein Profil anlegst: Du wählst einen Spitznamen und einen Helden. Den Spitznamen denkst du dir selbst aus: Deinen echten Namen musst du nicht eingeben, und wir fragen auch nicht danach.</p>
<p><strong>Was deine Freunde sehen.</strong> Deinen Spitznamen, deinen Helden, wie viele Level du geschafft hast, und deine Sterne. Dein Held ist so angezogen wie dein Junge und trägt das Outfit „Glühwürmchen“, wenn du den Kauf „Vollversion ohne Werbung“ hast. Außerdem sieht dein Freund, welche Sticker dir noch fehlen (damit er dir einen schenken kann), und die Geschenke, Streiche und Sticker, die du ihm schickst. Sonst nichts. Der Spitzname hat 1 bis 16 Zeichen; E-Mail-Adressen, Links und Telefonnummern nimmt das Spiel darin nicht an.</p>
<p><strong>Was auf dem Server liegt.</strong> Was deine Freunde sehen: dein Spitzname, dein Held und seine Kleidung, die geschafften Level und Sterne, ob du die Vollversion hast, deine Sticker, das Datum deines letzten Siegs sowie die Geschenke und Streiche, die du verschickst. All das ist Ende-zu-Ende-verschlüsselt und liegt in der EU auf Servern von Google: Lesen können es nur deine Freunde, weder wir noch Google. Damit die Funktion läuft und sicher ist, verarbeitet Google in unserem Auftrag auch technische Daten: deine IP-Adresse, technische Kennungen und Angaben zu App und Gerät, auch in den USA; auf dem iPhone erhält Apple einen Teil dieser Angaben. Für Werbung oder Statistik werden sie nicht verwendet.</p>
<p><strong>Wonach wir nicht fragen.</strong> Nach deinem echten Namen, deiner E-Mail-Adresse, Telefonnummer, Anschrift oder deinem Standort.</p>
<p><strong>Einladungen.</strong> Schick eine Einladung nur der Person, die du einladen möchtest: Wer sie bekommt, sieht deinen Spitznamen, deine Level, Sterne und deinen Helden und kann dein Freund werden. Die Zwischenablage liest das Spiel nur, wenn du selbst auf den Einfügen-Knopf tippst, und übernimmt daraus nur die Einladung.</p>
<p><strong>Wo sonst Daten liegen.</strong> Auf deinem Telefon und in der Cloud-Kopie des Spiels (auf dem iPhone iCloud, unter Android Google Play Games) liegen dein Profil, deine Freundesliste, das, was zuletzt von deinen Freunden kam, die Liste der Blockierten sowie Geschenke, Streiche und Sticker – damit deine Freunde nach einer Neuinstallation und auf einem neuen Telefon wieder da sind. Diese Kopie speichern Apple oder Google unter deinem Konto; wir lesen sie nicht. Gibst du einem Freund eine eigene Bezeichnung, siehst nur du sie.</p>
<p><strong>Fristen.</strong> Daten von „Freunde“ bleiben höchstens 30 Tage auf dem Server, nachdem du das Spiel zuletzt geöffnet hast, und werden dann gelöscht. Technische Daten, ohne die „Freunde“ nicht funktioniert, werden gespeichert, bis du <em>Mein Profil löschen</em> nutzt. Kommt von einem Freund 30 Tage lang nichts, verschwindet er aus deiner Liste; kehrt er zurück, fügt euch einfach neu hinzu. Wenn du das Spiel endgültig löschen willst, tippe vorher unter „Freunde“ auf <em>Mein Profil löschen</em>.</p>
<p><strong>Was du tun kannst.</strong></p>
<ul>
<li><em>Mein Profil löschen</em> (unter „Freunde“; auch <em>Einstellungen → Meine Daten löschen</em> bietet es zuerst an): löscht deine Daten von „Freunde“ auf dem Server, auf dem Telefon und in der Cloud-Kopie; technische Reste, die niemand mehr lesen kann, werden innerhalb von 30 Tagen gelöscht. Ohne Internet wird das Löschen beim nächsten Spielstart mit Verbindung abgeschlossen. Deine Freunde sehen dich dann nicht mehr. Dein Spielfortschritt und erhaltene Sticker bleiben.</li>
<li><em>Freundschaft beenden</em>: Diese Person erfährt nichts Neues mehr von dir. Deine anderen Freunde bleiben.</li>
<li><em>Blockieren</em>: Geschenke, Streiche und Sticker zwischen euch sind auf beiden Seiten abgeschaltet; euren Fortschritt seht ihr weiterhin. <em>Blockierung aufheben</em> findest du an derselben Stelle.</li>
<li><em>Spitznamen melden</em>: öffnet eine E-Mail an uns mit dem Spitznamen des Freundes und den Angaben, die wir zur Prüfung brauchen. Diese E-Mail behandeln wir wie jede andere: Wir sehen deine Adresse, antworten dir und löschen die E-Mail auf Wunsch.</li>
<li><em>Code ändern</em>: Alte Einladungen funktionieren sofort nicht mehr; deine Freunde bleiben.</li>
</ul>
<p>Gut zu wissen: Was das Telefon eines Freundes schon bekommen hat, bleibt dort, bis er dich entfernt, seit Version 1.0.21 aber höchstens 30 Tage ohne Nachricht von dir. Auf fremde Telefone haben wir keinen Zugriff.</p>
<p><strong>Länder.</strong> In einigen Ländern gibt es „Freunde“ nicht: weder die Schaltfläche noch Anfragen an den Server. Das Spiel richtet sich nach dem Land deines App-Store- oder Google-Play-Kontos und, wenn es das nicht erkennen kann, nach der Region deines Telefons. Deine IP-Adresse wird dafür nicht genutzt.</p>

<h2 id="changes">13. Änderungen</h2>
<p>Sollte die App künftig etwas Neues mit Daten tun – etwa ein neues Werbenetzwerk oder Analysedienste nutzen –, aktualisieren wir diese Seite, bevor die Änderung in der App ankommt, und ändern das Datum unten.</p>
""",
    # terms
    t_title="Nutzungsbedingungen – Coffee Beans Studio",
    t_desc="Kurze, ehrliche Nutzungsbedingungen für Koselig und andere Spiele von Coffee Beans Studio.",
    t_h1="Nutzungsbedingungen",
    t_sub="Koselig und andere Spiele von Coffee Beans Studio",
    terms_html="""
<p class="note">Rechtlich verbindlich ist die <a href="{R}terms/">englische Fassung</a>. Diese Übersetzung ist zur leichteren Orientierung gedacht.</p>
<p>Diese Bedingungen gelten, wenn du <strong>Koselig</strong> oder ein anderes Spiel von <strong>Coffee Beans Studio</strong> (Dzmitry Kurtsikau, Polen) nutzt. Indem du spielst, stimmst du ihnen zu. Sie sind bewusst kurz gehalten.</p>

<h2>1. Das Spiel nutzen</h2>
<p>Wir räumen dir ein persönliches, nicht ausschließliches und nicht übertragbares Recht ein, unsere Spiele auf Geräten zu installieren und zu spielen, die dir gehören oder über die du verfügst – für deine eigene, nicht kommerzielle Nutzung. Bitte kopiere das Spiel und seine Grafiken nicht, verkaufe oder verbreite sie nicht weiter und betreibe kein Reverse Engineering – es sei denn, das Gesetz erlaubt es.</p>

<h2>2. Die Stores</h2>
<p>Du lädst unsere Spiele aus dem Apple App Store oder von Google Play herunter; deren Bedingungen gelten ebenfalls. Für Apps aus dem App Store gilt zusätzlich zu diesen Bedingungen Apples <a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/" rel="noopener">Standard-Endbenutzer-Lizenzvertrag</a>. Apple und Google sind weder für das Spiel noch für den Support verantwortlich.</p>

<h2>3. Werbung und der Kauf „Vollversion ohne Werbung“</h2>
<p>Das Herunterladen von Koselig kostet nichts. Das Spiel zeigt ein kurzes Belohnungsvideo nur, wenn du es selbst wählst: für einen Tipp oder die Prüfung mit <em>Verrannt?</em>, um ein Level zu überspringen, für das Geschenk des Tages oder um das nächste Level sofort zu öffnen. Ohne den Kauf öffnet sich nach den ersten Levels jeden Tag ein neues Level, mit einem Video sofort. Die Werbung stellt Google AdMob bereit; wir haben keinen Einfluss auf ihren Inhalt und sind nicht für Produkte Dritter verantwortlich, die darin beworben werden.</p>
<p>„Vollversion ohne Werbung“ (ab Version 1.0.20 „Sammleredition“, in früheren Versionen „Werbefrei“) ist ein einmaliger Kauf, der sich nicht verbraucht. Er öffnet sofort alle Levels und das Finale, und Tipps, die Prüfung mit <em>Verrannt?</em> und das Geschenk des Tages funktionieren damit ohne Videos; die Zahl der Tipps und Prüfungen pro Level bleibt gleich. Den Preis zeigt dir der Store, bevor du bezahlst. Zahlung, Erstattungen und Stornierungen wickeln Apple oder Google nach ihren eigenen Richtlinien ab. Der Kauf ist an deine Apple-ID oder dein Google-Konto gebunden und lässt sich nach einer Neuinstallation wiederherstellen (Einstellungen → <em>Wiederherstellen</em>).</p>

<h2>4. Dein Fortschritt</h2>
<p>Der Fortschritt wird auf deinem Gerät gespeichert und auf dem iPhone zusätzlich in deinem eigenen iCloud, unter Android zusätzlich in Google Play Games, wenn du dort angemeldet bist. Wenn du die App löschst oder das Gerät verlierst, können wir ihn nicht wiederherstellen; er kann auf dem iPhone aus iCloud und unter Android aus Google Play Games zurückkommen.</p>

<h2>5. Freunde</h2>
<p>„Freunde“ ist freiwillig und nicht in allen Ländern verfügbar. Deine Freunde sehen deinen Spitznamen; wähle also einen, der niemanden beleidigt oder bedroht und mit dem du dich nicht als jemand anderes ausgibst. Links, E-Mail-Adressen und lange Zahlen nimmt das Spiel im Spitznamen nicht an, und beleidigende Wörter filtert es heraus. Nutze Spitznamen, Geschenke und Streiche nicht, um andere zu mobben oder zu belästigen. Auf der Karte jedes Freundes gibt es <em>Blockieren</em> (keine Geschenke und Streiche mehr zwischen euch), <em>Freundschaft beenden</em> und <em>Spitznamen melden</em>; damit öffnet sich eine E-Mail an uns mit deiner Meldung zu diesem Spitznamen. Wir können „Freunde“ ändern oder abschalten.</p>

<h2>6. Änderungen und Verfügbarkeit</h2>
<p>Wir können das Spiel aktualisieren – Level und Funktionen hinzufügen, ändern oder entfernen – und das Angebot auch einstellen. Wir bemühen uns, es am Laufen zu halten, können aber nicht versprechen, dass es immer verfügbar oder fehlerfrei ist.</p>

<h2>7. Haftung</h2>
<p>Das Spiel wird „wie besehen“ bereitgestellt. Soweit gesetzlich zulässig, haften wir nicht für mittelbare Schäden oder Datenverlust. Nichts in diesen Bedingungen beschränkt eine Haftung, die gesetzlich nicht beschränkt werden kann, oder deine Rechte als Verbraucher nach dem Recht deines Landes.</p>

<h2>8. Anwendbares Recht</h2>
<p>Für diese Bedingungen gilt polnisches Recht. Wenn du Verbraucher bist, behältst du außerdem den Schutz der zwingenden Vorschriften des Landes, in dem du lebst.</p>

<h2>9. Kontakt</h2>
<p>Fragen oder Beschwerden: <a href="mailto:{EMAIL}">{EMAIL}</a>. Wie wir mit Daten umgehen, steht in der <a href="{R}de/privacy/">Datenschutzerklärung</a>.</p>
""",
    # support
    s_title="Hilfe – Coffee Beans Studio",
    s_desc="Hilfe zu Koselig: den Kauf „Vollversion ohne Werbung“ wiederherstellen, ein Level neu beginnen, die Sprache wechseln, die Werbeeinwilligung ändern und deine Daten löschen.",
    s_h1="Hilfe",
    s_sub="Wir lesen jede Nachricht",
    s_mail_h="Schreib uns",
    s_mail_p="Nenn uns dein Handymodell, die Spielversion und was passiert ist. Ein Screenshot hilft sehr.",
    s_faq_h="Fragen",
    faq=[
        ('Wie stelle ich den Kauf „Vollversion ohne Werbung“ wieder her?', 'Tippe oben rechts auf ☰, um die Einstellungen zu öffnen, und dann neben <em>Vollversion ohne Werbung</em> (ab Version 1.0.20: <em>Sammleredition</em>) auf <em>Wiederherstellen</em>. Verwende dieselbe Apple-ID bzw. dasselbe Google-Konto wie beim Kauf. Das Spiel gleicht den Kauf bei jedem Start mit dem Store ab – nach einer Neuinstallation kommt er also auch von selbst zurück, sobald der Store antwortet.'),
        ('Wie beginne ich ein Level neu?', 'Öffne die Einstellungen, tippe auf <em>Level neu starten</em> und zur Bestätigung auf <em>Sicher? Nochmal tippen</em>. Dadurch wird das aktuelle Level zurückgesetzt. Um alles zu löschen – den gesamten Fortschritt und alle Einstellungen –, lösche die App.'),
        ('Wie ändere ich die Sprache?', 'Einstellungen → <em>Sprache</em>. Koselig spricht Deutsch, English, Español, Français, Italiano, Polski und Русский. Mit <em>System</em> richtet sich das Spiel nach der Sprache deines Handys.'),
        ('Wann zeigt das Spiel Werbung?', 'Nur wenn du selbst ein kurzes Video wählst: für einen Tipp oder die Prüfung mit <em>Verrannt?</em>, um ein Level zu überspringen, für das Geschenk des Tages oder um das nächste Level sofort zu öffnen. Es gibt keine Banner und keine Pop-up-Werbung. Mit <em>Vollversion ohne Werbung</em> gibt es gar keine Videos.'),
        ('Wie ändere ich meine Werbeeinwilligung?', 'Tippe in den Einstellungen neben <em>Werbung &amp; Daten</em> auf <em>Ändern</em> – das Einwilligungsformular von Google öffnet sich erneut. Der Punkt erscheint in Regionen, in denen Einwilligungsregeln gelten.'),
        ('Kann ich einen Zwischenstand speichern und später weitermachen?', 'Ja. Unter Einstellungen → <em>Spielstände</em> gibt es drei Plätze: <em>Speichern</em> sichert den aktuellen Stand, <em>Öffnen</em> holt ihn zurück.'),
        ('Was ist das „Level des Tages“?', 'Wenn du alle 24 Level des Winterwegs gelöst hast, leuchtet auf der Karte ein Häuschen auf. Darin wartet jeden Tag ein neues Level im großen 8×8-Rahmen. Seine Schwierigkeit richtet sich danach, wie du den Weg gespielt hast, und es ist nie leichter als dessen Ende. Löst du es heute nicht, wartet morgen dasselbe Level auf dich.'),
        ('Wie bekomme ich den Tisch „Wald“?', 'Öffne das <em>Geschenk des Tages</em> an drei verschiedenen Tagen – sie müssen nicht aufeinanderfolgen. Am dritten Tag liegt der Tisch <em>Wald</em> in der Schachtel, und dein Rahmen steht schon darauf. Mit der <em>Vollversion ohne Werbung</em> gehört dir der Tisch sofort.'),
        ('Wie schalte ich die Mitteilung über eine neue Version aus?', 'Sie kommt nur, wenn du Erinnerungen erlaubt hast. Öffne dazu im Spiel die Einstellungen (☰) und schalte <em>Erinnerungen</em> aus – damit sind auch die übrigen Erinnerungen des Spiels aus. Oder schalte die Mitteilungen für Koselig in den Einstellungen deines Handys aus.'),
    ],
    s_del_h="Daten löschen",
    s_del_p="Koselig hat keine Konten. Der Fortschritt liegt auf deinem Gerät und auf dem iPhone zusätzlich in deinem iCloud, unter Android in Google Play Games, wenn du dort angemeldet bist. Um ihn zu löschen, lösche die App und unter Android zusätzlich die Daten von Koselig in deinem Play-Games-Profil; <em>Einstellungen → Meine Daten löschen</em> im Spiel öffnet die <a href=\"{R}de/koselig/delete-data/\">Seite zum Löschen von Daten</a> mit allen Schritten, auch für iCloud. Die Statistik schaltest du mit <em>Statistik</em> in den Einstellungen aus. Neben dem Schalter <em>Statistik</em> löscht <em>Meine Statistik zurücksetzen</em> die Statistik und noch nicht gesendete Absturzberichte auf deinem Gerät; neue Statistik ist danach nicht mehr mit der bisherigen verknüpft. Bereits gesendete Statistik ist nicht mit dir verknüpft und wird nach Ablauf der <a href=\"{R}de/koselig/privacy/#retention\">Speicherdauer</a> automatisch gelöscht.",
    # delete data
    d_title="Deine Daten löschen – Koselig",
    d_desc="So löschst du Daten zum Spiel Koselig: die App auf dem Handy, die Kopien in iCloud und Google Play Games, Statistik und Absturzberichte, Werbedaten.",
    d_h1="Deine Daten löschen",
    d_sub="Koselig von Coffee Beans Studio",
    delete_html="""
<p><strong>Koselig</strong> hat keine Konten – es gibt also kein Konto, das gelöscht werden müsste. Deinen Fortschritt speichern wir auf keinem unserer Server. Wenn du „Freunde“ nutzt, liegen auf unserem Server deine verschlüsselten Daten von „Freunde“ – wie du sie löschst, steht weiter unten.</p>

<p>Im Spiel öffnet <em>Einstellungen → Meine Daten löschen</em> diese Seite. Hier steht, wo welche Daten liegen und wie du sie löschst.</p>

<h2>Daten auf deinem Gerät</h2>
<p>Fortschritt, Spielstände, Einstellungen, der Status des Kaufs „Vollversion ohne Werbung“ und deine Entscheidung zur Werbeeinwilligung werden auf deinem Smartphone gespeichert. <strong>Um all das zu löschen, lösche die App</strong>:</p>
<ul>
<li><strong>iPhone:</strong> Halte das Koselig-Symbol gedrückt → <em>App entfernen</em> → <em>App löschen</em>.</li>
<li><strong>Android:</strong> Halte das Koselig-Symbol gedrückt → <em>App-Info</em> → <em>Deinstallieren</em> (oder <em>Speicher → Speicherinhalt löschen</em>, um die App zu behalten und nur ihre Daten zu löschen).</li>
</ul>
<p>Das Löschen der App storniert oder entfernt den Kauf „Vollversion ohne Werbung“ nicht – er gehört zu deiner Apple-ID oder deinem Google-Konto und lässt sich später wiederherstellen.</p>

<h2>iCloud-Kopie (iPhone)</h2>
<p>Auf dem iPhone werden Fortschritt und Spielstände zusätzlich in dein eigenes iCloud kopiert. Diese Kopie speichert Apple unter deiner Apple-ID; wir lesen sie nicht und können sie nicht löschen, und das Löschen der App entfernt sie nicht. Um das Kopieren zu beenden, schalte den Schalter für Koselig aus: <em>Einstellungen → [dein Name] → iCloud → Alle anzeigen</em>. Die Daten deiner Apple-ID kannst du bei Apple unter <a href="https://privacy.apple.com/" rel="noopener">privacy.apple.com</a> verwalten und ihre Löschung beantragen.</p>
<p>Game Center nutzt Koselig nicht: Für die iCloud-Spielstände genügt deine Apple-ID.</p>
<h2>Kopie in Google Play Games (Android)</h2>
<p>Unter Android werden Fortschritt und Spielstände zusätzlich in deinem Google-Konto gespeichert, wenn du bei Google Play Games angemeldet bist. Diese Kopie speichert Google; wir können sie weder lesen noch für dich löschen. Du kannst:</p>
<ul>
<li>die Daten von Koselig in deinem Play-Games-Profil löschen – dort lassen sich die Daten eines einzelnen Spiels entfernen: <a href="https://play.google.com/games/profile" rel="noopener">play.google.com/games/profile</a>;</li>
<li>deine Daten in deinem <a href="https://myaccount.google.com" rel="noopener">Google-Konto</a> verwalten oder löschen;</li>
<li>das Kopieren beenden: Melde dich auf dem Handy bei Google Play Games ab oder melde dich gar nicht erst an – dann bleibt der Fortschritt nur auf dem Handy.</li>
</ul>
<p>Ist das Spiel noch installiert und bist du weiterhin angemeldet, wird der Fortschritt beim nächsten Spielen erneut kopiert.</p>
<p>Spielstände in deinem Google- oder Apple-Konto verwaltest du über die Dienste von Google und Apple; wir haben keinen Zugriff darauf.</p>
<p>Ist Koselig auch auf einem anderen Gerät mit derselben Apple-ID oder demselben Google-Konto installiert, lädt dieses Gerät seinen Fortschritt wieder in die Cloud hoch – lösche die App auch dort oder schalte dort das Kopieren aus.</p>
<h2>Freunde</h2>
<p>Wenn du „Freunde“ nutzt, löschst du die Daten mit <em>Mein Profil löschen</em> unter „Freunde“. Hast du ein Profil, bietet dir auch <em>Einstellungen → Meine Daten löschen</em> das zuerst an und öffnet danach diese Seite. Sofort gelöscht werden:</p>
<ul>
<li>deine Daten von „Freunde“ auf dem Server;</li>
<li>technische Daten, die für „Freunde“ angelegt wurden; technische Reste, die niemand mehr lesen kann, werden innerhalb von 30 Tagen gelöscht;</li>
<li>dein Profil und die Freundesliste auf deinem Telefon;</li>
<li>deine Freunde in der Cloud-Kopie (iCloud oder Google Play Games): Dort wird eine Löschmarkierung gesetzt, und auch dein zweites Gerät löscht die Freunde.</li>
</ul>
<p>Dein Spielfortschritt bleibt, auch die Sticker, die du von Freunden bekommen hast, und die Liste der Geschenke und Streiche (ohne Spitznamen). Bist du offline, wird das Löschen beim nächsten Spielstart mit Internetverbindung abgeschlossen. Deine Freunde sehen dich dann nicht mehr.</p>
<p>Um nur eine Person zu entfernen, nutze <em>Freundschaft beenden</em>: Sie erfährt nichts Neues mehr von dir. Was ihr Telefon schon bekommen hat, bleibt dort, bis sie dich entfernt, seit Version 1.0.21 aber höchstens 30 Tage ohne Nachricht von dir. Auf fremde Telefone haben wir keinen Zugriff.</p>
<p><strong>Wenn du nur die App löschst, verschwinden die Daten auf dem Server nicht sofort.</strong> Daten von „Freunde“ bleiben höchstens 30 Tage auf dem Server, nachdem du das Spiel zuletzt geöffnet hast, und werden dann gelöscht. Technische Daten, ohne die „Freunde“ nicht funktioniert, werden gespeichert, bis du <em>Mein Profil löschen</em> nutzt. Nutze deshalb zuerst <em>Mein Profil löschen</em> und lösche erst dann das Spiel.</p>
<p>Anhand deiner E-Mail-Adresse können wir die Daten von „Freunde“ nicht finden: Sie sind weder mit deiner E-Mail-Adresse noch mit deiner Apple-ID oder deinem Google-Konto verknüpft (Art. 11 DSGVO). Deshalb kannst nur du sie löschen, mit <em>Mein Profil löschen</em> im Spiel. Bei Fragen schreib uns an <a href="mailto:{EMAIL}">{EMAIL}</a>. Mehr dazu in Abschnitt 12 der <a href="{R}de/koselig/privacy/#friends">Datenschutzerklärung</a>.</p>
<h2>Analyse und Absturzberichte</h2>
<p>Statistik und Absturzberichte (Google Firebase) sind nicht mit deinem Namen oder deiner E-Mail verknüpft. Um die Erfassung zu beenden, schalte <em>Statistik</em> in den <em>Einstellungen</em> des Spiels aus (oder lehne im Einwilligungsfenster ab, wo es angezeigt wird). Neben dem Schalter <em>Statistik</em> löscht <em>Meine Statistik zurücksetzen</em> die Statistik und noch nicht gesendete Absturzberichte auf deinem Gerät; neue Statistik ist danach nicht mehr mit der bisherigen verknüpft. Bereits gesendete Statistik ist nicht mit dir verknüpft und wird nach Ablauf der Speicherdauer automatisch gelöscht, die in Abschnitt 9 unserer <a href="{R}de/koselig/privacy/#retention">Datenschutzerklärung</a> beschrieben ist.</p>
<p>Du kannst uns auch an <a href="mailto:{EMAIL}?subject=Delete%20my%20data">{EMAIL}</a> schreiben – wir antworten innerhalb eines Monats. Da die Statistik nicht mit dir verknüpft ist, können wir in der Regel nicht erkennen, welche Daten deine sind (Art. 11 DSGVO). Dann sagen wir dir das, und die Daten werden trotzdem automatisch gelöscht.</p>
<h2>Werbedaten</h2>
<p>Die Werbung in Koselig stellt Google AdMob bereit. Für die von Google erhobenen Daten ist Google verantwortlich. Du kannst:</p>
<ul>
<li>deine Android-Werbe-ID zurücksetzen oder löschen: <em>Einstellungen → Google → Anzeigen</em>;</li>
<li>deine Einwilligung im Spiel ändern: <em>Einstellungen → Werbung &amp; Daten</em>;</li>
<li>Daten in deinem Google-Konto verwalten oder löschen: <a href="https://myadcenter.google.com/" rel="noopener">Mein Werbecenter</a> und <a href="https://myaccount.google.com/data-and-privacy" rel="noopener">Daten und Datenschutz</a>;</li>
<li>nachlesen, wie Google Daten aus Apps verwendet: <a href="https://policies.google.com/technologies/partner-sites" rel="noopener">policies.google.com</a>.</li>
</ul>

<h2>E-Mails an uns</h2>
<p>Wenn du uns geschrieben hast und deine Nachrichten gelöscht haben möchtest, schick von derselben Adresse eine Anfrage an <a href="mailto:{EMAIL}?subject=Delete%20my%20data">{EMAIL}</a>. Wir löschen sie innerhalb von 30 Tagen und bestätigen dir das.</p>
<p>Mehr dazu: <a href="{R}de/koselig/privacy/">Datenschutzerklärung</a>.</p>
""",
    nf_title="Seite nicht gefunden – Coffee Beans Studio",
    nf_h1="Diese Seite ist erloschen wie eine Kerze",
    nf_p="Vielleicht stimmt die Adresse nicht, oder die Seite ist umgezogen.",
    nf_cta="Zurück zum Studio",
)

# ─────────────────────────────── FRANÇAIS ───────────────────────────────
# Термины игры — колонка «fr» единого источника строк игры (teksty_gen.py в репозитории игры); правовые тексты — смысл английских без изменений.
L["fr"] = dict(
    name="Français", short="FR", date="25 décembre 2026",
    nav_koselig="Koselig", nav_support="Aide", skip="Aller au contenu", lang_label="Langue",
    foot_legal="Confidentialité", foot_terms="Conditions", foot_support="Aide", foot_delete="Suppression des données",
    home_title="Coffee Beans Studio — jeux mobiles indépendants",
    home_desc='Coffee Beans Studio est un petit studio indépendant. Koselig, un casse-tête douillet sur plateau de bois, est disponible sur l’App Store et Google Play. Ensuite\xa0: BUGS: Arcade Salon, un shoot’em up spatial rétro sur écran CRT.',
    hero_eyebrow="Coffee Beans Studio",
    hero_h1="De petits jeux,<br>faits avec soin",
    hero_p='Nous sommes Coffee Beans Studio. Notre premier jeu, Koselig, est disponible sur l’App Store et Google Play\xa0; le deuxième, BUGS, arrive bientôt.',
    hero_cta="Découvrir Koselig",
    hero_cta_bugs="Découvrir BUGS",
    ch1_h="Infusé sans hâte",
    ch1_p="Coffee Beans Studio est un petit studio indépendant. Ce qui compte pour nous : des règles qu’on apprend en une minute et un design honnête. Koselig est un casse-tête paisible fait de bois, de lin et de lueur de bougie ; BUGS est un shoot’em up d’arcade lumineux, dessiné en caractères qui brillent.",
    ch2_h="Koselig",
    ch2_sub="Un casse-tête sur plateau de bois",
    ch2_p="Placez toutes les pièces sur le plateau de bois. Un chemin d’hiver de 24 niveaux mène des petits plateaux 4×4 jusqu’au 8×8, et un garçon rapporte un petit sapin à la maison : chaque niveau réussi y accroche une nouvelle décoration.",
    ch2_cta="À propos du jeu",
    hb_sub="Un shoot’em up spatial rétro sur écran CRT",  # блок BUGS на главной (игра на английском; страница /bugs/ — только английская)
    hb_p="Deux shoot’em up spatiaux dans un même terminal lumineux : 300 vagues et 100 boss dessinés en caractères ASCII.",
    hb_note="iPhone et iPad · en anglais",
    # главная 02.12.2026: Koselig вышел (App Store 1.0.14), список и «Новое» — из карточки App Store 1.0.14
    hk_feats=[
        'Jusqu’à trois étoiles par plateau',
        'Des indices seulement quand vous les demandez\xa0: vérifier le plateau, corriger une disposition presque juste ou poser une pièce',
        'Sept plateaux, quatre tables, cinq matières de pièces',
        'Pas de bannières ni de pubs en pop-up',
    ],
    hk_store_alt="Télécharger dans l’App Store",
    gp_store_alt='Disponible sur Google Play',
    hk_store_note='iPhone, iPad et Android',
    hn_h="Du nouveau dans Koselig",
    hn_p='Après le niveau 24, une maisonnette s’allume sur la carte\xa0: chaque jour, un nouveau <em>Niveau du jour</em> vous y attend. Une quatrième table, <em>Forêt</em>, avec un feu de camp le soir et la lune la nuit. Un nouvel indice, <em>Puzzle</em>\xa0: des morceaux d’image sur les pièces montrent où va chacune. Et les niveaux 1 à 19 sont désormais ouverts tout de suite.',
    word_q="koselig",
    word_def="<em>norvégien</em> — douillet, chaleureux, d’une intimité agréable. Ce que l’on ressent près d’une bougie, sous un plaid, en bonne compagnie.",
    end_h="Un petit mot ?",
    end_p="Une question, une idée, un bug dans l’un de nos jeux ? Nous lisons chaque message.",
    # Koselig
    k_title='Koselig — un casse-tête douillet sur plateau de bois pour iPhone, iPad et Android',
    k_desc='Koselig est un casse-tête paisible sur plateau de bois\xa0: 24 niveaux sur un chemin d’hiver, jusqu’à trois étoiles par plateau, des indices seulement quand vous les demandez et, au bout du chemin, le Niveau du jour, nouveau tous les jours. Sur l’App Store et Google Play.',
    k_eyebrow="Un jeu de Coffee Beans Studio",
    k_h1="Koselig",
    k_lead="Un casse-tête douillet sur plateau de bois. Placez toutes les pièces sur le plateau et aidez un garçon à rapporter son petit sapin à la maison.",
    k_about_h="Un casse-tête, sans se presser",
    k_about_p=[
        'Koselig est un casse-tête en bois tout en douceur, comme posé sur la table devant vous. Faites glisser une pièce du doigt, touchez-la pour la tourner, touchez-la deux fois pour la retourner — et remplissez chaque case du plateau. Tout plateau rempli compte comme une victoire, et certains cachent une solution parfaite où deux pièces de même couleur ne se touchent jamais.',
        'Un chemin d’hiver éclairé de lanternes compte 24 niveaux, des petits plateaux 4×4 jusqu’au 8×8. Chaque chapitre vous apprend d’abord une astuce sur un petit plateau, puis vous propose un niveau pour l’appliquer par vous-même. Un garçon rapporte un petit sapin à la maison le long du chemin, et chaque niveau réussi y accroche une nouvelle décoration.',
        'Le jeu ne montre jamais la solution de lui-même. Quand vous êtes bloqué, touchez <em>Sans issue\xa0?</em>\xa0: les indices s’ouvrent l’un après l’autre, du plus léger au plus fort. <em>Encore faisable\xa0?</em> vous dit seulement si votre position peut encore être complétée, <em>Corriger</em> transforme une disposition presque juste en une disposition que vous pouvez terminer, et <em>Coup suivant</em> met une pièce à sa place. Dès le niveau 7, il y a aussi <em>Puzzle</em>\xa0: des morceaux d’image sur les pièces montrent où va chacune. Dès le niveau 8, vous pouvez passer un niveau et revenir plus tard chercher sa décoration.',
    ],
    k_feat_h="Ce que vous y trouverez",
    k_feats=[
        ('À votre rythme', 'Les niveaux 1 à 19 sont ouverts tout de suite. Les niveaux 20 à 24 forment le <em>Chapitre final</em>\xa0: un nouveau niveau par jour, ou le suivant aussitôt avec une courte vidéo. La <em>Version complète sans pub</em> ouvre d’emblée tous les niveaux et le final.'),
        ('Un chemin d’hiver', '24 niveaux, des plateaux 4×4 jusqu’au 8×8. À la fin, le petit sapin vous attend près de la cheminée, paré des décorations que vous avez gagnées.'),
        ('Niveau du jour', 'Les 24 niveaux terminés, une maisonnette s’allume sur la carte\xa0: chaque jour, un nouveau niveau vous y attend sur le grand plateau 8×8. Sa difficulté suit votre parcours sur le chemin, et il n’est jamais plus facile que la fin de celui-ci. Pas résolu aujourd’hui\xa0? Le même niveau vous attend demain.'),
        ('Des étoiles', 'Jusqu’à trois étoiles par plateau. Vérifier si le plateau peut encore être rempli ne coûte jamais d’étoile\xa0; les indices plus forts en coûtent une.'),
        ('Cadeau du jour', "Chaque jour, une boîte cadeau vous attend sur la carte. Sous le <em>i</em>, vous voyez chaque prix et sa chance. Deux essais par jour, chacun contre une courte vidéo, ou sans vidéo avec la <em>Version complète sans pub</em>. Dedans\xa0: une décoration pour le sapin, une pièce magique, une règle du niveau, la chasse à l’erreur, un <em>Puzzle pour un niveau</em>, un talisman d’étoile ou le rare autocollant <em>Trèfle d'or</em>. Les rappels n’arrivent que si vous les autorisez."),
        ('Autocollants et album', 'Sur l’écran de victoire, <em>Tadaaam\xa0!</em> vous montre chaque nouvel autocollant. L’<em>Album</em> de la carte est un livre de 28 autocollants, et chacun indique comment l’obtenir.'),
        ('Quatre tables', 'Chêne, lin et noyer — chacune avec sa petite vie tranquille\xa0: une bougie, le thé qui fume, la lavande dans la brise. Et <em>Forêt</em>\xa0: le soir, un feu de camp y brûle et, la nuit, la lune y brille. Elle vous attend dans votre troisième <em>Cadeau du jour</em> (les jours n’ont pas besoin de se suivre)\xa0; avec la <em>Version complète sans pub</em>, elle est à vous tout de suite.'),
        ('Plateaux et pièces', 'Plateaux en pin, noyer, pierre, acier, laiton, olivier et cerisier. Pièces peintes, en bois, pierre, métal et terrazzo — et leur son change selon la matière.'),
        ('Le chat', 'Laissez le jeu un moment sans y toucher, et une patte de chat risque de chiper une pièce sur la table. Elle revient toujours, et vous pouvez désactiver le chat dans les Réglages.'),
        ('Sauvegardes', 'Trois emplacements pour les dispositions auxquelles vous voulez revenir plus tard.'),
        ('Sept langues', 'Français, English, Español, Deutsch, Italiano, Polski et Русский.'),
    ],
    k_ads_h="Franc jeu sur la pub",
    k_ads_p="Ni bannière ni publicité qui surgit à l’écran. Une courte vidéo n’est diffusée que si vous la choisissez : pour un indice ou la vérification <em>Sans issue ?</em>, pour passer un niveau, pour le cadeau du jour ou pour ouvrir tout de suite le niveau suivant. Un seul achat facultatif, <em>Version complète sans pub</em>, ouvre d’emblée tous les niveaux et la finale et supprime les vidéos.",
    k_shots_h="Captures d’écran",
    k_shot_alts=[
        "La carte d’hiver : un garçon porte un sapin sur un chemin enneigé éclairé de lanternes",
        "Un plateau en noyer sur la table en lin, avec une pièce peinte à côté",
        "Un plateau en pierre sur la table en noyer, avec des pièces en bois",
        "Un plateau en olivier sur la table en chêne, avec des pièces en pierre",
        "Un plateau en laiton sur la table en lin, avec des pièces en métal",
        "Un plateau en acier sur la table en noyer, avec des pièces en terrazzo",
    ],
    k_platforms='iPhone, iPad et Android · Français, English, Español, Deutsch, Italiano, Polski, Русский',
    k_links_h="Bon à savoir",
    # legal common
    legal_updated="Dernière mise à jour",
    # privacy
    p_title="Politique de confidentialité — Koselig",
    p_desc="Ce que le jeu Koselig et le site coffeebeansstudio.eu font de vos données : pas de compte, progression sur votre appareil, Google AdMob pour des vidéos avec récompense facultatives, achats via Apple et Google.",
    p_h1="Politique de confidentialité",
    p_sub="Koselig et coffeebeansstudio.eu",
    # ИМЯ ПОКУПКИ: решено владельцем 23.12 — «Коллекционное издание» с 1.0.20. Пока в магазинах живёт 1.0.19, главным стоит
    # прежнее имя, а новое названо в §5, условиях §3 и поддержке. Когда 1.0.20 выйдет в обоих магазинах — поменять местами всюду.
    privacy_html="""
<p class="note">Seule la version <a href="{R}koselig/privacy/">anglaise</a> fait foi. Ce texte en est une traduction, fournie pour votre commodité.</p>
<p>Cette politique explique ce que deviennent vos données lorsque vous jouez à <strong>Koselig</strong> sur iPhone ou Android et lorsque vous consultez <strong>coffeebeansstudio.eu</strong>. Nous l’avons rédigée pour qu’elle corresponde à ce que fait réellement l’application.</p>

<h2 id="who">Qui sommes-nous ?</h2>
<p>Koselig est publié par <strong>Coffee Beans Studio</strong>. Le responsable du traitement de vos données personnelles au sens du RGPD est <strong>Dzmitry Kurtsikau</strong>, particulier établi en Pologne (« nous »). Adresse postale : {ADDRESS}. Pour toute question relative à la confidentialité, écrivez à <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>

<h2 id="short">En bref</h2>
<ul>
<li>Il n’y a <strong>aucun compte Koselig</strong> et aucune connexion chez nous. Uniquement pour la sauvegarde dans le cloud, le jeu vous propose au lancement de vous connecter à Google Play Games sur Android ; sur iPhone, il sauvegarde dans votre iCloud et n’utilise pas Game Center. Nous ne vous demandons jamais votre adresse e-mail ni votre numéro de téléphone ; seul un pseudo, que vous inventez vous-même, vous est demandé, et uniquement si vous utilisez <em>Amis</em> ; jamais votre vrai nom.</li>
<li>Votre progression et vos réglages sont <strong>enregistrés sur votre appareil</strong> ; sur iPhone, ils sont aussi copiés dans votre propre iCloud et, sur Android, dans votre compte Google Play Games si vous y êtes connecté. Nous ne les recevons pas.</li>
<li>Le jeu n’affiche de publicité <strong>que si vous choisissez</strong> de regarder une courte vidéo avec récompense : pour un indice ou la vérification <em>Sans issue ?</em>, pour passer un niveau, pour le cadeau du jour ou pour ouvrir tout de suite le niveau suivant. Il n’y a ni bannière ni publicité interstitielle. Les publicités sont fournies par <strong>Google AdMob</strong>, qui traite des données et des identifiants de l’appareil.</li>
<li>Lorsque la loi l’exige (par exemple dans l’EEE, au Royaume-Uni et en Suisse), votre <strong>consentement</strong> vous est demandé via le formulaire de consentement de Google avant l’affichage de publicités personnalisées.</li>
<li>L’achat facultatif <strong>« Version complète sans pub »</strong> est géré par Apple ou Google. Nous ne voyons jamais vos informations de paiement.</li>
<li>Koselig utilise <strong>Google Firebase</strong> pour les statistiques du jeu, les rapports de plantage et les réglages du jeu. Tant que l’étape du consentement n’est pas terminée, le jeu n’envoie rien à Firebase. Dans l’EEE, au Royaume-Uni et en Suisse, Firebase n’est utilisé qu’avec votre consentement ; ailleurs, vous pouvez désactiver les statistiques et les rapports de plantage. L’interrupteur distinct <em>Statistiques</em> dans les <em>Réglages</em> fonctionne partout, et votre choix y est prioritaire. Les statistiques ne contiennent ni votre nom, ni votre adresse e-mail, ni vos contacts. Nous ne vendons pas de données personnelles.</li>
<li>La fonction <strong>Amis</strong> est facultative et reste désactivée tant que vous n’avez pas créé de profil, et ne nécessite aucun compte. Ce que vous partagez avec vos amis est chiffré de bout en bout et stocké dans l’UE. Vos enregistrements sont supprimés au plus tard 30 jours après la dernière fois que vous avez ouvert le jeu. Tous les détails à la <a href="#friends">section 12</a>.</li>
</ul>

<h2 id="device">1. Données stockées sur votre appareil</h2>
<p>Koselig enregistre les éléments suivants sur votre téléphone, pour que vous puissiez reprendre la partie là où vous l’aviez laissée :</p>
<ul>
<li>la progression : niveaux débloqués, position actuelle des pièces et vos trois emplacements de sauvegarde ;</li>
<li>les réglages : son, langue, table, plateau et pièces choisis ;</li>
<li>la progression dans la forêt (depuis la version 1.0.20) : l’expérience, les pommes de pin (la monnaie du jeu) et votre rang ; les résultats des épreuves de maître ; les habits achetés dans la boutique de la Renarde et ce que porte le garçon ; le nombre de vidéos regardées chaque jour pour obtenir des pommes de pin ; si le cadeau de la Renarde destiné aux joueurs des versions précédentes a déjà été affiché ; et les conseils sur les nouveautés du jeu que vous avez déjà vus ;</li>
<li>pour les autocollants : les dates des jours où vous avez joué et gagné, ainsi que le fuseau horaire de votre téléphone et le moment de son dernier changement, afin que les autocollants liés au fait de jouer des jours différents ou à certains moments de la journée (par exemple à midi ou le soir) soient comptés correctement et ne puissent pas être obtenus simplement en changeant l’heure ;</li>
<li>le fait que vous possédiez ou non l’achat « Version complète sans pub » ;</li>
<li>votre choix en matière de consentement publicitaire, enregistré sur l’appareil par le SDK de consentement de Google ;</li>
<li>si vous utilisez <em>Amis</em> : votre profil, votre liste d’amis et, pour chaque ami, le dernier pseudo, les niveaux, les étoiles et le héros reçus ; les cadeaux et farces envoyés et reçus, et le relevé des autocollants offerts à vos amis ou reçus d’eux (voir la <a href="#friends">section 12</a>).</li>
</ul>
<p>Ces données restent sur votre appareil et ne nous sont pas transmises. Elles sont effacées lorsque vous supprimez l’application. <strong>Sur iPhone</strong>, la progression et les sauvegardes sont aussi copiées dans <strong>votre propre iCloud</strong> (stockage clé-valeur iCloud), pour continuer sur un autre appareil ou après une réinstallation. Cette copie est conservée par Apple sous votre identifiant Apple ; nous ne pouvons pas la lire. Si vous utilisez <em>Amis</em>, cette même copie contient aussi les données d’<em>Amis</em> : votre profil et votre liste d’amis. Vous pouvez la désactiver dans Réglages iOS → [votre nom] → iCloud → <em>Tout afficher</em> → Koselig. Koselig n’utilise pas <strong>Game Center</strong> : votre identifiant Apple suffit pour les sauvegardes iCloud. L’achat « Version complète sans pub » peut toujours être restauré auprès d’Apple ou de Google (Réglages → <em>Restaurer</em>).</p>
<p><strong>Sur Android</strong>, au lancement, le jeu vous propose de vous connecter à <strong>Google Play Games</strong>. Si vous êtes connecté, la progression et les sauvegardes sont aussi copiées dans votre compte Google (jeux sauvegardés de Google Play Games Services), pour continuer sur un autre appareil ou après une réinstallation. Koselig ne propose pas de compte. Cette copie est conservée par Google dans votre compte ; nous ne pouvons pas la lire, et elle n’arrive pas sur nos serveurs. Si vous utilisez <em>Amis</em>, cette même copie contient aussi les données d’<em>Amis</em> : votre profil et votre liste d’amis. Via le SDK Play Games, Google reçoit votre profil de joueur (nom de joueur et avatar) et les données de sauvegarde, et collecte aussi des données d’analyse et de diagnostic sur le fonctionnement de son SDK. Voir les <a href="https://policies.google.com/privacy" rel="noopener">Règles de confidentialité de Google</a>. Si vous ne vous connectez pas à Google Play Games ou si vous vous en déconnectez, la progression reste uniquement sur le téléphone.</p>
<p><strong>Ce que contient la copie dans le cloud.</strong> La copie dans iCloud ou dans Google Play Games contient tout ce qui figure dans la liste ci-dessus, sauf votre choix en matière de consentement publicitaire. Depuis la version 1.0.20, elle contient aussi votre progression dans la forêt, le fuseau horaire de votre téléphone utilisé pour les autocollants et une mention indiquant que vous possédez l’achat. Comme auparavant, cette copie est conservée par Apple ou Google dans votre propre compte ; nous ne pouvons pas la lire.</p>

<h2 id="ads">2. Publicité : Google AdMob</h2>
<p>Koselig utilise le <strong>Google Mobile Ads SDK</strong> (Google AdMob) pour afficher des vidéos avec récompense. Pour qu’une vidéo soit prête au moment où vous la demandez, l’application initialise le SDK au lancement et charge une vidéo en arrière-plan. Google peut donc recevoir des données de votre appareil <strong>même si vous ne regardez jamais de vidéo</strong>.</p>
<p>Parmi les données que Google peut collecter et traiter via le SDK :</p>
<ul>
<li>des identifiants de l’appareil : sur Android, l’<strong>identifiant publicitaire</strong> ; sur iPhone, l’identifiant pour les fournisseurs (IDFV) et d’autres signaux de l’appareil ;</li>
<li>votre <strong>adresse IP</strong>, qui peut servir à estimer une localisation approximative (pays ou ville) ;</li>
<li>des informations sur l’appareil et l’application : modèle, système d’exploitation et sa version, langue, taille de l’écran, version de l’application ;</li>
<li>les interactions avec les publicités : quelles publicités ont été chargées, affichées, regardées jusqu’au bout ou touchées.</li>
</ul>
<p>Google utilise ces données pour diffuser et mesurer les publicités, pour prévenir la fraude et les abus et — <strong>uniquement avec votre consentement lorsque celui-ci est requis</strong> — pour personnaliser les publicités. Sans consentement, Google peut tout de même afficher des publicités non personnalisées ou limitées, qui utilisent néanmoins certaines données de l’appareil à des fins de limitation de la fréquence d’affichage, de mesure et de prévention de la fraude.</p>
<p><strong>Sur iPhone</strong>, Koselig vous demande une fois l’autorisation de vous suivre (App Tracking Transparency) avant de charger des publicités. Si vous l’acceptez, Google peut utiliser l’identifiant publicitaire d’Apple (IDFA) pour personnaliser et mesurer les publicités. Si vous refusez, l’IDFA n’est accessible ni à l’application ni à Google, et le jeu fonctionne de la même façon. Vous pouvez changer ce choix à tout moment : Réglages iOS → Confidentialité et sécurité → Suivi.</p>
<p><strong>Sur Android</strong>, le SDK Google Mobile Ads déclare les autorisations Privacy Sandbox pour les API <strong>Topics</strong> et <strong>Attribution Reporting</strong> ainsi que pour l’identifiant publicitaire Privacy Sandbox. Si votre téléphone les prend en charge, Google peut les utiliser pour diffuser et mesurer les publicités ; vous pouvez les désactiver dans les paramètres de confidentialité des annonces du téléphone.</p>
<p><strong>Autres réseaux publicitaires.</strong> Les publicités dans Koselig proviennent uniquement de Google AdMob ; nous n’utilisons pas la médiation avec d’autres réseaux publicitaires et, depuis la version 1.0.17, l’application (sur Android et sur iPhone) ne contient aucun SDK d’autres réseaux publicitaires. Les versions Android jusqu’à la 1.0.16 incluse contenaient les SDK de <strong>Meta Audience Network</strong> et d’<strong>AppLovin</strong> : ils n’affichaient pas de publicités dans Koselig, mais pouvaient, au lancement de l’application, contacter leurs propres serveurs et recevoir des données techniques sur l’appareil. Si vous avez encore une telle version, voir la <a href="https://www.facebook.com/privacy/policy/" rel="noopener">Politique de confidentialité de Meta</a> et la <a href="https://www.applovin.com/privacy/" rel="noopener">Politique de confidentialité d’AppLovin</a> ; la mise à jour du jeu supprime ces SDK. Si nous ajoutons un jour un autre réseau publicitaire, nous mettrons d’abord cette politique à jour.</p>
<p>En savoir plus auprès de Google :</p>
<ul>
<li><a href="https://policies.google.com/technologies/partner-sites" rel="noopener">Comment Google utilise les informations des sites ou applications qui utilisent ses services</a></li>
<li><a href="https://policies.google.com/privacy" rel="noopener">Règles de confidentialité de Google</a></li>
<li><a href="https://www.google.com/about/company/user-consent-policy/" rel="noopener">Règles de Google relatives au consentement de l’utilisateur dans l’UE</a></li>
<li><a href="https://support.google.com/admob/answer/10113207" rel="noopener">Outils de consentement de Google pour les applications (UMP)</a></li>
<li><a href="https://myadcenter.google.com/" rel="noopener">Mon Centre publicitaire — gérer la personnalisation des annonces dans votre compte Google</a></li>
</ul>

<h2 id="consent">3. Votre consentement et comment le modifier</h2>
<p>Dans les régions où le consentement est requis, Koselig affiche le formulaire de consentement de Google (User Messaging Platform) avant toute demande de publicité. Vous pouvez accepter, refuser ou choisir les finalités. Votre choix peut être modifié à tout moment dans le jeu : <strong>Réglages → Publicité et données</strong> (cette option apparaît là où les règles de consentement s’appliquent). Juste en dessous, l’option distincte <em>Statistiques</em>, visible pour tous, active ou désactive les statistiques du jeu et les rapports de plantage (voir la section 4). Supprimer puis réinstaller l’application réinitialise aussi votre choix.</p>
<p>Vous pouvez également limiter la publicité sur votre appareil : sur Android, dans <em>Paramètres → Google → Annonces</em> (réinitialiser ou supprimer l’identifiant publicitaire) ; sur iPhone, dans <em>Réglages → Confidentialité et sécurité → Publicité Apple</em>.</p>

<h2 id="firebase">4. Analyse du jeu et rapports de plantage : Google Firebase</h2>
<p>Koselig utilise <strong>Google Analytics for Firebase</strong>, <strong>Firebase Crashlytics</strong> et <strong>Firebase Remote Config</strong> (Google). Ils nous permettent de voir quels niveaux sont trop difficiles, de trouver et corriger les plantages et d’ajuster les réglages du jeu sans mise à jour de l’application.</p>
<p><strong>Quand ils sont activés.</strong> Là où s’appliquent les règles de consentement du RGPD (EEE, Royaume-Uni et Suisse), l’analyse n’est activée que si vous acceptez dans le formulaire de consentement de Google les finalités 1, 7, 8, 9 et 10 du cadre IAB TCF (stocker des informations sur l’appareil, mesurer la performance des publicités et des contenus, comprendre les audiences, améliorer les services), et les rapports de plantage seulement avec les finalités 1 et 10. Ailleurs, ils sont activés par défaut sur la base de notre intérêt légitime (section 8). Partout, l’interrupteur <em>Statistiques</em> dans les <em>Réglages</em> les active ou les désactive, et votre choix y prime sur le formulaire de consentement.</p>
<p><strong>Rien avant l’étape du consentement.</strong> Tant que l’étape du consentement n’est pas terminée (là où le formulaire s’affiche : tant que vous n’y avez pas répondu), le jeu n’envoie rien à Firebase. En particulier, il ne démarre pas Remote Config et ne crée pas d’identifiant d’installation Firebase (Firebase Installation ID). Dans l’EEE, au Royaume-Uni et en Suisse, Remote Config ne démarre que si vous acceptez la finalité 1 du TCF (« stocker des informations sur un appareil et/ou y accéder ») ; ailleurs, une fois l’étape du consentement terminée. Si vous refusez, Remote Config ne démarre pas du tout et le jeu fonctionne avec ses réglages intégrés, qui sont les mêmes valeurs que celles que nous définissons dans Firebase. Tant que l’étape du consentement n’est pas terminée, les événements sur l’utilisation du jeu — y compris ceux de l’écran de démarrage et du formulaire de consentement lui-même — attendent uniquement dans la mémoire du téléphone : ils ne sont pas écrits dans son stockage et ne sont pas transmis à Firebase. Si l’étape du consentement active les statistiques, ils sont alors envoyés. Si vous refusez, si l’étape du consentement ne peut pas aboutir (par exemple sans connexion internet) ou si vous fermez le jeu avant, ils sont effacés et ne sont jamais envoyés ; désactiver l’interrupteur <em>Statistiques</em> les efface aussi. Si vous avez vous-même activé l’interrupteur <em>Statistiques</em> auparavant, les statistiques sont envoyées dès le lancement du jeu, comme vous l’avez choisi.</p>
<ul>
<li><strong>Analytics</strong> reçoit un identifiant d’instance de l’application créé par Firebase et des événements sur l’utilisation du jeu : carte affichée et pourquoi ; entrée dans un niveau et d’où, niveau terminé (avec sa note en étoiles), réinitialisé, quitté, repris ou passé ; étapes du tutoriel des gestes (indication de geste affichée, geste effectué ou indication passée) ; votre premier coup après le lancement ; passage du jeu en arrière-plan (sur quel écran, combien de secondes après le lancement, sur quel niveau et après combien de coups) ; histoire du garçon sur la carte affichée ou fermée ; indices et vérification <em>Sans issue ?</em> ; indication qui apparaît lorsqu’un niveau n’avance plus depuis un moment, affichée ou fermée ; vidéo contre un indice proposée, demandée, regardée, fermée avant la fin, non affichée en raison d’une erreur ou indisponible, ainsi que le revenu qu’AdMob indique pour une publicité affichée ; cadeau du jour sur la carte affiché ou récupéré, et utilisation de sa récompense ; carte qui vous rappelle un cadeau en attente, affichée ou fermée ; carte proposant deux façons de continuer après les premiers niveaux, affichée, et manière dont le niveau suivant a été ouvert (par l’achat, comme niveau du jour ou avec une vidéo) ; indice qui n’a pas pu être donné à ce moment-là, et pourquoi ; issue du formulaire de consentement, de la demande d’autorisation de suivi, d’un achat ou d’une vidéo ; matériau de table choisi ; progression fusionnée avec la copie dans le cloud ; demande de noter le jeu ; réglages ouverts ; achat « Version complète sans pub » commencé, réussi, en attente ou échoué ; ainsi que des événements techniques sur la vitesse de chargement et les problèmes au démarrage (voir ci-dessous). Analytics <strong>ne collecte pas d’identifiants publicitaires</strong> : sur Android, la collecte de l’identifiant publicitaire est désactivée pour Analytics, et sur iPhone, celle de l’IDFA et de l’identifiant pour les fournisseurs (IDFV). Nous ne relions les statistiques ni à votre nom ni à votre e-mail. (Les publicités AdMob peuvent toujours utiliser l’identifiant publicitaire selon votre consentement — voir les sections 2 et 3.)</li>
<li>Depuis la version 1.0.17, <strong>Analytics</strong> reçoit aussi des événements sur : <strong>les autocollants et l’album</strong> — autocollant obtenu (lequel, son niveau de 1 à 3, sur quel niveau du jeu ou en dehors d’un niveau, par exemple grâce au cadeau du jour ou au loup) ; fenêtre « Nouvel autocollant » après une victoire affichée, et manière dont elle a été fermée (vers l’album, suivant, toucher à côté ou bouton Retour sur Android) ; album ouvert (d’où, et combien d’autocollants vous avez), page tournée, fiche d’un autocollant ouverte (lequel, obtenu ou encore vide, sur quelle page), album fermé (combien de secondes il est resté ouvert, combien de fiches ont été ouvertes et combien de pages tournées) ; <strong>le loup et le masque d’ours</strong> — carte du loup affichée (comment elle s’est ouverte, combien d’amulettes vous avez et si vous avez la version complète) ; chaque choix sur la carte (ruser avec le masque d’ours, regarder une vidéo, utiliser une amulette, revenir demain, passer, « pas maintenant » ou toucher à côté de la carte) ; loup franchi, et comment ; puzzle du masque d’ours commencé, indice utilisé dans ce puzzle (comment il a été payé et combien de pièces étaient déjà en place), puzzle recommencé, quitté sans être résolu ou résolu (secondes, coups, indices et redémarrages) ; <strong>la boîte du cadeau du jour</strong> — boîte ouverte (niveau, numéro du jour, si vous avez la version complète, et s’il s’agit du premier ou du second essai ; un second essai s’obtient avec une seconde vidéo) ; tableau des chances de chaque prix ouvert (avec les chances affichées) ; boîte fermée sans prendre le prix (comment, et si vous aviez regardé les chances) ; prix récupéré (à quel essai et comment) ; l’autocollant rare « Trèfle d’or » du cadeau est compté comme tout autre autocollant obtenu ; <strong>menu <em>Sans issue ?</em> ouvert</strong> — niveau, secondes passées sur le niveau (par tranches de 10 secondes), coups joués, indices restants et mode de paiement (vidéo, achat ou charge du cadeau du jour) ; <strong>rappels</strong> — étapes de la demande d’autorisation (notre fenêtre affichée, votre réponse dans notre fenêtre et dans la boîte de dialogue système du téléphone, rappels activés ou désactivés dans les <em>Réglages</em>, et ce qui a déclenché la demande) ; rappels programmés quand vous quittez le jeu (combien, quel type arrive en premier et dans combien d’heures, ou pourquoi aucun n’a été programmé) ; jeu ouvert après un rappel (quel rappel, combien de minutes après son déclenchement, par tranches de 10 minutes, si le jeu a été lancé ou est revenu de l’arrière-plan, et si cela a été détecté par votre toucher sur le rappel ou seulement estimé d’après l’heure, c’est-à-dire une ouverture dans les 3 heures suivant le rappel) ; <strong>résumé de chaque tentative sur un niveau</strong>, envoyé une seule fois à la fin — comment elle s’est terminée (victoire, abandon, redémarrage ou niveau passé) ; première pièce posée sur le plateau (laquelle, sa taille, combien de temps avant qu’elle soit posée, où et dans quelle orientation) ; nombre de pièces posées, retirées, tournées et retournées, et nombre de dépôts qui ne convenaient pas ; temps actif de la tentative ; enregistrement abrégé des coups (quelle pièce est allée sur quelle case et dans quelle orientation, ou a été reprise ; 100 caractères au maximum) ; ces résumés nous servent à mesurer la difficulté réelle des niveaux ; <strong>choix du parcours de niveaux</strong> — après les niveaux 2 à 6, le jeu choisit, selon votre rythme, l’un de plusieurs parcours préparés à l’avance, composés de niveaux de difficultés différentes (le temps passé sur chaque niveau comparé à son temps habituel, plus les indices et les vérifications <em>Sans issue ?</em> utilisés) ; les événements sont : parcours attribué (à quelle étape, les chiffres de rythme pour chaque niveau, et pourquoi) ; parcours changé plus tard (de quel parcours vers quel autre, à quel moment, parce que les niveaux étaient trop difficiles ou trop faciles ou parce que vous êtes parti, et ce qui l’a déclenché : une victoire, un blocage, un niveau passé, un abandon ou le passage du jeu en arrière-plan) ; réglage de parcours erroné venant de Remote Config rejeté ; pour comparaison, une partie des joueurs reste sur le parcours standard, comme groupe de test ; <strong>récompense refusée</strong> — une vidéo récompensée hors indices n’a pas donné sa récompense et vous avez vu un message : où (cadeau du jour, rappel d’un cadeau en attente, passer le loup, masque d’ours ou carte proposant deux façons de continuer) et pourquoi (pas d’internet, aucune vidéo disponible, vidéo fermée avant la fin ou qui ne s’est pas ouverte, publicités encore en cours de démarrage, ou service publicitaire non démarré dans les 20 secondes) ; <strong>temps des niveaux et records</strong> — le temps d’un niveau gagné et votre place parmi tous les joueurs de ce niveau (record, 10 % meilleurs, 25 % meilleurs, aucune, ou pas assez de données), avec le nombre de joueurs comparés. Ces événements ne contiennent ni nom, ni e-mail, ni identifiant publicitaire, seulement ce qui s’est passé dans le jeu : quel autocollant, quel bouton, quels coups sur le plateau.</li>
<li>Depuis la version 1.0.18, <strong>Analytics</strong> reçoit aussi des événements sur : <strong>le <em>Niveau du jour</em></strong> — indication sur la carte qui le présente près de la petite maison affichée, et si vous avez ensuite touché la maison et au bout de combien de millisecondes ; Niveau du jour commencé (numéro du jour, de quel parcours de difficulté et de quel ensemble de niveaux il provient, et combien de jours se sont écoulés depuis votre dernière victoire dans un Niveau du jour) et résolu (les mêmes données, plus les secondes, les indices et les étoiles) ; <strong>le chasseur et le lapin</strong> entre les niveaux 12 et 13 — carte affichée (comment elle s’est ouverte, combien de pieds-de-biche vous avez et si vous avez la version complète) ; chaque choix sur la carte et dans le niveau de la cage (démonter la cage, regarder une vidéo, utiliser un pied-de-biche, revenir demain, passer, « pas maintenant » ou toucher à côté de la carte) ; niveau de la cage ouvert ; lapin franchi, et comment ; une récompense refusée peut désormais aussi venir de cette carte ; <strong>les tables</strong> — table fermée, comme <em>Forêt</em>, débloquée (laquelle, et pourquoi : l’achat ou le troisième jour où vous avez récupéré le cadeau du jour) et table choisie (laquelle, et où : dans le menu, automatiquement quand elle vous est offerte, ou avec le bouton qui remet votre table précédente) ; <strong>l’indice <em>Puzzle</em></strong> — étapes du tutoriel qui le présentent (affichée, faite ou passée, et au bout de combien de millisecondes), et moment où cette présentation a été affichée et fermée ; <strong>les annonces de nouvelle version</strong> — annonce affichée (laquelle ; sous forme de bandeau sur la carte, de fenêtre « Nouveautés » ou de liste des nouveautés ouverte depuis le bandeau ; combien de fois elle a été affichée ; sur quel niveau), <em>Mise à jour</em> touché, et manière dont l’annonce a été fermée ; <strong>menu <em>Sans issue ?</em> ouvert</strong> — désormais aussi si une vidéo récompensée était prête et, sinon, pourquoi (par exemple, les publicités démarrent encore, la vidéo est encore en cours de chargement ou n’a pas pu être chargée), et d’où le menu a été ouvert (le bouton <em>Sans issue ?</em>, l’ampoule d’indice, le tutoriel ou le conseil qui apparaît quand vous n’avancez plus sur un niveau depuis un moment) ; <strong>l’ampoule d’indice</strong> — ampoule en bas à droite d’un niveau allumée (une fois par niveau : sur quel niveau, au bout de combien de secondes actives passées sur ce niveau et combien de secondes après que le bouton <em>Sans issue ?</em> s’est mis à scintiller) ; <strong>la préparation des vidéos récompensées</strong> — première vidéo d’un lancement prête à être affichée (combien de secondes après le lancement, combien de chargements ont échoué avant elle et comment l’étape de consentement s’est terminée) ; vidéo chargée restée inutilisée pendant environ une heure et remplacée par une nouvelle (combien de minutes elle avait attendu et si une nouvelle a été demandée) ; écran en attente d’une vidéo encore en cours de chargement après que vous avez choisi de la regarder (où, combien de millisecondes il a attendu et comment cela s’est terminé : la vidéo a démarré, l’attente a duré trop longtemps, la vidéo n’a pas pu être chargée, vous avez choisi de ne pas attendre ou vous avez quitté le jeu ou l’écran) ; <strong>la carte « Version complète sans pub » après une vidéo récompensée</strong> — carte affichée (après combien de vidéos regardées jusqu’au bout pendant cette session de jeu, après quelle vidéo et laquelle de ses deux images elle affichait) et votre réponse (acheter ou <em>Plus tard</em>) ; <strong>touchers sur une vidéo récompensée</strong> — où la vidéo a été affichée et combien de millisecondes après son début vous l’avez touchée, afin de distinguer les touchers accidentels des touchers volontaires ; <strong>achat restauré</strong> — quel produit, et comment il est revenu (une vérification auprès de l’App Store ou de Google Play, par exemple après la réinstallation du jeu, ou le bouton <em>Restaurer</em>). Ces événements ne contiennent pas non plus de nom, d’e-mail ni d’identifiant publicitaire.</li>
<li>Depuis la version 1.0.19, <strong>Analytics</strong> reçoit aussi des événements sur : <strong>l’aide du chat</strong> — le chat a joué un coup à votre place sur un niveau (il a posé une pièce ou, si la grille était dans une impasse, retiré le plus petit groupe de pièces qui gênait, et combien), si la grille était dans une impasse, en combien de millisecondes le jeu a trouvé le coup et si cette recherche a atteint sa limite, et comment l’aide a été payée (par exemple avec une vidéo, avec l’achat, avec une charge du cadeau du jour ou dans le tutoriel) ; leçon du chat affichée et terminée (et au bout de combien de millisecondes) ; bulle du chat à côté de la grille affichée (parce que vous n’aviez pas avancé depuis un moment ou aviez retiré beaucoup de pièces en peu de temps, et au bout de combien de secondes sur le niveau) et votre réponse (voir un coup contre une vidéo, ou continuer seul) ; <strong>les signes d’attention</strong> — les signes qui apparaissent l’un après l’autre quand vous n’avancez plus sur un niveau (quelle étape, quel signe, combien de secondes sans progrès et si la grille était dans une impasse) ; l’événement d’ouverture du menu <em>Sans issue ?</em> indique désormais aussi après laquelle de ces étapes il a été ouvert ; <strong>la reprise d’un niveau déjà gagné</strong> — reprise commencée (depuis la carte, en continuant ou avec <em>Rejouer</em> dans la fenêtre de victoire) et gagnée (vos meilleures étoiles avant cette tentative, les étoiles de cette victoire et les indices utilisés) ; <strong>les ensembles de fête</strong> — ensembles de fête de plateaux et de pièces non débloqués affichés dans le menu à un joueur qui ne les possède pas, toucher sur un ensemble non débloqué, ensemble mis ou retiré (dans le menu ou à l’essai), et écran d’achat ouvert (depuis où) ; <strong>le tutoriel des gestes</strong> — une étape réussie indique désormais aussi comment le geste a été fait (double toucher, toucher ou bouton) ; <strong>la carte « Version complète sans pub » après une vidéo récompensée</strong> — les vidéos regardées jusqu’au bout sont désormais comptées sur toute la durée d’utilisation de ce téléphone, et plus seulement pendant la session de jeu en cours, et l’événement indique quelle règle de comptage a été appliquée. Ces événements ne contiennent pas non plus de nom, d’e-mail ni d’identifiant publicitaire.</li>
<li>Depuis la version 1.0.20, <strong>Analytics</strong> reçoit aussi des événements sur : <strong>le troisième jour de jeu</strong> — une seule fois, quand vous ouvrez le jeu un troisième jour différent (pas forcément consécutif), avec le nombre de jours ; les joueurs qui avaient déjà joué trois jours différents ou plus avant cette version ne l’envoient pas ; <strong>les conseils sur les nouveautés du jeu</strong> — court conseil présentant une nouveauté (par exemple la boutique de la Renarde, le cadeau du jour, les épreuves de maître, l’album ou le livre <em>Carnet du coin du feu</em>) affiché (lequel, combien de niveaux du sentier vous aviez terminés et si vous aviez fait la mise à jour depuis une version précédente), suivi (si vous avez touché ce qu’il montrait ou l’avez lu jusqu’au bout) ou fermé sans être suivi (comment : toucher à côté, fermeture, sortie de l’écran, autre fenêtre ou début d’un niveau, ou rien à montrer), et combien de millisecondes il est resté à l’écran ; <strong>les épreuves de maître</strong> — épreuve commencée depuis la couronne sur la carte (à quel endroit de la carte elle se rattache, si c’est la première ou la deuxième épreuve à cet endroit, sur quel parcours de niveaux et avec quel ensemble de pièces, et votre meilleur résultat avant cette tentative) et gagnée (les mêmes données, plus les secondes, les indices et les étoiles) ; <strong>la fin du sentier</strong> — une seule fois, la première victoire sur le dernier niveau du sentier (la suite de niveaux à travers la carte) : quel parcours, combien de jours se sont écoulés depuis l’installation du jeu (si on le sait), combien de niveaux vous avez passés grâce à une vidéo sans les résoudre depuis, le total de vos meilleures étoiles sur le sentier, si vous avez la version complète et combien d’épreuves de maître vous avez réussies ; <strong>le passage à la nouvelle carte de 30 niveaux</strong> — une seule fois, quand le jeu transfère votre progression depuis l’ancienne carte de 24 niveaux : le nombre de niveaux avant et après, combien des nouveaux niveaux ont été comptés comme terminés, votre position sur la carte avant et après le transfert, ainsi que l’expérience et les pommes de pin reçues en cadeau (le cas échéant) ; <strong>un chapitre de l’album complété</strong> — lequel, une fois par chapitre ; <strong>la demande de noter le jeu</strong> — la demande n’a pas été affichée alors que vous aviez déjà gagné assez de niveaux, et pourquoi (par exemple la victoire avait été obtenue avec des indices, un tutoriel ou une autre fenêtre était à l’écran, ou le jeu s’était arrêté sur un plantage la fois précédente) ; demande transmise à la fenêtre de notation de la boutique : si le module de notation de la boutique était disponible, si le jeu a perdu le focus juste après et pendant combien de temps environ (par paliers). Ni Apple ni Google n’indiquent à l’application si la fenêtre de notation est vraiment apparue ni quelle note vous avez donnée ; nous ne le savons donc pas non plus ; élément de menu <em>Noter le jeu</em> touché (App Store ou Google Play) ; <strong>la carte proposant deux façons de continuer</strong> — désormais aussi combien de niveaux peuvent être joués à ce moment-là sans l’achat ; <strong>l’endroit sur la carte</strong> — les événements liés à un niveau, à la carte proposant deux façons de continuer et à la fin du sentier indiquent à quel ensemble de pièces, à quelle version de la carte (24 ou 30 niveaux), à quel endroit de la carte et à quel parcours de niveaux ils se rattachent ; <strong>la boutique de la Renarde</strong> — si vous n’avez pas la version complète, vous pouvez regarder une vidéo récompensée dans la boutique de la Renarde pour obtenir des pommes de pin (deux fois par jour au maximum) ; les événements sur les vidéos récompensées décrits plus haut, y compris une récompense refusée, enregistrent désormais aussi cet endroit. Ces événements ne contiennent pas non plus de nom, d’e-mail ni d’identifiant publicitaire. En outre, <strong>Analytics</strong> reçoit deux propriétés du jeu installé : le numéro de build de l’application et le type de build (une version de l’App Store ou de Google Play, ou l’un de nos builds de test internes), pour que nous sachions de quel build provient un événement.</li>
<li>Depuis la version 1.0.20, <strong>Analytics</strong> reçoit aussi des événements sur <strong><em>Amis</em></strong> (voir la section 12) : écran <em>Amis</em> ouvert (si vous avez un profil et des amis, et combien) ; invitation envoyée et invitation acceptée (de quelle manière, et combien d’amis vous avez) ; ami ajouté (combien d’amis vous avez, et si son pseudo était visible tout de suite) ; ami retiré (combien d’amis il reste) ; ami bloqué et ami débloqué (combien d’amis vous avez) ; profil créé ; profil supprimé. <strong>Cadeaux et farces entre amis</strong> : cadeau envoyé (Rayon de soleil ou Giboulée, et s’il répondait à un envoi de cet ami) ; cadeau ouvert (lequel, et combien d’heures il a attendu) ; farce envoyée (laquelle, combien de niveaux d’avance ou de retard vous avez sur votre ami, et si c’était une réponse) ; farce apparue sur votre carte (laquelle, combien d’heures elle a attendu et à quel niveau) ; farce levée (laquelle ; comment : énigme résolue, talisman, fin du délai ou blocage ; au bout de combien de minutes, et combien d’étapes de l’énigme étaient faites) ; envoi qui n’est pas arrivé à votre ami (cadeau ou farce, et pourquoi : blocage, ancienne version du jeu, délai dépassé ou autre raison). <strong>Autocollants</strong> : autocollant offert à un ami avec <em>Offrir un autocollant</em>, et autocollant accepté d’un ami (lequel). Ces événements ne contiennent aucun pseudo.</li>
<li><strong>Crashlytics</strong>, après un plantage, reçoit un rapport : l’état technique de l’application, la trace de la pile, le modèle de l’appareil et la version du système, ainsi qu’un identifiant d’installation Crashlytics.</li>
<li><strong>Remote Config</strong> télécharge les réglages du jeu et transmet votre pays, votre langue, votre fuseau horaire, les versions de l’application et du système, ainsi que l’identifiant d’installation Firebase.</li>
<li><strong>Records des niveaux, sans noms.</strong> Une fois par jour, nous calculons à partir des statistiques de tous les joueurs, pour chaque niveau, le meilleur temps et les temps qui marquent les 10 % et les 25 % meilleurs. Seules les premières victoires sans indice comptent, les temps impossiblement rapides sont écartés, et les joueurs en Pologne et aux États-Unis (le développeur et les testeurs) ne sont pas pris en compte. Seuls ces temps par niveau et le nombre de joueurs sont envoyés au jeu via Remote Config — sans noms ni données de joueurs individuels. Le jeu compare votre propre temps avec eux sur votre téléphone.</li>
</ul>
<p>Les événements techniques nous montrent à quelle vitesse le jeu démarre et se charge sur différents téléphones et si le démarrage échoue. Les trois premiers sont envoyés une fois par lancement, les deux derniers seulement en cas de problème ; comme toutes les statistiques, seulement lorsque les statistiques sont activées :</p>
<ul>
<li><code>boot_ready</code> — le jeu est prêt après le lancement : <code>total_ms</code> et <code>process_ms</code> (temps jusqu’à ce que le jeu soit prêt, mesuré depuis différents points de départ), <code>consent</code> (l’issue de l’étape du consentement), <code>att</code> (l’état de l’autorisation de suivi sur iPhone), <code>first_launch</code> (premier lancement après l’installation), <code>renderer</code>, <code>renderer_reason</code> et <code>renderer_boot_failed</code> (quel moteur de rendu graphique le jeu utilise, pourquoi il a été choisi et si son démarrage a échoué), ainsi que la durée pendant laquelle certaines étapes du démarrage, comme le formulaire de consentement, ont retenu l’écran de démarrage.</li>
<li><code>perf_session</code> — vitesse de chargement : <code>ready_ms</code> (jusqu’à la première image du jeu), <code>cold_ms</code> (jusqu’à ce que l’écran de démarrage s’efface et que vous puissiez jouer), <code>load_n</code>, <code>load_max_ms</code> et <code>load_med_ms</code> (nombre de chargements de niveau, chargement le plus long et chargement médian), <code>hitch_ms</code> et <code>hitch_n</code> (l’image la plus longue et le nombre d’images très longues), <code>dur_s</code> (pendant combien de secondes le jeu a été actif), <code>held</code> (si une fenêtre, comme le formulaire de consentement, a retenu le démarrage), <code>first</code> (premier lancement), <code>model</code> (modèle du téléphone), <code>gpu</code> (puce graphique), <code>api</code> (API graphique), <code>reason</code> (pourquoi le rapport a été envoyé) et <code>pm_v</code> (version du format du rapport). Les durées sont arrondies vers le bas à des seuils fixes, elles sont donc approximatives ; −1 signifie que cette étape n’a pas été atteinte.</li>
<li><code>startup_revealed</code> — l’écran de démarrage s’est effacé et le jeu est entre vos mains : <code>cold_ms</code> et <code>ready_ms</code> (temps écoulé depuis le démarrage du moteur du jeu jusqu’à l’effacement de l’écran de démarrage et jusqu’à ce que le jeu soit prêt), <code>held_consent_ms</code>, <code>held_att_ms</code> et <code>progrev_ms</code> (durée pendant laquelle le formulaire de consentement, la demande d’autorisation de suivi et la préparation des graphismes ont retenu l’écran de démarrage ; 0 signifie qu’ils ne l’ont pas retenu), <code>first_launch</code> (premier lancement après l’installation), <code>consent</code> (l’issue de l’étape du consentement), <code>att</code> (l’état de l’autorisation de suivi sur iPhone) et <code>gpu</code> (puce graphique). Les durées sont arrondies vers le bas aux mêmes seuils fixes que dans <code>perf_session</code>, elles sont donc approximatives. Depuis la version 1.0.18, il contient aussi <code>net</code> et <code>net_ms</code> : si notre site a répondu à la demande de l’heure envoyée par le jeu (voir la section 6) et en combien de millisecondes ; ces deux mêmes valeurs sont ajoutées à l’événement indiquant qu’une vidéo avec récompense ne s’est pas chargée. Elles portent uniquement sur cette demande, et non sur vous, et nous aident à distinguer un téléphone hors ligne d’une publicité indisponible.</li>
<li><code>boot_stuck</code> — l’écran de démarrage est resté bloqué : <code>gates</code> (quelles étapes du démarrage, comme le formulaire de consentement, ne se sont pas terminées).</li>
<li><code>remote_config_fetch_failed</code> — les réglages du jeu n’ont pas pu être téléchargés depuis Remote Config : <code>code</code> et <code>reason</code> (l’erreur) et <code>since_start_ms</code> (millisecondes depuis le lancement).</li>
</ul>
<p>Google traite ces données pour notre compte. Les données d’analyse et les rapports de plantage ne sont conservés que le temps nécessaire pour comprendre comment le jeu est utilisé et corriger les erreurs, puis sont supprimés automatiquement, conformément à l’article 5.1.e du RGPD. Voir <a href="https://firebase.google.com/support/privacy" rel="noopener">Confidentialité et sécurité dans Firebase</a>.</p>
<h2 id="purchases">5. L’achat « Version complète sans pub »</h2>
<p>Koselig propose un seul achat intégré facultatif, <strong>« Version complète sans pub »</strong> (produit <code>koselig.no_ads</code> ; à partir de la version 1.0.20, il s’appelle « Édition Collector » ; dans les versions précédentes du jeu, « Sans pub »). Il ouvre tout de suite tous les niveaux et la finale, et permet aux indices, à la vérification <em>Sans issue ?</em> et au cadeau du jour de fonctionner sans vidéo. Il est entièrement traité par l’<strong>App Store d’Apple</strong> ou par <strong>Google Play</strong>. Nous ne recevons ni votre nom, ni votre carte, ni vos informations de paiement. L’application reçoit seulement de la boutique la confirmation que l’achat vous appartient, et elle enregistre cette information sur votre appareil. Depuis la version 1.0.20, une mention indiquant que vous possédez l’achat est aussi enregistrée avec votre progression dans le jeu ; elle fait donc partie de votre copie dans iCloud ou Google Play Games, si vous en utilisez une (section 1). Si vous utilisez <em>Amis</em>, vos amis voient aussi que vous avez cet achat : votre héros porte la tenue « Luciole » (section 12). Voir la <a href="https://www.apple.com/legal/privacy/" rel="noopener">Politique de confidentialité d’Apple</a> et les <a href="https://policies.google.com/privacy" rel="noopener">Règles de confidentialité de Google</a>.</p>

<h2 id="no">6. Ce que nous ne faisons pas</h2>
<ul>
<li>Pas de compte Koselig, pas de connexion chez nous ; la seule fonction sociale est <em>Amis</em> (section 12), sans compte, sans chat et sans classement public ; Google Play Games sur Android sert uniquement à la sauvegarde dans le cloud, et sur iPhone la sauvegarde dans le cloud passe par iCloud, sans Game Center.</li>
<li>Aucun suivi de notre part dans les applications ou sites web d’autres entreprises.</li>
<li>Aucun accès à vos contacts, à vos photos, à l’appareil photo, au micro ni à votre localisation précise.</li>
<li>Nous ne vendons pas de données personnelles et ne les utilisons à aucune autre fin que celles décrites ici.</li>
</ul>
<p>L’application utilise l’accès à Internet pour la publicité, les statistiques et les rapports de plantage, l’achat, la sauvegarde dans le cloud (iCloud sur iPhone, Google Play Games sur Android) et, si vous l’activez, la fonction <em>Amis</em> (voir la section 12). Sur Android, elle ne déclare que ces autorisations : Internet et état du réseau ; vibreur pour le retour haptique ; achats Google Play et vérification de licence ; identifiant publicitaire (de Google et de Privacy Sandbox) ; notifications et reprogrammation d’un rappel prévu après le redémarrage du téléphone. Le reste, ce sont des autorisations techniques des SDK : tâches en arrière-plan (WorkManager : maintien de l’appareil actif et service de premier plan), état de base du téléphone et source d’installation pour Google Play et la publicité.</p>
<p><strong>Rappels.</strong> Si vous acceptez, Koselig affiche un rappel à 18 h, heure de votre téléphone : un nouveau niveau vous attend sur la carte, le cadeau du jour vous attend ou, une fois les 24 niveaux terminés, un nouveau niveau du jour vous attend. Le jeu vous le demande d’abord dans sa propre fenêtre, et c’est seulement ensuite qu’il demande à votre téléphone l’autorisation d’afficher des notifications ; si vous refusez, il ne redemande pas. Vous pouvez désactiver les rappels à tout moment dans le jeu (<em>Réglages → Rappels</em>) ou dans les réglages de votre téléphone. C’est le jeu lui-même qui programme le rappel sur votre téléphone : rien n’est envoyé depuis nos serveurs ni depuis Firebase, aucun jeton push n’est créé, et votre choix est enregistré uniquement sur votre téléphone.</p>
<p>Pour que le nouveau niveau du jour et le cadeau du jour suivent le vrai jour du calendrier, le jeu demande l’heure actuelle à notre site coffeebeansstudio.eu au lancement et lorsque vous y revenez. Seules la date et l’heure de la réponse sont utilisées ; la requête ne contient ni données de jeu ni identifiants. Comme toute visite d’un site web, elle montre votre adresse IP aux prestataires de notre site (GitHub Pages et Cloudflare, voir la section 11).</p>
<p><strong>Annonces de nouvelle version.</strong> Depuis la version 1.0.18, le jeu télécharge aussi le fichier <code>coffeebeansstudio.eu/koselig/anonsy.json</code> depuis notre site au lancement et lorsque vous y revenez, au plus une fois par heure. Ce fichier indique au jeu si une nouvelle version est sortie et ce qu’elle apporte de nouveau ; le jeu peut alors afficher une fois sur la carte un bandeau avec un bouton <em>Mise à jour</em>, qui ouvre la page du jeu sur l’App Store ou Google Play, puis, après la mise à jour, une fois la fenêtre « Nouveautés ». La requête ne contient ni données de jeu ni identifiants. Comme toute visite d’un site web, elle montre votre adresse IP aux prestataires de notre site (GitHub Pages et Cloudflare, voir la section 11).</p><p><strong>Notification de nouvelle version.</strong> Si vous avez autorisé les rappels, votre téléphone peut vérifier ce même fichier en arrière-plan environ une fois par jour, sans que le jeu soit ouvert : sur Android avec WorkManager lorsqu’une connexion réseau est disponible, sur iPhone avec l’Actualisation en arrière-plan quand iOS le permet. Si une nouvelle version est sortie, vous recevez une notification à ce sujet, uniquement en journée (entre 10 h et 17 h, heure de votre téléphone) ; ce jour-là, vous ne recevez pas le rappel du soir. Par ailleurs, quand vous quittez le jeu, celui-ci peut programmer lui-même cette notification sur votre téléphone pour 18 h le lendemain, à la place du rappel de ce soir-là. Vous recevez au plus une notification par nouvelle version, et au plus une notification de ce type par jour. La vérification n’envoie rien d’autre que la demande du fichier, et la notification est programmée sur votre téléphone ; elle n’est pas envoyée depuis nos serveurs. Pour la désactiver, utilisez <em>Réglages → Rappels</em> dans le jeu ou les réglages de notifications de votre téléphone (sur Android, vous pouvez aussi désactiver uniquement la catégorie « Nouvelles versions ») ; sur iPhone, vous pouvez aussi désactiver l’Actualisation en arrière-plan pour Koselig.</p><p><strong>Incliner le téléphone.</strong> Depuis la version 1.0.18, la carte réagit quand vous inclinez votre téléphone : les sapins se déplacent légèrement et donnent une impression de profondeur. Pour cela, tant que la carte est à l’écran, le jeu utilise le capteur de mouvement du téléphone (le capteur de gravité). Ses mesures ne servent que sur votre téléphone, à déplacer l’image ; elles ne sont ni enregistrées ni envoyées nulle part, pas même à Analytics.</p>
<p>Si le jeu vous demande de le noter, il utilise <strong>Google Play In-App Review</strong> ou la fenêtre de notation d’Apple <strong>StoreKit</strong>. Cette fenêtre est affichée et gérée par Google ou Apple ; nous ne savons pas si vous avez noté le jeu ni quelle note vous lui avez donnée.</p>

<h2 id="children">7. Enfants</h2>
<p>Koselig est un jeu de casse-tête tout public. Il ne s’adresse pas aux enfants de moins de 16 ans — en Pologne, c’est à partir de 16 ans que l’on peut consentir soi-même au traitement de ses données — et ne figure dans aucune catégorie destinée aux enfants. Les publicités de Koselig ne sont pas configurées comme destinées aux enfants. Nous ne collectons pas sciemment d’informations personnelles auprès d’enfants de moins de 16 ans. Si vous pensez qu’un enfant nous a communiqué des données personnelles, contactez-nous et nous les supprimerons.</p>

<h2 id="legal">8. Bases légales (RGPD)</h2>
<ul>
<li><strong>Consentement</strong> (art. 6.1.a du RGPD ; pour le stockage d’informations sur votre appareil ou l’accès à celles-ci, également l’art. 5.3 de la directive ePrivacy) — publicité personnalisée, ainsi que stockage d’informations sur votre appareil ou accès à celles-ci lorsque le consentement est requis ; dans l’EEE, au Royaume-Uni et en Suisse, également les statistiques du jeu (analyse), les rapports de plantage et les réglages du jeu via Remote Config.</li>
<li><strong>Intérêts légitimes</strong> (art. 6.1.f) — affichage de publicités non personnalisées pour financer le développement du jeu, mesure des publicités et prévention de la fraude.</li>
<li><strong>Intérêts légitimes</strong> (art. 6.1.f) — en dehors de l’EEE, du Royaume-Uni et de la Suisse, statistiques du jeu, rapports de plantage et réglages du jeu via Remote Config pour corriger et améliorer le jeu. Vous pouvez vous opposer aux statistiques et aux rapports de plantage à tout moment avec l’interrupteur <em>Statistiques</em>.</li>
<li><strong>Contrat</strong> (art. 6.1.b) — fourniture et restauration de l’achat « Version complète sans pub ».</li>
<li><strong>Contrat</strong> (art. 6.1.b) — la fonction <em>Amis</em> : votre profil et ce que vous montrez et envoyez à vos amis. Sans ces données, nous ne pourrions pas vous fournir une fonction que vous activez vous-même. Ce qui est stocké pour cela sur votre téléphone est strictement nécessaire à la fonction et ne requiert donc pas de consentement (exception de l’art. 5.3 de la directive ePrivacy).</li>
<li><strong>Intérêts légitimes</strong> (art. 6.1.f) — la sécurité d’<em>Amis</em>, la prévention des abus et le traitement des signalements de pseudos.</li>
</ul>
<p>Google agit en qualité de responsable du traitement indépendant pour les données qu’il collecte via son SDK publicitaire. Google traite les données d’<em>Amis</em> pour notre compte, en tant que sous-traitant ; ce que vous montrez à vos amis est stocké dans l’UE, et Google peut aussi traiter des données techniques aux États-Unis. Google Play Games (Android) et iCloud (iPhone) sont des services de Google et d’Apple ; ils traitent votre profil Play Games et vos sauvegardes selon leurs propres règles de confidentialité. Google et Apple peuvent traiter des données en dehors de l’Espace économique européen ; ces transferts reposent sur le cadre de protection des données UE–États-Unis (EU–US Data Privacy Framework) et sur les clauses contractuelles types de Google et d’Apple.</p>

<h2 id="retention">9. Durée de conservation</h2>
<p>Les données stockées sur votre appareil y restent jusqu’à ce que vous supprimiez l’application. La copie de votre progression dans iCloud reste dans votre iCloud. La copie dans Google Play Games reste dans votre compte Google jusqu’à ce que vous la supprimiez. Les données d’<em>Amis</em> sont conservées sur le serveur au plus 30 jours après la dernière fois que vous avez ouvert le jeu, puis supprimées. Les données techniques nécessaires au fonctionnement d’<em>Amis</em> sont conservées jusqu’à ce que vous utilisiez <em>Supprimer mon profil</em>. Votre téléphone garde les données d’<em>Amis</em> jusqu’à ce que vous utilisiez <em>Supprimer mon profil</em> ou supprimiez l’application, et votre copie cloud jusqu’à ce que vous utilisiez <em>Supprimer mon profil</em>. Les données d’analyse et les rapports de plantage ne sont conservés que le temps nécessaire pour comprendre comment le jeu est utilisé et corriger les erreurs, puis sont supprimés automatiquement, conformément à l’article 5.1.e du RGPD. Les données publicitaires collectées par Google sont conservées conformément aux règles de Google. Si vous nous écrivez, nous ne conservons votre adresse e-mail que le temps nécessaire pour vous répondre et traiter votre demande.</p>

<h2 id="rights">10. Vos droits</h2>
<p>Vous disposez d’un droit d’accès, de rectification et d’effacement de vos données personnelles, du droit de demander la limitation du traitement ou de vous y opposer, du droit à la portabilité des données et du droit de retirer votre consentement à tout moment. Ces droits sont prévus aux articles 15 à 21 du RGPD (le droit à l’effacement de vos données à l’<a href="https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:32016R0679" rel="noopener">article 17</a>), et le droit de retirer votre consentement à l’article 7, paragraphe 3, du RGPD. En dehors des enregistrements chiffrés d’<em>Amis</em> (section 12), que nous ne pouvons pas lire, nous ne conservons pas de données de jeu sur nos serveurs. Pour supprimer vos données, suivez les étapes de la <a href="{R}fr/koselig/delete-data/">page sur la suppression des données</a> (dans le jeu, <strong>Réglages → Supprimer mes données</strong> l’ouvre) : supprimez l’application, supprimez la copie dans votre profil Google Play Games et, sur iPhone, arrêtez la copie iCloud dans les réglages d’iOS. Si vous utilisez <em>Amis</em>, supprimez ces données avec <em>Supprimer mon profil</em> dans <em>Amis</em> ; <strong>Réglages → Supprimer mes données</strong> vous le propose d’abord. Nous ne pouvons pas retrouver les données d’<em>Amis</em> à partir de votre adresse e-mail : elles ne sont liées ni à votre e-mail, ni à votre identifiant Apple, ni à votre compte Google (article 11 du RGPD). Elles sont aussi supprimées d’elles-mêmes au plus tard 30 jours après la dernière fois que vous avez ouvert le jeu (section 12). Dans le jeu, <strong>Réglages → Réinitialiser mes statistiques</strong> efface de votre appareil les statistiques et les rapports de plantage pas encore envoyés ; les nouvelles statistiques ne sont alors plus liées aux précédentes. Les statistiques déjà envoyées ne sont pas liées à vous et sont supprimées automatiquement comme décrit à la section 9 ; vous pouvez aussi nous demander par e-mail de les supprimer, mais comme elles ne sont pas liées à vous, nous ne pouvons généralement pas savoir quelles données sont les vôtres (article 11 du RGPD). Les demandes concernant les données publicitaires peuvent être adressées à Google via les liens ci-dessus. Vous pouvez toujours nous écrire à <a href="mailto:{EMAIL}">{EMAIL}</a> ; nous répondons dans un délai d’un mois. Vous avez également le droit d’introduire une réclamation auprès d’une autorité de contrôle — en Pologne, le <a href="https://uodo.gov.pl/" rel="noopener">Président de l’Office de protection des données personnelles (UODO)</a> — ou auprès de l’autorité de votre pays.</p>

<h2 id="website">11. Ce site</h2>
<p>Le site coffeebeansstudio.eu est statique. Il n’utilise <strong>ni cookies, ni outil d’analyse, ni polices ou scripts tiers</strong>. Il est hébergé sur <strong>GitHub Pages</strong> (GitHub, Inc.), et il vous parvient par l’intermédiaire de <strong>Cloudflare</strong>, qui assure son service de noms de domaine (DNS) et la livraison de ses pages. Ces prestataires peuvent traiter votre adresse IP et des données techniques relatives aux requêtes dans les journaux de leurs serveurs, à des fins de sécurité et d’acheminement. Voir la <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement" rel="noopener">Déclaration de confidentialité de GitHub</a> et la <a href="https://www.cloudflare.com/privacypolicy/" rel="noopener">Politique de confidentialité de Cloudflare</a>.</p>

<h2 id="friends">12. Amis</h2>
<p><strong>De quoi s’agit-il ?</strong> Depuis la version 1.0.20, vous pouvez ajouter jusqu’à 20 amis sur invitation et voir où ils en sont dans le jeu. Vous ne créez aucun compte, et il n’y a ni chat, ni classement public, ni recherche d’inconnus. <em>Amis</em> reste désactivé tant que vous n’avez pas créé vous-même un profil : vous choisissez un pseudo et un héros. Ce pseudo, vous l’inventez vous-même : inutile d’indiquer votre vrai nom, et nous ne le demandons pas.</p>
<p><strong>Ce que voient vos amis.</strong> Votre pseudo, votre héros, le nombre de niveaux terminés et vos étoiles. Votre héros est habillé comme votre garçon et, si vous avez l’achat « Version complète sans pub », porte la tenue « Luciole ». Votre ami voit aussi quels autocollants il vous manque (pour pouvoir vous en offrir un), ainsi que les cadeaux, farces et autocollants que vous lui envoyez. Rien d’autre. Le pseudo compte de 1 à 16 caractères ; le jeu n’y accepte ni adresse e-mail, ni lien, ni numéro de téléphone.</p>
<p><strong>Ce qui est stocké sur le serveur.</strong> Ce que voient vos amis : votre pseudo, votre héros et sa tenue, les niveaux terminés et les étoiles, si vous avez la version complète, vos autocollants, la date de votre dernière victoire, ainsi que les cadeaux et les farces que vous envoyez. Tout cela est protégé par un chiffrement de bout en bout et stocké dans l’UE, sur les serveurs de Google : seuls vos amis peuvent le lire, ni nous ni Google. Pour faire fonctionner cette fonction et assurer sa sécurité, Google traite aussi pour notre compte des données techniques : votre adresse IP, des identifiants techniques et des informations sur l’application et l’appareil, y compris aux États-Unis ; sur iPhone, Apple reçoit une partie de ces informations. Elles ne servent ni à la publicité ni aux statistiques.</p>
<p><strong>Ce que nous ne demandons pas.</strong> Votre vrai nom, votre e-mail, votre numéro de téléphone, votre adresse ou votre position.</p>
<p><strong>Invitations.</strong> N’envoyez une invitation qu’à la personne que vous voulez inviter : quiconque la reçoit voit votre pseudo, vos niveaux, vos étoiles et votre héros, et peut devenir votre ami. Le jeu ne lit le presse-papiers que lorsque vous touchez vous-même le bouton pour coller, et n’y prend que l’invitation.</p>
<p><strong>Où d’autre les données sont stockées.</strong> Votre téléphone et la copie du jeu dans le cloud (iCloud sur iPhone, Google Play Games sur Android) contiennent votre profil, votre liste d’amis, ce qui est arrivé d’eux en dernier, la liste des amis bloqués, ainsi que les cadeaux, les farces et les autocollants, pour que vos amis reviennent après une réinstallation ou sur un nouveau téléphone. Cette copie est conservée par Apple ou Google dans votre compte ; nous ne la lisons pas. Si vous donnez à un ami votre propre libellé, vous seul le voyez.</p>
<p><strong>Durées.</strong> Les données d’<em>Amis</em> sont conservées sur le serveur au plus 30 jours après la dernière fois que vous avez ouvert le jeu, puis supprimées. Les données techniques nécessaires au fonctionnement d’<em>Amis</em> sont conservées jusqu’à ce que vous utilisiez <em>Supprimer mon profil</em>. Si rien n’arrive d’un ami pendant 30 jours, il disparaît de votre liste ; s’il revient, ajoutez-vous de nouveau. Si vous supprimez le jeu pour de bon, touchez d’abord <em>Supprimer mon profil</em> dans <em>Amis</em>.</p>
<p><strong>Ce que vous pouvez faire.</strong></p>
<ul>
<li><em>Supprimer mon profil</em> (dans <em>Amis</em> ; <em>Réglages → Supprimer mes données</em> vous le propose aussi d’abord) : supprime vos données d’<em>Amis</em> du serveur, du téléphone et de la copie dans le cloud ; les restes techniques qui ne peuvent plus être lus sont supprimés sous 30 jours. Sans connexion, la suppression se termine la prochaine fois que vous ouvrez le jeu avec Internet. Vos amis ne vous verront plus. Votre progression et les autocollants reçus restent.</li>
<li><em>Retirer de mes amis</em> : cette personne ne reçoit plus de vos nouvelles. Vos autres amis restent.</li>
<li><em>Bloquer</em> : les cadeaux, les farces et les autocollants entre vous sont désactivés des deux côtés ; vous voyez toujours vos progressions respectives. <em>Débloquer</em> se trouve au même endroit.</li>
<li><em>Signaler le pseudo</em> : ouvre un e-mail à notre intention avec le pseudo de cet ami et les informations nécessaires pour examiner le signalement. Cet e-mail est traité comme tout e-mail que vous nous envoyez : nous voyons votre adresse, nous vous répondons et nous le supprimons à votre demande.</li>
<li><em>Changer de code</em> : les anciennes invitations cessent aussitôt de fonctionner ; vos amis restent.</li>
</ul>
<p>À noter : ce que le téléphone d’un ami a déjà reçu y reste jusqu’à ce qu’il vous retire de ses amis et, depuis la version 1.0.21, au plus 30 jours sans nouvelles de vous. Nous n’avons accès au téléphone de personne.</p>
<p><strong>Pays.</strong> <em>Amis</em> n’est pas disponible dans certains pays : ni bouton, ni requêtes. Le jeu se fie au pays de votre compte App Store ou Google Play et, s’il ne peut pas le savoir, à la région de votre téléphone. Votre adresse IP n’est pas utilisée pour cela.</p>

<h2 id="changes">13. Modifications</h2>
<p>Si l’application se met à faire quelque chose de nouveau avec les données — par exemple un nouveau réseau publicitaire ou un outil d’analyse —, nous mettrons cette page à jour avant que le changement n’arrive dans l’application, et nous modifierons la date ci-dessous.</p>
""",
    # terms
    t_title="Conditions d’utilisation — Coffee Beans Studio",
    t_desc="Des conditions courtes et honnêtes pour Koselig et les autres jeux de Coffee Beans Studio.",
    t_h1="Conditions d’utilisation",
    t_sub="Koselig et les autres jeux de Coffee Beans Studio",
    terms_html="""
<p class="note">Seule la version <a href="{R}terms/">anglaise</a> fait foi. Ce texte en est une traduction, fournie pour votre commodité.</p>
<p>Ces conditions s’appliquent lorsque vous utilisez <strong>Koselig</strong> ou un autre jeu de <strong>Coffee Beans Studio</strong> (Dzmitry Kurtsikau, Pologne). En jouant, vous les acceptez. Elles sont courtes, et c’est voulu.</p>

<h2>1. Utilisation du jeu</h2>
<p>Nous vous accordons un droit personnel, non exclusif et non cessible d’installer nos jeux et d’y jouer sur les appareils que vous possédez ou contrôlez, pour votre propre usage non commercial. Merci de ne pas copier, revendre ni redistribuer le jeu ou ses graphismes, et de ne pas en faire l’ingénierie inverse, sauf dans la mesure où la loi l’autorise.</p>

<h2>2. Les boutiques</h2>
<p>Vous téléchargez nos jeux sur l’App Store d’Apple ou sur Google Play, dont les conditions s’appliquent également. Pour les applications téléchargées sur l’App Store, le <a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/" rel="noopener">contrat de licence d’utilisateur final standard</a> d’Apple s’applique en plus des présentes conditions. Apple et Google ne sont responsables ni du jeu ni de son assistance.</p>

<h2>3. La publicité et l’achat « Version complète sans pub »</h2>
<p>Le téléchargement de Koselig ne coûte rien. Le jeu n’affiche une courte vidéo avec récompense que si vous la choisissez : pour un indice ou la vérification <em>Sans issue ?</em>, pour passer un niveau, pour le cadeau du jour ou pour ouvrir tout de suite le niveau suivant. Sans l’achat, après les premiers niveaux, un nouveau niveau s’ouvre chaque jour, ou tout de suite avec une vidéo. Les publicités sont fournies par Google AdMob ; nous n’en contrôlons pas le contenu et ne sommes pas responsables des produits de tiers qui y sont présentés.</p>
<p>« Version complète sans pub » (appelé « Édition Collector » à partir de la version 1.0.20 et « Sans pub » dans les versions précédentes) est un achat unique et non consommable. Il ouvre tout de suite tous les niveaux et la finale, et permet aux indices, à la vérification <em>Sans issue ?</em> et au cadeau du jour de fonctionner sans vidéo ; le nombre d’indices et de vérifications par niveau reste le même. Le prix est indiqué par la boutique avant le paiement. Le paiement, les remboursements et les annulations sont gérés par Apple ou Google selon leurs propres règles. L’achat est lié à votre identifiant Apple ou à votre compte Google et peut être restauré après une réinstallation (Réglages → <em>Restaurer</em>).</p>

<h2>4. Votre progression</h2>
<p>La progression est enregistrée sur votre appareil et, sur iPhone, aussi dans votre propre iCloud ; sur Android, aussi dans Google Play Games si vous y êtes connecté. Si vous supprimez l’application ou perdez l’appareil, nous ne pouvons pas la récupérer ; elle peut revenir depuis iCloud sur iPhone ou depuis Google Play Games sur Android.</p>

<h2>5. Amis</h2>
<p><em>Amis</em> est facultatif et n’est pas disponible dans tous les pays. Votre pseudo est visible par vos amis : choisissez-en un qui n’insulte et ne menace personne, et qui ne vous fait pas passer pour quelqu’un d’autre ; le jeu n’accepte ni liens, ni adresses e-mail, ni longs nombres dans un pseudo, et filtre les mots injurieux. N’utilisez pas les pseudos, les cadeaux ou les farces pour harceler ou intimider qui que ce soit. La carte de chaque ami propose <em>Bloquer</em> (plus de cadeaux ni de farces entre vous), <em>Retirer de mes amis</em> et <em>Signaler le pseudo</em>, qui ouvre un e-mail à notre intention pour signaler ce pseudo. Nous pouvons modifier ou désactiver <em>Amis</em>.</p>

<h2>6. Évolutions et disponibilité</h2>
<p>Nous pouvons mettre le jeu à jour — ajouter, modifier ou retirer des niveaux et des fonctionnalités — et nous pouvons cesser de le proposer. Nous nous efforcerons de le maintenir en état de marche, mais nous ne pouvons pas promettre qu’il sera toujours disponible ni exempt de bugs.</p>

<h2>7. Responsabilité</h2>
<p>Le jeu est fourni « en l’état ». Dans la mesure permise par la loi, nous ne sommes pas responsables des dommages indirects ni de la perte de données. Rien dans les présentes conditions ne limite une responsabilité que la loi ne permet pas de limiter, ni vos droits de consommateur au titre du droit de votre pays.</p>

<h2>8. Droit applicable</h2>
<p>Les présentes conditions sont régies par le droit polonais. Si vous êtes un consommateur, vous conservez en outre la protection des dispositions impératives du droit du pays où vous résidez.</p>

<h2>9. Contact</h2>
<p>Questions ou réclamations : <a href="mailto:{EMAIL}">{EMAIL}</a>. La façon dont nous traitons les données est décrite dans la <a href="{R}fr/privacy/">Politique de confidentialité</a>.</p>
""",
    # support
    s_title="Aide — Coffee Beans Studio",
    s_desc="Aide pour Koselig : restaurer l’achat « Version complète sans pub », recommencer un niveau, changer de langue, consentement publicitaire et suppression de vos données.",
    s_h1="Aide",
    s_sub="Nous lisons chaque message",
    s_mail_h="Écrivez-nous",
    s_mail_p="Indiquez le modèle de votre téléphone, la version du jeu et ce qui s’est passé. Une capture d’écran nous aide beaucoup.",
    s_faq_h="Questions",
    faq=[
        ('Comment restaurer l’achat «\xa0Version complète sans pub\xa0»\xa0?', 'Touchez ☰ en haut à droite pour ouvrir les Réglages, puis touchez <em>Restaurer</em> à côté de <em>Version complète sans pub</em> (<em>Édition Collector</em> à partir de la version 1.0.20). Utilisez le même identifiant Apple ou compte Google que pour l’achat. Le jeu vérifie l’achat auprès de la boutique à chaque lancement\xa0: après une réinstallation, l’achat revient donc aussi de lui-même dès que la boutique a répondu.'),
        ('Comment recommencer un niveau\xa0?', 'Ouvrez les Réglages et touchez <em>Recommencer le niveau</em>, puis <em>Sûr\xa0? Touchez à nouveau</em> pour confirmer. Le niveau en cours repart de zéro. Pour tout effacer — progression et réglages —, supprimez l’application.'),
        ('Comment changer de langue\xa0?', 'Réglages → <em>Langue</em>. Koselig parle français, anglais, espagnol, allemand, italien, polonais et russe. <em>Système</em> suit la langue de votre téléphone.'),
        ('Quand le jeu affiche-t-il des publicités\xa0?', 'Uniquement quand vous choisissez de regarder une courte vidéo\xa0: pour un indice ou la vérification <em>Sans issue\xa0?</em>, pour passer un niveau, pour le cadeau du jour ou pour ouvrir tout de suite le niveau suivant. Pas de bannières ni de publicités qui s’affichent d’elles-mêmes. Avec <em>Version complète sans pub</em>, il n’y a aucune vidéo.'),
        ('Comment modifier mon consentement publicitaire\xa0?', 'Dans Réglages, touchez <em>Modifier</em> à côté de <em>Publicité et données</em> : le formulaire de consentement de Google s’ouvre à nouveau. Cette option apparaît dans les régions où les règles de consentement s’appliquent.'),
        ('Puis-je garder une position pour y revenir plus tard\xa0?', 'Oui. Réglages → <em>Sauvegardes</em> propose trois emplacements\xa0: <em>Sauver</em> enregistre la position actuelle, <em>Charger</em> la rétablit.'),
        ('Qu’est-ce que le «\xa0Niveau du jour\xa0»\xa0?', 'Quand vous avez terminé les 24 niveaux du chemin d’hiver, une maisonnette s’allume sur la carte. Chaque jour, un nouveau niveau vous y attend sur le grand plateau 8×8. Sa difficulté suit votre parcours sur le chemin, et il n’est jamais plus facile que la fin de celui-ci. Si vous ne le résolvez pas aujourd’hui, le même niveau vous attendra demain.'),
        ('Comment obtenir la table «\xa0Forêt\xa0»\xa0?', 'Ouvrez le <em>Cadeau du jour</em> trois jours différents — pas forcément d’affilée. Le troisième jour, la boîte contient la table <em>Forêt</em>, et votre plateau y est déjà posé. Avec la <em>Version complète sans pub</em>, la table est à vous tout de suite.'),
        ('Comment désactiver la notification de nouvelle version\xa0?', 'Elle n’arrive que si vous avez autorisé les rappels. Pour la couper, ouvrez les Réglages du jeu (☰) et désactivez <em>Rappels</em> — cela coupe aussi les autres rappels du jeu. Vous pouvez aussi désactiver les notifications de Koselig dans les réglages de votre téléphone.'),
    ],
    s_del_h="Supprimer vos données",
    s_del_p="Koselig fonctionne sans compte. La progression est conservée sur votre appareil et, sur iPhone, aussi dans votre iCloud ; sur Android, dans Google Play Games si vous y êtes connecté. Pour l’effacer, supprimez l’application et, sur Android, les données de Koselig dans votre profil Play Games ; <em>Réglages → Supprimer mes données</em> dans le jeu ouvre la <a href=\"{R}fr/koselig/delete-data/\">page sur la suppression des données</a> avec toutes les étapes, y compris pour iCloud. Les statistiques se désactivent avec <em>Statistiques</em> dans les réglages. À côté de l’interrupteur <em>Statistiques</em>, <em>Réinitialiser mes statistiques</em> efface de votre appareil les statistiques et les rapports de plantage pas encore envoyés ; les nouvelles statistiques ne sont alors plus liées aux précédentes. Les statistiques déjà envoyées ne sont pas liées à vous et sont supprimées automatiquement à la fin de la <a href=\"{R}fr/koselig/privacy/#retention\">durée de conservation</a>.",
    # delete data
    d_title="Supprimer vos données — Koselig",
    d_desc="Comment supprimer les données du jeu Koselig : l’application sur le téléphone, les copies iCloud et Google Play Games, les statistiques et les rapports de plantage, les données publicitaires.",
    d_h1="Supprimer vos données",
    d_sub="Koselig, un jeu de Coffee Beans Studio",
    delete_html="""
<p><strong>Koselig</strong> fonctionne sans compte : il n’y a donc aucun compte à supprimer. Nous ne conservons pas votre progression sur nos serveurs. Si vous utilisez <em>Amis</em>, notre serveur conserve vos données d’<em>Amis</em> chiffrées : voyez plus bas comment les supprimer.</p>

<p>Dans le jeu, <em>Réglages → Supprimer mes données</em> ouvre cette page. Vous trouverez ci-dessous où chaque type de données est conservé et comment le supprimer.</p>

<h2>Données sur votre appareil</h2>
<p>La progression, les sauvegardes, les réglages, l’état de l’achat « Version complète sans pub » et votre choix de consentement publicitaire sont enregistrés sur votre téléphone. <strong>Pour tout effacer, supprimez l’application</strong> :</p>
<ul>
<li><strong>iPhone :</strong> maintenez le doigt sur l’icône de Koselig → <em>Supprimer l’app</em> → <em>Supprimer l’app</em>.</li>
<li><strong>Android :</strong> maintenez le doigt sur l’icône de Koselig → <em>Infos sur l’appli</em> → <em>Désinstaller</em> (ou <em>Stockage → Vider l’espace de stockage</em> pour garder l’application mais effacer ses données).</li>
</ul>
<p>Supprimer l’application n’annule pas et ne retire pas l’achat « Version complète sans pub » : il est rattaché à votre identifiant Apple ou à votre compte Google et pourra être restauré plus tard.</p>

<h2>Copie iCloud (iPhone)</h2>
<p>Sur iPhone, la progression et les sauvegardes sont aussi copiées dans votre propre iCloud. Cette copie est conservée par Apple sous votre identifiant Apple ; nous ne la lisons pas et ne pouvons pas la supprimer, et supprimer l’application ne l’efface pas. Pour arrêter la copie, désactivez l’interrupteur de Koselig dans <em>Réglages → [votre nom] → iCloud → Tout afficher</em>. Vous pouvez gérer les données de votre identifiant Apple et en demander la suppression à Apple sur <a href="https://privacy.apple.com/" rel="noopener">privacy.apple.com</a>.</p>
<p>Koselig n’utilise pas Game Center : votre identifiant Apple suffit pour les sauvegardes iCloud.</p>
<h2>Copie dans Google Play Games (Android)</h2>
<p>Sur Android, si vous êtes connecté à Google Play Games, la progression et les sauvegardes sont aussi copiées dans votre compte Google. Cette copie est conservée par Google ; nous ne pouvons ni la lire ni la supprimer à votre place. Vous pouvez :</p>
<ul>
<li>supprimer les données de Koselig dans votre profil Play Games, où l’on peut effacer les données d’un seul jeu : <a href="https://play.google.com/games/profile" rel="noopener">play.google.com/games/profile</a> ;</li>
<li>gérer ou supprimer vos données dans votre <a href="https://myaccount.google.com" rel="noopener">compte Google</a> ;</li>
<li>arrêter la copie : déconnectez-vous de Google Play Games sur le téléphone, ou ne vous y connectez pas ; la progression reste alors uniquement sur le téléphone.</li>
</ul>
<p>Si le jeu est encore installé et que vous êtes toujours connecté, la progression sera de nouveau copiée la prochaine fois que vous jouerez.</p>
<p>Les sauvegardes conservées dans votre compte Google ou Apple, c’est vous qui les gérez via les services de Google et d’Apple ; nous n’y avons pas accès.</p>
<p>Si Koselig est aussi installé sur un autre appareil avec le même identifiant Apple ou le même compte Google, cet appareil renverra sa progression dans le cloud : supprimez aussi l’application sur celui-ci ou désactivez-y la copie.</p>
<h2>Amis</h2>
<p>Si vous utilisez <em>Amis</em>, supprimez ses données avec <em>Supprimer mon profil</em> dans <em>Amis</em>. Si vous avez un profil, <em>Réglages → Supprimer mes données</em> vous le propose aussi en premier, puis ouvre cette page. Sont effacés aussitôt :</p>
<ul>
<li>vos données d’<em>Amis</em> sur le serveur ;</li>
<li>les données techniques créées pour <em>Amis</em> ; les restes techniques qui ne peuvent plus être lus sont supprimés sous 30 jours ;</li>
<li>le profil et la liste d’amis sur votre téléphone ;</li>
<li>vos amis dans la copie cloud (iCloud ou Google Play Games) : un indicateur de suppression y est inscrit, et votre autre appareil efface aussi vos amis.</li>
</ul>
<p>Votre progression dans le jeu reste, y compris les autocollants reçus de vos amis et le relevé des cadeaux et des farces (sans pseudo). Sans Internet, la suppression se termine au prochain lancement du jeu avec une connexion. Vos amis ne vous verront plus.</p>
<p>Pour retirer une seule personne, utilisez <em>Retirer de mes amis</em> : elle ne recevra plus de vos nouvelles. Ce que son téléphone a déjà reçu y reste jusqu’à ce qu’elle vous retire de ses amis et, depuis la version 1.0.21, au plus 30 jours sans nouvelles de vous. Nous n’avons accès au téléphone de personne.</p>
<p><strong>Supprimer seulement l’application n’efface pas aussitôt les données du serveur.</strong> Les données d’<em>Amis</em> sont conservées sur le serveur au plus 30 jours après la dernière fois que vous avez ouvert le jeu, puis supprimées. Les données techniques nécessaires au fonctionnement d’<em>Amis</em> sont conservées jusqu’à ce que vous utilisiez <em>Supprimer mon profil</em>. Utilisez donc d’abord <em>Supprimer mon profil</em>, puis supprimez le jeu.</p>
<p>Nous ne pouvons pas retrouver les données d’<em>Amis</em> à partir de votre adresse e-mail : elles ne sont liées ni à votre e-mail, ni à votre identifiant Apple, ni à votre compte Google (article 11 du RGPD). Seul <em>Supprimer mon profil</em>, dans le jeu, peut donc les effacer. Pour toute question, écrivez-nous à <a href="mailto:{EMAIL}">{EMAIL}</a>. Plus de détails à la section 12 de la <a href="{R}fr/koselig/privacy/#friends">politique de confidentialité</a>.</p>
<h2>Analyse et rapports de plantage</h2>
<p>Les statistiques et les rapports de plantage (Google Firebase) ne sont liés ni à votre nom ni à votre e-mail. Pour arrêter leur collecte, désactivez <em>Statistiques</em> dans les <em>Réglages</em> du jeu (ou refusez dans la fenêtre de consentement, là où elle s’affiche). À côté de l’interrupteur <em>Statistiques</em>, <em>Réinitialiser mes statistiques</em> efface de votre appareil les statistiques et les rapports de plantage pas encore envoyés ; les nouvelles statistiques ne sont alors plus liées aux précédentes. Les statistiques déjà envoyées ne sont pas liées à vous et sont supprimées automatiquement à la fin de la durée de conservation décrite à la section 9 de notre <a href="{R}fr/koselig/privacy/#retention">politique de confidentialité</a>.</p>
<p>Vous pouvez aussi écrire à <a href="mailto:{EMAIL}?subject=Delete%20my%20data">{EMAIL}</a> : nous vous répondrons dans un délai d’un mois. Comme les statistiques ne sont pas liées à vous, nous ne pouvons généralement pas savoir quelles données sont les vôtres (article 11 du RGPD). Dans ce cas, nous vous le dirons, et les données seront de toute façon supprimées automatiquement.</p>
<h2>Données publicitaires</h2>
<p>Les publicités de Koselig sont fournies par Google AdMob. Google est responsable du traitement des données qu’il collecte. Vous pouvez :</p>
<ul>
<li>réinitialiser ou supprimer votre identifiant publicitaire Android : <em>Paramètres → Google → Annonces</em> ;</li>
<li>modifier votre consentement dans le jeu : <em>Réglages → Publicité et données</em> ;</li>
<li>gérer ou supprimer des données dans votre compte Google : <a href="https://myadcenter.google.com/" rel="noopener">Mon Centre publicitaire</a> et <a href="https://myaccount.google.com/data-and-privacy" rel="noopener">Données et confidentialité</a> ;</li>
<li>découvrir comment Google utilise les données des applications : <a href="https://policies.google.com/technologies/partner-sites" rel="noopener">policies.google.com</a>.</li>
</ul>

<h2>Vos e-mails</h2>
<p>Si vous nous avez écrit et souhaitez que vos messages soient supprimés, envoyez une demande à <a href="mailto:{EMAIL}?subject=Delete%20my%20data">{EMAIL}</a> depuis la même adresse. Nous les supprimerons sous 30 jours et vous le confirmerons.</p>
<p>Plus de détails : <a href="{R}fr/koselig/privacy/">Politique de confidentialité</a>.</p>
""",
    nf_title="Page introuvable — Coffee Beans Studio",
    nf_h1="Cette page s’est éteinte comme une bougie",
    nf_p="L’adresse est peut-être erronée, ou la page a été déplacée.",
    nf_cta="Retour au studio",
)

# ─────────────────────────────── ITALIANO ───────────────────────────────
# Термины игры — колонка «it» единого источника строк игры (teksty_gen.py в репозитории игры); правовые тексты — смысл английских без изменений.
L["it"] = dict(
    name="Italiano", short="IT", date="25 dicembre 2026",
    nav_koselig="Koselig", nav_support="Assistenza", skip="Vai al contenuto", lang_label="Lingua",
    foot_legal="Privacy", foot_terms="Termini", foot_support="Assistenza", foot_delete="Elimina dati",
    home_title="Coffee Beans Studio — giochi indipendenti per smartphone",
    home_desc='Coffee Beans Studio è un piccolo studio indipendente. Koselig, un rompicapo accogliente in un vassoio di legno, è uscito su App Store e Google Play. Il prossimo: BUGS: Arcade Salon, uno sparatutto spaziale retrò su schermo CRT.',
    hero_eyebrow="Coffee Beans Studio",
    hero_h1="Piccoli giochi,<br>fatti con cura",
    hero_p='Siamo Coffee Beans Studio. Il nostro primo gioco, Koselig, è uscito su App Store e Google Play; il secondo, BUGS, è in arrivo.',
    hero_cta="Scopri Koselig",
    hero_cta_bugs="Scopri BUGS",
    ch1_h="A fuoco lento",
    ch1_p="Coffee Beans Studio è un piccolo studio indipendente. Ci stanno a cuore regole che si imparano in un minuto e un design onesto. Koselig è un rompicapo tranquillo fatto di legno, lino e luce di candela; BUGS è uno sparatutto arcade luminoso disegnato con caratteri che brillano.",
    ch2_h="Koselig",
    ch2_sub="Un rompicapo a incastro in un vassoio di legno",
    ch2_p="Sistema tutti i pezzi nel vassoio di legno. Un sentiero invernale di 24 livelli conduce dai piccoli vassoi 4×4 fino all’8×8, e un bambino porta a casa un piccolo abete: ogni livello che risolvi ci appende un nuovo addobbo.",
    ch2_cta="Tutto sul gioco",
    hb_sub="Uno sparatutto spaziale retrò su schermo CRT",  # блок BUGS на главной (игра на английском; страница /bugs/ — только английская)
    hb_p="Due sparatutto spaziali in un unico terminale luminoso: 300 ondate e 100 boss disegnati con caratteri ASCII.",
    hb_note="iPhone e iPad · in inglese",
    # главная 02.12.2026: Koselig вышел (App Store 1.0.14), список и «Новое» — из карточки App Store 1.0.14
    hk_feats=[
        'Fino a tre stelle per ogni vassoio',
        'Aiuti solo quando li chiedi: controllare il vassoio, sistemare una disposizione quasi giusta o mettere un pezzo',
        'Sette vassoi, quattro tavoli, cinque materiali per i pezzi',
        'Niente banner, niente pop-up',
    ],
    hk_store_alt="Scarica su App Store",
    gp_store_alt='Disponibile su Google Play',
    hk_store_note='iPhone, iPad e Android',
    hn_h="Novità in Koselig",
    hn_p='Dopo il livello 24, sulla mappa si illumina una casetta: lì ogni giorno ti aspetta un nuovo <em>Livello del giorno</em>. Un quarto tavolo, <em>Bosco</em>, con il falò la sera e la luna di notte. Un nuovo aiuto, <em>Puzzle</em>: frammenti di un’immagine sui pezzi mostrano dove va ciascuno. E i livelli 1–19 ora sono aperti da subito.',
    word_q="koselig",
    word_def="<em>norvegese</em> — accogliente, caldo, piacevolmente intimo. La sensazione di una candela, di una coperta e di buona compagnia.",
    end_h="Passa a salutarci",
    end_p="Domande, idee o un bug in uno dei nostri giochi? Leggiamo ogni messaggio.",
    # Koselig
    k_title='Koselig — un rompicapo accogliente in un vassoio di legno, per iPhone, iPad e Android',
    k_desc='Koselig è un rompicapo tranquillo in un vassoio di legno: 24 livelli su un sentiero invernale, fino a tre stelle per ogni vassoio, aiuti solo quando li chiedi e, alla fine del sentiero, il Livello del giorno, sempre nuovo. Su App Store e Google Play.',
    k_eyebrow="Un gioco di Coffee Beans Studio",
    k_h1="Koselig",
    k_lead="Un rompicapo accogliente in un vassoio di legno. Sistema tutti i pezzi nel vassoio e aiuta un bambino a portare a casa il suo alberello.",
    k_about_h="Un rompicapo senza fretta",
    k_about_p=[
        'Koselig è un rompicapo di legno tranquillo, che sembra posato sul tavolo davanti a te. Trascina un pezzo con il dito, toccalo per ruotarlo, toccalo due volte per capovolgerlo e riempi ogni casella del vassoio. Ogni vassoio pieno è una vittoria, e alcuni nascondono una soluzione perfetta, in cui due pezzi dello stesso colore non si toccano mai.',
        'Un sentiero invernale illuminato dalle lanterne conta 24 livelli, dai piccoli vassoi 4×4 fino all’8×8. Ogni capitolo ti insegna prima un trucco su un vassoio piccolo, poi ti dà un livello in cui usarlo da solo. Un bambino porta a casa un piccolo abete lungo il sentiero, e ogni livello che risolvi ci appende un nuovo addobbo.',
        'Il gioco non mostra mai la soluzione di sua iniziativa. Quando ti senti bloccato, tocca <em>Bloccato?</em> e gli aiuti si aprono uno alla volta, dal più leggero al più forte: <em>Ha soluzione?</em> ti dice solo se la tua posizione si può ancora completare, <em>Sistemare</em> trasforma una disposizione quasi giusta in una che puoi finire e <em>Prossima mossa</em> mette un pezzo al suo posto. Dal livello 7 c’è anche <em>Puzzle</em>: frammenti di un’immagine sui pezzi mostrano dove va ciascuno. Dal livello 8 puoi saltare un livello e tornare più tardi a prendere il suo addobbo.',
    ],
    k_feat_h="Cosa c’è dentro",
    k_feats=[
        ('Al tuo ritmo', 'I livelli 1–19 sono aperti da subito. I livelli 20–24 sono il <em>Capitolo finale</em>: un nuovo livello al giorno, oppure il successivo subito con un breve video. La <em>Versione completa senza annunci</em> apre subito tutti i livelli e il finale.'),
        ('Un sentiero invernale', '24 livelli, dai vassoi 4×4 fino all’8×8. Alla fine l’alberello ti aspetta accanto al camino, con gli addobbi che hai raccolto.'),
        ('Livello del giorno', 'Hai risolto tutti e 24? Sulla mappa si illumina una casetta, e lì ogni giorno ti aspetta un nuovo livello sul grande vassoio 8×8. La difficoltà segue il modo in cui hai percorso il sentiero e non è mai più facile della sua fine. Non l’hai risolto oggi? Domani ritrovi lo stesso livello.'),
        ('Stelle', 'Fino a tre stelle per ogni vassoio. Controllare se il vassoio ha ancora soluzione non costa mai una stella; gli aiuti più forti ne costano una.'),
        ('Regalo del giorno', "Ogni giorno sulla mappa ti aspetta una scatola regalo. Sotto la <em>i</em> vedi tutti i premi e le loro probabilità. Due tentativi al giorno, ognuno con un breve video, oppure senza video con la <em>Versione completa senza annunci</em>. Dentro: un addobbo per l’albero, un pezzo magico, una regola del livello, la caccia all’errore, un <em>Puzzle per un livello</em>, un talismano stella o il raro adesivo <em>Quadrifoglio d'oro</em>. I promemoria arrivano solo se li permetti."),
        ('Adesivi e album', 'Alla vittoria, <em>Tadà!</em> ti mostra ogni nuovo adesivo. L’<em>Album</em> sulla mappa è un libro da 28 adesivi, e per ognuno c’è scritto come ottenerlo.'),
        ('Quattro tavoli', 'Rovere, lino e noce, ognuno con la sua vita quieta: una candela, il vapore del tè, la lavanda mossa dalla brezza. E <em>Bosco</em>: la sera arde un falò, di notte splende la luna. Te lo porta il terzo <em>Regalo del giorno</em> (i giorni non devono essere di fila); con la <em>Versione completa senza annunci</em> è subito tuo.'),
        ('Vassoi e pezzi', 'Vassoi in pino, noce, pietra, acciaio, ottone, ulivo e ciliegio. Pezzi verniciati, in legno, pietra, metallo e terrazzo, e il loro suono cambia con il materiale.'),
        ('Il gatto', 'Se lasci il gioco fermo per un po’, una zampa di gatto può rubare un pezzo dal tavolo. Il pezzo torna sempre, e puoi disattivare il gatto nelle Impostazioni.'),
        ('Salvataggi', 'Tre slot per salvare una disposizione e tornarci più tardi.'),
        ('Sette lingue', 'Italiano, English, Español, Deutsch, Français, Polski e Русский.'),
    ],
    k_ads_h="Pubblicità onesta",
    k_ads_p="Niente banner e niente pop-up. Un breve video parte solo quando lo scegli tu: per un aiuto o il controllo <em>Bloccato?</em>, per saltare un livello, per il regalo del giorno o per aprire subito il livello successivo. Un unico acquisto facoltativo, <em>Versione completa senza annunci</em>, apre subito tutti i livelli e il finale e toglie i video.",
    k_shots_h="Screenshot",
    k_shot_alts=[
        "La mappa invernale: un bambino porta un abete lungo un sentiero innevato con le lanterne",
        "Un vassoio di noce sul tavolo di lino, con accanto un pezzo verniciato",
        "Un vassoio di pietra sul tavolo di noce, con pezzi di legno",
        "Un vassoio di ulivo sul tavolo di rovere, con pezzi di pietra",
        "Un vassoio di ottone sul tavolo di lino, con pezzi di metallo",
        "Un vassoio d’acciaio sul tavolo di noce, con pezzi in terrazzo",
    ],
    k_platforms='iPhone, iPad e Android · Italiano, English, Español, Deutsch, Français, Polski, Русский',
    k_links_h="Buono a sapersi",
    # legal common
    legal_updated="Ultimo aggiornamento",
    # privacy
    p_title="Informativa sulla privacy — Koselig",
    p_desc="Come il gioco Koselig e coffeebeansstudio.eu trattano i tuoi dati: nessun account, progressi sul tuo dispositivo, Google AdMob per i video con premio facoltativi, acquisti tramite Apple e Google.",
    p_h1="Informativa sulla privacy",
    p_sub="Koselig e coffeebeansstudio.eu",
    # ИМЯ ПОКУПКИ: решено владельцем 23.12 — «Коллекционное издание» с 1.0.20. Пока в магазинах живёт 1.0.19, главным стоит
    # прежнее имя, а новое названо в §5, условиях §3 и поддержке. Когда 1.0.20 выйдет в обоих магазинах — поменять местами всюду.
    privacy_html="""
<p class="note">La versione vincolante è quella <a href="{R}koselig/privacy/">inglese</a>; questa è una traduzione per comodità.</p>
<p>Questa informativa spiega che cosa succede ai tuoi dati quando giochi a <strong>Koselig</strong> su iPhone o Android e quando visiti <strong>coffeebeansstudio.eu</strong>. L’abbiamo scritta in base a ciò che l’app fa davvero.</p>

<h2 id="who">Chi siamo</h2>
<p>Koselig è pubblicato da <strong>Coffee Beans Studio</strong>. Il titolare del trattamento dei tuoi dati personali ai sensi del GDPR è <strong>Dzmitry Kurtsikau</strong>, persona fisica residente in Polonia («noi»). Indirizzo postale: {ADDRESS}. Per qualsiasi domanda sulla privacy, scrivi a <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>

<h2 id="short">In breve</h2>
<ul>
<li><strong>Nessun account Koselig</strong> e nessun accesso presso di noi. Solo per i salvataggi nel cloud, all’avvio il gioco ti chiede di accedere a Google Play Games su Android; su iPhone salva nel tuo iCloud e non usa Game Center. Non ti chiediamo mai email, numero di telefono o il tuo vero nome; solo se usi <em>Amici</em> scegli un nickname, che inventi tu.</li>
<li>Progressi e impostazioni sono <strong>salvati sul tuo dispositivo</strong>; su iPhone vengono anche copiati nel tuo iCloud personale e, su Android, nel tuo account Google Play Games se hai effettuato l’accesso. Noi non li riceviamo.</li>
<li>Il gioco mostra annunci <strong>solo quando scegli tu</strong> di guardare un breve video con premio: per un aiuto o il controllo <em>Bloccato?</em>, per saltare un livello, per il regalo del giorno o per aprire subito il livello successivo. Non ci sono banner né annunci interstitial. Gli annunci sono forniti da <strong>Google AdMob</strong>, che tratta dati e identificatori del dispositivo.</li>
<li>Dove la legge lo richiede (ad esempio nel SEE, nel Regno Unito e in Svizzera), prima di mostrarti annunci personalizzati ti viene chiesto il <strong>consenso</strong> tramite il modulo di Google.</li>
<li>L’acquisto facoltativo <strong>«Versione completa senza annunci»</strong> è gestito da Apple o da Google. Non vediamo mai i tuoi dati di pagamento.</li>
<li>Koselig usa <strong>Google Firebase</strong> per le statistiche di gioco, le segnalazioni degli arresti anomali e le impostazioni del gioco. Finché la fase del consenso non è conclusa, il gioco non invia nulla a Firebase. Nel SEE, nel Regno Unito e in Svizzera Firebase si usa solo con il tuo consenso; altrove puoi disattivare statistiche e segnalazioni degli arresti anomali. L’interruttore separato <em>Statistiche</em> nelle <em>Impostazioni</em> funziona ovunque, e la tua scelta lì ha la precedenza. Le statistiche non contengono il tuo nome, la tua email o i tuoi contatti. Non vendiamo dati personali.</li>
<li><strong>Amici</strong> è facoltativo e resta spento finché non crei un profilo; e non serve comunque nessun account. Quello che condividi con gli amici è cifrato end-to-end e conservato nell’UE. I tuoi record vengono eliminati al massimo 30 giorni dopo l’ultima volta che hai aperto il gioco. Tutti i dettagli sono nella <a href="#friends">sezione 12</a>.</li>
</ul>

<h2 id="device">1. Dati salvati sul tuo dispositivo</h2>
<p>Koselig salva sul tuo telefono quanto segue, così puoi riprendere da dove avevi lasciato:</p>
<ul>
<li>progressi di gioco: livelli sbloccati, posizione attuale dei pezzi e i tuoi tre slot di salvataggio;</li>
<li>impostazioni: audio, lingua, tavolo, vassoio e pezzi scelti;</li>
<li>progressi nel bosco (dalla versione 1.0.20): l’esperienza, le pigne (la moneta del gioco) e il tuo grado; i risultati delle prove del maestro; i capi comprati nella bottega della Volpe e cosa indossa il bambino; quanti video per le pigne hai guardato in ciascun giorno; se è già stato mostrato il regalo della Volpe per chi giocava con le versioni precedenti; e quali suggerimenti sulle novità del gioco hai già visto;</li>
<li>per gli adesivi: le date dei giorni in cui hai giocato e vinto, oltre al fuso orario del telefono e al momento in cui è cambiato l’ultima volta, perché gli adesivi legati al giocare in giorni diversi o in certi momenti della giornata (per esempio a pranzo o la sera) siano contati correttamente e non si possano ottenere semplicemente cambiando l’ora;</li>
<li>se possiedi l’acquisto «Versione completa senza annunci»;</li>
<li>la tua scelta sul consenso pubblicitario, che l’SDK di consenso di Google salva sul dispositivo;</li>
<li>se usi <em>Amici</em>: il tuo profilo, l’elenco degli amici e gli ultimi dati ricevuti da ogni amico (nickname, livelli, stelle, eroe), i regali e gli scherzi mandati e ricevuti e il registro degli adesivi regalati agli amici o ricevuti da loro (vedi la <a href="#friends">sezione 12</a>).</li>
</ul>
<p>Questi dati restano sul tuo dispositivo e non ci vengono inviati. Vengono cancellati quando elimini l’app. <strong>Su iPhone</strong> progressi e salvataggi vengono anche copiati nel <strong>tuo iCloud personale</strong> (archivio chiave-valore di iCloud), per continuare su un altro dispositivo o dopo la reinstallazione. Questa copia è conservata da Apple con il tuo ID Apple; noi non possiamo leggerla. Se usi <em>Amici</em>, la stessa copia contiene anche i dati di <em>Amici</em>: il tuo profilo e l’elenco degli amici. Puoi disattivarla in Impostazioni di iOS → [il tuo nome] → iCloud → <em>Mostra tutto</em> → Koselig. Koselig non usa <strong>Game Center</strong>: per i salvataggi in iCloud basta il tuo ID Apple. L’acquisto «Versione completa senza annunci» si può sempre ripristinare tramite Apple o Google (Impostazioni → <em>Ripristina</em>).</p>
<p><strong>Su Android</strong> all’avvio il gioco ti chiede di accedere a <strong>Google Play Games</strong>. Se hai effettuato l’accesso, progressi e salvataggi vengono anche copiati nel tuo account Google (giochi salvati di Google Play Games Services), per continuare su un altro dispositivo o dopo la reinstallazione. Koselig non ha account propri. Questa copia è conservata da Google nel tuo account; noi non possiamo leggerla e non arriva sui nostri server. Se usi <em>Amici</em>, la stessa copia contiene anche i dati di <em>Amici</em>: il tuo profilo e l’elenco degli amici. Tramite l’SDK di Play Games, Google riceve il tuo profilo giocatore (nome giocatore e avatar) e i dati di salvataggio, e raccoglie anche dati di analisi e di diagnostica sul funzionamento del proprio SDK. Vedi le <a href="https://policies.google.com/privacy" rel="noopener">Norme sulla privacy di Google</a>. Se non accedi a Google Play Games o esci dall’account, i progressi restano solo sul telefono.</p>
<p><strong>Cosa contiene la copia nel cloud.</strong> La copia in iCloud o in Google Play Games contiene tutto ciò che è nell’elenco qui sopra, tranne la tua scelta sul consenso pubblicitario. Dalla versione 1.0.20 contiene anche i tuoi progressi nel bosco, il fuso orario del telefono usato per gli adesivi e un’indicazione che possiedi l’acquisto. Come prima, la copia è conservata da Apple o da Google nel tuo account; noi non possiamo leggerla.</p>

<h2 id="ads">2. Pubblicità: Google AdMob</h2>
<p>Koselig usa il <strong>Google Mobile Ads SDK</strong> (Google AdMob) per mostrare video con premio. Per avere un video pronto quando lo chiedi, l’app avvia l’SDK all’apertura e carica un video in background. Ciò significa che Google può ricevere dati dal tuo dispositivo <strong>anche se non guardi mai un video</strong>.</p>
<p>Tra i dati che Google può raccogliere e trattare tramite l’SDK ci sono:</p>
<ul>
<li>identificatori del dispositivo: su Android l’<strong>ID pubblicità</strong>; su iPhone l’identificatore per il fornitore e altri segnali del dispositivo;</li>
<li>il tuo <strong>indirizzo IP</strong>, che può servire a stimare una posizione approssimativa (paese o città);</li>
<li>informazioni sul dispositivo e sull’app: modello, sistema operativo e relativa versione, lingua, dimensioni dello schermo, versione dell’app;</li>
<li>interazioni con gli annunci: quali annunci sono stati caricati, mostrati, guardati fino alla fine o toccati.</li>
</ul>
<p>Google usa questi dati per pubblicare e misurare gli annunci, per prevenire frodi e abusi e — <strong>solo con il tuo consenso, dove il consenso è richiesto</strong> — per personalizzare gli annunci. Senza consenso, Google può comunque mostrare annunci non personalizzati o limitati, che usano pur sempre alcuni dati del dispositivo per il limite di frequenza, la misurazione e la prevenzione delle frodi.</p>
<p><strong>Su iPhone</strong> Koselig ti chiede una volta il permesso di tracciarti (App Tracking Transparency) prima di caricare gli annunci. Se lo consenti, Google può usare l’identificatore pubblicitario di Apple (IDFA) per personalizzare e misurare gli annunci. Se rifiuti, l’IDFA non è disponibile né per l’app né per Google, e il gioco funziona allo stesso modo. Puoi cambiare scelta in qualsiasi momento: Impostazioni di iOS → Privacy e sicurezza → Tracciamento.</p>
<p><strong>Su Android</strong> l’SDK Google Mobile Ads dichiara le autorizzazioni Privacy Sandbox per le API <strong>Topics</strong> e <strong>Attribution Reporting</strong> e per l’ID pubblicità di Privacy Sandbox. Se il telefono le supporta, Google può usarle per mostrare e misurare gli annunci; puoi disattivarle nelle impostazioni sulla privacy degli annunci del telefono.</p>
<p><strong>Altre reti pubblicitarie.</strong> Gli annunci in Koselig provengono solo da Google AdMob; non usiamo la mediazione con altre reti pubblicitarie e, dalla versione 1.0.17, l’app (su Android e su iPhone) non contiene SDK di altre reti pubblicitarie. Le versioni Android fino alla 1.0.16 inclusa contenevano gli SDK di <strong>Meta Audience Network</strong> e <strong>AppLovin</strong>: non mostravano annunci in Koselig, ma all’avvio dell’app potevano contattare i propri server e ricevere dati tecnici del dispositivo. Se hai ancora una di queste versioni, vedi l’<a href="https://www.facebook.com/privacy/policy/" rel="noopener">Informativa sulla privacy di Meta</a> e l’<a href="https://www.applovin.com/privacy/" rel="noopener">Informativa sulla privacy di AppLovin</a>; aggiornando il gioco questi SDK vengono rimossi. Se un giorno aggiungeremo un’altra rete pubblicitaria, aggiorneremo prima questa informativa.</p>
<p>Maggiori informazioni da Google:</p>
<ul>
<li><a href="https://policies.google.com/technologies/partner-sites" rel="noopener">Come Google utilizza le informazioni dei siti o delle app che usano i suoi servizi</a></li>
<li><a href="https://policies.google.com/privacy" rel="noopener">Norme sulla privacy di Google</a></li>
<li><a href="https://www.google.com/about/company/user-consent-policy/" rel="noopener">Norme di Google relative al consenso degli utenti dell’UE</a></li>
<li><a href="https://support.google.com/admob/answer/10113207" rel="noopener">Strumenti di Google per il consenso nelle app (UMP)</a></li>
<li><a href="https://myadcenter.google.com/" rel="noopener">Il mio Centro annunci — gestisci la personalizzazione degli annunci nel tuo account Google</a></li>
</ul>

<h2 id="consent">3. Il tuo consenso e come modificarlo</h2>
<p>Nelle regioni in cui il consenso è richiesto, Koselig mostra il modulo di consenso di Google (User Messaging Platform) prima di richiedere annunci. Puoi accettare, rifiutare o scegliere le finalità. Puoi cambiare la tua scelta in qualsiasi momento nel gioco: <strong>Impostazioni → Annunci e dati</strong> (la voce compare dove si applicano le regole sul consenso). Subito sotto, la voce separata <em>Statistiche</em>, visibile a tutti, attiva o disattiva le statistiche di gioco e le segnalazioni degli arresti anomali (vedi la sezione 4). Anche eliminare e reinstallare l’app azzera la tua scelta.</p>
<p>Puoi anche limitare gli annunci sul tuo dispositivo: su Android in <em>Impostazioni → Google → Annunci</em> (reimposta o elimina l’ID pubblicità); su iPhone in <em>Impostazioni → Privacy e sicurezza → Pubblicità di Apple</em>.</p>

<h2 id="firebase">4. Analisi del gioco e segnalazioni degli arresti anomali: Google Firebase</h2>
<p>Koselig usa <strong>Google Analytics for Firebase</strong>, <strong>Firebase Crashlytics</strong> e <strong>Firebase Remote Config</strong> (Google). Ci servono per capire quali livelli sono troppo difficili, trovare e correggere gli arresti anomali e regolare le impostazioni del gioco senza aggiornare l’app.</p>
<p><strong>Quando sono attive.</strong> Dove si applicano le regole sul consenso del GDPR (SEE, Regno Unito e Svizzera), l’analisi si attiva solo se nel modulo di consenso di Google accetti le finalità 1, 7, 8, 9 e 10 del quadro IAB TCF (archiviare informazioni sul dispositivo, misurare le prestazioni di annunci e contenuti, comprendere il pubblico, migliorare i servizi), e le segnalazioni degli arresti anomali solo con le finalità 1 e 10. Altrove sono attive per impostazione predefinita in base al nostro legittimo interesse (sezione 8). Ovunque, l’interruttore <em>Statistiche</em> nelle <em>Impostazioni</em> le attiva o disattiva, e la tua scelta lì prevale sul modulo di consenso.</p>
<p><strong>Niente prima del consenso.</strong> Finché la fase del consenso non è conclusa (dove il modulo viene mostrato, finché non rispondi), il gioco non invia nulla a Firebase. In particolare, non avvia Remote Config e non crea l’identificatore di installazione di Firebase (Firebase Installation ID). Nel SEE, nel Regno Unito e in Svizzera Remote Config si avvia solo se accetti la finalità 1 del TCF («archiviare informazioni su un dispositivo e/o accedervi»); altrove, una volta conclusa la fase del consenso. Se rifiuti, Remote Config non si avvia affatto e il gioco funziona con le sue impostazioni integrate, gli stessi valori che impostiamo in Firebase. Finché la fase del consenso non è conclusa, gli eventi sull’uso del gioco (anche quelli della schermata iniziale e del modulo di consenso stesso) restano solo nella memoria del telefono: non vengono scritti nella sua memoria di archiviazione e non vengono passati a Firebase. Se la fase del consenso attiva le statistiche, vengono inviati allora. Se rifiuti, se la fase del consenso non può essere completata (per esempio senza connessione a internet) o se chiudi il gioco prima, vengono cancellati e non vengono mai inviati; anche disattivare l’interruttore <em>Statistiche</em> li cancella. Se in precedenza hai attivato tu l’interruttore <em>Statistiche</em>, le statistiche vengono inviate dall’avvio del gioco, come hai scelto.</p>
<ul>
<li><strong>Analytics</strong> riceve un identificatore dell’istanza dell’app generato da Firebase ed eventi sull’uso del gioco: mappa mostrata e perché; ingresso in un livello e da dove, livello completato (con la valutazione in stelle), azzerato, abbandonato, ripreso o saltato; passi del tutorial dei gesti (suggerimento del gesto mostrato, gesto eseguito o suggerimento saltato); la tua prima mossa dopo l’avvio; il passaggio del gioco in background (su quale schermata, quanti secondi dopo l’avvio, su quale livello e dopo quante mosse); la storia del bambino sulla mappa mostrata o chiusa; suggerimenti e controllo <em>Bloccato?</em>; il suggerimento che compare quando per un po’ non ci sono progressi in un livello, mostrato o chiuso; video in cambio di un suggerimento offerto, richiesto, guardato, chiuso prima della fine, non visualizzato a causa di un errore o non disponibile, e i ricavi che AdMob comunica per un annuncio mostrato; il regalo del giorno sulla mappa mostrato o ritirato, e come è stato usato il suo premio; la scheda che ti ricorda un regalo in attesa, mostrata o chiusa; la scheda con due modi per proseguire dopo i primi livelli, mostrata, e come è stato aperto il livello successivo (con l’acquisto, come livello del giorno o con un video); un aiuto che in quel momento non si poteva dare, e perché; come si sono conclusi il modulo di consenso, la richiesta di autorizzazione al tracciamento, un acquisto o un video; il materiale del tavolo che scegli; progressi uniti alla copia nel cloud; la richiesta di valutare il gioco; impostazioni aperte; acquisto «Versione completa senza annunci» avviato, completato, in attesa o non riuscito; oltre a eventi tecnici sulla velocità di caricamento e sui problemi all’avvio (vedi sotto). Analytics <strong>non raccoglie identificatori pubblicitari</strong>: su Android per Analytics è disattivata la raccolta dell’ID pubblicità, su iPhone quella dell’IDFA e dell’identificatore per il fornitore (IDFV). Non colleghiamo le statistiche al tuo nome o alla tua email. (Gli annunci di AdMob possono comunque usare l’identificatore pubblicitario in base al tuo consenso: vedi le sezioni 2 e 3.)</li>
<li>Dalla versione 1.0.17 <strong>Analytics</strong> riceve anche eventi su: <strong>adesivi e album</strong> — adesivo ottenuto (quale, il suo grado da 1 a 3, in quale livello del gioco o fuori da un livello, ad esempio dal regalo del giorno o dal lupo); finestra «Nuovo adesivo» dopo una vittoria mostrata e come è stata chiusa (all’album, avanti, tocco fuori dalla finestra o tasto Indietro su Android); album aperto (da dove e quanti adesivi hai), pagina girata, scheda di un adesivo aperta (quale, già ottenuto o ancora vuoto, in quale pagina), album chiuso (per quanti secondi è rimasto aperto, quante schede sono state aperte e quante pagine girate); <strong>il lupo e la maschera d’orso</strong> — scheda del lupo mostrata (come si è aperta, quanti amuleti hai e se possiedi la versione completa); ogni scelta sulla scheda (ingannare il lupo con la maschera d’orso, guardare un video, usare un amuleto, tornare domani, saltare, «non ora» o tocco fuori dalla scheda); lupo superato e come; puzzle della maschera d’orso iniziato, aiuto usato nel puzzle (come è stato pagato e quanti pezzi erano già al loro posto), puzzle ricominciato, abbandonato senza risolverlo o risolto (secondi, mosse, aiuti e ripartenze); <strong>la scatola del regalo del giorno</strong> — scatola aperta (livello, numero del giorno, se possiedi la versione completa e se è il primo o il secondo tentativo; il secondo si può avere con un secondo video); tabella con le probabilità di ogni premio aperta (con le probabilità mostrate); scatola chiusa senza prendere il premio (come e se avevi guardato le probabilità); premio ritirato (a quale tentativo e come); l’adesivo raro «Quadrifoglio» del regalo conta come qualsiasi altro adesivo ottenuto; <strong>menu <em>Bloccato?</em> aperto</strong> — livello, secondi passati sul livello (a passi di 10 secondi), mosse fatte, aiuti rimasti e come è stato pagato (video, acquisto o una carica del regalo del giorno); <strong>promemoria</strong> — passi della richiesta di autorizzazione (la nostra finestra mostrata, la tua risposta nella nostra finestra e nella finestra di sistema del telefono, promemoria attivati o disattivati nelle <em>Impostazioni</em> e che cosa ha fatto partire la richiesta); promemoria programmati quando esci dal gioco (quanti, quale tipo arriva per primo e tra quante ore, o perché non ne è stato programmato nessuno); gioco aperto dopo un promemoria (quale promemoria, quanti minuti dopo che è scattato, a passi di 10 minuti, se il gioco è stato avviato o è tornato dal background, e se ciò è stato rilevato dal tuo tocco sul promemoria o solo stimato in base all’ora, cioè un’apertura entro 3 ore dal promemoria); <strong>un riepilogo di ogni tentativo su un livello</strong>, inviato una sola volta alla fine — come è finito (vittoria, uscita, ripartenza o livello saltato); il primo pezzo messo sul vassoio (quale, la sua dimensione, quanto tempo è passato prima di posarlo, dove e con quale orientamento); quanti pezzi sono stati posati, tolti, ruotati e capovolti e quante volte un pezzo lasciato non entrava; il tempo attivo del tentativo; una registrazione abbreviata delle mosse (quale pezzo è andato in quale casella e con quale orientamento, o è stato ripreso; al massimo 100 caratteri); con questi riepiloghi misuriamo quanto sono davvero difficili i livelli; <strong>la scelta del percorso di livelli</strong> — dopo i livelli 2–6 il gioco sceglie, in base al tuo ritmo, uno tra diversi percorsi preparati in anticipo con livelli di difficoltà diversa (il tempo su ogni livello rispetto al suo tempo abituale, più gli aiuti e i controlli <em>Bloccato?</em> usati); gli eventi sono: percorso assegnato (a quale passo, i valori di ritmo per ogni livello e perché); percorso cambiato in seguito (da quale a quale, in quale momento, perché i livelli erano troppo difficili o troppo facili o perché sei uscito, e che cosa lo ha provocato: una vittoria, un blocco, un livello saltato, l’uscita o il passaggio del gioco in background); impostazione dei percorsi errata da Remote Config scartata; per confronto, una parte dei giocatori resta sul percorso standard come gruppo di prova; <strong>premio non dato</strong> — un video con premio al di fuori degli aiuti non ha dato il premio e hai visto un avviso: dove (regalo del giorno, promemoria di un regalo in attesa, superare il lupo, maschera d’orso o scheda con due modi per proseguire) e perché (niente internet, nessun video disponibile, video chiuso prima della fine o non aperto, annunci ancora in avvio o servizio pubblicitario non avviato entro 20 secondi); <strong>tempi dei livelli e record</strong> — il tempo di un livello vinto e la tua posizione tra tutti i giocatori di quel livello (record, migliore 10%, migliore 25%, nessuna o dati insufficienti), con il numero di giocatori confrontati. Questi eventi non contengono nome, email o identificatore pubblicitario, solo ciò che è successo nel gioco: quale adesivo, quale pulsante, quali mosse sul tavolo.</li>
<li>Dalla versione 1.0.18 <strong>Analytics</strong> riceve anche eventi su: <strong>il <em>Livello del giorno</em></strong> — indicazione sulla mappa che lo presenta vicino alla casetta mostrata, e se poi hai toccato la casetta e dopo quanti millisecondi; Livello del giorno iniziato (il numero del giorno, da quale percorso di difficoltà e da quale serie di livelli proviene e quanti giorni sono passati dalla tua ultima vittoria in un Livello del giorno) e risolto (gli stessi dati, più secondi, aiuti e stelle); <strong>il cacciatore e il coniglietto</strong> tra i livelli 12 e 13 — scheda mostrata (come si è aperta, quanti piedi di porco hai e se possiedi la versione completa); ogni scelta sulla scheda e nel livello della gabbia (smontare la gabbia, guardare un video, usare un piede di porco, tornare domani, saltare, «non ora» o tocco fuori dalla scheda); livello della gabbia aperto; coniglietto superato e come; ora un premio non dato può arrivare anche da questa scheda; <strong>i tavoli</strong> — tavolo chiuso, come <em>Bosco</em>, sbloccato (quale e perché: l’acquisto o il terzo giorno in cui hai ritirato il regalo del giorno) e tavolo scelto (quale e dove: nel menu, automaticamente quando ti viene regalato, o con il pulsante che rimette il tavolo precedente); <strong>l’aiuto <em>Puzzle</em></strong> — passi del tutorial che lo presentano (mostrato, eseguito o saltato, e dopo quanti millisecondi) e quando questa presentazione è stata mostrata e chiusa; <strong>avvisi di nuova versione</strong> — avviso mostrato (quale; come banner sulla mappa, come finestra «Novità» o come elenco delle novità aperto dal banner; quante volte è stato mostrato; in quale livello), <em>Aggiorna</em> toccato e come è stato chiuso l’avviso; <strong>menu <em>Bloccato?</em> aperto</strong> — ora anche se un video con premio era pronto e, se no, perché (ad esempio gli annunci si stanno ancora avviando, il video si sta ancora caricando o non è stato possibile caricarlo), e da dove è stato aperto il menu (il pulsante <em>Bloccato?</em>, la lampadina degli aiuti, il tutorial o il suggerimento che compare quando per un po’ non fai progressi in un livello); <strong>la lampadina degli aiuti</strong> — la lampadina nell’angolo in basso a destra del livello si è accesa (una volta per livello: in quale livello, dopo quanti secondi di attività nel livello e quanti secondi dopo che il pulsante <em>Bloccato?</em> ha iniziato a scintillare); <strong>la preparazione dei video con premio</strong> — primo video dopo l’avvio del gioco pronto per essere mostrato (quanti secondi dopo l’avvio, quanti caricamenti non sono riusciti prima e come si è concluso la fase del consenso); video caricato rimasto inutilizzato per circa un’ora e sostituito da uno nuovo (quanti minuti ha atteso e se ne è stato richiesto uno nuovo); schermata in attesa di un video ancora in caricamento dopo che hai scelto di guardarlo (dove, quanti millisecondi ha atteso e come è finita: il video è partito, l’attesa è stata troppo lunga, non è stato possibile caricarlo, hai scelto di non aspettare o hai lasciato il gioco o la schermata); <strong>la scheda «Versione completa senza annunci» dopo un video con premio</strong> — scheda mostrata (dopo quanti video guardati fino alla fine in questa sessione di gioco, dopo quale video e quale delle sue due immagini mostrava) e la tua risposta (acquistare o <em>Non ora</em>); <strong>tocchi su un video con premio</strong> — dove è stato mostrato il video e dopo quanti millisecondi dal suo inizio l’hai toccato, per distinguere i tocchi accidentali da quelli voluti; <strong>acquisto ripristinato</strong> — quale prodotto e come è tornato (un controllo con l’App Store o Google Play, ad esempio dopo aver reinstallato il gioco, o il pulsante <em>Ripristina</em>). Anche questi eventi non contengono nome, email o identificatore pubblicitario.</li>
<li>Dalla versione 1.0.19 <strong>Analytics</strong> riceve anche eventi su: <strong>l’aiuto del gatto</strong> — il gatto ha fatto una mossa al posto tuo in un livello (ha messo un pezzo oppure, se il piano era finito in un vicolo cieco, ha tolto il gruppo di pezzi più piccolo che dava fastidio, e quanti), se il piano era in un vicolo cieco, in quanti millisecondi il gioco ha trovato la mossa e se la ricerca ha raggiunto il suo limite, e come è stato pagato l’aiuto (per esempio con un video, con l’acquisto, con una carica del regalo del giorno o nel tutorial); lezione del gatto mostrata e completata (e dopo quanti millisecondi); nuvoletta del gatto accanto al piano mostrata (perché da un po’ non facevi progressi o avevi tolto molti pezzi in poco tempo, e dopo quanti secondi nel livello) e la tua risposta (vedere una mossa in cambio di un video o continuare da solo); <strong>i segnali di attenzione</strong> — i segnali che compaiono uno dopo l’altro quando non fai progressi in un livello (quale passo, quale segnale, quanti secondi senza progressi e se il piano era in un vicolo cieco); l’evento di apertura del menu <em>Bloccato?</em> ora indica anche dopo quale di questi passi è stato aperto; <strong>rigiocare un livello già vinto</strong> — partita ripetuta iniziata (dalla mappa, continuando o con <em>Rigioca</em> nella finestra di vittoria) e vinta (le tue stelle migliori prima di questo tentativo, le stelle di questa vittoria e gli aiuti usati); <strong>i set festivi</strong> — set festivi di vassoi e pezzi non sbloccati mostrati nel menu a chi non li possiede, tocco su un set non sbloccato, set indossato o tolto (nel menu o in prova) e schermata d’acquisto aperta (da dove); <strong>il tutorial dei gesti</strong> — un passo completato ora indica anche come è stato fatto il gesto (doppio tocco, tocco o pulsante); <strong>la scheda «Versione completa senza annunci» dopo un video con premio</strong> — i video guardati fino alla fine ora si contano su tutto il tempo di utilizzo di questo telefono, non solo nella sessione di gioco in corso, e l’evento indica quale regola di conteggio è stata usata. Anche questi eventi non contengono nome, email o identificatore pubblicitario.</li>
<li>Dalla versione 1.0.20 <strong>Analytics</strong> riceve anche eventi su: <strong>il terzo giorno di gioco</strong> — una sola volta, quando apri il gioco in un terzo giorno diverso (non per forza consecutivo), con il numero di giorni; chi aveva già giocato in tre o più giorni diversi prima di questa versione non lo invia; <strong>i suggerimenti sulle novità del gioco</strong> — breve suggerimento che presenta una novità (per esempio la bottega della Volpe, il regalo del giorno, le prove del maestro, l’album o il libro <em>Note accanto al fuoco</em>) mostrato (quale, quanti livelli del sentiero avevi completato e se avevi aggiornato da una versione precedente), seguito (se hai toccato ciò che indicava o l’hai letto fino in fondo) o chiuso senza seguirlo (come: tocco altrove, chiusura, uscita dalla schermata, un’altra finestra o l’inizio di un livello, oppure non c’era niente da indicare) e per quanti millisecondi è rimasto sullo schermo; <strong>le prove del maestro</strong> — prova iniziata dalla corona sulla mappa (a quale punto della mappa appartiene, se è la prima o la seconda prova in quel punto, su quale percorso di livelli e con quale serie di pezzi, e il tuo miglior risultato prima di questo tentativo) e vinta (gli stessi dati, più secondi, aiuti e stelle); <strong>la fine del sentiero</strong> — una sola volta, la prima vittoria nell’ultimo livello del sentiero (la sequenza di livelli attraverso la mappa): quale percorso, quanti giorni sono passati da quando hai installato il gioco (se si sa), quanti livelli hai saltato con un video e non hai più risolto, la somma delle tue stelle migliori sul sentiero, se possiedi la versione completa e quante prove del maestro hai superato; <strong>il passaggio alla nuova mappa da 30 livelli</strong> — una sola volta, quando il gioco trasferisce i tuoi progressi dalla mappa precedente da 24 livelli: il numero di livelli prima e dopo, quanti dei nuovi livelli sono stati contati come completati, la tua posizione sulla mappa prima e dopo il trasferimento, e l’esperienza e le pigne ricevute in regalo (se ce ne sono state); <strong>un capitolo dell’album completato</strong> — quale, una volta per capitolo; <strong>la richiesta di valutare il gioco</strong> — la richiesta non è stata mostrata anche se avevi già vinto abbastanza livelli, e perché (per esempio la vittoria era arrivata con degli aiuti, sullo schermo c’era un tutorial o un’altra finestra, oppure la volta precedente il gioco si era chiuso per un errore); richiesta passata alla finestra di valutazione dello store: se il modulo di valutazione dello store era disponibile, se subito dopo il gioco ha perso il focus e per quanto tempo circa (a fasce). Né Apple né Google comunicano all’app se la finestra di valutazione è apparsa davvero né quale valutazione hai dato, quindi non lo sappiamo neanche noi; voce di menu <em>Valuta il gioco</em> toccata (App Store o Google Play); <strong>la scheda con due modi per proseguire</strong> — ora anche quanti livelli si possono giocare in quel momento senza l’acquisto; <strong>il punto sulla mappa</strong> — gli eventi di un livello, della scheda con due modi per proseguire e della fine del sentiero indicano a quale serie di pezzi, a quale versione della mappa (24 o 30 livelli), a quale punto della mappa e a quale percorso di livelli si riferiscono; <strong>la bottega della Volpe</strong> — se non possiedi la versione completa, nella bottega della Volpe puoi guardare un video con premio per ottenere pigne (al massimo due volte al giorno); gli eventi sui video con premio descritti sopra, compreso un premio non dato, ora registrano anche questo punto. Anche questi eventi non contengono nome, email o identificatore pubblicitario. Inoltre <strong>Analytics</strong> riceve due proprietà del gioco installato: il numero di build dell’app e il tipo di build (una versione dell’App Store o di Google Play, oppure una delle nostre build di prova interne), così sappiamo da quale build arriva un evento.</li>
<li>Dalla versione 1.0.20 <strong>Analytics</strong> riceve anche eventi su <strong><em>Amici</em></strong> (vedi la sezione 12): schermata <em>Amici</em> aperta (se hai un profilo e degli amici, e quanti amici); invito inviato e invito accettato (in che modo e quanti amici hai); amico aggiunto (quanti amici hai e se il suo nickname era visibile subito); amico rimosso (quanti amici restano); amico bloccato e amico sbloccato (quanti amici hai); profilo creato; profilo eliminato. <strong>Regali e scherzi tra amici</strong>: regalo inviato (Raggio di sole o Nuvoletta, e se rispondeva a un pacchetto di quell’amico); regalo aperto (quale e quante ore ha aspettato); scherzo inviato (quale, di quanti livelli sei avanti o indietro rispetto all’amico e se era una risposta); scherzo comparso sulla tua mappa (quale, quante ore ha aspettato e a quale livello); scherzo tolto (quale; come: rompicapo risolto, talismano, tempo scaduto o blocco; dopo quanti minuti e quante tappe del rompicapo erano state fatte); pacchetto che non è arrivato all’amico (regalo o scherzo, e perché: blocco, versione vecchia del gioco, scadenza o altro motivo). <strong>Adesivi</strong>: adesivo regalato a un amico con <em>Regala un adesivo</em> e adesivo accettato da un amico (quale). Questi eventi non contengono nickname.</li>
<li><strong>Crashlytics</strong>, dopo un arresto anomalo, riceve una segnalazione: lo stato tecnico dell’app, lo stack trace, il modello del dispositivo e la versione del sistema, e un identificatore di installazione Crashlytics.</li>
<li><strong>Remote Config</strong> scarica le impostazioni del gioco e invia paese, lingua, fuso orario, versioni dell’app e del sistema, insieme all’identificatore di installazione di Firebase.</li>
<li><strong>Record dei livelli senza nomi.</strong> Una volta al giorno calcoliamo dalle statistiche di tutti i giocatori, per ogni livello, il tempo migliore e i tempi che segnano il migliore 10% e il migliore 25%. Contano solo le prime vittorie senza aiuti, i tempi impossibilmente rapidi vengono scartati e i giocatori in Polonia e negli Stati Uniti (lo sviluppatore e i tester) non sono conteggiati. Al gioco arrivano tramite Remote Config solo questi tempi per ogni livello e il numero di giocatori, senza nomi e senza dati dei singoli giocatori. Il gioco confronta il tuo tempo con questi valori sul tuo telefono.</li>
</ul>
<p>Gli eventi tecnici ci mostrano quanto velocemente il gioco si avvia e si carica sui diversi telefoni e se l’avvio non riesce. I primi tre vengono inviati una volta per avvio, gli ultimi due solo quando qualcosa va storto; come tutte le statistiche, solo quando le statistiche sono attive:</p>
<ul>
<li><code>boot_ready</code> — il gioco è pronto dopo l’avvio: <code>total_ms</code> e <code>process_ms</code> (tempo fino a quando il gioco è pronto, contato da diversi punti di partenza), <code>consent</code> (l’esito della fase del consenso), <code>att</code> (lo stato dell’autorizzazione al tracciamento su iPhone), <code>first_launch</code> (primo avvio dopo l’installazione), <code>renderer</code>, <code>renderer_reason</code> e <code>renderer_boot_failed</code> (quale sistema di rendering grafico usa il gioco, perché è stato scelto e se il suo avvio non è riuscito), e per quanto tempo singole fasi dell’avvio, come il modulo di consenso, hanno trattenuto la schermata iniziale.</li>
<li><code>perf_session</code> — velocità di caricamento: <code>ready_ms</code> (fino al primo fotogramma del gioco), <code>cold_ms</code> (finché la schermata iniziale non svanisce e puoi giocare), <code>load_n</code>, <code>load_max_ms</code> e <code>load_med_ms</code> (numero di caricamenti dei livelli, il caricamento più lungo e quello mediano), <code>hitch_ms</code> e <code>hitch_n</code> (il fotogramma più lungo e il numero di fotogrammi molto lunghi), <code>dur_s</code> (per quanti secondi il gioco è stato attivo), <code>held</code> (se una finestra, come il modulo di consenso, ha trattenuto l’avvio), <code>first</code> (primo avvio), <code>model</code> (modello del telefono), <code>gpu</code> (chip grafico), <code>api</code> (API grafica), <code>reason</code> (perché il rapporto è stato inviato) e <code>pm_v</code> (versione del formato del rapporto). I tempi sono arrotondati per difetto a soglie fisse, quindi sono approssimativi; −1 significa che quella fase non è stata raggiunta.</li>
<li><code>startup_revealed</code> — la schermata iniziale è svanita e il gioco è nelle tue mani: <code>cold_ms</code> e <code>ready_ms</code> (tempo dall’avvio del motore del gioco finché la schermata iniziale non svanisce e finché il gioco non è pronto), <code>held_consent_ms</code>, <code>held_att_ms</code> e <code>progrev_ms</code> (per quanto tempo il modulo di consenso, la richiesta di autorizzazione al tracciamento e la preparazione della grafica hanno trattenuto la schermata iniziale; 0 significa che non l’hanno trattenuta), <code>first_launch</code> (primo avvio dopo l’installazione), <code>consent</code> (l’esito della fase del consenso), <code>att</code> (lo stato dell’autorizzazione al tracciamento su iPhone) e <code>gpu</code> (chip grafico). I tempi sono arrotondati per difetto alle stesse soglie fisse di <code>perf_session</code>, quindi sono approssimativi. Dalla versione 1.0.18 contiene anche <code>net</code> e <code>net_ms</code>: se il nostro sito ha risposto alla richiesta dell’ora inviata dal gioco (vedi la sezione 6) e in quanti millisecondi; gli stessi due valori vengono aggiunti anche all’evento che segnala che un video con premio non si è caricato. Riguardano solo quella richiesta, non dicono nulla su di te, e ci aiutano a distinguere un telefono senza connessione a internet da un annuncio semplicemente non disponibile.</li>
<li><code>boot_stuck</code> — la schermata iniziale si è bloccata: <code>gates</code> (quali fasi dell’avvio, come il modulo di consenso, non si sono concluse).</li>
<li><code>remote_config_fetch_failed</code> — non è stato possibile scaricare le impostazioni del gioco da Remote Config: <code>code</code> e <code>reason</code> (l’errore) e <code>since_start_ms</code> (millisecondi dall’avvio).</li>
</ul>
<p>Google tratta questi dati per nostro conto. I dati di analisi e le segnalazioni degli arresti anomali sono conservati solo per il tempo necessario a capire come si gioca e a correggere gli errori, e poi vengono eliminati automaticamente, ai sensi dell’art. 5, par. 1, lett. e, GDPR. Vedi <a href="https://firebase.google.com/support/privacy" rel="noopener">Privacy e sicurezza in Firebase</a>.</p>
<h2 id="purchases">5. L’acquisto «Versione completa senza annunci»</h2>
<p>Koselig offre un solo acquisto in-app facoltativo, <strong>«Versione completa senza annunci»</strong> (prodotto <code>koselig.no_ads</code>; dalla versione 1.0.20 si chiama «Edizione da Collezione»; nelle versioni precedenti del gioco, «Senza annunci»). Apre subito tutti i livelli e il finale, e permette ad aiuti, controllo <em>Bloccato?</em> e regalo del giorno di funzionare senza video. È gestito interamente da <strong>Apple App Store</strong> o <strong>Google Play</strong>. Non riceviamo il tuo nome, la tua carta né i tuoi dati di pagamento. L’app riceve dallo store soltanto la conferma che possiedi l’acquisto e salva questa informazione sul tuo dispositivo. Dalla versione 1.0.20 un’indicazione che possiedi l’acquisto viene salvata anche insieme ai tuoi progressi di gioco, quindi fa parte della tua copia in iCloud o Google Play Games, se ne usi una (sezione 1). Se usi <em>Amici</em>, anche i tuoi amici vedono che hai l’acquisto: il tuo eroe indossa l’abito «Lucciola» (sezione 12). Consulta l’<a href="https://www.apple.com/legal/privacy/" rel="noopener">Informativa sulla privacy di Apple</a> e le <a href="https://policies.google.com/privacy" rel="noopener">Norme sulla privacy di Google</a>.</p>

<h2 id="no">6. Cosa non facciamo</h2>
<ul>
<li>Nessun account Koselig, nessun accesso presso di noi; l’unica funzione social è <em>Amici</em> (sezione 12), senza account, chat o classifiche pubbliche; Google Play Games su Android serve solo per i salvataggi nel cloud, e su iPhone i salvataggi nel cloud passano da iCloud, senza Game Center.</li>
<li>Nessun tracciamento da parte nostra nelle app o nei siti di altre aziende.</li>
<li>Nessun accesso a contatti, foto, fotocamera, microfono o posizione precisa.</li>
<li>Non vendiamo dati personali e non li usiamo per scopi diversi da quelli descritti qui.</li>
</ul>
<p>L’app usa l’accesso a internet per gli annunci, le statistiche e le segnalazioni degli arresti anomali, l’acquisto, i salvataggi nel cloud (iCloud su iPhone, Google Play Games su Android) e, se la attivi, la funzione <em>Amici</em> (vedi la sezione 12). Su Android dichiara solo queste autorizzazioni: internet e stato della rete; vibrazione per il feedback aptico; acquisti Google Play e verifica della licenza; l’ID pubblicità (di Google e di Privacy Sandbox); le notifiche e la nuova programmazione di un promemoria già previsto dopo il riavvio del telefono. Il resto sono autorizzazioni tecniche degli SDK: attività in background (WorkManager: mantenere attivo il dispositivo e servizio in primo piano), stato di base del telefono e fonte di installazione per Google Play e la pubblicità.</p>
<p><strong>Promemoria.</strong> Se accetti, Koselig ti mostra un promemoria alle 18:00 secondo l’ora del tuo telefono: che sulla mappa ti aspetta un nuovo livello, che ti aspetta il regalo del giorno o, dopo aver completato tutti i 24 livelli, che ti aspetta un nuovo livello del giorno. Prima il gioco te lo chiede in una sua finestra e solo dopo chiede al telefono il permesso di mostrare notifiche; se rispondi di no, non lo chiede più. Puoi disattivare i promemoria in qualsiasi momento nel gioco (<em>Impostazioni → Promemoria</em>) o nelle impostazioni del telefono. Il promemoria lo programma il gioco stesso sul tuo telefono: dai nostri server o da Firebase non arriva nulla, non viene creato alcun token push e la tua scelta resta salvata solo sul telefono.</p>
<p>Perché il nuovo livello del giorno e il regalo del giorno seguano il vero giorno di calendario, il gioco chiede l’ora attuale al nostro sito coffeebeansstudio.eu all’avvio e quando ci torni. Della risposta si usano solo la data e l’ora; la richiesta non contiene dati di gioco né identificativi. Come ogni visita a un sito web, mostra il tuo indirizzo IP ai fornitori del nostro sito (GitHub Pages e Cloudflare, vedi la sezione 11).</p>
<p><strong>Avvisi di nuova versione.</strong> Dalla versione 1.0.18 il gioco scarica anche il file <code>coffeebeansstudio.eu/koselig/anonsy.json</code> dal nostro sito all’avvio e quando ci torni, al massimo una volta all’ora. Il file dice al gioco se è uscita una nuova versione e cosa porta di nuovo; il gioco può allora mostrare una volta sulla mappa un banner con il pulsante <em>Aggiorna</em>, che apre la pagina del gioco nell’App Store o su Google Play, e, dopo l’aggiornamento, una volta la finestra «Novità». La richiesta non contiene dati di gioco né identificativi. Come ogni visita a un sito web, mostra il tuo indirizzo IP ai fornitori del nostro sito (GitHub Pages e Cloudflare, vedi la sezione 11).</p><p><strong>Notifica di nuova versione.</strong> Se hai consentito i promemoria, il telefono può controllare lo stesso file in background circa una volta al giorno, senza che il gioco sia aperto: su Android con WorkManager quando c’è una connessione di rete, su iPhone con Aggiorna app in background quando iOS lo consente. Se è uscita una nuova versione, ricevi una notifica, solo di giorno (dalle 10:00 alle 17:00 secondo l’ora del tuo telefono); quel giorno non ricevi il promemoria della sera. Inoltre, quando esci dal gioco, il gioco stesso può programmare questa notifica sul telefono per le 18:00 del giorno dopo, al posto del promemoria di quella sera. Ricevi al massimo una notifica per ogni nuova versione e al massimo una notifica di questo tipo al giorno. Il controllo non invia nulla oltre alla richiesta del file, e la notifica viene programmata sul telefono, non inviata dai nostri server. Per disattivarla usa <em>Impostazioni → Promemoria</em> nel gioco o le impostazioni delle notifiche del telefono (su Android puoi anche disattivare solo la categoria «Nuove versioni»); su iPhone puoi anche disattivare Aggiorna app in background per Koselig.</p><p><strong>Inclinare il telefono.</strong> Dalla versione 1.0.18 la mappa risponde quando inclini il telefono: gli abeti si spostano leggermente e danno un senso di profondità. Per questo, mentre la mappa è sullo schermo, il gioco usa il sensore di movimento del telefono (il sensore di gravità). I suoi valori si usano solo sul telefono per spostare l’immagine; non vengono salvati né inviati da nessuna parte, nemmeno ad Analytics.</p>
<p>Se il gioco ti chiede una valutazione, usa <strong>Google Play In-App Review</strong> o la finestra di valutazione di Apple <strong>StoreKit</strong>. La finestra è mostrata e gestita da Google o Apple; non sappiamo se e come hai valutato il gioco.</p>

<h2 id="children">7. Bambini</h2>
<p>Koselig è un rompicapo per un pubblico generale. Non è destinato ai minori di 16 anni (in Polonia è da 16 anni che si può dare da soli il consenso al trattamento dei propri dati) e non fa parte di una categoria per bambini. Gli annunci in Koselig non sono configurati come destinati ai bambini. Non raccogliamo consapevolmente informazioni personali da minori di 16 anni. Se ritieni che un bambino ci abbia fornito dati personali, contattaci e li elimineremo.</p>

<h2 id="legal">8. Basi giuridiche (GDPR)</h2>
<ul>
<li><strong>Consenso</strong> (art. 6, par. 1, lett. a, GDPR; per l’archiviazione di informazioni o l’accesso a informazioni sul tuo dispositivo, anche art. 5, par. 3, della direttiva ePrivacy) — pubblicità personalizzata e archiviazione di informazioni o accesso a informazioni sul tuo dispositivo, dove è richiesto il consenso; nel SEE, nel Regno Unito e in Svizzera anche statistiche di gioco (analisi), segnalazioni degli arresti anomali e impostazioni del gioco tramite Remote Config.</li>
<li><strong>Legittimo interesse</strong> (art. 6, par. 1, lett. f) — visualizzazione di annunci non personalizzati per finanziare lo sviluppo del gioco, misurazione degli annunci e prevenzione delle frodi.</li>
<li><strong>Legittimo interesse</strong> (art. 6, par. 1, lett. f) — fuori dal SEE, dal Regno Unito e dalla Svizzera, statistiche di gioco, segnalazioni degli arresti anomali e impostazioni del gioco tramite Remote Config per correggere e migliorare il gioco. Puoi opporti alle statistiche e alle segnalazioni degli arresti anomali in qualsiasi momento con l’interruttore <em>Statistiche</em>.</li>
<li><strong>Contratto</strong> (art. 6, par. 1, lett. b) — fornitura e ripristino dell’acquisto «Versione completa senza annunci».</li>
<li><strong>Contratto</strong> (art. 6, par. 1, lett. b) — la funzione <em>Amici</em>: il tuo profilo e ciò che mostri e invii agli amici. Senza questi dati non potremmo offrirti una funzione che attivi tu. Ciò che viene salvato a questo scopo sul telefono è strettamente necessario alla funzione, quindi non richiede il consenso (eccezione dell’art. 5, par. 3, della direttiva ePrivacy).</li>
<li><strong>Legittimo interesse</strong> (art. 6, par. 1, lett. f) — la sicurezza di <em>Amici</em>, la prevenzione degli abusi e la gestione delle segnalazioni sui nickname.</li>
</ul>
<p>Google agisce come titolare autonomo del trattamento per i dati che raccoglie tramite il suo SDK pubblicitario. Google tratta i dati di <em>Amici</em> per nostro conto, come responsabile del trattamento; ciò che mostri agli amici è conservato nell’UE, mentre i dati tecnici possono essere trattati da Google anche negli Stati Uniti. Google Play Games (Android) e iCloud (iPhone) sono servizi di Google e Apple; trattano il tuo profilo Play Games e i tuoi salvataggi secondo le proprie informative sulla privacy. Google e Apple possono trattare dati al di fuori dello Spazio economico europeo; questi trasferimenti si basano sul quadro UE-USA per la protezione dei dati (EU–US Data Privacy Framework) e sulle clausole contrattuali standard di Google e Apple.</p>

<h2 id="retention">9. Per quanto tempo vengono conservati i dati</h2>
<p>I dati sul tuo dispositivo restano lì finché non elimini l’app. La copia dei progressi in iCloud resta nel tuo iCloud. La copia in Google Play Games resta nel tuo account Google finché non la elimini. I dati di <em>Amici</em> vengono conservati sul server al massimo 30 giorni dopo l’ultima volta che hai aperto il gioco e poi eliminati. I dati tecnici necessari al funzionamento di <em>Amici</em> vengono conservati finché non usi <em>Elimina il mio profilo</em>. Il telefono conserva i dati di <em>Amici</em> finché non usi <em>Elimina il mio profilo</em> o non elimini l’app, e la copia nel cloud finché non usi <em>Elimina il mio profilo</em>. I dati di analisi e le segnalazioni degli arresti anomali sono conservati solo per il tempo necessario a capire come si gioca e a correggere gli errori, e poi vengono eliminati automaticamente, ai sensi dell’art. 5, par. 1, lett. e, GDPR. I dati pubblicitari raccolti da Google vengono conservati secondo le norme di Google. Se ci scrivi, conserviamo il tuo indirizzo email solo per il tempo necessario a risponderti e a risolvere la tua richiesta.</p>

<h2 id="rights">10. I tuoi diritti</h2>
<p>Hai il diritto di accesso, di rettifica e di cancellazione dei tuoi dati personali, di limitazione del trattamento, di opposizione al trattamento, alla portabilità dei dati e di revocare il consenso in qualsiasi momento. Questi diritti sono previsti dagli articoli da 15 a 21 del GDPR (il diritto alla cancellazione dei tuoi dati dall’<a href="https://eur-lex.europa.eu/legal-content/IT/TXT/?uri=CELEX:32016R0679" rel="noopener">articolo 17</a>), e il diritto di revocare il consenso dall’articolo 7, paragrafo 3, del GDPR. A parte i record cifrati di <em>Amici</em> (sezione 12), che non possiamo leggere, non conserviamo dati di gioco sui nostri server. Per eliminare i tuoi dati, segui i passaggi della <a href="{R}it/koselig/delete-data/">pagina sull’eliminazione dei dati</a> (nel gioco la apre <strong>Impostazioni → Elimina i miei dati</strong>): elimina l’app, elimina la copia nel tuo profilo Google Play Games e, su iPhone, interrompi la copia in iCloud nelle impostazioni di iOS. Se usi <em>Amici</em>, elimina quei dati con <em>Elimina il mio profilo</em> in <em>Amici</em>; <strong>Impostazioni → Elimina i miei dati</strong> te lo propone per primo. Non possiamo trovare i dati di <em>Amici</em> partendo dal tuo indirizzo email: non sono collegati né all’email, né all’ID Apple, né all’account Google (articolo 11 del GDPR). Inoltre vengono eliminati da soli al massimo 30 giorni dopo l’ultima volta che hai aperto il gioco (sezione 12). Nel gioco, <strong>Impostazioni → Azzera le mie statistiche</strong> cancella dal dispositivo le statistiche e le segnalazioni degli arresti anomali non ancora inviate; da lì in poi le nuove statistiche non sono più collegate alle precedenti. Le statistiche già inviate non sono collegate a te e vengono eliminate automaticamente come descritto nella sezione 9; puoi anche chiederci via email di eliminarle, ma poiché non sono collegate a te, di norma non possiamo capire quali dati siano tuoi (articolo 11 del GDPR). Le richieste sui dati pubblicitari si possono rivolgere a Google tramite i link qui sopra. Puoi sempre scriverci a <a href="mailto:{EMAIL}">{EMAIL}</a>; rispondiamo entro un mese. Hai anche il diritto di proporre reclamo a un’autorità di controllo — in Polonia il <a href="https://uodo.gov.pl/" rel="noopener">Presidente dell’Ufficio per la protezione dei dati personali (UODO)</a> — o all’autorità del tuo Paese.</p>

<h2 id="website">11. Questo sito</h2>
<p>coffeebeansstudio.eu è un sito statico. Non usa <strong>né cookie, né strumenti di analisi, né font o script di terze parti</strong>. È ospitato su <strong>GitHub Pages</strong> (GitHub, Inc.) e ti arriva tramite <strong>Cloudflare</strong>, che fornisce il servizio DNS del dominio e consegna le pagine. Questi fornitori possono trattare il tuo indirizzo IP e i dati tecnici delle richieste nei log dei server, per la sicurezza e per l’erogazione del sito. Consulta l’<a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement" rel="noopener">Informativa sulla privacy di GitHub</a> e l’<a href="https://www.cloudflare.com/privacypolicy/" rel="noopener">Informativa sulla privacy di Cloudflare</a>.</p>

<h2 id="friends">12. Amici</h2>
<p><strong>Che cos’è.</strong> Dalla versione 1.0.20 puoi aggiungere fino a 20 amici su invito e vedere fin dove sono arrivati. Non crei nessun account, e non ci sono chat, classifiche pubbliche né ricerche di sconosciuti. <em>Amici</em> resta spento finché non sei tu a creare un profilo: scegli un nickname e un eroe. Il nickname lo inventi tu: non serve inserire il tuo vero nome e non te lo chiediamo.</p>
<p><strong>Cosa vedono i tuoi amici.</strong> Il tuo nickname, il tuo eroe, quanti livelli hai completato e le tue stelle. Il tuo eroe è vestito come il tuo bambino e, se hai l’acquisto «Versione completa senza annunci», indossa l’abito «Lucciola». L’amico vede anche quali adesivi ti mancano ancora (per potertene regalare uno) e i regali, gli scherzi e gli adesivi che gli mandi. Nient’altro. Il nickname va da 1 a 16 caratteri; il gioco non accetta indirizzi email, link o numeri di telefono.</p>
<p><strong>Che cosa è conservato sul server.</strong> Ciò che vedono gli amici: il tuo nickname, il tuo eroe e i suoi abiti, i livelli completati e le stelle, se hai la versione completa, i tuoi adesivi, la data della tua ultima vittoria e i regali e gli scherzi che invii. Tutto questo è protetto dalla crittografia end-to-end e conservato nell’UE sui server di Google: possono leggerlo solo i tuoi amici, né noi né Google. Per far funzionare la funzione e tenerla sicura, Google tratta per nostro conto anche dati tecnici: il tuo indirizzo IP, identificatori tecnici e informazioni sull’app e sul dispositivo, anche negli Stati Uniti; su iPhone una parte di queste informazioni la riceve Apple. Non vengono usati per annunci o statistiche.</p>
<p><strong>Che cosa non ti chiediamo.</strong> Il tuo vero nome, l’email, il numero di telefono, l’indirizzo o la posizione.</p>
<p><strong>Inviti.</strong> Manda l’invito solo alla persona che vuoi invitare: chi lo riceve vede il tuo nickname, i tuoi livelli, le stelle e l’eroe, e può diventare tuo amico. Il gioco legge gli appunti solo quando tocchi tu il pulsante per incollare, e ne prende solo l’invito.</p>
<p><strong>Dove altro sono conservati i dati.</strong> Sul telefono e nella copia del gioco nel cloud (iCloud su iPhone, Google Play Games su Android) ci sono il tuo profilo, l’elenco degli amici, ciò che è arrivato da loro per ultimo, l’elenco dei bloccati e i regali, gli scherzi e gli adesivi, così gli amici tornano dopo una reinstallazione e su un nuovo telefono. Questa copia è conservata da Apple o Google nel tuo account; noi non la leggiamo. Se dai a un amico un’etichetta tua, la vedi solo tu.</p>
<p><strong>Tempi di conservazione.</strong> I dati di <em>Amici</em> vengono conservati sul server al massimo 30 giorni dopo l’ultima volta che hai aperto il gioco e poi eliminati. I dati tecnici necessari al funzionamento di <em>Amici</em> vengono conservati finché non usi <em>Elimina il mio profilo</em>. Se da un amico non arriva nulla per 30 giorni, sparisce dal tuo elenco; se torna, basta aggiungervi di nuovo. Se vuoi eliminare il gioco per sempre, tocca prima <em>Elimina il mio profilo</em> in <em>Amici</em>.</p>
<p><strong>Cosa puoi fare.</strong></p>
<ul>
<li><em>Elimina il mio profilo</em> (in <em>Amici</em>; anche <em>Impostazioni → Elimina i miei dati</em> te lo propone per primo): elimina i tuoi dati di <em>Amici</em> dal server, dal telefono e dalla copia nel cloud; i residui tecnici che non si possono più leggere vengono eliminati entro 30 giorni. Senza internet, l’eliminazione si completa la prossima volta che apri il gioco con la rete. Gli amici non ti vedranno più. I progressi e gli adesivi ricevuti restano.</li>
<li><em>Rimuovi dagli amici</em>: questa persona non riceve più tue novità. Gli altri amici restano.</li>
<li><em>Blocca</em>: regali, scherzi e adesivi tra voi sono disattivati da entrambe le parti; vedete ancora i progressi l’uno dell’altro. <em>Sblocca</em> si trova nello stesso posto.</li>
<li><em>Segnala il nickname</em>: apre un’email per noi con il nickname di quell’amico e i dati che ci servono per esaminare la segnalazione. Trattiamo quell’email come qualsiasi email che ci scrivi: vediamo il tuo indirizzo, ti rispondiamo e la eliminiamo su richiesta.</li>
<li><em>Cambia codice</em>: i vecchi inviti smettono subito di funzionare; gli amici restano.</li>
</ul>
<p>Tieni presente: ciò che il telefono di un amico ha già ricevuto resta lì finché non ti rimuove e, dalla versione 1.0.21, al massimo 30 giorni senza tue notizie. Non abbiamo accesso al telefono di nessuno.</p>
<p><strong>Paesi.</strong> <em>Amici</em> non è disponibile in alcuni Paesi: lì il pulsante non compare e il gioco non invia richieste. Il gioco si basa sul Paese del tuo account App Store o Google Play e, se non riesce a saperlo, sulla regione del telefono. L’indirizzo IP non viene usato per questo.</p>

<h2 id="changes">13. Modifiche</h2>
<p>Se l’app inizierà a fare qualcosa di nuovo con i dati — ad esempio una nuova rete pubblicitaria o strumenti di analisi — aggiorneremo questa pagina prima che la modifica arrivi nell’app e cambieremo la data qui sotto.</p>
""",
    # terms
    t_title="Termini di utilizzo — Coffee Beans Studio",
    t_desc="Termini brevi e onesti per Koselig e gli altri giochi di Coffee Beans Studio.",
    t_h1="Termini di utilizzo",
    t_sub="Koselig e gli altri giochi di Coffee Beans Studio",
    terms_html="""
<p class="note">La versione vincolante è quella <a href="{R}terms/">inglese</a>; questa è una traduzione per comodità.</p>
<p>Questi termini si applicano quando usi <strong>Koselig</strong> o un altro gioco di <strong>Coffee Beans Studio</strong> (Dzmitry Kurtsikau, Polonia). Giocando, li accetti. Sono brevi di proposito.</p>

<h2>1. Il gioco</h2>
<p>Ti concediamo un diritto personale, non esclusivo e non trasferibile di installare i nostri giochi e di giocarci su dispositivi di tua proprietà o sotto il tuo controllo, per uso personale e non commerciale. Ti chiediamo di non copiare, rivendere, sottoporre a reverse engineering né ridistribuire il gioco o la sua grafica, salvo nei casi consentiti dalla legge.</p>

<h2>2. Gli store</h2>
<p>Scarichi i nostri giochi da Apple App Store o da Google Play, e si applicano anche i loro termini. Per le app scaricate da App Store, oltre a questi termini si applica il <a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/" rel="noopener">Contratto di licenza standard per l’utente finale</a> di Apple. Apple e Google non sono responsabili del gioco né dell’assistenza.</p>

<h2>3. Pubblicità e acquisto «Versione completa senza annunci»</h2>
<p>Scaricare Koselig non costa nulla. Il gioco mostra un breve video con premio solo quando lo scegli tu: per un aiuto o il controllo <em>Bloccato?</em>, per saltare un livello, per il regalo del giorno o per aprire subito il livello successivo. Senza l’acquisto, dopo i primi livelli si apre un nuovo livello ogni giorno, oppure subito con un video. Gli annunci sono forniti da Google AdMob; non ne controlliamo il contenuto e non siamo responsabili dei prodotti di terzi che vi vengono pubblicizzati.</p>
<p>«Versione completa senza annunci» (dalla versione 1.0.20 «Edizione da Collezione», nelle versioni precedenti «Senza annunci») è un acquisto una tantum, non consumabile. Apre subito tutti i livelli e il finale, e permette ad aiuti, controllo <em>Bloccato?</em> e regalo del giorno di funzionare senza video; il numero di aiuti e controlli per livello resta lo stesso. Il prezzo viene indicato dallo store prima del pagamento. Pagamenti, rimborsi e annullamenti sono gestiti da Apple o da Google secondo le rispettive regole. L’acquisto è legato al tuo ID Apple o al tuo account Google e si può ripristinare dopo una reinstallazione (Impostazioni → <em>Ripristina</em>).</p>

<h2>4. I tuoi progressi</h2>
<p>I progressi sono salvati sul tuo dispositivo e, su iPhone, anche nel tuo iCloud personale; su Android anche in Google Play Games, se hai effettuato l’accesso. Se elimini l’app o perdi il dispositivo, non possiamo recuperarli; possono tornare da iCloud su iPhone o da Google Play Games su Android.</p>

<h2>5. Amici</h2>
<p><em>Amici</em> è facoltativo e non è disponibile in tutti i paesi. I tuoi amici vedono il tuo nickname, quindi scegline uno che non offenda e non minacci nessuno e con cui non ti fai passare per qualcun altro; il gioco non accetta link, indirizzi email o numeri lunghi nel nickname e filtra le parole offensive. Non usare nickname, regali o scherzi per bullizzare o molestare qualcuno. La scheda di ogni amico ha <em>Blocca</em> (niente più regali né scherzi tra voi), <em>Rimuovi dagli amici</em> e <em>Segnala il nickname</em>, che apre un’email per noi con la tua segnalazione su quel nickname. Possiamo modificare o disattivare <em>Amici</em>.</p>

<h2>6. Modifiche e disponibilità</h2>
<p>Possiamo aggiornare il gioco — aggiungere, modificare o rimuovere livelli e funzioni — e possiamo smettere di offrirlo. Cercheremo di mantenerlo funzionante, ma non possiamo promettere che sarà sempre disponibile o privo di bug.</p>

<h2>7. Responsabilità</h2>
<p>Il gioco è fornito «così com’è». Nei limiti consentiti dalla legge, non siamo responsabili di danni indiretti o della perdita di dati. Nulla in questi termini limita la responsabilità che per legge non può essere limitata, né i tuoi diritti di consumatore previsti dalle leggi del tuo Paese.</p>

<h2>8. Legge applicabile</h2>
<p>Questi termini sono regolati dalla legge polacca. Se sei un consumatore, conservi anche la tutela delle norme imperative del Paese in cui vivi.</p>

<h2>9. Contatti</h2>
<p>Domande o reclami: <a href="mailto:{EMAIL}">{EMAIL}</a>. Come trattiamo i dati è spiegato nell’<a href="{R}it/privacy/">Informativa sulla privacy</a>.</p>
""",
    # support
    s_title="Assistenza — Coffee Beans Studio",
    s_desc="Aiuto con Koselig: ripristinare l’acquisto «Versione completa senza annunci», ricominciare un livello, cambiare lingua, consenso agli annunci ed eliminazione dei dati.",
    s_h1="Assistenza",
    s_sub="Leggiamo ogni messaggio",
    s_mail_h="Scrivici",
    s_mail_p="Indicaci il modello del telefono, la versione del gioco e che cosa è successo. Uno screenshot aiuta molto.",
    s_faq_h="Domande",
    faq=[
        ('Come ripristino l’acquisto «Versione completa senza annunci»?', 'Tocca ☰ in alto a destra per aprire le Impostazioni, poi tocca <em>Ripristina</em> accanto a <em>Versione completa senza annunci</em> (dalla versione 1.0.20 <em>Edizione da Collezione</em>). Usa lo stesso ID Apple o account Google con cui l’hai acquistato. Il gioco verifica l’acquisto presso lo store a ogni avvio, quindi dopo una reinstallazione si ripristina anche da solo, appena lo store risponde.'),
        ('Come ricomincio un livello?', 'Apri Impostazioni e tocca <em>Ricomincia il livello</em>, poi <em>Sicuro? Tocca di nuovo</em> per confermare. Così il livello in corso riparte da zero. Per cancellare tutto — tutti i progressi e le impostazioni — elimina l’app.'),
        ('Come cambio lingua?', 'Impostazioni → <em>Lingua</em>. Le lingue di Koselig sono Italiano, English, Español, Deutsch, Français, Polski e Русский. <em>Di sistema</em> segue la lingua del telefono.'),
        ('Quando il gioco mostra annunci?', 'Solo quando scegli tu di guardare un breve video: per un aiuto o il controllo <em>Bloccato?</em>, per saltare un livello, per il regalo del giorno o per aprire subito il livello successivo. Niente banner e niente annunci pop-up. Con <em>Versione completa senza annunci</em> non c’è nessun video.'),
        ('Come cambio il consenso agli annunci?', 'In Impostazioni, tocca <em>Modifica</em> accanto a <em>Annunci e dati</em>: si riapre il modulo di consenso di Google. La voce compare nelle regioni in cui si applicano le regole sul consenso.'),
        ('Posso salvare una disposizione e tornarci più tardi?', 'Sì. In Impostazioni, <em>Salvataggi</em> ha tre slot: <em>Salva</em> memorizza la disposizione attuale, <em>Apri</em> la ricarica.'),
        ('Che cos’è il «Livello del giorno»?', 'Quando hai risolto tutti i 24 livelli del sentiero invernale, sulla mappa si illumina una casetta. Lì ogni giorno ti aspetta un nuovo livello sul grande vassoio 8×8. La difficoltà segue il modo in cui hai percorso il sentiero e non è mai più facile della sua fine. Se oggi non lo risolvi, domani ti aspetta lo stesso livello.'),
        ('Come ottengo il tavolo «Bosco»?', 'Apri il <em>Regalo del giorno</em> in tre giorni diversi, anche non di fila. Il terzo giorno nella scatola trovi il tavolo <em>Bosco</em>, e il tuo vassoio è già sopra. Con la <em>Versione completa senza annunci</em> il tavolo è subito tuo.'),
        ('Come disattivo la notifica di una nuova versione?', 'Arriva solo se hai permesso i promemoria. Per spegnerla, apri le Impostazioni del gioco (☰) e disattiva <em>Promemoria</em>: così si spengono anche gli altri promemoria del gioco. Oppure disattiva le notifiche di Koselig nelle impostazioni del telefono.'),
    ],
    s_del_h="Eliminare i tuoi dati",
    s_del_p="Koselig non ha account. I progressi sono salvati sul dispositivo e, su iPhone, anche nel tuo iCloud; su Android, in Google Play Games se hai effettuato l’accesso. Per cancellarli, elimina l’app e, su Android, anche i dati di Koselig nel tuo profilo Play Games; <em>Impostazioni → Elimina i miei dati</em> nel gioco apre la <a href=\"{R}it/koselig/delete-data/\">pagina sull’eliminazione dei dati</a> con tutti i passaggi, anche per iCloud. Le statistiche si disattivano con <em>Statistiche</em> nelle impostazioni. Accanto all’interruttore <em>Statistiche</em>, <em>Azzera le mie statistiche</em> cancella dal dispositivo le statistiche e le segnalazioni degli arresti anomali non ancora inviate; da lì in poi le nuove statistiche non sono più collegate alle precedenti. Le statistiche già inviate non sono collegate a te e vengono eliminate automaticamente allo scadere del <a href=\"{R}it/koselig/privacy/#retention\">periodo di conservazione</a>.",
    # delete data
    d_title="Elimina i tuoi dati — Koselig",
    d_desc="Come eliminare i dati del gioco Koselig: l’app sul telefono, le copie in iCloud e Google Play Games, le statistiche e le segnalazioni degli arresti anomali, i dati pubblicitari.",
    d_h1="Elimina i tuoi dati",
    d_sub="Koselig di Coffee Beans Studio",
    delete_html="""
<p><strong>Koselig</strong> non ha account, quindi non c’è nessun account da eliminare. Non conserviamo i tuoi progressi sui nostri server. Se usi <em>Amici</em>, il nostro server conserva i tuoi dati di <em>Amici</em> cifrati: più sotto trovi come eliminarli.</p>

<p>Nel gioco, <em>Impostazioni → Elimina i miei dati</em> apre questa pagina. Qui sotto trovi dove sono conservati i vari dati e come eliminarli.</p>

<h2>Dati sul tuo dispositivo</h2>
<p>Progressi, salvataggi, impostazioni, stato dell’acquisto «Versione completa senza annunci» e la tua scelta sul consenso pubblicitario sono salvati sul tuo telefono. <strong>Per eliminare tutto, elimina l’app</strong>:</p>
<ul>
<li><strong>iPhone:</strong> tieni premuta l’icona di Koselig → <em>Rimuovi app</em> → <em>Elimina app</em>.</li>
<li><strong>Android:</strong> tieni premuta l’icona di Koselig → <em>Informazioni app</em> → <em>Disinstalla</em> (oppure <em>Spazio di archiviazione → Cancella spazio di archiviazione</em> per tenere l’app ma cancellarne i dati).</li>
</ul>
<p>Eliminare l’app non annulla né rimuove l’acquisto «Versione completa senza annunci»: appartiene al tuo ID Apple o al tuo account Google e puoi ripristinarlo in seguito.</p>

<h2>Copia in iCloud (iPhone)</h2>
<p>Su iPhone progressi e salvataggi vengono anche copiati nel tuo iCloud personale. Questa copia è conservata da Apple con il tuo ID Apple; noi non la leggiamo e non possiamo eliminarla, ed eliminare l’app non la cancella. Per interrompere la copia, disattiva l’interruttore di Koselig in <em>Impostazioni → [il tuo nome] → iCloud → Mostra tutto</em>. Puoi gestire i dati del tuo ID Apple e chiederne la cancellazione ad Apple su <a href="https://privacy.apple.com/" rel="noopener">privacy.apple.com</a>.</p>
<p>Koselig non usa Game Center: per i salvataggi in iCloud basta il tuo ID Apple.</p>
<h2>Copia in Google Play Games (Android)</h2>
<p>Su Android, se hai effettuato l’accesso a Google Play Games, progressi e salvataggi vengono anche copiati nel tuo account Google. Questa copia è conservata da Google; noi non possiamo leggerla né eliminarla al posto tuo. Puoi:</p>
<ul>
<li>eliminare i dati di Koselig nel tuo profilo Play Games, dove si possono cancellare i dati di un singolo gioco: <a href="https://play.google.com/games/profile" rel="noopener">play.google.com/games/profile</a>;</li>
<li>gestire o eliminare i tuoi dati nel tuo <a href="https://myaccount.google.com" rel="noopener">Account Google</a>;</li>
<li>interrompere la copia: esci da Google Play Games sul telefono o non accedere; così i progressi restano solo sul telefono.</li>
</ul>
<p>Se il gioco è ancora installato e l’accesso è ancora attivo, i progressi verranno copiati di nuovo la prossima volta che giochi.</p>
<p>I salvataggi nel tuo account Google o Apple li gestisci tu tramite i servizi di Google e Apple; noi non vi abbiamo accesso.</p>
<p>Se Koselig è installato anche su un altro dispositivo con lo stesso ID Apple o account Google, quel dispositivo ricaricherà i suoi progressi nel cloud: elimina l’app anche lì oppure disattiva la copia su di esso.</p>
<h2>Amici</h2>
<p>Se usi <em>Amici</em>, elimina i suoi dati con <em>Elimina il mio profilo</em> in <em>Amici</em>. Se hai un profilo, anche <em>Impostazioni → Elimina i miei dati</em> te lo propone per primo e poi apre questa pagina. Vengono cancellati subito:</p>
<ul>
<li>i tuoi dati di <em>Amici</em> sul server;</li>
<li>i dati tecnici creati per <em>Amici</em>; i residui tecnici che non si possono più leggere vengono eliminati entro 30 giorni;</li>
<li>il profilo e l’elenco degli amici sul telefono;</li>
<li>gli amici nella copia nel cloud (iCloud o Google Play Games): lì viene scritto un contrassegno di eliminazione, così anche il tuo secondo dispositivo cancella gli amici.</li>
</ul>
<p>I progressi nel gioco restano, compresi gli adesivi ricevuti dagli amici e il registro di regali e scherzi (senza nickname). Se sei offline, l’eliminazione si completa al prossimo avvio del gioco con la connessione a internet. Gli amici non ti vedranno più.</p>
<p>Per rimuovere una sola persona, usa <em>Rimuovi dagli amici</em>: non riceverà più tue novità. Ciò che il suo telefono ha già ricevuto resta lì finché non ti rimuove e, dalla versione 1.0.21, al massimo 30 giorni senza tue notizie. Non abbiamo accesso al telefono di nessuno.</p>
<p><strong>Eliminare solo l’app non cancella subito i dati sul server.</strong> I dati di <em>Amici</em> vengono conservati sul server al massimo 30 giorni dopo l’ultima volta che hai aperto il gioco e poi eliminati. I dati tecnici necessari al funzionamento di <em>Amici</em> vengono conservati finché non usi <em>Elimina il mio profilo</em>. Perciò usa prima <em>Elimina il mio profilo</em> e poi elimina il gioco.</p>
<p>Non possiamo trovare i dati di <em>Amici</em> partendo dal tuo indirizzo email: non sono collegati né all’email, né all’ID Apple, né all’account Google (articolo 11 del GDPR). Perciò può cancellarli solo <em>Elimina il mio profilo</em> nel gioco. Se hai domande, scrivici a <a href="mailto:{EMAIL}">{EMAIL}</a>. Maggiori dettagli nella sezione 12 dell’<a href="{R}it/koselig/privacy/#friends">informativa sulla privacy</a>.</p>
<h2>Analisi e segnalazioni degli arresti anomali</h2>
<p>Le statistiche e le segnalazioni degli arresti anomali (Google Firebase) non sono collegate al tuo nome o alla tua email. Per interromperne la raccolta, disattiva <em>Statistiche</em> nelle <em>Impostazioni</em> del gioco (oppure rifiuta nella finestra del consenso, dove viene mostrata). Accanto all’interruttore <em>Statistiche</em>, <em>Azzera le mie statistiche</em> cancella dal dispositivo le statistiche e le segnalazioni degli arresti anomali non ancora inviate; da lì in poi le nuove statistiche non sono più collegate alle precedenti. Le statistiche già inviate non sono collegate a te e vengono eliminate automaticamente allo scadere del periodo di conservazione descritto nella sezione 9 della nostra <a href="{R}it/koselig/privacy/#retention">informativa sulla privacy</a>.</p>
<p>Puoi anche scrivere a <a href="mailto:{EMAIL}?subject=Delete%20my%20data">{EMAIL}</a>: ti risponderemo entro un mese. Poiché le statistiche non sono collegate a te, di norma non possiamo capire quali dati siano tuoi (articolo 11 del GDPR). In quel caso te lo diremo, e i dati verranno comunque eliminati automaticamente.</p>
<h2>Dati pubblicitari</h2>
<p>Gli annunci in Koselig sono forniti da Google AdMob. I dati raccolti da Google sono sotto il controllo di Google. Puoi:</p>
<ul>
<li>reimpostare o eliminare l’ID pubblicità di Android: <em>Impostazioni → Google → Annunci</em>;</li>
<li>cambiare il consenso nel gioco: <em>Impostazioni → Annunci e dati</em>;</li>
<li>gestire o eliminare i dati nel tuo account Google: <a href="https://myadcenter.google.com/" rel="noopener">Il mio Centro annunci</a> e <a href="https://myaccount.google.com/data-and-privacy" rel="noopener">Dati e privacy di Google</a>;</li>
<li>leggere come Google usa i dati delle app: <a href="https://policies.google.com/technologies/partner-sites" rel="noopener">policies.google.com</a>.</li>
</ul>

<h2>Email che ci hai inviato</h2>
<p>Se ci hai scritto e vuoi che i tuoi messaggi vengano eliminati, invia una richiesta a <a href="mailto:{EMAIL}?subject=Delete%20my%20data">{EMAIL}</a> dallo stesso indirizzo. Li elimineremo entro 30 giorni e te lo confermeremo.</p>
<p>Maggiori dettagli: <a href="{R}it/koselig/privacy/">Informativa sulla privacy</a>.</p>
""",
    nf_title="Pagina non trovata — Coffee Beans Studio",
    nf_h1="Questa pagina si è spenta come una candela",
    nf_p="Forse l’indirizzo è sbagliato, o la pagina è stata spostata.",
    nf_cta="Torna allo studio",
)

# ─────────────────────────────── BUGS: Arcade Salon (только английский) ───────────────────────────────
# Вторая игра студии — com.dikur.bugs. Страницы /bugs/privacy/ и /bugs/support/ (их адреса стоят в App Store Connect).
# Политика (02.12.2026, слова владельца: «не хватает того, что требует ст. 13 GDPR… Сделай для bugs») — по образцу политики Koselig
# (основания по целям, сроки хранения, право на жалобу в надзорный орган, почтовый адрес контролёра ADDRESS). Исходный черновик владельца —
# ~/invaders/docs/выпуск/privacy-en.md (01.12.2026). Факты сверены со сборкой BUGS-12 (1.0.8) 23.12.2026: в бинаре есть Firebase Analytics,
# Crashlytics и Remote Config (последний игрой не зовётся); сбор выключен в Info.plist и включается ads_manager.gd:_apply_privacy_consent() по целям TCF
# (privacy_consent.gd: аналитика 1,7,8,9,10 · сбои 1,10). Прежняя политика от 02.12 писала «Firebase нет» — это устарело, исправлено 23.12;
# scripts/store.gd — сохранение user://bugs.json и локальный журнал user://telemetry.jsonl (≤64 КБ, никуда не уходит);
# scripts/ads_manager.gd — UMP → ATT → запуск SDK, initialize(child=false, рейтинг «T» на iOS); scripts/main.gd — кнопка PRIV только при
# is_privacy_options_required().
# Жалоба — одной фразой, без названия органа, адреса и ссылок (владелец 02.12.2026: «Просто сообщи что он может пожаловаться в надзорный орган, зачем контакты?»).
# Интерфейс игры английский, поэтому страницы только на английском: переключателя языков на них нет.
BUGS_DATE_ISO = "2026-12-23"
BUGS = dict(
    date="23 December 2026",
    b_name="BUGS: Arcade Salon",
    b_nav_privacy="Privacy", b_nav_support="Support",
    bp_title="Privacy Policy — BUGS: Arcade Salon",
    bp_desc="How BUGS: Arcade Salon handles your data: progress stays on your device, ads by Google AdMob, game statistics and crash reports by Google Firebase after the consent step, no accounts, no servers of our own. Legal bases, retention and your rights under the GDPR.",
    bp_h1="Privacy Policy",
    bp_sub="BUGS: Arcade Salon · <code>com.dikur.bugs</code>",
    bprivacy_html="""
<p>This policy explains what happens to your data when you play <strong>BUGS: Arcade Salon</strong> on iPhone or iPad. We wrote it to match what the app actually does.</p>

<h2 id="who">Who we are</h2>
<p>BUGS (<code>com.dikur.bugs</code>) is published by <strong>Coffee Beans Studio</strong>. The controller of your personal data under the GDPR is <strong>Dzmitry Kurtsikau</strong>, a private individual based in Poland (“we”, “us”). Postal address: {ADDRESS}. For any question about privacy, write to <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>

<h2 id="short">In short</h2>
<ul>
<li>There are <strong>no accounts</strong> and no sign-in. We never ask for your name, email or phone number.</li>
<li>Your progress and settings are <strong>stored only on your device</strong>. We have no servers of our own for the game and do not receive this file.</li>
<li>The game shows ads from <strong>Google AdMob</strong>: an optional rewarded video lets you retry a wave, and interstitial ads may appear between waves. Google processes device data and identifiers for this.</li>
<li>Where the law requires it (for example in the EEA, the UK and Switzerland), you are asked for <strong>consent</strong> through Google’s consent form before ads are requested. On iPhone and iPad, Apple’s <strong>tracking prompt (ATT)</strong> asks before the advertising identifier can be used.</li>
<li>To fix and balance the game we use <strong>Google Firebase</strong>: game statistics and crash reports. Where consent is required, they are on <strong>only if you agree</strong> (section 4).</li>
<li>BUGS has no in-app purchases. We do not sell personal data.</li>
</ul>

<h2 id="device">1. Data stored on your device</h2>
<p>BUGS saves the following in a file on your iPhone or iPad (<code>user://bugs.json</code>) so you can continue where you left off:</p>
<ul>
<li>game progress for both modes: high scores, gold earned in battle, unlocked Salon Floors, ship upgrades, Codex discoveries, experience points and rank, medals, and the date and number of daily gifts opened;</li>
<li>settings: sound, music, haptics, screen palette and scanlines.</li>
</ul>
<p>Next to it, the game keeps a small log of game events (for example a wave cleared, an upgrade bought with gold, an ad shown) in <code>user://telemetry.jsonl</code>, limited to 64 KB. This file is never sent to us or to anyone else; the statistics described in section 4 are separate from it.</p>
<p>Your consent choice is stored on the device by Google’s consent SDK. All of this stays on your device and is deleted when you delete the app. Like other app data, it may be included in your own device backup (iCloud Backup or a computer), which we cannot access.</p>

<h2 id="ads">2. Advertising: Google AdMob</h2>
<p>BUGS uses the <strong>Google Mobile Ads SDK</strong> (Google AdMob) to show rewarded videos and interstitial ads. The SDK starts only after the consent step at launch (section 3). To have an ad ready, the app may load one in the background, so Google may receive data from your device <strong>even if you never see an ad</strong>.</p>
<p>Data that Google may collect and process through the SDK includes:</p>
<ul>
<li>device identifiers: the identifier for vendors (IDFV) and, only if you allow tracking, Apple’s advertising identifier (IDFA);</li>
<li>your <strong>IP address</strong>, which can be used to estimate an approximate location (country or city);</li>
<li>device and app information: model, operating system and version, language, screen size, app version;</li>
<li>interactions with ads: which ads were loaded, shown, watched to the end or tapped;</li>
<li>diagnostic data about the ads SDK: performance and crash information needed to deliver ads and keep them working.</li>
</ul>
<p>Google uses this data to deliver and measure ads, to limit how often you see the same ad, to prevent fraud and abuse and — <strong>only with your consent where consent is required</strong> — to personalise ads. Without consent, Google may still show non-personalised or limited ads, which still use some device data for frequency capping, measurement and fraud prevention. Ad requests are not marked as directed at children, and ad content is limited to Google’s “T” (teen) rating.</p>
<p>Learn more from Google:</p>
<ul>
<li><a href="https://policies.google.com/technologies/partner-sites" rel="noopener">How Google uses information from sites or apps that use its services</a></li>
<li><a href="https://policies.google.com/privacy" rel="noopener">Google Privacy Policy</a></li>
<li><a href="https://www.google.com/about/company/user-consent-policy/" rel="noopener">Google EU User Consent Policy</a></li>
<li><a href="https://myadcenter.google.com/" rel="noopener">My Ad Center — manage ad personalisation in your Google account</a></li>
</ul>

<h2 id="consent">3. Your consent and how to change it</h2>
<p>In regions where consent is required (for example the EEA, the UK and Switzerland), BUGS shows Google’s consent form (User Messaging Platform, IAB TCF v2) before ads are requested. You can accept, refuse or choose purposes.</p>
<p>You can change or withdraw your choice at any time with the <strong><code>PRIV</code> button</strong> in the settings row of the title screen: it opens Google’s consent form again. The same choice also controls game statistics and crash reports (section 4). The <code>PRIV</code> button appears only where a consent choice is required. Deleting and reinstalling the app also resets your choice.</p>
<p><strong>App Tracking Transparency.</strong> On iPhone and iPad, BUGS asks once, through Apple’s system prompt, for permission to track before ads are loaded. If you allow it, Google may use the IDFA to personalise and measure ads. If you refuse, the IDFA is not available to the app or to Google, and the game works the same. You can change this at any time in <em>Settings › Privacy &amp; Security › Tracking</em>, and limit Apple’s own ads in <em>Settings › Privacy &amp; Security › Apple Advertising</em>.</p>

<h2 id="diagnostics">4. Game statistics and crash reports: Google Firebase</h2>
<p>BUGS uses <strong>Google Analytics for Firebase</strong> and <strong>Firebase Crashlytics</strong> (Google). We use them to see where the game is too hard or too easy, whether the daily gift and the ads work, and to find and fix crashes.</p>
<p><strong>When they are on.</strong> Both are switched off when the app is installed and stay off until the consent step at the first launch is over; later launches use the choice you already made. Where Google’s consent form applies (the EEA, the UK and Switzerland), statistics are turned on only if you agree to IAB TCF purposes 1, 7, 8, 9 and 10 (storing information on your device, measuring ads and content, understanding audiences, improving services), and crash reports only if you agree to purposes 1 and 10. If you refuse, or if the consent step cannot be completed, they stay off and the game works the same. If you withdraw your choice with the <code>PRIV</code> button, they are switched off again. In other regions they are turned on after the consent step on the basis of our legitimate interest (section 7); the game has no separate switch for them there.</p>
<p><strong>What Analytics receives:</strong></p>
<ul>
<li>an app-instance identifier generated by Firebase, not linked to your name or email;</li>
<li>events about the game: a wave started, cleared or left (mode, wave number, time played, score or gold earned); the daily gift shown, opened or skipped, its odds viewed, and the prize; the coin run finished and the gold collected; a new rank and your experience points; a medal earned;</li>
<li>events about ads: an ad shown (where and on which wave), a reward given, an ad that failed to load, expired or got stuck and the error code, how the consent step ended, your tracking-permission status, and the revenue AdMob reports for the ad;</li>
<li>the app version and the number of the play session;</li>
<li>data the Firebase SDK adds by itself: first launch, session start, time in the game, app update, device model, operating system, language and approximate location (country or city).</li>
</ul>
<p>Analytics in BUGS does <strong>not</strong> collect the advertising identifier (IDFA) or the identifier for vendors (IDFV): both are turned off for it. The ads SDK may still use them as described in sections 2 and 3.</p>
<p><strong>What Crashlytics receives</strong> after a crash: the technical state of the app, the stack trace, the device model, the operating system version and a Crashlytics installation identifier.</p>
<p>The app also contains the <strong>Firebase Remote Config</strong> component, but the game does not use it: it does not download settings with it. Firebase components use a Firebase installation identifier to tell one installation of the app from another.</p>
<p>Google processes this data on our behalf. See <a href="https://firebase.google.com/support/privacy" rel="noopener">Privacy and security in Firebase</a>.</p>

<h2 id="no">5. What we do not do</h2>
<ul>
<li>No accounts, no sign-in, no social features, no in-app purchases.</li>
<li>No tracking by us across other companies’ apps or websites.</li>
<li>No access to your contacts, photos, camera, microphone or precise location.</li>
<li>No notifications.</li>
<li>We do not sell personal data and we do not use it for anything except what is described here.</li>
</ul>
<p>The game works offline; it uses the internet only for ads, the consent form and, when they are on, game statistics and crash reports.</p>

<h2 id="children">6. Children</h2>
<p>BUGS is a general-audience arcade game. It is not intended for children under 16 — in Poland, 16 is the age from which you can consent to the processing of your data yourself — and it is not part of a children’s category. Ads in BUGS are not configured as child-directed. We do not knowingly collect personal information from children under 16. If you believe a child has provided us with personal data, contact us and we will delete it.</p>

<h2 id="legal">7. Legal bases (GDPR)</h2>
<ul>
<li><strong>Consent</strong> (Art. 6(1)(a) GDPR; for storing or accessing information on your device, also Art. 5(3) of the ePrivacy Directive) — personalised advertising and storing or accessing information on your device where consent is required; in the EEA, the UK and Switzerland, also game statistics and crash reports. On iPhone and iPad, use of the IDFA also requires your permission in Apple’s tracking prompt.</li>
<li><strong>Legitimate interests</strong> (Art. 6(1)(f)) — showing non-personalised or limited ads to fund the game, ad measurement, frequency capping, fraud prevention and the diagnostic data the ads SDK needs to work. You can object at any time (section 9).</li>
<li><strong>Legitimate interests</strong> (Art. 6(1)(f)) — outside the EEA, the UK and Switzerland, game statistics and crash reports to fix and improve the game.</li>
<li><strong>Contract</strong> (Art. 6(1)(b)) — keeping your progress and settings on your device so that the game works as you expect. This storage is strictly necessary for the game you asked for; the data stays on your device, and we do not receive it.</li>
<li><strong>Legitimate interests</strong> (Art. 6(1)(f)) — answering your emails and solving your requests.</li>
</ul>
<p>Google acts as an independent controller for the data it collects through its ads SDK, and as our processor for Firebase statistics and crash reports. Google may process data outside the European Economic Area; these transfers rely on the EU–US Data Privacy Framework and on Google’s standard contractual clauses.</p>

<h2 id="retention">8. How long data is kept</h2>
<ul>
<li>Data on your device (progress, settings, the event log and your consent choice) stays there until you delete the app or change your choice.</li>
<li>Data collected by Google for ads is kept according to <a href="https://policies.google.com/technologies/retention" rel="noopener">Google’s retention policy</a>.</li>
<li>Statistics about an individual installation are deleted automatically no later than 14 months after it was last used, and crash reports after 90 days. Totals that do not relate to any one player may be kept longer.</li>
<li>If you write to us, we keep your email only as long as needed to answer and solve your request, and then delete it; you can ask us to delete it earlier.</li>
</ul>
<p>We keep no other data about you.</p>

<h2 id="rights">9. Your rights</h2>
<p>Under the GDPR you have the right to:</p>
<ul>
<li><strong>access</strong> your personal data and get a copy of it (Art. 15);</li>
<li>have inaccurate data <strong>corrected</strong> (Art. 16);</li>
<li>have your data <strong>erased</strong> (Art. 17);</li>
<li><strong>restrict</strong> processing (Art. 18);</li>
<li><strong>data portability</strong> — receive data you gave us in a machine-readable format (Art. 20);</li>
<li><strong>object</strong> to processing based on legitimate interests (Art. 21);</li>
<li><strong>withdraw your consent</strong> at any time, without affecting processing before the withdrawal (Art. 7(3)) — with the <code>PRIV</code> button or in iOS tracking settings (section 3).</li>
</ul>
<p>We have no game servers of our own. To delete everything the game stores on your device, delete the app; this also stops statistics and crash reports. Because BUGS has no accounts, we usually cannot tell which statistics, crash reports or advertising data belong to you (Article 11 GDPR), and those already sent are deleted automatically as described in section 8; requests about advertising data can be made to Google through the links in section 2. You can always write to us at <a href="mailto:{EMAIL}">{EMAIL}</a>; we answer within one month.</p>
<p>You also have the right to lodge a complaint with a data protection supervisory authority.</p>

<h2 id="website">10. This website</h2>
<p>coffeebeansstudio.eu is a static website with no cookies, no analytics and no third-party fonts or scripts. How its hosting (GitHub Pages) and domain name service (Cloudflare) handle server logs is described in section 11 of the <a href="{R}koselig/privacy/#website">studio’s privacy policy</a>.</p>

<h2 id="changes">11. Changes</h2>
<p>If the app starts doing something new with data — for example a new ad network — we will update this page before the change reaches the app, and change the date below.</p>
<p><strong>23 December 2026 — correction.</strong> The previous version of this page said that BUGS includes no analytics or crash reporting. That was out of date: the app already included Google Firebase. Section 4 now describes it.</p>
""",
    bs_title="Support — BUGS: Arcade Salon",
    bs_desc="Help with BUGS: Arcade Salon: ad consent, deleting your data, reporting a bug. No account, no purchases, works offline.",
    bs_h1="Support",
    bs_sub="BUGS: Arcade Salon · we read every letter",
    bs_mail_h="Write to us",
    bs_mail_p="Found a bug? Tell us your device model, your iOS version and what happened. A screenshot or a short screen recording helps a lot.",
    bs_facts_h="The short version",
    bs_facts=[
        "No account and no sign-in. The game works offline.",
        "No in-app purchases.",
        "Ads by Google AdMob: an optional rewarded video lets you retry a wave, and interstitial ads may appear between waves.",
        "In the EEA, the UK and Switzerland the game asks for your ad consent first (Google’s consent form). On iPhone and iPad, Apple’s tracking prompt (ATT) asks before the advertising identifier is used.",
        "Your progress is stored only on your device (<code>user://bugs.json</code>). Deleting the app removes it.",
        "The game is in English.",
    ],
    bs_faq_h="Questions",
    bfaq=[
        ("How do I change my ad consent?",
         "On the title screen, tap <code>PRIV</code> in the settings row. It opens Google’s consent form again, where you can change or withdraw your choice. <code>PRIV</code> appears where a consent choice is required (the EEA, the UK and Switzerland). On iPhone and iPad you can also turn tracking off in <em>Settings › Privacy &amp; Security › Tracking</em>."),
        ("How do I delete my data?",
         "Delete the app. BUGS has no account and no servers of our own: your scores, ranks, Codex and settings live only in the game’s file on your device, and deleting the app removes them. Data that Google AdMob processes for ads is covered by Google’s policies. Game statistics and crash reports (Google Firebase) are not linked to your name and are deleted automatically; the <a href=\"{R}bugs/privacy/#diagnostics\">privacy policy</a> says when they are on. Where <code>PRIV</code> is shown, you can withdraw your consent with it at any time. If you have written to us, ask and we will delete our email correspondence."),
        ("How do I report a bug?",
         "Email us and include your device model (for example, iPhone 15), your iOS version (<em>Settings › General › About</em>) and what happened just before the problem. A screenshot or a screen recording helps a lot."),
        ("Do I need an account or an internet connection?",
         "No. There is no sign-in, and the game works offline. The internet is used only for ads, the consent form and, when they are on, game statistics and crash reports."),
        ("Are there in-app purchases?",
         "No. BUGS has no in-app purchases."),
    ],
    # ── страница игры /bugs/ (макет Nano Banana «C», 02.12.2026: art/sait_bugs/maket/bugs_maket_c.png в репозитории lotok) ──
    # Факты — из карточки App Store (~/invaders/docs/выпуск/asc_listing_7lang.json, en-US) и сборки (поддержка выше).
    b_nav_game="BUGS",
    b_title="BUGS: Arcade Salon — a retro CRT space shooter",
    b_desc="Two space shooters in one glowing CRT terminal: 300 waves, 100 multi-part bosses, the Ship Atelier and four phosphor palettes. Works offline, no account, no purchases.",
    b_kicker="A game by Coffee Beans Studio",
    b_h1="BUGS", b_h1_sub="Arcade Salon",
    b_lead="Two space shooters in one glowing CRT terminal. Every alien swarm and every boss is drawn in living ASCII characters.",
    b_soon="iPhone and iPad · in English",
    b_modes_h="Two shooters, one salon",
    b_modes=[
        ("bmode_classic", "Classic", "Hold the line against twelve alien formations, swooping wasps, scout UFOs and crumbling bunkers.",
         "Classic mode: rows of ASCII aliens under a UFO"),
        ("bmode_arena", "360° Arena", "Fly freely across the whole grid, flank the shield wardens from behind, clear the mines and break the turret nodes before the sector overloads.",
         "360° Arena: a turret node destroyed, the message NODE DOWN"),
    ],
    b_shots_h="Screenshots",
    b_shot_alts=[
        "Two space shooters in one: Classic waves and the 360° Arena",
        "100 multi-part bosses: shoot off the wing lasers or drill into the core",
        "360° tactical dogfight: flank the shields and breach the turrets",
        "Ship Atelier: five calibers, hull, drones and rockets",
        "300 waves on 10 Salon Floors: complete the 100-boss Codex",
        "Pure CRT phosphor and chiptune: four glow palettes",
    ],
    b_codex_h="The Codex",
    b_codex_p="Every third wave brings a unique flagship. A boss is a structure, not a health bar: shoot off its wing pylons to cut the lasers and missile racks — or drill a tunnel through the armour straight into the glowing <code>@</code> core.",
    b_codex_note="100 multi-part bosses · 300 waves · 10 Salon Floors",
    b_bosses=["#001 Hive Mother", "#002 Spider Queen", "#003 Mainframe", "#004 Gilded Mantis", "#005 Vesper Manta", "#010 Sovereign Khepri"],
    b_feat_h="What is inside",
    b_feats=[
        ("[@]", "Ship Atelier", "Five main calibers — Rapier, Lance, Flak, Helix and Seeker — plus wing pods, drones, shield plates and a magnet coil, paid for with gold from battle."),
        ("&gt;&gt;", "Double-tap specials", "Homing rockets, a time-slowing Chrono Dome and a Gravity Vortex — and Overdrive capsules to catch mid-fight."),
        ("::", "Four CRT palettes", "Ivory Atrium, Vintage Amber, Matrix Jade and Ice Vector."),
        ("~~", "Chiptune", "A synthesized soundtrack and a distinct sound for every caliber. Respects Silent Mode."),
        ("(o)", "One thumb", "Drag to move, the ship fires on its own, double-tap for a rocket. Smooth 60 FPS."),
        ("--", "Offline, no account", "No sign-in and nothing to buy. Your progress stays on your device."),
    ],
    b_ads_h="Fair about ads",
    b_ads_p="BUGS is free, with ads by Google AdMob: an optional rewarded video lets you retry a wave, and interstitial ads may appear between waves. There are no in-app purchases. In the EEA, the UK and Switzerland the game asks for your ad consent first, and <code>PRIV</code> on the title screen changes it at any time.",
    b_platforms="iPhone and iPad · English",
    b_links_h="Good to know",
    bs_priv_h="Privacy",
    bs_priv_p="What the game does with data — progress, ads, consent and your rights — is described in the <a href=\"{R}bugs/privacy/\">BUGS privacy policy</a>.",
)


# ── «Реклама в Koselig» (koselig/ads/; тикет игры #86, Apple App Review 2.5.18; решение владельца 12.12) ──
# Страницу открывает ссылка меню игры «Пожаловаться на рекламу» (igra.gd url_zhaloby) с ?v=<версия>&p=<ios|android> —
# site.js показывает строку a_ver и дописывает её в письмо; других параметров страница не берёт. Тексты — слепой редактор
# 12.12 на 7 языков (термины игры сверены с tools/teksty_gen.py: подсказка/Tipp/aiuto, «Geschenk des Tages», «Werbefrei»).
# Факты: только ролики за награду (reklama_kanon.gd: межстраничная и баннер выключены), потолок max_ad_content_rating
# по платформам в project.godot игры, покупка koselig.no_ads снимает предзагрузку (kupleno_bez_reklamy).
ADS = {
    "en": dict(
        a_title='Ads in Koselig — Coffee Beans Studio',
        a_desc='How to report an inappropriate ad in Koselig, and what we do with every report.',
        a_h1='Ads in Koselig',
        a_sub="Saw an ad in the game that doesn't belong there? Tell us and we'll look into it.",
        a_ver='Your game: Koselig {v}, {p}',
        a_subject='Koselig: ad report',
        ads_html='<h2>How to report an ad</h2><p>Email us at {MAIL}. To help us find the ad quickly, tell us:</p><ul><li>what the ad showed, and which app or company it was for;</li><li>why you think it’s inappropriate;</li><li>when and where it appeared in the game — for example, when you asked for a hint or opened the daily gift;</li><li>a screenshot, if you managed to take one.</li></ul><p>If you opened this page from the game, your game version and platform are already in the email and shown at the top of this page. If not, just tell us whether you play on iOS or Android.</p><p>You don’t need to send any personal information.</p><h2>What we do with your report</h2><p>We find the ad in the Google AdMob Ad review center and block it. If needed, we also block the advertiser or the whole ad category. And we reply to your email.</p><h2>Ads in Koselig</h2><ul><li>The only ads are videos you choose to watch for a reward, such as a hint or the daily gift.</li><li>No banners, and no ads between levels.</li><li>Ad content is limited to what suits the game’s age rating in the store.</li><li>The “Full version, no ads” purchase removes ads completely.</li></ul><p>Thank you for helping keep Koselig cozy.</p>',
    ),
    "es": dict(
        a_title='Anuncios en Koselig — Coffee Beans Studio',
        a_desc='Cómo denunciar un anuncio inapropiado en Koselig y qué hacemos con cada denuncia.',
        a_h1='Anuncios en Koselig',
        a_sub='¿Has visto en el juego un anuncio que no debería estar ahí? Escríbenos y lo revisaremos.',
        a_ver='Tu juego: Koselig {v}, {p}',
        a_subject='Koselig: denuncia de un anuncio',
        ads_html='<h2>Cómo denunciar un anuncio</h2><p>Escríbenos a {MAIL}. Para que encontremos el anuncio rápido, cuéntanos:</p><ul><li>qué salía en el anuncio y qué app o empresa se anunciaba;</li><li>por qué te parece inapropiado;</li><li>cuándo y dónde apareció en el juego (por ejemplo, al pedir una pista o al abrir el regalo del día);</li><li>una captura de pantalla, si te dio tiempo a hacerla.</li></ul><p>Si has abierto esta página desde el juego, la versión y la plataforma ya van en el correo y aparecen arriba en esta página. Si no, dinos si juegas en iOS o en Android.</p><p>No hace falta que nos envíes datos personales.</p><h2>Qué hacemos con tu denuncia</h2><p>Buscamos el anuncio en el Centro de revisión de anuncios de Google AdMob y lo bloqueamos. Si hace falta, bloqueamos también al anunciante o toda la categoría de anuncios. Y respondemos a tu correo.</p><h2>Los anuncios en Koselig</h2><ul><li>Solo hay vídeos que tú decides ver a cambio de una recompensa, como una pista o el regalo del día.</li><li>No hay banners ni anuncios entre niveles.</li><li>El contenido de los anuncios se limita a la clasificación por edades del juego en la tienda.</li><li>La compra «Versión completa sin anuncios» quita los anuncios por completo.</li></ul><p>Gracias por ayudarnos a que Koselig siga siendo un rincón acogedor.</p>',
    ),
    "de": dict(
        a_title='Werbung in Koselig — Coffee Beans Studio',
        a_desc='So meldest du unpassende Werbung in Koselig – und das machen wir mit jeder Meldung.',
        a_h1='Werbung in Koselig',
        a_sub='Du hast im Spiel Werbung gesehen, die da nicht hingehört? Schreib uns – wir kümmern uns darum.',
        a_ver='Dein Spiel: Koselig {v}, {p}',
        a_subject='Koselig: Beschwerde über Werbung',
        ads_html='<h2>So meldest du Werbung</h2><p>Schreib uns an {MAIL}. Damit wir die Werbung schnell finden, erzähl uns:</p><ul><li>was in der Werbung zu sehen war und für welche App oder Firma geworben wurde;</li><li>warum du sie unpassend findest;</li><li>wann und wo im Spiel sie kam – zum Beispiel, als du einen Tipp wolltest oder das Geschenk des Tages geöffnet hast;</li><li>einen Screenshot, falls du einen machen konntest.</li></ul><p>Wenn du diese Seite aus dem Spiel geöffnet hast, stehen Spielversion und Plattform schon in der E-Mail und oben auf dieser Seite. Falls nicht, schreib uns einfach, ob du auf iOS oder Android spielst.</p><p>Persönliche Daten brauchst du uns nicht zu schicken.</p><h2>Was wir mit deiner Meldung machen</h2><p>Wir suchen die Anzeige im Anzeigenprüfungscenter von Google AdMob und sperren sie. Wenn nötig, sperren wir auch den Werbetreibenden oder die ganze Werbekategorie. Und wir antworten auf deine E-Mail.</p><h2>Werbung in Koselig</h2><ul><li>Es gibt nur Videos, die du dir selbst für eine Belohnung ansiehst – etwa für einen Tipp oder das Geschenk des Tages.</li><li>Keine Banner, keine Werbung zwischen den Levels.</li><li>Die Inhalte der Werbung sind auf die Altersfreigabe des Spiels im Store begrenzt.</li><li>Mit dem Kauf „Vollversion ohne Werbung“ verschwindet die Werbung ganz.</li></ul><p>Danke, dass du hilfst, Koselig gemütlich zu halten.</p>',
    ),
    "fr": dict(
        a_title='La publicité dans Koselig — Coffee Beans Studio',
        a_desc='Comment signaler une publicité inappropriée dans Koselig, et ce que nous faisons de chaque signalement.',
        a_h1='La publicité dans Koselig',
        a_sub="Vous avez vu dans le jeu une publicité qui n'a rien à y faire ? Écrivez-nous, nous nous en occupons.",
        a_ver='Votre jeu : Koselig {v}, {p}',
        a_subject="Koselig : signalement d'une publicité",
        ads_html='<h2>Comment signaler une publicité</h2><p>Écrivez-nous à {MAIL}. Pour nous aider à retrouver la publicité rapidement, indiquez-nous&nbsp;:</p><ul><li>ce que montrait la publicité, et pour quelle appli ou quelle entreprise elle était&nbsp;;</li><li>pourquoi elle vous semble inappropriée&nbsp;;</li><li>quand et où elle est apparue dans le jeu (par exemple en demandant un indice ou en ouvrant le cadeau du jour)&nbsp;;</li><li>une capture d’écran, si vous avez eu le temps d’en faire une.</li></ul><p>Si vous avez ouvert cette page depuis le jeu, la version et la plateforme figurent déjà dans l’e-mail et en haut de cette page. Sinon, dites-nous simplement si vous jouez sur iOS ou sur Android.</p><p>Inutile de nous envoyer des données personnelles.</p><h2>Ce que nous faisons de votre signalement</h2><p>Nous retrouvons la publicité dans le Centre d’examen des annonces de Google AdMob et nous la bloquons. Si besoin, nous bloquons aussi l’annonceur ou toute la catégorie de publicités. Et nous répondons à votre e-mail.</p><h2>La publicité dans Koselig</h2><ul><li>Uniquement des vidéos que vous choisissez de regarder contre une récompense, comme un indice ou le cadeau du jour.</li><li>Pas de bannières, pas de publicité entre les niveaux.</li><li>Le contenu des publicités est limité par la classification d’âge du jeu dans la boutique d’applications.</li><li>L’achat «&nbsp;Version complète sans pub&nbsp;» supprime complètement la publicité.</li></ul><p>Merci de nous aider à préserver l’esprit cosy de Koselig.</p>',
    ),
    "it": dict(
        a_title='Gli annunci in Koselig — Coffee Beans Studio',
        a_desc='Come segnalare un annuncio inappropriato in Koselig e cosa facciamo con ogni segnalazione.',
        a_h1='Gli annunci in Koselig',
        a_sub='Hai visto nel gioco un annuncio fuori luogo? Scrivici e ce ne occupiamo noi.',
        a_ver='Il tuo gioco: Koselig {v}, {p}',
        a_subject='Koselig: segnalazione di un annuncio',
        ads_html='<h2>Come segnalare un annuncio</h2><p>Scrivici a {MAIL}. Per aiutarci a trovare l’annuncio in fretta, raccontaci:</p><ul><li>cosa mostrava l’annuncio e quale app o azienda pubblicizzava;</li><li>perché ti sembra inappropriato;</li><li>quando e dove è comparso nel gioco (per esempio quando hai chiesto un aiuto o aperto il regalo del giorno);</li><li>uno screenshot, se hai fatto in tempo a farne uno.</li></ul><p>Se hai aperto questa pagina dal gioco, versione e piattaforma sono già nell’email e in cima a questa pagina. Altrimenti, dicci solo se giochi su iOS o su Android.</p><p>Non serve inviarci dati personali.</p><h2>Cosa facciamo con la tua segnalazione</h2><p>Cerchiamo l’annuncio nel Centro revisione annunci di Google AdMob e lo blocchiamo. Se serve, blocchiamo anche l’inserzionista o l’intera categoria di annunci. E rispondiamo alla tua email.</p><h2>Gli annunci in Koselig</h2><ul><li>Solo video che scegli tu di guardare in cambio di una ricompensa, come un aiuto o il regalo del giorno.</li><li>Niente banner e niente annunci tra un livello e l’altro.</li><li>Il contenuto degli annunci è limitato dalla classificazione per età del gioco nello store.</li><li>L’acquisto «Versione completa senza annunci» toglie del tutto gli annunci.</li></ul><p>Grazie per aiutarci a mantenere Koselig accogliente.</p>',
    ),
    "pl": dict(
        a_title='Reklamy w Koselig — Coffee Beans Studio',
        a_desc='Jak zgłosić niestosowną reklamę w Koselig i co robimy z każdym zgłoszeniem.',
        a_h1='Reklamy w Koselig',
        a_sub='Trafiła Ci się w grze reklama, która nie powinna się tam pojawić? Napisz do nas — zajmiemy się tym.',
        a_ver='Twoja gra: Koselig {v}, {p}',
        a_subject='Koselig: zgłoszenie reklamy',
        ads_html='<h2>Jak zgłosić reklamę</h2><p>Napisz do nas na adres {MAIL}. Żebyśmy mogli szybko znaleźć tę reklamę, podaj:</p><ul><li>co było w reklamie i jaką aplikację lub firmę reklamowano;</li><li>dlaczego uważasz ją za niestosowną;</li><li>kiedy i gdzie w grze się pojawiła (np. po prośbie o podpowiedź albo przy prezencie dnia);</li><li>zrzut ekranu, jeśli udało się go zrobić.</li></ul><p>Jeśli ta strona została otwarta z gry, wersja i platforma są już w wiadomości i widać je u góry strony. Jeśli nie — napisz tylko, czy grasz na iOS, czy na Androidzie.</p><p>Nie trzeba przysyłać danych osobowych.</p><h2>Co robimy ze zgłoszeniem</h2><p>Odszukujemy tę reklamę w Centrum weryfikacji reklam Google AdMob i ją blokujemy. W razie potrzeby blokujemy też reklamodawcę albo całą kategorię reklam. I odpowiadamy na Twoją wiadomość.</p><h2>Reklamy w Koselig</h2><ul><li>Tylko filmy, które oglądasz z własnego wyboru w zamian za nagrodę, np. podpowiedź albo prezent dnia.</li><li>Bez banerów i bez reklam między poziomami.</li><li>Treść reklam jest ograniczona do kategorii wiekowej gry w sklepie.</li><li>Zakup „Pełna wersja bez reklam” całkowicie wyłącza reklamy.</li></ul><p>Dziękujemy, że pomagasz dbać o przytulny klimat Koselig.</p>',
    ),
    "ru": dict(
        a_title='Реклама в Koselig — Coffee Beans Studio',
        a_desc='Как пожаловаться на неуместную рекламу в Koselig и что мы делаем с каждой жалобой.',
        a_h1='Реклама в Koselig',
        a_sub='Увидели в игре рекламу, которой там не место? Напишите нам — мы разберёмся.',
        a_ver='Ваша игра: Koselig {v}, {p}',
        a_subject='Koselig: жалоба на рекламу',
        ads_html='<h2>Как пожаловаться</h2><p>Напишите нам на {MAIL}. Чтобы мы быстро нашли это объявление, расскажите:</p><ul><li>что было в рекламе: что показывали и какое приложение или компания рекламировались;</li><li>почему она, по-вашему, неуместна;</li><li>когда и где в игре она появилась — например, когда вы попросили подсказку или открыли подарок дня;</li><li>снимок экрана, если успели его сделать.</li></ul><p>Если вы открыли эту страницу из игры, версия и платформа уже есть в письме и показаны вверху страницы. Если нет — просто напишите, на чём играете: iOS или Android.</p><p>Личные данные присылать не нужно.</p><h2>Что мы делаем с жалобой</h2><p>Мы находим это объявление в центре проверки объявлений Google AdMob и блокируем его. Если нужно, блокируем и рекламодателя или целую категорию рекламы. И отвечаем на ваше письмо.</p><h2>Реклама в Koselig</h2><ul><li>Только ролики, которые вы сами решили посмотреть ради награды — например, подсказки или подарка дня.</li><li>Баннеров и рекламы между уровнями нет.</li><li>Содержание рекламы ограничено возрастным рейтингом игры в магазине.</li><li>Покупка «Полная версия без рекламы» убирает рекламу из игры совсем.</li></ul><p>Спасибо, что помогаете сохранять уют в Koselig.</p>',
    ),
}
for _l, _d in ADS.items():
    L[_l].update(_d)

# Страница приглашения «Друзья» /koselig/friend/ (20.12.2026, #101/#102): строки — слепой UX-редактор (агент, 7 языков, тон на «ты»),
# названия экранов игры дословно из game/assets/i18n/teksty.csv (DRUZ_TITLE, DRUZ_EST_KOD). Имени пригласившего страница не знает.
DRUG = {
 "ru": {
  "inv_title": "Приглашение в Koselig",
  "inv_desc": "Уютная деревянная головоломка про то, как донести ёлку домой. Поставь игру и добавь друга по коду — посмотрим, кто пройдёт дальше.",
  "inv_h1": "Тебя позвали в Koselig",
  "inv_lead": "Уютная головоломка: укладывай фигуры в лоток и помоги мальчику донести ёлку домой. Кто из вас пройдёт дальше?",
  "inv_stores_h": "Где скачать игру",
  "inv_code_h": "Код друга, который тебя позвал",
  "inv_net_h": "Игры ещё нет?",
  "inv_est_h": "Игра уже есть?",
  "inv_est_note": "Открой в игре «Друзья» → «У меня есть код» и вставь код.",
  "inv_copy": "Скопировать код",
  "inv_copied": "Скопировано",
  "inv_copy_fail": "Не получилось. Выдели код и скопируй его.",
  "inv_ios": "На iPhone: открой игру и нажми «Вставить приглашение». Не вышло — нажми ещё раз ссылку от друга или открой «Друзья» → «У меня есть код» и вставь код.",
  "inv_ios_btn": "Скачать и скопировать приглашение",
  "inv_ios_note": "Приглашение скопируется. Поставь игру, открой её и нажми «Вставить приглашение».",
  "inv_ios_copied": "Приглашение скопировано. Открываем App Store…",
  "inv_ios_fail": "Не получилось скопировать. Запиши код и скачай игру кнопкой ниже.",
  "inv_android_go": "Открываем Google Play…",
  "inv_android": "Android: поставь игру по кнопке Google Play — она сама узнает код. Потом открой «Друзья».",
  "inv_nocode": "В ссылке нет кода. Попроси друга прислать ссылку ещё раз.",
  "inv_card_alt": "Открытка-приглашение в Koselig"
 },
 "en": {
  "inv_title": "Invitation to Koselig",
  "inv_desc": "A cozy wooden puzzle about carrying a tree home. Install the game and add your friend by code to see who gets further.",
  "inv_h1": "You’ve been invited to Koselig",
  "inv_lead": "A cozy puzzle: fit pieces into a wooden tray and help a boy carry his tree home. Who will get further?",
  "inv_stores_h": "Where to get the game",
  "inv_code_h": "Your friend’s invite code",
  "inv_net_h": "Don’t have the game yet?",
  "inv_est_h": "Already have the game?",
  "inv_est_note": "In the game, open “Friends” → “I have a code” and paste the code.",
  "inv_copy": "Copy code",
  "inv_copied": "Copied",
  "inv_copy_fail": "Couldn’t copy. Select the code and copy it yourself.",
  "inv_ios": "iPhone: open the game and tap “Paste invite”. Didn’t work? Tap your friend’s link again, or go to “Friends” → “I have a code”.",
  "inv_ios_btn": "Get the game & copy the invite",
  "inv_ios_note": "This copies the invite. After installing, open the game and tap “Paste invite”.",
  "inv_ios_copied": "Invite copied! Opening the App Store…",
  "inv_ios_fail": "Couldn’t copy the invite. Write down the code, then get the game with the button below.",
  "inv_android_go": "Opening Google Play…",
  "inv_android": "Android: install with the Google Play button and the game will pick up the code. Then open “Friends”.",
  "inv_nocode": "There’s no code in this link. Ask your friend to send the link again.",
  "inv_card_alt": "Invitation card for Koselig"
 },
 "es": {
  "inv_title": "Invitación a Koselig",
  "inv_desc": "Un acogedor rompecabezas de madera: lleva el árbol a casa. Instala el juego y añade a tu amigo con su código para ver quién llega más lejos.",
  "inv_h1": "Te han invitado a Koselig",
  "inv_lead": "Encaja piezas en una bandeja de madera y ayuda a un niño a llevar el árbol a casa. ¿Quién llegará más lejos?",
  "inv_stores_h": "Dónde descargar el juego",
  "inv_code_h": "Código del amigo que te invitó",
  "inv_net_h": "¿Aún no tienes el juego?",
  "inv_est_h": "¿Ya tienes el juego?",
  "inv_est_note": "En el juego, abre «Amigos» → «Tengo un código» y pega el código.",
  "inv_copy": "Copiar código",
  "inv_copied": "Copiado",
  "inv_copy_fail": "No se pudo copiar. Selecciona el código y cópialo tú.",
  "inv_ios": "iPhone: abre el juego y toca «Pegar invitación». Si no funciona, toca otra vez el enlace de tu amigo o abre «Amigos» → «Tengo un código».",
  "inv_ios_btn": "Descargar y copiar invitación",
  "inv_ios_note": "Se copiará la invitación. Cuando instales el juego, ábrelo y toca «Pegar invitación».",
  "inv_ios_copied": "Invitación copiada. Abriendo el App Store…",
  "inv_ios_fail": "No se pudo copiar. Apunta el código y descarga el juego con el botón de abajo.",
  "inv_android_go": "Abriendo Google Play…",
  "inv_android": "Android: instala el juego con el botón de Google Play y reconocerá el código solo. Luego abre «Amigos».",
  "inv_nocode": "El enlace no tiene código. Pide a tu amigo que te lo envíe otra vez.",
  "inv_card_alt": "Postal de invitación a Koselig"
 },
 "de": {
  "inv_title": "Einladung zu Koselig",
  "inv_desc": "Ein gemütliches Holzpuzzle: Bring den Baum nach Hause. Installiere das Spiel und füge deinen Freund per Code hinzu – wer kommt weiter?",
  "inv_h1": "Du bist zu Koselig eingeladen",
  "inv_lead": "Lege Teile in ein Holztablett und hilf einem Jungen, den Baum heimzutragen. Wer von euch kommt weiter?",
  "inv_stores_h": "Hier gibt’s das Spiel",
  "inv_code_h": "Einladungscode von deinem Freund",
  "inv_net_h": "Hast du das Spiel noch nicht?",
  "inv_est_h": "Hast du das Spiel schon?",
  "inv_est_note": "Öffne im Spiel „Freunde“ → „Ich habe einen Code“ und füge den Code ein.",
  "inv_copy": "Code kopieren",
  "inv_copied": "Kopiert",
  "inv_copy_fail": "Kopieren ging nicht. Markiere den Code und kopiere ihn.",
  "inv_ios": "iPhone: Öffne das Spiel und tippe auf „Einladung einfügen“. Klappt das nicht, tippe noch einmal auf den Link deines Freundes oder öffne „Freunde“ → „Ich habe einen Code“.",
  "inv_ios_btn": "Herunterladen & Einladung kopieren",
  "inv_ios_note": "Wir kopieren die Einladung. Wenn das Spiel installiert ist, öffne es und tippe auf „Einladung einfügen“.",
  "inv_ios_copied": "Einladung kopiert. Der App Store öffnet sich …",
  "inv_ios_fail": "Kopieren hat nicht geklappt. Merk dir den Code und lade das Spiel über den Button unten.",
  "inv_android_go": "Google Play öffnet sich …",
  "inv_android": "Android: Installiere das Spiel über den Google-Play-Button – es erkennt den Code selbst. Dann öffne „Freunde“.",
  "inv_nocode": "Im Link fehlt der Code. Bitte deinen Freund, ihn noch einmal zu schicken.",
  "inv_card_alt": "Einladungskarte für Koselig"
 },
 "fr": {
  "inv_title": "Invitation à Koselig",
  "inv_desc": "Un puzzle en bois tout doux : ramène le sapin à la maison. Installe le jeu et ajoute ton ami avec son code pour voir qui ira le plus loin.",
  "inv_h1": "On t’invite dans Koselig",
  "inv_lead": "Place les pièces dans un plateau en bois et aide un garçon à ramener son sapin. Qui ira le plus loin ?",
  "inv_stores_h": "Où télécharger le jeu",
  "inv_code_h": "Code de l’ami qui t’invite",
  "inv_net_h": "Tu n’as pas encore le jeu ?",
  "inv_est_h": "Tu as déjà le jeu ?",
  "inv_est_note": "Dans le jeu, ouvre « Amis » → « J’ai un code » et colle le code.",
  "inv_copy": "Copier le code",
  "inv_copied": "Copié",
  "inv_copy_fail": "Copie impossible. Sélectionne le code et copie-le toi-même.",
  "inv_ios": "iPhone : ouvre le jeu et touche « Coller l’invitation ». Ça n’a pas marché ? Touche à nouveau le lien de ton ami ou ouvre « Amis » → « J’ai un code ».",
  "inv_ios_btn": "Télécharger et copier l’invitation",
  "inv_ios_note": "L’invitation va être copiée. Une fois le jeu installé, ouvre-le et touche « Coller l’invitation ».",
  "inv_ios_copied": "Invitation copiée. Ouverture de l’App Store…",
  "inv_ios_fail": "La copie n’a pas marché. Retiens le code et télécharge le jeu avec le bouton ci-dessous.",
  "inv_android_go": "Ouverture de Google Play…",
  "inv_android": "Android : installe le jeu avec le bouton Google Play, il reconnaîtra le code. Puis ouvre « Amis ».",
  "inv_nocode": "Ce lien n’a pas de code. Demande à ton ami de te le renvoyer.",
  "inv_card_alt": "Carte d’invitation à Koselig"
 },
 "it": {
  "inv_title": "Invito a Koselig",
  "inv_desc": "Un rompicapo di legno accogliente: porta l’albero a casa. Installa il gioco e aggiungi il tuo amico con il codice per vedere chi va più lontano.",
  "inv_h1": "Ti hanno invitato a Koselig",
  "inv_lead": "Sistema i pezzi in un vassoio di legno e aiuta un bambino a portare l’albero a casa. Chi va più lontano?",
  "inv_stores_h": "Dove scaricare il gioco",
  "inv_code_h": "Codice dell’amico che ti ha invitato",
  "inv_net_h": "Non hai ancora il gioco?",
  "inv_est_h": "Hai già il gioco?",
  "inv_est_note": "Nel gioco apri «Amici» → «Ho un codice» e incolla il codice.",
  "inv_copy": "Copia codice",
  "inv_copied": "Copiato",
  "inv_copy_fail": "Copia non riuscita. Seleziona il codice e copialo tu.",
  "inv_ios": "iPhone: apri il gioco e tocca «Incolla l’invito». Non funziona? Tocca di nuovo il link del tuo amico oppure apri «Amici» → «Ho un codice».",
  "inv_ios_btn": "Scarica e copia l’invito",
  "inv_ios_note": "L’invito verrà copiato. Dopo aver installato il gioco, aprilo e tocca «Incolla l’invito».",
  "inv_ios_copied": "Invito copiato. Apriamo l’App Store…",
  "inv_ios_fail": "Copia non riuscita. Ricorda il codice e scarica il gioco con il pulsante qui sotto.",
  "inv_android_go": "Apriamo Google Play…",
  "inv_android": "Android: installa il gioco con il pulsante Google Play: riconoscerà da solo il codice. Poi apri «Amici».",
  "inv_nocode": "Nel link manca il codice. Chiedi al tuo amico di inviarlo di nuovo.",
  "inv_card_alt": "Cartolina d’invito a Koselig"
 },
 "pl": {
  "inv_title": "Zaproszenie do Koselig",
  "inv_desc": "Przytulna drewniana łamigłówka: zanieś choinkę do domu. Zainstaluj grę i dodaj znajomego kodem — zobaczcie, kto zajdzie dalej.",
  "inv_h1": "Zaproszono cię do Koselig",
  "inv_lead": "Układaj klocki w drewnianej tacy i pomóż chłopcu donieść choinkę do domu. Kto z was zajdzie dalej?",
  "inv_stores_h": "Skąd pobrać grę",
  "inv_code_h": "Kod znajomego, który cię zaprosił",
  "inv_net_h": "Nie masz jeszcze gry?",
  "inv_est_h": "Masz już grę?",
  "inv_est_note": "W grze otwórz „Znajomi” → „Mam kod” i wklej kod.",
  "inv_copy": "Kopiuj kod",
  "inv_copied": "Skopiowano",
  "inv_copy_fail": "Nie udało się. Zaznacz kod i skopiuj go ręcznie.",
  "inv_ios": "iPhone: otwórz grę i stuknij „Wklej zaproszenie”. Nie działa? Stuknij jeszcze raz link od znajomego albo otwórz „Znajomi” → „Mam kod”.",
  "inv_ios_btn": "Pobierz grę i skopiuj zaproszenie",
  "inv_ios_note": "Skopiujemy zaproszenie. Gdy zainstalujesz grę, otwórz ją i stuknij „Wklej zaproszenie”.",
  "inv_ios_copied": "Zaproszenie skopiowane. Otwieramy App Store…",
  "inv_ios_fail": "Nie udało się skopiować. Zapamiętaj kod i pobierz grę przyciskiem poniżej.",
  "inv_android_go": "Otwieramy Google Play…",
  "inv_android": "Android: zainstaluj grę przyciskiem Google Play — gra sama rozpozna kod. Potem otwórz „Znajomi”.",
  "inv_nocode": "W linku nie ma kodu. Poproś znajomego, żeby wysłał go jeszcze raz.",
  "inv_card_alt": "Kartka z zaproszeniem do Koselig"
 }
}
for _l, _d in DRUG.items():
    L[_l].update(_d)
