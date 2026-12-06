/* Mr Absorber — interaksi laman (tanpa kebergantungan).
   Butang [data-pick] membuka dialog "Pilih Cawangan" yang mengandungi pautan WhatsApp setiap staf.
   data-msg pada butang = mesej pra-isi WhatsApp (cth. "Saya nak checking absorber"). */
(() => {
  'use strict';
  const root = document.documentElement;
  root.classList.add('js');

  /* ---------- Lagu tema "Mr Absorber Kelantan": main bila pelawat tekan Masuk; butang Lagu untuk main/henti.
     Pilihan pelawat diingat (localStorage), kedudukan lagu disambung antara halaman (sessionStorage). ---------- */
  const song = document.getElementById('song'), mbtn = document.getElementById('music');
  const store = (k, v, s = localStorage) => { try { v === null ? s.removeItem(k) : s.setItem(k, v); } catch (e) {} };
  const read = (k, s = localStorage) => { try { return s.getItem(k); } catch (e) { return null; } };
  let fadeT = 0, hiddenPause = false;
  const fade = (to, ms, done) => {
    clearInterval(fadeT); const from = song.volume, t0 = Date.now();
    fadeT = setInterval(() => { const k = Math.min(1, (Date.now() - t0) / ms); song.volume = from + (to - from) * k; if (k >= 1) { clearInterval(fadeT); done && done(); } }, 40);
  };
  const setUI = on => { if (!mbtn) return; mbtn.classList.toggle('is-on', on); mbtn.setAttribute('aria-pressed', String(on)); mbtn.setAttribute('aria-label', on ? 'Hentikan lagu Mr Absorber Kelantan' : 'Main lagu Mr Absorber Kelantan'); };
  const playSong = () => {
    if (!song || !song.paused) return Promise.resolve(!!song);
    const t = +read('ma-song-t', sessionStorage); if (t > 0 && song.currentTime === 0) { try { song.currentTime = t; } catch (e) {} }
    song.volume = 0;
    return song.play().then(() => { fade(.75, 1400); return true; }).catch(() => false);
  };
  const stopSong = () => { if (song && !song.paused) fade(0, 350, () => song.pause()); };
  if (song) {
    song.addEventListener('play', () => { setUI(true); store('ma-song-on', '1', sessionStorage); });
    song.addEventListener('pause', () => { setUI(false); if (!song.ended) store('ma-song-t', String(song.currentTime), sessionStorage); if (!hiddenPause) store('ma-song-on', null, sessionStorage); });
    song.addEventListener('ended', () => { store('ma-song-t', null, sessionStorage); store('ma-song-on', null, sessionStorage); song.currentTime = 0; });
    addEventListener('pagehide', () => { if (!song.paused && !song.ended) store('ma-song-t', String(song.currentTime), sessionStorage); });
    document.addEventListener('visibilitychange', () => {
      if (document.hidden && !song.paused) { hiddenPause = true; song.pause(); }
      else if (!document.hidden && hiddenPause) { hiddenPause = false; playSong(); }
    });
    if (mbtn) mbtn.addEventListener('click', () => {
      if (song.paused) { store('ma-music', 'on'); playSong(); } else { store('ma-music', 'off'); stopSong(); }
    });
    // Sambung lagu di halaman lain jika ia sedang dimainkan (penyemak imbas mungkin perlukan satu sentuhan dahulu)
    if (read('ma-song-on', sessionStorage) && read('ma-music') !== 'off') {
      playSong().then(ok => {
        if (ok) return;
        const once = () => { ['pointerdown', 'keydown'].forEach(ev => removeEventListener(ev, once, true)); if (read('ma-music') !== 'off') playSong(); };
        ['pointerdown', 'keydown'].forEach(ev => addEventListener(ev, once, true));
      });
    }
  }

  /* ---------- Cover / intro: sekali setiap sesi. Butang muncul selepas bar loading; auto-masuk selepas 9 s ---------- */
  const cover = document.getElementById('cover');
  if (cover && !root.classList.contains('cover-seen')) {
    const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
    const go = document.getElementById('coverGo');
    let left = false;
    const ready = () => { cover.classList.add('is-ready'); go && go.focus({ preventScroll: true }); };
    const enter = () => {
      if (left) return; left = true;
      if (read('ma-music') !== 'off') playSong();
      try { sessionStorage.setItem('ma-cover', '1'); } catch (e) {}
      cover.classList.add('is-ready', 'is-leaving');
      setTimeout(() => { cover.hidden = true; root.classList.add('cover-seen'); }, reduce ? 0 : 1150);
    };
    setTimeout(ready, reduce ? 0 : 2600);
    setTimeout(enter, 9000);
    cover.querySelectorAll('[data-enter]').forEach(b => b.addEventListener('click', e => { e.stopPropagation(); enter(); }));
    cover.addEventListener('click', () => { if (cover.classList.contains('is-ready')) enter(); });
    document.addEventListener('keydown', e => { if (!left && ['Enter', 'Escape', ' '].includes(e.key)) { e.preventDefault(); enter(); } });
  } else if (cover) cover.hidden = true;
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];
  const DEFAULT_MSG = 'Salam Mr Absorber, saya nak tanya tentang servis kereta.';

  /* ---------- Marquee: gandakan item untuk gelungan lancar ---------- */
  const mq = $('#marquee');
  if (mq) [...mq.children].forEach(li => { const c = li.cloneNode(true); c.setAttribute('aria-hidden', 'true'); mq.appendChild(c); });

  const yr = $('#yr'); if (yr) yr.textContent = new Date().getFullYear();

  /* ---------- Nav ---------- */
  const nav = $('#nav'), burger = $('#burger'), menu = $('#menu'), totop = $('.totop');
  const onScroll = () => { nav && nav.classList.toggle('is-scrolled', scrollY > 10); totop && totop.classList.toggle('is-on', scrollY > 900); };
  addEventListener('scroll', onScroll, { passive: true }); onScroll();
  const setMenu = open => { if (!menu) return; menu.classList.toggle('is-open', open); burger.setAttribute('aria-expanded', String(open)); burger.setAttribute('aria-label', open ? 'Tutup menu' : 'Buka menu'); };
  if (burger) burger.addEventListener('click', () => setMenu(!menu.classList.contains('is-open')));
  if (menu) $$('a', menu).forEach(a => a.addEventListener('click', () => setMenu(false)));
  const links = $$('.menu a[href^="#"]');
  if ('IntersectionObserver' in window && links.length) {
    const spy = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) links.forEach(l => l.classList.toggle('is-active', l.getAttribute('href') === '#' + e.target.id)); }), { rootMargin: '-45% 0px -50% 0px' });
    links.forEach(l => { const t = document.getElementById(l.getAttribute('href').slice(1)); if (t) spy.observe(t); });
  }

  /* ---------- Muncul semasa skrol ---------- */
  const reveals = $$('.reveal');
  if ('IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
    const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); } }), { rootMargin: '0px 0px -8% 0px', threshold: 0.06 });
    reveals.forEach(el => io.observe(el));
  } else reveals.forEach(el => el.classList.add('is-in'));

  /* ---------- Lapisan dialog ---------- */
  let lastFocus = null;
  const openLayer = el => { lastFocus = document.activeElement; el.hidden = false; document.body.classList.add('lock'); $('[data-close]', el)?.focus(); };
  const closeLayer = el => { el.hidden = true; if (!$('.modal:not([hidden]), .lb:not([hidden])')) document.body.classList.remove('lock'); lastFocus?.focus?.(); };
  const trap = (el, e) => {
    if (e.key !== 'Tab') return;
    const f = $$('a[href], button:not([disabled]), [tabindex]:not([tabindex="-1"])', el).filter(x => x.offsetParent !== null);
    if (!f.length) return;
    if (e.shiftKey && document.activeElement === f[0]) { e.preventDefault(); f[f.length - 1].focus(); }
    else if (!e.shiftKey && document.activeElement === f[f.length - 1]) { e.preventDefault(); f[0].focus(); }
  };

  /* ---------- Pilih cawangan (WhatsApp) ---------- */
  const pick = $('#pick');
  const setMsg = msg => $$('#pick a[data-phone]').forEach(a => { a.href = `https://wa.me/${a.dataset.phone}?text=${encodeURIComponent(msg)}`; });
  if (pick) {
    $$('[data-pick]').forEach(b => b.addEventListener('click', e => {
      e.preventDefault();
      setMsg(b.dataset.msg || DEFAULT_MSG);
      const t = $('#pickTitle'); if (t) t.textContent = b.dataset.title || 'Pilih Cawangan Terdekat';
      openLayer(pick);
    }));
    pick.addEventListener('click', e => { if (e.target === pick || e.target.closest('[data-close]')) closeLayer(pick); });
  }

  /* ---------- Lightbox (galeri + gambar [data-zoom]) ---------- */
  const lb = $('#lb'), lbImg = $('#lbImg'), lbCap = $('#lbCap');
  let lbList = [], lbIdx = 0;
  const showLb = i => {
    lbIdx = (i + lbList.length) % lbList.length;
    lbImg.src = lbList[lbIdx].src; lbImg.alt = lbList[lbIdx].cap;
    lbCap.textContent = lbList[lbIdx].cap + (lbList.length > 1 ? `  ·  ${lbIdx + 1} / ${lbList.length}` : '');
    $('#lbPrev').hidden = $('#lbNext').hidden = lbList.length < 2;
  };
  const openLb = (list, i) => { lbList = list; showLb(i); openLayer(lb); };
  if (lb) {
    $('#lbPrev').addEventListener('click', () => showLb(lbIdx - 1));
    $('#lbNext').addEventListener('click', () => showLb(lbIdx + 1));
    lb.addEventListener('click', e => { if (e.target === lb || e.target.closest('[data-close]')) closeLayer(lb); });
    let x0 = null;
    lbImg.addEventListener('touchstart', e => { x0 = e.touches[0].clientX; }, { passive: true });
    lbImg.addEventListener('touchend', e => { if (x0 === null) return; const dx = e.changedTouches[0].clientX - x0; x0 = null; if (Math.abs(dx) > 40) showLb(lbIdx + (dx > 0 ? -1 : 1)); });
    const galBtns = $$('#gallery [data-full]');
    const galItems = galBtns.map(b => ({ src: b.dataset.full, cap: b.dataset.cap || '' }));
    galBtns.forEach((b, i) => b.addEventListener('click', () => openLb(galItems, i)));
    $$('[data-zoom]').forEach(el => {
      el.setAttribute('role', 'button'); el.tabIndex = 0;
      const go = () => openLb([{ src: el.dataset.zoom, cap: el.dataset.cap || '' }], 0);
      el.addEventListener('click', go);
      el.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); go(); } });
    });
  }

  document.addEventListener('keydown', e => {
    const top = lb && !lb.hidden ? lb : pick && !pick.hidden ? pick : null;
    if (!top) { if (e.key === 'Escape') setMenu(false); return; }
    trap(top, e);
    if (e.key === 'Escape') closeLayer(top);
    if (top === lb && e.key === 'ArrowLeft') showLb(lbIdx - 1);
    if (top === lb && e.key === 'ArrowRight') showLb(lbIdx + 1);
  });

  /* ---------- Peta bertab: muat bila hampir kelihatan ---------- */
  const map = $('#mapFrame');
  if (map) {
    const tabs = $$('.map__tabs button');
    let loaded = false;
    const load = () => { if (!loaded) { loaded = true; map.src = tabs.find(t => t.classList.contains('is-on'))?.dataset.src || map.dataset.src; } };
    tabs.forEach(t => t.addEventListener('click', () => {
      tabs.forEach(x => { x.classList.toggle('is-on', x === t); x.setAttribute('aria-pressed', String(x === t)); });
      map.title = 'Peta lokasi ' + t.textContent.trim(); loaded = true; map.src = t.dataset.src;
    }));
    if ('IntersectionObserver' in window) { const mo = new IntersectionObserver(es => { if (es.some(e => e.isIntersecting)) { load(); mo.disconnect(); } }, { rootMargin: '400px' }); mo.observe(map); } else load();
  }
})();
