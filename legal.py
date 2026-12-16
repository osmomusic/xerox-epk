"""Accessibility statement, privacy & cookie policy and terms of use for xeroxmusic.com (EN + HE)."""

UPDATED = ('16 December 2026', '16 בדצמבר 2026')
OWNER = ('Xerox (Moshe Keinan)', 'Xerox (משה קינן)')
EMAIL = 'moshekeinan@gmail.com'


def _p(items):
    return ''.join(f'<p>{x}</p>' for x in items)


def _ul(items):
    return '<ul class="legal-list">' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>'


def accessibility(k):
    i = 0 if k == 'en' else 1
    mail = f'<a href="mailto:{EMAIL}">{EMAIL}</a>'
    if k == 'en':
        body = [
            ('Our commitment', _p([
                'We want everyone, including people with disabilities, to be able to use xeroxmusic.com fully and independently. '
                'The site was built and adapted according to the Israeli Equal Rights for Persons with Disabilities (Service Accessibility Adjustments) Regulations, 2013, '
                'Israeli Standard SI 5568, which is based on the international WCAG 2.0 guidelines, at level AA.'])),
            ('What we have done', _ul([
                'Clear page structure with headings, landmarks and a “Skip to content” link.',
                'Full keyboard navigation with a visible focus indicator.',
                'Text alternatives (alt text) for images and artwork; decorative images are hidden from screen readers.',
                'Colour contrast that meets level AA; text can be enlarged up to 200% without loss of content.',
                'Responsive layout for phones, tablets and desktop, in English (left-to-right) and Hebrew (right-to-left), with the correct language set on every page.',
                'Respect for the “reduce motion” setting of your device.',
                'Embedded Spotify and YouTube players are labelled and load only after you choose to show them.',
                'An accessibility menu (the round blue button at the bottom of each page) to enlarge text, switch to high contrast or a light background, highlight links, use a readable font, stop animations and enlarge the cursor.',
            ])),
            ('Known limitations', _ul([
                'Embedded players (Spotify, YouTube, SoundCloud) and external sites we link to (Beatport, Apple Music and other stores) are operated by third parties, and their accessibility is not under our control.',
                'The downloadable PDF press kit is a visual copy of this website and may not be fully accessible. All of its content is available in accessible form on the website itself.',
            ])),
            ('How we checked', _p(['The site was checked with automated accessibility tools (Google Lighthouse) and reviewed with keyboard navigation in current versions of Chrome, Safari and Firefox on desktop and mobile.'])),
            ('Contact us about accessibility', _p([
                f'If you have difficulty using any part of the site, or want information in another format, please contact the site’s accessibility coordinator: {OWNER[0]}, email {mail}. '
                'Please describe the problem and the page where it happened. We will do our best to respond within 14 days.'])),
            ('Last updated', _p([f'This statement was last updated on {UPDATED[0]}.'])),
        ]
        title, eyebrow, lead = 'ACCESSIBILITY STATEMENT.', 'Accessibility', 'xeroxmusic.com is designed to be accessible to everyone.'
    else:
        body = [
            ('המחויבות שלנו', _p([
                'אנחנו רוצים שכל אחד ואחת, כולל אנשים עם מוגבלות, יוכלו להשתמש באתר xeroxmusic.com באופן מלא ועצמאי. '
                'האתר נבנה והותאם לפי תקנות שוויון זכויות לאנשים עם מוגבלות (התאמות נגישות לשירות), התשע"ג-2013, '
                'ולפי התקן הישראלי ת"י 5568, המבוסס על הנחיות WCAG 2.0 הבינלאומיות, ברמה AA.'])),
            ('מה עשינו', _ul([
                'מבנה עמודים ברור עם כותרות, אזורים מסומנים וקישור „דילוג לתוכן”.',
                'ניווט מלא במקלדת עם סימון פוקוס בולט.',
                'טקסט חלופי לתמונות ולעטיפות; תמונות קישוטיות מוסתרות מקוראי מסך.',
                'ניגודיות צבעים ברמה AA; ניתן להגדיל טקסט עד 200% בלי לאבד תוכן.',
                'תצוגה מותאמת לטלפון, לטאבלט ולמחשב, באנגלית (משמאל לימין) ובעברית (מימין לשמאל), עם הגדרת שפה נכונה בכל עמוד.',
                'כיבוד הגדרת „הפחתת תנועה” של המכשיר.',
                'נגני Spotify ויוטיוב המוטמעים מסומנים ונטענים רק אחרי שבוחרים להציג אותם.',
                'תפריט נגישות (הכפתור הכחול העגול בתחתית כל עמוד) להגדלת טקסט, ניגודיות גבוהה או רקע בהיר, הדגשת קישורים, גופן קריא, עצירת אנימציות והגדלת הסמן.',
            ])),
            ('מגבלות ידועות', _ul([
                'נגנים מוטמעים (Spotify, יוטיוב, SoundCloud) ואתרים חיצוניים שאליהם אנו מקשרים (Beatport, Apple Music וחנויות נוספות) מופעלים על ידי צדדים שלישיים, והנגישות שלהם אינה בשליטתנו.',
                'ערכת העיתונות להורדה (PDF) היא עותק חזותי של האתר ועשויה שלא להיות נגישה במלואה. כל התוכן שלה זמין בצורה נגישה באתר עצמו.',
            ])),
            ('איך בדקנו', _p(['האתר נבדק בכלים אוטומטיים לבדיקת נגישות (Google Lighthouse) ובניווט מקלדת בגרסאות עדכניות של Chrome, Safari ו־Firefox במחשב ובנייד.'])),
            ('פנייה בנושא נגישות', _p([
                f'אם נתקלתם בקושי בשימוש בחלק כלשהו של האתר, או שאתם צריכים מידע בפורמט אחר, אפשר לפנות לרכז הנגישות של האתר: {OWNER[1]}, בדוא"ל {mail}. '
                'נא לתאר את הבעיה ואת העמוד שבו נתקלתם בה. נשתדל להשיב תוך 14 ימים.'])),
            ('עדכון אחרון', _p([f'הצהרה זו עודכנה לאחרונה ב־{UPDATED[1]}.'])),
        ]
        title, eyebrow, lead = 'הצהרת נגישות.', 'נגישות', 'האתר xeroxmusic.com מותאם לשימוש של כולם.'
    return _page(eyebrow, title, lead, body)


def privacy(k):
    mail = f'<a href="mailto:{EMAIL}">{EMAIL}</a>'
    btn_en = '<a href="#" data-cookie-settings>Cookie settings</a>'
    btn_he = '<a href="#" data-cookie-settings>הגדרות עוגיות</a>'
    if k == 'en':
        rows = [('xerox-consent-v1', 'This site (stored in your browser)', 'Essential — remembers your cookie choice', '12 months'),
                ('xerox-a11y-v1', 'This site (stored in your browser)', 'Essential — remembers your accessibility settings', 'Until you reset them'),
                ('_ga, _ga_*', 'Google Analytics', 'Analytics — counts visits and pages viewed (only with consent)', 'Up to 2 years'),
                ('_gcl_au', 'Google Ads', 'Marketing — measures ad campaigns (only with consent)', '3 months'),
                ('_fbp', 'Meta (Facebook / Instagram)', 'Marketing — measures ad campaigns (only with consent)', '3 months'),
                ('Various', 'Spotify, YouTube', 'Media — set by the players on release pages (only with consent or when you press “Show player”)', 'Set by the provider'),
                ('Various', 'SoundCloud', 'Media — set by the SoundCloud player shown on the Listen page, which loads with that page', 'Set by the provider')]
        body = [
            ('Who we are', _p([f'This website is operated by {OWNER[0]}. For any privacy question or request, contact us at {mail}.'])),
            ('What information we collect', _ul([
                '<strong>No forms or accounts.</strong> The site has no sign-up, login or contact form.',
                '<strong>Emails you send us.</strong> If you write to the booking address, we receive your name, email address and the content of your message, and use them only to answer you and handle the booking.',
                '<strong>Technical data.</strong> The site is hosted on GitHub Pages. GitHub may log technical data such as your IP address for security and to deliver the site, under GitHub’s own privacy statement.',
                '<strong>Settings in your browser.</strong> Your cookie choice and accessibility settings are stored only in your browser and are not sent to us.',
                '<strong>Analytics and marketing — only with your consent.</strong> If you allow them, Google Analytics, Google Ads and the Meta Pixel collect information such as pages viewed, approximate location, device and browser, and clicks on store links, so we can understand traffic and measure promotion campaigns.',
                '<strong>Embedded players — only with your consent.</strong> Spotify and YouTube players are loaded only if you allow media cookies or press “Show player” / “Play”. The SoundCloud player on the Listen page loads together with that page. These providers may collect data under their own policies.',
            ])),
            ('Why we use it', _ul(['To run and secure the website.', 'To reply to booking and other enquiries.', 'With your consent: to measure visits and the results of marketing campaigns.'])),
            ('Sharing and transfers', _p(['We do not sell personal information. Data is processed by the service providers named above (GitHub, Google, Meta, Spotify), some of which are located outside Israel, including in the United States, under their own privacy and data-protection terms.'])),
            ('How long we keep it', _p(['Emails are kept as long as needed for the correspondence and the booking. Analytics data is kept according to the retention settings of those services (for Google Analytics, up to 14 months).'])),
            ('Cookies', f'<p>Essential storage is always on. Analytics, marketing and media cookies are used only after you agree in the cookie banner. You can change or withdraw your consent at any time: {btn_en}.</p>' +
             '<div class="legal-table" role="region" aria-label="Cookies" tabindex="0"><table><thead><tr><th scope="col">Name</th><th scope="col">Provider</th><th scope="col">Purpose</th><th scope="col">Duration</th></tr></thead><tbody>' +
             ''.join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td></tr>' for a, b, c, d in rows) + '</tbody></table></div>'),
            ('Your rights', _p([f'Under the Israeli Privacy Protection Law, 1981 (and, for visitors in the EU, the GDPR), you may ask to see the personal information we hold about you, and to correct or delete it. You can also withdraw consent to cookies at any time. To make a request, email {mail}. You may also contact the Israeli Privacy Protection Authority or, in the EU, your local data-protection authority.'])),
            ('Children', _p(['The site is not directed at children, and we do not knowingly collect information about children.'])),
            ('Changes to this policy', _p([f'We may update this policy from time to time. The latest version is always on this page. Last updated: {UPDATED[0]}.'])),
        ]
        return _page('Privacy & cookies', 'PRIVACY & COOKIES.', 'How xeroxmusic.com handles your information.', body)
    rows = [('xerox-consent-v1', 'האתר (נשמר בדפדפן שלך)', 'הכרחי — זוכר את בחירת העוגיות שלך', '12 חודשים'),
            ('xerox-a11y-v1', 'האתר (נשמר בדפדפן שלך)', 'הכרחי — זוכר את הגדרות הנגישות שלך', 'עד שתאפסו אותן'),
            ('_ga, _ga_*', 'Google Analytics', 'סטטיסטיקה — ספירת כניסות ועמודים (רק בהסכמה)', 'עד שנתיים'),
            ('_gcl_au', 'Google Ads', 'שיווק — מדידת קמפיינים (רק בהסכמה)', '3 חודשים'),
            ('_fbp', 'Meta (פייסבוק / אינסטגרם)', 'שיווק — מדידת קמפיינים (רק בהסכמה)', '3 חודשים'),
            ('שונות', 'Spotify, יוטיוב', 'מדיה — נשמרות על ידי הנגנים בדפי הריליסים (רק בהסכמה או בלחיצה על „הצגת הנגן”)', 'לפי הספק'),
            ('שונות', 'SoundCloud', 'מדיה — נשמרות על ידי נגן SoundCloud שבדף ההאזנה, שנטען יחד עם הדף', 'לפי הספק')]
    body = [
        ('מי אנחנו', _p([f'האתר מופעל על ידי {OWNER[1]}. לכל שאלה או בקשה בנושא פרטיות אפשר לפנות אלינו בכתובת {mail}.'])),
        ('איזה מידע נאסף', _ul([
            '<strong>אין טפסים או חשבונות.</strong> באתר אין הרשמה, התחברות או טופס יצירת קשר.',
            '<strong>מיילים שנשלחים אלינו.</strong> אם תכתבו לכתובת ההזמנות, נקבל את שמכם, כתובת הדוא"ל ותוכן ההודעה, ונשתמש בהם רק כדי לענות לכם ולטפל בהזמנה.',
            '<strong>מידע טכני.</strong> האתר מאוחסן ב־GitHub Pages. GitHub עשויה לתעד מידע טכני כמו כתובת IP לצורכי אבטחה והצגת האתר, לפי מדיניות הפרטיות שלה.',
            '<strong>הגדרות בדפדפן.</strong> בחירת העוגיות והגדרות הנגישות נשמרות רק בדפדפן שלכם ואינן נשלחות אלינו.',
            '<strong>סטטיסטיקה ושיווק — רק בהסכמתכם.</strong> אם תאשרו, Google Analytics, ‏Google Ads ו־Meta Pixel יאספו מידע כמו עמודים שנצפו, מיקום משוער, סוג מכשיר ודפדפן ולחיצות על קישורי חנויות, כדי שנבין את התנועה באתר ונמדוד קמפיינים.',
            '<strong>נגנים מוטמעים — רק בהסכמתכם.</strong> נגני Spotify ויוטיוב נטענים רק אם אישרתם עוגיות מדיה או לחצתם על „הצגת הנגן” / „נגנו”. נגן SoundCloud שבדף ההאזנה נטען יחד עם הדף. ספקים אלה עשויים לאסוף מידע לפי המדיניות שלהם.',
        ])),
        ('למה אנחנו משתמשים במידע', _ul(['כדי להפעיל ולאבטח את האתר.', 'כדי לענות לפניות בנושא הופעות ופניות אחרות.', 'בהסכמתכם: כדי למדוד כניסות ותוצאות של קמפיינים שיווקיים.'])),
        ('שיתוף והעברה', _p(['איננו מוכרים מידע אישי. המידע מעובד על ידי נותני השירות שצוינו (GitHub, ‏Google, ‏Meta, ‏Spotify), שחלקם נמצאים מחוץ לישראל, כולל בארצות הברית, בהתאם לתנאי הפרטיות והגנת המידע שלהם.'])),
        ('כמה זמן נשמר המידע', _p(['מיילים נשמרים כל עוד הם נחוצים להתכתבות ולהזמנה. נתוני סטטיסטיקה נשמרים לפי הגדרות השמירה של השירותים (ב־Google Analytics עד 14 חודשים).'])),
        ('עוגיות', f'<p>אחסון הכרחי פעיל תמיד. עוגיות סטטיסטיקה, שיווק ומדיה פועלות רק אחרי שאישרתם בחלונית העוגיות. אפשר לשנות או לבטל את ההסכמה בכל עת: {btn_he}.</p>' +
         '<div class="legal-table" role="region" aria-label="עוגיות" tabindex="0"><table><thead><tr><th scope="col">שם</th><th scope="col">ספק</th><th scope="col">מטרה</th><th scope="col">משך</th></tr></thead><tbody>' +
         ''.join(f'<tr><td dir="ltr">{a}</td><td>{b}</td><td>{c}</td><td>{d}</td></tr>' for a, b, c, d in rows) + '</tbody></table></div>'),
        ('הזכויות שלכם', _p([f'לפי חוק הגנת הפרטיות, התשמ"א-1981 (ולגבי גולשים מהאיחוד האירופי — לפי ה־GDPR), אתם רשאים לבקש לעיין במידע האישי שלכם שבידינו, ולבקש לתקן או למחוק אותו. אפשר גם לבטל את ההסכמה לעוגיות בכל עת. לשליחת בקשה: {mail}. אפשר גם לפנות לרשות להגנת הפרטיות.'])),
        ('קטינים', _p(['האתר אינו מיועד לילדים, ואיננו אוספים ביודעין מידע על ילדים.'])),
        ('שינויים במדיניות', _p([f'אנו עשויים לעדכן מדיניות זו מעת לעת. הגרסה העדכנית תמיד מופיעה בעמוד זה. עדכון אחרון: {UPDATED[1]}.'])),
    ]
    return _page('פרטיות ועוגיות', 'פרטיות ועוגיות.', 'איך האתר xeroxmusic.com מטפל במידע שלכם.', body)


def terms(k):
    mail = f'<a href="mailto:{EMAIL}">{EMAIL}</a>'
    if k == 'en':
        body = [
            ('About this site', _p([f'xeroxmusic.com is the official electronic press kit of {OWNER[0]}. By using the site you agree to these terms.'])),
            ('Content and copyright', _p(['All music, artwork, photos, logos and texts on this site belong to Xerox, the record labels or their respective owners. You may share links to the site and use the press kit for press, booking and promotion of Xerox. Any other copying or commercial use requires written permission.'])),
            ('External links and services', _p(['The site links to and embeds third-party services (such as Beatport, Spotify, Apple Music, YouTube and SoundCloud). We are not responsible for their content, availability, prices or privacy practices.'])),
            ('No warranty', _p(['We make reasonable efforts to keep the information accurate and up to date, but it is provided “as is”, and details such as releases, dates and figures may change.'])),
            ('Law and contact', _p([f'These terms are governed by the laws of the State of Israel. Questions: {mail}. Last updated: {UPDATED[0]}.'])),
        ]
        return _page('Terms of use', 'TERMS OF USE.', 'The rules for using xeroxmusic.com.', body)
    body = [
        ('על האתר', _p([f'xeroxmusic.com הוא ערכת העיתונות הרשמית של {OWNER[1]}. השימוש באתר מהווה הסכמה לתנאים אלה.'])),
        ('תוכן וזכויות יוצרים', _p(['כל המוזיקה, העטיפות, התמונות, הלוגואים והטקסטים באתר שייכים ל־Xerox, לחברות התקליטים או לבעליהם. מותר לשתף קישורים לאתר ולהשתמש בערכת העיתונות לצורכי עיתונות, הזמנת הופעות וקידום של Xerox. כל העתקה או שימוש מסחרי אחר דורשים אישור בכתב.'])),
        ('קישורים ושירותים חיצוניים', _p(['האתר מקשר לשירותי צד שלישי ומטמיע אותם (כמו Beatport, ‏Spotify, ‏Apple Music, יוטיוב ו־SoundCloud). איננו אחראים לתוכן, לזמינות, למחירים או למדיניות הפרטיות שלהם.'])),
        ('אחריות', _p(['אנו עושים מאמץ סביר לשמור על מידע מדויק ועדכני, אך הוא מוצג „כמות שהוא”, ופרטים כמו ריליסים, תאריכים ונתונים עשויים להשתנות.'])),
        ('דין ויצירת קשר', _p([f'על תנאים אלה חלים דיני מדינת ישראל. שאלות: {mail}. עדכון אחרון: {UPDATED[1]}.'])),
    ]
    return _page('תנאי שימוש', 'תנאי שימוש.', 'הכללים לשימוש באתר xeroxmusic.com.', body)


LEGAL_CSS = ('.legal{max-width:820px}.legal h2{font-size:clamp(34px,5vw,60px)}.legal h3{font-size:24px;letter-spacing:-.5px;margin:44px 0 12px;line-height:1.2}'
             '.legal p,.legal li{font-size:17px;line-height:1.8;color:#cdd6d3}.legal a{color:#f2b630;text-decoration:underline;text-underline-offset:3px}'
             '.legal-list{padding-inline-start:22px;margin:0}.legal-list li{margin-bottom:10px}'
             '.legal-table{overflow-x:auto;margin-top:16px}.legal table{width:100%;border-collapse:collapse;font-size:15px;min-width:560px}'
             '.legal th,.legal td{text-align:start;padding:12px 10px;border-bottom:1px solid #1c3a3b;vertical-align:top;color:#dfe6e3}.legal th{color:#f2b630;font-weight:700}'
             '.legal .lead{font-size:21px;color:#f6eedb;margin:24px 0 8px}')


def _page(eyebrow, title, lead, body):
    secs = ''.join(f'<h3>{h}</h3>{c}' for h, c in body)
    return (f'<section class="section wrap legal" id="legal"><p class="eyebrow"><b>—</b> {eyebrow}</p><h2>{title}</h2>'
            f'<p class="lead">{lead}</p>{secs}</section>')
