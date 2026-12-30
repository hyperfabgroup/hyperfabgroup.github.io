"""Generate localized service briefs and surface them on the existing routes."""
import json
import re
from html import escape
from pathlib import Path

from common import SITE
from gallery_v31 import GROUPS, gallery
from directory_v33 import card
import ordering_v34 as orders
from markets_v1 import prefix, langs, slugs

GEAR = 'gear-manufacturing'
ONLINE = {'fdm-printing':'fdm','resin-printing':'resin','cnc-machining':'cnc',
          'laser-metal':'laser-metal','laser-nonmetal':'laser-nonmetal','bending':'bending'}
ORDERS = {**ONLINE, '3-axis-cnc':'cnc','4-axis-cnc':'cnc','price-estimator':'fdm',
          'laser-metal':'laser','laser-nonmetal':'laser','bending':'laser'}
KHK = 'https://khkgears.net/new/gear_knowledge/gear_technical_reference/calculation_gear_dimensions.html'


def route(key):
    return key + ('/' if key == GEAR else '-guide/')


def gear_body(t):
    labels = [t('مدول (mm)','Module (mm)','الموديول (mm)'),
              t('تعداد دندانه‌ی اول','Teeth on gear 1','عدد أسنان الترس الأول'),
              t('تعداد دندانه‌ی دوم','Teeth on gear 2','عدد أسنان الترس الثاني')]
    outputs = [t('قطر گام اول','Pitch diameter 1','قطر الخطوة الأول'),
               t('قطر گام دوم','Pitch diameter 2','قطر الخطوة الثاني'),
               t('فاصله‌ی مراکز','Centre distance','المسافة بين المركزين')]
    body = '<figure><img src="../assets/img/gear-cut-v3.webp" alt="{}"><figcaption>{}</figcaption></figure>'.format(
        t('ابزار و دندانه‌ها','Cutter and teeth','الأداة والأسنان'),
        t('نمای نزدیک از برش دندانه در کارگاه','Tooth cutting in the workshop','لقطة مقرّبة لقطع الأسنان في الورشة'))
    body += '<h2>'+t('اگر فقط نمونه‌ی فرسوده دارید','Replacing a worn gear','إذا عندك ترس مستهلك بدون مخطط')+'</h2>'
    body += '<p>'+t(
        'از روبه‌رو و پهلو کنار خط‌کش عکس بگیرید. تعداد دندانه، قطر بیرونی، پهنای دنده و قطر سوراخ را جداگانه گزارش کنید. اگر دندانه شکسته است، عکس چرخ مقابل و فاصله‌ی مرکز دو شفت هم به تشخیص کمک می‌کند. برای چرخ ساده‌ی خارجی استاندارد با ارتفاع کامل و بدون اصلاح پروفیل، تقسیم قطر بیرونی بر تعداد دندانه به‌اضافه‌ی دو، مدول تقریبی را می‌دهد. با قطر بیرونی ۴۴ میلی‌متر و ۲۰ دندانه، مدول حدود ۲ میلی‌متر است. پیش از ساخت، زاویه‌ی فشار و وضعیت سایش باید جداگانه بررسی شوند.',
        'Photograph the face and side next to a ruler. Record tooth count, outside diameter, face width and bore. For broken teeth include the mating gear and shaft spacing. For a standard full-depth external spur gear with zero profile shift, estimate module by dividing the outside diameter by the tooth count plus two. A 44 mm outside diameter with 20 teeth suggests a 2 mm module. Check wear and pressure angle separately before production.',
        'صوّر الترس من الأمام والجانب بجانب مسطرة. اذكر عدد الأسنان والقطر الخارجي وعرض الأسنان وقطر الثقب. إذا كانت الأسنان مكسورة أرسل صورة الترس المقابل والمسافة بين مركزي العمودين. للترس الخارجي المستقيم القياسي كامل العمق من دون إزاحة للبروفيل، اقسم القطر الخارجي على مجموع عدد الأسنان واثنين لتقدير الموديول. إذا كان القطر ٤٤ ملم وعدد الأسنان ٢٠ فالموديول التقريبي ٢ ملم. يجب فحص التآكل وزاوية الضغط قبل التصنيع.')+'</p>'
    body += '<h2>'+t('محاسبه‌ی ابعاد چرخ‌دنده‌ی ساده','Spur gear calculator','حاسبة أبعاد التروس المستقيمة')+'</h2>'
    body += '<p>'+t('فقط برای دو چرخ‌دنده‌ی ساده‌ی خارجی استاندارد با مدول و زاویه‌ی فشار یکسان و بدون جابه‌جایی پروفیل. این محاسبه استحکام یا تداخل دندانه‌ها را بررسی نمی‌کند.',
        'For standard external spur gears of equal module and pressure angle with zero profile shift. Strength and interference are not evaluated.',
        'لترسين خارجيين مستقيمي الأسنان بنفس الموديول وزاوية الضغط ومن دون إزاحة للبروفيل. لا يتحقق الحساب من المتانة أو تداخل الأسنان.')+'</p>'
    body += '<form id="gear-pair" class="techgrid3">'
    for label,val,step in zip(labels,[2,20,40],[0.001,1,1]):
        body += f'<label>{label}<input type="number" min="{step}" step="{step}" value="{val}" required></label>'
    for label in outputs:
        body += f'<div>{label}<output></output></div>'
    body += f'</form><bdi dir="ltr">d = m × z · a = (d₁ + d₂) / 2</bdi> · <a href="{KHK}">KHK – Calculation of Gear Dimensions</a>'
    caption = t('چرخ‌دنده‌ها در کنار دستگاه','Gears beside the machine','تروس بجانب الماكينة')
    return body + f'<figure><img loading="lazy" src="../assets/img/gear-shop-v3.webp" alt="{caption}"><figcaption>{caption}</figcaption></figure>'


def generate(pages, written, write):
    data = {}
    for group in ('online','industry','extra'):
        data.update(json.loads(Path(__file__).with_name(f'tech_{group}_v3.json').read_text()))
    assert len(data)==21 and all(len(row)==3 and all(len(v)==8 for v in row) for row in data.values())
    keys = slugs + [GEAR] + [k for k in data if k not in slugs+[GEAR]]
    pages.extend(dict(lang='fa',path='/'+route(k)) for k in keys)
    urls = []
    originals = list(written.items())
    for i, pre in enumerate(prefix):
        def t(*variants):
            return variants[i]
        local = {k:list(map(escape,v[i])) for k,v in data.items()}
        directory = t('راهنمای فنی سفارش ساخت','Technical ordering guides','أدلة طلب التصنيع')
        batch = t('برای سفارش بیش از ۱۰۰ عدد چرخ‌دنده با پشتیبانی تماس بگیرید. تعداد، نقشه و شهر تحویل را بفرستید.',
                  'For orders of more than 100 gears, contact support with your quantity, drawing and delivery city.',
                  'لطلب أكثر من ١٠٠ ترس تواصل مع الدعم وأرسل العدد والرسم ومدينة التسليم.')
        def workshop(key, asset):
            mill = key in ('3-axis-cnc','cnc-machining')
            clip = 'milling' if mill else 'stock'
            caption = t('فرزکاری قطعه‌ی گرد در کارگاه همکار','Milling a round part at a partner workshop','تفريز قطعة دائرية في ورشة شريكة') if mill else t('ورق‌های موجود در کارگاه همکار','Sheet stock at a partner workshop','ألواح في ورشة شريكة')
            src = asset+'workshop/'+clip+'-v3'
            result = f'<figure><video controls playsinline muted preload="none" poster="{src}.webp" src="{src}.mp4" aria-label="{caption}"></video><figcaption>{caption}</figcaption></figure>'
            if mill:
                return result
            return result + '<h2>'+t('کنترل جنس پیش از ماشین‌کاری','Checking stock before machining','فحص الخامة قبل التشغيل')+'</h2><p>'+t(
                'در یکی از سفارش‌ها، به درخواست مشتری ترکیب قطعات فلزی خریداری‌شده را با دستگاه پرتابل بررسی کردیم. اگر تشخیص گرید برای سفارش مهم است، استاندارد، گرید مورد انتظار و نیاز به گزارش را پیش از خرید بنویسید. شماره‌ی هر نمونه را به نتیجه‌ی همان قطعه وصل کنید. نام آلیاژ روی نمایشگر هنگام اندازه‌گیری نتیجه‌ی نهایی نیست. برای تفکیک 316 از 316L باید مقدار کربن با روش مناسب یا گواهی معتبر همان ذوب بررسی شود.',
                'For one order we checked purchased metal blanks with a portable analyser at the customer’s request. Specify the standard, grade and reporting requirements before purchase. Match each sample ID to its reading. A suggested grade while the instrument is measuring is provisional. Distinguishing 316 from 316L requires checking carbon by a suitable method or a traceable certificate for that heat.',
                'بناءً على طلب أحد الزبائن فحصنا قطع المعدن المشتراة بجهاز تحليل محمول. حدّد المواصفة والدرجة والتقرير المطلوب قبل الشراء واربط كل قراءة برقم العيّنة. اسم السبيكة الظاهر أثناء القياس مبدئي. للتمييز بين 316 و316L يجب التحقق من نسبة الكربون بطريقة مناسبة أو بشهادة موثوقة لنفس الصهرة.')+'</p>'
        for file, original in originals:
            if not file.startswith(pre[1:]) or (not i and file.startswith(('ar/','en/'))):
                continue
            path = file[len(pre)-1:-10].strip('/')
            root = '../' * (path.count('/')+1 if path else 0)
            asset = root + ('../' if i else '') + 'assets/'
            doc = original.replace('</head>',f'<link rel="stylesheet" href="{asset}technical-v3.css"></head>')
            link = f'<a href="{root}{route(GEAR)}">{local[GEAR][0]}</a>'
            doc = re.sub(r'(<li(?: class="menu-item")?><a href="[^"]*wire-cut/"[^>]*>[^<]+</a></li>)',
                         lambda m:m[1]+f'<li class="menu-item">{link}</li>',doc)
            extra = ''
            if path in ('', 'services', 'industrial'):
                more = t('توضیحات بیشتر','More details','تفاصيل إضافية')
                doc = re.sub(r'(<div class="feature-text">\s*)((?:<p>[^\n]*?</p>)+)(\s*<div class="hfs-dg">)',lambda m:m[1]+f'<details class="more34"><summary>{more}</summary>{m[2]}</details>'+m[3],doc,flags=re.S)
            if path=='portfolio':
                from portfolio_v35 import collection
                doc=doc.replace('</section>', '</section>'+orders.shortcuts(i),1)
                for group, section in collection(i,asset).items():
                    doc=doc.replace(f'<!--workshop-{group}-->',section)
                doc=doc.replace('</head>',f'<script defer src="{asset}portfolio-v35.js"></script></head>')
            if path=='guides':
                doc=doc.replace('</head>',f'<script defer src="{asset}ordering-v34.js"></script></head>')
            if path in ('','industrial'):
                extra = f'<h2>{link}</h2><p>{batch}</p>'
            if path in ('guides','industrial','services',''):
                listing = "".join(orders.row(k, card(k, root+route(k), local[k][0])) for k in keys)
                extra += f'<h2>{directory}</h2>{orders.file_help(i)}{orders.filters(i)}<div class="directory33">{listing}</div>' if path=='guides' else f'<a href="{root}guides/#technical">{directory}</a>'
            if path=='services':
                for key, anchor in ONLINE.items():
                    def compact(m):
                        more = t('کاربرد و جزئیات فنی','Applications and details','الاستخدامات والتفاصيل')
                        guide = t('راهنمای سفارش و نمونه‌ی استعلام','Ordering guide and sample enquiry','دليل الطلب ونموذج الاستفسار')
                        return (m[1]+f'<p>{local[key][4]}</p><details class="more34"><summary>{more}</summary>{m[2]}</details>'
                                +m[3]+f'<a class="techlink3" href="../{route(key)}">{guide}</a></div></article>')
                    doc = re.sub(f'(<article class="svc-detail" id="{anchor}">.*?</h3>)(.*?)(<div class="svc-specs">.*?)</div>\\s*</article>',compact,doc,flags=re.S)
            if path in local:
                shortcut = t('فایل لازم و نمونه‌ی استعلام','Files and sample enquiry','الملفات ونموذج الطلب')
                doc = re.sub(r'(<div class="hfs-hero-btns">.*?</div>)',lambda m:m[1]+f'<a class="shortcut34" href="../{route(path)}#files">{shortcut}</a>',doc,count=1,flags=re.S)
                extra = f'<h2>{directory}</h2><p>{local[path][4]}</p><a href="../{route(path)}">{local[path][1]}</a>'
            if path in ('tekeyab','3-axis-cnc'):
                extra += workshop(path, asset)
            if path in GROUPS and path!='portfolio':
                extra += gallery(path, asset, i)
            if extra:
                block = f'<section class="wrap tech3" id="technical">{extra}</section>'
                doc = doc.replace('</section>','</section>'+block,1) if path=='guides' else doc.replace('</main>',block+'</main>')
            write(file,doc)
        shell = written[pre[1:]+'industrial/index.html']
        head, rest = shell.split('<main id="main">')
        tail = rest.split('</main>')[1]
        for key in keys:
            name,title,desc,params,drawing,risk,example,faq = local[key]
            slug = route(key)
            url = SITE+pre+slug
            urls.append(url)
            before, nav = head.split('</head>')
            before = before.replace('/industrial/', '/'+slug)
            asset_root = ('../../' if i else '../')+'assets/'
            before += f'<script defer src="{asset_root}ordering-v34.js"></script>'
            before = re.sub('<title>.*?</title>',f'<title>{title} | HyperFab</title>',before)
            before = re.sub(r'<meta (?:name|property)="(?:keywords|og:image[^"]*|twitter:image)"[^>]*>', '', before)
            for field,value in [('description',desc),('og:description',desc),('og:title',title)]:
                before = re.sub(f'("{field}" content=")[^"]*"',lambda m:m[1]+value+'"',before)
            schema = {'@context':'https://schema.org','@type':'Service' if key==GEAR else 'TechArticle',
                      'url':url,'name':title,'description':t(*data[key])[2]}
            if key==GEAR:
                asset_root = ('../../' if i else '../')+'assets/'
                schema['provider']={'@type':'Organization','name':'HyperFab','url':SITE}
                schema['image']=SITE+'/assets/img/gear-cut-v3.webp'
                before += f'<meta property="og:image" content="{schema["image"]}"><script defer src="{asset_root}gear-v3.js"></script>'
            else:
                schema.update(inLanguage=langs[i],headline=title)
            before = re.sub(r'<script type="application/ld\+json">.*?</script>',
                lambda m:'<script type="application/ld+json">'+json.dumps(schema,ensure_ascii=False)+'</script>',before,flags=re.S)
            nav = re.sub('<a class="icon-btn lang-btn"[^>]*>',lambda m:m[0].replace('industrial/',slug),nav).replace(' aria-current="page"','')
            actions = '<div class="techactions3">'
            if key=='tekeyab':
                actions += '<a href="https://hyperfab.ir/tekeyab/">'+t('درخواست متریال','Request material','طلب مواد')+'</a>'
            if key in ORDERS:
                actions += f'<a href="https://hyperfab.ir/order/?m={ORDERS[key]}">'+t('قیمت و سفارش آنلاین','Online quote and order','التسعير والطلب أونلاين')+'</a>'
            for href,label in [('https://t.me/HyperfabAdmin',t('تلگرام','Telegram','تليگرام')),('https://wa.me/989962233898',t('واتساپ','WhatsApp','واتساب')),('mailto:info@hyperfab.ir',t('ایمیل','Email','البريد الإلكتروني'))]:
                actions += f'<a href="{href}">{label}</a>'
            actions += '</div>'
            body = f'<article class="wrap tech3"><a href="../guides/#technical">{directory}</a><h1>{title}</h1><p>{desc}</p>'
            if key==GEAR:
                body += f'<p><strong>{batch}</strong></p>'
            body += actions
            body += '<table id="files"><caption>'+t('چک‌لیست پیش از سفارش','Pre-order checklist','قبل إرسال الطلب')+'</caption><tbody>'
            for label,value in [(t('فایل و نقشه','Files and drawing','الملفات والرسم'),drawing),(t('پارامترهای مهم','Key parameters','المواصفات المهمة'),params),(t('پیشگیری از خطا','Preventing errors','تفادي الأخطاء'),risk)]:
                body += f'<tr><th scope="row">{label}</th><td>{value}</td></tr>'
            body += '</tbody></table><h2>'+t('مثال کاربردی','Worked example','مثال تطبيقي')+f'</h2><p>{example}</p>'
            body += orders.brief(key, i, faq)
            if key==GEAR:
                body += gear_body(t).replace('../assets/',asset_root)
            if key in ('tekeyab','3-axis-cnc','cnc-machining','cnc-turning'):
                body += workshop(key, ('../../' if i else '../')+'assets/')
            if key in GROUPS:
                body += gallery(key, ("../../" if i else "../")+"assets/", i)
            body += actions+'</article>'
            write(pre[1:]+slug+'index.html',before+'</head>'+nav+'<main id="main">'+body+'</main>'+tail)
    return urls
