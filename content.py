# Тексты сайта coffeebeansstudio.eu на семи языках (как в игре). Факты об игре — только из кода игры (см. README.md, раздел «Откуда факты»).
# Правило отбора: фраза проходит, если её можно проверить в коде игры или в магазине; «красивое, но непроверяемое» — нет.

DATE_ISO = "2026-12-17"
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
    name="English", short="EN", date="17 December 2026",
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
    privacy_html="""
<p>This policy explains what happens to your data when you play <strong>Koselig</strong> on iPhone or Android and when you visit <strong>coffeebeansstudio.eu</strong>. We wrote it to match what the app actually does.</p>

<h2 id="who">Who we are</h2>
<p>Koselig is published by <strong>Coffee Beans Studio</strong>. The controller of your personal data under the GDPR is <strong>Dzmitry Kurtsikau</strong>, a private individual based in Poland (“we”, “us”). Postal address: {ADDRESS}. For any question about privacy, write to <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>

<h2 id="short">In short</h2>
<ul>
<li>There are <strong>no Koselig accounts</strong> and no sign-in to us. For cloud saves only, at launch the game asks you to sign in to Google Play Games on Android; on iPhone it saves to your iCloud account and does not use Game Center. We never ask for your name, email or phone number.</li>
<li>Your progress and settings are <strong>stored on your device</strong>; on iPhone they are also copied to your own iCloud account, and on Android to your own Google Play Games account if you are signed in to it. We do not receive them.</li>
<li>The game shows ads <strong>only when you choose</strong> to watch a short rewarded video: for a hint or the <em>Stuck?</em> check, to skip a level, for the gift of the day or to open the next level right away. There are no banners and no interstitial ads. The ads come from <strong>Google AdMob</strong>, which processes device data and identifiers.</li>
<li>Where the law requires it (for example in the EEA, the UK and Switzerland), you are asked for <strong>consent</strong> through Google’s consent form before personalised ads are shown.</li>
<li>The optional <strong>“Full version, no ads”</strong> purchase is handled by Apple or Google. We never see your payment details.</li>
<li>Koselig uses <strong>Google Firebase</strong> for game statistics, crash reports and game settings. Until the consent step is done, the game sends nothing to Firebase. In the EEA, the UK and Switzerland Firebase is used only with your consent; elsewhere you can turn statistics and crash reports off. The separate <em>Statistics</em> switch in <em>Settings</em> works everywhere, and your choice there comes first. Statistics do not include your name, email or contacts. We do not sell personal data.</li>
</ul>

<h2 id="device">1. Data stored on your device</h2>
<p>Koselig saves the following on your phone so you can continue where you left off:</p>
<ul>
<li>game progress: opened levels, the current position of the pieces and your three save slots;</li>
<li>settings: sound, language, the chosen table, tray and pieces;</li>
<li>whether you own the “Full version, no ads” purchase;</li>
<li>your advertising consent choice, which is stored on the device by Google’s consent SDK.</li>
</ul>
<p>This data stays on your device and is not sent to us. It is deleted when you delete the app. <strong>On iPhone</strong>, progress and save slots are also copied to <strong>your own iCloud account</strong> (iCloud key-value storage), so you can continue on another device or after reinstalling. This copy is stored by Apple under your Apple ID; we cannot read it. You can stop it in iOS Settings → [your name] → iCloud → <em>See All</em> → Koselig. Koselig does not use <strong>Game Center</strong>: iCloud saves need only your Apple ID. The “Full version, no ads” purchase can always be restored from Apple or Google (Settings → <em>Restore</em>).</p>
<p><strong>On Android</strong>, the game asks you to sign in to <strong>Google Play Games</strong> at launch. If you are signed in, progress and save slots are also copied to your Google account (Saved Games in Google Play Games Services), so you can continue on another device or after reinstalling. Koselig has no accounts of its own. This copy is stored by Google in your account; we cannot read it, and it does not reach our servers. Through the Play Games SDK, Google receives your Play Games profile (gamer name and avatar) and the saved game data, and also collects analytics and diagnostic data on how its SDK works. See the <a href="https://policies.google.com/privacy" rel="noopener">Google Privacy Policy</a>. If you do not sign in to Google Play Games, or sign out of it, progress stays only on your phone.</p>

<h2 id="ads">2. Advertising: Google AdMob</h2>
<p>Koselig uses the <strong>Google Mobile Ads SDK</strong> (Google AdMob) to show rewarded videos. To have a video ready when you ask for one, the app starts the SDK at launch and loads one video in the background. This means Google may receive data from your device <strong>even if you never watch a video</strong>.</p>
<p>Data that Google may collect and process through the SDK includes:</p>
<ul>
<li>device identifiers: on Android the <strong>Advertising ID</strong>; on iPhone the identifier for vendors and other device signals;</li>
<li>your <strong>IP address</strong>, which can be used to estimate an approximate location (country or city);</li>
<li>device and app information: model, operating system and version, language, screen size, app version;</li>
<li>interactions with ads: which ads were loaded, shown, watched to the end or tapped.</li>
</ul>
<p>Google uses this data to deliver and measure ads, to prevent fraud and abuse and — <strong>only with your consent where consent is required</strong> — to personalise ads. Without consent, Google may still show non-personalised or limited ads, which still use some device data for frequency capping, measurement and fraud prevention.</p>
<p><strong>On iPhone</strong>, Koselig asks once for permission to track (App Tracking Transparency) before ads are loaded. If you allow it, Google may use the Apple advertising identifier (IDFA) to personalise and measure ads. If you refuse, the IDFA is not available to the app or to Google, and the game works the same. You can change this at any time in iOS Settings → Privacy &amp; Security → Tracking.</p>
<p><strong>On Android</strong>, the Google Mobile Ads SDK declares the Android Privacy Sandbox permissions for the <strong>Topics</strong> and <strong>Attribution Reporting</strong> APIs and for the Privacy Sandbox advertising ID. Where your phone supports them, Google may use them to show and measure ads; you can turn them off in your phone’s ad privacy settings.</p>
<p><strong>Other ad networks.</strong> Ads in Koselig come only from Google AdMob; we do not use mediation with other ad networks, and since version 1.0.17 the app (on Android and iPhone) contains no SDKs of other ad networks. Android versions up to and including 1.0.16 contained the SDKs of <strong>Meta Audience Network</strong> and <strong>AppLovin</strong>: they did not show ads in Koselig, but when the app started they could contact their own servers and receive technical data about your device. If you still have such a version, see the <a href="https://www.facebook.com/privacy/policy/" rel="noopener">Meta Privacy Policy</a> and the <a href="https://www.applovin.com/privacy/" rel="noopener">AppLovin Privacy Policy</a>; updating the game removes these SDKs. If we ever add another ad network, we will update this policy first.</p>
<p>Learn more from Google:</p>
<ul>
<li><a href="https://policies.google.com/technologies/partner-sites" rel="noopener">How Google uses information from sites or apps that use its services</a></li>
<li><a href="https://policies.google.com/privacy" rel="noopener">Google Privacy Policy</a></li>
<li><a href="https://www.google.com/about/company/user-consent-policy/" rel="noopener">Google EU User Consent Policy</a></li>
<li><a href="https://support.google.com/admob/answer/10113207" rel="noopener">Google’s consent tools for apps (UMP)</a></li>
<li><a href="https://myadcenter.google.com/" rel="noopener">My Ad Center — manage ad personalisation in your Google account</a></li>
</ul>

<h2 id="consent">3. Your consent and how to change it</h2>
<p>In regions where consent is required, Koselig shows Google’s consent form (User Messaging Platform) before ads are requested. You can accept, refuse or choose purposes. You can change your choice at any time in the game: <strong>Settings → Ads &amp; data</strong> (this item appears where the consent rules apply). Right below it, the separate <em>Statistics</em> item, shown to everyone, turns game statistics and crash reports on or off (see section 4). Deleting and reinstalling the app also resets your choice.</p>
<p>You can also limit ads on your device: on Android in <em>Settings → Google → Ads</em> (reset or delete the Advertising ID); on iPhone in <em>Settings → Privacy &amp; Security → Apple Advertising</em>.</p>

<h2 id="firebase">4. Game analytics and crash reports: Google Firebase</h2>
<p>Koselig uses <strong>Google Analytics for Firebase</strong>, <strong>Firebase Crashlytics</strong> and <strong>Firebase Remote Config</strong> (Google). We use them to see which levels are too hard, to find and fix crashes and to adjust game settings without an app update.</p>
<p><strong>When it is on.</strong> Where the GDPR consent rules apply (the EEA, the United Kingdom and Switzerland), analytics is turned on only if you agree in Google’s consent form to IAB TCF purposes 1, 7, 8, 9 and 10 (storing information on your device, measuring ad and content performance, understanding audiences, improving services), and crash reports only with purposes 1 and 10. Elsewhere they are on by default on the basis of our legitimate interest (section 8). Everywhere, the <em>Statistics</em> switch in <em>Settings</em> turns them on or off, and your choice there takes precedence over the consent form.</p>
<p><strong>Nothing before the consent step.</strong> Until the consent step is over — where the form is shown, until you answer it — the game sends nothing to Firebase. In particular, it does not start Remote Config and does not create a Firebase installation identifier (Firebase Installation ID). In the EEA, the UK and Switzerland, Remote Config starts only if you agree to TCF purpose 1 (storing and/or accessing information on your device); elsewhere it starts after the consent step has run. If you refuse, Remote Config does not start at all, and the game works with its built-in settings — the same values we set in Firebase. Until the consent step is over, events about how the game is used, including those from the start screen and from the consent form itself, wait only in the phone’s memory: they are not written to its storage and are not passed to Firebase. If the consent step turns statistics on, they are sent then. If you refuse, if the consent step cannot be completed (for example, without an internet connection) or if you close the game before it is over, they are deleted and never sent; turning the <em>Statistics</em> switch off deletes them as well. If you turned the <em>Statistics</em> switch on yourself earlier, statistics are sent from the start of the game, as you chose.</p>
<ul>
<li><strong>Analytics</strong> receives an app-instance identifier generated by Firebase and events about how the game is used: the map shown and why; a level entered and from where, finished (with its star rating), reset, left, resumed or skipped; steps of the gesture tutorial (a gesture tip shown, done or skipped); your first move after launch; the game going to the background (on which screen, how many seconds after launch, on which level and after how many moves); the boy’s story on the map shown or closed; hints and the <em>Stuck?</em> check; the tip that appears when there is no progress on a level for a while, shown or closed; a reward video for a hint offered, requested, watched, closed before the end, not shown due to an error or unavailable, and the ad revenue that AdMob reports for an ad shown; the gift of the day on the map shown or claimed, and how its reward was used; the card reminding you of a waiting gift, shown or closed; the card with two ways to go on after the first levels, shown, and how the next level was opened (with the purchase, as the level of the day or with a video); a hint that could not be given at that moment, and why; how the consent form, the tracking-permission request, a purchase or a reward video ended; the table material you choose; progress combined with the copy in the cloud; the request to rate the game; settings opened; the “Full version, no ads” purchase started, completed, pending or failed; and technical events about loading speed and problems at start (below). Analytics does <strong>not collect advertising identifiers</strong>: on Android, collection of the Advertising ID is turned off for Analytics, and on iPhone, collection of the IDFA and of the identifier for vendors (IDFV) is turned off for Analytics. We do not link statistics to your name or email. (Ads from AdMob may still use the advertising identifier according to your consent — see sections 2 and 3.)</li>
<li>Since version 1.0.17, <strong>Analytics</strong> also receives events about: <strong>stickers and the album</strong> — a sticker earned (which one, its level from 1 to 3, and on which level it was earned or that it came from outside a level, for example from the gift of the day or the wolf); the “new sticker” window after a win shown, and how it was closed (to the album, next, a tap outside it or the Back button on Android); the album opened (from where, and how many stickers you have), a page turned, a sticker card opened (which sticker, whether it is earned or still empty, on which page), and the album closed (how many seconds it was open, how many cards were opened and how many pages turned); <strong>the wolf and the bear mask</strong> — the wolf card shown (how it opened, how many amulets you have and whether you own the full version); every choice on the card (outwit the wolf with the bear mask, watch a video, use an amulet, come back tomorrow, skip, not now, or a tap outside the card); the wolf passed, and how; the bear mask puzzle started, a hint used in it (how it was paid for and how many pieces were in place), the puzzle started over, left unsolved or solved (seconds, moves, hints and restarts); <strong>the gift of the day box</strong> — the box opened (level, day number, whether you own the full version, and whether this is the first or the second attempt; a second attempt can be had for a second video); the board with the odds of each prize opened (with the odds shown); the box closed without taking the prize (how, and whether you had looked at the odds); the prize claimed (on which attempt and how); the rare sticker “Golden clover” from the gift is counted like any other sticker earned; <strong>the <em>Stuck?</em> menu opened</strong> — the level, seconds spent on it (in 10-second steps), moves made, hints left and how it was paid for (video, purchase or a charge from the gift of the day); <strong>reminders</strong> — steps of the permission request (our window shown, your answer in our window and in the phone’s system dialog, reminders turned on or off in <em>Settings</em>, and what prompted the request); reminders scheduled when you leave the game (how many, which kind comes first and in how many hours, or why none were scheduled); the game opened after a reminder (which reminder, how many minutes after it fired, in 10-minute steps, whether the game was started or returned from the background, and whether this was detected from your tap on the reminder or only estimated from the time, that is, the game was opened within 3 hours after the reminder); <strong>a summary of each attempt at a level</strong>, sent once at its end — how it ended (win, left, restart or skip); the first piece placed in the tray (which piece, its size, how long it took to place it, where and in which orientation); how many pieces were placed, removed, rotated and flipped, and how many drops did not fit; the active time of the attempt; and a shortened record of the moves (which piece went to which cell in which orientation, or was taken back; at most 100 characters); we use these summaries to measure how hard levels really are; <strong>the choice of the level path</strong> — after levels 2–6 the game picks one of several prepared paths of levels with different difficulty according to your pace (the time on each level compared with its usual time, plus the hints and <em>Stuck?</em> checks you used); the events are: the path assigned (at which step, the pace figures for each level, and why); the path changed later (from which to which, at which point, because the levels were too hard or too easy or because you left, and what triggered it: a win, being stuck, a skip, leaving, or the game going to the background); a faulty path setting from Remote Config rejected; for comparison, some players keep the standard path as a test group; <strong>a reward refused</strong> — a reward video outside hints did not give its reward and you saw a note about it: where (the gift of the day, the reminder of a waiting gift, skipping the wolf, the bear mask, or the card with two ways to go on) and why (no internet, no video available, the video closed before the end or did not open, ads still starting, or the ad service not starting within 20 seconds); <strong>level times and records</strong> — the time of a won level and your place among all players on that level (record, top 10%, top 25%, none, or not enough data), with the number of players compared. These events contain no name, email or advertising identifier, only what happened in the game: which sticker, which button, which moves on the board.</li>
<li>Since version 1.0.18, <strong>Analytics</strong> also receives events about: <strong>the <em>Daily level</em></strong> — the pointer on the map that introduces it at the little house shown, and whether you then tapped the house and after how many milliseconds; a Daily level started (the day number, which difficulty path and which set of levels it comes from, and how many days have passed since your last Daily level win) and solved (the same, plus seconds, hints and stars); <strong>the hunter and the bunny</strong> between levels 12 and 13 — the card shown (how it opened, how many crowbars you have and whether you own the full version); every choice on the card and in the cage level (unbolt the cage, watch a video, use a crowbar, come back tomorrow, skip, not now, or a tap outside the card); the cage level opened; the bunny passed, and how; a refused reward can now also come from this card; <strong>tables</strong> — a closed table such as <em>Forest</em> unlocked (which one, and why: the purchase or the third day on which you collected the gift of the day) and a table chosen (which one, and where: in the menu, automatically when it is given to you, or with the button that switches back to your previous table); <strong>the <em>Puzzle</em> hint</strong> — the tutorial steps that introduce it (shown, done or skipped, and after how many milliseconds), and when this introduction was shown and closed; <strong>new-version announcements</strong> — an announcement shown (which one; as a banner on the map, as the “What’s new” window or as the list of new features opened from the banner; how many times it has been shown; on which level), <em>Update</em> tapped, and how the announcement was closed; <strong>the <em>Stuck?</em> menu opened</strong> — now also whether a reward video was ready and, if not, why (for example, ads still starting, the video still loading or failing to load), and where the menu was opened from (the <em>Stuck?</em> button, the hint light bulb, the tutorial, or the tip that appears when you make no progress on a level for a while); <strong>the hint light bulb</strong> — the bulb in the bottom-right corner of a level lit up (once per level: on which level, after how many seconds of active play on it, and how many seconds after the <em>Stuck?</em> button started to sparkle); <strong>reward videos getting ready</strong> — the first video after each launch of the game ready to be shown (how many seconds after launch, how many loads failed before it, and how the consent step ended); a loaded video that went unused for about an hour and was replaced with a new one (how many minutes it had waited, and whether a new one was requested); the screen waiting for a video that was still loading after you chose to watch one (where, how many milliseconds it waited, and how it ended: the video started, it took too long, it failed to load, you chose not to wait, or you left the game or the screen); <strong>the “Full version, no ads” card after a reward video</strong> — the card shown (after how many videos you had watched to the end in this game session, after which video, and which of its two pictures it showed) and your answer (buy, or <em>Not now</em>); <strong>taps on a reward video</strong> — where the video was shown and how many milliseconds after it started you tapped on it, so that we can tell accidental taps from deliberate ones; <strong>a restored purchase</strong> — which product, and how it came back (a check with the App Store or Google Play, for example after reinstalling the game, or the <em>Restore</em> button). These events, too, contain no name, email or advertising identifier.</li>
<li><strong>Crashlytics</strong>, after a crash, receives a crash report: the technical state of the app, the stack trace, device model and OS version, and a Crashlytics installation identifier.</li>
<li><strong>Remote Config</strong> downloads game settings and sends your country, language, time zone, app and OS version, together with the Firebase installation identifier.</li>
<li><strong>Level records without names.</strong> Once a day we calculate from the statistics of all players, for each level, the best time and the times that mark the top 10% and the top 25%. Only first wins without hints are counted, impossibly fast times are discarded, and players in Poland and the USA (the developer and the testers) are not included. Only these times for each level and the number of players are sent to the game through Remote Config — no names and no data of individual players. The game compares your own time with them on your phone.</li>
</ul>
<p>The technical events tell us how fast the game starts and loads on different phones and whether the start fails. The first three are sent once per launch, the last two only when something goes wrong; like all statistics, they are sent only when statistics are on:</p>
<ul>
<li><code>boot_ready</code> — the game is ready after launch: <code>total_ms</code> and <code>process_ms</code> (time to readiness, counted from different start points), <code>consent</code> (the outcome of the consent step), <code>att</code> (the tracking-permission status on iPhone), <code>first_launch</code> (first launch after installation), <code>renderer</code>, <code>renderer_reason</code> and <code>renderer_boot_failed</code> (which graphics renderer the game uses, why, and whether starting it failed), and how long single start steps, such as the consent form, held the start screen.</li>
<li><code>perf_session</code> — loading speed: <code>ready_ms</code> (until the first frame of the game), <code>cold_ms</code> (until the start screen fades and you can play), <code>load_n</code>, <code>load_max_ms</code> and <code>load_med_ms</code> (number of level loads, the longest and the median load time), <code>hitch_ms</code> and <code>hitch_n</code> (the longest frame and the number of very long frames), <code>dur_s</code> (how long the game was in use, in seconds), <code>held</code> (whether the start was held by a window such as the consent form), <code>first</code> (first launch), <code>model</code> (phone model), <code>gpu</code> (graphics chip), <code>api</code> (graphics API), <code>reason</code> (why the report was sent) and <code>pm_v</code> (version of the report format). Times are rounded down to fixed boundaries, so they are approximate; −1 means that step was not reached.</li>
<li><code>startup_revealed</code> — the start screen has faded and the game is in your hands: <code>cold_ms</code> and <code>ready_ms</code> (time from the start of the game engine until the start screen fades and until the game is set up), <code>held_consent_ms</code>, <code>held_att_ms</code> and <code>progrev_ms</code> (how long the consent form, the tracking-permission request and the preparation of graphics held the start screen; 0 means they did not), <code>first_launch</code> (first launch after installation), <code>consent</code> (the outcome of the consent step), <code>att</code> (the tracking-permission status on iPhone) and <code>gpu</code> (graphics chip). Times are rounded down to the same fixed boundaries as in <code>perf_session</code>, so they are approximate. Since version 1.0.18 it also carries <code>net</code> and <code>net_ms</code>: whether our website answered the game’s time request (see section 6) and in how many milliseconds; the same two values are added to the event saying that a rewarded video did not load. They describe only that request, not you, and help us tell an offline phone from a missing ad.</li>
<li><code>boot_stuck</code> — the start screen got stuck: <code>gates</code> (which start steps, such as the consent form, did not finish).</li>
<li><code>remote_config_fetch_failed</code> — game settings could not be downloaded from Remote Config: <code>code</code> and <code>reason</code> (the error) and <code>since_start_ms</code> (milliseconds since launch).</li>
</ul>
<p>Google processes this data on our behalf. Analytics data and crash reports are kept only as long as needed to understand how the game is played and to fix errors, and are then deleted automatically, in accordance with Article 5(1)(e) GDPR. See <a href="https://firebase.google.com/support/privacy" rel="noopener">Privacy and security in Firebase</a>.</p>
<h2 id="purchases">5. The “Full version, no ads” purchase</h2>
<p>Koselig offers one optional in-app purchase, <strong>“Full version, no ads”</strong> (product <code>koselig.no_ads</code>; in earlier versions of the game it is called “No ads”). It opens all levels and the finale at once and lets hints, the <em>Stuck?</em> check and the gift of the day work without videos. It is processed entirely by the <strong>Apple App Store</strong> or <strong>Google Play</strong>. We do not receive your name, card or payment details. The app only receives confirmation from the store that the purchase is owned and stores that fact on your device. See the <a href="https://www.apple.com/legal/privacy/" rel="noopener">Apple Privacy Policy</a> and the <a href="https://policies.google.com/privacy" rel="noopener">Google Privacy Policy</a>.</p>

<h2 id="no">6. What we do not do</h2>
<ul>
<li>No Koselig accounts, no sign-in to us, no social features; Google Play Games on Android is used only for cloud saves, and on iPhone cloud saves use iCloud without Game Center.</li>
<li>No tracking by us across other companies’ apps or websites.</li>
<li>No access to your contacts, photos, camera, microphone or precise location.</li>
<li>We do not sell personal data and we do not use it for anything except what is described here.</li>
</ul>
<p>The app uses internet access for ads, statistics and crash reports, the purchase and cloud saves (iCloud on iPhone, Google Play Games on Android). On Android it declares only these permissions: internet and network state; vibration for haptic feedback; Google Play purchases and licence check; the advertising ID (Google’s and the Privacy Sandbox one); notifications, and setting a scheduled reminder again after the phone restarts. The rest are technical permissions of the SDKs: background tasks (WorkManager: wake lock and foreground service), basic phone state and the install referrer for Google Play and ads.</p>
<p><strong>Reminders.</strong> If you agree, Koselig shows a reminder at 18:00 by your phone’s time: that a new level is waiting on the map, that the gift of the day is waiting for you, or, once you have completed all 24 levels, that a new daily level is waiting. The game first asks you in its own window and only then asks your phone for permission to show notifications; if you say no, it does not ask again. You can turn reminders off at any time in the game (<em>Settings → Reminders</em>) or in your phone’s settings. The game sets the reminder on your phone itself: nothing is sent from our servers or from Firebase, no push token is created, and your choice is stored only on your phone.</p>
<p>To count the new level of the day and the gift of the day by the real calendar day, the game asks our website coffeebeansstudio.eu for the current time when it starts and when you return to it. Only the date and time from the reply are used; the request contains no game data and no identifiers. Like any visit to a website, it shows your IP address to the providers of our website (GitHub Pages and Cloudflare, see section 11).</p>
<p><strong>New-version announcements.</strong> Since version 1.0.18, the game also downloads the file <code>coffeebeansstudio.eu/koselig/anonsy.json</code> from our website when it starts and when you return to it, at most once an hour. The file tells the game whether a new version is out and what is new in it; the game may then show a banner on the map once, with an <em>Update</em> button that opens the game’s page in the App Store or Google Play, and, after you update, a “What’s new” window once. The request contains no game data and no identifiers. Like any visit to a website, it shows your IP address to the providers of our website (GitHub Pages and Cloudflare, see section 11).</p><p><strong>A notification about a new version.</strong> If you have allowed reminders, your phone may check the same file in the background about once a day, without the game being open: on Android with WorkManager when there is a network connection, on iPhone with Background App Refresh when iOS allows it. If a new version is out, you get a notification about it, only in the daytime (between 10:00 and 17:00 by your phone’s time); on that day you do not get the evening reminder. Also, when you leave the game, it may itself set this notification on your phone for 18:00 the next day, in place of that evening’s reminder. You get at most one notification per new version and at most one such notification a day. The check sends nothing except the request for the file, and the notification is set on your phone, not sent from our servers. To turn it off, use <em>Settings → Reminders</em> in the game or your phone’s notification settings (on Android you can also turn off only the “App updates” category); on iPhone you can also turn off Background App Refresh for Koselig.</p><p><strong>Tilting the phone.</strong> Since version 1.0.18, the map responds when you tilt your phone: the trees shift slightly to give a sense of depth. For this, while the map is on screen, the game uses the phone’s motion sensor (the gravity sensor). Its readings are used only on your phone to move the picture; they are not stored and not sent anywhere, not even to Analytics.</p>
<p>If the game asks you to rate it, it uses <strong>Google Play In-App Review</strong> or Apple’s <strong>StoreKit</strong> rating prompt. The rating window is shown and handled by Google or Apple; we do not learn whether or how you rated the game.</p>

<h2 id="children">7. Children</h2>
<p>Koselig is a general-audience puzzle game. It is not intended for children under 16 — in Poland, 16 is the age from which you can consent to the processing of your data yourself — and it is not part of a children’s category. Ads in Koselig are not configured as child-directed. We do not knowingly collect personal information from children under 16. If you believe a child has provided us with personal data, contact us and we will delete it.</p>

<h2 id="legal">8. Legal bases (GDPR)</h2>
<ul>
<li><strong>Consent</strong> (Art. 6(1)(a) GDPR; for storing or accessing information on your device, also Art. 5(3) of the ePrivacy Directive) — personalised advertising and storing or accessing information on your device where consent is required; in the EEA, the UK and Switzerland, also game statistics (analytics), crash reports and Remote Config game settings.</li>
<li><strong>Legitimate interests</strong> (Art. 6(1)(f)) — showing non-personalised ads that fund the development of the game, ad measurement and fraud prevention.</li>
<li><strong>Legitimate interests</strong> (Art. 6(1)(f)) — outside the EEA, the UK and Switzerland, game statistics, crash reports and Remote Config game settings to fix and improve the game. You can object to statistics and crash reports at any time with the <em>Statistics</em> switch.</li>
<li><strong>Contract</strong> (Art. 6(1)(b)) — delivering and restoring the “Full version, no ads” purchase.</li>
</ul>
<p>Google acts as an independent controller for the data it collects through its ads SDK. Google Play Games (Android) and iCloud (iPhone) are services of Google and Apple; they process your Play Games profile and your saved games under their own privacy policies. Google and Apple may process data outside the European Economic Area; these transfers rely on the EU–US Data Privacy Framework and on Google’s and Apple’s standard contractual clauses.</p>

<h2 id="retention">9. How long data is kept</h2>
<p>Data on your device stays there until you delete the app. The iCloud copy of your progress stays in your iCloud account. The Google Play Games copy stays in your Google account until you delete it. Analytics data and crash reports are kept only as long as needed to understand how the game is played and to fix errors, and are then deleted automatically, in accordance with Article 5(1)(e) GDPR. Data collected by Google for ads is kept according to Google’s policies. If you write to us, we keep your email only as long as needed to answer and solve your request.</p>

<h2 id="rights">10. Your rights</h2>
<p>You have the right to access, correct and delete your personal data, to restrict or object to processing, to data portability and to withdraw consent at any time. These rights are set out in Articles 15 to 21 GDPR (the right to have your data deleted, the right to erasure, is in <a href="https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32016R0679" rel="noopener">Article 17</a>), and the right to withdraw consent is in Article 7(3) GDPR. We do not hold game data on our servers. To delete your data, follow the steps on the <a href="{R}koselig/delete-data/">data deletion page</a> (in the game, <strong>Settings → Delete my data</strong> opens it): delete the app, delete the cloud copy in your Google Play Games profile, and on iPhone stop the iCloud copy in iOS Settings. In the game, <strong>Settings → Reset my statistics</strong> erases the statistics and unsent crash reports kept on your device, and new statistics are no longer tied to the old ones. Statistics already sent are not linked to you and are deleted automatically as described in section 9; you can also ask us by email to delete them, but since they are not linked to you, we usually cannot tell which data is yours (Article 11 GDPR). Requests about advertising data can be made to Google through the links above. You can always write to us at <a href="mailto:{EMAIL}">{EMAIL}</a>; we answer within one month. You also have the right to lodge a complaint with a supervisory authority — in Poland the <a href="https://uodo.gov.pl/" rel="noopener">President of the Personal Data Protection Office (UODO)</a> — or with the authority in your country.</p>

<h2 id="website">11. This website</h2>
<p>coffeebeansstudio.eu is a static website. It uses <strong>no cookies, no analytics and no third-party fonts or scripts</strong>. It is hosted on <strong>GitHub Pages</strong> (GitHub, Inc.), and it reaches you through <strong>Cloudflare</strong>, which provides its domain name service and delivers its pages. These providers may process your IP address and technical request data in server logs for security and delivery. See the <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement" rel="noopener">GitHub Privacy Statement</a> and the <a href="https://www.cloudflare.com/privacypolicy/" rel="noopener">Cloudflare Privacy Policy</a>.</p>

<h2 id="changes">12. Changes</h2>
<p>If the app starts doing something new with data — for example a new ad network or analytics — we will update this page before the change reaches the app, and change the date below.</p>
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
<p>“Full version, no ads” (called “No ads” in earlier versions) is a one-time, non-consumable purchase. It opens all levels and the finale at once and lets hints, the <em>Stuck?</em> check and the gift of the day work without videos; the number of hints and checks per level stays the same. The price is shown by the store before you pay. Payment, refunds and cancellations are handled by Apple or Google under their policies. The purchase is tied to your Apple ID or Google account and can be restored after reinstalling (Settings → <em>Restore</em>).</p>

<h2>4. Your progress</h2>
<p>Progress is stored on your device and, on iPhone, also in your own iCloud account; on Android, also in Google Play Games if you are signed in. If you delete the app or lose the device, we cannot recover progress for you; it can come back from iCloud on iPhone or from Google Play Games on Android.</p>

<h2>5. Changes and availability</h2>
<p>We may update the game — add, change or remove levels and features — and may stop offering it. We will try to keep it working, but we cannot promise it will always be available or free of bugs.</p>

<h2>6. Liability</h2>
<p>The game is provided “as is”. To the extent the law allows, we are not liable for indirect damages or loss of data. Nothing in these terms limits liability that cannot be limited by law, or your rights as a consumer under the laws of your country.</p>

<h2>7. Law</h2>
<p>These terms are governed by the law of Poland. If you are a consumer, you also keep the protection of the mandatory laws of the country where you live.</p>

<h2>8. Contact</h2>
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
        ('How do I restore the “Full version, no ads” purchase?', 'Tap ☰ in the top right corner to open Settings, then tap <em>Restore</em> next to <em>Full version, no ads</em>. Use the same Apple ID or Google account you bought it with. The purchase is checked with the store every time the game starts, so it also comes back by itself after a reinstall once the store answers.'),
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
    s_del_p="Koselig has no accounts. Progress is kept on your device and, on iPhone, in your own iCloud account; on Android, in Google Play Games if you are signed in. To delete it, delete the app and, on Android, Koselig’s data in your Play Games profile; <em>Settings → Delete my data</em> in the game opens the <a href=\"{R}koselig/delete-data/\">data deletion page</a> with all the steps, including iCloud. To stop statistics, turn off <em>Statistics</em> in Settings. Next to the <em>Statistics</em> switch, <em>Reset my statistics</em> erases the statistics and unsent crash reports kept on your device, and new statistics are no longer tied to the old ones. Statistics already sent are not linked to you and are deleted automatically after the <a href=\"{R}koselig/privacy/#retention\">retention period</a>.",
    # delete data
    d_title="Delete your data — Koselig",
    d_desc="How to delete data related to the Koselig game: the app on your phone, the iCloud and Google Play Games copies, statistics and crash reports, ad data.",
    d_h1="Delete your data",
    d_sub="Koselig by Coffee Beans Studio",
    delete_html="""
<p><strong>Koselig</strong> has no accounts, so there is no account to delete. We do not keep your progress on our servers.</p>

<p>In the game, <em>Settings → Delete my data</em> opens this page. Below is where each kind of data is kept and how to delete it.</p>

<h2>Data on your device</h2>
<p>Progress, saves, settings, the “Full version, no ads” purchase status and your ad consent choice are stored on your phone. <strong>To delete all of it, delete the app</strong>:</p>
<ul>
<li><strong>iPhone:</strong> touch and hold the Koselig icon → <em>Remove App</em> → <em>Delete App</em>.</li>
<li><strong>Android:</strong> touch and hold the Koselig icon → <em>App info</em> → <em>Uninstall</em> (or <em>Storage → Clear storage</em> to keep the app but erase its data).</li>
</ul>
<p>Deleting the app does not cancel or remove the “Full version, no ads” purchase — it belongs to your Apple ID or Google account and can be restored later.</p>

<h2>iCloud copy (iPhone)</h2>
<p>On iPhone, progress and save slots are also copied to your own iCloud account. This copy is stored by Apple under your Apple ID; we do not read it and cannot delete it, and deleting the app does not delete it. To stop the copying, turn off the Koselig switch in <em>Settings → [your name] → iCloud → See All</em>. You can manage the data of your Apple ID and request its deletion from Apple at <a href="https://privacy.apple.com/" rel="noopener">privacy.apple.com</a>.</p>
<p>Koselig does not use Game Center: iCloud saves need only your Apple ID.</p>
<h2>Google Play Games copy (Android)</h2>
<p>On Android, if you are signed in to Google Play Games, progress and save slots are also copied to Saved Games in your Google account. This copy is stored by Google; we cannot read it or delete it for you. You can:</p>
<ul>
<li>delete Koselig’s data in your Play Games profile, where you can remove the data of a single game: <a href="https://play.google.com/games/profile" rel="noopener">play.google.com/games/profile</a>;</li>
<li>manage or delete your data in your <a href="https://myaccount.google.com" rel="noopener">Google Account</a>;</li>
<li>stop the copying: sign out of Google Play Games on your phone, or do not sign in — progress then stays only on the phone.</li>
</ul>
<p>If the game is still installed and you are still signed in, your progress will be copied again the next time you play.</p>
<p>Saves inside your Google or Apple account are managed by you through Google and Apple services; we have no access to them.</p>
<p>If Koselig is also installed on another device with the same Apple ID or Google account, that device will upload its progress to the cloud again — delete the app there too, or stop the copying on it.</p>
<h2>Analytics and crash reports</h2>
<p>Statistics and crash reports (Google Firebase) are not linked to your name or email. To stop collecting them, turn off <em>Statistics</em> in the game’s <em>Settings</em> (or refuse in the consent form, where it is shown). Next to the <em>Statistics</em> switch, <em>Reset my statistics</em> erases the statistics and unsent crash reports kept on your device, and new statistics are no longer tied to the old ones. Statistics already sent are not linked to you and are deleted automatically after the retention period described in section 9 of our <a href="{R}koselig/privacy/#retention">privacy policy</a>.</p>
<p>You can also write to <a href="mailto:{EMAIL}?subject=Delete%20my%20data">{EMAIL}</a>; we reply within one month. Since statistics are not linked to you, we usually cannot tell which data is yours (Article 11 GDPR); if so, we will tell you, and the data will still be deleted automatically.</p>
<h2>Advertising data</h2>
<p>Ads in Koselig are provided by Google AdMob. Data collected by Google is controlled by Google. You can:</p>
<ul>
<li>reset or delete your Android Advertising ID: <em>Settings → Google → Ads</em>;</li>
<li>change your consent in the game: <em>Settings → Ads &amp; data</em>;</li>
<li>manage or delete data in your Google account: <a href="https://myadcenter.google.com/" rel="noopener">My Ad Center</a> and <a href="https://myaccount.google.com/data-and-privacy" rel="noopener">Google Data &amp; privacy</a>;</li>
<li>read how Google uses data from apps: <a href="https://policies.google.com/technologies/partner-sites" rel="noopener">policies.google.com</a>.</li>
</ul>

<h2>Emails to us</h2>
<p>If you wrote to us and want your messages deleted, send a request to <a href="mailto:{EMAIL}?subject=Delete%20my%20data">{EMAIL}</a> from the same address. We will delete them within 30 days and confirm.</p>
<p>More details: <a href="{R}koselig/privacy/">Privacy Policy</a>.</p>
""",
    nf_title="Page not found — Coffee Beans Studio",
    nf_h1="This page blew out like a candle",
    nf_p="The address may be wrong or the page has moved.",
    nf_cta="Back to the studio",
)

# ─────────────────────────────── РУССКИЙ ───────────────────────────────
L["ru"] = dict(
    name="Русский", short="RU", date="17 декабря 2026",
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
    privacy_html="""
<p class="note">Юридически обязывающая версия — <a href="{R}koselig/privacy/">английская</a>. Это её точный перевод для удобства.</p>
<p>Здесь описано, что происходит с вашими данными, когда вы играете в <strong>Koselig</strong> на iPhone или Android и когда заходите на <strong>coffeebeansstudio.eu</strong>. Текст написан по тому, что приложение делает на самом деле.</p>

<h2 id="who">Кто мы</h2>
<p>Koselig выпускает <strong>Coffee Beans Studio</strong>. Ответственный за ваши персональные данные (контролёр по GDPR) — <strong>Dzmitry Kurtsikau</strong>, частное лицо в Польше («мы»). Почтовый адрес: {ADDRESS}. По любым вопросам о данных пишите на <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>

<h2 id="short">Коротко</h2>
<ul>
<li><strong>Аккаунтов Koselig нет</strong>, входа к нам тоже. Только ради облачных сохранений игра при запуске предлагает войти в Google Play Games на Android; на iPhone она сохраняет прогресс в ваш iCloud и Game Center не использует. Мы не спрашиваем имя, почту или телефон.</li>
<li>Прогресс и настройки <strong>хранятся на вашем устройстве</strong>; на iPhone они ещё копируются в ваш собственный iCloud, а на Android — в ваш аккаунт Google Play Games, если вы в него вошли. Мы их не получаем.</li>
<li>Реклама — <strong>только по вашему выбору</strong>: короткий ролик за награду — за подсказку или проверку «Застрял?», за пропуск уровня, за подарок дня или чтобы сразу открыть следующий уровень. Баннеров и межстраничной рекламы нет. Ролики показывает <strong>Google AdMob</strong>, он обрабатывает данные устройства и идентификаторы.</li>
<li>Где этого требует закон (например, ЕЭЗ, Великобритания, Швейцария), перед персонализированной рекламой у вас спрашивают <strong>согласие</strong> через форму Google.</li>
<li>Необязательную покупку <strong>«Полная версия без рекламы»</strong> проводят Apple или Google. Платёжных данных мы не видим.</li>
<li>Koselig использует <strong>Google Firebase</strong> для игровой статистики, отчётов о сбоях и настроек игры. Пока окно согласия не отработало, игра ничего не отправляет в Firebase. В ЕЭЗ, Великобритании и Швейцарии Firebase работает только с вашего согласия, в остальных странах статистику и отчёты о сбоях можно выключить. Отдельный переключатель <em>Статистика</em> в <em>Настройках</em> работает везде, и ваш выбор там главнее. В статистике нет вашего имени, почты и контактов. Мы не продаём персональные данные.</li>
</ul>

<h2 id="device">1. Данные на вашем устройстве</h2>
<p>Чтобы вы могли продолжить с того же места, Koselig сохраняет на телефоне:</p>
<ul>
<li>прогресс: открытые уровни, текущую позицию фигур и три ячейки сохранений;</li>
<li>настройки: звук, язык, выбранные стол, лоток и фигуры;</li>
<li>куплена ли «Полная версия без рекламы»;</li>
<li>ваш выбор по согласию на рекламу — его хранит на устройстве SDK согласия Google.</li>
</ul>
<p>Эти данные остаются на устройстве и нам не отправляются. Они удаляются вместе с приложением. <strong>На iPhone</strong> прогресс и сохранения ещё копируются в <strong>ваш собственный iCloud</strong> (хранилище «ключ–значение» iCloud), чтобы продолжить на другом устройстве или после переустановки. Эту копию хранит Apple под вашим Apple ID; прочитать её мы не можем. Отключить можно в Настройках iOS → [ваше имя] → iCloud → <em>Показать все</em> → Koselig. <strong>Game Center</strong> Koselig не использует: для сохранений в iCloud нужен только ваш Apple ID. Покупку «Полная версия без рекламы» всегда можно восстановить у Apple или Google (Настройки → <em>Восстановить</em>).</p>
<p><strong>На Android</strong> игра при запуске предлагает войти в <strong>Google Play Games</strong>. Если вход выполнен, прогресс и сохранения ещё копируются в ваш аккаунт Google (облачные сохранения Google Play Games Services) — чтобы продолжить на другом устройстве или после переустановки. Своих аккаунтов у Koselig нет. Эту копию хранит Google в вашем аккаунте; прочитать её мы не можем, и на наши серверы она не попадает. Через SDK Play Games Google получает ваш игровой профиль (игровое имя и аватар) и данные сохранения, а также собирает аналитику и диагностику работы своего SDK. Подробнее — в <a href="https://policies.google.com/privacy" rel="noopener">Политике конфиденциальности Google</a>. Если не входить в Google Play Games или выйти из него, прогресс останется только на телефоне.</p>

<h2 id="ads">2. Реклама: Google AdMob</h2>
<p>Для роликов за награду Koselig использует <strong>Google Mobile Ads SDK</strong> (Google AdMob). Чтобы ролик был готов, когда вы его попросите, приложение запускает SDK при старте и заранее загружает один ролик. Поэтому Google может получать данные с устройства, <strong>даже если вы ни разу не смотрели ролик</strong>.</p>
<p>Через SDK Google может собирать и обрабатывать:</p>
<ul>
<li>идентификаторы устройства: на Android — <strong>рекламный идентификатор</strong>; на iPhone — идентификатор для разработчика (IDFV) и другие сигналы устройства;</li>
<li><strong>IP-адрес</strong>, по которому можно определить приблизительное местоположение (страну или город);</li>
<li>сведения об устройстве и приложении: модель, система и её версия, язык, размер экрана, версия приложения;</li>
<li>действия с рекламой: какие ролики загружены, показаны, досмотрены или нажаты.</li>
</ul>
<p>Google использует эти данные, чтобы показывать и измерять рекламу, бороться с мошенничеством и — <strong>только с вашего согласия, где оно требуется</strong> — персонализировать рекламу. Без согласия Google может показывать неперсонализированную или ограниченную рекламу; она тоже использует часть данных устройства для ограничения частоты показов, измерений и защиты от мошенничества.</p>
<p><strong>На iPhone</strong> Koselig один раз спрашивает разрешение на отслеживание (App Tracking Transparency) перед загрузкой рекламы. Если вы разрешите, Google может использовать рекламный идентификатор Apple (IDFA), чтобы подбирать и измерять рекламу. Если откажете, IDFA недоступен ни приложению, ни Google, а игра работает так же. Изменить выбор можно в любой момент: Настройки iOS → Конфиденциальность и безопасность → Отслеживание.</p>
<p><strong>На Android</strong> SDK Google Mobile Ads заявляет разрешения Privacy Sandbox для API <strong>Topics</strong> и <strong>Attribution Reporting</strong> и для рекламного идентификатора Privacy Sandbox. Если телефон их поддерживает, Google может использовать их для показа и измерения рекламы; выключить их можно в настройках конфиденциальности рекламы на телефоне.</p>
<p><strong>Другие рекламные сети.</strong> Реклама в Koselig приходит только из Google AdMob; медиацию с другими рекламными сетями мы не используем, а начиная с версии 1.0.17 в приложении (на Android и iPhone) нет SDK других рекламных сетей. Android-версии до 1.0.16 включительно содержали SDK <strong>Meta Audience Network</strong> и <strong>AppLovin</strong>: рекламу в Koselig они не показывали, но при запуске приложения могли обращаться к своим серверам и получать технические данные устройства. Если у вас ещё стоит такая версия, см. <a href="https://www.facebook.com/privacy/policy/" rel="noopener">Политику конфиденциальности Meta</a> и <a href="https://www.applovin.com/privacy/" rel="noopener">Политику конфиденциальности AppLovin</a>; обновление игры удаляет эти SDK. Если мы когда-нибудь добавим другую рекламную сеть, сначала обновим эту политику.</p>
<p>Подробнее у Google:</p>
<ul>
<li><a href="https://policies.google.com/technologies/partner-sites" rel="noopener">Как Google использует данные сайтов и приложений, где работают его сервисы</a></li>
<li><a href="https://policies.google.com/privacy" rel="noopener">Политика конфиденциальности Google</a></li>
<li><a href="https://www.google.com/about/company/user-consent-policy/" rel="noopener">Политика Google о согласии пользователей из ЕС</a></li>
<li><a href="https://support.google.com/admob/answer/10113207" rel="noopener">Инструменты согласия Google для приложений (UMP)</a></li>
<li><a href="https://myadcenter.google.com/" rel="noopener">Мой рекламный центр — персонализация рекламы в аккаунте Google</a></li>
</ul>

<h2 id="consent">3. Согласие и как его изменить</h2>
<p>Там, где согласие обязательно, Koselig показывает форму согласия Google (User Messaging Platform) до запроса рекламы. Можно согласиться, отказаться или выбрать цели. Изменить выбор можно в любой момент: <strong>Настройки → Реклама и данные</strong> (пункт виден там, где действуют правила о согласии). Сразу под ним отдельный пункт <em>Статистика</em>, который видят все, включает и выключает игровую статистику и отчёты о сбоях (см. раздел 4). Удаление и переустановка приложения тоже сбрасывают выбор.</p>
<p>Ограничить рекламу можно и в самом телефоне: на Android — <em>Настройки → Google → Реклама</em> (сбросить или удалить рекламный идентификатор); на iPhone — <em>Настройки → Конфиденциальность и безопасность → Реклама от Apple</em>.</p>

<h2 id="firebase">4. Игровая аналитика и отчёты о сбоях: Google Firebase</h2>
<p>Koselig использует <strong>Google Analytics for Firebase</strong>, <strong>Firebase Crashlytics</strong> и <strong>Firebase Remote Config</strong> (Google). С их помощью мы видим, какие уровни слишком трудные, находим и чиним сбои и меняем настройки игры без обновления приложения.</p>
<p><strong>Когда это включено.</strong> Там, где действуют правила GDPR о согласии (ЕЭЗ, Великобритания и Швейцария), аналитика включается, только если в форме согласия Google вы согласились с целями 1, 7, 8, 9 и 10 стандарта IAB TCF (хранение данных на устройстве, измерение эффективности рекламы и контента, изучение аудитории, улучшение сервисов), а отчёты о сбоях — только с целями 1 и 10. В остальных странах они включены по умолчанию на основании нашего законного интереса (раздел 8). Везде переключатель <em>Статистика</em> в <em>Настройках</em> включает и выключает их, и ваш выбор там главнее формы согласия.</p>
<p><strong>До согласия — ничего.</strong> Пока окно согласия не отработало (там, где форма показывается, — пока вы в ней не ответили), игра ничего не отправляет в Firebase. В частности, она не запускает Remote Config и не создаёт идентификатор установки Firebase (Firebase Installation ID). В ЕЭЗ, Великобритании и Швейцарии Remote Config запускается, только если вы согласились с целью 1 TCF («хранение информации на устройстве и/или доступ к ней»); в остальных странах — после того, как окно согласия отработало. Если вы отказались, Remote Config не запускается вовсе, и игра работает на встроенных настройках — тех же значениях, что заданы у нас в Firebase. Пока окно согласия не отработало, события об игре — в том числе с заставки и из самого окна согласия — ждут только в памяти телефона: на диск они не записываются и в Firebase не передаются. Если по итогам окна согласия статистика включается, они уходят тогда. Если вы отказались, если окно согласия не удалось завершить (например, без интернета) или если вы закрыли игру раньше, они стираются и не отправляются никогда; выключенный переключатель <em>Статистика</em> тоже их стирает. Если вы раньше сами включили переключатель <em>Статистика</em>, статистика уходит с начала игры — как вы выбрали.</p>
<ul>
<li><strong>Аналитика</strong> получает идентификатор экземпляра приложения, созданный Firebase, и события об игре: показана карта и почему; вход в уровень и откуда, уровень пройден (с оценкой в звёздах), сброшен, покинут, продолжен или пропущен; шаги обучения жестам (подсказка жеста показана, жест сделан или подсказка пропущена); ваш первый ход после запуска; уход игры в фон (на каком экране, через сколько секунд после запуска, на каком уровне и после скольких ходов); история мальчика на карте показана или закрыта; подсказки и проверка <em>Застрял?</em>; подсказка, которая появляется, когда на уровне долго нет продвижения, показана или закрыта; ролик за подсказку предложен, запрошен, досмотрен, закрыт до окончания, не показан из-за сбоя или недоступен, а также доход, который AdMob сообщает за показанную рекламу; подарок дня на карте показан или получен и как использована награда из него; карточка-напоминание о ждущем подарке показана или закрыта; карточка с двумя путями дальше после первых уровней показана и как открыт следующий уровень (покупкой, как уровень дня или за ролик); подсказку в этот момент дать нельзя и почему; чем закончились окно согласия, запрос разрешения на отслеживание, покупка или ролик; выбранный материал стола; прогресс объединён с копией в облаке; просьба оценить игру; открыты настройки; покупка «Полная версия без рекламы» начата, завершена, ожидает подтверждения или не удалась; а также технические события о скорости загрузки и о сбоях при запуске (см. ниже). <strong>Рекламных идентификаторов Аналитика не собирает</strong>: на Android для неё выключен сбор рекламного идентификатора, на iPhone — сбор IDFA и идентификатора для разработчика (IDFV). Статистику мы не связываем с вашим именем или почтой. (Реклама AdMob по-прежнему может использовать рекламный идентификатор — в соответствии с вашим согласием, см. разделы 2 и 3.)</li>
<li>Начиная с версии 1.0.17 <strong>Аналитика</strong> также получает события о следующем. <strong>Наклейки и альбом</strong>: получена наклейка (какая, её уровень от 1 до 3, на каком уровне игры или вне уровня — например, из подарка дня или за волка); после победы показано окно «Новая наклейка» и как его закрыли (в альбом, дальше, касанием мимо окна или кнопкой «Назад» на Android); открыт альбом (откуда и сколько у вас наклеек), перевёрнута страница, открыта карточка наклейки (какой, получена она или ещё пустая, на какой странице), альбом закрыт (сколько секунд он был открыт, сколько карточек открыто и сколько страниц перевёрнуто). <strong>Волк и маска медведя</strong>: показана карточка волка (как она открылась, сколько у вас амулетов и есть ли полная версия); каждый выбор на карточке (схитрить с маской медведя, посмотреть ролик, использовать амулет, прийти завтра, пропустить, «не сейчас», касание мимо карточки); волк пройден и как; начат пазл с маской медведя, взята подсказка в нём (чем оплачена и сколько деталей уже стояло на месте), пазл начат заново, брошен нерешённым или решён (секунды, ходы, подсказки, перезапуски). <strong>Коробка подарка дня</strong>: коробка открыта (уровень, номер дня, есть ли полная версия, первая это попытка или вторая — вторую можно получить за второй ролик); открыта доска с шансами каждого приза (с показанными шансами); коробка закрыта без получения приза (как и смотрели ли вы шансы); приз получен (с какой попытки и как). Редкая наклейка «Золотой клевер» из подарка учитывается как любая другая полученная наклейка. <strong>Открыто меню <em>Застрял?</em></strong>: уровень, секунды на уровне (шагами по 10 секунд), сделанные ходы, оставшиеся подсказки и чем оплачено (ролик, покупка, заряд из подарка дня). <strong>Напоминания</strong>: шаги запроса разрешения (показано наше окно, ваш ответ в нашем окне и в системном окне телефона, напоминания включены или выключены в <em>Настройках</em>, что вызвало запрос); напоминания, запланированные при выходе из игры (сколько, какое придёт первым и через сколько часов, или почему ни одно не запланировано); игра открыта после напоминания (какого, через сколько минут после его срабатывания — шагами по 10 минут, игра запущена или вернулась из фона, и определено ли это по нажатию на напоминание или только оценено по времени — открытие в течение 3 часов после напоминания). <strong>Итог каждой попытки пройти уровень</strong>, отправляется один раз в её конце: чем она закончилась (победа, выход, перезапуск, пропуск); первая деталь, поставленная на поднос (какая, её размер, сколько времени прошло до её установки, куда и в каком положении); сколько деталей поставлено, снято, повёрнуто и перевёрнуто и сколько раз деталь не подошла; активное время попытки; сокращённая запись ходов (какая деталь в какую клетку и в каком положении встала или была снята; не длиннее 100 знаков). По этим итогам мы измеряем, насколько трудны уровни на самом деле. <strong>Выбор пути уровней</strong>: после уровней 2–6 игра выбирает один из нескольких заранее подготовленных путей с уровнями разной трудности — по вашему темпу (время на каждом уровне в сравнении с его обычным временем, а также использованные подсказки и проверки <em>Застрял?</em>). События: путь назначен (на каком шаге, показатели темпа по каждому уровню и почему); путь позже сменён (с какого на какой, в какой момент, потому что уровни оказались слишком трудными или слишком лёгкими или вы ушли, и что к этому привело: победа, затруднение, пропуск, выход, уход игры в фон); отклонена ошибочная настройка путей из Remote Config. Для сравнения часть игроков остаётся на стандартном пути — это тестовая группа. <strong>Награда не выдана</strong>: ролик за награду (не за подсказку) не дал награду, и вы увидели об этом сообщение — где (подарок дня, напоминание о ждущем подарке, пропуск волка, маска медведя, карточка с двумя путями дальше) и почему (нет интернета, нет доступного ролика, ролик закрыт до конца или не открылся, реклама ещё запускается, рекламный сервис не запустился за 20 секунд). <strong>Время уровней и рекорды</strong>: время пройденного уровня и ваше место среди всех игроков на этом уровне (рекорд, лучшие 10 %, лучшие 25 %, нет места, мало данных) и число игроков, с которыми шло сравнение. В этих событиях нет имени, почты или рекламного идентификатора — только то, что произошло в игре: какая наклейка, какая кнопка, какие ходы на поле.</li>
<li>Начиная с версии 1.0.18 <strong>Аналитика</strong> также получает события о следующем. <strong><em>Уровень дня</em></strong>: показана подсказка на карте, которая знакомит с ним у домика, и коснулись ли вы потом домика и через сколько миллисекунд; уровень дня начат (номер дня, из какого пути по трудности и из какого набора уровней он взят и сколько дней прошло с вашей прошлой победы в уровне дня) и решён (то же, а также секунды, подсказки и звёзды). <strong>Охотник и зайка</strong> между уровнями 12 и 13: показана карточка (как она открылась, сколько у вас гвоздодёров и есть ли полная версия); каждый выбор на карточке и в уровне с клеткой (разобрать клетку, посмотреть ролик, использовать гвоздодёр, прийти завтра, пропустить, «не сейчас», касание мимо карточки); открыт уровень с клеткой; зайка пройден и как. Событие «награда не выдана» теперь может прийти и с этой карточки. <strong>Столы</strong>: открыт закрытый стол, например <em>Лес</em> (какой и почему: покупка или третий день, когда вы забрали подарок дня), и выбран стол (какой и где: в меню, автоматически, когда он пришёл в подарок, или кнопкой, которая возвращает прежний стол). <strong>Подсказка <em>Пазл</em></strong>: шаги обучения, которые знакомят с ней (шаг показан, выполнен или пропущен и через сколько миллисекунд), и когда это знакомство показано и закрыто. <strong>Анонсы новой версии</strong>: показан анонс (какой; плашкой на карте, окном «Что нового» или списком новинок, открытым с плашки; который это показ; на каком уровне), нажата кнопка <em>Обновить</em> и как анонс закрыт. <strong>Открыто меню <em>Застрял?</em></strong>: теперь ещё и был ли готов ролик за награду, а если нет — почему (например, реклама ещё запускается, ролик ещё загружается или не загрузился), и откуда открыто меню (кнопка <em>Застрял?</em>, лампочка подсказки, обучение или совет, который появляется, когда на уровне какое-то время нет продвижения). <strong>Лампочка подсказки</strong>: зажглась лампочка в правом нижнем углу уровня (один раз за уровень: на каком уровне, через сколько активных секунд на нём и через сколько секунд после того, как кнопка <em>Застрял?</em> начала искриться). <strong>Подготовка роликов за награду</strong>: первый после запуска игры ролик готов к показу (через сколько секунд после запуска, сколько раз до него ролик не удалось загрузить и чем закончился шаг согласия); загруженный ролик около часа не использовался и заменён новым (сколько минут он ждал и запрошен ли новый); вы решили посмотреть ролик, а он ещё загружался, и экран его ждал (где, сколько миллисекунд и чем закончилось: ролик начался, ждать пришлось слишком долго, ролик не загрузился, вы не стали ждать либо ушли из игры или с экрана). <strong>Карточка «Полная версия без рекламы» после ролика за награду</strong>: карточка показана (после скольких досмотренных до конца роликов за этот сеанс игры, после какого ролика и какая из двух её картинок была показана) и ваш ответ (купить или <em>Не сейчас</em>). <strong>Нажатия на ролик за награду</strong>: где показан ролик и через сколько миллисекунд после его начала вы на него нажали — чтобы отличать случайные нажатия от намеренных. <strong>Восстановленная покупка</strong>: какой товар и как он вернулся (проверка в App Store или Google Play, например после переустановки игры, или кнопка <em>Восстановить</em>). В этих событиях тоже нет имени, почты или рекламного идентификатора.</li>
<li><strong>Crashlytics</strong> после сбоя получает отчёт: техническое состояние приложения, трассировку стека, модель устройства и версию ОС, идентификатор установки Crashlytics.</li>
<li><strong>Remote Config</strong> скачивает настройки игры и передаёт страну, язык, часовой пояс, версию приложения и ОС, а также идентификатор установки Firebase.</li>
<li><strong>Рекорды уровней без имён.</strong> Раз в день мы по статистике всех игроков вычисляем для каждого уровня лучшее время и время, отделяющее лучшие 10 % и лучшие 25 %. Учитываются только первые победы без подсказок, невозможно быстрые результаты отбрасываются, игроки из Польши и США (разработчик и тестировщики) не учитываются. В игру через Remote Config передаются только эти значения по каждому уровню и число игроков — без имён и без данных отдельных игроков. Ваше собственное время игра сравнивает с ними на вашем телефоне.</li>
</ul>
<p>Технические события показывают, как быстро игра запускается и загружается на разных телефонах и не срывается ли запуск. Первые три уходят один раз за запуск, последние два — только когда что-то пошло не так; как вся статистика, они уходят только когда статистика включена:</p>
<ul>
<li><code>boot_ready</code> — игра готова после запуска: <code>total_ms</code> и <code>process_ms</code> (время до готовности, отсчитанное от разных точек старта), <code>consent</code> (чем закончилось окно согласия), <code>att</code> (статус разрешения на отслеживание на iPhone), <code>first_launch</code> (первый ли это запуск после установки), <code>renderer</code>, <code>renderer_reason</code> и <code>renderer_boot_failed</code> (каким способом отрисовки пользуется игра, почему выбран он и не сорвался ли его запуск), а также сколько отдельные шаги старта, например окно согласия, задержали заставку.</li>
<li><code>perf_session</code> — скорость загрузки: <code>ready_ms</code> (до первого кадра игры), <code>cold_ms</code> (пока заставка не растворится и можно играть), <code>load_n</code>, <code>load_max_ms</code> и <code>load_med_ms</code> (сколько раз загружались уровни, самая долгая и медианная загрузка), <code>hitch_ms</code> и <code>hitch_n</code> (самый долгий кадр и число очень долгих кадров), <code>dur_s</code> (сколько секунд игра была активна), <code>held</code> (задерживало ли старт окно, например форма согласия), <code>first</code> (первый запуск), <code>model</code> (модель телефона), <code>gpu</code> (видеочип), <code>api</code> (графический API), <code>reason</code> (почему отчёт отправлен) и <code>pm_v</code> (версия формата отчёта). Время округляется вниз до заранее заданных границ, поэтому оно приблизительное; −1 — до этого шага не дошли.</li>
<li><code>startup_revealed</code> — заставка растворилась, игра у вас в руках: <code>cold_ms</code> и <code>ready_ms</code> (время от старта движка игры до того, как растворилась заставка, и до того, как игра построена), <code>held_consent_ms</code>, <code>held_att_ms</code> и <code>progrev_ms</code> (сколько заставку задержали окно согласия, запрос разрешения на отслеживание и подготовка графики; 0 — не задерживали), <code>first_launch</code> (первый ли это запуск после установки), <code>consent</code> (чем закончилось окно согласия), <code>att</code> (статус разрешения на отслеживание на iPhone) и <code>gpu</code> (видеочип). Время округляется вниз до тех же заранее заданных границ, что и в <code>perf_session</code>, поэтому оно приблизительное. Начиная с версии 1.0.18 в нём также есть <code>net</code> и <code>net_ms</code>: ответил ли наш сайт на запрос времени (см. раздел 6) и за сколько миллисекунд; те же два значения добавляются к событию о том, что ролик за награду не загрузился. Они описывают только этот запрос, а не вас, и помогают отличить телефон без интернета от отсутствия рекламы.</li>
<li><code>boot_stuck</code> — заставка зависла: <code>gates</code> (какие шаги старта, например окно согласия, не завершились).</li>
<li><code>remote_config_fetch_failed</code> — настройки игры не удалось скачать из Remote Config: <code>code</code> и <code>reason</code> (ошибка) и <code>since_start_ms</code> (миллисекунд с запуска).</li>
</ul>
<p>Google обрабатывает эти данные по нашему поручению. Данные аналитики и отчёты о сбоях хранятся только столько, сколько нужно, чтобы понять, как играют в игру, и исправить ошибки, а затем удаляются автоматически — в соответствии со статьёй 5(1)(e) GDPR. См. <a href="https://firebase.google.com/support/privacy" rel="noopener">Конфиденциальность и безопасность в Firebase</a>.</p>
<h2 id="purchases">5. Покупка «Полная версия без рекламы»</h2>
<p>В Koselig одна необязательная покупка — <strong>«Полная версия без рекламы»</strong> (товар <code>koselig.no_ads</code>; в прежних версиях игры она называется «Без рекламы»). Она сразу открывает все уровни и финал, а подсказки, проверка «Застрял?» и подарок дня работают с ней без роликов. Её целиком проводят <strong>Apple App Store</strong> или <strong>Google Play</strong>. Мы не получаем ни имени, ни карты, ни платёжных данных. Приложение получает от магазина только подтверждение, что покупка есть, и запоминает это на устройстве. См. <a href="https://www.apple.com/legal/privacy/" rel="noopener">политику Apple</a> и <a href="https://policies.google.com/privacy" rel="noopener">политику Google</a>.</p>

<h2 id="no">6. Чего мы не делаем</h2>
<ul>
<li>Нет аккаунтов Koselig, входа к нам и социальных функций; Google Play Games на Android нужен только для облачных сохранений, а на iPhone облачные сохранения идут через iCloud, без Game Center.</li>
<li>Мы не отслеживаем вас в чужих приложениях и на чужих сайтах.</li>
<li>Нет доступа к контактам, фото, камере, микрофону и точному местоположению.</li>
<li>Мы не продаём персональные данные и не используем их ни для чего, кроме описанного здесь.</li>
</ul>
<p>Интернет приложению нужен для рекламы, статистики и отчётов о сбоях, покупки и облачных сохранений (на iPhone — iCloud, на Android — Google Play Games). На Android оно заявляет только такие разрешения: интернет и состояние сети; вибрация для тактильного отклика; покупки в Google Play и проверка лицензии; рекламный идентификатор (Google и Privacy Sandbox); уведомления и повторная установка запланированного напоминания после перезагрузки телефона. Остальное — технические разрешения SDK: фоновые задачи (WorkManager: удержание устройства в активном режиме и служба переднего плана), базовое состояние телефона и источник установки для Google Play и рекламы.</p>
<p><strong>Напоминания.</strong> Если вы согласитесь, Koselig покажет напоминание в 18:00 по времени вашего телефона: что на карте ждёт новый уровень, что вас ждёт подарок дня или, когда все 24 уровня пройдены, что ждёт новый уровень дня. Сначала игра спрашивает вас в своём окне и только потом просит у телефона разрешение на уведомления; если вы откажетесь, она больше не спрашивает. Выключить напоминания можно в любой момент в игре (<em>Настройки → Напоминания</em>) или в настройках телефона. Напоминание ставит на телефоне сама игра: с наших серверов и из Firebase ничего не приходит, push-токен не создаётся, а ваш выбор хранится только на телефоне.</p>
<p>Чтобы новый уровень дня и подарок дня считались по настоящему календарному дню, игра при запуске и при возвращении в неё спрашивает текущее время у нашего сайта coffeebeansstudio.eu. Из ответа берутся только дата и время; в запросе нет игровых данных и идентификаторов. Как и любой заход на сайт, он показывает ваш IP-адрес провайдерам сайта (GitHub Pages и Cloudflare, см. раздел 11).</p>
<p><strong>Анонсы новой версии.</strong> Начиная с версии 1.0.18 игра при запуске и при возвращении в неё также скачивает с нашего сайта файл <code>coffeebeansstudio.eu/koselig/anonsy.json</code>, не чаще раза в час. Файл сообщает игре, вышла ли новая версия и что в ней нового; тогда игра может один раз показать на карте плашку с кнопкой <em>Обновить</em>, которая открывает страницу игры в App Store или Google Play, а после обновления — один раз окно «Что нового». В запросе нет игровых данных и идентификаторов. Как и любой заход на сайт, он показывает ваш IP-адрес провайдерам сайта (GitHub Pages и Cloudflare, см. раздел 11).</p><p><strong>Уведомление о новой версии.</strong> Если вы разрешили напоминания, телефон может примерно раз в сутки проверять тот же файл в фоне, когда игра не открыта: на Android — через WorkManager при подключении к сети, на iPhone — через «Обновление контента», когда это позволяет iOS. Если вышла новая версия, вы получите о ней уведомление, только днём (с 10:00 до 17:00 по времени вашего телефона); в этот день вечернего напоминания не будет. Кроме того, когда вы выходите из игры, она сама может поставить на телефоне это уведомление на 18:00 следующего дня — вместо напоминания того вечера. О каждой новой версии приходит не больше одного уведомления, и таких уведомлений не больше одного в день. Проверка не отправляет ничего, кроме запроса файла, а уведомление ставится на самом телефоне и не приходит с наших серверов. Выключить его можно в игре (<em>Настройки → Напоминания</em>) или в настройках уведомлений телефона (на Android можно выключить только категорию «Новые версии»); на iPhone можно также выключить для Koselig «Обновление контента».</p><p><strong>Наклон телефона.</strong> Начиная с версии 1.0.18 карта откликается на наклон телефона: ёлки слегка сдвигаются, и появляется ощущение глубины. Для этого, пока карта на экране, игра использует датчик движения телефона (датчик гравитации). Его показания используются только на телефоне, чтобы сдвигать картинку; они не сохраняются и никуда не отправляются, в том числе в Аналитику.</p>
<p>Если игра просит её оценить, она делает это через <strong>Google Play In-App Review</strong> или окно оценки Apple <strong>StoreKit</strong>. Окно показывают и обрабатывают Google или Apple; мы не узнаём, поставили ли вы оценку и какую.</p>

<h2 id="children">7. Дети</h2>
<p>Koselig — головоломка для широкой аудитории. Она не предназначена для детей младше 16 лет (в Польше именно с 16 лет можно самому давать согласие на обработку своих данных) и не входит в детские категории. Реклама в Koselig не настроена как реклама для детей. Мы сознательно не собираем персональные данные детей младше 16 лет. Если вы считаете, что ребёнок передал нам такие данные, напишите нам — мы их удалим.</p>

<h2 id="legal">8. Правовые основания (GDPR)</h2>
<ul>
<li><strong>Согласие</strong> (ст. 6(1)(a) GDPR; для хранения и чтения данных на устройстве — также ст. 5(3) Директивы ePrivacy) — персонализированная реклама, а также хранение и чтение данных на устройстве, где требуется согласие; в ЕЭЗ, Великобритании и Швейцарии — также игровая статистика (аналитика), отчёты о сбоях и настройки игры через Remote Config.</li>
<li><strong>Законный интерес</strong> (ст. 6(1)(f)) — неперсонализированная реклама, которая финансирует разработку игры, измерение рекламы и защита от мошенничества.</li>
<li><strong>Законный интерес</strong> (ст. 6(1)(f)) — за пределами ЕЭЗ, Великобритании и Швейцарии игровая статистика, отчёты о сбоях и настройки игры через Remote Config, чтобы чинить и улучшать игру. Возразить против статистики и отчётов о сбоях можно в любой момент переключателем <em>Статистика</em>.</li>
<li><strong>Договор</strong> (ст. 6(1)(b)) — выдача и восстановление покупки «Полная версия без рекламы».</li>
</ul>
<p>Google — самостоятельный контролёр данных, которые собирает через свой рекламный SDK. Google Play Games (Android) и iCloud (iPhone) — сервисы Google и Apple; ваш профиль Play Games и сохранения они обрабатывают по своим политикам конфиденциальности. Google и Apple могут обрабатывать данные за пределами ЕЭЗ; такие передачи опираются на рамочное соглашение EU–US Data Privacy Framework и стандартные договорные условия Google и Apple.</p>

<h2 id="retention">9. Сроки хранения</h2>
<p>Данные на устройстве хранятся, пока вы не удалите приложение. Копия прогресса в iCloud остаётся в вашем iCloud. Копия в Google Play Games остаётся в вашем аккаунте Google, пока вы её не удалите. Данные аналитики и отчёты о сбоях хранятся только столько, сколько нужно, чтобы понять, как играют в игру, и исправить ошибки, а затем удаляются автоматически — в соответствии со статьёй 5(1)(e) GDPR. Рекламные данные Google хранятся по правилам Google. Если вы нам написали, мы храним вашу почту, пока это нужно для ответа и решения вопроса.</p>

<h2 id="rights">10. Ваши права</h2>
<p>Вы вправе получить доступ к своим данным, исправить и удалить их, ограничить обработку или возразить против неё, получить данные в переносимом виде и в любой момент отозвать согласие. Эти права закреплены в ст. 15–21 GDPR (право на удаление данных — в <a href="https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32016R0679" rel="noopener">ст. 17</a>), а право отозвать согласие — в ст. 7(3) GDPR. Игровых данных на наших серверах нет. Чтобы удалить свои данные, воспользуйтесь шагами на <a href="{R}ru/koselig/delete-data/">странице об удалении данных</a> (в игре её открывает пункт <strong>Настройки → Удалить мои данные</strong>): удалите приложение, удалите копию в профиле Google Play Games, а на iPhone остановите копирование в iCloud в настройках iOS. В игре пункт <strong>Настройки → Сбросить мою статистику</strong> стирает статистику и неотправленные отчёты о сбоях на устройстве, и новая статистика больше не связана с прежней. Уже отправленная статистика не связана с вами и удаляется автоматически, как описано в разделе 9; можно и попросить нас по почте удалить её, но раз она не связана с вами, мы, как правило, не можем понять, какие данные ваши (ст. 11 GDPR). Запросы о рекламных данных — к Google по ссылкам выше. Нам всегда можно написать: <a href="mailto:{EMAIL}">{EMAIL}</a>; мы отвечаем в течение месяца. Вы также вправе подать жалобу в надзорный орган — в Польше это <a href="https://uodo.gov.pl/" rel="noopener">Председатель Управления по защите персональных данных (UODO)</a> — или в орган своей страны.</p>

<h2 id="website">11. Этот сайт</h2>
<p>coffeebeansstudio.eu — статический сайт. На нём <strong>нет cookie, аналитики, сторонних шрифтов и скриптов</strong>. Он размещён на <strong>GitHub Pages</strong> (GitHub, Inc.), а до вас он доходит через <strong>Cloudflare</strong>: эта компания обслуживает DNS домена и доставляет страницы. Эти провайдеры могут обрабатывать ваш IP-адрес и технические данные запросов в журналах серверов для безопасности и доставки. См. <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement" rel="noopener">заявление GitHub о конфиденциальности</a> и <a href="https://www.cloudflare.com/privacypolicy/" rel="noopener">политику Cloudflare</a>.</p>

<h2 id="changes">12. Изменения</h2>
<p>Если приложение начнёт делать с данными что-то новое — например, появится другая рекламная сеть или аналитика, — мы обновим эту страницу до того, как изменение попадёт в приложение, и поменяем дату ниже.</p>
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
<p>«Полная версия без рекламы» (в прежних версиях — «Без рекламы») — разовая покупка, которая не расходуется. Она сразу открывает все уровни и финал, а подсказки, проверка «Застрял?» и подарок дня работают с ней без роликов; число подсказок и проверок на уровне не меняется. Цену показывает магазин до оплаты. Оплату, возвраты и отмены проводят Apple или Google по своим правилам. Покупка привязана к вашему Apple ID или аккаунту Google и восстанавливается после переустановки (Настройки → <em>Восстановить</em>).</p>
<h2>4. Прогресс</h2>
<p>Прогресс хранится на вашем устройстве, а на iPhone ещё и в вашем собственном iCloud; на Android — ещё и в Google Play Games, если вы в него вошли. Если удалить приложение или потерять устройство, мы восстановить прогресс не сможем; он может вернуться из iCloud на iPhone или из Google Play Games на Android.</p>
<h2>5. Изменения и доступность</h2>
<p>Мы можем обновлять игру — добавлять, менять и убирать уровни и функции — и можем прекратить её распространение. Мы стараемся, чтобы всё работало, но не обещаем, что игра всегда будет доступна и без ошибок.</p>
<h2>6. Ответственность</h2>
<p>Игра предоставляется «как есть». В пределах, разрешённых законом, мы не отвечаем за косвенный ущерб и потерю данных. Ничто здесь не ограничивает ответственность, которую нельзя ограничить по закону, и ваши права потребителя по законам вашей страны.</p>
<h2>7. Право</h2>
<p>Условия регулируются правом Польши. Если вы потребитель, за вами сохраняется защита обязательных норм страны, где вы живёте.</p>
<h2>8. Связь</h2>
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
        ('Как восстановить покупку «Полная версия без рекламы»?', 'Нажмите ☰ в правом верхнем углу, чтобы открыть Настройки, затем — <em>«Восстановить»</em> рядом с <em>«Полная версия без рекламы»</em>. Нужен тот же Apple ID или аккаунт Google, с которого была покупка. Игра сверяется с магазином при каждом запуске, так что после переустановки покупка вернётся и сама, как только магазин ответит.'),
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
    s_del_p="В Koselig нет аккаунтов. Прогресс хранится на устройстве, а на iPhone — ещё и в вашем iCloud, на Android — в Google Play Games, если вы в него вошли. Чтобы удалить его, удалите приложение, а на Android — ещё и данные Koselig в профиле Play Games; пункт <em>Настройки → Удалить мои данные</em> в игре открывает <a href=\"{R}ru/koselig/delete-data/\">страницу об удалении данных</a> со всеми шагами, включая iCloud. Статистику выключает пункт <em>Статистика</em> в настройках. Рядом с переключателем <em>Статистика</em> есть <em>Сбросить мою статистику</em>: она стирает статистику и неотправленные отчёты о сбоях на устройстве, и новая статистика больше не связана с прежней. Уже отправленная не связана с вами и удаляется сама по <a href=\"{R}ru/koselig/privacy/#retention\">сроку хранения</a>.",
    d_title="Удаление данных — Koselig",
    d_desc="Как удалить данные игры Koselig: приложение на телефоне, копии в iCloud и Google Play Games, статистика и отчёты о сбоях, рекламные данные.",
    d_h1="Удаление данных",
    d_sub="Koselig, Coffee Beans Studio",
    delete_html="""
<p>В <strong>Koselig</strong> нет аккаунтов, поэтому удалять аккаунт не нужно. Ваш прогресс на наших серверах мы не храним.</p>
<p>В игре пункт <em>Настройки → Удалить мои данные</em> открывает эту страницу. Ниже — где хранится каждый вид данных и как его удалить.</p>

<h2>Данные на устройстве</h2>
<p>Прогресс, сохранения, настройки, статус покупки «Полная версия без рекламы» и выбор по согласию на рекламу хранятся на телефоне. <strong>Чтобы удалить всё, удалите приложение</strong>:</p>
<ul>
<li><strong>iPhone:</strong> нажмите и удерживайте значок Koselig → <em>Удалить приложение</em> → <em>Удалить приложение</em>.</li>
<li><strong>Android:</strong> нажмите и удерживайте значок Koselig → <em>О приложении</em> → <em>Удалить</em> (или <em>Хранилище → Очистить хранилище</em>, чтобы оставить приложение, но стереть его данные).</li>
</ul>
<p>Удаление приложения не отменяет покупку «Полная версия без рекламы» — она принадлежит вашему Apple ID или аккаунту Google и восстанавливается позже.</p>
<h2>Копия в iCloud (iPhone)</h2>
<p>На iPhone прогресс и сохранения ещё копируются в ваш собственный iCloud. Эту копию хранит Apple под вашим Apple ID; мы её не читаем и удалить не можем, и удаление приложения её не удаляет. Чтобы остановить копирование, выключите переключатель Koselig в <em>Настройки → [ваше имя] → iCloud → Показать все</em>. Управлять данными своего Apple ID и запросить их удаление можно у Apple на <a href="https://privacy.apple.com/" rel="noopener">privacy.apple.com</a>.</p>
<p>Game Center Koselig не использует: для сохранений в iCloud нужен только ваш Apple ID.</p>
<h2>Копия в Google Play Games (Android)</h2>
<p>На Android, если вы вошли в Google Play Games, прогресс и сохранения ещё копируются в облачные сохранения вашего аккаунта Google. Эту копию хранит Google; прочитать или удалить её за вас мы не можем. Вы можете:</p>
<ul>
<li>удалить данные Koselig в профиле Play Games — там можно удалить данные отдельной игры: <a href="https://play.google.com/games/profile" rel="noopener">play.google.com/games/profile</a>;</li>
<li>управлять своими данными и удалять их в <a href="https://myaccount.google.com" rel="noopener">аккаунте Google</a>;</li>
<li>отключить копирование: выйти из Google Play Games на телефоне или не входить в него — тогда прогресс останется только на телефоне.</li>
</ul>
<p>Если игра осталась на телефоне и вы не вышли из Google Play Games, при следующей игре прогресс снова скопируется.</p>
<p>Сохранениями внутри вашего аккаунта Google или Apple управляете вы через сервисы Google и Apple; у нас к ним доступа нет.</p>
<p>Если Koselig установлена и на другом устройстве с тем же Apple ID или аккаунтом Google, то устройство снова загрузит свой прогресс в облако — удалите приложение и там или отключите на нём копирование.</p>
<h2>Аналитика и отчёты о сбоях</h2>
<p>Статистика и отчёты о сбоях (Google Firebase) не связаны с вашим именем или почтой. Чтобы остановить сбор, выключите пункт <em>Статистика</em> в <em>Настройках</em> игры (или откажитесь в окне согласия, там где оно показывается). Рядом с переключателем <em>Статистика</em> есть <em>Сбросить мою статистику</em>: она стирает статистику и неотправленные отчёты о сбоях на устройстве, и новая статистика больше не связана с прежней. Уже отправленная не связана с вами и удаляется сама по сроку хранения — см. раздел 9 нашей <a href="{R}ru/koselig/privacy/#retention">политики конфиденциальности</a>.</p>
<p>Можно и написать нам на <a href="mailto:{EMAIL}?subject=Delete%20my%20data">{EMAIL}</a> — ответим в течение месяца. Статистика не связана с вами, поэтому найти ваши данные мы, как правило, не можем (ст. 11 GDPR); тогда мы так и ответим, а данные всё равно удалятся автоматически.</p>
<h2>Рекламные данные</h2>
<p>Рекламу в Koselig показывает Google AdMob, собранными данными распоряжается Google. Вы можете:</p>
<ul>
<li>сбросить или удалить рекламный идентификатор Android: <em>Настройки → Google → Реклама</em>;</li>
<li>изменить согласие в игре: <em>Настройки → Реклама и данные</em>;</li>
<li>управлять данными в аккаунте Google: <a href="https://myadcenter.google.com/" rel="noopener">Мой рекламный центр</a> и <a href="https://myaccount.google.com/data-and-privacy" rel="noopener">Данные и конфиденциальность</a>;</li>
<li>прочитать, как Google использует данные приложений: <a href="https://policies.google.com/technologies/partner-sites" rel="noopener">policies.google.com</a>.</li>
</ul>
<h2>Письма нам</h2>
<p>Если вы нам писали и хотите, чтобы переписку удалили, отправьте запрос на <a href="mailto:{EMAIL}?subject=Delete%20my%20data">{EMAIL}</a> с того же адреса. Удалим в течение 30 дней и подтвердим.</p>
<p>Подробнее — в <a href="{R}ru/koselig/privacy/">политике конфиденциальности</a>.</p>
""",
    nf_title="Страница не найдена — Coffee Beans Studio",
    nf_h1="Эта страница погасла, как свеча",
    nf_p="Возможно, адрес набран с ошибкой или страница переехала.",
    nf_cta="Вернуться в студию",
)

# ─────────────────────────────── POLSKI ───────────────────────────────
L["pl"] = dict(
    name="Polski", short="PL", date="17 grudnia 2026",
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
    privacy_html="""
<p class="note">Wiążąca jest wersja <a href="{R}koselig/privacy/">angielska</a>. To jej tłumaczenie dla wygody.</p>
<p>Ta polityka wyjaśnia, co dzieje się z Twoimi danymi, gdy grasz w <strong>Koselig</strong> na iPhonie lub Androidzie i gdy odwiedzasz <strong>coffeebeansstudio.eu</strong>. Opisuje to, co aplikacja faktycznie robi.</p>

<h2 id="who">Kim jesteśmy</h2>
<p>Koselig wydaje <strong>Coffee Beans Studio</strong>. Administratorem Twoich danych osobowych w rozumieniu RODO jest <strong>Dzmitry Kurtsikau</strong>, osoba prywatna z Polski („my”). Adres pocztowy: {ADDRESS}. W sprawach prywatności pisz na <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>

<h2 id="short">W skrócie</h2>
<ul>
<li><strong>Nie ma kont Koselig</strong> ani logowania u nas. Wyłącznie na potrzeby zapisów w chmurze gra przy uruchomieniu proponuje zalogowanie do Google Play Games na Androidzie; na iPhonie zapisuje postęp w Twoim iCloud i nie korzysta z Game Center. Nie pytamy o imię, e-mail ani numer telefonu.</li>
<li>Postęp i ustawienia <strong>są zapisywane na Twoim urządzeniu</strong>; na iPhonie są też kopiowane do Twojego własnego iCloud, a na Androidzie — do Twojego konta Google Play Games, jeśli zalogowano się do niego na telefonie. Nie otrzymujemy ich.</li>
<li>Reklamy pojawiają się <strong>tylko wtedy, gdy sam wybierzesz</strong> krótki film z nagrodą: za podpowiedź lub sprawdzenie „Impas?”, za pominięcie poziomu, za prezent dnia albo żeby od razu otworzyć następny poziom. Nie ma banerów ani reklam pełnoekranowych. Reklamy dostarcza <strong>Google AdMob</strong>, który przetwarza dane urządzenia i identyfikatory.</li>
<li>Tam, gdzie wymaga tego prawo (np. w EOG, Wielkiej Brytanii i Szwajcarii), przed reklamami spersonalizowanymi prosimy o <strong>zgodę</strong> w formularzu Google.</li>
<li>Opcjonalny zakup <strong>„Pełna wersja bez reklam”</strong> obsługuje Apple lub Google. Nie widzimy Twoich danych płatniczych.</li>
<li>Koselig korzysta z <strong>Google Firebase</strong> do statystyk gry, raportów awarii i ustawień gry. Dopóki krok zgody się nie zakończy, gra nic nie wysyła do Firebase. W EOG, Wielkiej Brytanii i Szwajcarii Firebase działa tylko za Twoją zgodą, w pozostałych krajach statystyki i raporty awarii możesz wyłączyć. Osobny przełącznik <em>Statystyki</em> w <em>Ustawieniach</em> działa wszędzie, a Twój wybór ma tam pierwszeństwo. Statystyki nie zawierają Twojego imienia, e-maila ani kontaktów. Nie sprzedajemy danych osobowych.</li>
</ul>

<h2 id="device">1. Dane na Twoim urządzeniu</h2>
<p>Aby można było kontynuować grę, Koselig zapisuje na telefonie:</p>
<ul>
<li>postęp: odblokowane poziomy, bieżący układ klocków i trzy miejsca zapisu;</li>
<li>ustawienia: dźwięk, język, wybrany stół, tackę i klocki;</li>
<li>informację, czy masz zakup „Pełna wersja bez reklam”;</li>
<li>Twój wybór dotyczący zgody na reklamy, zapisywany na urządzeniu przez SDK zgody Google.</li>
</ul>
<p>Te dane zostają na urządzeniu i nie są do nas wysyłane. Usuwasz je razem z aplikacją. <strong>Na iPhonie</strong> postęp i zapisy są też kopiowane do <strong>Twojego własnego iCloud</strong> (magazyn klucz–wartość iCloud), aby można było grać dalej na innym urządzeniu lub po ponownej instalacji. Tę kopię przechowuje Apple w ramach Twojego Apple ID; nie możemy jej odczytać. Możesz to wyłączyć w Ustawieniach iOS → [Twoje imię] → iCloud → <em>Pokaż wszystko</em> → Koselig. Koselig nie korzysta z <strong>Game Center</strong>: do zapisów w iCloud wystarczy Twój Apple ID. Zakup „Pełna wersja bez reklam” zawsze można przywrócić z Apple lub Google (Ustawienia → <em>Przywróć</em>).</p>
<p><strong>Na Androidzie</strong> gra przy uruchomieniu proponuje zalogowanie do <strong>Google Play Games</strong>. Po zalogowaniu postęp i zapisy są też kopiowane na Twoje konto Google (zapisane gry w Google Play Games Services), aby można było grać dalej na innym urządzeniu lub po ponownej instalacji. Koselig nie ma własnych kont. Tę kopię przechowuje Google na Twoim koncie; nie możemy jej odczytać i nie trafia ona na nasze serwery. Przez SDK Play Games Google otrzymuje Twój profil gracza (nazwę gracza i awatar) oraz dane zapisu, a także zbiera dane analityczne i diagnostyczne o działaniu swojego SDK. Szczegóły: <a href="https://policies.google.com/privacy" rel="noopener">Polityka prywatności Google</a>. Jeśli nie zalogujesz się do Google Play Games albo się z niego wylogujesz, postęp zostanie tylko na telefonie.</p>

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
<p>Koselig oferuje jeden opcjonalny zakup w aplikacji — <strong>„Pełna wersja bez reklam”</strong> (produkt <code>koselig.no_ads</code>; we wcześniejszych wersjach gry nazywa się „Bez reklam”). Od razu otwiera wszystkie poziomy i finał, a podpowiedzi, sprawdzanie „Impas?” i prezent dnia działają z nim bez filmów. Obsługuje go w całości <strong>Apple App Store</strong> lub <strong>Google Play</strong>. Nie otrzymujemy Twojego imienia, karty ani danych płatniczych. Aplikacja dostaje od sklepu tylko potwierdzenie, że zakup jest Twój, i zapisuje to na urządzeniu. Zobacz <a href="https://www.apple.com/legal/privacy/" rel="noopener">politykę prywatności Apple</a> i <a href="https://policies.google.com/privacy" rel="noopener">politykę prywatności Google</a>.</p>

<h2 id="no">6. Czego nie robimy</h2>
<ul>
<li>Nie ma kont Koselig, logowania u nas ani funkcji społecznościowych; Google Play Games na Androidzie służy wyłącznie do zapisów w chmurze, a na iPhonie zapisy w chmurze idą przez iCloud, bez Game Center.</li>
<li>Nie śledzimy Cię w aplikacjach ani na stronach innych firm.</li>
<li>Nie ma dostępu do kontaktów, zdjęć, aparatu, mikrofonu ani dokładnej lokalizacji.</li>
<li>Nie sprzedajemy danych osobowych i nie używamy ich do niczego poza tym, co tu opisano.</li>
</ul>
<p>Aplikacja korzysta z internetu do reklam, statystyk i raportów awarii, zakupu oraz zapisów w chmurze (na iPhonie iCloud, na Androidzie Google Play Games). Na Androidzie deklaruje tylko te uprawnienia: internet i stan sieci; wibracje jako informację dotykową; zakupy w Google Play i weryfikację licencji; identyfikator reklamowy (Google i Privacy Sandbox); powiadomienia oraz ponowne ustawienie zaplanowanego przypomnienia po ponownym uruchomieniu telefonu. Pozostałe to techniczne uprawnienia SDK: zadania w tle (WorkManager: blokada uśpienia i usługa pierwszoplanowa), podstawowy stan telefonu oraz źródło instalacji dla Google Play i reklam.</p>
<p><strong>Przypomnienia.</strong> Jeśli się zgodzisz, Koselig pokaże przypomnienie o 18:00 według czasu Twojego telefonu: że na mapie czeka nowy poziom, że czeka na Ciebie prezent dnia albo, gdy przejdziesz wszystkie 24 poziomy, że czeka nowy poziom dnia. Najpierw gra pyta Cię we własnym oknie i dopiero potem prosi telefon o zgodę na powiadomienia; jeśli odmówisz, nie pyta ponownie. Przypomnienia możesz w każdej chwili wyłączyć w grze (<em>Ustawienia → Przypomnienia</em>) lub w ustawieniach telefonu. Przypomnienie ustawia na telefonie sama gra: nic nie jest wysyłane z naszych serwerów ani z Firebase, nie powstaje token push, a Twój wybór jest zapisany tylko na telefonie.</p>
<p>Aby nowy poziom dnia i prezent dnia liczyły się według prawdziwego dnia kalendarzowego, gra przy uruchomieniu i po powrocie do niej pyta naszą stronę coffeebeansstudio.eu o aktualny czas. Z odpowiedzi brana jest tylko data i godzina; zapytanie nie zawiera danych z gry ani identyfikatorów. Jak każde wejście na stronę, ujawnia ono Twój adres IP dostawcom naszej strony (GitHub Pages i Cloudflare, zob. sekcja 11).</p>
<p><strong>Zapowiedzi nowej wersji.</strong> Od wersji 1.0.18 gra przy uruchomieniu i po powrocie do niej pobiera też z naszej strony plik <code>coffeebeansstudio.eu/koselig/anonsy.json</code>, nie częściej niż raz na godzinę. Plik mówi grze, czy wyszła nowa wersja i co w niej nowego; wtedy gra może raz pokazać na mapie baner z przyciskiem <em>Aktualizuj</em>, który otwiera stronę gry w App Store lub Google Play, a po aktualizacji — raz okno „Co nowego”. Zapytanie nie zawiera danych z gry ani identyfikatorów. Jak każde wejście na stronę, ujawnia ono Twój adres IP dostawcom naszej strony (GitHub Pages i Cloudflare, zob. sekcja 11).</p><p><strong>Powiadomienie o nowej wersji.</strong> Jeśli zezwoliłeś na przypomnienia, telefon może mniej więcej raz na dobę sprawdzać ten sam plik w tle, gdy gra nie jest otwarta: na Androidzie przez WorkManager, gdy jest połączenie z siecią, na iPhonie przez Odświeżanie w tle, gdy pozwala na to iOS. Jeśli wyszła nowa wersja, dostaniesz o niej powiadomienie, tylko w ciągu dnia (od 10:00 do 17:00 według czasu Twojego telefonu); tego dnia nie dostaniesz wieczornego przypomnienia. Poza tym, gdy wychodzisz z gry, może ona sama ustawić na telefonie to powiadomienie na 18:00 następnego dnia, zamiast przypomnienia z tego wieczoru. O każdej nowej wersji dostaniesz najwyżej jedno powiadomienie i najwyżej jedno takie powiadomienie dziennie. Sprawdzenie nie wysyła nic poza zapytaniem o plik, a powiadomienie ustawia się na telefonie i nie przychodzi z naszych serwerów. Wyłączysz je w grze (<em>Ustawienia → Przypomnienia</em>) lub w ustawieniach powiadomień telefonu (na Androidzie możesz też wyłączyć tylko kategorię „Nowe wersje”); na iPhonie możesz też wyłączyć Odświeżanie w tle dla Koselig.</p><p><strong>Przechylanie telefonu.</strong> Od wersji 1.0.18 mapa reaguje na przechylanie telefonu: choinki lekko się przesuwają, co daje wrażenie głębi. W tym celu, gdy mapa jest na ekranie, gra korzysta z czujnika ruchu telefonu (czujnika grawitacji). Jego odczyty służą tylko na telefonie do przesuwania obrazu; nie są zapisywane ani nigdzie wysyłane, także do Analityki.</p>
<p>Jeśli gra poprosi o ocenę, korzysta z <strong>Google Play In-App Review</strong> albo okna oceny Apple <strong>StoreKit</strong>. Okno wyświetlają i obsługują Google lub Apple; nie dowiadujemy się, czy gra została oceniona ani na ile.</p>

<h2 id="children">7. Dzieci</h2>
<p>Koselig to łamigłówka dla ogólnej publiczności. Nie jest przeznaczona dla dzieci poniżej 16 lat (w Polsce zgodę na przetwarzanie swoich danych można wyrazić samodzielnie od 16. roku życia) i nie należy do kategorii dziecięcych. Reklamy w Koselig nie są skonfigurowane jako skierowane do dzieci. Świadomie nie zbieramy danych osobowych dzieci poniżej 16 lat. Jeśli uważasz, że dziecko przekazało nam takie dane, napisz — usuniemy je.</p>

<h2 id="legal">8. Podstawy prawne (RODO)</h2>
<ul>
<li><strong>Zgoda</strong> (art. 6 ust. 1 lit. a RODO; przy przechowywaniu i odczycie informacji na urządzeniu — także art. 5 ust. 3 dyrektywy ePrivacy) — reklamy spersonalizowane oraz przechowywanie i odczyt informacji na urządzeniu tam, gdzie wymagana jest zgoda; w EOG, Wielkiej Brytanii i Szwajcarii także statystyki gry (analityka), raporty awarii i ustawienia gry przez Remote Config.</li>
<li><strong>Prawnie uzasadniony interes</strong> (art. 6 ust. 1 lit. f) — reklamy niespersonalizowane finansujące rozwój gry, pomiar reklam i zapobieganie oszustwom.</li>
<li><strong>Prawnie uzasadniony interes</strong> (art. 6 ust. 1 lit. f) — poza EOG, Wielką Brytanią i Szwajcarią statystyki gry, raporty awarii i ustawienia gry przez Remote Config, aby naprawiać i ulepszać grę. Sprzeciw wobec statystyk i raportów awarii możesz wyrazić w każdej chwili przełącznikiem <em>Statystyki</em>.</li>
<li><strong>Umowa</strong> (art. 6 ust. 1 lit. b) — dostarczenie i przywrócenie zakupu „Pełna wersja bez reklam”.</li>
</ul>
<p>Google jest niezależnym administratorem danych zbieranych przez swój SDK reklamowy. Google Play Games (Android) i iCloud (iPhone) to usługi Google i Apple; Twój profil Play Games i zapisy przetwarzają one zgodnie z własnymi politykami prywatności. Google i Apple mogą przetwarzać dane poza Europejskim Obszarem Gospodarczym; takie przekazywanie opiera się na ramach EU–US Data Privacy Framework oraz standardowych klauzulach umownych Google i Apple.</p>

<h2 id="retention">9. Jak długo przechowujemy dane</h2>
<p>Dane na urządzeniu pozostają tam do usunięcia aplikacji. Kopia postępu w iCloud pozostaje na Twoim koncie iCloud. Kopia w Google Play Games pozostaje na Twoim koncie Google, dopóki jej nie usuniesz. Dane analityczne i raporty awarii są przechowywane tylko tak długo, jak to potrzebne, aby zrozumieć, jak gra jest używana, i naprawiać błędy, a następnie są automatycznie usuwane zgodnie z art. 5 ust. 1 lit. e RODO. Dane reklamowe zebrane przez Google są przechowywane zgodnie z zasadami Google. Jeśli do nas napiszesz, przechowujemy Twój e-mail tak długo, jak to potrzebne do odpowiedzi i rozwiązania sprawy.</p>

<h2 id="rights">10. Twoje prawa</h2>
<p>Masz prawo dostępu do swoich danych, ich sprostowania i usunięcia, ograniczenia przetwarzania, sprzeciwu, przenoszenia danych oraz wycofania zgody w dowolnym momencie. Prawa te określają art. 15–21 RODO (prawo do usunięcia danych — <a href="https://eur-lex.europa.eu/legal-content/PL/TXT/?uri=CELEX:32016R0679" rel="noopener">art. 17</a>), a prawo do wycofania zgody — art. 7 ust. 3 RODO. Nie przechowujemy danych gry na serwerach. Aby usunąć swoje dane, skorzystaj z kroków na <a href="{R}pl/koselig/delete-data/">stronie o usuwaniu danych</a> (w grze otwiera ją pozycja <strong>Ustawienia → Usuń moje dane</strong>): usuń aplikację, usuń kopię w profilu Google Play Games, a na iPhonie zatrzymaj kopiowanie do iCloud w ustawieniach iOS. W grze pozycja <strong>Ustawienia → Zresetuj moje statystyki</strong> usuwa statystyki i niewysłane raporty awarii zapisane na urządzeniu, a nowe statystyki nie są już powiązane z poprzednimi. Już wysłane statystyki nie są powiązane z Tobą i są usuwane automatycznie, jak opisano w sekcji 9; możesz też poprosić nas e-mailem o ich usunięcie, ale skoro nie są powiązane z Tobą, zwykle nie jesteśmy w stanie ustalić, które dane są Twoje (art. 11 RODO). Żądania dotyczące danych reklamowych kieruj do Google przez powyższe linki. Zawsze możesz napisać do nas: <a href="mailto:{EMAIL}">{EMAIL}</a>; odpowiadamy w ciągu miesiąca. Masz też prawo wnieść skargę do <a href="https://uodo.gov.pl/" rel="noopener">Prezesa Urzędu Ochrony Danych Osobowych (UODO)</a> lub do organu nadzorczego w swoim kraju.</p>

<h2 id="website">11. Ta strona</h2>
<p>coffeebeansstudio.eu to strona statyczna. Nie używa <strong>plików cookie, analityki ani zewnętrznych czcionek i skryptów</strong>. Jest hostowana w <strong>GitHub Pages</strong> (GitHub, Inc.), a do Ciebie trafia przez <strong>Cloudflare</strong>, który obsługuje DNS domeny i dostarcza strony. Ci dostawcy mogą przetwarzać Twój adres IP i dane techniczne żądań w logach serwerów w celach bezpieczeństwa i dostarczania strony. Zobacz <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement" rel="noopener">oświadczenie GitHub o prywatności</a> i <a href="https://www.cloudflare.com/privacypolicy/" rel="noopener">politykę prywatności Cloudflare</a>.</p>

<h2 id="changes">12. Zmiany</h2>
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
<p>„Pełna wersja bez reklam” (we wcześniejszych wersjach „Bez reklam”) to jednorazowy, trwały zakup. Od razu otwiera wszystkie poziomy i finał, a podpowiedzi, sprawdzanie „Impas?” i prezent dnia działają z nim bez filmów; liczba podpowiedzi i sprawdzeń na poziom się nie zmienia. Cenę pokazuje sklep przed zapłatą. Płatności, zwroty i anulowania obsługuje Apple lub Google na swoich zasadach. Zakup jest przypisany do Twojego Apple ID lub konta Google i można go przywrócić po ponownej instalacji (Ustawienia → <em>Przywróć</em>).</p>
<h2>4. Postęp</h2>
<p>Postęp jest zapisywany na Twoim urządzeniu, a na iPhonie także w Twoim własnym iCloud; na Androidzie także w Google Play Games, jeśli zalogowano się do tej usługi. Jeśli usuniesz aplikację lub stracisz urządzenie, nie odzyskamy go; może wrócić z iCloud na iPhonie lub z Google Play Games na Androidzie.</p>
<h2>5. Zmiany i dostępność</h2>
<p>Możemy aktualizować grę — dodawać, zmieniać i usuwać poziomy i funkcje — i możemy przestać ją oferować. Staramy się, żeby wszystko działało, ale nie obiecujemy, że gra zawsze będzie dostępna i wolna od błędów.</p>
<h2>6. Odpowiedzialność</h2>
<p>Gra jest udostępniana „tak jak jest”. W granicach dozwolonych przez prawo nie odpowiadamy za szkody pośrednie ani utratę danych. Nic tutaj nie ogranicza odpowiedzialności, której prawo nie pozwala ograniczyć, ani Twoich praw konsumenta wynikających z prawa Twojego kraju.</p>
<h2>7. Prawo</h2>
<p>Warunki podlegają prawu polskiemu. Jeśli jesteś konsumentem, zachowujesz ochronę bezwzględnie obowiązujących przepisów kraju, w którym mieszkasz.</p>
<h2>8. Kontakt</h2>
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
        ('Jak przywrócić zakup „Pełna wersja bez reklam”?', 'Stuknij ☰ w prawym górnym rogu, aby otworzyć Ustawienia, a potem stuknij <em>„Przywróć”</em> przy <em>„Pełna wersja bez reklam”</em>. Użyj tego samego Apple ID lub konta Google, na którym kupiłeś. Gra sprawdza zakup w sklepie przy każdym uruchomieniu, więc po ponownej instalacji wraca on sam, gdy tylko sklep odpowie.'),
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
<p><strong>Koselig</strong> nie ma kont, więc nie ma konta do usunięcia. Nie przechowujemy Twojego postępu na naszych serwerach.</p>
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
    name="Español", short="ES", date="17 de diciembre de 2026",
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
    privacy_html="""
<p class="note">La versión jurídicamente vinculante es la <a href="{R}koselig/privacy/">inglesa</a>. Esta es su traducción fiel, para tu comodidad.</p>
<p>Esta política explica qué ocurre con tus datos cuando juegas a <strong>Koselig</strong> en iPhone o Android y cuando visitas <strong>coffeebeansstudio.eu</strong>. La redactamos para que se ajuste a lo que la aplicación hace realmente.</p>

<h2 id="who">Quiénes somos</h2>
<p>Koselig lo publica <strong>Coffee Beans Studio</strong>. El responsable del tratamiento de tus datos personales según el RGPD es <strong>Dzmitry Kurtsikau</strong>, persona física establecida en Polonia («nosotros»). Dirección postal: {ADDRESS}. Para cualquier pregunta sobre privacidad, escríbenos a <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>

<h2 id="short">En resumen</h2>
<ul>
<li><strong>No hay cuentas de Koselig</strong> ni inicio de sesión con nosotros. Solo para el guardado en la nube, al iniciarse el juego te pide iniciar sesión en Google Play Games en Android; en iPhone guarda en tu cuenta de iCloud y no usa Game Center. Nunca te pedimos tu nombre, tu correo electrónico ni tu número de teléfono.</li>
<li>Tu progreso y tus ajustes <strong>se guardan en tu dispositivo</strong>; en iPhone también se copian a tu propia cuenta de iCloud y, en Android, a tu cuenta de Google Play Games si has iniciado sesión en ella. Nosotros no los recibimos.</li>
<li>El juego muestra anuncios <strong>solo cuando tú decides</strong> ver un video corto con recompensa: para una pista o la comprobación <em>¿Atascado?</em>, para saltar un nivel, para el regalo del día o para abrir ya el siguiente nivel; no hay banners ni anuncios intersticiales. Los anuncios los proporciona <strong>Google AdMob</strong>, que trata datos e identificadores del dispositivo.</li>
<li>Donde la ley lo exige (por ejemplo, en el EEE, el Reino Unido y Suiza), se te pide el <strong>consentimiento</strong> mediante el formulario de consentimiento de Google antes de mostrarte anuncios personalizados.</li>
<li>La compra opcional <strong>«Versión completa sin anuncios»</strong> la gestionan Apple o Google. Nunca vemos tus datos de pago.</li>
<li>Koselig usa <strong>Google Firebase</strong> para las estadísticas del juego, los informes de fallos y los ajustes del juego. Hasta que termina el paso de consentimiento, el juego no envía nada a Firebase. En el EEE, el Reino Unido y Suiza, Firebase solo se usa con tu consentimiento; en el resto del mundo puedes desactivar las estadísticas y los informes de fallos. El interruptor independiente <em>Estadísticas</em> de <em>Ajustes</em> funciona en todas partes, y tu elección ahí tiene prioridad. Las estadísticas no incluyen tu nombre, tu correo electrónico ni tus contactos. No vendemos datos personales.</li>
</ul>

<h2 id="device">1. Datos guardados en tu dispositivo</h2>
<p>Koselig guarda lo siguiente en tu teléfono para que puedas seguir donde lo dejaste:</p>
<ul>
<li>el progreso del juego: los niveles desbloqueados, la posición actual de las piezas y tus tres espacios de guardado;</li>
<li>los ajustes: sonido, idioma y la mesa, la bandeja y las piezas que hayas elegido;</li>
<li>si tienes la compra «Versión completa sin anuncios»;</li>
<li>tu elección sobre el consentimiento publicitario, que el SDK de consentimiento de Google guarda en el dispositivo.</li>
</ul>
<p>Estos datos permanecen en tu dispositivo y no se nos envían. Se borran al eliminar la aplicación. <strong>En iPhone</strong>, el progreso y las partidas guardadas también se copian a <strong>tu propia cuenta de iCloud</strong> (almacenamiento clave-valor de iCloud), para que puedas seguir en otro dispositivo o tras reinstalar. Esa copia la guarda Apple con tu Apple ID; nosotros no podemos leerla. Puedes desactivarla en Ajustes de iOS → [tu nombre] → iCloud → <em>Ver todo</em> → Koselig. Koselig no usa <strong>Game Center</strong>: para el guardado en iCloud basta con tu Apple ID. La compra «Versión completa sin anuncios» siempre se puede restaurar desde Apple o Google (Ajustes → <em>Restaurar</em>).</p>
<p><strong>En Android</strong>, al iniciarse, el juego te pide iniciar sesión en <strong>Google Play Games</strong>. Si has iniciado sesión, el progreso y las partidas guardadas también se copian a tu cuenta de Google (guardado en la nube de Google Play Games Services), para que puedas seguir en otro dispositivo o tras reinstalar. Koselig no tiene cuentas propias. Esa copia la guarda Google en tu cuenta; nosotros no podemos leerla y no llega a nuestros servidores. A través del SDK de Play Games, Google recibe tu perfil de jugador (nombre de jugador y avatar) y los datos guardados, y además recopila datos de analítica y diagnóstico sobre el funcionamiento de su SDK. Consulta la <a href="https://policies.google.com/privacy" rel="noopener">Política de privacidad de Google</a>. Si no inicias sesión en Google Play Games o cierras la sesión, el progreso se queda solo en el teléfono.</p>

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
<p>Koselig ofrece una única compra opcional dentro de la aplicación, <strong>«Versión completa sin anuncios»</strong> (producto <code>koselig.no_ads</code>; en versiones anteriores del juego se llama «Sin anuncios»). Abre de inmediato todos los niveles y el final, y hace que las pistas, la comprobación <em>¿Atascado?</em> y el regalo del día funcionen sin videos. La procesan íntegramente el <strong>Apple App Store</strong> o <strong>Google Play</strong>. No recibimos tu nombre, tu tarjeta ni tus datos de pago. La aplicación solo recibe de la tienda la confirmación de que tienes la compra y guarda ese dato en tu dispositivo. Consulta la <a href="https://www.apple.com/legal/privacy/" rel="noopener">Política de privacidad de Apple</a> y la <a href="https://policies.google.com/privacy" rel="noopener">Política de privacidad de Google</a>.</p>

<h2 id="no">6. Lo que no hacemos</h2>
<ul>
<li>Sin cuentas de Koselig, sin inicio de sesión con nosotros, sin funciones sociales; Google Play Games en Android solo se usa para el guardado en la nube, y en iPhone el guardado en la nube va por iCloud, sin Game Center.</li>
<li>No te rastreamos en aplicaciones ni sitios web de otras empresas.</li>
<li>Sin acceso a tus contactos, fotos, cámara, micrófono ni ubicación precisa.</li>
<li>No vendemos datos personales ni los usamos para nada más que lo descrito aquí.</li>
</ul>
<p>La aplicación usa el acceso a internet para los anuncios, las estadísticas y los informes de fallos, la compra y el guardado en la nube (iCloud en iPhone, Google Play Games en Android). En Android solo declara estos permisos: internet y estado de la red; vibración para la respuesta háptica; compras de Google Play y verificación de licencia; el ID de publicidad (de Google y de Privacy Sandbox); las notificaciones y volver a programar un recordatorio pendiente después de reiniciar el teléfono. El resto son permisos técnicos de los SDK: tareas en segundo plano (WorkManager: mantener el dispositivo activo y servicio en primer plano), el estado básico del teléfono y la fuente de instalación para Google Play y los anuncios.</p>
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
</ul>
<p>Google actúa como responsable del tratamiento independiente respecto de los datos que recopila a través de su SDK de anuncios. Google Play Games (Android) e iCloud (iPhone) son servicios de Google y Apple; tratan tu perfil de Play Games y tus partidas guardadas según sus propias políticas de privacidad. Google y Apple pueden tratar datos fuera del Espacio Económico Europeo; estas transferencias se basan en el Marco de Privacidad de Datos UE-EE. UU. (EU–US Data Privacy Framework) y en las cláusulas contractuales tipo de Google y Apple.</p>

<h2 id="retention">9. Cuánto tiempo se conservan los datos</h2>
<p>Los datos de tu dispositivo permanecen allí hasta que eliminas la aplicación. La copia del progreso en iCloud permanece en tu cuenta de iCloud. La copia en Google Play Games permanece en tu cuenta de Google hasta que la elimines. Los datos de analítica y los informes de fallos se conservan solo el tiempo necesario para entender cómo se juega y corregir errores, y después se borran automáticamente, de conformidad con el artículo 5.1.e) del RGPD. Los datos publicitarios recopilados por Google se conservan según las políticas de Google. Si nos escribes, conservamos tu correo electrónico solo el tiempo necesario para responderte y resolver tu solicitud.</p>

<h2 id="rights">10. Tus derechos</h2>
<p>Tienes derecho a acceder a tus datos personales, rectificarlos y suprimirlos, a limitar su tratamiento u oponerte a él, a la portabilidad de los datos y a retirar tu consentimiento en cualquier momento. Estos derechos figuran en los artículos 15 a 21 del RGPD (el derecho de supresión de tus datos, en el <a href="https://eur-lex.europa.eu/legal-content/ES/TXT/?uri=CELEX:32016R0679" rel="noopener">artículo 17</a>), y el derecho a retirar el consentimiento, en el artículo 7.3 del RGPD. No guardamos datos del juego en nuestros servidores. Para borrar tus datos, sigue los pasos de la <a href="{R}es/koselig/delete-data/">página sobre la eliminación de datos</a> (en el juego la abre <strong>Ajustes → Borrar mis datos</strong>): elimina la aplicación, borra la copia en tu perfil de Google Play Games y, en iPhone, detén la copia en iCloud en los ajustes de iOS. En el juego, <strong>Ajustes → Restablecer mis estadísticas</strong> borra las estadísticas y los informes de fallos sin enviar guardados en tu dispositivo, y las nuevas estadísticas ya no se vinculan con las anteriores. Las estadísticas ya enviadas no están vinculadas a ti y se eliminan automáticamente como se describe en la sección 9; también puedes pedirnos por correo que las eliminemos, aunque, como no están vinculadas a ti, normalmente no podemos saber qué datos son tuyos (artículo 11 del RGPD). Las solicitudes sobre datos publicitarios pueden dirigirse a Google a través de los enlaces anteriores. Siempre puedes escribirnos a <a href="mailto:{EMAIL}">{EMAIL}</a>; respondemos en el plazo de un mes. También tienes derecho a presentar una reclamación ante una autoridad de control —en Polonia, el <a href="https://uodo.gov.pl/" rel="noopener">Presidente de la Oficina de Protección de Datos Personales (UODO)</a>— o ante la autoridad de tu país.</p>

<h2 id="website">11. Este sitio web</h2>
<p>coffeebeansstudio.eu es un sitio web estático. No usa <strong>cookies, analítica ni fuentes o scripts de terceros</strong>. Está alojado en <strong>GitHub Pages</strong> (GitHub, Inc.), y te llega a través de <strong>Cloudflare</strong>, que presta el servicio de nombres de dominio y entrega las páginas. Estos proveedores pueden tratar tu dirección IP y datos técnicos de las solicitudes en los registros de sus servidores, por motivos de seguridad y para servir el sitio. Consulta la <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement" rel="noopener">Declaración de privacidad de GitHub</a> y la <a href="https://www.cloudflare.com/privacypolicy/" rel="noopener">Política de privacidad de Cloudflare</a>.</p>

<h2 id="changes">12. Cambios</h2>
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
<p>«Versión completa sin anuncios» (en versiones anteriores, «Sin anuncios») es una compra no consumible de pago único. Abre de inmediato todos los niveles y el final, y hace que las pistas, la comprobación <em>¿Atascado?</em> y el regalo del día funcionen sin videos; el número de pistas y comprobaciones por nivel no cambia. La tienda muestra el precio antes del pago. Los pagos, reembolsos y cancelaciones los gestionan Apple o Google según sus políticas. La compra está vinculada a tu ID de Apple o a tu cuenta de Google y puede restaurarse después de reinstalar el juego (Ajustes → <em>Restaurar</em>).</p>

<h2>4. Tu progreso</h2>
<p>El progreso se guarda en tu dispositivo y, en iPhone, también en tu propia cuenta de iCloud; en Android, también en Google Play Games si has iniciado sesión. Si eliminas la aplicación o pierdes el dispositivo, no podremos recuperarlo; puede volver desde iCloud en iPhone o desde Google Play Games en Android.</p>

<h2>5. Cambios y disponibilidad</h2>
<p>Podemos actualizar el juego —añadir, cambiar o quitar niveles y funciones— y podemos dejar de ofrecerlo. Haremos lo posible por que siga funcionando, pero no podemos prometer que esté siempre disponible ni libre de errores.</p>

<h2>6. Responsabilidad</h2>
<p>El juego se ofrece «tal cual». En la medida en que la ley lo permita, no somos responsables de daños indirectos ni de la pérdida de datos. Nada de lo dispuesto en estas condiciones limita la responsabilidad que la ley no permite limitar, ni tus derechos como consumidor conforme a las leyes de tu país.</p>

<h2>7. Legislación aplicable</h2>
<p>Estas condiciones se rigen por la legislación de Polonia. Si eres consumidor, conservas además la protección de las normas imperativas del país donde vives.</p>

<h2>8. Contacto</h2>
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
        ('¿Cómo restauro la compra «Versión completa sin anuncios»?', 'Toca ☰ en la esquina superior derecha para abrir los Ajustes y luego toca <em>Restaurar</em> junto a <em>Versión completa sin anuncios</em>. Usa el mismo ID de Apple o la misma cuenta de Google con los que la compraste. Cada vez que se inicia, el juego comprueba la compra con la tienda, así que tras una reinstalación también vuelve sola en cuanto la tienda responde.'),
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
<p><strong>Koselig</strong> no tiene cuentas, así que no hay ninguna cuenta que eliminar. No guardamos tu progreso en nuestros servidores.</p>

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
    name="Deutsch", short="DE", date="17. Dezember 2026",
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
    privacy_html="""
<p class="note">Rechtlich verbindlich ist die <a href="{R}koselig/privacy/">englische Fassung</a>. Dies ist eine genaue Übersetzung zur leichteren Orientierung.</p>
<p>Diese Erklärung beschreibt, was mit deinen Daten passiert, wenn du <strong>Koselig</strong> auf dem iPhone oder unter Android spielst und wenn du <strong>coffeebeansstudio.eu</strong> besuchst. Wir haben sie so geschrieben, dass sie dem entspricht, was die App tatsächlich tut.</p>

<h2 id="who">Wer wir sind</h2>
<p>Koselig wird von <strong>Coffee Beans Studio</strong> veröffentlicht. Verantwortlicher für deine personenbezogenen Daten im Sinne der DSGVO ist <strong>Dzmitry Kurtsikau</strong>, eine in Polen ansässige Privatperson („wir“, „uns“). Postanschrift: {ADDRESS}. Wenn du Fragen zum Datenschutz hast, schreib an <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>

<h2 id="short">Das Wichtigste in Kürze</h2>
<ul>
<li>Es gibt <strong>keine Koselig-Konten</strong> und keine Anmeldung bei uns. Nur für Cloud-Spielstände bittet dich das Spiel beim Start unter Android, dich bei Google Play Games anzumelden; auf dem iPhone speichert es in deinem iCloud und nutzt Game Center nicht. Wir fragen nie nach deinem Namen, deiner E-Mail-Adresse oder deiner Telefonnummer.</li>
<li>Dein Fortschritt und deine Einstellungen werden <strong>auf deinem Gerät gespeichert</strong>; auf dem iPhone zusätzlich in deinem eigenen iCloud, unter Android in deinem Konto bei Google Play Games, wenn du dort angemeldet bist. Wir erhalten sie nicht.</li>
<li>Das Spiel zeigt Werbung <strong>nur, wenn du dich dafür entscheidest</strong>, ein kurzes Belohnungsvideo anzusehen: für einen Tipp oder die Prüfung mit <em>Verrannt?</em>, um ein Level zu überspringen, für das Geschenk des Tages oder um das nächste Level sofort zu öffnen. Es gibt keine Banner und keine Interstitial-Anzeigen. Die Werbung stammt von <strong>Google AdMob</strong>; Google verarbeitet dabei Gerätedaten und Kennungen.</li>
<li>Wo das Gesetz es verlangt (zum Beispiel im EWR, im Vereinigten Königreich und in der Schweiz), wirst du über das Einwilligungsformular von Google um deine <strong>Einwilligung</strong> gebeten, bevor personalisierte Werbung angezeigt wird.</li>
<li>Den optionalen Kauf <strong>„Vollversion ohne Werbung“</strong> wickeln Apple oder Google ab. Deine Zahlungsdaten sehen wir nie.</li>
<li>Koselig nutzt <strong>Google Firebase</strong> für Spielstatistik, Absturzberichte und Spieleinstellungen. Bis der Einwilligungsschritt abgeschlossen ist, sendet das Spiel nichts an Firebase. Im EWR, im Vereinigten Königreich und in der Schweiz wird Firebase nur mit deiner Einwilligung genutzt; anderswo kannst du Statistik und Absturzberichte ausschalten. Der eigene Schalter <em>Statistik</em> in den <em>Einstellungen</em> funktioniert überall, und deine Wahl dort hat Vorrang. Die Statistik enthält weder deinen Namen noch deine E-Mail-Adresse oder Kontakte. Wir verkaufen keine personenbezogenen Daten.</li>
</ul>

<h2 id="device">1. Daten auf deinem Gerät</h2>
<p>Damit du dort weitermachen kannst, wo du aufgehört hast, speichert Koselig auf deinem Smartphone:</p>
<ul>
<li>Spielfortschritt: freigeschaltete Level, die aktuelle Position der Teile und deine drei Speicherplätze;</li>
<li>Einstellungen: Ton, Sprache sowie die Wahl von Tisch, Rahmen und Teilen;</li>
<li>ob du den Kauf „Vollversion ohne Werbung“ besitzt;</li>
<li>deine Entscheidung zur Werbeeinwilligung, die das Einwilligungs-SDK von Google auf dem Gerät speichert.</li>
</ul>
<p>Diese Daten bleiben auf deinem Gerät und werden nicht an uns gesendet. Sie werden gelöscht, wenn du die App löschst. <strong>Auf dem iPhone</strong> werden Fortschritt und Spielstände zusätzlich in <strong>dein eigenes iCloud</strong> kopiert (iCloud-Schlüssel-Wert-Speicher), damit du auf einem anderen Gerät oder nach einer Neuinstallation weiterspielen kannst. Diese Kopie speichert Apple unter deiner Apple-ID; wir können sie nicht lesen. Du kannst das in den iOS-Einstellungen → [dein Name] → iCloud → <em>Alle anzeigen</em> → Koselig ausschalten. <strong>Game Center</strong> nutzt Koselig nicht: Für die iCloud-Spielstände genügt deine Apple-ID. Der Kauf „Vollversion ohne Werbung“ lässt sich jederzeit über Apple oder Google wiederherstellen (Einstellungen → <em>Wiederherstellen</em>).</p>
<p><strong>Unter Android</strong> bittet dich das Spiel beim Start, dich bei <strong>Google Play Games</strong> anzumelden. Bist du angemeldet, werden Fortschritt und Spielstände zusätzlich in deinem Google-Konto gespeichert (gespeicherte Spiele der Google Play Games Services) – so kannst du auf einem anderen Gerät oder nach einer Neuinstallation weiterspielen. Eigene Konten hat Koselig nicht. Diese Kopie speichert Google in deinem Konto; wir können sie nicht lesen, und sie gelangt nicht auf unsere Server. Über das Play-Games-SDK erhält Google dein Spielerprofil (Spielername und Avatar) und die Spielstanddaten und erhebt außerdem Analyse- und Diagnosedaten dazu, wie sein SDK funktioniert. Mehr dazu in der <a href="https://policies.google.com/privacy" rel="noopener">Datenschutzerklärung von Google</a>. Wenn du dich nicht bei Google Play Games anmeldest oder dich abmeldest, bleibt der Fortschritt nur auf dem Handy.</p>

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
<p>Koselig bietet einen optionalen In-App-Kauf an: <strong>„Vollversion ohne Werbung“</strong> (Produkt <code>koselig.no_ads</code>; in früheren Versionen des Spiels heißt er „Werbefrei“). Er öffnet sofort alle Levels und das Finale, und Tipps, die Prüfung mit <em>Verrannt?</em> und das Geschenk des Tages funktionieren damit ohne Videos. Er wird vollständig über den <strong>Apple App Store</strong> oder <strong>Google Play</strong> abgewickelt. Wir erhalten weder deinen Namen noch deine Karten- oder Zahlungsdaten. Die App erhält vom Store nur die Bestätigung, dass du den Kauf besitzt, und speichert diese Information auf deinem Gerät. Siehe die <a href="https://www.apple.com/legal/privacy/" rel="noopener">Datenschutzrichtlinie von Apple</a> und die <a href="https://policies.google.com/privacy" rel="noopener">Datenschutzerklärung von Google</a>.</p>

<h2 id="no">6. Was wir nicht tun</h2>
<ul>
<li>Keine Koselig-Konten, keine Anmeldung bei uns, keine sozialen Funktionen; Google Play Games unter Android dient nur den Cloud-Spielständen, und auf dem iPhone laufen Cloud-Spielstände über iCloud, ohne Game Center.</li>
<li>Kein Tracking durch uns über Apps oder Websites anderer Unternehmen hinweg.</li>
<li>Kein Zugriff auf Kontakte, Fotos, Kamera, Mikrofon oder deinen genauen Standort.</li>
<li>Wir verkaufen keine personenbezogenen Daten und verwenden sie für nichts anderes als das hier Beschriebene.</li>
</ul>
<p>Die App nutzt den Internetzugang für Werbung, Statistik und Absturzberichte, den Kauf und Cloud-Spielstände (auf dem iPhone iCloud, unter Android Google Play Games). Unter Android deklariert sie nur diese Berechtigungen: Internet und Netzwerkstatus; Vibration für haptisches Feedback; Käufe über Google Play und Lizenzprüfung; die Werbe-ID (von Google und der Privacy Sandbox); Benachrichtigungen und das erneute Einplanen einer geplanten Erinnerung nach einem Neustart des Telefons. Der Rest sind technische Berechtigungen der SDKs: Hintergrundaufgaben (WorkManager: Aktivhalten des Geräts und Vordergrunddienst), der grundlegende Telefonstatus und die Installationsquelle für Google Play und Werbung.</p>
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
</ul>
<p>Für die Daten, die Google über sein Werbe-SDK erhebt, ist Google eigenständiger Verantwortlicher. Google Play Games (Android) und iCloud (iPhone) sind Dienste von Google und Apple; sie verarbeiten dein Play-Games-Profil und deine Spielstände nach ihren eigenen Datenschutzerklärungen. Google und Apple können Daten außerhalb des Europäischen Wirtschaftsraums verarbeiten; diese Übermittlungen stützen sich auf das EU-US Data Privacy Framework und auf die Standardvertragsklauseln von Google und Apple.</p>

<h2 id="retention">9. Speicherdauer</h2>
<p>Daten auf deinem Gerät bleiben dort, bis du die App löschst. Die iCloud-Kopie deines Fortschritts bleibt in deinem iCloud. Die Kopie in Google Play Games bleibt in deinem Google-Konto, bis du sie löschst. Analysedaten und Absturzberichte werden nur so lange aufbewahrt, wie es nötig ist, um zu verstehen, wie das Spiel gespielt wird, und Fehler zu beheben, und danach automatisch gelöscht – gemäß Art. 5 Abs. 1 lit. e DSGVO. Von Google für Werbung erhobene Daten werden nach den Richtlinien von Google aufbewahrt. Wenn du uns schreibst, bewahren wir deine E-Mail nur so lange auf, wie es nötig ist, um dir zu antworten und dein Anliegen zu klären.</p>

<h2 id="rights">10. Deine Rechte</h2>
<p>Du hast das Recht auf Auskunft über deine personenbezogenen Daten, auf ihre Berichtigung und Löschung, auf Einschränkung der Verarbeitung und Widerspruch gegen sie, auf Datenübertragbarkeit sowie das Recht, deine Einwilligung jederzeit zu widerrufen. Diese Rechte ergeben sich aus Art. 15 bis 21 DSGVO (das Recht auf Löschung deiner Daten aus <a href="https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32016R0679" rel="noopener">Art. 17</a>); das Recht auf Widerruf der Einwilligung ergibt sich aus Art. 7 Abs. 3 DSGVO. Wir speichern keine Spieldaten auf unseren Servern. Um deine Daten zu löschen, folge den Schritten auf der <a href="{R}de/koselig/delete-data/">Seite zum Löschen von Daten</a> (im Spiel öffnet sie <strong>Einstellungen → Meine Daten löschen</strong>): Lösche die App, lösche die Kopie in deinem Google-Play-Games-Profil und beende auf dem iPhone das Kopieren in iCloud in den iOS-Einstellungen. Im Spiel löscht <strong>Einstellungen → Meine Statistik zurücksetzen</strong> die Statistik und noch nicht gesendete Absturzberichte auf deinem Gerät; neue Statistik ist danach nicht mehr mit der bisherigen verknüpft. Bereits gesendete Statistik ist nicht mit dir verknüpft und wird automatisch gelöscht, wie in Abschnitt 9 beschrieben; du kannst uns auch per E-Mail bitten, sie zu löschen, doch da sie nicht mit dir verknüpft ist, können wir in der Regel nicht erkennen, welche Daten deine sind (Art. 11 DSGVO). Anfragen zu Werbedaten kannst du über die oben genannten Links an Google richten. Du kannst uns jederzeit unter <a href="mailto:{EMAIL}">{EMAIL}</a> schreiben; wir antworten innerhalb eines Monats. Außerdem hast du das Recht, dich bei einer Aufsichtsbehörde zu beschweren – in Polen beim <a href="https://uodo.gov.pl/" rel="noopener">Präsidenten des Amtes für den Schutz personenbezogener Daten (UODO)</a> – oder bei der Behörde in deinem Land.</p>

<h2 id="website">11. Diese Website</h2>
<p>coffeebeansstudio.eu ist eine statische Website. Sie verwendet <strong>keine Cookies, keine Analysedienste und keine Schriften oder Skripte von Dritten</strong>. Sie wird bei <strong>GitHub Pages</strong> (GitHub, Inc.) gehostet und erreicht dich über <strong>Cloudflare</strong>, das den DNS-Dienst der Domain bereitstellt und die Seiten ausliefert. Diese Anbieter können deine IP-Adresse und technische Daten deiner Anfragen zu Sicherheits- und Auslieferungszwecken in Serverprotokollen verarbeiten. Siehe die <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement" rel="noopener">Datenschutzerklärung von GitHub</a> und die <a href="https://www.cloudflare.com/privacypolicy/" rel="noopener">Datenschutzrichtlinie von Cloudflare</a>.</p>

<h2 id="changes">12. Änderungen</h2>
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
<p>„Vollversion ohne Werbung“ (in früheren Versionen „Werbefrei“) ist ein einmaliger Kauf, der sich nicht verbraucht. Er öffnet sofort alle Levels und das Finale, und Tipps, die Prüfung mit <em>Verrannt?</em> und das Geschenk des Tages funktionieren damit ohne Videos; die Zahl der Tipps und Prüfungen pro Level bleibt gleich. Den Preis zeigt dir der Store, bevor du bezahlst. Zahlung, Erstattungen und Stornierungen wickeln Apple oder Google nach ihren eigenen Richtlinien ab. Der Kauf ist an deine Apple-ID oder dein Google-Konto gebunden und lässt sich nach einer Neuinstallation wiederherstellen (Einstellungen → <em>Wiederherstellen</em>).</p>

<h2>4. Dein Fortschritt</h2>
<p>Der Fortschritt wird auf deinem Gerät gespeichert und auf dem iPhone zusätzlich in deinem eigenen iCloud, unter Android zusätzlich in Google Play Games, wenn du dort angemeldet bist. Wenn du die App löschst oder das Gerät verlierst, können wir ihn nicht wiederherstellen; er kann auf dem iPhone aus iCloud und unter Android aus Google Play Games zurückkommen.</p>

<h2>5. Änderungen und Verfügbarkeit</h2>
<p>Wir können das Spiel aktualisieren – Level und Funktionen hinzufügen, ändern oder entfernen – und das Angebot auch einstellen. Wir bemühen uns, es am Laufen zu halten, können aber nicht versprechen, dass es immer verfügbar oder fehlerfrei ist.</p>

<h2>6. Haftung</h2>
<p>Das Spiel wird „wie besehen“ bereitgestellt. Soweit gesetzlich zulässig, haften wir nicht für mittelbare Schäden oder Datenverlust. Nichts in diesen Bedingungen beschränkt eine Haftung, die gesetzlich nicht beschränkt werden kann, oder deine Rechte als Verbraucher nach dem Recht deines Landes.</p>

<h2>7. Anwendbares Recht</h2>
<p>Für diese Bedingungen gilt polnisches Recht. Wenn du Verbraucher bist, behältst du außerdem den Schutz der zwingenden Vorschriften des Landes, in dem du lebst.</p>

<h2>8. Kontakt</h2>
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
        ('Wie stelle ich den Kauf „Vollversion ohne Werbung“ wieder her?', 'Tippe oben rechts auf ☰, um die Einstellungen zu öffnen, und dann neben <em>Vollversion ohne Werbung</em> auf <em>Wiederherstellen</em>. Verwende dieselbe Apple-ID bzw. dasselbe Google-Konto wie beim Kauf. Das Spiel gleicht den Kauf bei jedem Start mit dem Store ab – nach einer Neuinstallation kommt er also auch von selbst zurück, sobald der Store antwortet.'),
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
<p><strong>Koselig</strong> hat keine Konten – es gibt also kein Konto, das gelöscht werden müsste. Deinen Fortschritt speichern wir auf keinem unserer Server.</p>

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
    name="Français", short="FR", date="17 décembre 2026",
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
    privacy_html="""
<p class="note">Seule la version <a href="{R}koselig/privacy/">anglaise</a> fait foi. Ce texte en est une traduction, fournie pour votre commodité.</p>
<p>Cette politique explique ce que deviennent vos données lorsque vous jouez à <strong>Koselig</strong> sur iPhone ou Android et lorsque vous consultez <strong>coffeebeansstudio.eu</strong>. Nous l’avons rédigée pour qu’elle corresponde à ce que fait réellement l’application.</p>

<h2 id="who">Qui sommes-nous ?</h2>
<p>Koselig est publié par <strong>Coffee Beans Studio</strong>. Le responsable du traitement de vos données personnelles au sens du RGPD est <strong>Dzmitry Kurtsikau</strong>, particulier établi en Pologne (« nous »). Adresse postale : {ADDRESS}. Pour toute question relative à la confidentialité, écrivez à <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>

<h2 id="short">En bref</h2>
<ul>
<li>Il n’y a <strong>aucun compte Koselig</strong> et aucune connexion chez nous. Uniquement pour la sauvegarde dans le cloud, le jeu vous propose au lancement de vous connecter à Google Play Games sur Android ; sur iPhone, il sauvegarde dans votre iCloud et n’utilise pas Game Center. Nous ne vous demandons jamais votre nom, votre adresse e-mail ni votre numéro de téléphone.</li>
<li>Votre progression et vos réglages sont <strong>enregistrés sur votre appareil</strong> ; sur iPhone, ils sont aussi copiés dans votre propre iCloud et, sur Android, dans votre compte Google Play Games si vous y êtes connecté. Nous ne les recevons pas.</li>
<li>Le jeu n’affiche de publicité <strong>que si vous choisissez</strong> de regarder une courte vidéo avec récompense : pour un indice ou la vérification <em>Sans issue ?</em>, pour passer un niveau, pour le cadeau du jour ou pour ouvrir tout de suite le niveau suivant. Il n’y a ni bannière ni publicité interstitielle. Les publicités sont fournies par <strong>Google AdMob</strong>, qui traite des données et des identifiants de l’appareil.</li>
<li>Lorsque la loi l’exige (par exemple dans l’EEE, au Royaume-Uni et en Suisse), votre <strong>consentement</strong> vous est demandé via le formulaire de consentement de Google avant l’affichage de publicités personnalisées.</li>
<li>L’achat facultatif <strong>« Version complète sans pub »</strong> est géré par Apple ou Google. Nous ne voyons jamais vos informations de paiement.</li>
<li>Koselig utilise <strong>Google Firebase</strong> pour les statistiques du jeu, les rapports de plantage et les réglages du jeu. Tant que l’étape du consentement n’est pas terminée, le jeu n’envoie rien à Firebase. Dans l’EEE, au Royaume-Uni et en Suisse, Firebase n’est utilisé qu’avec votre consentement ; ailleurs, vous pouvez désactiver les statistiques et les rapports de plantage. L’interrupteur distinct <em>Statistiques</em> dans les <em>Réglages</em> fonctionne partout, et votre choix y est prioritaire. Les statistiques ne contiennent ni votre nom, ni votre adresse e-mail, ni vos contacts. Nous ne vendons pas de données personnelles.</li>
</ul>

<h2 id="device">1. Données stockées sur votre appareil</h2>
<p>Koselig enregistre les éléments suivants sur votre téléphone, pour que vous puissiez reprendre la partie là où vous l’aviez laissée :</p>
<ul>
<li>la progression : niveaux débloqués, position actuelle des pièces et vos trois emplacements de sauvegarde ;</li>
<li>les réglages : son, langue, table, plateau et pièces choisis ;</li>
<li>le fait que vous possédiez ou non l’achat « Version complète sans pub » ;</li>
<li>votre choix en matière de consentement publicitaire, enregistré sur l’appareil par le SDK de consentement de Google.</li>
</ul>
<p>Ces données restent sur votre appareil et ne nous sont pas transmises. Elles sont effacées lorsque vous supprimez l’application. <strong>Sur iPhone</strong>, la progression et les sauvegardes sont aussi copiées dans <strong>votre propre iCloud</strong> (stockage clé-valeur iCloud), pour continuer sur un autre appareil ou après une réinstallation. Cette copie est conservée par Apple sous votre identifiant Apple ; nous ne pouvons pas la lire. Vous pouvez la désactiver dans Réglages iOS → [votre nom] → iCloud → <em>Tout afficher</em> → Koselig. Koselig n’utilise pas <strong>Game Center</strong> : votre identifiant Apple suffit pour les sauvegardes iCloud. L’achat « Version complète sans pub » peut toujours être restauré auprès d’Apple ou de Google (Réglages → <em>Restaurer</em>).</p>
<p><strong>Sur Android</strong>, au lancement, le jeu vous propose de vous connecter à <strong>Google Play Games</strong>. Si vous êtes connecté, la progression et les sauvegardes sont aussi copiées dans votre compte Google (jeux sauvegardés de Google Play Games Services), pour continuer sur un autre appareil ou après une réinstallation. Koselig ne propose pas de compte. Cette copie est conservée par Google dans votre compte ; nous ne pouvons pas la lire, et elle n’arrive pas sur nos serveurs. Via le SDK Play Games, Google reçoit votre profil de joueur (nom de joueur et avatar) et les données de sauvegarde, et collecte aussi des données d’analyse et de diagnostic sur le fonctionnement de son SDK. Voir les <a href="https://policies.google.com/privacy" rel="noopener">Règles de confidentialité de Google</a>. Si vous ne vous connectez pas à Google Play Games ou si vous vous en déconnectez, la progression reste uniquement sur le téléphone.</p>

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
<p>Koselig propose un seul achat intégré facultatif, <strong>« Version complète sans pub »</strong> (produit <code>koselig.no_ads</code> ; dans les versions précédentes du jeu, il s’appelle « Sans pub »). Il ouvre tout de suite tous les niveaux et la finale, et permet aux indices, à la vérification <em>Sans issue ?</em> et au cadeau du jour de fonctionner sans vidéo. Il est entièrement traité par l’<strong>App Store d’Apple</strong> ou par <strong>Google Play</strong>. Nous ne recevons ni votre nom, ni votre carte, ni vos informations de paiement. L’application reçoit seulement de la boutique la confirmation que l’achat vous appartient, et elle enregistre cette information sur votre appareil. Voir la <a href="https://www.apple.com/legal/privacy/" rel="noopener">Politique de confidentialité d’Apple</a> et les <a href="https://policies.google.com/privacy" rel="noopener">Règles de confidentialité de Google</a>.</p>

<h2 id="no">6. Ce que nous ne faisons pas</h2>
<ul>
<li>Pas de compte Koselig, pas de connexion chez nous, pas de fonctions sociales ; Google Play Games sur Android sert uniquement à la sauvegarde dans le cloud, et sur iPhone la sauvegarde dans le cloud passe par iCloud, sans Game Center.</li>
<li>Aucun suivi de notre part dans les applications ou sites web d’autres entreprises.</li>
<li>Aucun accès à vos contacts, à vos photos, à l’appareil photo, au micro ni à votre localisation précise.</li>
<li>Nous ne vendons pas de données personnelles et ne les utilisons à aucune autre fin que celles décrites ici.</li>
</ul>
<p>L’application utilise l’accès à Internet pour la publicité, les statistiques et les rapports de plantage, l’achat et la sauvegarde dans le cloud (iCloud sur iPhone, Google Play Games sur Android). Sur Android, elle ne déclare que ces autorisations : Internet et état du réseau ; vibreur pour le retour haptique ; achats Google Play et vérification de licence ; identifiant publicitaire (de Google et de Privacy Sandbox) ; notifications et reprogrammation d’un rappel prévu après le redémarrage du téléphone. Le reste, ce sont des autorisations techniques des SDK : tâches en arrière-plan (WorkManager : maintien de l’appareil actif et service de premier plan), état de base du téléphone et source d’installation pour Google Play et la publicité.</p>
<p><strong>Rappels.</strong> Si vous acceptez, Koselig affiche un rappel à 18 h, heure de votre téléphone : un nouveau niveau vous attend sur la carte, le cadeau du jour vous attend ou, une fois les 24 niveaux terminés, un nouveau niveau du jour vous attend. Le jeu vous le demande d’abord dans sa propre fenêtre, et c’est seulement ensuite qu’il demande à votre téléphone l’autorisation d’afficher des notifications ; si vous refusez, il ne redemande pas. Vous pouvez désactiver les rappels à tout moment dans le jeu (<em>Réglages → Rappels</em>) ou dans les réglages de votre téléphone. C’est le jeu lui-même qui programme le rappel sur votre téléphone : rien n’est envoyé depuis nos serveurs ni depuis Firebase, aucun jeton push n’est créé, et votre choix est enregistré uniquement sur votre téléphone.</p>
<p>Pour que le nouveau niveau du jour et le cadeau du jour suivent le vrai jour du calendrier, le jeu demande l’heure actuelle à notre site coffeebeansstudio.eu au lancement et lorsque vous y revenez. Seules la date et l’heure de la réponse sont utilisées ; la requête ne contient ni données de jeu ni identifiants. Comme toute visite d’un site web, elle montre votre adresse IP aux prestataires de notre site (GitHub Pages et Cloudflare, voir la section 11).</p>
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
</ul>
<p>Google agit en qualité de responsable du traitement indépendant pour les données qu’il collecte via son SDK publicitaire. Google Play Games (Android) et iCloud (iPhone) sont des services de Google et d’Apple ; ils traitent votre profil Play Games et vos sauvegardes selon leurs propres règles de confidentialité. Google et Apple peuvent traiter des données en dehors de l’Espace économique européen ; ces transferts reposent sur le cadre de protection des données UE–États-Unis (EU–US Data Privacy Framework) et sur les clauses contractuelles types de Google et d’Apple.</p>

<h2 id="retention">9. Durée de conservation</h2>
<p>Les données stockées sur votre appareil y restent jusqu’à ce que vous supprimiez l’application. La copie de votre progression dans iCloud reste dans votre iCloud. La copie dans Google Play Games reste dans votre compte Google jusqu’à ce que vous la supprimiez. Les données d’analyse et les rapports de plantage ne sont conservés que le temps nécessaire pour comprendre comment le jeu est utilisé et corriger les erreurs, puis sont supprimés automatiquement, conformément à l’article 5.1.e du RGPD. Les données publicitaires collectées par Google sont conservées conformément aux règles de Google. Si vous nous écrivez, nous ne conservons votre adresse e-mail que le temps nécessaire pour vous répondre et traiter votre demande.</p>

<h2 id="rights">10. Vos droits</h2>
<p>Vous disposez d’un droit d’accès, de rectification et d’effacement de vos données personnelles, du droit de demander la limitation du traitement ou de vous y opposer, du droit à la portabilité des données et du droit de retirer votre consentement à tout moment. Ces droits sont prévus aux articles 15 à 21 du RGPD (le droit à l’effacement de vos données à l’<a href="https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:32016R0679" rel="noopener">article 17</a>), et le droit de retirer votre consentement à l’article 7, paragraphe 3, du RGPD. Nous ne conservons pas de données de jeu sur nos serveurs. Pour supprimer vos données, suivez les étapes de la <a href="{R}fr/koselig/delete-data/">page sur la suppression des données</a> (dans le jeu, <strong>Réglages → Supprimer mes données</strong> l’ouvre) : supprimez l’application, supprimez la copie dans votre profil Google Play Games et, sur iPhone, arrêtez la copie iCloud dans les réglages d’iOS. Dans le jeu, <strong>Réglages → Réinitialiser mes statistiques</strong> efface de votre appareil les statistiques et les rapports de plantage pas encore envoyés ; les nouvelles statistiques ne sont alors plus liées aux précédentes. Les statistiques déjà envoyées ne sont pas liées à vous et sont supprimées automatiquement comme décrit à la section 9 ; vous pouvez aussi nous demander par e-mail de les supprimer, mais comme elles ne sont pas liées à vous, nous ne pouvons généralement pas savoir quelles données sont les vôtres (article 11 du RGPD). Les demandes concernant les données publicitaires peuvent être adressées à Google via les liens ci-dessus. Vous pouvez toujours nous écrire à <a href="mailto:{EMAIL}">{EMAIL}</a> ; nous répondons dans un délai d’un mois. Vous avez également le droit d’introduire une réclamation auprès d’une autorité de contrôle — en Pologne, le <a href="https://uodo.gov.pl/" rel="noopener">Président de l’Office de protection des données personnelles (UODO)</a> — ou auprès de l’autorité de votre pays.</p>

<h2 id="website">11. Ce site</h2>
<p>Le site coffeebeansstudio.eu est statique. Il n’utilise <strong>ni cookies, ni outil d’analyse, ni polices ou scripts tiers</strong>. Il est hébergé sur <strong>GitHub Pages</strong> (GitHub, Inc.), et il vous parvient par l’intermédiaire de <strong>Cloudflare</strong>, qui assure son service de noms de domaine (DNS) et la livraison de ses pages. Ces prestataires peuvent traiter votre adresse IP et des données techniques relatives aux requêtes dans les journaux de leurs serveurs, à des fins de sécurité et d’acheminement. Voir la <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement" rel="noopener">Déclaration de confidentialité de GitHub</a> et la <a href="https://www.cloudflare.com/privacypolicy/" rel="noopener">Politique de confidentialité de Cloudflare</a>.</p>

<h2 id="changes">12. Modifications</h2>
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
<p>« Version complète sans pub » (appelé « Sans pub » dans les versions précédentes) est un achat unique et non consommable. Il ouvre tout de suite tous les niveaux et la finale, et permet aux indices, à la vérification <em>Sans issue ?</em> et au cadeau du jour de fonctionner sans vidéo ; le nombre d’indices et de vérifications par niveau reste le même. Le prix est indiqué par la boutique avant le paiement. Le paiement, les remboursements et les annulations sont gérés par Apple ou Google selon leurs propres règles. L’achat est lié à votre identifiant Apple ou à votre compte Google et peut être restauré après une réinstallation (Réglages → <em>Restaurer</em>).</p>

<h2>4. Votre progression</h2>
<p>La progression est enregistrée sur votre appareil et, sur iPhone, aussi dans votre propre iCloud ; sur Android, aussi dans Google Play Games si vous y êtes connecté. Si vous supprimez l’application ou perdez l’appareil, nous ne pouvons pas la récupérer ; elle peut revenir depuis iCloud sur iPhone ou depuis Google Play Games sur Android.</p>

<h2>5. Évolutions et disponibilité</h2>
<p>Nous pouvons mettre le jeu à jour — ajouter, modifier ou retirer des niveaux et des fonctionnalités — et nous pouvons cesser de le proposer. Nous nous efforcerons de le maintenir en état de marche, mais nous ne pouvons pas promettre qu’il sera toujours disponible ni exempt de bugs.</p>

<h2>6. Responsabilité</h2>
<p>Le jeu est fourni « en l’état ». Dans la mesure permise par la loi, nous ne sommes pas responsables des dommages indirects ni de la perte de données. Rien dans les présentes conditions ne limite une responsabilité que la loi ne permet pas de limiter, ni vos droits de consommateur au titre du droit de votre pays.</p>

<h2>7. Droit applicable</h2>
<p>Les présentes conditions sont régies par le droit polonais. Si vous êtes un consommateur, vous conservez en outre la protection des dispositions impératives du droit du pays où vous résidez.</p>

<h2>8. Contact</h2>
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
        ('Comment restaurer l’achat «\xa0Version complète sans pub\xa0»\xa0?', 'Touchez ☰ en haut à droite pour ouvrir les Réglages, puis touchez <em>Restaurer</em> à côté de <em>Version complète sans pub</em>. Utilisez le même identifiant Apple ou compte Google que pour l’achat. Le jeu vérifie l’achat auprès de la boutique à chaque lancement\xa0: après une réinstallation, l’achat revient donc aussi de lui-même dès que la boutique a répondu.'),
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
<p><strong>Koselig</strong> fonctionne sans compte : il n’y a donc aucun compte à supprimer. Nous ne conservons pas votre progression sur nos serveurs.</p>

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
<h2>Analyse et rapports de plantage</h2>
<p>Les statistiques et les rapports de plantage (Google Firebase) ne sont liés ni à votre nom ni à votre e-mail. Pour arrêter leur collecte, désactivez <em>Statistiques</em> dans les <em>Réglages</em> du jeu (ou refusez dans la fenêtre de consentement, là où elle s’affiche). À côté de l’interrupteur <em>Statistiques</em>, <em>Réinitialiser mes statistiques</em> efface de votre appareil les statistiques et les rapports de plantage pas encore envoyés ; les nouvelles statistiques ne sont alors plus liées aux précédentes. Les statistiques déjà envoyées ne sont pas liées à vous et sont supprimées automatiquement à la fin de la durée de conservation décrite à la section 9 de notre <a href="{R}fr/koselig/privacy/#retention">politique de confidentialité</a>.</p>
<p>Vous pouvez aussi écrire à <a href="mailto:{EMAIL}?subject=Delete%20my%20data">{EMAIL}</a> : nous vous répondrons dans un délai d’un mois. Comme les statistiques ne sont pas liées à vous, nous ne pouvons généralement pas savoir quelles données sont les vôtres (article 11 du RGPD). Dans ce cas, nous vous le dirons, et les données seront de toute façon supprimées automatiquement.</p>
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
    name="Italiano", short="IT", date="17 dicembre 2026",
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
    privacy_html="""
<p class="note">La versione vincolante è quella <a href="{R}koselig/privacy/">inglese</a>; questa è una traduzione per comodità.</p>
<p>Questa informativa spiega che cosa succede ai tuoi dati quando giochi a <strong>Koselig</strong> su iPhone o Android e quando visiti <strong>coffeebeansstudio.eu</strong>. L’abbiamo scritta in base a ciò che l’app fa davvero.</p>

<h2 id="who">Chi siamo</h2>
<p>Koselig è pubblicato da <strong>Coffee Beans Studio</strong>. Il titolare del trattamento dei tuoi dati personali ai sensi del GDPR è <strong>Dzmitry Kurtsikau</strong>, persona fisica residente in Polonia («noi»). Indirizzo postale: {ADDRESS}. Per qualsiasi domanda sulla privacy, scrivi a <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>

<h2 id="short">In breve</h2>
<ul>
<li><strong>Nessun account Koselig</strong> e nessun accesso presso di noi. Solo per i salvataggi nel cloud, all’avvio il gioco ti chiede di accedere a Google Play Games su Android; su iPhone salva nel tuo iCloud e non usa Game Center. Non ti chiediamo mai nome, email o numero di telefono.</li>
<li>Progressi e impostazioni sono <strong>salvati sul tuo dispositivo</strong>; su iPhone vengono anche copiati nel tuo iCloud personale e, su Android, nel tuo account Google Play Games se hai effettuato l’accesso. Noi non li riceviamo.</li>
<li>Il gioco mostra annunci <strong>solo quando scegli tu</strong> di guardare un breve video con premio: per un aiuto o il controllo <em>Bloccato?</em>, per saltare un livello, per il regalo del giorno o per aprire subito il livello successivo. Non ci sono banner né annunci interstitial. Gli annunci sono forniti da <strong>Google AdMob</strong>, che tratta dati e identificatori del dispositivo.</li>
<li>Dove la legge lo richiede (ad esempio nel SEE, nel Regno Unito e in Svizzera), prima di mostrarti annunci personalizzati ti viene chiesto il <strong>consenso</strong> tramite il modulo di Google.</li>
<li>L’acquisto facoltativo <strong>«Versione completa senza annunci»</strong> è gestito da Apple o da Google. Non vediamo mai i tuoi dati di pagamento.</li>
<li>Koselig usa <strong>Google Firebase</strong> per le statistiche di gioco, le segnalazioni degli arresti anomali e le impostazioni del gioco. Finché la fase del consenso non è conclusa, il gioco non invia nulla a Firebase. Nel SEE, nel Regno Unito e in Svizzera Firebase si usa solo con il tuo consenso; altrove puoi disattivare statistiche e segnalazioni degli arresti anomali. L’interruttore separato <em>Statistiche</em> nelle <em>Impostazioni</em> funziona ovunque, e la tua scelta lì ha la precedenza. Le statistiche non contengono il tuo nome, la tua email o i tuoi contatti. Non vendiamo dati personali.</li>
</ul>

<h2 id="device">1. Dati salvati sul tuo dispositivo</h2>
<p>Koselig salva sul tuo telefono quanto segue, così puoi riprendere da dove avevi lasciato:</p>
<ul>
<li>progressi di gioco: livelli sbloccati, posizione attuale dei pezzi e i tuoi tre slot di salvataggio;</li>
<li>impostazioni: audio, lingua, tavolo, vassoio e pezzi scelti;</li>
<li>se possiedi l’acquisto «Versione completa senza annunci»;</li>
<li>la tua scelta sul consenso pubblicitario, che l’SDK di consenso di Google salva sul dispositivo.</li>
</ul>
<p>Questi dati restano sul tuo dispositivo e non ci vengono inviati. Vengono cancellati quando elimini l’app. <strong>Su iPhone</strong> progressi e salvataggi vengono anche copiati nel <strong>tuo iCloud personale</strong> (archivio chiave-valore di iCloud), per continuare su un altro dispositivo o dopo la reinstallazione. Questa copia è conservata da Apple con il tuo ID Apple; noi non possiamo leggerla. Puoi disattivarla in Impostazioni di iOS → [il tuo nome] → iCloud → <em>Mostra tutto</em> → Koselig. Koselig non usa <strong>Game Center</strong>: per i salvataggi in iCloud basta il tuo ID Apple. L’acquisto «Versione completa senza annunci» si può sempre ripristinare tramite Apple o Google (Impostazioni → <em>Ripristina</em>).</p>
<p><strong>Su Android</strong> all’avvio il gioco ti chiede di accedere a <strong>Google Play Games</strong>. Se hai effettuato l’accesso, progressi e salvataggi vengono anche copiati nel tuo account Google (giochi salvati di Google Play Games Services), per continuare su un altro dispositivo o dopo la reinstallazione. Koselig non ha account propri. Questa copia è conservata da Google nel tuo account; noi non possiamo leggerla e non arriva sui nostri server. Tramite l’SDK di Play Games, Google riceve il tuo profilo giocatore (nome giocatore e avatar) e i dati di salvataggio, e raccoglie anche dati di analisi e di diagnostica sul funzionamento del proprio SDK. Vedi le <a href="https://policies.google.com/privacy" rel="noopener">Norme sulla privacy di Google</a>. Se non accedi a Google Play Games o esci dall’account, i progressi restano solo sul telefono.</p>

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
<p>Koselig offre un solo acquisto in-app facoltativo, <strong>«Versione completa senza annunci»</strong> (prodotto <code>koselig.no_ads</code>; nelle versioni precedenti del gioco si chiama «Senza annunci»). Apre subito tutti i livelli e il finale, e permette ad aiuti, controllo <em>Bloccato?</em> e regalo del giorno di funzionare senza video. È gestito interamente da <strong>Apple App Store</strong> o <strong>Google Play</strong>. Non riceviamo il tuo nome, la tua carta né i tuoi dati di pagamento. L’app riceve dallo store soltanto la conferma che possiedi l’acquisto e salva questa informazione sul tuo dispositivo. Consulta l’<a href="https://www.apple.com/legal/privacy/" rel="noopener">Informativa sulla privacy di Apple</a> e le <a href="https://policies.google.com/privacy" rel="noopener">Norme sulla privacy di Google</a>.</p>

<h2 id="no">6. Cosa non facciamo</h2>
<ul>
<li>Nessun account Koselig, nessun accesso presso di noi, nessuna funzione social; Google Play Games su Android serve solo per i salvataggi nel cloud, e su iPhone i salvataggi nel cloud passano da iCloud, senza Game Center.</li>
<li>Nessun tracciamento da parte nostra nelle app o nei siti di altre aziende.</li>
<li>Nessun accesso a contatti, foto, fotocamera, microfono o posizione precisa.</li>
<li>Non vendiamo dati personali e non li usiamo per scopi diversi da quelli descritti qui.</li>
</ul>
<p>L’app usa l’accesso a internet per gli annunci, le statistiche e le segnalazioni degli arresti anomali, l’acquisto e i salvataggi nel cloud (iCloud su iPhone, Google Play Games su Android). Su Android dichiara solo queste autorizzazioni: internet e stato della rete; vibrazione per il feedback aptico; acquisti Google Play e verifica della licenza; l’ID pubblicità (di Google e di Privacy Sandbox); le notifiche e la nuova programmazione di un promemoria già previsto dopo il riavvio del telefono. Il resto sono autorizzazioni tecniche degli SDK: attività in background (WorkManager: mantenere attivo il dispositivo e servizio in primo piano), stato di base del telefono e fonte di installazione per Google Play e la pubblicità.</p>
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
</ul>
<p>Google agisce come titolare autonomo del trattamento per i dati che raccoglie tramite il suo SDK pubblicitario. Google Play Games (Android) e iCloud (iPhone) sono servizi di Google e Apple; trattano il tuo profilo Play Games e i tuoi salvataggi secondo le proprie informative sulla privacy. Google e Apple possono trattare dati al di fuori dello Spazio economico europeo; questi trasferimenti si basano sul quadro UE-USA per la protezione dei dati (EU–US Data Privacy Framework) e sulle clausole contrattuali standard di Google e Apple.</p>

<h2 id="retention">9. Per quanto tempo vengono conservati i dati</h2>
<p>I dati sul tuo dispositivo restano lì finché non elimini l’app. La copia dei progressi in iCloud resta nel tuo iCloud. La copia in Google Play Games resta nel tuo account Google finché non la elimini. I dati di analisi e le segnalazioni degli arresti anomali sono conservati solo per il tempo necessario a capire come si gioca e a correggere gli errori, e poi vengono eliminati automaticamente, ai sensi dell’art. 5, par. 1, lett. e, GDPR. I dati pubblicitari raccolti da Google vengono conservati secondo le norme di Google. Se ci scrivi, conserviamo il tuo indirizzo email solo per il tempo necessario a risponderti e a risolvere la tua richiesta.</p>

<h2 id="rights">10. I tuoi diritti</h2>
<p>Hai il diritto di accesso, di rettifica e di cancellazione dei tuoi dati personali, di limitazione del trattamento, di opposizione al trattamento, alla portabilità dei dati e di revocare il consenso in qualsiasi momento. Questi diritti sono previsti dagli articoli da 15 a 21 del GDPR (il diritto alla cancellazione dei tuoi dati dall’<a href="https://eur-lex.europa.eu/legal-content/IT/TXT/?uri=CELEX:32016R0679" rel="noopener">articolo 17</a>), e il diritto di revocare il consenso dall’articolo 7, paragrafo 3, del GDPR. Non conserviamo dati di gioco sui nostri server. Per eliminare i tuoi dati, segui i passaggi della <a href="{R}it/koselig/delete-data/">pagina sull’eliminazione dei dati</a> (nel gioco la apre <strong>Impostazioni → Elimina i miei dati</strong>): elimina l’app, elimina la copia nel tuo profilo Google Play Games e, su iPhone, interrompi la copia in iCloud nelle impostazioni di iOS. Nel gioco, <strong>Impostazioni → Azzera le mie statistiche</strong> cancella dal dispositivo le statistiche e le segnalazioni degli arresti anomali non ancora inviate; da lì in poi le nuove statistiche non sono più collegate alle precedenti. Le statistiche già inviate non sono collegate a te e vengono eliminate automaticamente come descritto nella sezione 9; puoi anche chiederci via email di eliminarle, ma poiché non sono collegate a te, di norma non possiamo capire quali dati siano tuoi (articolo 11 del GDPR). Le richieste sui dati pubblicitari si possono rivolgere a Google tramite i link qui sopra. Puoi sempre scriverci a <a href="mailto:{EMAIL}">{EMAIL}</a>; rispondiamo entro un mese. Hai anche il diritto di proporre reclamo a un’autorità di controllo — in Polonia il <a href="https://uodo.gov.pl/" rel="noopener">Presidente dell’Ufficio per la protezione dei dati personali (UODO)</a> — o all’autorità del tuo Paese.</p>

<h2 id="website">11. Questo sito</h2>
<p>coffeebeansstudio.eu è un sito statico. Non usa <strong>né cookie, né strumenti di analisi, né font o script di terze parti</strong>. È ospitato su <strong>GitHub Pages</strong> (GitHub, Inc.) e ti arriva tramite <strong>Cloudflare</strong>, che fornisce il servizio DNS del dominio e consegna le pagine. Questi fornitori possono trattare il tuo indirizzo IP e i dati tecnici delle richieste nei log dei server, per la sicurezza e per l’erogazione del sito. Consulta l’<a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement" rel="noopener">Informativa sulla privacy di GitHub</a> e l’<a href="https://www.cloudflare.com/privacypolicy/" rel="noopener">Informativa sulla privacy di Cloudflare</a>.</p>

<h2 id="changes">12. Modifiche</h2>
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
<p>«Versione completa senza annunci» (nelle versioni precedenti «Senza annunci») è un acquisto una tantum, non consumabile. Apre subito tutti i livelli e il finale, e permette ad aiuti, controllo <em>Bloccato?</em> e regalo del giorno di funzionare senza video; il numero di aiuti e controlli per livello resta lo stesso. Il prezzo viene indicato dallo store prima del pagamento. Pagamenti, rimborsi e annullamenti sono gestiti da Apple o da Google secondo le rispettive regole. L’acquisto è legato al tuo ID Apple o al tuo account Google e si può ripristinare dopo una reinstallazione (Impostazioni → <em>Ripristina</em>).</p>

<h2>4. I tuoi progressi</h2>
<p>I progressi sono salvati sul tuo dispositivo e, su iPhone, anche nel tuo iCloud personale; su Android anche in Google Play Games, se hai effettuato l’accesso. Se elimini l’app o perdi il dispositivo, non possiamo recuperarli; possono tornare da iCloud su iPhone o da Google Play Games su Android.</p>

<h2>5. Modifiche e disponibilità</h2>
<p>Possiamo aggiornare il gioco — aggiungere, modificare o rimuovere livelli e funzioni — e possiamo smettere di offrirlo. Cercheremo di mantenerlo funzionante, ma non possiamo promettere che sarà sempre disponibile o privo di bug.</p>

<h2>6. Responsabilità</h2>
<p>Il gioco è fornito «così com’è». Nei limiti consentiti dalla legge, non siamo responsabili di danni indiretti o della perdita di dati. Nulla in questi termini limita la responsabilità che per legge non può essere limitata, né i tuoi diritti di consumatore previsti dalle leggi del tuo Paese.</p>

<h2>7. Legge applicabile</h2>
<p>Questi termini sono regolati dalla legge polacca. Se sei un consumatore, conservi anche la tutela delle norme imperative del Paese in cui vivi.</p>

<h2>8. Contatti</h2>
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
        ('Come ripristino l’acquisto «Versione completa senza annunci»?', 'Tocca ☰ in alto a destra per aprire le Impostazioni, poi tocca <em>Ripristina</em> accanto a <em>Versione completa senza annunci</em>. Usa lo stesso ID Apple o account Google con cui l’hai acquistato. Il gioco verifica l’acquisto presso lo store a ogni avvio, quindi dopo una reinstallazione si ripristina anche da solo, appena lo store risponde.'),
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
<p><strong>Koselig</strong> non ha account, quindi non c’è nessun account da eliminare. Non conserviamo i tuoi progressi sui nostri server.</p>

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

# Страница приглашения «Друзья» /koselig/drug/ (20.12.2026, #101/#102): строки — слепой UX-редактор (агент, 7 языков, тон на «ты»),
# названия экранов игры дословно из game/assets/i18n/teksty.csv (DRUZ_TITLE, DRUZ_EST_KOD). Имени пригласившего страница не знает.
DRUG = {
 "ru": {
  "inv_title": "Приглашение в Koselig",
  "inv_desc": "Уютная деревянная головоломка про то, как донести ёлку домой. Поставь игру и добавь друга по коду — посмотрим, кто пройдёт дальше.",
  "inv_h1": "Тебя позвали в Koselig",
  "inv_lead": "Уютная головоломка: укладывай фигуры в лоток и помоги мальчику донести ёлку домой. Кто из вас пройдёт дальше?",
  "inv_stores_h": "Сначала поставь игру",
  "inv_code_h": "Код друга, который тебя позвал",
  "inv_copy": "Скопировать код",
  "inv_copied": "Скопировано",
  "inv_copy_fail": "Не получилось. Выдели код и скопируй его.",
  "inv_ios": "На iPhone: открой игру и нажми «Вставить приглашение». Не вышло — нажми эту ссылку ещё раз или открой «Друзья» → «У меня есть код» и введи код.",
  "inv_ios_btn": "Скопировать приглашение и скачать",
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
  "inv_stores_h": "First, get the game",
  "inv_code_h": "Code from the friend who invited you",
  "inv_copy": "Copy code",
  "inv_copied": "Copied",
  "inv_copy_fail": "Couldn’t copy. Select the code and copy it yourself.",
  "inv_ios": "iPhone: open the game and tap “Paste invite”. Didn’t work? Tap this link again, or go to “Friends” → “I have a code”.",
  "inv_ios_btn": "Copy invite & get the game",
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
  "inv_stores_h": "Primero, instala el juego",
  "inv_code_h": "Código del amigo que te invitó",
  "inv_copy": "Copiar código",
  "inv_copied": "Copiado",
  "inv_copy_fail": "No se pudo copiar. Selecciona el código y cópialo tú.",
  "inv_ios": "iPhone: abre el juego y toca «Pegar invitación». Si no funciona, toca este enlace otra vez o abre «Amigos» → «Tengo un código».",
  "inv_ios_btn": "Copiar invitación y descargar",
  "inv_ios_note": "Copiaremos la invitación. Cuando instales el juego, ábrelo y toca «Pegar invitación».",
  "inv_ios_copied": "Invitación copiada. Abriendo el App Store…",
  "inv_ios_fail": "No se pudo copiar. Apunta el código y descarga el juego con el botón de abajo.",
  "inv_android_go": "Abriendo Google Play…",
  "inv_android": "Android: instálalo con el botón de Google Play y el juego reconocerá el código. Luego abre «Amigos».",
  "inv_nocode": "El enlace no tiene código. Pide a tu amigo que te lo envíe otra vez.",
  "inv_card_alt": "Postal de invitación a Koselig"
 },
 "de": {
  "inv_title": "Einladung zu Koselig",
  "inv_desc": "Ein gemütliches Holzpuzzle: Bring den Baum nach Hause. Installiere das Spiel und füge deinen Freund per Code hinzu – wer kommt weiter?",
  "inv_h1": "Du bist zu Koselig eingeladen",
  "inv_lead": "Lege Teile in ein Holztablett und hilf einem Jungen, den Baum heimzutragen. Wer von euch kommt weiter?",
  "inv_stores_h": "Zuerst das Spiel installieren",
  "inv_code_h": "Code des Freundes, der dich einlädt",
  "inv_copy": "Code kopieren",
  "inv_copied": "Kopiert",
  "inv_copy_fail": "Kopieren ging nicht. Markiere den Code und kopiere ihn.",
  "inv_ios": "iPhone: Öffne das Spiel und tippe auf „Einladung einfügen“. Klappt das nicht, tippe noch einmal auf diesen Link oder öffne „Freunde“ → „Ich habe einen Code“.",
  "inv_ios_btn": "Einladung kopieren & herunterladen",
  "inv_ios_note": "Wir kopieren die Einladung. Wenn das Spiel installiert ist, öffne es und tippe auf „Einladung einfügen“.",
  "inv_ios_copied": "Einladung kopiert. Der App Store öffnet sich …",
  "inv_ios_fail": "Kopieren hat nicht geklappt. Merk dir den Code und lade das Spiel über den Button unten.",
  "inv_android_go": "Google Play öffnet sich …",
  "inv_android": "Android: Installiere über den Google-Play-Button – das Spiel erkennt den Code selbst. Dann öffne „Freunde“.",
  "inv_nocode": "Im Link fehlt der Code. Bitte deinen Freund, ihn noch einmal zu schicken.",
  "inv_card_alt": "Einladungskarte für Koselig"
 },
 "fr": {
  "inv_title": "Invitation à Koselig",
  "inv_desc": "Un puzzle en bois tout doux : ramène le sapin à la maison. Installe le jeu et ajoute ton ami avec son code pour voir qui ira le plus loin.",
  "inv_h1": "On t’invite dans Koselig",
  "inv_lead": "Place les pièces dans un plateau en bois et aide un garçon à ramener son sapin. Qui ira le plus loin ?",
  "inv_stores_h": "D’abord, installe le jeu",
  "inv_code_h": "Code de l’ami qui t’invite",
  "inv_copy": "Copier le code",
  "inv_copied": "Copié",
  "inv_copy_fail": "Copie impossible. Sélectionne le code et copie-le toi-même.",
  "inv_ios": "iPhone : ouvre le jeu et touche « Coller l’invitation ». Ça n’a pas marché ? Touche à nouveau ce lien ou ouvre « Amis » → « J’ai un code ».",
  "inv_ios_btn": "Copier l’invitation et télécharger",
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
  "inv_stores_h": "Prima installa il gioco",
  "inv_code_h": "Codice dell’amico che ti ha invitato",
  "inv_copy": "Copia codice",
  "inv_copied": "Copiato",
  "inv_copy_fail": "Copia non riuscita. Seleziona il codice e copialo tu.",
  "inv_ios": "iPhone: apri il gioco e tocca «Incolla l’invito». Non funziona? Tocca di nuovo questo link oppure apri «Amici» → «Ho un codice».",
  "inv_ios_btn": "Copia l’invito e scarica",
  "inv_ios_note": "Copieremo l’invito. Dopo aver installato il gioco, aprilo e tocca «Incolla l’invito».",
  "inv_ios_copied": "Invito copiato. Apriamo l’App Store…",
  "inv_ios_fail": "Copia non riuscita. Ricorda il codice e scarica il gioco con il pulsante qui sotto.",
  "inv_android_go": "Apriamo Google Play…",
  "inv_android": "Android: installa il gioco con il pulsante Google Play e riconoscerà il codice. Poi apri «Amici».",
  "inv_nocode": "Nel link manca il codice. Chiedi al tuo amico di inviarlo di nuovo.",
  "inv_card_alt": "Cartolina d’invito a Koselig"
 },
 "pl": {
  "inv_title": "Zaproszenie do Koselig",
  "inv_desc": "Przytulna drewniana łamigłówka: zanieś choinkę do domu. Zainstaluj grę i dodaj znajomego kodem — zobaczcie, kto zajdzie dalej.",
  "inv_h1": "Zaproszono cię do Koselig",
  "inv_lead": "Układaj klocki w drewnianej tacy i pomóż chłopcu donieść choinkę do domu. Kto z was zajdzie dalej?",
  "inv_stores_h": "Najpierw zainstaluj grę",
  "inv_code_h": "Kod znajomego, który cię zaprosił",
  "inv_copy": "Kopiuj kod",
  "inv_copied": "Skopiowano",
  "inv_copy_fail": "Nie udało się. Zaznacz kod i skopiuj go ręcznie.",
  "inv_ios": "iPhone: otwórz grę i stuknij „Wklej zaproszenie”. Nie działa? Stuknij ten link jeszcze raz albo otwórz „Znajomi” → „Mam kod”.",
  "inv_ios_btn": "Skopiuj zaproszenie i pobierz grę",
  "inv_ios_note": "Skopiujemy zaproszenie. Gdy zainstalujesz grę, otwórz ją i stuknij „Wklej zaproszenie”.",
  "inv_ios_copied": "Zaproszenie skopiowane. Otwieramy App Store…",
  "inv_ios_fail": "Nie udało się skopiować. Zapamiętaj kod i pobierz grę przyciskiem poniżej.",
  "inv_android_go": "Otwieramy Google Play…",
  "inv_android": "Android: zainstaluj grę przyciskiem Google Play — sama rozpozna kod. Potem otwórz „Znajomi”.",
  "inv_nocode": "W linku nie ma kodu. Poproś znajomego, żeby wysłał go jeszcze raz.",
  "inv_card_alt": "Kartka z zaproszeniem do Koselig"
 }
}
for _l, _d in DRUG.items():
    L[_l].update(_d)
