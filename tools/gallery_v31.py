"""Photo IDs match the private media catalog. Only approved web copies ship."""
CAPTIONS = {
85: ('نمایشگر حین آزمون، پیش از تایید نهایی گرید','Reading in progress before grade verification','قراءة أثناء القياس قبل تأكيد درجة السبيكة'),
95: ('بررسی نمونه‌ها با دستگاه آنالیز پرتابل','Checking samples with a portable analyser','فحص العينات بجهاز تحليل محمول'),
97: ('نمونه‌های فلزی شماره‌گذاری‌شده برای تطبیق نتایج','Numbered metal samples for matching test results','عينات معدنية مرقّمة لمطابقة النتائج'),
86: ('چیدمان قطعه‌ی بلند روی میز فرز','Long workpiece on the milling table','تثبيت قطعة طويلة على طاولة التفريز'),
87: ('حفره‌های مستطیلی کنار سطح قوسی','Rectangular pockets beside a curved surface','جيوب مستطيلة بجانب سطح مقوّس'),
88: ('محل بست‌ها و تکیه‌گاه‌های قطعه','Clamp and support positions','مواضع المشابك والمساند'),
89: ('تکیه‌گاه میانی قطعه‌ی استوانه‌ای','Intermediate support for a cylindrical part','مسند وسطي لقطعة أسطوانية'),
90: ('الگوی سوراخ‌ها روی صفحه‌ی فرزکاری‌شده','Hole pattern on the milled plate','توزيع الثقوب على اللوح بعد التفريز'),
91: ('بررسی موضعی ترکیب فلز با دستگاه پرتابل','Spot check with a portable alloy analyser','فحص موضعي للسبيكة بجهاز محمول'),
92: ('شیارهای موازی و گوشه‌های داخلی','Parallel slots and internal corners','مجاري متوازية وزوايا داخلية'),
93: ('مهار قطعه‌ی گرد در سه‌نظام و روی تکیه‌گاه','Round part held by a chuck and support','قطعة دائرية مثبتة بالظرف والمسند'),
94: ('نمای ابزار و صفحه‌ی بسته‌شده روی دستگاه','Milling tool above the mounted plate','أداة التفريز فوق اللوح المثبّت'),
96: ('رد مسیر ابزار روی سطح منحنی','Tool marks along a curved surface','آثار مسار الأداة على السطح المنحني'),
98: ('شروع اندازه‌گیری پیش از ثبت نتیجه','Measurement in progress before recording the result','بدء القياس قبل تسجيل النتيجة')}
GROUPS = {
 '3-axis-cnc':[90,94,96,92], '4-axis-cnc':[89,93],
 'cnc-machining':[86,88,87,96], 'tekeyab':[97,95,91,98,85], 'cnc-turning':[97,95,91,98,85]}
GROUPS['portfolio'] = [90,96,87,92,94,86,88,89,93,97,95,91,98,85]


def gallery(key, asset, i):
    heading = ('عکس‌های پروژه‌های هایپرفب','HyperFab project photos','صور مشاريع هايبرفاب')[i]
    intro = ('این عکس‌ها را از پروژه‌های خود هایپرفب گرفته‌ایم و هیچ‌کدام تصویر آرشیوی نیستند.',
             'We took these photos during our own HyperFab projects. None are stock images.',
             'صوّرنا هذه اللقطات خلال تنفيذ مشاريعنا في هايبرفاب. جميع الصور من عملنا الفعلي وليست صوراً أرشيفية.')[i]
    if key not in ('tekeyab', 'cnc-turning'):
        intro += (' عملیات فرزکاری این پروژه‌ها در کارگاه‌های همکار ما انجام شده است.',
                  ' Our partner workshops carried out the milling shown here.',
                  ' نفّذت ورشنا الشريكة عمليات التفريز الظاهرة هنا.')[i]
    cards = []
    for number in GROUPS[key]:
        if key == 'portfolio' and number in (90,97):
            group = 'milling' if number==90 else 'inspection'
            from ordering_v34 import PORTFOLIO
            heading_text = next(row[i+1] for row in PORTFOLIO if row[0]==group)
            cards.append(f'<h3 id="{group}">{heading_text}</h3>')
        caption = CAPTIONS[number][i]
        url = f'{asset}workshop/p{number}-v31.webp'
        cards.append(f'<figure><a href="{url}"><img src="{url}" loading="lazy" decoding="async" alt="{caption}"></a><figcaption>{caption}</figcaption></figure>')
    return f'<div id="workshop-gallery"><h2>{heading}</h2><p>{intro}</p><div class="photos31">{"".join(cards)}</div></div>'
