# Sabah demo websites (@_HSTUDIO24)

We build one-page demo websites to pitch to Sabah small businesses (cafes, homestays, etc.).
Owner is not a full-time developer: explain changes in plain, short language.

## Layout
- `sites/<slug>/index.html` : one demo per business, a single self-contained file
- `briefs/<slug>.md` : the facts we know about the business
- `docs/concept.md` : THE FORMAT. Read it before building or changing any site (Core + Modules, theme comes from the business)
- `templates/base.html` : starting file for every new demo
- `briefs/_template-*.md` : brief templates per business type
- `scripts/qa.py` : must pass before anything is committed (`--strict` for new demos)
- `point.md` : handoff log (decisions, next steps, files being modified)

## House format
- Single HTML file, Tailwind via CDN, vanilla JS, mobile first (check 320, 360, 390, 1280 px)
- One CONFIG block (name, WhatsApp, hours, bank, images); one data list for menu/rooms
- Three languages: EN, BM, 中文. Every visible string goes through the translation table
- Order or booking ends in a prefilled WhatsApp message; no backend
- Bottom nav on phones, sticky header, lazy-loaded images with a fallback

## Demo safety (required until the owner approves)
- `<meta name="robots" content="noindex, nofollow">` and a visible "DEMO ONLY" banner
- Placeholder bank account and QR; never a real one
- No invented reviews, ratings, awards or prices presented as real
- Facts come from the brief. If a fact is missing, ask or mark it "sample"

## Working rules
- Change only what was asked; do not rewrite a whole file for a small edit
- When a function or element id is removed or renamed, search for every use of it
- Run `python3 scripts/qa.py sites/<slug>/index.html` after every change
- Never push to `main` directly: branch, then pull request
- Never commit passwords, tokens or customer data (the repo may be public)
- Update `point.md` at the end of every task and before context gets long
