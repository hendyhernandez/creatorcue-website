"""NextFrame Studio website: pages, URLs, metadata and interface text for English and Indonesian.

Everything the generator (build.py) needs to know about the site lives here. Page bodies are in build/pages/<lang>/.
"""

BASE = "https://nextframestudio.online"
EMAIL = "support@nextframestudio.online"
NAME = "NextFrame Studio"
LANGS = ("en", "id")
LOCALE = {"en": "en_AU", "id": "id_ID"}
HTML_LANG = {"en": "en", "id": "id"}

# Google AdSense. The client ID may be set for site-ownership verification before approval.
# Ad units stay disabled until a real slot ID is configured; the prepared ad band remains off.
ADSENSE = {"client": "ca-pub-4356788422601548", "slot_top": "", "slot_content": ""}

# Google Analytics 4 measurement ID for the public website (English and Indonesian pages).
GA4_ID = "G-SCKWTMDW8V"
# Setting both values also publishes the prepared advertising disclosure in the website part of the Privacy Policy
# (build/pages/<lang>/ads-disclosure-on.html) instead of the "no ads" text (ads-disclosure-off.html).

# Effective date of the website part of the Privacy Policy. Set it to the publishing date when this goes live.
WEBSITE_PRIVACY_EFFECTIVE = {"en": "9 December 2026", "id": "9 Desember 2026"}

# key: (English URL path, Indonesian URL path, body template, nav item, background slots used on the page)
PAGES = {
    "home":       ("/",                     "/id/",                     "home",       "home"),
    "services":   ("/services/",            "/id/services/",            "services",   "services"),
    "work":       ("/work/",                "/id/work/",                "work",       "work"),
    "products":   ("/products/",            "/id/products/",            "products",   "products"),
    "creatorcue": ("/products/creatorcue/", "/id/products/creatorcue/", "creatorcue", "products"),
    "about":      ("/about/",               "/id/about/",               "about",      "about"),
    "insights":   ("/insights/",            "/id/insights/",            "insights",   "insights"),
    "contact":    ("/contact/",             "/id/contact/",             "contact",    "contact"),
    # Legal pages keep their existing English URLs: the CreatorCue app and Google Play link to them.
    "privacy":    ("/privacy.html",         "/id/privacy/",             "privacy",    None),
    "terms":      ("/terms.html",           "/id/terms/",               "terms",      None),
    "delete":     ("/delete-account.html",  "/id/delete-account/",      "delete",     None),
}
PARENT = {"creatorcue": "products"}

NAV = ("home", "services", "work", "products", "about", "insights", "contact")

T = {
    "en": {
        "nav": {"home": "Home", "services": "Services", "work": "Our Work", "products": "Products", "about": "About Us", "insights": "Insights", "contact": "Contact", "studio": "Studio", "promotion": "Digital promotion", "product_design": "Product design", "video": "Video production", "photography": "Photography", "technology": "Creative technology"},
        "skip": "Skip to content", "menu": "Menu", "close": "Close", "main_nav": "Main",
        "lang_label": "Language", "lang_name": "English", "other_lang_name": "Bahasa Indonesia",
        "ad_label": "Advertisement",
        "ad_preview": "Reserved advertising space · 728 × 90 on wide screens, 320 × 100 on phones",
        "home_label": "NextFrame Studio home",
        "footer_blurb": "A technology and creative studio for small businesses: digital promotion, product design, video, photography and the software that ties them together.",
        "footer_studio": "Studio", "footer_products": "Products", "footer_legal": "Legal",
        "privacy": "Privacy Policy", "terms": "Terms of Use", "delete": "Delete Account",
        "support": "CreatorCue support",
        "rights": "© 2026 NextFrame Studio. All rights reserved.",
        "gp_tm": "Google Play is a trademark of Google LLC.",
        "crumb_home": "Home", "breadcrumb": "Breadcrumb",
        "nf_title": "Page not found", "nf_text": "This page isn't here. The link may be old or mistyped.",
        "nf_home": "Go to the home page",
    },
    "id": {
        "nav": {"home": "Beranda", "services": "Layanan", "work": "Karya Kami", "products": "Produk", "about": "Tentang Kami", "insights": "Wawasan", "contact": "Kontak", "studio": "Studio", "promotion": "Promosi digital", "product_design": "Desain produk", "video": "Produksi video", "photography": "Fotografi", "technology": "Teknologi kreatif"},
        "skip": "Langsung ke konten", "menu": "Menu", "close": "Tutup", "main_nav": "Utama",
        "lang_label": "Bahasa", "lang_name": "Bahasa Indonesia", "other_lang_name": "English",
        "ad_label": "Iklan",
        "ad_preview": "Ruang iklan yang disiapkan · 728 × 90 di layar lebar, 320 × 100 di ponsel",
        "home_label": "Beranda NextFrame Studio",
        "footer_blurb": "Studio teknologi dan kreatif untuk usaha kecil: promosi digital, desain produk, video, fotografi, dan perangkat lunak yang menyatukan semuanya.",
        "footer_studio": "Studio", "footer_products": "Produk", "footer_legal": "Legal",
        "privacy": "Kebijakan Privasi", "terms": "Ketentuan Penggunaan", "delete": "Hapus Akun",
        "support": "Dukungan CreatorCue",
        "rights": "© 2026 NextFrame Studio. Hak cipta dilindungi.",
        "gp_tm": "Google Play adalah merek dagang Google LLC.",
        "crumb_home": "Beranda", "breadcrumb": "Navigasi jejak",
        "nf_title": "Halaman tidak ditemukan", "nf_text": "Halaman ini tidak ada. Tautannya mungkin lama atau salah ketik.",
        "nf_home": "Ke beranda",
    },
}

META = {
    "home": {
        "en": ("NextFrame Studio — Technology + Creative Studio",
               "NextFrame Studio is a technology and creative studio for small businesses: digital promotion, product design, video production, photography and software, from idea to launch."),
        "id": ("NextFrame Studio — Studio Teknologi + Kreatif",
               "NextFrame Studio adalah studio teknologi dan kreatif untuk usaha kecil: promosi digital, desain produk, produksi video, fotografi, dan perangkat lunak, dari ide sampai peluncuran."),
    },
    "services": {
        "en": ("Services — NextFrame Studio",
               "Digital promotion and marketing, product design, video production, photography, and creative technology solutions for small businesses."),
        "id": ("Layanan — NextFrame Studio",
               "Promosi dan pemasaran digital, desain produk, produksi video, fotografi, serta solusi teknologi kreatif untuk usaha kecil."),
    },
    "work": {
        "en": ("Our Work — NextFrame Studio",
               "What NextFrame Studio has built, starting with the CreatorCue app, and clearly labelled concept studies that show how we approach a brief."),
        "id": ("Karya Kami — NextFrame Studio",
               "Apa yang telah dibangun NextFrame Studio, dimulai dari aplikasi CreatorCue, serta studi konsep berlabel jelas yang menunjukkan cara kami menangani brief."),
    },
    "products": {
        "en": ("Products — NextFrame Studio",
               "Products designed and built by NextFrame Studio, including CreatorCue, a teleprompter camera app for Android."),
        "id": ("Produk — NextFrame Studio",
               "Produk yang dirancang dan dibangun NextFrame Studio, termasuk CreatorCue, aplikasi kamera teleprompter untuk Android."),
    },
    "creatorcue": {
        "en": ("CreatorCue — teleprompter camera for Android · NextFrame Studio",
               "CreatorCue is a teleprompter camera app for Android by NextFrame Studio. Read your script beside the lens, record confident takes, and keep chosen media in My Vault."),
        "id": ("CreatorCue — kamera teleprompter untuk Android · NextFrame Studio",
               "CreatorCue adalah aplikasi kamera teleprompter untuk Android dari NextFrame Studio. Baca naskah di dekat lensa, rekam dengan percaya diri, dan simpan media pilihan di My Vault."),
    },
    "about": {
        "en": ("About Us — NextFrame Studio",
               "NextFrame Studio is an independent technology and creative studio in Australia that helps small businesses with promotion, design, video, photography and software."),
        "id": ("Tentang Kami — NextFrame Studio",
               "NextFrame Studio adalah studio teknologi dan kreatif independen di Australia yang membantu usaha kecil dalam promosi, desain, video, fotografi, dan perangkat lunak."),
    },
    "insights": {
        "en": ("Insights — NextFrame Studio",
               "Practical notes from NextFrame Studio on promotion, design, video, photography and technology for small businesses."),
        "id": ("Wawasan — NextFrame Studio",
               "Catatan praktis dari NextFrame Studio tentang promosi, desain, video, fotografi, dan teknologi untuk usaha kecil."),
    },
    "contact": {
        "en": ("Contact — NextFrame Studio",
               "Tell NextFrame Studio about your project, or get help with CreatorCue. Email support@nextframestudio.online."),
        "id": ("Kontak — NextFrame Studio",
               "Ceritakan proyek Anda kepada NextFrame Studio, atau minta bantuan untuk CreatorCue. Email support@nextframestudio.online."),
    },
    "privacy": {
        "en": ("Privacy Policy — CreatorCue",
               "How the CreatorCue app handles your information: what stays on your phone, what our Sydney server stores, My Vault, support, ads and deletion."),
        "id": ("Kebijakan Privasi — CreatorCue",
               "Ringkasan dalam Bahasa Indonesia tentang cara aplikasi CreatorCue menangani informasi Anda. Versi bahasa Inggris adalah versi yang berlaku."),
    },
    "terms": {
        "en": ("Terms & Conditions — CreatorCue",
               "The terms for using CreatorCue: your account, the free plan, Premium, My Vault, Customer Support and acceptable use."),
        "id": ("Ketentuan Penggunaan — CreatorCue",
               "Ringkasan dalam Bahasa Indonesia tentang ketentuan penggunaan CreatorCue. Versi bahasa Inggris adalah versi yang berlaku."),
    },
    "delete": {
        "en": ("Delete your account — CreatorCue",
               "How to delete your CreatorCue account in the app or on the web, what is deleted, and what is kept for up to 12 months."),
        "id": ("Hapus akun Anda — CreatorCue",
               "Cara menghapus akun CreatorCue di aplikasi atau di web, apa yang dihapus, dan apa yang disimpan hingga 12 bulan."),
    },
}

# Breadcrumb / page names (used in structured data and the visible breadcrumb on inner pages)
PAGE_NAME = {
    "en": {"home": "Home", "services": "Services", "work": "Our Work", "products": "Products", "creatorcue": "CreatorCue",
           "about": "About Us", "insights": "Insights", "contact": "Contact", "privacy": "Privacy Policy",
           "terms": "Terms of Use", "delete": "Delete Account"},
    "id": {"home": "Beranda", "services": "Layanan", "work": "Karya Kami", "products": "Produk", "creatorcue": "CreatorCue",
           "about": "Tentang Kami", "insights": "Wawasan", "contact": "Kontak", "privacy": "Kebijakan Privasi",
           "terms": "Ketentuan Penggunaan", "delete": "Hapus Akun"},
}
