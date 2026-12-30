"""Verify the industrial portfolio and the independent short-video collection."""
from pathlib import Path
import re
from urllib.parse import urljoin
from xml.etree import ElementTree
from media import VIDEOS, video_url

root = Path(__file__).resolve().parents[1]
for pre in ('', 'en/', 'ar/'):
    work = (root/pre/'portfolio/index.html').read_text()
    blog = (root/pre/'video-blog/index.html').read_text()
    assert work.count('class="pf-section"') == 4
    assert work.count('class="work-card"') == 6
    assert work.count('<figure><a href=') == 14
    assert 'class="vid-card"' not in work and 'assets/img/videos/' not in work
    assert blog.count('class="vid-card"') == len(VIDEOS)
    for code,*_ in VIDEOS:
        assert blog.count(f'href="{video_url(code)}"') == 1
        assert video_url(code) not in work
    assert 'mechanism-frame-st37/' in work
for loc in ElementTree.parse(root/'sitemap.xml').findall('.//{*}loc'):
    path=loc.text.split('.io/')[1]
    doc=(root/path/'index.html').read_text()
    prefix=next((p for p in ('en/', 'ar/') if path.startswith(p)), '')
    menu=doc.split('id="hfNav"')[1].split('</nav>')[0]
    links=[urljoin('/'+path,x) for x in re.findall('href="([^"]+)"',menu)]
    assert links.count('/'+prefix+'video-blog/')==1, path
    assert 'portfolio/#videos' not in doc
print('All menus and three portfolio/video pairs verified')
