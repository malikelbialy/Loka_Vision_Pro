# Loka Vision Pro — website

Website and downloads for Loka Vision Pro, mixed reality for Android phones in VR viewers.

Live at https://malikelbialy.github.io/Loka_Vision_Pro/

## Downloads

The site links to the latest release of this repository, which the app's Release workflow fills with:

- `Loka_Vision_Pro-arm64.zip` and `Loka_Vision_Pro-armv7.zip`: the APK, `Shizuku.apk`, Google's `platform-tools` (from `platform-tools-latest-windows.zip`) and `README.txt` with the adb commands
- `Loka_Vision_Pro-arm64.apk` and `Loka_Vision_Pro-armv7.apk`: the APK alone

Loka Vision Pro is free software under GPL-3.0. Source requests: mr.malikelbialy@gmail.com

## Pages

- `index.html`: the home page, with both downloads and the Google Play vs full build comparison
- `install-android.html`, `install-iphone.html` and their Arabic versions `*-ar.html`: step-by-step install guides
- `site.css`: styles for these pages; `img/`: frames rendered by the app's own test

The pages are generated: edit `_build/*.py` and run `python3 _build/build.py`. It also writes `sitemap.xml` and `robots.txt`.
- `privacy.html`: privacy policy (linked from Google Play)
- `delete-account.html`: how to delete a Pessoas account (linked from Google Play)
