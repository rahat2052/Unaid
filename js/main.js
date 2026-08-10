/* ============================================================
   UniAid Coaching Center — Sunamganj Branch
   Main JavaScript v2.0
   ============================================================ */
(function () {
  "use strict";

  /* ---------- Reveal on scroll (runs FIRST so content never stays hidden) ---------- */
  const revealEls = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window) {
    const io = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            entry.target.classList.add("in");
            io.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.12 }
    );
    revealEls.forEach(function (el) { io.observe(el); });
  } else {
    revealEls.forEach(function (el) { el.classList.add("in"); });
  }
  /* Safety net: even if observer/JS hiccups, never leave content invisible */
  setTimeout(function () {
    document.querySelectorAll(".reveal:not(.in)").forEach(function (el) {
      el.classList.add("in");
    });
  }, 2200);

  /* ---------- Preloader ---------- */
  const preloader = document.getElementById("preloader");
  if (preloader) {
    window.addEventListener("load", function () {
      setTimeout(function () { preloader.classList.add("hide"); }, 350);
    });
    /* safety fallback */
    setTimeout(function () { preloader.classList.add("hide"); }, 3500);
  }

  /* ---------- Sticky header shadow ---------- */
  const header = document.getElementById("siteHeader");
  const onScrollHeader = function () {
    if (header) header.classList.toggle("scrolled", window.scrollY > 10);
  };
  window.addEventListener("scroll", onScrollHeader, { passive: true });
  onScrollHeader();

  /* ---------- Mobile navigation ---------- */
  const navToggle = document.getElementById("navToggle");
  const mainNav = document.getElementById("mainNav");

  function closeNav() {
    if (!mainNav || !navToggle) return;
    mainNav.classList.remove("open");
    navToggle.classList.remove("open");
    navToggle.setAttribute("aria-expanded", "false");
    const bd = document.querySelector(".nav-backdrop");
    if (bd) bd.remove();
    document.body.style.overflow = "";
  }

  if (navToggle && mainNav) {
    navToggle.addEventListener("click", function () {
      const isOpen = mainNav.classList.toggle("open");
      navToggle.classList.toggle("open", isOpen);
      navToggle.setAttribute("aria-expanded", String(isOpen));
      document.body.style.overflow = isOpen ? "hidden" : "";
      if (isOpen) {
        const backdrop = document.createElement("div");
        backdrop.className = "nav-backdrop show";
        backdrop.addEventListener("click", closeNav);
        document.body.appendChild(backdrop);
      } else {
        const bd = document.querySelector(".nav-backdrop");
        if (bd) bd.remove();
      }
    });
    mainNav.querySelectorAll("a").forEach(function (link) {
      link.addEventListener("click", closeNav);
    });

    /* Close drawer if resized to desktop */
    window.addEventListener("resize", function () {
      if (window.innerWidth > 920) closeNav();
    });
  }

  /* ---------- Footer year ---------- */
  const yearEl = document.getElementById("year");
  if (yearEl) yearEl.textContent = new Date().getFullYear();

  /* ---------- Live Open/Closed status (Asia/Dhaka) ---------- */
  function getDhakaNow() {
    const parts = new Intl.DateTimeFormat("en-GB", {
      timeZone: "Asia/Dhaka",
      weekday: "short",
      hour: "2-digit",
      minute: "2-digit",
      hour12: false
    }).formatToParts(new Date());
    const map = {};
    parts.forEach(function (p) { map[p.type] = p.value; });
    return { day: map.weekday, hours: parseInt(map.hour, 10), mins: parseInt(map.minute, 10) };
  }

  function isOpenNow() {
    const t = getDhakaNow();
    /* some engines report "24" at midnight — normalize */
    const hours = t.hours === 24 ? 0 : t.hours;
    const minutes = hours * 60 + t.mins;
    if (t.day === "Fri") return minutes >= 11 * 60 && minutes < 17 * 60;
    return minutes >= 9 * 60 && minutes < 19 * 60;
  }

  const openBadge = document.getElementById("openBadge");
  if (openBadge) {
    const open = isOpenNow();
    openBadge.classList.toggle("closed", !open);
    openBadge.innerHTML =
      '<span class="dot"></span>' +
      (open ? "এখন খোলা" : "এখন বন্ধ — খোলা সকাল ৯টায়");
  }

  /* ---------- Today row highlight (hours table) ---------- */
  const dayKeys = ["sunday", "monday", "tuesday", "wednesday", "thursday", "friday", "saturday"];
  const nowDay = new Intl.DateTimeFormat("en-US", { timeZone: "Asia/Dhaka", weekday: "short" }).format(new Date()).toLowerCase();
  const dayMap = { sun: "sunday", mon: "monday", tue: "tuesday", wed: "wednesday", thu: "thursday", fri: "friday", sat: "saturday" };
  const rowKey = dayMap[nowDay] || dayKeys[new Date().getDay()];
  document.querySelectorAll("[data-day='" + rowKey + "']").forEach(function (row) {
    row.classList.add("hours-today");
    const firstTd = row.querySelector("td");
    if (firstTd) {
      firstTd.insertAdjacentHTML(
        "afterbegin",
        ' <span style="font-size:11px;background:var(--accent);color:#142a66;padding:1px 8px;border-radius:999px;font-weight:800;margin-left:6px;">আজ</span>'
      );
    }
  });

  /* ---------- Reveal on scroll (duplicate removed — runs at top) ---------- */

  /* ---------- Counter animation ---------- */
  function animateCounter(el) {
    const target = parseInt(el.getAttribute("data-count"), 10) || 0;
    const dur = 1400;
    const start = performance.now();
    function tick(now) {
      const p = Math.min((now - start) / dur, 1);
      const eased = 1 - Math.pow(1 - p, 3);
      el.textContent = Math.round(target * eased);
      if (p < 1) requestAnimationFrame(tick);
    }
    requestAnimationFrame(tick);
  }
  const counters = document.querySelectorAll("[data-count]");
  if ("IntersectionObserver" in window && counters.length) {
    const cio = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            animateCounter(entry.target);
            cio.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.5 }
    );
    counters.forEach(function (c) { cio.observe(c); });
  } else {
    counters.forEach(function (c) { c.textContent = c.getAttribute("data-count"); });
  }

  /* ---------- Testimonials slider ---------- */
  const track = document.getElementById("testiTrack");
  if (track) {
    const slides = track.children.length;
    let idx = 0;
    const dotsWrap = document.getElementById("testiDots");
    const dots = dotsWrap ? dotsWrap.querySelectorAll(".testi-dot") : [];

    function goTo(i) {
      idx = (i + slides) % slides;
      track.style.transform = "translateX(-" + idx * 100 + "%)";
      dots.forEach(function (d, di) { d.classList.toggle("active", di === idx); });
    }

    const prevBtn = document.getElementById("testiPrev");
    const nextBtn = document.getElementById("testiNext");
    if (prevBtn) prevBtn.addEventListener("click", function () { goTo(idx - 1); });
    if (nextBtn) nextBtn.addEventListener("click", function () { goTo(idx + 1); });
    dots.forEach(function (d, di) {
      d.addEventListener("click", function () { goTo(di); });
    });

    /* Touch swipe support */
    let touchStartX = null;
    track.addEventListener("touchstart", function (e) {
      touchStartX = e.changedTouches[0].clientX;
    }, { passive: true });
    track.addEventListener("touchend", function (e) {
      if (touchStartX === null) return;
      const dx = e.changedTouches[0].clientX - touchStartX;
      if (Math.abs(dx) > 45) goTo(dx < 0 ? idx + 1 : idx - 1);
      touchStartX = null;
    }, { passive: true });

    let timer = setInterval(function () { goTo(idx + 1); }, 5500);
    const slider = document.getElementById("testiSlider");
    if (slider) {
      slider.addEventListener("mouseenter", function () { clearInterval(timer); });
      slider.addEventListener("mouseleave", function () {
        timer = setInterval(function () { goTo(idx + 1); }, 5500);
      });
      slider.addEventListener("touchstart", function () { clearInterval(timer); }, { passive: true });
      slider.addEventListener("touchend", function () {
        timer = setInterval(function () { goTo(idx + 1); }, 5500);
      }, { passive: true });
    }
  }

  /* ---------- Back to top ---------- */
  const toTop = document.getElementById("toTop");
  if (toTop) {
    window.addEventListener("scroll", function () {
      toTop.classList.toggle("show", window.scrollY > 500);
    }, { passive: true });
    toTop.addEventListener("click", function () {
      window.scrollTo({ top: 0, behavior: "smooth" });
    });
  }

  /* ---------- Lightbox (gallery) ---------- */
  const lightbox = document.getElementById("lightbox");
  const lbImg = document.getElementById("lightboxImg");
  const lbCap = document.getElementById("lightboxCap");

  function openLightbox(src, cap) {
    if (!lightbox || !lbImg) return;
    lbImg.src = src;
    if (lbCap) lbCap.textContent = cap || "";
    lightbox.classList.add("open");
    document.body.style.overflow = "hidden";
  }
  function closeLightbox() {
    if (!lightbox) return;
    lightbox.classList.remove("open");
    document.body.style.overflow = "";
  }

  document.querySelectorAll("[data-lightbox]").forEach(function (item) {
    item.addEventListener("click", function () {
      const img = item.querySelector("img");
      const cap = item.querySelector(".gallery-cap");
      if (img) openLightbox(img.getAttribute("src"), cap ? cap.textContent : "");
    });
  });

  const lbClose = document.getElementById("lightboxClose");
  if (lbClose) lbClose.addEventListener("click", closeLightbox);
  if (lightbox) {
    lightbox.addEventListener("click", function (e) {
      if (e.target === lightbox) closeLightbox();
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape") closeLightbox();
    });
  }

  /* ---------- WhatsApp quick-chat popup ---------- */
  const waFab = document.getElementById("waFab");
  const waPop = document.getElementById("waPop");
  const waPopClose = document.getElementById("waPopClose");
  if (waFab && waPop) {
    waFab.addEventListener("click", function (e) {
      e.preventDefault();
      waPop.classList.toggle("open");
    });
    if (waPopClose) {
      waPopClose.addEventListener("click", function () {
        waPop.classList.remove("open");
      });
    }
    document.addEventListener("click", function (e) {
      if (!waPop.contains(e.target) && !waFab.contains(e.target)) {
        waPop.classList.remove("open");
      }
    });
  }

  /* ---------- Admission form → WhatsApp ---------- */
  const admissionForm = document.getElementById("admissionForm");
  const waNumber = admissionForm ? admissionForm.getAttribute("data-wa") : "";

  if (admissionForm && waNumber) {
    admissionForm.addEventListener("submit", function (e) {
      e.preventDefault();

      const name = (document.getElementById("fName")?.value || "").trim();
      const rawPhone = (document.getElementById("fPhone")?.value || "").trim();
      const course = (document.getElementById("fCourse")?.value || "").trim();
      const cls = (document.getElementById("fClass")?.value || "").trim();
      const msg = (document.getElementById("fMsg")?.value || "").trim();

      if (!name || !rawPhone) {
        alert("অনুগ্রহ করে নাম ও মোবাইল নম্বরটি দিন।");
        return;
      }
      /* normalize: +88018... -> 018..., strip spaces/dashes */
      let phone = rawPhone.replace(/[\s\-()]/g, "");
      if (phone.startsWith("+880")) phone = "0" + phone.slice(4);
      else if (phone.startsWith("880")) phone = "0" + phone.slice(3);
      if (!/^01[0-9]{9}$/.test(phone)) {
        alert("সঠিক ১১ ডিজিটের মোবাইল নম্বর দিন (যেমন: 01823079174)।");
        return;
      }

      const lines = [
        "🟦 *UniAid Coaching Center — Sunamganj Branch*",
        "━━━━━━━━━━━━━━━━━━",
        "👤 নাম: " + name,
        "📞 মোবাইল: " + phone,
        "📚 কোর্স: " + (course || "উল্লেখ নেই"),
        "🏫 বর্তমান শ্রেণি/বিষয়: " + (cls || "উল্লেখ নেই"),
      ];
      if (msg) lines.push("💬 বার্তা: " + msg);
      lines.push("━━━━━━━━━━━━━━━━━━");
      lines.push("অনলাইন ভর্তি ফরম থেকে পাঠানো হয়েছে");

      const waUrl =
        "https://wa.me/" +
        waNumber +
        "?text=" +
        encodeURIComponent(lines.join("\n"));

      window.open(waUrl, "_blank", "noopener");
    });
  }
})();
