"""Keep industrial work and the short video collection on separate routes."""
from gallery_v31 import CAPTIONS, GROUPS
from ordering_v34 import PORTFOLIO

COPY = {
 'portfolio': {
  'title': ('نمونه‌کارهای صنعتی هایپرفب | فرز، تراش و ساخت فریم','Industrial portfolio | CNC machining at HyperFab','مشاريع هايبرفب الصناعية | التفريز والخراطة وتصنيع الهياكل'),
  'h1': ('نمونه‌کارهای صنعتی هایپرفب','Industrial projects by HyperFab','مشاريع هايبرفب الصناعية'),
  'desc': ('عکس‌های واقعی پروژه‌های هایپرفب از فرزکاری و تراش CNC تا ساخت فریم فولادی و کنترل متریال با دستگاه پرتابل.','Explore real HyperFab projects in CNC milling, precision turning, steel frame fabrication and portable material inspection.','شاهد صور مشاريع هايبرفب في التفريز والخراطة وتصنيع الهياكل الفولاذية وفحص المعادن بجهاز محمول.'),
  'lead': ('تمام عکس‌ها از پروژه‌های خود هایپرفب در کارگاه‌های همکار است. در این مجموعه از عکس آرشیوی استفاده نشده است.','These photographs document our own projects at partner workshops. None are stock images.','جميع الصور من مشاريعنا الفعلية في الورش الشريكة، ولا توجد صور أرشيفية في هذا المعرض.')},
 'video-blog': {
  'crumb': ('ویدیوبلاگ','Video blog','مدوّنة الفيديو'),
  'title': ('ویدیوبلاگ هایپرفب | آموزش سفارش و ایده‌های چاپ سه‌بعدی','HyperFab video blog | Ordering tips and 3D printing ideas','مدوّنة فيديو هايبرفب | شرح الطلب وأفكار الطباعة ثلاثية الأبعاد'),
  'h1': ('ویدیوبلاگ هایپرفب','HyperFab video blog','مدوّنة فيديو هايبرفب'),
  'desc': ('ویدیوهای کوتاه هایپرفب درباره‌ی سفارش قطعه، خرید متریال، چاپ چندرنگ و مدل‌های متحرک چاپ سه‌بعدی.','Short videos about ordering parts, buying stock, multicolour 3D printing and articulated models.','فيديوهات قصيرة عن طلب القطع وشراء المواد والطباعة متعددة الألوان والنماذج المتحركة.'),
  'lead': ('از آموزش سفارش تا تجربه‌های چاپ چندرنگ و مدل‌های متحرک. ویدیوها به زبان فارسی در آپارات پخش می‌شوند.','Watch ordering tutorials and experiments with multicolour prints and articulated models. Videos play in Persian on Aparat.','تعلّم طريقة الطلب وشاهد تجارب الطباعة متعددة الألوان والمجسّمات المتحركة. تُعرض الفيديوهات بالفارسية على أبارات.')}
}
VIDEO_LABELS = [
 ('آموزش سفارش و هزینه','Ordering and costs','الطلب والتكلفة'),
 ('چاپ چندرنگ','Multicolour printing','الطباعة متعددة الألوان'),
 ('ایده‌های چاپ سه‌بعدی','3D printing ideas','أفكار الطباعة ثلاثية الأبعاد')]
AR = {en:ar for fa,en,ar in [*VIDEO_LABELS, *(v for group in COPY.values() for v in group.values())]}
AR["‹ Video blog"] = "‹ مدوّنة الفيديو"


def configure(hubs, labels):
    for i, lang in enumerate(('fa','en')):
        hubs[lang]['portfolio']['img'] = 'assets/workshop/p96-v31.webp'
        hubs[lang]['video-blog'] = dict(slug='video-blog', priority='0.6', img='assets/img/svc-hero-print.webp')
        for key, values in COPY.items():
            hubs[lang][key].update({k:v[i] for k,v in values.items()})
        label = COPY['video-blog']['crumb'][i]
        labels[lang]['site_pages'].insert(3,(label,'video-blog/'))
        labels[lang]['works_btn'] = PORTFOLIO[0][i+1]


def collection(i, asset):
    groups = dict((v[0],v[i+1]) for v in PORTFOLIO)
    sections = {}
    for anchor, numbers in [('milling',GROUPS['portfolio'][:9]),('inspection',GROUPS['portfolio'][9:])]:
        html = f'<section id="{anchor}" class="pf-section"><h2>{groups[anchor]}</h2><div class="pf-grid">'
        for number in numbers:
            caption = CAPTIONS[number][i]
            src = f'{asset}workshop/p{number}-v31.webp'
            html += (f'<figure><a href="{src}"><img alt="{caption}" src="{src}" loading="lazy" decoding="async"></a>'
                     f'<figcaption>{caption}</figcaption></figure>')
        html += '</div></section>'
        sections[anchor] = html
    return sections
