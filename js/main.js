/* ============================================================
   UniAid Coaching Center — Sunamganj Branch
   main.js — Fresh v7 (single file: all features + Unaid AI)
   ============================================================ */
(function () {
  "use strict";

  /* ---------- 1. Reveal on scroll (FIRST — content never stays hidden) ---------- */
  var revealEls = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add("in");
          io.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12 });
    revealEls.forEach(function (el) { io.observe(el); });
  } else {
    revealEls.forEach(function (el) { el.classList.add("in"); });
  }
  /* Safety net: force-show everything after 2s no matter what */
  setTimeout(function () {
    document.querySelectorAll(".reveal:not(.in)").forEach(function (el) {
      el.classList.add("in");
    });
  }, 2000);

  /* ---------- 2. Sticky header shadow ---------- */
  var header = document.getElementById("siteHeader");
  function onScrollHeader() {
    if (header) header.classList.toggle("scrolled", window.scrollY > 10);
  }
  window.addEventListener("scroll", onScrollHeader, { passive: true });
  onScrollHeader();

  /* ---------- 3. Mobile navigation ---------- */
  var navToggle = document.getElementById("navToggle");
  var mainNav = document.getElementById("mainNav");

  /* Safety: never start with the drawer open */
  if (mainNav) mainNav.classList.remove("open");
  if (navToggle) navToggle.classList.remove("open");

  function closeNav() {
    if (!mainNav || !navToggle) return;
    mainNav.classList.remove("open");
    navToggle.classList.remove("open");
    navToggle.setAttribute("aria-expanded", "false");
    var bd = document.querySelector(".nav-backdrop");
    if (bd) bd.remove();
    document.body.style.overflow = "";
  }

  if (navToggle && mainNav) {
    navToggle.addEventListener("click", function () {
      var isOpen = mainNav.classList.toggle("open");
      navToggle.classList.toggle("open", isOpen);
      navToggle.setAttribute("aria-expanded", String(isOpen));
      document.body.style.overflow = isOpen ? "hidden" : "";
      if (isOpen) {
        var backdrop = document.createElement("div");
        backdrop.className = "nav-backdrop show";
        backdrop.addEventListener("click", closeNav);
        document.body.appendChild(backdrop);
      } else {
        var bd = document.querySelector(".nav-backdrop");
        if (bd) bd.remove();
      }
    });
    mainNav.querySelectorAll("a").forEach(function (link) {
      link.addEventListener("click", closeNav);
    });
    window.addEventListener("resize", function () {
      if (window.innerWidth > 920) closeNav();
    });
  }

  /* ---------- 4. Footer year ---------- */
  var yearEl = document.getElementById("year");
  if (yearEl) yearEl.textContent = new Date().getFullYear();

  /* ---------- 5. Live open/closed status (Asia/Dhaka) ---------- */
  function dhakaNow() {
    try {
      var parts = new Intl.DateTimeFormat("en-GB", {
        timeZone: "Asia/Dhaka",
        weekday: "short",
        hour: "2-digit",
        minute: "2-digit",
        hour12: false
      }).formatToParts(new Date());
      var map = {};
      parts.forEach(function (p) { map[p.type] = p.value; });
      return { day: map.weekday, h: parseInt(map.hour, 10), m: parseInt(map.minute, 10) };
    } catch (e) {
      var d = new Date();
      var days = ["sun", "mon", "tue", "wed", "thu", "fri", "sat"];
      return { day: days[d.getDay()], h: d.getHours(), m: d.getMinutes() };
    }
  }
  function isOpenNow() {
    var t = dhakaNow();
    var hours = t.h === 24 ? 0 : t.h;
    var mins = hours * 60 + t.m;
    if (t.day === "fri") return mins >= 660 && mins < 1020;   /* 11:00–17:00 */
    return mins >= 540 && mins < 1140;                        /* 09:00–19:00 */
  }
  var openBadge = document.getElementById("openBadge");
  if (openBadge) {
    var open = isOpenNow();
    openBadge.classList.toggle("closed", !open);
    openBadge.innerHTML = '<span class="dot"></span>' + (open ? "এখন খোলা" : "এখন বন্ধ — সকাল ৯টায় খুলবে");
  }

  /* ---------- 6. Today row highlight in hours tables ---------- */
  var dayMap = { sun: "sunday", mon: "monday", tue: "tuesday", wed: "wednesday", thu: "thursday", fri: "friday", sat: "saturday" };
  var todayKey = dayMap[dhakaNow().day] || "sunday";
  document.querySelectorAll("[data-day='" + todayKey + "']").forEach(function (row) {
    row.classList.add("hours-today");
    var td = row.querySelector("td");
    if (td) {
      td.insertAdjacentHTML("afterbegin",
        ' <span style="font-size:11px;background:var(--accent);color:#142a66;padding:1px 8px;border-radius:999px;font-weight:800;margin-left:6px;">আজ</span>');
    }
  });

  /* ---------- 7. Animated counters ---------- */
  function animateCounter(el) {
    var target = parseInt(el.getAttribute("data-count"), 10) || 0;
    var dur = 1400;
    var start = performance.now();
    function tick(now) {
      var p = Math.min((now - start) / dur, 1);
      el.textContent = Math.round(target * (1 - Math.pow(1 - p, 3)));
      if (p < 1) requestAnimationFrame(tick);
    }
    requestAnimationFrame(tick);
  }
  var counters = document.querySelectorAll("[data-count]");
  if ("IntersectionObserver" in window && counters.length) {
    var cio = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          animateCounter(entry.target);
          cio.unobserve(entry.target);
        }
      });
    }, { threshold: 0.5 });
    counters.forEach(function (c) { cio.observe(c); });
  } else {
    counters.forEach(function (c) { c.textContent = c.getAttribute("data-count"); });
  }

  /* ---------- 8. Testimonial slider ---------- */
  var track = document.getElementById("testiTrack");
  if (track) {
    var slides = track.children.length;
    var idx = 0;
    var dotsWrap = document.getElementById("testiDots");
    var dots = dotsWrap ? dotsWrap.querySelectorAll(".testi-dot") : [];
    var timer = null;

    function goTo(i) {
      idx = (i + slides) % slides;
      track.style.transform = "translateX(-" + idx * 100 + "%)";
      dots.forEach(function (d, di) { d.classList.toggle("active", di === idx); });
    }
    function auto() {
      if (timer) clearInterval(timer);
      timer = setInterval(function () { goTo(idx + 1); }, 5500);
    }

    var prevBtn = document.getElementById("testiPrev");
    var nextBtn = document.getElementById("testiNext");
    if (prevBtn) prevBtn.addEventListener("click", function () { goTo(idx - 1); auto(); });
    if (nextBtn) nextBtn.addEventListener("click", function () { goTo(idx + 1); auto(); });
    dots.forEach(function (d, di) {
      d.addEventListener("click", function () { goTo(di); auto(); });
    });

    /* touch swipe */
    var startX = null;
    track.addEventListener("touchstart", function (e) { startX = e.changedTouches[0].clientX; }, { passive: true });
    track.addEventListener("touchend", function (e) {
      if (startX === null) return;
      var dx = e.changedTouches[0].clientX - startX;
      if (Math.abs(dx) > 45) { goTo(dx < 0 ? idx + 1 : idx - 1); auto(); }
      startX = null;
    }, { passive: true });

    var slider = document.getElementById("testiSlider");
    if (slider) {
      slider.addEventListener("mouseenter", function () { if (timer) clearInterval(timer); });
      slider.addEventListener("mouseleave", auto);
    }
    auto();
  }

  /* ---------- 9. Back to top ---------- */
  var toTop = document.getElementById("toTop");
  if (toTop) {
    window.addEventListener("scroll", function () {
      toTop.classList.toggle("show", window.scrollY > 500);
    }, { passive: true });
    toTop.addEventListener("click", function () {
      window.scrollTo({ top: 0, behavior: "smooth" });
    });
  }

  /* ---------- 10. Lightbox ---------- */
  var lightbox = document.getElementById("lightbox");
  var lbImg = document.getElementById("lightboxImg");
  var lbCap = document.getElementById("lightboxCap");

  function openLb(src, cap) {
    if (!lightbox || !lbImg) return;
    lbImg.src = src;
    if (lbCap) lbCap.textContent = cap || "";
    lightbox.classList.add("open");
    document.body.style.overflow = "hidden";
  }
  function closeLb() {
    if (!lightbox) return;
    lightbox.classList.remove("open");
    document.body.style.overflow = "";
  }
  document.querySelectorAll("[data-lightbox]").forEach(function (item) {
    item.addEventListener("click", function () {
      var img = item.querySelector("img");
      var cap = item.querySelector(".gallery-cap");
      if (img) openLb(img.getAttribute("src"), cap ? cap.textContent : "");
    });
  });
  var lbClose = document.getElementById("lightboxClose");
  if (lbClose) lbClose.addEventListener("click", closeLb);
  if (lightbox) {
    lightbox.addEventListener("click", function (e) { if (e.target === lightbox) closeLb(); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape") closeLb(); });
  }

  /* ---------- 11. WhatsApp popup ---------- */
  var waFab = document.getElementById("waFab");
  var waPop = document.getElementById("waPop");
  var waPopClose = document.getElementById("waPopClose");
  var aiW = document.getElementById("aiWidget");
  var aiF = document.getElementById("aiFab");

  if (waFab && waPop) {
    waFab.addEventListener("click", function (e) {
      e.preventDefault();
      /* close AI chat if open (they would overlap) */
      if (aiW) aiW.classList.remove("open");
      if (aiF) aiF.setAttribute("aria-expanded", "false");
      waPop.classList.toggle("open");
    });
    if (waPopClose) waPopClose.addEventListener("click", function () { waPop.classList.remove("open"); });
    document.addEventListener("click", function (e) {
      if (!waPop.contains(e.target) && !waFab.contains(e.target)) waPop.classList.remove("open");
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape") waPop.classList.remove("open");
    });
  }

  /* ---------- 12. Admission form → WhatsApp ---------- */
  var admissionForm = document.getElementById("admissionForm");
  var waNumber = admissionForm ? admissionForm.getAttribute("data-wa") : "";

  if (admissionForm && waNumber) {
    admissionForm.addEventListener("submit", function (e) {
      e.preventDefault();
      var name = (document.getElementById("fName") || {}).value || "";
      var rawPhone = (document.getElementById("fPhone") || {}).value || "";
      var course = (document.getElementById("fCourse") || {}).value || "";
      var cls = (document.getElementById("fClass") || {}).value || "";
      var msg = (document.getElementById("fMsg") || {}).value || "";

      name = name.trim();
      rawPhone = rawPhone.trim();

      if (!name || !rawPhone) {
        alert("অনুগ্রহ করে নাম ও মোবাইল নম্বরটি দিন।");
        return;
      }
      /* normalize: +88018... -> 018..., strip spaces/dashes */
      var phone = rawPhone.replace(/[\s\-()]/g, "");
      if (phone.indexOf("+880") === 0) phone = "0" + phone.slice(4);
      else if (phone.indexOf("880") === 0) phone = "0" + phone.slice(3);
      if (!/^01[0-9]{9}$/.test(phone)) {
        alert("সঠিক ১১ ডিজিটের মোবাইল নম্বর দিন (যেমন: 01823079174)।");
        return;
      }

      var lines = [
        "🟦 *UniAid Coaching Center — Sunamganj Branch*",
        "━━━━━━━━━━━━━━━━━━",
        "👤 নাম: " + name,
        "📞 মোবাইল: " + phone,
        "📚 কোর্স: " + (course || "উল্লেখ নেই"),
        "🏫 বর্তমান শ্রেণি/বিষয়: " + (cls || "উল্লেখ নেই")
      ];
      if (msg) lines.push("💬 বার্তা: " + msg);
      lines.push("━━━━━━━━━━━━━━━━━━");
      lines.push("অনলাইন ভর্তি ফরম থেকে পাঠানো হয়েছে");
      window.open("https://wa.me/" + waNumber + "?text=" + encodeURIComponent(lines.join("\n")), "_blank", "noopener");
    });
  }

  /* ============================================================
     Unaid AI assistant
     ============================================================ */
  var FAB = document.getElementById("aiFab");
  var WIDGET = document.getElementById("aiWidget");
  var CLOSE = document.getElementById("aiClose");
  var MSGS = document.getElementById("aiMsgs");
  var INPUT = document.getElementById("aiInput");
  var SEND = document.getElementById("aiSend");
  var CHIPS = document.getElementById("aiChips");
  if (FAB && WIDGET) {
    var greeted = false;
    var PHONE_DISPLAY = "01823-079174";
    var PHONE_LINK = "tel:+8801823079174";
    var WA_LINK = "https://wa.me/8801949466990";

    function linkify(text) {
      return text
        .replace(/\{call\}/g, '<a href="' + PHONE_LINK + '" style="color:var(--primary);font-weight:700;text-decoration:underline;">' + PHONE_DISPLAY + "</a>")
        .replace(/\{wa\}/g, '<a href="' + WA_LINK + '" target="_blank" rel="noopener" style="color:#128c7e;font-weight:700;text-decoration:underline;">WhatsApp</a>')
        .replace(/\n/g, "<br>");
    }

    var ANSWERS = [
      { keys: ["সালাম", "হাই", "হ্যালো", "hello", "hi", "শুভ", "কেমন আছ", "আদাব"],
        reply: "আসসালামু আলাইকুম! 👋 আমি **Unaid AI** — UniAid Coaching Center, সুনামগঞ্জ শাখার ভার্চুয়াল সহকারী।\n\nভর্তি, কোর্স, ফি, ক্লাসের সময়, ঠিকানা — যেকোনো বিষয়ে প্রশ্ন করুন!" },
      { keys: ["ভর্তি", "admission", "ফরম", "ফর্ম", "নাম লিখ"],
        reply: "🎓 **ভর্তি প্রক্রিয়া:**\n\n১️⃣ ফোন করুন: {call}\n২️⃣ অথবা WhatsApp-এ মেসেজ দিন: {wa}\n৩️⃣ কোর্স ও ফি জেনে নিন\n৪️⃣ ওয়েবসাইটের 'ভর্তি' পেজ থেকে অনলাইন ফরম পূরণ করুন — আমরা যোগাযোগ করব।" },
      { keys: ["ফি", "fee", "টাকা", "খরচ", "মূল্য", "দাম"],
        reply: "💰 **কোর্স ফি** কোর্সভেদে ভিন্ন হয় এবং সময়ে সময়ে পরিবর্তিত হতে পারে।\n\nসঠিক তথ্যের জন্য কল করুন: {call} অথবা {wa}" },
      { keys: ["কোর্স", "ইউনিট", "বিজ্ঞান", "মানবিক", "বাণিজ্য", "course", "পড়ানো হয়"],
        reply: "📚 **আমাদের কোর্সসমূহ:**\n\n• বিজ্ঞান ইউনিট (A)\n• মানবিক ইউনিট (B)\n• বাণিজ্য ইউনিট (C)\n• মেডিকেল ভর্তি প্রস্তুতি\n• ইঞ্জিনিয়ারিং ভর্তি প্রস্তুতি\n• GST ক্লাস্টার (সিলেট অঞ্চল)\n\nপ্রতিটি কোর্সে নিয়মিত ক্লাস, মডেল টেস্ট ও গোছানো নোট।" },
      { keys: ["মেডিকেল", "ডাক্তার", "mbbs", "বিডিএস", "ডেন্টাল"],
        reply: "🩺 **মেডিকেল ভর্তি প্রস্তুতি:** পদার্থ, রসায়ন ও জীববিজ্ঞানে নিবিড় ক্লাস, মেডিকেল স্ট্যান্ডার্ডের মডেল টেস্ট ও রিভিশন পরিকল্পনা।\n\nবিস্তারিত: {call}" },
      { keys: ["ইঞ্জিনিয়ারিং", "প্রকৌশল", "buet", "kuet", "cuet", "ruet", "engineering"],
        reply: "⚙️ **ইঞ্জিনিয়ারিং ভর্তি প্রস্তুতি:** গণিত ও পদার্থে কৌশলভিত্তিক ক্লাস, সমস্যা সমাধানের অনুশীলন ও মডেল টেস্ট।\n\nবিস্তারিত: {call}" },
      { keys: ["সময়", "সময়সূচি", "কখন", "খোলা", "বন্ধ", "time", "রুটিন"],
        reply: "🕘 **শাখা খোলার সময়:**\n\n• সোম–বৃহস্পতি ও শনি–রবি: সকাল ৯টা – রাত ৭টা\n• শুক্রবার: সকাল ১১টা – বিকাল ৫টা\n\nব্যাচভেদে ক্লাসের সময় আলাদা — জানতে: {call}" },
      { keys: ["ঠিকানা", "কোথায়", "লোকেশন", "address", "ম্যাপ", "map"],
        reply: "📍 **আমাদের ঠিকানা:**\n\nUniAid Coaching Center, Sunamganj Branch\nD.S. Road, Sunamganj 3000, Bangladesh\n\nম্যাপে দেখতে 'যোগাযোগ' পেজে যান।" },
      { keys: ["ক্লাস", "ব্যাচ", "শিক্ষক", "টিচার", "গাইড"],
        reply: "🏫 আমাদের ক্লাস **ছোট ব্যাচে** হয়, যাতে প্রতিটি শিক্ষার্থী ব্যক্তিগত মনোযোগ পায়। অভিজ্ঞ শিক্ষকরা বিষয়গুলো সহজভাবে বোঝান।\n\nব্যাচের সময়সূচি: {call}" },
      { keys: ["পরীক্ষা", "টেস্ট", "মডেল", "মূল্যায়ন"],
        reply: "📝 হ্যাঁ! **নিয়মিত মডেল টেস্ট ও ক্লাস পরীক্ষা** হয়। প্রতিটি পরীক্ষার ফলাফল নিয়ে ক্লাসে বিস্তারিত সমাধান ও আলোচনা করা হয়।" },
      { keys: ["ফলাফল", "সাফল্য", "রেজাল্ট", "চান্স"],
        reply: "🏆 আমাদের শিক্ষার্থীদের সাফল্যের তালিকা 'সাফল্য' পেজে শীঘ্রই প্রকাশ করা হবে। সঠিক প্রস্তুতি, নিয়মিত মডেল টেস্ট ও ভর্তি কাউন্সেলিং — এই তিনটিই সাফল্যের চাবিকাঠি।" },
      { keys: ["নম্বর", "কল", "ফোন", "যোগাযোগ", "contact", "সাহায্য", "কথা"],
        reply: "📞 **যোগাযোগের তথ্য:**\n\n• ফোন: {call}\n• অতিরিক্ত: 01949-466990, 01742-330733\n• WhatsApp: {wa}\n• ঠিকানা: D.S. Road, Sunamganj 3000\n\nআমরা সপ্তাহে ৭ দিনই আছি!" },
      { keys: ["ধন্যবাদ", "thanks", "thank", "ভালো", "চমৎকার", "দারুণ"],
        reply: "ধন্যবাদ! 😊 যেকোনো প্রয়োজনে আমরা আছি। ভর্তি নিয়ে আরও প্রশ্ন থাকলে জিজ্ঞাসা করুন — আপনার প্রস্তুতির জন্য শুভকামনা! 🎯" }
    ];

    function getAnswer(q) {
      var text = q.toLowerCase();
      for (var i = 0; i < ANSWERS.length; i++) {
        var item = ANSWERS[i];
        for (var k = 0; k < item.keys.length; k++) {
          if (text.indexOf(item.keys[k].toLowerCase()) !== -1) return item.reply;
        }
      }
      return "দুঃখিত, প্রশ্নটা আমি পুরোপুরি বুঝতে পারিনি। 😅\n\nআমি ভর্তি, কোর্স, ফি, সময়সূচি ও ঠিকানা সম্পর্কে জানি। বিস্তারিত: {call} অথবা {wa}";
    }

    function scrollBottom() { if (MSGS) MSGS.scrollTop = MSGS.scrollHeight; }

    function botTyping(cb) {
      if (!MSGS) return cb();
      var t = document.createElement("div");
      t.className = "ai-msg ai-bot ai-typing";
      t.innerHTML = "<span></span><span></span><span></span>";
      MSGS.appendChild(t);
      scrollBottom();
      setTimeout(function () { t.remove(); cb(); }, 600);
    }

    function addMsg(text, who) {
      if (!MSGS) return;
      var m = document.createElement("div");
      m.className = "ai-msg " + (who === "user" ? "ai-user" : "ai-bot");
      if (who === "user") {
        m.textContent = text;
      } else {
        var d = document.createElement("div");
        d.textContent = text;
        m.innerHTML = linkify(d.innerHTML.replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>"));
      }
      MSGS.appendChild(m);
      scrollBottom();
    }

    function send(text) {
      var q = (text || "").trim();
      if (!q) return;
      addMsg(q, "user");
      if (INPUT) INPUT.value = "";
      botTyping(function () { addMsg(getAnswer(q), "bot"); });
    }

    function openWidget() {
      /* close WA popup if open (they would overlap) */
      if (waPop) waPop.classList.remove("open");
      WIDGET.classList.add("open");
      FAB.setAttribute("aria-expanded", "true");
      if (!greeted) {
        greeted = true;
        botTyping(function () { addMsg(ANSWERS[0].reply, "bot"); });
      }
      if (INPUT) setTimeout(function () { INPUT.focus(); }, 250);
    }
    function closeWidget() {
      WIDGET.classList.remove("open");
      FAB.setAttribute("aria-expanded", "false");
    }

    FAB.addEventListener("click", function () {
      if (WIDGET.classList.contains("open")) closeWidget(); else openWidget();
    });
    if (CLOSE) CLOSE.addEventListener("click", closeWidget);
    if (SEND) SEND.addEventListener("click", function () { send(INPUT ? INPUT.value : ""); });
    if (INPUT) {
      INPUT.addEventListener("keydown", function (e) {
        if (e.key === "Enter") { e.preventDefault(); send(INPUT.value); }
      });
    }
    if (CHIPS) {
      CHIPS.addEventListener("click", function (e) {
        var chip = e.target.closest ? e.target.closest(".ai-chip") : null;
        if (chip) send(chip.getAttribute("data-q") || chip.textContent);
      });
    }
    document.addEventListener("click", function (e) {
      if (!WIDGET.contains(e.target) && !FAB.contains(e.target)) closeWidget();
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape") closeWidget();
    });
  }
})();
