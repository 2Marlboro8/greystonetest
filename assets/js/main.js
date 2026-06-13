// GreyStone — shared scripts
const header = document.querySelector(".site-header");
const burger = document.getElementById("burger");
const navLinks = document.getElementById("navLinks");

window.addEventListener("scroll", () =>
  header.classList.toggle("scrolled", window.scrollY > 16)
);

if (burger) {
  burger.addEventListener("click", () => {
    const open = navLinks.classList.toggle("open");
    burger.classList.toggle("open", open);
    burger.setAttribute("aria-expanded", open);
  });
}
document.querySelectorAll(".nav-links a").forEach((a) =>
  a.addEventListener("click", () => {
    navLinks.classList.remove("open");
    if (burger) burger.classList.remove("open");
  })
);

// count-up animation for stat numbers (e.g. "200+", "100%", "24/7")
const prefersReduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
function countUp(el) {
  const raw = el.textContent.trim();
  const m = raw.match(/^(\d+)(.*)$/s);
  if (!m) return;
  const target = parseInt(m[1], 10);
  const suffix = m[2];
  if (prefersReduced || target === 0) { el.textContent = target + suffix; return; }
  const dur = 1200, start = performance.now();
  function tick(now) {
    const p = Math.min((now - start) / dur, 1);
    const eased = 1 - Math.pow(1 - p, 3);
    el.textContent = Math.round(target * eased) + suffix;
    if (p < 1) requestAnimationFrame(tick);
  }
  requestAnimationFrame(tick);
}

// scroll reveals + progress bars
const observer = new IntersectionObserver(
  (entries) => {
    entries.forEach((entry) => {
      if (!entry.isIntersecting) return;
      entry.target.classList.add("visible");
      if (entry.target.classList.contains("panel")) {
        entry.target
          .querySelectorAll(".progress")
          .forEach((p) => p.classList.add("animate"));
      }
      if (entry.target.classList.contains("stat")) {
        const n = entry.target.querySelector("strong");
        if (n) countUp(n);
      }
      observer.unobserve(entry.target);
    });
  },
  { threshold: 0.15 }
);
document.querySelectorAll(".reveal").forEach((el) => observer.observe(el));

// current year
document.querySelectorAll("[data-year]").forEach(
  (el) => (el.textContent = new Date().getFullYear())
);

// hero drawing: start after fonts/first paint
requestAnimationFrame(() =>
  requestAnimationFrame(() => document.body.classList.add("loaded"))
);

// contact form -> WhatsApp
document.querySelectorAll(".contact-form").forEach((form) =>
  form.addEventListener("submit", (e) => {
    e.preventDefault();
    const data = new FormData(form);
    const tpl = form.dataset.tpl || "{name} / {contact} / {service} / {message}";
    const text = tpl
      .replace("{name}", data.get("name") || "")
      .replace("{contact}", data.get("contact") || "")
      .replace("{service}", data.get("service") || "")
      .replace("{message}", data.get("message") || "");
    const wa = form.dataset.wa;
    window.open(
      "https://wa.me/" + wa + "?text=" + encodeURIComponent(text),
      "_blank",
      "noopener"
    );
  })
);


// Fallback: reveal anything already in the viewport shortly after load
function fallbackReveal(){
  const vh = window.innerHeight || document.documentElement.clientHeight;
  document.querySelectorAll(".reveal:not(.visible)").forEach((el) => {
    const r = el.getBoundingClientRect();
    if (r.top < vh * 0.92) el.classList.add("visible");
  });
}
window.addEventListener("load", () => setTimeout(fallbackReveal, 400));

// showreel -> play local video on hover (mouse) / when in view (touch), + sound toggle
(function () {
  const ICON_MUTED =
    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M11 5L6 9H3v6h3l5 4V5z"/><path d="M22 9l-6 6M16 9l6 6"/></svg>';
  const ICON_ON =
    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M11 5L6 9H3v6h3l5 4V5z"/><path d="M16 9a4 4 0 010 6M19 6a8 8 0 010 12"/></svg>';

  const coarse = window.matchMedia("(hover: none), (pointer: coarse)").matches;

  document.querySelectorAll(".showreel").forEach((wrap) => {
    const video = wrap.querySelector(".showreel__video");
    if (!video) return;
    const play = () => {
      wrap.classList.add("is-playing");
      if (video.play) video.play().catch(() => {});
    };
    const stop = () => {
      wrap.classList.remove("is-playing");
      if (video.pause) video.pause();
    };

    if (coarse) {
      // touch devices have no hover -> play while the reel is in view
      const io = new IntersectionObserver(
        (entries) => entries.forEach((e) => (e.isIntersecting && e.intersectionRatio >= 0.6 ? play() : stop())),
        { threshold: [0, 0.6, 1] }
      );
      io.observe(wrap);
    } else {
      wrap.addEventListener("mouseenter", play);
      wrap.addEventListener("mouseleave", stop);
      wrap.addEventListener("focusin", play);
      wrap.addEventListener("focusout", stop);
    }
  });

  document.querySelectorAll(".showreel__sound").forEach((btn) => {
    const wrap = btn.closest(".showreel");
    const video = wrap && wrap.querySelector("video");
    if (!video) return;
    const labelOn = btn.dataset.labelOn || "Sound on";
    const labelOff = btn.dataset.labelOff || "Mute";
    function sync() {
      const on = !video.muted;
      btn.innerHTML = on ? ICON_ON : ICON_MUTED;
      btn.setAttribute("aria-pressed", String(on));
      btn.setAttribute("aria-label", on ? labelOff : labelOn);
    }
    btn.addEventListener("click", (e) => {
      e.stopPropagation();
      video.muted = !video.muted;
      if (!video.muted && video.play) video.play().catch(() => {});
      sync();
    });
    sync();
  });
})();

// ============ MOTION LAYER ============
const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
const finePointer = window.matchMedia("(hover: hover) and (pointer: fine)").matches;

// ---- Lenis smooth (inertial) scroll, loaded from CDN on demand ----
(function () {
  if (reducedMotion) return;
  const s = document.createElement("script");
  s.src = "https://unpkg.com/lenis@1.1.20/dist/lenis.min.js";
  s.onload = () => {
    if (typeof Lenis === "undefined") return;
    const lenis = new Lenis({ duration: 1.1, smoothWheel: true });
    (function raf(t) { lenis.raf(t); requestAnimationFrame(raf); })();
    window.__lenis = lenis;
    // route in-page anchor links through Lenis for a smooth glide
    document.querySelectorAll('a[href^="#"]').forEach((a) => {
      a.addEventListener("click", (e) => {
        const id = a.getAttribute("href");
        if (id.length > 1 && document.querySelector(id)) {
          e.preventDefault();
          lenis.scrollTo(id, { offset: -10 });
        } else if (id === "#top") {
          e.preventDefault();
          lenis.scrollTo(0);
        }
      });
    });
  };
  s.onerror = () => {}; // fail silently -> native scroll
  document.head.appendChild(s);
})();

// ---- headline reveal: rise words from a clipped line ----
(function () {
  if (reducedMotion) return;
  const targets = document.querySelectorAll("h1, .section-head h2");
  if (!targets.length) return;
  targets.forEach((el) => {
    if (el.dataset.split || el.querySelector(".word")) return;
    el.dataset.split = "1";
    const words = el.textContent.trim().split(/\s+/);
    el.innerHTML = words
      .map((w) => `<span class="word"><span class="word__in">${w}</span></span>`)
      .join(" ");
  });
  const io = new IntersectionObserver(
    (entries) => {
      entries.forEach((e) => {
        if (!e.isIntersecting) return;
        e.target.querySelectorAll(".word__in").forEach((w, i) => {
          w.style.transitionDelay = i * 55 + "ms";
        });
        e.target.classList.add("words-in");
        io.unobserve(e.target);
      });
    },
    { threshold: 0.2 }
  );
  targets.forEach((el) => io.observe(el));
})();

// ---- magnetic buttons (desktop) ----
(function () {
  if (reducedMotion || !finePointer) return;
  document.querySelectorAll(".btn--primary, .nav-cta").forEach((btn) => {
    btn.classList.add("magnetic");
    btn.addEventListener("mousemove", (e) => {
      const r = btn.getBoundingClientRect();
      const mx = e.clientX - r.left - r.width / 2;
      const my = e.clientY - r.top - r.height / 2;
      btn.style.transform = `translate(${mx * 0.25}px, ${my * 0.4}px)`;
    });
    btn.addEventListener("mouseleave", () => (btn.style.transform = ""));
  });
})();

// ---- custom cursor ring (desktop) ----
(function () {
  if (reducedMotion || !finePointer) return;
  const ring = document.createElement("div");
  ring.className = "cursor-ring";
  document.body.appendChild(ring);
  let rx = 0, ry = 0, tx = 0, ty = 0, started = false;
  document.addEventListener("mousemove", (e) => {
    tx = e.clientX; ty = e.clientY;
    if (!started) { rx = tx; ry = ty; started = true; ring.style.opacity = "1"; }
  });
  (function loop() {
    rx += (tx - rx) * 0.2; ry += (ty - ry) * 0.2;
    ring.style.transform = `translate(${rx}px, ${ry}px) translate(-50%, -50%)`;
    requestAnimationFrame(loop);
  })();
  document.querySelectorAll('a, button, summary, .card, .showreel, .project').forEach((el) => {
    el.addEventListener("mouseenter", () => ring.classList.add("is-hover"));
    el.addEventListener("mouseleave", () => ring.classList.remove("is-hover"));
  });
})();

// ---- dark / light theme toggle (persisted, respects system preference) ----
(function () {
  const KEY = "gs-theme";
  const root = document.documentElement;
  const store = {
    get() { try { return localStorage.getItem(KEY); } catch (e) { return null; } },
    set(v) { try { localStorage.setItem(KEY, v); } catch (e) {} },
  };
  const saved = store.get();
  const sysDark = window.matchMedia("(prefers-color-scheme: dark)").matches;
  root.setAttribute("data-theme", saved || (sysDark ? "dark" : "light"));

  const lang = (root.getAttribute("lang") || "ru").slice(0, 2);
  const LBL = {
    ru: { dark: "Тёмная тема", light: "Светлая тема" },
    kk: { dark: "Қараңғы тема", light: "Ашық тема" },
    en: { dark: "Dark theme", light: "Light theme" },
  }[lang] || { dark: "Dark theme", light: "Light theme" };

  const MOON =
    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>';
  const SUN =
    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="4.2"/><path d="M12 2v2.5M12 19.5V22M2 12h2.5M19.5 12H22M4.9 4.9l1.8 1.8M17.3 17.3l1.8 1.8M19.1 4.9l-1.8 1.8M6.7 17.3l-1.8 1.8"/></svg>';

  const btn = document.createElement("button");
  btn.className = "theme-toggle";
  btn.type = "button";
  function sync() {
    const dark = root.getAttribute("data-theme") === "dark";
    btn.innerHTML = dark ? SUN : MOON;
    btn.setAttribute("aria-label", dark ? LBL.light : LBL.dark);
    btn.setAttribute("aria-pressed", String(dark));
  }
  btn.addEventListener("click", () => {
    const next = root.getAttribute("data-theme") === "dark" ? "light" : "dark";
    root.setAttribute("data-theme", next);
    store.set(next);
    sync();
  });
  sync();
  const langSwitch = document.querySelector(".nav-links .lang");
  if (langSwitch && langSwitch.parentNode) {
    langSwitch.parentNode.insertBefore(btn, langSwitch);
  }
})();

// ---- GSAP ScrollTrigger parallax layer (loaded from CDN on demand) ----
(function () {
  if (reducedMotion) return;
  const load = (src) =>
    new Promise((res, rej) => {
      const s = document.createElement("script");
      s.src = src;
      s.onload = res;
      s.onerror = rej;
      document.head.appendChild(s);
    });
  load("https://unpkg.com/gsap@3.13.0/dist/gsap.min.js")
    .then(() => load("https://unpkg.com/gsap@3.13.0/dist/ScrollTrigger.min.js"))
    .then(() => {
      if (!window.gsap || !window.ScrollTrigger) return;
      gsap.registerPlugin(ScrollTrigger);

      const photo = document.querySelector(".hero__photo");
      if (photo) {
        gsap.to(photo, {
          yPercent: 14, ease: "none",
          scrollTrigger: { trigger: ".hero", start: "top top", end: "bottom top", scrub: true },
        });
      }
      gsap.utils.toArray(".project__image img").forEach((img) => {
        gsap.fromTo(img,
          { yPercent: -8, scale: 1.14 },
          { yPercent: 8, scale: 1.14, ease: "none",
            scrollTrigger: { trigger: img.closest(".project__image") || img, start: "top bottom", end: "bottom top", scrub: true } });
      });
      const band = document.querySelector(".stats-grid");
      if (band) {
        gsap.fromTo(band, { y: 26 }, { y: -26, ease: "none",
          scrollTrigger: { trigger: band, start: "top bottom", end: "bottom top", scrub: true } });
      }
    })
    .catch(() => {}); // fail silently -> static layout, reveals still work
})();

// ---- 2GIS / map card, injected on the contacts page ----
(function () {
  const grid = document.querySelector(".contact-grid");
  if (!grid) return;
  const contactSection = grid.closest("section");
  if (!contactSection) return;

  const lang = (document.documentElement.getAttribute("lang") || "ru").slice(0, 2);
  const T = {
    ru: { eyebrow: "На карте", h2: "Где нас найти", addr: "г. Астана, Казахстан", hours: "Пн–Сб, 9:00–18:00", cta: "Открыть в 2ГИС" },
    kk: { eyebrow: "Картада", h2: "Бізді қайдан табуға болады", addr: "Астана қ., Қазақстан", hours: "Дс–Сб, 9:00–18:00", cta: "2ГИС-те ашу" },
    en: { eyebrow: "On the map", h2: "Where to find us", addr: "Astana, Kazakhstan", hours: "Mon–Sat, 9:00–18:00", cta: "Open in 2GIS" },
  }[lang] || null;
  const t = T || { eyebrow: "На карте", h2: "Где нас найти", addr: "г. Астана, Казахстан", hours: "Пн–Сб, 9:00–18:00", cta: "Открыть в 2ГИС" };

  const G2 = "https://go.2gis.com/9DdQG";
  const OSM =
    "https://www.openstreetmap.org/export/embed.html?bbox=71.3858%2C51.1609%2C71.4158%2C51.1749&layer=mapnik&marker=51.167896%2C71.400766";
  const PIN = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 21s7-6 7-11a7 7 0 1 0-14 0c0 5 7 11 7 11z"/><circle cx="12" cy="10" r="2.5"/></svg>';
  const CLOCK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>';
  const CROSS = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="8"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3"/></svg>';

  const sec = document.createElement("section");
  sec.className = "section section--alt";
  sec.innerHTML =
    '<div class="container">' +
    '<div class="section-head reveal"><p class="eyebrow">' + t.eyebrow + '</p><h2>' + t.h2 + '</h2></div>' +
    '<div class="mapcard reveal">' +
      '<div class="mapcard__panel">' +
        '<div class="mapcard__pin">' + PIN + '</div>' +
        '<div class="mapcard__rows">' +
          '<div class="mapcard__row"><span>' + PIN + '</span><b>' + t.addr + '</b></div>' +
          '<div class="mapcard__row"><span>' + CLOCK + '</span><span class="mapcard__txt">' + t.hours + '</span></div>' +
          '<div class="mapcard__row mapcard__coords"><span>' + CROSS + '</span><span class="mapcard__txt">51.1679, 71.4008</span></div>' +
        '</div>' +
        '<a class="btn btn--primary mapcard__cta" href="' + G2 + '" target="_blank" rel="noopener">' + t.cta + ' →</a>' +
      '</div>' +
      '<div class="mapcard__frame">' +
        '<iframe title="GreyStone — ' + t.h2 + '" src="' + OSM + '" loading="lazy" referrerpolicy="no-referrer-when-downgrade" sandbox="allow-scripts allow-same-origin allow-popups allow-popups-to-escape-sandbox"></iframe>' +
      '</div>' +
    '</div>' +
    '</div>';

  contactSection.parentNode.insertBefore(sec, contactSection.nextSibling);
  sec.querySelectorAll(".reveal").forEach((el) => observer.observe(el));
})();

// ---- quiz options: proximity scale (dock-style) ----
(function () {
  if (reducedMotion || !finePointer) return;
  const quiz = document.querySelector(".quiz");
  if (!quiz) return;
  let rows = []; // [{ el, cy }] — cached centers, recomputed off the mousemove path
  const measure = () => {
    rows = Array.from(quiz.querySelectorAll(".quiz__opt")).map((el) => {
      const r = el.getBoundingClientRect();
      return { el, cy: r.top + r.height / 2 };
    });
  };
  measure();
  const remeasure = () => requestAnimationFrame(measure);
  const body = quiz.querySelector(".quiz__body");
  if (body) new MutationObserver(remeasure).observe(body, { childList: true, subtree: true });
  quiz.addEventListener("mouseenter", measure);
  window.addEventListener("scroll", () => { if (quiz.matches(":hover")) measure(); }, { passive: true });
  window.addEventListener("resize", remeasure);

  const MAX_DIST = 170; // px; closer than this starts to scale
  const MAX_SCALE = 0.04; // peak growth (1.04)
  quiz.addEventListener("mousemove", (e) => {
    for (const { el, cy } of rows) {
      const t = Math.max(0, 1 - Math.abs(e.clientY - cy) / MAX_DIST);
      el.style.setProperty("--prox", (1 + t * t * MAX_SCALE).toFixed(3));
    }
  });
  quiz.addEventListener("mouseleave", () => {
    rows.forEach(({ el }) => el.style.setProperty("--prox", "1"));
  });
})();

// ============ QUIZ CALCULATOR ============
(function () {
  const root = document.querySelector(".quiz");
  if (!root) return;
  const quiz = JSON.parse(root.dataset.quiz);
  const L = JSON.parse(root.dataset.labels);
  const wa = root.dataset.wa;
  const body = root.querySelector(".quiz__body");
  const bar = root.querySelector(".quiz__progress i");
  const answers = new Array(quiz.length).fill(null);
  let step = 0;
  const total = quiz.length + 1; // +final

  function setBar() {
    bar.style.width = ((step) / total) * 100 + "%";
  }

  function renderQuestion() {
    const item = quiz[step];
    const opts = item.a
      .map(
        (o) =>
          `<button type="button" class="quiz__opt${
            answers[step] === o ? " sel" : ""
          }" data-val="${o.replace(/"/g, "&quot;")}">${o}</button>`
      )
      .join("");
    body.innerHTML = `
      <div class="quiz__step-label">${L.step} ${step + 1} ${L.of} ${total}</div>
      <div class="quiz__q">${item.q}</div>
      <div class="quiz__opts">${opts}</div>
      <div class="quiz__nav">
        <button type="button" class="quiz__back"${step === 0 ? " hidden" : ""}>← ${L.back}</button>
      </div>`;
    setBar();
    body.querySelectorAll(".quiz__opt").forEach((btn) =>
      btn.addEventListener("click", () => {
        answers[step] = btn.dataset.val;
        step++;
        step < quiz.length ? renderQuestion() : renderFinal();
      })
    );
    const back = body.querySelector(".quiz__back");
    if (back) back.addEventListener("click", () => { step--; renderQuestion(); });
  }

  function renderFinal() {
    setBar();
    body.innerHTML = `
      <div class="quiz__step-label">${L.step} ${total} ${L.of} ${total}</div>
      <div class="quiz__q">${L.finalH}</div>
      <div class="quiz__fields">
        <label>${L.name}<input type="text" id="qz-name" required></label>
        <label>${L.phone}<input type="text" id="qz-phone" required></label>
      </div>
      <div class="quiz__nav">
        <button type="button" class="quiz__back">← ${L.back}</button>
        <button type="button" class="btn btn--primary" id="qz-send">${L.submit}</button>
      </div>
      <p class="quiz__note">${L.note}</p>`;
    bar.style.width = "100%";
    body.querySelector(".quiz__back").addEventListener("click", () => { step--; renderQuestion(); });
    body.querySelector("#qz-send").addEventListener("click", () => {
      const name = (document.getElementById("qz-name").value || "").trim();
      const phone = (document.getElementById("qz-phone").value || "").trim();
      const lines = quiz.map((q, i) => `${q.q} ${answers[i] || "—"}`).join("\n");
      const text = `${L.finalH}\n${name} / ${phone}\n\n${lines}`;
      window.open("https://wa.me/" + wa + "?text=" + encodeURIComponent(text), "_blank", "noopener");
      body.innerHTML = `
        <div class="quiz__done">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><path d="M8 12l3 3 5-6"/></svg>
          <p>${L.done}</p>
        </div>`;
      bar.style.width = "100%";
    });
  }

  renderQuestion();
})();
