#!/usr/bin/env python3
"""QA for demo sites.

Usage:
  python3 scripts/qa.py [sites/x/index.html ...]    crashes, layout, and house-format checks
  --strict   house-format problems (WARN) become FAIL. Use for NEW demos built from templates/base.html.
  --static   only the text checks (no browser needed)
  --photos   also check that every photo URL really loads (needs internet)
Setup once for the browser checks: pip install playwright && python3 -m playwright install chromium
"""
import os, pathlib, re, sys, urllib.request

JS_OVERFLOW = """() => [...document.querySelectorAll('header button, header a, main button, main a')].filter(e => {
  const r = e.getBoundingClientRect();
  if (!r.width || r.right <= document.documentElement.clientWidth + 1) return false;
  for (let p = e.parentElement; p && p !== document.body; p = p.parentElement)
    if (['auto','scroll','hidden'].includes(getComputedStyle(p).overflowX)) return false;
  return true;
}).map(e => e.id || e.textContent.trim().slice(0, 30))"""

# Keys of every language in I18N (if the page has one): language -> sorted key list
JS_I18N = """() => {
  if (typeof I18N === 'undefined') return null;
  const o = {}; for (const k of Object.keys(I18N)) o[k] = Object.keys(I18N[k]); return o;
}"""

# Findings in two groups. FAIL always fails. FORMAT findings fail only with --strict.
def static_checks(src):
    fail, fmt, warn = [], [], []
    ids = set(re.findall(r"""\bid\s*=\s*["']([\w-]+)["']""", src))
    used = set(re.findall(r"""getElementById\(["']([\w-]+)["']\)""", src))
    if used - ids: warn.append(f"script looks for missing ids: {sorted(used - ids)}")

    # demo safety
    if "noindex" not in src: warn.append("no noindex tag (fine only if the owner approved publishing)")
    if not re.search(r"DEMO\s*ONLY", src, re.I): warn.append("no visible DEMO ONLY banner (fine only if the owner approved publishing)")
    if re.search(r"Google rating|Sample reviews", src): warn.append("sample reviews or rating present: remove before showing the business")
    m = re.search(r"BANK_ACCOUNT\s*:\s*[\"']([^\"']*)[\"']", src)
    if m and not m.group(1).upper().startswith("DEMO"): fail.append(f"BANK_ACCOUNT looks real ({m.group(1)[:6]}...): use DEMO-0000-0000")
    if re.search(r"\b(alert|confirm|prompt)\s*\(", src): fmt.append("alert/confirm/prompt used: use a toast")

    # house format
    if not re.search(r"\bconst\s+CONFIG\s*=", src): fmt.append("no CONFIG block")
    cfg_num = re.search(r"WHATSAPP_NUMBER\s*:\s*[\"'](\d+)[\"']", src)
    if cfg_num: fmt.append("a WhatsApp number is filled in CONFIG: leave blank until the owner agrees")
    hard = re.findall(r"wa\.me/\d{6,}", src)
    if hard: fmt.append(f"WhatsApp number typed {len(hard)}x in the page: read it from CONFIG only")
    n_onclick = len(re.findall(r"\son(click|change|input|submit)\s*=", src))
    if n_onclick: fmt.append(f"{n_onclick} inline on... handlers: use addEventListener")
    no_cfg = re.sub(r"tailwind\.config\s*=\s*\{.*?\}\s*;?\s*</script>", "</script>", src, flags=re.S)
    hexes = set(re.findall(r"#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}\b(?![\w-])", re.sub(r"&#\d+;|href=\"#[^\"]*\"", "", no_cfg)))
    if hexes: fmt.append(f"{len(hexes)} loose hex colours outside the tailwind.config tokens, e.g. {sorted(hexes)[:3]}")
    if re.search(r"<img(?![^>]*\balt=)[^>]*>", src): fmt.append("an <img> has no alt text")
    # photos: duplicates (one photo used for two slots)
    urls = re.findall(r"https://images\.(?:unsplash|pexels)\.com/[^\s\"'?)]+", src)
    dup = sorted({u for u in urls if urls.count(u) > 1})
    if dup: fmt.append(f"the same photo is used more than once: {[d[-28:] for d in dup][:3]}")
    return fail, fmt, warn, urls

def photo_check(urls):
    bad = []
    for u in sorted(set(urls)):
        try:
            req = urllib.request.Request(u + "?w=200&q=40", method="HEAD", headers={"User-Agent": "demo-qa"})
            urllib.request.urlopen(req, timeout=15).close()
        except Exception as e:
            bad.append(f"photo does not load: ...{u[-30:]} ({type(e).__name__})")
    return bad

def browser_check(browser, path):
    fail, warn = [], []
    for width in (320, 360, 390, 1280):
        page = browser.new_page(viewport={"width": width, "height": 800})
        errors, missing = [], set()
        page.on("pageerror", lambda e: errors.append(str(e)[:160]))
        page.on("requestfailed", lambda r: missing.add(r.url[:80]))
        page.add_init_script("window.open = () => null; navigator.share = undefined;")
        page.goto(path.resolve().as_uri(), wait_until="load")
        page.wait_for_timeout(1200)
        over = page.evaluate(JS_OVERFLOW)
        if over: fail.append(f"{width}px: off screen: {over[:4]}")
        if width == 390:
            keys = page.evaluate(JS_I18N)
            if keys:
                ref = set(keys.get("en", next(iter(keys.values()))))
                for lg, ks in keys.items():
                    gap = sorted(ref - set(ks))
                    if gap: warn.append(f"language '{lg}' is missing {len(gap)} keys, e.g. {gap[:3]}")
        # press every visible button once to surface crashes
        page.evaluate("""() => document.querySelectorAll('button').forEach(b => { if (b.offsetParent && !b.disabled) b.click(); })""")
        page.wait_for_timeout(500)
        fail += [f"{width}px: script error: {e}" for e in dict.fromkeys(errors)]
        if any("tailwindcss" in u for u in missing): fail.append("Tailwind did not load; layout not tested")
        elif missing: warn.append(f"did not load: {sorted(missing)[:3]}")
        page.close()
    return fail, warn

def main():
    args = sys.argv[1:]
    strict, static_only, photos = "--strict" in args, "--static" in args, "--photos" in args
    files = [pathlib.Path(a) for a in args if not a.startswith("--")] or sorted(pathlib.Path("sites").glob("*/index.html"))
    files = [f for f in files if f.name != "index.html" or f.parent.name != "sites"]  # skip the sites/ landing page
    if not files: sys.exit("no sites found")

    browser = pw = None
    if not static_only:
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            sys.exit("Playwright is not installed. Run: pip install playwright && python3 -m playwright install chromium\n(or use --static for the text checks only)")
        pw = sync_playwright().start()
        browser = pw.chromium.launch(executable_path=os.environ.get("CHROME_PATH") or None)

    bad = False
    for f in files:
        fail, fmt, warn, urls = static_checks(f.read_text(encoding="utf-8"))
        if photos: fmt += photo_check(urls)
        if browser:
            bf, bw = browser_check(browser, f)
            fail += bf; warn += bw
        if strict: fail, fmt = fail + fmt, []
        fail = list(dict.fromkeys(fail))
        bad = bad or bool(fail)
        print(("FAIL " if fail else "PASS ") + str(f))
        for m in fail: print("  FAIL", m)
        for m in dict.fromkeys(fmt + warn): print("  WARN", m)
    if browser: browser.close(); pw.stop()
    sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main()
