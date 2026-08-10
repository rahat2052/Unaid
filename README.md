# UniAid Coaching Center — Sunamganj Branch Website

বিশ্ববিদ্যালয় ভর্তি কোচিং — UniAid Coaching Center, Sunamganj Branch-এর অফিসিয়াল ওয়েবসাইট।

**ঠিকানা:** D.S. Road, Sunamganj 3000, Bangladesh
**ফোন:** 01823-079174 · 01949-466990 · 01742-330733

---

## ✨ ফিচারসমূহ (v2 + v3 + v4)

- 🤖 **Unaid AI চ্যাট সহকারী** — ভর্তি, কোর্স, ফি, সময়সূচি নিয়ে তাৎক্ষণিক উত্তর (সম্পূর্ণ ক্লায়েন্ট-সাইড)
- 🎨 প্রিমিয়াম ডিজাইন — অ্যানিমেটেড হিরো (গ্লো অর্ব + ফ্লোটিং কার্ড), ওয়েভ ডিভাইডার, গ্রেডিয়েন্ট টেক্সট
- 🟢 **লাইভ খোলা/বন্ধ স্ট্যাটাস** — বাংলাদেশ সময় অনুযায়ী অটোমেটিক
- 📢 স্ক্রলিং টিকার (ভর্তি নোটিশ)
- ⭐ টেস্টিমোনিয়াল স্লাইডার (অটো-রোটেট + টাচ সোয়াইপ + ডট নেভিগেশন)
- 🔢 অ্যানিমেটেড কাউন্টার (স্ট্যাটস)
- 💬 WhatsApp কুইক-চ্যাট পপআপ + মোবাইলের জন্য স্টিকি অ্যাকশন বার (কল/WhatsApp/ভর্তি)
- 🖼️ ৮ ছবির গ্যালারি + লাইটবক্স
- 📱 সম্পূর্ণ রেসপন্সিভ (মোবাইল-ফার্স্ট, সেফ-এরিয়া সাপোর্ট, টাচ-ফ্রেন্ডলি)
- 🔍 SEO: JSON-LD স্কিমা, canonical, Open Graph, Twitter Card, sitemap, robots, webmanifest
- ⚡ **CSS/JS HTML-এ inline** — যেকোনো জায়গায় পেজ খুললেই কাজ করে (স্যান্ডবক্স/প্রিভিউ-সেফ)
- 🛡️ বাগ-প্রুফ: JS ব্যর্থ হলেও কনটেন্ট দেখা যায় (js-guard), প্রিলোডার অটো-বন্ধ

## 🚀 Vercel-এ Deploy করার নিয়ম

এটি একটি সম্পূর্ণ **স্ট্যাটিক ওয়েবসাইট** — কোনো build step বা server দরকার হয় না।

1. [vercel.com](https://vercel.com)-এ GitHub দিয়ে লগইন করুন
2. **Add New → Project** → `rahat2052/Unaid` রিপোজিটরি নির্বাচন করুন
3. **Branch:** `main` (সবশেষ আপডেট এখানেই আছে)
4. **Framework Preset:** Other — **Build Command:** `None`
5. **Output Directory:** `None` (রুটে `.html` ফাইল আছে)
6. **Deploy** চাপুন — শেষ! 🎉

> **গুরুত্বপূর্ণ:** Deploy-এর পর `sitemap.xml`, `robots.txt`, `site.webmanifest`, `build.py`
> এবং সব পেজের meta/canonical/JSON-LD-তে থাকা `https://uniaid-sunamganj.vercel.app`
> ঠিকানাটি আপনার আসল Vercel URL দিয়ে বদলে নিন (replace all + rebuild)।

## 📁 ফাইল স্ট্রাকচার

```
├── index.html          # হোম পেজ
├── about.html          # আমাদের সম্পর্কে
├── courses.html        # কোর্সসমূহ
├── admission.html      # ভর্তি (WhatsApp ফরম)
├── results.html        # সাফল্য
├── gallery.html        # গ্যালারি (লাইটবক্স)
├── contact.html        # যোগাযোগ + Google Maps + খোলার সময়
├── 404.html
├── css/style.css       # সম্পূর্ণ ডিজাইন (v2)
├── js/main.js          # সব ইন্টারঅ্যাকশন (v2)
├── images/             # সব ছবি (AI-জেনারেটেড, কপিরাইট-নিরাপদ)
├── build.py            # পেজ জেনারেটর (head/footer consistency + SEO)
├── site.webmanifest    # PWA ম্যানিফেস্ট
├── robots.txt
└── sitemap.xml
```

## ✏️ কনটেন্ট বদলাতে চাইলে

- সব পেজের হেডার/ফুটার/SEO একসাথে বদলাতে `build.py` এডিট করে আবার চালান:
  ```bash
  python3 build.py
  ```
- ফোন নম্বর, ঠিকানা, সময়সূচি: `build.py`-এর একদম উপরে `PHONES`, `HOURS` ইত্যাদিতে।

## ⚠️ নোট

- কোর্স ফি ও ব্যাচ সংক্রান্ত তথ্য যাচাই করা হয়নি বলে ওয়েবসাইটে **"যোগাযোগ করুন"**
  বাটন রাখা হয়েছে — আসল তথ্য পেলে সেগুলো আপডেট করা যাবে।
- ছবিগুলো AI-জেনারেটেড উদাহরণ ছবি; আসল ক্লাসরুম/ইভেন্টের ছবি পেলে বদলে দিন।
- টেস্টিমোনিয়ালগুলো পরিচয়-ছাড়া সাধারণ উদাহরণ — আসল মতামত পেলে বদলে দিন।

## 👨‍💻 ডেভেলপার

ওয়েবসাইটটি তৈরি করেছেন **Rahat Ahmed** — [www.rahatahmed.site](https://www.rahatahmed.site)

