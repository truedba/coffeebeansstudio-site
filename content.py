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
<p>In the EEA, the UK and Switzerland, Google’s consent form (User Messaging Platform) appears before any ads or statistics; you can change your answer at any time in <em>Settings → Ads &amp; data</em>. On iPhone the game asks once for permission to track (App Tracking Transparency); you can change it in iOS <em>Settings → Privacy &amp; Security → Tracking</em>. On Android you can reset or delete your Advertising ID in <em>Settings → Privacy → Ads</em>.</p>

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
<p>Data goes only to the providers named here: Google, Apple, GitHub, Cloudflare and, for ads, the partners listed in Google’s consent form. Their terms and privacy policies require them to protect your data at least as well as this policy describes. All data the game sends travels over encrypted connections.</p>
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
<p>Statistics and <em>Friends</em> data are not linked to your name, email, Apple ID or Google account, so we usually cannot find them from an email request (Art. 11 GDPR). That is why the game has its own tools: <em>Delete my profile</em>, <em>Reset my statistics</em> and the steps on the <a href="{R}koselig/delete-data/">data deletion page</a>. For ad data, use the tools described in section 3.</p>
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
<li><strong>Android:</strong> touch and hold the Koselig icon → <em>App info</em> → <em>Uninstall</em> (or <em>Storage &amp; cache → Clear storage</em> to keep the app but erase its data).</li>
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
<p>Ads in Koselig come from Google AdMob, and ad data is controlled by Google. You can change your consent in the game (<em>Settings → Ads &amp; data</em>), reset or delete your Android Advertising ID (<em>Settings → Privacy → Ads</em>), and manage your data in <a href="https://myadcenter.google.com/" rel="noopener">My Ad Center</a> and <a href="https://myaccount.google.com/data-and-privacy" rel="noopener">Google Data &amp; privacy</a>.</p>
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
<p>Koselig — игра студии <strong>Coffee Beans Studio</strong>. За ваши персональные данные отвечает (по GDPR — контролёр) <strong>Dzmitry Kurtsikau</strong>, частное лицо в Польше («мы»). Почтовый адрес: {ADDRESS}. С любым вопросом о данных пишите на <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>

<h2 id="short">Коротко</h2>
<ul>
<li><strong>Аккаунтов Koselig нет</strong>; мы не спрашиваем ни имени, ни почты, ни телефона.</li>
<li>Реклама — только <strong>ролики, которые вы сами решили посмотреть</strong> (Google AdMob).</li>
<li>Статистику и отчёты о сбоях (Google Firebase) можно выключить: <em>Настройки → Статистика</em>.</li>
<li><strong>«Друзья»</strong> — по желанию, со сквозным шифрованием и хранением в ЕС. Мы не продаём ваши данные.</li>
</ul>

<h2 id="device">1. Телефон и облачная копия</h2>
<p>Игра хранит на телефоне прогресс, настройки, отметку о покупке и ваш ответ в окне согласия на рекламу; если вы пользуетесь «Друзьями» — ещё профиль, список друзей и то, что друзья прислали последним. Удалите приложение — исчезнет и всё это.</p>
<p>Чтобы можно было продолжить на другом устройстве, игра копирует эти данные (кроме ответа по рекламе) в ваш собственный аккаунт: на iPhone — в <strong>iCloud</strong> (Game Center Koselig не использует), на Android — в <strong>Google Play Games</strong>, если вы вошли в него, когда игра предложила. В этом случае Google получает и ваш профиль Play Games (игровое имя и аватар). Apple и Google хранят эту копию по своим правилам конфиденциальности, прочитать её мы не можем.</p>

<h2 id="ads">2. Реклама: Google AdMob</h2>
<p>В Koselig есть только ролики за награду, которые вы сами решили посмотреть, их показывает <strong>Google AdMob</strong>; других рекламных сетей и медиации нет. (В версиях для Android до 1.0.16 включительно были ещё SDK Meta Audience Network и AppLovin: при запуске они могли связываться со своими серверами. После обновления игры их нет.)</p>
<p>После окна согласия игра запускает рекламный SDK Google и заранее загружает один ролик, поэтому Google может получать данные, даже если вы рекламу не смотрите: рекламный идентификатор Android (на iPhone — IDFA, и только если вы разрешили отслеживание), другие идентификаторы устройства, IP-адрес (по нему видно, где вы примерно находитесь), сведения об устройстве и приложении и то, что вы делаете с рекламой (например, досмотрели ли ролик). Google как самостоятельный контролёр и рекламные партнёры из списка в форме согласия Google используют эти данные, чтобы показывать и измерять рекламу и бороться с мошенничеством, а подбирать рекламу под вас — только с вашего согласия там, где оно требуется. Google и его партнёры могут собирать и накапливать сведения о том, что вы делаете в других приложениях и на других сайтах. На Android Google может пользоваться и рекламными функциями Privacy Sandbox — их можно выключить в настройках конфиденциальности рекламы на телефоне. Подробнее: <a href="https://policies.google.com/technologies/partner-sites" rel="noopener">как Google использует данные из приложений, где работают его сервисы</a> и <a href="https://policies.google.com/privacy" rel="noopener">политика конфиденциальности Google</a>.</p>

<h2 id="consent">3. Ваш выбор</h2>
<p>В ЕЭЗ, Великобритании и Швейцарии форма согласия Google (User Messaging Platform) появляется раньше любой рекламы и статистики; поменять ответ можно когда угодно: <em>Настройки → Реклама и данные</em>. На iPhone игра один раз спрашивает разрешение на отслеживание (App Tracking Transparency); изменить его можно в iOS: <em>Настройки → Конфиденциальность и безопасность → Отслеживание</em>. На Android рекламный идентификатор можно сбросить или удалить: <em>Настройки → Конфиденциальность → Реклама</em>.</p>

<h2 id="firebase">4. Статистика и отчёты о сбоях: Google Firebase</h2>
<p>Мы пользуемся <strong>Google Analytics for Firebase</strong>, <strong>Firebase Crashlytics</strong> и <strong>Firebase Remote Config</strong>. Google обрабатывает эти данные по нашему поручению (как обработчик) и хранит копию статистики для наших отчётов в <strong>Google BigQuery</strong>. Нам это нужно, чтобы видеть, какие уровни слишком трудные или слишком лёгкие, чинить сбои и медленный запуск и менять настройки игры без обновления.</p>
<p><strong>Что отправляется:</strong> события в игре (начатые, пройденные, брошенные и пропущенные уровни, ходы и время, подсказки, ролики за награду и доход, который AdMob за них сообщает, покупка, окна, советы и напоминания, действия в «Друзьях» без никнеймов); время запуска и загрузки и ошибки; случайный идентификатор приложения, который создаёт Firebase; модель телефона, графический чип, система, версия игры, язык, страна и часовой пояс; после сбоя — отчёт о сбое. Вашего имени, почты, никнейма и рекламных идентификаторов в статистике нет (сбор рекламного идентификатора Android, IDFA и IDFV для неё выключен).</p>
<p><strong>Когда:</strong> пока окно согласия не пройдено, в Firebase ничего не уходит. В ЕЭЗ, Великобритании и Швейцарии статистика и отчёты о сбоях включаются, только если вы согласились в форме; в остальных странах они включены по умолчанию — на основании нашего законного интереса. Во всех странах их можно выключить в <em>Настройки → Статистика</em>, и этот выбор важнее ответа в форме. Кнопка <em>Сбросить мою статистику</em> рядом стирает то, что ещё лежит на телефоне и ждёт отправки, а новая статистика уже не связана со старой.</p>

<h2 id="purchases">5. Покупка</h2>
<p>Необязательную покупку «Полная версия без рекламы» (с версии 1.0.20 — «Коллекционное издание») целиком проводят Apple или Google. Вашего имени и платёжных данных мы не видим; игра только узнаёт от магазина, что покупка у вас есть.</p>

<h2 id="website">6. Напоминания, наш сайт и чего мы не делаем</h2>
<p><strong>Напоминания</strong> игра ставит сама у вас на телефоне и только с вашего разрешения; push-токен не создаётся. При запуске и когда вы возвращаетесь в игру, она спрашивает у <strong>нашего сайта</strong> текущие дату и время и не вышла ли новая версия; если напоминания включены, телефон может ещё и примерно раз в день проверять, не вышла ли новая версия. В этих запросах нет ни игровых данных, ни идентификаторов, но, как при любом заходе на сайт, ваш IP-адрес видят компании, через которые работает сайт.</p>
<p><strong>На этом сайте</strong> нет cookie, аналитики, сторонних шрифтов и скриптов. Он размещён на GitHub Pages (GitHub, Inc.), а до вас доходит через Cloudflare; они могут хранить ваш IP-адрес и технические данные запросов в журналах серверов — для доставки и безопасности (<a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement" rel="noopener">заявление GitHub о конфиденциальности</a>, <a href="https://www.cloudflare.com/privacypolicy/" rel="noopener">политика Cloudflare</a>).</p>
<p><strong>Чего мы не делаем:</strong> не следим за вами в чужих приложениях и на чужих сайтах, не трогаем контакты, фото, камеру, микрофон и точное местоположение и не продаём ваши персональные данные.</p>

<h2 id="friends">7. Друзья</h2>
<p>«Друзья» выключены, пока вы сами не создадите профиль с никнеймом, который придумаете. Друзей добавляют по приглашению — отправляйте его только тому, кого зовёте. Буфер обмена игра читает, только когда вы нажимаете кнопку вставки.</p>
<p><strong>Что видят друзья и что хранится на сервере:</strong> никнейм и герой (в наряде «Светлячок», если у вас полная версия), пройденные уровни, звёзды, наклейки (и каких не хватает — чтобы друзья могли их подарить), дата последней победы, подарки и шалости, которые вы отправляете. Всё это защищено <strong>сквозным шифрованием</strong> и хранится на серверах Google в ЕС: прочитать это могут только ваши друзья — ни мы, ни Google.</p>
<p><strong>Технические данные.</strong> Чтобы «Друзья» работали и были защищены, Google по нашему поручению обрабатывает ещё ваш IP-адрес, случайный технический идентификатор, к которому не привязаны ни имя, ни почта, и сведения о приложении и устройстве — в том числе в США; на iPhone часть этих данных получает Apple. Для рекламы и статистики они не используются.</p>
<p><strong>Сколько хранится.</strong> Зашифрованные записи удаляются не позже чем через 30 дней после того, как вы последний раз открывали игру. Случайный технический идентификатор остаётся у Google, пока вы не нажмёте <em>Удалить мой профиль</em>, — даже если вы просто удалили игру; ничего другого к нему тогда уже не привязано. Телефон друга хранит то, что получил, пока друг вас не удалит, а с версии 1.0.21 — не дольше 30 дней без вестей от вас.</p>
<p>Кнопка <em>Удалить мой профиль</em> (в «Друзьях»; её же первой предлагает пункт <em>Настройки → Удалить мои данные</em>) стирает ваши данные на сервере, технический идентификатор, профиль на телефоне и в облачной копии; из своих резервных копий Google убирает их позже, по своему графику. Кнопка <em>Пожаловаться на никнейм</em> открывает письмо нам.</p>

<h2 id="children">8. Дети</h2>
<p>Koselig — игра для широкой аудитории от 16 лет; она не предназначена для детей младше 16, а реклама в ней не настроена как детская. Мы сознательно не собираем данные детей младше 16 лет. Если вы думаете, что ребёнок передал нам свои данные, напишите нам — мы их удалим.</p>

<h2 id="legal">9. Правовые основания</h2>
<ul>
<li><strong>Согласие</strong> (ст. 6(1)(a) GDPR) — реклама, подобранная под вас, а также запись и чтение данных на устройстве для рекламы там, где закон требует согласия; в ЕЭЗ, Великобритании и Швейцарии — ещё статистика, отчёты о сбоях и Remote Config.</li>
<li><strong>Договор</strong> (ст. 6(1)(b)) — выдать и восстановить покупку; работа «Друзей», которых вы включаете сами.</li>
<li><strong>Законный интерес</strong> (ст. 6(1)(f)) — обычная, не подобранная под вас реклама, на доходы от которой живёт игра, измерение рекламы и защита от мошенничества; за пределами ЕЭЗ, Великобритании и Швейцарии — статистика, отчёты о сбоях и Remote Config, чтобы чинить и улучшать игру; безопасность «Друзей» и разбор жалоб на никнеймы; работа нашего сайта и запросов игры к нему; ответы на ваши письма.</li>
</ul>
<p>Давать нам данные вы не обязаны: откажетесь от согласия или выключите статистику — игра будет работать так же; только «Друзья» без ваших данных работать не могут.</p>

<h2 id="transfers">10. Кто получает данные и передача за пределы ЕЭЗ</h2>
<p>Данные получают только компании, названные здесь: Google, Apple, GitHub, Cloudflare, а для рекламы — ещё партнёры из списка в форме согласия Google. Их условия и политики конфиденциальности обязывают их защищать ваши данные не хуже, чем описано в этой политике. Всё, что отправляет игра, идёт по зашифрованным соединениям.</p>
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
<p><strong>Право возразить: там, где мы опираемся на законный интерес, вы можете возразить в любой момент. Для статистики и отчётов о сбоях достаточно выключить переключатель Настройки → Статистика — это и есть возражение, и действует оно сразу; в остальных случаях напишите нам.</strong></p>
<p>Статистика и данные «Друзей» не связаны ни с вашим именем, ни с почтой, ни с Apple ID или аккаунтом Google, поэтому по письму мы, как правило, не можем их найти (ст. 11 GDPR). Для этого в игре есть свои кнопки — <em>Удалить мой профиль</em> и <em>Сбросить мою статистику</em>, а все шаги собраны на <a href="{R}ru/koselig/delete-data/">странице об удалении данных</a>. Рекламными данными можно управлять с помощью инструментов Google — они описаны в разделе 3.</p>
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
<li><strong>Android:</strong> нажмите и удерживайте значок Koselig → <em>О приложении</em> → <em>Удалить</em> (или <em>Хранилище и кеш → Очистить хранилище</em>, чтобы оставить приложение, но стереть его данные).</li>
</ul>
<p>Покупка «Полная версия без рекламы» при этом не пропадает: она привязана к вашему Apple ID или аккаунту Google и восстанавливается.</p>
<h2>Копия в iCloud (iPhone)</h2>
<p>На iPhone игра копирует прогресс в ваш собственный iCloud. Удаление приложения эту копию не удаляет, а мы удалить её за вас не можем. Чтобы остановить копирование, выключите Koselig в разделе <em>Настройки → [ваше имя] → iCloud → Показать все</em>. Управлять данными своего Apple ID и попросить Apple их удалить можно на <a href="https://privacy.apple.com/" rel="noopener">privacy.apple.com</a>.</p>
<h2>Копия в Google Play Games (Android)</h2>
<p>Если вы вошли в Google Play Games, прогресс копируется ещё и в облачные сохранения вашего аккаунта Google. Удалить их за вас мы не можем. Вы можете:</p>
<ul>
<li>удалить данные Koselig в профиле Play Games: <a href="https://play.google.com/games/profile" rel="noopener">play.google.com/games/profile</a>;</li>
<li>управлять своими данными в <a href="https://myaccount.google.com" rel="noopener">аккаунте Google</a>;</li>
<li>остановить копирование: выйти из Google Play Games на телефоне или не входить в него.</li>
</ul>
<p>Если Koselig ещё стоит на этом или другом устройстве с тем же Apple ID или аккаунтом Google, игра снова отправит свой прогресс в облако — удалите её и там или выключите на том устройстве копирование.</p>
<h2 id="friends">Друзья</h2>
<p>Нажмите <em>Удалить мой профиль</em> в «Друзьях» (если профиль есть, пункт <em>Настройки → Удалить мои данные</em> сначала предложит именно это). Сразу удалятся ваши данные «Друзей» на сервере, технические данные, созданные для «Друзей», профиль и список друзей на телефоне и список друзей в облачной копии — так их забудет и ваше второе устройство. Из своих резервных копий Google убирает данные позже, по своему графику. Прогресс игры остаётся, в том числе наклейки от друзей. Если интернета нет, удаление закончится при следующем запуске игры с интернетом.</p>
<p><strong>Нажмите «Удалить мой профиль» до того, как удалите игру.</strong> Если игра уже удалена, ставить её заново не нужно: зашифрованные записи «Друзей» удалятся не позже чем через 30 дней после того, как вы последний раз её открывали. У Google останется только случайный технический идентификатор, к которому больше ничего не привязано. По письму мы его найти не можем: он не связан ни с почтой, ни с Apple ID или аккаунтом Google (ст. 11 GDPR).</p>
<p>Чтобы убрать одного человека, нажмите <em>Удалить из друзей</em>. То, что его телефон уже получил, остаётся там, пока он сам вас не удалит, а с версии 1.0.21 — не дольше 30 дней без вестей от вас. Доступа к чужим телефонам у нас нет.</p>
<h2>Статистика и отчёты о сбоях</h2>
<p>Статистика и отчёты о сбоях (Google Firebase: Analytics и Crashlytics) не связаны с вашим именем или почтой. Чтобы остановить сбор, выключите переключатель <em>Статистика</em> в настройках игры (или откажитесь в окне согласия, где оно показывается). Кнопка <em>Сбросить мою статистику</em> рядом стирает статистику и неотправленные отчёты о сбоях на телефоне, и новая статистика уже не связана со старой. Уже отправленная удаляется так, как написано в <a href="{R}ru/koselig/privacy/#retention">политике конфиденциальности</a>.</p>
<p>Можно и написать нам на <a href="mailto:{EMAIL}?subject=Delete%20my%20data">{EMAIL}</a> — ответим в течение месяца. Но статистика с вами не связана, поэтому понять, какая из неё ваша, мы, как правило, не можем (ст. 11 GDPR); тогда так и ответим.</p>
<h2>Рекламные данные</h2>
<p>Рекламу в Koselig показывает Google AdMob, и рекламными данными распоряжается Google. Согласие меняется в игре (<em>Настройки → Реклама и данные</em>), рекламный идентификатор Android можно сбросить или удалить в настройках телефона: <em>Настройки → Конфиденциальность → Реклама</em>, а своими данными можно управлять в <a href="https://myadcenter.google.com/" rel="noopener">Моём рекламном центре</a> и в разделе <a href="https://myaccount.google.com/data-and-privacy" rel="noopener">Данные и конфиденциальность</a> аккаунта Google.</p>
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
    name="Polski", short="PL", date="26 grudnia 2026",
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
<p class="note">Wiążąca jest wersja <a href="{R}koselig/privacy/">angielska</a>. To jej wierne tłumaczenie dla wygody.</p>
<p>Ta polityka wyjaśnia, co dzieje się z Twoimi danymi, gdy grasz w <strong>Koselig</strong> na iPhonie lub Androidzie i gdy odwiedzasz <strong>coffeebeansstudio.eu</strong>.</p>

<h2 id="who">Kim jesteśmy</h2>
<p>Koselig wydaje <strong>Coffee Beans Studio</strong>. Administratorem Twoich danych osobowych w rozumieniu RODO jest <strong>Dzmitry Kurtsikau</strong>, osoba fizyczna mieszkająca w Polsce („my”). Adres pocztowy: {ADDRESS}. W każdej sprawie dotyczącej prywatności napisz na <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>

<h2 id="short">W skrócie</h2>
<ul>
<li><strong>Koselig nie ma kont</strong>; nigdy nie pytamy o imię, e-mail ani numer telefonu.</li>
<li>Jedyne reklamy to <strong>filmy, które oglądasz tylko z własnego wyboru</strong> (Google AdMob).</li>
<li>Statystyki i raporty awarii (Google Firebase) wyłączysz w <em>Ustawienia → Statystyki</em>.</li>
<li><strong>Znajomi</strong> to funkcja dobrowolna, szyfrowana end-to-end i przechowywana w UE. Nie sprzedajemy Twoich danych.</li>
</ul>

<h2 id="device">1. Twój telefon i kopia w chmurze</h2>
<p>Gra zapisuje na telefonie Twój postęp, ustawienia, stan zakupu i odpowiedź w sprawie zgody na reklamy; jeśli korzystasz ze <em>Znajomych</em>, także Twój profil, listę znajomych i to, co znajomi ostatnio Ci przysłali. Usunięcie aplikacji usuwa to wszystko.</p>
<p>Żeby można było grać dalej na innym urządzeniu, gra kopiuje te dane (poza odpowiedzią w sprawie zgody) na Twoje własne konto: na iPhonie do <strong>iCloud</strong> (Koselig nie korzysta z Game Center), na Androidzie do <strong>Google Play Games</strong>, jeśli zalogujesz się, gdy gra to zaproponuje; wtedy Google dostaje też Twój profil Play Games (nazwę gracza i awatar). Apple i Google przechowują tę kopię według własnych zasad prywatności; my nie możemy jej odczytać.</p>

<h2 id="ads">2. Reklamy: Google AdMob</h2>
<p>Koselig pokazuje tylko filmy z nagrodą, które oglądasz z własnego wyboru, i pochodzą one z <strong>Google AdMob</strong> – bez innych sieci reklamowych i bez mediacji. (Wersje na Androida do 1.0.16 włącznie zawierały też SDK Meta Audience Network i AppLovin, które przy uruchomieniu gry mogły łączyć się ze swoimi serwerami; po aktualizacji gry ich nie ma.)</p>
<p>Po kroku zgody gra uruchamia SDK reklamowe Google i z wyprzedzeniem wczytuje jeden film, więc Google może otrzymywać dane, nawet jeśli nigdy nie obejrzysz reklamy: identyfikator reklamowy na Androidzie (na iPhonie IDFA, tylko jeśli pozwolisz na śledzenie), inne identyfikatory urządzenia, adres IP (z którego wynika przybliżona lokalizacja), informacje o urządzeniu i aplikacji oraz Twoje interakcje z reklamami. Google jako niezależny administrator oraz partnerzy reklamowi wymienieni w formularzu zgody Google używają tych danych, by wyświetlać i mierzyć reklamy oraz zapobiegać oszustwom, a reklamy spersonalizowane pokazują tylko za Twoją zgodą tam, gdzie jest wymagana. Google i jego partnerzy mogą z czasem zbierać informacje o tym, co robisz w innych aplikacjach i na innych stronach. Na Androidzie Google może też korzystać z funkcji reklamowych Privacy Sandbox, które wyłączysz w ustawieniach prywatności reklam w telefonie. Zobacz, <a href="https://policies.google.com/technologies/partner-sites" rel="noopener">jak Google wykorzystuje informacje z aplikacji korzystających z jego usług</a>, oraz <a href="https://policies.google.com/privacy" rel="noopener">Politykę prywatności Google</a>.</p>

<h2 id="consent">3. Twoje wybory</h2>
<p>W EOG, Wielkiej Brytanii i Szwajcarii formularz zgody Google (User Messaging Platform) pojawia się przed jakąkolwiek reklamą i statystyką; odpowiedź zmienisz w każdej chwili w <em>Ustawienia → Reklamy i dane</em>. Na iPhonie gra raz prosi o zgodę na śledzenie (App Tracking Transparency); zmienisz ją w iOS: <em>Ustawienia → Prywatność i ochrona → Śledzenie</em>. Na Androidzie identyfikator reklamowy zresetujesz lub usuniesz w <em>Ustawienia → Prywatność → Reklamy</em>.</p>

<h2 id="firebase">4. Statystyki gry i raporty awarii: Google Firebase</h2>
<p>Korzystamy z <strong>Google Analytics for Firebase</strong>, <strong>Firebase Crashlytics</strong> i <strong>Firebase Remote Config</strong>. Google obsługuje je w naszym imieniu jako podmiot przetwarzający i przechowuje kopię statystyk do naszych raportów w <strong>Google BigQuery</strong>. Dzięki nim widzimy, które poziomy są za trudne lub za łatwe, naprawiamy awarie i powolne uruchamianie oraz zmieniamy ustawienia gry bez aktualizacji.</p>
<p><strong>Co jest wysyłane:</strong> zdarzenia w grze (poziomy rozpoczęte, wygrane, porzucone lub pominięte, ruchy i czas, podpowiedzi, filmy z nagrodą i przychód z reklam, który AdMob za nie podaje, zakup, okna, wskazówki i przypomnienia, działania w <em>Znajomych</em> bez nicków); czasy uruchamiania i wczytywania oraz błędy; losowy identyfikator aplikacji tworzony przez Firebase; model urządzenia, układ graficzny, system operacyjny, wersja aplikacji, język, kraj i strefa czasowa; po awarii – raport awarii. Statystyki nigdy nie zawierają Twojego imienia, e-maila, nicku ani identyfikatorów reklamowych (zbieranie identyfikatora reklamowego, IDFA i IDFV jest dla nich wyłączone).</p>
<p><strong>Kiedy:</strong> zanim krok zgody się zakończy, nic nie trafia do Firebase. W EOG, Wielkiej Brytanii i Szwajcarii statystyki i raporty awarii działają tylko wtedy, gdy wyrazisz zgodę w formularzu; gdzie indziej są domyślnie włączone na podstawie naszego prawnie uzasadnionego interesu. Wszędzie możesz je wyłączyć w <em>Ustawienia → Statystyki</em>, a ten wybór ma pierwszeństwo. Przycisk <em>Zresetuj moje statystyki</em> tuż obok usuwa to, co jeszcze czeka w telefonie na wysłanie, a nowe statystyki nie są już powiązane ze starymi.</p>

<h2 id="purchases">5. Zakup</h2>
<p>Opcjonalny zakup „Pełna wersja bez reklam” (od wersji 1.0.20 „Edycja Kolekcjonerska”) w całości obsługuje Apple lub Google. Nigdy nie widzimy Twojego imienia ani danych płatniczych; gra dowiaduje się od sklepu tylko tego, że masz ten zakup.</p>

<h2 id="website">6. Przypomnienia, nasza strona i czego nie robimy</h2>
<p><strong>Przypomnienia</strong> gra ustawia sama w Twoim telefonie i tylko wtedy, gdy na nie pozwolisz; nie powstaje żaden token push. Gdy gra się uruchamia lub do niej wracasz, pyta <strong>naszą stronę</strong> o aktualną datę i godzinę oraz o to, czy wyszła nowa wersja; przy włączonych przypomnieniach telefon może też mniej więcej raz dziennie sprawdzić, czy jest nowa wersja. Te zapytania nie zawierają danych z gry ani identyfikatorów, ale – jak każda wizyta na stronie – pokazują Twój adres IP naszym dostawcom hostingu.</p>
<p><strong>Ta strona</strong> nie używa plików cookie, analityki ani czcionek i skryptów zewnętrznych. Jest hostowana w GitHub Pages (GitHub, Inc.) i dociera do Ciebie przez Cloudflare; mogą one przechowywać Twój adres IP i dane techniczne zapytań w logach serwerów na potrzeby dostarczania i bezpieczeństwa (<a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement" rel="noopener">oświadczenie GitHub o prywatności</a>, <a href="https://www.cloudflare.com/privacypolicy/" rel="noopener">polityka prywatności Cloudflare</a>).</p>
<p><strong>Nie</strong> śledzimy Cię w aplikacjach ani na stronach innych firm, nie mamy dostępu do Twoich kontaktów, zdjęć, aparatu, mikrofonu ani dokładnej lokalizacji i nie sprzedajemy Twoich danych osobowych.</p>

<h2 id="friends">7. Znajomi</h2>
<p><em>Znajomi</em> są wyłączeni, dopóki nie utworzysz profilu z wymyślonym przez siebie nickiem. Znajomych dodaje się przez zaproszenie, więc wysyłaj je tylko osobom, które chcesz mieć wśród znajomych. Gra odczytuje schowek tylko wtedy, gdy dotkniesz przycisku wklejania.</p>
<p><strong>Co widzą znajomi i co przechowuje serwer:</strong> Twój nick i bohater (w stroju „Świetlik”, jeśli masz pełną wersję), ukończone poziomy, gwiazdki, naklejki (także tych, których Ci brakuje, żeby znajomi mogli Ci je podarować), data ostatniej wygranej oraz prezenty i psikusy, które wysyłasz. Wszystko to jest <strong>szyfrowane end-to-end</strong> i przechowywane na serwerach Google w UE: odczytać to mogą tylko Twoi znajomi – ani my, ani Google.</p>
<p><strong>Dane techniczne.</strong> Żeby <em>Znajomi</em> działali i byli bezpieczni, Google jako nasz podmiot przetwarzający przetwarza też Twój adres IP, losowy identyfikator techniczny niepowiązany z imieniem ani e-mailem oraz informacje o aplikacji i urządzeniu, również w USA; na iPhonie część z nich otrzymuje Apple. Nie służą one do reklam ani statystyk.</p>
<p><strong>Jak długo.</strong> Twoje zaszyfrowane wpisy są usuwane najpóźniej 30 dni od ostatniego otwarcia gry. Losowy identyfikator techniczny zostaje w Google, dopóki nie dotkniesz <em>Usuń mój profil</em>, nawet jeśli tylko usuniesz aplikację; nic więcej nie jest już wtedy z nim powiązane. Telefon znajomego przechowuje to, co otrzymał, dopóki znajomy Cię nie usunie, a od wersji 1.0.21 nie dłużej niż 30 dni bez wieści od Ciebie.</p>
<p><em>Usuń mój profil</em> (w <em>Znajomych</em>; <em>Ustawienia → Usuń moje dane</em> też zaproponuje to na początku) usuwa Twoje dane z serwera, identyfikator techniczny oraz profil w telefonie i w kopii w chmurze; ze swoich kopii zapasowych Google usuwa je później, według własnego harmonogramu. <em>Zgłoś nick</em> otwiera wiadomość e-mail do nas.</p>

<h2 id="children">8. Dzieci</h2>
<p>Koselig to gra dla ogółu odbiorców od 16 lat; nie jest przeznaczona dla dzieci poniżej 16 lat, a reklamy w niej nie są ustawione jako skierowane do dzieci. Nie zbieramy świadomie danych dzieci poniżej 16 lat. Jeśli uważasz, że dziecko przekazało nam dane osobowe, napisz do nas, a je usuniemy.</p>

<h2 id="legal">9. Podstawy prawne</h2>
<ul>
<li><strong>Zgoda</strong> (art. 6 ust. 1 lit. a RODO) – reklamy spersonalizowane oraz zapisywanie lub odczytywanie informacji na urządzeniu na potrzeby reklam, gdy prawo wymaga zgody; w EOG, Wielkiej Brytanii i Szwajcarii także statystyki, raporty awarii i Remote Config.</li>
<li><strong>Umowa</strong> (art. 6 ust. 1 lit. b) – dostarczenie i przywrócenie zakupu; działanie funkcji <em>Znajomi</em>, którą włączasz z własnego wyboru.</li>
<li><strong>Prawnie uzasadniony interes</strong> (art. 6 ust. 1 lit. f) – reklamy niespersonalizowane, z których utrzymuje się gra, pomiar reklam i zapobieganie oszustwom; poza EOG, Wielką Brytanią i Szwajcarią statystyki, raporty awarii i Remote Config, by naprawiać i ulepszać grę; bezpieczeństwo <em>Znajomych</em> i rozpatrywanie zgłoszeń nicków; działanie naszej strony i zapytań, które wysyła do niej gra; odpowiedzi na Twoje e-maile.</li>
</ul>
<p>Nigdy nie musisz podawać nam danych: jeśli odmówisz zgody albo wyłączysz statystyki, gra działa tak samo; tylko <em>Znajomi</em> nie działają bez potrzebnych im danych.</p>

<h2 id="transfers">10. Kto otrzymuje dane i przekazywanie poza EOG</h2>
<p>Dane trafiają tylko do wymienionych tu dostawców: Google, Apple, GitHub, Cloudflare, a w przypadku reklam także do partnerów wymienionych w formularzu zgody Google. Ich warunki i polityki prywatności zobowiązują ich do ochrony Twoich danych co najmniej tak dobrze, jak opisuje to ta polityka. Wszystko, co wysyła gra, przechodzi przez szyfrowane połączenia.</p>
<p>Ci dostawcy mogą przetwarzać dane w <strong>USA</strong>. W przypadku Google LLC, GitHub, Inc. i Cloudflare, Inc. przekazywanie opiera się na EU–US Data Privacy Framework wraz z jego rozszerzeniem dla Wielkiej Brytanii i Swiss–US Data Privacy Framework (<a href="https://www.dataprivacyframework.gov/list" rel="noopener">dataprivacyframework.gov</a>); w przypadku Apple – na standardowych klauzulach umownych UE. Napisz do nas, a prześlemy kopię.</p>

<h2 id="retention">11. Jak długo przechowujemy dane</h2>
<ul>
<li>W telefonie – dopóki nie usuniesz aplikacji; w iCloud lub Google Play Games – dopóki nie usuniesz kopii.</li>
<li>Statystyki i raporty awarii – dopóki wersja gry, którą opisują, jest wspierana i porównujemy ją z nowszymi; potem je usuwamy.</li>
<li><em>Znajomi</em> – jak opisano w sekcji 7.</li>
<li>Dane reklamowe – Google przechowuje je według własnych zasad.</li>
<li>Twoje e-maile – tak długo, jak są nam potrzebne do odpowiedzi; na Twoją prośbę usuniemy je w ciągu 30 dni.</li>
</ul>

<h2 id="rights">12. Twoje prawa</h2>
<p>Zgodnie z RODO możesz żądać od nas dostępu do swoich danych, ich sprostowania, usunięcia (art. 17 RODO), ograniczenia przetwarzania i kopii w przenośnym formacie. Zgodę możesz wycofać w każdej chwili w <em>Ustawienia → Reklamy i dane</em> lub <em>Ustawienia → Statystyki</em>; nie wpływa to na to, co zostało zrobione wcześniej. Napisz na <a href="mailto:{EMAIL}">{EMAIL}</a>; odpowiadamy w ciągu miesiąca.</p>
<p><strong>Prawo sprzeciwu: tam, gdzie opieramy się na prawnie uzasadnionym interesie, możesz w każdej chwili wnieść sprzeciw. Sprzeciw wobec statystyk i raportów awarii wyrażasz, wyłączając Ustawienia → Statystyki; działa to od razu; w pozostałych sprawach napisz do nas.</strong></p>
<p>Statystyki i dane <em>Znajomych</em> nie są powiązane z Twoim imieniem, e-mailem, Apple ID ani kontem Google, dlatego na podstawie prośby e-mailem zwykle nie jesteśmy w stanie ich znaleźć (art. 11 RODO). Z tego powodu gra ma własne narzędzia: <em>Usuń mój profil</em>, <em>Zresetuj moje statystyki</em> i kroki na <a href="{R}pl/koselig/delete-data/">stronie o usuwaniu danych</a>. W sprawie danych reklamowych skorzystaj z narzędzi Google opisanych w sekcji 3.</p>
<p>Możesz też złożyć skargę do organu nadzorczego: w Polsce do <a href="https://uodo.gov.pl/" rel="noopener">Prezesa Urzędu Ochrony Danych Osobowych (UODO)</a> albo do organu w swoim kraju.</p>

<h2 id="changes">13. Zmiany i „Do Not Track”</h2>
<p>Jeśli gra zacznie robić z danymi coś nowego, zaktualizujemy tę stronę i jej datę, zanim zmiana trafi do aplikacji. Nasza strona nie śledzi odwiedzających, a gra nie jest przeglądarką, więc żadna z nich nie reaguje na sygnały „Do Not Track”; o swoich wyborach decydujesz w formularzu zgody, przełącznikiem statystyk i w ustawieniach telefonu.</p>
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
    s_del_p="Koselig nie ma kont. Postęp jest zapisany w telefonie i na Twoim własnym koncie iCloud (iPhone) lub Google Play Games (Android). Aby go usunąć, usuń aplikację i kopię w chmurze; jeśli korzystasz ze <em>Znajomych</em>, najpierw dotknij tam <em>Usuń mój profil</em>. <em>Ustawienia → Usuń moje dane</em> w grze otwiera <a href=\"{R}pl/koselig/delete-data/\">stronę o usuwaniu danych</a> ze wszystkimi krokami. <em>Statystyki</em> w ustawieniach wyłączają statystyki, a <em>Zresetuj moje statystyki</em> tuż obok usuwa to, co jeszcze jest w telefonie; już wysłane statystyki są usuwane tak, jak opisuje to <a href=\"{R}pl/koselig/privacy/#retention\">polityka prywatności</a>.",
    d_title="Usuwanie danych — Koselig",
    d_desc="Jak usunąć dane gry Koselig: aplikacja na telefonie, kopie w iCloud i Google Play Games, Znajomi, statystyki i raporty awarii, dane reklamowe.",
    d_h1="Usuwanie danych",
    d_sub="Koselig, Coffee Beans Studio",
    delete_html="""
<p><strong>Koselig</strong> nie ma kont, więc nie ma konta do usunięcia, a Twojego postępu nie przechowujemy na naszych serwerach. Poniżej opisujemy, gdzie są poszczególne dane i jak je usunąć. W grze otworzysz tę stronę przez <em>Ustawienia → Usuń moje dane</em>.</p>

<h2>W telefonie</h2>
<p>Postęp, zapisy, ustawienia, stan zakupu i odpowiedź w sprawie zgody na reklamy są zapisane w telefonie. <strong>Aby usunąć to wszystko, usuń aplikację</strong>:</p>
<ul>
<li><strong>iPhone:</strong> przytrzymaj ikonę Koselig → <em>Usuń aplikację</em> → <em>Usuń aplikację</em>.</li>
<li><strong>Android:</strong> przytrzymaj ikonę Koselig → <em>Informacje o aplikacji</em> → <em>Odinstaluj</em> (albo <em>Pamięć wewnętrzna i podręczna → Wyczyść pamięć wewnętrzną</em>, aby zostawić aplikację, ale skasować jej dane).</li>
</ul>
<p>Nie anuluje to zakupu „Pełna wersja bez reklam”: należy on do Twojego Apple ID lub konta Google i można go przywrócić.</p>
<h2>Kopia w iCloud (iPhone)</h2>
<p>Na iPhonie gra kopiuje Twój postęp do Twojego iCloud. Usunięcie aplikacji nie usuwa tej kopii, a my nie możemy usunąć jej za Ciebie. Aby zatrzymać kopiowanie, wyłącz Koselig w <em>Ustawienia → [Twoje imię] → iCloud → Pokaż wszystko</em>. Danymi swojego Apple ID możesz zarządzać i poprosić Apple o ich usunięcie na <a href="https://privacy.apple.com/" rel="noopener">privacy.apple.com</a>.</p>
<h2>Kopia w Google Play Games (Android)</h2>
<p>Jeśli logujesz się do Google Play Games, postęp jest też kopiowany do zapisanych gier na Twoim koncie Google. Nie możemy go usunąć za Ciebie. Możesz:</p>
<ul>
<li>usunąć dane Koselig w profilu Play Games: <a href="https://play.google.com/games/profile" rel="noopener">play.google.com/games/profile</a>;</li>
<li>zarządzać swoimi danymi na <a href="https://myaccount.google.com" rel="noopener">koncie Google</a>;</li>
<li>zatrzymać kopiowanie: wyloguj się z Google Play Games w telefonie albo się nie loguj.</li>
</ul>
<p>Jeśli Koselig jest nadal zainstalowana na tym lub innym urządzeniu z tym samym Apple ID lub kontem Google, to urządzenie znów skopiuje swój postęp do chmury – usuń aplikację także tam albo wyłącz na nim kopiowanie.</p>
<h2 id="friends">Znajomi</h2>
<p>Dotknij <em>Usuń mój profil</em> w <em>Znajomych</em> (jeśli masz profil, <em>Ustawienia → Usuń moje dane</em> zaproponuje to najpierw). Od razu usunięte zostaną Twoje dane <em>Znajomych</em> na serwerze, dane techniczne utworzone dla <em>Znajomych</em>, Twój profil i lista znajomych w telefonie oraz lista znajomych w kopii w chmurze – dzięki temu Twoje drugie urządzenie też o nich zapomni. Ze swoich kopii zapasowych Google usuwa dane później, według własnego harmonogramu. Postęp w grze zostaje, także naklejki od znajomych. Jeśli nie masz internetu, usuwanie zakończy się przy następnym uruchomieniu gry z dostępem do internetu.</p>
<p><strong>Dotknij „Usuń mój profil”, zanim usuniesz grę.</strong> Jeśli gra jest już usunięta, nie musisz jej instalować ponownie: Twoje zaszyfrowane wpisy w <em>Znajomych</em> zostaną usunięte najpóźniej 30 dni od ostatniego otwarcia gry. W Google zostaje tylko losowy identyfikator techniczny, z którym nic więcej nie jest powiązane. Nie możemy go znaleźć po Twoim e-mailu, bo nie jest powiązany ani z e-mailem, ani z Apple ID, ani z kontem Google (art. 11 RODO).</p>
<p>Aby usunąć jedną osobę, użyj <em>Usuń ze znajomych</em>. To, co jej telefon już otrzymał, zostaje na nim, dopóki ona Cię nie usunie, a od wersji 1.0.21 nie dłużej niż 30 dni bez wieści od Ciebie. Nie mamy dostępu do cudzych telefonów.</p>
<h2>Statystyki i raporty awarii</h2>
<p>Statystyki i raporty awarii (Google Firebase: Analytics i Crashlytics) nie są powiązane z Twoim imieniem ani e-mailem. Aby je zatrzymać, wyłącz <em>Statystyki</em> w ustawieniach gry (albo odmów w formularzu zgody, tam gdzie się pojawia). Przycisk <em>Zresetuj moje statystyki</em> tuż obok usuwa z telefonu statystyki i niewysłane raporty awarii, a nowe statystyki nie są już powiązane ze starymi. Już wysłane statystyki są usuwane tak, jak opisuje to <a href="{R}pl/koselig/privacy/#retention">polityka prywatności</a>.</p>
<p>Możesz też napisać na <a href="mailto:{EMAIL}?subject=Delete%20my%20data">{EMAIL}</a>; odpowiadamy w ciągu miesiąca. Statystyki nie są z Tobą powiązane, więc zwykle nie możemy ustalić, które dane są Twoje (art. 11 RODO); wtedy Ci o tym napiszemy.</p>
<h2>Dane reklamowe</h2>
<p>Reklamy w Koselig pochodzą z Google AdMob, a danymi reklamowymi dysponuje Google. Zgodę zmienisz w grze (<em>Ustawienia → Reklamy i dane</em>), identyfikator reklamowy Androida zresetujesz lub usuniesz w <em>Ustawienia → Prywatność → Reklamy</em>, a swoimi danymi zarządzasz w <a href="https://myadcenter.google.com/" rel="noopener">Moim centrum reklam</a> i w sekcji <a href="https://myaccount.google.com/data-and-privacy" rel="noopener">Dane i prywatność</a>.</p>
<h2>Wiadomości do nas</h2>
<p>Jeśli chcesz, żebyśmy usunęli Twoją korespondencję, napisz na <a href="mailto:{EMAIL}?subject=Delete%20my%20data">{EMAIL}</a> z tego samego adresu. Usuniemy ją w ciągu 30 dni i potwierdzimy.</p>
<p>Więcej szczegółów: <a href="{R}pl/koselig/privacy/">polityka prywatności</a>.</p>
""",
    nf_title="Nie znaleziono strony — Coffee Beans Studio",
    nf_h1="Ta strona zgasła jak świeca",
    nf_p="Adres może być błędny albo strona została przeniesiona.",
    nf_cta="Wróć do studia",
)

# ─────────────────────────────── ESPAÑOL ───────────────────────────────
# Термины игры — колонка «es» единого источника строк игры (teksty_gen.py в репозитории игры); правовые тексты — смысл английских без изменений.
L["es"] = dict(
    name="Español", short="ES", date="26 de diciembre de 2026",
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
<p>Esta política explica qué pasa con tus datos cuando juegas a <strong>Koselig</strong> en iPhone o Android y cuando visitas <strong>coffeebeansstudio.eu</strong>.</p>

<h2 id="who">Quiénes somos</h2>
<p>Koselig lo publica <strong>Coffee Beans Studio</strong>. El responsable del tratamiento de tus datos personales según el RGPD es <strong>Dzmitry Kurtsikau</strong>, persona física con residencia en Polonia («nosotros»). Dirección postal: {ADDRESS}. Para cualquier pregunta sobre privacidad, escríbenos a <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>

<h2 id="short">En resumen</h2>
<ul>
<li><strong>Koselig no tiene cuentas</strong>; nunca te pedimos tu nombre, tu correo ni tu teléfono.</li>
<li>Los únicos anuncios son <strong>vídeos que tú decides ver</strong> (Google AdMob).</li>
<li>Las estadísticas y los informes de fallos (Google Firebase) se desactivan en <em>Ajustes → Estadísticas</em>.</li>
<li><strong>Amigos</strong> es opcional, tiene cifrado de extremo a extremo y se guarda en la UE. No vendemos tus datos.</li>
</ul>

<h2 id="device">1. Tu teléfono y tu copia en la nube</h2>
<p>El juego guarda en tu teléfono el progreso, los ajustes, el estado de la compra y tu respuesta sobre el consentimiento publicitario; si usas <em>Amigos</em>, también tu perfil, tu lista de amigos y lo último que te enviaron. Al eliminar la aplicación se borra todo esto.</p>
<p>Para que puedas seguir en otro dispositivo, el juego copia estos datos (salvo tu respuesta sobre el consentimiento) en tu propia cuenta: en iPhone, en <strong>iCloud</strong> (Koselig no usa Game Center); en Android, en <strong>Google Play Games</strong>, si inicias sesión cuando el juego te lo propone. En ese caso, Google recibe también tu perfil de Play Games (nombre de jugador y avatar). Apple y Google guardan esa copia según sus propias políticas de privacidad; nosotros no podemos leerla.</p>

<h2 id="ads">2. Publicidad: Google AdMob</h2>
<p>Koselig solo muestra vídeos con recompensa que tú decides ver, de <strong>Google AdMob</strong>, sin otras redes publicitarias ni mediación. (Las versiones de Android hasta la 1.0.16 incluían además los SDK de Meta Audience Network y AppLovin, que podían conectarse con sus servidores al iniciar el juego; al actualizar el juego, desaparecen.)</p>
<p>Después del paso de consentimiento, el juego inicia el SDK de anuncios de Google y carga un vídeo por adelantado, así que Google puede recibir datos aunque nunca veas un anuncio: el ID de publicidad en Android (en iPhone, el IDFA, solo si permites el rastreo), otros identificadores del dispositivo, tu dirección IP (que indica tu ubicación aproximada), información del dispositivo y de la aplicación y cómo interactúas con los anuncios. Google, como responsable independiente, y los socios publicitarios que aparecen en el formulario de consentimiento de Google usan estos datos para mostrar y medir anuncios y prevenir el fraude, y para personalizarlos solo con tu consentimiento, cuando sea necesario. Google y sus socios pueden recopilar a lo largo del tiempo información sobre lo que haces en otras aplicaciones y sitios web. En Android, Google también puede usar las funciones publicitarias de Privacy Sandbox, que puedes desactivar en los ajustes de privacidad de anuncios del teléfono. Consulta <a href="https://policies.google.com/technologies/partner-sites" rel="noopener">cómo utiliza Google la información de las aplicaciones que usan sus servicios</a> y la <a href="https://policies.google.com/privacy" rel="noopener">Política de privacidad de Google</a>.</p>

<h2 id="consent">3. Tus opciones</h2>
<p>En el EEE, el Reino Unido y Suiza, el formulario de consentimiento de Google (User Messaging Platform) aparece antes de cualquier anuncio o estadística; puedes cambiar tu respuesta cuando quieras en <em>Ajustes → Anuncios y datos</em>. En iPhone, el juego te pide una sola vez permiso para rastrearte (App Tracking Transparency); puedes cambiarlo en iOS, en <em>Ajustes → Privacidad y seguridad → Rastreo</em>. En Android puedes restablecer o eliminar tu ID de publicidad en <em>Ajustes → Privacidad → Anuncios</em>.</p>

<h2 id="firebase">4. Estadísticas del juego e informes de fallos: Google Firebase</h2>
<p>Usamos <strong>Google Analytics for Firebase</strong>, <strong>Firebase Crashlytics</strong> y <strong>Firebase Remote Config</strong>. Google los gestiona por cuenta nuestra, como encargado del tratamiento, y guarda una copia de las estadísticas para nuestros informes en <strong>Google BigQuery</strong>. Los usamos para ver qué niveles son demasiado difíciles o demasiado fáciles, corregir fallos y arranques lentos y cambiar ajustes del juego sin actualizarlo.</p>
<p><strong>Qué se envía:</strong> eventos del juego (niveles empezados, superados, abandonados u omitidos, movimientos y tiempo, pistas, vídeos con recompensa y los ingresos publicitarios que AdMob indica por ellos, la compra, ventanas, consejos y recordatorios, acciones de <em>Amigos</em> sin apodos); tiempos de arranque y de carga y errores; un identificador aleatorio de la aplicación creado por Firebase; modelo del dispositivo, chip gráfico, sistema operativo, versión de la aplicación, idioma, país y zona horaria; tras un fallo, un informe del fallo. Las estadísticas nunca contienen tu nombre, tu correo, tu apodo ni identificadores publicitarios (la recogida del ID de publicidad, el IDFA y el IDFV está desactivada para ellas).</p>
<p><strong>Cuándo:</strong> no se envía nada a Firebase antes de terminar el paso de consentimiento. En el EEE, el Reino Unido y Suiza, las estadísticas y los informes de fallos solo se activan si das tu consentimiento en el formulario; en el resto del mundo están activados por defecto, sobre la base de nuestro interés legítimo. En todas partes, <em>Ajustes → Estadísticas</em> los desactiva, y esa elección tiene prioridad. <em>Restablecer mis estadísticas</em>, justo al lado, borra lo que aún no se ha enviado desde tu teléfono, y las nuevas estadísticas ya no se vinculan con las anteriores.</p>

<h2 id="purchases">5. La compra</h2>
<p>La compra opcional «Versión completa sin anuncios» («Edición de Coleccionista» desde la versión 1.0.20) la procesan íntegramente Apple o Google. Nunca vemos tu nombre ni tus datos de pago; la tienda solo le indica al juego que la tienes.</p>

<h2 id="website">6. Recordatorios, nuestro sitio web y lo que no hacemos</h2>
<p><strong>Los recordatorios</strong> los programa el juego en tu teléfono, solo si los permites; no se crea ningún token push. Cuando el juego se inicia o vuelves a él, pregunta a <strong>nuestro sitio web</strong> la fecha y la hora actuales y si hay una versión nueva; con los recordatorios activados, tu teléfono también puede comprobar si hay una versión nueva aproximadamente una vez al día. Estas solicitudes no contienen datos del juego ni identificadores, pero, como cualquier visita a un sitio web, muestran tu dirección IP a nuestros proveedores de alojamiento.</p>
<p><strong>Este sitio web</strong> no usa cookies, ni analítica, ni fuentes o scripts de terceros. Está alojado en GitHub Pages (GitHub, Inc.) y llega a ti a través de Cloudflare. GitHub y Cloudflare pueden guardar tu dirección IP y datos técnicos de las solicitudes en los registros del servidor para la entrega y la seguridad (<a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement" rel="noopener">Declaración de privacidad de GitHub</a>, <a href="https://www.cloudflare.com/privacypolicy/" rel="noopener">Política de privacidad de Cloudflare</a>).</p>
<p><strong>No</strong> te rastreamos en aplicaciones ni sitios web de otras empresas, no accedemos a tus contactos, fotos, cámara, micrófono ni ubicación precisa, y no vendemos tus datos personales.</p>

<h2 id="friends">7. Amigos</h2>
<p><em>Amigos</em> permanece desactivado hasta que crees un perfil con un apodo inventado por ti. Los amigos se añaden por invitación, así que envíala solo a la persona que quieres invitar. El juego lee el portapapeles solo cuando tocas el botón de pegar.</p>
<p><strong>Lo que ven tus amigos y lo que guarda el servidor:</strong> tu apodo y tu héroe (con el traje «Luciérnaga» si tienes la versión completa), los niveles completados, las estrellas, las pegatinas (también las que te faltan, para que tus amigos puedan regalártelas), la fecha de tu última victoria y los regalos y bromas que envías. Todo esto está <strong>cifrado de extremo a extremo</strong> y se guarda en servidores de Google en la UE: solo tus amigos pueden leerlo; ni nosotros ni Google podemos hacerlo.</p>
<p><strong>Datos técnicos.</strong> Para que <em>Amigos</em> funcione y sea seguro, Google, como encargado del tratamiento por cuenta nuestra, trata además tu dirección IP, un identificador técnico aleatorio sin nombre ni correo asociado e información de la aplicación y del dispositivo, también en EE. UU.; en iPhone, Apple recibe una parte. No se usan para anuncios ni estadísticas.</p>
<p><strong>Cuánto tiempo.</strong> Tus registros cifrados se borran como muy tarde 30 días después de la última vez que abriste el juego. Aunque elimines la aplicación, el identificador técnico aleatorio se queda en Google hasta que toques <em>Borrar mi perfil</em>; para entonces ya no tiene nada más asociado. El teléfono de un amigo conserva lo que recibió hasta que te quite de su lista; desde la versión 1.0.21, como máximo 30 días si no recibe noticias tuyas.</p>
<p><em>Borrar mi perfil</em> (en <em>Amigos</em>, o primero en <em>Ajustes → Borrar mis datos</em>) borra tus datos del servidor, el identificador técnico y tu perfil en el teléfono y en tu copia en la nube; Google los elimina de sus copias de seguridad más tarde, según su propio calendario. <em>Denunciar el apodo</em> abre un correo dirigido a nosotros.</p>

<h2 id="children">8. Niños</h2>
<p>Koselig es un juego para el público general a partir de 16 años; no está pensado para menores de 16 y sus anuncios no están configurados como dirigidos a niños. No recogemos a sabiendas datos de menores de 16 años. Si crees que un menor nos ha dado datos personales, escríbenos y los borraremos.</p>

<h2 id="legal">9. Bases jurídicas</h2>
<ul>
<li><strong>Consentimiento</strong> (art. 6.1.a del RGPD): anuncios personalizados y almacenamiento o lectura de información en tu dispositivo para anuncios cuando la ley exige consentimiento; en el EEE, el Reino Unido y Suiza, también estadísticas, informes de fallos y Remote Config.</li>
<li><strong>Contrato</strong> (art. 6.1.b): entregar y restaurar la compra; hacer funcionar <em>Amigos</em>, que activas tú.</li>
<li><strong>Interés legítimo</strong> (art. 6.1.f): anuncios no personalizados que financian el juego, medición de anuncios y prevención del fraude; fuera del EEE, el Reino Unido y Suiza, estadísticas, informes de fallos y Remote Config para corregir y mejorar el juego; la seguridad de <em>Amigos</em> y la gestión de denuncias de apodos; el funcionamiento de nuestro sitio web y de las solicitudes del juego a él; responder a tus correos.</li>
</ul>
<p>Nunca estás obligado a darnos datos: si rechazas el consentimiento o desactivas las estadísticas, el juego funciona igual; solo <em>Amigos</em> no puede funcionar sin sus datos.</p>

<h2 id="transfers">10. Quién recibe los datos y transferencias fuera del EEE</h2>
<p>Los datos solo llegan a los proveedores mencionados aquí: Google, Apple, GitHub, Cloudflare y, para los anuncios, los socios que aparecen en el formulario de consentimiento de Google. Sus condiciones y políticas de privacidad les obligan a proteger tus datos al menos con el nivel que describe esta política. Todo lo que envía el juego viaja por conexiones cifradas.</p>
<p>Estos proveedores pueden tratar datos en <strong>EE. UU.</strong> Para Google LLC, GitHub, Inc. y Cloudflare, Inc., estas transferencias se basan en el EU–US Data Privacy Framework, con su extensión para el Reino Unido y el Swiss–US Data Privacy Framework (<a href="https://www.dataprivacyframework.gov/list" rel="noopener">dataprivacyframework.gov</a>); para Apple, en las cláusulas contractuales tipo de la UE. Escríbenos y te enviaremos una copia de esas cláusulas.</p>

<h2 id="retention">11. Cuánto tiempo se conservan los datos</h2>
<ul>
<li>En tu teléfono, hasta que elimines la aplicación; en iCloud o Google Play Games, hasta que borres la copia.</li>
<li>Estadísticas e informes de fallos: mientras la versión del juego que miden tenga soporte y la comparemos con versiones más nuevas; después los borramos.</li>
<li><em>Amigos</em>: como se describe en la sección 7.</li>
<li>Datos publicitarios: Google los conserva según sus propias políticas.</li>
<li>Tus correos: el tiempo necesario para responderte; si nos lo pides, los borramos en un plazo de 30 días.</li>
</ul>

<h2 id="rights">12. Tus derechos</h2>
<p>Según el RGPD puedes pedirnos acceso a tus datos, su rectificación, su supresión (art. 17 del RGPD), la limitación del tratamiento y una copia en formato portable. Puedes retirar tu consentimiento en cualquier momento en <em>Ajustes → Anuncios y datos</em> o <em>Ajustes → Estadísticas</em>; esto no afecta a lo que se hizo antes. Escríbenos a <a href="mailto:{EMAIL}">{EMAIL}</a>; respondemos en un plazo de un mes.</p>
<p><strong>Derecho de oposición: cuando nos basamos en el interés legítimo, puedes oponerte en cualquier momento. Para las estadísticas y los informes de fallos, desactivar Ajustes → Estadísticas equivale a oponerte, con efecto inmediato; para todo lo demás, escríbenos.</strong></p>
<p>Las estadísticas y los datos de <em>Amigos</em> no están vinculados a tu nombre, tu correo, tu Apple ID ni tu cuenta de Google, así que normalmente no podemos encontrarlos a partir de una solicitud por correo (art. 11 del RGPD). Por eso el juego tiene sus propias herramientas: <em>Borrar mi perfil</em>, <em>Restablecer mis estadísticas</em> y los pasos de la <a href="{R}es/koselig/delete-data/">página de eliminación de datos</a>. Para los datos publicitarios, usa las opciones descritas en la sección 3.</p>
<p>También puedes presentar una reclamación ante una autoridad de control: en Polonia, el <a href="https://uodo.gov.pl/" rel="noopener">Presidente de la Oficina de Protección de Datos Personales (UODO)</a>, o la autoridad de tu país.</p>

<h2 id="changes">13. Cambios y «Do Not Track»</h2>
<p>Si el juego empieza a hacer algo nuevo con los datos, actualizaremos esta página y su fecha antes de que el cambio llegue a la aplicación. Nuestro sitio web no rastrea a sus visitantes y el juego no es un navegador, así que ninguno de los dos responde a las señales «Do Not Track»; tus opciones son el formulario de consentimiento, el interruptor de estadísticas y los ajustes de tu teléfono.</p>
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
    s_del_p="Koselig no tiene cuentas. El progreso se guarda en tu teléfono y en tu propia cuenta de iCloud (iPhone) o de Google Play Games (Android). Para borrarlo, elimina la aplicación y la copia en la nube; si usas <em>Amigos</em>, toca primero allí <em>Borrar mi perfil</em>. <em>Ajustes → Borrar mis datos</em> en el juego abre la <a href=\"{R}es/koselig/delete-data/\">página de eliminación de datos</a> con todos los pasos. <em>Estadísticas</em> en los ajustes desactiva las estadísticas, y <em>Restablecer mis estadísticas</em>, justo al lado, borra lo que aún queda en tu teléfono; las estadísticas ya enviadas se borran como se describe en la <a href=\"{R}es/koselig/privacy/#retention\">política de privacidad</a>.",
    # delete data
    d_title="Eliminar tus datos — Koselig",
    d_desc="Cómo eliminar los datos del juego Koselig: la aplicación en el teléfono, las copias en iCloud y Google Play Games, Amigos, las estadísticas y los informes de fallos, los datos publicitarios.",
    d_h1="Eliminar tus datos",
    d_sub="Koselig, de Coffee Beans Studio",
    delete_html="""
<p><strong>Koselig</strong> no tiene cuentas, así que no hay ninguna cuenta que eliminar, y no guardamos tu progreso en nuestros servidores. Aquí tienes dónde se guarda cada tipo de datos y cómo borrarlo. En el juego, <em>Ajustes → Borrar mis datos</em> abre esta página.</p>

<h2>En tu teléfono</h2>
<p>El progreso, las partidas guardadas, los ajustes, el estado de la compra y tu respuesta sobre el consentimiento publicitario se guardan en tu teléfono. <strong>Para borrarlo todo, elimina la aplicación</strong>:</p>
<ul>
<li><strong>iPhone:</strong> mantén el dedo sobre el icono de Koselig → <em>Eliminar app</em> → <em>Eliminar app</em>.</li>
<li><strong>Android:</strong> mantén el dedo sobre el icono de Koselig → <em>Información de la app</em> → <em>Desinstalar</em> (o <em>Almacenamiento y caché → Borrar almacenamiento</em> para conservar la aplicación y borrar sus datos).</li>
</ul>
<p>Esto no cancela la compra «Versión completa sin anuncios»: pertenece a tu Apple ID o a tu cuenta de Google y se puede restaurar.</p>
<h2>Copia en iCloud (iPhone)</h2>
<p>En iPhone, el juego copia tu progreso en tu propio iCloud. Eliminar la aplicación no borra esta copia, y nosotros no podemos borrarla por ti. Para detener la copia, desactiva Koselig en <em>Ajustes → [tu nombre] → iCloud → Ver todo</em>. Puedes gestionar los datos de tu Apple ID y pedir a Apple que los borre en <a href="https://privacy.apple.com/" rel="noopener">privacy.apple.com</a>.</p>
<h2>Copia en Google Play Games (Android)</h2>
<p>Si has iniciado sesión en Google Play Games, tu progreso también se copia en Juegos guardados de tu cuenta de Google. No podemos borrarlo por ti. Puedes:</p>
<ul>
<li>borrar los datos de Koselig en tu perfil de Play Games: <a href="https://play.google.com/games/profile" rel="noopener">play.google.com/games/profile</a>;</li>
<li>gestionar tus datos en tu <a href="https://myaccount.google.com" rel="noopener">cuenta de Google</a>;</li>
<li>detener la copia: cierra sesión en Google Play Games en tu teléfono o no la inicies.</li>
</ul>
<p>Si Koselig sigue instalado en este u otro dispositivo con el mismo Apple ID o la misma cuenta de Google, ese dispositivo vuelve a copiar su progreso en la nube: elimina allí también la aplicación o detén la copia en él.</p>
<h2 id="friends">Amigos</h2>
<p>Toca <em>Borrar mi perfil</em> en <em>Amigos</em> (si tienes un perfil, <em>Ajustes → Borrar mis datos</em> te lo ofrece primero). Se borran al momento tus datos de <em>Amigos</em> en el servidor, los datos técnicos creados para <em>Amigos</em>, tu perfil y tu lista de amigos en el teléfono y tus amigos en la copia en la nube, así que tu otro dispositivo también los olvida. Google elimina los datos de sus copias de seguridad más tarde, según su propio calendario. Tu progreso en el juego se conserva, incluidas las pegatinas de tus amigos. Si no tienes conexión, el borrado termina la próxima vez que abras el juego con internet.</p>
<p><strong>Toca Borrar mi perfil antes de eliminar el juego.</strong> Si ya lo has eliminado, no hace falta reinstalarlo: tus registros cifrados de <em>Amigos</em> se borran como muy tarde 30 días después de la última vez que abriste el juego. Solo queda en Google un identificador técnico aleatorio sin nada más asociado. No podemos encontrarlo a partir de tu correo, porque no está vinculado a tu correo, a tu Apple ID ni a tu cuenta de Google (artículo 11 del RGPD).</p>
<p>Para quitar a una sola persona, usa <em>Quitar de amigos</em>. Lo que su teléfono ya ha recibido se queda allí hasta que te quite de su lista; desde la versión 1.0.21, como máximo 30 días si no recibe noticias tuyas. No tenemos acceso al teléfono de nadie.</p>
<h2>Estadísticas e informes de fallos</h2>
<p>Las estadísticas y los informes de fallos (Google Firebase: Analytics y Crashlytics) no están vinculados a tu nombre ni a tu correo. Para detenerlos, desactiva <em>Estadísticas</em> en los ajustes del juego (o recházalos en el formulario de consentimiento, si se te muestra). <em>Restablecer mis estadísticas</em>, justo al lado, borra las estadísticas y los informes de fallos sin enviar de tu teléfono, y las nuevas estadísticas ya no se vinculan con las anteriores. Las estadísticas ya enviadas se borran como se describe en la <a href="{R}es/koselig/privacy/#retention">política de privacidad</a>.</p>
<p>También puedes escribirnos a <a href="mailto:{EMAIL}?subject=Delete%20my%20data">{EMAIL}</a>; respondemos en un plazo de un mes. Como las estadísticas no están vinculadas a ti, normalmente no podemos saber qué datos son tuyos (artículo 11 del RGPD); si es así, te lo diremos.</p>
<h2>Datos publicitarios</h2>
<p>Los anuncios de Koselig vienen de Google AdMob, y Google controla los datos publicitarios. Puedes cambiar tu consentimiento en el juego (<em>Ajustes → Anuncios y datos</em>), restablecer o eliminar tu ID de publicidad de Android (<em>Ajustes → Privacidad → Anuncios</em>) y gestionar tus datos en <a href="https://myadcenter.google.com/" rel="noopener">Mi centro de anuncios</a> y <a href="https://myaccount.google.com/data-and-privacy" rel="noopener">Datos y privacidad de Google</a>.</p>
<h2>Correos que nos enviaste</h2>
<p>Para que borremos tus mensajes, escríbenos a <a href="mailto:{EMAIL}?subject=Delete%20my%20data">{EMAIL}</a> desde la misma dirección. Los borraremos en un plazo de 30 días y te lo confirmaremos.</p>
<p>Más detalles: <a href="{R}es/koselig/privacy/">Política de privacidad</a>.</p>
""",
    nf_title="Página no encontrada — Coffee Beans Studio",
    nf_h1="Esta página se apagó como una vela",
    nf_p="Puede que la dirección esté mal escrita o que la página se haya movido.",
    nf_cta="Volver al estudio",
)

# ─────────────────────────────── DEUTSCH ───────────────────────────────
# Термины игры — колонка «de» единого источника строк игры (teksty_gen.py в репозитории игры); правовые тексты — смысл английских без изменений.
L["de"] = dict(
    name="Deutsch", short="DE", date="26. Dezember 2026",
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
<p>In dieser Datenschutzerklärung steht, was mit deinen Daten passiert, wenn du <strong>Koselig</strong> auf dem iPhone oder unter Android spielst und wenn du <strong>coffeebeansstudio.eu</strong> besuchst.</p>

<h2 id="who">Wer wir sind</h2>
<p>Koselig wird von <strong>Coffee Beans Studio</strong> herausgegeben. Verantwortlicher für deine personenbezogenen Daten im Sinne der DSGVO ist <strong>Dzmitry Kurtsikau</strong>, eine Privatperson in Polen („wir“, „uns“). Postanschrift: {ADDRESS}. Bei Fragen zum Datenschutz schreib uns an <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>

<h2 id="short">Das Wichtigste in Kürze</h2>
<ul>
<li><strong>Keine Koselig-Konten</strong>; wir fragen nie nach deinem Namen, deiner E-Mail-Adresse oder Telefonnummer.</li>
<li>Werbung gibt es nur als <strong>Videos, die du dir freiwillig ansiehst</strong> (Google AdMob).</li>
<li>Statistik und Absturzberichte (Google Firebase) kannst du unter <em>Einstellungen → Statistik</em> ausschalten.</li>
<li>Die Funktion <strong>Freunde</strong> ist freiwillig, Ende-zu-Ende-verschlüsselt und in der EU gespeichert. Wir verkaufen deine Daten nicht.</li>
</ul>

<h2 id="device">1. Dein Handy und deine Cloud-Kopie</h2>
<p>Das Spiel speichert auf deinem Handy deinen Fortschritt, die Einstellungen, den Kaufstatus und deine Antwort zur Werbe-Einwilligung; wenn du <em>Freunde</em> nutzt, auch dein Profil, deine Freundesliste und das, was deine Freunde dir zuletzt geschickt haben. Wenn du die App löschst, ist all das weg.</p>
<p>Damit du auf einem anderen Gerät weiterspielen kannst, kopiert das Spiel diese Daten (außer deiner Antwort zur Einwilligung) in dein eigenes Konto: auf dem iPhone in <strong>iCloud</strong> (Koselig nutzt kein Game Center), unter Android in <strong>Google Play Games</strong>, falls du dich dort anmeldest, wenn das Spiel dich danach fragt. Dann erhält Google auch dein Play-Games-Profil (Spielername und Avatar). Apple und Google bewahren die Kopie nach ihren eigenen Datenschutzbestimmungen auf; wir können sie nicht lesen.</p>

<h2 id="ads">2. Werbung: Google AdMob</h2>
<p>Koselig zeigt nur Belohnungsvideos, die du dir freiwillig ansiehst – ausschließlich von <strong>Google AdMob</strong>, ohne andere Werbenetzwerke und ohne Mediation. (Android-Versionen bis einschließlich 1.0.16 enthielten außerdem die SDKs von Meta Audience Network und AppLovin, die beim Start ihre Server kontaktieren konnten; ein Update entfernt sie.)</p>
<p>Nach dem Einwilligungsschritt startet das Spiel das Werbe-SDK von Google und lädt vorab ein Video. Deshalb kann Google Daten erhalten, auch wenn du nie Werbung ansiehst: die Werbe-ID unter Android (auf dem iPhone die IDFA, nur wenn du Tracking erlaubst), weitere Gerätekennungen, deine IP-Adresse (ungefährer Standort), Angaben zu Gerät und App sowie deine Interaktionen mit Werbung. Google (als eigenständiger Verantwortlicher) und die Werbepartner, die im Einwilligungsformular von Google aufgeführt sind, nutzen diese Daten, um Werbung auszuliefern und zu messen und um Betrug zu verhindern; für personalisierte Werbung nutzen sie sie nur mit deiner Einwilligung, wo eine erforderlich ist. Google und seine Partner können über längere Zeit Informationen darüber sammeln, was du in anderen Apps und auf anderen Websites tust. Unter Android kann Google auch die Werbefunktionen der Privacy Sandbox nutzen; du kannst sie in den Werbe-Datenschutzeinstellungen deines Handys ausschalten. Mehr dazu: <a href="https://policies.google.com/technologies/partner-sites" rel="noopener">wie Google Daten von Apps verwendet, die Google-Dienste nutzen</a>, und die <a href="https://policies.google.com/privacy" rel="noopener">Datenschutzerklärung von Google</a>.</p>

<h2 id="consent">3. Deine Wahl</h2>
<p>Im EWR, im Vereinigten Königreich und in der Schweiz erscheint das Einwilligungsformular von Google (User Messaging Platform), bevor es Werbung oder Statistik gibt; deine Antwort kannst du jederzeit unter <em>Einstellungen → Werbung &amp; Daten</em> ändern. Auf dem iPhone fragt das Spiel einmal nach der Erlaubnis zum Tracking (App Tracking Transparency); ändern kannst du sie in iOS unter <em>Einstellungen → Datenschutz &amp; Sicherheit → Tracking</em>. Unter Android kannst du deine Werbe-ID unter <em>Einstellungen → Datenschutz → Werbung</em> zurücksetzen oder löschen.</p>

<h2 id="firebase">4. Spielstatistik und Absturzberichte: Google Firebase</h2>
<p>Wir nutzen <strong>Google Analytics for Firebase</strong>, <strong>Firebase Crashlytics</strong> und <strong>Firebase Remote Config</strong>. Google betreibt sie in unserem Auftrag als Auftragsverarbeiter und bewahrt für unsere Auswertungen eine Kopie der Statistik in <strong>Google BigQuery</strong> auf. Wir nutzen sie, um zu sehen, welche Levels zu schwer oder zu leicht sind, um Abstürze und langsame Starts zu beheben und um Spieleinstellungen ohne Update zu ändern.</p>
<p><strong>Was gesendet wird:</strong> Ereignisse im Spiel (begonnene, gewonnene, verlassene oder übersprungene Levels, Züge und Zeit, Tipps, Belohnungsvideos und die Werbeeinnahmen, die AdMob dafür meldet, der Kauf, Fenster, Hinweise und Erinnerungen, Aktionen in <em>Freunde</em> (ohne Spitznamen)); Start- und Ladezeiten und Fehler; eine zufällige App-Kennung, die Firebase erzeugt; Gerätemodell, Grafikchip, Betriebssystem, App-Version, Sprache, Land und Zeitzone; nach einem Absturz ein Absturzbericht. Die Statistik enthält nie deinen Namen, deine E-Mail-Adresse, deinen Spitznamen oder Werbe-IDs (die Erfassung von Werbe-ID, IDFA und IDFV ist dafür ausgeschaltet).</p>
<p><strong>Wann:</strong> Vor dem Ende des Einwilligungsschritts wird nichts an Firebase gesendet. Im EWR, im Vereinigten Königreich und in der Schweiz sind Statistik und Absturzberichte nur an, wenn du im Einwilligungsformular zustimmst; anderswo sind sie standardmäßig an, auf Grundlage unseres berechtigten Interesses. Überall kannst du sie unter <em>Einstellungen → Statistik</em> ausschalten, und diese Wahl hat Vorrang. <em>Meine Statistik zurücksetzen</em> direkt daneben löscht, was noch auf deinem Handy auf das Senden wartet; neue Statistik ist danach nicht mehr mit der alten verknüpft.</p>

<h2 id="purchases">5. Der Kauf</h2>
<p>Der optionale Kauf „Vollversion ohne Werbung“ (ab Version 1.0.20 „Sammleredition“) wird vollständig über Apple oder Google abgewickelt. Deinen Namen und deine Zahlungsdaten sehen wir nie; das Spiel erfährt vom Store nur, dass sie dir gehört.</p>

<h2 id="website">6. Erinnerungen, unsere Website und was wir nicht tun</h2>
<p><strong>Erinnerungen</strong> stellt das Spiel selbst auf deinem Handy ein, und nur, wenn du sie erlaubst; ein Push-Token wird nicht erstellt. Wenn das Spiel startet oder du zurückkehrst, fragt es <strong>unsere Website</strong> nach dem aktuellen Datum und der Uhrzeit und ob es eine neue Version gibt; bei eingeschalteten Erinnerungen kann dein Handy etwa einmal am Tag auch selbst prüfen, ob es eine neue Version gibt. Diese Anfragen enthalten keine Spieldaten und keine Kennungen, übermitteln aber, wie jeder Website-Besuch, deine IP-Adresse an unsere Hosting-Anbieter.</p>
<p><strong>Diese Website</strong> verwendet keine Cookies, keine Analysetools und keine Schriften oder Skripte von Dritten. Sie wird auf GitHub Pages (GitHub, Inc.) gehostet und über Cloudflare ausgeliefert; dabei können deine IP-Adresse und technische Daten der Anfragen zur Auslieferung und aus Sicherheitsgründen in Server-Logs gespeichert werden (<a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement" rel="noopener">Datenschutzerklärung von GitHub</a>, <a href="https://www.cloudflare.com/privacypolicy/" rel="noopener">Datenschutzrichtlinie von Cloudflare</a>).</p>
<p><strong>Wir</strong> verfolgen dich nicht über Apps und Websites anderer Unternehmen hinweg, greifen nicht auf deine Kontakte, deine Fotos, deine Kamera, dein Mikrofon oder deinen genauen Standort zu und verkaufen deine personenbezogenen Daten nicht.</p>

<h2 id="friends">7. Freunde</h2>
<p><em>Freunde</em> bleibt ausgeschaltet, bis du ein Profil mit einem selbst ausgedachten Spitznamen anlegst. Freunde kommen per Einladung dazu; schick die Einladung also nur an die Person, die du einladen willst. Das Spiel liest die Zwischenablage nur, wenn du auf „Einfügen“ tippst.</p>
<p><strong>Was deine Freunde sehen und was der Server speichert:</strong> dein Spitzname und dein Held (im Outfit „Glühwürmchen“, wenn du die Vollversion hast), geschaffte Levels, Sterne, Sticker (auch die, die dir noch fehlen, damit Freunde sie dir schenken können), das Datum deines letzten Siegs sowie die Geschenke und Streiche, die du verschickst. Das alles ist <strong>Ende-zu-Ende-verschlüsselt</strong> und liegt auf Servern von Google in der EU: Nur deine Freunde können es lesen, weder wir noch Google.</p>
<p><strong>Technische Daten.</strong> Damit <em>Freunde</em> funktioniert und sicher bleibt, verarbeitet Google als unser Auftragsverarbeiter außerdem deine IP-Adresse, eine zufällige technische Kennung ohne Namen oder E-Mail-Adresse sowie Angaben zu App und Gerät, auch in den USA; auf dem iPhone erhält Apple einen Teil davon. Für Werbung oder Statistik werden sie nicht genutzt.</p>
<p><strong>Wie lange.</strong> Deine verschlüsselten Einträge werden spätestens 30 Tage nach dem letzten Öffnen des Spiels gelöscht. Die zufällige technische Kennung bleibt bei Google, bis du auf <em>Mein Profil löschen</em> tippst – auch wenn du nur die App löschst; an ihr hängt dann aber nichts anderes mehr. Das Handy eines Freundes behält, was es erhalten hat, bis er dich entfernt – ab Version 1.0.21 aber höchstens 30 Tage lang, wenn von dir nichts Neues kommt.</p>
<p><em>Mein Profil löschen</em> (in <em>Freunde</em> oder als erster Schritt unter <em>Einstellungen → Meine Daten löschen</em>) löscht deine Daten auf dem Server, die technische Kennung und dein Profil auf dem Handy und in deiner Cloud-Kopie; aus seinen Sicherungskopien entfernt Google sie später nach eigenem Zeitplan. <em>Spitznamen melden</em> öffnet eine E-Mail an uns.</p>

<h2 id="children">8. Kinder</h2>
<p>Koselig ist ein Spiel für ein allgemeines Publikum ab 16 Jahren; es ist nicht für Kinder unter 16 gedacht, und seine Werbung ist nicht für Kinder als Zielgruppe eingestellt. Wir erheben nicht wissentlich Daten von Kindern unter 16 Jahren. Wenn du glaubst, dass uns ein Kind personenbezogene Daten gegeben hat, schreib uns, und wir löschen sie.</p>

<h2 id="legal">9. Rechtsgrundlagen</h2>
<ul>
<li><strong>Einwilligung</strong> (Art. 6 Abs. 1 lit. a DSGVO) – personalisierte Werbung sowie das Speichern oder Auslesen von Informationen auf deinem Gerät für Werbung, wo das Gesetz eine Einwilligung verlangt; im EWR, im Vereinigten Königreich und in der Schweiz auch Statistik, Absturzberichte und Remote Config.</li>
<li><strong>Vertrag</strong> (Art. 6 Abs. 1 lit. b) – den Kauf bereitstellen und wiederherstellen; die Funktion <em>Freunde</em> betreiben, die du selbst einschaltest.</li>
<li><strong>Berechtigte Interessen</strong> (Art. 6 Abs. 1 lit. f) – nicht personalisierte Werbung, die das Spiel finanziert, Werbemessung und Betrugsvermeidung; außerhalb des EWR, des Vereinigten Königreichs und der Schweiz Statistik, Absturzberichte und Remote Config, um das Spiel zu reparieren und zu verbessern; die Sicherheit von <em>Freunde</em> und die Bearbeitung von Meldungen zu Spitznamen; der Betrieb unserer Website und die Beantwortung der Anfragen des Spiels an sie; Antworten auf deine E-Mails.</li>
</ul>
<p>Du musst uns nie Daten geben: Wenn du die Einwilligung ablehnst oder die Statistik ausschaltest, funktioniert das Spiel genauso; nur <em>Freunde</em> funktioniert nicht ohne die dafür nötigen Daten.</p>

<h2 id="transfers">10. Wer Daten erhält und Übermittlungen in Länder außerhalb des EWR</h2>
<p>Daten gehen nur an die hier genannten Anbieter: Google, Apple, GitHub, Cloudflare und bei Werbung an die Partner, die im Einwilligungsformular von Google aufgeführt sind. Ihre Bedingungen und Datenschutzrichtlinien verpflichten sie, deine Daten mindestens so gut zu schützen, wie es diese Erklärung beschreibt. Alles, was das Spiel sendet, läuft über verschlüsselte Verbindungen.</p>
<p>Diese Anbieter können Daten in den <strong>USA</strong> verarbeiten. Für Google LLC, GitHub, Inc. und Cloudflare, Inc. stützt sich das auf das EU–US Data Privacy Framework samt UK-Erweiterung sowie auf das Swiss–US Data Privacy Framework (<a href="https://www.dataprivacyframework.gov/list" rel="noopener">dataprivacyframework.gov</a>); für Apple auf die Standardvertragsklauseln der EU. Schreib uns, und wir schicken dir eine Kopie dieser Klauseln.</p>

<h2 id="retention">11. Wie lange Daten gespeichert werden</h2>
<ul>
<li>Auf deinem Handy – bis du die App löschst; in iCloud oder Google Play Games – bis du die Kopie löschst.</li>
<li>Statistik und Absturzberichte – solange die Spielversion, die sie messen, unterstützt wird und wir diese Version mit neueren vergleichen; danach löschen wir sie.</li>
<li><em>Freunde</em> – wie in Abschnitt 7 beschrieben.</li>
<li>Werbedaten – Google speichert sie nach seinen eigenen Richtlinien.</li>
<li>Deine E-Mails – so lange, wie wir sie für die Antwort brauchen; auf Wunsch löschen wir sie innerhalb von 30 Tagen.</li>
</ul>

<h2 id="rights">12. Deine Rechte</h2>
<p>Nach der DSGVO kannst du von uns Auskunft über deine Daten, Berichtigung, Löschung (Art. 17 DSGVO), Einschränkung der Verarbeitung und eine Kopie in einem übertragbaren Format verlangen. Deine Einwilligung kannst du jederzeit unter <em>Einstellungen → Werbung &amp; Daten</em> oder <em>Einstellungen → Statistik</em> widerrufen; das berührt nicht, was vorher geschehen ist. Schreib an <a href="mailto:{EMAIL}">{EMAIL}</a>; wir antworten innerhalb eines Monats.</p>
<p><strong>Widerspruchsrecht: Wo wir uns auf berechtigte Interessen stützen, kannst du jederzeit widersprechen. Bei Statistik und Absturzberichten ist das Ausschalten unter Einstellungen → Statistik dein Widerspruch und wirkt sofort; in allen anderen Fällen schreib uns.</strong></p>
<p>Statistik und Daten aus <em>Freunde</em> sind nicht mit deinem Namen, deiner E-Mail-Adresse, deiner Apple-ID oder deinem Google-Konto verknüpft, deshalb können wir sie auf eine Anfrage per E-Mail meist nicht finden (Art. 11 DSGVO). Darum hat das Spiel eigene Werkzeuge: <em>Mein Profil löschen</em>, <em>Meine Statistik zurücksetzen</em> und die Schritte auf der <a href="{R}de/koselig/delete-data/">Seite zum Löschen von Daten</a>. Für Werbedaten nutze die in Abschnitt 3 beschriebenen Möglichkeiten.</p>
<p>Du kannst dich außerdem bei einer Aufsichtsbehörde beschweren: in Polen beim <a href="https://uodo.gov.pl/" rel="noopener">Präsidenten des Amtes für den Schutz personenbezogener Daten (UODO)</a> oder bei der Behörde in deinem Land.</p>

<h2 id="changes">13. Änderungen und „Do Not Track“</h2>
<p>Wenn das Spiel etwas Neues mit Daten macht, aktualisieren wir diese Seite und ihr Datum, bevor die Änderung in der App ankommt. Unsere Website verfolgt keine Besucher, und das Spiel ist kein Browser, daher reagiert keines von beiden auf „Do Not Track“-Signale; deine Wahl triffst du im Einwilligungsformular, mit dem Statistik-Schalter und in den Einstellungen deines Handys.</p>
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
    s_del_p="Koselig hat keine Konten. Der Fortschritt liegt auf deinem Handy und in deiner eigenen iCloud (iPhone) oder deinem Google-Play-Games-Konto (Android). Um ihn zu löschen, lösche die App und die Cloud-Kopie; wenn du <em>Freunde</em> nutzt, tippe dort zuerst auf <em>Mein Profil löschen</em>. <em>Einstellungen → Meine Daten löschen</em> im Spiel öffnet die <a href=\"{R}de/koselig/delete-data/\">Seite zum Löschen von Daten</a> mit allen Schritten. <em>Statistik</em> in den Einstellungen schaltet die Statistik aus, und <em>Meine Statistik zurücksetzen</em> direkt daneben löscht, was noch auf deinem Handy liegt; bereits gesendete Statistik wird so gelöscht, wie es in der <a href=\"{R}de/koselig/privacy/#retention\">Datenschutzerklärung</a> steht.",
    # delete data
    d_title="Deine Daten löschen – Koselig",
    d_desc="So löschst du Daten zum Spiel Koselig: die App auf dem Handy, die Kopien in iCloud und Google Play Games, Freunde, Statistik und Absturzberichte, Werbedaten.",
    d_h1="Deine Daten löschen",
    d_sub="Koselig von Coffee Beans Studio",
    delete_html="""
<p><strong>Koselig</strong> hat keine Konten, also gibt es auch kein Konto zu löschen, und deinen Fortschritt speichern wir nicht auf unseren Servern. Hier steht, wo welche Daten liegen und wie du sie löschst. Im Spiel kommst du über <em>Einstellungen → Meine Daten löschen</em> auf diese Seite.</p>

<h2>Auf deinem Handy</h2>
<p>Fortschritt, Spielstände, Einstellungen, der Kaufstatus und deine Antwort zur Werbe-Einwilligung liegen auf deinem Handy. <strong>Um alles zu löschen, lösche die App</strong>:</p>
<ul>
<li><strong>iPhone:</strong> Halte das Koselig-Symbol gedrückt → <em>App entfernen</em> → <em>App löschen</em>.</li>
<li><strong>Android:</strong> Halte das Koselig-Symbol gedrückt → <em>App-Info</em> → <em>Deinstallieren</em> (oder <em>Speicher &amp; Cache → Speicherinhalt löschen</em>, um die App zu behalten und nur ihre Daten zu löschen).</li>
</ul>
<p>Der Kauf „Vollversion ohne Werbung“ wird dadurch nicht storniert: Er gehört zu deiner Apple-ID oder deinem Google-Konto und lässt sich wiederherstellen.</p>
<h2>iCloud-Kopie (iPhone)</h2>
<p>Auf dem iPhone kopiert das Spiel deinen Fortschritt in deine eigene iCloud. Wenn du die App löschst, bleibt diese Kopie erhalten, und wir können sie nicht für dich löschen. Um das Kopieren zu stoppen, schalte Koselig unter <em>Einstellungen → [dein Name] → iCloud → Alle anzeigen</em> aus. Die Daten deiner Apple-ID verwaltest du auf <a href="https://privacy.apple.com/" rel="noopener">privacy.apple.com</a>, dort kannst du Apple auch um ihre Löschung bitten.</p>
<h2>Kopie in Google Play Games (Android)</h2>
<p>Wenn du bei Google Play Games angemeldet bist, wird dein Fortschritt auch in „Gespeicherte Spiele“ deines Google-Kontos kopiert. Wir können das nicht für dich löschen. Du kannst:</p>
<ul>
<li>die Daten von Koselig in deinem Play-Games-Profil löschen: <a href="https://play.google.com/games/profile" rel="noopener">play.google.com/games/profile</a>;</li>
<li>deine Daten in deinem <a href="https://myaccount.google.com" rel="noopener">Google-Konto</a> verwalten;</li>
<li>das Kopieren stoppen: Melde dich auf deinem Handy bei Google Play Games ab oder melde dich gar nicht erst an.</li>
</ul>
<p>Ist Koselig auf diesem oder einem anderen Gerät mit derselben Apple-ID oder demselben Google-Konto noch installiert, kopiert es seinen Fortschritt wieder in die Cloud: Lösche die App auch dort oder stoppe dort das Kopieren.</p>
<h2 id="friends">Freunde</h2>
<p>Tippe in <em>Freunde</em> auf <em>Mein Profil löschen</em> (wenn du ein Profil hast, bietet <em>Einstellungen → Meine Daten löschen</em> das zuerst an). Sofort gelöscht werden deine <em>Freunde</em>-Daten auf dem Server, die für <em>Freunde</em> angelegten technischen Daten, dein Profil und deine Freundesliste auf dem Handy und deine Freunde in der Cloud-Kopie, sodass auch dein anderes Gerät sie vergisst. Aus seinen Sicherungskopien entfernt Google die Daten später nach eigenem Zeitplan. Dein Spielfortschritt bleibt, auch die Sticker von Freunden. Bist du offline, wird das Löschen beim nächsten Spielstart mit Internet abgeschlossen.</p>
<p><strong>Tippe auf „Mein Profil löschen“, bevor du das Spiel löschst.</strong> Hast du es schon gelöscht, musst du es nicht neu installieren: Deine verschlüsselten Einträge in <em>Freunde</em> werden spätestens 30 Tage nach dem letzten Öffnen des Spiels gelöscht. Bei Google bleibt nur eine zufällige technische Kennung, an der nichts anderes mehr hängt. Wir können sie über deine E-Mail-Adresse nicht finden, weil sie weder mit deiner E-Mail-Adresse noch mit deiner Apple-ID oder deinem Google-Konto verknüpft ist (Art. 11 DSGVO).</p>
<p>Um nur eine Person zu entfernen, nutze <em>Freundschaft beenden</em>. Was ihr Handy schon erhalten hat, bleibt dort, bis sie dich entfernt – ab Version 1.0.21 aber höchstens 30 Tage lang, wenn von dir nichts Neues kommt. Auf fremde Handys haben wir keinen Zugriff.</p>
<h2>Statistik und Absturzberichte</h2>
<p>Statistik und Absturzberichte (Google Firebase: Analytics und Crashlytics) sind nicht mit deinem Namen oder deiner E-Mail-Adresse verknüpft. Um sie zu stoppen, schalte <em>Statistik</em> in den Einstellungen des Spiels aus (oder lehne im Einwilligungsformular ab, wo es erscheint). <em>Meine Statistik zurücksetzen</em> direkt daneben löscht die Statistik und noch nicht gesendete Absturzberichte auf deinem Handy, und neue Statistik ist nicht mehr mit der alten verknüpft. Bereits gesendete Statistik wird so gelöscht, wie es in der <a href="{R}de/koselig/privacy/#retention">Datenschutzerklärung</a> steht.</p>
<p>Du kannst uns auch an <a href="mailto:{EMAIL}?subject=Delete%20my%20data">{EMAIL}</a> schreiben; wir antworten innerhalb eines Monats. Da die Statistik nicht mit dir verknüpft ist, können wir meist nicht erkennen, welche Daten deine sind (Art. 11 DSGVO); dann sagen wir dir das.</p>
<h2>Werbedaten</h2>
<p>Die Werbung in Koselig kommt von Google AdMob, und über die Werbedaten verfügt Google. Du kannst deine Einwilligung im Spiel ändern (<em>Einstellungen → Werbung &amp; Daten</em>), deine Android-Werbe-ID zurücksetzen oder löschen (<em>Einstellungen → Datenschutz → Werbung</em>) und deine Daten in <a href="https://myadcenter.google.com/" rel="noopener">Mein Anzeigen-Center</a> und unter <a href="https://myaccount.google.com/data-and-privacy" rel="noopener">Daten und Datenschutz</a> verwalten.</p>
<h2>E-Mails an uns</h2>
<p>Wenn wir deine Nachrichten löschen sollen, schreib an <a href="mailto:{EMAIL}?subject=Delete%20my%20data">{EMAIL}</a> von derselben Adresse aus. Wir löschen sie innerhalb von 30 Tagen und bestätigen es dir.</p>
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
    name="Français", short="FR", date="26 décembre 2026",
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
<p class="note">Seule la version <a href="{R}koselig/privacy/">anglaise</a> fait foi. Ce texte en est une traduction fidèle, fournie pour votre commodité.</p>
<p>Cette politique explique ce que deviennent vos données lorsque vous jouez à <strong>Koselig</strong> sur iPhone ou Android et lorsque vous consultez <strong>coffeebeansstudio.eu</strong>.</p>

<h2 id="who">Qui sommes-nous&nbsp;?</h2>
<p>Koselig est édité par <strong>Coffee Beans Studio</strong>. Le responsable du traitement de vos données personnelles au sens du RGPD est <strong>Dzmitry Kurtsikau</strong>, particulier établi en Pologne («&nbsp;nous&nbsp;»). Adresse postale&nbsp;: {ADDRESS}. Pour toute question sur vos données, écrivez à <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>

<h2 id="short">En bref</h2>
<ul>
<li><strong>Pas de compte Koselig</strong>&nbsp;; nous ne vous demandons jamais votre nom, votre e-mail ni votre numéro de téléphone.</li>
<li>La seule publicité, ce sont des <strong>vidéos que vous choisissez de regarder</strong> (Google AdMob).</li>
<li>Les statistiques et rapports de plantage (Google Firebase) peuvent être désactivés dans <em>Réglages → Statistiques</em>.</li>
<li><strong>Amis</strong> est facultatif&nbsp;; ses données sont chiffrées de bout en bout et stockées dans l’UE. Nous ne vendons pas vos données.</li>
</ul>

<h2 id="device">1. Votre téléphone et votre copie dans le cloud</h2>
<p>Le jeu enregistre sur votre téléphone votre progression, vos réglages, l’état de l’achat et votre réponse au consentement publicitaire&nbsp;; si vous utilisez <em>Amis</em>, également votre profil, votre liste d’amis et les derniers envois de vos amis. Supprimer l’application efface tout cela.</p>
<p>Pour que vous puissiez continuer sur un autre appareil, le jeu copie ces données (sauf votre réponse au consentement) sur votre propre compte&nbsp;: sur iPhone dans <strong>iCloud</strong> (Koselig n’utilise pas Game Center), sur Android dans <strong>Google Play Games</strong> si vous vous connectez quand le jeu vous le propose&nbsp;; Google reçoit alors aussi votre profil Play Games (nom de joueur et avatar). Apple et Google conservent cette copie selon leurs propres règles de confidentialité&nbsp;; nous ne pouvons pas la lire.</p>

<h2 id="ads">2. Publicité&nbsp;: Google AdMob</h2>
<p>Koselig affiche uniquement des vidéos avec récompense que vous choisissez de regarder, fournies par <strong>Google AdMob</strong>, sans autre réseau publicitaire ni médiation. (Les versions Android jusqu’à la 1.0.16 incluse contenaient aussi les SDK de Meta Audience Network et d’AppLovin, qui pouvaient contacter leurs serveurs au lancement&nbsp;; la mise à jour du jeu les supprime.)</p>
<p>Après l’étape de consentement, le jeu démarre le SDK publicitaire de Google et charge une vidéo à l’avance&nbsp;: Google peut donc recevoir des données même si vous ne regardez jamais de publicité. Il s’agit de l’identifiant publicitaire sur Android (sur iPhone, l’IDFA, uniquement si vous autorisez le suivi), d’autres identifiants de l’appareil, de votre adresse IP (qui indique votre position approximative), d’informations sur l’appareil et l’application, et de vos interactions avec les publicités. Google, en tant que responsable de traitement indépendant, et les partenaires publicitaires listés dans le formulaire de consentement de Google utilisent ces données pour diffuser et mesurer les publicités et prévenir la fraude&nbsp;; ils ne s’en servent pour personnaliser les publicités qu’avec votre consentement, lorsque celui-ci est requis. Google et ses partenaires peuvent recueillir, au fil du temps, des informations sur ce que vous faites dans d’autres applications et sur d’autres sites. Sur Android, Google peut aussi utiliser les fonctions publicitaires de la Privacy Sandbox, que vous pouvez désactiver dans les paramètres de confidentialité des annonces de votre téléphone. Voir <a href="https://policies.google.com/technologies/partner-sites" rel="noopener">comment Google utilise les informations des applications qui utilisent ses services</a> et les <a href="https://policies.google.com/privacy" rel="noopener">Règles de confidentialité de Google</a>.</p>

<h2 id="consent">3. Vos choix</h2>
<p>Dans l’EEE, au Royaume-Uni et en Suisse, le formulaire de consentement de Google (User Messaging Platform) s’affiche avant toute publicité ou statistique&nbsp;; vous pouvez modifier votre réponse à tout moment dans <em>Réglages → Publicité et données</em>. Sur iPhone, le jeu vous demande une fois l’autorisation de vous suivre (App Tracking Transparency)&nbsp;; vous pouvez la modifier dans les réglages de l’iPhone, <em>Réglages → Confidentialité et sécurité → Suivi</em>. Sur Android, vous pouvez réinitialiser ou supprimer votre identifiant publicitaire dans <em>Paramètres → Confidentialité → Annonces</em>.</p>

<h2 id="firebase">4. Statistiques du jeu et rapports de plantage&nbsp;: Google Firebase</h2>
<p>Nous utilisons <strong>Google Analytics for Firebase</strong>, <strong>Firebase Crashlytics</strong> et <strong>Firebase Remote Config</strong>. Google les fait fonctionner pour notre compte, en tant que sous-traitant, et conserve une copie des statistiques pour nos rapports dans <strong>Google BigQuery</strong>. Ils nous servent à voir quels niveaux sont trop difficiles ou trop faciles, à corriger les plantages et les démarrages lents, et à modifier les réglages du jeu sans mise à jour.</p>
<p><strong>Ce qui est envoyé&nbsp;:</strong> des événements du jeu (niveaux commencés, gagnés, quittés ou passés, coups et temps, indices, vidéos avec récompense et revenus publicitaires correspondants indiqués par AdMob, l’achat, fenêtres, conseils et rappels, actions dans <em>Amis</em> (sans pseudo))&nbsp;; temps de démarrage et de chargement, et erreurs&nbsp;; un identifiant aléatoire de l’application créé par Firebase&nbsp;; modèle de l’appareil, puce graphique, système d’exploitation, version de l’application, langue, pays et fuseau horaire&nbsp;; après un plantage, un rapport de plantage. Les statistiques ne contiennent jamais votre nom, votre e-mail, votre pseudo ni d’identifiant publicitaire (la collecte de l’identifiant publicitaire, de l’IDFA et de l’IDFV est désactivée pour elles).</p>
<p><strong>Quand&nbsp;:</strong> rien n’est envoyé à Firebase avant la fin de l’étape de consentement. Dans l’EEE, au Royaume-Uni et en Suisse, les statistiques et les rapports de plantage ne sont activés que si vous les acceptez dans le formulaire de consentement&nbsp;; ailleurs, ils sont activés par défaut, sur la base de notre intérêt légitime. Partout, vous pouvez les désactiver dans <em>Réglages → Statistiques</em>, et ce choix est prioritaire. <em>Réinitialiser mes statistiques</em>, juste à côté, efface les données qui n’ont pas encore été envoyées depuis votre téléphone, et les nouvelles statistiques ne sont plus liées aux anciennes.</p>

<h2 id="purchases">5. L’achat</h2>
<p>L’achat facultatif «&nbsp;Version complète sans pub&nbsp;» («&nbsp;Édition Collector&nbsp;» à partir de la version 1.0.20) est entièrement traité par Apple ou Google. Nous ne voyons jamais votre nom ni vos données de paiement&nbsp;; la boutique indique seulement au jeu que l’achat vous appartient.</p>

<h2 id="website">6. Rappels, notre site et ce que nous ne faisons pas</h2>
<p><strong>Les rappels</strong> sont programmés par le jeu sur votre téléphone, seulement si vous les autorisez&nbsp;; aucun jeton push n’est créé. Quand le jeu démarre ou que vous y revenez, il demande à <strong>notre site</strong> la date et l’heure actuelles et si une nouvelle version est sortie&nbsp;; si les rappels sont activés, votre téléphone peut aussi vérifier environ une fois par jour s’il existe une nouvelle version. Ces requêtes ne contiennent ni données de jeu ni identifiants, mais, comme toute visite d’un site, elles transmettent votre adresse IP à nos hébergeurs.</p>
<p><strong>Ce site</strong> n’utilise ni cookies, ni outils d’analyse, ni polices ou scripts tiers. Il est hébergé sur GitHub Pages (GitHub, Inc.) et diffusé via Cloudflare, qui peuvent conserver votre adresse IP et des données techniques des requêtes dans leurs journaux de serveur pour la diffusion et la sécurité (<a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement" rel="noopener">Déclaration de confidentialité de GitHub</a>, <a href="https://www.cloudflare.com/privacypolicy/" rel="noopener">Politique de confidentialité de Cloudflare</a>).</p>
<p><strong>Nous ne</strong> vous suivons pas dans les applications ou sur les sites d’autres entreprises, n’accédons pas à vos contacts, photos, appareil photo, micro ni à votre position précise, et ne vendons pas vos données personnelles.</p>

<h2 id="friends">7. Amis</h2>
<p><em>Amis</em> reste désactivé tant que vous n’avez pas créé de profil avec un pseudo de votre choix. Les amis s’ajoutent par invitation&nbsp;: n’envoyez votre invitation qu’à la personne que vous souhaitez ajouter. Le jeu ne lit le presse-papiers que lorsque vous touchez le bouton Coller.</p>
<p><strong>Ce que voient vos amis et ce que stocke le serveur&nbsp;:</strong> votre pseudo et votre héros (dans la tenue «&nbsp;Luciole&nbsp;» si vous avez la version complète), les niveaux terminés, les étoiles, les autocollants (y compris ceux qui vous manquent, pour que vos amis puissent vous les offrir), la date de votre dernière victoire, ainsi que les cadeaux et les farces que vous envoyez. Tout cela est <strong>chiffré de bout en bout</strong> et stocké sur des serveurs de Google dans l’UE&nbsp;: seuls vos amis peuvent le lire&nbsp;; ni nous ni Google n’y avons accès.</p>
<p><strong>Données techniques.</strong> Pour faire fonctionner <em>Amis</em> et le protéger, Google, en tant que notre sous-traitant, traite aussi votre adresse IP, un identifiant technique aléatoire sans nom ni e-mail associé et des informations sur l’application et l’appareil, y compris aux États-Unis&nbsp;; sur iPhone, Apple en reçoit une partie. Elles ne servent ni à la publicité ni aux statistiques.</p>
<p><strong>Combien de temps.</strong> Vos enregistrements chiffrés sont supprimés au plus tard 30 jours après la dernière ouverture du jeu. L’identifiant technique aléatoire reste chez Google jusqu’à ce que vous touchiez <em>Supprimer mon profil</em>, même si vous supprimez seulement l’application&nbsp;; une fois vos enregistrements supprimés, plus aucune donnée n’y est associée. Le téléphone d’un ami conserve ce qu’il a reçu jusqu’à ce que cet ami vous retire&nbsp;; à partir de la version 1.0.21, il ne le conserve pas plus de 30 jours sans nouvelles de vous.</p>
<p><em>Supprimer mon profil</em> (dans <em>Amis</em>, ou dans <em>Réglages → Supprimer mes données</em>, qui vous le propose en premier) efface vos données sur le serveur, l’identifiant technique et votre profil sur le téléphone et dans votre copie dans le cloud&nbsp;; Google les retire plus tard de ses copies de sauvegarde, selon son propre calendrier. <em>Signaler le pseudo</em> ouvre un e-mail qui nous est adressé.</p>

<h2 id="children">8. Enfants</h2>
<p>Koselig est un jeu grand public pour les joueurs de 16 ans et plus&nbsp;; il ne s’adresse pas aux enfants de moins de 16 ans, et ses publicités ne sont pas configurées comme destinées aux enfants. Nous ne collectons pas sciemment de données d’enfants de moins de 16 ans. Si vous pensez qu’un enfant nous a transmis des données personnelles, écrivez-nous et nous les supprimerons.</p>

<h2 id="legal">9. Bases légales</h2>
<ul>
<li><strong>Consentement</strong> (art. 6, par. 1, point a, du RGPD) — publicité personnalisée, et stockage ou lecture d’informations sur votre appareil pour la publicité lorsque la loi exige un consentement&nbsp;; dans l’EEE, au Royaume-Uni et en Suisse, aussi les statistiques, les rapports de plantage et Remote Config.</li>
<li><strong>Contrat</strong> (art. 6, par. 1, point b) — fournir et restaurer l’achat&nbsp;; faire fonctionner <em>Amis</em>, que vous activez vous-même.</li>
<li><strong>Intérêts légitimes</strong> (art. 6, par. 1, point f) — publicité non personnalisée qui finance le jeu, mesure publicitaire et prévention de la fraude&nbsp;; hors de l’EEE, du Royaume-Uni et de la Suisse, statistiques, rapports de plantage et Remote Config pour corriger et améliorer le jeu&nbsp;; la sécurité d’<em>Amis</em> et le traitement des signalements de pseudos&nbsp;; le fonctionnement de notre site et des requêtes que le jeu lui adresse&nbsp;; les réponses à vos e-mails.</li>
</ul>
<p>Rien ne vous oblige à nous fournir des données&nbsp;: si vous refusez le consentement ou désactivez les statistiques, le jeu fonctionne de la même façon&nbsp;; seul <em>Amis</em> ne peut pas fonctionner sans ses données.</p>

<h2 id="transfers">10. Qui reçoit les données, et transferts hors de l’EEE</h2>
<p>Les données ne vont qu’aux prestataires cités ici&nbsp;: Google, Apple, GitHub, Cloudflare et, pour la publicité, les partenaires listés dans le formulaire de consentement de Google. Leurs conditions et leurs politiques de confidentialité les obligent à protéger vos données au moins aussi bien que le décrit cette politique. Tout ce que le jeu envoie passe par des connexions chiffrées.</p>
<p>Ces prestataires peuvent traiter des données aux <strong>États-Unis</strong>. Pour Google LLC, GitHub, Inc. et Cloudflare, Inc., ces transferts reposent sur l’EU–US Data Privacy Framework, avec son extension au Royaume-Uni et le Swiss–US Data Privacy Framework (<a href="https://www.dataprivacyframework.gov/list" rel="noopener">dataprivacyframework.gov</a>)&nbsp;; pour Apple, sur les clauses contractuelles types de l’UE. Écrivez-nous pour recevoir une copie de ces clauses.</p>

<h2 id="retention">11. Durée de conservation</h2>
<ul>
<li>Sur votre téléphone — jusqu’à ce que vous supprimiez l’application&nbsp;; dans iCloud ou Google Play Games — jusqu’à ce que vous supprimiez la copie.</li>
<li>Statistiques et rapports de plantage — tant que la version du jeu qu’ils mesurent est prise en charge et que nous la comparons aux versions plus récentes&nbsp;; ensuite, nous les supprimons.</li>
<li><em>Amis</em> — comme décrit à la section 7.</li>
<li>Données publicitaires — Google les conserve selon ses propres règles.</li>
<li>Vos e-mails — le temps nécessaire pour vous répondre&nbsp;; sur demande, nous les supprimons sous 30 jours.</li>
</ul>

<h2 id="rights">12. Vos droits</h2>
<p>Au titre du RGPD, vous pouvez nous demander l’accès à vos données, leur rectification, leur effacement (art. 17 du RGPD), la limitation du traitement et une copie dans un format portable. Vous pouvez retirer votre consentement à tout moment dans <em>Réglages → Publicité et données</em> ou <em>Réglages → Statistiques</em>&nbsp;; cela ne remet pas en cause la licéité des traitements effectués auparavant. Écrivez à <a href="mailto:{EMAIL}">{EMAIL}</a>&nbsp;; nous répondons dans un délai d’un mois.</p>
<p><strong>Droit d’opposition&nbsp;: lorsque nous nous fondons sur l’intérêt légitime, vous pouvez vous opposer à ce traitement à tout moment. Pour les statistiques et les rapports de plantage, désactiver Statistiques (Réglages → Statistiques) vaut opposition et prend effet immédiatement&nbsp;; pour tout le reste, écrivez-nous.</strong></p>
<p>Les statistiques et les données d’<em>Amis</em> ne sont liées ni à votre nom, ni à votre e-mail, ni à votre identifiant Apple, ni à votre compte Google&nbsp;: nous ne pouvons donc généralement pas les retrouver à partir d’une demande par e-mail (art. 11 du RGPD). C’est pourquoi le jeu a ses propres outils&nbsp;: <em>Supprimer mon profil</em>, <em>Réinitialiser mes statistiques</em> et les étapes de la <a href="{R}fr/koselig/delete-data/">page de suppression des données</a>. Pour les données publicitaires, utilisez les options décrites à la section 3.</p>
<p>Vous pouvez aussi introduire une réclamation auprès d’une autorité de contrôle&nbsp;: en Pologne, le <a href="https://uodo.gov.pl/" rel="noopener">Président de l’Office de protection des données personnelles (UODO)</a>, ou l’autorité de votre pays.</p>

<h2 id="changes">13. Modifications et «&nbsp;Do Not Track&nbsp;»</h2>
<p>Si le jeu se met à faire quelque chose de nouveau avec les données, nous mettrons à jour cette page et sa date avant que le changement n’arrive dans l’application. Notre site ne suit pas ses visiteurs et le jeu n’est pas un navigateur&nbsp;: ni l’un ni l’autre ne réagit aux signaux «&nbsp;Do Not Track&nbsp;». Vos choix passent par le formulaire de consentement, l’interrupteur des statistiques et les réglages de votre téléphone.</p>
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
    s_del_p="Koselig fonctionne sans compte. La progression est conservée sur votre téléphone et dans votre propre compte iCloud (iPhone) ou Google Play Games (Android). Pour l’effacer, supprimez l’application et la copie dans le cloud&nbsp;; si vous utilisez <em>Amis</em>, touchez d’abord <em>Supprimer mon profil</em>. <em>Réglages → Supprimer mes données</em> dans le jeu ouvre la <a href=\"{R}fr/koselig/delete-data/\">page de suppression des données</a> avec toutes les étapes. <em>Statistiques</em> dans les réglages désactive les statistiques, et <em>Réinitialiser mes statistiques</em>, juste à côté, efface ce qui reste sur votre téléphone&nbsp;; les statistiques déjà envoyées sont supprimées comme le décrit la <a href=\"{R}fr/koselig/privacy/#retention\">politique de confidentialité</a>.",
    # delete data
    d_title="Supprimer vos données — Koselig",
    d_desc="Comment supprimer les données du jeu Koselig : l’application sur le téléphone, les copies iCloud et Google Play Games, Amis, les statistiques et les rapports de plantage, les données publicitaires.",
    d_h1="Supprimer vos données",
    d_sub="Koselig, un jeu de Coffee Beans Studio",
    delete_html="""
<p><strong>Koselig</strong> fonctionne sans compte&nbsp;: il n’y a donc aucun compte à supprimer, et nous ne conservons pas votre progression sur nos serveurs. Voici où sont conservées vos données, type par type, et comment les supprimer. Dans le jeu, <em>Réglages → Supprimer mes données</em> ouvre cette page.</p>

<h2>Sur votre téléphone</h2>
<p>La progression, les sauvegardes, les réglages, l’état de l’achat et votre réponse au consentement publicitaire sont stockés sur votre téléphone. <strong>Pour tout effacer, supprimez l’application</strong>&nbsp;:</p>
<ul>
<li><strong>iPhone&nbsp;:</strong> maintenez le doigt sur l’icône de Koselig → <em>Supprimer l’app</em> → <em>Supprimer l’app</em>.</li>
<li><strong>Android&nbsp;:</strong> maintenez le doigt sur l’icône de Koselig → <em>Infos sur l’appli</em> → <em>Désinstaller</em> (ou <em>Espace de stockage et cache → Vider l’espace de stockage</em> pour garder l’application mais effacer ses données).</li>
</ul>
<p>Cela n’annule pas l’achat «&nbsp;Version complète sans pub&nbsp;»&nbsp;: il est lié à votre identifiant Apple ou à votre compte Google et peut être restauré.</p>
<h2>Copie iCloud (iPhone)</h2>
<p>Sur iPhone, le jeu copie votre progression dans votre propre iCloud. Supprimer l’application ne supprime pas cette copie, et nous ne pouvons pas la supprimer à votre place. Pour arrêter la copie, désactivez Koselig dans <em>Réglages → [votre nom] → iCloud → Tout afficher</em>. Vous pouvez gérer les données de votre identifiant Apple et demander à Apple de les supprimer sur <a href="https://privacy.apple.com/" rel="noopener">privacy.apple.com</a>.</p>
<h2>Copie dans Google Play Games (Android)</h2>
<p>Si vous utilisez Google Play Games sur votre téléphone, votre progression est aussi copiée dans les Jeux enregistrés de votre compte Google. Nous ne pouvons pas la supprimer à votre place. Vous pouvez&nbsp;:</p>
<ul>
<li>supprimer les données de Koselig dans votre profil Play Games&nbsp;: <a href="https://play.google.com/games/profile" rel="noopener">play.google.com/games/profile</a>&nbsp;;</li>
<li>gérer vos données dans votre <a href="https://myaccount.google.com" rel="noopener">compte Google</a>&nbsp;;</li>
<li>arrêter la copie&nbsp;: déconnectez-vous de Google Play Games sur votre téléphone, ou ne vous y connectez pas.</li>
</ul>
<p>Si Koselig est encore installé sur un appareil (celui-ci ou un autre) avec le même identifiant Apple ou le même compte Google, cet appareil recopiera sa progression dans le cloud&nbsp;: supprimez-y aussi l’application ou désactivez-y la copie.</p>
<h2 id="friends">Amis</h2>
<p>Touchez <em>Supprimer mon profil</em> dans <em>Amis</em> (si vous avez un profil, <em>Réglages → Supprimer mes données</em> vous le propose d’abord). Sont alors supprimés immédiatement vos données d’<em>Amis</em> sur le serveur, les données techniques créées pour <em>Amis</em>, ainsi que votre profil et votre liste d’amis sur le téléphone. Votre liste d’amis est aussi retirée de la copie dans le cloud&nbsp;: votre autre appareil l’oublie donc aussi. Google retire les données de ses copies de sauvegarde plus tard, selon son propre calendrier. Votre progression dans le jeu est conservée, y compris les autocollants reçus de vos amis. Si vous êtes hors ligne, la suppression se termine au prochain lancement du jeu avec une connexion internet.</p>
<p><strong>Touchez Supprimer mon profil avant de supprimer le jeu.</strong> Si vous avez déjà supprimé le jeu, inutile de le réinstaller&nbsp;: vos enregistrements chiffrés d’<em>Amis</em> sont supprimés au plus tard 30 jours après la dernière ouverture du jeu. Il ne reste chez Google qu’un identifiant technique aléatoire auquel plus rien n’est associé. Nous ne pouvons pas le retrouver à partir de votre e-mail, car il n’est lié ni à votre e-mail, ni à votre identifiant Apple, ni à votre compte Google (article 11 du RGPD).</p>
<p>Pour retirer une seule personne, utilisez <em>Retirer de mes amis</em>. Ce que son téléphone a déjà reçu y reste jusqu’à ce qu’elle vous retire&nbsp;; à partir de la version 1.0.21, il ne le conserve pas plus de 30 jours sans nouvelles de vous. Nous n’avons accès au téléphone de personne.</p>
<h2>Statistiques et rapports de plantage</h2>
<p>Les statistiques et les rapports de plantage (Google Firebase&nbsp;: Analytics et Crashlytics) ne sont liés ni à votre nom ni à votre e-mail. Pour les arrêter, désactivez <em>Statistiques</em> dans les réglages du jeu (ou refusez dans le formulaire de consentement, là où il s’affiche). <em>Réinitialiser mes statistiques</em>, juste à côté, efface de votre téléphone les statistiques et les rapports de plantage qui n’ont pas encore été envoyés, et les nouvelles statistiques ne sont plus liées aux anciennes. Les statistiques déjà envoyées sont supprimées comme le décrit la <a href="{R}fr/koselig/privacy/#retention">politique de confidentialité</a>.</p>
<p>Vous pouvez aussi écrire à <a href="mailto:{EMAIL}?subject=Delete%20my%20data">{EMAIL}</a>&nbsp;; nous répondons dans un délai d’un mois. Comme les statistiques ne sont pas liées à votre identité, nous ne pouvons généralement pas savoir lesquelles sont les vôtres (article 11 du RGPD)&nbsp;; le cas échéant, nous vous le dirons.</p>
<h2>Données publicitaires</h2>
<p>La publicité dans Koselig provient de Google AdMob, et c’est Google qui contrôle les données publicitaires. Vous pouvez modifier votre consentement dans le jeu (<em>Réglages → Publicité et données</em>), réinitialiser ou supprimer votre identifiant publicitaire Android (<em>Paramètres → Confidentialité → Annonces</em>) et gérer vos données dans <a href="https://myadcenter.google.com/" rel="noopener">Mes préférences publicitaires</a> et <a href="https://myaccount.google.com/data-and-privacy" rel="noopener">Données et confidentialité</a>.</p>
<h2>Vos e-mails</h2>
<p>Pour que nous supprimions vos messages, écrivez à <a href="mailto:{EMAIL}?subject=Delete%20my%20data">{EMAIL}</a> depuis la même adresse. Nous les supprimerons sous 30 jours et vous le confirmerons.</p>
<p>Plus de détails&nbsp;: <a href="{R}fr/koselig/privacy/">Politique de confidentialité</a>.</p>
""",
    nf_title="Page introuvable — Coffee Beans Studio",
    nf_h1="Cette page s’est éteinte comme une bougie",
    nf_p="L’adresse est peut-être erronée, ou la page a été déplacée.",
    nf_cta="Retour au studio",
)

# ─────────────────────────────── ITALIANO ───────────────────────────────
# Термины игры — колонка «it» единого источника строк игры (teksty_gen.py в репозитории игры); правовые тексты — смысл английских без изменений.
L["it"] = dict(
    name="Italiano", short="IT", date="26 dicembre 2026",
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
<p class="note">La versione vincolante è quella <a href="{R}koselig/privacy/">inglese</a>; questa è una traduzione fedele, per comodità.</p>
<p>Questa informativa spiega che cosa succede ai tuoi dati quando giochi a <strong>Koselig</strong> su iPhone o Android e quando visiti <strong>coffeebeansstudio.eu</strong>.</p>

<h2 id="who">Chi siamo</h2>
<p>Koselig è pubblicato da <strong>Coffee Beans Studio</strong>. Il titolare del trattamento dei tuoi dati personali ai sensi del GDPR è <strong>Dzmitry Kurtsikau</strong>, persona fisica residente in Polonia («noi»). Indirizzo postale: {ADDRESS}. Per qualsiasi domanda sulla privacy scrivi a <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>

<h2 id="short">In breve</h2>
<ul>
<li><strong>Koselig non ha account</strong>; non ti chiediamo mai nome, email o numero di telefono.</li>
<li>Gli unici annunci sono <strong>video che scegli tu di guardare</strong> (Google AdMob).</li>
<li>Statistiche e segnalazioni degli arresti anomali (Google Firebase) si disattivano in <em>Impostazioni → Statistiche</em>.</li>
<li><strong>Amici</strong> è facoltativo, è protetto da crittografia end-to-end e i suoi dati restano nell’UE. Non vendiamo i tuoi dati.</li>
</ul>

<h2 id="device">1. Il tuo telefono e la tua copia nel cloud</h2>
<p>Il gioco salva sul telefono i tuoi progressi, le impostazioni, lo stato dell’acquisto e la tua risposta sul consenso pubblicitario; se usi <em>Amici</em>, anche il tuo profilo, l’elenco degli amici e quello che gli amici ti hanno mandato per ultimo. Eliminando l’app si cancella tutto.</p>
<p>Perché tu possa continuare su un altro dispositivo, il gioco copia questi dati (tranne la risposta sul consenso) nel tuo account: su iPhone in <strong>iCloud</strong> (Koselig non usa Game Center), su Android in <strong>Google Play Games</strong>, se accedi quando il gioco te lo propone; in quel caso Google riceve anche il tuo profilo Play Games (nome giocatore e avatar). Apple e Google conservano la copia secondo le proprie norme sulla privacy; noi non possiamo leggerla.</p>

<h2 id="ads">2. Pubblicità: Google AdMob</h2>
<p>Koselig mostra solo video con premio che scegli tu di guardare, forniti da <strong>Google AdMob</strong>, senza altre reti pubblicitarie né mediazione. (Le versioni per Android fino alla 1.0.16 inclusa contenevano anche gli SDK di Meta Audience Network e AppLovin, che all’avvio potevano contattare i propri server; con l’aggiornamento del gioco vengono rimossi.)</p>
<p>Dopo la fase del consenso, il gioco avvia l’SDK pubblicitario di Google e carica in anticipo un video, quindi Google può ricevere dati anche se non guardi mai un annuncio: l’ID pubblicità su Android (su iPhone l’IDFA, solo se consenti il tracciamento), altri identificatori del dispositivo, il tuo indirizzo IP (che indica la tua posizione approssimativa), informazioni su dispositivo e app e le tue interazioni con gli annunci. Google, come titolare autonomo, e i partner pubblicitari elencati nel modulo di consenso di Google usano questi dati per mostrare e misurare gli annunci e prevenire le frodi, e per personalizzarli solo con il tuo consenso, dove è richiesto. Google e i suoi partner possono raccogliere nel tempo informazioni su ciò che fai in altre app e su altri siti. Su Android Google può usare anche le funzioni pubblicitarie di Privacy Sandbox, che puoi disattivare nelle impostazioni sulla privacy degli annunci del telefono. Vedi <a href="https://policies.google.com/technologies/partner-sites" rel="noopener">come Google utilizza le informazioni delle app che usano i suoi servizi</a> e le <a href="https://policies.google.com/privacy" rel="noopener">Norme sulla privacy di Google</a>.</p>

<h2 id="consent">3. Le tue scelte</h2>
<p>Nel SEE, nel Regno Unito e in Svizzera il modulo di consenso di Google (User Messaging Platform) compare prima di qualsiasi annuncio o statistica; puoi cambiare la tua risposta in qualsiasi momento in <em>Impostazioni → Pubblicità e dati</em>. Su iPhone il gioco ti chiede una volta il permesso di tracciarti (App Tracking Transparency); puoi cambiarlo in iOS, in <em>Impostazioni → Privacy e sicurezza → Tracciamento</em>. Su Android puoi reimpostare o eliminare l’ID pubblicità in <em>Impostazioni → Privacy → Annunci</em>.</p>

<h2 id="firebase">4. Statistiche di gioco e segnalazioni degli arresti anomali: Google Firebase</h2>
<p>Usiamo <strong>Google Analytics for Firebase</strong>, <strong>Firebase Crashlytics</strong> e <strong>Firebase Remote Config</strong>. Google li gestisce per nostro conto, come responsabile del trattamento, e conserva una copia delle statistiche per i nostri report in <strong>Google BigQuery</strong>. Ci servono per capire quali livelli sono troppo difficili o troppo facili, correggere arresti anomali e avvii lenti e cambiare le impostazioni del gioco senza aggiornamenti.</p>
<p><strong>Cosa viene inviato:</strong> eventi di gioco (livelli iniziati, vinti, abbandonati o saltati, mosse e tempo, aiuti, video con premio e i ricavi pubblicitari che AdMob indica per essi, l’acquisto, finestre, consigli e promemoria, azioni in <em>Amici</em> (senza nickname)); tempi di avvio e caricamento ed errori; un identificatore casuale dell’app creato da Firebase; modello del dispositivo, chip grafico, sistema operativo, versione dell’app, lingua, paese e fuso orario; dopo un arresto anomalo, una segnalazione. Le statistiche non contengono mai il tuo nome, la tua email, il tuo nickname o identificatori pubblicitari (la raccolta di ID pubblicità, IDFA e IDFV è disattivata per esse).</p>
<p><strong>Quando:</strong> finché la fase del consenso non è conclusa, a Firebase non viene inviato nulla. Nel SEE, nel Regno Unito e in Svizzera statistiche e segnalazioni sono attive solo se accetti nel modulo di consenso; altrove sono attive per impostazione predefinita, sulla base del nostro legittimo interesse. Ovunque tu sia, puoi disattivarle in <em>Impostazioni → Statistiche</em>, e questa scelta prevale. Il pulsante <em>Azzera le mie statistiche</em>, lì accanto, cancella dal telefono i dati ancora in attesa di invio, e le nuove statistiche non sono più collegate alle vecchie.</p>

<h2 id="purchases">5. L’acquisto</h2>
<p>L’acquisto facoltativo «Versione completa senza annunci» («Edizione da Collezione» dalla versione 1.0.20) è gestito interamente da Apple o Google. Non vediamo mai il tuo nome né i tuoi dati di pagamento; il gioco sa dallo store solo che possiedi l’acquisto.</p>

<h2 id="website">6. Promemoria, il nostro sito e cosa non facciamo</h2>
<p><strong>I promemoria</strong> li imposta il gioco sul tuo telefono, solo se li consenti; non viene creato alcun token push. Quando avvii il gioco o ci torni, chiede al <strong>nostro sito</strong> la data e l’ora attuali e se è uscita una nuova versione; con i promemoria attivi, il telefono può anche controllare circa una volta al giorno se c’è una nuova versione. Queste richieste non contengono dati di gioco né identificatori, ma, come qualsiasi visita a un sito, mostrano il tuo indirizzo IP ai nostri fornitori di hosting.</p>
<p><strong>Questo sito</strong> non usa cookie, strumenti di analisi né font o script di terzi. È ospitato su GitHub Pages (GitHub, Inc.) e arriva a te tramite Cloudflare; GitHub e Cloudflare possono conservare il tuo indirizzo IP e dati tecnici delle richieste nei log dei server per la consegna e la sicurezza (<a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement" rel="noopener">Informativa sulla privacy di GitHub</a>, <a href="https://www.cloudflare.com/privacypolicy/" rel="noopener">Informativa sulla privacy di Cloudflare</a>).</p>
<p><strong>Non</strong> ti tracciamo nelle app o sui siti di altre aziende, non accediamo a contatti, foto, fotocamera, microfono o posizione precisa e non vendiamo i tuoi dati personali.</p>

<h2 id="friends">7. Amici</h2>
<p><em>Amici</em> resta disattivato finché non crei un profilo con un nickname inventato da te. Gli amici si aggiungono con un invito, quindi mandalo solo alla persona che vuoi invitare. Il gioco legge gli appunti solo quando tocchi il pulsante Incolla.</p>
<p><strong>Cosa vedono i tuoi amici e cosa conserva il server:</strong> il tuo nickname e il tuo eroe (con l’abito «Lucciola» se hai la versione completa), i livelli completati, le stelle, gli adesivi (anche quelli che ti mancano, così gli amici possono regalarteli), la data della tua ultima vittoria e i regali e gli scherzi che mandi. Tutto questo è protetto da <strong>crittografia end-to-end</strong> e conservato su server di Google nell’UE: possono leggerlo solo i tuoi amici, non noi e non Google.</p>
<p><strong>Dati tecnici.</strong> Per far funzionare <em>Amici</em> e proteggerlo, Google, come nostro responsabile del trattamento, tratta anche il tuo indirizzo IP, un identificatore tecnico casuale senza nome né email associati e informazioni su app e dispositivo, anche negli Stati Uniti; su iPhone, Apple ne riceve una parte. Non vengono usati per annunci o statistiche.</p>
<p><strong>Per quanto tempo.</strong> I tuoi dati crittografati vengono cancellati al più tardi 30 giorni dopo l’ultima volta che hai aperto il gioco. L’identificatore tecnico casuale resta presso Google finché non tocchi <em>Elimina il mio profilo</em>, anche se elimini soltanto l’app; cancellati gli altri dati, non vi resta collegato nient’altro. Il telefono di un amico conserva ciò che ha ricevuto finché non ti rimuove, e dalla versione 1.0.21 non oltre 30 giorni da quando non riceve più nulla da te.</p>
<p><em>Elimina il mio profilo</em> (in <em>Amici</em>, oppure in <em>Impostazioni → Elimina i miei dati</em>, che te lo propone per primo) cancella i tuoi dati sul server, l’identificatore tecnico e il tuo profilo sul telefono e nella copia nel cloud; Google li toglie dalle sue copie di backup più tardi, secondo i propri tempi. <em>Segnala il nickname</em> apre un’email indirizzata a noi.</p>

<h2 id="children">8. Bambini</h2>
<p>Koselig è un gioco per un pubblico generale dai 16 anni in su; non è pensato per bambini sotto i 16 anni e i suoi annunci non sono impostati come rivolti ai bambini. Non raccogliamo consapevolmente dati di bambini sotto i 16 anni. Se pensi che un bambino ci abbia fornito dati personali, scrivici e li cancelleremo.</p>

<h2 id="legal">9. Basi giuridiche</h2>
<ul>
<li><strong>Consenso</strong> (art. 6, par. 1, lett. a, GDPR) — annunci personalizzati e memorizzazione o lettura di informazioni sul dispositivo per gli annunci, dove la legge richiede il consenso; nel SEE, nel Regno Unito e in Svizzera anche statistiche, segnalazioni degli arresti anomali e Remote Config.</li>
<li><strong>Contratto</strong> (art. 6, par. 1, lett. b) — fornire e ripristinare l’acquisto; far funzionare <em>Amici</em>, che attivi tu.</li>
<li><strong>Legittimo interesse</strong> (art. 6, par. 1, lett. f) — annunci non personalizzati che finanziano il gioco, misurazione degli annunci e prevenzione delle frodi; fuori dal SEE, dal Regno Unito e dalla Svizzera, statistiche, segnalazioni degli arresti anomali e Remote Config per correggere e migliorare il gioco; la sicurezza di <em>Amici</em> e la gestione delle segnalazioni sui nickname; il funzionamento del nostro sito e delle richieste che il gioco gli invia; le risposte alle tue email.</li>
</ul>
<p>Non sei mai obbligato a darci dati: se rifiuti il consenso o disattivi le statistiche, il gioco funziona allo stesso modo; solo <em>Amici</em> non può funzionare senza i suoi dati.</p>

<h2 id="transfers">10. Chi riceve i dati e trasferimenti fuori dal SEE</h2>
<p>I dati arrivano solo ai fornitori indicati qui: Google, Apple, GitHub, Cloudflare e, per gli annunci, i partner elencati nel modulo di consenso di Google. I loro termini e le loro informative sulla privacy li obbligano a proteggere i tuoi dati almeno quanto descritto in questa informativa. Tutto ciò che il gioco invia viaggia su connessioni crittografate.</p>
<p>Questi fornitori possono trattare dati negli <strong>Stati Uniti</strong>. Per Google LLC, GitHub, Inc. e Cloudflare, Inc. i trasferimenti si basano sull’EU–US Data Privacy Framework, con la sua estensione per il Regno Unito e lo Swiss–US Data Privacy Framework (<a href="https://www.dataprivacyframework.gov/list" rel="noopener">dataprivacyframework.gov</a>); per Apple, sulle clausole contrattuali tipo dell’UE. Scrivici per riceverne una copia.</p>

<h2 id="retention">11. Per quanto tempo conserviamo i dati</h2>
<ul>
<li>Sul telefono — finché non elimini l’app; in iCloud o Google Play Games — finché non elimini la copia.</li>
<li>Statistiche e segnalazioni degli arresti anomali — finché la versione del gioco che misurano è supportata e la confrontiamo con quelle più recenti; poi le cancelliamo.</li>
<li><em>Amici</em> — come descritto nella sezione 7.</li>
<li>Dati pubblicitari — Google li conserva secondo le proprie norme.</li>
<li>Le tue email — per il tempo necessario a risponderti; se ce lo chiedi, le cancelliamo entro 30 giorni.</li>
</ul>

<h2 id="rights">12. I tuoi diritti</h2>
<p>In base al GDPR puoi chiederci l’accesso ai tuoi dati, la rettifica, la cancellazione (art. 17 GDPR), la limitazione del trattamento e una copia in un formato portabile. Puoi revocare il consenso in qualsiasi momento in <em>Impostazioni → Pubblicità e dati</em> o <em>Impostazioni → Statistiche</em>; ciò non incide su quanto fatto prima. Scrivi a <a href="mailto:{EMAIL}">{EMAIL}</a>; rispondiamo entro un mese.</p>
<p><strong>Diritto di opposizione: quando ci basiamo sul legittimo interesse, puoi opporti in qualsiasi momento. Per statistiche e segnalazioni degli arresti anomali, disattivare Impostazioni → Statistiche vale come opposizione e ha effetto subito; per tutto il resto, scrivici.</strong></p>
<p>Le statistiche e i dati di <em>Amici</em> non sono collegati al tuo nome, alla tua email, al tuo ID Apple o al tuo account Google, quindi di solito non riusciamo a trovarli partendo da una richiesta via email (art. 11 GDPR). Per questo il gioco ha strumenti propri: <em>Elimina il mio profilo</em>, <em>Azzera le mie statistiche</em> e i passaggi della <a href="{R}it/koselig/delete-data/">pagina sull’eliminazione dei dati</a>. Per i dati pubblicitari usa le opzioni descritte nella sezione 3.</p>
<p>Puoi anche proporre reclamo a un’autorità di controllo: in Polonia il <a href="https://uodo.gov.pl/" rel="noopener">Presidente dell’Ufficio per la protezione dei dati personali (UODO)</a>, oppure l’autorità del tuo paese.</p>

<h2 id="changes">13. Modifiche e «Do Not Track»</h2>
<p>Se il gioco inizierà a fare qualcosa di nuovo con i dati, aggiorneremo questa pagina e la sua data prima che la modifica arrivi nell’app. Il nostro sito non traccia i visitatori e il gioco non è un browser, quindi nessuno dei due risponde ai segnali «Do Not Track»; le tue scelte passano dal modulo di consenso, dall’interruttore delle statistiche e dalle impostazioni del telefono.</p>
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
    s_del_p="Koselig non ha account. I progressi sono salvati sul telefono e nel tuo account iCloud (iPhone) o Google Play Games (Android). Per cancellarli, elimina l’app e la copia nel cloud; se usi <em>Amici</em>, tocca prima lì <em>Elimina il mio profilo</em>. <em>Impostazioni → Elimina i miei dati</em> nel gioco apre la <a href=\"{R}it/koselig/delete-data/\">pagina sull’eliminazione dei dati</a> con tutti i passaggi. <em>Statistiche</em> nelle impostazioni disattiva le statistiche, e <em>Azzera le mie statistiche</em>, lì accanto, cancella ciò che è ancora sul telefono; le statistiche già inviate vengono cancellate come descritto nell’<a href=\"{R}it/koselig/privacy/#retention\">informativa sulla privacy</a>.",
    # delete data
    d_title="Elimina i tuoi dati — Koselig",
    d_desc="Come eliminare i dati del gioco Koselig: l’app sul telefono, le copie in iCloud e Google Play Games, Amici, le statistiche e le segnalazioni degli arresti anomali, i dati pubblicitari.",
    d_h1="Elimina i tuoi dati",
    d_sub="Koselig di Coffee Beans Studio",
    delete_html="""
<p>In <strong>Koselig</strong> non ci sono account, quindi non c’è nessun account da eliminare, e non conserviamo i tuoi progressi sui nostri server. Qui vedi dove sono salvati i vari tipi di dati e come cancellarli. Nel gioco, <em>Impostazioni → Elimina i miei dati</em> apre questa pagina.</p>

<h2>Sul telefono</h2>
<p>Progressi, salvataggi, impostazioni, stato dell’acquisto e la tua risposta sul consenso pubblicitario sono salvati sul telefono. <strong>Per cancellare tutto, elimina l’app</strong>:</p>
<ul>
<li><strong>iPhone:</strong> tieni premuta l’icona di Koselig → <em>Rimuovi app</em> → <em>Elimina app</em>.</li>
<li><strong>Android:</strong> tieni premuta l’icona di Koselig → <em>Informazioni app</em> → <em>Disinstalla</em> (oppure <em>Spazio di archiviazione e cache → Cancella dati archiviati</em> per tenere l’app ma cancellarne i dati).</li>
</ul>
<p>Questo non annulla l’acquisto «Versione completa senza annunci»: appartiene al tuo ID Apple o al tuo account Google e si può ripristinare.</p>
<h2>Copia in iCloud (iPhone)</h2>
<p>Su iPhone il gioco copia i tuoi progressi nel tuo iCloud. Eliminare l’app non cancella questa copia, e noi non possiamo cancellarla al posto tuo. Per interrompere la copia, disattiva Koselig in <em>Impostazioni → [il tuo nome] → iCloud → Mostra tutto</em>. Puoi gestire i dati del tuo ID Apple e chiedere ad Apple di cancellarli su <a href="https://privacy.apple.com/" rel="noopener">privacy.apple.com</a>.</p>
<h2>Copia in Google Play Games (Android)</h2>
<p>Se hai effettuato l’accesso a Google Play Games, i tuoi progressi vengono copiati anche nei Giochi salvati del tuo account Google. Non possiamo cancellarli al posto tuo. Puoi:</p>
<ul>
<li>eliminare i dati di Koselig nel tuo profilo Play Games: <a href="https://play.google.com/games/profile" rel="noopener">play.google.com/games/profile</a>;</li>
<li>gestire i tuoi dati nel tuo <a href="https://myaccount.google.com" rel="noopener">account Google</a>;</li>
<li>interrompere la copia: esci da Google Play Games sul telefono, oppure non accedere.</li>
</ul>
<p>Se Koselig è ancora installato su questo o su un altro dispositivo con lo stesso ID Apple o lo stesso account Google, quel dispositivo ricopia i suoi progressi nel cloud: elimina l’app anche lì, oppure interrompi lì la copia.</p>
<h2 id="friends">Amici</h2>
<p>Tocca <em>Elimina il mio profilo</em> in <em>Amici</em> (se hai un profilo, <em>Impostazioni → Elimina i miei dati</em> te lo propone per primo). Vengono cancellati subito i tuoi dati di <em>Amici</em> sul server, i dati tecnici creati per <em>Amici</em>, il tuo profilo e l’elenco degli amici sul telefono e l’elenco degli amici nella copia nel cloud, così anche un tuo altro dispositivo lo dimentica. Google toglie i dati dalle sue copie di backup più tardi, secondo i propri tempi. I tuoi progressi nel gioco restano, compresi gli adesivi ricevuti dagli amici. Se sei offline, la cancellazione si completa la prossima volta che apri il gioco con una connessione internet.</p>
<p><strong>Tocca Elimina il mio profilo prima di eliminare il gioco.</strong> Se hai già eliminato il gioco, non serve reinstallarlo: i tuoi dati crittografati di <em>Amici</em> vengono cancellati al più tardi 30 giorni dopo l’ultima volta che hai aperto il gioco. Presso Google resta solo un identificatore tecnico casuale a cui non è collegato nient’altro. Non possiamo trovarlo partendo dalla tua email, perché non è collegato né alla tua email, né al tuo ID Apple, né al tuo account Google (articolo 11 del GDPR).</p>
<p>Per togliere una sola persona, usa <em>Rimuovi dagli amici</em>. Ciò che il suo telefono ha già ricevuto resta lì finché non ti rimuove, e dalla versione 1.0.21 non oltre 30 giorni da quando non riceve più nulla da te. Non abbiamo accesso al telefono di nessuno.</p>
<h2>Statistiche e segnalazioni degli arresti anomali</h2>
<p>Le statistiche e le segnalazioni degli arresti anomali (Google Firebase: Analytics e Crashlytics) non sono collegate al tuo nome o alla tua email. Per interromperle, disattiva <em>Statistiche</em> nelle impostazioni del gioco (oppure rifiuta nel modulo di consenso, dove compare). <em>Azzera le mie statistiche</em>, lì accanto, cancella dal telefono le statistiche e le segnalazioni non ancora inviate, e le nuove statistiche non sono più collegate alle vecchie. Le statistiche già inviate vengono cancellate come descritto nell’<a href="{R}it/koselig/privacy/#retention">informativa sulla privacy</a>.</p>
<p>Puoi anche scriverci a <a href="mailto:{EMAIL}?subject=Delete%20my%20data">{EMAIL}</a>; rispondiamo entro un mese. Dato che le statistiche non sono collegate a te, di solito non possiamo capire quali dati siano tuoi (articolo 11 del GDPR); in quel caso te lo diremo.</p>
<h2>Dati pubblicitari</h2>
<p>Gli annunci in Koselig arrivano da Google AdMob, e i dati pubblicitari sono controllati da Google. Puoi cambiare il consenso nel gioco (<em>Impostazioni → Pubblicità e dati</em>), reimpostare o eliminare l’ID pubblicità di Android (<em>Impostazioni → Privacy → Annunci</em>) e gestire i tuoi dati nella pagina <a href="https://myadcenter.google.com/" rel="noopener">Il mio centro per gli annunci</a> e in <a href="https://myaccount.google.com/data-and-privacy" rel="noopener">Dati e privacy di Google</a>.</p>
<h2>Email che ci hai inviato</h2>
<p>Per farci cancellare i tuoi messaggi, scrivi a <a href="mailto:{EMAIL}?subject=Delete%20my%20data">{EMAIL}</a> dallo stesso indirizzo. Li cancelleremo entro 30 giorni e te lo confermeremo.</p>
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
# Политика BUGS правлена 30.12 (Android, 3D — минимум по слову владельца 22:06; Meta и AppLovin убраны 30.12 — SDK уходят из Android-сборки), поддержка и
# страница игры — нет: у политики своя дата (bp_date), чтобы «Last updated» поддержки не сдвинулся без правки.
BUGS_PRIVACY_DATE_ISO = "2026-12-30"
BUGS = dict(
    date="23 December 2026", bp_date="30 December 2026",
    b_name="BUGS: Arcade Salon",
    b_nav_privacy="Privacy", b_nav_support="Support",
    # Лицензии данных карт (31.12.2026): тексты — из разбора игры backups/peredacha_3112/karty_licenzii/ITOG.md, раздел 5В;
    # формулировки Copernicus — дословно из лицензии (ст. 6(b) и 6(c)), не править.
    b_nav_data="Data licences", bd_date="31 December 2026",
    bd_title="Data Licences — BUGS: Arcade Salon",
    bd_desc="Map and terrain data in BUGS: Arcade Salon: OpenStreetMap (ODbL), swissALTI3D © swisstopo, Copernicus WorldDEM-30, Natural Earth. Download our derived map data under the ODbL.",
    bd_h1="Data Licences",
    bd_sub="BUGS: Arcade Salon · map and terrain data",
    bdata_html="""
<h2>Map data</h2>
<p>Streets, buildings and water: © <a href="https://www.openstreetmap.org/copyright">OpenStreetMap contributors</a>.</p>
<p>Available under the Open Database License (ODbL): <a href="https://www.openstreetmap.org/copyright">openstreetmap.org/copyright</a></p>
<h2 id="download">Our derived map data (ODbL)</h2>
<p>The map data the game uses for Warsaw and the Alps is a Derivative Database of OpenStreetMap. We offer it free of charge under the
<a href="https://opendatacommons.org/licenses/odbl/1-0/">Open Database License 1.0</a>, together with the method of making the alterations
(our generator scripts and settings): <a href="bugs_map_data_odbl.zip" download>bugs_map_data_odbl.zip</a> (3.7 MB). © OpenStreetMap contributors, ODbL 1.0.
The file README.txt in the archive describes the format.</p>
<h2>Alps terrain</h2>
<p>Near terrain: swissALTI3D © swisstopo (Federal Office of Topography swisstopo).</p>
<p>Far terrain: produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under
COPERNICUS by the European Union and ESA; all rights reserved.</p>
<p>The organisations in charge of the Copernicus programme by law or by delegation do not incur any liability for any use of the Copernicus WorldDEM-30.</p>
<h2>Globe</h2>
<p>Land outlines: <a href="https://www.naturalearthdata.com/">Natural Earth</a> (public domain).</p>
""",
    bp_title="Privacy Policy — BUGS: Arcade Salon",
    bp_desc="How BUGS: Arcade Salon handles your data: progress stays on your device, ads by Google AdMob, game statistics and crash reports by Google Firebase after the consent step, no accounts, no servers of our own. Legal bases, retention and your rights under the GDPR.",
    bp_h1="Privacy Policy",
    bp_sub="BUGS: Arcade Salon · <code>com.dikur.bugs</code>",
    bprivacy_html="""
<p>This policy explains what happens to your data when you play <strong>BUGS: Arcade Salon</strong> on iPhone, iPad or Android. We wrote it to match what the app actually does.</p>

<h2 id="who">Who we are</h2>
<p>BUGS (<code>com.dikur.bugs</code> on the App Store, <code>eu.coffeebeansstudio.bugs</code> on Google Play) is published by <strong>Coffee Beans Studio</strong>. The controller of your personal data under the GDPR is <strong>Dzmitry Kurtsikau</strong>, a private individual based in Poland (“we”, “us”). Postal address: {ADDRESS}. For any question about privacy, write to <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>

<h2 id="short">In short</h2>
<ul>
<li>There are <strong>no accounts</strong> and no sign-in. We never ask for your name, email or phone number.</li>
<li>Your progress and settings are <strong>stored only on your device</strong>. We have no servers of our own for the game and do not receive this file.</li>
<li>The game shows ads from <strong>Google AdMob</strong>: an optional rewarded video lets you retry a wave, continue after a crash or get in-game dollars, and interstitial ads may appear between waves and missions. Google processes device data and identifiers for this.</li>
<li>Where the law requires it (for example in the EEA, the UK and Switzerland), you are asked for <strong>consent</strong> through Google’s consent form before ads are requested. On iPhone and iPad, Apple’s <strong>tracking prompt (ATT)</strong> asks before the advertising identifier can be used.</li>
<li>To fix and balance the game we use <strong>Google Firebase</strong>: game statistics and crash reports. Where consent is required, they are on <strong>only if you agree</strong> (section 4).</li>
<li>BUGS has no in-app purchases. We do not sell personal data.</li>
</ul>

<h2 id="device">1. Data stored on your device</h2>
<p>BUGS saves the following on your device so you can continue where you left off:</p>
<ul>
<li>game progress in Classic and Arena: high scores, gold earned in battle, unlocked Salon Floors, ship upgrades, Codex discoveries, experience points and rank, medals, and the date and number of daily gifts opened;</li>
<li>in the 3D flight mode: missions and places completed, hangar dollars and upgrades, and control settings;</li>
<li>settings: sound, music, haptics, screen palette and scanlines.</li>
</ul>
<p>Next to it, the game keeps a small log of game events (for example a wave cleared, an upgrade bought with gold, an ad shown) in <code>user://telemetry.jsonl</code>, limited to 64 KB. This file is never sent to us or to anyone else; the statistics described in section 4 are separate from it.</p>
<p>Your consent choice is stored on the device by Google’s consent SDK. All of this stays on your device and is deleted when you delete the app. On iPhone and iPad, like other app data, it may be included in your own device backup (iCloud Backup or a computer), which we cannot access.</p>

<h2 id="ads">2. Advertising: Google AdMob</h2>
<p>BUGS uses the <strong>Google Mobile Ads SDK</strong> (Google AdMob) to show rewarded videos and interstitial ads. The SDK starts only after the consent step at launch (section 3). To have an ad ready, the app may load one in the background, so Google may receive data from your device <strong>even if you never see an ad</strong>.</p>
<p>Data that Google may collect and process through the SDK includes:</p>
<ul>
<li>device identifiers: on iPhone and iPad, the identifier for vendors (IDFV) and, only if you allow tracking, Apple’s advertising identifier (IDFA); on Android, the Android advertising ID;</li>
<li>your <strong>IP address</strong>, which can be used to estimate an approximate location (country or city);</li>
<li>device and app information: model, operating system and version, language, screen size, app version;</li>
<li>interactions with ads: which ads were loaded, shown, watched to the end or tapped;</li>
<li>diagnostic data about the ads SDK: performance and crash information needed to deliver ads and keep them working.</li>
</ul>
<p>Google uses this data to deliver and measure ads, to limit how often you see the same ad, to prevent fraud and abuse and — <strong>only with your consent where consent is required</strong> — to personalise ads. Without consent, Google may still show non-personalised or limited ads, which still use some device data for frequency capping, measurement and fraud prevention. Ad requests are not marked as directed at children, and ad content is limited to Google’s “T” (teen) rating on iPhone and iPad and “PG” on Android.</p>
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
<li>events about the 3D flight mode: missions started, completed or failed, crashes and continues, places finished or left, upgrades bought with in-game dollars, and the training flight finished;</li>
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


# ── Политика BUGS по-русски (/ru/bugs/privacy/, 30.12.2026) ──
# Адрес стоит в App Store Connect у русской локали (privacy_url_ru), а страницы не было — 404. Это перевод английской политики
# BUGS выше, смысл без изменений; обязывает английская (пометка в начале). Перевёл агент, юрист не вычитывал (privacy-gdpr gdpr.42).
# Правишь английскую политику BUGS — в том же коммите правь и эту.
BUGS_RU = dict(
    date="23 декабря 2026", bp_date="30 декабря 2026",
    b_name="BUGS: Arcade Salon",
    b_nav_game="BUGS", b_nav_privacy="Политика", b_nav_support="Поддержка", b_nav_data="Data licences",  # страница лицензий только английская  # «Конфиденциальность» не влезает в шапку 390 px (кадр 30.12)
    bp_title="Политика конфиденциальности — BUGS: Arcade Salon",
    bp_desc="Что BUGS: Arcade Salon делает с вашими данными: прогресс хранится на устройстве, реклама Google AdMob, статистика игры и отчёты о сбоях Google Firebase после шага согласия, без учётных записей и своих серверов. Основания, сроки хранения и ваши права по GDPR.",
    bp_h1="Политика конфиденциальности",
    bp_sub="BUGS: Arcade Salon · <code>com.dikur.bugs</code>",
    bprivacy_html="""
<p class="note">Юридически обязывающая версия — <a href="{R}bugs/privacy/" hreflang="en" lang="en">английская</a>. Это её перевод для удобства; интерфейс игры — на английском, поэтому названия кнопок даны как в игре.</p>
<p>Эта политика объясняет, что происходит с вашими данными, когда вы играете в <strong>BUGS: Arcade Salon</strong> на iPhone, iPad или Android. Мы написали её так, чтобы она совпадала с тем, что приложение делает на самом деле.</p>

<h2 id="who">Кто мы</h2>
<p>BUGS (<code>com.dikur.bugs</code> в App Store, <code>eu.coffeebeansstudio.bugs</code> в Google Play) выпускает <strong>Coffee Beans Studio</strong>. Контролёр ваших персональных данных по GDPR — <strong>Dzmitry Kurtsikau</strong>, частное лицо, Польша («мы»). Почтовый адрес: {ADDRESS}. По любому вопросу о конфиденциальности пишите на <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>

<h2 id="short">Коротко</h2>
<ul>
<li><strong>Учётных записей нет</strong>, входа нет. Мы никогда не спрашиваем ваше имя, почту или номер телефона.</li>
<li>Ваш прогресс и настройки <strong>хранятся только на вашем устройстве</strong>. Своих серверов у игры нет, и этот файл к нам не попадает.</li>
<li>В игре показывается реклама <strong>Google AdMob</strong>: ролик за награду по желанию позволяет переиграть волну, продолжить после крушения или получить игровые доллары, а между волнами и заданиями может появиться межстраничная реклама. Для этого Google обрабатывает данные и идентификаторы устройства.</li>
<li>Где этого требует закон (например, в ЕЭЗ, Великобритании и Швейцарии), до запроса рекламы у вас спрашивают <strong>согласие</strong> через форму согласия Google. На iPhone и iPad системный <strong>запрос Apple на отслеживание (ATT)</strong> спрашивает разрешения, прежде чем можно будет использовать рекламный идентификатор.</li>
<li>Чтобы чинить игру и настраивать её сложность, мы используем <strong>Google Firebase</strong>: статистику игры и отчёты о сбоях. Где нужно согласие, они включаются <strong>только если вы согласны</strong> (раздел 4).</li>
<li>Покупок в BUGS нет. Мы не продаём персональные данные.</li>
</ul>

<h2 id="device">1. Данные на вашем устройстве</h2>
<p>BUGS сохраняет на вашем устройстве, чтобы вы могли продолжить с того же места:</p>
<ul>
<li>прогресс в Classic и Arena: рекорды, золото, заработанное в бою, открытые этажи салона (Salon Floors), улучшения корабля, открытия Кодекса, очки опыта и звание, медали, дату и число открытых подарков дня;</li>
<li>в режиме полёта в 3D: пройденные задания и места, доллары ангара и улучшения, настройки управления;</li>
<li>настройки: звук, музыка, вибрация, палитра экрана и строки развёртки.</li>
</ul>
<p>Рядом игра ведёт небольшой журнал игровых событий (например, пройдена волна, куплено улучшение за золото, показана реклама) в <code>user://telemetry.jsonl</code>, не больше 64 КБ. Этот файл никогда не отправляется ни нам, ни кому-либо ещё; статистика из раздела 4 — отдельно от него.</p>
<p>Ваш выбор в форме согласия хранит на устройстве SDK согласия Google. Всё это остаётся на вашем устройстве и удаляется вместе с приложением. На iPhone и iPad, как и другие данные приложений, оно может попасть в вашу собственную резервную копию устройства (iCloud или компьютер), к которой у нас нет доступа.</p>

<h2 id="ads">2. Реклама: Google AdMob</h2>
<p>BUGS использует <strong>Google Mobile Ads SDK</strong> (Google AdMob), чтобы показывать ролики за награду и межстраничную рекламу. SDK запускается только после шага согласия при запуске (раздел 3). Чтобы реклама была готова, приложение может загружать её заранее, поэтому Google может получать данные с вашего устройства, <strong>даже если вы ни разу не увидите рекламу</strong>.</p>
<p>Данные, которые Google может собирать и обрабатывать через SDK:</p>
<ul>
<li>идентификаторы устройства: на iPhone и iPad — идентификатор для разработчика (IDFV) и, только если вы разрешили отслеживание, рекламный идентификатор Apple (IDFA); на Android — рекламный идентификатор Android;</li>
<li>ваш <strong>IP-адрес</strong>, по которому можно определить приблизительное местоположение (страну или город);</li>
<li>сведения об устройстве и приложении: модель, операционная система и её версия, язык, размер экрана, версия приложения;</li>
<li>взаимодействие с рекламой: какая реклама загружена, показана, досмотрена до конца или нажата;</li>
<li>диагностические данные рекламного SDK: производительность и сведения о сбоях, нужные, чтобы доставлять рекламу и поддерживать её работу.</li>
</ul>
<p>Google использует эти данные, чтобы доставлять и измерять рекламу, ограничивать частоту показа одного и того же объявления, предотвращать мошенничество и злоупотребления и — <strong>только с вашего согласия там, где оно требуется</strong>, — персонализировать рекламу. Без согласия Google всё равно может показывать неперсонализированную или ограниченную рекламу, которая тоже использует часть данных устройства для ограничения частоты, измерения и защиты от мошенничества. Рекламные запросы не помечены как направленные детям, а содержание рекламы ограничено рейтингом Google «T» (подростки) на iPhone и iPad и «PG» на Android.</p>
<p>Подробнее — у Google:</p>
<ul>
<li><a href="https://policies.google.com/technologies/partner-sites?hl=ru" rel="noopener">Как Google использует информацию с сайтов и из приложений, которые пользуются его сервисами</a></li>
<li><a href="https://policies.google.com/privacy?hl=ru" rel="noopener">Политика конфиденциальности Google</a></li>
<li><a href="https://www.google.com/about/company/user-consent-policy/" rel="noopener">Политика Google в отношении согласия пользователей из ЕС</a></li>
<li><a href="https://myadcenter.google.com/" rel="noopener">«Мой центр рекламы» — настройка персонализации рекламы в аккаунте Google</a></li>
</ul>

<h2 id="consent">3. Ваше согласие и как его изменить</h2>
<p>В регионах, где нужно согласие (например, в ЕЭЗ, Великобритании и Швейцарии), BUGS до запроса рекламы показывает форму согласия Google (User Messaging Platform, IAB TCF v2). Вы можете согласиться, отказаться или выбрать цели.</p>
<p>Изменить или отозвать выбор можно в любой момент <strong>кнопкой <code>PRIV</code></strong> в строке настроек на титульном экране: она снова открывает форму согласия Google. Тот же выбор управляет статистикой игры и отчётами о сбоях (раздел 4). Кнопка <code>PRIV</code> появляется только там, где выбор согласия требуется. Удаление и повторная установка приложения тоже сбрасывают ваш выбор.</p>
<p><strong>App Tracking Transparency.</strong> На iPhone и iPad BUGS один раз, через системное окно Apple, спрашивает разрешение на отслеживание, прежде чем загружается реклама. Если вы разрешите, Google может использовать IDFA, чтобы персонализировать и измерять рекламу. Если откажетесь, IDFA недоступен ни приложению, ни Google, а игра работает так же. Изменить это можно в любой момент в <em>Настройки › Конфиденциальность и безопасность › Отслеживание</em>, а рекламу самой Apple ограничить в <em>Настройки › Конфиденциальность и безопасность › Реклама от Apple</em>.</p>

<h2 id="diagnostics">4. Статистика игры и отчёты о сбоях: Google Firebase</h2>
<p>BUGS использует <strong>Google Analytics for Firebase</strong> и <strong>Firebase Crashlytics</strong> (Google). С их помощью мы видим, где игра слишком трудная или слишком лёгкая, работают ли подарок дня и реклама, и находим и чиним сбои.</p>
<p><strong>Когда они включены.</strong> После установки приложения оба выключены и остаются выключенными, пока не пройден шаг согласия при первом запуске; при следующих запусках действует уже сделанный выбор. Там, где применяется форма согласия Google (ЕЭЗ, Великобритания и Швейцария), статистика включается, только если вы согласны с целями IAB TCF 1, 7, 8, 9 и 10 (хранение информации на устройстве, измерение рекламы и контента, понимание аудитории, улучшение сервисов), а отчёты о сбоях — только при согласии с целями 1 и 10. Если вы откажетесь или шаг согласия не удастся завершить, они остаются выключенными, а игра работает так же. Если вы отзовёте выбор кнопкой <code>PRIV</code>, они снова выключатся. В остальных регионах они включаются после шага согласия на основании нашего законного интереса (раздел 7); отдельного переключателя для них там в игре нет.</p>
<p><strong>Что получает Analytics:</strong></p>
<ul>
<li>идентификатор экземпляра приложения, созданный Firebase и не связанный с вашим именем или почтой;</li>
<li>события игры: волна начата, пройдена или брошена (режим, номер волны, время игры, очки или заработанное золото); подарок дня показан, открыт или пропущен, просмотрены его шансы, и какой приз; забег за монетами окончен и сколько золота собрано; новое звание и ваши очки опыта; получена медаль;</li>
<li>события режима полёта в 3D: задание начато, выполнено или провалено, крушения и продолжения, место пройдено или покинуто, улучшение куплено за игровые доллары, учебный полёт окончен;</li>
<li>события рекламы: показана реклама (где и на какой волне), выдана награда, реклама не загрузилась, устарела или зависла, и код ошибки, чем закончился шаг согласия, ваш ответ на запрос отслеживания и доход, который AdMob сообщает за эту рекламу;</li>
<li>версия приложения и номер игровой сессии;</li>
<li>данные, которые SDK Firebase добавляет сам: первый запуск, начало сессии, время в игре, обновление приложения, модель устройства, операционная система, язык и приблизительное местоположение (страна или город).</li>
</ul>
<p>Analytics в BUGS <strong>не</strong> собирает рекламный идентификатор (IDFA) и идентификатор для разработчика (IDFV): для неё оба выключены. Рекламный SDK всё равно может их использовать, как описано в разделах 2 и 3.</p>
<p><strong>Что получает Crashlytics</strong> после сбоя: техническое состояние приложения, стек вызовов, модель устройства, версию операционной системы и идентификатор установки Crashlytics.</p>
<p>В приложении есть и компонент <strong>Firebase Remote Config</strong>, но игра им не пользуется: настройки через него не загружаются. Компоненты Firebase используют идентификатор установки Firebase, чтобы отличать одну установку приложения от другой.</p>
<p>Google обрабатывает эти данные по нашему поручению. См. <a href="https://firebase.google.com/support/privacy" rel="noopener">Конфиденциальность и безопасность в Firebase</a>.</p>

<h2 id="no">5. Чего мы не делаем</h2>
<ul>
<li>Нет учётных записей, входа, социальных функций и покупок в приложении.</li>
<li>Мы не отслеживаем вас в приложениях и на сайтах других компаний.</li>
<li>Нет доступа к контактам, фото, камере, микрофону и точному местоположению.</li>
<li>Нет уведомлений.</li>
<li>Мы не продаём персональные данные и не используем их ни для чего, кроме описанного здесь.</li>
</ul>
<p>Игра работает без сети; интернет нужен только для рекламы, формы согласия и — когда они включены — статистики игры и отчётов о сбоях.</p>

<h2 id="children">6. Дети</h2>
<p>BUGS — аркада для широкой аудитории. Она не предназначена для детей младше 16 лет — в Польше с 16 лет можно самому давать согласие на обработку своих данных — и не входит в детскую категорию. Реклама в BUGS не настроена как направленная детям. Мы сознательно не собираем персональные данные детей младше 16 лет. Если вы считаете, что ребёнок передал нам персональные данные, напишите нам, и мы их удалим.</p>

<h2 id="legal">7. Правовые основания (GDPR)</h2>
<ul>
<li><strong>Согласие</strong> (ст. 6(1)(a) GDPR; для хранения информации на устройстве или доступа к ней — также ст. 5(3) Директивы ePrivacy) — персонализированная реклама и хранение информации на устройстве или доступ к ней там, где нужно согласие; в ЕЭЗ, Великобритании и Швейцарии — также статистика игры и отчёты о сбоях. На iPhone и iPad для использования IDFA нужно ещё и ваше разрешение в системном запросе Apple на отслеживание.</li>
<li><strong>Законные интересы</strong> (ст. 6(1)(f)) — показ неперсонализированной или ограниченной рекламы, на которую живёт игра, измерение рекламы, ограничение частоты, защита от мошенничества и диагностические данные, нужные рекламному SDK для работы. Вы можете в любой момент возразить (раздел 9).</li>
<li><strong>Законные интересы</strong> (ст. 6(1)(f)) — за пределами ЕЭЗ, Великобритании и Швейцарии статистика игры и отчёты о сбоях, чтобы чинить и улучшать игру.</li>
<li><strong>Договор</strong> (ст. 6(1)(b)) — хранение вашего прогресса и настроек на устройстве, чтобы игра работала так, как вы ожидаете. Это хранение строго необходимо для игры, которую вы выбрали; данные остаются на вашем устройстве, и мы их не получаем.</li>
<li><strong>Законные интересы</strong> (ст. 6(1)(f)) — ответы на ваши письма и решение ваших вопросов.</li>
</ul>
<p>Google выступает самостоятельным контролёром данных, которые собирает через свой рекламный SDK, и нашим обработчиком — для статистики Firebase и отчётов о сбоях. Google может обрабатывать данные за пределами Европейской экономической зоны; такие передачи опираются на Рамочную программу защиты данных ЕС–США (EU–US Data Privacy Framework) и стандартные договорные условия Google.</p>

<h2 id="retention">8. Сколько хранятся данные</h2>
<ul>
<li>Данные на устройстве (прогресс, настройки, журнал событий и ваш выбор в форме согласия) хранятся там, пока вы не удалите приложение или не измените выбор.</li>
<li>Данные, которые Google собирает для рекламы, хранятся по <a href="https://policies.google.com/technologies/retention?hl=ru" rel="noopener">правилам хранения Google</a>.</li>
<li>Статистика по отдельной установке удаляется автоматически не позднее чем через 14 месяцев после её последнего использования, отчёты о сбоях — через 90 дней. Итоговые цифры, не относящиеся ни к одному игроку, могут храниться дольше.</li>
<li>Если вы нам написали, мы храним ваше письмо, только пока это нужно, чтобы ответить и решить ваш вопрос, а затем удаляем; вы можете попросить удалить его раньше.</li>
</ul>
<p>Других данных о вас мы не храним.</p>

<h2 id="rights">9. Ваши права</h2>
<p>По GDPR вы имеете право:</p>
<ul>
<li>на <strong>доступ</strong> к своим персональным данным и их копию (ст. 15);</li>
<li>на <strong>исправление</strong> неточных данных (ст. 16);</li>
<li>на <strong>удаление</strong> своих данных (ст. 17);</li>
<li>на <strong>ограничение</strong> обработки (ст. 18);</li>
<li>на <strong>переносимость данных</strong> — получить данные, которые вы нам передали, в машиночитаемом виде (ст. 20);</li>
<li><strong>возразить</strong> против обработки на основании законных интересов (ст. 21);</li>
<li><strong>отозвать согласие</strong> в любой момент, что не влияет на обработку до отзыва (ст. 7(3)), — кнопкой <code>PRIV</code> или в настройках отслеживания iOS (раздел 3).</li>
</ul>
<p>Своих игровых серверов у нас нет. Чтобы удалить всё, что игра хранит на устройстве, удалите приложение; это же останавливает статистику и отчёты о сбоях. Поскольку учётных записей в BUGS нет, обычно мы не можем определить, какие статистика, отчёты о сбоях или рекламные данные относятся именно к вам (ст. 11 GDPR), а уже отправленные удаляются автоматически, как описано в разделе 8; запросы о рекламных данных можно направить в Google по ссылкам из раздела 2. Вы всегда можете написать нам на <a href="mailto:{EMAIL}">{EMAIL}</a>; мы отвечаем в течение месяца.</p>
<p>Вы также вправе подать жалобу в надзорный орган по защите данных.</p>

<h2 id="website">10. Этот сайт</h2>
<p>coffeebeansstudio.eu — статический сайт без cookie, без аналитики и без сторонних шрифтов и скриптов. Как его хостинг (GitHub Pages) и служба доменных имён (Cloudflare) обращаются с журналами сервера, описано в <a href="{R}ru/koselig/privacy/#website">политике конфиденциальности студии</a>.</p>

<h2 id="changes">11. Изменения</h2>
<p>Если приложение начнёт делать с данными что-то новое — например, подключит новую рекламную сеть, — мы обновим эту страницу до того, как изменение попадёт в приложение, и сменим дату ниже.</p>
<p><strong>23 декабря 2026 — исправление.</strong> Прежняя версия этой страницы говорила, что в BUGS нет аналитики и отчётов о сбоях. Это устарело: в приложении уже был Google Firebase. Теперь он описан в разделе 4.</p>
""",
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
