# UniAid Coaching Center — Sunamganj Branch Website

বিশ্ববিদ্যালয় ভর্তি কোচিং — UniAid Coaching Center, Sunamganj Branch-এর অফিসিয়াল ওয়েবসাইট।

**ঠিকানা:** D.S. Road, Sunamganj 3000, Bangladesh
**ফোন:** 01823-079174 · 01949-466990 · 01742-330733

---

## 🚀 Vercel-এ Deploy করার নিয়ম

এটি একটি সম্পূর্ণ **স্ট্যাটিক ওয়েবসাইট** — কোনো build step বা server দরকার হয় না।

1. [vercel.com](https://vercel.com)-এ GitHub দিয়ে লগইন করুন
2. **Add New → Project** → `rahat2052/Unaid` রিপোজিটরি নির্বাচন করুন
3. **Branch:** `website-v1` (এই ব্রাঞ্চে পুরো ওয়েবসাইট আছে)
4. **Framework Preset:** Other — **Build Command:** `None`
5. **Output Directory:** `None` (রুটে `.html` ফাইল আছে)
6. **Deploy** চাপুন — শেষ! 🎉

> **গুরুত্বপূর্ণ:** Deploy-এর পর `sitemap.xml`, `robots.txt` এবং সব পেজের
> `<meta property="og:image">`-এ থাকা `https://uniaid-sunamganj.vercel.app` ঠিকানাটি
> আপনার আসল Vercel URL দিয়ে বদলে দিন (replace all)।

## 📁 ফাইল স্ট্রাকচার

```
├── index.html          # হোম পেজ
├── about.html          # আমাদের সম্পর্কে
├── courses.html        # কোর্সসমূহ
├── admission.html      # ভর্তি (WhatsApp ফরম)
├── results.html        # সাফল্য
├── gallery.html        # গ্যালারি
├── contact.html        # যোগাযোগ + Google Maps
├── 404.html
├── css/style.css       # সম্পূর্ণ ডিজাইন
├── js/main.js          # নেভিগেশন, লাইটবক্স, ভর্তি ফরম ইত্যাদি
├── images/             # সব ছবি (AI-জেনারেটেড, কপিরাইট-নিরাপদ)
├── build.py            # পেজ জেনারেটর (head/footer consistency)
├── robots.txt
└── sitemap.xml
```

## ✏️ কনটেন্ট বদলাতে চাইলে

- সব পেজের হেডার/ফুটার একসাথে বদলাতে `build.py` এডিট করে আবার চালান:
  ```bash
  python3 build.py
  ```
- ফোন নম্বর, ঠিকানা, সময়সূচি: `build.py`-এর একদম উপরে `PHONES`, `HOURS` ইত্যাদিতে।

## ⚠️ নোট

- কোর্স ফি ও ব্যাচ সংক্রান্ত তথ্য যাচাই করা হয়নি বলে ওয়েবসাইটে **"যোগাযোগ করুন"**
  বাটন রাখা হয়েছে — আসল তথ্য পেলে সেগুলো আপডেট করা যাবে।
- ছবিগুলো AI-জেনারেটেড উদাহরণ ছবি; আসল ক্লাসরুম/ইভেন্টের ছবি পেলে বদলে দিন।
