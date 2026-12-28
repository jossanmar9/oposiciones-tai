# Edición en PDF

La edición final contendrá cinco archivos:

- TAI_Bloque_01.pdf
- TAI_Bloque_02.pdf
- TAI_Bloque_03.pdf
- TAI_Bloque_04.pdf
- TAI_Temario_Completo.pdf

Los archivos todavía no están publicados. Se generarán exclusivamente cuando estén presentes los capítulos del bloque correspondiente.

## Generación local

Instala Pandoc, XeLaTeX y las fuentes de LaTeX (por ejemplo, en Debian/Ubuntu: `sudo apt install pandoc texlive-xetex texlive-lang-spanish texlive-latex-extra`).

Desde la raíz del repositorio:

```bash
python3 scripts/build_pdf.py
```

Los temas se colocarán en `docs/bloque-01/tema-01.md`, etc. Los documentos tendrán portada, tabla de contenidos y números de página. El script comprobará la presencia de los 34 capítulos antes de generar la colección completa. Los PDF se crearán en `pdf/`.
