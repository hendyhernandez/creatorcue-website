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

The Owner's blue glass-cube data-room image is the site's visual identity. It is used once, behind the home page
hero (and on the 404 page); every other section shows a CSS scene drawn to match it (blue corridor, cyan vanishing
light, grid floor, glass cubes), so no page repeats the same photograph.

To use another supplied image, put the original in `bg-src/` and name it for one section in `bg-map.json` (`hero`,
`services`, `work`, `product`, `about`, `insights`, `contact`, `cta`; legal pages keep a calm CSS scene on purpose).
Give each image one section only. `position` is the
focal point on wide screens and `position_mobile` on phones. The build makes AVIF and WebP copies at 960 and 1600
pixels and the original width, and writes `assets/bg.css`. A section without an image shows its CSS scene.

## Logo

The NextFrame Studio mark (two viewfinder corners and a forward arrow, `assets/nextframe-logo.svg`, also used for
`assets/favicon.svg`) is a **proposed design**, not an approved logo. It is generated from `logo_svg()` in
`build.py`. It isn't declared as the organisation logo in the structured data until the Owner approves it.

## Privacy Policy

`privacy.html` has two parts. Part 1 is the CreatorCue app policy, byte for byte as it was on `main`. Part 2
(`pages/en/privacy.html`, `pages/id/privacy.html`) covers the website: GitHub Pages hosting, no cookies or
analytics, and the contact form (it only opens the visitor's email app). Set `WEBSITE_PRIVACY_EFFECTIVE` in
`sitecfg.py` to the publishing date.

## Google AdSense

The slot below the navigation on the home page is ready but switched off. When the AdSense account is approved,
set `ADSENSE = {"client": "ca-pub-…", "slot_top": "…"}` in `sitecfg.py` and rebuild. Until then no AdSense code is
loaded and the slot takes no space; add `?ad-preview=1` to the home page URL to see where it sits.
Setting the IDs also replaces the "no ads" paragraph in Part 2 of the Privacy Policy with the prepared AdSense
disclosure (`pages/<lang>/ads-disclosure-on.html`: Google's required cookie, Ads Settings and aboutads.info
statements). Review that text, and set up Google's consent message for the EEA, UK and Switzerland in AdSense
(Privacy & messaging), before switching ads on.
