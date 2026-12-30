import re,json,html
from pathlib import Path
catalog=Path(__file__).parent
def localize(src,lookup):
    def sub(m):
        s=m[0]
        if s.startswith(('<script','<style','<svg','<!--')): return s
        def tr(x):
            t=html.unescape(x.strip())
            if not re.search('[A-Za-z]{2}',t) or re.match(r'^(https?:|www\.|[\w.-]+@|@|HyperFab$)',t):return x
            return x.replace(x.strip(),html.escape(lookup(t),quote=True))
        if s.startswith('<'):
            if 'hreflang=' in s:return s
            if s.startswith('<meta') and re.search('"(description|keywords|(?:og|twitter):(?:title|description|image:alt))"',s):
                return re.sub('content="([^"]+)"',lambda a:'content="'+tr(a[1])+'"',s)
            return re.sub(r'( (?:alt|aria-label|data-open|data-close|title|placeholder)=")([^"]+)"',lambda a:a[1]+tr(a[2])+'"',s)
        return tr(s)
    return re.sub(r'<script\b.*?</script>|<style\b.*?</style>|<svg\b.*?</svg>|<!--.*?-->|<[^>]+>|[^<]+',sub,src,flags=re.S)

def generate(pages,written,write,market):
    translations={}
    from glance_v32 import ITEMS
    from directory_v33 import LABELS
    for f in sorted(catalog.glob('ar_*_v2.json')):
        translations.update(json.loads(f.read_text()))
    translations.update({en: ar for _, en, ar in LABELS.values() if en not in translations})
    from ordering_v34 import PORTFOLIO
    translations.update({en: ar for _, fa, en, ar in PORTFOLIO})
    from portfolio_v35 import AR
    translations.update(AR)
    for _, fa, en, ar in ITEMS:
        for source, target in zip(en, ar):
            translations.setdefault(source, target)
    for j in range(5):
        translations[market.titles[1][j]]=market.titles[2][j]
        translations[market.titles[1][j]+' | HyperFab']=market.titles[2][j]+' | هايبرفب'
    for j in range(3):
        translations[market.copy[1][j]]=market.copy[2][j]
    def tr(t):
        value=translations.get(t,t)
        return html.unescape(value).replace('هايبرفاب','هايبرفب').replace(' ⁇ ',' ').replace('→','←')
    urls=[]
    for p in pages:
        if p['lang']!='en':continue
        slug=p['path'][4:]
        depth=p['file'].count('/')
        url=market.SITE+'/ar/'+slug
        src=written[p['file']]
        src=src.replace(market.switch(1,slug,depth),'<!--switch-->')
        def required(key):
            if key not in translations:
                raise ValueError(f"Missing Arabic translation on {url}: {key}")
            return tr(key)
        src=localize(src,required)
        src=src.replace('lang="en" dir="ltr"','lang="ar-IQ" dir="rtl"')
        src=src.replace('og:locale:alternate" content="ar_IQ"','og:locale:alternate" content="en_US"').replace('og:locale" content="en_US"','og:locale" content="ar_IQ"')
        src=src.replace('href="'+'../'*depth+'en/', 'href="'+'../'*depth+'ar/')
        src=src.replace('<!--switch-->',market.switch(2,slug,depth))
        src=src.replace('rel="canonical" href="'+market.SITE+p['path']+'"','rel="canonical" href="'+url+'"')
        src=src.replace('property="og:url" content="'+market.SITE+p['path']+'"','property="og:url" content="'+url+'"')
        def schema(m):
            def translate(x):
                if isinstance(x,dict):return {k:translate(v) for k,v in x.items()}
                if isinstance(x,list):return [translate(t) for t in x]
                if isinstance(x,str):
                    if x=='en':return 'ar-IQ'
                    if x.startswith(market.SITE+'/en/'):return x.replace(market.SITE+'/en/',market.SITE+'/ar/',1)
                    if '<' in x and '>' in x:
                        return localize(x,tr).replace(market.SITE+'/en/',market.SITE+'/ar/')
                    return tr(x)
                return x
            data=translate(json.loads(m[1]))
            return '<script type="application/ld+json">'+json.dumps(data,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')+'</script>'
        src=re.sub(r'<script type="application/ld\+json">(.*?)</script>',schema,src,flags=re.S)
        src=re.sub(r'[ \t]+\n','\n',src)
        write('ar/'+slug+'index.html',src)
        urls.append(url)
        if slug.rstrip('/') in market.slugs[:3] + ['portfolio', 'video-blog']:
            urls.extend([market.SITE+'/'+slug,market.SITE+'/en/'+slug])
    return urls
