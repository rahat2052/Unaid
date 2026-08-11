#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
UniAid Coaching Center — Sunamganj Branch
Static site builder: generates all .html pages with consistent header/footer.
Run:  python3 build.py
Output: .html files next to this script.
"""
import os

BASE = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------- inline assets
def _read(p):
    with open(os.path.join(BASE, p), encoding="utf-8") as f:
        return f.read()

CSS_INLINE = _read("css/style.css")
JS_MAIN = _read("js/main.js")

# ---------------------------------------------------------------- icons
I = {
 "cap": '<svg width="26" height="26" viewBox="0 0 64 64" fill="none" aria-hidden="true"><path d="M32 10 4 23l28 13 24-11v14h4V23L32 10z" fill="#fbbf24"/><path d="M12 33v10c0 4.2 9 7.5 20 7.5s20-3.3 20-7.5V33L32 42 12 33z" fill="#f59e0b"/></svg>',
 "book": '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/></svg>',
 "med": '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 12h-4l-3 9L9 3l-3 9H2"/></svg>',
 "clock": '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg>',
 "pin": '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/></svg>',
 "phone": '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.127.96.361 1.903.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.907.339 1.85.573 2.81.7A2 2 0 0 1 22 16.92z"/></svg>',
 "wa": '<svg width="22" height="22" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 0 1-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 0 1-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 0 1 2.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0 0 12.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 0 0 5.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 0 0-3.48-8.413z"/></svg>',
 "fb": '<svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M24 12.073c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.99 4.388 10.954 10.125 11.854v-8.385H7.078v-3.47h3.047V9.43c0-3.007 1.792-4.669 4.533-4.669 1.312 0 2.686.235 2.686.235v2.953H15.83c-1.491 0-1.956.925-1.956 1.874v2.25h3.328l-.532 3.47h-2.796v8.385C19.612 23.027 24 18.062 24 12.073z"/></svg>',
 "check": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"/><polyline points="22 4 12 14.01 9 11.01"/></svg>',
 "arrow": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><line x1="5" y1="12" x2="19" y2="12"/><polyline points="12 5 19 12 12 19"/></svg>',
 "users": '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/></svg>',
 "doc": '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/><line x1="16" y1="13" x2="8" y2="13"/><line x1="16" y1="17" x2="8" y2="17"/></svg>',
 "star": '<svg width="24" height="24" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2l3.09 6.26L22 9.27l-5 4.87 1.18 6.88L12 17.77l-6.18 3.25L7 14.14 2 9.27l6.91-1.01L12 2z"/></svg>',
 "bulb": '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 18h6"/><path d="M10 22h4"/><path d="M12 2a7 7 0 0 0-4 12.7c.6.5 1 1.4 1 2.3h6c0-.9.4-1.8 1-2.3A7 7 0 0 0 12 2z"/></svg>',
 "up": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><line x1="12" y1="19" x2="12" y2="5"/><polyline points="5 12 12 5 19 12"/></svg>',
}

# ---------------------------------------------------------------- shared
PHONES = [
    ("01823-079174", "+8801823079174"),
    ("01949-466990", "+8801949466990"),
    ("01742-330733", "+8801742330733"),
]
WA = "8801949466990"
FB = "https://www.facebook.com/uniaid.mmz"

NAV = [
    ("index.html", "হোম"),
    ("about.html", "আমাদের সম্পর্কে"),
    ("courses.html", "কোর্সসমূহ"),
    ("admission.html", "ভর্তি"),
    ("results.html", "সাফল্য"),
    ("gallery.html", "গ্যালারি"),
    ("contact.html", "যোগাযোগ"),
]

HOURS = [
    ("সোমবার", "সকাল ৯টা – রাত ৭টা"),
    ("মঙ্গলবার", "সকাল ৯টা – রাত ৭টা"),
    ("বুধবার", "সকাল ৯টা – রাত ৭টা"),
    ("বৃহস্পতিবার", "সকাল ৯টা – রাত ৭টা"),
    ("শুক্রবার", "সকাল ১১টা – বিকাল ৫টা"),
    ("শনিবার", "সকাল ৯টা – রাত ৭টা"),
    ("রবিবার", "সকাল ৯টা – রাত ৭টা"),
]
DAY_KEYS = ["monday","tuesday","wednesday","thursday","friday","saturday","sunday"]


def head(title, desc, canonical, og_image="images/og-image.jpg"):
    jsonld = """<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "EducationalOrganization",
  "name": "UniAid Coaching Center, Sunamganj Branch",
  "alternateName": "Uniaid Plus Coaching Center",
  "description": "বিশ্ববিদ্যালয়, মেডিকেল ও ইঞ্জিনিয়ারিং ভর্তি পরীক্ষার প্রস্তুতির জন্য UniAid Coaching Center-এর সুনামগঞ্জ শাখা — D.S. Road, Sunamganj।",
  "url": "https://uniaid-sunamganj.vercel.app/",
  "image": "https://uniaid-sunamganj.vercel.app/images/og-image.jpg",
  "telephone": ["+8801823079174", "+8801949466990", "+8801742330733"],
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "D.S. Road",
    "addressLocality": "Sunamganj",
    "postalCode": "3000",
    "addressCountry": "BD"
  },
  "geo": { "@type": "GeoCoordinates", "latitude": 25.0715601, "longitude": 91.4046258 },
  "openingHoursSpecification": [
    { "@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Saturday","Sunday"], "opens": "09:00", "closes": "19:00" },
    { "@type": "OpeningHoursSpecification", "dayOfWeek": "Friday", "opens": "11:00", "closes": "17:00" }
  ],
  "sameAs": ["https://www.facebook.com/uniaid.mmz"]
}
</script>"""
    return f"""<!DOCTYPE html>
<html lang="bn">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="keywords" content="UniAid Coaching Center Sunamganj, UniAid Sunamganj Branch, UniAid Sunamganj, Coaching Center Sunamganj, Sunamganj Coaching Center, UniAid ভর্তি, বিশ্ববিদ্যালয় ভর্তি প্রস্তুতি সুনামগঞ্জ, D.S Road Sunamganj">
<meta name="robots" content="index, follow">
<meta name="theme-color" content="#1e3a8a">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="UniAid Coaching Center — Sunamganj Branch">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="https://uniaid-sunamganj.vercel.app/{og_image}">
<meta property="og:locale" content="bn_BD">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="https://uniaid-sunamganj.vercel.app/{og_image}">
<link rel="icon" type="image/svg+xml" href="images/favicon.svg">
<link rel="apple-touch-icon" href="images/favicon.svg">
<link rel="manifest" href="site.webmanifest">
<link rel="preload" as="image" href="images/hero.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Hind+Siliguri:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@500;600;700;800&display=swap" rel="stylesheet">
<style>
{CSS_INLINE}
</style>
<script>document.documentElement.classList.add('js');</script>
{jsonld}
</head>
<body>
<a class="skip-link" href="#mainContent">প্রধান কনটেন্টে যান</a>"""


def topbar():
    phones = " &nbsp;•&nbsp; ".join(f'<a href="tel:{tel}">{num}</a>' for num, tel in PHONES)
    return f"""<div id="preloader" aria-hidden="true">
  <div class="pre-logo">{I["cap"]}</div>
  <div class="pre-text">UniAid · Sunamganj</div>
</div>
<script>
window.addEventListener('load', function () {{
  var p = document.getElementById('preloader');
  if (p) p.classList.add('hide');
}});
setTimeout(function () {{
  var p = document.getElementById('preloader');
  if (p) p.classList.add('hide');
}}, 2500);
</script>
<div class="topbar">
  <div class="container">
    <div class="topbar-left">
      <span class="topbar-item open-badge" id="openBadge"><span class="dot"></span>চেক হচ্ছে…</span>
      <span class="topbar-item address-item">{I["pin"]} D.S. Road, Sunamganj 3000</span>
      <span class="topbar-item hours-item">{I["clock"]} সকাল ৯টা – রাত ৭টা</span>
    </div>
    <div class="topbar-right">
      <span class="topbar-item">{I["phone"]} {phones}</span>
    </div>
  </div>
</div>
<div class="ticker" aria-hidden="true">
  <div class="ticker-track">
    <span>🎓 ২০২৬ সেশনের ভর্তি কার্যক্রম চলছে</span><span>📞 কল করুন: ০১৮২৩-০৭৯১৭৪</span><span>📍 D.S. Road, সুনামগঞ্জ ৩০০০</span><span>✍️ ভর্তি ফরম: ওয়েবসাইটের 'ভর্তি' পেজে</span>
    <span>🎓 ২০২৬ সেশনের ভর্তি কার্যক্রম চলছে</span><span>📞 কল করুন: ০১৮২৩-০৭৯১৭৪</span><span>📍 D.S. Road, সুনামগঞ্জ ৩০০০</span><span>✍️ ভর্তি ফরম: ওয়েবসাইটের 'ভর্তি' পেজে</span>
  </div>
</div>"""


def header(active):
    links = ""
    for href, label in NAV:
        cls = ' class="active"' if href == active else ""
        links += f'<a href="{href}"{cls}>{label}</a>\n      '
    return f"""<header class="site-header" id="siteHeader">
  <div class="container header-inner">
    <a class="brand" href="index.html" aria-label="UniAid Coaching Center — হোম পেজ">
      <span class="brand-logo">{I["cap"]}</span>
      <span class="brand-text">
        <span class="brand-name">Uni<em>Aid</em></span>
        <span class="brand-tag">Coaching Center · Sunamganj</span>
      </span>
    </a>
    <nav class="main-nav" id="mainNav" aria-label="প্রধান মেনু">
      {links}
      <a class="btn btn-primary btn-sm nav-cta" href="admission.html">ভর্তি হোন</a>
    </nav>
    <button class="nav-toggle" id="navToggle" aria-label="মেনু খুলুন" aria-expanded="false">
      <span></span><span></span><span></span>
    </button>
  </div>
</header>"""


def footer():
    hours_rows = ""
    for i, (day, hrs) in enumerate(HOURS):
        hours_rows += f'<tr data-day="{DAY_KEYS[i]}"><td>{day}</td><td>{hrs}</td></tr>\n        '
    quick = ""
    for href, label in NAV:
        quick += f'<li><a href="{href}">{I["arrow"]} {label}</a></li>\n          '
    phones = "".join(f'<li>{I["phone"]} <a href="tel:{tel}">{num}</a></li>' for num, tel in PHONES)
    return f"""<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div>
        <div class="footer-brand">
          <a class="brand" href="index.html">
            <span class="brand-logo">{I["cap"]}</span>
            <span class="brand-text">
              <span class="brand-name">Uni<em>Aid</em></span>
              <span class="brand-tag">Coaching Center · Sunamganj</span>
            </span>
          </a>
        </div>
        <p>বিশ্ববিদ্যালয়, মেডিকেল ও ইঞ্জিনিয়ারিং ভর্তি পরীক্ষার প্রস্তুতিতে সুনামগঞ্জে আপনার বিশ্বস্ত ঠিকানা — D.S. Road, Sunamganj।</p>
        <div class="social-row">
          <a class="social-btn" href="{FB}" target="_blank" rel="noopener" aria-label="Uniaid Facebook পেজ">{I["fb"]}</a>
          <a class="social-btn" href="https://wa.me/{WA}" target="_blank" rel="noopener" aria-label="WhatsApp-এ মেসেজ দিন">{I["wa"]}</a>
          <a class="social-btn" href="tel:+8801823079174" aria-label="কল করুন">{I["phone"]}</a>
        </div>
      </div>
      <div>
        <h4>দ্রুত লিংক</h4>
        <ul class="footer-links">
          {quick}
        </ul>
      </div>
      <div>
        <h4>যোগাযোগ</h4>
        <ul class="footer-contact">
          <li>{I["pin"]} <span>D.S. Road, Sunamganj 3000,<br>Bangladesh</span></li>
          {phones}
        </ul>
      </div>
      <div>
        <h4>খোলার সময়</h4>
        <table class="hours-table">
          {hours_rows}
        </table>
      </div>
    </div>
    <div class="dev-section">
      <div class="container dev-inner">
        <div class="dev-card">
          <span class="dev-avatar"><img src="images/rahat-profile.jpg" alt="Rahat Ahmed — ওয়েব ডেভেলপারের প্রোফাইল ছবি" width="84" height="84" loading="lazy"></span>
          <div class="dev-info">
            <span class="dev-badge">👨‍💻 ওয়েব ডেভেলপার</span>
            <h3>Rahat Ahmed</h3>
            <p>এই ওয়েবসাইটটি ডিজাইন ও ডেভেলপ করেছেন Rahat Ahmed — মোবাইল-ফ্রেন্ডলি, দ্রুত ও আধুনিক ওয়েবসাইট তৈরিতে আগ্রহী পেশাদার ওয়েব ডেভেলপার।</p>
            <div class="dev-chips">
              <span class="dev-chip">ওয়েব ডিজাইন</span>
              <span class="dev-chip">ওয়েব ডেভেলপমেন্ট</span>
              <span class="dev-chip">রেসপন্সিভ ডিজাইন</span>
              <span class="dev-chip">ই-কমার্স</span>
              <span class="dev-chip">SEO</span>
            </div>
          </div>
        </div>
        <div class="dev-cta">
          <a class="btn btn-accent btn-sm" href="https://www.rahatahmed.site" target="_blank" rel="noopener">🌐 www.rahatahmed.site</a>
          <span class="dev-note">আপনার নিজের ওয়েবসাইট দরকার?<br><a href="https://www.rahatahmed.site" target="_blank" rel="noopener">পোর্টফোলিও ভিজিট করুন →</a></span>
        </div>
      </div>
    </div>
    <div class="footer-bottom">
      © <span id="year">2026</span> UniAid Coaching Center, Sunamganj Branch — সর্বস্বত্ব সংরক্ষিত।
      <span class="credit">এই ওয়েবসাইটটি তৈরি করেছেন <a href="https://www.rahatahmed.site" target="_blank" rel="noopener"><strong>Rahat Ahmed</strong></a> <span class="heart">♥</span> — <a href="https://www.rahatahmed.site" target="_blank" rel="noopener">www.rahatahmed.site</a></span>
    </div>
  </div>
</footer>

<div class="floating">
  <button class="fab fab-ai" id="aiFab" aria-label="Unaid AI — সহকারীর সাথে কথা বলুন" aria-expanded="false">
    <svg width="26" height="26" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a2 2 0 0 1 2 2h3a1 1 0 0 1 1 1v3h1a2 2 0 0 1 2 2v6a2 2 0 0 1-2 2h-1v3a1 1 0 0 1-1 1H7a1 1 0 0 1-1-1v-3H5a2 2 0 0 1-2-2v-6a2 2 0 0 1 2-2h1V5a1 1 0 0 1 1-1h3a2 2 0 0 1 2-2zm0 2v2h4V6h-4zm-4 8a1.4 1.4 0 1 0 0 2.8A1.4 1.4 0 0 0 8 12zm8 0a1.4 1.4 0 1 0 0 2.8 1.4 1.4 0 0 0 0-2.8zM8 16.5v1h8v-1H8z"/></svg>
  </button>
  <a class="fab fab-wa" id="waFab" href="https://wa.me/{WA}?text=আসসালামু%20আলাইকুম,%20ভর্তি%20সংক্রান্ত%20জানতে%20চাই।" target="_blank" rel="noopener" aria-label="WhatsApp-এ মেসেজ দিন">{I["wa"]}</a>
  <a class="fab fab-call" href="tel:+8801823079174" aria-label="কল করুন">{I["phone"]}</a>
  <button class="to-top" id="toTop" aria-label="পেজের উপরে যান">{I["up"]}</button>
</div>

<div class="ai-widget" id="aiWidget" role="dialog" aria-label="Unaid AI চ্যাট সহকারী">
  <div class="ai-head">
    <span class="ai-avatar">
      <svg width="24" height="24" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a2 2 0 0 1 2 2h3a1 1 0 0 1 1 1v3h1a2 2 0 0 1 2 2v6a2 2 0 0 1-2 2h-1v3a1 1 0 0 1-1 1H7a1 1 0 0 1-1-1v-3H5a2 2 0 0 1-2-2v-6a2 2 0 0 1 2-2h1V5a1 1 0 0 1 1-1h3a2 2 0 0 1 2-2zm0 2v2h4V6h-4zm-4 8a1.4 1.4 0 1 0 0 2.8A1.4 1.4 0 0 0 8 12zm8 0a1.4 1.4 0 1 0 0 2.8 1.4 1.4 0 0 0 0-2.8zM8 16.5v1h8v-1H8z"/></svg>
    </span>
    <div class="ai-head-txt">
      <strong>Unaid AI</strong>
      <small>UniAid সুনামগঞ্জের ভার্চুয়াল সহকারী</small>
      <span class="ai-online"><span class="dot"></span>অনলাইন — এখনই উত্তর দেয়</span>
    </div>
    <button class="ai-close" id="aiClose" aria-label="চ্যাট বন্ধ করুন">&times;</button>
  </div>
  <div class="ai-msgs" id="aiMsgs"></div>
  <div class="ai-chips" id="aiChips">
    <button class="ai-chip" data-q="ভর্তি প্রক্রিয়া কী?">🎓 ভর্তি</button>
    <button class="ai-chip" data-q="কোর্স ও ফি কত?">💰 কোর্স ও ফি</button>
    <button class="ai-chip" data-q="ক্লাসের সময় কখন?">🕘 ক্লাসের সময়</button>
    <button class="ai-chip" data-q="ঠিকানা কোথায়?">📍 ঠিকানা</button>
    <button class="ai-chip" data-q="মেডিকেল প্রস্তুতি সম্পর্কে বলো">🩺 মেডিকেল</button>
    <button class="ai-chip" data-q="যোগাযোগের নম্বর দাও">📞 যোগাযোগ</button>
  </div>
  <div class="ai-inputbar">
    <input type="text" id="aiInput" placeholder="আপনার প্রশ্ন লিখুন..." autocomplete="off" aria-label="Unaid AI-কে প্রশ্ন করুন">
    <button class="ai-send" id="aiSend" aria-label="পাঠান">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><line x1="22" y1="2" x2="11" y2="13"/><polygon points="22 2 15 22 11 13 2 9 22 2"/></svg>
    </button>
  </div>
</div>

<div class="wa-pop" id="waPop" role="dialog" aria-label="WhatsApp দ্রুত যোগাযোগ">
  <div class="wa-pop-head">
    <span class="dot"></span>
    <div>
      <strong>UniAid Sunamganj</strong>
      <small>সাধারণত কয়েক মিনিটে উত্তর দেয়</small>
    </div>
    <button class="wa-pop-close" id="waPopClose" aria-label="বন্ধ করুন">&times;</button>
  </div>
  <div class="wa-pop-body">
    <div class="wa-bubble">আসসালামু আলাইকুম! 👋<br><strong>ভর্তি ও কোর্স সংক্রান্ত যেকোনো প্রশ্নে লিখুন — আমরা সাহায্য করব।</strong></div>
    <div class="wa-pop-actions">
      <a class="btn btn-whatsapp btn-sm" href="https://wa.me/{WA}?text=ভর্তি%20সংক্রান্ত%20তথ্য%20জানতে%20চাই।" target="_blank" rel="noopener">{I["wa"]} ভর্তি সম্পর্কে জানতে চাই</a>
      <a class="btn btn-outline btn-sm" href="https://wa.me/{WA}?text=কোর্স%20ও%20ফি%20সংক্রান্ত%20তথ্য%20জানতে%20চাই।" target="_blank" rel="noopener">কোর্স ও ফি জানতে চাই</a>
    </div>
  </div>
</div>

<div class="mobile-bar">
  <a class="mb-call" href="tel:+8801823079174">{I["phone"]} কল করুন</a>
  <a class="mb-wa" href="https://wa.me/{WA}" target="_blank" rel="noopener">{I["wa"]} WhatsApp</a>
  <a class="mb-admit" href="admission.html">{I["doc"]} ভর্তি ফরম</a>
</div>

<div class="lightbox" id="lightbox">
  <button class="lightbox-close" id="lightboxClose" aria-label="বন্ধ করুন">&times;</button>
  <img id="lightboxImg" src="" alt="গ্যালারির ছবির পূর্বরূপ">
  <div class="lightbox-cap" id="lightboxCap"></div>
</div>

<script>
{JS_MAIN}
</script>
</body>
</html>"""


def page_hero(title, sub, crumb="হোম"):
    return f"""<section class="page-hero">
  <div class="container">
    <p class="crumb"><a href="index.html">{crumb}</a> &nbsp;›&nbsp; {title}</p>
    <h1>{title}</h1>
    <p>{sub}</p>
  </div>
</section>"""


def cta_band():
    return f"""<section class="section">
  <div class="container">
    <div class="cta-band reveal">
      <h2>আজই আপনার স্বপ্নের যাত্রা শুরু করুন</h2>
      <p>ভর্তি, ফি, ব্যাচ ও ক্লাসের সময়সূচি — যেকোনো প্রশ্নে সরাসরি কথা বলুন আমাদের সাথে। আমরা আপনাকে সাহায্য করতে প্রস্তুত।</p>
      <div class="cta-actions">
        <a class="btn btn-accent btn-lg" href="tel:+8801823079174">{I["phone"]} 01823-079174</a>
        <a class="btn btn-white btn-lg" href="https://wa.me/{WA}" target="_blank" rel="noopener">WhatsApp-এ মেসেজ দিন</a>
        <a class="btn btn-outline-light btn-lg" href="admission.html">অনলাইন ভর্তি ফরম</a>
      </div>
    </div>
  </div>
</section>"""


def map_iframe():
    return """<div class="map-wrap reveal">
  <iframe src="https://maps.google.com/maps?q=25.0715601,91.4046258&z=16&output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade" title="UniAid Coaching Center, Sunamganj Branch — Google Maps" allowfullscreen></iframe>
</div>"""


# ---------------------------------------------------------------- pages
def page_index():
    courses = [
        ("বিজ্ঞান ইউনিট (A ইউনিট)", "পদার্থ, রসায়ন, গণিত ও জীববিজ্ঞানে শক্ত ভিত্তিসহ বিশ্ববিদ্যালয়ের বিজ্ঞান ইউনিটের ভর্তি পরীক্ষার পূর্ণাঙ্গ প্রস্তুতি।",
         ["বিষয়ভিত্তিক নিয়মিত ক্লাস", "সাপ্তাহিক মডেল টেস্ট", "দুর্বলতা চিহ্নিত করে বিশেষ যত্ন"]),
        ("মানবিক ইউনিট (B ইউনিট)", "বাংলা, ইংরেজি, সাধারণ জ্ঞানসহ মানবিক ইউনিটের পরীক্ষার সিলেবাস অনুযায়ী কৌশলী প্রস্তুতি ও নিয়মিত মূল্যায়ন।",
         ["সিলেবাসভিত্তিক ক্লাস ও নোট", "নিয়মিত মডেল টেস্ট ও সমাধান", "লিখিত উত্তর লেখার কৌশল"]),
        ("বাণিজ্য ইউনিট (C ইউনিট)", "হিসাববিজ্ঞান, ফিন্যান্স, ব্যবস্থাপনা ও সাধারণ জ্ঞানে শক্ত ভিত্তি গড়ে বাণিজ্য ইউনিটের ভর্তি পরীক্ষার প্রস্তুতি।",
         ["প্রতিটি বিষয়ে আলাদা ক্লাস", "গাণিতিক দক্ষতা বৃদ্ধির অনুশীলন", "নিয়মিত টেস্ট ও ফলাফল বিশ্লেষণ"]),
        ("মেডিকেল ভর্তি প্রস্তুতি", "MBBS ও ডেন্টাল ভর্তি পরীক্ষার জন্য পদার্থ, রসায়ন ও জীববিজ্ঞানে গভীর ও নিবিড় প্রস্তুতি।",
         ["জীববিজ্ঞান ও রসায়নে বিশেষ ক্লাস", "মেডিকেল স্ট্যান্ডার্ডের মডেল টেস্ট", "শেষ মুহূর্তের রিভিশন পরিকল্পনা"]),
        ("ইঞ্জিনিয়ারিং ভর্তি প্রস্তুতি", "প্রকৌশল বিশ্ববিদ্যালয়সহ দেশের প্রকৌশল অনুষদের ভর্তি পরীক্ষার জন্য গণিত ও পদার্থে নিবিড় প্রস্তুতি।",
         ["গণিতের কৌশলভিত্তিক অনুশীলন", "পদার্থে সমস্যা সমাধানের পদ্ধতি", "নিয়মিত টেস্ট ও গাইডলাইন"]),
        ("GST ক্লাস্টার (সিলেট অঞ্চল)", "সিলেট বিভাগের শিক্ষার্থীদের জন্য GST ক্লাস্টার ও SUST-সহ আঞ্চলিক বিশ্ববিদ্যালয়ের ভর্তি পরীক্ষার প্রস্তুতি।",
         ["ক্লাস্টার সিলেবাস অনুযায়ী ক্লাস", "প্রতিটি ইউনিটের সমন্বিত প্রস্তুতি", "নিয়মিত মডেল টেস্ট"]),
    ]
    cards = ""
    for name, desc, feats in courses:
        ft = "".join(f"<li>{f}</li>" for f in feats)
        cards += f"""<div class="card course-card reveal">
          <div class="card-icon">{I["book"]}</div>
          <h3>{name}</h3>
          <p>{desc}</p>
          <div class="course-tags"><span class="tag">নিয়মিত ক্লাস</span><span class="tag">মডেল টেস্ট</span></div>
          <ul class="features">{ft}</ul>
          <a class="card-link" href="courses.html">বিস্তারিত দেখুন {I["arrow"]}</a>
        </div>
        """
    why = [
        ("অভিজ্ঞ শিক্ষকমণ্ডলী", "একাডেমিক ও ভর্তি পরীক্ষার অভিজ্ঞতাসম্পন্ন শিক্ষকদের সরাসরি তত্ত্বাবধানে ক্লাস।", "users"),
        ("নিয়মিত মডেল টেস্ট", "সপ্তাহের রুটিন অনুযায়ী মডেল টেস্ট, উত্তরপত্র মূল্যায়ন ও বিস্তারিত সমাধান।", "doc"),
        ("ছোট ব্যাচ", "ব্যাচে শিক্ষার্থীর সংখ্যা নিয়ন্ত্রিত রাখা হয়, যেন প্রতিটি শিক্ষার্থী পায় ব্যক্তিগত মনোযোগ।", "star"),
        ("প্রস্তুত নোট ও গাইড", "প্রতিটি বিষয়ের জন্য গোছানো ক্লাস নোট ও লেকচার শিট সরবরাহ করা হয়।", "book"),
        ("ভর্তি কাউন্সেলিং", "ইউনিট পছন্দ, ফর্ম ফিলাপ ও বিশ্ববিদ্যালয় নির্বাচনে শিক্ষার্থীদের পাশে থাকা হয়।", "bulb"),
        ("কেন্দ্রীয় অবস্থান", "সুনামগঞ্জ শহরের D.S. Road-এ অবস্থিত — যাতায়াতে সুবিধা, বড় শহরে যাওয়ার প্রয়োজন নেই।", "pin"),
    ]
    why_cards = ""
    for name, desc, icon in why:
        why_cards += f"""<div class="card reveal">
          <div class="card-icon">{I[icon]}</div>
          <h3>{name}</h3>
          <p>{desc}</p>
        </div>
        """
    notices = [
        ("ভর্তি", "🎓 ২০২৬ সেশনের ভর্তি কার্যক্রম চলছে", "কোর্স, ফি ও ব্যাচ সংক্রান্ত বিস্তারিত জানতে আমাদের সাথে সরাসরি যোগাযোগ করুন।", "কল করুন: 01823-079174"),
        ("পরীক্ষা", "📝 নিয়মিত মডেল টেস্ট চলমান", "প্রস্তুতির অংশ হিসেবে নিয়মিত মডেল টেস্ট হয় এবং প্রতিটি ফলাফল নিয়ে ক্লাসে বিস্তারিত সমাধান ও আলোচনা করা হয়।", "সর্বশেষ আপডেট: চলমান"),
        ("নোটিশ", "🗓 নতুন ব্যাচ শুরুর তথ্য", "নতুন ব্যাচ শুরুর তারিখ ও সময়সূচি জানতে WhatsApp-এ মেসেজ দিন অথবা সরাসরি শাখায় যোগাযোগ করুন।", "WhatsApp: 01949-466990"),
    ]
    notice_cards = ""
    for badge, title, body, date in notices:
        notice_cards += f"""<div class="card notice-card reveal">
          <div class="notice-icon">{I["doc"]}</div>
          <div>
            <span class="badge">{badge}</span>
            <h3>{title}</h3>
            <p>{body}</p>
            <div class="notice-date">{date}</div>
          </div>
        </div>
        """
    hours_short = "সোম–বৃহস্পতি ও শনি–রবি: সকাল ৯টা – রাত ৭টা<br>শুক্রবার: সকাল ১১টা – বিকাল ৫টা"
    return f"""{topbar()}{header("index.html")}

<main id="mainContent">
  <section class="hero">
    <div class="hero-bg" style="background-image:url('images/hero.jpg')"></div>
    <div class="hero-orb orb-1"></div>
    <div class="hero-orb orb-2"></div>
    <div class="hero-orb orb-3"></div>
    <div class="container">
      <div class="hero-content">
        <span class="hero-eyebrow">🎓 সুনামগঞ্জ শাখা · বিশ্ববিদ্যালয় ভর্তি কোচিং</span>
        <h1>স্বপ্ন দেখুন,<br>ভর্তি হোন <span class="accent grad-text">স্বপ্নের বিশ্ববিদ্যালয়ে</span></h1>
        <p class="lead">UniAid Coaching Center-এর সুনামগঞ্জ শাখায় বিজ্ঞান, মানবিক ও বাণিজ্য ইউনিটের পাশাপাশি মেডিকেল ও ইঞ্জিনিয়ারিং ভর্তি পরীক্ষার আধুনিক প্রস্তুতি — D.S. Road, Sunamganj-এ।</p>
        <div class="hero-actions">
          <a class="btn btn-accent btn-lg" href="admission.html">ভর্তি হোন {I["arrow"]}</a>
          <a class="btn btn-outline-light btn-lg" href="courses.html">কোর্সসমূহ দেখুন</a>
        </div>
        <div class="hero-chips">
          <span class="hero-chip">{I["pin"]} D.S. Road, Sunamganj</span>
          <span class="hero-chip">{I["clock"]} সকাল ৯টা – রাত ৭টা</span>
          <span class="hero-chip">{I["phone"]} 01823-079174</span>
        </div>
      </div>
    </div>
    <div class="hero-card hc-1">
      <span class="hc-icon">{I["star"]}</span>
      <div><small>Google রিভিউ</small><strong>৩.৯ / ৫ ★</strong></div>
    </div>
    <div class="hero-card hc-2">
      <span class="hc-icon">{I["users"]}</span>
      <div><small>ব্যাচ সাইজ</small><strong>ছোট ব্যাচে পড়ানো হয়</strong></div>
    </div>
    <div class="hero-wave">
      <svg viewBox="0 0 1440 70" preserveAspectRatio="none" xmlns="http://www.w3.org/2000/svg"><path d="M0,40 C240,80 480,0 720,20 C960,40 1200,70 1440,30 L1440,70 L0,70 Z" fill="#f8fafc"/></svg>
    </div>
  </section>

  <section class="stats-band">
    <div class="container stats-grid">
      <div class="stat reveal"><div class="stat-icon">{I["book"]}</div><h3><span data-count="3">0</span>টি ইউনিট</h3><p>বিজ্ঞান, মানবিক ও বাণিজ্য</p></div>
      <div class="stat reveal"><div class="stat-icon">{I["med"]}</div><h3><span data-count="2">0</span>টি বিশেষ প্রস্তুতি</h3><p>মেডিকেল ও ইঞ্জিনিয়ারিং</p></div>
      <div class="stat reveal"><div class="stat-icon">{I["clock"]}</div><h3><span data-count="7">0</span> দিন খোলা</h3><p>প্রতিদিন সকাল ৯টা – রাত ৭টা</p></div>
      <div class="stat reveal"><div class="stat-icon">{I["pin"]}</div><h3>শহরের কেন্দ্রে</h3><p>D.S. Road, Sunamganj 3000</p></div>
    </div>
  </section>

  <section class="section">
    <div class="container split">
      <div class="split-img reveal">
        <img src="images/about.jpg" alt="UniAid কোচিং সেন্টারে শিক্ষক–শিক্ষার্থী ক্লাসরুমে" loading="lazy">
        <div class="img-badge">সুনামগঞ্জে<br>বিশ্বস্ত কোচিং</div>
      </div>
      <div class="split-body reveal">
        <span class="eyebrow">আমাদের সম্পর্কে</span>
        <h2>ভর্তি পরীক্ষার প্রস্তুতি, এখন সুনামগঞ্জে</h2>
        <p>বিশ্ববিদ্যালয় ভর্তি কোচিংয়ে UniAid নামটি সারা দেশে একটি পরিচিত নাম। সুনামগঞ্জ শহরের D.S. Road-এ UniAid-এর এই শাখাটি শিক্ষার্থীদের একাডেমিক পড়াশোনা ও ভর্তি পরীক্ষার প্রস্তুতিতে নিয়মিত সহায়তা করে আসছে।</p>
        <ul class="check-list">
          <li>{I["check"]} বিজ্ঞান, মানবিক ও বাণিজ্য ইউনিটের পূর্ণাঙ্গ প্রস্তুতি</li>
          <li>{I["check"]} নিয়মিত ক্লাস, মডেল টেস্ট ও উত্তরপত্র মূল্যায়ন</li>
          <li>{I["check"]} শিক্ষার্থীদের জন্য ভর্তি কাউন্সেলিং ও দিকনির্দেশনা</li>
        </ul>
        <a class="btn btn-primary" href="about.html">আরও জানুন</a>
      </div>
    </div>
  </section>

  <section class="section section-soft">
    <div class="container">
      <div class="section-head reveal">
        <span class="eyebrow">আমাদের কোর্সসমূহ</span>
        <h2 class="section-title">কোন কোর্সে ভর্তি হতে চান?</h2>
        <p class="section-sub">প্রতিটি কোর্সে নিয়মিত ক্লাস, মডেল টেস্ট ও গোছানো নোট — ফি ও ব্যাচের বিস্তারিত জানতে কল করুন।</p>
      </div>
      <div class="grid grid-3">
        {cards}
      </div>
      <div style="text-align:center;margin-top:40px;" class="reveal">
        <a class="btn btn-primary btn-lg" href="courses.html">সব কোর্স দেখুন {I["arrow"]}</a>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="section-head reveal">
        <span class="eyebrow">কেন UniAid</span>
        <h2 class="section-title">শিক্ষার্থীরা কেন আমাদের বেছে নেয়</h2>
        <p class="section-sub">ভর্তি পরীক্ষার প্রস্তুতি মানে শুধু ক্লাস নয় — সঠিক দিকনির্দেশনা ও নিয়মিত অনুশীলন।</p>
      </div>
      <div class="grid grid-3">
        {why_cards}
      </div>
    </div>
  </section>

  <section class="section section-soft">
    <div class="container">
      <div class="section-head reveal">
        <span class="eyebrow">নোটিশ বোর্ড</span>
        <h2 class="section-title">সাম্প্রতিক নোটিশ</h2>
        <p class="section-sub">ভর্তি, পরীক্ষা ও ব্যাচ সংক্রান্ত সর্বশেষ তথ্য — নিয়মিত দেখে নিন।</p>
      </div>
      <div class="grid grid-3">
        {notice_cards}
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="section-head reveal">
        <span class="eyebrow">শিক্ষার্থীদের মতামত</span>
        <h2 class="section-title">তারা যা বলেন</h2>
        <p class="section-sub">আমাদের শিক্ষার্থী ও অভিভাবকদের কিছু অনুভূতি — সাফল্যের পথে তাদের পাশে থাকাই আমাদের আনন্দ।</p>
      </div>
      <div class="testi-slider reveal" id="testiSlider">
        <div class="testi-viewport">
          <div class="testi-track" id="testiTrack">
            <div class="testi-slide">
              <div class="testi-card">
                <div class="testi-stars">★★★★★</div>
                <p class="testi-quote">এখানে প্রতিটি বিষয় খুব সুন্দরভাবে বোঝানো হয়। মডেল টেস্টের পর ক্লাসে বিস্তারিত সমাধান হয়, যেটা প্রস্তুতিতে অনেক কাজে দেয়।</p>
                <div class="testi-person">
                  <span class="testi-avatar">ক</span>
                  <div><strong>একজন শিক্ষার্থী</strong><small>বিজ্ঞান ইউনিট প্রস্তুতি</small></div>
                </div>
              </div>
            </div>
            <div class="testi-slide">
              <div class="testi-card">
                <div class="testi-stars">★★★★★</div>
                <p class="testi-quote">ছোট ব্যাচ হওয়ায় শিক্ষকরা প্রত্যেকের দিকে খেয়াল রাখেন। প্রশ্ন করলে বিরক্ত হন না, বরং বুঝিয়ে দেন — এই পরিবেশটা সত্যিই ভালো।</p>
                <div class="testi-person">
                  <span class="testi-avatar">খ</span>
                  <div><strong>একজন শিক্ষার্থী</strong><small>মানবিক ইউনিট প্রস্তুতি</small></div>
                </div>
              </div>
            </div>
            <div class="testi-slide">
              <div class="testi-card">
                <div class="testi-stars">★★★★★</div>
                <p class="testi-quote">ফর্ম ফিলাপ আর ইউনিট বাছাই নিয়ে কাউন্সেলিং দারুণ ছিল। ভর্তি পরীক্ষার পুরো রাস্তাটা যেন অনেক সহজ হয়ে গেছে।</p>
                <div class="testi-person">
                  <span class="testi-avatar">গ</span>
                  <div><strong>একজন শিক্ষার্থী</strong><small>বাণিজ্য ইউনিট প্রস্তুতি</small></div>
                </div>
              </div>
            </div>
          </div>
        </div>
        <button class="testi-nav testi-prev" id="testiPrev" aria-label="আগের মতামত">{I["arrow"]}</button>
        <button class="testi-nav testi-next" id="testiNext" aria-label="পরের মতামত">{I["arrow"]}</button>
        <div class="testi-dots" id="testiDots">
          <button class="testi-dot active" aria-label="মতামত ১"></button>
          <button class="testi-dot" aria-label="মতামত ২"></button>
          <button class="testi-dot" aria-label="মতামত ৩"></button>
        </div>
      </div>
    </div>
  </section>

  <section class="section section-soft">
    <div class="container">
      <div class="section-head reveal">
        <span class="eyebrow">সাধারণ প্রশ্ন</span>
        <h2 class="section-title">প্রায়শই জিজ্ঞাসিত প্রশ্ন</h2>
        <p class="section-sub">ভর্তি নিয়ে যেসব প্রশ্ন সবাই করে থাকেন — উত্তরগুলো এক নজরে।</p>
      </div>
      <div style="max-width:820px;margin:0 auto;">
        <details class="faq-item reveal">
          <summary>ভর্তি হতে কী করতে হবে?</summary>
          <div class="faq-body">সরাসরি শাখায় যোগাযোগ করুন অথবা কল করুন <a href="tel:+8801823079174"><strong>01823-079174</strong></a> / <a href="tel:+8801949466990"><strong>01949-466990</strong></a> নম্বরে। পাশাপাশি আমাদের <a href="admission.html"><strong>অনলাইন ভর্তি ফরম</strong></a> পূরণ করলেও আমরা আপনার সাথে যোগাযোগ করব।</div>
        </details>
        <details class="faq-item reveal">
          <summary>কোন কোন ইউনিটের প্রস্তুতি হয়?</summary>
          <div class="faq-body">বিজ্ঞান (A), মানবিক (B) ও বাণিজ্য (C) ইউনিটের পাশাপাশি মেডিকেল, ইঞ্জিনিয়ারিং ও GST ক্লাস্টার (সিলেট অঞ্চল) — SUST-সহ আঞ্চলিক পরীক্ষার প্রস্তুতিও হয়। বিস্তারিত দেখুন <a href="courses.html"><strong>কোর্সসমূহ</strong></a> পেজে।</div>
        </details>
        <details class="faq-item reveal">
          <summary>কোর্স ফি কত?</summary>
          <div class="faq-body">ফি কোর্সভেদে ভিন্ন হয়ে থাকে এবং সময়ে সময়ে পরিবর্তিত হতে পারে। বর্তমান ফি ও কোনো সুবিধা সংক্রান্ত সঠিক তথ্যের জন্য সরাসরি কল করুন বা শাখায় আসুন।</div>
        </details>
        <details class="faq-item reveal">
          <summary>ক্লাস কোন সময়ে হয়?</summary>
          <div class="faq-body">শাখা প্রতিদিন সকাল ৯টা থেকে রাত ৭টা পর্যন্ত খোলা থাকে (শুক্রবার সকাল ১১টা থেকে বিকাল ৫টা)। ব্যাচভেদে ক্লাসের সময় আলাদা — বিস্তারিত জানতে শাখায় যোগাযোগ করুন।</div>
        </details>
        <details class="faq-item reveal">
          <summary>মডেল টেস্ট হয় কি?</summary>
          <div class="faq-body">হ্যাঁ। প্রস্তুতির অংশ হিসেবে নিয়মিত মডেল টেস্ট ও ক্লাস পরীক্ষা হয় এবং প্রতিটি পরীক্ষার ফলাফল নিয়ে ক্লাসে বিস্তারিত সমাধান ও আলোচনা করা হয়।</div>
        </details>
      </div>
    </div>
  </section>

  {cta_band()}

  <section class="section section-soft" id="contact">
    <div class="container">
      <div class="section-head reveal">
        <span class="eyebrow">যোগাযোগ</span>
        <h2 class="section-title">আমাদের খুঁজে নিন</h2>
        <p class="section-sub">সুনামগঞ্জ শহরের প্রাণকেন্দ্র D.S. Road-এ আমরা আছি আপনার পাশে।</p>
      </div>
      <div class="grid grid-3" style="margin-bottom:34px;">
        <div class="card contact-card reveal">
          <div class="card-icon">{I["pin"]}</div>
          <h3>ঠিকানা</h3>
          <p>D.S. Road, Sunamganj 3000, Bangladesh</p>
          <p><a href="https://www.google.com/maps/search/?api=1&query=25.0715601,91.4046258" target="_blank" rel="noopener" class="card-link">দিকনির্দেশনা নিন {I["arrow"]}</a></p>
        </div>
        <div class="card contact-card reveal">
          <div class="card-icon">{I["phone"]}</div>
          <h3>ফোন</h3>
          <a class="big-phone" href="tel:+8801823079174">01823-079174</a>
          <a class="big-phone" href="tel:+8801949466990">01949-466990</a>
          <a class="big-phone" href="tel:+8801742330733">01742-330733</a>
        </div>
        <div class="card contact-card reveal">
          <div class="card-icon">{I["clock"]}</div>
          <h3>খোলার সময়</h3>
          <p>{hours_short}</p>
          <p style="margin-top:8px;"><a href="contact.html" class="card-link">সম্পূর্ণ সময়সূচি দেখুন {I["arrow"]}</a></p>
        </div>
      </div>
      {map_iframe()}
    </div>
  </section>
</main>

{footer()}"""


def page_about():
    steps = [
        ("নিয়মিত ক্লাস", "প্রতিটি বিষয়ের মূল ধারণা সহজভাবে বোঝানো হয় ক্লাসে, প্রশ্নোত্তরের মাধ্যমে।", "book"),
        ("গোছানো নোট", "ক্লাসের পরে প্রতিটি টপিকের জন্য প্রস্তুত নোট ও লেকচার শিট দেওয়া হয়।", "doc"),
        ("মডেল টেস্ট", "নিয়মিত মডেল টেস্ট ও ক্লাস পরীক্ষার মাধ্যমে প্রস্তুতির স্তর যাচাই করা হয়।", "star"),
        ("ভর্তি কাউন্সেলিং", "পরীক্ষার পর ইউনিট পছন্দ, ফর্ম ফিলাপ ও ভবিষ্যৎ পরিকল্পনায় দিকনির্দেশনা দেওয়া হয়।", "bulb"),
    ]
    step_cards = ""
    for i, (t, d, icon) in enumerate(steps, 1):
        step_cards += f"""<div class="step reveal">
          <div class="step-num">{i}</div>
          <div>
            <h4>{t}</h4>
            <p>{d}</p>
          </div>
        </div>
        """
    why = [
        ("অভিজ্ঞ শিক্ষকমণ্ডলী", "একাডেমিক ও ভর্তি পরীক্ষার অভিজ্ঞতাসম্পন্ন শিক্ষকদের সরাসরি তত্ত্বাবধান।"),
        ("নিয়মিত মূল্যায়ন", "নিয়মিত পরীক্ষা ও উত্তরপত্র মূল্যায়নের মাধ্যমে শিক্ষার্থীর অগ্রগতি যাচাই।"),
        ("ছোট ব্যাচ", "ব্যক্তিগত মনোযোগ নিশ্চিত করতে ব্যাচের আকার নিয়ন্ত্রিত রাখা হয়।"),
        ("সহজলভ্য অবস্থান", "শহরের কেন্দ্রীয় সড়ক D.S. Road-এ অবস্থিত, যাতায়াত সহজ।"),
    ]
    why_cards = "".join(
        f'<div class="card reveal"><div class="card-icon">{I["check"]}</div><h3>{t}</h3><p>{d}</p></div>'
        for t, d in why
    )
    return f"""{topbar()}{header("about.html")}

<main id="mainContent">
  {page_hero("আমাদের সম্পর্কে", "UniAid Coaching Center-এর সুনামগঞ্জ শাখা — শিক্ষার্থীদের ভর্তি পরীক্ষার প্রস্তুতির বিশ্বস্ত ঠিকানা।")}

  <section class="section">
    <div class="container split">
      <div class="split-img reveal">
        <img src="images/about.jpg" alt="UniAid সুনামগঞ্জ শাখার ক্লাসরুম" loading="lazy">
        <div class="img-badge">শিক্ষার্থীদের<br>পাশে আমরা</div>
      </div>
      <div class="split-body reveal">
        <span class="eyebrow">পরিচিতি</span>
        <h2>UniAid — সুনামগঞ্জে ভর্তি প্রস্তুতির নতুন মান</h2>
        <p>বিশ্ববিদ্যালয় ভর্তি কোচিংয়ে UniAid নামটি দেশজুড়ে একটি পরিচিত নাম। এই ধারাবাহিকতায় সুনামগঞ্জ শহরের D.S. Road-এ UniAid কোচিং সেন্টারের শাখাটি স্থানীয় শিক্ষার্থীদের ভর্তি পরীক্ষার প্রস্তুতিতে সহায়তা করে আসছে।</p>
        <p>বড় শহরে না গিয়েও যেন সুনামগঞ্জের শিক্ষার্থীরা মানসম্মত ভর্তি প্রস্তুতি পায় — এই লক্ষ্যকে সামনে রেখেই শাখাটি পরিচালিত হয়। এখানে শিক্ষার্থীদের একাডেমিক পড়াশোনা, মডেল টেস্ট ও ভর্তি সংক্রান্ত কাউন্সেলিং — সবকিছুর সমন্বিত ব্যবস্থা রয়েছে।</p>
        <ul class="check-list">
          <li>{I["check"]} বিজ্ঞান, মানবিক ও বাণিজ্য ইউনিটের প্রস্তুতি</li>
          <li>{I["check"]} মেডিকেল ও ইঞ্জিনিয়ারিং ভর্তি পরীক্ষার প্রস্তুতি</li>
          <li>{I["check"]} GST ক্লাস্টারসহ আঞ্চলিক পরীক্ষার প্রস্তুতি</li>
        </ul>
      </div>
    </div>
  </section>

  <section class="section section-soft">
    <div class="container">
      <div class="section-head reveal">
        <span class="eyebrow">আমাদের লক্ষ্য</span>
        <h2 class="section-title">প্রতিটি শিক্ষার্থীর স্বপ্নপূরণে</h2>
        <p class="section-sub">আমরা বিশ্বাস করি, সঠিক দিকনির্দেশনা ও নিয়মিত অনুশীলন থাকলে যেকোনো শিক্ষার্থী তার যোগ্যতাকে কাজে লাগিয়ে সফল হতে পারে।</p>
      </div>
      <div class="grid grid-3">
        <div class="card reveal">
          <div class="card-icon">{I["bulb"]}</div>
          <h3>সঠিক প্রস্তুতি</h3>
          <p>প্রতিটি ইউনিটের সিলেবাস অনুযায়ী পরিকল্পিত ক্লাস ও নিয়মিত মডেল টেস্টের মাধ্যমে প্রস্তুতি এগিয়ে নেওয়া হয়।</p>
        </div>
        <div class="card reveal">
          <div class="card-icon">{I["users"]}</div>
          <h3>ব্যক্তিগত মনোযোগ</h3>
          <p>ছোট ব্যাচ ও নিয়মিত ফলাফল বিশ্লেষণের মাধ্যমে প্রতিটি শিক্ষার্থীর দুর্বলতা চিহ্নিত করে সমাধানে কাজ করা হয়।</p>
        </div>
        <div class="card reveal">
          <div class="card-icon">{I["pin"]}</div>
          <h3>সবার কাছে সহজলভ্য</h3>
          <p>সুনামগঞ্জ শহরের কেন্দ্রে অবস্থিত বলে জেলা ও উপজেলার শিক্ষার্থীদের জন্য যাতায়াত সহজ এবং ব্যয় সাশ্রয়ী।</p>
        </div>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="section-head reveal">
        <span class="eyebrow">আমাদের পদ্ধতি</span>
        <h2 class="section-title">যেভাবে প্রস্তুতি এগিয়ে চলে</h2>
        <p class="section-sub">ক্লাস থেকে কাউন্সেলিং — চারটি ধাপে সম্পূর্ণ প্রস্তুতি।</p>
      </div>
      <div class="grid grid-2">
        {step_cards}
      </div>
    </div>
  </section>

  <section class="section section-soft">
    <div class="container">
      <div class="section-head reveal">
        <span class="eyebrow">কেন আমরা</span>
        <h2 class="section-title">যা আমাদের আলাদা করে</h2>
      </div>
      <div class="grid grid-4">
        {why_cards}
      </div>
    </div>
  </section>

  {cta_band()}
</main>

{footer()}"""


def page_courses():
    courses = [
        ("বিজ্ঞান ইউনিট (A ইউনিট)", "বিজ্ঞান বিভাগের শিক্ষার্থীদের জন্য বিশ্ববিদ্যালয়ের বিজ্ঞান ইউনিটের ভর্তি পরীক্ষার পূর্ণাঙ্গ প্রস্তুতি। পদার্থ, রসায়ন, গণিত ও জীববিজ্ঞান — প্রতিটি বিষয়ে ভিত্তি থেকে উচ্চতর স্তর পর্যন্ত ক্লাস হয়।",
         ["পদার্থ, রসায়ন, গণিত, জীববিজ্ঞান ও ইংরেজিতে নিয়মিত ক্লাস", "সাপ্তাহিক মডেল টেস্ট ও বিস্তারিত সমাধান", "দুর্বল শিক্ষার্থীদের জন্য বিশেষ যত্ন"], "DU · জাতীয় বিশ্ববিদ্যালয় · অন্যান্য"),
        ("মানবিক ইউনিট (B ইউনিট)", "মানবিক ইউনিটের পরীক্ষার সিলেবাস অনুযায়ী কৌশলী প্রস্তুতি। সমাজবিজ্ঞান, ইতিহাস, বাংলা, ইংরেজি ও সাধারণ জ্ঞানে শক্ত ভিত্তি গড়ে তোলা হয়।",
         ["সিলেবাসভিত্তিক ক্লাস ও গোছানো নোট", "লিখিত উত্তর লেখার কৌশল অনুশীলন", "নিয়মিত মডেল টেস্ট ও ফলাফল বিশ্লেষণ"], "DU · জাতীয় বিশ্ববিদ্যালয় · অন্যান্য"),
        ("বাণিজ্য ইউনিট (C ইউনিট)", "বাণিজ্য বিভাগের শিক্ষার্থীদের জন্য হিসাববিজ্ঞান, ফিন্যান্স, ব্যবস্থাপনা ও সাধারণ জ্ঞানের সমন্বিত প্রস্তুতি। গাণিতিক দক্ষতার ওপর বিশেষ জোর দেওয়া হয়।",
         ["প্রতিটি বিষয়ে আলাদা নিয়মিত ক্লাস", "গাণিতিক সমস্যা সমাধানের নিয়মিত অনুশীলন", "মডেল টেস্ট ও উত্তরপত্র মূল্যায়ন"], "DU · জাতীয় বিশ্ববিদ্যালয় · অন্যান্য"),
        ("মেডিকেল ভর্তি প্রস্তুতি", "MBBS ও ডেন্টাল ভর্তি পরীক্ষার প্রস্তুতির জন্য পদার্থ, রসায়ন ও জীববিজ্ঞানে নিবিড় ও গভীর ক্লাস। মেডিকেল ভর্তি পরীক্ষার মান অনুযায়ী নিয়মিত মডেল টেস্ট হয়।",
         ["জীববিজ্ঞান ও রসায়নে বিশেষ নিবিড় ক্লাস", "মেডিকেল স্ট্যান্ডার্ডের মডেল টেস্ট", "শেষ মুহূর্তের রিভিশন পরিকল্পনা"], "MBBS · BDS · মেডিকেল কলেজ"),
        ("ইঞ্জিনিয়ারিং ভর্তি প্রস্তুতি", "প্রকৌশল বিশ্ববিদ্যালয় ও দেশের বিশ্ববিদ্যালয়গুলোর প্রকৌশল অনুষদের ভর্তি পরীক্ষার জন্য গণিত ও পদার্থে নিবিড় প্রস্তুতি। সমস্যা সমাধানের কৌশলের ওপর জোর দেওয়া হয়।",
         ["গণিতে কৌশলভিত্তিক অনুশীলন", "পদার্থে সমস্যা সমাধানের পদ্ধতি", "নিয়মিত টেস্ট ও দিকনির্দেশনা"], "প্রকৌশল অনুষদ · BUET · KUET · CUET · RUET"),
        ("GST ক্লাস্টার (সিলেট অঞ্চল)", "সিলেট বিভাগের শিক্ষার্থীদের জন্য GST ক্লাস্টার ভর্তি পরীক্ষার সমন্বিত প্রস্তুতি — SUST-সহ আঞ্চলিক বিশ্ববিদ্যালয়ের পরীক্ষার সিলেবাস অনুযায়ী।",
         ["ক্লাস্টার সিলেবাস অনুযায়ী ক্লাস", "প্রতিটি ইউনিটের সমন্বিত প্রস্তুতি", "নিয়মিত মডেল টেস্ট ও রেজাল্ট বিশ্লেষণ"], "SUST · GST ক্লাস্টার"),
    ]
    cards = ""
    for i, (name, desc, feats, tags) in enumerate(courses, 1):
        ft = "".join(f"<li>{f}</li>" for f in feats)
        cards += f"""<div class="card course-card reveal" id="course-{i}">
          <div class="card-icon">{I["book"]}</div>
          <h3>{name}</h3>
          <div class="course-tags"><span class="tag">নিয়মিত ক্লাস</span><span class="tag">মডেল টেস্ট</span><span class="tag">নোট সরবরাহ</span></div>
          <p>{desc}</p>
          <ul class="features">{ft}</ul>
          <p style="font-size:13.5px;color:var(--accent-strong);font-weight:700;margin-bottom:14px;">টার্গেট: {tags}</p>
          <div style="display:flex;gap:10px;flex-wrap:wrap;">
            <a class="btn btn-primary btn-sm" href="admission.html">ভর্তি হোন</a>
            <a class="btn btn-outline btn-sm" href="tel:+8801823079174">ফি জানতে কল করুন</a>
          </div>
        </div>
        """
    steps = [
        ("ফোন করুন বা শাখায় আসুন", "01823-079174 / 01949-466990 নম্বরে কল করুন অথবা D.S. Road-এর শাখায় সরাসরি আসুন।"),
        ("ফি ও ব্যাচ জানুন", "কোর্স ফি, ব্যাচের সময়সূচি ও ক্লাস রুটিন বিস্তারিত জেনে নিন।"),
        ("ভর্তি সম্পন্ন করুন", "প্রয়োজনীয় তথ্য দিয়ে ভর্তি সম্পন্ন করুন — অনলাইন ফরম বা সরাসরি শাখায়।"),
        ("ক্লাস শুরু করুন", "নির্ধারিত ব্যাচে ক্লাস শুরু করুন — সাথে পাবেন নোট, গাইড ও নিয়মিত মডেল টেস্টের সুবিধা।"),
    ]
    step_html = ""
    for i, (t, d) in enumerate(steps, 1):
        step_html += f"""<div class="step reveal">
          <div class="step-num">{i}</div>
          <div><h4>{t}</h4><p>{d}</p></div>
        </div>
        """
    faqs = [
        ("ভর্তি হতে কী করতে হবে?", "সরাসরি শাখায় যোগাযোগ করুন অথবা কল করুন 01823-079174 / 01949-466990 নম্বরে। পাশাপাশি আমাদের অনলাইন ভর্তি ফরম পূরণ করলেও আমরা আপনার সাথে যোগাযোগ করব।"),
        ("কোর্স ফি কত?", "ফি কোর্সভেদে ভিন্ন হয়ে থাকে এবং সময়ে সময়ে পরিবর্তিত হতে পারে। বর্তমান ফি ও কোনো ছাড় বা সুবিধা সংক্রান্ত সঠিক তথ্যের জন্য সরাসরি কল করুন বা শাখায় আসুন।"),
        ("ক্লাস কোন সময়ে হয়?", "শাখা প্রতিদিন সকাল ৯টা থেকে রাত ৭টা পর্যন্ত খোলা থাকে (শুক্রবার সকাল ১১টা থেকে বিকাল ৫টা)। ব্যাচভেদে ক্লাসের সময় আলাদা — বিস্তারিত জানতে শাখায় যোগাযোগ করুন।"),
        ("মডেল টেস্ট হয় কি?", "হ্যাঁ। প্রস্তুতির অংশ হিসেবে নিয়মিত মডেল টেস্ট ও ক্লাস পরীক্ষা হয় এবং প্রতিটি পরীক্ষার ফলাফল নিয়ে ক্লাসে বিস্তারিত সমাধান ও আলোচনা করা হয়।"),
    ]
    faq_html = ""
    for q, a in faqs:
        faq_html += f"""<details class="faq-item reveal">
          <summary>{q}</summary>
          <div class="faq-body">{a}</div>
        </details>
        """
    return f"""{topbar()}{header("courses.html")}

<main id="mainContent">
  {page_hero("কোর্সসমূহ", "বিজ্ঞান, মানবিক, বাণিজ্য ইউনিটসহ মেডিকেল, ইঞ্জিনিয়ারিং ও GST ক্লাস্টারের ভর্তি প্রস্তুতি — সব এক ছাদের নিচে।")}

  <section class="section">
    <div class="container">
      <div class="grid grid-2">
        {cards}
      </div>
      <div class="result-note reveal" style="margin-top:44px;">
        <h3>ফি ও ব্যাচ সংক্রান্ত তথ্য</h3>
        <p>কোর্স ফি ও ব্যাচের সময়সূচি সময়ে সময়ে পরিবর্তিত হতে পারে। সর্বশেষ তথ্যের জন্য সরাসরি কল করুন: <strong>01823-079174</strong> অথবা WhatsApp: <strong>01949-466990</strong>।</p>
      </div>
    </div>
  </section>

  <section class="section section-soft">
    <div class="container">
      <div class="section-head reveal">
        <span class="eyebrow">ভর্তি প্রক্রিয়া</span>
        <h2 class="section-title">৪টি সহজ ধাপে ভর্তি</h2>
        <p class="section-sub">কোনো জটিলতা নেই — ফোন করলেই শুরু।</p>
      </div>
      <div class="grid grid-4">
        {step_html}
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="section-head reveal">
        <span class="eyebrow">সাধারণ প্রশ্ন</span>
        <h2 class="section-title">প্রায়শই জিজ্ঞাসিত প্রশ্ন</h2>
      </div>
      <div style="max-width:820px;margin:0 auto;">
        {faq_html}
      </div>
    </div>
  </section>

  {cta_band()}
</main>

{footer()}"""


def page_admission():
    steps = [
        ("যোগাযোগ করুন", "কল করুন 01823-079174 / 01949-466990 নম্বরে অথবা নিচের অনলাইন ফরমটি পূরণ করুন।"),
        ("তথ্য ও ফি জেনে নিন", "কোর্স, ফি, ব্যাচের সময়সূচি ও ক্লাস রুটিন — সবকিছু বিস্তারিত জানুন।"),
        ("ভর্তি নিশ্চিত করুন", "প্রয়োজনীয় তথ্য দিয়ে ভর্তি সম্পন্ন করুন। ভর্তির পর পাবেন নোট, গাইড ও মডেল টেস্টের সুবিধা।"),
    ]
    step_html = ""
    for i, (t, d) in enumerate(steps, 1):
        step_html += f"""<div class="step reveal">
          <div class="step-num">{i}</div>
          <div><h4>{t}</h4><p>{d}</p></div>
        </div>
        """
    phones = "".join(
        f'<a class="btn btn-outline btn-sm" href="tel:{tel}">{num}</a> ' for num, tel in PHONES
    )
    course_options = ["বিজ্ঞান ইউনিট (A ইউনিট)", "মানবিক ইউনিট (B ইউনিট)", "বাণিজ্য ইউনিট (C ইউনিট)", "মেডিকেল ভর্তি প্রস্তুতি", "ইঞ্জিনিয়ারিং ভর্তি প্রস্তুতি", "GST ক্লাস্টার (সিলেট অঞ্চল)", "অন্যান্য"]
    opts = "".join(f"<option value='{c}'>{c}</option>" for c in course_options)
    return f"""{topbar()}{header("admission.html")}

<main id="mainContent">
  {page_hero("ভর্তি", "অনলাইন ফরম পূরণ করুন বা সরাসরি কল করে ভর্তি নিশ্চিত করুন — আমরা আপনার পাশে আছি।")}

  <section class="section">
    <div class="container split">
      <div>
        <div class="section-head" style="text-align:left;margin:0 0 34px;">
          <span class="eyebrow" style="justify-content:flex-start;">ভর্তি প্রক্রিয়া</span>
          <h2 class="section-title">কীভাবে ভর্তি হবেন</h2>
        </div>
        <div class="step-list">
          {step_html}
        </div>
        <div class="card contact-card reveal" style="margin-top:26px;text-align:left;">
          <h3 style="margin-bottom:12px;">সরাসরি যোগাযোগ</h3>
          <p style="margin-bottom:14px;">ভর্তি, ফি ও ব্যাচ সংক্রান্ত যেকোনো প্রশ্নে সরাসরি কথা বলুন:</p>
          <div style="display:flex;gap:10px;flex-wrap:wrap;">{phones}</div>
          <p style="margin-top:14px;"><a class="btn btn-whatsapp btn-sm" href="https://wa.me/{WA}" target="_blank" rel="noopener">{I["wa"]} WhatsApp-এ মেসেজ দিন</a></p>
        </div>
      </div>
      <div>
        <form class="form-card reveal" id="admissionForm" data-wa="{WA}">
          <h3>অনলাইন ভর্তি ফরম</h3>
          <p>ফরমটি পূরণ করলে তথ্যসহ আমাদের WhatsApp-এ চলে যাবে — পাঠিয়ে দিন, আমরা যোগাযোগ করব।</p>
          <div class="form-group">
            <label for="fName">শিক্ষার্থীর নাম <span class="req">*</span></label>
            <input type="text" id="fName" name="name" placeholder="যেমন: রাফি আহমেদ" required autocomplete="name">
          </div>
          <div class="form-group">
            <label for="fPhone">মোবাইল নম্বর <span class="req">*</span></label>
            <input type="tel" id="fPhone" name="phone" placeholder="01XXXXXXXXX" required pattern="01[0-9]{9}" title="সঠিক ১১ ডিজিটের মোবাইল নম্বর দিন" autocomplete="tel">
          </div>
          <div class="form-group">
            <label for="fCourse">কোন কোর্সে ভর্তি হতে চান?</label>
            <select id="fCourse" name="course">
              <option value="">— নির্বাচন করুন —</option>
              {opts}
            </select>
          </div>
          <div class="form-group">
            <label for="fClass">বর্তমান শ্রেণি / বিষয়</label>
            <input type="text" id="fClass" name="class" placeholder="যেমন: HSC ১ম বর্ষ, বিজ্ঞান">
          </div>
          <div class="form-group">
            <label for="fMsg">আপনার বার্তা</label>
            <textarea id="fMsg" name="message" placeholder="কোনো প্রশ্ন বা তথ্য থাকলে লিখুন..."></textarea>
          </div>
          <button type="submit" class="btn btn-primary btn-lg" style="width:100%;">{I["wa"]} WhatsApp-এ পাঠিয়ে দিন</button>
          <p class="form-note">অথবা সরাসরি কল করুন: <a href="tel:+8801823079174"><strong>01823-079174</strong></a></p>
        </form>
      </div>
    </div>
  </section>

  {cta_band()}
</main>

{footer()}"""


def page_results():
    steps = [
        ("সিলেবাস অনুযায়ী ক্লাস", "প্রতিটি ইউনিটের সিলেবাস ও বিগত বছরের প্রশ্ন বিশ্লেষণ করে ক্লাস পরিচালিত হয়।", "book"),
        ("নিয়মিত মডেল টেস্ট", "মডেল টেস্টের মাধ্যমে পরীক্ষার পরিবেশে নিজেকে যাচাই করার সুযোগ।", "doc"),
        ("ফলাফল বিশ্লেষণ", "প্রতিটি টেস্টের ফলাফল নিয়ে আলোচনা, দুর্বলতা চিহ্নিত ও সমাধান।", "star"),
        ("কাউন্সেলিং", "পরীক্ষার আগে ও পরে — ইউনিট পছন্দ থেকে ফর্ম ফিলাপ, সব ধাপে দিকনির্দেশনা।", "bulb"),
    ]
    step_cards = ""
    for i, (t, d, icon) in enumerate(steps, 1):
        step_cards += f"""<div class="step reveal">
          <div class="step-num">{i}</div>
          <div><h4>{t}</h4><p>{d}</p></div>
        </div>
        """
    return f"""{topbar()}{header("results.html")}

<main id="mainContent">
  {page_hero("সাফল্য ও অর্জন", "সঠিক প্রস্তুতিই সাফল্যের চাবিকাঠি — UniAid সুনামগঞ্জ শাখায় সেটাই নিশ্চিত করার চেষ্টা করা হয়।")}

  <section class="section">
    <div class="container">
      <div class="section-head reveal">
        <span class="eyebrow">আমাদের বিশ্বাস</span>
        <h2 class="section-title">প্রতিটি শিক্ষার্থীর সাফল্যই আমাদের লক্ষ্য</h2>
        <p class="section-sub">ভর্তি পরীক্ষার প্রস্তুতি মানে শুধু পড়া নয় — সঠিক কৌশল, নিয়মিত অনুশীলন ও মানসিক প্রস্তুতিও সমান গুরুত্বপূর্ণ।</p>
      </div>
      <div class="grid grid-2">
        {step_cards}
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container split">
      <div>
        <div class="result-showcase reveal">
          <img src="images/success.jpg" alt="UniAid শিক্ষার্থীদের সাফল্য উদযাপন" loading="lazy">
          <div class="rs-cap">
            <h3>সাফল্য শুধু পরীক্ষার ফল নয়</h3>
            <p>প্রতিটি শিক্ষার্থীর আত্মবিশ্বাস, নিয়মিত অনুশীলন আর সঠিক দিকনির্দেশনা — এই তিনটিই আমাদের কাছে সাফল্যের অঙ্গ।</p>
          </div>
        </div>
      </div>
      <div>
        <div class="achieve-grid">
          <div class="achieve-card reveal">
            <span class="achieve-icon">{I["book"]}</span>
            <div><h3>সিলেবাসভিত্তিক ক্লাস</h3><p>প্রতিটি ইউনিটের সিলেবাস ও বিগত বছরের প্রশ্ন বিশ্লেষণ করে ক্লাস পরিচালিত হয়।</p></div>
          </div>
          <div class="achieve-card reveal">
            <span class="achieve-icon">{I["doc"]}</span>
            <div><h3>নিয়মিত মডেল টেস্ট</h3><p>পরীক্ষার প্রকৃত পরিবেশে নিজেকে যাচাই করার সুযোগ পায় প্রতিটি শিক্ষার্থী।</p></div>
          </div>
          <div class="achieve-card reveal">
            <span class="achieve-icon">{I["star"]}</span>
            <div><h3>ফলাফল বিশ্লেষণ</h3><p>প্রতিটি টেস্টের ফলাফল নিয়ে আলোচনা, দুর্বলতা চিহ্নিত ও দ্রুত সমাধান।</p></div>
          </div>
          <div class="achieve-card reveal">
            <span class="achieve-icon">{I["bulb"]}</span>
            <div><h3>ভর্তি কাউন্সেলিং</h3><p>ইউনিট পছন্দ থেকে ফর্ম ফিলাপ — প্রতিটি ধাপে পাশে থাকে আমাদের শিক্ষকরা।</p></div>
          </div>
        </div>
      </div>
    </div>
  </section>

  <section class="section section-soft">
    <div class="container">
      <div class="result-note reveal">
        <h3>🎉 শিক্ষার্থীদের সাফল্যের তালিকা শীঘ্রই</h3>
        <p>আমাদের শিক্ষার্থীদের ভর্তি সাফল্যের বিস্তারিত তালিকা এই পেজে শীঘ্রই প্রকাশ করা হবে। ততক্ষণে যেকোনো তথ্যের জন্য আমাদের সাথে যোগাযোগ করুন — আপনার সাফল্যের গল্পই হবে আমাদের সেরা পরিচয়।</p>
        <div class="cta-actions" style="margin-top:22px;">
          <a class="btn btn-primary" href="tel:+8801823079174">{I["phone"]} কল করুন</a>
          <a class="btn btn-whatsapp" href="https://wa.me/{WA}" target="_blank" rel="noopener">WhatsApp</a>
        </div>
      </div>
    </div>
  </section>

  <section class="quote-band">
    <div class="container">
      <blockquote>"সফলতা আকস্মিক নয় — এটি কঠোর পরিশ্রম, নিয়মিত অনুশীলন আর সঠিক দিকনির্দেশনারই ফল।"</blockquote>
      <cite>— UniAid Coaching Center, Sunamganj Branch</cite>
    </div>
  </section>

  {cta_band()}
</main>

{footer()}"""


def page_gallery():
    items = [
        ("images/gallery-1.jpg", "শ্রেণিকক্ষে ইন্টারঅ্যাকটিভ ক্লাস"),
        ("images/gallery-2.jpg", "সেমিনার ও ওয়ার্কশপ"),
        ("images/gallery-3.jpg", "গ্রুপ স্টাডি ও পড়াশোনার পরিবেশ"),
        ("images/gallery-4.jpg", "মডেল টেস্ট চলাকালীন"),
        ("images/gallery-5.jpg", "সাফল্যের আনন্দ ভাগাভাগি"),
        ("images/gallery-6.jpg", "কোচিং সেন্টারের রিসেপশন"),
        ("images/gallery-7.jpg", "ক্লাস টেস্টে মনোযোগী শিক্ষার্থী"),
        ("images/about.jpg", "শিক্ষক–শিক্ষার্থীর নিবিড় ক্লাস"),
    ]
    grid = ""
    for src, cap in items:
        grid += f"""<figure class="gallery-item reveal" data-lightbox>
          <img src="{src}" alt="{cap}" loading="lazy">
          <span class="zoom">{I["star"]}</span>
          <figcaption class="gallery-cap">{cap}</figcaption>
        </figure>
        """
    return f"""{topbar()}{header("gallery.html")}

<main id="mainContent">
  {page_hero("গ্যালারি", "ক্লাসরুম, সেমিনার, মডেল টেস্ট ও শিক্ষার্থীদের নানা মুহূর্তের কিছু ছবি।")}

  <section class="section">
    <div class="container">
      <div class="gallery-grid">
        {grid}
      </div>
      <p style="text-align:center;color:var(--muted);margin-top:34px;" class="reveal">
        আরও ছবি ও ইভেন্ট আপডেট পেতে আমাদের <a href="{FB}" target="_blank" rel="noopener"><strong>ফেসবুক পেজ</strong></a> ফলো করুন।
      </p>
    </div>
  </section>

  {cta_band()}
</main>

{footer()}"""


def page_contact():
    phones = "".join(
        f'<p><a class="big-phone" href="tel:{tel}">{num}</a></p>' for num, tel in PHONES
    )
    hours_rows = ""
    for i, (day, hrs) in enumerate(HOURS):
        hours_rows += f'<tr data-day="{DAY_KEYS[i]}"><td>{day}</td><td>{hrs}</td></tr>\n          '
    return f"""{topbar()}{header("contact.html")}

<main id="mainContent">
  {page_hero("যোগাযোগ", "ঠিকানা, ফোন, খোলার সময় ও ম্যাপ — যেকোনো প্রয়োজনে আমাদের খুঁজে নিন।")}

  <section class="section">
    <div class="container">
      <div class="grid grid-3" style="margin-bottom:34px;">
        <div class="card contact-card reveal">
          <div class="card-icon">{I["pin"]}</div>
          <h3>ঠিকানা</h3>
          <p>UniAid Coaching Center,<br>Sunamganj Branch<br>D.S. Road, Sunamganj 3000,<br>Bangladesh</p>
          <p style="margin-top:12px;"><a class="card-link" href="https://www.google.com/maps/search/?api=1&query=25.0715601,91.4046258" target="_blank" rel="noopener">Google Maps-এ খুলুন {I["arrow"]}</a></p>
        </div>
        <div class="card contact-card reveal">
          <div class="card-icon">{I["phone"]}</div>
          <h3>ফোন / WhatsApp</h3>
          {phones}
          <p style="margin-top:10px;"><a class="btn btn-whatsapp btn-sm" href="https://wa.me/{WA}" target="_blank" rel="noopener">{I["wa"]} WhatsApp-এ মেসেজ দিন</a></p>
        </div>
        <div class="card contact-card reveal">
          <div class="card-icon">{I["clock"]}</div>
          <h3>খোলার সময়</h3>
          <p>শাখা প্রতিদিন খোলা থাকে।<br>সোম–বৃহস্পতি ও শনি–রবি: সকাল ৯টা – রাত ৭টা<br>শুক্রবার: সকাল ১১টা – বিকাল ৫টা</p>
        </div>
      </div>

      <div class="split" style="margin-bottom:34px;">
        <div class="card reveal">
          <h3 style="color:var(--primary-deep);margin-bottom:14px;">সাপ্তাহিক সময়সূচি</h3>
          <table class="hours-table">
            {hours_rows}
          </table>
          <p style="font-size:13px;color:var(--muted);margin-top:14px;" id="todayRow">* আজকের দিনটি হলুদ রঙে চিহ্নিত।</p>
        </div>
        <div class="card reveal">
          <h3 style="color:var(--primary-deep);margin-bottom:14px;">ভিজিট করুন</h3>
          <p>সরাসরি শাখায় এসে ভর্তি, কোর্স, ফি ও ব্যাচ সংক্রান্ত বিস্তারিত জেনে নিতে পারেন। সুনামগঞ্জ শহরের D.S. Road-এ আমাদের অবস্থান — যেকোনো স্থান থেকে সহজেই পৌঁছানো যায়।</p>
          <ul class="check-list" style="margin-top:14px;">
            <li>{I["check"]} ভর্তি ও ফি সংক্রান্ত তথ্য</li>
            <li>{I["check"]} ক্লাস রুম ও পরিবেশ দেখে নেওয়া</li>
            <li>{I["check"]} শিক্ষকদের সাথে সরাসরি কথা বলা</li>
          </ul>
        </div>
      </div>

      {map_iframe()}
    </div>
  </section>

  {cta_band()}
</main>

{footer()}"""


def page_404():
    return f"""{topbar()}{header("")}

<main id="mainContent">
  <section class="notfound container">
    <div class="big">404</div>
    <h1>পেজটি পাওয়া যায়নি</h1>
    <p>আপনি যে পেজটি খুঁজছেন সেটি সরানো হয়েছে বা নেই। হোম পেজে ফিরে যান।</p>
    <a class="btn btn-primary btn-lg" href="index.html">হোম পেজে ফিরুন {I["arrow"]}</a>
  </section>
</main>

{footer()}"""


# ---------------------------------------------------------------- build
PAGES = {
    "index.html": (page_index, "UniAid Coaching Center, Sunamganj Branch | বিশ্ববিদ্যালয় ভর্তি কোচিং", "UniAid Coaching Center, Sunamganj Branch-এর ভর্তি, কোর্স, ক্লাস রুটিন, নোটিশ ও যোগাযোগের তথ্য। D.S. Road, Sunamganj 3000।"),
    "about.html": (page_about, "আমাদের সম্পর্কে | UniAid Coaching Center, Sunamganj", "UniAid Coaching Center-এর সুনামগঞ্জ শাখার পরিচিতি, লক্ষ্য ও শিক্ষাদান পদ্ধতি সম্পর্কে জানুন। D.S. Road, Sunamganj।"),
    "courses.html": (page_courses, "কোর্সসমূহ | UniAid Coaching Center, Sunamganj", "বিজ্ঞান, মানবিক ও বাণিজ্য ইউনিটসহ মেডিকেল, ইঞ্জিনিয়ারিং ও GST ক্লাস্টার ভর্তি প্রস্তুতি — UniAid সুনামগঞ্জ শাখা।"),
    "admission.html": (page_admission, "ভর্তি | UniAid Coaching Center, Sunamganj", "UniAid সুনামগঞ্জ শাখায় অনলাইন ভর্তি ফরম পূরণ করুন বা সরাসরি কল করে ভর্তি নিশ্চিত করুন।"),
    "results.html": (page_results, "সাফল্য ও অর্জন | UniAid Coaching Center, Sunamganj", "UniAid সুনামগঞ্জ শাখার প্রস্তুতি পদ্ধতি ও শিক্ষার্থীদের সাফল্য সম্পর্কে জানুন।"),
    "gallery.html": (page_gallery, "গ্যালারি | UniAid Coaching Center, Sunamganj", "UniAid সুনামগঞ্জ শাখার ক্লাসরুম, সেমিনার, মডেল টেস্ট ও শিক্ষার্থীদের মুহূর্তের ছবি।"),
    "contact.html": (page_contact, "যোগাযোগ | UniAid Coaching Center, Sunamganj", "UniAid Coaching Center, Sunamganj Branch — D.S. Road, Sunamganj 3000। ফোন: 01823-079174, 01949-466990, 01742-330733।"),
    "404.html": (page_404, "পেজটি পাওয়া যায়নি | UniAid Coaching Center, Sunamganj", "404 — পেজটি খুঁজে পাওয়া যায়নি। UniAid Coaching Center, Sunamganj Branch-এর হোম পেজে ফিরে যান।"),
}

if __name__ == "__main__":
    BASE_URL = "https://uniaid-sunamganj.vercel.app"
    for fname, (fn, title, desc) in PAGES.items():
        canon = BASE_URL + ("/" if fname == "index.html" else "/" + fname)
        html = head(title, desc, canon) + fn()
        path = os.path.join(BASE, fname)
        with open(path, "w", encoding="utf-8") as f:
            f.write(html)
        print(f"✔ {fname}  ({len(html)} chars)")
    print("Build complete.")
