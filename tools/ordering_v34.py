"""Shared navigation, ordering cards and copyable example enquiries."""
import json
from html import escape
from pathlib import Path

PORTFOLIO = [
 ('','همه‌ی نمونه‌کارها','All projects','كل الأعمال'),
 ('videos','ویدیوهای چاپ و سفارش','3D printing & ordering','فيديوهات الطباعة والطلب'),
 ('milling','فرزکاری CNC','CNC milling projects','مشاريع التفريز'),
 ('works','تراش و قطعات دقیق','Turning & precision parts','الخراطة والقطع الدقيقة'),
 ('projects','ساخت فریم فلزی','Metal frame fabrication','تصنيع الهياكل المعدنية'),
 ('inspection','کنترل متریال','Material inspection','فحص المواد')]
CATEGORIES = [
 ('print','چاپ سه‌بعدی','3D printing','الطباعة ثلاثية الأبعاد','fdm-printing resin-printing price-estimator'),
 ('cnc','ماشین‌کاری','Machining','التشغيل','3-axis-cnc 4-axis-cnc cnc-machining cnc-turning gear-manufacturing thread-rolling wire-cut'),
 ('cut','برش و فرم‌دهی','Cutting & forming','القص والتشكيل','tube-laser-cutting laser-metal laser-nonmetal bending punching'),
 ('series','قالب و تولید','Tooling & production','القوالب والإنتاج','injection-molding aluminium-extrusion welding'),
 ('finish','پوشش سطح','Finishing','معالجة السطح','powder-coating plating-anodizing'),
 ('stock','مواد اولیه','Stock','المواد الأولية','tekeyab')]
BRIEFS = {}
for group in ('online','industry','extra'):
    BRIEFS.update(json.loads(Path(__file__).with_name(f'brief_{group}_v34.json').read_text()))
assert set(BRIEFS)=={k for *_,keys in CATEGORIES for k in keys.split()}


def shortcuts(i):
    links = ''.join(f'<a href="#{entry[0]}">{entry[i+1]}</a>' for entry in PORTFOLIO[1:])
    return f'<nav class="wrap shortcuts34">{links}</nav>'


def filters(i):
    all_label = ('همه','All','الكل')[i]
    buttons = f'<button type="button" data-group="all" aria-pressed="true">{all_label}</button>'
    for entry in CATEGORIES:
        buttons += f'<button type="button" data-group="{entry[0]}" aria-pressed="false">{escape(entry[i+1])}</button>'
    return f'<div class="filters34" hidden>{buttons}</div>'


def row(key, markup):
    group = next(entry[0] for entry in CATEGORIES if key in entry[-1].split())
    return markup.replace('<a ', f'<a data-category="{group}" ', 1)


def brief(key, i, faq):
    term, message, qa = map(escape, BRIEFS[key][i])
    title = ('نمونه‌ی درخواست قیمت','Sample quote request','نموذج طلب عرض سعر')[i]
    copy = ('کپی متن','Copy text','نسخ النص')[i]
    copied = ('کپی شد','Copied','تم النسخ')[i]
    hint = ('قبل از ارسال، مشخصات نمونه را با اطلاعات قطعه‌ی خود جایگزین کنید.',
            'Replace the example specifications with your own before sending.',
            'بدّل بيانات المثال بمواصفات قطعتك قبل الإرسال.')[i]
    glossary = ('واژه‌نامه‌ی ساخت','Manufacturing glossary','مصطلحات التصنيع')[i]
    questions = ''
    for text in ([qa] if key=='gear-manufacturing' else [faq,qa]):
        q, mark, a = text.partition('?' if i==1 else '؟')
        if mark and a.strip():
            questions += f'<details><summary>{q}{mark}</summary><p>{a.strip()}</p></details>'
        else:
            questions += f'<p>{text}</p>'
    return (f'<aside class="brief34"><h2>{title}</h2><p id="example34">{message}</p>'
            f'<small>{hint}</small><button type="button" data-done="{copied}" hidden>{copy}</button></aside>'
            f'<p class="term34">{term} <a href="../guides/glossary/">{glossary}</a></p>'
            f'<div class="questions34">{questions}</div>')


def file_help(i):
    title = ('چه فایلی برای ساخت بفرستم؟','Which file should I send?','أي ملف أرسل للتصنيع؟')[i]
    rows = [
        ('STL / 3MF','fdm-printing-guide','برای چاپ سه‌بعدی مدل بسته بفرستید. فایل STL واحد را ذخیره نمی‌کند. اگر عرض قطعه ۶۰ میلی‌متر است، همین مقدار را در پیش‌نمایش بررسی کنید.','Send a closed mesh for printing. STL does not store units. If the part is 60 mm wide, confirm that width in the preview.','للطباعة أرسل مجسّماً مغلقاً. ملف STL لا يحفظ وحدة القياس. إذا كان عرض القطعة 60 ملم فتأكد من ظهوره بهذا القياس في المعاينة.'),
        ('STEP','cnc-machining-guide','برای فرز و تراش مدل سه‌بعدی قطعه‌ی نهایی را بفرستید. برای مونتاژ، فایل هر قطعه را جدا کنید و تعداد هرکدام را بنویسید.','For milling or turning, send the finished solid model. For an assembly, include each part separately and list its quantity.','للتفريز والخراطة أرسل نموذج القطعة النهائي. للمجموعة أرسل ملفاً منفصلاً لكل قطعة واكتب عددها.'),
        ('DXF','laser-metal-guide','برای برش ورق، مسیر دوبعدی را در مقیاس واقعی و با واحد میلی‌متر ذخیره کنید. خطوط تکراری، کادر و خطوط اندازه را از لایه‌ی برش حذف کنید.','For sheet cutting, export paths at 1:1 in millimetres. Remove duplicate lines, borders and dimensions from the cutting layer.','لقص الصفائح احفظ المسارات بمقياس 1:1 بالملم. احذف الخطوط المكررة والإطار وخطوط الأبعاد من طبقة القص.'),
        ('PDF','3-axis-cnc-guide','نقشه‌ی اندازه‌گذاری‌شده را کنار مدل بفرستید. مثلاً برای سوراخ رزوه‌دار، سایز رزوه و عمق مفید آن را مشخص کنید. شماره‌ی ویرایش نقشه و مدل باید یکی باشد.','Attach a dimensioned drawing to the model. For a tapped hole, mark the thread size and usable depth. Match the drawing and model revisions.','أرفق رسماً بالأبعاد مع النموذج. للثقب الملولب حدّد مقاس السن والعمق الفعلي. تأكد من تطابق إصدار الرسم والنموذج.')]
    content = ''.join(f'<dt><a dir="ltr" href="../{r[1]}/#files">{r[0]}</a></dt><dd>{r[i+2]}</dd>' for r in rows)
    return f'<details class="more34 files34"><summary>{title}</summary><dl>{content}</dl></details>'
