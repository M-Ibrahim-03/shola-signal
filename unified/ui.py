"""Compose the local workbenches with the shared Shola Signal navigation."""
from html import escape
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
VIEWS = {
    "overview": ("/", "Overview"),
    "surveys": ("/surveys", "Survey desk"),
    "listen": ("/listen", "Listening"),
    "wildlife": ("/wildlife", "Wildlife"),
    "discovery": ("/discovery", "Discovery"),
}
MARK = '<svg viewBox="0 0 44 44" width="36" height="36" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" aria-hidden="true"><path d="M4 20v5m6-10v15m6-21v26m6-21v17m6-24v30m6-22v14m6-10v6"/></svg>'


def shell(view: str) -> str:
    links = "".join(
        f'<a href="{path}"' + (' aria-current="page"' if name == view else '') + f'>{label}</a>'
        for name, (path, label) in VIEWS.items()
    )
    action = ('<button id="import" class="ss-import" type="button">Import survey</button>'
              if view == "surveys" else '<a class="ss-import" href="/surveys?import=1">Import survey</a>')
    return f'<header class="ss-header"><div class="ss-bar"><a class="ss-brand" href="/">{MARK}<span>Shola Signal</span></a><nav class="ss-nav" aria-label="Main navigation">{links}</nav>{action}</div></header>'


def page(view: str) -> str:
    if view not in VIEWS:
        raise ValueError("Unknown view")
    if view == "overview":
        return overview()
    if view == "surveys":
        html = (ROOT / "web/index.html").read_text(encoding="utf-8")
        html = html.replace("</head>", '<link rel="stylesheet" href="/unified/check.css"></head>')
        html = html.replace("</body>", '<script src="/unified/check.js" defer></script></body>')
        html = re.sub(r"<header>.*?</header>", shell(view) + '<div class="ss-survey-tabs"><nav id="nav" aria-label="Survey views"></nav></div>', html, count=1, flags=re.S)
    else:
        html = (ROOT / "sprint/visual/index.html").read_text(encoding="utf-8")
        html = html.replace('href="style.css"', 'href="/lab/style.css"').replace('href="discovery.css"', 'href="/lab/discovery.css"')
        html = html.replace('src="preview.js"', 'src="/lab/preview.js"').replace('src="discovery.js"', 'src="/lab/discovery.js"')
        tabs = '<div class="ss-internal-tabs" hidden><button id="listen-tab" role="tab" aria-selected="true" aria-controls="listening"></button><button id="evidence-tab" role="tab" aria-selected="false" aria-controls="evidence"></button><button id="discovery-tab" role="tab" aria-selected="false" aria-controls="discovery"></button></div>'
        html = re.sub(r'<header class="masthead">.*?</header>', shell(view) + tabs, html, count=1, flags=re.S)
    html = html.replace("</head>", '<link rel="stylesheet" href="/unified/shell.css"></head>')
    html = html.replace("<body>", f'<body class="ss-page" data-view="{escape(view)}">')
    return html.replace("</body>", '<script src="/unified/workbench.js" defer></script></body>')


def overview() -> str:
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Shola Signal · Field intelligence</title><link rel="stylesheet" href="/unified/shell.css"></head>
<body class="ss-page ss-overview" data-view="overview">{shell("overview")}
<main class="ss-main">
<section class="ss-hero"><div class="ss-hero-copy"><p class="ss-kicker">Western Ghats field intelligence</p><h1>Listen to the forest.</h1><p>Explore recordings, camera evidence and emerging signals from the field.</p>
<div class="ss-actions"><a class="ss-primary" href="/surveys?tour=1">Start field tour <span aria-hidden="true">↗</span></a><a class="ss-link" id="overview-open" href="/surveys">Open survey</a></div></div><div class="ss-hero-caption">Field archive <span id="active-survey">Loading survey…</span></div></section>
<section class="ss-metrics" id="overview-metrics" aria-label="Survey metrics" aria-live="polite"></section>
<p class="ss-example-label">FieldPack examples &nbsp; · &nbsp; <a href="/surveys?check=1&amp;survey=fieldpack-v4&amp;event=bbfe86fc82ae43c1-0" style="color:inherit">Cross-check field evidence ↗</a></p>
<div class="ss-evidence-grid"><section class="ss-panel" id="overview-listening"><h2>Listening station</h2><div class="ss-panel-body">Loading recordings…</div><a href="/listen">Open listening</a></section>
<section class="ss-panel" id="overview-wildlife"><h2>Wildlife evidence</h2><div class="ss-panel-body">Loading field evidence…</div><a href="/wildlife">Inspect wildlife</a></section>
<section class="ss-panel" id="overview-discovery"><h2>Discovery leads</h2><div class="ss-panel-body">Loading registry…</div><a href="/discovery">Open discovery</a></section></div>
<p id="model-status" role="status"></p></main><script src="/unified/overview.js" defer></script><script src="/unified/models.js" defer></script></body></html>'''
