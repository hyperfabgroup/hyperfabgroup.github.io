import json
from common import SITE
from urllib.parse import quote

langs=['fa','en','ar-IQ']
prefix=['/','/en/','/ar/']
slugs=['fdm-printing','3-axis-cnc','4-axis-cnc','cnc-turning','tube-laser-cutting']
photos=['svc-hero-print.webp','svc-cnc.webp','svc-cnc.webp','vz-cnc-lathe.webp','vz-tube-laser.jpg']
titles=[
['پرینت سه‌بعدی FDM تک و تیراژ','فرز CNC سه‌محور آلومینیوم و پلیمر','فرز CNC چهارمحور قطعات مینیاتوری','تراش CNC تیراژی','لیزر تیراژی قوطی، پروفیل و لوله'],
['FDM 3D printing from one part to batches','3-axis CNC milling for aluminium and plastics','4-axis CNC milling for miniature parts','Batch CNC turning','Batch tube and profile laser cutting'],
['طباعة ثلاثية الأبعاد FDM لقطعة واحدة أو كميات','تفريز CNC بثلاثة محاور للألمنيوم والبلاستيك','تفريز CNC بأربعة محاور للقطع الصغيرة الدقيقة','خراطة CNC بالكميات للنحاس الأصفر والألمنيوم والفولاذ','قص الأنابيب والبروفيلات والبوكس بالليزر بالكميات']]
copy=[
['فایل STL را بارگذاری کنید و جنس و تعداد را انتخاب کنید. برای مقایسه‌ی هزینه‌ی نمونه و سری، یک بار تعداد را یک و بار دیگر برابر تیراژ نهایی بگذارید. پس از بررسی قیمت، سفارش را در همان سامانه ثبت کنید.',
'برای صفحه‌های نصب، براکت و قطعات پلیمری، فایل STEP و نقشه‌ی سوراخ‌ها را بفرستید. گرید آلومینیوم یا نوع پلیمر، تعداد و تلرانس سطوح جفت‌شونده را مشخص کنید. برای گوشه‌های داخلی، شعاع مجاز ابزار را هم بنویسید.',
'برای قطعات کوچک برنجی، آلومینیومی یا پلیمری با سوراخ‌های جانبی، زاویه‌ی بین سوراخ‌ها و سطح مبنا را روی نقشه مشخص کنید. فایل STEP، تعداد و ابعاد خام برای بررسی امکان مهار قطعه لازم است.'],
['Upload an STL file and select material and quantity. Compare a single prototype with the full batch by changing the quantity. Review the online quote and place the order in the same portal. The form is in Persian.',
'For mounting plates and brackets, send a STEP file and a dimensioned drawing. Specify aluminium grade or polymer, quantity, hole tolerances and allowable internal corner radii so the tool can reach each pocket.',
'For miniature brass, aluminium or polymer parts with radial holes, mark the datum and angular spacing on the drawing. Include a STEP file, stock dimensions and quantity so we can check workholding.'],
['شكد تكلف طباعة قطعة 3D؟ ارفع ملف STL واختَر المادة والعدد. جرّب قطعة وحدة وبعدين غيّر العدد حتى تقارن سعر الدفعة. راجع السعر وسجّل الطلب بنفس الموقع. استمارة الطلب بالفارسية.',
'عندك قاعدة تثبيت أو حامل من الألمنيوم أو البلاستيك الهندسي؟ أرسل ملف STEP ورسم يبيّن مواقع الثقوب وأقطارها. حدّد نوع المادة والعدد والسماحية المطلوبة للأسطح المتطابقة ونصف قطر الزوايا الداخلية.',
'إذا القطعة بيها ثقوب من أكثر من جهة، وضّح الزوايا بينها والسطح المرجعي بالرسم. نراجع إمكانية تثبيت القطع المصغّرة من النحاس الأصفر (البراص) أو الألمنيوم أو البلاستيك حسب أبعاد الخام وملف STEP والعدد.',
'تحتاج جلب أو محاور أو قطع ملولبة حسب الرسم؟ أرسل قطر الخام وطول القطعة ونوع السنّ وسماحية القطر والعدد لكل مقاس. حدّد المادة بدقّة، مثل البراص أو الألمنيوم أو الفولاذ، حتى نراجع كلفة الدفعة.',
'لقص التيوبات الدائرية أو البوكس المربّع والمستطيل، أرسل أبعاد المقطع وسمك الجدار ونوع المعدن. أرفق رسم الفتحات وزوايا الأطراف وقائمة الأطوال والعدد لكل طول حتى نراجع توزيع القص على الأنابيب.']]
order='https://hyperfab.ir/order/?m=fdm'
def path(i,j):
    return prefix[i]+(slugs[j]+'/' if j>=0 else '')
def alternate(j):
    return ''.join(f'<link rel="alternate" hreflang="{lang}" href="{SITE}{path(i,j)}">' for i,lang in enumerate(langs))
def menu(i,depth):
    return '<nav class="jobs">'+''.join(f'<a href="{"../"*depth}{sl}/">{titles[i][j]}</a>' for j,sl in enumerate(slugs))+'</nav>'
def generate(write):
    urls=[]
    for i,lang in enumerate(langs):
        for j in (range(-1,5) if i==2 else range(3)):
            url=SITE+path(i,j)
            urls.append(url)
            k=max(j,0)
            title=titles[i][k] if j>=0 else 'تصنيع قطع حسب الطلب في طهران لعملاء العراق'
            desc=copy[i][k] if j>=0 else 'تحتاج قطعة وحدة لو دفعة كاملة؟ ابدأ بسعر الطباعة ثلاثية الأبعاد أونلاين، أو اختَر خدمة التشغيل حسب الرسم وراسلنا بالعدد ومدينة الاستلام في العراق.'
            depth=path(i,j).count('/')-1
            root='../'*depth
            switch=' · '.join(f'<a lang="{langs[n]}" href="{root}{path(n,j)[1:] or "./"}">{label}</a>' for n,label in enumerate(['فارسی','English','العربية']))
            action=['استعلام آنلاین و ثبت سفارش FDM','Get an FDM quote and order','احسب سعر طباعة FDM وسجّل الطلب'][i]
            button=f'<a class="primary" href="{order}">{action}</a>' if j<=0 else ''
            note=['برای استعلام، نقشه و تعداد را به پشتیبانی بفرستید.','Send drawings and quantities to our team. Confirm international delivery and payment before ordering.','التصنيع في طهران، إيران. أرسل الملف والمادة والعدد ومدينة الاستلام على تلغرام أولاً. ننسّق الشحن والدفع لكل طلب قبل التأكيد. للتسجيل في hyperfab.ir اختَر البريد الإلكتروني واستلم رمز التفعيل بدون رسالة SMS.'][i]
            if i==2:
                button='<a class="primary" href="https://t.me/HyperfabAdmin">أرسل مشروعك على تلغرام</a> '+button.replace('class="primary"', 'style="display:block;margin-top:12px"')
            msg=quote('السلام عليكم، أريد '+title+'، العدد: … المدينة: …') if i==2 else quote(title)
            data=json.dumps({'@context':'https://schema.org','@type':'Service' if j>=0 else 'WebPage','name':title,'url':url,'description':desc,'provider':{'@type':'Organization','name':'HyperFab','url':'https://hyperfab.ir/','telephone':'+989962233898'}},ensure_ascii=False)
            write(path(i,j)[1:]+'index.html',f"""<!doctype html>
<html lang="{lang}" dir="{'ltr' if i==1 else 'rtl'}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} | HyperFab</title><meta name="description" content="{desc}"><link rel="canonical" href="{url}">
{alternate(j)}<link rel="alternate" hreflang="x-default" href="{SITE}{path(0,j)}">
<link rel="stylesheet" href="{root}assets/iraq-v1.css"><script defer src="{root}assets/analytics.js"></script><script type="application/ld+json">{data}</script></head>
<body><header><a href="{'../' if j>=0 else './'}">HyperFab</a><nav>{switch}</nav></header>
<main><section><div><small dir="ltr">HYPERFAB / TEHRAN</small><h1>{title}</h1><p>{desc}</p>{button}</div><img src="{root}assets/img/{photos[k]}" alt=""></section>
<aside><p>{note}</p><a href="https://t.me/HyperfabAdmin">Telegram @HyperfabAdmin</a> · <a href="https://wa.me/989962233898?text={msg}">WhatsApp <bdi dir="ltr">+98 996 223 3898</bdi></a> · <a href="mailto:info@hyperfab.ir">info@hyperfab.ir</a></aside>
{menu(i,int(j>=0))}</main></body></html>""")
    return urls

def ar_link(fa):
    for j in (-1,3,4):
        if fa==SITE+path(0,j):
            return f'<link rel="alternate" hreflang="ar-IQ" href="{SITE}{path(2,j)}">'
    return ''
