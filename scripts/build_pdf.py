"""Construye los cinco PDF desde temas Markdown completos."""
from pathlib import Path
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
COUNTS = (9, 6, 9, 10)
TITLES = ("Organización del Estado y Administración electrónica", "Tecnología básica", "Desarrollo de sistemas", "Sistemas y comunicaciones")
OUT = ROOT / "pdf"

def main():
    grouped = [[ROOT / "docs" / f"bloque-{b:02d}" / f"tema-{t:02d}.md"
                for t in range(1, count + 1)]
               for b, count in enumerate(COUNTS, 1)]
    missing = [str(p.relative_to(ROOT)) for group in grouped for p in group
               if not p.is_file() or not p.read_text(encoding="utf-8").strip()]
    if missing:
        raise SystemExit("Capítulos pendientes:\n" + "\n".join(missing))
    if not shutil.which("pandoc") or not shutil.which("xelatex"):
        raise SystemExit("Instala pandoc y xelatex.")
    OUT.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory() as temp:
        for index in range(5):
            selected = range(4) if index == 4 else (index,)
            source = Path(temp) / "contenido.md"
            sections = []
            for b in selected:
                sections.append("# Bloque " + str(b + 1) + ". " + TITLES[b])
                for path in grouped[b]:
                    lines = path.read_text(encoding="utf-8").splitlines()
                    # Los encabezados de tema pasan a segundo nivel.
                    adjusted = []
                    fence = None
                    for line in lines:
                        stripped = line.lstrip()
                        if stripped.startswith(("```", "~~~")):
                            marker = stripped[:3]
                            if fence is None:
                                fence = marker
                            elif fence == marker:
                                fence = None
                        if fence is None and line.startswith("#") and " " in line:
                            head, _, _ = line.partition(" ")
                            if 1 <= len(head) <= 5 and set(head) == {"#"}:
                                line = "#" + line
                        adjusted.append(line)
                    lines = adjusted
                    sections.append("\n".join(lines))
            source.write_text("\n\n".join(sections), encoding="utf-8")
            name = "TAI_Temario_Completo.pdf" if index == 4 else f"TAI_Bloque_{index + 1:02d}.pdf"
            title = "Temario completo" if index == 4 else TITLES[index]
            subprocess.run(["pandoc", str(source), "--from=markdown", "--pdf-engine=xelatex",
                            "--toc", "--toc-depth=2", "--number-sections",
                            "--top-level-division=chapter", "-V", "documentclass=report",
                            "-V", "lang=es-ES", "-V", "geometry:margin=2.5cm",
                            "-M", f"title=TAI Libre — {title}",
                            "-M", "subtitle=Convocatoria noviembre de 2026",
                            "-o", str(OUT / name)], cwd=ROOT, check=True)

if __name__ == "__main__":
    main()
