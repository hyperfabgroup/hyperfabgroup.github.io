"""Run after build.py. Verify parallel navigation, page layout and metadata."""
import json
import re
from pathlib import Path
from urllib.parse import urljoin, urlsplit
from xml.etree import ElementTree
from common import SITE
from markets_v1 import prefix, langs, slugs

root = Path(__file__).resolve().parents[1]
urls = [loc.text for loc in ElementTree.parse(root / 'sitemap.xml').findall('.//{*}loc')]
paths = [urlsplit(url).path for url in urls]
base = [path[1:] for path in paths if not path.startswith(('/ar/', '/en/'))]
assert len(paths) == len(set(paths)) == len(base) * len(langs)
for slug in base:
    group = [SITE + p + slug for p in prefix]
    expected = None
    for i, url in enumerate(group):
        assert url in urls, url
        doc = (root / (prefix[i][1:] + slug + 'index.html')).read_text()
        assert f'<link rel="canonical" href="{url}">' in doc, url
        assert doc.count('<h1>') == 1, url
        for lang, target in zip(langs, group):
            assert f'<link rel="alternate" hreflang="{lang}" href="{target}">' in doc, url
        switch = re.findall(r'<a class="icon-btn lang-btn" [^>]*href="([^"]+)"', doc)
        assert {urljoin(url, link) for link in switch} == set(group) - {url}, url
        sections = re.findall(r'<(?:section|header|footer)\b[^>]*>', doc)
        sections = [re.sub(' aria-label="[^"]*"', "", tag) for tag in sections]
        if expected is None:
            expected = sections
        assert sections == expected, url
        for data in re.findall(r'<script type="application/ld\+json">(.*?)</script>', doc, re.S):
            json.loads(data)
        if not slug:
            menu = doc.split('<nav class="priority-links">')[1].split('</nav>')[0]
            assert re.findall('href="([^"]+)"', menu) == [s + '/' for s in slugs], url
print(f'{len(base)} routes, {len(urls)} pages verified')
