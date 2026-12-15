import re, shutil, sys, pathlib
P = pathlib.Path("/mnt/project-files")
S = pathlib.Path(sys.argv[1])
for d in ("word-detective", "explorers-quest", "energy-quest"):
    if (S/d).exists(): shutil.rmtree(S/d)
S.mkdir(parents=True, exist_ok=True)
BACK = '''<nav style="background:#1d2b4f;padding:8px 14px"><a id="trail-home" href="../index.html" style="display:inline-flex;align-items:center;gap:6px;padding:6px 2px;color:#fff;font:700 15px/1.2 Nunito,system-ui,sans-serif;text-decoration:none"><svg width="16" height="16" viewBox="0 0 24 24" aria-hidden="true"><path d="M19 12H6M11 6l-6 6 6 6" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>Back to Liv Level Up</a></nav>
'''
def lesson(src, dest, extra=()):
    d = S/dest; d.mkdir()
    html = (P/src).read_text()
    if "<body" not in html:  # lesson saved as a fragment: wrap it into a full page
        html = ('<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'
                + html.replace('<div class="wrap">', '</head>\n<body>\n<div class="wrap">', 1) + '\n</body>\n</html>\n')
    html = re.sub(r"(<body[^>]*>)", lambda m: m.group(1) + "\n" + BACK, html, count=1)
    (d/"index.html").write_text(html)
    for e in extra:
        shutil.copytree(P/e, d/pathlib.Path(e).name)
lesson("vocab-unit/word-detective.html", "word-detective")
lesson("history-quest/explorers-quest.html", "explorers-quest", ["history-quest/videos"])
lesson("ecosystems/energy-quest.html", "energy-quest")
# The hub (index.html) is edited directly in this repo; only create it if missing.
if not (S/"index.html").exists():
    hub = (P/"lesson-hub/index.html").read_text()
    hub = hub.replace('"https://claude.ai/artifact/2CZudAR4Wm2KHFmoYEzu19"', '"word-detective/index.html"')
    hub = hub.replace('"https://claude.ai/artifact/5WJN3sKKmgh84E2imGed7A"', '"explorers-quest/index.html"')
    hub = hub.replace('href="${esc(l.url)}" target="_blank" rel="noopener"', 'href="${esc(l.url)}"')
    (S/"index.html").write_text(hub)
(S/".nojekyll").write_text("")
print("rebuilt lessons in", S)
