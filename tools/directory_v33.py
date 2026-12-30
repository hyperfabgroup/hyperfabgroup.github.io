"""Compact labels for the guide menu and original two-colour line icons."""
LABELS = {
 'glossary': ('واژه‌نامه','Glossary','المصطلحات'),
 '3d-printing-vs-cnc-vs-injection': ('انتخاب روش ساخت','Choosing a process','اختيار طريقة التصنيع'),
 'aluminium-extrusion-die-design': ('پروفیل آلومینیوم','Aluminium profiles','مقاطع الألمنيوم'),
 'anodizing-vs-plating-vs-chromate': ('پوشش‌های فلزی','Metal finishes','طلاء المعادن'),
 'brass-cnc-turning-batch': ('تراش برنج','Brass turning','خراطة النحاس الأصفر'),
 'injection-mould-making-steps': ('قالب تزریق','Injection moulds','قوالب الحقن'),
 'mo40-vs-ck45-steel': ('فولاد MO40 و CK45','MO40 vs CK45','فولاذ MO40 وCK45'),
 'powder-coating-process-finishes': ('رنگ پودری','Powder coating','الطلاء بالبودرة'),
}
ICONS = {
 'fdm-printing':('M7 3h10v5l-4 4h-2L7 8ZM7 7h10','M12 12v3H5v3h14v3H4'),
 '3-axis-cnc':('M5 19V4m-3 3 3-3 3 3M5 19h16m-3-3 3 3-3 3','M5 19 17 7m-5 0h5v5'),
 '4-axis-cnc':('M3 6h4v12H3zM7 9h12v6H7M19 12h3','M11 6c5-9 8 14 3 14l-3-3m0 4v-4h4'),
 'cnc-turning':('M3 5h4v14H3zM7 10h10v5H7M17 12.5l4-3v6z','M10 5h5l-2 3h-3ZM11 17v3m3-3 2 2'),
 'tube-laser-cutting':('M3 12h9v9H3zM12 12l8-4v9l-8 4M3 12l6-3','M12 2h6l-2 4h-2ZM15 6v4M9 5l2 2m9-2-1 2'),
 'gear-manufacturing':('M10 2h4l.6 3 2 .9 2.6-1.5 2.1 3.5-2.2 2v4l2.2 2-2.1 3.5-2.6-1.5-2 .9L14 22h-4l-.6-3.2-2-.9-2.6 1.5-2.1-3.5 2.2-2v-4l-2.2-2 2.1-3.5 2.6 1.5 2-.9Z','M15.5 12a3.5 3.5 0 1 1-7 0 3.5 3.5 0 1 1 7 0'),
 'resin-printing':('M3 13v7h18v-7M9 3v2h6V3M6 6h12','M9 7v5l3 3 3-3V7M3 16h18'),
 'laser-metal':('M8 2h8v5l-3 4h-2L8 7ZM3 18h18v3H3Z','M12 11v6m-6-5 3 3m9-3-3 3'),
 'laser-nonmetal':('M3 13v8h18v-8M10 3h4l-1 5h-2Z','M12 8v5l-6 4h12l-3-2'),
 'bending':('M3 13l9 9 9-9M8 2v4l4 4 4-4V2','M3 8l9 9 9-9'),
 'punching':('M4 3h16v4H4ZM4 17v4h5v-4m6 0v4h5v-4','M10 7v6h4V7M2 15h20'),
 'thread-rolling':('M2 8h5v8H2zM7 10h14v4H7','M11 8l-2 8m6-8-2 8m6-8-2 8'),
 'wire-cut':('M9 2h6v4H9zM9 18h6v4H9zM2 10h6v4H2m20 0h-6v-4h6','M12 6v12m-3-6-2-1m8 1 2 1'),
 'injection-molding':('M3 6h7v3l-3 3 3 3v3H3ZM21 6h-7v3l3 3-3 3v3h7Z','M12 2v7l3 3-3 3-3-3 3-3'),
 'aluminium-extrusion':('M3 9h11v12H3ZM3 9l7-5h11v12l-7 5M14 9l7-5','M6 12h5v6H6Z'),
 'welding':('M3 4l3-2 8 9-3 3ZM3 20h18','M12 13l3 4m1-5 3-3m-1 6 4-1m-12 2-3 1'),
 'plating-anodizing':('M3 8v13h18V8M6 3h12','M8 3v12m8-12v12M3 12h18m-10 5v.1m3 1v.1'),
 'powder-coating':('M3 8h10v5H9l-1 7H4l1-7H3ZM5 3h6v5H5Z','M16 8l4-2m-4 5h5m-5 3 4 2'),
 'tekeyab':('M3 14h8v7H3zM3 14l8-5h8v7l-8 5m0-7 8-5','M4 9l10-6m-6 4 1 1m2-3 1 1'),
 'price-estimator':('M5 2h14v20H5ZM8 6h8v3H8Z','M8 13h.3m3.7 0h.3m3.7 0h.3M8 17h.3m3.7 0h.3m3.7 0h.3'),
 'cnc-machining':('M7 2h10v5l-3 2h-4L7 7ZM3 16v5h18v-5','M10 9v8h4V9m-4 4 4-2m-4 6 4-2'),
}


def card(key, url, title):
    outline, accent = ICONS[key]
    return (f'<a href="{url}"><svg viewBox="0 0 24 24" width="26" height="26" fill="none" '
            'stroke="currentColor" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
            f'<path d="{outline}"/><path stroke="#dc2540" d="{accent}"/></svg><span>{title}</span></a>')
