#!/usr/bin/env python3
"""Checks the built site. Static checks need only Python; browser checks need Playwright + Chrome.

    python3 build/check.py                 static checks
    python3 build/check.py --browser URL   also load every page in Chrome at phone, Fold 5, tablet and desktop widths
                                           (URL of a local server rooted at the repository, e.g. http://127.0.0.1:8765)
"""
import html, json, re, subprocess, sys, xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "build"))
import sitecfg as S  # noqa: E402

fails, notes = [], []


def fail(msg):
    fails.append(msg)


def out_file(path):
    rel = path.lstrip("/")
    return ROOT / (rel + "index.html" if rel == "" or rel.endswith("/") else rel)


class Doc(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.links, self.ids, self.imgs, self.h1, self.meta, self.alts, self.lang = [], [], [], 0, {}, [], None
        self.canon, self.ld = None, []
        self._ld = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html":
            self.lang = a.get("lang")
        if "id" in a:
            self.ids.append(a["id"])
        if tag == "a" and "href" in a:
            self.links.append(a["href"])
        if tag == "img":
            self.imgs.append(a)
        if tag == "h1":
            self.h1 += 1
        if tag == "meta":
            k = a.get("name") or a.get("property")
            if k:
                self.meta[k] = a.get("content", "")
        if tag == "link" and a.get("rel") == "canonical":
            self.canon = a.get("href")
        if tag == "link" and a.get("rel") == "alternate" and a.get("hreflang"):
            self.alts.append((a["hreflang"], a["href"]))
        if tag == "link" and a.get("rel") in ("stylesheet", "preload", "icon"):
            self.links.append(a["href"])
        if tag in ("script", "source") and (a.get("src") or a.get("srcset")):
            self.links.append(a.get("src") or a["srcset"].split()[0])
        if tag == "script" and a.get("type") == "application/ld+json":
            self._ld = True

    def handle_data(self, data):
        if self._ld:
            self.ld.append(data)

    def handle_endtag(self, tag):
        if tag == "script":
            self._ld = False


def parse(p):
    d = Doc()
    d.feed(p.read_text())
    return d


def local_target(href, page_path):
    href = href.split("#")[0].split("?")[0]
    if not href or href.startswith(("mailto:", "tel:", "http://", "https://", "data:")):
        return None
    if not href.startswith("/"):
        href = "/" + str((Path(page_path).parent / href)).lstrip("/") if not page_path.endswith("/") else page_path + href
    t = ROOT / href.lstrip("/")
    if href.endswith("/"):
        t = t / "index.html"
    return t


def static_checks():
    pages = {}
    for key in S.PAGES:
        for lang in S.LANGS:
            path = S.PAGES[key][0 if lang == "en" else 1]
            f = out_file(path)
            if not f.exists():
                fail(f"missing page {path}")
                continue
            pages[(key, lang)] = (path, parse(f))
    for (key, lang), (path, d) in pages.items():
        where = f"{path}"
        if d.lang != lang:
            fail(f"{where}: html lang {d.lang!r}, expected {lang!r}")
        if d.h1 != 1:
            fail(f"{where}: {d.h1} h1 elements")
        dup = {i for i in d.ids if d.ids.count(i) > 1}
        if dup:
            fail(f"{where}: duplicate ids {sorted(dup)}")
        for k in ("description", "og:title", "og:description", "og:image", "og:url", "og:locale"):
            if not d.meta.get(k):
                fail(f"{where}: missing meta {k}")
        if d.canon != S.BASE + path:
            fail(f"{where}: canonical {d.canon}")
        want = {("en", S.BASE + S.PAGES[key][0]), ("id", S.BASE + S.PAGES[key][1]), ("x-default", S.BASE + S.PAGES[key][0])}
        if set(d.alts) != want:
            fail(f"{where}: hreflang {sorted(d.alts)}")
        for img in d.imgs:
            if "alt" not in img:
                fail(f"{where}: img without alt {img.get('src')}")
            if not img.get("width") or not img.get("height"):
                fail(f"{where}: img without width/height {img.get('src')}")
        for href in d.links:
            t = local_target(href, path)
            if t is not None and not t.exists():
                fail(f"{where}: broken link {href}")
        for block in d.ld:
            try:
                json.loads(block)
            except ValueError as e:
                fail(f"{where}: invalid JSON-LD {e}")
        if "googlesyndication" in out_file(path).read_text() and not S.ADSENSE["client"]:
            fail(f"{where}: AdSense code present without a configured client")
    # fragment links inside pages
    for (key, lang), (path, d) in pages.items():
        for href in d.links:
            if "#" in href and not href.startswith(("http", "mailto")):
                base, frag = href.split("#", 1)
                target = out_file(path) if base == "" else local_target(base, path)
                if target and target.exists() and frag and f'id="{frag}"' not in target.read_text():
                    fail(f"{path}: link {href} points to a missing anchor")
    # legal texts byte-for-byte equal to main
    for name in ("privacy", "terms", "delete-account"):
        orig = subprocess.run(["git", "show", f"origin/main:{name}.html"], cwd=ROOT, capture_output=True, text=True).stdout
        o = orig[orig.index('<main id="main">') + 16:orig.index("</main>")]
        new = (ROOT / f"{name}.html").read_text()
        if o not in new:
            fail(f"{name}.html: legal content differs from main")
        else:
            notes.append(f"{name}.html: legal content identical to main ({len(o)} bytes)")
    # account deletion link
    for f in ("delete-account.html", "id/delete-account/index.html"):
        if "https://creatorcue-46aad.web.app/delete-account" not in (ROOT / f).read_text():
            fail(f"{f}: Firebase deletion link missing")
    # app links that must keep working
    for p in ("privacy.html", "terms.html", "delete-account.html", "CNAME", "robots.txt", "sitemap.xml"):
        if not (ROOT / p).exists():
            fail(f"missing {p}")
    if (ROOT / "CNAME").read_text().strip() != "nextframestudio.online":
        fail("CNAME changed")
    # sitemap and robots
    tree = ET.parse(ROOT / "sitemap.xml")
    ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    locs = [e.text for e in tree.getroot().findall("s:url/s:loc", ns)]
    if len(locs) != len(S.PAGES) * len(S.LANGS):
        fail(f"sitemap has {len(locs)} URLs")
    for loc in locs:
        if not out_file(loc.replace(S.BASE, "")).exists():
            fail(f"sitemap URL without a page: {loc}")
    robots = (ROOT / "robots.txt").read_text()
    if f"Sitemap: {S.BASE}/sitemap.xml" not in robots or "Disallow: /\n" in robots:
        fail("robots.txt")
    # no private addresses
    for f in ROOT.rglob("*.html"):
        if re.search(r"[\w.+-]+@gmail\.com", f.read_text()):
            fail(f"{f.relative_to(ROOT)}: contains a Gmail address")
    notes.append(f"{len(pages)} pages, {len(locs)} sitemap URLs checked")


def browser_checks(base):
    from playwright.sync_api import sync_playwright
    sizes = {"phone 390": (390, 844), "Fold 5 cover 344": (344, 882), "Fold 5 inner 690": (690, 829),
             "tablet 1024": (1024, 768), "desktop 1440": (1440, 900)}
    paths = [S.PAGES[k][i] for k in S.PAGES for i in (0, 1)] + ["/404.html"]
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        for label, (w, h) in sizes.items():
            ctx = b.new_context(viewport={"width": w, "height": h}, is_mobile=w < 800, has_touch=w < 800)
            pg = ctx.new_page()
            errors = []
            pg.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
            pg.on("pageerror", lambda e: errors.append(str(e)))
            pg.on("requestfailed", lambda r: errors.append("request failed " + r.url))
            for path in paths:
                errors.clear()
                pg.goto(base + path, wait_until="networkidle")
                over = pg.evaluate("document.documentElement.scrollWidth - document.documentElement.clientWidth")
                if over > 1:
                    fail(f"{label} {path}: horizontal overflow {over}px")
                small = pg.evaluate("""[...document.querySelectorAll('a,button,select,input,textarea,summary')].filter(e=>{
                    const r=e.getBoundingClientRect(); const cs=getComputedStyle(e);
                    return r.width>0 && r.height>0 && cs.visibility!=='hidden' && e.closest('main,header') && !e.closest('.crumbs,.prose,.toc,p,dd,li,.fine')
                      && (r.height<40 || r.width<40)}).map(e=>(e.textContent||e.name||'').trim().slice(0,30)+' '+Math.round(e.getBoundingClientRect().width)+'x'+Math.round(e.getBoundingClientRect().height))""")
                if w < 800 and small:
                    notes.append(f"{label} {path}: small touch targets {small[:4]}")
                if errors:
                    fail(f"{label} {path}: {errors}")
            # mobile menu
            if w < 1100:
                pg.goto(base + "/", wait_until="networkidle")
                pg.click(".nav-toggle")
                pg.wait_for_timeout(350)
                hidden = pg.evaluate("""[...document.querySelectorAll('#site-nav a')].filter(a=>{const r=a.getBoundingClientRect();
                    const e=document.elementFromPoint(r.left+r.width/2, r.top+r.height/2); return !(e && a.contains(e));}).map(a=>a.textContent)""")
                if hidden:
                    fail(f"{label}: open mobile menu hides {hidden}")
                pg.keyboard.press("Escape")
                pg.wait_for_timeout(350)
                if pg.get_attribute(".nav-toggle", "aria-expanded") != "false":
                    fail(f"{label}: Escape did not close the menu")
            ctx.close()
        # language switch goes to the equivalent page
        ctx = b.new_context(viewport={"width": 1440, "height": 900})
        pg = ctx.new_page()
        for key in S.PAGES:
            pg.goto(base + S.PAGES[key][0], wait_until="domcontentloaded")
            pg.click(".lang a[hreflang='id']")
            pg.wait_for_load_state("domcontentloaded")
            if not pg.url.endswith(S.PAGES[key][1]):
                fail(f"language switch on {key} went to {pg.url}")
        # advertising slot: hidden until configured, sits between header and hero in preview
        pg.goto(base + "/", wait_until="networkidle")
        if pg.is_visible(".ad-band"):
            fail("ad band visible without AdSense configuration")
        pg.goto(base + "/?ad-preview=1", wait_until="networkidle")
        hb = pg.locator(".site-header").bounding_box()
        ab = pg.locator(".ad-band").bounding_box()
        hr = pg.locator(".hero").bounding_box()
        if not (ab and hb["y"] + hb["height"] <= ab["y"] + 1 and ab["y"] + ab["height"] <= hr["y"] + 1):
            fail(f"ad band position header={hb} ad={ab} hero={hr}")
        else:
            notes.append(f"ad slot (preview) sits below the header and above the hero: {round(ab['height'])}px tall at 1440 wide")
        # backgrounds actually used
        img = pg.evaluate("getComputedStyle(document.querySelector('.hero .bg-photo')).backgroundImage")
        if "data-room-blue-corridor" not in img:
            fail(f"hero background is not the supplied image: {img[:120]}")
        else:
            notes.append("hero uses the supplied background image: " + re.search(r'[\w-]+\.(avif|webp)', img).group(0))
        # reduced motion: no particles, no animation
        rctx = b.new_context(viewport={"width": 1440, "height": 900}, reduced_motion="reduce")
        rp = rctx.new_page()
        rp.goto(base + "/", wait_until="networkidle")
        if rp.evaluate("getComputedStyle(document.querySelector('.particles')).display") != "none":
            fail("particles shown with reduced motion")
        rctx.close()
        ctx.close()
        b.close()


if __name__ == "__main__":
    static_checks()
    if "--browser" in sys.argv:
        browser_checks(sys.argv[sys.argv.index("--browser") + 1].rstrip("/"))
    for n in notes:
        print("note:", n)
    for f in fails:
        print("FAIL:", f)
    print(f"{len(fails)} failure(s)")
    sys.exit(1 if fails else 0)
