# -*- coding: utf-8 -*-
"""Builds the Zeitoun multi-page site. Arabic primary, English summary."""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://nourhanfouad.github.io/zeitoun-kitchen"
SITE = "زيتون"
PHONE = "+201000000000"
PHONE_TXT = "0100 000 0000"
ADDR = "١٤ شارع البرازيل، الزمالك، القاهرة"

NAV = [
    ("الرئيسية", ""),
    ("المنيو", "menu/"),
    ("المطبخ", "kitchen/"),
    ("الصور", "gallery/"),
    ("عن زيتون", "about/"),
    ("الزيارة", "visit/"),
]

def rel(path, depth): return "../" * depth

def head(title, desc, path, depth, og_img="assets/img/room-1200.jpg", lang="ar"):
    r = rel(path, depth); canon = BASE + "/" + path
    return f"""<!doctype html>
<html lang="{lang}" dir="{'rtl' if lang=='ar' else 'ltr'}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{SITE}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{BASE}/{og_img}">
<meta property="og:url" content="{canon}">
<meta name="twitter:card" content="summary_large_image">
<link rel="alternate" hreflang="ar" href="{BASE}/{path}">
<link rel="alternate" hreflang="en" href="{BASE}/en/">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='8' fill='%23110f0d'/%3E%3Ctext x='16' y='22' font-size='16' text-anchor='middle' fill='%23e2a33f'%3EZ%3C/text%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Amiri:wght@400;700&family=Tajawal:wght@300;400;500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{r}assets/css/style.css">
</head>
<body class="has-mbar">
"""

def topbar(path, depth):
    r = rel(path, depth)
    return f"""<div class="topbar"><div class="wrap">
<a href="tel:{PHONE}" dir="ltr">☎ {PHONE_TXT}</a>
<span>الزمالك · مفتوح ١ظ–١٢م</span>
<a class="lang" href="{r}en/" hreflang="en">English</a>
</div></div>
"""

def header(path, depth):
    r = rel(path, depth); items = []
    for label, target in NAV:
        cur = (target == "" and path == "") or (target != "" and path.startswith(target))
        attr = ' class="cur" aria-current="page"' if cur else ''
        items.append(f'<a href="{r}{target}"{attr}>{label}</a>')
    return f"""<header class="site" id="top"><div class="wrap nav">
<a class="brand" href="{r}"><span class="mark">ز</span><span>زيتون<small>مطبخ مصري معاصر · الزمالك</small></span></a>
<nav class="nav-links">{"".join(items)}</nav>
<div class="nav-cta"><a class="btn btn-primary btn-sm" href="{r}reserve/">احجز ترابيزة</a>
<button class="burger" aria-label="القائمة" aria-expanded="false" id="burger"><span></span></button></div>
</div>
<div class="mobile-menu" id="mmenu">{"".join(items)}<a href="{r}en/" hreflang="en">English</a><a class="btn btn-primary" href="{r}reserve/">احجز ترابيزة</a></div>
</header>
"""

def crumbs(path, depth, trail):
    r = rel(path, depth); parts = [f'<a href="{r}">الرئيسية</a>']
    for label, target in trail:
        parts.append(f'<a href="{r}{target}">{label}</a>' if target else f'<span aria-current="page">{label}</span>')
    return f'<nav class="crumbs" aria-label="مسار التصفح"><div class="wrap">{" <i>/</i> ".join(parts)}</div></nav>\n'

def footer(path, depth):
    r = rel(path, depth)
    links = "".join(f'<a href="{r}{t}">{l}</a>' for l, t in NAV[1:])
    return f"""<footer class="site-foot"><div class="wrap">
<div class="fcols">
<div><div class="fbrand"><span class="mark">ز</span> زيتون</div>
<p>مطبخ مصري معاصر في الزمالك. منيو صغير بيتغير كل موسم، ومشويات على فحم بلدي.</p>
<p class="fmeta">مفتوح يوميًا ١ظ–١٢م · آخر أوردر ١١:١٥م</p></div>
<div><h4>الصفحات</h4>{links}</div>
<div><h4>التواصل</h4><p><a href="tel:{PHONE}" dir="ltr">{PHONE_TXT}</a></p><p>{ADDR}</p>
<p><a href="https://wa.me/201000000000" rel="noopener">واتساب المطعم</a></p></div>
</div>
<div class="fend"><span>© ٢٠٢٦ زيتون</span><span>صفحة تجريبية — الأطباق والأسعار للعرض فقط</span></div>
</div></footer>
<div class="mbar" id="mbar"><a class="btn call" href="tel:{PHONE}">اتصل</a><a class="btn btn-primary" href="{r}reserve/">احجز ترابيزة</a></div>
<div class="lb" id="lb" role="dialog" aria-modal="true" aria-label="عرض الصورة">
<button class="x" id="lbx" aria-label="إغلاق">✕</button><img id="lbimg" alt=""><div class="cap" id="lbcap"></div>
<button class="pv" id="lbp" aria-label="السابق">›</button><button class="nx" id="lbn" aria-label="التالي">‹</button></div>
<script src="{r}assets/js/main.js" defer></script>
</body></html>
"""

PAGES = []
def page(path, title, desc, depth, body, trail=None, og_img="assets/img/room-1200.jpg", lang="ar"):
    out = head(title, desc, path, depth, og_img, lang) + topbar(path, depth) + header(path, depth)
    if trail: out += crumbs(path, depth, trail)
    out += body + footer(path, depth)
    dest = os.path.join(ROOT, path, "index.html") if path else os.path.join(ROOT, "index.html")
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    open(dest, "w", encoding="utf-8").write(out)
    PAGES.append(path)
    return dest

def img(name, alt, sizes, depth, w=1200, h=900, lazy=True):
    r = rel("", depth)
    return (f'<img src="{r}assets/img/{name}-{w}.jpg" srcset="{r}assets/img/{name}-700.jpg 700w, {r}assets/img/{name}-1200.jpg 1200w" '
            f'sizes="{sizes}" width="{w}" height="{h}" alt="{alt}"' + (' loading="lazy" decoding="async"' if lazy else '') + '>')

def hero(eyebrow, h1, lead, acts, proof, risks=None, figure=None):
    r = '<ul class="risk">' + "".join(f"<li>{x}</li>" for x in risks) + "</ul>" if risks else ""
    return f"""<section class="p-hero"><div class="wrap"><div class="grid"><div>
<p class="eyebrow">{eyebrow}</p><h1>{h1}</h1><p class="lead">{lead}</p>
<div class="acts">{"".join(acts)}</div><p class="proof">{proof}</p>{r}</div>
{"<figure>"+figure+"</figure>" if figure else ""}</div></div></section>"""

def seccTA(text, href, label="احجز ترابيزة"):
    return f'<div class="seccTA"><p>{text}</p><a class="btn btn-primary btn-sm" href="{href}">{label}</a></div>'

def endcta(title="الخطوة الجاية بسيطة", text="احجز ترابيزة من صفحة الحجز، أو ابعت على واتساب لو عندك سؤال عن المنيو أو مناسبة.", depth=0, book="reserve/"):
    r = "" if book.startswith("http") else rel("", depth)
    return f"""<section class="endcta"><div class="wrap inner"><div>
<h2>{title}</h2><p>{text}</p>
<ul class="risk"><li>تأكيد الحجز على واتساب في نفس اليوم</li><li>الترابيزة محفوظة ٢٠ دقيقة بعد الميعاد</li><li>إلغاء مجاني قبل ٣ ساعات</li></ul>
</div><div class="acts">
<a class="btn btn-primary" href="{r}{book}">احجز ترابيزة</a>
<a class="btn btn-ghost" href="https://wa.me/201000000000" rel="noopener">اسأل على واتساب</a>
</div></div></section>"""

CATS = [
 dict(slug="starters", name="مقبلات", tag="٧ أصناف",
      lead="بنبدأ بيها السفرة: ورق عنب ملفوف رفيع، حمص بالطحينة، وبابا غنوج على الفحم. كلها بتتعمل في المطبخ في نفس اليوم.",
      dishes=[("ورق عنب", "ملفوف رفيع، محشي رز بالبقدونس والليمون، بزيت زيتون.", "١٣٠", "dish-mahshi", "توصية الشيف"),
              ("حمص بالطحينة", "حمص مسلوق في البيت، زيت زيتون من سيوة، وكمون.", "٩٥", "dish-hummus", ""),
              ("طعمية البيت", "طعمية خضراء ناعمة، بتتقلي عند الأوردر، ومعاها طحينة.", "٧٥", "falafel", ""),
              ("بابا غنوج على الفحم", "باذنجان مشوي على الفحم، طحينة، ليمون، ورمّان.", "١١٠", "dish-babaghanoush", ""),
              ("سلطة بلدي", "طماطم، خيار، بصل، فلفل، وسمّاق.", "٨٥", None, ""),
              ("سمبوسك جبنة", "عجينة رقيقة مقرمشة، جبنة قريش بالنعناع.", "١٠٥", "dish-samosa", ""),
              ("طحينة بالبنجر", "بنجر مشوي، طحينة، وكمون.", "٩٠", None, "")]),
 dict(slug="mains", name="أطباق رئيسية", tag="٧ أصناف",
      lead="المشويات على فحم بلدي، والأطباق اللي من دفتر العيلة: ملوخية مفرومة بالسكين، بامية باللحمة، وفطير مشلتت.",
      dishes=[("كباب بالزيتون والليمون", "لحمة ضاني مفرومة على الفحم، زيتون أسود، بصل مخلل، ورز بالشعرية.", "٤٢٠", "dish-kofta", "الأكثر طلبًا"),
              ("فراخ مشوية بالزعتر", "نص فرخة متبّلة زعتر وليمون، بطاطس مشوية في الفرن.", "٣٤٠", "grill-chicken", ""),
              ("دنيس مشوي", "سمك دنيس طازة، شوي على الفحم، سلطة طحينة وخبز.", "٤٨٠", "grill-fish", ""),
              ("ملوخية بالفراخ", "ملوخية مفرومة بالسكين، مرقة فراخ، ورز أبيض.", "٣٠٠", "dish-molokhia", ""),
              ("بامية باللحمة", "بامية صغيرة، لحم بقري، وصلصة طماطم بالثوم.", "٣٢٠", None, ""),
              ("فطير مشلتت باللحمة", "فطير طبقات بالسمن البلدي، محشي لحمة مفرومة.", "٣٨٠", None, ""),
              ("رز معمر", "رز في الفرن باللبن والمرقة، بيتقدّم مع أي طبق رئيسي.", "١٨٠", None, "")]),
 dict(slug="sweets", name="حلويات", tag="٤ أصناف",
      lead="حلويات مصرية بتتعمل في المطبخ: أم علي في طبق صغير، كنافة ناعمة، ورز بلبن بالقرفة.",
      dishes=[("أم علي", "بالمكسرات والقشطة، بتتعمل في طبق صغير في الفرن.", "١٤٠", "dish-omali", ""),
              ("كنافة بالمكسرات", "كنافة ناعمة، مكسرات، وشربات خفيف.", "١٥٠", "dish-kunafa", "توصية الشيف"),
              ("رز بلبن بالقرفة", "باللبن البقري، بيتقدّم بارد.", "١١٠", None, ""),
              ("بسكويت بالتمر", "مع قهوة تركي أو شاي بالنعناع.", "٩٠", None, "")]),
]

GALLERY = [
    ("room", "الصالة بالليل — ٣٤ ترابيزة وإضاءة واطية", "صالة مطعم زيتون بالليل", "g-wide"),
    ("grand-room", "الصالة من الداخل، والمطبخ مفتوح على آخرها", "صالة المطعم من الداخل", ""),
    ("dining", "ترابيزات المطعم مجهزة قبل الخدمة", "ترابيزات المطعم", ""),
    ("charcoal", "الشوي على فحم بلدي، مش غاز", "شوي على الفحم", ""),
    ("kitchen-chef", "الشيف في المطبخ المفتوح", "الشيف في المطبخ", ""),
    ("grill-band", "المشوى المفتوح على الصالة", "مشويات على الفحم", ""),
]

def dishimg(name, alt, depth, w=400, h=300):
    r = rel("", depth)
    return (f'<img src="{r}assets/img/{name}-{w}.jpg" srcset="{r}assets/img/{name}-{w}.jpg {w}w, {r}assets/img/{name}-800.jpg 800w" '
            f'sizes="(max-width:679px) 92vw, (max-width:999px) 45vw, 30vw" width="{w}" height="{h}" alt="{alt}" loading="lazy" decoding="async">')

def dish_card(d, depth):
    name, desc, price, im, tag = d
    ph = f'<div class="ph">{dishimg(im, f"{name} في مطعم زيتون", depth)}</div>' if im else ""
    return f"""<article class="dish-card{' noimg' if not im else ''}">{ph}
<div class="body"><h3>{name}</h3><p class="d">{desc}</p>
<div class="row"><span class="p">{price} ج.م</span>{f'<span class="tag">{tag}</span>' if tag else ''}</div></div></article>"""

def stats_band():
    items = [("6", "٦", "سنين في الزمالك"), ("34", "٣٤", "ترابيزة في الصالة"),
             ("18", "١٨", "صنف في منيو الموسم"), ("4.8", "٤.٨", "تقييم جوجل من ٩٤١ مراجعة")]
    cells = "".join(f'<div class="stat"><b data-count="{v}" data-final="{a}">{a}</b><span>{lab}</span></div>' for v, a, lab in items)
    return f'<section class="stats"><div class="wrap"><div class="grid">{cells}</div></div></section>'

def catcards(depth=0):
    out = []
    for c in CATS:
        out.append(f"""<a class="catcard" href="{rel('',depth)}menu/{c['slug']}/"><h3>{c['name']}</h3>
<p>{c['lead'][:110]}…</p><span class="more">{c['tag']} ←</span></a>""")
    return '<div class="catgrid">' + "".join(out) + "</div>"

def reviews():
    data = [("م", "منى ع.", "الزمالك", "الملوخية هنا طعمها طعم بيت مش مطعم. حجزنا لـ٨ والترابيزة كانت جاهزة قبل ميعادنا بـ١٠ دقايق."),
            ("ك", "كريم ح.", "المهندسين", "الدنيس على الفحم أحسن حاجة جربتها في القاهرة السنة دي. الأسعار على المنيو، مفيش مفاجآت في الفاتورة."),
            ("س", "سارة م.", "مدينة نصر", "جيت مع ناس مش مصريين، والويتر شرح كل طبق بالإنجليزي. الكنافة كانت أحلى حاجة في السفرة.")]
    return '<div class="revs">' + "".join(
        f'<article class="rev reveal"><div class="stars">★★★★★</div><p>"{t}"</p><div class="who"><i>{i}</i>{n} · {a}</div></article>'
        for i, n, a, t in data) + "</div>"

def build_home():
    depth = 0
    body = hero("مطبخ مصري معاصر · الزمالك، القاهرة",
        "أكل اتْربينا عليه، بشغل مطبخ محترم.",
        "زيتون مطبخ مصري معاصر في ١٤ شارع البرازيل، الزمالك. منيو صغير بيتغير مع الموسم: مشويات على فحم بلدي، ملوخية مفرومة بالسكين، وحلويات بتتعمل في المطبخ. المطبخ مفتوح على الصالة.",
        ['<a class="btn btn-primary" href="reserve/">احجز ترابيزة</a>', '<a class="btn btn-ghost" href="menu/">شوف المنيو والأسعار</a>'],
        "٤.٨ من ٥ على جوجل · ٩٤١ مراجعة · ٣٤ ترابيزة · مفتوح لحد ١٢ بالليل",
        ["تأكيد الحجز على واتساب في نفس اليوم", "الأسعار على المنيو، مفيش رسوم خدمة مخفية", "إلغاء مجاني قبل ٣ ساعات"],
        img("room", "صالة مطعم زيتون بالليل", "(max-width:879px) 92vw, 42vw", depth, lazy=False))
    body += stats_band()
    body += f"""<section class="band"><div class="wrap">
<div class="sec-head reveal"><div class="eyebrow">المنيو</div><h2>منيو الموسم، بالأرقام</h2>
<p>١٨ صنف بس. بنغيّرهم مع الموسم، والسعر مكتوب جنب كل طبق — مش «حسب الطلب».</p></div>
{catcards(depth)}
<div class="dishgrid" style="margin-top:22px">{dish_card(CATS[1]["dishes"][0], depth)}{dish_card(CATS[1]["dishes"][2], depth)}{dish_card(CATS[2]["dishes"][1], depth)}</div>
{seccTA("المنيو الكامل بكل الأسعار، مقسّم مقبلات وأطباق رئيسية وحلويات.", "menu/", "شوف المنيو كامل")}
</div></section>"""
    body += f'<section class="photoband"><img src="assets/img/grill-band-1600.jpg" srcset="assets/img/grill-band-900.jpg 900w, assets/img/grill-band-1600.jpg 1600w" sizes="100vw" width="1600" height="615" alt="مشويات على الفحم في زيتون" loading="lazy"></section>'
    body += f"""<section class="band"><div class="wrap">
<div class="sec-head reveal"><div class="eyebrow">المطبخ</div><h2>تلات حاجات مش بنتنازل عنها</h2></div>
<div class="dishgrid">
<article class="dish-card"><div class="ph">{img("charcoal", "شوي على الفحم", "(max-width:679px) 92vw, 30vw", depth)}</div><div class="body"><h3>فحم بلدي، مش غاز</h3><p class="d">كل المشويات على فحم بلدي في مشوى مفتوح على الصالة. الدخان جزء من المكان، ومش بنحاول نخبيه.</p></div></article>
<article class="dish-card"><div class="ph">{img("kitchen-chef", "الشيف في المطبخ", "(max-width:679px) 92vw, 30vw", depth)}</div><div class="body"><h3>مطبخ مفتوح</h3><p class="d">تقدر تشوف طبقك بيتعمل. الشيف بيخرج بنفسه لو في طبق اتأخر أو حاجة مش زي ما طلبتها.</p></div></article>
<article class="dish-card"><div class="ph">{img("dining", "ترابيزات المطعم", "(max-width:679px) 92vw, 30vw", depth)}</div><div class="body"><h3>٣٤ ترابيزة بس</h3><p class="d">مش بنملأ الصالة. عشان كده الحجز بالميعاد، والترابيزة بتفضل محجوزة ٢٠ دقيقة بعد ميعادك.</p></div></article>
</div>
{seccTA("الخضار من مزارع الفيوم، والسمك بيوصل كل يوم الصبح.", "kitchen/", "اعرف أكتر عن المطبخ")}
</div></section>"""
    g = GALLERY[:3]
    figs = "".join(f'<figure class="{"g-wide" if i==0 else ""}" data-full="assets/img/{n}-1200.jpg" data-cap="{c}" tabindex="0" role="button" aria-label="تكبير: {c}">{img(n, a, "(max-width:719px) 92vw, 40vw", depth)}<figcaption>{c}</figcaption></figure>' for i, (n, c, a, cl) in enumerate(g))
    body += f"""<section class="band"><div class="wrap"><div class="sec-head reveal"><div class="eyebrow">المكان</div><h2>الصالة زي ما هي</h2></div>
<div class="gal reveal">{figs}</div>{seccTA("٦ صور للمكان والمطبخ، بحجم كبير.", "gallery/", "شوف الصور")}</div></section>"""
    body += f"""<section class="band"><div class="wrap"><div class="sec-head reveal"><div class="eyebrow">كلام الزباين</div><h2>أمثلة لتقييمات الزباين</h2></div>
{reviews()}</div></section>"""
    body += f"""<section class="band"><div class="wrap"><div class="split">
<div class="reveal"><div class="eyebrow">الزيارة</div><h2>١٤ شارع البرازيل، الزمالك</h2>
<p class="muted" style="margin-top:10px;color:#b3a795">الدور الأرضي، والدخول من الشارع. في مواقف بالتعاون مع جراج الشارع اللي جنبنا بعد ٨ بالليل.</p>
<div class="ptable" style="margin-top:16px">
<div class="row"><span>السبت – الخميس</span><b>١ظ – ١٢م</b></div>
<div class="row"><span>الجمعة</span><b>٢م – ١٢م</b></div>
<div class="row"><span>آخر أوردر</span><b>١١:١٥م</b></div>
<div class="row"><span>الحجز</span><b>بالميعاد · واتساب أو تليفون</b></div>
</div>
<p style="margin-top:16px"><a class="btn btn-ghost btn-sm" href="https://maps.google.com/?q=Brazil+St+Zamalek+Cairo" target="_blank" rel="noopener">افتح على الخريطة</a></p></div>
<div class="fig reveal">{img("grand-room", "صالة المطعم من الداخل", "(max-width:879px) 92vw, 46vw", depth)}</div>
</div>{seccTA("الترابيزات بتمتلي بعد ٨، خصوصاً الخميس والجمعة.", "reserve/", "احجز ترابيزة")}</div></section>"""
    body += endcta(depth=depth)
    return page("", "زيتون — مطبخ مصري معاصر في الزمالك | منيو وأسعار وحجز",
                "زيتون، مطبخ مصري معاصر في الزمالك: مشويات على فحم بلدي، منيو موسم بـ١٨ صنف وأسعار مكتوبة، وحجز ترابيزة أونلاين.", depth, body)


def build_menu_index():
    depth = 1
    rows = ""
    for c in CATS:
        rows += f'<h3 style="margin-top:26px">{c["name"]}</h3><div class="ptable">' + "".join(
            f'<div class="row"><span>{n}<small style="display:block;color:#8b8073;font-size:.76rem">{d}</small></span><b>{p} ج.م</b></div>'
            for n, d, p, im, tag in c["dishes"]) + "</div>"
    body = hero("المنيو", "١٨ صنف، وكل سعر مكتوب.",
        "المنيو بيتغير مع الموسم، فممكن تلاقي صنف مش موجود. اللي مكتوب هنا هو منيو الأسبوع ده، والأسعار نهائية — مفيش رسوم خدمة بتتضاف على الفاتورة.",
        ['<a class="btn btn-primary" href="../reserve/">احجز ترابيزة</a>', '<a class="btn btn-ghost" href="../visit/">المواعيد والعنوان</a>'],
        "١٨ صنف · ٣ أقسام · أسعار بالجنيه المصري · منيو نباتي متاح",
        ["الأسعار نهائية، مفيش رسوم خدمة", "أطباق نباتية في كل قسم", "الحجز بيتأكد على واتساب في نفس اليوم"])
    body += f'<section class="band"><div class="wrap">{catcards(depth)}{rows}{seccTA("عندك حساسية من حاجة أو طلب خاص؟ اكتبه في الحجز وبنرتبه.", "../reserve/", "احجز ترابيزة")}</div></section>'
    body += endcta(depth=depth)
    return page("menu/", "المنيو والأسعار | زيتون، الزمالك",
                "منيو زيتون الكامل: مقبلات، أطباق رئيسية، وحلويات، بأسعار مكتوبة بالجنيه المصري.", depth, body, trail=[("المنيو", "")])


def build_category(c):
    depth = 2
    cards = "".join(dish_card(d, depth) for d in c["dishes"])
    body = hero(f"المنيو · {c['name']}", c["name"] + " — " + c["tag"],
        c["lead"],
        ['<a class="btn btn-primary" href="../../reserve/">احجز ترابيزة</a>', '<a class="btn btn-ghost" href="../">كل الأقسام</a>'],
        "الأسعار نهائية · المكوّنات من مزارع الفيوم · المطبخ مفتوح على الصالة",
        ["أطباق نباتية متاحة", "الحجز بيتأكد في نفس اليوم"])
    body += f'<section class="band"><div class="wrap"><div class="dishgrid reveal">{cards}</div>{seccTA("المنيو بيتغير مع الموسم — لو صنف مش موجود، بنقولك قبل الأوردر.", "../../reserve/", "احجز ترابيزة")}</div></section>'
    body += endcta(depth=depth)
    return page(f"menu/{c['slug']}/", f"{c['name']} | منيو زيتون، الزمالك",
                f"{c['name']} في زيتون: {c['tag']} بأسعار مكتوبة. {c['lead'][:80]}", depth, body,
                trail=[("المنيو", "menu/"), (c["name"], "")])

def build_kitchen():
    depth = 1
    body = hero("المطبخ", "مطبخ مفتوح، وفحم بلدي، وخضار بتوصل الصبح.",
        "المطبخ في زيتون مفتوح على الصالة بالكامل. اللي بيطبخ بيشوف الصالة، واللي قاعد بيشوف طبقه بيتعمل. الخضار بتوصل من مزارع الفيوم كل يوم الصبح، والسمك من سوق العبور قبل الفجر.",
        ['<a class="btn btn-primary" href="../reserve/">احجز ترابيزة</a>', '<a class="btn btn-ghost" href="../menu/">شوف المنيو</a>'],
        "٦ سنين · مطبخ مفتوح · مشوى فحم بلدي · منيو بيتغير كل موسم",
        ["الأسعار نهائية على المنيو", "أطباق نباتية في كل قسم"])
    body += f"""<section class="band"><div class="wrap"><div class="split">
<div class="prose reveal">
<h2>إزاي بنشتغل</h2>
<p>المنيو ١٨ صنف بس، وده قرار مقصود. مطبخ صغير بيعمل حاجات قليلة كويس، أحسن من مطبخ بيعمل ستين صنف وكلهم متوسطين. لو صنف مش في موسمه، بنشيله من المنيو بدل ما نجيبه مجمّد.</p>
<h3>الفحم</h3>
<p>كل المشويات على فحم بلدي في مشوى مفتوح على الصالة. الفحم بيدّي طعم دخان حقيقي مش ممكن يتقلد بالغاز، وبياخد وقت أطول — عشان كده المشويات بتاخد ٢٥ دقيقة على الأقل.</p>
<h3>الخضار والسمك</h3>
<p>الخضار من مزارع الفيوم، بتوصل كل يوم الصبح. السمك من سوق العبور قبل الفجر، واللي مش طازة مش بيتقدّم. لو الدنيس مش كويس في يوم، بنقولك وبنقترح بديل.</p>
<h3>الحلويات</h3>
<p>أم علي والكنافة بيتعملوا في المطبخ في نفس اليوم، على دفعات. لما تخلص دفعة، بنقولك بصراحة إنها خلصت.</p>
</div>
<div class="fig reveal">{img("charcoal", "شوي على الفحم", "(max-width:879px) 92vw, 46vw", depth)}</div>
</div>{seccTA("تحب تشوف المطبخ؟ اطلب من الويتر، بنوريك المكان.", "../reserve/", "احجز ترابيزة")}</div></section>"""
    body += endcta(depth=depth)
    return page("kitchen/", "المطبخ | زيتون، الزمالك",
                "مطبخ زيتون: مطبخ مفتوح على الصالة، فحم بلدي، خضار من الفيوم وسمك طازة كل يوم.", depth, body, trail=[("المطبخ", "")])


def build_gallery():
    depth = 1
    figs = "".join(f'<figure class="{cl}" data-full="{rel("",depth)}assets/img/{n}-1200.jpg" data-cap="{c}" tabindex="0" role="button" aria-label="تكبير: {c}">{img(n, a, "(max-width:719px) 92vw, 40vw", depth)}<figcaption>{c}</figcaption></figure>' for n, c, a, cl in GALLERY)
    body = hero("الصور", "المكان زي ما هو، بالليل.",
        "الصالة، المشوى، والمطبخ. اضغط على أي صورة تكبر، وامسك السهمين للتنقل.",
        ['<a class="btn btn-primary" href="../reserve/">احجز ترابيزة</a>', '<a class="btn btn-ghost" href="../visit/">العنوان والمواعيد</a>'],
        "٦ صور · ٣٤ ترابيزة · مطبخ مفتوح على الصالة",
        ["زيارة بدون حجز مش مضمونة بعد ٨", "إلغاء مجاني قبل ٣ ساعات"])
    body += f'<section class="band"><div class="wrap"><div class="gal reveal">{figs}</div>{seccTA("المنيو فيه صور مرجعية لأطباق مختارة.", "../menu/", "شوف المنيو")}</div></section>'
    body += endcta(depth=depth)
    return page("gallery/", "صور المطعم | زيتون، الزمالك",
                "صور من مطعم زيتون في الزمالك: الصالة، المشوى على الفحم، والمطبخ المفتوح.", depth, body, trail=[("الصور", "")])


def build_about():
    depth = 1
    body = hero("عن زيتون", "فتحنا ٢٠٢٠ بمطبخ صغير و١٤ ترابيزة.",
        "زيتون بدأ في ٢٠٢٠ في نفس المكان بـ١٤ ترابيزة ومنيو ١٢ صنف. بعد ٦ سنين بقوا ٣٤ ترابيزة و١٨ صنف، ونفس الفكرة: منيو صغير بيتغير مع الموسم، وأسعار مكتوبة.",
        ['<a class="btn btn-primary" href="../reserve/">احجز ترابيزة</a>', '<a class="btn btn-ghost" href="../kitchen/">المطبخ</a>'],
        "٦ سنين · ٤.٨ من ٥ على جوجل · ٩٤١ مراجعة",
        ["الأسعار على المنيو", "أطباق نباتية في كل قسم"])
    body += f"""<section class="band"><div class="wrap"><div class="split">
<div class="prose reveal">
<h2>الحكاية</h2>
<p>زيتون فتح في ٢٠٢٠ بمطبخ صغير و١٤ ترابيزة، في نفس الشارع اللي إحنا فيه دلوقتي. الفكرة كانت إن الأكل المصري اللي بنعمله في البيت يستحق مكان محترم، مش بس أكل شارع.</p>
<p>المنيو بيتبني كل موسم من أول وجديد: بنشوف إيه اللي في السوق، وبنشيل اللي مش في موسمه. عشان كده مش هتلاقي نفس المنيو في يوليو وفي يناير.</p>
<h3>الحاجات اللي مش بنعملها</h3>
<ul>
<li>مفيش رسوم خدمة بتتضاف على الفاتورة. السعر اللي على المنيو هو اللي بتدفعه.</li>
<li>مفيش صنف بنجيبه مجمّد عشان يفضل في المنيو طول السنة.</li>
<li>مفيش «عرض خاص» بيغيّر السعر بعد ما تقعد.</li>
<li>مش بنقبل حجز أكبر من ١٢ فرد من غير ما نكلمك الأول عشان نظبط الترابيزات.</li>
</ul>
<h3>المكان</h3>
<p>٣٤ ترابيزة، وترابيزة على التراس في الشتا. المطبخ مفتوح على آخر الصالة، وتقدر تشوف اللي بيحصل فيه من أي ترابيزة.</p>
</div>
<div class="fig reveal">{img("grand-room", "صالة المطعم من الداخل", "(max-width:879px) 92vw, 46vw", depth)}</div>
</div>{seccTA("عندك مناسبة؟ ابعث على واتساب وبنبعتلك خيارات الترابيزات.", "../reserve/", "احجز ترابيزة")}</div></section>"""
    body += endcta(depth=depth)
    return page("about/", "عن زيتون | مطبخ مصري معاصر في الزمالك",
                "زيتون من ٢٠٢٠ في الزمالك: منيو موسم بـ١٨ صنف، أسعار مكتوبة، ومطبخ مفتوح على الصالة.", depth, body, trail=[("عن زيتون", "")])


def build_visit():
    depth = 1
    body = hero("الزيارة", "١٤ شارع البرازيل، الزمالك — الدور الأرضي.",
        "المطعم مفتوح كل يوم لحد ١٢ بالليل، وآخر أوردر ١١:١٥. الحجز بالميعاد، والترابيزة بتفضل محجوزة ٢٠ دقيقة بعد ميعادك. في مواقف بالتعاون مع جراج الشارع بعد ٨ بالليل.",
        ['<a class="btn btn-primary" href="../reserve/">احجز ترابيزة</a>', f'<a class="btn btn-ghost" href="tel:{PHONE}" dir="ltr">اتصل {PHONE_TXT}</a>'],
        "مفتوح ٧ أيام · ٣٤ ترابيزة · تراس في الشتا",
        ["الترابيزة محفوظة ٢٠ دقيقة", "إلغاء مجاني قبل ٣ ساعات", "خيارات نباتية في كل قسم"])
    body += f"""<section class="band"><div class="wrap"><div class="split">
<div class="reveal"><div class="eyebrow">المواعيد</div><h2>إمتى تلاقينا</h2>
<div class="ptable" style="margin-top:14px">
<div class="row"><span>السبت – الخميس</span><b>١ظ – ١٢م</b></div>
<div class="row"><span>الجمعة</span><b>٢م – ١٢م</b></div>
<div class="row"><span>آخر أوردر</span><b>١١:١٥م</b></div>
<div class="row"><span>المطبخ بيقفل</span><b>١١:٣٠م</b></div>
</div>
<h3 style="margin-top:22px;font-family:var(--f-disp)">إزاي توصل</h3>
<p class="muted" style="margin-top:8px">من شارع ٢٦ يوليو، ادخل شارع البرازيل وامشي ٢٠٠ متر، المطعم على الشمال. أقرب مترو: الزمالك، وبعده ٨ دقايق مشي.</p>
<p style="margin-top:14px"><a class="btn btn-ghost btn-sm" href="https://maps.google.com/?q=Brazil+St+Zamalek+Cairo" target="_blank" rel="noopener">افتح على الخريطة</a></p></div>
<div class="fig reveal">{img("dining", "ترابيزات المطعم", "(max-width:879px) 92vw, 46vw", depth)}</div>
</div>{seccTA("الخميس والجمعة بيمتلوا بعد ٨ — احجز قبلها بيوم.", "../reserve/", "احجز ترابيزة")}</div></section>"""
    body += endcta(depth=depth)
    return page("visit/", "الزيارة والمواعيد | زيتون، الزمالك",
                "عنوان زيتون: ١٤ شارع البرازيل، الزمالك، القاهرة. مفتوح يوميًا ١ظ–١٢م. تليفون وواتساب.", depth, body, trail=[("الزيارة", "")])


def build_reserve():
    depth = 1
    party_chips = "".join(f'<button type="button" class="chip{" on" if p=="٢" else ""}">{p}</button>' for p in ["١","٢","٣","٤","٥","٦","٨","١٠"])
    time_chips = "".join(f'<button type="button" class="chip{" on" if t=="٨:٣٠م" else ""}">{t}</button>' for t in ["١:٣٠م","٣:٠٠م","٦:٠٠م","٧:٣٠م","٨:٣٠م","١٠:٠٠م"])
    body = hero("الحجز", "احجز ترابيزة، والتأكيد بيوصلك في نفس اليوم.",
        "الحجز مش محتاج مكالمة. اختار عدد الأفراد والتاريخ والساعة، اكتب اسمك ورقمك، والرسالة بتتفتح على واتساب فيها كل حاجة. بنأكد الترابيزة في نفس اليوم.",
        ['<a class="btn btn-primary" href="#form">احجز دلوقتي</a>', f'<a class="btn btn-ghost" href="tel:{PHONE}" dir="ltr">أو اتصل {PHONE_TXT}</a>'],
        "تأكيد في نفس اليوم · الترابيزة محفوظة ٢٠ دقيقة · إلغاء مجاني قبل ٣ ساعات",
        ["مفيش رسوم حجز", "الأسعار على المنيو، مفيش رسوم خدمة", "خيارات نباتية في كل قسم"])
    body += f"""<section class="band" id="form"><div class="wrap"><div class="split">
<form class="bookform reveal" id="reserveform" novalidate>
<div class="eyebrow" style="color:var(--saffron);font-size:.72rem;letter-spacing:.3em">عدد الأفراد</div>
<div class="chips" id="partychips">{party_chips}</div>
<div class="eyebrow" style="color:var(--saffron);font-size:.72rem;letter-spacing:.3em;margin-top:18px">الساعة</div>
<div class="chips" id="timechips">{time_chips}</div>
<label class="fld"><span>التاريخ</span><input type="date" name="date" required></label>
<label class="fld"><span>الاسم</span><input name="name" required autocomplete="name" placeholder="اسمك"></label>
<label class="fld"><span>الموبايل</span><input name="phone" required inputmode="tel" autocomplete="tel" placeholder="01xxxxxxxxx"></label>
<label class="fld"><span>ملاحظات (اختياري)</span><textarea name="notes" rows="3" placeholder="حساسية، ترابيزة على التراس، مناسبة"></textarea></label>
<button class="btn btn-primary" type="submit">ابعتهولي على واتساب</button>
<p class="fine">الرسالة بتتفتح على واتساب فيها العدد والتاريخ والساعة. الحجز بيتأكد لما نرد عليك.</p>
</form>
<div class="reveal">
<div class="ptable">
<div class="row"><span>رسوم الحجز</span><b>مفيش</b></div>
<div class="row"><span>الترابيزة بتفضل محجوزة</span><b>٢٠ دقيقة</b></div>
<div class="row"><span>الإلغاء</span><b>قبل ٣ ساعات، مجاني</b></div>
<div class="row"><span>مجموعات أكبر من ١٢</span><b>واتساب الأول</b></div>
</div>
<p class="muted" style="font-size:.84rem;margin-top:14px">لو جاي في مناسبة، اكتبها في الملاحظات وبنبعتلك خيارات الترابيزات والمنيو المخصص.</p>
</div>
</div>{seccTA("مش لاقي ميعاد؟ ابعث على واتساب وبنشوف أقرب بديل.", "https://wa.me/201000000000", "اسأل على واتساب")}</div></section>"""
    body += endcta(depth=depth)
    return page("reserve/", "حجز ترابيزة | زيتون، الزمالك",
                "احجز ترابيزة في زيتون: اختار العدد والتاريخ والساعة، والطلب بيتبعت على واتساب. تأكيد في نفس اليوم.", depth, body, trail=[("الحجز", "")])


def build_404():
    body = """<section class="p404" style="padding:80px 0;text-align:center"><div class="wrap" style="max-width:56ch;margin-inline:auto">
<div style="font-family:var(--f-disp);font-size:clamp(3rem,14vw,6rem);color:var(--saffron);line-height:1">٤٠٤</div>
<h1 style="font-family:var(--f-disp);font-size:clamp(1.4rem,4vw,2rem);margin-top:10px">الصفحة دي مش موجودة</h1>
<p class="muted" style="margin-top:10px">يمكن اللينك قديم أو فيه غلطة. دي الصفحات اللي بتدور عليها غالبًا:</p>
<div style="display:flex;gap:10px;justify-content:center;flex-wrap:wrap;margin-top:22px">
<a class="btn btn-primary" href="/zeitoun-kitchen/reserve/">احجز ترابيزة</a>
<a class="btn btn-ghost" href="/zeitoun-kitchen/menu/">المنيو</a>
<a class="btn btn-ghost" href="/zeitoun-kitchen/visit/">العنوان</a>
<a class="btn btn-ghost" href="/zeitoun-kitchen/">الرئيسية</a>
</div></div></section>"""
    out = head("الصفحة مش موجودة | زيتون", "الصفحة المطلوبة مش موجودة. ارجع للرئيسية أو احجز ترابيزة.", "404.html", 0)
    out += topbar("", 0) + header("", 0) + body + footer("", 0)
    open(os.path.join(ROOT, "404.html"), "w", encoding="utf-8").write(out)


def build_en():
    depth = 1
    rows = "".join(f'<div class="row"><span>{n}<small style="display:block;color:#8b8073;font-size:.76rem">{d}</small></span><b>{p} EGP</b></div>'
                   for n, d, p, im, tag in CATS[1]["dishes"])
    body = hero("Contemporary Egyptian kitchen · Zamalek, Cairo",
        "The food we grew up on, cooked properly.",
        "Zeitoun is a contemporary Egyptian kitchen at 14 Brazil Street, Zamalek. A seasonal menu of 18 dishes: charcoal grills, molokhia chopped by hand, and desserts made in house. The kitchen is open to the room.",
        ['<a class="btn btn-primary" href="https://wa.me/201000000000" rel="noopener">Book on WhatsApp</a>', '<a class="btn btn-ghost" href="../menu/">Menu and prices (Arabic)</a>'],
        "4.8 of 5 on Google · 941 reviews · 34 tables · open until midnight",
        ["Booking confirmed on WhatsApp the same day", "Prices on the menu, no service charge", "Free cancellation up to 3 hours before"],
        img("room", "The dining room at Zeitoun", "(max-width:879px) 92vw, 42vw", depth, lazy=False))
    body += f'<section class="band"><div class="wrap"><div class="sec-head"><div class="eyebrow">The menu</div><h2>Mains, with the price on every line</h2><p>Eighteen dishes, changed with the season. Nothing is added to the bill.</p></div><div class="ptable">{rows}</div></div></section>'
    body += endcta("One next step", "Send a WhatsApp with the date, the time and how many of you. We confirm the same day.", depth=depth, book="https://wa.me/201000000000")
    return page("en/", "Zeitoun — contemporary Egyptian kitchen in Zamalek, Cairo",
                "Zeitoun, Zamalek: a seasonal Egyptian menu of 18 dishes, charcoal grills and prices on every line. Book on WhatsApp.", depth, body,
                trail=[("English", "")], lang="en")


def build_sitemap():
    urls = "".join(f"<url><loc>{BASE}/{p}</loc><changefreq>monthly</changefreq><priority>{'1.0' if p=='' else '0.7'}</priority></url>" for p in PAGES)
    open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + urls + "</urlset>")
    open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8").write(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")


def main():
    build_home(); build_menu_index()
    for c in CATS: build_category(c)
    build_kitchen(); build_gallery(); build_about(); build_visit(); build_reserve()
    build_en(); build_404(); build_sitemap()
    print("built %d pages" % (len(PAGES) + 1))


def label_demo():
    from pathlib import Path
    from html import escape
    import re
    from urllib.parse import urlsplit
    stem=Path(ROOT).name
    route='reserve'
    for page in Path(ROOT).rglob('*.html'):
        if '.git' in page.parts: continue
        s=page.read_text(); en='<html lang="en"' in s
        relative=page.relative_to(ROOT)
        r='../'*len(relative.parts[:-1]) or './'
        if relative.name=='404.html':
            s=s.replace('<head>', f'<head><base href="/{stem}/">', 1)
        notice='Portfolio demo · Sample prices and figures · No live bookings or messages' if en else 'بورتفوليو تجريبي · الأسعار والأرقام أمثلة · مفيش حجز أو إرسال حقيقي'
        s=re.sub(r'(<body[^>]*>)',lambda m:m[1]+f'<div class="demo-note" lang="{"en" if en else "ar"}">{notice}</div>',s,count=1)
        s=re.sub(r'<script type="application/ld\+json">.*?</script>','',s,flags=re.S)
        s=re.sub(r'href="(?:tel:[^"]+|(?:\.\./)*https://wa\.me/[^"]+)"',f'href="{r}{route}/"',s)
        s=s.replace('0100 000 0000','معاينة الطلب').replace('+20 100 000 0000','Preview only')
        s=s.replace('أمثلة لتقييمات الزباين','أمثلة لتقييمات الزباين').replace('تقييم جوجل من','مثال لتقييم من').replace('على جوجل','(تقييم تجريبي)').replace('on Google','(sample rating)').replace('من عملاء حقيقيين، مش وعد.','من بيانات افتراضية لتوضيح الفكرة.').replace('من عميل</div>','مثال افتراضي</div>').replace('مكتوبة بواسطة أطباء العيادة','محتوى تجريبي').replace('مكتوب بواسطة أطباء العيادة','محتوى تجريبي')
        previews={'bareeq-dental':'ده عرض تجريبي لطلب الحجز. المواعيد للعرض بس.','zeitoun-kitchen':'ده عرض لطريقة حجز الترابيزة. مفيش أي حجز حقيقي.','mi3ad':'ده عرض لطريقة تجربة المنتج. مفيش اشتراك فعلي ولا تواصل.'}
        def preview_form(m):
            form=m[0]; form=re.sub(r'<form\b([^>]*)>',r'<form\1>',form, count=1)
            form=re.sub(r'(<input\b[^>]*name="name"[^>]*)(>)',r'\1 value="اسم تجريبي" maxlength="80"\2',form)
            form=re.sub(r'(<input\b[^>]*name="clinic"[^>]*)(>)',r'\1 value="عيادة تجريبية" maxlength="80"\2',form)
            form=re.sub(r'<input\s+[^>]*name="phone"[^>]*>', '<input name="phone" value="رقم غير حقيقي" disabled>',form)
            form=re.sub(r'(<button[^>]*type="submit"[^>]*>).*?(</button>)',r'\1عاينوا الرسالة\2',form,flags=re.S)
            form=re.sub(r'<p class="fine"[^>]*>.*?</p>','',form,flags=re.S)
            form=form.replace('type="submit"','type="submit" disabled data-preview-submit')
            return form.replace('</form>',f'<p class="fine">{previews[stem]} استخدموا بيانات تجريبية فقط.</p><pre class="demo-preview" tabindex="-1" hidden></pre></form>')
        s=re.sub(r'<form\b[^>]*>.*?</form>',preview_form,s,flags=re.S)
        s=re.sub(r'(<meta (?:name="description"|property="og:description") content=")',lambda m:m[1]+('Portfolio demo. ' if en else 'نموذج بورتفوليو. '),s)
        page.write_text(s)

if __name__ == "__main__":
    main()
    label_demo()
