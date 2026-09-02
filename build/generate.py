"""Erzeugt die Portfolio-Site aus den README-Dateien der Projektrepositories.

Die README-Datei eines Projekts bleibt die inhaltliche Quelle der Wahrheit.
Dieses Skript liest sie, uebernimmt die referenzierten Ergebnisgrafiken und
schreibt daraus die Projektseiten sowie die Einstiegsseite. Es erzeugt keine
Kennzahlen und formuliert keine Inhalte neu.

Aufruf aus dem Projektwurzelverzeichnis:  python build/generate.py
"""

import html
import io
import json
import os
import re
import shutil
import sys

import markdown

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BUILD = os.path.join(ROOT, "build")
CONFIG = os.path.join(BUILD, "projects.json")

MD_EXTENSIONS = ["tables", "fenced_code", "sane_lists", "attr_list"]


def read_config():
    with io.open(CONFIG, encoding="utf-8") as fh:
        return json.load(fh)


def head(title, description, depth, theme_script=True):
    """Gemeinsamer Dokumentkopf. depth = Anzahl der Ebenen unter der Wurzel."""
    up = "../" * depth
    parts = [
        "<!doctype html>",
        '<html lang="de" data-theme="light">',
        "<head>",
        '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        "<title>%s</title>" % html.escape(title),
        '<meta name="description" content="%s">' % html.escape(description),
        '<link rel="icon" href="%sassets/favicon/favicon.svg" type="image/svg+xml">' % up,
        '<link rel="apple-touch-icon" href="%sassets/favicon/apple-touch-icon.svg">' % up,
        '<link rel="manifest" href="%sassets/favicon/site.webmanifest">' % up,
        '<link rel="preconnect" href="https://fonts.googleapis.com">',
        '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>',
        '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?'
        'family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;600&display=swap">',
        '<link rel="stylesheet" href="%sassets/tokens/tokens.css">' % up,
        '<link rel="stylesheet" href="%sassets/site.css">' % up,
    ]
    if theme_script:
        # Vor dem ersten Rendern, damit kein Themenwechsel sichtbar aufblitzt.
        parts.append(
            "<script>(function(){try{var t=localStorage.getItem('mdds-theme');"
            "if(!t){t=matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light';}"
            "document.documentElement.setAttribute('data-theme',t);}catch(e){}})();</script>"
        )
    parts.append("</head>")
    parts.append("<body>")
    parts.append('<a class="skip-link" href="#inhalt">Zum Inhalt springen</a>')
    return "\n".join(parts)


def header(depth, active):
    up = "../" * depth
    def nav(href, label, key):
        cur = ' aria-current="page"' if key == active else ""
        return '<a href="%s"%s>%s</a>' % (href, cur, label)
    return """<header class="site-header">
  <div class="shell site-header__inner">
    <a class="site-header__logo" href="{up}index.html" aria-label="Startseite des Portfolios">
      <img class="logo-light" src="{up}assets/logos/md-ds-logo.svg" alt="MD Decision Systems">
      <img class="logo-dark" src="{up}assets/logos/md-ds-logo-dark.svg" alt="MD Decision Systems">
    </a>
    <nav class="site-nav" aria-label="Hauptnavigation">
      <span class="site-nav__links">{links}</span>
      <button class="theme-toggle" type="button" data-theme-toggle aria-pressed="false">
        <span data-theme-label>Dunkel</span>
      </button>
    </nav>
  </div>
</header>""".format(up=up, links=" ".join([
        nav(up + "index.html#projekte", "Projekte", "projekte"),
        nav(up + "index.html#kontakt", "Kontakt", "kontakt"),
    ]))


def footer(depth):
    up = "../" * depth
    return """<footer class="site-footer">
  <div class="shell site-footer__inner">
    <p>Matthias Diekmann — Data Science Portfolio</p>
    <p>
      <a href="https://github.com/{owner}">GitHub</a> ·
      <a href="{up}index.html#kontakt">Kontakt</a>
    </p>
  </div>
</footer>
<script src="{up}assets/site.js"></script>
</body>
</html>""".format(up=up, owner=OWNER)


IMG_RE = re.compile(r'!\[([^\]]*)\]\(([^)]+)\)')
# Verweise, die kein Bild sind: negatives Lookbehind auf das Ausrufezeichen.
LINK_RE = re.compile(r'(?<!!)\[([^\]]+)\]\(([^)]+)\)')


def github_slug(value, separator="-"):
    """Ueberschriften-Anker wie auf GitHub: Kleinschreibung, Umlaute bleiben.

    Die Standardfunktion von Python-Markdown entfernt Umlaute. Die READMEs
    verweisen aber auf Anker in GitHub-Schreibweise, etwa
    #veroeffentlichungshinweis mit Umlaut. Ohne diese Funktion laufen solche
    seiteninternen Verweise ins Leere.
    """
    value = re.sub(r"<[^>]+>", "", value).strip().lower()
    value = re.sub(r"[^\w\s-]", "", value, flags=re.UNICODE)
    return re.sub(r"[\s]+", separator, value)


def rewrite_repo_links(md_text, owner, repo):
    """Repository-relative Verweise auf GitHub umschreiben.

    Auf der Site existieren die Notebooks, Ergebnisdateien und PDFs nicht.
    Sie bleiben im Repository und werden von dort verlinkt.
    """
    base = "https://github.com/%s/%s" % (owner, repo)
    rewritten = [0]

    def repl(m):
        text, target = m.group(1), m.group(2).strip()
        if target.startswith(("http://", "https://", "mailto:", "#", "../assets/")):
            return m.group(0)
        kind = "tree" if target.endswith("/") else "blob"
        rewritten[0] += 1
        return "[%s](%s/%s/main/%s)" % (text, base, kind, target.rstrip("/"))

    return LINK_RE.sub(repl, md_text), rewritten[0]


def strip_badge_and_title(md_text):
    """Entfernt die Badge-Zeile und die H1-Ueberschrift.

    Der Seitentitel wird eigenstaendig gesetzt; der Badge zeigt auf GitHub und
    gehoert nicht in die Projektseite.
    """
    lines = md_text.split("\n")
    out = []
    for ln in lines:
        if "actions/workflows/tests.yml/badge.svg" in ln:
            continue
        if ln.startswith("# ") and not out:
            continue
        out.append(ln)
    return "\n".join(out).strip()


def copy_images(md_text, source_dir, slug):
    """Kopiert projektrelative Bilder und schreibt die Pfade um."""
    target_dir = os.path.join(ROOT, "assets", "projekte", slug)
    copied = []

    def repl(m):
        alt, src = m.group(1), m.group(2).strip()
        if src.startswith(("http://", "https://", "data:")):
            return m.group(0)
        abs_src = os.path.normpath(os.path.join(source_dir, src))
        if not os.path.isfile(abs_src):
            print("   WARNUNG: Bild fehlt und wird uebersprungen: %s" % src)
            return ""
        os.makedirs(target_dir, exist_ok=True)
        name = os.path.basename(abs_src)
        shutil.copy2(abs_src, os.path.join(target_dir, name))
        copied.append(name)
        return "![%s](../assets/projekte/%s/%s)" % (alt, slug, name)

    return IMG_RE.sub(repl, md_text), copied


def wrap_tables(html_text):
    """Breite Tabellen bekommen einen eigenen Scrollbereich."""
    return re.sub(r"<table>", '<div class="table-scroll"><table>', html_text) \
             .replace("</table>", "</table></div>")


def project_page(p, body_html):
    repo_url = "https://github.com/%s/%s" % (OWNER, p["repo"])
    return "\n".join([
        head("%s — Portfolio Matthias Diekmann" % p["title"], p["summary"], 1),
        header(1, "projekte"),
        '<main id="inhalt">',
        '<div class="shell page-head">',
        '<p class="breadcrumb"><a href="../index.html">Portfolio</a> / %s</p>' % html.escape(p["kicker"]),
        "<h1>%s</h1>" % html.escape(p["title"]),
        '<div class="page-head__meta">',
        '<span><strong>%s</strong> &middot; %s</span>' % (
            html.escape(p["metric_value"]), html.escape(p["metric_label"])),
        '<span><a href="%s">Repository auf GitHub</a></span>' % repo_url,
        "</div>",
        "</div>",
        '<div class="shell readme">',
        '<p class="note">Dieser Text wird unveraendert aus der README-Datei des '
        'Repositories erzeugt. Sie bleibt die Quelle der Wahrheit; '
        '<a href="%s">der vollstaendige Projektstand liegt auf GitHub</a>.</p>' % repo_url,
        body_html,
        "</div>",
        "</main>",
        footer(1),
    ])


def card(p):
    repo_url = "https://github.com/%s/%s" % (OWNER, p["repo"])
    chips = "".join('<li class="chip">%s</li>' % html.escape(c) for c in p["chips"])
    return """<li class="project-card">
  <p class="project-card__kicker">{kicker}</p>
  <h3 class="project-card__title"><a href="projekte/{slug}.html">{title}</a></h3>
  <p class="metric">
    <span class="metric__value">{value}</span>
    <span class="metric__label">{label}</span>
  </p>
  <p class="project-card__desc">{summary}</p>
  <ul class="chips">{chips}</ul>
  <p class="project-card__links">
    <a href="projekte/{slug}.html">Projektseite</a>
    <a href="{repo}">Repository</a>
  </p>
</li>""".format(kicker=html.escape(p["kicker"]), slug=p["slug"],
                title=html.escape(p["title"]), value=html.escape(p["metric_value"]),
                label=html.escape(p["metric_label"]), summary=html.escape(p["summary"]),
                chips=chips, repo=repo_url)


def index_page(projects):
    return "\n".join([
        head(CONFIG_DATA["site_title"],
             "Fuenf abgeschlossene Data-Science-Projekte von Matthias Diekmann: "
             "Machine Learning, NLP, Computer Vision, explorative Datenanalyse und Segmentierung.",
             0),
        header(0, ""),
        '<main id="inhalt">',
        '<section class="hero">',
        '<div class="shell">',
        '<p class="hero__claim">Data &middot; AI &middot; Automation</p>',
        "<h1>Data Science, nachvollziehbar belegt</h1>",
        '<p class="hero__lead">Ich bin Matthias Diekmann. Hier liegen fuenf abgeschlossene '
        'Projekte aus meiner Data-Science-Ausbildung — jedes mit dokumentierter Methodik, '
        'gepruefter Datenherkunft, offen benannten Grenzen und automatisch getesteten '
        'Repositorien.</p>',
        '<p class="hero__actions">'
        '<a class="button button--primary" href="#projekte">Projekte ansehen</a>'
        '<a class="button button--ghost" href="https://github.com/%s">GitHub-Profil</a>'
        "</p>" % OWNER,
        "</div>",
        "</section>",
        '<section class="section shell" id="projekte">',
        '<div class="section__head">',
        "<h2>Projekte</h2>",
        "<p>Jedes Projekt ist ein eigenstaendiges, oeffentliches Repository mit Notebook, "
        "aggregierten Ergebnissen und einem automatisierten Repository-Vertrag. Die Kennzahl "
        "auf der Kachel stammt aus dem jeweils dokumentierten Lauf.</p>",
        "</div>",
        '<ul class="project-grid">',
        "\n".join(card(p) for p in projects),
        "</ul>",
        "</section>",
        '<section class="section shell" id="kontakt">',
        '<div class="section__head">',
        "<h2>Arbeitsweise und Kontakt</h2>",
        "<p>Die Projekte entstanden im Rahmen einer Data-Science-Fortbildung. Sie zeigen "
        "bewusst auch, wo ein Ansatz an Grenzen stoesst: Jedes README benennt Annahmen, "
        "methodische Schwaechen und die naechsten sinnvollen Schritte.</p>",
        "</div>",
        '<p class="note">Rohdaten sind in keinem Repository enthalten. Herkunft, Lizenzlage '
        "und Pruefsummen der verwendeten Datensaetze sind je Projekt dokumentiert.</p>",
        '<p style="margin-top:var(--space-6)"><a class="button button--primary" '
        'href="https://github.com/%s">Alle Repositories auf GitHub</a></p>' % OWNER,
        "</section>",
        "</main>",
        footer(0),
    ])


def main():
    global OWNER, CONFIG_DATA
    CONFIG_DATA = read_config()
    OWNER = CONFIG_DATA["owner"]
    projects = CONFIG_DATA["projects"]

    os.makedirs(os.path.join(ROOT, "projekte"), exist_ok=True)
    missing = []

    for p in projects:
        source_dir = os.path.normpath(os.path.join(ROOT, p["source"]))
        readme = os.path.join(source_dir, "README.md")
        if not os.path.isfile(readme):
            missing.append(p["slug"])
            print("FEHLER: README nicht gefunden: %s" % readme)
            continue
        print("== %s" % p["slug"])
        md_text = io.open(readme, encoding="utf-8").read()
        md_text = strip_badge_and_title(md_text)
        md_text, images = copy_images(md_text, source_dir, p["slug"])
        md_text, links = rewrite_repo_links(md_text, OWNER, p["repo"])
        body = markdown.markdown(
            md_text,
            extensions=MD_EXTENSIONS + ["toc"],
            extension_configs={"toc": {"slugify": github_slug}},
        )
        body = wrap_tables(body)
        out = os.path.join(ROOT, "projekte", p["slug"] + ".html")
        io.open(out, "w", encoding="utf-8", newline="\n").write(project_page(p, body))
        print("   Seite: projekte/%s.html  Bilder: %d  umgeschriebene Verweise: %d"
              % (p["slug"], len(images), links))

    io.open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8",
            newline="\n").write(index_page([p for p in projects if p["slug"] not in missing]))
    print("== index.html geschrieben")

    if missing:
        print("\nAbbruch mit Fehler: %d Projekt(e) ohne README." % len(missing))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
