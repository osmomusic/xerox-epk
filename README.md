# Xerox — Electronic Press Kit (EPK) 2026

Live site: https://osmomusic.github.io/xerox-epk/ (English) · https://osmomusic.github.io/xerox-epk/he/ (Hebrew)

Psy edition (poster colors): https://osmomusic.github.io/xerox-epk/v2/ · https://osmomusic.github.io/xerox-epk/v2/he/

Built on the Rafael Osmo EPK module (same `style.css` and `script.js`).

- `index.html` — English EPK
- `he/index.html` — Hebrew EPK
- `style.css`, `script.js` — layout and menu / language switch
- `assets/` — portrait, artwork and release covers
- `Xerox-EPK-2026.pdf`, `Xerox-EPK-2026-HE.pdf` — downloadable press kits
- `build.py` — generates both HTML pages from one content file (`python3 build.py`)

Booking: moshekeinan@gmail.com

`v2/` — Psy edition: same text and layout, colors matched to the 2026 poster (`OUT=v2 THEME='#04090a' python3 build.py`).
