from html import escape

ITEMS = [
    ('https://hyperfab.ir/order/?m=fdm',
     ('پرینت سه‌بعدی FDM','استعلام قیمت و سفارش آنلاین با فایل STL'),
     ('FDM 3D printing','Upload your file for an instant quote and order online.'),
     ('طباعة ثلاثية الأبعاد FDM','ارفع ملفك لمعرفة السعر فوراً وإرسال طلبك.')),
    ('cnc-machining-guide/',
     ('ماشین‌کاری CNC','ساخت قطعات فلزی و پلیمری طبق نقشه'),
     ('CNC machining','We machine metal and plastic parts to your drawing.'),
     ('تشغيل CNC','نصنّع قطع المعدن والبلاستيك حسب مخططك.')),
    ('tube-laser-cutting/',
     ('برش لیزر لوله و پروفیل','برش تیراژی قوطی و لوله طبق نقشه'),
     ('Tube laser cutting','We cut round and box tubing for production runs.'),
     ('قص الأنابيب بالليزر','نقصّ الأنابيب والبوكس بالكميات المطلوبة.')),
    ('tekeyab/',
     ('خرید متریال با تکه‌یاب','ورق و میلگرد را به اندازه‌ی دلخواه بخرید.'),
     ('Cut-to-size materials','Order sheet and bar stock cut to the size you need.'),
     ('مواد حسب القياس','اطلب الصفائح والقضبان بالمقاس الذي تحتاجه.'))]


def render(i, depth):
    cards = []
    for n, item in enumerate(ITEMS):
        title, description = map(escape, item[i+1])
        src = '../'*depth + f'assets/img/glance-v32-{n}.webp'
        cards.append(f'<a href="{item[0]}"><img src="{src}" width="320" height="320" alt="" loading="lazy"><div><h3>{title}</h3><p>{description}</p></div></a>')
    return '<div class="glance32">'+''.join(cards)+'</div>'
