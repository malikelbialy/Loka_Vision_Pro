"""Shared pieces of every page on the Loka Vision Pro site: <head>, the dock, the footer and small
helpers for commands and callouts. build.py writes the pages; edit the content in the page modules."""

from html import escape

SITE = "https://malikelbialy.github.io/Loka_Vision_Pro/"
RELEASE = "https://github.com/malikelbialy/Loka_Vision_Pro/releases"
ZIP_ARM64 = RELEASE + "/latest/download/Loka_Vision_Pro-arm64.zip"
ZIP_ARMV7 = RELEASE + "/latest/download/Loka_Vision_Pro-armv7.zip"
APK_ARM64 = RELEASE + "/latest/download/Loka_Vision_Pro-arm64.apk"
APK_ARMV7 = RELEASE + "/latest/download/Loka_Vision_Pro-armv7.apk"
HANDS_APK = RELEASE + "/latest/download/Loka_Hands.apk"
IPA = RELEASE + "/download/ios/Loka_Vision_Pro-iOS.ipa"
MAIL = "mr.malikelbialy@gmail.com"

SHIZUKU_CMD = ".\\adb shell 'p=$(pm path moe.shizuku.privileged.api | head -n 1); $(dirname ${p#package:})/lib/*/libshizuku.so'"
LOG_CMD = '.\\adb logcat -d > "$HOME\\Desktop\\loka-log.txt"'

# Simple 24px line icons, drawn for this site so every glyph has the same stroke and corners.
_ICON = {
    "home": '<path d="M4 10.5 12 4l8 6.5V20a1 1 0 0 1-1 1h-5v-6h-4v6H5a1 1 0 0 1-1-1z"/>',
    "download": '<path d="M12 4v11m0 0-4.5-4.5M12 15l4.5-4.5M5 20h14"/>',
    "android": '<path d="M6 17V11a6 6 0 0 1 12 0v6a1 1 0 0 1-1 1H7a1 1 0 0 1-1-1zM8 5.5 6.8 3.8M16 5.5l1.2-1.7"/><circle cx="9.5" cy="9.5" r=".6" fill="currentColor"/><circle cx="14.5" cy="9.5" r=".6" fill="currentColor"/><path d="M6 13h12"/>',
    "phone": '<rect x="6.5" y="2.5" width="11" height="19" rx="2.5"/><path d="M10.5 5.5h3M11 18.5h2"/>',
    "list": '<path d="M9 6h11M9 12h11M9 18h11M4.5 6h.01M4.5 12h.01M4.5 18h.01"/>',
    "help": '<circle cx="12" cy="12" r="9"/><path d="M9.6 9.3a2.5 2.5 0 0 1 4.8.9c0 1.7-2.4 2.2-2.4 3.8M12 17h.01"/>',
    "arrow": '<path d="M5 12h14m0 0-5-5m5 5-5 5"/>',
    "info": '<circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/>',
    "warn": '<path d="M12 4 2.8 19.5h18.4z"/><path d="M12 10v4.5M12 17h.01"/>',
    "eye": '<path d="M2.5 12S6 5.5 12 5.5 21.5 12 21.5 12 18 18.5 12 18.5 2.5 12 2.5 12z"/><circle cx="12" cy="12" r="3"/>',
    "hand": '<path d="M8 13V5.5a1.5 1.5 0 0 1 3 0V11m0-6.5a1.5 1.5 0 0 1 3 0V11m0-4.5a1.5 1.5 0 0 1 3 0V14a7 7 0 0 1-7 7h-.6a6 6 0 0 1-4.7-2.3L3.4 16a1.6 1.6 0 0 1 2.4-2.1L8 16"/>',
    "window": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 9h18"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.6 3.7 5.6 3.7 9s-1.2 6.4-3.7 9c-2.5-2.6-3.7-5.6-3.7-9S9.5 5.6 12 3z"/>',
    "people": '<circle cx="9" cy="8" r="3.2"/><path d="M3 20a6 6 0 0 1 12 0M16 4.8a3.2 3.2 0 0 1 0 6.4M18 14.2A6 6 0 0 1 21 20"/>',
    "play": '<rect x="3" y="5" width="18" height="14" rx="3"/><path d="m10 9 5 3-5 3z"/>',
    "cube": '<path d="M12 3 20 7.5v9L12 21l-8-4.5v-9z"/><path d="M4 7.5 12 12l8-4.5M12 12v9"/>',
    "game": '<path d="M7 8h10a4 4 0 0 1 4 4.2l-.4 3.6a2.3 2.3 0 0 1-4 1.2L15 15H9l-1.6 2a2.3 2.3 0 0 1-4-1.2L3 12.2A4 4 0 0 1 7 8z"/><path d="M7.5 11v3M6 12.5h3M16 12h.01M18 13.5h.01"/>',
    "code": '<path d="m9 8-4 4 4 4m6-8 4 4-4 4"/>',
    "lens": '<circle cx="7" cy="13" r="4"/><circle cx="17" cy="13" r="4"/><path d="M11 13h2M3 13V9.5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2V13"/>',
}


def icon(name, label=None):
    a11y = f' role="img" aria-label="{escape(label)}"' if label else ' aria-hidden="true"'
    return (f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
            f'stroke-linecap="round" stroke-linejoin="round"{a11y}>{_ICON[name]}</svg>')


T = {  # interface words, per language
    "en": {"home": "Home", "get": "Download", "android": "Android guide", "iphone": "iPhone guide",
           "features": "What it does", "faq": "Questions", "copy": "Copy", "copied": "Copied",
           "copy_fail": "Select + Ctrl+C", "skip": "Skip to content", "privacy": "Privacy",
           "delete": "Delete your account", "license": "GPL-3.0 license", "steps": "Steps"},
    "ar": {"home": "الرئيسية", "get": "التحميل", "android": "دليل أندرويد", "iphone": "دليل آيفون",
           "features": "المميزات", "faq": "أسئلة", "copy": "نسخ", "copied": "اتنسخ",
           "copy_fail": "حدد واضغط Ctrl+C", "skip": "انتقل للمحتوى", "privacy": "الخصوصية",
           "delete": "حذف حسابك", "license": "رخصة GPL-3.0", "steps": "الخطوات"},
}


def head(lang, title, desc, path, alternates=None, image="img/hero-library.jpg", extra=""):
    """alternates: {lang: path} for pages that exist in more than one language."""
    alt = ""
    if alternates:
        alt = "".join(f'<link rel="alternate" hreflang="{l}" href="{SITE}{p}">\n' for l, p in alternates.items())
        alt += f'<link rel="alternate" hreflang="x-default" href="{SITE}{alternates["en"]}">\n'
    d = ' dir="rtl"' if lang == "ar" else ""
    fonts = "family=Syne:wght@600;700;800&family=Inter:wght@400;500;600;700&family=IBM+Plex+Mono:wght@400;500"
    if lang == "ar":
        fonts += "&family=IBM+Plex+Sans+Arabic:wght@400;500;600;700"
    return f"""<!DOCTYPE html>
<html lang="{lang}"{d}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}">
<link rel="canonical" href="{SITE}{path}">
{alt}<meta name="theme-color" content="#0c0c0e">
<meta name="author" content="Malik El-Bialy">
<link rel="icon" href="favicon.png" type="image/png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Loka Vision Pro">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:image" content="{SITE}{image}">
<meta property="og:locale" content="{'ar_EG' if lang == 'ar' else 'en_US'}">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?{fonts}&display=swap" rel="stylesheet">
<link rel="stylesheet" href="site.css">
{extra}</head>
<body>
<a class="skip" href="#main">{T[lang]["skip"]}</a>
"""


def dock(lang, current):
    t = T[lang]
    guide_a = "install-android-ar.html" if lang == "ar" else "install-android.html"
    guide_i = "install-iphone-ar.html" if lang == "ar" else "install-iphone.html"
    items = [
        ("home", "index.html", "home", "#2fbf71", t["home"]),
        ("get", "index.html#get", "download", "#00adab", t["get"]),
        ("android", guide_a, "android", "#3eb59f", t["android"]),
        ("iphone", guide_i, "phone", "#8f6bf0", t["iphone"]),
        ("features", "index.html#features", "cube", "#f0a93b", t["features"]),
        ("faq", "index.html#faq", "help", "#4d8ff7", t["faq"]),
    ]
    links = "".join(
        f'<a class="app" href="{href}" style="--c:{c}"{" aria-current=\"page\"" if key == current else ""}>'
        f'{icon(ic)}<span class="tip">{label}</span><span class="sr">{label}</span></a>'
        for key, href, ic, c, label in items)
    return (f'<nav class="dock" aria-label="Site"><a class="dock-brand" href="index.html">'
            f'<img src="logo-mark.png" alt="" width="26" height="26"><span>Loka Vision Pro</span></a>{links}</nav>\n')


def footer(lang):
    t = T[lang]
    return f"""<footer>
  <div class="wrap">
    <span>© <span data-year>2026</span> Malik El-Bialy · Loka Vision Pro</span>
    <span class="spacer"></span>
    <a href="privacy.html">{t["privacy"]}</a>
    <a href="delete-account.html">{t["delete"]}</a>
    <a href="https://www.gnu.org/licenses/gpl-3.0.html">{t["license"]}</a>
    <a href="https://malikelbialy.github.io/">malikelbialy.github.io</a>
    <a href="mailto:{MAIL}">{MAIL}</a>
  </div>
</footer>
<script>
  for (const el of document.querySelectorAll("[data-year]")) el.textContent = new Date().getFullYear();
  const COPY_RESET_MS = 2000;
  for (const button of document.querySelectorAll(".copy")) {{
    button.addEventListener("click", async () => {{
      try {{
        await navigator.clipboard.writeText(button.dataset.copy);
        button.classList.add("done");
        button.textContent = "{t["copied"]}";
      }} catch {{
        button.textContent = "{t["copy_fail"]}";
      }}
      setTimeout(() => {{ button.classList.remove("done"); button.textContent = "{t["copy"]}"; }}, COPY_RESET_MS);
    }});
  }}
</script>
"""


def cmd(lang, code):
    return (f'<div class="cmd" dir="ltr"><code>{escape(code)}</code>'
            f'<button class="copy" type="button" data-copy="{escape(code)}">{T[lang]["copy"]}</button></div>')


def callout(kind, html):
    return f'<p class="callout {kind}">{icon("info" if kind == "tip" else "warn")}<span>{html}</span></p>'
