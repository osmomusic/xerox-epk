import json, html, os
BP = 'https://www.beatport.com/'
SP = 'https://open.spotify.com/artist/1Ug0v7nUCFHnGOpWUfOBjr'
BPA = BP + 'artist/xerox/6337'
HOM = BP + 'search/labels?q=HOMmega'
SC = 'https://soundcloud.com/xeroxmusicofficial'
SET = SC + '/xerox-freeman-retro-live-set'
VM = BP + 'search?q=Vertical%20Mode'
HR = 'https://open.spotify.com/album/5bvXH2wYfvq0reyZfN6uZz'
PRESS = 'https://psymedia.co.za/?p=133793'

latest = [
    dict(n=4, t='Fire', y=('Dec 2024', 'דצמבר 2024'), l='HOMmega Productions', by=('Xerox', 'Xerox'), url=BP + 'track/fire/19877361', sp='https://open.spotify.com/track/0kLdTxmJGQHCTU5fIf33nJ'),
    dict(n=5, t='Seven Gates', y=('2018', '2018'), l='Shamanic Tales', by=('Vertical Mode &amp; Astrix', 'Vertical Mode ו־Astrix'), url=BP + 'track/seven-gates/11825216', sp='https://open.spotify.com/album/20sYCO6cj6CJI8ElLnxiKO'),
    dict(n=6, t='Inspace', y=('Jan 2025', 'ינואר 2025'), l='HOMmega Productions', by=('Xerox', 'Xerox'), url=BP + 'release/inspace/4906519', sp='https://open.spotify.com/album/2btyldTTTd30aTACyvQIWW'),
]
top = [
    dict(n=1, t='Gravity Waves (Infected Mushroom 2017 Remix)', y=('2017', '2017'), l='Mushroom Touring Inc.', by=('Xerox &amp; Infected Mushroom', 'Xerox ו־Infected Mushroom'), sup=('#1 in Xerox’s Beatport Top 10 — 2.5M+ Spotify plays', 'מקום 1 בטופ 10 של Xerox ב־Beatport — יותר מ־2.5 מיליון השמעות ב־Spotify'), url=BP + 'track/gravity-waves/18435956', sp='https://open.spotify.com/album/0k4ZMW1xjjyUGKzCtyvfpo'),
    dict(n=2, t='3D (Original Mix)', y=('2004', '2004'), l='HOMmega Productions', by=('Xerox &amp; Illumination', 'Xerox ו־Illumination'), sup=('#2 in Xerox’s Beatport Top 10', 'מקום 2 בטופ 10 של Xerox ב־Beatport'), url=BP + 'track/3d/13596957', sp='https://open.spotify.com/album/5C4Nmuz8EZqkN6ALovXc5E'),
    dict(n=3, t='Night Shift (Spectra Sonics &amp; Tsuyoshi Suzuki Remix)', y=('2024', '2024'), l='HOMmega Productions', by=('Xerox &amp; Illumination', 'Xerox ו־Illumination'), sup=('#3 in Xerox’s Beatport Top 10', 'מקום 3 בטופ 10 של Xerox ב־Beatport'), url=BP + 'track/night-shift/18645200', sp='https://open.spotify.com/album/6QvCtnz0U7DkiZfmdaEYVZ'),
]

def card(r, i, P, sizes):
    listen = 'Listen ↗' if i == 0 else 'להאזנה ↗'
    aria = ('Listen to ' if i == 0 else 'האזנה ל־') + r['t']
    alt = r['t'] + (' cover artwork' if i == 0 else ' — עטיפת הריליס')
    h3dir = '' if i == 0 else ' dir="ltr"'
    sup = f'<p class="support">{r["sup"][i]}</p>' if 'sup' in r else ''
    return (f'<article class="release"><a class="art" href="{r["url"]}" target="_blank" rel="noopener noreferrer" aria-label="{aria}">'
            f'<img src="{P}assets/cover-{r["n"]}-640.webp" srcset="{P}assets/cover-{r["n"]}-320.webp 320w, {P}assets/cover-{r["n"]}-640.webp 640w" sizes="{sizes}" alt="{alt}" loading="lazy" width="640" height="640" decoding="async"><span class="play">↗</span></a>'
            f'<p class="eyebrow">{r["y"][i]} · {r["l"]}</p><h3{h3dir}>{r["t"]}</h3><p dir="ltr">{r["by"][0]}</p>{sup}'
            f'<div class="listen-links"><a class="text-link" href="{r["url"]}" target="_blank" rel="noopener noreferrer">Beatport ↗</a><a class="text-link" href="{r["sp"]}" target="_blank" rel="noopener noreferrer">Spotify ↗</a></div></article>')

T = {
 'en': dict(
   lang='en', dir='', P='', title='Xerox – Official Website | Psytrance Pioneer, Producer &amp; DJ',
   desc='Official website of Xerox (Moshe Keinan), psytrance pioneer, producer and DJ since 1996. New releases, music, live sets and booking.',
   pdf='Xerox-EPK-2026.pdf', pdfaria='Download the Xerox EPK as PDF',
   skip='Skip to content', brand='XEROX', brandsub='EPK / 2026', menu='Menu', navlabel='Main navigation',
   nav=['About', 'Music', 'Listen', 'Label', 'Booking ↗', '<span class="full">Download </span>EPK ↓'], langlabel='Select language',
   eyebrow='Psytrance pioneer · Producer · DJ', h1='XEROX<span class="dot">.</span>', genre='PSYTRANCE / FULL-ON / PROGRESSIVE',
   intro='Psychedelic storytelling.<br>Dancefloor energy.', b1='Explore the music ↗', b2='Book Xerox', b3='↓ Download EPK',
   portraitalt='Portrait of Xerox (Moshe Keinan)', caption='THE SOUND. THE STORY. THE ARTIST.',
   stats=[('Producing since', '1996', ''), ('Catalogue', '500+', 'releases &amp; remixes'), ('Streams', '6M+', ''), ('Home label', 'HOMMEGA', 'co-founder · Head of A&amp;R')],
   s1='About the artist', h2a='XEROX<br>BIOGRAPHY.', large='Goa roots.<br>Full-on power.<br>Progressive precision.',
   prose=['With nearly three decades at the forefront of psychedelic trance, Xerox (Moshe Keinan) is one of the genre’s most influential pioneers. Since 1996, his distinctive sound has helped shape the evolution of psytrance, from its Goa roots to modern full-on and progressive sounds.', 'Co-founder and Head of A&amp;R at the legendary HOMmega Productions, Xerox has released over 500 tracks and remixes across leading labels including TIP, Iboga, Black Hole, Armada and Spin Twist.', 'From timeless classics like <em>Science Is God</em> and <em>Gravity Waves</em> to internationally acclaimed projects Xerox &amp; Illumination and Vertical Mode, his career spans nine studio albums, multiple Beatport #1 hits and over six million streams.', 'Having performed at iconic destinations including Boom Festival, Ozora Festival and London’s Brixton Academy, Xerox continues to deliver powerful, cutting-edge psychedelic experiences to dancefloors worldwide.', 'With new solo material on the horizon, Xerox is writing the next chapter of an extraordinary musical legacy.'],
   livealt='Gold-toned artwork of Xerox', collab='Key collaborators',
   s2='Music', h2b='MUSIC &amp;<br>RELEASES.', full='Full catalogue ↗',
   seo='Discover Xerox’s psytrance, full-on and progressive releases — from the Infected Mushroom remix of Gravity Waves to his newest records. Listen on Spotify and Beatport.',
   lab1='Top Releases', lab2='Beatport top tracks',
   note='Across 500+ releases, Xerox’s music has passed 6 million streams — <em>Gravity Waves (Infected Mushroom 2017 Remix)</em> alone has more than 2.5 million plays on Spotify.',
   relon='Released on',
   s3='Listen &amp; watch', h2c='DJ &amp; LIVE SETS.', mixalt='Xerox artwork', mixspan='PLAY SET ↗', mixaria='Listen to Xerox &amp; Freeman — Retro Live Set',
   mixeye='SoundCloud · Full set', mixh3='XEROX &amp; FREEMAN<br>RETRO LIVE SET',
   mixp='A retro live set from Xerox &amp; Freeman, the duo behind the debut album Human Race — listen to the full set on SoundCloud.',
   yteye='YouTube · Full set · 56 min', ytp='Close to an hour of Xerox live in the mix — full-on psytrance from a 2020 set. Watch the full video on YouTube.', ytbtn='Watch on YouTube ↗', ytplay='Play the set', scplay='Play the set',
   mixbtn='Listen on SoundCloud ↗', roweye='Spotify · 2.5M+ plays', rowh3='Gravity Waves (Infected Mushroom 2017 Remix)', rowa='Listen on Spotify ↗',
   s4='Projects &amp; label', p1eye='Projects &amp; collaborations', p1h='PROJECTS.', p1a='Listen to Human Race ↗',
   proj=[('Vertical Mode','With Volcano · Since 2013','one of the leading acts of the progressive psytrance era, with a long run of Beatport #1 hits.'),
         ('Xerox &amp; Illumination','With Amir Dvir · Since 2004','a dark, electrifying full-on project — three albums and anthems like Battleship and Ghost in the Machine.'),
         ('Xerox &amp; Freeman','With Freeman · 1998','the duo behind the debut album Human Race, a key record in the move from Goa trance to full-on.')],
   p2eye='Label · Co-founder · Head of A&amp;R', p2p='The label Xerox co-founded with the late Eyal Yankovich — a home of Israeli psytrance whose late-’90s sound he helped define, and where he still leads A&amp;R today.', sig='Signature records', p2a='Discover HOMmega ↗',
   s5='Support &amp; press', supeye='Remixed by &amp; collaborated with', quote='“Only hard work brings success.”', qp='Xerox in conversation with Psymedia on Vertical Mode and three decades in psytrance.', qa='Read the interview ↗',
   s6='Booking', h2d='LET’S MAKE<br>SOME NOISE<span class="dot">.</span>', bookp='Book Xerox.',
   bk1eye='Booking', bk1='Booking email — to be added', bk2eye='Label &amp; artist', bk2b='Xerox on Beatport ↗',
   foot=[('Spotify ↗', SP), ('Beatport ↗', BPA), ('SoundCloud ↗', SC)], top='Back to top ↑',
   sizes1='(max-width:700px) 42vw, (max-width:1000px) 32vw, 33vw'),
 'he': dict(
   lang='he', dir=' dir="rtl"', P='../', title='Xerox – האתר הרשמי | חלוץ הפסייטראנס, מפיק ודי־ג׳יי',
   desc='האתר הרשמי של Xerox (משה קינן), חלוץ הפסייטראנס, מפיק ודי־ג׳יי מאז 1996. ריליסים חדשים, מוזיקה, סטים והזמנת הופעות.',
   pdf='Xerox-EPK-2026-HE.pdf', pdfaria='הורדת ערכת העיתונות של Xerox בקובץ PDF',
   skip='דילוג לתוכן', brand='XEROX', brandsub='ערכת עיתונות / 2026', menu='תפריט', navlabel='ניווט ראשי',
   nav=['אודות', 'מוזיקה', 'האזנה', 'לייבל', '<span class="full">הזמנת </span>הופעות ↗', '<span class="full">הורדת </span>EPK ↓'], langlabel='בחירת שפה',
   eyebrow='חלוץ הפסייטראנס · מפיק · די־ג׳יי', h1='XEROX<span class="dot">.</span>', genre='פסייטראנס / פול־און / פרוגרסיב',
   intro='סיפור פסיכדלי.<br>אנרגיה של רחבת הריקודים.', b1='גלו את המוזיקה ↗', b2='הזמנת הופעות', b3='↓ הורדת EPK',
   portraitalt='דיוקן של Xerox (משה קינן)', caption='הסאונד. הסיפור. האמן.',
   stats=[('מפיק מאז', '1996', ''), ('קטלוג', '500+', 'ריליסים ורמיקסים'), ('השמעות', '6M+', ''), ('לייבל הבית', 'HOMMEGA', 'מייסד שותף · ראש A&amp;R')],
   s1='על האמן', h2a='XEROX<br>ביוגרפיה.', large='שורשי גואה.<br>עוצמת פול־און.<br>דיוק פרוגרסיבי.',
   prose=['עם כמעט שלושה עשורים בחזית הטראנס הפסיכדלי, Xerox (משה קינן) הוא מהחלוצים המשפיעים ביותר בז׳אנר. מאז 1996 הסאונד הייחודי שלו עזר לעצב את התפתחות הפסייטראנס — משורשי הגואה ועד הפול־און והפרוגרסיב של היום.', 'כמייסד שותף וראש מחלקת A&amp;R בלייבל האגדי HOMmega Productions, Xerox הוציא יותר מ־500 טראקים ורמיקסים בלייבלים מובילים, ביניהם TIP,\u200f Iboga,\u200f Black Hole,\u200f Armada ו־Spin Twist.', 'מקלאסיקות על־זמניות כמו <em dir="ltr">Science Is God</em> ו־<em dir="ltr">Gravity Waves</em> ועד הפרויקטים המוערכים בעולם Xerox &amp; Illumination ו־Vertical Mode — הקריירה שלו כוללת תשעה אלבומי אולפן, כמה מקומות ראשונים ב־Beatport ויותר משישה מיליון השמעות.', 'אחרי הופעות במקומות אייקוניים כמו Boom Festival,\u200f Ozora Festival ו־Brixton Academy בלונדון, Xerox ממשיך להביא לרחבות ברחבי העולם חוויות פסיכדליות עוצמתיות וחדשניות.', 'עם חומרי סולו חדשים בדרך, Xerox כותב את הפרק הבא במורשת מוזיקלית יוצאת דופן.'],
   livealt='יצירה בגוני זהב של Xerox', collab='שיתופי פעולה מרכזיים',
   s2='מוזיקה', h2b='מוזיקה<br>וריליסים.', full='לקטלוג המלא ↗',
   seo='גלו את הריליסים של Xerox בפסייטראנס, פול־און ופרוגרסיב — מהרמיקס של Infected Mushroom ל־Gravity Waves ועד היציאות החדשות. האזינו ב־Spotify וב־Beatport.',
   lab1='ריליסים מובילים', lab2='הטראקים המובילים ב־Beatport',
   note='על פני יותר מ־500 ריליסים, המוזיקה של Xerox עברה 6 מיליון השמעות — ול־<em dir="ltr">Gravity Waves (Infected Mushroom 2017 Remix)</em> לבדו יש יותר מ־2.5 מיליון השמעות ב־Spotify.',
   relon='יצירות שיצאו בלייבלים',
   s3='האזנה וצפייה', h2c='סטים והופעות.', mixalt='יצירה של Xerox', mixspan='האזינו לסט ↗', mixaria='האזנה ל־Xerox &amp; Freeman — Retro Live Set',
   mixeye='SoundCloud · הסט המלא', mixh3='XEROX &amp; FREEMAN<br>RETRO LIVE SET',
   mixp='סט לייב רטרו של Xerox ו־Freeman, הצמד שמאחורי אלבום הבכורה Human Race — האזינו לסט המלא ב־SoundCloud.',
   yteye='YouTube · הסט המלא · 56 דקות', ytp='כמעט שעה של Xerox בלייב מיקס — פול־און פסייטראנס מסט משנת 2020. צפו בווידאו המלא ביוטיוב.', ytbtn='לצפייה ביוטיוב ↗', ytplay='נגנו את הסט', scplay='נגנו את הסט',
   mixbtn='להאזנה ב־SoundCloud ↗', roweye='Spotify · יותר מ־2.5 מיליון השמעות', rowh3='Gravity Waves (Infected Mushroom 2017 Remix)', rowa='להאזנה ב־Spotify ↗',
   s4='פרויקטים ולייבל', p1eye='פרויקטים ושיתופי פעולה', p1h='פרויקטים.', p1a='להאזנה ל־Human Race ↗',
   proj=[('Vertical Mode','עם Volcano · מאז 2013','מהשמות המובילים בעידן הפרוגרסיב פסייטראנס, עם שורה ארוכה של מקומות ראשונים ב־Beatport.'),
         ('Xerox &amp; Illumination','עם אמיר דביר · מאז 2004','פרויקט פול־און אפל וחשמלי — שלושה אלבומים והמנונים כמו Battleship ו־Ghost in the Machine.'),
         ('Xerox &amp; Freeman','עם Freeman · 1998','הצמד שמאחורי אלבום הבכורה Human Race, תקליט מפתח במעבר מגואה טראנס לפול־און.')],
   p2eye='לייבל · מייסד שותף · ראש A&amp;R', p2p='הלייבל ש־Xerox הקים יחד עם אייל ינקוביץ׳ ז״ל — בית של הפסייטראנס הישראלי, שאת הסאונד שלו בסוף שנות ה־90 עזר להגדיר, ושבו הוא מוביל עד היום את ה־A&amp;R.', sig='יצירות מובילות', p2a='גלו את HOMmega ↗',
   s5='תמיכה ותקשורת', supeye='רמיקסים ושיתופי פעולה', quote='״רק עבודה קשה מביאה הצלחה.״', qp='Xerox בריאיון ל־Psymedia על Vertical Mode ועל שלושה עשורים בפסייטראנס.', qa='לקריאת הריאיון ↗',
   s6='הזמנת הופעות', h2d='בואו נרים<br>את הרחבה<span class="dot">.</span>', bookp='להזמנת הופעות של Xerox.',
   bk1eye='הזמנת הופעות', bk1='אימייל להזמנות — יתווסף בקרוב', bk2eye='הלייבל והאמן', bk2b='Xerox ב־Beatport ↗',
   foot=[('Spotify ↗', SP), ('Beatport ↗', BPA), ('SoundCloud ↗', SC)], top='חזרה לראש העמוד ↑',
   sizes1='(max-width:700px) 42vw, (max-width:1000px) 32vw, 33vw'),
}

DL_HELPER = """<script>(function(){if(!window.claude||!claude.use)return;var dl=null;claude.use('downloads').then(function(d){dl=d}).catch(function(){});document.addEventListener('click',async function(e){var a=e.target.closest('a[download]');if(!a)return;e.preventDefault();if(!dl)return;try{var r=await fetch(a.getAttribute('href'));await dl.save({filename:a.getAttribute('download'),data:await r.blob()})}catch(err){}},true);})();</script>"""

from legal import LEGAL_CSS
def page(k, P=None):
    t = T[k]; i = 0 if k == 'en' else 1; P = t['P'] if P is None else P; S = 'noopener noreferrer'
    pdf = f'{P}{t["pdf"]}'
    nav = t['nav']
    en_cur = ' aria-current="page"' if k == 'en' else ''; he_cur = ' aria-current="page"' if k == 'he' else ''
    stats = ''.join(f'<div><span>{a}</span><strong>{b}{(" <small>"+c+"</small>") if c else ""}</strong></div>' for a, b, c in t['stats'])
    prose = ''.join(f'<p>{p}</p>' for p in t['prose'])
    L = ''.join(card(r, i, P, t['sizes1']) for r in latest)
    Tp = ''.join(card(r, i, P, t['sizes1']) for r in top)
    BASE = os.environ.get('BASEURL','')
    OGB = (BASE + '/') if BASE else P
    OGU = (BASE + ('/he/' if k=='he' else '/')) if BASE else ''
    LOGO = os.environ.get('LOGO')
    if LOGO:
        t = dict(t, h1=f'<img class="logo" src="{P}assets/xerox-logo.png" alt="XEROX" width="974" height="159">', brand=f'<img class="brand-logo" src="{P}assets/xerox-logo.png" alt="XEROX" width="974" height="159">')
    projs = ''.join(f'<p class="eyebrow" style="margin:30px 0 6px">{e}</p><p style="margin-top:0"><strong dir="ltr" style="color:#e1e3e6">{n}</strong> — {d}</p>' for n, e, d in t['proj'])
    foot = ''.join(f'<a href="{u}" target="_blank" rel="{S}">{n}</a>' for n, u in t['foot'])
    return f'''<!DOCTYPE html><html lang="{t["lang"]}"{t["dir"]}><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t["title"]}</title><meta name="claude:search" content="Electronic press kit for psytrance producer and DJ Xerox in English and Hebrew: biography, stats, latest and top Beatport releases, signature tracks, label and booking, with a PDF download. Dark near-black layout with gold accents and big bold headlines. Also called an EPK or artist press page."><meta name="description" content="{t["desc"]}"><meta name="theme-color" content="{os.environ.get('THEME','#080a0c')}"><meta property="og:type" content="website"><meta property="og:title" content="{t["title"]}"><meta property="og:description" content="{t["desc"]}"><meta property="og:image" content="{OGB}assets/og-1200x630.jpg"><meta property="og:image:secure_url" content="{OGB}assets/og-1200x630.jpg"><meta property="og:image:type" content="image/jpeg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:url" content="{OGU}"><meta property="og:site_name" content="Xerox – Official Website"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{OGB}assets/og-1200x630.jpg"><link rel="stylesheet" href="{P}style.css"><style>html{{-webkit-text-size-adjust:100%}}{LEGAL_CSS}footer .legal-links{{flex-basis:100%;display:flex;flex-wrap:wrap;gap:8px 22px;font-size:13px;border-top:1px solid #16302f;padding-top:18px}}footer .legal-links a{{color:#bfccc8;text-decoration:underline;text-underline-offset:3px;padding:6px 0}}footer .legal-links a[aria-current=page]{{color:#f2b630}}html[dir=rtl] .stats strong{{display:block;direction:ltr;text-align:right}}html[dir=rtl] .stats small{{direction:rtl}}@media(max-width:700px){{header .brand span{{display:none}}.brand-logo{{height:18px}}header{{gap:10px;padding:14px 16px}}nav .nav-book{{padding:15px 0}}.language-switch a{{padding:8px}}.menu{{padding:9px 12px}}.listen-links{{gap:22px}}.listen-links a,.text-link{{padding-block:10px}}footer .social{{gap:6px 22px}}footer .social a{{padding:8px 0}}.section-title>a,.two-columns a{{padding-block:12px}}.button{{padding:16px 20px}}h1 .logo{{width:100%}}.mix-image span{{padding:12px}}.portrait img{{top:-28%}}}}.tabbar{{display:none}}@media(max-width:700px){{header .menu,header nav{{display:none!important}}.tabbar{{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));position:fixed;left:0;right:0;bottom:0;z-index:30;background:rgba(4,9,10,.97);border-top:1px solid #1c3a3b;padding-bottom:env(safe-area-inset-bottom);backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px)}}.tabbar a{{padding:15px 1px;text-align:center;font-size:11px;line-height:1.2;color:#f6eedb;border-top:2px solid transparent}}.tabbar a[aria-current=page]{{color:#f2b630;border-top-color:#f2b630}}.tabbar .tab-epk{{color:#f2b630;font-weight:700}}body{{padding-bottom:calc(58px + env(safe-area-inset-bottom))}}}}nav a[aria-current=page]{{text-decoration:underline;text-underline-offset:7px;text-decoration-thickness:1px}}main{{min-height:60vh}}.listen-links{{display:flex;flex-wrap:wrap;gap:18px}}h1 .logo{{display:block;width:min(100%,520px);height:auto}}.brand-logo{{display:block;height:22px;width:auto}}footer .brand-logo{{height:20px}}.yt-feature{{margin-top:70px}}.yt-wrap{{position:relative;aspect-ratio:16/9;border-radius:18px;overflow:hidden;background:#071416;box-shadow:0 18px 40px rgba(0,0,0,.5)}}.yt-wrap iframe,.yt-wrap .embed-ph{{position:absolute;inset:0;width:100%;height:100%;border:0;border-radius:0}}.sc-embed iframe{{display:block;width:100%;height:300px;border:0;border-radius:18px;background:#071416;box-shadow:0 18px 40px rgba(0,0,0,.5)}}.sc-credit{{margin-top:10px;font-size:12px;color:#9fb5b2;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}.sc-credit a{{color:#9fb5b2}}.sc-credit a:hover{{color:#f2b630}}.sc-wrap{{position:relative;aspect-ratio:1.65;border-radius:18px;overflow:hidden;background:#071416;box-shadow:0 18px 40px rgba(0,0,0,.5)}}.sc-wrap iframe{{position:absolute;inset:0;width:100%;height:100%;border:0}}.sc-wrap .yt-play img{{object-position:top}}.yt-wrap iframe{{position:absolute;inset:0;width:100%;height:100%;border:0}}.yt-play{{position:absolute;inset:0;width:100%;height:100%;padding:0;border:0;background:#000;cursor:pointer;color:#f6eedb}}.yt-play img{{width:100%;height:100%;object-fit:cover;opacity:.72;transition:opacity .4s,transform .6s}}.yt-play:hover img,.yt-play:focus-visible img{{opacity:.9;transform:scale(1.03)}}.yt-icon{{position:absolute;left:50%;top:50%;width:84px;height:84px;margin:-42px 0 0 -42px;border-radius:50%;background:#f2b630;box-shadow:0 0 0 10px rgba(242,182,48,.22),0 12px 30px rgba(0,0,0,.5);transition:transform .3s}}.yt-icon:after{{content:'';position:absolute;left:34px;top:26px;border-style:solid;border-width:16px 0 16px 26px;border-color:transparent transparent transparent #111}}.yt-play:hover .yt-icon{{transform:scale(1.08)}}.yt-label{{position:absolute;left:0;right:0;bottom:22px;text-align:center;font:700 14px Arial,sans-serif;letter-spacing:.5px;text-shadow:0 2px 8px #000}}@media(max-width:700px){{.yt-feature{{margin-top:50px}}}}</style><link rel="alternate" hreflang="en" href="{P}index.html"><link rel="alternate" hreflang="he" href="{P}he/index.html"></head><body> <a class="skip" href="#about">{t["skip"]}</a><header><a class="brand" href="#home">{t["brand"]}<span>{t["brandsub"]}</span></a><button class="menu" aria-expanded="false" aria-controls="navigation">{t["menu"]}</button><nav id="navigation" aria-label="{t["navlabel"]}"><a href="#about">{nav[0]}</a><a href="#music">{nav[1]}</a><a href="#mixes">{nav[2]}</a><a href="#label">{nav[3]}</a><a class="nav-book" href="#booking">{nav[4]}</a><a class="nav-pdf" href="{pdf}" download="{t["pdf"]}" type="application/pdf" aria-label="{t["pdfaria"]}">{nav[5]}</a></nav><div class="language-switch" role="group" aria-label="{t["langlabel"]}"><a href="{P}index.html" lang="en" hreflang="en" aria-label="English"{en_cur}>EN</a><span class="ls-sep" aria-hidden="true">/</span><a href="{P}he/index.html" lang="he" hreflang="he" aria-label="עברית"{he_cur}>עב</a></div></header> <main><section id="home" class="hero wrap"><div class="hero-copy"><p class="eyebrow gold">{t["eyebrow"]}</p><h1>{t["h1"]}</h1><p class="genre">{t["genre"]}</p><p class="intro">{t["intro"]}</p><div class="actions"><a class="button" href="#music">{t["b1"]}</a><a class="button outline" href="#booking">{t["b2"]}</a><a class="button pdf-action" href="{pdf}" download="{t["pdf"]}" type="application/pdf" aria-label="{t["pdfaria"]}">{t["b3"]}</a></div></div><div class="portrait"><img src="{P}assets/slice-1-640.webp" srcset="{P}assets/slice-1-640.webp 640w, {P}assets/slice-1-1200.webp 1200w" sizes="(max-width:700px) 95vw, (max-width:1000px) 75vw, 900px" alt="{t["portraitalt"]}" fetchpriority="high" width="640" height="906" loading="eager" decoding="async"></div><div class="hero-caption">{t["caption"]}</div></section> <div class="stats wrap">{stats}</div> <section id="about" class="section wrap"><p class="eyebrow"><b>01</b> — {t["s1"]}</p><div class="about-grid"><div><h2>{t["h2a"]}</h2><p class="large">{t["large"]}</p></div><div class="prose">{prose}</div></div><div class="live-photo"><img src="{P}assets/slice-2-640.webp" srcset="{P}assets/slice-2-640.webp 640w, {P}assets/slice-2-1280.webp 1280w" sizes="(max-width:700px) 100vw, (max-width:1000px) 95vw, 1200px" alt="{t["livealt"]}" loading="lazy" width="640" height="906" decoding="async"></div><div class="collaborators"><span class="eyebrow">{t["collab"]}</span><p>Infected Mushroom / Freeman / Illumination / Volcano</p></div></section> <section id="music" class="section wrap"><p class="eyebrow"><b>02</b> — {t["s2"]}</p><div class="section-title"><h2>{t["h2b"]}</h2><a href="{BPA}" target="_blank" rel="{S}">{t["full"]}</a></div><p class="seo-intro">{t["seo"]}</p><p class="eyebrow gold">{t["lab1"]}</p><div class="releases featured">{L}</div><p class="eyebrow catalogue-label">{t["lab2"]}</p><div class="releases featured">{Tp}</div><p class="stream-note">{t["note"]}</p></section> <div class="labels"><div class="wrap"><p class="eyebrow">{t["relon"]}</p><p>TIP <i>/</i> IBOGA <i>/</i> BLACK HOLE <i>/</i> ARMADA <i>/</i> SPIN TWIST <i>/</i> SACRED TECHNOLOGY <i>/</i> <span>HOMMEGA</span></p></div></div> <section id="mixes" class="section wrap"><p class="eyebrow"><b>03</b> — {t["s3"]}</p><h2>{t["h2c"]}</h2><div class="mix-feature"><div class="sc-embed"><iframe width="100%" height="300" scrolling="no" frameborder="no" allow="autoplay; encrypted-media" title="Xerox &amp; Freeman — Retro Live Set on SoundCloud" src="https://w.soundcloud.com/player/?url=https%3A//api.soundcloud.com/tracks/soundcloud%253Atracks%253A1365915916&amp;color=%23ff5500&amp;auto_play=false&amp;hide_related=false&amp;show_comments=true&amp;show_user=true&amp;show_reposts=false&amp;show_teaser=true&amp;visual=true"></iframe><div class="sc-credit" dir="ltr"><a href="https://soundcloud.com/xeroxmusicofficial" title="Xerox" target="_blank" rel="{S}">Xerox</a> · <a href="{SET}" title="Xerox &amp; Freeman - Retro Live Set" target="_blank" rel="{S}">Xerox &amp; Freeman - Retro Live Set</a></div></div><div><p class="eyebrow gold">{t["mixeye"]}</p><h3>{t["mixh3"]}</h3><p>{t["mixp"]}</p><a class="button" href="{SET}" target="_blank" rel="{S}">{t["mixbtn"]}</a></div></div><div class="mix-feature yt-feature"><div class="yt-wrap"><button type="button" class="yt-play" data-yt="fSq5k_Y2_To" data-title="Xerox — Live Mix (2020) on YouTube" aria-label="{t["ytplay"]}"><img src="{P}assets/og-1200x630.jpg" alt="" width="1200" height="630" loading="lazy" decoding="async"><span class="yt-icon" aria-hidden="true"></span><span class="yt-label">{t["ytplay"]}</span></button></div><div><p class="eyebrow gold">{t["yteye"]}</p><h3>XEROX<br>LIVE MIX (2020)</h3><p>{t["ytp"]}</p><a class="button" href="https://www.youtube.com/watch?v=fSq5k_Y2_To" target="_blank" rel="{S}">{t["ytbtn"]}</a></div></div><div class="mix-row"><div><p class="eyebrow">{t["roweye"]}</p><h3>{t["rowh3"]}</h3></div><a href="https://open.spotify.com/album/0k4ZMW1xjjyUGKzCtyvfpo" target="_blank" rel="{S}">{t["rowa"]}</a></div></section> <section id="label" class="section wrap"><p class="eyebrow"><b>04</b> — {t["s4"]}</p><div class="two-columns"><article><p class="eyebrow gold">{t["p1eye"]}</p><h2>{t["p1h"]}</h2>{projs}<a href="{HR}" target="_blank" rel="{S}">{t["p1a"]}</a></article><article><p class="eyebrow gold">{t["p2eye"]}</p><h2>HOMMEGA.</h2><p>{t["p2p"]}</p><p class="eyebrow">{t["sig"]}</p><p>Science Is God · Gravity Waves · 3D · Night Shift · Inspace</p><a href="{HOM}" target="_blank" rel="{S}">{t["p2a"]}</a></article></div></section> <section class="section wrap press"><p class="eyebrow"><b>05</b> — {t["s5"]}</p><div class="two-columns"><div><p class="eyebrow gold">{t["supeye"]}</p><p class="names">INFECTED MUSHROOM · FREEMAN · ILLUMINATION · VOLCANO · SPECTRA SONICS · TSUYOSHI SUZUKI · DETUNE · ZODIAC · VIRTUART</p></div><div><p class="eyebrow gold">Psymedia</p><blockquote>{t["quote"]}</blockquote><p>{t["qp"]}</p><a href="{PRESS}" target="_blank" rel="{S}">{t["qa"]}</a></div></div></section> <section id="booking" class="booking"><div class="wrap"><p class="eyebrow"><b>06</b> — {t["s6"]}</p><h2>{t["h2d"]}</h2><p class="large">{t["bookp"]}</p><div class="booking-contacts"><a href="mailto:moshekeinan@gmail.com"><span class="eyebrow">{t["bk1eye"]}</span><strong>moshekeinan@gmail.com ↗</strong></a><div><span class="eyebrow">{t["bk2eye"]}</span><a href="{HOM}" target="_blank" rel="{S}"><strong>HOMmega Productions ↗</strong></a><p><a href="{BPA}" target="_blank" rel="{S}">{t["bk2b"]}</a></p></div></div></div></section></main> <footer class="wrap"><a class="brand" href="#home">{t["brand"]}</a><div class="social">{foot}</div><p>© 2026 Xerox / HOMmega Productions<br><span dir="ltr" style="display:inline-block;margin-top:8px">Developed by <a href="mailto:rafi.osmo@gmail.com" style="border-bottom:1px solid currentColor">OSMO Software</a></span></p><a href="#home">{t["top"]}</a></footer><script src="{P}script.js" defer></script>{DL_HELPER}</body></html>
'''

import os
from bs4 import BeautifulSoup
OUT=os.environ.get('OUT','.')
BASE=os.environ.get('BASEURL','')
# full single page (used only for the PDF), written next to index and removed after the PDF is made
open(OUT+'/full-en.html','w').write(page('en','')); open(OUT+'/full-he.html','w').write(page('he',''))
PAGES=[('',['home','stats'],None),('about/',['about','press'],('About','אודות')),('releases/',['releases','labels'],('Releases','ריליסים')),('listen/',['mixes'],('Listen','האזנה')),('label/',['label'],('Label','לייבל')),('booking/',['booking'],('Booking','הזמנת הופעות')),('accessibility/',[],('Accessibility statement','הצהרת נגישות')),('privacy/',[],('Privacy & cookies','פרטיות ועוגיות')),('terms/',[],('Terms of use','תנאי שימוש'))]
NAVMAP={'#about':'about/','#music':'releases/','#mixes':'listen/','#label':'label/','#booking':'booking/','#home':''}
def ident(el):
    if el.name=='section' and el.get('id'): return el['id']
    c=el.get('class') or []
    if 'stats' in c: return 'stats'
    if 'labels' in c: return 'labels'
    if 'press' in c: return 'press'
    return None
for k in ['en','he']:
    L='' if k=='en' else 'he/'
    for sub,keep,names in PAGES:
        depth=(1 if k=='he' else 0)+(1 if sub else 0)
        R='../'*depth
        soup=BeautifulSoup(page(k,R),'html.parser')
        main=soup.find('main')
        for el in list(main.find_all(recursive=False)):
            if el.name=='style': continue
            if ident(el) not in keep: el.decompose()
        for a in soup.select('nav#navigation a[href="#music"]'): a.decompose()
        for a in soup.find_all('a',href=True):
            h=a['href']
            if h in NAVMAP and not a.find_parent('footer') or (h=='#home' and 'brand' in (a.get('class') or [])):
                a['href']=R+L+NAVMAP[h] if NAVMAP[h] or R+L else './'
                if a['href']=='' : a['href']='./'
                if NAVMAP[h]==sub and a.find_parent('nav'): a['aria-current']='page'
        for a in soup.select('footer a[href="#home"]'): a['href']='#'
        TABS={'en':[('about/','About'),('releases/','Releases'),('listen/','Listen'),('label/','Label'),('booking/','Booking')],'he':[('about/','אודות'),('releases/','ריליסים'),('listen/','האזנה'),('label/','לייבל'),('booking/','הופעות')]}[k]
        tb=soup.new_tag('nav'); tb['class']='tabbar'; tb['aria-label']='Mobile navigation' if k=='en' else 'ניווט'
        for href,lab in TABS:
            a=soup.new_tag('a',href=R+L+href); a.string=lab
            if href==sub: a['aria-current']='page'
            tb.append(a)
        import legal
        if sub in ('accessibility/','privacy/','terms/'):
            fn={'accessibility/':legal.accessibility,'privacy/':legal.privacy,'terms/':legal.terms}[sub]
            main.append(BeautifulSoup(fn(k),'html.parser'))
        ft=soup.find('footer')
        LL=[('privacy/','Privacy & cookies','פרטיות ועוגיות'),('accessibility/','Accessibility','הצהרת נגישות'),('terms/','Terms of use','תנאי שימוש')]
        ld_html='<nav class="legal-links" aria-label="'+('Legal' if k=='en' else 'מידע משפטי')+'">'+''.join(f'<a href="{R}{L}{p}"{" aria-current=\"page\"" if p==sub else ""}>{a if k=="en" else b}</a>' for p,a,b in LL)+'<a href="#" data-cookie-settings>'+('Cookie settings' if k=='en' else 'הגדרות עוגיות')+'</a></nav>'
        ft.append(BeautifulSoup(ld_html,'html.parser'))
        sr=soup.new_tag('meta'); sr['name']='site-root'; sr['content']='/'; soup.find('head').append(sr)
        fxl=soup.new_tag('link',rel='stylesheet',href=R+'assets/fx.css'); soup.find('head').append(fxl)
        for js in ['fx.js','consent.js','a11y.js']:
            t=soup.new_tag('script',src=R+'assets/'+js,defer=''); soup.find('head').append(t)
        hn=soup.find('nav',id='navigation'); ra=soup.new_tag('a',href=R+L+'releases/'); ra.string='Releases' if k=='en' else 'ריליסים'
        if sub=='releases/': ra['aria-current']='page'
        hn.find('a').insert_after(ra)
        pdfa=soup.find('a',class_='nav-pdf')
        e=soup.new_tag('a',href=pdfa['href'],download=pdfa['download']); e['class']='tab-epk'; e['type']='application/pdf'; e.string='EPK ↓'
        tb.append(e)
        soup.find('header').insert_after(tb)
        if sub=='releases/':
            from release_pages import RELEASES
            cards=''.join(f'<article class="release"><a class="art" href="{R}releases/{x["slug"]}/" aria-label="{x["title"]}"><img src="{R}assets/releases/{x["slug"]}.jpg" alt="{x["title"]} cover artwork" loading="lazy" width="600" height="600"><span class="play">↗</span></a><p class="eyebrow">{x["date"][:4]} · {x["label"]}</p><h3 dir="ltr">{x["title"]}</h3><p dir="ltr">{x["artist"]}</p><a class="text-link" href="{R}releases/{x["slug"]}/">{"Listen & share ↗" if k=="en" else "להאזנה ושיתוף ↗"}</a></article>' for x in RELEASES)
            head = '<p class="eyebrow"><b>02</b> — Releases</p><div class="section-title"><h2>RELEASES.</h2></div><p class="seo-intro">One page per release — choose your music service, preview it and share it.</p>' if k=='en' else '<p class="eyebrow"><b>02</b> — ריליסים</p><div class="section-title"><h2>ריליסים.</h2></div><p class="seo-intro">דף לכל ריליס — בחרו שירות מוזיקה, האזינו ושתפו.</p>'
            sec=BeautifulSoup(f'<section id="releases" class="section wrap">{head}<div class="releases featured">{cards}</div></section>','html.parser')
            sec.find('section').append(BeautifulSoup(f'<p class="stream-note">{T[k]["note"]}</p>','html.parser'))
            main.append(sec)
            lb=main.find('div',class_='labels')
            if lb: main.append(lb.extract())
        sk=soup.find('a',class_='skip'); sk['href']='#main'; main['id']='main'
        ls=soup.find('div',class_='language-switch').find_all('a')
        ls[0]['href']=(R+sub) or './'; ls[1]['href']=R+'he/'+sub
        if names:
            tt=soup.find('title'); tt.string=names[0 if k=='en' else 1]+' | '+('Xerox – Official Website' if k=='en' else 'Xerox – האתר הרשמי')
        for m in soup.find_all('meta',property='og:url'):
            m['content']=BASE+'/'+L+sub
        for l in soup.find_all('link',rel='alternate'):
            l['href']=R+('he/' if l.get('hreflang')=='he' else '')+sub
        DESC={'':None,
          'about/':("Biography of Xerox (Moshe Keinan): psytrance pioneer since 1996, co-founder and Head of A&R at HOMmega Productions, 500+ releases and 6M+ streams.","הביוגרפיה של Xerox (משה קינן): חלוץ הפסייטראנס מאז 1996, מייסד שותף וראש A&R ב־HOMmega, יותר מ־500 ריליסים ו־6 מיליון השמעות."),
          'releases/':("Xerox releases: Fire, Seven Gates, Inspace, Gravity Waves, 3D and Night Shift. Listen on Beatport, Spotify, Apple Music and YouTube.","הריליסים של Xerox: Fire, Seven Gates, Inspace, Gravity Waves, 3D ו־Night Shift. להאזנה ב־Beatport, Spotify, Apple Music ויוטיוב."),
          'music/':("Xerox music: top releases and Beatport top tracks. Full-on and progressive psytrance on HOMmega, Shamanic Tales and more.","המוזיקה של Xerox: ריליסים מובילים והטראקים המובילים ב־Beatport. פול־און ופרוגרסיב פסייטראנס ב־HOMmega, Shamanic Tales ועוד."),
          'listen/':("Listen to Xerox: the Xerox & Freeman Retro Live Set on SoundCloud and Gravity Waves (Infected Mushroom 2017 Remix) on Spotify.","האזינו ל־Xerox: סט הלייב Xerox & Freeman Retro Live Set ב־SoundCloud ו־Gravity Waves ברמיקס של Infected Mushroom ב־Spotify."),
          'label/':("Xerox projects Vertical Mode, Xerox & Illumination and Xerox & Freeman, and HOMmega Productions, the psytrance label he co-founded.","הפרויקטים של Xerox: Vertical Mode, Xerox & Illumination ו־Xerox & Freeman, ו־HOMmega Productions — הלייבל שהקים."),
          'accessibility/':("Accessibility statement for xeroxmusic.com — built to Israeli Standard SI 5568 / WCAG 2.0 level AA, with an accessibility menu and contact details.","הצהרת הנגישות של xeroxmusic.com — לפי ת\"י 5568 / WCAG 2.0 ברמה AA, עם תפריט נגישות ופרטי קשר."),
          'privacy/':("Privacy and cookie policy for xeroxmusic.com: what we collect, cookies, your rights and how to contact us.","מדיניות הפרטיות והעוגיות של xeroxmusic.com: איזה מידע נאסף, עוגיות, הזכויות שלכם ויצירת קשר."),
          'terms/':("Terms of use for xeroxmusic.com, the official Xerox press kit.","תנאי השימוש באתר xeroxmusic.com, ערכת העיתונות הרשמית של Xerox."),
          'booking/':("Book Xerox for festivals and club shows. Booking contact: moshekeinan@gmail.com.","להזמנת הופעות של Xerox בפסטיבלים ובמועדונים: moshekeinan@gmail.com.")}[sub]
        head=soup.find('head'); url=BASE+'/'+L+sub
        if DESC:
            d=DESC[0 if k=='en' else 1]
            for sel in [('meta',{'name':'description'}),('meta',{'property':'og:description'})]:
                m=soup.find(*sel); m['content']=d
            soup.find('meta',property='og:title')['content']=soup.find('title').string
        for l in soup.find_all('link',rel='alternate'): l.decompose()
        def addlink(**kw):
            t=soup.new_tag('link',**kw); head.append(t)
        addlink(rel='canonical',href=url)
        addlink(rel='alternate',hreflang='en',href=BASE+'/'+sub); addlink(rel='alternate',hreflang='he',href=BASE+'/he/'+sub); addlink(rel='alternate',hreflang='x-default',href=BASE+'/'+sub)
        addlink(rel='icon',href=R+'favicon-32.png',type='image/png',sizes='32x32'); addlink(rel='apple-touch-icon',href=R+'apple-touch-icon.png')
        rb=soup.new_tag('meta'); rb['name']='robots'; rb['content']='index, follow, max-image-preview:large'; head.append(rb)
        ld={"@context":"https://schema.org","@graph":[
          {"@type":"WebSite","@id":BASE+"/#website","url":BASE+"/","name":"Xerox – Official Website","inLanguage":["en","he"]},
          {"@type":"MusicGroup","@id":BASE+"/#artist","name":"Xerox","alternateName":["Moshe Keinan","Xerox Music"],"url":BASE+"/","image":BASE+"/assets/og-1200x630.jpg","logo":BASE+"/assets/xerox-logo.png",
           "genre":["Psytrance","Full-on","Progressive Psytrance","Goa Trance"],"foundingDate":"1996","foundingLocation":{"@type":"Place","name":"Israel"},
           "description":"Xerox (Moshe Keinan) is a psytrance pioneer, producer and DJ, co-founder and Head of A&R at HOMmega Productions.",
           "member":{"@type":"Person","name":"Moshe Keinan"},"email":"moshekeinan@gmail.com",
           "sameAs":["https://open.spotify.com/artist/1Ug0v7nUCFHnGOpWUfOBjr","https://www.beatport.com/artist/xerox/6337","https://soundcloud.com/xeroxmusicofficial"]},
          {"@type":"WebPage","@id":url+"#webpage","url":url,"name":soup.find('title').string,"inLanguage":k,"isPartOf":{"@id":BASE+"/#website"},"about":{"@id":BASE+"/#artist"}}]}
        if sub:
            ld["@graph"].append({"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Xerox","item":BASE+"/"+L},{"@type":"ListItem","position":2,"name":names[0 if k=='en' else 1],"item":url}]})
        sc=soup.new_tag('script',type='application/ld+json'); sc.string=json.dumps(ld,ensure_ascii=False); head.append(sc)
        tj=soup.new_tag('script',src=R+'assets/tracking.js',defer=''); head.append(tj)
        os.makedirs(f'{OUT}/{L}{sub}',exist_ok=True)
        open(f'{OUT}/{L}{sub}index.html','w').write(str(soup).replace('↗','↗\ufe0e'))
print('ok')
