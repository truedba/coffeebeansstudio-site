// Coffee Beans Studio — всё живое страницы. Правило владельца: движение живёт, только пока на него смотрят.
// Таймеров нет вовсе: параллакс считается в requestAnimationFrame ТОЛЬКО в ответ на прокрутку
// (вкладка в фоне не прокручивается — значит, ни такта), смена тона фона и цветение бонсая — IntersectionObserver.
(() => {
  // не даём показать сайт в чужом <iframe> (кликджекинг) — запасной путь, основной — заголовок frame-ancestors у Cloudflare
  try { if (self !== top) top.location.replace(location.href); } catch (e) { /* чужой фрейм без доступа — ничего не делаем */ }

  // почта собирается здесь: в HTML адреса нет (сборщикам спама нечего брать), без JS остаётся подпись и ссылка на поддержку
  for (const a of document.querySelectorAll('a[data-u]')) {
    const e = `${a.dataset.u}@${a.dataset.d}.${a.dataset.t}`;
    a.href = 'mailto:' + e + (a.dataset.s ? '?subject=' + a.dataset.s : '');
    a.textContent = e;
  }

  // «Реклама в Koselig» (koselig/ads/, жалоба на рекламу из игры): адрес из игры несёт ?v=1.0.18&p=android — показать строку
  // «Ваша игра: …» и дописать её в письмо. Берём ТОЛЬКО годное: версия — цифры через точку, платформа — ios/android;
  // остальное (и любые другие параметры) молча не используется. Текст — textContent, в разметку ничего не вставляется
  const ver = document.querySelector('[data-ver]');
  if (ver) {
    const q = new URLSearchParams(location.search);
    const v = q.get('v') || '', p = (q.get('p') || '').toLowerCase();
    const plat = { ios: 'iOS', android: 'Android' }[p];
    if (/^[0-9]{1,4}(\.[0-9]{1,4}){1,3}$/.test(v) && plat) {
      const line = ver.dataset.ver.replace('{v}', v).replace('{p}', plat);
      ver.textContent = line;
      ver.hidden = false;
      for (const a of document.querySelectorAll('a[data-u][data-s]')) a.href += '&body=' + encodeURIComponent(line + '\n\n');
    }
  }

  // «Друзья»: приглашение koselig/friend/ (ссылка из игры …/friend?k=КОД&d=<открытка>#s=<секрет>). Берём ТОЛЬКО годное из
  // строки запроса: k — 6 знаков алфавита кода игры, d — одна из шести открыток. Фрагмент адреса (секрет) здесь не читается
  // НИКОГДА — страж сборки «ЧТЕНИЕ ФРАГМЕНТА» валит сборку на любое обращение к нему. Текст — только textContent.
  const drug = document.body.dataset.drug;
  if (drug) {
    const q = new URLSearchParams(location.search);
    const k = (q.get('k') || '').toUpperCase().replace(/-/g, '');
    const kod = /^[23456789ABCDEFGHJKLMNPQRSTUVWXYZ]{6}$/.test(k) ? k : '';
    const d = ['gnom', 'malchik', 'volk', 'kot', 'zajka', 'medved'].includes(q.get('d')) ? q.get('d') : 'gnom';
    const keep = new URLSearchParams();
    if (kod) keep.set('k', kod);
    if (d !== 'gnom') keep.set('d', d);
    const tail = keep.toString() ? '?' + keep.toString() : '';
    const langLinks = [...document.querySelectorAll('[data-langs] a[hreflang]')];
    // английская /koselig/friend/ — адрес из игры для всех: переводим на язык телефона (если игрок сам не выбрал язык),
    // перенося только k и d; фрагмент при этом отбрасывается (в адресную строку языковой страницы секрет не попадает)
    let chosen = '';
    try { chosen = sessionStorage.getItem('drug-lang') || ''; } catch (e) { /* хранилище закрыто — не помним выбор */ }
    if (drug === 'en' && !chosen) {
      const want = (navigator.languages || [navigator.language || '']).map((l) => String(l).slice(0, 2).toLowerCase());
      const hit = want.map((l) => langLinks.find((a) => a.hreflang === l)).find(Boolean);
      if (hit && hit.hreflang !== 'en') { location.replace(hit.href + tail); return; }
    }
    for (const a of langLinks) {
      a.href += tail;
      a.addEventListener('click', () => { try { sessionStorage.setItem('drug-lang', a.hreflang); } catch (e) { /* без памяти */ } });
    }
    for (const f of document.querySelectorAll('[data-card]')) f.classList.toggle('on', f.dataset.card === d);
    const box = document.querySelector('[data-code-box]');
    if (kod) {
      document.querySelector('[data-code-text]').textContent = kod.slice(0, 3) + '-' + kod.slice(3);
      box.hidden = false;
      const play = document.querySelector('a.badge[href*="play.google.com"]');
      if (play) play.href += '&referrer=' + encodeURIComponent('k=' + kod);
      const android = /Android/i.test(navigator.userAgent);
      // Android (владелец 21.12): сам переводит в Google Play — та же ссылка с &referrer=k%3D<КОД> — через 0.8 с с надписью
      // «Открываем Google Play…»; код и значки остаются на странице запасным путём. Один раз за вкладку на код
      // (sessionStorage): «Назад» из Play не уводит снова. Хранилище закрыто — не переводим (нечем отличить возврат).
      // iPhone и компьютер — никогда: страж сборки «РЕДИРЕКТ В PLAY НЕ ТОЛЬКО ДЛЯ ANDROID»
      if (android && play) {
        let uzhe = true;
        try { uzhe = sessionStorage.getItem('drug-play') === kod; sessionStorage.setItem('drug-play', kod); } catch (e) { uzhe = true; }
        if (!uzhe) {
          document.querySelector('[data-play-msg]').hidden = false;
          setTimeout(() => { location.href = play.href; }, 800);
        }
      }
      // iPhone (владелец 20.12): «Скопировать приглашение и скачать» — по нажатию друга ссылка-приглашение (k и d из
      // строки запроса, фрагмента нет) уходит в буфер, сообщение видно, потом открывается App Store; в игре — «Вставить
      // приглашение». Не скопировалось — App Store не открываем: остаются код и значки. Android — блок скрыт (Install Referrer)
      const iosBox = document.querySelector('[data-ios-box]');
      if (android) iosBox.hidden = true;
      const priglashenie = 'https://coffeebeansstudio.eu/koselig/friend?' + keep.toString();
      const gmsg = document.querySelector('[data-go-msg]');
      const store = document.querySelector('a.badge[href*="apps.apple.com"]');
      document.querySelector('[data-copy-go]').addEventListener('click', () => {
        const fail = () => { gmsg.textContent = gmsg.dataset.fail; };
        const ok = () => { gmsg.textContent = gmsg.dataset.ok; if (store) setTimeout(() => { location.href = store.href; }, 900); };
        if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(priglashenie).then(ok, fail);
        else fail();
      });
      const msg = document.querySelector('[data-copy-msg]');
      document.querySelector('[data-copy]').addEventListener('click', () => {
        const sel = () => {   // запасной путь: выделить код, чтобы человек скопировал сам
          const r = document.createRange(); r.selectNodeContents(document.querySelector('[data-code-text]'));
          const s = getSelection(); s.removeAllRanges(); s.addRange(r);
          msg.textContent = msg.dataset.fail;
        };
        if (navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(kod).then(() => { msg.textContent = msg.dataset.ok; }, sel);
        } else sel();
      });
    } else {
      document.querySelector('[data-nocode]').hidden = false;
    }
  }

  // переключатель языков (<details>): закрыть по клику мимо и по Esc — без таймеров, только по событию
  const langs = document.querySelector('[data-langs]');
  if (langs) {
    document.addEventListener('click', (e) => { if (langs.open && !langs.contains(e.target)) langs.open = false; });
    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && langs.open) { langs.open = false; langs.querySelector('summary').focus(); }
    });
  }

  const body = document.body;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)');

  // свёрнутая вкладка: CSS-анимации на паузу
  document.addEventListener('visibilitychange', () => body.classList.toggle('paused', document.hidden));

  // тон фона по сцене, которая занимает середину экрана
  const scenes = document.querySelectorAll('[data-scene]');
  if (scenes.length) {
    const io = new IntersectionObserver((es) => {
      for (const e of es) if (e.isIntersecting) body.dataset.scene = e.target.dataset.scene;
    }, { rootMargin: '-45% 0px -45% 0px' });
    scenes.forEach((s) => io.observe(s));
  }

  // шапка становится плотной, когда первый экран ушёл
  const top = document.querySelector('[data-top]');
  const hero = document.querySelector('.hero, .k-hero');
  if (top && hero) {
    new IntersectionObserver(([e]) => top.classList.toggle('solid', !e.isIntersecting), { rootMargin: '-72px 0px 0px 0px' }).observe(hero);
  }

  // бонсай зацветает, когда его видно (как в игре после сборки) — один раз
  const bonsai = document.querySelector('.bonsai');
  if (bonsai) {
    const bo = new IntersectionObserver(([e]) => { if (e.isIntersecting) { bonsai.classList.add('in'); bo.disconnect(); } }, { threshold: 0.6 });
    bo.observe(bonsai);
  }

  // параллакс картинок сцен: только видимые, только по прокрутке
  const layers = [...document.querySelectorAll('.scene-img img, .word-img img, .finale-img img')];
  if (!layers.length) return;
  // наблюдаем секции, двигаем их картинки
  const secOf = new Map(layers.map((l) => [l.closest('section'), l]));
  const vis = new Set();
  const so = new IntersectionObserver((es) => es.forEach((e) => e.isIntersecting ? vis.add(e.target) : vis.delete(e.target)));
  secOf.forEach((_, s) => so.observe(s));
  let queued = false;
  const step = () => {
    queued = false;
    if (reduce.matches || document.hidden) return;
    const vh = innerHeight;
    vis.forEach((s) => {
      const r = s.getBoundingClientRect();
      const k = (r.top + r.height / 2 - vh / 2) / (vh + r.height); // -0.5…0.5
      secOf.get(s).style.transform = `translate3d(0, ${(k * -12).toFixed(2)}%, 0)`;
    });
  };
  const onScroll = () => { if (!queued) { queued = true; requestAnimationFrame(step); } };
  addEventListener('scroll', onScroll, { passive: true });
  addEventListener('resize', onScroll, { passive: true });
  onScroll();
})();
