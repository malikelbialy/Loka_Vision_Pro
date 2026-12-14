"""Writes the site's pages: python3 _build/build.py (from the repo root or anywhere)."""

import datetime
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from common import SITE, head, dock, footer, icon  # noqa: E402
import guide_android  # noqa: E402
import guide_iphone  # noqa: E402
import index_page  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent


def guide(module, lang, path, current, alternates, other_guide):
    m = module.META[lang]
    steps = module.steps(lang)
    trouble = module.trouble(lang)
    toc = "".join(f'<li><a href="#{s["id"]}">{s["title"]}</a></li>' for s in steps)
    trouble_label = "لو حاجة ماشتغلتش" if lang == "ar" else "Troubleshooting"
    toc += f'<li><a href="#trouble">{trouble_label}</a></li>'
    need = "".join(f"<div><b>{a}</b>{b}</div>" for a, b in m["need"])
    step_label = "الخطوة" if lang == "ar" else "Step"
    body = "".join(
        f'<section class="step{"" if s["fig"] else " nofig"}" id="{s["id"]}" aria-labelledby="{s["id"]}-t">'
        f'<div class="body"><p class="num">{step_label} {i:02d}</p><h2 id="{s["id"]}-t">{s["title"]}</h2>{s["body"]}</div>'
        f'{s["fig"]}</section>'
        for i, s in enumerate(steps, 1))
    tr = "".join(f'<div><b dir="ltr">{a}</b>{b}</div>' for a, b in trouble)
    other_name, other_href = other_guide
    v = module.VIDEO
    video = (f'<figure class="watch">'
             f'<video controls preload="metadata" playsinline width="1920" height="1080" '
             f'poster="video/{v["slug"]}-poster.jpg" aria-describedby="watch-cap">'
             f'<source src="video/{v["slug"]}.mp4" type="video/mp4">'
             f'<track kind="captions" src="video/{v["slug"]}.vtt" srclang="en" label="English" default>'
             f'</video><figcaption id="watch-cap">{v["label"][lang]}</figcaption></figure>')
    howto = {"@context": "https://schema.org", "@type": "HowTo", "name": m["title"], "description": m["desc"],
             "inLanguage": lang, "totalTime": "PT20M",
             "video": {"@type": "VideoObject", "name": m["title"], "description": m["desc"],
                       "thumbnailUrl": f"{SITE}video/{v['slug']}-poster.jpg", "contentUrl": f"{SITE}video/{v['slug']}.mp4",
                       "uploadDate": v["upload"], "duration": v["duration"]},
             "step": [{"@type": "HowToStep", "name": s["title"], "url": f"{SITE}{path}#{s['id']}"} for s in steps]}
    html = head(lang, m["title"] + " · Loka Vision Pro", m["desc"], path, alternates,
                extra=f'<script type="application/ld+json">{json.dumps(howto, ensure_ascii=False)}</script>\n')
    html += dock(lang, current)
    html += f"""<main id="main">
<header class="guide-hero"><div class="wrap">
  <p class="kicker">{m["kicker"]} · <a href="{m["other_href"]}" hreflang="{"en" if lang == "ar" else "ar"}">{m["other"]}</a></p>
  <h1>{m["h1"]}</h1>
  <p class="lede">{m["lede"]}</p>
  <div class="need">{need}</div>
  {video}
</div></header>
<div class="guide">
  <nav class="toc" aria-label="{"الخطوات" if lang == "ar" else "Steps"}"><ol>{toc}</ol></nav>
  <div class="steps-list">{body}
    <section class="step nofig" id="trouble" aria-labelledby="trouble-t"><div class="body">
      <h2 id="trouble-t">{m["trouble_title"]}</h2><p>{m["trouble_lede"]}</p><div class="trouble">{tr}</div>
      <p class="next"><a class="btn btn-line" href="{other_href}">{other_name} {icon("arrow")}</a></p>
    </div></section>
  </div>
</div>
</main>
"""
    html += footer(lang)
    html += """<script>
  const links = new Map([...document.querySelectorAll(".toc a")].map(a => [a.hash.slice(1), a]));
  const seen = new IntersectionObserver(entries => {
    for (const e of entries) if (e.isIntersecting) {
      for (const a of links.values()) a.classList.remove("on");
      const a = links.get(e.target.id); if (a) { a.classList.add("on"); if (innerWidth <= 960) a.scrollIntoView({ block: "nearest", inline: "center" }); }
    }
  }, { rootMargin: "-30% 0px -60% 0px" });
  for (const id of links.keys()) { const el = document.getElementById(id); if (el) seen.observe(el); }
</script>
</body>
</html>
"""
    (ROOT / path).write_text(html, encoding="utf-8")
    print("wrote", path)


def main():
    a = {"en": "install-android.html", "ar": "install-android-ar.html"}
    i = {"en": "install-iphone.html", "ar": "install-iphone-ar.html"}
    guide(guide_android, "en", a["en"], "android", a, ("Installing on iPhone instead?", i["en"]))
    guide(guide_android, "ar", a["ar"], "android", a, ("هتثبّت على آيفون؟", i["ar"]))
    guide(guide_iphone, "en", i["en"], "iphone", i, ("Installing on Android instead?", a["en"]))
    guide(guide_iphone, "ar", i["ar"], "iphone", i, ("هتثبّت على أندرويد؟", a["ar"]))
    (ROOT / "index.html").write_text(index_page.render(), encoding="utf-8")
    print("wrote index.html")
    pages = ["", a["en"], a["ar"], i["en"], i["ar"], "privacy.html", "delete-account.html"]
    today = datetime.date.today().isoformat()
    urls = "".join(f"  <url><loc>{SITE}{p}</loc><lastmod>{today}</lastmod></url>\n" for p in pages)
    (ROOT / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n',
        encoding="utf-8")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n", encoding="utf-8")


if __name__ == "__main__":
    main()
