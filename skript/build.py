#!/usr/bin/env python3
"""Kursskript "Docker und Kubernetes Grundlagen" als A4-PDF im trutz.io Design 2.0.

Liest das Longform-Projekt aus dem Obsidian-Vault (trutzio/zettelkasten),
loest die Obsidian-Eigenheiten auf (Wiki-Links, Einbettungen, Callouts,
Mermaid, Kommentare) und setzt alles mit Pandoc und WeasyPrint zu einem
einzigen PDF: Titelseite, Trainer-Seite, Inhaltsverzeichnis, drei Tage mit
23 Kapiteln, Kontaktseite am Ende.

    python3 build.py                      # Print Light (Standard, Regel R4)
    python3 build.py --theme screen       # Screen Dark, passend zu den Folien
    python3 build.py --vault /pfad/zum/Longform-Ordner

Voraussetzungen und Hintergrund: README.md in diesem Ordner.
"""

import argparse
import base64
import datetime
import hashlib
import html
import io
import json
import os
import pathlib
import re
import struct
import subprocess
import sys

import segno
import yaml
from bs4 import BeautifulSoup
from weasyprint import HTML

HIER = pathlib.Path(__file__).resolve().parent
REPO = HIER.parent
FONTS = REPO / "folien/public/fonts"
KURS_JS = REPO / "folien/components/kurs.js"
VAULT_STANDARD = REPO.parent / "zettelkasten/Longform/Docker und Kubernetes Grundlagen"
CACHE = HIER / ".cache"

MERMAID_CLI = "@mermaid-js/mermaid-cli@12.2.0"
SKALA = 3  # Pixeldichte der Mermaid-PNGs
MM_PRO_PX = 0.2

TITEL = "Docker und Kubernetes Grundlagen"
UNTERTITEL = "3 Tage · hands-on · vom Container zum betreibbaren Cluster"

# Kontaktdaten, wie auf den Folien (Folie "Christian Trutz" in folien/slides.md)
KONTAKT = {
    "name": "Christian Trutz",
    "rolle": "Docker- und Kubernetes-Trainer",
    "mail": "christian@trutz.io",
    "web": "trutz.io",
    "web_url": "https://trutz.io",
    "newsletter": "trutz.io/newsletter",
    "newsletter_url": "https://trutz.io/newsletter",
    "linkedin": "linkedin.com/in/christiantrutz",
    "linkedin_url": "https://www.linkedin.com/in/christiantrutz/",
}

# --- Design 2.0: Farb-Tokens -------------------------------------------------
#
# "screen" ist Design 2.0 unveraendert (wie die Folien). "print" ist daraus
# abgeleitet (trutzio/trutzio, src/design/print/README.md): Hintergrund und Text
# tauschen die Rollen, die Akzente behalten den Farbton und werden fuer Weiss
# abgedunkelt. Code-Inseln sind im Druck hell mit gruener Kante links.

PALETTEN = {
    "print": {
        "bg": "#FFFFFF", "surface": "#F1F5F2", "border": "#D6DED8",
        "text": "#0B0F0D", "muted": "#4A5A4E",
        "green": "#007A29", "amber": "#9E5A00",
        "code_edge": "#007A29", "lockup": "trutzio-lockup-print.svg",
    },
    "screen": {
        "bg": "#0B0F0D", "surface": "#1B231D", "border": "#233029",
        "text": "#E8F0EA", "muted": "#8A9A8E",
        "green": "#3DFF7E", "amber": "#FFB454",
        "code_edge": "#3DFF7E", "lockup": "trutzio-lockup.svg",
    },
}

# --- Grid und Typografie (A4, Basiseinheit 3 mm) -----------------------------
#
# Goldener-Schnitt-Grid aus design-2.0-regeln.md, auf A4 gerechnet:
# Inhalt 174 x 249 mm, Rand 18 / 24 mm. Grundzeile 6 mm, Schriftgroessen
# round(4 * phi^n) mm wie in der Lead-Magnet-Vorlage.

B = 6  # mm, Grundzeile
RAND_X, RAND_Y = 18, 24
INHALT_W = 174
FS_BODY, LH_BODY = "3.8mm", "6mm"
FS_CODE = "3mm"
FS_H3, LH_H3 = "5.25mm", "7.5mm"
FS_H2, LH_H2 = "6.5mm", "9mm"
FS_H1, LH_H1 = "10.5mm", "12mm"
FS_DISPLAY, LH_DISPLAY = "17mm", "18mm"
FS_MICRO = "2.6mm"


# --- Vault lesen -------------------------------------------------------------


def frontmatter_und_body(text):
    m = re.match(r"\A---\n(.*?)\n---\n", text, re.DOTALL)
    return (m.group(1), text[m.end():]) if m else ("", text)


def gliederung(vault):
    """Szenenbaum aus Index.md: [(tag_datei, [kapitel_datei, ...]), ...]."""
    kopf, _ = frontmatter_und_body((vault / "Index.md").read_text(encoding="utf-8"))
    scenes = yaml.safe_load(kopf)["longform"]["scenes"]
    tage = []
    for eintrag in scenes:
        if isinstance(eintrag, str):
            tage.append((eintrag, []))
        else:
            tage[-1][1].extend(eintrag)
    return tage


def kurzbeschreibungen():
    """Kernsatz je Kapitel und Ziel je Tag aus folien/components/kurs.js, damit
    Folien und Skript dieselbe Gliederungssprache sprechen."""
    if not KURS_JS.exists():
        return {}, {}
    js = KURS_JS.read_text(encoding="utf-8")
    kern = {  # nach Titel, denn die Kapitelnummer zaehlt in jedem Tag ab 1
        titel: k
        for titel, k in re.findall(r"\{ nr: \d+, titel: '([^']*)', kern: '([^']*)' \}", js)
    }
    ziel = {
        int(nr): z
        for nr, z in re.findall(r"nr: (\d+),\s*titel: '[^']*',\s*ziel: '([^']*)'", js)
    }
    return kern, ziel


def vault_wurzel(ordner):
    """Der Vault beginnt dort, wo der .obsidian-Ordner liegt."""
    for p in [ordner, *ordner.parents]:
        if (p / ".obsidian").is_dir():
            return p
    return ordner


# --- Obsidian -> Pandoc-Markdown ---------------------------------------------

BILD_ENDUNGEN = {".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp"}
CALLOUT_TITEL = {
    "note": "Notiz", "info": "Info", "tip": "Tipp", "hint": "Tipp",
    "warning": "Achtung", "caution": "Achtung", "danger": "Gefahr",
    "important": "Wichtig", "example": "Beispiel", "quote": "Zitat",
    "question": "Frage", "abstract": "Zusammenfassung", "summary": "Zusammenfassung",
    "todo": "Todo", "success": "Erledigt", "failure": "Fehler", "bug": "Bug",
}


class Obsidian:
    """Uebersetzt eine Vault-Notiz in Markdown, das Pandoc (gfm) versteht.
    Codebloecke bleiben unangetastet, damit z. B. ein `[[ -f x ]]` in einem
    Shell-Skript nicht als Wiki-Link verschwindet."""

    def __init__(self, vault, mermaid):
        self.vault = vault
        self.wurzel = vault_wurzel(vault)
        self.mermaid = mermaid

    def finde(self, name):
        kandidaten = [self.vault / name, self.vault / f"{name}.md"]
        for k in kandidaten:
            if k.is_file():
                return k
        stamm = pathlib.Path(name).name
        for p in self.wurzel.rglob("*"):
            if ".obsidian" in p.parts or ".git" in p.parts:
                continue
            if p.is_file() and (p.name == stamm or p.name == f"{stamm}.md"):
                return p
        return None

    def uebersetzen(self, text, tiefe=0):
        _, text = frontmatter_und_body(text)
        text = re.sub(r"<!--.*?-->", "", text, flags=re.DOTALL)
        text = re.sub(r"%%.*?%%", "", text, flags=re.DOTALL)

        teile, prosa, zeilen = [], [], text.split("\n")
        i = 0
        while i < len(zeilen):
            m = re.match(r"^([ \t]*)(`{3,}|~{3,})\s*([\w+-]*)", zeilen[i])
            if not m:
                prosa.append(zeilen[i])
                i += 1
                continue
            einzug, zaun, sprache = m.groups()
            j = i + 1
            while j < len(zeilen) and not re.match(rf"^[ \t]*{re.escape(zaun)}\s*$", zeilen[j]):
                j += 1
            block = zeilen[i : j + 1]
            teile.append(self.prosa("\n".join(prosa), tiefe))
            prosa = []
            if sprache == "mermaid":
                quelle = "\n".join(z[len(einzug):] for z in block[1:-1])
                teile.append(f"\n{einzug}{self.mermaid(quelle)}\n")
            else:
                teile.append("\n".join(block))
            i = j + 1
        teile.append(self.prosa("\n".join(prosa), tiefe))
        return "\n".join(teile)

    def prosa(self, text, tiefe):
        # Inline-Code schuetzen, danach Obsidian-Syntax aufloesen
        code = []

        def _schuetzen(m):
            code.append(m.group(0))
            return f"\x00{len(code) - 1}\x00"

        text = re.sub(r"(`+)(?:(?!\1).)+?\1", _schuetzen, text)
        text = self.callouts(text)
        text = re.sub(r"!\[\[([^\]]+)\]\]", lambda m: self.einbettung(m.group(1), tiefe), text)
        text = re.sub(
            r"\[\[([^\]|#]*)(?:#([^\]|]*))?(?:\|([^\]]*))?\]\]",
            lambda m: m.group(3) or m.group(1) or m.group(2) or "",
            text,
        )
        text = re.sub(r"==([^=\n]+)==", r"<mark>\1</mark>", text)
        return re.sub(r"\x00(\d+)\x00", lambda m: code[int(m.group(1))], text)

    def callouts(self, text):
        aus, zeilen, i = [], text.split("\n"), 0
        while i < len(zeilen):
            m = re.match(r"^([ \t]*)> ?\[!(\w+)\][+-]?\s*(.*)$", zeilen[i])
            if not m:
                aus.append(zeilen[i])
                i += 1
                continue
            einzug, typ, titel = m.groups()
            koerper = []
            i += 1
            while i < len(zeilen) and re.match(rf"^{re.escape(einzug)}>", zeilen[i]):
                koerper.append(re.sub(rf"^{re.escape(einzug)}> ?", "", zeilen[i]))
                i += 1
            typ = typ.lower()
            titel = titel or CALLOUT_TITEL.get(typ, typ.capitalize())
            aus += [
                f'<div class="callout callout-{typ}">',
                f'<p class="callout-titel">{html.escape(titel)}</p>',
                "",
                *koerper,
                "",
                "</div>",
            ]
        return "\n".join(aus)

    def einbettung(self, ziel, tiefe):
        name, _, alias = ziel.partition("|")
        name, _, abschnitt = name.partition("#")
        datei = self.finde(name.strip())
        if datei is None:
            return f"*{alias or name}*"
        if datei.suffix.lower() in BILD_ENDUNGEN:
            breite = f' style="width:{alias}px"' if alias.isdigit() else ""
            return f'<img class="eingebettet" src="{datei.as_uri()}"{breite} alt="{html.escape(name)}">'
        if tiefe >= 2:
            return f"*{alias or name}*"
        _, body = frontmatter_und_body(datei.read_text(encoding="utf-8"))
        if abschnitt:
            body = abschnitt_aus(body, abschnitt.strip())
        inhalt = self.uebersetzen(body, tiefe + 1)
        return f'\n\n<div class="einbettung">\n\n{inhalt}\n\n</div>\n\n'


def abschnitt_aus(body, ueberschrift):
    """Obsidian-Abschnittseinbettung ![[Notiz#Ueberschrift]] oder Block ^id."""
    if ueberschrift.startswith("^"):
        for zeile in body.splitlines():
            if zeile.rstrip().endswith(ueberschrift):
                return zeile.rstrip()[: -len(ueberschrift)]
        return ""
    zeilen = body.splitlines()
    for i, z in enumerate(zeilen):
        m = re.match(r"^(#+)\s+(.*)$", z)
        if m and m.group(2).strip() == ueberschrift:
            ebene, ende = len(m.group(1)), len(zeilen)
            for j in range(i + 1, len(zeilen)):
                n = re.match(r"^(#+)\s", zeilen[j])
                if n and len(n.group(1)) <= ebene:
                    ende = j
                    break
            return "\n".join(zeilen[i + 1 : ende])
    return ""


# --- Mermaid -----------------------------------------------------------------


def mermaid_renderer(p, theme_name):
    """Mermaid-Diagramme per mermaid-cli als PNG, in der Palette des Themes und
    mit Space Grotesk. Gecacht ueber Quelltext und Theme."""
    CACHE.mkdir(exist_ok=True)
    config = {
        "theme": "base",
        "fontFamily": "Space Grotesk",
        "themeVariables": {
            "fontFamily": "Space Grotesk",
            "fontSize": "18px",
            "background": p["bg"],
            "primaryColor": p["surface"],
            "primaryBorderColor": p["green"] if theme_name == "screen" else p["border"],
            "primaryTextColor": p["text"],
            "secondaryColor": p["surface"],
            "tertiaryColor": p["bg"],
            "clusterBkg": p["bg"],
            "clusterBorder": p["border"],
            "lineColor": p["muted"],
            "textColor": p["text"],
            "edgeLabelBackground": p["bg"],
            "noteBkgColor": p["surface"],
            "noteBorderColor": p["border"],
            "noteTextColor": p["text"],
            "actorBkg": p["surface"],
            "actorBorder": p["border"],
            "actorTextColor": p["text"],
            "signalColor": p["muted"],
            "signalTextColor": p["text"],
            "labelBoxBkgColor": p["surface"],
            "labelTextColor": p["text"],
        },
        "flowchart": {"htmlLabels": True, "padding": 12},
    }
    cfg = CACHE / f"mermaid-{theme_name}.json"
    cfg.write_text(json.dumps(config), encoding="utf-8")
    # Space Grotesk fuer den Headless-Browser von mermaid-cli: eine eigene
    # fontconfig-Datei nimmt die Schriften aus folien/public/fonts dazu, ohne
    # sie im System zu installieren (themeCSS verwirft @font-face).
    fontconf = CACHE / "fonts.conf"
    fontconf.write_text(
        '<?xml version="1.0"?><!DOCTYPE fontconfig SYSTEM "fonts.dtd"><fontconfig>'
        '<include ignore_missing="yes">/etc/fonts/fonts.conf</include>'
        f"<dir>{FONTS}</dir><cachedir>{CACHE / 'fontcache'}</cachedir></fontconfig>",
        encoding="utf-8",
    )
    umgebung = {**os.environ, "FONTCONFIG_FILE": str(fontconf)}
    puppeteer = None
    chrome = os.environ.get("MERMAID_CHROME")
    if chrome:
        puppeteer = CACHE / "puppeteer.json"
        puppeteer.write_text(
            json.dumps({"executablePath": chrome, "args": ["--no-sandbox"]}), encoding="utf-8"
        )

    def rendern(quelle):
        schluessel = hashlib.sha1((theme_name + MERMAID_CLI + quelle).encode()).hexdigest()[:16]
        png = CACHE / f"{schluessel}.png"
        if not png.exists():
            mmd = CACHE / f"{schluessel}.mmd"
            mmd.write_text(quelle, encoding="utf-8")
            befehl = ["npx", "-y", MERMAID_CLI, "-i", str(mmd), "-o", str(png),
                      "-c", str(cfg), "-b", "transparent", "-s", str(SKALA)]
            if puppeteer:
                befehl += ["-p", str(puppeteer)]
            print(f"    mermaid {schluessel}", file=sys.stderr)
            lauf = subprocess.run(befehl, capture_output=True, text=True, env=umgebung)
            if lauf.returncode:
                sys.exit(f"mermaid-cli fehlgeschlagen fuer {mmd}:\n{lauf.stderr[-2000:]}")
        # Groesse aus den Mermaid-Pixeln: 1 px = 0,2 mm, damit 18-px-Text im Druck
        # etwa so gross wie der Fliesstext steht; begrenzt auf Satzbreite und 110 mm Hoehe
        breite, hoehe = struct.unpack(">II", png.read_bytes()[16:24])
        b_mm, h_mm = breite / SKALA * MM_PRO_PX, hoehe / SKALA * MM_PRO_PX
        faktor = min(1, INHALT_W / b_mm, 110 / h_mm)
        return (f'<div class="diagramm"><img src="{png.as_uri()}" alt="Diagramm" '
                f'style="width:{b_mm * faktor:.1f}mm"></div>')

    return rendern


# --- Markdown -> HTML --------------------------------------------------------

ABSCHNITTS_ARTEN = ("Konzept", "Walkthrough", "Aufgaben", "Checkpoint", "Lösungen", "Vertiefung")


def pandoc(markdown, praefix):
    return subprocess.run(
        ["pandoc", "-f", "gfm+footnotes", "-t", "html5", "--wrap=none",
         f"--id-prefix={praefix}", "--highlight-style=pygments"],
        input=markdown, capture_output=True, text=True, check=True,
    ).stdout


def veredeln(fragment):
    """Kurs-Konventionen sichtbar machen: Journey-Kasten, Abschnittsart als
    Label, Aufgaben- und Loesungsbloecke, lange Codebloecke umbrechbar."""
    soup = BeautifulSoup(fragment, "html.parser")

    for bq in soup.find_all("blockquote", recursive=False):
        erstes = bq.find("p")
        stark = erstes.find("strong") if erstes else None
        if stark and stark.get_text().strip() == "Journey:":
            bq["class"] = ["journey"]
            stark.decompose()
            label = soup.new_tag("span", attrs={"class": "label"})
            label.string = "Journey"
            bq.insert(0, label)

    for h in soup.find_all("h3"):
        text = h.get_text()
        art, sep, rest = text.partition(": ")
        if art in ABSCHNITTS_ARTEN:
            if sep:  # "Walkthrough: Titel" -> Label ueber dem Titel
                h.clear()
                label = soup.new_tag("span", attrs={"class": "art"})
                label.string = art
                h.append(label)
                h.append(rest)
            h["class"] = ["abschnitt", f"art-{art.lower().replace('ö', 'oe')}"]

    for p in soup.find_all("p"):
        stark = p.find("strong")
        if not stark or p.contents[0] is not stark:
            continue
        if re.match(r"Aufgabe \d+\.\d+", stark.get_text()):
            p["class"] = ["aufgabe"]

    # Loesungen: Kopfzeile plus alles bis zur naechsten Loesung oder Ueberschrift
    for p in soup.find_all("p"):
        stark = p.find("strong")
        if not stark or p.contents[0] is not stark or not re.match(r"Lösung \d+\.\d+", stark.get_text()):
            continue
        block = soup.new_tag("div", attrs={"class": "loesung"})
        p.insert_before(block)
        geschwister = []
        for g in p.next_siblings:
            if getattr(g, "name", None) in ("h1", "h2", "h3", "h4", "section"):
                break
            if getattr(g, "name", None) == "p" and g.find("strong") and \
                    re.match(r"Lösung \d+\.\d+", g.find("strong").get_text()):
                break
            geschwister.append(g)
        block.append(p.extract())
        for g in geschwister:
            block.append(g.extract())

    for pre in soup.find_all("pre"):
        zeilen = pre.get_text().count("\n") + 1
        umgebung = pre.parent if pre.parent.name == "div" and "sourceCode" in pre.parent.get("class", []) else pre
        umgebung["class"] = umgebung.get("class", []) + (["lang"] if zeilen > 20 else ["kurz"])

    for td in soup.find_all(["td", "th"]):
        if len(td.get_text()) <= 12:
            td["class"] = td.get("class", []) + ["knapp"]

    for a in soup.select("a[aria-hidden]"):  # Zeilenanker von Pandoc
        a.unwrap()

    return str(soup)


# --- Seitenbausteine ---------------------------------------------------------


def lockup(p):
    svg = (HIER / "assets" / p["lockup"]).read_text(encoding="utf-8")
    return svg[svg.index("<svg"):]


def qr(url, p):
    buf = io.BytesIO()
    segno.make(url, error="m").save(buf, kind="svg", scale=10, border=0,
                                    dark="#0B0F0D", light=None, xmldecl=False)
    return buf.getvalue().decode()


def titelseite(p, stand):
    return f"""
<section class="titelseite">
  <div class="lockup">{lockup(p)}</div>
  <div class="titelblock">
    <p class="eyebrow">$ kursskript öffnen</p>
    <h1 class="display">{TITEL}</h1>
    <p class="unter">{UNTERTITEL}</p>
  </div>
  <div class="titelfuss">
    <div><span class="mikro">Trainer</span><br>{KONTAKT["name"]}</div>
    <div><span class="mikro">Kontakt</span><br><code>{KONTAKT["mail"]}</code></div>
    <div><span class="mikro">Stand</span><br>{stand}</div>
  </div>
</section>"""


def trainerseite(p):
    return f"""
<section class="trainer" data-kolumne="Dein Trainer">
  <p class="eyebrow">dein trainer</p>
  <h1>{KONTAKT["name"]}</h1>
  <p class="unter">{KONTAKT["rolle"]} · Platform Engineering und DevOps mit offenen Werkzeugen</p>
  <div class="raster">
    <div class="text">
      <p>Seit Jahren bringe ich Teams in Unternehmen Docker und Kubernetes bei, hands-on, ohne Beratersprech. Nicht nur, wie man die Werkzeuge bedient, sondern wie sie funktionieren und was im Fehlerfall passiert.</p>
      <p>Für mich steht eine Plattform, die im Unternehmen wirklich trägt, auf zwei Säulen:</p>
      <div class="saeule"><span class="n">säule 1</span><strong>Tiefes technisches Verständnis.</strong> Fehlt es, betreibt ihr Software, die ihr im Ernstfall nicht selbst reparieren könnt.</div>
      <div class="saeule"><span class="n">säule 2</span><strong>Offene Lizenzen.</strong> Fehlen sie, seid ihr trotz aller Kompetenz an einen Hersteller gebunden, wie zuletzt bei HashiCorp oder Redis.</div>
      <p>Dieses Skript ist die erste Säule zum Mitnehmen: jeder Befehl, jede Aufgabe und jede Lösung aus den drei Tagen, zum Nachschlagen und Nacharbeiten.</p>
    </div>
    <div class="karte">
      <p><span class="mikro">E-Mail</span><br><a href="mailto:{KONTAKT["mail"]}"><code>{KONTAKT["mail"]}</code></a></p>
      <p><span class="mikro">Web und Blog</span><br><a href="{KONTAKT["web_url"]}"><code>{KONTAKT["web"]}</code></a></p>
      <p><span class="mikro">Newsletter</span><br><a href="{KONTAKT["newsletter_url"]}"><code>{KONTAKT["newsletter"]}</code></a></p>
      <p class="letzte"><span class="mikro">LinkedIn</span><br><a href="{KONTAKT["linkedin_url"]}"><code>{KONTAKT["linkedin"]}</code></a></p>
    </div>
  </div>
  {newsletter_block(p, "Der einfachste erste Schritt: der Newsletter.",
                    "Praxisnahe Antworten auf die häufigsten Docker- und Kubernetes-Probleme, direkt umsetzbar. Kein Spam, kein Beratersprech, jederzeit abbestellbar.")}
</section>"""


def newsletter_block(p, gross, klein):
    return f"""
<div class="cta">
  <div class="cta-text">
    <p class="gross">{gross}</p>
    <p class="klein">{klein}</p>
    <a class="domain" href="{KONTAKT["newsletter_url"]}">{KONTAKT["newsletter"]}</a>
  </div>
  <div class="qr"><div class="panel">{qr(KONTAKT["newsletter_url"], p)}</div><span class="mikro">Newsletter</span></div>
</div>"""


def schlussseite(p):
    return f"""
<section class="schluss">
  <p class="eyebrow">nach dem workshop</p>
  <h1>Fragen? Jederzeit.</h1>
  <p class="unter">Der Workshop endet nach drei Tagen, die Fragen kommen meist erst im eigenen Projekt. Dann meldet euch.</p>
  <div class="wege">
    <div class="weg"><span class="mikro">Per E-Mail</span><a href="mailto:{KONTAKT["mail"]}"><code>{KONTAKT["mail"]}</code></a><p>Fragen zum Kursstoff, zu euren eigenen Systemen oder zu einer Schulung für euer Team.</p></div>
    <div class="weg"><span class="mikro">Auf trutz.io</span><a href="{KONTAKT["web_url"]}"><code>{KONTAKT["web"]}</code></a><p>Blog, Tutorials und Code zu Platform Engineering mit offenen Werkzeugen wie Kubernetes, OpenTofu und OpenBao.</p></div>
    <div class="weg"><span class="mikro">Auf LinkedIn</span><a href="{KONTAKT["linkedin_url"]}"><code>{KONTAKT["linkedin"]}</code></a><p>Vernetzen, mitlesen, nachfragen.</p></div>
  </div>
  {newsletter_block(p, "Dranbleiben: der Newsletter auf trutz.io.",
                    "Praxisnahe Antworten auf die häufigsten Docker- und Kubernetes-Probleme und wie ihr mit offenen Werkzeugen eine Plattform baut, die euch gehört. Code scannen oder Adresse eintippen, eintragen, fertig.")}
  <p class="abbinder">Wenn euer Team Docker und Kubernetes wirklich verstehen will, nicht nur bedienen: sprecht mich an.</p>
</section>"""


def inhaltsverzeichnis(tage_info):
    zeilen = []
    for tag in tage_info:
        zeilen.append(
            f'<div class="toc-tag"><span class="toc-nr">tag {tag["nr"]}</span>'
            f'<a class="toc-titel" href="#{tag["id"]}">{tag["name"]}</a>'
            f'<a class="toc-seite" href="#{tag["id"]}"></a></div>'
        )
        for k in tag["kapitel"]:
            kern = f'<span class="toc-kern">{k["kern"]}</span>' if k["kern"] else ""
            zeilen.append(
                f'<div class="toc-zeile"><span class="toc-nr">{k["nr"]:02d}</span>'
                f'<span class="toc-text"><a class="toc-titel" href="#{k["id"]}">{k["titel"]}</a>{kern}</span>'
                f'<a class="toc-seite" href="#{k["id"]}"></a></div>'
            )
    zeilen.append(
        '<div class="toc-tag"><span class="toc-nr">&nbsp;</span>'
        '<a class="toc-titel" href="#schluss">Nach dem Workshop</a>'
        '<a class="toc-seite" href="#schluss"></a></div>'
    )
    return f"""
<section class="inhalt" data-kolumne="Inhalt">
  <p class="eyebrow">inhalt</p>
  <h1>Drei Tage, eine Reise</h1>
  {"".join(zeilen)}
</section>"""


def tagseite(tag, fragment):
    return f"""
<section class="tagseite" id="{tag["id"]}" data-kolumne="Tag {tag["nr"]} · {tag["name"]}">
  <p class="eyebrow">tag {tag["nr"]}</p>
  <h1 class="display">{tag["name"]}</h1>
  <p class="unter">{tag["ziel"]}</p>
  <div class="linie"></div>
  {fragment}
</section>"""


def kapitelseite(k, tag, fragment):
    kern = f'<p class="unter">{k["kern"]}</p>' if k["kern"] else ""
    return f"""
<section class="kapitel" id="{k["id"]}" data-kolumne="{k["nr"]:02d} · {k["titel"]}">
  <p class="eyebrow">kapitel {k["nr"]:02d} · tag {tag["nr"]}</p>
  <h1>{k["titel"]}</h1>
  {kern}
  <div class="linie"></div>
  {fragment}
</section>"""


# --- CSS ---------------------------------------------------------------------


def font_faces():
    schnitte = [
        ("Space Grotesk", 400, "SpaceGrotesk-Regular.ttf"),
        ("Space Grotesk", 500, "SpaceGrotesk-Medium.ttf"),
        ("Space Grotesk", 600, "SpaceGrotesk-SemiBold.ttf"),
        ("Space Grotesk", 700, "SpaceGrotesk-Bold.ttf"),
        ("Space Mono", 400, "SpaceMono-Regular.ttf"),
        ("Space Mono", 700, "SpaceMono-Bold.ttf"),
    ]
    return "".join(
        f"@font-face{{font-family:'{f}';font-weight:{w};font-style:normal;"
        f"src:url(data:font/ttf;base64,{base64.b64encode((FONTS / d).read_bytes()).decode()}) format('truetype');}}"
        for f, w, d in schnitte
    )


def css(p):
    mikro = f"font-family: 'Space Mono'; font-size: {FS_MICRO}; letter-spacing: 0.3mm;"
    return f"""
@page {{
  size: A4; margin: {RAND_Y}mm {RAND_X}mm; background: {p["bg"]};
  @bottom-left {{
    content: "trutz.io · " string(kolumne);
    {mikro} color: {p["muted"]}; vertical-align: top; padding-top: {B}mm;
  }}
  @bottom-right {{
    content: counter(page) " / " counter(pages);
    {mikro} color: {p["muted"]}; vertical-align: top; padding-top: {B}mm;
  }}
}}
@page titel {{ @bottom-left {{ content: none; }} @bottom-right {{ content: none; }} }}
html {{ background: {p["bg"]}; }}
* {{ box-sizing: border-box; }}
body {{
  margin: 0; font-family: 'Space Grotesk', sans-serif; font-weight: 400;
  font-size: {FS_BODY}; line-height: {LH_BODY}; color: {p["text"]};
  hyphens: auto; orphans: 2; widows: 2;
}}
p {{ margin: 0 0 {B / 2}mm; }}
b, strong {{ font-weight: 600; }}
a {{ color: inherit; text-decoration: none; }}
p a, li a, td a {{ border-bottom: 0.2mm solid {p["muted"]}; }}
mark {{ background: none; color: {p["amber"]}; font-weight: 600; }}
.mikro {{ {mikro} text-transform: uppercase; color: {p["muted"]}; }}

/* --- Seitenarten --- */
section {{ break-before: page; string-set: kolumne attr(data-kolumne); }}
.titelseite {{ page: titel; break-before: auto; }}

.eyebrow {{ font-family: 'Space Mono'; font-size: {FS_CODE}; color: {p["green"]}; margin: 0 0 {B / 2}mm; }}
h1 {{ font-size: {FS_H1}; line-height: {LH_H1}; font-weight: 700; letter-spacing: -0.2mm; margin: 0 0 {B / 2}mm; }}
h1.display {{ font-size: {FS_DISPLAY}; line-height: {LH_DISPLAY}; letter-spacing: -0.4mm; }}
.unter {{ color: {p["muted"]}; font-size: 4.5mm; line-height: {LH_BODY}; margin: 0; }}
.linie {{ border-bottom: 0.3mm solid {p["border"]}; margin: {B}mm 0 {B}mm; }}

/* Titelseite: Lockup oben, Titel im unteren Drittel, Fussleiste */
.titelseite {{ height: 249mm; position: relative; }}
.titelseite .lockup svg {{ width: 66mm; height: auto; display: block; }}
.titelseite .titelblock {{ position: absolute; left: 0; right: 0; top: 96mm; }}
.titelseite .titelblock .eyebrow {{ margin-bottom: {B}mm; }}
.titelseite .titelblock .eyebrow::after {{ content: "_"; color: {p["green"]}; }}
.titelseite h1.display {{ font-size: 15mm; line-height: 18mm; margin-bottom: {B}mm; }}
.titelseite .titelfuss {{
  position: absolute; left: 0; right: 0; bottom: 0; display: flex; gap: 12mm;
  border-top: 0.3mm solid {p["border"]}; padding-top: {B / 2}mm;
}}
.titelseite .titelfuss div {{ flex: 1; }}
.titelseite code {{ background: none; border: none; padding: 0; }}

/* Trainer-Seite */
.trainer .raster {{ display: flex; gap: 12mm; margin-top: {B * 1.5}mm; }}
.trainer .text {{ flex: 1; }}
.trainer .karte {{
  width: 66mm; flex: none; background: {p["surface"]}; border: 0.3mm solid {p["border"]};
  border-radius: 2mm; padding: {B}mm {B}mm {B / 2}mm; align-self: flex-start;
}}
.trainer .karte p {{ margin-bottom: {B / 2}mm; }}
.trainer .karte code {{ background: none; border: none; padding: 0; color: {p["green"]}; }}
.saeule {{
  background: {p["surface"]}; border: 0.3mm solid {p["border"]}; border-left: 1mm solid {p["green"]};
  padding: {B / 2}mm {B / 1.5}mm; margin: 0 0 {B / 2}mm;
}}
.saeule .n {{ {mikro} text-transform: uppercase; color: {p["green"]}; display: block; }}

/* Newsletter-Block (Trainer- und Schlussseite) */
.cta {{
  display: flex; gap: 12mm; align-items: flex-start; break-inside: avoid;
  border-top: 0.3mm solid {p["border"]}; padding-top: {B}mm; margin-top: {B * 1.5}mm;
}}
.cta-text {{ flex: 1; }}
.cta .gross {{ font-size: {FS_H2}; line-height: {LH_H2}; font-weight: 500; margin: 0 0 {B / 2}mm; }}
.cta .klein {{ color: {p["muted"]}; }}
.cta .domain {{ font-family: 'Space Mono'; font-size: 4mm; color: {p["green"]}; }}
.cta .qr {{ width: 36mm; flex: none; text-align: center; }}
.cta .qr .panel {{ background: #E8F0EA; padding: 2.5mm; border-radius: 1.5mm; }}
.cta .qr svg {{ width: 100%; height: auto; display: block; }}
.cta .qr .mikro {{ display: block; margin-top: {B / 3}mm; }}

/* Schlussseite */
.wege {{ display: flex; gap: 6mm; margin-top: {B * 1.5}mm; }}
.weg {{
  flex: 1; background: {p["surface"]}; border: 0.3mm solid {p["border"]}; border-radius: 2mm;
  padding: {B / 1.5}mm;
}}
.weg .mikro {{ display: block; margin-bottom: 1mm; }}
.weg code {{ background: none; border: none; padding: 0; color: {p["green"]}; font-size: {FS_CODE}; }}
.weg p {{ color: {p["muted"]}; margin: {B / 2}mm 0 0; font-size: 3.4mm; line-height: 5mm; }}
.abbinder {{ margin-top: {B * 1.5}mm; font-weight: 500; }}

/* Inhaltsverzeichnis */
.inhalt h1 {{ margin-bottom: {B}mm; }}
.toc-tag, .toc-zeile {{ display: flex; align-items: baseline; gap: 4mm; break-inside: avoid; }}
.toc-tag, .toc-zeile {{ line-height: 4.8mm; }}
.toc-tag {{ margin-top: {B / 2}mm; padding: 1mm 0; border-bottom: 0.3mm solid {p["text"]}; }}
.toc-tag .toc-titel {{ font-weight: 700; font-size: 4.5mm; }}
.toc-zeile {{ padding: 0.9mm 0; border-bottom: 0.2mm solid {p["border"]}; }}
.toc-nr {{ font-family: 'Space Mono'; color: {p["green"]}; width: 13mm; flex: none; font-size: {FS_CODE}; }}
.toc-text {{ flex: 1; }}
.toc-tag .toc-titel {{ flex: 1; }}
.toc-zeile .toc-titel {{ font-weight: 500; }}
.toc-kern {{ color: {p["muted"]}; font-size: 3.3mm; margin-left: 3mm; }}
.toc-seite {{ font-family: 'Space Mono'; color: {p["muted"]}; font-size: {FS_CODE}; }}
.toc-seite::after {{ content: target-counter(attr(href), page); }}

/* --- Kapiteltext --- */
h2 {{ font-size: {FS_H2}; line-height: {LH_H2}; font-weight: 600; margin: {B * 1.5}mm 0 {B / 2}mm; break-after: avoid; }}
h3 {{
  font-size: {FS_H3}; line-height: {LH_H3}; font-weight: 600; letter-spacing: -0.1mm;
  margin: {B * 1.5}mm 0 {B / 2}mm; break-after: avoid;
}}
h3 .art {{ {mikro} text-transform: uppercase; color: {p["green"]}; display: block; font-weight: 400; line-height: 4mm; }}
h4 {{ font-size: {FS_BODY}; font-weight: 600; margin: {B}mm 0 {B / 3}mm; break-after: avoid; }}
ol, ul {{ margin: 0 0 {B / 2}mm; padding-left: 7mm; }}
li {{ margin-bottom: 1.2mm; }}
li > p {{ margin-bottom: 1.2mm; }}
li > ol, li > ul {{ margin: 1.2mm 0 0; }}
ol > li::marker {{ font-family: 'Space Mono'; font-size: {FS_CODE}; color: {p["green"]}; }}
ul > li::marker {{ color: {p["green"]}; }}

code {{
  font-family: 'Space Mono'; font-size: 0.82em;
  background: {p["surface"]}; border: 0.2mm solid {p["border"]}; border-radius: 0.6mm;
  padding: 0 0.8mm; word-break: break-word; hyphens: none;
}}
pre {{
  background: {p["surface"]}; border: 0.3mm solid {p["border"]};
  border-left: 1mm solid {p["code_edge"]}; border-radius: 0 1mm 1mm 0;
  padding: {B / 3}mm {B / 1.5}mm; margin: {B / 3}mm 0 {B / 2}mm;
}}
div.sourceCode {{ margin: 0; }}
div.sourceCode.kurz, pre.kurz {{ break-inside: avoid; }}
pre code {{
  background: none; border: none; padding: 0; display: block; font-size: {FS_CODE};
  line-height: 4.6mm; white-space: pre-wrap; word-break: break-all; color: {p["text"]};
}}
pre code > span {{ display: inline; }}
/* Syntax: zurueckhaltend, Gruen fuer Schluesselwoerter, Kommentare gedaempft (R5) */
code span.co, code span.cv, code span.do, code span.an {{ color: {p["muted"]}; }}
code span.kw, code span.cf, code span.bu, code span.at {{ color: {p["green"]}; }}
code span.st, code span.ss, code span.ch, code span.vs {{ color: {p["text"]}; }}
code span.dt, code span.dv, code span.fl, code span.bn {{ color: {p["text"]}; }}
code span.er, code span.al {{ color: {p["amber"]}; }}

table {{ width: 100%; border-collapse: collapse; font-size: 3.3mm; line-height: 5mm; margin: {B / 3}mm 0 {B}mm; }}
th, td {{ text-align: left; border-bottom: 0.2mm solid {p["border"]}; padding: 1.5mm 2mm; vertical-align: top; }}
th {{ {mikro} font-weight: 400; text-transform: uppercase; color: {p["green"]}; border-bottom: 0.3mm solid {p["text"]}; }}
tr {{ break-inside: avoid; }}
td.knapp, th.knapp {{ white-space: nowrap; }}

blockquote {{ margin: 0 0 {B / 2}mm; padding: 0 0 0 {B / 2}mm; border-left: 0.6mm solid {p["border"]}; color: {p["muted"]}; }}
blockquote.journey {{
  background: {p["surface"]}; border: 0.3mm solid {p["border"]}; border-left: 1mm solid {p["green"]};
  color: {p["text"]}; padding: {B / 2}mm {B / 1.5}mm {B / 6}mm; margin-bottom: {B}mm; break-inside: avoid;
}}
blockquote.journey .label {{ {mikro} text-transform: uppercase; color: {p["green"]}; display: block; margin-bottom: 1mm; }}

.aufgabe {{
  background: {p["surface"]}; border: 0.3mm solid {p["border"]}; border-left: 1mm solid {p["amber"]};
  padding: {B / 2.5}mm {B / 1.5}mm; margin: {B / 2}mm 0 {B / 2}mm; break-inside: avoid;
}}
.aufgabe strong:first-child {{ {mikro} text-transform: uppercase; color: {p["amber"]}; display: block; font-weight: 400; }}
.loesung {{ border-left: 0.6mm solid {p["green"]}; padding-left: {B / 2}mm; margin: 0 0 {B}mm; }}
.loesung > p:first-child strong {{ {mikro} text-transform: uppercase; color: {p["green"]}; font-weight: 400; }}

.callout {{
  background: {p["surface"]}; border: 0.3mm solid {p["border"]}; border-left: 1mm solid {p["green"]};
  padding: {B / 2}mm {B / 1.5}mm {B / 6}mm; margin: {B / 2}mm 0 {B}mm; break-inside: avoid;
}}
.callout-warning, .callout-caution, .callout-danger, .callout-important {{ border-left-color: {p["amber"]}; }}
.callout-titel {{ {mikro} text-transform: uppercase; color: {p["green"]}; margin-bottom: 1mm; }}
.callout-warning .callout-titel, .callout-caution .callout-titel,
.callout-danger .callout-titel, .callout-important .callout-titel {{ color: {p["amber"]}; }}
.einbettung {{ border-left: 0.6mm solid {p["border"]}; padding-left: {B / 2}mm; }}

.diagramm {{ margin: {B / 2}mm 0 {B}mm; text-align: center; break-inside: avoid; }}
.diagramm img {{ max-width: 100%; }}
img.eingebettet {{ max-width: 100%; }}

/* Fussnoten (Pandoc) */
sup {{ line-height: 0; }}
a.footnote-ref {{ border: none; }}
a.footnote-ref sup {{ font-family: 'Space Mono'; font-size: 2.4mm; color: {p["green"]}; }}
section.footnotes {{ break-before: auto; string-set: none; margin-top: {B * 1.5}mm; color: {p["muted"]}; font-size: 3.2mm; line-height: 5mm; }}
section.footnotes hr {{ border: none; border-top: 0.3mm solid {p["border"]}; margin: 0 0 {B / 2}mm; width: 40mm; }}
section.footnotes ol {{ padding-left: 6mm; }}
section.footnotes li {{ margin-bottom: 0.8mm; }}
section.footnotes p {{ margin: 0; }}
a.footnote-back {{ display: none; }}
"""


# --- Bauen -------------------------------------------------------------------


def bauen(vault, theme_name, ziel, stand):
    p = PALETTEN[theme_name]
    kern, ziele = kurzbeschreibungen()
    obsidian = Obsidian(vault, mermaid_renderer(p, theme_name))

    tage_info = []
    for t, (tag_datei, kapitel_namen) in enumerate(gliederung(vault), start=1):
        name = tag_datei.split(" ", 2)[2] if tag_datei.count(" ") >= 2 else tag_datei
        kapitel = []
        for nr, k_name in enumerate(kapitel_namen, start=1):  # jeder Tag zaehlt ab 1
            kapitel.append({"nr": nr, "titel": k_name, "kern": kern.get(k_name, ""),
                            "id": f"kap-{t}-{nr}", "datei": vault / f"{k_name}.md"})
        tage_info.append({"nr": t, "name": name, "ziel": ziele.get(t, ""), "id": f"tag-{t}",
                          "datei": vault / f"{tag_datei}.md", "kapitel": kapitel})

    def fragment(datei, praefix):
        md = obsidian.uebersetzen(datei.read_text(encoding="utf-8"))
        md = re.sub(r"\A\s*#{1,2} .*\n", "", md, count=1)  # eigene Titelzeile ersetzt die Datei-Ueberschrift
        return veredeln(pandoc(md, praefix))

    teile = [titelseite(p, stand), trainerseite(p), inhaltsverzeichnis(tage_info)]
    for tag in tage_info:
        print(f"  {tag['datei'].stem}", file=sys.stderr)
        teile.append(tagseite(tag, fragment(tag["datei"], f"t{tag['nr']}-")))
        for k in tag["kapitel"]:
            print(f"    {k['nr']:2d} {k['titel']}", file=sys.stderr)
            teile.append(kapitelseite(k, tag, fragment(k["datei"], f"k{tag['nr']}-{k['nr']}-")))
    teile.append(schlussseite(p).replace('<section class="schluss">',
                                         '<section class="schluss" id="schluss" data-kolumne="Nach dem Workshop">'))

    dokument = (
        "<!doctype html><html lang='de'><head><meta charset='utf-8'>"
        f"<title>{TITEL} · Kursskript</title>"
        f"<meta name='author' content='{KONTAKT['name']}'>"
        f"<style>{font_faces()}{css(p)}</style></head>"
        f"<body>{''.join(teile)}</body></html>"
    )
    ziel.with_suffix(".html").write_text(dokument, encoding="utf-8") if os.environ.get("SKRIPT_HTML") else None
    HTML(string=dokument, base_url=str(HIER)).write_pdf(ziel)
    return ziel


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--vault", type=pathlib.Path, default=VAULT_STANDARD,
                        help="Longform-Ordner im Obsidian-Vault (mit Index.md)")
    parser.add_argument("--theme", choices=PALETTEN, default="print")
    parser.add_argument("--out", type=pathlib.Path)
    parser.add_argument("--stand", default=datetime.date.today().strftime("%d.%m.%Y"))
    args = parser.parse_args()

    if not (args.vault / "Index.md").exists():
        sys.exit(f"Kein Longform-Projekt gefunden: {args.vault} (mit --vault angeben)")
    name = "docker-kubernetes-skript" + ("" if args.theme == "print" else "-bildschirm")
    ziel = args.out or HIER / f"{name}.pdf"
    print(bauen(args.vault.resolve(), args.theme, ziel, args.stand))


if __name__ == "__main__":
    main()
