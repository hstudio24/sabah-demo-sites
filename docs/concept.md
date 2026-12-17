# Concept: how every demo is built

One idea: **same engine, different business.** Every site has the same Core and the same
skeleton. What changes per business is the theme, the content, and which Modules are switched on.

## 1. Theme comes from the business (never a fixed palette)
No colours or fonts are decided in advance. For each new business:
1. Read the brief's "Concept and vibe" (3-6 vibe words, what makes it different, colours to avoid, photo mood).
2. Pick a palette, two fonts and a photo mood that fit that business and Sabah, and that differ from every other site in `sites/`.
3. Show the plan (under 10 lines) and wait for approval.
4. Put the palette ONLY in the `tailwind.config` tokens (`bg, card, tint, border, text, muted, primary, primaryDark, accent, accentLight`). No loose hex colours anywhere else in the page.
Re-theming a site must mean editing that one token block.

## 2. Core (every site has all of these)
- `<meta name="robots" content="noindex, nofollow">` and the DEMO ONLY banner (until the owner approves)
- Sticky header: name, nav, language switcher (EN / BM / 中文), action button
- Hero: badge, headline, subtitle, two buttons, today's hours strip, hero photo
- Hours and location section (hours table highlights today), Google Maps link
- Footer: address, hours, contact, credit line, copyright
- Phones only: bottom nav
- One CONFIG block, one I18N table (`en`, `ms`, `zh`, identical keys), one data list per Module
- WhatsApp helper: every action ends in a prefilled `wa.me` message. No backend.
- Photos in `CONFIG.IMAGES`, lazy-loaded, with a fallback block (the item name on a tint colour). No illustrations or emoji as imagery.
- The header hides when scrolling down and returns when scrolling up (always visible near the top and for keyboard focus).
- Toasts, never `alert()`. Scroll reveal, but off under reduced motion. Visible keyboard focus. 4.5:1 text contrast.

## 3. Modules (switch on what the business needs)
| Module | Use for | Where to copy from |
|---|---|---|
| `order-bag` | cafe, bakery, restaurant, shop: pick items (open the page with `?table=5`, as a table QR would, for dine-in mode: a Table bar, a "Dine-in at Table 5" option and the table number in the WhatsApp order; cards show tags such as Best Seller and a "From" price), an options popup when an item has a choice (Hot/Iced, then `MODS`: sugar, ice, add-ons, any group per business; simple items add straight to the bag), bag, pickup time (ASAP or a time today, checked against hours and last order), checkout, order summary, WhatsApp | `templates/base.html` (working) |
| `enquiry-form` | table, pre-order, appointment, quote: a form that ends in WhatsApp; pre-orders enforce `PREORDER_MIN_DAYS` notice | `templates/base.html` (working) |
| `availability` | homestay, rental, tour: calendar, nights, rates, promo, deposit | `sites/tampat-do-aman` (reference only, copy the idea and rewrite to the CONFIG skeleton) |
| `gallery` | any: photo strip | `sites/tampat-do-aman` |
| `nearby` | homestay, tour: places and drive times | `sites/tampat-do-aman` |
| `owner-pitch` | any: hidden owner view (open the page with `?owner` or `#owner-demo`): savings estimate from app commission (orders, average order, commission %, share that could go direct; all sample numbers the owner replaces) plus a table-QR sign preview | `templates/base.html` (working); the homestay's version is a booking-fee variant |
| `reviews` | ONLY with real, owner-provided reviews. Never invent | none |

Typical picks: cafe = order-bag + enquiry-form. Homestay = availability + gallery + nearby + owner-pitch.
Salon or clinic = enquiry-form (service + date + time). Tour operator = availability + enquiry-form.
Bakery = order-bag + enquiry-form (pre-order). A new type = a new brief template plus a Module choice.

## 4. Standard skeleton (the rules `qa.py` checks)
- A `CONFIG` object holds: name, WhatsApp number and display, Instagram, bank (placeholder), hours (each group has `open`, `close`, `last` and `last24` = last order), `PREP_MINUTES`, `PREORDER_MIN_DAYS`, `IMAGES`, switches.
- Item options live in `MODS` (groups of `one` or `many` choices with an `add` price; `only:"iced"` hides a group for hot drinks). A menu item lists its groups in `mods`. Rename or replace groups per business (e.g. spice level, toppings, size).
- Nothing about the business is typed twice: name, number, hours, address always come from CONFIG via JS or `data-cfg`.
- Language codes are `en`, `ms`, `zh`. Every language has every key. Menu and room data use `title: {en, ms, zh}`.
- Use `addEventListener` and `data-*` attributes, not inline `onclick`.
- Brand colours are Tailwind tokens only.

## 5. Demo safety (until the owner approves)
- WhatsApp number stays blank (`""`) in CONFIG. The page then shows "sample number" and WhatsApp buttons show a toast. Fill it in only when the owner agrees.
- Bank: `DEMO-0000-0000` and the generated sample QR (decorative, not scannable, labelled "Sample QR"). Never a real QR until the owner gives theirs.
- Tags such as "Best Seller" are sample until the owner confirms real best sellers (the menu note says "Sample prices and tags for demo only").
- Prices, promo codes, rates and availability not given by the owner are marked "sample".
- No invented reviews, ratings, awards or certifications. Do not claim halal, vegan or organic.
- Photos are free-license placeholders. Never guess a photo URL: check each one loads, leave the slot empty with alt text if unsure, and do not reuse one photo for two slots.

## 6. Customer wording
Plain, friendly. Say "Order Bag", "send your order on WhatsApp", "we will confirm it with you".
Never "receipt", "e-receipt" or "transaction" (an order summary is not proof of payment).
Never developer words like "structured ticket" or "zero back-and-forth".
No slip upload (no backend): the customer sends the payment slip in the WhatsApp chat.
Natural, native-sounding Malay and Chinese, not word-for-word translation.

## 7. Done means
`python3 scripts/qa.py sites/<slug>/index.html` passes, all three languages checked, and the
reply lists what is still sample (prices, bank, QR, photos, WhatsApp, hours).
