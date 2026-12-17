---
name: qa-demo
description: Test a demo site for bugs, mobile layout and demo safety. Use after any change to a file in sites/, or when asked to check or find bugs.
---
1. Run `python3 scripts/qa.py sites/<slug>/index.html`.
2. The script only finds crashes and layout overflow. Also use the Playwright plugin (if installed) to complete the main flow as a customer: add item or pick dates, fill the form, reach the WhatsApp link, close every panel.
3. Check all three languages for untranslated text.
4. Fix each FAIL at its cause, rerun until it passes. List WARN items for the owner to decide.
