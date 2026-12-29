from common import SITE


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

def ar_link(fa):
    return f'<link rel="alternate" hreflang="ar-IQ" href="{SITE}/ar/{fa[len(SITE)+1:]}">'

def menu(i,depth):
    return '<nav class="priority-links">'+''.join(f'<a href="{sl}/">{titles[i][j]}</a>' for j,sl in enumerate(slugs))+'</nav>'

def switch(i,slug,depth):
    return ''.join(f'<a class="icon-btn lang-btn" hreflang="{langs[n]}" lang="{langs[n]}" href="{"../"*depth+prefix[n][1:]+slug or "./"}">{label}</a>' for n,label in enumerate(['فا','EN','عربي']) if n!=i)
