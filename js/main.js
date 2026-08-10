/* ============================================================
   UniAid Coaching Center — Sunamganj Branch
   Main JavaScript v1.0
   ============================================================ */
(function () {
  "use strict";

  /* ---------- Sticky header shadow ---------- */
  const header = document.getElementById("siteHeader");
  const onScrollHeader = () => {
    if (!header) return;
    header.classList.toggle("scrolled", window.scrollY > 10);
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
    document.querySelector(".nav-backdrop")?.remove();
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
        document.querySelector(".nav-backdrop")?.remove();
      }
    });
    /* Close nav when a link inside is clicked */
    mainNav.querySelectorAll("a").forEach(function (link) {
      link.addEventListener("click", closeNav);
    });
  }

  /* ---------- Footer year ---------- */
  const yearEl = document.getElementById("year");
  if (yearEl) yearEl.textContent = new Date().getFullYear();

  /* ---------- Reveal on scroll ---------- */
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

  /* ---------- Back to top ---------- */
  const toTop = document.getElementById("toTop");
  if (toTop) {
    window.addEventListener(
      "scroll",
      function () {
        toTop.classList.toggle("show", window.scrollY > 500);
      },
      { passive: true }
    );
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

  /* ---------- Admission form → WhatsApp ---------- */
  const admissionForm = document.getElementById("admissionForm");
  const waNumber = admissionForm ? admissionForm.getAttribute("data-wa") : "";

  if (admissionForm && waNumber) {
    admissionForm.addEventListener("submit", function (e) {
      e.preventDefault();

      const name = (document.getElementById("fName")?.value || "").trim();
      const phone = (document.getElementById("fPhone")?.value || "").trim();
      const course = (document.getElementById("fCourse")?.value || "").trim();
      const cls = (document.getElementById("fClass")?.value || "").trim();
      const msg = (document.getElementById("fMsg")?.value || "").trim();

      if (!name || !phone) {
        alert("অনুগ্রহ করে নাম ও মোবাইল নম্বরটি দিন।");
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

  /* ---------- Hours: highlight today ---------- */
  const todayRow = document.getElementById("todayRow");
  if (todayRow) {
    const dayNames = ["sunday", "monday", "tuesday", "wednesday", "thursday", "friday", "saturday"];
    const now = new Date();
    const key = dayNames[now.getDay()];
    const row = document.querySelector("[data-day='" + key + "']");
    if (row) {
      row.classList.add("hours-today");
      row.firstElementChild.insertAdjacentHTML(
        "afterbegin",
        ' <span style="font-size:11px;background:var(--accent);color:#142a66;padding:1px 8px;border-radius:999px;font-weight:800;margin-left:6px;">আজ</span>'
      );
    }
  }
})();
