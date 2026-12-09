# NextFrame Studio website — how it's built

The site is plain HTML, one stylesheet (`assets/site.css`) and one small script (`assets/site.js`), served by
GitHub Pages from the repository root at https://nextframestudio.online. There is no framework and nothing to
install for visitors. The pages are generated from the sources in this folder.

```
python3 build/build.py                     # regenerate every page, image, sitemap.xml and robots.txt
python3 build/check.py                     # static checks: links, metadata, hreflang, sitemap, legal texts
python3 -m http.server 8765 &              # then, with Playwright + Chrome installed:
python3 build/check.py --browser http://127.0.0.1:8765
```

The build needs Python 3.10+ and Pillow with WebP and AVIF support.

## Where things are

| What | Where |
|---|---|
| Page text, English / Indonesian | `pages/en/*.html`, `pages/id/*.html` |
| URLs, titles, descriptions, menu labels | `sitecfg.py` |
| Legal texts (English), exactly as published before the redesign | `legal/*.en.html` |
| Original CreatorCue page sections reused on /products/creatorcue/ | `legacy/creatorcue-main.en.html` |
| Background images supplied by the Owner | `bg-src/`, mapped to sections in `bg-map.json` |
| CreatorCue store graphics (from the app repo's `store/graphics`) | `img-src/creatorcue/` |

## Background images

Put the original image in `bg-src/` and name it for a section in `bg-map.json` (`hero`, `services`, `work`,
`product`, `about`, `insights`, `contact`, `cta`; legal pages use a calm CSS scene on purpose). `position` is the
focal point on wide screens and `position_mobile` on phones. The build makes AVIF and WebP copies at 960 and 1600
pixels and the original width, and writes `assets/bg.css`. A section without an image shows its CSS scene.

## Google AdSense

The slot below the navigation on the home page is ready but switched off. When the AdSense account is approved,
set `ADSENSE = {"client": "ca-pub-…", "slot_top": "…"}` in `sitecfg.py` and rebuild. Until then no AdSense code is
loaded and the slot takes no space; add `?ad-preview=1` to the home page URL to see where it sits.
Before switching ads on, update the Privacy Policy for website ads and cookies (and a consent message where
required).
