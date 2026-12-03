"""Baut den Foliensatz im ppedv-Design aus den extrahierten Slidev-Folien.

Aufruf: python3 ppedv/bauen.py <ppedv-vorlage.pptx> folien.json kurs.json <ausgabe.pptx>
"""
import copy
import json
import re
import sys

from lxml import etree
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Emu, Inches, Pt

TEMPLATE, DATA, KURS, OUT = sys.argv[1:5]

EMU_PX = 914400 / 96  # 1 Slidev-Pixel = 1/96 Zoll, wie im 1280x720-Canvas

ORANGE = "F18826"
BLAU = "1F4E79"
TEXT = "262626"
TEXT2 = "595959"
GRAU = "8C8C8C"
RAND = "BFBFBF"
FLAECHE = "F2F2F2"
ORANGE_HELL = "FDF0E3"
ROT = "C0392B"
ROT_HELL = "FBEAEA"
WEISS = "FFFFFF"
MONO = "Consolas"
SANS = "Calibri"

slides = json.load(open(DATA))
kurs = json.load(open(KURS))

prs = Presentation(TEMPLATE)

# Beispielfolien der Vorlage entfernen
sldIdLst = prs.slides._sldIdLst
for sldId in list(sldIdLst):
    prs.part.drop_rel(sldId.rId)
    sldIdLst.remove(sldId)

LAYOUT = {l.name.replace("\n", ""): l for l in prs.slide_layouts}
L_TITEL = LAYOUT["Titelfolie"]
L_NUR_TITEL = LAYOUT["Nur Titel"]
L_LEER = LAYOUT["Leer"]


def rgb(h):
    return RGBColor.from_string(h)


# ---------------------------------------------------------------- Helfer

def set_title(slide, runs, size=32, top=0.78, height=0.8):
    t = slide.shapes.title
    t.left, t.top, t.width, t.height = Inches(1.0), Inches(top), Inches(11.33), Inches(height)
    tf = t.text_frame
    p = tf.paragraphs[0]
    for r in runs:
        run = p.add_run()
        run.text = r["t"]
        run.font.size = Pt(size)
        if r.get("code"):
            run.font.name = MONO
    tf.word_wrap = True
    return t


def textbox(slide_or_group, x, y, w, h, paras, anchor=MSO_ANCHOR.TOP, wrap=True, name=None):
    """paras: Liste von dicts {runs:[{t,code,b,color,size}], align, space_after}"""
    if hasattr(slide_or_group, "shapes"):
        slide_or_group = slide_or_group.shapes
    tb = slide_or_group.add_textbox(Emu(int(x)), Emu(int(y)), Emu(int(w)), Emu(int(h)))
    if name:
        tb.name = name
    tf = tb.text_frame
    tf.word_wrap = wrap
    tf.auto_size = None
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = anchor
    for i, para in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = para.get("align", PP_ALIGN.LEFT)
        if "space_after" in para:
            p.space_after = Pt(para["space_after"])
        if "space_before" in para:
            p.space_before = Pt(para["space_before"])
        for r in para["runs"]:
            run = p.add_run()
            run.text = r["t"]
            f = run.font
            f.size = Pt(r.get("size", 18))
            f.bold = r.get("b", False)
            f.name = MONO if r.get("code") else SANS
            f.color.rgb = rgb(r.get("color", BLAU if r.get("code") else TEXT))
    return tb


def add_slide_number(slide):
    tb = slide.shapes.add_textbox(Inches(11.6), Inches(7.0), Inches(1.2), Inches(0.3))
    tb.name = "Foliennummer"
    tf = tb.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.RIGHT
    fld = etree.SubElement(p._p, qn("a:fld"))
    fld.set("id", "{B6F15528-21DE-4FAA-801E-634DDDAF4B2B}")
    fld.set("type", "slidenum")
    rpr = etree.SubElement(fld, qn("a:rPr"))
    rpr.set("lang", "de-DE")
    rpr.set("sz", "1000")
    fill = etree.SubElement(rpr, qn("a:solidFill"))
    etree.SubElement(fill, qn("a:srgbClr")).set("val", GRAU)
    etree.SubElement(fld, qn("a:t")).text = "‹Nr.›"


def add_footer(slide, text):
    textbox(slide, Inches(1.0), Inches(7.0), Inches(9), Inches(0.3),
            [{"runs": [{"t": text, "size": 10, "color": GRAU}]}], name="Kapitel")


def notes(slide, text):
    if text:
        slide.notes_slide.notes_text_frame.text = text.strip()


def card(group, x, y, w, h, betont=False, name=None):
    s = group.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Emu(int(x)), Emu(int(y)), Emu(int(w)), Emu(int(h)))
    s.adjustments[0] = min(0.5, 8 / (min(w, h) / EMU_PX))
    s.fill.solid()
    s.fill.fore_color.rgb = rgb(ORANGE_HELL if betont else FLAECHE)
    s.line.color.rgb = rgb(ORANGE if betont else RAND)
    s.line.width = Pt(1.5)
    s.shadow.inherit = False
    if name:
        s.name = name
    s.text_frame.text = ""
    return s


# ---------------------------------------------------------------- Animation

P_NS = "http://schemas.openxmlformats.org/presentationml/2006/main"


class Anim:
    """Sammelt Klick-Schritte: {klick: [(spid, 'in'|'out')]} und schreibt <p:timing>."""

    def __init__(self):
        self.steps = {}

    def add(self, k, spid, kind="in"):
        self.steps.setdefault(k, []).append((spid, kind))

    def write(self, slide):
        if not self.steps:
            return
        ids = iter(range(1, 100000))
        nid = lambda: str(next(ids))
        tm = etree.SubElement(slide._element, qn("p:timing"))
        tnLst = etree.SubElement(tm, qn("p:tnLst"))
        root_par = etree.SubElement(tnLst, qn("p:par"))
        root = etree.SubElement(root_par, qn("p:cTn"), id=nid(), dur="indefinite", restart="never", nodeType="tmRoot")
        rch = etree.SubElement(root, qn("p:childTnLst"))
        seq = etree.SubElement(rch, qn("p:seq"), concurrent="1", nextAc="seek")
        main = etree.SubElement(seq, qn("p:cTn"), id=nid(), dur="indefinite", nodeType="mainSeq")
        mch = etree.SubElement(main, qn("p:childTnLst"))
        grp_ids = {}
        for k in sorted(self.steps):
            outer = etree.SubElement(mch, qn("p:par"))
            octn = etree.SubElement(outer, qn("p:cTn"), id=nid(), fill="hold")
            sc = etree.SubElement(octn, qn("p:stCondLst"))
            etree.SubElement(sc, qn("p:cond"), delay="indefinite")
            och = etree.SubElement(octn, qn("p:childTnLst"))
            inner = etree.SubElement(och, qn("p:par"))
            ictn = etree.SubElement(inner, qn("p:cTn"), id=nid(), fill="hold")
            sc = etree.SubElement(ictn, qn("p:stCondLst"))
            etree.SubElement(sc, qn("p:cond"), delay="0")
            ich = etree.SubElement(ictn, qn("p:childTnLst"))
            for i, (spid, kind) in enumerate(self.steps[k]):
                gid = grp_ids.setdefault((spid, kind), "0" if kind == "in" else "1")
                eff = etree.SubElement(ich, qn("p:par"))
                ectn = etree.SubElement(eff, qn("p:cTn"), id=nid(), presetID="10",
                                        presetClass="entr" if kind == "in" else "exit", presetSubtype="0",
                                        fill="hold", grpId=gid,
                                        nodeType="clickEffect" if i == 0 else "withEffect")
                sc = etree.SubElement(ectn, qn("p:stCondLst"))
                etree.SubElement(sc, qn("p:cond"), delay="0")
                ech = etree.SubElement(ectn, qn("p:childTnLst"))
                if kind == "in":
                    self._set(ech, nid, spid, "visible", "0")
                    self._fade(ech, nid, spid, "in")
                else:
                    self._fade(ech, nid, spid, "out")
                    self._set(ech, nid, spid, "hidden", "299")
        prev = etree.SubElement(seq, qn("p:prevCondLst"))
        c = etree.SubElement(prev, qn("p:cond"), evt="onPrev", delay="0")
        etree.SubElement(etree.SubElement(c, qn("p:tgtEl")), qn("p:sldTgt"))
        nxt = etree.SubElement(seq, qn("p:nextCondLst"))
        c = etree.SubElement(nxt, qn("p:cond"), evt="onNext", delay="0")
        etree.SubElement(etree.SubElement(c, qn("p:tgtEl")), qn("p:sldTgt"))
        bld = None
        for (spid, kind), gid in grp_ids.items():
            cnv = slide._element.xpath(f".//p:cNvPr[@id='{spid}']")
            if cnv and cnv[0].getparent().getparent().tag == qn("p:sp"):
                if bld is None:
                    bld = etree.SubElement(tm, qn("p:bldLst"))
                etree.SubElement(bld, qn("p:bldP"), spid=str(spid), grpId=gid, animBg="1")
        # Reihenfolge: <p:timing> muss vor <p:extLst> stehen
        ext = slide._element.find(qn("p:extLst"))
        if ext is not None:
            ext.addprevious(tm)

    @staticmethod
    def _set(parent, nid, spid, val, delay):
        s = etree.SubElement(parent, qn("p:set"))
        b = etree.SubElement(s, qn("p:cBhvr"))
        ctn = etree.SubElement(b, qn("p:cTn"), id=nid(), dur="1", fill="hold")
        sc = etree.SubElement(ctn, qn("p:stCondLst"))
        etree.SubElement(sc, qn("p:cond"), delay=delay)
        t = etree.SubElement(b, qn("p:tgtEl"))
        etree.SubElement(t, qn("p:spTgt"), spid=str(spid))
        al = etree.SubElement(b, qn("p:attrNameLst"))
        etree.SubElement(al, qn("p:attrName")).text = "style.visibility"
        to = etree.SubElement(s, qn("p:to"))
        etree.SubElement(to, qn("p:strVal"), val=val)

    @staticmethod
    def _fade(parent, nid, spid, direction):
        a = etree.SubElement(parent, qn("p:animEffect"), transition=direction, filter="fade")
        b = etree.SubElement(a, qn("p:cBhvr"))
        etree.SubElement(b, qn("p:cTn"), id=nid(), dur="300")
        t = etree.SubElement(b, qn("p:tgtEl"))
        etree.SubElement(t, qn("p:spTgt"), spid=str(spid))


# ---------------------------------------------------------------- SVG -> Formen

def parse_rgb(s):
    m = re.match(r"rgb\((\d+), (\d+), (\d+)\)", s or "")
    return tuple(int(v) for v in m.groups()) if m else None


def map_color(c, rolle):
    """Slidev-Palette (Screen Dark) auf ppedv abbilden."""
    if c is None:
        return None
    table = {
        (27, 35, 29): FLAECHE,
        (11, 15, 13): WEISS,
        (35, 48, 41): RAND,
        (232, 240, 234): TEXT,
        (138, 154, 142): TEXT2 if rolle == "text" else GRAU,
        (61, 255, 126): BLAU if rolle == "text" else ORANGE,
        (255, 180, 84): ROT,
        (0, 0, 0): None,
    }
    return table.get(c, "%02X%02X%02X" % c)


def cust_geom(shape, pts_cmds, w, h, closed):
    """Ersetzt prstGeom durch custGeom. pts_cmds: [('M',[(x,y)]),('L',[(x,y)]),('C',[p1,p2,p3])] in EMU relativ."""
    spPr = shape._element.spPr
    prst = spPr.find(qn("a:prstGeom"))
    cg = etree.Element(qn("a:custGeom"))
    for tag in ("a:avLst", "a:gdLst", "a:ahLst", "a:cxnLst"):
        etree.SubElement(cg, qn(tag))
    rect = etree.SubElement(cg, qn("a:rect"), l="0", t="0", r="r", b="b")
    pl = etree.SubElement(cg, qn("a:pathLst"))
    path = etree.SubElement(pl, qn("a:path"), w=str(max(1, int(w))), h=str(max(1, int(h))))
    for cmd, pts in pts_cmds:
        tag = {"M": "a:moveTo", "L": "a:lnTo", "C": "a:cubicBezTo"}[cmd]
        el = etree.SubElement(path, qn(tag))
        for (x, y) in pts:
            etree.SubElement(el, qn("a:pt"), x=str(int(round(x))), y=str(int(round(y))))
    if closed:
        etree.SubElement(path, qn("a:close"))
    prst.addprevious(cg)
    spPr.remove(prst)


def parse_path(d):
    toks = re.findall(r"[MLCmlc]|-?\d*\.?\d+(?:e-?\d+)?", d)
    out, i, cmd = [], 0, None
    while i < len(toks):
        if re.match(r"[MLC]", toks[i]):
            cmd = toks[i]
            i += 1
            continue
        n = 6 if cmd == "C" else 2
        nums = [float(v) for v in toks[i:i + n]]
        i += n
        pts = [(nums[j], nums[j + 1]) for j in range(0, n, 2)]
        out.append((cmd, pts))
        if cmd == "M":
            cmd = "L"
    return out


def text_width_px(text, fs, mono):
    return len(text) * fs * (0.62 if mono else 0.52)


def draw_element(group, e, ox, oy, s):
    """Zeichnet ein SVG-Element. ox, oy: Ursprung in EMU, s: EMU je SVG-Einheit. Gibt die Form zurück."""
    a, cls = e["a"], e["cls"].split()
    tag = e["tag"]
    num = lambda k, d=0.0: float(a.get(k, d))
    fill_c = map_color(parse_rgb(e["fill"]), "flaeche")
    stroke_c = map_color(parse_rgb(e["stroke"]), "linie")
    sw = float(e["sw"].replace("px", "") or 1)
    dashed = e["dash"] not in ("none", "", None)

    def style_line(sh, color, width_px, dash):
        if color:
            sh.line.color.rgb = rgb(color)
            sh.line.width = Emu(int(width_px * s * 0.9))
            if dash:
                ln = sh._element.spPr.find(qn("a:ln"))
                etree.SubElement(ln, qn("a:prstDash"), val="dash")
        else:
            sh.line.fill.background()

    if tag == "text":
        fs = float(e["fs"].replace("px", ""))
        mono = "Mono" in e["ff"]
        x, y = num("x"), num("y")
        txt = e["text"]
        wpx = text_width_px(txt, fs, mono) * 1.25 + 20
        anchor = e["anchor"]
        if anchor == "middle":
            left, align = x - wpx / 2, PP_ALIGN.CENTER
        elif anchor == "end":
            left, align = x - wpx, PP_ALIGN.RIGHT
        else:
            left, align = x, PP_ALIGN.LEFT
        top = y - fs * 1.0
        color = map_color(parse_rgb(e["fill"]), "text")
        bold = (not mono) and int(e["fw"]) >= 500
        tb = textbox(group, ox + left * s, oy + top * s, wpx * s, fs * 1.3 * s,
                     [{"runs": [{"t": txt, "code": mono, "b": bold, "size": fs * s / 12700, "color": color}],
                       "align": align}], wrap=False)
        return tb

    if tag == "rect":
        x, y, w, h = num("x"), num("y"), num("width"), num("height")
        rx = num("rx")
        shp = MSO_SHAPE.ROUNDED_RECTANGLE if rx else MSO_SHAPE.RECTANGLE
        sh = group.add_shape(shp, Emu(int(ox + x * s)), Emu(int(oy + y * s)), Emu(int(w * s)), Emu(int(h * s)))
        if rx:
            sh.adjustments[0] = min(0.5, rx / min(w, h))
        if "box-betont" in cls:
            fill_c, stroke_c = ORANGE_HELL, ORANGE
        elif "box-warn" in cls:
            fill_c, stroke_c = ROT_HELL, ROT
        if fill_c:
            sh.fill.solid()
            sh.fill.fore_color.rgb = rgb(fill_c)
        else:
            sh.fill.background()
        style_line(sh, stroke_c, sw if "box" not in " ".join(cls) else 2.0, dashed)
        sh.shadow.inherit = False
        return sh

    if tag == "circle":
        cx, cy, r = num("cx"), num("cy"), num("r")
        sh = group.add_shape(MSO_SHAPE.OVAL, Emu(int(ox + (cx - r) * s)), Emu(int(oy + (cy - r) * s)),
                             Emu(int(2 * r * s)), Emu(int(2 * r * s)))
        if "box-betont" in cls:
            fill_c, stroke_c = ORANGE_HELL, ORANGE
        sh.fill.solid()
        sh.fill.fore_color.rgb = rgb(fill_c or FLAECHE)
        style_line(sh, stroke_c, sw, dashed)
        sh.shadow.inherit = False
        return sh

    # Linien, Pfade, Polygone -> custGeom
    if tag == "line":
        cmds = [("M", [(num("x1"), num("y1"))]), ("L", [(num("x2"), num("y2"))])]
        closed = False
    elif tag == "path":
        cmds = parse_path(a["d"])
        closed = False
    else:  # polygon / polyline
        nums = [float(v) for v in re.findall(r"-?\d*\.?\d+", a["points"])]
        pts = [(nums[i], nums[i + 1]) for i in range(0, len(nums), 2)]
        cmds = [("M", [pts[0]])] + [("L", [p]) for p in pts[1:]]
        closed = tag == "polygon"
    allp = [p for _, ps in cmds for p in ps]
    minx, miny = min(p[0] for p in allp), min(p[1] for p in allp)
    maxx, maxy = max(p[0] for p in allp), max(p[1] for p in allp)
    w, h = max(maxx - minx, 0.5), max(maxy - miny, 0.5)
    sh = group.add_shape(MSO_SHAPE.RECTANGLE, Emu(int(ox + minx * s)), Emu(int(oy + miny * s)),
                         Emu(int(w * s)), Emu(int(h * s)))
    rel = [(c, [((x - minx) * s, (y - miny) * s) for x, y in ps]) for c, ps in cmds]
    cust_geom(sh, rel, w * s, h * s, closed)
    sh.shadow.inherit = False
    if closed:
        sh.fill.solid()
        sh.fill.fore_color.rgb = rgb(map_color(parse_rgb(e["fill"]), "linie") or GRAU)
        sh.line.fill.background()
    else:
        sh.fill.background()
        style_line(sh, stroke_c or GRAU, sw, dashed)
        if e.get("me", "none") != "none":
            ln = sh._element.spPr.find(qn("a:ln"))
            etree.SubElement(ln, qn("a:tailEnd"), type="triangle", w="med", len="med")
    return sh


def element_schedule(states, si, ei):
    """Ab welchem Klick sichtbar, ab welchem wieder versteckt."""
    vis = [not st["svgs"][si]["els"][ei]["hid"] for st in states]
    if not any(vis):
        return None
    k_in = vis.index(True)
    k_out = None
    for k in range(k_in + 1, len(vis)):
        if not vis[k]:
            k_out = k
            break
    return k_in, k_out


def draw_diagrams(slide, sd, anim, top_in=1.62):
    states = sd["states"]
    last = states[-1]
    for si, svg in enumerate(last["svgs"]):
        vbw, vbh = svg["vb"][2], svg["vb"][3]
        avail_h = (6.92 - top_in) * 96
        scale = min(1.0, avail_h / vbh, 1104 / vbw)
        s = EMU_PX * scale
        ox = (prs.slide_width - vbw * s) / 2
        oy = Inches(top_in)
        # Elemente nach Klick-Plan gruppieren
        buckets = {}
        for ei, e in enumerate(svg["els"]):
            sch = element_schedule(states, si, ei)
            if sch is None:
                continue
            buckets.setdefault(sch, []).append(e)
        for key in sorted(buckets, key=lambda k: (k[0], k[1] or 999)):
            k_in, k_out = key
            els = buckets[key]
            name = "Grundbild" if k_in == 0 else f"Klick {k_in}"
            if k_out:
                name += f" (weg bei Klick {k_out})"
            if len(els) == 1:
                target = slide.shapes
                grp = None
            else:
                grp = slide.shapes.add_group_shape()
                grp.name = name
                target = grp.shapes
            shapes = [draw_element(target, e, ox, oy, s) for e in els]
            node = grp if grp is not None else shapes[0]
            if grp is None:
                node.name = name
            if k_in > 0:
                anim.add(k_in, node.shape_id, "in")
            if k_out:
                anim.add(k_out, node.shape_id, "out")


# ---------------------------------------------------------------- Kurs-Daten

kapitel_von = {}
for tag in kurs:
    for k in tag["kapitel"]:
        kapitel_von[k["nr"]] = (tag, k)


def kap_nr(fm):
    m = re.match(r"\s*(\d+)", str(fm.get("kapitel", "")))
    return int(m.group(1)) if m else None


# ---------------------------------------------------------------- Folientypen

def folie_cover(sd):
    sl = prs.slides.add_slide(L_TITEL)
    sl.shapes.title.text = "Docker und Kubernetes Grundlagen"
    sub = sl.placeholders[1]
    sub.text_frame.text = "Christian Trutz"
    p = sub.text_frame.add_paragraph()
    p.text = "3 Tage · hands-on · vom Container zum betreibbaren Cluster"
    p.font.size = Pt(18)
    p.font.color.rgb = rgb(TEXT2)
    notes(sl, sd["note"])


def folie_html(sd, builder):
    sl = prs.slides.add_slide(L_NUR_TITEL)
    set_title(sl, sd["states"][-1]["title"])
    anim = Anim()
    builder(sl, anim)
    anim.write(sl)
    add_slide_number(sl)
    notes(sl, sd["note"])


def kontakt(sl, anim):
    X0 = Inches(1.0)
    textbox(sl, X0, Inches(2.0), Inches(5.4), Inches(3.5), [
        {"runs": [{"t": "Docker- und Kubernetes-Trainer", "size": 24, "b": True}], "space_after": 12},
        {"runs": [{"t": "Platform Engineering und DevOps mit offenen Werkzeugen", "size": 20}], "space_after": 24},
        {"runs": [{"t": "Plattformen bauen, die euch gehören.", "size": 18, "color": TEXT2}]},
    ])
    card(sl.shapes, Inches(6.9), Inches(1.9), Inches(5.4), Inches(3.9), name="Kontakt")
    zeilen = [("E-Mail", "christian@trutz.io"), ("Web und Newsletter", "trutz.io"),
              ("LinkedIn", "linkedin.com/in/christiantrutz")]
    paras = []
    for lab, val in zeilen:
        paras.append({"runs": [{"t": lab, "size": 14, "color": TEXT2}]})
        paras.append({"runs": [{"t": val, "size": 18, "code": True}], "space_after": 16})
    textbox(sl, Inches(7.25), Inches(2.25), Inches(4.8), Inches(3.3), paras)


def karten(items, unten=None, unten_klick=None, cols=None, code_zeile=None, unten_grau=False):
    def build(sl, anim):
        n = len(items)
        gap = Inches(0.3)
        x0, wtot = Inches(1.0), Inches(11.33)
        w = (wtot - gap * (n - 1)) / n
        y, h = Inches(1.95), Inches(2.6)
        for i, it in enumerate(items):
            grp = sl.shapes.add_group_shape()
            grp.name = it["titel"]
            x = x0 + i * (w + gap)
            card(grp.shapes, x, y, w, h)
            paras = []
            if it.get("eyebrow"):
                paras.append({"runs": [{"t": it["eyebrow"], "size": 14, "code": True, "color": ORANGE}], "space_after": 6})
            paras.append({"runs": [{"t": it["titel"], "size": 22, "b": True}], "space_after": 10})
            paras.append({"runs": [{"t": it["text"], "size": 16, "color": TEXT2}], "space_after": 8})
            if it.get("code"):
                paras.append({"runs": [{"t": it["code"], "size": 12, "code": True}]})
            textbox(grp.shapes, x + Inches(0.25), y + Inches(0.25), w - Inches(0.5), h - Inches(0.5), paras)
            if it.get("klick"):
                anim.add(it["klick"], grp.shape_id)
        if unten:
            tb = textbox(sl, x0, Inches(5.0), wtot, Inches(1.0),
                         [{"runs": unten, "align": PP_ALIGN.LEFT}], name="Merksatz")
            if unten_klick:
                anim.add(unten_klick, tb.shape_id)
    return build


def folie_tag(sd):
    nr = int(sd["fm"]["tag"])
    tag = next(t for t in kurs if t["nr"] == nr)
    sl = prs.slides.add_slide(L_NUR_TITEL)
    set_title(sl, [{"t": f"Tag {nr} · {tag['titel']}"}])
    textbox(sl, Inches(1.0), Inches(1.55), Inches(11.33), Inches(0.5),
            [{"runs": [{"t": tag["ziel"], "size": 18, "color": TEXT2}]}], name="Ziel")
    ks = tag["kapitel"]
    cols = 3
    rows = -(-len(ks) // cols)
    gap = Inches(0.25)
    w = (Inches(11.33) - gap * (cols - 1)) / cols
    y0 = Inches(2.35)
    h = min(Inches(1.35), (Inches(6.85) - y0 - gap * (rows - 1)) / rows)
    for i, k in enumerate(ks):
        c, r = i // rows, i % rows
        x = Inches(1.0) + c * (w + gap)
        y = y0 + r * (h + gap)
        grp = sl.shapes.add_group_shape()
        grp.name = f"Kapitel {k['nr']}"
        card(grp.shapes, x, y, w, h)
        textbox(grp.shapes, x + Inches(0.2), y, Inches(0.7), h,
                [{"runs": [{"t": f"{k['nr']:02d}", "size": 24, "b": True, "color": ORANGE}]}],
                anchor=MSO_ANCHOR.MIDDLE)
        textbox(grp.shapes, x + Inches(0.95), y + Inches(0.1), w - Inches(1.1), h - Inches(0.2), [
            {"runs": [{"t": k["titel"], "size": 16, "b": True}], "space_after": 2},
            {"runs": [{"t": k["kern"], "size": 13, "color": TEXT2}]},
        ], anchor=MSO_ANCHOR.MIDDLE)
    add_slide_number(sl)
    notes(sl, sd["note"])


def folie_lektion(sd):
    nr = kap_nr(sd["fm"])
    tag, k = kapitel_von[nr]
    sl = prs.slides.add_slide(L_NUR_TITEL)
    # Titel groß in der Mitte, wie eine Abschnittsfolie
    textbox(sl, Inches(1.0), Inches(1.9), Inches(11.33), Inches(0.5),
            [{"runs": [{"t": f"Tag {tag['nr']} · Kapitel {nr:02d}", "size": 18, "code": True, "color": TEXT2}]}],
            name="Ort")
    t = set_title(sl, [{"t": k["titel"]}], size=48 if len(k["titel"]) <= 24 else 40, top=2.4, height=1.4)
    t.text_frame.paragraphs[0].runs[0].font.bold = True
    textbox(sl, Inches(1.0), Inches(3.9), Inches(11.33), Inches(0.8),
            [{"runs": [{"t": k["kern"], "size": 24, "color": TEXT2}]}], name="Kerngedanke")
    # Fortschrittsleiste
    ks = tag["kapitel"]
    gap = Inches(0.12)
    w = (Inches(11.33) - gap * (len(ks) - 1)) / len(ks)
    grp = sl.shapes.add_group_shape()
    grp.name = "Fortschritt"
    for i, kk in enumerate(ks):
        x = Inches(1.0) + i * (w + gap)
        bar = grp.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, Inches(6.05), w, Inches(0.08))
        bar.adjustments[0] = 0.5
        bar.fill.solid()
        col = ORANGE if kk["nr"] == nr else (GRAU if kk["nr"] < nr else "D9D9D9")
        bar.fill.fore_color.rgb = rgb(col)
        bar.line.fill.background()
        bar.shadow.inherit = False
        aktuell = kk["nr"] == nr
        textbox(grp.shapes, x, Inches(6.2), w, Inches(0.3),
                [{"runs": [{"t": f"{kk['nr']:02d}", "size": 12, "b": aktuell,
                            "color": ORANGE if aktuell else GRAU}]}])
    add_slide_number(sl)
    notes(sl, sd["note"])


def folie_diagramm(sd):
    sl = prs.slides.add_slide(L_NUR_TITEL)
    set_title(sl, sd["states"][-1]["title"])
    anim = Anim()
    draw_diagrams(sl, sd, anim)
    anim.write(sl)
    kap = sd["fm"].get("kapitel")
    if kap:
        add_footer(sl, "Kapitel " + str(kap))
    add_slide_number(sl)
    notes(sl, sd["note"])


def folie_fragen(sd):
    sl = prs.slides.add_slide(L_NUR_TITEL)
    t = set_title(sl, [{"t": "Fragen?"}], size=60, top=2.5, height=1.4)
    t.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
    textbox(sl, Inches(1.0), Inches(4.1), Inches(11.33), Inches(0.6), [{"runs": [
        {"t": "christian@trutz.io", "size": 20, "code": True},
        {"t": "  ·  ", "size": 20, "color": TEXT2},
        {"t": "trutz.io", "size": 20, "code": True}], "align": PP_ALIGN.CENTER}])
    add_slide_number(sl)
    notes(sl, sd["note"])


HTML = {
    2: kontakt,
    3: karten([
        {"eyebrow": "Tag 1", "titel": "Docker", "text": "Petclinic läuft lokal in Containern, gestartet mit docker compose up"},
        {"eyebrow": "Tag 2", "titel": "Kubernetes Grundlagen", "text": "Der Stack zieht in einen k3s-Cluster um: Pods, Deployments, Services, Ingress", "klick": 1},
        {"eyebrow": "Tag 3", "titel": "Kubernetes Betrieb", "text": "Betreibbar machen: Helm, GitOps mit Flux, Zertifikate, Secrets, OpenTofu", "klick": 2},
    ], unten=[{"t": "Roter Faden ist die Beispiel-App ", "size": 20},
              {"t": "Spring Petclinic", "size": 20, "b": True},
              {"t": ": jeder Schritt baut auf dem vorherigen auf.", "size": 20}], unten_klick=3),
    5: karten([
        {"titel": "Konzept", "text": "kurz erklärt, mit Bild"},
        {"titel": "Walkthrough", "text": "gemeinsam Schritt für Schritt", "klick": 1},
        {"titel": "Aufgaben", "text": "selbst ausprobieren", "klick": 2},
        {"titel": "Checkpoint", "text": "alle auf demselben Stand", "klick": 3},
    ], unten=[{"t": "In jedem Block alles davon: erklären, zeigen, selbst machen, Stand sichern.", "size": 20}],
        unten_klick=4),
    6: karten([
        {"titel": "Kursskript", "text": "alle Kapitel, Aufgaben und Lösungen als PDF"},
        {"titel": "Begleit-Repository", "text": "alle Befehle als Skript, nichts abtippen",
         "code": "github.com/trutzio/docker-kubernetes-schulung"},
        {"titel": "Diese Folien", "text": "als PDF und PowerPoint im selben Repository"},
    ], unten=[{"t": "Referenzumgebung: Debian 13 („Trixie“)", "size": 18, "color": TEXT2}]),
}

for sd in slides:
    n, lay = sd["n"], sd["layout"]
    # Konsistenzcheck: gleiche Elementzahl in allen Klick-Zuständen
    for st in sd["states"]:
        assert [len(s["els"]) for s in st["svgs"]] == [len(s["els"]) for s in sd["states"][0]["svgs"]], n
    if lay == "cover":
        folie_cover(sd)
    elif lay == "tag":
        folie_tag(sd)
    elif lay == "lektion":
        folie_lektion(sd)
    elif lay == "center":
        folie_fragen(sd)
    elif n in HTML:
        folie_html(sd, HTML[n])
    elif sd["states"][-1]["svgs"]:
        folie_diagramm(sd)
    else:
        raise SystemExit(f"Folie {n} ohne Bauplan")

prs.core_properties.title = "Docker und Kubernetes Grundlagen"
prs.core_properties.author = "Christian Trutz"
prs.save(OUT)
print("ok", len(prs.slides))
