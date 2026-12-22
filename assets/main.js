// Photo Cleaner site: progressive enhancement only. Every page works without this file.
// 1. Hero preview video: the poster image is the page's main image; the video is fetched only
//    after the page has loaded and the phone is on screen. Reduced motion or Save-Data keeps the
//    poster (the button still lets people play it). Visible pause control (WCAG 2.2.2).
// 2. Sticky download bar on small screens, shown once the hero has scrolled away. Dismissible.
// 3. Previous/next buttons for the screenshot strip on pointer devices (the strip scrolls without them).
// 4. Home hero swipe deck (_ops/build_hero.py): drag the top card or use the buttons, like the app. The counter adds each
//    card's size when it goes left. One short demo plays when the deck first comes into view (never with Reduce Motion
//    and never after the visitor has touched it). Without JS the first card shows still.
(function () {
  "use strict";
  var doc = document.documentElement;
  var ua = navigator.userAgent || "";
  doc.dataset.os = /android/i.test(ua) ? "android" : /iphone|ipad|ipod/i.test(ua) ? "ios" : "desktop";
  var T = ({
    fr: { pause: "Mettre en pause", play: "Lire l’aperçu", prev: "Captures précédentes", next: "Captures suivantes" },
    de: { pause: "Vorschau anhalten", play: "Vorschau abspielen", prev: "Vorherige Screenshots", next: "Nächste Screenshots" },
    es: { pause: "Pausar la vista previa", play: "Reproducir la vista previa", prev: "Capturas anteriores", next: "Capturas siguientes" },
    pt: { pause: "Pausar prévia", play: "Reproduzir prévia", prev: "Capturas anteriores", next: "Próximas capturas" },
    it: { pause: "Metti in pausa", play: "Riproduci anteprima", prev: "Schermate precedenti", next: "Schermate successive" },
    ja: { pause: "プレビューを一時停止", play: "プレビューを再生", prev: "前のスクリーンショット", next: "次のスクリーンショット" },
    ko: { pause: "미리보기 일시정지", play: "미리보기 재생", prev: "이전 스크린샷", next: "다음 스크린샷" },
    ru: { pause: "Пауза", play: "Показать превью", prev: "Предыдущие скриншоты", next: "Следующие скриншоты" }
  })[(doc.lang || "en").slice(0, 2)] || { pause: "Pause preview", play: "Play preview", prev: "Previous screenshots", next: "Next screenshots" };
  var hasIO = "IntersectionObserver" in window;
  var reduceMotion = window.matchMedia ? window.matchMedia("(prefers-reduced-motion: reduce)") : { matches: false };
  var conn = navigator.connection || {};
  var lowData = conn.saveData === true || /(^|-)2g$/.test(conn.effectiveType || "");
  var loaded = document.readyState === "complete";

  function initVideo(box) {
    var src = box.getAttribute("data-video");
    var screen = box.querySelector(".phone-screen");
    var btn = box.parentNode.querySelector(".vid-toggle");
    if (!src || !screen || !btn) return;
    var video = null, userPaused = false, inView = !hasIO;

    function setState(playing) {
      btn.classList.toggle("is-paused", !playing);
      btn.querySelector(".vid-label").textContent = playing ? T.pause : T.play;
    }
    function attach() {
      if (video) return;
      video = document.createElement("video");
      video.muted = true;
      video.defaultMuted = true;
      video.loop = true;
      video.playsInline = true;
      video.setAttribute("muted", "");
      video.setAttribute("playsinline", "");
      video.setAttribute("aria-hidden", "true");
      video.setAttribute("tabindex", "-1");
      video.preload = "auto";
      video.className = "phone-video";
      video.addEventListener("playing", function () { box.classList.add("has-video"); setState(true); });
      video.addEventListener("pause", function () { setState(false); });
      video.src = src;
      screen.appendChild(video);
    }
    function play() {
      attach();
      var p = video.play();
      if (p && p.catch) p.catch(function () { setState(false); });
    }
    function detach() {
      // Stop any download in flight so the page can enter the back/forward cache.
      if (!video) return;
      video.pause();
      video.removeAttribute("src");
      video.load();
      screen.removeChild(video);
      video = null;
      box.classList.remove("has-video");
      setState(false);
    }
    function autoplayAllowed() { return !reduceMotion.matches && !lowData && !userPaused; }
    function maybeStart() { if (loaded && inView && autoplayAllowed()) play(); }

    btn.hidden = false;
    setState(false);
    btn.addEventListener("click", function () {
      if (video && !video.paused) { userPaused = true; video.pause(); }
      else { userPaused = false; play(); }
    });
    if (hasIO) {
      new IntersectionObserver(function (entries) {
        inView = entries[0].isIntersecting;
        if (!inView) { if (video && !video.paused) video.pause(); }
        else if (video && !userPaused && (autoplayAllowed() || video.currentTime > 0)) play();
        else maybeStart();
      }, { threshold: 0.2 }).observe(box);
    }
    window.addEventListener("load", function () { loaded = true; setTimeout(maybeStart, 300); });
    if (reduceMotion.addEventListener) {
      reduceMotion.addEventListener("change", function () { if (reduceMotion.matches && video) video.pause(); else maybeStart(); });
    }
    window.addEventListener("pagehide", detach);
    window.addEventListener("pageshow", function (e) { if (e.persisted) maybeStart(); });
    if (loaded) maybeStart();
  }

  function initSticky(bar) {
    var KEY = "pc-download-bar-hidden";
    try { if (sessionStorage.getItem(KEY) === "1") { bar.hidden = true; return; } } catch (e) {}
    var trigger = document.querySelector(".hero") || document.querySelector("main h1");
    if (!hasIO || !trigger) return;
    var close = bar.querySelector(".sticky-close");
    var ctas = document.querySelectorAll("main .store-cta, .site-footer .store-badge-sm");
    var past = false, visible = [];
    function update() {
      var anyVisible = false;
      for (var i = 0; i < visible.length; i++) if (visible[i]) anyVisible = true;
      bar.classList.toggle("is-shown", past && !anyVisible);
    }
    doc.classList.add("sticky-on");
    if (window.requestAnimationFrame) requestAnimationFrame(function () { requestAnimationFrame(function () { doc.classList.add("sticky-ready"); }); });
    new IntersectionObserver(function (entries) {
      var e = entries[0];
      past = !e.isIntersecting && e.boundingClientRect.top < 0;
      update();
    }).observe(trigger);
    if (ctas.length) {
      var io = new IntersectionObserver(function (entries) {
        for (var i = 0; i < entries.length; i++) {
          for (var j = 0; j < ctas.length; j++) if (ctas[j] === entries[i].target) visible[j] = entries[i].isIntersecting;
        }
        update();
      });
      for (var k = 0; k < ctas.length; k++) io.observe(ctas[k]);
    }
    if (close) {
      close.hidden = false;
      close.addEventListener("click", function () {
        bar.classList.remove("is-shown");
        bar.hidden = true;
        doc.classList.remove("sticky-on", "sticky-ready");
        try { sessionStorage.setItem(KEY, "1"); } catch (e) {}
      });
    }
  }

  function initStrip(wrap) {
    var strip = wrap.querySelector(".strip");
    if (!strip || !strip.scrollBy) return;
    function button(cls, label, d) {
      var b = document.createElement("button");
      b.type = "button";
      b.className = "strip-btn " + cls;
      b.setAttribute("aria-label", label);
      b.innerHTML = '<svg viewBox="0 0 16 16" aria-hidden="true" focusable="false"><path d="' + d + '" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>';
      wrap.appendChild(b);
      return b;
    }
    var prev = button("strip-prev", T.prev, "M10 3L5 8l5 5");
    var next = button("strip-next", T.next, "M6 3l5 5-5 5");
    function go(dir) {
      strip.scrollBy({ left: dir * strip.clientWidth * 0.8, behavior: reduceMotion.matches ? "auto" : "smooth" });
    }
    function update() {
      prev.disabled = strip.scrollLeft <= 2;
      next.disabled = strip.scrollLeft + strip.clientWidth >= strip.scrollWidth - 2;
    }
    prev.addEventListener("click", function () { go(-1); });
    next.addEventListener("click", function () { go(1); });
    strip.addEventListener("scroll", update, { passive: true });
    window.addEventListener("resize", update);
    update();
  }


  function initDeck(deck) {
    var area = deck.parentNode;
    var list = deck.querySelector(".deck-cards");
    var cards = Array.prototype.slice.call(list.children);
    var controls = area.querySelector(".deck-controls");
    var hint = area.querySelector(".deck-hint");
    var prompt = area.querySelector(".demo-title");
    var replay = area.querySelector(".demo-replay");
    var end = deck.querySelector(".dend");
    var again = deck.querySelector(".dagain");
    var btnDel = area.querySelector(".dbtn-del");
    var btnKeep = area.querySelector(".dbtn-keep");
    var freedBox = area.querySelector(".freed");
    var freedEl = area.querySelector(".freed-n");
    var totalEl = deck.querySelector(".freed-total");
    var live = area.querySelector("[data-live]");
    var freedWord = deck.getAttribute("data-freed") || "";
    if (!cards.length || !controls || !end || !freedEl) return;
    var u = (deck.getAttribute("data-units") || "MB|GB|.").split("|");
    var pos = 0, freed = 0, shown = 0, lock = false, touched = false, demoTimer = null, raf = 0;

    function fmt(mb) {
      if (mb <= 0) return "0 " + u[0];
      var big = mb >= 1000, v = big ? mb / 1000 : mb;
      var s = v < 10 ? v.toFixed(1) : String(Math.round(v));
      return s.replace(".", u[2]) + " " + (big ? u[1] : u[0]);
    }
    function stamp(c, dir, k) {
      c.querySelector(".stamp-del").style.opacity = dir < 0 ? k : 0;
      c.querySelector(".stamp-keep").style.opacity = dir > 0 ? k : 0;
    }
    function layout() {
      for (var i = 0; i < cards.length; i++) {
        var c = cards[i], d = i - pos;
        c.classList.toggle("is-gone", d < 0);
        c.classList.toggle("is-deep", d > 2);
        if (d >= 0) { c.classList.remove("is-out"); c.style.setProperty("--i", Math.min(d, 3)); c.style.transform = ""; stamp(c, 0, 0); }
        if (d === 0) c.removeAttribute("aria-hidden"); else c.setAttribute("aria-hidden", "true");
      }
      var done = pos >= cards.length;
      btnDel.disabled = btnKeep.disabled = done;
      end.hidden = !done;
      controls.hidden = done;
      if (hint) hint.hidden = done;
      if (prompt) prompt.hidden = done || reduceMotion.matches;
    }
    function count(target, announce) {
      var from = shown, t0 = 0, dur = reduceMotion.matches ? 0 : 480;
      freed = target;
      if (raf) cancelAnimationFrame(raf);
      function step(ts) {
        if (!t0) t0 = ts;
        var k = dur ? Math.min(1, (ts - t0) / dur) : 1;
        shown = from + (target - from) * (1 - Math.pow(1 - k, 3));
        freedEl.textContent = fmt(k < 1 ? shown : target);
        if (k < 1) raf = requestAnimationFrame(step);
        else { shown = target; raf = 0; if (announce && live) live.textContent = fmt(target) + " " + freedWord; }
      }
      raf = requestAnimationFrame(step);
      freedBox.classList.remove("bump"); void freedBox.offsetWidth; freedBox.classList.add("bump");
    }
    function fling(dir, byUser) {
      if (lock || pos >= cards.length) return;
      lock = true;
      var c = cards[pos], w = deck.offsetWidth || 300;
      c.classList.remove("is-dragging");
      c.style.transform = "translate(" + (dir * w * 1.6) + "px, -24px) rotate(" + (dir * 26) + "deg)";
      stamp(c, dir, 1);
      if (dir < 0) {
        count(freed + parseFloat(c.getAttribute("data-mb") || "0"), byUser);
        if (byUser && navigator.vibrate) { try { navigator.vibrate(8); } catch (e) {} }
      }
      pos++;
      c.classList.add("is-gone");
      // Once off screen, a thrown card leaves the layout: its transform would otherwise widen the page on phones.
      setTimeout(function () { if (c.classList.contains("is-gone")) c.classList.add("is-out"); }, 460);
      setTimeout(function () {
        lock = false;
        layout();
        if (pos >= cards.length) {
          if (totalEl) totalEl.textContent = fmt(freed);
          if (byUser && end.contains && document.activeElement && area.contains(document.activeElement)) { end.setAttribute("tabindex", "-1"); end.focus({ preventScroll: true }); }
        }
      }, 90);
      // the cards below move up right away
      for (var i = pos; i < cards.length; i++) cards[i].style.setProperty("--i", Math.min(i - pos, 3));
    }
    // Show the stamp before the card leaves. Only sample cards ever move automatically.
    var demoCard = null;
    function stopDemo() {
      touched = true;
      clearTimeout(demoTimer);
      if (demoCard) {
        demoCard.style.transform = "";
        stamp(demoCard, 0, 0);
        demoCard = null;
      }
      if (prompt) {
        prompt.firstChild.nodeValue = "Your turn ";
        prompt.lastElementChild.textContent = "↘";
      }
      if (replay) replay.hidden = reduceMotion.matches;
    }
    function showSwipe() {
      if (touched || pos >= 2 || reduceMotion.matches || document.hidden) return;
      var dir = pos === 0 ? 1 : -1;
      demoCard = cards[pos];
      demoCard.style.transform = "translateX(" + dir * 23 + "%) rotate(" + dir * 8 + "deg)";
      stamp(demoCard, dir, 1);
      if (prompt) {
        prompt.firstChild.nodeValue = dir > 0 ? "Right to keep " : "Left to delete ";
        prompt.lastElementChild.textContent = dir > 0 ? "→" : "←";
      }
      demoTimer = setTimeout(function () {
        if (touched || reduceMotion.matches || document.hidden) { stopDemo(); return; }
        demoCard = null;
        fling(dir, false);
        demoTimer = setTimeout(pos === 1 ? showSwipe : stopDemo, 800);
      }, 760);
    }

    // Dragging: horizontal moves only; vertical ones stay page scrolls (touch-action: pan-y on the cards).
    var drag = null;
    list.addEventListener("pointerdown", function (e) {
      var c = cards[pos];
      if (!c || lock || e.button > 0 || !c.contains(e.target)) return;
      stopDemo();
      drag = { x: e.clientX, y: e.clientY, t: Date.now(), id: e.pointerId, c: c, dx: 0, axis: null };
    });
    list.addEventListener("pointermove", function (e) {
      if (!drag || e.pointerId !== drag.id) return;
      var dx = e.clientX - drag.x, dy = e.clientY - drag.y;
      if (!drag.axis) {
        if (Math.abs(dx) < 6 && Math.abs(dy) < 6) return;
        drag.axis = Math.abs(dx) > Math.abs(dy) ? "x" : "y";
        if (drag.axis === "x") { try { drag.c.setPointerCapture(e.pointerId); } catch (err) {} drag.c.classList.add("is-dragging"); drag.t = Date.now(); drag.x0 = dx; }
      }
      if (drag.axis !== "x") return;
      drag.dx = dx;
      drag.c.style.transform = "translate(" + dx + "px, " + (dy * 0.15) + "px) rotate(" + (dx / 18) + "deg)";
      stamp(drag.c, dx < 0 ? -1 : 1, Math.min(1, Math.abs(dx) / 90));
      e.preventDefault();
    });
    function up(e) {
      if (!drag || e.pointerId !== drag.id) return;
      var d = drag; drag = null;
      if (d.axis !== "x") return;
      d.c.classList.remove("is-dragging");
      var speed = Math.abs(d.dx) / Math.max(1, Date.now() - d.t);
      if (Math.abs(d.dx) > (deck.offsetWidth || 300) * 0.28 || (speed > 0.6 && Math.abs(d.dx) > 30)) fling(d.dx < 0 ? -1 : 1, true);
      else { d.c.style.transform = ""; stamp(d.c, 0, 0); }
    }
    list.addEventListener("pointerup", up);
    list.addEventListener("pointercancel", up);
    btnDel.addEventListener("click", function () { stopDemo(); fling(-1, true); });
    btnKeep.addEventListener("click", function () { stopDemo(); fling(1, true); });
    area.addEventListener("keydown", function (e) {
      if (e.key === "ArrowLeft") { stopDemo(); fling(-1, true); e.preventDefault(); }
      else if (e.key === "ArrowRight") { stopDemo(); fling(1, true); e.preventDefault(); }
    });
    function resetDeck() {
      stopDemo();
      if (raf) { cancelAnimationFrame(raf); raf = 0; }
      pos = 0; shown = 0; freed = 0; freedEl.textContent = fmt(0);
      if (live) live.textContent = "";
      for (var i = 0; i < cards.length; i++) { cards[i].classList.remove("is-gone"); cards[i].style.transform = ""; }
      layout();
    }
    if (again) again.addEventListener("click", function () {
      resetDeck();
      btnDel.focus({ preventScroll: true });
    });
    if (replay) replay.addEventListener("click", function () {
      if (lock || reduceMotion.matches) return;
      resetDeck();
      touched = false;
      replay.hidden = true;
      prompt.firstChild.nodeValue = "Watch a swipe ";
      btnKeep.focus({preventScroll: true});
      demoTimer = setTimeout(showSwipe, 650);
    });

    deck.classList.add("is-live");
    controls.hidden = false;
    if (hint) hint.hidden = false;
    freedEl.textContent = fmt(0);
    layout();
    if (hasIO && !reduceMotion.matches) {
      var visible = false;
      function scheduleDemo() {
        clearTimeout(demoTimer);
        if (touched) return;
        if (!visible || document.hidden || reduceMotion.matches) {
          if (demoCard || pos) stopDemo();
          return;
        }
        demoTimer = setTimeout(showSwipe, 900);
      }
      var io = new IntersectionObserver(function (entries) {
        visible = entries[0].intersectionRatio >= 0.55;
        scheduleDemo();
      }, { threshold: 0.55 });
      document.addEventListener("visibilitychange", scheduleDemo);
      if (reduceMotion.addEventListener) reduceMotion.addEventListener("change", function () {
        stopDemo();
        layout();
      });
      io.observe(deck);
    }
  }

  var strips = document.querySelectorAll(".strip-wrap");
  for (var s = 0; s < strips.length; s++) initStrip(strips[s]);
  var boxes = document.querySelectorAll("[data-video]");
  for (var i = 0; i < boxes.length; i++) initVideo(boxes[i]);
  var decks = document.querySelectorAll("[data-deck]");
  for (var dk = 0; dk < decks.length; dk++) initDeck(decks[dk]);
  var bar = document.querySelector(".sticky-cta");
  if (bar) initSticky(bar);
})();
