"""Check generated project navigation, guide filters and ordering shortcuts."""
from pathlib import Path
from urllib.parse import urljoin, urlsplit
from xml.etree import ElementTree
import re
from ordering_v34 import BRIEFS, PORTFOLIO, CATEGORIES

root = Path(__file__).resolve().parents[1]
pages = {urlsplit(el.text).path: (root / urlsplit(el.text).path[1:] / 'index.html').read_text()
         for el in ElementTree.parse(root/'sitemap.xml').findall('.//{*}loc')}
assert len(BRIEFS)==21
for key, variants in BRIEFS.items():
    assert len(variants)==3 and all(len(v)==3 and all(v) for v in variants), key
for url, doc in pages.items():
    lang = next((p for p in ('/ar/', '/en/') if url.startswith(p)), '/')
    header = doc.split('<header',1)[1].split('</header>',1)[0]
    for group, *_ in PORTFOLIO[1:]:
        assert 'portfolio/#'+group+'"' in header, url
    for ref in re.findall(r'href="([^"]*#[^"]+)"', doc):
        target = urlsplit(urljoin(url,ref))
        if target.netloc or target.fragment not in {'files','inspection','milling','videos','projects','works','technical'}:
            continue
        assert target.path.startswith(lang) and f'id="{target.fragment}"' in pages[target.path], (url,ref)
    if url==lang+'guides/':
        for code,*_,keys in CATEGORIES:
            assert doc.count(f'data-category="{code}"')==len(keys.split())
            assert doc.count(f'data-group="{code}"')==1
        assert 'class="more34 files34"' in doc
    if url==lang+'portfolio/':
        assert doc.count('class="wrap shortcuts34"')==1
    if 'id="example34"' in doc:
        assert doc.index('id="files"')<doc.index('id="example34"')
        assert 'ordering-v34.js' in doc
assert sum('id="example34"' in doc for doc in pages.values()) == len(BRIEFS)*3
print(f'{len(pages)} pages, {len(BRIEFS)*3} briefs and all category targets verified')
