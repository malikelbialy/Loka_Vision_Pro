"""The home page."""

import json
from common import (SITE, RELEASE, ZIP_ARM64, ZIP_ARMV7, APK_ARM64, APK_ARMV7, HANDS_APK, IPA, MAIL, head, dock, footer, icon)

TITLE = "Loka Vision Pro: mixed reality on the phone you already own"
DESC = ("Loka Vision Pro turns an Android phone or an iPhone and a cheap VR viewer into a mixed reality headset: "
        "camera passthrough, 6DoF tracking, hand tracking, windows around you and 46 viewer lens profiles. Free and open source.")

FEATURES = [  # icon, colour, title, text, platforms
    ("eye", "#00adab", "The room stays with you",
     "The rear camera feeds the display, so you still see your desk, your hands and the door. ARCore on Android and ARKit on iPhone follow every step: lean in and windows get closer.", "both"),
    ("hand", "#dc5fd4", "Your hands are the controller",
     "Pinch in front of the camera to press, open your palm for the menu. Or press by looking: hold the dot on a button until it fills.", "both"),
    ("window", "#4d8ff7", "Windows wherever you leave them",
     "A library and a dock like a headset's, a browser, clock, calendar, calculator and gallery, each in its own window around you.", "both"),
    ("android", "#3eb59f", "Your Android apps, in windows",
     "Through Shizuku, which one command starts from your PC, the apps on your phone open as windows inside the viewer.", "and"),
    ("play", "#ff5a4f", "YouTube XR",
     "Its own player on a big screen, with quality and 360° video, and a keyboard you type on by looking.", "both"),
    ("people", "#8f6bf0", "People",
     "One account on Android and iPhone: add friends by username and chat inside the viewer; voice calls on Android.", "both"),
    ("globe", "#f0a93b", "Switch to VR when you want the room gone",
     "One toggle swaps the camera for a 360° environment: bundled panoramas or the Poly Haven library.", "both"),
    ("game", "#2fbf71", "Controllers and games",
     "PlayStation, Xbox and Joy-Con gamepads, a second phone as a controller, and an OpenXR runtime that patches OpenXR, Daydream and Cardboard games.", "and"),
    ("cube", "#ffab58", "Missions, assistant and room capture",
     "Daily missions with XP and levels, an offline AI assistant with voice commands, 360° captures of your room and a hand physics lab.", "and"),
]

GALLERY = [
    ("hero-library.jpg", "Library and dock", "every app one look away, over a 360° street at night"),
    ("ios-keyboard.jpg", "Keyboard", "type a search by looking at the keys"),
    ("ios-environments.jpg", "Environments", "pick the world behind your windows"),
    ("ios-calculator.jpg", "Windows", "a calculator next to a web window"),
    ("ios-youtube.jpg", "YouTube XR", "search, then watch on a big screen"),
    ("ios-viewers.jpg", "46 viewers", "lens correction for the viewer you own"),
]

FAQ = [
    ("Is it really free?", "Yes, on both phones, with no account required. It's free software under GPL-3.0: never pay anyone for it."),
    ("Why install Android from a PC instead of tapping the APK?",
     "Phones often flag a large APK opened from the browser as unsafe and refuse it. Installing over USB with Google's own adb skips that prompt, and the same cable starts Shizuku. The <a href=\"install-android.html\">Android guide</a> walks through it."),
    ("Why does the iPhone app need Sideloadly?",
     "Apple only lets an app from outside the App Store onto an iPhone once it's signed. Sideloadly signs it with your own free Apple ID, for 7 days at a time. The <a href=\"install-iphone.html\">iPhone guide</a> has every step."),
    ("Will updating wipe my settings?",
     "No. On Android every release is signed with the same key, and the app finds and installs new versions itself. On iPhone, re-signing keeps your settings."),
    ("Do I need the PC after every restart?",
     "Only for Shizuku, and only on Android 10 or older. From Android 11 on, Shizuku starts over Wi-Fi with wireless debugging."),
    ("Does it work without ARCore?",
     "Yes. Tracking drops to 3DoF (head rotation only) and the camera still shows the room. With ARCore you get 6DoF."),
    ("What is Loka Hands?",
     f"Our own hand-tracking engine for Android, a small separate app in beta. Install it next to Loka Vision Pro with <code>.\\adb install -r \"..\\Loka_Hands.apk\"</code> (<a href=\"{HANDS_APK}\">download</a>) and tracking switches to it; uninstall it to go back."),
    ("What does Shizuku do, and is it safe?",
     "Shizuku is a free, open-source app that lets Loka Vision Pro open your Android apps in windows without root. It only runs when you start it, and it asks before any app may use it."),
    ("Something isn't working. What should I send?",
     f"Each guide ends with the common errors and their fixes. If yours isn't there, email <a href=\"mailto:{MAIL}\">{MAIL}</a> with your phone model and what you saw; on Android, the guide's log command makes a file to attach."),
]


# Other spellings people search for, so they all resolve to this app.
BRAND_ALIASES = ["LokaVision Pro", "Loka Vision", "لوكا فيجن برو", "لوكا فيجن"]
AUTHOR = {"@type": "Person", "name": "Malik El-Bialy", "alternateName": ["Loka", "مالك البيلي"],
          "url": "https://malikelbialy.github.io/", "sameAs": ["https://github.com/malikelbialy"]}

def statement():
    text = "Slide your phone into a cheap VR viewer, and ✦ Loka Vision Pro puts your room, your hands and your windows all around you."
    out = []
    for w in text.split(" "):
        if w == "✦":
            out.append('<span class="w"><span class="logo-chip"><img src="logo-mark.png" alt=""></span></span>')
        else:
            out.append(f'<span class="w">{w}</span>')
    return " ".join(out)


def render():
    app = {"@context": "https://schema.org", "@type": "SoftwareApplication", "name": "Loka Vision Pro",
           "applicationCategory": "MultimediaApplication", "operatingSystem": "Android 8.0+, iOS 16+",
           "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
           "description": DESC, "url": SITE, "image": SITE + "img/hero-library.jpg",
           "license": "https://www.gnu.org/licenses/gpl-3.0.html",
           "alternateName": BRAND_ALIASES, "downloadUrl": RELEASE, "installUrl": SITE + "install-android.html",
           "author": AUTHOR}
    site_ld = {"@context": "https://schema.org", "@type": "WebSite", "name": "Loka Vision Pro",
               "alternateName": BRAND_ALIASES, "url": SITE, "inLanguage": ["en", "ar"], "publisher": AUTHOR}
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}
    extra = (f'<script type="application/ld+json">{json.dumps(site_ld, ensure_ascii=False)}</script>\n'
             f'<script type="application/ld+json">{json.dumps(app, ensure_ascii=False)}</script>\n'
             f'<script type="application/ld+json">{json.dumps(faq_ld)}</script>\n')
    h = head("en", TITLE, DESC, "", extra=extra)
    h += dock("en", "home")

    features = "".join(
        f'<li><span class="ic" style="--c:{c}">{icon(ic)}</span><div><h3>{t}</h3><p>{p}</p></div>'
        f'<span class="tags">{"<span class=\"tag and\">Android</span>" if pl in ("both", "and") else ""}'
        f'{"<span class=\"tag ios\">iPhone</span>" if pl in ("both", "ios") else ""}</span></li>'
        for ic, c, t, p, pl in FEATURES)
    gallery = "".join(
        f'<figure><img src="img/{f}" alt="{t}: {c}" loading="lazy" width="900" height="828"><figcaption><b>{t}</b> · {c}</figcaption></figure>'
        for f, t, c in GALLERY)
    faq = "".join(f"<details><summary>{q}</summary><div><p>{a}</p></div></details>" for q, a in FAQ)
    viewers = "".join(f'<span class="chip">{v}</span>' for v in
                      ["Google Cardboard", "Daydream View", "Samsung Gear VR", "VR Box", "Shinecon", "BOBOVR", "+ 40 more"])

    h += f"""<main id="main">
<header class="hero" id="top">
  <div class="hero-card">
    <div class="hero-bg" role="img" aria-label="Inside the viewer: the Loka Vision Pro library and dock floating over a street at night"></div>
    <p class="hero-meta"><strong>Mixed reality for phones</strong>Android 8.0+ and iPhone XS+ · free · GPL-3.0</p>
    <h1 class="hero-title"><span>Loka</span> <span>Vision <span class="pro">Pro</span></span></h1>
    <div class="hero-foot">
      <a class="btn btn-light" href="install-android.html">{icon("android")}Install on Android</a>
      <a class="btn btn-glass" href="install-iphone.html">{icon("phone")}Install on iPhone</a>
      <p class="note">Your phone is already a headset. It only needs a viewer and fifteen minutes.</p>
    </div>
  </div>
</header>

<section class="section"><p class="statement" data-statement>{statement()}</p></section>

<section class="section" id="get" aria-labelledby="get-t" style="padding-top:0">
  <div class="wrap">
    <p class="kicker">Download</p>
    <h2 class="h2" id="get-t">Pick your phone.</h2>
    <p class="lede">Each one has a guide that goes from the download to the viewer, tap by tap, with every error you might meet.</p>
    <div class="choose">
      <article class="platform" style="--c:#3eb59f">
        <span class="badge">{icon("android")}</span>
        <h3>Android</h3>
        <ul><li>Android 8.0 or newer, 6DoF with ARCore</li><li>Installed over USB from a Windows PC, once</li><li>Updates itself after that</li><li>Your Android apps in windows, through Shizuku</li></ul>
        <div class="actions">
          <a class="btn btn-ink" href="{ZIP_ARM64}">{icon("download")}Download arm64</a>
          <a class="btn btn-line" href="install-android.html">Step-by-step guide {icon("arrow")}</a>
          <p class="file">Loka_Vision_Pro-arm64.zip · 215 MB · older 32-bit phones: <a href="{ZIP_ARMV7}">armv7</a> · APK only: <a href="{APK_ARM64}">arm64</a>, <a href="{APK_ARMV7}">armv7</a></p>
        </div>
      </article>
      <article class="platform" style="--c:#8f6bf0">
        <span class="badge">{icon("phone")}</span>
        <h3>iPhone <small class="early">early build</small></h3>
        <ul><li>iPhone XS or newer, iOS 16 or newer, ARKit</li><li>Signed with your own Apple ID in Sideloadly</li><li>Re-signed every 7 days, settings kept</li><li>Same library, dock, themes and account as Android</li></ul>
        <div class="actions">
          <a class="btn btn-ink" href="{IPA}">{icon("download")}Download the IPA</a>
          <a class="btn btn-line" href="install-iphone.html">Step-by-step guide {icon("arrow")}</a>
          <p class="file">Loka_Vision_Pro-iOS.ipa · download it on the PC, not on the iPhone</p>
        </div>
      </article>
    </div>
    <p class="guides-ar">الشرح بالعربي: <a href="install-android-ar.html">أندرويد</a> · <a href="install-iphone-ar.html">آيفون</a></p>
  </div>
</section>

<section class="section" aria-labelledby="look-t" style="padding-top:0">
  <div class="wrap">
    <p class="kicker">Real frames</p>
    <h2 class="h2" id="look-t">What the viewer shows you.</h2>
    <p class="lede">Rendered by the app itself during its automated test, one eye at a time, with the lens correction for a VR Box.</p>
    <div class="gallery">{gallery}</div>
  </div>
</section>

<section class="section band" id="features" aria-labelledby="features-t">
  <div class="wrap">
    <p class="kicker">What it does</p>
    <h2 class="h2" id="features-t">A headset's worth of things, in a phone.</h2>
    <ul class="features">{features}</ul>
  </div>
</section>

<section class="section" id="play" aria-labelledby="play-t">
  <div class="wrap">
    <p class="kicker">Android editions</p>
    <h2 class="h2" id="play-t">Google Play, or the full build.</h2>
    <p class="lede">Google Play doesn't allow apps that rewrite other apps or install APKs, so the Play edition leaves those out. Everything else is the same, and both are free.</p>
    <div class="table-wrap"><table>
      <thead><tr><th scope="col">Feature</th><th scope="col">Google Play · closed test</th><th scope="col">Full build · this site</th></tr></thead>
      <tbody>
        <tr><th scope="row">Install</th><td>One tap, no PC</td><td>Over USB from Windows, <a href="install-android.html">with the guide</a></td></tr>
        <tr><th scope="row">Updates</th><td>Through Google Play</td><td>The app finds and installs them</td></tr>
        <tr><th scope="row">Passthrough, VR, 6DoF, hands</th><td>Yes</td><td>Yes</td></tr>
        <tr><th scope="row">Browser, assistant, People</th><td>Yes</td><td>Yes</td></tr>
        <tr><th scope="row">Android apps in windows</th><td>Yes, with Shizuku</td><td>Yes, with Shizuku</td></tr>
        <tr><th scope="row">YouTube</th><td>youtube.com in the browser</td><td>YouTube XR, with quality and 360° video</td></tr>
        <tr><th scope="row">Files</th><td>Photos, videos and music</td><td>Every folder on the phone</td></tr>
        <tr><th scope="row">OpenXR, Daydream, Cardboard games</th><td>Not included</td><td>Patched and run in the viewer</td></tr>
        <tr><th scope="row">Loka Hands engine (beta)</th><td>Later</td><td>Optional download</td></tr>
      </tbody>
    </table></div>
    <p class="lede" style="font-size:16px">To join the Play test, <a href="mailto:{MAIL}?subject=Loka%20Vision%20Pro%20%E2%80%94%20Google%20Play%20test&amp;body=The%20Google%20account%20(Gmail)%20I%20use%20on%20my%20phone%3A%20">send the Gmail address on your phone</a>, then open <a href="https://play.google.com/apps/testing/com.loka.visionpro">the test link</a> once you're on the list. Staying 14 days is what gets it published for everyone.</p>
  </div>
</section>

<section class="section" aria-labelledby="lens-t" style="padding-top:0">
  <div class="wrap two">
    <div>
      <p class="kicker">46 lens profiles</p>
      <h2 class="h2" id="lens-t">Made for the viewer in your drawer.</h2>
      <p class="lede">Lens distortion, eye spacing and screen offset differ on every viewer. Pick yours once and the image lines up with your eyes.</p>
      <div class="chips">{viewers}</div>
    </div>
    <div class="limits">
      <h3>Before you try it</h3>
      <ul>
        <li>Hand tracking needs decent light, and results vary between phones.</li>
        <li>Performance depends on your chipset and on how heavy the scene is.</li>
        <li>Shizuku stops when an Android phone restarts; start it again from Shizuku itself on Android 11+.</li>
        <li>The iPhone build is early: Android apps in windows can't exist there.</li>
        <li>Not built yet: cloud sync of game progress, advanced spatial audio, shared multi-user sessions.</li>
      </ul>
    </div>
  </div>
</section>

<section class="section" id="faq" aria-labelledby="faq-t" style="padding-top:0">
  <div class="wrap">
    <p class="kicker">Questions</p>
    <h2 class="h2" id="faq-t">Before you ask.</h2>
    <div class="faq">{faq}</div>
  </div>
</section>

<section class="section" id="source" aria-labelledby="source-t" style="padding-top:0">
  <div class="wrap two">
    <div>
      <p class="kicker">Source</p>
      <h2 class="h2" id="source-t">Free software, under GPL-3.0.</h2>
    </div>
    <div class="limits">
      <p class="lede" style="margin-top:0">Every copy comes with the right to its complete source code: to study it, change it and share it under the same license. <a href="mailto:{MAIL}?subject=Loka%20Vision%20Pro%20source%20request&amp;body=Version%3A%20">Email us with the version you installed</a> and we'll send the source for that release, free of charge.</p>
      <p class="lede" style="font-size:15px">Based on <a href="https://github.com/mt-VR/HyperXR">HyperMagic (HyperXR)</a> by mt-VR and the HyperMagic contributors, with code from MagicXR and PhoneXR by Samrat Beketov, all under GPL-3.0. Also uses GeckoView, ARCore, ARKit, MediaPipe, ONNX Runtime, LuaJIT, libyuv, Resonance Audio and Shizuku.</p>
    </div>
  </div>
</section>

<section class="section closing" aria-labelledby="close-t">
  <h2 class="big" id="close-t">Put it <em>on.</em></h2>
  <div class="actions">
    <a class="btn btn-ink" href="install-android.html">{icon("android")}Android guide</a>
    <a class="btn btn-line" href="install-iphone.html">{icon("phone")}iPhone guide</a>
  </div>
</section>
</main>
"""
    h += footer("en")
    h += """<script>
  const statement = document.querySelector("[data-statement]");
  const words = [...statement.querySelectorAll(".w")];
  function light() {
    const r = statement.getBoundingClientRect();
    const progress = Math.min(1, Math.max(0, (innerHeight * 0.85 - r.top) / (r.height + innerHeight * 0.35)));
    const lit = Math.round(progress * words.length);
    words.forEach((w, i) => w.classList.toggle("on", i < lit));
  }
  if (matchMedia("(prefers-reduced-motion: reduce)").matches) words.forEach(w => w.classList.add("on"));
  else { addEventListener("scroll", light, { passive: true }); light(); }
</script>
</body>
</html>
"""
    return h
