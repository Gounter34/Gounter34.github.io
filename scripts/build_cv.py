# -*- coding: utf-8 -*-
"""Genera el CV de Jhon Quenta en formato Harvard (una página, ATS-friendly)."""
from pathlib import Path
import docx
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT
from docx.enum.section import WD_SECTION
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx.opc.constants import RELATIONSHIP_TYPE as RT

NAVY = RGBColor(0x16, 0x2D, 0x46)
DARK = RGBColor(0x19, 0x19, 0x19)
GRAY = RGBColor(0x50, 0x50, 0x50)
FONT = "Arial"

LINKEDIN = "https://www.linkedin.com/in/jhon-quenta/"
GITHUB = "https://github.com/Gounter34"
PORTFOLIO = "https://gounter34.github.io/"
EMAIL = "jhonqug15@gmail.com"

ROOT = Path(__file__).resolve().parents[1]
OUT_PORTFOLIO = ROOT / "assets" / "CV_Jhon_Quenta.docx"
OUT_DOWNLOADS = Path(r"C:\Users\jhonq\Downloads\CV_Jhon_Quenta_Harvard_Actualizado.docx")

CONTENT_WIDTH = Inches(8.27 - 1.0)  # A4 menos márgenes laterales (0.5" c/u)


def set_run(run, size=9, bold=False, italic=False, color=DARK, font=FONT):
    run.font.name = font
    run._element.rPr.rFonts.set(qn("w:eastAsia"), font)
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    run.font.color.rgb = color
    return run


def add_hyperlink(paragraph, url, text, size=8, bold=False, color=NAVY):
    part = paragraph.part
    r_id = part.relate_to(url, RT.HYPERLINK, is_external=True)
    hyperlink = OxmlElement("w:hyperlink")
    hyperlink.set(qn("r:id"), r_id)
    new_run = OxmlElement("w:r")
    rPr = OxmlElement("w:rPr")
    rFonts = OxmlElement("w:rFonts")
    rFonts.set(qn("w:ascii"), FONT)
    rFonts.set(qn("w:hAnsi"), FONT)
    rPr.append(rFonts)
    if bold:
        rPr.append(OxmlElement("w:b"))
    c = OxmlElement("w:color")
    c.set(qn("w:val"), f"{color}")
    rPr.append(c)
    sz = OxmlElement("w:sz")
    sz.set(qn("w:val"), str(int(size * 2)))
    rPr.append(sz)
    u = OxmlElement("w:u")
    u.set(qn("w:val"), "single")
    rPr.append(u)
    new_run.append(rPr)
    t = OxmlElement("w:t")
    t.set(qn("xml:space"), "preserve")
    t.text = text
    new_run.append(t)
    hyperlink.append(new_run)
    paragraph._p.append(hyperlink)
    return hyperlink


def para(doc, text="", size=9, bold=False, italic=False, color=DARK, align=None,
         before=0, after=1.5, line=1.0, left=0, hanging=0, keep_with_next=False):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    pf.line_spacing = line
    if align is not None:
        p.alignment = align
    if left:
        pf.left_indent = Inches(left)
    if hanging:
        pf.first_line_indent = Inches(-hanging)
    if keep_with_next:
        pf.keep_with_next = True
    if text:
        set_run(p.add_run(text), size=size, bold=bold, italic=italic, color=color)
    return p


def heading(doc, text):
    p = para(doc, text, size=9.5, bold=True, color=NAVY, before=7, after=2.5, keep_with_next=True)
    pPr = p._p.get_or_add_pPr()
    pBdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), "6")
    bottom.set(qn("w:space"), "1")
    bottom.set(qn("w:color"), "162D46")
    pBdr.append(bottom)
    pPr.append(pBdr)
    return p


def entry_line(doc, left, right):
    """Línea de entrada con nombre a la izquierda y fecha alineada a la derecha."""
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(2.5)
    pf.space_after = Pt(0.5)
    pf.line_spacing = 1.0
    pf.keep_with_next = True
    pf.tab_stops.add_tab_stop(CONTENT_WIDTH, WD_TAB_ALIGNMENT.RIGHT)
    set_run(p.add_run(left), size=9.2, bold=True, color=NAVY)
    set_run(p.add_run("\t" + right), size=9, bold=True, color=NAVY)
    return p


def bullet(doc, text, bold_lead=None):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(0)
    pf.space_after = Pt(1.2)
    pf.line_spacing = 1.0
    pf.left_indent = Inches(0.16)
    pf.first_line_indent = Inches(-0.12)
    set_run(p.add_run("•  "), size=8.8, color=NAVY, bold=True)
    if bold_lead:
        set_run(p.add_run(bold_lead), size=8.8, bold=True, color=DARK)
    set_run(p.add_run(text), size=8.8, bold=False, color=DARK)
    return p


def build():
    doc = Document()
    sec = doc.sections[0]
    sec.page_width = Inches(8.27)
    sec.page_height = Inches(11.69)
    sec.top_margin = Inches(0.45)
    sec.bottom_margin = Inches(0.4)
    sec.left_margin = Inches(0.5)
    sec.right_margin = Inches(0.5)

    style = doc.styles["Normal"]
    style.font.name = FONT
    style.font.size = Pt(9)
    style.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)

    # ---------- CABECERA ----------
    para(doc, "JHON JAIRO QUENTA QUISOCALA", size=18, bold=True, color=NAVY,
         align=WD_ALIGN_PARAGRAPH.CENTER, after=1)
    para(doc, "DISEÑO UX/UI (FIGMA)  |  ANÁLISIS DE DATOS  |  INGENIERÍA DE SISTEMAS DE INFORMACIÓN",
         size=8.3, bold=True, color=GRAY, align=WD_ALIGN_PARAGRAPH.CENTER, after=2.5)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.line_spacing = 1.0
    set_run(p.add_run("Perú  |  +51 997 008 478  |  "), size=8, color=GRAY)
    add_hyperlink(p, f"mailto:{EMAIL}", EMAIL, size=8)
    set_run(p.add_run("  |  "), size=8, color=GRAY)
    add_hyperlink(p, LINKEDIN, "LinkedIn", size=8)
    set_run(p.add_run("  |  "), size=8, color=GRAY)
    add_hyperlink(p, GITHUB, "GitHub", size=8)
    set_run(p.add_run("  |  "), size=8, color=GRAY)
    add_hyperlink(p, PORTFOLIO, "gounter34.github.io", size=8)

    # ---------- PERFIL PROFESIONAL ----------
    heading(doc, "PERFIL PROFESIONAL")
    para(doc,
         "Estudiante de 10.º ciclo de Ingeniería de Sistemas de Información (UPC), con 695 horas de experiencia "
         "preprofesional en diseño UX/UI, automatización de datos y soporte tecnológico. Diseño interfaces "
         "responsive, prototipos interactivos y sistemas de componentes en Figma; gestiono y analizo información "
         "con SQL, Excel intermedio y Power BI básico. Combino visión de producto, bases de datos relacionales y "
         "metodologías ágiles (Scrum), con experiencia coordinando equipos multidisciplinarios.",
         size=8.8, after=1)

    # ---------- EDUCACIÓN ----------
    heading(doc, "EDUCACIÓN")
    entry_line(doc, "Universidad Peruana de Ciencias Aplicadas (UPC) — Lima, Perú", "2026 – Actualidad")
    p = para(doc, after=1)
    set_run(p.add_run("Ingeniería de Sistemas de Información"), size=8.8, bold=True, color=DARK)
    set_run(p.add_run("  |  10.º ciclo en curso"), size=8.8, color=DARK)

    # ---------- EXPERIENCIA PREPROFESIONAL ----------
    heading(doc, "EXPERIENCIA PREPROFESIONAL")
    entry_line(doc, "DEVDATEP CONSULTING E.I.R.L. — Lima, Perú", "Mayo 2026 – Agosto 2026")
    p = para(doc, after=1.2)
    set_run(p.add_run("Colíder del equipo de Diseño Web"), size=8.8, bold=True, color=DARK)
    set_run(p.add_run("  |  335 horas"), size=8.3, italic=True, color=GRAY)
    bullet(doc, "la planificación semanal, asignación y seguimiento de tareas de un equipo multidisciplinario, "
                "articulando avances con Documentación, Desarrollo Rápido de Aplicaciones y Gerencia.",
           bold_lead="Coordiné ")
    bullet(doc, "épicas, historias de usuario y criterios de aceptación en interfaces responsivas y prototipos "
                "funcionales en Figma para los proyectos Arena Free, Capacitación y SCRUM.",
           bold_lead="Transformé ")
    bullet(doc, "componentes reutilizables, flujos navegables, validaciones y escenarios de error, asegurando "
                "consistencia entre el diseño y su implementación.",
           bold_lead="Creé y documenté ")

    entry_line(doc, "POLARIZADOS LUMINAR — Lima, Perú", "Febrero 2026 – Mayo 2026")
    p = para(doc, after=1.2)
    set_run(p.add_run("Soporte tecnológico y mejora de procesos internos"), size=8.8, bold=True, color=DARK)
    set_run(p.add_run("  |  360 horas"), size=8.3, italic=True, color=GRAY)
    bullet(doc, "el control de inventarios y costos mediante un Kardex digital en Excel, reduciendo el registro "
                "manual y los errores operativos.", bold_lead="Automaticé ")
    bullet(doc, "la conectividad del plotter y la red local, realicé mantenimiento de equipos e implementé "
                "respaldos automáticos en la nube.", bold_lead="Optimicé ")
    bullet(doc, "en Figma una landing page para el catálogo de servicios de la empresa, priorizando claridad "
                "y conversión.", bold_lead="Prototipé ")

    # ---------- PROYECTOS ----------
    heading(doc, "PROYECTOS")
    entry_line(doc, "Portafolio profesional — gounter34.github.io", "2026")
    bullet(doc, "sitio web estático responsive (HTML, CSS y JavaScript) con filtros de proyectos, línea de tiempo "
                "y descarga de CV; publicado en GitHub Pages.", bold_lead="Diseñé y desarrollé un ")

    entry_line(doc, "Aplicaciones y herramientas personales — GitHub", "2026")
    bullet(doc, "aplicación nativa para Android TV con cinco fuentes de anime y navegación con mando "
                "(ARM32 y ARM64).", bold_lead="AnimeTV: ")
    bullet(doc, "conversor local de manga CBZ, CBR y PDF a XTC para Xteink X4 (JavaScript, licencia MIT).",
           bold_lead="Convertor Manga XTC: ")
    bullet(doc, "convierte EPUB en audiolibros y videos narrados con Microsoft Edge, Windows Natural Local, "
                "Chrome y Fish Audio. Windows 10/11 (Python, JavaScript).", bold_lead="Novelist TTS: ")
    bullet(doc, "traductor de EPUB, PDF a EPUB, optimizador y más funciones para lectores de tinta electrónica "
                "(Python).", bold_lead="NovelaEPUB: ")
    bullet(doc, "descargador de playlists de YouTube y YouTube Music con portadas y letras (Python).",
           bold_lead="OngakuDownloader: ")
    bullet(doc, "app para Android TV que reasigna los botones de color del control a Atrás y Volumen mediante "
                "un servicio de accesibilidad.", bold_lead="Mapeador Control TV: ")

    entry_line(doc, "Sistema web de gestión de tareas — Proyecto académico UPC", "2024")
    bullet(doc, "API REST con Java y Spring Boot, base de datos MySQL y frontend en Angular y TypeScript; "
                "control de versiones con Git/GitHub y pruebas con Postman.", bold_lead="Desarrollé una ")

    entry_line(doc, "Aplicación web de inventarios — Proyecto académico UPC", "2023")
    bullet(doc, "modelo relacional en PostgreSQL y lógica de negocio con Java/Spring; documentación de API con "
                "Swagger y trabajo ágil con Scrum.", bold_lead="Implementé el ")

    # ---------- HABILIDADES ----------
    heading(doc, "HABILIDADES")
    p = para(doc, after=1)
    set_run(p.add_run("Diseño UX/UI: "), size=8.8, bold=True, color=NAVY)
    set_run(p.add_run("Figma (intermedio), wireframes, mockups, prototipado interactivo, diseño responsivo, "
                      "componentes reutilizables, sistemas de diseño y usabilidad."), size=8.8)
    p = para(doc, after=1)
    set_run(p.add_run("Análisis de datos: "), size=8.8, bold=True, color=NAVY)
    set_run(p.add_run("SQL (MySQL, PostgreSQL, SQL Server básico), Excel intermedio, Power BI básico, "
                      "Python básico y modelado de bases de datos relacionales."), size=8.8)
    p = para(doc, after=1)
    set_run(p.add_run("Desarrollo y metodologías: "), size=8.8, bold=True, color=NAVY)
    set_run(p.add_run("Java, Spring Boot, Angular, TypeScript, HTML, APIs REST, Git/GitHub, Postman, "
                      "Swagger y Scrum."), size=8.8)

    # ---------- CERTIFICACIONES ----------
    heading(doc, "CERTIFICACIONES")
    p = para(doc, after=1)
    set_run(p.add_run("Excel Skills for Business"), size=8.8, bold=True, color=DARK)
    set_run(p.add_run(" — Macquarie University  |  "), size=8.8, color=DARK)
    set_run(p.add_run("Technical Support Fundamentals"), size=8.8, bold=True, color=DARK)
    set_run(p.add_run(" y "), size=8.8)
    set_run(p.add_run("Operating Systems and Networking"), size=8.8, bold=True, color=DARK)
    set_run(p.add_run(" — Google"), size=8.8)
    p = para(doc, after=1)
    set_run(p.add_run("Git y GitHub"), size=8.8, bold=True, color=DARK)
    set_run(p.add_run("  |  "), size=8.8, color=GRAY)
    set_run(p.add_run("Scrum Fundamentals"), size=8.8, bold=True, color=DARK)

    # ---------- IDIOMAS ----------
    heading(doc, "IDIOMAS")
    p = para(doc, after=1)
    set_run(p.add_run("Español: "), size=8.8, bold=True, color=NAVY)
    set_run(p.add_run("nativo  |  "), size=8.8)
    set_run(p.add_run("Inglés: "), size=8.8, bold=True, color=NAVY)
    set_run(p.add_run("intermedio (lectura técnica y comprensión escrita)."), size=8.8)

    for target in (OUT_PORTFOLIO, OUT_DOWNLOADS):
        target.parent.mkdir(parents=True, exist_ok=True)
        doc.save(target)
        print("Guardado:", target)


if __name__ == "__main__":
    build()
