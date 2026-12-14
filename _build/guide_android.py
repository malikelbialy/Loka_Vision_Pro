"""Android install guide, in English and Arabic. Each step: id, title, body (HTML) and a figure."""

from common import (ZIP_ARM64, ZIP_ARMV7, APK_ARM64, APK_ARMV7, MAIL, SHIZUKU_CMD, LOG_CMD, cmd, callout, icon)
from figures import figure, phone, phone_alert, explorer, terminal

INSTALL_ARM64 = '.\\adb install -r "..\\Loka_Vision_Pro-arm64.apk"'
INSTALL_SHIZUKU = '.\\adb install -r "..\\Shizuku.apk"'
ZIP_FILES = [("platform-tools", "Folder", "dir"), ("Loka_Vision_Pro-arm64.apk", "190 MB", "apk"),
             ("Shizuku.apk", "4 MB", "apk"), ("README.txt", "2 KB", "txt")]

META = {
    "en": dict(
        title="Install Loka Vision Pro on Android, step by step",
        desc="The full Android install, from the download to the viewer: unzip, turn on USB debugging, open PowerShell in platform-tools, install the app and Shizuku with adb, and fix every common error.",
        kicker="Android guide · about 15 minutes",
        h1="Android, from the download to the viewer.",
        lede="Every tap and every command, in order. You need a Windows PC for the first install; after that the app updates itself.",
        need=[("A Windows PC", "Windows 10 or 11. The zip has everything else, Google's adb included."),
              ("A data USB cable", "Some cables only charge. If the PC never sees the phone, the cable is the first suspect."),
              ("An Android phone", "Android 8.0 or newer. ARCore gives you full 6DoF; without it you get 3DoF."),
              ("A VR viewer", "Any phone viewer: Cardboard, VR Box, Shinecon, BOBOVR and 40 more.")],
        other="العربية", other_href="install-android-ar.html",
        trouble_title="If something goes wrong",
        trouble_lede="Find the message you see, word for word.",
    ),
    "ar": dict(
        title="تثبيت Loka Vision Pro على أندرويد خطوة بخطوة",
        desc="شرح كامل لتثبيت Loka Vision Pro على أندرويد من التحميل لحد النضارة: فك الضغط، تفعيل USB debugging، فتح PowerShell في platform-tools، تثبيت التطبيق و Shizuku بـ adb، وحل كل الأخطاء المشهورة.",
        kicker="دليل أندرويد · حوالي ١٥ دقيقة",
        h1="أندرويد، من التحميل لحد النضارة.",
        lede="كل ضغطة وكل أمر بالترتيب. هتحتاج كمبيوتر ويندوز في أول تثبيت بس؛ بعد كده التطبيق بيحدّث نفسه.",
        need=[("كمبيوتر ويندوز", "ويندوز 10 أو 11. الملف المضغوط فيه كل حاجة تانية، ومعاها adb بتاع جوجل."),
              ("كابل USB بينقل بيانات", "فيه كابلات بتشحن بس. لو الكمبيوتر مش شايف الموبايل، غيّر الكابل الأول."),
              ("موبايل أندرويد", "أندرويد 8.0 أو أحدث. لو فيه ARCore هتاخد 6DoF كاملة؛ من غيره 3DoF."),
              ("نضارة VR", "أي نضارة للموبايل: Cardboard و VR Box و Shinecon و BOBOVR و ٤٠ غيرهم.")],
        other="English", other_href="install-android.html",
        trouble_title="لو حاجة ماشتغلتش",
        trouble_lede="دوّر على الرسالة اللي ظاهرة عندك بالظبط.",
    ),
}
VIDEO = dict(slug="install-android", duration="PT1M16S", upload="2026-12-14",
             label={"en": "The whole Android install in 76 seconds, every step below in the same order. English captions.",
                    "ar": "التثبيت كله على أندرويد في 76 ثانية، بنفس ترتيب الخطوات اللي تحت. الفيديو بالإنجليزي ومعاه ترجمة مكتوبة."})

AR_NOTE = " (الرسم بالإنجليزي زي ما هيظهر على موبايل لغته إنجليزي)"


def steps(lang):
    ar = lang == "ar"
    S = []

    S.append(dict(id="download",
        title="نزّل الملف المضغوط على الكمبيوتر" if ar else "Download the zip on your PC",
        body=(f"""<p>خد نسخة <b>arm64</b>: دي بتشتغل على تقريبًا كل موبايل اتباع من 2017. نسخة <b>armv7</b> للموبايلات القديمة اللي أندرويد بتاعها 32-bit بس.</p>
<p class="dl"><a class="btn btn-ink" href="{ZIP_ARM64}">{icon("download")}arm64 · 215 MB</a> <a class="btn btn-line" href="{ZIP_ARMV7}">armv7 · 208 MB</a></p>
<p>الملف هيتحفظ في <span class="path">Downloads</span>. لو مش متأكد، نزّل arm64: لو طلعت غلط، الأمر في الخطوة 8 هيقولك <code>NO_MATCHING_ABIS</code> وساعتها ترجع تنزّل armv7.</p>""" if ar else
f"""<p>Take <b>arm64</b>: it runs on almost every phone sold since 2017. <b>armv7</b> is only for older phones running 32-bit Android.</p>
<p class="dl"><a class="btn btn-ink" href="{ZIP_ARM64}">{icon("download")}arm64 · 215 MB</a> <a class="btn btn-line" href="{ZIP_ARMV7}">armv7 · 208 MB</a></p>
<p>It lands in your <span class="path">Downloads</span> folder. Not sure which phone you have? Take arm64: if it's the wrong one, the command in step 8 answers <code>NO_MATCHING_ABIS</code> and you come back for armv7.</p>"""),
        fig=figure(explorer("C:\\Users\\you\\Downloads", [("Loka_Vision_Pro-arm64.zip", "215 MB", "zip")],
                            hl="Loka_Vision_Pro-arm64.zip", menu=["Open", "*Extract All…", "Copy", "Properties"]),
                   ("كليك يمين على الملف، Extract All…" + AR_NOTE) if ar else "Right-click the zip, then Extract All…")))

    S.append(dict(id="unzip",
        title="فك الضغط" if ar else "Unzip it",
        body=("""<ol><li>كليك يمين على <span class="path">Loka_Vision_Pro-arm64.zip</span>.</li>
<li>اختار <b>Extract All…</b> (في ويندوز 11 ممكن تلاقيها تحت <b>Show more options</b>)، وبعدين <b>Extract</b>.</li>
<li>هيفتح فولدر جديد بنفس الاسم، وجواه أربع حاجات: التطبيق، Shizuku، فولدر <span class="path">platform-tools</span> وملف <span class="path">README.txt</span> فيه نفس الخطوات من غير نت.</li></ol>"""
+ callout("warn", "ماتفتحش الملف المضغوط بدبل كليك وتشتغل من جواه: ويندوز بيوريك الملفات، بس الأوامر مش هتعرف توصلها.") if ar else
"""<ol><li>Right-click <span class="path">Loka_Vision_Pro-arm64.zip</span>.</li>
<li>Choose <b>Extract All…</b> (on Windows 11 it may sit under <b>Show more options</b>), then <b>Extract</b>.</li>
<li>A new folder opens with the same name. Inside are four things: the app, Shizuku, the <span class="path">platform-tools</span> folder and <span class="path">README.txt</span> with these steps offline.</li></ol>"""
+ callout("warn", "Don't double-click into the zip and work from there: Windows shows you the files, but the commands can't reach them.")),
        fig=figure(explorer("C:\\Users\\you\\Downloads\\Loka_Vision_Pro-arm64", ZIP_FILES, hl="platform-tools"),
                   ("الفولدر بعد فك الضغط" + AR_NOTE) if ar else "The folder after Extract All")))

    brands_en = [("Samsung", "Settings › About phone › Software information › <b>Build number</b>"),
                 ("Xiaomi, Redmi, POCO", "Settings › About phone › tap <b>OS version</b> (HyperOS) or <b>MIUI version</b>"),
                 ("realme, OPPO, OnePlus", "Settings › About device › Version › <b>Build number</b>"),
                 ("vivo", "Settings › About phone › <b>Software version</b>"),
                 ("Huawei, Honor", "Settings › About phone › <b>Build number</b>"),
                 ("Google Pixel, Motorola, Nokia", "Settings › About phone › <b>Build number</b> (at the bottom)")]
    brands_ar = [("Samsung", "الإعدادات › حول الهاتف › معلومات البرنامج › <b>رقم الإصدار</b> (Build number)"),
                 ("Xiaomi و Redmi و POCO", "الإعدادات › حول الهاتف › اضغط على <b>إصدار HyperOS</b> أو <b>إصدار MIUI</b>"),
                 ("realme و OPPO و OnePlus", "الإعدادات › حول الجهاز › الإصدار › <b>رقم الإصدار</b>"),
                 ("vivo", "الإعدادات › حول الهاتف › <b>إصدار البرنامج</b>"),
                 ("Huawei و Honor", "الإعدادات › حول الهاتف › <b>رقم الإصدار</b>"),
                 ("Google Pixel و Motorola و Nokia", "الإعدادات › حول الهاتف › <b>رقم الإصدار</b> (آخر حاجة تحت)")]
    brands = "".join(f"<details><summary>{b}</summary><div>{p}</div></details>" for b, p in (brands_ar if ar else brands_en))

    S.append(dict(id="developer",
        title="فعّل خيارات المطوّر على الموبايل" if ar else "Turn on Developer options on the phone",
        body=(f"""<ol><li>افتح <b>الإعدادات</b> › <b>حول الهاتف</b> (About phone).</li>
<li>اضغط على <b>رقم الإصدار</b> (Build number) <b>٧ مرات</b> ورا بعض. بعد كام ضغطة هيقولك «باقي لك خطوتين وتبقى مطوّر».</li>
<li>لو طلب الـ PIN أو النقش بتاع القفل، اكتبه. هتظهر رسالة «أنت الآن مطوّر!».</li></ol>
<p>المكان بيختلف حسب الشركة:</p><div class="brands">{brands}</div>""" if ar else
f"""<ol><li>Open <b>Settings</b› › <b>About phone</b>.</li>
<li>Tap <b>Build number</b> <b>7 times</b> in a row. After a few taps it counts down: “You are now 2 steps away from being a developer”.</li>
<li>Type your PIN or pattern if it asks. You'll see “You are now a developer!”.</li></ol>
<p>Where Build number hides, by brand:</p><div class="brands">{brands}</div>""").replace("<b>Settings</b›", "<b>Settings</b>"),
        fig=figure(phone("About phone", [("Device name", "Galaxy A54", ""), ("Model number", "SM-A546E", ""),
                                         ("Android version", "14", ""), ("Build number", "UP1A.231005.007", "tap")],
                         crumb="Settings", toast="You are now a developer!"),
                   ("اضغط ٧ مرات على Build number" + AR_NOTE) if ar else "Seven taps on Build number")))

    S.append(dict(id="usb-debugging",
        title="شغّل USB debugging" if ar else "Switch on USB debugging",
        body=("""<ol><li>ارجع للإعدادات وافتح <b>خيارات المطوّر</b> (Developer options). في أغلب الموبايلات هتلاقيها في <b>النظام</b> (System)، وفي Samsung آخر الإعدادات، وفي Xiaomi و realme في <b>إعدادات إضافية</b>. لو مش لاقيها، اكتب «Developer» في البحث اللي فوق في الإعدادات.</li>
<li>انزل لحد <b>تصحيح أخطاء USB</b> (USB debugging) وشغّله، واضغط <b>OK</b>.</li></ol>"""
+ callout("warn", "<b>Xiaomi و Redmi و POCO:</b> شغّل كمان <b>Install via USB</b> و <b>USB debugging (Security settings)</b> في نفس الصفحة. الاتنين محتاجين شريحة في الموبايل وحساب Mi متسجل. من غيرهم التثبيت هيقول <code>INSTALL_FAILED_USER_RESTRICTED</code>.") if ar else
"""<ol><li>Go back to Settings and open <b>Developer options</b>. On most phones it's under <b>System</b>; on Samsung it's at the very bottom of Settings; on Xiaomi and realme it's under <b>Additional settings</b>. Can't find it? Type “Developer” in the search bar at the top of Settings.</li>
<li>Scroll to <b>USB debugging</b>, switch it on and tap <b>OK</b>.</li></ol>"""
+ callout("warn", "<b>Xiaomi, Redmi and POCO:</b> also switch on <b>Install via USB</b> and <b>USB debugging (Security settings)</b> on the same page. Both need a SIM card in the phone and a signed-in Mi account. Without them, the install answers <code>INSTALL_FAILED_USER_RESTRICTED</code>.")),
        fig=figure(phone("Developer options", [("Stay awake", "Screen never sleeps while charging", "switch"),
                                               ("OEM unlocking", "", "switch"),
                                               ("USB debugging", "Debug mode when USB is connected", "hl-switch-on"),
                                               ("Wireless debugging", "", "switch")], crumb="Settings › System"),
                   ("USB debugging شغّال" + AR_NOTE) if ar else "USB debugging on")))

    S.append(dict(id="plug",
        title="وصّل الموبايل بالكمبيوتر" if ar else "Plug the phone into the PC",
        body=("""<ol><li>وصّل الكابل في الكمبيوتر نفسه، مش في hub أو في الشاشة.</li>
<li>افتح قفل الموبايل.</li>
<li>لو الموبايل سألك الـ USB هيستخدم في إيه، اختار <b>نقل الملفات</b> (File transfer).</li></ol>"""
+ callout("tip", "لو الكمبيوتر ماعملش صوت توصيل خالص، جرّب كابل تاني أو مدخل USB تاني. كابلات الشاحن الرخيصة غالبًا بتشحن بس.") if ar else
"""<ol><li>Use a port on the PC itself, not a hub or the monitor.</li>
<li>Unlock the phone.</li>
<li>If the phone asks what to use USB for, pick <b>File transfer</b>.</li></ol>"""
+ callout("tip", "If Windows doesn't make the connect sound at all, try another cable or another USB port. Cheap charger cables often carry power only.")),
        fig=figure(phone("Use USB for", [("File transfer / Android Auto", "", "tap"), ("USB tethering", "", ""),
                                         ("MIDI", "", ""), ("PTP", "", ""), ("No data transfer", "", "")], crumb="USB Preferences"),
                   ("اختار File transfer" + AR_NOTE) if ar else "Pick File transfer")))

    S.append(dict(id="powershell",
        title="افتح PowerShell جوه platform-tools" if ar else "Open PowerShell inside platform-tools",
        body=("""<ol><li>في الفولدر اللي فكّيته، ادخل على <span class="path">platform-tools</span> بدبل كليك.</li>
<li>اضغط مرة على <b>شريط العنوان</b> فوق (المكان اللي مكتوب فيه المسار)، فيتحدد كله.</li>
<li>اكتب <code>powershell</code> واضغط <b>Enter</b>.</li>
<li>هتفتح شاشة زرقا أو سودا، وآخر السطر فيها بيخلص بـ <span class="path">\\platform-tools&gt;</span>. كده أنت في المكان الصح.</li></ol>"""
+ callout("tip", "طريقة تانية: في فولدر platform-tools اعمل كليك يمين في مكان فاضي › <b>Open in Terminal</b> (ويندوز 11)، أو Shift + كليك يمين › <b>Open PowerShell window here</b> (ويندوز 10).") if ar else
"""<ol><li>In the unzipped folder, double-click <span class="path">platform-tools</span> to go inside.</li>
<li>Click once on the <b>address bar</b> at the top (where the folder path shows), so the whole path is selected.</li>
<li>Type <code>powershell</code> and press <b>Enter</b>.</li>
<li>A blue or black window opens, and its line ends in <span class="path">\\platform-tools&gt;</span>. That means you're in the right place.</li></ol>"""
+ callout("tip", "Another way: inside platform-tools, right-click an empty spot › <b>Open in Terminal</b> (Windows 11), or Shift + right-click › <b>Open PowerShell window here</b> (Windows 10).")),
        fig=figure(explorer("", [("adb.exe", "Application", "exe"), ("AdbWinApi.dll", "", "txt"), ("fastboot.exe", "Application", "exe")],
                            addr_hl=True, addr_text="powershell▍"),
                   ("اكتب powershell في شريط العنوان" + AR_NOTE) if ar else "Type powershell in the address bar")))

    S.append(dict(id="devices",
        title="اتأكد إن الموبايل متوصل" if ar else "Check that the phone answers",
        body=(f"""<p>انسخ الأمر ده، ودوس كليك يمين جوه PowerShell عشان تلزقه، واضغط Enter:</p>{cmd(lang, ".\\adb devices")}
<p>أول مرة، الموبايل هيسألك <b>Allow USB debugging?</b>. علّم على <b>Always allow from this computer</b> واضغط <b>Allow</b>، وبعدين شغّل الأمر تاني.</p>
<p>لو ظهر سطر فيه رقم وبعده كلمة <b>device</b>، يبقى تمام. لو مكتوب <code>unauthorized</code> بص على الموبايل ووافق. لو مفيش ولا سطر، ارجع للخطوة 5.</p>""" if ar else
f"""<p>Copy this command, right-click inside PowerShell to paste it, and press Enter:</p>{cmd(lang, ".\\adb devices")}
<p>The first time, the phone asks <b>Allow USB debugging?</b>. Tick <b>Always allow from this computer</b>, tap <b>Allow</b>, and run the command again.</p>
<p>A line with a code followed by the word <b>device</b> means you're connected. <code>unauthorized</code> means the phone is still waiting for you to tap Allow. No line at all? Go back to step 5.</p>"""),
        fig=figure(phone_alert("Allow USB debugging?", "The computer's RSA key fingerprint is: 3A:9F:…:C1",
                               ["Cancel", "Allow"], check="Always allow from this computer") +
                   terminal([("p", ".\\adb devices"), ("", "List of devices attached"), ("ok", "R58N91XYZ    device")]),
                   ("اضغط Allow على الموبايل، وبعدها هيظهر device" + AR_NOTE) if ar else "Tap Allow, and the phone shows up as device")))

    S.append(dict(id="install-app",
        title="ثبّت Loka Vision Pro" if ar else "Install Loka Vision Pro",
        body=(f"""{cmd(lang, INSTALL_ARM64)}<p>بياخد من نص دقيقة لدقيقتين. هتشوف <b>Performing Streamed Install</b> وبعدين <b>Success</b>.</p>
<p>بعض الموبايلات (Xiaomi و OPPO و realme و vivo) بتسأل على الشاشة <b>Install via USB?</b>: اضغط <b>Install</b> بسرعة قبل ما الوقت يخلص.</p>"""
+ callout("tip", "نزّلت armv7؟ غيّر <code>arm64</code> لـ <code>armv7</code> في الأمر.") if ar else
f"""{cmd(lang, INSTALL_ARM64)}<p>It takes 30 seconds to 2 minutes. You'll see <b>Performing Streamed Install</b>, then <b>Success</b>.</p>
<p>Some phones (Xiaomi, OPPO, realme, vivo) ask on screen <b>Install via USB?</b>: tap <b>Install</b> before the timer runs out.</p>"""
+ callout("tip", "Took the armv7 zip? Change <code>arm64</code> to <code>armv7</code> in the command.")),
        fig=figure(terminal([("p", INSTALL_ARM64), ("", "Performing Streamed Install"), ("ok", "Success")]),
                   "Success = تمام" if ar else "Success means it's on the phone")))

    S.append(dict(id="install-shizuku",
        title="ثبّت Shizuku" if ar else "Install Shizuku",
        body=(f"""<p>Shizuku تطبيق مجاني ومفتوح المصدر، بيخلّي Loka Vision Pro يفتح تطبيقات أندرويد بتاعتك في نوافذ جوه النضارة من غير روت.</p>{cmd(lang, INSTALL_SHIZUKU)}<p>استنى <b>Success</b>.</p>""" if ar else
f"""<p>Shizuku is a free, open-source app that lets Loka Vision Pro open your Android apps in windows inside the viewer, without root.</p>{cmd(lang, INSTALL_SHIZUKU)}<p>Wait for <b>Success</b>.</p>"""),
        fig=figure(terminal([("p", INSTALL_SHIZUKU), ("", "Performing Streamed Install"), ("ok", "Success")]), "Shizuku")))

    S.append(dict(id="start-shizuku",
        title="افتح Shizuku مرة، وبعدين شغّله" if ar else "Open Shizuku once, then start it",
        body=(f"""<ol><li>على الموبايل، دوّر على <b>Shizuku</b> في قائمة التطبيقات وافتحه مرة واحدة وبعدين اقفله. أول فتحة بتجهّز ملفاته.</li>
<li>ارجع لـ PowerShell وشغّل:</li></ol>{cmd(lang, SHIZUKU_CMD)}
<p>هيكتب كام سطر معلومات، وآخر سطر لازم يكون <code>shizuku_starter exit with 0</code>. شاشة Shizuku على الموبايل هتقول <b>Shizuku is running</b>.</p>""" if ar else
f"""<ol><li>On the phone, find <b>Shizuku</b> in your app list, open it once, then leave it. Opening it the first time sets up its files.</li>
<li>Back in PowerShell, run:</li></ol>{cmd(lang, SHIZUKU_CMD)}
<p>It prints a few lines of info, and the last one must read <code>shizuku_starter exit with 0</code>. Shizuku on the phone now says <b>Shizuku is running</b>.</p>"""),
        fig=figure(terminal([("p", ".\\adb shell 'p=$(pm path moe.shizuku.privileged.api …'"), ("", "info: starter begin"),
                             ("", "info: starting server…"), ("ok", "shizuku_starter exit with 0")]),
                   "exit with 0 = Shizuku شغّال" if ar else "exit with 0 means Shizuku is running")))

    S.append(dict(id="first-run",
        title="افتح Loka Vision Pro وكمّل الإعداد" if ar else "Open Loka Vision Pro and finish the setup",
        body=("""<p>أول ما تفتحه، بيمشّيك على ٧ شاشات:</p>
<ol><li><b>Welcome</b>: ترحيب.</li>
<li><b>Permissions</b>: وافق على الكاميرا (عشان يتابع حركة راسك ويوريك الأوضة) والمايك (للأوامر الصوتية).</li>
<li><b>Your headset</b>: اختار نضارتك من ٤٦ نوع، عشان الصورة تتظبط على عدساتها.</li>
<li><b>Your world</b>: <b>Rear camera</b> تشوف أوضتك من الكاميرا اللي ورا، أو <b>100% virtual</b> عالم افتراضي كامل.</li>
<li><b>Eyes and hands</b>: المسافة بين عينيك وتتبّع الإيدين.</li>
<li><b>Android apps</b>: Shizuku هيسألك، اضغط <b>Allow</b>.</li>
<li><b>Gestures</b>: إزاي تضغط وترجع وتفتح القائمة.</li></ol>
<p>ممكن تفصل الكابل دلوقتي.</p>""" if ar else
"""<p>The first time it opens, it walks you through seven screens:</p>
<ol><li><b>Welcome</b>.</li>
<li><b>Permissions</b>: allow the camera (it follows your head and shows the room) and the microphone (voice commands).</li>
<li><b>Your headset</b>: pick your viewer from 46 profiles so the image lines up with its lenses.</li>
<li><b>Your world</b>: <b>Rear camera</b> shows your room through the camera; <b>100% virtual</b> puts you in a virtual world.</li>
<li><b>Eyes and hands</b>: the distance between your eyes and hand tracking.</li>
<li><b>Android apps</b>: Shizuku asks for permission; tap <b>Allow</b>.</li>
<li><b>Gestures</b>: how to press, go back and open the menu.</li></ol>
<p>You can unplug the cable now.</p>"""),
        fig=figure(phone_alert("Allow Loka Vision Pro to access Shizuku?", "", ["Deny", "Allow"]),
                   ("وافق على Shizuku" + AR_NOTE) if ar else "Allow Shizuku")))

    S.append(dict(id="viewer",
        title="حط الموبايل في النضارة" if ar else "Put the phone in the viewer",
        body=("""<ul><li>الموبايل بالعرض والشاشة ناحية العدسات، والخط اللي بين الصورتين في نص النضارة بالظبط.</li>
<li>سيب الكاميرا اللي ورا مكشوفة: لو نضارتك ليها غطا قدّام، افتحه أو شيله.</li>
<li>عشان تضغط على زرار: بص عليه وثبّت النقطة لحد ما تتملي، أو اقرص بصباعين (pinch) قدّام الكاميرا.</li>
<li>افتح كفّ إيدك قدّام الكاميرا عشان تطلع القائمة.</li></ul>""" if ar else
"""<ul><li>Phone sideways, screen toward the lenses, with the line between the two images right in the viewer's middle.</li>
<li>Leave the rear camera uncovered: if your viewer has a front cover, open or remove it.</li>
<li>To press a button: look at it and hold the dot there until it fills, or pinch in front of the camera.</li>
<li>Open your palm in front of the camera to bring up the menu.</li></ul>"""),
        fig=figure('<img src="img/hero-library.jpg" alt="" loading="lazy" width="1200" height="1104" style="border-radius:18px">',
                   "اللي هتشوفه جوه النضارة" if ar else "What you see inside the viewer")))

    S.append(dict(id="after",
        title="بعد ما الموبايل يعمل ريستارت، وللتحديثات" if ar else "After a restart, and for updates",
        body=(f"""<p>Shizuku بيقف لما الموبايل يقفل ويفتح. Loka Vision Pro نفسه شغّال عادي؛ اللي بيقف هو فتح تطبيقات أندرويد في نوافذ لحد ما تشغّل Shizuku تاني:</p>
<ul><li><b>أندرويد 11 أو أحدث:</b> من غير كمبيوتر. افتح Shizuku › <b>Start via Wireless debugging</b> وامشِ مع خطواته (أول مرة بس هتعمل Pairing).</li>
<li><b>أندرويد 10 أو أقدم:</b> وصّل الموبايل، افتح PowerShell في platform-tools (الخطوة 6) وشغّل أمر Shizuku بس:</li></ul>{cmd(lang, SHIZUKU_CMD)}
<p><b>التحديثات:</b> التطبيق بيقولك لما يكون فيه إصدار جديد وبيثبّته لوحده، وإعداداتك بتفضل زي ما هي.</p>""" if ar else
f"""<p>Shizuku stops when the phone restarts. Loka Vision Pro still works; only Android apps in windows wait until Shizuku runs again:</p>
<ul><li><b>Android 11 or newer:</b> no PC needed. Open Shizuku › <b>Start via Wireless debugging</b> and follow its steps (pairing only happens the first time).</li>
<li><b>Android 10 or older:</b> plug in, open PowerShell in platform-tools (step 6) and run only the Shizuku command:</li></ul>{cmd(lang, SHIZUKU_CMD)}
<p><b>Updates:</b> the app tells you when a new version is out and installs it for you. Your settings stay.</p>"""),
        fig=figure(phone("Shizuku", [("Shizuku is not running", "Start it to use apps that need it", ""),
                                     ("Start via Wireless debugging", "Android 11+", "tap"),
                                     ("Start by connecting to a computer", "", "")]),
                   ("بعد الريستارت: Start via Wireless debugging" + AR_NOTE) if ar else "After a restart: Start via Wireless debugging")))
    return S


def trouble(lang):
    if lang == "ar":
        return [
            ("'.\\adb' is not recognized", "PowerShell مش مفتوح جوه platform-tools. ارجع للخطوة 6 واتأكد إن السطر بيخلص بـ <code>\\platform-tools&gt;</code>، ومتنساش <code>.\\</code> في أول الأمر."),
            ("List of devices attached (والسطر اللي تحته فاضي)", "الكمبيوتر مش شايف الموبايل: غيّر الكابل أو المدخل، اختار File transfer، واتأكد إن USB debugging شغّال. لو لسه، نزّل Google USB Driver أو درايفر شركة موبايلك."),
            ("unauthorized", "افتح قفل الموبايل ووافق على Allow USB debugging. لو الرسالة مش ظاهرة: خيارات المطوّر › Revoke USB debugging authorizations، وافصل الكابل ووصّله تاني."),
            ("INSTALL_FAILED_NO_MATCHING_ABIS", "موبايلك 32-bit: نزّل ملف armv7 وغيّر arm64 لـ armv7 في الأمر."),
            ("INSTALL_FAILED_USER_RESTRICTED", "Xiaomi: شغّل Install via USB في خيارات المطوّر (الخطوة 4). موبايلات تانية: اضغط Install على الشاشة وقت التثبيت."),
            ("INSTALL_FAILED_UPDATE_INCOMPATIBLE", "عندك نسخة قديمة متوقّعة بمفتاح تاني. امسحها بـ <code>.\\adb uninstall com.loka.visionpro</code> (إعداداتها هتتمسح) وثبّت تاني."),
            ("No such file / not found في أمر Shizuku", "افتح تطبيق Shizuku مرة على الموبايل الأول (الخطوة 10). لو لسه: Shizuku › Start by connecting to a computer › View command، وشغّل الأمر اللي بيظهر مع <code>.\\</code> قبل adb."),
            ("more than one device/emulator", "فيه أكتر من جهاز متوصل. افصل أي موبايل تاني واقفل أي محاكي."),
            ("أي حاجة تانية", f"شغّل <code>{LOG_CMD}</code> بعد ما المشكلة تحصل، وابعت الملف اللي على سطح المكتب لـ <a href=\"mailto:{MAIL}\">{MAIL}</a>."),
        ]
    return [
        ("'.\\adb' is not recognized", "PowerShell isn't open inside platform-tools. Redo step 6 and check that the line ends in <code>\\platform-tools&gt;</code>. Keep the <code>.\\</code> at the start of each command."),
        ("List of devices attached (and nothing under it)", "Windows can't see the phone: try another cable or port, pick File transfer, and check USB debugging is on. Still nothing? Install the Google USB Driver or your phone maker's driver."),
        ("unauthorized", "Unlock the phone and tap Allow on Allow USB debugging. No prompt? Developer options › Revoke USB debugging authorizations, then unplug and plug in again."),
        ("INSTALL_FAILED_NO_MATCHING_ABIS", "Your phone is 32-bit: download the armv7 zip and use armv7 in the command."),
        ("INSTALL_FAILED_USER_RESTRICTED", "Xiaomi: switch on Install via USB in Developer options (step 4). Other phones: tap Install on the screen during the install."),
        ("INSTALL_FAILED_UPDATE_INCOMPATIBLE", "An old copy signed with another key is on the phone. Remove it with <code>.\\adb uninstall com.loka.visionpro</code> (its settings go with it) and install again."),
        ("No such file / not found from the Shizuku command", "Open the Shizuku app once on the phone first (step 10). Still failing? Shizuku › Start by connecting to a computer › View command, and run the command it shows with <code>.\\</code> before adb."),
        ("more than one device/emulator", "Another phone or an emulator is connected. Unplug it or close the emulator."),
        ("Anything else", f"Right after the problem happens, run <code>{LOG_CMD}</code> and email the file it leaves on your desktop to <a href=\"mailto:{MAIL}\">{MAIL}</a>."),
    ]
