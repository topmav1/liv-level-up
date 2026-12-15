import re, shutil, sys, pathlib
P = pathlib.Path("/mnt/project-files")
S = pathlib.Path(sys.argv[1]); 
if S.exists(): shutil.rmtree(S)
S.mkdir(parents=True)
BACK = '''<nav style="background:#1d2b4f;padding:8px 14px"><a id="trail-home" href="../index.html" style="display:inline-flex;align-items:center;gap:6px;padding:6px 2px;color:#fff;font:700 15px/1.2 Nunito,system-ui,sans-serif;text-decoration:none"><svg width="16" height="16" viewBox="0 0 24 24" aria-hidden="true"><path d="M19 12H6M11 6l-6 6 6 6" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>Back to my Learning Trail</a></nav>
'''
def lesson(src, dest, extra=()):
    d = S/dest; d.mkdir()
    html = (P/src).read_text()
    html = re.sub(r"(<body[^>]*>)", lambda m: m.group(1) + "\n" + BACK, html, count=1)
    (d/"index.html").write_text(html)
    for e in extra:
        shutil.copytree(P/e, d/pathlib.Path(e).name)
lesson("vocab-unit/word-detective.html", "word-detective")
lesson("history-quest/explorers-quest.html", "explorers-quest", ["history-quest/videos"])
hub = (P/"lesson-hub/index.html").read_text()
hub = hub.replace('"https://claude.ai/artifact/2CZudAR4Wm2KHFmoYEzu19"', '"word-detective/index.html"')
hub = hub.replace('"https://claude.ai/artifact/5WJN3sKKmgh84E2imGed7A"', '"explorers-quest/index.html"')
hub = hub.replace('href="${esc(l.url)}" target="_blank" rel="noopener"', 'href="${esc(l.url)}"')
assert hub.count("index.html") >= 2
(S/"index.html").write_text(hub)
(S/".nojekyll").write_text("")
print(sorted(str(p.relative_to(S)) for p in S.rglob("*")))
