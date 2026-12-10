"""Genera el articulo .docx a partir de docs/ARTICULO_BORRADOR.md usando la plantilla oficial.
Uso: python scripts/generar_articulo_docx.py <plantilla.docx> <salida.docx>
"""
import copy
import re
import sys

import docx
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm, Pt, RGBColor

plantilla, salida = sys.argv[1], sys.argv[2]
md = open("docs/ARTICULO_BORRADOR.md", encoding="utf-8").read()
md = md.split("\n---\n## Para Codex")[0]
lineas = md.split("\n")

CORREOS = {
    "Jhon Jairo Pantoja Álvarez": "pantoja.jhon@correounivalle.edu.co",
    "Jhon Sebastián Valencia Urbano": "jhon.sebastian.valencia@correounivalle.edu.co",
    "Frank Gonzalo Vallejo Narváez": "frank.vallejo@correounivalle.edu.co",
}
d = docx.Document(plantilla)
body = d.element.body
for el in list(body):
    if not el.tag.endswith("sectPr"):
        body.remove(el)


def fmt(run, bold=None, italic=None, size=10, color=None):
    run.font.name = "Arial"
    run.font.size = Pt(size)
    if bold is not None:
        run.bold = bold
    if italic is not None:
        run.italic = italic
    if color:
        run.font.color.rgb = RGBColor.from_string(color)


def inline(par, texto, size=10, bold_all=False):
    for parte in re.split(r"(\*\*[^*]+\*\*|\*[^*]+\*)", texto):
        if not parte:
            continue
        if parte.startswith("**"):
            fmt(par.add_run(parte[2:-2]), bold=True, size=size)
        elif parte.startswith("*") and len(parte) > 2:
            fmt(par.add_run(parte[1:-1]), italic=True, bold=bold_all or None, size=size)
        else:
            fmt(par.add_run(parte), bold=bold_all or None, size=size)


def parrafo(texto, align=WD_ALIGN_PARAGRAPH.JUSTIFY, size=10, bold=False, color=None, after=6):
    p = d.add_paragraph()
    p.alignment = align
    p.paragraph_format.space_after = Pt(after)
    if color:
        r = p.add_run(texto)
        fmt(r, bold=bold, size=size, color=color)
    else:
        inline(p, texto, size=size, bold_all=bold)
    return p


def tabla(filas):
    t = d.add_table(rows=len(filas), cols=len(filas[0]))
    t.style = "Table Grid"
    for i, fila in enumerate(filas):
        for j, celda in enumerate(fila):
            c = t.cell(i, j)
            c.text = ""
            p = c.paragraphs[0]
            inline(p, celda.strip(), size=8, bold_all=(i == 0))
    d.add_paragraph().paragraph_format.space_after = Pt(2)


i = 0
titulo_hecho = False
while i < len(lineas):
    l = lineas[i].rstrip()
    i += 1
    if not l or l.startswith(">") or l.startswith("# BORRADOR") or l == "---":
        continue
    if l.startswith("**Título:**"):
        parrafo(l.replace("**Título:**", "").strip().upper(), WD_ALIGN_PARAGRAPH.CENTER, 10, True, "2F5496")
        continue
    if l.startswith("**Autores:**"):
        aut, doc_ = l.replace("**Autores:**", "").split("**Docente acompañante:**")
        for a in re.split(r",\s(?=Jhon|Frank)", aut.strip().rstrip(".")):
            parrafo("Estudiante: " + a.strip() + ", " + CORREOS.get(a.split(" (")[0].strip(), "correo institucional: [PENDIENTE]"), WD_ALIGN_PARAGRAPH.CENTER, 10, after=0)
        parrafo("Docente acompañante: " + doc_.strip().split(".")[0] + ", correo institucional: [PENDIENTE]", WD_ALIGN_PARAGRAPH.CENTER, 10, after=0)
        parrafo("Ingeniería Industrial, Seccional Palmira", WD_ALIGN_PARAGRAPH.CENTER, 10, after=10)
        continue
    m = re.match(r"^!\[(.*)\]\((.*)\)$", l)
    if m:
        p = d.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.add_run().add_picture(m.group(2), width=Cm(10 if "Figura_2" not in m.group(2) else 14))
        parrafo(m.group(1), WD_ALIGN_PARAGRAPH.CENTER, 8, after=8).runs[0].italic = True
        continue
    if l.startswith("## "):
        parrafo(l[3:], WD_ALIGN_PARAGRAPH.LEFT, 10, True, after=4)
        continue
    if l.startswith("|"):
        filas = [l]
        while i < len(lineas) and lineas[i].startswith("|"):
            filas.append(lineas[i].rstrip())
            i += 1
        filas = [[c for c in f.strip("|").split("|")] for f in filas if not re.match(r"^\|[-| ]+\|$", f)]
        tabla(filas)
        continue
    m = re.match(r"^(\d+)\.\s+(.*)", l)
    if m:
        parrafo(f"{m.group(1)}. {m.group(2)}", after=3)
        continue
    if l.startswith("- "):
        parrafo("• " + l[2:], after=3)
        continue
    parrafo(l)

d.save(salida)
print("OK", salida)
