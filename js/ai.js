/* ============================================================
   Unaid AI — client-side assistant widget for UniAid Sunamganj
   ============================================================ */
(function () {
  "use strict";

  var FAB = document.getElementById("aiFab");
  var WIDGET = document.getElementById("aiWidget");
  var CLOSE = document.getElementById("aiClose");
  var MSGS = document.getElementById("aiMsgs");
  var INPUT = document.getElementById("aiInput");
  var SEND = document.getElementById("aiSend");
  var CHIPS = document.getElementById("aiChips");
  if (!FAB || !WIDGET) return;

  var PHONE_DISPLAY = "01823-079174";
  var PHONE_LINK = "tel:+8801823079174";
  var WA_LINK = "https://wa.me/8801949466990";

  var greeted = false;

  function esc(s) {
    var d = document.createElement("div");
    d.textContent = s;
    return d.innerHTML;
  }

  function linkify(text) {
    return text
      .replace(/\{call\}/g, '<a href="' + PHONE_LINK + '" style="color:var(--primary);font-weight:700;text-decoration:underline;">' + PHONE_DISPLAY + "</a>")
      .replace(/\{wa\}/g, '<a href="' + WA_LINK + '" target="_blank" rel="noopener" style="color:#128c7e;font-weight:700;text-decoration:underline;">WhatsApp</a>')
      .replace(/\n/g, "<br>");
  }

  var ANSWERS = [
    {
      keys: ["সালাম", "হাই", "হ্যালো", "hello", "hi", "শুভ", "কেমন আছ", "assalamu", "আদাব"],
      reply: "আসসালামু আলাইকুম! 👋 আমি **Unaid AI** — UniAid Coaching Center, সুনামগঞ্জ শাখার ভার্চুয়াল সহকারী।\n\nভর্তি, কোর্স, ফি, ক্লাসের সময়, ঠিকানা — যেকোনো বিষয়ে প্রশ্ন করুন! নিচের দ্রুত প্রশ্নগুলোতেও ট্যাপ করতে পারেন। 👇"
    },
    {
      keys: ["ভর্তি", "admission", "ফরম", "ফর্ম", "নাম লিখ"],
      reply: "🎓 **ভর্তি প্রক্রিয়া:**\n\n১️⃣ ফোন করুন: {call}\n২️⃣ অথবা WhatsApp-এ মেসেজ দিন: {wa}\n৩️⃣ কোর্স ও ফি জেনে নিন\n৪️⃣ অনলাইন ফরম পূরণ করুন — ওয়েবসাইটের 'ভর্তি' পেজ থেকে\n\nঅনলাইন ফরম পূরণ করলে আমরা সরাসরি আপনার সাথে যোগাযোগ করব।"
    },
    {
      keys: ["ফি", "fee", "টাকা", "খরচ", "খরচা", "মূল্য", "দাম"],
      reply: "💰 **কোর্স ফি** কোর্সভেদে ভিন্ন হয়ে থাকে এবং সময়ে সময়ে পরিবর্তিত হতে পারে।\n\nবর্তমান ফি ও কোনো ছাড়/সুবিধার সঠিক তথ্যের জন্য সরাসরি কল করুন: {call} অথবা {wa}"
    },
    {
      keys: ["কোর্স", "ইউনিট", "বিজ্ঞান", "মানবিক", "বাণিজ্য", "course", "পড়ানো হয়"],
      reply: "📚 **আমাদের কোর্সসমূহ:**\n\n• বিজ্ঞান ইউনিট (A)\n• মানবিক ইউনিট (B)\n• বাণিজ্য ইউনিট (C)\n• মেডিকেল ভর্তি প্রস্তুতি\n• ইঞ্জিনিয়ারিং ভর্তি প্রস্তুতি\n• GST ক্লাস্টার (সিলেট অঞ্চল)\n\nপ্রতিটি কোর্সে নিয়মিত ক্লাস, মডেল টেস্ট ও গোছানো নোট। বিস্তারিত: 'কোর্সসমূহ' পেজে।"
    },
    {
      keys: ["মেডিকেল", "ডাক্তার", "mbbs", "বিডিএস", "ডেন্টাল"],
      reply: "🩺 **মেডিকেল ভর্তি প্রস্তুতি:** পদার্থ, রসায়ন ও জীববিজ্ঞানে নিবিড় ক্লাস, মেডিকেল স্ট্যান্ডার্ডের মডেল টেস্ট ও শেষ মুহূর্তের রিভিশন পরিকল্পনা।\n\nবিস্তারিত জানতে: {call}"
    },
    {
      keys: ["ইঞ্জিনিয়ারিং", "প্রকৌশল", "buet", "kuet", "cuet", "ruet", "engineering"],
      reply: "⚙️ **ইঞ্জিনিয়ারিং ভর্তি প্রস্তুতি:** গণিত ও পদার্থে কৌশলভিত্তিক ক্লাস, সমস্যা সমাধানের নিয়মিত অনুশীলন ও মডেল টেস্ট।\n\nবিস্তারিত জানতে: {call}"
    },
    {
      keys: ["সময়", "সময়সূচি", "কখন", "খোলা", "বন্ধ", "ঘণ্টা", "time", "রুটিন", "শিফট"],
      reply: "🕘 **শাখা খোলার সময়:**\n\n• সোম–বৃহস্পতি ও শনি–রবি: সকাল ৯টা – রাত ৭টা\n• শুক্রবার: সকাল ১১টা – বিকাল ৫টা\n\nব্যাচভেদে ক্লাসের সময় আলাদা — সঠিক রুটিন জানতে: {call}"
    },
    {
      keys: ["ঠিকানা", "কোথায়", "লোকেশন", "address", "যাব", "ম্যাপ", "map"],
      reply: "📍 **আমাদের ঠিকানা:**\n\nUniAid Coaching Center, Sunamganj Branch\nD.S. Road, Sunamganj 3000, Bangladesh\n\nম্যাপে দেখতে 'যোগাযোগ' পেজে Google Maps ব্যবহার করুন।"
    },
    {
      keys: ["ক্লাস", "ব্যাচ", "টিচার", "শিক্ষক", "গাইড"],
      reply: "🏫 আমাদের ক্লাস **ছোট ব্যাচে** হয়, যাতে প্রতিটি শিক্ষার্থী ব্যক্তিগত মনোযোগ পায়। অভিজ্ঞ শিক্ষকরা প্রতিটি বিষয় সহজভাবে, প্রশ্নোত্তরের মাধ্যমে বোঝান।\n\nব্যাচের সময়সূচি জানতে: {call}"
    },
    {
      keys: ["পরীক্ষা", "টেস্ট", "মডেল", "মূল্যায়ন"],
      reply: "📝 হ্যাঁ! **নিয়মিত মডেল টেস্ট ও ক্লাস পরীক্ষা** হয়। প্রতিটি পরীক্ষার ফলাফল নিয়ে ক্লাসে বিস্তারিত সমাধান ও আলোচনা করা হয় — যাতে দুর্বলতা দ্রুত চিহ্নিত হয়।"
    },
    {
      keys: ["ফলাফল", "সাফল্য", "রেজাল্ট", "ভর্তি পরীক্ষা", "চান্স"],
      reply: "🏆 আমাদের শিক্ষার্থীদের সাফল্যের তালিকা 'সাফল্য' পেজে শীঘ্রই প্রকাশ করা হবে। সঠিক প্রস্তুতি, নিয়মিত মডেল টেস্ট ও ভর্তি কাউন্সেলিং — এই তিনটিই আমাদের সাফল্যের চাবিকাঠি।"
    },
    {
      keys: ["নম্বর", "কল", "ফোন", "যোগাযোগ", "contact", "সাহায্য", "কথা", "সার্ভিস"],
      reply: "📞 **যোগাযোগের তথ্য:**\n\n• ফোন: {call}\n• অতিরিক্ত: 01949-466990, 01742-330733\n• WhatsApp: {wa}\n• ঠিকানা: D.S. Road, Sunamganj 3000\n\nসোম–শুক্র সকাল ৯টা থেকে রাত ৭টা পর্যন্ত আমরা আপনার পাশে আছি!"
    },
    {
      keys: ["ধন্যবাদ", "thanks", "thank", "ভালো", "চমৎকার", "দারুণ"],
      reply: "ধন্যবাদ! 😊 আপনার যেকোনো প্রয়োজনে আমরা আছি। ভর্তি নিয়ে আরও প্রশ্ন থাকলে নির্দ্বিধায় জিজ্ঞাসা করুন — শুভকামনা আপনার প্রস্তুতির জন্য! 🎯"
    }
  ];

  function getAnswer(q) {
    var text = q.toLowerCase();
    for (var i = 0; i < ANSWERS.length; i++) {
      var item = ANSWERS[i];
      for (var k = 0; k < item.keys.length; k++) {
        if (text.indexOf(item.keys[k].toLowerCase()) !== -1) return item.reply;
      }
    }
    return "দুঃখিত, প্রশ্নটা আমি পুরোপুরি বুঝতে পারিনি। 😅\n\nআমি ভর্তি, কোর্স, ফি, সময়সূচি ও ঠিকানা সম্পর্কে জানি। বিস্তারিত জানতে সরাসরি কল করুন: {call} অথবা {wa}";
  }

  function scrollBottom() {
    if (MSGS) MSGS.scrollTop = MSGS.scrollHeight;
  }

  function botTyping(cb) {
    if (!MSGS) return cb();
    var t = document.createElement("div");
    t.className = "ai-msg ai-bot ai-typing";
    t.innerHTML = "<span></span><span></span><span></span>";
    MSGS.appendChild(t);
    scrollBottom();
    setTimeout(function () {
      t.remove();
      cb();
    }, 650);
  }

  function addMsg(text, who) {
    if (!MSGS) return;
    var m = document.createElement("div");
    m.className = "ai-msg " + (who === "user" ? "ai-user" : "ai-bot");
    if (who === "user") m.textContent = text;
    else m.innerHTML = linkify(text.replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>"));
    MSGS.appendChild(m);
    scrollBottom();
  }

  function send(text) {
    var q = (text || "").trim();
    if (!q) return;
    addMsg(q, "user");
    if (INPUT) INPUT.value = "";
    botTyping(function () {
      addMsg(getAnswer(q), "bot");
    });
  }

  function openWidget() {
    WIDGET.classList.add("open");
    FAB.setAttribute("aria-expanded", "true");
    if (!greeted) {
      greeted = true;
      botTyping(function () {
        addMsg(ANSWERS[0].reply, "bot");
      });
    }
    if (INPUT) setTimeout(function () { INPUT.focus(); }, 250);
  }
  function closeWidget() {
    WIDGET.classList.remove("open");
    FAB.setAttribute("aria-expanded", "false");
  }
  function toggleWidget() {
    if (WIDGET.classList.contains("open")) closeWidget();
    else openWidget();
  }

  FAB.addEventListener("click", toggleWidget);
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
})();
