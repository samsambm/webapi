"""Generate campaign ad HTML files sharing the ad4 design. Run, then render with render.js."""
import re
base = open('ad4.html', encoding='utf-8').read()
HEAD = base.split('<body>')[0]
HEAD += ''  # css already includes .stamp/.st/.ph/.pc/.pt/.pcl/.pg

def chip(text, kind):
    c = {'g': ('#e6f7c8', '#2f6b10'), 'o': ('#ffe8cc', '#b35c00'), 'b': ('#e7f0ff', '#1c5fc4'),
         'r': ('#ffe3e3', '#c92a2a'), 'n': ('#eef0ec', '#55615a')}[kind]
    return f'<span class="st" style="background:{c[0]};color:{c[1]}">{text}</span>'

BAR = {'g': '#2f9e44', 'o': '#f08c00', 'b': '#1c7ed6', 'r': '#e03131', 'n': '#adb5bd'}

def card(title, sub, status, kind, pct=None):
    bar = f'<div class="pg"><b style="width:{pct}%;background:{BAR[kind]}"></b></div>' if pct is not None else ''
    return f'<div class="pc"><div class="pt">{title} {chip(status, kind)}</div><div class="pcl">{sub}</div>{bar}</div>'

def phone(title, badge, cards):
    return (f'<div class="phone"><div class="notch"></div><div class="ph">{title} <span>{badge}</span></div>'
            + ''.join(card(*c) for c in cards) + '</div>')

def doc(title, meta, lines, total, stamp):
    li = ''.join(f'<div class="li"><span>{a}</span><span>{b}</span></div>' for a, b in lines)
    tot = f'<div class="li tot"><span>{total[0]}</span><span>{total[1]}</span></div>' if total else ''
    st = f'<div class="stamp">{stamp}</div>' if stamp else ''
    return f'<div class="receipt"><h3>{title}</h3><div class="d">{meta}</div>{li}{tot}</div>{st}'

def page(pill, l1, l2, sub, docu, ph, checks):
    ch = ''.join(f'<div>{c}</div>' for c in checks)
    return (HEAD + f'''<body>
<span class="pill">✦ {pill}</span>
<h1>{l1}<br><em>{l2}</em></h1>
<p class="sub">{sub}</p>
<div class="stage">{docu}<div class="arrow">←</div>{ph}</div>
<div class="list">{ch}</div>
<div class="cta"><span class="btn">נסו עכשיו</span><span class="url">neatrow.app</span></div>
</body></html>''')

ADS = {}
ADS['ad5_orders'] = page('הזמנות – בלי טלפונים לספקים', 'הזמנה יצאה.', 'אתם יודעים איפה.',
  'מהזמנת הרכש ועד האספקה לאתר – כל הזמנה עם סטטוס, ספק ותאריך, במקום אחד.',
  doc('הזמנת רכש #578', 'ספק: חומרי בניין השרון · 01/12/2026',
      [('מלט 50 ק״ג ×40', '₪1,160'), ('בלוקים 20 ×300', '₪2,100'), ('ברזל 12 מ״מ ×60', '₪3,480'), ('הובלה למנוף', '₪450')],
      ('סה״כ', '₪7,190'), 'סופקה ✓'),
  phone('ההזמנות שלי', '7 פתוחות', [
      ('#578 · חומרי בניין', 'שיפוץ מטבח · ₪7,190', 'סופקה', 'g', 100),
      ('#581 · אלומיניום', 'דירה ברחוב הגפן · ₪12,400', 'בדרך', 'b', 65),
      ('#583 · קרמיקה', 'משרדי חברת אור · ₪9,850', 'נשלחה לספק', 'o', 30),
      ('#584 · חשמל', 'מרפסת – בית כהן · ₪2,300', 'ממתינה לאישור', 'n', 10)]),
  ['מעקב אספקה', 'ספקים במקום אחד', 'שיוך לפרויקט'])

ADS['ad6_inventory'] = page('מלאי – תמיד מעודכן', 'המלאי נגמר?', 'תדעו לפני כולם.',
  'כמויות בזמן אמת, התראה כשפריט יורד מהמינימום, והזמנה חוזרת בלחיצה.',
  doc('התראת מלאי נמוך', 'מחסן ראשי · כמות שנשארה',
      [('צבע לבן 18 ל׳', '4'), ('צנרת PVC 4 אינץ׳', '2'), ('דבק קרמיקה', '6'), ('סיליקון שקוף', '3')],
      None, 'הוזמן ✓'),
  phone('מלאי', '128 פריטים', [
      ('צבע לבן 18 ל׳', 'נשארו 4 יח׳ · מינימום 10', 'נמוך', 'r', 25),
      ('ברגים 5 מ״מ', '1,200 יח׳ · מחסן ראשי', 'תקין', 'g', 85),
      ('דבק קרמיקה', '6 שקים · מינימום 12', 'להזמין', 'o', 40),
      ('לוחות גבס', '48 לוחות · באתר הגפן', 'תקין', 'g', 70)]),
  ['התראות מינימום', 'כמה מחסנים', 'הזמנה חוזרת'])

ADS['ad7_clients'] = page('ניהול לקוחות', 'כל לקוח.', 'כל שיחה. כל שקל.',
  'היסטוריה, הצעות, תשלומים ופרויקטים של כל לקוח – בכרטיס אחד, בלי לחפש בוואטסאפ.',
  doc('כרטיס לקוח: משפחת לוי', 'רחוב הזית 12, רעננה',
      [('הצעה #1042', 'אושרה'), ('פרויקט', 'שיפוץ מטבח'), ('שולם עד כה', '₪6,000')],
      ('יתרה לתשלום', '₪13,350'), None),
  phone('הלקוחות שלי', '86 לקוחות', [
      ('משפחת לוי', 'שיפוץ מטבח · דיברנו היום', 'לקוח פעיל', 'g', None),
      ('דנה אברהם', 'ביקשה הצעה לאמבטיה', 'ליד חדש', 'b', None),
      ('חברת אור בע״מ', 'הצעה נשלחה לפני 5 ימים', 'לחזור אליו', 'o', None),
      ('משפחת כהן', 'מרפסת · תשלום אחרון', 'יתרה פתוחה', 'r', None),
      ('יוסי מזרחי', 'פרויקט הסתיים במרץ', 'לקוח עבר', 'n', None)]),
  ['כרטיס לקוח מלא', 'מעקב תשלומים', 'תזכורות חזרה'])

ADS['ad8_field'] = page('סוכני שטח', 'הצוות בשטח.', 'אתם בתמונה.',
  'מי איפה, אילו ביקורים בוצעו ומה נסגר – הסוכנים מדווחים מהנייד, ואתם רואים הכול מיד.',
  doc('דוח יומי – אבי כהן', 'סוכן שטח · 01/12/2026',
      [('ביקורים', '5'), ('הזמנות שנסגרו', '3'), ('הצעות שנשלחו', '2'), ('ק״מ', '86')],
      ('מכירות היום', '₪8,400'), 'דווח ✓'),
  phone('סוכנים בשטח', '4 פעילים', [
      ('אבי כהן', 'סגר הזמנה · חולון', 'סגר עסקה', 'g', None),
      ('מיכל לוי', 'פגישה אצל לקוח · רמת גן', 'בפגישה', 'b', None),
      ('רון שמש', 'בדרך ללקוח הבא · נתניה', 'בדרך', 'o', None),
      ('שירן דוד', '6 ביקורים היום', 'סיימה יום', 'n', None)]),
  ['דיווח מהנייד', 'ביקורים ומכירות', 'מעקב יומי'])

# Google landscape 1200x628
LAND_CSS = '''<style>
body{width:1200px!important;height:628px!important;padding:44px 52px!important}
h1{font-size:68px!important;margin-top:18px!important}
.sub{font-size:26px!important;max-width:560px!important;margin-top:16px!important}
.pill{font-size:20px!important;padding:6px 18px!important}
.cta{bottom:44px!important;right:52px!important;left:auto!important;gap:28px;justify-content:flex-start!important}
.btn{font-size:30px!important;padding:16px 36px!important}.url{font-size:28px!important;color:#c6f36b}
.phone{position:absolute!important;left:60px!important;top:40px!important;width:400px!important;height:620px!important;transform:none}
.side{position:absolute;left:0;top:0;width:520px;height:628px;overflow:hidden}
</style>'''
def land(pill, l1, l2, sub, ph):
    return (HEAD.replace('</head>', LAND_CSS + '</head>') + f'''<body>
<span class="pill">✦ {pill}</span>
<h1>{l1}<br><em>{l2}</em></h1>
<p class="sub">{sub}</p>
<div class="side">{ph}</div>
<div class="cta"><span class="btn">נסו עכשיו</span><span class="url">neatrow.app</span></div>
</body></html>''')

ADS['g1_overview_1200x628'] = land('ניהול העסק – במקום אחד', 'כל העסק.', 'במסך אחד.',
  'פרויקטים, לקוחות, הזמנות, מלאי והצעות מחיר – מסודר, מעודכן ונגיש מהנייד.',
  phone('הפרויקטים שלי', '4 פעילים', [
      ('שיפוץ מטבח', 'משפחת לוי · ₪19,350', 'בביצוע', 'g', 70),
      ('דירה ברחוב הגפן', 'הצעת מחיר נשלחה · ₪42,800', 'ממתין לאישור', 'o', 15),
      ('משרדי חברת אור', 'אספקה ביום ה׳ · ₪27,500', 'הזמנה בדרך', 'b', 45),
      ('מרפסת – בית כהן', 'משפחת כהן · ₪11,200', 'כמעט סיום', 'g', 92)]))
ADS['g2_quotes_1200x628'] = land('הצעות מחיר', 'הצעת מחיר בדקה.', 'כל השאר – מסודר.',
  'שולחים הצעה מקצועית ללקוח, ורואים מתי אושרה – בלי אקסלים ובלי לרדוף.',
  phone('הצעות מחיר', '3 ממתינות', [
      ('#1042 · משפחת לוי', 'שיפוץ מטבח · ₪19,350', 'אושרה', 'g', None),
      ('#1043 · דירה בגפן', 'נשלחה לפני יומיים · ₪42,800', 'ממתינה', 'o', None),
      ('#1044 · חברת אור', 'נפתחה ע״י הלקוח · ₪27,500', 'נצפתה', 'b', None),
      ('#1045 · דנה אברהם', 'אמבטיה · ₪14,900', 'טיוטה', 'n', None)]))

for name, html in ADS.items():
    open(f'{name}.html', 'w', encoding='utf-8').write(html)
print(' '.join(ADS))
