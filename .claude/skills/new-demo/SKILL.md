---
name: new-demo
description: Build a new demo website for a Sabah business from a brief. Use when asked to make a new demo, landing page or site for a business.
---
Read `docs/concept.md` first. It is the format: same Core and skeleton for every site, theme and Modules chosen per business.

1. **Brief.** Read `briefs/<slug>.md`. If missing, copy the closest template (`_template-cafe.md`, `_template-homestay.md`, else `_template.md`) and ask the owner for the facts. Do not invent facts: ask, or mark "sample".
2. **Modules.** Choose from the table in `docs/concept.md` what this business needs (order-bag, enquiry-form, availability, gallery, nearby, owner-pitch). Say which and why, in one line.
3. **Theme.** Do not reuse a palette. From the brief's "Concept and vibe", design a palette (the 10 tokens), two fonts and a photo mood that fit this business and Sabah, and that differ from every other site in `sites/`. If the ui-ux-pro-max skill is installed, use it to get a design system for this business type. If the frontend-design skill is installed, use it for the visual direction.
4. **Plan.** Show it in under 10 lines: sections, Modules, palette (names and values), fonts, photo mood. Wait for approval.
5. **Build.** Copy `templates/base.html` to `sites/<slug>/index.html` and change only: the `tailwind.config` tokens and fonts, `CONFIG`, `I18N` copy (natural EN, BM, 中文), `CATS`/`MENU` with `MODS` (item options such as sugar, ice, add-ons: replace the groups to fit this business) or the data list of the chosen Module, `HOURS` (with last order `last` and `last24`), and sections the brief needs. For a Module the base does not contain (availability, gallery, nearby, owner-pitch), take the idea from `sites/tampat-do-aman`, rewrite it to the CONFIG/I18N/`addEventListener` skeleton, and keep it separate from the Core.
6. **Photos.** Free-license URLs only, in `CONFIG.IMAGES`. Never guess a photo ID. Do not reuse one photo for two slots. Leave a slot empty (fallback block plus alt text) if unsure. List empty slots in the final report.
7. **Check.** Run `python3 scripts/qa.py --strict --photos sites/<slug>/index.html` until it passes, then the qa-demo skill (full customer flow in all three languages).
8. **Report and record.** Say what passed and what is still sample (prices, bank, QR, photos, WhatsApp, hours). Update `point.md`.

Never leave the template's placeholder text ("Sample Business", "Sample headline") in a finished site.
