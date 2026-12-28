#!/usr/bin/env python
# -*- coding: utf-8 -*- #
from __future__ import unicode_literals
from datetime import datetime
import os
import re
import tomllib

AUTHOR = 'Haining Wang'
SITENAME = "Haining Wang"
SITETITLE = "Haining Wang, Ph.D."
SIDEBAR_GROUPS = [
    ["Postdoctoral Fellow"],
    ["Biostatistics & Health Data Science"],
    ["School of Medicine", "Indiana University"],
]
HOME_TITLE = "Haining Wang, PhD | NLP and Health Data Science | Indiana University"
SITEDESCRIPTION = ("Haining Wang, PhD, is a postdoctoral fellow in Biostatistics and Health Data Science at "
                   "Indiana University School of Medicine (IU). Haining builds NLP and large language model methods for "
                   "real-world health data, and studies research policy, AI fairness in libraries, and stylometry.")
SITEURL = 'https://hainingwang.org'
SITELOGO = "/images/profile.png"
FAVICON = "/images/favicon.ico"
BROWSER_COLOR = '#5c8374'

USE_GOOGLE_FONTS = True
HOME_HIDE_TAGS = True
DISABLE_URL_HASH = True

MAIN_MENU = True

PATH = 'content'

# Regional Settings
TIMEZONE = 'America/Indiana/Indianapolis'
DATE_FORMATS = {"en": "%b %d, %Y"}

# License
COPYRIGHT_YEAR = datetime.now().year
COPYRIGHT_NAME = 'Haining Wang'

I18N_TEMPLATES_LANG = 'en'
DEFAULT_LANG = 'en'
OG_LOCALE = 'en_US'
LOCALE = 'en_US'

# No plugins: explicit [] stops Pelican from auto-loading installed namespace plugins
# (pelican-seo was silently injecting duplicate canonical/OG/JSON-LD tags).
PLUGINS = []

DISPLAY_PAGES_ON_MENU = False
DEFAULT_PAGINATION = 5
SUMMARY_MAX_LENGTH = 175

# Appearance
THEME = "../pelican-themes/Flex"
# TYPOGRIFY = True

# Feeds
FEED_ALL_ATOM = None
AUTHOR_FEED_ATOM = None
AUTHOR_FEED_RSS = None
CATEGORY_FEED_ATOM = None
CATEGORY_FEED_RSS = None
TRANSLATION_FEED_ATOM = None



# ROBOTS = "index, follow"

CUSTOM_CSS = "static/custom.css?v=13"
# CUSTOM_CSS = "../pelican-themes/Flex/static/stylesheet/dark-theme.min.css"
EXTRA_PATH_METADATA = {
    "extra/CNAME": {"path": "CNAME"},
    "extra/favicon.ico": {"path": "favicon.ico"},
    "extra/chat-widget.js": {"path": "static/chat-widget.js"},
    "extra/site.js": {"path": "static/site.js"},
    "extra/plates.js": {"path": "static/plates.js"},
    "extra/plates-data.json": {"path": "static/plates-data.json"},
    "extra/.nojekyll": {"path": ".nojekyll"},  # GitHub Pages: serve every file as-is (no Jekyll)
    "extra/bolaud.js": {"path": "static/bolaud.js"},
    "extra/robots.txt": {"path": "robots.txt"},
    "extra/google6a4ae6271ad574af.html": {"path": "google6a4ae6271ad574af.html"},
    "extra/teaching-redirect.html": {"path": "teaching.html"},  # old URL of the Teaching page (moved to /teaching/ on 2026-10-11)  # Google Search Console ownership; keep
    "extra/llms.txt": {"path": "llms.txt"},
    "extra/llms-full.txt": {"path": "llms-full.txt"},
    "extra/custom.css": {"path": "static/custom.css"},
}

THEME_COLOR_AUTO_DETECT_BROWSER_PREFERENCE = True

LINKS_IN_NEW_TAB = 'external'

# Social widget
# SOCIAL = (
#         ('GitHub', 'https://github.com/Wang-Haining'),
#         # ('Facebook', 'https://www.facebook.com/haining.wang.56/'),
#         # ('Twitter', 'https://twitter.com/Haining_Wang_'),
# )

SOCIAL = ()
SIDEBAR_LINKS = [  # (icon classes, url, label)
    ("fa-solid fa-envelope", "/contact", "Email"),  # mailto is filled in by site.js, never in the HTML
    ("fa-solid fa-graduation-cap", "https://scholar.google.com/citations?user=zvrO0WMAAAAJ", "Google Scholar"),
    ("fa-brands fa-github-alt", "https://github.com/Wang-Haining", "GitHub"),
]
SAME_AS = [
    "https://scholar.google.com/citations?user=zvrO0WMAAAAJ",
    "https://orcid.org/0000-0002-1196-0918",
    "https://github.com/Wang-Haining",
    "https://twitter.com/Haining_Wang_",
]
KNOWS_ABOUT = [
    "Natural language processing", "Large language models", "Clinical NLP", "Computational phenotyping",
    "Electronic health records", "Real-world data", "Health data science", "Medical informatics",
    "Health disparities", "Social determinants of health", "Metascience", "Science of science", "Research policy",
    "NIH and NSF funding", "Open access and public access policy", "AI fairness", "Library reference services",
    "Accessible science communication", "Stylometry", "Authorship attribution", "Adversarial stylometry",
]
BUILD_DATE = datetime.now().strftime("%Y-%m-%d")
ROBOTS = "index, follow, max-image-preview:large"

LINKS = ()


# SEO
SITE_DESCRIPTION = (
    "Haining Wang, Indiana University, IU School of Medicine, information science, natural language processing, language modeling, data science, machine learning, deep learning, biomedical informatics, computational humanities, computational social sciences, artificial intelligence, AI, data science, health data science"
)

# DISQUS_FILTER = True
# UTTERANCES_FILTER = True
# COMMENTBOX_FILTER = True

# Static files
STATIC_PATHS = [
    'images',
    'pages',
    'extra/CNAME',
    "extra/robots.txt",
    "extra/google6a4ae6271ad574af.html",
    "extra/teaching-redirect.html",
    "extra/llms.txt",
    "extra/llms-full.txt",
    "extra/site.js",
    "extra/plates.js",
    "extra/plates-data.json",
    "extra/chat-widget.js",
    "extra/bolaud.js",
    "extra/custom.css",
    "extra/fonts",
    "extra/.nojekyll",
    "teaching/stylometry",  # self-contained Pyodide lab, copied byte-for-byte to /teaching/stylometry/
]
# The lab folder holds README/DATA_NOTES .md files: keep Pelican from reading them as articles.
ARTICLE_EXCLUDES = ["pages", "teaching"]


# Uncomment following line if you want document-relative URLs when developing
RELATIVE_URLS = True

MENUITEMS = (('Research', "/research"),
             ('Teaching', "/teaching/"),
             ('Resource', "/resource"),
             ('Contact', "/contact")
            # ('Blog', '/blog/')
             )
# code highlighting
PYGMENTS_STYLE = "monokai"

GITHUB_URL = 'https://github.com/Wang-Haining/Wang-Haining.github.io-src'


ARTICLE_HIDE_TRANSLATION = False

DISPLAY_CATEGORIES_ON_MENU = False
# USE_FOLDER_AS_CATEGORY = True

LOAD_CONTENT_CACHE = False
FILENAME_METADATA = '(?P<title>.*)'
DELETE_OUTPUT_DIRECTORY = False

OUTPUT_RETENTION = [".gitignore", ".git"]

# OUTPUT_PATH = 'output/blog'
# INDEX_SAVE_AS = 'blog/index.html'
# INDEX_URL = 'blog/'

OUTPUT_PATH = 'output'
# Pages only: no blog index, tag, category, author, or archive pages.
DIRECT_TEMPLATES = []
INDEX_SAVE_AS = ''
TEMPLATE_PAGES = {'sitemap.xml': 'sitemap.xml'}

# Template overrides (chat widget injection)
THEME_TEMPLATES_OVERRIDES = ['templates']
# Treat .html files under content/ as static files (e.g., the Search Console verification file), not pages.
READERS = {"html": None}

# Publications for /research (single source: data/publications.toml)
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "publications.toml"), "rb") as _f:
    _data = tomllib.load(_f)
PUBLICATIONS = _data["pub"]
MEDIA = _data.get("media", [])  # "In the Media" list at the bottom of /research
PUB_SECTIONS = [("journal", "Journal articles"), ("conference", "Conference papers"), ("book", "Books"),
                ("chapter", "Book chapters"), ("preprint", "Preprints")]
PUB_TAGS = [("nlp", "NLP"), ("health", "Health"), ("metasci", "Metascience")]
PUB_LINK_KINDS = {  # kind: (label, icon classes)
    "pdf": ("PDF", "fa-solid fa-file-pdf"),
    "read": ("Read", "fa-solid fa-book-open"),
    "code": ("Code", "fa-solid fa-code"),
    "data": ("Data", "fa-solid fa-database"),
    "demo": ("Demo", "fa-solid fa-play"),
    "slides": ("Slides", "fa-solid fa-person-chalkboard"),
    "poster": ("Poster", "fa-solid fa-image"),
    "preprint": ("Preprint", "fa-solid fa-file-lines"),
}

# Self-hosted Source Sans Pro / Source Code Pro (replaces the Google Fonts request, 2026-11-15).
# Each file is mapped one by one: a directory key in EXTRA_PATH_METADATA collapses all files into one.
import os as _os
_FONT_DIR = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "content", "extra", "fonts")
for _f in sorted(_os.listdir(_FONT_DIR)):
    EXTRA_PATH_METADATA["extra/fonts/" + _f] = {"path": "static/fonts/" + _f}

# Curly quotes and apostrophes in page text (dashes and dots stay as typed).
MARKDOWN = {
    "extension_configs": {
        "markdown.extensions.codehilite": {"css_class": "highlight"},
        "markdown.extensions.extra": {},
        "markdown.extensions.meta": {},
        "markdown.extensions.smarty": {"smart_dashes": False, "smart_ellipses": False},
    },
    "output_format": "html5",
}


def _curly(text):
    """Same for the plain strings in data/publications.toml."""
    text = re.sub(r"(^|[\s(\[])'", "\\1\u2018", re.sub(r"'(?=\d\d\b)", "\u2019", str(text))).replace("'", "\u2019")
    return re.sub(r'(^|[\s(\[\u2018])"', "\\1\u201c", text).replace('"', "\u201d")


JINJA_FILTERS = {"curly": _curly}
