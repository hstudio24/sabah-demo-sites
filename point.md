# point.md

## Decisions
- One repo for all demos, `sites/<slug>/index.html`, published by GitHub Pages
- Changes go through a pull request; the QA check runs on each one
- Demos stay noindex with a DEMO banner until the owner approves
- The two demos (stay-cafe, tampat-do-aman) are SAMPLES of the concept, not the product. The product is the reusable setup that builds future demos (cafe, homestay, salon, tour...)
- Concept = same Core + skeleton for every site; THEME comes from each business's vibe (no fixed palette); Modules are switched on per business. Full rules: `docs/concept.md`
- WhatsApp number stays blank in CONFIG until the owner agrees (the two existing demos still have numbers: known gap, not retrofitted)

## Discussed: plugin benefits and risks
- Start with frontend-design, ui-ux-pro-max (for the per-business design step) and playwright
- Later or only if needed: commit-commands, code-review, chrome-devtools-mcp, security-guidance, superpowers, Small Business

## Done so far
- Wrote guide "Sabah demo web business workflow": https://claude.ai/artifact/BZRBNDamyatqV5LHbvXraQ
- Fixed the cafe: dead buttons, hero arrow, header wrapping, BM typo; added noindex and DEMO banner
- Audited both demos against the concept (findings: different skeletons, business facts typed outside CONFIG, loose hex colours, real WhatsApp numbers, sample reviews in homestay, a photo reused)
- 2026-12-17: built the reusable kit
  - `docs/concept.md` (Core, Modules, skeleton, safety, wording)
  - `templates/base.html` (Core + order-bag + enquiry-form, neutral placeholder theme, EN/BM/中文)
  - `briefs/_template.md`, `_template-cafe.md`, `_template-homestay.md`
  - `scripts/qa.py` extended: `--strict`, `--static`, `--photos`; checks CONFIG, hard-coded WhatsApp, loose hex, inline handlers, alt text, duplicate photos, language key parity
  - `.claude/skills/new-demo` rewritten (brief -> modules -> theme plan -> build from base -> strict QA)
  - CLAUDE.md layout section points to the new files
- Tested base.html logic in the in-app browser (bag, totals, validation, 3 languages, form, WhatsApp placeholder toast): works. Static QA passes with `--strict`.

- Playwright package installed. Its own Chromium download failed, so use the installed Chrome: in PowerShell `$env:CHROME_PATH="C:\Program Files\Google\Chrome\Application\chrome.exe"` then `python scripts/qa.py`
- Full QA run (320/360/390/1280 px, buttons, language key parity): templates/base.html PASS with `--strict`; both demos PASS (warnings only, as audited)

- 2026-12-17 FIRST TEST DEMO: `sites/kopi-kabut/index.html` (fictional misty-highland cafe in Tenom, brief `briefs/kopi-kabut.md`, all facts sample). Built from base.html with theme slate #2F4858 + ember #B5541F on mist #EEF1F2, Young Serif + Figtree. Strict QA + photo check PASS; customer flow (bag, summary, cake 2-day rule) tested in EN/BM/中文; screenshots reviewed at 320/390/1280
- Fixed in base.html AND kopi-kabut after screenshot review: phone header (中文 wrapped, Order Bag button wrapped, name cut off) -> bag icon on phones, no-wrap language buttons, KK badge hidden under 360px
- Lessons from the test: (1) free-photo slots are the weak point: only 2 of 13 known-good photos fit the cafe, so 6 of 7 menu cards show the name-only fallback block (hero = misty forest cabin, mood only, not the cafe; latte card has a coffee photo). Need owner photos or a vetted photo list per type. (2) base needed the header fix above. (3) frontend-design/ui-ux-pro-max not installed: this is the no-plugin baseline to judge

- 2026-12-17 FEATURES ADDED to templates/base.html and kopi-kabut (rebuilt from the template): item options (`MODS`: sugar, ice only for iced, add-ons, extras on nasi lemak; prices update live; same item with different options = separate bag lines), pickup time (ASAP or chosen time today, checked against opening time, last order and prep minutes, tested with a fake clock in EN/BM/中文), last-order times in hours, pre-order notice rule promoted from the cafe into the base (`PREORDER_MIN_DAYS`), bag thumbnail fix (no duplicate item name when there is no photo). Strict QA + photo check PASS on base and kopi-kabut
- Rebuild recipe was a scratch script (not in repo): base.html + theme + copy + menu. For a new business `/new-demo` does this by hand

- 2026-12-17 MORE FEATURES (base.html + kopi-kabut, rebuilt): Best Seller tags (`TAGS`, `tags` on items; sample), generated sample QR (decorative, not scannable, labelled Sample QR), header that hides on scroll down and returns on scroll up, options popup (bottom sheet on phone, centred card on desktop) for Hot/Iced + sugar/ice/add-ons + quantity, "From RM x" price on cards. Strict QA + photo check PASS; popup, tags, QR, header, 3 languages tested in a real browser

- 2026-12-17 TABLE QR + OWNER PITCH (base.html + kopi-kabut rebuilt): `?table=5` opens dine-in mode (Table bar, Dine-in default, no pickup time, table number in the WhatsApp order; only 1-4 letters/digits accepted); hidden owner view with `?owner` or `#owner-demo` (savings estimate from app commission, sample numbers, 3 languages) with a Table 5 sign preview and a try-it link. Strict QA PASS, behaviour tested in a real browser, phone/desktop screenshots reviewed. Real scannable table QR codes are made later with any QR generator pointing at `<site>/?table=N`

- 2026-12-17 GIT: created PRIVATE repo https://github.com/hstudio24/sabah-demo-sites (starter `main` with a README). Kit pushed on branch `kit-setup` and opened as a pull request; merging it to main publishes `sites/` via GitHub Pages (needs Pages enabled, source = GitHub Actions; Pages on a private repo needs a paid GitHub plan). `.claude/settings.local.json` is git-ignored. Before going live the WhatsApp numbers in the two older demos were replaced with the placeholder +60 00-000 0000 (wa.me/60000000000, not reachable). The real numbers are NOT in the repo: put each real number back in that site's CONFIG only after the owner agrees. A GitHub Pages site is public even from a private repo

- 2026-12-17 LIVE: PR #1 squash-merged to main, Pages created with source GitHub Actions (private repo, plan allows it), deploy succeeded. Live: https://hstudio24.github.io/sabah-demo-sites/kopi-kabut/ , /stay-cafe/ , /tampat-do-aman/ (all 3 return 200, noindex, DEMO banner, no real phone numbers). Work from now on: new branch -> pull request -> merge (never push to main)

## NOT verified yet
- Visual look of base.html (only crash/overflow checked, no screenshot review)
- `--photos` check not run (base.html has no photos)
- Modules availability / gallery / nearby / owner-pitch exist only in `sites/tampat-do-aman` (not yet rewritten into the skeleton)
- PNG "Save Summary" and Share are not in base.html
- Not built yet: PNG save summary and Share button. Skipped by the owner: Our-story section. Real photos will come from the owner's business

## Next steps
- [ ] Owner reviews kopi-kabut look; decide if the theme/design quality is enough or add frontend-design / ui-ux-pro-max and rebuild to compare
- [ ] Build a vetted photo list (verified loading + subject checked) per business type, or plan to use owner photos
- [ ] Turn availability + gallery + nearby + owner-pitch into reusable blocks in the skeleton (add to base or `templates/modules/`)
- [ ] Add a salon/tour brief template when the first such business appears
- [ ] Install plugins: frontend-design, ui-ux-pro-max, playwright
- [ ] Optional: retrofit stay-cafe and tampat-do-aman to the skeleton; remove sample reviews/4.9 rating from the homestay; translate its English-only warnings
- [ ] Publish to GitHub (branch + pull request), Pages source = GitHub Actions
- [ ] @claude on GitHub (claude setup-token, CLAUDE_CODE_OAUTH_TOKEN)

## Files being modified
- docs/concept.md, templates/base.html, briefs/_template*.md, scripts/qa.py, .claude/skills/new-demo/SKILL.md, CLAUDE.md, point.md (all new or updated 2026-12-17)
- sites/kopi-kabut (new), briefs/kopi-kabut.md (new), templates/base.html (header fix); stay-cafe and tampat-do-aman untouched

## To continue in another chat
Say: "Read CLAUDE.md, docs/concept.md and point.md and continue from Next steps."
