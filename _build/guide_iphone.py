"""iPhone install guide (Sideloadly from Windows), in English and Arabic."""

from common import IPA, MAIL, icon, callout
from figures import figure, phone, phone_alert, sideloadly

ITUNES = "https://www.apple.com/itunes/download/win64"
SIDELOADLY = "https://sideloadly.io/"

META = {
    "en": dict(
        title="Install Loka Vision Pro on iPhone, step by step",
        desc="Install the Loka Vision Pro iPhone app from Windows with Sideloadly and a free Apple ID: iTunes and iCloud from apple.com, Trust This Computer, VPN & Device Management, Developer Mode and the 7-day re-sign.",
        kicker="iPhone guide · about 20 minutes",
        h1="iPhone, signed on your own PC.",
        lede="Apple lets an app from outside the App Store onto an iPhone only once you sign it. Sideloadly signs it with your own Apple ID; here is every step.",
        need=[("A Windows PC", "Windows 10 or 11. A Mac works too, with Sideloadly for macOS."),
              ("A cable for the iPhone", "Lightning or USB-C, one that syncs, not only charges."),
              ("An iPhone XS or newer", "iOS 16 or newer. It needs ARKit to follow your head."),
              ("An Apple ID", "The free one on your iPhone works. A free ID re-signs every 7 days.")],
        other="العربية", other_href="install-iphone-ar.html",
        trouble_title="If something goes wrong",
        trouble_lede="Find the message you see, word for word.",
    ),
    "ar": dict(
        title="تثبيت Loka Vision Pro على آيفون خطوة بخطوة",
        desc="ثبّت تطبيق Loka Vision Pro على الآيفون من ويندوز بـ Sideloadly و Apple ID مجاني: iTunes و iCloud من موقع Apple، Trust This Computer، إدارة الجهاز، وضع المطوّر، وإعادة التوقيع كل ٧ أيام.",
        kicker="دليل آيفون · حوالي ٢٠ دقيقة",
        h1="آيفون، بتوقيعك من على الكمبيوتر.",
        lede="Apple مش بتدخّل تطبيق من برا الـ App Store على الآيفون غير لما توقّعه. Sideloadly بيوقّعه بالـ Apple ID بتاعك، ودي كل خطوة.",
        need=[("كمبيوتر ويندوز", "ويندوز 10 أو 11. الماك كمان شغّال بنسخة Sideloadly للماك."),
              ("كابل للآيفون", "Lightning أو USB-C، يكون بينقل بيانات مش بيشحن بس."),
              ("آيفون XS أو أحدث", "iOS 16 أو أحدث. محتاج ARKit عشان يتابع حركة راسك."),
              ("Apple ID", "الحساب المجاني اللي على الآيفون ينفع. الحساب المجاني بيتوقّع كل ٧ أيام.")],
        other="English", other_href="install-iphone.html",
        trouble_title="لو حاجة ماشتغلتش",
        trouble_lede="دوّر على الرسالة اللي ظاهرة عندك بالظبط.",
    ),
}
VIDEO = dict(slug="install-iphone", duration="PT1M6S", upload="2026-12-14",
             label={"en": "The whole iPhone install in 66 seconds, every step below in the same order. English captions.",
                    "ar": "التثبيت كله على آيفون في 66 ثانية، بنفس ترتيب الخطوات اللي تحت. الفيديو بالإنجليزي ومعاه ترجمة مكتوبة."})

AR_NOTE = " (الرسم بالإنجليزي زي ما هيظهر على آيفون لغته إنجليزي)"


def steps(lang):
    ar = lang == "ar"
    S = []

    S.append(dict(id="check",
        title="اتأكد من الآيفون" if ar else "Check your iPhone",
        body=("""<p>افتح <b>Settings</b> › <b>General</b> › <b>About</b>. محتاج <b>iOS 16 أو أحدث</b> وآيفون <b>XS أو أحدث</b> (يعني XR و 11 و 12 و 13 وما بعدهم، و SE من الجيل التاني).</p>
<p>كمان اعرف إيميل وباسورد الـ Apple ID بتاعك. لو مش عايز تستخدم حسابك الأساسي، اعمل Apple ID مجاني جديد من appleid.apple.com.</p>""" if ar else
"""<p>Open <b>Settings</b> › <b>General</b> › <b>About</b>. You need <b>iOS 16 or newer</b> on an <b>iPhone XS or newer</b> (XR, 11, 12, 13 and later, and the 2nd-generation SE).</p>
<p>Have your Apple ID email and password ready. Rather not use your main account? Make a second free Apple ID at appleid.apple.com.</p>"""),
        fig=figure(phone("About", [("Name", "iPhone", ""), ("iOS Version", "18.1", "hl"), ("Model Name", "iPhone 13 Pro", "hl"), ("Storage", "128 GB", "")],
                         crumb="General"), ("iOS والموديل" + AR_NOTE) if ar else "iOS version and model")))

    S.append(dict(id="download",
        title="نزّل التطبيق على الكمبيوتر" if ar else "Download the app on the PC",
        body=(f"""<p class="dl"><a class="btn btn-ink" href="{IPA}">{icon("download")}Loka_Vision_Pro-iOS.ipa</a></p>
<p>نزّله على الكمبيوتر مش على الآيفون: الآيفون مايعرفش يفتح ملف IPA لوحده. هيتحفظ في <span class="path">Downloads</span>.</p>""" if ar else
f"""<p class="dl"><a class="btn btn-ink" href="{IPA}">{icon("download")}Loka_Vision_Pro-iOS.ipa</a></p>
<p>Download it on the PC, not on the iPhone: an iPhone can't open an IPA by itself. It lands in <span class="path">Downloads</span>.</p>"""),
        fig=""))

    S.append(dict(id="itunes",
        title="نزّل iTunes و iCloud من موقع Apple" if ar else "Install iTunes and iCloud from Apple's website",
        body=(f"""<p>Sideloadly بيكلّم الآيفون عن طريق برامج Apple، فلازم تكون نسخ <b>الموقع</b> مش نسخ Microsoft Store.</p>
<ol><li>لو عندك iTunes أو iCloud من Microsoft Store: افتح <b>Settings</b> › <b>Apps</b> في ويندوز وامسحهم.</li>
<li>نزّل <a href="{ITUNES}">iTunes لويندوز 64-bit من apple.com</a> وثبّته.</li>
<li>نزّل iCloud من الرابط اللي في صفحة <a href="{SIDELOADLY}">sideloadly.io</a> (نسخة الموقع) وثبّته.</li>
<li>اعمل ريستارت للكمبيوتر.</li></ol>""" if ar else
f"""<p>Sideloadly talks to the iPhone through Apple's software, and it has to be the <b>website</b> versions, not the Microsoft Store ones.</p>
<ol><li>Got iTunes or iCloud from the Microsoft Store? Open Windows <b>Settings</b> › <b>Apps</b> and uninstall them.</li>
<li>Download <a href="{ITUNES}">iTunes for Windows 64-bit from apple.com</a> and install it.</li>
<li>Download iCloud from the link on <a href="{SIDELOADLY}">sideloadly.io</a> (the web version) and install it.</li>
<li>Restart the PC.</li></ol>"""),
        fig=""))

    S.append(dict(id="sideloadly",
        title="نزّل Sideloadly" if ar else "Install Sideloadly",
        body=(f"""<p>من <a href="{SIDELOADLY}">sideloadly.io</a> نزّل نسخة Windows 64-bit، وافتح الملف ودوس Next لحد Install. Sideloadly مجاني.</p>""" +
callout("tip", "على ماك: نزّل نسخة macOS من نفس الموقع، ومش هتحتاج iTunes.") if ar else
f"""<p>From <a href="{SIDELOADLY}">sideloadly.io</a>, download the Windows 64-bit version, run it and click Next through to Install. Sideloadly is free.</p>""" +
callout("tip", "On a Mac: take the macOS version from the same site. You don't need iTunes.")),
        fig=""))

    S.append(dict(id="trust-pc",
        title="وصّل الآيفون واضغط Trust" if ar else "Plug in the iPhone and tap Trust",
        body=("""<ol><li>وصّل الآيفون بالكابل وافتح قفله.</li>
<li>هيسألك <b>Trust This Computer?</b>: اضغط <b>Trust</b> واكتب الباسكود.</li>
<li>افتح iTunes مرة: لو ظهرت أيقونة آيفون صغيرة فوق، يبقى ويندوز شايفه.</li></ol>""" if ar else
"""<ol><li>Plug the iPhone in and unlock it.</li>
<li>It asks <b>Trust This Computer?</b>: tap <b>Trust</b> and type your passcode.</li>
<li>Open iTunes once: a small iPhone icon at the top means Windows can see it.</li></ol>"""),
        fig=figure(phone_alert("Trust This Computer?", "Your settings and data will be accessible from this computer when connected.",
                               ["Trust", "Don't Trust"], go=0), ("اضغط Trust" + AR_NOTE) if ar else "Tap Trust")))

    S.append(dict(id="sign",
        title="وقّع وثبّت بـ Sideloadly" if ar else "Sign and install with Sideloadly",
        body=("""<ol><li>افتح Sideloadly. في خانة <b>iDevice</b> هتلاقي اسم الآيفون بتاعك.</li>
<li>اسحب ملف <span class="path">Loka_Vision_Pro-iOS.ipa</span> وحطّه على أيقونة <b>IPA</b> اللي على الشمال.</li>
<li>في <b>Apple account</b> اكتب إيميل الـ Apple ID، واضغط <b>Start</b>.</li>
<li>اكتب الباسورد لما يطلبه. لو حسابك عليه تحقق بخطوتين، هيوصل كود على أجهزة Apple التانية أو SMS: اكتبه في Sideloadly.</li>
<li>استنى دقيقة أو اتنين لحد ما السجل تحت يكتب <b>Done.</b></li></ol>"""
+ callout("tip", "الباسورد بيروح لـ Apple بس عشان التوقيع، ومش بيوصلنا أبدًا.") if ar else
"""<ol><li>Open Sideloadly. The <b>iDevice</b> box shows your iPhone.</li>
<li>Drag <span class="path">Loka_Vision_Pro-iOS.ipa</span> onto the <b>IPA</b> icon on the left.</li>
<li>Type your Apple ID email in <b>Apple account</b> and press <b>Start</b>.</li>
<li>Type the password when asked. With two-factor on, a code appears on your other Apple devices or by text: type it into Sideloadly.</li>
<li>Wait a minute or two until the log at the bottom says <b>Done.</b></li></ol>"""
+ callout("tip", "Your password goes to Apple only, to sign the app. It never reaches us.")),
        fig=figure(sideloadly("done"), ("Done. = اتثبّت" + AR_NOTE) if ar else "Done. means it's on the iPhone")))

    S.append(dict(id="trust-app",
        title="وثّق الـ Apple ID على الآيفون" if ar else "Trust your Apple ID on the iPhone",
        body=("""<p>الأيقونة هتظهر على الشاشة الرئيسية، بس مش هتفتح غير لما توثّق التوقيع:</p>
<ol><li><b>Settings</b> › <b>General</b> › <b>VPN &amp; Device Management</b>.</li>
<li>تحت <b>Developer App</b> اضغط على الإيميل بتاعك.</li>
<li>اضغط <b>Trust “الإيميل”</b>، وبعدين <b>Trust</b> تاني للتأكيد.</li></ol>""" if ar else
"""<p>The icon is on your home screen now, but it won't open until you trust the signature:</p>
<ol><li><b>Settings</b> › <b>General</b> › <b>VPN &amp; Device Management</b>.</li>
<li>Under <b>Developer App</b>, tap your email.</li>
<li>Tap <b>Trust “your email”</b>, then <b>Trust</b> again to confirm.</li></ol>"""),
        fig=figure(phone("VPN & Device Management", [("VPN", "Not Connected", ""), ("Developer App", "", ""),
                                                     ("you@icloud.com", "Apple Development", "tap")], crumb="General"),
                   ("VPN & Device Management" + AR_NOTE) if ar else "VPN & Device Management")))

    S.append(dict(id="developer-mode",
        title="شغّل وضع المطوّر" if ar else "Turn on Developer Mode",
        body=("""<ol><li><b>Settings</b> › <b>Privacy &amp; Security</b>، وانزل لآخر الصفحة.</li>
<li>اضغط <b>Developer Mode</b> وشغّله، وبعدين <b>Restart</b>.</li>
<li>بعد ما يفتح، هيسألك <b>Turn on Developer Mode?</b>: اضغط <b>Turn On</b> واكتب الباسكود.</li></ol>"""
+ callout("tip", "اختيار Developer Mode مش بيظهر غير بعد ما Sideloadly يثبّت تطبيق. لو مش لاقيه، ارجع للخطوة 6.") if ar else
"""<ol><li><b>Settings</b> › <b>Privacy &amp; Security</b>, and scroll to the bottom.</li>
<li>Tap <b>Developer Mode</b>, switch it on, then <b>Restart</b>.</li>
<li>Once it's back on, it asks <b>Turn on Developer Mode?</b>: tap <b>Turn On</b> and type your passcode.</li></ol>"""
+ callout("tip", "Developer Mode only shows up after Sideloadly has installed an app. Don't see it? Go back to step 6.")),
        fig=figure(phone("Developer Mode", [("Developer Mode", "", "hl-switch-on")], crumb="Privacy & Security",
                         extra='<p style="padding:10px 16px;color:var(--muted);font-size:11px">Turning on Developer Mode requires a restart.</p>'),
                   ("Developer Mode" + AR_NOTE) if ar else "Developer Mode on")))

    S.append(dict(id="first-run",
        title="افتح Loka Vision Pro" if ar else "Open Loka Vision Pro",
        body=("""<p>وافق على الكاميرا: من غيرها مش هيعرف يتابع راسك. في الشاشة الأولى:</p>
<ul><li><b>World</b>: <b>Rear camera</b> تشوف أوضتك، أو <b>100% virtual</b>.</li>
<li><b>Your viewer</b>: اختار نضارتك من ٤٦ نوع، وسيب <b>Lens correction</b> شغّال.</li>
<li><b>Eyes</b>: المسافة بين عينيك.</li>
<li><b>Look to press</b> و <b>Hand tracking</b>: تضغط بالبص أو بقرصة صوابعك.</li>
<li><b>People</b> (اختياري): نفس الحساب اللي على أندرويد.</li></ul>
<p>وبعدين اضغط <b>Enter XR</b>.</p>""" if ar else
"""<p>Allow the camera: without it the app can't follow your head. On the first screen:</p>
<ul><li><b>World</b>: <b>Rear camera</b> shows your room; <b>100% virtual</b> hides it.</li>
<li><b>Your viewer</b>: pick yours from 46 profiles and leave <b>Lens correction</b> on.</li>
<li><b>Eyes</b>: the distance between your eyes.</li>
<li><b>Look to press</b> and <b>Hand tracking</b>: press by looking, or by pinching your fingers.</li>
<li><b>People</b> (optional): the same account as on Android.</li></ul>
<p>Then tap <b>Enter XR</b>.</p>"""),
        fig=figure('<img src="img/ios-library.jpg" alt="" loading="lazy" width="900" height="828" style="border-radius:18px">',
                   "مكتبة التطبيقات على الآيفون" if ar else "The library on iPhone")))

    S.append(dict(id="viewer",
        title="حط الآيفون في النضارة" if ar else "Put the iPhone in the viewer",
        body=("""<ul><li>الكاميرا اللي ورا لازم تكون مكشوفة.</li>
<li>تضغط على زرار: بص عليه لحد ما النقطة تتملي، أو اقرص قدّام الكاميرا، أو المس الشاشة.</li>
<li>دبل تاتش على الشاشة بيرجّع كل حاجة قدّامك.</li>
<li>دراع PlayStation أو Xbox أو كيبورد بلوتوث شغّالين كمان.</li></ul>""" if ar else
"""<ul><li>Keep the rear camera uncovered.</li>
<li>To press: look at a button until the dot fills, pinch in front of the camera, or tap the screen.</li>
<li>A double tap on the screen brings everything back in front of you.</li>
<li>PlayStation and Xbox controllers and Bluetooth keyboards work too.</li></ul>"""),
        fig=figure('<img src="img/ios-keyboard.jpg" alt="" loading="lazy" width="900" height="828" style="border-radius:18px">',
                   "الكيبورد اللي بتكتب عليه بالبص" if ar else "The keyboard you type on by looking")))

    S.append(dict(id="every-week",
        title="كل ٧ أيام" if ar else "Every 7 days",
        body=("""<p>الـ Apple ID المجاني بيوقّع التطبيق لمدة أسبوع. بعدها التطبيق مش هيفتح. عشان يرجع:</p>
<ol><li>وصّل الآيفون وافتح Sideloadly.</li><li>نفس الـ IPA ونفس الإيميل، واضغط <b>Start</b>.</li></ol>
<p>إعداداتك بتفضل زي ما هي. Sideloadly كمان عنده <b>Auto-Refresh</b> بيعيد التوقيع لوحده على الواي فاي طول ما الكمبيوتر شغّال.</p>"""
+ callout("warn", "الـ Apple ID المجاني بيشيل ٣ تطبيقات موقّعة بس في نفس الوقت.") if ar else
"""<p>A free Apple ID signs the app for a week. After that it won't open. To bring it back:</p>
<ol><li>Plug in the iPhone and open Sideloadly.</li><li>Same IPA, same email, press <b>Start</b>.</li></ol>
<p>Your settings stay. Sideloadly can also do this for you: its <b>Auto-Refresh</b> re-signs over Wi-Fi while the PC is on.</p>"""
+ callout("warn", "A free Apple ID keeps at most 3 signed apps on the iPhone at once.")),
        fig=""))
    return S


def trouble(lang):
    if lang == "ar":
        return [
            ("Sideloadly مش شايف الآيفون", "اتأكد إن iTunes و iCloud من موقع Apple مش من Microsoft Store، وإن الآيفون مفتوح ووافقت على Trust، وجرّب كابل تاني."),
            ("Your maximum App ID limit has been reached", "الحساب المجاني بيعمل ١٠ App IDs كل ٧ أيام. استنى، أو استخدم Apple ID تاني."),
            ("Untrusted Developer", "لسه ماعملتش الخطوة 7: Settings › General › VPN & Device Management › Trust."),
            ("التطبيق بيقفل أول ما يفتح", "شغّل Developer Mode (الخطوة 8). لو بقاله أكتر من ٧ أيام، وقّعه تاني."),
            ("This app is no longer available", "خلصت مدة الـ ٧ أيام: وقّعه تاني بـ Sideloadly."),
            ("Sideloadly بيقول إن الـ Apple ID مش بيعرف يوقّع", "سجّل دخول بالـ Apple ID ده على آيفون أو آيباد مرة الأول، وجرّب تاني."),
            ("أي حاجة تانية", f"ابعت لـ <a href=\"mailto:{MAIL}\">{MAIL}</a> موديل الآيفون ونسخة iOS واللي ظهر عندك (صورة الشاشة بتفرق)."),
        ]
    return [
        ("Sideloadly doesn't see the iPhone", "Check that iTunes and iCloud come from apple.com, not the Microsoft Store, that the iPhone is unlocked and you tapped Trust, and try another cable."),
        ("Your maximum App ID limit has been reached", "A free account creates 10 App IDs per 7 days. Wait, or use another Apple ID."),
        ("Untrusted Developer", "Step 7 isn't done yet: Settings › General › VPN & Device Management › Trust."),
        ("The app closes as soon as it opens", "Turn on Developer Mode (step 8). If it's been more than 7 days, sign it again."),
        ("This app is no longer available", "The 7 days are up: sign it again with Sideloadly."),
        ("Sideloadly says the Apple ID can't sign", "Sign in with that Apple ID on an iPhone or iPad once first, then try again."),
        ("Anything else", f"Email <a href=\"mailto:{MAIL}\">{MAIL}</a> your iPhone model, iOS version and what you saw (a screenshot helps)."),
    ]
